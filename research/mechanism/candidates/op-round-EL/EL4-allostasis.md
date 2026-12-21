# EL4: body variables to regulate, learned by prediction (interoception and allostasis)

## Count and length, first

- **Count: three display lines, standalone and in every join offered here.**
  - (1·b) is the body step: a bounded recurrence with two rates.
  - (2·b) is the deficit expected at each horizon, read from that step's own closed form.
  - (3·b) is the read, keyed and sharpened by her deficit.
  - **Convention:** CCEB1's, as CCEH1 and CCEK1 keep it. A stated MLP, a ring buffer, softmax attention over a ring, sparsemax and sigmoid are primitives. A recurrence that carries gradient is an equation. A per-horizon closed form counts in the line that uses it (CCEH1's c_ℓ ruling).
  - **The strict reading is used throughout:** (1·b) is counted as an equation, even though it is a diagonal linear recurrence in ζ with input-dependent coefficients (the Mamba/S6 form). Under the brief's "linear recurrence" primitive it could arguably be free. Where that ruling would change a count, the count is shown both ways (§5, J-b3) and left to CCEL1.
- **Tokens on CCEH1's footing.** CCEH1's len.py was copied unchanged to /tmp/claude-0/EL4/len.py and run over this file's display blocks and over EK1's. It is a private check, not evidence.

  | Line set | Tokens | Nearest entrant it contains or joins | Change |
  |---|---|---|---|
  | **EL4 standalone**: (1·b) 104, (2·b) 54, (3·b) 128 | **286** | v6 chain primary (1·ch) + (3): 248 (EK5 245). It is the only entrant whose state is meant to be slow, and the one EL4's join contains | **+15 %, longer** |
  | | | v6 S: 273 | +4.8 % |
  | **J-b2: EL4 inside v6's chain**: (1·ch) 92, (1·b) 104, (3·b″) 259 (v6's line (3), with the deficit's closed form written inline) | **455** | chain primary 248 | **+83 %, longer**. It contains the chain primary exactly at W_Q = 0, W_π = 0 and w_δ¹ = 0 (§5) |
  | | | v6 `key = inverse` (C): 500 | −9 % |
  | **J-b3: EL4 inside S or C** | 4 lines strict: S 480, C 561. If CCEL1 rules (1·b) a primitive: 3 lines, (1S), (2S), (3·b″) = 376 | v6 S 273 | **not offered at the strict count** (§5) |

- **In short:** three equations, 286 tokens. That is longer than the shortest slow state in the line (the chain, 248), because EL4 adds two things no entrant has: a bounded two-rate body step, and a read keyed by a deficit that is exactly zero at satiation. Inside v6 it runs on the chain's two lines at 455 tokens, still three lines. It replaces no entrant.

---

## The three equations

$$
\textbf{(1·b) body}\qquad \zeta^p_t=\zeta^{*p}_t+\big(\zeta^p_{t-1}-\zeta^{*p}_t\big)\odot e^{-\Delta t_t\,(\iota^p_t+\ell^p_t)},\quad \zeta^{*p}_t=\iota^p_t\oslash(\iota^p_t+\ell^p_t),\quad (\iota^p_t,\ell^p_t)=r_b\,\sigma\big(\mathrm{MLP}_b[\,m^p_t\odot f^p_t;\ m^{\bar p}_t\odot f^{\bar p}_t;\ m_t\,]\big)
$$

$$
\textbf{(2·b) deficit}\qquad \delta^p_t(\tau)=\Big[\,\xi-\zeta^{*p}_t-\big(\zeta^p_t-\zeta^{*p}_t\big)\odot e^{-\tau\,(\iota^p_t+\ell^p_t)}\Big]_+\oslash\,\xi
$$

$$
\textbf{(3·b) read}\qquad \big(\mu^r_t(\tau),\,\sigma^{2\,r}_t(\tau)\big)=\Big(\mu^r,\ \sigma^{2\,r}\oslash\big(\mathbf 1+W^r_\pi\,\delta^0_t(\tau)\big)\Big),\quad (\mu^r,\sigma^{2\,r})=D_\theta\Big(\mathrm{VIB}\big(\Pi\big[\,x_t;\ \textstyle\sum_{i\in\mathcal W_t}\operatorname{softmax}_i\big(\delta^0_t(\mathcal T)^{\top}W_Q^{\top}W_K\,g_i/\sqrt{d_k}\big)\,W_Vg_i;\ \delta^1_t(\mathcal T)\,\big]\big),\ \kappa_t,\ \varphi(\tau)\Big)
$$

### Where-list (symbols, shapes, constraints)

- **Seats.** p ∈ {0, 1}: 0 is her and 1 is him, as v6 assigns seats; p̄ is the other seat. **The same parameters run on both seats.** So his body variables are read through her body law (Principle 3), and his seat's pass is detached from θ_b (`body_grad = self`, R's rule in v6: his frames never train her body law).
- **Inputs, per 100-ms frame.**
  - f^p_t ∈ ℝ⁶⁵: the person's cleaned channels, as in v6: `face_bs` 52, `head_deg` 3, `voice` 9, log(1 + `stt_word_emits`).
  - m^p_t ∈ [0, 1]⁶⁵: v6's write mask (presence × validity × K4 × `self_write`), so his covered groups enter her step at `k4_write`.
  - m_t: both masks, given as input, so that "unseen" is never the value 0.
  - Δt_t: the step's elapsed time (0.1 s on a frame; the drawn gap on a gap step).
  - g_i = [f_i; m_i] ∈ ℝ²⁶⁰: one ring record (both seats, cleaned).
- **State.**
  - ζ^p_t ∈ (0, 1)ⁿ: the body variables, n = 8 per seat, fp32, carried across chunks and detached at chunk edges as in v6.
  - 𝒲_t: a ring of the last W = 600 lived frames of the life (60 s), as cleaned records (fp16). It is a primitive: v6's ring (A7) is reused.
- **Rates.**
  - ι (intake) and ℓ (load) lie in (0, r_b) per variable. They come from one stated MLP, MLP_b: 260 → 128 (GELU) → 16, through a sigmoid scaled by r_b = 1 s⁻¹. That fixes the fastest time constant at 1 s. The constant is labelled, and its bite (the share of frames within 1 % of r_b) is logged.
  - The rates are initialised slow (time constants log-uniform on 30 s – 1 h). **Slowness is learned, not imposed.** If every learned time constant is under 10 s, the report says the operation learned fast variables.
- **Balance point.** ζ* = ι ⊘ (ι + ℓ) ∈ (0, 1) is the value the present inputs would hold ζ at. Ramsay and Woods (2014) call this a balance point, against a fixed set point. It moves with context.
- **(2·b).** τ ranges over v6's seven windows 𝒯 (bin centres in 0.1–60 s). δ^p_t(𝒯) ∈ [0, 1]^{7n} is the stack.
  - ξ = ξ_max σ(θ_ξ) ∈ (0, ξ_max)ⁿ is a learned satiation level per variable. ξ_max = 0.9 is an engineering constant, labelled, so that ζ ≥ ξ is reachable at finite rates.
  - **[·]₊ is a ramp.** The deficit is exactly 0 wherever the anticipated ζ is at or above ξ.
- **(3·b).**
  - x_t, Π, VIB, D_θ, κ_t and φ(τ) are v6's: the context built by `build_x` from both people's recent window, the projection, the bottleneck, the decoder, the known turn inputs and the horizon code.
  - **x_t never reads ζ or δ.** This is I23: the carried context and every write are need-blind.
  - W_Q ∈ ℝ^{32×7n}, W_K and W_V ∈ ℝ^{32×260}, d_k = 32.
  - W^r_π ∈ ℝ_{≥0}^{65×n} per seat of the forecast, with entries ≥ 0 (softplus). Its gate is 1 at δ = 0. This is D6: need may scale precision or key a read, never shift a mean directly.
  - δ¹ (his deficit, read through her law) enters Π as context through a weight w_δ¹. It is a reading of him, not her need.
