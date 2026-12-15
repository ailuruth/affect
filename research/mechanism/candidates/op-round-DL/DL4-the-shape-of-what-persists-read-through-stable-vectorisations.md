# DL4: The shape of what persists. At every commit, her learned world is run once, open loop, under the line's need-free reference input. The cloud of predictive coordinates it visits gets a distance-to-measure filtration, and persistent homology is computed on it. The shape reaches the act through two continuous, stable vectorisations and nothing else. One is a persistence image banked over a ladder of time rates: what persists across scales, and across her life. The other is a per-tick phase field: for every persistent loop, the circle-valued coordinate of where she is now on it, weighted by a ramp that is exactly zero below the stability theorem's own error budget. No Betti number, cluster, class index, landmark id or Mapper node is ever formed for any use but a read.

**The core, in one paragraph.** This design adds one step to the commit and one read to the tick. It adds no rule and no kind.
- **The cloud.** At commit e, the line's model M_ϑ is driven open loop by the reference input ν_∅ (DH2 §1.3), filtered by F_ϑ, and its normalised predictive coordinates z̃ are recorded. This gives an empirical measure μ_e on the coordinate space. μ_e depends on ϑ, ν_∅ and the tape, and on nothing her need touches except through ϑ*'s misspecification route, which the line already shares (Prop. NF).
- **The filtration.** The DTM-filtration of μ_e (Anai et al.) on a maxmin landmark set, at a small ladder of mass parameters m_1 < … < m_J. Each rung is a 1-parameter slice of the (scale × density) bifiltration.
- **The barcodes.** Persistent homology H₀ and H₁, with field coefficients, gives diagrams D_e^{k,j}.
- **What feeds the act, and only this.**
  - (i) The banked persistence image Ī^{(r)}_e(g) = (1−γ_r)Ī^{(r)}_{e−1}(g) + γ_r I(D_e)(g) on a fixed grid g, at a ladder of rates γ_r.
  - (ii) The phase field ϖ_t(g): for every H₁ class k, Perea's sparse circular coordinate h_k(z̃_t) ∈ S¹, gauge-fixed and oriented by continuous need-free quantities, weighted by w_k·a_k(z̃_t) and spread on the grid by a kernel at the class's diagram point.
  - (iii) The scalar 𝔡_t = d_{μ_e,m_j}(z̃_t), how far her present coordinate lies from her world's own mass.
  - All three are Lipschitz in their inputs, with stated constants, inside a commit (Props. STAB-I, STAB-ϖ). None is an index (Prop. NB).
- **Why.**
  - Attention, SSMs, delta-rule memories, Hopfield networks and predictive coding read the record pointwise: kernel sums, linear functionals or gradients. Persistent homology reads it globally and non-additively (check C3). A loop is present in the union of two arcs and absent in each arc.
  - It is invariant to the code's re-presentation up to the code's distortion (Gromov–Hausdorff stability). That suits a coordinate that drifts with every commit.
  - It turns "where along a recurring structure of her world she is" into a coordinate that a linear readout can use, without anything naming the structure.

**Count: 2 write rules, 2 kinds of state; no exception added.**
- **Kind 1, written only by the commit:** the shape cache. It holds the landmarks, their DTM values, the diagrams, the integer-lifted harmonic cocycles with their vertex potentials, gauges and orientations, and the image bank. It is a deterministic function of ϑ, ν_∅ and the tape. It sits beside T and 𝒬.
- **Rule 1:** reads ϖ_t, 𝔡_t and Ī. FEED row 1 widens from "z̃ only" to "z̃ and need-free continuous functions of z̃ and the shape cache".
- **Kind 2 (the store) is untouched.** The shape of the *lived* store is a read, and a row (S-lived) beside ϑ_N's lived rows.

Designer DL4, round DL (a widening round at half pace), 2026-12-15. Slot (00-brief.md, DL4 row): *topological data analysis and persistent homology (new). The shape of what persists. Persistent homology, filtrations, the stability theorem, Mapper, as an operation on her state and record: what shape her lived state space has, which features persist across scales and time, and how that feeds (or does not feed) the act. Nothing named; nothing discrete fed by the back door.* The coordinator adds: feed the act only through a continuous, stable vectorisation, never a discrete index; say what is need-free, how it is learned from her own life, its cost, and how it joins the line; compare with attention, SSMs, memories and predictive coding; credit primary sources read in the original.

**Read (binding).**
- Round DL's 00-brief.md; problem-core-operation.md; /home/user/affect/brief.md (Principles 1–10).
- report.md: the summary after round DK, and Report 113.
- DK1 §0–§1 (the join's objects, rules and ordering); DK2's head and its habit notation (ξ the need-free habit regressor read through z̃; the tilt kept apart).
- DH2 §1.3–§3.5 (ν_∅, the coordinate z, Prop. SMOOTH, FEED and Clause BAR, the act-neutral row); DG2's head (the causal-state quotient, FREE, the FEED table).
- critic-CCDK1's alternative slot line (persistent homology "as structure that keys and splits cannot see, with stability theorems as the certificate"), found by ripgrep. Ripgrep of research/ for persistent homology, barcodes, circular coordinates and Mapper: no earlier design in the line uses the field.

**Independence.** I read no other round-DL design.

**Sources read in the original this session (web; §14).**
- Adams et al. 2017 (persistence images): Theorem 3's L¹ bound, its constant, and Remark 1 (no W_p stability for p > 1).
- Anai et al. 2020 (DTM-filtrations): Definition 4.1, Prop. 4.2 (‖d_μ − d_ν‖_∞ ≤ m^{−1/2}W₂), Theorem 4.5 (the interleaving bound with the approximation terms c(Γ, m)).
- Perea 2020 (sparse circular coordinates): the algorithm (§1.2), Theorem 3.2's classifying map (11), the subordinated partition of unity (13), the vanishing edge weights (15), and the closing remark that stability of the coordinates is open.
- Abstracts or records: Wagstaff et al. 2019; Skraba and Turner 2020; Merrill and Sabharwal 2023; Cohen-Steiner, Edelsbrunner and Morozov 2006 (vineyards); Gardner et al. 2022.

**No validation.** I ran no simulation, scripted partner, gate or benchmark. Five equation checks are in /tmp/claude-0/DL4/c.py, with output in c.out (§13). Each checks a stated inequality or identity on fixed or random numbers. None models her, another party or a situation.

**Words.**
- **filtration:** a nested family of simplicial complexes indexed by a scale;
- **barcode / diagram:** the multiset of (birth, death) pairs of homology classes along it;
- **persistence:** death − birth;
- **landmark:** a point of the cloud on which the complex is built (maxmin sampling, tape tie-breaks);
- **shape cache:** everything the commit's Shape step writes;
- **rung:** one mass parameter m_j;
- **bank:** the images at a ladder of time rates.

---

## 0. The operation, defined once (as it joins the line)

### 0.1 Objects and shapes

- **The coordinate space.** 𝒵 = [0,1]^K, holding DH2's test-probability coordinate z (normalised as z̃, the line's habit coordinate), with the Euclidean metric d. K is the number of tests in T.
- **The reference cloud (kind 1, rebuilt each commit).** μ_e = (1/N_∅)·Σ_{n=1}^{N_∅} δ_{z̃_n}. Here z̃_n are the coordinates visited by N_∅ tape-seeded steps of F_ϑ driven by u ∼ ν_∅ open loop, with outputs drawn from M_ϑ. This is DH2's ∅-labelled dream law: need-free at every ϑ_N row, with support on the command classes. Burn-in is b_∅ steps, and the samples are thinned by the filter's certified mixing time (§6).
- **Landmarks Λ_e ⊂ supp μ_e (kind 1).** n_L points, chosen by maxmin from a tape-drawn seed, with coverage radius r_Λ = max_n min_{ℓ∈Λ} d(z̃_n, ℓ).
  - **Landmark epochs.** Λ is kept across commits while r_Λ, recomputed on the new cloud, stays ≤ 2 r_Λ^{(0)} (its value when the landmarks were chosen). When it exceeds that, a new landmark epoch opens. Within an epoch the complex's vertex set is fixed, and only filtration values move.
