# EE5: two towers, training-ready: delta values over a counting coverage

Designer EE5, round EE, 2026-12-21. Slot: **ED6 deepened** ("The two towers, training-ready"). The slot asks for:
- the correcting (delta) write on the value rows, with a convex normaliser row;
- a coverage gain that counts how often an address is written;
- K4's readings cited correctly;
- cross-references to EE3's write and EE4's point-process head;
- gates and a budget, so the design is ready to train.

Every ED critic objection to ED6 is answered in §12.

No training, no data and no simulation were run. The private checks in /tmp/claude-0/EE5/chk.py confirm the algebra the text derives. They are not evidence. They show:
- the masked line (2) equals the delta rule on the value rows plus the convex rule on the coverage row (error 6·10⁻¹⁵);
- V − V₀ obeys the Gated DeltaNet recurrence exactly, with value v − V₀â (error 2·10⁻¹⁴);
- the coverage row stays in [n₀, 1] over 20,000 random writes;
- the reserved "keep" columns are untouched by ordinary writes;
- the parameter count.

---

## The three equations

Two streams σ ∈ {∘ her, • him}. A reading seat s ∈ {∘, •} uses the same weights in both seats. Each tick t (100 ms, or longer under dropout) has an elapsed step δt_t and a gap flag g_t. The equations hold per head and per layer; those indices are dropped. The memory is M^σ = [V^σ ; n^{σ⊤}] ∈ ℝ^{(d_v+1)×d_φ}: d_v value rows and one coverage row.

$$
\textbf{(1) read}\quad o^s_t=\frac{A^s_{t,1:d_v}}{A^s_{t,d_v+1}},\;\; A^s_t=\sum_{\sigma}e^{q^s_t\cdot e_{s\sigma}}\Big[\sum_{i\in(t-W,t]}\pi^\sigma_i e^{q^s_t\cdot k^\sigma_i/\sqrt{d_k}+F^\sigma_t-F^\sigma_i}\,\tilde v^\sigma_i+e^{\omega}\big(n^{\sigma\top}_t\phi(q^s_t)\big)\begin{bmatrix}V^\sigma_t\hat a(q^s_t)\\1\end{bmatrix}\Big]
$$

$$
\textbf{(2) memory}\quad M^\sigma_t=\bar M^\sigma_t-\mathbb 1_V\odot\beta^\sigma_t\big(\bar M^\sigma_t\hat a^\sigma_{t-W}-\tilde v^\sigma_{t-W}\big)\hat a^{\sigma\top}_{t-W}-\mathbb 1_n\odot\beta^{n,\sigma}_t\big(\bar M^\sigma_t-\tilde v^\sigma_{t-W}\mathbf 1^\top\big)\mathrm{diag}\,a^\sigma_{t-W},\;\;\underbrace{\bar M^\sigma_t=M^\sigma_0+e^{(F^\sigma_t-F^\sigma_{t-1})\,\kappa^\sigma\varrho^\top}\odot\big(M^\sigma_{t-1}-M^\sigma_0\big)}_{\text{not stored}}
$$

$$
\textbf{(3) clock}\quad F^\sigma_t=F^\sigma_{t-1}-(1-g_t)\,\delta t_t\,\mathrm{softplus}\big(w^\sigma_f\cdot[\hat x^\circ_t;\hat x^\bullet_t;c_t]+b^\sigma_f\big)-g_t\big(\tilde{\delta t}_t\,\mathrm{softplus}(\rho^\sigma)+\delta t_t\,r^\sigma_{\rm drain}\big)
$$

The lines are evaluated in the order (3), (2), (1) at each tick.

**What each line says.**
- Line (3) is ED6's clock unchanged. x̂ means its inputs come from the write stream.
- Line (2) does two things in one line, separated by row masks. CCED1's ED6-S1 repair asked for exactly this form.
  - **Value rows (𝟙_V):** the delta rule. The memory's current read at the evicted key, V̄â, moves toward what actually followed, ṽ_{1:d_v}, by β along â. Contexts that share columns correct each other; no column is overwritten wholesale.
  - **Coverage row (𝟙_n):** the convex per-column rule. Since ṽ's last entry is 1, this reads n_j ← n̄_j(1 − β^n a_j) + β^n a_j. Its gain β^n is its own, small and evidence-clocked, so the row **counts** writes per address over a learned timescale.
  - M̄ relaxes each row group toward the trained prior M₀ at its own rate: κ_V for the value rows and κ_n for the coverage row. ϱ is all ones unless `keep_singular` reserves columns (§5).
- Line (1) is ED6's read, with one change in the memory term. The coverage gives the memory's **mass**, e^ω nᵀφ(q). The delta memory read at the query's unit address gives its **mean**, Vâ(q). This is ED6's `delta_full` read, now the default.

**Objects. These are projections, data and named sub-expressions; none is a further equation.** Unchanged from ED6 unless marked.
- **Read and write streams.** Each is the whole two-tower computation, run twice from the same weights.
  - The read stream runs on all inputs. Queries and the window's keys and values come from it.
  - The write stream runs on the inputs as the operator lets them write: K4's groups and reading (§5), and `need_acts_stored`.
  - Everything that enters lines (2) and (3) comes from the write stream. The one exception: under K4 reading (i), the addresses a and â may come from the read stream (§5).
  - When nothing filters, the two streams coincide and only one pass runs.
- **Queries** q^s_t = W_q x^s_t + G_need d_t (G_need zero and frozen on Seamless).
- **Keys:** lagged by d_h ∈ (0, 0.1, 0.5, 2, 10, 30) s and interpolated in time.
- **Values:** ṽ_i = [W_v h̄_i ; 1], where h̄ is the time-weighted box mean over (T_i − d_h/2, T_i].
- **Feature map** φ(x) = ½[softmax(W_φx); softmax(−W_φx)] ∈ Δ^{63}, as in ED6.
- **Addresses (changed).** Two normalisations of the same φ(k):
  - **â = φ(k)/‖φ(k)‖₂** is the unit key of the delta rule, as in Gated DeltaNet's L2-normalised keys;
  - **a = φ(k)/‖φ(k)‖∞** is the coverage address, with largest entry 1;
  - â(q) = φ(q)/‖φ(q)‖₂ reads the value rows.
  - Arm `delta_norm`: `l2` is the default. `linf` (ED1's K̂ = k/‖k‖∞, giving error-path eigenvalue ‖k‖₂²/‖k‖∞ ≤ 1) and `sum` (Schlag et al. 2021's sum normalisation, eq. 29) are the alternatives. EE1's and EE3's delta arms can be matched exactly.
