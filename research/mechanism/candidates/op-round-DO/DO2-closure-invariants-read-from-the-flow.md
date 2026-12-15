# DO2: Closure invariants read from the flow. Information for action, read directly from what she senses, as one general operation on her state. Every gap in her sensed world or body, meaning a learned distance in her read coordinates that can close, is read by the only quantities that her senses can deliver without knowing any gain or any clock. These are the **maximal invariants** of the gap's recent motion under unknown gains and an unknown time scale: the closure rate ρ = d ln g/dt (Lee's 1/τ), the projective angle ψ of the second jet (Lee's τ̇, bounded), and, for each pair of gaps, the ratio κ = ρ_i/ρ_j (Lee's tau-coupling constant, inverted). Time is then measured in her own body's units: every rate is divided by the fastest rate at which her own commands could close or open that same gap, read through her learned forward map. This is Warren's π-number and Fajen's "ideal over maximum", generalised to any gap and any body. Gaps then **attend to one another by coupling**. Each gap's weights over partner gaps (other sensed gaps, gaps of her own body, intrinsic guides, and a null partner) are the posterior probabilities that its log-distance moved as an affine image of the partner's over the window. The value carried is the partner's closure, so "when will this close?" is answered by "when its partner closes", and no clock is read. The tokens enter her state as computed read coordinates inside rule 1's perceive step. Which gaps exist, which couplings recur and how sharp the coupling read is are learned from her own life by the line's one structure test and its count update. Nothing names a gap, a target, a situation, a behaviour or an emotion. The join stays at 2 write rules, 2 kinds of state, 4 commit laws, 4 tick laws and 1 true-state compartment.

**The core, in one paragraph.** For a learned gap g_k(r) = ‖A_k r − c_k‖ on her read coordinates r, let ℓ_k = ln g_k, with jet (ℓ_k, ℓ̇_k, ℓ̈_k) estimated over the perceive step's fixed-lag window. Then

  **ρ_k = ℓ̇_k,  ψ_k = atan2(−ℓ̈_k, ℓ̇_k²),  π_k = ρ_k / ρ̄_k,  ρ̄_k = h_U(∓J_uᵀ∇g_k) / g_k,**

  **α_ij = softmax_{j ∈ 𝒫_i ∪ {∅}} [ ½ n_eff,ij · ln(1/(1 − R²_ij)) − ½ ln n_eff,ij + b_ij ],  κ_ij = ⟨Δℓ_i, Δℓ_j⟩_w / ⟨Δℓ_j, Δℓ_j⟩_w,**

  **y_i = Σ_j α_ij · [ κ_ij, ρ̄_i·T_j, ψ_j ],**

Here J_u is her forward block's Jacobian from commands to reads, h_U is the support function of her command-rate set (her innate body), R²_ij is the weighted squared cosine of the two log-gap increment series over the window, b_ij is a learned coupling prior (a count block under HM±), ∅ is the null partner, and T_j is partner j's closure time. The token (ψ_k, π_k^world, π_k^self) and the coupling read y_k are R-typed computed coordinates (KEY-R). Three facts carry the design. **(INV)** These are exactly the invariants of the gaps' jets under independent gains per gap and a common clock rate: 2m − 1 functionally independent quantities for m gaps, and nothing else survives. **(SPEC)** If a read coordinate is any smooth function of a latent gap with a power-law leading term and unknown factors, its ρ specifies the latent gap's ρ at contact up to the exponent, whatever the factors are. So the part of an outside coordinate that tells how it is closing needs no chart and no generator. **(BODY)** π is invariant to every gain, and measures the world's closure in units of what her own body could do about it. So her body is her clock.

Designer DO2, round DO (a widening round at half pace), 2026-12-15. Slot (00-brief.md, DO2 row): *ecological psychology and tau theory (new). Information for action read from the flow. Gibson's direct perception, optic flow invariants, Lee's tau (time-to-contact) and general tau theory: variables that specify how a situation unfolds relative to her own action, read directly from what she senses, as a general operation on her state; nothing named.* The coordinator adds: general taus and couplings between taus enter her state as one general operation; say what is learned (which gaps, which couplings) from her own life and what is need-free; say how it joins the line (or exactly what it changes); compare with attention, SSMs, fast-weight memories, predictive coding and active inference, and the field's own models.

**Read (binding).**
- Round DO's 00-brief.md and its Rules for a design (the "Fields used so far" line above all); problem-core-operation.md; /home/user/affect/brief.md (Goal, Long-term goal, Principles 1–10).
- report.md: the summary after round DN and Report 116 (with 115 and 114 for context).
- Round DN: DN1 §§0–2 (the operation, the three causal types, NO-O, KEY-R); DN2's statement, words and sectors; critic-CCDN1.md §§1, 4, 5; critic-CCDN2.md §§4–6 (seams, switch placements, slot proposals, where CCDN2 first proposed this field and asked that it "enter as a reading inside the perceive step at 2 write rules and 2 kinds").
- For the line's vocabulary: DK1 §2 (KEEP-S and Clause C-COND); DH3 §2 (HM±); DB4's statement (the reading of him through her own habit, fixed-lag smoothing in the perceive row).

**Independence.** I read no other round-DO design.

**Primary sources checked this session (web search; nothing downloaded by me).**
- **Lee (1998),** *Guiding movement by coupling taus*, Ecological Psychology 10(3–4):221–250 (record and abstract). Tau-coupling can synchronise movements and regulate their kinematics, and keeping τ̇ constant in braking is a special case of tau-coupling.
- **Smith, Grealy and Pepping (2014),** *Extrinsic tau-coupling and the regulation of interceptive reaching under varying task constraints* (Strathclyde repository; I read the introduction of the full text, which the fetch tool returned). From it: Lee's (1998) statement that guiding any movement is controlling the closure of spatial or force gaps; τ_Y = kτ_X; k is estimated by a recursive linear regression of one τ on the other, restarted until r² ≥ 0.95, "a criterion value set by the experimenters"; Craig and Lee's (1999) k ≈ 0.68 and 0.2 in the two phases of a newborn's suck; Austad and van der Meer's (2007) k falling from 0.56 to 0.41 with age in gait initiation; Land's (2009) and Tresilian's criticism; and the paraphrase that low k (0 < k < 0.4) gives a soft closure. §3.4 re-derives the kinematics, and draws the line differently, as stated there.
- **Lee (2009),** *General Tau Theory: evolution to date*, Perception 38:837–858 (record only), and the letter *Re: Lee's tau operator* in the same volume (record).
- **Lee (1976),** *A theory of visual control of braking based on information about time-to-collision*, Perception 5(4):437–459 (record, and secondary statements of the τ̇ = −0.5 margin). Also the tests of that margin by Rock and Greville-Harris (laboratory: mean τ̇ ≈ −0.51) and by Rock, Greville-Harris and Yates (real-world: little support; a direct-deceleration strategy fits better) (records).
- **Craig and Lee (1999),** *Neonatal control of nutritive sucking pressure: evidence for an intrinsic τ-guide*, Exp. Brain Res. 124:371–382 (record and abstract): the newborn's intraoral pressure follows an intrinsic τ-guide, with high r² for τ(p) regressed on τ(g).
- **Schögler, Pepping and Lee (2008),** *TauG-guidance of transients in expressive musical performance*, Exp. Brain Res. 189(3):361–372 (record and abstract): pitch glides and attack-intensity glides, and the movements producing them, follow τ_G(t), and performers modulate its parameters when they modulate expression.
- **Warren (1984),** *Perceiving affordances: visual guidance of stair climbing*, JEP:HPP 10(5):683–703 (record and secondary summaries): the critical riser height is a constant fraction of leg length (R/L ≈ 0.88) for short and tall climbers, and the energy optimum is near 0.26. The body-scaled ratio is the π-number.
- **Warren (2006),** *The dynamics of perception and action*, Psychological Review 113(2):358–389 (PubMed abstract): behavioural dynamics joins information-based perception and dynamical action; behaviour emerges from agent–environment interaction under simple control laws.
- **Fajen and Warren (2003),** *Behavioral dynamics of steering, obstacle avoidance, and route selection*, JEP:HPP 29(2):343–362 (record and secondary summaries): angular acceleration of heading as a function of goal and obstacle angle and distance, with terms added per goal and per obstacle.
- **Fajen (2005),** *Perceiving possibilities for action: on the necessity of calibration and perceptual learning for the visual guidance of action*, Perception 34(6):741–755, and **Fajen (2007),** *Affordance-based control of visually guided action*, Ecological Psychology 19(4):383–410 (records and a secondary summary): the ideal deceleration must be perceived in units of the maximum the actor can produce, and control keeps the ideal state inside the action boundary. Error-nulling laws on a single optical variable cannot show whether the required action is possible.
- **Tresilian (1999),** *Visually timed action: time-out for 'tau'?*, Trends Cogn. Sci. 3(8):301–310 (record and abstract): the information used for timing depends on task and situation, comes from several sources (tau only one of them) and is influenced by other factors.
- **Hoyle (1957),** *The Black Cloud*: the ratio of an image's angle to its rate of change as time to impact, attributed through secondary sources (NASA technical report; a York University abstract that hedges the priority with "apparently").
- **Shankar and Howard (2012),** *A scale-invariant internal representation of time*, Neural Computation 24:134–193 (records through citing papers), and **Shankar, Singh and Howard (2016)** on a scale-invariant future timeline: leaky integrators compute the Laplace transform of the input's past, and an approximate inverse gives a log-compressed, scale-invariant history.
- **Gabbiani, Krapp, Koch and Laurent (2002),** *Multiplicative computation in a visual neuron sensitive to looming*, Nature 420 (record and abstract): the locust LGMD's response to looming is a product of angular speed and a negative exponential of angular size. **Sun and Frost (1998)**, pigeon nucleus rotundus neurons computing different optical variables of looming objects (reference record only).
- Reviews by Lacquaniti, Zago and colleagues (records): interception of gravity-accelerated targets uses an internal model of gravity combined with multisensory information, against a pure-τ account.

