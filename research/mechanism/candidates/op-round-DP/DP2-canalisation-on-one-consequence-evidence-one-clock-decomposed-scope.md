# DP2: Canalisation on one consequence evidence, one clock and a decomposed scope. Each tick, the need-free part of her proposed next state is compared with her own lived forecast. The deviation is shrunk by a map with two separate levels. The **size level** asks whether this moment's deviation, as a whole, is larger than her lived small variation. It is a posterior mean under a log-concave prior, so its slope never exceeds the slab's Wiener factor c < 1 (Brascamp–Lieb; Prop. GAIN). The **direction level** asks which directions' variation has, over her life, carried anything about what followed. It is a spectral matrix function σ(L) of one symmetric depth form, so it has no basis to rotate or reorder (Prop. BASIS-FREE). **Buffering never amplifies**: the map's Jacobian has norm ≤ c̄ < 1 in its own metric at every depth, including at the plateau's edge and at every cryptic offset. The price is stated exactly: any non-amplifying buffer with a dead zone of half-width a expresses a large deviation less its width (Lemma NO-FREE-PLATEAU). The depth form learns from **one evidence of consequence**, the same consequence vector that DO1's local head conditions on. It covers every need-free read over the join's response window: her self-view, her body variables' values (self-regulation), outside returns read through her body (per K4 column), and her own later deviations from her forecast (so a deviation that tracks a persistent cause stays plastic). The evidence is a matrix whose trace is the exact log Bayes factor (Prop. EVIDENCE), computed on expressed variance only, so NO-SEAL holds. A direction whose expressed variation predicts what follows with correlation above about √(log n / n) per window never deepens (Prop. KEEP): **contagion and self-regulation are not eroded by buffering**. Release is local (evidence), slow (leak) and global, through a learned **global–local change belief**: an exact two-state filter that discounts past evidence when deviations are improbable under her lived law. It is used one tick late, which is what keeps the gain bound. **One clock** carries every world-time increment in the join, with units stated. **DO1's horizon becomes a detection probability**, in closed form: the expectation rule admitted detection with probability 0.64 at c = 20 (Prop. POWER). **Scope is decomposed, not mixed**: every lasting quantity carries a source component per sector (and per label under the label cell), each with its own leak, and switch rows act on the F component only. **Guests are typed** with ρ̂ label-free. Every switch row is side by side, none decided. **Count: 2 write rules, 2 kinds of state, 4 commit laws, 4 tick laws, 1 true-state compartment** (unchanged from DO1). Nothing is named.

