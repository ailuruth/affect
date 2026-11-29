# Critique: character reading, novelty and reduction (independent critic, 2026-11-29)

Target: research/mechanism/candidates/character-reading.md (status "drafted"), with its sources sketch-operator.md and sketch-neuromodulation.md. Binding rules applied: brief.md Principles and Long-term goal; the README capability test; Q9's "whatever the key space, the time scales or the naming"; Q17 as relaxed by Q19 (a precise object and a convincing argument are enough; critique looks for concrete failures). Standard applied: the same one as critique-dyadic-map-memory-novelty.md.

Checks I ran are in this session's scratchpad (`chk/cx.py`, `chk/pipe.py`, `chk/noisepick.py`, `chk/cvafix.py`; numpy only). They use the sketch author's own synthetic set-up (`chk/inv.py`) where stated. They test the algebra and the estimator. They are not evidence about faces.

## Summary verdict

**This is a recombination under Q9, and the four-property combination does not clear the README test as built.**
- The reduction of GL(p) to O(r) by symmetric whitening is standard: Euclidean alignment in BCI transfer, Kornblith's orthonormalise-then-compare construction, and DSA's eigen-time-delay coordinates.
- Inverting one's own simulator through a regression on summary statistics is Yoshida & Man's own-decoder recipe, combined with semi-automatic ABC.
- Copy exclusion by an invariant input is the repository's own symmetry-typing result, with the group chosen as large as possible.

Of the four claimed properties:
- (a), invariance, holds, but it is the cheap part.
- (b), completeness, is false three ways.
- (c), multiplicative inputs, is a choice of regressors.
- (d), inversion into one's own coordinates, is prior work.

Worse, the estimator as written reads the face tracker's measurement noise rather than his face. What the candidate adds is a choice of group, G = GL(p): a new key space in Q9's sense.

## 1. Reduction, part by part

