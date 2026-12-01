# Round C critique CC4: the mathematics of the operations (C1, C2, C3, C5, C10)

Critic CC4. I designed nothing in round C. Written 2026-12-01 under round-C/00-brief.md §3, the REPLACEMENT PROCEDURE of round-A/00-critic-brief.md (sixth decision: strongest form, objections each with a repair, novelty, cost last; no averaging; one most-original pick), and the primitive addendum (§0 "The operation" first; "useful on its own, or an existing operation renamed").

**My angle.** For each design's core operation I restate it precisely, check the equations and claimed properties step by step, reduce it against known operations (attention, convolution, SSM scans, linear recurrences, message passing, optimal transport, normalising flows, neural ODEs/CDEs, Hopfield updates, mixture of experts, graph Laplacian diffusion, holographic reduced representations, rough-path signatures, P1–P8, F5–F8), and say which property survives the reduction and which does not.

**Checks.** Numerical checks marked **[ran]** were run in numpy/scipy in a scratch directory outside the repository (/tmp/claude-0/cc4); the scripts are not part of the repository. Anything cited from memory, without a note in this repository, is marked **[mem]**.

**Bottom line in one paragraph.** No objection below is fatal. All five apply the converged repairs (K9, exact zero, the bond-intake list, no output trained toward him, human reader space with a live mask) and expose report 24 §7 (a)–(k) as switches. Mathematically:
- **C3's Soft-Crossing Holonomy** is the one operation whose defining property (a non-abelian recurrent transport that is exactly invariant to every deformation that does not change who passed whom) survives reduction to known operations. It is a linear controlled differential equation whose vector fields are constrained to make the connection flat, and I know of no sequence layer with that property.
- **C1's Incise** reduces, at fixed terrain, to a personalised-PageRank-type resolvent (and to P1's operation without the connection). What survives is the flux→terrain feedback with thresholds and flow-gated layered recall: a memory written as **routes between states**, with recall depth set by the strength of the present.
- **C2's Conjugate Hologram** reduces to a compressed outer-product (linear-attention) memory, a unitary layer read by its adjoint, and a selective complex SSM. What survives is the coherence gate: the binding window set by the spectral width of the state itself. Two claimed properties do not survive as stated (the inversion "with no inverse weights", and the beat).
- **C5's RUPTURE** is a new recurrent cell, not a new mixing operation: a sheet of excitable units with a log-time healing variable, velocity weakening and a signed lateral kernel. Its stated cascade bound is false (counterexample below), and repairable.
- **C10's settle** is iterated Gaussian-kernel (Hopfield) attention with additive logit biases, fused with two Gaussian priors. The operation is borrowed. What is new is the data structure it settles over: values that ripen with time (hindsight-filled two-sided log-time ribbons), with an exact scale covariance that makes "a minute stands for an hour" a shift of bands.

---

## C1. The Watershed (Incise)

### C1.1 Strongest form

If it works, C1 is a state whose **long-term memory is a geometry written by the state's own traffic**. A single landscape holds:
- the moment (water);
- episodes and moods (sediment strata);
- temperament and relationships (carved bedrock).

What is remembered is not a pattern but **a route**: where her states have flowed together, cut deeper, and now gather more. Three things follow that nothing else in rounds A–C has together:
1. **Granularity grows with lived flow.** Tributaries are carved where she has lived a lot. A new partner starts on coarse population relief; a long relationship has a finely branched basin of its own.
2. **Each place has its own memory length, set by use.** Knickpoints travel upstream at a speed set by discharge, so trunk routes adapt in days and rarely visited headwaters keep their shape for months. No learned per-weight rate is needed.
3. **Recall depth is set by the strength of the present.** A trickle touches only the newest sediment; a flood cuts down to old layers and puts their content back in the water. "Only a big present reaches far back" is a mechanism, not a heuristic.

Needs as drowned valleys (relief exposed in proportion to deficit, min(R, c·D)) give an exact zero that is a property of the topography. Tracers give exact bookkeeping of how much of the water at any cell is his, hers or recalled.

**Gap I fill.** The designer leaves open (open 10) whether the surface includes the water W. The strongest form keeps W in the surface: lakes of state water filling and spilling are what make brooding (evaporative concentration in closed basins) and sudden overflow possible. Training can use the linear variant (route on h + s; parallel scan over ticks) for the first stages and switch on W for fine-tuning.

### C1.2 The operation, restated

Given a sparse k-NN graph over N cells with learned keys, a surface η = h + s (+ W, − exposure), rain r ≥ 0 and content V:
- **(I1) Routing.** P_ij = w_ij / (w_0 + Σ_j′ w_ij′), with w_ij = σ((η_i − η_j)/ε) · exp(β(η_i − η_j)/ℓ_ij).
- **(I2) Accumulation.** Q = (I − B)⁻¹ r and C = (I − B)⁻¹ V, with B = Pᵀ diag(1 − e).
- **(I3–I5) Carving.** Stream power Ω = K Q^m S^n, thresholded. Transport-limited deposition is a second resolvent. Strata are pushed and popped per cell.
- **(I6) Transient.** A linear-reservoir step on the same routing.

### C1.3 Equations checked

- **Convergence of (I2): correct.** The columns of B sum to (1 − e_j)·Σ_i P_ji ≤ 1 − e_min, so ‖B‖₁ ≤ 1 − e_min, and the stated tail bound (1 − e_min)^l ‖r‖₁/e_min holds in the 1-norm.
- **"Path length can be hundreds of cells" (§0.5 item 1): wrong as designed.** With ε > 0, the soft routing has P_ij > 0 and P_ji > 0 on every edge (both sigmoids are positive), so the graph has cycles. Convergence then **needs** the per-node loss e_min = 0.05. But that loss attenuates a contribution by (0.95)^hops: 0.36 after 20 hops, 0.046 after 60, 0.006 after 100, 2·10⁻⁷ after 300 [ran]. The effective reach is a few tens of cells, not hundreds. The exact long-range sum exists only in the hard limit (ε → 0), where the graph is a DAG and the solve needs no loss, but routing is then not differentiable.
  - *Repair (keeps the core):* make the routing **downhill-only and continuous**: w_ij = ((η_i − η_j)₊)^p · exp(β(η_i − η_j)/ℓ_ij) with p ≥ 1. The weight vanishes continuously as a divide is approached, so routing stays differentiable through a divide move. The graph is a DAG for every η, so B is nilpotent and the solve is exact in one topological pass with **e = 0 allowed on channel cells**. Losses then become a modelling choice (evaporation in lakes), not a convergence crutch. On GPU, a level-synchronous pass over η-sorted wavefronts replaces the 64-step Neumann series.
- **(I6)'s fixed point is not (I2)'s: the claim α ⊙ W* = Q is false for e ≠ 0, and the pits leak.**
  - Solving the fixed point of (I6) gives F = α ⊙ W* = (D − diag(1 − e) Pᵀ)⁻¹ r, with D = diag(1 + e(1 − α)/α). It differs from Q = (I − Pᵀ diag(1 − e))⁻¹ r in two ways. (i) Evaporation also acts on stored water every tick, not only per hop. (ii) The loss is applied at the receiving cell, not at the sending cell.
  - On a 60-cell test terrain the two differ by up to 52 %; the corrected formula matches the iteration to 10⁻¹⁵ [ran].
  - Separately, (I6) routes α ⊙ W through Pᵀ, but the "stays at i" remainder P_i0 = w_0/(w_0 + Σw) is **not returned to i**. Water assigned to "stay" is deleted. A pit therefore does not hold its water in the transient form, and every cell leaks a further 8–12 % of its outflow at w_0 = 0.2 [ran].
  - *Repair:* add P_i0 α_i W_i back to W_i in (I6). Either define the settled form as F above, or move the loss in (I2) to the receiving node, so the two forms agree. This is bookkeeping and leaves the idea untouched, but the lakes of §4, the brooding of §2.3 and Proposition 3 all rely on pits holding water.
