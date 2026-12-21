# EI5: reading him through her own model (internal models of the other)

## Count and length, first

- **Count: three display lines.** Two of them are recurrences: (1) the stacked slot state Z, one rule on a stacked state, and (2) her manner β. Line (3) is the read, a function. There are no hidden sub-equations:
  - Z̄, ε and q are underbraced or inline sub-expressions of line (1). They are not stored, and lines (2) and (3) reuse them as computed.
  - G_k is a stated MLP (32 → 128 → 65, tanh).
  - Ẽ_k is a learned matrix.
  - The contexts are EH1's context module (a stated LN + MLP) with a different input width.
  - Every head is a projection (a linear map and one named primitive).
  - The percentile trackers are EH1's `Pct` primitive, without gradient (CCEH1's four conditions hold: no learned parameter, no gradient, used only as a rank threshold).
  - The posterior-residual summaries that the next step's context reads are recomputed from stored state and inputs, not carried (§3.2).
- **Length on one footing.** CCEH1's script (/tmp/claude-0/CCEH1/len.py, unchanged) was run over this file's lines and EH1's. My copy of the lines and the run are in /tmp/claude-0/EI5/eq2.md.

  | Line set | Tokens | Against EI5 (384) |
  |---|---|---|
  | **EI5: (1) 140, (2) 70, (3) 174** | **384** | — |
  | EH1-S, (1S)+(2S)+(3): the nearest EH ground, a state that forecasts both people at every horizon from both seats' 100-ms windows | 273 | **EI5 is +41 % longer** |
  | EH4-C, (1)+(2C)+(3): the shortest EH line set of any kind | 223 | **EI5 is +72 % longer** |
  | EH1-C, (1C)+(2C)+(3) | 354 | EI5 is +8.5 % longer |

- **No EH design covers this ground.** None reads him by inverting her own generator, and none has a second-order state. So the comparison is with the shortest EH design that does the same job: a recurrent state that forecasts both futures, which is EH1-S. **EI5 is longer than EH1-S (+41 %) and than EH4-C (+72 %).** The growth comes from two places:
  - the responsibility softmax written out inside line (1): the MOSAIC selection over her own forward models;
  - the module mixture's moments in line (3).
  Both are what this field adds. Nothing is hidden in a where-list.

---

## The three equations

Slots s ∈ {∘, •, ⋄} are stacked in Z_t ∈ ℝ^{3×d}:
- z^∘ is her state;
- z^• is his state, read through her generator;
- z^⋄ is his expectation of her, a model of her held in his seat.

Y_t = [y^∘_t; y^•_t; y^∘_t] gives each slot its source frame (her, him, her). k = 1…K indexes her paired forward and inverse modules.

$$
\textbf{(1) write through her inverse}\qquad Z_t=\underbrace{Z^{\infty}_t+A_t^{\Delta t}\odot\big(Z_{t-1}-Z^{\infty}_t\big)}_{\bar Z_t}+\sum_{k=1}^{K}\underbrace{\operatorname{softmax}_k\!\Big(\log p_{t,k}-\tfrac12\mathbf 1^{\top}\rho_\ell\big(\varpi_t^{1/2}\odot\varepsilon_{t,k}\big)\Big)}_{q_{t,k}}\,\kappa_t\odot\tilde E_k\big(\varpi_t\odot\varsigma_{t,k}\odot\varepsilon_{t,k}\big),\qquad \varepsilon_{t,k}=M_t\odot\big(Y_t-G_k(\bar Z_t)-\beta_{t-1,k}\big)
$$

$$
\textbf{(2) her manner}\qquad \beta_{t,k}=(1-r_t)^{\Delta t}\odot\beta_{t-1,k}+\eta_t\,q^{\circ}_{t,k}\,M^{\circ}_t\odot\varsigma^{\circ}_{t,k}\odot\big(y^{\circ}_t-G_k(z^{\circ}_t)-\beta_{t-1,k}\big)
$$

