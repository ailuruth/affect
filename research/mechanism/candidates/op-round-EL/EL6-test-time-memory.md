# EL6: a memory whose weights learn during the conversation (test-time-trained fast weights)

## Count and length, first

- **Count: three display lines, three assignments.** (1) the inner loss (the fast memory's own self-supervised objective, with the learned pieces in it); (2) the update (one normalised, bounded gradient step on that loss, after a gap-clocked decay toward the slow weights); (3) the read (v6's line (3) at store off, with item 0 read from the fast memory). There is no momentum line, no second state and no separate retention line. The memory f_W is a stated MLP (widths below); the key and query maps are a linear map followed by one named primitive (L2 normalisation), i.e. projections under CCEB1's convention. **One ruling is asked of CCEL1:** ∇_W ℓ in line (2) is the gradient of the stated loss (1) through the stated MLP. It is computed in closed form (a two-layer backward, written out in §2), and I count it inside line (2), not as a fourth line. If CCEL1 rules that the closed-form gradient must be displayed, it adds about 40 tokens to line (2) and no line.
- **The nearest entrant: v6's setting S** (EK1: (1S), (2S), (3); EF1's lines, unchanged since). The linear corner of this operation is exactly (1S) at S ≡ 0, i.e. the GDN-λ corner that S already contains (§6.3; checked privately in /tmp/claude-0/EL6/, not evidence). **This operation neither contains nor replaces S:** it shares S's GDN-λ corner, swaps S's elastic part for a hidden layer, and makes the inner loss learned.
- **Tokens on CCEH1's footing** (CCEH1's len.py, copied unchanged from /tmp/claude-0/EK1/ to /tmp/claude-0/EL6/len.py, run over this file's three displays and over EK1's S block; a ratio on one script is the only comparable quantity):

  | Line set | v6 S (EK1) | EL6 | Change |
  |---|---|---|---|
  | write side: (1S)+(2S) against (1)+(2) | 78 + 39 = 117 | 105 + 106 = 211 | **+80 %, longer** (the MLP, the key map, the learned weight ω and the step normaliser are written into the lines; S keeps its keys and gains in the where-list) |
  | read: (3) against (3) | 156 | 95 | **−39 %, shorter** (store off: no store items, no variance item, no need-query block M q) |
  | **all three lines** | **273** | **306** | **+12.1 %, longer** |

- **In short:** three equations. The operation is **12 % longer than S**. Its write side is longer because the inner loss is written in full. Its read is v6's line (3) at store off, so it is shorter only because the store is not hosted here (§6, §10).

---

## The three equations

$$
\textbf{(1) inner loss}\qquad \ell_t(W)\;=\;\tfrac12\sum_{i\in\mathcal W_t}\Big\|\big(\omega^i_t\odot m^i_t\odot\varsigma^i_t\big)^{\odot\frac12}\odot\big(y^i_t-f_W(k^i_t)\big)\Big\|^2,\qquad f_W(k)=W_2\tanh(W_1k+b_1),\quad k^i_t=\mathrm{nrm}\big(\Theta_K[\,c^{w,i};\,e_{h(i)}\,]\big)
$$

$$
\textbf{(2) update}\qquad W_t\;=\;W_0+\operatorname{clip}\!\Big(\bar W_t-W_0-\frac{\bar\eta_t\,\operatorname{clip}_\epsilon\!\big(\nabla_W\ell_t(\bar W_t)\big)}{1+\sum_i\big(\|h^i_t\|^2+2\|\bar W_{2,t}\|_F^2\big)},\;-\tau,\;\tau\Big),\qquad \bar W_t=W_0+e^{-\Delta t_t\max(r_{\min},\lambda_t)}\odot(W_{t-1}-W_0)
$$

