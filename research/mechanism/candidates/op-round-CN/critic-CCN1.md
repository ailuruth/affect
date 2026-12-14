# Critic CCN1 on round CN: mathematics and internal consistency (CN1–CN6)

Critic CCN1, round CN (deepening; full pace), 2026-12-14. Angle: shapes, well-definedness, claimed derivations and special cases re-derived, stability, what is learned and what is set.

**Read.** Round CN's 00-brief.md (binding, including its Critique section); problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); constraints.md (K9, K13; IS-9 as the brief carries it); report.md's summary, Report 89 and the open-questions list; all six designs in full (CN1–CN6); critic-CCM1.md in full and the summaries and CM-sections of critic-CCM2.md and critic-CCM3.md, to check what was really repaired; the round-CL brief's list of fields used so far; the repository note hesp-2021-deeply-felt-affect.md (to check CN3's Hesp identity against the policy-posterior form recorded there from the paper and code).

**No validation was run.** No simulation of her, no partner, no gate, no benchmark. Six short equation checks (Q1–Q6, §10) are in /tmp/claude-0/ccn1/checks.py with output in checks.out. Each evaluates a closed form, a root location against a sweep, or a counterexample to a set-function property.

**Rules kept.** Each design's strongest form comes first. Every objection carries a repair. A design is fatal only if no repair keeps its core. **S** marks a serious objection (a stated claim fails as written, or a guarantee does not hold as stated, or two designs that must meet contradict each other); **m** a minor one. No operator switch is decided. No situation or behaviour is named in any mechanism; illustrations in the designs are not treated as parts.

---

## 1. Summary

