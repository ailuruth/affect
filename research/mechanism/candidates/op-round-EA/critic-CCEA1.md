# Critic CCEA1, round EA: mathematics and depth

Critic CCEA1, 2026-12-21. Reviews EA1, EA2 and EA3 against 00-brief.md (Rules for a design; Critique), the operator decision of 2026-12-21 (at most three equations; differentiable; trained end to end on real data), brief.md's Principles, and the ingredient files X1–X3. My angle: I re-derive the equations (shapes, well-definedness, stability, what each term can represent); I compare expressivity with attention, SSMs, linear attention and fast weights, gated cells and memory networks; and I judge originality. Small private algebra checks are in /tmp/claude-0/CCEA1/. They are not evidence, and where I cite one it only confirms a line of algebra that the text also derives.

## Summary

| | Equation count | Serious | Minor | Out? |
|---|---|---|---|---|
| EA1 two-seat innovation SSM | **3, accepted.** Eq. 1 stacks a decoder call and the innovation. The where-clauses are projections. | 3 | 4 | no |
| EA2 store of lived futures | **3, accepted at the edge.** Eq. 3 is a set-valued map: bias recurrence, then append, then top-N eviction. | 3 | 4 | no |
| EA3 elastoplastic fast weights | **3 display lines but 4 assignments** (E, S, W, read). A one-line repair makes it 3 under the strictest count. | 2 | 4 | no |

- **Most promising: EA3**, best in the join form J1 (§5): EA2's "values are futures" written into EA3's fixed-size map.
- **Boldest: EA2.**
- **Same hysteron:** EA1's bank (eq. 3) and EA3's yield (eq. 2) are the same object, the play operator and its stop complement. EA1's bank is the vector play half of EA3's split.
- **Two estimators of one quantity:** EA2 and J1 both estimate E[future | moment]. EA2 is the kernel-regression (softmax) estimator; J1 is the online-regression (delta-rule) estimator.

Counting convention, used for all three: as in attention, where Q = XW_Q is not counted, one linear map followed by one named primitive is a projection, not an equation. A stated MLP is a primitive. A *recurrence*, a selection or a set operation is an equation. Stacked lines count by the number of state variables they assign.

---

## EA1: the two-seat innovation SSM with a hysteretic bank

### Equation count

**Verdict: three. Accepted.**
- Eq. 1 holds two statements: the decoder call [μ̂, ŝ] = D_θ(h) and the innovation e. The decoder is a stated MLP (a primitive), so the line assigns one new quantity.
- In eq. 2, λ and Δ are each one affine map through softplus. They are projections.
- In eq. 3, v = W_p[Re z; Im z] is a projection.
- u is a LayerNorm of a linear embedding.
- Nothing is hidden. The objective is outside the operation, as the file says, and that is the right convention.
- One caution: the file's own repair of objection 4 (2×2 rotation blocks whose angle is read from the state) keeps three lines only if the angle is a projection. It is.

### Strongest form

- A learned, two-seat, extended-Kalman-shaped recurrence. Its only evidence is a whitened, bounded prediction error about the other person. Its own acts enter as known input.
- The modes are complex and decay only. They use zero-order hold (ZOH) on elapsed time.
- A rate-independent memory (a play-operator bank) sets the poles. No input-gated linear recurrence can express this coupling, because the transition depends on a hysteretic function of the state's own history, not on the input.
- With one θ used in both seats and the tied decoder rows, her read of him is in her own output coordinates by construction (Principle 3).
- The closest published neighbour is KalmanNet (Revach et al., IEEE TSP 2022): an RNN that takes innovations as input and learns the Kalman gain. EA1 should cite it. EA1 differs in four ways:
  - no state covariance;
  - two weight-tied seats;
  - a play-operator bank that sets the damping;
  - prediction of both people at several horizons.

### Serious objections (3)

**S1. The coupled pair is not stable. The claim "no mode expands" holds per seat but fails for the two seats together.**

