# Critic CCY1, round CY: mathematics and internal consistency

Critic CCY1, round CY (deepening; full pace), 2026-12-14. Angle (00-brief.md, Critique): mathematics and internal consistency. That covers shapes, well-definedness, claimed derivations and special cases re-derived, stability, and what is learned versus set. All six designs are reviewed.

| Design | Serious | Minor | Fatal |
|---|---|---|---|
| CY1 the join with need as a recorded response | 4 | 4 | no |
| CY2 the gate is a response, keyed to its readers | 1 | 4 | no |
| CY3 one log-ratio, three ledgers | 2 | 3 | no |
| CY4 the lifted polytope and the switched label | 2 | 3 | no |
| CY5 first-passage arcs and their cold limit | 2 | 3 | no |
| CY6 one family of bounded-branch memories | 2 | 4 | no |

**Picks.** Most original: **CY3**, for the mark as a log-ratio that is invariant under shared Bayes, bounded per path by a Brascamp–Lieb envelope. Boldest: **CY2**. It moves the gate from the write to the read and holds every gate outside a block's readers at 1, which removes most of CX6's machinery and contradicts three sibling designs.

**Read (binding).** Round CY's 00-brief.md. problem-core-operation.md. constraints.md §§1–3 with the 2026-12-01 annotations. The IS-9 table of problem-internal-state-v2.md. report.md's summary after round CX and Report 100. CX6 §§0–0.1. The CY-slot tables of critic-CCX1.md, critic-CCX2.md and critic-CCX3.md. All six designs CY1–CY6 in full (CY1 §§0–5 closely; §§6–11 skimmed).

**No validation was run.** Three short symbolic or numerical checks are in /tmp/claude-0/ccy1/:
- c1.py: CY3's envelope, the segment claim and common broadening;
- c2.py: CY5's cold limit with presence weights below 1;
- c3.py: the vertex count of CY4's gate polytope.

A one-line check of CY6's prior normalisation was also run. Each check evaluates a formula on fixed or random numbers. None models her, another party or a situation. No web search was run and nothing was downloaded.

---

## 0. The one fault line this round exposes

Four designs choose a constant c_j for how a site gated by a need j outside a block's reader set R(b) enters that block. CY2's Prop. DISSOLVE settles the mathematics: a rule is counterfactually free of μ_j on every path iff it is constant in μ_j. Any constant c ∈ [0, 1] is admissible. c = 1 takes the most information and has no positivity corner.

| Design | c_j for read content | c_j for design statistics / structure | Consequence |
|---|---|---|---|
| CY2 | 1 | 1 | one record per block; no corner; no second moment pair |
| CY1 | thinned by the full G_s(μ) (not constant) | 0 (R-sites only) | read content is need-shaped per path; design statistics are locked in where every site is gated |
| CY3 | 0 (RT(f)) | 0 | per-path need-free; an all-gated block read at zero deficit gets no content at all |
| CY6 | as the host decides | 0 (the selection tier) | two tiers; the selection tier is frozen in the corner while the belief tier sharpens |

I re-derived DISSOLVE (a)–(c): linearity of the expected thinned message, and invariance iff the rule is constant. It holds as stated. So three of this round's serious objections (CY1 S1–S2, CY3 S2, CY6 S1) share one repair: adopt CY2's site rule (RK). One more objection, CY2's own S1, concerns where RK's per-path claim stops. Under RK, CY1's read/design pair and CY6's belief/selection pair coincide on every block with R(b) = ∅. The second moment pair is then needed only for blocks with R(b) ≠ ∅, where RK thins inside the label and the two again coincide. So the family loses a field rather than gaining one.

---

## 1. CY1: the join with need as a recorded response

### 1.1 Strongest form
One clause (RT′) reconciles CX6's RT(b) and RT(e): a gated site reaches a class-2 reader only as a recorded Bernoulli response on the tape, at weight 1. This makes the class-2 posterior a function of the kept record (its D1). Design statistics, lasting abundance, retention and the share read only R-sites at R-moments. That closes the second-order label route of CX6 by construction (Prop. N′).

The memory family has five coordinates, with ℛ♯^R and CX5 as stated corners. Its share law (SHARE) composes the survival law with Fixed-Share's floor. Its novelty comparator is checked against the *best* branch.

The certificate adds the gate's derivative as a bounded box and uses one common r by LP. The box bound L_{μ,k} = e^{v̄}(Lip c_k + c̄_k·Lip V_θ) is correct: α ≤ e^{v̄} and β ≤ c̄e^{v̄}. Because the storage is common, integrating the differential bound along a segment is valid, so CY1's incremental claim is sound where CY4's mode-dependent one is not (§4, S2).

The ledger is restated as four law-level reads plus the satiated-life increment. All 34 serious objections are placed. The count stays at 2 write rules and 2 kinds of state, with 8 exceptions folded and 14 apart (19 with every clause apart).

### 1.2 Repairs that hold
- **CCX1 S1 on CX1 (causal typing).** It holds: responses per sample on [σ]⁻ give sequential MAR.
- **CCX1 S2 on CX3 (per-mode LP).** It holds.
- **CCX1 S1 on CX3 (gate derivative).** It holds, as a box, which is looser than CY4's level-bounded polytope but valid.
- **CCX1 S1 on CX4 (normalisation).** It holds for fixed witnesses only (S4 below).
- **CCX1 S1 on CX2 (path versus law).** It holds.
- **CCX3 S2 on CX5 (physics-only self-index).** It holds.
- **The share-law corners.** D7's checks are right.
- **FL′.** π ≥ ε_b gives n^R_i ≥ ε_b(u_b)_i after an R-reactivation; re-derived.

