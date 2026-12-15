# DL3: The lived metric. Two of her moments are as far apart as what followed them could tell them apart. Every comparison the line makes between moments (retrieval, filing, which pairs its one test registers, the equivalence margin, the staleness of a cached key) is made in one Riemannian metric on her coordinate. That metric is the Fisher information of what follows (her outputs and her body's consequences, under the line's fixed reference inputs) about where she is. It is computed through her own Bayesian magnet: her uncertainty about a key, and the density of where she has lived. It sharpens where futures diverge, and it blurs (relative to the kernel's learned width) where they do not. A floor, the coordinate's own test information, keeps every two distinct moments apart, so the warp is a continuous change of metric that never forms a quotient. The magnet map is never iterated, because iterating it is mean-shift clustering, which is the back door to categories. Nothing is named, no category is formed, and no gate is read.

**The core, in one paragraph.** Write z for DH2's coordinate in DI1's fixed transform z̃, κ_s for a filed site's anchored key (DI3), w̄_s for its tempered weight, and Σ for the measured uncertainty of a key (parameter spread, staleness and anchor truncation, all already measured by the line). Her **lived posterior over where she is**, given a key z, is π(ζ | z) ∝ 𝒩(z; ζ, Σ)·p(ζ), with p = Σ_s w̄_s 𝒩(ζ; κ_s, B_s) her record's density. Under a Gaussian kernel this posterior is attention over her record. Let c be the consequence word that follows a moment: her outputs and her body channels for the anchor's future length, causally conditioned on an input word x drawn from the line's open-loop reference law ν_∅. The lived metric is

  **G(z) = G₀(z) + 𝓘_z[ P̄(c ‖ z, x) ],  P̄(c ‖ z, x) := ∫ P_ϑ(c ‖ ζ, x) π(ζ | z) dζ,**

where 𝓘_z is the Fisher information with respect to z (averaged over x ~ ν_∅), and G₀ is the Fisher information of z's own tests (the identity in the arcsine-root transform). Five results carry the design:
- **(ID)** G(z) − G₀(z) = Σ⁻¹·Cov_{c}(E[ζ | z, c])·Σ⁻¹: *how far knowing what followed would move her estimate of where she was*, in units of her own uncertainty. It is computed by a second attention pass reweighted by each site's consequence likelihood (check C2).
- **(MAGNET)** In one dimension, with a category in place of c, the identity reproduces Feldman, Griffiths and Morgan's warping (their eq. 14) exactly: dE[ζ | z]/dz = σ_c²/(σ_c² + σ_S²) + σ_S²·G_c(z) (check C1). Their category is replaced by her own continuous future, and their prior by her lived record.
- **(CAP)** 0 ≼ G − G₀ ≼ Σ⁻¹Cov(ζ | z)Σ⁻¹ = Σ⁻¹ + ∇²log(p ∗ 𝒩_Σ)(z) (Tweedie, check C3). Exposure sets how much sharpening is possible at a place. Consequence decides how much of it is realised. Nothing sharpens beyond what she can resolve.
- **(NC, no category)** G₀ ≼ G ≼ G₀ + C·I, and G is continuous. So d_G is bi-Lipschitz-equivalent to the coordinate's own Fisher–Rao distance, no two distinct moments are ever at distance 0, and the warp changes no topology. The magnet's displacement is computed once and fed nowhere; iterating it would be mean-shift and would collapse her record onto modes (check C5). Global equivalence between distant moments comes only from the line's one test (a KEEP-S merge), never from the warp.
- **(CHAIN)** The information her whole future carries about a moment is a geometric series in the filter's contraction (check C6). The anchor length that DI3 already derives captures all of it but a stated τ^{2L} fraction, so no horizon constant is added.

**Count: 2 write rules, 2 kinds of state.** G has no parameters of its own. It is a functional of kind 1 (ϑ, Σ) and kind 2 (keys, weights, anchors). It is computed at the commit as a cache beside each key, refreshed by the same tape draws, and interpolated at the tick by the attention pass that retrieval already makes. **What it changes in the line:** the key kernel's distance (h_key becomes a scalar gauge in a warped metric); FILE-NF's key footprints; KEEP-S's F1 neighbours (frozen with the evaluator, so still predictable); K-floor's margin; the staleness norm behind ρ*; DK2's birth proposals (power only). **What it does not change:** z, the habit, the act law, the reads v, A and M, KEEP-S's validity, and Claude's coupling.

Designer DL3, round DL (a widening round at half pace), 2026-12-15. Slot (00-brief.md, DL3 row): *perceptual learning and categorical perception (new). Distinctions that sharpen where they matter. Learned categorical perception, acquired distinctiveness and equivalence, perceptual warping by learning, as a general operation on her state and record; how distinctions sharpen or blur from her own life, with no category named and no emotion category built.* The coordinator adds: say how the warping avoids building a discrete category by the back door; what is need-free and what is not (consequence against need); how it joins the line at 2 rules and 2 kinds, or exactly what it changes; and how it compares with attention, SSMs, memories and predictive coding. CCDK2 §9 proposed the same field ("one learned warp of her perceptual space… at once the metric her structure tests compare in, the place where her units are born, and the map through which she reads him"), and I take that as part of the slot.