- **The filtration, per rung j (Anai et al., p = 1).**
  - **Vertex values:** f_j(ℓ) = d_{μ_e,m_j}(ℓ), with d_{μ,m}(x) = ( (1/m)∫₀^m δ_{μ,t}(x)² dt )^{1/2} and δ_{μ,t}(x) = inf{r : μ(B(x,r)) > t}.
  - **Edge values:** f_j(ℓℓ′) = max{ f_j(ℓ), f_j(ℓ′), (d(ℓ,ℓ′) + f_j(ℓ) + f_j(ℓ′))/2 }.
  - **Higher simplices:** the maximum over their edges (the Rips closure).
  - So the DTM-Rips filtration 𝔽_j is a monotone function on the full simplicial complex on Λ, truncated at dimension 2.
- **Diagrams.** D_e^{k,j} = Dgm_k(𝔽_j) for k ∈ {0, 1}, j = 1..J, with coefficients in ℤ/q, for a tape-drawn prime q > 2 (Perea §1.2, step 2). Infinite H₀ bars are truncated at the filtration's maximum.
- **The ramp (persistence weight).** For a point u = (b, d) ∈ D^{1,j}:

  w(u) = ρ( (d − b) − π_0 ) · ρ( d/2 − max{b, r_Λ} − π_0′ ),  ρ(x) = x_+² / (x_+² + π_1²).   (W)

  - w vanishes, together with its first derivative, at the stability budget π_0 (§2.3), and is C¹ and monotone above it.
  - The second factor is Perea's existence condition max{a, r_L} < b/2, made continuous.
  - The same ρ((d − b) − π_0) weights H₀ points in the image.

### 0.2 The forward map, rule 1 (the tick)

Rule 1 is as in the line (DK1 §0): flow, perceive, views, tape, emission, bands, filing. One read is added, computed at the tick from z̃_t and the shape cache. It is never stored.

**(a) The distance to her world's mass.**

  𝔡_t^{(j)} = d_{μ_e,m_j}(z̃_t), j = 1..J.   (D)

This is 1-Lipschitz in z̃ (Anai et al. Prop. 4.1).

**(b) The phase field.** For each H₁ point u_k = (b_k, d_k) ∈ D_e^{1,j} with w_k := w(u_k) > 0, the commit has stored the following.
- **Scale:** α_k = t·max{b_k, r_Λ} + (1 − t)·d_k/2, Perea's step 3, with t a structural constant.
- **Cocycle:** an integer-lifted cocycle η_k on R_{2α_k}(Λ), with its harmonic representative θ_k = ι(η_k) + δ⁰τ_k. The representative is harmonic in Perea's weighted inner product, with edge weights ω(ℓ,ℓ′) = |2α_k − d(ℓ,ℓ′)|_+.
- **Gauge and orientation:** a gauge γ_k and an orientation s_k (§0.3).

Then, with Perea's partition of unity φ_ℓ(z) = |α_k − d(ℓ,z)|_+ / Σ_{ℓ′}|α_k − d(ℓ′,z)|_+ (his eq. 13):

  h_k(z) = exp( 2πi ( τ_k(ℓ_j) + Σ_ℓ φ_ℓ(z)·θ_k(ℓ_j, ℓ) ) ), for any ℓ_j with d(ℓ_j, z) < α_k   (Perea, Thm 3.2, eq. 11)

  a_k(z) = min{ 1, Σ_ℓ |α_k − d(ℓ,z)|_+ / α_k }   (the cover factor: 0 off the cover, continuous)

  ϖ_t(g) = Σ_k w_k·a_k(z̃_t)·κ_σ(g − u_k) · [ Re(e^{−iγ_k}h_k(z̃_t)),  s_k·Im(e^{−iγ_k}h_k(z̃_t)),  ν_k(t) ]   (PH)

Here:
- ν_k(t) = arg( h_k(z̃_t)·conj h_k(z̃_{t−1}) ) / π is the gauge-invariant phase increment (check C5), set to zero when either factor's a_k is zero;
- κ_σ is the persistence image's Gaussian, on the (birth, persistence) plane;
- g ranges over the fixed grid 𝒢 (§6).

ϖ_t ∈ ℝ^{|𝒢|×3×J}. Where several classes share a region of the diagram plane their channels add. No class is ever addressed by its index.

**(c) The banked image (read from the cache; it changes only at commits).** I(D)(g) = Σ_{u∈D} ρ(pers(u) − π_0)·κ_σ(g − T(u)), with T(b, d) = (b, d − b) (Adams et al.). Ī^{(r)}_e is defined in §0.4.

**(d) What the habit reads.**

  ξ_t ← [ ξ_t(z̃_t) ; 𝔡_t ; L_ϖ ϖ_t ; L_I Ī_e ].   (FEED-1′)

- L_ϖ and L_I are learned linear maps in the habit's own parameter block, the PersLay-style learned weighting (Carrière et al.) folded into the readout.
- Everything else the act reads is unchanged.
- The tilt (need) is not given these features by this design. Whether the tilt's forecast may read them is §10's `seek.forecast` row.

### 0.3 Gauge and orientation without a choice

A circular coordinate is defined up to a rotation, and up to a reflection (the cocycle's sign). Both must be fixed by continuous, need-free quantities, or the act would read an arbitrary convention.
- **Gauge:** γ_k = arg Σ_n h_k(z̃_n)·a_k(z̃_n), the circular mean under the reference cloud. If the mean resultant R_k = |Σ_n h_k a_k| / Σ_n a_k is small, the gauge is ill-defined. So the Re/Im channels are further multiplied by ρ(R_k − R_0). They fade continuously when the cloud is uniform around the loop, and only the increment channel ν_k remains. That channel is gauge-free.
- **Orientation:** s_k = tanh( c_k / c_0 ), where c_k = mean over the reference trajectory of ν_k is the loop's net circulation under ν_∅. A loop that her world runs one way under an indifferent input has a sign. A loop with no net circulation gives s_k → 0, so the sine channel fades and only orientation-free channels remain (cosine, |ν_k|).
- R_0 and c_0 are scale constants (§6). Both are reads of μ_e's own trajectory, so they are need-free.

### 0.4 Learning, rule 2 (the commit): the Shape step

After DK1's steps 1–3 (score, HM±, re-filter and refresh), and before step 6 (readers), the commit runs:

**S1. Dream.** Draw the reference trajectory under ν_∅ from the tape (N_∅ steps after burn-in) and form μ_e.

**S2. Landmarks.** Keep Λ unless the coverage condition fails (§0.1). Otherwise run maxmin on μ_e's support and open a new landmark epoch.

**S3. Filter values and persistence.** Compute f_j on Λ's 2-skeleton at each rung. Compute H₀ and H₁ persistent *co*homology with the cohomology-first reduction (de Silva, Morozov, Vejdemo-Johansson; Bauer's Ripser). Inside a landmark epoch, the update can follow the vineyard (Cohen-Steiner, Edelsbrunner, Morozov): each transposition of adjacent simplices costs linear time.