- **Exact facts by construction** (each pinned by a test, §2):
  - ζ ∈ (0, 1) for any Δt and any rates;
  - one step of Δt equals two steps of Δt/2 at constant rates;
  - on a gap step every m = 0, so the rates are the learned rest rates MLP_b(0), and (1·b) is exact over any gap length;
  - where δ⁰_t(𝒯) = 0, the query is 0, the ring read is the uniform mean of 𝒲_t, the gate is 1, and ∂(read)/∂ζ⁰ = 0. **At satiation her body has exactly no effect on what she reads.**

---

## In words

- She carries a few slow numbers. Each is held between empty and full by two learned rates: what is coming in (intake) and what is being spent (load).
- Both rates are read from both people's present features. Which features fill a variable and which drain it is learned. Nothing names a variable, a satisfier, a need, a situation or a feeling.
- From the same two rates she also knows where each number is heading over the next minute. **Her deficit is how far below "enough" it is expected to be at each horizon.** It is exactly zero when a variable is expected to be full enough.
- The deficit does two things only. It chooses which of the last minute's moments she looks at (need as the query of an attention over her lived frames), and it sharpens how sure she is about the channels it bears on.
  - It never writes memory, never changes her context, and never moves a forecast's mean except through which lived moments are selected.
  - When nothing is lacking, her reading is need-free, exactly.
- She reads his body with her own law: the same equations on his features give her his deficit, which she uses as context.
- Everything is trained by forecasting both people's next minute, and by nothing else. **Seamless has no physiology.** So these are not measurements of a body. They are slow, bounded, satiable quantities inferred from how two people look and sound, of the form Principle 2 asks for.

---

Designer EL4, round EL, 2026-12-21. Slot (op-round-EL/00-brief.md, row EL4): **body variables to regulate, learned**, from a new field (interoception and allostasis).

**Read:**
- the EL brief (its Rules for a design followed as written);
- problem-core-operation.md (the 2026-12-21 decision last);
- brief.md at the repository root (Goal; Principles 1–10, especially 2 and 6; the "need-conditioned attention" direction);
- report.md: the summary, the open list with its context notes through round EK, and Report 136;
- critic-CCEK3 (§1b checklist, §3 rulings, §7 on why this slot exists, §8);
- critic-CCEH1 (the token convention);
- EK1 (v6: lines, flags, rows, forward pass, objective, budget, memory, comparison, §8 routes);
- EK6 (§11 per-epoch figures; the fidelity rule);
- EJ6 (one epoch per full run);
- the X-files X1 K1, X2 I23–I26, X3 C4 and D1–D6;
- the field notes in research/: keramati-gutkin-2014, sterling-2012, barrett-simmons-2015, seth-2013, stephan-2016, ramsay-woods-2014, yoshida-sprekeler-gutkin-2025-hrrl, chen-2015;
- seamless-interaction.md and seamless-interaction-limitations.md, for what the dataset holds;
- training/data/README.md, training/data/loader.py and engine/boundary/voice.py's header, for shapes and channel meanings only.

**No data was opened. Nothing was trained, simulated or run.**

**Web (search only, no downloads), confirming bibliographic details of primary sources not already in research/:**
- Pezzulo, Rigoli and Friston 2015, Progress in Neurobiology 134:17–35;
- Sennesh, Theriault, Brooks, van de Meent, Barrett and Quigley 2022, Biological Psychology 167:108242;
- Tschantz, Barca, Maisto, Buckley, Seth and Pezzulo 2022, Biological Psychology 169:108266.

Their content below is from the abstracts and from memory, and is said so. Barrett 2017 (the "body budget", in *How Emotions Are Made* and in "The theory of constructed emotion", SCAN) is cited from memory.

