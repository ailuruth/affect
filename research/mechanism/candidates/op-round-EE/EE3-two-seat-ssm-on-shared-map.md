# EE3: the two-seat SSM over the shared map, with a keep side

Round EE, slot EE3 ("The two-seat SSM on the shared layout (J-B)"). Designer EE3, 2026-12-21. Parent: op-round-ED/ED4-two-seat-ssm-error-correcting.md (ED4). The slot asks for four things. First, ED4's map placed in the frozen layout, which is ED1's: 910 rows, K = 128 sparsemax slots from stored key logits, a ring sized in seconds, the pooled closing rule. Second, `write_form = slot | delta`, with sharper keys and the delta write in the first wave. Third, a "keep" side at the singular evening, so the default no longer leans to "dilute". Fourth, a fused step with its cost.

Read: the EE brief (00-brief.md); problem-core-operation.md (both decisions); brief.md (Goal, Principles); Report 129 and the open list in report.md; constraints.md (K4, K4b, L27); problem-internal-state.md (the D172 table); ED4 in full; ED1 §§ "The three equations", 1–5, 7–8; critic-CCED1, critic-CCED2 and critic-CCED3 in full where they concern ED4, ED1's layout and the shared harness facts (CCED2 G1–G9; CCED3 G1–G3); the ED brief's harness v3 amendments; the X-file entries cited in §6 (op-round-EA/X1, X2, X3), checked by ID. EE1 is being written in parallel. I use ED1's layout as the EE brief freezes it, and ED1's flag names where EE1 will carry them. No data was opened, and nothing was trained or simulated. Private checks in /tmp/claude-0/EE3/ are not evidence, and the text derives what each one confirms:
- chk.py: parameter, state, cost and memory arithmetic; the hull bound with the keep masks under 10⁵ random sparsemax writes (no violation);
- chk2.py: the delta write with a keep mask. Without restricting the recall, the per-row Jacobian has eigenvalues in [0, 1] but a norm up to 1.14, which is why the delta recall below runs over kept-free entries only;
- len.py: symbol counts against ED4 in one convention.

---

## The operation (three equations)

For each seat s ∈ {her, him}, with s̄ the other seat and **the same parameters in both seats**, at processed step t with elapsed time δt_t:

**(1) Guess and surprise: the guess includes the map's next-frame rows; the surprise is the predictive Student-t score**

  [μ̂ˢ_t, ŝˢ_t] = G[LN(zˢ_{t−1}); φ(δt_t)] + R_{δt} Mˢ_{t−1} kˢ_t,  eˢ_t = m^{s̄}_t ⊙ (ν + 1) ⊙ rˢ_t ⊘ (ν + rˢ_t ⊙ rˢ_t),  rˢ_t = (o^{s̄}_t − μ̂ˢ_t) ⊙ exp(−ŝˢ_t)

**(2) Present state: stable coupled seats, driven by what the map expects**

  zˢ_t = aˢ_t ⊙ zˢ_{t−1} + (1 − |aˢ_t|) ⊙ π_t (C̃ z^{s̄}_{t−1} + B xˢ_t + Q Mˢ_{t−1} kˢ_t),  aˢ_t = exp(iω ⊙ Δˢ_t − max(ε δt̃⁰_t, Δˢ_t ⊙ softplus(b_κ))),  Δˢ_t = δt̃⁰_t · softplus(W_Δ[LN(zˢ_{t−1}); c] + b_Δ)

**(3) The map: each touched entry moves toward what followed, against its own value (slot) or the row's recall (delta); entries the operator's keep level holds are neither overwritten nor decayed**

  Mˢ_t = M̄ˢ_t + (1 − κˢ_t) ⊙ Hˢ_t ⊙ (Vˢ_t 𝟏ᵀ − Êˢ_t),  M̄ˢ_t = W₀ + max(Γˢ_t 𝟏ᵀ, κˢ_t) ⊙ (Mˢ_{t−1} − W₀),  Hˢ_t = diag(mˢ_t) max(ηˢ_t 𝟏ᵀ, σˢ_t) ⊙ K̂ˢ_t,  Γˢ_t = exp(−δt̃_t ⊙ max(ε_W, softplus(W_Γ[LN(zˢ_{t−1}); c] + b_Γ))),  ηˢ_t = 1 − exp(−ΔT_t ⊙ softplus(W_η[LN(zˢ_{t−1}); c] + b_η))

  with **Êˢ_t = M̄ˢ_t** (`write_form = slot`) **or Êˢ_t = ((1 − κˢ_t) ⊙ M̄ˢ_t ⊙ K̄ˢ_t) 𝟏 𝟏ᵀ** (`write_form = delta`), and the keep masks **κˢ_t = 𝟙[|Mˢ_{t−1} − W₀| ≥ λ_k]**, **σˢ_t = 𝟙[|Vˢ_t 𝟏ᵀ − W₀| ≥ λ_k] ⊙ (𝟙[κˢ_t 𝟏 < n_k] 𝟏ᵀ)**.

**Notation (projections, fixed embeddings, masks and primitives only; no further equations).**
- **The layout is ED1's, frozen** (ED1 §1; EE brief). Mˢ ∈ ℝ^{P×K}, P = 910 rows in order [o, h, c]: o ∈ {self, other} in **this seat's** order, h one of seven bins, c one of F = 65 live channels. Stored as [2, 7, 65, K]. K = 128 slots.
  - **Bins:** edges (0, 0.1, 0.5, 1, 2, 5, 15, 60) s, tiling (0, 60 s]. Bin 0 is exactly the next 100-ms frame at every decimation.
  - **Channels:** `face_bs` 0–51, `head_deg` 52–54, `voice` 55–63 (VOICE_COLS, with `vad_live`), and the live speech row 64, log(1 + min(`stt_word_emits`, 3)). `head_xyz` is not in the rows; it stays in E_in and in the loss (ED1 §1.1).
  - **Row groups:** (o, h), 14 in all. Channel groups for K4: face (52), head (3), voice (9), words (1).