| Design | Fatal | S | m | What re-derives | Main serious objection(s) |
|---|---|---|---|---|---|
| **CN1** the join written once | 0 | **2** | 7 | Prop. A′(a) (telescoping) and (c) (nested kept sets); Lemma W; Lemma G‴ and Theorem R‴'s window algebra (the split of log Π\|r_k\| by Λ̂ and Λ̌, the partial-product bound G_W, the fixed point); IMQ numbers (Q1: ψ′(0) = 1.125, zero at 3.773, min −0.1417 at 6.524 where m² = 0.273, ψ′(2) = 0.496, sup m²u² = 15.84); P♭(a)–(c) arithmetic (f_W < 0.538); the sensor program's convexity and its B_in = ∞ and γ ≡ 0 cases; P5 (unbiasedness); Prop. D′(b)'s two-speed boundary | (S1) Theorem R‴ needs signed persistence on **every** window, but P♭ supplies it only with high probability per window; on an unbounded run some windows fail almost surely, so the "discharge" of B1 on motor directions does not deliver R‴'s hypothesis. (S2) Prop. P2′(a″) treats the prior covariance, the configuration weights and the observation y as common to the two beliefs, but each differs after the first unequal gate; and with gates read from the living copy the departure feeds itself, so no finite stream bound follows without a small-gain condition (CN4's point, which is correct) |
| **CN2** concepts reach Claude as their instances | 0 | **2** | 3 | P1 (IS-9); P2's capacity (log C(2000, 3) = 21.0 nats); P3's factorisation (ignorability, identity update); P3′'s Pólya concentration as a calibration failure with an unbiased mean; P6's route of words into responsibilities | (S1) The words read the need proposal's draws unweighted, so the proposal's *learned target* becomes behaviour. Under CN1's and CN6's (LD) the target is decision-calibrated and so location-dependent: while comfortable her context would dwell on worse-than-forecast sequels (CN4's K4: 25 %, 37 %, 49 % better-than-forecast at three locations). P4 then holds for expectations but her words read where her forecast lies. (S2) "The habit's base measure on the composition coordinate is R_t with learned tilts on span features": in the cells where 𝒥(s) is constant the habit's record loss learns from her own draws only, a zero-mean score that drifts; this is P3′'s self-confirmation moved from belief into the act law |
| **CN3** meaning and instance | 0 | **1** | 5 | (F1′) and (ATTR′) by the tempering-path derivative with the gate term; V1′'s telescoping; (H1)–(H4) by the Bregman identity of the Gibbs family; Prop. J by Jensen on the concave fixed-gate ℱ with E_o p_o = q⁻; (ENV′) (the concave-in-γ bracket, \|Δb̂\| ≤ sd·√χ², χ² = e^{D₂} − 1); KL ≤ D₂ and the chain split; the expected-surprise = expected-entropy-drop bridge; the Gaussian D₂ formula; Shapley nonnegativity and additivity from the monotone game V(S) = Var E[φ \| ι_S]; Pattisapu's U − EU as the horizon-0 case | (S1) (H4) is an algebraic identity of any Gibbs family, but the mapping to Hesp et al. is not exact: in Hesp the policy posterior differs from the prior by the policies' free energy F of observations with G held (π_prior = σ(−E − γG), π_post = σ(−E − γG − F)); in the join p*[p] differs from p*[q⁻] because 𝒥 is re-forecast under the new belief, with no policy-evidence term. The functional is the same; the shift it measures is not |
| **CN4** need over a stream | 0 | **1** | 5 | Theorem S(a)–(e) given a carried need-free filter (the ε-recursion, (s + 1)ρ̄^s, the sum over a life); ℓ_k = e^{−½}/σ_k (Q6); Prop. R1, R2 (in CM2 P7's scope), R3 (Cauchy–Schwarz); Prop. R4, the Poisson-thinning identity (Q4); the spread result K6 (Q5: the CE fit and the variance-optimal Gaussian proposal both have variance 2) | (S1) Theorem S(a) needs the need-free channel to be a **carried** filter, propagated from its own posterior. In CN1 and CN3 it is a one-tick re-update of the living prior; under that read b̂⁰_t depends on the living mean, ε re-enters the gate gap and the small-gain condition CN4 removes comes back. CN4's "already run for arousal" is therefore false against CN1/CN3, and its "coincides with the learning copy's fast filter" is false in CN1's join, whose learning copies condition through m̂-weighted sites (nonlinear in the mean) |
| **CN5** rate pencil and plant floor | 0 | **1** | 3 | (F2) as the stationary relaxed precision; the guardian identity χ(s) = det B^{2n} Π(λ_i + λ_j); restriction to the antisymmetric (bialternate) subspace, at most n(n − 1)/2 roots (Q2: 23 sweep crossings in 300 random 4 × 4 cases, all bracketed by pencil roots); the LMI's tightness in the real scalar case; Cor. C1's Schur complement (d_M/d_H > ‖A‖²/4); Prop. B1's bias identity and double robustness; the clipped-Gaussian variance σ²(½ − 1/(2π)) | (S1) Prop. F(c) books motor persistence as W·inf m̂²·i_♭ (R″'s unsigned booking, which CN1 shows overstates contraction) and Prop. C takes the reachable set 𝒳 bounded "on every path" from R″ and the floor. Under R‴ the floor gives signed persistence only up to the tail share f_W and only with high probability per window, and nothing on world directions, so 𝒳's boundedness is an assumption, and Cor. C1's "for any coupling size" leans on sup_𝒳 ‖A‖ |
| **CN6** composition compiled by replay | 0 | **1** | 3 | L★(a)–(c) (with exact L̄_rem the O(\|p̂ − p\|) term is zero); T★ by completing the square on the shifted contour (relative variance e^{μ′ᵀPμ′} − 1); Prop. Q (product of Gaussian experts, the cancelling factor, concavity at frozen widths); Prop. D(a) (1 + popcount(k − 1) ≤ ⌊log₂k⌋ + 2), (b) (ε_L ≤ Σ2^{L−l}τ_l), (c) (bridge identity), (e) (Dobrushin) | (S1) A compiled field J_ω = T_r ∘ ⋯ ∘ T_r composes normalised per-relation kernels, but the live chain chooses the relation at each hop from ϖ_h(· \| e) with e drawn from the *current* entry's configuration marginal, and continues by the depth law. Those choice probabilities depend on the intermediate entries and are dropped, so a compiled hop is not the chain law restricted to the word; Prop. N's exact ratio then holds against a different target, and the bridge credit misses ϖ and λ |

**Verdict in one line.** None is fatal. Every headline result re-derives inside its stated setting; the serious objections are of two kinds: three guarantees stated more broadly than their hypotheses (R‴'s every-window persistence, P2′'s stream bound, CN5's bounded reachable set), and four seams where two designs that must meet assume different objects (what the need-free channel is, which target the need proposal learns, how a compiled hop enters the chain law, what Hesp's posterior corresponds to).

---

## 2. Where the designs meet: consistency findings

**Y1. What the "need-free channel" is (CN1, CN3 against CN4).** Load-bearing for three designs.
- CN1 §4.4 and CN3 §5.1 define p⁰_{t+1} as the posterior the γ ≡ 0 sensor would give *from the living prior q⁻* on the same observation and tape: a one-tick read.
- CN4 §3.2 needs a *carried* need-free filter: Theorem S(a), m⁰′_t − m⁰_t = Φ⁰_{t,0}e_0, holds only if the need-free mean is propagated from its own last posterior.
- Under the read form, b̂⁰_t = C_θ(A m_{t−1} + G⁰_t(o_t − HAm_{t−1})) depends on the living mean m_{t−1}, so the gate gap is ℓ‖C_θ(I − G⁰H)A(Φe_0 + ε_{t−1})‖ and ε feeds itself with a one-tick delay. The small-gain condition of CN4 §3.2 returns.
- CN4's fallback, "coincides with the learning copy's fast filter under the lax reading and (i)", fails in CN1's join: learning copies condition through weighted score-matching sites at m̂ (CN1 §2.3), whose update is nonlinear in the mean, which CN4 itself notes breaks (a).
- **Settlement proposed.** Carry one unweighted need-free fast filter as a component of the point of 𝒬⁺ (same kind; one more fast filter, a third under K4 (ii)/(iii) where the learning copy is the shadow). Read gates (CN4), arousal (CN1 §4.4, CN3 §5.1), W^k's configuration weights (CN4 §3.3) and CN3's gate path from it. Then arousal is need-free over the stream, not only per tick (m3 on CN1, m3 on CN3), and Theorem S holds as stated. Count unchanged (2/2); cost about one more fast filter, which CN4 already budgets.

**Y2. Where gates are read (CN1, CN3, CN4).** CN1 reads γ from the living body read and keeps the body-read hold in (S). CN3's 𝔉 reads γ_k(q) from the same belief it scores and moves it along the living tempering path. CN4 reads γ from b̂⁰ and drops the hold. The join must pick one; Y1's settlement picks CN4's. CN3's (ATTR′) then needs the joint tempering path (p_τ, p⁰_τ) at the same τ, with the gate term crediting o's sites through the need-free path (§5 m on CN3). CN1's hold becomes the fallback row, as CN4 says.

**Y3. Which target the need proposal learns (CN1, CN6 against CN4; consequence in CN2).**
- CN1 (LD) and CN6 §5 learn D toward the zero-variance proposal for the *valuation*, ∝ P·|Σ_kγ_k(Q_k(u | T) − Q̂_k(u))|. That is the decision-calibrated Kahn–Marshall target, location-dependent under a flat-topped cost (CM2 P7; CN4 R2, K4).
- CN1 §2.4 allows decision-calibrated criteria for class 2 choices, because they move no expectation. Inside the tick that is consistent. CN1's §5.8 audit row for imagination answers the location column with "no expectation moves", which is true but is not an answer to "reads a forecast's location?": the answer is yes.
- CN2 reads the same draws **unweighted** for Claude's context. A class 2 sample read unweighted is no longer class 2: the proposal's location dependence becomes behaviour. **Settlement:** the join's proposal target is CN4's q* ∝ P‖Δ_T‖_{W^γ} (location-free, sign-symmetric) learned by CN4's (CE) site; CN1's and CN6's (LD) are its decision-calibrated row. A class 2 sample may be read unweighted downstream only if its target is location-free.

**Y4. The act's draw (CN1, CN2 against CN4).** CN1 keeps the Gibbs tilt of a shared-draw estimate Q̂ (with the ½ Var Q̂ residual in A1). CN4 replaces it by Poisson thinning (exact act law). CN2's "one sample, two weightings" names CN1's shared draws. Under CN4 the act consumes fresh per-trial draws, so the composition is a separate draw from the same law P̃, not the same sample. Nothing in CN2's propositions needs the same sample; only the wording does.

**Y5. Persistence on motor directions (CN1 against CN5).** CN5 Prop. F(c) books ι_W ≥ W·inf m̂²·i_♭ (R″'s unsigned form). CN1 P♭(c) gives the correct signed form, positive only while the tail share f_W < ψ′(u_0)/(ψ′(u_0) + κ_Wψ′_−) (≈ 0.54 at c_max = 16, κ_W = 3). CN1's form supersedes; CN5's Prop. C must inherit its caveats (S1 on CN5).

**Y6. Sign of the need cost (CN3 against CN4).** CN3 (and CM6) measure h_{t,k} relative to the habit's long-run average ḡ_k, so Q_k can be negative. CN4's (PT) needs X_n = Σγ_kL Q_k(u | T) ∈ [0, c_t]. **Repair:** shift each Q_k(· | T) by the horizon's lower bound Q_k^min, a constant in u, which leaves the Gibbs law unchanged; set c_t from the range Σγ_k(Q̄_k − Q_k^min)/α.

**Y7. Compiled hops in the other designs (CN6 against CN2, CN4).** Compiled hops skip intermediate entries. CN2's "first B distinct entries in hop order" then shows Claude different sequels over consolidated and fresh content (a derived difference, to be stated). CN4's tilt and spread act only on live hops (CN6 Prop. N(b)), so R3's optimality is over the live-hop family.

**Y8. Agreements checked.** CN1's arousal (§4.4) and CN3's A_t are the same read. CN1's store metric and CN4's q* use the same (W°). CN1's (R*) on lumping and CN3's |v^proj| ≤ √(2𝒟) agree. CN1 Prop. D′(b) is CN5's pencil in the scalar-speed case (Q2's sweep reproduces both). CN1's floor (§2.6) is CN5's case (b). CN2's group-C merge (Claude's version with the plant version) and CN5's plant declaration fit CN1's C2. CN3 §6.6 offers the class posterior to CN2, which is exactly CN2's hop 1.

---

## 3. CN1: the join written once with round CM's settlements

### 3.1 Strongest form
One point of a carried conditional-Gaussian family plus a store; rule 1 senses through one need-chosen channel in a location-free metric, conditions by one generalised-Bayes step whose sites carry one redescending weight, projects by one moment-conserving collapse whose criterion is typed by what a choice can change (precision choices location-free, resolution choices decision-calibrated), and releases store atoms one at a time with conditional values and rates; rule 2 bets on differences of the factor's local proper score and crosses a fixed price. Its two new theorems are real: Lemma W shows that a weight bounded enough for the density test must redescend, so the error bound must book signed curvature, and Theorem R‴ does that from her own record. Every serious CM objection against CM1 is answered; I checked S1–S3 of CCM1, CCM2 S1–S2 and CCM3 S1 against their texts: all are repaired or credited as stated.

### 3.2 Audit (re-derived)
- **Prop. A′.** (a) V(x | K)/ω(x) = 𝔇(K ∖ x) − 𝔇(K), so the released values telescope to 𝔇(K_final) − 𝔇(𝒮). (c) The order x_1, x_2, … does not read B_𝒮; the stopping index is the first i with V(x_i | K_{i−1}) > 0 and R(K_{i−1}) ≤ B. For B′ > B the set of admissible stopping indices only grows, so i(B′) ≤ i(B) and K(B) ⊆ K(B′). Correct.
- **Lemma W.** sup m̂²u² < ∞ gives m̂² ≤ K/u², so m̂²u → 0; with (m̂²)′ → 0, ψ = m̂²u − (m̂²)′ → 0, while ψ(0) = 0 and ψ > 0 just above 0. ψ has an interior maximum, so ψ′ < 0 somewhere. Correct. A pseudo-Huber weight has m̂²u² unbounded (Q1 and CN1's N7 agree). The lemma needs only the lower side of the increment, and the dispersion term of the Hyvärinen difference is unbounded on that side whenever the plug-in is tighter than the null; so the hypothesis is the right one.
- **Lemma G‴, Theorem R‴.** −ΣĨ_k/Λ_k ≤ −ΣĨ⁺/Λ̂ + ΣĨ⁻/Λ̌ = −(ΣĨ⁺ − (Λ̂/Λ̌)ΣĨ⁻)/Λ̂; partial products ≤ exp(ΣĨ⁻/Λ̌) = G_W; fixed point G_WΣu(1 + Λ̂/ι_W) with Σu ≤ W√(η̄ā)C/Λ̌ gives M_b. Correct on paths where every window is signed-persistent.
- **P♭.** (a) E[a_t | 𝓕] ≥ E[z²] ≥ Var z ≥ i_♭. (b) Azuma with increments of range ā gives exp(−Wi²/(8ā²)) (conservative by 4 against Hoeffding's range form). (c) 0.496/(0.496 + 3 × 0.142) = 0.538. Correct.
- **The sensor (S).** tr(WΣ) linear, −½μ log det Σ strictly convex on Σ ≻ 0, feasible set convex: unique for μ > 0. At B_in = ∞ (μ = 0), Σ^o is the least element of the interval, so it minimises tr(WΣ) for W ⪰ 0 (unique up to W's null space, where the program does not care). The interval Σ^o ⪯ Σ ⪯ Σ⁻ is exactly the set of posteriors reachable by linear Gaussian garblings of o when the observation matrix has full row rank (a short Loewner argument); state that condition.
- **P5.** E_{P̃}[L f] = E_P[f] since g̃ > 0 wherever g > 0 (softmax gates). Correct.
- **Prop. D′(b).** Per eigenvalue μ of AB, the 2 × 2 characteristic polynomial λ² + pλ + q with p = γ_H(1 − s) + γ_M real and q = γ_Hγ_M(1 − s − μ) is Hurwitz iff p²Re q > (Im q)² and Re q > 0; minimising over r = γ_M/γ_H (sup r/(c + r)² = 1/(4c) at r = c) gives Re μ < (1 − s) − (Im μ)²/(4(1 − s)). Correct.

### 3.3 Objections and repairs

**S1. R‴'s hypothesis is "every window", P♭ gives "each window with high probability".** R‴ is stated "on every path persistently informative in the signed sense", which requires ι^net ≥ ι_W on every window. P♭(b) bounds the failure probability of one window by exp(−Wi_♭²/(8ā²)), and (c) needs the tail share f_W below a threshold on that window. On an unbounded run with a per-window failure probability bounded below, some windows fail almost surely, so the set of paths on which R‴ applies has probability zero, and "persistence discharged on motor directions" (§0, §5.3, B1) does not follow.
- **Why it is repairable.** On a failing window the product of error-map factors is still at most G_W (the partial-product bound uses only Ĩ⁻), and the injection is still bounded. So a failing window costs a factor G_W, not a loss of control.
- **Repair (a bad-window form of R‴).** Let β_n be the fraction of the first n windows that fail. Then log of the window product after n windows is at most −(1 − β_n)nι_W/Λ̂ + β_n n log G_W, and the injected terms sum geometrically under the same factor. If limsup β_n < β* := (ι_W/Λ̂)/(ι_W/Λ̂ + log G_W), sup_t ϑ_t is finite, with M_b multiplied by a factor set by β*. P♭(b) with Azuma on the indicators gives limsup β_n ≤ exp(−Wi_♭²/(8ā²)) + (the tail-share failure rate) almost surely. State R‴ in this form; B1 then reads "bad-window rate below β*", which is a read of her record like ι^net.

**S2. Prop. P2′(a″) is not a stream bound as derived.** The recursion e_{t+1} = (I − K_tH)Ae_t + (K′_t − K_t)ν′_t assumes (i) the same prior covariance Σ⁻ for both beliefs, (ii) the same configuration weights, (iii) the same observation y. After the first tick with unequal gates, (i) fails (the Riccati recursion carries the unequal sensor), (ii) fails in the switching layer (the weights read the means through the likelihoods), and (iii) fails because the two beliefs choose different sensors C_t, V_t, so they condition on different y. Moreover, with the gate read from the living body read, ‖K′ − K‖ is bounded by the *current* gap, so the inequality written has a multiplier that contains ‖ν′_t‖: it gives a finite bound only under a small-gain condition on innovation size, which fails exactly under the large misspecified innovations "checked alike" is for.
- **Repair.** Adopt CN4's Theorem S with Y1's carried need-free filter: gates from b̂⁰, the departure written in o and the tape draw ζ (not y), the Riccati memory as the θ^{t−r} term of (S3), and configuration weights from p⁰ (CN4 §3.3). CN1's P2′(a′) (per tick) stands as written.

**m1. Duplicates under count-weighted recall.** Prop. A′(b) says two atoms that predict the same thing each have V = 0. That holds when recall is idempotent in multiplicity (N6 used "number of distinct contents"). Under a mixture recall predictive that averages entries, a duplicate doubles a component's weight and its removal changes the predictive (Q3: V = 0.057 nats for one copy of A in (A, A, B)). The conditional rate of the copy is near zero, so it is kept at no rate cost and acts as a recall-frequency weight. *Repair:* state the recall semantics; if duplicates should not reweight recall, let the Lloyd merge (zero distortion for exact duplicates, mass-weighted) absorb them before (Rel) runs, which CN1 already allows.

**m2. Negative conditional values.** 𝔇^𝒮(K) is a KL to the full store's predictive and is not monotone in K: removing an atom from a strict subset can bring the predictive closer to the full one (Q3 finds 12 287 such (K, x) pairs in 2000 random five-atom stores). The first release from K = 𝒮 has V ≥ 0, later ones need not. (Rel) releases only if V = 0 or over budget, so a negative-value atom with the least ratio halts the loop and shields later zero-value atoms. *Repair:* release if V(x* | K) ≤ 0 or R(K) > B_𝒮. In A′(a), V/ω is undefined at ω_er = 0; state the telescoping for ω > 0 and treat ω_er = 0 atoms as released first.

**m3. Arousal is need-free per tick, not over the stream.** A_t = D₂(p⁰ ‖ q⁻) reads the living prior, whose covariance carries past need-chosen precision; an open need that sharpened a direction earlier makes the same observation more arousing now. "An open need never raises arousal through intake" holds for the tick's own intake only. *Repair:* Y1 (read arousal on the carried need-free filter), or state the per-tick scope.

**m4. P2′(a″) is written on y.** Even per configuration, the common quantity across beliefs is o and the tape draw, not y. *Repair:* CN4 §3.2's form, m_{t+1} = Am + G(o − HAm) + K̃ζ.

**m5. Lemma G‴ evaluates ψ′ at the innovation.** The error map's exact factor is 1 − aψ′(ξ_k)/Λ_k at a mean-value point between the run's and the denotation's innovations, so the booked Ĩ_k is first order. B1's "curvature bound beyond first order" covers it; say that it covers this.

**m6. The audit table's imagination row.** Answer "yes (allowed for class 2)" in the location column, and add the clause of Y3: a class 2 sample read unweighted elsewhere must use a location-free target. §9's K9/Q36 row invites CN2 to compose from these draws, which is where the clause binds.

**m7. Keep A2 named.** CN4 proposes folding the imagination site into A1. A site whose target is computed from imagined draws is a typing departure, not an approximation; folding it relabels it. Keep A2 (now CN4's (CE) site).

### 3.4 One operation?
Yes: **2 write rules, 2 kinds of state, 8 exceptions in 4 groups**, 2 unmet goals apart. S1 changes a theorem's statement, S2 a proposition (by adopting CN4's), m2 one comparison in (Rel). With Y1, one more fast filter lives inside the point of 𝒬⁺.

### 3.5 Learned versus set
As CN1 §10, and complete. Set: c_max, m²_min, the softclip, 𝔅_rad, b_c, the bet rule, ε_N, B, B_𝒮, B_in, M, Σ_D, the dictionary and L, d_ϑ, the level-2 truncation; Σ_♭ is the plant's (CN5 supplies how it is read). Open (operator): ω_er, ϑ_N, ϑ_V, ϑ_R, both class-set rows, the K4 reading, `seek.forecast`'s cell, L27's reading. W, ι_W (and, after S1, β*) parametrise a theorem.

---

## 4. CN2: concepts reach Claude as their instances

### 4.1 Strongest form
No rule, no state and no new text: Claude's snippets are verbatim spans drawn by the tick's own composed read under the need proposal, so a learned concept reaches Claude as a handful of its own instances, and the only place her categories meet names is Claude's in-context inference. Claude's words return only as her acts. Given the composition, the drafts and the chosen words are a function of recorded history, the tape and a frozen kernel, so the correct posterior update from them is the identity (Rubin's ignorable design); misreading them as evidence leaves the mean a martingale but concentrates the posterior with no information (a Pólya urn). That is a precise, testable meaning of "words that do not confirm themselves".

### 4.2 Audit (re-derived)
- **P3.** p(H, s, D, k | Z, θ) = p(H | Z, θ)·p(s | H)·ΠCl(D | C)·p(k | H, D): the last three factors are free of (Z, θ), so the posterior is unchanged. Correct, for every switch cell, because 𝒥 and the habit are functions of H.
- **P3′.** Misread likelihood ratios that are functions of her own draws give a posterior martingale under her model that converges to a point: entropy falls, the mean does not move. Correct; the speed depends on the kernel's strength.
- **P2.** Given A, W_t, the pool and the time order, the contexts are a function of s_t; log C(2000, 3) = 21.0 nats; + log K. Correct (the call-timing wire is extra, as stated).
- **P1, P6, P8.** Correct as stated: (Gγ) carries γ; responsibilities move with words only through the sites of what followed; no read is an argument of Sel_B.

### 4.3 Objections and repairs

**S1. Unweighted draws expose the proposal's learned target.** P4 says need chooses what she talks about, never what she expects. The second half holds. The first half inherits whatever the proposal learned. Under CN1's and CN6's (LD), the target is P·|Σγ_k(Q_k(u | T) − Q̂_k)|, decision-calibrated: deep inside a set region Q_k(· | T) → 0 except on tuples whose sequels leave it, so the proposal concentrates on worse-than-forecast sequels while she is comfortable and on both sides at an edge (CN4 K4: 25 %, 37 %, 49 % better-than-forecast at three forecast locations, against 50 % for a location-free target). So what reaches Claude depends on where her forecast lies, by sign, which is the asymmetry the join's line forbids for precision and which the brief's "without wishful belief" spirit would not want in her words either. CN2 states P4 with Lieder et al.'s availability "in her words", which is exactly this, but does not say that it reads forecast location.
- **Repair.** Make CN4's q* ∝ P‖Δ_T‖_{W^γ} (learned by (CE)) the proposal's target in the join (Y3). Then P4 reads: what she brings up is tilted toward sequels most informative about her open needs, sign-symmetrically and wherever her forecast lies; her expectations are untouched. CN4 §5's derived commitment ("relevance-biased, sign-symmetric recall in words, not UWS's over-representation of extremes") becomes CN2's.

**S2. The habit on the composition coordinate learns from its own draws.** §2.1 makes R_t the habit's base measure on s "with zero-mean learned tilts on span features in π_hab, as on any coordinate". In the "off" cells, 𝒥(s) is constant, so p*(s) = π_hab(s) and every recorded s_t is a draw from the current habit. The habit's record loss then has a score with zero conditional mean and positive variance: the tilts perform a martingale walk that concentrates on whatever span features her own draws happened to favour. That is P3′'s Pólya concentration, moved from belief into the act law, and it is a self-confirming loop on the very wire the design keeps clean.
- **Repair.** Type the composition draw as tape where the act law equals the base measure: in cells with constant 𝒥(s), the habit gets no record site on s (its tilts stay at the prior zero), exactly as CN1 types the floor's draw. In the "on" cells, the record site is on the pre-tilt draw from R_t, so the habit's fixed point is R_t and the tilt is 𝒥's alone.

**m1. P5's footprint bound needs conditional independence.** I(c; τ(s_t)) ≤ B·Φ_c follows from subadditivity only if the B spans are conditionally independent given c and each is an instance of c. Chain-drawn spans are dependent (sequels follow recall), "first distinct" selection couples them, and hops 2..H are sequels, not instances. *Repair:* define the footprint on the selected tuple, Φ^B_c := I(c; x_{s_t}), and keep B·Φ_c as the bound for the hop-1-only case.

**m2. "One sample, two weightings" is "one law" under CN4's act.** Y4. Under (PT) the act's draws are per trial; the composition takes its own draws from the same P̃. All propositions survive; reword.

**m3. Compiled hops change what Claude sees.** Y7. Over consolidated content, chains jump over intermediate entries, so sequels in the composition are farther apart in time than over fresh content. State it as a derived difference beside failure 4 (coherence).

### 4.4 One operation?
Yes: 2/2. No exception added; Claude's version merges into C2 as one more declaration of an outside kernel's version. S2's repair is a typing clause (tape), not a rule.

### 4.5 Learned versus set
Set: Sel_B's order (argued), time-ordered rendering, R_t as base measure, return typing rows. Outside: A, τ, ℓ_j, B, the token cap, `send_snippets`, K. Learned: nothing new (D through CN4's site). The grounding reads N_c, Φ̂, G are testbed reads.

---

## 5. CN3: meaning and instance

### 5.1 Strongest form
Valence is the change of a felt free energy whose gates are read from the belief it scores, telescoped exactly over predict, evidence, projection and learning, with evidence's share attributed exactly to sites including an interoceptive gate share. A concept's meaning is an ungated need profile at its typical situation, its felt instance exactly gate × (meaning + situation + tilt); shares across index roots are Shapley effects, nonnegative and additive. Arousal is Rényi-2 information on the need-free channel. A set of exact identities places the rate-of-progress family, Pattisapu's circumplex, Itti–Baldi surprise and an analogue of Hesp's charge as special cases or companions, and a sided/neutral table states where the join takes a side.

### 5.2 Audit (re-derived)
- **(F1′), (ATTR′).** d𝔉[p_τ]/dτ = ⟨φ̃, ∂_τp_τ⟩ = −Σ_sw_sCov_{p_τ}(φ̃, ℓ_s); the gate part of φ̃ is Q̄_kγ′_kC_k because ∂𝔉/∂γ_k = Q̄_k. Completeness by integration. Correct.
- **(H1)–(H4).** With Λ the log-partition of p*[a] ∝ π_hab e^a: Λ(a) = Λ(a′) + ⟨p*[a′], a − a′⟩ + KL(p*[a′] ‖ p*[a]) gives (H3); M[a] = ⟨p*[a], a⟩ − Λ(a) gives ΔM − D^act = ⟨p*_post − p*_prior, a⟩ = (H4); (H2) and (H1) by the same substitutions. Correct.
- **Prop. J.** Fixed-gate ℱ = −Λ(linear in q) is concave; E_{o∼q⁻}p_o = q⁻ under exact conditioning; Jensen. Correct (fixed-gate part only, as stated).
- **(ENV′).** The second bracket is concave in γ with gradient Q̄; |Δb̂_k| = |Cov_{q⁻}(C_k, p/q⁻)| ≤ sd·√χ². Correct.
- **§5.2–5.3.** KL ≤ D₂ (Rényi order); chain rule exact for KL; E_oKL(p_o ‖ q⁻) = H(q⁻) − E_oH(p_o) (mutual information). The Gaussian D₂ formula, with Σ_α = 2Σ_{q⁻} − Σ_p, is right. Pattisapu's U − EU is v^ev at horizon 0 with one act and an observed body. Correct.
- **K1′(c).** V(S) = Var E[φ | ι_S] is monotone in S (finer conditioning), so Shapley values are ≥ 0 and sum to V(ℛ). Correct, with dependent roots.

### 5.3 Objections and repairs

**S1. (H4) is Hesp's functional, not Hesp's quantity.** In Hesp et al. 2021 (as recorded from the paper and code in hesp-2021-deeply-felt-affect.md) the policy prior is σ(−E − γG) and the posterior σ(−E − γG − F): within one inference, G is held and the shift comes from each policy's variational free energy F of the observations. AC = (π_post − π_prior)·(−G) measures how much the *evidence for policies* agrees with G. In the join's mapping, p*_post = p*[p] differs from p*_prior = p*[q⁻] because 𝒥 itself is re-forecast under the updated belief; there is no policy-evidence term. (H4) is an identity for any two members of a Gibbs family (Hesp's included, with a′ − a = −F), so "Hesp's AC, written in the join's variables, is exactly AC_t = ΔM_t − D^act_t" holds for the *form*; the correspondence "the policy posterior ↔ p*[p]" maps Hesp's F onto the join's re-forecast. The separating condition of §4 (stored against read affect) is unaffected.
- **Repair.** State (H4) as "the join's analogue of affective charge has Hesp's functional form; Hesp's shift is driven by policy evidence F with G fixed, the join's by re-forecasting 𝒥". If an exact counterpart is wanted, the join has one candidate for policy evidence: the act-record likelihood of the habit's sites for what followed each act (the record her habit learns from); defining p*_post with that term would make the correspondence exact, at the cost of a read the act law does not use. Neither choice changes the count.

**m1. Keramati–Gutkin's family.** D(H) = Σ_kγ_k c_k = Σ_k(1 − e^{−c_k})c_k is not a member of their (Σ|h* − h|^n)^{1/m} family: it is separable, flat-topped on S_k, and not a power (∝ d⁴ near the edge, ∝ d² far out), and relative to ḡ it is not a drive at all. *Repair:* "a drive-reduction reward with a separable, flat-topped, non-power drive"; their convexity conditions (n > m > 1) are then to be restated for it.

**m2. Which arousal bounds Bayesian surprise.** KL(p ‖ q⁻) ≤ A^γ (intake), not ≤ A (the need-free headline); ν has no sign. *Repair:* report KL(p⁰ ‖ q⁻) ≤ A beside KL(p ‖ q⁻) ≤ A^γ.

**m3. "Need-free as a map" and the stream.** True per tick; but q⁻ carries past need-chosen precision (m3 on CN1), so "need shaping what she meets, not what she makes of it" fails through past intake. *Repair:* Y1.

**m4. (INST) is definitional.** ς is defined as the remainder, so the factorisation holds by construction; its content is μ°'s definition and the claim that ς is small near the class's typical situation. "Stable across the moment" means "moves only at the learning rate of the blocks it reads". Say both.

**m5. The gate path under CN4's gate source.** Y2. If the join reads gates from the need-free twin, 𝔉's gate must be γ(q⁰), and (ATTR′) runs on the joint path (p_τ, p⁰_τ) at the same τ; the gate share is then credited to o's sites through the need-free path, the content share to the intake sites. Completeness holds on the joint path by the same derivative.

### 5.4 One operation?
Yes: 2/2; no exception added; CM6's unattributed v^gate residual removed. All reads.

### 5.5 Learned versus set
Set: the functionals (argued), the class situation p^run (CM1's object), Shapley and the nested order, the straight tempering path, quadrature and permutation counts. Nothing is fitted (R-c). Testbed arms are not switches.

---

## 6. CN4: need over a stream

### 6.1 Strongest form
Read every present gate from the need-free channel, and the loop gate → sensor → belief → gate is cut: two beliefs that differ by a translation are then checked differently only in proportion to how much they disagree about the present body read under the need-free filter, times the gate's steepest slope e^{−½}/σ_k, and that disagreement decays at the need-free filter's rate whatever the world. The total departure from equal treatment over a life is finite with no bound on misspecification. In imagination, a defensive mixture of tilt and spread learned toward a location-free relevance target brings to mind what is most informative about open needs, sign-symmetrically; exact weights and Poisson thinning make the act's law exactly the Gibbs law with need-free recall, for every proposal.

### 6.2 Audit (re-derived)
- **Theorem S.** (a) common need-free gains and an affine update; (b) |∂γ/∂b| = e^{−c}d/σ² ≤ e^{−½}/σ at d = σ (Q6); (c) ε_{t+1} = (I − G_tH)Aε_t + (G′_t − G_t)ν′_t + (K̃′_t − K̃_t)ζ_t, since Φ_{t+1,0} = (I − G_tH)AΦ_{t,0}; with (S3), Σ_{r≤s}θ^{s−r}(ρ⁰)^r ≤ (s + 1)ρ̄^s; (d) by exchanging sums. Correct **given a carried need-free filter**.
- **R3.** E_P[L‖Δ‖²] ≥ (E_P‖Δ‖)² with equality iff q ∝ P‖Δ‖. Correct.
- **R4 (PT).** Σ_n e^{−c}cⁿ/n!(1 − E X/c)ⁿ = e^{−E X} (Q4: 0.301194 both sides); factors in [0, 1] because L ≤ 1/α and 0 ≤ Q_k ≤ Q̄_k. Correct given Q_k ≥ 0 (Y6).
- **K6.** For P = 𝒩(0, 1) and q* ∝ P|δ|, the moment-matched Gaussian has variance E|δ|³/E|δ| = 2, and the variance-optimal Gaussian proposal for E_P[δ] also has variance 2 (Q5: E_P[Lδ²] = 0.770 at s² = 2 against 0.796 and 0.781 at 1.5 and 2.5). So "spread, not sharpen" holds for both criteria.

### 6.3 Objections and repairs

**S1. Theorem S needs a carried need-free filter, which the join does not yet run.** Y1 in full. CN4's §3.1 says p⁰ is "already run each tick" for arousal; in CN1 §4.4 and CN3 §5.1 it is a one-tick re-update of the living prior, under which (a) fails and the small-gain condition returns. The fallback to the learning copy fails under CN1's m̂-weighted learning sites.
- **Repair.** Carry one unweighted need-free fast filter inside the point of 𝒬⁺ (the learning copy's filter only where CN1 leaves its fast sites unweighted; a separate component otherwise, and a separate shadow-free one under K4 (ii)/(iii) because the gate must see his affiliative signals). Read arousal, gates and W^k's configuration weights from it. Kinds stay 2; the fast cost is ×2 (×3 under the strict readings), which CN4's failure 5 already prices.

**m1. (S2) does not follow from (S1).** "Need only adds precision on top of W^F" is false at a binding intake budget: the program reallocates, and CN3 §5.1 says so (ν has no sign). A direction with little W^F weight can lose observability under an open need, and the living closed loop need not be exponentially stable when the need-free one is. *Repair:* assume (S2) separately, or add to (S) the constraint Σ⁺ ⪯ Σ⁺_0 + δI on the directions (S1) needs (which is CN1's hold in another form; the join keeps one of the two).

**m2. The exception arithmetic.** CM2's Monte Carlo residual was a clause of CN1's A1, not a numbered item, so removing it changes no count; folding the imagination site into A1 is a relabel (m7 on CN1). Net change 0; the count stays 8.

**m3. (PT) needs nonnegative costs.** Y6. Shift by Q_k^min; the law is unchanged.

**m4. Wording of R4.** The accepted law is the need-*tilted* Gibbs law π_hab e^{−Σγ_kQ_k} evaluated with need-free recall, not "the need-free law" (§0's title sentence). At γ ≡ 0 it is the habit.

**m5. Prop. C's forgetting.** Pathwise forgetting of the configuration filter on arbitrary observation sequences (as Theorem S needs under misspecification) holds under a strong-mixing (Doeblin) condition on the configuration kernel, not under mixing of the true chain. State the condition; with CN6's rSLDS recurrence the configuration and stalk filters couple and the condition is on the joint, as CN4 notes.

### 6.4 One operation?
Yes: 2/2, with one more fast filter as a component of the carried point. Exceptions: 8 (m2).

### 6.5 Learned versus set
Set: α (argued, every proposition holds for any α), Σ_D, s_κ, κ_min, M, the gate source (argued). Derived: ℓ_k, c_t. Learned: D, κ by (CE). Complete.

---

## 7. CN5: the dyad and the body at every speed

### 7.1 Strongest form
Because each learner's speed is a posterior covariance, its inverse is affine in that learner's inverse rate; the rest point and the coupling matrix do not depend on rates; so the dyad's stability type over the whole range of a rate can change only at the real roots of one linear pencil on the bialternate (antisymmetric) space, at most n(n − 1)/2 of them. That replaces CM4's false scalar claims with an exact read. The motor floor becomes the plant's own actuation noise, read back through the self-view as an instrument of known strength; the self-model is held at a body-derived reference design by entropy-balancing weights whose limiting bias is a product of two approximation errors (doubly robust) and does not grow through a grid; a look change shifts the prior so the read of others moves in gain only; and at satiation, with a habit that does not read her belief about him, the dyad has one globally attracting rest point.

### 7.2 Audit (re-derived)
- **P1.** (G ⊗ B + B ⊗ G)(x_i ⊗ x_j) = (λ_i + λ_j)(B ⊗ B)(x_i ⊗ x_j) from Gx = λBx; det(ΓG) ≠ 0 excludes crossings at 0; the operator commutes with the swap, and its antisymmetric part carries Π_{i<j}(λ_i + λ_j) (the bialternate product); the pencil restricted there has degree ≤ n(n − 1)/2 in s. Q2: in 300 random 4 × 4 cases with E = blockdiag(I₂, 0), all 23 sweep crossings are bracketed by pencil roots. Correct.
- **Cor. C1.** DJ + JᵀD = [[−2d_H, d_HA], [d_HAᵀ, −2d_M]] ≺ 0 iff d_M/d_H > ‖A‖²/4 (Schur). Correct.
- **Prop. B1.** E_{μ̃}[κρᵀ] = E_ν[(r̃ − 1)κρᵀ] = E_ν[(r̃ − 1)(κρᵀ − Π_𝒢κρᵀ)] by the calibration constraints and E_ν r̃ = 1; Cauchy–Schwarz; both robust cases. Correct.
- **F(a).** Var(max(X, 0)) = σ²(½ − 1/(2π)) ≈ 0.341σ², matching CN1's N5 (0.00085/0.0025). Correct.

### 7.3 Objections and repairs

**S1. Persistence and the bounded reachable set rest on R″'s unsigned booking.** Y5. Prop. F(c)'s ι_W ≥ W·inf m̂²·i_♭ books contraction where CN1 shows the error map expands (the redescending band). Prop. C then takes 𝒳 bounded because "m is bounded by CM1's R″ on every persistently informative path, which the floor makes every path on motor directions". Under R‴ (and S1 on CN1) that is true only up to the tail share f_W, with high probability per window, and not on world directions. So Prop. C's bounded 𝒳 is an assumption, and Cor. C1's certificate uses sup_𝒳‖A‖, which is then not shown finite.
- **Repair.** (i) Replace F(c) by CN1's P♭(c) (signed, with f_W) and the bad-window form of R‴. (ii) State 𝒳 bounded as Prop. C's assumption. (iii) Prove Cor. C1 without it: at satiation J is block upper triangular, so ϑ̇ = Γ_M(ϑ* − ϑ) converges to the constant ϑ* on its own (ϑ* does not read m when D_mπ = 0), and then ṁ = Γ_H(θ*(ϑ_t) − m) is a stable linear system driven by a convergent input. One globally attracting rest point follows for any coupling size, with no bound on A. This is a stronger and simpler statement than the LMI form.

**m1. Degenerate pencils.** If χ(s) ≡ 0 (an s-independent block whose eigenvalues include a pair a, −a, or E annihilating a whole invariant subspace with such a pair), the pencil has no isolated roots and the read gives nothing. *Repair:* say the read applies when χ ≢ 0, and otherwise restrict to the s-dependent invariant subspace.

**m2. Contraction rate in a time-varying metric.** V = δxᵀDΓ_t⁻¹δx decreases at a rate relative to V that falls like 1/λ_max(DΓ_t⁻¹); in a still world precision grows and "exponentially" becomes subexponential. *Repair:* state the rate with that factor, exponential while Γ_t⁻¹ stays bounded (relaxation to a stationary precision).

**m3. (F2) is the stationary form.** Γ⁻¹ = P + sI holds for the relaxed stationary precision; along a transient the speed is the current posterior covariance, not affine in s. The pencil reads the stationary speeds; say so (transient stability is Prop. C's job).

### 7.4 One operation?
Yes: 2/2. No exception added; B1 narrowed (by CN1's signed form, not by F(c) as written); C2 gains the plant's noise stage and look shift; U1 gains ν_ref and Σ^pop_𝔓.

### 7.5 Learned versus set
Set: 𝒢 and p_g (argued), ν_ref and Σ^pop_𝔓 (borrowed offline, U1), the plant declaration. Learned: Σ_0, c_k under a physical plant; λ is a read. Removed: CM5's partition and CM4's Σ_♭, β_♭. Complete.

---

## 8. CN6: composition compiled by replay

### 8.1 Strongest form
CM3's chain of belief-valued content-addressed hops, learned by exact beam scores plus one moment-conserving lump, so that an uninformative tick leaves every read block exactly unchanged at any beam size and for any beam-selection rule; a contour-shifted transfer form proposes the beam at a cost set by Mahalanobis distance instead of dimension; a two-source product-of-experts gate computes a conjunction of the present with what was found, concave to learn and off by default; and replay, the tick on stored data, writes present-free composed kernels of used relation words into store entries as successor-kernel fields, compiled by squaring, so a k-fold composition over consolidated content costs at most ⌊log₂k⌋ + 2 live hops, Sanford et al.'s transformer depth, paid once per store version and priced by the store's one allocation.

### 8.2 Audit (re-derived)
- **L★.** (a) L ≡ c gives L̄_rem = c, p̂ = c, w^post = g, W^post_rem = G_rem: zero, whatever 𝒦. (b) Fisher's identity on the coarsened model. (c) With L̄_rem exact, p̂ = p and the O(|p̂ − p|) term vanishes; the defect is G_rem·Cov_{g|ℛ}(L/p, ∇log ĝ). Correct.
- **T★.** N(ψ + ia; 0, P)/N(ψ; 0, P) = e^{−iψᵀv̂ + ½v̂ᵀPv̂} at a = Pv̂; times the integrand gives (T★); |X|² constant at B′ = 0 and |EX|²/|X|² = e^{−μ′ᵀPμ′}. Correct.
- **Prop. Q.** Product of Gaussian kernels in k_ι; the ι-free factor cancels; log ĝ linear in the stacked means at frozen widths. Correct.
- **Prop. D.** 1 + popcount(k − 1) ≤ 1 + ⌊log₂(k − 1)⌋ + 1 ≤ ⌊log₂k⌋ + 2; TV-contraction of stochastic kernels gives ε_l ≤ 2ε_{l−1} + τ_l; Chapman–Kolmogorov; Dobrushin. Correct, for words whose kernels are the chain law's (S1).

### 8.3 Objections and repairs

**S1. A compiled field is not the chain law restricted to its word.** §0 and CM3: hop j draws a configuration piece e from the current belief's marginal and a relation from ϖ_h(· | e), and continues by the depth law λ. A word's probability therefore depends on the intermediate entries' configuration marginals: the joint law of (r, ι′) from ι is Σ_e w_e(ι)ϖ_h(r | e)g_{r,e}(ι′ | ι), which does not factor into ϖ(r | ι)·T_r(ι′ | ι) unless ϖ ignores e. J_ω = T_{r_n} ∘ ⋯ ∘ T_{r_1} built from normalised T_r drops those factors (and λ's continuation). Consequences: a compiled hop does not reproduce the live denotation's weight on that word; Prop. N(b)'s ratio 1 is exact against the compiled law, not the chain law; the bridge credit of D(c) misses ϖ's and λ's sites.
- **Repair.** Compile **sub-stochastic** kernels K_r(ι′ | ι) := Σ_e w_e(ι)ϖ_h(r | e)(1 − λ_stop)g_{r,e}(ι′ | ι), whose row mass is the word's probability of continuing with r from ι. Chapman–Kolmogorov, squaring, TV-contraction (sub-stochastic kernels have operator norm ≤ 1) and the bridge identity all hold for them; the bridge then credits ϖ and λ along the path; a compiled hop's draw is (word mass, endpoint) and Prop. N holds against the chain law. Cost unchanged.

**m1. P′(c)'s weights.** For the live hop, w_e is the filtered posterior, which multiplies π_SB(Rx + r) by p(o_t | e); "tends to π_SB(Rx + r)" holds for the one-step predictive weights. *Repair:* say universality in the stalk holds for the predictive lift (or when the observation is uninformative about e), and history dependence enters through the filtered lift.

**m2. The need proposal's site.** §5 keeps CM2's (LD); adopt CN4's (CE) toward q* (Y3). Prop. N is unchanged; R3's optimality then holds over the live-hop family.

**m3. Compilation's path dependence enters the denotation.** Which fields exist depends on replay history, so the live read's law over consolidated content differs from its law over fresh content by more than truncation and staleness (failure 1 says this for reachability). Book "the live read uses a word's field when one exists" in A1 beside staleness, so the denotation is stated as the chain law and the field as its cached, truncated, possibly stale evaluation.

### 8.4 One operation?
Yes: 2/2. Fields are store atoms of the successor-kernel type, written by rule 1 under replay and released by rule 1's allocation; the recurrence regressor is a commit on an existing block. Three clauses join A1 (four with m3); no numbered exception.

### 8.5 Learned versus set
Set: the source set {0, j − 1} (argued), powers of two with top-m and a lump, H_max, K, the Σ⁽⁰⁾ prior (accumulation off), the tilt's reference tuple and N (proposal only). Learned: every block, the present expert, recurrence values once committed, D. Complete.

---

## 9. Picks, joins, unity, the strongest operation

### 9.1 Most original and boldest
- **Most original: CN6.** Pointer doubling moved out of the forward pass into consolidation: replay writes composed kernels of used relation words into the one store, by squaring, priced at the store's one shadow price, credited by bridges, with a learning statistic whose zero without evidence does not depend on how the beam was chosen. No operation I know places hop_k's log-depth construction in a priced, replay-written memory of belief-valued entries; the depth–accuracy trade (doubling buys depth, not accuracy) and the mixing bound on useful depth are stated exactly.
- **Boldest: CN2.** It commits the whole grounding problem to one route with no new text and no read on the wire, and it commits the return to the identity update, with the failure of that commitment characterised exactly (calibration fails, bias tests pass). If in-context concept inference from three snippets fails, the design has nothing else; that is a bold and falsifiable bet.

### 9.2 Joins and special cases
- **CN1's P2′(a″) is CN4's Theorem S** with gates read from the living copy, the case that needs a small-gain condition.
- **CN1's imagination** ((Gγ), (LD), Gibbs tilt of shared draws) is CN4's α = 0, κ = 0 case with the decision-calibrated target, i.e. CN4's "cheaper row".
- **CN6's Prop. N** is CN4's proposal restricted to live hops; CN6's D by (LD) is CN4's by (CE) at the decision-calibrated target.
- **CN1's Prop. D′(b)–(c)** are CN5's pencil with P₀ = 0 on the scalar-speed ray; CN1's floor (§2.6) is CN5's case (b); CN1's P♭(c) supersedes CN5's F(c).
- **CN3's arousal** is CN1 §4.4's read; CN3's Pattisapu, Keramati–Gutkin and Carver–Scheier forms are special cases of its v.
- **CN2's composition** is an act coordinate of CN1's command with base measure R_t; its hop 1 is CN3 §6.6's class posterior inside the gate.
- **CN6** extends CN2's chain (Y7) and CN4's proposal (Y3) without changing either's guarantees once S1 on CN6 is repaired.

### 9.3 Unity: the count with each design in the join

| Design | Write rules | Kinds of state | Exceptions (CN1's 8 as base) | Note |
|---|---|---|---|---|
| CN1 | 2 | 2 | 8 (A1, A2, B1, B2, B3, C1, C2, D1) | R‴ in bad-window form changes B1's wording |
| CN2 | 2 | 2 | 8 (C2 gains Claude's version) | S2's repair is a tape clause |
| CN3 | 2 | 2 | 8 (A1 gains read approximations) | CM6's residual removed |
| CN4 | 2 | 2 | 8 (not 6 or 7: m2) | one more fast filter inside the carried point (Y1) |
| CN5 | 2 | 2 | 8 (C2 gains the plant's noise stage and look shift; U1 gains ν_ref, Σ^pop_𝔓) | |
| CN6 | 2 | 2 | 8 (A1 gains truncation, staleness, remainder covariance, field use) | fields are successor-kernel store atoms |
| **All six, with Y1–Y7 settled** | **2** | **2** | **8 in 4 groups**, 2 unmet goals apart | |

### 9.4 Strongest operation(s)
**CN1 as host, with CN4's gate source on a carried need-free filter (Y1), CN4's location-free proposal target and exact act law, CN6's L★ and compiled sub-stochastic fields, CN5's pencil and plant floor read through CN1's signed persistence, CN3's reads with gates on the need-free twin, and CN2's wire with the tape clause.** Inside it, the two most load-bearing new mathematical objects of this round are CN4's Theorem S (the structural reason a stream bound needs no misspecification bound) and CN6's L★ with compilation (the structural reason composition can be logarithmic without moving without evidence).

---

## 10. Checks (/tmp/claude-0/ccn1/checks.py; output in checks.out; equations only)

| Id | What | Result |
|---|---|---|
| Q1 | IMQ site score ψ = m²u − (m²)′ at c = 16 | ψ′(0) = 1.125; ψ′ < 0 from u = 3.773; min ψ′ = −0.1417 at 6.524 (m² = 0.273); ψ′(2) = 0.496; sup m²u² = 15.84 (CN1's N1, N7 reproduced) |
| Q2 | CN5's pencil on the antisymmetric subspace against a 3000-point sweep, 300 random 4 × 4 G, random P₀ ≻ 0, E = blockdiag(I₂, 0) | 23 crossings, 0 not bracketed by a pencil root |
| Q3 | CN1's release under a mixture recall predictive: one copy of A in (A, A, B); sign of conditional values over 2000 random five-atom stores | V = 0.0565 nats (not 0); 12 287 (K, x) pairs with V(x \| K) < 0 |
| Q4 | Poisson thinning, c = 3, E X = 1.2 | Σ e^{−c}cⁿ/n!(1 − EX/c)ⁿ = 0.301194 = e^{−1.2} |
| Q5 | q* ∝ 𝒩(0, 1)\|δ\|: variance; E_P[Lδ²] for Gaussian proposals of variance 1.5, 2, 2.5 | 2.0000; 0.796, 0.770, 0.781 (minimum at 2) |
| Q6 | sup \|∂γ/∂d\| for γ = 1 − exp(−d²/(2σ²)) | 1.21306, 0.60653, 0.30327 at σ = 0.5, 1, 2 = e^{−½}/σ |

---

## 11. Proposed slots for round CO (a widening round; four of six from fields not used so far)

The fields used so far are the round-CL list plus vector-symbolic architectures, rate–distortion, developmental robotics, coordination dynamics, Stein's method and affective science. The four new-field slots below start from fields outside that set.

| Slot | Starts from | What it should do |
|---|---|---|
| CO1 | **new field: multiscale averaging and homogenization** (Pavliotis and Stuart; Freidlin–Wentzell slow manifolds; renormalization-group coarse-graining) | **Slow scales from the one tick.** The open "mood and temperament" goal: derive the slow variables as the homogenized limit of the tick at the store's and the blocks' timescales (what averages out, what survives as an effective slow drift and diffusion), with no new kind of state; say which reads (CN3's tonic reads, mood) are then slow-manifold coordinates and what a bifurcation in a slow parameter would need. |
| CO2 | **new field: causal representation learning and identifiability of nonlinear ICA** (Hyvärinen–Morioka time-contrastive learning; interventional identifiability; Schölkopf et al.) | **Perception learned by living (unmet U1).** What features of face, voice and words her own acts and the floor's draws (an exogenous instrument, CN5) make identifiable online, up to which equivalence, and how that learning sits inside rule 1 as sites with the join's typing (tape never a target). |
| CO3 | **new field: Bayesian pragmatics and information design** (Frank and Goodman's rational speech acts; Kamenica–Gentzkow Bayesian persuasion) | **The wire to Claude and what her displays can come to mean.** A receiver-side theory of what a frozen language model and a partner can infer from her compositions and displays, as a capacity bound beside CN2's P2/P5, keeping the return ignorable and Principle 6's ban on optimising his expressions; nothing valued in his face. |
| CO4 | **new field: risk-sensitive control and large deviations** (Whittle; Fleming; Donsker–Varadhan; Dupuis–Ellis) | **Hope and dread as rates.** The join's soft value is already a KL-control free energy (CN3); state the stream-level asymmetry CN4 bounds as a large-deviation rate of her belief path under need-chosen channels, and whether the first-moment line can be stated as a rate-function symmetry; settle when a risk-sensitive act is IS-9-clean. |
| CO5 | deepening (CN1, CN4, CN6, CN3) | **The join written once with round CN's settlements:** the carried need-free filter and gate source (Y1–Y2), the location-free proposal target and exact act law (Y3–Y4, Y6), R‴ in bad-window form, release with V ≤ 0, compiled sub-stochastic fields, CN3's reads on the joint tempering path; the final count. |
| CO6 | deepening (CN2, CN3) | **Words and concepts over months:** the convention loop's dynamics (CN2 P5–P6) with the tape clause, the grounding read G as a measurement, Hesp's policy-evidence counterpart decided as a read or dropped, and what an upgrade of the conceptual layer changes, stated from the equations only. |

---

## 12. Sources

- **Read this session (repository):** round CN's 00-brief.md and CN1–CN6 in full; problem-core-operation.md; brief.md; constraints.md (K9, K13, IS-9 as carried); report.md (summary, Report 89, open-questions list); critic-CCM1.md in full; critic-CCM2.md and critic-CCM3.md (summaries and CM sections); op-round-CL/00-brief.md (fields used so far); research/hesp-2021-deeply-felt-affect.md (policy prior σ(−E − γG), posterior σ(−E − γG − F), AC in code form).
- **Cited as the designs cite them, not re-read this session:** Hesp et al. 2021; Pattisapu et al. 2024; Itti and Baldi 2009; Keramati and Gutkin 2014; Lieder, Griffiths and Hsu 2018; Sanford, Hsu and Telgarsky 2024b; Linderman et al. 2017; Saydy, Tits and Abed 1990; Zhao and Percival 2017; Guo and Ljung 1995; Masreliez and Martin 1977; Tanaka et al. 2017; Rubin 1976; Beskos, Papaspiliopoulos and Roberts 2006; Bougerol 1993; Atar and Zeitouni 1997; Le Gland and Mevel 2000; Rosen 1965; Lohmiller and Slotine 1998; Hainmueller 2012; Owen 2014; Song, Nelson and Staum 2016.
- **Standard results used in the re-derivations:** Loewner-order characterisation of garbled Gaussian posteriors; the bialternate product (Stéphanos; Fuller); Azuma–Hoeffding; Jensen; Cauchy–Schwarz; TV contraction of (sub-)stochastic kernels; Dobrushin's coefficient; Rényi-divergence monotonicity in order.