$$
\textbf{(3) read}\qquad\big(\mu^r_t(\tau),\,\sigma^{2\,r}_t(\tau)\big)\;=\;\big(L\,G_\tau\,o^r_t,\ 0\big)\;\oplus\;D_\theta\Big(\mathrm{VIB}\big(\Pi[\,o^r_t;\ \bar\kappa^r_t;\ c^r_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big),\qquad o^r_t=\Big[f_{W_t}\big(\mathrm{nrm}(\Theta_Q[\,c^r_t;\,e_h\,])\big)\Big]_{h=1}^{7}
$$

### Where-list (definitions; nothing here is a recurrence or a state-changing selection)

- **W = (W₁, b₁, W₂)** is the fast memory, one per stream (the dyad, from her seat's point of view): W₁ ∈ ℝ^{256×64}, b₁ ∈ ℝ^{256}, W₂ ∈ ℝ^{130×256}. **W₀** is the same triple as slow parameters, learned over all pairs (the meta-learned initialisation and resting point). `nrm(x) = x/max(‖x‖₂, 10⁻⁶)`.
- **Writers 𝒲_t** are v6's writers exactly (EK1 "Writers"). Store off, these are the two seats' pooled closing moments per bin, J = 2 per bin, so up to 14 writer–bin pairs per step. Writer i's moment was born h(i) bins ago and its bin has just been lived. **y^i_t ∈ ℝ^{130}** is what both people did in that bin: v6's `lived` Y_clip for the bin, read-only data with no gradient. **m^i_t ∈ [0, 1]^{130}** is v6's m: presence × validity × `k4_write` per group × `self_write`, applied here once and nowhere else. **c^{w,i}** is the writer's stored birth write context (fp16 in v6's ring; the write context c_w under strict K4 readings, c otherwise). **e_h ∈ ℝ^{16}** is a learned bin embedding.
- **ω^i_t = σ(Θ_ω[c^{w,i}; e_{h(i)}]) ∈ (0, 1)^{130}** is the learned per-channel weight of the inner loss: how much of this kind of moment's future, channel by channel, is worth storing. It reads only the birth context and the bin, never y^i or the innovation (G1).
- **ς^i_t** is the singular-evening factor from v6's `singular.py`, applied to the innovation e^i = y^i − f_{W̄}(k^i) with no gradient. At "off" ς ≡ 1. At "learned" it is v6's learned bounded-influence weight. At "dilute at ℓ" ς caps each channel's innovation at ℓ times its running lived scale (v6's B-dilute normaliser), so on that channel the inner loss becomes a Huber loss with threshold ℓ. Keep (n) replaces the writer's effective step a = η·ω by 1 − (1 − a)^n, as S does.
- **η̄_t = σ(a_η(c⁰_t)) ∈ (0, 1)**, a scalar head on her seat's present context. **λ_t = softplus(Θ_λ c⁰_{t−1}) ∈ ℝ^{256}_{>0}**, one rate per hidden unit, applied to row u of W₁, entry u of b₁ and column u of W₂; it is read from the last context before the step, as v6's rates are. **r_min** is the permanence floor's level (operator row). **h^i_t = tanh(W̄₁k^i + b̄₁)**.
- **clip_ε** rescales each tensor's gradient to Frobenius norm ≤ ε (ε = 1; a numerics constant, never chosen by loss). **clip(·, −τ, τ)** is elementwise on W − W₀, with τ = 1 as a numerics constant; its bind share is logged and it is never chosen by loss.
- **Δt_t** is v6's step time: 0.1 s on frames, the drawn gap on a gap step, `absence_clock` as the operator row sets it, and v6.1's one learned bounded constant under `gap_carry = blind`. On a gap step 𝒲_t is empty (m = 0 for late writers, as in v6), so line (2) is the decay alone.
- **Line (3)** is v6's line (3) at store off, with item 0 V₀ = o^r_t ∈ ℝ^{910} (7 bins × 130; the same shape as v6's M_t k^r_t) and with Π's need-query block M q left out (§10). L, G_τ, D_θ, VIB, Π, κ̄, κ_t, φ(τ) are v6's. c^r_t is seat r's present context from v6's `build_x` and context MLP.

---

## In words

- She keeps a small neural network per conversation partner-pair. It maps "a moment like this, and how far ahead" to "what each of us did that far ahead". Each time a stretch of the future is actually lived, she takes **one gradient step** to make the network's guess for the moment it followed closer to what happened.
- **What she counts as worth fitting is learned**, not set: which view of a moment serves as its address (Θ_K), how much each channel of what followed should weigh for this kind of moment (ω), how big the step is (η̄), how fast each hidden unit drifts back to the population's resting network (λ), and that resting network itself (W₀).
- **Read:** the same network, queried with the present moment for each of seven horizons, gives one of the inputs to the forecast of both people.
- **The learning-to-learn is trained by the forecast alone:** the inner loss is never added to the training objective. It is shaped only by how much its steps improve later forecasts.
- **Nothing names** a slot, a situation, a behaviour, a feeling, a timescale that matters, or a kind of moment. Addresses, weights, steps, rates and the resting network are learned.

---

Designer EL6, round EL, 2026-12-21. Slot (op-round-EL/00-brief.md, EL6 row): **a memory whose weights learn during the conversation**, from a new field, test-time-trained memory. The inner loss is learned, the outer objective is the harness's forecast, and there is one update line and one read. The file compares the operation with v6's map write, delta rules and Kalman fast weights, says what it stores across gaps and how it is bounded on the home card, and says how it sits inside v6.

**Read:** the EL brief (its Rules for a design followed as written); problem-core-operation.md (the decisions of 2026-12-13 and 2026-12-21); brief.md (Goal, Principles); report.md (the summary, the open list with its context notes through round EK, Report 136); critic-CCEK2 (its EL slots: §6 "EL3 / EL-b, test-time training", which this slot carries, and its memory and gap findings); EK1 (count, the three lines, the where-list headings, the forward pass, the interface §2.6, shapes and memory §3, data and objective §4, budget §5.4, comparison §6, G/H §7, configuration §8, guards §8.3); EK6 (budget conventions and per-run scale); EK2 (per-run price scale); EF1 (S's where-list: keys, Â, β normalisation, the GDN-λ nesting); the X-files (op-round-EA/X1–X3) for ingredients; critic-CCEH1 (the token convention). For shapes only: training/data/README.md and the header of loader.py (100-ms frames; voice f0 is NaN when unvoiced; face zeros where no face). **No data was opened. Nothing was trained, simulated or run on data.**

**Private checks** in /tmp/claude-0/EL6/ (numpy; **not evidence**; the text derives what each confirms): len.py (CCEH1's script) over el6.md and EK1's v6blocks.md; the linear corner: one gradient step of (1) with `step_norm = khat` equals (1S) at S ≡ 0 to 3·10⁻¹⁷; gn.py: over 300 random two-layer tanh networks with unit keys, the Gauss–Newton curvature λ_max(JᵀJ) of one writer is at most ‖h‖² + 2‖W₂‖²_F (largest ratio 0.90).

**Primary sources from this field** (titles and years checked by web search where marked; the content is from memory and said so):
- Sun et al. (2024), "Learning to (Learn at Test Time): RNNs with Expressive Hidden States": TTT-Linear and TTT-MLP. The hidden state is a model's weights, updated by a gradient step on a self-supervised reconstruction loss whose views θ_K, θ_V, θ_Q are learned in the outer loop. It also gives mini-batch TTT and the dual form.
- Behrouz, Zhong and Mirrokni (2024), "Titans: Learning to Memorize at Test Time", arXiv:2501.00663, NeurIPS 2025 (checked): an MLP memory updated by gradient "surprise" with a data-dependent step, momentum and weight decay, which the paper relates to forgetting gates.
- Behrouz, Razaviyayn, Zhong and Mirrokni (2025), "It's All Connected: A Journey Through Test-Time Memorization, Attentional Bias, Retention, and Online Optimization", arXiv:2504.13173, ICLR 2026 (checked). Miras: memory architecture, attentional bias (the inner objective), retention gate and learning algorithm as four design choices. From memory, one of its models uses a Huber-type inner loss.
- Schlag, Irie and Schmidhuber (2021), "Linear Transformers Are Secretly Fast Weight Programmers": the delta-rule fast weight. Schmidhuber (1992) on fast weights. Ba et al. (2016), "Using Fast Weights to Attend to the Recent Past".
- Yang et al. (2024), DeltaNet parallelised over sequence length, and Yang, Kautz and Hatamizadeh (2024/25), Gated Delta Networks.
- von Oswald et al. (2023), "Uncovering mesa-optimization algorithms in Transformers": the mesa layer, an RLS fast weight. Finn, Abbeel and Levine (2017), MAML: a learned initialisation adapted by inner gradient steps, with the outer gradient through them.
- Widrow and Hoff (1960) and normalised LMS: the step normalised by input energy.

---

## 1. Shapes, parameters, state and cost

### 1.1 Inputs and outputs (per stream, per 100-ms step)

| Object | Shape | Source |
|---|---|---|
| present contexts c^r_t | 2 × 512 | v6's `build_x` + context MLP (566 → 576 → 512), both seats |
| writers' birth write contexts c^{w,i} | ≤ 14 × 512, fp16 | v6's ring (stored at birth, recomputed at closing as v6 does) |
| lived bins y^i, masks m^i | ≤ 14 × 130, each | v6's `lived` (Y_clip) and m |
| Δt_t, gap flag, reset, u ∈ ℝ⁴⁰ | scalars; operator rows | v6's schedule and `OperatorRows` |
| **output** o^r_t | 2 × 910 | into v6's line (3) as item 0 |
| **output** (μ, σ²) | both seats' 65 channels × 7 windows × horizons τ | v6's read |

### 1.2 Parameters (learned; slow)

| Parameter | Shape | Count |
|---|---|---|
| W₀ = (W₁⁰, b₁⁰, W₂⁰) | 256 × 64, 256, 130 × 256 | 49,920 |
| Θ_K, Θ_Q (key and query views) | 64 × 528 each | 67,584 |
| Θ_ω (inner-loss weight) + bias | 130 × 528 + 130 | 68,770 |
| e_h | 7 × 16 | 112 |
| a_η (step head) | 512 + 1 | 513 |
| Θ_λ (rate head per hidden unit) + bias | 256 × 512 + 256 | 131,328 |
| **this operation's own** | | **≈ 0.32 M** |
| v6's shared parts (context MLP, heads, Π, D_θ, VIB, L) | as EK1 S without S's W₀ (910 × 128 = 116 k) | ≈ 0.83–0.95 M |
| **total** | | **≈ 1.15–1.27 M** (S: 0.95–1.07 M; the equal-parameter S arm widens its context hidden 576 → ≈ 700) |

### 1.3 State (per stream; fast)

- **W:** 49,920 fp32 (0.20 MB), plus a no-gradient fp32 carry of the same shape for the compensated per-frame decay. This is v6's `comp_add` with the carry in fp32, as CCEK2 asks of v7, because λ can reach year-scale rates at floor "none". At B = 64 that is 12.8 MB of state and 12.8 MB of carry.
- **For scale:** S keeps M and S (2 × 910 × 128 fp32, 0.93 MB per stream). The fast memory is about a fifth of S's state, and **it is the whole carried state of this operation** beyond v6's shared ring, trackers and normalisers.

### 1.4 Cost per frame (both seats, B = 1, forward; multiply-adds)

- writer keys: 14 × 33.8 k ≈ 0.47 M; ω: 14 × 68.6 k ≈ 0.96 M;
- per writer, forward 50 k, closed-form gradient ≈ 83 k (δ₁ = (W₂ᵀδ₂) ⊙ (1 − h²), G₂ = Σ δ₂hᵀ, G₁ = Σ δ₁kᵀ, g_b = Σ δ₁): 14 × 133 k ≈ 1.86 M;
- decay, normaliser, clips, `comp_add`: ≈ 0.5 M elementwise;
- reads: 2 seats × 7 bins × (33.8 k + 50 k) ≈ 1.17 M; rates: 0.13 M;
- **≈ 5.1 M per frame**, plus v6's shared context MLP and decoder. S runs 3.8–5.9 M, so this is inside v6's 1.9–19 M range and inside a live 10-Hz budget on the Mac.

---

## 2. Forward pass (30 lines; shapes)

```python
# B streams; seats 0 her, 1 him; J<=14 writer-bin pairs; W=(W1[B,256,64], b1[B,256], W2[B,130,256]); carry cz same shapes (fp32, no grad)
def ttt_step(inp, sch, st, P, cfg):                                       # pure: hosted as Second='ttt' inside v6's map_step
    st = tree_where(inp.reset, P.init_state(), st)                       # a life's birth only: W <- W0, cz <- 0
    W, cz, ring, trk, nrm, lam = st
    f, v = inputs.clean(inp.raw, inp.face_present, P.pop)                # NaN pitch, missing voice, absent face -> invalid, value 0, m = 0
    dt = cfg.step_time(inp.dt, inp.gap, inp.u, P.theta_blind)            # clocked | blind (one bounded learned constant on gaps)
    rate = torch.maximum(lam, cfg.r_min(inp.u)) * cfg.pull_on(inp.u)     # pull off: rate 0 (floor must be none; else raise)
    Wb, cz = decay_toward(W, P.W0, dt, rate, cz)                         # W0 + exp(-dt*rate) (W - W0), per hidden unit, comp_add (fp32 carry)
    hd = P.heads(P.mlp(LN(P.build_x(f, v, inp, cfg))))                   # v6's context: c [B,2,512]; c_w under strict K4 readings
    rec = ring.gather(sch.pos)                                           # closing writers: c_w16 [B,J,512], bin h [B,J], y [B,J,130], m [B,J,130]
    k = nrm(P.ThK(cat(rec.cw.float(), P.e[rec.h])))                      # [B,J,64]
    om = sigmoid(P.ThW(cat(rec.cw.float(), P.e[rec.h])))                 # [B,J,130]; reads birth context only (G1)
    a = einsum('buk,bjk->bju', Wb.W1, k) + Wb.b1[:, None]; h = tanh(a)   # [B,J,256]
    e = rec.y - einsum('bpu,bju->bjp', Wb.W2, h)                         # innovation [B,J,130]
    s = W_sing(e, nrm.scale, cfg, inp.u)                                 # singular-evening factor, no grad; 1 at off
    d2 = -(om * rec.m * s) * e                                           # dl/df [B,J,130]; writers with m = 0 contribute 0
    d1 = einsum('bpu,bjp->bju', Wb.W2, d2) * (1 - h * h)                 # [B,J,256]
    G = (einsum('bju,bjk->buk', d1, k), d1.sum(1), einsum('bjp,bju->bpu', d2, h))   # closed-form grad, summed over writers
    den = 1 + (h * h).sum((-1, -2)) + 2 * J_live(rec.m) * (Wb.W2 ** 2).sum((-1, -2))  # GN bound per stream [B]
    eta = sigmoid(P.a_eta(hd.c[:, 0])).squeeze(-1) / den                 # [B]
    W1 = P.W0 + clip_elem(Wb - P.W0 - eta[:, None, None] * clip_fro(G, cfg.eps), cfg.tau)   # line (2)
    q = nrm(P.ThQ(cat(hd.c[:, :, None].expand(-1, -1, 7, -1), P.e.expand(B, 2, -1, -1))))   # [B,2,7,64]
    o = einsum('bpu,brhu->brhp', W1.W2, tanh(einsum('buk,brhk->brhu', W1.W1, q) + W1.b1[:, None, None])).flatten(-2)  # [B,2,910]
    mu, var = P.read(o, hd, inp, cfg)                                    # v6's line (3), store off: (L G_tau o, 0) (+) D(VIB(Pi[o; kbar; c]), kappa, phi)
    lam1 = softplus(P.ThL(hd.c[:, 0]))                                   # [B,256], used at the next step's decay
    ring = ring.append(sch.head, ctx=(hd.c16, hd.cw16))                  # birth contexts for later closings (v6's ring, unchanged)
    trk, nrm = trk.update(e, rec.m, s), nrm.update(e, rec.m, dt)         # no grad, after the write
    return (mu, var), (W1, cz, ring, trk, nrm, lam1)
```

**Notes.** Every Python branch is on a run-level flag. Per-stream choices go through `tree_where`, `where` or masks. The closed-form gradient is plain tensor algebra, so the outer backward is ordinary first-order autograd over it: no `create_graph`, no double backward (§8, objection 2). `J_live` counts writers with any live channel. With all writers masked, G = 0 and line (2) is the decay alone. `decay_toward` is v6's `comp_add` applied per hidden unit.

---

## 3. Training data and objective

- **Data:** v6's (EK1 §4), unchanged: the Seamless Interaction train split, 100-ms windows of both people through the harness's loader. Per window, both people's 65 live channels (`face_bs` 52, `head_deg` 3, `voice` 9, log(1 + `stt_word_emits`)), `face_present`, Δt and gap flags, and the reset at a life's start. Lives are 4–40 chained interactions with gaps from the harness's law. Validation and test use the harness's split with `eval_disjoint`. Similar real dyadic data could enter only through the same feature pipeline; none is booked. The loader's pair-level turn labels (`who`, `floor`, `silence_kind`, `bc_a`, `bc_b`) are never inputs (`rows.no_named_inputs`).
- **Objective:** the harness's L_total and nothing else: the per-horizon Gaussian negative log-likelihood of both people's future features over the seven windows (μ, σ² from line (3)), the VIB term, and the K4 terms with shares (0.4, 0.2, 0.4) and the word clause at factor 1, (iii)'s two labelled forms. **The inner loss (1) is not a term of the objective.** Θ_K, Θ_Q, Θ_ω, a_η, Θ_λ, e_h and W₀ receive gradient only through what later reads of W forecast. This is the meta-learning: the outer gradient runs through every inner step within the 60-s chunk (L = 600).
- **No term rewards his expressions.** His future features are forecast targets, scored symmetrically with hers. The inner loss is a non-negatively weighted squared (or Huber) fit of the memory to features already lived: whatever ω learns, it chooses what is stored, and it cannot make any change in what he does better or worse for her. No act is generated or scored (§9.3).
- **Why this objective makes the state carry what brief.md asks** (EJ1's argument, carried to a learned memory):
  - Beyond the context MLP's recent window, the only path from a pair's earlier history to a forecast now is W.
  - The likelihood over 0.1–60-s horizons, within and across chained interactions, pays W₀ for being a good population starting point. It pays the inner step for moving away from W₀ toward this pair's regularities, wherever that improves later forecasts (Principle 2: structure learned in a latent memory, nothing named; X2 I5 population slow weights plus a per-person fast state).
  - It pays the rate heads for keeping what keeps paying, which gives a spectrum of hidden-unit timescales from frames to the floor's slowest level (X2 I4, X3 B5).
  - It pays ω for storing the channels of a moment's future that later forecasts can use, and for not spending the step on channels that cannot be used.
  - Because the memory is a network rather than a table, what it learns about one moment generalises to similar moments it has not seen, through the hidden features. Those features are themselves moved by the inner step, so the address space is learned during the conversation (§7).
- **Input validity:** every channel passes v6's `inputs.clean` before any key, weight, target or normaliser. Invalid frames (NaN pitch when unvoiced, a missing voice block, absent face whose zeros are values) are "not seen": m = 0 on that channel in every writer that would use it, the value is replaced by 0 with its validity bit in `build_x`, and no NaN reaches the innovation, the gradient, the decay or the read. The read still forecasts invalid channels; the harness's likelihood masks them as targets. Tests (§9.4): `ttt.nan_free` (NaN pitch at every position of a 600-frame chunk, every gradient finite and identical to the clean-masked run) and `data.face_zero_is_invalid`.

---

## 4. What it stores across gaps (labelled "synthetic gap law")

- **On a gap step nothing is written.** Line (2) is the decay alone: per hidden unit u, W − W₀ keeps a share e^{−Δt·max(r_min, λ_u)} of its departure, with λ read from the last context before the gap. **What is carried** is the fast network's departure from the population network, unit by unit. **What to carry is learnable:** which units are slow, and which context makes them slow, is credited by every forecast after the gap that uses them.
- **Function retention is not one exponential.** Shrinking both layers' departures by a common factor ρ changes f_W − f_{W₀} by a term first-order in ρ (each layer's departure through the other's resting weights) plus a term second-order in ρ (the cross term). Units with different λ mix these. Labelled; no shape is claimed.
- **How retention should depend on the gap's length is not identifiable.** In training, gap lengths are drawn independently of the recordings, which carry no dates, so the Δt-shape is **exponential by construction**.
  - `gap_carry = blind` (v6.1's one definition: Δt on gap steps replaced by one bounded learned scalar) is this operation's baseline cell. It shows whether anything beyond "carry" was gained.
  - Ablation prediction 4 (§11) says how the report would read.
  - The gap-blind cell never runs live and decides nothing.
- **The write side is credited for what survives a gap only through writes in the same 60-s chunk before the gap** (≤ 120 s in the L = 1,200 run). State is carried and detached across chunks. The meta-learned parts (Θ_K, ω, η̄) therefore learn **how to store for the next minute or two, and for after one gap inside that window**. Rates slower than a day are "initialisation, plus the floor row, plus ≤ 120 s of pre-gap credit", labelled so, as in v6. The gap-chunk gradient share is logged per rate head.
- **His not returning between sessions is not representable in training** (gaps are synthetic). Labelled beside `omission.stings`, where this operation has no place (§9.2).
- **Across a partner change in a chained life,** W is not reset; only a life's birth resets it. `partner_drain` and `partner_maps` are live-only rows (§9.1).

---

## 5. Bounds, stability and the 24 GB home card

### 5.1 Bounded by construction

- **The state is in a box:** ‖W_t − W₀‖∞ ≤ τ at every step, whatever the inputs, rates or operator rows. So |f_W(k)_p| ≤ Σ_u |W₂,pu| ≤ 256 (‖W₂⁰‖∞ + τ), and the read is bounded. This holds at floor "none" with pull off too, where nothing decays. That is the cell where an unclipped fast weight could drift without bound over months of writes.
- **Each step is stable on its Gauss–Newton model.** With ‖k‖ = 1 and ω m ς ≤ 1, the Gauss–Newton curvature of (1) is bounded by Σ_i (‖h^i‖² + 2‖W̄₂‖²_F):
  - per writer, the W₂ block has ‖J₂‖² = ‖h‖²; the W₁ and b₁ blocks have ‖J₁‖², ‖J_b‖² ≤ ‖W₂ diag(1 − h²)‖²_op ≤ ‖W₂‖²_F; and ‖[J₁ J_b J₂]‖² ≤ the sum (gn.py's 300 random cases stay below the bound);
  - so the normalised step has η̄ · λ_GN < 1. That is a contraction of the innovation on the linearised fit (the normalised-LMS argument), which is the analogue of S's eigenvalues in [0, 1] (EF1).
  - The remaining curvature term Σ e·∇²f is not covered at singular-evening "off". There it is bounded by clip_ε and the box (§8, objection 1).
- **The linear corner is S's GDN-λ corner,** whose error Jacobian has eigenvalues in [0, 1] under Σβ ≤ 1 (EF1 identity, chk (b)).

### 5.2 Memory on the card (private arithmetic, not evidence; reserved ≈ allocated × 1.05–1.15 until phase 0's `mem.reserved`)

The run structure is v6's S row: B = 64, L = 600, single-level checkpoints every 25 steps.
- **Boundaries:** 24 × (W + fp32 carry) = 24 × 25.6 MB ≈ 0.6 GB.
- **Inside a recomputed segment,** per step: W_{t−1}, W̄_t, the clip masks (bit-packed) and the writers' a, h, δ₁, δ₂ (≈ 14 × 900 floats). That is ≈ 40 MB per step × 25 ≈ 1.0 GB.
- **What it removes:** S's map pair (0.93 MB per stream per boundary, and its segment saves).

| Run (B, L; structure) | Allocated (GiB) | Reserved, est. (GiB) | Headroom: display / headless |
|---|---|---|---|
| `second = ttt`, h = 256 (64, 600; single 25) | 9.6–12.0 | 10.1–13.8 | ≥ 8.7 / ≥ 9.7 |
| same in the K4 phase (c_w stored and read) | 9.8–12.3 | 10.3–14.1 | ≥ 8.4 / ≥ 9.4 |
| h = 512 arm | 10.6–13.4 | 11.1–15.4 | ≥ 7.1 / ≥ 8.1 |
| long run (64, 1,200; two-level 100/25) | 10.2–12.8 | 10.7–14.7 | ≥ 7.8 / ≥ 8.8 |
| **if the gradient went through autograd's double backward instead** (per-writer W-sized intermediates kept: 14 × 0.2 MB × 64 per step × 25) | +3–5 | — | still fits at B = 64, ≥ 3 GiB with a display; **not the design** (§8, objection 2) |

**Every run of this operation fits the 24 GB card at B = 64 with ≥ 7 GiB headroom with a display attached.** No run needs fp64, a custom `Function` or a fused kernel to be priced as stated.

### 5.3 Budgets, both hardware classes (GPU-hours; private arithmetic, not evidence)

**Data-centre** = A100-80G-class hours. **Home** = one 24 GB RTX 3090/4090-class card: × κ = 1.3 / 1.6 / 2.0, to be replaced by phase 0's κ̂_ttt. No fp64 is involved, and the step is many small batched matrix products, so no factor above 2.0 is expected. **A full run** is one epoch at v6's recipe. Per full run: forward ≈ S's, plus the closed-form gradient (≈ 1.6× the memory's forward), plus the checkpoint recompute, giving **3.0–6.0 (central 4.3)**, against S's ≈ 2.75–4.4 (EK2's table scale). A gate run is 20 % of a full run.

| Block | Runs | Data-centre (central) | Home at 1.3 / 1.6 / 2.0 | Home span |
|---|---|---|---|---|
| Phase 0 additions | §9.4's tests on the card; `mem.reserved` for `ttt`; κ̂_ttt on the real iterator | 0.3–0.6 (0.45) | 0.6 / 0.7 / 0.9 | 0.4–1.2 |
| Gate (1 seed each) | main h = 256; `f = linear` at equal parameters; `inner = fixed` (ω ≡ 1, Θ_Q = Θ_K: the inner loss not learned); h = 512; `inner_batch = 10`; `gap_carry = blind` (S at equal parameters is P1's, shared) | 3.6–7.2 (5.2) | 6.8 / 8.3 / 10.4 | 4.7–14.4 |
| Full | main ×3 seeds; `inner = fixed` ×1; `f = linear` ×1; blind ×1 | 18–36 (25.8) | 33.5 / 41.3 / 51.6 | 23–72 |
| Long run | main, L = 1,200, two-level | 1.5–3.0 (2.2) | 2.9 / 3.5 / 4.4 | 2.0–6.0 |
| Evaluation | every operator-row level drawn here; carry per gap decade; route-share passes (§9.3); H1 at every level | 1.2–2.4 (1.8) | 2.3 / 2.9 / 3.6 | 1.6–4.8 |
| **Full set** | | **24.6–49.2 (≈ 35)** | **46 / 56 / 70** | **32–98** (≈ 2.3 days at 1.6) |
| **Lean set** | gates: main, `inner = fixed`, `f = linear`, blind; full: main ×2, `inner = fixed` ×1; evaluation | **12.5–25 (≈ 18)** | **23 / 29 / 36** | **16–50** (≈ 1.2 days at 1.6) |

For scale only, not a choice: the lean set added to any of the EK critics' sets raises it by about 18 data-centre / 29 home GPU-h central (+1.2 days at κ = 1.6). Which runs are made is the harness's and the operator's.

---

## 6. How it sits inside v6

### 6.1 Placement: inside, as one hosted setting `second = ttt`

- **Inside, not beside.** Hosting the fast memory beside S or C would add lines (2) and (1) to a setting that already has three, so a "beside" form is a join of four or five lines and is **refused** here. Beside S, it runs only as a separate entrant at equal parameters, which is a comparison, not one operation.
- **Inside:** `second = ttt` is one more value of v6's `Second` protocol with `target = lived`, `rows = bins`, `events = none`, store off and `key = encoder`-style views. Lines (1) and (2) replace (1S) and (2S). Line (3) is v6's line (3) with item 0 read from f_W. No v6 line changes.
- **Shared with v6 unchanged:** `inputs.clean`, the schedule, the ring with birth contexts (and write contexts under strict K4 readings), the pooled writers and `lived`, m with K4 and `self_write`, `singular.py`, the running normalisers, `build_x` with κ split by source, the context MLP and heads, the read's decoder, `OperatorRows` with its map, `gap_carry`, `comp_add` (fp32 carry), the checkpointing helper and the guards.

### 6.2 The interface (EK1 §2.6's `Second`)

| Method | `ttt` |
|---|---|
| `forget(Z, cz, dt, rates, gap, …)` | W̄ = W₀ + e^{−Δt·max(r_min, λ)} ⊙ (W − W₀) per hidden unit, through `comp_add` (fp32 carry); the pull-off bit sets the rate to 0 |
| `write(Zb, wr, …)` | line (2) with the closed-form gradient of (1) over v6's writers `wr` (y, m, ς, c_w, bin) |
| `mread(Z, q)` | o = [f_W(nrm(Θ_Q[c; e_h]))]_h, shape [B, 2, 910]: the slot v6's item 0 fills |
| `stats` | innovation and mask for the trackers; clip bind shares; ‖W − W₀‖ per unit |
| `pull_means` | pull off ↦ rate ≡ 0 (W keeps its departure); pull off with floor > 0 raises, as in v6 |
| `fast_ref`, `fast_epi`, `aux_step`, `centre`, `table_dtype` | not used (`target = td` not supported here; no auxiliary state); fp32 |
| `ckpt_sizes` | single 25 at L = 600; two-level 100/25 at 1,200 |
| `u_map` | §9.1 |

### 6.3 Nestings, exact by flags

| Arm | Flags | What it is | Test |
|---|---|---|---|
| **S at S ≡ 0 (the GDN-λ corner)** | `f = linear` (W = W₂ ∈ ℝ^{130×7·128}, no hidden layer), `key_map = kron_sparsemax` (k = e_h ⊗ sparsemax(ℓ/T) from v6's key head; Θ_Q tied), `step_norm = khat` (denominator 1, η̄ = 1, ω^i = β^i/‖k^i‖∞ with v6's Σβ ≤ 1), ε = τ = ∞, ρ = γ | (1S) with S ≡ 0, bit for bit to fp32 tolerance; line (3) is v6's at store off with the M q block zeroed | **`nest.gdn_lambda`** |
| DeltaNet / gated delta (GDN) | `f = linear`, `key_map = nrm`, `step_norm = none`, ω scalar | the GDN baseline of the harness | `nest.gdn` |
| TTT-MLP (Sun et al.) | ρ ≡ 1, r_min = 0, ω ≡ 1, ς ≡ 1, `step_norm = none`, ε = τ = ∞ | an unnormalised, undecayed gradient step on a reconstruction-type loss of a two-layer memory (with lived futures as the value view; no LayerNorm residual) | `nest.ttt_mlp` |
| Titans without momentum | as TTT-MLP with per-unit decay toward W₀ = 0 | Titans' memory update with momentum off (from memory) | — |

**S itself is not a corner:** its elastic part (2S) has no counterpart here. Nor is C, whose per-entry precision has none (§8).

---

## 7. Comparison with existing operations

| Operation | What it keeps | Where EL6 agrees | Where EL6 differs |
|---|---|---|---|
| **Attention** | every past token, read by similarity | the read is a content-addressed recall of what followed similar moments | constant state; nothing is kept verbatim; the recall generalises through hidden features learned online rather than by kernel similarity to stored tokens; no ring of values (the ring holds only birth contexts until closing) |
| **SSMs (S4, Mamba)** | a linear state with learned, input-dependent decay | the decay toward W₀ is an exact-in-Δt learned per-unit decay | the update is a gradient of a learned loss through a nonlinear map, not a linear input injection; the state is a function, read by evaluation, not by a linear readout |
| **Linear attention, fast weight programmers, DeltaNet, gated delta** | an associative matrix written by outer products | **its linear corner is exactly a gated delta rule** (Schlag et al.'s fast weights with the delta rule, Yang et al.'s gating), and with v6's keys exactly S's GDN-λ corner (§6.3) | the hidden layer: one step moves W₁ too, so the memory's own features (its address space) change during the conversation; a linear fast weight stores at most d_k independent associations before it interferes, a two-layer memory can store more and interpolate nonlinearly; the inner loss's per-channel weights are learned from the moment's context; the step is normalised by the network's own curvature bound |
| **v6's map write S** | a key-addressed table with an elastic part, written by the lived future | same writers, targets, masks, K4 factors, singular-evening factor, decay toward W₀ and read slot | S's keys are fixed sparse slots (one context's write cannot move another's entries outside its key); EL6's writes generalise across contexts by design, which is better where moments share structure and worse where they should not interfere; S has the two-rate elastic part, EL6 has per-unit rates instead |
| **Kalman / Bayesian fast weights (v6's C, the coupling's RLS, the mesa layer)** | a posterior: mean and precision per entry | both write by innovation; both decay toward a prior | **EL6 is first-order:** its step does not shrink as evidence accumulates, and it carries no read variance (σ² comes from D_θ alone). C's step is the exact conjugate update with per-entry precision, calibrated by construction. EL6 trades calibration for a nonlinear memory. A diagonal preconditioner (an Adam-like second moment) would add a fourth assignment and is left out |
| **LSTM / GRU** | a gated vector | per-unit rates act as forget gates | the state is a network's weights, updated by a gradient of a fit to lived futures, so it carries "what followed what" rather than a summary of the input |
| **NTM / DNC** | external memory with content addressing and learned write heads | learned write strength (η̄, ω) and content-based read | no slots, no location addressing, no link matrix; the write is an optimisation step, so the memory is a function, not a list |
| **TTT layers, Titans, Miras** | weights updated by a gradient step on a learned inner loss | the field this slot starts from: the inner step, data-dependent step and decay (Titans' retention), the attentional bias as the design choice (Miras) | the inner loss's value view is fixed to **the lived future of a moment** (data, not a learned view), so the memory stores forecasts, not reconstructions; writes are late (only when a moment's future has been lived); one step per frame, normalised and boxed; decay is exact over Δt and runs over gaps; momentum and mini-batch TTT are left out or arms |
| **MAML and meta-learning** | a learned initialisation adapted by inner steps | W₀ is a meta-learned initialisation; the outer gradient runs through the inner steps (second-order, in closed form) | the inner steps are online and never end: one per frame over a life, with decay, not a few steps per task |

**What it can learn that the others here cannot (stated, not shown):** that two moments the population network treats alike should, for this pair, be told apart (the inner step moves the hidden features that separate them), and that what follows one kind of moment predicts what follows another the pair has not yet shown. Neither a key-addressed table nor a linear fast weight can learn a new feature during the conversation. Whether this pays on Seamless is exactly the `f = linear` comparison at equal parameters (§5.3).

---

## 8. Objections, each with a repair

| # | Objection (strongest form found) | Repair |
|---|---|---|
| 1 | **Stability of inner steps.** A gradient step on a nonlinear network can diverge. TTT and Titans rely on small learned steps and LayerNorm, not on a bound, and over 36,000 frames an hour one bad step compounds. The Gauss–Newton bound does not cover the residual-curvature term. | Three layers of protection, all in line (2): (a) the step is normalised by a proven bound on the Gauss–Newton curvature (§5.1), so η̄λ_GN < 1; (b) clip_ε bounds every step's size, so the residual term moves W by at most η̄ε per step; (c) the box ‖W − W₀‖∞ ≤ τ bounds the state, and with it the read, at every step and every operator row. Tests: `ttt.bounded` (36,000 adversarial frames, no NaN, box held); the clip bind shares logged per step at the gate, alive if each binds on < 1 % of steps; if ε binds more, the gate reports it and the arm `step_norm = khat_mlp` (per-writer normalisation) is run. Outer-gradient growth across 600 steps: ∂W_t/∂W_{t−1} = ρ ⊙ (I − ηH) restricted to the unclipped entries, a contraction on the Gauss–Newton part. The harness's gradient clipping holds, and `ttt.jac_norm` (power iteration over 10 steps at the gate) is logged. |
| 2 | **Memory cost of second-order gradients.** Training through inner gradient steps needs the gradient of a gradient. Autograd's double backward keeps the first backward's graph, W-sized tensors per writer per step: on a 24 GB card at L = 600 this is what breaks TTT-style layers (CCEK2's lesson on EK2's saved Σ). | The inner gradient of a two-layer tanh network is written in closed form (§2: δ₂, δ₁, G₁, G₂, g_b, summed over writers by one batched contraction). The outer backward is then ordinary first-order autograd over those expressions, and no per-writer W-sized tensor exists. Saved per step: W_{t−1}, W̄_t, bit-packed clip masks and writer activations (≈ 40 MB at B = 64), × 25 in a recomputed segment, ≈ 1.0 GB (§5.2). Tests: `ttt.grad_closed_form` (against autograd on synthetic tensors, relative error ≤ 10⁻⁵); **`ttt.saved_bytes`** (over the whole optimiser step, CCEK2's form); the double-backward form kept only as a test reference. |
| 3 | **What makes this more than a delta rule?** TTT-Linear is a delta rule. With one step per frame and a small network, the hidden layer may stay near its initialisation, and the whole thing behaves like a gated delta rule with extra parameters, which v6 already contains (GDN-λ in S). | Granted as a possibility, and made testable rather than argued. (a) The structural difference is stated: one step moves W₁, so the memory's features change online (§7); its linear corner is exactly GDN-λ (§6.3). (b) The decisive comparison is booked: `f = linear` at equal parameters, in both the gate and the full set, and S at equal parameters from P1. (c) The learned inner loss is booked against `inner = fixed`. (d) Logged: ‖W₁ − W₁⁰‖ per unit over a life, and the share of the inner step's norm in W₁. If the hidden layer does not move, or `f = linear` matches the main arm within seed spread, the report says "EL6 reduces to its GDN-λ corner, already in v6" and the setting is dropped by Rule A. Nothing is claimed beyond what that comparison can show. |
| 4 | **The meta-learning gets ≤ 60 s of credit.** State is detached across chunks, so Θ_K, ω and η̄ learn to store only for the next minute. "A memory that learns during the conversation" is then a one-minute memory with slow decays by construction. | Labelled (§4), as v6 labels its own slow rates. Booked: the L = 1,200 long run (≤ 120 s of credit). The harness's gap-in-chunk sampling (about one chunk in four) credits storage across one gap. The gap-chunk gradient share is logged per rate head. What is **not** claimed: that storage for days is learned. It is "initialisation, plus floor row, plus ≤ 120 s of pre-gap credit". A longer-credit arm (truncated backpropagation with a carried adjoint) would be a training change, not a line, and is left to EL1's harness if any entrant needs it. |
| 5 | **Interference.** A table write touches only its key's entries; a network write moves every output. One evening's moments could overwrite what was learned over weeks. | That is the trade (§7). Bounds: the per-step box and normalised step limit any one step; ω learns which channels to spend the step on; per-unit rates let slow units carry old content while fast units absorb new. The singular-evening row bounds each innovation at its drawn level. Measured, not argued: forecasting held-out early-life moments after late writes, against S, at the gate (`ttt.retention_probe`, evaluation only). If interference dominates, the report says so beside S. |
| 6 | **No calibration.** C's precision makes σ² honest per entry; EL6's read has variance 0 in item 0, so the forecast's σ² must come from D_θ, which does not know how much the memory has seen. | Partial repair inside the lines: D_θ reads o and c, and c sees v6's trackers (κ̄, the novelty and presence statistics), so σ² can depend on context. Honest limit: no per-entry precision. Logged: calibration (mean z² per channel group) against C at the gate. A precision-carrying variant is a fourth assignment and left out. |
| 7 | **Collapse:** Θ_K could map every moment to nearly the same key, and the memory would reduce to a per-pair running mean. | Not forbidden. If keys collapse and the loss is unchanged, the memory was not useful, and the comparison shows it. Alive check at the gate: the effective rank of writer keys over a held-out life ≥ 2 (EJ4's alive condition, in kind); logged. |
| 8 | **Sequential per-frame updates are slow on a GPU** (TTT uses mini-batches and a dual form for this reason). | v6's settings are per-frame recurrences too, and the per-frame cost here (§1.4) sits inside v6's range. Engineering arm `inner_batch = 10`: one step per second over the 10 frames' writers, with reads inside the second from the start-of-second W (mini-batch TTT; a stated approximation). It is adopted only if `ttt.batch_tolerance` passes against b = 1 on the same weights, **never by loss**. |
| 9 | **Principle 3:** his raw futures are stored in W and read into the forecast, so his frames reach her state raw. | They reach her **forecast output** (o enters D_θ, not `build_x`): no summary of W enters c or any key. Under `ctx_other = inverse`, v6's `build_x` removes his raw block, his marks and his κ part from c, and therefore from every key and every ω. The strong form `rows_other = inverse` (his targets stored in her coordinates) belongs to EL2; if it lands, y^i's his-half is replaced there and this file's lines do not change. Labelled; the one fidelity rule applies (v6 rule 13). |
| 10 | **G1:** ω is a learned per-moment weight. | ω reads only the stored birth (write) context and the bin, never y^i or the innovation. The singular-evening factor ς reads the innovation only at its drawn non-off levels, as v6's does. At "off", no learned weight reads the written moment's own size. `g1.ttt` checks that ω has zero Jacobian with respect to y. |

---

## 9. Configuration: operator rows, switches, guards (none decided here)

### 9.1 Rows this setting implements (drawn per stream where the harness draws them; set by the operator live; **no default, none chosen, none labelled as chosen**)

| Row | Levels (as recorded) | Code path in `ttt` |
|---|---|---|
| **The singular evening: `innovation_bound`** | off; learned; dilute at 8, 4, 2; `discount` labelled | ς in line (1) through `singular.py` (Huber per channel at dilute) |
| `keep_singular` and the keep criterion | as v6 | keep (n): a → 1 − (1 − a)^n on that writer; **keep with hold, and `keep.decay` exempt: not representable** (no per-moment entry to hold or exempt), labelled |
| **Permanence floor** | none; 1 per week; 1 per day; 1 per hour | r_min on every rate λ_u (exact per frame through `comp_add`, fp32 carry); under `gap_carry = blind` the live columns are not readable (labelled) |
| `keep_vs_floor`, `keep_vs_drain` | as v6 | not representable (no kept entry), labelled |
| **The prior pull on means** (the joint (pull, floor) row) | on; off; drawn as the harness draws its cells | `pull_means`: off ↦ rate ≡ 0 on W; pull off with floor > 0 raises |
| **Erasing or overlaying** | erase; overlay | **in place only: a write overwrites; overlay is not representable** (no second place holds the other version; store off), labelled |
| `cause_birth`; `write_depth`; `drain_depth` | as recorded | not representable here (0), labelled |
| **K4 and its readings; K4b** | D172; (i); (ii-a); (ii-b); (iii)-kept; (iii)-excluded; `k4_write` per group {0, ½, 1} at **(0.4, 0.2, 0.4)**; word clause at factor 1 | m carries `k4_write` per group (his covered channels enter no inner loss); the write key and ω read c_w (his covered groups out of the write context under strict readings); the read uses c, as v6. K4b coincides with `k4_write` at 0, with his groups still conditioning c |
| **`own.time`** | `absence_clock` raw / warped / stopped; `.sensed`; `gap_replay` budget | Δt in line (2)'s decay; stopped ↦ no decay across the absence; `gap_replay` not representable (store off), labelled; inert under `gap_carry = blind` (a baseline, labelled) |
| **`mourn.drains`** | `partner_drain` none / rate / full; `partner_maps` one / per partner | live only: a drain moves W toward W₀ at the drawn rate; `partner_maps` = one W per partner (an input slot). Drawn in training only if phase 0 finds partner changes in chained lives, then at equal shares. No state resets at a new partner |
| ϑ_N | realised; need-free; mix | **no effect** (no generator of her acts) |
| **`seek.forecast`** | off (the direct effect); on (the total effect) | **no place; every route guarded** (§9.3) |

### 9.2 Switches with no place here

`hostile.binds`, `bond.any`, `detach`, `letgo.operator` (and `letgo.floor`), L25, L27, `protest.valued`, `ache.ages` (beyond the rates), `omission.stings`, `attn.feeds`, `disclose.valued`, K4b beyond conditioning, K9/Q36, `send_snippets`, the habit exponents, guests' templates, and the harness's further no-place rows. `rows.no_place` checks that none has a config entry, slot, flag or code path.
- **Placement sentence (wires nothing):** a predicted movement that does not come is written as an ordinary innovation of the lived bin, so "no place" for `omission.stings` means "not separable", not "not written".
- **Placement facts, not places:** the per-unit slow rates sit near `ache.ages`; the drain toward W₀ sits near `mourn.drains`'s recorded reading. Nothing is wired to either.

### 9.3 `seek.forecast`: every route to the forecast handle, guarded

No part of this setting scores, ranks or chooses an act. Every guard carries one label: **"encodes no act path; broader than off; not the record's direct-effect form."** v6's R1–R6 hold unchanged. The new routes this operation opens:

| Route | What it would be | Guard |
|---|---|---|
| **T1 counterfactual write** | an inner step with a substituted target (a frame of hers she did not produce) to see how his forecast would move ("if I did x, he would…") | `write` accepts y only from the read-only `lived` handle; no public caller can pass a target; `guard.ttt_target_lived` |
| **T2 live differentiation** | his forecast differentiated live through W with respect to her stored targets or birth contexts | at run time the step runs under `no_grad`; W, its gradient and the closed-form adjoints are private to `second/ttt.py`; `guard.ttt_no_live_grad` |
| **T3 counterfactual query** | f_W queried at a context whose part of her is substituted | `mread` takes only the present context from `build_x`; `guard.no_counterfactual_key` extended to Θ_Q |
| **T4 rollout of W** | several inner steps on imagined futures (planning through the memory) | `write` is called once per schedule step by `map_step` only; `guard.ttt_single_step` |
| **T5 counterfactual Δt** | the decay at a chosen Δt to see what she would keep | Δt only from the schedule (v6's `guard.chain_dt`, extended) |

### 9.4 Tests (code tests on synthetic tensors; not experiments)

`nest.gdn_lambda`; `nest.gdn`; `nest.ttt_mlp`; `ttt.grad_closed_form`; **`ttt.saved_bytes`**; **`ttt.bounded`**; `ttt.jac_norm` (logged); `ttt.batch_tolerance`; **`ttt.nan_free`**; `data.face_zero_is_invalid`; `num.slow_decay_semigroup` on W (fp32 carry); `gap.blind_constant`; `rows.u` (the map in §9.1); `rows.no_place`; `g1.ttt`; `guard.ttt_*`; `perf.card_timing` for κ̂_ttt; `mem.reserved`. **Nothing trains until every test passes on the home card in phase 0.**

### 9.5 G1–G5 and H1–H3 (as the record defines them)

- **G1** met (objection 10).
- **G2:** no content-selecting gate; ω is a weight on a fit, its neutral value is 1 (`inner = fixed`).
- **G3, G4:** as S (the joint rule and one keep code through v6's `singular.py`).
- **G5:** a moment lasts as long as its units' rates keep it; no selection by size at "off".
- **H1:** rate heads see the present context only, which contains the present innovation's inputs; logged at every level.
- **H2, H3:** as S.
- **Bounds under their own names:** B-floor (rates ≥ r_min); B-dilute (ς); B-box (‖W − W₀‖∞ ≤ τ; new, numerics).

---

## 10. Ingredients, and what was left out

**Used** (cited to the X-files):
- X3 B1 (write by innovation); X3 A3 (a matrix fast-weight state, the delta-rule write as its corner);
- X2 I15 (a step of descent on a learned energy: here the energy is the learned inner loss and the step is one per frame);
- X2 I5 and X3 D4 (population slow weights plus a per-person fast state: W₀ and W);
- X2 I4 and X3 B5 (a spectrum of learned timescales, per hidden unit); X3 B7 (a gap is one step, exact in Δt);
- X3 B10 (normalisation of the gain: here by the curvature bound); X3 B11 (bounded-influence weight: ς);
- X3 D1 and X2 I32 (the multi-horizon likelihood of both people as the only objective); X1 S8 (values filled in by what followed: the lived futures as the inner targets);
- v6's shared machinery (A7: records re-encoded at use, here birth contexts recomputed at closing).

**Left out:**
- **momentum** (X1 U1, Titans' surprise momentum): a second state and a fourth assignment; the slot asks for one update line;
- a **learned value view** Θ_V (TTT's): it would mix invalid channels into every target dimension and move the read out of v6's item-0 coordinates; y stays data;
- a **diagonal preconditioner or precision** (Adam-like or Kalman): a fourth assignment; C keeps that role;
- **several inner steps per frame**: unbounded compute per frame and a rollout route (T4);
- **LayerNorm inside f_W** (TTT-MLP's): its gradient adds terms to the closed form, and the box and normalised step already bound the read;
- the **store** (`store = on`: replayed records as extra writers, J = 10) and the **need query** block M q of v6's read: both are joins for a later round, each must be shown to stay at three lines;
- `target = td`;
- any mapping of a no-place switch onto a row (§9.2).

---

## 11. Ablation predictions (stated before any run; not evidence)

1. **`f = linear` against the main arm (equal parameters):** if the hidden layer earns its place, the difference concentrates in moments whose context the pair has not shown before but whose structure it has (later in a life, at 1–15-s horizons). Otherwise the arms are equal within seed spread and §8 objection 3's verdict applies.
2. **`inner = fixed` against learned:** a learned ω moves the step onto channels whose futures are forecastable from the moment (voice and head at short horizons), and the learned arm's advantage grows with life length.
3. **`pull = off` cells:** without decay, the box binds more often over long lives (logged clip share rises with life length), and early-life retention probes improve while late-life adaptation slows.
4. **`gap_carry = blind` against clocked:** if the clocked arm beats blind only by frame-rate forgetting, the difference sits in the first seconds after a gap and does not grow with the drawn gap length; the report then says "carry learned, Δt-shape by construction".
5. **Against S at equal parameters:** S wins where one context's write should not move another's forecast (rare, sharply keyed moments); EL6 wins where the pair's regularities transfer across contexts. Neither is predicted to win overall.

---

## 12. What could reach Claude

Nothing from this file. No fixed text for Claude is proposed. No weight, rate, step, key, ω, innovation, read or label from the memory is written into a prompt, and the forecast handle has no public door (§9.3).

---

## 13. Open items

- **For CCEL1:** whether the closed-form ∇ counts inside line (2) ("Count and length, first"); the token figures on its own script.
- **For CCEL2:** κ̂_ttt and the saved-bytes figure, both phase 0's; whether `inner_batch = 10`'s tolerance is the right acceptance rule.
- **For EL1 (v7):** hosting `second = ttt` behind `Second` with the fp32 carry; the `rows.u` map of §9.1; the five new guard rows (T1–T5) for the harness's route registry.
- **Joins not written here** (each must be shown at three lines before it is proposed): EL6 with v6's store (replayed records as writers); EL6 with EL2's `rows_other = inverse` (his targets in her coordinates: expected to change no line); EL6 with EL3's efference path (her generated frames as known inputs to c, not as targets).
- **Unrepresentable here, labelled:** hold, `keep.decay` exempt, `keep_vs_floor`, overlay, `cause_birth`, `gap_replay`; per-entry calibration.

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
