# EU2: the need family in one file on one bit-exact body law (J-allo-a frozen; J-vp-n and replay's need join on one need port)

Designer EU2, round EU, 2026-12-22, under the operator decision of 2026-12-21. Slot: the EU2 row of op-round-EU/00-brief.md. It deepens three ET files together: ET2 (op-round-ET/ET2-satiable-body-final.md), ET3 (ET3-replay-need-join-final.md) and ET5 (ET5-turn-taking-final.md). **Nothing was trained, simulated or run on data. No data was opened.**

## Count and length, first

- **Equations: three display lines per setting, each one assignment** (a tuple counts as one, CCER1's R-R1). The file offers **three settings, each a complete operation on its own**, and no setting reads another's lines. They are the record's three need-bearing families on one body law:
  - **A, J-allo-a frozen** (the satiable body, her acts hosted): (1·b) body, (2·s) incentive, (3·r) read.
  - **B, J-vp-n** (the turn-taking memory read keyed by need): (1·n) projection and body, (2) memory, (3·n) need-keyed read.
  - **C, J-rp-hq·𝒮** (replay's need join, on the composed step, compact display): (1·rp-𝒮) store and body, (2·rp) replay write, (3·rp-n) need-keyed read.
- **Counting convention:** CCEB1's, as kept through CCEN1's R-N1 and CCEO1's R-O1 to R-O6; CCER1's state-rule column (R-R1); CCES1's R-S1 for tuples. Tokens come from CCEH1's `len.py`, copied unchanged from /tmp/claude-0/CCET1/ into /tmp/claude-0/EU2/ and run over the nine display blocks below, labels included. R is counted on both footings: as a symbol (R sym.), and written once (R wr.: +79 on the ER1/EN4 footing for A and C, as ET2 and ET3 filed; +83 on the EQ6/ES3 footing for B, as ET5 filed). Following CCET1's ruling (ii), **cross-family comparisons are made on R sym.** A private count, not evidence.

| Setting | Lines (my run) | Weak / R sym. / R wr. | ET parent as filed (CCET1's recount) | **Longer or shorter** | State rules |
|---|---|---|---|---|---|
| **A** J-allo-a frozen (hosted) | 219 / **123** / 120 | — / **462 / 541** | ET2 468 / 547 | **shorter, −6 (−1.3 % / −1.1 %)** | 1 (b) |
| A with the act and twin draws written in (transparency) | ET2's (2·s-a), (3·r-a) with the same −6 | — / 519 / 598 | ET2 525 / 604 | −6 | 1 |
| **B** J-vp-n | **365** / 167 / 114 | **619 / 666 / 749** | ET5 618 / 665 / 748 | **+1 (+0.2 %), a counting correction only; the content is identical** | 3 (h, M, b) |
| **C** J-rp-hq·𝒮, compact, on the composed step | **352** / 206 / 186 | — / **744 / 823** | ET3 749 / 828 (displayed composition); CCET1's bound compact form 744 / 823 | **shorter than ET3 as filed, −5 (−0.7 % / −0.6 %); identical to the compact form CCET1 asked to bind** | 4 (membership, u, M, b) |
| B main line J-vp (unchanged; the twin of B) | 145 / 167 / 60 | 372 / 392 / 475 | ET5 J-vp | identical | 2 |
| C main line (ES5 main = ER4; the need-free, body-free corner) | ES5's | 461 / 461 | ET3 main | identical | 3 |

**Where the differences sit (no line added; no symbol added):**
- **A, −6 tokens: a display seam closed.** ET2's display wrote the anticipated state as h ⊙ e^{−τ_a ⊙ ℓ(x, 𝟙^gap_t)}, while its where-list and its code (`l` returned by `BodyLaw.step` from the real frame's coefficient, γ = 0) compute ℓ(x_t, 0). On a folded frame the display therefore showed a different load from the one computed. (2·s) now displays ℓ(x^p_t, 0), what the code computes on every frame. The value is bit-identical to ET2 as coded; only the display was wrong.
- **One alphabet for the body (0 tokens):** the three parents wrote one law with three sets of letters (ET2: h, k, ρ, τ_a; ET3: b, k, Λ, T_a, x; ET5: b, ι, Λ, T_a, ĝ). The three displays now use ET5's letters: body b, intake ι (k is a key in B and C), load ℓ, rate map Λ, horizon T_a, body input ĝ. **The 𝒮 definition is the same byte string in (1·b), (1·n) and (1·rp-𝒮), and d̂ is the same byte string in (3·n) and (3·rp-n)** (checked by string match in my private file; not evidence).
- **B, +1: a tokenizer artifact, found here.** The script strips the thin space `\,` and glues `\iota\,x` into one macro, so ET5's filed 364 for (1·n) counted MLP_ι x as one token. With braces (`\mathrm{MLP}_{\iota}\,x`) the count is honest: 365. ET5's figures 618 / 665 / 748 become **619 / 666 / 749**. The weak footing replaces ĝ's strong form (44 tokens) by (m ⊙ f, m) (17 tokens), as CCET1 did.
- **C, −5:** the compact display (CCET1 ET3-m1): 𝒮 applied once with 𝟙^gap_t, and the gap composition (absence at the absent frame, then the real frame at γ = 0) stated in the where-list as a schedule fact of the one body law. Under R-N1 this is a state-independent order of two displayed applications of one displayed operator (CCET1's ruling).
- **The shared need port costs 0 tokens:** B and C already display nrm(base key + W_d d̂) with the same d̂. What is new is that both are one code primitive, `need.port` (§3), with one initialisation, one test set and one sham cell.

---

## The three equations

**Setting A: J-allo-a frozen** (her acts hosted by the harness's act path, as since EQ4; ET2's lines, one display seam closed).

$$
\textbf{(1·b) body}\qquad b^p_t=\mathcal S_{\Delta t^b_t}\big(b^p_{t-1};\,x^p_t,\,\mathbb 1^{\rm gap}_t\big),\quad \mathcal S_\Delta(b;x,\gamma)=b^\ast+(b-b^\ast)\odot e^{-\Delta\odot(\iota(x)+\ell(x,\gamma))},\ b^\ast=\iota(x)\oslash\big(\iota(x)+\ell(x,\gamma)\big),\quad \big(\iota(x),\ \ell(x,\gamma)\big)=\big(\Lambda(\mathrm{MLP}_{\iota}\,x),\ \Lambda(\mathrm{MLP}_\ell[x;\gamma])\big),\quad \Lambda(u)=r_{\rm lo}\big(r_b/r_{\rm lo}\big)^{\sigma(u)},\quad x^p_t=\big[\hat g^p_t;\ \hat g^{\bar p}_t\big],\quad \hat g^p_t=\Big(m^p_t\odot\textstyle\sum_k\tilde q^p_kG_k(\hat z^p),\ m^p_t\Big),\ (\tilde q^p,\hat z^p)=R(f^p_t,m^p_t)
$$

$$
\textbf{(2·s) incentive}\qquad s^p_{i,t}=\Big[\Psi\big(\hat b^p_t\big)-\Psi\big(\mathcal S_{\tau_c}(\hat b^p_t;\,P^pg_i,\,0)\big)\Big]_+,\quad \Psi(b)=\big\|\omega\odot[\theta-b]_+\big\|_4^2,\quad \hat b^p_t=b^p_t\odot e^{-T_a\odot\ell(x^p_t,0)},\quad g_t=\Big[\hat g^{\circ}_t-(1-\vartheta)\odot\mathrm{sg}\big(\hat a_t-\hat a^{\rm tw}_t\big);\ \hat g^{\bullet}_t\Big]
$$

$$
\textbf{(3·r) read}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=D_\theta\Big(\mathrm{VIB}\big(\Pi[\,x^{\circ}_t;\ o^r_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big),\quad o^r_t=\Big[\textstyle\sum_{i\in\{t\}\cup\mathcal W_t}\operatorname{softmax}_i\big(x^{\circ\top}_tW_{Q,j}^{\top}W_{K,j}\,g_i/\sqrt{d_k}+\beta_j\,s^{p(r)}_{i,t}\big)\,W_{V,j}\,g_i\Big]_{j=1}^{H}
$$

**Setting B: J-vp-n** (ET5's lines; line (2) is J-vp's memory, unchanged).

$$
\textbf{(1·n) projection and body}\qquad \big(\pi_t,\ b_t\big)=\Big(\operatorname{softmax}\big(U_\pi h_t+U_r^{\top}M_{t-1}^{\top}k_t\big),\ \mathcal S_{\Delta t^b_t}\big(b_{t-1};\,\hat g_t,\,\mathbb 1^{\rm gap}_t\big)\Big),\quad h_t=a_t\odot h_{t-1}+(1-g_t)(1-a_t)\odot W_h\big[\xi^{\circ}_t;\ \xi^{\bullet}_t;\ \xi^{\circ}_t\odot\xi^{\bullet}_t\big],\quad a_t=e^{-\Delta t_t\,\mathrm{softplus}(W_a[\xi^{\circ}_t;\,\xi^{\bullet}_t]+b_a)},\quad k_t=\mathrm{nrm}(W_k h_t),\quad \xi^r_t=E\big(x^r_{t-7\ldots t}\big),\quad \mathcal S_\Delta(b;x,\gamma)=b^\ast+(b-b^\ast)\odot e^{-\Delta\odot(\iota(x)+\ell(x,\gamma))},\ b^\ast=\iota(x)\oslash\big(\iota(x)+\ell(x,\gamma)\big),\quad \big(\iota(x),\ \ell(x,\gamma)\big)=\big(\Lambda(\mathrm{MLP}_{\iota}\,x),\ \Lambda(\mathrm{MLP}_\ell[x;\gamma])\big),\quad \Lambda(u)=r_{\rm lo}\big(r_b/r_{\rm lo}\big)^{\sigma(u)},\quad \hat g_t=\big[\hat g^{\circ}_t;\ \hat g^{\bullet}_t\big],\quad \hat g^p_t=\Big(m^p_t\odot\textstyle\sum_k\tilde q^p_kG_k(\hat z^p),\ m^p_t\Big),\ (\tilde q^p,\hat z^p)=R(f^p_t,m^p_t)
$$

$$
\textbf{(2) memory}\qquad M_t=\bar M_0+\operatorname{clip}_{\rho_P}\Big(a^M_t\,(M_{t-1}-\bar M_0)+m_s\,k_s\big(U_r(\hat y_s-\pi_s)\big)^{\top}\Big),\quad s=t-H-1,\quad \hat y_s=\mathrm{onehot}\Big(\big[\mathbb 1\big[\tfrac{1}{|\beta_j|}\textstyle\sum_{i\in\beta_j}\mathbb 1[w_v^{\top}x^r_{s+i}+b_v>0]>\tfrac12\big]\big]_{r,j}\Big),\quad m_s=\varsigma_s\,n_s\,\sigma(w_\eta^{\top}h_{s-1}+b_\eta),\quad a^M_t=e^{-\Delta t_t\max(\mathrm{softplus}(w_M^{\top}h_{t-1}),\,r_{\min})}
$$

$$
\textbf{(3·n) need-keyed read}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=D_\theta\Big(\mathrm{VIB}\big(\Pi[\,h_t;\ U_r\pi_t;\ M_t^{\top}q_t;\ \mathbf 1_r\,]\big),\ \kappa_t,\ \varphi(\tau)\Big),\quad q_t=\mathrm{nrm}\big(W_k h_t+W_d\,\hat d_t\big),\quad \hat d_t=\big[\theta-b_t\odot e^{-T_a\odot\ell(\hat g_t,0)}\big]_+
$$

**Setting C: J-rp-hq·𝒮 on the composed step, compact display** (ET3's lines; line (2·rp) byte-identical to ES5 and ER4).

$$
\textbf{(1·rp-𝒮) tagged store and body}\qquad \big(\mathcal I_t,\,b_t\big)=\Big(\operatorname{top}^{\,u_t}_{N}\big(\mathcal I_{t-1}\cup\mathcal C_t\big),\ \mathcal S_{\Delta t^b_t}\big(b_{t-1};\,\hat g_t,\,\mathbb 1^{\rm gap}_t\big)\Big),\quad j=\big(k_j,\,\zeta_j,\,h_j,\,a_j,\,y_j,\,m_j,\,\varsigma_j,\,\pi_j\big),\quad k_j=\mathrm{nrm}\big(\Theta_K[\,c^{w}_j;\,e_{h_j}\,]\big),\quad \zeta_j=\mathrm{nrm}\big(W_\zeta\,\mathrm{sg}[\,z_{t_j};\,b_{t_j}\,]\big),\quad u_{j,t}=\gamma_u^{\,\delta t_t}\,u_{j,t-1}+\pi_j\,\chi_{t,j},\quad \mathcal S_\Delta(b;x,\gamma)=b^\ast+(b-b^\ast)\odot e^{-\Delta\odot(\iota(x)+\ell(x,\gamma))},\ b^\ast=\iota(x)\oslash\big(\iota(x)+\ell(x,\gamma)\big),\quad \big(\iota(x),\ \ell(x,\gamma)\big)=\big(\Lambda(\mathrm{MLP}_{\iota}\,x),\ \Lambda(\mathrm{MLP}_\ell[x;\gamma])\big),\quad \Lambda(u)=r_{\rm lo}\big(r_b/r_{\rm lo}\big)^{\sigma(u)},\quad \hat g_t=\big[\hat g^{\circ}_t;\ \hat g^{\bullet}_t\big],\quad \hat g^p_t=\Big(m^p_t\odot\textstyle\sum_k\tilde q^p_kG_k(\hat z^p),\ m^p_t\Big),\ (\tilde q^p,\hat z^p)=R(f^p_t,m^p_t)
$$

$$
\textbf{(2·rp) replay write}\qquad M^p_t=M^p_0+\operatorname{clip}\Big(\bar M^p_t-M^p_0+\frac{\eta^p_t}{\max(1,\|\varsigma_t\|_\infty)}\sum_{j}\chi_{t,j}\,\big(\varsigma_j\odot m^p_j\odot(y^p_j-\bar M^p_t\phi_j)\big)\phi_j^{\top},\,-\beta,\,\beta\Big),\quad \chi_{t,j}=\rho_t\operatorname{softmax}^{R}_{j\in\mathcal I_{t-1}\cup\mathcal C_t\cup\{\varnothing\}}\big(s_\chi\,\hat q_t^{\top}k_j+\zeta_j^{\top}A\,\zeta_t+\alpha_{h_j}(a_j)+\log\pi_j\big),\quad \phi_j=\mathrm{nrm}\big(\Theta_\phi[\,k_j;\,\zeta_j\,]\big),\quad \bar M^p_t=M^p_0+\min\big(e^{-\lambda_t\Delta t^{\ell}_t},\,e^{-r_{\min}\Delta t_t}\big)\odot(M^p_{t-1}-M^p_0)
$$

$$
\textbf{(3·rp-n) need-keyed read}\qquad\big(\mu^r_t(\tau),\,\sigma^{2\,r}_t(\tau)\big)\;=\;\big(L\,G_\tau\,o^r_t,\ 0\big)\;\oplus\;D_\theta\Big(\mathrm{VIB}\big(\Pi[\,o^r_t;\ \bar\kappa^r_t;\ c^r_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big),\qquad o^r_t=\Big[M^p_t\,\mathrm{nrm}\big(\Theta_\phi[\,\mathrm{nrm}(\Theta_Q[\,c^r_t;\,e_h\,]+W_{d,h}\,\hat d_t);\,\zeta_t\,]\big)\Big]_{p,\,h=1}^{7},\quad \hat d_t=\big[\theta-b_t\odot e^{-T_a\odot\ell(\hat g_t,0)}\big]_+,\quad \zeta_t=\mathrm{nrm}\big(W_\zeta\,\mathrm{sg}[\,z_t;\,b_t\,]\big),\quad z_t=o^{\circ}_{t-1}\big|_{\hat d=0}
$$

Under `strong` and `complete`, B's code inputs x^r are read through her body map, EQ6's and ES3's (1s) block, unchanged and counted inside B's R sym. footing (+20), as ET5 filed.

### Where-list (the parents' where-lists hold item for item, except where marked ▲)

**The one body law, `body.BodyLaw` (all three settings; ▲ closes CCET2 §2.2's table, §2).**
- b ∈ (0, 1)⁸ per seat in A (both seats; his seat with detached copies, `body_grad = self`), her seat only in B and C. fp32, TF32 off.
- 𝒮_Δ(b; x, γ) is the exact zero-order-hold step under intake ι(x) and load ℓ(x, γ); MLP_ι: 260 → 128 GELU → 8; MLP_ℓ: 261 → 128 GELU → 8 (reads γ); Λ maps to [r_lo, r_b] = [1/172,800, 1] s⁻¹ (engineering; a speed bound, not a permanence-floor level). **The rates read the input and the gap flag only, never b, d̂, θ, T_a, a read, a share, a key or W_d** (X2 I23).
- ▲ **Folded frame (one composition, every family):** Δt^b_t = Δt_t on an ordinary frame. On the first real frame after a gap the law is applied twice and composed into **one affine pair**: first the absence at the absent frame x_∅ (ĝ = (0, 0) on both halves), γ = 1, for Δ^∅_t = κ_u(Δ_t)·(1 − 𝟙^held_u); then the real frame at γ = 0 for 0.1 s. 𝟙^held_u is read through one accessor, `rows.body_held(u)` (1 when the operator's absence flow holds the body, 0 when it moves it); κ_u is the absence clock row (raw, warped or stopped). **The real frame is never read with the gap flag**, and the anticipated state and the lack read the real frame's load ℓ(·, 0) (now also in A's display).
- Birth: b ← b*(x_∅, 1), the balance at the absent frame; no gradient across a birth; no reset at a new partner.
- θ = ξ_max σ(θ̃), ξ_max = 0.9, initialised at 0.45. ▲ **T_a = 60 s · σ(T̃_a), initialised at ≈ 10 s in every family** (`logit(10/60)`).
- ▲ **One backward temperature, β_r = 10, for every dead zone of the lack:** the revival tail of Ψ in A (ET2 §2.3), and the linear ramp of d̂ in B and C, whose backward is σ(β_r z). The forward is exact everywhere (parenthesised straight-through). A's outer incentive ramp keeps β_s = 20: it is A's record pricing, not part of the body law.

**The one need port, `need.port` (B and C; ▲ §3).**
- d̂_t = [θ − b_t ⊙ e^{−T_a ⊙ ℓ(ĝ_t, 0)}]₊ ∈ [0, 0.9)⁸: her anticipated lack per variable, exactly +0.0 at or above the level.
- The key: nrm(base + W_d d̂), with **W_d d̂ computed as its own product and added** to the separately computed base (B: base = W_k h_t, one key; C: base = Θ_Q[c^r_t; e_h], one key per read window h = 1…7, W_{d,h}).
- ▲ **Initialisation W_d entries 𝒩(0, 1/(8·d_q)):** 1/256 in B (d_q = 32), 1/512 in C (d_q = 64). The worst-case ‖W_d d̂‖ at birth is then ≈ 0.9 in both (my numpy check: 0.89 and 0.90 mean over 2,000 draws at d̂ = 0.9 everywhere; ET3's and ET5's 𝒩(0, 1/8) gave 7.2 and 5.1, CCET2's finding).

**A only.** ET2's where-list holds: seats, inputs (65 features and validity per seat per 100-ms frame), the ring of 600 records with the share σ_i as its own field, g_i = [ĝ°_i − (1 − ϑ)⊙[σ_i; 0]; ĝ•_i], the zero-safe Ψ (Keramati and Gutkin's n = 4, m = 2; innate form, not an operator row), ω, τ_c, H = 4 heads with d_k = 32, β_j ≥ 0 initialised at 1, Π, VIB, D_θ, the act head reading only sg(c) and sg(c^tw). ϑ is ϑ_N's level read from the operator row; no level is chosen here.

**B only.** ET5's where-list holds: the 256 joint voice-activity classes over four bins per person over 2 s, h ∈ ℝ¹²⁸, U_r normalised by its exact largest singular value (▲ its gradient as in §5), M ∈ ℝ^{32×50} with the clip centred on the cell's own relaxation target M̄₀ (ρ_P = 8, M₀ inside radius ρ₀ = 4), the write of moment s = t − 21. **Only the read uses q_t; the projection, the write, the keep flag and the ring use k_t.**

**C only.** ET3's where-list holds: the store of N = 4,096 items, R = 16 replays per frame, tags ζ = nrm(W_ζ sg[z; b]), z_t = o°_{t−1}|_{d̂=0} (the need-free read, an efference copy, X2 I24), the gap sub-step `SecondBase.gap_substep` (map decay; replay within the operator's `gap_replay` budget; the store held). ▲ **The body is no longer stepped inside `gap_substep`:** the gap sub-step records the gap; the frame's write applies `BodyLaw.step`'s composed pair once (§2.3). Replay over the absence reads the pre-gap body, as before.

### In words

- **She carries eight unnamed slow numbers, her body.** What fills and drains them is learned from both people's faces and voices, read through her own body map. Each has a learned level above which it is "enough". It is one law, written once and coded once, and each of the three families trains its own copy of it on its own signal.
- **Where a number is short of its level, that lack can only change how she reads.** In A it biases which of the last minute's moments she recalls, by how much living each again would lower her need. In B it tilts which direction of this partner's timing memory she reads. In C it tilts how she reads the map that replay writes. In none of the three does the lack write, select what is written, set a rate or enter a loss. When nothing is short, every read is exactly the read with no body, whatever was short before.
- **B and C share one need port:** the lack adds a learned direction to an existing read key, as a separate product, so at satiation the key is the need-free key bit for bit.
- **New in EU2:** one class, one step, one gap composition, one backward temperature, one starting horizon and one learning-rate ladder for the body in all three families; the need port started small; a sham-need cell at equal state beside each port; A's display now shows the load the code computes.
- Nothing names a situation, a behaviour, a feeling, a need, a kind of moment or a timescale that matters.

---

**Read:** op-round-EU/00-brief.md (its Rules for a design, followed as written; the EU2 row); problem-core-operation.md (both decisions; the 2026-12-21 one last); brief.md at the repository root (there is no research/mechanism/brief.md); report.md's summary, the open list with its context notes (rounds ER, ES, ET in full) and Report 145; critic-CCET1.md, critic-CCET2.md and critic-CCET3.md (every section on ET1, ET2, ET3, ET5, the joins, the sets and the slots); ET2, ET3 and ET5 in full; ET1 (v10.5 + harness v19: v10.5-16's hosted table, the slot contract A.10, B.10). training/data/README.md and loader.py were not reopened (the shapes are v10's, as ET2, ET3, ET5 and CCET2 quote them). **No data was opened.** No web search was run: every primary source here was read and cited by the parents (Keramati and Gutkin 2014; Mattar and Daw 2018 by section and equation; the VAP sources through ES3); citations from memory say so.

**Private files** in /tmp/claude-0/EU2/ (none of this is evidence): `len.py` (CCEH1's script, unchanged), `eu2eq.md` (the nine blocks; counts above; byte-identity of 𝒮 and d̂ across settings), `chk.py` (record-level and drive-level reach at β_r = 10; the starting active share of the lack at T_a = 10 s and 30 s; W_d's worst-case starting norm; the tail-bias comparison), `price.py` (blocks and sets).

---

## 1. Every objection from the ET critics against ET2, ET3 and ET5, with its repair and where it sits

| # | Critic, item | Objection | Repair (in this file) | Where |
|---|---|---|---|---|
| 1 | CCET1 ET2-m1 | the tail's bias (up to 0.069 ω_v²) is "small" only against a lone variable; near the level, with another variable deeper in deficit, the backward is mostly tail (at u = 0.05 and another variable at 0.3: exact partial 2.8·10⁻³, tail 2.1·10⁻²) | **(a)** CCET1's label printed verbatim beside the body's results; **(b)** `allo.tail_share` printed **per deficit band** (u ∈ [0, 0.05), [0.05, 0.2), [0.2, 0.9)), and `allo.tail_dominance` (the share of deficit coordinate-frames where the tail's added term exceeds the exact partial), both read by nothing; **(c)** the one-sided tail is written as an engineering form, offered, not booked, never chosen by loss | §4.1 |
| 2 | CCET1 ET2-m2; CCET2 ET2-T1 | the reach that trains the body is the record's (a difference of two tails), not the drive's; the test reads only the drive | **the record-level reach bar:** `allo.surrogate_reach` asserts the record-level ratio at d = 0.15 (≥ 10⁻²; expected 0.032) and prints its 10⁻² point (0.218 at β_r = 10); **A2′**, a second alive bar on training streams: over satiated records with d ≤ 0.185, the median \|∂s_i/∂θ_v\| is at least 10⁻² of the unsatiated records' median; A2's band stays at the drive-level 0.185 | §4.2; §9.2 |
| 3 | CCET1 ET2-m3 | gap re-formation reads her code at x_∅ with the ring held; right only if the share field and rate caches are untouched | the share field σ and the record rate caches (k, ℓ per seat) added to `allo.gap_draw_reformed`'s bit-identity list | §4.5 |
| 4 | CCET2 ET2-T2 | Adam with ε = 10⁻¹² makes a small consistent tail gradient a full-rate walk of θ_v | `allo.theta_walk` (path length of θ̃_v per 1,000 steps against net displacement), printed beside A5, read by nothing | §4.5; §9.2 |
| 5 | CCET2 ET2-T3 | the λ_b re-run | kept a sensitivity beside the central figure (+0.98), now on the one ladder | §2.2; §11 |
| 6 | CCET2 ET2-T4 | `allo_chunk` pushes a ring record on every row; the reference absence row must push nothing | the absence row pushes no record, writes no share and leaves the caches (`slot.conform.absence_freezes_rings`, v10.6) | §4.5; §10 E-6 |
| 7 | CCET3 ET2 ruling 1 | a live change of ϑ_N reaches only moments written after it; the file does not say which form runs | **placement fact printed beside the ϑ_N row, verbatim:** "live, a change of ϑ_N's level reaches moments written after it; the last minute's records keep the level they were written under until they leave the ring". Recompute-on-change is engineering, offered, not adopted; neither is a level | §4.3; §13 |
| 8 | CCET3 ET2 ruling 4 | β_r and β_s are engineering, but can move where a learned level settles | **the β label**, extended to the family (β_r now also on the linear lack in B and C) | §4.4; §13 |
| 9 | CCET3 ET2 (other) | one law, three parameter copies | label wherever two or three of these settings share a set: "one law and three parameter copies: each family trains its own body on its own signal; no body is 'hers' in preference to another" | §2.4; §13 |
| 10 | CCET2 §2.2 (row: names) | `BodyLaw` / `BodyS`; `body.law_shared` / `nest.body_shared` | **one class `body.BodyLaw`, one test `body.law_shared`**; `nest.body_shared` retired (an alias raises) | §2 |
| 11 | CCET2 §2.2 (row: signature) | three signatures | **one primitive `coef(x, γ, Δ) → (A, B, ℓ)`**; `step` returns the composed pair; `apply(b, A, B) = A·b + B`; `run` the one runner | §2.1 |
| 12 | CCET2 §2.2 (row: gap composition); CCET1 ET3-m3; CCET3 J2 | ET2 composes, ET3 and ET5 apply in sequence; ET3's 10⁻⁶ relative tolerance is ill-posed near 0 | **one composition (`BodyLaw.step`) called by every family**, so `body.law_shared` is bit for bit on gap frames; C's `gap_substep` no longer steps the body; **found here:** a parallel scan is not bit-equal to a sequential runner, so the bit test uses the one runner and the scan is a tolerance-tested engineering form | §2.1; §2.3 |
| 13 | CCET2 §2.2 (row: `held`) | ET3's code dropped (1 − held) | `held` sits once, inside `BodyLaw.step`'s absence duration, read through `rows.body_held(u)` | §2.1 |
| 14 | CCET2 §2.2 (row: backward); CCET1 ET3-m2; CCET2 ET3-T3 | β_s = 20 on ET3's linear lack against β_r = 10 elsewhere | **β_r = 10 for every dead zone of the lack**; ET3's reach on the linear lack doubles (σ(−β_r d)) | §2.1 |
| 15 | CCET2 §2.2 (row: horizon) | ET3's argument assumed T_a = 30 s; ET2 and ET5 start at 10 s | **one initial horizon, ≈ 10 s**; ET3's "gradient from step 0" argument restated at 10 s | §2.2 |
| 16 | CCET2 §2.2 (row: optimiser); CCET2 ET3-T2 | three multipliers (×1, ×10, ×1) and ladders up to ×100 | **one ladder {×1, ×10}, base ×1 in every family, one measured re-run rule, no ×100** | §2.2 |
| 17 | CCET2 §2.2 (option) | `body.init_from = [P-ET2]` warm start | priced (0 hours saved, a run-order dependency, ET2's alive risk carried), offered, not chosen | §2.4 |
| 18 | CCET2 ET3-T1; CCET2 ET5-T3 | W_d's starting tilt about 8× (ET3) and 5.7× (ET5) larger than stated in the worst case | **𝒩(0, 1/(8·d_q))** in the one port; worst case ≈ 0.9 in both; the gradient-at-birth purpose kept (Adam's first steps are scale-free at ε = 10⁻¹²) | §3.2 |
| 19 | CCET1 ET3-m1 | two footings for the shared law (displayed composition 357 against compact 352) | **the compact form is bound: 744 / 823**; 749 / 828 printed once as ET3's transparency figure | count; (1·rp-𝒮) |
| 20 | CCET3 ET3 ruling 1 | the `ache.ages` placement with the repaired L-bχ and the new L-b | **recorded as a fact, both lesions booked in every set holding C, printed beside every C result, never adopted by Rule A or any loss**; the wording carried verbatim | §6.2; §13 |
| 21 | CCET3 ET3 ruling 2 | the R² probe needs a label | beside `rp.level_lack_r2`: "an R² of the body's selection logit on the lack is a fact about what selection learned on Seamless; it is not a reading of `ache.ages` and sets no level" | §6.3 |
| 22 | CCET3 ET3 (provenance) | Mattar and Daw cited with mixed page numbers | cited by section and equation number only: "Need term", Eq. 6; Eqs. 4–5 for EVB = Gain × Need | §6.4 |
| 23 | CCET1 ET5-m1 | J-vp-n's footing labels | printed as 619 / 666 / 749 (with the +1 tokenizer correction); cross-family comparison on R sym. (666 against C's 744) | count |
| 24 | CCET1 ET5-m2 | the gradient through the exact σ_max is undefined at a tie of the top two singular values | σ_max differentiated as u₁ᵀ(dŨ_r)v₁ with u₁, v₁ under stop-gradient, parenthesised so the forward is the exact `matrix_norm` value | §5.1 |
| 25 | CCET1 ET5-m3 | "logits bounded by 12 nats" bounds an L2 norm | wording: "each logit moves by at most 12 nats (8 at pull off); any logit difference by at most 17 (11.3)" | §5.1; where-list |
| 26 | CCET2 ET5-T1 | the fast path falls back on most blocks where the clip binds | `perf.block_profile` times the fast path at the gate's measured `vap.clip_share` per (pull, floor) cell; the cell with the highest share sets the booked footing for the whole run | §5.2 |
| 27 | CCET2 ET5-T2 | the fast path's norm check is a hard comparison | issued through `num.hard`, registered as value-neutral path selection (the fast path is exact either way); `vap.fast_path_exact` is its test | §5.2; §10 E-4 |
| 28 | CCET3 ET5 ruling 2 | `ache.ages` has no place in J-vp-n; label owed | beside B's `ache.ages` cell: "no place: no state of this life keeps how long a lack lasted, outside the body's present level; parameters trained jointly carry population structure, not this life's history" | §13 |
| 29 | CCET3 ET5 ruling 3 | O9-7 needs a meaning | beside O9-7: "what her need changes in what she expects of him; not an estimate of her effect on him; read by nothing" | §13 |
| 30 | CCET3 ET5 (other) | the absence-flow cell could be read as the projection moving | B.5 stance column prints "J-vp-n: both, for the body; only fades, for the projection" | §13 |
| 31 | CCET3 §3.1 ruling 3 (never-list) | L-b, the shared port, the V-N cells belong in the never-by-loss list | the never-list for [P-EU2] holds L-bχ, L-b, the V-N cells, **the new R-N sham cell**, `need.port`'s per-window or shared form, β_r, the ladder and every initialisation | §10 E-9 |
| 32 | CCET1 §7; CCET2 §6; CCET3 J2 (joins) | one need port as a v10.6 primitive; J-rp-hq·𝒮 on the composed step | **written**: `need.port` (§3), C on `BodyLaw.step` (§2.3, §6) | §3; §6 |
| 33 | CCET2 §1.4 items 5–8, 10, 12, 13 | v10.6 must host one body module, the gap hook, absence rows freezing rings, `inp.pad`, ET3's and ET5's host items, keyed VIB noise, the [P-ETn] rows | stated as the interface needed from v10.6 | §10 |

**Two catches of this file, beyond the critiques:** A's display showed the load with the gap flag where the code reads the real frame's load (row "A, −6", above); and a parallel scan cannot be held to bit equality against a sequential update, so "bit-exact" must name its runner (§2.3). One wording slip in ET5 is also corrected: the linear lack's surrogate slope at d = 3/β_r is σ(−3) = 0.047 absolute, which is **0.095 of its value at the level**, not 0.047 (§3.4).

---

## 2. One body law, bit-exact

### 2.1 The closure of CCET2 §2.2's table

| Item | ET2 / ET3 / ET5 as filed | **EU2: one value for all three settings** |
|---|---|---|
| Class and test | `BodyLaw` / `BodyS` / `BodyLaw`; `body.law_shared` / `nest.body_shared` | **`body.BodyLaw`; `body.law_shared`** (`nest.body_shared` retired) |
| Signature | `step(h, x, gap, Delta_clock, held, dt)` → pair / `step(b, x, γ, Δ)` → state / `S(b, x, gap=, dt=)` → state | **`coef(x, γ, Δ) → (A, B, ℓ)`; `step(x, gap, Δ_clock, held) → (A, B, ℓ)`; `apply(b, A, B)`; `run(b₀, A, B)`; `rest()`; `anticipated(b, ℓ)`; `lack(b, ℓ)`** |
| Gap composition | composed / sequential / sequential | **composed, in `step`, called by every family**; on a frame without a gap `step` returns the real frame's (a_f, b_f) exactly (a_f·1 = a_f; a_f·0 + b_f = b_f in IEEE arithmetic) |
| `held` | in the duration / missing in code / in the duration | **once, in `step`'s absence duration, through `rows.body_held(u)`** |
| Backward on the lack's dead zone | β_r = 10 (tail) / β_s = 20 (linear) / β_r = 10 (linear) | **β_r = 10 everywhere the lack has a dead zone**; A's incentive ramp β_s = 20 is A's pricing, outside the law |
| Initial horizon | ≈ 10 s / 30 s (argued) / ≈ 10 s | **≈ 10 s** (T̃_a = logit(10/60)) |
| Learning-rate ladder | ×1 → ×10 / ×10 → ×100 / ×1 → ×10 | **{×1, ×10}; base ×1 in every family; one rule** |
| Optimiser constants | ε = 10⁻¹² / 10⁻¹² / per group | **one `GroupSpec` for the body group: ε = 10⁻¹², wd 0 on θ̃, T̃_a (and A's ω̃, τ̃_c), v10's wd on MLP weights**; the port's W_d sits in the body group |
| Rates, absent frame, birth, levels, bounds, initial rates | as ET2 §4 | as ET2 §4 (rates log-uniform on 30 s – 1 h at birth, b* = ½) |

### 2.2 The ladder, the horizon and the gradient at birth
- **Ladder.** At the 20 % gate, if the body group's median update ratio is below 0.1 of the read's, the gate is re-run at ×10 and both are printed. The ratio is measured; the rule never reads loss. The ×100 rung of ET3 is withdrawn: at ε = 10⁻¹² it pins sigmoid-bounded rates at their bounds, which A3 would then report as a training artefact (CCET2). ET3's base ×10 becomes the ladder's second rung, reached only by the rule. Re-runs are sensitivities beside the central figure (§11).
- **Horizon at 10 s, restated for C (and B).** At birth b sits near b* = ½ with load time constants 1/(ι + ℓ) log-uniform on 30 s – 1 h, so ℓ = 1/(2τ). The anticipated level ½e^{−T_aℓ} falls below θ = 0.45 when τ < 47.5 s at T_a = 10 s: **about 10 % of variables** at the rest balance (33 % at 30 s; my arithmetic, not evidence). So the forward lack is non-zero less often at birth than ET3 argued. **The gradient at birth does not depend on that share:** every other variable sits at most 0.049 above its level at birth, where the backward σ(β_r(θ − b̂)) is at least σ(−0.49) = 0.38. The body's parameters therefore receive gradient through the port on every variable from step 0, through W_dᵀ∂L/∂q. W_d itself receives gradient only where d̂ ≠ 0 (its gradient is ∂L/∂q·d̂ᵀ, with d̂'s forward exact). `port.need_active_share` and `port.body_grad_share` are logged from step 0 and read by nothing.

### 2.3 Bit-exact: which runner
- **The law is bit-exact:** at equal parameters and inputs, every family's `coef` and `step` return identical (A, B, ℓ), on gap frames too, because there is one code path.
- **The trajectory is bit-exact under one runner.** `BodyLaw.run` performs b_t = A_t·b_{t−1} + B_t sequentially in fp32, with FMA contraction disabled. Its fast form, `run_fused`, is one kernel per chunk (Triton or CUDA) that does the same two operations in the same order, forward and reverse. It passes `body.run_fused_bit` against `run`. **A parallel (associative) scan is not bit-equal to a sequential recursion:** it re-associates products and sums. ET2's `lin_scan` with compensated add stays permitted as an engineering form, but it is held to |Δb| ≤ 10⁻⁶ + 10⁻⁶|b| over a chunk with ≥ 2 folded gaps (`body.scan_vs_run`, v10.6's O-3 tolerance form) and is never the runner in `body.law_shared`.
- **`body.law_shared`** (phase 0b, deterministic mode, v10.6's O-3): the three settings construct `body.BodyLaw` with copied parameters; on one synthetic chunk of 600 frames with ≥ 2 folded gaps, a birth, `held` ∈ {0, 1} and both clock forms, their (A, B, ℓ), b (under `run`), b̂ and d̂ are bit-identical, together with a same-draw control run.
- **C's gap order, re-stated:** `gap_substep` decays the map, replays within the budget (reading the pre-gap body, as filed) and holds the store; it no longer touches b. The first real frame's `write` applies `BodyLaw.step`'s composed pair once. The result equals ET3's sequential order in exact arithmetic and differs only in fp32 rounding on gap frames (`nest.eu2_on_et`, §10).

### 2.4 One law, three parameter copies
- **Label** (beside every result of a set holding two or three settings): "one law and three parameter copies: each family trains its own body on its own signal; no body is 'hers' in preference to another".
- **`body.copy_compare`** (validation only, read by nothing): on one validation stream, the three trained bodies' trajectories compared by linear CKA and by orthogonal Procrustes after per-variable standardisation, printed. Label: "agreement between copies is a reading, not a claim; no variable is matched to a variable of another copy by name".
- **`body.init_from = [P-EU2·allo] checkpoint`** (CCET2's option): offered, not chosen. It saves no hours (each copy is 0.3–1.0 data-centre GPU-h), adds a run-order dependency, and carries A's alive risk into B and C.

### 2.5 The module (code; ≤ 30 lines with `need.port`)

```python
class BodyLaw(nn.Module):                     # body.BodyLaw: one class for [P-EU2] allo / vpn / rp; one parameter copy per family
    n, r_lo, r_b, xi_max, beta_r = 8, 1/172_800, 1.0, 0.9, 10.                     # engineering; beta_r: every dead zone of the lack
    def __init__(s, d_x=260):                                                       # x = [g_own; g_other] per seat (R†∘R mean ⊙ m, m)
        s.MLPi, s.MLPl = MLP(d_x, 128, 8, act=GELU), MLP(d_x + 1, 128, 8, act=GELU) # intake iota(x); load l(x, gamma)
        s.th, s.ta = Parameter(zeros(8)), Parameter(full((8,), logit(10/60)))       # theta 0.45; T_a ≈ 10 s: one initial horizon
        s.register_buffer('x_abs', zeros(d_x))                                      # the absent frame: g = (0, 0) on both halves
    def Lam(s, v): return s.r_lo * (s.r_b / s.r_lo) ** sigmoid(v)
    def coef(s, x, gam, D):                                                         # (A, B, l) of S_D at (x, gamma); fp32, TF32 off
        i, l = s.Lam(s.MLPi(x)), s.Lam(s.MLPl(cat([x, gam], -1))); a = exp(-D * (i + l)); return a, (1 - a) * i / (i + l), l
    def step(s, x, gap, D_clock, held, dt=0.1):                                     # THE gap composition; gap, held [B,L,1]
        ag, bg, _ = s.coef(s.x_abs.expand_as(x), ones_like(gap), D_clock * (1 - held))   # absence at the absent frame, gamma = 1
        af, bf, l = s.coef(x, zeros_like(gap), dt)                                  # the real frame, gamma = 0
        ag, bg = where(gap > 0, ag, 1.), where(gap > 0, bg, 0.); return af * ag, af * bg + bf, l   # exact (af, bf) off gaps
    def apply(s, b, A, B): return A * b + B                                         # the one update; FMA contraction off
    def run(s, b0, A, B): return run_fused(b0, A, B)                                # one kernel, sequential, same two fp32 ops; = loop of apply
    def rest(s): _, bg, _ = s.coef(s.x_abs, ones(1), inf); return bg                # birth balance b*(x_abs, 1)
    theta = property(lambda s: s.xi_max * sigmoid(s.th)); T_a = property(lambda s: 60. * sigmoid(s.ta))
    def anticipated(s, b, l): return b * exp(-s.T_a * l)                            # b̂ under the real frame's load
    def lack(s, b, l): return ramp_st(s.theta - s.anticipated(b, l), s.beta_r)     # d̂: relu forward, sigmoid(beta_r z) backward, +0.0 when met

class NeedPort(nn.Module):                    # need.port: one primitive; vpn H_d = 1, d_q = 32; rp H_d = 7, d_q = 64
    def __init__(s, d_q, H_d, n=8): s.Wd = Parameter(randn(H_d, d_q, n) / sqrt(n * d_q))   # worst-case ||W_d d̂|| ≈ 0.9 at birth
    def key(s, base, dn, perm=None):                                                # base [B,H_d,d_q] pre-norm; dn [B,8]
        dn = dn if perm is None else dn[perm]                                       # sham cell: a fixed derangement of rows per chunk
        return F.normalize(base + einsum('hqv,bv->bhq', s.Wd, dn), dim=-1)          # own product, then added: == nrm(base) at dn = +0.0
def ramp_st(z, br): y = softplus(br * z) / br; return relu(z) + (y - y.detach())   # parenthesised straight-through: forward bit-equal
```

26 lines from `class BodyLaw` to `ramp_st`. A's revival tail T and its outer ramp stay A's (ET2 §9's `psi_st`, `ramp_st` at β_s = 20, its `T` at `BodyLaw.beta_r`), so A's tail and B's and C's linear lack read one constant.

---

## 3. One need port on two memories

### 3.1 What the port is
`need.port` takes a pre-norm base key (B: W_k h_t; C: Θ_Q[c^r_t; e_h] for each of the seven read windows), the body's lack d̂_t from `BodyLaw.lack` at the real frame's load, and returns nrm(base + W_d d̂). The base is computed as its own tensor; W_d d̂ is its own product; the sum is never fused (`port.split_product`). One test suite serves both hosts. Each host keeps its own certificate that nothing carried reads the port's output: `vpn.ctx_read_free` on B's host, `rp.ctx_read_free` on v10's map host (value tests, not tangent traces).

**Per window or shared.** C keeps ET3's per-window port (H_d = 7), decided by ET3's argument (a lack that bears on the next two seconds need not bear on the next half minute in the same direction). B has one read key, so H_d = 1. The shared-port form of C (W_{d,h} ≡ W_d) stays a nested special case, counted at 744 / 823 with the per-window form (the display changes one subscript, ±0 net here), not booked.

### 3.2 Initialisation, corrected
W_d entries are 𝒩(0, 1/(n·d_q)) with n = 8 variables, so E‖W_d d̂‖² = ‖d̂‖²/8 and the worst case (every variable lacking 0.9) gives ‖W_d d̂‖ ≈ 0.9, as ET3 meant. Against C's pre-norm query of norm ≈ 8 the worst-case tilt at birth is a rotation of about 6°, not about 40° (CCET2's figure for 𝒩(0, 1/8)); in B it is printed against the realised ‖W_k h‖. **The gradient-at-birth purpose is kept:** with Adam at ε = 10⁻¹² the first steps of W_d and the body are full-rate whatever W_d's scale (CCET2). `port.init_norm` prints the realised worst-case and median ‖W_d d̂‖ at birth per host.

### 3.3 Four statements that hold for the whole family (fixed other parameters; acts off in B and C; A with or without acts at a fixed input stream)
Write ν for the body's and the need's parameters (MLP_ι, MLP_ℓ, θ̃, T̃_a and, in B and C, W_d; in A also ω̃, τ̃_c, β̃).
- **U1, the body in the box.** b ∈ (0, 1)⁸ for any durations and rates; 𝒮_Δ ∘ 𝒮_{Δ′} = 𝒮_{Δ+Δ′} at equal (x, γ); the folded frame is the composition of two affine maps; one frame moves each variable by at most 18.1 % of its distance to balance. *Proof:* ES2 §2.2 (convex combination; exponents add); the 18.1 % is 1 − e^{−0.2}, with r_b = 1 s⁻¹ and 0.1 s.
- **U2, satiation exact with history.** At any frame where her lack is +0.0 on every variable, her need-bearing read equals the need-free read bit for bit, whatever came before: A's P1 (every s = +0.0, the read equals the β = 0 read); B's N2 (q_t = k_t); C's Proposition 3 per window. *Proof:* the parents', with `ramp_st` returning +0.0 and the port's separate product (W_d·(+0.0) = ±0.0 added to a finite base).
- **U3, writes are need-blind.** For every value of the parameters other than ν and every given input stream, no carried state reads the need or the need-bearing read. A: the rates read x and γ; the ring stores lived readings and shares; nothing carried reads s, Ψ, T or o. B: N1 (h, M, the ring, π, k, the keep flags and write weights are ν-free). C: Proposition 2 (the store, u, χ, M and b are ν-free), with (P-ctx) proved on the map host. *Input-stream clause:* with her acts on (A), or live wherever something rendered is formed from a need-bearing read, the need reaches later inputs through lived frames; that is the realised route (ϑ_N's class in A), not a parameter path, and U3 does not cover it.
- **U4, the need selects; it does not invent.** A: a record's need bias is at most β_jΨ(b̂), and a moment whose full step lowers no deficit is worth exactly 0 (P2, P7). B: ‖q_t − k_t‖ ≤ min(2, 2‖W_d‖₂‖d̂_t‖/‖W_k h_t‖), the memory term moves by at most (‖M̄₀‖_F + ρ_P)·that, and at an empty memory the need has no effect (N3). C: ‖W_{d,h}d̂‖ < 0.9·√8·max_h‖W_{d,h}‖₂, and the read stays M times a unit vector (Proposition 4).

**What U3 is not** (label carried from ET5 and ET3): invariance in ν at fixed other parameters, not independence of what training teaches. B's W_k serves both keys; C's selection may learn a function of the body's level that tracks the lack. `vpn.wk_share` and `rp.level_lack_r2` print these, read by nothing.

### 3.4 The surrogate's reach on a linear lack (B and C)
The backward of d̂ to θ_v at a variable d above its level is σ(−β_r d) against σ(0) = ½ at the level: **0.76, 0.36 and 0.095 of the level value at d = 0.05, 0.15 and 0.3**, with its 10⁻² point at d ≈ 0.53 (beyond the reachable range for most levels). It reads no other variable, because the lack is per coordinate. `port.surrogate_reach` asserts ≥ 10⁻² of the level value at d = 0.3, bit-identical whatever the other seven variables are. (ET5's "0.047 of its value at the level" was σ(−3) itself; the ratio is 0.095.)

### 3.5 Equal-state cells, one per port, booked
| Cell | Setting | Carried state per stream | What it isolates |
|---|---|---|---|
| **V-N: sham need** (ET5's) | B | 3,521 numbers, as J-vp-n | d̂ taken from another stream of the batch by a fixed derangement of rows per chunk (`perm` in `need.port`); body, port and training unchanged; only the pairing of her need with her own stream is broken |
| V-N: J-vp at equal parameters (ET5's) | B | ≈ 3,585 (h widened to ≈ 200) | whether the body's parameters, spent on the recurrence, do as well |
| **R-N: sham need (new)** | C | equal to C's, exactly (store, z ring, M, b) | as V-N, on replay's map read, per window; with U3 the write trajectories of the join and the sham are bit-identical at equal parameters, so the cell is equal-state by construction, not only by size |
| need-free twin, ES5 main at equal state, L-bχ, L-b (ET3's) | C | as filed | the need; body and need; the body's direct paths into selection; every path from the body into writes |
| need-free twin (β ≡ 0) (ET2's) | A | equal | the need (A's twin body is untrained: label) |
| A's sham body (s formed from another row's b̂) | A | equal | offered, not booked; priced at phase 0a's measured gate-cell time |

**Admission (pre-registered; evaluation only; per vendor; no operator row is chosen by it):** B as ET5 §2.3. **C under the same rule**, with R-N in place of V-N: (a) the join's held-out L_pred (2–30 s, both persons) beats R-N by more than the seed spread on lives of at least 4 interactions; (b) it is within one seed SD of, or better than, ES5 main at equal state; (c) the alive conditions hold. If (a) fails, "no need-keyed gain at equal state on replay's map" is printed. R-N is a gate cell in `requires_cells`, never a row level, never adopted by Rule A.

---

## 4. Setting A: J-allo-a frozen

### 4.1 The tail-bias finding, answered
- **Label, printed beside every A result (CCET1's wording):** "near the level the backward is dominated by a per-variable quadratic tail; P4's cross-variable structure governs learning only where the exact partial exceeds the tail's bias".
- **Prints, read by nothing:** `allo.tail_share` per deficit band (u ∈ [0, 0.05), [0.05, 0.2), [0.2, 0.9)); `allo.tail_dominance`, the share of deficit coordinate-frames where 2ω_v²(sp_{β_r}(u)σ(β_r u) − u) exceeds 2ω_v⁴u³/Ψ. Expected (my arithmetic, not evidence): dominance on most coordinates with u ≲ 0.1 whenever another variable is deeper than 0.3; none beyond u ≈ 0.71, where the added term falls below 10⁻³ω_v².
- **The one-sided tail, written and offered, not booked:** T_v = ω_v²(sp_{β_r}(min(θ_v − b̂_v, 0))² − sp_{β_r}(0)²). It adds nothing on deficits (the backward there is the exact L⁴ partial) and keeps P8, at the price of a backward jump of 0.069ω_v² at the level. It is engineering, chosen only by argument and never by loss; the gate-scale surrogate check (ET2 §8, item 8) would print it on A1/A2 and `allo.tail_share` only if an operator set books it.
- **Why the two-sided tail stays frozen:** it is continuous at the level, so learning sees no jump where most satiated variables sit, and its bias vanishes like u e^{−β_r u}. The finding changes what may be claimed (the label), not the form.

### 4.2 The record-level reach bar
At a satiated record the loss reaches θ_v through s_i = ramp(Ψ(b̂) − Ψ(𝒮_{τ_c}(b̂; record))), a difference of two tail slopes, halved by the outer ramp's σ(0) = ½. Against an unsatiated record with the same step, the ratio is ½[σ(−β_r d)² + β_r sp_{β_r}(−d)σ(1 − σ)] (CCET1's form), which at β_r = 10 is **0.21 at the level, 0.067 at d = 0.10, 0.032 at d = 0.15, 0.018 at d = 0.185, and 10⁻² at d ≈ 0.218** (my arithmetic; it reproduces CCET1's 0.21 and ≈ 0.03). So:
- **`allo.surrogate_reach`** (0b, synthetic) gains a record-level part: at d = 0.15 the record-level ratio is ≥ 10⁻² (expected 0.032); its 10⁻² point is printed;
- **A2′** (alive, per variable, on training streams, CCET2's bar): over satiated records with d ≤ 0.185, the median |∂s_i/∂θ_v| is ≥ 10⁻² of the unsatiated records' median. If it fails: "record-level reach below bar"; no action, no re-run;
- **A2 keeps the drive-level band 0.185**, the more conservative of the two.

### 4.3 ϑ_N: the placement fact
The share σ_i is stored as its own ring field, and g_i is formed from (ĝ_i, σ_i, ϑ) when the caches are computed: at the write live, at each re-encoding in training. **Placement fact, printed beside the ϑ_N row:** "live, a change of ϑ_N's level reaches moments written after it; the last minute's records keep the level they were written under until they leave the ring". A form that recomputes the ring's caches on a change of the row is engineering, offered and not adopted. Neither is a level, and no level of ϑ_N is chosen. The two-channel label stays: "at ϑ_N below 1, both what she recalls of a moment she produced and how much her need draws her back to it exclude the part her need put into the act".

### 4.4 The β label (family-wide)
"β_r and β_s shape how the body learns its levels (the tail's reach, a bias of at most 0.069 ω_v² near each level, and, in B and C, how far above its level a variable still learns through the read port), never whether a variable is satiable or what any moment is worth; they are never moved by loss, by where levels settle, or by the alive report."

### 4.5 Code-level items carried into the frozen form
- `allo.gap_draw_reformed`'s bit-identity list now includes the share field σ and the record rate caches (CCET1 ET2-m3).
- The reference absence row pushes no ring record, writes no share and leaves every cache (`slot.conform.absence_freezes_rings`); ET2's folded form then passes `gap_fold` without a slot offset (CCET2 ET2-T4).
- `allo.theta_walk` printed beside A5 (CCET2 ET2-T2).
- The body runs on `BodyLaw.run` (or ET2's `lin_scan` as the tolerance-tested engineering form, §2.3); the anticipated state reads the real frame's load (the display seam).

**Frozen table** (ET2 §6's, with EU2's changes marked ▲; changing any entry makes a new configuration, printed apart, never pooled):

| Group | Frozen content |
|---|---|
| Lines | the three displays above, ▲ 462 / 541 (ET2's function, display seam closed); the act path the harness's |
| Body | ▲ `body.BodyLaw` (§2) with A's ω, τ_c, Ψ (n = 4, m = 2) |
| Backward | zero-safe Ψ; the tail T at ▲ `BodyLaw.beta_r` = 10; the outer ramp at β_s = 20; parenthesised; P8 |
| Storage | ring W = 600 records of (ĝ, σ, birth, alive) + caches; window buffer L_b = 3,000 in training; ▲ absence rows freeze the ring |
| Optimiser | ▲ the body `GroupSpec` (×1, ε = 10⁻¹²) on the one ladder {×1, ×10} |
| Init | β_j = 1; θ = 0.45; T_a ≈ 10 s; τ_c ≈ 1 s; ω = 1; rates as ET2 §4 |
| Acts | EN3's head; twin at the same ε; draw re-formed after gaps (▲ σ and caches in its bit list); two R calls per acts frame; two-pass or loop by measured time |
| Guards and tests | ET2 §10's 0b group; ▲ `body.law_shared`, `body.run_fused_bit`, `body.scan_vs_run`, record-level `allo.surrogate_reach`, `allo.tail_dominance` |
| Arms (Rule A, gate scale only) | `incentive` ∈ {`full_step` (main), `intake`, `linear`, `untied`}; none is a level |
| Not frozen (the operator's) | every operator row, ϑ_N's level among them; the set the block joins |

---

## 5. Setting B: J-vp-n final

### 5.1 Numerics
- **σ_max's gradient (CCET1 ET5-m2).** s = σ_max(Ũ_r) from `matrix_norm(ord=2)` in the forward; the backward is that of u₁ᵀŨ_r v₁ with (u₁, v₁) the top singular pair under stop-gradient, written s + (u₁ᵀŨ_rv₁ − sg(u₁ᵀŨ_rv₁)) so the forward value is the exact norm. At a tie of the top two singular values the estimator picks one pair, as spectral normalisation's does (from memory: Miyato et al. 2018). `vap.sigma_exact` is unchanged; `vap.sigma_grad_finite` is added.
- **Wording (CCET1 ET5-m3):** "‖U_rᵀMᵀk‖₂ ≤ ‖M‖_F: each logit moves by at most 12 nats at pull on (8 at pull off); any difference of two logits, which is what moves the softmax, by at most 17 (11.3)."

### 5.2 Price-side items
- **Fast path at the measured clip share (CCET2 ET5-T1):** `perf.block_profile` times the three M-scan variants at the gate's measured `vap.clip_share` for each (pull, floor) cell drawn; the cell with the highest share sets the booked footing for the whole run.
- **The fast path's norm check (CCET2 ET5-T2)** is issued through `num.hard` and registered as value-neutral path selection: both paths give the same values (`vap.fast_path_exact`), so value coverage and tangent coverage are unaffected, and `num.hard_registered` passes.

### 5.3 What B is (unchanged in substance)
J-vp is the twin (W_d ≡ 0, bit for bit, `nest.vp_in_vpn`); her body is `body.BodyLaw` on her seat; the lack keys one read key through `need.port` (H_d = 1, d_q = 32, ▲ init 1/256); N1–N3 are U3, U2 and U4 above. The body learns only through the port (L_VAP gives it no gradient). W_k stays shared between the write key and the read key (ET5's open question). A separate read projection is offered as a parametrisation at 0 display tokens, not booked; `vpn.wk_share` prints what the read takes from W_k.

---

## 6. Setting C: replay's need join on the composed step

### 6.1 What changes against ET3
The compact display is bound (744 / 823). The body is `body.BodyLaw` with one composed step applied in the frame's write (§2.3), so `body.law_shared` is bit for bit and `held` acts. β_r = 10 replaces β_s = 20 on the lack (reach doubled: σ(−10d) against σ(−20d)); T_a starts at ≈ 10 s; the body group is ×1 on the one ladder; W_{d,h} starts at 1/512; R-N is booked. Everything else is ET3's: the narrowed premise (P-ctx) proved on `map_step` as filed, under the binding that `W.read` returns the need-free read, so `kb` is need-free; Propositions 2, 2′, 3, 4, 5; the iterator margin by pad frames; the profile plan PF1–PF6; the lesion ladder.

### 6.2 `ache.ages`: recorded as a fact, both lesions booked, never chosen
**Placement fact (CCET3's ruling 7 wording, as ET3 amended it, verbatim):** "in the join, how long her body has stayed at a level (not its lack, which reads θ) changes which moments are replayed and so her map; this is where such a structure would be learned; it is not a row, and no level of `ache.ages` is set; L-bχ removes its direct path (both tags in the selection), L-b removes every path; both are booked, printed beside every join result, and never adopted by Rule A."
- **L-bχ (repaired)** and **L-b** are gate cells in `requires_cells` for every set holding C. They are in the never-by-loss list, beside R-N.
- A loss-chosen removal or retention of the body in the selection would be a loss-chosen answer at an operator switch's place. So no cell of the ladder is ever adopted, and a null between the join and L-b is printed "the body's level in selection did not pay on Seamless", never as a reading of `ache.ages`.
- In A and B this switch has no place (§13).

### 6.3 Labels carried
- **Level, not lack:** "writes read her body's level, never its lack; the selection may learn a function of the level that tracks the lack for the trained levels; Proposition 2 is invariance in the need's parameters, not independence of what selection learns."
- **Beside `rp.level_lack_r2`:** "an R² of the body's selection logit on the lack is a fact about what selection learned on Seamless; it is not a reading of `ache.ages` and sets no level."
- **Untied tilt:** "need tilts the read key in a learned direction per forecast window; nothing ties that direction to what fills her; 'hunger makes food cues salient' is learnable, not structural" (`rp.tilt_satisfier`, its prediction written before any run).

### 6.4 Provenance
Mattar and Daw (2018, Nature Neuroscience 21) are cited by section and equation only: their utility is EVB = Gain × Need (Methods, Eqs. 4–5), and Need is discounted expected future occupancy, estimated by the successor representation (Methods, "Need term", Eq. 6). It is not a homeostatic deficit. In C the learned tag congruence ζ_jᵀAζ_t is the occupancy-like term; the body's lack d̂ is another object under the same English word, and it acts only on the read.

---

## 7. Training data and objective

- **Data (all three settings):** the Seamless Interaction **train** split through training/data/loader.py: both people's 65 live channels per 100-ms window (`face_bs` 52, `head_deg` 3, `voice` 9 with f0 NaN where unvoiced, log(1 + `stt_word_emits`)), with validity, `face_present`, Δt, gap flags and the life's reset; voice from the one offline-cleaned stage; R's readings from the shared cache; lives of 4–40 chained interactions of one pair under the synthetic gap law (labelled "synthetic gap law: shape in Δt set by construction; only the carry is scored"). Seat 0 is "her". Turn labels are never inputs (B's ŷ comes from her own readings by the field's majority rule). Similar real dyadic data may enter through the same loader; none is booked. Validation and test splits only for gates, alive conditions, probes and evaluation.
- **Objective: v10's L_total, unchanged in every setting:** the masked Gaussian NLL of both people's observed features at seven windows (2–30 s); the VIB term; the K4 terms at (0.4, 0.2, 0.4), word clause at factor 1, (iii)'s two labelled forms. B adds its parent's L_VAP (the 256-way cross-entropy on the closed two-second futures). A with acts adds the act head's own command likelihood on sg(c). **Nothing else:** no loss on b, Ψ, T, s, ι, ℓ, θ, T_a, d̂ or W_d; T is a backward device, not a loss term; no reward, return or value; no term rewards intake, satiation or drive reduction; **no term rewards, scores or selects his expressions.**
- **Why this objective gives her state what the Principles ask.**
  - Principle 2: the innate part is form only (eight bounded variables, a two-rate exact step, a level, a horizon); what fills and drains them, the levels and horizons are fitted only because they help forecast both people.
  - Principle 6: every variable is satiable by construction (U2); the need keys reads and never writes, selects or scores (U3); once it is met its pull is exactly zero, so nothing is maximised. Social bonding is not named. Whether any variable comes to be fed mainly through the partner is reported (`allo.his_share`, "a share is not a name"), never selected.
  - Brief S0's need-conditioned attention: in all three settings the anticipated lack forms part of a query over memory (A: a per-record logit bias priced by the body's own law; B and C: a learned tilt of a read key).
  - Principle 3: his frames reach the body only through her body map R (`strong` live).
  - Principle 10: one forecasting objective trains every part; the file does not claim to derive the core.
- **What Seamless can and cannot train (labelled):** rates up to the five-minute window, satisfier and load maps of the joint moment, levels, horizons and the need's read directions, insofar as they help forecast people over 2–30 s. It cannot train real deprivation over hours or days. Every ϑ_N level with acts is a proxy (her seat is another person).

---

## 8. Parameters, state, cost per frame

| Setting | New parameters (body + port) | Total trained with v10's shared parts | State per stream | Forward MAC per frame (B = 1) |
|---|---|---|---|---|
| A | `BodyLaw` 69,024 (MLPs 69,008; θ̃, T̃_a 16) + ω̃, τ̃_c 16 + read 100,224 + β̃ 4 + Π 199,168 ≈ **0.37 M** | ≈ 0.67 M | b°, b• (16 fp32); ring 600 × (260 + 65) fp16 + caches ≈ 0.73 MB | ≈ 2.3–2.8 M (acts + 0.16 M twin read; gap frames + 0.3 M absence read) |
| B | `BodyLaw` 69,024 + W_d 256 = **69,280** over J-vp ≈ 0.83 M | ≈ 0.90 M | M 1,600 + h 128 + ring 1,785 + b 8 = 3,521 (+ code window 784) | ≈ 1.6–2.6 M |
| C | `BodyLaw` 69,024 + W_{d,·} 3,584 + W_ζ +128 over ES5's 189,432 ≈ **0.26 M** | ≈ 1.02–1.22 M | M 8,320 fp32; store ≈ 12.1 MB; z ring 0.55 MB; b 8 | ≈ 2.0 M (the composed step on gap frames ≈ 0.07 M) |

**Forward passes.** Each setting's forward pass is its parent's, at most 30 lines (ET2 §9; ET5 §7.1; ET3 §8), with these line changes:
- **A:** `W.body.step(...)` is `body.BodyLaw.step` (same signature order as §2.5); `h = lin_scan(...)` becomes `b = W.body.run(...)` (or `lin_scan` under `body.scan_vs_run`); `W.body.anticipated(b, l)` reads the real frame's load (as coded).
- **B:** the gap branch's `W.body.S(b, W.body.absent, ...)` is removed. The frame's `A, B, l = W.body.step(gh, inp.gap, dtg, cfg.held(inp.u)); b = W.body.apply(b, A, B)` carries the absence. `dn = W.body.lack(b, l)`; `q = W.port.key(kp[:, None], dn, perm)[:, 0]`.
- **C:** `gap_substep` keeps its map decay, replay and store hold, and drops the body line. `write` uses `A, B, l = self.body.step(H.ghat, wr.gap, wr.Delta_clock, rows.body_held(u)); b = self.body.apply(Z.b, A, B)`. `mread` uses `d = self.body.lack(Z.b, Z.l)` and `self.port.key(q, d, perm)` per window.

Every Python branch is on a run-level flag; per-stream choices are masks.

---

## 9. Training, baselines, alive conditions, ablation predictions

### 9.1 Recipe (the parents' hold; changes marked ▲)
B = 64, L = 600, state carried and detached between chunks, reset at a life's birth; AdamW on v10's schedule, lr from {3·10⁻⁴, 10⁻³} at the gate, cosine to 10 %, clip 1.0; fp32 with TF32 off for the body, the step, the drive, the tail and B's M scan; bf16 only in read matmuls, E and the decoder. Operator rows drawn as the harness draws them (absence flow ½ / ½ per life; the clock raw under the gap law; K4; ϑ_N per its row in A with acts; Principle 3 by the fidelity rule); cells a setting declares n.r. or n.s. are not drawn on it. ▲ Body group on the one ladder; ▲ W_d at 1/(8·d_q); ▲ T_a at 10 s; ▲ `body.law_shared` and the port's tests in phase 0b before any gate.

### 9.2 Alive conditions (per variable, pre-registered, printed, never decided; a failure is printed and counted, nothing is cut)
- **A:** ET2's A1–A6, with ▲ A2′ (§4.2), `allo.tail_share` per band, `allo.tail_dominance`, `allo.theta_walk`.
- **B:** ET5's A-need, A-body, A-port, and the J-vp bars.
- **C:** ET3's three, plus `port.need_active_share` and `port.body_grad_share` from step 0.
- **Family:** "alive k of 8" printed per setting beside every decisive comparison; `body.copy_compare` (§2.4), read by nothing.

### 9.3 Baselines and controls (same data, loss, rows, inputs; held-out multi-horizon NLL of both people; per cell, never pooled)
- **A:** the need-free twin (decisive); `incentive ∈ {intake, linear, untied}`; EN4's J-b1 at equal state; a free-latent control at equal n; n ∈ {4, 16}.
- **B:** the V-N block (sham need; J-vp at equal parameters); J-vp main (the twin); the no-memory corner; a VAP-style causal transformer with 20 s of context.
- **C:** ▲ R-N (sham need at equal state); the need-free twin (×2 body states); ES5 main at equal state; L-bχ; L-b; ES5's corners (age-0, uniform replay).
- **All:** the harness's GRU, Mamba-2, gated DeltaNet and matched SSMs at ≈ 1 M parameters.

### 9.4 Ablation predictions (Principle 5; written before any run; not evidence)
1. **Satiated frames carry no need effect in any setting** (U2, bit for bit): every gain of A, B or C over its twin sits on frames with some d̂ > 0.
2. **Sham need against the join (B and C):** if a gain is her own need's, the sham removes it. If the sham matches the join, the gain came from the port's extra parameters or from the body as a feature, and that is printed.
3. **B's gain grows with lived interactions** (U4: the need reads only what this partner wrote); C's gain grows with the store's fill.
4. **C against L-b:** a gain only after long stretches at one body level, if any (ET3's prediction 11), never read as `ache.ages`.
5. **A, the tail against ES2's surrogate:** with the tail, fewer variables fail A1 above 99 % and more satisfy A2 within reach (ET2's prediction 8); **A2′ passes on at least as many variables as A2** (the record-level reach is the longer).
6. **β_r = 10 on C's lack against ET3's 20 (diagnostic, not booked):** `port.surrogate_reach` doubles at every distance; A-body failures on C do not rise.
7. **Three copies:** if one variable structure is what forecasting asks of a body on Seamless, `body.copy_compare` shows high agreement between A's her-seat body and C's. If the read port alone shapes B's body, B's agrees least. Either result is a reading.

---

## 10. The interface needed from v10.6 (EU1 writes it in parallel)

Hosted as **[P-EU2]**, one slot with three settings: `need = allo` (O8), `need = vpn` (O9), `need = rp` (O11). It supersedes [P-ET2], [P-ET5]'s J-vp-n and [P-ET3]'s join under `nest.eu_on_et` and CCEU1's recount. If v10.6 words an item differently, [P-EU2] follows v10.6. Until an item exists, the configuration that needs it raises.

| # | Item | What [P-EU2] needs | Test |
|---|---|---|---|
| E-1 | **one body module** (CCET2 item 5) | `body.BodyLaw` as §2.5: `coef`, `step` (the one composition, `held` inside), `apply`, `run` / `run_fused`, `rest`, `anticipated`, `lack`; `beta_r = 10`; one instance per setting | `body.law_shared`, `body.run_fused_bit`, `body.scan_vs_run` |
| E-2 | **`need.port`** as one primitive (CCET1 §7; brief) | `NeedPort(d_q, H_d)` with init 1/(8·d_q), `key(base, dn, perm)`, the split product | `port.twin_bit`, `port.split_product`, `port.init_norm`, `port.surrogate_reach`, `port.sham_derangement` (no fixed points) |
| E-3 | **determinism and tolerances** (CCET2 O-3) | deterministic kernels in phase 0b; FMA contraction off in `run_fused`; the same-draw control run; the stated tolerance form \|Δ\| ≤ 10⁻⁶ + 10⁻⁶\|x\| | `body.law_shared` (bit), `body.scan_vs_run` (tolerance) |
| E-4 | **`num.hard` registry** (CCET2 O-4) | the ramps' relu forwards are smooth-with-kink, covered by value coverage; B's fast-path norm check registered as value-neutral path selection; input-only and schedule-only conditions exempt | `num.hard_registered`; `vap.fast_path_exact` |
| E-5 | value coverage (CCET1 ET1-S1) | a declared `max_delay` per setting (A: 600 frames, the ring; B: H + 1 = 21; C: the store's horizon, by its age histogram's 99th percentile, declared in phase 0a); taint by value or derivative; forced flips with every moving leaf typed | `guard.source_coverage` (both forms) |
| E-6 | **gap hook and absence rows** (CCET2 item 6) | `SecondBase.gap_substep(st, gap, Δ, Δt^clock, budget)` without a body step for C; absence rows freeze rings and FIFOs (A's ring; B's pending ring is invalidated as filed) | `slot.conform.gap_fold`; `slot.conform.absence_freezes_rings`; `rp.gap_real_frame_equal` |
| E-7 | `inp.pad` (CCET2 item 7) | the identity in every family of a set holding C | `iter.pad_identity`; `fair.same_inputs` hashes boundaries |
| E-8 | **ET3's host items** (CCET2 item 8) | `W.read` → the need-free read with `second = replay`; `after_read`; the L-bχ, L-b and **R-N** cells in `requires_cells` | `rp.ctx_read_free` (value form) |
| E-9 | **never-by-loss list** (CCET3 §3.1) | adds L-bχ, L-b, V-N, R-N, `need.port`'s H_d, β_r, β_s, the ladder and its rule, T_a's and W_d's initialisations, `run_fused` against `lin_scan`, the one-sided tail, recompute-on-change for ϑ_N | B.6 |
| E-10 | ET5's items (CCET2 item 10) | V-N in `requires_cells`; `sets.equal_state`; O9-7 with its label; `v2.phase_flagged_kept` | `sets.requires_cells`, `sets.equal_state` |
| E-11 | ET2's items (CCET2 item 12) | keyed VIB noise for the two-pass test; O8-5; the share field σ; `proj_R1`; `draw_batch`; `GroupSpec` | `allo.two_pass_equal` (three parts); `allo.gap_draw_reformed` (with σ and caches) |
| E-12 | optimiser groups | `lr_groups → {name: GroupSpec(lr_mult, eps, wd)}`; the one ladder {×1, ×10} and its rule in the engineering registry | `opt.groups_applied`; `opt.ladder_one` |
| E-13 | rows | `rows.body_held(u)` (one accessor for every setting); ϑ_N's slot of u read on A's ring-write and compose paths only | `rows.u` |
| E-14 | **hosted rows** (CCET2 item 13) | "[P-EU2] allo 462 / 541; vpn 619 / 666 / 749; rp 744 / 823 (compact; main 461 / 461); state rules 1 / 3 / 4"; κ̂ and memory rows (§11) | CCEU1 recounts |
| E-15 | **nests** | `nest.eu_on_et`: A at EU2's flags = ET2 bit for bit; B at W_d init 1/8 = ET5's J-vp-n bit for bit; C at ET3's flags (β 20, T_a init 30 s, W_d 1/8, ×10) = ET3 bit for bit off gap frames and at `held` = 0, within the E-3 tolerance on gap frames, and different at `held` = 1 by ET3's coding omission (labelled); `nest.vp_in_vpn`; `nest.allo_es2`; ES5 main at L-b ∧ W ≡ 0 | `nest.*` |
| E-16 | memory and κ | `mem.reserved` at device level, phase 0a, before each setting's first gate (and A's acts gate) | `mem.reserved`; `perf.block_profile` |

---

## 11. Price per card and memory

**Basis:** planning priors on CCEQ2's one κ footing as CCET2 re-booked them; arithmetic in price.py, not evidence. Data-centre = A100-80G-class GPU-h, net of phase 0b; home hours = data-centre × κ̂ per card; phase 0a's `perf.block_profile` replaces every figure. The body-law unification, the port, the corrected initialisations and the shorter display change no price; the one runner is a fused sequential kernel (one launch per chunk), priced at 0; R-N is new.

| Block | Data-centre, central | κ̂ 4090 / 3090 | **4090** | **3090** |
|---|---|---|---|---|
| **A lean** (`need = allo`) | 13.7 (10.2–18.6) | 1.67 / 2.15 | **22.9 h** | **29.5 h** |
| **A acts adder** (J-allo-a, per-frame loop) | 4.6 (3.3–6.5) | 1.29 / 1.67 | **5.9 h** | **7.7 h** |
| B base: J-vp with EQ6 in the set (filed footing) | 9.67 | 1.16 / 1.68 | 11.2 h | 16.2 h |
| **B: J-vp-n's V-N block** | 1.86 | 1.16 / 1.68 | **2.2 h** | **3.1 h** |
| B: J-vp-n main run (only under the admission rule) | + 3.11 | 1.16 / 1.68 | + 3.6 h | + 5.2 h |
| **C: J-rp-hq·𝒮 lean with R-N** | **40.8** (28.2–58.4; ET3's 39.6 + R-N 1.2) | 1.30 / 1.68 | **53.0 h** | **68.5 h** |
| phase 0b (all three, with `body.*` and `port.*`) | 0.05 + 0.30 + 0.15 + 0.05 | — | — | — |
| *Sensitivities beside, not in, the figures:* the ladder's ×10 re-run, A / B / C | 0.98 / ≈ 0.9 / ≈ 1.2 (one gate cell each) | as the block | 1.6 / 1.0 / 1.6 h | 2.1 / 1.5 / 2.0 h |

**The whole need family over a base that already holds EQ6** (A lean + acts, B's J-vp with its V-N block, C): **70.63 data-centre GPU-h; ≈ 95.2 h (4.0 days) on a 4090 and ≈ 125.0 h (5.2 days) on a 3090.**

**Sets** (prices only; none ranked, none chosen; the final training set is the operator's; base = CCET1's 184.10: anchor 146.9 + EN2 lean 20.75 + EQ6 lean 15.7 + cache 0.75):

| Set (not a ranking) | Data-centre | Home days at κ 1.3 / 1.6 / 2.0 |
|---|---|---|
| base + A lean + B (J-vp + V-N) (CCET1's H1) | 209.33 | 11.34 / 13.96 / 17.44 |
| the same + A's acts | 213.93 | 11.59 / 14.26 / 17.83 |
| base + C with R-N (CCET1's H3 + R-N) | 224.90 | 12.18 / 14.99 / 18.74 |
| base + the whole need family | 254.73 | 13.80 / 16.98 / 21.23 |

Labels for any set holding these blocks: "without the acts adder ϑ_N's site has no effect"; "on Seamless every act and draw is a proxy"; "one law and three parameter copies"; the ladder's re-runs are sensitivities (≈ +0.07 day each at κ 1.6).

**Memory on a 24-GB card** (B = 64; device-level `mem.reserved` replaces every row; rule ≥ 1.8 GiB headroom with a display): **A** chunk-batched ≥ 7.5 GiB headroom (per-frame acts loop ≥ 17; two-pass pass 2 ≥ 7.5); **B** ≥ 11.5 GiB; **C** ≈ 5.2–5.5 GiB, the thinnest, measured by PF6. The fused runner saves the scan's saved tensors (< 2 MB per chunk); R-N adds none (a permutation index).

---

## 12. Comparison with existing operations

| Operation | What the need family can represent or learn that it cannot | What it does that this family does not |
|---|---|---|
| **Attention** (softmax(QKᵀ/√d)V) | a per-key bias (A) or a key tilt (B, C) produced by a carried, bounded, satiable state, which vanishes **exactly**, with history, whenever every variable is at its learned level. In A the bias for key i is the drop of a convex drive under the state's **own** transition run on the key's content. A transformer could learn such a bias on its data; nothing would make it vanish exactly or keep it from writing | unbounded recall of any past token; no carried state at all |
| **State-space models (S4, Mamba)** | the body is a diagonal selective SSM with zero-order hold (A = −(ι + ℓ), Bx = ι) in a box, exact over any clocked gap; new is that its transition prices remembered inputs (A), and that its deficit may act on a read key only, never on what is written (B, C) | long first-order memory of content at many scales |
| **Linear attention, fast weights (DeltaNet, gated DeltaNet, TTT)** | B's and C's memories are delta-type writes; what is added is a read key tilted by a satiable lack that provably never enters the write (U3) | a write every frame; associative storage of arbitrary values |
| **Gated cells (LSTM, GRU)** | the body is a GRU-like convex update whose gate and candidate are exact in clocked time and read no state; the lack modulates reads only | free nonlinear per-frame content |
| **Memory networks (NTM, DNC)** | A's ring and C's store are recalled by content plus need, with need's effect zero at satiation; C's store is never read by the output, only replayed into a map | learned allocation and addressed writes |
| **Kalman fast weights** (v10's map) | no certainty is carried; the need reads, it never weighs evidence | certainty-weighted writes |
| **Conditioning layers** (FiLM, hypernetworks; from memory) | the need enters one read key or one logit bias only, cannot shift a mean or scale a feature (X3 D6), and is bit-identical to absent at satiation | arbitrary modulation of every layer |
| **Homeostatic RL** (Keramati and Gutkin 2014; Yoshida, Sprekeler and Gutkin 2025) | drive and drive reduction are theirs (A), but there is no reward, return, policy or discount; the drive values memories for a forecast, not actions | learning to act for internal reward |
| **Mattar and Daw 2018** | in C replay's priority has no gain and no homeostatic term; their Need is occupancy (§6.4) | planning by prioritised backups |

**Special cases (exact by flags):** A at β ≡ 0 is a one-minute causal attention plus a decoder; A at `incentive = intake` is ER1; A with ES2's surrogate is ES2. B at W_d ≡ 0 is J-vp; J-vp at pull off is ES3. C at W ≡ 0 is the need-free twin; at L-b ∧ W ≡ 0 it is ES5 main = ER4. **Within the family:** B and C are one construction (a need port on a read key) on two memories; A is a different use of the same body (pricing records), and no setting is a special case of another.

**Joins refused (each would need a fourth line or break a property):** A's record pricing on B's or C's memory (a second valued store beside a projection or a map); the need in B's projection (it would make the write need-dependent and break N1); any need-biased replay selection in C (its pull would outlive the need, stored in the map); one body trained by all three signals in one family (three state laws in one setting).

**Originality.** Within the record: the first time the three need-bearing families run one body law as one code object, with one gap composition, one backward constant and one ladder, and the first time both need ports carry an equal-state sham cell. The construction "a satiable lack tilts a read key as a separate product and provably never writes" is, as far as the primary sources the parents read show, not in the attention, SSM or replay literature.

---

## 13. Settings rows (the [P-EU2] column for v10.6's table; nothing decided; no default labelled as chosen)

(n.r. = not representable; n.s. = not separable. Every n.r. or n.s. cell is not drawn on its setting and is printed as such.)

| Switch or row | A (`need = allo`, J-allo-a) | B (`need = vpn`, J-vp-n) | C (`need = rp`, J-rp-hq·𝒮) |
|---|---|---|---|
| **No-place list** (`hostile.binds`, `bond.any`, `detach`, `letgo.operator`, L25, L27, `protest.valued`, `disclose.valued`, guests' templates) | no place (`rows.no_place`). Beside `bond.any`, as context: no variable is named; any of his channels may become a satisfier or a load by learning; `allo.his_share` reports it, read by nothing, with "a share is not a name; … no variable is reported as any need" | no place; the body's variables are unnamed and none is mapped onto these | no place |
| **`attn.feeds`** | no place; a mask on his half of the body's intake would be its site, not written | no place; same site, not written | no place; same site, not written |
| **ϑ_N** | **site: the share field σ of the record of the moment her act produced, live with the acts adder; two-channel label; placement fact: "live, a change of ϑ_N's level reaches moments written after it; the last minute's records keep the level they were written under until they leave the ring"**; argument exactly 0 when her seat was satiated at the act's frame and without acts; levels drawn per stream, never pooled; comonotone label; proxy on Seamless; "no effect" without the acts adder; **no level chosen** | no site (no acts; the need keys a read only) | no site (warning: setting it has no effect here) |
| **`ache.ages`** | no place (the drive reads the present and anticipated state; records carry no age) | **no place:** "no state of this life keeps how long a lack lasted, outside the body's present level; parameters trained jointly carry population structure, not this life's history" | **placement fact (§6.2, verbatim); L-bχ (repaired) and L-b booked, printed beside every join result, never adopted by Rule A or any loss; no level set** |
| **`own.time`: absence flow** {moves; only fades} | the body both, through `rows.body_held(u)` in the one composition; the ring held. Label: "after an absence her recall still holds the last minute before it, whatever the absence flow; only the body moves or fades" | **"J-vp-n: both, for the body; only fades, for the projection"** (the cell "moves" is drawn on B and reaches the body only) | both, through `gap_replay` drawn jointly with the flow (two cells n.r., not drawn); the body follows the same draw |
| `own.time`: absence clock | κ_u in the body's absence duration | κ_u in h's, M's and the body's decay | κ_u in the map's decay, replay's mass and the body |
| **`mourn.drains`, `drain_scope`, `partner_maps`** | full: every record dead, body not drained; his-only: (i) n.r., not drawn; (ii) `his_half_mask`, **offered, none chosen**, with both labels ("her halves still hold her own reactions to him …"; "her own body keeps whatever his frames filled in it …"); destinations independent of the pull; no reset at a new partner | M → M₀ inside the centred ball whatever the pull; his part n.r.; the body as A's forms, none chosen | M → M₀, store emptied; his rows masked; the join body (a) n.r. or (b) a his-half mask on its intake, **offered, none chosen** |
| **The permanence floor; the prior pull** (joint row) | do not reach the body or the ring; all cells give the same state (n.s.; not drawn) | r_min clamps M's rate; M̄₀ ∈ {M₀; 0}; every cell definable; the centred bound moves only this partner's content; "pull off is not 'no prior'"; the body not reached | r_min in the map's decay; `floor_reach` placement fact; (off, > 0) n.s.; the body not reached |
| **`omission.stings`** | n.r. | written by construction (n.s.); hers outside the switch; never pooled | n.s. (a residual on replay) |
| **`seek.forecast`**; L27's handle note | no place; "on" n.r.; routes O8-1 (realised, ER1-1's label), O8-2, O8-3, O8-4 (the share field, `own_cf`), O8-5 (the twin code), guarded; the drive-gradient fence with ΣT | O9-1 … O9-6 guarded; **O9-7 with its label: "what her need changes in what she expects of him; not an estimate of her effect on him; read by nothing"**; `guard.vpn_need_no_act` | RP1 … RP6 as O11-1 … O11-6, guarded; RP6 evaluation only; `guard.rp_need_no_act` |
| **The singular evening; `keep_singular`; keep criterion** | `reader_only`; levels n.s.; `keep_singular` n.r.; G5: "one moment is one record of at most 601 in a softmax, its logit shifted by need by at most β_jΨ(b̂); one frame moves each body variable by at most 18.1 % of its distance to balance" | ς multiplies the write; ς does not reach the body or the need; `keep_singular` n.r. | π_j as replay propensity and retention, never permanence; G5: "its size and her need change neither how often a moment is replayed nor how long it is kept" |
| **Erasing or overlaying; `cause_birth`, `write_depth`** | erase only; overlay n.r.; no place | erase only; "the centred bound is not an erasing setting" | erase in the map; earlier stored moments may be rewritten by replay; n.r. |
| **K4, readings, K4b; K9/Q36; `send_snippets`; habit exponents** | K4 at (0.4, 0.2, 0.4), word clause at factor 1, (iii)'s two forms; m from `k4_write` on both seats; the rest no place (Ψ's (4, 2) are innate form) | his half of ĝ carries `k4_write`; the rest no place | the body's ĝ reads masks at `k4_write`; the rest no place |
| **Principle 3** | `strong` live (`guard.allo_p3`); `complete` = `strong` for the state; `weak` booked beside, labelled | the door extended to b and d̂ | the door extended to b, d̂ and the per-window read |
| **D171** | nothing bounds mirroring; the body's bounds are its form | same | same |
| **The final training set** | the operator's; §11 prices only | same | same |
| **Engineering (never Rule A, never a level; the β label beside)** | r_lo, r_b, ξ_max, β_r = 10, β_s = 20, d_reach, A1–A6 and A2′ thresholds, the ladder and its rule, the runner, W = 600, L_b = 3,000, the two-pass choice, the one-sided tail (offered) | ρ_P, ρ₀, exact σ_max and its estimator, the fast-path margin, β_r, ξ_max, W_d's initialisation, the ladder | N, R, γ_u, β, β_r, ξ_max, W_{d,h}'s initialisation, H_d = 7, the margin, the ladder |
| **Rule-A arms (gate scale; held-out L_pred; cell by cell)** | `incentive` ∈ {`full_step` (main), `intake`, `linear`, `untied`} | λ_V ∈ {0.3, 1, 3}; lr | lr |
| **Gate cells in `requires_cells` (never row levels, never Rule A)** | — (the twin is a baseline) | V-N | L-bχ, L-b, **R-N** |

**Labels beside every set holding two or more settings:** "one law and three parameter copies: each family trains its own body on its own signal; no body is 'hers' in preference to another"; and the β label (§4.4).

---

## 14. Ingredients (cited to the X-files, through the parents) and what was left out

**Used:**
- The bounded two-rate body, log-space rates, birth at the absent balance, the absence clock and the elapsed-time step (EN4 → ER1 → ES2 → ET2; op-round-EA/X3 B7, X2 I25).
- The deficit only at read time, with the carried state never reading it (X2 I23); the efference copy of the need-free read (X2 I24).
- Need may key a read or bias a logit, never shift a mean (X3 D6); needs act through a memoryless overlay (X1 K1).
- One law for both seats, with him read through her own body map (X3 A8, A9; X1 R1).
- Records recomputed under the current encoder in training (X3 A7); multi-horizon forecasting of both people as the only objective (X1 T1; X3 D1).
- The replay map and store (ER4 → ES5 → ET3; X1 S8; X3 A3, B1, B11, D4); the turn-taking projection and its partner memory (ER2 → ES3 → ET5; X3 D1, D2; X2 I9, I31, I32).
- From the field: Keramati and Gutkin's drive and drive reduction (A); Mattar and Daw's Gain × Need, cited to keep their Need apart from a deficit (C); the VAP grid and majority rule (B, through ES3's primary sources); straight-through and surrogate-gradient estimators (from memory: Bengio, Léonard and Courville 2013; Neftci, Mostafa and Zenke 2019); exact spectral normalisation's estimator (from memory: Miyato et al. 2018).

**Left out, deliberately:**
- any reward, return, policy, value function or discount; any loss on the body, the drive, the tail or the lack;
- any named variable, physiological target or channel assigned to a variable; any partner index;
- record pricing by the body outside A; any need-biased selection or write; the need in B's projection;
- a single body shared across families in one run (each setting trains its copy);
- a parallel scan as the bit-exact runner;
- a quadratic backward on deficit coordinates (it would erase P4's structure from learning);
- ET3's ×100 rung;
- any decay of A's records by age; any reader of the direct effect.

---

## 15. What could reach Claude

Nothing. No body value, lack, port output, share, record, tilt, map value, item, tag, projection, memory entry, probe, alive report or label produces text or enters a prompt (Principle 4). How the body might change how Claude processes is not opened here. **No fixed text for Claude is proposed.** `send_snippets`, K9 and Q36 stay undecided.

---

## 16. Left open (recorded, nothing decided)

- **For CCEU1:** the counts (462 / 541; 619 / 666 / 749 with the tokenizer correction; 744 / 823); U1–U4 as family statements; whether the record-level ratio formula holds for records that move more than one variable; whether the one-sided tail should replace the two-sided one (offered, not booked).
- **For CCEU2:** whether `run_fused` (one launch per chunk, sequential) costs what the parallel scan cost on 600-frame chunks with 3,000-frame window recompute (priced at 0 here; `perf.block_profile` decides); R-N's price; whether C at ×1 passes its alive bars without the ladder's ×10 rung.
- **For CCEU3:** the β label's extension to B and C; R-N's place in the never-list; the placement fact for ϑ_N.
- **For EU1:** E-1 to E-16. Until they exist, [P-EU2]'s settings raise at configuration, and [P-ET2], [P-ET3] and [P-ET5] stay the hosted rows.
- **Unproven, as in the parents:** whether any satiable variable is learned on real streams; whether either port's gain survives its sham cell; whether the body's level in C's selection pays at all; whether Seamless's five-minute window is enough for the body's slow rates (rates slower than that are set by initialisation, labelled).

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
