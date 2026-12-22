# ER1: a satiable body whose satisfiers are learned, read as drive reduction (new field: allostasis and homeostatic reinforcement learning)

Designer ER1, round ER, 2026-12-22, under the operator decision of 2026-12-21. Slot: row ER1 of op-round-ER/00-brief.md. **Nothing was trained, simulated or opened; no data was read.**

## Count and length, first

- **Count: three display lines, three assignments**: (1·h) the body, (2·s) the incentive of each lived record, with the record's write, and (3·r) the read. Every setting this file offers uses these three lines. The acts path is v10.2's, outside the family; with it the lines do not change, only the value of one symbol (â − â^tw, zero without acts).
- **Counting convention:** CCEB1's, as kept through CCEN1's R-N1 and CCEO1's R-O rulings. A function of the input or the state is displayed in the line that uses it. A function of parameters only (softplus, a bounded sigmoid) is a parametrisation and goes in the where-list. A schedule fact (Δt^b, the ring's stride, a birth mask) goes in the where-list. A ring buffer, a stated MLP, softmax, LN, max and [·]₊ are primitives. **R is printed both as a symbol and written out (+79 tokens, the R block EN4's (1·b) writes).** Tokens come from CCEH1's len.py, copied unchanged from /tmp/claude-0/EN4/len.py. Run over EN4's file it reproduces CCEN1's counts exactly (237, 54, 146, J-b1 strong 437). It is a private count, not evidence.
- **Nearest earlier line: EN4's J-b1 (stand-alone body, strong row; EL4 → EM4 → EN4).** No body or need design is in rounds EO–EQ. J-b1 is the only earlier stand-alone short operation with satiable body variables, so it is the right comparison.

  | Line set | EN4 J-b1 strong | **ER1** | Change |
  |---|---|---|---|
  | (1) body | 237 (R written) / 158 (R as symbol) | **199 / 278** (R sym. / R wr.) | +41 on R wr.: two rate heads (the intake head is reused in (2·s)) |
  | (2) deficit → **incentive and record** | 54 | **128** | +74: drive reduction per record in place of a ramp deficit, plus ϑ_N's site |
  | (3) read | 146 | **120** | −26: no precision gate; content query plus need bias |
  | **Total** | **437** (R wr.) / **358** (R sym.) | **526** (R wr.) / **447** (R sym.) | **longer: +89 tokens, +20.4 % (R wr.) / +24.9 % (R sym.)** |

- **In short: three equations, longer than the nearest earlier line (EN4's J-b1) by about a fifth.** The growth buys three things EN4 does not have: an incentive per remembered moment that is provably bounded by the present need and saturates in the satisfier's size; one intake map used both to fill the body and to price a memory; and ϑ_N's site inside the family's own state.
- **Kept out of the display, each with its inline price:** the body's step time Δt^b (EN4's where-list item, +27 to +33); the birth reset (+24 to +31); the ring's stride and eviction (a primitive); the gradient leak on [·]₊ (a training device that changes no value, CCEM1 R6, not counted).

---

## The three equations

$$
\textbf{(1·h) body}\qquad h^p_t=h^{*p}_t+\big(h^p_{t-1}-h^{*p}_t\big)\odot e^{-\Delta t^b_t\,(k(x^p_t)+\ell^p_t)},\quad h^{*p}_t=k(x^p_t)\oslash\big(k(x^p_t)+\ell^p_t\big),\quad \big(k(x),\ \ell^p_t\big)=\big(\rho(\mathrm{MLP}_k\,x),\ \rho(\mathrm{MLP}_\ell[x^p_t;\mathbb 1^{\rm gap}_t])\big),\quad \rho(u)=r_{\rm lo}\big(r_b/r_{\rm lo}\big)^{\sigma(u)},\quad x^p_t=\big[\hat g^p_t;\ \hat g^{\bar p}_t\big],\quad \hat g^p_t=\Big(m^p_t\odot\textstyle\sum_k\tilde q^p_kG_k(\hat z^p),\ m^p_t\Big),\ (\tilde q^p,\hat z^p)=R(f^p_t,m^p_t)
$$

$$
\textbf{(2·s) incentive}\qquad s^p_{i,t}=\Psi\big(\hat h^p_t\big)-\Psi\Big(\max\!\big(\hat h^p_t,\ \mathbf 1-(\mathbf 1-\hat h^p_t)\odot e^{-\tau_c\odot k(P^pg_i)}\big)\Big),\quad \Psi(h)=\big\|\omega\odot[\theta-h]_+\big\|_4^2,\quad \hat h^p_t=h^p_t\odot e^{-\tau_a\odot\ell^p_t},\quad g_t=\Big[\hat g^{\circ}_t-(1-\vartheta)\odot\mathrm{sg}\big(\hat a_t-\hat a^{\rm tw}_t\big);\ \hat g^{\bullet}_t\Big]
$$

$$
\textbf{(3·r) read}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=D_\theta\Big(\mathrm{VIB}\big(\Pi[\,x^{\circ}_t;\ o^r_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big),\quad o^r_t=\Big[\textstyle\sum_{i\in\{t\}\cup\mathcal W_t}\operatorname{softmax}_i\big(x^{\circ\top}_tW_{Q,j}^{\top}W_{K,j}\,g_i/\sqrt{d_k}+\beta_j\,s^{p(r)}_{i,t}\big)\,W_{V,j}\,g_i\Big]_{j=1}^{H}
$$

R written out (the R-wr. footing; EN4's block, unchanged): R(y,v) = (q̃, z₀ + Σ_k q̃_k κ₀ ⊙ Ẽ_k((ϖ/⟨ϖ⟩_v) ⊙ v ⊙ (y − g_k))), q̃ = softmax_k(log π_k − (ψ/2F̄_v) 1ᵀ(ϖ ⊙ v ⊙ (y − g_k)^{⊙2})).

### Where-list (symbols, shapes, constraints)

- **Seats.** p ∈ {∘ her, • him}; p̄ is the other seat. **One law for both seats**, with her parameters. His seat's pass uses detached copies of MLP_k, MLP_ℓ, ω, θ, τ_a and τ_c (`body_grad = self`, EN4's rule), so her body law is never fitted to forecasting him.
- **Inputs per 100-ms frame** (v10's `inputs.clean`, after the offline debleed that v10.3 materialises; read for shapes only): f^p_t ∈ ℝ⁶⁵ (face blendshapes 52, head angles 3, voice 9, log(1 + word emits)). m^p_t ∈ [0, 1]⁶⁵ is presence × validity × K4 at `k4_write` per group × `self_write`. 𝟙^gap_t ∈ {0, 1} is v10's gap flag.
- **ĝ^p_t ∈ ℝ¹³⁰** (strong and complete rows): each person's frame replaced by the frame her own body would show for her reading of it (R†∘R, mean part at one frame; EN4's seat-symmetric form), with its mask. **Weak row** (booked beside strong under the fidelity rule): ĝ^p_t = (m^p ⊙ f^p, m^p). Same width in both rows, so strong and weak run at equal parameters. R is v10's one frozen body map (d = 32, K_R = 16, hash-checked), called detached on v·k4mask, read from the readings cache.
- **x^p_t = [ĝ^p_t; ĝ^p̄_t] ∈ ℝ²⁶⁰**: the joint moment seen from seat p (own frame first).
- **State.** h^p_t ∈ (0, 1)⁸, n = 8 per seat, fp32, with v10's compensated add (TwoSum, EN4's `comp_add`). The ring 𝒲_t holds the last W = 600 records g_i ∈ ℝ²⁶⁰ (60 s at stride 1, fp16 values, fp32 cached k°_i = k(g_i) and k•_i = k(P•g_i)), with an alive bit per record. Training only: EN4's window buffer of the last L_b = 3,000 inputs x (fp16) with gap and birth bits, so credit reaches 5 minutes back through the body.
- **(1·h), the body.** Rates live in log space between r_lo and r_b. ρ(u) = r_lo (r_b/r_lo)^{σ(u)}, with r_b = 1 s⁻¹ and r_lo = 1/172,800 s⁻¹ (EN4's engineering constants, labelled; bites logged; r_lo is a speed bound of the body law, **not** a permanence-floor level).
  - **MLP_k: 260 → 128 GELU → 8**, the **intake (satisfier) head**. It is a function of a joint moment only, so it can be evaluated on any stored record.
  - **MLP_ℓ: 261 → 128 GELU → 8**, the load head. It also reads the gap flag.
  - h* = k ⊘ (k + ℓ) is the balance point the present moment sets.
  - The body's rates read x and the gap flag only, **never h, Ψ, s or any read** (X2 I23: the carried state never reads the deficit).
  - Initialisation: time constants 1/(k + ℓ) log-uniform on 30 s – 1 h; h* = ½.
- **Δt^b_t** = Δt_t · (1 − 𝟙^gap_t 𝟙^held_u). This is EN4's form and a schedule fact. Δt_t is v10's step time: 0.1 s on a frame, `own.time`'s `absence_clock` κ_u(Δ) on a gap step, and Δt_blind in the gap-blind cell. 𝟙^held_u is the life's absence-flow bit ("moves" ↦ 0; "only fades" ↦ 1), one draw per life (`absflow.one_draw`). Gap steps fold into the next frame's coefficients (CCEQ2 O-3): the step is affine in h, so two steps compose into one.
- **Birth.** At a life's first step (b_t = 1): h^p ← h*_∅ (the rest balance, (1·h)'s h* at x = 0 and 𝟙^gap = 1), and every ring record is marked dead. This is an affine mask in the scan (A_t = (1 − b_t) a_t), so no gradient crosses a birth (EN4's form, re-derived by CCEN1). There is no reset at a new partner (`partner_maps` is not decided).
- **(2·s), the incentive.**
  - θ ∈ (0, ξ_max)⁸ with θ = ξ_max σ(θ̃) and ξ_max = 0.9 (engineering, labelled) is the satiation level.
  - ω = softplus(ω̃) ∈ (0, ∞)⁸ are the drive weights.
  - τ_a = 60 s · σ(τ̃_a) ∈ (0, 60 s)⁸ is the **allostatic horizon**: the drive is evaluated on ĥ, the state expected after τ_a of load with nothing taken in.
  - τ_c = softplus(τ̃_c) ∈ (0, ∞)⁸ is the dwell over which a record's outcome is taken.
  - Ψ(h) = ‖ω ⊙ [θ − h]₊‖₄² = (Σ_v (ω_v [θ_v − h_v]₊)⁴)^{1/2}. This is Keramati and Gutkin's drive with n = 4, m = 2 (n > m > 1, their condition for deprivation to potentiate and an unrelated deficit to inhibit). The exponents are innate form and fixed. They are not an operator row and are unrelated to the habit-exponent switch.
  - **P^∘ = I; P^• swaps the two halves of a record**, so his seat prices a joint moment from his side.
  - **The record g_t** is the moment written to the ring. Her half is her sensed frame's reading minus (1 − ϑ) times the need share of the act that produced it. â_t = (m°_t ⊙ a_{t−1}, 0) is her act drawn at step t − 1 (the draw that produced frame t; EN3's rule), projected into ĝ's coordinates. â^tw_t is the same act head at the **same draw** on her code computed with every s ≡ 0 (the twin). Without an act head, â ≡ â^tw ≡ 0. **ϑ is ϑ_N's level, read from the operator row u**; the harness draws it as v16's ϑ_N row draws it (§5). No level is chosen here.
  - [·]₊ is the exact ramp in value. Its backward pass leaks ε_g = 0.01 on the negative side for the whole run (CCEL1 m1's form, not counted). max(ĥ, ·) guards against rounding only: in exact arithmetic the second argument is never below ĥ.
- **(3·r), the read.** H = 4 heads, d_k = 32. W_{Q,j}, W_{K,j}, W_{V,j}: 260 → 32 each. β_j = softplus(β̃_j) ≥ 0. r ∈ {her, him} is the target person and p(r) the seat whose body biases the read. Entry {t} is the present frame's record, so the read is never empty. Records' K and V are computed once at the write. Π: [x°_t; o^r_t] ∈ ℝ³⁸⁸ → 256 per target. VIB and D_θ are v10's (κ_t is v10's context and φ(τ) the window embedding over v10's seven windows, 2–30 s targets). **Her code** cd_her = Π[x°_t; o^her_t] (pre-VIB) is exported for an act head.
- **Exact facts by construction**, each pinned by a test (§9):
  - h ∈ (0, 1) for any Δt and any rates;
  - one step of Δt equals two of Δt/2 at constant rates;
  - s ∈ [0, Ψ(ĥ)];
  - at Ψ(ĥ^p) = 0, every s^p ≡ 0 and the read for seat p equals the need-free read bit for bit;
  - at ϑ = 1, or without acts, g_t is the sensed record;
  - with β = 0 the family is the need-free twin.

---

## In words

- She carries eight unnamed slow numbers per seat, each held between empty and full. What fills a number (its intake) and what drains it (its load) are learned from what both people's faces and voices are doing now, read through her own body. Each number has a learned level above which it is "enough".
- Every lived moment is kept for a minute as a record. When she recalls a record, it is worth **exactly the drop in her need that its moment would bring if lived again**: computed by the same intake that filled her when it was lived, against what she will lack shortly if nothing comes.
- So:
  - a record can never be worth more than what she lacks;
  - a stronger satisfier is worth more, but with diminishing returns, and never more than the need;
  - when nothing lacks, every record is worth zero, and her read is exactly the one she would make with no body at all.
- Need changes only **which lived moments she recalls**. It writes nothing, shifts no carried state and enters no loss.
- What she remembers of her own acts subtracts, at the operator's level ϑ_N, the part her present need put into them.
- What fills each number, when, how fast and how much counts as enough are learned **only by forecasting both people's next half minute**. No reward exists, nothing is maximised, and no term scores his expressions.

---

**Read:** op-round-ER/00-brief.md (Rules followed as written); problem-core-operation.md (the decision of 2026-12-21, last section); brief.md at the repository root (there is no research/mechanism/brief.md), Principles 2, 3, 6 and 10 especially; report.md's summary, its open list with the context notes through round EQ, and Report 142; critic-CCEQ2 (§0–§3, §9–§11) and CCEQ3 (its tables, slot notes and checklist), and CCEQ1 for its v10.2 seams and guard wording; EQ1 (code base v10.2 + harness v16: lines, v10.2-1 to v10.2-10, §3–§8, A.9, B.2, B.10). For the earlier body and need line: EN4 (count, lines, where-list, in words, §7); EN3's lines and its ϑ_N site; the EL4–EN4 parts of CCEL1–3, CCEM1–3 and CCEN1–3; the X-files X1–X3 (K1, I23–I25, D6); Report 22 (A8, P2, P3) and Report 39 (CQ2's tie). Primary-source notes in research/: keramati-gutkin-2014-homeostatic-rl.md, yoshida-sprekeler-gutkin-2025-hrrl.md, sterling-2012-allostasis.md, zhang-berridge-2009-incentive-salience-model.md, dulberg-2023-multiple-selves-modular-homeostasis.md, march-gluth-2025-hunger-attention.md.

**Not opened:** any data. training/data/README.md and loader.py were looked at for headings and function names only.

**Private files** in /tmp/claude-0/ER1/ (none of this is evidence): len.py (CCEH1's script) and eq3.md (the three displays); chk.py (a numpy check of P1–P4 on 20,000 random parameter draws, n = 8, ω up to e⁹: s never below 0, never above Ψ(ĥ), exactly 0 at satiation, monotone, concave to 6·10⁻¹¹ absolute rounding; the body's half-step identity to 1.1·10⁻¹⁶); price.py (κ and set arithmetic).

---

## 1. What this operation is, and how it differs from every earlier body or need line

### 1.1 The field, and what is taken from it

- **Homeostatic reinforcement learning** (Keramati and Gutkin 2014, eLife; research/keramati-gutkin-2014-homeostatic-rl.md):
  - a drive D(H) is the distance of the internal state from a setpoint;
  - the primary value of an outcome K is the drive reduction D(H) − D(H + K) (their Eq. 2);
  - in practice that value is computed from a sensed estimate of the outcome, "as soon as they are sensed" (their Eq. 10);
  - n > m > 1 gives potentiation by deprivation, inhibition by an unrelated deficit, and concavity.

  **Taken:** the drive and drive reduction as the **value of a recalled moment**, with the outcome estimated from the moment's own features by a learned map. **Not taken:** the RL objective, discounting and any policy (§1.3).
- **Allostasis** (Sterling 2012; research/sterling-2012-allostasis.md, abstract and the 2018 eLife piece, full text not accessible): "efficient regulation requires anticipating needs and preparing to satisfy them before they arise". **Taken:**
  - the drive is evaluated on the state anticipated τ_a ahead under load alone, with τ_a learned per variable, so recall turns toward a variable's satisfiers before that variable runs short;
  - the regulated level is not a fixed setpoint: the balance h* = k/(k + ℓ) moves with every moment.
- **Incentive salience computed fresh** (Zhang, Berridge et al. 2009; research/zhang-berridge-2009-incentive-salience-model.md): a cue's "wanting" is computed each time from a cached learned value and the present state, with "a firewall between motivation and learning that protects the integrity of learned values". **Taken:**
  - a record is written once and never rewritten by need;
  - its worth is recomputed at every read from the present body.
- **Need-conditioned attention** (brief.md's S0 rules; March and Gluth 2025, research/march-gluth-2025-hunger-attention.md: hunger moves attention toward the attributes that serve it): need forms a bias over what is recalled.

### 1.2 Against each earlier line it resembles

| Earlier line (where) | What it did | What ER1 does differently |
|---|---|---|
| **EN4 J-b1** (op-round-EN; EL4 → EM4 → EN4) | the same bounded two-rate body; a deficit δ(τ) = [ξ − anticipated ζ]₊ at seven windows; read = softmax over 60 s of records with query δᵀW_QᵀW_K ĝ_i, plus a precision gate ≤ 16 | (i) **A record's need bias is the drive reduction its own learned outcome would bring.** It is bounded by the present drive, monotone and concave in the outcome, and zero at satiation. EN4's bilinear key is linear and unbounded in ĝ_i, takes either sign and has no saturation. (ii) **Tie:** the intake head that fills the body when a moment is lived also prices that moment when it is recalled. EN4's MLP_b is never evaluated on records. (iii) Content query plus need bias: at satiation ER1 reads by content, while EN4 reads the uniform mean. (iv) ϑ_N's site is in the family's own ring; EN4 has none. (v) No precision gate. (vi) The allostatic horizon τ_a is learned per variable under load alone; EN4 anticipates under current rates at fixed windows |
| **EN4 as a corner of ER1 (an identity, first order)** | — | For small outcomes, s_i ≈ −∇Ψ(ĥ)ᵀ(τ_c ⊙ (1 − ĥ) ⊙ k(Pg_i)), Keramati and Gutkin's Eq. 13. That is a bilinear form in the deficit direction and the record's outcome, which is EN4's kind of key with a nonlinear outcome map. **ER1 departs from EN4 exactly where satiation matters:** at large outcomes the incentive saturates at Ψ(ĥ), and past θ it is zero. The arm `incentive = linear` (§8) is this first-order form, tied, so the departure is priced |
| **EN3 J-ae′** (op-round-EN) | ϑ_N's site: what the chain writes of her act, minus (1 − ϑ) times act minus twin at δ⁰ → 0, shared draw | Same argument and the same comonotone label, at a new place: **the ring record of the moment her act produced**, inside a stand-alone family with no chain. Her act's twin is the act head on her code with every s ≡ 0. By P1 it equals the act whenever she is satiated, so the site's argument is exactly zero there |
| **X1 K1, X2 I23–I25, X3 D6** (op-round-EA) | needs act through a memoryless overlay; the deficit only at read time; a bounded satiable deficit with ramps; need may key a read or scale precision, never shift a mean | All kept: s enters only as an additive, non-negative bias on a read's logits (D6's "query term"); h's rates never read Ψ or s (I23); the bounded ramp is innate form (I25). **New:** the bias is drive reduction of a **learned outcome**, not a learned linear key on the deficit |
| **Report 22, A8 "Recollective State"** | recall of lived episodes tilted by needs, with a second memory of recent satisfiers to cancel the tilt ("satiable retrieval"); ~110 M parameters, derived | ER1 gets satiable retrieval **without a second memory**: a recalled moment's worth is capped by the present drive and vanishes at satiation, because it is computed from the body each time. Three lines, about 0.37 M new parameters, learned |
| **Report 22, P2 "Ledgered Transport"** | each demand takes at most what it lacks; budgets carried; zero demand gives zero | The same bound (s ≤ Ψ) as a property of one read line, not a transport solve. No supply ledger: a memory is not consumed by being recalled |
| **Report 22, P3 "Rx"** | needs as pools refilled by reactions; his warmth speeds refill but cannot move the ceiling | In ER1 the present moment sets the balance h*, so a partner's signals may move where a variable rests, by learning. Satiation is guaranteed in the read, not by a fixed ceiling |
| **Report 39, CQ2's finding** | a need whose forecast counted his answers at full weight while intake counted them partly never satiated ("a maximised reward in all but name"); repair: the forecast predicts exactly the counted intake | **ER1 has this tie by construction**: the value of a recalled moment is computed with the very intake map that fills the body, so nothing can be valued that does not also fill |
| **Rounds CA–DW body or need designs** (e.g. CK4's satiable information load, DG1, DF2's cells; report.md) | hand-derived need laws inside a general core | nothing derived: every rate, satisfier, level, horizon and weight is learned by forecasting. The innate part is form only (Principle 2) |

### 1.3 What is deliberately not taken from homeostatic RL, and why

- **No reward, no return, no policy, no discounting.** Principle 6 reads "homeostasis, not reward maximization". Beyond that:
  - an objective of drive reduction would be an objective term on whatever comes to fill a variable, which can include his features;
  - an act chosen by its forecast drive reduction through his response is the "on" form of `seek.forecast`, which is the operator's and undecided.

  So drive reduction is used only as the **value of recalled moments inside one read**. It is never optimised, never a loss term, and never scores an act.
- **No two-sided drive.** Keramati and Gutkin's |h* − h| makes overshoot aversive and satiation a single point. The one-sided ramp makes satiation a region the data can visit, which is what lets the operation be exactly need-free there (P1).
- **No modular per-need value heads** (Dulberg et al. 2023). There are no actions to value.

---

## 2. The satiation property, stated for the operation and shown for every parameter value

Fix **any** parameter values: MLP_k, MLP_ℓ, θ ∈ (0, ξ_max)⁸, ω ∈ (0, ∞)⁸, τ_a ∈ (0, 60 s)⁸, τ_c ∈ (0, ∞)⁸, β ∈ [0, ∞)ᴴ, and any W's, Π, VIB, D_θ, any ϑ ∈ [0, 1] and any input stream. Write F(ĥ, κ) = max(ĥ, 1 − (1 − ĥ) ⊙ e^{−τ_c ⊙ κ}) for κ = k(Pg_i) ∈ (0, r_b]⁸, and call seat p **satiated at t** when Ψ(ĥ^p_t) = 0, i.e. ĥ^p_t ≥ θ coordinatewise.

**P0 (bounded body).** h^p_t ∈ (0, 1)⁸ for every t, every Δt^b ≥ 0 and every input.
*Proof.* h* = k/(k + ℓ) ∈ (0, 1) because k, ℓ ∈ [r_lo, r_b] are positive. h_t is a convex combination of h_{t−1} and h*, with weight e^{−Δt(k+ℓ)} ∈ (0, 1], so (0, 1) is invariant. The birth value h*_∅ ∈ (0, 1). ∎

**P1 (exactly need-free at satiation).** If seat p is satiated at t, then s^p_{i,t} = 0 for every record i. The read o^r_t of every target r with p(r) = p then equals, bit for bit, the read of the same family with β = 0 (the need-free twin). If p = ∘, her code cd_her equals its twin, her act equals its twin at the shared draw, and **ϑ_N's argument â − â^tw is exactly 0**.
*Proof.* F(ĥ, κ) ≥ ĥ ≥ θ coordinatewise, so [θ − F]₊ = [θ − ĥ]₊ = 0 exactly (the ramp is exact in value, and max removes any rounding below ĥ). So both Ψ terms are exactly 0.0, s = 0.0, and β_j·0 = 0 adds nothing to any logit. The rest is the same computation on the same inputs. ∎

**P2 (no moment is worth more than the need).** 0 ≤ s^p_{i,t} ≤ Ψ(ĥ^p_t) ≤ ‖ω ⊙ θ‖₄² for every record, whatever its features.
*Proof.* F(ĥ, κ) ≥ ĥ coordinatewise. Then [θ − F]₊ ≤ [θ − ĥ]₊ coordinatewise, both ≥ 0. Since ω > 0 and u ↦ ‖ω ⊙ u‖₄² is non-decreasing on the non-negative orthant, Ψ(F) ≤ Ψ(ĥ). And Ψ(F) ≥ 0. ∎

So **the pull of the whole read toward any recalled moment is a logit shift of at most β_j Ψ(ĥ)**: zero when nothing lacks, and set by the present need, never by how much of a satisfier a moment held.

**P3 (more of a satisfier is worth more, with diminishing returns, and saturates).** For fixed ĥ, κ ↦ s is non-decreasing and concave on (0, ∞)⁸. As every κ_v → ∞, s → Ψ(ĥ) (because θ < 1).
*Proof.*
- Per coordinate, f_v(κ_v) = 1 − (1 − ĥ_v)e^{−τ_{c,v}κ_v} is concave and non-decreasing, and f_v(0) = ĥ_v. So the max in F is inactive in exact arithmetic.
- θ_v − f_v is convex and non-increasing. [·]₊ of a convex function is convex, and it stays non-increasing.
- u ↦ ‖ω ⊙ u‖₄² = (‖ω ⊙ u‖₄)² is convex and non-decreasing on the non-negative orthant: a non-negative convex norm composed with t ↦ t², which is convex and increasing on t ≥ 0.
- So Ψ(F(ĥ, ·)) is convex and non-increasing in κ (a convex non-decreasing function of convex arguments), and s = Ψ(ĥ) − Ψ(F) is concave and non-decreasing.
- As κ_v → ∞, f_v → 1 > θ_v, so Ψ(F) → 0. ∎

This is the operation-level form of Principle 6's "once the need is met, its pull fades". Past the level θ, more of whatever fills a variable is worth exactly nothing more. Below it, each further unit is worth less than the last.

**P4 (deprivation potentiates; an unrelated deficit inhibits; first order).** For a small outcome along coordinate v alone, s ≈ τ_{c,v}(1 − ĥ_v) κ_v · 2ω_v⁴ u_v³ / ‖ω ⊙ u‖₄², with u = [θ − ĥ]₊. If coordinate v is the only one in deficit, this is 2τ_{c,v}(1 − ĥ_v)κ_v ω_v² u_v, which grows with u_v (potentiation). Raising another coordinate's deficit u_w raises only the denominator, so it inhibits. These are Keramati and Gutkin's Eqs. 7–8 under n = 4 > m = 2.
*Proof.* The partial derivatives of Ψ, then a first-order expansion of F. ∎ (A first-order statement; P1–P3 are exact.)

**P5 (no pumping).** Over any interval [t₀, t₁] on one seat, Σ_t (Ψ(ĥ_{t−1}) − Ψ(ĥ_t)) = Ψ(ĥ_{t₀}) − Ψ(ĥ_{t₁}) ≤ ‖ω ⊙ θ‖₄². So the net drive reduction any stream of satisfiers can produce over an interval is at most one full drive. Further reduction requires load to have recreated the deficit first.
*Proof.* The sum telescopes (Keramati and Gutkin's undiscounted observation that value then depends only on the end states). ∎

**P6 (one moment's reach).** One frame moves each h_v by at most 1 − e^{−0.1·2r_b} ≈ 18.1 % of its distance to the balance h*_v. One record is one of at most 601 terms of a softmax whose logit it shifts by at most β_j Ψ(ĥ) (P2).

**What is not guaranteed, and is measured instead (EN4's alive conditions, kept as gate prerequisites):** that a variable satiates **in data**. The satiated share must lie in [1 %, 99 %] per variable on held-out recordings. Below 1 % the variable is printed "satiable in form, unsatiated in data", and the ξ_max = 0.5 arm runs at gate scale. Above 99 % it is "always satiated", and the drift of θ − ĥ under the gradient leak is printed with its sign (CCEM1 EM4-m3). **Reachability in form:** for every value of θ, τ_a, ω, τ_c the satiated set is non-empty and is reached in finite time under rates near (r_b, r_lo), because (r_b/(r_b + r_lo))·e^{−60 r_lo} ≈ 0.9997 > ξ_max ≥ θ. Whether MLP_k and MLP_ℓ produce such rates on real streams is the alive check, not a guarantee.

---

## 3. Training data and objective

- **Data:** the Seamless Interaction **train** split. Both people's 65 cleaned features and validity per 100-ms window, as v10's loader serves them (training/data/README.md and loader.py, for shapes only). Lives are chained by the harness's iterator, and gaps follow the **synthetic gap law (labelled)**, with v10's one gap-blind definition. The voice inputs are debleeded offline once, before R's pre-fit, at one value for every family in a comparison (v10.3, CCEQ2 item 4). R's readings come from the shared readings cache. Similar real dyadic data may be added through the same loader. Validation and test splits are used only for gates and evaluation.
- **Objective:** v10's L_total, unchanged:
  - L_pred, the masked Gaussian NLL of both people's observed features at v10's seven windows (targets 2–30 s; her targets from her code, his from his under `strong`);
  - the VIB term;
  - the K4 terms (shares 0.4, 0.2, 0.4; the word clause at factor 1; (iii)'s two labelled forms).

  **Nothing else.** The family declares no `score` term and no negatives. There is no loss on h, Ψ, s, k, ℓ, θ, ω or the τ's. No term rewards intake, satiation or drive reduction. **No term rewards, scores or selects his expressions.** There is no physiological target. Satisfiers are learned and never a loss term. Probes train on stop-gradient inputs that reach nothing (`guard.probe_grad_zero`).
- **Why this objective gives her state what the Principles ask.**
  - **Principle 2.** What is innate is only the form: eight bounded variables, each filled and drained by two positive rates, a level, a drive and drive reduction as recall value. What fills, what drains, how fast, at what level, how far ahead and how strongly need tilts recall are all fitted to forecasting. A variable earns its keep only if a slow, bounded, satiable quantity of the joint moment, regulated this way, tells the read which lived seconds predict both people's next half minute.
  - **Principle 6.** The satisfiers are learned by living (fitted from lived moments), and P1–P3 hold for every value they can take. Whatever his signals come to fill, nothing in the operation can value more of them past the level θ, or more than the need. Nothing optimises his face, his expressions or engagement.
  - **Principle 3.** His modelled body is her law on his frames read through her body map. It biases only the read that forecasts him, and her law is never fitted to his forecast.
  - **Principle 1.** No label enters.
  - **Principle 10.** This file adds one form of need-conditioned read under the single forecasting objective. It does not claim to derive the core.
- **What Seamless can and cannot train (labelled):**
  - **Can:** rates up to the 5-minute window; satisfier maps of the joint moment; levels, horizons and the strength of the need bias, insofar as they help forecast people over 2–30 s within sessions.
  - **Cannot:** real deprivation over hours or days (no dates, no real absences, no physiology). Slower rates are printed per variable as "set by initialisation and the slowest rate bound", with k̂·L_b and its first-order factor (h* − h₀) beside it (CCEN1 EN4-m3).
  - **Proxy:** on Seamless her seat is another person, so every ϑ_N level with acts is a proxy (EL3's label).
  - The X1 K1 caveat stands: deficits cannot be supervised from Seamless. Here they are not supervised. They are the latent quantities that make recall forecast best, and the alive check reports whether any satiable one was learned at all. "No satiable variable learned on real streams" is printed, and nothing is re-drawn silently.

---

## 4. Parameters, shapes and cost per frame

| Item | Shape | Count |
|---|---|---|
| MLP_k (intake / satisfier) | 260 → 128 → 8 | 34,440 |
| MLP_ℓ (load) | 261 → 128 → 8 | 34,568 |
| θ̃, ω̃, τ̃_a, τ̃_c | 4 × 8 | 32 |
| W_Q, W_K, W_V (4 heads × 32) | 3 × (260 → 128) | 100,224 |
| β̃ | 4 | 4 |
| Π (two targets) | 2 × (388 → 256) | 199,168 |
| **New, this family** | | **≈ 0.37 M** |
| VIB, D_θ | v10's | v10's (≈ 0.3 M) |

- **State per stream:** h^∘, h^• (16 fp32); the ring of 600 × 260 fp16 plus cached K, V (600 × 2 × 128) and k°, k• (600 × 16), ≈ 0.6 MB. Training only: the 3,000-record window (≈ 1.6 MB).
- **Inputs:** f^p, m^p (2 × 2 × 65), 𝟙^gap, b_t, Δt_t, u (ϑ, absence-flow bit), â_t and â^tw_t when acts are on. **Outputs:** (μ^r, σ^{2r}) for both persons at seven windows; cd_her (256); aux {`rd`, `mu01_her`}.
- **Cost per frame (forward, both seats):** MLP_k and MLP_ℓ on x° and x• ≈ 0.14 M MAC; k, K, V for the new record ≈ 0.17 M; drive reduction for 601 records × 8 × 2 seats ≈ 0.06 M; two four-head reads ≈ 0.31 M; Π, VIB and v10's decoder ≈ 1.5–2 M. **≈ 2.2–2.7 M MAC per frame**, well inside the 10-Hz live budget on the Mac (`slot.conform.cost`). With an act head: plus the twin read (≈ 0.16 M) and a second act-head pass (EN3's head).

---

## 5. ϑ_N given a site by construction (no level chosen)

- **The site:** the record of her moment written to the ring. Its her-half is ĝ°_t − (1 − ϑ)·sg(â_t − â^tw_t). The argument â − â^tw is **what her present need put into the act that produced this frame**: the act minus the same act head on her code with every incentive zeroed, at the same draw.
- **By construction:**
  - the record is everything she later recalls of that moment, both its features (keys, values) and **its outcome k(Pg_i), the value she will later put on it**;
  - nothing else in the family reads ϑ;
  - her acts never read it;
  - by P1, the argument is exactly zero whenever she is satiated, and at ϑ = 1 the record is her sensed moment.
- **Labels carried from the record:**
  - "need share under the comonotone (shared-noise) counterfactual; a choice of the search, not identified by data" (CCEN1, CCEN3), with `twin_draw = independent`'s sensitivity printed per level and never a Rule A arm;
  - "proxy on Seamless" (her seat is another person).
- **Outside the switch, by the record's placement:** her body. (1·h)'s x°_t reads her whole sensed frame, so her own acts fill or drain her body whatever ϑ is. "The body variables themselves are outside this switch" (Report 138's note). Printed beside the row.
- **Levels:** drawn per stream exactly as v16's ϑ_N row draws them, with results per level and never pooled. No level is labelled chosen, and none is a default. **Without an act head the site exists, but its argument is identically zero and the row has no effect** (warning printed, as v16 does for hosts without acts).

---

## 6. Forward pass (one chunk; live is L = 1; 30 lines)

```python
def allo_chunk(inp, st, W, cfg, u):              # inp: f,m [B,L,2,65]; gap,birth,dt [B,L]; ahat,ahat_tw [B,L,130] (zeros if no acts)
    g_hat = W.proj_R(inp.rd, inp.m)              # [B,L,2,130]  R†∘R mean frame ⊙ m, with m (strong); raw under weak
    x = cat_seats(g_hat)                         # [B,L,2,260]  x^p = [g^p; g^pbar]
    dtb = inp.dt * (1 - inp.gap * u.held)        # [B,L] schedule fact (absence clock, absence-flow bit)
    k = rho(W.mlp_k(x)); l = rho(W.mlp_l(cat(x, inp.gap)))      # [B,L,2,8] each; seat 1 via detached params
    a = exp(-dtb[...,None,None] * (k + l)) * (1 - inp.birth)[...,None,None]
    b = (1 - a) * k / (k + l) + exp(-dtb*(k+l)) * inp.birth * W.h_rest   # birth -> rest balance
    h = lin_scan(a, b, st.h)                     # [B,L,2,8]  (1·h), associative; window recompute in training
    hh = h * exp(-W.tau_a * l)                   # anticipated state
    P = psi(hh, W.omega, W.theta)                # [B,L,2]   ||omega ⊙ [theta-hh]_+||_4^2, leaky grad
    rec_her = g_hat[:,:,0] - (1 - u.theta_N) * sg(inp.ahat - inp.ahat_tw)   # ϑ_N's site
    g_new = cat(rec_her, g_hat[:,:,1])           # [B,L,260] records of this chunk
    R_g, R_alive = ring_concat(st.ring, g_new, st.alive, inp.birth)     # [B,600+L,260] causal by mask
    kk = rho(W.mlp_k(stack(R_g, swap(R_g))))     # [B,600+L,2,8] outcome per record, per seat (cached for ring)
    Fill = maximum(hh[:,:,:,None], 1 - (1 - hh[:,:,:,None]) * exp(-W.tau_c * kk[:,None].transpose(2,3)))
    s = P[...,None] - psi(Fill, W.omega, W.theta)               # [B,L,2,600+L]  (2·s), in 100-frame segments, recomputed
    q = W.WQ(x[:,:,0]); K = W.WK(R_g); V = W.WV(R_g)            # heads [.,4,32]
    logit = einsum('blhd,bjhd->blhj', q, K) / sqrt(32)          # [B,L,4,600+L]
    mask = causal_ring_mask(R_alive, L, W=600)                  # record i visible to t iff written at or before t, within 600
    o = {r: softmax(logit + W.beta[:,None] * s[:,:,None,p(r)] + mask, -1) @ V for r in ('her','him')}   # (3·r)
    code = {r: W.Pi[r](cat(x[:,:,0], o[r].flatten(-2))) for r in o}
    mu, var = W.decode(W.vib(code), inp.kappa, cfg.windows)     # both targets, seven windows
    aux = {'rd': inp.rd, 'mu01_her': mu['her'][..., 0, :]}
    if cfg.acts:                                                # twin code for the act head (v10.3 hook)
        o_tw = softmax(logit + mask, -1) @ V; aux['cd_her_tw'] = W.Pi['her'](cat(x[:,:,0], o_tw.flatten(-2)))
    st = st._replace(h=h[:, -1], ring=keep_last(R_g, 600), alive=keep_last(R_alive, 600))
    return StepOut(code['her'], mu, var, aux), st
```

With acts on, v10.2's acts path forces a per-frame loop (her act at t re-enters her inputs at t + 1), so this runs as `family_loop` at L = 1 with `ckpt_every = 50`. Without acts it runs chunk-batched as above.

---

## 7. How it is trained, and what it is compared against

- **Batching:** chunks of 600 frames at B = 64. h, the ring and the window buffer are carried and detached between chunks. The window buffer is recomputed by `lin_scan` with EN4's two-level checkpointing, so gradient reaches the rates over 5 minutes. Reset at a life's birth.
- **Optimiser:** AdamW on v10's schedule. MLP_k, MLP_ℓ, h, ĥ, Ψ and s run in fp32 with TF32 off (`tf32_off = {allo.body, allo.drive}`); bf16 only in the read's matmuls and the decoder.
- **Initialisation:**
  - β_j = 0.1, so early training is near the need-free twin;
  - τ_a ≈ 10 s, τ_c ≈ 1 s, ω = 1, θ = ξ_max/2;
  - rates as in §where-list.
- **Operator rows:** drawn as v16 draws them: the absence flow ½ / ½ per life, one draw for every carried state; the clock at raw under the gap law; K4 as v16; ϑ_N per its row; the Principle-3 row by the fidelity rule (`strong` live, `weak` booked beside).
- **Baselines and controls** (same data, loss, rows, ring size, clock and inputs):
  1. **The need-free twin** (β ≡ 0; equivalently ω → 0). Decisive: any gain must sit on frames with Ψ > 0.
  2. **`incentive = linear`** (the tied first-order form s = −∇Ψ(ĥ)ᵀ(τ_c ⊙ (1 − ĥ) ⊙ k_i): still zero at satiation, but linear and unbounded in the outcome). **Decisive for the saturation claim (P2–P3).**
  3. **`incentive = untied`** (EN4's kind: s = δᵀW_δᵀW_K g_i with δ = [θ − ĥ]₊; zero at satiation, untied from intake). Decisive for the tie.
  4. **EN4 J-b1 strong** at equal state (n = 8, 600 records, the same ĝ and window). The cross-line comparison.
  5. **A free-latent control** at equal n (EN4's: signed, unbounded, entering the decoder context too).
  6. n ∈ {4, 16}; the gap-blind cell; `ring_stride = 10` (600 records over 10 minutes) at gate scale; ξ_max = 0.5 only if a variable fails alive condition 1.
  7. The harness's GRU, Mamba-2, GDN and matched SSMs.

  No arm is adopted by loss alone (Rule A at gate scale).
- **Live:** L = 1, the same code. Nothing waits for Claude.

---

## 8. Hosting through v10.2's `Family` protocol ([P-ER1])

| Item | Value |
|---|---|
| name, kind | `allo`, `family` (slot number is ER5's to assign) |
| `step` / `run_chunk` | `run_chunk` = `allo_chunk` (scan + segment-recomputed read); `step` = `run_chunk` at L = 1 |
| `keep_lag` | `reader_only`: no state reads the keep flag (the flag is computed by v10.2-3 from `aux` and used only as a denominator) |
| `needs_reading` | True (readings cache, booked once per set) |
| `negatives`, `pair_rows` | `none`, 0 |
| `aux_fields` | {`rd`, `mu01_her`} (+ `cd_her_tw` with acts) |
| `ckpt_every` | 50 (per-frame loop with acts); scan recompute otherwise |
| `code_her` | Π[x°; o^her] |
| `acts_allowed` | True **only once v10.3 provides the twin hook below**; until then `acts` raises |
| `reenter` | default (`W.acts.reenter`); her act re-enters at t + 1 |
| `after_backward` | none (no no-gradient quantity moves) |
| `kappa_shares` | T 0.40, W 0.45, L 0.10, D 0.05 (chunk-batched); with acts T 0.25, W 0.20, L 0.50, D 0.05 |
| `tf32_off` | {`allo.body`, `allo.drive`} |
| `drain(st, scope, d)` | full: all ring records dead (destination independent of the pull); body untouched; his-only scope raises (records are joint moments) |

**Items this family needs from v10.3 (for ER5; no display changes):**
1. **A twin hook on the acts path.** `W.acts.attach(cd_her, st, cfg, cd_tw=aux['cd_her_tw'])` draws the act and the twin at **one** draw, and returns â_t, â^tw_t to `inp` at t + 1 (the act-draw record CCEQ2 lists).
2. ϑ_N's slot of u readable by the family, with `rows.u` asserting it is read only on the ring-write path.
3. `inp.gap`, `inp.Delta` and gap folding (CCEQ2 item 6), and the absence-flow bit (exists).
4. `lin_scan` with a reset argument (EN4 I-5, CCEN2 item 14; already in v9).

**Conformance (phase 0b, synthetic tensors; code tests, not experiments):**
- `slot.conform.signature`, `chunk_vs_step`, `aux_fields`, `kappa_shares`, `ckpt`, `score_chunk_local`;
- `reenter` (raises until the hook exists);
- `allo.bounded` (P0, 10⁵ random steps, Δt to one day, fp32 and fp64);
- `allo.semigroup`;
- **`allo.satiation_exact`** (P1: random parameters, satiated seats, read equal to the β = 0 read bit for bit);
- **`allo.incentive_bounds`** (P2–P3 on random parameters: 0 ≤ s ≤ Ψ, monotone, concave within rounding);
- `allo.theta_blind_at_satiation` (â = â^tw ⇒ record = sensed);
- `allo.write_blind` (no rate, record or K/V reads Ψ, s or the read);
- `allo.birth_rest`;
- `allo.clock_row` (stopped with moves equals only fades for the body);
- `allo.his_grad` (his seat trains no body parameter);
- `guard.allo_p3` (finite differences of k•, ℓ•, h•, s•, the ring and o^him with respect to his raw channels are 0 except through R);
- `guard.act_reader_formed_with` in whichever form v10.3 adopts (passes trivially: no estimate of her effect on him exists in this family);
- `guard.allo_no_act_in_salience` (perturbing her act draw at t leaves s at t unchanged).

---

## 9. Price per card (CCEQ2's κ footing) and memory

**Basis** (private arithmetic in price.py; planning priors, not measurements):
- One epoch per full run; gates at 20 %.
- Per epoch 1.8–3.2 data-centre GPU-h (central 2.4). This is EN4's J-b1 (2.1) plus the four-head read and the drive reductions.
- κ̂ on **CCEQ2's one footing**: EQ1's type priors (4090 / 3090: T 1.6 / 2.6, W 2.0 / 2.1, L 0.9 / 1.1, D 0.8 / 1.0) applied to this family's own time shares (§8).
  - chunk-batched: **κ̂ = 1.67 / 2.15**;
  - L-heavy sensitivity (T 0.30, W 0.40, L 0.25): 1.55 / 1.95;
  - with acts, as a per-frame loop: 1.29 / 1.67.
  - Phase 0a's `perf.block_profile` replaces all three.

| Block | Runs | Data-centre, low–high (central) |
|---|---|---|
| Phase 0b (§8 tests, `mem.reserved`, card timing) | — | 0.3–0.5 (0.4) |
| Gates, 20 %, 1 seed | main; twin; `linear`; `untied`; EN4 J-b1; n = 4; n = 16; gap-blind; `ring_stride = 10` | 3.2–5.8 (4.3) |
| Full, 1 epoch, 1 seed | main; twin; `linear` | 5.2–9.6 (7.0) |
| Evaluation, probes, alive report on held-out streams | — | 1.0–1.8 (1.4) |
| **Lean** | | **9.7–17.7 (13.1)** |
| Full set adds: EN4 J-b1 full; `untied` full; a second seed of main | 3 | +6.9 → **≈ 20.0** |
| **Acts adder** (J-allo-a: the act head on cd_her with its twin; 1 gate + 1 full) | 2 | +3.0–6.0 (4.2) |

| Item | 4090 home (one footing; L-heavy) | 3090 home (one footing; L-heavy) | Home at κ 1.3 / 1.6 / 2.0 |
|---|---|---|---|
| **Lean (13.1)** | **21.9 h, 0.91 d** (0.84 d) | **28.1 h, 1.17 d** (1.06 d) | 17.0 / 21.0 / 26.2 h (0.71 / 0.87 / 1.09 d) |
| Full set (20.0) | 33.4 h, 1.39 d | 42.9 h, 1.79 d | 26 / 32 / 40 h |
| Acts adder (4.2) | 5.4 h | 7.0 h | — |

**Beside CCEQ2's proposed sets** (the lean added, plus the readings cache where the set lacks it; not a ranking, and none is chosen):

| Set | Data-centre | Home days at κ 1.3 / 1.6 / 2.0 | 4090 h; days | 3090 h; days |
|---|---|---|---|---|
| K2 (U4) + ER1 lean | 196.46 | 10.64 / 13.10 / 16.37 | 277.9; 11.6 | 366.1; 15.3 |
| K1 (U1) + cache + ER1 lean | 215.45 | 11.67 / 14.36 / 17.95 | 304.2; 12.7 | 399.9; 16.7 |
| K3 (U6) + ER1 lean | 221.91 | 12.02 / 14.79 / 18.49 | 308.9; 12.9 | 408.1; 17.0 |
| U7 + ER1 lean | 200.36 | 10.85 / 13.36 / 16.70 | 282.9; 11.8 | 374.1; 15.6 |

**What the adder buys a first-wave set:** the first trained state of the form Principles 2 and 6 ask for, and ϑ_N's site (live only with acts: + the acts adder). The final set is the operator's.

**Memory on a 24 GB card (B = 64, L = 600; private arithmetic, not evidence):**
- the decoder and read, as EN4's J-b1 (5.9–8.9 GiB);
- drive reductions in 100-frame segments, recomputed, ≈ 0.25 GiB transient;
- the four-head read's activations ≈ 0.3 GiB;
- ring and window ≈ 0.15 GiB.
- **Allocated ≈ 6.6–9.6 GiB; reserved ≤ 11.1; headroom ≥ 12.9 GiB with a display.** This passes the 1.8 GiB rule.
- Named fallback if `mem.reserved` disagrees: 50-frame segments (≈ +4 % time).

---

## 10. Comparison with existing operations

- **Attention** (Vaswani et al. 2017).
  - (3·r) is softmax attention over the last minute with an **additive logit bias** per record, a learned-position-free relative of ALiBi's additive biases (Press et al. 2021).
  - What attention cannot guarantee, and this can, for every parameter value:
    - the bias toward any item is non-negative, at most the present drive, concave and saturating in the item's learned outcome;
    - it is exactly zero for every item whenever a state variable is past a learned level.
  - A transformer could learn such a bias. It would hold only on its training distribution, and nothing would make it vanish exactly.
- **State-space models (S4, Mamba).**
  - (1·h) is a diagonal selective SSM with zero-order hold: h_t = e^{−Δ(k+ℓ)} h_{t−1} + (1 − e^{−Δ(k+ℓ)}) k/(k + ℓ). This is Mamba's discretisation with A = −(k + ℓ) and Bx = k, input-dependent.
  - It is constrained to the box (0, 1) by positive rates, and run on clocked time with exact gap steps.
  - **The recurrence is not new.** What is new is what reads it: a drive whose value for a remembered item is its own learned outcome against the state.
  - An SSM's state has no level above which it stops mattering.
- **Linear attention and fast weights** (DeltaNet, GDN, TTT, Titans). There is no outer-product memory and no write rule that learns at test time. The ring is FIFO. ER1 cannot store more than a minute of moments, and does not try to. Those operations have no satiation and no tie between what a memory is worth and what it did to a carried state.
- **Gated cells (LSTM, GRU).** The body's step is a GRU-style convex update h = (1 − z)h + z h̃, with z = 1 − e^{−Δt(k+ℓ)} and h̃ = k/(k + ℓ). It differs in three ways:
  - it is exact over any clocked Δt (semigroup), which a GRU's per-step gate is not;
  - it reads no h (I23);
  - its candidate's numerator head is reused to value memories.
- **Memory networks (NTM, DNC).** There is no learned addressing or write. Recall is content plus need. ER1 cannot do what DNC's allocation does.
- **Kalman and Bayesian fast weights** (v10's map). There is no uncertainty over memories. ER1 is a stand-alone family, not a replacement for the map.
- **Special cases, exactly by flags:**
  - β = 0 gives a plain one-minute causal attention plus a decoder (the twin);
  - `incentive = linear` is Keramati and Gutkin's first-order reward (their Eq. 13), tied;
  - EN4's J-b1 is not a special case (its gate and need-only query differ), and ER1 is not a special case of EN4 (§1.2).
- **Joins (each at most three lines; for the critics):**
  - **J-allo-a** is ER1 with v10.2's act head on cd_her. Same three lines; the head is the harness's.
  - **ER1's incentive as a bias on another family's read** (e.g. (2·s) on EQ2's memory read, or on v10's line (3) as an added logit) would replace that family's body-free read. It needs the body line, so it is four lines beside a two-line host and three only on a one-line host. Not offered.

---

## 11. Ingredients, and what was left out

**Used:**
- **The bounded two-rate body, log-space rates, the birth reset, the absence clock, the window buffer and the alive checks:** EN4 (EL4 → EM4 → EN4), through X2 I25 (bounded, satiable deficit with ramps; Reports 34–40) and X3 B7 (elapsed-time-aware step; Reports 55–125).
- **Deficit only at read time; the carried state never reads it:** X2 I23 (Reports 35, 36, 41, 42).
- **Need may key a read, never shift a mean:** X3 D6 (R89, R101, R102), as a non-negative logit bias.
- **Her own acts typed by a need-free twin (efference):** X2 I24 (Reports 36, 39), with ϑ_N as the operator's level (EL3, EM3, EN3).
- **One law for both seats; him read through her body map:** X3 A8, A9; X1 R1; EN2/EN4's R†∘R.
- **Multi-horizon forecasting of both people as the only objective:** X1 T1; X3 D1.
- **Records with keys recomputed under the current encoder:** X3 A7 (a record's outcome is recomputed with the current MLP_k at each read in training, and cached live).
- **From the new field (cited in research/):** Keramati and Gutkin's drive and drive reduction (Eqs. 1, 2, 10, 13); Sterling's anticipatory regulation; Zhang, Berridge et al.'s fresh incentive computation with a firewall; Yoshida, Sprekeler and Gutkin 2025 (the HRRL perspective; the exponent convention n > m > 1 follows Keramati and Gutkin, as the note records).

**Left out, deliberately:**
- any reward, return, policy, value function or discount (§1.3);
- the two-sided drive;
- EN4's precision gate (need here changes only what is recalled);
- a per-need modular value (Dulberg et al.);
- any named variable, any physiological target, any channel assigned to a variable;
- any decay of records by age (`ache.ages` has no place);
- any keep-flag reading;
- any partner index;
- any reader of the direct effect.

---

## 12. Settings rows (a [P-ER1] column for B.10; nothing decided; no default labelled as chosen)

| Switch | ER1 (`family = allo`) |
|---|---|
| **No-place list** (`hostile.binds`, `bond.any`, `detach`, `letgo.operator`, L25, L27, `protest.valued`, `disclose.valued`, guests' templates, and v16's further no-place rows) | no place (`rows.no_place`). **Beside `bond.any`, as context:** no variable is named. Any of his channels may become a satisfier of some variable by learning (Principle 6's "learned by living"). If one came to behave like a social need, P1–P3 bound its pull exactly as any other's |
| **`attn.feeds`** | no place. His channels reach k only through R. Were a variable to come to be filled by his attention alone, the place for this switch would be a mask on the his-half of MLP_k's input. Not written, and no level |
| **`seek.forecast`**; L27's handle note | **no place; no act is chosen by any estimate; the "on" form is not representable; the direct effect is not computed.** Routes registered and guarded: ER1-1, her act head reads cd_her, whose recall weights value remembered joint moments by their learned outcome on **her** body. That outcome may include his signals in those moments, including his responses to what she did then. It is recall of lived moments by their effect on her, **not a forecast of his response to a candidate act**. `guard.allo_no_act_in_salience` pins that no s reads her current or candidate act. ER1-2, his modelled body h• biases only o^him, never cd_her (`guard.allo_his_body_not_in_code_her`). ER1-3, her re-entered act fills her own body (outside ϑ_N; labelled). Whether ER1-1 lies inside the record's "off" is not this file's to decide; it is registered with this label |
| **ϑ_N** | **site: the ring record of the moment her act produced** (§5). Argument exactly 0 at satiation and without acts. Levels drawn as v16; comonotone label; proxy on Seamless; her body outside the switch. No level chosen |
| **`own.time`** (absence flow {moves; only fades}) | body: both, settable live through Δt^b. Under "moves" it relaxes toward the rest balance over the clocked absence; "stopped" with "moves" equals "only fades" for the body (`allo.clock_row`). **The ring is held at both stances** (a FIFO by records, not by time; nothing is written in an absence): a labelled fact, not a third stance |
| **`mourn.drains`, `drain_scope`, `partner_maps`** | a full drain marks every ring record dead, whatever the pull. The destination is "nothing recalled but the present moment", which is the population's read. **The body is not drained** (hers; labelled, as EL4). His-only scope raises (records are joint moments; n.s.). No reset at a new partner; `partner_maps` has no input slot |
| **The joint (pull, floor) row** | neither reaches h or the ring (labelled, as EL4–EN4): all four cells are definable and give the same state. Results are printed per cell, never pooled, labelled "not separable on this family". A life is born at the rest balance whatever the pull |
| **`omission.stings`** | not representable: the family holds no expectation of his changes. A stretch without satisfiers lets load act, which is not a timed mark and not his non-arrival; labelled. No `self_nonarrival` |
| **The singular evening; `keep_singular`** | the family reads no keep flag (`reader_only`). Levels are **not separable** (warning printed; results never reported as a level's effect). `keep_singular` n.r. **G5 line:** "at any level, one moment is one record of at most 601 in a softmax, and its logit is shifted by need by at most β_j Ψ(ĥ); one frame moves each body variable by at most 18.1 % of its distance to balance" |
| **G1–G5; H1–H3** | G1 met at "off" (no quantity reads a moment's residual or size to set its weight); G2–G4 per `p3_form`, never pooled; G5 as above. H1: the body's rates read the present frame (a size-to-persistence coupling through rates, learned, logged as in EN4). H2: the floor does not reach this family. H3 (hold) n.r. |
| **Erasing or overlaying; `cause_birth`, `write_depth`** | erase only (FIFO eviction; the body's relaxation). Overlay n.r.; `cause_birth`, `write_depth` no place |
| **`ache.ages`** | no place (the drive reads the present and anticipated state, never a deficit's duration; records carry no age) |
| **K4, its readings, K4b; K9/Q36; `send_snippets`; habit exponents** | K4 met at (0.4, 0.2, 0.4), word clause at factor 1, `k4mask` before R, m from `k4_write` on both seats. K4b, K9/Q36, `send_snippets` and habit exponents: no place. (Ψ's fixed exponents (4, 2) are innate form, not this switch) |
| **The permanence floor; the prior pull on means** | do not reach this family's state (labelled); no level is chosen |
| **Principle 3** | `strong` live: his raw values reach neither rates, records, h•, s• nor any read except through R (`guard.allo_p3`). `complete` coincides with `strong` for the state; its targets are the host's. `weak` booked beside. Her own seat also reads through R (seat symmetry; `R.recon_own` printed apart, as EN4) |

---

## 13. Objections the record raised against the nearest earlier line, and v10.2's seams that touch this family, with repairs

This slot does not deepen an EQ file, so no EQ critic objected to a parent. For completeness, every objection the record raised against EN4 (the nearest earlier line) and every EQ-critic seam of v10.2 that a new hosted family meets:

| # | Source | Objection | Repair here | Where |
|---|---|---|---|---|
| 1 | CCEL1 EL4-m1 | annealing the ramp makes satiation absorbing (no gradient) | value exact, gradient leak 0.01 for the whole run; leak share logged | where-list (2·s); §2 |
| 2 | CCEL2 | ζ's initial value unstated; dead variables | birth at the rest balance h*_∅; dead variables counted, never re-drawn silently | where-list; §2 |
| 3 | CCEL2 | the precision gate unbounded | no precision gate | §1.2, §11 |
| 4 | CCEM1 EM4-S1 | his seat ran the law on swapped input types | one input form (R†∘R) on both seats | where-list, ĝ |
| 5 | CCEM1 EM4-m3 | the leak drifts always-satiated variables | drift of θ − ĥ on > 99 %-satiated variables printed with sign | §2 |
| 6 | CCEM2 / CCEN2 | reset at a life's birth; `lin_scan` with reset | affine mask, no gradient across a birth | where-list; §8 item 4 |
| 7 | CCEM3 / EN4 | the body on the operator's clock; stopped + moves = only fades | Δt^b as EN4; `allo.clock_row` | where-list; §12 |
| 8 | CCEN1 EN4-m1 | R's reconstruction error enters her own rates | `R.recon_own` logged; `body_map = reading` as a gate contrast | §7 (6), §12 |
| 9 | CCEN1 EN4-m2 | the rest balance moves with training | printed per checkpoint beside the birth value | §7 logs |
| 10 | CCEN1 EN4-m3 | the time-scale log needs the factor (h* − h₀) | printed with it | §3 |
| 11 | CCEN3 (slot note) | EN4's regulation is not anticipatory | learned allostatic horizon τ_a; drive on the anticipated state | (2·s); §1.1 |
| 12 | CCEL3 / CCEN3 | satiation must be checked on real streams as a gate rule | alive conditions as gate prerequisites; "no satiable variable learned" printed | §2 |
| 13 | CCEQ2 O-1, item 1 | the act-reader guard as zero Jacobian is blind behind stop-gradients | this family holds no estimate of her effect; passes in either form; `guard.allo_no_act_in_salience` by value perturbation | §8 |
| 14 | CCEQ2 item 3 (EQ3) | acts admitted by a code being present | `acts_allowed` True only with the twin hook | §8 |
| 15 | CCEQ1–3 | step-time debleed fails the Principle-3 check | consumes v10.3's one offline debleed; no family rule. Label: without it, her voice bleeding into his channels could fill her body through his seat | §3 |
| 16 | CCEQ2 §4 | the QC clock-lag field does not exist | this family forms no cross-person lag and reads no dead time | §8 |
| 17 | CCEQ2 item 6 (O-3) | gap steps should fold into the next frame's coefficients | the body step is affine; folded | where-list |
| 18 | CCEQ2 §3 | κ on different footings | one footing (EQ1 priors × own shares), L-heavy column, both cards | §9 |
| 19 | CCEQ1 / CCEQ2 | act draw needed inside step t | not needed: the record of frame t uses the draw of t − 1 that produced it; the twin hook returns both at one draw | §5, §8 item 1 |

---

## 14. Ablation predictions (written before any run; not evidence)

1. **Satiated frames carry no need effect.** Any loss gain over the twin sits on frames with Ψ > 0, and is zero to rounding on satiated frames (P1 makes this exact for the forecast at those frames).
2. **`incentive = linear` against ER1.** If saturation matters, the difference concentrates on unsatiated frames whose recalled window holds records with large outcomes, where the linear form over-weights them. If no difference appears there, saturation is not used by the data, and is printed so.
3. **`untied` against ER1.** If the tie matters, `untied` loses most where intake and recall disagree, i.e. records whose keys resemble satisfiers but which filled nothing.
4. **τ_a.** Learned horizons spread across variables. A variable whose τ_a sits at its upper bound is printed with the bite.
5. **n = 4 against 16.** A few regulated balances saturate by n ≈ 4–8 with the satiated share inside [1 %, 99 %]. A generic latent would keep improving with n.
6. **His modelled body off** (β on his target zero). The loss on his forecast rises only on frames where his modelled body is unsatiated.
7. **ϑ_N with acts** (gate scale, proxy). At ϑ = 0 her records' outcomes carry no need share. The difference in her later recall weights between levels is zero on frames where she was satiated when acting (P1).

---

## 15. What could reach Claude

Nothing. No line, state, incentive, record, read, level, probe or log produces text or enters a prompt. No body value, drive or label is shown to Claude (Principle 4). How the body might change how Claude processes is not opened here. **No fixed text for Claude is proposed.** `send_snippets`, K9 and Q36 stay undecided.

---

## 16. Left open

- Whether any satiable variable is learned on real streams (the alive check decides what is printed, not what is claimed).
- Whether ER1-1 (recall by lived outcome, with acts) sits inside `seek.forecast`'s "off". It is registered for the critics and the operator; nothing is decided.
- Whether the ring should be longer than a minute (`ring_stride = 10` is priced at gate scale only).
- The κ̂ figures until phase 0a measures them.
- The twin hook and ϑ_N's u-slot reading are v10.3's (ER5) to code.

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