$$
\textbf{(3) read through her generator}\qquad \big(\mu^{o,p}_t(\tau),\sigma^{2\,o,p}_t(\tau)\big)=(\bar g,\bar v)\oplus D_\theta\Big(\mathrm{VIB}\big(\Pi[z^{s}_t;z^{s'}_t;\hat e^{o}_t;c^{o}_t]\big),\varphi(\tau)\Big),\quad \underbrace{\big(\bar g,\ \bar v+\bar g^{\odot2}\big)=\textstyle\sum_k\operatorname{softmax}_k\!\big(\log p^{s}_{t,k}+\psi(\tau)\log\tfrac{q^{s}_{t,k}}{p^{s}_{t,k}}\big)\big(g_k,\ \sigma^2_k+g_k^{\odot2}\big)}_{g_k=G_k(Z^{\infty}_t+A_t^{\tau}\odot(z^{s}_t-Z^{\infty}_t))+\beta_{t,k}}
$$

### Where-list (every object, with its shape; B streams, d = 32, K = 16, F = 65)

1. **Channels.** y^p_t ∈ ℝ^65 holds person p's live channels at frame t: `face_bs` (52), `head_deg` (3), the 9 `voice` columns (`VOICE_COLS`) and the `stt_word_emits` rate (1).
   - They are z-scored over present frames, as in EC2 §1, EF1 and EH1's layout.
   - There are four channel groups: face, head, voice and words.
   - Offline `speech`, `word_onsets` and released text are loss targets only, never inputs (G1, G5; CCEB2 S2).
2. **Masks.** M_t ∈ [0,1]^{3×65} is presence × the operator factors:
   - presence: `face_present` on the face and head groups; a voice channel is 0 where it is nan; words always 1;
   - slot ∘: × `self_write` (once);
   - slot •: × `k4_write[g]` per group under D172, and × 0 on his covered groups under every strict K4 reading (§10.1);
   - slot ⋄: × 1, or × 0 under (iii)-excluded.
   M^∘ is slot ∘'s row. (X3 B8: absence is missing data, not evidence.)
3. **Her forward models (her generator).** G_k: ℝ^d → ℝ^65 is a stated MLP 32 → 128 → 65 with tanh, one per module. σ²_k ∈ ℝ^65_+ is each module's output variance.
4. **Her inverse models.** Ẽ_k ∈ ℝ^{d×65} is the learned inverse paired with G_k (MOSAIC's pairing). It is spectrally normalised (‖Ẽ_k‖₂ ≤ 1, a named parametrisation). It is learned, not computed from G_k; the derived alternative is the arm `inverse = bayes` (§6.2).
5. **Two contexts per stream, one per seat, in own-seat order.** c^o_t = MLP(LN(x^o_t)) ∈ ℝ^512, with LN + MLP 284 → 576 → 512 (EH1's context module, input width changed). x^o_t reads only frames up to t − 1:
   - [y^o_{t−1}; y^ō_{t−1}] (130);
   - group presence (8);
   - **the two slots that seat o holds** (64): her seat holds (z^∘, z^•); his seat holds (z^•, z^⋄) at order 2, or (z^•, z^∘) at order 1;
   - the posterior-residual summaries ê of those two slots per group (8);
   - their posterior responsibilities q̂ (32);
   - u (39, harness v7's `OperatorRows`);
   - log(Δt + 0.01 s) and the gap bit (2);
   - the seat bit (1).
   **Her seat never reads z^⋄, and his seat never reads z^∘ at order 2.**
   - The write context c^o_{w,t} is the same module on x^o with his covered groups zeroed and their presence set to 0 (EH1's x_w, by per-stream `where`).
6. **Heads** (projections of [c; role one-hot (self, other)], shared by both seats: one law, X3 A8). Each slot's heads read one seat's context:

   | Slot | Write heads κ ∈ (0,1)^d, ϖ ∈ ℝ^65_+, log p ∈ ℝ^K: read from | Transition heads A ∈ (0,1)^d (per 100 ms), Z^∞ = 3·tanh(·) ∈ ℝ^d: read from |
   |---|---|---|
   | ∘ (her state) | c^∘, role self (she reads herself) | c^∘ |
   | • (his state) | c^∘, role other (she reads him) | **c^•**, role self (his dynamics run in his seat: her own operation run in his seat, X2 I2) |
   | ⋄ (his expectation of her) | **c^•**, role other (he reads her, as she models him) | c^• |

   The manner heads read c^∘ only: η ∈ (0,1)⁴ and r ∈ (0,1)⁴ per channel group, broadcast to F, with r ≥ 1 − e^{−0.1 s · r_min} at the floor.
   ψ(τ) ∈ (0,1] is a sigmoid of a linear map of the harness's φ(τ).
7. **The singular evening.** ς_{t,k} ∈ [0,1]^{3×65} and ρ_ℓ are the level's weight and its ρ-function on the standardised residual u = ϖ^{1/2} ⊙ ε:
   - **off:** ς ≡ 1, ρ = u²;
   - **dilute ℓ:** Huber: ς = min(1, ℓ/|u|), ρ = Huber_ℓ(u);
   - **learned:** Student-t: ς = (ν + 1)/(ν + u²), ρ = (ν + 1) log(1 + u²/ν), with ν learned.
   - **keep (n):** a kept moment writes its raw target with κ → 1 − (1 − κ)^n in (1) and η → 1 − (1 − η)^n in (2) (G3), and ς ≡ 1 (§10.3).
   - The mask, the precision and the weight multiply each other, so a channel with presence 0 writes nothing.
8. **Read indices.** Seat o reads person p from slot s = s(o, p): her seat reads her from ∘ and him from •; his seat reads him from • and her from ⋄ (from ∘ at order 1). s′ is the other slot that seat holds. ê^o is that seat's two posterior-residual summaries.
   - **Every decoding, of him included, uses her generator G_k + β, her manner.** That is Principle 3 in the read.
9. **D_θ, VIB, Π and ⊕** are the harness's, as in EH1's line (3). (μ, σ²) are both people's futures over τ ∈ (0, 60] s, in seat order, from each seat.
10. **State per stream:** Z ∈ ℝ^{3×32}, β ∈ ℝ^{16×65}, y_{t−1} ∈ ℝ^{2×65} (input carry), and the trackers. That is 1,266 floats plus the trackers.

---

## In words

- **She has a small repertoire of her own body's modes:** K pairs of a forward model (from an inner state to the face, head, voice and word rate that state would show) and an inverse model (from a shown frame back to the inner state that would show it). They are learned from her own frames.
- **Every frame of each person is read through that repertoire.**
  - Each of her forward models predicts the frame from where the reading expected the person to be.
  - The models that predict well take responsibility, with a prior from the context.
  - Their inverse models move the reading by what was not predicted.
  - When the frame is his, the result is "where I would have to be to show that": his state in her own coordinates, by construction.
  - The part of his frame that no state of hers would produce stays as a residual: what her body cannot make of him.
- **Slowly, from her own frames only, she learns her own manner** (β): how her repertoire's output sits for her, as against the population. Because his frames are read through her generator with her manner in it, her reading of him moves as her manner moves.
- **A third slot is a model of her held in his seat** (his expectation of her). It is written from her frames, with the gains that his seat's context sets. Only his seat reads it, so his forecast responds to how far she departs from what he expected, which is not the same as how far she departs from her own state. Whether such a slot helps is a question for the data (order 1 nests it).
- Each seat's slots relax over elapsed time toward targets its context sets. Forecasts at any horizon are her generator applied to the relaxed slot.
- Nothing names a module, a slot's meaning, a situation, a behaviour or a feeling. The modules are unlabelled columns, and what they come to separate is learned.

---

## 1. The slots, who holds them, and what each reads

| | z^∘ her state | z^• his state | z^⋄ his expectation of her |
|---|---|---|---|
| Source frame | hers | his | hers |
| Read through | her G_k, Ẽ_k, β | **her** G_k, Ẽ_k, β | her G_k, Ẽ_k, β |
| Write gains from | c^∘ (her, self) | c^∘ (her, other) | c^• (his seat, other) |
| Dynamics from | c^∘ | c^• | c^• |
| Read by the context of | her seat | both seats | his seat only |
| Forecast of | her (her seat) | him (both seats) | her (his seat) |
| Order 1 (nesting) | — | — | replaced by z^∘ in his seat (exact by flag, test TI1) |

**Why ⋄ is second-order and not a copy of ∘.**
- It is the only model of her that his seat sees.
- Its write gains and dynamics are set from his seat's context: what his frames and his-seat slots carry, such as where his head and eyes point. Nothing tells it this; the heads learn it.
- It is trained by the harness's loss on her future from his seat (λ_•), and through his own forecast by way of c^•.
- If his responses depended only on her actual state, the best ⋄ would track ∘ and order 2 would buy nothing. A gain on order 2 means a model of her that lags her or updates selectively predicts his responses better.
- **This is a modest claim.** ⋄ is her model of his model of her. From recorded data it cannot be identified as his actual expectation, only as the model in his seat that best predicts his responses (§14, objection 2).

---

## 2. Data and objective, and why it carries the Principles

**Data.** The Seamless Interaction train split, served by the harness from `training/data/loader.py`'s `Windows`:
- paired 100-ms frames of both people on one clock;
- the 65 live channels above, with `face_present` and the nan pattern of `voice` as presence;
- the harness's lives: interactions grouped per person, lives of 4–40 interactions, the gap law (0 with p = 0.1, else log-uniform from 10 s to 1 day), chunks of L = 600, B = 64 streams carried across chunks and reset at a new life;
- validation and test on the harness's split, with `eval_disjoint` for the final evaluation.

**Each recorded person serves as "her" in their own life's streams and as "him" in their partners' streams,** so every person's frames train the self-read and the other-read. No data was opened for this design.

**Objective.** One likelihood, as in every entrant:
- **L = the harness's L_total:**
  - the NLL of both people's futures at τ ∈ (0, 60] s from each seat's read (3); his seat weighted λ_•, which must be > 0 for ⋄ to receive its direct signal (main arm: the harness's value);
  - β_VIB · KL;
  - the harness's auxiliary terms;
- **plus α_s · L_pair,** the harness's "state read's own likelihood" arm, here the posterior reconstruction:
  - L_pair = −Σ_t log 𝒩(y^∘_t; Σ_k q^∘_{t,k}(G_k(z^∘_t) + β_{t−1,k}), ϖ^{−1}), masked by M^∘;
  - **it makes Ẽ_k an approximate right-inverse of G_k on her own frames.** Without it Ẽ would be a generic encoder, and "inverse" would be nominal (arm `untied`, §6.2).
- **Gradient rule `inverse_grad = self` (main):**
  - G_k, σ²_k and Ẽ_k receive gradient only from terms whose target is her own frames, through ∘ and ⋄;
  - every term whose target is his frames reaches them through stop-gradient copies of their parameters (`functional_call` with detached parameters, TI7);
  - his frames train how she uses her body map (heads, contexts, D_θ), never the body map itself.
- **No term rewards his expressions.** Every term is a log-likelihood of recorded features under her model; none prefers any value of his face, voice, words or engagement (Principle 6, D172). β is a mean offset learned from her own frames, not a target on his.

**Why this makes her state carry what the Principles ask.**
- **Principle 3.** His frames enter her state only through the inverse of her own generator, and his futures are decoded by that same generator with her manner. Under `inverse_grad = self` that generator is learned from her own body's data only, as Yoshida and Man train the decoder on the agent's own (expression, state) pairs and then apply it to the partner (research/yoshida-man-homeostatic-coupling.md). One law runs in both seats (X2 I2; X3 A8), so mirroring may emerge (Z^∞ of ∘ reads z^• through c^∘) and is never prevented.
- **Learned, not derived:**
  - the forward models, the inverse models, the responsibilities' prior, every gain and precision, the dynamics, her manner's rates and the horizon temperature are all trained by one likelihood;
  - the forms are stated primitives (a gated linear recurrence exact in Δt; a softmax over prediction errors, MOSAIC's responsibility; a delta rule);
  - no behavioural law is written.
- **The only path from a frame long ago to a forecast now is the state** (Z, β). A loss over 0.1–60-s horizons after gaps up to a day pays only for slots and a manner that keep what predicts these two people.
- **Principle 2** (read out, not set): §9.

---

## 3. Shapes, parameters, cost per frame, memory, GPU-hours

### 3.1 Parameters (main: d = 32, K = 16, generator hidden 128)

| Block | Shape | Parameters |
|---|---|---|
| Context LN + MLP | 284 → 576 → 512 (GELU) | ≈ 460 k |
| Write heads | [512 + 2] → κ (32), ϖ (65), log p (16) | ≈ 58 k |
| Transition heads | [512 + 2] → A (32), Z^∞ (32) | ≈ 33 k |
| Manner heads | 512 → η (4), r (4) | ≈ 4 k |
| Forward models G_k | 16 × (32 → 128 → 65) | ≈ 202 k |
| Output variances σ²_k | 16 × 65 | 1 k |
| Inverse models Ẽ_k | 16 × 32 × 65 | ≈ 33 k |
| ψ(τ) | φ(τ) → 1 | < 0.1 k |
| **Total** (the harness's VIB, Π and D_θ not counted, as in EH1) | | **≈ 0.79 M** |

The **equal-parameter arm** for the comparison with EH1 (≈ 1.0 M) uses context width 768 and K = 24, for ≈ 1.06 M.

### 3.2 Cost per frame (live, B = 1, multiply-adds)

| Item | Live | Training forward, per stream-step |
|---|---|---|
| Two seat contexts | 0.92 M (+0.92 M only when a strict K4 reading is set: c_w) | same |
| Heads (3 slots) | 0.28 M | same |
| Generator, prior (3 slots × 16) | 0.60 M | same |
| Generator, posterior (3 slots × 16: line (2)'s her-slot term and the next step's ê, q̂, recomputed so nothing extra is carried) | 0.60 M | same |
| Generator, read: her seat, 2 persons × 7 bins × 16 | 2.78 M | both seats: 5.56 M |
| Inverse (3 × 16 × 32 × 65) | 0.10 M | same |
| Manner line (2) | < 0.01 M | same |
| **Total** | **≈ 5.3 M** (≈ 0.11 GFLOP/s at 10 Hz) | **≈ 8.1 M** |

EH1 is 3.8–5.9 M live. Nothing is in fp64, there is no ring, no gather and no data-dependent branch, so every shape is static under compilation. That avoids EH1's J7 issues by construction.

### 3.3 Training memory (my arithmetic from the shapes, not measured)

- **Activations** are ≈ 110 k floats per stream-step: generator hidden and output for 544 evaluations, plus the contexts.
- **Checkpointing per 25 steps** (EH1's per-step checkpoint primitive):
  - the boundaries hold only the state, ≈ 1.3 k floats per stream: 24 boundaries × 64 streams ≈ 8 MB at L = 600;
  - the recompute window is ≈ 0.7 GB;
  - the per-step reads kept for the loss are ≈ 0.6 GB;
  - plus the harness's decoder.
- **Peak:** ≈ 4–7 GB at (64, 600) and ≈ 5–8 GB at (64, 1,200). With the c_w pass in the K4 phase, add ≈ 0.3 GB.
- **CCEH2's J1 does not arise:** there is no ring, so a boundary stores no context. No two-level checkpointing is needed.

### 3.4 GPU-hours on one 24-GB GPU (estimates scaled from EH1 §5.4's per-epoch figures by multiply-adds; not measured)

Per epoch: **1.5–3.0 GPU-hours** for the main arm, central 2.2; ×1.4 for `inverse = bayes`.

| Phase | Runs | GPU-hours |
|---|---|---|
| 0 | tests TI1–TI16 and the harness's; 1,000-step throughput per arm; τ pre-run | 0.3–0.6 |
| Gate | one-epoch subsample, 1 seed: main; order 1; K = 1; `inverse = bayes`; `untied`; `inverse_grad = both`; β off; α_s ∈ {0.1, 1}; `gen = linear`; `read_mix = gen` (11 runs) | 3–5 |
| Full runs, 1 epoch, 1 seed | main (order 2); order 1; `inverse = bayes`; the 1.0-M arm; `inverse_grad = both` (diagnostic) | 9–17 |
| K4 phase | inside each full run (c_w pass on phase-born strict streams) | 0.4–1.2 |
| Bias run | main, with the K4 draw at every birth from step 0 (never cut) | 1.6–3.0 |
| Seeds | main and order 1, two more each | 6.4–12 |
| Long run | main at (64, 1,200) | 1.0–2.0 |
| Evaluation | every level, keep code, floor level and reading; the 60–120-s band; the carry metric | 1.0–2.0 |
| **Total** | | **≈ 23–43, central ≈ 33** (≈ 1.4 days) |

- The harness's GRU and Mamba-2 baselines and EH1's runs are shared, not booked here.
- **As an add-on to Report 133's picks (132–151 central), EI5 would add ≈ 33.**

---

## 4. Forward pass (28 lines; every setting and flag)

```python
# B streams; slots 0 her state, 1 his state, 2 his expectation of her; d=32, K=16, F=65 (4 groups); seats 0 her, 1 him
def ei5_step(inp, st, W, cfg):                                        # pure: (inputs, state) -> (reads, state)
    st = tree_where(inp.reset, W.init_state(), st)                    # per-stream reset at a life's start (Z, beta, trackers)
    Z, beta, yp, trk = st                                             # Z [B,3,d]; beta [B,K,F]; yp = y_{t-1} [B,2,F]
    eh, qh = W.post_summ(yp, inp.pres_prev, Z, beta)                 # posterior residual per group [B,3,4], resp [B,3,K]; recomputed
    x = W.build_x(yp, inp.pres_prev, Z, eh, qh, inp.u, inp.dt, inp.gap, cfg)   # [B,2,284]; her seat (Z0,Z1), his (Z1,Z2|Z0 at order 1)
    c = W.ctx(x)                                                      # [B,2,512]; frames <= t-1 only (G1, H1)
    cw = W.ctx(W.cover(x, cfg, inp.u)) if cfg.k4_phase else c         # write context: his covered groups out (EH1's x_w)
    cw = tree_where(cfg.strict(inp.u), cw, c)                         # per-stream select, never a Python branch on a row
    kap, prec, logp = W.write_heads(c, cw, cfg, inp.u)               # [B,3,d],[B,3,F],[B,3,K]; slot 0,1 from seat 0, slot 2 from seat 1
    Ah, Zinf = W.trans_heads(c, cw, cfg, inp.u)                       # [B,3,d] each; slot 0 from seat 0, slots 1,2 from seat 1; floor on Ah
    eta, r = W.manner_heads(c, cw, cfg, inp.u)                        # [B,F] each (4 groups broadcast); r >= floor
    Zb = Zinf + Ah ** (inp.dt / 0.1)[:, None, None] * (Z - Zinf)      # predict, exact in Δt (B7)
    Y = stack([inp.y[:, 0], inp.y[:, 1], inp.y[:, 0]], 1)            # source per slot: her, him, her
    M = W.masks(inp.pres, cfg, inp.u)                                 # [B,3,F]: presence x self_write | k4 factors | (iii) forms
    eps = M[:, :, None] * (Y[:, :, None] - W.gen(Zb) - beta[:, None]) # [B,3,K,F]; gen: K forward models (MLP 32-128-65)
    u_ = prec.sqrt()[:, :, None] * eps                                # standardised residual
    sg, kn, en = W.sing(u_, trk.levels(cfg, inp.u), cfg, inp.u)       # ς per level; keep test (raw, n-fold gains) from trackers at t-1
    lik = W.k4_index(W.rho_l(u_, cfg, inp.u), cfg, inp.u)             # [B,3,K,F]; his covered groups out of the index under (ii), (iii)
    q = softmax(logp - 0.5 * lik.sum(-1), -1)                         # [B,3,K] responsibilities (MOSAIC)
    dZ = einsum('bsk,kdf,bskf->bsd', q, W.Einv, prec[:, :, None] * sg * eps)
    Z1 = Zb + W.gain(kap, kn) * dZ                                    # line (1)
    Z1 = Z1.index_copy(1, tensor([2]), Z1[:, :1]) if cfg.order == 1 else Z1   # order 1: his seat holds her own slot
    rp = M[:, 0, None] * (inp.y[:, 0, None] - W.gen(Z1[:, :1])[:, 0] - beta)  # her posterior residual [B,K,F]
    beta1 = (1 - r[:, None]) ** inp.dt[:, None, None] * beta + W.gain(eta, en)[:, None] * q[:, 0, :, None] * sg[:, 0] * rp   # line (2)
    trk = trk.update(W.stats(u_, q, M), inp.u)                        # after the write, no grad; read at t+1 (identity 12 of EH1)
    reads = W.read(Z1, beta1, q, logp, Ah, Zinf, c, eh, inp.tau_emb, cfg)   # line (3): each seat, both persons, through G + β
    return reads, (Z1, beta1, inp.y, trk)
```

**Notes on the pass.**
- `W.read` evaluates g_k at the relaxed slot for each requested τ (the seven bins live; the harness's τ draws in training) and mixes the moments with the tempered responsibilities.
- `read_mix = gen` (an arm) lets D_θ contribute only to the variance.
- In training the read runs for both seats; live, only her seat is needed for her own forecasts.
- Under `inverse_grad = self`, `W.gen` and `W.Einv` are called with detached parameters wherever the target is his frame: slot 1's write, and any read of person •.

---

## 5. Training

- **Batching:** B = 64 lives × L = 600 steps (60 s). The state is carried across chunks detached (truncated BPTT over 600 steps) and reset at a new life. There are no ring blocks, so nothing else is carried.
- **Optimiser:** AdamW; lr ∈ {3·10⁻⁴, 1·10⁻³} at the gate, then cosine to 10 %; bf16 matmuls with an fp32 state; one epoch, with the harness's pre-registered second-epoch trigger.
- **Initialisation (an initialisation, not a law):**
  - each Ẽ_k starts as the pseudo-inverse of G_k's Jacobian at z = 0 and is learned thereafter;
  - A starts at log-spaced timescales (0.3 s to 1 h), as B5's log-spaced groups;
  - modules start from distinct random seeds.
- **Operator rows** are drawn per stream from harness v7's `OperatorRows` at its shares: ℓ at 0.2 each; keep unset with p = 0.5; floor levels at 0.25 each; `self_write` and `k4_write` at {0, ½, 1} with (0.4, 0.2, 0.4); the K4 phase in the last 20 %, for streams born in it.
- **Curriculum:** the harness's.
- **Baselines it must beat when trained:**
  - the harness's GRU and Mamba-2 at equal parameters;
  - EH1-S and EH1-C at equal parameters (the decisive comparison: the 2–30-s band, paired by stream, reported separately for her rows and his rows);
  - its own K = 1 (one inverse, no selection) and `untied` (a free encoder, no pairing).
- **Gate checks:**
  - module usage: the effective number of modules ≥ 2 on each slot (logged, not forced);
  - the pairing NLL on her frames;
  - G1 (TI4) on a held-out chunk at "off" and at ℓ = 2;
  - the share of the NLL improvement carried by the generator path against D_θ (§14, objection 3);
  - tracker warm-up under the harness's population-until-warm rule (CCEH2 J2).

### 5.1 Decision rules (fixed before any run)

- **Rule A** (harness v7, the only arm rule) chooses α_s ∈ {0.1, 1}, `inverse` ∈ {learned, bayes}, `order` ∈ {2, 1} (null at every level → the simpler, order 1), K ∈ {16, 1} and `read_mix` ∈ {sum, gen}. Cells are not pooled over floor levels or keep criteria.
- **Never adopted by loss** (reported only, on grounds of fidelity to Principle 3): `inverse_grad = both` and `inverse = untied`. Each measures what reading him through her own body costs or buys; Principle 3 is decided and not reopened.
- **Operator rows are never chosen by loss** (EH1 §2.2's line, kept).

---

## 6. Settings and nestings

### 6.1 Flags (one value per run)

| Flag | Values (main first) | What it selects |
|---|---|---|
| `order` | 2 \| 1 | the second-order slot, or his seat holding her own slot |
| `K` | 16 \| 1 \| 24 (1.0-M arm) | the number of paired modules |
| `inverse` | learned \| bayes \| untied | Ẽ_k learned with the pairing term; Ẽ_k = (J_kᵀ diag(ϖ ⊙ M) J_k + I)⁻¹ J_kᵀ at Z̄ with κ ≡ 1 (the Gauss–Newton step, derived; ×1.4 cost); or a free linear encoder with α_s = 0 |
| `inverse_grad` | self \| both | whether his frames train her body map (diagnostic only) |
| `gen` | mlp \| linear | G_k as MLP, or affine (then `bayes` is an exact mixture of factor analysers / switching-Kalman step) |
| `manner` | on \| off | line (2); off ⇒ β ≡ 0 |
| `read_mix` | sum \| gen | the ⊕ with D_θ in the mean, or D_θ in the variance only |

### 6.2 Nestings, exact by flags (each pinned by a test)

- **Order 1 inside order 2:** TI1.
- **A deep Kalman / EKF filter with learned dynamics:** K = 1, `gen = linear`, `inverse = bayes`, order 1, manner off. The step is then the Kalman measurement update with a learned transition (TI3: equals the closed form in fp64 to 10⁻¹⁰).
- **MOSAIC's selection without carry:** K > 1, κ ≡ 1, A ≡ 0. The state is then the responsibility-weighted inverse of the present frame from the prior, which is Haruno, Wolpert and Kawato's responsibility-gated controller with the forward-model likelihood and a context prior (TI2).
- **A gated recurrent cell:** with q uniform, Ẽ ≡ 0 and the write replaced by the context, line (1) is a GRU-form update. That is a reduction, not a trained arm.

---

## 7. Comparison with EH1, what this learns that EH1–EH5 cannot, and hosting

| | EH1 (code base v3) | EI5 |
|---|---|---|
| State | a map of moments × lived futures (2 × 7 × 65 rows × 128 slots), optional store; hosted second states | three slots of a d = 32 latent each, plus her manner β (16 × 65) |
| How his frames enter | as targets of his rows (his lived futures), keyed by contexts | only through the inverse of **her** generator, into his slot in her coordinates; never into her generator or manner |
| His forecast | his rows of the map, read at her key | her generator at his slot, with her manner, ⊕ D_θ |
| What persists | associations with certainty, causes, changeability, TD outlooks, kept records | slow slot dimensions (learned decay to context-set targets) and her manner |
| G1 / rates | weights from the birth context, recomputed at closing; rates see the present moment (H1) | every weight and rate from contexts of frames ≤ t − 1; the moment reaches rates one step later |
| K4 strict readings | c_w by `where`; (iii)'s forms | the state itself is the shadow from a phase birth (§10.1) |
| `partner_drain` object | mixed under one map | his alone (z^•, z^⋄) |
| Cost | 3.8–5.9 M MAC per frame; ≈ 1.0 M parameters; 61 GPU-h first wave | ≈ 5.3 M; ≈ 0.79 M (1.06-M arm); ≈ 33 GPU-h |

**What EI5 can learn that EH1–EH5 cannot:**
1. **His state in her own body's coordinates.** z^• is where she would have to be to show his frame. In EH1–EH5 his rows are futures of his features in a shared map; nothing there relates his channels to what her own body can produce (CCEH3 §8: "No entrant yet reads him by inverting her own generator").
2. **What her body cannot make of him,** as a native, per-group quantity (ê^•): the residual of his frame after her best reading. It is "how much of you my body can make" (X1 R1), never computed by any entrant.
3. **Selection over her own repertoire, with generated keys.** Which of her own modes his frame matches is a softmax whose keys are her forward models' predictions at the present state, with a context prior. EH1's keys are encodings of the context, and EH2's causes are inferred partitions of lived futures; neither selects by which of her own modes would produce the frame.
4. **Her manner, learned by living from her own frames only, and separate from the interaction state.** Her reading of him is re-referenced as her manner changes. In the maps, her and his rows are learned jointly in one table.
5. **A second-order slot** (his expectation of her), seen only by his seat. Violations of his expectation of her are separated from violations of her own state. CCEH1 lists this as what no entrant represents.

**What it cannot do that EH1 can:**
- keep keyed associations from contexts to lived 60-s futures with per-association certainty;
- recall one moment exactly (the store);
- open causes, track changeability, or learn TD outlooks.
Its far horizons come from the slots' relaxation, so it will likely be behind at 15–60 s.

**Hosting: it stands alone as a family** (`family = inverse`), entered through harness v7's template (§14 there). It runs on EH1's infrastructure, not inside EH1's three lines:
- **Imported:** the layout (65 channels, both seats, seat order), the context-module class, `OperatorRows` and u, `Pct` trackers, `singular.py`'s levels, the K4 phase with c_w by per-stream `where`, the recipe, the harness's read, VIB and decoder, and the test runner.
- **Not used:** the ring, the schedule, `lived` as a write source, and the `Second` interface, whose rows are futures, not latents.

A hosted join is named for round EJ, not designed: **`key = inverse` inside EH1.**
- EH1's sparsemax key for each seat would be replaced by the responsibilities of her modules at a one-shot inverse of the present frame.
- That is a per-frame function with no carried z, so the count stays three.
- With a carried z it would be a fourth assignment, and it is refused.

---

## 8. Comparison with existing operations

| Operation | What it shares | What EI5 adds or differs in |
|---|---|---|
| **Attention** (softmax(QKᵀ/√d)V) | a softmax selection by similarity, and a weighted sum of values | The "keys" are **generated**: each module's forward-model prediction at the present state, compared with the frame under a learned per-channel precision (a Gaussian, or the level's ρ). The values are the paired inverse corrections. Attention's keys are stored encodings of past inputs. This is attention over a fixed bank of learned generators, synthesis attention (X3 A9; DA5), not over time; time is carried by the slots |
| **SSMs (S4, Mamba)** | input-dependent decay, exact in Δt (ZOH; X3 B7) | The input enters only as a **prediction error through an inverse tied to the output map** (Mamba's B and C are free; here B is Ẽ_k, paired with C = G_k by the pairing likelihood, and gated by C's own error). The same recurrence runs on three role-masked slots. The decay target Z^∞ is a nonlinear function of the other slots (a learned, content-dependent coupling), so it is not a linear time-invariant system per step |
| **Linear attention, fast weights, DeltaNet** | line (2) is a delta rule | β is a fast weight on the **generator's output** (her manner), with key q^∘ and value her posterior residual, written from her own frames only, and decaying at a floored rate. DeltaNet writes a key–value memory of inputs; here the written object is the body map through which everything, him included, is read |
| **Gated cells (LSTM, GRU)** | Z̄ = A ⊙ Z + (1 − A) ⊙ Z^∞ is the GRU's interpolation | the update is a predictive-coding correction (frame minus her prediction, through her inverse), not a candidate from the input; no gated cell has a generator, an inverse or a residual |
| **Memory networks (NTM, DNC, memory networks)** | content addressing by a softmax | addressing selects among learned **procedural** modules (how her body produces frames), not episodic records. There is no external memory, so no exact recall of one moment. That is EH1's store's domain |
| **Kalman / EKF, switching state-space models** (Ghahramani and Hinton 2000, from memory) | line (1) is a measurement update with a learned gain; the K modules with responsibilities are a switching observation model (GPB1-like without a carried regime) | the gain is learned (amortised) rather than derived (the derived form is the `bayes` arm), and there is no covariance state (B6 left out); the observation model is **her own** generator, applied to him |
| **Mixture of experts** (Jacobs, Jordan, Nowlan and Hinton 1991, from memory) | a gate over experts | the gate is MOSAIC's: posterior responsibility from each expert's prediction error times a context prior, not a free gating network |
| **Predictive coding** (Rao and Ballard 1999, from memory) | the state moves by prediction error through a learned feedback map | the same machinery runs on the other person's frames, so it reads him through her own generative model (Principle 3) |
| **Machine Theory of Mind** (Rabinowitz et al. 2018; abstract checked) | a learned model of another agent from behaviour alone; a "mental state" embedding that predicts behaviour | ToMnet's character and mental-state embeddings are free; here his state is **in the coordinates of her own generator**, and the slot that models his view of her is a role-masked copy of her own operation, not a separate network |
| **Bayesian ToM** (Baker, Jara-Ettinger, Saxe and Tenenbaum 2017; abstract checked) | inference of another's hidden state by inverting a generative model | BToM inverts a rational planner (a POMDP). Here the generative model is a learned body map, and no goals, rationality or planning are assumed; inverse planning is too long for three lines and was dropped (X3 §2) |
| **I-POMDPs** (Gmytrasiewicz and Doshi 2005; citation checked, content from memory) | nested models: an agent's model includes models of others' models | truncated at level 2 (her model of his model of her) and reduced to a point state in her coordinates, with no belief over beliefs; X3 dropped higher-order belief machinery as having no short trainable form, and ⋄ is offered as one, with order 1 as its nesting so the data can cut it |
| **MOSAIC** (Haruno, Wolpert and Kawato 2001; abstract-level description checked) | multiple paired forward and inverse models; responsibility from forward-model errors and a responsibility predictor from context | applied to perception of a social partner rather than motor control (as Wolpert, Doya and Kawato 2003 propose in their abstract); trained end to end by forecast likelihood; the modules' outputs are her 65 live channels, not motor commands |

---

## 9. Which Principles it serves

- **Principle 3 (served most directly; the gap CCEH3 names):**
  - his frames are read by the inverse of her own generator;
  - his futures are decoded by that generator with her manner;
  - the generator is learned from her own frames only (`inverse_grad = self`);
  - one law runs in both seats.
  Mirroring is neither built in nor prevented: it can emerge through Z^∞ of ∘ reading z^• through c^∘.
  - It is also the slot where the long-term goal's S4 plugs in: her own body's generator (the rendered face) would replace the population-trained G behind the same interface.
- **Principle 2 (read out, not set; X3 C4):** two reads of the operation are defined and wired to nothing.
  - **The size of the inverse step**, ‖Z_t − Z̄_t‖ per slot: how far her own model had to move to explain the frame. An arousal-like read.
  - **A learned linear read of z^∘,** fitted after training, wired to nothing.
  - No valence or arousal variable exists in the mechanism. Seamless has no body, so a body-referred valence is not available.
- **Principle 1:** no classifier; continuous channels only.
- **Principle 10:** one objective, the likelihood. The pairing term is the same likelihood at τ = 0 under the posterior.
- **Principle 5:** ablation predictions are in §11.
- **Principle 6:** served only by the absence of any term rewarding his expressions. No satiable need is trained (Seamless has no interoceptive signal), as in every entrant.
- **Principle 4:** nothing reaches Claude (§13).

---

## 10. The standing checklist

### 10.1 K4: which of his streams may reach the inverse (shares and readings with the corrected word clause)

Where his streams can act in EI5:
- **W1:** the target of slot •'s write (ε^•);
- **W2:** the responsibility index q^•;
- **W3:** the contexts' heads (gains, precisions and priors as per-moment weights; A, Z^∞ and r as rates);
- **W4:** his slot reaching her context and so her dynamics;
- **W5:** her manner β;
- **W6:** her body map's parameters offline.

| Reading | W1 his covered groups as write target | W2 index q | W3 weights (κ, ϖ, log p, η) | W3 rates (A, Z^∞, r) | Her targets (ε^∘, ε^⋄) | W5 β | W6 G, Ẽ |
|---|---|---|---|---|---|---|---|
| **D172** | at `k4_write[g]` | reads them | from c | from c | `self_write` on ∘; 1 on ⋄ | her frames only | her frames only (`self`) |
| **(i)** target only | **0** | reads them (an index, not credit) | **from c_w** | from c | kept | her frames only | her frames only |
| **(ii-a) = (ii-b)** (no births: they coincide, said) | 0 | **likelihood without his covered groups** | from c_w (log p too) | from c | kept | her frames only | her frames only |
| **(iii)-kept** (narrower than (iii) in its target half) | 0 | without | from c_w | **from c_w** | kept | her frames only | her frames only |
| **(iii)-excluded** (faithful on recorded data, at a large cost) | 0 | without | from c_w, her channels also out of x_w | from c_w, likewise | **0** (her recorded channels leave the write half; on recorded data they carry his face's influence) | frozen from the stream's phase birth | her frames only |
| (iii) targets-only | named, not drawn (harness v7) | | | | | | |
| **Broader, labelled** | "rates masked" under (i): A, Z^∞ and r from c_w; "codes masked" under (i): W2 as in (ii); "recall masked" under (i): the read's r^o from c_w; `k4_evidence`: no path (0) | | | | | | |

- **Under (iii) no shadow copy is needed,** and this is new against EG and EH. From a stream's birth in the phase, every write quantity is computed from c_w and from residuals with his covered groups at 0. So the stacked state itself never contains anything his covered groups wrote: the state is its own shadow.
  - The read still conditions on c (K4b: conditioning is allowed).
  - The cost is one extra context pass per seat on phase-born strict streams: ≈ +17 % of the per-frame multiply-adds there, ≈ +3–4 % of a run.
  - Compliance test TI5: finite differences over a whole chunk from the birth.
- **The corrected word clause.** His word group (the `stt_word_emits` rate; released text is never an input) is written at `k4_write[words]` = 1. That meets both recorded readings (w-L, w-V), because nothing here credits an act. Factor 0 is the broader third reading, labelled broader. `k4_words_input` decides whether his word channel enters x and x_w. `k4_scope` (face; face + head; face + head + voice) never covers words.
- **Shares.** `k4_write` per group and `self_write` are drawn at {0, ½, 1} with (0.4, 0.2, 0.4) on every stream.
  - The phase is the last 20 %, with strict readings only for streams born in it: D172 0.25, (i) 0.25, (ii) 0.25 (one code, since (ii-a) ≡ (ii-b)), (iii) 0.25 split ½ / ½ kept / excluded; broader modifiers at p = 0.2.
  - The bias run draws the phase from step 0. Strict-reading costs carry their sentence and are compared only with entrants that pass the same compliance test.
- **At every reading, none of his streams reaches her generator, her inverse's parameters or her manner** (W5, W6; tests TI6, TI7). Only which of his streams reach the inverse write (W1), the index (W2) and the heads (W3) changes with the reading.
- `k4_pretraining_scope` keeps the harness's levels. Under `inverse_grad = self`, his frames already never train G or Ẽ, so that row acts here only on the heads, the contexts and D_θ.
- **No reading is chosen.**

### 10.2 The singular evening at every level, and G5 (size against persistence)

| Level | What a larger moment does to its own persistence |
|---|---|
| **off** | No bound. It moves z linearly through κ Ẽ ϖ ε and β linearly through η q ε̂, so larger lasts proportionally, for as long as the slot's learned decay and β's rate keep it. It sharpens q (an index). **The rate heads cannot see it at its own write;** they read it from the next step (the H1 coupling, one step late, logged as the rate heads' response to the residual beyond the 99th percentile) |
| **learned** | Student-t weights: a larger moment counts less, with learned ν. q uses the same ρ |
| **dilute ℓ** (8, 4, 2) | Huber: influence ≤ ℓ standard units per channel in (1) and (2), and the index uses the Huber ρ. **A cap, never driven toward zero** (one function per level, CCEE3) |
| **keep (n)** | the raw target with n-fold gains in (1) and (2); persists as the slots' and the manner's rates allow |
| **keep with hold** | **not implemented** (no addressable entry to hold; reported so) |

- No squared statistic feeds a rate or a second state. The only squared quantity is inside the index q, so no centre c_ℓ is needed.
- The harness's target clip at ±2ℓ applies at dilute levels; scoring is on unclipped targets.
- **G1:** every per-moment weight (κ, ϖ, log p, η) and every rate is computed from contexts of frames up to t − 1, so none reads the written moment (TI4). q reads the moment as an address, as EG2's code reads its target, and is labelled so.
- **G2:** q is a content-selecting gate. Its value at "off" is the ordinary likelihood gate, with no cap.
- **G3:** the keep rule is one rule with a cap (the budget).

### 10.3 The keep criterion, hold, and the trackers

- **Criterion:**
  - own: the slot's standardised responsibility-weighted residual, max over channels, per slot × group (12 row groups);
  - common: the harness's z̄².
- **Tracker instance:** `Pct` over that statistic per stream × row group, read at t − 1, population-until-warm (CCEH2 J2), reset at a life's start.
- **Level × budget** map to EH1's codes (κ_k at the 99th, 99.9th and 99.99th percentile; n_k per row group from the budget code).
- **`keep.decay`:** ages only. "Exempt" is **not implemented,** because z and β are distributed and there is no entry to exempt; the code maps to 0 and the compliance test reports it.
- **Hold:** its own bit, **not implemented**.
- Sub-rows 1 and 2: 0.

### 10.4 Permanence floor and the prior pull

- **The floor** bounds both rates:
  - each slot dimension's decay: A ≤ e^{−0.1 s · r_min} per 100 ms;
  - her manner's relaxation: r ≥ 1 − e^{−0.1 s · r_min}.
- It takes the levels {none, 1 per week, 1 per day, 1 per hour} from v7's log-rate code, at equal shares. These levels span the training gap law; a slower level is indistinguishable from none in training and identifiable only live.

  | Level | Half-life | Retention after one live month | after one live year |
  |---|---|---|---|
  | 1 per week | 4.9 days | 0.014 | e^{−52} |
  | 1 per day | 17 h | 9·10⁻¹⁴ | e^{−365} |
  | 1 per hour | 42 min | e^{−720} | e^{−8760} |

- `keep_vs_floor`: there are no held entries, so "exempt" is **not implemented** and kept content reaches the floor; reported.
- **The prior pull on means:**
  - β relaxes toward 0 (the population generator) at the learned rate r: the pull.
  - "Pull off" (r ≡ 0) is implementable on β. β then becomes a delta-rule running offset that stays in the hull of her posterior residuals, because η q ς M ≤ 1.
  - It can be drawn as v7's five-cell joint (pull, floor) row on β. Undrawn, its label reads: "off is outside training; choosing it live needs a training run; its cost is unscored".
  - On z, the relaxation toward Z^∞(c) is the slot's own dynamics, and Z^∞ depends on context; "pull off" there is **not represented**, labelled.
- No level and no pull setting is chosen.

### 10.5 `seek.forecast`: the guard and every route to the forecast handle

T46 is imported, labelled as harness v7 labels every guard: "encodes no act path; broader than off; not the record's direct-effect form".

**Routes to the forecast handle in EI5.** Each would compute his forecast as a function of a candidate value of her:

| Door | Route | Guarded by |
|---|---|---|
| D1 | line (3) at a counterfactual z^∘ (her seat's forecast of him reads c^∘, which reads z^∘) | TI8a |
| D2 | **the second-order door:** a counterfactual frame of hers → z^⋄'s write → c^• → his slot's dynamics → his forecast | TI8b |
| D3 | her generator at a candidate latent, G_k(z′), fed back as a frame of hers into D2 (a planning loop through her own generator) | TI8c |
| D4 | gradients of his forecast with respect to her frames, slots or manner (autograd live) | TI8d |
| D5 | the responsibilities at a counterfactual module for her | TI8a |

- **Guard:**
  - `ei5_step` and `read` are pure in recorded inputs and the stream's state;
  - the public API exposes no argument for a candidate frame, latent, module or manner of hers;
  - live, the module runs under `torch.no_grad` with inputs not requiring gradient (asserted);
  - a runtime taint check raises if any tensor derived from G's output enters x^• or slot ⋄'s source;
  - a static scan lists every call site of `gen`, `step` and `read`.
- **Note beside the switch, not a decision:** the record's narrower "off" form needs a node for his response to her act through his reading of her. In EI5 that node exists explicitly (z^⋄), so the separable effect would be a cut on one input. It is not wired and not proposed.

### 10.6 Erasing or overlaying, `cause_birth`

- **Erase only:** a later contradiction revises z and β in place. That is labelled a construction, not a preference.
- A contradiction can be filed under a different module (q). That changes how it is read but keeps no old content, so it is **not** overlay, and is labelled so.
- `cause_birth`: **no place** (K fixed, no births). "Keep an archive when absorbing": no place.

### 10.7 ϑ_N (`need_acts_stored`)

- **EI5 has a generator of her features, not a generator of her acts.**
  - G_k maps her state to the face, head, voice and word rate she would show, and it is used only to read and to forecast.
  - No act is produced, rendered or chosen, and there is no need input.
  - Her slot and her manner are written from her realised (recorded) frames, which on Seamless are the need-free frames.
- **So ϑ_N still has no effect.**
- Placement fact: G is the first object in the line that an act generator could be built on. If her render were ever driven from it with a need input, ϑ_N would bite at the source of `self_write` (slot ∘) and of line (2). Nothing here wires or proposes that.

### 10.8 `own.time`, `mourn.drains` and `partner_drain`

- **`own.time`:**
  - a gap is one step: Z̄ by A^{Δt}, β by (1 − r)^{Δt};
  - the first step after a gap reads log Δt and the gap bit in x, so how much decays over a gap is learned as a function of the gap's length (training gaps up to one day);
  - `absence_clock` raw, warped or stopped acts through Δt; there is no computation during an absence;
  - `gap_replay`: no place (no store).
- **`partner_drain`:** its object is **his alone**: (z^•, z^⋄), drained toward the population start state.
  - β is hers and is never drained by it.
  - Scope sub-row `drain_expectation` (whether ⋄ drains with him): yes, the neutral scope, since ⋄ is his; or no, narrower. No default.
  - Under `partner_maps = per partner`, each partner has his own (z^•, z^⋄).
  - Not drawn (drawing it while the same partner always returns teaches the weights to undo it).
  - `mourn.drains` has no other place.

### 10.9 Every other switch

- **No place:** `hostile.binds`, `bond.any`, `detach`, `letgo.operator` and `letgo.floor`, `protest.valued`, `attn.feeds`, `disclose.valued`, `ache.ages` (no need), L25, L27, `depth.*`, `hurt.avoid`, `repay.binds`, `words.return`, `favour.charge`, the habit exponents (no act generator), K9 / Q36, `send_snippets`.
- **`omission.stings`:** a masked channel writes nothing (B8). Non-arrival enters only through presence in the context; placement only.
- **K4b:** coincides with `k4_write` = 0 with his groups still in c (conditioning).
- **Guests' templates (placement):** a guest would get his own (z^•, z^⋄) pair, read through the same generator of hers. No template is learned or enrolled.
- **Nothing is decided.**

### 10.10 u map (harness v7's 39 slots)

| Slots | Code → EI5 |
|---|---|
| `self_write` | factor on M^∘ (her slot) and so on line (2), once |
| `k4_write` × 4 | factor on his groups in M^• under D172 |
| `k4_words_input` | his word channel in x and x_w |
| K4 reading one-hot (6) | §10.1's table; (ii-a) and (ii-b) map to one behaviour |
| `k4_scope` (3) | covered groups |
| Broader modifiers (4) | as labelled in §10.1 |
| Singular (3) | ς and ρ_ℓ |
| Keep (8) | on, level, budget, criterion: implemented. `keep.decay` exempt, hold and sub-rows: 0, not implemented |
| Floor (3) | r_min on A and r. `keep_vs_floor`: not implemented |
| `cause_birth` (3), store (3) | not implemented (0) |

---

## 11. Ablation predictions (Principle 5; stated, not tested)

- **Order 1 against 2.** If a model of her in his seat matters, his rows from his seat improve at 0.5–5 s in the frames that follow large values of ⋄'s residual (her frame against his model of her) more than after equally large values of ∘'s. Elsewhere the two stay close. A null at every level means the data does not support a second-order slot, and Rule A takes order 1.
- **K = 1** (one inverse, no selection):
  - his rows worsen most where his frames lie far from her population modes;
  - ê^• (what her body cannot make of him) rises against ê^∘;
  - her rows change less.
- **Manner off:**
  - her rows worsen late in a life (the 20th–40th interaction more than the first);
  - his rows move in the same direction where his frames resemble hers, because he is read through her manner.
- **`untied`** (a free encoder, no pairing): his rows may improve or not; that measures Principle 3's cost.
  - The cross-read decoding error of his frames through her generator (‖y^• − G(z^•)‖ after the write) rises under `untied`, because z^• is no longer constrained to her generator's coordinates.
- **`inverse_grad = both`:** his rows improve by the amount that learning her body map from both people buys. Her rows should not improve.
- **`self_write = 0`:** her slot moves only through its dynamics and context; her 0.1–2-s rows worsen most.
- **Covering his face at factor 0 (D172):** his slot is written by head, voice and words only; his face rows worsen at 0.1–2 s; her rows change only through c^∘'s read of z^•.
- **`read_mix = gen` against `sum`:** if D_θ carries most of the mean, `gen` loses more on his rows than on hers.

---

## 12. Ingredients (cited to the X-files) and what was left out

**Used:**
- **X3 A9** (reading him through her own generator, a mixture read keeping branches; R103 DA5, R108 DF6, R117 DO3, R118 DP1) and **X1 R1** (the ridge inverse of her own decoder; R22–R25): line (1) on slot •; the residual ê.
- **X3 A8** (one law indexed by role; R92 CP5, R94 CR1) and **X2 I2** (one generator run in two seats; Reports 39, 41, 44): shared heads with a role code; his slot's dynamics run in his seat.
- **X1 S2** (two coupled states with shared weights; R22, R31–R33): the slots coupled through Z^∞(c).
- **X3 B4** (attribution by a softmax over prediction errors; R97 CU1) and **X3 A6** (soft regime posterior; R80, R81, R87), without the carry: q.
- **X3 B1** (write by innovation with a learned gain; R123–R125): line (1).
- **X3 B3** (own acts as known inputs; R81, R96, R124, R125): the `self_write` row, beside a live echo (§14, objection 7).
- **X3 B5 and B7** (learned forgetting in elapsed time; a gap is one step; R77–R81, R122): A^{Δt} and (1 − r)^{Δt}.
- **X3 B8** (presence as a point of the domain): M.
- **X3 B11** (bounded-influence weight): ς and ρ_ℓ.
- **X3 D4** (population prior with per-person adaptation; R56, R57, R98): line (2).
- **X3 C4** (affect as reads of the operation): §9.
- **X3 D1** (multi-horizon likelihood of both people) and **D3** (VIB): the objective.

**Left out:**
- X1 R2 (the reflection kernel separating his echo of her): a fourth line.
- X3 B6 and B2 (variance-only forgetting, evidence-counted gain): no certainty state; that is EH1-C's.
- X3 A1 and the store: no episodic memory.
- X3 D2 (a mismatched-partner contrast): kept out so the objective is one likelihood.
- A carried responsibility (A6 with its chain): a fourth assignment.
- His own manner offset β^•: it would read him partly in his own coordinates, against Principle 3, and give his streams a route into a learned offset.
- Inverse planning (BToM) and beliefs over beliefs (I-POMDP): too long for three lines, as X3 §2 found.
- ToMnet's separate character network: his lasting traits live only in his slot's slow dimensions.

**Primary sources:**
- **Checked this round** by web search, at abstract or citation level (I did not read full texts):
  - Haruno, Wolpert and Kawato, "MOSAIC model for sensorimotor learning and control", Neural Computation 13(10):2201–2220, 2001: paired forward and inverse modules; responsibility from forward-model prediction errors; a responsibility predictor from contextual cues.
  - Wolpert, Doya and Kawato, Phil. Trans. R. Soc. B 358:593–602, 2003: motor-control solutions extended to action observation, social interaction and theory of mind.
  - Rabinowitz et al., "Machine Theory of Mind", arXiv:1802.07740, 2018: character, mental-state and prediction nets; models of agents learned from behaviour alone.
  - Baker, Jara-Ettinger, Saxe and Tenenbaum, Nature Human Behaviour 1:0064, 2017: Bayesian inference over a generative model of a rational agent (POMDP).
  - Gmytrasiewicz and Doshi, JAIR 24:49–79, 2005: citation only.
- **Read in full by an earlier round** (research/yoshida-man-homeostatic-coupling.md): Yoshida and Man's decoder, trained on the agent's own (expression, state) pairs and applied to the partner.
- **From memory, said so:** Jacobs et al. 1991; Ghahramani and Hinton 2000; Rao and Ballard 1999; Krishnan et al. 2015 (deep Kalman filters); Cho et al. 2014 (GRU); Gu and Dao 2023 (Mamba); Schlag et al. 2021 (DeltaNet); Graves et al. 2014 (NTM); Miyato et al. 2018 (spectral normalisation). Nothing in the design rests on a quotation from them.

---

## 13. What could reach Claude

Nothing is decided. The read and (μ, σ²) are the harness's outputs, and the §9 reads are wired to nothing. `send_snippets`, K9 and Q36 are untouched. **No fixed text for Claude is proposed.**

---

## 14. Objections to this file (mine), each with its repair

1. **"Her own" generator is population-trained.** On Seamless every person is someone's "her", so G is the population's own-body map, learned per seat role.
   - *Repair:* `inverse_grad = self` keeps the tie per seat (his frames never train it); β makes it hers within a life; S4's rendered body would replace G's data behind the same interface. Stated, not hidden.
2. **⋄ cannot be identified as his actual expectation.** From recorded data it is only the model of her held in his seat that best predicts his responses.
   - *Repair:* order 1 is an exact nesting chosen by Rule A; ‖z^⋄ − z^∘‖ and the order-2 gain are logged; the claim is limited to that.
3. **D_θ may carry the forecast,** making the generator path decorative, because its input r contains c, which reads his raw frames.
   - *Repair:* the gate logs the generator path's share of the NLL improvement; `read_mix = gen` (D_θ in the variance only) is an arm under Rule A, with that share printed beside it.
4. **q reads the moment it files.**
   - *Repair:* it is labelled an address, as EG2's code is; "codes masked" removes his covered groups from it, labelled broader.
5. **The recurrence is nonlinear,** so it cannot be run as a parallel scan.
   - *Repair:* none needed for a 10-Hz live loop. Training steps per frame as EH1 does; throughput is measured in phase 0.
6. **There is no exact memory of one moment,** and far horizons come by relaxation.
   - *Repair:* stated. The `key = inverse` join with EH1 is named for EJ.
7. **Live echo.** If her face is ever rendered from anything driven by z^∘, her self-read becomes an efference echo (X3 B3).
   - *Repair:* the `self_write` row (already drawn) is the factor on that route. Where it is set is not this design's choice.
8. **Module collapse.** MoE-type gates can fall onto one module.
   - *Repair:* distinct initialisations, and usage logged at the gate. No balancing term is added, so the objective stays one likelihood. If usage collapses, K = 1 is the honest arm.
9. **The posterior summaries cost extra generator passes** (≈ 0.6 M multiply-adds per frame).
   - *Repair:* carrying them would be a fourth stored variable; the recompute keeps the count at three.

---

## 15. Open

- **Whether a second-order slot is supported by data** (order 1 or 2): Rule A at training.
- **What reading him through her own body costs on his forecast:** `untied` and `both`, reported, never adopted.
- **The EJ join `key = inverse` with EH1:** per-frame form only.
- **Every operator switch.**

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