**Private checks in /tmp/claude-0/EL4/** (not evidence): len.py (CCEH1's script, unchanged) over blocks.md and join.md; one parameter and multiply-add tally.

---

## 0. What the field gives, and what EL4 takes from it

| Source (read where marked) | Claim used | In EL4 |
|---|---|---|
| Sterling 2012 (abstract and Sterling 2018, read; research/sterling-2012-allostasis.md) | efficient regulation anticipates needs before they arise; errors are remembered and used | (2·b) reads the deficit **expected** at each horizon from the present rates. That anticipation is the allostatic part, learned through the rates |
| Keramati and Gutkin 2014 (read in full; keramati-gutkin-2014) | drive as a distance from a setpoint; reward as drive reduction; satiety built in; anticipatory responding learned | **The drive's form is kept** (zero at the setpoint, growing with distance); **reward is not.** No drive reduction is a loss term, and there is no act |
| Ramsay and Woods 2014 (read; ramsay-woods-2014) | the regulated level is a balance point of all influences, not a set point | ζ* = ι ⊘ (ι + ℓ) is exactly a balance point, moving with context |
| Barrett and Simmons 2015 (read; barrett-simmons-2015); Barrett 2017 (memory) | visceromotor predictions are slow; error can be reduced by updating, by acting, or by changing precision and sampling; the body budget | EL4 has the first and third ways: (1·b) updates; the deficit sets precision and what is sampled from memory. **The second (acting) needs her own acts (EL3)** and is not wired |
| Seth 2013 (read; seth-2013) | interoceptive inference; active inference through attenuated precision; emotion as the best explanation of body signals | precision gating by the deficit; affect read out, never set (probes, §8) |
| Pezzulo, Rigoli and Friston 2015 (abstract, search) | priors over interoceptive states act as drives that enslave action | the deficit is a prior-shaped read. **It enslaves only reading here, never action** |
| Sennesh et al. 2022 (abstract, search) | interoception as modelling, allostasis as control, by analogy with motor control | the control half waits for EL3's generator. EL4 is the modelling half plus its read |
| Tschantz et al. 2022 (abstract, search) | homeostatic, allostatic and goal-directed control as distinct generative models | EL4 is "allostatic" only in its forecast. Their goal-directed level needs acts and is left out |
| Chen et al. 2015 (read; chen-2015) | food detection drops hunger-neuron activity within seconds, before intake; it rebounds about ten times more slowly if the food is withdrawn | a reason to let **sensed** inputs move intake ι at once (ι reads present features, not consumed outcomes). Asymmetric speeds are learnable through separate ι and ℓ |
| Stephan et al. 2016 (read; stephan-2016) | a homeostatic reflex as a clamped prior; dyshomeostasis as chronic interoceptive surprise | not used as a law. A probe of "chronic deficit" is a read (§8) |
| Yoshida and Man; Yoshida, Sprekeler and Gutkin 2025 (read; research/) | another's state read through one's own homeostatic model | **his ζ¹ by her own law** (Principle 3) |

**What no source supplies and EL4 cannot either:** a measured body. Every model in this field is fitted to, or simulated on, physiological variables. EL4 has none (§4).

---

## 1. Parameters, state, inputs, outputs, cost

### 1.1 Parameters (rough; private tally, not evidence)

| Block | Shape | Count |
|---|---|---|
| MLP_b | 260 → 128 → 16 | 35.5 k |
| θ_ξ | n = 8 | 8 |
| W_Q, W_K, W_V | 32 × 56; 32 × 260; 32 × 260 | 18.4 k |
| W^r_π (two seats) | 2 × 65 × 8, softplus | 2.1 k |
| Π's extra input columns (32 ring summary + 56 of δ¹) into the 512-wide projection | 88 × 512 | 45 k |
| **Body total** | | **≈ 0.10 M** |
| v6's reader without the map (`build_x`, LN + MLP 566 → 576 → 512, VIB, heads, D_θ) | as v6 | ≈ 0.75–0.9 M (estimate from EK1 §3.1 minus the map's W₀ and keys) |
| **EL4 standalone** | | **≈ 0.85–1.0 M** |
| **J-b2 (inside the chain, m = 6)** | chain 1.26 M + 0.10 M | **≈ 1.36 M** |

### 1.2 State

- ζ [B, 2, 8] fp32;
- the ring 𝒲 [B, 600, 260] fp16 (20 MB at B = 64), with cached keys and values [B, 600, 2 × 32] fp16;
- a no-gradient bf16 carry for ζ, as v6's `comp_add`. This matters only on gap steps with slow rates; the step is written in increment form, ζ_t = ζ_{t−1} + (ζ* − ζ_{t−1}) ⊙ (−expm1(−Δt k)), with k = ι + ℓ.

### 1.3 Inputs and outputs

- **In:** v6's per-frame inputs (raw features of both people, `face_present`, Δt, gap flag, reset, operator rows u).
- **Out:**
  - (μ^r(τ), σ²^r(τ)) for both people's 65 channels at 7 windows, as v6;
  - δ⁰ and δ¹ [B, 2, 7, 8], available only to the read and to detached probes (§8).

### 1.4 Cost per frame (both seats, B = 1, forward; multiply-adds)

- Body step: 2 × 35 k = 70 k.
- Ring keys and values for the new frame: 17 k.
- Attention scores and values over W = 600: 38 k.
- Query: 1.8 k.
- **Body and ring read: ≈ 0.13 M.**
- **Standalone with v6's reader: ≈ 2–3 M** (estimate). **J-b2: the chain's 16–19 M + 0.13 M.**
- Both are inside a live 10-Hz budget on the Mac.

---

## 2. Forward pass (30 lines) and tests

```python
# B streams; seats 0 her, 1 him; n=8 body variables; T=7 windows; ring W=600 frames; v6 primitives reused
def body_step(inp, st, W, cfg):                                        # pure: (inputs, state) -> (reads, state)
    st = tree_where(inp.reset, W.init_state(), st)                     # a life's birth only; no reset at a new partner
    zeta, cz, ring, kv, aux = st                                       # zeta [B,2,n] fp32; cz bf16 carry (no grad)
    f, v = inputs.clean(inp.raw, inp.face_present, W.pop)              # NaN pitch, absent face: value 0, m = 0; before anything
    m = lived.mask(v, inp.u, cfg)                                      # presence x validity x K4 (k4_write per group) x self_write
    dt = cfg.step_time(inp.dt, inp.gap, inp.u, W.theta_blind)          # gap_carry = blind: learned const; body_gap = held: 0 on gaps
    g = cat(f * m, m, -1)                                              # [B,2,130]: "unseen" is a mask, never a zero value
    own = cat(g[:,0], g[:,1], -1); oth = cat(g[:,1], g[:,0], -1)       # her seat: (hers, his); his seat: (his, hers)
    io = W.r_b * sigmoid(W.mlp_b(stack([own, oth], 1)))                # [B,2,2n] intake and load in (0, r_b)
    io = cat(io[:,:1], io[:,1:].detach_params(W.mlp_b), 1)             # body_grad = self: his pass does not train theta_b (R's rule)
    iota, ell = io.split(n, -1); k = iota + ell; zs = iota / k         # balance point
    zeta, cz = comp_add(zeta, (zs - zeta) * -expm1(-dt * k), cz)       # (1·b), increment form; exact over any dt
    xi = W.xi_max * sigmoid(W.theta_xi)
    dlt = relu(xi - zs[...,None,:] - (zeta - zs)[...,None,:] * exp(-W.tau[:,None] * k[...,None,:])) / xi   # (2·b) [B,2,T,n]
    ring, kv = ring_push(ring, kv, own[:,0], W.Wk, W.Wv)               # her lived frame record (both seats), fp16; ring is a primitive
    x = W.build_x(f, v, inp, aux, cfg)                                 # v6's context; never reads zeta or dlt (guard.body_write_blind)
    qv = W.Wq(dlt[:,0].flatten(1))                                     # need as query; 0 when satiated
    att = softmax(qv[:,None] @ kv.k.transpose(-1,-2) / sqrt(32), -1)   # [B,1,W]; uniform when qv = 0
    rsum = (att @ kv.v).squeeze(1)                                     # lived content only
    ctx = cat(x, rsum, W.w_d1 * dlt[:,1].flatten(1), -1)               # his deficit as context (his_body = context)
    with autocast(bf16): mu, s2 = W.D(W.vib(W.Pi(ctx)), inp.kappa, W.phi)   # v6's decoder at the seven windows
    s2 = s2 / (1 + softplus(W.Wpi) @ dlt[:,0].transpose(-1,-2))        # precision gate per channel and window; 1 at dlt = 0
    aux = W.aux_step(aux, f, v)                                        # v6's normalisers and trackers (no gradient)
    loss = harness.L_total(mu, s2, inp.future, inp.u, cfg)             # NLL of both people + VIB + K4 terms; nothing else
    probes = W.probes(zeta.detach(), dlt.detach())                     # read-outs (arousal-, valence-like) reach nothing
    return (mu, s2), (zeta, cz, ring, kv, aux), loss, probes
```

The J-b2 forward is v6's `map_step` with `second = chain`. It differs in two places. `body_step`'s lines 3–15 run before `build_x`. `W.key.read_key` adds W_Q δ⁰ to the read scores only, before the sparsemax; write addresses never see it. Line (3)'s variance takes the same gate, and δ¹ enters Π.

**Tests** (named; each must pass before any run):
- `body.bounded`: ζ ∈ (0, 1) after 10⁵ random steps, with Δt from 0.1 s to 1 day, in fp32 and fp64.
- `body.semigroup`: one step of Δt equals two of Δt/2 at constant rates, to 1e-6 at Δt = 1 day; 36,000-frame fp32 runs match fp64 under `comp_add`.
- `body.satiation_exact`: on frames with δ⁰ = 0, the read is bit-for-bit the need-free read (W_Q = 0, W_π = 0), and autograd gives ∂(μ, σ²)/∂ζ⁰ = 0.
- `body.write_blind`: ∂x/∂ζ = 0. Under J-b2, every write address and every chain write has zero gradient with respect to ζ and δ.
- `body.nan_free`: NaN f0, missing voice blocks and absent faces enter as m = 0; no NaN anywhere in a forward and backward pass with every invalid pattern.
- `body.k4`: his groups enter her step multiplied by `k4_write`; the word clause at factor 1.
- `body.his_grad`: θ_b's gradient from his pass is 0.
- `body.nest_chain`: J-b2 at W_Q = 0, W_π = 0 and w_δ¹ = 0 is v6's chain primary bit for bit.
- `body.nest_reader`: standalone at the same zeros is the no-body ring reader.
- `body.gap_held`: under `body_gap = held`, ζ is unchanged across a gap step.
- `guard.body_*`: the routes of §9.3.

---

## 3. Training data, objective, and why this objective

- **Data:** v6's (EK1 §4).
  - The Seamless Interaction train split: 100-ms windows of both people, with the 65 live channels per person, `face_present`, Δt and the gap flags.
  - Lives of 4–40 chained interactions with gaps from the harness's law (0 with p = 0.1, else log-uniform on 10 s – 1 day).
  - Validation and test on the harness's split with `eval_disjoint`.
  - B = 64, L = 600 chunks with detached carried state, one epoch per full run (EJ6 §2.3).
  - Similar real dyadic data could enter only through the same feature pipeline; none is booked.
- **Input validity:** every channel goes through `inputs.clean` before MLP_b, the ring, any normaliser or any cast. Invalid frames (NaN pitch, a missing voice block, an absent face whose zeros are values) are "not seen": value 0 with m = 0, and m is itself an input. A gap step has m = 0 everywhere.
- **Objective:** the harness's L_total, unchanged.
  - Its terms: the per-horizon Gaussian NLL of both people's future features over the seven windows, from (3·b) or (3·b″); the VIB term; and the K4 terms with shares (0.4, 0.2, 0.4), the word clause at factor 1, and (iii)'s two labelled forms.
  - **Nothing else:**
    - no loss on ζ, δ, ι, ℓ or ξ;
    - no term rewards intake, satiation or drive reduction;
    - **no term rewards any change in his expressions**, so satisfiers are never a loss term;
    - no physiological target, since none exists.
  - Probes train only on their own losses, with stop-gradient inputs, and reach nothing (`guard.probe_grad_zero`).
- **Why this objective makes the state carry what Principles 2 and 6 ask.**
  - The only route from ζ to the loss runs through her read: which lived moments of the last minute she selects, and how sure she is per channel and horizon. So ζ is paid exactly when a slow, bounded quantity, filled and drained by both people's features, predicts what in the recent past matters for the next 0.1–60 s, and how predictable each channel will be.
  - That is the body-budget hypothesis made trainable: a slow internal balance that sets precision and selects what is sampled (Barrett and Simmons 2015; Seth 2013).
  - **The form carries the principles; the loss does not:**
    - ζ is bounded (it cannot store arbitrary content: eight numbers in (0, 1), each moved only by a positive intake toward 1 and a positive load toward 0);
    - intake's effect shrinks as ζ fills (the (1 − ζ) factor inside ζ*), which is satiability;
    - the read is exactly need-free whenever every expected deficit is zero (Principle 6: "once the need is met, its pull fades", here to exactly zero);
    - the deficit reaches only a query and a precision gate (D6), never the carried context or any write (I23).
  - Principle 2's "innate set of body variables to regulate" is met in **count and form** (n and the two-rate bounded law are innate). What fills and drains each variable, at what speeds, and when it is "enough" (ξ) are learned. Valence or arousal are read out of it, never set (§8).
  - **What the objective cannot give:** any guarantee that a ζ_k means something physiological, or that a ζ_k behaves like the social need Principle 6 names. That is a probe question after training (§4, §13 O1–O3).
- **Synthetic gap law (labelled, as in v6).**
  - Gap lengths in training are drawn independently of the recordings, which carry no dates.
  - On a gap step (1·b) relaxes ζ toward the rest balance MLP_b(0) at the rest rates, by an exponential in Δt. **That Δt-shape is set by construction.** Whether carrying ζ across a gap helps the forecasts after it is scored. **How ζ should evolve over real hours of absence is not identifiable from Seamless.**
  - Rates slower than about a minute are initialisation, plus ≤ 60 s (≤ 120 s in long runs) of pre-gap credit, plus the gap law's construction, labelled so.
  - `gap_carry = blind` (v6's baseline cell) runs for EL4 too. Under it, Δt on gaps is a learned constant, and the cell shows whether anything beyond "carry" was learned.
  - `body_gap ∈ {rest, held}` is drawn ½ / ½ per life (§9.1).

---

## 4. What Seamless can and cannot train, and what "no physiology" means

| Channel or source | Trains EL4? | How, or why not |
|---|---|---|
| Her `face_bs` (52), `head_deg` (3) | **yes, as inputs to ι, ℓ and as forecast targets** | the rates are paid only through her read's forecasts of both people (≤ 60 s horizons, ≤ 60-s chunks) |
| Her `voice` (9): f0 (NaN-cleaned), voiced share, energy, VAD share, BU, r, q, BRE, a_on | **yes, as above** | the nearest things in Seamless to a body-side signal are acoustic: BRE (unvoiced vocal energy), q (tilt of unvoiced noise; inhaled noise reads higher, voice.py), energy and a_on (vocal effort). **They are traces of breathing and effort in sound, not interoceptive afferents** |
| His face, head, voice, words | **yes, as "other" inputs to her rates** (at `k4_write` under strict readings) and as his seat's own inputs to ζ¹ | which of his features raise intake is learned; nothing selects them |
| `stt_word_emits` (both) | yes, inputs at factor 1 (K4's word clause) | as above |
| Mimi codes, `text_last` | **not used** | not in v6's 65 channels; adding them is a v6 interface question, not EL4's |
| The pair-level turn labels (`who`, `floor`, `silence_kind`, `bc_a`, `bc_b`) | **never inputs** | they name situations (`rows.no_named_inputs`); κ_t enters only the decoder, as in v6 |
| 1P-IS self-report annotations (751, 1.1 h, free text, written about 24 h later; seamless-interaction.md) | **cannot train it; not used** | they are labels (Principle 1), tiny, and unscaled. At most a qualitative reference for probes after training, never a target |
| `relationships.csv` (familiar / stranger), BFI | **never inputs** | they name a situation or trait. At most an evaluation stratum if the harness defines one; none is proposed here |
| Heart rate, HRV, respiration rate, skin conductance, temperature, glucose, cortisol, sleep, food intake | **absent from Seamless** | no variable of EL4 can be checked against any of them |
| Time within a real session; fatigue across interactions; the same partner across days | **not trainable** | interaction order within a session and session dates are not released, and lives chain interactions with synthetic gaps. Repeat partners exist only among V00's improvised actor pairs, in an unknown order |
| Real absences (minutes to days) | **not trainable** (synthetic gap law) | §3 |

**What "Seamless has no physiology" means for this design, plainly:**
1. ζ is an **exteroceptive inference of a slow budget from expressive behaviour**, not interoception. In Barrett and Simmons's terms, there is no ascending signal to compare a prediction with. EL4 learns which slow internal balance best explains how two people's faces and voices will go, in a form that makes that balance satiable and regulatory-shaped.
2. In training, each seat is a human with a real body, so ζ is fitted to whatever slow bodily and attentional states leave traces in features within a minute and across chained interactions. **Live, her ζ runs on her own rendered features** (from EL3's generator once it exists; until then, on whatever drives her face) **and on his.** She has no viscera. Her "body" is this law.
3. **No ζ_k may be called energy, arousal, hunger, fatigue or bond in the mechanism.** Calling one so is a probe result with its own evidence. Absent such evidence the variables stay "body variables 1–8".
4. Principle 6's sentence that the partner's affiliative signals satisfy the bond need is met only in form: every ζ_k is satiable, and any of his features may become an intake of any ζ_k by learning. **Whether one variable comes to behave like a social need is not something Seamless can show.** Showing it would need living (S6) or data with a social-satiety manipulation, which this search does not have.
5. Anything beyond a minute (how a variable should drift over hours or days) is innate form plus the synthetic gap law. That part is labelled **"innate form, data-silent"** in every report.

---

## 5. How EL4 sits beside or inside v6

- **J-b1, beside (standalone; 3 lines, 286 tokens).**
  - EL4 is its own entrant: v6's reader (context, VIB, decoder) without the map, plus the body and the need-keyed ring read.
  - Its baselines are the no-body reader (`body.nest_reader`), A0, EB1's no-map reader and the matched GRU. It writes nothing into v6.
  - It is the cheapest way to learn whether the body form pays its way (§7).
- **J-b2, inside v6's chain (3 lines, 455 tokens): (1·ch), (1·b), (3·b″).**
  - The chain primary has two lines, (1·ch) and (3). EL4 adds (1·b) and replaces (3) with (3·b″): v6's line (3) with the read key q̃ = sparsemax(s^{q,r} + W_Q δ⁰(𝒯)), the precision gate on the variance, δ¹ in Π, and the deficit's closed form inline.
  - The chain's writes, Â, its exponential and its leaks never see ζ or δ (I23; `body.write_blind`).
  - **Nesting:** at W_Q = 0, W_π = 0 and w_δ¹ = 0 it is v6's chain primary bit for bit (`body.nest_chain`).
  - **Why the chain:** it is the entrant meant to hold content that outlasts its cause. Need keying which depth of lived content she reads is the brief's "what the agent needs selects what it remembers".
  - **Not offered:** chain with momentum (four lines).

$$
\textbf{(3·b″) read in v6}\qquad \big(\mu^r_t(\tau),\,\sigma^{2\,r}_t(\tau)\big) \;=\; \big(L\,G_\tau\,o^r_t,\ (L\,G_\tau)^{\odot2}\,v^r_t\oslash(\mathbf 1+W^r_\pi\delta^0_t(\tau))\big)\;\oplus\;D_\theta\Big(\mathrm{VIB}\big(\Pi[\,o^r_t;\ \varrho^r_t;\ M_t\tilde q^r_t;\ \bar\kappa^r_t;\ c^r_t;\ \delta^1_t(\mathcal T)\,]\big),\ \kappa_t,\ \varphi(\tau)\Big),\quad \tilde q^r_t=\operatorname{sparsemax}\big(s^{q,r}_t+W_Q\,\delta^0_t(\mathcal T)\big),\quad \delta^p_t(\tau)=\Big[\,\xi-\zeta^{*p}_t-\big(\zeta^p_t-\zeta^{*p}_t\big)\odot e^{-\tau(\iota^p_t+\ell^p_t)}\Big]_+\oslash\xi,\quad \underbrace{\big(o^r_t,\ v^r_t+o^{r\,\odot2}_t\big)=\textstyle\sum_{i\in\{0\}\cup\mathcal R^r_t}\operatorname{softmax}_i\big(s^r_{i,t}\big)\,\big(V^r_{i,t},\ V^{r\,\odot2}_{i,t}+\hat\Sigma^r_{i,t}\big)}_{\text{per block } b}
$$

  Here s^{q,r}_t is v6's read score before the sparsemax; all other symbols are v6's line (3).

- **J-b3, inside S or C: four lines at the strict count, so not offered.**
  - (1S), (2S), (1·b), (3·b″) is 480 tokens; on C it is 561.
  - **If CCEL1 rules (1·b) a stated linear recurrence** (diagonal in ζ, input-dependent coefficients, an exact zero-order hold: the S6 primitive with a stated MLP), J-b3 is three lines, 376 tokens on S (+38 % against S's 273), and every v6 setting could carry the body.
  - This file does not make that ruling.
- **With EL2 (Principle 3 complete).** `body_input = reading` passes his features through the one frozen R (d = 32) before they enter MLP_b: his frames then reach her body only through her own body map. It is chosen by the harness's one fidelity rule, never by loss; `raw` is reported with its price. **No line changes:** R counts inside (1·b), at about +20 tokens by EK1's display of R.
- **With EL3 (her own acts).** Her ζ⁰ would run on her generated frames, and δ⁰ is the natural argument of ϑ_N's site and of any act-valuing route. **This file wires neither** (§9).

---

## 6. Comparison with existing operations

| Operation | What it keeps | What EL4 shares | What EL4 can represent or learn that it cannot, or why EL4 is not just it |
|---|---|---|---|
| **Attention** (Vaswani et al. 2017) | every past token, read by similarity | (3·b) is softmax attention over the last 60 s of lived frames | **the query is a learned, bounded, satiable deficit, not a token**, so what she reads is selected by what she lacks. At satiation the query is exactly 0 and the read is the plain mean. Attention has no state that saturates, and no read that switches itself off |
| **SSMs (S4, S4D, Mamba)** | a linear state with learned, input-dependent decay | (1·b) is an input-dependent diagonal recurrence with an exact zero-order hold, as in S6 | two positive rates with the state confined to (0, 1), and a balance point ι/(ι + ℓ) that moves with context. A Mamba state is unbounded and signed, and its read is a linear projection. EL4's read is a ramp that is exactly zero above a learned level, and it may only key and sharpen. **The difference is form, not capacity**; §13 O1 states the test |
| **Linear attention, fast weights, DeltaNet** | an associative matrix written by outer products | nothing written by outer products | EL4 writes nothing. It is a regulator that keys a memory, not a memory |
| **LSTM / GRU** | a gated vector state | sigmoid-bounded gates | a GRU's state can encode anything and feeds back into itself and every output. ζ feeds back only through its own rates, which read the inputs and never ζ itself, and reaches outputs only through query and precision |
| **NTM / DNC** | external memory with content and location heads | content-addressed read of a ring | the read key is not learned from content. It is the body's deficit, so need chooses what is recalled (CY2's "need may choose what a memory sees, never how it counts it") |
| **Homeostatic RL** (Keramati and Gutkin 2014; HRRL 2025) | a known internal state, a known setpoint, outcomes K, actions, reward = drive reduction | a drive that is zero at the setpoint and grows with distance; anticipation | **EL4 has no reward, no action, no given setpoint and no given outcome.** The internal state, its satisfiers and its satiation level are learned by prediction from expressive data. HRRL's equivalence (discounted drive-reduction reward = discounted setpoint deviation) needs acts, and EL4 deliberately does not take that step (Principle 6; `seek.forecast` open) |
| **Active-inference interoception** (Seth 2013; Pezzulo et al. 2015; Tschantz et al. 2022) | generative models of interoceptive signals; precision as attention | precision set by the body; prior-shaped drives | they observe a body signal and fit an innate preference; EL4 observes none and learns the preference level ξ. Their action half is absent here |
| **Kalman and Bayesian fast weights** | a posterior with its precision | precision in the read | EL4's precision change is need-driven, not evidence-driven; it sits beside v6's certainty, not in place of it |
| **v6** (EK1) | a map of moments to lived futures, written by error, with certainty, changeability, coupling, events and the chain as hosted states | the read line, the context, the ring and the loss | **no v6 state is bounded and satiable, and no v6 read is keyed by anything internal but the context.** "Every entrant is a forecaster of both people's features" (CCEK3 §7). EL4 is a forecaster too, but it holds a regulated variable whose only effect is need-conditioned attention and precision |

---

## 7. Recipe, baselines, budget, memory

### 7.1 Recipe

- **Phase 0** (inside the harness's, +0.2–0.4 GPU-h): §2's tests on the card; `mem.reserved` for both run types; κ̂ on the real iterator.
- **Curriculum (first 15 %):**
  - the ramp in (2·b) is leaky (slope 0.01 below zero, annealed to 0 by 15 %) so that ξ and the rates get gradient before satiation is reachable. This is engineering, labelled; it never runs at evaluation.
  - Rates start slow (§Where-list).
- **Main phase:** every operator row drawn as the harness draws it; `body_gap` ½ / ½ per life; the K4 phase as the harness.
- **Optimiser and precision:** AdamW on the harness's schedule; bf16 only inside the MLPs and the decoder; ζ in fp32 with the bf16 carry; B = 64, L = 600; one epoch per full run.

### 7.2 Baselines (what EL4 must beat when trained)

All of them see the same data, loss and operator-row draws.
- **The no-body reader** (`body.nest_reader`: W_Q = W_π = 0, w_δ¹ = 0) at equal parameters (context hidden widened): **the decisive comparison for J-b1.**
- **The free-latent control**, at the same n and equal parameters: an S6-style signed recurrence z_t = e^{−Δt k_t} ⊙ z_{t−1} + B_t u_t, which enters the query, the gate (through softplus) **and** the decoder context, so it may shift means. It is the "just another latent forecaster" form; §13 O1 says how it is read.
- **Precision-only** (W_Q = 0) and **query-only** (W_π = 0).
- **n ∈ {4, 16}** against 8.
- `his_body = off` (w_δ¹ = 0).
- **The gap-blind cell.**
- The harness's A0, EB1's no-map reader, GRU, LSTM and Mamba-style SSMs of matched size.
- For J-b2: v6's chain primary (its nesting), and the chain at matched parameters.

### 7.3 Budget in both hardware classes (GPU-hours; private arithmetic, not evidence)

**Basis:** one epoch per full run (EJ6 §2.3); gates at 20 %. The standalone per-epoch figure is estimated at **1.2–2.2 data-centre h (1.7)**: lighter than v5 S's 1.8–3.1 (no map, no writes) and near the model of the other's 1.5–3.0 (EK6 §11.2). J-b2 is the chain's 4.0–8.9 × 1.03 for the body. Home card = × κ 1.3 / 1.6 / 2.0 (the chain at κ_chain 1.5–2.0, 1.75), replaced by phase 0's κ̂_type.

| Item | Runs | Data-centre range (central) | Home central at 1.3 / 1.6 / 2.0 |
|---|---|---|---|
| EL4 standalone, 2 seeds | 2 | 2.4–4.4 (3.4) | 4.4 / 5.4 / 6.8 |
| Free-latent control, 2 seeds | 2 | 2.4–4.4 (3.4) | 4.4 / 5.4 / 6.8 |
| No-body reader; precision-only; query-only | 3 | 3.6–6.6 (5.1) | 6.6 / 8.2 / 10.2 |
| n = 4, n = 16; `his_body = off`; gap-blind cell | 4 | 4.8–8.8 (6.8) | 8.8 / 10.9 / 13.6 |
| Gates (20 % of each of the 11) | — | 2.6–4.8 (3.7) | 4.8 / 5.9 / 7.4 |
| **J-b2** inside the chain (one full run and its gate; the chain primary is the harness's own run) | 1 | 4.9–11.0 (8.1) | at κ_chain 1.5 / 1.75 / 2.0: 12.2 / 14.2 / 16.2 |
| Evaluation passes and probes | — | 1.0–2.0 (1.5) | 2.0 / 2.4 / 3.0 |
| Phase-0 additions | — | 0.2–0.4 (0.3) | 0.4 / 0.5 / 0.6 |
| **Full set** | 12 | **22–42 (≈ 32)** | **≈ 44 / 53 / 65 h; ≈ 2.2 days at κ 1.6** |
| **Lean set** (standalone, free-latent control, no-body reader, gap-blind; 1 seed; gates; evaluation) | 4 | **6–12 (≈ 9)** | **≈ 12 / 14 / 18 h; ≈ 0.6 days at κ 1.6** |

- **Full set:** ≈ 1.3 data-centre days. **Lean set:** ≈ 0.4 data-centre days.
- **Neither set is proposed for the first wave here.** Which runs are made is the harness's and the operator's.

### 7.4 Memory on a 24 GB home card (private arithmetic, not evidence)

| Run (B, L) | Allocated (GiB) | Reserved est. (× 1.05–1.15) | Headroom with a display / headless |
|---|---|---|---|
| Standalone (64, 600; single-level checkpoints) | 5.5–8.5 | 5.8–9.8 | ≥ 12.7 / ≥ 13.7 |
| J-b2, chain m = 6 (64, 600; two-level 50/7) | 13.3–15.2 | 14.0–17.5 | ≥ 5.0 / ≥ 6.0 |

The ring's attention scores are [B, L, W] = 64 × 600 × 600 fp32 ≈ 92 MB per chunk, recomputed in the backward pass. The ring itself is 20 MB. Neither moves any v6 peak meaningfully.

---

## 8. Rules, flags and read-outs

| Flag | Values (first is the code's starting value; never an operator row) | Chosen by |
|---|---|---|
| `body` | off \| on | J-b1 is its own entrant; J-b2 a hosted setting of the chain |
| `body_form` | satiable \| free | **satiable kept by Principles 2 and 6, never demoted by loss; `free` is a control whose price is reported** (rule 13's pattern) |
| `body_input` | raw \| reading | the harness's one fidelity rule (Principle 3), never loss |
| `body_grad` | self \| both | `self`, as R (his frames never train her law); `both` is a test only |
| `his_body` | context \| off | Rule A |
| `need_reach` | query+precision \| precision \| query | Rule A (D6 allows all three) |
| n | 8 \| 4 \| 16 | Rule A |
| r_b, ξ_max | 1 s⁻¹; 0.9 | **engineering constants**, labelled; their bites logged |
| `gap_carry` | clocked \| blind | `blind` is a baseline cell, never adopted |

**Read-outs (Principle 2: "valence or arousal are read out of it, not set").** These are probes on stop-gradient inputs; they reach no line, no prompt and no act (`guard.probe_grad_zero`). They are labelled probes, never variables:
- the size of the body step, ‖ζ_t − ζ_{t−1}‖ / Δt;
- the forecast change in total deficit, Σ_k (δ_k(τ₇) − δ_k(τ₁));
- the share of satiated variables.

**Logs:**
- per variable: the learned time constants (1 / (ι + ℓ) quantiles), the share of frames satiated (δ⁰ = 0), and the bite of r_b and ξ_max;
- the entropy of the ring attention when δ⁰ > 0;
- the gate's mean per channel group;
- under J-b2, the share of the read key moved by W_Q δ⁰;
- ζ across gap steps under each `body_gap` value;
- route shares of his inputs into her intake per K4 reading.

---

## 9. Operator rows, switches and routes (none decided here)

### 9.1 Rows that touch EL4

| Row | What EL4 does | Neutral? |
|---|---|---|
| **K4 and its readings; K4b** | his groups enter her body step through v6's m at `k4_write` per group (0.4, 0.2, 0.4 shares drawn as the harness draws them); the word clause at factor 1; (iii)'s two forms inherited from v6's context; his seat's ζ¹ conditions only; θ_b never trained by his pass (`body_grad = self`) | **no reading chosen.** The flip check covers EL4's Rule A arms like any other |
| **`own.time`** | **`body_gap ∈ {rest, held}`, a labelled sub-row of `own.time`'s second ground** (whether what she holds moves during an absence), like `leak_only`. It is drawn ½ / ½ per life in training and settable live, **with no default.** `rest`: ζ relaxes toward the rest balance at the rest rates over the clocked Δt. `held`: ζ is unchanged across an absence. `absence_clock = stopped` coincides with `held`. Stance column: EL4 can do both | neutral: both trained, neither chosen; this is not a new question |
| **`mourn.drains`, `partner_drain`, `partner_maps`** | ζ⁰ is her body and is never drained. ζ¹ is a reading of whoever sits in his seat. **No state resets at a new partner** (v6's rule), so ζ¹ carries over from one partner to the next until his frames move it (labelled, a placement fact) | no place; nothing decided |
| **The singular evening** (`innovation_bound`, `keep_singular`) | the body writes no innovation and keeps nothing. The rate cap r_b bounds how fast ζ can move at **every** level, "off" included: a timescale bound, not a surprise bound. Its bite is logged | labelled; no place |
| **Permanence floor; prior pull; the joint row** | ζ is not held content. Its relaxation toward ζ* is the body's own law, not the prior pull on means; the floor and pull-off bits do not reach it (labelled). In J-b2 they act on the chain as in v6 | labelled; nothing decided |
| **Erasing or overlaying; `cause_birth`; `write_depth`** | not representable (ζ holds no content) | labelled |
| **`omission.stings`** | when his inputs stop, his features no longer feed intake, and ζ moves toward the balance its present inputs set. **The body holds no expectation of arrival, and no row separates non-arrival** | no place ("not separable"), as v6's placement sentence |
| **ϑ_N** | no effect (no generator of her acts). Placement fact: δ⁰ is the natural argument of a need-driven act once EL3's generator exists; whether such acts are remembered as hers is ϑ_N's question, untouched | no effect |
| **`attn.feeds`, `bond.any`** | no variable is the bond, so neither has a place. Placement fact: his head channels enter MLP_b like every other channel, and no input group is singled out. If a probe ever identified a social-need-like ζ_k, an input mask on his head group into that variable's intake would be where `attn.feeds` acts. **Not wired; no row added** | no place |
| **`ache.ages`** | δ reads the present ζ and its forecast, never the history of the deficit | no place |

### 9.2 Switches with no place in EL4 (kept)

These have no config entry, slot, flag or code path:
- `hostile.binds`, `bond.any`, `detach`, `letgo.operator` (and `letgo.floor`), L25, L27, `protest.valued`, `ache.ages`;
- `omission.stings`, `attn.feeds`, `disclose.valued`, K4b beyond conditioning, K9/Q36, `send_snippets`;
- the habit exponents, guests' templates, `cause_birth`, `partner_maps` (beyond the placement fact above), any permanence floor on ζ;
- the harness's further no-place rows.

`rows.no_place` checks that none has a path in EL4's modules. **No default is labelled as chosen anywhere in this file.**

### 9.3 `seek.forecast`: every route to the forecast handle, guarded

The deficit forecast δ(τ) is the most forecast-handle-like quantity in the line: a value of future body states. So every route is private to the module and carries one label: **"encodes no act path; broader than off; not the record's direct-effect form."**

| Route | What it would be | Guard |
|---|---|---|
| **B1** | δ or ζ at counterfactual inputs of hers (what she would lack if she did otherwise) | `guard.body_no_counterfactual`: (1·b) and (2·b) have no public caller; inputs only from the iterator |
| **B2** | ∂δ / ∂f⁰ used anywhere but the training loss (an intake gradient as a policy signal) | `guard.body_grad_consumers` |
| **B3** | his ζ¹ or δ¹ at counterfactual frames of hers (what would fill him) | `guard.body_no_counterfactual` (seat 1 included) |
| **B4** | δ as a score of candidate frames from any generator (EL3) or planner | `guard.body_no_scorer`: no function takes candidate frames and returns δ |
| **B5** | the ring read at a counterfactual query (what she would look at if she lacked more) | the query only from the realised δ⁰ (`guard.body_query_realised`) |
| **B6** | (1·b) over a counterfactual Δt (how she would feel after a longer absence) | Δt only from the schedule; under `blind`, Δt_blind has no public caller (as R-χ5) |
| **B7** | J-b2's read key with W_Q δ⁰ at a counterfactual δ | as B5 |

No route computes the record's direct-effect form; that needs her acts (EL3).

---

## 10. Ablation predictions (stated before any run; not evidence)

1. **Satiated frames carry no body effect.** On held-out frames where δ⁰ = 0 for every variable and horizon, EL4's read equals its own need-free read exactly (`body.satiation_exact`). So any loss gain over the no-body reader must concentrate on frames with δ⁰ > 0. If the gain is spread evenly over satiated and unsatiated frames, it comes from the extra width, not the body.
2. **W_Q = 0 (precision only).** If the query matters, the loss difference concentrates at 2–30 s horizons on frames with high ring-attention entropy reduction, and the ring attention's entropy is lower on unsatiated frames than on satiated ones.
3. **W_π = 0 (query only).** If the gate matters, mean z² per channel group is further from 1 on unsatiated frames without the gate; calibration, not mean error, carries the difference.
4. **`body_form = free`.**
   - If the free latent beats the satiable form by more than seed noise, its advantage sits where its state shifts the decoder's mean, which the satiable form forbids (D6). That is the price of Principle 6's form, reported.
   - If they tie, the form is free.
5. **`gap_carry = blind`.** If the clocked form beats the blind cell only in the first seconds after a gap and the difference does not grow with drawn gap length, the report says "carry learned, Δt-shape by construction".
6. **`body_gap` rest against held.** The difference sits in the first windows after a gap. Its sign is not a reading of `own.time`, only a fact beside it.
7. **n = 4 against 16.** If the body is used as a generic latent, loss improves steadily with n and the satiated share falls. If it is used as a few regulated balances, loss saturates by n ≈ 4–8 and the satiated share stays above 0.

---

## 11. Ingredients, and what was left out

**Used** (cited to the X-files, and through them to their reports):
- **X1 K1** (needs act only through a memoryless overlay; stored state sees a need-free copy). Here, the deficit acts only in the read, and every write and the context are need-blind.
- **X2 I23** (the deficit acts only at read time; the carried state never reads it): the core wiring rule. ζ's own step reads the inputs, never δ.
- **X2 I25** (bounded, satiable deficit with smooth ramps), **taken with its law learned**: I25's clipped linear update with hand-set rates becomes (1·b) with learned rates, and its ramp gates become (2·b)'s ramp.
- **X3 D6** (need may scale precision or key a read, never shift a mean; W_d ≥ 0; zero at d = 0): (3·b)'s gate and query.
- **X3 C4** (affect as reads of the operation, not state): the probes of §8.
- **X3 D1** (multi-horizon likelihood of both people): the objective.
- **A7** (records re-encoded at use): the ring.
- **B7** (a gap is one step; exact closed forms): (1·b) over any Δt.
- v6's read, context, decoder, `inputs.clean`, m, `comp_add`, the gap-blind cell, the K4 machinery and the route guards (EK1).
- EI5's, EJ4's and EK4's R, only under `body_input = reading`.

**Field sources:** §0.

**Left out, deliberately:**
- **I25's hand-set law, and X1 K1's caveat that "the need dynamics stay innate".** Here they are learned by prediction. The price is that the data alone decide what each variable comes to mean, and Seamless cannot say it is physiological (§4).
- **I24, the efference copy of her need-free act.** EL4 has no acts. It returns with EL3.
- **I26, the stake** (the difference in her predicted body between two answers to her act). It is a counterfactual evaluation of δ, a route to the forecast handle (B1, B4), and it needs acts.
- **Drive-reduction reward** (Keramati and Gutkin's r = D(H_t) − D(H_t + K_t)). It would be a loss term rewarding satisfiers, which is forbidden; with no act it has nothing to train.
- **A learned set point per variable with symmetric deviation.** The balance point ζ* and a one-sided satiation level ξ replace it. Overshoot costs nothing here, since nothing is optimised.
- **Physiological targets, self-report targets** (1P-IS) **and relationship labels** (§4).
- **A body-state term in the carried context, or in any write** (I23).
- **The free form** as anything but a control (§8).
- **The chain with momentum, and S or C at the strict count** (four lines each).

---

## 12. What could reach Claude

Nothing from this file. No fixed text for Claude is proposed. No ζ, δ, rate, satiation share, probe value or label is written into a prompt. The forecast handle has no public door (§9.3). How the body's state might change how Claude processes, without numbers or words (Principle 4), is not opened here. `send_snippets`, K9 and Q36 stay undecided.

---

## 13. Objection table (the strongest found, each with a repair)

| # | Objection | Answer and repair |
|---|---|---|
| **O1** | **"This is just another latent forecaster."** ζ is trained only by forecast loss, so it is a recurrent latent like any SSM state; calling it a body is a name. | **Partly true, and stated.** What separates it is form, not training: bounded, two positive rates, a balance point, a ramp that is exactly zero above ξ, and a reach confined to query and precision (no mean shift, no write, no context). That form makes it a regulated, satiable quantity whatever it learns. A free latent has none of these properties. **Repair:** the free-latent control at equal n and parameters (§7.2), with the satiable form kept by principle and its price reported (§8), never by loss; prediction 4 and the n sweep (prediction 7) show whether the body is used as a few balances or as a generic latent. If the free form wins and the n sweep shows a generic latent, the report says "Principle 6's form costs this much on Seamless", and the operator sees it. |
| **O2** | **No physiology, so "body variables" is a misnomer** and Principle 2 is not met. | **Labelled (§4):** these are exteroceptive inferences of a slow budget, and her body is this law. Principle 2 asks that body variables be innate and regulated, with emotion emerging from a learned latent. EL4 meets the innate count and form, and learns the rest. **Repair:** no variable is named. Probe claims (for example "ζ_k tracks vocal effort") need held-out evidence, and any physiological claim waits for data with physiology (not booked). |
| **O3** | **Satiation is hand-coded** (a ramp at ξ, a (1 − ζ) gain), so behaviour is derived. | They are parametrisations, like a sigmoid gate's bounds. No behaviour (when to seek, what satisfies, when to stop) is written; every rate and level is learned. Principle 6 requires satiability, so it must live in the form or in a loss, and a loss would reward satisfaction, which is forbidden. **Repair:** none needed beyond the label. CCEL3 may rule. |
| **O4** | **The model will avoid satiation** to keep the query alive (more capacity whenever δ > 0), so Principle 6 holds in name only. | A real risk. ξ_max < 1 keeps satiation reachable at finite rates, but the data decide how often it happens. **Repair:** log the satiated share per variable. A variable never satiated on held-out data is labelled **"satiable in form, unsatiated in data"** in the report. The leaky ramp is annealed to exact zero by 15 %. Prediction 7 detects use as a generic latent. A stricter labelled arm, ξ_max = 0.5, can be run at gate scale if the share is near zero. |
| **O5** | **Dead-ramp gradients:** above ξ the ramp passes no gradient, so ξ and the rates stall. | The curriculum's leaky ramp; rates initialised slow so ζ starts below ξ; ξ still gets gradient from unsatiated frames. **Alive check at the gate:** for each variable, the satiated share lies in [1 %, 99 %] on held-out data. Otherwise the variable is reported dead, and n is re-chosen by Rule A. |
| **O6** | **Need keying the read shifts the forecast mean** (wishful perception), against D6. | D6 allows need to key a read. The content read is always her lived frames, never a function of δ. At δ = 0 the read is need-free exactly. **Repair:** the `need_reach = precision` arm (stricter than D6) is reported beside it, and Rule A chooses. |
| **O7** | **His expressions become rewarded through intake.** If his features raise her intake, training "values" his smiles. | Nothing is optimised. The loss is the symmetric NLL of both people's futures. Intake is a learned rate, no loss term mentions it, and there is no act that could raise it. Intake saturates (the (1 − ζ) gain), so even a future act-valuing route would see a bounded, satiating return. **Repair:** guards B1–B7 and `guard.body_no_scorer`, and no objective term on ζ, δ, ι or ℓ (§3). |
| **O8** | **K4:** his face writes her state through intake, and his frames train her body law. | His groups enter at `k4_write` per group through v6's m; his seat's pass never trains θ_b (`body_grad = self`); the word clause is at 1; no reading is chosen (§9.1). **Repair, if CCEL3 finds a reading uncovered:** a covered copy of MLP_b's input, as v6's `build_xw`, at +35 k multiply-adds. |
| **O9** | **Principle 3:** his raw frames enter her law directly (weak form). | `body_input = reading` routes them through the one frozen R, chosen by the fidelity rule, not loss; `raw` is reported with its price (§5). |
| **O10** | **"Slow" cannot be trained on 60-s chunks with synthetic gaps.** | True, and labelled "innate form, data-silent" beyond a minute (§3, §4). **Repair:** rates are initialised slow; learned time constants are reported; the gap-blind cell; `body_gap` drawn. No claim about hours or days is made from training. |
| **O11** | **It is not allostasis: nothing is regulated, because there is no action.** | Regulation here is perceptual (precision and sampling: Barrett and Simmons's third way). The anticipatory forecast (2·b) is the allostatic part. Acting on the body needs EL3's generator, and the site where δ would drive acts is ϑ_N's and `seek.forecast`'s, left open (§9). **Repair:** none in this file; that join is next round's. |
| **O12** | **Anticipation does not distinguish allostasis from homeostasis** (Ramsay and Woods 2014). | Agreed. EL4 claims no such distinction; it takes their balance point instead of a set point. |
| **O13** | **`own.time` decided by code:** relaxing over an absence makes her state move while he is away. | `body_gap ∈ {rest, held}` is a labelled sub-row, drawn ½ / ½, settable live, with no default (§9.1). |
| **O14** | **The singular evening:** r_b bounds one moment's effect at every level. | It bounds a rate, not a surprise; the body writes no innovation. **Repair:** label it, and log the bite (share of frames at r_b). If the bite exceeds 1 %, raise r_b (engineering) and re-gate. |
| **O15** | **Input validity:** NaN pitch or an absent face read as a zero value would fake intake. | `inputs.clean` first; m is an input, so "unseen" differs from 0; gap steps use the rest rates; `body.nan_free`. |
| **O16** | **ζ¹ carries one partner's body into the next.** | A placement fact beside `partner_maps`, labelled. No reset is written, because a reset at a new partner would decide `partner_maps` and `mourn.drains` by code (CCEI3's finding against EI3). |
| **O17** | **J-b2 is +83 % against the chain primary.** | It is still three lines. It is shorter than v6's `key = inverse` (500), and the growth is the body step (104) plus the deficit inline (54) and two read terms. **Repair:** if length binds, J-b1 (286) tests the same form standalone at about a quarter of J-b2's per-run cost. |
| **O18** | **Numerics:** e^{−Δt k} at a day with slow rates loses ζ's change in fp32. | Increment form with expm1 and `comp_add` (§1.2); `body.semigroup` at 1 day. |
| **O19** | **The precision gate could inflate confidence everywhere** (W_π ≥ 0 only sharpens). | The NLL penalises over-confidence, so W_π is pushed to 0 where sharpening hurts. **Repair:** per-group calibration (mean z²) is reported on satiated against unsatiated frames, as v6's calibration rule; the gate is never adopted by loss alone where calibration fails. |

---

## 14. Joins and open items

- **Joins written here (each three lines):** J-b1 (standalone); J-b2, inside v6's chain. **Conditional:** J-b3 inside S or C, three lines only if CCEL1 rules (1·b) a primitive.
- **Proposed for later, not written:**
  - EL3 + EL4: her generated frames as her body's own-seat input, with δ⁰ at ϑ_N's site, wired to nothing and guarded;
  - EL2 + EL4: `body_input = reading` with one frozen R (no line change).
- **Open, decided by measurement, not by loss:** the per-epoch time (κ̂); r_b's and ξ_max's bites; the satiated share per variable; the alive check.
- **Open for the critics:**
  - whether (1·b) is a primitive (CCEL1);
  - whether `body_gap` is faithfully a sub-row of `own.time` (CCEL3);
  - whether the attention scores over W = 600 need chunking on the home card (CCEL2).

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
