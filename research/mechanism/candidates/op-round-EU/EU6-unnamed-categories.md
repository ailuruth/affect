# EU6: a growing set of unnamed categories, fitted only by forecasting both people

Designer EU6, round EU, 2026-12-22, under the operator decision of 2026-12-21. Slot: row EU6 of op-round-EU/00-brief.md (**new field: constructed emotion and category learning**). Written on v10.5's slot interface (ET1) as a `family` slot, hosted as **[P-EU6]**. **Nothing was trained, simulated or opened; no data was read.**

## Count and length, first

- **Count: three equations** (three display lines, three assignments): (1) the categorisation q_t, (2) the write of the category state Ξ_t = (n, U, Y), (3) the read. **State rules (R-R1): 1** (Ξ, one rule on a stacked state). The ring of the line's own past outputs w_s q_s (150 frames) and the 1-s convolution buffer are primitives (CCEG1's ruling on a ring of a line's own output; a stated convolution).
- **Counting convention:** CCEB1's as kept through CCEN1's R-N1 and CCEO1's R-O rulings: every function of the input or the state is displayed in the line that uses it (so x_t, the readings through her body map, is written out in line (1), as ET2 writes it); stated MLPs, softmax, LN, a stated convolution, max, a ring buffer are primitives. Tokens from CCEH1's len.py (CCES1's copy, unchanged, in /tmp/claude-0/EU6/; a private count, not evidence). It prints **199 / 107 / 103 = 409 tokens with R as a symbol; 488 with R written out** (+79, EN4's block, as ET2 adds it).
- **Nearest earlier line, named: the latent-cause line, EH2** (causes, numerically safe and scale-free; the newest line in the record whose state is a set of causes with a Chinese-restaurant birth). The same script over EH2's file prints 91 / 66 / 135 = **292**.
  - **Against EH2: longer, by 117 tokens (+40.1 %)** on the binding footing. EH2 displays no body map (its rows are the map host's); on the footing without x's definition (line (1) at 141) this line is 351, **still longer, by 59 (+20.2 %)**.
  - Against the other lines it must be compared with: v10's map, setting S, 273 (+136, +49.8 %); EN5's common stand-alone reference 303 / 382 (+106 / +106; +35.0 % / +27.7 %); **ET2, the satiable body, which displays the same readings, 468 / 547: shorter by 59 (−12.6 % / −10.8 %).**
- What the extra tokens buy against EH2: the readings through her own body map displayed (58), the learned embedding with its 1-s convolution, and the per-category learned fading rate. What EH2 has that this line drops: per-cause precisions Λ (this line has one shared λ), retrospective filing by lived bins (this line files from the present only), and the bin table.

## The three equations

$$
\textbf{(1) categorize}\qquad q_t=\operatorname{softmax}_k\Big(\big[\log n_{k}-\tfrac{\lambda}{2}\|e_t-U_{k}/n_{k}\|^2\big]_{k\in\mathcal B_{t-1}}\oplus\big[\log\alpha_t-\tfrac{\lambda_0}{2}\|e_t-u_0\|^2+\tfrac{d}{2}\log\tfrac{\lambda_0}{\lambda}\big]_{k=k^\ast_t}\Big),\quad e_t=\mathrm{MLP}_e\big(\mathrm{Conv}(x)_t\big),\ x_t=\big[\hat g^{\circ}_t;\hat g^{\bullet}_t\big],\ \hat g^p_t=\Big(m^p_t\odot\textstyle\sum_j\tilde q^p_jG_j(\hat z^p),\ m^p_t\Big),\ (\tilde q^p,\hat z^p)=R(f^p_t,m^p_t),\quad \alpha_t=(N_{t-1}+1)\,\sigma\big(\mathrm{MLP}_\alpha[e_t;\log(N_{t-1}+1)]\big)
$$

$$
\textbf{(2) write}\qquad \Xi_t=\rho_t\odot\Xi_{t-1}+(1-\rho_t)\odot\pi\,\Xi_0+w_tq_t\otimes(1,\,e_t,\,\mathbf 0)+\textstyle\sum_{\ell\in\mathcal L}w_{t-\ell}q_{t-\ell}\otimes(0,\,\mathbf 0,\,\mathbf 1_\ell\otimes x_t),\quad \rho_{t,k}=e^{-\Delta t_t\,(r_{\rm fl}+\operatorname{softplus}\,\mathrm{MLP}_r[e_t;\log n_k])}
$$

$$
\textbf{(3) read}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=D_\theta\Big(\mathrm{VIB}\big(\Pi^r[\,e_t;\ \bar Y_t^{\top}q_t;\ (\bar Y_t^{\odot2})^{\top}q_t-(\bar Y_t^{\top}q_t)^{\odot2};\ q_t^{\top}\log q_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big),\quad \bar Y_t=\big(Y^{v}_t+\kappa_0\bar y_0\big)\oslash\big(Y^{m}_t+\kappa_0\big)
$$

- **(1)** places the present second of both people, read through her own body map, among the categories she holds: each held category is scored by its mass (how much she has lived in it) and by how close the present lies to its prototype; one free slot is scored by a learned birth term against a broad population base. The softmax is over slots, as in slot attention: categories compete to explain the moment.
- **(2)** writes the moment into the categories it was placed in (mass and prototype now), and writes what actually followed 1, 5 and 15 s later into the categories the earlier moments were placed in. Everything fades at a learned rate per category, toward the population's categories at pull on and toward holding nothing at pull off.
- **(3)** forecasts both people from the present embedding and from what her categories say follows: the mixture mean of what followed, the spread between categories (where the moment's categories disagree about what comes next), and how sure the placement is.

### Where-list (shapes, schedule facts, hard sites)

- **Seats.** p ∈ {∘ her, • him}; r ∈ {her, him} target persons. **One state, hers.** His frames enter only through her body map R (Principle 3, `strong`); there is no his-seat copy of the categories.
- **Inputs per 100-ms frame** (v10.5's cleaned inputs after the one offline input stage V1, V2.pk-d, Q′; shapes from the record, ET2's where-list; training/data was not opened): f^p_t ∈ ℝ⁶⁵, m^p_t ∈ [0, 1]⁶⁵ (presence × validity × K4 at `k4_write`), the gap flag, Δt_t, the folded gap length, birth b_t, the keep flag kf_t (`keep_flag` only).
- **x_t ∈ ℝ²⁶⁰** = [ĝ°_t; ĝ•_t], each ĝ^p = (masked mean reading, mask) ∈ ℝ¹³⁰, exactly ET2's x° (R(y, v) is EN4's body map, d = 32, 16 frozen components, pre-fit once; called only as R(f, v · k4mask)). **On Seamless "her body readings" are her own face and voice read through her body map;** the corpus carries no physiology, and the satiable body's variables h (ET2) are not read in this setting (§10, open).
- **e_t ∈ ℝᵈ, d = 32.** Conv: causal depthwise convolution over the last 10 frames (1 s) of x, 260 channels; MLP_e: 260 → 128 GELU → 32, then LN. The convolution buffer is zeroed on the absence row and at birth.
- **State Ξ = (n, U, Y)**, K = 64 slots: n ∈ ℝ^K_{≥0} (mass in lived frames), U ∈ ℝ^{K×d} (mass-weighted sum of embeddings), Y ∈ ℝ^{K×780}: three lag blocks ℓ ∈ 𝓛 = {10, 50, 150} frames (1, 5, 15 s), each holding 260 numbers (130 masked value sums Y^v, 130 mask counts Y^m) of what followed. All fp32. **N_{t−1} = Σ_k n_k.** Every state symbol in line (1) is at t − 1.
- **Born set and the free slot (hard sites, registered in `num.hard`):** 𝓑_{t−1} = {k : n_k ≥ n_min}, n_min = 0.5 (engineering). k*_t = the lowest-index slot not in 𝓑. Slots outside 𝓑 ∪ {k*} get −∞. **At capacity (𝓑 full) the birth entry is dropped:** births stop and the moment files among held categories (an erase-like capacity fact, logged per `cause_birth` level as `cat.capacity_share`; K is engineering). No slot is ever reset by a selection (that would be a state rule); a slot frees itself only by fading below n_min.
- **The birth term.** α_t at `cause_birth = learned` is the displayed head, scale-free: at equal fit the chance of a new category does not drift with lived mass (CCEG3's lesson on EG2). At `overlay`, α_t = A_rel(N + 1), a level; at `erase`, α_t = 0 except when 𝓑 is empty (a first category is not an overlay), a construction (§9). λ = softplus, λ₀ = softplus, u₀ ∈ ℝᵈ learned; the (d/2) log(λ₀/λ) term is the normaliser difference of the two isotropic Gaussians, so the birth comparison is a likelihood ratio, as in a CRP mixture's predictive.
- **(2).** ⊗ writes row k with q_{t,k} times the bracket. w_t = presence_t × keep(n) at the keep level (1 at off); the ring stores w_s q_s. The lagged write pairs a past placement with the present frame; its mask half makes an invalid or absent target frame add nothing. **No placement is paired across a gap:** the ring is zeroed on the absence row. π ∈ {0, 1} is the prior pull's row; Ξ₀ the population categories (K₀ = 16 slots born with learned n₀ = softplus, U₀, Y₀; the other 48 empty). r_fl ≥ 0 is the permanence floor's rate (operator row; nothing chosen here). MLP_r: 33 → 32 → 1, applied per slot with shared weights.
- **Absence (v10.5's reference sub-step).** On the first real frame after a gap, line (2) runs first for the absence at x = x_∅, w = 0, Δt = κ_u(Δ) (so Ξ only fades, toward πΞ₀), ring and convolution buffer zeroed; then the real frame. The rate on the absence row is learned on synthetic gaps only (labelled).
- **(3).** Ȳ ∈ ℝ^{K×390}: per-element posterior means of what followed, shrunk toward the population's ȳ₀ ∈ ℝ³⁹⁰ by κ₀ = softplus pseudo-counts (so a fresh category forecasts the population's, and an old one its own lived history). Π^r: ℝ⁸¹³ → ℝ²⁵⁶ per target person; VIB, D_θ, κ_t and φ(τ) are v10's (seven windows, 2–30 s). Her code c_t = Π^her[·] (pre-VIB).
- **Birth of a life.** Ξ ← Ξ₀ at a life's first step, whatever π (the pull is relaxation only); ring and buffer zero. No reset at a partner change.

---

## In words

- She holds a small, growing set of categories. None has a name or a fixed meaning. A category is a population of moments she has lived: how much she has lived in it, the typical shape of both people's last second as her own body reads it, and what followed 1, 5 and 15 seconds later in both of them.
- Every 100 ms she places the present among her categories. A category wins more of the moment if it has been lived in more and if the moment looks like it. If nothing she holds fits well enough, a new category is opened. How readily that happens is learned, and stays the same over a life however much she has lived.
- What followed each moment is written, when it arrives, into the categories that moment was placed in. So each category comes to carry its own lived expectation of the next seconds.
- She forecasts both people from where the present sits among her categories: what usually follows there, and how much her categories disagree about it.
- Categories fade unless lived in again; a faded category frees its slot. What fades, how fast and how readily a new one opens are learned only from forecasting both people.

---

## 1. Primary sources (checked by web search on 2026-12-22) and what each gives

| Source | What it says (checked) | What this line takes | What it refuses |
|---|---|---|---|
| **Barrett 2017**, "The theory of constructed emotion: an active inference account of interoception and categorization", *SCAN* 12(1):1–23 (research/barrett-constructed-emotion.md, read in full by an earlier round) | a category is a population of variable instances, not an essence; categorisation is prediction from interoceptive and exteroceptive input together; a completed prediction is a categorisation | categories as running sums of lived instances (n, U, Y), placed from both people's present readings, valued only by what they predict | any named category or classifier pattern (Principles 1, 2) |
| **Smith, Parr and Friston 2019**, "Simulating emotions", *Front. Psychol.* 10:2844 (research/smith-parr-friston-2019-simulating-emotions.md) | concepts learned from flat states by Dirichlet count accumulation; learning fails without stability | the count form: n and Y are accumulated counts; a fading rate learned per category | their hand-named states and the report-feedback target (a label from outside; a social-approval preference) |
| **Smith, Schwartenbeck, Parr and Friston 2020**, "An active inference approach to modeling structure learning: concept learning as an example case", *Front. Comput. Neurosci.* 14:41 (verified: state-space expansion uses spare capacity in the model; Bayesian model reduction frees representations; an upper limit on states is set before learning) | expansion into spare capacity with a fixed upper bound | K slots with unborn spare capacity; death by fading frees a slot (a gradual counterpart of reduction) | an explicit model-reduction step (left out, §9) |
| **Anderson 1991**, "The adaptive nature of human categorization", *Psych. Rev.* 98(3):409–429 (verified) | an incremental rational model: a coupling probability decides joining or opening a category; categorisation serves predicting unseen features | the incremental join-or-open rule with a mass prior; the "unseen features" are both people's next seconds | the fixed coupling parameter (here learned and scale-free) |
| **Lin 2013**, "Online learning of nonparametric mixture models via sequential variational approximation", *NeurIPS* 26, 395–403 (verified) | one pass over data, a prior turned progressively into a posterior, new components added as needed | line (1)–(2) is a soft one-pass sequential approximation of a DP mixture in a learned space | — |
| **Hughes and Sudderth 2013**, "Memoized online variational inference for DP mixture models", *NeurIPS* 26, 1133–1141 (verified) | birth moves add components; merges remove redundant ones | birth | merges (left out; §9) |
| **Locatello et al. 2020**, slot attention (research/locatello-2020-slot-attention.md) | softmax over slots: slots compete to explain each input; permutation-equivariant | the normalisation over slots, one iteration per frame, slots persisting across frames | its GRU slot update (the write here is a mass-weighted mean, exact) |
| **Caron et al. 2020**, SwAV, *NeurIPS* (verified: online clustering with Sinkhorn–Knopp equipartition and soft codes) and Cuturi 2013 (Sinkhorn distances, from memory) | equal-size assignment by entropic optimal transport over a batch | nothing | Sinkhorn (§9): an equipartition is a fixed prior on how often each category is lived, and it needs a batch across time, which a causal stream does not have |
| Gershman, Blei and Niv 2010; Lee et al. 2020 (CN-DPM) | through EF4 / EH2, as read there | the record's latent-cause line (§7) | — |
| Kulis and Jordan 2012 (DP-means) | from memory, not checked | the λ → ∞ limit (§7) | — |

No paper here gives the operation; it is assembled from them under the 2026-12-21 rules.

---

## 2. Shapes, parameters, cost and memory

- **Parameters:** Conv 2,860; MLP_e 37,408; MLP_α 1,121; MLP_r 1,121; λ, λ₀, κ₀, u₀ (32), ȳ₀ (390): 425; Ξ₀ on K₀ = 16 slots, 16 × 813 = 13,008; Π^her and Π^him 2 × (813 · 256 + 256) = 416,768; VIB and D_θ v10's. **≈ 0.47 M plus v10's decoder: ≈ 0.8 M in total**, inside v10's 0.70–1.28 M.
- **State per stream:** Ξ 64 × 813 = 52,032 fp32; ring 150 × 64 = 9,600; conv buffer 2,600. **≈ 64 k numbers (≈ 0.26 MB)**; B = 64: ≈ 16 MB.
- **Effective dimensionality:** (number of born categories) × 422 numbers that change with living (mass, prototype, what followed): up to 27 k, growing over a life. Logged: born count per lived hour, the participation ratio of time-averaged q, and the median category age.
- **Inputs and outputs:** as v10.5 (both people's 65 features and validity per 100-ms window after the input stage); outputs (μ, σ²) per target person and horizon. No act head.
- **Compute per frame:** ≈ 0.68 M multiply-adds plus v10's D_θ (Π 0.42 M; the per-slot rate head 0.07 M; the lagged write 0.05 M; the mixture read 0.10 M; the embedding 0.04 M). **Inside the 10-Hz live budget on the Mac.**
- **Memory (training):** chunks of 600 frames, B = 64; Ξ checkpointed every 50 frames (`ckpt_every = 50`): ≈ 0.2 GB of checkpoints and ≈ 2 GB per recomputed segment with intermediates. **Well inside the 24-GB card; the 1.8 GiB rule met at B = 64** (to be confirmed by `mem.reserved`).
- **Kernels:** dense einsums only, no scatter or atomics, so a deterministic mode gives bit-equal reruns (CCET2 O-3).

## 3. Training data and objective

- **Data:** the Seamless Interaction **train** split as read through training/data/README.md and loader.py (shapes only; nothing opened): both people's 65 cleaned features and validity per 100-ms window, after v10.5's one offline input stage. Lives chained by the iterator; gaps by the record's **synthetic gap law (labelled)**, one gap-blind definition, run by the reference absence sub-step. Similar real interaction data may be added only through the same loader and input stage.
- **Objective:** **L = L_pred + β_VIB · VIB.** L_pred is v10's masked Gaussian negative log-likelihood of both people's observed features at 2–30 s horizons (her targets from code°; his from code• under `strong`). **Nothing else:** no clustering loss, no balance or equipartition term, no reward for births, no entropy bonus, no term on the number of categories.
- **No term rewards, scores or selects his expressions.** His features are only predicted, with the same likelihood as hers.
- **Learned, not derived:** the embedding (what makes two moments the same kind), λ and λ₀ (how broad a category is), the birth head (when to open one), the per-category fading, the population categories Ξ₀, the pseudo-counts κ₀ and the read are all fitted to L_pred by back-propagation through q and through the lagged sums inside each chunk. The only fixed forms are the mixture's join-or-open rule and the count sums, which are primitives of the field, not behavioural laws.
- **Why this objective gives her state what the Principles ask:**
  - Principle 1: only continuous features enter, read through her body map; no label anywhere.
  - Principle 2: the categories are structure that emerges in a learned latent state; nothing names them. Any low-dimensional read-out (for example a two-number probe of q and Ȳ) is an evaluation, read by nothing.
  - Principle 3: his frames reach the categories only through her own body map, so a category holds his part in her coordinates.
  - Barrett's claim, in training terms: a category survives only if placing moments in it improves the forecast of both people. A category that predicts nothing different from its neighbours makes the embedding learn to merge it, because L_pred pays nothing for it.
- **Batching:** chunks of 600 frames at B = 64; state detached between chunks with `carry`; reset only at a life's birth. `cause_birth` drawn ⅓ per level per stream for its lifetime, after the record's 15 % curriculum; the (pull, floor) cells drawn jointly (§8).

## 4. Forward pass (28 lines; shapes in comments)

```python
# B streams; x [B,260] = [g_her(130); g_his(130)] via R under strong; K=64, d=32; lags L=(10,50,150) frames
def cat_step(inp, st, W, cfg, u):                                    # pure; fp32 state; bf16 only inside MLPs
    st = tree_where(inp.reset, W.init_state(u), st)                  # birth: Xi <- Xi0 (K0=16 born); ring, cbuf zero
    n, U, Y, ring, cbuf = st                                          # n[B,K] U[B,K,d] Y[B,K,780] ring[B,150,K] cbuf[B,10,260]
    f, v = inputs.clean(inp.raw, inp.face_present, W.pop)
    x = reading.R(f, v * W.k4mask(u), detach=True).g.flatten(1)      # [B,260]: g_hat per seat (the only R signature)
    dt = cfg.step_time(inp.dt, inp.gap, u, W.dt_blind)                # absence rows: kappa_u(Delta), x = x_empty, w = 0
    ring, cbuf = zero_where(inp.gap, ring), zero_where(inp.gap, cbuf)  # no placement paired across a gap
    cbuf = push(cbuf, x); e = W.ln(W.mlp_e(W.conv(cbuf)))            # [B,d]
    born = n >= W.n_min; ks = first_false(born)                       # num.hard sites; ks = -1 at capacity
    N = n.sum(-1, keepdim=True); nc = n.clamp_min(W.n_min)
    s = log(nc) - W.lam / 2 * sqdist(e, U / nc[..., None])            # [B,K] held categories
    a = (N + 1) * sigmoid(W.mlp_a(cat(e, log(N + 1)))) if u.cb == 'learned' else W.alpha_level(u.cb, N, born)
    s_new = log(a) - W.lam0 / 2 * sqdist1(e, W.u0) + W.d / 2 * log(W.lam0 / W.lam)
    s = put_at(where(born, s, -inf), ks, s_new, valid=(ks >= 0) & (a > 0))
    q = softmax(s, -1)                                                # line (1)
    w = inp.present * W.keep_n(inp.kf, u)                             # presence x keep(n); 0 on the absence row
    rho = exp(-dt[:, None] * (u.r_fl + softplus(W.mlp_r(cat(e[:, None].expand(-1, K, -1), log(n + 1e-6)[..., None])))[..., 0]))
    out = einsum('blk,blc->bkc', ring[:, W.lag_idx], W.lag_place(x))  # sum_l w q_{t-l} (x) (1_l (x) x_t): [B,K,780]
    pull = u.pull * (1 - rho)
    n = rho * n + pull * W.n0 + w * q                                 # line (2): one rule on Xi = (n, U, Y)
    U = rho[..., None] * U + pull[..., None] * W.U0 + (w * q)[..., None] * e[:, None]
    Y = rho[..., None] * Y + pull[..., None] * W.Y0 + out
    ring = push(ring, w * q)
    Yb = (Y[..., W.val] + W.k0 * W.ybar0) / (Y[..., W.msk] + W.k0)     # [B,K,390]
    m1 = einsum('bk,bkc->bc', q, Yb); m2 = einsum('bk,bkc->bc', q, Yb ** 2) - m1 ** 2
    hq = (q * log(q.clamp_min(1e-12))).sum(-1, keepdim=True)
    mu, var = W.dec(W.vib(W.Pi(cat(e, m1, m2, hq))), inp.kappa, inp.tau_emb)   # line (3), per target person
    return (cat(e, m1, m2, hq), mu, var), (n, U, Y, ring, cbuf)
```

Twenty-eight lines from `def` to `return`, both included. Every branch is on a run-level flag or the operator row u. The per-frame dependence of q on the state is nonlinear, so the chunk runs as a sequential scan (launch-bound; CUDA graphs or one fused step kernel).

## 5. Recipe, gate, baselines, price

- **Gate:** 20 % of a full run; alive bars before any comparison: births per lived hour > 0 at `learned` and `overlay` (else the dead-or-starved trigger: one gate run at a learned share of ½, ≈ 0.2 GPU-h, as EH2's); born count not pinned at K (`cat.capacity_share` < 0.05) and not pinned at K₀; λ finite; the mixture-spread term's variance over validation frames > 0.
- **Baselines (each at one input stage, one gap placement, one `qc.dead_time`):**
  - the ablations A1–A4 (§6), trained;
  - **EH2 at equal state:** EH2's η is 2 · 974 · 128 = 249,344 numbers, so K = 306 here (813 per slot); a gate-scale run;
  - **v10's map, setting S,** at its filed state, and EQ6 lean (the record's per-frame reference);
  - a GRU at equal state (64 k);
  - ET2's body at its filed size, for what a satiable body alone forecasts.
- **Price (planning priors, not measured; κ type: per-frame launch-bound, shares L .50, T .30, W .15, other .05, so κ̂ ≈ 1.30 / 1.67 per CCET2's ET3 row):**

| Block | Data-centre GPU-h, central (low–high) | Home h, 4090 / 3090 |
|---|---|---|
| EU6 main (K = 64; all three `cause_birth` levels drawn inside it) | 11.0 (7.5–18) | 14.3 / 18.4 |
| A1 (K = 1), A2 (d = 2), A4 (no mass prior), gate scale each | 3 × 2.2 = 6.6 | 8.6 / 11.0 |
| equal-state run against EH2 (K = 306), gate scale | 3.5 | 4.6 / 5.8 |
| **Total** | **21.1 (14.5–33)** | **27.4 / 35.2 (≈ 1.1 / 1.5 home days)** |

A3 is the `erase` level, drawn inside the main run (cost 0). The price is an estimate from the per-frame cost (≈ EQ6's) and EQ6's and ET3's footings; `perf.block_profile` replaces it.

## 6. What a low-dimensional version cannot do (ablations written before any run)

**The behaviour.** Within one life, two kinds of present moment that recur, interleaved, and are followed by different things get different forecasts, each from its own lived history; a moment that resembles both gets a forecast that says so (the spread term). After a long absence, which kind a returning moment joins decides what she expects, with no named situation anywhere.

| Ablation | What it is | What it can no longer do | Prediction, written now (measured on held-out validation, never on test; no level adopted from it) |
|---|---|---|---|
| **A1: one category** (K = 1, births off) | line (3) becomes a decayed mean of what followed any moment; the spread and the entropy terms are 0 | hold more than one lived expectation per life; every situation in the life shares one profile | on EG6's recurrence slice (defined on frozen embeddings, identical for every entrant), the full line's L_pred at 5–30 s is lower than A1's, and the gap is larger in the last third of each life than in the first; at 2 s the gap is smaller (e_t carries the present). If the gap does not grow with lived time, the categories carry nothing the present does not |
| **A2: two dimensions** (d = 2, K = 64) | categories in a two-number learned space, the size of the valence and arousal read-outs | separate two kinds of moment that agree on two learned numbers but are followed differently | more births per lived hour at `learned` (collisions open categories that do not separate futures) and a 5–30 s L_pred gap on frames whose full-model category is ≥ 10 lived minutes old |
| **A3: no birth** (`cause_birth = erase`, a construction; reported, never adopted) | the population categories only; a new kind of moment revises the nearest one in place | keep the old beside the new | at `learned` against `erase`: on recurrence-slice frames placed in a population category that a this-life category was born next to, L_pred is better at `learned` (less interference); reported side by side at every level, never used to pick a level |
| **A4: no mass prior** (log n removed from line (1)) | placement by fit alone (a soft k-means with births) | let lived frequency decide close calls | lower held-out L_pred at 5–30 s for the full line on frames where the two best categories are within 1 nat on fit |

**Effective dimensionality** is reported per ablation (born count, participation ratio). The record's earlier finding that one-dimensional attempts fail (brief.md) is what A1 and A2 test directly.

## 7. Comparison with existing operations and with the record's lines

| Against | Relation (exact where stated) | What this line adds | What it lacks |
|---|---|---|---|
| **Attention** | line (3) is attention over K category summaries, keyed by e_t, with weights q that include a mass prior and a birth slot | a memory of a whole life in O(K) summaries; the keys (prototypes) are themselves written by living | per-token recall of a single moment |
| **SSMs (S4, Mamba)** | none: q depends nonlinearly on Ξ_{t−1}, so the recurrence is not linear in the state and cannot be scanned in parallel | state whose number of used dimensions grows; permutation equivariance over slots | parallel training (this line is launch-bound) |
| **Linear attention, fast weights** | **exact special case:** with births off, U frozen, ρ = 1 and κ₀ = 0, Ȳᵀq is normalised linear attention whose feature map is the softmax placement over K fixed keys (Hebbian, not delta, writes) | keys that are learned online by placement, with births and deaths | the delta rule's error-correcting write |
| **Gated cells (LSTM, GRU)** | none; a GRU's state is fixed in width and has no slot symmetry | a variable number of interchangeable entities | — |
| **Memory networks (NTM, DNC)** | closest: content addressing plus allocation of a free slot (DNC's usage-based allocation) | allocation by a likelihood ratio against a learned birth term, not a usage vector; a mass prior; outcome sums written later | a learned write gate per slot |
| **Kalman fast weights (EQ6)** | a single Gaussian belief | a mixture over categories: the spread term says where lived histories disagree | per-category precision |
| **Slot attention** | one iteration per frame, slots persisting across frames | births, deaths, mass prior | iterative refinement |
| **DP-means** (from memory) | the λ → ∞ limit with α tied to a fixed penalty gives hard DP-means in a learned space | soft, differentiable placement | — |
| **v10's map (1S/2S)** | K = 128 fixed columns, soft addresses A, delta writes of lived targets; every column always present | birth, death, a mass prior, and a placement learned from both people's present readings | the delta rule; the map's per-row precision (C setting) |
| **The latent-cause line (EF4 → EG2 → EH2 → EH3)** | **near special case:** EH2 with filing by context alone at bin 0 (its `erase` filing rule, applied at every level), a learned context embedding and no retrospective re-filing is this line up to per-cause precision; EH2 runs as `second = cause` inside the map | categories placed from the present only (no outcome-informed filing, so no moment's category is revised after the fact); the space is learned end to end through the forecast; slots die and free; runs as its own family | per-cause precisions Λ; the bin table; outcome-informed filing |
| **R, her body map** | R is itself a 16-component mixture, population-fit once, frozen, per frame, never carried | a this-life, carried, growing mixture over R's readings | — |
| **ER/ES/ET families** | the replay map writes chosen lived moments; the body carries satiable variables; neither holds categories | a state type the record lacks: a growing set of entities | the body's satiation (Principle 6 is not this line's) |

**Originality, honestly:** the parts are a DP mixture, slot normalisation and count-sum outcomes. What is new in the record is the combination: categories over both people's readings through her own body map, a scale-free learned birth, placement from the present only, and a read that forecasts from the categories' lived outcomes and their disagreement, trained only by L_pred. Against EH2 it is close to a special case, and the critics should judge whether the learned space and present-only placement earn the slot.

## 8. Settings rows: the [P-EU6] column (nothing decided; no default)

n.r. = not representable; n.s. = not separable; every n.r./n.s. cell is not drawn on this slot and is printed.

| Switch | [P-EU6] entry |
|---|---|
| **No-place list** (`hostile.binds`, `bond.any`, `detach`, `letgo.operator`, L25, L27, `protest.valued`, `disclose.valued`, guests' templates) | no place. **"A category's death (fading below n_min) is the loss of a category, not a release of a partner; nothing here is `detach`."** |
| **`ache.ages`** | no place (no deficit; a category carries mass, not how long a lack lasted) |
| **Erasing or overlaying; `cause_birth`; `write_depth`** | **`cause_birth` is native here:** `learned` (the birth head; "the data's answer on Seamless, a lived default, not neutral", a level, not a default), `erase` (a construction: α = 0, so a new kind of moment revises the nearest held category in place; births only when nothing is held), `overlay` (scale-free, α = A_rel(N + 1), a level). **Drawn ⅓ each per stream for its lifetime; every ablation and evaluation scored at each level side by side; none chosen.** Label: "at capacity births stop at every level, which is erase-like; `cat.capacity_share` is printed per level". Label: "a freed slot that is reborn carries its faded remnant (below n_min of mass) into the new category; printed as `cat.remnant_share`". `write_depth`: n.r. |
| **The joint (pull, floor) row** | a life is born at Ξ₀ whatever the pull. Pull on: categories relax toward the population's; pull off: toward holding nothing. The floor r_fl adds a minimum fading rate, toward the pull's destination. **All four cells definable; drawn jointly.** "Pull off is not 'no prior': ȳ₀ and u₀ still shape every new category." |
| **`seek.forecast`; L27's handle note** | **no act head, no act path.** New routes proposed under prefix **O12-** (numbering EU1's): O12-1, Ȳ's his-half columns (his realised readings through her body map paired with her category: data, predictive, never an estimate of her acts' effect on him); O12-2, q and its entropy; O12-3, the spread term; O12-4, any probe of the categories (evaluation, read by nothing). Each "encodes no act path; broader than off; not the record's direct-effect form". "On" n.r.; the record's "off" not computed here; nothing decided |
| **`own.time`** | **only fades** (Ξ toward πΞ₀ over the absence at the learned absence rate); "moves" n.r., not drawn. Placement fact: "no placement is paired with an outcome across an absence" |
| **`gap_replay`** | no place |
| **`mourn.drains`, `drain_scope`, `partner_maps`** | full drain: Ξ → Ξ₀ (independent of the pull). His-only: **(i) n.r.** (a category is joint over both people) **or (ii) his-half reset**: Y's his columns (values and masks) → Y₀'s his columns, n and U kept. **Both offered, none chosen.** Label: "under (ii) the categories themselves, partly formed by his readings, remain; only what they say follows in him is reset" |
| **`omission.stings`** | n.s.: his non-arrival enters as mask zeros in x and in Y^m by construction; hers outside the switch; never pooled with other families' rows |
| **`attn.feeds`** | no place; its place would be a mask on his half of e_t's input (described, not written) |
| **K4, readings, K4b; K9/Q36; `send_snippets`; habit exponents** | K4 met at (0.4, 0.2, 0.4) through k4mask before R; word clause at factor 1 via his speech target; (iii)'s two forms per v10.5; the others no place |
| **The singular evening; `keep_singular`; keep criterion** | the flag read only through `keep_flag` (D19 in EN2's form under `strong`). **Placement: "a kept moment counts n-fold in the mass and prototype of the categories it is placed in, and n-fold in what its outcomes write; never permanently".** `keep_singular` n.r. **G5 line: one moment adds at most n_keep frames of mass to its categories and at most n_keep to each lag block's sums; at off, 1.** Keep lag: `buffer` |
| **The permanence floor** | r_fl, a rate added to every category's fading; where content fades is the pull's |
| **ϑ_N** | no site (no acts); warning if set |
| **Principle 3** | `strong` live: his frames only through R; `complete` booked, labelled broader (it changes his target space), unranked; seat symmetry not used (one state) |
| **Drawing** | `cause_birth` ⅓ each; (pull, floor) jointly; his-only drain (i) not drawn; ablations are baselines, never row levels |

**Naming.** No slot has a name or a stable identity across checkpoints (slots are permutation-equivariant and indexed only by birth order in a life). Naming by Claude is not opened by this file, and no text for Claude is written.

## 9. Ingredients and what was left out

**Ingredients (X-files):** research/barrett-constructed-emotion.md; research/smith-parr-friston-2019-simulating-emotions.md; research/barrett-simmons-2015-epic-interoceptive-predictions.md (slow interoceptive predictions: here the learned per-category fading); research/locatello-2020-slot-attention.md; the latent-cause line through op-round-EH/EH2 (Gershman, Blei and Niv 2010; CN-DPM); v10's read and decoder (ET1 §A); EN4's body map R; v10.5's absence sub-step and keep flag. Primary sources outside the X-files: §1.

**Left out, deliberately:**
- **Sinkhorn assignment:** a fixed equal-usage prior is a hand-set law about how often categories are lived, and it needs a batch across time.
- **Merges and explicit model reduction:** a merge is a state-changing selection (a fourth rule); fading frees slots instead.
- **Per-category precision and within-category outcome variance:** each would add a second moment per slot (≈ +390 numbers each); the spread between categories is kept.
- **Retrospective filing by outcomes (EH2's):** placement is from the present only.
- **Learning gated by the body (Barrett's "relevance to allostasis"):** it would need ET2's body inside this line (§10).
- **Any naming, label, read-out target or report feedback** (Smith, Parr and Friston's), and any term on the number of categories.

## 10. What v10.6 must give this slot (for EU1), and how the ET critics' code-base items apply

No ET critic objected to this slot (it is new); the code-base items they raised against v10.5 apply to hosting it as follows.

| ET critics' item | How it bears on [P-EU6] | What this slot gives, or needs from v10.6 |
|---|---|---|
| CCET1 ET1-S1: declared `max_delay`; taint by value | no act reader, so the act guard does not run on it; registered anyway | `max_delay = 160` frames (lag 150 + conv 10); hard sites declared: the born mask, k*, the capacity drop, `clamp_min` |
| CCET2 O-1/O-2: leaves as declared slices, a class lattice | Ξ mixes both seats | declared slices: n, U class `joint (via R)`; Y's his columns `his via R`; Y's her columns `own`; ring `own output`; Ξ₀ `population` |
| CCET2 O-3: deterministic kernels, tolerances | dense einsums only | bit-equal under deterministic mode; tolerance 0 in fp32 |
| CCET2/all: ghost slots K + 2 | no ghost | `ghost_k = 0` |
| CCET2 O-4: `num.hard` raises on forward | the presence and gap comparisons are input-only | exempt; the state comparisons registered |
| One `BodyLaw` | not read | — |

**Items for v10.6:** (1) register [P-EU6] as kind `family` with its own line (3) replacing v10's read, state [B, K, 813] fp32 plus ring and buffer; (2) `gap_substep` as in the where-list (absence row first); (3) `cause_birth` on u with its three levels drawn ⅓ (the row exists since EG6) and A_rel's grid; (4) the O12- route prefix and its labels; (5) a [P-EU6] column in B.10 from §8; (6) `drain(scope)` with form (ii); (7) EG6's recurrence slice as a shared evaluation; (8) the price block with its κ type; (9) `ckpt_every = 50`; (10) `requires_cells`: the three `cause_birth` levels as gate cells.

## 11. What could reach Claude

Nothing. No category, placement, mass, prototype, outcome sum, spread, entropy, birth count or probe produces text or enters a prompt (`guard.no_prompt`). No fixed text for Claude is proposed.

## 12. Left open

- **Her body variables.** A join reading ET2's h° beside x (the brief's interoceptive half, and Barrett's body-gated learning) would need ET2's line (1·h) plus this line's three: four lines as written. A three-line form would merge (1) into (2); not written here.
- **Is it more than EH2?** §7's near-special case is stated; only the equal-state run decides whether the learned space and present-only placement help on Seamless.
- **Seamless's lives are short.** Births and deaths over months are untested; chained lives and synthetic gaps are the record's stand-in (labelled).
- **Stable identity of a category** across checkpoints or a model upgrade (S6) is not given by this line.

---

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