- **Value gain:** β_t = w_{t−W} · e^{F_t − F_{t−W}} · γ_{t−W} ∈ [0, 1]. Here γ is the **eviction gate**, sigmoid(u_g·[x̂_key; x̂_box; c_t] + b_g), as in ED6. Under `keep_singular` > 0, a flagged entry has γ = 1: the operator's setting replaces the learned gate rather than multiplying it.
- **Coverage gain (new):** β^n_t = β_t · min(1, δt_t / w_h) · sigmoid(b_n) ≤ β_t.
  - The middle factor is the **evidence clock** (the round's shared repair; CCED2 G4). w_h = max(δt_t, d_h/2) is the head's box width, so consecutive overlapping boxes count as the new seconds they add, not as fresh writes.
  - b_n is learned per head and stream.
- **Row-group rates (new):** κ = (κ_V 𝟏_{d_v}; κ_n) with κ_V, κ_n = softplus(·) > 0 learned per head and stream. This is CCED1's ED6-m1 per-head memory rate, split into a value rate and a familiarity rate.
- **Memory prior** M₀ = [V₀ ; n₀ᵀ], with n₀ = sigmoid(θ_n).
- **ω** is a learned log-scale per head and stream.
- **Configuration vector** c_t ∈ ℝ^{11}: (`self_write`, `k4_write` × 4, log(δt + 0.01 s), g_t, r_drain, 1/ℓ, keep level, k4 key-source bit).
  - log(δt + 0.01 s) is CCED2 G8.
  - 1/ℓ is the harness's single `innovation_bound` draw (G1).
- **Exceedance flag** e^σ_i ∈ {0, 1}, precomputed by the harness from the data, never from θ. It is 1 if any QC-passed frame in the entry's key moment or box has a standardised channel value, before the clip, beyond the operator's `keep_singular` threshold ℓ_k.
- **Read vector to the harness:** r_t = LN(h^{∘,L}_t), as in ED6.

**Standard primitives.** Matrix products, exp, softmax, sigmoid, softplus, LayerNorm, L2 normalisation, a stated MLP (128 → 768 → 128, GELU, pre-LN residual block), linear interpolation in time, a causal time-weighted box mean, a ring buffer of the last W ticks, and a cumulative sum.

**Honest count.**
- **Three display lines per layer, each assigning one stored quantity:** o (A named), M (M̄ underbraced, not stored) and F. They are stacked in three layers with the standard residual block, as ED6 was and as CCEC1, CCED1, CCED2 and CCED3 all accepted.
- **Line (2) assigns one matrix.** Its two row-masked terms are CCED1's own one-line form. A critic who counts V and n as two state variables would count four; I state the count as ED6 stated it, with the masks visible.
- The write stream is the same lines on filtered inputs, not a fourth line.

**Longer or shorter than ED6.**
- Line (3) is unchanged.
- Line (1) is about 10 % longer: the mass factor nᵀφ and [Vâ; 1] replace Mφ.
- **Line (2) is about 60 % longer** (≈ 65 symbols against ≈ 40): one delta term and one convex term under masks, and a row-group rate in M̄.
- **In all, the lines are about 25 % longer than ED6's.**
- The where-list adds three items (the coverage gain with its evidence clock, the row-group rates, the exceedance flag) and drops ED6's per-feature-decay arm.
- **The file is about the same length** (about 560 lines against 578). ED6's derivations that still hold are cited rather than repeated, and the K4 table and budget take their place.

---

## In words

- **Two weight-tied towers (dGSLM), with an exact recent past.** Over the last W = 300 ticks, each head matches the present against moments d_h ago in both people's streams. It returns what followed them, with a per-stream forget clock (Forgetting Transformer).
- **What lasts is corrected, not replaced.** When an entry leaves the window, a learned gate sets how strongly it is written. The memory reads what it currently expects at that entry's address, and moves that expectation toward what followed.
  - Where two contexts share columns, writing one corrects the shared part and leaves the rest. This is the Widrow–Hoff error-correcting rule (DeltaNet; Gated DeltaNet eq. 10).
- **Familiarity counts.** A separate, slow, convex row rises by a small learned fraction each time an address is written, counted in new seconds of evidence, and fades on its own clock. The memory's weight in the read is this count: an address written for a month weighs more than one written for a minute. It is still bounded by e^ω at any age.
- **Fading** is per stream and per row group. Over an absence it follows the configured `absence_clock`, and his stream also follows the configured drain, which the operation is told about.
- **What the operator may keep out** of everything that lasts: his groups under K4's readings, and her need-laden acts (ϑ_N). They still condition the window (K4b). What the operator may keep **in**: a reserved block of columns for moments beyond a threshold (`keep_singular`).

---

## 1. Primary sources, read in the original this round

- **Gated Slot Attention** (Zhang, Yang et al., arXiv 2409.07146, eq. 6 and §3.3):
  - K̃_t = Diag(α_t)K̃_{t−1} + (1 − α_t) ⊗ k_t;
  - Ṽ_t = Diag(α_t)Ṽ_{t−1} + (1 − α_t) ⊗ v_t;
  - o_t = Ṽ_tᵀ softmax(K̃_tᵀq_t);
  - α = σ(W_α x)^{1/τ} with τ = 8, m = 64 slots; trained as a two-pass GLA (eq. 7).
  - **ED6's default write is the Ṽ update with 1 − α_j = βa_j** (CCED1 ED6-S1). It is now the arm `write_form = slot`.
- **Gated DeltaNet** (Yang, Kautz, Hatamizadeh, arXiv 2412.06464, eq. 10): S_t = S_{t−1}(α_t(I − β_t k_t k_tᵀ)) + β_t v_t k_tᵀ.
  - q and k are L2-normalised "for training stability". α uses Mamba-2's parameterisation, and β ∈ (0, 1) is a linear projection.
  - It reads as test-time SGD on ½‖Sk − v‖² with adaptive weight decay, and trains by a chunkwise WY/UT algorithm.
- **DeltaNet as a fast-weight programmer** (Schlag, Irie, Schmidhuber 2021, arXiv 2102.11174, eqs. 20–29):
  - v̄ = Wφ(k); W ← W + β(v − v̄) ⊗ φ(k) with β = σ(W_β x).
  - They observe that an additive normaliser z ← z + φ(k) (eq. 26) "always grows with the number of steps, and may result in instability". They use sum normalisation of φ instead (eq. 29).
  - This is the third source, after Infini-attention (eqs. 7–10, read by ED6) and EC5's critics, to find that a delta write on the values leaves an additive normaliser unbounded. **EE5 answers it with a convex coverage row**, not with sum normalisation alone: a sum-normalised φ bounds the read's weights, but not the memory's mass relative to the window.

**Line (2) in their terms.**
- **Value rows.** Write D = V − V₀. Then D_t = α_t D_{t−1}(I − β ââᵀ) + β(v − V₀â)âᵀ with α_t = e^{κ_V ΔF}, which I checked privately.
  - That is **exactly Gated DeltaNet eq. 10** with value v' = v − V₀â.
  - It is one online gradient step on ½‖V̄â − v‖², taken after relaxing toward the prior.
- **Coverage row.** One slot row of GSA's eq. 6 with 1 − α_j = β^n a_j, written with the constant 1. It is a leaky count.

---

## 2. Bounds, and what the delta write gives up

- **Coverage is bounded.** M̄'s last row is a convex combination of n and n₀. The write is convex because β^n, a_j ∈ [0, 1] and the written entry is 1. So **n_j ∈ [n₀,j, 1] for every clock, gap and number of writes**, with no floor and no clip (checked: [0.05, 0.63] over 20,000 writes at n₀ = 0.05).
  - The memory's read mass e^ω nᵀφ(q) therefore lies in [e^ω min n₀, e^ω].
  - **0/0 cannot occur.** The denominator of (1) is at least e^ω min n₀ > 0 even with an empty window: at the first step, after a gap, under π = 0, and in N-window, where M ≡ M₀. ‖φ‖₂ > 0 because φ is a softmax, so â is always defined.
- **Value rows are not hull-bounded, by design.** Per step, along â the read becomes (1 − β)V̄â + βv, a convex mix, and every direction orthogonal to â is unchanged. So single-key recall is never reflected.
  - But conflicting values on nearly parallel keys converge to the minimum-norm interpolant. For two keys with cosine c written alternately with ±v, the result is ‖V‖ = ‖v‖√(2/(1 − c)): 14 × ‖v‖ at c = 0.99.
  - A query between such keys can read beyond the data's range. This is the price of superposition (CCED1's "no superposition" objection to the slot write, now inverted).
  - **Guards** (none is a clip on evidence):
    - the clock relaxes D toward 0 at rate κ_V;
    - the read's mean is weighted by the bounded coverage mass against the window;
    - W_o and the following LayerNorm sit after the read;
    - the alive statistic ‖V − V₀‖_F per head is logged against stream length;
    - the `write_form = slot` arm keeps ED6's hull bound for comparison.
