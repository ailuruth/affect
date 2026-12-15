# Critic CCDN1, round DN: mathematics and internal consistency, with originality and expressivity

Critic CCDN1, round DN (a deepening round at half pace), 2026-12-15. My angle (00-brief.md, Critique):
- **(a) Mathematics and internal consistency:** shapes, well-definedness, claimed derivations and special cases re-derived, stability, and what is learned versus set.
- **(b) Originality against prior work read in the original:** what is new, and expressivity against attention, SSMs, memories and each field's own standard operations.

## Summary table

| Design | Serious | Minor | Fatal |
|---|---|---|---|
| DN1 one causal typing (set, read, outside) for the join's one Fisher object | 4 | 8 | no |
| DN2 one dominance memory, typed by what feeds each channel | 3 | 10 | no |

**Most original: DN1.**
- Its memory member is now the Fisher information of (θ, o) about a latent place, 𝔐 = E_{θ|D}𝓘_o^θ. That is the complete-data information when her uncertainty about the consequence law is treated as missing data.
- Used as a memory's comparison metric, with a background in the record and a re-measurement floor, it loses a distinction only where her own data flattened the law. It keeps distinctions at the prior's roughness where she has not lived, and it gives them back as tempering widens the posterior.
- The expected Fisher information is classical in Bayesian design (S2, m8). What I found no prior use of is its use for comparing moments of a life, with the floor and the background.
- The claim holds only for local consequence priors (S2), and the body criterion needs one more repair (S1).

**Boldest: DN2.**
- It gives the dominance memory a channel type that can hold how far *her own state* once went (type S), beside exact rate-independence for outside input (O) and a stated bound for her body (E).
- It splits creep into a part her life can teach (fitted class) and a part it cannot (slow class), and puts the operator's two switches only in the second part, as two independent coordinates.
- The cost of that boldness: no per-sample reading of him exists in the line, so O on his sector is empty as built (S1). The horizon is not sharp (S2). And the S type's bound fails in exactly the case that motivates it (S3).

**Read (binding).**
- Round DN's 00-brief.md; problem-core-operation.md; /home/user/affect/brief.md (Goal, Long-term goal, Principles 1–10); report.md's summary after round DM and Report 115.
- DN1 and DN2 in full.
- critic-CCDM1.md in full (format and predecessor). round DL's 00-brief.md for the "Fields used so far" list.
- By ripgrep and head: DA5 and DB4 (the line's reading of him: DB4's read is a tempered SMC filter inside the tick, with a prior from her own habit at a latent z_b and fixed-lag smoothed statistics). This matters for DN1 S3 and DN2 S1.

**Primary sources checked this session (web search records; nothing downloaded):**
- **Overstall, *Properties of Fisher information gain for Bayesian design of experiments*, arXiv 2003.07315 (record).** It reports that Walker (2016) proposed a Fisher-information-gain utility whose expected utility is the prior expectation of the trace of the Fisher information. It cites Chaloner and Verdinelli (*Statist. Sci.* 10(3), 1995) as the decision-theoretic frame. So "Fisher information averaged over the law of θ" is a standard object in Bayesian design. DN1 must credit it (m8).
- **Che et al., *Recurrent Neural Networks for Multivariate Time Series with Missing Values* (GRU-D), *Sci. Rep.* 2018, arXiv 1606.01865 (record).** It uses masking and time-since-last-observation, and a learned decay that blends the last observed value with the empirical mean, on both inputs and hidden state. That confirms DN2 §10's contrast: a GRU-D gap moves the state, while a DN2 gap at λ = 0 is the identity.
- **Kuhnen and Krejčí's hysteresis-and-creep operators (records on the Krejčí archive pages).** Creep is a separate linear operator, the solution operator of an ODE with a given eigenvalue, added in parallel with the hysteresis operator. That confirms DN2 §2.5's contrast: in DN2, creep is a drift inside one sweeping process.

**No validation.** I ran no simulation of her, no scripted partner, gate or benchmark. The equation checks are in /tmp/claude-0/CCDN1/chk.py and chk2.py, with output in chk.out and chk2.out. Each evaluates a quadratic form or singular values on a fixed map, a Gaussian-process or Bayesian-polynomial posterior moment in closed form, a 1-D Fisher information by quadrature, a weight sum, a Laplace transform, or an operator identity on fixed or random numbers.

