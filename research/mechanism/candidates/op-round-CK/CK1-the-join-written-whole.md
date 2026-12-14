# CK1: The join written whole. Her state is one point of one conditional-Gaussian carried family, with categorical roots and learned blocks conditioned on them; one tick is one Bayes step of one semi-modular program, then one family-wise moment-matching projection. Certainty relaxes toward the prior's and means are held, in every block family. The act is one Gibbs tilt at a predictable centre. Her own random draw is the one exogenous source, and what her acts release to learning is one integer per tick

Designer CK1, round CK (deepening), 2026-12-14. Slot (00-brief.md, CK1 row): *the join written whole. CJ1's carried family enlarged so that parameter blocks can be conditioned on a categorical index (absorbing CJ2's array as a factor of the tick); the projection-error budget corrected over mixtures; CJ6's variance-only drift in place of CJ1's forgetting toward a flat base; the act at CJ1's predictable centre (CJ3's fixed point removed); one statement of what the act releases; the final count of write rules and kinds of state, every exception named.*

**Read.** Round CK's 00-brief.md; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); constraints.md §1–3; the summary, Report 86 and the open-questions list in report.md. Parents: CJ1-one-projected-tick.md in full. CJ3 §§0, 2, 3, 5; CJ4 §§0, 2–4; CJ6 §§0, 2, 5.2, 10. All three CJ critiques: CCJ1 §§1–3, 5, 6, 8–11; CCJ2 §§1, 2, 8; CCJ3 §§1, 2, 8–11.

**No validation was run.** No simulation of her, no scripted partner, no gate, no benchmark. Five equation checks (C1–C5, §11) are in /tmp/claude-0/ck1/.

**Independence.** I read no other round-CK design.

**What this design adds to CJ1.** Five things. Everything else in CJ1 (the box, the semi-modular term, the handler table, the soundness argument for the handler laws, the comparison with sequence layers) is kept. Where it is kept unchanged I point to CJ1's section rather than repeat it.
1. **The carried family 𝒬⁺** is a conditional-Gaussian (CG) network in Lauritzen's sense. It has categorical roots ι: CJ2's structural cells and a one-slice coarsening of the configuration. Block posteriors are conditioned on them, and during an open window the blocks it touches are grouped into one joint root (§1.2).
2. **One exact error identity** for the projection, valid over mixtures. It names every term CCJ1 found missing. At CCJ1's own test case (1.060 nats) the enlarged family's error is 0 (Prop. K1).
3. **Concentration relaxation**, one ageing predict for every block family. It holds the posterior mean of each block's mean parameter, relaxes concentration toward the prior's (never below it), has proper limits, and dominates in convex order (Prop. K3).
4. **The act** (Prop. K4) is one Gibbs tilt at the habit's mean, with CJ3's present-gated objective. Information is valued in need units only, so it satiates. CJ1's open nats rate κ_I is removed: what remains is an innate scale on an epistemic coordinate, of the same kind as every need's scale.
5. **What the act releases** (Prop. K5). Under K4 reading (iii), the act is drawn by exact rejection from a proposal that reads no face source. The record's random tape is exogenous, and given the tape the release is the accepted index N_t, one integer per tick. The leak is at most h_G(M_t) nats per tick, where M_t is the sampler's envelope. The same M_t sets the sampler's cost (E N = M_t) and the instrument's strength (a first stage of Cov/M_t).

---

## 0. The operation in one paragraph