- **Key of the moment.** kˢ_t = sparsemax(ℓˢ_t / T), with ℓˢ_t = W_k LN(zˢ_{t−1}) + b_k the **key logit**. The logit, not the key, is stored in the ring (ED1 §1.3; X3 A7). A delayed key is re-normalised at the current T when used. The logit pushed at step t is the record of moment t − 1, with time T_{t−1}: it is the key that her state at T_{t−1} formed.
- **Pooled delayed keys K̄ˢ_t ∈ Δ^{P×K}.** Row p holds the pooled key of the moments whose bin h(p) closed in (T_{t−1}, T_t]. Pooling follows ED1 §1.5 exactly: at most C_max = 4 records per bin and step, weights proportional to the lived time each record stands for, a bounded backlog behind a per-bin pointer. A row is zero when nothing closed its bin. **K̂ˢ_t** is K̄ˢ_t with each row divided by its largest entry, guarded at 10⁻¹² (0 when nothing closed). The rows of a bin share one key; the [P × K] matrix is never formed.
- **ΔT_t ∈ ℝ^P:** the lived time behind each bin's write, Σ_i Δt_i over the pooled records (ED1 §1.5), broadcast over the bin's rows. The write gain is therefore an exact function of lived time at any tick.
- **Values Vˢ_t ∈ ℝ^P: what actually followed,** from the harness's read-only `lived` handle with ED1's signature `lived(fidx, w, clip) → (Y [.., 2 seats, 2 persons in seat order, 7, 65], m)`. The pooled target is Ȳ = Σ w m Y / Σ w m where Σ w m > 0, and 0 elsewhere (CCED2 ED1-S1's guard). Values are data: no gradient flows into them.
- **Row weight mˢ_t ∈ [0, 1]^P:** pooled presence share × ring validity × the configured write factors (§8): `self_write` on rows holding her features, `k4_write` per group on rows holding his. It is 0 on a gap step and on rows with no closing.
- **Two maps, one per seat (`maps = two`, the default; ED1's flag).** Her map holds her features in its self rows and his in its other rows; his map the reverse. The parameters, W₀ included, are shared by the seats. `maps = one` (ED1's default: one map written by both seats in seat order) is the paired arm (§7).
- **Guess map R_{δt} ∈ ℝ^{130×P}.** A fixed selection of the other-person rows of the bins covering (0, δt], weighted by overlap, placed in the μ̂ half (65 channels); zero on the ŝ half. At δt = 0.1 s it is bin 0 exactly.
- **Scale floor.** The ŝ half of G passes through ŝ = log σ_min + softplus(ŝ_raw − log σ_min), with σ_min = 0.05 SD, an architecture constant (CCED2 ED4-m2). It bounds the gain e/(o − μ̂), not e: at the "off" setting e still grows linearly with the residual, so it is not a cap on one moment's evidence (§8).
- **ν, the degrees of freedom of the Student-t score.** ν = ν_op(row) from the `innovation_bound` row (§8): **learned** ν_fit = 2 + softplus(ν̃) per channel (floor 2, so the predictive variance is finite); **off**: ν = ∞, so e = m ⊙ r; at a fixed level ℓ: ν = ℓ², which replaces the learned value. The operator's value replaces the learned one; it never multiplies it (CCED3 G1).
- **Presence gate π_t ∈ {0, 1}:** 1 on ordinary steps, 0 on the harness's gap step.
- **Gates.** W_Γ and W_η output one value per row group (14), broadcast over the 65 channels, plus a static per-row bias b_Γ, b_η ∈ ℝ^P.
- **Clocks.** δt̃⁰ is the time the present state sees: δt on ordinary steps, the `absence_clock` on gap steps. δt̃ ∈ ℝ^P is the time each map row sees: δt̃⁰, plus the `partner_drain` time on rows holding his features, on gap steps only (§8).
- **Floors.** ε and ε_W are true floors (max leaves every faster rate unchanged). Neither bounds anything (§2); both are `own.time`-adjacent configurations.
- **Keep level λ_k (SD) and row budget n_k (slots):** the operator's `keep_singular` row (§8). At λ_k = ∞ (unset), κ = σ = 0 and line (3) is ED4's per-slot write in ED1's layout. κ is computed from the state itself, so the keep side adds no state.
- **As in ED4:** xˢ_t = [uˢ_t; eˢ_t; q_t] with uˢ_t ∈ ℝ^{128} the harness's shared encoder E_in on that seat's own person; q_t the four live turn channels (`vad_live`, `stt_word_emits`, own then other); φ a 16-d sinusoidal embedding of log(δt + 0.01 s) (CCED2 G8); c ∈ ℝ^{12} the configuration vector (§8); C̃ = c_C · C / max(1, max_i Σ_j |C_ij|), with c_C ≤ 0.9 an architecture constant. Complex quantities (z, a, B, C, Q) run as real (Re, Im) pairs.
- **Q** is one linear map ℝ^P → ℂ^{320}, stored factored as Q₂(I₇ ⊗ Q₁), with Q₁ ∈ ℝ^{48×130} shared over bins and Q₂ ∈ ℂ^{320×336}.
- D_θ, the harness's read-out, reads LN(z^her_t) only, outside the loop. **M is silent:** it is read only by the guess of line (1) and the drive of line (2). This is a stated deviation from ED1's layout, which also gives M to the H1 path (§1.4).

**Count.** Three display lines, each assigning one new quantity: e (1), z (2), M (3).
- μ̂, ŝ and r are projections of z and M through named primitives.
- a and Δ in line (2), and Γ, η and H in line (3), are gates: one linear map through one named primitive, times the delayed-key matrix for H.
- M̄ is an accepted sub-expression that is not stored (CCED1's convention, as ED1's M̄).
- Ê is a choice between two named sub-expressions, selected by a flag. κ and σ are elementwise comparisons of quantities already in the line, with no state of their own.
- Every other item is a fixed embedding, a fixed selection, a ring buffer or the `lived` handle.

**Longer or shorter than ED4. Longer: about 5 % in the lines, about 24 % with the new where-items.**
- In one convention (whitespace, `_`, braces, the seat marks and combining marks removed; the key's where-clause included; /tmp/claude-0/EE3/len.py), ED4's three lines are 382 symbols. ED4's own count was 385 in a slightly different convention; compare only within one.
- **Lines (1) and (2): identical** (83 and 119). The ν semantics and the scale floor change in the notation only.
- **Line (3): 173 against 154 (+19).**
  - The write is rewritten as M̄ + H ⊙ (V𝟏ᵀ − Ê). With the keep row unset and the slot form, it is **148, shorter than ED4's 154.**
  - The keep side costs +25 in the line: (1 − κ), max(Γ, κ), max(η, σ).
  - The write gain counts lived time ΔT rather than δt (the same length).
- **The new where-items** (Ê's two forms, κ, σ) are 73 more symbols. With them, 474 against 382: +24 %.
- **Which symbols could leave again** (CCED3's request): Ê's choice, once the comparison picks a write form (−20 in the where-list). The keep masks can leave only if the operator says a singular evening is never kept. That is not the search's to decide, so they stay.

**What changed from ED4, in one list.**
1. The map is ED1's: P = 910 (F = 65), K = 128, keys from stored logits, a 64-s ring, the pooled closing rule, `lived`'s signature, the precomputed closing schedule.
2. `write_form = slot | delta` is one flag in line (3). The delta form runs in the first full wave.
3. Keys are sharper at initialisation in the slot form: support 1–2 slots, not 8.
4. A keep side: the `keep_singular` row, inside line (3), with no state.
5. ν is replaced by the operator's value, never multiplied. The `innovation_bound` row has no default. ŝ has a floor.
6. A fused step for line (3), with a custom backward, and its memory, time and cost.
7. Write gain over lived time ΔT; G1's single harness draw; decimation per stream; log(δt + 0.01).

**In words.**
- **Line 1.** Each seat guesses the other's next live features from its own state (G) plus what its map says followed moments like this one in the next 0.1 s. The surprise e is the score of that guess's Student-t density: what neither the population nor this life's map expected, whitened by its own predicted spread. An implausibly large miss is discounted by the learned ν unless the operator's row replaces ν. An unseen face is missing data, not evidence.
- **Line 2.** The present state z holds 320 damped rotating modes per seat, with a clock it sets itself. It moves toward its drive by the fraction (1 − |a|), so neither seat nor the coupled pair can grow without bound. The drive is the other seat, her own known input with her surprise and the turn channels, and **what the map expects of both people over the next minute**. Over an absence the drive is off and every mode keeps its content at its own rate.
- **Line 3.** The map is written late. When 5 s have passed since a moment, what both people did 2–5 s after it is written against that moment's key, and likewise for each bin.
  - **Slot form:** each entry the key touches moves toward what actually came, by its row's gain times its share of the key. It corrects **its own** error.
  - **Delta form:** each touched entry moves by the error of the row's **recall**, so slots can share a value.
  - Between writes every entry relaxes toward the population map W₀ at its row's rate.
  - When the operator sets a keep level, a lived window that departs from the population's expectation for a slot by at least that level is written into the slot its key names first, at full share. That entry is then held: no later moment overwrites it and no clock fades it.
- So M − W₀ is what living with this partner taught her beyond the population, per slot of lived context. Under a keep level it also holds the moments the operator chose to keep.

---

## 1. Shapes, parameters, state, cost

**Dimensions:** n = 320 complex modes (640 real); K = 128; F = 65; P = 910; d_x = 128 + 65 + 4 = 197; c ∈ ℝ^{12}.

**Live-parity channels.** e, V, R_{δt} and the guess use F = 65 live channels only, the rows' channels. Offline `speech`, `word_onsets`, released text and `head_xyz` are loss targets, or enter E_in, never the rows (harness v2; ED1 §1.1).

### 1.1 Parameters

One set θ, shared by both seats. E_in, the Mimi and text embeddings, W_z, VIB and D_θ belong to the harness.

| Name | Shape | Count | Role |
|---|---|---|---|
| B | ℂ^{320×197} | 126,080 | known input into modes |
| C, c_C | ℂ^{320×320}, scalar | 204,801 | coupling between seats (c_C ≤ 0.9) |
| W_Δ, b_Δ | (640 + 12) → 320 | 208,960 | state-set clock |
| ω, b_κ | 320, 320 | 640 | frequencies, per-mode damping |
| LN on z | 2 × 640 | 1,280 | one LayerNorm before every read of z |
| W_k, b_k, T | 640 → 128, scalar | 82,049 | key logit of the moment |
| Q₁, Q₂ | 130 → 48 (shared over bins); 336 → ℂ^{320} | 6,240 + 215,040 | the map's read into mode space |
| W_Γ, b_Γ (group), b_Γ (row) | 652 → 14, 910 | 10,052 | state-set retention per row |
| W_η, b_η (group), b_η (row) | 652 → 14, 910 | 10,052 | state-set write gain per row |
| G | (640 + 16) → 65 × 2 | 85,410 | in-loop guess of the other's next frame |
| ν̃ | 65 | 65 | learned degrees of freedom per channel |
| W₀ | 910 × 128 | 116,480 | the population map (X3 D4), shared by both seats' maps |
| G_need | n_d × 128 | 0 trained | need port into the read query; zero and frozen on Seamless (§8) |
| **core total** | | **1,067,149** | inside EB6's 1.0 M ± 10 % (ED4: 976,162) |

The growth over ED4 is W₀ and W_k at K = 128 (+96 k), less B and G at F = 65.

### 1.2 State, inputs, outputs

**State per stream (both seats):**

| Tensor | Shape | Type | Numbers |
|---|---|---|---|
| z | [2, 320] complex | fp32 | 1,280 |
| M (two maps) | [2, 2, 7, 65, 128] | fp32 | 232,960 |
| ring logits | [640, 2, 128] | fp16 | 163,840 |
| ring T, dt, fidx, iid, valid; per-bin pointers | [640] each; [7] | f64, f16, i64, i32, bool; int16 | 3,207 |
| live only: feature ring for `lived` | [640, 2, 65] | fp16 | 83,200 |

- **About 0.48 M numbers, about 1.4 MB per stream, fixed for ever.** That is the same as ED1's code base.
- **Equal state with EE1's settings:** two P × K matrices (two seats' maps here; M and S or Λ there).
- M starts at W₀ at her birth, and in training at each session stream.

**Inputs per step:**
- both people's live features and presence (2 × 65 each);
- E_in output (2 × 128);
- q (4);
- δt, δt̃⁰, δt̃ per row group (2 × 14);
- the gap flag;
- c (12);
- the scheduled-sampling flag;
- the precomputed closing schedule for the step: idx, w [7, 4], ΔT [7], V and m [2, 910].

**Outputs per step:**
- zˢ_t and eˢ_t for both seats;
- r_t = LN(z^her_t) ∈ ℝ^{640} to the harness (W_z, VIB, D_θ and the H1 linear path from r_t).

### 1.3 Cost per pair-step (multiply-adds; chk.py)

| Part, per seat | Multiply-adds |
|---|---|
| C (complex 320 × 320) | 0.41 M |
| Q (Q₁ per bin, then complex Q₂) | 0.26 M |
| W_Δ | 0.21 M |
| B | 0.13 M |
| G | 0.09 M |
| W_k | 0.08 M |
| gates | 0.02 M |
| map: read M_{t−1}k, decay, write (slot); plus the row recall (delta) | 0.47 M (slot), 0.58 M (delta) |

- **About 3.3 M (slot) and 3.5 M (delta) per pair-step** (ED4: 2.9 M); about 35 MFLOP/s at a live 10 Hz.
- Sparsemax: 2 seats × (1 key + up to 28 delayed records) sorts of 128 per step. Negligible.

### 1.4 The fused step

ED4 counted M once per stream-step. CCED2 (ED4-m1, G5, G6) showed that eager autograd keeps four to five maps per step, and that the map designs are memory-bandwidth-bound. The step is therefore written as **one kernel for line (3) and the map's read**, with a hand-written backward.

**Forward kernel.**
- One program per (stream, seat, bin). It loads the tile M_{t−1}[130 × 128] (66 KB fp32) once into on-chip memory, together with:
  - the bin's pooled key K̄ [128];
  - the read key k_t [128];
  - the row vectors Γ, η, m, V [130];
  - W₀'s tile, shared over the batch and served from L2.
- In the tile it computes:
  1. the read M_{t−1}k_t (130 dot products), returned for the guess and the drive;
  2. the masks κ and σ, and the row budget count;
  3. the decayed M̄;
  4. in the delta form, the row recall (130 dot products);
  5. the write; it then stores M_t.
- **One read and one write of the map per step.** The gates come from z_{t−1}, so the read and the write need nothing from z_t. They are therefore fused, and the drive and guess use the returned read.

**Backward kernel (reverse time, per tile).**
- The adjoint λ_t = ∂L/∂M_t is a [130 × 128] tile.
  - Slot form: λ_{t−1} = max(Γ, κ) ⊙ (1 − (1 − κ) ⊙ H) ⊙ λ_t + (read gradient) ⊗ k_t.
  - Delta form: the per-row rank-one Jacobian (I − η̃ m D k̂ (D k̄)ᵀ) is applied in the tile.
- Gate gradients are row reductions in the tile:
  - ∂η_p: Σ_j λ_pj m_p k̂_j (V_p − Ê_pj), on entries where η > σ;
  - ∂Γ_p: Σ_j λ_pj (1 − H̃_pj)(M − W₀)_pj, on unkept entries.
- Key gradients (∂k̂_j, ∂k_t) are column reductions over the 130 rows. They are summed over the seven bins by a second small reduction.
- ∂W₀ is accumulated per stream and reduced over the batch at the end of a segment.
- κ and σ carry no gradient (they are masks).
- **Saved per step:** only the factor vectors (Γ, η, m, V: 4 × 910 per seat; K̄: 7 × 128; k: 128), about 9 k numbers per stream against the map's 233 k. M_{t−1} is recomputed within each 25-step segment from the map saved at the segment's start.

**Memory (arithmetic from the shapes; chk.py; not measured).**
- Two maps are 0.93 MB per stream (fp32).
- With checkpoints every 25 steps over L = 600, the segment boundaries are 24 maps and a recomputed segment is 25 maps: 49 × 0.93 MB ≈ 46 MB per stream.

| | B = 128 | B = 256 |
|---|---|---|
| maps (boundaries + segment) | 5.8 GB | 11.7 GB |
| closing schedule, V and m fp16 for the chunk | 0.56 GB | 1.1 GB |
| ring logits (640 past + 600 new), z path, factor vectors | ≈ 0.3 GB | ≈ 0.6 GB |
| harness (E_in, W_z, VIB, D_θ at 4 horizons, transients) | ≈ 2–3 GB | ≈ 3–4 GB |
| **peak** | **≈ 9–10 GB** | **≈ 16–17 GB** |

- **B = 128 is the default** (CCED2's repair). B = 256 fits with the fused backward.
- Without the fused backward (eager), keep B = 64 and checkpoint every 10 steps.

**Time (estimates).**
- Map traffic per step with recomputation is about eight passes over the maps (forward 2, recompute 2, backward 4): 0.95 GB per step at B = 128.
- At 0.9 TB/s that is at least 1.1 ms; realistically 2–3 ms. The dense SSM parts, the encoder and launches under CUDA graphs add 1–3 ms. So **3–6 ms per step**.
- About 1.0·10⁸ processed stream-steps per epoch is 7.8·10⁵ sequential steps at B = 128. **About 0.65–1.3 h per epoch** for either write form. A plain Python loop with eager autograd is 3–5× slower.

---

## 2. What the write does, what it converges to, and the bounds

### 2.1 The two write forms, and what each one corrects

Line (3) is, entry by entry, with h_pj = (1 − κ_pj) m_p max(η_p, σ_pj) k̂_j ∈ [0, 1] and M̄_pj = W₀_pj + max(Γ_p, κ_pj)(M_pj − W₀_pj):

- **slot:** M_pj ← (1 − h_pj) M̄_pj + h_pj V_p;
- **delta:** M_pj ← M̄_pj + h_pj (V_p − Σ_i (1 − κ_pi) k̄_i M̄_pi).

**What "error-correcting" means here** (CCED1 ED4-S1 and m2, stated plainly).
- The **slot form** corrects **each slot's own error**, V_p − M̄_pj, not the error of the guess.
  - It is NTM's erase-and-add with the add vector tied to the erase vector (CCED1: also GSA eq. 6's coupled-gate slot update, and CIFG's coupled gates).
  - Its fixed point per slot is the key-weighted conditional mean of what followed (§2.2). Its recall Mk is therefore a kernel smoother of slot means: it cannot fit a value that needs a combination of slots.
  - Per row it descends ℓ_p(M) = Σ_j k̂_j (V_p − M_pj)², each term multiplied by (1 − h_pj)². By Jensen, (V_p − (Mk)_p)² ≤ Σ_j k_j (V_p − M_pj)² ≤ ℓ_p(M), since k is on the simplex and k_j ≤ k̂_j. So each write lowers an upper bound of the recall's squared error.
  - **Qualification (CCED1):** the decay toward W₀ that precedes the write can raise ℓ_p. The write descends the bound; the whole step need not.
- The **delta form** corrects **the row's recall error**. It is a least-squares (Widrow–Hoff) step along the key: Gated DeltaNet's write on targets V − W₀k̄, with delayed per-row keys and the gain divided by the key's largest entry. That is ED1's GDN-γ form (§4). It can superpose slots. It has no hull bound.
- **The title says "slot-correcting" for the default and "recall-correcting" for the delta arm.** Neither form corrects the error of G's guess. G learns to complement a map that keeps changing live while G is frozen. The arm `value0 = residual` (§7) tests whether the map's bin-0 other-person rows should instead hold V minus G's detached guess (CCED1 S1, repair 4).

**Sharper keys** (CCED1 S1, repair 1).
- With supports of about 8 slots, the slot form averages eight slot means on every read and writes partly into all eight. Its Jensen gap is then wide.
- At supports of 1–2 slots, the bound and the descent are nearly exact for the recall itself. The capacity is then close to K = 128 slot means per row (ED4 had 64).
- **Initialisation:** T is set by a 1,000-step pre-run (about a GPU-minute) so that the median support is 2 in the slot form, and 8 in the delta form (ED1's value, where superposition wants spread keys).
  - T stays learned. Nothing anneals it by schedule.
  - Support size and slot-usage entropy are logged and gated (§7).
- This is the one stated deviation from ED1's initialisation; ED1's layout fixes the key map, not T's starting value.

### 2.2 What M converges to

**Slot form, keep unset.** Fix a row p and a slot j, and let h̄_j be the average write fraction per step that slot j receives. For stationary lived futures, the lived part D = M − W₀ satisfies D* = h̄_j (E_j[V_p] − W₀_pj) / (1 − (1 − h̄_j) Γ_p). To first order:

  M*_pj − W₀_pj ≈ [h̄_j / (h̄_j + 1 − Γ_p)] · (E_j[V_p] − W₀_pj)

- This is ED4's §2.2, re-derived by CCED1; the layout does not change it.
- With Γ → 1 the slot holds the recency-weighted, key-weighted mean of what followed moments filed in it.
- With a floor, the lived deviation is shrunk toward W₀ by the ratio of forgetting to writing. ED4's table of residuals applies unchanged: 0.006 % to 57 % of the lived deviation lost, by floor and slot use.
- Because the gain counts lived time, h̄ per lived second is the same at decimation 1, 2 and 3.

**Delta form.** It is an LMS regression per row on the delayed keys, with forgetting toward W₀. Its fixed point is the recency-weighted least-squares solution, wherever the key covariance is well conditioned (ED1's GDN identities).

**Extinction, order and content (both forms).**
- A regularity that stops is overwritten by what comes instead, at the slot's gain. An expected burst that does not come writes the quiet that came. No rule names omission.
- Keys come from her state, so the same outward moment is filed differently in different inner contexts.
- The write is order-dependent: later moments overwrite.

**Under a keep level.** An entry with |M − W₀| ≥ λ_k no longer moves.
- A lived window whose deviation from a slot's population entry is at least λ_k writes that slot at full key share (gain 1 × k̂_j).
  - For the top slot of its key (k̂_j = 1) the entry becomes V exactly, and is then held.
  - For a slot the key touches less (k̂_j < 1) the entry moves part way and is held only if it crosses λ_k.
- Lived values beyond λ_k that recur and land in the same slot accumulate there the same way. Such an entry is also held.
- So "kept" means: **a lived window at least λ_k from the population's expectation was filed here with full share**, once or by accumulation. The write logs record which, per kept entry (§7).

### 2.3 Bounds that say something at any floor, clock, absence and keep level

**(a) The map, slot form.** Each step is a convex combination of the old entry, W₀ and the new value:
- the decay factor max(Γ, κ) ∈ (0, 1];
- h ∈ [0, 1], because η, σ, m, (1 − κ) ∈ [0, 1] and k̂ ∈ [0, 1]^K;
- pooled closings are one write, with a key on the simplex.

By induction from M = W₀,

  min(W₀_pj, min_τ V_p,τ) ≤ M_pj,t ≤ max(W₀_pj, max_τ V_p,τ)  for every t,

- for every floor including 0, every `absence_clock`, every gap length, every `partner_drain`, every keep level and budget, and every order of steps. Kept entries hold a value that was already inside the hull.
- chk.py ran 10⁵ random sparsemax writes with random gates, Student-t values, random keep levels and budgets, and found no violation.
- **In numbers:** at the harness's clip ±2ℓ (CCED2 G1), |M_pj| ≤ max(|W₀_pj|, 2ℓ): 16 at ℓ = 8. At ℓ = ∞ it is the largest lived bin mean, which is finite on finite data. QC-flagged frames enter as presence 0.
- The recall Mk is a convex combination of entries, so it obeys the same bound. So do the guess correction R_{δt}Mk and the drive QMk, up to ‖Q‖.

**(b) The map, delta form.**
- Per row, the error path's Jacobian is J = I − η̃ m D k̂ (D k̄)ᵀ, with D = diag(1 − κ_p·).
- Since k̂ = k̄/‖k̄‖∞, D k̂ (D k̄)ᵀ = D k̄ k̄ᵀ D / ‖k̄‖∞ is symmetric and positive semidefinite, with norm ‖D k̄‖₂² / ‖k̄‖∞ ≤ ‖k̄‖₂² / ‖k̄‖∞ ≤ ‖k̄‖₁ = 1 (ED1's no-reflection argument).
- So J is symmetric with eigenvalues in [0, 1]: no reflection, and a contraction along the key.
- This is why the delta recall runs over unkept entries only. With the full recall and a keep mask, J = I − η̃ m D k̂ k̄ᵀ is not symmetric: its eigenvalues stay in [0, 1], but its norm can exceed 1 (1.14 in chk2.py).
- The delta form has no hull bound. ED4's counter-example (M = (1, −1), k = (½, ½), V = 1 reaching (2, 0)) holds. Its scale is bounded by the forgetting toward W₀ and the contraction; ‖M − W₀‖ against stream length is logged and gated.
- **The price of the restricted recall:** a row whose top slot is kept is fitted by its unkept slots as if the kept value were absent. The read then adds both.

**(c) The present state.**
- Let d_max = sup_t ‖B x_t + Q M_{t−1} k_t‖∞. Every mode obeys |z_i,t| ≤ |a_i| Z + (1 − |a_i|)(c_C Z + d_max) when Z bounds both seats. So the ball ‖z‖∞ ≤ max(‖z₀‖∞, d_max/(1 − c_C)) is invariant (ED4 §2.3b, re-derived by CCED1).
- d_max is finite and set by θ, the clip and the row settings:
  - e is bounded by the score's peak (ν + 1)/(2√ν): 1.06 at ν = 2, about ℓ/2 at ν = ℓ²;
  - at "off", e is bounded by the residual over σ_min;
  - u is LayerNorm output;
  - M is bounded by (a), or for the delta form by its logged norm.
- d_max does not depend on Δ, the floors, the clocks or the gap length. The gate logs ‖z‖∞/d_max.

**(d) A day-long absence (harness v3).** On the gap step: π = 0; m = 0 on every row; e = 0; the schedule invalidates every ring record before the gap.
- **z ← a ⊙ z.** Each mode keeps its content at its own rate over δt̃⁰, decided at the last frame before the gap. Splitting a gap into substeps with rates held gives the same result.
- **M ← W₀ + max(Γ, κ) ⊙ (M − W₀).** Each row's lived part relaxes toward W₀ over δt̃. Kept entries are held, unless the `keep_vs_drain` sub-row lets `partner_drain` reach them on his rows (§8). This step is also exact under any split.
- After a day, modes initialised at damping times up to a day keep about e^{−1}. LN rescales what survives. If nothing survives above LN's ε, the key is the learned default sparsemax(b_k/T). Both regimes are in training, because gaps are sampled to a day.
- **Numerics:**
  - The phase ω·Δ is reduced in float64, mod 2π, before the complex exponential.
  - exp of a large negative argument underflows to 0, which is the right limit.
  - The ring's float64 times live only in the precomputed schedule, on the CPU side (CCED2 G3).

---

## 3. Training data and objective (harness v2, v3 and the v4 items CCED2 named)

### 3.1 Data

- **Corpus.** Seamless Interaction, `official_split = train`, both people, through the loader's per-person fields at 100 ms, served by EB6's session cache and stream iterator.
  - A stream is one session, its interactions in a fresh random order each epoch, with one gap step between them.
  - Validation and test: `eval_disjoint` and the person-disjoint `v3_split` test.
  - Similar two-person corpora count only if extracted by the same pipeline. Nothing is scripted or simulated.
- **Absence law (one for every entrant):** δt_gap = 0 with probability 0.1, otherwise log-uniform on [10 s, 1 day]. Carry gain is reported per gap decade.
- **Frame-rate dropout:** decimation k ∈ {1, 2, 3} **drawn per stream per epoch** (CCED2 G2a), plus a 2 % jitter drop, `drop_mode = aggregate`. Then at most two moments close per bin and step. ED1's pooled closing rule covers any number (G2b), with its backlog path tested and almost never taken.
- **The closing schedule is precomputed per chunk** (CCED2 G3): idx, w, ΔT, validity, V and m, vectorised, before the forward pass and outside autograd. It depends only on dt, gap, reset, fidx and the cache. The key logits are an append-only chunk tensor: the previous chunk's last 640 records, detached, then this chunk's, attached. No mutable ring lives inside the checkpointed step.
- **One `innovation_bound` draw per stream, owned by the harness** (CCED2 G1): ℓ ∈ {∞, 8, 4, 2} with p = (0.4, 0.2, 0.2, 0.2), and the data clip ±2ℓ on inputs, values and loss targets.
  - EE3 maps ℓ to ν by a fixed function: ℓ finite gives ν = ℓ².
  - At ℓ = ∞, a design-local sub-draw (½ each) chooses between the learned ν and off (ν = ∞).
  - So the five settings {off, learned, 8, 4, 2} each get 0.2 of streams.
- **Her live sources:** the recogniser path for her words and text, the same as his (CCED2 G7; table in §8).

### 3.2 Objective

EB6's common loss with the v2 amendments, plus ED4's logged term:

  L = L_pred + β Σ_d max(λ_fb, KL_d) − α · InfoNCE + L_next

- **L_pred:** the masked likelihood of both people's 69 channels and the words group, at horizons τ log-uniform on [0.1, 30] s, from the shared 64-d code of r_t = LN(z^her_t).
  - The H1 shared linear path from r_t sits outside the bottleneck. Results are reported with and without it.
  - 60-s lookahead (H4). Bottleneck noise goes on the decoder input only, never on the state path.
  - Headline numbers are at ℓ = ∞; the other levels are robustness (CCED2 ED1-m3).
- **L_next:** per seat, the **Student-t negative log-likelihood** of the other's next 65 live features under (μ̂, ŝ, ν_fit) of line (1).
  - It trains G, W₀'s guess rows and the map's use, and it fits ν_fit.
  - Under the "learned" setting, e is then exactly the whitened score of the density that L_next fits: e = −σ̂ · ∂ log p_t(o)/∂μ̂. That is the name CCED1 asked for.
  - ν_fit is fitted on QC-clean frames only, because QC-flagged frames are presence 0 (CCED3 G1). The score weight on QC-clean residuals above 4 SD is logged separately from all residuals.
  - L_next is logged separately. Every comparison uses L_pred.
- **Harness v3 (F2):** EE3 is also reported once with L_next off, against the GRU.
- Targets are cut at the end of each interaction. Values are cut likewise, and the ring is invalidated at the gap, so nothing written spans two interactions.

### 3.3 How slow rates and far keys get gradient under 60-s truncation

- **Slow rates.** Within a 600-step chunk, the gradient of a slow rate r through Γⁿ is about −nδt Γⁿ. It cannot tell a day from a week. The informative path is the **gap step inside a chunk**: there ∂Γ/∂ log r = −δt̃ r Γ, which is of order 1 whenever δt̃ r is. Gaps are log-uniform from 10 s to a day, so every rate between about 1/day and 1/(10 s) meets gaps that inform it. Each stream's first chunk starts at a random offset, so gaps fall anywhere in a chunk.
- **Far-bin keys** (CCED2 ED4-m3).
  - A moment's 15–60-s bin closes up to 600 steps later. At decimation 1, only a chunk's first moments get attached key gradient from bin 6; at k = 2 and 3, a third to two thirds.
  - W_k is trained mostly by reads, which use the same slots, and by the near bins.
  - Three remedies, in order of cost:
    1. the far-bin encoder gradient is logged **per decimation**;
    2. the paired L = 1,200 run;
    3. ED1's `delay_source = trace` flag, an arm that targets the present frame through multi-scale traces and needs no ring.
- **What is still not trained:** rates slower than a day, and true session order and spacing (Seamless does not record them).

### 3.4 Why this objective makes her state carry what the Principles ask

- **Anticipation acquired by living, to a minute.** M pays only by making later forecasts better, through the drive and the guess. The loss rewards a map whose slots hold what followed moments like this one for both people up to 60 s, and rewards that this improves over a session and survives gaps. Nothing names what is anticipated.
- **What lasts is defined against the population.** W₀ is shared by everyone; only M − W₀ is about this pair. In the slot form it is bounded by what was lived.
- **Others through her own body (Principle 3).** Both seats run one law. Her model of him is her seat run on his features. Her map's other-person rows hold his lived futures in her body's channel coordinates. Mirroring can emerge and is not prevented (D171). The lag correlation of her forecast with his past features is measured, not prevented.
- **Surprise is what this life did not expect.** The map's next-frame rows sit in the guess, so her state is moved less by what she has come to expect of him. That is habituation reached by a learned map, not by a rule.
- **Predictive sufficiency** (the harness's bottleneck) keeps in z only what predicts. Clusters of predictively equivalent states are where unlabelled categories could form (X3 D3).
- **Nothing optimises his face or engagement (Principle 6).** Every term is a proper score or a discrimination of a real future.

**Honest limits.**
- Sessions are about 30 minutes, with about 1.2 sessions per person. Retention beyond a day is extrapolated.
- Seamless has no body, so no valence and no need are trained; the need port is zero and frozen.
- Partners co-vary mostly at turn level. The bins say only where minute-scale structure could be held.
- Keep levels are trained only on Seamless's extremes, which are mostly tracking glitches or loud moments. A level is a promise about the mechanism (what is held), not about which moments the data will offer.

---

## 4. Comparison with existing operations

**ED1's code base (EE1), the J-B identity.** Line (3) is ED1's map with `second = none`, in its layout, read only by an SSM. Exactly:
- **delta form**, `maps = one`, keep unset, with ED1's write cap and seat share (code flag `write_cap = ell`): line (3) is **ED1's GDN-γ** (setting S with τ = 0);
- **slot form:** it is the `write_form = slot` setting the EE brief assigns to EE1;
- **what EE3 adds to that map:** a reader. Keys come from an SSM's state rather than a feedforward context. The read is silent, into an in-loop guess and a drive, rather than into the H1 path. Two seats are coupled through C̃.
- So **EE1 with `second = none` and EE3 with the same write form differ only in the reader**. That comparison is clean, and it is reported (§7, baseline 10).

**Neural Turing Machine** (Graves, Wayne and Danihelka 2014, through research/graves-2014-neural-turing-machine.md). NTM writes M_t(i) = M_{t−1}(i)[1 − w_t(i)e_t] + w_t(i)a_t.
- The slot form is this write with a_t = e_t ⊙ V_t: the add tied to the erase. The tie is what makes every step convex.
- What line (3) adds:
  - keys delayed per row block, so a moment's future is written once it has happened;
  - elapsed-time decay toward a trained population map;
  - gates set by a recurrent state;
  - an operator mask that holds chosen entries.
- What it lacks: NTM's location addressing, which it does not need.

**Gated Slot Attention** (eq. 6, as CCED1 read it: K̃_t = Diag(α_t)K̃_{t−1} + (1 − α_t) ⊗ k_t). The slot form is a coupled-gate slot update whose per-slot input gate is η m k̂_j. Two things differ: its values are lived futures written late, and its fixed point is W₀ rather than 0.

**Gated cells (LSTM, GRU, sLSTM).** Entry by entry, the slot form is a GRU update with the update gate factored as row gain × delayed slot key, and a candidate that is lived data. A gated cell of width C holds C numbers and no binding of context to outcome. This holds 2 × P × K = 232,960 bindings per stream.

**S4, S4D, LRU, Mamba.**
- Line (2) with M = W₀, C = 0 and Δ fixed is LRU's normalised diagonal form. The clock is set by the state, not by the input.
- **The slot form of line (3), keep unset, is an elementwise selective SSM over P × K channels:** transition (1 − H) ⊙ Γ, input H ⊙ V. With gates and keys from the current input it is a Mamba-form diagonal recurrence and runs as a parallel scan. That is the **scannable nesting, now a decisive arm** (CCED1 ED4-m3; §7).
- The keep masks read the state, so the keep side is not scannable.

**Linear attention, fast weights, DeltaNet, Gated DeltaNet.**
- Ba et al. (2016) and GLA are additive, so their bound needs the decay. The slot form replaces a share of each entry, so its bound needs none.
- The delta form is Gated DeltaNet's write on targets V − W₀k̄, with delayed per-row keys and the gain over the key's largest entry. Its scannable nesting is GLA-form with value-row decay and a delta rule (chunkwise WY), named as such.

**Attention.** Softmax attention recalls any past frame exactly, at a cost that grows. Mk is a fixed-size read over slot means (slot) or a least-squares fit (delta) of what followed. It cannot recall a single moment exactly unless the keep row holds it: then one window per kept entry is recalled exactly, in its slot.

**KalmanNet** (Revach et al. 2022). A learned recurrent gain on innovations; line (1) with Be has its shape. KalmanNet keeps no lasting content-addressed association and has no two tied seats.

**Titans, TTT.** These update a memory by the gradient of a memory-local loss. The slot form is the gradient step of ℓ_p with a per-entry step h ∈ [0, 1] in closed form; the delta form is the step of the recall's squared error. Here the memory's output is a guess and a drive, not a read-out.

**What none of them has in one operation:**
- one law in two seats, so he is read through her own body;
- evidence only as the predictive score, measured after her lived map;
- a stable coupled pair with a state-set clock;
- a silent, content-addressed map of what followed moments like this one over the next minute, written late, in which every slot-form write is convex;
- and an operator-chosen level at which a lived window is held rather than diluted.

**What EE3 can learn that ED4 cannot:**
- slot capacity of 128 slot means at sharp keys, or superposition under the delta form, decided on data;
- exactly ED1's map, so the reader can be compared at one implementation;
- a kept singular window.

**What ED4 had that EE3 drops:**
- the 68-channel rows (`head_xyz`);
- the three-bin paired default, now the gate arm `reach = 4`;
- the EC3-by-flags baseline (§5).

---

## 5. Ingredients (cited to the X-files) and what was left out

| Ingredient | Where | X-file entry (and through it) |
|---|---|---|
| One law in two seats, weight-tied | both seats | X2 I2; X1 S2; X3 A8 |
| Read him through her own body | shared G; her map's other rows | X1 R1 |
| Signed, bounded coupling between two bodies | C̃ in (2) | X2 I3 |
| Write by innovation | e, measured after the map | X3 B1 |
| Own acts as known input | u in x | X3 B3; X2 I24 |
| Presence as missing data | m in (1) and (3); π on gap steps | X3 B8 |
| Bounded-influence weight (the predictive Student-t score), ν learned or replaced | (1) | X3 B11 |
| Damped complex modes, normalised gain | (2) | X1 S4; X3 A2 |
| Log-spaced timescales | init of b_κ, b_Γ | X1 S5; X2 I4 |
| State-set clock | Δ | X1 U6; X2 I13 |
| Elapsed-time step; a gap is one step | δt̃⁰, δt̃, ΔT | X3 B7 |
| A silent part that changes response, not display | M read only by guess and drive | X1 S3 (its property) |
| Values filled in by what followed, written as each window passes | delayed keys, bins, `lived` | X1 S8 (in a map, as EB3 and ED1) |
| Keys stored as logits, recomputed under the current encoder | ring | X3 A7 |
| Per-slot correction toward the observation (online-EM step without the evidence count) | slot form | X3 B2 |
| Matrix fast-weight state with gated decay | (3) | X3 A3; X1 U1 (without its momentum line) |
| Population prior with per-person adaptation | W₀ and M − W₀ | X3 D4 |
| Learned forgetting rate per row, log-spaced groups | Γ | X3 B5 |
| Event-gated retroactive write; unwriting by what came instead | late write | X2 I9 |
| Need keys a read, never shifts a mean | need port (configuration) | X3 D6 (and X2 I23 for its caveat, §8) |
| Multi-horizon likelihood of both people | L_pred | X3 D1; X1 T1 |
| Contrast with a shifted partner | InfoNCE | X3 D2; X2 I31 |
| Predictive-sufficiency bottleneck | the harness's KL | X3 D3 |
| Habit prior named | her own-act rows of D_θ | X3 C2 |
| Affect as reads of the operation | §9 | X3 C4 |

**Outside the X-files:**
- NTM's erase-and-add write, through research/graves-2014-neural-turing-machine.md;
- sparsemax (Martins and Astudillo 2016), by name;
- the delta rule (Gated DeltaNet), by name;
- ED1's layout, closing rule and `lived` handle, by file;
- the keep side's form, from CCED3 ED4-m1 (a mask on the write fraction), placed on the record's keep-or-dilute question (report.md's open list: rounds AB and AC).

**Left out, on purpose:**
- **Certainty per association** (EE1's setting C, ED2), **the yield** (setting S) and **an exact store with replay** (ED3/EE2). Each is a further assignment here. ED4 ⊕ ED2 was refused at four assignments (CCED3).
- **A learned blend between the write forms.** It would add a quantity to line (3); the comparison chooses.
- **EC3's surprise-valued Hebbian write and the EC3-by-flags baseline.** Both CCED1 and CCED2 closed EC3's objections through ED4's default. EC3's three bins are not ED1's edges, so exact flags would leave the layout. This saves its gate run.
- **The participation-ratio read correction and the evidence clock φ.** Both belong to certainty, which EE3 does not accumulate. The write gain already counts lived time ΔT, so overlapping far-bin windows are an exponential average in lived time, not repeated evidence.
- **Momentum on M**, regime posteriors, energy descent, unitary transport, and everything on the X-files' dropped lists.

---

## 6. Forward pass (≤ 30 lines, shapes)

```python
# b streams; seats 0 her, 1 him, sw=[1,0]; n=320 complex modes; map [b,2 seats,7 bins,130 rows (own 65, other 65),K=128]
def ee3_chunk(X, Pr, U, q, dt, dt0, dtw, gap, c, ss, sch, st):   # X,Pr:[b,L,2,65] per person; sch: precomputed schedule
    z, M, LG = st                     # z:[b,2,n] complex; M fp32; LG:[b,640,2,K] past key logits, detached
    Ct = c_C*C/clamp(C.abs().sum(1).max(), min=1); Zs = []
    for t in range(L):                # fused step; checkpoint every 25 steps; custom backward for map_step
        lz = LN_z(ri(z)); h = cat(lz, c[:,None].expand(-1,2,-1), -1)                # [b,2,652] from state t-1
        lg = W_k(lz); LG = cat(LG, lg[:,None], 1); k = sparsemax(lg/T)             # record of moment t-1; key [b,2,K]
        Gm = exp(-dtw[:,t]*maximum(epsW(c), softplus(rg(W_G(h)) + b_G)))            # [b,2,7,130] retention per row
        idx, w, dT, V, m = sch[t]                                                   # [b,7,4] x2, [b,7], [b,2,7,130] x2
        eta = 1 - exp(-dT[:,None,:,None]*softplus(rg(W_eta(h)) + b_eta))            # gain over the lived time behind it
        Kb = einsum('bhi,bhisj->bshj', w, sparsemax(gather(LG, idx)/T))             # pooled delayed keys [b,2,7,K]
        rd, M = map_step(M, k, W0, Gm, eta, m*wf(c), V, Kb, lam_k(c), n_k(c))       # eq 3 and the read M_{t-1}k_t
        mh, s = G(cat(lz, phi(dt[:,t]), -1)).view(b,2,65,2).unbind(-1)
        mh = mh + R_dt(rd, dt[:,t]); s = ls_min + softplus(s - ls_min)              # the map's next rows; scale floor
        Xt = X[:,t].clone(); Xt[:,0] = where(ss[:,t,None], dec_her(lz[:,0]).detach(), X[:,t,0])  # her person only
        r = (Xt[:,sw] - mh)*exp(-s); nu = nu_row(c, nu_fit)                          # the row replaces nu; inf = off
        e = Pr[:,t,sw]*k4_evid(c)*where(isinf(nu), r, (nu+1)*r/(nu+r*r))           # eq 1  [b,2,65]
        x = cat(U_of(Xt, U[:,t], c), e, q[:,t]*k4_q(c), -1)                         # [b,2,197]
        D = dt0[:,t,None,None]*softplus(W_D(h)); pi = (~gap[:,t]).float()[:,None,None]
        a = cexp_phase64(omega*D, -maximum(eps(c)*dt0[:,t,None,None], D*softplus(b_kap)))
        z = a*z + (1-a.abs())*pi*(z[:,sw]@Ct.T + x@B.T + Q2(Q1(rd.view(b,2,7,130)).flatten(-2)))   # eq 2
        Zs.append(z)
    return stack(Zs, 1), (z, M, LG[:,-640:].detach())  # r_t = LN_z(ri(z[:,0])) -> harness W_z, VIB, D_theta, H1

def map_step(M, k, W0, Gm, eta, m, V, Kb, lam, nk):   # reference for the fused kernel; one program per (b, seat, bin)
    rd = einsum('bshpj,bsj->bshp', M, k)                                       # read before the write: M_{t-1} k_t
    D = M - W0; kap = D.abs() >= lam                                           # kept entries, from the state itself
    Mb = W0 + maximum(Gm[...,None], kap.float())*D                             # relax toward W0; kept entries held
    Kh = (Kb / Kb.amax(-1, keepdim=True).clamp_min(1e-12))[:,:,:,None,:]       # key over its largest entry (0 if none)
    sig = ((V[...,None] - W0).abs() >= lam) & (kap.sum(-1, keepdim=True) < nk) # singular target within the row budget
    H = (~kap) * m[...,None] * maximum(eta[...,None], sig.float()) * Kh
    E = Mb if FORM == 'slot' else ((~kap)*Mb*Kb[:,:,:,None,:]).sum(-1, keepdim=True)   # own entry | unkept recall
    return rd.flatten(2), Mb + H*(V[...,None] - E)
```

**Helpers.**
- `sch[t]` comes from the precomputed closing schedule (§3.1). Rows with no closing have m = 0 and V = 0.
- `rg` broadcasts 14 row-group gates over 65 channels and adds the per-row bias.
- `wf(c)` builds the write factors in each map's seat order: `self_write` on rows holding her features (her map's self rows, his map's other rows), and `k4_write` per group on rows holding his.
- `nu_row` returns ν_fit (learned), ∞ (off) or ℓ².
- `dec_her` is the harness decoder's 0.1-s mean of her features from her current code (her renderer path), detached.
- `k4_evid` and `k4_q` zero his groups under the strict K4 reading.
- `cexp_phase64` reduces the phase in float64.
- On a gap step every input and mask is 0, `pi` = 0, and dt0 and dtw carry the configured clocks (`absence_clock`; `partner_drain` on his rows).
- The `keep_vs_drain` sub-row (§8) clears `kap` on his rows on gap steps when it says the drain reaches kept entries.

---

## 7. Training recipe, baselines, ablations

### 7.1 Initialisation

- b_κ: damping times log-spaced over 0.1 s to 1 day. ω: half 0, half log-spaced in [0.1, 4π] rad/s.
- W_Δ = 0 and b_Δ = softplus⁻¹(1), so Δ = δt at the start.
- b_Γ: retention log-spaced over the 14 row groups, from 1 min (bin 0) to 1 day (bin 6); row biases 0; W_Γ = 0.
- b_η: a gain rate of 0.2/s, so η ≈ 0.02 per 0.1 s of lived time; W_η = 0.
- W_k orthogonal. T from the pre-run (§2.1): median support 2 (slot) or 8 (delta).
- W₀ = 0 (the train-split mean of standardised features) plus noise of 0.01.
- Q at 0.1/√336 scale; C × 0.1; c_C at 0.45 of its 0.9 ceiling.
- ν̃ so that ν_fit = 4.
- M = W₀ at each stream start.

### 7.2 Recipe

- **Streams and chunks:** B = 128 session streams (B = 256 with the fused backward if the measured peak allows), truncated BPTT over **L = 600** steps, with state (z, M, logits) carried and detached at chunk boundaries.
- **Paired long run (H5):** L = 1,200 for the better write form, with the GRU's paired run from the harness.
- **Configuration sampling per stream (§8), all given in c:**
  - `innovation_bound`: the harness's ℓ draw with EE3's sub-draw at ∞ (five settings at 0.2 each);
  - `keep_singular`: λ_k ∈ {∞, 8, 6, 4} SD with p = (0.4, 0.2, 0.2, 0.2), and n_k ∈ {1, 4, 16} uniform when λ_k is finite. A level above the stream's clip 2ℓ is inert, and the logs say so;
  - `k4_write` per group from {0, ½, 1} (all ones with p = 0.5), with the strict bit at p = 0.2;
  - s_self uniform on [0, 1];
  - ε on {0, 1/day, 1/h}; ε_W on {0, 1/day, 1/h, 1/10 min}.
- **Scheduled sampling (her person only):** with a probability ramped from 0 to 0.25 per step, her observed features are replaced by the harness decoder's 0.1-s mean of her features from her current code, detached. It is a draw from the decoder only on streams whose renderer row is "draw".
- **Optimiser:** AdamW; lr from the gate ({10⁻³, 3·10⁻⁴}); cosine schedule with 1,000 warm-up steps; weight decay 0.01, none on ω, b_κ, b_Γ, b_η, ν̃, W₀ or T; gradient clip 1.0; bf16 matrix products; fp32 recurrence, map and sparsemax logits.
- **Curriculum:** (1) single interactions for the first 15 % of steps; (2) chained sessions with the absence law; (3) the paired L = 1,200 run. A failure is located by stage.

### 7.3 Gate (CCED2 G9's rule: three passes over 2 % of sessions, about 6 % of an epoch, capped at 2 h)

**Alive conditions:**
- ‖M − W₀‖ per row group flat against stream length in the slot form (a rise is a bug), and within EB6's 10× rule in the delta form;
- ‖z‖∞/d_max < 1;
- more than 16 slots in use, with median support between 1 and 3 in the slot form;
- non-zero far-bin encoder gradient at each decimation;
- the backlog never above 2 records;
- the first step after a reset and after a gap finite, with finite gradients (unit test);
- the kept share at each λ_k under 5 % of entries per session, with kept entries split into one-write and accumulated.

### 7.4 Baselines it must beat

EB6's harness: the same E_in, D_θ, H1 path and carried state, a core within ±10 %, and the v3 absence law for all.

1. Persistence and a per-channel linear AR (floors).
2. GRU (two seeds).
3. sLSTM.
4. Mamba-2.
5. Gated DeltaNet.
6. Whole-session Transformer (the upper bound for recall), with the Transformer-XL control.
7. KalmanNet-style: a GRU fed EE3's e (without the map's guess rows) and no map.
8. **Scannable nesting, decisive (CCED1 ED4-m3):** G, Δ, Γ, η and k from the current input only; keep unset; line (3) as an elementwise selective scan (slot), or as GLA-form with a delta rule (delta). The gap measures the worth of state-set gates.
9. **No lived map, decisive** (η ≡ 0, so M ≡ W₀). The population map is still read by the key; nothing of this pair is kept. The gap measures the worth of living.
10. **EE1 with `second = none` and the same write form** (the J-B reader comparison): the same map, read by EE1's context MLP and H1 path rather than by the SSM. It is reported, not used to decide.

Baselines 1–7 are the harness's shared runs (EE6).

### 7.5 Decision rule (pre-registered)

1. EE3 in the slot form counts only if it beats baseline 9 on L_pred at 2–30 s on interactions k ≥ 2, by more than both twice the across-seed SD and the bootstrap half-width. Otherwise it is scored as baseline 9.
2. The delta form against the slot form, by the same test. If neither wins by that margin, the slot form is kept, for its bound. That tie-break is written now.
3. The gap to baseline 8 is reported with its interval.
4. Results are reported with and without the H1 path, at the seven bin windows, with L_next off against the GRU (F2), and at ℓ = ∞ for the headline.

### 7.6 Ablations, each with its prediction written now (Principle 5)

| Removed or changed | Predicted change |
|---|---|
| No lived map (η = 0) | Loses at 2–30 s on k ≥ 2. The loss grows with interaction index and shrinks with gap decade. Little difference at 0.1 s |
| Delta form against slot | Wins only if slots must superpose: most at small K or with diverse sessions. Its ‖M − W₀‖ rises with stream length where the slot form stays flat; more spread across seeds |
| Slot form at ED1's T (support 8) | 2–30-s gain on k ≥ 2 shrinks; the Jensen gap (Σk(V − M_j)² against (V − Mk)²) widens; slot entropy is higher |
| `maps = one` | Equal or better at 0.1–2 s (twice the writes); worse on eval-disjoint people if the seats' slots collide (seat overlap > 0.2) |
| No guess rows (R_{δt} = 0) | L_next and ‖e‖² worse late in sessions; small L_pred loss at 0.1–0.5 s; none beyond 5 s |
| No drive read (Q = 0) | Loses at 0.5–30 s, where only the drive carries anticipation into the state |
| `value0 = residual` | L_next better late in sessions; L_pred equal |
| `reach = 4` (bins to 2 s) | Equal at ≤ 2 s; loses at 5–30 s on k ≥ 2 if minute-scale regularities are in the data |
| W₀ = 0 | Worse 2–30-s L_pred on the first interaction of a session; little difference later |
| Γ constant per row | Worse late-session NLL after the context changes |
| ε_W at 1/10 min against 0 | Carry gain falls in the gap decades above 10 min; no change below |
| s_self = 0 | Her own-row forecasts at 2–30 s worse late in sessions |
| M in the H1 path (`map_h1 = on`) | Measures what silence costs. If it wins, silence is a stated price |
| Keep level 4 SD against unset | L_pred equal within the margin (kept entries are few). At kept slots, the read's deviation from W₀ stays at its kept value across gaps of every decade where the unset run's decays |
| n = 16, K = 8 (CCEC3 G4) | Carry gain over the no-map nesting vanishes on diverse sessions and survives on homogeneous ones; the participation ratio of z falls below 8 |
| Untied seats; C = 0; ν = ∞ fixed | Worse on eval-disjoint people; his seat stops improving her self-prediction; worse on low `face_present` frames |

**Measures:** EB6's list, plus:
- carry gain per gap decade;
- write size by bin over a session;
- the lag correlation of e with past slot occupancy (it should fall over a session);
- the lag correlation of her forecast with his features 0.5–5 s earlier;
- slot-usage entropy and support size;
- the kept share and its split;
- the score weight on QC-clean residuals above 4 SD;
- wall time per epoch and live µs per step.

### 7.7 GPU-hours (estimates on one 24-GB card, at 0.65–1.3 h per epoch)

| Phase | What | GPU-hours |
|---|---|---|
| 0 | T pre-run; unit tests (exact nestings, hull bound, the delta Jacobian, gap = substeps, first step finite, closing schedule leak test); fused kernel against the reference | ≈ 0.2 |
| 1 Gate | slot and delta at 2 lrs each, no-map, scannable (slot and delta), `maps = one`, ED1's T, softmax keys, `value0 = residual`, `reach = 4`, `map_h1 = on`, trace arm, L_next off: 15 runs at ≈ 0.08–0.12 h | ≈ 1.2–1.8 |
| 2 Full, 1 seed, 1 epoch | slot, delta, no-map, scannable (the winning form's), L_next off (the better form) | ≈ 3.3–6.5 |
| 3 Seeds (2 more) | the better form and the no-map nesting | ≈ 2.6–5.2 |
| 4 Paired long run | the better form at L = 1,200 | ≈ 0.7–1.3 |
| 5 Evaluation | bin windows, carry gain per gap decade, kept-share reads, lesions | ≈ 1 |
| **Total** | | **≈ 9–16, central ≈ 12** |

- **Pre-registered triggers, from the shared reserve:**
  - a full run of `maps = one` (+0.7–1.3 h) if the gate's seat overlap exceeds 0.2 (ED1's trigger);
  - full runs of the trace arm (+0.7–1.3 h) if the far-bin encoder gradient is dead at the gate.
- **Against ED4's 23–25 (lean 15):** smaller, from G9's gate rule, from dropping the EC3-by-flags baseline and the separate three-bin default, and from the fused step.
- The delta form's full run in the first wave is inside the total (CCED1 S1, repair 2).

---

## 8. Configurations the operator chooses (no switch decided)

"Trained" means sampled per stream and given in c, so one set of weights serves every setting.

| Configuration | Settings | Switch it sits beside | How training prepares for every setting |
|---|---|---|---|
| `absence_clock` (δt̃⁰, and δt̃ on all rows) | raw δt; scaled α·δt; stopped (0) | **`own.time`** | the v3 absence law; the clock enters exact decays, so any setting uses trained rates |
| `partner_drain` (extra δt̃ on gap steps) | none; a configured extra time; full (his rows to W₀) | **`mourn.drains`** | not trained (no partner is lost in Seamless). **Its object is something of his alone:** the rows holding his features in both seats' maps (her map's other-person block, his map's own block), whose values are only his features. The effect is exact given the rates, and it returns those rows toward W₀, the state every stream starts in. A separate row from `own.time`, never merged |
| `partner_drain_scope` | his map rows; also his seat's slow modes of z | `mourn.drains` | as above |
| `partner_maps` (only under the `maps = one` arm) | one map: the drain's object is the lived part of the other-person rows, which mixes both seats' writes (ED1's statement); per partner: one map pair per partner over a shared W₀, his whole lived part | `mourn.drains` | per partner is the trained operation itself, since every stream has one partner |
| Damping floor ε (z), true floor | 0 or a rate | `own.time`-adjacent | sampled {0, 1/day, 1/h} |
| Retention floor ε_W (M), true floor | 0 or a rate | `own.time`-adjacent | sampled {0, 1/day, 1/h, 1/10 min}. **0 live is in distribution; the slot-form map stays bounded at 0** (§2.3a) |
| **`innovation_bound`** (the singular evening: how far one moment may move her) | **no default.** off: ν = ∞, no clip; learned: ν = ν_fit, no clip; ℓ ∈ {8, 4, 2}: ν = ℓ², which replaces the learned value, with the clip ±2ℓ on inputs, values and loss targets | the singular evening | the harness's single ℓ draw plus EE3's sub-draw: each of the five settings on 0.2 of streams; the clipped share logged per channel. **No other cap on one moment's evidence exists in EE3.** σ_min bounds a gain, not a size; h ≤ 1 bounds a fraction, not a size |
| **`keep_singular`** (the singular evening: keep or dilute) | **no default.** unset (λ_k = ∞): every moment writes at the learned gain and is diluted by later moments and decay. A level λ_k with a row budget n_k: a lived window at least λ_k SD from a slot's population entry writes that slot at full key share, and an entry beyond λ_k is held (no overwrite, no decay) | the singular evening (AB3's question; AC2's keep-or-dilute) | λ_k ∈ {∞, 8, 6, 4} SD, n_k ∈ {1, 4, 16}; the kept share and its split logged |
| `keep_vs_drain` (sub-row of `keep_singular`) | on his rows: kept entries exempt from `partner_drain`, or the drain reaches them | the singular evening × `mourn.drains` | not trained (no drain in Seamless); exact given the rates either way |
| K4: `k4_write` | per group (face, head, voice, **words**) ∈ [0, 1]: whether his features of that group write the rows holding them, in both seats' maps. At 0 they still condition the state and the key | K4 | sampled per group {0, ½, 1} |
| K4: `k4_evidence` (strict) | off; on: his groups whose `k4_write` is 0 are also removed from her e, from her q (his `vad_live`, and his `stt_word_emits` for the words group), and from his seat's own input u | K4, K4b | sampled (p = 0.2) |
| `self_write` s_self | [0, 1] on rows holding her features | ϑ_N-adjacent | sampled uniform |
| `need_acts_stored` (ϑ_N) | the live values of her rows (her map's self rows, his map's other rows): her need-free act, her realised act, or a mix (`lived`'s source argument) | **ϑ_N** | none (no need in Seamless) |
| `need_query` (the need port) | none; G_need d_t added to the logits of the **read** query only (drive and guess), never to the write key or a value (X3 D6); or precision scaling of e by need | Principle 6 | zero and frozen on Seamless. **Caveat (CCED3 ED4-m3):** the precision option is allowed by X3 D6 ("need may scale precision or key a read") but lets need into the carried state z, against X2 I23 ("the carried state never reads the deficit"). It is an option the operator may choose with that caveat beside it; the read-query option does not touch z's write |
| Renderer | mean or draw | — | the scheduled sample follows it per stream |
| Text lag / live text | EB6's live-rebuilt text or lagged released text | live parity | as EB6 |

**Architecture constants, not configurations:** the coupling ceiling 0.9; σ_min = 0.05 SD; ν's floor 2; the layout (frozen); n. **Arms the comparison chooses, not switches:** `write_form` (slot | delta), `maps` (two | one), `key_map` (sparsemax | softmax), T's starting support, `value0` (lived | residual), `reach` (7 | 4), `map_h1` (off | on), `delay_source` (ring | trace), `write_cap` (none | ell, for the exact ED1 identity), `gap_drive` (off | held).

### K4's word clause, mapped to the readings on record

The record is constraints.md, K4 and K4b; problem-internal-state.md, whose table records K4's replacement under D172; report.md round CB, where whether strict K4 still binds is the operator's open question; round CH (CCH3: the word clause has two readings); and round CI (CCI1, CCI3: a third, broader reading must be labelled). CCED3 G2 asked every design to use ED4's wording; it is kept, adapted to the frozen layout's words row (channel 64, the live speech row).

| Reading | Setting in EE3 |
|---|---|
| **(i) learning only** (on record) | `k4_write[words] = 0`: his speech row is never written, in either seat's map. His live text and emissions still enter his E_in and q as conditioning |
| **(ii) learning and the value of acts** (on record) | as (i), and nothing more is needed, **because EE3 values no act**. Said so, not hidden |
| **Broader, outside the record's two readings, labelled as broader** | (a) `k4_evidence` with the words group, plus his live text removed from E_in (a harness flag sampled with the strict bit): it stops conditioning on his words. (b) ED1's `w_other_words = 0` (his words removed as a loss target): it stops her learning how he speaks. Neither is a reading on record |

### Her own side, live (harness v3, F3): one named source per channel

| Her channel | Training source | Live source |
|---|---|---|
| `face_bs` (52), face presence | MediaPipe ARKit means; share of frames with a face | the renderer's commanded ARKit weights, averaged per 100-ms frame; 1 while her face is shown |
| `head_deg` (3), and `head_xyz` in E_in | MediaPipe pose | the renderer's head pose through the per-person calibration (spec M1) |
| `voice` (9, incl. `vad_live`) | engine/boundary/voice.py `frames` on her audio | the same `frames` on her Kokoro output, taken digitally before the speaker |
| live speech row, live text | the live recogniser on her audio | the same recogniser on her Kokoro output (CCED2 G7), so the emission delay matches training |
| Mimi codes (E_in) | Mimi on her audio | rustymimi on her Kokoro output (parity unmeasured, spec M7) |

**Her voice in his microphone (F4).** If her synthesized voice leaks into his microphone, his voice columns, emissions and Mimi codes contain her. Two things break: her seat counts her own voice as surprise about him, and her map's other rows store her voice as his. The Mac parity check measures his channels while only she speaks, with engine/boundary/aec.py's LiveAEC on. A presence mask on his voice channels during her speech is the measured remedy, a data-quality mask like the QC flags. It is not decided here.

### The singular evening, both sides

- **Dilute side** (`keep_singular` unset).
  - With `innovation_bound` off, one very large moment moves z by its whole score.
  - It writes into the slots its key touches at the row's learned gain.
  - It lasts as long as those rows' Γ keeps it, and until later moments filed in the same slots replace it.
- **Keep side** (a level λ_k).
  - The windows of that moment that depart from the population's expectation by at least λ_k are written whole into the slot its key names first, and held there. That slot's read recalls them across every later moment and every absence, unless the operator lets the drain reach them on his rows.
  - Which slot, and therefore which later contexts recall it, is learned: it is the key her state formed at that moment.
  - The level and the budget are the operator's. They replace the learned gain for those entries, rather than multiplying it.
- **What the keep side cannot do.** It keeps windows, not the moment's whole minute.
  - A far bin's 45-s window mean rarely departs by λ_k even when its first second did, so kept entries will lie mostly in the near bins.
  - It keeps per entry, so a slot can hold kept and unkept rows side by side.
  - An exact copy of the whole episode is the store designs' (ED3/EE2).
- Neither side is the default. Both are trained.

No switch is decided, and no fixed text for Claude is proposed.

---

## 9. Label-free reads, habit prior, handles (nothing decided)

**Reads** (Principle 2; never set, driving nothing):
- innovation energy ‖e‖², after the map;
- the mean clock Δ̄;
- the write size per bin (how much she is learning now, and at what reach);
- the living share ‖(M − W₀)k‖;
- the anticipated drive ‖QMk‖ against ‖Bx‖;
- the kept share at the present key (how much of what this moment recalls is held).

No fitted probe stands for valence. Valence is defined only through a body port the operator may attach later (X3 C4).

**Habit prior.** Her own-act rows of D_θ at τ = δt are a population habit prior π₀ (X3 C2). What rewrites it by living is M, through the drive into z.

**Handles a later coupling with Claude could use** (Principle 4; nothing decided):
- R2-code from LN(z^her) (EB6 §7.2);
- R1-habit (her forecast of her own words);
- R3-hazard;
- the key k, with the living share and the kept share.

**R1-effect**, a score of her drafts by her forecast of his response, sits at **`seek.forecast` / L27, the operator's switch: listed, not proposed, not wired.** None of `send_snippets`, K9, Q36 or K4 is decided. No fixed text for Claude is proposed.

---

## 10. Every ED critic objection to ED4, and its repair here

| Objection (source) | Repair in EE3 |
|---|---|
| **The default write cannot superpose; at ~8-slot keys the map is a kernel smoother of slot means, not a regression; "error-correcting" means the slot's error, not the guess's; G must complement a changing map** (CCED1 ED4-S1) | All four repairs taken. (1) Sharper keys: T set for a median support of 2 in the slot form, learned thereafter, support logged and gated (§2.1). (2) The delta write runs in the first full wave with its own decision step and a pre-registered tie-break (§7.5, §7.7). (3) Stated plainly: the slot form corrects each slot's error; the delta form the recall's; neither the guess's (§2.1). (4) The arm `value0 = residual` for the bin-0 other rows (§7) |
| **The decay before the write can raise ℓ_p: the write descends the bound, the step need not** (CCED1, qualification) | Stated beside the descent claim (§2.1) |
| **m1: two maps, K = 64 and F = 68 are outside ED1's layout; J-B needs the map in ED1's code** (CCED1) | The layout is ED1's (P = 910, F = 65, K = 128, stored logits, 64-s ring, pooled closings). Two maps is ED1's `maps = two`; `maps = one` is the paired arm. Line (3) is ED1's map with `second = none`, exactly ED1's GDN-γ under the delta form with `write_cap = ell` (§4) |
| **m2: "error-correcting" in the title over-claims** (CCED1) | Retitled. The default is "slot-correcting", the arm "recall-correcting" |
| **m3: make the scannable nesting a decisive arm** (CCED1) | Baseline 8 is decisive, in the gate and in the full wave, for the winning form (§7.4) |
| **Join: one `write_form = slot \| delta` flag for the map family** (CCED1 §7, CCED2 §4, CCED3 §7) | One flag in line (3): Ê = M̄ or the unkept recall (§ The operation) |
| **Minor 1: memory at B = 256; eager autograd keeps 4–5 maps per step** (CCED2 ED4-m1, G5, G6) | A fused kernel for the read and line (3), with a custom backward that saves only factor vectors and recomputes M per 25-step segment. B = 128 is the default (≈ 9–10 GB); B = 256 ≈ 16–17 GB; the bandwidth-based time is given (§1.4) |
| **Minor 2: ŝ has no floor; with the cap off, e^{−ŝ} inflates surprise and d_max** (CCED2) | ŝ ≥ log σ_min with σ_min = 0.05 SD (a scale range, not a cap: e stays linear in the residual at "off"); the share at the floor is logged (§ Notation, §8) |
| **Minor 3: far-bin key gradient** (CCED2) | Logged per decimation; the L = 1,200 run; ED1's trace arm at gate, with a full-run trigger (§3.3, §7.7) |
| **Minor 4: layout for J-B; `head_xyz` in the rows has the rig-scale problem** (CCED2) | F = 65; `head_xyz` only in E_in and the loss (ED1 §1.1) |
| **G1: one `innovation_bound` draw owned by the harness; each design maps ℓ by a stated function** (CCED2) | ℓ from the harness; ν = ℓ² at finite ℓ; at ℓ = ∞ a sub-draw between learned and off; clip ±2ℓ on inputs, values and loss targets (§3.1) |
| **G2: decimation changes close three to six moments per bin and step** (CCED2) | Decimation per stream per epoch, and ED1's pooled closing rule with its backlog (§3.1) |
| **G3: the closing schedule and lived targets do not depend on θ; a mutable ring inside checkpointing pushes twice** (CCED2) | Precomputed per chunk outside autograd; logits as an append-only chunk tensor; no mutable ring in the step (§3.1, §6) |
| **G4: the evidence clock of a delayed bin** (CCED2) | Not applicable to evidence (EE3 counts none). The write gain counts the lived time ΔT behind the write, so it is tick-invariant (§ Notation, §2.2) |
| **G7: her words from the recogniser** (CCED2) | Kept, as in ED4 (§8) |
| **G8: log δt at a zero gap** (CCED2) | φ embeds log(δt + 0.01 s); the gap flag carries the rest |
| **G9: one rule for gate costs; ED4's budget was 8–10 h too high** (CCED2) | Gate runs at G9's rule; the total is ≈ 9–16 GPU-hours, central ≈ 12 (§7.7) |
| **Second wave as ED4 lean: ED4-60 s, no-map nesting, ED4-2 s, one extra seed** (CCED2 §5) | The lean plan is the budget above. The 2-s layout became the gate arm `reach = 4`; two extra seeds for the better form and its nesting |
| **m1: the singular evening has no "keep" side; retention is per row, so the keep-or-dilute question has only a dilute answer** (CCED3 ED4-m1) | A keep side inside line (3), with no new state: entries beyond the operator's level λ_k are held (no overwrite, no decay), and a lived window at least λ_k from a slot's population entry writes that slot at full share, within a row budget n_k. Sampled at four levels and three budgets; the kept share logged; what it cannot keep stated (§2.2, §2.3, §8) |
| **m2: "default: learned ν, no clip" names a default for the singular-evening row** (CCED3) | "No default" on both singular-evening rows (`innovation_bound` and `keep_singular`); every setting trained (§8) |
| **m3: the need port's precision option conflicts with X2 I23** (CCED3) | Both X3 D6 and X2 I23 cited; the conflict stated beside the option; the read-query option kept as the one that does not touch z (§8) |
| **G1: a learned bound on one moment's evidence that "off" cannot switch off** (CCED3) | The operator's value replaces ν (off: ν = ∞; ℓ: ν = ℓ²). ν_fit is fitted on QC-clean frames, and the weight on QC-clean residuals above 4 SD is logged (§3.2, §8) |
| **G2: K4's word clause mapped to the record** (CCED3; ED4's wording adopted for every design) | Kept, with the readings cited to constraints.md, problem-internal-state.md and report.md rounds CB, CH and CI, adapted to the frozen words row. The broader settings (`k4_evidence` with text removal; `w_other_words = 0`) are labelled as outside the record (§8) |
| **G3: the shared layout was not shared** (CCED3) | The layout is ED1's §1, with two stated deviations: T's starting support in the slot form (§2.1), and the map kept out of the H1 path (silence; `map_h1 = on` is the arm) |
| **The direction of the round: repairs paid in symbols; say which could leave once an arm is decided** (CCED3) | Counted (+5 % lines, +24 % with the new where-items). Ê's choice leaves once the write form is decided. The keep masks leave only if the operator rules keeping out (§ Longer or shorter) |
| **Breadth: structurally impossible, a protected singular moment** (CCED3 ED4 breadth) | Now possible at the operator's level, per entry, in the slot named first by the moment's key. Still impossible, stated: exact recall of a whole episode, certainty counting, size-dependent lifetimes, a spread from the state (§2.2, §8) |
| **Training pick 3 with the 60-s and 2-s layouts paired, the delta arm, the scannable nesting and EC3 by flags** (CCED3 §7; CCED1 §8: lean ~15 h, K = 128, supports 1–2, delta in the full wave) | 60 s by the frozen layout; 2 s as the gate arm `reach = 4`; the delta form and the scannable nesting in the full wave; EC3 by flags dropped, with the reason (§5); K = 128 with supports of 2 at the start |

---

## 11. Objections I expect to EE3, each with a repair

1. *The keep masks make line (3) discontinuous, and their thresholds are fixed numbers.*
   - They are the operator's configuration on the record's keep-or-dilute question, and they vanish when unset. Every level is trained. No gradient passes through a mask, as with a clip.
   - If a learned version is wanted, the level can be given to c and the masks softened with a sigmoid of temperature → 0. That adds no line, but it changes nothing the operator sees.
2. *Kept entries can come from accumulation, not one moment.*
   - Granted and logged: each kept entry is split into one-write and accumulated. Accumulation beyond λ_k needs repeated lived values beyond λ_k in one slot.
   - If the operator wants single-moment keeps only, the budget n_k = 1 and the highest level make accumulation rare. Exactness would need a provenance bit per entry, which is state.
3. *Two maps double the writes' cost against one shared map and lose ED1's transfer of his futures into her self rows.*
   - At equal state with EE1's settings (two P × K), two maps are the natural pairing, and they give `partner_drain` something of his alone.
   - `maps = one` is the paired arm, with ED1's trigger for a full run.
4. *G and W₀'s guess rows both forecast the population's next frame, so they are identified only up to their sum.*
   - Harmless for the forecast. The guess share of R_{δt}Mk is logged, and only M − W₀ is read as "lived". `value0 = residual` tests the alternative.
5. *Slot form at sharp keys: slot collapse, a few slots taking every moment.*
   - The loss pays for slots whose futures differ. Usage entropy and support are gated (more than 16 slots in use).
   - Repair if usage collapses: a per-slot temperature from usage, or top-k keys (ED1's `key_map` arm). Neither adds a line.
6. *The fused kernel is engineering risk on a new desktop.*
   - The reference `map_step` is the specification, and a unit test checks the kernel against it.
   - Without the kernel, eager autograd at B = 64 with checkpoints every 10 steps fits (≈ 2.5 MB per stream-step, CCED2), at about three times the time.

No switch is decided in this file, and no fixed text for Claude is proposed.
