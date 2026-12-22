# EV5: the need family frozen on the code of record (one `BodyLaw` and one `need.port` as one code object, identity-checked across A, B and C)

Designer EV5, round EV, 2026-12-22, under the operator decision of 2026-12-21. Slot: the EV5 row of op-round-EV/00-brief.md. It deepens EU2 (op-round-EU/EU2-need-family-one-body-law.md) and answers CCEU1, CCEU2 and CCEU3 on it. **Nothing was trained, simulated or run on data. No data was opened.**

## Count and length, first

- **Equations: three display lines per setting, each one assignment** (a tuple counts as one, CCER1's R-R1; CCES1's R-S1). Three settings, each a complete operation on its own, none reading another's lines: **A** J-allo-a (the satiable body with her acts hosted), **B** J-vp-n (the turn-taking memory read keyed by need), **C** J-rp-hq·𝒮 (replay's need join on the composed step, compact display).
- **Length against the parent: identical, to the token, in every setting.** The nine display blocks below are EU2's, byte for byte (copied by script from the parent file, not retyped). Every repair in this file is code, a test, a declaration, a cell or a label. **No line, symbol or token is added or removed**, which is what CCEU1 asked of this slot ("nothing displayed changes").
- **Counting convention:** CCEB1's, as kept through CCEN1's R-N1 and CCEO1's R-O1 to R-O6; CCER1's state-rule column; CCES1's R-S1 for tuples. Tokens come from CCEH1's `len.py`, copied unchanged from /tmp/claude-0/EU2/ into /tmp/claude-0/EV5/ and run over the nine blocks, labels included. R is counted as filed: R sym. and R wr. (+79 on the ER1/EN4 footing for A and C; +83 on the EQ6/ES3 footing for B). Cross-family comparisons are made on R sym. (CCET1's ruling (ii)). **CCEU1's glue footing:** the script glues a macro to the next letter after a thin space; the script's numbers stay binding, and the de-glued figure is printed beside where it differs (C only: v10's read inside (3·rp-n)). A private count, not evidence.