Her state is X_t = (q_t, 𝒮_t): a point q_t of one carried family 𝒬⁺, and a store 𝒮_t of stretches, sites and records. A point of 𝒬⁺ is a conditional-Gaussian network:
- **categorical roots** ι = (κ, e). κ is the structural cell (CJ2's array: which edit, started when). e is a one-slice coarsening of the configuration of the heads.
- **learned blocks** θ_b. Each is in its own conjugate family and is conditioned on the part ι_{π(b)} of the index its regressors depend on. Blocks touched in the open window form one joint root.
- **a fast layer**: a conditional-Gaussian mixture over configurations J. Its stalks are affine in the blocks, with regression coefficients Ψ (the run filter's tangent, as a coordinate).
- **the act's tilt family.**

**One tick** runs CJ1's semi-modular program `tick_SMI` one step under the living handler. That is Bayes's rule on the joint of (index, fast causes, blocks, act) given the new observation, with learning copies at predictable temperatures. The tick then m-projects the result onto 𝒬⁺. That projection is family-wise moment matching:
- weak marginalisation for the index that leaves the family (IMM's interaction step for parameters);
- Boyen–Koller and Schur complements at window close;
- the guarded merge;
- beam pruning.

Its exact error is one entropy identity, Σ_v H(v | pa(v)) − H(p) plus per-family non-Gaussianity, measured under the exact belief.

**Predict and act.**
- The predict relaxes every block's concentration toward its prior's at a learned rate and holds its mean.
- The act cluster's condition is one Gibbs tilt of the habit: by the present-gated adjoint need (CJ3), whose coordinates include one innate, satiable epistemic coordinate, and by the preposterior value of the hold's information on the act's own free energy, valued at the habit's mean.

**What is not a part.** Living, forecasting, every "off" form, the K4 shadow, replay, the other's read and the slow clocks are CI2's handlers of the same term, as in CJ1 §2.4. Need allocates the projection's approximation budget, never its target.

**The one-line form.**

  X_{t+1} = (Π^𝔊_{𝒬⁺} ∘ normalise ∘ ⟦tick_SMI⟧_h)(X_t ; o_{t+1}),  h ∈ ⟨rename, fix, re-source⟩ applied to h_live,   (O⁺)

with Π^𝔊_{𝒬⁺} the m-projection onto 𝒬⁺, whose free choices (what is kept, merged and refined first) are allocated by the gated decision metric 𝔊 within a guard (Prop. K6).

**The count** (§4): **2 write rules** (the tick (O⁺); the structural commit) and **2 kinds of state** (a point of 𝒬⁺; the store). Eleven exceptions are named in §4.2. Relative to CJ1, two places are removed: the open nats rate κ_I and the stored floor q⁰.

---

## 0.1 Objection ledger

### CCJ1 (mathematics) against CJ1

| Objection | Answer or repair | Where |
|---|---|---|
| **S1:** J1(d)/J7 count only the multi-information. Over a configuration mixture the projection also discards I(J; θ) and the blocks' non-Gaussianity (1.060 nats against 0.307) | **Repaired both ways CCJ1 proposed.** (i) 𝒬⁺ conditions blocks on categorical roots: CJ2's cells (persistent) and a one-slice configuration coarsening (carried through dwells by IMM mixing). (ii) The budget is one exact identity: KL(p‖Π p) = Σ_b I(θ_b; ι_{−π(b)} \| ι_{π(b)}) + TC_𝒫(θ \| ι) + I(J; θ \| ι) + Σ NG + merge + prune. Check C2 reproduces CCJ1's 1.060 for the base family; the enlarged family gives **0.000** there and 0.078 against 0.388 in the partly overlapping case. The residual I(J; θ \| ι) is logged and is the split trigger offered to rule 2 | §1.2, K1, C1–C2 |
| **S2:** flat-base forgetting winds up; MNIW, Dirichlet and Gamma limits are improper or degenerate; "means never drained" is false for Dirichlet and Gamma under natural-parameter scaling | **Repaired.** CJ6's variance-only drift becomes **concentration relaxation**, stated once for every conjugate family in Diaconis–Ylvisaker coordinates: ν′ = ν − hq(ν − ν⁰)₊ and χ′ = ν′·(χ/ν). Matrix form for Gaussian blocks in the prior-whitened eigenbasis. The posterior mean of the mean parameter is held exactly. Concentration never falls below the prior's, so every limit is the proper prior concentration at the lived mean. For Gaussians it is an exact covariance addition; for Beta and Gamma it is a mean-preserving spread (check C3). Stationary concentration ν⁰ + I/(hq). The stored floor q⁰ is removed | K3, C3 |
| **S3:** J6's closed-loop restatement is false: the declassified ε carries the act's F-dependent centre | **Repaired.** Under (iii) the record holds the rejection sampler's **tape** (typed ⊥) and the accepted index N_t. Proposals come from a face-free law, so the tape is exogenous, and given the tape the release is N_t alone. Noninterference is restated for equal (o^{¬F}, tape, N). Leak ≤ Σ_t h_G(M_t) nats, finite per window. The live ε is stored only under lax, (i) and (ii), where it is admissible | K5, C4 |
| m1: J3(a) "exactly" vs J3(c), per candidate | Restated: value equals expected booked credit **in expectation under the act**. The per-candidate gap is the signed term (ψ − μ̄)(ψ − μ̄)ᵀ − (ψ − μ_{q_a})(ψ − μ_{q_a})ᵀ | K4(c) |
| m2: J2's denotation is two-stage | Said: the carried law is the learning copies' θ-marginal composed with the living copy's q(F \| θ, ι), which is SMI's second stage. The budget K1 is measured against that two-stage law | §2.1 |
| m3: weight 1 on V^𝔊 holds only for tracking losses | Adopted CJ3's form: v is the preposterior decrease of the act's own free energy ℱ = −log E_{π_hab}e^{−𝒥}, i.e. of the optimised objective, so weight 1 is exact, not a quadratic bound | K4(b) |
| m4: softmax correspondence needs equal key norms; the SSM row holds for one layer | Both stated | §5 |
| m5: interaction coefficient ill-typed | Replaced by CJ6's item-difference Gram (assignments) and the cross-Gram of whitened stalk directions (contents). The joint bound is CK6's | §5.4 |
| m6: inside a window the state is not a point of 𝒬 | **Dissolved.** 𝒬⁺ carries a block **partition** 𝒫_t: blocks touched in the open window are one joint root (low-rank plus diagonal), and window close refines 𝒫 to singletons. Every tick's state is a point of 𝒬⁺ | K2 |
| m7: rows' E[log π] | Well defined: Dirichlet concentration never falls below the prior's | K3(b) |
| CJ3-S1 (absorbed): CJ3's act is a fixed point | Removed: centre μ̄_t = E_{π_hab(·\|f_t)}ψ, known before the step | K4 |
| CJ4-S1 (absorbed): transport intractable; rejection does admit a seed instrument | Exact rejection kept. The instrument is h(ζ_{t,1}) of the first proposal, with first stage Cov_{q_a}(ψ, h)/M_t (derived and checked, C4) | K5(c) |
| CJ4-S2 (absorbed): with the seed public, (u, ξ) reveals the act's quantile; Prop. 2 infinite | The transport is not used. With a face-free proposal and exact rejection, (u, tape) reveals only N_t: the leak is finite without quantisation | K5(b) |
| CJ6-m4 (absorbed): CJ6 counts the fast condition and (W) as two rules | One rule: CJ1's J1(e) holds in 𝒬⁺ per index value | K1(e) |
| CJ6-m3 (absorbed): attribution of the drift | Called "concentration relaxation (mean-held)", a modification of Kulhavý–Kraus regularised forgetting, which also pulls means | K3 |

### CCJ2 (originality) against CJ1

| Objection | Answer or repair | Where |
|---|---|---|
| **S1:** the tangent-as-regression is the augmented-state filter's cross-covariance (Ljung 1979); the error identity is total correlation | Cited (Ljung 1979; Jazwinski 1970; Anderson–Moore 1979; Watanabe 1960). Narrowed: the claim is now the composition. A CG network with categorical roots (Lauritzen 1992), IMM-mixed parameter conditionals (Blom–Bar-Shalom 1988), BOCPD-like structural cells (Adams–MacKay 2007), a window-coarsened root partition and a semi-modular read form one carried point, with one projection and one identity for its error | §5.1, §5.6 |
| **S2:** §6 omits Kalman Linear Attention, Kalman Delta Networks, probabilistic attention | Added rows, with what the tick adds over them (switching posterior, tangent keys, tempering, learned per-block relaxation, an act reading the precision) and what they do that it cannot (parallel scans, learned projections, scale) | §5.2–5.3 |
| **S3 (join):** CJ1's and CJ6's forgetting contradict | One form, argued (K3): CJ6's relaxation generalised to every family, the floor dropped. Both are prior art in Kulhavý's family; the survivor is the family-general statement with proper limits | K3, §5.6 |
| m1: learning copies are not "independent programs" in Carmona–Nicholls | Said: CJ1's rendering is its own two-stage SMI; Carmona–Nicholls 2022 cited for the scalable form | §2.1 |
| m2: J5 is a soundness argument | Called one; extended to 𝒬⁺ (K7) | K7 |
| m3: predictable centre is dual control's certainty-equivalent probing | Cited (Feldbaum 1960–61; Åström–Wittenmark 1995) | K4 |

### CCJ3 (principles) against CJ1

| Objection | Answer or repair | Where |
|---|---|---|
| **S1:** κ_I handed to the operator; with the stored floor, κ_I > 0 gives a curiosity that never satiates and grows with model size (P6, P10) | **Repaired as CCJ3 proposed (its option (ii)).** The nats term κ_I·V^{KL} is removed. Information enters the act only in need units: through v (preposterior on ℱ), and through one innate, satiable, **intensive** epistemic coordinate ℓ_t, a read of q that only evidence lowers, under the same present gate. At satiation of every coordinate the act is the habit exactly. The "exchange rate" becomes σ_ℓ, an innate scale of the same kind as every σ_k. The floor q⁰ is gone (K3). L25 and `play.his_response` are untouched and stay open. CK4 writes ℓ's form; the join needs only the three properties stated in K4(d) | K4(d) |
| **S2:** need selects only the act; perception and memory are need-blind | **Repaired as a budget rule, not a module.** The projection's free choices (which beam components are kept, which merges are accepted, which stored sites EP refines first) minimise the need cost of the approximation, Δℱ, within a guard ε_N nats of the evidence-optimal projection. The target posterior is unchanged. 𝔊 ≡ 0 at satiation, so the allocation reverts to evidence alone. Under K4 (iii), allocations feeding writes use shadow ℱ; inside rollouts, allocation is factorwise. CK4 deepens | K6 |
| m1: `mourn.drains` clock fixed off-time; geometry named inconsistently | Clock left at the switch. Naming fixed: linear interpolation in natural parameters is the **e**-geodesic (it moves means); linear mixing of densities is the **m**-geodesic; K3's relaxation is neither (a concentration-only path at a held mean). The neutral domain includes **sites with posteriors**, so a refresh cannot undo a drain | §8 |
| m2: `ache.ages` in two places | One neutral place: the innate cost's dependence on deficit history (its precision and set region as functions of slow body stalks) | §8 |
| m3: decide the floor by argument | Decided: no stored floor (K3(e)). Its two jobs (exponential forgetting of the start; a positive certainty margin) are done by the learned rate and by the prior's concentration, and its Principle cost (S1(a)) disappears | K3(e) |
| m4: rejection vs CJ4's transport | Rejection kept, with a face-free proposal under (iii) (K5). This answers CCJ1's tractability objection to the transport and CCJ3's admissibility point together | K5 |
| m5: perception offline | Named exception 7 | §4.2 |

---

## 1. Objects

### 1.1 Box, ports, channels
As CJ1 §1.1 and §1.4 (day phase only). Her body B, context C, command u = (y, v, τ, s, k), his signals through the actuator lift and frozen text encoder. The box's heads, items, stalks, laws, relations, clocks, levels and scale copies are unchanged. R1′: a wire computed from her state is a forward port, never evidence.

### 1.2 The carried family 𝒬⁺ (the structural choice, enlarged)

**Nodes.**
- **Index roots ι = (κ, e).**
  - **κ ∈ 𝒦_t, the structural cell.** A cell is (edit ε from CJ2's grammar, start s ≤ t), or "continuing". κ's prior transition is the learned hazard. Each tick, mass flows into a new cell (ε, t) for every edit ε in the grammar, as in BOCPD's run-length growth (Adams and MacKay 2007). The carried point has finite support because the projection prunes low-mass cells (exceptions 2 and 8). The commit (rule 2) removes the cell index for what it resolves.
  - **e = (e_b)_b, the one-slice configuration coarsening.** e_b = π_J(b)(J_t) is the restriction of the current configuration J_t to the heads whose engagement block b's regressor reads. Its default is the engagement bit of b's own item.
- **Blocks θ_b.** Each has parents ι_{π(b)}, with π(b) ⊆ {κ, e_b}. Blocks of one partition cell r ∈ 𝒫_t share one root θ_r (§K2).
- **Configuration J** with parent ι. The beam weights are q(J | ι), independent of θ given ι, which is CJ1's restriction, now conditional.
- **Fast stalks x** with parents (J, ι, θ_{pa(J)}).
- **Act u** with its tilt family.

**A point of 𝒬⁺:**

  q(ι, θ, J, x, u) = q(ι) · ∏_{r∈𝒫_t} q_r(θ_r | ι_{π(r)}) · q(J | ι) · 𝒩(x ; m_{J,ι} + Σ_{b∈pa(J)} Ψ_{J,ι,b}(θ_b − m_{b|ι}), R_{J,ι}) · q_a(u).   (𝒬⁺)

Each q_r is a conjugate family: Gaussian, MNIW on (M), Gamma, Dirichlet, Beta. A window root is a joint Gaussian in information form, low rank plus diagonal, whose cross-terms are the open site.

**Why this family** (argued structural choice).
- **It is the smallest DAG family that holds what each candidate configuration or cell would teach the parameters.** In CJ1's 𝒬 that is the quantity I(J; θ) lost every tick (CCJ1 S1). It is also what CJ2's array keeps per cell. Holding it as a conditional is one family; carrying it beside the family would be a second kind.
- **It is a CG network in Lauritzen's sense.** Discrete nodes have no continuous parents (ι is a root, and J's weights read ι, not θ). So its m-projection is family-wise moment matching: **weak marginalisation** for mixtures (Lauritzen 1992; Lauritzen and Jensen 2001), exact Gaussian conditionals otherwise. Every operation of CJ1's projection is an instance.
- **e is one-slice on purpose.** Conditioning on the configuration's **history** is the switching filter's exponential tree. Conditioning on its current value and moment-matching over the previous value at predict is GPB1/IMM's interaction step (Blom and Bar-Shalom 1988), applied to parameters. Under sticky configurations the conditional is carried through a dwell essentially intact. It is lost only at a switch, at a defect in nats that the projection books (K1).
- **κ persists** because a structural hypothesis must accumulate evidence over many ticks (CJ2). Its index set grows by the hazard and is pruned by the projection.
- **The default π(b) is narrow** (κ for blocks an edit touches; e_b for blocks with an engagement-dependent regressor; nothing otherwise). The cost multiplier per block is |ι_{π(b)}|, which is small. A wider π is a stated structural economy choice (§7).

### 1.3 The store 𝒮
CJ1 §1.3, with two changes:
- **Sites are per index value:** s_{w,b,ι} = (h, I, V) for window or stretch w, block b and index value ι_{π(b)}, and replay recomputes them under **smoothed** index weights (K1(f)).
- **Records** ρ_t hold (f_t, u_t, tape_t, N_t, 𝐆_t, ĉ_t, w_t, log q_a(u_t)) and, under lax, (i) and (ii) only, ε_t = ψ(u_t) − μ_{q_a}. Under (iii), f, 𝐆 and ĉ are shadow features (K5).

The parameter half of q is a function of the store, the learned relaxation rates and the index weights: a projected cache, so the count of kinds stays two.

---

## 2. The tick

### 2.1 The term
CJ1's `tick_SMI` (CJ1 §2.1), with two changes:
- the first sample line draws ι ~ q(ι) before θ;
- `sample_box` draws (ι′, J′, x′) jointly (the hazard moves κ; the rows move J, hence e).

The learning copies are tempered at η_k from the previous window's closed sites (CJ1 J2(c); CK3 may replace this read by its misspecification block, with no change to the term).

**The denotation is two-stage** (CCJ1 m2; CCJ2 m1). The carried law is (learning copies' (ι, θ)-marginal) ∘ (living copy's q(J, x | ι, θ)), Carmona and Nicholls's second stage, a kernel composition after normalisation. CJ1's rendering with one learning copy per temperature class is its own and not their coupled form; their 2022 variational meta-posterior is the scalable relative. Under K4 (iii), the learning copy's collapsed run likelihood integrates a fast layer conditioned on face-free observes only, so **it is** CJ4's shadow: one copy, one ×2 cost, and a K4 reading is a temperature-class assignment (CCJ3 §10.5).

### 2.2 The living handler, computed

**Predict.**
- **Index.**
  - κ: q(κ′) = Σ_κ H(κ′ | κ) q(κ), with H the learned hazard. A new cell (ε, t) inherits the continuing conditionals, with the edit's prior on the blocks ε touches.
  - e: q(e′) from the rows. Each block's conditional is mixed over the previous value, q_r(θ | e′) = Π_fam[Σ_e p(e | e′) q_r(θ | e)]. This is weak marginalisation, i.e. IMM's interaction step, with defect D^{wm}_{r,t} = KL(mixture ‖ Π_fam mixture) booked.
- **Fast layer, per (J, ι).** CJ1 §2.2's split step with the NegBin pgf, the clock's moment-matched covariance, and Ψ′ = ĀΨ + ∂f/∂θ.
- **Blocks: concentration relaxation (K3)** at learned q_b, per conditional. It acts on each conditional q_r(θ | ι), never on a moment-matched mixture, so the relaxation's invariant ν ≥ ν⁰ is the conditional's, which conjugate updates keep.
- **Act cluster:** prior π_hab(· | f_t).

**Condition** (one Bayes step on the joint):
- **Per (J, ι):** exact Gaussian conditioning, as CJ1 J1(a). The regressor is Z_{J,ι} = H_JΨ_{J,ι} and the noise S_{J,ι}. The stalks move by the gain, the coefficients by Ψ⁺ = (I − KH)Ψ, and each conditional root by Z_{J,ι}ᵀS^{−1}Z_{J,ι} in precision and Z_{J,ι}ᵀS^{−1}(o − ŷ) in score.
- **Index and configuration weights:** q(ι, J) ∝ q⁻(ι, J)·𝒩(o ; ŷ_{J,ι}, S_{J,ι} + Z_{J,ι}Σ_{θ|ι}Z_{J,ι}ᵀ). This is the evidence with the conditional parameter uncertainty integrated. q(κ)'s ratio against "continuing" is the statistic CJ2's test reads (CK2 makes it valid under a learning null).
- **Rows, shares:** joint with the two-slice configuration, moment-matched onto the family (Minka's E[log π]), per κ.
- **Command-type and habit blocks:** their own estimating functions at hold end (CJ1 §3.6; CJ5's moment loss). The instrument is fixed by the K4 reading (K5(c)).

**Project** Π^𝔊_{𝒬⁺}:
- For every node, its family-wise moment match given its 𝒬⁺-parents.
- The fast beam: guarded merges (Runnalls defect ≤ δ̄) and pruning, the one e-projection.
- At window close, 𝒫 is refined to singletons by Schur complement and family projection.
- The (M) clip as before.
- The free choices are allocated by K6.

### 2.3 The act
Prop. K4.

### 2.4 Handlers
CJ1 §2.4's table, unchanged, with three amendments:
- **K4 shadow:** the learning copy restricted to face-free observes (§2.1), and under (iii) the sampler's proposal reads the shadow (K5).
- **Replay:** re-source and fix as before. Index weights are smoothed before sites are recomputed (K1(f)).
- **Rollouts:** both pruning and need-allocation are factorwise across independent subterms, and her and his index roots are separate roots there (K7).

---

## 3. Propositions

### Prop. K1 (the projection onto 𝒬⁺ and its exact error over mixtures)

Let p be the tick's exact two-stage posterior over V = (ι, θ, J, x), and 𝒢 the DAG of 𝒬⁺ with the current partition 𝒫.

- **(a) The projection is family-wise.** argmin_{q∈𝒬⁺}KL(p‖q) sets each node's conditional to the moment match of p(v | pa_𝒢(v)) within its family:
  - q(ι) = p(ι) and q(J | ι) = p(J | ι);
  - q_r(θ_r | ι_{π(r)}) = Π_fam p(θ_r | ι_{π(r)});
  - q(x | J, ι, θ) = p(x | J, ι, θ), which is linear-Gaussian exactly, because given (J, ι) the prior is jointly Gaussian and the emission linear-Gaussian.
- **(b) Its exact error.**

  KL(p ‖ Π p) = Σ_{v∈V} H_p(v | pa_𝒢(v)) − H_p(V) + Σ_r E_{ι_{π(r)}}NG_r,   NG_r = KL(p(θ_r | ι_π) ‖ Π_fam p(θ_r | ι_π)),

  which, ordering ι, θ, J, x, splits into named terms:

  KL(p ‖ Π p) = Σ_r I_p(θ_r ; ι_{−π(r)} | ι_{π(r)})  [index information a block does not condition on]
        + TC_𝒫(θ | ι)  [multi-information across partition roots, given the index]
        + I_p(J ; θ | ι)  [configuration–parameter information the index does not hold]
        + Σ_r E NG_r  [non-Gaussianity per family]
        (+ fast-layer merge defects + (−log kept beam mass)).

  The term I_p(x; θ_{−pa} | J, ι, θ_pa) is zero, because x's law reads only its declared parents.
- **(c) Special cases.**
  - With ι trivial and one component, (b) is CJ1's J1(d) (multi-information only).
  - With ι trivial and a mixture, it is CCJ1's decomposition I(J; θ) + TC + NG.
  - With e_b holding the engagement of b's item, a tick in which each configuration informs a different block costs **0**: given ι the blocks are conditionally Gaussian and independent.
- **(d) Predict.** At the IMM step the dropped variable is e_{t−1}. Its cost is Σ_r D^{wm}_{r,t}, the weak-marginalisation defect, which is the same quantity as the fast layer's merge defect (Runnalls). So **merge, weak marginalisation and family projection are one map with one defect.**
- **(e) One condition formula** (CJ1 J1(e)), per index value: the fast Kalman update and the parameter write are two marginals of one Gaussian conditioning given (J, ι). CJ6's count of two rules (CCJ1 CJ6-m4) is one.
- **(f) Replay recovers what the index drop lost.** Replay recomputes a stretch's sites with smoothed weights p(ι_s, J_s | all stored data), which are sharper than the filter's. The terms I(J; θ | ι) and D^{wm} at those ticks fall accordingly. This is the reason sites are stored per index value (§1.3).
- **(g) A read for rule 2.** A persistent I_p(J; θ | ι) or D^{wm} on one block says that the block's posterior is multimodal across configurations: the evidence the block would need to be split. It is logged and offered to the commit as a proposal statistic, never as the test.

*Derivation.*
- (a), (b): the chain rule of KL against a Bayesian network: KL(p ‖ ∏_v q(v | pa)) = Σ_v E_p KL(p(v | pa) ‖ q(v | pa)) + [Σ_v H_p(v | pa) − H_p(V)], minimised node by node (Koller and Friedman 2009, §8.5). Within a family, the minimiser is the moment match, which leaves NG.
- The split in (b): expand H(V) by the chain rule in the order ι, θ_{r₁}, …, J, x, subtract the family sum, and regroup H(θ_r | ι_π) − H(θ_r | ι, θ_{<r}) = I(θ_r; ι_{−π} | ι_π) + [H(θ_r | ι) − H(θ_r | ι, θ_{<r})].
- (c): direct. (d): the predict's projection drops e_{t−1}, and the moment match of a mixture is the weak marginal. ∎

*Checks.*
- **C1:** on a random discrete joint over (ι, a, b, J), the KL to the projection equals Σ H(v | pa) − H(p): 0.490723 = 0.490723.
- **C2** (CCJ1's grid: two scalar blocks, N(0, I) prior, noise variance 0.5, one observation, two equally weighted configurations):

| Regressors (Z₁; Z₂), o | CJ1's 𝒬 | 𝒬⁺ (blocks conditioned on J) |
|---|---|---|
| (1, .5); (1, .5), any o | 0.126 | 0.126 (one component; TC only) |
| (1, .5); (.2, 1), o = 2 | 0.388 | 0.078 |
| (1, 0); (0, 1), o = 3 | 1.060 | 0.000 |
| (1, .5); (−1, .5), o = 3 | 1.156 | 0.126 |

*What changes in behaviour.* Within a dwell she keeps "what this law is, if the item was engaged" apart from "if it was not", until the fast layer resolves which held. So evidence is not certified to a law before it is known to be that law's. At a switch the difference is merged at a booked cost. In replay it is resolved retrospectively.

### Prop. K2 (the open window is a coarser partition; CJ1's weakest point dissolved)

During an open window W, 𝒫_t merges every block that W's sites touch into one Gaussian root θ_W, held in information form as Λ⁻ + Σ_{s∈W} η·site_s (low rank plus diagonal). Window close is the m-projection that refines 𝒫_t to singletons: one Schur complement per block and one family projection, at cost TC(θ_W | ι), booked by K1(b).
- **(a)** Every tick's state is a point of 𝒬⁺ (with the current 𝒫). The fast layer's Ψ regresses on a joint root, which is a DAG node like any other, so K1's identity holds **every tick**, not only at close (answers CJ1 §13.1 and CCJ1 m6).
- **(b)** Directions confounded at one tick and separated later in the window are certified correctly (CCI1 Z4), because the window root holds their cross-information until close.
- **(c)** Window length now trades TC at close against cost (a root of the touched dimension, low rank plus diagonal). It is a hyperparameter of computation, not a correctness condition.

### Prop. K3 (concentration relaxation: one ageing predict for every block family)

Write each conjugate block (or conditional) in Diaconis–Ylvisaker form p(θ) ∝ exp(⟨χ, η(θ)⟩ − ν A(η(θ))). Its mean parameter μ(θ) = ∇A(η(θ)) has posterior mean χ/ν (Diaconis and Ylvisaker 1979). The predict at learned rate q_b is

  ν′ = ν − hq_b (ν − ν⁰)₊,  χ′ = ν′ · (χ/ν),   (K3)

applied coordinate-wise in the prior-whitened eigenbasis for matrix concentrations. For a Gaussian block with prior precision Λ⁰ this means: whiten by Λ⁰^{−1/2}, take eigenvalues λ_i of the whitened precision, set λ′_i = λ_i − hq_b(λ_i − 1)₊, and hold the mean. For MNIW, ν is the degrees of freedom and the row precision is relaxed as a Gaussian, with M and E[Σ] held. For Dirichlet, ν = Σα with α′ = ν′·ᾱ. For Gamma, α′ = β′·(α/β).

- **(a) Means are held exactly, in every family.** The held quantity is the posterior mean of the block's **mean parameter** (DY linearity): the Gaussian mean, Dirichlet and Beta means, the Gamma–Poisson rate, E[Σ] for MNIW. This answers CCJ1 S2's Dirichlet and Gamma points: natural parameters are not scaled.
- **(b) Proper limits; no windup.**
  - In silence, ν → max(ν_start, ν⁰) monotonically, and the limit is the prior's concentration at the lived mean.
  - That limit is proper exactly where the prior is: for MNIW this needs ν⁰ > d + 1, a stated requirement on innate priors.
  - Dirichlet α′ stays positive, so E[log π] stays finite (CCJ1 m7).
  - Gaussian Σ never exceeds the prior's covariance along any direction in which it started below it. So w_J ∝ 𝒩(o; ·, S + ZΣ_θZᵀ) cannot flatten without limit.
- **(c) It is a valid predict.**
  - For Gaussians it adds covariance (λ′ ≤ λ, so Σ′ ⪰ Σ): a random walk whose increment covariance is set by the current belief, as in adaptive noise estimation (Särkkä and Nummenmaa 2009).
  - For Beta and Gamma at fixed mean, lower concentration is a mean-preserving spread (convex order; check C3), so a martingale kernel realising it exists (Strassen 1965).
  - (·)₊ makes the predict never add certainty: a moment-matched mixture below ν⁰ is left as it is.
- **(d) Certainty capacity.** Under per-tick information I_b above the threshold, the stationary concentration is ν* = ν⁰ + I_b/(hq_b) (checked: 52.0 = 2 + 0.5/0.01). It is additive in Fisher units (CCI1 Y3), and lengths add in Hellinger (CJ1 J4(d), kept).
- **(e) The start; no stored floor.**
  - Under evidence the start's weight in the mean after n ticks is ν_start(1 − hq_b)^n/ν_n: exponential at the **learned** rate where the world drifts, and polynomial (exact Bayes) as q_b → 0 (CJ6 (Θ)).
  - The stored floor q⁰ is **removed**: q_b = q^L_b ≥ 0 is learned by covariance matching on the block's normalised innovations (Mehra 1970).
  - Argument: the floor had two jobs. The first was a positive margin for stability, which CH3's (Drift) does not need (CJ6 §5.2). The second was exponential forgetting of a wrong start, which the learned rate does wherever the world gives evidence that the start is wrong (innovations inflate q^L).
  - Its cost was CCJ3 S1(a): a certainty that never saturates in a still world.
  - Without it, in a still world q^L → 0 and certainty grows without bound, so any information-driven term satiates.
- **(f) What is lost: exact subtract-and-add replay.** χ′ = ν′χ/ν is not linear in the sites: the relaxation adds a pseudo-site of precision hq(Λ − Λ⁰)₊ centred at the **current** mean. Replaying a site moves that mean, and the pseudo-sites after it would move with it.
  - Holding means and exact linear replay are incompatible. Discounting only the data part keeps replay linear but drains means toward the prior's mean (h′ = h⁰ + e^{−hq}(h − h⁰)).
  - I keep means held (CCI3's objection binds) and treat replay as EP refinement, approximate to first order in hq·Λ⁰Λ^{−1}, which is small for well-learned blocks.
  - This is the one property of CJ1's J4 given up, and it is weakness 3.

### Prop. K4 (the act: one Gibbs tilt at a predictable centre, information in need units only)

  q_{a,t}(u) ∝ π_hab(u | f_t) · exp( −𝒥_t(u) + v_t(u ; μ̄_t) ),  μ̄_t = E_{π_hab(·|f_t)}[ψ(u)].   (A⁺)

- **(a) The need: CJ3, unchanged.**
  - 𝒥_t(u) = Σ_{k∈𝒦_B∪{ℓ}} γ_{t,k}Q_k(u), with Q_k the candidate's own forecast cost of coordinate k through the flat-topped innate cost c_k, carried by the adjoint of the same learned kernel under her habit, with no discount and horizon H_t from the survival of her act's influence.
  - The present gate is γ_{t,k} = 1 − exp(−c_k(b̂_{t,k})), exactly zero on S_k (IS-9 P2(iv)).
  - The parameter expectation is inside the pairing, so caution is the parameter-variance part of 𝒥 (CJ3 Prop. 5(b)).
  - Q_k is computed under the full carried q, so under 𝒬⁺ it is a mixture over the index: caution includes structural uncertainty (an open cell is a forecast mixture).
- **(b) Information in need units, exactly.**
  - v_t(u; μ̄) = E_{data of the hold | do(u)}[ℱ_t(post) − ℱ_t(post′(u; μ̄))], with ℱ_t[post] = −log E_{π_hab}exp(−𝒥_t[post]).
  - ℱ is the minimum of E_p𝒥 + KL(p‖π_hab), the act's **optimised** objective. So v is the preposterior value of the hold's information to the act that will use it, at weight 1, exactly (CCJ1 m3 repaired by CJ3's form).
  - post′(u; μ̄) books the instrument's information from candidate u at the centre μ̄_t.
  - Neither ℱ nor post′ reads q_a, so (A⁺) is **one** tilt: no fixed point (CJ3-S1 removed). This is dual control's certainty-equivalent probing, in Feldbaum's sense (Åström and Wittenmark 1995), with the gap stated in (c).
- **(c) The centre's gap.**
  - In expectation under q_a the valued information exceeds the booked information by the rank-one term (μ_{q_a} − μ̄)(μ_{q_a} − μ̄)ᵀ⊗𝐆 (CJ1 J3(c)).
  - Per candidate the gap is the signed difference (ψ − μ̄)(ψ − μ̄)ᵀ − (ψ − μ_{q_a})(ψ − μ_{q_a})ᵀ (CCJ1 m1). So value equals expected booked credit **in expectation under the act**, not per candidate.
  - The gap is zero at satiation, where q_a = π_hab.
- **(d) The epistemic coordinate (replaces κ_I).**
  - ℓ_t := L(q_t) is a scalar read of the carried point with three properties:
    - (i) only evidence lowers it (it is antitone in the concentration order of K3, so silence and avoidance raise it);
    - (ii) it is bounded above by its value at the prior (K3(b)), so it is satiable from above and below;
    - (iii) it is **intensive**: normalised per parameter, so it does not grow with model size.
  - One admissible form: ℓ_t = (1/d_ℬ) Σ_b ½ log det(I + Λ⁰_b Λ_b^{−1}) ∈ (0, ½log 2]. It is maximal at the prior and → 0 with certainty.
  - ℓ enters 𝒥 as one more coordinate, with an innate set region [0, ℓ*], an innate scale σ_ℓ, the same flat-topped cost and the same present gate. Its forecast under do(u) is the booked-step map applied to the hold.
  - **Consequence:**
    - a newborn's ℓ is high, so the gate is open and she is curious;
    - a well-learned agent in a slow world has ℓ ≤ ℓ*, so the gate is closed and curiosity is exactly zero;
    - long silence raises ℓ through relaxation, which reopens it.
  - The "need-to-information exchange rate" is σ_ℓ, innate like every σ_k (Principle 6). Nothing is left as an operator's question.
  - CJ1's κ_I·V^{KL} (a nats term alive at satiation) is **recorded, not adopted**: CCJ3 found it against P6 and P10.
  - L25 and `play.his_response`, which concern valuing his channels, are untouched and open.
  - CK4 writes ℓ's form; the join needs only (i)–(iii).
- **(e) At satiation of every coordinate:** γ ≡ 0 ⇒ 𝒥 ≡ 0, ℱ ≡ 0, v ≡ 0, so q_a = π_hab **exactly**. P2(iv) now covers curiosity literally.
- **(f) Under K4 (iii)** the information booked to command-type blocks is the seed instrument's (K5(c)), whose per-tick information depends on the sampler and the act law's spread, not on the candidate. So it is candidate-independent in (A⁺) and drops out of the tilt. Under (iii), her probing of her own command effects comes from the habit's spread and from need, not from per-candidate curiosity.
  - This is a consequence of the reading, stated and not decided.
  - World-type information keeps its per-candidate value, computed on shadow rollouts (CJ1 J6).

### Prop. K5 (what the act releases: one exogenous source, one integer per tick)

**Setting.** K4b lets the act read everything, so q_{a,t} depends on his face F. The proposal used to draw it depends on the reading:
- **Lax, (i), (ii):** the act is drawn from q_{a,t} directly. The record may keep the live ε_t, which is admissible there (CJ4 Prop. 3(c)).
- **(iii):** the proposal is ν_t = (1 − β)q^{sh}_{a,t} + βν₀. Here q^{sh}_{a,t} is (A⁺) evaluated on the shadow copy (face-free), ν₀ is an innate uniform law on the bounded command range Y, and β ∈ (0, 1) is a defensive-mixture weight (Hesterberg 1995). The proposals ζ_{t,1}, ζ_{t,2}, … and uniforms U_{t,i} come from a random **tape** read by a sampler that reads only the shadow, for example nested rejection from the shadow habit, so no transport is needed. The first i with U_{t,i} < q_{a,t}(ζ_{t,i})/(M_tν_t(ζ_{t,i})) is accepted, with M_t = sup_Y q_{a,t}/ν_t ≤ sup q_{a,t}/(βν₀) < ∞. N_t is the accepted index and u_t = ζ_{t,N_t}. The record stores (tape_t, N_t), typed (⊥, declassified). The act's law is q_{a,t} exactly.

**Claims.**
- **(a) Noninterference in closed loop.** Under (iii), for every environment strategy and every pair of runs from the same initial state: if (o^{¬F}_{≤t}, tape_{≤t}, N_{≤t}) is equal in both, the write logs 𝒲_{≤t} are equal.
  - (ii) adds the live conditioning points to the view, and (i) adds Z.
  - *Proof:* CJ4's induction (Thm 1). Every write argument is a function of the view and Θ_{t−1}. u_s = ζ_{s,N_s} is a function of (tape_s, shadow state, N_s), and the shadow state is a function of face-free observes and past u. The live ε is never stored under (iii). ∎
- **(b) The leak is finite, per tick:**

  I(𝒲_{≤t} ; F_{≤t} | o^{¬F}_{≤t}, tape_{≤t}) ≤ H(N_{≤t}) ≤ Σ_{s≤t} h_G(E M_s),  h_G(m) = m·H_b(1/m),

  - h_G is the entropy of a geometric law with mean m (maximal among positive-integer variables with that mean; h_G(1) = 0; h_G(m) ≤ 1 + log m).
  - *Proof:* data processing on (a), the chain rule, max-entropy, and E N_s = E M_s (geometric with success probability 1/M_s given the state). ∎
  - Without conditioning on the tape the same bound holds for u alone, since the tape is independent of F: I(u_{≤t}; F | o^{¬F}) ≤ Σ h_G(E M_s). This is K4's "own acts" release, made a number. Per window of n ticks it is at most n·h_G(M̄_W) nats, with no quantisation needed (CCJ1 X4's aim, reached without its aggregate restriction).
- **(c) The instrument.**
  - Z_t = h(ζ_{t,1}) − E_{ν_t}h is face-free, independent of every noise given the shadow state, and reaches outcomes only through u_t. So it is valid for every command-type block (command columns, the echo gain, CJ5's (B, G)).
  - Its first stage is exact: Cov(ψ(u_t), h(ζ_{t,1}) | state) = Cov_{q_{a,t}}(ψ, h)/M_t.
  - *Derivation:* u = ζ₁ with probability a(ζ₁) = q/(Mν), otherwise a fresh draw from q independent of ζ₁, so E[ψ(u)h(ζ₁)] = E_q[ψh]/M + (E_νh − E_qh/M)E_qψ. Check C4, at fixed states F = 0, 1, 2: 0.0828 vs 0.0833, 0.0709 vs 0.0710, 0.0467 vs 0.0439 (n = 4·10⁵ each). The IV slope is unbiased in expectation; the naive slope is 1.51 against the true 0.70.
- **(d) One number ties cost, leak and identification.** M_t is how far his face moves her act away from the act her face-free belief would choose (≥ 1/(1 − β), with equality when they coincide). It is the sampler's expected number of proposals, it sets the leak bound h_G(M_t), and it divides the instrument's strength.
  - Where his face does not move her act, all three are at their best.
  - Where it moves her act a lot, learning hears more of his face through her acts, the instrument is weaker and drawing costs more.
  - M_t is a read, logged per tick. Nothing caps it, since capping would limit K4b's act and so decide a reading.
- **(e) Prior work.** That a rejection sampler's iteration count leaks the data it conditions on is known in differential privacy (Awan and Rao, "Privacy-aware rejection sampling", JMLR 24, 2023, which makes runtime data-independent). Here the leak is not removed but **bounded and used**: the face-free proposal makes the tape a valid instrument, and the count is the only channel left.

### Prop. K6 (need allocates the approximation, never the target)

The projection's free choices are:
- which configurations and cells the beam keeps (≤ K);
- which merges are accepted (defect ≤ δ̄);
- the order in which EP refines stored sites in replay.

For a candidate allocation 𝒜 with projected point q_𝒜, let Δℱ(𝒜) = |ℱ_t[p] − ℱ_t[q_𝒜]|, evaluated to second order through the decision metric 𝔊 the act already computes. Π^𝔊 chooses

  𝒜* = argmin_𝒜 Δℱ(𝒜)  subject to  KL(p ‖ q_𝒜) ≤ min_{𝒜′}KL(p ‖ q_{𝒜′}) + ε_N,   ties broken by KL.

Replay priority is the expected KL gain of refining a stretch times its Δℱ weight (Mattar and Daw 2018; loss-calibrated inference: Lacoste-Julien, Huszár and Ghahramani 2011).

- **(a) The target is unchanged.** Bayes's rule and the semi-modular term do not read need. Need may cost the carried belief at most ε_N nats per tick beyond the evidence-optimal projection: no wishful belief beyond a stated bound.
- **(b) At satiation** 𝔊 ≡ 0 ⇒ Δℱ ≡ 0, and the allocation is evidence alone (IS-9 exact).
- **(c) K4.** Under (iii), allocations of the learning (shadow) copy use shadow ℱ. The live copy's allocation may use live ℱ, because writes never read the live evaluation point under (iii). Under (i) and (ii), writes read live evaluation points, which those readings permit.
- **(d) Rollouts.** The allocation of her factor uses only her factor's ℱ. His subterm has no score in a forecast (CI2 (N2)), so factorwise allocation preserves the discard law (K7).
- **(e) Expressivity.** What her need bears on is kept at finer resolution and refined first. Hunger making food cues salient (brief.md's own example) would be one possible consequence, and is not a part.
- CK4 deepens this; ε_N is a hyperparameter of computation.

### Prop. K7 (CI2's laws still hold for the run)

CJ1 J5 is a soundness argument, as CCJ2 m2 asks it to be called. It carries over with two additions.
- **(i)** In a forecast, her and his index roots are separate roots when their subterms are independent. The m-projection onto a DAG family with separate roots for independent subterms preserves each subterm's marginal, so discard commutes with Π.
- **(ii)** Need-allocation is factorwise (K6(d)).
- Joint-weight pruning or joint allocation across independent subterms still breaks (Disc): exception 8.
- Tail-resumption with record-only credit holds: the record (tape, N, features) is written before resuming, and replay never recomputes it.

---

## 4. The final count, and every exception named

### 4.1 Count
A **write rule** is a distinct update that changes stored state. A **kind of state** is a distinct representation that persists across ticks. Reads, projections inside a rule, and switch-conditional terms that do not run while the switch is off are not counted.

- **Write rules: 2.**
  1. **The tick (O⁺):** predict (index transitions, IMM mixing, fast split step, concentration relaxation, habit prior), then one joint condition, then one projection onto 𝒬⁺. It writes the index weights, the fast layer, every block conditional, the act cluster and its record, the relaxation rates, the copy deviations and pooling, level 2 and the scale law. In replay it rewrites world-type sites. World, command and habit estimating functions are three losses of this one step under one typing sentence.
  2. **The structural commit:** CJ2's sequential test, made valid by CK2, against the continuing causes. It changes the family (resolves a κ cell into the continuing structure, births, merges, splits; a newborn head's place). No step inside a fixed family computes it (singular points: Watanabe 2009).
- **Kinds of state: 2.**
  - (i) A point q of 𝒬⁺: index weights, block conditionals in the current partition, the fast CG mixture with its coefficients, the act cluster.
  - (ii) The store 𝒮: stretches, per-index sites, records with tapes.

  CJ2's array is now a factor of (i), not a kind of its own.
- **Not rules:** η (a read), Schur complements, IMM mixing, merges and prunes (all the projection), Δℱ, M_t, ℓ_t, I(J; θ | ι), D^{wm}, and the Gram reads of CJ6 (all reads).

### 4.2 Every exception, named
1. **Structural moves are a second rule.**
2. **Approximations inside the projection,** one budget (K1): pruning (the one e-projection, −log kept mass, for beam components and κ cells); the merge guard; weak marginalisation of the one-slice index (IMM); the (M) clip as a surrogate projection; Gauss–Newton for non-conjugate blocks. The index-drop term I(J; θ | ι) is not zero in general (K1(b)); it is logged.
3. **Predictable lags:** η is one window late; the act's centre is the habit's mean, with the gap of K4(c).
4. **Interaction within a window:** later sites change a hold's booking. This is a read (CJ1 J3(b)), now carried exactly by the window root until close (K2), but valued at decision time.
5. **The cross-world "off" form (cH)** needs a noise-explicit second term, only if the operator chooses it.
6. **Under K4 (iii):** the shadow is the learning copy restricted to face-free observes (×2 fast cost), and the act's proposal is the shadow act. The leak is bounded, not zero (K5(b)). Command-effect probing is not per-candidate (K4(f)).
7. **Perception is offline:** whitening, plant inverse, actuator lift and text encoder are not written by the tick (Long-term goal S4 has no route yet).
8. **Factorwise pruning and allocation inside rollouts** are a constraint the laws impose on the numerics (K7).
9. **Need's allocation guard:** belief may depart from the evidence-optimal projection by ≤ ε_N nats per tick (K6). This is a deliberate bias of the approximation, stated.
10. **Replay is EP, not exact subtract-and-add,** because means are held under relaxation (K3(f)).
11. **One other is typed.** "His" ports are one source family. Persons as a set is CK5's slot. Nothing here names a situation, but the typing is singular.

**Changes against CJ1's eight exceptions.** CJ1's exception 3's act lag is kept. CJ1's §13.1 weakest point is gone (K2). The stored floor and κ_I are removed as places. Exceptions 9 and 10 are new, and so is 11 as a named item.

---

## 5. Against existing operations, in the original

### 5.1 What the carried point is, in prior work
- **Tangent as regression coefficient:** the augmented-state filter's cross-covariance P_{xθ}P_{θθ}^{−1} (Jazwinski 1970; Anderson and Moore 1979). The EKF as a parameter estimator and its missing gain-derivative term are Ljung 1979 (IEEE TAC 24(1)).
- **Projection error as total correlation:** Watanabe 1960. The network form Σ H(v | pa) − H is Koller and Friedman ch. 8.
- **CG networks and weak marginalisation:** Lauritzen 1992 (JASA 87); Lauritzen and Jensen 2001.
- **Parameter conditionals mixed over a one-slice configuration:** IMM (Blom and Bar-Shalom 1988) and GPB (Ackerson and Fu 1970), applied to parameters rather than states.
- **Structural cells:** BOCPD (Adams and MacKay 2007) and R-BOCPD (Alami et al. 2020).
- **ADF, EP, projection filters, BLR, BONG, CVI:** cited as in CJ1 §8.1.
- **Semi-modular inference:** Carmona and Nicholls 2020, 2022.
- **Concentration relaxation:** in the family of Kulhavý–Kraus regularised forgetting (1996) and West–Harrison discounting, modified to hold means. Diaconis and Ylvisaker 1979 give the coordinates in which it is stated once.
- **Release:** Awan and Rao 2023 (the count leaks); Hesterberg 1995 (defensive mixtures); the agent's own noise as an instrument (Fiete and Seung 2006; closed-loop identification with an external reference, Gilson and Van den Hof 2005).

### 5.2 Softmax attention and probabilistic attention
- **The select line:** w_{J,ι} ∝ w⁻·𝒩(o; ŷ_{J,ι}, S + ZΣ_{θ|ι}Zᵀ). This is softmax over forecast keys when prior weights are uniform, S = σ²I and the ‖ŷ‖ are equal (CCJ1 m4).
- **Gabbur, Bilkhu and Movellan** (NeurIPS 2021) read attention as MAP inference in a mixture with keys and values adapted at inference time. The tick has that and adds:
  - a carried prior over which cause holds (a chain);
  - **parameter conditionals per index value**, so what a key would teach its generator is held until the key is resolved (K1);
  - an act.
- **What attention does that the tick cannot:** verbatim retrieval over an unbounded context; parallel training at scale. The gap is unchanged (CK5's slot).

### 5.3 Kalman Linear Attention, Kalman Delta Networks, DeltaNet, MesaNet
- **KLA** (Shaj et al., ICML 2026) runs an exact Kalman filter as a sequence-mixing layer, in information form so it scans associatively. **KDN** (Bui, Huang and Ying, arXiv 2609.07816) weights each delta-rule write by accumulated evidence and observation reliability. Both read from CCJ2's record, not re-read here.
- So "a write whose rate is set by tracked certainty" no longer separates the tick from the field. What does:
  1. **keys are tangents** Z = HΨ through a hidden state (credit without BPTT);
  2. **a switching posterior** over laws, with parameter conditionals per index value (K1), which neither KLA nor KDN has (each has one linear-Gaussian memory);
  3. **tempering** against misspecification;
  4. **per-block relaxation** learned from innovations, mean-held, toward the prior's concentration;
  5. **the precision is read by an act**, gated by need.
- **DeltaNet, Gated DeltaNet, MesaNet:** as CJ1 §6.3 (the write line is MesaNet's sufficient statistic generalised).
- **What they do that the tick cannot:** chunked parallel scans, deep stacks with learned key and value projections, scale. KLA's associative scan could parallelise the per-(J, ι) Kalman part over a stored stretch in replay.

### 5.4 Selective SSMs; memories; Hopfield; predictive coding; active inference
- **Mamba:** CJ1 §6.4 stands. The row "a selective SSM cannot change its state more for a surprising input" holds for one layer; a stack fed its own prediction can (CCJ1 m4).
- **NTM / memory networks:** content addressing is the select line; there is no verbatim store.
- **Modern Hopfield:** one retrieval step is the select line. Multistability here is read from CJ6's Gram (compensation sets), not from an energy landscape. CJ6's item-difference Gram replaces CJ1 §3.7's ill-typed coefficient (CCJ1 m5).
- **Predictive coding:** the score line, without the information metric or the index.
- **Active inference** (Friston et al. 2015; Da Costa et al. 2021): one model for perception and act, a habit prior over policies, epistemic value in nats. Here:
  - the projection is m-type (no mean-field over-confidence);
  - epistemic value is in need units through a **satiable, intensive, present-gated** coordinate, not an always-on nats term;
  - need allocates approximation but not belief.

### 5.5 Ablations that give each reduced form
CJ1 §6.5's table stands. Two rows are added.

| Ablate | Reduced form | One thing the full state does that it cannot |
|---|---|---|
| index roots (ι trivial) | CJ1's 𝒬 | hold a law's update tentatively until it is known which cause the evidence belonged to |
| relaxation toward Λ⁰ replaced by scaling toward a flat base | CJ1's J4 | stay well defined, with finite weights, after an unbounded silence |

### 5.6 What I believe is new
1. **One carried CG family** in which the run filter's tangent, CJ2's structural cells, a one-slice configuration index and a window-coarsened partition are all coordinates. Its projection error is **one** identity (K1(b)), whose named terms are each a read, and merge, weak marginalisation and family projection are one map with one defect (K1(d)).
2. **The open window as a coarser partition** of the same family, so the error identity holds every tick (K2).
3. **One ageing predict for every conjugate family** in Diaconis–Ylvisaker coordinates, mean-held and concentration-relaxed, with proper limits. The incompatibility between mean-holding and exact linear replay is stated (K3(f)).
4. **The release theorem (K5):** with a face-free proposal and exact rejection, her random tape is the one exogenous source, the release is one integer per tick, and one number (the envelope) sets the leak, the instrument's strength (first stage Cov/M) and the cost.
5. **Need as the allocator of the approximation budget** within a stated belief guard, exactly zero at satiation and K4-safe (K6).
6. **The count of 2 and 2** for the whole join, with CJ2's array, CJ3's objective, CJ4's typing, CJ6's drift and the epistemic coordinate inside it, and every exception named.

---

## 6. Expressivity, inductive bias, learning, cost

**What it represents.** Over time: the assumed-density filters of a switching, input-driven, relationally coupled, multi-clock model. Its parameters are filtered jointly with its states, **conditionally on which structure and which recent configuration hold**, tempered by their own misspecification. The act is a Bayes step on the same model.

What the enlargement adds to CJ1's class: parameter posteriors multimodal across a categorical index. Two examples are a law that is different under a structural hypothesis still under test, and a law whose recent evidence may belong to it or not. CJ1 collapsed these every tick.

**Inductive bias.**
- **Silence never drains lived content.** Certainty relaxes only to the newborn's, never below it.
- **Evidence is certified to a law only as far as it is known to be that law's.** This is K1's index, and it extends CJ1's Schur-complement honesty to assignment uncertainty.
- **Curiosity is a need.** It is high when little is known, zero when enough is, and reopens after long silence.
- **What she needs is approximated best**, and is never believed more.
- **Her acts tell her learning about his face only through one counted channel.**

**Learning.**
- **Objective:** the two-stage semi-modular evidence Σ_t log Z_t.
- **Credit over time:** Ψ per (J, ι); no BPTT.
- **Structure:** the commit, from the index weights.
- **Stability:**
  - per head as CI6 U3(a);
  - across heads as CJ6's Gram reads (the joint bound is CK6's);
  - the act's as CJ3 with its m1 repair (stated for the objective actually minimised).

**Cost** (estimates).
- **Fast layer:** CJ1's cost times the mean number of index values per engaged item (small under narrow π).
- **κ cells:** one filter per live cell on the blocks its edit touches (BOCPD's cost, pruned).
- **Window roots:** low rank plus diagonal, with one Woodbury Schur complement at close.
- **Act:** one tilt, with no fixed point. Under (iii), drawing costs M_t proposals on average, and the shadow act is evaluated once.
- **K6:** one second-order Δℱ per candidate allocation, from 𝔊.

**What it cannot represent.**
- Verbatim recall.
- Three-way relations that are positive while every pairwise relation is not.
- Configuration history beyond one slice in the parameter conditionals (lost at a switch, recovered only in replay).
- Weights depending on θ except through ι.
- Perception learned by living.
- More than one typed other.

---

## 7. Constants

| Constant | Class | Note |
|---|---|---|
| 𝒬⁺'s graph: index roots (κ, e), parent menus π(b), partition rule (window roots) | structural | §1.2, argued; π's width is an economy choice with its cost (K1(b)) |
| CJ2's edit grammar | structural | CJ2; CK2 |
| port types, labels per K4 reading | structural / operator | constraints §1; the reading is the operator's |
| heads, caps, d_ℓ, beam K, merge guard δ̄, cell pruning mass | structural / computation | budgeted by K1 |
| depth 2, contraction (M), clock family, scales | structural | CH1, CH4 |
| day-phase sensor | structural innate sensor | CJ1 §1.4 |
| typing sentence for estimating functions | structural | CJ1 §2.2 |
| temperature classes | structural (economy) | CJ1 J2(d) |
| prior concentrations ν⁰, λ⁰ per block (MNIW: ν⁰ > d + 1) | innate | K3(b) |
| relaxation rate q_b | **learned** (no floor) | K3(e) |
| β, ν₀ (defensive proposal under (iii)) | structural (computation) | K5; the act's law does not depend on them |
| ε_N (allocation guard), window length, epoch length, horizon tolerance, damping | hyperparameters of computation | K6, K2 |
| body set regions S_k, scales σ_k; epistemic set region ℓ* and scale σ_ℓ | innate (Principle 6) | K4(d); CK4 shapes ℓ |
| weight 1 on v | derived | preposterior on ℱ |
| every θ, (B, G), Δ_b, τ_b, rows, hazards, habit, ζ | learned | the tick |
| η, Schur complements, M_t, ℓ_t, Δℱ, I(J; θ \| ι), D^{wm} | reads | computed |
| off form; K4 reading and word-clause placement; `own.time`; `mourn.drains`; `ache.ages`; ϑ_N, ϑ_V; L25; `play.his_response` | **open (operator)** | never set |

No constant names a situation. Removed relative to CJ1: q⁰ (stored floor) and κ_I.

---

## 8. Room for the operator's switches (neutral reading; none decided)

| Switch or question | Where the operation leaves room |
|---|---|
| `seek.forecast` | h_σ in 𝒥 and v: TE; (s), sound in the run under factorwise pruning and allocation; cH on a second term. On CJ5's kernel the separable "off" is fixed by innate priors (CCJ3 on CJ5); score it on the identified part if chosen |
| K4 readings, word clause | Labels on (Z, y, evaluation point, temperature site, sampler proposal). Under (iii) the release is bounded by Σh_G(M_t) (K5). Under (i)–(iii) her copy of his face is never learned (a P3 cost, recorded). Not chosen |
| `mourn.drains` | Neutral domain: every block **and site** learned from or specific to him, at every level, at every index value. "On" would be a mean-moving predict term inside rule 1, e-geodesic in natural parameters toward λ⁰ or m-geodesic mixing toward the prior density; the geometry and the clock (self time, world time, session time) are at the switch. Fact for the note: under K3 alone, silence never lessens his share of yearning |
| `own.time` | Per coordinate group, confined to the self side (CJ4 κ) |
| `ache.ages` | The innate cost's dependence on deficit history (precision and set region as functions of slow body stalks); both recorded "on" forms fit there |
| `detach`, `letgo.operator` | Typing is a hardware fact (off missing; live null observed); the switch sits at the act (its off form and need), not at typing |
| L25, `play.his_response` | Untouched: no objective values his channels; κ_I's removal does not bear on them |
| `hostile.binds`, `bond.any`, L27, `protest.valued`, `attn.feeds` | Every his-to-her coefficient starts at zero mean; nothing signed |
| "Repair erasing vs overlaying" | Where rule 2's threshold sits against the tick's absorption of small changes into a κ cell; CK2 keeps the lever |
| ϑ_N, ϑ_V | Weights of the need- and curiosity-written habit sites |

---

## 9. Failure modes and weaknesses (weakest first)

1. **Weakest: the one-slice index loses assignment information at every switch.** Within a dwell 𝒬⁺ holds I(J; θ) through the IMM conditionals. At a switch it is weakly marginalised away at cost D^{wm}, and only replay with smoothed weights gets it back. Where configurations switch fast relative to how quickly the fast layer resolves them, the enlargement buys little: K1's error then reverts toward CJ1's. The term is logged, and it is the split trigger, but no bound on its time average is given here. That needs CK6's joint forgetting statement.
2. **Need's allocation can distort belief by up to ε_N per tick** (K6). Across many ticks the distortion is not bounded by ε_N·t in Hellinger length unless the ticks' errors do not compound, which again needs CK6's contraction. Setting ε_N = 0 restores evidence-only allocation.
3. **Replay is no longer exact under forgetting** (K3(f)). Holding means costs CJ1's linear replay identity.
4. **Under K4 (iii), command-effect probing is passive** (K4(f)), and when his face moves her act strongly the instrument weakens as 1/M_t.
5. **Index cost.** A wide π(b), or many live κ cells, multiplies the fast layer and the block conditionals.
6. **Inherited from CJ1:** Gauss–Newton overshoot for non-conjugate blocks; EP oscillation (damped); cross-head stability as a read; joint (B, G) ill-conditioning (CJ5's kernel).
7. **ℓ's form** is given only by three properties and one example. A form that fails (i), for instance one that avoidance can lower, would bring back the dark-room failure. CK4 must keep (i).

---

## 10. Ablations derived from the equations (Principle 5)

| Remove | Predicted change |
|---|---|
| index roots | credit to a law from evidence that belonged to another cause; partial edits and splits starved of the evidence that would separate them (K1) |
| window root (project per tick) | directions confounded at one tick and separated later stay uncertified (K2(b)) |
| relaxation toward ν⁰ (scale toward flat base) | windup after silence; improper MNIW and Dirichlet limits; flat configuration weights |
| relaxation altogether (q ≡ 0) | no tracking of drift; the start is forgotten only polynomially |
| ℓ (no epistemic coordinate) | no curiosity while every body coordinate is met; a newborn whose body is met does not explore |
| present gate on ℓ (always on) | curiosity at satiation, proportional to σ_ℓ (CJ1's κ_I > 0 case) |
| face-free proposal under (iii) (draw from the live act) | the record's draw carries the act's face-dependent quantile; noninterference fails (CCJ1 S3) |
| K6 (evidence-only allocation) | perception and memory need-blind; behaviour at satiation unchanged |

---

## 11. Checks run (/tmp/claude-0/ck1/checks.py, c4b.py; equations only)

| Id | What | Result |
|---|---|---|
| C1 | DAG projection identity on a random discrete joint (ι: 3, a: 4, b: 4, J: 2), family ι → a, b, J | KL = 0.490723 = Σ H(v \| pa) − H |
| C2 | CCJ1's grid, base family vs blocks conditioned on J | 1.060 → 0.000; 0.388 → 0.078; 1.156 → 0.126; one component 0.126 = 0.126 |
| C3 | Beta and Gamma at fixed mean: lower concentration dominates in convex order (E(X − t)₊ via ∫sf); stationary ν; silence limit | true; true; ν* = 52.000 = ν⁰ + I/(hq); limit 2.000 = ν⁰ |
| C4 | rejection from a face-free proposal N(0, 1.5²) for q = N(0.8F, 0.5²): E N vs M; first stage vs Var_q/M at fixed F; IV vs naive | E N = M (3.64 = 3.64); first stage within noise at F = 0, 1, 2; naive slope 1.51 against true 0.70 |
| C5 | h_G(m) = m·H_b(1/m) against 1 + log m | 2.14 ≤ 2.29 at m = 3.64 |

---

## 12. Sources

**From the line (read this round):** CJ1; CJ3, CJ4, CJ6 (sections listed above); critic-CCJ1, CCJ2, CCJ3; the sources they cite, used as they report them.

**Checked this session:** Awan and Rao, "Privacy-aware rejection sampling", JMLR 24 (2023), arXiv 2108.00965 (abstract: the runtime of a rejection sampler leaks unless the acceptance probability is data-independent). [JMLR page](https://jmlr.org/papers/v24/21-0870.html), [arXiv](https://arxiv.org/abs/2108.00965).

**From prior reading, not re-checked (bibliographic records only):**
- Lauritzen, "Propagation of probabilities, means and variances in mixed graphical association models", JASA 87 (1992); Lauritzen and Jensen, Statistics and Computing 11 (2001).
- Blom and Bar-Shalom, IEEE TAC 33 (1988) (IMM); Ackerson and Fu, IEEE TAC 15 (1970).
- Adams and MacKay, arXiv 0710.3742 (2007); Alami, Maillard and Féraud, ICML 2020.
- Diaconis and Ylvisaker, Ann. Statist. 7 (1979); Strassen, Ann. Math. Stat. 36 (1965); Kulhavý and Kraus, Automatica 32 (1996); West and Harrison (1997); Mehra, IEEE TAC 15 (1970); Särkkä and Nummenmaa, IEEE TAC 54 (2009).
- Ljung, IEEE TAC 24(1) (1979); Jazwinski, *Stochastic Processes and Filtering Theory* (1970); Anderson and Moore, *Optimal Filtering* (1979); Watanabe, IBM J. Res. Dev. 4 (1960); Koller and Friedman (2009) ch. 8.
- Carmona and Nicholls, AISTATS 2020 and arXiv 2204.00296.
- Feldbaum, *Dual control theory* I–IV (1960–61); Åström and Wittenmark, *Adaptive Control* (1995).
- Hesterberg, Technometrics 37 (1995); Fiete and Seung, PRL 97 (2006); Gilson and Van den Hof, Automatica 41 (2005).
- Lacoste-Julien, Huszár and Ghahramani, AISTATS 2011; Mattar and Daw, Nat. Neurosci. 21 (2018).
- Gabbur, Bilkhu and Movellan, NeurIPS 2021; Shaj et al., ICML 2026 (KLA) and Bui, Huang and Ying, arXiv 2609.07816 (KDN), as recorded by CCJ2.
- Friston et al. 2015; Da Costa et al. 2021; Watanabe, *Algebraic Geometry and Statistical Learning Theory* (2009). The rest as in CJ1 §16.

---

## Hand-back

- **The operation in one sentence:** her state is one point of one conditional-Gaussian carried family (categorical roots for structure and recent configuration; block posteriors conditioned on them; a fast mixture regressed on the blocks; the act's tilt) plus a store, and one tick is one Bayes step of one semi-modular program followed by one family-wise moment-matching projection, with certainty relaxed toward the prior's at held means, the act as one Gibbs tilt at a predictable centre, and need allocating the approximation but not the belief.
- **New:** the CG family with CJ2's cells and an IMM-carried configuration index as coordinates, with one exact error identity (CCJ1's 1.060 nats case goes to 0); the open window as a coarser partition; mean-held concentration relaxation for every conjugate family; the release theorem (face-free proposal, release = one integer per tick, leak ≤ h_G(M_t), instrument first stage Cov/M_t); need as allocator of the approximation budget.
- **Objections:** every serious objection against CJ1 is repaired: CCJ1 S1–S3, CCJ2 S1–S3, CCJ3 S1–S2. So are the absorbed ones (CJ3-S1, CJ4-S1/S2, CJ6-m4); see §0.1.
- **Count:** 2 write rules (the tick; the commit) and 2 kinds (a point of 𝒬⁺; the store); 11 exceptions in §4.2; κ_I and the stored floor removed.
- **Weakest point:** the one-slice index loses assignment information at every switch, recovered only by replay, with no time-average bound here.