| Id | What | Result |
|---|---|---|
| Q1 | DN1's return-side criterion on a **curving image**: one command, two returns, J(u) = 3[cos u; sin u] | 𝒜̄ eigenvalues 4.50, 4.50. At u₀ = 0.7, f = the local cokernel has fᵀ𝒜̄f = 4.50 and max over the cell fᵀ𝒜f = 0.09, 0.79 and 0.95 at half-widths 0.1, 0.3 and 0.33, so **every cell of half-width < 0.34 is "flat"**, while the percept moves at speed 3 everywhere |
| Q1b | the ordered-spectrum criterion (S1's repair): resolved if E_ref[σ_k²] ≥ 1, flat on R if σ_k(M(u)) < 1 throughout R | curving image: none; CCDM1's N2 rotating kernel: none; sigmoid plateau: both ends flat (k = 1); linear: none |
| Q2 | posterior E[f′²] after flat data on [−3, 3]: local prior (GP, ℓ = 0.7) against a global parametric block (cubic, Bayesian) | GP: 0.018, 0.026, 2.041 and 2.041 at z = 0, 2.5, 6 and 10 (prior 2.041). Cubic: 0.0003, 0.002, **0.097** and **0.78** (prior 1, 378, 11809 and 90401). Under a global block, **unlived places inherit the lived flatness** |
| Q3 | DN1 P4's border sharpening (two stretches at ±1, B = 0.15, Σ = 0.3) against w_b and the background's variance | background variance 400: peak 5.10, 6.64, 8.35 and 10.89 at z = 3.05, 3.35, 3.65 and 4.00 for w_b = 0.2, 0.05, 0.01 and 0.001; z = 3 gives 3.35 at w_b = 0.05 (reproduces P4). Background variance 9: peaks 3.34 to 8.39, at z = 2.80 to 3.85 |
| Q4 | data processing when the reading carries her own state: r̃ = χ + s, where χ's law does not depend on R and s does | KL(χ) = 0, KL(r̃) = 0.125 |
| Q5 | slab weights 4^{−d} per slab, 2^d per depth | sum 2.0 from d = 0, 1.0 from d = 1 |
| Q6 | DN2: kept fraction under M-keep (1) against M-drain with a slab on [λ_min, λ_H) at creep times up to the horizon E | λ_min = 0.01/E: 0.884, 0.785 and **0.628** at E/4, E/2 and E. λ_min = 0.5/E: 0.477 at E. A rate just below λ_H keeps e^{−1} = 0.368 |
| Q7 | incremental gain of the play (r = 1; spike 2 against 2.1, then baseline 0.5) | ‖Δu‖₂² = 0.01; ‖Δp‖₂² = 9.9 (T = 1000), 99.9 (T = 10000); sup\|Δp\| = 0.10 = sup\|Δu\| |
| Q8 | DN2 glitch lemma at radii r ≥ h with p already held low (h = 3, b = 0.2) | r = 3.0: −2.80 → 0.00; r = 3.1: −2.90 → −0.10 (moved) |
| Q9 | four-point rainflow on paths closed at the maximum against sublevel H₀ bars plus the global range | 300/300, residue of length 3 |

None models her, another party or a situation.

---

## 0. What the round settles, and what it newly breaks

**Settled (re-derived).**
- **DN1 §3.1, the object.**
  - θ ~ π(θ | D) does not depend on x, so 𝓘_θ(x) = 0. The chain rule gives 𝓘_{(θ,o)} = 𝓘_θ + E_θ𝓘_{o|θ} = E_θ𝓘_o^θ. Correct.
  - The other order gives 𝓘_{(θ,o)} = 𝓘_o + E_o𝓘_{θ|o} ≽ 𝓘_o (the predictive). Correct.
  - CAP holds per θ because ξ | x does not involve θ. Correct.
  - So 𝔐 is the complete-data information with θ as the missing part, the ceiling side of the missing-information decomposition. That fits the body member, which also uses a complete-data form now (S4).
- **DN1 §5.2–5.3, the floor and the cue.**
  - For a Gaussian record of width P, y | z ~ 𝒩(Pz/(P + Σ_s), PΣ_s/(P + Σ_s) + Σ_cue). So 𝓘_y = (P/(P + Σ_s))²/(PΣ_s/(P + Σ_s) + Σ_cue), with flat-record value (Σ_s + Σ_cue)⁻¹. Correct.
  - Floor: dE[ζ | z, y]/dy = Cov(ζ | z, y)/Σ_cue ≥ C_min/Σ_cue, and Var(y | z) ≥ Σ_cue. With Chebyshev's association inequality, Cov_y(E) ≥ C_min²/Σ_cue, so 𝓘_y ≥ C_min²Σ_s⁻²Σ_cue⁻¹. Correct.
  - With B_s ≽ Σ_s, C_min ≥ (2Σ_s⁻¹ + Σ_cue⁻¹)⁻¹, which is life-uniform. Correct.
  - The background component's posterior covariance is larger than any lived component's, so it does not lower C_min. The floor survives the background.
- **DN1 §4.2, the cone null.**
  - If ψ ∈ H⁰_R, then for each net direction f either fᵀ𝒜̄f < 1, or some u ∈ R has the form ≥ 1, and its grid neighbour has it ≥ 1 − ℓh. So H⁰_R ⊆ N_R.
  - A rejection gives some f with fᵀ𝒜̄f ≥ 1 and the form < 1 on R.
  - D_R ≥ sup_{N_R}L because N_R ⊆ N̄_f ∪ ⋃N_{u,f} for every f.
  - All correct. CCDM1's S4 is closed, but the criterion it tests has a new hole (S1).
- **DN1 MONO-R.** With W block-diagonal, the (c, c) block of 𝒜 is 𝒜_c. So for f = (f_c, 0) the form is unchanged. Correct, and trivial once the criterion is "∃f". What it actually says is that **the return-side criterion is monotone non-decreasing in returns**: added returns can only add flat cells (S1).
- **DN1 P4 and P6** are reproduced: 3.35 at z = 3 with w_b = 0.05 (Q3); the GP's prior roughness 1/ℓ² = 2.04 and its falls on lived flat data (Q2).
- **DN2 §2.6.** The identity is clamp(1·p + 0, −∞, ∞), so gaps stay inside SCAN-λ's semigroup. Correct.
- **DN2 §3.1 RI-O.** It holds at a fixed version whenever u_t is a fixed function of the current admitted sample. Correct as a statement. Whether such a reading of him exists is S1.
- **DN2 §3.6, the carried sum.** At the witness tick the clamp moved p, so p_σ = u_σ + ςr. Between σ and t the recursion is affine, so p_t = (Πβ)(u_σ + ςr) + w′ᵀV_t. Correct, given a stable witness (m5).
- **DN2 §3.7.** The mixture of independently clamped components is exactly m₀Σπ_ce^{−λ_cΛ} between pushes, and one play run at the expected β is not (Jensen). Correct.
- **DN2 §3.8, the rainflow–H₀ lemma.**
  - (a) A pop gives x₁ ≤ x₃ and x₄ ≥ x₂. The component born at x₃ meets the older one at x₂ (elder rule, with a fixed tie-break), and removing the pair deletes only that bar. Induction works on any pop order.
  - (b) On a path closed at M, a residue that admits no pop has expanding ranges and starts from M, so it has length 3, and the strict global minimum cannot be popped.
  - Counting: pops equal valleys minus one, which equals the finite bars. Correct, and Q9 confirms it in 300/300. I accept the proof as written; it needs a tie-break sentence for equal reversal values.
- **DN2 §3.5, glitch lemma, under its premise.** With p ∈ [−b, b] and b < r < h, the spike sets p = h − r, and a baseline that visits −b then caps p at r − b. So p_r = min(h − r, r − b). Correct; the premise is narrower than it reads (m3).

**Newly broken or open.**
- **DN1:**
  - the return-side criterion is vacuous when the image of her forward map curves (S1);
  - "unlived regions keep the unlived value" and "forgetting returns distinctions" need a local consequence prior and site-local tempering (S2);
  - scoring through her learned reading is a coarsening, and a valid null, only if that reading is per sample and free of her state; the line's reading of him is neither (S3);
  - the asymmetry now comes from using two different sides of the decomposition, and needs the argument that actually derives it (S4).
- **DN2:**
  - the O type on his sector has no per-sample reading to run on (S1);
  - "rows differ only below the horizon" fails near 1/E (S2);
  - RD-S's contraction premise fails for a multistable latent, the case that motivates the S type (S3).

---

## 1. DN1: one causal typing for the join's one Fisher object

### 1.1 Strongest form

**The object.** One information, 𝔐(x) = E_{θ|D}𝓘_o^θ(x) = 𝓘_{(θ,o)}(x), about a place whose true position ξ is latent, with every coordinate typed by its causal relation to its latent:
- **set:** she is a parent of ξ;
- **read:** ξ is hers, and the coordinate is a child of ξ through one of her channels;
- **outside:** ξ is outside her, and a declared map delivers the coordinate.

**Three consequences of the types.**
- **Set places.** Their returns are of other types, so the member is a pullback and may fold. Folds are stated on the return side, against a generic average, over one cone, with an exact complement null. Units sit there.
- **Read places.** The place is a channel's output, so the channel's re-run is a return. The member has a floor that is life-uniform with B_s ≽ Σ_s and a measured cue.
- **Outside coordinates.** They have no member. They enter anything only through her learned reading R_L ∘ h_F, so a contingency test scores what returned in her own coordinates.

**The memory member** narrows where she lived and nothing different followed, however broad the stretch, through the posterior-averaged consequence term. It keeps the prior's roughness where she has not lived, sharpens where futures diverged, and its distinctions come back as tempering widens the posterior. The record has a learned background, so the read is taken against 𝔐_bg and unlived regions keep the unlived value.

**The rest.** A conformal per-group detector, corrected slab weights, an onset-lag family, and every switch row written side by side across both compartments.

**Count:** 2 write rules, 2 kinds of state, 4 commit laws, 3 tick laws, nothing new.

**Its strongest fact** is §5.4 with §3.1: one chain-rule identity turns "how differently would a law I might be living in answer here" into a member of the same Fisher object. It answers CCDM1's "a broad lived plateau does not narrow" without a new constant. P6's 2.04 → 0.064 is right under a local prior.

### 1.2 Serious

**S1 (serious; §4.1, Prop. MONO-R, §10 "a posture-dependent body cannot fool"). The return-side criterion is vacuous when the image of the forward map curves: the cokernel turns with posture, 𝒜̄ is full rank, and every small cell is "flat" along the local cokernel. This is CCDM1's S1, transposed from the command side to the return side.**
- **The construction.** Whenever the return dimension d_c + d_p (+ d_r) exceeds the rank of J(u), every posture has return directions with fᵀ𝒜(u)f = 0: the cokernel of J(u). When the image turns with posture, as any curved percept manifold does, the box average 𝒜̄ is full rank, so every unit f is "generically resolved".
- **The failure.** In any cell small enough that the local cokernel barely turns, fᵀ𝒜(u)f < 1 throughout, and the cell is certified.
  - Q1: one command, two returns, J = 3[cos u; sin u]. Every cell of half-width < arcsin(1/3) ≈ 0.34 is certified, while the percept moves at constant speed 3.
  - DN1's own P1 checks only the kernel case (d_c < d_u), where no cokernel exists.
- **Why MONO-R makes it worse.** MONO-R is true, but because the criterion is existential it means that each added return adds cokernel directions. Plant reads, which MONO-R invites, raise the return dimension and so guarantee a cokernel at every posture. A face's return space (many perceived features) plus plant reads will typically exceed the command rank. The cost claim "cheaper wherever d_u > d_c + d_p" points the same way: the case DN1 expects cheap is the one where the hole opens.
- **Repair (keeps return-side certification, P1 and P1b; Q1b).** State flatness on the **ordered singular values** of M(u) = W^{−1/2}J(u)Σ_u^{1/2}, which are invariant to rotations of both the kernel and the cokernel:
  - generically resolved order k: E_{u∼λ_ref}[σ_k(M_ψ(u))²] ≥ 1;
  - R flat at order k: σ_k(M_ψ(u)) < 1 for every u ∈ R;
  - the null: ∀k, either E[σ_k²] < 1 or ∃u ∈ R with σ_k ≥ 1.
  - Weyl's inequality makes u ↦ σ_k Lipschitz with the same ℓ_ψ as ‖M‖, so the grid-and-margin containment and D_R carry over verbatim, with k in place of f. No net on the return sphere is needed, so the cost is polynomial in the return dimension (m4).
  - Q1b: the curving image, CCDM1's rotating kernel and the linear map certify nothing; the sigmoid's two ends are certified.
  - The unit's direction is read from the k-th singular vectors at the cell. Shown, felt or mixed (§4.4) is then read off the left singular vector's split between c and p.
  - A partial plateau (one muscle group saturated while others act) is σ_k dropping at k = 2 while σ₁ stays.

**S2 (serious; header "unlived regions keep the unlived value", §5.4, "forgetting returns distinctions", §12 F3). The posterior-averaged consequence term returns to the prior's roughness at unlived places only if the consequence blocks have a local prior, and distinctions come back with age only if tempering is local to sites. Under a global parametric block, lived flatness is carried to unlived places, and CCDM1's S2 comes back through θ.**
- **What P6 shows.** The claim for a stationary-kernel GP, whose posterior at a distant point equals its prior.
- **What a global block does (Q2).** A cubic Bayesian block fitted to flat data on [−3, 3] gives E[f′²] = 0.097 at z = 6 and 0.78 at z = 10, against prior values of 11809 and 90401. Its parameters are pinned everywhere by data from one region, so unlived places look lived and flat. A neural consequence block under a Laplace or ensemble posterior behaves the same way, more or less, depending on its architecture. That is not a property the design controls.
- **Tempering.** "Tempering widens the posterior over stretches she has not revisited" needs the tempering to act per site or per region. A global power posterior widens everywhere equally.
- **The prior's roughness is a constant.** In unlived regions, the ratio of the consequence term to the floor is set by π₀'s scale hyperparameters. Unless they are fitted, this is CCDL1's hidden relative constant again.
- **Repair (keeps §5.4).**
  - (a) State as a structural condition, argued, that the consequence blocks used inside 𝔐 carry a **local** posterior: a stationary-kernel GP layer, local experts gated on key space, or a last-layer Bayesian head on local features, with its posterior over each region driven only by that region's data.
  - (b) List π₀'s scale hyperparameters as learned by type-II likelihood on need-free sites (ϑ_N's density row), so the unlived value is the roughness she has met on average, not a set number.
  - (c) Make tempering per site (the store already carries tempered weights per site), so "forgetting returns distinctions" holds where she has not revisited.
  - (d) Add the read: E_θ𝓘_c at tape-drawn unlived keys against π₀'s value (F3 has this already), and make it a design condition rather than only a read.