- **Gradient at dry cells.** Q^m with m ≈ 0.5 has an infinite derivative at Q = 0, and most cells are dry. *Repair:* (Q + q₀)^m − q₀^m.
- **Proposition 1 (exact zero): correct** as stated. min(R, 0) = 0; the inflow token is ∝ D_k; nothing else reads V_k or D_k.
- **Proposition 3 (rate identity).** With the constant leak λ⁰ > 0, V_k can go negative. Clamp it at 0. The identity then holds as stated.
- **Bond intake (§4.4).** It is computed on the dry structural surface h + s from Π_A ẑ_his. That surface does not depend on the current deficit, so the "read before the need moves the state" repair holds.

### C1.4 Reduction: is Incise an existing operation renamed?

- **(I2) at fixed terrain is a resolvent of a state-dependent random-walk operator.** It is personalised PageRank / APPNP propagation [mem] with transitions set by heights, the flow-accumulation algorithm of hydrology (Braun–Willett, as cited), and P1's CovProp with U ≡ I on a directed graph (P1 §0.3(d) lists that limit). **What does not survive:** "a terrain-defined transitive sum in one operation that attention cannot compute". The transitive sum is a solve; an implicit layer (DEQ [mem]), APPNP or L rounds of message passing compute it. Attention can also make its mixing set state-dependent through the query. *Concrete counterexample to the claim as distinctive:* APPNP with a transition matrix computed from per-node scalars computes exactly Q.
- **The carving loop (flux reinforces the conduit that carries it) has a close relative:** the Physarum solver (Tero, Kobayashi and Nakagaki 2007 [mem]), where tube conductance grows with |flux| and decays otherwise, and which converges to transport networks. The geomorphology adds four things Physarum lacks:
  - thresholds (θ_b, θ_s), so small flows write nothing;
  - deposition into **layered content stacks** (LIFO strata) that a later strong flow pops, newest first;
  - capture (whole-network reassignment);
  - knickpoint propagation (use-dependent memory length).
- **What survives the reduction.**
  - A memory written by **flux feedback on routes**. Hopfield and linear-attention memories write outer products or points; neither channelises.
  - **Flow-gated stack recall.** Recall depth is a function of present discharge. Neural stacks [mem] pop by a learned control signal, not by the size of the present.
  - Exact tracer provenance under linear transport.

These are real, and as far as I know new as a sequence-model memory.

### C1.5 Objections with repairs

1. **Content does not select routes.** Routing (I1) depends only on scalar heights. The 32-d content is a passive tracer: two waters with different content at one cell flow identically, and at a confluence they mix linearly (C = (I − B)⁻¹ V). Content-dependent selection, the brief's "level of attention" criterion, happens only at rain placement (a keyed top-32 softmax) and in the readout pooling. The core itself is content-blind.
   - *Repair from the field: sorting.* Give sediment a content-dependent settling length ξ(c) = ξ₀ exp(⟨w_ξ, c⟩), so different content drops in different places along the same channel (graded bedding).
   - *Repair from the field: lithology.* Make the entrainment threshold depend on the similarity between the flowing content and the top layer, θ_s,i(c) = θ_s · exp(−γ⟨c_i, c_layer⟩): a flow cuts easily through rock laid down by similar content. Recall then becomes **content-addressed as well as route-addressed**, and the strata become a key-value store whose key is the present's content and whose depth is its strength.
   - Optionally, give the routing several "fluids" (d_f ≈ 4 water types with type-specific β), so content can take different routes over the same terrain.
2. **Short reach under soft routing.** See C1.3. *Repair:* downhill-only continuous routing.
3. **(I6) bookkeeping.** See C1.3. *Repair:* return the stay fraction; reconcile the loss placement.
4. **One great river.** Admitted by the designer. The counter-forces (uplift, creep, the threshold) are innate rates, and the meta-learned K may go to 0 (open 1). *Repair:* add a drainage-density band to the training loss (already listed) **and** log basin-count entropy per relationship as a monitored statistic. Keep K's floor at zero, as the designer does, so that collapse is visible.
5. **No internal rhythm and no anticipation** (designer's §10.2). Water runs downhill, so there are no cycles. *Repair (the designer's own sketch, made concrete):* an "atmosphere" low-rank kernel that re-rains evaporated water, r_atm = U_a V_aᵀ (e ⊙ W). This gives activity in silence and allows oscillation through the loop. For anticipation, graft C10's or F3's future ribbon as rain of expected events.