| Setting | Lines (my run of the unchanged script) | Weak / R sym. / R wr. (binding) | De-glued, beside | EU2 parent (CCEU1's recount) | **Longer or shorter** | State rules |
|---|---|---|---|---|---|---|
| **A** J-allo-a | (1·b) 219, (2·s) 123, (3·r) 120 | — / **462 / 541** | same | 462 / 541 | **identical (0)** | 1 |
| **B** J-vp-n | (1·n) 365, (2) 167, (3·n) 114 | **619 / 666 / 749** | same | 619 / 666 / 749 | **identical (0)** | 3 |
| **C** J-rp-hq·𝒮 compact | (1·rp-𝒮) 352, (2·rp) 206, (3·rp-n) 186 | — / **744 / 823** | 746 / 825 | 744 / 823 | **identical (0)** | 4 |

The 𝒮 definition is the same byte string in (1·b), (1·n) and (1·rp-𝒮), and d̂ the same byte string in (3·n) and (3·rp-n) (string match in my private file; not evidence). The new identity check of §1 makes the *code* behind those strings one object too.

---

## The three equations

**Setting A: J-allo-a** (her acts hosted by the harness's act path).

$$
\textbf{(1·b) body}\qquad b^p_t=\mathcal S_{\Delta t^b_t}\big(b^p_{t-1};\,x^p_t,\,\mathbb 1^{\rm gap}_t\big),\quad \mathcal S_\Delta(b;x,\gamma)=b^\ast+(b-b^\ast)\odot e^{-\Delta\odot(\iota(x)+\ell(x,\gamma))},\ b^\ast=\iota(x)\oslash\big(\iota(x)+\ell(x,\gamma)\big),\quad \big(\iota(x),\ \ell(x,\gamma)\big)=\big(\Lambda(\mathrm{MLP}_{\iota}\,x),\ \Lambda(\mathrm{MLP}_\ell[x;\gamma])\big),\quad \Lambda(u)=r_{\rm lo}\big(r_b/r_{\rm lo}\big)^{\sigma(u)},\quad x^p_t=\big[\hat g^p_t;\ \hat g^{\bar p}_t\big],\quad \hat g^p_t=\Big(m^p_t\odot\textstyle\sum_k\tilde q^p_kG_k(\hat z^p),\ m^p_t\Big),\ (\tilde q^p,\hat z^p)=R(f^p_t,m^p_t)
$$

$$
\textbf{(2·s) incentive}\qquad s^p_{i,t}=\Big[\Psi\big(\hat b^p_t\big)-\Psi\big(\mathcal S_{\tau_c}(\hat b^p_t;\,P^pg_i,\,0)\big)\Big]_+,\quad \Psi(b)=\big\|\omega\odot[\theta-b]_+\big\|_4^2,\quad \hat b^p_t=b^p_t\odot e^{-T_a\odot\ell(x^p_t,0)},\quad g_t=\Big[\hat g^{\circ}_t-(1-\vartheta)\odot\mathrm{sg}\big(\hat a_t-\hat a^{\rm tw}_t\big);\ \hat g^{\bullet}_t\Big]
$$

$$
\textbf{(3·r) read}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=D_\theta\Big(\mathrm{VIB}\big(\Pi[\,x^{\circ}_t;\ o^r_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big),\quad o^r_t=\Big[\textstyle\sum_{i\in\{t\}\cup\mathcal W_t}\operatorname{softmax}_i\big(x^{\circ\top}_tW_{Q,j}^{\top}W_{K,j}\,g_i/\sqrt{d_k}+\beta_j\,s^{p(r)}_{i,t}\big)\,W_{V,j}\,g_i\Big]_{j=1}^{H}
$$

**Setting B: J-vp-n** (line (2) is J-vp's memory, unchanged).

$$
\textbf{(1·n) projection and body}\qquad \big(\pi_t,\ b_t\big)=\Big(\operatorname{softmax}\big(U_\pi h_t+U_r^{\top}M_{t-1}^{\top}k_t\big),\ \mathcal S_{\Delta t^b_t}\big(b_{t-1};\,\hat g_t,\,\mathbb 1^{\rm gap}_t\big)\Big),\quad h_t=a_t\odot h_{t-1}+(1-g_t)(1-a_t)\odot W_h\big[\xi^{\circ}_t;\ \xi^{\bullet}_t;\ \xi^{\circ}_t\odot\xi^{\bullet}_t\big],\quad a_t=e^{-\Delta t_t\,\mathrm{softplus}(W_a[\xi^{\circ}_t;\,\xi^{\bullet}_t]+b_a)},\quad k_t=\mathrm{nrm}(W_k h_t),\quad \xi^r_t=E\big(x^r_{t-7\ldots t}\big),\quad \mathcal S_\Delta(b;x,\gamma)=b^\ast+(b-b^\ast)\odot e^{-\Delta\odot(\iota(x)+\ell(x,\gamma))},\ b^\ast=\iota(x)\oslash\big(\iota(x)+\ell(x,\gamma)\big),\quad \big(\iota(x),\ \ell(x,\gamma)\big)=\big(\Lambda(\mathrm{MLP}_{\iota}\,x),\ \Lambda(\mathrm{MLP}_\ell[x;\gamma])\big),\quad \Lambda(u)=r_{\rm lo}\big(r_b/r_{\rm lo}\big)^{\sigma(u)},\quad \hat g_t=\big[\hat g^{\circ}_t;\ \hat g^{\bullet}_t\big],\quad \hat g^p_t=\Big(m^p_t\odot\textstyle\sum_k\tilde q^p_kG_k(\hat z^p),\ m^p_t\Big),\ (\tilde q^p,\hat z^p)=R(f^p_t,m^p_t)
$$

$$
\textbf{(2) memory}\qquad M_t=\bar M_0+\operatorname{clip}_{\rho_P}\Big(a^M_t\,(M_{t-1}-\bar M_0)+m_s\,k_s\big(U_r(\hat y_s-\pi_s)\big)^{\top}\Big),\quad s=t-H-1,\quad \hat y_s=\mathrm{onehot}\Big(\big[\mathbb 1\big[\tfrac{1}{|\beta_j|}\textstyle\sum_{i\in\beta_j}\mathbb 1[w_v^{\top}x^r_{s+i}+b_v>0]>\tfrac12\big]\big]_{r,j}\Big),\quad m_s=\varsigma_s\,n_s\,\sigma(w_\eta^{\top}h_{s-1}+b_\eta),\quad a^M_t=e^{-\Delta t_t\max(\mathrm{softplus}(w_M^{\top}h_{t-1}),\,r_{\min})}
$$

$$
\textbf{(3·n) need-keyed read}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=D_\theta\Big(\mathrm{VIB}\big(\Pi[\,h_t;\ U_r\pi_t;\ M_t^{\top}q_t;\ \mathbf 1_r\,]\big),\ \kappa_t,\ \varphi(\tau)\Big),\quad q_t=\mathrm{nrm}\big(W_k h_t+W_d\,\hat d_t\big),\quad \hat d_t=\big[\theta-b_t\odot e^{-T_a\odot\ell(\hat g_t,0)}\big]_+
$$

**Setting C: J-rp-hq·𝒮 on the composed step, compact display** (line (2·rp) byte-identical to ES5 and ER4).

$$
\textbf{(1·rp-𝒮) tagged store and body}\qquad \big(\mathcal I_t,\,b_t\big)=\Big(\operatorname{top}^{\,u_t}_{N}\big(\mathcal I_{t-1}\cup\mathcal C_t\big),\ \mathcal S_{\Delta t^b_t}\big(b_{t-1};\,\hat g_t,\,\mathbb 1^{\rm gap}_t\big)\Big),\quad j=\big(k_j,\,\zeta_j,\,h_j,\,a_j,\,y_j,\,m_j,\,\varsigma_j,\,\pi_j\big),\quad k_j=\mathrm{nrm}\big(\Theta_K[\,c^{w}_j;\,e_{h_j}\,]\big),\quad \zeta_j=\mathrm{nrm}\big(W_\zeta\,\mathrm{sg}[\,z_{t_j};\,b_{t_j}\,]\big),\quad u_{j,t}=\gamma_u^{\,\delta t_t}\,u_{j,t-1}+\pi_j\,\chi_{t,j},\quad \mathcal S_\Delta(b;x,\gamma)=b^\ast+(b-b^\ast)\odot e^{-\Delta\odot(\iota(x)+\ell(x,\gamma))},\ b^\ast=\iota(x)\oslash\big(\iota(x)+\ell(x,\gamma)\big),\quad \big(\iota(x),\ \ell(x,\gamma)\big)=\big(\Lambda(\mathrm{MLP}_{\iota}\,x),\ \Lambda(\mathrm{MLP}_\ell[x;\gamma])\big),\quad \Lambda(u)=r_{\rm lo}\big(r_b/r_{\rm lo}\big)^{\sigma(u)},\quad \hat g_t=\big[\hat g^{\circ}_t;\ \hat g^{\bullet}_t\big],\quad \hat g^p_t=\Big(m^p_t\odot\textstyle\sum_k\tilde q^p_kG_k(\hat z^p),\ m^p_t\Big),\ (\tilde q^p,\hat z^p)=R(f^p_t,m^p_t)
$$

$$
\textbf{(2·rp) replay write}\qquad M^p_t=M^p_0+\operatorname{clip}\Big(\bar M^p_t-M^p_0+\frac{\eta^p_t}{\max(1,\|\varsigma_t\|_\infty)}\sum_{j}\chi_{t,j}\,\big(\varsigma_j\odot m^p_j\odot(y^p_j-\bar M^p_t\phi_j)\big)\phi_j^{\top},\,-\beta,\,\beta\Big),\quad \chi_{t,j}=\rho_t\operatorname{softmax}^{R}_{j\in\mathcal I_{t-1}\cup\mathcal C_t\cup\{\varnothing\}}\big(s_\chi\,\hat q_t^{\top}k_j+\zeta_j^{\top}A\,\zeta_t+\alpha_{h_j}(a_j)+\log\pi_j\big),\quad \phi_j=\mathrm{nrm}\big(\Theta_\phi[\,k_j;\,\zeta_j\,]\big),\quad \bar M^p_t=M^p_0+\min\big(e^{-\lambda_t\Delta t^{\ell}_t},\,e^{-r_{\min}\Delta t_t}\big)\odot(M^p_{t-1}-M^p_0)
$$

$$
\textbf{(3·rp-n) need-keyed read}\qquad\big(\mu^r_t(\tau),\,\sigma^{2\,r}_t(\tau)\big)\;=\;\big(L\,G_\tau\,o^r_t,\ 0\big)\;\oplus\;D_\theta\Big(\mathrm{VIB}\big(\Pi[\,o^r_t;\ \bar\kappa^r_t;\ c^r_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big),\qquad o^r_t=\Big[M^p_t\,\mathrm{nrm}\big(\Theta_\phi[\,\mathrm{nrm}(\Theta_Q[\,c^r_t;\,e_h\,]+W_{d,h}\,\hat d_t);\,\zeta_t\,]\big)\Big]_{p,\,h=1}^{7},\quad \hat d_t=\big[\theta-b_t\odot e^{-T_a\odot\ell(\hat g_t,0)}\big]_+,\quad \zeta_t=\mathrm{nrm}\big(W_\zeta\,\mathrm{sg}[\,z_t;\,b_t\,]\big),\quad z_t=o^{\circ}_{t-1}\big|_{\hat d=0}
$$

Under `strong` and `complete`, B's code inputs x^r are read through her body map (EQ6's and ES3's (1s) block, unchanged, counted inside B's R sym. footing, +20), as filed.

### Where-list (EU2's holds item for item, except where marked ▲)

- **The body law** 𝒮 in all three settings is computed by **one class object, `engine.body.law.BodyLaw`**, instantiated once per setting (one parameter copy per family). ▲ v10.7 imports this class and does not restate it (§1). b ∈ (0, 1)⁸ per seat in A (both seats; his seat on detached copies), her seat only in B and C; fp32, TF32 off.
- MLP_ι: 260 → 128 GELU → 8; MLP_ℓ: 261 → 128 GELU → 8 (reads γ); Λ maps to [r_lo, r_b] = [1/172,800, 1] s⁻¹ (engineering). The rates read the input and the gap flag only, never b, d̂, θ, T_a, a read, a share, a key or W_d (X2 I23).
- ▲ **The folded frame, with the duration formed by the host.** Δt^b_t = Δt_t on an ordinary frame. On the first real frame after a gap the law is applied twice and composed into one affine pair: the absence at the absent frame x_∅ (ĝ = (0, 0) on both halves), γ = 1, for **D_flow = κ_u(Δ)·(1 − 𝟙^held), which the host's `W.own_time` forms and passes in** (CCEU1 EU1-S1; CCEU2 O-1, O-4); then the real frame at γ = 0 for 0.1 s. The body reads D_flow only; every decay a setting declares "fades" (B's h and M, C's map) reads **D_clock = κ_u(Δ)**; ages and stamps read **Δ_raw**. The real frame is never read with the gap flag; the anticipated state and the lack read the real frame's load ℓ(·, 0).
- Birth: b ← b*(x_∅, 1) (`BodyLaw.rest`); no gradient across a birth; no reset at a new partner.
- θ = ξ_max σ(θ̃), ξ_max = 0.9, initialised at 0.45; T_a = 60 s · σ(T̃_a), initialised at ≈ 10 s.
- ▲ **One dead-zone backward, one function object, `need.DeadZone`** (EU1's custom autograd function; EU2's `ramp_st` retired): forward max(z, 0) + 0.0, exactly +0.0 at and below the level; backward g·σ(βz). β_r = 10 for every dead zone of the lack (A's revival tail, B's and C's linear lack); A's outer incentive ramp calls the same function at β_s = 20 (A's record pricing, outside the law).
- ▲ **One need port, `need.NeedPort`**: all read windows in one call; it takes a pre-norm base [B, H_d, d_q], the lack d̂ [B, 8] and an optional sham index, and returns **(key, twin) = (nrm(base + W_d d̂), nrm(base))**, with W_d d̂ its own product. ▲ **One normaliser, `need.nrm` = F.normalize(·, dim = −1, ε = 10⁻¹²)**, used for both base keys and the port. W_d entries 𝒩(0, 1/(8·d_q)): H_d = 1, d_q = 32 in B; H_d = 7, d_q = 64 in C.
- A, B and C otherwise as EU2's where-list (A: ring of 600 records with the share field σ, Ψ with n = 4, m = 2, H = 4 heads; B: 256 joint voice-activity classes, h ∈ ℝ¹²⁸, M ∈ ℝ^{32×50}, write of moment s = t − 21, only the read uses q_t; C: store N = 4,096, R = 16 replays per frame, z_t the need-free read, `gap_substep` without a body step).

### In words

- She carries eight unnamed slow numbers, her body. What fills and drains them is learned from both people's faces and voices, read through her own body map. Each has a learned level above which it is "enough".
- Where a number is short of its level, the lack can only change how she reads: which moments of the last minute she recalls (A), which direction of this partner's timing memory she reads (B), how she reads the map replay writes (C). When nothing is short, every read is the read with no body, bit for bit, whatever came before.
- **New in EV5:** the law and the port are now one piece of code in fact, not only in the displays. The code base imports it; a test fails if any family, host or join builds a second copy. The trajectory is checked against a separate, deliberately plain runner that shares no code with it. Each need-bearing setting has a sham-need cell at equal state. Every engineering value is fixed in one table before any run.
- Nothing names a situation, a behaviour, a feeling, a need, a kind of moment or a timescale that matters.

---

**Read:** op-round-EV/00-brief.md (Rules for a design, followed as written; the EV5 row); problem-core-operation.md (both decisions, the 2026-12-21 one last); brief.md at the repository root (there is no research/mechanism/brief.md); report.md's summary, the open list with its round-EU context notes, and Report 146; critic-CCEU1.md, critic-CCEU2.md and critic-CCEU3.md (every section on EU1 and EU2, the joins, the sets, the slots, table J and the rulings); EU2 in full; EU1 §A where-list v10.6-1, -6, -8, §2.3, A.10, A.11 and B.10. training/data/README.md was opened for its file list only; loader.py and research/data-prep/ were not reopened (the shapes are v10's, as EU2 and CCEU2 quote them). **No data was opened.** No web search was run; citations from memory say so.

**Private files** in /tmp/claude-0/EV5/ (none of this is evidence): `len.py` (CCEH1's script, unchanged), `ev5eq.md` (the nine blocks, extracted from EU2 by script; counts above; byte identity of 𝒮 and d̂), `price.py` (blocks and sets on CCEU2's footing), and a two-line numpy check (max(−0.0, 0) + 0.0 = +0.0; the 99th percentile of ‖W_d d̂‖ at birth).

---

## 1. The shared serious objection first: one body law and one need port as one code object

**The objection (CCEU1 EU1-S1, serious, shared by EU1 and EU2; CCEU2 O-4 and §1.2).** EU1 §2.3 and EU2 §2.5 filed two different modules under the same names: who forms the absence duration, the members, the dead-zone backward, the runner, the parameter names, the ladder base for replay, and what the need port takes and returns all differed. EU2's `run` returned `run_fused`, so its bit test compared the fused kernel with itself. `body.law_shared` compared families, not the host's class with [P-EU2]'s, so both files would have passed their own tests.

**The repair, in one sentence.** One module file, `engine/body/law.py`, is **the code of record** (EU2's module, the owner's and the superset, with CCEU1's and CCEU2's amendments taken from EU1); v10.7 and every [P-*] setting or join that runs the body or the port **import its class objects**; a new identity test fails if any second implementation exists; and the trajectory is tested against an independent runner that shares no code with it.

### 1.1 Each row of the conflict, closed to one value

| Item | EU1 (v10.6) | EU2 | **EV5: the code of record** | Source of the choice |
|---|---|---|---|---|
| Who forms the absence duration | host: `composed(x, gap, D_flow, dt)`; "no family forms it" | the law: `step(x, gap, D_clock, held)` forms D_clock·(1 − held) | **host**: `W.own_time(Δ, cfg) → (Δ_raw, D_clock, D_flow)` forms D_flow with `held` per variable; the law takes D_flow. `rows.body_held` is retired (an alias that reads `W.own_time`) | CCEU1 EU1-S1 amendment 1; CCEU2 §1.2 row 1, O-1 |
| Method name | `composed` | `step` | **`composed(x, gap, D_flow, dt = 0.1) → (A, B, ℓ)`**; `step` retired (`names.aliases` maps and raises) | CCEU2 §1.2 row 1 |
| Members | `coef`, `composed`, `apply`, `lack` (anticipation inside) | + `run`, `run_fused`, `rest`, `anticipated` | **`coef`, `composed`, `apply`, `run`, `rest`, `anticipated`, `lack`**, the properties `theta`, `T_a` | superset (CCEU1) |
| Dead-zone backward | `DeadZone` (autograd Function) | `ramp_st` (straight-through by softplus) | **`need.DeadZone` only; `ramp_st` retired.** Forward max(z, 0) + 0.0 (always +0.0 below the level); backward g·σ(βz). A's outer ramp (β_s = 20) and the law's lack (β_r = 10) call the same function object | CCEU2 §1.2 row 2 (the two backwards round differently) |
| Runner | none | `run` = `run_fused` (the test compared the kernel with itself) | **`run` = `RunFused` (one sequential kernel per chunk, forward and reverse); `run_ref` is a separate test-side runner that imports nothing from the module** (§1.3) | CCEU2 §1.2 row 3; EU2-T1; CCEU1 EU2-m1 |
| FMA contraction | — | "off", unspecified | **round-to-nearest intrinsics named in the kernel**: CUDA `__fmul_rn`, `__fadd_rn`; under Triton, fp fusion disabled for this kernel (from memory: the `enable_fp_fusion` compile option), and `body.run_fused_bit` names which | CCEU1 EU2-m1; CCEU2 §1.2 row 3 |
| Parameter names (state-dict layout) | `MLPk`, `tau_a`, `rho`, `x_absent` | `MLPi`, `T_a`, `Lam`, `x_abs` | **EU2's (the display's letters): `MLPi`, `MLPl`, `th`, `ta`, buffer `x_abs`**; `nest.bodylaw_et2` loads ET2 checkpoints through one fixed key map | CCEU2 §1.2 row 4 |
| Normaliser | v10's `nrm` | `F.normalize` (an ε clamp) | **`need.nrm` = F.normalize(·, dim = −1, ε = 10⁻¹²)**, one function object, used by both base keys and the port | CCEU1 EU1-S1 amendment 3 |
| Need port's call and return | `forward(base, d̂, w) → (key, twin)`, one window per call | `key(base, dn, perm) → key`, all windows | **`NeedPort.forward(base [B, H_d, d_q], d̂ [B, 8], perm = None) → (key, twin)`**, all windows in one einsum, the sham index inside | CCEU1 amendment 2; CCEU2 §1.2 row 5 |
| Port tests | `_twin_equal`, `_split_product`, `_write_blind`, `_inert_empty`, `_init_scale` | `surrogate_reach`, `sham_derangement`, `init_norm` | **one namespace `port.*`: all eight** | CCEU2 §1.2 row 5 |
| Ladder base for replay | ×10 ("ET3's base") | ×1 in every family | **×1 for every [P-EV5] setting**; the rule moves ×1 → ×10 only. [P-ET3] as filed keeps ×10, printed "ET3's base" | CCEU1 EU1-S1; CCEU2 §1.2 row 9 |
| Identity of the object | not tested | not tested | **`body.module_of_record`** (§1.3) | CCEU1 EU1-S1 |

Values: none of these choices changes a forward value. `DeadZone` and `ramp_st` agree bit for bit in the forward wherever z ≠ −0.0 and differ in backward rounding only; the host-formed D_flow equals EU2's in-law product bit for bit (same two operands, same order). U2's "+0.0 at satiation" now holds by the function's form (max(−0.0, 0) + 0.0 = +0.0 in IEEE round-to-nearest; checked privately), and in any case W_d·(±0.0) added to a finite base returns the base exactly.

### 1.2 The module of record (code)

```python
# engine/body/law.py -- THE code of record for [P-EV5] A/B/C, v10.7's host, and any join that runs the body or the port
def nrm(v): return F.normalize(v, dim=-1, eps=1e-12)                    # need.nrm: the one normaliser
class DeadZone(torch.autograd.Function):                                # need.DeadZone: the one dead-zone backward
    @staticmethod
    def forward(ctx, z, beta): ctx.save_for_backward(z); ctx.beta = beta; return z.clamp_min(0.) + 0.   # +0.0 at/below
    @staticmethod
    def backward(ctx, g): (z,) = ctx.saved_tensors; return g * torch.sigmoid(ctx.beta * z), None
class BodyLaw(nn.Module):                                               # body.BodyLaw: one instance per setting
    n, r_lo, r_b, xi_max, beta_r = 8, 1/172_800, 1.0, 0.9, 10.          # engineering (frozen, §12)
    def __init__(s, d_x=260):                                           # x = [g_own; g_other] (R's readings, m-masked)
        s.MLPi, s.MLPl = MLP(d_x, 128, 8, act=GELU), MLP(d_x + 1, 128, 8, act=GELU)
        s.th, s.ta = Parameter(zeros(8)), Parameter(full((8,), logit(10/60)))   # theta 0.45; T_a ~ 10 s
        s.register_buffer('x_abs', zeros(d_x))                          # the absent frame: g = (0, 0)
    def Lam(s, v): return s.r_lo * (s.r_b / s.r_lo) ** sigmoid(v)
    def coef(s, x, gam, D):                                             # x [..,d_x], gam [..,1], D [..,8] -> (A, B, l) [..,8]
        i, l = s.Lam(s.MLPi(x)), s.Lam(s.MLPl(cat([x, gam], -1))); a = exp(-D * (i + l)); return a, (1 - a) * (i / (i + l)), l
    def composed(s, x, gap, D_flow, dt=0.1):                            # D_flow from W.own_time (held inside); gap bool [..,1]
        one = ones_like(D_flow[..., :1])
        ag, bg, _ = s.coef(s.x_abs.expand_as(x), one, D_flow)          # absence at the absent frame, gamma = 1
        af, bf, l = s.coef(x, 0 * one, full_like(D_flow, dt))           # the real frame, gamma = 0
        ag, bg = where(gap, ag, 1.), where(gap, bg, 0.); return af * ag, af * bg + bf, l   # exact (af, bf) off gaps
    def apply(s, b, A, B): return A * b + B                             # eager: two correctly rounded ops
    def run(s, b0, A, B): return RunFused.apply(b0, A, B)               # one sequential kernel per chunk; __fmul_rn/__fadd_rn
    def rest(s): return s.coef(s.x_abs, ones(1), full((8,), inf))[1]   # birth balance b*(x_abs, 1)
    theta = property(lambda s: s.xi_max * sigmoid(s.th)); T_a = property(lambda s: 60. * sigmoid(s.ta))
    def anticipated(s, b, l): return b * exp(-s.T_a * l)                # b-hat under the real frame's load
    def lack(s, b, l): return DeadZone.apply(s.theta - s.anticipated(b, l), s.beta_r)   # d-hat
class NeedPort(nn.Module):                                              # need.NeedPort: B (H_d 1, d_q 32), C (H_d 7, d_q 64)
    def __init__(s, d_q, H_d, n=8): s.Wd = Parameter(randn(H_d, d_q, n) / math.sqrt(n * d_q))
    def forward(s, base, dn, perm=None):                                # base [B,H_d,d_q] formed apart; dn [B,8]
        dn = dn if perm is None else dn[perm]                           # sham cell: need.derange's index (no fixed points)
        return nrm(base + einsum('hqv,bv->bhq', s.Wd, dn)), nrm(base)   # (key, twin); own product, then added
```

32 lines with the header comment. `RunFused` (forward b_t = A_t·b_{t−1} + B_t in order; reverse g_{b,t−1} = A_t·g_{b,t}, g_{A,t} = g_{b,t}·b_{t−1}, g_{B,t} = g_{b,t}) and `need.derange(B, key) → perm` (a keyed random derangement of batch rows, one per chunk) sit in the same file, below the line count, with no logic beyond these formulas. A's drive Ψ, its revival tail T (reading `BodyLaw.beta_r`) and its incentive (calling `DeadZone` at β_s = 20) stay A's.

### 1.3 The three tests that make it one object

- **`body.module_of_record`** (phase 0b; an identity test, not a value test). For every configured setting, host and join: `type(f.body) is engine.body.law.BodyLaw`, `type(f.port) is engine.body.law.NeedPort` where a port exists, and v10.7's `host.body_cls`, `host.port_cls`, `host.dead_zone`, `host.nrm` are those same objects (`is`, never `isinstance`, so a subclass fails). A source scan of the package fails if any other file defines a class named `BodyLaw` or `NeedPort`, or a function named `composed`, `ramp_st` or `dead_zone`, outside `engine/body/law.py` and the test-side reference. The file's hash is printed in every run header.
- **`body.run_fused_bit`** (phase 0b; deterministic mode). `run_ref` lives in `tests/body_ref.py`, imports only torch, and is the plain per-frame loop `b = torch.add(torch.mul(A[:, t], b), B[:, t])`. `body.ref_independent` asserts that its import graph excludes `engine.body`. On a synthetic chunk of 600 frames, B = 64, both seats, with ≥ 2 folded gaps, a birth, `held` ∈ {0, 1} per variable and all three clock forms: **the forward is bit for bit**; the backward (gradients in b₀, A, B) holds to |Δ| ≤ 10⁻⁶ + 10⁻⁶|g| (v10.6's O-3 form), because gradient accumulation order differs from autograd's (CCEU2). The kernel's intrinsics are named in the test's output.
- **`body.display_ref`** (phase 0b; tolerance). An fp64 re-implementation of the display's closed form, b* + (b − b*)⊙e^{−Δ⊙(ι + ℓ)}, written from (1·b)'s text, applied twice on gap frames (absence, then frame). It is compared with `apply(composed(…))` in fp32 at 10⁻⁶ + 10⁻⁶|b|. This checks the code against the display, which EU2's tests never did.
- Kept: **`body.law_shared`** (the three settings with copied parameters give bit-identical (A, B, ℓ), b, b̂, d̂, keys and backward on one chunk; now a regression test on shapes, since identity makes it nearly automatic), `body.scan_vs_run` (ET2's `lin_scan` as a tolerance-tested engineering form, never the runner of any bit test), and **`body.loop_is_ref`**: A with acts steps the body per frame with `apply`, which is `run_ref`'s op sequence, so the lean and per-frame trajectories are bit-equal at equal inputs.

### 1.4 What this asks of EV1 (written in parallel)

v10.7's §2.3 becomes a pointer: "`BodyLaw`, `NeedPort`, `DeadZone`, `nrm` and `derange` are imported from engine/body/law.py ([P-EV5]'s code of record); v10.7 defines none of them." Host items that the module reads (`W.own_time`, `det_mode`, `num.hard`, the registries) are v10.7's; where v10.7 words a host item differently, [P-EV5] follows v10.7. **Where v10.7's text and this module differ on the module itself, the module governs**, and `body.module_of_record` is the arbiter. Every row is in §13.

---

## 2. Every objection from the EU critics against EU2, with its repair and where it sits

| # | Critic, item | Objection | Repair (in this file) | Where |
|---|---|---|---|---|
| 1 | CCEU1 EU1-S1 (serious, shared); CCEU2 O-4 | one body law and one need port are two code objects; EU2's bit test compares a kernel with itself | **one module of record, imported by v10.7 and every setting; `body.module_of_record` by object identity; `run_ref` independent** | §1 |
| 2 | CCEU1 EU1-S1 (a); CCEU2 §1.2 row 1, O-1 | who forms D_flow | the host, through `W.own_time → (Δ_raw, D_clock, D_flow)`; `composed(x, gap, D_flow)`; `rows.body_held` retired | §1.1; where-list; §13 V-2 |
| 3 | CCEU1 EU1-S1 (b); CCEU2 §1.2 row 5 | the port's signature and return | `forward(base, d̂, perm) → (key, twin)`, all windows in one call | §1.1, §1.2 |
| 4 | CCEU1 EU1-S1 (c) | two normalisers | `need.nrm`, ε = 10⁻¹² stated, one object | §1.1, §1.2 |
| 5 | CCEU1 EU1-S1; CCEU2 §1.2 row 9 | the ladder base for replay | ×1 for every [P-EV5] setting; ET3's ×10 printed "ET3's base"; EU1's downward clause applies only from ×10 | §1.1; §12 |
| 6 | CCEU2 §1.2 row 2 | the two dead-zone backwards round differently | `DeadZone` only; `ramp_st` retired; A's outer ramp calls it at β_s = 20 | §1.1, §1.2 |
| 7 | CCEU2 §1.2 row 3; EU2-T1 | no independent runner; forward/backward bit claims | `run_ref` in tests, import-isolated; forward bit, backward to O-3's tolerance; `body.display_ref` | §1.3 |
| 8 | CCEU1 EU2-m1 | "FMA contraction off" is not what kernels do by default | round-to-nearest intrinsics named (CUDA) or fp fusion off (Triton), named in the test output | §1.1, §1.3; §13 V-3 |
| 9 | CCEU2 §1.2 row 4 | two state-dict layouts | EU2's letters; one key map for ET2 checkpoints | §1.1 |
| 10 | CCEU2 §1.2 row 6 | B's fast-path norm check is a hard comparison whose forced flip moves values by rounding | `hard.path` kind (forced flip compared at O-3's tolerance) | §13 V-4 |
| 11 | CCEU2 §1.2 row 7; EU2-T4 | two `max_delay` values for A and C; a percentile is not a bound | **one per setting: A 601, B 21, C none (to the life's end)**, certified on event-dense lives | §4 |
| 12 | CCEU2 §1.2 row 8 | R-N absent from `requires_cells` | R-N booked in every set holding C (+1.2) | §5; §11 |
| 13 | CCEU2 §1.2 row 10 | never-list and evaluation hooks | added (H_d, β_r, β_s, the ladder rule, initialisations, runner choice, the one-sided tail, recompute-on-change, **A-N, R-N, V-N, the derangement key**); `body.copy_compare`, `port.need_active_share`, `port.body_grad_share` | §12; §13 V-7, V-14 |
| 14 | CCEU2 §1.2 row 11 | [P-EU2] cannot nest ET3 on gap frames | **[P-EV5] supersedes ET3's join by recount, not by nest**, labelled "ET3's filed numbers at β_s = 20, T_a 30 s and ×10 are not reproduced"; `nest.ev5_on_eu2`: forward bit for bit, backward to tolerance | §13 V-12 |
| 15 | CCEU2 O-5 | keyed draws by chunk position change under pads | keys (seed, stream, interaction, real-frame counter, site) for A's VIB noise, A's act draws and `need.derange` | §5.1; §13 V-8 |
| 16 | CCEU2 §1.2 (equal state) | three definitions | numel carried across a gap (across a chunk printed beside); the three shams equal-state by construction under either | §5 |
| 17 | CCEU1 EU1-m3 | B's 8-frame code window is cleared at a gap; the freeze clause would raise | declared `cleared_at_gap` (zeroed, never pushed, on the absence row), with B's pending ring; A's ring frozen | §13 V-9 |
| 18 | CCEU1 EU1-m1, m2 | coverage on one life; forcing at t only | [P-EV5]'s `max_delay` certified on the eight synthetic lives with an event-dense one; forcing at first-taint frames (host) | §4; §13 V-5 |
| 19 | CCEU2 EU2-T2 | Adam at ε = 10⁻¹² walks θ on three copies | `body.theta_walk` per copy (path/displacement), printed beside the ladder's ratio | §10.2 |
| 20 | CCEU2 EU2-T3 | C's port may stay inert at ×1 and a 10 % active share | `port.need_active_share` printed at 1 %, 5 % and 20 % of the gate run, per host | §10.2 |
| 21 | CCEU1 EU2-m2 | "worst case ≈ 0.9" is an expectation | wording "E‖W_d d̂‖² = ‖d̂‖²/8, so ≈ 0.9 at d̂ = 0.9 everywhere"; `port.init_norm` prints the 99th percentile over draws (my numpy check: 1.16 in B, 1.09 in C) | §12 |
| 22 | CCEU1 EU2-m3 | U3's input-stream clause binds across a set | label "U3 holds per set only where no rendered act reads a need-bearing read" | §3 |
| 23 | CCEU1 §0 | glue footing | C's de-glued 746 / 825 printed beside the binding 744 / 823 | count |
| 24 | **CCEU3 objection 1 (ruling 7)** | U3's ν contains the body's rate parameters, which C's placement says reach writes | **U3 restated per setting on ν_need**, with where the body's rate parameters reach in each | §3 |
| 25 | CCEU3 objection 2 | A's twin is untrained | label beside A's twin: "a twin gain is the need's in the read only; it says nothing about whether the body learned levels"; **A-N booked** (a sham at equal state for A lean) | §5 |
| 26 | CCEU3 ruling 1 | R-N on the never-list | yes, beside L-bχ and L-b, never Rule A | §6; §13 V-7 |
| 27 | CCEU3 EV slot | R-N's admission rule; the record-level reach bar on synthetic streams only | one admission rule for the family (§5.3); the record-level reach **assert** is synthetic (phase 0b); **A2′ is computed on validation streams, printed, read by nothing** (found here: EU2 §4.2 put A2′ on training streams while EU2 §7 keeps alive conditions on validation and test splits) | §5.3; §10.2 |
| 28 | CCEU3 table J; objection 1 to EU1 | the `cause_birth` / `write_depth` row | the [P-EV5] column fills the renamed row ("erase; C erases in the map, the store retains; `cause_birth` no place; `write_depth` n.r.") | §15 |
| 29 | CCEU3 rulings 5, 6 | `ache.ages` in C; ϑ_N in A | carried verbatim | §6; §15 |
| 30 | CCEU2 §2.1, §3 | price and memory | unchanged; A-N priced; the fused runner's saved tensors | §11 |

**One catch of this file beyond the critiques:** EU2 §4.2 ran A2′ on training streams while EU2 §7 reserves alive conditions for validation and test splits (row 27).

---

## 3. U1–U4 for the family, with U3 on the need's parameters (CCEU3's seam closed)

Fixed other parameters; acts off in B and C; A with or without acts at a fixed input stream.

- **U1, the body in the box.** b ∈ (0, 1)⁸ for any durations and rates; 𝒮_Δ ∘ 𝒮_{Δ′} = 𝒮_{Δ+Δ′} at equal (x, γ); the folded frame is the composition of two affine maps; one frame moves each variable by at most 18.1 % of its distance to balance (1 − e^{−0.2}). *Proof:* ES2 §2.2.
- **U2, satiation exact with history.** At any frame where her lack is +0.0 on every variable, her need-bearing read equals the need-free read bit for bit, whatever came before (A's P1; B's N2, q_t = k_t; C's Proposition 3 per window). *Proof:* the parents', with `DeadZone` returning +0.0 and the port's separate product.
- **U3, writes are need-blind (restated; ▲).** Write ν_need for the need's own parameters: **ν_need^A = (θ̃, T̃_a, ω̃, τ̃_c, β̃); ν_need^B = (θ̃, T̃_a, W_d); ν_need^C = (θ̃, T̃_a, W_{d,·})**. The body's rate parameters (MLP_ι, MLP_ℓ) are not in ν_need, and where they reach is stated per setting:
  - **A:** no carried state reads ν_need^A. The body's rate parameters reach no carried state other than b itself and the ring's rate caches (pure functions of a stored record and those parameters, recomputed at each re-encoding); no write reads either.
  - **B:** h, M, the ring, π, k, the keep flags and the write weights read neither ν_need^B nor the body's rate parameters. In B the body reaches nothing carried but b (it is read only by d̂, which keys the read).
  - **C:** the store, u, χ and M read no part of ν_need^C (ET3's Proposition 2). **The body's rate parameters reach writes through b, by value, in the tags ζ = nrm(W_ζ sg[z; b]) that select replays: that is the `ache.ages` placement (§6), and L-b (ET3's Proposition 2′) is the lesion that removes it.** They receive no gradient through the tags (the stop-gradient); in B and C the body learns only through the port.
  - **Input-stream clause:** with her acts on (A), the need reaches later inputs through lived frames; that is the realised route, not a parameter path, and U3 does not cover it. **Label (CCEU1 EU2-m3), beside every set:** "U3 holds per set only where no rendered act reads a need-bearing read."
- **U4, the need selects; it does not invent.** A: a record's need bias is at most β_jΨ(b̂), and a moment whose full step lowers no deficit is worth exactly 0. B: ‖q_t − k_t‖ ≤ min(2, 2‖W_d‖₂‖d̂_t‖/‖W_k h_t‖); at an empty memory the need has no effect. C: ‖W_{d,h}d̂‖ < 0.9·√8·max_h‖W_{d,h}‖₂, and the read stays M times a unit vector.

**What U3 is not** (carried): invariance in ν_need at fixed other parameters, not independence of what training teaches. B's W_k serves both keys; C's selection may learn a function of the body's level that tracks the lack (`vpn.wk_share`, `rp.level_lack_r2`, read by nothing).

---

## 4. One `max_delay` per setting

| Setting | `max_delay` (frames) | Why | Certified on |
|---|---|---|---|
| **A** (lean and with acts) | **601** | the ring's lifetime + 1 (a record written at t leaves at t + 600); the body's own first effect is 1 frame | the eight synthetic lives, one event-dense (his change, presence and every mask at every frame) |
| **B** | **21** (H + 1) | the write of moment s = t − 21 | the same lives; the keep flags gate the write, so the event-dense life carries the bound |
| **C** | **none: to the life's end** | a stored item can be replayed into the map at any later frame while it stays in the store; a percentile of item ages is not an upper bound (CCEU2) | the run goes to each life's end (v10.6's replay rule) |

EU2's 600 for A and its phase-0a percentile for C are withdrawn. Label (CCEU1 EU1-m1): "an event-gated first effect may arrive later on real lives; coverage is certified on event-dense lives." The window is `max_delay + 20` (v10.6-1); forced flips at each site's first-taint frame as well as at t (host, CCEU1 EU1-m2).

---

## 5. The sham-need cells: one derangement, three cells, one admission rule

### 5.1 One sham mechanism
`need.derange(B, key)` returns a random derangement of the batch's rows (no fixed point), drawn once per chunk from the key (seed, stream batch, interaction, the chunk's first real-frame counter, `sham`). Under a sham, every read in the setting receives the lack, or the anticipated body, **of another stream of the batch**, at the same frame. Body, port, read and training are otherwise unchanged; only the pairing of her need with her own stream is broken. Test: `port.sham_derangement` (no fixed points; the same index under moved chunk boundaries, `iter.pad_identity`).

### 5.2 The three cells

| Cell | Setting | What is deranged | Equal state? | Status |
|---|---|---|---|---|
| **V-N** (ET5's) | B | d̂ into `NeedPort` | yes, by construction: B's writes read no ν_need and no body (U3) | booked (gate cell, with J-vp at equal parameters, as filed) |
| **R-N** (EU2's) | C | d̂ into `NeedPort`, per window | yes, by construction (U3; the tags read her own b, unchanged under the sham) | booked in every set holding C |
| **▲ A-N (new; booked on A lean)** | A | b̂ of both seats in the drive, so s_i prices this stream's records with another stream's anticipated body | **yes on A lean** (no carried state reads s; U3). **Not on the acts adder:** with acts, the sham changes her acts and so her later inputs (the realised route), so the cell is not equal-state; it is **not drawn on the acts adder** and printed as such | booked on every set holding A lean (+1.3, §11) |

A's need-free twin (β ≡ 0) stays A's decisive baseline. **Label beside it (CCEU3):** "a twin gain is the need's in the read only; it says nothing about whether the body learned levels." A-N answers the question the twin cannot: whether a gain needs *her own* body's state, or only the drive's extra parameters.

**Equal state** (CCEU2's one definition): numel carried across a gap, with numel carried across a chunk printed beside. Each sham has exactly its join's carried state under either count, because it is the same module on the same streams with an index.

### 5.3 One admission rule (pre-registered; evaluation only; per vendor; no operator row is chosen by it)
For each setting, the need-keyed claim is admitted only if: **(a)** its held-out L_pred (2–30 s, both persons) beats its sham (A-N, V-N, R-N) by more than the seed spread on lives of at least 4 interactions; **(b)** it is within one seed SD of, or better than, its equal-state reference without the need (A: the need-free twin; B: J-vp at equal parameters, as ET5 §2.3; C: ES5 main at equal state); **(c)** its alive conditions hold. If (a) fails, "no need-keyed gain at equal state on [setting]" is printed. Sham cells are gate cells in `requires_cells`, never a row level, never adopted by Rule A, never chosen by any loss.

---

## 6. `ache.ages` in C: recorded as a fact, both lesions booked, never chosen

**Placement fact (CCET3's ruling 7 wording, as ET3 amended it and EU2 carried it, verbatim):** "in the join, how long her body has stayed at a level (not its lack, which reads θ) changes which moments are replayed and so her map; this is where such a structure would be learned; it is not a row, and no level of `ache.ages` is set; L-bχ removes its direct path (both tags in the selection), L-b removes every path; both are booked, printed beside every join result, and never adopted by Rule A."

- L-bχ (repaired) and L-b are gate cells in `requires_cells` for every set holding C, beside R-N. All three are on the never-by-loss list (CCEU3 ruling 1). A null between the join and L-b is printed "the body's level in selection did not pay on Seamless", never as a reading of `ache.ages`.
- U3 (§3) now says the same thing as this fact: the body's rate parameters reach C's writes through b, and L-b removes it.
- Beside `rp.level_lack_r2`: "an R² of the body's selection logit on the lack is a fact about what selection learned on Seamless; it is not a reading of `ache.ages` and sets no level."
- In A and B this switch has no place (§15). Joins proposed elsewhere this round that put her body's level into a selection (EV4's J-cat-b) would place it the same way; that is their owners' to record.

---

## 7. Forward pass (the family's chunk step on the code of record; ≤ 30 lines)

```python
def need_chunk(F, st, bt, cfg):                     # F: one [P-EV5] setting; st carried, detached between chunks; B=64, L=600
    x = F.readings(bt)                              # [B,L,S,260]: per seat (m*sum q G(z), m) of both people via R; k4mask before R
    Dr, Dc, Df = W.own_time(bt.Delta, cfg)          # [B,L,1],[B,L,1],[B,L,8]: raw clock, fades clock, flow (held inside)
    A_, B_, l = F.body.composed(x, bt.gap, Df)      # [B,L,S,8] each: the folded pair; rates read x and gamma only
    perm = need.derange(B, bt.key('sham')) if cfg.sham else None             # a gate cell's index, else None
    if not F.per_frame:                             # A lean, B, C: the body is input-driven, so one launch per chunk
        b = F.body.run(st.b, A_, B_)                # [B,L,S,8] fp32; == run_ref forward bit for bit
        dn = F.body.lack(b, l)                      # [B,L,S,8] d-hat; +0.0 where met
    if F.kind == 'allo' and not F.per_frame:        # A lean: ring of 600 records (g, sigma) + caches
        bh = F.body.anticipated(b, l)               # [B,L,2,8] both seats (his detached)
        s = F.incentive(bh if perm is None else bh[perm], st.ring)        # [B,L,600] DeadZone(Psi(bh) - Psi(S_tc(bh; P g_i, 0)), 20)
        o = F.read(x[..., 0, :], st.ring, s)        # (3.r): H=4 heads, bias beta_j s_i; then VIB, D_theta
    elif F.kind == 'vpn':                           # B: per-frame J-vp scan for h, pi, M (the parent's)
        for t in range(L):
            h, pi, M, kp = F.vp_step(st, x[:, t], Dc[:, t])          # [B,128],[B,256],[B,32,50],[B,1,32]; fades read D_clock
            q, _ = F.port(kp, dn[:, t, 0], perm)    # [B,1,32]: nrm(W_k h + W_d d-hat)
            o[:, t] = F.read(h, pi, M, q[:, 0])     # (3.n)
    elif F.kind == 'rp':                            # C: per-frame store, replay write, map read (the parent's)
        for t in range(L):
            F.second.gap_substep(st, bt.gap[:, t], Dc[:, t], cfg.gap_replay)   # map decay, replay in budget; no body step
            F.second.write(st, x[:, t], b[:, t])    # (1.rp-S),(2.rp): tags zeta = nrm(W_z sg[z; b]); store top-N; M
            base = F.second.read_base(st, x[:, t])  # [B,7,64] Theta_Q[c; e_h], formed apart
            q, _ = F.port(base, dn[:, t, 0], perm)  # [B,7,64] per-window key
            o[:, t] = F.second.read(st, q)          # (3.rp-n): M_t nrm(Theta_phi[q; zeta_t]), then VIB, D_theta
    if F.per_frame:                                 # A with acts: per-frame apply, which IS run_ref's op order
        o, b = F.acts_loop(st, x, A_, B_, l, perm=None)                  # A-N not drawn on the acts adder (realised route)
    return F.loss(o, bt) + F.aux_loss(bt)           # v10's L_total; + L_VAP in B; + the act head's likelihood in A with acts
```

27 lines. Every branch is on a run-level flag; per-stream choices are masks. The parents' passes (ET2 §9, ET5 §7.1, ET3 §8) hold for everything this sketch elides.

---

## 8. Training data and objective (EU2 §7, unchanged)

- **Data (all three settings):** the Seamless Interaction **train** split through training/data/loader.py: both people's 65 live channels per 100-ms window (`face_bs` 52, `head_deg` 3, `voice` 9 with f0 NaN where unvoiced, log(1 + `stt_word_emits`)), with validity, `face_present`, Δt, gap flags and the life's reset; R's readings from the shared fp32 cache; lives of 4–40 chained interactions of one pair under the synthetic gap law (labelled "synthetic gap law: shape in Δt set by construction; only the carry is scored"). Seat 0 is "her". Turn labels are never inputs. Similar real dyadic data may enter through the same loader; none is booked. **Validation and test splits only for gates, alive conditions (A2′ included, §10.2), probes and evaluation.**
- **Objective: v10's L_total, unchanged in every setting:** the masked Gaussian NLL of both people's observed features at seven windows (2–30 s), the VIB term, the K4 terms at (0.4, 0.2, 0.4) with the word clause at factor 1 and (iii)'s two labelled forms; B adds L_VAP (256-way cross-entropy on the closed two-second futures); A with acts adds the act head's likelihood on sg(c). **Nothing else:** no loss on b, Ψ, T, s, ι, ℓ, θ, T_a, d̂ or W_d; no reward, return or value; no term rewards intake, satiation or drive reduction; **no term rewards, scores or selects his expressions.**
- **Why this gives her state what the Principles ask.** Principle 2: the innate part is form only (eight bounded variables, a two-rate exact step, a level, a horizon); what fills and drains them is fitted because it helps forecast both people. Principle 6: every variable is satiable by construction (U2); the need keys reads and never writes (U3); once met, its pull is exactly zero, so nothing is maximised; social bonding is not named, and whether a variable comes to be fed mainly through the partner is reported (`allo.his_share`, "a share is not a name"). Brief S0's need-conditioned attention: in all three settings the anticipated lack forms part of a query over memory. Principle 3: his frames reach the body only through her body map. Principle 10: one forecasting objective trains every part.
- **What Seamless cannot train (labelled):** real deprivation over hours or days; rates slower than the five-minute window are set by initialisation. Every ϑ_N level with acts is a proxy (her seat is another person).

---

## 9. Parameters, state, cost per frame (EU2 §8, unchanged; the freeze adds no parameter)

| Setting | New parameters (body + port + need) | Total trained with v10's shared parts | State per stream | Forward MAC per frame (B = 1) |
|---|---|---|---|---|
| A | `BodyLaw` 69,024 + ω̃, τ̃_c 16 + read 100,224 + β̃ 4 + Π 199,168 ≈ **0.37 M** | ≈ 0.67 M | b°, b• (16 fp32); ring 600 × (260 + 65) fp16 + caches ≈ 0.73 MB | ≈ 2.3–2.8 M |
| B | `BodyLaw` 69,024 + W_d 256 = **69,280** over J-vp ≈ 0.83 M | ≈ 0.90 M | M 1,600 + h 128 + ring 1,785 + b 8 = 3,521 across a chunk (+ code window 784, cleared at gaps); across a gap: M, h, b = 1,736 | ≈ 1.6–2.6 M |
| C | `BodyLaw` 69,024 + W_{d,·} 3,584 + W_ζ 128 over ES5's 189,432 ≈ **0.26 M** | ≈ 1.02–1.22 M | M 8,320 fp32; store ≈ 12.1 MB; z ring 0.55 MB; b 8 | ≈ 2.0 M |

Shapes: x [B, L, S, 260] (S = 2 seats in A, 1 in B and C); (A, B, ℓ) and b [B, L, S, 8]; d̂ [B, L, S, 8]; B's key [B, 1, 32]; C's keys [B, 7, 64]. The body step is 2 × 260·128 + 2 × 128·8 ≈ 69 k MAC per seat per frame (twice on gap frames).

---

## 10. Training, alive conditions, baselines, ablation predictions

### 10.1 Recipe (EU2 §9.1 holds; ▲ changes)
B = 64, L = 600, state carried and detached between chunks, reset at a life's birth; AdamW on v10's schedule, lr from {3·10⁻⁴, 10⁻³} at the gate, cosine to 10 %, clip 1.0; fp32 with TF32 off for the body, the step, the drive, the tail and B's M scan; bf16 only in read matmuls, E and the decoder. Operator rows drawn as the harness draws them; cells a setting declares n.r. or n.s. are not drawn on it. ▲ **Phase 0b before any gate:** `body.module_of_record`, `body.ref_independent`, `body.run_fused_bit`, `body.display_ref`, `body.law_shared`, `body.loop_is_ref`, `body.scan_vs_run`, the `port.*` namespace, `allo.surrogate_reach` with its record-level part, and the coverage guard at the declared `max_delay`s. ▲ The body `GroupSpec` (×1, ε = 10⁻¹², wd 0 on θ̃, T̃_a, ω̃, τ̃_c) with W_d in it; the one ladder {×1, ×10} and its rule.

### 10.2 Alive conditions (per variable, pre-registered, printed, never decided; a failure is printed and counted, nothing is cut)
- **A:** ET2's A1–A6; ▲ **A2′ on validation streams** (over satiated records with d ≤ 0.185, the median |∂s_i/∂θ_v| is at least 10⁻² of the unsatiated records' median; gradients computed without an update); the record-level reach **assert** (`allo.surrogate_reach`, ≥ 10⁻² at d = 0.15, its 10⁻² point printed, expected 0.218) on synthetic streams in phase 0b only; `allo.tail_share` per band, `allo.tail_dominance`, `allo.theta_walk`.
- **B:** ET5's A-need, A-body, A-port and the J-vp bars.
- **C:** ET3's three; ▲ `port.need_active_share` at 1 %, 5 % and 20 % of the gate run; `port.body_grad_share` from step 0.
- **Family:** "alive k of 8" per setting beside every decisive comparison; ▲ `body.theta_walk` per copy (path length of θ̃_v per 1,000 steps against net displacement) beside the ladder's update ratio, so that a walk is not read as learning; `body.copy_compare` (CKA and Procrustes between the trained copies, validation only, read by nothing, with its label).

### 10.3 Baselines and controls (same data, loss, rows, inputs; held-out multi-horizon NLL of both people; per cell, never pooled)
- **A:** the need-free twin (decisive); ▲ **A-N** (lean); `incentive ∈ {intake, linear, untied}` (Rule A, gate scale); EN4's J-b1 at equal state; a free-latent control at equal n; n ∈ {4, 16}.
- **B:** V-N (sham; J-vp at equal parameters); J-vp main (the twin); the no-memory corner; a VAP-style causal transformer with 20 s of context.
- **C:** R-N; the need-free twin (×2 body states); ES5 main at equal state; L-bχ; L-b; ES5's corners (age-0, uniform replay).
- **All:** the harness's GRU, Mamba-2, gated DeltaNet and matched SSMs at ≈ 1 M parameters.

### 10.4 Ablation predictions (Principle 5; written before any run; not evidence)
1. Satiated frames carry no need effect in any setting (U2, bit for bit).
2. **Each sham against its join (A lean, B, C):** if a gain is her own need's, the sham removes it; if the sham matches the join, the gain came from the extra parameters or from the body as a feature, and that is printed.
3. B's gain grows with lived interactions; C's with the store's fill.
4. C against L-b: a gain only after long stretches at one body level, if any, never read as `ache.ages`.
5. A: with the tail, fewer variables fail A1 above 99 % and more satisfy A2 within reach; A2′ passes on at least as many variables as A2.
6. Three copies: if one structure is what forecasting asks of a body on Seamless, `body.copy_compare` shows high agreement between A's her-seat body and C's; B's (shaped by one read key) agrees least. Either result is a reading.
7. ▲ **The freeze changes no trained number:** at equal seeds, [P-EV5] and [P-EU2] differ only by backward rounding (`DeadZone` against `ramp_st`), so their held-out L_pred agree within seed spread (`nest.ev5_on_eu2`).

---

## 11. Price per card and memory

**Basis:** planning priors on CCEQ2's one κ footing as CCEU2 booked them; arithmetic in price.py, not evidence. Data-centre = A100-80G-class GPU-h, net of phase 0b; home hours = data-centre × κ̂ per card. Phase 0a's `perf.block_profile` replaces every figure. The module of record, the identity test, the independent runner and the restated U3 change no price.

| Block | Data-centre, central (range) | κ̂ 4090 / 3090 | **4090** | **3090** |
|---|---|---|---|---|
| **A lean** | 13.7 (10.2–18.6) | 1.67 / 2.15 | **22.9 h** | **29.5 h** |
| **▲ A-N** (sham at equal state, gate scale; my estimate by V-N's per-cell share of its block) | **1.3** (1.0–1.8) | 1.67 / 2.15 | **2.2 h** | **2.8 h** |
| **A acts adder** (per-frame loop) | 4.6 (3.3–6.5) | 1.29 / 1.67 | **5.9 h** | **7.7 h** |
| B base: J-vp with EQ6 in the set | 9.67 | 1.16 / 1.68 | 11.2 h | 16.2 h |
| **B: V-N block** | 1.86 | 1.16 / 1.68 | **2.2 h** | **3.1 h** |
| B: J-vp-n main run (only under the admission rule) | + 3.11 | 1.16 / 1.68 | + 3.6 h | + 5.2 h |
| **C with R-N** | **40.8** (28.2–58.4) | 1.30 / 1.68 | **53.0 h** | **68.5 h** |
| phase 0b (all three; EV5's four added tests ≈ +0.02) | 0.57 | — | — | — |
| *Sensitivities beside, not in:* the ladder's ×10 re-run A / B / C; the unfused runner; v10.6-1's coverage | 0.98 / ≈ 0.9 / ≈ 1.2; ≤ 0.3 each; ≈ 1.5 | as the block | 1.6 / 1.0 / 1.6 h | 2.1 / 1.5 / 2.0 h |

**The whole need family over a base that already holds EQ6** (A lean + A-N + acts, B's J-vp with V-N, C with R-N): **71.93 data-centre GPU-h; ≈ 97.4 h (4.1 days) on a 4090 and ≈ 127.8 h (5.3 days) on a 3090** (EU2's 70.63 + A-N).

**Sets** (prices only; none ranked, none chosen; the final training set is the operator's; base = 184.10: anchor 146.9 + EN2 lean 20.75 + EQ6 lean 15.7 + cache 0.75; label kept: "The cut order applies only inside a set the operator has chosen, on an overrun the operator has accepted. It never selects, ranks or proposes a set."):

| Set (critic's name; not a ranking) | As filed in round EU | **With A-N booked** | Home days at κ 1.3 / 1.6 / 2.0 (with A-N) |
|---|---|---|---|
| base + A + B + V-N (CCEU1 P1; CCEU2 Z1) | 209.33 | **210.63** | 11.41 / 14.04 / 17.55 |
| base + A + B (CCEU2 Q2) | 207.47 | **208.77** | 11.31 / 13.92 / 17.40 |
| base + A + A acts + B (CCEU2 Q3) | 212.07 | **213.37** | 11.56 / 14.22 / 17.78 |
| base + g3 + A + acts + B + V-N (CCEU3's first set) | 217.83 | **219.13** | 11.87 / 14.61 / 18.26 |
| base + C with R-N (Z3) | 224.90 | 224.90 (no A) | 12.18 / 14.99 / 18.74 |
| base + the whole need family | 254.73 | **256.03** | 13.87 / 17.07 / 21.34 |

A-N adds ≈ 0.08 day at κ 1.6 to any set holding A lean. Labels for any set holding these blocks: "without the acts adder ϑ_N's site has no effect"; "on Seamless every act and draw is a proxy"; "one law and three parameter copies: each family trains its own body on its own signal; no body is 'hers' in preference to another"; the β label; U3's per-set label.

**Memory on a 24-GB card** (B = 64; device-level `mem.reserved` replaces every row; rule ≥ 1.8 GiB headroom with a display): A chunk-batched ≥ 7.5 GiB (per-frame acts loop ≥ 17); B ≥ 11.5 GiB; C ≈ 5.2–5.5 GiB, the thinnest, measured by PF6. `RunFused` saves A and b for its reverse pass (≈ 2.5 MB per seat per chunk); `DeadZone` saves z, as `ramp_st` saved its input; each sham adds a permutation index.

---

## 12. The frozen table: what is fixed before any run

Changing any entry makes a new configuration, printed apart and never pooled. Engineering entries are never moved by loss, Rule A, where a level settles or an alive report (the never-list). **Nothing in this table is an operator row.**

| Group | Fixed content |
|---|---|
| **Lines** | the nine displays above, byte-identical to EU2: A 462 / 541; B 619 / 666 / 749; C 744 / 823 (de-glued 746 / 825 beside); state rules 1 / 3 / 4 |
| **Code of record** | engine/body/law.py: `BodyLaw`, `NeedPort`, `DeadZone`, `nrm`, `RunFused`, `derange` (§1.2), its hash printed in every run header; imported by v10.7 and by every setting and join |
| **Body constants** | n = 8; r_lo = 1/172,800 s⁻¹; r_b = 1 s⁻¹; ξ_max = 0.9; β_r = 10 (every dead zone of the lack); MLP widths 260 / 261 → 128 GELU → 8; dt = 0.1 s |
| **Initialisation** | θ = 0.45 (θ̃ = 0); T_a ≈ 10 s (T̃_a = logit(10/60)); rates log-uniform on 30 s – 1 h at birth, b* = ½; W_d ~ 𝒩(0, 1/(8·d_q)) (E‖W_d d̂‖² = ‖d̂‖²/8; 99th percentile printed); A: β_j = 1, τ_c ≈ 1 s, ω = 1 |
| **Port** | B: H_d = 1, d_q = 32; C: H_d = 7 (per window), d_q = 64; returns (key, twin); `nrm` with ε = 10⁻¹² |
| **A's pricing** | Ψ with n = 4, m = 2 (innate form); the two-sided tail T at `BodyLaw.beta_r`; the outer ramp `DeadZone` at β_s = 20; the one-sided tail offered, not booked |
| **Absence** | durations from `W.own_time` (Δ_raw, D_clock, D_flow); the body reads D_flow in `composed`; fades read D_clock; C's `gap_substep` never steps the body |
| **Numerics** | fp32, TF32 off for the body, step, drive, tail and M scan; `RunFused` with named round-to-nearest intrinsics; deterministic kernels in phase 0b |
| **Optimiser** | one body `GroupSpec` (ε = 10⁻¹², wd 0 on θ̃, T̃_a, ω̃, τ̃_c; v10's wd on MLP weights), W_d in it; ladder {×1, ×10}, base ×1 in A, B and C; the rule: at the 20 % gate, if the body group's median update ratio is below 0.1 of the read's, re-run at ×10 and print both; never reads loss |
| **`max_delay`** | A 601; B 21; C to the life's end |
| **Storage and caches** | A: ring W = 600 records of (ĝ, σ, birth, alive) + rate caches; window buffer L_b = 3,000 in training; frozen on absence rows. B: code window and pending ring `cleared_at_gap`. C: N = 4,096, R = 16 |
| **Cells** (gate cells, never row levels, never Rule A) | A-N (A lean; not drawn on the acts adder); V-N and J-vp at equal parameters (B); R-N, L-bχ, L-b (C); keys by real frame |
| **Admission** | §5.3, one rule for the family |
| **Tests (phase 0b)** | `body.module_of_record`, `body.ref_independent`, `body.run_fused_bit` (forward bit, backward O-3), `body.display_ref`, `body.law_shared`, `body.loop_is_ref`, `body.scan_vs_run`; `port.twin_bit`, `port.split_product`, `port.write_blind`, `port.inert_empty`, `port.init_norm`, `port.surrogate_reach`, `port.sham_derangement`; `allo.surrogate_reach` (record level), `allo.two_pass_equal`, `allo.gap_draw_reformed` (with σ and caches); `vap.sigma_exact`, `vap.sigma_grad_finite`, `vap.fast_path_exact`; `rp.ctx_read_free`, `rp.gap_real_frame_equal`; `guard.source_coverage` at the declared delays |
| **Prints (read by nothing)** | `allo.tail_share`, `allo.tail_dominance`, `allo.theta_walk`, A2′, `body.theta_walk` per copy, `body.copy_compare`, `port.need_active_share` (1 / 5 / 20 %), `port.body_grad_share`, `vpn.wk_share`, `rp.level_lack_r2`, `allo.his_share` |
| **Rule-A arms (gate scale, cell by cell)** | A: `incentive` ∈ {`full_step` (main), `intake`, `linear`, `untied`}; B: λ_V ∈ {0.3, 1, 3}, lr; C: lr |
| **Labels** | "one law and three parameter copies …"; the β label; U3's per-set label; the twin label; the placement facts for `ache.ages` (C) and ϑ_N (A); "a share is not a name"; the synthetic-gap-law label; "on Seamless every act and draw is a proxy" |
| **Not frozen (the operator's)** | every operator row (ϑ_N's level, `own.time`'s flow and clock, the floor and the pull, K4's readings, Principle 3's level, `mourn.drains` and its forms, …) and the training set |

---

## 13. The interface needed from v10.7 (EV1 writes it in parallel)

Hosted as **[P-EV5]**, one slot with three settings: `need = allo` (O8), `need = vpn` (O9), `need = rp` (O11). It supersedes [P-EU2] (displays identical; `nest.ev5_on_eu2`), and through it [P-ET2], [P-ET5]'s J-vp-n and [P-ET3]'s join. Until an item exists, the configuration that needs it raises. Where v10.7 words a host item differently, [P-EV5] follows v10.7; on the module itself, the module governs (§1.4).

| # | Item | What [P-EV5] needs | Test |
|---|---|---|---|
| V-1 | **the module imported, not restated** | v10.7's §2.3 a pointer; `host.body_cls`, `host.port_cls`, `host.dead_zone`, `host.nrm` are engine/body/law.py's objects | `body.module_of_record`, `body.ref_independent` |
| V-2 | **three durations** (CCEU2 O-1) | `W.own_time(Δ, cfg) → (Δ_raw, D_clock, D_flow)`, `held` per variable; `rows.body_held` an alias that reads it | `slot.conform.gap_fold` (a stopped clock leaves every fade at the identity) |
| V-3 | **determinism** | `det_mode()` clause for `RunFused` (round-to-nearest intrinsics or fp fusion off, named); O-3's tolerance form | `body.run_fused_bit` |
| V-4 | **`num.hard` kinds** | `hard.path` (value-neutral path choice, forced flip at O-3 tolerance) for B's fast path; `DeadZone`'s clamp as a value-continuous kink covered by value coverage | `num.hard_registered`; `vap.fast_path_exact` |
| V-5 | **`max_delay` per setting** | A 601, B 21, C `None`; certified on the eight synthetic lives with an event-dense one; forcing at first-taint frames | `guard.window_covers`; `guard.source_coverage` |
| V-6 | **`requires_cells`** | A-N (A lean only; flagged not drawn on the acts adder), V-N, R-N, L-bχ, L-b | `sets.requires_cells` |
| V-7 | **never-by-loss list (B.6)** | A-N, V-N, R-N, L-bχ, L-b; `need.derange`'s key; H_d; β_r, β_s; the ladder and its rule; T_a's and W_d's initialisations; `RunFused` against `lin_scan`; `DeadZone`'s form; `nrm`'s ε; the one-sided tail; recompute-on-change for ϑ_N | B.6 |
| V-8 | **keyed streams by real frame** | (seed, stream, interaction, real-frame counter, site) for A's VIB noise, A's act draws and `need.derange` | `iter.pad_identity` on A and on a sham cell |
| V-9 | **absence rows** | A's ring and caches frozen; B's code window and pending ring declared `cleared_at_gap`; C's store held | `slot.conform.absence_freezes_rings` (bit-identical, or zero where declared cleared) |
| V-10 | **one equal-state definition** | numel carried across a gap; across a chunk beside | `sets.equal_state` |
| V-11 | **optimiser groups** | `GroupSpec` per §12; the ladder {×1, ×10} with base per owner (×1 for [P-EV5]; ×10 for [P-ET3] as filed) | `opt.groups_applied`; `opt.ladder_one` |
| V-12 | **nests and supersession** | `nest.ev5_on_eu2` (forward bit, backward tolerance); `nest.vp_in_vpn`; `nest.allo_es2`; ES5 main at L-b ∧ W ≡ 0; supersedes ET3's join **by recount, not by nest**, with "ET3's filed numbers at β_s = 20, T_a 30 s and ×10 are not reproduced" | `nest.*` |
| V-13 | **hosted rows** | "[P-EV5] allo 462 / 541; vpn 619 / 666 / 749; rp 744 / 823 (de-glued 746 / 825); state rules 1 / 3 / 4"; the [P-EV5] column of B.10 = §15; κ̂ and memory rows of §11 | CCEV1's recount |
| V-14 | **evaluation hooks** | `body.copy_compare`, `body.theta_walk` per copy, `port.need_active_share` at 1 / 5 / 20 %, `port.body_grad_share`, `port.init_norm` with the 99th percentile; A2′ on validation streams | v10.6-18's hook list |
| V-15 | ET2's and ET5's host items (as EU2 E-10, E-11) | keyed VIB noise for the two-pass test; O8-5; the share field σ; `proj_R1`; `draw_batch`; O9-7 with its label; `v2.phase_flagged_kept` | `allo.two_pass_equal`; `allo.gap_draw_reformed` |
| V-16 | **joins that run the body** | EV2's J-sm·𝒮 and EV4's J-cat-b, if written, instantiate `BodyLaw(d_x = …)` from the module; one parameter copy each, with the "one law and N parameter copies" label | `body.module_of_record` over every configured join |
| V-17 | memory and κ | `mem.reserved` at device level in phase 0a before each setting's first gate (and A's acts gate); `perf.block_profile` | `mem.reserved` |

---

## 14. Comparison with existing operations

The freeze adds no expressivity; the comparison is EU2's, kept short.

| Operation | What the need family can represent or learn that it cannot | What it does that this family does not |
|---|---|---|
| **Attention** | a per-key bias (A) or a key tilt (B, C) produced by a carried, bounded, satiable state that vanishes exactly, with history, whenever every variable is at its learned level; in A the bias is the drop of a convex drive under the state's own transition run on the key's content. A transformer could learn such a bias; nothing would make it vanish exactly or keep it from writing | unbounded recall of any past token; no carried state |
| **SSMs (S4, Mamba)** | the body is a diagonal selective SSM with exact zero-order hold over any clocked gap, in a box; its transition prices remembered inputs (A), and its deficit acts on a read key only, never on what is written (B, C) | long first-order memory of content at many scales |
| **Linear attention, fast weights (DeltaNet, gated DeltaNet, TTT)** | B's and C's memories are delta-type writes; added is a read key tilted by a satiable lack that provably never enters the write (U3) | a write every frame; associative storage of arbitrary values |
| **Gated cells (LSTM, GRU)** | a GRU-like convex update whose gate and candidate are exact in clocked time and read no state; the lack modulates reads only | free nonlinear per-frame content |
| **Memory networks (NTM, DNC)** | recall by content plus need, the need's effect zero at satiation; C's store is never read by the output, only replayed into a map | learned allocation and addressed writes |
| **Kalman fast weights** (v10's map) | no certainty is carried; the need reads, never weighs evidence | certainty-weighted writes |
| **Conditioning (FiLM, hypernetworks; from memory)** | the need enters one read key or one logit bias only, never a mean or a feature scale (X3 D6), and is bit-identical to absent at satiation | arbitrary modulation of every layer |
| **Homeostatic RL** (Keramati and Gutkin 2014; Yoshida, Sprekeler and Gutkin 2025) | drive and drive reduction are theirs (A), with no reward, return, policy or discount; the drive values memories for a forecast | learning to act for internal reward |
| **Mattar and Daw 2018** | replay's priority has no gain and no homeostatic term; their Need (Methods, "Need term", Eq. 6) is occupancy, not a deficit | planning by prioritised backups |

**Special cases (exact by flags):** A at β ≡ 0 is a one-minute causal attention plus a decoder; A at `incentive = intake` is ER1; B at W_d ≡ 0 is J-vp; C at W ≡ 0 is the need-free twin, and at L-b ∧ W ≡ 0 it is ES5 main. No setting is a special case of another. **Originality:** the construction "a satiable lack tilts a read key as a separate product and provably never writes" is the parents'; new here is only that it is one code object with an independent reference, which is engineering, not depth.

---

## 15. Settings rows (the [P-EV5] column for v10.7's B.10; nothing decided; no default labelled as chosen)

(n.r. = not representable; n.s. = not separable; every n.r. or n.s. cell is not drawn on its setting and is printed as such.) The rows are EU2's and CCEU3's table J, with ▲ changes.

| Switch or row | A (`need = allo`) | B (`need = vpn`) | C (`need = rp`) |
|---|---|---|---|
| **No-place list** (`hostile.binds`, `bond.any`, `detach`, `letgo.operator`, L25, L27, `protest.valued`, `disclose.valued`, guests' templates) | no place (`rows.no_place`); beside `bond.any`, as context: no variable is named; `allo.his_share` reports, "a share is not a name" | no place | no place |
| `attn.feeds` | no place; a mask on his half of the body's intake would be its site, not written | same | same |
| **ϑ_N** | site: the share field σ of the record of the moment her act produced, live with the acts adder; two-channel label; **placement fact: "live, a change of ϑ_N's level reaches moments written after it; the last minute's records keep the level they were written under until they leave the ring"**; "no effect" without the acts adder; **no level chosen** | no site | no site (setting it has no effect here) |
| **`ache.ages`** | no place (the drive reads the present and anticipated state) | no place: "no state of this life keeps how long a lack lasted, outside the body's present level; parameters trained jointly carry population structure, not this life's history" | **placement fact (§6, verbatim); L-bχ, L-b and R-N booked, printed beside every join result, never adopted by Rule A or any loss; no level set**; ▲ U3 says the same (§3) |
| **`own.time`: absence flow** {moves; only fades} | the body both, ▲ through `W.own_time`'s D_flow in `composed`; the ring held. Label: "after an absence her recall still holds the last minute before it, whatever the absence flow; only the body moves or fades" | "J-vp-n: both, for the body; only fades, for the projection" | both, through `gap_replay` drawn jointly with the flow (two cells n.r., not drawn); the body follows the same draw |
| `own.time`: absence clock | ▲ κ_u in D_flow (body) | ▲ κ_u in D_clock (h's and M's decay) and in D_flow (body) | ▲ κ_u in D_clock (map decay, replay's mass) and D_flow (body) |
| `mourn.drains`, `drain_scope`, `partner_maps` | full: every record dead, body not drained; his-only: (i) n.r.; (ii) `his_half_mask`, offered, none chosen, with both labels; destinations independent of the pull; no reset at a new partner | M → M₀ inside the centred ball whatever the pull; his part n.r.; the body as A's forms, none chosen | M → M₀, store emptied; his rows masked; the body (a) n.r. or (b) a his-half mask on its intake, offered, none chosen |
| The permanence floor; the prior pull (joint row) | do not reach the body or the ring; n.s.; not drawn | r_min clamps M's rate; M̄₀ ∈ {M₀; 0}; "pull off is not 'no prior'"; the body not reached | r_min in the map's decay; `floor_reach` placement fact; (off, > 0) n.s.; the body not reached |
| `omission.stings` | n.r. | n.s. (written by construction); never pooled | n.s. (a residual on replay) |
| **`seek.forecast`**; L27's handle note | no place; "on" n.r.; routes O8-1 … O8-5 guarded; the drive-gradient fence | O9-1 … O9-6 guarded; O9-7: "what her need changes in what she expects of him; not an estimate of her effect on him; read by nothing"; `guard.vpn_need_no_act`; ▲ the port's twin key is read only by `port.twin_bit` and validation | O11-1 … O11-6 guarded; O11-6 evaluation only; `guard.rp_need_no_act` |
| The singular evening; `keep_singular`; keep criterion | `reader_only`; levels n.s.; `keep_singular` n.r.; G5: "one moment is one record of at most 601 in a softmax, its logit shifted by need by at most β_jΨ(b̂); one frame moves each body variable by at most 18.1 % of its distance to balance" | ς multiplies the write; does not reach the body or the need; `keep_singular` n.r. | π_j as replay propensity and retention, never permanence; G5: "its size and her need change neither how often a moment is replayed nor how long it is kept" |
| **▲ Erasing or overlaying; `cause_birth`; `write_depth`** | erase only; overlay n.r.; `cause_birth` no place; `write_depth` n.r. | erase only; "the centred bound is not an erasing setting"; `cause_birth` no place; `write_depth` n.r. | erase in the map; the store retains; earlier stored moments may be rewritten by replay; `cause_birth` no place; `write_depth` n.r. |
| K4, readings, K4b; K9/Q36; `send_snippets`; habit exponents | K4 at (0.4, 0.2, 0.4), word clause at factor 1, (iii)'s two forms; m from `k4_write` on both seats; the rest no place (Ψ's (4, 2) are innate form) | his half of ĝ carries `k4_write`; the rest no place | the body's ĝ reads masks at `k4_write`; the rest no place |
| Principle 3 | `strong` live (`guard.allo_p3`); `complete` = `strong` for the state, booked beside, labelled broader; `weak` booked beside, labelled | the door extended to b and d̂ | the door extended to b, d̂ and the per-window read |
| D171 | nothing bounds mirroring; the body's bounds are its form | same | same |
| The final training set | the operator's; §11 prices only | same | same |
| Engineering (never Rule A, never a level; the β label beside) | §12's A rows | §12's B rows | §12's C rows |
| Rule-A arms | `incentive` ∈ {`full_step` (main), `intake`, `linear`, `untied`} | λ_V ∈ {0.3, 1, 3}; lr | lr |
| Gate cells (never row levels, never Rule A) | ▲ **A-N** (lean; not drawn on the acts adder) | V-N | L-bχ, L-b, R-N |

**Labels beside every set holding two or more settings:** "one law and three parameter copies: each family trains its own body on its own signal; no body is 'hers' in preference to another"; the β label ("β_r and β_s shape how the body learns its levels … never whether a variable is satiable or what any moment is worth; they are never moved by loss, by where levels settle, or by the alive report"); U3's per-set label.

---

## 16. Ingredients (cited to the X-files, through the parents) and what was left out

**Used (unchanged from EU2):**
- The bounded two-rate body, log-space rates, birth at the absent balance, the absence clock and the elapsed-time step (EN4 → ER1 → ES2 → ET2 → EU2; op-round-EA/X3 B7, X2 I25).
- The deficit only at read time, with the carried state never reading it (X2 I23); the efference copy of the need-free read (X2 I24).
- Need may key a read or bias a logit, never shift a mean (X3 D6); needs act through a memoryless overlay (X1 K1).
- One law for both seats, with him read through her own body map (X3 A8, A9; X1 R1).
- Records recomputed under the current encoder in training (X3 A7); multi-horizon forecasting of both people as the only objective (X1 T1; X3 D1).
- The replay map and store (ER4 → ES5 → ET3; X1 S8; X3 A3, B1, B11, D4); the turn-taking projection and its partner memory (ER2 → ES3 → ET5; X3 D1, D2; X2 I9, I31, I32).
- From the field: Keramati and Gutkin's drive and drive reduction (A); Mattar and Daw cited by section and equation (C); the VAP grid and majority rule (B, through ES3's sources); straight-through and surrogate-gradient estimators (from memory: Bengio, Léonard and Courville 2013; Neftci, Mostafa and Zenke 2019); spectral normalisation's estimator (from memory: Miyato et al. 2018).
- New here, engineering only: a test-side reference runner and an identity check (no source; standard software practice).

**Left out, deliberately:** any reward, return, policy, value or discount; any loss on the body, drive, tail or lack; any named variable, physiological target, channel assigned to a variable or partner index; record pricing outside A; any need-biased selection or write; the need in B's projection; one body shared across families in one run; a parallel scan as the runner of any bit test; a second implementation of the law or the port anywhere (now tested); ET3's ×100 rung; any decay of A's records by age; any reader of the direct effect; A-N on the acts adder (not equal-state).

---

## 17. What could reach Claude

Nothing. No body value, lack, port output, twin key, share, record, tilt, map value, item, tag, projection, memory entry, sham index, probe, alive report or label produces text or enters a prompt (Principle 4). How the body might change how Claude processes is not opened here. **No fixed text for Claude is proposed.** `send_snippets`, K9 and Q36 stay undecided.

---

## 18. Left open (recorded, nothing decided)

- **For CCEV1:** the counts (identical to EU2's); U3 per setting as restated; whether `body.display_ref`'s fp64 closed form and the folded pair agree on the 10⁻⁶ footing at r_b = 1 s⁻¹ and Δ up to a day (expected: the exponent saturates, so yes); A-N's equal-state argument on A lean.
- **For CCEV2:** whether `RunFused`'s reverse pass meets the O-3 tolerance against autograd over 600 frames with gaps (expected; the recurrence is contractive, |A| ≤ 1); A-N's 1.3 data-centre estimate (phase 0a's gate-cell time replaces it); whether C at ×1 passes its alive bars without the ×10 rung (the 1 / 5 / 20 % prints show it early).
- **For CCEV3:** A-N's place in the never-list and its "not drawn on the acts adder" cell; U3's restated wording against the `ache.ages` placement; the `cause_birth` / `write_depth` sub-cells.
- **For EV1:** V-1 to V-17. Until they exist, [P-EV5]'s settings raise at configuration, and [P-EU2] stays the hosted row.
- **Unproven, as in the parents:** whether any satiable variable is learned on real streams; whether any port's or A's gain survives its sham; whether the body's level in C's selection pays at all; whether Seamless's five-minute window is enough for the body's slow rates.

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