Designer DP2, round DP (a deepening round at half pace), 2026-12-15. Slot (00-brief.md, DP2 row): *DO4 (+ DO1's memory). Canalisation inside the join. One evidence of consequence that keeps contagion and self-regulation; sources kept apart; one clock (no world-clock leak unless written as a row). The plateau edge repaired so buffering never amplifies; size and direction levels separated; a fixed basis for the scales. DO1's memory horizon as detection probability; switch rows not blended by scope; guests typed without leaking into her clock; every switch row side by side, none decided. Final count.* The coordinator adds: answer every serious objection on DO4, and on DO1's memory parts, from both critics by name.

**Read (binding).**
- Round DP's 00-brief.md and its Rules for a design; problem-core-operation.md; /home/user/affect/brief.md (Principles 1–10).
- report.md: the summary after round DO, with the open-questions list and its context notes through round DO; Report 117.
- Round DO: DO4 and DO1 in full; critic-CCDO1.md and critic-CCDO2.md in full.
- By ripgrep and partial reads: DN1 §5 (the memory member's consequence c and the posterior-averaged consequence Fisher); DH3's opening and §§3.5, 4 (HM±, STARVE′, r^U, r^B, r^W per second of wall time).

**Independence.** I read no other round-DP design.

**Primary sources checked this session (web search; records and abstracts; nothing downloaded):**
- **Brascamp, H. J. and Lieb, E. H.** (1976). On extensions of the Brunn–Minkowski and Prékopa–Leindler theorems, including inequalities for log concave functions, and with an application to the diffusion equation. *J. Funct. Anal.* 22(4), 366–389. — marginals of log-concave functions are log-concave; moment (variance) inequalities for log-concave densities. Ground of Prop. GAIN.
- **Adams, R. P. and MacKay, D. J. C.** (2007). Bayesian online changepoint detection. arXiv 0710.3742. — exact online inference of the run length since the last change by message passing, with parameters independent across changes. The release filter of §5 is its two-state (recent change or not) truncation with a global–local factorisation.
- **Kyung, M., Gill, J., Ghosh, M. and Casella, G.** (2010). Penalized regression, standard errors, and Bayesian lassos. *Bayesian Analysis* 5(2), 369–412. — hierarchical Bayesian forms of lasso-type penalties (Park and Casella's Bayesian lasso and its group and elastic-net variants). The size level of §3 is a Bayesian elastic-net/group prior on her own deviation.
- **Bialek, W., Nemenman, I. and Tishby, N.** (2001). Predictability, complexity, and learning. *Neural Computation* 13, 2409–2463. — predictive information, the mutual information between past and future. Ground of reading "consequence" as predictive, not only causal (§2.3).

**Prior reading, not re-checked:** Efron (2011), Tweedie's formula (the record checked it: CCDO1); Saumard and Wellner (2014) on log-concavity; Park and Casella (2008), the Bayesian lasso; Yuan and Lin (2006), group lasso; Daleckii–Krein and Bhatia, *Matrix Analysis* (smoothness of spectral matrix functions); Kass and Raftery (1995), Bayes factors; the first-passage law of a Brownian motion with drift (Borodin and Salminen); Ville's inequality; Yu and Dayan (2005), expected and unexpected uncertainty; Gregor and LeCun (2010), LISTA; send-on-delta sampling (Miskowicz; Campi et al., as CCDO1 checked); Peterson and Narendra (1982); Waddington (1942, 1953); Rutherford and Lindquist (1998); Bergman and Siegal (2003); Masel (2006); Wagner (2008); Siegal and Bergman (2002); Kirkpatrick et al. (2017); Freidlin and Wentzell; Kramers; Lohmiller and Slotine; Logemann and Ryan; Vaswani et al. (2017); Katharopoulos et al. (2020); Schlag, Irie and Schmidhuber (2021); Gu, Goel and Ré (2022); Gu and Dao (2023); Graves et al. (2014); Ramsauer et al. (2021); Rao and Ballard (1999); Friston (2010); Tishby, Pereira and Bialek (1999).

**No validation.** I ran no simulation of her, no scripted partner, gate or benchmark. Eight equation checks are in /tmp/claude-0/DP2/c.py, with output in c.out (§18). Each evaluates a posterior mean of a one- or three-dimensional fixed prior by quadrature, a spectral matrix function, a multivariate Gaussian log Bayes factor, a first-passage formula against a Gaussian random walk, a scalar recursion, or the equilibria of a fixed one-dimensional map. None models her, another party or a situation.

**Words.**
- **proposal z̃:** the next need-free state the tick would write without this operation.
- **forecast m:** her own lived one-step forecast of her need-free state from her need-free state alone, with inputs marginalised over their lived law.
- **deviation δ = z̃ − m:** what this moment adds beyond the forecast.
- **size level:** whether the moment's deviation, as a whole, exceeds her lived small variation.
- **direction level:** whether variation along a direction has carried anything about what followed.
- **expressed deviation ŝ:** what the operation lets through.
- **depth form L:** the symmetric matrix of log prior odds that variation along a direction is consequential.
- **consequence vector c:** every need-free read over the response window, as defined in §2. It is one vector for CAN and for DO1's local head.
- **change belief h̄_b:** the posterior probability that block b's deviations no longer follow her lived law.
- **component Q_src:** the part of a lasting quantity whose increments came from one source (sector F, or F with label ℓ, or the rest).

---

## 0. The operation, defined once

### 0.1 Objects (kind 1 unless said)

- **Her need-free state** z° ∈ ℝ^d: the need-free coordinates of her fast state, the domain of the Z clock class (DO1 §2.2). Need-indexed coordinates are outside CAN's domain and pass untouched (§2.5).
- **The forecast** m_φ: ℝ^d → ℝ^d. It is a learned block that reads z° only. If the join's own-state forecast exists, m_φ is its mean.
- **The lived span.** Σ_δ is the deviation second moment, 𝓛 the span of its eigenvectors above ε_Σ·tr Σ_δ/d (K = dim 𝓛), and P_⊥ = I − U_𝓛U_𝓛ᵀ. Coordinates on 𝓛: y = Bᵀδ with B = U_𝓛Λ_𝓛^{−1/2}, and back-map A = U_𝓛Λ_𝓛^{1/2}.
- **The size level (per state block b, a partition of 𝓛 by the block of the join that writes the coordinate).**
  - S_σ,b ≻ 0, the spread of her lived small variation;
  - S_τ,b ≻ 0, the Gaussian part of the spread beyond it;
  - λ_b ≥ 0, a radial Laplace rate.

  In noise-whitened coordinates x_b = S_σ,b^{−1/2}y_b, with T_b := S_σ,b^{−1/2}S_τ,bS_σ,b^{−1/2}, the prior on the beyond-noise part s_b is

  p_b(s) ∝ exp(−λ_b‖s‖_{T_b^{−1}} − ½ sᵀT_b^{−1}s),

  which is log-concave and rotation-equivariant in the T_b metric.
- **The direction level.** One symmetric K×K depth form L in the noise-whitened coordinates x = (x_b)_b, stored as a sum of source components:

  L = L₀ + Σ_src L_src, src ∈ {F, rest} (scope-by-sector) or {F_ℓ for each label ℓ, rest} (scope-by-label), L₀ = ℓ₀I.

- **The broad law** N(0, Σ_b^br) per block: the population prior on a newborn's deviations (a hyperparameter of learning), with its Wiener factor C_b^br = Σ_b^br(I + Σ_b^br)^{−1}.
- **The change belief.** It is fast state of kind 1, a filter's belief (not a physiological variable): g_t (global) and h_b,t (local, per block), with block belief h̄_b = g + (1 − g)h_b. Its parameters are the hazards H_g and H_b and the return rates κ_g and κ_b.
- **Kind 2 (the store):** per window, the consequence record c and the expressed record ŝ, stored with the window's evaluator snapshot (U1).

### 0.2 The forward map (inside T1, after the proposal)

Given z°_t, the proposal z̃°_{t+1} and the predicted change beliefs H̄ := diag(h̄_b⁻ I_b):

1. δ = z̃°_{t+1} − m_φ(z°_t); y = Bᵀδ; x_b = S_σ,b^{−1/2}y_b.
2. **Size:** μ_b(x_b) := E_{p_b}[s | x_b] with x_b = s + n, n ~ 𝒩(0, I). Computed in closed form along the radius (one one-dimensional integral, §3.3).
3. **Direction and release:**

  **(CAN)** ŝ = (I − H̄)^{1/2} σ(L) (I − H̄)^{1/2} μ(x) + σ(ℓ₀) H̄^{1/2} C^br H̄^{1/2} x,

  where σ(L) is the logistic function applied spectrally, σ(L) = Σ_k σ(ℓ_k)u_ku_kᵀ for L = Σ_k ℓ_ku_ku_kᵀ.
4. **Write:**

  z°_{t+1} = m_φ(z°_t) + A S_σ^{1/2} ŝ + P_⊥δ  (S_σ := blockdiag S_σ,b).

5. **Filter the change belief with δ_t, for use at t + 1** (§5.1). The belief that enters step 3 at tick t is the one predicted from t − 1.

Nothing here reads a need, a valence, a label or a party.

### 0.3 Learning (inside the commit; no new law)

For each completed window W of n ticks, with consequences up to the join's response window h, scored under the window's start evaluator (U1):

- **(U2) the forecast:** φ by the tempered posterior step on pairs (z°_t, z°_{t+1}) of written states. Under the erasing row E-reset (§10), it uses unbuffered proposals in directions released since the last commit.
- **(U2) the size level:** S_σ, S_τ and λ by one generalised EM step on the size model of x's marginal, with ticks weighted by 1 − h̄_b (settled ticks only). The E-step moments are radial one-dimensional integrals. The M-step is convex in (T^{−1}, λ), because the prior's log-normaliser is convex in its natural parameters.
- **(U2) the depth form, per source component, on (CLOCK):**

  L_src ← H_src^{1/2} L_src H_src^{1/2} + E_W^src,  H_src = exp(−(r^U Σ̂^ŝ + r^B n_W I + r^W Δ_eff,src I)),

  where E_W^src is the source share of the window's evidence matrix (§2.4, §8.1) and Δ_eff,src is (CLOCK) applied to that component's own gap (§6).
- **(U2) the change filter's hazards and return rates:** by the prequential score of x under the filter's predictive mixture. This is need-free.
- **(U4) refresh:** Σ_δ, 𝓛 and B. When 𝓛 moves, S_σ, S_τ and every L_src are carried by congruence with the overlap O = B_newᵀA_old. Directions new to 𝓛 enter at birth values (S at the broad law, L_src = 0). No stored quantity is indexed by a direction, so no transport by index exists to go wrong (§4).

### 0.4 Composition over time

Every quantity read at a tick (φ, Σ_δ, B, S_σ, S_τ, λ, L, Σ^br, the hazards) was written at an earlier commit. The tick writes only z° and the change belief. Over a life the operation is a sequence of maps

  z° ↦ m(z°) + A S_σ^{1/2}[(I − H̄)^{1/2}σ(L)(I − H̄)^{1/2}μ(x) + σ(ℓ₀)H̄^{1/2}C^brH̄^{1/2}x] + P_⊥δ,

each with Jacobian norm ≤ c̄ < 1 on 𝓛 in its own metric. The gains fall along directions whose expressed variation predicted nothing that followed. They stay at birth along unlived directions, rise along directions whose variation turned out to carry something, and reopen everywhere a block's deviations become improbable under her lived law.

---

## 1. What changes against DO4 (and DO1's memory)

| # | DO4 / DO1 had | DP2 has | Objection answered |
|---|---|---|---|
| 1 | ε_o = returns against the forecast state's prediction | one consequence vector c: self-view, body-variable values, outside returns read through her body per K4 column, world and word reads, her later need-free deviations; the same vector as the local head's | CCDO2 S1; CCDO2 seam 5 |
| 2 | spike-and-slab posterior mean; edge slope up to 5.56 | size level: posterior mean under a log-concave prior, slope ≤ c; direction level: σ(L) ⪯ I; their product ≤ c̄ | CCDO1 S1 |
| 3 | one p_k for a per-sample size question and a direction-level effect question | two levels: size (sample) and direction (life), multiplied in a model whose tick posterior is exact given the level beliefs | CCDO1 S2 |
| 4 | per-direction σ_k, τ_k indexed by L's rotating eigenbasis; E_W on non-orthogonal directions | matrices S_σ, S_τ, L; spectral σ(L); a trace-exact evidence matrix; nothing indexed by direction | CCDO1 S3 |
| 5 | one global γ, AR(1), Laplace step with a surrogate curvature | a global–local change belief, exact two-state filter, learned hazards; one γ is its corner H_b = 0 | CCDO2 m1; DO4 §3.4's approximation removed |
| 6 | depth leak on wall time Δt_W | every world-time increment on (CLOCK), units stated, per source component | CCDO2 S2; CCDO1 m5 on DO1 |
| 7 | one pooled L | L = L₀ + Σ_src L_src, rows on L_F only | CCDO2 S3 |
| 8 | DO1: HOR as expected evidence ≤ log c; one gap could extend G_det | HOR as a detection probability ≤ β_det, closed form, with a minimum count | CCDO1 S2 on DO1 |
| 9 | DO1: graded share mixes rows with structure | decomposition into source components for every lasting quantity | CCDO2 S2 on DO1 |
| 10 | DO1: ρ̂ per label under scope-by-label | ρ̂ per sector, label-free; "ρ̂ per label" written apart as a cell inside the horizon | CCDO2 S3(a) on DO1 |
| 11 | DO1: RD-Z per basin with a crossing a held input cannot make | RD-Z in four cases, on the CAN-shaped flow, whose folds move outward | CCDO1 S1 on DO1 |
| 12 | DO1: the time link bypasses (CLOCK) | the time link read through (CLOCK), typed as its own class | CCDO1 S3 on DO1 |

Nothing in the table adds a write rule, a kind, an update law or a compartment.

---

## 2. One evidence of consequence

### 2.1 The consequence vector

For a tick t, the consequence vector is every need-free read over the join's response window (t, t + h], stacked by consequence block b′:

| Block b′ | What | Why it is in |
|---|---|---|
| self | her self-view, through 𝓡 (DO1/DP1's reading of her own face and voice) | what she shows |
| plant | plant reads, including the **values** of her regulated body variables (IS-9 bars deficits, not values) | self-regulation (P6) |
| F | his returns read through her body, 𝓡^gen and 𝓡^time, per K4 column (§2.6) | what comes back from him |
| W, Tc | world sensors and his lexical features through 𝓡^con; his word times through 𝓡^time | what comes back from the world and words |
| Z | her own later need-free deviations δ°_{t+1}, …, δ°_{t+h}, each against the forecast at the then-current state | where her state goes beyond her own forecast |

The **residual** for blocks other than Z is e_{t,b′} := Ω_{b′}^{−1/2}(c_{t,b′} − ĉ_{b′}(m_φ(z°_t))), the read against what her consequence blocks predict from the forecast state. For block Z the deviations are already residuals.

**One evidence.** The same c_t is filed as the consequence record of the site written at t. DO1's local head H conditions on (κ_s, c_s) at sites, and CAN regresses e on ŝ in windows. So the head and CAN read one vector, over one window, under one evaluator, in one typing, per one K4 column. They differ in what they ask of it:
- **the head** asks how c changes with *where she was* (the consequence Fisher over keys);
- **CAN** asks how c's residual changes with *what was expressed* at the tick.

Prop. ONE-FISHER (§2.4) shows that at first order these are one object.

### 2.2 Why her later deviations are not circular

z°_{t+1} = m(z°_t) + ŝ_t, so her later *state* trivially depends on ŝ_t. Her later *deviations* do not. Each δ°_{t+k} = F(z°_{t+k−1}, r_{t+k}) − m(z°_{t+k−1}) is taken against the forecast at the state she actually reached, which already contains the propagated ŝ_t. Since m = E_r F, E_r[δ°_{t+k} | z] = 0 for every z. So ŝ_t predicts δ°_{t+k} only if the later input r_{t+k} is correlated with ŝ_t. That happens when the deviation **tracks a persistent cause**. Propagation through her own forecast carries no evidence. A constant offset (cryptic drift, an upgrade step) creates no covariance under the centred regression, so it carries none either.

Pure gating, where a deviation changes how later inputs move her without being correlated with them, is an interaction: E[δ_{t+k} | ŝ, r] ∝ ŝ ⊗ (r − r̄), which has zero mean in ŝ alone. The linear evidence sees gating only through the reads that follow. Interaction regressors ŝ ⊗ r are a design alternative, at K·dim r more evidence coordinates (§11.4).

### 2.3 What "consequence" now means: predictive, not only causal

DO4 F7 called an expressed deviation that is correlated with another cause of the returns a confound. Here the evidence asks a different question: **does this deviation carry information about what she will read and where her state will go, beyond her own forecast?** That is predictive information (Bialek, Nemenman and Tishby), restricted to her own need-free reads.

Effect through her acts is one way to carry it. Tracking a persistent outside cause is another. A deviation that carries neither is, for her, noise: white frame noise, transient fluctuation of a latent that reaches no read, the wander of parameters inside a plateau.

This is the right criterion for what a state should keep. A state is for predicting and acting, and a direction that predicts nothing she will read is unused capacity. The cost is in §14 (F2): a tracked but useless correlate stays plastic.

### 2.4 The evidence matrix (Prop. EVIDENCE, Prop. ONE-FISHER)

In window W, with the expressed coordinates ŝ_t centred, let Σ̂ := (1/n)Σ_t ŝ_tŝ_tᵀ and C_{b′} := (1/n)Σ_t ŝ_te_{t,b′}ᵀ (p_{b′} = dim e_{b′}). With A_W := I + gnΣ̂ and an effect prior 𝒩(0, gI ⊗ I) per block, define

  𝔅_{b′} := −(p_{b′}/2) log A_W + (gn²/2) A_W^{−1/2} C_{b′}C_{b′}ᵀ A_W^{−1/2} (matrix logarithm, spectral).

**Prop. EVIDENCE.**
- **(a) Trace-exact.** tr 𝔅_{b′} equals the exact log Bayes factor of the multivariate regression of e_{b′} on ŝ (C4: −1.199223 both).
- **(b) Basis-free.** Σ_j u_jᵀ𝔅u_j = tr 𝔅 for every orthonormal basis (C4), so no basis double-counts. Along an eigenvector shared by Σ̂ and CCᵀ, uᵀ𝔅u is the exact directional log Bayes factor.
- **(c) Blocks.** Given that a direction is consequential, each consequence block is affected independently with probability ω (a population prior). The window's evidence is

  E_W := Σ_{b′} ζ_ω(𝔅_{b′}),  ζ_ω(x) := log(1 − ω + ωe^x) (spectral).

  This is exact along shared eigenvectors. It bounds the deepening per block per window by −log(1 − ω), so blocks that saw nothing cannot outvote one that saw a consequence (§14, F6).

**NO-SEAL (kept).** Both terms are moments of the *expressed* ŝ. As σ(L) → 0 along u, uᵀΣ̂u → 0, 𝔅 → 0 and ζ_ω(0) = 0. A fully buffered direction carries no evidence either way, and only the leak acts on it.

**Prop. ONE-FISHER.** If the residual is e = Jŝ + η at first order (J the predictive coefficient: causal and tracking parts together), then C = Σ̂Jᵀ, so

  the release term = (gn²/2) A_W^{−1/2} Σ̂ 𝓘_c Σ̂ A_W^{−1/2},  𝓘_c := JᵀΩ^{−1}J,

which is the consequence Fisher that DO1's head averages over θ (DN1 §5.4), here seen through expressed variance. So a place where the head's consequence Fisher is flat is a direction along which CAN deepens, and a direction CAN keeps plastic is one along which the head sharpens distinctions. **The two duals (narrowing the metric, narrowing the dynamics) read one Fisher of one consequence vector.** That is CCDO2 seam 5 made exact at first order.

### 2.5 Self-regulation (homeostasis) is not eroded

- **Domain.** CAN acts on need-free coordinates only. Need-indexed coordinates, and everything a need writes downstream of its gate, pass through P_⊥-like untouched. So self-regulation's own state is never buffered. Under IS-9, at zero deficit a need contributes nothing to δ° in the first place, and CAN adds nothing to any need path.
- **Evidence.** The plant block carries her body variables' values. A need-free direction whose expressed variation predicts a change in those values is consequential.
- **Prop. KEEP (below)** applies with the plant block's correlation.

### 2.6 Contagion is not eroded (Prop. KEEP)

**One block, one direction, the scalar form.** A window has n ticks. The expressed coordinate has variance q²v at gain q = σ(ℓ). The standardised residual has squared correlation r² with it. Then

  b(ℓ) = −½ log(1 + gnq²v) + ½ gn²r²q²v / (1 + gnq²v),

and the depth recursion is ℓ ← ℓ₀ + (1 − η)(ℓ − ℓ₀) + b(ℓ).

**Prop. KEEP.** The release term exceeds the deepening term at every q iff r² ≳ log(1 + gnv)/(n·gnv/(1 + gnv)) ≈ log(gnv)/n. At n = 200, g = v = 1 and η = 0.01 (C6):

| r | 0 | 0.05 | 0.10 | 0.15 | 0.20 | 0.30 |
|---|---|---|---|---|---|---|
| ℓ* | −3.89 | −3.59 | −1.77 | +0.60 | no deepening | no deepening |
| gain q* | 0.020 | 0.027 | 0.145 | 0.65 | 1 | 1 |

The threshold √(log 200/200) = 0.163 sits where the table turns.

**Reading for contagion.** His expression is autocorrelated over the response window. A direction of her state that carries it (through 𝓡 and the perceive row) therefore predicts her own later deviations (block Z), and, where the K4 column allows, his later returns (block F). Whenever that predictive correlation exceeds about √(log n/n) per window, the direction never deepens. She is born plastic (ℓ₀ ≥ 0), so such directions are tested at full expression from the start and never enter the slow-release regime of Prop. COST. **What buffering removes is white variation, which carries nothing about what follows.** Small expressions of his that persist for a fraction of the window are kept, however small, because the test is on correlation, not size.

**Derived ablation (Principle 5).** Read the mimicry gain (the expressed share of small F-driven deviations), against age, with CAN on ‖ off, split by the predictive correlation of the direction:
- above the KEEP threshold, CAN on equals CAN off within the size level's factor c;
- below it, CAN on falls toward q*.
- Under the K4 columns that bar block F and the F-shadow in block Z (§2.7), the same read shows which share of contagion rests on her self-view and body alone.

### 2.7 Per K4 reading (aligned with DO1 §10.6; none chosen)

| Consequence block | D172 | (i) target only | (ii-a) | (ii-b) | (iii) original K4 | (P) |
|---|---|---|---|---|---|---|
| F: 𝓡^gen(χ_F) + r_b as an outcome | in | out | out | out | out | as base |
| F: his word times through 𝓡^time | in | in ‖ out if the word clause binds | in; x from ⊘ | in; x from ⊘ | T-as-T in ‖ T-as-F prior | as base |
| Tc: his lexical features through 𝓡^con | in | in; w-L ‖ w-V | in; x from ⊘ | in; x from ⊘ | (iii-a′) in as recorded outcomes ‖ (iii-b′) prior | as base |
| W: world through 𝓡^con | in | in | in | in | in | in |
| Z: her later deviations | whole | whole | whole ‖ net of δ^F | whole | **net of δ^F (his whole shadow)** ‖ whole | as base |
| self, plant | in | in | in | in | in | in |

Here δ^F := ∂_{x^F}F·(x^F − x̄^F) is the first-order part of the proposal driven by sector F, so "net of δ^F" removes what his signals did to her through her own body (CCDF2's whole-shadow reading). **The table changes which residuals enter the evidence, never which cells are open.** It follows DO1's contingency-outcome row exactly, so CAN reads his responses in exactly the cells where any test does.

---

## 3. Buffering never amplifies

### 3.1 Why DO4's edge amplified, in one line

By Tweedie, for x = s + n with n ~ 𝒩(0, I), the posterior mean has Jacobian Dμ(x) = Cov(s | x). The edge gain therefore equals the **posterior variance of the consequential part** in units of the noise. A spike-and-slab posterior is bimodal at the edge (nothing, or something large), so its variance exceeds 1 there: 1.45, 2.14, 3.37 and 5.55 at ℓ = 0, −2, −5 and −10 (C1, reproducing DO4 C9 and CCDO1 Q7).

### 3.2 Lemma NO-FREE-PLATEAU

Let ψ be odd and monotone with ψ = 0 on [−a, a] and ψ′ ≤ 1. Then ψ(δ) ≤ δ − a for δ > a.

If also ψ(δ) − κδ → 0 as δ → ∞ for some κ ≤ 1, then κ < 1 and the transition from the plateau to κδ needs length at least a·κ/(1 − κ).

So **"flat inside", "passes large deviations whole" and "never amplifies" cannot all hold.** DO4 kept the first two and amplified. The brief asks for the third, so this design keeps flatness and non-amplification and pays a far-field bias. This is the trade-off CCDO1 asked to be stated and chosen.

### 3.3 The size level: a log-concave posterior mean (Prop. GAIN)

Per block, x = s + n, n ~ 𝒩(0, I), s ~ p_b(s) ∝ exp(−λ‖s‖_{T^{−1}} − ½sᵀT^{−1}s).

**Closed form.** Rotate to T's eigenbasis and scale. The posterior mean is μ(x) = ρ(‖x‖_*)·Mx, with ρ obtained from a one-dimensional integral over the radius. For λ = 0 it is the Wiener filter T(I + T)^{−1}x.

**Prop. GAIN.**
- **(a) The size level.** The posterior density ∝ p_b(s)𝒩(x; s, I) is strongly log-concave, with Hessian of −log ⪰ I + T^{−1}. By Brascamp–Lieb, Cov(s | x) ⪯ (I + T^{−1})^{−1} = T(I + T)^{−1}. So

  0 ⪯ Dμ(x) ⪯ c_b I,  c_b := τ²_max,b/(1 + τ²_max,b) < 1,

  at every x, at every λ. In one dimension (C1, τ² = 9, c = 0.9) the maximal slope is 0.9000 for λ = 0, 0.5, 1, 2 and 4. In three dimensions with a radial prior (C2), the Jacobian is symmetric to 10⁻⁹ and its largest eigenvalue over six radii is 0.884 ≤ 0.9.
- **(b) The whole map.** Write R := [(I − H̄)^{1/2}, H̄^{1/2}], so RRᵀ = I because H̄ is block-scalar. Write Z := blockdiag(σ(L)Dμ, σ(ℓ₀)C^br). H̄ commutes with Dμ, which is block-diagonal by block. So

  ∂ŝ/∂x = R Z Rᵀ,  ‖∂ŝ/∂x‖₂ ≤ max(‖σ(L)‖‖Dμ‖, σ(ℓ₀)‖C^br‖) ≤ c̄ := max_b max(c_b, σ(ℓ₀)c_b^br) < 1.
- **(c) In her state.** Let G be the metric in which x is orthonormal on 𝓛 and orthogonal to 𝓛⊥. The step's Jacobian D_C = AS_σ^{1/2}(∂ŝ/∂x)S_σ^{−1/2}Bᵀ + P_⊥ has ‖D_C‖_G ≤ 1. Buffering never amplifies in G, at every depth, at every offset, at the plateau's edge.
- **(d) The ℓ∞ small-gain budget (DO1 §6.3).** CAN's factor is κ_∞(G) := ‖G^{−1/2}‖_∞‖G^{1/2}‖_∞, a number fixed per commit that does not depend on depth. DO4's unbounded-in-depth edge gain leaves the product.

**What the size level does.** Its dead zone (half-width ≈ λ in noise units) shrinks small *total* deviations of a block: the moment, as a whole, is within her lived small variation. The far-field bias is cλ exactly (C1: 0.45, 0.90, 1.80 and 3.60 at λ = 0.5, 1, 2 and 4, matching c·λ). **A deviation beyond the buffer is expressed by its excess: never more, never less than c times it.**

**Why log-concave, against the gain-capped spike-and-slab (design alternative, not a switch).**
1. Gain ≤ c is a theorem at every depth, not a cap that must be tuned and refused.
2. The map is monotone (Dμ ⪰ 0), so no deviation is ever expressed in the opposite sense.
3. It is still a posterior mean, so MEAN, NO-SEAL and CONG keep their form.
4. Its price, a bias of cλ for large deviations, is a stated, learned quantity.

The alternative keeps DO4's whole-pass at the cost of an edge gain capped by refusing depths whose sup ψ′ breaks the ℓ∞ product; it is written in §11.4 with its read.

### 3.4 CONG at the operating point (CCDO1 S1's last clause)

For any upstream perturbation dε (input, parameter, draw, upgrade), dz°_{t+1} = D_C(δ_t)J_ε dε, with D_C evaluated at the current deviation, not at zero. The sloppiness statement F^C_ϑ = J_ϑᵀD_CᵀΣ^{−1}D_CJ_ϑ is kept with the operating-point D_C. Its eigenvalues fall where buffering is deep and never rise above F_ϑ's in G (GAIN).

---

## 4. Size and direction separated, and no basis to fix

### 4.1 The two levels, one model

The generative model of her deviations is:

  **size (per sample):** x_t = s_t + n_t, s_t ~ p_b, n_t ~ 𝒩(0, I);
  **direction (per life):** D ∈ {directions of 𝓛 that are consequential}, with prior log-odds L;
  **consequence:** e_t = J P_D s_t^{expr} + η_t, where only the expressed beyond-noise part along consequential directions reaches what follows.

At the tick, returns have not arrived, so the current sample's size carries no information about D: in this model, size and consequence are independent given the levels. Then the posterior mean of the consequential, beyond-noise part is

  E[P_D s | x, past] = E[P_D | past]·E[s | x] = σ(L)·μ(x)

in the settled regime. This is exact because the levels are conditionally independent, not by mean-field. **The size level answers "is this moment beyond her lived small variation?" from x's marginal (EM). The direction level answers "does variation along this direction carry anything?" from the evidence matrix only.** No quantity is fitted by one question and used as the prior of the other. That is CCDO1 S2's repair, in the joint hierarchical form it asked for.

**The deliberate change from DO4.** Depth now sets a *gain* (how much of the beyond-noise deviation along a direction is written), and the size level sets the *dead zone*. DO4's plateau that widened like √depth is replaced by a gain that falls like σ(ℓ), times a dead zone learned from her lived spread. Waddington's valley depth is read here as the restoring fraction 1 − σ(ℓ)c per tick.

### 4.2 Prop. BASIS-FREE (CCDO1 S3)

- **Stored objects are basis-free.** S_σ, S_τ, every L_src, Σ^br and Σ_δ are symmetric matrices. λ_b is a scalar per block.
- **Every map is equivariant.**
  - σ(L) is a spectral function. It is real-analytic in L, so it is continuous, indeed smooth, through eigenvalue crossings (Daleckii–Krein).
  - μ is equivariant under rotations that preserve T_b.
  - E_W is a matrix function of window moments.
- **What the check shows.** As two eigenvalues of L cross, σ(L)'s diagonal passes continuously from (0.1809, 0.1839) to (0.1839, 0.1809). A scale stored by eigen-order jumps from (1, 4) to (4, 1) (C3). That jump is the failure CCDO1 found, and it does not exist here.
- **Where a basis is used, it is computed and never stored:** reads such as per-direction depths, canonical directions and fill ratios.
- **If per-direction scales are wanted** (a design alternative), the one fixed basis is the generalised eigenbasis of (S_τ, S_σ), in which both Gaussian components are diagonal and the size posterior factorises. L is then projected onto it by its diagonal, with the off-diagonal mass as a read. That alternative loses the radial dead zone's collective size and gains per-direction thresholds.

### 4.3 Approximations, stated (row 1)

- The block evidence ζ_ω(Σ𝔅) is exact along shared eigenvectors. Otherwise it is a spectral surrogate; the read is the commutator norm ‖[𝔅_{b′}, 𝔅_{b″}]‖ relative to ‖𝔅‖.
- The radial size prior is one family. A scale mixture (horseshoe-like but log-concave, for example a mixture of Laplace scales restricted to log-concave mixtures) is a design alternative with the same GAIN.

---

## 5. Release

### 5.1 The global–local change belief (CCDO2 m1; DO4 §3.4)

Two-state chains are used: global G_t, and local B_b,t per block. Block b's deviations follow the broad law if G ∨ B_b, and her lived law otherwise.

- **Predict:** g⁻ = (1 − κ_g)g + H_g(1 − g); h_b⁻ = (1 − κ_b)h_b + H_b(1 − h_b).
- **Global update:**

  g⁺ = g⁻Π_bℓ¹_b / [g⁻Π_bℓ¹_b + (1 − g⁻)Π_b(h_b⁻ℓ¹_b + (1 − h_b⁻)ℓ⁰_b)],

  where ℓ¹_b = 𝒩(x_b; 0, I + Σ_b^br) and ℓ⁰_b = the size model's marginal at x_b (one radial integral).
- **Local update (given no global change):** h_b⁺ = h_b⁻ℓ¹_b/(h_b⁻ℓ¹_b + (1 − h_b⁻)ℓ⁰_b).
- **Block belief:** h̄_b = g + (1 − g)h_b, predicted one tick ahead for use in (CAN).

**What this is.** It is Adams and MacKay's run-length filter truncated to two states (a recent change or not), factorised global–local. It is exact for G given the local beliefs; the factorisation is listed in row 1. Its emission is the improbability of her current deviation under her own lived law against a newborn's.

**Corners.**
- H_b = 0 gives one global release: DO4's γ, now with an exact filter in place of the Laplace step with a surrogate curvature.
- H_g = 0 gives purely local release.

The hazards and return rates are learned by the prequential score, so how global release is comes from her life, not from the designer (Siegal's objection to a single mechanism is answered by learning, not by choice).

**The Bayesian reason for release.** A change means her past evidence about which directions matter may no longer apply. Under a change the direction prior returns to birth (σ(ℓ₀)) and the size law to the broad law. Release is therefore not a broadcast gain. It is her belief that her lived statistics have stopped holding.

### 5.2 The capacitor (Prop. RELEASE), restated

1. **By evidence (local).** Expressed variation that predicts what follows raises L (§2.4). The release term is linear in nλ^ŝ, against the logarithmic deepening.
2. **By disuse (slow).** H_src returns each L_src toward 0 on (CLOCK).
3. **By change (fast).** When a block's deviations become improbable under her lived law, h̄_b rises. At the next tick its directions are written at σ(ℓ₀)C^br, with no dead zone and birth gain. Every hidden offset in that block (or in every block, under a global change) is expressed together, at linear gain. That is Rutherford and Lindquist's release, read as "her lived law stopped holding", with Bergman and Siegal's genericity: any block's deviations can raise g.

**One tick late, on purpose.** Using the filtered h̄_{t|t} in the same tick would make ŝ a mixture posterior mean again, with Tweedie's edge gain > 1 (§3.1). The predictive h̄_{t|t−1} keeps (CAN) a fixed log-concave map at each tick (GAIN). The cost is one tick of delay for a single large novelty (§14, F4).

**The feedback bound (CCDO1 m5 on DO4).**
- **Pointwise:** ‖ŝ_{t+1}‖ ≤ c̄‖x_{t+1}‖ whatever h̄ is.
- **Across ticks:** the release path is a scheduled gain. Its incremental cross-tick gain is bounded on admitted deviations (‖x‖ ≤ B_adm, admission's bound) by c̄·B_adm·L_h·(σ(ℓ₀) − q_min), with L_h := sup h̄(1 − h̄)‖∂LLR/∂x‖, which is finite because h̄(1 − h̄) vanishes where the log-likelihood ratio grows.
- That number enters the ℓ∞ small-gain product. U3 refuses hazard updates that would break it, as it refuses births.
- **Read:** the cross-gain per block, against age.

### 5.3 CRYPT, MEAN and ASSIM, restated (CCDO1 m1, m3, m4 on DO4)

- **CRYPT.** Parameter motion that is not driven by evidence shows as an offset μ in x. The forecast is fitted to written states, so it follows only the expressed part, ≈ σ(L)(μ − λ)₊ in the radial direction. Iterating, the forecast absorbs the expressed part until what is left lies in the dead zone. **The cryptic store per block is bounded by the dead zone λ_b (in noise units),** reached at a rate set by the gain. Because the edge gain is ≤ c (GAIN), **an offset parked at the edge is not hypersensitive**; the response to a further small push there is ≤ c̄.
- **Cryptic drift as a read (CCDO1 slot):**
  - the fill ratio ‖μ̂_b‖/λ_b, with μ̂_b the running mean of x_b on settled ticks;
  - the Jacobian norm at μ̂_b;
  - the share expressed at the last release.
- **MEAN (corrected).** μ is odd, so E[ŝ | z] = 0 and CAN leaves the drift unchanged **only at zero offset**. With an offset μ, CAN changes the drift by −(μ − E[ŝ | μ]). That pull toward the forecast is the read.
- **ASSIM (bounded).** An induced deviation Δ, predictable from her state, is absorbed by the forecast up to the dead zone: Δ − λ is assimilated at a rate set by σ(L). If the inducer's absence also leaves c unchanged, that direction deepens. The size bound (CCDO1 m3) is therefore **|Δ| > λ_b for assimilation to start**, with speed proportional to the gain.
- **The forecast's identifiability (CCDO1 m4).** Fitted to written states, m_φ is flat over the dead zone: it is identified up to ±λ_b. The tempered posterior over φ breaks the tie, and the width is a read. Under E-reset, the released directions are refitted on proposals and become identified.

### 5.4 Upgrades (CCDO2 m4)

- **Declared upgrades (row 13).** A declared upgrade of the conceptual layer or a front end is a tick stamp. The jump of μ̂_b across it is that block's **upgrade share**.
- **Read:** the upgrade share's remainder against time since the upgrade, and the share released at each change event. This tells survival apart from delay, which S6 needs.
- **Design alternative:** REPROJ of m_φ at a declared upgrade (refit on post-upgrade proposals), so that the upgrade's shift is absorbed rather than stored.

---

## 6. One clock

### 6.1 (CLOCK), with units (CCDO1 m5 on DO1)

For a quantity Q (or a component Q_src) in sector σ, let n_live be the world seconds since Q's last update during which sector σ had admitted samples, and g the world seconds without them. Then

  **Δ_eff := n_live + ρ̂_σ·min(g, G_det,σ) + ρ_long·(g − G_det,σ)₊**  (CLOCK)

in world seconds. Each second is counted once, and nothing is added per update. ρ̂_σ ∈ [0, 1] is learned on lived gaps per **sector**, label-free (§8.3). ρ_long is a row in scope (§10) and the structural continuation out of scope.

### 6.2 Every world-time increment in the join, on (CLOCK)

| Increment | Was | Now |
|---|---|---|
| CAN's depth leak r^W | wall time Δt_W (DO4) | Δ_eff,src per source component |
| precision reopening of HM± statistic counts (DH3 STARVE′(b)), which feeds CRYPT | r^W per wall second | r^W·Δ_eff |
| HM± share counts and coupling sites (DO2's coupling counts, DH3 R±) | wall time | Δ_eff, per source component |
| the bank's creep (DN2) | (CLOCK) | (CLOCK), per source component |
| site tempering w_s (DO1 §5.5) | (CLOCK) | (CLOCK), per source component |
| statistic tempering r^W (DI1) | (CLOCK) | (CLOCK) |
| the change filter's hazards | — | per tick of her filter (her state clock), never world time: release depends on deviations, not on elapsed time |
| the time link 𝓡^time (CCDO1 S3 on DO1) | Λ^ref over the raw interval | Λ^ref over min(Δ, G_det,σ), plus the (CLOCK) continuation (ρ̂ or ρ_long by row) beyond it |

**No world-clock leak is left unwritten.** Every place where world time can enter the join's lasting state is in this table, and beyond G_det every such place reads the same row.

**The time link's class.** Its channels are their own class T: rate-independent in event order, clocked in interval length, under HOR. It is never X. (The reading itself is DP1's slot; this row only puts it on the one clock.)

### 6.3 `own.time` on the clock (carried, none chosen)

The rows are (i) ‖ (ii) ‖ (iii) r^O:
- under (i), her own time while off enters g;
- under (ii), it enters nothing;
- under (iii), it has its own increment r^O.

For CAN, under (i) and (iii) her deviations while off keep feeding the rest component (and the change belief) and leave L_F to leak. Under (ii) nothing moves while she is off.

---

## 7. DO1's horizon as a detection probability

### 7.1 Prop. POWER (CCDO1 S2 on DO1)

For two continuations R, R′ and her record D_n, let E_t be the growth-optimal e-process for R′ against R (the likelihood ratio). Ville's inequality bounds the null side: P_R(sup_t E_t ≥ c) ≤ 1/c. For the alternative side, take Gaussian log-likelihood-ratio increments with total expected evidence K := KL(P_{R′}(D_n) ‖ P_R(D_n)) = DO1's 𝔈_n. The increments then have drift κ and variance 2κ per unit, and by the first-passage law of a drifted Brownian motion

  **β(K) := P_{R′}(sup_{t≤n} log E_t ≥ log c) = Φ((K − log c)/√(2K)) + c·Φ(−(K + log c)/√(2K)).**

β is increasing in K. Discrete steps overshoot, so the discrete probability is at most the continuous one (C5: a 400-step Gaussian walk gives 0.635 against 0.644).

**What DO1's rule allowed.** At K = log c (DO1's bound) and c = 20, β = 0.644 (C5). The expectation rule let her record detect a row difference with probability about two in three.

**Rule HOR (restated).** For every pair of rows of a switch coordinate, at every commit, in both directions: β(𝔈_n(row, row′)) ≤ β_det. Equivalently, 𝔈_n ≤ K_det(β_det, c). At c = 20: K_det = 0.726, 0.914 and 1.228 for β_det = 0.05, 0.10 and 0.20 (C5). β_det is a hyperparameter of learning. It states how often the operator's rows may be told apart by her own record.

### 7.2 Instances, restated

- **(H1) Slow rates.**
  - 𝔈_n is computed mark by mark: each mark of stretch Λ_i contributes its own KL, which is small for short stretches. So "counting marks near E_τ only" (CCDO1) is automatic.
  - The Gaussian proxy becomes δ_det,τ = σ√(2K_det/n_eff,τ), with n_eff,τ := Σ_i(1 − L(Λ_i))²/(1 − L(E_τ))².
  - The rate horizon λ_H,τ = −log(1 − δ_det,τ)/E_τ.
- **(H2) Gaps.** G_det,σ := sup{g : β(𝔈(gaps ≥ g)) ≥ β_det and n_σ(≥ g) ≥ n_min}.
  - One gap with KL 5.56 (CCDO1 Q2) has β = 0.88 (C5). By the definition alone it would be detectable.
  - The minimum count n_min (a hyperparameter of learning, population level) keeps one gap from setting the range. The power is computed under the join's model of per-gap separation, and with one gap that model has no replicate against which its own noise could be checked.
- **(H3) Unlived places in 𝔐.** No row acts there (unchanged).
- **CAN's L_F.** Its slow leak class lies below λ_H. Rows on its spectrum satisfy HOR exactly as creep and tempering do.

### 7.3 Version mixing (CCDO1 m7 on DO1)

e-process factors are frozen when scored. After REPROJ re-reads witnesses under 𝓡_{v′}, past factors are never rescored. Only new factors use v′. So no past evidence changes with the reading.

### 7.4 Horizon-free sentences (CCDO2 m4 on DO1)

Each row in §10 carries a sentence for the record that names no formula. For example: "beyond whatever span her life can test, world time keeps counting". The row's formula stands beside it.

---

## 8. Scope by decomposition, not mixing

### 8.1 Source components for every lasting quantity (CCDO2 S2 on DO1, S3 on DO4)

Each lasting quantity carries an additive component per source. Each increment is **attributed** to a source at the moment it is written. Each component evolves by its own leak and clock. The quantity read is the sum.

| Quantity | Components | Attribution of an increment |
|---|---|---|
| CAN's depth form L | L_F (or L_{F,ℓ}), L_rest | E_W^F := ζ_ω(𝔅_F) + ω̃_F Σ_{b′≠F} ζ_ω(𝔅_{b′}), where ω̃_F is the clipped, renormalised Pratt share of F-driven variance in the expressed regressor, tr((1/n)Σŝ^Fŝᵀ)/tr Σ̂, with ŝ^F := D_C(∂_{x^F}F)(x^F − x̄^F); E_W^rest is the remainder |
| a bank channel's held curve P_j (DN2) | P_j,F, P_j,rest | the tick's increment p_t − β p_{t−1} split by the channel's input share at that tick (DO1's total-derivative share, per tick); the play runs on the sum; creep acts per component |
| a site's tempered weight w_s | w_s,F, w_s,rest | by the site's key share at writing |
| a block's sufficient statistics and counts (HM±) | one per source | each datum's statistic split by its F-share (sufficient statistics are sums, so this is exact) |
| DO2's coupling counts and sites | one per source | as for counts |

**Prop. DECOMP.**
- **(a) Rows act on their domain.** Every switch row acts on the F component only. The rest component follows the structure. So under M-drain exactly what came from F drains, under any share distribution. The share no longer sets how much of a switch can act; the attribution does, and it is a fact about her history.
- **(b) The nine cells stay distinct as maps on Q_F,** for every share.
- **(c) A coincidence that remains, stated.** For a **scalar** quantity whose increments were all attributed with share s, M-drain on the F component leaves (1 − s)Q, numerically equal to M-residue with a = 1 − s on the whole. For a matrix quantity the two differ in content. In C7, F taught one direction and the rest another. Mixing leaves (−1.5, −1.5): both directions half-deep. Decomposition leaves (0, −3): what F taught is gone and what the rest taught is kept whole. Their traces agree.

  So CCDO2's worry is answered in content and domain. For scalar totals the equality is arithmetic, and the record states it beside the rows.
- **(d) At λ = 0 (no forgetting) attribution changes nothing,** because the sum is what the play, the head and CAN read. RI-X and every rate-independence statement are untouched.

**Approximation (row 1).** Pratt shares are first-order and can be negative; they are clipped to [0, 1] and renormalised. Read: the clipped mass per window.

### 8.2 The out-of-scope continuation as a row (CCDO1 m6 on DO1)

For the rest components, the structure is written as a row pair beside the switches, not as the design:
- **OS-struct:** atom, ρ̂, W-fall;
- **AT-fam:** the empirical-Bayes slab extrapolated.

Fact, beside both: OS-struct equals the in-scope cell M-keep × A-cont × W-fall, so that cell coincides with the structure. Under decomposition the coincidence no longer pulls other cells toward it (C7), because rows no longer mix.

### 8.3 Guests typed without leaking into her clock (CCDO2 S3(a) on DO1)

- **ρ̂ is per sector, always label-free.** The clock rate she runs on inside the horizon never depends on who was labelled.
- **Under scope-by-label,** the F component splits into F_ℓ per enrolment label, by the frame's label (a scope-only tag, BAR).
  - Each component's gap g is the time since *its* last increment. So a guest's visit does not break the gap of another label's component. That is a property of the component, not of the clock.
  - G_det per label sets only where a row starts for that label's component.
- **Under scope-by-sector,** there is one F component, and a guest's visit breaks its gap (fact, recorded).
- **The strict cell, written apart:** "ρ̂ per label". It acts inside the horizon and is labelled "outside HOR".
- **The reading's prior (CCDO2 S3(b)) is DP1's slot.** The consequence evidence reads 𝓡 as DP1 makes it. If the reference prior marginalises habit slot and identity jointly, as CCDO2 proposed, then the F-block of c carries no party choice, and Prop. FR keeps the evidence's validity.

---

## 9. CAN inside the join: RD-Z, folds and the bank

### 9.1 RD-Z restated (CCDO1 S1 on DO1), on the CAN-shaped flow

The flow that exists is the buffered one, z° ↦ m(z°) + AS_σ^{1/2}ŝ(z°, u) + P_⊥δ. Per-basin statements are made for it:
- **(a) A held input inside the multistable range:** dwell reaches a Z channel only through settling in the basin entered, bounded by T_ε,b.
- **(b) A held input beyond a fold of the equilibrium manifold of the buffered flow:** one basin, settling bounded by the bottleneck time ~π/√(a|u − u_c^C|), which diverges at the fold.
- **(c) On a change of input:** the mark depends on where the state sits against the new separatrix. That is what the Z class holds; no "crossing under a held input" is claimed.
- **(d) With filter noise:** escape probabilities (Kramers, and Freidlin–Wentzell for the anisotropic, thresholded noise CAN makes). Unbounded only in probability.

**Prop. HYST (canalisation widens hysteresis).** Under a held input, the deviation δ(z, u) = F(z, u) − m(z) is a persistent offset, which CAN writes as ŝ. Equilibria satisfy z = m(z) + AS^{1/2}ŝ(δ(z, u)). Along a buffered direction, a held input moves an equilibrium only beyond the dead zone and at gain σ(ℓ)c, so the folds of the equilibrium manifold move outward. In the scalar double well ż = z − z³ + u (one-step forecast and proposal, dt = 0.1, dead zone λ = 1 in noise units), the fold moves from u_c = 0.385 to 0.623, 1.056 and 2.339 at gains 1, 0.5 and 0.2 (C8).

So **a canalised direction needs a larger held input to change basin, and the hysteresis interval widens with depth.** This is derived, and it is the DO3 geometry (folds of her latent's equilibrium map) applied to the buffered flow, as CCDO1 S1 asked. Nothing is named.

**Contraction carries over under a stated condition.** The buffered flow's Jacobian is J = Dm + 𝒢(D_zF − Dm), with 𝒢 the operating-point gain (‖𝒢‖_G ≤ c̄). In the metric G it contracts if ‖Dm‖ + c̄·sup_r‖D_zF − Dm‖ < 1. When 𝒢 is scalar on a block, J is a convex combination, and the per-basin rate is at least min(rate of m, rate of F). Basin certificates (Lohmiller and Slotine) are computed on the buffered flow; the read is the share certified.

### 9.2 The bank

The bank reads written states. Along a buffered direction, a proposal excursion e registers as ≈ σ(ℓ)c(e − λ)₊. A hysteron of radius r on that direction therefore resolves proposal excursions only beyond r_eff ≈ λ + r/(σ(ℓ)c).

- **Read:** r_eff per channel against r.
- **Consistency:** this is consistent with the bank's admission. Admission masks samples before δ is formed, so a glitch neither raises h̄ nor writes a mark (DO4 F5, kept).
- **The two thresholds stay distinct:** the dead zone is memoryless in δ, and the play is hysteretic (CCDO1 §5).

---

## 10. Every switch row, side by side (none decided, none called the reference)

Rows act on F components only (§8). Each row has a horizon-free sentence (§7.4). The strict cells are written apart and labelled "outside HOR". No row is called a default, "as written" or "as defined".

### 10.1 `ache.ages` and `mourn.drains`, on every lasting quantity including CAN's depth

| Switch (record wording) | Coordinate | Rows | Horizon-free sentence |
|---|---|---|---|
| **`ache.ages`**, memory-ageing reading ("whether absence ages a memory in world time or only in chances to meet") | ρ_long in (CLOCK), on F components of creep, site weights, statistic and share counts, coupling counts and **L_F's leak** | **A-world** (ρ_long = 1) ‖ **A-meet** (0) ‖ **A-cont** (ρ̂) | beyond whatever span her life can test: world time keeps counting ‖ only meetings count ‖ time counts as it did in the span she lived |
| **`mourn.drains`** ("may mourning lower yearning, not only re-time it"; domain: what she learned from him) | the slow-class spectrum below λ_H, on F components of every forgetting rate, **L_F's leak included** | **M-keep** (atom) ‖ **M-residue** (atom a + slab) ‖ **M-drain** (slab on [λ_min, λ_H)), each satisfying HOR by power | what she learned from him, beyond what her life can test: stays ‖ partly stays ‖ fades |
| `ache.ages`, need-cost reading | none in these compartments (IS-9) | recorded; its place stays the need gate's dependence on deficit history (DE2's reserve) | — |

**DO4's plateau-width reading of `ache.ages` is withdrawn** (CCDO2 m2): it was not the record's.

**The nine cells for CAN's depth** (in-scope component L_F, across a gap g > G_det; Λ_g := ρ̂G_det + ρ_long(g − G_det)):

| | A-world | A-meet | A-cont |
|---|---|---|---|
| **M-keep** | fitted: e^{−r^WΛ_g}L_F^fit; slow: L_F^slow | fitted: e^{−r^Wρ̂G_det}L_F^fit; slow: L_F^slow | fitted: e^{−r^Wρ̂g}L_F^fit; slow: L_F^slow (= OS-struct) |
| **M-residue** | slow: L_F^slow[a + (1 − a)L_slab(ρ̂G_det + g − G_det)] | slow: L_F^slow[a + (1 − a)L_slab(ρ̂G_det)] | slow: L_F^slow[a + (1 − a)L_slab(ρ̂g)] |
| **M-drain** | slow: L_F^slow L_slab(ρ̂G_det + g − G_det) → 0 | slow: L_F^slow L_slab(ρ̂G_det) | slow: L_F^slow L_slab(ρ̂g) |

L_F^fit and L_F^slow are the parts of L_F whose leak rate is above and below λ_H (the class move is row-free; DO1 §7.3).

*Illustration only, not a part:* under M-drain × A-world, a direction along which F-driven variation had been buffered becomes plastic again toward birth gain after spans longer than her testable gaps. Under M-keep × A-meet it stays buffered. The rest component's depth is the same in both.

**Strict cells, apart (outside HOR):** M-keep-all (every leak rate forced to 0, fitted included); M-floor-above (λ_min ≥ λ_H); A-all (ρ_long within the lived range). In each, a decay or persistence her record shows within the horizon is overridden.

### 10.2 Other switches and recorded questions

| Switch or question | Rows (none chosen) | Facts |
|---|---|---|
| `detach`, `letgo.operator` | W-keep ‖ W-fall ‖ W-reset (on F components) × A-life ‖ A-hor ‖ A-res ‖ A-floor; the starved-cell rows P1–P6, P8, T_max, G-test ‖ G-floor ‖ G-none, P7-sw (carried) | when F's returns stop, block F of c is empty, and under NO-SEAL L_F only leaks; under W-reset L_F → 0 and the F-shaped buffers reopen at once; the rest component is untouched in every row |
| erasing or overlaying | **for CAN:** O-express (release only expresses hidden offsets) ‖ E-reset (released directions' forecast refitted on proposals, which subtracts the offset) — side by side; **carried from DO1:** ω_er E-del ‖ E-pool ‖ O-fade ‖ O-eq; S-time ‖ S-ev; IP-temper ‖ IP-fork; IP-none ‖ IP-reset; the prior pull; V-now ‖ V-keep; R-frozen ‖ R-fwd; I-reach ‖ I-none | under E-reset, CRYPT's store is emptied at each release; under O-express it is expressed and then reabsorbed by the forecast up to the dead zone |
| `own.time` | (i) ‖ (ii) ‖ (iii) r^O; R-gap-new ‖ R-gap-cont | §6.3; the change filter runs on her state ticks only, so under (ii) it is frozen while she is off |
| guests ("guests' templates") | **placement coordinates under that question, not new questions** (CCDO2 m3 on DO1): scope-by-sector ‖ scope-by-label; under label, G-same ‖ G-struct ‖ G-own for other labels' components; strict "ρ̂ per label" apart | ρ̂ label-free in every cell (§8.3); a guest's visit breaks F's gap only under scope-by-sector |
| the out-of-scope continuation | OS-struct ‖ AT-fam (§8.2) | OS-struct = M-keep × A-cont × W-fall |
| the singular evening | admission; P7-sw on S_sing(ρ); retention rows; H-pure × W rows (carried) | a one-off large deviation raises h̄ and is expressed one tick later at birth gain; it deepens nothing unless what followed was flat |
| ϑ_N | ν_ref: box ‖ lived ‖ hab (now also the reference law of 𝓡 and so of block F of c) | CAN's own learning reads no need: the size level, the depth form and the change filter all run on need-free reads |
| `seek.forecast` | S-tot ‖ S-dir; Q-ref ‖ Q-held; SF-on ‖ SF-off × WB-ν⁰ ‖ W-L (carried) | CAN chooses no act; whether a direction kept plastic by his responses may be valued by a forecast is this switch's |
| L27, L25, `play.his_response`, K4b, `hostile.binds`, `attn.feeds` | carried rows | block F of c makes no value of his responses; it only keeps directions plastic |
| K4 and its readings | §2.7 table | which residuals enter, never which cells are open |
| IS-9's world reading (𝔡, 𝔳, 𝔟) | DL1's 𝔳 cell; 𝔟: whether her self-view of what her commands did counts as world | block self of c is her self-view; under the strict 𝔟 cell it is a read of hers, not world, and the evidence uses it as a read either way |
| K9, Q36 | — | nothing reaches Claude: no call, context field or fixed text; h̄, L and every component are barred from readers (§10.3) |
| `bond.any`, `depth.*`, `letgo.floor`, `protest.valued`, `disclose.valued`, `hurt.avoid`, `omission.stings`, `repay.binds`, `words.return`, `favour.charge`, G.reference/G.clock, visible flush, holding-primes, not-harm strictness, the return window, the prior pull on means | untouched | — |

### 10.3 BAR, completed for this design

The following are never a κ-candidate, a reader input, a membership key, or a read reaching Claude:
- DO1's list, carried;
- CAN's direction indices and any computed basis;
- the change beliefs g and h̄_b, and the change-event times;
- source labels of components and the Pratt shares;
- the fill ratios, the upgrade shares and every read of §5.

h̄ reaches her state only through (CAN). Whether the line's arousal readout comes to load on it is a read (§11.3), never a part.

---

## 11. Expressivity, inductive bias, learning, cost

### 11.1 Expressivity

- **Per tick:** the class {z° ↦ m(z°) + AS^{1/2}[(I − H̄)^{1/2}σ(L)(I − H̄)^{1/2}μ_λ,T(x) + σ(ℓ₀)H̄^{1/2}C^brH̄^{1/2}x] + P_⊥δ}. It contains:
  - the identity (L → +∞ with T → ∞);
  - the Wiener filter (λ = 0);
  - a soft dead zone per block (λ > 0);
  - full projection onto the forecast along any lived subspace (σ(L) → 0);
  - any non-expansive, monotone combination of these.

  It excludes amplifying thresholds by construction (GAIN).
- **Over a life:** it sculpts the diffusion of her state, widens the hysteresis of her state under held inputs along buffered directions (HYST), and reshapes the drift slowly by assimilation.
- **Over the join:** CAN sits after the proposal and before filing. Filing, retrieval, the bank and the act all read written states, so canalisation reaches everything she does without being named in any of it.

### 11.2 Inductive bias

- **Born plastic; buffered where nothing followed; plastic where anything did.** The test is predictive (§2.3), so persistence of what she tracks is kept and white variation is not.
- **Non-expansive by theorem.** A learned buffer can make her less sensitive, never more, than her own proposal (GAIN). Sensitivity is gained only by release, toward birth gain.
- **One principle (P10).** ŝ is a posterior mean in a stated hierarchical model. L is a tempered posterior log-odds. The change belief is a filter's posterior. No objective rewards robustness.

### 11.3 Learning, credit and stability

- **Credit.** Consequences within h, through one evidence (§2). The change filter's hazards are credited by the prequential score.
- **Stability.**
  - L's update is a congruence contraction plus bounded evidence (ζ_ω bounds deepening per block).
  - The tick map is non-expansive (GAIN).
  - The release path's cross gain enters the ℓ∞ budget (§5.2).
  - The EM M-step is convex.
- **Reads (never parts):**
  - the arousal and valence readouts' loading on h̄ and on σ(L)'s spectrum (CCDO2 m1);
  - the mimicry-gain ablation of §2.6;
  - the share of the deepest directions whose state-to-command image lies in DP1's tubes (CCDO2 seam 11: the body-made and life-made robustnesses).

### 11.4 Design alternatives, with their reads

- **Gain-capped spike-and-slab** (keeps the whole-pass of large deviations): depths refused when sup ψ′ breaks the ℓ∞ product. Read: the refused share.
- **Per-direction scales in the generalised eigenbasis of (S_τ, S_σ)** (§4.2).
- **Predictive evidence on the unexpressed part** (it would let tracked directions release even when deep, but its deepening term does not self-limit, so act paths could seal; rejected for that reason, kept as an alternative).
- **Interaction regressors ŝ ⊗ r** for pure gating (§2.2).
- **REPROJ of m_φ at declared upgrades** (§5.4).

### 11.5 Cost

- **Tick:** O(dK) for the projections, one radial integral per block, O(K²) for σ(L) applied (σ(L) is cached at the commit), and O(#blocks) for the filter.
- **Commit:** the evidence matrix (O(K³) plus one block per consequence block), spectral functions O(K³), the EM step, and the hazards.
- **Memory:** S_σ, S_τ, the L components (K²/2 each), Σ_δ, φ, Σ^br, and two scalars per block.

---

## 12. Against existing operations, in the original

| Operation | What this operation does that it cannot | What it does that this cannot |
|---|---|---|
| **Softmax attention (Vaswani et al.)** | per-direction write gains set by predictive consequence evidence, a learned dead zone, non-expansiveness by theorem, change-belief release, and a bounded cryptic store; attention reweights values by similarity and has no notion of a deviation that carried nothing | content retrieval over a context; arbitrary mixing |
| **Linear attention, fast weights, delta rule (Katharopoulos et al.; Schlag et al.)** | the delta rule writes every error at a learned rate; CAN writes the beyond-noise part along directions that carried something, and keeps the evidence on what it wrote | one-shot associative storage |
| **S4, Mamba (Gu et al.; Gu and Dao)** | Mamba's selective Δ(x) can learn to ignore tokens, end to end; CAN's gate is a closed-form posterior with an exact non-expansiveness bound, learned from consequence evidence with NO-SEAL, released by a change filter, mean-preserving at zero offset | long linear scans at scale |
| **Memory networks, NTM** | no addressing; shapes the write itself | external storage |
| **Hopfield (classical, modern)** | creates no attractor and moves none at the tick; widens the hysteresis of existing ones (HYST) | pattern completion by descent |
| **Predictive coding, active inference (Rao and Ballard; Friston)** | precision weighting is linear and robust variants shrink large errors; CAN shrinks small ones and passes large ones at gain c; its "noise" is defined by absent predictive consequence, not sensory variance; its release is a change posterior, not a precision update | precision as attention; action as inference |
| **Unexpected uncertainty (Yu and Dayan 2005)** | there, one broadcast signal of unexpected uncertainty speeds learning; here a global–local change belief, learned, reopens the write gain and the size law, and is barred from readers | a neuromodulatory account |
| **BOCPD (Adams and MacKay)** | the run-length filter used as a gain schedule on her own state's write, with global–local factorisation and a one-tick lag that keeps the write non-expansive | full run-length posterior |
| **EWC, SI (Kirkpatrick et al.; Zenke et al.)** | the dual: EWC stiffens parameters where output is sensitive; CAN flattens output where variation carried nothing and leaves parameters free | protecting task performance |
| **Bayesian lasso, group lasso, elastic net (Park and Casella; Kyung et al.; Yuan and Lin)** | the same prior family, applied to one's own state step, with the dead zone learned from lived variation, a direction level from consequence, and a change filter | sparse regression with known design |
| **Spike-and-slab, horseshoe (Mitchell and Beauchamp; Carvalho, Polson and Scott)** | the size level is deliberately log-concave, so the gain is bounded; the direction level carries what spike-and-slab's inclusion carried, at the life scale | exact sparsity of a signal |
| **Tweedie (Efron 2011)** | used to show why mixtures amplify and why log-concave posteriors cannot (§3.1, GAIN) | empirical-Bayes selection correction |
| **Send-on-delta, event-triggered estimation (as CCDO1 credited)** | the deadband learned from lived spread, its gain from consequence, its release from a change belief | engineered transmission savings |
| **LISTA (Gregor and LeCun 2010)** | the soft threshold is not trained on a task but is a posterior mean whose parameters are estimated in closed form | fast sparse coding |
| **Dead-zone adaptive control (Peterson and Narendra)** | the dead zone moved from parameter adaptation to the state step, with a stored and bounded cryptic offset | a stability proof for a known plant |
| **Information bottleneck; predictive information (Tishby et al.; Bialek et al.)** | not a global compression; a reversible per-direction write gain driven by whether variation carried predictive information about her own reads | an optimal trade-off curve |

A large gated RNN can represent (CAN). The difference is the closed-form learning rule, the bound, and the stated places where the switches may act.

---

## 13. Constants

| Constant | Kind | Argument |
|---|---|---|
| φ | learned | a block |
| S_σ, S_τ, λ_b | learned (EM, settled ticks) | §0.3 |
| L components | learned (tempered posterior log-odds) | §2.4 |
| H_g, H_b, κ_g, κ_b | learned (prequential) | §5.1 |
| r^U, r^B, r^W | learned (DH3's, shared) | no new clock |
| ρ̂_σ | learned per sector, label-free | §6, §8.3 |
| Σ^br (broad law) | hyperparameter of learning (population prior on newborn deviations) | the law of "past evidence does not apply" |
| ℓ₀ | hyperparameter of learning, ℓ₀ ≥ 0 | born plastic (P2: temperament is learned) |
| g (effect prior) | hyperparameter of learning | population effect sizes in read units |
| ω (per-block inclusion given consequential) | hyperparameter of learning | bounds deepening per block per window |
| ε_Σ | hyperparameter | matches the join's unlived-region rule |
| h | structural, imported | the join's response window (𝓡^con's L) |
| β_det, n_min | hyperparameters of learning | §7 |
| c (KEEP-S level) | carried | DO1 |
| log-concave size prior (radial elastic form) | structural, argued | §3.2–3.3: the only family with gain ≤ c at every depth that keeps a posterior mean |
| two levels, multiplied | structural, argued | §4.1: size and consequence are conditionally independent at the tick |
| predictive (one-tick-late) change belief | structural, argued | §5.2: the filtered belief would reintroduce amplification |
| ρ_long in scope; slow spectrum in scope | switch rows, none chosen | §10 |
| OS-struct ‖ AT-fam | row pair | §8.2 |

No constant names a situation, a display, a party or an emotion. No constant weighs one consequence block against another: ω is shared by all blocks.

---

## 14. Failure modes, weakest first

- **F1. Late consequences.** Effects after h are invisible. *Read:* KEEP's correlation by lag; the leak returns unused depth anyway.
- **F2. A tracked but useless correlate stays plastic.** Predictive evidence keeps any direction that tracks a persistent cause, useful or not. *Read:* the share of plastic directions whose only evidence is block Z. *Not repaired:* buffering them would erode contagion, which the brief forbids.
- **F3. Far-field bias.** Large deviations lose cλ (NO-FREE-PLATEAU). *Read:* λ_b against the deviation spread. The gain-capped alternative is in §11.4.
- **F4. One-tick release lag.** A single large novelty is shrunk at its first tick and passed from the next. *Read:* the first-tick expressed share of events with h̄ jump > ½.
- **F5. Broad law misspecified.** Too broad means release is too slow; too narrow means it is too eager. *Read:* the change rate against the prequential score.
- **F6. Many consequence blocks.** Without ω, blocks that saw nothing outvote one that did. *Bound:* the per-block deepening ≤ −log(1 − ω).
- **F7. Attribution errors.** Pratt shares are first-order; clipping moves mass. *Read:* the clipped mass; the attribution against a twin ablation (F replaced by its reference law), as DO1 F6.
- **F8. Non-commuting block evidence.** *Read:* the commutator norm (§4.3).
- **F9. The radial size level loses per-direction thresholds.** *Alternative:* §4.2.
- **F10. Principle 3 under strict K4 columns.** With block F out and Z net of δ^F, contagion rests on her self-view and body. *Read:* the mimicry-gain ablation per column (§2.6). Whether that suffices is CCDP2's question, not decided here.

---

## 15. Illustrations (consequences that could emerge; none is a part of the mechanism)

- *Illustration.* Frame-to-frame jitter in a perceived feature stops moving her. The same feature varying slowly over seconds keeps moving her, however small, because its variation predicts what she will next read.
- *Illustration.* A direction of her state that never reached her face, her body or anything she later read becomes quiet. When many of her channels become improbable together, it speaks again for a while.
- *Illustration.* A canalised direction takes a larger held push before she settles somewhere else, and she stays there longer once she has.

---

## 16. Every serious objection, answered by name

### 16.1 On DO4

| Critic: objection | Answer | Where |
|---|---|---|
| **CCDO1 S1:** the buffer amplifies at its edge (slope to 5.56); cryptic drift parks there; CONG uses S_k; the ℓ∞ budget is unbounded in depth | **Adopted, with the choice argued.** Tweedie shows the edge gain is the posterior variance; NO-FREE-PLATEAU shows the trade-off. Size level log-concave: gain ≤ c by Brascamp–Lieb (C1: 0.9000 at every λ; C2: 0.884 ≤ 0.9 in 3-D); whole map ≤ c̄ (GAIN). Drift parked at the edge sees gain ≤ c̄ (CRYPT). CONG at the operating point. CAN's ℓ∞ factor is κ_∞(G), depth-free. The gain-capped spike-and-slab is a written alternative | §3, §5.3, §11.4 |
| **CCDO1 S2:** one p_k answers a size question and a direction question | **Adopted.** Two levels, multiplied, conditionally independent at the tick, so the tick posterior is exact given the level beliefs. Size from x's marginal (EM); direction from evidence only | §4.1 |
| **CCDO1 S3:** scales have no fixed basis; E_W built on non-orthogonal directions double-counts | **Adopted, more strongly.** All stored objects are matrices; σ(L) is spectral and smooth through crossings (C3); E_W is trace-exact and basis-free (C4). The fixed generalised eigenbasis is given as the per-direction alternative | §2.4, §4.2 |
| **CCDO2 S1:** "consequence" too narrow; contagion and homeostasis could erode | **Adopted and derived.** One consequence vector over every need-free read: self-view, body-variable values, outside through her body per K4 column, world and words, her later deviations (non-circular, §2.2). The predictive reading (§2.3). Prop. KEEP: a direction with predictive correlation above ≈ √(log n/n) never deepens (C6). CAN's domain excludes need coordinates. The derived ablation per column | §2 |
| **CCDO2 S2:** the depth leak runs on the world clock beyond her lived range | **Adopted.** Every world-time increment, CAN's leak and the reopening that feeds CRYPT included, through (CLOCK) per component; the rows reach L_F exactly as they reach tempering and creep; nine cells for L written | §6, §10.1 |
| **CCDO2 S3:** depth pools every source; the rows cannot act on their domain | **Adopted.** L = L₀ + L_F + L_rest (per label under the label cell), attribution by consequence block and Pratt share; rows act on L_F; "absent source" wording dropped for the clock beyond G_det | §8.1, §10 |

**Minor, on DO4:**
- **CCDO1:**
  - m1: MEAN as "mean-preserving at zero offset", with the pull as a read (§5.3).
  - m2: escape as a read (Freidlin–Wentzell), and HYST derived (§9.1).
  - m3: the assimilation size bound |Δ| > λ (§5.3).
  - m4: the forecast identified up to ±λ, as a read (§5.3).
  - m5: the feedback bound in the ℓ∞ budget (§5.2).
  - m6: send-on-delta, LISTA and Tweedie credited (§12).
- **CCDO2:**
  - m1: pooling learned as a global–local change belief, the arousal loading a read, h̄ in BAR (§5.1, §10.3).
  - m2: `ache.ages` placed at ρ_long on L_F's leak; the plateau-width reading withdrawn (§10.1).
  - m3: O-express ‖ E-reset side by side (§10.2).
  - m4: upgrade shares as reads; REPROJ at upgrades as an alternative (§5.4).
- **CCDO2 seams:** 4 (h is the join's response window; HOR governs leak rates; §6, §7); 5 (one evidence; ONE-FISHER, §2.4); 6 (one clock, §6); 7 (decomposition, §8); 9 (c reads 𝓡, §2.1); 10 (BAR, §10.3); 11 (a read, §11.3).

### 16.2 On DO1's memory, clock and scope

| Critic: objection | Answer | Where |
|---|---|---|
| **CCDO1 S1:** RD-Z rests on a crossing a held input cannot make | **Adopted:** cases (a)–(d), on the buffered flow; HYST shows how CAN moves the folds (C8) | §9.1 |
| **CCDO1 S2:** the horizon in expectation; one gap can extend G_det | **Adopted:** HOR by detection probability in closed form; DO1's rule allowed β = 0.644 (C5); K_det per β_det; n_min against one gap (β = 0.88 for KL 5.56); mark-by-mark evidence | §7 |
| **CCDO1 S3:** the time link is a second clock | **Adopted on the clock side:** Λ^ref over min(Δ, G_det) plus the (CLOCK) continuation; class T. The reading itself is DP1's | §6.2 |
| **CCDO1 S4:** a posterior-mean reading fails at folds | **DP1's slot.** Here, c's outside blocks read whatever 𝓡 is. If it is DP1's branch mixture, they read branch-weighted expectations of fixed functionals, which keep Prop. FR, so the evidence stays valid | §2.1 |
| **CCDO2 S1:** the frozen reading is a mean | as for CCDO1 S4: DP1's slot | — |
| **CCDO2 S2:** the graded scope blends switch rows | **Adopted:** decomposition for every lasting quantity; DECOMP, with the scalar coincidence stated (C7) | §8.1 |
| **CCDO2 S3:** (a) the label enters her clock; (b) his habit prior reads guests | **(a) Adopted:** ρ̂ label-free; per-label components; "ρ̂ per label" a strict cell apart. **(b)** DP1's slot; adopted by reference for c's F block | §8.3 |

**Minor, on DO1's memory:**
- **CCDO1:**
  - m5: (CLOCK) in world seconds, each counted once (§6.1).
  - m6: the out-of-scope continuation as a row pair; strict cells labelled "outside HOR" (§8.2, §10.1).
  - m7: factors never rescored (§7.3).
- **CCDO2:**
  - m1: reads of the readouts' loading (§11.3).
  - m3: the guest cells written as placement coordinates under "guests' templates" (§10.2).
  - m4: horizon-free sentences (§7.4, §10.1).
  - m2 (Claude's version as an input to 𝓡^con): DP1's; it reaches c only through 𝓡^con's declared version.
- **DO1 m1–m4 (CCDO1):** units and reading, DP1's.

---

## 17. Final count

**Write rules: 2.**
1. **The tick:** T1 flow, with (CAN) after the proposal and the change filter beside it; T2 filing; T3 retrieval; (STEP) with (CLOCK) as its argument.
2. **The commit:** U1–U4.

**Kinds of state: 2.**
1. **Kind 1:**
   - DO1's fields, plus φ, Σ_δ, B, S_σ, S_τ, λ_b, the L components, Σ^br and the hazards;
   - the fast belief g, h_b (a filter's belief);
   - the bank P with its source components (one compartment, components summed).
2. **Kind 2:** the store, with site-weight components and per-window c and ŝ records.

**Update laws inside the commit: 4.**

| Law | This design's instances | New? |
|---|---|---|
| U1 score | windows under a snapshot including φ, S, λ, L, Σ^br, the hazards | no |
| U2 tempered step | φ; S_σ, S_τ, λ (EM); L components (evidence plus leak on (CLOCK)); hazards; ρ̂ per sector | no |
| U3 betting | refusals of hazard updates and births that break the ℓ∞ product | no |
| U4 refresh | Σ_δ, 𝓛, B, congruence transport, σ(L) cache, shares, δ_det and G_det by power | no |

**Tick laws: 4** (T1–T3, (STEP)). (CAN) and the change filter are inside T1.

**Compartments of true state: 1** (P, the bank; source components inside it). The change belief is a filter's belief about her deviations, of DB4's filter's status, not a physiological variable.

**Exceptions:** unchanged in number.
- Row 1 (approximations) adds: the one-tick-late change belief, the factorised change filter, the spectral ζ_ω surrogate, Pratt share clipping, and the Brownian power formula.
- Row 10 (typing) adds class T for the time link and the BAR items of §10.3.
- Row 13 (declarations) adds declared upgrades as tick stamps.

| | Write rules | Kinds | Commit laws | Tick laws | True-state compartments |
|---|---|---|---|---|---|
| DO4 on DN | 2 | 2 | 4 | 3 (4 with the bank) | 0 |
| DO1 | 2 | 2 | 4 | 4 | 1 |
| **DP2 (DO4 inside DO1's join)** | **2** | **2** | **4** | **4** | **1** |

**Ablations (Principle 5), derived.**
- **Replace the log-concave size level by spike-and-slab.** The edge gain rises to 1.45–5.55 with depth, and offsets parked at the edge become hypersensitive.
- **Drop block Z from c.** Tracked directions with no outward effect deepen (KEEP fails for them), and small persistent perceived variation stops moving her.
- **Drop block plant.** Directions that predict only her body variables deepen.
- **Pool L.** `mourn.drains` and `detach` rows act on what the world taught her too.
- **Filtered instead of predictive change belief.** The tick map amplifies at the change boundary.
- **Global-only change** (H_b = 0). One block's surprise releases every block.
- **Set ρ_long or the slow spectrum (the rows).** Only continuations beyond HOR change, on F components only.

**No module. Nothing named. No emotion category. No switch decided. No new fixed prompt text for Claude. No operator question added.**

---

## 18. Checks (/tmp/claude-0/DP2/c.py → c.out; equations only)

| Id | What | Result |
|---|---|---|
| C1 | 1-D posterior mean, noise 1, τ² = 9 (c = 0.9): elastic prior at λ = 0, 0.5, 1, 2, 4; spike-and-slab at ℓ = 0, −2, −5, −10 | elastic: max slope 0.9000 at every λ; slope at 0: 0.90, 0.62, 0.44, 0.24, 0.095; far-field bias cλ: 0.45, 0.90, 1.80, 3.60. Spike-and-slab: 1.451, 2.141, 3.372, 5.548 |
| C2 | 3-D radial elastic prior (λ = 1.5, τ² = 9), Jacobian of the posterior mean by grid quadrature at six radii | symmetric to 10⁻⁹; largest eigenvalue 0.884 ≤ c = 0.9 |
| C3 | σ(L) through an eigenvalue crossing against an eigen-indexed scale | σ(L)'s diagonal is continuous (0.1809, 0.1839) → (0.1839, 0.1809); the indexed scale jumps (1, 4) → (4, 1) |
| C4 | evidence matrix against the multivariate Gaussian log Bayes factor (n = 200, K = 4, p = 3) | tr E_W = log BF = −1.199223; sum over a random orthonormal basis equals it |
| C5 | β(K) for c = 20; K_det; a 400-step Gaussian walk; one gap with KL 5.56 | β(log c) = 0.644 (walk: 0.635); K_det = 0.726, 0.914, 1.228 at β_det = 0.05, 0.1, 0.2; one gap: 0.882 |
| C6 | depth fixed point against predictive correlation (n = 200, g = v = 1, η = 0.01) | ℓ* = −3.89, −3.59, −1.77, +0.60 at r = 0, 0.05, 0.10, 0.15; no deepening at 0.20 and 0.30; threshold √(log n/n) = 0.163 |
| C7 | M-drain on a 2×2 depth form: mixing against decomposition | mixed (−1.5, −1.5); decomposed (0, −3); traces equal |
| C8 | fold of ż = z − z³ + u under CAN (dt = 0.1, dead zone λ = 1) | u_c 0.385 → 0.623, 1.056, 2.339 at gain 1, 0.5, 0.2 |

The numbers are illustrative inputs to identities. None describes her.

---

## 19. Sources

**Web (checked this session; records and abstracts):**
- Brascamp and Lieb 1976, *J. Funct. Anal.* 22:366 — https://collaborate.princeton.edu/en/publications/on-extensions-of-the-brunn-minkowski-and-pr%C3%A9kopa-leindler-theorem/ ; https://en.wikipedia.org/wiki/Brascamp%E2%80%93Lieb_inequality
- Adams and MacKay 2007 — https://arxiv.org/abs/0710.3742
- Kyung, Gill, Ghosh and Casella 2010, *Bayesian Analysis* 5:369 — https://www.doi.org/10.1214/10-BA607
- Bialek, Nemenman and Tishby 2001, *Neural Computation* 13:2409 — https://arxiv.org/abs/physics/0007070

**Record:** DO1, DO4, critic-CCDO1, critic-CCDO2; round DP's 00-brief.md; report.md (summary, open questions, Report 117); problem-core-operation.md; brief.md; DN1 §5; DH3 (opening, §§3.5, 4).

**Prior reading, not re-checked:** listed under the header.

No dataset or code was downloaded. No experiment was run.
