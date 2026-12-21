# Critic CCEB1, round EB: mathematics and depth

Critic CCEB1, 2026-12-21. Reviews EB1–EB6 against 00-brief.md (EB; Rules for a design; Critique), the operator decision of 2026-12-21 (at most three equations; learned, not derived; trained end to end on Seamless Interaction), the EA parents and the three EA critiques. My angle: I re-derive each equation (shapes, well-definedness, stability, what each term can represent), I compare expressivity with attention, SSMs (S4, Mamba), linear attention and fast weights (DeltaNet, Gated DeltaNet), gated cells (LSTM, GRU) and memory networks (NTM, DNC), and I judge originality. Small private algebra checks are in /tmp/claude-0/CCEB1/ (chk.py, chk2.py). They are not evidence. Where I cite one, it only confirms a line of algebra that the text also derives.

Counting convention (the same as CCEA1's): one linear map followed by one named primitive is a projection, not an equation, as Q = XW_Q is in attention. A stated MLP, a stated convolution, a ring buffer used as attention uses its KV cache, and topk are primitives. A recurrence, a selection that changes state, or a set operation is an equation. A line that assigns two state variables counts twice.

## Summary

| | Count (first check) | Against its EA parent | Serious | Minor | Out? |
|---|---|---|---|---|---|
| EB1 elastoplastic map, exact | **3, strict** (M, S, read) | **Shorter by count** (4 assignments → 3; clip + shrink → clip). The same length in symbols. The where-list is longer (β has four factors; κ added) | 2 | 4 | no |
| EB2 store of lived futures, recomputed | **3, at the edge** (lines 1–3 each carry a second named clause: r, Δ, L̄) | **Longer**: (1)+(3) about 32 % longer by the designer's own count, all of it in (1) | 2 | 4 | no |
| EB3 map of lived futures | **3, strict** (M, S, read; M̄ is a named sub-expression) | **Shorter** than EA3 (4 → 3 assignments). Line (1) is longer than EA3's (delayed-key matrix). Shorter than EA2 | 2 | 4 | no |
| EB4 store and map joined by replay | **3, strict** (o, 𝓜, W) | **Shorter than either parent** as a join (EA2's h recurrence and EA3's yield both gone). The where-list is the longest of the round | 2 | 4 | no |
| EB5 two-seat SSM with plastic surprise map | **3** (each line carries inline gate definitions, accepted as projections) | **Longer** by about a quarter (designer's count, 234 against 187 characters); lines (2) and (3) shorter, (1) longer | 2 | 3 | no |
| EB6 harness and handles | exempt | — | 1 | 3 | — |

- **Most promising: EB3**, with EB1 as its exact special case (§7.1). It is strictly three lines, fixed size, nests Gated DeltaNet exactly, and its read *is* a two-person forecast to 60 s.
- **Boldest: EB4.** A slow matrix state written inside the forward pass by content-addressed replay of exact episodes, read in one softmax with them.
- **New identities found in this review** (each checked privately; not evidence):
  - **EB1's line (2) and EB3's line (2) are the same line** up to a rescaling of the threshold: (1 − ζ)·clip(E, ±τ) = clip((1 − ζ)E, ±(1 − ζ)τ). So EB1 = EB3 with one bin, a one-frame delay, and only the self rows.
  - **EB2's read is exactly masked softmax attention.** Its coverage-normalised value r(P⊙Y) ⊘ rP is, per bin, softmax restricted to the records whose bin is lived. Its Mahalanobis logit is a dot product of (3d_k + 3)-wide query and key features. So it can be trained by a FlashAttention-type kernel, and line (1) gets shorter, not longer.
  - **EB3's delayed write is EB4's replay with a fixed, content-free replay distribution**: replay of the moment whose bin h has just closed, with weight 1, at its own key. EB3 and EB4 sit on one axis: what chooses which past moment writes the map.
  - **EB5's slow rows cannot learn within a session.** Its write gain is tied to its retention (1 − Γ): at 1 h retention the gain is 2.8·10⁻⁵ per frame.
- **Training on the home desktop:** EB3 (with EB1 as its n_H = 1 arm), EB5 (with the gain repair), and EB2 in its attention form. EB4 goes to EC for deepening.
- **EC slots:** three deepening slots (a three-line join of EB3 and EB4; EB2 shortened; EB5 repaired with anticipation) and three new-field slots (continuous-time mutually exciting point processes; two-tower dialogue language modelling; second-order (Bayesian) fast weights from adaptive filtering). Details in §9.

---

## EB1: the elastoplastic map, made exact

### Equation count, and longer or shorter

**Three, strict.** (1) assigns M, (2) assigns S, (3) is the read. M̄, δ and U are named sub-expressions written inside (1). The plastic part P = M − W₀ − S is implied. I re-derived it: P_t = γP + κE + shrink((1 − κ)E, τ) with E = λS + U (confirmed privately to 4·10⁻¹⁶).

**Against EA3:** shorter by count (four assignments become three; two nonlinearities become one). About the same length in symbols. The where-list grew: β is now the product of a ZOH gain, a seat softmax, a write factor and a bounded-influence factor, and κ is new. Each is still a composition of named primitives, as Mamba's Δ is. I accept it, but the where-list is where future growth would hide, and EC critics should count its lines too.

### Strongest form

A fast-weight map trained as one step of online regression of the body on the context per frame, whose **decay is chosen entry by entry by a play operator of that entry's own write history**. This is the precise reading of (1)–(2): line (1) never sees τ or κ; M_t − W₀ = γP + λS + U, so the yield only decides which entries forget at λ and which at γ. Gated DeltaNet's transition is linear in the state with an input-chosen decay. EB1's decay is a nonlinear, hysteretic function of the state itself. No input-gated linear recurrence of any width reproduces it, and two of them (τ → ∞; τ = 0) are inside it.

What I confirmed:
- **The basis argument is right.** An orthogonal matrix with non-negative entries is a permutation, so with unit keys in the non-negative orthant the only symmetries are slot permutations, under which clip with τ = (channel factor)(slot factor)ᵀ is equivariant. Entry (d, j) is an association.
- **No reflection.** Per row, I − Σ_r β^r m^r k^r k^{r⊤} has eigenvalues in [1 − Σβ, 1] ⊂ (0, 1] when Σ_r β^r < 1 and ‖k‖ = 1.
- **The partial-projection identity** ‖w′‖² − ‖w‖² = B(y − a)((2 − B)a + By) is right (checked), and so is the conclusion: once |a| ≥ F ≥ |y|, a write along k cannot grow the row. Inside the target range the growth is at most 4BF², not 8BF²; the file's bound is loose but valid.
- **ZOH write gain.** For one seat the rank-1 step with β = 1 − e^{−rΔt} is the exact solution of dM/dt = r(f − Mk)kᵀ over Δt with k, f held. Correct.
- **Chunkwise form.** Per row the pair (P, S) without clip is linear time-varying, with 2 × 2 blocks that commute with the key side because the rates are per row and broadcast over slots. This is why the rates had to be per channel only. Correct, and well chosen. The Huber factor min(1, c_δ/|δ|) in β is state-dependent, so within a chunk it must read the chunk-start δ; the file says so.

### Serious objections

**S1. Nothing makes the elastic part fast and the plastic part slow.** λ and γ come from independent heads. If training sets rate_λ < rate_γ in some channel, the "elastic" part outlives the "plastic" part there, the semantics of the split invert, and the ablation readings (a)–(c) become uninterpretable channel by channel. This is an identifiability gap, not a stability one.
- **Repair (in the where-list, no new line):** rate_λ = rate_γ + softplus(a_λ). Then λ ≤ γ always, and λ = γ is the boundary where the split stops mattering. The same repair applies to EB3.

**S2. The yield measures key concentration as much as surprise size.** U = Σ β δ kᵀ with a unit-norm key spreads one write over the active slots: the (d, j) entry receives βδ k_j. With a diffuse key (k_j ≈ 1/√K_active) a large surprise lands as many small entries, none of which crosses τ. So "this was large enough to last" depends on how many slots the encoder happened to activate. ReLU + L2 normalisation does not make keys sparse (about half the coordinates are positive at initialisation), so this is the default regime, not a corner. The file calls the keys "sparse" but nothing enforces it.
- **Repair A (one primitive):** keys and queries by **sparsemax** (Martins and Astudillo 2016) or a top-k softmax. Both give exact zeros on the simplex, keep ‖k‖₂ ≤ 1 (so the eigenvalue bound holds), and keep the basis argument (linear maps preserving the simplex are permutations). Sparsity is then a property of the primitive.
- **Repair B (capacity, no new line):** with exact top-k keys the write and read cost O(D·k), not O(D·K). So K can be large (1,024 or more) at the cost of K = 128 today. This is the product-key-memory trick (Lample et al. 2019) inside a fast-weight map. It also answers my minor 4.
- **Log** the key entropy against the saturated share (the file already logs both); a strong correlation means the split is reading the encoder, not the moment.

### Minor objections

1. **The where-list's β line is now four factors.** Fine under the convention, but write it once with names (gain, share, factor, bound) so EC can see whether it grows.
2. **Two bottlenecks.** The VIB sits inside eq. (3), and EB6's harness adds its own VIB on the read vector. Under the common loss, use EB6's only and drop the inner one, or the entrant pays twice.
3. **The map forecasts only the next frame.** Line (1)'s target is f_t against k_{t−1}; every longer horizon comes from the decoder. This is exactly what EB3 repairs; see §7.1.
4. **Capacity is K contexts.** Non-negative keys cannot superpose: two contexts are separated only by disjoint support, so at most K contexts are held without interference (dense keys hold K orthogonal ones too, but also many near-orthogonal ones). At K = 128 this is a small table for a life. Repair B of S2 covers it.

### Expressivity and originality

- **Gated DeltaNet** (Yang, Kautz and Hatamizadeh, ICLR 2025): S_t = α_t S_{t−1}(I − β_t k_t k_tᵀ) + β_t v_t k_tᵀ. EB1 at τ → ∞, κ = 0 is this, in its order (decay, then error against the decayed state), with a per-row α and two keys per step. Exact.
- **TTT, Titans, Longhorn, Mesa:** EB1's per-frame step is one online-regression step, and (2) is a Moreau split of it (box projection elastic, ℓ1-prox plastic). I know of no published layer that splits a fast-weight update by size into parts with separate lifetimes.
- **LSTM, GRU:** a forget gate that reads the state can show hysteresis per unit, but holds O(C) numbers and binds no context to an outcome.
- **NTM, DNC, Kanerva's SDM:** non-negative sparse keys are content addressing without heads; SDM's hard locations resemble ReLU keys. None has a size-dependent lifetime.
- **Originality:** the size-split fast weight, now basis-defined, rate-free and with a consolidation transfer, is new as far as I can find. Everything else is known, as the file says.

---

## EB2: the store of lived futures, made trainable

### Equation count, and longer or shorter

**Three, at the edge.** Each display line carries a second named clause: r in (1), Δ in (2), L̄ in (3). r is attention's softmax given a name; Δ is a projection; L̄ is a sub-expression of the logit. The record re-encoding, the age mask P and the eviction ranking sit in the where-list. I accept three.

**Against EA2: longer**, and the designer says so: (1)+(3) are about 32 % longer by symbol count, all of it in (1), because the read is written as three matrix products, the log-mass in closed form, and the value renormalised by coverage. This is the one design of the round whose equations grew. My repair S1 below shortens (1) below EA2's.

### Strongest form

A Nadaraya–Watson read of recorded two-person futures to 51 s, with a learned per-record Mahalanobis bandwidth, a per-record prior mass that can only fall, a per-record hazard on clock time, a bounded use term, and keys recomputed from raw records under the current weights, so every read trains the key metric at any age. What I confirmed:
- **The expansion** −½Σ_c π_c λ_jc (q_c − k_jc)² = −½[(π⊙q⊙q)Λᵀ − 2(π⊙q)(Λ⊙K)ᵀ + π(Λ⊙K⊙K)ᵀ] is right (checked).
- **The reduction to attention has the right sign now:** with π_c λ_jc = 1/√d_k, the bias must be **+**½‖k_j‖²/√d_k (checked).
- **The eviction bound is right:** the logit is at most L̄_j (mass non-increasing, use below c̄, match ≤ 0), and dropping a set of records changes the read by exactly its total weight in total variation, which is at most Σ e^{L̄_j}/Z_t.

### Serious objections

**S1. The read is exactly masked softmax attention, and the file does not use it; this costs both length and speed.** Two identities (checked privately):
- **Value.** r(P⊙Y)_c ⊘ (rP)_c = Σ_{j: P_jc = 1} e^{l_j} Y_jc / Σ_{j: P_jc = 1} e^{l_j}. The Z cancels. So, per bin h and presence group, the read is softmax attention restricted to the records whose bin is lived. The coverage rP = exp(LSE_masked − LSE_all), which a FlashAttention kernel returns.
- **Logit.** Every term is a dot product of a query feature and a key feature: q̃ = [π⊙q⊙q; π⊙q; π; T_t; 1] and k̃_j = [−½λ_j; λ_j⊙k_j; −½λ_j⊙k_j⊙k_j; −κ_j; log σ(g_j) + log w_j + κ_j T_j + ½Σ log λ_j] (width 3d_k + 2). Only the use term c̄ tanh(c_j(t)/c̄) changes with t per key and breaks this.

So EB2 without the use trace **is** a one-layer causal Transformer whose keys are a quadratic feature map, with an ALiBi-like per-key slope on clock time (Press et al. 2022; and the Forgetting Transformer's decay, put on the key side) and with per-bin causal offsets (bin h of record j becomes visible at T_j + b_h).
- **Repair (shortens (1) and (3)):** write (1) as m^s_t = W^s_v [softmax_{P_h}(q̃^s_t K̃ᵀ) Y_h ; exp(LSE_{P_h} − LSE)]_{h}, and drop the use trace c, or hold it constant within a training chunk. Line (3) is then an append (and, live, a top-N by L̄), the KV-cache convention. Train with a masked FlashAttention kernel over the whole session: 9 bins × the session's length, the same as EB6's whole-session Transformer baseline, instead of the 8–15 h per epoch the file estimates.
- **What is lost:** the use term's ±2 nats. The file's own ablation (β = 0, κ = 0) already tests it; run it first.

**S2. The precision normaliser, not the use term, is now the large bias, and it has no floor.** ½Σ_c log λ_jc ranges from −∞ to ½·32·ln 10 ≈ 36.8 nats. As a Gaussian log-density this is proper, but two failure modes follow. (a) Records pushed to λ → 0 in any coordinate get logit → −∞ and are dead for every query, with no gradient back (dead slots, the store's analogue of dead codebook entries). (b) Sharp records win every query that lands close, so the read entropy collapses on frequent contexts. The file's "every slot's logit is bounded above" is true but the bound is 36.8 + 2 + log(w/0.1) nats, not small.
- **Repair:** λ = λ_min + (λ̄ − λ_min)σ(·) with λ_min > 0 (e.g. 0.1), and the same for π. Report the read entropy per frame and the share of records never in any top-64 (EB6's collapse detector). Both stay inside (1).

### Minor objections

1. **Prior records with T = −∞ and κ = 0** produce ∞·0 in the age term. Set a_j = 0 for prior records.
2. **The bound |c| ≤ β̄/ρ_j** is 2β̄/ρ_j with two seats reading. Harmless under tanh.
3. **Stored h_j is a state computed by the old θ**, then used as data. "Keys never stale" holds for the projection, not for h_j. The file bounds the drift (~36 optimiser steps per stream) and says so; keep the claim at that strength.
4. **The 1e-6 clamp on coverage** lets a record with a sliver of lived future dominate a coordinate early. The masked-attention form of S1 removes this: an unlived bin is simply not in that bin's softmax.

### Expressivity and originality

- With S1, EB2 is a one-layer Transformer with a structured feature map, future values, per-key time decay and per-bin causal offsets. It escapes the fixed-state recall bound (Arora et al. 2023, "Zoology"), as the file argues. It is not more expressive than a full-session Transformer.
- Its real separation from the general baseline is one-hop "what followed" with values to 51 s, a learned survival per record, and the two-seat reading with a learned 2×2 seat map. RAFT (Han et al. 2025) and the Forgetting Transformer (Lin et al. 2025) are the nearest; the file cites both.
- Originality is moderate: each part is known; the combination, on two people, is not.

---

## EB3: the map of lived futures

### Equation count, and longer or shorter

**Three, strict.** M̄ is a named sub-expression written after a comma in line (1); U is reused in (2). No line assigns two states. **Against EA3:** four assignments become three. Line (1) is longer than EA3's because of the delayed-key matrix and the diag form. **Against EA2:** shorter. It is the only design of the round that is shorter than both of its parents by count.

I re-derived the identity behind (1)–(2): with W = M − W₀ − S, W ← γW + shrink(E, τ) + ζ·clip(E, ±τ), E = λS + U (checked to 7·10⁻¹⁶).

### Strongest form

A Gated DeltaNet whose rows are two people's futures in seven horizon bins to 60 s, **written late**: each row block is regressed against the key of the moment whose bin has just closed, so the map is Monte-Carlo successor features of both people, written in the forward pass. Retention is split per entry by EA3's yield with a learned leak. Read with the present key, M k **is** the multi-horizon forecast; the decoder only refines it.

What I confirmed:
- **Per-row delta rules.** In the delta rule row p's update depends only on row p, so using a different key per row block is well defined: each row is its own LMS filter. Per row, I − Σ_r β^r_p k^r_p k^{r⊤}_p has eigenvalues in [1 − Σβ, 1] ⊂ [0, 1], because simplex keys have ‖k‖₂ ≤ 1 and the seat softmax gives Σβ ≤ 1.
- **The regressogram reading** (one-hot keys, β = 1/n_j: column j is the running mean of the futures after moments in slot j) is right, and with soft keys it is LMS on a positive learned feature map, i.e. linear attention with kernel ⟨k_τ, k_t⟩ under per-entry survival.
- **EB1 is the special case** n_H = 1, delay of one frame, self rows only (see §7.1; the line-(2) forms agree up to τ_EB1 = (1 − ζ)τ_EB3, checked exactly).

### Serious objections

**S1. The "fixed cost" includes a 60-s window of contexts that is larger than the map, and the novelty claim against DeltaNet uses the very cost EB3 pays.** The ring holds 600 × 2 × 256 = 307,200 numbers; the map is 116,480. The file argues that a standard layer "must carry the key in state for 30 s, which costs K numbers per frame of delay"; EB3 carries 256 per frame of delay. Mathematically, EB3 is a Gated DeltaNet whose key stream passes through a fixed delay line (a stated causal shift, one per row block) plus the yield. The delayed write is new as a layer design, but it is not free.
- **Repair A (state 4× smaller, no new line):** store the keys' pre-activations W_k c (64 per seat per frame) in the ring instead of c, and recompute only the softmax with the current temperature. W_k is then trained only through present reads. Every frame becomes a delay tap later, so the ring must hold every frame either way; storing 64 numbers per frame instead of 256 is the saving.
- **Repair B (no ring, an arm):** replace exact delays by one exponential key trace per bin, ē^h_t = ρ_h ē^h_{t−1} + (1 − ρ_h) k_t (a linear recurrence, 7 × 64 numbers per seat), and write the present frame against it. This is the backward view (eligibility traces, TD(λ)); the target becomes an exponentially weighted future and the read becomes multi-scale successor features (Momennejad and Howard 2018). It is not exact: the error is no longer per moment. The file's `long_reach` already opens this door; make it the "no ring" arm so the price of exact delays is measured.

**S2. Gradient to the key encoder comes only from the present read.** The ring holds detached contexts, so MLP_θ receives no gradient from any delayed write; only W_k and T do. The delayed write is the operation's main claim, and the network that chooses which slot a moment lands in is not trained by it.
- **Repair:** keep ring entries attached within the chunk (chunks are 1,200 frames, delays at most 600, so at least half of every chunk's delayed writes use attached contexts), and detach only entries from earlier chunks, as EB2 does for records. Store the mean of c, not a reparametrised sample, so keys recomputed later are deterministic.

### Minor objections

1. **The far rows are written about 450 times per moment-neighbourhood.** The 15–60-s box means of consecutive moments overlap by over 99 %, so the far rows receive highly autocorrelated targets every frame. With per-row-group gains this is learnable (the gain for far rows can shrink), but initialise β per row group by 1/bin width, or far rows converge in seconds to the last minute's mean and their yield fires on the first few writes only.
2. **λ ≤ γ is not enforced** (EB1 S1). Same repair.
3. **One-shot strength.** "Up to the whole error when β k_j → 1" requires a one-hot key; with simplex keys of temperature 1, single moments move a slot by a fraction. That is the bias–variance bet the file states; say it in the comparison row.
4. **The read's log-variance is only the decoder's.** The map holds no per-entry uncertainty, so the spread of what followed is invisible to the state. That is the second-order slot I propose for EC (§9).

### Expressivity and originality

- Nests Gated DeltaNet (τ → ∞, ζ = 0, decay λ; τ = 0, decay γ) with delayed future values; nests EB1.
- Against successor representations (Dayan 1993; Barreto et al. 2017): SR is a slow parametric map learned by TD; here a fast weight written by Monte-Carlo targets in the forward pass. That is a real difference.
- Against DNC's temporal links: "what followed" without an N × N link matrix.
- Cannot recall one rare moment exactly and cannot keep branches apart inside a slot (Zoology bound). The file says so.
- **Originality: the highest of the round together with EB4.** Delayed per-row keys in a fast-weight write, joined to the size split.

---

## EB4: a complementary pair, a store and a map joined by learned replay

### Equation count, and longer or shorter

**Three, strict:** o (read), 𝓜 (store), W (map). Standing min(0, w_b·z − age·κ) is a closed form of stored scalars, inline in (1). **Shorter than either parent as a join:** EA2's present-state recurrence and bias recurrence are gone, and EA3's elastic half and yield are gone. The where-list is the longest of the round (replay weights, addresses, standing, transfer gain, moment code); none is an equation, but EC critics should watch it.

### Strongest form

Complementary learning systems inside one forward pass. Exact episodes (pointers into the recorded stream, values = recorded two-person futures to 30 s) and K consolidated columns (values written by a delta rule) compete in one softmax. A third query, from her own context, replays R episodes by content and standing, and their futures are written into the map at the episode's soft address a_j. Live, with θ frozen, consolidation still happens.

What I confirmed:
- **Eq. (3) per row** is w ← γ(I − ηS)w + ηΣ_j ρ_j m_jp(Y_jp − w₀·a_j)a_j with S = Σρ_j m_jp a_j a_jᵀ; λ_max(S) ≤ 1 (simplex a_j, ρ summing to 1), so I − ηS has eigenvalues in [0, 1] for η ≤ 1 (checked: [0.86, 1.00] on a random case). The bound ‖w‖ ≤ η(B + ‖w₀‖)/(1 − γ) follows.
- **The map is a running solution of a weighted least-squares problem over the store.** With γ → 1 and small η, (3) is stochastic gradient descent on Σ_j ρ̄_j ‖m_j ⊙ (Y_j − (W₀ + W)a_j)‖², where ρ̄ is the long-run replay distribution. So **W converges to the ρ̄-weighted regression of lived futures on addresses**: the replay query decides which slice of her life the map summarises. This is the cleanest statement of what the operation learns, and the file should give it.
- **Ranking by b is the exact maximal logit at time t** (cosine ≤ 1, s_q common).

### Serious objections

**S1. The read mixes values that are not commensurate.** Episode values are m⊙Y with zeros on unlived or absent coordinates; column values are full vectors. The sum Σ_i r_i V_i is therefore biased toward zero wherever recent episodes take weight, and the decoder must learn a division by the coverage channel. EB2 met the same problem and renormalised.
- **Repair (inside (1)):** o = [Σ_i r_i V^Y_i ⊘ Σ_i r_i V^m_i ; Σ_i r_i V^m_i], with V^m = 1 for columns. By the identity under EB2 S1, this is the masked softmax over the items whose coordinate is known, and it makes "the map fills what the episodes do not yet know" exact: an unlived bin of a recent episode simply leaves that coordinate to the columns and older episodes.

**S2. Standing can rise after eviction is decided.** log(1 + R_j) enters w_b·z with a learned sign. If that weight is positive, b_j rises with replay, so "top^b drops exactly the slots no query can lift above the kept ones" holds only at time t, not for all later times; a slot evicted now might have outranked a kept one after one more replay. And recomputed e_j moves b_j whenever θ changes (training only).
- **Repair:** state the claim at time t (as EB2 states L̄ under fixed θ), or bound the replay term's weight ≤ 0 in standing (replay may only shorten an episode's life once the map has it) and leave the positive direction to a configuration. The data then decide only the sign the configuration allows; I prefer stating the claim at time t and leaving the sign learned.

### Minor objections

1. **The column standing min(0, β_k)** and the episode standing share one scale; with N = 4096 episodes and top-64 truncation the column share of the read depends on how many episodes match. Log it per frame (the file lists "the read's mass on episodes versus columns"); it is the most informative read of this operation.
2. **Replay softmax over top-R** passes gradient only to the R selected episodes; the selection itself is not differentiated (a straight top-k). State it; a Gumbel top-k in training is the standard repair if W_ρ does not learn.
3. **No yield.** EA3's distinctive idea is not in the join; the map alone is a Gated DeltaNet written by replay. The file says so. The three-line join in §7.2 restores it.
4. **Store dropout and capacity sampling** are training devices, not equations, and they are what makes transfer learnable at all (otherwise the store answers everything the map knows). Keep them in EB6's harness as candidate extras, logged separately.

### Expressivity and originality

- **Against Gated DeltaNet, TTT, Titans:** these write each item once, at its time, in stream order. EB4 writes items any number of times, at any later time, chosen by content: interleaved learning (McClelland, McNaughton and O'Reilly 1995). No fixed-size recurrence of the stream can re-present an item its state has lost. This is a true separation.
- **Against Compressive Transformer and Infini-attention:** transfer there is at eviction, in eviction order, by a fixed compression or delta write; reads are mixed by a scalar gate. Here transfer is by learned content-addressed replay, and both reads share one softmax.
- **Against persistent-memory attention** (Sukhbaatar et al. 2019, cited from prior knowledge): their learned memory tokens are constant after training; here the column values are a state.
- **Against CLS models, MbPA, MERLIN:** the slow learner there is θ, trained by an outer optimiser; here it is a state written by the forward pass.
- **Originality: the boldest of the round.**

---

## EB5: the two-seat SSM with a plastic surprise map

### Equation count, and longer or shorter

**Three.** Each line carries inline definitions (r in (1); a and Δ in (2); Γ and k in (3)); each is a projection through a named primitive, as Ā = exp(ΔA) is in Mamba. **Against EA1: longer by about a quarter** (the designer's own character count), with (2) and (3) shorter and (1) longer. One function kind fewer: no clip, no straight-through estimator.

### Strongest form

A learned, robust, extended-Kalman-shaped filter in two weight-tied seats with a content-addressed memory of surprise feeding its drive. Line (1)'s weight is exactly the **score function of a Student-t likelihood**: d/dr [(ν + 1)/2 · log(1 + r²/ν)] = (ν + 1)r/(ν + r²), bounded by (ν + 1)/(2√ν) (checked). So e is the gradient of a robust likelihood of the other person's next frame, and W ← W + (P e)kᵀ is a learned-preconditioned robust gradient step whose memory feeds the dynamics, never the display.

What I confirmed:
- **The ∞-norm contraction is right.** Row sums of the stacked two-seat transition are at most |a_i| + (1 − |a_i|)c_C < 1 for every gate value (checked: 0.956 on a random case at c_C = 0.9). The ball of radius D/(1 − c_C) is invariant. Correction to the file: in the ∞-norm there is no transient growth at all; "transient non-normal growth" applies only in the 2-norm.
- **W is bounded** as a convex combination of its past and a bounded write (e bounded by the t-score, k by LayerNorm), so D is finite and the ball is finite.

### Serious objections

**S1. The write gain is tied to the retention, so slow rows cannot learn within a conversation.** W_t = Γ⊙W + (1 − Γ)⊙(Pμe)kᵀ is an exponential moving average: the gain per frame is 1 − Γ = 1 − e^{−δt/T}. With retention initialised log-spaced from 10 s to 1 h, the gain is 1·10⁻² at 10 s, 1.7·10⁻³ at 1 min, 1.7·10⁻⁴ at 10 min and **2.8·10⁻⁵ at 1 h** per 100-ms frame (computed privately). A row that keeps for an hour needs about an hour of consistent surprise to reach 63 % of it. So rows that could carry "this partner" across interactions cannot acquire it within one; rows that acquire it within seconds forget it within seconds. This is the stability–plasticity coupling EA3's yield and EB1's separate β were built to escape.

A second consequence: once W's recall removes a regularity, e → 0 and the EMA pulls W back toward 0, so a scalar regularity s settles at w = ps/(1 + pg) with residual s/(1 + pg) (g the loop gain). The memory is a leaky proportional controller with a persistent residual, not an integrator.
- **Repair (same line, one more projection):** separate the gain from the retention, W_t = Γ⊙W + η⊙(Pμe)kᵀ with η = 1 − e^{−δt·softplus(W_η[LN z; c] + b_η)} in ZOH form. With Γ → 1 this is an integrator (zero steady-state residual). Boundedness then needs Γ < 1: keep ε_W > 0 in training (e.g. 1/day; ‖W‖ ≤ η‖Pek‖/(1 − Γ_max)) and leave ε_W = 0 to the operator's configuration live, as now. The equation count is unchanged.

**S2. One-frame misalignment makes W recall the present, not the next, surprise** (the file's own objection 3, which I rate serious). The key k_t = LN(W_k z_{t−1}) is paired with e_t at write time; at read time W_{t−1}k_t enters z_t, i.e. it recalls the surprise expected *at frame t*, which already enters the same z_t through B e_t. G at t + 1 then sees W's anticipation of a frame that has passed. W's useful anticipation exists only to the extent that slow modes carry it forward.
- **Repair (no new line):** the file's one-frame key register, generalised: write P e_t with k_{t−d} for a small set of delays d (a ring of keys, as EB3), read with k_t. With d = 1 this is the file's repair; with d ∈ {1, 5, 20} it is EB3's delayed key in EB5's memory, and W then recalls surprises 0.1, 0.5 and 2 s ahead.

### Minor objections

1. **Closest kin missing:** Ba, Hinton, Mnih, Leibo and Ionescu (2016), "Using fast weights to attend to the recent past": A(t) = λA(t − 1) + ηh(t)h(t)ᵀ feeding the hidden state's inner loop. EB5's W is a hetero-associative (value = surprise) version that feeds the drive of an SSM. Cite it, and gated linear attention (Yang et al. 2024) for the write form; EB5's decay is per value row, GLA's per key column.
2. **Dense LayerNorm keys** have cross-talk k_τ·k_t of either sign up to ±64; recall is an average over all past writes with signed weights. A positive feature map (softmax or sparsemax over d_k, as EB3) would make W k a weighted mean of past surprises. Worth an arm.
3. **"Exact origin split given the gates"** is right (line (2) is linear in its drives given Δ, Γ, k); but k depends on z, which depends on the drives, so the split is exact only conditionally on the realised k sequence too. The file's wording covers it; keep it.

### Expressivity and originality

- Line (2) with W = 0, C = 0, Δ fixed is LRU's normalised diagonal form (Orvieto et al. 2023). The scannable arm is Mamba-like.
- W is a gated fast-weight matrix in the GLA write form, read only by the drive. Against DeltaNet: the error is the world model's, not the memory's own recall; that is the design's real difference, and S1's integrator repair is what makes it pay.
- Against KalmanNet (Revach et al. 2022): KalmanNet learns a gain but keeps no lasting association; EB5's W makes the effective response to a moment depend on her history.
- **Originality: moderate.** The robust score as the only evidence, the stable coupled pair, and a silent content-addressed surprise memory are each known in pieces; their combination is not.

---

## EB6: the shared objective and harness (exempt from the three-equation rule)

I check only the mathematics.

- **Targets from prefix sums.** y(t, τ) over frames (t + τ/2, t + τ], computed as (P_y[b] − P_y[a])/(P_m[b] − P_m[a]) with a = k + ⌈n/2⌉, b = k + n, and the n = 1 special case a = k. Correct.
- **Free bits** max(λ_fb, KL) per dimension; standard (Kingma et al. 2016), zero gradient below the floor by design. Correct.
- **Decision rule** (beat one's own nesting baseline on 2–30 s at k ≥ 2, by twice the seed SD and the bootstrap half-width). Sound.

**Serious objection (fairness of the bottleneck for map designs).** The common loss reads every entrant through W_z into a 64-d code under a KL. For EB3 the state's read M k is already a 910-d multi-horizon forecast in target coordinates; for EB1 the linear read M k is added to the mean. Squeezing that through a 64-d code under a KL makes the map designs pay nats for carrying exactly what the operation is meant to carry, while a GRU's h pays the same for an unstructured vector. The comparison is equal in form but not in what it penalises.
- **Repair:** give every entrant the same additional path: a linear map from r to the decoder's mean in target coordinates (initialised at 0, shared form, entrant-specific weights inside the ±10 % budget), outside the KL. For EB1 and EB3 it is the identity on M k at the matching horizon; for the GRU and Mamba-2 it is a learned linear read. Report L_pred with and without it.

**Minor objections.**
1. **R2-code relevance drops the normaliser.** rel_j = −½Σ_d (μ_t − μ_j)²/(σ²_t + σ²_j) without −½Σ_d log(σ²_t + σ²_j) favours lines said at uncertain moments (broad codes always score higher). Repair: use the full log expected-likelihood kernel (the log-density of μ_t − μ_j under 𝒩(0, σ²_t + σ²_j)).
2. **Horizon bins differ by entrant.** EB2's, EB3's and EB4's own bins (log bins; (a_h, b_h] bins) differ from the harness's late-half windows. Fine for the common loss; but the candidates' own extra terms should not be reported as if comparable.
3. **The nesting table for EB3** lists "EB1 with an immediate next-frame write". By the identity in §7.1 this is EB3 with n_H = 1, delay one frame and the self rows only; implement it as that flag in EB3's code, so the nesting is exact.

---

## 7. Joins and special cases (each join at most three equations)

### 7.1 EB1 ⊂ EB3 (exact)

EB3 with one bin (0, 0.1 s], its delay one frame (K^r = 𝟏k^{r⊤}_{t−1}), and only the self rows, has line (1) = EB1's line (1). EB1's line (2) S = clip((1 − κ)E, ±τ₁) and EB3's S = (1 − ζ)clip(E, ±τ₃) are the same function with κ = ζ and τ₁ = (1 − ζ)τ₃ (checked exactly). The remaining differences are primitives: ReLU-L2 keys against simplex keys, and where the VIB sits. **So there is one map design, not two: EB3, with EB1 as its n_H = 1 arm.** EB1's chunkwise 2×2-block form carries over to EB3 per row (EB3's rates are per row group, broadcast over slots).

### 7.2 EB3 ⊕ EB4 in three lines (the join I propose for EC)

EB3's delayed write is EB4's replay with ρ fixed: "replay the moment whose bin h has just closed, weight 1, at its own key". If EB4's store is a FIFO ring of recorded moments (the convention under which EB3's ring and attention's KV cache are not equations), EB4's eq. (2) is no longer an equation, and the join is:
1. **read:** o = masked softmax over the ring's episodes ∪ the map's columns (EB4 (1) with the S1 coverage repair; standing as a closed form of stored scalars);
2. **map:** M = M̄ + Σ (delayed writes, EB3) + Σ_j ρ_j (replayed writes, EB4), both errors against M̄;
3. **yield:** S = (1 − ζ)clip(λS + U, ±τ).

Three lines. It loses EB4's learned eviction and replay count (the ring is FIFO; its length is a configuration), and gains EB3's yield and EB4's replay. Its nested cases are EB3 (ρ = 0), EB4's map without yield (τ → ∞, no delayed writes), and Gated DeltaNet.

### 7.3 Other nestings

- **EB4's episode half is a simplified EB2** (cosine logits, no per-record precision, no use trace, no present-state recurrence). EB2's FIFO future-valued cache (its baseline 3) is EB4 with no columns and no replay.
- **EB5's W with delayed keys** (S2 repair) is EB3's write applied to a GLA memory whose values are surprises: a bridge between the vector family (EA1) and the map family, still three lines.
- **EA1's bank is the vector case of EB1's line (2)** (CCEA1's "same hysteron"); EB5 keeps it only as arm 3′.
- **EB2 and EB4 against EB6's whole-session Transformer:** by the identity under EB2 S1, EB2 without the use trace is a one-layer instance of that baseline with a specific feature map, future values and per-bin offsets. The baseline is therefore an exact upper envelope for EB2's read, which strengthens EB2's decision rule.

---

## 8. Most promising, boldest, and training on the home desktop

**Most promising: EB3** (with EB1 nested). Strictly three lines, shorter than both parents, fixed live cost, exact nesting of Gated DeltaNet, and a state whose read is itself a two-person forecast to a minute, written from what was lived. Its two serious objections each have a repair that adds no line.

**Boldest: EB4.** It puts consolidation by content-selected replay inside the forward pass, so learning by living continues live with θ frozen, and it reads an exact past and a consolidated past in one softmax. Its training devices (store dropout, capacity sampling) need one more round of thought.

**Training on the home desktop (three):**
1. **EB3**, with EB1 as its n_H = 1 arm and Gated DeltaNet as its nesting baseline; repairs EB1-S1 (λ ≤ γ), EB1-S2 (sparsemax keys), EB3-S2 (attached ring within the chunk) applied; the "no ring" trace arm (EB3-S1 B) as an ablation.
2. **EB5**, with the S1 repair (gain separate from retention) and the d = 1 key register of S2. It is the cheapest, has the cleanest stability proof, and is the only vector-state family entrant.
3. **EB2 in its masked-attention form** (S1 repair; use trace off, or chunk-constant, as an arm), trained by a FlashAttention-type kernel. It is the cleanest test of "values are futures" against its FIFO baseline and the whole-session Transformer.

EB4 is not dropped: it goes to EC as the deepening of the boldest idea, in the three-line join of §7.2.

---

## 9. Slots for round EC

EC is the third round since the restart, so at least half of its designers must start from new fields or viewpoints. Six designers, three critics (until 2026-12-23 03:00 KST).

| Slot | Kind | Content |
|---|---|---|
| **EC1** | deepen (EB3 ⊕ EB4) | **The map of lived futures with replay.** The three-line join of §7.2: one softmax over a FIFO ring of recorded episodes and the map's columns (coverage-normalised); the map written by delayed writes and by content-addressed replay, errors against M̄; the yield with leak. Show the nestings (EB3 at ρ = 0; EB4's map without yield; Gated DeltaNet). State what W converges to (a replay-weighted regression over the ring). |
| **EC2** | deepen (EB2) | **Future-valued attention in one line.** EB2 rewritten with the masked-attention identity (per-bin offsets, quadratic feature map, per-key time slope, LSE coverage); use trace dropped or justified by its ablation; precision floors; the training kernel and its cost stated against EB6's whole-session Transformer, of which it is a one-layer special case. |
| **EC3** | deepen (EB5) | **EB5 repaired, with anticipation.** Gain separate from retention (integrator form with a training floor); delayed keys d ∈ {1, 5, 20} frames; a positive key map as an arm; the arm-3′ bank kept only if the EB training shows it. Compare with Ba et al. 2016 and GLA in the original. |
| **EC4** | **new field: point processes in continuous time** | Treat the dyad as a pair of **mutually exciting marked point processes** (onsets of speech, words, gaze and face events of both people), with a learned continuous-time recurrent intensity: the neural Hawkes process / continuous-time LSTM (Mei and Eisner 2017), or a neural ODE between events. Irregular δt, gaps and frame rate are native there. Three lines; the face and voice as marks; trained on the same harness with an added point-process term. |
| **EC5** | **new field: spoken-dialogue language modelling** | Start from **two-tower dialogue models** that model both channels of a conversation jointly with cross-attention between the towers (dGSLM, Nguyen et al. 2023; full-duplex speech models), over Mimi codes plus face features as tokens. Ask what the shortest *state* of such a model is when it must run for months: a compressive or fast-weight memory under its two towers. Written in three lines, with the two towers as the two seats. |
| **EC6** | **new field: adaptive filtering and Bayesian fast weights** | **Second-order fast weights:** the map carries its own uncertainty, as recursive least squares or a Kalman filter on the weights does (the Mesa layer's view, extended with forgetting). Per-association precision decides both how much a surprise writes and how long it lasts, in place of (or as the probabilistic reading of) the yield. Three lines: map, precision, read. The read's spread comes from the state, not only from the decoder (EB3 minor 4). |

**Critics for EC:** CCEC1 mathematics and depth (count first; re-derive; check the EC1 join is three lines and its nestings exact; read the new fields' primary sources); CCEC2 trainability and the harness (EB6 bottleneck fairness repair; kernels for EC2; the point-process term for EC4); CCEC3 goal and principles (learned versus derived; whether the new-field slots import named events, e.g. in EC4's marks, and the standing switch checklist).

---

## 10. Sources

Read or checked against the candidates' equations from prior knowledge of the originals (no web reading was needed for the identities above, which are algebra):
- Gated DeltaNet (Yang, Kautz and Hatamizadeh, ICLR 2025); DeltaNet (Schlag, Irie and Schmidhuber 2021; Yang et al. 2024); gated linear attention (Yang et al. 2024).
- Mamba and Mamba-2/SSD (Gu and Dao 2023; Dao and Gu 2024); S4 (Gu et al. 2022); LRU (Orvieto et al. 2023).
- Fast weights (Ba, Hinton, Mnih, Leibo and Ionescu, NeurIPS 2016); TTT (Sun et al. 2024); Titans (Behrouz et al. 2025); Mesa layer (von Oswald et al. 2023).
- LSTM (Hochreiter and Schmidhuber 1997); GRU (Cho et al. 2014); xLSTM/sLSTM (Beck et al. 2024).
- NTM (Graves et al. 2014); DNC (Graves et al. 2016); Kanerva's SDM (1988); product-key memory (Lample et al. 2019); persistent-memory attention (Sukhbaatar et al. 2019).
- ALiBi (Press et al. 2022); Forgetting Transformer (Lin et al. 2025); RAFT (Han et al. 2025); Zoology (Arora et al. 2023).
- Sparsemax (Martins and Astudillo 2016); VIB (Alemi et al. 2017); free bits (Kingma et al. 2016).
- Successor representation (Dayan 1993); successor features (Barreto et al. 2017); multi-scale SR (Momennejad and Howard 2018).
- Complementary learning systems (McClelland, McNaughton and O'Reilly 1995); Compressive Transformer (Rae et al. 2020); Infini-attention (Munkhdalai et al. 2024).
- KalmanNet (Revach et al., IEEE TSP 2022).
- For EC slots: neural Hawkes process (Mei and Eisner 2017); dGSLM (Nguyen et al. 2023).

No switch is decided here, no fixed text for Claude is proposed, and nothing was trained or run on data.
