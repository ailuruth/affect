# EW5: the need family's first-wave freeze (the module of record with fp64 references and length-scaled bounds; one ladder rule for every body; one frozen set table for EV5 A + B with EQ6 on v10.8)

Designer EW5, round EW, 2026-12-22, under the operator decision of 2026-12-21. Slot: the EW5 row of op-round-EW/00-brief.md. It deepens EV5 (op-round-EV/EV5-need-family-frozen.md) and answers CCEV1, CCEV2 and CCEV3 on it. **Nothing was trained, simulated or run on data. No data was opened.**

## Count and length, first

- **Equations: three display lines per setting, each one assignment** (a tuple counts as one: CCER1's R-R1, CCES1's R-S1). Three settings, each a complete operation, none reading another's lines: **A** J-allo-a (the satiable body; her acts hosted), **B** J-vp-n (the turn-taking memory read keyed by need), **C** J-rp-hq·𝒮 (replay's need join on the composed step, compact display). The first-wave freeze (§9) uses A and B; C stays filed and hosted, outside the first wave.
- **Length against the parent (EV5): identical, to the token, in every setting. Neither longer nor shorter.** The nine display blocks below are EV5's (and so EU2's), byte for byte, cut from the parent file by script, not retyped. Every repair in this file is code, a test, a tolerance, a rule, a table or a label. No line, symbol or token is added or removed.
- **Counting convention:** CCEB1's, as kept through CCEN1's R-N1 and CCEO1's R-O1 to R-O6; CCER1's state-rule column; CCES1's R-S1. Tokens from CCEH1's `len.py`, copied unchanged into /tmp/claude-0/EW5/ (`cmp`-identical to CCEV1's copy) and run over the nine blocks, labels included. R as filed: R sym. and R wr. (+79 on the ER1/EN4 footing for A and C; +83 on the EQ6/ES3 footing for B). Cross-family comparisons on R sym. (CCET1's ruling (ii)). CCEU1's glue footing: the script's figure binds; the de-glued figure is printed beside where it differs (C only).