**S4. Circular data.** For every H₁ point with w > 0, at every rung:
- lift its ℤ/q cocycle to ℤ (Perea step 4);
- solve the weighted least squares for τ_k, with the vanishing edge weights;
- compute γ_k, R_k, c_k, s_k on the reference trajectory.

**S5. Images and the bank.** Compute I(D_e^{k,j}) and update

  Ī^{(r)}_e = (1 − γ_r)·Ī^{(r)}_{e−1} + γ_r·I(D_e),  r = 1..R,  γ_r = 2^{−(r−1)},  plus Ī^{(∞)}_e = (1/e)·Σ_{e′≤e} I(D_{e′}).   (BANK)

Ī^{(∞)} is the running mean over her whole life.

**S6. Write the shape cache** (kind 1). Nothing else is written, and no gradient flows into ϑ, T, Λ or the cache (FEED 5 holds: shape is read, never optimised).

**What learns, and from what.**
- **The shape itself is not a learned parameter.** It is a read-out of ϑ, which is learned from her life by the line's existing fit (K-CE). So the shape of her world is what her life has taught her model, summarised.
- **Learned in the habit:** L_ϖ and L_I, by whatever objective the habit already has. They choose which regions of the diagram plane, which rungs and which rates matter for her acts. This is PersLay's or Hofer et al.'s learned weighting, as a readout.
- **No topological loss** (Chen et al.; Moor et al.; Carrière et al. 2021, "optimizing persistent homology based functions") is used anywhere. A habit gradient through the diagram into z̃ or ϑ would let her objective sculpt the shape of her own state space. That is the opposite of reading it, and need would reach the target. It is excluded by FEED 5 and stated as Prop. NF(c).

### 0.5 Composition over time

- **Ticks:** ϖ_t and 𝔡_t move continuously with z̃_t (Prop. STAB-ϖ(a)).
- **Commits:** the cache moves. Inside a landmark epoch the complex is fixed and the diagrams move by at most the filtration's sup change, which is bounded by the change of μ_e in W₂ (Prop. STAB-I). The image bank integrates diagrams over commits at R + 1 rates.
- **Across her life:** "what persists across scales" is persistence in 𝔽_j. "What persists across time" is mass in the slow members of the bank: a diagram point that sits in the same region commit after commit accumulates in Ī^{(R)} and Ī^{(∞)}, and one that flickers is diluted there. No matching between commits is formed, so no identity of a feature, which would be an index, is ever needed.

---

## 1. Why topology, for an internal state

**What persistent homology sees that the line's operations do not.** Every operation in the line reads her coordinate *pointwise*:
- the habit through ξ(z̃);
- the store through kernels on z̃;
- 𝒬 through a hard partition (barred from the act);
- the tests through likelihood ratios of groups.

None of them reads the *global, multi-scale connectivity* of the set her world moves on:
- which regions are joined at which scale (H₀);
- which regions are joined around something, so that one can go round and come back without passing through the middle (H₁).

These are non-local and non-additive. Check C3: two arcs of a noisy ring each have total H₁ persistence 0, and their union has 0.459. So no linear functional of the measure, Σ_n φ(z̃_n), computes them, whatever φ is.