| Part (design §2) | Existing mechanism | Where (read) |
|---|---|---|
| Ê steps 1–2: centre, symmetric whitening Σ_W^{-1/2}, so a recoding P becomes orthogonal | Euclidean alignment: X̃ = R̄^{-1/2}X per subject, unsupervised, label-free, built so that "different source configurations and electrode positions" stop mattering across subjects. Riemannian re-centring R̄^{-1/2}ΣR̄^{-1/2}. Kornblith's construction: any O-invariant index becomes invariant to invertible linear maps once the columns are orthonormalised. DSA's eigen-time-delay coordinates "equivalent to PCA whitening". Afsari–Vidal "standardization" (CᵀC = I) to reduce GL(n) to O(n) | He & Wu 2019 (arXiv 1808.05464) eq. 10–12, §II-D (Zanini et al.'s RA, eq. 5, and congruence invariance, eq. 2); Kornblith et al. 2019 (arXiv 1905.00414) §2.1–2.2, App. B Prop. 1; Ostrow et al. 2023 §2.2 and SI §12; Sagel & Kleinsteuber 2017 (arXiv 1706.04388) §III-A, eq. 20–25, restating Afsari et al. |
| Ê steps 3–4: reduced-rank fit of Δz̃ = (L_0 + Σe_jL_j)z̃Δt + Be + c | DMD with control on whitened coordinates (InputDSA's SubspaceDMDc, regressions in "pca-whitened spaces"), with bilinear regressors e⊗z added. Identification and realization of bilinear systems from data is an established field | InputDSA (arXiv 2510.25943) §2.2–2.3, App. B; Petreczky & Vidal (arXiv 1412.5020) §I-A, citing Favoreel and Verdult–Verhaegen on bilinear subspace identification (those papers not read) |
| χ: traces of words in {L_j, L_jᵀ}, BᵀB, singular values | The classical invariant generators for simultaneous conjugation (FFT). The one-letter case is the ARMA cepstrum: c(k) = [tr Aᵏ − tr(A − BD⁻¹C)ᵏ]/k | Drensky (math/0506614) Thm 2.5, 2.7, 3.4; Lauwers & De Moor 2018 (arXiv 1803.03104) eq. 14 |
| Ψ: an MLP trained on own (χ_self, z) pairs, applied to him | Yoshida & Man 2025's decoder: trained by MSE on the agent's own (expression, state) pairs, then run on the partner, "assuming both share the same fixed expression generator". Semi-automatic ABC: regress θ on simulated data features, and use E[θ \| data] as the summary statistic. The invariant χ is a hand-made answer to the "data selection problem" of misspecified SBI | yoshida-man-homeostatic-coupling.md (repo note; both papers read in full by its author); Fearnhead & Prangle (arXiv 1004.1112) §2–3, Thm 3; Huang et al. 2023 (arXiv 2305.15871) §1 |
| ρ_z: z schedules the bilinear body | A state-scheduled bilinear system (LPV), or NM-RNN in the modal variant | sketch-neuromodulation §4 (Costacurta 2024, read by the sketch author) |
| (R): his stream enters only through χ | The repository's own invariance typing: one gate, every downstream module inherits invariance, and the guarantee is closed under composition, feedback and learning. Here G = GL(p) × offsets | research/symmetry-no-copy-synthesis.md, statements 1–3 and "Inversion clause" |
| χ̄_his, PE_his | Per-partner expectation and prediction error (Rutledge 2014, Will 2017 notes) | as cited |

Every row is on Q9's list (linear operators, regression, recurrent/state-space models). The design's own "Honest reduction" agrees row by row. What remains to judge is whether the combination shows a capability no existing method has.

## 2. Per-claim findings

### P1 (exact GL(p) and offset invariance for every parameter)

- **The algebra is right.** I re-derived each step. It is Kornblith's App. B Proposition 1 followed by O(r)-invariant features. Equivariance of the SVD up to R ∈ O(r) needs distinct singular values or an O(r)-invariant downstream, and the downstream is O(r)-invariant.
- **It is not beyond existing methods.** He & Wu's EA, followed by any O-invariant feature, is GL-invariant in the same way. The design's "DSA and InputDSA are O(n)-invariant only" is wrong in two places:
  - DSA works in PCA-whitened eigen-time-delay coordinates (Ostrow SI §12). Its full-rank pipeline is therefore invariant to invertible recodings of the data channels, up to the O(r) that its Procrustes step removes. Exactness is lost only through rank truncation on unwhitened singular values.
  - InputDSA App. G.1 (eq. 52–53) builds the eigenvalues and the eigenmode–input matrix V⁻¹B, and states that "these features are invariant to any invertible transform".
- **"Invariance cannot be added after the fact to a reader whose inputs are not invariant" (§4)** is true only for a reader already trained. EA shows the standard fix: whiten each person's stream, then use O-invariant features.
- **Counter-case 1: inactive channels break exactness.** Σ_W is singular whenever any of the 17 action units, or the laugh channel, is flat for 60 s, and in conversation many are. The design's shadow argument already relies on Σ_W being singular for a neutral face.
  - Regularised whitening (Σ + εI) is not GL-equivariant.
  - Pseudo-inverse whitening needs a rank threshold, and numerical rank under noise is coding-dependent.
  - So the "exact, for every P" guarantee holds only on windows where every channel moves. T0 must report how often that is true on Seamless.
- **Counter-case 2: tracker changes are not linear.** The design (§2) claims coordinates "that survive a camera or tracker change". A different AU detector is a nonlinear function of the pixels, not a GL map of the old one, so P1 does not cover it.

### The estimator reads measurement noise (concerns P1–P5 and T1; the most damaging finding)

- **Step 3 ranks the wrong directions.** It keeps the top singular vectors of Cov(Δw, [e, w, e⊗w]) *after* whitening.
  - Whitening sets every direction to unit variance, including directions that hold only independent tracker noise.
  - For a white-noise direction, Cov(Δw, w) = −1. For a slow, real face direction it is about λΔt, with magnitude 0.05–0.2.
  - So the reduction keeps the fastest-decorrelating directions, which are the noise.
- **Check, on the sketch author's own set-up** (`chk/inv.py`: a 3-d bilinear face mixed into 17 channels; `chk/noisepick.py`):
  - The chosen r = 3 subspace has principal-angle cosines of 0.12, 0.06 and 0.06 with his signal subspace, at tracker noise 0.005, 0.02 and 0.1 alike. Whitening makes the noise level irrelevant.
  - The characters of the real face differ from those of pure white noise by 24 % (relative norm). Two noise draws on the same face differ by 34 %.
  - The sketch's "shuffled events change features by 15 %" is therefore the sensitivity of a noise fit, not evidence that χ carries his dynamics.
- **The repair is an existing method.** Rank directions by predictability in whitened coordinates: lag-0.5-s autocovariance, or canonical variate analysis, or slow feature analysis. This is GL-equivariant, and the cosines become 0.99, 0.99 and 0.96 (`chk/cvafix.py`). CVA (Larimore) and SFA (Wiskott & Sejnowski) are standard; I did not read either here. So the estimator that makes P1 useful is itself prior work.

### P2 (copy outside the route's function class)

- **Sound as stated.** It follows from P1 (permutations and sign flips are in GL). It is the repository's statements 1–3 with a larger G.
- **The step this candidate adds is the size of G.** With GL(p) acting only on his side, the agent's outputs carry the trivial representation, so the Schur no-go has no shared irreducible to act on. That observation is immediate once G is chosen. It is a choice of key space, not a mechanism.
- **Counter-case: a tempo route the design does not count.** Build-core Claim T1 says tempo does not reach the face.
  - His articulation tempo while speaking (T1 uses speaker phases) sets the poles of L_0, so it enters χ.
  - It then runs χ → ẑ_his → N(ẑ_his) → 𝒟_p → b → U_bΔb → z → A_0(z) → **the agent's own face decay and rotation rates.**
  - §5.3 answers only reply latency and speech rate. In the free variant, face dynamics remain a T1 route. It is outside Q18's channel definition, but it must be counted.

### P3 (self-consistency)

- **It is the training objective restated.** Ψ is fitted to minimise ‖Ψ(χ_self) − z‖². By Fearnhead & Prangle Thm 3, that estimates E[z | χ]. "Reading its own output returns its own state" is good fit on the training distribution, not a property of the mechanism.
- **Counter-case: identifiability.** χ is also invariant under GL of the agent's *own* display. Every z-direction that acts only through B(z)'s orientation is therefore unidentifiable. That includes which expression a mood produces, and (by the P4 counter-case) whether the event drives a slow or a fast mode.
  - The offline rank penalty on ∂χ/∂z (§3) then pushes the learned body toward moods that act only through what χ sees.
  - The reader's blind spot becomes a constraint on the agent's own expressiveness. The brief's richness requirement makes this worth stating.

### P4 (completeness): false three ways

1. **χ is incomplete for the estimated tuple.**
   - Drensky Thm 2.5 is the FFT for tuples of *matrices* under conjugation. The tuple here also holds vectors (the columns of B, the intercept c) and the residual covariance.
   - For O(r) acting on matrices and vectors, the invariants include the mixed forms b_iᵀ w(L, Lᵀ) b_j. χ keeps only the empty word (BᵀB).
   - **Exact counter-case** (`chk/cx.py`): L_0 = diag(−0.5, −2, −8), B = e₁ versus B = e₃.
     - Every trace of every word and BᵀB are equal in the two cases.
     - No R ∈ O(3) maps one tuple to the other, because L_0 has distinct eigenvalues.
     - Bᵀ L_0 B is −0.5 in one case and −8 in the other. The response to the event at 1 s has norm 0.61 in one case and 0.0003 in the other.
     - So χ cannot tell an event that starts a **lingering** reaction from one that starts a **fleeting** one, which is the design's own first example (§1, "how long a reaction lingers").
   - **It survives the full estimator** (`chk/pipe.py`, p = 3, 50 min of data). An oscillating slow pair (decay 0.5) is set against a fast real mode (decay 2.06), chosen so that L_0L_0ᵀ is isotropic and the reduction's singular values cannot separate them. Their χ (with BᵀB and the singular values) differ by 0.65 %, against 4.2 % between two noise seeds of the same face.
2. **The compression destroys injectivity by dimension.** With m = 8, the tuple (L_0…L_8, B, c) has 9·9 + 24 + 3 = 108 parameters. O(3) removes 3, which leaves a generic quotient of dimension 105. PCA to F = 64 is a linear map into ℝ⁶⁴, and no continuous map from a 105-dimensional set into ℝ⁶⁴ is injective. Separately, ℓ = 3 is below the length bound for r = 3, as the author concedes.
3. **"The most informative copy-proof reading" is relative to a misspecified 3-d first-order fit.**
   - The maximal GL(p) × offset invariant of a window is the column span of the centred data in ℝ^T, together with e (Kornblith App. B).
   - Many readers that are not functions of χ are GL-invariant:
     - canonical correlations between his stream and the event history at many lags (sketch-neuromodulation §2.4);
     - the multichannel power cepstrum c(k ≥ 1) of log det Φ(ω). Under y ↦ Py this shifts only c(0), and in innovation form it equals [tr Aᵏ − tr(A − KC)ᵏ]/k. This is my own extension of Lauwers & De Moor's eq. 14 to many channels;
     - higher-rank and delay-embedded fits.

**The specific question: is the character a re-derivation of a transfer-function or Fliess reading?**
- **No, and that is the problem.** The bilinear Markov or Fliess coefficients S_j(w) = C A_w B_j are the complete invariants of minimal bilinear realizations up to state isomorphism (Petreczky & Vidal Thm 1, citing Fliess, Isidori and Sontag).
- Under output recoding they are covariant, not invariant. After output whitening, their O(p) Gram, B_iᵀ A_wᵀ A_v B_j (with C = I), is invariant.
- That Gram is the input–output content, the generalisation of InputDSA's controllability matrix [B, AB, …]. χ keeps only its w = v = ε term.
- The traces of words χ does keep are free-response invariants. They exist only because the design treats the whitened 3-d projection of his observations as a fully observed state. For a face with hidden or lagged state, they describe the estimator's projection, not his dynamics.
- So the character is the wrong half of the classical invariant set. Adding the mixed invariants would make it more complete, and closer to existing system-identification readings.

**Consequence for T3.** Setting L_{j≥1} = 0 does not give "InputDSA's form". It leaves traces of L_0 and BᵀB, which is weaker than InputDSA's comparison of [B, L_0B, L_0²B, …]. A drop in T3 would show only that the additive half of χ is impoverished. The fair T3 baseline is the additive Markov Gram (or InputDSA's eigenvalues with |V⁻¹B|), fed to the same Ψ.

### P5 (no correspondence, no calibration)

- **True for channel coding**, and the genuinely useful delta over Yoshida & Man. Their recipe needs the two expression spaces to match ("AUs to AUs"); this one does not.
- **It is still not calibration-free.**
  - §5.4 itself requires the agent's noise model to match his.
  - Ψ is trained on listener phases and applied to speaker phases, whose faces are dominated by articulation. That is misspecified SBI, the case where Huang et al. (§1, Fig. 1) show neural posterior estimates leaving the prior range.
- "A reading exists after the first window" holds for any feedforward reader.

### P6 (time scales from structure)

As in candidate 1's critique: W = 60 s, τ ≈ 3 h and Γ from 2 s to 6 h are set, not derived. The only structural time scales are the fitted poles, which belong to the estimator.

### Tests

- **T2 is ill-defined.** After whitening, tr Σ_W = p identically. Before whitening it is not GL-invariant: "how much he moves" is exactly what the scaling in GL(p) removes. Replace it with an invariant, for example the innovation log-determinant ratio of the neuromodulation sketch.
- **T1's surrogates cannot detect the noise failure above.** A noise fit can still correlate with events through the bilinear regressors. Add a surrogate that replaces his stream by noise matched to the tracker on the same events, and a T0 item that reports the cosine between the chosen subspace and the top predictable subspace.

## 3. The capability in §4, under the README test

- **Each property has a prior source:**
  - (a) invariance: EA/RA, Kornblith, DSA;
  - (b) completeness: false as built, while the classical complete invariants (Markov/Fliess Gram, Procesi) exist;
  - (c) multiplicative inputs: bilinear identification;
  - (d) inversion into one's own coordinates: Yoshida & Man, Fearnhead & Prangle.
- **No single prior paper I read has (a), (c) and (d) together.** But the combination is a conjunction. Each guarantee is delivered by one stage, and nothing arises from their interaction.
- **The obvious composition reproduces it.** EA-whiten his stream, compute InputDSA App. G.1 features (eigenvalues and |V⁻¹B| of a DMDc fit, with bilinear regressors added), and feed them to a Yoshida–Man own-decoder trained on the agent's own simulations. That has (a), (c) and (d), and through V⁻¹B it sees the event–mode alignment that χ misses.
- **The copy guarantee is the repository's own closure argument for invariant gates,** instantiated at G = GL(p).
- **So the capability is not one "the existing methods cannot" have.** It is what they have when composed. Under Q9 this is a recombination in a new key space, the GL(p) quotient of his stream.

The design's analogy to RoPE is fair in shape: one exact identity on a known computation. But RoPE's identity was new, and the identity here (invariance by whitening) is not.

## 4. Prior work: what I read and what I could not

**Read as extracted full text (sections as stated):**
- Drensky, *Computing with matrix invariants* (math/0506614): §2 (Thm 2.4–2.10) and §3 to Thm 3.4. Matrices only, under GL conjugation; the SO(3) vector invariants appear only in the 2×2 traceless translation.
- InputDSA (arXiv 2510.25943v2): §2.1–2.3, the §5 limitations, App. B, App. G.1 (eq. 49–54) and App. H.
- Ostrow et al. 2023, DSA (arXiv 2306.10168v3): §2.2 and SI §12.
- Kornblith et al. 2019, CKA (arXiv 1905.00414): §2.1–2.3 and App. A–B.
- He & Wu 2019, Euclidean alignment (arXiv 1808.05464): §II (Riemannian distance, RA-MDRM after Zanini et al.) and §III-A to III-C.
- Sagel & Kleinsteuber 2017 (arXiv 1706.04388): §III-A to III-B, on standardisation to O(n) after Afsari et al.
- Lauwers & De Moor 2018 (arXiv 1803.03104): §3.2–3.4, cepstrum as traces of powers, and subspace angles as principal angles between observability spaces.
- Petreczky & Vidal (arXiv 1412.5020): §I and §II, Theorem 1 on the isomorphism of minimal representations of rational series C A_w B.
- Fearnhead & Prangle 2012 (arXiv 1004.1112): abstract, §2–3.
- Huang et al. 2023 (arXiv 2305.15871): abstract, §1.

**Repository material re-used:** yoshida-man-homeostatic-coupling.md, symmetry-no-copy-synthesis.md, foundations/derivation-self-invariant-maps.md (Theorem 6), new-core-search-3-synthesis.md (Directions 2–3, invariant-only reading of the partner, verdict recombination), and the ostrow-2023 and godara-2026 notes.

**Not reached (host blocked or paywalled); nothing above rests on them:**
- De Cock & De Moor 2002 (ftp.esat.kuleuven.be blocked); Lauwers & De Moor read instead.
- Martin 2000.
- Vishwanathan, Smola & Vidal, Binet–Cauchy kernels (papers.neurips.cc blocked; IJCV paywalled).
- Li, Camps & Sznaier 2012, Hankelets (projet.liris.cnrs.fr blocked).
- Afsari & Vidal's own papers (Springer).
- Zanini et al. 2018 directly; read through He & Wu.
- Procesi 1976; Larimore's CVA; Wiskott & Sejnowski's SFA; Baker et al. 2009 on inverse planning.

The CVA and SFA points are standard facts, checked numerically here.

## 5. What, if anything, is new

1. **No new computation.** Record it in candidates.md as: "recombination: per-person symmetric whitening (EA/RA, DSA) + bilinear DMDc + O(r) trace invariants (incomplete) + own-simulator regression inversion (Yoshida–Man, semi-automatic ABC), typed by the repo's invariant-gate rule at G = GL(p)".
2. **What is the candidate's own** is the observation that taking G = GL(p) on his side alone gives the trivial representation on the agent's outputs, so channel copy is impossible on this route for every parameter, while event contingency (his response to the agent's words) is kept. That is a typing decision for this engine, worth keeping as a component *if* it carries information. It is not a mechanism.
3. **Before any hand-off,** fix the estimator and the claims:
   - Replace step 3 by a predictability-ranked reduction (CVA/SFA-type).
   - Add the mixed invariants b_iᵀ w b_j, the intercept and residual invariants, and drop the claim of completeness or the F = 64 bottleneck.
   - State P1 for windows with full-rank Σ_W only, and report how often that holds.
   - Count the tempo-to-face-dynamics route.
   - Repair T2.
   - Make T3's baseline the additive Markov Gram, not χ with L_j = 0.

   With those fixes, T1 tests a GL-invariant system-identification reader fed to an own-simulator inverse: a sensible component, but by then visibly made of existing parts.