- **What the coverage now counts, and what it does not.**
  - With small sigmoid(b_n), n_j ≈ n₀,j + (number of evidence-clocked writes to j) × β^n, until it nears 1, and it relaxes at κ_n.
  - So n separates "written for a minute" from "written for an hour", within the learned saturation timescale. That answers CCED3 ED6-m2.
  - **It is not confirmation counting.** A write counts whether or not it agreed with what was held. Counting agreement needs a certainty per address that responds to the error. That would be a fourth stored quantity (CCED2: "certainty on ED6's columns is a fourth line"). This is the answer CCED2 asked to be stated plainly.

---

## 3. Nestings

- **`write_form = slot`, coverage gain off (β^n = β), κ = 1:** ED6 exactly (GSA-type value write).
- **`write_form = additive`:** EC5 exactly.
- **W = 0, towers merged into one stream, V₀ = 0, all lags 0:** the read is Vâ(q), because one mass cancels. It is **exactly Gated DeltaNet (eq. 10)** on Hedgehog features: q and k L2-normalised, α = e^{κ_V ΔF}, and β = the gate times presence.
  - With two streams, W = 0 is two Gated DeltaNets mixed by their coverage masses.
- **W = ∞:** two-tower Forgetting-Transformer attention, the family's envelope. EB6's one-tower rotary model is not nested and stays a general baseline (as ED6 §3 corrected).
- **Infini-attention** is not nested. Its delta variant (eqs. 7–10) keeps z ← z + Σσ(K) additive and mixes local and memory reads with a scalar gate.
  - EE5 replaces z with a convex, counting coverage that sits inside one shared normaliser. Infini's z is EE5's coverage row written additively with gain 1 and no clock.
