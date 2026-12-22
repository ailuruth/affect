# EW4: the unnamed categories final, with the churn and gradient rules ordered, a stable birth term, J-cat-b on the record's body signature, and two new joins (J-cat-b·n and J-sm·cat)

Designer EW4, round EW, 2026-12-22, under the operator decision of 2026-12-21. Slot: the EW4 row of op-round-EW/00-brief.md. It deepens EV4 (op-round-EV/EV4-unnamed-categories-final.md). It reads EV2 (op-round-EV/EV2-slow-manifold-run-ready.md) for J-sm·cat and EV5 (op-round-EV/EV5-need-family-frozen.md) for the body law and the need port of record. It is written on v10.7's slot interface (EV1 §A.11) and hosted as **[P-EW4]** (main), **[P-EW4·b]** (J-cat-b), **[P-EW4·bn]** (J-cat-b·n) and **[P-EW4·z]** (J-sm·cat). §17 lists what v10.8 must give (EW1 writes v10.8 in parallel). **Nothing was trained, simulated or opened, and no data was read.**

## Count and length, first

- **Equations: three display lines per setting, each one assignment.** Main: (1) categorize, (2) write, (3) read. J-cat-b: (1·b), (2), (3). **J-cat-b·n (new):** (1·b), (2), (3·n). **J-sm·cat (new):** (1·z), (2·z), (3·z). Two of these lines are tuples under CCES1's R-S1, (1·z) and (2·z). The `cat.state_grad = sg` arm keeps its own (1·sg) and (2·sg), unchanged from EV4. **State rules (R-R1):** main 1 (Ξ); J-cat-b 2 (b, Ξ); J-cat-b·n 2 (b, Ξ); J-sm·cat 2 (z, Ξ).
- **Counting convention:** CCEB1's, as kept through CCEN1's R-N1 and CCEO1's R-O rulings, with labels included. Tokens come from CCEH1's `len.py`, copied unchanged from /tmp/claude-0/EV4/ into /tmp/claude-0/EW4/ (`cmp`-identical to CCEV1's copy). R is on EV4's footing: R sym., and R wr. = R sym. + 79 (ER1/EN4). CCEU1's glue scan (`art.py`, copied from CCEV1) finds nothing in any block, so the binding and de-glued figures are equal. This is a private count, not evidence.

| Setting | Lines (script) | R sym. / R wr. | EV4 parent, same footing | **Longer or shorter** | State rules |
|---|---|---|---|---|---|
| **[P-EW4] main** | 199 / 165 / 103 | **467 / 546** | 467 / 546 | **identical (0 tokens, 0 %)**: the three blocks are EV4's, byte for byte | 1 |
| arm `sg` | 218 / 172 / 103 | 493 / 572 | 493 / 572 | identical | 1 |
| **[P-EW4·b] J-cat-b** | 357 / 165 / 103 | **625 / 704** | 625 / 704 | **identical (0)**: the signature repair is code only | 2 |
| **[P-EW4·bn] J-cat-b·n** (new) | 357 / 165 / **192** | **714 / 793** | J-cat-b 625 / 704 | **+89 over J-cat-b (+14.2 % / +12.6 %)**, all in (3·n). It is **shorter than EV5 C (744 / 823) by 30 (−4.0 % / −3.6 %)**. CCEV3's estimate was ≈ 705 / 785 | 2 |
| **[P-EW4·z] J-sm·cat** (new) | **247 / 267 / 108** | **622 / 701** | main 467 / 546 | **+155 over main (+33.2 % / +28.4 %)**. CCEV1's estimate was ≈ 610 / 690 | 2 |
| J-cat-b·n with `sg` / J-sm·cat with `sg` | — | 740 / 819; 648 / 727 | — | +26 each (the same four `sg` sites and the two "·sg" labels as EV4's arm; arithmetic from EV4's diff, not run separately) | 2 |

**So the file is the same length as its parent in every setting the parent had.** Every repair to EV4 is code, a rule, a test or a label. The two new joins are new settings. Each one nests a parent exactly: J-cat-b·n gives J-cat-b at W_d ≡ 0 (bit for bit, with one signed-zero exception, §6). J-sm·cat gives EV4 main at L-z (z's columns removed), and gives EV4 main in value at z ≡ 0 (§7).

**No hidden sub-equation.** 𝓑, k*, the capacity drop and c are hard sites that the lines name and the where-list defines, as in EV4. The three new code guards (the log-birth form, the one-hot at capacity, the empty-placement row) compute the displayed function wherever it is finite (§3). In J-cat-b·n, Ū_t = U_t ⊘ n_t, k_t and d̂_t are displayed in (3·n). nrm is the record's one normaliser (`need.nrm`, a primitive since EU2). In J-sm·cat, h_t = Conv(x)_t is displayed, and s_t (the population) is the first part of the tuple.

## The three equations

**Main** (EV4's three lines, byte for byte):

$$
\textbf{(1) categorize}\qquad q_t=\operatorname{softmax}_k\Big(\big[\log n_{k}-\tfrac{\lambda}{2}\|e_t-U_{k}/n_{k}\|^2\big]_{k\in\mathcal B_{t-1}}\oplus\big[\log\alpha_t-\tfrac{\lambda_0}{2}\|e_t-u_0\|^2+\tfrac{d}{2}\log\tfrac{\lambda_0}{\lambda}\big]_{k=k^\ast_t}\Big),\quad e_t=\mathrm{MLP}_e\big(\mathrm{Conv}(x)_t\big),\ x_t=\big[\hat g^{\circ}_t;\hat g^{\bullet}_t\big],\ \hat g^p_t=\Big(m^p_t\odot\textstyle\sum_j\tilde q^p_jG_j(\hat z^p),\ m^p_t\Big),\ (\tilde q^p,\hat z^p)=R(f^p_t,m^p_t),\quad \alpha_t=(N_{t-1}+1)\,\sigma\big(\mathrm{MLP}_\alpha[e_t;\log(N_{t-1}+1)]\big)
$$

$$
\textbf{(2) write}\qquad \Xi_t=c_t\odot\tilde\Xi_t,\quad \tilde\Xi_t=\rho_t\odot\Xi_{t-1}+(1-\rho_t)\odot\pi\,\Xi_0+w_tq_t\otimes(1,\,e_t,\,\mathbf 0)+\textstyle\sum_{\ell\in\mathcal L}w_{t-\ell}\,p_{t-\ell}\otimes(0,\,\mathbf 0,\,\mathbf 1_\ell\otimes x_t),\quad p_t=c_t\odot q_t,\quad c_{t,k}=\mathbb 1\big[\tilde n_{t,k}\ge n_{\rm die}+(n_{\min}-n_{\rm die})\,\mathbb 1[k=k^\ast_t]\big],\quad \rho_{t,k}=e^{-\Delta t_t\,(r_{\rm fl}+\operatorname{softplus}\,\mathrm{MLP}_r[e_t;\log n_k])}
$$

$$
\textbf{(3) read}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=D_\theta\Big(\mathrm{VIB}\big(\Pi^r[\,e_t;\ \bar Y_t^{\top}q_t;\ (\bar Y_t^{\odot2})^{\top}q_t-(\bar Y_t^{\top}q_t)^{\odot2};\ q_t^{\top}\log q_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big),\quad \bar Y_t=\big(Y^{v}_t+\kappa_0\bar y_0\big)\oslash\big(Y^{m}_t+\kappa_0\big)
$$

**J-cat-b** (lines (2) and (3) as above; EV4's (1·b), byte for byte; 𝒮 is EU2's string, the same in EV5):

$$
\textbf{(1·b) categorize}\qquad \big(b_t,\,q_t\big)=\Big(\mathcal S_{\Delta t^b_t}\big(b_{t-1};\,x_t,\,\mathbb 1^{\rm gap}_t\big),\ \operatorname{softmax}_k\Big(\big[\log n_{k}-\tfrac{\lambda}{2}\|e_t-U_{k}/n_{k}\|^2\big]_{k\in\mathcal B_{t-1}}\oplus\big[\log\alpha_t-\tfrac{\lambda_0}{2}\|e_t-u_0\|^2+\tfrac{d}{2}\log\tfrac{\lambda_0}{\lambda}\big]_{k=k^\ast_t}\Big)\Big),\quad e_t=\mathrm{MLP}_e\big[\mathrm{Conv}(x)_t;\ b_t\big],\quad \mathcal S_\Delta(b;x,\gamma)=b^\ast+(b-b^\ast)\odot e^{-\Delta\odot(\iota(x)+\ell(x,\gamma))},\ b^\ast=\iota(x)\oslash\big(\iota(x)+\ell(x,\gamma)\big),\quad \big(\iota(x),\ \ell(x,\gamma)\big)=\big(\Lambda(\mathrm{MLP}_{\iota}\,x),\ \Lambda(\mathrm{MLP}_\ell[x;\gamma])\big),\quad \Lambda(u)=r_{\rm lo}\big(r_b/r_{\rm lo}\big)^{\sigma(u)},\ x_t=\big[\hat g^{\circ}_t;\hat g^{\bullet}_t\big],\ \hat g^p_t=\Big(m^p_t\odot\textstyle\sum_j\tilde q^p_jG_j(\hat z^p),\ m^p_t\Big),\ (\tilde q^p,\hat z^p)=R(f^p_t,m^p_t),\quad \alpha_t=(N_{t-1}+1)\,\sigma\big(\mathrm{MLP}_\alpha[e_t;\log(N_{t-1}+1)]\big)
$$

**J-cat-b·n (new): the categories over her body's level, read by her need** (lines (1·b) and (2) as J-cat-b):

$$
\textbf{(3·n) need-keyed read}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=D_\theta\Big(\mathrm{VIB}\big(\Pi^r[\,e_t;\ \bar Y_t^{\top}q_t;\ (\bar Y_t^{\odot2})^{\top}q_t-(\bar Y_t^{\top}q_t)^{\odot2};\ q_t^{\top}\log q_t\,]+\Pi_d\big(\bar Y_t^{\top}\big(q_t\odot\bar U_t(k_t-k_t\big|_{\hat d=0})\big)\big)\big),\ \kappa_t,\ \varphi(\tau)\Big),\quad \bar Y_t=\big(Y^{v}_t+\kappa_0\bar y_0\big)\oslash\big(Y^{m}_t+\kappa_0\big),\quad \bar U_t=U_t\oslash n_t,\quad k_t=\mathrm{nrm}\big(W_k e_t+W_d\,\hat d_t\big),\quad \hat d_t=\big[\theta-b_t\odot e^{-T_a\odot\ell(x_t,0)}\big]_+
$$

**J-sm·cat (new): the categories over the slow state** (z is stepped by EV2's line (2) form, which [P-EW2]'s `sm.Step` computes):

$$
\textbf{(1·z) population and categorize}\qquad \big(s_t,\,q_t\big)=\Big(\tanh\big(\tilde U z_{t-1}+W h_t+\eta\big),\ \operatorname{softmax}_k\Big(\big[\log n_{k}-\tfrac{\lambda}{2}\|e_t-U_{k}/n_{k}\|^2\big]_{k\in\mathcal B_{t-1}}\oplus\big[\log\alpha_t-\tfrac{\lambda_0}{2}\|e_t-u_0\|^2+\tfrac{d}{2}\log\tfrac{\lambda_0}{\lambda}\big]_{k=k^\ast_t}\Big)\Big),\quad e_t=\mathrm{MLP}_e\big[h_t;\ z_{t-1}\big],\ h_t=\mathrm{Conv}(x)_t,\ x_t=\big[\hat g^{\circ}_t;\hat g^{\bullet}_t\big],\ \hat g^p_t=\Big(m^p_t\odot\textstyle\sum_j\tilde q^p_jG_j(\hat z^p),\ m^p_t\Big),\ (\tilde q^p,\hat z^p)=R(f^p_t,m^p_t),\quad \alpha_t=(N_{t-1}+1)\,\sigma\big(\mathrm{MLP}_\alpha[e_t;\log(N_{t-1}+1)]\big)
$$

$$
\textbf{(2·z) slow state and write}\qquad \big(z_t,\,\Xi_t\big)=\Big(\bar z_0+e^{-r_{\rm fl}\Delta t_t}\big(a_t\,z_{t-1}+(1-a_t)\,\tfrac1M\tilde V^{\top}s_t-\bar z_0\big),\ c_t\odot\tilde\Xi_t\Big),\quad a_t=1-\Delta t^{f}_t/\tau_t,\quad \tau_t=\tau_{\rm lo}\big(\tau_{\rm hi}/\tau_{\rm lo}\big)^{\sigma(w_\tau^{\top}h_t+b_\tau)},\quad \tilde\Xi_t=\rho_t\odot\Xi_{t-1}+(1-\rho_t)\odot\pi\,\Xi_0+w_tq_t\otimes(1,\,e_t,\,\mathbf 0)+\textstyle\sum_{\ell\in\mathcal L}w_{t-\ell}\,p_{t-\ell}\otimes(0,\,\mathbf 0,\,\mathbf 1_\ell\otimes x_t),\quad p_t=c_t\odot q_t,\quad c_{t,k}=\mathbb 1\big[\tilde n_{t,k}\ge n_{\rm die}+(n_{\min}-n_{\rm die})\,\mathbb 1[k=k^\ast_t]\big],\quad \rho_{t,k}=e^{-\Delta t_t\,(r_{\rm fl}+\operatorname{softplus}\,\mathrm{MLP}_r[e_t;\log n_k])}
$$

$$
\textbf{(3·z) read}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=D_\theta\Big(\mathrm{VIB}\big(\Pi^r[\,e_t;\ z_t;\ \bar Y_t^{\top}q_t;\ (\bar Y_t^{\odot2})^{\top}q_t-(\bar Y_t^{\top}q_t)^{\odot2};\ q_t^{\top}\log q_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big),\quad \bar Y_t=\big(Y^{v}_t+\kappa_0\bar y_0\big)\oslash\big(Y^{m}_t+\kappa_0\big)
$$

The `sg` arm's (1·sg) and (2·sg) are EV4's, unchanged. In each join the arm puts `sg` at the same four sites.

### Where-list (EV4's holds item for item, except where marked ▲)

- **Seats, inputs, x_t ∈ ℝ²⁶⁰, e_t ∈ ℝ³², Ξ = (n, U, Y) on K = 64 slots, lags 𝓛 = {10, 50, 150} frames, K₀ = 16 population slots with n₀ = n_min + softplus(ñ₀), n_min = 0.5, n_die = 0.1, the held set 𝓑, the free slot k*, the mask c, the ring of kept placements, the birth term's three levels, w, π, r_fl, the absence row, the read:** all as EV4.
- ▲ **The birth term in code (EV4-T2):** at `learned`, log α_t is computed as log(N_{t−1} + 1) + logsigmoid(MLP_α[·]), which is the displayed log((N + 1)σ(·)) wherever that is finite and is never log 0. At `overlay` it is log A_rel + log(N + 1). At `erase` it is the constant −∞ (outside the autograd graph) while 𝓑 is non-empty, and the filed value in log form when 𝓑 is empty. A −∞ entry is never passed through `log` inside the graph, so no 0 × ∞ product arises in the backward.
- ▲ **Capacity and empty-placement guards (EV4-T2):** the one-hot of k* is formed as onehot(max(k*, 0)) ∧ [k* ≥ 0], so it is all-zero at capacity (k* = −1). If every entry of line (1) is −∞, q_t is set to the zero row instead of softmax's NaN. That happens only with 𝓑 empty and no slot free for 15 s, or with 𝓑 empty at `erase` with no free slot. Then nothing is written and the read sees Ȳᵀ0 = 0 and an entropy of 0. Both are `num.hard` sites, and `cat.empty_placement` counts frames of the second kind.
- ▲ **J-cat-b's body (W-2, S-1):** b is stepped through `engine.body.law.BodyLaw`, the module of record, by `composed(x, gap, *, D_flow, dt = 0.1)`. The durations are keyword-only, D_flow comes from `W.own_time.flow(inp, part = 'body')` ([B, 8], with `held` per variable), and the fades read D_clock outside the law. The absence row holds b, and the first real frame applies the composed pair once through `apply`. `body.call_sites` (the AST lint) covers both of this family's call sites.
- ▲ **J-cat-b·n's port:** `engine.body.law.NeedPort` with H_d = 1 and d_q = 32, and base = W_k e_t (W_k ∈ ℝ^{32×32}, no bias). The port returns (k_t, k_t|_{d̂=0}) = (nrm(base + W_d d̂), nrm(base)), with W_d d̂ computed as its own product (W_d entries 𝒩(0, 1/(8·32))). d̂_t = `BodyLaw.lack(b_t, ℓ)` with ℓ = ℓ(x_t, 0), the real frame's load from `composed`; `need.DeadZone`'s forward gives exactly +0.0 at or below θ. Ū_t = U_t ⊘ max(n_t, n_die) in code, which is U_t ⊘ n_t on every held slot and 0 on every empty one. Π_d ∈ ℝ^{256×390} has no bias, entries 𝒩(0, 1/390), and its product is computed apart from Π^r's and added to both targets' pre-VIB codes. (3·n)'s x_t is J-cat-b's 260-wide body input, the same object as ĝ_t in EV5 B's string. **θ and T_a are read here, and only here.**
- ▲ **J-sm·cat's slow state:** z ∈ ℝ³² with M = 1,024 units. Ũ, Ṽ ∈ ℝ^{M×32} are normalised as EV2 (`sm.lip = one`: σ_max by the Gram matrix on the host, W-14). W ∈ ℝ^{M×260}, η ∈ ℝᴹ, and w_τ ∈ ℝ²⁶⁰, b_τ as EV2. τ ∈ [0.125, 100] s and a_t = 1 − Δt^f/τ_t ∈ [0.2, 1]. z₀ = z̃₀/max(1, ‖z̃₀‖). z̄₀ = z₀ at pull on and 0 at pull off. **r_fl in (2·z) is the same floor row as Ξ's r_fl** (EV2 wrote r_min): one (pull, floor) draw per stream binds both parts. The population reads **h_t = Conv(x)_t, the categories' own 10-frame convolution**, not EQ6's E. So z is J-sm's step with a different drive (`sm.Step(z, C = W h + η, τ, Δ^f, Δ, z̄₀, r_fl)`, W-16's form), and J-sm·cat does not contain J-sm exactly (label). MLP_e reads 292 inputs; its z-columns and Π^r's z-columns start at ×10 their default scale (EV2's argument: ‖z‖ ≈ 0.07 at birth; engineering, never by loss). **e_t reads z_{t−1}; the read reads z_t; z reads nothing of Ξ, q or the read.**
- ▲ **J-sm·cat's absence:** z runs EV2's absence on its own line, `gap_form = own_line(n)` with `plan = per_stream_ticks` (W-11). The substeps run at the absent drive W h_∅ + η, where h_∅ is the convolution of the cleared buffer (its bias). n = max(1, min(⌈D_flow/(0.8 τ̂_∅)⌉, n_cap)) uses τ̂_∅ from the declared host snapshot (W-10's `sched` kind), with Δt^f = min(D_flow, H)/n and Δt = D_clock/n. Ξ runs its absence row as EV4 (`substep`, D_clock), and that row reads **z from before the gap** (label). The first real frame then places with the post-absence z. `gap_form` is declared per component (W-27).

### In words

- **Main and J-cat-b, unchanged.** She holds a small, growing set of unnamed categories. A category is a running summary of moments she has lived: how much, the typical shape of both people's last second as her own body reads it, and what followed 1, 5 and 15 s later. A new one opens on a frame where the present wins at least half of that moment's placement. A category is wiped whole when its mass has faded to a fifth. In J-cat-b her body's slow level is part of what makes two moments alike.
- **J-cat-b·n.** Her body's lack, where a body number falls short of its learned level, does not change which category a moment is filed in. It changes which categories' outcomes her forecast leans on: the categories whose typical moment lies in the direction her need pulls the present. When nothing is short, the read is J-cat-b's exactly.
- **J-sm·cat.** A slow learned state (32 numbers, a population's position in a slow pattern space) sits beside the categories. Where she is in that slow state is part of what makes two moments the same kind. So two identical seconds lived in different stretches of a life can be filed apart. How long such a slow context can keep two pasts apart is bounded by EV2's proved forgetting ceiling.
- **The rules.** If categories churn, the fix that slows dying also strengthens the gradient through dying categories. So the churn rule is read first, and if it fires the run stops that gradient. Both rules are measured once over all settings of the birth row together, never per setting.

---

## 1. Every objection from the EV critics against EV4, with its repair and where it sits

The serious one first. **CCEV2 EV4-T1 (serious for stability): the churn fix and the gradient bound pull in opposite directions.** Moving n_die from 0.1 to 0.02 raises the worst-case gain through a dying slot from about 100 to about 500 (CCEV2's figures: LN'd ‖e‖ ≈ 5.7, λ ≈ 0.7). Slots then live longer by passing through exactly that band. **Repair (0 tokens, §2):** one pre-registered order. The churn rule is read first, pooled over every `cause_birth` level and (pull, floor) cell. If it fires, the run takes n_die = n_min/25 **and** `sg` together, unmeasured. Only if it does not fire does the gradient rule read `cat.grad_norm_by_age` at n_die = 0.1. `cat.gain_bound` is printed by mass band and by age. The body ladder is read last, in the joins that hold a body.

| # | Critic, item | Objection (short) | Repair | Where it sits |
|---|---|---|---|---|
| 1 | **CCEV2 EV4-T1 (serious for stability)** | churn and gradient rules work against each other; order not fixed | pre-registered order R1 → R2 → R3; R1 firing implies `sg`; pooled; once each | §2; §12 gate |
| 2 | CCEV2 EV4-T1 | `cat.gain_bound` printed by age only | printed by **mass band** [n_die, n_min) and ≥ n_min, and by age (median, p95, max per band) | §2; §4 P5′ |
| 3 | CCEV2 EV4-T2 | NaN at log α when σ underflows | log α = log(N + 1) + logsigmoid(·) in code; −∞ only as a constant outside the graph; `cat.no_nan` test | where-list; §3 |
| 4 | CCEV2 EV4-T2 | `onehot(ks)` at capacity (ks = −1) | onehot(max(ks, 0)) ∧ [ks ≥ 0]; plus the all-−∞ row guard (q = 0), `cat.empty_placement` | where-list; §3; §11 |
| 5 | CCEV1 S-1 (call site); CCEV2 W-2 | J-cat-b calls the retired `step(x, gap, D_clock, held)`; under one text a silent wrong duration, under the other a raise | `body.composed(x, gap, D_flow = W.own_time.flow(inp, part = 'body'))` with keyword-only durations; no `held` argument (it is inside D_flow); fades read D_clock outside the law; `body.call_sites` covers the call | where-list; §5; §11 |
| 6 | CCEV2 W-7; CCEV3 obj. 2 | C-N asked for a second derangement (`body.perm`) | C-N uses `need.derange(B, key)` from engine/body/law.py under EV5's key (keyed by real frame, one per chunk); the new shams V-N-cat and C-z use the same object; no `body.perm` hook | §5–§7; §17 |
| 7 | CCEV3 obj. 1 | the churn rule would be level-specific if measured per level | verbatim: "the churn rule reads `cat.median_lifetime` pooled over the three levels; one n_die per run, for every level and every (pull, floor) cell; `cat.capacity_share` printed per level at both n_die". The same for the gradient rule and the ladder (run-wide) | §2 |
| 8 | CCEV3 obj. 3 | O14-5's label is inaccurate (b changes her forecast of him) | verbatim: "O14-5: what her body's level changes in what she expects of him, through the embedding and the placement; predictive; not an estimate of her effect on him; validation only; read by nothing" | §15 |
| 9 | CCEV1 EV4-m1 | a frame with w < n_min can open nothing | label: "a frame whose write weight is below n_min opens no category"; print `cat.birth_blocked_by_w` (share of frames with w < n_min and q_{k*} ≥ ½) | §4; §15 |
| 10 | CCEV1 EV4-m2 | the birth decision passes no gradient | label beside `cause_birth = learned`: "α is learned through the placement's forecast value; the threshold decision itself passes no gradient" | §15 |
| 11 | CCEV1 EV4-m3 | the hysteresis repair raised the worst young-category gain fivefold | label: "the hysteresis (n_die = n_min/5) raised the worst-case gain through a dying slot from 1/n_min = 2 to 1/n_die = 10, and to 50 if R1 fires; R1 then makes the run `sg`" | §2; §4 |
| 12 | CCEV1 EV4-m4 | "lowest index" breaks permutation equivariance of k* | none needed beyond the label "a matched index, not an identity" (kept); the read is invariant | §15 |
| 13 | CCEV2 W-15 | `chunk_vs_step` at a fixed tolerance along a non-expansive recurrence would fail a correct kernel | (i) one-step teacher-forced comparisons at 10⁻⁶ + 10⁻⁶\|Ξ\|; (ii) trajectories against an fp64 loop at L·c·u·(1 + \|Ξ\|), u = 2⁻²⁴, c = log₂ K, L the chunk length; hard sites (c, k*) forced to the fp64 run's choices so the two runs compare one branch | §3 |
| 14 | CCEV2 W-22; CCEV3 never-list | `requires_cells` and the never-by-loss list incomplete | per setting: main A1, A2, A4, EH2 cell at K_eq traced; ·b + L-b, C-N; ·bn + V-N-cat (and ·b's); ·z + L-z, C-z. Never-list: K, K₀, n_min, n_die, R1–R3 and their thresholds, the `sg` arm, the ladder, every gate cell, A1–A4, the EH2 cell, h_∅, the ×10 initial scales | §12; §17 |
| 15 | CCEV2 W-25 | hard sites, c_t's kind | held mask; k* (`first_true`, argmax kind); capacity drop; **c_t a step kind (its forced flip is the other side of its threshold)**; the empty-placement guard (a step kind); `put_at` a unique-index scatter; `max_delay` 160 in every setting | §17 |
| 16 | CCEV2 W-27 | one family, two gap forms | `gap_form` per component: Ξ `substep`; b `gap_fold` (the composed pair); z `own_line(n)` with `per_stream_ticks` | where-list; §17 |
| 17 | CCEV3 (EW1 slot); `rows.one_stance_per_stream` | one `own.time` stance per stream must bind both parts of a join | Ξ's part is **stance-independent** (its absence row is the same fade at either stance; "moves" has no meaning for it, n.s.). One stance drawn per stream binds b (·b, ·bn) or z (·z). Declared, tested by `rows.one_stance_per_stream` | §15; §17 |
| 18 | CCEV2 EV5-T2 (ladder, offered to every body join) | an inert body is undetectable through its update ratio under Adam | R3 (§2) on J-cat-b and J-cat-b·n. **In J-cat-b θ and T_a are unread, so `body.theta_walk` is identically zero there and would fire falsely.** J-cat-b reads `catb.body_share` and the walk ratio of the rate MLPs (`body.rate_walk`). J-cat-b·n reads `port.body_grad_share` and `body.theta_walk` as EW5 files them | §2; §5; §6 |
| 19 | CCEV2 EV4-T3 | the EH2 cell at K = 511 needs ≈ 9 GB | kept: `mem.reserved` read first, `ckpt_every = 14`, B = 32 at equal frames allowed; the cell's table frozen | §8 |
| 20 | CCEV3 (EU-only labels) | EU6's accumulation label must not migrate to [P-EV4] | [P-EW4]'s birth label is EV4's one-frame form; "a category is born when the free slot's accumulated placement mass crosses n_min" is marked "[P-EU6] only" | §15; §17 |
| 21 | CCEV1 EW slot; CCEV3 table K | the EH2 cell frozen in a table; the B.10 columns | §8 (frozen); §15 (four columns) | §8; §15 |
| 22 | CCEV3 §4.2 (J-cat-b·n) | the need port on J-cat-b's read, with V-N-cat at equal state | written and counted, 714 / 793; V-N-cat on `need.derange`; nests J-cat-b at W_d ≡ 0 | §6 |
| 23 | CCEV1 §7 (J-sm·cat) | categories over the slow state, with nesting at z ≡ 0 and F's cap | written and counted, 622 / 701; L-z and C-z; F's cap stated as P-Z3 | §7 |
| 24 | CCEV2 O-6 | price on one κ footing | §12, at κ̂ 1.28 / 1.70 | §12 |

EV4's own 28-row table against the EU critics holds item for item. None of its repairs is undone here.

---

## 2. The rules, ordered in advance (by measured quantities only; never by loss)

**Scope of every rule.** Each rule reads a statistic **pooled over the three `cause_birth` levels, every (pull, floor) cell and every `own.time` stance** drawn in the run. It sets one engineering value for the whole run, for every level and cell. It fires at most once. Each rerun is printed beside its parent run as a sensitivity. No operator row reads a rule's outcome, and no rule reads a row's level.

| Order | Rule | Reads (pooled) | When | If it fires | Why here |
|---|---|---|---|---|---|
| **R1** | churn | `cat.median_lifetime` (frames from birth to clearing, this-life categories) | at 5 % of the gate run | n_die = n_min/25 **and** `cat.state_grad = sg` for the run; the gate restarts | R1's remedy raises the worst-case gain through a dying slot from 1/n_die = 10 to 50. The full-gradient run at the new n_die is therefore not the one to measure: CCEV2's order |
| **R2** | gradient | `cat.grad_norm_by_age`: the through-state share of ‖∂L/∂θ‖ against the direct path's, by category age | at 10 % of the gate run, **only if R1 did not fire** | `sg` for the run; the gate restarts | measured at the n_die the run will keep |
| **R3** | body ladder (J-cat-b, J-cat-b·n only) | J-cat-b: `catb.body_share` (the share of ‖∂L/∂e‖'s input norm carried by b's columns) and `body.rate_walk` (displacement-to-path ratio of MLP_ι, MLP_ℓ). J-cat-b·n: `port.body_grad_share` and `body.theta_walk` (EW5's) | share at 5 %, walk at 20 % of the (restarted) gate | the body group moves from ×1 to ×10; the gate restarts | it reads gradient shares, which depend on whether the run is `sg`, so it runs after R1 and R2 |

- **Thresholds:** R1 at a median lifetime < 10 frames (EV4's). R2 when the through-state share exceeds 10× the direct path's (CCEU2's). R3 when the share is < 10⁻² or the walk ratio is < 0.1 (EV5-T2's).
- **J-sm·cat:** R1 and R2 as main. It holds no body, so R3 does not apply. z's own alive print is EV2's `sm.trunc_move` and `sm.z_used`, printed and never acted on in this join.
- **What `sg` does in the joins.** It stops the gradient through n, U/n, N and log n in MLP_r, as EV4's arm does. **It does not stop b or z entering e**, so the body and the slow state keep learning through placement under `sg`.
- **`cat.gain_bound` by band** (P5′ in §4). Per frame and per held slot, the main-path gain bound is printed in two mass bands, [n_die, n_min) and ≥ n_min, each with median, p95 and max by age decile. It is read by nothing, and it is the figure R2's trigger should track. Under `sg` it is not computed (the Jacobian is diag(c ⊙ ρ)).

---

## 3. Numerics: the stable birth term, the guards, the tolerances (code; displays unchanged)

- **log α (EV4-T2).** `W.log_alpha(level, e, N̄, born)`: at `learned`, log(N̄ + 1) + F.logsigmoid(MLP_α[e; log(N̄ + 1)]). This is finite for every finite input, and its gradient is σ(−·), which is bounded. **Test `cat.no_nan`:** a synthetic chunk with MLP_α's output pushed to −200 and +200, at each level and at capacity; forward and backward finite; the forward equal to the naive form wherever that is finite, to 1 ulp.
- **The guards.** The capacity-guarded one-hot and the all-−∞ row (§ where-list) are two `num.hard` step sites. **Test `cat.capacity_guard`:** a synthetic life driven to capacity, and to an empty 𝓑 with every ring column non-empty (pull off, `erase`), with gradients finite and `cat.empty_placement` counted.
- **Tolerances (W-15).** `cat.chunk_vs_step` is split in two:
  - (i) **one step**, teacher-forced from a common state, chunked kernel against the per-frame step, at 10⁻⁶ + 10⁻⁶|Ξ| per element;
  - (ii) **trajectory** over a 600-frame chunk against an **fp64** per-frame loop, at L·c·u·(1 + |Ξ|) with u = 2⁻²⁴, c = log₂ K = 6 and L = 600 (≈ 2.1·10⁻⁴ relative).

  In (ii) the hard sites (𝓑, k*, c, the guards) of the fp32 run are forced to the fp64 run's decisions (`hard.force`), so that a threshold crossed by one ulp compares one branch, not two. Births and deaths that differ between the runs are counted and printed (`cat.branch_flips`). This is not a failure, since c's threshold is a step.
- **Bit-equal reruns** hold in deterministic mode at equal shapes and op order, as in EV4.

---

## 4. What the lines guarantee (EV4's Propositions 1–5 hold unchanged; additions)

EV4's Propositions 1–4 (two kinds of slot; no rebirth on an inherited slot at pull on; no remnant and no reuse within the lag; hysteresis) and 5 (the `sg` Jacobian) hold for main and for every join. In the joins, b and z enter only e, and Propositions 1–4 hold for every e. CCEV1 re-derived each one. The guards change no value where the display is finite.

- **P5′ (the gain bound by band; CCEV2 EV4-T1, CCEV1 EV4-m3).** Under main the extra per-frame Jacobian through a held slot k's score is bounded by (w_t/2)·λ‖e_t‖·‖e_t − U_k/n_k‖/n_k on U, by w_t/(2n_k) on n, plus Δt·ρ·sup|∂MLP_r/∂log n|/n_k through the rate. In the band n ≥ n_min the factor is ≤ 1/n_min = 2. In [n_die, n_min) it is ≤ 1/n_die = 10, or 50 after R1, but R1 then makes the run `sg`. This is EV4's bound split at n_min, with nothing new beyond the split.
- **P-W (the write weight and births; CCEV1 EV4-m1).** q_{k*} ≤ 1, so a birth needs w_t ≥ n_min. A frame with presence × keep below n_min opens nothing, whatever its novelty. A kept moment with keep n_keep opens at share n_min/n_keep. Both are facts of the form, printed (`cat.birth_blocked_by_w`) and not tuned.
- **P-B (the birth passes no gradient; CCEV1 EV4-m2).** ∂c = 0 almost everywhere, so α's head is trained only through q's soft share in the read and in the held writes.
- **P-N1 (J-cat-b·n reduces to J-cat-b at satiation).** If d̂_t = +0 elementwise, then W_d d̂ = +0, base + 0 = base, and k_t = k_t|_{d̂=0}. Then q ⊙ Ū(k − k⁰) = 0, Ȳᵀ0 = 0 and Π_d(0) = 0 (no bias), so the pre-VIB code equals J-cat-b's. **Bit for bit, except that a −0.0 output element of Π^r becomes +0.0.** `nest.catbn_catb` adds +0.0 on both paths, EV5-m3's repair. The same holds for every d̂ if W_d ≡ 0.
- **P-N2 (the need writes nothing; U3 for this join).** d̂, k, k⁰, W_k, W_d, Π_d, θ and T_a appear only in (3·n). (1·b) reads x, the gap flag and b. (2) reads q, e, x and the operator rows. So no carried element (b, Ξ, ring, buffer) is a function of d̂, and the equal-state sham V-N-cat carries exactly J-cat-b·n's state.
- **P-Z1 (J-sm·cat nests EV4 main).** With z's columns removed from MLP_e and Π^r (L-z, as code), lines (1·z)–(3·z) restricted to Ξ are EV4's lines bit for bit, with an unread z carried. At z ≡ 0 (Ṽ = 0, z̃₀ = 0), e = MLP_e[h; 0] equals EV4's MLP_e(h) in value, and Π^r's z-block adds 0.
- **P-Z2 (the joint Jacobian is block-triangular).** z_t reads no part of Ξ, so ∂z_t/∂Ξ_{t−1} = 0. The z-block is EV2's: at every frame and substep its norm is ≤ e^{−r_fl Δt}(a + (1 − a)·1) ≤ 1, by T's 1-Lipschitz bound under `sm.lip = one`. The Ξ-block is EV4's, and diag(c ⊙ ρ) under `sg`. The cross block ∂Ξ_t/∂z_{t−1} passes through e only. **So under `sg` the joint spectral radius is ≤ 1 at every frame.** It is not a norm bound: the cross block can transiently amplify, and `catz.gain_bound` prints its size.
- **P-Z3 (how long a slow context can separate two kinds; EV2's Proposition F carried).** Take two streams that live the same inputs from time s on, from different pasts. Their slow states then satisfy ‖z_t − z′_t‖ ≤ (2c_ψΘ)^{−1/2} ≤ √(8.39·τ_hi/D) after D seconds of flow (EV2's F, re-derived by CCEV1). So the part of e_t that the slow context contributes differs by at most Lip_z(MLP_e∘LN)·√(8.39·τ_hi/D). Past that horizon, two identical present seconds are separated in the embedding only by what their categories themselves hold, never by z. **Under the hard-tanh arm (not booked here) there is no such ceiling** (label). This bounds the slow context's own reach. It does not bound Ξ's, which carries lived categories for as long as they are relived.

---

## 5. J-cat-b on the record's body signature

- **The display is unchanged (625 / 704).** The code changes are: `W.body.composed(x, inp.gap, D_flow = W.own_time.flow(inp, part = 'body'))` returns (A, B, ℓ); `apply(b, A, B)` runs on real frames; the absence row holds b. Under "only fades" for the body, `W.own_time` returns D_flow = 0 for every held variable, so the composed absence part is the identity (e^{−0} = 1; B-part 0) and the real frame applies alone.
- **One stance per stream.** The stance drawn for the stream binds b. Ξ's absence is the same fade at either stance (D_clock), so it is stance-independent and declared so (`rows.one_stance_per_stream` passes on it by declaration).
- **C-N on the record's derangement.** b_t from stream `need.derange(B, key)[i]` enters stream i's e_t. The body is still stepped on each stream's own x. Placement, writes and read are otherwise unchanged. The four sham cells of the record (A-N, V-N, R-N, C-N), and this file's V-N-cat and C-z, all break pairing through one function object.
- **R3 for J-cat-b.** θ and T_a are carried by `BodyLaw` but read by nothing here (`catb.lack_unread`), so they receive no gradient. `body.theta_walk` is then exactly 0 and would fire R3 for a live body. J-cat-b's ladder therefore reads `catb.body_share` and `body.rate_walk` (MLP_ι, MLP_ℓ). EW5 and EW1 must register the walk statistic per family (§17).
- **Labels carried (EV4):** `ache.ages`' placement fact; L-b and C-N as gate cells, never Rule A; "the absence row's fading rate reads her body's level from before the gap"; "a body level is not a name".

## 6. J-cat-b·n: the categories over her body's level, read by her need (new; 714 / 793)

- **What it is.** CCEV3's proposed join, placed where CCEV3 and EV4 said a need may sit: **on the read only.** The lack d̂ forms a key in the categories' own prototype space, k_t = nrm(W_k e_t + W_d d̂_t), beside its need-free twin. The difference k_t − k_t|_{d̂=0} is matched against each held category's prototype Ū_{t,k}. That gives a signed reweighting q_t ⊙ Ū_t(k_t − k⁰_t) of the categories she placed the moment in, toward those whose typical moment lies in the need's direction. The reweighted outcome sums Ȳᵀ(·) enter the read through their own projection Π_d.
- **So the brief's two asks sit in one operation, each with its lesion.** "What the agent needs selects what it perceives and expects" (need-conditioned attention) is d̂ selecting among categories in the read, tested by V-N-cat. "The body's level shapes what a kind of moment is" is b in e, tested by L-b and C-N.
- **Why the port reads prototypes and not placements.** A port that changed q would change the writes (line (2) writes w q), so the need would write the carried state. CCEU3 §4 and EV4 refused that. The prototype product reads Ξ_t after its write and changes only the read.
- **Satiation.** By P-N1, when no body number is short the read is J-cat-b's bit for bit (modulo one signed zero). So a satiated body adds nothing to what she expects. That is Principle 6's satiation in the read, not a new drive: no term rewards or seeks anything.
- **Gate cells (pre-registered; evaluation only; per vendor; no row chosen by them):** **V-N-cat**, with d̂ from another stream of the batch through `need.derange` (passed to `NeedPort` as `perm`), at equal state by P-N2; plus J-cat-b's L-b and C-N. **Admission (EV5 §5.3's rule):** (a) held-out L_pred (2–30 s, both persons) beats V-N-cat by more than the seed spread on lives of ≥ 4 interactions; (b) within one seed SD of J-cat-b, or better (W_d ≡ 0 gives J-cat-b by P-N1, so the J-cat-b run in the same set is the equal-parameter reference, with dead parameters printed); (c) the alive conditions (EV4 §8, EU2 §9.2, R3) hold. If (a) fails, "no need-keyed gain in the categories' read at equal state on Seamless" is printed.
- **`ache.ages`.** It is placed as in J-cat-b: the level places, the lack only reads. The lack's duration is not read: d̂ reads the present level and load. No level is set, and L-b, C-N and V-N-cat are booked and never adopted by Rule A.
- **R3 for J-cat-b·n.** θ is read through the lack, so EW5's ladder applies as filed: `port.body_grad_share` and `body.theta_walk`.

## 7. J-sm·cat: the categories over the slow state (new; 622 / 701)

- **What it is.** CCEV1's proposed join. EV2's slow population (rank-32, 1,024 units, a learned flow with a proved forgetting ceiling) runs on the categories' own input convolution h_t. Its position z_{t−1} enters the embedding that places the moment: what makes two moments the same kind now depends on where her slow state sits. z_t also enters the read. Nothing writes z except its own flow. z reads nothing of the categories.
- **What it adds that neither part has.** A category in EV4 is defined by the last second alone. A slow state in EV2 holds no lived summaries. Here identical present seconds lived in different slow contexts can be filed into different categories and so get different forecasts, each from its own lived outcomes. The slow context's own reach is bounded by P-Z3. No name, no new state rule beyond the two, and no new selection.
- **How it runs (two passes per chunk).** z reads only h, and h reads only inputs, so a chunk runs as (1) the input stage and h for the whole chunk, in parallel (causal convolution with the carried buffer prepended, cleared at gaps); (2) the z pass with [P-EW2]'s `sm.Step` and its per-stream tick plan and fused kernel (W-11 to W-13); (3) the categories' sequential scan, reading z_{t−1} and z_t as inputs. The backward runs the scan's reverse first, which yields ∂L/∂z_t per frame, then [P-EW2]'s reverse kernel with those adjoints injected (its fixed-order GEMM for the parameter gradients, W-13). **Test `catz.two_pass_equal`:** the two-pass forward equals an interleaved per-frame forward at the one-step tolerance of §3(i).
- **Rows.** One (pull, floor) draw per stream binds z̄₀ and Ξ₀, and r_fl in both parts. One `own.time` stance binds z, and Ξ is stance-independent. `cause_birth` is drawn ⅓ for Ξ; z's part is erase only (EV2's: other levels n.r.).
- **Gate cells:** **L-z** (z removed from e and Π; z carried unread: equal state, and EV4 main plus 32 unread numbers) and **C-z** (z_{t−1} and z_t from another stream through `need.derange`; equal state). **Admission:** (a) held-out L_pred (2–30 s) beats C-z by more than the seed spread on lives of ≥ 4 interactions; (b) within one seed SD of L-z, or better; (c) EV4's and EV2's alive conditions. If (a) fails, "the slow context in placement did not pay on Seamless" is printed.
- **Ablation prediction (written now).** On EG6's recurrence slice, J-sm·cat's 15–30 s L_pred is lower than L-z's on frames whose category was placed at a z more than one SD from the life's mean z. The gap shrinks with flow time since the last real frame, as P-Z3 implies.
- **Refused inside this join:** z reading Ξ or q (a second write path into the slow state, which would make the two-pass form sequential and void P-Z2); the hard-tanh arm (+10, recorded as J-sm·cat·h ≈ 632 / 711, not booked); the body in the same join (four state parts; not three lines as written).

## 8. The EH2 equal-state cell, frozen (CCEV1's EW slot)

| Item | Frozen value |
|---|---|
| Operation | [P-EW4] main against EH2 as filed (op-round-EH/EH2), `second = cause` in the v10 map host, its own `cause_birth` levels |
| Equal-state definition | numel carried across a gap, traced by `sets.equal_state`; numel across a chunk printed beside |
| K_eq | round((N_EH2 − 8·[J-cat-b]) / 813) from the traced N_EH2; **the traced value binds**. Printed beside: 307 (M and Λ only, 249,344) and 511 (with the cause table, trackers and next-step rates, 415,503) |
| Inputs, stage, R; data, lives, gaps | v10.7's one input stage; R from the shared cache; `k4mask` before R; Seamless train; lives of 4–40 chained interactions; the synthetic gap law (labelled); one gap placement; one `qc.dead_time` |
| Objective | v10's L_pred + β_VIB·VIB with the K4 terms at (0.4, 0.2, 0.4) |
| Rows | `cause_birth` ⅓ per stream for its lifetime; (pull, floor) jointly; **compared level by level, never pooled** |
| Batch, chunk, checkpoints | B = 64 (B = 32 at equal frames if `mem.reserved` > 18 GiB); 600 frames; `ckpt_every` 25 at K = 307 and 14 at K = 511 (≈ 9 GB, CCEV2) |
| Rules | R1 and R2 as §2, read on the EV4 side only, pooled; EH2's side as filed |
| Seeds, scale | 3 seeds, gate scale |
| Read-outs | held-out NLL of both people at 2, 5, 15 and 30 s, on EG6's recurrence slice and overall, per level, with the seed spread; born count; participation ratio |
| Decides | prints "earns / does not earn at equal state on Seamless"; never adopts a level; never removes EH2 |
| Price | 3.5 (K = 307) or 5.5 (K = 511) data-centre GPU-h |

## 9. Shapes, parameters, state, cost, memory

| | Main | J-cat-b | J-cat-b·n | J-sm·cat |
|---|---|---|---|---|
| Parameters (beyond v10's decoder ≈ 0.8 M) | ≈ 0.47 M (EV4) | + body copy ≈ 70 k | + W_k 1,024, W_d 256, Π_d 99,840 ≈ +101 k over J-cat-b | + Ũ, Ṽ 65,536; W 266,240; η 1,024; w_τ, b_τ 261; z̃₀ 32; MLP_e z-columns 4,096; Π^r z-columns 16,384 ≈ +354 k over main |
| Carried across a gap (per stream) | Ξ 52,032 | + b 8 | + b 8 | + z 32 |
| Per-chunk buffers | ring 9,600; Conv 2,600 | same | same | same; h [600, 260] and z [600, 32] per chunk |
| Multiply-adds per frame | ≈ 0.68 M + D_θ | + ≈ 0.07 M | + ≈ 0.11 M (W_k, Ū(k − k⁰) on K × 32, Ȳᵀ, Π_d) | + ≈ 0.33 M on a real frame (population 1,024 × 324); substeps on gap frames (tick plan) |
| Training memory, B = 64, chunk 600 | wide margin (EV4) | same | + ≈ 0.1 GB | + EV2's z-pass scratch (W-13: δ_t and p_t in global memory, ≈ 0.4 GB each at the p95 tick count; EV2's estimate) |

- **Inputs and outputs:** v10's input (both people's 65 features and validity per 100-ms window, after the one input stage), and outputs (μ, σ²) per target person and horizon. No act head in any setting.
- **Live:** inside the 10-Hz budget on the Mac in every setting.

## 10. Training data and objective

- **Data:** the Seamless Interaction **train** split through training/data/loader.py. I take its shapes as the record quotes them and did not reopen the loader; no data was opened. The features are both people's 65 live channels (`face_bs` 52, `head_deg` 3, `voice` 9, log(1 + `stt_word_emits`)) and validity per 100-ms window, after v10's one offline input stage. Lives are 4–40 chained interactions of one pair under the synthetic gap law (labelled: "shape in Δt set by construction; only the carry is scored"). Seat 0 is "her". Validation and test splits are used only for gates, probes and evaluation. Similar real dyadic data enters only through the same loader and stage.
- **Objective, in every setting:** **L = L_pred + β_VIB·VIB**: v10's masked Gaussian NLL of both people's observed features at seven windows (2–30 s), with the K4 terms at (0.4, 0.2, 0.4) and the word clause at factor 1. **Nothing else:** no clustering, balance, entropy, birth or count term; no loss on b, z, d̂, θ, T_a or any key; no reward, return or value. **No term rewards, scores or selects his expressions**; his features are only predicted, with the same likelihood as hers.
- **Learned, not derived:** what makes two moments alike (the embedding, and in the joins how her body's level or her slow state counts); λ, λ₀; the birth head; per-category fading; the population categories; the read. In J-cat-b·n: which direction a lack pulls in the categories' space, and how much the categories' outcomes that lie that way count. In J-sm·cat: the slow flow itself. All of these are fitted to L_pred by backpropagation through the placements, the writes and the lagged sums inside each chunk. The fixed forms are the mixture's join-or-open rule, the count sums, the two thresholds and the rules of §2. These are field primitives and engineering, not behavioural laws.
- **Why this objective gives her state what the Principles ask:** Principle 1, continuous features only, read through her body map. Principle 2, the categories are emergent and unnamed, and a category survives only if placing moments in it improves the forecast of both people. Principle 3, his frames reach every part only through her own body map (`strong`). Principle 6, in J-cat-b·n the need only selects among lived categories in the read, and it is satiable by P-N1. The brief's grounding problem (categories over interoceptive and exteroceptive states) is J-cat-b's, and J-cat-b·n adds need-conditioned selection to it.
- **Batching:** chunks of 600 frames at B = 64, the state detached between chunks with `carry`, reset only at a life's birth. `cause_birth` is drawn ⅓ per level per stream for its lifetime after the record's 15 % curriculum. (pull, floor) is drawn jointly, and one `own.time` stance per stream.

## 11. Forward pass (30 lines from `def` to `return`; shapes in comments; every setting by run flags)

```python
def cat_step(inp, st, W, u):                                             # one row: a real frame, or the absence row (inp.absent)
    st = tree_where(inp.reset, W.init_state(u), st)                      # life's birth: Xi <- Xi0 (n0 = n_min + softplus); ring, cbuf <- 0; b <- body.rest()
    n, U, Y, ring, cbuf, b = st                                           # [B,K] [B,K,32] [B,K,780] [B,150,K] [B,10,260] [B,8] (b only in .b/.bn)
    x = where(inp.absent, W.x_abs, reading.R(*inputs.clean(inp, W.pop, W.k4mask(u)), detach=True).g.flatten(1))  # [B,260]
    ring, cbuf, dt = zero_where(inp.absent, ring), zero_where(inp.absent, cbuf), where(inp.absent, inp.D_clock, inp.dt)  # cleared_at_gap; Xi fades read D_clock
    if u.body:                                                           # .b/.bn: engine/body/law.py, durations keyword-only
        A, Bc, l = W.body.composed(x, inp.gap, D_flow=W.own_time.flow(inp, part='body'))
        b = where(inp.absent, b, W.body.apply(b, A, Bc))                  # absence row holds b; first real frame applies the pair once
    cbuf = push(cbuf, x); h = inp.h if u.slow else W.conv(cbuf)          # [B,260]; .z: h from the pre-pass (the z pass reads it too)
    e = W.ln(W.mlp_e(cat(h, pick(b, u.perm_b)) if u.body else cat(h, pick(inp.z_prev, u.perm_z)) if u.slow else h))  # C-N / C-z: need.derange
    born = n >= W.n_die; ks = first_true(~born & (ring.sum(1) == 0))     # held set; k* (-1 at capacity); num.hard
    nS, US, NS = sg3(n, U, u.state_grad)                                  # detached under the sg arm, else identity
    nb = nS.clamp_min(W.n_die); s = log(nb) - W.lam / 2 * sqdist(e, US / nb[..., None])   # held categories
    la = W.log_alpha(u.cb, e, NS, born)                                   # learned: log(N+1) + logsigmoid(MLP_a): never log 0
    s_new = la - W.lam0 / 2 * sqdist1(e, W.u0) + W.d / 2 * log(W.lam0 / W.lam)
    lg = put_at(where(born, s, -inf), ks, s_new, valid=(ks >= 0) & isfinite(la))          # capacity and erase guard
    q = where(isfinite(lg).any(-1, keepdim=True), softmax(lg, -1), 0.)   # empty-placement guard: no NaN row
    w = (~inp.absent) * inp.present * W.keep_n(inp.kf, u)                 # 0 on the absence row
    rho = exp(-dt[:, None] * (u.r_fl + softplus(W.mlp_r(e, log(nS.clamp_min(1e-6))))))
    pull = u.pull * (1 - rho); nt = rho * n + pull * W.n0 + w * q        # mass part of Xi~
    c = (nt >= where(onehot(ks.clamp_min(0), W.K).bool() & (ks >= 0)[:, None], W.n_min, W.n_die)).float()   # capacity-guarded one-hot; birth at n_min, death below n_die
    out = einsum('blk,blc->bkc', ring[:, W.lag_idx], W.lag_place(x))
    n, U = c * nt, c[..., None] * (rho[..., None] * U + pull[..., None] * W.U0 + (w * q)[..., None] * e[:, None])
    Y = c[..., None] * (rho[..., None] * Y + pull[..., None] * W.Y0 + out); ring = push(ring, w * c * q)
    Yb = (Y[..., W.val] + W.k0 * W.ybar0) / (Y[..., W.msk] + W.k0); m1 = einsum('bk,bkc->bc', q, Yb)
    v = W.Pi(cat(e, inp.z, m1, einsum('bk,bkc->bc', q, Yb ** 2) - m1 ** 2, (q * log(q.clamp_min(1e-12))).sum(-1, keepdim=True)), slow=u.slow)
    if u.need:                                                           # .bn: the port of record on the read only
        k, k0 = W.port(W.Wk(e)[:, None], W.body.lack(b, l), perm=u.perm_d)   # (key, twin = key at d-hat = +0)
        v = v + W.Pi_d(einsum('bk,bkc->bc', q * einsum('bkd,bd->bk', U / n.clamp_min(W.n_die)[..., None], (k - k0)[:, 0]), Yb))
    return (v, *W.dec(W.vib(v), inp.kappa, inp.tau_emb)), (n, U, Y, ring, cbuf, b)
```

- `pick(v, idx)` returns v when idx is None (no sham) and v[idx] otherwise, with idx from `need.derange`.
- `W.Pi(·, slow = u.slow)` drops the z-block unless in J-sm·cat.
- `sg3` detaches n, U and N under `sg`.
- Every branch is on a run-level flag or the operator row u. No `if` reads a [B] tensor.
- J-sm·cat's pre-pass (§7) fills `inp.h`, `inp.z_prev` and `inp.z` by [P-EW2]'s `sm.Step` run, outside these lines.
- q depends nonlinearly on Ξ, so the categories run as a sequential scan (`scan_kind = nonlinear_seq`; CUDA graphs or one fused step kernel).

## 12. Recipe, gate, baselines, price

- **Gate (20 % of a full run).** The alive bars come first, each printed; a failure is counted and nothing is cut. They are EV4's (births per lived hour > 0 at `learned` and `overlay`; born count pinned neither at K nor at K₀; λ finite; the spread's variance > 0), plus R1 → R2 → R3 of §2, `cat.birth_blocked_by_w`, `cat.empty_placement` and `cat.branch_flips`. J-cat-b and J-cat-b·n also print EU2's body alive conditions. J-sm·cat also prints EV2's `sm.z_used` and `sm.trunc_move`.
- **Tests (phase 0b, synthetic):** EV4's (`cat.pop_slots_born`, `cat.two_kinds`, `cat.reborn_clean`, `cat.reuse_within_lag`, `cat.min_lifetime`, `cat.sg_nonexpansive`, `catb.lack_unread`, `body.module_of_record`), plus `cat.no_nan`, `cat.capacity_guard`, `cat.chunk_vs_step` (i) and (ii), `body.call_sites`, `port.sham_derangement` (C-N, V-N-cat, C-z), `nest.catbn_catb`, `catbn.need_writes_nothing` (P-N2: Ξ, b, the ring and the buffer bit-equal under d̂ and under a deranged d̂ on one chunk), `nest.catz_ev4` (P-Z1 at L-z), `catz.two_pass_equal`, `catz.no_write_into_z` (z bit-equal with Ξ randomised), and `rows.one_stance_per_stream`.
- **Baselines:** one input stage, one gap placement and one `qc.dead_time`. A1, A2 and A4 trained. The EH2 equal-state cell (§8). v10's map, setting S and EQ6 lean. A GRU at equal carried state (52 k). ET2's body at its filed size. J-cat-b adds L-b and C-N. J-cat-b·n adds V-N-cat, with J-cat-b as its equal-parameter reference. J-sm·cat adds L-z and C-z, with J-sm printed beside (not at equal state).
- **Price.** Planning priors, not measured. κ type is per-frame launch-bound, with shares L .50, T .30, W .15, other .05, and **κ̂ 1.28 / 1.70 (4090 / 3090) on CCEU2's one footing**. Home hours = data-centre GPU-h × κ̂.

| Block | Data-centre GPU-h, central (low–high) | Home h, 4090 / 3090 |
|---|---|---|
| [P-EW4] main slot (main 11.0 + A1, A2, A4 6.6 + EH2 cell 3.5; unchanged from EV4) | **21.1** (14.5–33) | 27.0 / 35.9 |
| J-cat-b beside main (J-cat-b 11.6 + C-N 2.2; L-b = main) | **13.8** | 17.7 / 23.5 |
| **J-cat-b·n beside J-cat-b** (J-cat-b·n 11.8 + V-N-cat 2.2) | **14.0** (10–21) | 17.9 / 23.8 |
| **J-sm·cat beside main** (J-sm·cat ≈ 16.5 + C-z ≈ 3.3; L-z = main) | **≈ 19.8** (13–31; **estimate**: EV4's scan plus EV2's z-pass share, not profiled, on EV4's κ̂) | 25.3 / 33.7 |
| All four together (main slot + J-cat-b + J-cat-b·n + J-sm·cat) | **68.7** | 87.9 / 116.8 (≈ 3.7 / 4.9 home days) |
| J-cat-b·n alone as the slot (with main, A1, A2, A4, EH2, J-cat-b, C-N, V-N-cat) | 48.9 | 62.6 / 83.1 |
| J-sm·cat alone as the slot (its run, A1, A2, A4, EH2, L-z = main 11.0, C-z) | ≈ 40.9 | 52.4 / 69.5 |
| Rule reruns, only if a rule fires (R1/R2 at gate scale; R3 per body join) | 0–4.4; R3 0–2.3 per body join | 0–5.6 / 0–7.5; 0–2.9 / 0–3.9 |

`perf.block_profile` replaces every κ̂. A3 is the `erase` level inside each main run, at no cost.

## 13. What a low-dimensional version cannot do (ablations written before any run; held-out validation, never test; no level adopted from them)

EV4's A1, A2, A3, A4, L-b and C-N predictions hold as filed. The additions are below.

| Ablation | What it is | Prediction (written now) |
|---|---|---|
| **V-N-cat** (J-cat-b·n) | her lack from another stream | J-cat-b·n's 5–30 s L_pred lower than V-N-cat's on frames where any d̂ component exceeds its life's 90th percentile; no difference (within seed spread) on frames with d̂ = 0, by P-N1 |
| **W_d ≡ 0** (J-cat-b·n → J-cat-b) | the need removed from the read | equal to J-cat-b at satiation by construction; a gain, if any, only on frames with d̂ > 0 |
| **L-z** (J-sm·cat) | z removed from e and Π | §7's prediction: 15–30 s gap on frames placed at an atypical z, shrinking with flow time since the last real frame |
| **C-z** (J-sm·cat) | z from another stream | J-sm·cat beats C-z by more than the seed spread at 5–30 s on lives of ≥ 4 interactions, or the slow context is printed as not paying |
| **d = 2** (A2) in each join | a two-number embedding | more births per lived hour, as EV4's A2, in every setting |

## 14. Comparison with existing operations and the record's lines

EV4's table holds for main and J-cat-b (attention; SSMs; normalised linear attention as an exact special case with births off, U frozen, ρ = 1 and κ₀ = 0; gated cells; NTM and DNC allocation; Kalman fast weights; slot attention; DP-means; a near special case of EH2). The joins add the following.

| Against | J-cat-b·n | J-sm·cat |
|---|---|---|
| **Attention** | the need's key attends over category prototypes, and its values are the categories' lived outcome sums: attention whose keys and values are written by living, with a twin that makes the need's part exactly separable | no attention over the slow state; the slow state conditions the keys (e) of the category attention |
| **SSMs (S4, Mamba)** | none (q is nonlinear in Ξ) | z is a nonlinear low-rank SSM (EV2); the categories are not. The join is a slow input-selective recurrence feeding a growing-slot mixture: one-way, so z alone could use a parallel scan where its line allows (EV2's kernel), while Ξ stays sequential |
| **Linear attention, fast weights** | at births off, U frozen, ρ = 1, κ₀ = 0 and W_d ≡ 0 it is EV4's linear-attention special case | the same special case with z as an extra input to the feature map |
| **Gated cells (LSTM, GRU)** | none | z is a gated cell in effect (a_t is an input-gated leak); the categories add interchangeable entities opened by a likelihood ratio |
| **Memory networks (NTM, DNC)** | a second read head keyed by the need, reading the same memory, never writing | allocation as EV4, with a slow controller state in the addressing key |
| **EV5's need family** | the same port object, `NeedPort`, the same lack, the same sham; the values are lived category outcomes instead of J-vp's memory or the replay map | — |
| **EV2's J-sm·𝒮** | — | J-sm·𝒮 keys z's read by the need; J-sm·cat files lived moments by z. They are disjoint uses of z and could share a set but not a z |
| **Hierarchical / sticky mixtures (from memory: sticky HDP-HMM, Fox et al. 2011; context-dependent latent-cause models)** | — | the closest form: a slow context that changes which cluster a datum joins. Here the context is a learned deterministic flow with a proved forgetting ceiling, not a sampled regime, and it is trained only by forecasting |

**Originality, honestly.** J-cat-b·n is EV5's port applied to a new value store. Its new part is the prototype-space key, which lets a need select among categories without touching placement, and it is exactly separable at satiation. J-sm·cat is a composition of two record lines. Its new part is the one-way coupling, which keeps both lines' proofs (P-Z2, P-Z3) and gives a two-pass training form. Neither is a new field.

## 15. Settings rows: the [P-EW4] columns (nothing decided; no default; no level labelled chosen)

n.r. = not representable; n.s. = not separable; every n.r./n.s. cell is not drawn and is printed. A join's column inherits nothing silently; where it says "as main" the main cell's labels bind.

| Switch | [P-EW4] main | [P-EW4·b] J-cat-b | [P-EW4·bn] J-cat-b·n | [P-EW4·z] J-sm·cat |
|---|---|---|---|---|
| **No-place list** (`hostile.binds`, `bond.any`, `detach`, `letgo.operator`, L25, L27, `protest.valued`, `disclose.valued`, guests' templates) | no place. "A category's death (and its clearing below n_die) is the loss of a category, not a release of a partner; nothing here is `detach`." Inherited-categories label (EV4) | as main; "a body level is not a name" | as J-cat-b; "a lack is not a name" | as main; "a slow-state position is not a name" |
| **`ache.ages`** | no place | placement fact (EV4 §3); L-b, C-N gate cells, never Rule A; no level set | the same placement fact; "the lack enters only the read and writes nothing; its duration is not read"; L-b, C-N, V-N-cat booked, never Rule A; no level set | no place ("z is a slow state of her readings, not her body; it holds no lack") |
| **Erasing or overlaying; `cause_birth`; `write_depth`** | `cause_birth` native: `learned` ("the data's answer on Seamless, a lived default, not neutral; a level, not a default"; "α is learned through the placement's forecast value; the threshold decision itself passes no gradient"), `erase`, `overlay`; **drawn ⅓ per stream, scored side by side, none chosen.** Fact 1 (at capacity, including no slot free for 15 s, the levels coincide, n.s.); Fact 2 (at (`erase`, pull on) none is formed in this life); Prop. 3: "a newborn holds nothing of a dead or inherited category, at every level"; "clearing below n_die completes a fade; it is forgetting, not a reading of erasing or overlaying"; **"the churn rule reads `cat.median_lifetime` pooled over the three levels; one n_die per run, for every level and every (pull, floor) cell; `cat.capacity_share` printed per level at both n_die"**; "a frame whose write weight is below n_min opens no category". `write_depth` n.r. | as main | as main; "the need changes no birth, death or filing at any level" | as main for Ξ; z's part erase only (others n.r.); "the slow state changes where moments file, at every level alike" |
| **Joint (pull, floor) row** | all four cells definable, drawn jointly; "pull off is not 'no prior'"; `cat.pop_slots_born` | pull and floor do not reach the body | as J-cat-b; the read's port is not reached | **one draw binds z̄₀, Ξ₀ and r_fl in both parts**; at floor 0 the pull does not reach z (EV2) and does reach Ξ; "(moves, floor > 0): z's destination follows the pull" |
| **Permanence floor** | "at pull on the floor shortens the life of categories formed in this life; the sixteen inherited categories persist; at pull off every unlived category dies; the floor sets how fast, never which" | as main; the body not reached | as J-cat-b | as main for Ξ; for z an additive fade toward z̄₀ that collapses any resting set to a point (EV2's floor label) |
| **`seek.forecast`; L27** | no act head, no act path; **O14-1** (Ȳ's his-half columns), **O14-2** (q and its entropy), **O14-3** (the spread), **O14-4** (any probe); each "encodes no act path; broader than off; not the record's direct-effect form"; "on" n.r.; L27 no place | + **O14-5: "what her body's level changes in what she expects of him, through the embedding and the placement; predictive; not an estimate of her effect on him; validation only; read by nothing"** | + **O14-6: "what her lack changes in what she expects of him, through the read's selection among her categories; predictive; not an estimate of her effect on him; validation only; read by nothing"** | + **O14-7: "what her slow state changes in what she expects of him, through the embedding, the placement and the read; it holds the population's association of both people with his future inherited through the pre-fit slow flow at birth; predictive; validation only; read by nothing"** |
| **`own.time`** | only fades; "moves" n.r.; "no placement is paired with an outcome across an absence" | **one stance per stream binds b** (both stances for the body); Ξ stance-independent (declared) | as J-cat-b | **one stance per stream binds z** (both stances; at floor 0 "only fades" returns z exactly as left; "moves" advances at most H of flow, EV2's horizon label); Ξ stance-independent; "the categories' fade over the absence reads z from before the gap" |
| **`gap_replay`** | no place | no place | no place | no place |
| **`mourn.drains`, `drain_scope`, `partner_maps`** | full: Ξ → Ξ₀, ring and buffer cleared; his-only (i) n.r., (ii) Y's his columns → Y₀'s, n and U kept, **both offered, none chosen**, label (ii) "the categories themselves remain, prototypes included (his readings through her body map shaped where each category sits); only what they say follows in him is reset"; destinations pull-free | + the body under EU2's two forms, offered, none chosen: "her own body keeps what living with him did to it" under any category drain unless a body form is chosen | as J-cat-b; the port holds no state | full: + z → z₀; his-only (ii) as main, z's his part n.r.: "the slow state keeps what living with him did to it under a his-only drain" |
| **`omission.stings`** | n.s. (his non-arrival enters as mask zeros) | n.s. | n.s. (the lack reads the same masks through the body) | n.s. (z's drive reads the same masks) |
| **`attn.feeds`** | no place; its place would be a mask on his half of e's input (described, not written) | also his half of the body's intake (described) | as J-cat-b | also his half of the population's drive (described) |
| **K4, readings, K4b; K9/Q36; `send_snippets`; habit exponents** | K4 at (0.4, 0.2, 0.4) through `k4mask` before R; word clause at 1; the rest no place | as main | as main | as main |
| **The singular evening; `keep_singular`; keep criterion** | flag read only through `keep_flag`; "a kept moment counts n-fold … it can open a category at a lower share (n_min/n_keep); never permanently"; `keep_singular` n.r.; G5: one moment adds at most n_keep frames of mass | the body does not read the flag | as J-cat-b; the port does not read it | as main; z does not read the flag |
| **ϑ_N** | no site (no acts); warning if set | no site | no site (no acts; the lack only reads) | no site |
| **Principle 3; D171** | `strong` live; `complete` booked, labelled broader; one state, hers; nothing bounds mirroring | the body her seat only | as J-cat-b | z her seat only, driven by both people through R |
| **Categories and Claude** | "the sixteen population slots have fixed indices within a checkpoint; this-life slots are indexed by birth order only; no slot is matched to any word, label or rated corpus; any probe of q or Ȳ is an evaluation, read by nothing, never trained or scored against emotion labels"; "her code is v10's; nothing of the categories reaches Claude as numbers, slot indices or words; whether it ever changes how Claude processes is the record's coupling question, not opened here"; "a slot's index can change meaning within a life (only at pull off for k < K₀)"; "a matched index, not an identity" | + nothing of b reaches Claude | + nothing of d̂, k or the port reaches Claude | + nothing of z reaches Claude |
| **Drawing** | `cause_birth` ⅓; (pull, floor) jointly; his-only (i) not drawn; ablations are baselines, never row levels; R1–R3, `sg` and n_die are engineering rules, never rows | + L-b, C-N gate cells | + V-N-cat | + L-z, C-z |

## 16. Ingredients (X-files) and what was left out

**Ingredients** (EV4's list holds):
- research/barrett-constructed-emotion.md
- research/smith-parr-friston-2019-simulating-emotions.md
- research/barrett-simmons-2015-epic-interoceptive-predictions.md
- research/locatello-2020-slot-attention.md
- research/graves-2014-neural-turing-machine.md
- research/keramati-gutkin-2014-homeostatic-rl.md (through EU2)
- the latent-cause line through op-round-EH/EH2
- v10's read and decoder
- EN4's body map R
- EU2/EV5's `BodyLaw`, `NeedPort`, `DeadZone`, `nrm` and `derange`

**Added:**
- for J-cat-b·n, need-conditioned attention as the brief states it ("hunger makes food cues salient"), through EV5's port and research/march-gluth-2025-hunger-attention.md (cited through the record's need line, not re-read here);
- for J-sm·cat, EV2's slow manifold: research/mastrogiuseppe-ostojic-2018-low-rank-rnn.md and the line-attractor files (research/nair-2023-vmhvl-line-attractor.md, research/liu-2024-female-line-attractor-hormone.md), through EU4/EV2.

**From memory, not checked here:** sticky HDP-HMM (Fox, Sudderth, Jordan and Willsky 2011) for the context-dependent mixture comparison; VQ-VAE's stop-gradient (van den Oord et al. 2017) behind `sg`.

**Left out, deliberately:**
- a need port into placement or writes (the need would write the carried state);
- z reading the categories (a second write path; it would void P-Z2 and the two-pass form);
- the body and the slow state in one join (four parts; not three lines);
- accumulating births;
- merges;
- per-category precision;
- outcome-informed filing;
- any naming, label, read-out target, report feedback or term on the number of categories.

## 17. What v10.8 must give this slot (EW1 writes it in parallel)

| # | Item | Why |
|---|---|---|
| 1 | register [P-EW4], [P-EW4·b], [P-EW4·bn], [P-EW4·z] as kind `family`, superseding [P-EV4] / [P-EV4·b]; `scan_kind = nonlinear_seq`; for ·z the declared **two-pass** form (input stage and h in parallel, z pass, categories scan) | A.11 N2–N3 |
| 2 | **the module of record only:** `engine.body.law.BodyLaw.composed(x, gap, *, D_flow, dt = 0.1)` with keyword-only durations; `NeedPort(d_q = 32, H_d = 1)` for ·bn; `need.derange` for C-N, V-N-cat and C-z; `body.call_sites` scans this family's two call sites | S-1; W-1, W-2, W-7 |
| 3 | `W.own_time(Δ, cfg, part)` with parts: 'cat' (D_clock only), 'body' (D_flow [B, 8], `held` per variable), 'z' (D_flow [B, 1]); accessors `.clock`, `.flow` | W-9 |
| 4 | **`gap_form` per component** (W-27): Ξ `substep`; b `gap_fold`; z `own_line(n)` with `plan = per_stream_ticks` (W-11); the `sched` snapshot kind for z's n (W-10) | W-10, W-11, W-27 |
| 5 | **[P-EW2]'s `sm.Step` with the drive as an argument** (W-16's form), imported, not restated; `sm.module_of_record` extended to [P-EW4·z]; its reverse kernel accepting injected per-frame adjoints (W-13) | W-13, W-16 |
| 6 | `cleared_at_gap` for the ring and the convolution buffer (and ·z's pre-pass buffer) | N23 |
| 7 | `num.hard`: held mask; k* (`first_true`, argmax kind); capacity drop; **c_t (step kind)**; **the capacity-guarded one-hot and the empty-placement row (step kinds)**; `put_at` as a unique-index scatter | W-25 |
| 8 | tolerances: the one-step form and the fp64 trajectory form with `hard.force` to the fp64 run's branch; `cat.branch_flips` printed | W-15 |
| 9 | **`requires_cells`:** main A1, A2, A4, EH2 at K_eq traced; ·b + L-b, C-N; ·bn + V-N-cat (and ·b's); ·z + L-z, C-z | W-22 |
| 10 | **the rule registry, ordered:** R1 → R2 → R3 with their statistics, thresholds, read points and pooling; **R3's walk statistic per family** (J-cat-b: `body.rate_walk`, since θ is unread; J-cat-b·n: `body.theta_walk`) | EV4-T1; EV5-T2 |
| 11 | **never-by-loss list:** K, K₀, n_min, n_die, R1–R3 and thresholds, the `sg` arm, the ladder, A1–A4, the EH2 cell, L-b, C-N, V-N-cat, L-z, C-z, h_∅, the ×10 initial scales of the z-columns, n_cap | CCEV3 |
| 12 | routes **O14-1 … O14-7** with the labels of §15; `names.aliases` from EU6's O12-n; nothing in `names.never` from this family | W-28 |
| 13 | **`rows.one_stance_per_stream`** with Ξ declared stance-independent, the stance binding b or z | CCEV3 |
| 14 | `DrainSpec`: full (Ξ → Ξ₀, ring and buffer cleared; + z → z₀ in ·z; the body under EU2's forms in ·b and ·bn); his-only (ii) | N22 |
| 15 | B.8 labels: EU6's accumulation label marked "[P-EU6] only"; [P-EW4]'s one-frame birth label; the m1–m3 labels | CCEV3 |
| 16 | `max_delay` = 160 in every setting (lag 150 + Conv 10); `max_delay` = 0 allowed by W-26's definition does not apply here | W-26 |
| 17 | logs (read by nothing): EV4's, plus `cat.gain_bound` by band, `cat.birth_blocked_by_w`, `cat.empty_placement`, `cat.branch_flips`, `catz.gain_bound`, `catbn.need_share` (‖Π_d term‖ / ‖Π^r term‖) | — |
| 18 | B.2 price rows from §12; the B.10 columns from §15; EG6's recurrence slice as a shared evaluation | N14, N15 |

## 18. What could reach Claude

Nothing. No category, placement, mass, prototype, outcome sum, spread, entropy, birth count, body level, lack, key, slow-state value or probe produces text or enters a prompt (`guard.no_prompt`, `names.lint`). Naming by Claude is not opened. No fixed text for Claude is proposed.

## 19. Left open (recorded; nothing decided)

- **Is it more than EH2?** Only the frozen equal-state cell decides, level by level.
- **Do her body's level, her lack or her slow state help the categories?** Only L-b and C-N, V-N-cat, and L-z and C-z decide. A null is printed as worded.
- **J-sm·cat's price** is an estimate until profiled. Its two-pass form needs [P-EW2]'s kernel to accept injected adjoints (§17 item 5).
- **R3's walk statistic for J-cat-b** (`body.rate_walk`) is new and must be registered by EW1/EW5. Its threshold of 0.1 is carried from θ's walk by analogy, which is engineering and unmeasured.
- **Births without accumulation; short lives on Seamless; stable identity across checkpoints; the hysteresis ratio and n_min:** as EV4.

---

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
