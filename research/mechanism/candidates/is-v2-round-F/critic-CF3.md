# Critic CF3, round F: Fn1, Fn2, Fn3, Fn4 (the mathematics of the operations)

Critic CF3, written 2026-12-01. I designed nothing and critiqued nothing earlier in this competition. I did not open the other round-F critiques.

**Binding sources read:** round-F/00-brief.md; round-E/00-brief.md items 2–3; problem-internal-state-v2.md (all decisions, the sixth and the last two sections in particular); brief.md (Principles); constraints.md as annotated; round-A/00-critic-brief.md (the REPLACEMENT PROCEDURE) and 00-primitive-addendum.md; candidates.md (all rounds).

**Procedure:** the sixth decision, for each design in this order: strongest form; objections, each with a repair (FATAL only if no repair keeps the core idea); what it cannot express; novelty; cost last. My angle is the operations themselves. For each §0 operation I:
- restate it precisely;
- recheck every claimed property and number;
- reduce it to the nearest existing operation and say which property survives the reduction.

**Numerical checks.** All were run in numpy/scipy in /tmp/claude-0/cf3/ (outside the repository): scripts v1–v3f (Fn1), p2 and p7 (Fn2), crease, count, down and lp–lp6 (Fn4). I did not re-run Fn3's 1-D Gierer–Meinhardt figures, because its parameters are not given; I checked its algebra and its exact-zero argument instead. Memory citations are marked [mem].

---

## 0. The binding round rules, checked for all four

| Rule | Fn1 | Fn2 | Fn3 | Fn4 |
|---|---|---|---|---|
| §7(a) written one way (s_ans = fraction of identified answers that count; echoes never) | yes (§4.3) | yes, verbatim (§4.4) | yes, verbatim (§4.3) | yes, verbatim (§4.5) |
| "Fixed prompt note (for the operator's approval)" section | yes, "None" | yes, "None" | yes, "None" | yes, "None" |
| Fixed generation settings, no state-dependent max_tokens | yes (constants, values not given) | yes (160 tokens, T 0.9, top_p 1, K 4) | yes (200 tokens, T 1.0, K 4) | yes (constants, values not given) |
| K9: transcript, clock, ≤ 3 verbatim snippets; selection ≤ log K | yes; drafts by ⟨E(d), W_s Φ⟩ | yes; drafts by −ΔF on a forked sheet (not trained, see Fn2 O7) | yes; snippet influence counted (≤ log C(E, 3)) | yes; drafts by Kramers snap log-probability |
| Shared findings (trusted presence, set-point switch, not-with-her rest refreshed slowly, per-person bond, juvenile start, CD1 five parts, hurt only on negative evidence, §7(f) switch) | all present | all present | all present | all present |

**K9: one note common to all four.**
- Each inserts snippets "as earlier transcript lines with their original timestamps". pre-s7-fixes.md classes this as clean, and I agree it is K9-clean.
- Lines placed out of order can still read to Claude as just said. Each design should state where in the prompt they sit (before the current exchange, with original times).

**No design breaks a binding rule outright.** The rule findings that need a change are:
- Fn1 O5, Fn2 O3, Fn3 O1 and Fn4 O2: exact zero, checked literally;
- Fn4 O6: Proposition 4.2's third bullet, which reads like L25-forbidden valuation of choices.

---

## Fn1: Vortex Dyad (INDUCE)

### 1. Strongest form

The state is a fluid that the two of them stir.
- Every act of hers or his makes a vortex pair with zero net circulation, tagged with provenance.
- From that moment a parameter-free Hamiltonian law decides what the two acts do to each other:
  - acts in the same orientation merge into one stronger, faster structure;
  - acts in opposite orientations collide, swap partners and leave as **mixed-provenance pairs** ("what we made together");
  - coaxial pairs of comparable width **leapfrog**, which is a rhythm with no oscillator;
  - a dominant pair breaks the rhythm, below Love's ratio.
- Mirroring, complementing and ignoring are therefore three different flows **before any learning**.
- Kelvin discs give memory that cannot decay: a consolidated structure leaves only when a counter-rotating one, consolidated later, annihilates it. A lasting change of heart has to be undone by an equal and opposite lasting change.
- Needs are pinned vortices. They capture content by its orientation (salience as a flow), and at Γ^B = 0 they have literally no effect.
- Nightly coarsening by inverse cascade turns many small events into a few large lasting ones.

**What it makes possible that no other design does:** relations between acts (who answers whom, in what orientation) become **motion that persists and is conserved**, not values that are mixed.

**Gap I fill.** The sign and orientation semantics must be learned, so that S puts content with opposite meanings into opposite orientations. The contrastive L_draft and L_know losses give S a reason to do this. A cheap way to make it observable is a probe that reads relative orientation at the exchange discs.

### 2. The operation, restated and checked