**Inductive bias, and why it fits.**
1. **Invariance to presentation.** Persistence diagrams depend on the metric only up to its distortion. For finite metric spaces the Rips diagram moves by at most 2·d_GH (Chazal, de Silva, Oudot), and Betti numbers are invariant under homeomorphism. Her coordinate z̃ is re-presented at every commit (DI3's drifting code). A feature of the readout that is a function of the shape survives a re-presentation that the pointwise features do not.
2. **Recurrence as a coordinate.** A persistent loop in her world's reference cloud is a recurrence: a way the predictive state can go round and return. Its circular coordinate makes "where on that recurrence" a linear feature (cos, sin). That is impossible for a linear readout of z̃ when the loop is embedded non-linearly. The habit can then learn phase-dependent acts. *Illustration only, not a part:* if the exchange with another has some cycle in what returns after her commands, she could come to time an act to its phase. Nothing in the mechanism knows any cycle exists.
3. **Scale-free robustness.** The stability theorem (Cohen-Steiner, Edelsbrunner, Harer) and its DTM form (Anai et al.) say that features below an explicit error budget may be noise, and features above it are certified. The ramp (W) turns that certificate into the weight. So *what is real at the record's resolution* is decided by a theorem, not by a threshold someone tuned.
4. **Density without categories.** The DTM rungs are slices of the (scale × density) bifiltration (Carlsson and Zomorodian's multiparameter persistence). Lighter rungs see thin structure, and heavier rungs only what carries mass. No rung, cluster or basin is ever named.

**What it adds in information.** σ(ϖ_t, 𝔡_t) ⊆ σ(z̃_t, ϑ, tape), so at a fixed version it adds nothing the habit could not in principle form from z̃. Ī adds a summary of ϑ's *history* (versions e′ < e). The habit does not otherwise see that, but it is a function of ϑ's path only, and so it is need-free where ϑ is (Prop. NF). Like DH2's z, this is a re-presentation chosen for its bias, not a new source.

---

## 2. Propositions

### 2.1 Prop. NF (need-free)

**(a)** At a well-specified, identifiable M_ϑ, μ_e, Λ, the diagrams, the cocycles, the gauges, the orientations and the bank are functions of (ϑ_{≤e}, ν_∅, tape) only. So they are need-free at every ϑ_N row.
- *Proof.* ν_∅ is a fixed law (DH2 §1.3). The tape is need-free. ϑ at a well-specified model is ϑ*, the same for every filed (η, u) law (DH2 §2.3, White). S1–S6 read nothing else. ∎

**(b)** Under misspecification, need reaches μ_e through dϑ* = −H⁻¹∫∇ℓ̄ d(X′ − X), the line's one shared route. The shape adds no second route.
- *Read:* the image distance ‖I(D_e) − I(D_e^{R-IW})‖₁ between the cloud under ϑ and under DH2's importance-weighted refit. Where R-IW is adopted it closes the input half, as for z.

**(c)** The habit's gradient never reaches the shape. L_ϖ and L_I are downstream of a stop-gradient at S6. So need, which acts on what the habit is trained to do, can choose what she does with the shape and never what the shape is.

**(d) What is not need-free, and stays a read.** The persistent homology of her *lived* store, with z̃_s weighted by W_s, is need-laden through coverage at ϑ_N's lived rows, exactly as 𝒬's estimate is (DH2's table). It is computed as a read, Shape-lived, at no extra cost (same code, different measure). It drives nothing (row S-lived, §10).
- The gap between the lived shape and the reference shape, ‖I(D^lived) − I(D^∅)‖₁, is a coverage read. It shows where her life has not gone (an unfilled region of the reference cloud) and where it went that her world, run indifferently, rarely goes.

### 2.2 Prop. NB (no back door)

**(a)** Every quantity in (FEED-1′) is a continuous function of (z̃_t, z̃_{t−1}) at a fixed cache. Its parts:
- 𝔡 is 1-Lipschitz.
- h_k is continuous on the cover (Perea, Thm 3.2).
- a_k and φ_ℓ are continuous and vanish together at the cover's edge, so the product a_k·h_k extends continuously by 0. Off the cover, h_k is unused and its factor is zero.
- ν_k's arg-branch: ν_k jumps only if |Δ arg| crosses π within one tick. Under the filter's certified Lipschitz constant and α_k-scale cover this needs a tick displacement of order α_k, so it is a step size condition. Read: the share of ticks at |ν_k| > 1/2, which should be ≈ 0.

**(b)** No integer is formed:
- Betti numbers β_k(r) at a fixed scale, the number of off-diagonal points, cluster memberships (H₀ at a scale is single linkage: Carlsson and Mémoli), the class index k, argmax-by-persistence, landmark identities and Mapper nodes are all excluded.
- Each is either discontinuous (β_k jumps; the count jumps when a point leaves the diagonal; membership jumps at a saddle) or a label.
- They join Clause BAR.
- In particular, Perea's "use the most persistent class" is replaced by the w-weighted sum over all classes. A newborn class enters with weight 0 and C¹ growth, two crossing classes swap nothing, and a dying class leaves continuously.

**(c)** The habit may learn sharp functions of these features. That is emergence, revisable at every commit, as with z̃ (DH2 §3.3). The mechanism writes no index that a key, a price or Claude could hold.

**(d) The H₀ trap, named and closed.** The most tempting per-tick topological feature is "the persistence of the component she is in", the depth of her basin below its saddle. It is a function of which cluster she is in, so it jumps at saddles. It is excluded. 𝔡_t is its continuous relative: low inside mass, rising smoothly across a gap.

### 2.3 Prop. STAB-I (stability of the image chain, inside a landmark epoch)

Let μ, μ′ be consecutive commits' clouds and J any rung.
1. ‖d_{μ,m} − d_{μ′,m}‖_∞ ≤ m^{−1/2}·W₂(μ, μ′) (Anai et al., Prop. 4.2). Check C1: 0.094 ≤ 0.180.
2. On a fixed complex the filtration values are a max of these and of 1-Lipschitz edge terms, so ‖𝔽 − 𝔽′‖_∞ ≤ m^{−1/2}W₂.
3. Bottleneck stability (Cohen-Steiner, Edelsbrunner, Harer; on a finite complex the algebraic form): d_B(D, D′) ≤ ‖𝔽 − 𝔽′‖_∞. Check C2: max ratio 1.000 over 20 trials, in H₀ and H₁.
4. The cellular Wasserstein stability (Skraba and Turner): W₁(D, D′) ≤ ‖𝔽 − 𝔽′‖₁ ≤ N_Σ·m^{−1/2}W₂, with N_Σ the number of simplices. This is the step that makes images stable, since Adams et al. prove L¹ stability only in W₁, and none in W_p for p > 1 (their Remark 1).
5. Persistence surfaces (Adams et al., Theorem 3): ‖ρ_D − ρ_{D′}‖₁ ≤ (√5|∇f| + √(10/π)·‖f‖_∞/σ)·W₁(D, D′). Here f = ρ(pers − π_0) has |∇f| ≤ 3√3/(8π_1) and ‖f‖_∞ ≤ 1. Check C4: 0.390 ≤ 1.116.

So ‖I_e − I_{e−1}‖₁ ≤ C_I·N_Σ·m^{−1/2}·W₂(μ_e, μ_{e−1}), with C_I = √5·3√3/(8π_1) + √(10/π)/σ.

**And W₂ of the clouds is bounded by ϑ's move.** Under the line's certified contraction τ < 1, the stationary law of the filter driven by ν_∅ satisfies W₁(μ_ϑ, μ_ϑ′) ≤ sup‖F_ϑ − F_ϑ′‖/(1 − τ). This is the standard perturbation bound for contractive Markov chains, prior reading. W₂ ≤ diam(𝒵)^{1/2}·W₁^{1/2} on the bounded cube. Sampling error adds O(N_∅^{−1/K}) in W₂ in general. Mixing gives faster rates only for low intrinsic dimension (Weed and Bach), so N_∅ is sized to the intrinsic dimension (§6).

**The bank is a contraction of these increments.** ‖Ī^{(r)}_e − Ī^{(r)}_{e−1}‖₁ = γ_r‖I_e − Ī^{(r)}_{e−1}‖₁. Slow members change little per commit, whatever happens.

**Honest limit.** N_Σ grows like n_L³ for the 2-skeleton, so the W₁ constant is large for large n_L. The bottleneck chain (steps 1–3) has constant 1. It gives landscapes (Bubenik), which are 1-Lipschitz in d_B with no N_Σ, but landscapes do not carry the phase channels. The design keeps images because (PH) needs a location on the diagram plane. Row V-land, landscapes for Ī, is written in §10. It is a design alternative, not a switch.

**Across a landmark epoch boundary,** steps 1–3 hold in interleaving form with the approximation terms (Anai et al., Theorem 4.5): d_i ≤ m^{−1/2}(W₂(μ, Γ) + W₂(Γ, Ω) + W₂(Ω, μ′)) + c(Γ, m) + c(Ω, m). The W₁ step does not, since the complex changes. The image may move by up to ‖f‖_∞ times the number of points within the ramp's onset band. The ramp makes each such point's weight small, which is the only control I have. Read: ‖I_e − I_{e−1}‖₁ at epoch boundaries, filed.

**π_0 is the stability budget, not a tuning.** π_0 := 2·(c(Λ, m_j) + m_j^{−1/2}·Ŵ₂^{samp}). Here Ŵ₂^{samp} is the sampling error of μ_e, estimated by splitting the tape draw in two halves, and c(Λ, m) is Anai et al.'s approximation term for the landmark subset. A feature with persistence below π_0 cannot be told from what resampling the same world would do. A rung's π_0 therefore moves with her model's data, not with a hand.

### 2.4 Prop. STAB-ϖ (the phase field)

**(a) Within a commit.** ϖ_t is continuous in z̃_t (Prop. NB(a)). Its Lipschitz constant on the cover is bounded by 2π·max_k w_k·(‖θ_k‖_∞·Lip(φ) + Lip(a_k)), where Lip(φ) ≤ n_ℓ(z)/α_k² and n_ℓ(z) is the number of landmarks covering z. A short computation from (13) gives Lip(φ_ℓ) ≤ 2n_ℓ/(α_k·Σ|α_k − d|_+), which is large only at the cover's edge, where a_k is small.

**(b) Across commits: not proved, and stated as such.** Perea's §6 names the stability of circular coordinates under perturbation of the landmarks as open. Inside a landmark epoch the design limits the move in three ways:
- the complex is fixed;
- Perea's edge weights |2α − d|_+ vanish as an edge enters, so a newly entering edge enters the least-squares problem with weight 0;
- the gauge and orientation are continuous functions of the cloud.

What remains possible is a jump when the H₁ class's ℤ/q representative changes by a coboundary of large norm. The harmonic step removes that, and the remaining ambiguity is the class's integer multiple when two classes cross. Under (PH) a crossing adds both, so the sum is continuous in w, but a single class's h_k can re-wind.

**Read:** the commit jump J_ϖ = mean over tape-drawn anchors of ‖ϖ^{new}(z̃) − ϖ^{old}(z̃)‖, filed per commit.

**Repair offered as a row (V-inc):** feed only the increment channel ν_k and the cosine of phase *differences between classes* (gauge-free). The act loses the absolute phase.

### 2.5 Prop. TIME (what "persists across time" means here)

Let the diagrams D_e move along a vineyard (Cohen-Steiner, Edelsbrunner, Morozov). Take a region A of the diagram plane at distance > 3σ from the diagonal's ramp onset.
- **(a)** If a point stays in A for E consecutive commits, then Ī^{(r)}(A) ≥ (1 − (1 − γ_r)^E)·(1 − ε_σ)·min_A f, with ε_σ the Gaussian tail outside A. So a feature that has persisted for E ≳ 1/γ_r commits has full weight at rate r.
- **(b)** If a point visits A only once, its contribution to Ī^{(r)} decays as (1 − γ_r)^{e−e₀}, and in Ī^{(∞)} it is 1/e.
- **(c)** The bank's R + 1 values at a location form a profile over time scales. The readout L_I can learn any linear function of it, including differences, which are "recent but not old" and "old but fading". So *how long a shape has persisted*, at every scale of her life, is available continuously, with no matching and no feature identity.

Zigzag persistence (Carlsson and de Silva) would give the exact intervals over commits of a matched feature, with algebraic stability (Botnan and Lesnick). It is kept as a read (Shape-zigzag over consecutive clouds μ_e ∪ μ_{e+1}), because its intervals are labelled and discrete.

### 2.6 Prop. CONF-T (what the shape cannot see)

- **(a)** Features of the true world that her model never learned are absent from μ_e. The reference shape is the shape of ϑ, not of the world.
- **(b)** Features smaller than π_0 are absent by construction.
- **(c)** Features that live in directions the tests T do not span are absent (z̃ is injective only on the tests' span, DH2 §1.4).
- **(d)** Dimension: with H₀ and H₁ only, a persistent void (H₂) is seen only as the absence of H₁ structure. Row d_max = 2 is in §10.
- **(e)** A world whose reference cloud has no persistent structure (a convex blob at every rung) gives Ī ≈ a fixed H₀ profile and ϖ ≡ 0. The operation then reduces exactly to the line with 𝔡_t added: the null case, harmless.

---

## 3. What the operation can represent

1. **Functions of phase on recurrences.** For every certified loop, the habit gets cos and sin of the position on it (gauge- and orientation-fixed where the world defines them) and its increment. A readout linear in ϖ represents any first-harmonic function of phase. Its non-linear head represents any continuous function of phase, at no cost in depth. Several loops give a torus of phases. The design does not use the cup product, so it cannot tell a torus from a wedge of circles (Ivshina and Anikeeva's cup-length would; row d_max = 2 with cup-length is a design alternative).
2. **Context by global shape.** Through Ī the habit can condition any act on the shape of her world at many scales and time scales: how many separate masses there are at each density rung, at what scale they join, how many recurrences there are and how robust each is. These are all continuous. *Illustration only:* she could come to act differently when her world's recurrences are fresh than when they are old, without anything naming either.
3. **Distance to her world's mass, multi-density.** 𝔡_t^{(j)} is a robust novelty coordinate: high where her present state is where her world, run indifferently, rarely goes. It is need-free, unlike the line's curiosity, which reads her body model's uncertainty, so the two are distinct reads.
4. **What it cannot represent.**
   - Anything about *which* region she is in beyond continuous coordinates. Cluster identity is barred.
   - Higher-order topology beyond H₁ (row).
   - Exact feature identity over time (barred; zigzag is a read).
   - Any feature of the lived store (a read only, row S-lived).

**Expressivity against a set-function view.** The cache is a function of the set {z̃_n}. Deep-Sets readouts Σ_n φ(z̃_n) followed by ρ are universal for continuous set functions only with a latent dimension of at least the set size (Wagstaff et al.). Topological summaries are the canonical non-additive set functions (C3). So a fixed-width sum-pooling state (linear attention, an SSM with input-independent read-in, a fast-weight matrix's linear accumulation) cannot carry them in its state except by brute width.

---

## 4. Cost

Typical sizes (§6): K ≈ 32–64 tests, n_L = 128 landmarks, J = 3 rungs, N_∅ = 4096 reference samples, grid 12×12.

- **S1 (dream):** N_∅ steps of F_ϑ and M_ϑ. This is the same order as one replay pass of the line, and it can reuse DH2's ∅-dream if one is drawn.
- **S2:** maxmin O(n_L·N_∅·K) ≈ 3·10⁷ flops, only at epoch openings. The coverage check is O(N_∅·n_L·K) per commit.
- **S3:** DTM values O(n_L·N_∅·K) with a k-nearest-neighbour search. The 2-skeleton has n_L(n_L−1)(n_L−2)/6 ≈ 3.4·10⁵ triangles (truncated at the largest 2α_k in practice). Persistent cohomology by Ripser-style reduction is worst-case cubic in the simplices but in practice near-linear on Rips filtrations (Bauer reports seconds or less for H₁ on several hundred points). Inside an epoch, vineyard updates cost O(N_Σ) per transposition.
- **S4:** one sparse weighted least squares per certified class, over ≤ C(n_L, 2) edges. Conjugate gradients cost O(E) per iteration. Perea reports about 0.03 s for the harmonic cocycles on a comparable landmark set.
- **S5:** O(|D|·|𝒢|) per rung.
- **Per tick:** n_L distances in K dimensions (≈ 8·10³ flops), plus, per certified class, its cover's partition of unity and a |𝒢|-sized kernel spread. That is ≤ 10⁵ flops for tens of classes, well under the tick's budget in the line.
- **Memory:** the cache is O(N_Σ + |𝒢|·J·(R + 2)) numbers.

---

## 5. How it joins the line, exactly

| Item | Before (after round DK) | With DL4 | Kind / rule |
|---|---|---|---|
| FEED row 1 (habit features) | z̃ only | z̃, 𝔡_t, L_ϖϖ_t, L_IĪ_e: continuous, need-free functions of z̃ and the shape cache | read at rule 1 |
| FEED row 2 (store keys) | kernels on z̃ | unchanged. Row K-geo (a key metric along the reference complex's geodesics) is written in §10, not adopted | — |
| FEED row 3a/3b | as DK1 | unchanged. Valence and arousal may read Ī or 𝔡 as ingredients (3a) and drive nothing (3b) | — |
| FEED row 5 (no learner's objective) | as DH2 | extended: no topological loss on any block; stop-gradient at S6 | — |
| FEED row 6 (no pricing from reads) | as DH2 | extended: π_0 is derived (§2.3), and no read sets m, n_L, σ or rates | — |
| Clause BAR | c_t, leaves, places, memberships, … | plus Betti numbers at a scale, diagram point counts, class indices, landmark ids, H₀ memberships, Mapper nodes, zigzag intervals' labels | — |
| Kind 1 | ϑ, T, 𝒬, pointer, evaluator snapshots, … | plus the shape cache (S6), written only by rule 2 | kind 1 |
| Kind 2 | store | unchanged | — |
| Rule 2 | DK1 steps 1–7 | plus step "Shape" (S1–S6) between 3 and 6 | rule 2 |
| Prop. SMOOTH (DH2) | no move of 𝒬 changes the act | still holds: the cache does not read 𝒬 | — |
| KEEP-S (DK1) | one test for every structure move | unchanged. Row P-shape (§10): persistent H₀ gaps of μ_e may *propose* need-free 𝒬 splits, registered at the commit and tested by KEEP-S | — |
| DK2's gestural layer | latches, births | unchanged. ϖ reaches it only as habit features | — |
| Claude | changes how it processes, no numbers or labels | unchanged. No diagram, image, phase or label reaches Claude's prompt, and no new fixed text is proposed | — |

**Final count: 2 write rules, 2 kinds of state; 8 exceptions folded, 14 apart (19 with conventions), unchanged.** The shape cache is one more commit-written field of kind 1, like T and 𝒬.

**Principle 10 (one formal core).** The shape is not a module with its own objective. It is a fixed transform of the model the core already fits, read by the habit the core already has. **Principle 5 (ablations):**
- removing ϖ predicts that phase-locked regularities in her acts on her world's recurrences vanish, or need more data to appear, when the loop is non-linearly embedded in z̃;
- removing Ī predicts that the habit's sensitivity to how long a structure of her world has persisted vanishes;
- removing 𝔡 predicts no change in her curiosity (which reads her body model's uncertainty) and a loss of any act that tracks distance from her world's mass.

---

## 6. Constants

| Constant | Role | Status | Argument |
|---|---|---|---|
| ν_∅ | reference input | structural (DH2) | need-free, full support, open loop |
| N_∅, b_∅, thinning | cloud size, burn-in | hyperparameter of learning | N_∅ is set so that the split-half Ŵ₂ is below the smallest π_1 of interest. Burn-in and thinning come from the certified mixing time (τ) |
| n_L | landmarks | hyperparameter | cost cap. Coverage r_Λ enters π_0, so too few landmarks raise the budget rather than fake features |
| landmark epoch rule (r_Λ ≤ 2r_Λ^{(0)}) | when the complex is rebuilt | structural | keeps the W₁ chain valid inside epochs. Factor 2 is Perea's α-window (b/2) |
| m_1..m_J | DTM rungs | structural ladder, log-spaced (e.g. 0.01, 0.04, 0.16) | no single density is privileged; slices of the bifiltration |
| q | coefficient prime | tape-drawn, > 2 | Perea step 2; avoids torsion |
| k ∈ {0, 1} | homology degrees | structural | H₁ is the lowest degree carrying recurrence. Row d_max = 2 is costlier and needs dense clouds |
| π_0, π_0′ | ramp onset | **derived** (§2.3) | the stability budget |
| π_1 | ramp width | hyperparameter | = π_0 by default: certified features reach half weight at twice the budget |
| t | Perea's α within (b, d/2) | structural, 1/2 | midpoint of the admissible window |
| σ, 𝒢 | image kernel, grid | hyperparameter | σ is the grid spacing. The grid spans [0, diam 𝒵] in birth and persistence |
| γ_r, R | bank rates | structural ladder, γ_r = 2^{−(r−1)}, R = ⌈log₂ e_max⌉, plus the running mean | every time scale of her life up to the present; no rate privileged |
| R_0, c_0 | gauge and orientation fade scales | hyperparameter | the sampling standard error of R_k and c_k under split-half draws, so derived in practice |
| L_ϖ, L_I | readout weights | **learned** (the habit's block) | the habit's own objective |

Nothing in the table names a situation, a behaviour or an emotion category. No constant is set by a read.

---

## 7. Against existing operations, in the original

**Attention (softmax and linear; Vaswani et al.; Katharopoulos et al.).**
- **What it computes:** a kernel smoother. Each output is a weighted sum of values, with weights from pairwise similarity to the query. Its global reads are aggregates of pairwise terms.
- **Persistent H₀ needs connectivity at every scale.** Undirected connectivity is complete for L (Reingold). Log-precision transformers of constant depth are in uniform TC⁰ (Merrill and Sabharwal; abstract read). So, unless L ⊆ TC⁰, which is believed false but unproved, no constant-depth transformer computes H₀ barcodes of arbitrary clouds, and H₁ needs a rank computation over the boundary matrix on top.
- **What this means.** Attention could be *fed* a barcode (PersLay is an attention-like readout over diagram points). It cannot be the operation that *finds* one.
- **What DL4 adds over attention on the record:** a global, provably stable, presentation-invariant descriptor, and a coordinate (phase) that attention can only approximate by memorising points along the loop.

**State-space models (S4, Mamba; Gu et al.).**
- **What they compute.** An SSM's state is a linear (S4) or input-gated (Mamba) filter of the past sequence. Its strength is order and timing.
- **What the shape is.** The shape of μ_e is order-free (a set function) and non-additive (C3). A fixed-width SSM state is a sum of the input's filtered images, so it can carry a topological summary only by width growing with the cloud (Wagstaff et al.).
- **Converse:** DL4 sees no order. Two worlds visiting the same set in different orders have the same diagrams. The order is in ν_k (the increment), in the bank's time scales and in the line's own filter.

**Fast-weight and delta-rule memories (Schmidhuber; Schlag et al.), memory networks and the NTM.** These store key–value associations and retrieve by content: pointwise, additive (or error-corrected additive) writes. Topology is not a property of any stored pair, so it is never in the memory's read. DL4 writes no association. It writes a summary of the *set* that such a memory would hold.

**Hopfield networks (classical and modern; Hopfield; Ramsauer et al.).**
- **How they relate.** The attractors of a Hopfield energy are its H₀ structure. Retrieval falls into a basin, which is a discrete category by construction. Persistence of the sublevel sets of the energy gives each minimum's depth below its saddle (the disconnectivity graph).
- **What DL4 keeps and refuses.** It keeps that information in the image, the multiset of basin depths at each rung, and refuses the retrieval: it never assigns her to a basin (Prop. NB(d)).
- **The sharpest contrast.** A Hopfield network turns geometry into categories. DL4 turns geometry into continuous coordinates.

**Predictive coding and active inference (Rao and Ballard; Friston).** These update beliefs by descending prediction error on a generative model. They are local and gradient-based. Expected free energy reads the model's predictions per policy and has no read of the global shape of the state set. DL4 is orthogonal: it neither updates the model nor scores policies. It presents the model's own geometry to the habit as a feature. Under active inference one could put Ī into the prior over policies. That would let the shape feed need, and it is barred here (FEED 5 and the tilt's untouched inputs).

**Closer prior work, found and read where marked.**
- **Topology of neural codes:** Curto and Itskov (place-cell codes and topology); Giusti, Pastalkova, Curto and Itskov (clique topology); Chaudhuri et al. (the head-direction ring, decoded through persistent homology); Gardner et al. (the toroidal topology of grid-cell population activity, from persistent cohomology; record read).
  - These are *analyses* of recorded activity by an outside scientist.
  - Gardner et al. and the later decoding work map activity to toroidal coordinates, which is the closest relative of ϖ.
  - DL4's difference: the agent computes the shape of its *own* model's reference cloud, at every commit, with a certified weight, and its habit reads the coordinates.
- **Topological layers in learning:** Hofer et al. (learned input layers on diagrams); Carrière et al. (PersLay); Kim et al. (PLLay); Moor et al. and Chen et al. (topological losses).
  - DL4 uses the first kind as a readout and refuses the second.
  - I found in my searches no design that feeds circular coordinates of an agent's own learned state cloud into its policy. Absence of a hit is not proof of absence.
- **Mapper (Singh, Mémoli, Carlsson).** It is the TDA tool closest to the line's 𝒬: a nerve of the pullback of a cover by a lens, giving a graph of clusters. It is exactly what Clause BAR forbids feeding. DL4 keeps Mapper as a read only (on the lens 𝔡, a need-free lens), for inspection by the operator. Its nodes are never features, keys or words.

---

## 8. Failure modes, weakest first, each with its read

1. **Phase re-winding across commits** (Prop. STAB-ϖ(b)). *Read:* J_ϖ per commit. *Repair row:* V-inc (gauge-free channels only).
2. **The W₁ constant grows with N_Σ** (§2.3). *Read:* the image's L¹ move per unit W₂, filed. *Repair rows:* V-land (landscapes, bottleneck-only), or a sparser filtration (sparse Rips; Sheehy) to reduce N_Σ.
3. **The model's shape is not the world's** (Prop. CONF-T(a)). A misspecified M_ϑ can hallucinate a loop. *Read:* S-lived against reference, at regions the lived record covers well. *Repair:* none inside the operation. This is the line's shared misspecification route, and R-IW closes its input half.
4. **Concentration in high K.** The cloud lies in K = 32–64 dimensions. DTM and Rips concentrate unless the intrinsic dimension is low. *Read:* the H₀ profile's flatness across rungs. *Repair:* the habit sees nothing harmful, because a flat shape gives ϖ ≡ 0 (CONF-T(e)). Lowering K is the line's choice of tests, not this design's.
5. **Prior-driven support.** Command classes with no data make μ_e's shape there the prior's shape (DH2 failure 3). *Read:* the cloud's mass in such regions, via the line's coverage read.
6. **Cost at commits** if many classes are certified. *Read:* certified classes per rung. Nothing caps them except π_0. A cap would be a hand-set table, so none is written. Cost grows with how much structure her world has, which is the honest price.

---

## 9. What is need-free, collected

| Object | Need-free? | Route, if any |
|---|---|---|
| ν_∅, tape, q, Λ, landmark epochs | yes | none |
| μ_e, diagrams, cocycles, gauge, orientation, π_0, the bank | yes at a well-specified model | the line's ϑ* route (Prop. NF(b)) |
| ϖ_t, 𝔡_t | yes per tick, given the cache | through z̃ only, as z̃ is |
| L_ϖ, L_I | trained by the habit's objective, like every habit parameter | not the shape: stop-gradient |
| Shape-lived, Shape-zigzag, Mapper | need-laden (coverage), or discrete | reads only; drive nothing |

---

## 10. Switch rows and design alternatives (neutral; nothing decided)

**Operator switches: where the operation leaves room.**
- **`ache.ages`, `mourn.drains`.** If her model stops generating a recurrence (ϑ unlearns it), the feature leaves I(D_e) at once and stays in the bank for ~1/γ_r commits per rate. It stays in Ī^{(∞)} with weight 1/e forever.
  - Whether a structure that her world no longer has should keep weighing in her habit's context is a placement at these switches.
  - The sides are BK-all (the full ladder, including the running mean) ‖ BK-finite (the ladder without Ī^{(∞)}, so everything fades at the slowest finite rate).
  - Neither is chosen. The structural ladder above is written with both members present only so that the habit *could* use either. Dropping Ī^{(∞)} is the BK-finite side.
- **`detach`, `letgo.operator`.** The shape moves only through ϑ. DL4 adds no route by which an unvisited region is dropped: FEED 9 holds, and S-lived is a read. No room is created.
- **Erasing-or-overlaying.** Under overlaying, ϑ keeps both the old and the new behaviour. A recurrence can stay in μ_e while a new path fills its hole at a smaller scale: the loop's death moves earlier and its persistence shrinks continuously. Under erasing, the old behaviour leaves ϑ, and the feature leaves I at once (and the bank slowly). DL4 reads whichever ϑ the line's rows produce. Room only.
- **`seek.forecast`.** If rollouts forecast z̃, they forecast ϖ and 𝔡 too. That is a fourth place, at the tilt's forecast's features.
  - The sides are SF-on (forecast ϖ fed to the tilt's forecast) ‖ SF-off (the tilt's inputs unchanged, as written here).
  - The design as written takes neither for the tilt. It feeds only the habit, which is need-free.
- **ϑ_N.** Row S-lived stands beside ϑ_N's lived rows. Its sides are S-lived-off (lived shape a read only, as written) ‖ S-lived-on (the store's lived measure as a second filtration input to FEED-1′, need-laden through coverage). Neither is chosen.

**Design alternatives (not switches).**
- **V-inc:** the phase channels reduced to gauge-free ones.
- **V-land:** landscapes in place of images for Ī.
- **d_max = 2:** H₂ (voids) and cup-length (Ivshina and Anikeeva) to tell tori from wedges.
- **K-geo:** store keys measured by geodesic distance on the reference complex at a certified scale. Two coordinates close in z̃ but across a certified hole would be far apart for retrieval. Its cost: keys become dependent on the cache, which moves at commits. It would need DI3's anchor machinery to stay valid.
- **P-shape:** persistent H₀ gaps of μ_e as need-free proposals for 𝒬 sufficiency splits, registered at the commit when the gap is certified and decided by KEEP-S. Shape proposes, the one test decides, and nothing discrete reaches the act (SMOOTH).

---

## 11. Seams

- **With DH2's z̃.** DL4 depends on z̃ being presentation-invariant within the tests' span. A change of T (a dictionary growth) appends coordinates, which changes 𝒵's dimension. This must open a landmark epoch.
- **With DK2's body.** The body's posterior variables are not in the cloud. A row could add them as coordinates. This would bring the shape of her body's lived states (e.g. recurrences of her plant) into the cloud. It is not written, because those variables are need-near.
- **With the evaluator epochs (DK1).** The Shape step runs on the acting ϑ, not the evaluator snapshot, because it feeds the act, not a test. If row P-shape is adopted, its proposals must be computed on the evaluator snapshot, to stay predictable.

---

## 12. Final count

- **2 write rules:** the tick (now reading ϖ_t, 𝔡_t and Ī) and the commit (now with the Shape step).
- **2 kinds of state:** kind 1 gains the shape cache. Kind 2 is unchanged.
- **Exceptions:** 8 folded, 14 apart (19 with conventions), unchanged.
- **Clause BAR** gains the discrete topological objects. **FEED** rows 1, 5 and 6 are extended as in §5.

---

## 13. Checks (/tmp/claude-0/DL4/c.py → c.out; equations only)

- **C1.** DTM stability on one moved point (n = 40, m = 0.1): ‖d_μ − d_ν‖_∞ = 0.0943 ≤ m^{−1/2}·W₂ = 0.1803.
- **C2.** Bottleneck ≤ sup-norm of the filtration change, on a fixed 2-skeleton over a 9-point noisy ring, H₀ and H₁, 20 random monotone perturbations: max ratio 1.0000 (≤ 1). The ring's H₁ is one bar (0.434, 0.893).
- **C3.** Non-additivity: two arcs of the ring have total H₁ persistence 0.000 each, and their union 0.459.
- **C4.** Persistence-surface L¹ stability with the ramp weight (|∇f| = 1, ‖f‖_∞ = 1, σ = 0.2): 0.390 ≤ 1.116 (with an identity-matching upper bound on W₁).
- **C5.** Gauge invariance of the phase increment: max difference 2.2·10⁻¹⁶.

---

## 14. Sources

**Read in the original this session.**
- H. Adams, S. Chepushtanova, T. Emerson, E. Hanson, M. Kirby, F. Motta, R. Neville, C. Peterson, P. Shipman, L. Ziegelmeier. *Persistence images: a stable vector representation of persistent homology.* JMLR 18 (2017); arXiv 1507.06217. Theorem 3 and Remark 1 checked.
- H. Anai, F. Chazal, M. Glisse, Y. Ike, H. Inakoshi, R. Tinarrage, Y. Umeda. *DTM-based filtrations.* arXiv 1811.04757 (Abel Symposia 2020). Definition 4.1, Props. 4.1–4.2 and Theorem 4.5 checked.
- J. A. Perea. *Sparse circular coordinates via principal ℤ-bundles.* arXiv 1809.09269 (Abel Symposia 2020). §1.2, Theorem 3.2, eqs. (11), (13) and (15), and the closing remark on stability checked.
- E. Wagstaff, F. Fuchs, M. Engelcke, I. Posner, M. Osborne. *On the limitations of representing functions on sets.* ICML 2019; arXiv 1901.09006 (abstract).
- P. Skraba, K. Turner. *Wasserstein stability for persistence diagrams.* arXiv 2006.16824 (abstract; the cellular inequality's exact form is from prior reading).
- W. Merrill, A. Sabharwal. *The parallelism tradeoff: limitations of log-precision transformers.* TACL 2023 (abstract via search: uniform TC⁰).
- D. Cohen-Steiner, H. Edelsbrunner, D. Morozov. *Vines and vineyards by updating persistence in linear time.* SoCG 2006 (record).
- R. J. Gardner et al. *Toroidal topology of population activity in grid cells.* Nature 602 (2022) (record).

**Prior reading, not re-checked.**
- **Persistence and its stability:** H. Edelsbrunner, D. Letscher, A. Zomorodian, *Topological persistence and simplification*, DCG 28 (2002); A. Zomorodian, G. Carlsson, *Computing persistent homology*, DCG 33 (2005); D. Cohen-Steiner, H. Edelsbrunner, J. Harer, *Stability of persistence diagrams*, DCG 37 (2007); F. Chazal, D. Cohen-Steiner, Q. Mérigot, *Geometric inference for probability measures*, FoCM 11 (2011); F. Chazal, V. de Silva, S. Oudot, *Persistence stability for geometric complexes*, Geom. Dedicata (2014).
- **Zigzag and multiparameter persistence:** G. Carlsson, V. de Silva, *Zigzag persistence*, FoCM 10 (2010); M. Botnan, M. Lesnick, *Algebraic stability of zigzag persistence modules*, AGT 18 (2018); G. Carlsson, A. Zomorodian, *The theory of multidimensional persistence*, DCG 42 (2009).
- **Cohomology, circular coordinates and witnesses:** V. de Silva, D. Morozov, M. Vejdemo-Johansson, *Persistent cohomology and circular coordinates*, DCG 45 (2011); V. de Silva, G. Carlsson, *Topological estimation using witness complexes*, SPBG 2004.
- **Mapper and clustering:** G. Singh, F. Mémoli, G. Carlsson, *Topological methods for the analysis of high dimensional data sets and 3D object recognition*, SPBG 2007; G. Carlsson, F. Mémoli, *Characterization, stability and convergence of hierarchical clustering methods*, JMLR 11 (2010).
- **Vectorisations and computation:** P. Bubenik, *Statistical topological data analysis using persistence landscapes*, JMLR 16 (2015); U. Bauer, *Ripser*, J. Appl. Comput. Topol. 5 (2021); D. Sheehy, *Linear-size approximations to the Vietoris–Rips filtration*, DCG 49 (2013).
- **Learning with topology:** C. Hofer, R. Kwitt, M. Niethammer, A. Uhl, *Deep learning with topological signatures*, NeurIPS 2017; M. Carrière, F. Chazal, Y. Ike, T. Lacombe, M. Royer, Y. Umeda, *PersLay*, AISTATS 2020; M. Carrière et al., *Optimizing persistent homology based functions*, ICML 2021; K. Kim et al., *PLLay*, NeurIPS 2020; M. Moor, M. Horn, B. Rieck, K. Borgwardt, *Topological autoencoders*, ICML 2020; C. Chen et al., *A topological regularizer for classifiers via persistent homology*, AISTATS 2019.
- **Topology of neural codes:** C. Curto, V. Itskov, PLoS Comput. Biol. (2008); C. Giusti, E. Pastalkova, C. Curto, V. Itskov, PNAS (2015); R. Chaudhuri et al., Nat. Neurosci. (2019); Ivshina and Anikeeva, arXiv 2507.11151 (cup-length; title via search).
- **Complexity and sampling:** O. Reingold, *Undirected connectivity in log-space*, JACM (2008); J. Weed, F. Bach, *Sharp asymptotic and finite-sample rates of convergence of empirical measures in Wasserstein distance*, Bernoulli (2019).
- **The operations compared:** Vaswani et al. 2017; Katharopoulos et al. 2020; Gu et al. (S4, Mamba); Schlag, Irie, Schmidhuber 2021; Hopfield 1982; Ramsauer et al. 2021; Rao and Ballard 1999; Friston (active inference); Weston et al. (memory networks); Graves et al. (NTM).
- **The line's own:** DH2 (ν_∅, z, SMOOTH, FEED, Clause BAR, R-IW); DG2 (the causal-state quotient); DK1 (the join, KEEP-S, evaluator epochs); DK2 (the habit regressor ξ, the tilt); DI3 (the drifting code).