Stack the two seats. The per-frame transition is T = [[A, ΦC], [ΦC, A]], with A = diag(e^{Δλ}) and Φ = diag((e^{Δλ} − 1)/λ). For the symmetric combination z + z̄, the continuous-time generator is Λ + C. With damping floors down to ε = 10⁻⁵ s⁻¹, any C whose norm exceeds the slowest damping puts eigenvalues in the right half-plane.

Private check (n = 64, damping log-spaced from 1/3600 s⁻¹ to 10 s⁻¹, C of spectral norm 0.01, 0.1, 1): the spectral radius of T was 1.00006, 1.0019 and 1.030. So it is unstable even at ‖C‖ = 0.01. The file's repair (spectral normalisation with a ceiling c_C) does not help, because any fixed ceiling is far above ε.

**Repair (inline in eq. 2, no new line).** Scale the coupling into each receiving mode by that mode's own damping, and bound C's absolute row sums:
  drive = B[u; e] + diag(1 − |a|) · C̃ z̄_{t−1} / (a − 1) · λ, with C̃ = c_C · C / max_i Σ_j |C_ij| and c_C < 1.

In the normalised-gain form of S2 below, this becomes z_t = a ⊙ z_{t−1} + (1 − |a|) ⊙ C̃ z̄_{t−1} + (1 − a) ⊙ B[u; e]. Each row of the stacked transition then has absolute sum at most |a_i| + (1 − |a_i|) c_C < 1. So the pair is an ∞-norm contraction for every value of the gates (private check: row sum 0.99999, radius 0.99997). Coupling into slow modes becomes slow, which is what a slow mode means.

Escalation stays possible as learned *transient* growth: non-normal amplification by C̃. It is no longer possible as divergence.

**S2. The ZOH input gain makes slow modes ill-conditioned by up to 1/ε.**

For a constant drive d, the steady state of z is −d/λ. At initialisation the slowest mode has |λ| ≈ 1/3600 s⁻¹, so a steady drive is amplified about 3000× (private check: 3048). At the floor ε the factor reaches 10⁵. D_θ reads Re z and Im z with no normalisation, so the decoder's input scale spans five orders of magnitude across modes. Slow modes will either dominate the read-out or be trained to near-zero B rows.

**Repair (same line).** Use the normalised gain (1 − a) in place of (a − 1)/λ, as EA2 and LRU do (LRU uses a √(1 − |a|²) normalisation; Orvieto et al. 2023). Then |z| ≤ max |drive| in every mode. Also apply a LayerNorm to h before D_θ; a named primitive costs no line.

**S3. The "silent part" is not silent.**

The file says p "is never read directly by the face". But h = [Re z; Im z; p] and D_θ(h) produces the face. So the decoder reads p directly, and ingredient S3 (X1: a silent half that sets the poles) is not in the operation as written. As written, p is just 64 more read-out features with a backlash nonlinearity.

**Repair.** D_θ reads [Re z; Im z] only (and the LayerNorm of S2). p enters only λ, and Δ if wanted.

Gradient then reaches p only through λ. W_ρ = 0 at initialisation would block it, because ∂L/∂p = W_ρᵀ(…) = 0 and W_p would get no gradient. So initialise W_ρ with small random values. Its own gradient (∂L/∂λ)·pᵀ is nonzero from the start, because p tracks v.

### Minor objections (4)

1. **"Memory of the largest swings" is overstated.**
   - A single play operator keeps the output where the input last left the band. A reversal larger than 2r wipes it, so it keeps the last large turning point, not the largest one.
   - Return-point (wiping-out) memory of the largest extremes needs a Prandtl–Ishlinskii superposition: several radii on the same direction.
   - Repair (inside eq. 3): tie W_p into G directions × R fixed radii, so v is repeated R times and r is a fixed log grid. Then q = G·R, and p over each group is a PI operator on one learned direction. The line is unchanged.
2. **The horizon-1 innovation is frame-rate dependent.**
   - D_θ has no δt input, so "the next frame" means 100 ms in training and 33 ms live at 30 Hz. The innovation's meaning, and its scale ŝ, change with frame rate.
   - Repair: feed log δt into D_θ, or define horizon 1 as 100 ms and form the innovation only on 100-ms ticks. The first keeps the claim "the same weights at any frame rate".