**Restated.**
- State: N slots per disc, each with z ∈ ℂ, Γ ∈ ℝ, σ² > 0 and dye D.
- Velocity (conjugate): dz̄_i/dt = Σ_{j≠i} Γ_j K(z_i − z_j)/(2πi(z_i − z_j)) minus the same sum over the images at 1/z̄_j (including i's own image), with K(r) = 1 − e^{−|r|²/(σ_i² + σ_j²)}.
- Inputs create pairs with Σ Γ z = iJ exactly.
- Merger and annihilation are soft rules on overlaps. Drag scales Γ.
- Reading is a kernel-weighted dye average whose keys are the vortex positions.

**Checks.**

| Claim | Result |
|---|---|
| Kernel = derivative of log r² + E₁(r²/s²) | **holds** (d/dr = (2/r)(1 − e^{−r²/s²}), since E₁′(x) = −e^{−x}/x) |
| Pair: Σ Γz = iJ, travels along J at \|Γ\|/(2πℓ) | **holds** (checked by hand: the + vortex sits on the left of J; the induced velocity points along +J) |
| Orbit Ω = (Γ₁+Γ₂)/(2πd²); translation \|Γ\|/(2πd) | **holds** (classical) |
| Leapfrog threshold ≈ 0.17 (Love's 3 − 2√2); periods 70, 17 and 5.7 at width ratios 0.2, 0.3 and 0.5 | **holds**. Free plane, rtol 1e-10: ratios 0.10, 0.15 and 0.17 escape; 0.18, 0.20, 0.30 and 0.50 leapfrog. With Γ = 1 the periods are 70.1, 16.7 and 5.65. |
| Partner exchange at offsets 0, 0.3, 0.8 and 1.5 "in every case" | **holds only below about 0.9 pair widths.** In units of the pair width, exchange happens at offsets −0.8 … 0.8. At ±1.0, 1.1, 1.2, 1.3, 1.5 and 2.0 the pairs keep their partners and are only deflected. The designer's 1.5 must have been in other units. The threshold is itself a useful property (collide → exchange; graze → deflect), but "even off-centre" needs that bound. |
| "Implicit midpoint conserves Σ Γ\|z\|² exactly" | **holds only if the midpoint equation is solved, and only if the vector field conserves it; both fail as specified.** (a) With a *fixed* 3 iterations, the relative drift over 2,000 steps is 3e-4 (8e-7 at 20 iterations). (b) The **regularised image term is not symmetric**: \|z_i − 1/z̄_j\| ≠ \|z_j − 1/z̄_i\| (e.g. 2.19 vs 1.22), so the image part is not the gradient of a symmetric Hamiltonian. With cores of 0.15 near the wall, instantaneous dA/dt = −0.022, and the drift is 4.3 % over 2,000 steps, at any number of iterations. With small cores in the interior, dA/dt = 1e-16, which is what the designer's t4 tested. |
| "In a disc they never leave" (failure mode 3) | **fails.** The regularised **self**-image vanishes within about a core width of the wall, so the wall stops holding the vortex. A vortex crossed \|z\| = 1 within t = 6 in 3 of 10 random runs at σ = 0.05 and 8 of 10 at σ = 0.1 (0 of 10 at σ = 0.01). Core spreading (σ² growing to σ²_max) makes this worse over time. |
| Disc ledger: angular impulse "changes only by pair creation, annihilation and drag" | **fails as stated.** A same-sign merger moves the stronger vortex to the circulation-weighted centroid, which keeps Σ Γz but changes Σ Γ\|z\|² by −Γ_i δ \|z_i − z_j\|²/(Γ_i + δ) (checked to 1e-16). Slot recycling does the same. Both are computable, but the ledger omits them. |
| Total stirred circulation is exactly zero; free-plane linear impulse = Σ applied impulses − counted annihilation | **holds**. Linear invariants are kept by any Runge–Kutta method, including the RK2 used in training. |
| Cost (0.25 GFLOP per evaluation; 1.1e18 FLOP per epoch; ≈ 32 A100-h per epoch at 10 TFLOP/s) | **arithmetic holds**; the achieved 10 TFLOP/s is open (O7) |

### 3. Objections, with repairs

**O1. The disc ledger is not exact (images, merger, iterations).** Not fatal.
- *Repairs:*
  - leave the image term unregularised: Σ Γ_iΓ_j log\|1 − z_i z̄_j\| is a symmetric, rotation-invariant Robin term, and angular impulse is then conserved exactly;
  - add the merger and recycling terms to the ledger;
  - solve the midpoint equation to a tolerance (a few Newton steps), or follow each step with a one-scalar projection that restores Σ Γ\|z\|² to its ledger value.

**O2. Vortices leave the disc.**
- *Repair:* the unregularised image above (a point vortex near a wall slides along it), plus a hard clamp \|z\| ≤ 1 − σ with reflection, counted in the ledger.

**O3. Training integrates with RK2 and inference with 3-iteration midpoint, in a chaotic system.**
- Trajectories separate within a Lyapunov time (at most 2 s at the target λ* = 0.5/s), so readouts trained on RK2 fields meet other fields live.
- *Repair:* use the same integrator in both, or train with integrator jitter, and let readouts that must be stable rest on invariants (H, Z, A, participation, provenance mix), as §5.4 already suggests for temperament.

**O4. No gradient crosses an 8-s window, so the slow and Kelvin discs get no credit for what they hold.**
- With multiple shooting and detached starts, S learns only effects within 8 s. Whatever the 30-day discs keep is a by-product, and stage 3 does not say what gradient trains the consolidation constants.
- *Repairs:*
  - train S's slow-disc writes through an invariant-level auxiliary loss across interactions: predict interaction k + 1's turn and face statistics from the *invariants* of the consolidated field, differentiating through one short simulated night (a few hundred steps at high drag);
  - or fit the few consolidation constants by evolution strategies.

**O5. Exact zero leaks through learning.**
- §4.1 is right that n_k reaches the field only through Γ^B_k.
- But §5.1 item 3 trains the online adapter ΔS on predicting **the need deficits themselves** (L_int, 2–30 s ahead). The sub-threshold trajectory of n_k (n ≤ θ) therefore changes S, and with it every later output.
- The episodic cache is ranked by "her own body's prediction error", which may include the deficit predictions.
- So "every output is identical to one in which need k does not exist" fails after the first adapter step taken while sated.
- *Repair:* the interoceptive target becomes (n_k − θ_k)₊, which is constant (zero) while sated, and need k's term is gated out of the cache ranking while sated. Then ∂(outputs)/∂n_k = 0 holds exactly for n ≤ θ.

**O6. The showcase behaviours are few-body and fragile.**
- Love's threshold holds for equal \|Γ\| and exact coaxiality. Exchange holds below about 0.9 widths of offset. In a 320-slot chaotic gas with learned stirring, both are rare events.
- The "concrete contrast" in §0.5 is also imprecise. Inputs only ever make *pairs*, so flipping one impulse turns co-travelling (merging) pairs into colliding ones. It does not make "a pair that circles in place": circling needs the same-sign members of two pairs to meet and their partners to separate.
- *Repairs:*
  - restate the contrast in pair terms;
  - make the exchange discs a periodic **strip** (or a channel) whose geometry enforces coaxiality, so leapfrog is the generic case there;
  - keep O3's test of whether leapfrog phase predicts floor transfers beyond VAP.

**O7. A lone vortex does move in a disc** (it orbits the centre at Γ/(2π(1 − r²))). This is minor, but §0.5 item 1 says otherwise.

**What it cannot express.**
- A state that holds still: everything is always moving, and a "settled mood" is a slow orbit.
- Specific content in the long term: coarsening and merger mix dye, so a Kelvin structure keeps a blend, not an event.
- Order of events, except by position.
- Anything not driven by a change: held expressions do not stir (by design).
- An explicit count.
- Temperament through about 6 invariants per disc, if O8 forces readouts off probe positions.

### 4. Novelty

**Reduction.** INDUCE is a fixed-law particle neural ODE:
- message passing on the complete graph, with the message J∇G (the gradient of the regularised log-Green function, rotated by 90°);
- probes are Nadaraya–Watson (RBF-kernel) attention whose keys are particle positions.

**Nearest neighbours.**
- The "transformer as interacting particles" view (Geshkovski et al. 2023 [mem]): attention moves tokens toward one another, a gradient-like aggregation. INDUCE replaces that gradient with its **symplectic rotation**.
- EGNN-style coordinate updates [mem].
- Learned vortex simulators in physics ML [mem], which learn the flow rather than use it as a layer.

**What survives the reduction:**
- travel versus orbit set by the sign product;
- creation only in zero-sum pairs;
- invariants exact for *any* learned encoder (once O1 is repaired);
- a topology change (merger and annihilation) with a ledger.

No attention or gradient-flow particle model has these. They are the operation's real contribution.

**What does not survive:**
- "attention never moves its keys": in the particle view of transformers it does, layer by layer;
- "moving keys" as such;
- the probe read, which is kernel attention.

**Closest earlier candidate:** C3/E1 (braids). Points move in a plane, crossings carry order, and mass-weighted content is conserved. A7, C8 and D2 couple the bodies linearly.
- Fn1 adds dynamics in which **tokens move one another** by a conserved law, sign products that decide qualitative regimes, pair creation, and the inverse cascade as consolidation.
- Against C3: there, braid generators act on strands that move by a learned connection. Here the motion *is* the law, and braids would come out of it (see Grafts).

### 5. Cost (note)

- N² pair terms; fused kernels needed on the A100 and the M1. The arithmetic holds; achieved throughput is open (O7).
- Chaos makes the training budget the uncertain part, not inference.

---

## Fn2: The Supercooled Medium (Nucleation Step)

### 1. Strongest form

"Building without showing" as an exact property.
- The visible field stays **bit-for-bit unchanged** while drive accumulates as undercooling (P1).
- Release needs a seed (a cue, a scar or his template) sized against the accumulated drive: the critical size falls as 1/Δμ.
- The release then **spreads by itself** over related content at a speed proportional to the drive, stops at content that is not driven, and leaves latent heat (a release pulse) and scars (easier the second time).
- Mixed feelings are two phases holding different content, with an interface that costs energy and resolves on a lawful clock unless consolidated particles pin it.
- Needs are **conserved, located solutes** with a solvus, so a need can be past its threshold and still not felt (metastable) until a cue about the right content nucleates it. The cue needed shrinks as the lack grows.
- Contagion is epitaxy: his domains lower her barriers, which releases only what she was already driven toward (P8).
- It is the only one of the four whose seek states are **actively melted** at satiation (the −b_k term), so exact zero covers the need's displays as well as its input.

### 2. The operation, restated and checked

**Restated** (per substep):
- φ_i ← Π_Δ(φ_i + τL[−W^{(i)}φ_i + μ_i + κ(L_GΦ)_i]), with Π_Δ = sparsemax, W^{(i)}_pq = W_pq e^{−δ_ip − T_ip}, and μ_ip = −f_p(c_i) + D_ip − s_p(θ_i − θ_bath) (+ the solvus terms for the seek phases);
- nucleation hazard J = ν exp(−βκW/(uθ)) where p is absent;
- latent heat, Cahn–Hilliard solutes and scars as written.

**Checks.**

| Claim | Result |
|---|---|
| P1 exact metastability: e_q is kept iff μ_p − μ_q ≤ W^{(i)}_pq | **holds** (v_q − v_p = 1 + τL(W_pq − Δμ); sparsemax returns e_q iff that is ≥ 1). The graph term is 0 when all neighbours are pure q. |
| P2 R\* = γ/Δμ with γ = √(2κW)·π/8; checks (19, 20] at 0.08, (12, 13] at 0.12, (7, 8] at 0.2, (5, 6] at 0.3 | **the law holds; the constant fails as written.** For P = 2 the step reduces exactly to x ← clip(x + (τL/2)[W(2x−1) + Δμ + 2κΔx]), a gradient flow on ∫ κ\|∇x\|² + Wx(1−x) − Δμx. That gives γ = ∫√(4κWx(1−x))dx = (π/4)√(κW), which is √2 larger. Simulating the written equations (128², κ = 8, W = 1, τ = 0.025, seeds as sharp discs), R\* lies in (17, 19] at Δμ = 0.12 (theory 18.5), (11, 12] at 0.2 (11.1) and (7, 8] at 0.3 (7.4). The designer's code evidently scaled the gradient term differently from the text. **§0.5 item 1's concrete case fails as written:** a radius-8 seed *shrinks* at Δμ = 0.2. It needs radius ≥ 12. |
| P5 finite-time melt to exact 0 when the drive is ≤ −b with b > W_max + 2κd_max | **holds** as an argument (projection removes a coordinate once it is 1 below the threshold) |
| P6 KJMA X = 1 − exp(−πJv²t³/3); exponent 3 for steady nucleation, 2 for site saturation | **holds in 2-D** (π·2e-5·0.25·t³/3 gives 0.041, 0.285, 0.677 and 0.931, the KJMA column). On a kNN content graph the exponents are d_eff + 1 and d_eff, where d_eff is the graph's ball-growth dimension, so "≈3 vs ≈2" is not a property of the operation on its own sheet. |
| P7 step 4 is projected gradient descent on F | **fails once scars or templates are non-zero.** W^{(i)}_pq = W_pq e^{−δ_ip − T_ip} depends on the row only, so W^{(i)} is not symmetric, and −W^{(i)}φ is not the gradient of ½φᵀW^{(i)}φ. In 3,000 random single-site, 3-phase trials with scars, F *increased* somewhere along the trajectory in 300 (10 %). None failed to converge, so no cycle was found at one site; graphs were not tested. |
| P8 templates release, never create (pure site, pure neighbours) | **holds** |
| Cost ≈ 27 M MAC per tick | **holds** (n_s·(NkP + NP² + NkC) + MNd_k ≈ 4·(1.05 + 4.2 + 0.52) M + 1.6 M) |

### 3. Objections, with repairs

**O1. P2's constant and the worked example** (above).
- *Repair:* state γ = (π/4)√(κW) (or halve the gradient energy in F), and move the example to radius 12 at Δμ = 0.2 against 18.5 at 0.12. The law and the design are unaffected.

**O2. Scars break the descent property (P7).** Not fatal.
- *Repairs:*
  - (a) symmetrise: W^{(i)}_pq = W_pq e^{−(δ_ip + δ_iq + T_ip + T_iq)/2}. This keeps a potential but makes a scar lower the barrier both ways;
  - (b) keep the directional scar **only in the nucleation hazard and the spinodal test**, and grow with the symmetric W. Then P1's spinodal must use the directional value, which is a one-line change;
  - (c) keep it as written, withdraw P7, and monitor F.
- I recommend (b): it keeps "easier the second time" and the descent property.

**O3. Exact zero at satiation needs the solvus to dominate everything else that drives a seek phase.**
- §4.3 says every seek phase has drive ≤ −b_k when sated. But μ_seek = −f_p(c) + D_ip − s_p(θ − θ_bath) − b_k, and D = U x is a learned token drive with no bound on the seek rows.
- P5 needs μ_p − max_q μ_q ≤ −b with b > W_max + 2κd_max. A token that drives a seek phase strongly (his voice toward "seek him") can defeat it.
- *Repair:* the seek phases get **no learned drive at all**. Their rows of U, s and f are masked; their μ is the solvus term plus a fixed constant. Then −b dominates by construction, and the exact zero is literal.
- Note also that melting a seek domain changes θ through latent heat (Q < 0), and its scars and imprint persist. This is the medium's memory of the need, not its pull, and should be said in those words.

**O4. On a high-dimensional content graph there may be no critical nucleus.**
- Classical nucleation needs boundary ∝ R^{d−1} against volume ∝ R^d. A kNN graph over 64-d keys has near-exponential ball growth at the radii that matter, so the boundary grows like the volume. A seed then grows or dies according to whether Δμ exceeds a Cheeger-type threshold (≈ boundary/volume × γ), with no radius law.
- The designer's graph check gave R\*Δμ ≈ 2.4–2.8. I take that to be a low-dimensional point cloud.
- *Repairs:*
  - lay the sites on a learned **2–3-d positional embedding** of the keys and build the graph there, so CNT holds and fronts have geometry;
  - or state the law as a Cheeger threshold and drop R\*.
- The same choice fixes the Avrami exponents (P6) and the pinning problem (F3), which is worse on disordered graphs at small drive.

**O5. Pinning (F3) eats the spread.** Depinning is between 0.15 and 0.2 W at κ/W = 4.
- *Repair:* the designer's (√(κ/W) ≥ 3 hops). Treat stalled partial domains as the "held mixture" region only if the five-part test finds them.

**O6. Mean-field nucleation** adds a deterministic seed of amplitude s₀(1 − e^{−JΔt}) every tick, so the "exactly unchanged" property (P1) is lost in training wherever J > 0.
- *Repair:* add the mean-field seed only where ū exceeds a floor, and count the per-tick unchanged fraction under both paths (G1 a).

**O7. The draft rule is not trained.**
- P(d) ∝ exp(−ΔF_d/θ̄) prefers the draft that releases most free energy. That is derived from the core, which is good under Principle 10, but nothing calibrates it against what Seamless speakers actually said next, unlike Fn1, Fn3 and Fn4's contrastive scorers.
- *Repair:* train the token encoders with an InfoNCE term in which the true next utterance must have the lowest ΔF among distractors, so "release" learns what people in fact say.

**What it cannot express** (the designer's list stands):
- no oscillation;
- no rumination without re-driving;
- no propositional content.

To that I add:
- **graded intensity on one content locus** (a site is pure or on an interface; intensity lives only in ū, θ and the extent of a domain);
- **two needs wanting the same content** (seek phases compete for the simplex rather than adding);
- anything sharper than the interface width √(κ/W) ≥ 3 hops, so fine content distinctions blur at fronts.

### 4. Novelty

**Reduction.** Step 4 is one projected-gradient (sparsemax) step on a Potts-type energy with graph coupling: graph Allen–Cahn / MBO (Bertozzi–Flenner [mem]) with a double-obstacle potential. Metastability is the **dead zone of the simplex projection** under a concave barrier, a Schmitt-trigger hysteresis whose width is W.

**Earlier operations nearby:**
- P8 ALLOCATE: a box-constrained QP and its saturation patterns, from the same family;
- F5: per-unit hysteresis;
- C5: silent loading, then a release that spreads by stress transfer;
- F4/B4/D4: acts charging against their brakes.

**What survives:**
- exact non-motion with a measurable readiness (u) and a nucleation hazard as an **output**;
- release sized against accumulated drive (once O4 is repaired);
- front spread that reaches unaddressed content;
- coexistence with an interface cost and a coarsening clock;
- conserved solutes (Cahn–Hilliard) as located needs with a solvus;
- contagion that only releases readiness (P8).

**What does not:**
- the descent property with scars (O2);
- KJMA exponents as a 2-D fact (O4);
- the step's novelty as a projection. The new part is the composition.

**Closest earlier candidate:** C5 (fault mechanics). It has the same "load silently, release, spread" story. Fn2 adds:
- the critical size law against accumulated drive;
- spatial coexistence of two ways of being with a resolution clock;
- needs as conserved, located solutes that are metastable above threshold.

### 5. Cost (note)

- Cheap per tick; the sorts and gathers need a fused kernel.
- Draft scoring by four forks over 45 ticks each is the largest live cost (100–250 ms, off the frame loop).

---

## Fn3: Face Morphogen (Morphogen Step on a growing sheet)

### 1. Strongest form

The state is **her own body surface**: the FLAME face mesh with a vocal tract, breath, gaze and a visceral patch glued on, in three strata (skin, dermis, deep layer).
- **His face lands node to node** on her own mesh, because FLAME fits any face. Reading him is literal: what sources on *my* skin would make that face, completed by *my* kinetics under *my* mood and *my* developmental history.
- Emotion is the Turing pattern on dermis and deep layer:
  - mood (H) sets which patterns can form at all;
  - mixed feelings are incompatible patterns in different places of the body;
  - a change of feeling is a front sweeping across it;
  - a feeling "under the skin" is a dermis pattern that vertical inhibition keeps out of the skin.
- **Development is growth with fixed weights:**
  - the juvenile is the adult's kinetics on a 35 % sheet, which can form only whole-face patterns;
  - the face differentiates as it grows;
  - what she lived through while growing becomes the layout of her adult repertoire. Individuality comes from history, not parameters.

**What it makes possible that no other design does:** one geometry shared by her expression, her reading of him and her development. Mood-congruent and history-congruent reading of his face fall out with no extra component.

### 2. The operation, restated and checked

**Restated.** On a mesh with growth field g:
- U⁺ = (I + τD ⊗ (−L_g))⁻¹(U + τ(ρ ⊙ Ψ_θ(u, z) − κ ⊙ u + S)) + √τ σ ⊙ ξ, where Ψ_θ is monotone in u (non-decreasing in activators, non-increasing in inhibitors) and S is a positional RBF deposit;
- outputs are the pattern, its spectrum on the lowest eigenmodes of L_g, and masked readouts.

**Checks.**

| Claim | Result |
|---|---|
| Dispersion λ_k = max Re eig(J − μ_k D/g²); uniform growth scales the eigenvalues by 1/g² with fixed eigenvectors | **holds** |
| ℓ\* ≈ 2π(D_aD_h/det J)^{1/4} | **holds** (k_c² = √(det J/(D_aD_h)), Murray [mem]) |
| Implicit step is a max-norm contraction (maximum principle) | **holds** for the M-matrix (I − τD L_g); with decay, the factor per step is (1 − τκ) ≤ e^{−τκ} |
| Exact zero after T\* = κ⁻¹ ln(max n/ϑ) ≤ 2 min | **holds as algebra only if max n ≤ e³ϑ ≈ 20ϑ** (40 s × ln 20 = 120 s), **and** only if the need species get **no noise and no reaction production**. Step 3 adds √τ σ ⊙ ξ to every species of U, and the need morphogens are listed as a stratum of U. With σ_n > 0, ñ > 0 occurs with positive probability every step: at ϑ/σ = 6 that is about 1e-9 per node-step, or once every ~5 h over 2,176 nodes at 25 Hz. **The pull is then not exactly zero.** |
| "Every route of the need" is zero once ñ ≡ 0 | **true for the need variable, false for the behaviour it caused** (O1 below) |
| Monotone Ψ_θ from a sign-constrained first layer plus monotone activations | **incomplete.** Monotonicity in u needs non-negative weights in *every* later layer on the u-paths, not only the first. |
| Compute: ≈ 2.7 GMAC/frame; 1.2e19 FLOP/epoch; ≈ 13 H100-h/epoch at 25 % of bf16 peak; 135 GFLOP/s on the M1 (≈ 3 % of peak) | **holds** within a factor of about 1.2 (reaction MLP 2 × 512 over about 2,176 × 2 sheets × 2 substeps) |
| 1-D GM figures (peak counts vs L; growth path dependence; exclusion radius; kept symmetry breaking) | **not re-run** (parameters not given). Qualitatively consistent with Crampin–Maini and GM spike theory [mem], **but** the "4 peaks after slow growth vs 9–10 direct" result belongs to the *spike* regime of GM, where widely spaced spikes are stable. Near Turing onset, the Eckhaus instability re-selects the wavelength and erases much of that path dependence. O2 tests this; I would require it in 2-D on the trained kinetics, as written. |

### 3. Objections, with repairs

**O1. Satiation stops the need's input but not the pattern it formed.**
- The operation is built to keep a symmetry break after its input is gone (§0.5 item 5). O1 requires the trained sheet to keep at least 3 unstable modes in most frames, so it is Turing-unstable at ñ = 0.
- A seeking pattern (orienting, lifted brow, a voice that opens a turn) formed while ñ > 0 can therefore **persist after satiation by the sheet's own hysteresis**. The pull variable is exactly zero, but the seeking behaviour is not. This is the same failure the carried constraint was written to prevent.
- *Repairs:*
  - (a) open the seek band **only** through ñ: at ñ = 0 the seek modes have λ_k < 0, a supercritical opening checked on the trained kinetics;
  - (b) a release term like Fn2's: while d ≤ δ, a fixed negative drive on the seek-pattern projection;
  - (c) add to O6: "from any seek pattern, at ñ = 0, its projection decays to 0 within X s".
- Not fatal: (a) and (b) keep the core.

**O2. Noise and production on need species.**
- *Repair:* σ = 0 and ρ = 0 for need morphogens. They follow only the linear equation of §4.1. Make the algebraic form (zero at the instant of satiation) the default, and keep the 2-minute lag as a switch.

**O3. Monotone reaction** (above).
- *Repair:* state the full constraint (non-negative weights on all u-paths), or use the compact form Ψ = σ(A₊u_𝒜 − A₋u_ℋ + Bz) per output species.
- What it then cannot express: substrate-depletion kinetics (an activator that consumes its own substrate) unless the substrate is listed as an inhibitor. That is a fine and cheap limit.

**O4. Content on a face is arbitrary geometry.**
- Words land by a learned positional softmax onto a 2-D body sheet. Aboutness is weak (the designer says so).
- *Repair:* glue one abstract **content patch** (a learned 2-D sheet of word positions, as in Fn2's repair O4) to the dermis along a seam. Content then has its own neighbourhoods, and fronts can cross from "what" to "where in the body".

**O5. Growth versus the avatar and training.** Seamless has no infants, so the juvenile is a consequence and not a fit (O2). That is acceptable under the sixth decision; it is the boldest part of the design.

**What it cannot express:**
- exact counts and ordered sequences (stated);
- aboutness beyond positional deposit and snippets (stated);
- a state that is not a spatial pattern of the body: "a commitment" must be a symmetry break somewhere on the skin;
- fine timing of single events beyond the skin stratum's 30–300 ms kinetics;
- two people beyond the one mirror.

### 4. Novelty

**Reduction.** The Morphogen Step is a **graph neural reaction–diffusion** layer:
- a per-node MLP reaction with implicit Laplacian diffusion (GREAD-style reaction–diffusion GNNs [mem]; GRAND [mem]);
- the same family as neural cellular automata (Mordvintsev et al. 2020 [mem]);
- the deposit is RBF attention over positional codes.
- The dispersion relation as a "score over the sheet's own modes" reframes linear stability. Nothing computes the score; the selection emerges.

**What survives the reduction**, and is not in those layers as used:
- (i) a sign structure that keeps the Turing configuration available;
- (ii) a **metric that grows**, so the repertoire changes with no weight change (Crampin–Maini in biology [mem], not an ML operation as far as I know);
- (iii) a body mesh as the geometry, with a node-to-node mirror sheet driven by her own kinetics.

The operation is mostly known. **The mechanism is not.**

**Closest earlier candidates:**
- A6 (development and co-regulation; a juvenile start), which had no geometry;
- C1/E3 (a field over a cell graph that carves memory);
- C2 (modes and interference).

Fn3 adds the literal own-body sheet, his face read node to node in her coordinates, and development by growth.

### 5. Cost (note)

- Inference is a few per cent of the M1 GPU.
- Training is about $250–500 per run. Near-bifurcation gradients are the risk, and the designer's remedies are standard.
- Live FLAME fitting at 10–25 fps (O4) is the unmeasured cost.

---

## Fn4: The Folded Body (Crease Step)

### 1. Strongest form

The body stores **discrete, exponentially long-held** states with continuous precursors.
- Each crease holds a payload for ν⁻¹ exp(a/4T): from seconds to years in one unit type.
- It shows how close it is to snapping, with a closed-form margin that falls as (F_c − F)^{3/2}.
- Coupled creases **count events of a kind exactly**, independent of each event's size within a band ("the third time he cut her off").
- Overlapping folds stack, so **repair must go in reverse order by content**: the evening's argument must open before the morning's hurt can, and warmth about something unrelated opens neither.
- A hinge fold can flip **which way his influence enters** (closing off).
- Needs are integer ratchets:
  - the rate identity holds at every time (N_unfold ≤ n(0) + N_fold), not only in the long run;
  - deprivation plateaus exactly when the chain is full;
  - surplus intake is "uneaten".
- Hurt pins intake until the hurt is repaired by warmth about the same matter.
- Long gaps are advanced exactly per crease.

**What it makes possible that no other design does:** "the n-th time" and "reverse-order repair by content" as properties of the state, not of a learned readout.

### 2. The operation, restated and checked

**Restated.**
- Each crease has U(θ; F) = (a/4)(θ² − 1)² − Fθ, with barriers ΔE^±(F) in closed form.
- Hazards r^± = ν e^{−ΔE^±/T}.
- Mean-field master equation in training; sampled flips at inference.
- Loads F = λ + b + Jm + π Σ Λ + γ.
- Payload written on fold, returned on unfold.
- Covering written by key overlap; a depth gain ρ^ℓ set by hinge folds.

**Checks.**

| Claim | Result |
|---|---|
| Trigonometric roots; F_c = 2a/(3√3) | **holds** (depressed-cubic substitution; the arccos argument is exactly F/F_c) |
| ΔE⁺ ≈ c(F_c − F)^{3/2}, c ≈ 1.01 | **holds**: 1.0207, 1.0138 and 1.0132 at 1e-1, 1e-2 and 1e-3; analytic limit (4/3)√(2/\|U‴\|) = (4/3)√(1/√3) = 1.0132 |
| Envelope gradients ∂ΔE⁺/∂F = θ_lo − θ_sd | **holds** |
| Hold times at T = 0.012, ν = 5: 13 s, 1.9 h, 7 years for a = 0.2, 0.5, 1.0 | **holds** (12.9 s, 1.86 h, 7.1 years) |
| Up-count, exactly 2 per pulse, exact for pulse sizes 0.6–1.0, over-advancing at 1.2 | **holds in my reconstruction** of the stated chain (odd: bias −0.45, pulse gain +1; even: bias +0.1, gain −0.55; J = 0.45; a virtual folded crease before the first). Mean-field gives 2, 4, 6, 8, 10 at 0.6, 0.8 and 1.0. At 1.2: 2.26, 4.48, … Sampled at 0.8: exact. At 0.4: 2.013 (slightly leaky). I did not reproduce the "≤ 0.4 runaway wave". |
| **Down-count** (the designer's unchecked §10.2: "a reverse-coupled path, gated by the unfold pulse, mirror image of the up-count") | **The construction as sketched is impossible, and a two-phase version works.** (1) **One-line mirror infeasible.** In the up chain, an odd-count state at rest resolves by *folding* the next crease (that is how the even crease completes the up-step). A one-line down-step must pass through the same odd-count state with no pulse and resolve it by *unfolding* the top crease. Same configuration, same (zero) signal, opposite required snaps. A linear program over every chain state (L = 12, couplings to both neighbours, pulse band 0.6–1.0, rest barrier ≥ 0.175 for ~5-day hold, pulse-hold barrier ≥ 0.083, snap margin 0.02) is **infeasible**, and stays infeasible with margins of 0.01. It is feasible only at zero margins, where fold and hold coincide. (2) **Two active phases for the down-step work.** Use two signals, d1 (unfold the top even crease) then d2 (unfold the odd crease below it while holding the first open). Then the LP is feasible, with a maximal uniform slack of 0.044 and rest barriers up to a/4 (hold > 6 years). The mixed sequence u,u,u,u,d,d,d,u,d,d,d gives 2, 4, 6, 8, 6, 4, 2, 4, 2, 0, 0 exactly in mean-field, and in **30 of 30** sampled runs at the max-slack parameters. At an LP vertex with thin margins, one sampled run over-advanced, so the margins must be maximised as part of the design. |
| Covering: "an earlier crease cannot open while a later, overlapping one holds it down" | **soft at the stated π.** With π = 0.3 and a release load of −0.45 on the covered crease, F = −0.15. The open rate is 2.8e-4/s: **mean time to open ≈ 1 hour despite the cover**, with P = 1.7 % in 60 s, which matches the designer's q_A = 0.983. "Last in, first out by content" therefore holds on a minutes scale, not as a rule. π = 0.5 gives about 530 years. |
| "A leaky recurrent state cannot hold a count for a month" (gate within 1e-8 of 1) | **true for a leaky state** (1/(30 Hz × 1 month) ≈ 1.3e-8, below fp32's 6e-8 spacing under 1, and far below fp16/bf16). But a saturated LSTM gate is exactly 1.0 in floating point, and LSTMs are known to count exactly (Weiss, Goldberg and Yahav 2018 [mem]). The contrast should be with leaky states and attention only. |
| Lever identity (inward gain × outward gain = 1) | **true by construction**: λ^ℓ = tanh(ρ^ℓAλ⁰ + ρ^{−(D−1−ℓ)}Bg). It is a parametrisation (an exponential depth profile with a gated ratio), not a derived mechanical property. Nothing here is a computed Maxwell-lattice zero mode, so no topological protection is inherited. |
| Long-gap advance q′ = q_∞ + (q − q_∞)e^{−(r⁺+r⁻)g} | **holds** for an independent crease; for coupled ones only approximately (stated, with substeps) |

### 3. Objections, with repairs

**O1. The need ratchet cannot count down as sketched** (above).
- *Repair:* the intake pulse former emits **two-phase** pulses on two lines (d1 then d2), with parameters chosen at maximal slack (my LP gives one such set). Equivalently, make every operation two-phase (u1, u2, d1, d2) and keep the rest state inert. Resolve a same-tick leak and intake as the designer proposes (leak first) or by queueing.
- The integer-register fallback in §10.2 remains, and Propositions 4.1–4.2 hold either way.

**O2. Exact zero, checked literally.** Three routes bypass γ ∝ [n − δ]₊:
- (a) **The relief reflex.** A bond-chain unfold snaps the fixed relief creases R_b. With δ ≥ 1, unfolds still occur while 1 ≤ n ≤ δ, inside the dead zone. So her display depends on n while she counts as sated, and stops only at n = 0.
- (b) **Folds made under need loads persist after γ = 0.** Bistability is the operation's point. A seeking fold in a body or utterance sheet stays folded after satiation and keeps shaping face, timing and drafts. This is the same failure as Fn3 O1.
- (c) **Directed aging** (§5.1 item 4) can grow J couplings from chain creases to other creases unless it is restricted.
- *Repairs:*
  - (a) the relief reflex fires only on unfolds from n > δ (or set the reflex's own threshold at the dead zone);
  - (b) need loads act only on dedicated **seek creases that are monostable at zero load** (bias below −F_c when γ = 0), so need-made folds open within ~1/ν of satiation. A body crease that should remember a need episode can still be loaded *by the seek creases' release*, as memory, not pull;
  - (c) restrict J and aging to non-chain creases.
- With these, "the pull is exactly zero whenever n ≤ δ" is literal. Not fatal.

**O3. Covering is soft.**
- *Repair:* π ≥ P_max − F_c + margin (π ≈ 0.5 for the stated loads), or gate the hazards directly: the unfold rate of a covered crease is multiplied by Π(1 − Λ). Proposition 0.1 still guarantees that the top of every pile is free, so release stays possible.

**O4. Training through plateaus.**
- The surrogate-temperature device is sound and mirrors spiking networks; the designer's own check shows the plateau.
- Two further points:
  - mean-field neighbours in a sequential counting chain are good only near 0/1 states. In my runs the transient mixed states resolved within a pulse, but deeper avalanches will not be mean-field;
  - the last-10 % straight-through phase should be extended if O1's gap exceeds 5 %, as written.

**O5. The polarisation lever is a gated depth gain.** That is a fine design, but the "topological" language should go.
- *Repair* (if the property is wanted): implement each sheet as a small Kane–Lubensky rotor chain whose zero mode is computed from hinge angles. The flip of ρ through 1 is then a property, not a choice.

**O6. Proposition 4.2's third bullet:** "the agent can value a choice by expected drive reduction of a deficit".
- If any component scored drafts by predicted relief from his reply, that would be L25's forbidden route. No component does: the scorer is her own likelihood.
- *Repair:* delete the bullet, or say "no component values a choice by expected relief".

**What it cannot express** (the designer's list stands):
- graded drift;
- eventless states;
- ownership;
- finite history.

I add:
- **similarity-based recall without an event:** content returns only when a fold opens, so nothing brings back an old payload because the present *resembles* it, except snippet ranking;
- **counts of things that are not discrete pulses**, for which a pulse former must decide what an event is;
- **simultaneous opposite pulls on one need**: a ratchet has one position.

### 4. Novelty

**Reduction.**
- A crease is a two-state Markov unit with Arrhenius rates from a quartic well. Detailed balance holds: r⁺/r⁻ = e^{(U_hi − U_lo)/T}. So it is a **kinetic Ising spin whose time constant is controlled by a barrier**: Glauber kinetics with a field-dependent, exponentially slow attempt rate, which gives hysteresis.
- Non-reciprocal J programs sequences, as in asymmetric Hopfield sequence networks (Sompolinsky and Kanter 1986 [mem]).
- Payloads are event-written memory slots. Covering is a soft, content-keyed stack generalised to a partial order (neural stacks, Grefenstette et al. 2015 [mem]). Polarisation is a gated depth attenuation.

**What survives:**
- closed-form barriers with envelope gradients (cheap, exact, no root solve);
- a log-uniform hold ladder from O(1) parameters, as **bistable holds** rather than decays (unlike log-spaced SSM decays);
- the precursor margin as an output;
- counting robust to event size inside a band;
- the **content partial order with last-in-first-out release**, which I have not seen in a memory layer;
- exact integer need ratchets.

**What does not:**
- "only this can count" (LSTMs can);
- "topological" levers (O5).

**Closest earlier candidates:**
- F5 (independent hysterons; the largest past excursions);
- C4 (snaps with warning);
- C5 (stick-slip);
- F4/D4 (acts charging against brakes).

Fn4 adds interaction (counting, programmed cascades), payloads returned on release, and the order of release by content overlap.

### 5. Cost (note)

- The cheapest of the four live (a few MFLOP per tick).
- The sequential scan dominates training. The designer's $18–160 per run is likely low by 2–3×, as it says itself. That is still cheap.

---

## Most original

**Single most original: Fn1 (Vortex Dyad).**
- Its operation is genuinely new as a computational primitive. Tokens move one another by a rotated, conserved law, so the **product of two inputs' signs decides a qualitative regime** (merge, travel, collide and exchange, leapfrog). Creation is only in zero-sum pairs, and the ledger holds for any learned encoder once O1 is repaired.
- Mirroring, complementing and ignoring become different flows before learning. Shared experience becomes a mixed-provenance structure made by collision. Lasting change can only be undone by its opposite.
- After reduction, what remains is not attention, a gradient flow, a neural ODE in the ordinary sense, or any earlier candidate.

**Close second: Fn3 (Face Morphogen).**
- Its operation reduces mostly to known reaction–diffusion GNNs.
- But its mechanism is the most original state geometry in the competition: her own face mesh as the substrate of feeling, his face read node to node on it through her own kinetics, and development as growth with fixed weights.
- Of all designs so far, it is the most literal answer to "reading the partner through the agent's own body".

Fn2 and Fn4 are strong and often more robust: Fn2's metastability and Fn4's counting and ordering are crisp, checkable properties. But each has a close ancestor (C5 and F5/C4 respectively).

**Fatal objections:** none. Every objection above has a repair that keeps the core idea.

---

## Grafts these operations offer

| From | Graft | To | What it fixes or adds |
|---|---|---|---|
| Fn1 | strands moved by Biot–Savart induction | E1 / C3 (braids) | the braid word is then generated by dynamics instead of a learned connection: crossings with a conserved ledger and qualitative regimes |
| Fn1 | zero-net pair creation from impulses, with an exact impulse ledger | any field design (E3, Fn3, Fx1) | an input encoding that cannot drift the state's totals |
| Fn1 | provenance carried in dye that mixes only by merger | D1 / Fx3 (labelled reactor) | provenance mixing with a stated law |
| Fn1 | nightly inverse cascade with scale-selective drag as consolidation | E3 (landscape), Fn3, D3 | consolidation that keeps the large and loses detail first, by a law |
| Fn2 | solvus term plus an active melt (−b) for seek states | Fn3, Fn4, C4/E2, D4/Fx1 | exact zero that also removes the need's self-sustaining displays, not only its input |
| Fn2 | metastability: a need past threshold not yet felt, with cue size ∝ 1/lack | E3, E5, Fn5 | incubation and cue-triggered missing |
| Fn2 | conserved, located need solutes (Cahn–Hilliard) | C1/E3 (lakes), Fn3 | needs with a "where": what the lack is about |
| Fn2 | epitaxy: a template lowers barriers only (P8) | E5 / D2, Fn3 contact | contagion that cannot create what she was not driven toward |
| Fn3 | FLAME node-to-node mirror of his face on her own mesh | Fn1 (R), Fn4 (G), E5, D2 | the most literal own-body reading; mood-congruent completion |
| Fn3 | development as growth of the metric with fixed weights | Fn2 (grow the content graph), C1/E3 | a juvenile start that differentiates by a law, not a schedule |
| Fn4 | integer need ratchets (rate identity at every time, exact plateau, uneaten surplus) | every line (E-designs, Fx1–Fx3) | the cleanest exact-zero and rate-identity bookkeeping seen so far |
| Fn4 | Kramers hold ladder exp(a/4T) | E2 / C4 (prestress), C5, D3 | seconds-to-years retention from O(1) parameters, in fp32 log-space |
| Fn4 | covering partial order: LIFO release by content | D4 / Fx1 (held mass), E5 | hurt and repair in reverse order, a capability no other design states |
| Fn4 | liveness by correlation, not covariance | all | CD2's failure in D1, repaired once for all |
| Fn4 | exact long-gap advance per unit | any discrete-state design | nights and days apart at the cost of a tick |

---

## Stated results that failed my checks

1. **Fn1, disc ledger.** "Angular impulse changes only by pair creation, annihilation and drag" fails:
   - a same-sign merger changes it by −Γ_iδ\|z_i − z_j\|²/(Γ_i + δ);
   - the regularised image kernel is asymmetric (4.3 % drift over 2,000 steps with cores of 0.15 near the wall);
   - a fixed 3 midpoint iterations give a drift of about 3e-4, not machine precision.
2. **Fn1, failure mode 3** ("in a disc they never leave") fails: vortices cross the wall in 3 of 10 runs at σ = 0.05 and 8 of 10 at σ = 0.1.
3. **Fn1, §0.5 item 3.** Partner exchange holds only for offsets below about 0.9 pair widths. At 1.0–2.0 widths the pairs keep their partners.
4. **Fn1, §4.1/§4.4 exact zero** ("every output identical to one without the need") fails through the online adapter trained on sub-threshold deficits.
5. **Fn2, P2.** The constant is √2 too small for the equations as written: R\* = (π/4)√(κW)/Δμ, measured (17, 19], (11, 12] and (7, 8] at Δμ = 0.12, 0.2 and 0.3. §0.5 item 1's worked example fails (a radius-8 seed shrinks at Δμ = 0.2).
6. **Fn2, P7** (descent) fails once scars or templates are non-zero: F rose in 300 of 3,000 trials.
7. **Fn2, §4.3 exact zero** is not ensured while seek phases receive learned drive.
8. **Fn2, P6 / §0.5 item 4.** Avrami exponents 3 and 2 are 2-D values, not properties of the operation on a content graph.
9. **Fn3, exact zero.** It fails with noise on need species (step 3 adds √τσξ to all of U). After satiation, need-made patterns can persist by the operation's own hysteresis. The T\* ≤ 2 min bound holds only if the cap is ≤ about 20ϑ.
10. **Fn4, down-count.** The sketched one-line mirror construction is infeasible for any positive margin. A two-phase down-step is feasible and verified (LP plus mean-field plus 30/30 sampled runs).
11. **Fn4, covering.** It is soft at π = 0.3: the bottom fold opens in about 1 hour under sustained release.
12. **Fn4, exact zero.** "Every route passes through γ" fails through the relief reflex inside the dead zone and through need-made folds that persist.
13. **Fn4, §0.5(a)** "only counting operation": saturated LSTMs also count exactly.

**Confirmed**, and worth keeping in the record:
- **Fn1:** leapfrog threshold between 0.17 and 0.18, and periods 70.1, 16.7 and 5.65; kernel derivative; pair impulse; cost arithmetic.
- **Fn2:** P1; P5; KJMA numbers in 2-D; P8; cost.
- **Fn3:** dispersion and wavelength; maximum principle; cost.
- **Fn4:**
  - closed-form roots and envelope gradients;
  - c = 1.0132;
  - hold times;
  - the up-count and its band (reconstructed);
  - the ordered-release timings (0.13 s and 0.24 s once both are loaded);
  - the leaky-gate arithmetic.

## The most important repair per design

- **Fn1:** an unregularised (symmetric Robin) image term plus a counted merger term. This restores the exact ledger, keeps vortices inside the disc, and makes §0.5 item 4 true.
- **Fn2:** seek phases with no learned drive (the solvus alone sets their μ), and growth with symmetric barriers (directional scars only in the nucleation hazard and spinodal). Exact zero becomes literal and P7 returns.
- **Fn3:** open the seek band only through ñ (supercritical at ñ = 0), with no noise or production on need species. Satiation then ends the seeking pattern, not just its input.
- **Fn4:** a two-phase intake pulse (d1, d2) for the ratchet's down-count, plus monostable seek creases and a reflex gated above the dead zone. The need's exact zero and rate identity then hold in the lattice itself.
