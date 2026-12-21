# Critic CCEC1, round EC: mathematics and depth

Critic CCEC1, 2026-12-21. This review covers EC1–EC6 against 00-brief.md (EC), the operator decision of 2026-12-21 (at most three equations; learned, not derived; trained end to end on Seamless Interaction), Report 127 and the EB designs and critiques.

**My angle:**
- I re-derive each equation.
- I check the claimed nestings and identities.
- I compare expressivity with attention, SSMs, linear attention and fast weights, gated cells, memory networks, point processes and dialogue models.
- I check the cited 2026 papers in the original.

**Private checks** are in /tmp/claude-0/CCEC1/chk.py. They are not evidence; each only confirms algebra that the text also derives. They cover:
- the eigenvalue bound of my EC1 repair;
- that the diagonal of a precision underestimates the marginal variance (EC6);
- the window share of a slow EC5 head;
- EC3's weight bound.

**Counting convention (CCEB1's):**
- One linear map followed by one named primitive is a projection.
- A stated MLP, convolution, quadrature or ring buffer is a primitive.
- A recurrence, or a selection that changes state, is an equation.
- A line that assigns two state variables counts twice.

## Summary

| | Count (first check) | Against its EB parent (EC4–EC6: the shortest EB design covering the same ground) | Serious | Minor | Out? |
|---|---|---|---|---|---|
| **EC1** map family, one code base | **3, strict** (M, S, read) | **Same length as EB3.** State lines 9 % shorter (the leak moved into the exact step); the read is longer because it writes out the harness head that EB3 hid in "Dec"; all three together about 5 % longer. The where-list has the same number of items | 1 | 4 | no |
| **EC2** store and map, joined | **3, strict** (o, M, S; M̄ a named sub-expression) | **Same count as EB4 and EB3.** About 7 % shorter than EB4 by symbols with standing named, 6 % longer with it inlined. The where-list is two items longer than EB4's (ω's late/replay split, ζ̃) | 2 | 3 | no |
| **EC3** two-seat SSM that anticipates | **3** (e, z, W; inline gates as projections) | **Longer, about 26 %** (391 against 309 symbols, designer's count). All of the growth is in repairs the EB critics asked for: gain, delayed keys, true floor, J-B term | 1 | 3 | no |
| **EC4** two-seat neural Hawkes over learned units | **3** (flow, two jumps). Λ̂ is a fixed 3-point quadrature, accepted as a stated primitive | **Slightly shorter than EB5**, the nearest fixed-size two-seat vector recurrence (≈ 223 against 234 characters). The where-list is about as long | 1 | 3 | no |
| **EC5** two towers, window and compressive memory | **3 per layer** (o, M, F). The layers are stacked as attention is stacked; the MLP block is a stated primitive | **About as long as EB2** in its masked-attention form (EB2 is the nearest EB design to line (1)). Shorter than EB3 and EB4 counting the where-list | 1 | 4 | no |
| **EC6** certainty-weighted map | **3, at the edge** (M, Λ, read). Line (1) carries two comma clauses (Λ̄, M̄); Λ̄ is reused in (2) | **About EB3's length by count.** Line (1) is longer (the 2 × 2 posterior step), lines (2) and (3) shorter. The where-list is shorter (no τ, ζ, β or seat softmax) | 1 | 3 | no |

- **No design is out.** Every serious objection below has a repair that adds no line, and none makes a design longer than three equations.
- **Most promising: EC1**, the map family as one code base. It is strictly three lines, every EB repair is applied, the exact two-rate step is derived correctly, and it nests EB1, two Gated DeltaNet arms and a two-rate model by flags.
- **Boldest: EC6.** Per-association certainty as state is a third answer to "what lasts". It is not in Kalman Delta Networks or Kalman Linear Attention in this form (both checked in the original): here the certainty is per association, forgetting relaxes toward a prior, and the read's spread comes from the state.
- **Cited 2026 papers: both exist and say, in substance, what EC6 claims.** Two details are mis-described (§EC6 m3).
- **New identities found in this review** (each checked privately):
  - EC6's line (2) is the reverse-KL (mean-field) projection of the exact posterior; its forgetting is Kulhavý's stabilised forgetting.
  - Normalising the write gain by ‖k‖∞ keeps the no-reflection bound on the simplex, which repairs a defect that sparsemax alone leaves (EC1 S1, EC2 S1).
- **Training on the home desktop:**
  - **EC1** (with the EB1 arm and the Gated DeltaNet arms);
  - **EC6, built inside EC1's code base** (same rows, keys and ring; S replaced by Λ, so the comparison is at equal state);
  - **EC2** (with A1′ as the test of EB2's claim).
  - EC5 is a cheap fourth if time allows, because it also supplies the whole-session upper envelope.
- **ED slots:** a 6-designer and a 2-designer version are in §9.

---

## EC1: the map family as one code base

### Count, and longer or shorter

**Three, strict.**
- M̄ and U are underbraced sub-expressions, so EB3's comma is gone.
- γ, σ, χ and α are entries of a 2 × 2 matrix exponential, so they are projections of the rates, in the same place as Mamba's Ā.
- The comparison with EB3 is above. Growth in the read is the harness head written out, which is honest; growth in the state lines is negative.

### Strongest form

EC1 is a Gated DeltaNet with three changes:
- its key stream passes through a fixed delay line, one delay per row block (each row block is written by the moment whose bin has just closed);
- its rows are two people's futures in ten doubling bins up to 51.2 s, coinciding with the harness's late-half target windows;
- every entry is split by size into an elastic and a plastic part, joined by the exact solution of a two-rate system over any Δt.

Read at the present key, M k is the two-person forecast. Through the H1 path it is the forecast mean.

**What I re-derived:**
- **The exact step.** For dS/dt = −(r_λ + r_ζ)S and dW/dt = r_ζS − r_γW:
  - W(Δt) = γW + r_ζγ(1 − e^{−ρΔt})/ρ · S, with ρ = r_λ + r_ζ − r_γ;
  - S(Δt) = γe^{−ρΔt}S;
  - so σ, χ and α are right.
- **The elastic part never outlasts the plastic part.** σ + χ − γ = −γ(1 − e^{−ρΔt})·softplus(·)/ρ ≤ 0. This is CCEB1's EB1-S1 in exact form.
- **The plastic-part identity.** W_t = γW + χS + shrink(σS + U, τ), from (1) and (2). It is right.
- **Gaps.** With static τ and m = 0, clip(σS) = σS. Nothing crosses τ in an absence. The share consolidated is χ, set by the learned rates and the configured clock. The harness v2 amendment is met.
- **Nestings, both exact:**
  - τ = 0 gives S ≡ 0 and M_t = W₀ + γW + U: a Gated DeltaNet with decay γ.
  - τ = ∞ with r_ζ = 0 gives W ≡ 0 and S_t = σS(I − βkkᵀ) + β(Y − W₀k)kᵀ.
  - Precision on the name: both are Gated DeltaNet **on targets Y − W₀k, with delayed per-row keys and values that are features**. They are not EB6's general Gated DeltaNet baseline. The general baseline stays separate, as the file has it.
- **No reflection.** Per row, I − Σ_r β^r k^r k^{r⊤} has eigenvalues in [0, 1], because ‖k‖₂ ≤ 1 on the simplex and Σβ ≤ 1. This is right.

### Serious objection

**S1. Sparsemax removes the dense default, but not the confound CCEB1 named. The yield still reads how concentrated the key is.**
- A sparsemax key sums to 1 over its support s. So entry (p, j) receives βδk_j ≈ βδ/s.
- With the initialisation's s ≈ 8, the same surprise lands as about 1/8 of its size on each slot, while a one-hot moment lands whole.
- τ is static, so whether a moment "lasts" still depends on how many slots the encoder spread it over.
- The file logs support size against the saturated share, which detects the confound but does not remove it.
- **Repair (in the where-list; no new line).** Divide the write gain by the key's largest entry: β^r ← β^r/‖k^r_p‖∞.
  - The top slot of every moment then receives the full gain whatever the spread. The size split then reads the surprise, not the encoder.
  - **The no-reflection bound survives.** On the simplex, ‖k‖₂² ≤ ‖k‖∞‖k‖₁ = ‖k‖∞, so the operator norm of Σ_r β^r k^r k^{r⊤}/‖k^r‖∞ is at most Σβ ≤ 1. The smallest eigenvalue over 20,000 random two-seat sparsemax cases was 0.014 (private check, not evidence).
  - Keep the plain β as an arm, so the data can show whether concentration should count.

### Minor objections

1. **"Size decides" is really "accumulated elastic content decides".**
   - S integrates writes at the elastic rate. Many small, consistent writes inside one elastic lifetime cross τ as surely as one large write.
   - That is a reasonable behaviour, and a learned one. But the comparison row against the two-rate arm should say "accumulated within ~1/(r_λ + r_ζ)", not "a single large surprise". This applies to EC2 as well.
2. **Numerics of ρ.** ρ = softplus(·) + r_ζ can underflow toward 0 in fp32 when both heads are very negative.
   - χ is computed stably as γ(r_ζ/ρ)(−expm1(−Δtρ)), but r_ζ/ρ is 0/0 at underflow.
   - Repair: a floor of 10⁻⁸ s⁻¹ on ρ, or compute χ as γ·r_ζ·Δt·φ₁(ρΔt) with φ₁(x) = −expm1(−x)/x (EC2's form).
3. **One shared, seat-ordered map.** In a slot used by both seats, the "self" rows average her futures (written from her seat) with his futures (written from his). That is the designed mirroring, and the role bit lets keys separate. The seat-overlap read is the right diagnostic.
   - Repair: the "two maps" ablation (listed) should be run in the main comparison, not only as a prediction. It is the only test of whether the tie helps.
4. **G_h interpolates two bin means in log₂ h.** This is not the late-half window mean at an intermediate τ; the decoder absorbs the difference.
   - Repair: report L_pred at the ten bin horizons exactly, where the H1 path is exact, as well as on the log-uniform τ.

### Expressivity and originality

- **Against Gated DeltaNet:** delayed per-row keys and a per-entry play operator. No input-gated linear recurrence of any width reproduces a transition that depends on the entry's own history.
- **Against fast weights (Ba et al. 2016):** hetero-associative, error-correcting and written late.
- **Against the two-rate models of motor adaptation (Smith et al. 2006):** EC1's τ = ∞ arm is that model per association, solved exactly.
- **Against SR and successor features:** a fast weight written by Monte-Carlo targets inside the forward pass, not a slow map learned by TD.
- **Against memory networks:** the value *is* what followed, so no temporal link matrix is needed.
- **What it cannot do:** recall one moment exactly, or keep branches apart within a slot (the Zoology bound).
- **Originality:** high and unchanged from EB3. The new piece is that consolidation is now the exact transfer of a two-rate system, not a factor whose position in a line decides what happens over gaps.

---

## EC2: store and map, joined in three lines

### Count, and longer or shorter

**Three, strict.**
- (1) is the read, (2) the map with M̄ after a comma, (3) the yield.
- The ring is FIFO, a primitive under the KV-cache convention.
- Replay selection (top-R) does not change state by itself; it feeds (2). EB4 was accepted on the same terms.
- CCEB1's §7.2 join is therefore at three lines, as asked.
- The comparison with the parents is above. The join pays in the where-list (ω, ζ̃, standing, address, replay), which is the longest of the round; future rounds should count it.

### Strongest form

Complementary learning systems in one forward pass:
- an exact recent past (a ring of pointers whose values are lived futures, filled per bin);
- a consolidated map written twice: late, once per bin, uniformly over lived time; and again by content-chosen replay.

Both compete in one masked softmax per value block, so a not-yet-lived bin of a recent moment is answered by the map exactly.

**What I re-derived:**
- **The per-block softmax is the coverage-normalised read.** The identity under CCEB1 EB2-S1 applies.
- **The exact step:** ζ̃ = r_ζδt·γ·φ₁(ρδt) = EC1's χ, and λ + ζ̃ ≤ γ.
- **No reflection:** Σ_jω_{jp} ≤ g ≤ 1 and ‖a_j‖₂ ≤ 1 give eigenvalues in [1 − g, 1].
- **The fixed point.** With slowly varying gates, LMS with forgetting converges in the mean to w* − w₀ = (C + (r/ĝ)I)⁻¹b. This is a ridge regression whose penalty is the forgetting rate over the write rate, under the write measure ν ∝ π^L·(lived time) + π^R·ρ̄. Right, and the clearest statement of the join: **replay decides which slice of her life the map over-weights, beyond the uniform weight that living gives.**

### Serious objections

**S1. Addresses are a dense softmax by default, so the yield reads address spread (CCEB1 EB1-S2, not yet repaired in this design).**
- The designer lists this (objection 3) and offers sparsemax as an arm.
- But EC2 now carries the yield, so the defect is EB1's and should be repaired by default.
- **Repair:** sparsemax addresses by default (`address_map = sparsemax`; the Mahalanobis logits pass through sparsemax instead of softmax), with the write gain divided by ‖a_j‖∞ as in EC1 S1. The no-reflection bound holds by the same argument (‖a‖₂² ≤ ‖a‖∞ on the simplex, Σω ≤ 1). Softmax becomes the arm.

**S2. "Splitting a gap into n substeps equals one step" is false as built. The order of operations re-enters through the gates.**
- The ZOH step composes only when the rates are held fixed.
- In EC2 the gates (γ, λ, ζ̃) are heads of c, and c is recomputed at each gap substep from the fed-back read o_{t−1}. That read changes as replay writes and as the clock advances.
- So with n_gap = 8 against n_gap = 1, held content decays at different rates even where replay writes nothing. That is the artefact the harness v2 amendment forbids.
- **Repair (no new line):** on gap substeps, hold the rates at their pre-gap values; replay alone varies across substeps. Or take the rates on gap steps from the static biases plus the gap code in u (an arm). Then the decay over a gap is exactly the learned rate times the configured clock, whatever n_gap, and what substeps add is only replay, which is the intended learned difference.

### Minor objections

1. **Column values are M_{t−1}, the writes go into M_t.** The read lags the write by one step. Harmless, but state it, or read M̄_t, which costs nothing.
2. **Late writes and replay can write the same moment twice in one step** (the designer's objection 2). This is double weighting, not instability.
   - Repair: exclude the closing moment jl from the replay candidates in that step (a mask, not an equation).
3. **What W converges to needs slowly varying gates.** The ridge statement holds in the mean, under stationarity and small gains. The yield makes the penalty entrywise and nonlinear, so the "same regression on two clocks" reading in §3(c) is qualitative.
   - Repair: present it as the τ → ∞ and τ = 0 limits, which are exact, and describe the intermediate case as interpolation.

### Expressivity and originality

- **Against Titans' memory-as-context:** Titans writes in stream order by the surprise gradient. EC2 writes late and by content-chosen replay.
- **Against the Compressive Transformer and Infini-attention:** transfer there happens at eviction, in order. EC2's A5′ arm is that form.
- **Against EB2:** A1′ is EB2's claim as one masked-attention layer.
- **Against the whole-session Transformer:** EC2 is not more expressive. Its claim is an inductive bias: bounded live cost and learned consolidation.
- **Originality: the highest of the round together with EC6.** It is the only operation in which size, through the yield, and content, through replay, both decide what lasts, with arms that separate them.

---

## EC3: the two-seat SSM that anticipates

### Count, and longer or shorter

**Three** (e, z, W). Each line carries inline gate definitions, accepted as projections. **Longer than EB5 by about 26 %**, as the designer states.
- Every added symbol answers an EB objection: the separate gain η (CCEB1 S1), the delayed-key matrix (S2), the true floors (CCEB3 S1) and the ρ-term for J-B.
- This is the one design of the round whose equations grew. I accept it because nothing in the growth is new machinery.
- A shortening is available if J-B becomes the default (S1 repair B): the ρ flag then leaves line (3), and only the delta form remains.

### Strongest form

A two-seat, damped-mode SSM whose drive includes a silent, content-addressed memory W of what followed moments like this one at three lags (0.1, 0.5 and 2 s). The memory is written late with its own state-set gain, so through Q her state moves **before** the anticipated surprise arrives.

**What I re-derived:**
- **Alignment.** k_τ comes from z_{τ−1}; W_{τ−1}k_τ enters z_τ; bin h holds frames τ + a_h + 1 … τ + b_h. Every recall precedes what it anticipates. EB5's one-frame misalignment is repaired.
- **The bound.** |a| ≤ e^{−εδt̃⁰} < 1, and the ∞-norm contraction of the seat pair is unchanged from EB5.
- **J-B arm (ρ = 1).** A gated delta rule with per-row delayed keys and a separate gain. Self-limiting, and bounded by the targets.
- **Ba et al. (2016) and GLA (Yang et al. 2024)** are cited correctly in the original:
  - Ba et al.: A(t) = λA(t − 1) + ηhhᵀ, with λ = 0.95 and η = 0.5; an inner loop settles S times under layer normalisation.
  - GLA: a decay per key dimension from the input, low rank with exponent 1/16; the value-side gate was dropped as marginal.

### Serious objection

**S1. The main arm (ρ = 0) is a Hebbian integrator. Whether it limits itself depends on the sign of a learned closed loop, and its bound is vacuous at the training floor.**
- In the main arm, W ← ΓW + η·V·Kᵀ with V = the surprise, not the error of W's own recall.
- A write changes the drive by Q·ΔW·k = ηQV‖k‖². Whether that lowers the next surprise depends on the sign of the learned path G ∘ (1 − |a|) ∘ Q.
- Nothing in the line makes this path positive definite. "A learned-preconditioned gradient step on the closed loop's future surprise" (§2) holds only if Q has learned the right sign; Q is on the read side and does not precondition the write.
- If the sign is wrong in some direction, surprise feeds W and W feeds surprise, and the only brake is Γ.
- The formal bound is |W| ≤ ηV_max/(1 − Γ_max). At η = 0.02, ν = 4 (V_max = 1.25) and ε_W = 1/day, this is ≈ 2·10⁴ (private arithmetic, not evidence). So "W is bounded" is true but carries no information.
- Because z is LayerNormed before every read, a large QWk does not blow up the forward pass. It silently takes over z's direction and erases the rest of the present (the designer's objection 1 understates this).
- The fixed point "surprise orthogonal to past slot occupancy" (the innovation property) is a correct characterisation of where the main arm stops *if it converges*. It is not a proof that it converges.
- **Repair A (no new line; makes the main arm sign-definite):** add W's bin-0 other-person rows to the in-loop guess, μ̂^s_t ← μ̂^s_t + R₀W^s_{t−1}k^s_t, a fixed row selection R₀ (a projection). Then the surprise e is measured after W's own contribution, and the bin-0 block of line (3) at ρ = 0 is exactly LMS on the guess error: sign-definite, self-limiting, and still an integrator with zero residual.
  - The 0.5-s and 2-s blocks still act only through z, so A is a partial repair.
  - Log the closed-loop gain (the change in next-step surprise per unit write, along the written direction) per row group in the gate.
- **Repair B:** make J-B (ρ = 1) the default and keep the surprise-valued Hebbian form as the arm. This also shortens line (3) (no ρ flag).

### Minor objections

1. **Three bins reach 2 s.** Minute-scale anticipation rests on slow modes of z. The long-bin arm (R = 680) is the right test. Give it the same budget as the main arm, not an ablation slot.
2. **The scannable nesting (baseline 8) is GLA with value-row decay, not GLA.** Its decay is per value row and GLA's is per key column, so call it "GLA-form". The per-slot arm is the true GLA comparison.
3. **"An integrator with zero residual" needs Γ → 1.** At the trained floor the residual is s(1 − Γ)/((1 − Γ) + ηg) (the designer's formula, which is right). State the floor's numbers beside the claim.

### Expressivity and originality

- **Against LRU and Mamba:** EC3's clock is state-set, not input-set, and its drive contains a learned memory that changes while it runs.
- **Against fast weights:** hetero-associative across time; values are another person's surprise.
- **Against DeltaNet:** only the J-B arm is a delta rule.
- **Against KalmanNet:** a learned gain with a lasting, content-addressed memory.
- **What EC3 alone has:** a state that anticipates by learned lag inside a provably contracting two-seat system.
- **Originality:** moderate to high. **It is the only fixed-size, vector-state entrant with a map**, so it remains the family's representative.

---

## EC4: the dyad as two mutually exciting marked point processes

### Count, and longer or shorter

**Three:** the flow (1) and two jumps (2) and (3).
- Λ̂ is a fixed Gauss–Legendre quadrature of a closed form. I accept it as a stated primitive, like a stated convolution. `compensator_input = off` removes the question.
- **Slightly shorter than EB5,** which is the shortest EB design covering a fixed-size vector state in two seats.

### Strongest form

Mei and Eisner's continuous-time LSTM in two weight-tied seats over the dyad's events (changes of frozen, learned, unnamed voice and face units at 10–33 ms; recogniser emissions; utterances). The target cell itself relaxes toward a population rest at slow per-cell rates. It is trained by the harness loss plus an exact marked point-process likelihood over observed time, with gaps censored.

**What I re-derived:**
- **The flow (1) solves its system.** For dc/dt = −δ(c − c̄(t)) and dc̄/dt = −ε(c̄ − c̄₀), the solution is c − c̄₀ = e^{−δτ}(c_i − c̄₀) + δ(e^{−ετ} − e^{−δτ})/(δ − ε)·(c̄_i − c̄₀), which is δτφ((δ − ε)τ)e^{−ετ}. δ ≥ ε by construction, so φ is evaluated at non-negative arguments.
- **At ε = 0** it reduces to c̄ + e^{−δτ}(c_i − c̄), Mei–Eisner eq. (7) in the original. (2) and (3) are their (6a) and (6b), with the rest value and the decayed target added.
- **The intensity** is Mei–Eisner's scaled softplus, eq. (4).
- **The compensator.** The stratified one-sample-per-cell Monte Carlo estimate is unbiased (their Algorithm 1).
- **§4's information argument is right.** Over 100-ms frames, a recurrent state can compute any function of the event stream rounded to 100 ms. What an event-time state alone adds is the order and timing of input events inside a frame. Everything else is inductive bias: what writes, persistence through stillness separated from persistence through activity, gradient path length, exact rate invariance and cost.
- **The primary sources** (Mei and Eisner arXiv 1612.09328; THP 2002.09291; neural jump SDEs 1905.10403; intensity-free TPP 1909.12127) are cited for what they say.

### Serious objection

**S1. The state is a 2 × 240 vector. It cannot hold many separate lived associations retrievable by content (the fixed-state recall bound), which months of living need.**
- The designer says so (§5.2, risk 9) and leaves the join to the critics. **Here it is, in three lines (J-M, checked):**
  1. **flow:** (1) unchanged, with c̄_i := C_i q_i and c̄₀ := C₀ q_i, where q_i is the query fixed at event i. Because q_i is fixed over the interval and C relaxes at ε toward C₀, (1) stays exact.
  2. **fast jump:** (2) unchanged.
  3. **map jump:** C_{i+1} = C̄ + diag(ῑ)(z_{i+1} − C̄q_{i+1})q_{i+1}ᵀ, with C̄ = C₀ + e^{−ε(t_{i+1} − t_i)} ⊙ (C_i − C₀) (a named sub-expression), and q a sparsemax projection of u.
- The target the state settles to after an event is then read from a lived map by that event's key, and written there by a delta rule at events.
- Cost grows by D × K. With K = 64, the state is about 31 k numbers per seat, still the smallest map of the round.
- The vector EC4 is the J-M arm with K = 1 and q ≡ 1. Train J-M as EC4's main form and the vector form as its arm.

### Minor objections

1. **Events depend on a frozen tokenizer.**
   - The timing of a unit change is the time a continuous signal crosses a Voronoi boundary. That is mostly the speed of movement, plus flicker.
   - L_pp then partly scores the tokenizer.
   - Repair: score only voice-unit, word-emission and utterance marks in L_pp by default. Keep face units as input events with content, but unscored (an arm scores them). Report the measured unit rates before any training, as §7.1 plans.
2. **Three Gauss–Legendre nodes are inaccurate over long intervals,** because the tanh read swings late after a large jump.
   - Repair: split the interval at e-folds of δ (≤ 3 pieces), or use log-spaced nodes. Λ̂ is an input, so accuracy matters less than consistency between training and live use.
3. **Coupling between seats happens only at events.** Between events each seat flows on its own. That is right for a jump process, but state it in the comparison with EB5, whose seats couple every frame.

### Expressivity and originality

- **Against S5 and Mamba:** between events it is a 2 × 2 linear block per cell, i.e. a selective SSM. At events it is a gated LSTM jump. A5 is the scannable comparison.
- **Against THP:** no recall of single events, as the file says.
- **Against intensity-free TPPs:** an intensity at every t, from a flowing state.
- **Against dialogue models:** dGSLM models unit changes with an edge-unit loss. EC4 models them as a point process, which is the principled continuous-time version.
- **Originality:** new to this search, and the cleanest continuous-time entrant. Its information content over a 100-ms state is honestly small. Its value is the inductive bias, and A0/A1 test it.

---

## EC5: two towers over a window of both streams, with a compressive memory beneath them

### Count, and longer or shorter

**Three per layer:** read, memory, clock. Stacking three layers with a stated MLP between them is how attention is stacked, so I accept the count. The comparison with EB2 is in the Summary.

### Strongest form

dGSLM's two weight-tied towers with attention across streams, made to run for months:
- exact attention over the last 30 s of both people (per-head lags with box-mean future values);
- what leaves the window is continued, under the same per-stream forget clock and one shared normaliser, in a fixed Hedgehog-feature memory (LoLCATs' hybrid, with the Forgetting Transformer's clock).

**What I re-derived:**
- **The continuation is exact in its decay.** An entry evicted at t − W carries e^{F_t − F_{t−W}} into M and decays by e^{ΔF} afterwards. That is the same factor the window would have applied. Only the kernel switches, from exp(q·k/√d) to e^ω φ(q)ᵀφ(k).
- **The normaliser stays positive** (φ > 0, w ≥ 0, M₀'s last row passed through a softplus).
- **The FoX identity:** softmax attention with a scalar forget gate is gated linear attention with the exponential kernel. Right.
- **The primary sources** (dGSLM arXiv 2203.16502; Moshi 2410.00037; NTPP 2506.00975, ICML 2025, checked; LoLCATs; Infini-attention; FoX) are described correctly in the points used.

### Serious objection

**S1. Nothing decides what lasts, either per association or by content.**
- Every evicted tick enters M with weight equal to its presence (times the operator's factor).
- After that, everything in a head's memory fades at that head's one scalar clock, which is set by how eventful the present is, not by what is stored.
- So retention is "which head, and how busy the present is". A single month-scale head becomes an all-time average weighted by volume.
- This is the depth gap against EC1/EC2 (size and replay) and EC6 (certainty). EC5 states it plainly (§9).
- **Repair (no new line):** a learned write gate at eviction, w^σ_i ← w^σ_i·sig(g·[h^σ_i; h̄^σ_i]) (one projection and a sigmoid). The memory can then select what lasts by content, as Infini-attention's and GLA's gates do. Keep `memory_write = delta` and a per-feature (GLA-type) decay of M as arms, so that "selected at write", "corrected at write" and "decayed per feature" are separated.

### Minor objections

1. **Slow heads lose their exact window unless ω compensates.**
   - With equal kernel scales, a head with retention T_r gives the window a share of about 1 − e^{−30 s/T_r} of its mass: 0.63 at 30 s, 0.8 % at 1 h (private arithmetic).
   - ω can rebalance this; it is learned but initialised at 0.
   - Repair: initialise ω per head at about log(1 − e^{−W δt r_h}) − log(e^{−W δt r_h}), so each head starts at a window share near ½. Log the share per head (the gate already logs it in aggregate).
2. **"W = 0 is GLA" should read "normalised linear attention with a scalar data-dependent decay"** (RetNet- or SSD-type). GLA's decay is per key dimension. The per-feature arm of S1 would make it GLA.
3. **"The whole-session Transformer is an exact nesting at W = ∞" holds for a two-tower Forgetting Transformer** with lags off and the clock off. EB6's baseline is one tower with one token per tick.
   - Repair: implement EB6's baseline as the EC5 configuration {W = ∞, clock off, lags 0, towers merged (N-one-tower)}, so the nesting is literal.
4. **Three layers against one-layer entrants.** Composition is a claimed advantage (§9.2), but it confounds the comparison.
   - Repair: an L = 1 arm at matched parameters (MLP widened).

### Expressivity and originality

- **Within W:** the recall capacity of attention over 2W entries per head.
- **Beyond W:** a d_φ-dimensional fixed state (Zoology bound).
- **Across layers:** two-hop retrieval.
- **Against Infini-attention:** one normaliser, a decay, and per-token eviction instead of a scalar gate. The comparison is right.
- **Against dGSLM and Moshi:** a bounded state.
- **What it uniquely offers:** a measured price of bounding the state, on one code (N-full against EC5 against N-GLA), and training that is parallel over whole sessions.
- **Originality:** moderate. It is a careful synthesis of the source field; the new pieces are per-stream clocks and lagged future-valued heads.

---

## EC6: the certainty-weighted map

### Count, and longer or shorter

**Three, at the edge.**
- Line (1) carries the forgetting step (Λ̄, M̄) as comma clauses.
- Λ̄ is reused in (2), the way EB3's U was. I accept it, because neither clause is stored.
- EC6 replaces S by Λ at the same size. The comparison with EB3 is in the Summary.

### Strongest form

Every row of a lived-future map (EB3's rows and delayed keys) is a Kalman filter on its K weights with a diagonal prior.
- **Certainty is one precision per association.** It sets how much a surprise writes (the gain) and how long the content lasts (forgetting relaxes the posterior toward the population's N(W₀, Λ₀⁻¹), so a deviation's lifetime grows with log certainty).
- **The read's spread comes from the same certainty** and is scored by a proper likelihood. Calibrating the read therefore calibrates the write.

**What I re-derived** (each confirmed in principle; the first two privately):
- **Line (1) is the exact posterior mean.** Σ̄𝐊ᵀΠ(I + 𝐊Σ̄𝐊ᵀΠ)⁻¹ = Σ̄𝐊ᵀ(𝐊Σ̄𝐊ᵀ + Π⁻¹)⁻¹ by the push-through identity. The form never inverts Π, so π = 0 is safe. det ≥ 1, as stated.
- **Line (2) is the reverse-KL (mean-field) projection of the exact posterior.**
  - The exact posterior precision is diag(Λ̄) + 𝐊ᵀΠ𝐊. The KL(q‖p)-optimal diagonal Gaussian keeps p's mean and takes the diagonal of p's precision.
  - So (1) and (2) together are assumed-density filtering with the mean-field projection. That is the precise name for "the KDN result per association".
  - Its known bias is overconfidence: (C)_jj ≥ 1/(P)_jj (privately: ratios 1.05–2.2 on a random six-slot case with spread keys).
- **The forgetting step is Kulhavý–Zarrop stabilised forgetting.** It is the geometric mixture q^ρ·p₀^{1−ρ} of posterior and population prior: precision ρΛ + (1 − ρ)Λ₀, mean W₀ + ρΛ(M − W₀)/Λ̄.
  - It composes in Δt, so a gap is one step. The harness v2 amendment is met exactly.
  - The lifetime curve ce^{−at}/(1 + (c − 1)e^{−at}) is right, and so is ≈ (1/a) ln c.
- **The Gated DeltaNet nesting.** With Λ frozen at λ_c, the gain is π/(λ_c + π‖k‖²): normalised LMS. Right.
- **Online EWC.** Line (2) at Λ₀ = 0 is online EWC's running Fisher per association, with γ = ρ. Right for a linear-Gaussian association.

**Cited 2026 papers, checked in the original:**
- **Kalman Delta Networks** (Bui, Huang and Ying; arXiv 2609.07816, v1 7 Sep 2026, v3 10 Dec 2026). It exists, and it says what EC6 uses:
  - memory as a linear-Gaussian SSM, S̃_t = D_tS̃_{t−1} + W_t;
  - the gain κ = P̂k/(r + kᵀP̂k), with p̂ = α² ⊙ p + ω in the diagonal variant;
  - DeltaNet (D = I), Gated DeltaNet (αI) and KDA (diag α) as the isotropic-surrogate, fixed-gain cases;
  - P ∈ ℝ^{d_k×d_k}, a key-space covariance shared across value dimensions;
  - a read S_tᵀq_t that does not use the variance.
- **Kalman Linear Attention** (Shaj et al.; arXiv 2602.10743, ICML 2026). It exists:
  - diagonal precision;
  - a Möbius precision recursion run as a parallel scan;
  - a forget gate that depends on accumulated precision;
  - a readout from the posterior mean; variance described as a diagnostic, with propagation of the full predictive distribution named as future work.
- **MesaNet** (von Oswald et al.; arXiv 2506.05233) is at ICLR 2026, as cited.

### Serious objection

**S1. As written, certainty counts visits, not confirmations.**
- Line (2) adds π k² whenever an association is touched, whatever the innovation. This is the linear-Gaussian Kalman property: the covariance does not depend on the data.
- So the lifetime ≈ (1/a) ln(Λ/Λ₀) grows with how often a context recurs, and "an association that has been confirmed often takes little from one surprise" is really "visited often".
- A context that recurs often with *inconsistent* futures becomes rigid. Its state spread shrinks below its real error, and the state-read likelihood then pushes calibration onto the context head v, which takes the read's spread away from the state (the design's central claim).
- The designer notes the downstream form (objection 1), and leaves it to ω and ρ learning to read the normalised innovation. That is possible, but it is not in the line.
- **Repair (no new line):** put the Student-t evidence weight of the row's own normalised innovation inside π:

  π^r_{t,p} = s·m/ω · (ν + 1)/(ν + ε̃²_{t,p}), with ε̃ = innovation/√(innovation variance).

  This is the variational outlier-robust Kalman filter (the Student-t measurement model of Agamennoni, Nieto and Nebot 2012; Roth et al. 2013): a moment that contradicts the association adds little certainty, and one that confirms it adds full certainty.
  - Certainty then counts confirmations. "Certainty decides" becomes a distinct third answer, not "frequency decides".
  - Make ν learned per row group (EB5's form). Keep the current `innovation_bound` as the operator's cap on top of it.
  - The ablation ν = ∞ recovers the file's form.

### Minor objections

1. **Mean-field overconfidence under spread keys.** The designer states it.
   - Repair arm `cov_form = moment`: the forward-KL (moment-matching) projection, Λ_new,j = 1/(Σ̄_j − Σ̄_j²·𝐊_{:,j}ᵀS⁻¹𝐊_{:,j}), with S = 𝐊Σ̄𝐊ᵀ + Π⁻¹ from the same 2 × 2 solve.
   - It is calibrated rather than overconfident, at the same cost.
2. **"Lowers certainty only by forgetting."** With S1's repair, contradiction at least stops raising certainty. Actively lowering it still needs ρ to read ε̃.
   - Repair: make ε̃ of the row group an explicit input to the ρ head (it enters c now, mixed with everything else), and log ρ against ε̃.
3. **Two descriptions of the 2026 sources need correcting** (§3):
   - **KLA** does bind keys to values in its state-expanded matrix form (Table 3: an outer-product write with a precision-weighted least-squares fit). Its NLL term trains the variances, and its KLA+ variant decodes by marginalising over the posterior. "No key-to-value binding" and "variance only a diagnostic" are too strong.
   - **KDN** does not call its process noise Ornstein–Uhlenbeck; it is generic drift Ω_t. Call the `forget_form` arm "KDN-type process noise".
   - Neither changes EC6's claims of difference: per-association certainty, forgetting toward a prior, the read's spread from the state, and two seats with delayed keys.

### Expressivity and originality

- **Against Gated DeltaNet, GLA, Mamba-2 and mLSTM:** the gain and the forgetting depend on the state entry by entry, so the transition is nonlinear in the state.
- **Against KDN:** per association rather than per key channel; forgetting toward a prior with certainty-dependent mean lifetime; a spread read.
- **Against KLA:** a fast-weight map whose read is a forecast with a state spread.
- **Against the Mesa layer and MesaNet:** EC6's information-form arm is a diagonal Mesa per association, stable because Λ ≥ min Λ₀.
- **Against EWC and SI:** importance is state, learned per observation, and applied in the forward pass.
- **Against DNC:** DNC's usage is per slot and decides allocation; Λ is per association and decides gain, lifetime and spread.
- **What EC6 alone distinguishes:** "never written" from "written and confirmed equal to the population" (Λ − Λ₀).
- **Originality: the boldest of the round.**

---

## 7. Joins and special cases (each at most three equations)

1. **EC1, EC6 and EB1 as one code base: arms, not a join.**
   - EC6 uses EC1's rows, sparsemax keys, ring of key logits and delayed per-row writes. Λ takes S's memory.
   - Yield and certainty together are four assignments, so they cannot be joined. But both can be arms of one code: (M, S) or (M, Λ) over identical rows, keys and ring, compared at equal state.
   - The shared nesting baseline is Gated DeltaNet with delayed lived-future rows: EC1's GDN-λ, and EC6 with Λ frozen.
   - **This is the most informative single experiment of the round: size against certainty against time, on one code.**
2. **The certainty-weighted store and map (EC2 ⊕ EC6), three lines:**
   - read: EC2's line (1);
   - map: EC6's line (1), with the closing moment and the R replayed episodes entering as further observations, each with its own π (π^L, π^R from the ω split);
   - certainty: EC6's line (2).
   - The read's state spread becomes a projection of Λ inside the read.
   - It drops the yield and keeps replay and certainty. Up to 15 observations per row make the joint solve 15 × 15; process them one at a time with the mean-field projection between them (exact for one-hot addresses, mean-field otherwise).
   - Its nested cases are EC6 (no replay) and EC2's A4 with a Kalman gain.
3. **J-M (EC4 with a map as its target), three lines.** Written out under EC4 S1. EC4 is its K = 1 case.
4. **J-E: EC1 written only at EC4's events.** This is EC1 with event-time steps. The exact two-rate step is already in Δt and the bins are in seconds, so it is an arm (`write_on = events`), not a new design.
5. **EC3's J-B arm (ρ = 1) is EC1's GDN-λ line** with three bins and its own gain, read only by an SSM drive. That is the bridge from the vector family to the map family, as CCEB1 §7.3 proposed.
6. **EC5 against the map family.** EC5 at W = 0 with `memory_write = delta` and one layer sits beside EC1's GDN arms, but is not equal to them: it writes learned value projections, not features, per head.
7. **EB2 ⊂ EC2** (A1′); **EB4 ≈ EC2's A7**; **EB5 ⊂ EC3** by flags; **EB1 ⊂ EC1** (n_H = 1). Each holds as the designers state it.

---

## 8. Most promising, boldest, and training on the home desktop

**Most promising: EC1.**
- Strictly three lines, the same length as its parent, every EB objection answered (its table of 38 is complete against my reading of CCEB1).
- An exact two-rate step whose consolidation is derived rather than placed.
- Exact nestings of EB1, two Gated DeltaNet arms and a two-rate model.
- Its one serious defect has a one-factor repair.

**Boldest: EC6.**
- Certainty as state decides the gain, the lifetime and the read's spread at once.
- It is new against KDN and KLA, both read in the original.
- It is exact in elapsed time.
- With the S1 repair (Student-t evidence), it is a genuinely third answer, "confirmation decides", beside size and replay.

**Training on the home desktop (three):**
1. **EC1** with the EB1 arm, GDN-λ and GDN-γ, the two-rate arm, and the trace arm. Repairs: S1 (β/‖k‖∞) and minor 2.
2. **EC6, inside EC1's code base** (§7.1), with S1 (Student-t evidence) and the moment-matching arm. The run that separates "size decides" from "certainty decides" at equal state.
3. **EC2**, with sparse addresses and fixed gap rates (S1, S2), its A1 and A2 arms, and A1′ (EB2's claim in its attention form, chunk-parallel and cheap).

**If time allows (second wave):**
- **EC5** at 0.5–1 h per epoch, with the S1 eviction gate. It also gives the whole-session upper envelope on one code.
- **EC3** with repair B (J-B default) as the vector-family entrant.
- EC4 waits for J-M (ED).

My earlier EB pick of EB5 now passes through EC3, whose growth (+26 %) and S1 put it behind the map family for the first wave.

Estimated: EC1 family about 40–45 GPU-hours (designer); the EC6 arm adds about 10; EC2 about 20; about 75 GPU-hours in all, inside EB6's plan.

---

## 9. Slots for round ED (a deepening round)

### If ED starts before 2026-12-23 03:00 KST (6 designers, 3 critics)

| Slot | Deepens | Content |
|---|---|---|
| **ED1** | EC1 + EC6 | **One map code base, three answers to "what lasts".** EC1's rows, keys and ring; arms (M, S), the yield, and (M, Λ), certainty with Student-t evidence, at equal state; GDN-λ/γ and the two-rate arm as nestings; β/‖k‖∞; one forward pass and recipe for all arms. |
| **ED2** | EC6 | **Certainty that counts confirmations.** Student-t evidence in π (learned ν); a moment-matching arm; ρ reading ε̃ explicitly; whether the read's state spread stays calibrated (PIT per bin); a closed form of lifetime under inconsistent evidence. |
| **ED3** | EC2 | **Store and map, joined, with sparse addresses.** S1 and S2 repairs; the certainty-weighted variant (§7.2) written and costed as an arm; a statement of the ω-weighted fixed point that is exact in both limits. |
| **ED4** | EC3 | **The anticipating SSM, made sign-definite.** Repair A (W's bin-0 rows into μ̂) against J-B default; the closed-loop gain logged; the long-bin arm at full budget; a shortening of line (3). |
| **ED5** | EC4 | **Event-time map (J-M).** The three-line CT-LSTM with a map target written at events; mark scoring restricted (EC4 m1); what the event clock adds to a map, against EC1 at events (J-E). |
| **ED6** | EC5 | **Selective compressive memory for the two-tower model.** An eviction write gate; per-feature decay; ω initialisation; a one-layer arm; EB6's whole-session baseline as a literal configuration. |

**Critics:** CCED1 mathematics (count first; the Student-t evidence and the J-M closed form re-derived); CCED2 trainability (the ED1 code base's memory and time across arms); CCED3 goal and principles.

### If ED starts after 2026-12-23 03:00 KST (2 designers, 1 critic)

| Slot | Content |
|---|---|
| **ED1** | **The map code base with size and certainty as arms** (ED1 and ED2 above merged): EC1's rows, keys and ring; (M, S) and (M, Λ with Student-t evidence) at equal state; nestings; one recipe. This is the main training entrant. |
| **ED2** | **Store and map, joined** (ED3 above): EC2 with sparse addresses, fixed gap rates and the certainty-weighted arm. This is the boldest training entrant. |

**One critic:** mathematics and trainability together. The goal-and-principles checklist (K4, ϑ_N, `own.time` and `mourn.drains` as separate rows, the singular evening and its data clips, `seek.forecast`) goes into the critic's brief as a fixed list to tick.

EC3, EC4 (J-M) and EC5 wait for a later widening or deepening round with more designers.

---

## 10. Sources

**Checked online in the original for this review:**
- Bui, Huang and Ying, *Kalman Delta Networks: Uncertainty-aware Associative Memory*, arXiv 2609.07816 (2026).
- Shaj et al., *Kalman Linear Attention: Parallel Bayesian Filtering for Efficient Language Modelling and State Tracking*, arXiv 2602.10743 (ICML 2026).
- von Oswald et al., *MesaNet*, arXiv 2506.05233 (ICLR 2026).
- Wang et al., *NTPP*, arXiv 2506.00975 (ICML 2025).

**From prior knowledge of the originals:**
- Mei and Eisner (2017); Zuo et al. (2020); Jia and Benson (2019); Shchur et al. (2020).
- dGSLM (Nguyen et al. 2023); Moshi (Défossez et al. 2024); LoLCATs (Zhang et al. 2025); Hedgehog (Zhang et al. 2024); Forgetting Transformer (Lin et al. 2025); Infini-attention (Munkhdalai et al. 2024); Compressive Transformer (Rae et al. 2020).
- Ba et al. (2016); GLA (Yang et al. 2024); DeltaNet and Gated DeltaNet (Schlag et al. 2021; Yang et al. 2024, 2025); Mamba-2 (Dao and Gu 2024); LRU (Orvieto et al. 2023); KalmanNet (Revach et al. 2022).
- Kulhavý and Zarrop (1993); Agamennoni, Nieto and Nebot (2012) and Roth et al. (2013) (Student-t Kalman filters); EWC (Kirkpatrick et al. 2017); online EWC (Schwarz et al. 2018); SI (Zenke et al. 2017).
- Smith, Ghazizadeh and Shadmehr (2006); Zoology (Arora et al. 2023); sparsemax (Martins and Astudillo 2016); complementary learning systems (McClelland et al. 1995).

No switch is decided here, no fixed text for Claude is proposed, and nothing was trained or run on data.