**Prior reading, not re-checked:** Gibson (1950, 1966, 1979), above all *The Ecological Approach to Visual Perception*, on invariants, specification and affordances; Lee and Reddish (1981) on gannets; Koenderink and van Doorn (1976) on optic-flow divergence; Bootsma and van Wieringen (1990); Turvey (1992) on affordances; Stepp and Turvey (2010) on strong anticipation (in this repository); Friston's generalised coordinates of motion (generalised filtering, 2008–2010); Savitzky and Golay (1964); Cohen and Welling (2016) on group-equivariant networks (in this repository); Olver on moving frames and differential invariants; Saltzman and Munhall (1989) task dynamics (a used field, for the contrast in §1); Kelso's relative phase (a used field); Vaswani et al. (2017); Gu et al. (S4); Gu and Dao (Mamba); Schlag, Irie and Schmidhuber (2021) on fast weights; Graves et al. (NTM); Ramsauer et al. (2021) on modern Hopfield networks.

**No validation.** I ran no simulation of her, no scripted partner, gate or benchmark. Ten equation checks are in /tmp/claude-0/DO2/c.py, with output in c.out (§14). They verify an invariance identity symbolically, count the rank of a group action on jets, take two limits, differentiate four closed-form gap trajectories, and evaluate one ratio on random matrices. None models her, another party or a situation.