3. **The bank's gradient inside the band is about δt·κ ≈ 10⁻⁴.**
   - This is far below the file's straight-through slope of 0.05, and the straight-through estimator is biased.
   - Repair: replace clip by a smooth clamp with a learned temperature, v + r·tanh((p − v)/r)·(1 − η) + η(p − v) with small η, during training only. Anneal η → 0 so the forward pass is exact at the end. Alternatively keep the straight-through estimator but report its slope as a hyperparameter in the ablation.
4. **Missing comparisons with the nearest operations.**
   - KalmanNet (innovation-driven learned filter).
   - sLSTM in xLSTM (Beck et al. 2024), a non-scannable gated cell with recurrent gate inputs. It is the closest "state sets its own forgetting" cell, and EA1's Δ-from-h is in its class.
   - Repair: add both to §4. Add an sLSTM of equal size as a baseline next to the GRU.

### Originality

- **Known:** complex diagonal ZOH (S4D, LRU); innovation input (KalmanNet, predictive coding RNNs); weight-tied seats.
- **New as far as I can find:** a learned play-operator bank whose state sets the poles of an SSM. The claim of novelty rests entirely on this. The bank-removal ablation is therefore the decisive one, and it is already in §10.

---

## EA2: a store of lived futures, read from both seats

### Equation count

**Verdict: three. Accepted at the edge.**
- Eq. 1 (read) is one line.
- Eq. 2 (state with an inline Δ projection) is one line.
- Eq. 3 is a set-valued map that does three things:
  - it updates the biases of the existing slots, a genuine recurrence;
  - it appends a birth tuple;
  - it keeps the top N_max.

  The top-k selection is a named primitive (torch.topk). Append is what attention's KV cache does silently. So eq. 3 is one transition of one state, the store. I accept it.
- No hidden equation sits in the "Projections" list: each item is one linear map plus a primitive. The birth gate reads sg(ε_τ), the loss the objective already computes. That is legitimate, but it ties the operation to its objective; see minor 4.
- The output head (MLP_dec and the mixture weight ω) is a stated MLP plus one sigmoid projection.
- The check for later revisions is that eq. 3 does not grow. Repair S2 below shortens it.

### Strongest form

- One attention layer whose values are *recorded multi-horizon futures of two people*, so one hop does what a Transformer needs an induction circuit for.
- Its logits carry a per-slot learned prior b that decays at the slot's own rate and is moved by use. This is DNC's usage vector made a differentiable logit bias.
- It is read from her seat and from his seat with the same weights.
- Mathematically, the read is Nadaraya–Watson kernel regression of the future on the present moment. It has a learned diagonal Mahalanobis bandwidth per slot (λ_j) and per query (π), and a learned prior mass per slot.
- The mixture loss makes the recalled futures a nonparametric predictive distribution, not only a mean. Branches are kept apart.

Nearest published neighbours, which the file should add:
- **RAFT** (Han et al., ICML 2025) retrieves the patches that *followed* similar past patches as extra evidence for a forecast. That is "values are futures" in single-series forecasting.
- **Forgetting Transformer** (Lin et al., ICLR 2025) adds a data-dependent log-decay to softmax logits. EA2's −δt κ_j term is the key-side, per-slot version of it.

What EA2 adds beyond these:
- the use-dependent bias;
- per-slot precision;
- two-seat reading of one person's store;
- an online, bounded store with learned survival.

### Serious objections (3)

**S1. Winner-take-all collapse of the log-mass.**

The use term adds Σ_s r^s_{j} β^s_1 to b₁ every frame, and b₁ has no restoring force except the linear hazard −δt κ_j. With β₁ > 0 there is positive feedback: a slot that is read gains logit and is read more. b₁ is unbounded above, so once r_j·β₁ > δt·κ_j, the slot grows linearly in b₁ and takes the softmax for every later query. Its key no longer matters, because the logit term 1ᵀb outgrows the quadratic match term. This is the memory-network form of attention-entropy collapse and of codebook collapse in VQ.

