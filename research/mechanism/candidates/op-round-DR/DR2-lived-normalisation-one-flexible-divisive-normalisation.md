# DR2: Lived normalisation. Gain, width and buffering as one flexible divisive normalisation by the statistics she has lived

**The core, in one paragraph.** Efficient coding read in its Bayesian form (Schwartz and Simoncelli; Wainwright and Simoncelli; Coen-Cagli, Dayan and Schwartz) says that divisive normalisation is the posterior inference of a hidden scale shared by a pool of signals: each response is its drive times v/(v + σ_k²), with v the pool's inferred scale and σ_k² a semi-saturation term. This design takes that form as the one law that sets every gain, width and buffer in the DQ1 + DQ2 join. **Proposition DN** (§2) shows that DQ2's canalisation, the posterior mean under the group-Laplace analysis prior, *is* a flexible divisive normalisation. The Laplace prior is a Gaussian scale mixture with gamma-mixed scale, so the step along each direction k of a block is x_k·E[v_b/(v_b + q_k²) | x_b]. The **semi-saturation** q_k² is the share of her lived variation along k that is *both lived and found to carry nothing*. The **floor** in whose units everything is measured is her own lived small variation. DQ1's "she reads no finer than she makes" is the same form on the reading side: a posterior mean whose noise floor is her making spread. So one normalisation, with her lived floor as Heeger's constant, covers both ends. Five changes follow from taking the normalisation seriously.
- **(i) Exposure gates the dead zone.** A semi-saturation exists only where she has lived variation beyond her floor (Wiener's share (Λ − 1)₊/Λ). A never-lived direction passes whole, with no span cut-off constant.
- **(ii) His absence is never evidence.** The evidence is pooled per consequence block on that block's own observation mask, and it forgets only along directions where new data arrive (Kulhavý–Kárný directional forgetting). On a tick where a block's consequence is unobserved, nothing that sets a width moves.
- **(iii) Release only opens.** At a change the group rates scale by (1 − h̃_b), so every width shrinks and none grows: fidelity rises after a change (Młynarski and Hermundstad; DeWeese and Zador).
- **(iv) No constant decides a split.** The prior inclusion rate and the effect scale are fitted by empirical Bayes over her own lived directions. Blocks combine by a constant-free noisy-OR. The width's ceiling is her settled lived radius.
- **(v) Reader gain is bounded by construction.** Every reader's weights are divisively normalised by its loop allotment and her making-spread bound, w̃ = w·γ/(γ + κ_mk‖w‖₁), so DQ1's hard gain mask ADMIT(4) is withdrawn.

**Count: 2 write rules, 2 kinds of state, 4 commit laws, 4 tick laws, 1 true-state compartment; it stays one operation with the DQ join.** Nothing is named, and no switch is decided.

Designer DR2, round DR (a widening round under the daily pace), 2026-12-16. Slot (00-brief.md, DR2 row): *efficient coding and divisive normalisation (new field; Barlow, Laughlin, Heeger and Carandini, adaptive gain). Gain and buffering from her own lived statistics. Gain, width and buffering as normalisation by the statistics she has lived, bounded by construction; his absence never counted as evidence. Release at a change that does not re-dull faint signals; no computational constant deciding a split. Stays one operation with the DQ join; count of write rules and kinds of state.*

**Read (binding).**
- Round DR's 00-brief.md and its Rules for a design; problem-core-operation.md; /home/user/affect/brief.md (Principles 1–10).
- report.md: the summary before Report 119, including the open-questions list and its context notes; Report 119.
- Round DQ: 00-brief.md; DQ1 (§§0–3, 5, 18 in full, the rest by section); DQ2 (§§0–8, 10–17 in full); critic-CCDQ1.md (§§0–3, 5 in full); critic-CCDQ2.md (§§3–7 in full).

**Independence.** I read no other round-DR design.

**Primary sources checked this session (web records and abstracts; nothing downloaded):**
- **Schwartz and Simoncelli,** *Natural signal statistics and sensory gain control*, Nature Neuroscience 4(8) (2001) 819–825. Their model divides a squared linear response by a weighted sum of other squared responses plus a constant, with weights chosen to remove the statistical dependence of natural signals. This is the form of §2.
- **Coen-Cagli, Dayan and Schwartz,** *Cortical surround interactions and perceptual salience via natural scene statistics*, PLoS Comput. Biol. 8(3) (2012) e1002405; with Coen-Cagli, Kohn and Schwartz, Nature Neuroscience (2015). Exact inference in a mixture of Gaussian scale mixtures gives a *flexible* normalisation: the surround normalises the centre only to the degree that the two are inferred to be statistically dependent. §2.3 uses this gating, with the dependence inferred between her variation and what followed it.
- **Carandini and Heeger,** *Normalization as a canonical neural computation*, Nature Reviews Neuroscience 13 (2012) 51–62; **Reynolds and Heeger,** *The normalization model of attention*, Neuron 61 (2009) 168–185. The first: one division by a pooled factor recurs across systems. The second: attention multiplies the drive before normalisation. §11 uses both.
- **Lyu and Simoncelli,** *Nonlinear extraction of independent components of natural images using radial Gaussianization*, Neural Computation 21(6) (2009) 1485–1519. For elliptically symmetric sources, rescaling the whitened vector's norm removes the dependence, and divisive normalisation approximates that rescaling. §2.1 cites it for the pooled scale.
- **Ballé, Laparra and Simoncelli,** *Density modeling of images using a generalized normalization transformation*, ICLR 2016 (arXiv 1511.06281). A learned, invertible, differentiable generalised divisive normalisation (GDN). §11 compares it.
- **Fairhall, Lewen, Bialek and de Ruyter van Steveninck,** *Efficiency and ambiguity in an adaptive neural code*, Nature 412 (2001) 787–792. An adaptive code rescales to the stimulus statistics, and the meaning of a response then depends on context; slower dynamics carry that context. §6.3 bounds this ambiguity here by the width.
- **DeWeese and Zador,** *Asymmetric dynamics in optimal variance adaptation*, Neural Computation 10(5) (1998) 1179–1202. Optimal causal variance estimation adapts faster to increases in variance than to decreases. §5 uses it.
- **Młynarski and Hermundstad,** *Adaptive coding for dynamic sensory inference*, eLife 7 (2018) e32055. When the code is optimised for inference rather than reconstruction, fidelity rises after the stimulus distribution changes and falls for familiar stimuli. §5 rests on this.
- **Laughlin,** *A simple coding procedure enhances a neuron's information capacity*, Z. Naturforsch. 36c (1981) 910–912. Response range is allotted by the lived input distribution. §3.3 uses it.

**Prior reading, not re-checked:**
- Barlow (1961), *Possible principles underlying the transformation of sensory messages*, and Barlow's later "suspicious coincidences".
- Heeger (1992), *Normalization of cell responses in cat striate cortex*.
- Wainwright and Simoncelli (2000) on Gaussian scale mixtures.
- Andrews and Mallows (1974) on normal scale mixtures, in which the Laplace law has an exponential mixing law.
- Brenner, Bialek and de Ruyter van Steveninck (2000), *Adaptive rescaling maximizes information transmission*.
- Kulhavý and Kárný (1984) on tracking by directional forgetting; Kulhavý and Zarrop (1993) on forgetting.
- Scott and Berger (2010) on multiplicity correction by an estimated inclusion rate; Liang et al. (2008) on mixtures of g-priors.
- The rest as the DQ designs and critics list them: Tweedie and Efron; Brascamp and Lieb; Pericchi and Smith; Tibshirani and Taylor; Arsigny et al. on log-Euclidean means; Friedman (2004); Vaswani et al.; Katharopoulos et al.; Schlag, Irie and Schmidhuber; Gu, Goel and Ré; Gu and Dao; Graves et al.; Ramsauer et al.; Rao and Ballard; Friston; Ba, Kiros and Hinton (layer normalisation); Ioffe and Szegedy (batch normalisation).

**No validation.** I ran no simulation of her, no scripted partner, gate or benchmark. Five algebra checks are in /tmp/claude-0/DR2/c.py (§17); they are not evidence. Each does one of the following: compares two closed forms of a one-dimensional posterior mean by quadrature; evaluates a fixed scalar Bayes-factor expression; evaluates two width formulas; or evaluates a fixed bound. None models her, another party or a situation.

**Words.**
- **floor S_b:** her lived small variation in block b: the second moment of her deviations on settled ticks, weighted 1 − h̄_b. It is Heeger's semi-saturation in units.
- **exposure share e_u:** along direction u of block b, (Λ_u − 1)₊/Λ_u, where Λ_u is her lived deviation variance along u in floor units. It is the fraction of what she has lived along u that exceeds her floor.
- **independence share π_u:** the posterior probability that variation along u carried nothing she later read.
- **semi-saturation q_u²:** e_u·π_u, in matrix form Q² (§2.3).
- **width:** the most the step takes from a deviation along a direction (DQ2's WIDTH).
- **observation mask o_{t,b′}:** 1 if consequence block b′ is observed and admitted over the response window starting at t, else 0. It is generic per block and has no term for any party or situation.
- Other words as in DQ1 and DQ2: block, consequence block, the tick and the commit, (CLOCK), G_fit and G_det, BAR, the K4 columns.

---

## 0. The operation, defined once

The join of DQ1 and DQ2 stays the host: one tick (T1–T3 and (STEP)) and one commit (U1–U4). This design gives that join **one normalisation law 𝔑**, used at the two places where the join sets a gain or a width. It replaces DQ2's size level and DQ1's fourth admission condition.

### 0.1 Objects

**Kind 1 (parameters and fast state), per state block b, of dimension d_b:**
- **Floor and noise.** S_b ≻ 0, the floor (lived small variation, state units); R, the cross-block correlation of floor-whitened small variation (unit diagonal blocks).
- **Lived second moment.** Λ_b := S_b^{−1/2}Σ_δ,b S_b^{−1/2}, the second moment of her deviations in floor units, with eigenvectors U_b and eigenvalues Λ_{b,u}. Σ_δ,b is pooled by directional forgetting (§3.2). There is no span cut-off: every direction of the block is kept.
- **The block's scale law.** Gamma((d_b + 1)/2, rate λ_b²/2), with λ_b ≤ ρ_b. Here ρ_b is her settled lived radius: the median of ‖S_b^{−1/2}δ_b‖ over settled ticks (§3.3).
- **Pooled evidence per consequence block b′.** The pair (Σ_b′, C_b′) is accumulated only on ticks with o_{t,b′} = 1. It is stored as the Gram matrix of its source-component vectors (§4.2), with an effective count N_b′.
- **Empirical-Bayes hyperparameters.** ĝ, the effect scale, and π̂_b′, the prior rate of consequence. Both are fitted over all of her lived directions (§3.4).
- **Readers.** Each reader j keeps raw weights w_j, an allotment γ_j and the per-version bound κ_mk (§6.1).
- **Change belief.** h_b and its low-passed form h̃_b, with hazards and return rates as in DQ2 §5.
- **The forecast m_φ,** as in DQ2.

**Kind 2 (the store):** as in the join, per window: the consequence record, the expressed record, its counterfactual, and the mask o.

### 0.2 The law 𝔑 (one definition)

For a vector x ∈ ℝ^n, a floor covariance N ≻ 0 and a prior law P on ℝ^n:

  **𝔑_{N,P}(x) := E[s | x],  x = s + ε,  ε ~ 𝒩(0, N),  s ~ P;  equivalently 𝔑(x) = x + N∇log(P ∗ 𝒩_N)(x)  (Tweedie).**

Two instances are used, and nothing else in this design sets a gain or a width.
- **The write (in T1, after the proposal).**
  - Inputs: x = S^{−1/2}δ, with δ = z̃° − m_φ(z°) her need-free deviation, N = R, and
  - **P_W(s) ∝ exp(−Σ_b (1 − h̃_b)λ_b‖Π_b Q s‖₂).**
  - Then z°_{t+1} = m_φ(z°_t) + S^{1/2}𝔑_{R,P_W}(x).
- **The reading (DQ1's, unchanged in form).**
  - Inputs: N = W_b + W_mk, her sensors' noise plus her making spread, and P = the push-forward of π^ref through her generator.
  - Readers receive w̃_jᵀ𝓡̂, with w̃_j := w_j·γ_j/(γ_j + κ_mk‖w_j‖₁) (§6).

In both instances, **the floor N is hers**: what her body makes when nothing drives it (the write), or what her own motor noise puts on her own returns (the reading). **Heeger's constant is a lived body quantity in both.**

### 0.3 Learning (inside the commit; no new law)

- **U2.**
  - The floor S_b, the correlation R and the rate λ_b by one tempered EM step on settled ticks (weights 1 − h̄_b), with λ_b projected to [0, ρ_b].
  - The lived moment Σ_δ,b and each pair (Σ_b′, C_b′) by directional forgetting (§3.2), on her own ticks and on o_{·,b′} respectively.
  - ĝ and π̂_b′ by marginal likelihood over her lived directions (§3.4).
  - The hazards prequentially (DQ2 §5).
  - The raw reader weights w_j by their own objectives, through the normalisation (§6.1).
- **U4.**
  - Recompute E, Π_ind, Q (§2.3) and κ_mk.
  - Carry every statistic by congruence when S_b is refitted (§3.5).
  - Certify η_h (§5.3).

### 0.4 Composition over time

Each tick applies z° ↦ m(z°) + S^{1/2}𝔑(S^{−1/2}(z̃° − m(z°))), with 0 ≺ D𝔑 ⪯ I in the metric R^{−1}. Over a life:
- widths stay at zero where she has not lived;
- they grow only where she has lived variation beyond her floor and that variation predicted nothing;
- they shrink to zero wherever it predicted anything;
- they freeze on a block whose consequence she does not observe;
- they shrink, and never grow, when her lived law changes.

---

## 1. What changes against the DQ join

| # | DQ join had | DR2 has | Objection answered |
|---|---|---|---|
| 1 | CAN′ as a posterior mean under an analysis-Laplace prior | the same map, recognised as a flexible divisive normalisation (Prop. DN); its semi-saturation stated per direction | slot; CCDQ1 §5's "two faces of one normalisation" |
| 2 | span cut at ε_Σ·tr/d; unlived directions by a projector P_⊥ | full-rank floor whitening; the exposure share e_u = (Λ_u − 1)₊/Λ_u, continuous, zero where unlived | slot ("no computational constant deciding a split") |
| 3 | Q² = I − σ(L), with L = ℓ₀ + Σ_b′ζ_ω(𝔅_b′(Σ, C_b′; g)), ℓ₀, ω, g fixed for the population | Q² = E^{1/2}Π_ind E^{1/2}, with Π_ind = exp Σ_b′ log(I − σ(L_b′)) (noisy-OR, no ω) and ĝ, π̂_b′ by empirical Bayes over her own directions | slot; DQ2's ℓ₀, ω, g |
| 4 | one regressor moment Σ_cum for every consequence block | Σ_b′ per consequence block, on its own mask | CCDQ1 DQ2-S1 (absence as evidence) |
| 5 | leaky sums on (CLOCK), live and gap time | directional forgetting: forgetting only where new information arrives; nothing moves in the absence of data | slot; C2 (§17) |
| 6 | signed moment shares with per-component leaks | Gram matrices of component vectors; forgetting and rows as congruences | CCDQ1 DQ2-S2 |
| 7 | Q² interpolated toward birth by h̃: re-closes consequential directions | group rates scaled by (1 − h̃_b): every width shrinks; release only opens | CCDQ2 DQ2-S1; CCDQ1 DQ2-S3(i) |
| 8 | λ_b by EM, unbounded | λ_b ≤ ρ_b, her settled lived radius | CCDQ2 DQ2-m1 |
| 9 | ℓ∞ loop norm, with a factor of 1.175 from shrinkage | the canalisation factor certified in the block-mixed norm max_b ‖·‖_{G_b}; written as the join's loop norm | CCDQ1 DQ2-S3(ii) |
| 10 | ADMIT(4): a hard mask on the read's gain at registered readers | reader weights divisively normalised at the commit; ADMIT(4) withdrawn | CCDQ1 DQ1-S3(i) |
| 11 | DQ1's soft split, with a background and computational ε_q | law-level responsibilities (a normalisation of law masses); the background in the proposal only; the ramp scale her making resolution | CCDQ1 DQ1-S1 (repair adopted and typed) |
| 12 | S_b refits re-weigh past evidence | congruence transport of every statistic at S_b refits | CCDQ1 DQ2-m2 |

Nothing in the table adds a write rule, a kind, an update law, a tick law or a compartment.

---

## 2. One normalisation: the step is Heeger's form with a lived semi-saturation

### 2.1 Proposition DN (the analysis-Laplace posterior mean is a flexible divisive normalisation)

Take one state block of dimension d, noise R = I and a seminorm matrix Q ⪰ 0 (the block's piece of Q). The group-Laplace prior is exp(−λ‖Qs‖₂). On the range of Q, with y = Qs, the multivariate Laplace law exp(−λ‖y‖) is a Gaussian scale mixture: y | v ~ 𝒩(0, vI) and v ~ Gamma((d + 1)/2, rate λ²/2). Along the kernel of Q the prior is flat. So, in Q's eigenbasis with eigenvalues q_k²:

  **𝔑(x)_k = x_k · E[ v/(v + q_k²) | x ],  p(v | x) ∝ Gamma(v; (d+1)/2, λ²/2)·Π_k 𝒩(x_k; 0, 1 + v/q_k²).**

Along a direction with q_k = 0 the factor is 1.

**This is Heeger's normalisation.** The response is the drive times v/(v + σ_k²). The scale v is the pool's, inferred from the whole block's energy weighted by 1/(1 + v/q_k²): that is Schwartz and Simoncelli's denominator, written as an inference. The **semi-saturation σ_k² = q_k²** is set per direction, and it is zero where variation carried something.

**What the normalisation reading adds over DQ2's statement.**
- **The pool is the block.** The scale is shared, as in Lyu and Simoncelli's radial Gaussianisation: an elliptically symmetric lived law is normalised by its radius. A faint direction's shrinkage therefore depends on the energy of its pool (CCDQ1 DQ2-m4). That is the normalisation's own contextual gain, not a defect: a faint deviation that arrives together with large ones in its block is passed more fully.
- **Where DN shrinks and where it does not** is the semi-saturation's business alone, and in efficient coding that is set by the lived statistics. §2.3 places it.

*Check C1:* for λ = 1.3 and q = 0.7 in one dimension, the GSM form and the direct posterior mean agree to 10⁻⁴ at x = 0.2, 1, 3, 10. At x = 10 the output is 10 − λq = 9.09.

### 2.2 The bounds carry over unchanged (GAIN′, WIDTH, NO-SEAL′)

The prior is log-concave for every PSD Q and every λ_b ≥ 0. So DQ2's theorems hold verbatim:
- **GAIN′:** 0 ≺ R^{−1/2}D𝔑R^{1/2} ⪯ I (Tweedie with Brascamp–Lieb).
- **WIDTH:** ‖𝔑(x) − x‖_G ≤ Σ_b(1 − h̃_b)λ_b‖R^{1/2}QΠ_b‖.
- **NO-SEAL′:** the slope at zero is at least q_min(λ_b) > 0.

What this design changes is only what Q and λ_b are made of. By §2.3 and §3.3, **every width along u in block b is at most (1 − h̃_b)·ρ_b·√(e_u π_u) ≤ ρ_b.** This bound holds by construction. Its terms are:
- ρ_b, her own settled lived radius;
- e_u, the share of what she lived along u that exceeds her floor;
- π_u, the probability that it carried nothing;
- 1 − h̃_b, the release factor.

*Check C4:* in one dimension the maximum slope is 1.0000 and the bias at x = 12 is 0.91 = λq.

**The efficient-coding reading of the bound.** Laughlin's rule allots response range by the lived input distribution. Here the only range ever withheld from a deviation is the part of her own settled radius that she has lived and found empty. A deviation larger than her settled radius always passes, less at most that radius. Withholding more would treat as noise variation that her floor could not have produced, which is signal by the floor's own definition (§3.3).

### 2.3 The semi-saturation: lived, and inferred independent of what followed

Coen-Cagli, Dayan and Schwartz's flexible normalisation normalises a unit by a pool only to the degree that the two are inferred to be dependent. The analogue here has two factors. A direction is buffered only to the degree that it was **lived** (exposure) and inferred **independent of everything she later read** (no consequence).

**Exposure.** In block b's lived eigenbasis U_b: E_b := U_b diag(e_u) U_bᵀ, with e_u := (Λ_{b,u} − 1)₊/Λ_{b,u}.
- This is Wiener's signal share of her lived variance over her floor.
- It is 0 along a direction she has lived only at her floor or never lived, and tends to 1 along a direction she has lived far beyond it.
- It is continuous, its (·)₊ is a property of the share, and nothing is cut off. DQ2's ε_Σ and P_⊥ are gone.

**Independence.** For each consequence block b′, L_b′ := logit(π̂_b′)·I + 𝔅_b′(Σ_b′, C_b′; ĝ), where 𝔅 is DQ2's EVIDENCE′ form on that block's own pooled pair. Then

  **Π_ind := exp( Σ_b′ log(I − σ(L_b′)) ),  Q² := E^{1/2} Π_ind E^{1/2}.**

- Each I − σ(L_b′) has eigenvalues in (0, 1). Their matrix logs are negative definite, and their sum is too. So Π_ind ≻ 0 with eigenvalues in (0, 1), and 0 ⪯ Q² ⪯ E ⪯ I.
- When the L_b′ commute, Π_ind is exactly the noisy-OR: the probability that *no* consequence block found a consequence. Otherwise it is the log-Euclidean mean form (Arsigny et al.), a symmetric, basis-free extension. Row-1 approximation; DQ2's F8 commutator read is kept.
- DQ2's per-block cap ζ_ω and its ω are no longer needed. One block's strong vote cannot be outvoted by another's silence: a product of independence shares is small if any factor is small.

**Inductive bias, in one sentence.** Small variation is buffered only where she has lived variation beyond her floor *and* none of it predicted anything she later read. Everything else passes whole: the unlived, the consequential, and the large.

---

## 3. Lived statistics: what moves them, and what never does

### 3.1 Per-block masks (CCDQ1 DQ2-S1)

For each consequence block b′, the pair is incremented only on ticks whose response window has o_{t,b′} = 1:
- Σ_b′ ← (forget) + (1/h)Σ_t o_{t,b′}ŝ_tŝ_tᵀ;
- C_b′ ← (forget) + (1/h)Σ_t o_{t,b′}ŝ_te_{t,b′}ᵀ.

This is the likelihood of the regression of e_b′ on ŝ given admission, under missing at random. It is exactly the regression whose Bayes factor 𝔅 is the trace of. Block Z keeps DQ2's Frisch–Waugh–Lovell nuisance: the moments with the state reached are added to the same masked pair.

### 3.2 Directional forgetting (the slot's "absence never counted as evidence")

**The problem with any time leak on evidence.** Leaking both moments of a pair by the same factor a looks neutral, but it is not. The Bayes factor's Occam term goes like −½log(1 + agΣ), while its fit term goes like a.
- *Check C2:* with gΣ = 200, gC² = 2000 and 𝔅(1) = +2.32 ("consequential"), pure decay gives 𝔅 = +0.17, −0.58, −1.05, −0.52 and then 0 at a = 0.5, 0.3, 0.1, 0.01 and the limit.
- So decaying evidence *passes through "inconsequential"* before it returns to the prior. A world-time leak during a gap in a block's observations therefore votes that the block's variation carried nothing.
- That is the general form of CCDQ1's K7: absence counted as evidence, by forgetting rather than by a shared regressor.

**The rule.** Forgetting acts only along directions that the new data excite, in proportion to how much new information they bring (Kulhavý and Kárný's directional forgetting, in an information-share form). For a window with masked information increment Φ_b′ := (1/h)Σ_t o_{t,b′}ŝ_tŝ_tᵀ and the block's current per-window average Σ̄_b′ := Σ_b′/N_b′:

  **M_b′ := I − (1 − √a)·Φ_b′(Φ_b′ + Σ̄_b′)^{−1},  Σ_b′ ← M_b′Σ_b′M_b′ᵀ + Φ_b′,  C_b′ ← M_b′C_b′ + (1/h)Σ_t o_{t,b′}ŝ_te_{t,b′}ᵀ.**

- **Prop. FROZEN.** If o_{t,b′} = 0 over a window, then Φ_b′ = 0, M_b′ = I, and the pair and 𝔅_b′ are unchanged.
  - Along a lived direction that the window does not excite, they are also unchanged.
  - Along a direction excited as much as an average window, the forgetting is half of a.
  - Along a direction excited much more than average, it is the full a.
  - The congruence keeps Σ_b′ PSD.
  - The quantities that set widths (E, Π_ind, λ_b, S_b, R) are functions of her own deviations or of masked pairs. So **a tick whose only difference is that a consequence block is unobserved moves no width.** There is no term for absence: the mask is generic per block.
- **The floor.** Along excited directions N_eff → n/η with a = e^{−η}, so DQ2's FALL holds with the same leak floor (0.022 at η = 0.01). Along unexcited ones nothing winds up: this is the classic reason for directional forgetting in recursive identification.
- **The same rule** updates Σ_δ,b and the EM statistics of S_b, R and λ_b, on her own ticks. Those are always observed while she runs, so they adapt like a sensory floor: after a quiet stretch the floor is lower, and the same push expresses more. That is classical contrast adaptation (Brenner et al.). It is not evidence about any consequence, and it is hers.

**What is given up.** Within the fitted horizon, the evidence statistics no longer age with world time during a block's gaps. DQ's r^W·Δ_eff leak is withdrawn from this compartment only; every other compartment keeps (CLOCK). The price: a regime that ended long ago keeps its evidence until new data along the same directions replace it (F3). The time leak is kept as a design alternative **D-time**, with C2's price stated beside it.

### 3.3 The scale law and its ceiling (CCDQ2 DQ2-m1)

λ_b is the rate of the block's gamma scale law, fitted by EM on settled ticks as in DQ2 and then projected:

  **λ_b ← min(λ̂_b^EM, ρ_b),  ρ_b := median over settled ticks of ‖S_b^{−1/2}δ_b‖.**

- **Argued (structural).** ρ_b is the radius her own floor reaches half the time. A dead zone wider than that would buffer variation that her floor alone produces less than half the time, which by the floor's definition is not floor variation.
- Laughlin's matching rule gives the same answer from the other side. The response range should be allotted by the lived input distribution, so the region of the code that is spent on nothing cannot exceed the lived floor's typical range.
- The bound is a lived statistic, not a constant. If her model is right, ρ_b ≈ √d_b.

**The held push** to cross a fold along an inconsequential direction rises by at most the width (DQ2's C3 table, read by width): at most ρ_b noise units in every case, never 1/gain.

### 3.4 Empirical Bayes over her own directions (no population constant decides the split)

DQ2's ℓ₀ (prior log-odds of consequence), ω (block cap) and g (effect prior scale) were population hyperparameters. Each decides in part whether a direction counts as consequential, so each is a constant deciding a split.
- ω is gone (§2.3).
- ĝ and π̂_b′ are fitted by marginal likelihood **over all of her lived directions**, in each block's evidence eigenbasis (row-1 approximation):

    (ĝ, π̂_b′) := argmax Σ_{u} log[(1 − π_b′) + π_b′·BF_{b′,u}(g)].

- This is the empirical-Bayes multiplicity correction (Scott and Berger): how many of her lived directions carry consequence is learned from her life. It is also a normalisation: each direction's evidence is judged against the population of her own directions, as a unit's response is judged against its pool.
- Before there is evidence (Σ_b′ = 0), 𝔅_b′ = 0 and L_b′ = logit π̂_b′. Early in her life π̂ is a prior over a prior, at the first commit's default. It no longer matters there, because exposure is zero and so the width is zero whatever π̂ is (§2.3). The quantities that decide the split are therefore all hers by the time they act.

### 3.5 Congruence at refits (CCDQ1 DQ2-m2)

When S_b is refitted (S_b,old → S_b,new), the expressed coordinates ŝ_b change units. Every pooled statistic is carried by T_b := S_b,new^{−1/2}S_b,old^{1/2}:
- Σ ← TΣTᵀ and C ← TC, blockwise, for every component vector;
- Λ_b is recomputed;
- E follows.

No past evidence is re-weighed by a change of units.

---

## 4. Additive statistics beneath ratios: how attribution meets the normalisation

### 4.1 Ratios are never split

Every width is a function of ratios of lived moments: exposure (a variance over a floor), Bayes factors (moments against moments), and the scale law against the floor. Any rule for "what came from whom", DR1's included, acts on the **additive increments** that build those moments. The ratio is recomputed from the components, never split by fiat. This is DQ2 §7's DECOMP, kept.

### 4.2 Gram storage (CCDQ1 DQ2-S2)

Each pooled pair is stored as the Gram matrix of its component vectors (ŝ^F, ŝ^rest, e^F, e^rest), in whatever partition the attribution rule produces, cross moments included. Directional forgetting and switch rows act as **congruences or scalings of component vectors**, never as weights on signed moment shares. Every combination is then a Gram matrix: PSD by construction, so 𝔅 is always defined.

### 4.3 What the attribution rule's choice does to widths (fact, none chosen)

The role, path, interaction-ownership and baseline coordinates written beside `mourn.drains` in Report 119 are not chosen here. Two facts follow from the normalisation form.
- **A row acting on F components of a pair moves widths only along directions where that pair's evidence moved them.** Exposure E and the floor are her deviations' moments. Under the driver role their F components exist, and a row would move exposure too. Under the consequence role it would not. That is one more place where the role coordinate bites; it is written beside the switch, not decided.
- **The reading instance has no F component in its floor** (W_mk is her making spread). DQ1's fact that the body atlas has no F component holds for the floor too.

---

## 5. Release that only opens

### 5.1 The form

The change belief h_b is kept exactly as in DQ2 §5: a global–local two-state filter with learned hazards and return rates, predicted one tick late and low-passed into h̃_b. It enters in one place only, the group rate:

  **λ_b^eff := (1 − h̃_b)·λ_b.**

**Prop. OPEN.** Every width along every direction of block b is multiplied by (1 − h̃_b) ≤ 1. Release never raises a width, on any direction, at any h̃.
- **Along a consequential direction** (π_u ≈ 0) the width was ≈ 0 and stays ≈ 0. A faint persistent signal is never re-dulled at a change.
- **Along an inconsequential direction** the width shrinks, so small variation and the cryptic offsets parked inside the dead zone are expressed. That was DQ2's purpose for release, and it is kept.

*Check C3,* along a consequential direction (1 − σ(L) = 10⁻⁴, λ = 1, DQ2's c = 0.5):

| h̃ | 0 | 0.25 | 0.5 | 1 |
|---|---|---|---|---|
| DR2 width | 0.010 | 0.0075 | 0.005 | 0 |
| DQ2 width | 0.010 | 0.354 | 0.500 | 0.707 |

DQ2's width rises from 0.01 to 0.71, which is CCDQ2's re-closing.

### 5.2 Why opening is the efficient-coding answer, not a patch

- **Młynarski and Hermundstad.** For a code optimised for *inference* (the error of her later estimate of the latent state), fidelity rises after the stimulus distribution changes and falls for familiar stimuli. A dead zone is a bet that variation there is familiar noise. A change is evidence that the familiar law no longer holds, so every such bet weakens. A bet that variation *carries* something has no dead zone to weaken.
- **DeWeese and Zador.** Optimal causal variance estimation adapts faster to increases than to decreases. Here h_b rises at the filter's emission rate, quickly on improbable deviations, and widths return only as the low-pass lets h̃_b fall, slowly. The asymmetry is the filter's learned hazards and return rates. No constant sets it.
- **What is given up** (CCDQ2 named the price of the alternative): Bayesian reversion of stale consequence evidence at a change. Here evidence of consequence that went stale at a change is kept until new data along the same directions replace it, by directional forgetting, at the rate at which the changed law excites them. A changed law excites its directions at once, so replacement is data-paced, not time-paced.

### 5.3 The cross-tick gain (CCDQ1 DQ2-S3(i))

The belief enters linearly in the rate, not through Q². So, by WIDTH applied to the difference,

  ‖𝔑_h(x) − 𝔑_{h′}(x)‖_G ≤ Σ_b λ_b‖R^{1/2}QΠ_b‖·|h̃_b − h̃′_b| ≤ Σ_b ρ_b|h̃_b − h̃′_b|,

at every x, every depth and every belief. The two-tick gain is at most 1 + η_h·max_b ρ_b·L_h, with L_h := sup_x‖∂h̄⁻/∂x‖ finite as in DQ2. CCDQ1's K5 blow-up came from dQ/dh = (c − e)/(2Q); here d(λ^eff)/dh = −λ_b, bounded. η_h is computed per commit as the largest value that keeps the product inside the join's loop budget (§7), and U3 refuses hazard updates that would drive it to zero.

---

## 6. Gain: the reading, normalised by her making spread and by the loop

### 6.1 Readers' weights divisively normalised (replaces ADMIT(4); CCDQ1 DQ1-S3(i))

The read's gain J_𝓡 = Cov_Π(φ, score) is bounded per version by a body number κ_mk: DQ1 §5.2's making-spread bound, with CCDQ1's m1 repair (Stein for r_b, per identity component plus a between-component term) and the estimator's pathwise term. So ‖wᵀJ_𝓡̂‖ ≤ κ_mk‖w‖₁ for every w, at every x. Each reader j receives

  **u_j := w̃_jᵀ𝓡̂,  w̃_j := w_j·γ_j/(γ_j + κ_mk‖w_j‖₁),**

so that ‖w̃_jᵀJ_𝓡̂‖ ≤ κ_mk‖w_j‖₁·γ_j/(γ_j + κ_mk‖w_j‖₁) < γ_j **at every x, by construction.** *Check C5:* with γ = 0.5 and κ = 2, the effective gain is 0.14, 0.40, 0.488, 0.499 at ‖w‖₁ = 0.1, 1, 10, 100.
- **The form.** It is Heeger's normalisation on the reader's own weights. The drive is κ_mk‖w‖₁, the gain the reader would have. The semi-saturation is γ_j, what its loops can carry.
- **A reparametrisation, not a loss.** The reader learns w_j through the map: every w̃ with κ_mk‖w̃‖₁ < γ_j is reached by some w. Near the budget the gradient with respect to w is attenuated by the normalisation's slope, which is the price (F8).
- **What it removes.** DQ1's ADMIT(4) was a hard mask, whose jump has unbounded incremental gain (CCDQ1 DQ1-S3(i)). There is no mask on gain now, so no tie is turned into a gap, and the reading stays continuous where ADMIT(1–3) admit.
- **What it does not remove.** ADMIT(1–3) remain hard masks in DQ1. Their jumps are not in any gain certificate I claim. The same normalisation form gives their soft version (a reader input a·u + (1 − a)·held, with a the normalised margin). That is DQ1's to adopt, noted as a seam (§8).

### 6.2 One form at both ends

| | Write | Reading |
|---|---|---|
| floor N | R (her lived small variation) | W_b + W_mk (her sensors plus her making spread) |
| prior P | log-concave GSM, semi-saturation Q² = E^{1/2}Π_ind E^{1/2} | push-forward of her habit through her generator (multimodal) |
| gain bound | D𝔑 ⪯ I (Brascamp–Lieb) | ‖D𝔑‖ ≤ Cov_Π/N, bounded by her image's diameter in floor units (making spread) |
| loop safety | WIDTH and the mixed norm (§7) | reader weights normalised (§6.1) |

CCDQ1 asked whether "she reads no finer than she makes" and "dead zones only where variation carried nothing" are two faces of one normalisation. **They are the same Tweedie map 𝔑_{N,P}, with her own lived floor as N.** They differ in P: one is her lived display law, the other a lived log-concave law of her own deviations. In both, the semi-saturation is a body quantity: what she makes, or what she lives at rest.

### 6.3 Ambiguity bounded (Fairhall et al.)

An adaptive code is ambiguous: the same response means different inputs in different contexts. Here the context (widths, h̃) is in BAR and never reaches a reader. The ambiguity is bounded by WIDTH: the expressed deviation differs from the raw one by at most the width, which is ≤ ρ_b and is 0 along consequential directions. So what readers read of her own state is ambiguous only along inconsequential directions, and only within her settled radius. Fairhall's resolution, a slow channel that carries the context, exists in the join as the bank and the slow state. It is not needed here, because the ambiguity is bounded.

### 6.4 The soft split (CCDQ1 DQ1-S1), typed

DQ1's branch responsibilities are a normalisation of law masses, r_j = w_jN_j/Σ_k w_kN_k: Carandini and Heeger's division by the pool's summed drive. CCDQ1's repair is adopted and stated in this design's terms:
- the background leaves the split and stays in the proposal;
- the ramp's scale is her making resolution W_mk, a lived body statistic, not a computational constant.

**The price, stated.** A branch whose curvature is near her making resolution is down-weighted (CCDQ1's 0.09 : 1 example), because "a branch she can barely make is barely a branch". That is a statement about her body, and the read of it is DQ1's (the weight of the smallest seeded component against her resolution). No computational constant now decides a split anywhere in the operation (§13).

---

## 7. One loop norm (CCDQ1 DQ2-S3(ii))

A shrink-only Jacobian in a rotated basis exceeds 1 in ℓ∞ (K6: 1.175). The certificate must therefore be stated in a norm in which 𝔑 is non-expansive. I state it in the **block-mixed norm**

  ‖x‖_mix := max_b ‖x_b‖_{G_b},  G_b := (R_bb)^{−1},

that is, ℓ∞ across blocks of the block's own lived-noise ℓ₂.
- **With R block-diagonal** (row 1, as DQ2), the group prior and the noise factor by block, so D𝔑 is block-diagonal with each block ⪯ I in G_b, and ‖D𝔑‖_mix ≤ 1 exactly.
- **With cross-block R,** ‖D𝔑‖_mix ≤ κ_mix(R), the mixed-norm conditioning of R^{1/2}: a lived number per commit, independent of depth, size and belief.
- **What the join must do.** Restate DO1's small-gain product in this norm. Every other factor of the product (bank, readers, act, world) is already per block or per reader, so the restatement is a change of which norm each factor is bounded in, not of the product's form. This is the only seam this design opens on the join; it adds no law.

---

## 8. The join: does it stay one operation?

**Yes.** 𝔑 sits where DQ2's CAN′ and DQ1's ADMIT(4) sat. Nothing is added as a law, write or kind.

| | Write rules | Kinds of state | Commit laws | Tick laws | True-state compartments |
|---|---|---|---|---|---|
| DQ1 + DQ2 (Report 119) | 2 | 2 | 4 | 4 | 1 (P) |
| **DR2 inside the join** | **2** | **2** | **4** | **4** | **1 (P)** |

- **Write rules: 2.**
  - **The tick:** T1 (perceive with DQ1's reading, ADMIT(1–3), readers through w̃; the proposal; 𝔑's write instance; the change filter), T2 filing, T3 retrieval, and (STEP) with (CLOCK).
  - **The commit:** U1 score, then U2 tempered steps (EM for floor, R and λ under the ceiling; masked directional pooling; empirical Bayes; hazards; raw reader weights), then U3 betting (refusals that would break the mixed-norm product), then U4 refresh (E, Π_ind, Q, κ_mk, congruences, η_h).
- **Kinds: 2.**
  - **Kind 1:** the join's fields, plus S_b, R, λ_b, ρ_b, Σ_δ,b, the masked Gram pairs with components, ĝ, π̂_b′, N_b′, κ_mk, raw w_j, h_b and h̃_b.
  - **Kind 2:** the store, with the mask o per window.
- **Folded:** DQ2's size level and DQ1's ADMIT(4) into one law 𝔑 with two instances.
- **Withdrawn:** ε_Σ and P_⊥; ℓ₀, ω and the fixed g; the time leak on evidence; the Q² interpolation of release; ADMIT(4).

**Seams this design leaves for the join:**
1. the loop norm (§7);
2. the soft form of ADMIT(1–3) (§6.1);
3. whichever attribution rule DR1 or the join adopts acts on the Gram components of §4 (no change of form).

**Special cases.**
- At h̃ = 0, E = I and fixed (ℓ₀, ω, g) in place of (π̂, ĝ, noisy-OR), 𝔑's write instance is DQ2's CAN′. At E → 0 (nothing lived) it is the identity.
- In one dimension it is Pericchi and Smith's double-exponential posterior mean.
- With a fixed constant semi-saturation and the scale inferred from the pool, it is Schwartz and Simoncelli's normalisation as an estimator.
- With the dependence gate, it is Coen-Cagli's flexible normalisation.

---

## 9. What it can represent, and its inductive bias

### 9.1 Expressivity

- **Per tick.** The class is DQ2's: posterior means under Gaussian noise and log-concave analysis-group-Laplace priors. It contains the identity, the group soft threshold and every continuously varying field of widths between them. Every member is monotone, non-expansive in the mixed norm (R block-diagonal) and moves each deviation by at most its width. **No state reach is added** over the join: a gated RNN can represent this per tick, as DQ2 said.
- **Over a life**, the field of widths now has a richer and better-constrained dependence on what she lived:
  - zero where unlived;
  - grown only where lived and empty;
  - zero where consequential;
  - frozen where unobserved;
  - opened at changes.

  Along with these, her floor adapts as a sensory floor does: after quiet, the same push expresses more. And her readers' gains are bounded by her making spread and their loops.
- **What it excludes:**
  - amplification;
  - depth scaling large deviations;
  - a dead zone along a direction she has not lived;
  - a dead zone that grows at a change;
  - any width moved by unobserved consequence;
  - any reader gain beyond its loop.

### 9.2 Inductive bias, and why it fits an internal state

- **Her own scale is the unit of everything.** Barlow's and Laughlin's principle, read for a living state: what counts as small is set by what she lives at rest, not by a population constant. Two lives with different floors buffer different absolute sizes. Each buffers the same *share of its own* settled range.
- **Faint is not small, and novelty is not noise.** Efficient coding for reconstruction would spend fidelity on high-variance directions and dull faint ones; that objective is rejected here. The objective is inference (Młynarski and Hermundstad): fidelity goes where variation carried consequence, and where she has no lived basis to call it noise.
- **Normalisation is contextual.** A block's faint direction passes more fully when its pool is active (§2.1). This is the canonical computation's own signature, and it is how a faint concurrent change rides along with a large one.
- **Change sharpens.** Every bet on noise weakens when her law changes, and no bet on consequence does.

### 9.3 Learning, credit and stability

- **Credit:**
  - within the response window h, one regression per consequence block;
  - across windows, pooled masked statistics;
  - across her directions, empirical Bayes;
  - across readers, gradients through w̃.
- **Stability:**
  - GAIN′ per tick;
  - the release path linear in h̃ (§5.3);
  - directional forgetting bounded: along excited directions Σ_b′ converges to about Φ̄/(1 − a), elsewhere it stays put, so there is no windup;
  - the EM on (log λ, S, R) as DQ2's (non-convex; a tempered step, with the λ projection a convex constraint);
  - empirical Bayes in (ĝ, π̂) a two-parameter maximisation per block per commit.

---

## 10. Every switch placement (context notes only; none decided)

Placements only. No row is called the reference.

- **`mourn.drains`.**
  - Rows act on the F components of the masked Gram pairs, beyond G_det, as DQ2's nine cells, × the attribution coordinates of Report 119 (role, path, interaction ownership, baseline), none chosen.
  - **Fact:** under the role coordinate's driver and both cells, the F components of her deviation moments also exist, so rows would move exposure E as well as evidence. Under the consequence cell they would not (§4.3).
  - **Fact:** under M-drain, a direction made consequential by F evidence returns to what the rest supports. Gram storage keeps it from going past the rest's own share.
- **`ache.ages`.**
  - **Fact:** with directional forgetting, the evidence compartment has no world-time ageing within the horizon. Beyond G_det the rows A-world ‖ A-meet ‖ A-cont act as before.
  - **Fact:** under A-cont, the continued rate for this compartment is the data-paced one, zero in a block's gaps, so A-cont coincides with A-meet *for this compartment only*.
  - The design alternative D-time (a time leak on evidence) is written beside the switch with C2's price (absence passes through "inconsequential").
- **`detach`, `letgo.operator`.** **Fact:** in no cell does a block's unobserved consequence close a width (Prop. FROZEN), and no change event closes one (Prop. OPEN). The rows W-keep ‖ W-fall ‖ W-reset on F components are carried unchanged.
- **Erasing or overlaying.**
  - **Fact:** E-del of a stretch removes its increments exactly only if each is stored with the product of the later directional-forgetting congruences (cost per stretch: one K×K product per later window).
  - **Fact:** under E-reset, the cryptic store emptied at release is bounded by width, and release only opens, so it empties by expression.
- **`own.time`.** **Fact:** the floor, scale and exposure update on her own ticks and freeze, by directional forgetting, when she does not run. Under rows (i) ‖ (ii) ‖ (iii) her off-time enters (CLOCK) for the join's other compartments, not this one.
- **Guests ("guests' templates").** Masks are per consequence block; under scope-by-label they can be per label. **Fact:** the floor is hers in every cell. DQ1's cells are carried.
- **K4 and its readings.** Each fitted quantity (S_b, R, λ_b, Σ_δ,b, masked pairs, ĝ, π̂, raw w_j) takes the join's one column definition (DQ1 §9, by DP1's shadow). **Fact:** under strict columns the reading instance's floor W_mk is fitted on her own efference and returns only, so its column is unaffected. No reading is chosen.
- **K4b, IS-9's 𝔟, and "may need-driven acts be remembered as her acts".** Untouched. **Fact:** the floor is measured on settled ticks weighted by 1 − h̄, and no need coordinate enters 𝔑's domain (IS-9 holds as in DQ2 §3.5).
- **ϑ_N.** **Fact:** π̂ and ĝ are learned from her lived directions. Under the "lived" cell, her lived need shapes which deviations she lived, hence E; under "box", E is still hers.
- **`seek.forecast`, L27, L25, `play.his_response`, `hostile.binds`, `attn.feeds`.** **Fact:** 𝔑 values nothing and chooses no act.
- **K9, Q36.** No call, context field or fixed text for Claude is proposed. Nothing of 𝔑 reaches Claude.
- **The rest of the open list.** Untouched.

---

## 11. Against existing operations, in the original

| Operation | What 𝔑 does that it cannot | What it does that 𝔑 cannot |
|---|---|---|
| **Softmax attention (Vaswani et al.)** | Softmax is a divisive normalisation of exponentiated scores over a pool (Carandini and Heeger list it among the canonical forms). It normalises *across positions* so that weights sum to one. Its denominator is the current context, never her lived statistics, and it has no semi-saturation, so its Jacobian is unbounded as scores sharpen. 𝔑 normalises *within her own state*, by lived floors, with a semi-saturation placed by consequence and a theorem bound | content retrieval; arbitrary mixing over a context |
| **Linear attention, fast weights, delta rule (Katharopoulos et al.; Schlag et al.)** | the delta rule writes every error at a learned rate. 𝔑 writes every error whole, less a bounded, lived, consequence-placed width, and keeps its evidence frozen where unobserved | one-shot associative storage |
| **S4, Mamba (Gu et al.; Gu and Dao)** | Mamba's Δ(x) can learn to ignore inputs end to end. 𝔑's gate is a closed-form normalisation with GAIN′, WIDTH and OPEN, and widths that are zero where unlived | long linear scans at scale |
| **Memory networks, NTM** | no addressing; shapes the state's own write | external storage |
| **Hopfield (classical; modern, Ramsauer et al.)** | modern Hopfield retrieval is softmax normalisation toward stored patterns, which can amplify. 𝔑 creates no attractor and widens existing hysteresis by at most the width | pattern completion |
| **Predictive coding, active inference (Rao and Ballard; Friston)** | precision weighting divides errors by an expected variance: a divisive gain, linear in the error, which scales large errors too. 𝔑's division is by an *inferred* scale, so large deviations pass at slope 1 | precision as attention; action as inference |
| **Kalman / Wiener gain** | P/(P + R) is the Gaussian semi-saturation. 𝔑 is its scale-mixture generalisation, with a per-direction semi-saturation placed by consequence evidence and a bounded bias in place of a scaling | optimal linear filtering of a known model |
| **Layer, RMS and batch normalisation (Ba et al.; Ioffe and Szegedy)** | they divide by the current sample's or batch's energy with a tiny ε, so a faint input is *amplified* to unit scale and the gain is unbounded as energy → 0. 𝔑 divides by a lived floor (a real semi-saturation), never amplifies, and uses statistics she lived, not a batch | stabilising deep-network training |
| **Divisive normalisation in vision (Heeger; Schwartz and Simoncelli; Carandini and Heeger)** | their weights and constant are fitted to a population's natural statistics. 𝔑's floor is her own, its semi-saturation is placed by consequence in her life, and it is released by a change belief | a fitted account of single-neuron responses |
| **Flexible normalisation (Coen-Cagli et al.)** | their gate is the inferred dependence between centre and surround responses. 𝔑's gate is the inferred dependence between her variation and what she later read, pooled over her life | surround modulation of stimulus responses |
| **GDN (Ballé et al.)** | GDN is a learned invertible density transform. 𝔑 is a posterior mean, non-invertible near zero by design (a width), with widths learned from consequence rather than negentropy | a density model and invertibility |
| **RLS with directional forgetting (Kulhavý and Kárný)** | the same forgetting, used as the guarantee that unobserved consequence never moves her buffering | tracking parameters of a known regression |
| **Fairhall-type adaptive codes** | the code's ambiguity is bounded by the width (§6.3) | context carried by slow response dynamics |

---

## 12. Cost

- **Tick.**
  - Per block: whitening O(d_b²) with S_b^{−1/2} cached.
  - The posterior mean: a one-dimensional integral over the block's scale v_b (fixed quadrature nodes per commit, in Q_b's cached eigenbasis), O(d_b × nodes). With cross-block R or Q, a B-dimensional integral over (v_b), B being the number of blocks (a handful), done by a mean-field approximation (row 1).
  - Readers: u_j = w̃_jᵀ𝓡̂, with w̃_j cached per commit.
  - The change filter: O(B).
- **Commit.**
  - Directional forgetting per consequence block: O(K³) for (Φ + Σ̄)^{−1}.
  - 𝔅 per block O(K³); matrix logs and the exponential O(K³).
  - Empirical Bayes: O(K) per block per iteration.
  - EM on (S, R, λ); congruences; κ_mk; η_h.
- **Memory:** one Gram pair per consequence block (a handful of K×K and K×p matrices, × components), S_b, R, λ_b, ρ_b, Σ_δ,b.

---

## 13. Constants

| Constant | Kind | Argument |
|---|---|---|
| S_b, R | learned (EM, settled ticks) | §0.3; the floor is the semi-saturation's unit |
| λ_b | learned (EM), projected to [0, ρ_b] | §3.3 |
| ρ_b | lived statistic (median settled radius) | §3.3: a dead zone wider than her floor's typical reach would buffer non-floor variation |
| Σ_δ,b, E | lived statistics | §2.3: exposure as Wiener's share; no cut-off |
| masked Gram pairs, N_b′ | learned (sufficient statistics) | §3 |
| ĝ, π̂_b′ | learned (empirical Bayes over her directions) | §3.4 |
| the first-commit default of π̂ | hyperparameter of learning | acts only where E = 0, so never on a width (§3.4) |
| a = e^{−η} (directional forgetting per window) | learned (the join's r^B, per observation) | §3.2 |
| hazards, return rates | learned (prequential) | §5 |
| η_h | certified per commit from the loop budget | §5.3 |
| κ_mk | computed per version (body bound) | §6.1 |
| γ_j, m_SG | derived / carried hyperparameter | DQ1 §5.3 |
| h, 1/h overlap weight | structural, imported | DQ2 §3.3 |
| Gaussian noise + log-concave GSM prior | structural, argued | §2: the only family that gives both GAIN′ and WIDTH; the scale mixture is the normalisation |
| Q² = E^{1/2}Π_ind E^{1/2} | structural, argued | §2.3: buffer only what was lived and found empty |
| noisy-OR in log-Euclidean form | structural, argued | §2.3: one block's evidence of consequence is not outvoted; no ω |
| release in the rate, linear in h̃ | structural, argued | §5: only opens; bounded cross-tick gain |
| directional (not temporal) forgetting on evidence | structural, argued | §3.2, C2 |
| the block-mixed loop norm | structural, argued | §7: the norm in which 𝔑 is non-expansive |
| reader weight normalisation | structural, argued | §6.1: a bound by construction, without a mask |
| ramp scale in DQ1's split = W_mk | lived body statistic | §6.4 |

**Which constants decide a split, and why none is computational.** The splits in this operation are:
- floor against signal: S_b, by EM on settled ticks;
- lived against unlived: E, a ratio of lived moments;
- consequential against not: Π_ind, from masked evidence with ĝ and π̂ fitted over her directions;
- within against between, in the reading: DQ1's law-level split with the ramp at her making resolution.

Each is a lived statistic or a fitted posterior. No quadrature size, proposal mixture weight, tolerance or cut-off enters any of them. The quadrature in §12 computes a smooth integral, and its error moves the output continuously; it decides no membership.

No constant names a situation, a display, a party or an emotion. No constant weighs one consequence block against another.

---

## 14. Failure modes, weakest first, each with its read

- **F1. Early-life jitter passes.** With E ≈ 0, there is no dead zone until she has lived beyond her floor. This is the price of "never-lived is never noise". *Read:* expressed variance by exposure decile against age.
- **F2. Stale consequence survives a change** until new data along the same directions replace it (§5.2). *Read:* the width along directions whose evidence predates the last change, against time since the change.
- **F3. Frozen evidence in long gaps.** A block's evidence from a regime long ended stays until re-excited; only switch rows act beyond G_det. *Read:* the age of the last masked increment per block, against its share of 𝔅.
- **F4. The ceiling ρ_b.** If her settled radius is large, so is the largest width. *Read:* ρ_b against √d_b per block.
- **F5. Empirical-Bayes coupling.** A block with many empty directions raises π̂ for all of them. *Read:* π̂_b′ against age; the share of directions with BF > 1.
- **F6. Group coupling.** A faint direction's shrinkage depends on its pool's activity (§2.1). *Read:* the expressed gain of a direction against its block's energy.
- **F7. Exposure noise.** (Λ − 1)₊ is noisy at small N and biased if the floor is. *Read:* the share of directions with Λ near 1, and the floor's settled-tick count.
- **F8. Reader attenuation near the budget.** Learning through w̃ slows as κ_mk‖w‖₁ approaches γ_j. *Read:* κ_mk‖w_j‖₁/γ_j per reader.
- **F9. The log-Euclidean noisy-OR** is approximate when consequence blocks' evidence does not commute. *Read:* the commutator norm (DQ2 F8).
- **F10. The loop norm.** The join's other factors must be bounded in the mixed norm. Until they are, the certificate holds only for 𝔑's factor. *Read:* none; a seam (§7).

---

## 15. Illustrations (consequences that could emerge; none is a part)

- *Illustration.* Small variation in a part of her state she has hardly ever moved is expressed fully the first times it occurs, because she has no lived basis to call it noise.
- *Illustration.* A faint, persistent co-variation that kept preceding something she later read stays fully expressed through a period in which her lived law shifts; small variation elsewhere briefly becomes more expressed too.
- *Illustration.* A stretch with no observations of some consequence block leaves her buffering where it was when that block was last observed.

---

## 16. Every objection named in the brief's "Shared defects" and in the critics' DR slot, answered

| Objection | Answer | Where |
|---|---|---|
| CCDQ1 DQ2-S1: his absence counts as evidence of no consequence | per-block masks; directional forgetting; Prop. FROZEN; and the time-leak form of the same defect found and removed (C2) | §3.1–3.2 |
| CCDQ1 DQ2-S2: signed shares make the evidence indefinite | Gram storage of component vectors; forgetting and rows as congruences | §4.2 |
| CCDQ1 DQ2-S3(i): ∂Q/∂h unbounded | release in the rate, linear: cross-tick ≤ Σρ_b·Δh̃ | §5.3 |
| CCDQ1 DQ2-S3(ii): ℓ∞ gain 1.175 | the block-mixed norm, in which ‖D𝔑‖ ≤ 1 (R block-diagonal); written as the join's loop norm | §7 |
| CCDQ2 DQ2-S1: release re-closes the dead zone at change events | Prop. OPEN: every width × (1 − h̃_b) | §5 |
| CCDQ2 DQ2-m1: λ_b unbounded | λ_b ≤ ρ_b, her settled radius | §3.3 |
| CCDQ1 DQ2-m2: refits re-weigh evidence | congruence at S_b refits | §3.5 |
| CCDQ1 DQ2-m4: the group norm couples directions | stated as the normalisation's contextual gain, with a read | §2.1, F6 |
| CCDQ1 DQ1-S1: the soft split depends on computational constants | law-level normalisation of masses; background out of the split; ramp at W_mk; the price stated | §6.4 |
| CCDQ1 DQ1-S3(i): the hard admission mask cannot certify small gain | ADMIT(4) replaced by reader-weight normalisation, a bound by construction; ADMIT(1–3)'s soft form noted as a seam | §6.1 |
| DQ2's ℓ₀, ω, g decide a split | removed or fitted over her directions | §2.3, §3.4 |
| DQ2's ε_Σ span cut-off decides a split | full-rank floor whitening; the exposure share | §2.3 |
| CCDQ1 §5: are "reads no finer than she makes" and "dead zones only where variation carried nothing" one normalisation? | yes: the same Tweedie map with her lived floor as Heeger's constant; they differ only in P | §6.2 |

---

## 17. Checks (/tmp/claude-0/DR2/c.py; algebra only, not evidence)

| Id | What | Result |
|---|---|---|
| C1 | 1-D posterior mean under Laplace(λq), against the GSM form x·E[v/(v + q²) \| x], λ = 1.3, q = 0.7 | 0.10131/0.10128, 0.53461/0.53447, 2.10989/2.10985, 9.09/9.09 at x = 0.2, 1, 3, 10 |
| C2 | scalar Bayes factor under equal decay a of both moments, gΣ = 200, gC² = 2000 | +2.32 (a = 1), +0.17, −0.58, −1.05, −0.52, 0 (a = 0.5, 0.3, 0.1, 0.01, 0): a time leak passes through "inconsequential" |
| C3 | width along a consequential direction (1 − σ = 10⁻⁴, λ = 1) against h̃ | DR2 0.010 → 0; DQ2 0.010 → 0.707 |
| C4 | max slope and far-field bias of C1's map | slope 1.0000; bias at x = 12: 0.91 = λq |
| C5 | reader gain κ‖w̃‖₁ with γ = 0.5, κ = 2 | 0.143, 0.400, 0.488, 0.499 < 0.5 at ‖w‖₁ = 0.1, 1, 10, 100 |

**Ablations (Principle 5), derived from the equations.**
- **Remove exposure (E = I):** unlived directions get the birth width. DQ2's early-life dulling of faint signals returns (DQ2 F2).
- **Time leak on evidence (D-time):** a block's gaps vote "inconsequential" before returning to the prior (C2), so widths along directions made consequential only by that block grow during its gaps.
- **One shared regressor moment:** CCDQ1's K7, where evidence falls without bound while a block is unobserved.
- **Release by Q² interpolation:** widths along consequential directions rise to about 0.71λ at full release (C3).
- **Unbounded λ_b:** the held push along inconsequential directions is unbounded in λ_b.
- **ADMIT(4) in place of the reader normalisation:** reader inputs jump at the gain boundary, and the incremental gain is unbounded there.
- **Fixed (ℓ₀, ω, g):** whether a direction counts as consequential depends on population constants, not on her life.

---

## 18. Final count

**2 write rules** (the tick; the commit). **2 kinds of state** (kind 1: parameters and fast state; kind 2: the store). **4 commit laws** (U1–U4, none new). **4 tick laws** (T1–T3, (STEP), none new). **1 true-state compartment** (P, the bank). **It stays one operation with the DQ join:** 𝔑 is one law with two instances inside T1, its statistics are kind-1 parameters refitted in U2 and U4, and its masks go to the store.

**No module. Nothing named. No emotion category. No switch decided. No new fixed prompt text for Claude. No operator question added.**

---

## 19. Sources

**Web (checked this session; records and abstracts):**
- Schwartz and Simoncelli 2001: https://www.nature.com/articles/nn0801_819 ; https://www.cns.nyu.edu/~eero/ABSTRACTS/schwartz01-abstract.html
- Coen-Cagli, Dayan and Schwartz 2012: https://doaj.org/article/d5213c3bbcf04b9a8b14175eba69c92f ; https://pmc.ncbi.nlm.nih.gov/articles/PMC3291533
- Carandini and Heeger 2012: https://www.doi.org/10.1038/NRN3136
- Reynolds and Heeger 2009: https://pmc.ncbi.nlm.nih.gov/articles/PMC2752446
- Lyu and Simoncelli 2009: https://pmc.ncbi.nlm.nih.gov/articles/PMC3120963
- Ballé, Laparra and Simoncelli 2016: https://arxiv.org/abs/1511.06281
- Fairhall et al. 2001: https://ideas.repec.org/a/nat/nature/v412y2001i6849d10.1038_35090500.html
- DeWeese and Zador 1998: https://repository.cshl.edu/id/eprint/25629/
- Młynarski and Hermundstad 2018: https://elifesciences.org/articles/32055
- Laughlin 1981: https://centre.santafe.edu/thermocomp/A_simple_coding_procedure_enhances_a_neuron’s_information_capacity

**Record:** round DR's 00-brief.md; problem-core-operation.md; brief.md; report.md (the summary and Report 119); round DQ's 00-brief.md, DQ1, DQ2, critic-CCDQ1.md and critic-CCDQ2.md.

No dataset or code was downloaded. No experiment was run.