| Setting | Lines (my run of the unchanged script) | Weak / R sym. / R wr. (binding) | De-glued, beside | EV5 parent (CCEV1's recount) | **Longer or shorter** | State rules |
|---|---|---|---|---|---|---|
| **A** J-allo-a | (1·b) 219, (2·s) 123, (3·r) 120 | — / **462 / 541** | same | 462 / 541 | **identical (0)** | 1 |
| **B** J-vp-n | (1·n) 365, (2) 167, (3·n) 114 | **619 / 666 / 749** | same | 619 / 666 / 749 | **identical (0)** | 3 |
| **C** J-rp-hq·𝒮 compact | (1·rp-𝒮) 352, (2·rp) 206, (3·rp-n) 186 | — / **744 / 823** | 746 / 825 | 744 / 823 (746 / 825) | **identical (0)** | 4 |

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

### Where-list (EV5's holds item for item, except where marked ▲)

- **The body law** 𝒮 in all three settings is computed by one class object, `engine.body.law.BodyLaw`, instantiated once per setting (one parameter copy per family). ▲ **engine/body/law.py, the owner's file, governs unconditionally** (CCEV1 S-1 (a)): v10.8 imports it and restates nothing of it; no precedence clause, no "provided it meets" clause. b ∈ (0, 1)⁸ per seat in A (both seats; his seat on detached copies), her seat only in B and C; fp32, TF32 off.
- MLP_ι: 260 → 128 GELU → 8; MLP_ℓ: 261 → 128 GELU → 8 (reads γ); Λ maps to [r_lo, r_b] = [1/172,800, 1] s⁻¹ (engineering). The rates read the input and the gap flag only, never b, d̂, θ, T_a, a read, a share, a key or W_d (X2 I23).
- ▲ **Durations are keyword-only** (CCEV1 S-1 (b)): `composed(x, gap, *, D_flow, dt=0.1)` and `coef(x, gam, *, D)`. **D_flow = κ_u(Δ)·(1 − 𝟙^held) per variable, formed by the host's `W.own_time(Δ, cfg, part='body')`.** On a real frame after a gap the law is applied twice and composed into one affine pair: the absence at the absent frame x_∅ (ĝ = (0, 0) on both halves), γ = 1, for D_flow; then the real frame at γ = 0 for dt = 0.1 s. Every decay a setting declares "fades" (B's h and M, C's map) reads D_clock = κ_u(Δ); ages and stamps read Δ_raw. A positional duration raises at its first call, and `body.call_sites` (phase 0a, §1.3) finds it before any run.
- ▲ **EU2's calculation order in `coef` restored** (CCEV1 S-1 (d)): B is computed as `(1 - a) * i / (i + l)`, that is ((1 − a)·ι)/(ι + ℓ). EV5's `(1 - a) * (i / (i + l))` is withdrawn (it changes the last bit in about one element in three; my private fp32 check: 33.6 % of random draws, not evidence). The forward of `BodyLaw` is therefore EU2's and ET2's bit for bit (`nest.ev5_on_eu2`, `nest.bodylaw_et2`).
- Birth: b ← b*(x_∅, 1) (`BodyLaw.rest`); no gradient across a birth; no reset at a new partner.
- θ = ξ_max σ(θ̃), ξ_max = 0.9, initialised at 0.45; T_a = 60 s · σ(T̃_a), initialised at ≈ 10 s.
- One dead-zone backward, `need.DeadZone`: forward max(z, 0) + 0.0 (exactly +0.0 at and below the level); backward g·σ(βz); β_r = 10 for every dead zone of the lack; A's outer incentive ramp calls the same object at β_s = 20.
- ▲ **One need port, `need.NeedPort`, with the tilt canonicalised** (CCEV1 EV5-m3, completed): `forward(base [B, H_d, d_q], dn [B, 8], *, perm=None) → (key, twin)` with tilt = W_d·d̂ computed as its own product and then **+ 0.0**, key = nrm(base + tilt), twin = nrm(base + 0.0). At d̂ = +0.0 the tilt is a vector of ±0.0 (a row of W_d with negative entries gives −0.0, so CCEV1's twin repair alone would leave the key with base + (−0.0) and the twin with base + (+0.0)); after + 0.0 it is +0.0 everywhere, so key and twin run the same operations on the same bits. One normaliser, `need.nrm` = F.normalize(·, dim = −1, ε = 10⁻¹²). W_d entries 𝒩(0, 1/(8·d_q)): H_d = 1, d_q = 32 in B; H_d = 7, d_q = 64 in C.
- ▲ **One ladder rule, `body.ladder_rule`, in the same file** (CCEV2 EV5-T2, with the walk null corrected, §3): it reads the body's raw gradient share and the walk ratio of its wd-0 parameters against the Adam random-walk null, never a loss. Every family and every join that instantiates `BodyLaw` uses this one function object.
- A, B and C otherwise as EV5's where-list (A: ring of 600 records with the share field σ, Ψ with n = 4, m = 2, H = 4 heads; B: 256 joint voice-activity classes, h ∈ ℝ¹²⁸, M ∈ ℝ^{32×50}, write of moment s = t − 21, only the read uses q_t; C: store N = 4,096, R = 16 replays per frame, z_t the need-free read, `gap_substep` without a body step).

### In words

- She carries eight unnamed slow numbers, her body. What fills and drains them is learned from both people's faces and voices, read through her own body map. Each has a learned level above which it is "enough".
- Where a number is short of its level, the lack can only change how she reads: which moments of the last minute she recalls (A), which direction of this partner's timing memory she reads (B), how she reads the map replay writes (C). When nothing is short, every read is the read with no body.
- **New in EW5:** the numbers the code computes are checked against double-precision references with tolerances that grow with the length of the run, derived rather than guessed; the one place where slow parameters could sit still while looking busy (an optimiser that takes full-size steps on noise) is read against what pure noise would look like; and the first training wave (the body, the turn-taking read and the timed contingency) is written down as one table before any run, with every set the critics named as a column and none chosen.
- Nothing names a situation, a behaviour, a feeling, a need, a kind of moment or a timescale that matters.

---

**Read:** op-round-EW/00-brief.md (Rules for a design, followed as written; the EW5 row); problem-core-operation.md (the 2026-12-21 decision, last section); brief.md at the repository root (there is no research/mechanism/brief.md); report.md's summary, the open list with its context notes, and Report 147; critic-CCEV1.md, critic-CCEV2.md and critic-CCEV3.md (every section touching EV5, EV1's module and sets, the joins that hold a body, the slots); EV5 in full; EV1's count, §2.3–§2.5, §4, §5, B.1–B.10, B.13, B.14; EQ6's count, §8 and §13.2 for the base's rows; ET5's satiation proof for the signed-zero note. training/data was not opened; shapes are v10's as EV5 and CCEV2 quote them. **No data was opened.** No web search was run; citations from memory say so.

**Private files** in /tmp/claude-0/EW5/ (none of this is evidence): `len.py` (CCEH1's script, unchanged; `cmp` against CCEV1's copy), `ew5eq.md` (the nine blocks cut from EV5 by script; counts above), `checks.py` (fp32 association share in `coef`; signed-zero arithmetic of the tilt; an FMA canary triple; the subnormal window of A and the floor of B; the Adam walk-null ratio), `sets.py` (the first-wave sets on CCEQ2's κ footing; it reproduces CCEV2's Z1, Z4–Z6, Z8–Z11 to the hundredth).

---

## 1. The module of record, settled on CCEV1's repair

### 1.1 What governs

**engine/body/law.py governs unconditionally.** It holds `BodyLaw`, `DeadZone`, `NeedPort`, `nrm`, `RunFused`, `derange` and `ladder_rule`. v10.8's §2.3 is a pointer to it. EV1's BL-1 to BL-8 are restated in the owner's names (left column) for EW1 to host; nothing in this file is conditional on them.

| BL item (EV1) | In the owner's names | Source |
|---|---|---|
| BL-1 the step | `composed(x, gap, *, D_flow, dt=0.1)`; **`step` is not defined in the module**; `names.aliases` maps `step` to an error naming `composed` | CCEV1 S-1 (a), (b) |
| BL-2 dead zone | `DeadZone`, forward `clamp_min(0.) + 0.` | CCEV1 S-1 (a) |
| BL-3 runner | `run` = `RunFused` (round-to-nearest intrinsics, no flush-to-zero, both named); **`run_ref`, `run_ref64`, `display_ref64`, `lam_ref64` live in tests/body_ref.py, import torch only, run eager** | CCEV1 S-1 (a); CCEV2 W-3, W-5 |
| BL-4 rates | `MLPi`, `MLPl`, `Lam`; `coef(x, gam, *, D)` with EU2's order | CCEV1 S-1 (d) |
| BL-5 port | `NeedPort.forward(base, dn, *, perm=None) → (key, twin)`, tilt canonicalised; no `key` method | CCEV1 S-1 (b); CCEV2 W-6 |
| BL-6 normaliser | `need.nrm` in law.py; v10.8's `num.nrm`, if kept, is a re-export (`is`-identical) | CCEV1 S-1 (a); CCEV2 W-1 |
| BL-7 sham | `need.derange(B, key)`; every sham in the record (V-N, R-N, A-N, and EW4's C-N) uses it | CCEV2 W-7 |
| BL-8 init | θ̃ = 0, T̃_a = logit(10/60), W_d 𝒩(0, 1/(8 d_q)) | as filed |

**Why `step` raises rather than being an alias** (CCEV2 W-2 proposed `step = composed`, the same object). With durations keyword-only, both forms stop every legacy call: `step(x, gap, D_clock, held)` binds four positionals to a function that takes two and raises `TypeError` on the first frame, not the first gap frame. I follow CCEV1 (the owner's file governs; one name). If EW1 keeps `step` as the same object, nothing in this file changes, because no positional duration can reach the law under either name.

### 1.2 The module (code of record; 36 lines)

```python
# engine/body/law.py -- THE code of record: BodyLaw, DeadZone, NeedPort, nrm, RunFused, derange, ladder_rule
def nrm(v): return F.normalize(v, dim=-1, eps=1e-12)                    # need.nrm: the one normaliser
class DeadZone(torch.autograd.Function):                                # need.DeadZone: the one dead-zone backward
    @staticmethod
    def forward(ctx, z, beta): ctx.save_for_backward(z); ctx.beta = beta; return z.clamp_min(0.) + 0.   # +0.0 at/below
    @staticmethod
    def backward(ctx, g): (z,) = ctx.saved_tensors; return g * torch.sigmoid(ctx.beta * z), None
class BodyLaw(nn.Module):                                               # one instance per setting or join
    n, r_lo, r_b, xi_max, beta_r = 8, 1/172_800, 1.0, 0.9, 10.          # engineering (frozen, §10)
    def __init__(s, d_x=260):
        s.MLPi, s.MLPl = MLP(d_x, 128, 8, act=GELU), MLP(d_x + 1, 128, 8, act=GELU)
        s.th, s.ta = Parameter(zeros(8)), Parameter(full((8,), logit(10/60)))   # theta 0.45; T_a ~ 10 s
        s.register_buffer('x_abs', zeros(d_x))                          # the absent frame: g = (0, 0)
    def Lam(s, v): return s.r_lo * (s.r_b / s.r_lo) ** sigmoid(v)
    def coef(s, x, gam, *, D):                                          # -> (A, B, l) [..,8]; EU2's order restored
        i, l = s.Lam(s.MLPi(x)), s.Lam(s.MLPl(cat([x, gam], -1))); a = exp(-D * (i + l)); return a, (1 - a) * i / (i + l), l
    def composed(s, x, gap, *, D_flow, dt=0.1):                         # D_flow only from W.own_time(..., part='body')
        one = ones_like(D_flow[..., :1])
        ag, bg, _ = s.coef(s.x_abs.expand_as(x), one, D=D_flow)        # absence at the absent frame, gamma = 1
        af, bf, l = s.coef(x, 0 * one, D=full_like(D_flow, dt))         # the real frame, gamma = 0
        ag, bg = where(gap, ag, 1.), where(gap, bg, 0.); return af * ag, af * bg + bf, l
    def apply(s, b, A, B): return A * b + B                             # eager: two correctly rounded ops
    def run(s, b0, A, B): return RunFused.apply(b0, A, B)               # __fmul_rn, __fadd_rn; no FTZ (named in det_mode)
    def rest(s): return s.coef(s.x_abs, ones(1), D=full((8,), inf))[1]  # birth balance b*(x_abs, 1)
    theta = property(lambda s: s.xi_max * sigmoid(s.th)); T_a = property(lambda s: 60. * sigmoid(s.ta))
    def anticipated(s, b, l): return b * exp(-s.T_a * l)
    def lack(s, b, l): return DeadZone.apply(s.theta - s.anticipated(b, l), s.beta_r)   # d-hat
class NeedPort(nn.Module):                                              # B (H_d 1, d_q 32), C (H_d 7, d_q 64)
    def __init__(s, d_q, H_d, n=8): s.Wd = Parameter(randn(H_d, d_q, n) / math.sqrt(n * d_q))
    def forward(s, base, dn, *, perm=None):                             # base [B,H_d,d_q] formed apart; dn [B,8]
        dn = dn if perm is None else dn[perm]                           # sham: need.derange's index (no fixed points)
        tilt = einsum('hqv,bv->bhq', s.Wd, dn) + 0.                     # own product; -0.0 -> +0.0
        return nrm(base + tilt), nrm(base + 0.)                         # (key, twin): same ops at d-hat = +0.0
def ladder_rule(share5, walk20, n_w, beta1=0.9):                        # body.ladder_rule: x1 -> x10, once; reads no loss
    rho_null = math.sqrt((1 + beta1) / ((1 - beta1) * n_w))             # Adam's walk on noise (Prop. W)
    return bool(share5 < 1e-2 or walk20.median() <= 2 * rho_null)
```

`RunFused` (forward b_t = A_t·b_{t−1} + B_t in order; reverse g_{b,t−1} = A_t·g_{b,t} + G_{t−1}, g_{A,t} = g_{b,t}·b_{t−1}, g_{B,t} = g_{b,t}) and `need.derange(B, key) → perm` sit in the same file below the count, with no logic beyond these formulas.

**The test-side references** (tests/body_ref.py; imports torch only; never under `torch.compile`):

```python
def run_ref(b0, A, B):                                                  # fp32, per frame, mul then add: the forward bit anchor
    b, out = b0, []
    for t in range(A.shape[1]): b = torch.add(torch.mul(A[:, t], b), B[:, t]); out.append(b)
    return torch.stack(out, 1)
def run_ref64(b0, A, B): return run_ref(b0.double(), A.double(), B.double())        # tolerance anchor, forward and (autograd) backward
def display_ref64(b, i, l, i0, l0, gap, D_flow, dt=0.1):                # (1·b)'s closed form and the where-list's folded frame, fp64
    S = lambda b, i, l, D: i / (i + l) + (b - i / (i + l)) * torch.exp(-D * (i + l))
    return S(torch.where(gap, S(b, i0, l0, D_flow), b), i, l, dt)       # absence at (x_abs, 1), then the frame at gamma = 0
def lam_ref64(v, r_lo=1/172_800, r_b=1.0): return r_lo * (r_b / r_lo) ** torch.sigmoid(v.double())
```

`display_ref64` takes the module's fp32 rates (ι, ℓ) at the frame and (ι₀, ℓ₀) at (x_∅, 1), cast to fp64, so it checks the closed form and the fold; `lam_ref64` checks Λ separately from the fp32 pre-activation. Neither re-runs an MLP (a stated primitive whose fp32 rounding is not the law's).

### 1.3 The tests that make it one object and one text

- **`body.module_of_record`** (phase 0a; identity): for every configured setting, host and join, `type(f.body) is engine.body.law.BodyLaw`, `type(f.port) is engine.body.law.NeedPort` where a port exists, and v10.8's `host.body_cls`, `host.port_cls`, `host.dead_zone`, `host.nrm`, `host.ladder_rule` are those objects (`is`). A source scan fails on any other definition of `BodyLaw`, `NeedPort`, `DeadZone`, `composed`, `coef`, `lack`, `anticipated`, `ladder_rule`, `ramp_st` or a duration-taking body step outside law.py and tests/body_ref.py (EV5's name scan and EV1's member scan, merged: CCEV2 W-1). The file's hash is printed in every run header.
- ▲ **`body.call_sites`** (phase 0a; an AST lint over the package, every family and join; CCEV1 S-1 (c)): every call of `.composed(` has at most two positional arguments and a `D_flow=` keyword whose expression is bound, in the same function, from `W.own_time(…, part='body')` or its `.flow` accessor; every call of `.coef(` names `D=`; every call of a `NeedPort` instance passes `perm` by keyword or not at all; any `.step(` on a body, any `port.key(`, any `ramp_st` fails. The lint prints each call site with its file and line.
- **`body.ref_independent`** (phase 0a): tests/body_ref.py's import graph excludes `engine`. ▲ **`body.ref_eager`** (CCEV2 W-3): the four reference functions are plain Python functions, never wrapped by `torch.compile` or a dynamo context; asserted by object type and by the FMA canary below.
- ▲ **`body.run_fused_bit`** (phase 0b; deterministic mode). **Forward bit for bit** between `RunFused` and `run_ref` on a synthetic chunk of 600 frames, B = 64, both seats, with ≥ 2 folded gaps, a birth, `held` ∈ {0, 1} per variable, all three clock forms, **a gap whose D_flow·(ι + ℓ) lies in (87.34, 103.28)** (A subnormal in fp32) and **frames with zero incoming gradient** (so that a subnormal product is exposed in the reverse pass), and **an FMA canary frame** (A, b, B) = (0.909597, 0.48083356, 0.2842758) in fp32, where mul-then-add gives 0.7216406 and a fused multiply-add 0.7216405 (my private check; any such triple serves), so that a contracted kernel or a compiled reference fails on its value. **Backward against `run_ref64`** at the length-scaled bound of Proposition T, for both `RunFused`'s reverse and autograd through `run_ref`; the two fp32 backwards against each other at twice that bound; **one-step teacher-forced backward** on 32-frame chunks at (k + 2)·u·(|A_t g_t| + Σ_c |G_{t,c}|) + 2⁻¹²⁶. The intrinsics, the FTZ flag and each margin are printed.
- ▲ **`body.display_ref`** (phase 0b; tolerance; CCEV1 EV5-m2; CCEV2 W-15): one-step, teacher-forced (both sides start from the same fp32 b_{t−1}): |apply(composed(…)) − display_ref64| ≤ **64·u** (u = 2⁻²⁴; ≈ 3.8·10⁻⁶) on every frame, gap frames included; trajectory over 600 frames against fp64 at (16·L + 32·n_gap)·u, printed with its margin (a sanity check, not the sharp test); **`body.lam_ref`**: |Λ − lam_ref64| ≤ 64·u·|Λ| (relative). Budgets in §2.3.
- ▲ **`body.forward_ftz_invariant`** (phase 0b): the forward of `RunFused` compiled with and without flush-to-zero is bit-identical on the subnormal chunk (Proposition D); the backward differs only below 2⁻¹²⁶ per step, inside Proposition T's floor.
- Kept: **`body.law_shared`** (the three settings with copied parameters give bit-identical (A, B, ℓ), b, b̂, d̂, keys and backward on one chunk), **`body.loop_is_ref`** (A with acts steps per frame with `apply`, which is `run_ref`'s op sequence, so lean and per-frame trajectories are bit-equal), ▲ **`body.scan_vs_run`** (ET2's `lin_scan` against `run_ref64` at (4⌈log₂ L⌉ + 2)·u per element; the sequential runner against `run_ref64` at 2·t·u; the two are never compared with each other on a fixed tolerance), the `port.*` namespace (eight tests) with ▲ **`port.twin_bit`** now asserting `torch.equal` on the raw bits of key and twin at d̂ = +0.0 for a W_d with an all-negative row.
- ▲ **`nest.ev5_on_eu2`** and **`nest.bodylaw_et2`**: forward bit for bit (the association is EU2's again); backward to Proposition T's bound. **`nest.vp_in_vpn`** (B at W_d ≡ 0 against J-vp): every nonzero element bit for bit; an exact zero may differ in its sign bit, so the comparison canonicalises zeros (x + 0.0) before `torch.equal` (ET5 §2's note, made a test rule).

---

## 2. The fp64 reference runner, the length-scaled bounds and the denormal clause

### 2.1 Proposition T (the runner's error against fp64, forward and backward)

**Setting.** b_t = A_t b_{t−1} + B_t with A_t ∈ [0, 1], B_t ∈ [0, 1), b_t ∈ (0, 1) (U1), evaluated in fp32 round-to-nearest as b̂_t = fl(fl(A_t b̂_{t−1}) + B_t). The reverse recurrence is g_{t−1} = A_t g_t + G_{t−1}, where G_{t−1} = Σ_{c ≤ k} G_{t−1,c} collects the k contributions arriving at b_{t−1} (the next step, the lack, the read, the drive; k ≤ 4 in A, B and C). Both fp32 paths and the fp64 reference are driven by the same fp32 A, B and the same fp32 contributions. Let u = 2⁻²⁴ and S = Σ_t Σ_c |G_{t,c}| (per stream and variable).

**Claims.** (i) |b̂_t − b_t^{64}| ≤ 2·t·u + O(u²). (ii) |ĝ_s − g_s^{64}| ≤ (2(L − s) + k)·u·S + O(u²). (iii) |ĝ_{A,t} − g_{A,t}^{64}| ≤ (4L + k + 1)·u·S + O(u²), and ĝ_{B,t} as (ii). The tolerance of `body.run_fused_bit`'s backward is **τ_L = (4L + k + 1)·u·S + L·2⁻¹²⁶**.

*Proof.* (i) Each step adds at most u|A_t b̂_{t−1}| + u|b̂_t| ≤ 2u (both ≤ 1), and an earlier error is multiplied by A_t ∈ [0, 1], so errors add without growth. (ii) Unrolled, g_s = Σ_{t ≥ s} (Π_{r=s+1}^{t} A_r) G_t, so |g_s| ≤ S. Assembling G in a different order costs at most (k − 1)u Σ_c |G_{t,c}|; each reverse step adds at most u|A_t ĝ_t| + u|ĝ_{t−1}| ≤ 2uS; both propagate through factors in [0, 1]. (iii) ĝ_{A,t} = fl(ĝ_t b̂_{t−1}) errs by |Δg_t|·|b| + |g_t|·|Δb_{t−1}| + u|g_t b| ≤ (2L + k)uS + 2LuS + uS. The floor L·2⁻¹²⁶ covers a subnormal product flushed or kept (§2.2). ∎ (Higham's standard bounds for recurrences and summation, from memory; the derivation above is self-contained.)

**What this changes.** EV5's 10⁻⁶ + 10⁻⁶|g| over 600 frames fails a correct kernel whenever slow variables make A_t ≈ 1 (CCEV2 EV5-T1: ≈ 600·u·|g| ≈ 3.6·10⁻⁵|g|). τ_600 = 2,405·u·S ≈ 1.43·10⁻⁴·S. **The sharp test is the one-step, teacher-forced comparison**, which does not grow with L; the trajectory bound only catches a kernel that is wrong, not one that rounds. The forward claim between the two fp32 paths stays **bit for bit**.

### 2.2 Proposition D (the forward is invariant to flush-to-zero)

**Claim.** On every frame B_t ≥ B_min ≈ 5.51·10⁻⁷, and b_t ≥ B_min after the first step (b_0 = b* ≥ 5.79·10⁻⁶). Hence fl(fl(A_t b̂_{t−1}) + B_t) is the same whether a subnormal A_t or a subnormal product A_t b̂_{t−1} is kept, flushed to zero, or underflows to 0: the forward of `RunFused` is bit-identical under any denormal mode.

*Proof.* Off gaps B_t = (1 − e^{−dt·s})·ι/s with s = ι + ℓ; ι, ℓ ∈ [r_lo, r_b]. (1 − e^{−dt s})/s decreases in s, so B_t ≥ (1 − e^{−0.1(r_lo + 1)})·r_lo/(r_lo + 1) = 5.507·10⁻⁷. On a folded frame B_t = af·bg + bf ≥ bf, the same bound. A product below 2⁻¹²⁶ ≈ 1.18·10⁻³⁸ is far below half an ulp of B_min (2.8·10⁻¹⁴), so it cannot move the rounded sum. ∎ (Arithmetic in /tmp/claude-0/EW5/checks.py; not evidence.)

**Where denormals do matter: the backward.** A_t is subnormal exactly when D_flow·(ι + ℓ) ∈ (87.34, 103.28), i.e. on absences of about 44 s at the fastest rates up to many hours at the slowest. Under the synthetic gap law such gaps are common, not exotic (CCEV2 W-5). In the reverse pass g_{t−1} = A_t g_t + G_{t−1} with G_{t−1} = 0 (a masked or pad frame) yields a subnormal under one mode and 0 under the other. **The denormal clause:** (a) `det_mode()` compiles `RunFused` without flush-to-zero (CUDA: no `-ftz=true`, no fast-math; Triton: the corresponding option off, from memory; the flag is read back and printed); (b) the eager references keep subnormals (PyTorch's default on CUDA, from memory; printed by a probe); (c) `body.run_fused_bit` holds the subnormal case of §1.3; (d) Proposition T's floor L·2⁻¹²⁶ makes the backward tolerance correct under either mode, so a platform that cannot turn FTZ off fails only the printed flag, never the value test. Parameter gradients through ∂A/∂(rates) = −D·A are formed by autograd in eager `coef`, outside the kernel.

### 2.3 The budgets of `body.display_ref` and `body.lam_ref` (derived, then doubled)

- **Closed form, one step, from the module's fp32 (ι, ℓ).** y = D(ι + ℓ) carries ≤ 2u relative error, so |ΔA| ≤ A·y·2u + u_exp ≤ (2/e + 1)u ≈ 2u (y e^{−y} ≤ 1/e: the exponent's condition number never costs more than a constant in absolute terms, at any duration). B = ((1 − a)ι)/(ι + ℓ): ≤ 7u absolute. A folded frame composes two pairs: A ≤ 7u, B ≤ 19u. b̂ = A b + B: **≤ 28u on a folded frame, ≤ 12u off gaps.** Tolerance 64u (twice the worst budget).
- **Λ from the fp32 pre-activation.** σ(v) in fp32 errs by ≤ 2u·σ; Λ = r_lo·(r_b/r_lo)^σ amplifies it by ln(r_b/r_lo) = 12.06, so ≈ 24u, plus ≈ 3u for the power and the product: **≈ 27u relative.** Tolerance 64u relative.
- **Why EV5's 10⁻⁶ + 10⁻⁶|b| is replaced.** It is 17u at small b and 34u at b near 1. At small b it lies below the 28u worst case of a folded frame, and if the reference re-ran Λ in fp64, Λ's ≈ 27u relative error would enter the rates on top, so EV5's single test could fail a correct law. Split into two tests, each budget is met with a factor of two.
- **Trajectory** (sanity only): errors of (A, B) do not grow under A ∈ [0, 1], so (16 L + 32 n_gap)·u bounds the 600-frame difference (≈ 5.8·10⁻⁴ at n_gap = 2); printed with its margin.

### 2.4 The same rule for every long recurrence in the family (CCEV2 W-15)

Every chunk-versus-step test in the family (B's h and M scans, `vpn.chunk_vs_step`, `vap.fast_path_exact` where it compares orders; C's map; A's ring caches) follows one form: **(i) one step, teacher-forced, bit for bit where both sides run the same op sequence, else c·u times the sum of absolute operands; (ii) trajectories against an fp64 loop at L·c·u·(1 + |state|), c = 2⌈log₂ n_red⌉ + 2 for the longest reduction n_red in one step.** No fixed tolerance is applied to two fp32 trajectories that reduce in different orders. This is v10.8's `num.tol` helper (§11, N-6); the family uses it and declares n_red per test.

---

## 3. The ladder rule on body-gradient share and walk ratio, offered to every body

### 3.1 The objection and what was wrong with its first repair

**CCEV2 EV5-T2:** the ladder read the body group's update ratio; under Adam (ε = 10⁻¹²) every parameter steps by ≈ lr whatever its gradient's size, so a body fed only noise shows a full-size update ratio, and the rule neither fires nor certifies life. CCEV2's repair reads `port.body_grad_share` (re-run at ×10 if below 10⁻² at 5 % of the gate) **and** the displacement-to-path ratio of `body.theta_walk` (re-run if below 0.1 at 20 %).

**Proposition W (the walk null under Adam).** Let a parameter's gradient be zero-mean noise, stationary, roughly Gaussian, with v_t ≈ σ² (β₂ = 0.999 averages over ≈ 1,000 steps) and first-moment coefficient β₁. Each step is ≈ lr·m_t/σ with m_t the EMA of the noise, so E|step| = lr·√(2/π)·√((1 − β₁)/(1 + β₁)), while the sum of n steps has standard deviation ≈ lr·√n (the EMA preserves the sum over long windows). The displacement-to-path ratio of a pure walk is therefore

  ρ_null(n, β₁) ≈ √((1 + β₁)/((1 − β₁)·n)),

**0.138 at n = 1,000 and β₁ = 0.9** (0.097 at n = 2,000; 0.032 without momentum). *Algebra in checks.py; approximate; not evidence.*

**Consequence.** A fixed bar of 0.1 over 1,000 steps sits **below** the pure-walk value at Adam's default momentum, so an inert body (ratio ≈ 0.14) would never fire it. The bar must be read against the null.

### 3.2 The rule (pre-registered; engineering; reads no loss; one function object)

- **Share** (`body.grad_share`; `port.body_grad_share` is its name in B and C): the median, over the steps in [4 %, 5 %] of the gate run, of RMS(raw gradient of the body group: MLP_ι, MLP_ℓ, θ̃, T̃_a) / RMS(raw gradient of the family's declared read group), both taken **before** the optimiser (an RMS, so that groups of different size compare). The read group is declared by the family: A, the heads (W_Q, W_K, W_V, β) of (3·r); B, (W_k, U_r) and Π's input block for M_tᵀq_t; C, (Θ_Q, Θ_φ); a join, its owner's read.
- **Walk** (`body.theta_walk`): for each of the 16 wd-0 parameters (θ̃_v, T̃_{a,v}), the ratio ‖θ(t₁) − θ(t₀)‖ / Σ‖Δθ‖ over the last n_w = min(2,000, steps available) steps before 20 % of the gate.
- **Fires** (x1 → x10 for the body group, once, never down): if share < 10⁻² at 5 %, **or** if the median walk ratio ≤ 2·ρ_null(n_w, β₁) at 20 %. Both gate results are printed; the full run proceeds at the rung the rule leaves. The update ratio of EV5's rule is printed beside, read by nothing (it cannot see inertness under Adam).
- **Never moved by loss, Rule A, where a level settles or an alive report.** The thresholds 10⁻² and 2·ρ_null, n_w and the window are engineering on the never-list (§10).

### 3.3 Offered to every join that holds a body

`ladder_rule` lives in engine/body/law.py, so a join that instantiates `BodyLaw` reaches it by the same import; `body.module_of_record` checks `host.ladder_rule is engine.body.law.ladder_rule`. A join declares its read group and opts in in its own file; the thresholds are not its to change.

| Holder of a body | Read group (declared by its owner) | Rung base | Status |
|---|---|---|---|
| [P-EW5] A lean, A with acts (J-allo-a) | (3·r)'s heads | ×1 | this file |
| [P-EW5] B (J-vp-n) | W_k, U_r, Π's M_tᵀq_t block | ×1 | this file |
| [P-EW5] C (J-rp-hq·𝒮) | Θ_Q, Θ_φ | ×1 | this file; C is the case CCEV2 raised |
| EW2's J-sm·𝒮 | its port's read (owner's) | owner's | offered; the body's gradient passes through z ⊙ (q − q⁰), slow at birth (CCEV2 §2.1 T4) |
| EW4's J-cat-b, J-cat-b·n | the category read (owner's) | owner's | offered |
| [P-ET3] as filed | — | ×10, printed "ET3's base" | unchanged (the rule only moves ×1 → ×10) |

---

## 4. Every objection from the EV critics against EV5, with its repair and where it sits

| # | Critic, item | Objection | Repair | Where |
|---|---|---|---|---|
| 1 | **CCEV1 S-1 (1)** (serious, shared with EV1) | two texts: layout, `step` against `composed`, DeadZone's +0., where `run_ref` and `nrm` live, each source scan rejecting the other's layout, each precedence rule naming the other loser | **the owner's file governs unconditionally**; BL-1 to BL-8 restated in the owner's names; one merged name-and-member scan | §1.1; §1.3; §11 N-1 |
| 2 | CCEV1 S-1 (2) | EV5's `coef` re-associates B, so bit claims against EU2 and ET2 fail in the last bit | **EU2's order restored**; the forward nests are bit for bit again | where-list; §1.2; §1.3 |
| 3 | CCEV1 S-1 (3); CCEV2 W-2 | EV2's and EV4's code call a retired signature: silent wrong durations under EV1's text, raising under EV5's; the identity test sees neither | **keyword-only durations** in `composed`, `coef`, `NeedPort.forward`; **`body.call_sites`** (AST, phase 0a); the call forms EW2 and EW4 use (§11 N-20) | §1.2; §1.3; §11 |
| 4 | CCEV1 EV5-m1 | "the trajectory is tested against an independent runner" over-claims | wording: **"the scan bit for bit against an independent runner; the law to tolerance against fp64 references of the display, the fold and Λ"** | §1.2; §2.3 |
| 5 | CCEV1 EV5-m2 | `display_ref` written "from (1·b)'s text", but the fold is in the where-list | `display_ref64` implements the display and the where-list's folded frame, and says so | §1.2 |
| 6 | CCEV1 EV5-m3 | base + (+0) turns −0.0 into +0.0; key and twin may differ in a sign bit | twin = nrm(base + 0.0) **and** the tilt canonicalised (+ 0.0), because a row of W_d with negative entries makes W_d·(+0.0) = −0.0; `port.twin_bit` on raw bits with such a row; nests compare after canonicalising zeros | where-list; §1.2; §1.3; §5 U2 |
| 7 | CCEV1 EV1-m1 | the precedence rule points both ways | no condition: the owner's file is the record | §1.1 |
| 8 | CCEV2 W-1 | where the module lives | one file; v10.8's other paths, if kept, re-export `is`-identical objects | §1.1; §11 N-1 |
| 9 | CCEV2 W-3 | `run_ref` must be independent and never compiled | tests/body_ref.py, torch only, eager; `body.ref_eager`; the FMA canary in the bit test | §1.2; §1.3 |
| 10 | **CCEV2 W-4, EV5-T1** | 10⁻⁶ + 10⁻⁶\|g\| over 600 frames fails a correct kernel | **`run_ref64`; Proposition T's τ_L = (4L + k + 1)uS + L·2⁻¹²⁶; one-step teacher-forced checks on 32-frame chunks** | §2.1; §1.3 |
| 11 | **CCEV2 W-5** | denormals: an FTZ kernel breaks bit equality on gap frames | **Proposition D: the forward is FTZ-invariant (B_t ≥ 5.5·10⁻⁷)**; FTZ off and printed; a subnormal case with zero incoming gradients in the bit test; the floor in τ_L | §2.2 |
| 12 | CCEV2 W-6 | EV2 calls `port.key` with [B, L, 32] | no `key` alias; `port(base.flatten(0, 1)[:, None], dn.flatten(0, 1), perm=…)` | §1.1; §11 N-20 |
| 13 | CCEV2 W-7 | one sham index for C-N | `need.derange` is the record's; EW4's C-N imports it | §1.1; §11 N-20 |
| 14 | CCEV2 W-8 | A-N absent from `requires_cells` and B.1 | requested (N-9); every first-wave set holding A lean books it (§9) | §9; §11 |
| 15 | CCEV2 W-9 | D_flow's shape per part | `W.own_time(Δ, cfg, part='body')` → D_flow [B, L, 8], held per variable | where-list; §11 N-4 |
| 16 | **CCEV2 W-15** | fixed tolerances over long recurrences | §2.4's one form for every long recurrence in the family; `body.scan_vs_run` against fp64 | §2.3; §2.4 |
| 17 | CCEV2 W-18 | coverage raises on the event-sparse life | A (601) and B (21) asserted on the event-dense life; the other seven print first effects measured from gating events | §9 S3; §11 N-8 |
| 18 | CCEV2 W-22, W-28 | requires-cells and the never-list per EV family | A-N, V-N (with J-vp at equal parameters), R-N, L-bχ, L-b; the never-list entries of §10 | §10; §11 N-9, N-10 |
| 19 | **CCEV2 EV5-T2** | the ladder cannot see an inert body under Adam | the rule on raw-gradient share and walk ratio, **with the walk read against Adam's null (Proposition W), because a fixed 0.1 over 1,000 steps lies below the pure-walk value 0.138**; one function object, offered to every join with a body | §3 |
| 20 | CCEV2 O-6 | stale prices | A-N 1.3 in every set holding A lean; the first-wave sets re-summed on one κ footing | §9.3 |
| 21 | **CCEV3 objection 1** (§3.5) | the one place ϑ_N's site acts has no own-stream control | **label, verbatim, beside the acts adder and ϑ_N's cell**: "no sham cell on the acts adder; a gain of the acts adder over A lean says nothing about whether the pairing of her own need with her own stream matters; A-N covers A lean only" | §9; §12 |
| 22 | CCEV3 ruling 3 | A-N on the never-list; not drawn on the acts adder | kept; on the never-list with its reason | §10; §12 |
| 23 | CCEV3 objection 3 to EV1 | the never-list must take the owners' additions | the derangement key, A-N and this file's new engineering (ladder thresholds, tolerances, the canonical +0.0) listed for B.6 | §10; §11 N-10 |
| 24 | CCEV3 table K, [P-EV5] column | the EV column with its labels | [P-EW5]'s column = table K's [P-EV5] cells, with ▲ for this file's changes | §12 |
| 25 | CCEV3 slot EW5 and the EW brief | one frozen first-wave set table, nothing chosen | §9: one table, every named set a column, run order by dependency only | §9 |
| 26 | CCEV1 §0; CCEV3 §0 | counts | identical (0), recounted | count |

**Catches of this file beyond the critiques** (each repaired above): the tilt itself can be −0.0, so CCEV1's twin repair alone does not make key and twin bitwise equal (row 6); CCEV2's walk bar of 0.1 lies below the Adam walk null at its own window (row 19); EV5's single `display_ref` tolerance lies below the derived budget once Λ is included (§2.3); the forward is FTZ-invariant by the floor on B, so the denormal clause concerns the backward only (row 11).

---

## 5. U1–U4 for the family (EV5's, with U2 made exact about zeros)

Fixed other parameters; acts off in B and C; A with or without acts at a fixed input stream.

- **U1, the body in the box.** b ∈ (0, 1)⁸ for any durations and rates; 𝒮_Δ ∘ 𝒮_{Δ′} = 𝒮_{Δ+Δ′} at equal (x, γ); the folded frame is the composition of two affine maps; one frame moves each variable by at most 18.1 % of its distance to balance (1 − e^{−0.2}). ▲ In fp32, B_t ≥ 5.5·10⁻⁷ on every frame (Proposition D).
- **U2, satiation exact with history (▲ restated).** At any frame where her lack is +0.0 on every variable: **inside the port, key and twin are bit-identical** (canonicalised tilt); **the need-bearing read equals the need-free read in every nonzero element bit for bit, and an exact zero may differ only in its sign bit** (relative to a need-free model that forms its key without the + 0.0), which no later operation of the read distinguishes (exp(±0) = 1; ±0 added to a nonzero value leaves it). A: the bias β_j s_i is ±0 and enters a softmax; B: q_t = k_t; C: per window.
- **U3, writes are need-blind** (EV5's, per setting on ν_need): ν_need^A = (θ̃, T̃_a, ω̃, τ̃_c, β̃); ν_need^B = (θ̃, T̃_a, W_d); ν_need^C = (θ̃, T̃_a, W_{d,·}). In A no carried state reads ν_need^A; in B nothing carried reads ν_need^B or the body's rate parameters; in C the rate parameters reach writes through b in the tags ζ, which is `ache.ages`' placement, removed by L-b. Label beside every set: "U3 holds per set only where no rendered act reads a need-bearing read."
- **U4, the need selects; it does not invent** (EV5's, unchanged).

▲ **What the freeze adds to U1–U4:** nothing about what she can learn. The ladder rule may change the body's learning rate by ×10 once, by measured quantities; it cannot change a value of the law, a level's satiability, or what any moment is worth (the β label's ground, extended to the rung).

---

## 6. Forward pass (the family's chunk step on the code of record; ≤ 30 lines)

```python
def need_chunk(F, st, bt, cfg):                     # F: one [P-EW5] setting; st carried, detached between chunks; B=64, L=600
    x = F.readings(bt)                              # [B,L,S,260]: per seat (m*sum q G(z), m) of both people via R; k4mask before R
    Dr, Dc, Df = W.own_time(bt.Delta, cfg, part='body')                     # [B,L,1],[B,L,1],[B,L,8]: raw, fades clock, flow (held inside)
    A_, B_, l = F.body.composed(x, bt.gap, D_flow=Df)                       # [B,L,S,8] each; keyword-only duration
    perm = need.derange(B, bt.key('sham')) if cfg.sham else None             # a gate cell's index, else None
    if not F.per_frame:                             # A lean, B, C: the body is input-driven: one launch per chunk
        b = F.body.run(st.b, A_, B_)                # [B,L,S,8] fp32; == run_ref forward bit for bit, FTZ or not
        dn = F.body.lack(b, l)                      # [B,L,S,8] d-hat; +0.0 where met
    if F.kind == 'allo' and not F.per_frame:        # A lean: ring of 600 records (g, sigma) + caches
        bh = F.body.anticipated(b, l)               # [B,L,2,8] both seats (his detached)
        s = F.incentive(bh if perm is None else bh[perm], st.ring)        # [B,L,600] DeadZone(Psi(bh) - Psi(S_tc(bh; P g_i, 0)), 20)
        o = F.read(x[..., 0, :], st.ring, s)        # (3.r): H=4 heads, bias beta_j s_i; then VIB, D_theta
    elif F.kind == 'vpn':                           # B: per-frame J-vp scan for h, pi, M (the parent's)
        for t in range(L):
            h, pi, M, kp = F.vp_step(st, x[:, t], Dc[:, t])          # [B,128],[B,256],[B,32,50],[B,1,32]; fades read D_clock
            q, _ = F.port(kp, dn[:, t, 0], perm=perm)                # [B,1,32]: nrm(W_k h + (W_d d-hat + 0.))
            o[:, t] = F.read(h, pi, M, q[:, 0])     # (3.n)
    elif F.kind == 'rp':                            # C: per-frame store, replay write, map read (the parent's)
        for t in range(L):
            F.second.gap_substep(st, bt.gap[:, t], Dc[:, t], cfg.gap_replay)   # map decay, replay in budget; no body step
            F.second.write(st, x[:, t], b[:, t])    # (1.rp-S),(2.rp): tags zeta = nrm(W_z sg[z; b]); store top-N; M
            base = F.second.read_base(st, x[:, t])  # [B,7,64] Theta_Q[c; e_h], formed apart
            q, _ = F.port(base, dn[:, t, 0], perm=perm)              # [B,7,64] per-window key
            o[:, t] = F.second.read(st, q)          # (3.rp-n)
    if F.per_frame:                                 # A with acts: per-frame apply, which IS run_ref's op order
        o, b = F.acts_loop(st, x, A_, B_, l, perm=None)              # no sham on the acts adder (label, §9)
    return F.loss(o, bt) + F.aux_loss(bt)           # v10's L_total; + L_VAP in B; + the act head's likelihood in A with acts
```

27 lines. Every branch is on a run-level flag; per-stream choices are masks. After each optimiser step (no gradient): `F.ladder.observe(raw_grads, params)`; at 5 % and 20 % of a gate, `ladder_rule(...)` is read once.

---

## 7. Training data and objective (EV5 §8, unchanged)

- **Data:** the Seamless Interaction **train** split through training/data/loader.py: both people's 65 live channels per 100-ms window (`face_bs` 52, `head_deg` 3, `voice` 9 with f0 NaN where unvoiced, log(1 + `stt_word_emits`)), with validity, `face_present`, Δt, gap flags and the life's reset; R's readings from the shared fp32 cache; lives of 4–40 chained interactions of one pair under the synthetic gap law (labelled "synthetic gap law: shape in Δt set by construction; only the carry is scored"). Seat 0 is "her". Turn labels are never inputs. Similar real dyadic data may enter through the same loader; none is booked. Validation and test splits only for gates, alive conditions (A2′ included), probes, the walk and share prints, and evaluation.
- **Objective: v10's L_total, unchanged in every setting:** the masked Gaussian NLL of both people's observed features at seven windows (2–30 s), the VIB term, the K4 terms at (0.4, 0.2, 0.4) with the word clause at factor 1 and (iii)'s two labelled forms; B adds L_VAP (256-way cross-entropy on the closed two-second futures); A with acts adds the act head's likelihood on sg(c). **Nothing else:** no loss on b, Ψ, T, s, ι, ℓ, θ, T_a, d̂ or W_d; no reward, return or value; no term rewards intake, satiation or drive reduction; **no term rewards, scores or selects his expressions.** The ladder, tolerances and references carry no gradient.
- **Why this gives her state what the Principles ask** (EV5's, unchanged). Principle 2: the innate part is form only (eight bounded variables, a two-rate exact step, a level, a horizon); what fills and drains them is fitted because it helps forecast both people. Principle 6: every variable is satiable by construction (U2); the need keys reads and never writes (U3); once met, its pull is zero, so nothing is maximised; social bonding is not named; whether a variable comes to be fed mainly through the partner is reported (`allo.his_share`, "a share is not a name"). Brief S0's need-conditioned attention: in all three settings the anticipated lack forms part of a query over memory. Principle 3: his frames reach the body only through her body map. Principle 10: one forecasting objective trains every part. **New here:** the ladder rule makes "the body learned nothing" detectable at the gate, so a null on Principle 6 is not mistaken for a body that was never trained.
- **What Seamless cannot train (labelled):** real deprivation over hours or days; rates slower than the five-minute window are set by initialisation. Every ϑ_N level with acts is a proxy (her seat is another person).

---

## 8. Parameters, state, cost per frame (EV5 §9, unchanged; the freeze adds no parameter)

| Setting | New parameters (body + port + need) | Total trained with v10's shared parts | State per stream | Forward MAC per frame (B = 1) |
|---|---|---|---|---|
| A | `BodyLaw` 69,024 + ω̃, τ̃_c 16 + read 100,224 + β̃ 4 + Π 199,168 ≈ **0.37 M** | ≈ 0.67 M | b°, b• (16 fp32); ring 600 × (260 + 65) fp16 + caches ≈ 0.73 MB | ≈ 2.3–2.8 M |
| B | `BodyLaw` 69,024 + W_d 256 = **69,280** over J-vp ≈ 0.83 M | ≈ 0.90 M | across a gap: M 1,600, h 128, b 8 = 1,736; across a chunk 3,521 (+ code window 784, cleared at gaps) | ≈ 1.6–2.6 M |
| C | `BodyLaw` 69,024 + W_{d,·} 3,584 + W_ζ 128 over ES5's 189,432 ≈ **0.26 M** | ≈ 1.02–1.22 M | M 8,320 fp32; store ≈ 12.1 MB; z ring 0.55 MB; b 8 | ≈ 2.0 M |

Shapes: x [B, L, S, 260] (S = 2 seats in A, 1 in B and C); (A, B, ℓ) and b [B, L, S, 8]; d̂ [B, L, S, 8]; B's key [B, 1, 32]; C's keys [B, 7, 64]. Inputs: both people's 65 cleaned features and validity per 100-ms window, the schedule tensors and the three durations; outputs: (μ, σ²) per person and horizon (and A's typed act with acts). The body step is ≈ 69 k MAC per seat per frame (twice on gap frames). The ladder's observer costs two RMS reductions per step and 16 running sums; the fp64 references run only in phase 0b on synthetic chunks (≈ 0.01 data-centre GPU-h together, fp64 at 1/64 rate on a 3090 included).

---

## 9. The first-wave freeze: EV5 A + B with EQ6 on v10.8 (one table; nothing chosen)

**What is frozen.** Before any run: the stages and their dependencies, the gate cells each stage draws, the Rule-A arms, the prints, the labels, the tests each stage needs and the prices, for every set the EV critics named that holds only the base (v10's map family, EN2 lean, EQ6 lean, the cache; g3 where named) and EV5's A and B blocks. **What is not frozen:** which set is trained, every operator row, and the order of stages that do not depend on each other. Changing any frozen entry makes a new configuration, printed apart and never pooled.

**Label, printed above every table in this section and wherever it is quoted:** "The cut order applies only inside a set the operator has chosen, on an overrun the operator has accepted. It never selects, ranks or proposes a set. The order of columns follows the critics' files (Z-numbers), not any preference."

### 9.1 The run order (stages by dependency only)

| Stage | Runs | Needs first | Gate cells and Rule-A arms (drawn at gate scale; never row levels; cells never Rule A) | Prints (read by nothing) |
|---|---|---|---|---|
| **S0** phase 0a (every set) | the input stage (V1, V2.pk-d, Q′) with its hash; R's pre-fit and the readings cache; `body.module_of_record`, **`body.call_sites`**, `body.ref_independent`, **`body.ref_eager`**, `lint.one_body_law`; `iter.key_chunk_invariant`; `sets.equal_state`; `sets.requires_cells` (A-N, V-N); `mem.reserved` at device level for every stage below; `perf.block_profile` | v10.8's N-1 to N-19 (§11) | — | the module hash; every call site; κ̂ per block measured (replaces §9.3's priors) |
| **S1** phase 0b, base | the map family's and EN2's conformance groups; EQ6's group (the `tc` tests, its dead time δ and coverage) | S0 | — | v10.8's guard logs |
| **S2** base full runs | anchor (v10 map family), EN2 lean, EQ6 lean (+ g3 in Z8–Z11) | S1 | EQ6's: `nonarrival_ref` arm, `self_nonarrival` ½ at gate scale (EQ6 §8, §10.3) | EQ6's prints as filed |
| **S3** phase 0b, body and port (sets holding A or the V-N block) | `body.run_fused_bit` (forward bit, backward τ_L, subnormal and FMA canary frames), `body.display_ref`, `body.lam_ref`, `body.forward_ftz_invariant`, `body.law_shared`, `body.loop_is_ref`, `body.scan_vs_run`; `port.*`; `allo.*` (A); `vap.*` and `vpn.*` (B); coverage at `max_delay` A 601, B 21 **asserted on the event-dense life**; on the seven others, first effects measured from each site's gating event and printed (`guard.first_effect_by_life`) | S0 | — | each margin against its bound; intrinsics and FTZ flag; first-effect frames per life |
| **S4** B: J-vp main (gate 20 %, then full) | J-vp, priced with EQ6 in the set (ET5's footing; the need-free turn-taking memory read) | S1 | its own as filed: the no-memory corner; λ_V ∈ {0.3, 1, 3}; lr | `vap.clip_share`; ET5's J-vp bars |
| **S5** B: the V-N block (gate scale) | J-vp-n (with the port) and **V-N** (its sham, `need.derange`), at equal state with J-vp at equal parameters | S3; S4's gate | V-N; J-vp at equal parameters (the twin); **the ladder rule at 5 % and 20 %** | `port.need_active_share` 1 / 5 / 20 %; `port.body_grad_share`; `body.theta_walk` with ρ_null beside; `vpn.wk_share`; ET5's A-need, A-body, A-port; alive k of 8; **the admission rule's (a), (b), (c), printed** |
| **S6** B: J-vp-n main (full) | only if S5's admission rule admits the need-keyed claim (EV5 §5.3); else "no need-keyed gain at equal state on B" is printed | S5 | — | as S5, at full scale |
| **S7** A lean (gate 20 %, then full) | J-allo-a's body lean (no acts) | S3 | the need-free twin (β ≡ 0); **A-N**; `incentive` ∈ {`full_step`, `intake`, `linear`, `untied`} (Rule A, cell by cell); **the ladder rule at 5 % and 20 %** | ET2's A1–A6; A2′ on validation streams; `allo.tail_share`, `allo.tail_dominance`, `allo.theta_walk`, `allo.his_share`; `body.grad_share`, `body.theta_walk` with ρ_null; alive k of 8 |
| **S8** A acts (J-allo-a under the contract; gate, then full) | the acts adder (per-frame `apply`) | S7's gate run, its alive report printed (a failure is printed and counted; nothing is cut); the share-field declaration under `guard.act_reader` | J-allo-a's gate (the fifth AC line); **no sham cell (label)**; the ladder rule on the acts copy | ϑ_N's site live; `allo.*` as S7; `acts.*` as filed |
| **S9** (sets holding A and the V-N block) | `body.copy_compare` between A's her-seat body and J-vp-n's, on validation | S5, S7 | — | CKA and Procrustes, with "one law, separate parameter copies" |

- **Order where no dependency exists.** {S4–S6} and {S7–S8} depend on nothing in each other. On one card they run in the order the operator gives; this table lists B's stages first only because the smallest named set (Z4) holds B alone; that is not a preference. Phase 0a's profile may show that they share a card's memory (B ≥ 11.5 GiB, A ≥ 7.5 GiB, the acts loop ≥ 17 GiB); `mem.reserved` decides only whether two can run at once, never which runs.
- **What fires a re-run** (pre-registered, measured quantities only): the ladder rule (+0.98 A, ≈ +0.9 B, beside); J-vp's fast-path booking rule; EQ6's own rules. **Nothing re-runs on a loss.**

### 9.2 The sets (columns), their cells and labels

| | Z4 (CCEV2 Q1) | Z5 (CCEV2 Q2) | Z1 | Z6 (CCEV2 Q3) | Z8 | Z9 | Z10 (CCEV3) | Z11 |
|---|---|---|---|---|---|---|---|---|
| Blocks over base 184.10 | B | A + A-N + B | A + A-N + B + V-N | A + A-N + acts + B | g3 + A + A-N | g3 + A + A-N + acts | g3 + A + A-N + acts + B + V-N | Z10 + J-vp-n main |
| Stages | S0–S2, S4 | S0–S4, S7 | S0–S5, S7, S9 | S0–S4, S7, S8 | S0–S3, S7 | S0–S3, S7, S8 | S0–S5, S7–S9 | S0–S9 |
| Gate cells drawn | J-vp's | + A-N, the twin | + V-N, J-vp at equal parameters | + A-N, the twin | A-N, the twin | A-N, the twin | A-N, V-N, twins | as Z10 |
| Body copies | 0 | 1 (A) | 2 (A, J-vp-n) | 1 per run (A lean; A with acts) | 1 | 1 | 2 | 2 |
| Ladder rule read | — | A | A, J-vp-n | A, acts | A | A, acts | A, acts, J-vp-n | as Z10 |
| ϑ_N | no site | site, no effect | site, no effect | **site live** | site, no effect | **site live** | **site live** | **site live** |
| `own.time` stance, one per stream (`rows.one_stance_per_stream`) | J-vp: only fades | A's body both, ring held; J-vp only fades | + J-vp-n: one stance binds its body; the projection only fades by construction (printed) | as Z5 | as Z5 | as Z5 | as Z1 | as Z1 |
| EQ6's `omission.stings` row | drawn (off / on-present / on-session, EK3's encoding) | same | same | same | same | same | same | same |
| Labels | the cut-order label; U3's per-set label | + "without the acts adder ϑ_N's site has no effect"; the β label; the twin label | + "one law and separate parameter copies: each family trains its own body on its own signal; no body is 'hers' in preference to another" | **+ the acts-adder label** (below); "on Seamless every act and draw is a proxy" | as Z5 | as Z6 | as Z1 and Z6 | as Z10 |

**The acts-adder label (CCEV3 §3.5, verbatim; beside S8 and ϑ_N's cell in Z6, Z9, Z10, Z11):** "no sham cell on the acts adder; a gain of the acts adder over A lean says nothing about whether the pairing of her own need with her own stream matters; A-N covers A lean only".

**Not in the first wave (any column):** replay (C, with R-N, L-bχ, L-b); every new field (EW2–EW4); act lines beyond J-allo-a; ET3.

### 9.3 Prices (planning priors on CCEQ2's one κ footing; none measured; none ranked)

Base = anchor 146.9 + EN2 lean 20.75 + EQ6 lean 15.7 + cache 0.75 = 184.10 (g3 + 3.9 where held). Blocks: A lean 13.7, A-N 1.3, A acts 4.6, B (J-vp) 9.67, V-N 1.86, J-vp-n main 3.11 (only under its rule). Days = GPU-h × κ / 24. Per card with CCEV2 §3's κ̂ (map family and g3 1.42 / 1.87; cache 1.80 / 2.35; EQ6 1.10 / 1.54; A lean and A-N 1.67 / 2.15; acts 1.29 / 1.67; B, V-N, J-vp-n 1.16 / 1.68). Arithmetic in sets.py (private; it reproduces CCEV2's rows to the hundredth).

| Set (not a ranking) | Data-centre GPU-h | Home days at κ 1.3 / 1.6 / 2.0 | 4090: h; days | 3090: h; days |
|---|---|---|---|---|
| Z4 | 193.77 | 10.50 / 12.92 / 16.15 | 268; 11.2 | 356; 14.8 |
| Z5 | 208.77 | 11.31 / 13.92 / 17.40 | 293; 12.2 | 388; 16.2 |
| Z1 | 210.63 | 11.41 / 14.04 / 17.55 | 295; 12.3 | 391; 16.3 |
| Z6 | 213.37 | 11.56 / 14.22 / 17.78 | 299; 12.5 | 396; 16.5 |
| Z8 | 203.00 | 11.00 / 13.53 / 16.92 | 287; 12.0 | 379; 15.8 |
| Z9 | 207.60 | 11.24 / 13.84 / 17.30 | 293; 12.2 | 387; 16.1 |
| Z10 | 219.13 | 11.87 / 14.61 / 18.26 | 307; 12.8 | 406; 16.9 |
| Z11 | 222.24 | 12.04 / 14.82 / 18.52 | 310; 12.9 | 411; 17.1 |

- **The need family's part of the largest set** (A lean + A-N + acts + B + V-N) is 31.13 data-centre GPU-h (+3.11 for J-vp-n main under its rule); per block on a 4090 / 3090: A 22.9 / 29.5 h, A-N 2.2 / 2.8, acts 5.9 / 7.7, B 11.2 / 16.2, V-N 2.2 / 3.1, J-vp-n main 3.6 / 5.2.
- **Beside, not in the sums:** v10.8's coverage ≈ +2.1 (≤ 4.5 under EW6's window, CCEV2 W-17); the ladder's re-runs A +0.98, B ≈ +0.9; this file's phase-0b additions ≈ +0.01; the V2.pk-d CPU pass 0.1–0.3. The anchor dominates every sum. **Phase 0a's `perf.block_profile` replaces every κ̂.**
- **Memory** (B = 64; device-level `mem.reserved` replaces each row; rule ≥ 1.8 GiB headroom with a display): A chunk-batched ≥ 7.5 GiB, the acts loop ≥ 17; B ≥ 11.5. Pass on a 24-GB card, one stage at a time.

---

## 10. The frozen table: what is fixed before any run (EV5 §12, with ▲)

Changing any entry makes a new configuration, printed apart and never pooled. Engineering entries are never moved by loss, Rule A, where a level settles or an alive report. **Nothing in this table is an operator row.**

| Group | Fixed content |
|---|---|
| **Lines** | the nine displays, byte-identical to EV5 and EU2: A 462 / 541; B 619 / 666 / 749; C 744 / 823 (de-glued 746 / 825 beside); state rules 1 / 3 / 4 |
| **Code of record** | engine/body/law.py: `BodyLaw`, `NeedPort`, `DeadZone`, `nrm`, `RunFused`, `derange`, ▲ `ladder_rule`; keyword-only durations; EU2's order in `coef`; the canonical + 0.0 in the port; its hash in every run header; tests/body_ref.py (four references) with its own hash |
| **Body constants** | n = 8; r_lo = 1/172,800 s⁻¹; r_b = 1 s⁻¹; ξ_max = 0.9; β_r = 10; MLP widths 260 / 261 → 128 GELU → 8; dt = 0.1 s |
| **Initialisation** | θ = 0.45; T_a ≈ 10 s; rates log-uniform on 30 s – 1 h at birth, b* = ½; W_d ~ 𝒩(0, 1/(8·d_q)); A: β_j = 1, τ_c ≈ 1 s, ω = 1 |
| **Port** | B: H_d = 1, d_q = 32; C: H_d = 7, d_q = 64; (key, twin); `nrm` ε = 10⁻¹² |
| **A's pricing** | Ψ with n = 4, m = 2; the two-sided tail at β_r; the outer ramp at β_s = 20 |
| **Absence** | `W.own_time(Δ, cfg, part)` → (Δ_raw, D_clock, D_flow); the body reads D_flow by keyword; fades read D_clock; C's `gap_substep` never steps the body |
| ▲ **Numerics** | fp32, TF32 off for the body, step, drive, tail and M scan; `RunFused` with RN intrinsics and FTZ off (flags printed); references eager, never compiled; **tolerances: forward bit; backward τ_L = (4L + k + 1)uS + L·2⁻¹²⁶, k = 4; one-step backward (k + 2)u·Σ\|operands\| + 2⁻¹²⁶; `display_ref` 64u one-step, (16L + 32 n_gap)u trajectory; `lam_ref` 64u relative; `scan_vs_run` (4⌈log₂ L⌉ + 2)u; §2.4's form for every family recurrence**; the subnormal and FMA canary frames |
| ▲ **Optimiser and ladder** | one body `GroupSpec` (ε = 10⁻¹², wd 0 on θ̃, T̃_a, ω̃, τ̃_c), W_d in it; rungs {×1, ×10}, base ×1 in A, B, C; **`ladder_rule`: raw-gradient RMS share < 10⁻² over [4 %, 5 %], or median walk ratio of the 16 wd-0 parameters ≤ 2·ρ_null(n_w, β₁) at 20 %, n_w = min(2,000, available), β₁ = 0.9** |
| **`max_delay`** | A 601; B 21; C to the life's end; asserted on the event-dense life |
| **Storage** | A: ring of 600 records + caches, frozen on absence rows; B: code window and pending ring `cleared_at_gap`; C: N = 4,096, R = 16 |
| **Cells** (gate cells; never row levels, never Rule A) | A-N (A lean; not drawn on the acts adder); V-N and J-vp at equal parameters (B); R-N, L-bχ, L-b (C); keys by real frame |
| **Admission** | EV5 §5.3: (a) beats its sham by more than the seed spread on lives of ≥ 4 interactions; (b) within one seed SD of its equal-state reference without the need; (c) alive conditions hold; else the null is printed |
| ▲ **First wave** | §9.1's stages and dependencies; §9.2's columns, cells and labels; §9.3's prices as priors |
| **Never by loss** (for B.6) | A-N, V-N, R-N, L-bχ, L-b; the derangement key; H_d; β_r, β_s; the ladder, ▲ its thresholds, window and null; T_a's and W_d's initialisations; `RunFused` against `lin_scan`; `DeadZone`'s form; `nrm`'s ε; ▲ the canonical + 0.0; ▲ every tolerance constant above; the one-sided tail; recompute-on-change for ϑ_N. Reason: each would choose, by a loss, whether her own need's pairing is held to account, whether the body is declared alive, or which numbers count as the law |
| **Prints (read by nothing)** | `allo.tail_share`, `allo.tail_dominance`, `allo.theta_walk`, A2′, `allo.his_share`; `body.theta_walk` with ρ_null; `body.grad_share`; the ladder's update ratio; `body.copy_compare`; `port.need_active_share` (1 / 5 / 20 %), `port.body_grad_share`; `vpn.wk_share`; `rp.level_lack_r2`; every tolerance margin |
| **Not frozen (the operator's)** | every operator row (ϑ_N's level, `own.time`'s flow and clock, the floor and the pull, K4's readings, Principle 3's level, `mourn.drains` and its forms, `omission.stings`, …); the training set; the order of independent stages |

---

## 11. The interface needed from v10.8 (EW1 writes it in parallel)

Hosted as **[P-EW5]**, one slot with three settings: `need = allo` (O8), `need = vpn` (O9), `need = rp` (O11). It supersedes [P-EV5], which is never configured (its `coef` order is withdrawn), and through it [P-EU2]. Until an item exists, the configuration that needs it raises. Where v10.8 words a host item differently, [P-EW5] follows v10.8; **on the module itself, the module governs, without condition.**

| # | Item | What [P-EW5] needs | Test | From |
|---|---|---|---|---|
| N-1 | the module imported, not restated | v10.8 §2.3 a pointer; `host.body_cls`, `host.port_cls`, `host.dead_zone`, `host.nrm`, `host.ladder_rule` are law.py's objects; any other path a re-export | `body.module_of_record`, `lint.one_body_law` | W-1; S-1 (a) |
| N-2 | keyword-only durations; the lint | `body.call_sites` in phase 0a over every family and join | `body.call_sites` | S-1 (b), (c); W-2 |
| N-3 | aliases that raise | `names.aliases`: `step`, `port.key`, `ramp_st`, `run_fused` → errors naming the record's member | `names.aliases` | S-1 (a) |
| N-4 | durations per part | `W.own_time(Δ, cfg, part)` → (Δ_raw, D_clock, D_flow[part]); `.clock`, `.flow` accessors; `held` per declared part | `own_time.three`; `slot.conform.gap_fold` | W-9 |
| N-5 | determinism and denormals | `det_mode()` compiles `RunFused` with RN intrinsics and FTZ off, both read back and printed; references eager | `body.run_fused_bit`; `body.forward_ftz_invariant`; `body.ref_eager` | W-3, W-5 |
| N-6 | length-scaled tolerances | `num.tol`: one-step teacher-forced and fp64-trajectory forms (§2.4), with c from the declared n_red | every `chunk_vs_step` | W-4, W-15 |
| N-7 | `num.hard` kinds | `hard.path` for B's fast path; `DeadZone`'s clamp a value-continuous kink | `num.hard_registered`; `vap.fast_path_exact` | EV5 V-4 |
| N-8 | `max_delay` and coverage | A 601, B 21, C `None`; asserted on the event-dense life; first effects from gating events on the other seven | `guard.window_covers`; `guard.first_effect_by_life` | W-18 |
| N-9 | `requires_cells` | A-N (A lean; flagged not drawn on the acts adder), V-N with J-vp at equal parameters, R-N, L-bχ, L-b | `sets.requires_cells` | W-8, W-22 |
| N-10 | never-by-loss list (B.6) | §10's list, with its reason | B.6; v22's checklist test | W-28; CCEV3 obj. 3 |
| N-11 | keyed streams by real frame | A's VIB noise, A's act draws, `need.derange` | `iter.pad_identity` on A and on a sham cell | EV5 V-8 |
| N-12 | absence rows | A's ring frozen; B's code window and pending ring `cleared_at_gap`; C's store held | `slot.conform.absence_freezes_rings` | EV5 V-9 |
| N-13 | equal state | across a gap; across a chunk beside | `sets.equal_state` | EV5 V-10 |
| N-14 | optimiser groups and the ladder | `GroupSpec` per §10; `opt.ladder_rule` calls law.py's `ladder_rule`; raw gradients read **before** the optimiser (`opt.grad_rms_hook`) for the body and the declared read group; path sums for the 16 wd-0 parameters | `opt.groups_applied`; `opt.ladder_one` (one object, one rung, no loss read) | EV5-T2 |
| N-15 | one stance per stream | `rows.one_stance_per_stream`: one `own.time` draw per stream per life binds every part of a family; parts "only fades by construction" print it | `rows.one_stance_per_stream` | CCEV3 |
| N-16 | nests and supersession | `nest.ev5_on_eu2` and `nest.bodylaw_et2` forward bit, backward τ_L; `nest.vp_in_vpn` bit after canonicalising zeros; `nest.allo_es2`; ES5 main at L-b ∧ W ≡ 0; ET3's join superseded by recount (EV5's label) | `nest.*` | S-1 (d); EV5-m3 |
| N-17 | hosted rows and the freeze | counts as §0; the [P-EW5] column of B.10 (§12); **§9's tables as v22's first-wave section, with the cut-order label**; κ̂ and memory rows | CCEW1's recount | slot |
| N-18 | evaluation hooks | `body.copy_compare`, `body.theta_walk` with ρ_null, `body.grad_share`, `port.need_active_share`, `port.body_grad_share`, `port.init_norm`; A2′ on validation | v22's hook list | EV5 V-14 |
| N-19 | memory and κ | `mem.reserved` at device level before each stage; `perf.block_profile` | `mem.reserved` | EV5 V-17 |
| N-20 | joins that hold a body (EW2, EW4) | `BodyLaw(d_x=…)` from the module, one copy each; calls `body.composed(x, gap, D_flow=W.own_time(Δ, cfg, part='body').flow)`; the port as `port(base.flatten(0, 1)[:, None], dn.flatten(0, 1), perm=…)` reshaped back (EW2); C-N on `need.derange` (EW4); `ladder_rule` offered with the owner's read group; "one law and N parameter copies" | `body.module_of_record`; `body.call_sites` over every configured join | S-1 (e); W-6, W-7 |

---

## 12. Settings rows (the [P-EW5] column for v10.8's B.10; nothing decided; no default labelled as chosen)

(n.r. = not representable; n.s. = not separable; every n.r. or n.s. cell is not drawn on its setting and is printed as such.) Table K's [P-EV5] column (CCEV3 §4.1) with every label, ▲ where this file changes or adds. No sub-cell is silent.

| Switch or row | A (`need = allo`) | B (`need = vpn`) | C (`need = rp`) |
|---|---|---|---|
| **No-place list** (`hostile.binds`, `bond.any`, `detach`, `letgo.operator`, L25, L27, `protest.valued`, `disclose.valued`, guests' templates) | no place (`rows.no_place`); beside `bond.any`, as context: no variable is named; `allo.his_share` reports, "a share is not a name" | no place | no place |
| `attn.feeds` | no place; "a mask on his half of the body's intake would be its site, not written" | no place | no place |
| **ϑ_N** | site: the share field σ of the record of the moment her act produced, live with the acts adder; placement fact: "live, a change of ϑ_N's level reaches moments written after it; the last minute's records keep the level they were written under until they leave the ring"; "no effect" without the acts adder; ▲ **the acts-adder label (§9.2)**; no level chosen | no site | no site |
| **`ache.ages`** | no place (the drive reads the present and anticipated state) | no place: "no state of this life keeps how long a lack lasted, outside the body's present level; parameters trained jointly carry population structure, not this life's history" | placement fact (CCET3 ruling 7, verbatim as EV5 §6); L-bχ, L-b and R-N booked, printed beside every join result, never Rule A or any loss; no level; U3 says the same |
| **`own.time`: absence flow** {moves; only fades} | the body both, through D_flow in `composed` (keyword); the ring held; "after an absence her recall still holds the last minute before it, whatever the absence flow; only the body moves or fades"; ▲ one stance per stream | "J-vp-n: both, for the body; only fades, for the projection"; ▲ one stance per stream binds the body; the projection prints "only fades by construction" | both, through `gap_replay` drawn jointly with the flow (two cells n.r., not drawn); the body follows the same draw |
| `own.time`: absence clock | κ_u in D_flow (body) | κ_u in D_clock (h, M) and in D_flow (body) | κ_u in D_clock (map, replay's mass) and D_flow (body) |
| `mourn.drains`, `drain_scope`, `partner_maps` | full: every record dead, body not drained; his-only: (i) n.r.; (ii) `his_half_mask`, offered, none chosen, both labels; destinations independent of the pull; no reset at a new partner | M → M₀ inside the centred ball whatever the pull; his part n.r.; the body as A's forms, none chosen | M → M₀, store emptied; his rows masked; the body (a) n.r. or (b) a his-half mask on its intake, offered, none chosen |
| The permanence floor; the prior pull (joint row) | do not reach the body or the ring; n.s.; not drawn | r_min clamps M's rate; M̄₀ ∈ {M₀; 0}; "pull off is not 'no prior'"; the body not reached | r_min in the map's decay; `floor_reach` placement fact; (off, > 0) n.s.; the body not reached |
| `omission.stings` | n.r. (EQ6's row in the base is drawn as EQ6 files it, §9.2) | n.s. (written by construction); never pooled | n.s. (a residual on replay) |
| **`seek.forecast`**; L27's handle note | no place; "on" n.r.; routes O8-1 … O8-5 guarded; the drive-gradient fence | O9-1 … O9-6 guarded; O9-7: "what her need changes in what she expects of him; not an estimate of her effect on him; read by nothing"; `guard.vpn_need_no_act`; the twin key read only by `port.twin_bit` and validation | O11-1 … O11-6 guarded; O11-6 evaluation only; `guard.rp_need_no_act` |
| ▲ The ladder, tolerances, references | not a switch: engineering, never by loss; **no estimate, print or tolerance margin is shown beside any switch or decides one** | same | same |
| The singular evening; `keep_singular`; keep criterion | `reader_only`; levels n.s.; `keep_singular` n.r.; G5: "one moment is one record of at most 601 in a softmax, its logit shifted by need by at most β_jΨ(b̂); one frame moves each body variable by at most 18.1 % of its distance to balance" | ς multiplies the write; does not reach the body or the need; `keep_singular` n.r. | π_j as replay propensity and retention, never permanence; G5: "its size and her need change neither how often a moment is replayed nor how long it is kept" |
| **Erasing or overlaying; `cause_birth`; `write_depth`** | erase only; overlay n.r.; `cause_birth` no place; `write_depth` n.r. | erase only; "the centred bound is not an erasing setting"; `cause_birth` no place; `write_depth` n.r. | erase in the map; the store retains; earlier stored moments may be rewritten by replay; `cause_birth` no place; `write_depth` n.r. |
| K4, readings, K4b; K9/Q36; `send_snippets`; habit exponents | K4 at (0.4, 0.2, 0.4), word clause at factor 1, (iii)'s two forms; m from `k4_write` on both seats; the rest no place (Ψ's (4, 2) are innate form) | his half of ĝ carries `k4_write`; the rest no place | the body's ĝ reads masks at `k4_write`; the rest no place |
| Principle 3 | `strong` live (`guard.allo_p3`); `complete` = `strong` for the state, booked beside, labelled broader; `weak` booked beside | the door extended to b and d̂ | the door extended to b, d̂ and the per-window read |
| D171 | nothing bounds mirroring; the body's bounds are its form | same | same |
| What reaches Claude | nothing | nothing | nothing |
| The final training set | the operator's; §9 prices and freezes, chooses nothing | same | same |
| Rule-A arms | `incentive` ∈ {`full_step`, `intake`, `linear`, `untied`} | λ_V ∈ {0.3, 1, 3}; lr | lr |
| Gate cells (never row levels, never Rule A) | A-N (lean; not drawn on the acts adder) | V-N; J-vp at equal parameters | L-bχ, L-b, R-N |

**Labels beside every set holding two or more body copies:** "one law and separate parameter copies: each family trains its own body on its own signal; no body is 'hers' in preference to another"; the β label ("β_r and β_s shape how the body learns its levels … never whether a variable is satiable or what any moment is worth; they are never moved by loss, by where levels settle, or by the alive report"), ▲ extended: "**the same holds for the ladder's rung**"; U3's per-set label.

---

## 13. Comparison with existing operations

The freeze adds no expressivity; EV5's comparison holds and is kept short.

| Operation | What the need family can represent or learn that it cannot | What it does that this family does not |
|---|---|---|
| **Attention** | a per-key bias (A) or a key tilt (B, C) produced by a carried, bounded, satiable state that vanishes exactly, with history, at satiation; in A the bias is the drop of a convex drive under the state's own transition run on the key's content | unbounded recall of any past token; no carried state |
| **SSMs (S4, Mamba)** | the body is a diagonal selective SSM with exact zero-order hold over any clocked gap, in a box; its deficit acts on a read key only, never on what is written. ▲ Its runner is checked against fp64 with a derived, length-scaled bound; a selective scan run as a parallel prefix (as Mamba's kernels do, from memory) is the `lin_scan` form here, tested at its own log-depth bound and never used for a bit claim | long first-order memory of content at many scales |
| **Linear attention, fast weights (DeltaNet, gated DeltaNet, TTT)** | B's and C's memories are delta-type writes; added is a read key tilted by a satiable lack that provably never enters the write (U3) | a write every frame; associative storage of arbitrary values |
| **Gated cells (LSTM, GRU)** | a GRU-like convex update whose gate and candidate are exact in clocked time and read no state; the lack modulates reads only | free nonlinear per-frame content |
| **Memory networks (NTM, DNC)** | recall by content plus need, the need's effect zero at satiation; C's store is replayed into a map, never read by the output | learned allocation and addressed writes |
| **Kalman fast weights** (v10's map) | no certainty is carried; the need reads, never weighs evidence | certainty-weighted writes |
| **Conditioning (FiLM, hypernetworks; from memory)** | the need enters one read key or one logit bias only, never a mean or a feature scale (X3 D6), identical to absent at satiation | arbitrary modulation of every layer |
| **Homeostatic RL** (Keramati and Gutkin 2014; Yoshida, Sprekeler and Gutkin 2025) | drive and drive reduction are theirs (A), with no reward, return, policy or discount; the drive values memories for a forecast | learning to act for internal reward |

**Special cases (exact by flags):** A at β ≡ 0 is a one-minute causal attention plus a decoder; A at `incentive = intake` is ER1; B at W_d ≡ 0 is J-vp (every nonzero element bit for bit; zeros canonicalised); C at W ≡ 0 is the need-free twin, and at L-b ∧ W ≡ 0 ES5 main. No setting is a special case of another. **Originality:** the construction is the parents'; new here is engineering: one text, derived numerical bounds, a walk null for the ladder, and a frozen first wave. Not depth.

---

## 14. Ingredients (cited to the X-files, through the parents) and what was left out

**Used (unchanged from EV5):** the bounded two-rate body, log-space rates, birth at the absent balance, the absence clock and the elapsed-time step (EN4 → ER1 → ES2 → ET2 → EU2 → EV5; op-round-EA/X3 B7, X2 I25); the deficit only at read time, the carried state never reading it (X2 I23); the efference copy of the need-free read (X2 I24); need may key a read or bias a logit, never shift a mean (X3 D6); needs through a memoryless overlay (X1 K1); one law for both seats, him read through her body map (X3 A8, A9; X1 R1); records recomputed under the current encoder (X3 A7); multi-horizon forecasting of both people as the only objective (X1 T1; X3 D1); the replay map and store (ER4 → ES5 → ET3; X1 S8; X3 A3, B1, B11, D4); the turn-taking projection and its partner memory (ER2 → ES3 → ET5; X3 D1, D2; X2 I9, I31, I32); Keramati and Gutkin's drive (A); straight-through and surrogate-gradient estimators (from memory: Bengio, Léonard and Courville 2013; Neftci, Mostafa and Zenke 2019).

**New here, engineering only (no X-file; from memory):** forward and backward error bounds for linear recurrences and summation (Higham, *Accuracy and Stability of Numerical Algorithms*); IEEE 754 signed-zero and subnormal semantics; Adam's moment estimates (Kingma and Ba 2015) for the walk null; the parallel-prefix scan (Blelloch 1990) for `lin_scan`'s bound.

**Left out, deliberately:** any reward, return, policy, value or discount; any loss on the body, drive, tail or lack; any named variable, physiological target, channel assigned to a variable or partner index; any need-biased selection or write; the need in B's projection; one body shared across families in one run; a parallel scan as the runner of any bit test; a second implementation of the law, the port or the ladder rule; a ladder that reads a loss or moves down; fixed tolerances on long trajectories; `step` as a second name; A-N on the acts adder (not equal-state); replay and the new fields in the first wave.

---

## 15. What could reach Claude

Nothing. No body value, lack, port output, twin key, share, record, tilt, map value, item, tag, projection, memory entry, sham index, ladder reading, tolerance margin, probe, alive report or label produces text or enters a prompt (Principle 4). How the body might change how Claude processes is not opened here. **No fixed text for Claude is proposed.** `send_snippets`, K9 and Q36 stay undecided.

---

## 16. Left open (recorded, nothing decided)

- **For CCEW1:** the counts (identical); Propositions T, D and W and the budgets of §2.3 (my derivations, first order in u; the constants are doubled, not tight); whether canonicalising the tilt is the whole of U2's zero question (I find no other path where the sign of a zero reaches a value: no read divides by a key element).
- **For CCEW2:** whether the platform's Triton or CUDA toolchain lets FTZ be turned off for this kernel and read back (if not, Proposition D keeps the forward bit claim and τ_L's floor keeps the backward test; only the printed flag fails); whether ρ_null's Gaussian, stationary approximation is close enough at n_w = 2,000 (a heavier-tailed gradient lowers the null slightly; 2·ρ_null leaves room); the per-card κ̂ of every first-wave stage, which phase 0a replaces.
- **For CCEW3:** the acts-adder label's place in §9.2 and §12; whether the first-wave table's stage order, listed by dependency with independent stages left to the operator, reads as neutral.
- **For EW1:** N-1 to N-20. Until they exist, [P-EW5]'s settings raise at configuration and no first-wave set is configurable. If EW1 keeps `step` as the same object as `composed`, nothing here changes (§1.1).
- **For EW2 and EW4:** the call forms of N-20 and the offer of `ladder_rule`; whether to take it is theirs.
- **Unproven, as in the parents:** whether any satiable variable is learned on real streams; whether any need-keyed gain survives its sham; whether Seamless's five-minute window is enough for the body's slow rates.

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