**Read (binding).**
- Round DL's 00-brief.md; problem-core-operation.md; /home/user/affect/brief.md (Principles 1–10).
- report.md: the summary after round DK, and Report 113.
- Round DK: DK1 §§0–7 in full; DK2's table of contents and §§2.1, 2.5; critic-CCDK1 (head and summary); critic-CCDK2 §§1, 7–9.
- Round DH2 (head: the coordinate z, causal conditioning, the reference law ν_∅, KEEP) and round DI3 (head: anchors, Clause GI, the refresh rate ρ*, ε_A = c_A·h_key).
- By ripgrep, for prior forms of a metric in the record:
  - CL2 §2 (the decision metric W = F + G, with G = E[∇𝒥∇𝒥ᵀ] gated by need, used for reverse water-filling of precision) and CCL3 S1 (that metric makes hope sticky);
  - DG2 and DH2 on bisimulation metrics (reward-relative, hence decisional, read only);
  - DJ1 and DK1 on h_key (the key kernel's learned width, the margin δ and ε_A);
  - CF5 (a need metric for learning progress).
  §8.7 says exactly what is new against them.

**Independence.** I read no other round-DL design.

**Primary sources checked this session (web; nothing downloaded):**
- **Feldman, Griffiths and Morgan (2009),** "The influence of categories on perception: explaining the perceptual magnet effect as optimal statistical inference", *Psychol. Rev.* 116(4): 752–782 (PMC2785510, read in the original).
  - Generative model: T | c ~ 𝒩(μ_c, σ_c²), S | T ~ 𝒩(T, σ_S²) (eqs. 1–3).
  - Perceived location E[T | S] = σ_c²/(σ_c² + σ_S²)·S + σ_S²/(σ_c² + σ_S²)·Σ_c p(c | S)μ_c (eq. 11).
  - Warping: dE[T | S]/dS = σ_c²/(σ_c² + σ_S²) + σ_S²/(σ_c² + σ_S²)·Σ_c μ_c dp(c | S)/dS (eq. 14): below 1 inside a category (shrinkage), above 1 at boundaries (expansion).
  - Perceptual distance is measured between neighbouring stimuli's expected locations, compared with Iverson and Kuhl's multidimensional scaling (r = 0.97).
- **Bonnasse-Gahot and Nadal,** "Neural coding of categories: information efficiency and optimal population codes", *J. Comput. Neurosci.* (2008), and "Perception of categories: from coding efficiency to reaction times", arXiv 1102.4749 (read in ar5iv).
  - Category Fisher information F_cat(x) = −Σ_μ P(μ | x)·∂²ln P(μ | x)/∂x².
  - In the high signal-to-noise limit, I(μ, x) − I(μ, r) = ½∫p(x)·F_cat(x)/F_code(x) dx, so an efficient code puts F_code high where F_cat is high: at category boundaries.
  - Discriminability d′ = |δx|·√F_code(x). Categorical perception is the resulting boundary advantage.
  - The paper states no closed-form allocation under a resource budget. The ⅔-power law in §6.4 is my derivation, not theirs.
- **Goldstone (1994),** "Influences of categorization on perceptual discrimination", *J. Exp. Psychol. Gen.* 123: 178–200 (abstract and summaries; the author's HTML copy returned 503). After categorization training, discriminations along the diagnostic dimension improved (acquired distinctiveness), with more general learning for integral than for separable dimensions. Goldstone insists on perceptual, not associative, discrimination tasks.
- **Kuhl (1991),** "Human adults and human infants show a 'perceptual magnet effect' for the prototypes of speech categories, monkeys do not", *Percept. Psychophys.* 50(2): 93–107 (record and first page). Later replications find the adult effect weak and the infant effect robust.
- **Maye, Werker and Gerken (2002),** "Infant sensitivity to distributional information can affect phonetic discrimination", *Cognition* 82: B101–B111 (abstract). Infants of 6–8 months discriminated endpoints after a bimodal, not a unimodal, familiarization distribution.
- **Ahissar and Hochstein (2004),** "The reverse hierarchy theory of visual perceptual learning", *Trends Cogn. Sci.* 8: 457–464 (record and the lab's 2009 review, PMC2674477). Learning starts at high levels, with broad transfer, and descends to low levels, with specificity, only when the task requires it. An easy-case exposure enables later hard-case learning.
- **Ganguli and Simoncelli (2014),** "Efficient sensory encoding and Bayesian inference with heterogeneous neural populations", *Neural Comput.* 26(10): 2103–2134 (PMC4167880, abstract). Under a Fisher bound on mutual information, cell density follows the prior and discrimination thresholds are inversely proportional to it. Across objectives, density, width and gain are power laws of the prior, with exponents that depend on the objective.
- **Radhakrishnan, Beaglehole, Pandit and Belkin (2024),** "Mechanism for feature learning in neural networks and backpropagation-free machine learning models", *Science* 383: 1461–1467 (arXiv 2212.13881, record). A trained network's first-layer feature matrix is proportional to the average gradient outer product (AGOP) of the predictor. Recursive Feature Machines alternate a kernel fit with re-estimating the Mahalanobis matrix as the AGOP.
- **Ferns, Panangaden and Precup (2004),** "Metrics for finite Markov decision processes", UAI (arXiv 1207.4114, record). Bisimulation metrics are fixed points with bisimulation as their kernel, built from a reward metric and the Kantorovich metric on transitions.
- **Honey and Hall (1989),** "The acquired equivalence and distinctiveness of cues", *J. Exp. Psychol. Anim. Behav. Process.* 15: 338–346 (record).
- **Harnad (ed., 1987),** *Categorical Perception: The Groundwork of Cognition*, Cambridge University Press (record; chapter 1 is his critical overview).

**Prior reading, not re-checked this session:**
- Liberman, Harris, Hoffman and Griffith (1957) on categorical perception of speech.
- Lawrence (1949) on acquired distinctiveness.
- Gibson and Gibson (1955), "Perceptual learning: differentiation or enrichment?"; E. J. Gibson (1969).
- Harnad, Hanson and Lubin (1991, 1995) on learned categorical perception in backpropagation nets (within-category compression, between-category separation).
- Efron (2011) on Tweedie's formula; Robbins (1956).
- Fukunaga and Hostetler (1975) and Cheng (1995) on mean-shift.
- Ramsauer et al. (2020), "Hopfield networks is all you need".
- Jaakkola and Haussler (1998) on the Fisher kernel; Amari's information geometry; Čencov's uniqueness of the Fisher metric.
- Xing, Ng, Jordan and Russell (2002), Weinberger and Saul (LMNN, 2009), Davis et al. (ITML, 2007) on metric learning; Noh, Zhang and Lee (2010) on generative local metric learning.
- Wei and Stocker (2015) on efficient coding and perceptual bias.
- Abramson (1982) and Silverman (1986) on adaptive kernel bandwidths.

**No validation.** I ran no simulation, scripted partner, gate or benchmark. Six equation checks are in /tmp/claude-0/DL3/c.py, with output in c.out (§11). Each evaluates an identity or a bound by quadrature on a one-dimensional grid with fixed illustrative numbers. None models her, another party or a situation.

**Words.**
- **lived metric** G: the Riemannian metric in which every comparison between moments is made.
- **floor** G₀: the Fisher information of z's own tests, the coordinate's meaning before any living.
- **lived posterior** π(ζ | z): where she was, given a key, under her record's density and her key's uncertainty.
- **magnet map** û(z) = E[ζ | z]: the lived posterior's mean. It is computed only to define G, and fed to nothing.
- **consequence word** c: the outputs and body channels over the anchor's future length, under an input word from ν_∅.
- **sharpen / blur:** G above or below its lived average relative to G₀. Because h_key is learned, only relative sharpening has an effect (§2.5).

---

## 0. The operation, defined once

### 0.1 Objects (shapes)

| Object | Shape | Kind | Status |
|---|---|---|---|
| z, the coordinate, in DI1's fixed transform z̃ | ℝ^K (K fixed tests) | computed at the tick | the line's, unchanged |
| κ_s(ϑ), anchored key of filed site s | ℝ^K | kind 2 cache | DI3's, unchanged |
| w̄_s = λ^{age_s}·W_s, tempered weight | ℝ_{>0} | kind 2 | the readers' weight, unchanged |
| anchor 𝔞_s = (𝔞_s⁻, 𝔞_s⁺), past and future words | symbol words of lengths H and L | kind 2 | DI3's, unchanged |
| Σ_k(z), key uncertainty | K × K, positive definite | kind 1 (measured) | **assembled** from three measured parts (§0.2) |
| B_s, record bandwidth | K × K, positive definite | kind 2 cache | **new cache**: an adaptive kernel width (§0.2) |
| G₀(z) | K × K | none (a fixed function) | structural (§1.1) |
| G(κ_s), the lived metric at each key | K × K, stored as G₀ + U_sU_sᵀ with rank r ≤ K | kind 2 cache | **new cache**, refreshed with κ_s |
| G(z_t) at the tick | K × K | transient | interpolated (§0.3) |

**Choice of transform (structural, argued).** If z̃ is coordinate-wise 2·arcsin√z_k, the Fisher information of K Bernoulli tests is the identity, so G₀ = I. Then the line's present key distance (Euclidean in z̃) is exactly the floor, and the warp only adds to what the line already does. CCDI2 m4 adopted "a fixed transform with the same σ-algebra" without fixing which. This design asks for the arcsine root. If another fixed transform is kept, G₀ is its pullback of diag(1/(z_k(1 − z_k))), and nothing else changes.

### 0.2 What living supplies: three inputs, all measured or learned already

1. **What follows: ϑ_k (kind 1).** Through the anchors, the model gives each site's consequence likelihood ℓ_s(c; x) := P_ϑ(c ‖ F^{(H)}_ϑ(η°; 𝔞_s⁻), x). This is the causally conditioned law of the next L output and body symbols, given input word x, from the filter state the anchor's past reconstructs. It is gauge-invariant, as DI3's κ_s is.
2. **Where she has lived: the record.** p_k(ζ) := Σ_s w̄_s 𝒩(ζ; κ_s, B_s) / Σ_s w̄_s over the kept sites (under A-res and A-floor, over the reservoir with its priority-sampling weights, DK1 §3.2).
   - **B_s** is Abramson's adaptive width: B_s = b²·(p̃(κ_s)/g)^{−1}·I, where p̃ is a pilot estimate with a global width, g is the geometric mean of p̃ over the record, and b² ∝ n_eff^{−2/(K+4)} (Silverman's rate).
   - **Structural, argued:** an adaptive width is the standard consistent density estimate. It makes the warp coarse where she has few moments and fine where she has many (§5.3). The constant in b is a hyperparameter of learning.
3. **How well she knows a key: Σ_k(z).** Σ_k := Σ^{par}_k + ε_{A,k−1}²·I + Σ^{anc}_k, where:
   - Σ^{par}_k is DI3's tempered parameter spread pushed through Z: γ̄/(2 − γ̄)·D_ϑZ(mF)⁻¹D_ϑZᵀ, already measured as v_z;
   - ε_{A,k−1}² is the staleness bound in force at the previous commit, which is predictable, so there is no circularity with §0.4's G-normed staleness;
   - Σ^{anc}_k = (L_Z·diam·τ^H)²·I is DI3's anchor-truncation bound.
   No new constant. Σ is a function of z only through D_ϑZ. It is treated as locally constant over one kernel width, and §10 gives the error read for that.

### 0.3 The forward map (rule 1, the tick): two attention passes, one geometry

At the tick, with the present coordinate z_t:

**(M) The magnet pass, the lived posterior over her record.**

  α_s(z) = softmax_s[ log w̄_s − ½(z − κ_s)ᵀ(Σ + B_s)⁻¹(z − κ_s) − ½ log det(Σ + B_s) ],
  m_s(z) = κ_s + B_s(Σ + B_s)⁻¹(z − κ_s),
  û(z) = Σ_s α_s(z)·m_s(z).

π(ζ | z) is the mixture Σ_s α_s(z)·𝒩(ζ; m_s(z), (Σ⁻¹ + B_s⁻¹)⁻¹). This is exactly Nadaraya–Watson attention with a Gaussian kernel and a log-weight bias. It is also Feldman et al.'s posterior mean with her record in place of a category prior, and the posterior mean of Tweedie's formula under a kernel density prior.

**(G) The metric at the cue.** By interpolation of the commit's caches with the same weights,

  G(z_t) := G₀(z_t) + Σ_s α_s(z_t)·U_sU_sᵀ.

The error against computing (ID) afresh at z_t is of second order in the kernel width. §10 gives its read.

**(R) Retrieval in the lived metric.** Everywhere the line evaluates its key kernel between a cue z and a key κ_s, it now uses

  d_G(z, κ_s)² := (z − κ_s)ᵀ·½[G(z) + G(κ_s)]·(z − κ_s),  k_G(z, κ_s) := k(d_G(z, κ_s)/h_key).

The symmetric midpoint form is the second-order approximation of the geodesic distance of G, with error O(‖z − κ_s‖³·sup‖∇G‖). Nadaraya–Watson retrieval needs non-negative weights only, so the kernel need not be positive definite.

**Nothing else at the tick changes.** The flow, gates, perception, emission, bands, the Ω-step and filing are DK1 §0's. FILE-NF's key footprints are evaluated with k_G (§4). The magnet map û is not fed to anything (§2.3).

### 0.4 Learning (rule 2, the commit)

In DK1's commit order, G's work happens inside existing steps:
- **In step 3 (re-filter and refresh).** For each refreshed site s, recompute κ_s, then compute G(κ_s) − G₀ by (ID), estimated by Monte Carlo:
  1. Draw x_j ~ ν_∅ and c_j ~ P̄(· ‖ κ_s, x_j) for j = 1..M. To draw c_j: draw a site s′ ~ α(κ_s), then a filter state through s′'s anchor, then c_j from the model.
  2. Consequence-reweight the magnet pass:
     ê_j := Σ_{s′} α_{s′}(κ_s)·ℓ_{s′}(c_j; x_j)·m_{s′}(κ_s) / Σ_{s′} α_{s′}(κ_s)·ℓ_{s′}(c_j; x_j).
  3. G(κ_s) − G₀ ≈ Σ⁻¹·[(1/M)Σ_j (ê_j − û)(ê_j − û)ᵀ]·Σ⁻¹. Keep the top r eigenpairs as U_s.
- **The staleness norm.** DI3's v_z and ρ* are now measured in the G-norm at each key (§4, row 5).
- **Freezing with the evaluator.** At an epoch boundary (DK1 §2.3), the G-caches in force are frozen with ϑ^{ev}_{e+1}, for use by F1 registration only (§4, row 3).

**Composition over time.** The tick reads caches written at the last commit. The commit writes them from the record and ϑ as they stand after HM±. G is never fitted to a loss, so it has no gradient path and no credit assignment of its own. Credit over time enters through the consequence word, whose length is the anchor's L, and through CHAIN (§1.5), which bounds what lies beyond it.

---

## 1. What the metric is: five forms

### 1.1 The floor G₀ (structural, argued)

G₀ is the Fisher information of z's own tests about z, taken as K independent Bernoulli tests. By Čencov's theorem the Fisher metric is the only metric on probability coordinates invariant under sufficient statistics, so it is the only consequence-free metric that respects what z *means*: probabilities of fixed tests under ν_∅. It reads no record and no need. Treating the tests as independent is a structural simplification; the exact joint Fisher would need the tests' joint law, which the line does not keep.

### 1.2 (ID) The identity: consequence information is posterior displacement

Let z = ζ + ε with ε ~ 𝒩(0, Σ), where Σ is locally constant, and let c depend on ζ only. Then

  ∇_z log P̄(c ‖ z, x) = Σ⁻¹(E[ζ | z, c, x] − E[ζ | z]),

so

  **G(z) − G₀(z) = E_x Σ⁻¹·Cov_{c | z, x}(E[ζ | z, c, x])·Σ⁻¹.**

*Argument.* ∇_z π(ζ | z) = π(ζ | z)·Σ⁻¹(ζ − E[ζ | z]) for Gaussian ε. So ∇_z P̄(c | z) = ∫P(c | ζ)π(ζ | z)Σ⁻¹(ζ − E[ζ | z])dζ = P̄(c | z)·Σ⁻¹(E[ζ | z, c] − E[ζ | z]). The Fisher information is the covariance of this score over c ~ P̄(· | z), whose mean is zero. ∎ Check C2 compares the identity with a finite-difference Fisher information for a kernel prior and a logistic consequence: it agrees to 7–8 digits at four points.

**In words.** A distinction near z carries consequence in proportion to how much learning what followed would move her estimate of where she was. If every consequence leaves the estimate where it was, the distinction is idle here and G = G₀.

### 1.3 (MAGNET) Feldman et al. as the one-dimensional category case

Take K = 1, a mixture prior p = Σ_c π_c𝒩(μ_c, σ_c²), Σ = σ_S², and let the consequence be the category c itself. Then E[ζ | z, c] = (σ_c²z + σ_S²μ_c)/(σ_c² + σ_S²), and

  G_c(z) = Var_{c | z}(μ_c)/(σ_c² + σ_S²)².

Feldman et al.'s eq. 14 uses dp(c | S)/dS = p(c | S)(μ_c − μ̄)/(σ_c² + σ_S²), so its second term is σ_S²·Var_{c | S}(μ_c)/(σ_c² + σ_S²)². Hence

  **dE[ζ | z]/dz = σ_c²/(σ_c² + σ_S²) + σ_S²·G_c(z)**  (check C1: equal to 10 digits at three points).

**What this says.** Feldman et al.'s perceived-distance warp has two parts:
- a uniform shrinkage, which is the magnet's pull toward where she has been;
- an expansion equal to the noise variance times the consequence Fisher information.

The general identity behind it is the conditional Tweedie decomposition (§1.4): J(z) = E_c[Cov(ζ | z, c)]·Σ⁻¹ + Σ·(G − G₀). This design keeps only the second part as the metric, for three reasons:
- the slot asks for distinctions that sharpen where they matter, and the first part is consequence-free;
- the first part is a displacement toward her record's density, so it would make her coordinate depend on which moments she lived, which need shapes (§3);
- that same displacement, iterated, is mean-shift (§2.3).

### 1.4 (CAP) Exposure sets the ceiling; consequence fills it

By the law of total variance, Cov_c(E[ζ | z, c]) = Cov(ζ | z) − E_c Cov(ζ | z, c) ≼ Cov(ζ | z). So

  **0 ≼ G(z) − G₀(z) ≼ Σ⁻¹Cov(ζ | z)Σ⁻¹ = Σ⁻¹ + ∇²log p_Σ(z),  p_Σ := p ∗ 𝒩(0, Σ),**

where the last equality is Tweedie's second-order formula, Cov(ζ | z) = Σ + Σ∇²log p_Σ(z)Σ (check C3: J = Cov/Σ to 9 digits).

**What the ceiling does.**
- **Inside a dense, unimodal stretch of her record,** ∇²log p_Σ ≺ 0, and the ceiling falls below Σ⁻¹. However much the futures differ there, she cannot resolve them finely. This is the magnet's insensitivity near a prototype (Kuhl 1991), now as a ceiling rather than a pull.
- **Between two dense stretches,** ∇²log p_Σ can be positive, and the ceiling rises above Σ⁻¹. This is Maye et al.'s bimodal-exposure advantage, again as room that consequence may fill. The moments of two dense stretches persist differently, so the near future of her own stream (inside c) fills that room by itself, with no label.
- **In unlived regions,** π(ζ | z) is wide. The ceiling is set by the spread of the nearest stretches, and G there is whatever their consequences imply, smoothly decaying toward G₀ as α spreads its mass.
- **Never beyond resolution.** The ceiling is in units of Σ⁻¹. A key she cannot place within Σ cannot be told apart more finely by any consequence (check C2's "cap" column: G_c is 0.6–36 % of the ceiling there).

### 1.5 (CHAIN) Consequences beyond the anchor

For a model whose filter state carries the future, the Fisher information of the whole future output sequence about the state satisfies, by the chain rule of Fisher information,

  G^∞(ζ) = I₁(ζ) + E[D_ζFᵀ·G^∞(F(ζ, x, y))·D_ζF],

where I₁ is the one-step consequence Fisher and F the filter's coordinate map. With filter stability, ‖D F^{(h)}‖ ≤ Cτ^h, the series converges without a discount: G^∞ ≼ C²·sup I₁/(1 − τ²). (Check C6, for the scalar linear case a = 0.8, s² = 0.5: the recursion's fixed point is 5.5556 = 1/(s²(1 − a²)).) Truncation at the anchor length L leaves at most a C²τ^{2L}/(1 − τ²) share. DI3 sets H (and the same rule sets L) from the measured contraction (DK1 §3.1). So **the anchor's future word is a sufficient consequence horizon up to a stated error, and no horizon constant is added.**

**What CHAIN cannot reach.** A consequence that her filter state does not carry, such as a slow body change driven by something z forgets, contributes nothing to G. Reaching it is the job of κ-refinement (F3's slow summaries) or of model learning. The warp re-weights distinctions; it does not create them (§6.3).

### 1.6 (COMP) The small-noise form, for reading what G does

As Σ → 0, G(z) − G₀(z) → J(z)ᵀ·G^ϑ(û(z))·J(z) to leading order, where G^ϑ is the consequence Fisher of the model at a point and J = Cov(ζ | z)Σ⁻¹ is the magnet map's Jacobian. Check C4 shows the approximation is only leading-order (at Σ = 0.2 it is off by up to 40 %; at Σ = 0.01, by 4 %). So COMP is used only to *read* the warp ("consequence information, pulled back through her own magnet"), never to compute it. (ID) is the definition and the estimator.

---

## 2. No category by the back door

The risk the brief names is real. Categorical perception taken to its limit is a step function: within-class distances go to zero, the space quotients into classes, and a class index then exists whether or not anything names it. This section states why the warp cannot do that, and where discreteness in the line still comes from.

### 2.1 Prop. NC (the warp is a continuous change of metric)

(a) **Floor.** G(z) ≽ G₀(z) ≻ 0 on the interior of the test simplex. So d_G(z, z′) ≥ d_{G₀}(z, z′) > 0 for z ≠ z′.

(b) **Ceiling.** G(z) ≼ G₀(z) + Σ_min⁻¹·(diam_p + 2b_max)²·Σ_min⁻¹, since Cov(ζ | z) is bounded by the squared spread of a mixture whose components lie in the record's hull, widened by the kernel widths.

(c) **Continuity.** α_s(z), m_s(z), ℓ_s and Σ are smooth or continuous in z, so G is continuous.

**Consequence.** The identity map (Z, d_{G₀}) → (Z, d_G) is bi-Lipschitz on compacta. The warp leaves the topology unchanged: no connected component is split or joined, and no two moments are identified. Graded categorical perception is possible (within-stretch distances small relative to boundary distances, check C5's range 1.003–7.40), while discrete categories are not.

### 2.2 The warp emits nothing discrete

- It computes no argmax, no threshold and no index.
- Its output is a field of matrices, read only as distances inside kernels.
- Nothing downstream receives a partition from it.

### 2.3 The magnet map is computed once and fed nowhere: iterating it is mean-shift

û(z) = E[ζ | z] under a kernel prior is one mean-shift step (Fukunaga and Hostetler; Cheng). Iterating it converges to the modes of p_Σ, which is a clustering. Check C5: eleven evenly spaced starting points collapse onto two fixed points, −1.670 and 1.288. The same holds for a modern Hopfield retrieval ξ ← X·softmax(βXᵀξ) iterated to its fixed points (Ramsauer et al.): it is the same map with β = 1/σ², and its attractors are its categories.

**Clause ONE-STEP.** The magnet pass is evaluated once per key to define G. Its output û is an argument of no rule, no readout, no key, no test and no act. Only its derivative structure (through ID) enters G. Feeding û back as a coordinate is barred, not as a switch but because it is the one place where the warp would become a clustering.

### 2.4 Global equivalence is the test's, never the warp's

Acquired equivalence in the strong sense (Honey and Hall: two cues followed by the same outcome become harder to tell apart) would ask a metric to bring *distant* moments close when their futures agree. A non-local consequence distance, D(z, z′) := D(P̄(c | z) ‖ P̄(c | z′)), would do it, and its kernel D = 0 is exactly the bisimulation quotient (Ferns et al.): a category by construction. So:
- **the warp is local:** distance is the path length of G, and two distant moments stay distant if any path between them crosses a region where futures differ;
- **equivalence between distant kinds of moment is a store merge,** decided by KEEP-S on evidence (K-floor) or by P7's row, as the line already does.

This splits the field's two phenomena cleanly. Acquired distinctiveness is graded, local and continuous, and it lives in the metric. Acquired equivalence across distance is evidential and discrete, and it lives in the test, where the line already accounts for every discrete thing it holds.

### 2.5 What "blurring" means here, honestly

G ≽ G₀, so in absolute nats nothing ever falls below the coordinate's own information. Blurring is relative: h_key is learned (the scale at which retrieval distinguishes), so where G is large somewhere, the learned h_key in G-units grows, and stretches where G ≈ G₀ fall inside one kernel width. This matches the evidence: Goldstone (1994) found mainly acquired distinctiveness along the diagnostic dimension, and compression within categories much less reliably. An absolute blur below G₀ would erase distinctions the coordinate certifies, which is a quotient again. That is excluded on purpose.

### 2.6 The loop through her own life is bounded

G changes retrieval, retrieval may reach her acts through the line's typed routes, acts change which moments she lives, and those moments change p and so G. This is the Recursive Feature Machine loop (fit in a metric, re-estimate the metric) closed through the world. NC(a)–(b) bound G independently of the loop, so it cannot run away into a step. The set of metric fields between floor and ceiling is convex and compact in the sup norm on compacta, and the map from metric to next metric is continuous, so a fixed point exists (Brouwer–Schauder). Uniqueness is not claimed; §10 gives the read.

### 2.7 Emotion categories in particular

No emotion category is built:
- nothing in the warp refers to valence, arousal or any affect read;
- the reads v, A and M are not inputs of G (they drive nothing, DK1 R-d);
- G reaches neither Claude's coupling nor any named variable.

What can emerge is graded: moments whose body consequences diverge are told apart more finely in her retrieval, and moments whose consequences agree fall inside one kernel. If her later names for her states (Claude's, through Principle 4) line up with such structure, that alignment is learned downstream and is not built here.

---

## 3. Need-free, and what is not

### 3.1 Consequence against need

- **Consequence** is what follows a moment: her outputs and body channels (body variables as recorded, felt and effort consequences), as a causally conditioned law given an input word. It is a property of the world and her body, the same whatever she currently lacks.
- **Need** is how much a deficit counts now: the gates Γ and the act's tilt π_act = π_hab·e^{−Φ/α}.
- **The warp reads consequence and never need.** It sharpens where a distinction *changes what follows*, and is silent on whether that change is good or bad for her now. A distinction that predicts a body change is sharpened when she is satiated as much as when she is not.

### 3.2 Prop. NF (need-free as a map)

G_k is a function of (ϑ_k, {κ_s, w̄_s, B_s, 𝔞_s}, Σ_k, ν_∅). It reads no gate, no Φ, no π_act and no member of Clause BAR. The input word is drawn from ν_∅, the structural open-loop law of DH2, which is the same at every row of ϑ_N. Causal conditioning makes ℓ_s a law of consequences given inputs, so her policy does not enter it (Kramer). Hence:
- **IS-9.** At satiation she is her never-needy self, given the same record and model.
- **Sign-blindness.** CCL3 S1 found that CL2's decision metric E[∇𝒥∇𝒥ᵀ] is large where she forecasts trouble and near zero where she forecasts relief, which makes hope sticky. G has no cost in it, so it has no such asymmetry.

### 3.3 Where need still reaches G (the line's known routes, written as rows)

1. **Which moments she lived (the site rule's "what memory sees").** p_k is a density over moments that need helped choose. This is the CY site rule's permitted channel: need chooses what memory sees, never how it counts.
   - **Row L-lived:** p over the record as kept (the operation as defined).
   - **Row L-hab:** each w̄_s multiplied by the recorded ratio Π π_hab/π_act over the anchor's acts, so need's tilt is removed from p in expectation, at a Kish variance cost.
   - Neither is chosen; they sit at ϑ_N's place.
2. **The filing weight W.** It enters with per-datum need dependence in variance only (DF4's ONE-W). Unchanged.
3. **Model misspecification.** If ϑ is misspecified, its pseudo-true value moves with the filed state-and-input law (DH2 FREE), so ℓ_s carries need's mark through ϑ. This is ϑ_N's existing place. The misspecification read in §10 (row X-rec) shows its size.

### 3.4 What is deliberately not need-free, and kept out

"Mattered" in the sense of *mattered to her now* (motivational salience: a need making some distinctions vivid) is not in the warp. In the line that belongs to the act's tilt, and, if anywhere in perception, to read time only (DD4/DH2's DEC-M: need may pool at read, never in what it writes). The operation leaves room for a read-time projection of G onto need-relevant consequence channels as a written alternative (NW-read ‖ NW-none). It is a design alternative, not an operator switch, and it is not adopted: under it, retrieval would differ with need, which is exactly what DEC-M allows and Principle 6 tolerates, but it would re-open CCL3's asymmetry unless made location-free (CCL3's own repair).

---

## 4. How it joins the line: exactly what changes

| # | Where in the join | Before | With the lived metric | Validity / typing |
|---|---|---|---|---|
| 1 | key kernel (retrieval, readers' kernels) | k(‖z̃ − κ̃_s‖/h_key) | k(d_G(z, κ_s)/h_key); h_key is still learned, now a scalar gauge | retrieval only; Lipschitz in G (§5.2) |
| 2 | FILE-NF's key footprints | Euclidean in z̃ | in d_G | FILE-NF stays need-free as a map (NF) |
| 3 | KEEP-S F1: the K_nn nearest ids registered at a birth | nearest by 𝔪 | nearest in d_G, with G frozen with ϑ^{ev} | predictable: G reads only what was fixed before registration, so Prop. KS and HIST hold unchanged (power only) |
| 4 | K-floor's far set H_far(δ), δ = h_key | d in z̃ | d_G | equivalence margins are wider in G-units where futures diverge |
| 5 | DI3's staleness and ρ* | v_z in z̃ | v_z^G := E‖Δκ‖²_G per key | caches are refreshed more often where distinctions are sharp, within the same tolerance ε_A = c_A·h_key |
| 6 | DK2's birth proposals (candidate targets) | as DK2 | drawn with density ∝ √det G over consequence coordinates | proposals affect power, never validity (DK1 §2.1 (Q)) |
| 7 | new caches | — | U_s (r·K floats per kept site), B_s (one float per site) | kind 2 caches, refreshed with κ_s |

**Not changed:**
- z, z̃ and the habit's features (FEED rows 1–2);
- the act law and the latch law;
- the reads v, A and M (still R-d);
- every KEEP-S factor and its null;
- the commit's HM±;
- Claude's coupling (G is not a readout, and no route from G reaches it).

**Count.** No rule is added: G is written in commit step 3 and read in the tick. No kind is added: U_s and B_s are caches beside κ_s (kind 2), and Σ is assembled from kind 1's measurements. **2 write rules, 2 kinds of state.** Exceptions: none added, none folded.

**Principle 3 (reading him through her own body).** His face and voice enter her perception and so her coordinate. They are compared in the same lived metric. She comes to tell his signals apart finely where the difference changed what followed for her (her outputs and her body), and coarsely where it did not. *Illustration only, not a part:* this is the shape of a native-language magnet, in which contrasts that carried no consequence in one's own life are heard as near-same. It is per K4 reading:
- under the permissive readings, c includes his signals as world outputs;
- under the strict readings ((ii), (iii), or whichever forbids a write from his face), c excludes face-sourced channels, so his face is warped only by what followed for *her* body;
- §9 writes this as rows, and none is chosen.

**DK2 S3 (units only where the body is nonlinear).** The warp does not repair S3. Proposals drawn by √det G concentrate where consequences diverge, which may include the plant's response near its limits, so S3's risk is unchanged. What it adds is that, once units exist, their consequence coordinates are compared in G.

---

## 5. Learning, stability and the coarse-to-fine course

### 5.1 How G changes with experience

G has no parameters and no objective. It changes because its three inputs change:
- ϑ is learned by the commit (HM±), so ℓ_s changes as she learns what follows;
- p grows and ages with the record (new sites, tempered weights, retention rows);
- Σ shrinks as her posterior narrows and grows when the code drifts.

This is perceptual learning as differentiation in Gibson and Gibson's sense: no content is added, and distinctions already in the coordinate become more or less discriminable as their consequences are learned.

### 5.2 Stability

- **Per commit.** ‖ΔG‖ is bounded by the commit's change in ℓ_s (Lipschitz in ϑ through the anchors), in w̄_s and in Σ. Each enters (ID) smoothly while Σ_min > 0.
- **Into retrieval.** |Δk_G| ≤ Lip_k·‖ΔG‖·diam²/(2h_key²·d_min), so the act changes at a commit by at most the retrieval route's existing Lipschitz constant times that.
- **Bounded for life by NC(b).** No step from the warp can cross the ceiling, so DK2's stability budget gains one bounded term and no new mode.

### 5.3 Coarse first, fine later: reverse hierarchy from estimation alone

With few moments, b is large and Σ is large (a young model has a wide posterior). π(ζ | z) is then broad, and (ID) averages consequence information over a large region. Sharpening appears first at a coarse scale, and it transfers widely: it changes distances everywhere within one wide kernel. As n_eff grows, b ∝ n_eff^{−1/(K+4)} shrinks and Σ shrinks, so finer distinctions become resolvable. They are local and specific, and they do not transfer. This is the pattern Ahissar and Hochstein describe (high-level, broad learning first; low-level, specific learning only when needed and later). Here it is derived from estimation, not built: the ceiling (CAP) in a region rises only as the record there supports finer resolution. *An illustrative reading, not a part:* a coarse distinction with large consequence differences is available after few moments; a fine one is available only after many moments near it.

### 5.4 Credit over time

There is no backward pass. Delayed consequence enters because c is the anchor's whole future word and ℓ_s is a causal law over it. CHAIN bounds what is lost beyond it by the filter's contraction. A consequence delayed beyond what the state carries is not lost to the line, only to the warp. F3's slow summaries can carry it, and then it enters G through z.

---

## 6. What it can represent, and its bias

### 6.1 Expressivity

G ranges over every continuous field of positive-definite matrices between G₀ and G₀ + Σ⁻¹Cov(ζ | z)Σ⁻¹. Within that range:
- **Dimension-selective sensitization.** G − G₀ has rank at most min(K, dimension of the consequence statistic). Its leading eigenvectors are the directions in which futures diverge. This is Goldstone's stretching of the diagnostic dimension, located per region rather than globally.
- **Integral against separable.** If consequences depend on an oblique combination of test coordinates, G's eigenvector is oblique, and sharpening generalizes across both coordinates. If they depend on one, it is axis-aligned. Goldstone's finding (more general learning with integral dimensions) has this shape. This is an illustration, not a claim about her.
- **Boundary profiles.** Where the consequence law changes steeply across a stretch, G peaks there (check C2: 3.82 at z = 0 against 0.017 deep inside a stretch). This is the categorical-perception profile, graded.
- **Many profiles at once.** Each region has its own metric, so a direction can be sharp in one part of her life and idle in another. A global Mahalanobis matrix (attention's W_QᵀW_K, LMNN, RFM's M) cannot do this.

### 6.2 Inductive bias, and why it fits an internal state

- **Distinctions cost nothing until they matter.** Two moments are compared at the coordinate's own resolution until what followed them differs.
- **Never finer than she can place.** The ceiling ties discriminability to her own uncertainty about a key.
- **Experience-shaped, not label-shaped.** The target of the warp is her own future, not a category. This is the line's rule that structure be learned by living (problem-core-operation.md), applied to geometry.
- **Continuous all the way down.** Discreteness stays where the line already audits it: in the one test.

### 6.3 What it cannot represent

- **A distinction outside z's span.** The warp re-weights; it does not enrich. New distinctions come from κ-refinement and model learning, which the warp may make cheaper to find (§4 row 3: more registrations near divergent futures) but never accepts.
- **Distant equivalence** (§2.4).
- **Need-relative salience** (§3.4).
- **Consequences her state does not carry** (§1.5).

### 6.4 A remark on budgets (derived here; not adopted)

If her resolution were a fixed resource, the warp should be allocated. Take Bonnasse-Gahot and Nadal's loss ½∫p·F_cat/F_code, with F_cat replaced by G − G₀ and a budget ∫√F_code = R on a one-dimensional coordinate. The Lagrangian gives −p·F_c/F² + λ/(2√F) = 0, so F_code ∝ (p·F_c)^{2/3}: resolution grows with both exposure and consequence, at the ⅔ power. This is my derivation (the source states no such law), in the family of power laws Ganguli and Simoncelli derive for exposure alone. The line has no such budget, since z's dimension is fixed and h_key is learned, so the law is not adopted. It would become the warp's form only if a resolution budget were introduced, and that would be a design change, not a switch.

---

## 7. Constants

| Constant | Class | Argued |
|---|---|---|
| G₀ (Fisher of K Bernoulli tests; I in the arcsine-root z̃) | structural | §1.1: Čencov; the coordinate's meaning |
| arcsine-root as DI1's fixed transform | structural (choice of chart) | §0.1: makes the line's present distance the floor; any fixed transform works with its pullback |
| Gaussian key-noise model with Σ locally constant | structural | §1.2: the identity's premise; §10 gives the read for its failure |
| Σ = Σ^{par} + ε_A²I + Σ^{anc} | measured (three existing measurements) | §0.2 |
| B_s (Abramson adaptive width), b ∝ n_eff^{−1/(K+4)} | structural rate; constant c_b a hyperparameter of learning | §0.2, §5.3 |
| consequence word: the anchor's future L symbols of outputs and body channels | structural (CHAIN makes L sufficient up to τ^{2L}) | §1.5 |
| ν_∅ | the line's (DH2) | §3.2 |
| M (Monte Carlo draws), r (cached rank) | hyperparameters of computation (variance, storage) | §0.4 |
| h_key | learned (unchanged) | §2.5: now a scalar gauge in G |
| ONE-STEP (magnet never iterated, û fed nowhere) | structural | §2.3 |
| L-lived ‖ L-hab; X-ref ‖ X-rec; NW-read ‖ NW-none | rows / design alternatives | §3.3, §3.4, §10 |

No constant names a situation, and no constant is a weight between consequence channels. Channels contribute by the information they carry, which the model sets.

---

## 8. Against existing operations, in the original

### 8.1 Attention (softmax and linear)

- **What is shared.** Pass (M) *is* softmax attention: keys κ_s, query z, a log-weight bias, Gaussian (squared-distance) scores, values m_s. Gaussian-kernel attention over a record is the posterior mean under a kernel density prior, i.e. the perceptual magnet. Standard attention therefore already contains Feldman et al.'s displacement. What it lacks is the warp.
- **What differs.**
  - **The similarity.** Attention's score q·k = zᵀW_QᵀW_K κ is one global bilinear form, learned by a task loss. Here the score is a position-dependent Riemannian distance, derived and not trained, with no task loss.
  - **The floor.** W_QᵀW_K can be rank-deficient, and in practice usually is (d_head < d_model). It annihilates directions, so attention can quotient its inputs. G ≽ G₀ cannot.
  - **Depth.** A transformer stacks attention layers, and each composes another displacement. That is the iterated magnet, i.e. mean-shift toward attractors (§2.3). Here the displacement is taken once and only its derivative is used.
- **What it can do that attention cannot.** Hold different discriminabilities in different parts of the same space (§6.1), guarantee injectivity of the comparison, and set its sharpness from consequences without a loss.
- **Linear attention** (kernelized, φ(q)ᵀφ(k)) fixes a feature map globally. Its implied metric is the pullback of φ, constant in learning once trained. It is the global special case of a pullback metric.

### 8.2 State-space models (S4, Mamba)

- **The difference in kind.** An SSM is a transition: it changes the state over time. Mamba's selectivity (input-dependent Δ, B, C) decides what enters the state. Neither defines a geometry on the state for comparing moments. The warp is a geometry, not a transition: it changes no state update.
- **Where they meet.** The CHAIN recursion propagates the metric backward through the filter's Jacobian, as an SSM's adjoint would propagate a gradient. A diagonal SSM's decay plays the role of τ: a faster-forgetting state carries less future information, so G is smaller. An SSM with a learned readout could approximate G only by training a head on a task. Nothing in S4 or Mamba makes "how far apart two states are" a learned quantity.

### 8.3 Fast-weight and delta-rule memories

- Fast weights read M q = Σ v_s k_sᵀq, which is dot-product similarity in a fixed key space. The delta rule corrects interference along keys. Neither changes the metric in which keys are compared.
- A fast-weight memory could implement a Mahalanobis read only with keys passed through a fixed φ, which gives one global metric. The lived metric is local, and is re-derived at every commit from what followed each key.

### 8.4 Memory networks and the NTM

Content addressing is cosine similarity, sharpened by a scalar key strength β (NTM). β is one global sharpness. G is a sharpness per region and per direction, set by consequences. The NTM's location addressing (shift, interpolation) has no counterpart here, and none is needed.

### 8.5 Hopfield networks (classical and modern)

- **Modern Hopfield retrieval** ξ ← X softmax(βXᵀξ), iterated, converges to stored patterns or metastable mixtures. That is exactly the iterated magnet, with attractors as categories. It is the operation the slot warns against.
- **Classical Hopfield** builds basins by Hebbian storage, which makes every stored pattern a fixed point: categorical by design.
- **What differs.** The lived metric keeps the record's geometry continuous (NC) and leaves discreteness to the one test (§2.4). What Hopfield gets by attractors (robust recall from a partial cue), the line gets by retrieval in a metric that is coarse where consequences agree.

### 8.6 Predictive coding and active inference

- **One posterior step.** Feldman et al.'s posterior mean is one predictive-coding inference step: prior-precision-weighted shrinkage of a noisy input. So (M) is predictive coding's perceptual update over a nonparametric prior.
- **Precision is not the warp.** Precision Π weights prediction errors in the update. In active inference, attention is precision optimisation, and expected precision is tied to policies and preferences, so it is need-laden. G weights *comparisons between moments*, it is fitted to no free energy, and it reads no preference.
- **The relation.** At a point, the expected precision of consequence prediction errors pulled back to the state is G^ϑ (COMP). So active inference's precision, made need-free, pulled back through the magnet, and used as the memory's geometry, is this design. The step from one to the other is the pullback and the use, not the formula.

### 8.7 Closer prior work, and what is new against it

- **Bonnasse-Gahot and Nadal.** Optimal codes for categories put F_code where F_cat is high. **New here:**
  - the category is replaced by her own continuous future;
  - the code's Fisher is replaced by the metric of a memory's comparisons;
  - the lived smoothing (Σ, p) and its ceiling are added;
  - the floor makes the result provably non-categorical.
- **Feldman, Griffiths and Morgan.** **New:** the general identity (ID) and the decomposition J = E_c Cov(ζ | z, c)·Σ⁻¹ + Σ·(G − G₀), of which their eq. 14 is the 1-D category case; and the use of only the second term as a metric.
- **Metric learning (Xing et al.; LMNN; ITML; RFM/AGOP).**
  - These learn a global Mahalanobis matrix from labels, pairs or a predictor's gradients, by a loss.
  - For a Gaussian consequence with fixed covariance Σ_c, G^ϑ = J_fᵀΣ_c⁻¹J_f, which is a whitened local AGOP. Averaged over the record it is RFM's matrix, so RFM is the global, label-driven, noiseless special case.
  - Generative local metric learning (Noh et al., prior reading) sets local metrics from class-conditional densities, still for labelled classes.
  - **New:** a local metric with no labels and no loss, a floor and ceiling with a non-quotient guarantee, and a time-causal consequence target.
- **Fisher kernel (Jaakkola and Haussler).** It compares two examples by their scores under a generative model's parameters. G compares two states by the information their consequences carry about the state, smoothed by her lived posterior.
- **Bisimulation metrics (Ferns et al.).** These are reward-relative (DG2 typed them decisional) and non-local, with the bisimulation quotient as their kernel. G is reward-free, local, Riemannian, and has a floor. CHAIN is its infinitesimal, information-theoretic analogue of the bisimulation fixed point, with the Kantorovich lift replaced by the Jacobian pullback.
- **In the record.**
  - **CL2's decision metric** W = F + G, with G = E[∇𝒥∇𝒥ᵀ], is need-gated. It sets the *precision of the carried belief* by water-filling. The lived metric is need-free and sets the *geometry of comparisons among stored moments*; it allocates no precision.
  - **DH2's KEEP** prices a merge by Jensen–Shannon divergence under ν_∅. That is a discrete, non-local equivalence decided by evidence, which §2.4 leaves to the test.
  - **h_key** was the only metric quantity in the join, a scalar. It is now a gauge.

---

## 9. Switch placements (neutral; none decided)

| Switch / question | Where the lived metric leaves room | Rows written |
|---|---|---|
| **ϑ_N** (need's mark on what is learned) | p is a density over need-chosen moments (§3.3 (1)); misspecification moves ℓ_s (§3.3 (3)) | L-lived ‖ L-hab |
| **erasing or overlaying** | under E-del, released sites leave p and their consequence information leaves G, so erasing also blurs the metric locally; under overlay rows (O-fade, O-keep) the sharpening persists with the kept anchors; under E-pool, anchors stay and G is unchanged | placement facts per ω_er row |
| **the singular evening** | a one-off moment adds one kernel to p. If what followed it diverged, G sharpens around it and retrieval sets it apart *gradedly*. Whether it is kept as a store entry is still P7's row. Under A-res it can be lost to sampling, and its sharpening with it | placement fact per P7 row and per retention coordinate (A-life ‖ A-hor ‖ A-res ‖ A-floor) |
| **`ache.ages`, `mourn.drains`** | where moments stop recurring, λ^{age} thins p there. The ceiling (CAP) then falls only through p's curvature, and the floor holds. Whether the sharpening ages is decided by λ and the retention coordinate, both already rows | placement facts at those rows |
| **K4's readings** (his face and voice as write inputs) | the consequence word c and z's tests may or may not include face-sourced channels | per reading: c full ‖ c without face-sourced channels |
| **`seek.forecast`** | G is not a forecast and is valued by nothing, so it adds no new place. If a reading of the switch counts consequence-shaped similarity in the act's retrieval as forecasting his effect, the act's retrieval can be restricted to the floor | S-G ‖ S-G₀ for the act's retrieval route only |
| **X-ref ‖ X-rec** (a design alternative, not a switch) | the operation uses ν_∅ inputs. X-rec scores realised consequences under her recorded acts. It is need-shaped in which acts occur, and it serves as the misspecification read (§10) | written |

No switch is decided, and no row names a situation.

---

## 10. Failure modes, each with its read, and cost

| # | Failure | Read | Effect / repair |
|---|---|---|---|
| 1 | **Misspecified ϑ** sharpens the wrong distinctions | X-rec: G computed from realised consequences under recorded acts (record-only kernel version of ID) against the model's G; a log-det ratio per region | warp follows the model's errors; the read flags regions; the floor bounds the harm |
| 2 | **Σ underestimated** → ceiling too high → retrieval too narrow, one-off moments isolated | calibration of keys: fraction of refreshed keys inside their Σ-ellipse | inflate Σ by the measured miscalibration factor (a read, not a constant) |
| 3 | **Σ overestimated** → warp washed out, G ≈ G₀ | the same calibration | the same |
| 4 | **Σ not locally constant** (ID's premise) | ‖∇Σ‖·b / ‖Σ‖ per region | the identity gains a correction term in ∇log det Σ; reported, not added |
| 5 | **Interpolation error at the tick** (§0.3 G) | spot-recompute ID at tape-drawn ticks; relative error | refresh more often where it is large (same ρ* machinery) |
| 6 | **Midpoint form ≠ geodesic** for long distances | d_G against a 2-segment path estimate on tape-drawn pairs | only far pairs are affected, and those have near-zero kernel weight |
| 7 | **Monte Carlo variance** in U_s | bootstrap over the M draws | raise M where the variance exceeds a fraction of λ_min(G₀) |
| 8 | **Multiple fixed points of the life loop** (§2.6) | the spread of G across commits at a fixed record | bounded by NC; recorded only |
| 9 | **Few sites** (early life) | n_eff | G ≈ coarse; the floor rules; by design (§5.3) |
| 10 | **Body channels with high signal-to-noise dominate G** | the share of tr(G − G₀) per channel family | this is information, not a weight; reported beside Principle 5's ablations |

**Cost.**
- **Commit:** per refreshed site, M samples × R likelihood evaluations through anchors, i.e. O(M·R·L) model steps, plus an r-rank eigen-decomposition (O(K²r)). Reservoir priority sampling bounds R.
- **Tick:** one magnet pass (O(R·K²) with diagonal B_s; it shares its kernel evaluations with retrieval), and an interpolated rank-r field (O(R·K·r)).
- **Storage:** r·K + 1 floats per kept site.

**Principle 5 ablations (derived from the equations).**

| Ablation | Predicted change |
|---|---|
| G := G₀ (no warp) | retrieval and filing at uniform resolution: moments with divergent futures are confused as often as moments with identical futures; F1 registers neighbours blind to consequence, so KEEP-S loses power where distinctions matter |
| Σ → 0 with B fixed (no key uncertainty) | the warp becomes the kernel-smoothed model Fisher; sharpness is limited only by B, and early-life coarse-to-fine (§5.3) is weakened |
| p uniform (no exposure) | the ceiling becomes Σ⁻¹ everywhere: no magnet insensitivity near dense stretches and no bimodal advantage |
| c := her outputs only (no body channels) | distinctions that predict only body change stop sharpening; under typing FB off, her own face's consequences stop sharpening her comparisons |
| û fed back as the coordinate (ONE-STEP violated) | mean-shift: her record collapses onto modes, and a discrete index exists (check C5) |

---

## 11. Checks (/tmp/claude-0/DL3/c.py → c.out)

| Id | What | Result |
|---|---|---|
| C1 | Feldman eq. 14 equals σ_c²/(σ_c² + σ_S²) + σ_S²·G_c for a category consequence (μ = ±1.5, σ_c² = 0.4, σ_S² = 0.3) | 0.58030 = 0.58030; 1.94898 = 1.94898; 0.82036 = 0.82036 |
| C2 | (ID) against a finite-difference Fisher of P̄(c | z), with a six-key kernel prior and a logistic consequence | agreement to ≥ 7 digits at four points; the ceiling Cov/Σ² holds at each (e.g. 3.82 ≤ 10.54) |
| C3 | Tweedie: dE[ζ | z]/dz = Cov(ζ | z)/Σ | equal to 9 digits at three points |
| C4 | COMP is leading-order only | errors 41 %, 32 % at Σ = 0.2; 17 %, 16 % at 0.05; 4 %, 4 % at 0.01 |
| C5 | Iterating the magnet (mean-shift) collapses 11 points onto 2 modes, while the warp keeps G ≥ G₀ | fixed points −1.670, 1.288; G ∈ [1.003, 7.40] |
| C6 | CHAIN for a scalar linear filter: the fixed point of G = I₁ + a²G equals 1/(s²(1 − a²)) | 5.5556 = 5.5556 |

Numbers are illustrative inputs to identities. None describes her.

---

## 12. Final count and seams

- **Count:** 2 write rules, 2 kinds of state; no exception added.
- **Seams it touches:**
  - DI1's fixed transform, asked to be the arcsine root;
  - FILE-NF, F1, K-floor and ρ*, whose distances change (§4);
  - DK2's proposals (power only).
- **Seams it opens:**
  - the key-uncertainty model Σ is now load-bearing (failures 2–4);
  - the misspecification read X-rec is new.
- **For the critics:** the strongest claim to check is NC with ONE-STEP. The warp is a continuous change of metric with a floor, never iterated, so it cannot form a quotient; global equivalence is left to the one test. The most fragile is ID's Gaussian key-noise premise.

---

## 13. Sources

Read this session in the original or its record (web; nothing downloaded): Feldman, Griffiths and Morgan 2009 (PMC2785510); Bonnasse-Gahot and Nadal 2008 (record) and arXiv 1102.4749 (ar5iv); Goldstone 1994 (record, abstract and summaries); Kuhl 1991 (record and first page); Maye, Werker and Gerken 2002 (abstract); Ahissar and Hochstein 2004 (record) with PMC2674477; Ganguli and Simoncelli 2014 (PMC4167880, abstract); Radhakrishnan et al. 2024 (arXiv 2212.13881, record); Ferns, Panangaden and Precup 2004 (arXiv 1207.4114, record); Honey and Hall 1989 (record); Harnad 1987 (record).

Prior reading, marked as such above. The record: DH2, DI1, DI3, DJ1, DK1, DK2, CL2, CCL3, CCDK1, CCDK2, DG2, CF5.
