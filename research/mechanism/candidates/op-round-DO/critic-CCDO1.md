# Critic CCDO1, round DO: mathematics and internal consistency, with originality and expressivity

Critic CCDO1, round DO (a widening round at half pace), 2026-12-15. My angle (00-brief.md, Critique):
- **(a) Mathematics and internal consistency:** shapes, well-definedness, claimed derivations and special cases re-derived, stability, and what is learned versus set.
- **(b) Originality against prior work read in the original:** what is new, and expressivity against attention, SSMs, memories and each field's own standard operations.

## Summary table

| Design | Serious | Minor | Fatal |
|---|---|---|---|
| DO1 one reading, one horizon, one clock, one scope, under one typing | 4 | 7 | no |
| DO2 closure invariants read from the flow | 3 | 5 | no |
| DO3 where her body map folds: a certified singular atlas | 3 | 7 | no |
| DO4 canalisation as learned consequence shrinkage | 3 | 6 | no |

**Most original: DO4.**
- It shrinks *her own state step*, direction by direction, with a depth that is a leaky log Bayes factor of "expressed variation along this direction changed nothing that returned". A global log-odds filtered at the tick lifts every buffer at once.
- The closest prior forms I found are a deadband on what is transmitted (send-on-delta, event-triggered estimation), a dead zone on parameter adaptation (Peterson and Narendra, which DO4 cites), and global–local shrinkage of an observed signal (Carvalho, Polson and Scott). None learns the threshold from absent consequences, none keeps evidence on expressed variance only (NO-SEAL), and none has a bounded cryptic store with a global release.
- What breaks: the spike-and-slab posterior mean amplifies at the plateau edge (S1). The model that fixes p_k mixes two questions (S2). The per-direction scales have no fixed basis (S3).

**Boldest: DO3.**
- One object, the critical locus of her learned forward map under its posterior, replaces flat cells with located, typed, degree-certified strata. It turns the Principle 3 inversion into a branch mixture, makes credit one-sided near folds, and bars non-smooth (ReLU) forward blocks.
- The cost of that boldness:
  - the read's catastrophe set is not the critical value set in the design's own main case, where commands are fewer than returns (S1);
  - the credit step is exact only on the stratum (S2);
  - with plant reads in the joint map there are no strata at all (S3).

**Read (binding).**
- Round DO's 00-brief.md; problem-core-operation.md; /home/user/affect/brief.md (Goal, Long-term goal, Principles 1–10).
- report.md: the summary after round DN and Report 116.
- DO1–DO4 in full.
- critic-CCDN1.md in full (format and predecessor).
- By ripgrep: DN1 §4 and DN2 §3 where the DO designs cite them.