**Repair (inside eq. 3).** Put the use term only on the recovering component b₂, which decays at rate ρ and is therefore bounded by |β|/(1 − e^{−δt ρ}). Keep b₁ monotone non-increasing:
  b₁ ← min(0, b₁ − δt κ_j)
so a slot is born at log σ(g) ≤ 0 and only loses mass. Strengthening by use is then transient (b₂ > 0), and habituation is b₂ < 0. Both are still learnable, and no slot can grow without bound.

**S2. Stale keys: the long-range recall the candidate exists for is trained only within 60 s.**

Keys, λ and κ of slots born before the current chunk are detached tensors. W_k and W_λ therefore receive gradient only from recalls inside one 600-frame chunk. The claimed gain ("later interactions of an episode") relies on a key metric that was never trained at that range. And once θ moves, old keys sit in a space that W_q no longer matches (X3 A7's staleness).

**Repair (shortens eq. 3).**
- Store the slot's raw input u_j (386 numbers) instead of (k_j, λ_j, κ_j).
- Compute k_j = W_k u_j, λ_j = softplus(W_λ u_j) and κ_j = softplus(w_κ u_j) at read time, as projections inside eq. 1.
- The slot becomes (u_j, Y_j, b_j).
- Keys are never stale; every read sends gradient to W_k from every slot; and the birth tuple loses three fields.
- Cost: d_k·386 per slot per read, about 12.6 M multiply–adds at N = 1024. This is affordable at N_max = 1024–2048. At 4096, recompute keys only every k frames, or keep the file's configuration key refresh.

**S3. The eviction bound is wrong as stated, so eviction can drop slots the read still uses.**

The read weight of slot j is exp(1ᵀb_j + ½Σ log λ_j − quadratic)/Z. Its upper bound is e^{1ᵀb_j + ½Σ_c log λ_{j,c}}/Z, not e^{1ᵀb_j}/Z. A slot with sharp precision (λ > 1) can carry a large read weight while having the smallest 1ᵀb, and it is evicted first.

Relatedly, λ_j is unbounded above. Since ½ log λ grows while the quadratic term vanishes at q = k, one sharp slot can dominate any query that lands close to its key.

**Repair.**
- Rank eviction by the maximal achievable logit 1ᵀb_j + ½Σ log λ_j.
- Bound precisions: λ = λ_max σ(W_λ u) and the same for π, with λ_max a fixed constant (e.g. 100 in standardised key units).

Both stay inside eq. 1 and eq. 3.

### Minor objections (4)

1. **Sign error in the reduction to attention.** With λ = π = 1, the logit is b_j − ½‖q‖² + qᵀk_j − ½‖k_j‖². It reduces to softmax(qᵀk) only with b_j = **+**½‖k_j‖², not −½‖k_j‖² (private check confirms this). The claim survives with the sign fixed. Repair: correct the sentence in §5 and add the 1/√d_k scaling.
2. **Off-by-one between key and value.** The key is built from u^●_{τ+1} = [h_τ; z_{τ+1}], and the value's first bin is frame τ+1. A query u_t = [h_{t−1}; z_t] matches z_t to z_{τ+1}, so the recalled bin 1 describes the *present* frame t, not t+1, and every recalled horizon is shifted one frame early. Repair: key from u_τ, value from τ+1, with the birth delay unchanged (H).
3. **Frame-rate dependence.**
   - One birth per frame means the store fills three times faster at 30 Hz.
   - The use increment r·β is per frame, not per second.
   - Repair: scale the use increment by δt, and birth by a learned per-second rate (births every ⌈0.1 s/δt⌉ frames). These are configuration and projection changes, not lines.
4. **Masked futures in stored values.**
   - Stored Y has absent coordinates (face_present < 0.5, f0 missing), and the mixture density over v_j must skip them as well as the target's.
   - Repair: store the presence of each bin with the value (73 × 10 bits per slot) and use the joint mask in the density. This is a data field, not an equation.
   - The objective-tied birth gate (sg(ε_τ)) also means that live, without a loss, ε must be computed from the operation's own forecast and the realised features. Say so: ε is the operation's own NLL, which is available live.

### Expressivity

- **Against fixed-state models.** EA2 is the only candidate that escapes the associative-recall bound for fixed-size state (Arora et al. 2023, "Zoology"; Jelassi et al. 2024). This is correctly argued.
- **Against a full-context Transformer.** EA2 is not more expressive, as the file says. Its claim is bounded cost with learned survival.
- **The one real separation.** The one-hop "what followed" read is a genuine depth saving over induction heads, which needs two layers.

---

## EA3: elastoplastic fast weights in two seats

### Equation count

**Verdict: three display lines and four assignments.** Line (2) stacks S_t and W_t, and the brief names stacked halves as a hidden-equation risk. Under the strictest count it is four. The designer's own repair (store M and S, recover W) still assigns two variables in (2).

**Repair to a strict three.** Substitute E into the yield, so that write and yield form one stacked line, and keep the read as its own line:
  (1) [S_t; W_t] = [clip(E_t, ±τ_t); γ_t ⊙ W_{t−1} + E_t − clip(E_t, ±τ_t)], with E_t = λ_t ⊙ S_{t−1} + Σ_r β^r_t ⊙ m^r_t ⊙ (f^r_t − M_{t−1} k^r_{t−1}) k^{r⊤}_{t−1};
  (2) the read.

That is two assignments in one line plus one: three under any count. E is then a named local expression, as δ is, and the line does not grow.

- The where-list is all projections: c is a stated MLP, H is linear, and τ is the outer product of two softplus projections.
- Accepted with this repair.

### Strongest form

**What it is.** One fast-weight map M = W₀ + W + S, written by a delta rule from both seats' surprises, with the total write split by its size by a **Moreau decomposition**:
  E = clip(E, ±τ) + shrink(E, τ).
- clip(·, ±τ) is the Euclidean projection onto the box (the prox of the indicator of the ℓ∞ ball).
- shrink(·, τ) is the prox of τ‖·‖₁.
- The two sum to the identity, which is Moreau's identity for this conjugate pair.

**What this means.** Each frame is one step of test-time regression of the body on the context, with a Huber-type split: the elastic part takes the box-projected part of the update, and only the ℓ1-proximal excess becomes durable.

**Special cases.**
- τ → ∞ gives Gated DeltaNet (Yang, Kautz and Hatamizadeh, ICLR 2025), up to the static offset W₀ and with per-row rather than per-head decay.
- τ = 0 gives Gated DeltaNet with decay γ.

The clean baseline is therefore inside the candidate.

**The separation claim is correct.** In Gated DeltaNet, Mamba-2, mLSTM and GLA, the forget factor multiplies the state and depends only on the input, so the transition is linear in the state. Here forgetting depends entrywise on the state's own value, through which part of E lies beyond τ. No input-gated linear recurrence of any width reproduces a per-entry play operator exactly.

**Stability is mostly fine.** The two simultaneous delta writes give, per output row, the factor I − Σ_r β_r k_r k_r^⊤. Its eigenvalues lie in [1 − β^∘ − β^•, 1] ⊂ [−1, 1], so it is non-expansive for β ≤ 1 and unit keys (private check with nearly equal keys: minimum eigenvalue −0.999). The S part is bounded by τ. Only W needs an argument; see minor 3.

### Serious objections (2)

**S1. The yield is basis-dependent, so "forgetting by the size of an association" holds only if keys are aligned to axes.**

Clip and shrink act entrywise in the (channel × key-coordinate) basis. With dense unit keys, one rank-1 write δkᵀ spreads over all K columns, and the per-entry magnitudes are not the size of the association δ. Rotating key space (k → Rk, M → MRᵀ, which leaves every delta-rule read unchanged) changes what is plastic.

Two consequences:
- The claim "one large deviation leaves a lasting association sized by how far it went past the threshold" is true per entry, not per association.
- Training will push keys toward axis alignment only indirectly, because the ℓ1 prox favours sparse W in the coordinate basis.

**Repair (one token in a projection).** Make keys non-negative and sparse:
- k = softmax(k̃/T), or k = ReLU(k̃)/‖ReLU(k̃)‖, both named primitives.
- Columns of M then become slots of context, and entry (d, j) is the association of body channel d with context slot j.
- The yield is then per (channel, slot), which is what the text means.

This also gives EA3 a quantity that can be compared with EA2: a soft, fixed set of K slots.

**S2. Writes are per frame, so the elastic dynamics change with frame rate, and the δt-scaled decays do not compensate.**

λ and γ are exp(−Δt·rate), but the write Σ β δ kᵀ is per frame. At 30 Hz live, three writes per 100 ms push E past τ about three times as often as in training. So what becomes plastic, which is the candidate's central quantity, depends on the frame rate.

**Repair (inside the β projection).** β^r = 1 − exp(−Δt·softplus(b^r)). This is the ZOH form, and β ≤ 1 still holds. The write then becomes per second and the threshold crossing is rate-invariant to first order.

### Minor objections (4)

1. **The error uses the undecayed map.** Gated DeltaNet computes the error against the decayed state (v − α S k). EA3 uses M_{t−1}k before λ and γ act. At 100 ms with λ ≈ e^{−0.05} this is a 5 % bias in the error.
   - Repair: δ = f − (W₀ + γ⊙W_{t−1} + λ⊙S_{t−1}) k. Same line, and the exact Gated DeltaNet reduction holds at τ → ∞.
2. **τ is trained only through (λ − γ).**
   - Moving τ moves mass between S and W at the same step without changing M, so ∂L/∂τ arrives only through later steps and scales roughly as (λ − γ) × horizon. The file sees this.
   - Repair (stronger than initialisation alone): give the read different gains on the two halves, M k = W₀k + W k + (1 + g_s) S k with a learned scalar g_s, initialised at 0.
   - Then the present step's loss sees the split, and τ gets a direct gradient. It costs one parameter and no line.
3. **Boundedness of W is asserted from a private run.**
   - An argument: all writes lie in the span of the keys. Along any key direction the delta rule drives M k toward the bounded target, and |S| ≤ τ. So W k = M k − W₀k − S k is bounded on the key span when γ ≤ 1. Off the key span W is never written.
   - Repair: state this argument in §8 in place of the run, and keep γ's rate floor as the operator's configuration.
4. **Comparisons with test-time-regression layers are missing.**
   - The Moreau and proximal reading puts EA3 in the TTT, Longhorn, Titans and Mesa-layer family: a fast map is one step of an online optimiser.
   - Its distinct contribution is the ℓ1 and ℓ∞ split with separate decays. As far as I can find, none of these splits the update by size.
   - Repair: say this in §4. Add Titans with weight decay *and* an ℓ1-prox fast-weight update without the elastic half (W only, S ≡ 0, γ < 1) as an ablation. That isolates whether the *elastic* half matters, or only the sparsity.

### Originality

- **Known:** delta rule, gating, two seats, the contrast loss.
- **New:** the size split of a fast-weight write (elastic box projection plus ℓ1-prox plastic remainder, with separate learned decays and a learned, state-dependent threshold). It is small, precise and falsifiable against a baseline that is inside the candidate. This is the cleanest originality claim of the round.

---

## Special cases and joins

**1. EA1's bank and EA3's yield are the same hysteron.**
- With equal radius and initial state, play(v) + stop(v) = v. I checked this privately on a random walk.
- EA3's line (2) at λ = γ = 1, driven by increments Δv, gives S = stop(v) and W = play(v).
- So EA1's p is EA3's W for a vector input. EA1 uses the play output to set poles, while EA3 uses the stop/play split to set lifetimes.
- One deepening question for EB: whether EA1 should use the stop half as well (it would carry the recent elastic excursion, which ZOH modes already do, so probably not).

**2. EA2 and EA3 estimate the same conditional, by the two classical routes.**
- If EA3's write target is the delayed future instead of the next frame, its map is an online (delta-rule) regression of futures on moments. EA2 is a kernel (Nadaraya–Watson) regression of the same.
- EA3's read M q is linear attention over past writes. EA2's read is softmax attention over past moments.
- The pair is therefore the classical linear-attention-versus-softmax-attention trade-off: fixed cost versus exact recall of rare items.

**3. EA1 ⊂ EA3's encoder.** EA3's c_t is produced by an MLP that reads the previous k-read, so it is a recurrent vector state. EA1's eq. 2 could replace the MLP as the producer of c_t, as EA3 §9 says. But that join is four lines (EA1's three plus EA3's read, at least). I do not propose it.

### Join J1 (proposed): the map of lived futures

EA2's central idea (values are what followed) inside EA3's fixed-size, elastoplastic map. It is three equations under the strict count.

- **Notation:** M_t = W₀ + W_t + S_t ∈ ℝ^{P×K}. Y^r_{t−H} ∈ ℝ^P is the realised multi-horizon future of both people after frame t−H, in seat r's order (P = 2 × |𝓗| × F, e.g. 2 × 5 × 64 = 640). Keys are sparse, as in the S1 repair. β is in ZOH form, as in the S2 repair.

  **(1) write and yield**  [S_t; W_t] = [clip(E_t, ±τ_t); γ_t⊙W_{t−1} + E_t − clip(E_t, ±τ_t)],
     E_t = λ_t⊙S_{t−1} + Σ_r β^r_t ⊙ m^r_{t−H} ⊙ (Y^r_{t−H} − (W₀ + γ_t⊙W_{t−1} + λ_t⊙S_{t−1}) k^r_{t−H}) k^{r⊤}_{t−H}

  **(2) context**  c^r_t = MLP_θ([f^r_t; f^{r̄}_t; M_{t−1}k^r_{t−1}; text, turn, log Δt]),  [k, q, b, a_λ, a_γ, a_τ]^r_t = H c^r_t

  **(3) read**  (μ, log σ²)^r_t = M_t k^r_t 𝟏_μ + Dec_θ[M_t k^r_t; M_t q^r_t; c^r_t]

- **Why line (2) is listed.** It holds only a stated MLP and projections, so under the convention it is not an equation. It is written out because its keys must be *stored for H frames*, which is a ring buffer of K·2·H numbers (40 × 2 × 128). So J1 is three equations even if a critic counts (2).
- **What J1 does.**
  - The map is written H frames late, when the future that followed a moment is known.
  - The read M k_t is directly a forecast of both people's next four seconds, recalled from what followed similar moments: EA2's one-hop "what followed" at fixed cost.
  - The yield decides which of those learned contingencies are durable by their size, not their age.
- **What J1 loses against EA2:** exact recall of a single rare moment, and branches kept apart. The decoder's Gaussian is unimodal, but it can be a mixture head if wanted, without a new line.
- **What J1 keeps from EA3:** constant memory, the Gated DeltaNet ablation inside it, and the two-seat write.
- **Training data and objective:** unchanged from EA3. The masked multi-horizon NLL of both people on the Seamless train split, plus the shifted-partner contrast.
- **Parameters:** about 0.65 M at P = 640 and K = 128. W₀ grows to 82 k.
- **The decisive comparison is three-way at equal bytes of state:** J1, EA3 (next-frame target) and EA2. It shows which estimator of E[future | moment] suits this data.

---

## Picks

**Most promising: EA3**, deepened as J1.
- It is the shortest honest candidate once the stacked line is merged.
- The best baseline (Gated DeltaNet) is its own special case, so its single new idea is cleanly testable.
- Its cost is constant over months of living.
- Its new mechanism has an exact mathematical identity (Moreau decomposition) that ties it to test-time regression.

**Boldest: EA2.**
- It is the only candidate whose memory grows, whose values are lived futures, and whose recall can be traced to the slots behind it.
- It is the only one that escapes the fixed-state recall bound.
- Its risks (collapse, stale keys, eviction) are mathematical, and the repairs above shorten rather than lengthen it.

EA1 is sound once S1–S3 are repaired, but its distinctive part (a bank that sets the poles) is the least directly testable of the three new ideas.

## Slots for round EB (deepening; up to 6 designers and 3 critics)

| Slot | Designer task | Must keep |
|---|---|---|
| EB1 | **EA3 deepened.** Write and yield merged into one line (strict count 3). Sparse non-negative keys (yield per channel and slot). ZOH β. Error against the decayed map. The split read gain g_s for a direct gradient to τ. The boundedness argument for W in place of the private run. The ablation set: Gated DeltaNet at τ → ∞ and τ = 0, and ℓ1-prox only with S ≡ 0. | ≤ 3 equations; Seamless objective of EA3 |
| EB2 | **J1, the map of lived futures** (above). Choice of H and of the horizon bins. The key ring buffer. Whether the delayed write and an immediate next-frame write share the map (one line, two targets). A mixture decoder head. | ≤ 3; constant state |
| EB3 | **EA2 deepened.** Slots store raw u, with keys recomputed by projection (no stale keys, shorter eq. 3). Monotone log-mass with use only on the recovering trace (no collapse). Eviction by maximal achievable logit. Bounded precisions. δt-scaled births and use. Key/value alignment fixed. Comparison with RAFT and the Forgetting Transformer. | ≤ 3; growing store |
| EB4 | **EA1 deepened.** Coupling scaled by receiving damping with bounded row sums (∞-norm contraction of the pair). Normalised input gain. A bank that is truly silent (D_θ reads z only), with a Prandtl–Ishlinskii radius grid. A δt-aware horizon. sLSTM and KalmanNet comparisons. | ≤ 3; fixed vector |
| EB5 | **Training form for non-scannable recurrences** (all three are sequential). A chunkwise form in which the nonlinearity (yield, bank, eviction) is applied at chunk boundaries and the operation inside a chunk is the scannable linear case. The equations must be unchanged in the limit of chunk length 1. State exactly what the chunked version cannot represent. | must not add an equation; a training form, not a new operation |
| EB6 | **Separation propositions with proofs** (mathematics, no simulation). Three statements. (a) No input-gated linear recurrence of finite width realises a per-entry play operator (EA1, EA3). (b) A fixed-size state cannot recall the future after a rare moment beyond its capacity, while EA2 can (Zoology-style). (c) J1 and EA2 are the linear-kernel and softmax-kernel estimators of one conditional, with the bias–variance trade-off stated for scarce data. Each proposition is phrased as a statistic computable on Seamless for the later trained comparison. | proofs only; no new candidate |

**Critics for EB:**
- **CCEB1:** mathematics and depth. Is each revision shorter or longer? Re-derive stability.
- **CCEB2:** trainability and implementability.
- **CCEB3:** goal and principles: learned versus derived, unnamed, Principle 3 through the seats.

Each critic reviews EB1–EB4, and EB6 for correctness. EB5 is reviewed by CCEB2 at least.

## Sources read for this critique

- [KalmanNet (Revach et al., IEEE TSP 2022; arXiv 2107.10043)](https://arxiv.org/abs/2107.10043)
- [Retrieval Augmented Time Series Forecasting, RAFT (Han et al., ICML 2025)](https://proceedings.mlr.press/v267/han25d.html)
- [Forgetting Transformer: softmax attention with a forget gate (Lin et al., ICLR 2025)](https://arxiv.org/abs/2503.02130)

The following are cited from prior knowledge of the originals, with forms checked against the candidates' equations:
- Gated DeltaNet (Yang, Kautz and Hatamizadeh, ICLR 2025);
- LRU (Orvieto et al. 2023);
- xLSTM (Beck et al. 2024);
- Zoology (Arora et al. 2023);
- Titans (Behrouz et al. 2025);
- DNC (Graves et al. 2016).