### 1.3 Objections

**S1 (serious). Read content and read abundance carry past need per path, against the claim "no type-(iii) mark".**
- (RESP) thins a class-2 site by the full G_s(μ_t), including needs outside R(b). (CAP) then puts the thinned likelihood into r_i, and (SEL) carries it into the read abundance n ← (1 − π)r + πu_b.
- So for R(b) = ∅, n_i and (θ_i, P_i) are functions of μ_j's past for every j: a different μ_j path flips R_s on the band of U between the two gate values (DISSOLVE (a), "only if").
- These are branch weights moved by gated sites and read at zero deficit, which is CCX3 S2's type (iii) exactly. CY1's own G⁵ admits it ("by sampling in their read moments and read abundance"). Yet Prop. N′ and §5 say type-(iii) marks are closed "at once", and §1.2 answers CCX3 S2 as repaired. The two statements contradict each other.
- The same root breaks (L1): with unpriced responses whose base is a point mass (CY1's D3), the habit's later base laws differ between the two lives. So KL(P•‖P⁰) over the life is not E•[Λ_T(1)] over the priced draws. It is infinite.

*Repair.* Take CY2's RK for every class-2 reader: hold gates outside R(b) at 1 and thin only inside the label. Read and design moments then coincide on every block, Prop. N′ extends to content, (L1) becomes the exact life KL, and the second moment pair disappears. The core (a recorded response, never a weight) is kept.

**S2 (serious). The lock-in that CCX1 S2 (on CX1) raised is renamed, not repaired.**
- (RT-c) types design statistics "missing" where every site type of b is gated and R(b) = ∅.
- §2.3 then states the residual itself: "its content stiffens without a jump". The design clock never advances, and the only revisions are q·Δ, κ·δτ̂ or a commit split.
- That is CCW3 S1's and CCX1 S2's lock-in, now with an empty statistic in place of a frozen one.

*Repair.* As S1: c_j = 1 outside R(b) gives every untainted site type positive response probability whenever any reader of b is non-zero (CY2 Prop. POS♭, re-derived). The corner is then only a world that presents no site, which is `own.time`'s place.

**S3 (serious). (NOV) sums posterior log-ratios, so recruitment fires on stale evidence.**
- The statistic is Σ_{since birth} log(r^R_0/max_{i≥1}r^R_i).
- r^R_{i,t} ∝ n^R_i e^{ℓ^R_{i,t}} is a posterior that already carries past evidence through n^R.
- Under "carry", one datum that leaves slot 0 at odds 2:1, followed by data that fit every branch equally, adds log 2 on every later tick. The threshold log((1 − ε_N)/ε_N) is reached with no new evidence, and the least-abundant branch is evicted.
- That reopens CX5 S1 (displacement without novelty) on a slower clock. D8 tests one tick only, so it cannot show this.

*Repair.* Use the current design log-odds of slot 0 against the best branch, as CY6 does, or a CUSUM of per-tick log-*likelihood* ratios ℓ^R_0 − ℓ^R_best (a Shiryaev–Roberts or Page statistic). Either is a function of R-sites, so N′ is unchanged.

**S4 (serious). (SYNC¹) is normalised only for fixed witnesses, but (TOK) chooses witnesses by t_i.**
- (TOK) sets W̃_j(t_i) = the last event of j at or before t_i − d_min. So the "density" in t_i uses different arguments on different stretches of t_i.
- Example: one arc fired at 0, the other at 1, at ω ≡ 1 with no leak. The site is f_1(t) on (0, 1) and f_1F_2 + f_2F_1 after 1. Its integral is 1 + F_1(1) > 1.
- D5 checks fixed witnesses only. CCX1 S1 on CX4 is therefore repaired only for a static parent set. CY5 shares the flaw (§5, S1).

*Repair.* Write each node as a conditional intensity piecewise in its set of arrived tokens: λ_i(t) = p_S(t)/S_S(t) on stretches of constant S, with likelihood Π exp(−∫λ)·λ(t_i) (Andersen, Borgan, Gill and Keiding). CY5's (RS) already does this for restarts. The max-plus release map and the roots are unchanged.

**m1.** The witness-jump event (W(t) = t ∧ W(t − 1) < t − 1) is silent at a step up during a hold. CY5's C5 shows this, and I re-derived it: a hold refreshes W every tick. *Repair:* CY5's rise start ε = β(1 − β_{−1}).

**m2.** At capacity, (NOV) still erases the evicted branch from 𝒬⁺; §2.4 says so. *Repair:* CY6's dormant set, at no extra rule (§6).

**m3.** In CERT^σ(a), W(z) = max_v‖z_v‖/r_v indexes the storage by mode v, while r is a vector over blocks. *Repair:* max_b‖z_b‖/r_b.

**m4.** (CERT^σ)(b) reads slopes from Γ^∪ on the union. CY4 shows the storage-weighted Γ^S is tighter (2.0 against CX3's X1). *Repair:* adopt Γ^S.

**Join count.** 2 write rules, 2 kinds of state, 8 exceptions folded and 14 apart, as claimed. With S1 repaired the index root *loses* the design moment pair on every block. The NO-EDGE certificate is the held/fed special case of CY4's Prop. NI.

---

## 2. CY2: the gate is a response, keyed to its readers

### 2.1 Strongest form
- **Prop. DISSOLVE.** Outside the label, "response, tempering or weighting?" has no content: every per-path rule is a constant, and 1 dominates. Inside the label, the gate is a response by thinning on a site-keyed uniform. Its expectation is the tempered message (Rao–Blackwellisation, as in Wager et al.), and per path it is a Bayes posterior of its own record.
- **Prop. ANY.** One record per block, so every measurable functional is free of needs outside R(b) per path, including nonlinear ones (age with resets, mass, labels). This removes CX6's second label, typed resets, need-free centre, retired branch and (DES) from the reference. It also answers CCX1 S3 on CX1 at the root.
- **Prop. NEST.** Records nest across labels through the shared uniform; re-derived from G_s(μ^{⟨R′⟩}) ≤ G_s(μ^{⟨R⟩}).
- **Prop. POS♭.** No positivity corner.
- **Prop. COMMIT.** Readers that change are refitted from the store with regenerated uniforms.
- **Prop. EST.** Rubin's first tier versus off-policy estimands, placed correctly.
- **Count.** 0 learned parameters. The index root loses fields.

### 2.2 Repairs that hold
- **CCX1 S1–S3 and CCX3 S1–S2 on CX1.** These hold, apart from the proviso in S1 below.
- **CCX2 S2 on CX6.** The (DES) weight becomes a row; this holds.
- **CCX1 S1 on CX6.** The repair offers a declared β̄ or a per-mode LP. Only the LP is a real repair (m4).
- **CCX3 S1 on CX6.** RT♭ replaces RT(b) and RT(e) with one sentence; this holds.

### 2.3 Objections

**S1 (serious). Prop. ANY's counterfactual claim fails for R(b) ≠ ∅: μ_{R(b)} carries other needs' pasts through her body.**
- The induction concludes that "𝓡_b(t) is a function of (W, U, μ_{R(b)})", and treats μ_{R(b)} as if it were free of μ_j.
- But μ_k = 1 − exp(−c_k(x^•_𝔅)e^{v_k}) reads her *actual* body. Her body moves with her acts, (BODY)'s K(x)ψ(u), and her acts are tilted by μ_j.
- So rewriting μ_j's past, with W and U held fixed, changes μ_k's path and hence which k-gated sites block b took. A k-gated reader evaluated at μ_j = 0, μ_k > 0 then reads a record that depends on j's past.
- The statement in §0 ("counterfactual: … rewriting a need's whole past leaves the memory unchanged … for every need outside R(b)") is false as stated. It holds for R(b) = ∅, where no gate enters.
- Under the line's reading this route is Prop. B's body corner, so IS-9 is not breached. But Prop. Z♭ lists that corner only "inside open needs' tilts", not inside responses.

*Repair.* Restate ANY as "free of μ_j given the realised μ_{R(b)} path", and add "the body corner through responses inside the label" to Z♭'s route list beside the tilt corner. Nothing else changes: blocks with R(b) = ∅, which are all the act reads at zero deficit, stay need-free per path without proviso. CY4's Prop. NI with the body as a cut checks exactly this.

**m1. Prop. LAZY needs data frozen at their time stamps.**
- A site whose datum is a residual against another block b′ (§2.3's taint) depends on b′'s state when it is computed.
- If b's step is deferred, the residual must be read against b′'s *time-stamped* state, or the order invariance fails.
- *Repair:* store residuals at formation, or store b′'s moments per tick in the store.

**m2. Prop. COMMIT's "exactly the record it would have gathered" needs two more things.**
- It needs the gate history μ_t to be stored, since the gates are not functions of the store alone (S1).
- It needs refits to cascade to every block whose sites are tainted by b.
- *Repair:* state both. The store already keeps "gates as computed" in CX6's schema, which should be cited.

**m3. The certificate's "finite set of response patterns" is 2^{#site types} per block.** It is finite but exponential. The per-mode LP should run over *visited* patterns, as §5 says, and the all-patterns claim should be dropped.

**m4. CCX1 S1 on CX6 is offered two ways, one of which is not a repair.**
- One is a declared information ratio β̄ per site type. That is the assumption CCX1 showed is not implied (K10: γ/m up to 1 000).
- The other is the per-mode LP.
- *Repair:* keep the LP as the verdict and make β̄ a row.

**Join count.** 2 write rules and 2 kinds of state, with fields removed. Exceptions stay at 8 folded and 14 apart. RK is a row of the generalised-Bayes step, and the uniforms are regenerated from site identities, so nothing is stored.

---

## 3. CY3: one log-ratio, three ledgers

### 3.1 Strongest form
The design separates three objects and says what IS-9 asks of each:
- **The increment.** It is exactly 0 per path at zero deficit. Its Möbius dividends vanish whenever a member of their label is closed, and Shapley shares follow.
- **The record ledger.** It is the exact per-path life log-ratio. KL = E•[Λ_T(1)], with a martingale remainder. Rényi bounds use an essential supremum or a virtual filter, and the realised loss has an odometer.
- **The mark.** The log-ratio between a carried copy and its need-free copy. Shared Bayes is an isometry of it in the Hilbert metric, a common kernel cannot raise its divergence, and a Brascamp–Lieb envelope falls as 1/λ_min of shared information.

I re-derived:
- (MÖB) and the closed-member cancellation;
- the per-need Rényi formula;
- Prop. L(b)–(d);
- the reverse-direction ESS: E•[ω²] = e^{A(η)+A(−η)}, so ESS = exp(−D₂(P⁰‖P•));
- the interpolation step of (BLE): g(0) = g(1) = 0, so g(α) = ½α(α − 1)g″(ξ) for some ξ ∈ [0, α];
- the trace bound tr((P^∅)⁻¹ΔP(P^∅ + tΔP)⁻¹ΔP) ≤ ‖ΔP‖²_F/λ²_min for ΔP ⪰ 0.

I also checked that common broadening never raised the envelope in 3 000 random 2-D cases (c1.py), so PM(c)'s "only gated writes raise it" survives that test.

### 3.2 Repairs that hold
- **CCX1 S1.** Path versus law: Prop. L. This holds.
- **CCX2 S1.** The credit and the narrowing of the claim. This holds.
- **CCX2 S2.** Propose–test–release is a correct reading of (ACC^𝔈), with ⊥ as occlusion. This holds.
- **CCX3 S1.** The increment is separated from the ledger. This holds.
- **CCX1 S2.** It holds only in the linear-Gaussian case (S1 below).
- **CCX3 S2.** It holds, at the price in S2.

### 3.3 Objections

**S1 (serious). PM(a) is an isometry only when both copies receive the same likelihood factor, and the join's step linearises at each copy's own centre.**
- CX6's ℛ♯ conditions "at each component's centre". CY6 lists "Laplace on non-conjugate sites in both tiers". So for any non-linear-Gaussian site, q• and q^∅ receive Gaussian factors built at different centres.
- Those factors differ by a term in the very mark being tracked (through the Hessian and the gradient at m• against m^∅). So φ′ ≠ φ + const, and (BLE)'s Δu_b and ΔP_b move under "shared" evidence.
- PM(e) books only the collapse in A1, not the linearisation. The headline "a log-ratio that shared evidence cannot move" is exact only for linear-Gaussian sites.

*Repair.* Two options:
- Linearise both copies at the need-free copy's centre, the R-centre the join already carries. The factors are then identical, and PM(a) holds exactly for the projected step.
- Or bound the per-site change of (L_b, ΔP_b) by Lip(∇²log ℓ_s)·‖m• − m^∅‖, and add it to PM(d)'s list of envelope-raising events.

The core (the log-ratio as the per-path object) is kept.

**S2 (serious). RT(f) is the c = 0 vertex of DISSOLVE, so it locks in the all-gated R(b) = ∅ block, and a per-path need-free alternative with more information exists.**
- §5.4 states that such a block "receives no content" until a commit split or `own.time`'s Δ.
- CY2 shows that taking gated sites at constant weight 1 is equally need-free per path for R(b) = ∅, because no gate value enters. That removes type-(iii) marks just as RT(f) does, and gives content.
- RM(d) prices the exclusion as variance "never bias", which is correct. But since c = 1 is also exact per path, the price buys nothing.

*Repair.* Replace RT(f)'s "sites with supp G_s ⊆ R(b)" with CY2's RK ("taint inside R(b), gates outside R(b) held at 1"). RM(a)–(c) go through unchanged, with "ungated" read as "taken at a constant". The mark object (§5) is then needed only for class 1 and for blocks with R(b) ≠ ∅.

**m1. (BLE)'s mean m_t is not on the segment between the two means, and α > 1 extrapolates past q•.**
- m_t = (P^∅ + tΔP)⁻¹(h^∅ + tΔu) is a matrix-weighted curve, off the segment in 3 000 of 3 000 random 2-D cases (c1.py).
- For t ∈ (1, α] it leaves the hull of the two means altogether. So "both means lie in 𝒳_b" does not put m_t in 𝒳_b.
- *Repair:* define L_b as the supremum over the tilt curve {m_t : t ∈ [0, α]} (computable in closed form), or state (BLE) for α ≤ 1 and KL.

**m2. (BLE) also needs ΔP ⪰ 0, so that q_t stays strongly log-concave for t ∈ [0, α].**
- This holds for gated *additional* evidence and is preserved by common broadening (inversion is antitone).
- It fails for any mark that lowers precision, such as a gated tempering below 1 inside a label. Then D_α can be infinite for large α.
- *Repair:* state the condition, and use Hilbert-metric or KL bounds otherwise.

**m3. Prop. F's comparison "on paths where her gates stay 0 after t₀" conditions on a need-dependent event, so the law-level inequality does not follow as written.** *Repair:* state it for the third life (all routes off after t₀) against the never-needy life. That is what the strong data-processing argument proves.

**Join count.** 0 rules and 0 kinds added: 2/2, with 8 exceptions folded and 14 apart. RT(f) is folded into C1, or 15 apart under the per-sentence convention. With S2 repaired, RT(f) disappears into RK.

---

## 4. CY4: the lifted polytope and the switched label

### 4.1 Strongest form
- **The lift.** Each gate enters the certificate as a polytope of (level, slope, slope) tuples whose slope is bounded *by the level*. The closed-loop Jacobian is multi-affine in the tuples, so it lies in the hull of vertex products. I re-derived α = e^{v}(1 − μ), β = (1 − μ)(−log(1 − μ)) ≤ min(μ, 1/e), and the multi-affinity. K5's loop is read correctly as 1.5.
- **Prop. L(d).** The frozen polytope still gives the state bound, by the exact quasi-LPV identity. That is the published LPV fact, credited.
- **The hierarchy.** Union radius ≥ common r ≥ mode-dependent r_q ≥ JSR. I re-derived each step, and Z3's 1.08 / 1.08 / 0.935.
- **Prop. NI.** IS-9 as noninterference on the labelled union graph across commits. It catches switched taint chains, including CQ1's historical breach, which per-tick checks miss.
- **Commits as hybrid jumps.** Every result is a read: 0 rules, 0 kinds.

### 4.2 Repairs that hold
- **CCX1 S1.** The gate derivative is in the lifted polytope; this holds.
- **CCX1 S2.** Per-mode storage is the verdict; this holds.
- **CCX2 S1.** The CQ1/CQ2 relation: CQ's condition at point-mass vertices is the ℓ = 1 path-complete quadratic. That is right.
- **CCX3 S1.** Noninterference is an equality, not a decay. It holds, with the gap in S1 below.

### 4.3 Objections

**S1 (serious). Prop. NI misses implicit flows through the switching signal, so "never passes falsely" is false.**
- 𝒢^∪ is the union of per-mode *data-flow* graphs. Which mode is active is itself a value: the reactivation set R, the branch label β, the rung, and RK's thinning bits.
- Those values can depend on a j-tainted node. Take mode 1, in which act ← x, and mode 2, in which act ← y, with the mode chosen by the sign of a j-tainted coordinate z. Both x and y are j-free.
- The union has the edges x → act and y → act and no path from j's sources, yet the act depends on j's past through z.
- This is Denning's implicit flow. Gate labels P(e) cover only the switches that *are* present gates.

*Repair.* Add, for every switching variable σ, edges from each node that determines σ to every node whose update differs across σ's values. These are program-counter labels, as in Denning 1976 and the Volpano–Smith–Irvine type system. Cut nodes stay cuts. The check remains one reachability per need per epoch, and it then never passes falsely.

**S2 (serious). Prop. INC(a) integrates a differential bound along a segment with a storage indexed by the state's region.**
- (M)'s storage W_q depends on the automaton state q, and in Prop. R, q is the state's region. Points on the segment between two trajectories lie in different regions, and their successors lie in different q′.
- So W_{q(z)} is discontinuous in z, and the integrated inequality does not follow: the Finsler-type argument of Forni and Sepulchre needs a metric continuous in the state.
- INC(a) holds with the *common* storage (C). That is also CY1's form, which is sound.

*Repair.* State incremental contraction under (C) on the lifted modes. Use (M) for the state bound and for rates within a region. Or require the jump condition W_{q′} ≤ W_q on shared region boundaries, the standard condition for piecewise Lyapunov functions (Johansson and Rantzer 1998), as an extra LP constraint.

**m1. 𝒫_k has 8 vertices, not "at most six", whenever μ̄_k > 1/e.** The kink of β ≤ min(μ, 1/e) at μ = 1/e adds two vertices (c3.py: e^{v̄} = 1.5, μ̄ = 0.8 gives 8). That needs only c̄_ke^{v̄} > 0.459. It changes Prop. L(f)'s count from 6^{|K_b|} to 8^{|K_b|}.

**m2. In Prop. S, κ_T bounds the *unconstrained* JSR, not ρ̂_𝔄.** A cycle of N^∪ can need a mode sequence the automaton forbids, so S(b)'s "if κ_T ≥ 1 no comparison storage can certify" is false under constrained switching. *Repair:* compute the tropical bound on the product graph (automaton state × coordinate).

**m3. Prop. C(b): on held directions Π_eη_e over unboundedly many commits need not stay bounded.** "The store is bounded" gives an absolute bound after a refit, not a product bound. *Repair:* state W_{e+1} ≤ max(η_eW_e, C_store) for refits, which is a reset, not a multiplication.

**Join count.** 0 rules and 0 kinds: 2/2, 8 folded, 14 apart (15 with the certificate's condition apart). NI, the storages and the automaton are reads.

---

## 5. CY5: first-passage arcs and their cold limit

### 5.1 Strongest form
- **Events.** An event is a rise start, ε = β(1 − β_{−1}), with β = 1[v > H(t − 1)]. I re-derived Prop. IDE: a held input fires once, a ramp once, and a step up after a hold fires again.
- **Places and the evidence cap.** Places are a (min-plus, max-plus) pair of tokens, so Prop. CAP caps arc evidence per target firing.
- **Holding times.** They are inverse Gaussian first passages: positive support, additive along pooled drifts, and running from near-deterministic to a t^{−3/2} tail. I re-derived Prop. LC's Hessian in (a, ν) as negative definite by Cauchy–Schwarz. I also re-derived P3's moment map: ν = √(m/v), a = mν.
- **The site.** A continuous-time noisy-MAX/MIN with presence weights and a leak. For a fixed parent set its integral is 1: [Π(1 − ω + ωF̃) − Ω]/(1 − Ω) runs from 0 to 1. Restart gives non-monotone timing an exact renewal likelihood.
- **The act.** It reads only F^♮ and a survival bank, a generic functional with no menu.

### 5.2 Repairs that hold
- **CCX2 S1.** Event-level idempotency holds.
- **CCX2 S2.** The tropical bound is restated as a test of the method; this holds.
- **CCX3 S1.** It holds: the act reads only copy ♮.
- **CCX1 S1.** It holds for fixed parents only (S1).
- **CCX1 S2.** It holds only at presence 1 (S2).

### 5.3 Objections

**S1 (serious). (MAX) and (MIN) are normalised for a fixed parent set, but 𝒫_i is "the set of non-empty places at t − 1", which grows with t.**
- This is the same flaw as CY1 S4. With A_1 = 0 and A_2 = 1 at ω ≡ 1, the site is f_1 on (0, 1) and f_1F_2 + f_2F_1 after. Its mass is 1 + F_1(1).
- With ω < 1 there is a second gap: an arc whose place is empty contributes no factor (1 − ω_j). So ω_j never receives evidence of absence from firings it did not precede.
- C1′ checks a fixed 𝒫, so the life likelihood is not a proper one.

*Repair.* Use the counting-process form for every node, as (RS) already does for restarts. On each stretch of constant arrived set S, the hazard is p_S/S_S. The likelihood is the product of exp(−∫hazard) over stretches times the hazard at the event, with a factor (1 − ω_j) for each parent that is absent at the event. The roots, the release map and the cold limit carry over per stretch.

**S2 (serious). DQ′(iii) holds only at ω ≡ 1. With fixed presence below 1, the release law's rate function vanishes at every arc's own arrival, not only at the max-plus forward map.**
- The (MAX) sum contains ω_jf̃_jΠ_{l≠j}(1 − ω_l + ω_lF̃_l) ≥ ω_j f̃_j Π_{l≠j}(1 − ω_l).
- With T·log ω → 0 (CY5's own (iv)), T·log p_i(A_j + θ_j) → 0 for every j.
- c2.py: two arcs with means 1.0 and 0.889, tokens at 0 and 0.2, ω = (0.5, 0.5). At t = 1.0, which is the earlier arc's mean and not the max-plus release 1.089, ε²·log p = 0.029, 0.011, 0.0014, 0.0003 at ε = 0.3, 0.1, 0.03, 0.01, tending to 0. At ω → 1 it turns negative.
- So the cold release law concentrates on the set {max_{j∈S}(A_j + θ_j) : S ⊆ parents}, a min-max over present subsets. C4 tested ω ≡ 1.

*Repair.* Two options:
- State the limit as that subset set.
- Or let presence carry a tropical cost, ω_j = e^{−c_j/T} with c_j learned. Then the rate is min_S[Σ_{j∉S}c_j + C_S(t)], which recovers the max-plus map whenever absences cost more than the timing mismatch.

The second is more in the spirit of "one operation at two temperatures", because the presence weights then survive the limit instead of dropping out.

**m1. Prop. LC is shown in (a, ν), but the blocks are Gaussian in (log a, log ν).**
- In log coordinates, ∂²_u[u − (e^u − e^w s)²/(2s)] = −e^u(2e^u − e^w s)/s. That is positive for s > 2a/ν, so the site is not log-concave there.
- The unique mode carries over, since critical points are invariant under the reparametrisation. But prior × likelihood can be bimodal.
- *Repair:* state log-concavity in (a, ν), and run the Laplace or EP step there, or book the bimodality in A1.

**m2. Prop. PER's "functions of t that repeat" should read "functions of the horizon h".**
- Long-horizon bank members are T = 0 propagations of the recursion from the current tokens. They are periodic in h beyond the transient.
- As functions of t, they are periodic only if the world follows the recursion.

**m3. Under stationary noise, rise starts still occur at 1/3 per tick at fast slopes.**
- That is idempotent at the event level but still noise-driven. CAP caps its effect on learning, but the event stream feeding places is noisy.
- *Repair:* state the floor explicitly. A slope below the noise scale (C5′: 0.004) is then the commit's choice, priced by the accountable likelihood, as §3.2 says. This repair is a sentence.

**Join count.** 2/2, 8 folded, 14 apart (16 by per-sentence typing), as claimed. The latches, places and bank are carried statistics, and the arcs are blocks.

---

## 6. CY6: one family of bounded-branch memories

### 6.1 Strongest form
- **Two tiers on one set of slots.** Structure (abundances, births, promotions, dormancy, the age, the hazard's labels) is decided only by selection moments stepped on reader-typed sites. So "what lasts" is need-free per path with no second-order route (Prop. N), and CX6's retired branch, dual weight and reset table become a theorem.
- **Novelty and dormancy.** Promotion needs odds against the *best* slot (C1 reproduces K8 and lumps). Displacement sends a slot to a **dormant** set that never ages, with a recall barrier that grows with log|𝓓|, not with time (C2). That is the slot's "no erasure, no decay by clock".
- **Fixed-Share in information time.** I re-derived Birkhoff's coefficient for mixing with uniform: the image vertices give e^{Δ/2} = (1 − ε + ε/M)/(ε/M), so τ = (1 − ε)/(1 − ε + 2ε/M).
- **Physics-only self-index.** The phase-independence argument is sound. C4 separates following from echo.
- **One family.** Eight coordinates, with CW5, ℛ♯^R, CX5, Fixed-Share, MPP, Forget-me-not and run-length filters placed as settings.
- **Prop. P.** I re-derived the Ville step for a predictable weight sequence: M_n = Σ_{r≤n}ω_rΛ^r_n + (W − Σ_{r≤n}ω_r) is a nonnegative martingale. That holds while the budget W is not reset (but see S2).

### 6.2 Repairs that hold
- **CCX1 S1.** Novelty and dormancy; this holds.
- **CCX1 S2.** The family is written once; this holds, with m2.
- **CCX2 S1.** Credited.
- **CCX2 S2.** The information clock; this holds.
- **CCX2 S3.** It holds for structure. Content is left to the host (S1).
- **CCX3 S1–S2.** Per-subspace co-stimulation and the physics-only self-index; these hold.

### 6.3 Objections

**S1 (serious). The selection tier is the c = 0 vertex, so the all-gated R(b) = ∅ block keeps a corner, and the tiers drift apart there.**
- §3.7: the selection tier "stays at its initial slot; no birth, drop or promotion happens; its belief tier keeps conditioning, so its read sharpens with no release". That is CCW3 S1's unrevisable block, now with structure frozen and content stiffening.
- (PRI) drives the belief abundances with the selection tier's π, but (EV) moves them by every admitted site. So the belief read can concentrate on a slot the structural tier never promoted.
- The design delegates content typing to the host. Under CY1's thinning (RESP), the belief abundances read at zero deficit carry gated sites per path (CY1 S1).

*Repair.* Adopt CY2's RK as the site rule for both tiers. For R(b) = ∅, gated sites enter at constant weight 1, so the two tiers coincide (one moment pair, stored once, as §2 already allows). Prop. N extends to content, the corner disappears, and the family keeps every coordinate. The second moment pair survives only where RK thins inside a label, and there the tiers coincide again.

**S2 (serious). Resetting the age at a *drop* restarts the hazard's lifetime budget, so Prop. P and Prop. B′ do not hold per regime.**
- §3.4: "τ^R is reset only at promotion and drop, to the candidate's reader-typed exposure since birth".
- At a drop no change happened, yet the age falls from the regime's age to the candidate's short life. The survival law S_ψ(τ) is then re-entered at high hazard.
- Prop. P restarts Ville "at each promotion or drop", so each drop re-grants a fresh budget W = H_∞/(1 − π_max). The false-promotion probability per regime is then at most (number of drops)·ϰ, which is unbounded. So E|𝓓| is no longer bounded by the number of novelties, and B′'s "finite for life" fails.

*Repair.* Reset τ^R only at promotion. At a drop, book the interval as survival and keep the age running, as CW5 did for a rejected fresh branch. Ville then runs once per regime on one telescoping budget, and Props P and B′ hold as stated.

**m1. (PRI) does not conserve mass when the candidate holds mass.**
- Σ_𝓘 n̄_i + n̄_f + π = 1 + (1 − π)ε_t n_f. Checked: 1.054 at n_f = 0.2, ε = 0.3, π = 0.1.
- *Repair:* the floor mixes within the retained mass, ε(1 − n_f)/|𝓘|. ST′(a) is unchanged, because it is stated at fixed slots.

**m2. The eight coordinates do not reach CX5 exactly.**
- CX5 has no belief tier, which is not among coordinate 8's three values.
- CY1's learned share vector u_b (Fixed-Share's target) has no coordinate either.
- *Repair:* add "belief tier: all admitted sites / none" and "share target u_b" as coordinates, which makes ten. Both are settings, not rules.

**m3. The dormant set grows without bound inside 𝒬⁺.**
- Prop. P bounds its expectation by the count of novelties, which still grows over a life. It is read by one row and written by the projection, which is what a store entry is.
- *Repair:* keep dormant slots as store entries (both moment pairs and v_k), and recall them through (BIR) by replay. That keeps 𝒬⁺'s point bounded at M_b + 1 components and keeps the count at 2 kinds without strain.

**m4. Prop. RB's barrier omits the best slot's own prior mass.**
- The required evidence is log((1 − ε_N)/ε_N) + log(n̄_best/(π a v̄_k)).
- The stated bound is the case n̄_best ≤ 1, so it is an upper bound, not the barrier.
- *Repair:* say "at most".

**Join count.** 2/2, 8 folded, 14 apart, as claimed, with m3 adopted so the dormant set is in the store. With S1 repaired the second moment pair is mostly removed.

---

## 7. Joins and special cases

- **The site rule.** CY2's RK is the general site rule. CY1's (RESP) is RK without the hold at 1. CY1's design sub-message, CY3's RT(f) and CY6's selection tier are RK's c = 0 vertex. Under RK at c = 1, CY1's read/design pair and CY6's belief/selection pair coincide on every block.
- **The memory family.** CY6's family contains CY1's (FAM): CY1's five coordinates are a subset of CY6's eight, plus CY1's share vector u_b (CY6 m2). CY1's "held" naive rule is CY6's content-keeping birth. CY1's eviction is CY6's "delete" casualty. Neither ℛ♯^R nor CX5 is a special case of the other: both are settings of CY6's family, which answers CCX1 S2 on CX5.
- **Timing.** CY5 contains CY1's timing. CY1's (SYNC¹) is (MAX) at ω ≡ 1 with one token, and Gaussian truncated arcs stand in for IG. CY1's witness-jump event is a coarser rule than CY5's rise start (CY1 m1). Both need the intensity repair (CY1 S4, CY5 S1).
- **The certificate.** CY4 contains CY1's (CERT^σ). CY1 is CY4's level (C) with a slope *box* in place of the level-bounded polytope. CY1's NO-EDGE is CY4's Prop. NI restricted to held and fed directions with no taint labels.
- **The ledger.** CY3 contains CY1's §2.7. CY1's (MARK) pair (s_b, π_b) with its residual term is a moment summary of CY3's log-ratio mark. CY3's object is the one that is invariant under shared Bayes.
- **Readers that change.** CY2's Prop. COMMIT, CY4's NI(d), CY6's Prop. RC and CY1's RT-g are one statement: label monotonicity at commits, with refit or split.
- **The check.** CY4's NI, with S1's implicit-flow edges and the body as a cut, is the mechanical check of CY2's Prop. ANY. Without the body as a cut, it would flag CY2 S1.

**The join with each, counted (write rules / kinds of state / exceptions folded, apart).**

| With | Rules | Kinds | Folded / apart | Note |
|---|---|---|---|---|
| CY1 | 2 | 2 | 8 / 14 (19 all apart) | after S1, the design moment pair leaves the index root |
| CY2 | 2 | 2 | 8 / 14 | removes w^R, τ^R_∘, θ^ν, the retired branch and (DES) from the reference |
| CY3 | 2 | 2 | 8 / 14 (15) | all reads; RT(f) folds into RK |
| CY4 | 2 | 2 | 8 / 14 (15) | all reads |
| CY5 | 2 | 2 | 8 / 14 (16) | the intensity form is a row of the site, not a rule |
| CY6 | 2 | 2 | 8 / 14 | with the dormant set in the store (m3) |

---

## 8. Strongest operations

1. **CY2's RK as the one site rule:** taint inside the label, gates outside held at 1, thinning inside. It is the only rule of the round that is per-path need-free for every statistic and has no lock-in, and it shrinks the state.
2. **CY6's family with dormancy and novelty**, re-based on RK so that its tiers coincide. It meets "no erasure by displacement, no decay by clock".
3. **CY4's lifted polytope with mode-dependent storage, and noninterference on the union**, once implicit flows are added. It is the certificate that can check everything else.
4. **CY3's log-ratio mark**, with its envelope, as the per-path object for class-1 and label-gated blocks.
5. **CY5's timing**, rewritten as conditional intensities with rise-start events and IG arcs.

---

## 9. Proposed slots for round CZ (a deepening round; six)

| Slot | Deepens | Content |
|---|---|---|
| **CZ1** | CY1 + CY2–CY6 | **The join written once with round CY's winners.** RK as the one site rule (CY2), with CY2 S1's body-corner proviso stated. CY6's family with dormancy in the store, the age reset at promotion only, and the tiers collapsed. CY5's timing in intensity form. CY4's certificate with implicit flows and incremental claims under common storage. CY3's ledger and marks for class 1 and label-gated blocks. Every CY serious objection answered. The final count, clause by clause. Nothing new added |
| **CZ2** | CY2 against CY1/CY3/CY6 | **The constant decided per path, in law and under misspecification.** c = 1 against c = 0 for blocks read at zero deficit. State what each guarantees with the body corner through responses inside labels. Give the information price at K10's scale, and the misspecification cost of taking need-shaped exposure at 1, priced by the reverse-direction D₂. Say where `own.time` sits under each, neutrally |
| **CZ3** | CY5 (and CY1's timing) | **Timing as a counting process.** Conditional intensities for AND, OR and restart with parent sets that grow, presence as tropical costs so that the cold limit is the max-plus map over present subsets, absence evidence for ω, and log-concavity in the parametrisation the blocks use. Name nothing |
| **CZ4** | CY4 | **Noninterference with implicit flows, and incremental certificates across regions.** Program-counter labels for every switching variable (gates, responses, rungs, branch labels, reactivation sets, commits), and the false-failure rate of the union. Piecewise storages with jump conditions on region boundaries. The tropical bound on the automaton product |
| **CZ5** | CY3 | **Marks under the join's actual step.** The log-ratio isometry with shared linearisation at the R-centre. Envelopes when ΔP is not PSD, and for thinning inside labels. The collapse's effect as a bound, not an A1 entry. The ledger's life KL with RK's responses priced where they have full support |
| **CZ6** | CY6 | **What lasts, bounded for life.** The family on RK. Ville's budget once per regime. A normalised floor. Dormant slots as store entries with recall by replay. A recall price at K10's scale. The share target and belief-tier coordinates. The prior pull stays open |

If one slot must wait, CZ5 can fold into CZ1 as a read. CZ1 and CZ2 should not wait. Four of this round's serious objections (CY1 S1–S2, CY3 S2, CY6 S1) are settled only by deciding the constant. CY2 S1 then gives the proviso that comes with it.

---

## 10. Sources

Prior reading unless marked. No web search was run this session, and nothing was downloaded.
- Rubin, D. B. (1976). Inference and missing data. *Biometrika* 63(3). Andersen, P. K., Borgan, Ø., Gill, R. D. and Keiding, N. (1993). *Statistical Models Based on Counting Processes.* Springer (for the intensity repair of CY1 S4 and CY5 S1).
- Denning, D. E. (1976). A lattice model of secure information flow. *CACM* 19(5). Volpano, D., Smith, G. and Irvine, C. (1996). A sound type system for secure flow analysis. *J. Computer Security* 4 (implicit flows, for CY4 S1). Goguen, J. A. and Meseguer, J. (1982).
- Forni, F. and Sepulchre, R. (2014). A differential Lyapunov framework for contraction analysis. *IEEE TAC* 59(3). Johansson, M. and Rantzer, A. (1998). Computation of piecewise quadratic Lyapunov functions for hybrid systems. *IEEE TAC* 43(4) (for CY4 S2's boundary condition).
- Atar, R. and Zeitouni, O. (1997); Birkhoff, G. (1957) (Hilbert metric and the contraction coefficient, re-derived for CY6 ST′). Brascamp, H. J. and Lieb, E. H. (1976) (for CY3's envelope).
- Varadhan, S. R. S. (1966); Maslov, V. P. (dequantization) (for CY5 S2). Díez, F. J. (1993), as CY5 records it.
- Ville, J. (1939) (for CY6 S2). Herbster, M. and Warmuth, M. K. (1998), Fixed-Share. Page, E. S. (1954), CUSUM (for CY1 S3).
- Jungers, R. M. (2009). *The Joint Spectral Radius.* Springer; Friedland, S. (1986) (for CY4 m2).
- Round CY's six designs and round CX's three critiques, with the status they give their sources.