- **Same rules as EE1 and EE3.** EE3 (ED4's map on the shared layout) carries the same `write_form = slot | delta` flag, and EE1's code base has it on GDN-γ.
  - The two rules are identical in form on both sides. What differs is what is written (learned value projections at eviction here; lived features per bin there) and where the memory is read (inside attention's normaliser here; by an SSM in EE3).
  - With `delta_norm` matched and L = 1 at matched parameters, the "slot against delta" question is asked identically in three architectures. I take EE1's and EE3's forms from the brief's slot descriptions, not from their files, which are written in parallel.

---

## 4. Shapes, parameters, state, cost

**Defaults.** L = 3 layers, d = 128, H = 6 heads, d_k = d_v = 32, d_φ = 64, W = 300 ticks, lags (0, 0.1, 0.5, 2, 10, 30) s, c_t ∈ ℝ^{11}. When `keep_singular` > 0, R = 4 of the 64 columns are reserved.

| Parameter, per layer | Shape | Count |
|---|---|---|
| W_q, W_k, W_v | 3 × 128 × 192 | 73,728 |
| W_o (+ bias) | 192 × 128 + 128 | 24,704 |
| W_φ per head | 6 × 32 × 32 | 6,144 |
| e_same, e_other | 2 × 6 × 32 | 384 |
| ω | 2 × 6 | 12 |
| forget gate w_f, b_f | 2 × 6 × (256 + 11) + 12 | 3,216 |
| eviction gate u_g, b_g | 2 × 6 × (256 + 11) + 12 | 3,216 |
| ρ | 12 | 12 |
| **κ_V, κ_n, b_n (new)** | 3 × 2 × 6 | 36 |
| M₀ = [V₀ ; θ_n] | 2 × 6 × 33 × 64 | 25,344 |
| two LayerNorms | 4 × 128 | 512 |
| MLP 128 → 768 → 128 | | 197,504 |
| **Per layer** | | **334,812** |
| **Core: 3 layers + c projection (11 × 128)** | | **≈ 1.006 M** (inside EB6's 1.0 M ± 10 %) |

- Arm L = 1 at matched parameters: MLP 128 → 3,328 → 128, ≈ 0.99 M.
- Outside the core: E_in, W_z, the decoder, the codebook-0 head (0.26 M), and the optional point-process head (§6).

**State per stream pair, live.**
- **Memories M (all that runs for months):** 3 × 2 × 6 × 33 × 64 = **76,032** numbers (fp32), the same as ED6.
- Window and token ring: ≈ 1.18 M numbers (fp16).
- Clocks: 36.
- **≈ 1.25 M numbers, 2.6 MB.** With a filtered write stream, the window and ring exist twice: ≈ 2.4 M numbers, 4.9 MB.

**Cost per tick (both towers, all layers).**
- Window read ≈ 0.47 M multiply-adds per layer; projections and MLP ≈ 0.60 M.
- Memory:
  - the delta write is V̄â (32 × 64) plus a rank-one update;
  - the read is Vâ(q) for two seats per stream;
  - the coverage is 64-wide.
  - In all ≈ 0.12 M per layer, against ED6's 0.09 M.
- **≈ 3.6 M multiply-adds per tick, ≈ 7.2 M with the write stream.** O(W) per tick, O(1) state growth.

---

## 5. Configurations (nothing decided here)

| Configuration | What it sets | Training default |
|---|---|---|
| `absence_clock` (`own.time`) | δt̃ on gap ticks (raw, warped, stopped): how windows and memories age while no interaction runs | raw; gaps 0 (p = 0.1) or log-uniform [10 s, 1 day] (harness v3) |
| `partner_drain` (`mourn.drains`) | r^•_drain, an extra fade on raw elapsed time of **M^• and his window entries** on gap ticks. A separate row from `absence_clock`. Given in c_t | {0 (p = 0.75), log-uniform [1/(30 d), 1/(1 h)]} per gap |
| `partner_drain_scope` | his store at every layer (default); layer 0 only, where M^• is **his alone** (his tower's layer-0 tokens hold only his features; at higher layers his tower has also read her); or also M^∘ − M^∘₀ | his store |
| `partner_memories` | one M^• for all partners, or one per partner with a shared M₀ (the per-partner setting CCED3 asks to be named) | one |
| `self_write` | factor on w^∘ | {0, ½, 1}, in c_t |
| `need_acts_stored` (ϑ_N) | her stream in the write stream: need-free act, realised act, or a mix | n/a on Seamless (the two coincide) |
| `need_query` | G_need: a deficit enters q only | zero, frozen |
| `k4_reading` and `k4_write` | see "K4" below | per stream: D172 with p = 0.5; otherwise a reading and group factors sampled; in c_t |
| `innovation_bound` (the singular evening, dilute side) | the harness's one draw ℓ ∈ {∞, 8, 4, 2}, with the data clip at ±2ℓ on inputs, write targets and loss targets (CCED2 G1). QC-flagged frames enter as presence 0. **No other fixed cap, and no learned bound**: EE5 has no Student-t or replay weight | per stream from the harness, p = (0.4, 0.2, 0.2, 0.2); in c_t |
| **`keep_singular` (the singular evening, keep side; new)** | level λ_k ∈ {0, ½, 1} and threshold ℓ_k ∈ {4, 8} SD. At λ_k > 0, R = 4 columns per head and stream are reserved: ϱ_j = 1 − λ_k there and 1 elsewhere. Only flagged entries (e = 1) address them; ordinary entries address the other 60. **A flagged entry's gate is overridden to 1** (the operator's setting replaces the learned gate). At λ_k = 1 the reserved columns never fade by the clock, the drain included, and a kept moment is displaced only by a later flagged moment at the same address. At 0 nothing is reserved (equal state) | λ_k sampled {0, ½, 1} with p = (0.5, 0.25, 0.25), ℓ_k ∈ {4, 8}; in c_t; flagged share logged |
| `keep_reaches_drain` | whether `partner_drain` also reaches the reserved columns at λ_k = 1 | no (stated, not chosen) |
| `write_form` | `delta` (line (2)); `slot` (ED6); `additive` (EC5) | delta; others as arms |
| `delta_norm` | `l2` (GDN), `linf` (ED1/EE1), `sum` (Schlag) | l2 |
| `coverage_gain` | learned b_n with the evidence clock (default); `= β` (ED6); evidence clock off (`per_step`) | learned |
| `eviction_gate` | learned, or fixed at 1 | learned |
| `window` W, `reach`, `lag_lookup` | as ED6 | 300; ED6's lags; interpolate |
| `pp_head` | EE4's point-process head on r_t (§6) | off |
| `code_target`, `kernel_match` | as ED6 | on, 0.1 each; both off as the v3 arm |
| `memory_rebuild` | replay the stored feature streams through line (2) under new weights | n/a |

**K4: the readings on record and where each acts.** The following is all cited; none of it is invented.
- **The record.**
  - The original K4 is "learning and scoring never read his face" (constraints.md, K4).
  - **H_F is his face, head, gaze, voice prosody and breathing** (constraints.md §1). His words are H_T.
  - The operator's 2026-12-01 decision **replaced** K4 and K4b: "his signals may be learned from; no objective, score or target may maximise his expressions, smile count, engagement or time" (problem-internal-state.md, constraint table; constraints.md annotation; called D172 in DP1).
  - "Whether strict K4 still binds" is the operator's open question (report.md, round CB note under the open list).
  - Strict K4 has three readings on record (CCG3 §8.2, as quoted in CH1 §6 and recorded at report.md round CG):
    - **(i) target only:** his face may not be a learning target, score or weight, but may be a regressor or index in lived writes;
    - **(ii) any write:** his face may not enter any lived write, regressor included (DP1 splits it into (ii-a) and (ii-b) by whether a birth counts as a write);
    - **(iii) original K4:** additionally, nothing his face writes may enter any learning signal.
  - **The word clause** ("his words enter credit only as recorded disturbances: do(his words = factual)") has **two readings on record: learning only, or learning and the value of acts** (CCH3, report.md round CH). Both concern the **credit** of her acts (CCI3, round CI).
  - A reading that stops her learning how he speaks, or removes his words as conditioning, is **a third, broader reading, not on record** (CI2, flagged by CCI1 and CCI3).
- **In EE5, lived learning is lines (2) and (3) only** (M and F). The Seamless-trained weights are the population prior. Loss-target weights on his half are the harness's row (EE6).

| Reading | Objects computed from the filtered write stream | His groups filtered |
|---|---|---|
| D172 (the current text) | none; one pass | none. Nothing in EE5 maximises his expressions: L_pred predicts them, and no act is chosen or scored |
| (i) target only | values ṽ, eviction gate γ, coverage gain β^n and clock rates (targets and weights). **Keys and addresses a, â from the read stream** (regressor or index). The key-source bit in c_t is 1 | face, head, voice (H_F) at `k4_write` |
| (ii) any write; (ii-a) and (ii-b) | every input to lines (2) and (3). (ii-a) = (ii-b) here, because EE5 has no births | H_F groups |
| (iii) original K4 | the same as (ii). **In EE5, (ii) and (iii) coincide.** The write stream is already a whole shadow pass of both towers with his face removed, so her written tokens never read his face. (ii) could cost less only in a design whose written tokens do not cross-read his tower | H_F groups |
| Word clause, reading "learning only" | EE5 credits no act: there is no model of her acts' effects apart from knowing, and no act value. ED4's mapping, which CCED3 G2 asks every design to adopt, is `k4_write[words]` = 0: his words group is written into nothing that lasts, and his live text and word emissions still condition the window and keys | words |
| Word clause, "learning and the value of acts" | identical to the line above, because EE5 values no act | words |
| Broader (not on record) | his words also out of keys and conditioning (E_in), or out of his half of the loss. Labelled broader. Note: even `k4_write[words]` = 0 removes some knowing of how he speaks from what lasts, which CCI3 places nearer the broader reading. I record this and decide nothing | words |

- Under (i), "learning target" covers ṽ, which is what a write moves toward.
- The ½ factors sampled in training are interpolations, not readings.

**Nothing else is decided.**
- `seek.forecast` is in no handle.
- There is no fixed text for Claude.
- `send_snippets`, K9 and Q36 are untouched.
- The engineering choices in §7 (one innovation draw, per-stream decimation, the recogniser path) are the harness's, not the operator's.

---

## 6. Training data, objective, and the point-process cross-reference

**Data.**
- Seamless Interaction `official_split = train`, both people, 100-ms frames, through EB6's session cache and chained stream iterator. Evaluation on `eval_disjoint` dev and test and on the `v3_split` test.
- Inputs are the live set only:
  - face_bs, presence, head, voice columns with `vad_live`;
  - Mimi codes (the last complete 80-ms frame);
  - `stt_word_emits` and live-rebuilt text.
- Offline speech and word onsets are targets only.
- Shapes come from training/data/README.md and loader.py. No data was opened.

**Her live sources (repaired per CCED2 G7).**
- Face, head and presence: her avatar's rendered ARKit weights and pose.
- Voice columns, `vad_live` and Mimi codes: run on her Kokoro TTS audio.
- **Words and live text: the live recogniser run on her TTS audio**, the same path as his. ED6's synthesised "observed-form delay" is dropped.

**Objective.** L = L_pred + β·KL_fb + α·L_NCE + α_code·L_code + α_ker·L_ker [+ α_pp·L_pp].
- These are EB6's formula 2 from r_t (v2 and v3 amendments: H1's linear path, a 60-s lookahead, τ_max = 60 s, one gap law) and ED6's two terms. L_code's target is the next native codebook-0 frame. L_ker aligns φ's addresses with the window's similarity, which now also aligns the delta keys.
- **L_pp (`pp_head`, off by default):** EE4's point-process head, carried from ED5's trained density of when each person acts next.
  - EE5 supplies r_t and his top token as its input.
  - The event units and the head's form are EE4's (and the harness's, EE6, if it is made a shared module). They are not restated here.
  - When on, it is an extra term under the v3 extras-off rule.
- **The write is not a loss.** L_pred trains the gate, φ, values, κ, b_n, ω, the clocks, ρ and M₀ through the forward pass.

**Why this objective makes her state carry what the Principles ask.**
- **Expectation from lived content.** Each head returns what followed moments like this one: exactly within 30 s; beyond that, as the **corrected least-squares association** of this life's writes, relaxed toward the population prior.
- **Corrected by living.** When a context recurs with a different outcome, the shared part of the association moves. Extinction by omission (X2 I9) is reachable, because "nothing followed" is a value that corrects.
- **Familiarity as lived amount.** nᵀφ(q) is how much of this address this life has written, per stream, over the learned timescale. It is trained because L_pred pays for weighting the memory by how much evidence stands behind it. It is a read, not a decision.
- **Persistence.** L_pred on later interactions of a chained session pays for what survives a gap, which trains ρ, κ, the gates and φ.
- **Others through her own body (P3).** His tower is her tower with the same weights.
- **Emergent, unnamed structure.** Addresses, gates, the VIB code. Nothing names what is written.
- **Where it stops.** Seamless has no body variables, and day-to-month persistence is not identifiable (gaps are sampled). Beyond a day, `absence_clock` and the learned rates extrapolate.

---

## 7. Forward pass (30 lines after a 3-line shape header) and recipe

```python
# u, uw [B,T,2,128] read/write-stream E_in tokens; cfg [B,T,11]; pi, w [B,T,2]; dt, dtc, gap [B,T]
# sch: lag-interpolation, box and eviction indices/weights for this chunk, precomputed outside autograd (G3)
# ex [B,W+T,2] exceedance flags (harness, from data); st[l] = (ring, D, n, Fp) with F re-based to 0 at chunk start
def ee5_chunk(u, uw, cfg, pi, w, dt, dtc, gap, ex, sch, st, P):
    h, hw = u + P.c(cfg)[:, :, None], uw + P.c(cfg)[:, :, None]
    for l, Lp in enumerate(P.layers):                                         # 3 layers, shared tower weights
        ring, D, n, Fp = st[l]                                                # D [B,2,H,32,64] = V - V0; n [B,2,H,64]
        x, xw = LN(h), LN(hw)
        rate = softplus(Lp.wf(cat(xw[:, :, 0], xw[:, :, 1], cfg)) + Lp.bf)    # [B,T,2,H]
        F = Fp[:, None] + cumsum(-(1-gap)*dt*rate - gap*(dtc*softplus(Lp.rho) + dt*cfg.drain*Lp.dmask), 1)  # eq (3)
        X, Xw = cat(ring.x, x, 1), cat(ring.xw, xw, 1)                        # append-only, [B,W+T,2,128]
        k, v = Lp.Wk(interp(X, sch)), Lp.Wv(box(X, sch))                      # window entries (read stream)
        kw, vw = Lp.Wk(interp(Xw, sch)), Lp.Wv(box(Xw, sch))                  # written entries (write stream)
        ka = where(cfg.keysrc, k, kw)[sch.ev]                                 # K4 (i): addresses may use the read stream
        e = ex[sch.ev] * (cfg.keep > 0)                                       # flagged entries, only if keep is on
        gam = where(e, 1., sigmoid(Lp.ug(gate_in(Xw, sch, cfg)) + Lp.bg)[sch.ev])  # operator replaces the gate
        beta = w_ring(ring, w)[sch.ev] * exp(F - F_ago(ring, F, sch)) * gam   # [B,T,2,H] in [0,1]
        f = route(phi(ka, Lp), e, Lp.R)                                       # restrict to reserved/ordinary columns
        dF = F - cat(Fp[:, None], F[:, :-1], 1)
        vp = vw[sch.ev] - mm(Lp.V0, l2n(f))                                   # v' = v - V0 a_hat
        qa = l2n(phi(Lp.Wq(x) + Lp.Gneed(cfg), Lp))                           # [B,T,2 seats,H,64]: seats as query heads
        mv, D = gdn_chunk(qa, l2n(f), vp, Lp.kV*dF*rho_cols(cfg), beta, D)    # eq (2) value rows; output qa.(V-V0)
        bn = beta * minimum(1, dt[..., None] / Lp.wbox) * sigmoid(Lp.bn)      # coverage gain, evidence clock
        nt = cov_scan(n, f / f.amax(-1, keepdim=True), bn, Lp.kn*dF*rho_cols(cfg), Lp.n0)  # eq (2) coverage [B,T,2,H,64]
        def read(xq, K, V, qa):                                               # eq (1)
            q = Lp.Wq(xq) + Lp.Gneed(cfg)
            ow, lse = window_attn(q, K, one_col(V), F, pi, Lp.E_rel, sch)     # normalised output, log-mass
            mass = (nt * phi(q, Lp)).sum(-1)                                  # n^T phi(q) > 0
            return combine_lse(ow, lse, Lp.omega + rel_logit(q, Lp), mass, mv + mm(Lp.V0, qa))  # fp32
        h = h + Lp.Wo(read(x, k, v, qa));  h = h + Lp.mlp(LN(h))
        hw = hw + Lp.Wo(read(xw, kw, vw, l2n(phi(Lp.Wq(xw), Lp)))); hw = hw + Lp.mlp(LN(hw))  # skipped if uw is u
        st[l] = (keep_last(sch, X, Xw, F, pi, w), D, nt[:, -1], F[:, -1] - F[:, -1])  # F re-based
    return LN(h[:, :, 0]), LN(h[:, :, 1]), st
```

**Kernels and engineering repairs.**
- **`gdn_chunk`** is flash-linear-attention's chunked gated delta rule: L2-normalised keys, log-decay g, β, initial state D, output q·S_t with **no per-step state stored**. This is CCED2 ED6-m1, and it now applies to the delta form.
  - The two seats enter as two query heads sharing k, v, g and β (the grouped-head form). If the installed kernel lacks it, k, v, g and β are duplicated, and the 64 × 32 recurrence runs twice, which is negligible.
  - Under `keep_singular` > 0, it is called twice: on the 60 ordinary columns, and on the 4 reserved ones with decay ϱ. The blocks decouple exactly, because an ordinary â is zero on the reserved columns (checked).
  - The write-stream read reuses D's path: one extra query set, the same k, v and β.
- **`cov_scan`** is a 64-wide linear recurrence, n_t = c_t ⊙ n_{t−1} + b_t, run as an associative scan in fp32.
- **`window_attn`** is sliding-window attention with an additive bias F_t − F_i + log π_i (FlexAttention). It returns the output and the log-sum-exp. **`combine_lse`** puts the memory under one normaliser in fp32.
- **F is re-based to 0 at each chunk start** (CCED2 ED6-m2), and the ring stores offsets F_i − F_now.
- **Precomputed schedule (G3).** Lag interpolation weights, box prefix-sum indices, eviction indices and the exceedance flags depend only on times and data. They are built per chunk outside autograd.
  - The ring is an append-only tensor (the previous chunk's last W rows, detached). Nothing mutates inside a checkpointed region.
- **Decimation is drawn per stream per epoch (G2).** One entry and one eviction per step, whatever the tick.
- **0/0 guards.** The read's denominator is ≥ e^ω min n₀ (§2). l2n uses max(‖·‖, 10⁻⁶). log(δt + 0.01 s).
- **The unit tests that pin each nesting:**
  - `write_form = slot`, β^n = β, κ = 1 reproduces ED6;
  - W = 0 with one stream and V₀ = 0 reproduces a reference Gated DeltaNet step;
  - n stays in [n₀, 1] after a day-long gap;
  - the first step after reset is finite;
  - EB6's leak test.

**Batching and truncation.**
- B = 128 chained streams; chunks of 600 steps with carried, detached state; random first-chunk offsets.
- The write pass runs only for streams whose sampled K4 reading or ϑ_N filters (about half), by duplicating batch rows.
- **Filters are sampled per chunk, not per stream** (CCED1 ED6-m2), so a chunk with no active filter runs one pass.
- Arm `whole_session`: one chunk per stream at B = 32, paired with N-full.
- **Slow rates get gradient** as in ED6 §7: the decay of carried state is computed inside the chunk, ρ is trained on in-chunk gaps, and `whole_session` gives full credit.
  - New: κ_n and b_n get gradient through the read mass of carried coverage, densely.

**Optimiser and initialisation.**
- AdamW, learning rate ∈ {10⁻³, 3·10⁻⁴} from the gate, cosine decay, 1,000 warm-up steps, gradient clip 1.0. Weight decay 0.01, not applied to M₀, ω, ρ, κ, b_n or the gate biases.
- Forget rates log-spaced from 1/(1 s) to 1/(10 h); ρ at 1/(1 h).
- κ_V = 1 and κ_n = 0.3, so familiarity outlasts values at the start.
- ω as ED6 (2.35–5.70).
- V₀ = 0; θ_n = logit(0.05).
- Eviction-gate bias +2.
- **b_n set so that 600 evidence-clocked full writes to one address take n from 0.05 to 0.63:** sigmoid(b_n) = 1/600, about 10 min of addressed living for the lag-0 head. It is learned from there.
- e_same = e_other = 0; φ at half its maximum entropy.

**Memory and time (estimates, not measured).**
- Activations ≈ 2–3 GB at B = 128, T = 600, bf16, per-layer checkpointing, with no stored states.
- `whole_session` ≈ 6–9 GB at B = 32.
- The delta kernel costs about 1.5× GLA's on the memory part, which is under 10 % of the step. **≈ 0.8–1.6 h per epoch with one pass; ≈ 1.2–2.0 h with the write pass on half the streams (per-chunk sampling lowers this).** One 24-GB GPU.

---

## 8. Gates, baselines, arms, predictions, budget (written before training)

**Learnability gate.** Under the one rule (CCED2 G9): three passes over 2 % of sessions, capped at 2 h; ≈ 0.07–0.12 h per run here. Each run is against the GRU with 2 seeds.
- **Pass conditions:**
  - finite loss through day-long gaps;
  - gain over the GRU on 2–30-s L_pred within the gate's noise band or better;
  - every alive statistic away from its degenerate end.
- **Alive statistics:**
  - memory read share per head, against stream length (neither 0 nor 1);
  - the gate's mean and entropy;
  - **mean n per head, against stream length (rising, not stuck at n₀ or 1 by 10 min)**;
  - ‖V − V₀‖_F per head against stream length (bounded growth);
  - the overwrite size;
  - the flagged share and reserved-column read share under keep;
  - learned κ_V, κ_n against their initialisation;
  - the gate value on QC-clean entries beyond 4 SD against all entries (CCED3 G1's log: does selection learn to discount real extremes?);
  - his store's write share during her-only speech (bleed).

**Nesting baselines (one code, one setting changed).**
1. **N-window:** memory off (M ≡ M₀). Decisive for the memory.
2. **N-lin:** W = 0. Decisive for the exact window.
3. **N-slot:** `write_form = slot` (ED6). **Decisive for the delta write.**
4. **N-count-off:** β^n = β, no evidence clock (ED6's coverage). **Decisive for counting.**
5. **N-additive:** EC5.
6. **N-gate1:** gate fixed at 1.
7. **N-full:** W = ∞, two towers, under `whole_session`.

**Arms:** `delta_norm` = linf and sum; L = 1 at matched parameters (compared with EE1's and EE3's delta and slot settings at one layer); d_φ = 8; `coverage_gain = per_step`.

**General baselines** (EB6 §5.3, run once by the harness, EE6): GRU, Mamba-2, Gated DeltaNet, the one-tower whole-session Transformer, Transformer-XL.

**Decision rule.**
- EE5 counts only if it beats N-window and N-lin on L_pred at 2–30 s on interactions k ≥ 2. The margin must exceed both twice the across-seed SD and the bootstrap 95 % half-width.
- Its claim over ED6 needs a win over N-slot. Its claim to count needs a win over N-count-off on late interactions of long chains.
- Its distance to N-full is reported as the price of a bounded state.

| Changed | Predicted change |
|---|---|
| N-slot | close to EE5 where φ is sharp. Worse where contexts share columns and later outcomes differ (no cross-column correction). Better on reads between conflicting keys (no amplification) |
| N-count-off | memory share saturates within minutes and stops tracking stream length. 2–30-s L_pred on the **first minutes of later interactions** is worse when the pair has lived little, and on long chains when it has lived much (mass no longer scales with evidence) |
| N-window / N-lin | as ED6 §8 |
| `delta_norm` = linf / sum | slower correction (error-path eigenvalue < 1). Indistinguishable from l2 when φ is near one-hot |
| `keep_singular` = 1 at test | flagged moments' carry persists across gaps. Ordinary carry falls slightly (60 columns). Under `innovation_bound` at ℓ = 2 the kept value is the clipped one |
| `k4_reading` (i) against (ii) | (i) keeps his face's contribution to the addresses, so carry on his face-correlated contexts is higher than under (ii); (ii) = (iii) in loss to within seeds |
| `partner_drain` > 0 at test | his-stream carry falls; hers is unchanged under scope = his store |
| extras off | the 2–30-s comparison with the GRU holds |

**Budget (GPU-hours, one 24-GB GPU; EE5's family only, general baselines booked by the harness).**

| Phase | Runs | Hours |
|---|---|---|
| Gate | EE5, N-window, N-lin, N-slot, N-count-off, N-additive, N-gate1, linf, sum, L = 1, × 2 learning rates | ≈ 1.5–2.5 |
| Full, 1 seed, 1 epoch | EE5, N-window, N-lin, N-slot, N-count-off, N-full `whole_session` (≈ 2–3) | ≈ 8–13 |
| Seeds (2 more) | EE5, N-slot, N-window | ≈ 7–12 |
| Extras off | EE5 with L_code, L_ker (and L_pp) off | ≈ 1.2–2 |
| L = 1 matched, full | one run, for the cross-architecture write comparison | ≈ 0.8–1.6 |
| Evaluation | EB6 §6.1, plus memory share and n against stream length, carry by gap decade | ≈ 1 |
| **Total** | | **≈ 20–32, central ≈ 25** |

- **Run order:** after the harness's phase 0 and the GRU gate, the EE5 gate first. It uses existing kernels, so it is the fastest end-to-end harness check, as CCED2 proposed for ED6. Then full runs EE5 → N-slot → N-count-off → N-window → N-lin → N-full.
- **If the gate fails** on ‖V − V₀‖ growth, fall back to `delta_norm = sum` before dropping to N-slot.

---

## 9. Comparison (Rule 5)

| Operation | Shares | What EE5 adds or does differently |
|---|---|---|
| Softmax attention, FoX | line (1) within W; the clock in the logits | a fixed state beyond W under the same normaliser; per-stream clocks, gap and drain; two tied towers |
| Linear attention, RetNet, Mamba-2 SSD, GLA | a matrix state with decay | a delta write (corrects rather than accumulates), a bounded counting normaliser, an exact window above it |
| DeltaNet, Gated DeltaNet | the value rows are eq. 10 exactly (with v − V₀â) | relaxation to a trained prior; a convex counting coverage that bounds the mass where Schlag's z (eq. 26) and Infini's z grow; written only at eviction under a learned gate; lagged, future-valued entries |
| Infini-attention | local attention plus a delta-written compressive memory | one normaliser, not a scalar mix; z convex and counted, not additive |
| Gated Slot Attention, ABC, CIFG | the coverage row is one GSA slot row (eq. 6) | values by the delta rule instead (superposition and cross-column correction); slot gates are the key's own features |
| Fast weights; Titans | outer-product writes by an online gradient step | no momentum and no deep memory (a fourth line; breaks the chunk form) |
| S4, Mamba; LSTM, GRU | elapsed-time decay; gated recurrence | exact recall within W; a d_φ × d_v binding per head |
| NTM, DNC, memory networks | content-addressed write; NTM's erase-and-add is the `slot` arm | no usage vector or link matrix. The keep block is a reserved region chosen by the operator's threshold, not by a learned allocation |
| Kalman / Bayesian fast weights (ED2, EE1's setting C) | a per-address quantity beside the mean | coverage counts writes, not agreement. Certainty per address is not representable here in three lines (§2) |
| dGSLM, Moshi, NTPP | two streams, tied seats, next-unit likelihood | a bounded memory for months; face and voice features; multi-horizon loss; the optional point-process head |

**Expressivity.** Within W: attention's recall over 2W entries per head. Beyond W: a d_φ-dimensional associative memory per head and stream, under the fixed-state bound (Zoology).
- The delta write lets it hold up to d_φ linearly independent associations with correction between them, where the slot write holds one recency mean per column.
- The coverage lets the memory's weight scale with lived evidence.

---

## 10. What EE5 can learn that ED6 cannot, and what it still cannot

**Can:**
- correct shared parts of associations across columns;
- superpose (read a combination the slot write could not hold);
- weigh its lasting memory by how much has been lived at this address;
- keep, under the operator's row, moments beyond a threshold against later overwriting and fading;
- everything ED6 could.

**Cannot:**
- count confirmations (agreement), which is EE1/EE2's certainty;
- retain by size, which is EC1's yield;
- choose by content what to replay, which is EE2's store;
- recall beyond the fixed-state bound past 30 s;
- guarantee that value reads stay in the data's range (§2).

---

## 11. Ingredients (X-files) and what was left out

Everything in ED6 §11 carries over unchanged and is not repeated here:
- one generator in two seats: X2 I2, X3 A8;
- origin-split state as kin: X2 I1;
- episodic values filled by what followed: X1 S8;
- matrix fast weights: X3 A3, X1 U1;
- timescale spectrum: X2 I4;
- elapsed-time step: X3 B7;
- presence as missing data: X3 B8;
- forgetting over absence: X2 I20;
- population prior plus a per-pair part: X2 I5, X3 D4;
- re-encoding: X3 A7;
- own acts as known inputs and need-free writes: X3 B3, X2 I24;
- need keys a read: X3 D6;
- multi-horizon likelihood: X3 D1;
- InfoNCE: X2 I31;
- VIB: X3 D3;
- affect as reads: X3 C4.

| New or changed ingredient | Source | Where |
|---|---|---|
| Error-driven (delta) writing; unwriting | X2 I9 (as cited by CCEC3); X3 A3; Schlag et al. 2021 eqs. 20–24; Gated DeltaNet eq. 10 (read in the original) | line (2), value rows |
| Convex slot row as normaliser | Gated Slot Attention eq. 6 (read in the original); ED6 §2 | line (2), coverage row |
| Evidence clock φ = min(1, ΔT/w) | ED2, via CCED2 G4 and the EE brief's shared repairs | β^n |
| Additive normalisers grow without bound | Schlag et al. eq. 26 (read in the original); Infini-attention eqs. 7–10 (read by ED6) | why the coverage is convex |
| Per-row-group memory rate | CCED1 ED6-m1 | κ |

**Deliberately left out:**
- `memory_decay = per_feature` (it needs a per-key-decay delta kernel, and gave a small predicted gain in ED6);
- Titans' momentum and deep memory;
- a surprise-gated write that reads the memory's error in the gate (sequential);
- certainty per address (a fourth line);
- learned eviction order (EC2's replay);
- the yield;
- rhythm-relative forgetting;
- coded turn phase as input.

**What could reach Claude (nothing decided):** label-free reads for evaluation only (X3 C4): read mass by source; familiarity nᵀφ(q) per stream; the size of the latest corrections; the memory's read Vâ(q); per-stream rates. `send_snippets`, K9, Q36 and K4 are untouched, and no text is proposed.

---

## 12. Every ED critic objection to ED6, with its repair

| # | Critic | Objection to ED6 | Repair in EE5 | Where |
|---|---|---|---|---|
| 1 | CCED1 ED6-S1 | The default is a GSA-type per-column write, not the delta write asked for; it corrects per column only and gives up evidence counting | Delta on value rows, convex coverage row, one masked line (CCED1's form). The GSA form is named and kept as `write_form = slot` (N-slot, decisive). Counting through a slow coverage gain | line (2); §1, §3, §8 |
| 2 | CCED1 ED6-m1 | Memory retention is tied to the window's forget clock | Per-head, per-row-group rates κ_V, κ_n in M̄ | line (2); §7 init |
| 3 | CCED1 ED6-m2 | The write stream doubles the forward pass; report GPU-hours; sample filters per chunk | Filters sampled per chunk; write pass priced in §7 and §8 | §7, §8 |
| 4 | CCED1 ED6-m3 | φ summing to 1 makes the memory ω-scaled pseudo-moments; report ω per head | Mass is now e^ω nᵀφ with counting n; ω and n reported per head, against stream length | §6, §8 |
| 5 | CCED1 joins 3 and 6 | ED6's write is one per-slot family with ED4 and NTM; ED6 with a delta write is EC2's transfer at eviction | `write_form = slot \| delta` shared with EE1 and EE3; `delta_norm` matches their normalisation; L = 1 matched arm | §3, §8 |
| 6 | CCED2 ED6-m1 | The pseudo-code materialises every step's memory (≈ 8 GB per layer) | Read through `gdn_chunk`'s output, no stored states; seats as query heads | §7 |
| 7 | CCED2 ED6-m2 | Absolute F loses precision after day-long gaps | F re-based to 0 at each chunk start; the ring stores offsets | §7 |
| 8 | CCED2 ED6-m3 / G7 | Her word emissions at a synthesised delay | The live recogniser on her TTS audio, the same path as his | §6 |
| 9 | CCED2 ED6-m4 | The write pass on half the streams adds ≈ 50 %; price it | 1.2–2.0 h per epoch with it; per-chunk sampling | §7, §8 |
| 10 | CCED2 G1 | One `innovation_bound` draw for every entrant | The harness's ℓ, clip ±2ℓ; EE5 has no further cap | §5 |
| 11 | CCED2 G2 | Decimation per chunk breaks closing rules | Drawn per stream per epoch; EE5 has one entry and one eviction per step in any case | §7 |
| 12 | CCED2 G3 | Mutable ring inside checkpoints; schedule depends only on data | Precomputed interpolation, box, eviction and flag schedule; append-only ring | §7 |
| 13 | CCED2 G8 | log δt at a zero gap | log(δt + 0.01 s) | objects |
| 14 | CCED2 G9 | Gate priced at the cap | Three passes over 2 %, ≈ 0.1 h per run | §8 |
| 15 | CCED2 EE slot | State plainly whether evidence counting fits the coverage row in three lines | Counting of writes: yes (coverage gain with evidence clock). Counting of confirmations: no, a fourth line | §2 |
| 16 | CCED3 ED6-m1 / G2 | "The two readings on record" misidentified (codebook 0 as voice or words) | K4's readings cited from constraints.md, problem-internal-state.md and report.md (CG, CH, CI); mapped per reading with ED4's word-clause wording; the broader reading labelled; the codebook-0 choice left to the harness's loss row, named for what it is | §5 |
| 17 | CCED3 ED6-m2 | Familiarity saturates in minutes; cannot tell a month from a minute | A separate learned, evidence-clocked coverage gain, initialised slow, with its own rate κ_n; convexity and [n₀, 1] kept; n logged against stream length; N-count-off decisive | line (2); §2, §8 |
| 18 | CCED3 G1 | A learned bound on one moment that "off" cannot remove | EE5 has no Student-t or replay weight. The learned eviction gate is overridden (replaced, not multiplied) for flagged moments under `keep_singular`. Its value on QC-clean extremes is logged | §5, §8 |
| 19 | EE brief / CCED3 checklist | A "keep" side wherever there is a "dilute" side; `keep_singular` at several levels | `keep_singular` λ_k ∈ {0, ½, 1} × ℓ_k ∈ {4, 8}, sampled, in c_t, on reserved columns at equal state | §5 |
| 20 | CCED3 checklist | `partner_drain` acts on something of his alone, or the per-partner setting is named | M^• (his alone at layer 0, `partner_drain_scope`); `partner_memories` named; `keep_reaches_drain` stated | §5 |
| 21 | CCED3 second wave | ED6's memory is the per-slot write that other picks already test | The default is now the delta write; the slot form is the N-slot baseline, so EE5 tests something the map picks do not (delta against slot inside attention's normaliser) | §3, §8 |
| 22 | EE brief, shared repairs | Evidence clock; participation-ratio read; Student-t naming and floor; 0/0 guards; ring outside checkpoints; per-stream decimation | Evidence clock on β^n. The participation-ratio correction and the Student-t weight have no object here (no certainty variance, no confirmation weight), stated. Guards, ring and decimation as in rows 11–13 | objects; §2, §7 |
| 23 | EE brief | Cross-reference EE3's write and EE4's point-process head | Same `write_form` flag and normalisations as EE3; `pp_head` reads r_t, off by default, under the extras-off rule | §3, §6 |

---

## 13. Risks, each with a repair

1. **Value amplification** on conflicting near-parallel keys. Repair: the ‖V − V₀‖ statistic; `delta_norm = sum`; N-slot as the fallback.
2. **The coverage stays at n₀** if b_n is learned toward 0 under short chunks. Repair: `whole_session` gives the read mass full credit; report learned b_n; `coverage_gain = β` is the arm.
3. **Keep columns starve ordinary capacity** (60 of 64). Repair: λ_k = 0 is half the training draws, and the reserved share is logged.
4. **The gate learns to discount glitch-like extremes.** Repair: QC frames at presence 0; the gate is logged on QC-clean extremes; the keep override.
5. **Months extrapolate** beyond the sampled day. That belongs to the operator's `absence_clock`, and to the learned ρ and κ.

No experiments were run, no data was opened, no switch is decided, and no fixed text for Claude is proposed.