**Primary sources checked this session (web search records and abstracts; nothing downloaded):**
- **Bishop, *Mixture density networks*, Aston NCRG/4288 (1994), [record](https://publications.aston.ac.uk/id/eprint/373).** A network outputs a mixture, because least squares returns the conditional average and "the average of several correct target values is not necessarily itself a correct value". Robot inverse kinematics is the worked case. That is DO3's §10.1 point (attention's mean between branches), stated thirty years earlier for a learned inverse. DO3 must credit it (DO3 m6). What DO3 adds is the certified atlas and the bifurcation geometry, not the mixture.
- **Bruce, Giblin and Gibson, *Symmetry sets* (1985), and Bruce and Giblin, *Curves and Singularities* (1993), via [the symmetry-set record](https://en.wikipedia.org/wiki/Symmetry_set) and [Giblin's caustics preprint](https://www.liverpool.ac.uk/~pjgiblin/papers/caustics06_giblin_revised.pdf).** The bifurcation set of the family of distance-squared functions is the focal set together with the symmetry set: the "full bifurcation set". That is the ground of DO3 S1.
- **Efron, *Tweedie's formula and selection bias*, JASA 2011, via [records](https://arxiv.org/pdf/1311.3709).** E[μ | z] = z + σ²(log f)′(z) for Gaussian noise, with no prior needed. That is the ground of DO4 S1.
- **Send-on-delta and event-triggered estimation ([Campi et al., EBCCSP 2016](https://marco-campi.unibs.it/pdf-pszip/EBCCSP-2016.pdf); [Sensors 2017](https://www.academia.edu/48654436/Basic_Send_on_Delta_Sampling_for_Signal_Tracking_Error_Reduction)).** A value is passed on only when it differs from the last one by a threshold δ (a deadband), and δ is a tuning knob, sometimes adapted to hit a rate. That is the engineering ancestor of DO4's plateau (DO4 m6).
- **Horn, Fang and Masaki, *Time to contact relative to a planar surface*, IEEE IV 2007, [record](https://people.csail.mit.edu/bkph/articles/Time_To_Contact.pdf).** Time to contact from sums of products of image brightness derivatives, with no features, tracking or optical flow. This is the vision field's direct-method counterpart of DO2's "no chart" (DO2 m5).
- **Tau theory in UAV guidance (records: [Liverpool, AIAA GNC 2005](https://pcwww.liv.ac.uk/eweb/fst/publications/AIAA%20GNC%202005-6404.pdf); [Reading](https://centaur.reading.ac.uk/37523/2/tau_vertical_aiaa%20%282%29.pdf); [Aston, bioinspired perching](https://publications.aston.ac.uk/id/eprint/39701/1/Bioinspired.pdf); [event-camera TTC, IROS 2020](https://zenodo.org/records/4460653/files/IROS2020-Events.pdf)).** τ̇-constant braking and tau coupling of several gaps closed together are used for landing and perching. The gaps are designer-named, and I found no learned-gap or partner-posterior version. DO2's combination stands, with these as its engineering neighbours (DO2 m5).

**Prior reading, not re-checked:**
- Weyl and Cauchy interlacing for singular values; Wedin's sin θ theorem.
- Thom, Boardman, Morin, Mather; Golubitsky–Guillemin; Olver on differential invariants and moving frames.
- Kramers; Freidlin–Wentzell; Ville's inequality; Grünwald, de Heide and Koolen.
- Prékopa–Leindler (log-concavity is preserved by convolution); the saddle-node bottleneck time π/√(ab).

**No validation.** I ran no simulation of her, no scripted partner, gate or benchmark. The equation checks are in /tmp/claude-0/CCDO1/chk.py and chk2.py, with output in chk.out and chk2.out. Each finds the roots of a cubic, integrates a one-dimensional ODE at a fixed input, evaluates a Gaussian KL, takes a cosine of two fixed or noisy polynomial series, solves a quadratic, counts the minima of a fixed one-dimensional function on a grid, or computes a posterior mean by quadrature.

| Id | What | Result |
|---|---|---|
| Q1 | DO1 C7's double well ż = z − z³ + u | held u = 0.45 > u_c = 2/(3√3) = 0.385: **one equilibrium only** (1.176). From −1 it reaches 0 at t = 7.25 (a bottleneck, not a basin crossing). Held u = 0.3 (bistable): it stays at −0.786 to T = 1000 |
| Q2 | KL of one gap between ρ = 0 and ρ = 1 (mean shift m₀, sd s) against log 20 = 3.00 | m₀ = 1, s = 0.3: **5.56**; m₀ = 0.5: 1.39; m₀ = 1, s = 1: 0.5 |
| Q3b | DO2 coupling score for two **unrelated** steady closures (ρ = −0.05 and −0.02 per tick, opposite curvature) | uncentred R² = 0.989 (L = 10), 0.758 (L = 40); score **19.3 and 25.9 nats**, almost the same at read noise 0, 10⁻⁴ and 10⁻³ |
| Q4 | DO2 §3.4 root for an opening gap g = 1 + t − t² (closes at t = 1.618) | τ̇ = 3; the design's root gives **T = −0.618**; the other root gives 1.618 |
| Q5 | DO3 C9, minima of (o − y²)²/(2w) + y²/2 | the count switches at **o = w/2** (1 at 0.4w, 2 at 0.6w), not at o = w |
| Q5b | DO3: minima of ½‖o − (u, u²)‖² (an immersion, no critical values) at o = (0, y) | y = 0.30, 0.49: 1; y = 0.51, 1.0: **2** (the focal point, at radius of curvature ½) |
| Q6 | DO3 §7.1 credit near a fold F = κt²/2 (κ = 2), current t₀ = 0.3 | aᵀδo = −0.05: exact steps −0.1 and −0.5 (the design calls this unattainable). aᵀδo = 0.02: exact 0.032; design 0.141; J⁺ 0.033. aᵀδo = 0.3: exact 0.324; design 0.548 |
| Q7 | DO4 ψ's maximal slope (σ² = 1, τ² = 9) | 1.451, 2.142, 3.375 and **5.557** at ℓ = 0, −2, −5, −10 (reproduces C9). A Laplace slab: maximal slope **1.000**, with a bias of 2.0 at x = 8 |

None models her, another party or a situation.

---

## 0. Cross-design facts (re-derived)

- **DO1's ordered-σ cell is DO3's tube.** DO1's flat cell at order k is the sublevel set {σ_k < 1} of Boardman's first layer Σ^i = {σ_{q−i+1} = … = σ_q = 0}, as DO3 §1 says. DO3's cores are the zero set inside it. So DO1's units are a special case of DO3's (tube only, no located core), and DO3 inherits DO1's per-block family (DO3 S3).
- **DO1's 𝓡^gen and DO3's fold read invert the same map.** DO1 takes the posterior mean of the commands. DO3 shows that the mean is not an inverse where the map folds. Any fixed measurable functional of x keeps DO1's Prop. FR, so DO1 can take DO3's mixture at no cost (DO1 S4).
- **DO2's capacity vanishes on DO3's strata** along a gap's gradient (DO2 §12; DO3 §2.3). That is consistent. Both use the same J_u.
- **DO4's depth leak runs on DH3's r^W, and DO1's (CLOCK) governs every r^W increment.** DO4's leak must therefore take Δ_eff, and DO4's switch rows then sit on DO1's rows (§5).
- **Hand-coding and switches.**
  - No design names a situation, a behaviour or an emotion category in its mechanism. DO2's "his pause" and "her turn" appear only inside a marked illustration.
  - No design decides a switch. DO1's label "violates HOR: overrides evidence her record can detect" is evaluative wording, and its out-of-scope continuation coincides with one in-scope cell (DO1 m6).

---

## 1. DO1: one reading, one horizon, one clock, one scope, under one typing

### 1.1 Strongest form

- **The reading.** Everything from outside enters as 𝓡_v(x) = E_{p_v^ref}[β_σ | x]: one conditional expectation of her own body's coordinates. It is computed at the reference law ν_ref (no state input), frozen per version, made deterministic by common random numbers, and taken through three links read off her graph: generator, consequence and onset clock.
  - Prop. FR(a)–(c) are then true: data processing, the validity of the contingency null, and exact rate-independence of X channels.
- **Body units** are drops of ordered singular values per sensor block, with a complement null by Weyl and no net.
- **The memory member** runs on a local GP head with type-II scales and per-site tempering.
- **One horizon** of detectability, **one clock** (CLOCK), and **one graded scope.**
- **Count:** 2/2/4/4/1.

**Re-derived correct:**
- Interlacing (MONO-σ) and Weyl's Lipschitz bound.
- §4.4's observed form: σ²/(σ² + 1) = ½ exactly at σ² = 1, with shared singular vectors.
- Bernstein's real-analyticity of completely monotone kept fractions, and so the impossibility of exact agreement on [0, E].
- C6's δ_det = 0.3√(2 ln 20/50) = 0.104 and λ_H E = −ln(1 − 0.104) = 0.110.
- FR(a) for any fixed measurable map, given that v is predictable (fixed at the window's start).
- C1's four cases: the curving image has σ₁ = 3 everywhere.

**Its strongest fact** is §3.1 with §3.3: integrating ν_ref out makes the reading a fixed function of the sample. That restores DN1's P7 and DN2's RI-O at once, for every sector, in her body's coordinates.

### 1.2 Serious

**S1. RD-Z per basin rests on a crossing that a held input cannot make.**
- **The problem:**
  - In a deterministic need-free filter under a held input, basins are invariant sets, so no dwell carries the state from one basin into another.
  - C7's held u = 0.45 lies beyond the saddle-node u_c = 0.385. There the system has **one** equilibrium (Q1), and the "crossing" at T ≈ 8 is passage through the ghost of the vanished equilibrium (it reaches 0 at t = 7.25). That is a finite, if long, settling time.
  - Inside the bistable range (u = 0.3), a state that starts in the left basin stays there for any dwell (Q1).
  - So "a longer dwell can carry her into another basin, unbounded" is false as stated. What C7 shows is different: the mark after *release* depends on which basin of the *post-release* system she sits in when the input changes, and that is fixed by the passage time.
- **Repair (keeps the core):** restate RD-Z in three cases.
  - **(a) Held input inside the multistable range:** dwell is bounded by T_ε,b of the basin she entered.
  - **(b) Held input beyond a fold of her latent's equilibrium manifold:** one basin, with settling bounded by the bottleneck time ~π/√(a|u − u_c|), which diverges as u_c is approached.
  - **(c) On a change of input:** the mark depends on where the state sits relative to the new separatrix, which is the content the Z class must hold.

  The geometry of (b)–(c) is exactly DO3's theory, applied to the map from held input to equilibria of her latent (its folds and cusps), and nothing is named. Add (d): with filter noise, dwell enters through escape probabilities (Kramers), unbounded in probability only.

**S2. The detectability horizon is stated in expectation, and one gap can extend G_det.**
- **The problem:**
  - "𝔈_n < log c, so no e-process reaches c in expectation" bounds E[log E], not P(sup E ≥ c) under the alternative. A row pair can be detected with substantial probability while its expected log-evidence is below log c.
  - G_det is defined as a supremum over g of expected evidence on gaps ≥ g. Per-gap evidence grows with g until it saturates at the mean separation. With a held mark of size 1 against read noise 0.3, one gap gives KL = 5.56 > ln 20 (Q2).
  - So "a single longest gap does not extend the range" fails whenever per-gap separation is large against noise.
  - δ_det,τ also depends only on n and the score spread, not on how many marks reach lengths near E_τ.
- **Repair:**
  - Define HOR by power: P_{R′}(sup_t E_t ≥ c) ≤ β_det, computed per row pair. Ville bounds the null side, and the alternative side has a closed form for Gaussian increments.
  - Or keep expectation, but require a minimum count n_σ(≥ g) ≥ n_min, a hyperparameter of learning, so that one gap cannot set the range.
  - Count δ_det on marks near E_τ only.

**S3. The time link is a second clock that bypasses (CLOCK) and HOR.**
- **The problem:**
  - 𝓡^time = Λ^ref(τ_{i−1}, τ_i) is a duration read through her onset hazard. Beyond her longest lived interval it is the hazard's extrapolation, which is exactly the continuation that (CLOCK) and HOR reserve for a row.
  - It is also typed X ("no clock") while its value is a duration.
  - So "one clock governs every world-time increment" fails for event sectors.
- **Repair:**
  - Read intervals as Λ^ref(min(Δ, G_det,σ)) plus the (CLOCK) continuation (ρ̂ or ρ_long by row) beyond G_det.
  - Type time-link channels as their own class: rate-independent in event order and clocked in interval length, under HOR.

**S4. A posterior-mean reading is not a reading in her body's coordinates where her generator folds.**
- **The problem:**
  - 𝓡^gen = E[û | x] averages the branches of her inverse. Where two command branches make the same face, the mean command makes a different one (DO3 C7: target component 1, return 0.0007).
  - Σ_𝓡 then reports a large spread that admission rejects. So the frames her body could make in two ways are dropped as "noisy", or, if admitted, read as a command she would never use.
- **Repair (no loss to FR):**
  - Let 𝓡 output DO3's branch mixture, or fixed expectations Σ_j w_j E_j[g] of downstream functionals g. These are still fixed measurable functions of x at a frozen version, so FR(a)–(c) hold.
  - Admission then reads the within-branch spread.

### 1.3 Minor

- **m1. Hash-keyed common random numbers make 𝓡 deterministic but discontinuous in x.**
  - Two near-identical frames get independent Monte Carlo errors, so §11's loop gain "≤ sup‖∂𝓡‖" does not exist at small scale (failure mode 9 sees the symptom).
  - Repair: fix the random numbers per version, not per sample, and transport them through a smooth reparametrised proposal. Or state the loop bound in ℓ∞ by sup|𝓡| and admission.
- **m2. Units at (b, k) are nested, and singular vectors are undefined at crossings.**
  - σ_k < 1 implies σ_{k′} < 1 for all k′ > k.
  - Repair: let a unit be the flat right singular subspace {σ_j < 1}, stable under perturbation by Wedin's theorem when a gap to the σ ≥ 1 part exists, with its dimension as a read.
- **m3. §2.4 says the sensitivity "is not information about u".** MᵀM = Σ_u^{1/2}JᵀW⁻¹JΣ_u^{1/2} is the whitened Fisher information about u carried by the returns. What differs is which channels count: self-measurement is excluded because EXEC conditions on u. Reword.
- **m4. The block share s_b = tr 𝓘_b^F / tr 𝓘_b is not invariant to reparametrising the block.** Use tr(𝓘_b⁻¹𝓘_b^F)/dim, or the generalised-eigenvalue share.
- **m5. (CLOCK) has "1 +" for every update.** A gap of g ticks then counts g + 1 under ρ̂ = 1. State the units, and count the tick once.
- **m6. Switch hygiene.**
  - The structural out-of-scope continuation equals M-keep × A-cont × W-fall (stated). Write it as a row beside AT-fam, so that no in-scope cell is the "one that matches everything else" by construction.
  - Relabel the strict cells neutrally ("outside HOR").
- **m7. Version mixing.** State that e-process factors are never rescored after REPROJ re-reads witnesses under 𝓡_{v′}. Otherwise past factors change with the reading.

### 1.4 Originality and expressivity

- **New:** a state-free, frozen body reading of *every* outside sector, in three links from one definition, with the time-rescaling compensator used to read another's events in her own clock.
- **Credited correctly:** Bayesian design, sparse GPs, e-detectors.
- **Expressivity:** unchanged from DN1 + DN2 (a gated-RNN-reach bank and a position-dependent metric), as DO1 states. DO1's gain is exact bias on four statements, not reach.

---

## 2. DO2: closure invariants read from the flow

### 2.1 Strongest form

- **The objects.** Learned gaps g_k = ‖A_k r − c_k‖ on read coordinates, read by the maximal invariants of their log 2-jets under per-gap gains and a common clock: ρ_i/ρ_j and ψ_k = atan2(−ℓ̈, ℓ̇²).
- **Time in her body's units:** π = ρ/ρ̄, where ρ̄ = h_U(∓J_uᵀ∇g)/g is the support function of her innate command-rate set through her learned Jacobian.
- **Coupling attention:** a posterior with a null over partners. The value carried is the partner's closure time, so "when" is answered by "with what".
- **Learning and count:** gaps, couplings and lived guides are learned by KEEP-S and HM±. It is a computed read inside T1, with count unchanged.

**Re-derived correct:**
- INV's counts: 3m − (m + 1) = 2m − 1 on 2-jets and m − 1 on 1-jets, the action free where g, ġ ≠ 0. This is the standard differential-invariant count; credit Olver.
- ψ as the projective coordinate of (ℓ̇², −ℓ̈), and tan ψ = τ̇ = 1 − gg̈/ġ².
- SPEC's limit ρ_s/ρ_x → α.
- The contact-kinematics table (speed → 0 iff k < 1; acceleration bounded iff k ≤ ½).
- The quadratic 1 + u + ½(1 − τ̇)u² = 0, with a real root iff τ̇ ≥ ½.
- The no-intercept likelihood ratio ½n ln(1/(1 − R²)).
- π's homogeneity in the gain.

**Its strongest fact** is INV with BODY. The gauge quotient is computed in closed form, and the only clock left is her own capacity.

### 2.2 Serious

**S1. The group G_m is not the group her unknown gauges induce on learned gaps.**
- **The problem:**
  - An unknown gain per read coordinate, r ↦ Dr, scales ‖A_kDr − c_k‖ by one scalar only for rank-1 gaps, or for gains isotropic on the gap's subspace.
  - An anchored gap (c_k = A_kz_s, stored at an earlier version) does not scale when the gauge changes after anchoring.
  - An unknown *offset* moves the zero, so SPEC's premise h(x, η) = a(η)x^α(1 + O(x)) needs the read's zero to sit at the latent contact. For a front end with an offset, ln s does not diverge at contact.
  - A relative gap between his and her blocks closes only where the two gauges agree.
  - So "nothing else survives, and this needs no chart" holds for rank-1 gaps on coordinates with a known zero, not for the general gap bank.
- **Repair:**
  - Define gaps in read-covariance-whitened coordinates, so that per-coordinate gains are absorbed by Σ.
  - Restrict INV and SPEC to rank-1 gaps and to relative gaps within one block of one gauge.
  - For outside sectors, form gaps on DO1's 𝓡 outputs, whose zero is in her body's coordinates. That is a chart again, but her own (Principle 3).

**S2. The coupling posterior is driven by deterministic trends, not by evidence.**
- **The problem:**
  - The score assumes i.i.d. Gaussian residuals of Δℓ_i on Δℓ_j. Over a window where ℓ is smooth (the jet filter's own model is quadratic), two **unrelated** closures with opposite curvature get uncentred R² = 0.989 and scores of 19–26 nats, almost independent of read noise (Q3b). The prior b_ij is O(1), so the posterior goes to near certainty.
  - The scaling by n_eff is spurious. Under the jet model a window carries three numbers per gap, and exact coupling within it is the single constraint ρ_i/ρ_j = ℓ̈_i/ℓ̈_j (equivalently τ̇_i = τ̇_j/κ).
  - The base-rate failure R1 is therefore not a residual risk but the generic behaviour.
- **Repair:**
  - Score coupling on the jets, with their covariances V_i and V_j, as a one-degree-of-freedom collinearity test of (ρ, ℓ̈) pairs. Evidence is then bounded per window, and coupling accumulates across windows through the HM± counts the design already has.
  - Alternatively, regress de-trended residuals, with the Savitzky–Golay filter's effective degrees of freedom in place of n_eff.

**S3. The body unit vanishes for the gaps it is advertised for.**
- **The problem:**
  - For a gap in his signals or in the world, J_uᵀ∇g = 0: her commands do not move it. So ρ̄ = 0, π̃ = ±1 always, and the value ρ̄_iT_j = 0.
  - "She reads what comes toward her through her own body", and "her body is her clock", are empty for every gap she cannot touch, which are most outside gaps.
- **Repair:**
  - Take outside gaps on DO1's 𝓡^gen coordinates (the commands that would make x), and use h_U on that gap's command-space gradient: how fast she could close this gap in herself. That is Principle 3's reading.
  - For con-link sectors, use the capacity of the predicted-consequence gap.

### 2.3 Minor

- **m1. Wrong root for opening gaps.** For ρ > 0 the stated root gives a past time: T = −0.618 for g = 1 + t − t², which closes at 1.618 (Q4). Take the smallest positive T.
- **m2. INV holds on continuous jets only.** The clock group does not act on fixed-length sampled windows, because rescaling changes which samples a window holds. κ from windows is invariant only approximately. State it.
- **m3. The tokens need a clock class.** They are rates. Add a class W(L) to DO1's axis, with dwell bounded by the window (the design flags this).
- **m4. π^tot's typing.** π^tot is a read scaled by a posture-dependent (set-type) factor. Under KEY-R it is set-dependent. File ψ only, or condition π^tot on posture under EXEC.
- **m5. Credit the neighbours.** The invariant count is classical (Lie-group differential invariants). Direct time to contact from image derivatives (Horn, Fang and Masaki 2007), and tau coupling in UAV landing and perching, are the engineering neighbours. Neither learns gaps or partners.

### 2.4 Originality and expressivity

- **New:** a learned bank of gaps, read through a proved gauge quotient, with partner selection by a posterior with a null, and time in units of a learned body capacity. I found no prior operation with all three.
- **Against SSMs:** an LTI system's output is degree-1 homogeneous in its input, so it cannot emit ρ_i/ρ_j exactly for all gains (correct).
- **Against attention:** coupling is attention by kinematic form, not by content.
- **Reach:** a perceive-row read, with no new state dynamics.

---

## 3. DO3: where her body map folds, a certified singular atlas

### 3.1 Strongest form

- **The atlas.** FOLD computes, per posterior draw, the Thom–Boardman strata of the whitened Jacobian M_ψ. They are reached by continuation from lived commands and faces, typed by Morin's chain, and certified by a nonzero degree on a transverse slice with a margin against the posterior's C⁰ spread: stability made checkable.
- **Units** are certified cores plus σ-tubes, and are invariant to sensory sharpening at folds.
- **The fold read** is the posterior over commands as a branch mixture, never its mean.
- **Credit** is one-sided and square-root near folds.
- **Acts** aimed at critical values are robust to motor noise.
- **Count:** unchanged.

**Re-derived correct:**
- The codimension table (n − r)(p − r) for every row, including (40, 20) → corank 1 at 21, and (20, 40) → none.
- The incidence dimension count.
- The fold pushforward (2κd)^{−1/2} profile.
- C4's variances 2s⁴, s² + 2s⁴ and 4s² + 2s⁴.
- STAB by straight-line homotopy.
- Parametric transversality for a family submersive onto 3-jets.
- C7: attention's mean between branches.

**Its strongest fact** is §4.3: a fold core is a zero of ζ, which does not depend on W. So a unit's identity survives perceptual sharpening, and it changes only at codimension-one transitions of learning.

### 3.2 Serious

**S1. The read's catastrophe set is not 𝒞_ψ when a return lies off her image.**
- **The problem:**
  - When she has fewer commands than returns (n < p), the design's own generic case (§2.1: an immersion), almost every observed return o is off F(U).
  - The minima of V_o then change number across the **focal set** of the image (its evolute) and the symmetry set. That is the full bifurcation set of the distance-squared family (Bruce, Giblin and Gibson). The critical value set is empty there.
  - Q5b: F(u) = (u, u²) has no critical values, yet V_o has one minimum at o = (0, 0.49) and two at (0, 0.51).
  - So §5.2's "bifurcation set → 𝒞_ψ as W → 0" holds for returns inside the image when n ≥ p. It fails otherwise, and it also fails beyond a frontier.
  - In C9 the switch is at o = w/2, not at o = w (Q5); the check's bracket hides this.
- **Repair (with DO3's own machinery):**
  - Run FOLD on the normal endpoint map E(u, ν) = F_ψ(u) + W^{1/2}ν, with ν normal to Im J in the W-metric. It maps p dimensions to p.
  - Its critical values are the focal set. The read's bifurcation set is then F(Σ) ∪ focal set ∪ Maxwell set, and one atlas covers both cases.

**S2. The square-root credit step is exact only on the stratum.**
- **The problem:**
  - At offset t₀ along b inside the tube, the local inverse of aᵀδo = κ(t₀δt + δt²/2) is δt = −t₀ + s√(t₀² + 2aᵀδo/κ). It is reachable for aᵀδo ≥ −κt₀²/2, not only for aᵀδo > 0.
  - Q6, at t₀ = 0.3 and κ = 2:
    - aᵀδo = −0.05 has exact steps −0.1 and −0.5, which the design calls unattainable;
    - at aᵀδo = 0.02 the design step is 0.141 against an exact 0.032, which J⁺ (0.033) nearly matches.
  - The switch from J⁺ to the root at the tube's edge is also discontinuous.
- **Repair:** use the uniform formula. It tends to J⁺ (≈ aᵀδo/(κt₀)) as |t₀| grows, and to the root on S. So no switch is needed, and "one-sided" becomes "bounded below by −κt₀²/2".

**S3. With plant reads in the joint map there are no strata.**
- **The problem:**
  - O includes plant reads, which measure what she commanded. Then rank J = n everywhere, the map is an immersion, and Σ is empty: no fold, no core, no unit.
  - This is CCDM1's S3 (plant reads remove every unit), which DO1 answered per sensor block. DO3 uses the joint map.
- **Repair:** build the atlas per sensor block, F_b for each block b. Interlacing (DO1 MONO-σ) shows why: adding a block can only remove joint strata. Units are then block-relative (shown, felt, received), as DN1 typed them.

### 3.3 Minor

- **m1. Fr F(U) when n < p.** In ℝᵖ the frontier of F(U) is the whole image. Use the image's relative boundary F(∂U) and the frontier within the image.
- **m2. The tube is defined two ways.** σ < 1 gives |t| < 1/κ; the second-order displacement gives √(2/κ). Choose one.
- **m3. Morin's chain and "A_k" for n < p are not standard.** Above the umbrellas, give Boardman codimensions for n < p, or restrict the normal-form reads to n ≥ p.
- **m4. §7.2's expansion omits a cross term.** The term −eᵀE[D²F[ε, ε]] is the same order as tr(MMᵀ). At a fold the mean return is biased by κσ²/2 along a, so the optimal aim is offset from the critical value. The robustness claim stands; the location does not.
- **m5. Orientation.** Fix the sign of the reduced ζ across draws by continuation (the cokernel a ↦ −a) before comparing degrees.
- **m6. Credit Bishop (1994).** Mixture density networks represent multi-valued inverse kinematics as a mixture.
- **m7. Pile-up units.** The pushforward density in o needs |det J| (or the coarea factor in o's own units), not |det M| in whitened units.

### 3.4 Originality and expressivity

- **New:** certifying a learned body map's strata under a posterior by degree with a margin; units as cores plus tubes; the read's bifurcation geometry; one-sided credit.
- **Against attention, SSMs and fast weights (correct):** linear maps cannot fold; S4 has constant rank; attention returns the mean.
- **Not new:** the mixture inverse (Bishop) and the self-motion manifolds of a known arm (Burdick).

---

## 4. DO4: canalisation as learned consequence shrinkage

### 4.1 Strongest form

- **The step.** CAN writes z_{t+1} = m_φ(z_t) + Vψ_{ℓ+γ}(Wᵀδ) + P_⊥δ, where ψ is the spike-and-slab posterior mean of the consequential part of each deviation. It is flat inside a plateau of half-width ~σ√(2|ℓ + γ|(1 + R)/R) and passes large deviations.
- **Depth** is a leaky log Bayes factor computed from *expressed* variance only. So a buffer cannot seal itself (NO-SEAL), and its residual sensitivity is ∝ √η (DEPTH).
- **A global log-odds** γ releases every buffer under joint improbability.
- **Cryptic drift** is bounded by the plateau width (CRYPT). The forecast refit gives assimilation (ASSIM).
- **One Jacobian** buffers every upstream perturbation (CONG).
- **Count:** unchanged.

**Re-derived correct:**
- The half-width and the slope at 0.
- Tweedie's identity: ψ = δ + σ²(log m)′ = wcδ exactly.
- C9's maximal slopes (Q7 reproduces 1.451–5.557).
- The Gaussian-regression log Bayes factor.
- ∂ log p/∂γ = Σ(w_k − p_k).
- DEPTH's S at ℓ* = −1.53: 0.0577.
- The L update as a contraction to L₀.

**Its strongest fact** is NO-SEAL: evidence is counted on what was let through. That is what makes a self-limiting buffer possible.

### 4.2 Serious

**S1. The buffer amplifies at its edge, and cryptic drift parks there.**
- **The problem:**
  - By Tweedie, ψ′ = 1 + σ²(log m)″. The spike-and-slab marginal is not log-concave, so ψ′ > 1 at the plateau edge: 5.56 at ℓ = −10 (Q7), growing roughly like ½|ℓ + γ|.
  - This is forced. If ψ is flat inside and ψ(δ) − cδ → 0 outside, then ∫(ψ′ − c) = 0, so ψ′ > c somewhere.
  - CRYPT says offsets grow until |μ_k| ≈ δ*_k: exactly where the gain is largest. A canalised direction carrying hidden drift is therefore **hypersensitive**, not buffered.
  - CONG's D_C uses S_k (the slope at 0) where it should use ψ′ at the operating point.
  - The tick's incremental gain enters the line's ℓ∞ small-gain budget (DO1 §6.3) unbounded in depth.
- **Repair (state the trade-off and pick by row or by argument):**
  - **(a) A log-concave slab** (for example Laplace). By Prékopa–Leindler the marginal is log-concave, so ψ is 1-Lipschitz (Q7: maximal slope 1.000). It pays a bias of the threshold's size for large deviations (2.0 at x = 8).
  - **(b) Keep spike-and-slab,** cap depth so that sup ψ′ fits the small-gain product, and replace S_k by ψ′(δ_k) in CONG.
  - Either way, report the edge gain at the cryptic offsets as a read.

**S2. One p_k answers two different questions.**
- **The problem:**
  - In §0.4, spike and slab are told apart by *size* (variances σ² and σ² + τ²). The mixing weight is identified from δ's marginal alone, and EM fits σ and τ on it.
  - p_k = σ(ℓ_k + γ) is instead set by a *direction-level* Bayes factor on β ≠ 0 (whether ε_o depends on expressed deviation).
  - A per-sample inclusion ζ_k and a direction-level effect β_k are different variables. So ŝ is not "the posterior mean of the consequential part under the model of §0.4": the prior odds come from another model.
- **Repair:** write the joint hierarchical model. The slab variance τ² applies to a sample only when the direction is consequential, and p_k = σ(logit π_k^size + ℓ_k + γ), where π_k^size comes from EM and ℓ_k from E_W. Then ŝ is the posterior mean under that model, and PLATEAU and NO-SEAL carry over.

**S3. The per-direction scales have no fixed basis.**
- **The problem:**
  - σ_k and τ_k are indexed by L's eigenbasis, which rotates and reorders at every commit (eigenvalue crossings).
  - E_W is built in another basis: the generalised eigenvectors of the window, which are not orthogonal in L's whitening. Adding log Bayes factors along non-orthogonal directions double-counts evidence.
  - "No transport needed" is true of L, not of the scales.
- **Repair:**
  - Hold the spike and slab scales as matrices S_σ and S_τ, and read σ_k² = u_kᵀS_σu_k.
  - Or fix the basis to the generalised eigenbasis of (S_τ, S_σ) and keep L diagonal in it.
  - Project E_W into L's whitening with its metric before adding.

### 4.3 Minor

- **m1. MEAN's premise excludes the generic case.** With a cryptic offset μ ≠ 0, E[ψ(μ + n)] ≠ μ, so CAN changes the drift by suppressing the offset. State MEAN as "mean-preserving at zero offset".
- **m2. The Kramers sentence does not follow.** Anisotropic, thresholded noise changes the quasi-potential (Freidlin–Wentzell, metric D⁻¹) and can reroute the optimal escape path globally. Inside a plateau, escape is carried by jumps beyond δ*, not by diffusion. "Leaves other exits untouched" should become a read.
- **m3. Assimilation has a size bound.** ASSIM needs |Δ| ≲ δ* at the self-limited depth, so large induced responses never assimilate. State the bound.
- **m4. The forecast is identified only up to ±δ*.** Fitted to buffered states, m_φ solves E[ψ(z̃ − m) | z] = 0, which is flat on the plateau. Make that the read for CRYPT.
- **m5. Release feeds back.** Release raises expression, which raises the next tick's deviations. The loop is bounded by γ̂ ≤ K·P_max/(1 − ρ_γ). State the bound.
- **m6. Credit:** send-on-delta and event-triggered deadbands (fixed or rate-adapted thresholds), learned shrinkage (LISTA), and Tweedie (Efron 2011) for the slope identity.

### 4.4 Originality and expressivity

- **Representability:** a large enough gated RNN can represent ψ (stated).
- **New:** the learning rule (consequence-only, expressed-only evidence), the bounded cryptic store and the global release. The contrast with EWC (stiffening parameters, against flattening the output and freeing the parameters) is exact. The contrast with robust predictive coding (which shrinks large errors, against CAN, which shrinks small ones) is exact.

---

## 5. Joins and special cases

| Join | Write rules | Kinds of state | Commit laws | Tick laws | True-state compartments | One operation? |
|---|---|---|---|---|---|---|
| DO1 alone | 2 | 2 | 4 | 4 | 1 (P) | yes |
| DO1 + DO3 | 2 | 2 | 4 | 4 | 1 | yes: atlas cached in kind 2; the fold read is 𝓡^gen's form (DO1 S4) and T1's inversion; certification in U3 per sensor block (DO3 S3) |
| DO1 + DO2 | 2 | 2 | 4 | 4 | 1 | yes: a computed read in T1 on 𝓡's outputs; tokens get a W(L) clock class |
| DO1 + DO4 | 2 | 2 | 4 | 4 | 1 | yes: CAN extends T1's last write; γ̂ and P are carried fast state in kind 1 (no new compartment, but true state); the depth leak takes Δ_eff from (CLOCK) |
| all four | 2 | 2 | 4 | 4 | 1 | yes |

**Special cases.**
- DO1's units are DO3's tubes without cores.
- DO1's 𝓡^gen is DO3's fold read collapsed to its mean, which is right off 𝒞 and wrong near it.
- DO2's capacity zero set contains DO3's strata along the gap's gradient.
- DO1 S1's repair *is* DO3 applied to her latent's equilibrium map.
- DO4 and DO1's bank are both threshold-like but distinct: ψ is memoryless in δ, while the play operator is hysteretic.

**Switch rows aligned (none decided).**
- DO4's `mourn.drains` row "r^W on L" is DO1's slow spectrum applied to the depth form.
- DO4's `detach` and `own.time` rows sit on DO1's (CLOCK) argument.
- DO2 and DO3 leave every row untouched.

## 6. Strongest operation and slots for round DP (deepening; 2 designers, 1 critic)

**Strongest:** the join DO1 + DO3. It is one frozen per-sample reading that is a branch mixture, and one certified singular atlas per sensor block with σ-tubes, under one typing, one clock and one horizon. **DO4** is the strongest new operation, as the shaping of the state's own write.

- **DP1, the join with its singular atlas (DO1 + DO3, with DO2's read).**
  - Per-block atlas: certified cores plus σ-tubes.
  - 𝓡 as the frozen branch mixture, with the normal endpoint map for off-image returns (DO3 S1).
  - The uniform credit step.
  - RD-Z restated through the folds of her latent's equilibrium manifold under held input (DO1 S1).
  - HOR by detection power, with a minimum count (DO1 S2); the time link through (CLOCK) (DO1 S3).
  - DO2's closure tokens on whitened, rank-1 or 𝓡-based gaps, coupling scored on jets, the body unit through the gen-link.
  - Final count; no switch decided.
- **DP2, canalisation inside the join (DO4).**
  - CAN on Z-class and need-free coordinates, with one coherent hierarchical model (DO4 S2) and matrix scales (S3).
  - An explicit choice between a 1-Lipschitz log-concave slab and a gain-capped spike-and-slab, with the edge gain in the ℓ∞ budget (S1).
  - Evidence scored in 𝓡, with the horizon taken from HOR and the depth leak on (CLOCK), so that its rows sit on DO1's.
  - Its interaction with RD-Z dwell and with the dominance bank.
  - Cryptic drift as a read.
- **Critic (one):** both angles (mathematics and originality; goal and principles), reviewing both.

No experiment was run. Nothing was downloaded.
