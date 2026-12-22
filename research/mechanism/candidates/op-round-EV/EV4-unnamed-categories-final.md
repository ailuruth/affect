# EV4: the unnamed categories final (no rebirth on an inherited slot, no remnant, births with hysteresis), with J-cat-b on the one body law

Designer EV4, round EV, 2026-12-22, under the operator decision of 2026-12-21. Slot: the EV4 row of op-round-EV/00-brief.md. It deepens EU6 (op-round-EU/EU6-unnamed-categories.md) and reads EU2 (op-round-EU/EU2-need-family-one-body-law.md) for the body law. Written on v10.6's slot interface (EU1 §A.10–A.11) as a `family` slot, hosted as **[P-EV4]** (main) and **[P-EV4·b]** (J-cat-b), with what v10.7 must give stated in §13 (EV1 writes v10.7 in parallel). **Nothing was trained, simulated or opened; no data was read.**

## Count and length, first

- **Equations: three display lines per setting, each one assignment.** Main: (1) categorize, (2) write, (3) read. J-cat-b: (1·b) body and categorize (a tuple, R-S1), (2), (3) unchanged. One arm, `cat.state_grad = sg`, displays its own (1·sg) and (2·sg). **State rules (R-R1): main 1 (Ξ); J-cat-b 2 (b, Ξ).**
- **Counting convention:** CCEB1's as kept through CCEN1's R-N1 and CCEO1's R-O rulings (every function of the input or the state is displayed in the line that uses it; stated MLPs, softmax, LN, a stated convolution, a ring of the line's own output, `sg` and the hard sites registered in `num.hard` are primitives); labels included; tokens from CCEH1's `len.py`, copied unchanged from /tmp/claude-0/EU6/ into /tmp/claude-0/EV4/ (a private count, not evidence). R on EU6's footing: R sym., and R wr. = R sym. + 79 (ER1/EN4 footing). Cross-family comparisons on R sym. (CCET1's ruling). I checked every block for CCEU1's glue artefact (a macro followed by `\,` and a letter): none occurs, so the script's figures and the de-glued figures coincide.

| Setting | Lines (script) | R sym. / R wr. | EU6 parent (same footing) | **Longer or shorter** | State rules |
|---|---|---|---|---|---|
| **[P-EV4] main** | 199 / **165** / 103 | **467 / 546** | 199 / 107 / 103 = 409 / 488 | **longer by 58 (+14.2 % / +11.9 %)**, all in line (2) | 1 |
| arm `cat.state_grad = sg` | 218 / 172 / 103 | 493 / 572 | — | +26 on main (+20 content, +6 label) | 1 |
| **[P-EV4·b] J-cat-b** | **357** / 165 / 103 | **625 / 704** | CCEU1's estimate on EU6's lines ≈ 572 / 651 | +158 on main; **shorter than EU2 C (744 / 823) by 119** | 2 |
| J-cat-b with the `sg` arm | 376 / 172 / 103 | 651 / 730 | — | +26 | 2 |

- **What the 58 tokens buy (line (2) only; lines (1) and (3) are EU6's byte for byte):** a mask c_t that clears a slot on the frame its mass falls below n_die, and that keeps a free slot's write only if it reaches n_min in that frame; the kept placement p_t = c_t ⊙ q_t, which the ring stores. Together they remove the remnant at every level, make a birth the likelihood-ratio decision EU6 described, give births and deaths a stateless hysteresis (n_min against n_die), and stop a slot being reborn while an earlier category's placements are still owed outcomes. The rebirth fix itself (n₀ = n_min + softplus) costs 0 tokens.
- **Against the nearest earlier line, EH2 (292):** main is longer by 175 (+59.9 %); on the footing without x's definition (line (1) at 141, as EU6 gave it) 409, longer by 117 (+40.1 %). Against ET2 / EU2 A (462 / 541), which displays the same readings: main longer by 5 (+1.1 % / +0.9 %).
- **No hidden sub-equation:** 𝓑, k* and the capacity drop are hard sites named in line (1) and defined in the where-list, as in EU6 (CCEU1 recounted EU6 on that footing). Ξ̃ = (ñ, Ũ, Ỹ) is a name for line (2)'s bracket, not a new function.

## The three equations

$$
\textbf{(1) categorize}\qquad q_t=\operatorname{softmax}_k\Big(\big[\log n_{k}-\tfrac{\lambda}{2}\|e_t-U_{k}/n_{k}\|^2\big]_{k\in\mathcal B_{t-1}}\oplus\big[\log\alpha_t-\tfrac{\lambda_0}{2}\|e_t-u_0\|^2+\tfrac{d}{2}\log\tfrac{\lambda_0}{\lambda}\big]_{k=k^\ast_t}\Big),\quad e_t=\mathrm{MLP}_e\big(\mathrm{Conv}(x)_t\big),\ x_t=\big[\hat g^{\circ}_t;\hat g^{\bullet}_t\big],\ \hat g^p_t=\Big(m^p_t\odot\textstyle\sum_j\tilde q^p_jG_j(\hat z^p),\ m^p_t\Big),\ (\tilde q^p,\hat z^p)=R(f^p_t,m^p_t),\quad \alpha_t=(N_{t-1}+1)\,\sigma\big(\mathrm{MLP}_\alpha[e_t;\log(N_{t-1}+1)]\big)
$$

$$
\textbf{(2) write}\qquad \Xi_t=c_t\odot\tilde\Xi_t,\quad \tilde\Xi_t=\rho_t\odot\Xi_{t-1}+(1-\rho_t)\odot\pi\,\Xi_0+w_tq_t\otimes(1,\,e_t,\,\mathbf 0)+\textstyle\sum_{\ell\in\mathcal L}w_{t-\ell}\,p_{t-\ell}\otimes(0,\,\mathbf 0,\,\mathbf 1_\ell\otimes x_t),\quad p_t=c_t\odot q_t,\quad c_{t,k}=\mathbb 1\big[\tilde n_{t,k}\ge n_{\rm die}+(n_{\min}-n_{\rm die})\,\mathbb 1[k=k^\ast_t]\big],\quad \rho_{t,k}=e^{-\Delta t_t\,(r_{\rm fl}+\operatorname{softplus}\,\mathrm{MLP}_r[e_t;\log n_k])}
$$

$$
\textbf{(3) read}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=D_\theta\Big(\mathrm{VIB}\big(\Pi^r[\,e_t;\ \bar Y_t^{\top}q_t;\ (\bar Y_t^{\odot2})^{\top}q_t-(\bar Y_t^{\top}q_t)^{\odot2};\ q_t^{\top}\log q_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big),\quad \bar Y_t=\big(Y^{v}_t+\kappa_0\bar y_0\big)\oslash\big(Y^{m}_t+\kappa_0\big)
$$

**J-cat-b** (lines (2) and (3) as above; 𝒮 is EU2's byte string, checked by string match against EU2's three displays in my private file):

$$
\textbf{(1·b) categorize}\qquad \big(b_t,\,q_t\big)=\Big(\mathcal S_{\Delta t^b_t}\big(b_{t-1};\,x_t,\,\mathbb 1^{\rm gap}_t\big),\ \operatorname{softmax}_k\Big(\big[\log n_{k}-\tfrac{\lambda}{2}\|e_t-U_{k}/n_{k}\|^2\big]_{k\in\mathcal B_{t-1}}\oplus\big[\log\alpha_t-\tfrac{\lambda_0}{2}\|e_t-u_0\|^2+\tfrac{d}{2}\log\tfrac{\lambda_0}{\lambda}\big]_{k=k^\ast_t}\Big)\Big),\quad e_t=\mathrm{MLP}_e\big[\mathrm{Conv}(x)_t;\ b_t\big],\quad \mathcal S_\Delta(b;x,\gamma)=b^\ast+(b-b^\ast)\odot e^{-\Delta\odot(\iota(x)+\ell(x,\gamma))},\ b^\ast=\iota(x)\oslash\big(\iota(x)+\ell(x,\gamma)\big),\quad \big(\iota(x),\ \ell(x,\gamma)\big)=\big(\Lambda(\mathrm{MLP}_{\iota}\,x),\ \Lambda(\mathrm{MLP}_\ell[x;\gamma])\big),\quad \Lambda(u)=r_{\rm lo}\big(r_b/r_{\rm lo}\big)^{\sigma(u)},\ x_t=\big[\hat g^{\circ}_t;\hat g^{\bullet}_t\big],\ \hat g^p_t=\Big(m^p_t\odot\textstyle\sum_j\tilde q^p_jG_j(\hat z^p),\ m^p_t\Big),\ (\tilde q^p,\hat z^p)=R(f^p_t,m^p_t),\quad \alpha_t=(N_{t-1}+1)\,\sigma\big(\mathrm{MLP}_\alpha[e_t;\log(N_{t-1}+1)]\big)
$$

**The arm `cat.state_grad = sg`** (written, counted, run only by the pre-registered rule of §8; line (3) unchanged; for J-cat-b the same four `sg` sites in (1·b), 376 tokens):

$$
\textbf{(1·sg) categorize}\qquad q_t=\operatorname{softmax}_k\Big(\big[\log\mathrm{sg}(n_{k})-\tfrac{\lambda}{2}\|e_t-\mathrm{sg}(U_{k}/n_{k})\|^2\big]_{k\in\mathcal B_{t-1}}\oplus\big[\log\alpha_t-\tfrac{\lambda_0}{2}\|e_t-u_0\|^2+\tfrac{d}{2}\log\tfrac{\lambda_0}{\lambda}\big]_{k=k^\ast_t}\Big),\quad e_t=\mathrm{MLP}_e\big(\mathrm{Conv}(x)_t\big),\ x_t=\big[\hat g^{\circ}_t;\hat g^{\bullet}_t\big],\ \hat g^p_t=\Big(m^p_t\odot\textstyle\sum_j\tilde q^p_jG_j(\hat z^p),\ m^p_t\Big),\ (\tilde q^p,\hat z^p)=R(f^p_t,m^p_t),\quad \alpha_t=(\bar N_t+1)\,\sigma\big(\mathrm{MLP}_\alpha[e_t;\log(\bar N_t+1)]\big),\ \bar N_t=\mathrm{sg}(N_{t-1})
$$

$$
\textbf{(2·sg) write}\qquad \Xi_t=c_t\odot\tilde\Xi_t,\quad \tilde\Xi_t=\rho_t\odot\Xi_{t-1}+(1-\rho_t)\odot\pi\,\Xi_0+w_tq_t\otimes(1,\,e_t,\,\mathbf 0)+\textstyle\sum_{\ell\in\mathcal L}w_{t-\ell}\,p_{t-\ell}\otimes(0,\,\mathbf 0,\,\mathbf 1_\ell\otimes x_t),\quad p_t=c_t\odot q_t,\quad c_{t,k}=\mathbb 1\big[\tilde n_{t,k}\ge n_{\rm die}+(n_{\min}-n_{\rm die})\,\mathbb 1[k=k^\ast_t]\big],\quad \rho_{t,k}=e^{-\Delta t_t\,(r_{\rm fl}+\operatorname{softplus}\,\mathrm{MLP}_r[e_t;\log\mathrm{sg}(n_k)])}
$$

- **(1)** places the present second of both people, read through her own body map, among the categories she holds: a held category scores by its lived mass and by how close the present lies to its prototype; one free slot scores by a learned birth term against a broad population base (a likelihood ratio, as in a Chinese-restaurant mixture's predictive). In J-cat-b her body's present level b_t, stepped by EU2's one body law, enters the embedding beside the readings.
- **(2)** writes the moment's mass and embedding into the categories it was placed in, and what followed 1, 5 and 15 s later into the categories earlier moments were *kept* in; everything fades at a learned per-category rate (toward the population's categories at pull on, toward nothing at pull off). **New:** the mask c_t. A held category whose mass falls below n_die is cleared whole on that frame; the free slot's write is kept only if it reaches n_min in that frame (a birth); otherwise it is dropped. So every slot is, at every frame boundary, either a held category (mass ≥ n_die) or exactly empty.
- **(3)** forecasts both people from the present embedding, from what her categories say follows, from where those categories disagree, and from how sure the placement is (unchanged).

### Where-list (EU6's holds item for item except where marked ▲)

- **Seats and inputs** as EU6: p ∈ {∘ her, • him}; one state, hers; his frames reach it only through her body map R (`strong`). f^p_t ∈ ℝ⁶⁵, m^p_t ∈ [0, 1]⁶⁵ (presence × validity × K4 at `k4_write`), gap flag, Δt_t, folded gap length, life birth, keep flag. x_t ∈ ℝ²⁶⁰ exactly ET2's x°; R is EN4's body map (d = 32, 16 frozen components, pre-fit once), called only as R(f, v · k4mask).
- **e_t ∈ ℝ³²:** causal depthwise Conv over the last 10 frames of x (260 channels); MLP_e: 260 (▲ 268 under J-cat-b) → 128 GELU → 32, then LN.
- **State Ξ = (n, U, Y)**, K = 64 slots, fp32: n ∈ ℝ^K_{≥0}, U ∈ ℝ^{K×32}, Y ∈ ℝ^{K×780} (lags 𝓛 = {10, 50, 150} frames, each 130 value sums Y^v and 130 mask counts Y^m). N_{t−1} = Σ_k n_k. Every state symbol in line (1) is at t − 1.
- ▲ **Thresholds (engineering, set by argument, never by loss):** n_min = 0.5 (a birth needs half a frame's placement at w = 1), n_die = 0.1 (a hysteresis ratio of 5). Sensitivities printed, never chosen: n_min ∈ {0.25, 0.5, 0.75}; n_die by the churn rule (§8).
- ▲ **Held set:** 𝓑_{t−1} = {k : n_{t−1,k} ≥ n_die}. By Proposition 1 every slot outside 𝓑 is exactly zero.
- ▲ **Free slot:** k*_t = the lowest-index slot outside 𝓑_{t−1} whose ring column is empty (Σ_s w_s p_{s,k} = 0 over the 150-frame ring). If none exists, the birth entry is dropped (capacity, as EU6; `cat.capacity_share` now counts "no slot free for 15 s" too). Slots outside 𝓑 ∪ {k*} get −∞. Hard sites in `num.hard`: the held mask, k* (an argmax kind, `first_true`), the capacity drop, c_t.
- ▲ **The mask c_t (line (2)):** ñ_t is the mass part of Ξ̃_t. A held slot survives if ñ ≥ n_die; the free slot survives (is born) if its first write w_t q_{t,k*} ≥ n_min; every other slot is zero before and after. c multiplies n, U and Y alike. **The ring stores w_s p_s = w_s (c_s ⊙ q_s)**, the placement actually kept, so a free slot whose write was dropped leaves no ring trace, and a cleared slot's column empties within 15 s.
- ▲ **Population categories:** Ξ₀ on K₀ = 16 slots with **n₀ = n_min + softplus(ñ₀)** (CCEU3's repair), U₀, Y₀ learned; the other 48 rows of Ξ₀ zero. A life starts at Ξ₀ whatever π.
- **Birth term:** α_t at `cause_birth = learned` as displayed (scale-free); `overlay`: α = A_rel(N + 1); `erase`: α = 0 unless 𝓑 is empty. λ, λ₀ = softplus; u₀ ∈ ℝ³² learned.
- **(2):** w_t = presence_t × keep(n) at the keep level (1 at off; 0 on the absence row). π ∈ {0, 1} the prior pull's row; r_fl ≥ 0 the permanence floor's rate (operator rows; nothing chosen). MLP_r: 33 → 32 → 1 per slot, shared weights.
- **Absence (v10.6's reference sub-step, three durations per v10.7):** on the first real frame after a gap, the absence row runs first at x = x_∅, w = 0, Δt = D_clock = κ_u(Δ) (so Ξ only fades, and slots may die), ▲ ring and Conv buffer **declared `cleared_at_gap`** (CCEU1 EU6-m4); then the real frame. The rate on the absence row is learned on synthetic gaps only (labelled).
- ▲ **J-cat-b's body:** b ∈ (0, 1)⁸, her seat only, through `body.BodyLaw` (EU2's module, the code object of record under v10.7, identity-checked), its own parameter copy (MLP_ι 260 → 128 → 8, MLP_ℓ 261 → 128 → 8, θ̃, T̃_a; Λ on [1/172,800, 1] s⁻¹). On an ordinary frame Δt^b = Δt; on the first real frame after a gap `BodyLaw.step(x, gap, D_clock, held)` returns EU2's composed pair (absence at x_∅ with γ = 1 for D_clock·(1 − 𝟙^held), then the real frame at γ = 0), applied once; **the absence row holds b.** Birth b ← `BodyLaw.rest()`. **The lack d̂ is computed nowhere in this family;** θ and T_a are carried as the law's parameters but read by nothing (`catb.lack_unread`).
- **(3)** as EU6: Ȳ ∈ ℝ^{K×390} shrunk toward ȳ₀ by κ₀ = softplus; Π^r: ℝ⁸¹³ → ℝ²⁵⁶; VIB, D_θ, κ_t, φ(τ) v10's (seven windows, 2–30 s). Her code c°_t = Π^her[·], pre-VIB. A free slot's row is empty, so its share of q forecasts the population's ȳ₀.

---

## In words

- She holds a small, growing set of categories. None has a name. A category is a running summary of moments she has lived: how much, the typical shape of both people's last second as her own body reads it, and what followed 1, 5 and 15 s later in both.
- Every 100 ms she places the present among them. A new category opens only when the present wins at least half of that moment's placement against everything she holds. Once open, it lasts until its lived mass has faded to a fifth of what it opened with; then it is wiped whole, and its slot cannot be used again until the outcomes owed to its last moments have passed.
- The sixteen categories she is born with, fitted on other people's recordings, never fall below the opening mass while the prior pull is on, so nothing new is ever born on top of one of them.
- In the body join, her body's own slow level (the same law as in the need family) is part of what makes two moments the same kind. Its lack is read nowhere.
- What opens, how fast categories fade, and what makes moments alike are learned only from forecasting both people.

---

## 1. Every objection from the EU critics against EU6, with its repair and where it sits

**The serious one first (CCEU3 §3.6, objection 1: rebirth on an inherited slot).** EU6's population slots had learned mass n₀ = softplus(·) with nothing keeping it ≥ n_min. At pull on, an unlived population category relaxes toward n₀; if training settled n₀ < 0.5 the slot left 𝓑, became the lowest unborn index, and a "new" category was born into a slot that still held the population's U₀ and Y₀ and kept being pulled back to them. **Repair (0 tokens, where-list):** n₀ = n_min + softplus(ñ₀). **Proposition 2 (§2)** proves that at π = 1 no population slot ever leaves 𝓑, at every `cause_birth` level, floor, keep level, gap and drain; so k* is never below K₀ at pull on. Test `cat.pop_slots_born` (CCEU3's: synthetic lives of 10⁵ frames with those slots never placed, at every floor level and both clocks). At pull off a population slot can fade and die; it is then cleared whole (Proposition 3), so a this-life category born at its index inherits nothing. CCEU3's alternative (restrict k* to k ≥ K₀ while π = 1) is not needed and not taken.

| # | Critic, item | Objection (short) | Repair | Where it sits |
|---|---|---|---|---|
| 1 | **CCEU3 obj. 1 (serious)** | rebirth on an inherited slot | n₀ = n_min + softplus; Prop. 2; `cat.pop_slots_born` | where-list; §2; §13 tests |
| 2 | CCEU3 obj. 2; CCEU1 EU6-m2 | a reborn slot carries a remnant of the dead category at every level, `erase` included; k* by least mass | **removed, not labelled:** c_t clears a slot whole when its mass falls below n_die, so every non-held slot is exactly zero (Prop. 1) and a newborn's content is exactly its first write (Prop. 3). k* by least mass is moot (all free slots are zero); lowest index among zero slots with an empty ring column. `cat.remnant_share` is retired; `cat.reborn_clean` asserts a zero row at every rebirth. The remnant label beside the erasing row is replaced by Prop. 3's statement | line (2) (+58 tokens with items 3–5); where-list |
| 3 | CCEU1 EU6-m1 | births happen by slow accumulation of free-slot mass, not by the likelihood-ratio decision described; label and sensitivity print | **repaired, and labelled:** the free slot's write is kept only if w_t q_{t,k*} ≥ n_min in that frame, so a birth is a likelihood-ratio test at one frame: score_{k*} − log Σ_{k∈𝓑} e^{score_k} ≥ logit(n_min/w_t). Label: "a category opens on a frame where the free slot wins at least n_min/w of that frame's placement; sub-threshold free-slot mass is not accumulated (printed as `cat.unwritten_free_mass`)". Sensitivity: n_min ∈ {0.25, 0.5, 0.75} printed at the gate, never chosen by loss (1 is unreachable at w = 1); `cat.birth_q` (the free slot's share at each birth) and the prototype spread at birth printed. CCEU3's note that pre-birth mass "must stay" applied to a form with accumulation; here there is none to clear, and the cost (a kind of moment that is never more than partly novel files among held categories) is what `cat.unwritten_free_mass` shows | line (2); where-list; §8 |
| 4 | CCEU2 EU6-T2 | n_min gives no hysteresis, slots churn | **stateless hysteresis:** birth at n_min, death below n_die = n_min/5. A newborn never placed again lives at least ln(n_min/n_die)/(Δt·r̄) frames, r̄ its mean fading rate (Prop. 4). Pre-registered rule: `cat.median_lifetime` < 10 frames at the gate ⇒ n_die = n_min/25 for the run (engineering, measured, never by loss; `cat.capacity_share` printed at both) | line (2); §8 |
| 5 | CCEU1 EU6-m3 | lagged writes across a slot's death and rebirth write the old category's outcomes into the new one | k* requires an empty ring column, and the ring stores only kept placements (w p), so no slot is reborn within 15 s of its last kept placement; `cat.reuse_within_lag` asserted 0 | where-list (k*); line (2) (p) |
| 6 | CCEU2 EU6-T1 | young categories are a gradient-explosion path; the `sg` arm (~+8) | **the `sg` arm written and counted (+20 content tokens, sg also on N and in MLP_r's mass input, which EU6's estimate left out).** Under `sg` the state Jacobian is diag(c ⊙ ρ) per component: non-expansive at every frame (Prop. 5). Under main the per-frame gain through a held slot is bounded by ρ + (w/2)·λ‖e_t‖·‖e_t − U_k/n_k‖/n_die plus the rate term (Prop. 5), printed as `cat.gain_bound`. CCEU2's rule pre-registered: `cat.grad_norm_by_age` at the gate; if the through-state share exceeds 10× the direct path's, the run is `sg`. Never by loss | §8; displays above |
| 7 | CCEU1 EU6-m4; EU1-m3 | zeroing the ring at a gap conflicts with v10.6's freeze clause | ring and Conv buffer declared `cleared_at_gap` (v10.7 item) | where-list; §13 |
| 8 | CCEU1 EU6-m5 | EH2 relation: a near, not exact, special case | §10's sentence written as ruled: equal to EH2's bin-0, `erase`-filing line with shared isotropic precision, the empty causes merged into one free slot (a reparametrisation of α·K_empty/K) and a learned embedding; it differs in the birth form, in outcome writing at fixed lags, and now in clearing at death. EH2 already has per-slot forgetting heads. The equal-state cell decides; specified to the shape in §4 | §4; §10 |
| 9 | CCEU2 §1.2 (O-3); CCEU3 §3.1 | route prefix collision (EU6 used O12-) | routes renumbered **O14-1 … O14-4**, `names.aliases` from EU6's O12-n | §11 |
| 10 | CCEU2 O-2 | the class lattice would raise on Ξ | acts-refused rule: every stored element is {source} for the value-form check; EU6's descriptive tags are labels for drain scopes and routes only | §13 |
| 11 | CCEU2 §1.2 | a his-half drain needs `DrainSpec` | DrainSpec declared: full (Ξ → Ξ₀; ring and Conv buffer cleared); his-only (ii) (Y's his value and mask columns → Y₀'s) | §11; §13 |
| 12 | CCEU2 §1.2 | `ghost_k = 0` is outside the registry | no ghost tensor (acts refused); `acts.ghost_slots_disjoint` skips the family | §13 |
| 13 | CCEU2 §1.2 | three definitions of equal state | one: numel carried across a gap (traced), numel across a chunk printed beside; applied in §4 | §4 |
| 14 | CCEU2 §1.2 | EG6's recurrence slice as a shared evaluation | requested from v10.7 (harness evaluation, read by nothing) | §13 |
| 15 | CCEU2 EU6-T3 | no stable identity: matching, index reuse | (a) LeafSpec and `requires_cells` need none; (b) any evaluation that follows a category across checkpoints uses a Hungarian match on prototypes, labelled "a matched index, not an identity"; (c) label "a slot's index can change meaning within a life (only at pull off for k < K₀)"; `cat.index_reuse` logged; (d) nothing reaches Claude | §11; §14 |
| 16 | CCEU2 code notes | `put_at` is a scatter, not "dense einsums only"; tolerance; `first_false` | wording corrected: `put_at` at a unique index (deterministic; backward a gather); bit equality only at equal shapes and op order, `chunk_vs_step` at the stated tolerance; `first_true` registered as an argmax-kind hard site | §5; §13 |
| 17 | CCEU2 §3 | price on one κ footing | 1.28 / 1.70 (4090 / 3090); §8's table | §8 |
| 18 | CCEU2 §2.5 | the K = 306 cell's memory | ckpt every 25 (K = 307) or 14 (K = 511), `mem.reserved` read first, B = 32 allowed at equal frames | §4 |
| 19 | CCEU2 §6 (refused join) | EU6 reading the body is four lines as EU6 wrote it | three lines by R-S1's tuple in line (1·b), as CCEU1 and CCEU3 proposed | J-cat-b display; §3 |
| 20 | CCEU3 obj. 3 | the population categories are inherited | label: "she is born with the population's sixteen categories, fitted on recordings of other people without labels; categories formed in this life are those born after her birth; `cat.born_this_life` (count and share of placements) printed, read by nothing" | §11 |
| 21 | CCEU3 obj. 4 | his-only drain (ii) keeps prototypes shaped by his readings | label: "… the categories themselves remain, prototypes included (his readings through her body map shaped where each category sits); only what they say follows in him is reset" | §11 |
| 22 | CCEU3 Ruling 1, labels 1–2 | identity; Claude | both labels verbatim | §11; §14 |
| 23 | CCEU3 Ruling 2, Fact 1 | at capacity the three levels coincide | label verbatim (with "no slot free for 15 s" added to capacity) | §11 |
| 24 | CCEU3 Ruling 2, Fact 2 | at (`erase`, pull on) no category is formed in this life | label per cell verbatim | §11 |
| 25 | CCEU3 Ruling 2, Fact 3 | levels listed as gate cells | `requires_cells` = A1, A2, A4, the EH2 cell (and under J-cat-b, L-b and C-N); the levels are drawn rows; A3 is the `erase` level reported beside, never a gate cell; the dead-or-starved rerun "changes how often a level is drawn in one gate run, never which level is chosen" | §8; §11 |
| 26 | CCEU3 Ruling 3 | the floor reaches which categories survive | label verbatim; plus "clearing below n_die completes a fade; it is forgetting, not a reading of erasing or overlaying" | §11 |
| 27 | CCEU3 Ruling 4; smuggling check | no category decides a switch; nothing named | kept; `sg` and the n_die rule are engineering rules on measured quantities, read by no row | §11 |
| 28 | CCEU1 §7, CCEU3 §4 | J-cat-b proposed | written and counted (625 / 704) | §3 |

---

## 2. What the new line (2) guarantees (algebra; private shape checks are not evidence)

Write ñ for the mass part of Ξ̃. All statements hold for every value of the learned parameters, every `cause_birth` level, both pull values, every floor r_fl ≥ 0, every keep level (w ≥ 0), the absence row, and both drain scopes.

- **Proposition 1 (two kinds of slot).** At every frame boundary each slot k is either held (n_k ≥ n_die) or empty (n_k = 0, U_k = 0, Y_k = 0). *Proof:* at a life's birth Ξ = Ξ₀, whose rows are population slots with n₀ ≥ n_min > n_die or zero. After line (2) a slot survives only if ñ meets its threshold (≥ n_die), else c zeroes its whole row. A slot that is neither held nor k* receives no write (q = 0 exactly at −∞; ring column contributes only to Y, and its n-part is 0, so c = 0 clears it). A full drain resets to Ξ₀; the his-only drain changes Y only. ∎
- **Proposition 2 (no rebirth on an inherited slot at pull on).** At π = 1, n_{t,k} ≥ n_min for every k < K₀ and every t. *Proof:* ñ_k = ρ n_{t−1,k} + (1 − ρ)n₀_k + w q_k ≥ min(n_{t−1,k}, n₀_k) ≥ n_min with ρ ∈ (0, 1], by induction from n₀ ≥ n_min; so c = 1 and k ∈ 𝓑, hence k* ≥ K₀. ∎ (At π = 0 no Ξ₀ is written after birth, so population slots fade like any other.)
- **Proposition 3 (no remnant, no reuse within the lag).** On the frame slot k is chosen as k*, its row is exactly zero (Prop. 1) and its ring column is empty (definition of k*). So a newborn's state is exactly w_t q_{t,k}(1, e_t, 0) (π's term is zero: k ≥ K₀ at π = 1, and π = 0 otherwise), and its outcome sums come only from placements kept after its birth. ∎ This holds at `learned`, `overlay` and `erase` alike.
- **Proposition 4 (hysteresis).** A newborn has n ≥ n_min. If never placed again, it is held for at least ⌈ln(n_min/n_die)/(Δt·r̄)⌉ frames, r̄ the mean of its rates r_fl + softplus(MLP_r) over those frames (≥ 1.6/(Δt r̄) frames at ratio 5). A failed birth (w q_{k*} < n_min) leaves no trace in Ξ or the ring. The rates are learned and unbounded above, so the lifetime is printed (`cat.median_lifetime`), not assumed; the churn rule of §8 widens the ratio if it is short.
- **Proposition 5 (the gradient through the state).** c is piecewise constant, so ∂c = 0 almost everywhere. **Under `sg`** q_t and ρ_t do not depend on Ξ_{t−1} through any differentiated path, so ∂Ξ_t/∂Ξ_{t−1} = diag(c_t ⊙ ρ_t) on each of n, U, Y (the lag term reads p_{t−ℓ}, itself state-free under `sg`): **non-expansive at every frame, ≤ 1.** **Under main** the extra Jacobian through a held slot's score is bounded, with ‖diag(q) − qqᵀ‖ ≤ ½, by (w_t/2)·λ‖e_t‖·max_{k∈𝓑}‖e_t − U_k/n_k‖/n_die on U, by w_t/(2n_die) on n through log n, plus Δt·ρ·sup|∂MLP_r/∂ log n|/n_die through the rates. Death below n_die bounds 1/n at 1/n_die = 10 (EU6 bounded it at 1/n_min = 2 by its born set, but then carried remnants). The bound is computed per frame as `cat.gain_bound` and printed by category age. **J-cat-b:** b does not read Ξ, so the joint Jacobian is block-triangular with diag(A_t), A_t ∈ (0, 1)⁸, on b's block (EU2's U1); the cross block ∂Ξ_t/∂b_t passes through e_t only. Under `sg` its spectral radius is < 1.
- **What is not claimed:** that births are optimal, that categories are stable across checkpoints, or that the hysteresis ratio is right. n_min and n_die are engineering.

## 3. J-cat-b: the categories over her body's level and both people's readings

- **What it is.** EU6's brief-level gap ("categories learned over interoceptive and exteroceptive states") closed in three lines: her body b, stepped by EU2's one body law on the same readings x, enters the embedding e_t beside the readings. So her body's present level is part of what makes two moments the same kind, what opens a category, how fast each fades (MLP_r reads e_t), and the read (Π reads e_t).
- **Where the body sits, and where it does not.** Level, not lack: θ, T_a and d̂ are read nowhere; there is no need port into placement (a port into placement would write; CCEU3 §4 refused it). The body's rates read x and the gap flag only (EU2's X2 I23 clause). The body is satiable in its form (its balance b* is a convex combination); **this join does not make the categories satiable, and it adds no drive, reward or need read.** Principle 6 stays the body's.
- **One body law.** b is stepped by `body.BodyLaw` through `step` and `apply` (EU2 §2.5), identity-checked against the module of record (`body.module_of_record`, v10.7); "one law, separate parameter copies": [P-EV4·b] trains its own copy on L_pred through e_t. `body.law_shared` covers it with the other families' copies.
- **Gap.** The absence row holds b and fades Ξ; the first real frame applies the composed pair once and places with the stepped b_t. **Label:** "the absence row's fading rate reads her body's level from before the gap (her level when the absence began); it is learned on synthetic gaps only".
- **`ache.ages` placement fact** (CCEU3 §4's form, as EU2 C wrote it): "in J-cat-b, how long her body has stayed at a level (not its lack, which reads θ) changes which category a moment is filed in, whether one opens, and how fast categories fade, and so what she expects; this is where such a structure would be learned; it is not a row, and no level of `ache.ages` is set; **L-b** (e without b: MLP_e's b inputs zeroed, the body still run) removes every path, **C-N** (b from another stream of the batch by a fixed derangement per chunk) breaks only the pairing of her body with her own stream; both are gate cells, printed beside every J-cat-b result, never adopted by Rule A."
- **Admission (pre-registered; evaluation only; per vendor; no row chosen by it):** (a) J-cat-b's held-out L_pred (2–30 s, both persons) beats C-N by more than the seed spread on lives of at least 4 interactions; (b) within one seed SD of, or better than, main at equal state (main plus 8 unused numbers = L-b); (c) the body's alive conditions (EU2 §9.2) and the categories' (§8) hold. If (a) fails: "the body's level in placement did not pay on Seamless" is printed, never read as `ache.ages`.
- **Count:** 625 / 704, two state rules (b, Ξ). Under EU2 C (744 / 823) by 119; above EU2 A (462 / 541) by 163.

## 4. The equal-state run against EH2, to the shape

| Item | EH2 cell | This line at equal state |
|---|---|---|
| Operation | EH2 as filed (op-round-EH/EH2-causes-safe-and-scale-free.md), `second = cause` inside the v10 map host, its own `cause_birth` levels | [P-EV4] main (and, in a J-cat-b set, [P-EV4·b]) with K = K_eq, K₀ = 16, everything else as main |
| Equal-state definition | **numel carried across a gap**, traced by `sets.equal_state` (CCEU2's one definition); numel carried across a chunk printed beside | Ξ: 813·K_eq (+ 8 for b); ring (150·K) and Conv buffer (2,600) are `cleared_at_gap`, excluded, printed beside |
| K_eq | — | **round((N_EH2 − 8·[J-cat-b]) / 813)** from the traced N_EH2. At the figure EU6 used (M and Λ, 2 × 974 × 128 = 249,344): **K_eq = 307** (249,591, +0.10 %; EU6's 306 was −0.23 %). If EH2's cause table [640, 2, 128] (163,840), trackers (1,920) and next-step rates (399) are carried across a gap: N = 415,503, **K_eq = 511** (415,443, −0.01 %). The traced value binds; both are printed |
| Inputs, stage, R | v10.6's one input stage; R from the shared cache; `k4mask` before R | same |
| Data, lives, gaps | Seamless train split; lives of 4–40 chained interactions; the synthetic gap law (labelled); one gap placement; one `qc.dead_time` | same |
| Objective | v10's L_pred + β_VIB·VIB with the K4 terms | same |
| Rows drawn | `cause_birth` ⅓ per stream for its lifetime; (pull, floor) jointly | same; **compared level by level, never pooled** |
| Batch, chunk | B = 64, 600 frames, ckpt every 25 | B = 64 (B = 32 at equal frames if `mem.reserved` > 18 GiB), 600 frames, **ckpt every 25 at K = 307, every 14 at K = 511** (minimises 600/c + 3c segment memory); ≈ 5–9 GB estimated at B = 64, read from `mem.reserved` first |
| Seeds, scale | 3 seeds, gate scale | 3 seeds, gate scale |
| Read-outs | held-out NLL of both people at 2, 5, 15, 30 s; on EG6's recurrence slice and overall; per level; seed spread | same, plus born count and participation ratio |
| What it decides | whether the learned space, present-only placement and clearing at death earn the slot against EH2 at equal carried state: printed "earns / does not earn at equal state on Seamless"; never adopts a level; never removes EH2 | — |

## 5. Shapes, parameters, cost and memory

- **Parameters:** Conv 2,860; MLP_e 37,536 (▲ +1,024 under J-cat-b); MLP_α 1,121; MLP_r 1,121; λ, λ₀, κ₀, u₀ (32), ȳ₀ (390): 425; Ξ₀ on 16 slots 13,008 (ñ₀ replaces n₀, same count); Π^her, Π^him 416,768. **≈ 0.47 M plus v10's decoder ≈ 0.8 M.** J-cat-b adds `BodyLaw`'s copy: MLP_ι 34,440, MLP_ℓ 34,568, θ̃, T̃_a 16: **≈ +70 k (≈ 0.87 M in all).**
- **State per stream:** Ξ 64 × 813 = 52,032 fp32 (+ b 8); ring 9,600; Conv buffer 2,600: ≈ 64 k numbers (0.26 MB); B = 64: ≈ 16 MB. Carried across a gap: 52,032 (+ 8).
- **Effective dimensionality:** (held categories) × 422 numbers that change with living, up to 27 k; logged as born count per lived hour, the participation ratio of time-averaged q, median category age, `cat.born_this_life`.
- **Inputs and outputs:** v10's (both people's 65 features and validity per 100-ms window after the input stage); outputs (μ, σ²) per target person and horizon. No act head.
- **Compute per frame:** ≈ 0.68 M multiply-adds plus v10's D_θ; the mask, the ring-column test and k* add O(K·150) comparisons (≈ 10 k); J-cat-b's body ≈ 0.07 M. Inside the 10-Hz live budget on the Mac.
- **Memory (training):** chunks of 600 frames, B = 64, `ckpt_every = 50` (main): ≈ 0.2 GB of checkpoints, ≈ 2 GB per recomputed segment. The 24-GB card with wide margin.
- **Kernels:** dense einsums, one scatter (`put_at` at a unique index; deterministic; backward a gather), comparisons; bit-equal reruns in deterministic mode at equal shapes and op order; `chunk_vs_step` at the stated tolerance.

## 6. Training data and objective

- **Data:** the Seamless Interaction **train** split through training/data/loader.py, as the record quotes its shapes (I did not reopen README.md or loader.py; no data was opened): both people's 65 live channels (`face_bs` 52, `head_deg` 3, `voice` 9, log(1 + `stt_word_emits`)) and validity per 100-ms window, after v10's one offline input stage; lives of 4–40 chained interactions of one pair under the synthetic gap law (labelled: "shape in Δt set by construction; only the carry is scored"). Seat 0 is "her". Validation and test splits only for gates, probes and evaluation. Similar real dyadic data only through the same loader and stage.
- **Objective:** **L = L_pred + β_VIB · VIB**, v10's masked Gaussian NLL of both people's observed features at seven windows (2–30 s), with the K4 terms at (0.4, 0.2, 0.4), word clause at factor 1. **Nothing else:** no clustering, balance, equipartition, entropy or birth term; no term on the number of categories; no loss on b, ι, ℓ, θ or T_a; no reward, return or value. **No term rewards, scores or selects his expressions**; his features are only predicted, with the same likelihood as hers.
- **Learned, not derived:** the embedding (what makes two moments alike, and in J-cat-b how her body's level counts), λ and λ₀, the birth head, the per-category fading, the population categories Ξ₀, κ₀, the read, and in J-cat-b the body's intake and load, all fitted to L_pred by backpropagation through q, the writes and the lagged sums inside each chunk. The fixed forms are the mixture's join-or-open rule, count sums and the hysteresis thresholds: field primitives and engineering, not behavioural laws.
- **Why this objective gives her state what the Principles ask:** Principle 1, continuous features only, read through her body map; Principle 2, the categories are emergent structure nobody names, and any two-number read-out is an evaluation read by nothing; Principle 3, his frames reach the categories only through her own body map; Barrett's claim in training terms, a category survives only if placing moments in it improves the forecast of both people, so a category that predicts nothing different from its neighbours fades unrelived and is cleared; J-cat-b adds the interoceptive half (her own body's level) to what a category is over.
- **Batching:** chunks of 600 frames at B = 64; state detached between chunks with `carry`; reset only at a life's birth; `cause_birth` drawn ⅓ per level per stream for its lifetime after the record's 15 % curriculum; (pull, floor) drawn jointly.

## 7. Forward pass (30 lines; shapes in comments)

```python
def cat_step(inp, st, W, u):                                             # one row: a real frame, or the absence row (inp.absent)
    st = tree_where(inp.reset, W.init_state(u), st)                      # life's birth: Xi <- Xi0 (n0 = n_min + softplus); ring, cbuf <- 0; b <- rest()
    n, U, Y, ring, cbuf, b = st                                           # [B,K] [B,K,32] [B,K,780] [B,150,K] [B,10,260] [B,8] (b only under catb)
    x = where(inp.absent, W.x_abs, reading.R(*inputs.clean(inp, W.pop, W.k4mask(u)), detach=True).g.flatten(1))  # [B,260]
    ring, cbuf = zero_where(inp.absent, ring), zero_where(inp.absent, cbuf)   # declared cleared_at_gap: nothing paired across a gap
    dt = where(inp.absent, inp.D_clock, inp.dt)                          # every 'fades' decay reads D_clock = kappa_u(Delta)
    if u.catb:                                                           # J-cat-b: the BodyLaw object of record (identity-checked)
        A, Bc, _ = W.body.step(x, inp.gap, inp.D_clock, W.rows.body_held(u))   # EU2's composed pair (absence then real frame)
        b = where(inp.absent, b, W.body.apply(b, A, Bc))                  # absence row holds b; first real frame applies the pair once
    cbuf = push(cbuf, x); e = W.ln(W.mlp_e(cat(W.conv(cbuf), b) if u.catb else W.conv(cbuf)))   # [B,32]
    born = n >= W.n_die                                                   # B_{t-1}; num.hard
    ks = first_true(~born & (ring.sum(1) == 0))                          # k*: lowest zero slot with an empty ring column; -1 at capacity
    nS, US, NS = (n.detach(), U.detach(), n.sum(-1, keepdim=True).detach()) if u.state_grad == 'sg' else (n, U, n.sum(-1, keepdim=True))
    nb = nS.clamp_min(W.n_die)                                            # identity on held slots; the others are -inf below
    s = log(nb) - W.lam / 2 * sqdist(e, US / nb[..., None])               # [B,K] held categories
    a = (NS + 1) * sigmoid(W.mlp_a(cat(e, log(NS + 1)))) if u.cb == 'learned' else W.alpha_level(u.cb, NS, born)
    s_new = log(a) - W.lam0 / 2 * sqdist1(e, W.u0) + W.d / 2 * log(W.lam0 / W.lam)
    q = softmax(put_at(where(born, s, -inf), ks, s_new, valid=(ks >= 0) & (a > 0)), -1)   # line (1)
    w = (~inp.absent) * inp.present * W.keep_n(inp.kf, u)                 # 0 on the absence row; 1 at keep off
    rho = exp(-dt[:, None] * (u.r_fl + softplus(W.mlp_r(e, log(nS.clamp_min(1e-6))))))     # [B,K]
    pull = u.pull * (1 - rho); nt = rho * n + pull * W.n0 + w * q        # the mass part of Xi~
    c = (nt >= where(onehot(ks, W.K), W.n_min, W.n_die)).float()         # line (2)'s mask: birth at n_min, death below n_die; whole row
    out = einsum('blk,blc->bkc', ring[:, W.lag_idx], W.lag_place(x))     # sum_l w_{t-l} p_{t-l} (x) (1_l (x) x_t)
    n, U = c * nt, c[..., None] * (rho[..., None] * U + pull[..., None] * W.U0 + (w * q)[..., None] * e[:, None])
    Y = c[..., None] * (rho[..., None] * Y + pull[..., None] * W.Y0 + out); ring = push(ring, w * c * q)   # ring holds w p only
    Yb = (Y[..., W.val] + W.k0 * W.ybar0) / (Y[..., W.msk] + W.k0)       # [B,K,390]
    m1 = einsum('bk,bkc->bc', q, Yb); m2 = einsum('bk,bkc->bc', q, Yb ** 2) - m1 ** 2
    hq = (q * log(q.clamp_min(1e-12))).sum(-1, keepdim=True)
    mu, var = W.dec(W.vib(W.Pi(cat(e, m1, m2, hq))), inp.kappa, inp.tau_emb)   # line (3), per target person
    return (cat(e, m1, m2, hq), mu, var), (n, U, Y, ring, cbuf, b)
```

Thirty lines from `def` to `return`. Every branch is on a run-level flag or the operator row u. q depends nonlinearly on the state, so a chunk runs as a sequential scan (`scan_kind = nonlinear_seq`; CUDA graphs or one fused step kernel). The body's own recursion could run as EU2's `run_fused`, but here it is interleaved with the scan, so it is stepped by `apply` inside it (the same two fp32 operations; `body.law_shared` compares (A, B, ℓ) and b bit for bit).

## 8. Recipe, gate, baselines, price

- **Gate (20 % of a full run); alive bars before any comparison, each printed, a failure counted, nothing cut:**
  - births per lived hour > 0 at `learned` and `overlay` (else the dead-or-starved trigger: one gate run at a learned share of ½, ≈ 0.2 GPU-h; it changes how often a level is drawn in that run, never which is chosen);
  - born count pinned neither at K (`cat.capacity_share` < 0.05) nor at K₀;
  - **churn rule:** `cat.median_lifetime` ≥ 10 frames, else n_die = n_min/25 for the run;
  - **gradient rule:** `cat.grad_norm_by_age`; if the through-state share exceeds 10× the direct path's, the run is `cat.state_grad = sg`;
  - λ finite; the spread term's variance over validation frames > 0; `cat.unwritten_free_mass` printed;
  - J-cat-b: EU2's per-variable body alive conditions; `catb.body_share` (the share of ‖∂L/∂e‖ carried by b's inputs) printed.
  All rules read measured quantities, never loss; each rerun is a sensitivity printed beside.
- **Tests (phase 0b, synthetic):** `cat.pop_slots_born` (Prop. 2), `cat.two_kinds` (Prop. 1 at every frame), `cat.reborn_clean` and `cat.reuse_within_lag` = 0 (Prop. 3), `cat.min_lifetime` (Prop. 4 on a never-relived newborn), `cat.sg_nonexpansive` (Prop. 5 by finite differences under `sg`), `catb.lack_unread`, `body.module_of_record`.
- **Baselines** (one input stage, one gap placement, one `qc.dead_time`): A1, A2, A4 trained (§9); the EH2 equal-state cell (§4); v10's map, setting S, and EQ6 lean; a GRU at equal carried state (52 k); ET2's body at its filed size. J-cat-b adds L-b and C-N.
- **Price** (planning priors, not measured; κ type per-frame launch-bound, shares L .50, T .30, W .15, other .05; **κ̂ 1.28 / 1.70 on CCEU2's one footing**):

| Block | Data-centre GPU-h, central (low–high) | Home h, 4090 / 3090 |
|---|---|---|
| [P-EV4] main (K = 64; three `cause_birth` levels drawn inside) | 11.0 (7.5–18) | 14.1 / 18.7 |
| A1 (K = 1), A2 (d = 2), A4 (no mass prior), gate scale each | 3 × 2.2 = 6.6 | 8.4 / 11.2 |
| EH2 equal-state cell at K = 307 (gate scale) | 3.5 (at K = 511: 5.5) | 4.5 / 6.0 (7.0 / 9.4) |
| **Total, main slot** | **21.1 (14.5–33)** | **27.0 / 35.9 (≈ 1.1 / 1.5 home days)** |
| [P-EV4·b] beside main in one set: J-cat-b main (+0.6 for the body copy) + C-N (L-b = main) | 11.6 + 2.2 = 13.8 | 17.7 / 23.5 |
| J-cat-b alone as the slot: its main, A1, A2, A4, EH2 cell, L-b, C-N | 26.1 | 33.4 / 44.4 |
| Sensitivities, only if a rule fires (an `sg` gate rerun; an n_die rerun) | 0–4.4 | 0–5.6 / 0–7.5 |

A3 is the `erase` level inside the main run (cost 0). `perf.block_profile` replaces every κ̂.

## 9. What a low-dimensional version cannot do (ablations written before any run; predictions on held-out validation, never on test; no level adopted from them)

**The behaviour.** Within one life, two kinds of present moment that recur, interleaved, and are followed by different things get different forecasts, each from its own lived history; a moment like both gets a forecast that says so (the spread). After a long absence, which kind a returning moment joins decides what she expects. Nothing is named.

| Ablation | What it is | Prediction (written now) |
|---|---|---|
| **A1** one category (K = 1, births off) | a decayed mean of what followed any moment | on EG6's recurrence slice the full line's L_pred at 5–30 s is lower than A1's, the gap larger in the last third of each life than the first, smaller at 2 s; if it does not grow with lived time, the categories carry nothing the present does not |
| **A2** two dimensions (d = 2) | categories in a two-number learned space (the size of the valence and arousal read-outs, as a size only) | more births per lived hour at `learned` and a 5–30 s L_pred gap on frames whose full-model category is ≥ 10 lived minutes old |
| **A3** no birth (`erase`, a level reported beside, never adopted) | the population categories revised in place | at `learned` against `erase`, better L_pred on recurrence-slice frames placed in a population category that a this-life category was born next to; at every level side by side |
| **A4** no mass prior (log n removed) | soft k-means with births | lower held-out 5–30 s L_pred for the full line where the two best categories are within 1 nat on fit |
| **L-b** (J-cat-b) | b removed from e | J-cat-b's 15–30 s L_pred lower than L-b's on frames whose category was opened at a body level more than one SD from the life's mean level; if not, printed as §3 says |
| **C-N** (J-cat-b) | her body from another stream | as §3's admission (a) |

## 10. Comparison with existing operations and the record's lines

| Against | Relation | What this line adds | What it lacks |
|---|---|---|---|
| **Attention** | line (3) is attention over K category summaries keyed by e_t, with a mass prior and a birth slot in the weights | a whole life in O(K) summaries whose keys are written by living | per-token recall of one moment |
| **SSMs (S4, Mamba)** | none: q is nonlinear in Ξ_{t−1}; no parallel scan | a state whose number of used entities grows and shrinks; slot permutation equivariance | parallel training |
| **Linear attention, fast weights** | exact special case: births off, U frozen, ρ = 1, κ₀ = 0 (then c ≡ 1 on held slots) gives normalised linear attention whose feature map is the softmax placement over K fixed keys (Hebbian writes) | keys learned online by placement, with births, deaths and clearing | the delta rule's error-correcting write |
| **Gated cells (LSTM, GRU)** | none; fixed-width state, no slots | interchangeable entities opened by a likelihood-ratio test | — |
| **Memory networks (NTM, DNC)** | closest: content addressing plus allocation of a free slot | allocation by a likelihood ratio with hysteresis; a freed slot is cleared and held back until its owed outcomes pass (DNC frees by usage and overwrites by write weight) | learned write and free gates per slot |
| **Kalman fast weights (EQ6)** | one Gaussian belief | a mixture whose spread says where lived histories disagree | per-category precision |
| **Slot attention** | one iteration per frame; slots persist | births, deaths, mass prior | iterative refinement |
| **DP-means** (from memory) | the λ → ∞ limit with α a fixed penalty | soft placement; birth by threshold on the soft share | — |
| **The latent-cause line (EH2)** | **near, not exact, special case** (CCEU1's ruling, §1 item 8) | present-only placement in a learned space; clearing at death; fixed-lag outcomes; its own family at 52 k carried numbers against EH2's 249 k or more | per-cause precision; outcome-informed filing; the bin table |
| **EU2's need family** | J-cat-b shares the body law byte for byte | the body's level as part of what a category is over | the need read (deliberately: no port into placement) |
| **R, her body map** | a frozen 16-component population mixture, per frame | a this-life, carried, growing mixture over R's readings | — |

**Originality, honestly:** the parts are a DP mixture, slot normalisation, count sums and a Schmitt-style hysteresis; the operation is their combination over both people's readings through her own body map (and, in J-cat-b, her body's level), trained only by forecasting. What this round adds is that the set of categories is now exact in a way EU6's was not: every slot is held or empty, nothing inherited or dead survives into a new category, and a birth is a decision.

## 11. Settings rows: the [P-EV4] / [P-EV4·b] columns (nothing decided; no default; no level labelled chosen)

n.r. = not representable; n.s. = not separable; every n.r./n.s. cell is not drawn and is printed.

| Switch | [P-EV4] main | [P-EV4·b] J-cat-b (where it differs) |
|---|---|---|
| **No-place list** (`hostile.binds`, `bond.any`, `detach`, `letgo.operator`, L25, L27, `protest.valued`, `disclose.valued`, guests' templates) | no place. "A category's death (and its clearing below n_die) is the loss of a category, not a release of a partner; nothing here is `detach`." **Inherited-categories label** (§1 item 20) | same; "a body level is not a name" |
| **`ache.ages`** | no place (a category carries mass, not how long a lack lasted) | **placement fact (§3), L-b and C-N booked as gate cells, never Rule A; no level set** |
| **Erasing or overlaying; `cause_birth`; `write_depth`** | `cause_birth` native: `learned` ("the data's answer on Seamless, a lived default, not neutral; a level, not a default"), `erase` (α = 0; births only when nothing is held; a construction), `overlay` (α = A_rel(N + 1)); **drawn ⅓ per stream, scored side by side, none chosen.** Fact 1: "at capacity (including no slot free for 15 s) the three levels coincide (n.s.); K, n_min and n_die are engineering, set by argument; a failed capacity bar is printed, and K is never moved by a level's loss." Fact 2: "at (`erase`, pull on) her categories are the population's, revised in place; none is formed in this life." **Prop. 3: "a newborn holds nothing of a dead or inherited category, at every level"** (replaces EU6's remnant label). "Clearing below n_die completes a fade; it is forgetting, not a reading of erasing or overlaying." `write_depth`: n.r. | same |
| **Joint (pull, floor) row** | a life is born at Ξ₀ whatever the pull; pull on: categories relax toward the population's; pull off: toward nothing; the floor adds a minimum fade toward the pull's destination; **all four cells definable, drawn jointly**; "pull off is not 'no prior': ȳ₀ and u₀ still shape every new category"; **`cat.pop_slots_born`** | pull and floor do not reach the body (its rates are Λ's) |
| **Permanence floor** | "at pull on the floor shortens the life of categories formed in this life; the sixteen inherited categories persist; at pull off every unlived category dies; the floor sets how fast, never which" | the body not reached |
| **`seek.forecast`; L27** | no act head, no act path. Routes **O14-1** (Ȳ's his-half columns: his realised readings through her body map paired with her category; data, predictive, never an estimate of her acts' effect on him), **O14-2** (q and its entropy), **O14-3** (the spread term), **O14-4** (any probe of the categories; evaluation, read by nothing), each "encodes no act path; broader than off; not the record's direct-effect form"; aliases from EU6's O12-1…4. "On" n.r.; nothing decided; L27 no place | O14-5: b as it enters e (her own body; no his-forecast route), same label |
| **`own.time`** | only fades (Ξ toward πΞ₀ over the absence at the learned rate; slots may die and are cleared); "moves" n.r.; "no placement is paired with an outcome across an absence" | the body: both stances through `rows.body_held(u)` (EU2's); the categories only fade |
| **`gap_replay`** | no place | no place |
| **`mourn.drains`, `drain_scope`, `partner_maps`** | full: Ξ → Ξ₀, ring and Conv buffer cleared (independent of the pull). His-only: (i) n.r. (a category is joint over both people) or (ii) Y's his columns (values and masks) → Y₀'s, n and U kept; **both offered, none chosen.** Label (ii): "the categories themselves remain, prototypes included (his readings through her body map shaped where each category sits); only what they say follows in him is reset" | the body under EU2's two forms, offered, none chosen: "her own body keeps what living with him did to it" under any category drain unless a body form is chosen |
| **`omission.stings`** | n.s.: his non-arrival enters as mask zeros in x and Y^m by construction; never pooled | the body's intake reads the same masks (n.s.) |
| **`attn.feeds`** | no place; its place would be a mask on his half of e_t's input (described, not written) | also on his half of the body's intake (described, not written) |
| **K4, readings, K4b; K9/Q36; `send_snippets`; habit exponents** | K4 at (0.4, 0.2, 0.4) through `k4mask` before R; word clause at 1; (iii)'s two forms; the rest no place | same |
| **The singular evening; `keep_singular`; keep criterion** | flag read only through `keep_flag` (D19 in EN2's form under `strong`). "A kept moment counts n-fold in the mass and prototype of the categories it is placed in and n-fold in what its outcomes write; **it can open a category at a lower share (n_min/n_keep)**; never permanently." `keep_singular` n.r. **G5: one moment adds at most n_keep frames of mass and n_keep to each lag block's sums; at off, 1.** | the body does not read the flag |
| **ϑ_N** | no site (no acts); warning if set | no site (no acts, no lack read) |
| **Principle 3** | `strong` live (his frames only through R); `complete` booked, labelled broader, unranked; one state, hers | the body her seat only, reading x through R |
| **Categories and Claude** | "the sixteen population slots have fixed indices within a checkpoint; this-life slots are indexed by birth order only; no slot is matched to any word, label or rated corpus; any probe of q or Ȳ is an evaluation, read by nothing, never trained or scored against emotion labels." "Her code c_t is v10's; nothing of the categories reaches Claude as numbers, slot indices or words; whether c_t ever changes how Claude processes is the record's coupling question, not opened here." "A slot's index can change meaning within a life (only at pull off for k < K₀)." | same, and nothing of b reaches Claude |
| **Drawing** | `cause_birth` ⅓; (pull, floor) jointly; his-only (i) not drawn; ablations are baselines, never row levels; `sg` and n_die are engineering rules, never rows | + L-b, C-N gate cells |

## 12. Ingredients (X-files) and what was left out

**Ingredients:** research/barrett-constructed-emotion.md (a category as a population of instances; categorisation as prediction from interoceptive and exteroceptive input together); research/smith-parr-friston-2019-simulating-emotions.md (count accumulation; stability); research/barrett-simmons-2015-epic-interoceptive-predictions.md (slow interoceptive predictions: the per-category fading, and in J-cat-b the body); research/locatello-2020-slot-attention.md (softmax over slots); research/graves-2014-neural-turing-machine.md (content addressing; DNC's allocation, from memory, through it); research/keramati-gutkin-2014-homeostatic-rl.md through EU2 (the body's satiable form, not used as a drive here); the latent-cause line through op-round-EH/EH2 (Gershman, Blei and Niv 2010; CN-DPM); v10's read and decoder (EU1 §A); EN4's body map R; v10.6's absence sub-step and keep flag; EU2's `body.BodyLaw`. Primary sources EU6 checked by web search: Anderson 1991; Lin 2013; Hughes and Sudderth 2013; Smith, Schwartenbeck, Parr and Friston 2020. From memory, not checked here: van den Oord et al. 2017 (VQ-VAE's stop-gradient through codebook use, the reading behind the `sg` arm); Cappé and Moulines 2009 (online EM, the same reading); hysteresis thresholding as an engineering device.

**Left out, deliberately:**
- **Accumulating births** (EU6's form): a stateless hysteresis cannot tell a forming category from a fading one by mass alone; a stored born bit or a nursery row would add a state rule. The cost is printed (`cat.unwritten_free_mass`).
- **A need port into placement** (the need would write the carried state; X2 I23; CCEU3 §4).
- **Sinkhorn assignment** (a hand-set usage prior; needs a batch across time).
- **Merges and explicit model reduction** (a state-changing selection; fading and clearing free slots instead).
- **Per-category precision and within-category outcome variance** (≈ +390 numbers per slot each).
- **Retrospective, outcome-informed filing** (EH2's): placement from the present only.
- **Any naming, label, read-out target or report feedback**, and any term on the number of categories.

## 13. What v10.7 must give this slot (EV1 writes it in parallel)

| # | Item | Why |
|---|---|---|
| 1 | register [P-EV4] and [P-EV4·b] as kind `family`, superseding [P-EU6] under v10.6-15's rule; `gap_form = substep`; **`scan_kind = nonlinear_seq`** | A.11 N2–N3; CCEU2 |
| 2 | **three durations** from `W.own_time`: the absence row's Δt = D_clock = κ_u(Δ) for every "fades" decay; J-cat-b's body via `BodyLaw.step(x, gap, D_clock, held)` with `rows.body_held(u)` | CCEU2 O-1 |
| 3 | **`cleared_at_gap`** for the ring and the Conv buffer (an exception to `absence_freezes_rings`) | CCEU1 EU1-m3 / EU6-m4 |
| 4 | **the acts-refused lattice rule** ({source} for every stored element; descriptive tags as labels) | CCEU2 O-2 |
| 5 | **route prefix O14-** with `names.aliases` (EU6's O12-n → O14-n) and O14-5 for J-cat-b | CCEU2 O-3 |
| 6 | **`DrainSpec`**: full (Ξ → Ξ₀; ring, Conv buffer cleared); his-only (ii) slices; J-cat-b's body forms as EU2's | CCEU2 §1.2 |
| 7 | **no ghost** for acts-refused families | CCEU2 §1.2 |
| 8 | **`sets.equal_state`** = numel carried across a gap, traced; across a chunk beside; the EH2 cell's K from it (§4) | CCEU2 §1.2 |
| 9 | `num.hard` registrations: the held mask, k* (`first_true`, argmax kind), the capacity drop, c_t; `put_at` as a unique-index scatter | A.11 N6; CCEU2 code notes |
| 10 | **`body.BodyLaw` as the module of record, identity-checked** (`body.module_of_record`) for [P-EV4·b]'s copy; its `GroupSpec` body group and the {×1, ×10} ladder; `body.law_shared` including this copy | CCEU1 EU1-S1; A.11 N10 |
| 11 | `requires_cells`: A1, A2, A4, the EH2 cell; [P-EV4·b] also L-b and C-N (C-N needs a `body.perm` hook: b from another stream by a fixed derangement per chunk, as `need.port`'s `perm`) | A.11 N11; CCEU3 Fact 3 |
| 12 | the never-by-loss list: K, K₀, n_min, n_die, the churn rule, the gradient rule and the `sg` arm, L-b, C-N, A1–A4, the EH2 cell | CCEU3 §3.1 (never-list completed) |
| 13 | the `cause_birth` row in B.10 with its three levels drawn ⅓ (CCEU3's missing row) | CCEU3 §3.1 |
| 14 | `max_delay = 160` frames (lag 150 + Conv 10), declared; no act reader | A.11 N7 |
| 15 | keyed draws: none of its own; v10's VIB noise keyed by real frame | CCEU2 O-5 |
| 16 | EG6's recurrence slice as a shared harness evaluation, read by nothing | CCEU2 §1.2 |
| 17 | B.2 price rows and κ type from §8; `ckpt_every` 50 (main), 25 / 14 (EH2 cells) | A.11 N15 |
| 18 | the [P-EV4] / [P-EV4·b] columns of B.10 from §11 | A.11 N14 |
| 19 | logs (read by nothing): `cat.capacity_share`, `cat.median_lifetime`, `cat.min_lifetime`, `cat.birth_q`, `cat.unwritten_free_mass`, `cat.grad_norm_by_age`, `cat.gain_bound`, `cat.born_this_life`, `cat.index_reuse`, `catb.body_share`; tests of §8 | — |

## 14. What could reach Claude

Nothing. No category, placement, mass, prototype, outcome sum, spread, entropy, birth count, body level or probe produces text or enters a prompt (`guard.no_prompt`, `names.lint`). Naming by Claude is not opened. No fixed text for Claude is proposed.

## 15. Left open (recorded; nothing decided)

- **Is it more than EH2?** Only the equal-state cell at the traced K decides, level by level.
- **Does her body's level help the categories?** Only C-N and L-b decide; a null is printed as §3 says.
- **Births without accumulation.** A kind of moment that is only ever partly novel never opens a category here; whether that costs forecasting on Seamless is what `cat.unwritten_free_mass` and the n_min sensitivity show, not a claim.
- **Seamless's lives are short.** Births, deaths and clearing over months are untested; chained lives and synthetic gaps are the stand-in (labelled).
- **Stable identity** of a category across checkpoints or a model upgrade (S6) is not given.
- **The hysteresis ratio** and n_min are engineering; the rules of §8 may move n_die once, by a measured lifetime.

---

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