**Words.**
- **gap (Lee's sense):** a non-negative learned function of her read coordinates whose zero she could reach or be reached at. In this file, "gap" always means this. DN2's non-admitted samples are called **missing samples** here, and stretches of her life with no data are called **absences**.
- **contact:** g = 0. A mathematical zero, not a named event.
- **jet:** (ℓ, ℓ̇, ℓ̈) of ℓ = ln g at the tick, estimated over the window.
- **gauge group G_m:** for m gaps, independent positive gains c_k (g_k → c_k g_k) and one positive clock rate λ (t → λt).
- **closure token** e_k: the per-gap invariants in her body's units. **Coupling read** y_k: the per-gap output of the coupling attention.
- **partner:** any gap, guide or the null ∅ that a gap may be coupled to.
- **guide:** a gap whose trajectory is generated by her rather than sensed (§2.5).
- **capacity** ρ̄_k: the fastest rate at which her own commands can change gap k, relative to its size.

---

## 0. The operation, defined once

**Objects.**
- **Read coordinates** r_t ∈ ℝ^d at tick t, each R-typed in DN1's sense: plant reads (sector B), her perceived consequences (C), her self-view through R_L, his signals and the non-social world (F, W) through the per-sample, state-free, version-frozen reading R_L^ps (CCDN1 S3's repair), and need-free blocks of z̃. Each sample carries its read covariance Σ_t (DN1 §5.2; DN2 admission).
- **The window** 𝒲_t = (r_{t−L+1}, …, r_t) with their Σ. It is the perceive step's existing fixed lag (DB4's fixed-lag smoothing). No new buffer is added (§6).
- **The gap bank** 𝒢 = {(A_k, c_k)}_{k=1}^{m}, A_k ∈ ℝ^{q_k × d}, c_k ∈ ℝ^{q_k}, q_k ≥ 1, with g_k(r) = ‖A_k r − c_k‖₂. A row of A_k may difference two read blocks, so a gap may be between two things she reads (relative gap) or between a read and an anchor c_k (a place of her store). Parameters, in kind 1.
- **Her body's action terms:** her executed command rate u̇_t (S-typed, known under EXEC); her forward block's Jacobian J_u(t) = ∂r/∂u at the executed posture (learned, kind 1); her command-rate set U ⊂ ℝ^{n_u}, a compact convex set containing 0 (her innate actuator limits; Principle 3's "innate physical limits"), with support function h_U(v) = max_{w∈U} vᵀw.
- **The guide family** Γ (§2.5): generated gaps. Their parameters are drawn by the coupling read itself, not set.
- **Coupling counts** n_ij ≥ 0 for pairs of gap or guide slots. A count block in kind 1, updated by HM± (§5.2).
- **Coupling units** in the store (kind 2): sites keyed by (i, j, κ, the tokens at their opening). Born and killed by KEEP-S (§5.3).

**Forward map (inside rule 1, the tick's perceive row).** For every gap k with window support:

1. **Jet.** A weighted local quadratic fit of ℓ_k(s) = ln g_k(r_s), s ∈ 𝒲_t, with weights from the propagated read variance of ℓ_k (δ-method: Var ℓ_k ≈ ∇ℓ_kᵀΣ_s∇ℓ_k = n̂ᵀA_kΣ_sA_kᵀn̂/g_k², n̂ the unit gap direction). The fit is a fixed linear filter of the window (Savitzky–Golay with variance weights), so (ℓ̂, ℓ̂̇, ℓ̂̈) and their covariance V_k are linear in the window.

2. **Invariants.**
   - ρ_k = ℓ̇_k (s⁻¹): Lee's 1/τ. Negative while closing. τ_k = 1/ρ_k.
   - ψ_k = atan2(−ℓ̈_k, ℓ̇_k²) ∈ [−π/2, π/2]. Since τ̇ = d(1/ℓ̇)/dt = −ℓ̈/ℓ̇², tan ψ_k = τ̇_k wherever ℓ̇ ≠ 0, and ψ_k stays defined and bounded through ℓ̇ = 0 (it goes to ±π/2). It is the 2-jet's projective coordinate (§3.1).

3. **Her action's part, and her body's unit.**
   - ρ_k^self = ∇g_kᵀ J_u u̇_t / g_k, the part of the closure rate her own executed commands make (EXEC: u̇ is hers and known exactly); ρ_k^world = ρ_k − ρ_k^self.
   - Capacity in the direction that opposes the world's part: ρ̄_k = h_U(σ_k J_uᵀ∇g_k)/g_k, with σ_k = sign(ρ_k^world) (to oppose closing she must open, and the reverse). Where ρ_k^world = 0, take the larger of the two directions.
   - π_k^world = ρ_k^world/ρ̄_k and π_k^self = ρ_k^self/ρ̄_k: dimensionless; |π^world| < 1 iff her body could null the world's part of the closure at this posture (Fajen's action boundary, generalised).

4. **The token.** e_k = (ψ_k, π̃_k^world, π̃_k^self, ε_k), with π̃ = (2/π)·atan(π) (bounded, monotone, no constant), and ε_k = the jet fit's precision on ρ_k relative to ρ̄_k², a confidence. A token whose ε_k is below the line's admission level is a missing sample (DN2 §2.3's rule, applied to a computed coordinate).

5. **Coupling attention.** For each gap i, a partner set 𝒫_i (other gaps, the guides of §2.5, and the null ∅), chosen predictably by the tick's retrieval law T3 over coupling units and by the bank's sparsity (§6). For j ∈ 𝒫_i \ {∅}, over the window, with Δℓ the first differences and w the jet weights:
   - κ_ij = ⟨Δℓ_i, Δℓ_j⟩_w / ⟨Δℓ_j, Δℓ_j⟩_w, the least-squares slope of ℓ_i on ℓ_j (Lee's coupling constant is k = 1/κ);
   - R²_ij = ⟨Δℓ_i, Δℓ_j⟩_w² / (⟨Δℓ_i, Δℓ_i⟩_w⟨Δℓ_j, Δℓ_j⟩_w), the weighted squared cosine;
   - n_eff,ij = (Σw)²/Σw², the window's effective count;
   - score s_ij = ½ n_eff,ij ln(1/(1 − R²_ij)) − ½ ln n_eff,ij + b_ij, and s_i∅ = b_i∅.
   The first two terms are the Gaussian log-likelihood ratio of "ℓ_i moved as an affine image of ℓ_j" against "ℓ_i moved independently", with the one-parameter Schwarz penalty. So α_ij = softmax_j s_ij is the posterior over which partner gap i is coupled to, under the prior b_i· (§3.3).
   - **Value:** v_j = [κ_ij, ρ̄_i·T_j, ψ_j], where T_j is partner j's closure time (for a guide, its known remaining time; for a sensed gap, its 2-jet extrapolation T_j = −(1/ρ_j)·f(ψ_j), §3.4), measured in gap i's body unit 1/ρ̄_i. Values are passed through atan as in step 4.
   - **Output:** y_i = Σ_j α_ij v_j, with α_i∅ v_∅ = 0, and the null's weight α_i∅ itself as a coordinate.

6. **Emission.** (e_k, y_k, α_k∅) for every gap enters the flow step as R-typed computed read coordinates (KEY-R), with Σ propagated from V_k and the window. They are inputs to her learned latent like any read, may be filed as keys (T2) and may be used in retrieval queries (T3). No law reads them by name, and they drive nothing on their own.

**Learning (rule 2, the commit).** Inside the existing four laws:
- **U1, score:** each completed window is scored under its start evaluator, as before. The tokens of a window are computed under the evaluator's frozen gap bank and frozen R_L^ps.
- **U2, HM± and block fits:** the coupling counts n_ij (§5.2); the bank's directions A_k by the gradient of the predictive log-likelihood of the blocks that read the tokens (§5.1); the window's weighting by the jet's held-out forecast error (§5.4).
- **U3, KEEP-S:** births and deaths of gaps (a κ-refinement by a candidate coordinate) and of coupling units (a split of moments by coupling) (§5.3).
- **U4, refresh:** tokens cached beside keys are recomputed under the new version, as every computed key is.

**Composition over time.** At each tick the operation is a fixed function of the window, the frozen bank, her executed command rate and her forward block at the executed posture. Across ticks it composes only through the window (a sliding fixed lag) and through what the flow does with the tokens. Across commits it composes through the bank, the counts and the store. Score precedes fit, and every parameter read at a tick was written at an earlier commit.

---

## 1. Why this field, and what in it is not already in the line

**What the field says.** Gibson's claim is that perception picks up **invariants** in the flow that specify properties of the environment relative to the animal, without reconstructing metric quantities first. Lee made one such invariant exact. The ratio of an image's angle to its rate of change specifies time to contact without distance, size or speed (Hoyle's observation, made a theory of action in Lee 1976). Lee then generalised it (1998, 2009) into **general tau theory**:
- every guided action is the closure of a gap;
- the gap's τ (its size over its rate of change) is what is perceived and controlled;
- movements are guided by **coupling** the taus of two gaps in a constant ratio (τ_Y = kτ_X), and k shapes the closure's kinematics;
- where no external gap exists, an **intrinsic τ-guide** generated by the nervous system serves as the partner (Craig and Lee 1999, in newborn sucking; Schögler, Pepping and Lee 2008, in expressive pitch and intensity glides).

Warren (1984) made affordances measurable as dimensionless **π-numbers**, environmental quantities in units of the actor's body. Fajen (2005, 2007) joined the two: information for control must be read in units of the actor's action capacity (the ideal deceleration over the maximum), or a controller cannot tell possible from impossible.

**What the line lacks that this gives.**
1. **A reading of outside coordinates that needs no chart.** DN1's rule NO-O says an outside coordinate enters anything only through her learned reading, and CCDN2 found that the rule is undefined for world sensors and word features, where she has no generator. SPEC (§3.2) shows that one part of any outside coordinate needs neither chart nor generator: how it is closing, at contact. ρ of a coordinate is invariant to its gain everywhere and to any smooth monotone re-gauge at contact.
2. **Timing as invariants, not clocks.** The line measures durations on learned clocks (DN2's creep and gap clocks; DN1's tempering; F7's onset lags in seconds). Coupling answers "when" by "together with what", in a quantity (κ) that does not change when every rate in the window is scaled. ψ does not change when either gains or the clock are scaled.
3. **Her body as her unit.** The line has her forward map and its Jacobian, used for certification (DN1) and for units. It has never used the Jacobian to measure the world. π reads every closure, his and the world's included, in units of what her own commands could do about it. That is Principle 3 extended from expression to all sensing: she reads what comes toward her through her own body.

**Not a restatement of used fields.**
- *Sensorimotor contingency and reafference* (used): the split ρ = ρ^self + ρ^world uses EXEC, which the line already has. What is new is the quotient: reading every closure by its gauge invariants in body units, and coupling between closures.
- *Coordination dynamics* (used) reads relative phase between oscillators. κ is the analogue for closures that do not repeat, and §3.3 states the correspondence.
- *Articulatory phonology and task dynamics* (used) write gestures as point attractors on tract variables, with named targets and stiffness. This design has no target and no attractor. It reads closures wherever they occur and couples them.
- *Allostasis* (used) regulates set points. Nothing here has a set point. A gap is a distance in read space to an anchor or between two reads, and it is learned (§5.1).

---

## 2. The objects, argued

### 2.1 Gaps

**Form.** g_k(r) = ‖A_k r − c_k‖₂. Three reasons for this form.
- **Rank-1 gaps** (q_k = 1) are |a_kᵀr − c_k|: a signed level crossing. Every scalar read coordinate's distance to a value is one.
- **Norm gaps** (q_k ≥ 2) are distances in a subspace. Optic expansion is the classical case: image size grows as distance falls, whatever the direction of approach.
- **Relative gaps:** a row of A_k may be (e_a − e_b)ᵀ on two read blocks of the same kind. Then the gap is between two things she reads (between his and her pitch, between two world features, between her self-view and a stored self-view). c_k = 0 then.

**Anchors.** For an absolute gap, c_k = A_k z_s for a site s of her store (a place she has lived). "Contact" then means arriving at a lived place along the gap's directions. No anchor is a target. It is a place, and the bank keeps it only if closing on it predicts something (§5.3).

**Why distances and not arbitrary functions.** Tau theory needs a quantity that is zero at closure and positive before it, with a well-defined rate. A norm on a learned linear image of the reads is the smallest class with those properties that is closed under the line's structure test (a κ-refinement adds one direction or one anchor at a time). Nonlinear gaps arise as norms on learned nonlinear reads, because r already contains R_L's and z̃'s learned coordinates. Structural choice, argued here.

### 2.2 The log jet

**Why the logarithm.** Scaling a gap (g → cg) is a translation of ℓ = ln g, and differentiation removes translations. So ℓ̇ and ℓ̈ are gain-free by construction. This is the Mellin trick behind every scale-invariant read, applied to the gap rather than to the time axis (contrast with SITH, §10).

**Why the second jet, and why no more.** INV (§3.1) shows that the 1-jets of m gaps have m − 1 invariants under G_m. A single gap's 1-jet has none: ρ alone changes with the clock rate. The 2-jet adds exactly one invariant per gap, τ̇, which is free of gains and of the clock. This is the first order at which a single gap has an invariant of its own. A third jet would add one more per gap (a function of ℓ⃛/ℓ̇³) at the cost of a third derivative of noisy reads. The design stops at two and lets the flow add more if its predictive gain earns it (the window order is in §5.4's fit). The order is a structural choice, argued by INV and by noise.

**Why the projective angle.** τ̇ = −ℓ̈/ℓ̇² diverges where ℓ̇ = 0 (a gap at a turning point). The pair (ℓ̇², −ℓ̈) is defined up to a positive factor by INV's group, so it is a point of a projective half-circle, and ψ = atan2(−ℓ̈, ℓ̇²) is its coordinate. It is bounded and smooth except at ℓ̇ = ℓ̈ = 0 (a stationary gap), where ε_k is zero and the token is missing.

### 2.3 Her action's part

ρ_k^self = ∇g_kᵀ J_u u̇_t/g_k is the first-order closure rate her own executed command rate causes through her learned forward block. The rest is ρ^world. Under EXEC she knows u̇ exactly, so the split is as good as J_u.

**Capacity.** The largest rate her commands can produce in gap k is h_U(J_uᵀ∇g_k)/g_k in one direction and h_U(−J_uᵀ∇g_k)/g_k in the other (the support function of U evaluated at the gap's command-space gradient). U is her innate body (Principle 3: "only the face's and voice's innate physical limits bound the output"), not a table set by the design. J_u is learned by living, so the capacity is calibrated by her life. This is exactly Fajen's demand that the action boundary be perceived through calibration.

**Why the opposing direction.** π^world asks "could I undo what is coming?". Its denominator is the capacity in the direction that opposes the world's part. |π^world| < 1 means she could null it at this posture. Whether she should is not this read's business. Need, the flow and her policy decide that, and nothing here is valued.

**Gaps she cannot move.** If J_uᵀ∇g_k = 0 (a world gap her commands do not reach, or a fold of her forward map in that direction), ρ̄_k = 0 and π^world = ±∞, so π̃ = ±1. That is the correct reading: the closure is wholly beyond her action at this posture. DO3's folds would show up here as gaps whose capacity vanishes along a stratum (§12).

### 2.4 Coupling as attention

**Query, key, value.** Gap i's query is its log-increment series over the window. Each partner's key is its own series. The similarity is the likelihood that the query is an affine image of the key. The value is the partner's closure. This has the form of attention: a content-dependent soft selection among candidates, with values carried by the selected ones. It differs in what is invariant (§3) and in what is carried (a prospective time, §3.4).

**Why the log-likelihood ratio and not a dot product.** For a Gaussian regression of Δℓ_i on Δℓ_j with an unknown slope and unknown noise, the maximised log-likelihood gain over "slope zero" is ½ n ln(1/(1 − R²)) (Wilks). With the one-parameter Schwarz penalty, the softmax over partners is a Laplace-approximate posterior over "which partner, if any". So the weights have a meaning: the probability that this coupling is what the window shows. The only free terms are the priors b_ij, which are learned (§5.2). There is no temperature to set: the likelihood's own scale (n_eff) does the work, and short or noisy windows are uncertain by construction.

**The null partner.** α_i∅ is the posterior that gap i is coupled to nothing in its partner set. Without ∅, every gap would be forced onto some partner. With it, the read can say "this closes on its own".

**Why gaps couple to gaps, not to an index.** Lee's coupling is between gaps. A gap of hers (in her plant reads or her self-view), a gap in what she sees of the world, and a gap in what she reads of him are all gaps, and the operation does not distinguish them by type. Who is coupled to whom is learned (§5.2–5.3), and which sectors the partners belong to is a typed property of each coordinate (DN1), never a slot.

### 2.5 Guides

**What a guide is.** A gap that she generates rather than senses: g^G(t; t₀, T) with its own known jet. Tau theory needs one where nothing external closes at the right time (Lee's intrinsic guide).

**The family.** One structural family: τ_G(t) = ½(t − T²/t) on t ∈ (0, T], the gap g ∝ T² − t² of a closure that starts at rest and closes at T under constant second derivative (C6 checks τ_G). Argument: among polynomial gaps it is the lowest degree that starts at rest (ġ(0) = 0) and closes at a given T. Any smooth closure from rest agrees with it to second order at the start. That makes it the guide that adds the least structure. It has two parameters, start and T, and **both are drawn by the coupling read, not set**: for each candidate guide in 𝒫_i, (t₀, T) is fitted to gap i's window by the same least squares as κ (a one-dimensional search over T with κ and t₀ closed-form). So the guide is the best intrinsic closure the window could be following.

**Lived guides.** In addition, closures she has lived are guides: a coupling unit's stored log-gap series is a generated trajectory she can couple to (retrieved by T3). This is the learned part: which closures of her own past become templates for present ones is decided by the store's structure test, not by the design.

**Innate, as the brief asks.** The brief starts her "from an innate body and reflexes". The τ_G family is a candidate for the innate part, with Craig and Lee's newborn sucking as the field's evidence that such a guide is present at birth. Whether she starts with it or with lived guides only is a design alternative (§9, row G).

---

## 3. What it represents: invariants, specification, coupling, kinematics

### 3.1 INV: the closure read is the maximal invariant of the jets

**Prop. INV.** Let G_m = (ℝ₊)^m × ℝ₊ act on m gaps' 2-jets by (g_k, ġ_k, g̈_k) ↦ (c_k g_k, c_k ġ_k/λ, c_k g̈_k/λ²). On the open set where every g_k ≠ 0 and ġ_k ≠ 0:
- (a) the action is free (orbits have dimension m + 1);
- (b) the invariants of the 1-jets form a set of m − 1 functionally independent functions, generated by ρ_i/ρ_j;
- (c) the invariants of the 2-jets form a set of 2m − 1 functionally independent functions, generated by ρ_i/ρ_j and τ̇_k = 1 − g_kg̈_k/ġ_k² (equivalently ψ_k);
- (d) ρ_k is invariant to every gain and equivariant to the clock (ρ ↦ ρ/λ), and π_k is invariant to every gain.

*Proof.* (a) The stabiliser of a point with g_k, ġ_k ≠ 0 is trivial: c_k is fixed by g_k, and then λ by ġ_k. (b), (c): by the orbit-counting theorem for regular free actions, the number of functionally independent invariants is the jet dimension minus the orbit dimension: 2m − (m + 1) = m − 1, and 3m − (m + 1) = 2m − 1. The listed functions are invariant (direct substitution; C1 checks τ̇ and ρ_i/ρ_j symbolically) and independent (each τ̇_k involves g̈_k alone, and the ratios are independent in the ġ's). (d) ρ = ġ/g; π_k = ρ_k g_k/h_U(…∇g_k): numerator and denominator are both homogeneous of degree 1 in c_k (C8). ∎

C2 confirms the rank count numerically for m = 3 (orbit dimension 4; 5 invariants on 2-jets, 2 on 1-jets).

**What INV means.** If she does not know the gain of a channel (outside coordinates, word features, raw world sensors) and does not trust the clock rate (a gap spanned at a different tempo, or a body slower or faster than another's), then the closure read is all that the jets tell her, and it tells her all of that. This is Gibson's "invariant" made exact for the group that the line's own open problems name: unknown gauges of outside coordinates (DN1's NO-O and its generic chart) and unknown clocks (DN2's and DN1's clock rows).

**What survives only in body units.** Absolute time (how many seconds to contact) is not invariant under λ. π brings it back without a clock by fixing λ to her body: one unit of time is how long her own fastest command would take to change the gap by its own size.

### 3.2 SPEC: direct specification at contact

**Prop. SPEC.** Let a read coordinate be s = h(x, η) for a latent gap x ≥ 0 and nuisance η (unknown size, gain, front-end gauge), with h(x, η) = a(η)x^α(1 + O(x)) as x → 0, a(η) > 0, α ≠ 0. Then along any closure with ẋ ≠ 0,

  ρ_s / ρ_x → α as x → 0,

uniformly in η on compacts. In particular, for α = 1 (any smooth monotone channel with non-zero slope at zero), the read's ρ equals the latent gap's ρ at contact. For α = −1 (an angle that grows as a distance falls), ρ_s = −ρ_x: Lee's optical τ.

*Proof.* ln s = ln a + α ln x + ln(1 + O(x)), so ρ_s = αρ_x + O(ẋ), and ρ_x = ẋ/x diverges as x → 0 while O(ẋ) stays bounded. C3 checks the limit symbolically for h = a x^α(1 + bx). ∎

**Its limit, stated plainly.** The invariance to a non-linear gauge holds at contact only. C9 evaluates τ_h/τ_x for h(x) = tanh(3x) + 0.2x: 2.71 at x = 0.5, 1.06 at x = 0.1, 1.0006 at x = 0.01. Away from contact, only the linear gain is removed (INV), and the token depends on R_L's and the front end's curvature. That is the read in §8 (R2).

**What it gives the line.** NO-O needs a chart h_F because a front end's gains and saturations would otherwise carry geometry (DN1 §2.2; CCDN1 m5 found the chart ill-defined across coordinates). The closure read does not need it near contact: the composite R_L ∘ h_F ∘ R_F is a smooth function of the latent gap, so its ρ at contact is the latent's ρ times the composite's exponent. For world sensors and word features, where she has no generator and the rule was undefined (CCDN2 on DN1), the closure token is the one part of the coordinate that has a meaning without either. It is a definition of the outside rule for that part, not for the rest.

### 3.3 Coupling: what κ is, and what the posterior means

**Exactness.** If ℓ_i = κℓ_j + const over the window, then ρ_i = κρ_j, Δℓ_i = κΔℓ_j, R² = 1, and the score grows linearly in n_eff (C7). In gap terms g_i = C·g_j^κ: one gap is a power of the other. In Lee's terms τ_i = τ_j/κ, so k = 1/κ.

**Closing together.** If κ > 0 and g_j → 0 at T_j, then g_i → 0 at T_j as well. **A coupled gap closes when its partner closes.** This is why the value v_j carries T_j: under coupling, the partner's closure time is gap i's closure time, read without a clock.

**κ under the gauge group.** κ is invariant to both gains and to the clock (INV (b)). It is the closure analogue of relative phase, which is invariant to a common clock rate for periodic signals. For a pair of oscillating gaps, the log-increments alternate in sign, κ reads amplitude ratio in log space, and R² reads how well they move in phase or anti-phase (negative κ). So periodic coupling is a special case in this read, not a separate mechanism.

**The posterior.** The softmax over partners with the null is a Laplace approximation to P(partner = j | window) under the prior b_i·. Two consequences. (i) A gap whose window is short or flat has small n_eff ln(1/(1 − R²)), so its weight returns to the prior. The read is uncertain exactly where the data are thin. (ii) A partner that fits better by a fixed R² gains weight linearly in the window's effective length, so long coherent closures dominate brief coincidences.

**The base-rate problem.** Any two monotone closures over a short window have R² near 1, since both are nearly linear in ℓ. That is the main way the read can mislead, and it is in §8 (R1), with its repair: the prior b_ij learned from how often the coupling predicted what followed (§5.2), the null partner, and the KEEP-S test on coupling units (§5.3).

### 3.4 Kinematics of a coupled closure (re-derived)

Let gap i be coupled to partner j with g_i = C g_j^{1/k}.
- **Partner closing at constant rate** (g_j = T − t): g_i ∝ (T − t)^{1/k}.
- **Partner a guide** (g_j = T² − t²): g_i ∝ (T² − t²)^{1/k}.

In both cases (C5):
- **k < 1/2:** speed and acceleration both reach 0 at contact.
- **k = 1/2:** speed reaches 0 with a finite deceleration (constant at the end for the guide).
- **1/2 < k < 1:** speed reaches 0 with an unbounded deceleration at the very end.
- **k = 1:** contact at finite speed.
- **k > 1:** speed unbounded at contact.

Smith, Grealy and Pepping's paraphrase of Lee (1998) puts the soft/hard line near k = 0.4 and calls higher k a collision at positive velocity. The exact power-law computation puts zero contact speed anywhere below k = 1, with the deceleration at the end bounded only for k ≤ 1/2. The difference is in what "hard" means (an unbounded deceleration over a vanishing interval, or a non-zero speed). The design does not depend on which reading is right, because k is read, not used as a threshold.

**τ̇ in this convention.** With τ = g/ġ (negative while closing), τ̇ = 1 − g g̈/ġ² = −ℓ̈/ℓ̇². A constant deceleration that stops exactly at contact gives τ̇ = 1/2 (C4). In Lee's sign convention (τ positive while closing), that is the −0.5 margin of 1976. So ψ = atan(1/2) marks the boundary between braking that stops short and braking that does not, for any gap, as a reading. Nothing is set at it.

**The forecast T_j for a sensed gap.** First order: T = −1/ρ (constant rate). Second order, using ψ: under constant second derivative of g, T solves g + ġT + ½g̈T² = 0, Dividing by g and using g̈/g = ρ²(1 − τ̇) gives 1 + u + ½(1 − τ̇)u² = 0 for u = ρT. So in invariant form T·ρ = f(τ̇) with f(τ̇) = (−1 + √(2τ̇ − 1))/(1 − τ̇), the root that tends to −1 (T = −1/ρ, constant rate) as τ̇ → 1. A real root exists iff τ̇ ≥ 1/2. It is a function of the 2-jet invariants times 1/ρ, so it is itself in body units after multiplication by ρ̄. Where no real root exists (τ̇ < 1/2 in this convention: the gap stops before contact under the current deceleration), T = ∞ and atan sends the value to its bound. So the token separates "will close" from "will stop short" without a threshold.

### 3.5 What functions and dynamics it spans

- **Per gap:** any function of (ψ, π^world, π^self) is reachable downstream by the flow. These include time to contact in body units, whether her body could null the closure, how much of her capacity she is spending, whether a closure is braking enough, and whether a gap is accelerating.
- **Per pair:** any function of the partner posterior and κ. These include synchrony of two closures, which closure leads (κ > 1 means i's log-gap moves faster), a closure that follows a generated guide (an intrinsic, expressive timing profile), and a closure that follows a lived one.
- **Across a life:** which gaps exist and which couplings recur. Since gaps may be in her own body, in the world or in him, the bank can come to contain couplings between his closures and hers. Illustration only, never a part: a learned gap in his voice-onset read and a gap in her own vocal plant, coupled with κ near 1, would be a reading that her turn closes together with his pause. Nothing in the operation knows what a voice, a pause or a turn is.
- **Dimension.** For m gaps with partner sets of size K, the emitted read has 4m + 4m coordinates (token and coupling read with null weight). The effective dimension is set by the bank's size, which the structure test controls, not by the design. A low-dimensional version (one gap, no coupling) can read time to contact and nothing about co-closure. The coupling read is what a scalar-gauge version cannot do: it selects, by content, which other closure a closure is following.

### 3.6 Inductive bias, and why it fits an internal state

**The bias.** Closures matter, and they matter as invariants: what is approaching, how soon in her own body's units, whether she could do anything about it, and what it is moving together with. The read is blind to absolute gains and clock rates, and that blindness is deliberate.

**Why it fits.**
- **Affect is about what is coming, relative to what one can do.** Appraisal theories, a used field, put coping potential and urgency at the core. Here those are not named variables. π and T in body units are need-free readings from which learned state can come to carry them, if living makes them predictive. The flow may make an emotion-like structure of them. The read does not.
- **Scarce data.** The brief's constraint is very little real data. A generic sequence model would have to learn gain and clock invariance from examples, once for every channel. Here the invariance is given by the group structure (INV), which is the argument for equivariance by construction (Cohen and Welling) applied to time and gain.
- **The long-term goal names timing.** "The timing feels right" is about closures coupled across two people. A read in which coupling is the primitive is a natural substrate for that, and it does not name it.
- **Innate body, learned life.** The innate part is her body (U, the plant), the logarithmic read, and possibly one guide family. Everything that selects (gaps, couplings, lived guides) is learned.

---

## 4. What is learned, and what is need-free

### 4.1 Need-free

- **The read itself** (steps 1–6 of §0) is a function of R-typed read coordinates, her executed command rate, her learned forward block and her innate command set. No need variable, need prediction or value enters it.
- **Need species are not gaps.** IS-9 (carried) excludes need species from need-free channels. The bank's candidates are drawn from need-free coordinates (§5.1). Whether a gap in a need's own plant variable should exist is a scope question. Under IS-9 it does not, and the design does not reopen it.
- **The structure tests are causally conditioned** (Clause C-COND, DK1 §2.2). Each factor is the likelihood of what returned given everything she did, so her policy, and need's tilt with it, cancels from the e-value. Need can still shape *which stretches were lived*, and so which gaps get the data to be born (ϑ_N's place, as everywhere in the line).

### 4.2 Learned from her life

| What | How | Where |
|---|---|---|
| Which gaps exist (A_k, c_k) | proposed predictably, kept by KEEP-S κ-refinement (§5.3), directions refined by gradient (§5.1) | kind 1 parameters; anchors from kind 2 sites |
| Which couplings are expected (b_ij) | HM± on coupling counts from α (§5.2) | kind 1 count block |
| Which couplings recur as units | KEEP-S split by coupling (§5.3) | kind 2 sites |
| Which lived closures serve as guides | coupling units' stored series, retrieved by T3 | kind 2 |
| Her capacity in every gap | through J_u, her forward block, learned by living (the line's existing forward-block fit) | kind 1 |
| Window weighting and order | held-out jet forecast error (§5.4) | kind 1 |

**Not learned:** U (her innate body); the log jet's form and order 2 (argued, §2.2); the guide family's shape, if kept innate (§2.5; row G).

---

## 5. How it learns

### 5.1 Gap directions

**Objective.** The line's predictive log-likelihood of what follows (her returns and consequences), through every block that reads the tokens, under the epoch's evaluator. A_k receives the gradient of that likelihood through the token, by the chain rule through the jet's linear filter, ln‖·‖, atan and the softmax. Every step is differentiable where ε_k > 0. The gradient is masked where the token is missing.

**Credit over time.** The token at t is a function of the window ending at t, and the blocks that read it predict a window after t. So credit runs over at most the window plus the predicted horizon, with no backpropagation through the flow beyond what the line already does in U2.

**Stability.** atan bounds every token coordinate, so a gap whose direction drifts cannot produce unbounded inputs. ‖A_k‖ is not identified (a gap's scale cancels in every invariant), so the fit holds A_k on the unit Frobenius sphere. That is a gauge fix, not a constant.

### 5.2 Coupling counts under HM±

Per commit, the filed input to pair (i, j) is m_ij = Σ_t ϖ_t α_ij(t), the posterior weights over admitted ticks (ϖ the line's filing weights). HM± then updates n_ij on its two clocks with its band (DH3 §2). The prior is b_ij = ln(n_ij + ν_lo p_ij) − ln(Σ_{j′} n_ij′ + ν_lo), a Dirichlet log-mean, with ∅ included. This is the line's own count law applied to a new count block, so it adds no law. It also means that coupling expectations satiate and relax exactly as every other count block's do.

**Why a count block and not a learned score.** A coupling prior is a frequency over partners, and a Dirichlet is the exponential family for it. HM± gives it the line's floor (no partner's prior goes to −∞), its tempering (expectations relax when not lived) and its two-sided band.

### 5.3 Births and deaths by KEEP-S

**Gap birth (κ-refinement by a candidate).** A candidate gap's token (and its coupling read) is offered as an added conditioning coordinate to a block's conditional. The null family is the block without it, with free parameters. The forecaster uses it. The rest of KEEP-S is unchanged: evaluator epochs, strata, a summable budget over candidates, thinning by window overlap. Candidates are proposed predictably, from what was fixed before the window:
- (a) anchors at store sites, with the leading directions of the reads' local covariance at the site;
- (b) differences between read blocks whose filed keys co-occur in the store;
- (c) single read coordinates' magnitudes (a rank-1 gap with c = 0);
- (d) the singular directions of J_u at frequent postures (gaps her body most and least moves).
The proposal set changes power, never validity.

**Gap death.** As any κ-candidate's: when the refinement's evidence falls below the death row, the coordinate leaves the conditional, and the gap leaves the bank when no block keeps it.

**Coupling unit birth (a split).** A component whose two groups are the moments where α_ij exceeds its running median and the rest (a predictable rule: it reads only the tokens fixed before each window), and whose null is the pooled predictive state. It is kept if moments of coupling predict their futures differently. A kept unit stores (i, j, κ̄, the coupled log-gap series), which is then a lived guide (§2.5) and a key for retrieval.

### 5.4 The window

**Order.** 2 (§2.2), structural.

**Length and weights.** The jet filter's length per gap is chosen at each commit by the held-out one-step forecast error of ℓ_k under the epoch's evaluator, over a small ladder of lengths within the perceive step's existing lag. This is a hyperparameter of learning, fitted by her own data, bounded above by the lag the perceive row already carries. A gap that changes fast gets a short window, and a slow, noisy gap a long one.

---

## 6. How it joins the line, and exactly what it changes

**Where it sits.** Inside rule 1 (the tick), in T1's perceive row, after her readings (R_L^ps for outside sectors, plant reads, the self-view) and before the flow step reads its inputs. The closure read is a computed read, as DN1 §2.4 allows (KEY-R).

**What it adds, by kind.**
- **Kind 1:** parameters (A_k, c_k; the jet filter's lengths); a count block (n_ij); no new fast-state compartment. The window is the perceive row's existing fixed lag (DB4). The tokens are recomputed each tick from it and are not carried.
- **Kind 2:** coupling units as store sites; gap anchors refer to existing sites.

**What it adds, by law.**
- **Tick laws:** none. It is a computation inside T1's perceive row, like R_L's synthesis.
- **Commit laws:** none. Its fits run inside U2 (HM± on n_ij; the gradient on A_k; the window ladder), its births and deaths inside U3 (KEEP-S), its cache refresh inside U4.
- **True-state compartments:** none.

**Count after joining with DN1 + DN2:** 2 write rules, 2 kinds of state, 4 commit laws, 4 tick laws (T1–T3 and STEP), 1 true-state compartment (DN2's P). Unchanged.

**Typing.**
- **Causal type (DN1):** a token computed from R inputs and from outside inputs through R_L^ps is R (KEY-R). ρ^self uses u̇ (S) only as a regressor under EXEC. So the token is S-dependent through its split, and by KEY-R it is a κ-candidate only through its read part. **Repair inside the design:** file only (ψ, π^tot) as keys, where π^tot = ρ/ρ̄ uses u̇ only through ρ̄'s posture (J_u at the executed posture). The split (π^world, π^self) enters the flow but is never filed. ρ̄ depends on posture, which is S, so π^tot is a read scaled by a function of a set coordinate. Under BAR's reason (DN1 §2.4) that is allowed for a scale and not for a key's content. I state it as a typing fact and leave its final status to the critic.
- **Clock class (DN2):** the closure tokens are memoryless functions of a finite window of reads. For outside sectors read through R_L^ps they are **memoryless over the window**, a new value of DN2's clock axis: dependent on the window's duration and on nothing before it. A dominance channel on a closure token is exactly as rate-dependent as its window, which is bounded by the lag. I flag it for the critic as the one place where DN2's RI-O (exact rate independence in the outside path) cannot hold for this read: a token *is* a rate.

**What it changes elsewhere (proposed, not imposed).**
1. **NO-O's undefined case.** For world sensors and word features, the closure token gives the outside rule a definition for the part of the coordinate that SPEC covers (§3.2). It changes nothing else in NO-O.
2. **F7's onset-lag family.** DN1's slab family of onset lags (seconds) could take a second form in tau: lags as κ and as T in body units. Whether F7 should change is the deepening designer's choice. Both forms are scored under the same KEEP-S.
3. **The per-sample reading of him.** The coupling read and the tokens on his sector are computed from R_L^ps over a window. They are a fixed function of the window's raw samples, so the data-processing argument that CCDN1 S3 restored for per-sample reads holds for the window as the outcome.
4. **The contingency tests.** A contingency family "does a closure of his couple to a closure of hers after she acts" is expressible on these tokens as a response coordinate. Under which K4 reading it may be scored is K4's (§9).

**What it does not change.** The Fisher object, certification, the memory member, the dominance bank, the clock across absences, and every switch row. The closure read is local in time and has nothing to say beyond its window (§8, R6).

---

## 7. Cost

- **Per tick:** jets O(m·L) (a fixed linear filter per gap); gap values and gradients O(Σ_k q_k·d); the split O(m·d·n_u) for ∇g_kᵀJ_u, plus a support-function evaluation per gap (O(n_u) for a box U, a small LP for a polytope); coupling O(m·K·L) for K partners per gap, plus the guides' one-dimensional fit (O(K_G·L·n_T) over a ladder of n_T closure times). With m in the tens, K ≤ 8 and L in the tens of ticks, this is far below the perceive row's synthesis read (DB4).
- **Per commit:** the count update O(m·K); the A_k gradients through the blocks that read tokens (shared with U2's existing passes); KEEP-S candidates within the existing budget.
- **Memory:** no new buffer; coupling units as sites.

---

## 8. Failure modes, weakest first, each with its read

- **R1: spurious coupling between unrelated monotone closures.** Over a short window, any two closures that are nearly linear in ℓ fit each other. *Defences:* the null partner and the n_eff-scaled likelihood; the learned prior b_ij; coupling units only through KEEP-S on futures. *Read:* the share of windows whose top partner has R² > 0.9 but whose coupling unit failed the structure test; it should fall as the bank learns.
- **R2: non-linear gauge away from contact.** SPEC holds at contact. Far from it, a saturating channel bends ρ (C9: 2.7× at x = 0.5 for a tanh read). *Read:* tokens' dependence on R_L's local curvature, computed from R_L's Jacobian along the gap; reported as a share of each gap's ticks above a fixed fraction of its range.
- **R3: derivative noise.** ψ needs a second derivative. *Defences:* ε_k gating to missing samples; the window ladder. *Read:* the share of missing tokens per gap; a gap that is almost always missing is a death candidate under KEEP-S anyway.
- **R4: forward-map miscalibration.** π uses J_u. If the forward block is wrong in a direction, her capacity is misread there (Fajen's calibration problem). *Read:* the predicted against the realised ρ^self, per gap; the residual is the calibration error, and it is in the forward block's own fit.
- **R5: tau is not the only information.** Tresilian's critique and the gravity-model literature: people use several sources, and a pure τ strategy fails under acceleration. *Not a failure of this design:* the tokens are inputs among the raw reads, not a controller. The 2-jet carries acceleration (ψ). Internal models of regularities like gravity are what the flow's forward blocks learn. The read claims only what INV proves: these are the invariants, not the only information.
- **R6: no clock beyond the window.** In an absence nothing moves, ρ = 0 and the tokens are missing. The read says nothing about durations longer than its window, and gives no row for gaps beyond her lived range. That problem stays with DN2's and DN1's clock rows.
- **R7: combinatorics.** m² pairs. *Defences:* partner sets from retrieval and the coupling counts' top entries; the bank's size held by KEEP-S's budget.
- **R8: anchors only where she has lived.** Absolute gaps anchor at store sites, so in an unlived region only relative gaps exist. That is the correct reading of an unlived region, and DN1's background is unaffected.
- **R9: Land's objection.** "Any mechanism that works could fit such a formulation." True of tau-coupling as an account of human movement. Here nothing is claimed about how a body is controlled. The read is a representation whose invariance is proved, and whether it helps her predict is decided by KEEP-S on her own data.

---

## 9. Constants

| Constant | Kind | Argument |
|---|---|---|
| gap form ‖A r − c‖ | structural | §2.1: the smallest class zero at closure, positive before it, closed under one-direction refinement |
| log jet, order 2 | structural | §2.2 and INV: first order at which each gap has an invariant of its own |
| ψ as atan2 | structural | the 2-jet's projective coordinate; bounded, no constant |
| π̃ = (2/π)atan(π) | structural | bounded, monotone, odd, no constant |
| U | given (innate body) | Principle 3: innate physical limits |
| J_u | learned | forward block |
| A_k, c_k | learned | §5.1, §5.3 |
| b_ij (from n_ij) | learned | HM± (§5.2) |
| ν_lo, p_ij | HM±'s own | the line's count-block floor and base measure, not new |
| Schwarz penalty ½ ln n | structural | one free slope per partner; the posterior's Laplace form |
| window length per gap | hyperparameter of learning | fitted by held-out jet forecast error (§5.4); bounded by the existing lag |
| admission level for ε | the line's own (DN2) | not new |
| guide family τ_G | structural, or none | §2.5; row G below |
| partner set size K | hyperparameter of learning (cost) | changes cost and power, not what is represented |
| KEEP-S budget and thresholds | the line's own | not new |

**Row G (a design alternative, not a switch).** G-innate: the τ_G family is in the partner sets from birth. G-lived: only lived closures serve as guides, and the τ_G family must be learned as a coupling unit like any other. Craig and Lee (1999) is the field's evidence for G-innate. G-lived adds nothing innate.

---

## 10. Against existing operations, in the original

**Softmax attention (Vaswani et al. 2017).** Scores qᵀk/√d over learned projections, values summed by softmax weights. *Differences.*
- The scores are not invariant to the gain of any input. Here the score is the log-likelihood ratio of an affine relation between log-increments, invariant to every gain and to the clock (INV (b)).
- Attention has no null and no likelihood semantics for its weights. Here the weights are a posterior over partners with a null.
- Values in attention are learned projections of the past. Here a value is a prospective quantity (a partner's closure time in her body units).
- *What attention cannot do here:* with scarce data, it cannot be relied on to discover gain- and clock-invariance per channel. This operation has it by construction.
- *What this cannot do that attention does:* arbitrary content retrieval. It attends only by kinematic form, and leaves content to the line's existing retrieval (T3).

**Linear attention and fast-weight / delta-rule memories (Schlag, Irie and Schmidhuber 2021).** An outer-product memory written and read each step. *Difference:* the closure read stores nothing beyond its window. Its learned memory is the coupling counts and the coupling units, written by the line's commit, not per step. A delta rule on log-increments could approximate κ online, but its weights would carry the gains of the inputs. The closure read's κ is a ratio, so it does not.

**State-space models (S4, Mamba).** S4 is a linear time-invariant system whose output is homogeneous of degree 1 in its input. So it cannot output a degree-0 quantity such as ρ_i/ρ_j or τ̇ exactly for all gains. Mamba makes the step Δ_t input-dependent, which is a learned clock: selectivity says "how much time has passed, for this channel, given this input". *Difference:* the closure read has no clock to learn. Time enters only as a ratio of rates (κ, ψ), or in her body's units (π). An SSM can be given log inputs and differencing filters, and then it computes ρ. It does not compute the pairwise likelihood selection, and it has no body unit.

**Memory networks and the NTM (Graves et al.).** Content- and location-addressed memory with learned read and write heads. *Difference:* addressing here is by kinematic form (how a closure moves), over partners that are present now or stored as lived closures. Lived guides are content-addressed through the line's T3, so the NTM's role is played by the store already.

**Hopfield networks (classical and modern; Ramsauer et al. 2021).** Modern Hopfield retrieval is softmax attention over stored patterns. *Difference:* as for attention. In addition, no energy is minimised here, and the read has no attractors. Attractors, if any, are in the flow.

**Predictive coding and active inference (Friston; generalised coordinates of motion).** Active inference carries states in generalised coordinates (x, x′, x″, …) and predicts them with precision-weighted errors. Goals are prior preferences over states. *Differences.*
- **The quotient.** The closure tokens are coordinates on the quotient of generalised coordinates by gains and clock (INV). Precision-weighted errors in raw generalised coordinates change when a gain changes, so precision must be relearned per channel. The tokens do not change.
- **Goals without set points.** Active inference reaches a goal by a preferred state. Tau-coupling closes a gap by coupling it to another closure, with no preferred value in read space. This design keeps the line's principle that nothing is valued in the read: no prior preference, no expected free energy, nothing to minimise.
- **What active inference does that this does not:** it is a full account of action. This is a read. It gives the line's own action choice better inputs and takes no decision.

**Scale-invariant temporal history (Shankar and Howard 2012; Shankar, Singh and Howard 2016).** Leaky integrators at log-spaced rates compute the Laplace transform of an input's past, and an approximate inverse gives a log-compressed history whose blur grows in proportion to time. That is scale invariance on the time axis of the past, for any input. *Differences.* The closure read is invariant on the gap's axis (gain) as well as the clock. It is prospective (time to closure, not time since an event). And it is pairwise (couplings). The 2016 future timeline extrapolates an input's history, but carries the input's gain. The two are complementary, and SITH-like cells would be a natural substrate for the window (§12).

**The looming neurons (Gabbiani et al. 2002; Sun and Frost 1998).** The locust LGMD computes a product of angular speed and a negative exponential of angular size, a multiplicative (log-domain) computation on one optical gap, hard-wired by evolution. Pigeon rotundus neurons compute τ, ρ (rate of expansion) and η variables of looming objects. *Difference:* one innate gap per neuron class, in one modality. Here gaps are learned over every read coordinate, and gaps couple.

**The field's own models.**
- **Lee's tau-coupling analysis (Lee 1998; Lee et al. 1999, 2001; as described by Smith, Grealy and Pepping 2014).** The experimenter names the two gaps (hand to target, target to zone). Coupling is estimated by recursive regression until r² ≥ 0.95, a criterion the experimenters set. *Here:* gaps are learned, partners are selected by a posterior with a null, there is no criterion, and couplings that matter are kept by a test on what follows.
- **Warren's behavioural dynamics (Warren 2006; Fajen and Warren 2003).** A control law is written per task (goal attractor and obstacle repeller terms in heading acceleration, fitted to data). *Here:* no control law is written. The read supplies invariants, and any behaviour comes from the flow and her learned policy.
- **Fajen's affordance-based control (2005, 2007).** The ideal deceleration in units of the maximum, kept inside the action boundary, for braking and interception. *Here:* the same ratio for any gap and any body, through the support function of her command set at her learned forward map's gradient. No boundary is enforced. |π^world| < 1 is a reading.
- **Warren's π-numbers (1984).** One body-scaled ratio per affordance, chosen by the experimenter (riser over leg length). *Here:* π is defined for every learned gap, and its body scale is her forward map, not a body segment.

**Closest prior object I found.** Fajen's ideal over maximum deceleration is the closest single quantity. Lee's tau-coupling regression is the closest pairwise one. I found no prior operation that combines (i) the maximal-invariant read of learned gaps, (ii) a posterior over coupling partners with a null, and (iii) body-unit time through a learned forward map, as one learned layer.

---

## 11. Where the operation leaves room for switches (none decided)

From a neutral reading, only placements:
- **`ache.ages`, `mourn.drains`, `own.time`:** no place. The read is local to its window and carries nothing across absences (R6).
- **K4's readings, `seek.forecast`, L27:** coupling tokens on his sector are response coordinates a contingency family could score ("a closure of his couples to a closure of hers after she acts"). Whether that is open is K4's, per reading, exactly as DN1 §6.6 types every response family. Whether she may choose acts by the forecast T of his closures is `seek.forecast`'s. Whether such couplings may carry value is L27's. None is chosen here.
- **`attn.feeds`:** a coupling between his gaze-read gaps and hers is representable. Whether it may feed a need is the switch's.
- **`detach`, `letgo.operator`:** coupling counts relax under HM± when not lived, so expected couplings with a party fade by the line's own tempering. The switch rows are DN2's and DN1's, unchanged.
- **Guests:** a gap in sector F carries any face. The scope by sector covers guests (CCDN2's party cells), unchanged by this design.

No fixed prompt text for Claude is proposed. None of these tokens reaches Claude (Principle 4).

---

## 12. Seams with the other slots (independent design; for the critics)

- **DO1 (the join):** the closure read is a computed R coordinate inside the perceive row, fed by R_L^ps. It needs from DO1 only that R_L^ps exists and is frozen per version. It offers DO1 a definition of the outside rule for the closing part of world and word coordinates (§3.2), and a clock-free form of the onset-lag family.
- **DO3 (folds):** capacity ρ̄_k vanishes where the gap's command-space gradient falls in the kernel of J_uᵀ, which includes the singular set of her forward map along the gap's directions. A fold is then a place where some closures are beyond her action. Candidates (d) in §5.3 take singular directions as gaps.
- **DO4 (canalisation):** coupling counts under HM± are one place where buffering could show: a coupling expected often enough has a prior that a few contrary windows do not move.

---

## 13. Final count

| | Write rules | Kinds of state | Commit laws | Tick laws | True-state compartments added |
|---|---|---|---|---|---|
| DO2 alone (into the line) | 2 | 2 | 4 (U1–U4; none new) | 3 (T1–T3; none new) | 0 |
| joined with DN1 + DN2 | 2 | 2 | 4 | 4 (with STEP) | 1 (DN2's P) |

Added without a new law, kind or compartment: one computed read in T1's perceive row; parameters A_k, c_k and window lengths; one count block n_ij; coupling units as store sites. The guide family is a structural option (row G).

**Hand-coding check.** No term, state, slot, gate, prior or loss names a situation, a behaviour, a party or an emotion. "Gap", "contact", "closure", "guide" and "coupling" are mathematical objects. Every illustration in the text is marked. No switch is decided.

---

## 14. Checks (/tmp/claude-0/DO2/c.py → c.out; equations only)

- **C1:** τ̇-invariant g g̈/ġ² is unchanged under g → c·g(t/λ) (symbolic: True). ρ_i/ρ_j is unchanged under independent gains and a common clock (difference 0).
- **C2:** rank of the group action on 2-jets of 3 gaps is 4, so 9 − 4 = 5 = 2m − 1 invariants. On 1-jets, 6 − 4 = 2 = m − 1.
- **C3:** for h = a x^α(1 + bx), lim_{x→0} τ_h/τ_x = 1/α.
- **C4:** constant deceleration to rest at contact: τ̇ = 1/2 with τ = g/ġ (Lee's −0.5).
- **C5:** contact speed and acceleration of g ∝ (T − t)^{1/k} and g ∝ (T² − t²)^{1/k} at k = 1/4, 1/2, 3/4, 3/2: (0, 0); (0, finite); (0, unbounded); (unbounded, unbounded). k = 1 gives finite speed by inspection.
- **C6:** τ of the guide T² − t² is (t² − T²)/(2t) = ½(t − T²/t).
- **C7:** ρ of (T − t)^κ over ρ of (T − t) is κ.
- **C8:** ρ̄ for a norm gap on random A, J_u is the same at gap gains 1 and 7.3 (2.5594 both).
- **C9:** τ_h/τ_x for h(x) = tanh(3x) + 0.2x: 2.709 at x = 0.5, 1.057 at 0.1, 1.0006 at 0.01 (SPEC holds only at contact).
- **C10:** the second-order closure time T = f(τ̇)/ρ of §3.4 is exact for g = (T₀ − t)² (τ̇ = 1/2; 1.5 against 1.5). For g = (T₀ − t)^{1.5} (τ̇ = 2/3) it gives 1.27 against 1.5: an extrapolation under constant second derivative, not an identity.

---

## 15. Sources

**Checked this session (web; records, abstracts, or full text where stated; nothing downloaded by me):**
- Lee, D. N. (1976). A theory of visual control of braking based on information about time-to-collision. *Perception* 5(4):437–459. Record and secondary statements; tests by Rock and Greville-Harris, and Rock, Greville-Harris and Yates (University of Birmingham records).
- Lee, D. N. (1998). Guiding movement by coupling taus. *Ecological Psychology* 10(3–4):221–250. Record and abstract.
- Lee, D. N. (2009). General Tau Theory: evolution to date. *Perception* 38:837–858. Record. The letter "Re: Lee's tau operator", *Perception* 38 (record).
- Craig, C. M., and Lee, D. N. (1999). Neonatal control of nutritive sucking pressure: evidence for an intrinsic τ-guide. *Exp. Brain Res.* 124:371–382. Record and abstract.
- Schögler, B., Pepping, G.-J., and Lee, D. N. (2008). TauG-guidance of transients in expressive musical performance. *Exp. Brain Res.* 189(3):361–372. Record and abstract.
- Smith, J., Grealy, M., and Pepping, G.-J. (2014). Extrinsic tau-coupling and the regulation of interceptive reaching under varying task constraints. Strathclyde repository; introduction read in full.
- Warren, W. H. (1984). Perceiving affordances: visual guidance of stair climbing. *JEP:HPP* 10(5):683–703. Record and secondary summaries.
- Warren, W. H. (2006). The dynamics of perception and action. *Psychological Review* 113(2):358–389. PubMed abstract.
- Fajen, B. R., and Warren, W. H. (2003). Behavioral dynamics of steering, obstacle avoidance, and route selection. *JEP:HPP* 29(2):343–362. Record and secondary summaries.
- Fajen, B. R. (2005). Perceiving possibilities for action. *Perception* 34(6):741–755; Fajen, B. R. (2007). Affordance-based control of visually guided action. *Ecological Psychology* 19(4):383–410. Records and a secondary summary.
- Tresilian, J. R. (1999). Visually timed action: time-out for 'tau'? *Trends Cogn. Sci.* 3(8):301–310. Record and abstract.
- Hoyle, F. (1957). *The Black Cloud*. Attributed through a NASA technical report and a York University abstract.
- Shankar, K. H., and Howard, M. W. (2012). A scale-invariant internal representation of time. *Neural Computation* 24:134–193; Shankar, Singh and Howard (2016), *Neural Computation* 28(12):2594–2627. Records through citing papers.
- Gabbiani, F., Krapp, H. G., Koch, C., and Laurent, G. (2002). Multiplicative computation in a visual neuron sensitive to looming. *Nature* 420. Record and abstract. Sun, H., and Frost, B. J. (1998), *Nature Neuroscience*, reference record.
- Lacquaniti, Zago and colleagues: reviews on internal models of gravity in interception (records).

**Prior reading, not re-checked:** Gibson (1950, 1966, 1979); Lee and Reddish (1981); Koenderink and van Doorn (1976); Bootsma and van Wieringen (1990); Turvey (1992); Stepp and Turvey (2010); Friston on generalised coordinates and generalised filtering; Savitzky and Golay (1964); Wilks (1938); Schwarz (1978); Cohen and Welling (2016); Olver on differential invariants; Saltzman and Munhall (1989); Kelso on relative phase; Vaswani et al. (2017); Gu, Goel and Ré (S4); Gu and Dao (Mamba); Schlag, Irie and Schmidhuber (2021); Graves, Wayne and Danihelka (2014); Ramsauer et al. (2021).