**What it cannot express** (beyond the designer's list):
- **Content-specific routing.** The same place in key space routes all contents alike (objection 1).
- **Graded opposition.** The terrain has only heights, and the content has no sign that changes flow. "Wanting and not wanting the same thing" can only be two basins wet at once.
- **Within-cell interaction of contents** other than linear mixing and the norm-based evaporite precipitation.

### C1.6 Novelty and closest earlier candidate

**New at the level of attention:** a state-written memory of routes, with flux-feedback channelisation, thresholded writes and flow-gated layered recall (§C1.4).

**Borrowed:**
- the accumulation (a PageRank/APPNP resolvent; P1's operation without the connection);
- the thresholded, size-not-recency write (F5's spirit, in a different form);
- the drive-reduction carving of the drowned valleys (Keramati–Gutkin, as cited);
- tracer provenance (B1's labels that the reactions ignore; A7's exact flux split).

**Closest earlier candidates:**
- **A2** (an energy landscape over a learned latent);
- **P1** (a resolvent of a graph operator);
- **F5** (memory kept by size).

C1 adds what none of them has: **the landscape is written by the state's own flow while living.** A2's landscape is trained and fixed; F5's hysterons do not route; P1's graph is rebuilt from content each step and remembers nothing.

### C1.7 Converged repairs and switches

All applied: K9 with draft likelihood and exhumation snippets; exact zero (Proposition 1); the bond-intake table with every item; an echo kernel identified by jitter (A6's instrument); human reader space with a live mask.

§7 (a)–(k) are switches. (g) is recorded as "not applicable". **Small repair:** make (g) a switch as C5 does, with a per-relationship re-weighting of the affiliative subspace A within bounds. Then a pair whose warmth shows as non-smiles can feed the bond if the operator so chooses.

### C1.8 Cost (note)

About 0.2 GB and 5–10 ms per tick on the M1 (the exact DAG solve on CPU is natural here). Training is sequential across ticks once W is in the surface, so it depends on a fused routing kernel (×3–5 without one).

The downhill-only repair **lowers** cost: one topological pass instead of 64 Neumann steps. Runs on the M1.

---

## C2. The Conjugate Hologram

### C2.1 Strongest form

If it works, C2 is the only design in which **what is bound to what in memory is decided by how regular the state is**, and in which **reading the partner is one reverse pass through the agent's own body**, with a calibrated scalar for how well he fits that body.
- **Steady (narrowband) state:** long coherence time; she links what he said a minute ago to now.
- **Unsettled (broadband) state:** she binds only near-simultaneous events.

That is a mechanism-level prediction about memory under arousal-like states that no other candidate makes.

Reading him:
- Focus quality Q_t says "I can / cannot read him today".
- The per-person phase screen A_j learns his idiosyncratic channel by maximising focus sharpness. That is scale-invariant (it cannot prefer him smiling more) and unitary (it cannot collapse his expressions).

The cavity gives multistable, oscillatory and competing modes:
- mode competition through shared gain;
- rest as spatial hole-burning (tiredness is in the patterns she has used);
- injection locking as entrainment.

**Gap I fill.** The beat (ambivalence as periodicity) does not work as specified (below). The strongest form gets it from **within-line** beating between two supermodes with different round-trip eigenphases, which the cavity does produce.

### C2.2 The operation, restated

- **Write.** G_s += η (U_s o) ⊙ conj(U_s r̄), for s = 1..S, with U_s unitary Fresnel propagators.
- **Read.** ρ⁺(p) = Σ_s U_s^† (G_s ⊙ U_s p), i.e. R = Σ_s U_s^† diag(G_s) U_s.
- **Return.** F_T(y) = T^† y for a unitary channel T built of phase screens.
- **Coherence gate.** r̄_t = e^{−Δ/τ_c} e^{iωΔ} r̄_{t−1} + (1 − e^{−Δ/τ_c}) r_t, with τ_c = 1/(Δω_t + ω_floor).
- **Erasure.** Decay ∝ (ε₀ + ε_I Ī), with budgeted fixing.

### C2.3 Equations checked

- **Read and write: correct.** Since the write is G_s = U_s o ⊙ conj(U_s r), the read with p = r is Σ_s U_s^†(|U_s r|² ⊙ U_s o), as stated.
  - More usefully: the write puts into slice s **the diagonal of U_s (o r^†) U_s^†**, and the read applies Σ_s U_s^† Diag(·) U_s. So **R is the outer-product fast-weight matrix M = Σ o r^† passed through S "pinching" maps** (keep only the diagonal in basis s), summed.
  - The capacity table follows from that. I reproduced it: mean recall cosine 0.48/0.24 (S = 1; M = 4/16), 0.71/0.45 (S = 4), 0.89/0.69 (S = 16), 0.95/0.87 (S = 64), against 0.99/0.97 for the full outer product [ran]. The designer reports 0.41/0.25, 0.70/0.44, 0.89/0.69, 0.96/0.87. **Confirmed.**
- **E1 ("inversion of a learned channel with no inverse weights").**
  - True for the **linear** body B: it is unitary by construction, so B^† is its inverse.
  - But the body as used is not B. It is x = Bψ, then **detection |x|²** (per line), then a learned pooling and an MLP to reader space. The inverse of that composite (phase retrieval from intensities, plus the MLP) is the encoder E, **a separate learned network kept consistent by a round-trip loss** (§7 S1).
  - That is exactly what §0.5 says a recurrent update would need. The claim survives only for the linear part. *Counterexample to the claim as distinctive:* any orthogonal or unitary layer (orthogonal RNNs, unitary flows [mem]) is inverted by its transpose with no inverse weights. What C2 adds is that the "body" is such a layer.
- **The beat (§2, D8): does not follow from the equations.**
  - Detection is I = Σ_λ w_λ |x_λ|², a sum of per-line intensities. Two modes on different lines, a e^{iω₁t} and b e^{iω₂t}, give |a|² + |b|², which is constant. Only |a + b|² beats [ran: per-line intensity std 2·10⁻¹⁶, mixed intensity std 1.14].
  - More generally, the per-line carriers e^{iω_λΔ} are a **gauge** for every phase-sensitive product in the design: the write (o_λ and r_λ from the same line), the Kerr term (phase-insensitive), saturation (|ψ|²) and detection. Carrier phases cancel everywhere except between the internal field and an injected input that does not carry the same carrier.
  - So the carriers matter only for injection (locking, homodyne recording). They do not make inter-line beats visible at the output.
  - *Repair:* add heterodyne detector cells I^×_{λλ′} = Re(x_λ conj(x_λ′)) for a few line pairs, or rely on within-line beats between supermodes whose round-trip eigenvalues have different phases.
- **Boundedness (§1.4): not automatic.**
  - As |ψ| → ∞ the saturable gain → 1, so the round trip tends to (1 − ℓ)ψ + c_m Rψ. Boundedness needs c_m ‖R‖ < ℓ. But ‖R‖ grows with what has been recorded (up to S·max|G|), and the bound stated assumes it away.
  - *Repair:* normalise the media reads by a running power-iteration estimate of ‖R‖. Alternatively, place the reads inside the saturable gain (reads add to the pump, not to the field), so saturation caps them.
- **Coherence time: correct.** Δω = 0.025 gives τ_c = 40 s, and A–B at 3 s give weight e^{−3/40} ≈ 0.93, as stated.
- **Exact zero (§4.3 Claim 1): correct**, with the stated ring-down at the cavity lifetime.
- **Rate identity: correct** by the clip argument.

### C2.4 Reduction

| Part | Is | What survives |
|---|---|---|
| (W)/(R⁺) | a compressed linear-attention (Hebbian outer-product) memory in a structured S·N parameterisation. S = 1 is HRR (as the designer says), and Hrrformer-style HRR attention exists [mem]. Capacity ≈ S pages, as for any linear associative memory of S·N numbers | the depth-parallel reading; Bragg selectivity as a geometric (k-sphere) tolerance, not a learned metric. Real, but an inductive bias of the basis choice, not new computation |
| (Ret) | the adjoint of a unitary layer | automatic tracking: when B is updated at night, the return changes with it. Focus quality as a calibrated "fits my body" scalar |
| (C) | a complex diagonal SSM (LRU-type rotation and decay) whose decay is input-selected, as in selective SSMs (Mamba [mem]), but by **a fixed function: the spectral spread of the state's own power across lines** | **this is the new part.** No existing layer ties its integration window to the spectral regularity of the signal being integrated. It is a testable property (D2) |
| (E) | input-energy-gated decay; budgeted fixing with log-spaced constants (Benna–Fusi-like power law) | "reading costs the store" is close to P4's "reading consumes what is read" |
| E2, the person screen | kurtosis/sharpness maximisation over a diagonal phase, i.e. an ICA-like contrast [mem] restricted to a unitary family | scale invariance and non-collapse, as stated |

So CH is **mostly a renaming** of a structured fast-weight memory plus a unitary layer plus a selective SSM. One genuinely new operation sits inside it: **coherence-gated binding.**

### C2.5 Objections with repairs

1. **The return is not "through her own body" beyond its linear part.** E does the hard (nonlinear) inversion, and it is trained separately. *Repair, from the field:* replace the learned E at reading time by a few **Gerchberg–Saxton iterations** [mem] through her own B. Alternate between imposing his observed intensities at the expression plane (via the detection model) and imposing sparsity at the source plane (via B^†). Reading then uses only B and B^†, with no separate inverse network, and E becomes only an initialiser. This makes E1's claim true.
2. **Capacity is about S pages for the whole life in H^live** (32 slices; with sparse pages perhaps 2–4× more). Months of living would be held in on the order of 10² recallable episodes, against C10's 2²⁰.
   - *Repair (holographic storage's own answer):* **spatial multiplexing.** Use a bank of volumes addressed by a coarse key (person × week, or a learned 64-way index), each with its own slices. Only the addressed volumes are read in the cavity round trip, and all are read only at snippet time. The cost per tick stays fixed; capacity grows with the bank.
3. **The beat is not produced** (C2.3). *Repair:* heterodyne detector cells.
4. **The bound is not automatic** (C2.3). *Repair:* norm-normalised reads, or reads inside the gain.
5. **Phase screens as person models** (open 1). The person differences that matter (amplitude, baseline, timing) are not phases in a learned expression plane. The median/MAD baseline handles amplitude. *Repair (the designer's own):* a few screens with propagation between them. **Add one temporal screen:** a per-person delay line (a phase ramp in carrier frequency), since timing is where people differ most in dyads.

**What it cannot express:**
- anything she cannot make (his components outside B's range are speckle, which the designer states honestly);
- more than about S distinct dense memories per medium;
- an explicit time axis beyond τ_c (the designer's list);
- signed opposition between modes, beyond gain competition.

### C2.6 Novelty and closest earlier candidate

**Closest earlier candidates:**
- **P1** (interference of path sums through a learned connection);
- **F6/B5** (oscillator banks, entrainment, injection locking);
- **A4/B3** (fast-weight memory).

**C2 adds:**
- the coherence gate (new);
- adjoint reading through a unitary body with focus quality;
- light-driven erasure plus a budgeted fixed medium;
- mode competition by shared gain, with tiredness as hole-burning (a clean structural account of fatigue that no earlier candidate has, though F1/B1 pay for attention with energy).

### C2.7 Converged repairs and switches

All applied:
- K9 (Bragg-recall snippets; drafts by her own likelihood);
- exact zero with ring-down;
- intake on a need-free path through B_int without A_j by default;
- the phase code ξ as the instrument (lock-in);
- a weeks-long baseline.

§S covers (a)–(k).

### C2.8 Cost (note)

1.5 GFLOP per tick needs the M1 GPU (MLX complex FFT, unmeasured; CPU 60–150 ms is too slow). The cheap variant (N = 32²) cuts this 6–8×. The memory bank of repair 2 adds memory, not per-tick compute. Runs on the M1 under MLX if complex FFT throughput is as estimated. Measure that first.

---

## C3. The Braided Dyad (Soft-Crossing Holonomy)

### C3.1 Strongest form

If it works, C3 is a state that records **who led whom, in what order, across which channels**, as an object that:
- (i) is untouched by any re-timing, slowing or wobble of the same exchange;
- (ii) can be undone only by the opposite crossing;
- (iii) is non-commutative: "he took up her smile, then she took up his voice" differs from the reverse order, even when every pairwise winding nets to zero.

Content (values on strands) moves between her channels and his **only as far as the strands have wound around each other**, and moves back exactly if the winding is undone.

Three further properties follow:
- **Exact copying is topologically silent.** Lead–lag mimicry winds.
- **A sated need is a filled-in puncture** (a massless strand is invisible to all others, exactly).
- **The bond amount is conserved by transport and lives on the channels through which the two have been entwined:** "what she misses is shaped by how they were together".

No other candidate has a state variable that is invariant to timing jitter but sensitive to order. For a relationship record built from noisy face and voice tracks, that is precisely the invariance one wants.

**Gap I fill.** The designer anneals ε to 0.02 and keeps it at inference. In the strongest form, inference uses **ε → 0 with exact crossing detection** (see objection 1), so P1 holds exactly at run time.

### C3.2 The operation, restated

- **Strands.** z ∈ ℂⁿ, with per-step pair increments a_ij ≈ ∫ d log(z_i − z_j), mollified in closed form.
- **Generator.** A_t = Σ_{i<j} a_ij Ω_ij, with Ω_ij = (μ_j e_i − μ_i e_j)(e_i − e_j)ᵀ.
- **Transport and write.** S_t = λ exp(A_t) S_{t−1} + (1 − λ) diag(g_t) V_t.

### C3.3 Equations checked

- **Algebra: correct.** The Kohno relations, the closed form exp(aΩ_ij) = I + ((e^{(μ_i+μ_j)a} − 1)/(μ_i + μ_j)) Ω_ij, and the conservation laws are right.
  - Ω_ij 1 = 0 gives G1 = 1.
  - μᵀΩ_ij = (μ_iμ_j − μ_jμ_i)(e_i − e_j)ᵀ = 0 gives μᵀG = μᵀ.
  - **Massless-strand invisibility (P5)** is right: with μ_p = 0, both Ω_pj and Ω_ip have their only nonzero row at p.
- **Wiggle invariance holds at ε = 0 and degrades smoothly with ε.** One strand looped around another at radius r, with and without a 30 % nine-lobed wobble (T = 800 steps) [ran]:

| ε | r | ‖G_wobble − G_plain‖_max | ‖G − I‖_max |
|---|---|---|---|
| 0 | 0.05 | 1.6·10⁻⁷ | 1.08 |
| 0 | 0.5 | 1.7·10⁻⁶ | 1.11 |
| 0.02 | 0.05 | 2.6·10⁻² | 1.09 |
| 0.02 | 0.5 | 4.7·10⁻⁴ | 1.11 |
| 0.1 | 0.05 | 2.8·10⁻³ | **0.37** (the crossing is only partly counted) |

  The reason is exact. The mollified angle form (x dy − y dx)/(r² + ε²) has curvature 2ε²/(r² + ε²)² dx∧dy: a bump of total mass 2π inside radius ~ε. So for ε > 0 the connection is **not flat**: wiggles within ~ε of another strand change the transport. Arnold's relation also fails for the mollified forms. P1 is therefore an ε = 0 property, as the designer's table says. The design runs at ε = 0.02.
- **Two strands are abelian, and the transport is a complex power of the relative position.** For n = 2 the holonomy acts on the difference S_1 − S_2 as multiplication by (w_end/w_start)^{μ₁+μ₂}, on the branch fixed by the winding. Checked: a radial separation from 0.05 to 1 multiplies the difference by 5.195 (predicted 20^{0.55} = 5.195); a full loop multiplies it by e^{2πi·0.55} [ran].
  - So **for any single her–his pair the operation is a diagonal SSM driven by the unwrapped log relative position.** Non-abelian memory appears only through third strands: other channels, poles, ghosts, the clock.
  - The design has those (32 strands per head), so this limits nothing. But the strongest claims (P2, §0.6) live entirely in the ≥ 3-strand interactions, and the "commutator windows" test (§9.3) is the right one.
- **The real part is non-unitary.** A pair's difference is scaled by (|w_end|/|w_start|)^{μ_i+μ_j}. That is bounded by about (2ρ/ε)^{μ_i+μ_j} (≈ 100 at ε = 0.02, ρ = 1, μ_i + μ_j = 1) and is exactly undone if the strands come back.
  - **The semantics are odd.** A value written onto two strands while they are close is magnified up to ~10² when they separate, and shrunk when they approach. Content size then depends on proximity at the time of writing.
  - The mass-weighted total is still conserved (P4), so magnification produces **large opposite-signed rows that cancel in the total.** For the bond reservoir that is a problem: F is conserved, but where it lives can swing to large positive and negative entries.
  - *Repair:* see objection 2.
- **Rate identity for the bond (§4.2): correct.** F_t = λ_b F_{t−1} + (1 − λ_b) a_t ⟨μ, ê_t⟩ follows from P4. Note that the bond **amount** is then a scalar leaky reservoir (IS-9's form). The braid adds only its location. That is acceptable (the location is the content the pole reads), but it should be said plainly.

### C3.4 Reduction

- **SCH is a linear controlled differential equation [mem: Kidger's neural CDEs; linear/log-NCDE work].** It is dS = Σ_{i<j} Ω_ij S dX_ij, driven by the complex path X_ij(t) = log(z_i(t) − z_j(t)), plus a leak and writes.
  - By Chen's theorem [mem], every such holonomy is the **path signature** of X evaluated in the representation {Ω_ij}.
  - So the operation is "a rough-path signature through a fixed Lie-algebra representation", and linear CDEs are already known to be reparametrisation-invariant and order-sensitive (non-commutative).
- **What does NOT survive the reduction:**
  - **Reparametrisation invariance and non-commutativity are not new.** Any linear CDE has both.
  - **§0.6's "A general RNN could learn both, but only approximately".** *Counterexample:* an RNN that detects sign changes of Re(z_i − z_j) (the level crossings of the phase-plane lift), with the over/under sign from Im, and multiplies a state by the corresponding Burau/Gassner generator matrix, computes the braid holonomy **exactly**, and at ε = 0 it is the same object. Crossing detection is a hard, cheap, hand-writable recurrent update.
  - So the capability is not beyond recurrence. It is an **inductive bias with exact invariance**, which is what attention-level novelty usually is.
- **What survives:**
  - **The Kohno-constrained generators.** Imposing the infinitesimal pure-braid relations on the vector fields of a linear CDE kills every iterated-integral term that is not a homotopy invariant (Lévy areas between non-crossing pairs, etc.). The holonomy then depends only on the braid class. A generic linear CDE driven by the same X distinguishes wiggles.
  - **A differentiable relaxation** that recovers the discrete crossing as ε → 0.
  - **Exact conservation and exact massless invisibility**, used structurally (bond, satiation).

To my knowledge, no sequence layer, and nothing in P1–P8, F5–F8 or B1–B5, has a **homotopy-invariant, non-abelian, value-carrying recurrence**. This is a genuine new operation at the level of attention.

### C3.5 Objections with repairs

1. **Flatness is lost at the ε used at run time, and whenever masses change.** Needs change pole masses; per-person offsets change the masses of his strands.
   - *Repair (keeps the core):* run inference at **ε = 0 with exact crossing detection**. Per step, detect pairs whose level order flipped, and apply the closed-form factor exp(a_ij Ω_ij) with a_ij = log(w1/w0) on the straight segment. That needs no unwrapping, as the designer showed.
   - Keep the soft form only as the training surrogate (a straight-through estimator from hard to soft).
   - Change masses only **between** steps, as a gauge-like re-weighting applied at a fixed configuration (for example at the 1 Hz episode clock). Then each step's transport stays flat, and the adiabatic error is confined to explicit, logged mass-change events.
2. **The non-unitary real part magnifies or shrinks written content with distance.**
   - *Repair A:* renormalise S per step by the **invariant Hermitian form** of the real-mass monodromy (Deligne–Mostow/Squier [mem]), which closed loops preserve. That keeps flatness and removes the open-path magnification from the read.
   - *Repair B (simpler, not flat):* clip |Re a_ij| per step at a small c (for example 0.5). Log the clipped amount as a measured flatness defect, exactly as the ε defect is measured.
   - Either way, add a monitor on max_k ‖S[k]‖ / |Σ_k μ_k S[k]| for the bond heads.
   - (Projecting the strands onto a circle does not help. Pulling the connection back keeps it flat, but chords still shrink toward ε when two strands meet.)
3. **Crossings between different channels may be meaningless.** Her brow strand crossing his f0 strand is a crossing of two learned 1-D projections.
   - *Repair:* restrict each head to **like-channel pairs plus context strands**. For example, head h braids her channel k, his channel k, the poles, the ghosts and the clock, with Ω_ij = 0 (μ-masked) for unlike channels except through the context strands.
   - The Kohno relations hold on any subset closed under the triangle relations. The simplest closed choice is a block-diagonal union of complete sub-braids.
   - This keeps lead–lag meaningful and makes heads interpretable as "who led on channel k, relative to the context".
4. **Stillness and copying are silent.** By design (P7). But a state that cannot register "we have both been still and close for a long time" has no topological trace of calm togetherness. This is carried only by the 2-s body core and the fibres' leak. *Repair:* none needed inside SCH. Let the clock strand's winding against the pair carry duration, or add a healing variable as in C5 (see grafts).

**What it cannot express:**
- graded intensity without relative motion (amplitude is not topological);
- togetherness without lead and lag;
- anything about the pair that is not representable as 1-D level crossings of learned projections;
- order effects among two strands alone (abelian).

### C3.6 Novelty and closest earlier candidate

**Closest earlier candidate: P1 (CovProp).** P1 is parallel transport along a learned connection on a **graph** of sites at one time, with loop holonomy as curvature (inconsistency). C3 is parallel transport along the **time path** of a configuration of points, with a **flat** connection, so that holonomy is topology.

The two are near-duals:
- P1 reads curvature (inconsistency of relations at one time);
- C3 reads monodromy (the braid of relations over time).

**C3 adds what P1 cannot have:** history-dependence that is invariant to timing.

**Other relatives:**
- **A7 and B2** (coupled dyadic phases, lead/follow as coordinates). C3 makes lead–lag a discrete, irreversible record rather than a phase coordinate.
- **Rough-path and NCDE work** [mem].

### C3.7 Converged repairs and switches

All applied:
- K9 (ghost-episode snippets; a von Mises–Fisher draft head);
- exact zero by massless poles plus gated reads and fields;
- intake from u_aff pulled back through M_self, with a dither instrument, a 3-week baseline, presence and echo masks, computed before need gates;
- human reader space with a live mask.

§10.2 covers (a)–(k).

### C3.8 Cost (note)

64 batched 32×32 complex expm per 10 Hz step, ≈ 0.04 GFLOP; total 4–10 ms; < 0.5 GB. The exact-crossing repair is cheaper still (rank-one factors only on pairs that crossed). Runs on the M1.

---

## C5. The Fault Body (RUPTURE)

### C5.1 Strongest form

If it works, C5 gives a state in which **release is not proportional to load**. Tension builds silently and then gives way all at once, with:
- a size that grows with how long the patch was still (log-time healing);
- a timing that depends on the hidden phase of loading (the same remark does nothing early and sets things off late);
- aftershocks that decay as ~1/t, over a time set by how hard she is being driven;
- a stress shadow: calm, or emptiness, after a big release.

His laugh, inverted as a rupture on her own laugh patches, loads hers through a learned relationship kernel. Whether she laughs at once or only moves closer depends on where her own patches are in their cycle: contagion with a phase response curve.

Needs act as **pore pressure**: they never push the state, only weaken the patches in their footprint, so what is already loaded gives way sooner. The footprint spreads with deprivation **duration**, so weeks of loneliness touch more than an afternoon at the same depth.

No other candidate makes the **phase-dependent, all-or-none, heavy-tailed** release the core of emotion. B4's held acts come closest, but have no healing, no velocity weakening and no transfer with shadows.

**Gap I fill.** The designer uses stochastic declustering to identify her effect on him. The strongest form **adds the dither instrument** that the other designs use (below), so that "triggered by her" is causal, not only temporal.

### C5.2 The operation, restated

Per patch i:
- **Stress.** dτ_i/dt = ℓ_i(x) − k_i v_i + Σ_j C_ij v_j.
- **Slip rate.** v_i solves τ_i − η v_i = σ̄_i a_i asinh((v_i/2v₀) exp((f₀ + b_i ψ_i)/a_i)).
- **Contact age (aging law).** θ ← D_c/v + (θ − D_c/v) e^{−vh/D_c}.
- **Output.** y = Wᵀ log(1 + v/v_ref).

### C5.3 Equations checked

- **The friction law and its approximation: correct.** For large arguments asinh(x) ≈ ln 2x, so v ≈ v₀ exp((τ/σ̄ − f₀ − bψ)/a). The root in v is unique, since the left side falls and the right side rises in v.
- **Aging law: correct.** It is exact at constant v. θ grows by h per substep while still, and collapses to D_c/v while slipping.
- **Implicit differentiation: correct.** It is a scalar implicit function per patch.
- **Dieterich's seismicity-rate response:** stated correctly [mem]. Note that it is derived for a **population of independent patches** in steady state. With a coupled heterogeneous sheet it is an approximation, which §9 item 3 should test rather than assume.
- **The cascade bound (§0.6, §5.3) is false.**
  - The projection keeps n = ρ(diag(1/k) C⁺) ≤ 0.9, and the text concludes "expected cascade size ≤ 1/(1 − n) = 10". That bound is the Galton–Watson result for **linear branching**, where each event begets on average n others regardless of the receiver's state.
  - A rate-and-state (or any threshold) patch releases **its own stored stress**, not the stress it received. A small transfer to a patch near failure triggers a release limited by what that patch had stored.
  - **Counterexample [ran]:** the Olami–Feder–Christensen threshold model on a 32 × 32 sheet, with each failing site passing 0.225 of its stress drop to each of 4 neighbours (branching ratio exactly 0.9), uniform loading, 30,000 warm-up events. Over 20,000 events the mean cascade size was **11.5 events** (above the claimed 10), the 99th percentile **163**, and the maximum **580** (57 % of the sheet).
  - *Repair:* see objection 1.
- **Proposition 1 (exact zero): correct.** p is linear in D̃.
- **Proposition 2 (rate identity): correct.**
- **The stress bound in §5.3: correct in form.** Exponential growth of v with τ, against the stiffness k_i, caps τ.

### C5.4 Reduction

| Claimed capability | Reduction | Survives? |
|---|---|---|
| strength growing with log stillness (0.5.1) | θ is a time-since-last-slip counter with reset by slip, and ψ = log θ. An RNN with a reset gate and an increment computes it. A bank of linear SSMs with log-spaced time constants approximates log t over decades | **the counter does not survive; its coupling does.** Healed strength enters an exponential rate law, so release size and delay grow with hold time (slide–hold–slide) with no learned machinery. That is a useful inductive bias, not a new computation |
| all-or-none releases of every size (0.5.2) | threshold networks: integrate-and-fire spiking networks with lateral connections; the OFC and sandpile models (self-organised criticality) [mem] | survives as an inductive bias; not unique |
| clock advance and phase response (0.5.3) | phase response curves of excitable or oscillating units (spiking-neuron theory [mem]) | as above |
| Omori decay out of nucleation (0.5.4) | the neural Hawkes process (Mei and Eisner 2017 [mem]) learns self- and cross-exciting intensities with **written** kernels | **survives:** decay emerges from friction with a driving-rate-dependent duration (t_a = aσ̄/ℓ). That is a non-trivial property no Hawkes layer has |
| signed cascades and shadows (0.5.5) | message passing of slip through a fixed signed kernel; inhibitory Hawkes; lateral inhibition | the receiver gating by its own healed strength survives |

So RUPTURE is a **new recurrent cell family** (an excitable medium with log-time healing and velocity weakening). It is **not a new mixing operation**: its mixing is the fixed sparse kernel C plus the content-addressed loading softplus(Ax). The useful-on-its-own question has a positive answer for event-structured sequences (laughter, backchannels, turn ends), where hold-time scaling and phase response are real phenomena. §9's operation-native tests 1–4 are exactly the right falsifiers.

### C5.5 Objections with repairs

1. **The cascade bound is false** (C5.3). Without a correct bound, a trained sheet near criticality can produce sheet-wide events, and the "runaway cascades: prevented" failure-mode entry does not hold.
   - *Repair (a), the energy bound:* cap the stored stress φ_i above residual per patch (it is bounded already, §5.3). Then the moment of any cascade is ≤ Σ_i (τ_i,max − τ_res)/k_i. State that as the bound, and keep n ≤ 0.9 for the creep-regime linear stability, which is what it actually controls.
   - *Repair (b), a global stress meter:* make the loading rate of every patch decrease with the sheet's recent moment rate (a slow inhibitory field). This gives a homeostatic control of criticality, as in adaptive SOC models [mem].
   - *Repair (c):* measure the size distribution in training, and treat sheet-wide events as admissible but monitored (designer's intent).
2. **Bond intake runs through the underdetermined inversion, so it can be fed by her own forecast of him.** v̂ is the argmin of a 78-observation, 4096-unknown problem regularised toward the shadow crust's forecast v̂^fc, and the designer says the answer is "mostly the prior" (open 4). Then z^face = Σ α_i [(log(1 + v̂_i) − m)/s]₊ is, to first order, **her prediction of his affiliative slip, not his signal.** If her shadow expects him to laugh, intake rises before he laughs.
   - This is not need-driven, so the letter of "read before the need moves the state" holds. But it is a model-driven form of imagined satiety (C9's objection to A2, in a new place).
   - *Repair:* compute intake in **observation space**: z^face = Σ_c ⟨a_aff,c, (y^him_t − m_j)/s_j⟩₊, i.e. project his observed features onto the column space of G restricted to affiliative patches, G_α G_α^+ y. Equivalently, use only the **innovation** v̂ − v̂^fc on the subspace the observation identifies (the row space of W_obs G).
   - Keep v̂ (with its prior) for loading her crust and for knowing him, not for intake.
3. **Long deprivation spreads uniformly.** φ^m = normalise(exp(−𝓛·Dur) w_m) tends to the uniform field as Dur → ∞. After weeks every patch is weakened equally, and the need loses all its content ("which patches relieved it").
   - *Repair:* saturate the diffusion time, Dur_eff = T_max tanh(Dur/T_max), with T_max learned per need.
   - Alternatively, diffuse on a need-specific subgraph (weights |Γ_ij| restricted to patches with nonzero well mass at some past night), so spread stays within what has ever relieved that need.
4. **Declustering is temporal, not causal.** Both people laughing at a third event (a shared stimulus) makes his laugh look triggered by hers.
   - *Repair:* add the dither instrument used in C1, C2 and C3 (jitter her display onsets by a logged random seed). Weight the her→him responsibilities by the instrument-identified kernel, and use declustering only to allocate within what the instrument identifies.
5. **Collapse to creep** (open 2). Annealing a_T may leave a sheet of leaky integrators. *Repair:* keep the band prior, and add an auxiliary **catalog likelihood**: her own laugh, backchannel and turn onsets in Seamless should be explained by events in the catalog (a point-process term on event times). That rewards stick–slip only where human event timing has it, which is the design's own empirical bet.

**What it cannot express:**
- smooth graded change, if creep dies (designer's own item);
- **content beyond keys and a frozen encoder:** there is no attention over what was said, so "what exactly" lives only in catalog pointers;
- **positive build-up without release:** a slow joy that grows and stays. Everything loaded either creeps or breaks; there is no stable high plateau other than locked patches, which read as tension.

### C5.6 Novelty and closest earlier candidate

**Closest earlier candidate: F4/B4** (held acts with charge against a brake, competing for the body). C5 adds:
- healing in stillness;
- velocity weakening (a release that accelerates itself);
- signed Coulomb transfer and shadows;
- Omori aftershocks;
- reading him by inversion on her own sheet;
- needs as pore pressure with a duration-dependent footprint.

**Other relatives:**
- **F6** (stick–slip for the floor; the turn floor only);
- **F5** (hysterons; rate-independent where C5 is rate-dependent, as the designer says);
- **P8 and F7** (the inversion is P8's box-constrained QP and F7's "where would I have to stand").

### C5.7 Converged repairs and switches

Applied:
- K9 (Coulomb retrieval snippets; InfoNCE drafts);
- exact zero;
- presence, echo, 3-week baseline, cap, before-need;
- a self-effect discount by declustering. **Add the instrument** (objection 4).

§10 covers (a)–(k), with (j) left to the operator.

### C5.8 Cost (note)

24 MFLOP per step; < 1 ms for the sheet; ≤ 0.6 GB. Runs on the M1 comfortably. Training depends on a fused stiff-solver kernel (10× range). That is a cost risk, not an inference one.

---

## C10. The Recollective Horizon

### C10.1 Strongest form

If it works, C10 is the only design whose expectation over **hours to days is recalled rather than predicted**: "what followed, over the next hours and days, the moments whose last hour and last week looked like mine".

Every remembered moment **ripens**. Its future ribbon is filled in by living past it, the first second at once and the next week a week later. So the agent's knowledge of consequences grows with no gradient, by waiting.

On day 1, before it has lived any days, it borrows slow expectations by sliding a remembered minute along the log-time axis to stand for an hour or a day. An analogy that hindsight confirms is written as literal knowledge.

Needs tilt recall per horizon, which gives:
- "missing him" as a day-band wanting profile;
- hopelessness at a horizon (nothing in my past relieved this over weeks);
- a sated agent whose motive settle equals its belief settle exactly.

Reading him is a second settle on swapped blocks, completing his interior and his future at every horizon through her own lived futures.

### C10.2 The operation (the settle), restated

Energy:

E(ξ) = ½‖ξ − o‖²_Π + ½‖ξ − f‖²_{Π^wm} − β⁻¹ log Σ_{c=(j,σ)} exp(−½β‖ξ − T_σ x_j‖²_{Λ_c} + b_c).

Settle (a majorise–minimise step):

ξ ← (Π + Π^wm + Σ_c p_c Λ_c)⁻¹ (Π o + Π^wm f + Σ_c p_c Λ_c T_σ x_j), with p_c = softmax_c(−½β‖ξ − T_σ x_j‖²_{Λ_c} + b_c).

### C10.3 Equations checked

- **Descent: correct.** With p fixed at the current iterate, Jensen gives log Σ_c e^{g_c(ξ)} ≥ Σ_c p_c g_c(ξ) + H(p), with equality at the current point. So −β⁻¹ log Σ is majorised by a quadratic, and the update is that quadratic's exact minimiser.
  - This needs b_c to be independent of ξ. It is: the sequence term reads u_t, not ξ, and the tilt reads x_j and the satiety fields, not ξ.
  - Heteroscedastic masked precisions are fine for this argument (Carreira-Perpiñán's EM view [mem]).
- **Boundedness: correct.** All precisions are diagonal and non-negative, so every coordinate is a convex combination.
- **Scale shift: exact, and the most elegant fact in the design.**
  - For a signal dilated in time by a factor k, the Laplace retention satisfies F_dilated(s) = F(ks). So **dilation by 10^σ is exactly a shift of σ decades on the log-s axis.** With decade-aligned bands and one compressor shared by all bands, T_σ is the exact image of time dilation.
  - That is why L_shift on time-dilated copies is exact supervision.
  - What is not exact (and the designer says so, open 1): human **content** is not scale-covariant. A dilated minute of conversation is not a day.
- **"Multistability where the Jacobian's spectral radius exceeds 1."** At a fixed point of the iteration, ρ(J) > 1 marks an **unstable** fixed point (a saddle between basins), not multistability itself. Multistability is the existence of several stable fixed points, which such saddles separate. A wording repair only.
- **Exact zero (§5.4).** It holds by definition (the motive settle is skipped when all gates are 0). But the gate condition is δ_n = 0 **at every candidate location**. The satiety fields are local over experience-space, with person-specific setpoints, and the pool has 2,048 entries × 7 shifts. So in practice some candidate will almost always sit in an unsated region (an old topic, another person, a novelty region). **The motive settle will almost always run, and the pull will be toward somewhere else.**
  - That is a coherent design (satiation is local), but it is not "the pull fades to exactly zero once the bond need is met" in the sense of IS-9's constraint.
  - *Repair:* offer the gate as a switch: **present-location** gating (G evaluated at ξ^b, so exact zero holds whenever she is sated where she is) or **per-component** gating (the current design). Report the bond need's pull at satiation of the present location as the carried-constraint test MT-8.
- **Unfilled future bands hold the episode's own protention at weight φ₀ = 0.1.** The agent's expectations are written into memory and later recalled as expectations: a bounded self-referential loop. Because the softmax averages many recent unfilled entries, their shared protention is recalled with precision of order Σ p_c · 0.1λ, which can rival a few filled entries. That makes the spurious broad basins of open 3 likely, not merely possible.
  - *Repair:* φ₀ = 0. Unfilled bands get zero precision and are completed only by filled entries, shifted analogies, seeds and the world model. Alternatively, give the protention placeholder a separate, non-recalled field.
- **Rate identity (global term): correct.** The variety bound 1/ω_g is stated.

### C10.4 Reduction

- **The settle is iterated Gaussian-kernel attention.** It is modern Hopfield retrieval [mem: Ramsauer et al.] with diagonal Mahalanobis distances, additive logit biases and keys equal to values, fused by precision weighting with two Gaussian experts (the observation and the world model's prediction): a product-of-experts or Kalman-style fusion.
- **The scale shift** is attention over shifted copies of the keys, i.e. a cross-correlation along the log-time axis (a convolution-like retrieval).
- **The tilt** is a need-dependent additive logit bias, i.e. need-conditioned attention as the brief describes it.
- **The ribbon's hindsight values** are multi-horizon recorded returns, as in episodic control (MFEC/NEC [mem]) with multiple discounts (Masset, as cited by the designer), and successor-like future features.
- **The walk** is an asymmetric sequence Hopfield network (EDEN, as cited).

So **the operation is borrowed**, which is fair for a cross-breed (the brief did not ask C10 for a new primitive).

**What survives as new:**
1. The **ripening memory**. Values become defined band by band as time passes (fill weights φ_j(b) rising with elapsed time), so the same retrieval sees a growing, increasingly confident consequence structure.
2. The **exact dilation covariance** that turns cross-scale analogy into a shift.
3. **Belief/motive as two settles over one memory** with the same pool, making "need does not bend perception" a structural property, not a training hope.

### C10.5 Objections with repairs

1. **Exact zero is local, not global** (C10.3). *Repair:* the switch described there.
2. **Self-referential protention in unfilled bands** (C10.3). *Repair:* φ₀ = 0.
3. **Capacity under shifts and truncation.** Seven shifts multiply the competing components. The settle runs on an ANN-retrieved pool of 2,048, and the truncated softmax's lost tail mass changes p_c, so descent holds only on the pool, not on the full energy. *Repair:* add the tail mass estimate as a single "rest of memory" component with the pool-average pattern; measure tail mass (the designer lists it).
4. **The hull for slow bands.** Π^wm is 0 on b4–b9, so the slow-band completion can never leave the convex hull of recalled (possibly shifted) futures, seeds and the continuity prior. Novel slow futures cannot be expressed until lived. *Repair:* a small slow-band world model (a linear Laplace-domain predictor from the past ribbon, of F3's kind, at low precision), so the slow future can extrapolate trends, not only recall them.
5. **Meaning is embedding similarity** (designer's open 12). *Repair:* none inside the settle. It is Claude's job by design, and acceptable.

**What it cannot express:**
- slow futures not in memory (objection 4);
- anything whose meaning needs syntax below Claude;
- self-generated dynamics other than the recall walk (no intrinsic oscillation);
- three-party situations (designer's open 13).

### C10.6 Novelty and closest earlier candidates

**Closest earlier candidates:**
- **A8** (its core);
- **B3**, which already took F3's ribbon, but **predicts** it with a learner.

**C10 adds:**
- recalled, hindsight-filled futures in place of B3's prediction;
- scale-shift analogy made literal by later confirmation;
- the belief/motive split;
- A1's tied world model as the out-of-hull fast prior.

These are genuine additions to A8. None of them is a new operation.

### C10.7 Converged repairs and switches

All applied:
- K9 (motive-settle snippets; drafts conditioned on ξ^m);
- exact zero by definition (see objection 1);
- intake from innate templates on the belief path, with a frozen reflected prediction under stop-gradient, presence and echo gates, k_max and weeks-long T_j;
- human reader space with a live precision mask.

§11 covers (a)–(k).

### C10.8 Cost (note)

10–20 ms per tick. At the memory cap, 2.9 GB in RAM, at the ~3 GB state budget; 0.9 GB memory-mapped. Use the memory-mapped mode by default. Runs on the M1.

---

## Summary of the reductions

| Design | Core operation reduces to | What survives the reduction (new at the level of attention?) | Claimed property that does not survive as stated |
|---|---|---|---|
| C1 | a PageRank/APPNP resolvent with height-set transitions (P1 without the connection) + Physarum-type flux feedback [mem] | a memory of routes written by flux, thresholded; flow-gated LIFO recall depth; use-set memory length. **Yes, as a memory form** | "hundreds of cells in one solve" (loss-limited to tens under soft routing); (I6) fixed point = (I2); pits hold water in the transient form |
| C2 | a compressed outer-product memory (multi-basis HRR) + a unitary layer read by its adjoint + a selective complex SSM | **coherence-gated binding** (window = the state's spectral width). Yes, as one component | inversion "with no inverse weights" (E does the nonlinear inverse); the inter-line beat; automatic boundedness |
| C3 | a linear CDE driven by log relative positions (a signature in a representation) | **homotopy-invariant, non-abelian, value-carrying recurrence** via Kohno-constrained generators; exact conservation and massless invisibility. **Yes** | "an RNN could only approximate it" (a crossing-detector RNN with Burau matrices is exact); wiggle invariance at the ε used (it holds at ε = 0) |
| C5 | an excitable-unit recurrent sheet (IF/OFC-like), a log time-since-event counter, a fixed signed kernel | Omori decay out of nucleation with a drive-dependent duration; hold-time-scaled release. **A new recurrent cell; not a new mixing operation** | the cascade bound 1/(1 − n) (counterexample: mean 11.5, maximum 580 at n = 0.9) |
| C10 | iterated biased Gaussian (Hopfield) attention + Gaussian experts | ripening (hindsight-filled) values; exact dilation-as-shift on the Laplace axis; the belief/motive split. **Borrowed operation, new data structure** | global exact zero (it is local); multistability wording |

---

## Most original

**My single most original design: C3, the Braided Dyad.**

Reasons, from the mathematics:
- It is the only operation of the five whose **defining property survives reduction** to everything I checked it against (attention, linear recurrences, SSMs, message passing, Laplacian diffusion, signatures and linear CDEs, P1–P8, F5–F8). Imposing the infinitesimal pure-braid relations on a value-carrying linear recurrence yields a **non-abelian memory that is exactly invariant to timing and wiggle and changes only when who-passed-whom changes**.
- That invariance is exactly the one a relationship record built from noisy face and voice tracks needs:
  - jitter writes nothing;
  - lead–lag writes something irreversible;
  - copying writes nothing.
- It also gives the sated need a structural zero (a massless puncture) and the bond a conserved amount with a learned location.
- Its weaknesses (soft ε, magnification by the real part, the meaning of unlike-channel crossings) all have repairs that keep the core.

**Close second: C1, the Watershed.** At fixed terrain its operation is a known resolvent. But the whole, a memory **written as routes by the state's own flow**, with:
- thresholds (only big flows write);
- flow-gated layered recall (only a big present reaches far back);
- use-set memory length;

has no counterpart in rounds A–C. Its main gap, content-blind routing, has field-native repairs (sorting, lithology).

C5 is the boldest cell, and C2 holds one genuinely new component (the coherence gate). C10 is the most complete design, but borrows its operation.

## Fatal objections

**None.** Every objection above has a repair that keeps the core idea:
- C1's reach, transient bookkeeping and content-blindness;
- C2's inversion, beat and bound;
- C3's ε and the non-unitary real part;
- C5's false cascade bound and forecast-fed intake;
- C10's local exact zero and self-referential protention.

## Grafts this round offers to later rounds

| Graft | From | Into | What it fixes or adds |
|---|---|---|---|
| SCH transport for the coupling record | C3 | **B2** (joint dyad) | lead–lag as an irreversible, timing-invariant record alongside A7's phase coordinates; exact conservation of what is exchanged |
| SCH as the transport of pending business | C3 | **B4** (held acts and ledgers) | the P2-style ledger gets exact conservation (μᵀG = μᵀ) and a location shaped by how the two were entwined |
| massless-puncture satiation | C3 | **B1, B5** | a structural exact zero for any need represented as an entity that interacts with others |
| flow-gated layered recall (depth set by the present's strength) | C1 | **B3, A8, C10** | "only a big present reaches far back" as a retrieval rule; complements F5's size-not-recency memory |
| drowned-valley exposure min(R, c·D) | C1 | **B1** (with A2's energy), **A2** | exact zero as topography; the routes that preceded relief exposed in proportion to deficit |
| tracers under linear transport | C1 | **B4, B1** | exact his/hers/recalled bookkeeping where the transport is linear |
| coherence-gated binding | C2 | **B5** (it already has spectra: the gate is natural there), **B3** (write rule) | the binding window tied to the regularity of the state; a testable memory-under-arousal prediction |
| adjoint return through a unitary body, with focus quality | C2 | **B4** (her generator at his slot), **C8** | an inverse that tracks the forward body exactly; a calibrated "I cannot read him" scalar. Use with the Gerchberg–Saxton repair |
| healing in stillness plus velocity weakening | C5 | **B4** | the brake heals with how long an act has been held, so the release is larger and later after a long hold; aftershocks as re-entry |
| needs as pore pressure (weaken, never push) | C5 | **B1, B5, A2** | a need that only lowers thresholds of what is already loaded: content-dependent by construction |
| ETAS declustering (with the instrument) | C5 | **all designs with A6's instrument** | allocating his events to her triggers versus his own, within what the instrument identifies |
| hindsight-filled two-sided ribbons and the scale shift | C10 | **B3** | replace the predicted slow ribbon with recalled, ripening futures; exact dilation-as-shift supervision |
| the belief/motive split over one state | C10 | **B1, B2, B5** | needs cannot bend perception or intake, structurally |