**S3 (serious; §2.2 NO-O, §6.1 "data processing", P7, §6.2 validity). Scoring through R_L is a coarsening, and keeps the contingency null valid, only if R_L is a fixed per-sample map of the response. The line's reading of him (DB4) is a filter, with a prior from her own habit at a latent in her state chart and fixed-lag smoothing. Its output depends on her state and history, so the data-processing inequality fails, and her own state's dependence on whether her consequence entered R can reject the null.**
- **DPI's premise.** KL(r̃ in R ‖ out) ≤ KL(h_F(χ) in R ‖ out) requires r̃ to be a (possibly randomised) function of χ alone. If r̃ = R_L(χ, s), with s her state or the filter's carried population, and s's law differs between in-R and out-of-R windows, KL can rise from 0. In Q4 it goes from 0 to 0.125. P7 checks only fixed linear maps.
- **Validity.** H⁰_{R,χ} is stated for the law of r̃. A response family whose law does not depend on R then fails H⁰ in r̃ through s, so the e-process rejects and certifies a "contingency" that is her own reading's dependence on her state. EXEC conditions on what she set, not on what her reading carries.
- **Repair (keeps NO-O and Principle 3; shared with DN2 S1).**
  - Define one **per-sample, state-free, version-frozen reading** R_L^ps for tests and for O-type memory channels: the single-frame posterior mean of DB4's likelihood under her need-free habit prior at the reference law ν_ref (not at her current state), with no carried population, frozen at the evaluator snapshot (U1). It is still her generator inverted, so Principle 3 holds.
  - Then the DPI holds and the null's validity is DM1's.
  - The filtered reading (DB4's) stays the reading for knowing and acting.
  - Alternative: keep the filtered reading and add every state input it carries to the conditioning set (as regressors under EXEC), stated as a coverage hypothesis in row 8.

**S4 (serious; header "three facts follow from the types and from nothing else", Prop. TYPE (a)–(b), §3.2's table "one object"). The asymmetry now comes from using two different sides of the decomposition: the place-side Fisher information for read places, and a return-space complete-data sensitivity 𝒜 for set places. "No set-type child" does not produce the fold. The derivation that does exist is a different one, and DN1 should state it.**
- **Why TYPE (a) does not derive it.** CCDM1's S3 stands as a statement about the place-side member. Plant reads are R-type children of ξ_u that measure it fully, so 𝔐_body(u) on the place side has a floor whether or not any return is set-typed. DN1 avoids the floor by no longer testing 𝔐_body(u) at all. It tests 𝒜(u) on the return side, which is not information about u and cannot have a floor. So the fold comes from the form chosen per type.
- **The derivation that works.**
  - Under EXEC she knows a set place exactly. The question for her is not "where was I?" but "does what returns move when I move here?". That is the return sensitivity 𝒜 (or its spectrum, S1), which may fold.
  - A read place is not known to her: ζ must be inferred, so the question is the information about the place, which contains the channel's re-run and is floored.
  - Outside coordinates have no latent of hers to infer.
  - So the type decides *which question* is asked, and the question decides which side of the one decomposition is used. That is a real derivation, and it is also the reason the choice of returns cannot be argued away: for a known place, information about the place is moot.
- **Repair.** Restate Prop. TYPE with this argument. Call 𝒜 "the complete-data sensitivity of the returns, the question a known place asks", not "a member of 𝔐". Keep the claim of one object as "one decomposition, whose side is chosen by whether the place is known". 𝔐_mem is itself a complete-data form with θ missing (§0), so both members then sit on the complete-data side, which is a cleaner unity than DN1 claims.

### 1.3 Minor

- **m1 (§5.1, the lived border).** The fact is right (Q3 reproduces 3.35), but the border's **height and position are both w_b's**:
  - with background variance 400, the peak runs 5.1 → 10.9 and moves from z = 3.05 to 4.00 as w_b runs 0.2 → 0.001;
  - the background's width moves it too.
  - It is a responsibility switch between two mixture components, so its location goes with log w_b.
  - **Repair:** read the border's location and height against w_b and against p_bg's spread, beside F2. Say "sharpening scales with the log-ratio of lived to background density at the edge", not "more sharply the smaller w_b" alone.
- **m2 (§5.4, P6).** P6 uses E[f′²]. The actual 𝓘_c^θ of a noisy consequence about a latent place is a saturating function of f′² (it is CAP-bounded), so E_θ𝓘_c^θ ≤ 𝓘(E f′²)-type orderings hold by concavity, and the GP numbers are an upper proxy. **Repair:** say so; the qualitative claims stand.
- **m3 (§4.1, row 3 of §1).** "The observed form (𝒜 + I)⁻¹" should read 𝒜(𝒜 + I)⁻¹ = I − (𝒜 + I)⁻¹; (𝒜 + I)⁻¹ is the posterior-covariance ratio. Thresholding 𝒜 at 1 equals thresholding 𝒜(𝒜 + I)⁻¹ at ½ only on eigenvectors.
- **m4 (§4.2, §10 cost).** A net on the return sphere has a covering number exponential in d_c + d_p, so the cost claim inverts for a face's return space plus plant reads. **Repair:** S1's spectrum criterion needs no net: one SVD per grid point per ψ.
- **m5 (§2.2, the generic chart).** h_F′·J_F = J̄_F is not well defined when an output coordinate depends on several inputs, since J_F is then a row and different inputs with the same output have different J_F. It also diverges where J_F = 0. **Repair:** h_F′(y) := ‖J̄_F‖/E_ref[‖J_F(x)‖ | R_F(x) = y], a conditional expectation that is well defined and monotone, capped at saturation with the share read (§4.3). Say that a per-coordinate chart cannot undo a front end's cross-coordinate distortion.
- **m6 (§7.1, the detector).**
  - The CUSUM form (a maximum over restart points) is not a test martingale, so Ville's inequality bounds false alarms only for the plain power-mixture product. For the CUSUM form the guarantee is an average-run-length bound (e-detectors; Shin, Ramdas and Rinaldo, prior reading).
  - Conformal p-values are independent and uniform only if the log-factors are exchangeable. Response windows that overlap or carry his held state are dependent even when stationary.
  - **Repair:** state the ARL guarantee for the CUSUM form. Take factors on windows separated beyond the response block's mixing horizon, or condition on held marks first (§6.2 already adds them), and list exchangeability of the factors in row 8.
- **m7 (§6.4, P8).** 4^{−d} per slab with 2^d slabs sums to 1 only from d = 1 (Q5: 2.0 from d = 0). **Repair:** start depths at 1, or use 4^{−d}/2.
- **m8 (§3.1, §11, attribution).** E_θ𝓘^θ is the expected Fisher information of Bayesian design. Walker's (2016) Fisher-information-gain utility is the prior expectation of its trace, in Chaloner and Verdinelli's frame (records via Overstall, arXiv 2003.07315). The van Trees (Bayesian Cramér–Rao) inequality averages Fisher information over a prior in the same way (prior reading). **Repair:** credit them beside Wycoff, Binois and Wild. The new part is its use as a comparison metric about a latent place of a life, with the re-measurement floor and the record's background.

### 1.4 Hand-coding and switches
- Nothing is named. χ_Tc is typed as word features and never a classifier score. Persons are an enrolment slot read only by K4's scope.
- The §6.6 K4 table decides no reading. "Under every reading, no structure test scores his face as an outcome except under D172" is a placement fact, not a choice.
- §13's rows are side by side, and none is called the reference. The `ache.ages` placement fact (comparison geometry, not content) chooses no cell.
- X-cont gated ‖ ungated decides nothing.
- §6.5's "χ_W close to empty on today's setup" is a Principle 8 fact, with no number.

---

## 2. DN2: one dominance memory, typed by what feeds each channel

### 2.1 Strongest form

**The bank.** The relaxed play bank stays the line's one memory that forgets by dominance, in one semigroup at every creep rate and across gaps (SCAN-λ, with gaps as the identity). Each channel carries an input type, and the type decides which statement about duration holds for it:
- **O:** exactly rate-independent in the outside path, as she reads it per sample;
- **E:** rate-dependent only through her body's step response, saturating at a settling time;
- **S:** her own state's extremes, rate-dependent through the filter's settling, re-filtered at witnesses.

**Admission.** A memoryless confidence gate turns low-confidence samples into gaps, which the operator already ignores. Every proposition survives. A glitch lemma and a noise lemma say what one extreme does.

**Creep.** It splits into a fitted class (rates her life can teach) and a slow class (a spectrum below the horizon). Class membership is a tested move with learned odds.

**Switches.** `mourn.drains` sets the slow class's spectrum shape, and `ache.ages` (its memory-ageing reading) sets the clock across gaps longer than any she has lived. Both are scoped by source, with nine distinct joint cells, strict cells written apart, and an argued structural prior out of scope.

**Proofs and joins.** The rainflow–H₀ lemma is proved. Hysteron coordinates are keys in DN1's metric.

**Count:** 2 write rules, 2 kinds of state, 4 commit laws (none new), 4 tick laws, 1 true-state compartment.

**Its strongest fact** is §3.3(a) with §3.1. For every type the operator is exactly rate-independent in its own input's path. So *where* duration enters is located exactly: nowhere for O, through the sector's step response for E and S. The D1 bound makes that a number, T_ε. With ADMIT this answers CCDM1's S1 and S2 without losing a proposition.

### 2.2 Serious

**S1 (serious; §2.2 O "R_L applied per sample", §2.1 "for F, the inversion of her own generator, DA5/DB4", §3.1, §9.1 item 1). The line has no per-sample reading of him. DB4's read is a tempered SMC filter inside the tick, with a prior from her habit at a latent z_b in her state chart and fixed-lag smoothed statistics. By DN2's own rule ("a reading with temporal context … is typed S") it is S. So the O type on sector F is empty as built, and RI-O, the central exact statement, has no reading of him to hold for.**
- Two cases:
  - If O channels read DB4's output, its prior and its carried population make u_t depend on the past, and dwell enters through the filter. RI-O is then false on F.
  - If they read something else, DN2 must say what.
- On W (the non-social world), a per-sample reading may exist. On F the design's Principle 3 claim ("held in her coordinates") and its exactness claim cannot both hold with the reading the line has.
- **Repair (keeps RI-O and Principle 3; the same object as DN1 S3's repair).**
  - Define R_L^ps: the single-frame posterior mean of DB4's likelihood under her need-free habit prior at ν_ref, with no carried population and no state input, version-frozen per evaluator snapshot. It is her generator inverted, so the held marks are in her coordinates, and it is a fixed function of the current sample, so RI-O holds exactly.
  - DB4's filtered reading of him becomes an S-type input (source F) with its settling bound, so §5.1's Sc-direct already covers it.
  - State the cost: where her generator is not injective, R_L^ps averages over the fibre, and the read is the fibre's spread.

**S2 (serious; §4.1 "a rate below leaves no shape", §5.2 "rows differ only below the horizon … no row moves a quantity her life can teach", §5.3). The horizon λ_H = 1/E is not an identifiability boundary. A slab rate just under λ_H keeps only e^{−1} = 0.37 of a mark over the longest lived stretch. So M-keep and M-drain predict different decays inside her data, and the class-move test's outcome depends on the row.**
- **The numbers (Q6).** Over the longest lived stretch E, M-keep keeps 1.0. M-drain with a slab on [0.01, 1)/E keeps 0.884 at E/4, 0.785 at E/2 and 0.628 at E. With a slab on [0.5, 1)/E it keeps 0.477 at E. Those are decays her readers' score can see.
- **Exact sharing is impossible.** The kept fraction L(Λ) = ∫e^{−λΛ}dπ(λ) is completely monotone, hence real-analytic on (0, ∞) (Bernstein). Two rows whose L agree exactly on [0, E] agree everywhere. So "rows differ only beyond the horizon" can only mean "rows are indistinguishable on [0, E] to within what her data resolve". That is the classical ill-posedness of inverting a Laplace transform, and it is the real reason the switch has a place here.
- **Repair (keeps the two-class design and the switch placement).**
  - Define the horizon by detectability: δ_det is the smallest kept-fraction deficit over E that the class move can detect at her sample size, a hyperparameter of learning tied to the KEEP-S level. Then λ_H,τ := −log(1 − δ_det)/E_τ (≈ δ_det/E_τ).
  - Require every row's slow-class spectrum to satisfy 1 − L_row(Λ) ≤ δ_det on Λ ∈ [0, E_τ]. Rows then differ only in their continuation beyond E.
  - Restate §4.1 as "the data identify L on [0, E] up to δ_det; its continuation is ill-posed", citing Bernstein's theorem.
  - The nine cells and the strict cells keep their meaning.

**S3 (serious; §3.3 set-up "let it contract at rate γ_y", RD-S, §3.4 citing alternative stable states, §7.4 "the same budget covers it"). RD-S needs the line's filter to be incrementally stable. The S type is motivated by mood as a system with alternative stable states (van de Leemput et al.), and a multistable latent is not contracting: a longer dwell can carry z̃ into another basin, and the difference never decays. In the case that motivates the S type, RD-S gives no bound and T_ε is undefined.**
- **Why.** Two trajectories under the same input, started in different basins, stay apart, so M_ye^{−γT} has no finite γ across basins. RD(b)'s saturation is a within-basin statement.
- **Repair (keeps the S type and its read).**
  - State RD-S per basin: contraction with a local rate γ_b inside basin b, and T_ε per basin.
  - Name basin crossings as the events through which dwell reaches an S channel without bound. Read them as a fact (the share of S-channel pushes that follow a crossing), never as a part.
  - Or restrict S inputs to coordinates with a certified incremental-stability margin (the line's small-gain budget gives one), and type the rest "S, unbounded", with the fact written beside `own.time`.
  - Either way §3.3(d)'s read (T_ε per channel) is kept, with "∞ across basins" allowed.

### 2.3 Minor

- **m1 (§7.4, stability).** The play's incremental gain is 1 in sup norm but unbounded in ℓ²: a perturbation of 0.1 at one tick leaves a held difference forever (Q7: ‖Δp‖₂² = 9.9 at T = 1000 and 99.9 at T = 10000, against ‖Δu‖₂² = 0.01). So a Zames small-gain argument must be stated in ℓ∞ (the setting of hysteresis-in-the-loop results such as Logemann and Ryan's; prior reading). **Repair:** say the line's budget is the ℓ∞ incremental gain, and check that the rest of the loop's gains are stated in that norm.
- **m2 (§3.3(b)).** sup_t|y_T(t) − y_{T′}(t)| compares paths of different lengths, so it is not well defined. **Repair:** use the Fréchet distance (the infimum over reparametrisations of the sup), which the play respects because it is rate-independent in y. The contraction bound then gives ≤ ε for T, T′ ≥ T_ε.
- **m3 (§3.5, the glitch lemma's premise).** "p inside the baseline band" excludes the common case of a curve holding an old opposite mark.
  - A spike of height h moves every radius with p_r < h − r, including radii r ≥ h. With p held low, it wipes the old mark (Q8: r = 3.0, −2.80 → 0; r = 3.1, −2.90 → −0.10).
  - So a glitch also erases held history at radii above its height.
  - **Repair:** state the lemma as "the spike moves exactly the radii with p_r < h − r". ADMIT's value is then larger than §3.5 says.
- **m4 (§3.5, the noise lemma).** Maxima do not ratchet, but at radii between the noise's typical half-range and half its running range, the curve is set by rare extremes. It holds the latest excursion of range ≥ 2r until a comparable opposite one. That band of radii grows like σ√(2 log T). D4 is one path. **Repair:** state the lemma for 2r below the noise's typical range, and add the fact and a read (held radii against the running range).
- **m5 (§3.6, the carried sum).** Exactness needs the witness to be stable under w′: no clamp under the new direction in (σ, t]. That cannot be checked from V. **Repair:** carry each curve's minimum slack, min_{s∈(σ,t]}(r − |p_s − u_s|), as one scalar in kind 2. Re-evaluation is then certified exact whenever ‖w′ − w‖·sup‖Φ‖·(1 + Πβ) is below the slack.
- **m6 (§2.3, θ fitted).** Under any retention row but A-life, a change of θ_σ makes P inconsistent with the new gate beyond the retained window. A newly admitted sample might have moved a clamp, and REPROJ covers changes of w, not of admission. **Repair:** freeze θ per channel at registration (part of the evaluator snapshot), apply new θ only forward, and bound the inconsistency by the glitch lemma's radii.
- **m7 (§2.4, CLOCK).** G_σ is a running maximum. Say that CLOCK uses its value at the tick (causal), and that replay under A-life must reproduce that history, not today's G_σ.
- **m8 (§2.2, deeper layers).** "O ≺ {E, S}" with "the join of its parents' types" is a partial order with no join of E and S. **Repair:** add the top element E∨S, with the rate statement of the slower parent, the union of sources, and T_ε the maximum.
- **m9 (§8.5, hysteron keys).** Σ_h̄ := δ²/3 + witness-loss variance (+ ε_S²) is zero for an E or O channel under A-life with a stable witness. The floor then diverges along those coordinates, which is CCDM2's point again. **Repair:** add the input's read uncertainty propagated through the play, as DN1's KEY-R says. The play is 1-Lipschitz, so the propagated Σ is at most the input's. Drop "a fourth causal type" in favour of KEY-R's "inherits its inputs' type" (§4 here).
- **m10 (§10, attribution).** The GRU-D contrast is right, as checked in the record (Che et al. 2018: masking, time since last observation, learned decay toward the empirical mean on inputs and state). The Kuhnen–Krejčí contrast is right (creep as a separate linear operator with its eigenvalue). Move both from "prior reading, not re-checked" to "checked". "The S type is a second, slower belief about where her belief has been" is an apt reading of (STEP) on a posterior's path; say it is an illustration.

### 2.4 Hand-coding and switches
- Nothing is named. The two illustrations (§3.4, §5.3) are marked.
- "His" is sector F, the line's typing since K4. Admission reads a tracking confidence, not content. The scopes are sources, not situations.
- No switch is decided:
  - M and A rows are side by side, and the strict cells are labelled.
  - §5.4's out-of-scope prior (atom only, ρ_long = ρ̂, W-fall) is a structural choice for channels that are neither switch's domain under Sc-direct, argued by reversibility. Under Sc-reach those channels fall in scope and the rows apply, so the choice cannot pre-empt `mourn.drains`.
  - S2's repair changes where the rows may differ, not which row holds.

---

## 3. Originality and expressivity against prior work

**DN1.**
- **Against Bayesian design and Bayesian estimation theory** (m8). The expected Fisher information E_θ𝓘^θ (Walker's utility, the van Trees bound) is standard. New: its use as a memory's comparison metric about a latent place, with the record's background and the re-measurement floor, such that distinctions fall exactly where her data flattened a local consequence law. I found no prior use of that combination.
- **Against active subspaces** (Wycoff, Binois and Wild, as DN1 checked): the nearest object is the posterior-averaged gradient outer product of a scalar response. DN1's object is the Fisher information of a whole consequence law plus a re-measurement, about a place. DN1's own table is accurate.
- **Against quantal theory and the uncontrolled manifold.** A return-side plateau against a generic average is Stevens's idea stated in her resolution. With S1's repair it becomes a singular-value drop of the scaled forward Jacobian, which I have not seen used as a certified unit criterion. It sits close to the singularity theory of smooth maps (folds as rank drops of the differential), which is a field the line has not used. See §5's DO2.
- **Against attention, SSMs and memories.** Retrieval is Nadaraya–Watson attention in a position-dependent metric. Against W_QᵀW_K it adds a floor (injectivity), a background (an unlived notion) and narrowing driven by consequences. SSMs, fast weights, NTM and Hopfield carry no comparison metric, so the table in §11 is right that this is a geometry, not a transition. **State expressivity: none added, by the slot.**
- **Against conformal change detection.** The usage is correct, with m6's guarantee type.

**DN2.**
- **Against Frydrych 2026** (Preisach attention, CCDM1 confirmed its abstract): DN2 adds typed inputs, admission, two-class creep inside the step, birth by test and re-evaluation across versions. These are differences of construction and bias, not of reach.
- **Against ReLU and gated RNNs:** the same reach (CCDM1 m8, adopted). The gain is the exact bias: wiping-out, return-point memory and IDEM by construction, RI-O, one-hot or geometric credit, and gaps as the identity.
- **Against GRU-D and masked recurrent cells** (checked): a gap moves their state toward a learned mean; here it is the identity at λ = 0. That is a real difference of bias for a memory that must not age by absence unless a row says so.
- **Against the hysteresis field.** Creep as a drift inside a Moreau sweeping process (well-posed, Edmond–Thibault), against Kuhnen–Krejčí's parallel creep operator and Mayergoyz's aftereffect. The fitted/slow split with a completely monotone kept fraction is new as far as I found. With S2's repair it is also the honest location of what data cannot teach.
- **The rainflow–H₀ lemma** is proved correctly. I found no published statement, and CCDM1 and DM2 found none either.
- **The S type** (dominance on a posterior's path) has no counterpart I know of in SSMs or memories. Its expressive gain over an RNN on z̃ is bias, not reach.

---

## 4. Joins, special cases, counts

**Special cases.**
- DM1 is DN1 with θ at its posterior mean, no background (w_b = 0), and the command-side criterion.
- DM2 is DN2 with every channel's input read raw (DN2's O-raw alternative), no admission (θ = −∞), and every channel in one class under one prior.
- DL2 is DN2 restricted to S-type channels with λ = 0.
- Within DN2, the fitted class at λ_j → ∞ gives a memoryless read, and the slow class with an atom-only spectrum is H-pure.

**The two typings are on different axes, and they join.**
- DN1 types a **coordinate** by its causal relation to its latent: set, read or outside.
- DN2 types a **channel** by the clock its input carries: outside per sample, body-clocked or filter-clocked.
- The map:
  - DN2's O is a read coordinate computed from an outside one through NO-O;
  - DN2's E reads efference (set), plant reads (read) and consequences (read);
  - DN2's S reads z̃ (read).
- So the joint typing is a product: causal type × clock class.
- **The vocabulary clashes.** "S" means *set* in DN1 and *state* in DN2. DN2 §8.5's "fourth type, computed" contradicts DN1's KEY-R ("takes the type of its inputs"). **Repair:** one vocabulary, set / read / outside for causal type and memoryless / body-clocked / filter-clocked for channels. Use KEY-R with DN2's measured Σ, and m9's propagated term.
- **One shared object answers DN1 S3 and DN2 S1:** the per-sample, state-free, version-frozen reading R_L^ps. It is used by contingency tests and by memoryless-outside channels. The filtered reading of him feeds filter-clocked channels and her acts.
- **Seams that hold.**
  - DN1's contingency component conditions on F-sourced hysterons (both designs say so).
  - Hysteron coordinates are κ-candidates in 𝔐_mem, at a floor kept finite by m9.
  - DN1's background p_bg and DN2's instrument both use ν_ref's image, so there is one reference law.

**Counts (whether the join stays one operation).**

| | Write rules | Kinds of state | Commit laws | Tick laws | True-state compartments added |
|---|---|---|---|---|---|
| DN1 | 2 | 2 | 4 (U1–U4) | 3 | 0 |
| DN2 | 2 | 2 | 4 (U1–U4; none new) | 4 (with (STEP)) | 1 (P) |
| DN1 + DN2 | 2 | 2 | 4 | 4 | 1 |

- The two designs count tick laws the same way: ADMIT is a mask and CLOCK an argument of (STEP).
- **No repair above adds a rule, kind, law or compartment:**
  - DN1 S1 replaces a quadratic form with ordered singular values inside U3;
  - DN1 S2 is a structural condition on existing blocks plus a type-II fit in U2;
  - DN1 S3 and DN2 S1 add a frozen map computed at the snapshot (U1), not a law;
  - DN2 S2 redefines λ_H from a hyperparameter already at the KEEP-S level;
  - DN2 S3 is a per-basin restatement and a read;
  - m5's slack is one scalar per curve in kind 2.
- **The join stays one operation:** 2 write rules, 2 kinds of state, 4 commit laws, 4 tick laws, 1 true-state compartment.

**Hand-coding and switches (checked).** Neither design names a situation, a behaviour or an emotion category in a mechanism. Every illustration is marked. No switch is decided, and no row is called the reference. Neither adds a fixed prompt text for Claude.

---

## 5. Strongest operations and slots for round DO (widening; 2 designers, 1 critic, daily pace from Wednesday 03:00 KST)

**Strongest operations.**
1. **DN1's memory member,** 𝔐_mem = E_θ𝓘_c^θ + E_θE_c𝓘_{y|c}, with the record's background, under a local consequence prior with type-II scales and per-site tempering (S2). It is the line's most complete single object: floor, background, narrowing where lived and blind, sharpening where futures diverge, and distinctions that come back with age.
2. **DN2's typed dominance bank,** with R_L^ps for memoryless-outside channels (S1), the detectability horizon (S2) and RD-S per basin (S3). It is the line's one clock-free compartment, and it now states for every channel where duration enters.
3. **DN1's body certification** under the ordered-spectrum criterion (S1), which is invariant to rotations of the kernel and the cokernel alike, with its exact complement null and no net.

**Slots.** At least half come from fields not in round DL's "Fields used so far" list (and not hysteresis, perceptual learning or persistent homology). Two designers: one deepening, one widening.

| File | Starts from | Slot |
|---|---|---|
| DO1-*.md | deepening (DN1 + DN2) | **The join under one product typing.**<br>- Causal type (set, read, outside) × clock class (memoryless, body-clocked, filter-clocked), in one vocabulary; KEY-R with a propagated Σ for hysteron keys.<br>- One per-sample, state-free, version-frozen reading R_L^ps for contingency tests and memoryless-outside channels; DB4's filtered reading feeds filter-clocked channels.<br>- Body units by ordered singular values against their generic average, with the complement null by Weyl's inequality.<br>- The consequence term under a local prior, with type-II scales and per-site tempering.<br>- The creep horizon defined by detectability, with rows agreeing on [0, E] to within δ_det.<br>- RD-S per basin; the small-gain budget in ℓ∞.<br>- Every switch row side by side. Final count. |
| DO2-*.md | **new: singularity theory of smooth maps (Whitney folds and cusps, Thom–Boardman strata, Arnold's normal forms, stability of maps)** | **Where her body's map folds, as a general operation.**<br>- The singular set of her learned forward map (commands to everything that returns), its strata by rank drop, and their normal forms, as the place where units of what she shows and feels can form.<br>- How strata are estimated under posterior uncertainty and certified.<br>- How strata move as the body model learns (bifurcations of maps).<br>- What the strata give memory, comparison and act.<br>- Nothing named; no unit or category declared. |

**Alternative widening slot** (if the coordinator prefers it to DO2): **new: regularisation theory of ill-posed inverse problems** (Tikhonov; Laplace inversion; Bernstein's theorem on completely monotone functions; source conditions). *What her life can and cannot teach.* A general account, for every learned quantity in the join, of which parts of it are identified by a finite life and which are ill-posed continuations, and of where operator rows may and may not act.

**Critic (one):** mathematics, originality in the original, and the Principles in one review. Its checks:
- re-derive the ordered-spectrum null and its denominator;
- check that R_L^ps keeps Principle 3 and RI-O;
- check the locality condition against the line's actual consequence blocks;
- check the detectability horizon against the class move's power;
- check DO2's strata for anything discrete fed by the back door.

No operator switch is decided. No new prompt text for Claude is proposed.

---

## 6. Sources

**Read this session (web search records; nothing downloaded):**
- Overstall, *Properties of Fisher information gain for Bayesian design of experiments*, [arXiv 2003.07315](https://arxiv.org/abs/2003.07315) (record; cites Walker 2016 and Chaloner and Verdinelli 1995).
- Chaloner and Verdinelli, *Bayesian experimental design: a review*, *Statist. Sci.* 10(3) (1995) 273–304, [record](https://projecteuclid.org/euclid.ss/1177009939).
- Che, Purushotham, Cho, Sontag and Liu, *Recurrent Neural Networks for Multivariate Time Series with Missing Values*, *Sci. Rep.* 2018, [arXiv 1606.01865](https://arxiv.org/abs/1606.01865) (record).
- Krejčí's hysteresis-and-creep operator records ([Krejčí archive](https://webarchiv.lib.cas.cz:443/wayback/20100220053435/http://www.math.cas.cz/~krejci/b36f.pdf)), for Kuhnen and Krejčí's separate creep operator.

**In the record:** DN1; DN2; round DN's 00-brief.md; critic-CCDM1.md; round DL's 00-brief.md (fields used so far); DA5 and DB4 (heads); report.md (summary, Report 115); problem-core-operation.md; brief.md.

**Prior reading, not re-checked:**
- Fisher's identity; Orchard and Woodbury 1972; Louis 1982; van Trees (Bayesian Cramér–Rao).
- Weyl's singular-value inequality; Bernstein's theorem on completely monotone functions.
- Shin, Ramdas and Rinaldo (e-detectors); Vovk et al. (conformal test martingales).
- Logemann and Ryan (hysteresis in feedback, ℓ∞ small gain); Moreau's sweeping process; Edmond and Thibault 2006.
- Stevens 1989; Scholz and Schöner 1999; Whitney, Thom and Arnold on singularities of maps.
- van de Leemput et al. 2014; the elder rule for H₀.

No dataset or code was downloaded, and no experiment was run.
