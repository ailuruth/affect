# EK1: the map code base v6, frozen for coding

## Count and length, first

- **Count: three display lines and three assignments in every supported setting, write form and flag**, as in EJ1, EI1, EH1 and EG1. No setting gains a line. Twelve settings are supported, each its own three lines and none added to another: S, C (two write forms, store off or on), cause, vol, td-spread, td-C in two write forms, vol × td, cause × td, `second = coupling` (now **EJ2's three lines as written**, ten write groups), `second = chain` (EJ5's line (1), and **EJ5's line (2) as written** for the momentum arm), and, **new in v6, `key = inverse`** on S and C (EJ4's join, through **one shared body-map reading R**). `events = channels` (EJ3's join) runs on S's and C's lines unchanged: rows are added, no line is.
  - **Convention:** CCEB1's, as kept by CCEC1–CCEJ1 (a linear map followed by one named primitive is a projection; a stated MLP, a convolution, a cumulative sum, a histogram count, a ring buffer, a stated linear recurrence, a matrix exponential and a no-gradient ratio of decayed linear sums are primitives; a recurrence, or a selection that changes state, is an equation; one rule on a stacked state counts once). CCEJ1's rulings hold: `expm_fixed`, `inputs.clean` and EJ2's validity-weighted filter F_α are primitives; a reading R that is not a listed primitive **counts inside the line that reads it** (so `key = inverse` is counted with its line (3·i)).
  - **Two primitives are re-stated, none added by name:** `expm_fixed` is now one primitive in **increment form** (it returns F = e^{ΔtL} − I, EJ5's form), and every per-frame forget is applied as an increment with a **compensated add** (`comp_add`, Kahan–Dekker two-sum; no state of its own beyond a no-gradient carry, the same standing as the running normalisers' sums). Neither changes a line: each computes the same value the line displays (identities 26′ and 29).
- **Longer or shorter than EJ1.** Tokens on CCEH1's footing: CCEH1's len.py, copied unchanged to /tmp/claude-0/EK1/len.py, run over EJ1's, EJ2's, EJ4's and EJ5's display blocks and over this file's (the only comparable quantity is a ratio on one script).

  | Line set | EJ1 (parent) | EK1 | Change |
  |---|---|---|---|
  | S: (1S), (2S), (3) | 273 | 273 | **identical** |
  | C: (1C), (2C), (3) | 354 | 354 | **identical** |
  | cause, vol, td-spread, td-C | 298, 278, 257, 193 | 298, 278, 257, 193 | **identical** |
  | vol × td: (1·tA)–(3·tA) | 297 | 297 | **identical** (the per-row floor is a where-list baseline, CCEJ1 EJ1-S1) |
  | cause × td: (1·x)–(3·x) | 315 | 315 | **identical** |
  | coupling: (1·k)–(3·k) | 343 raw (337 label-normalised) | **366 raw (360 label-normalised = EJ2's own 360)** | **+6.7 % raw, +6.8 % label-normalised: longer**, because v6 hosts the owner's lines as written (CCEJ1 EJ1-m3) instead of v5's shortened per-row (mπ)⁻¹ form |
  | chain primary: (1·ch), (3) | 248 | 248 | **identical** |
  | chain with momentum: (1·ch), (2·ch), (3) | 318 raw | **321 raw** | **+0.9 %, longer** (EJ5's line (2) as written: both halves masked and centred, CCEJ1 EJ1-m3, CCEJ3 minor 3); the line itself 70 → 73 (+4 %) |
  | **`key = inverse` (new hosted setting)**: (1C), (2C), (3·i) / (1S), (2S), (3·i) | reserved | **500 (C) / 419 (S)** | +41 % against EH1-C (354), +53 % against EH1-S (273); EJ4's own join 491 / 410 label-normalised (+1.8 % / +2.2 %: the shared R carries the validity v and the normalised precision explicitly) |
  | `events = channels` on S or C | reserved | 273 / 354 | **identical** to S and C (rows, targets and a score term; no line) |
  | **All display blocks** | 2,614 (27 blocks) | **2,942 (28 blocks)** | **+12.5 %** with the new hosted setting; **+1.0 %** (2,640) on the blocks EJ1 displayed |

- **In short: three equations per setting. Every line this file owns is identical to EJ1's; the file got longer only where it now hosts the owners' lines as written (coupling +6.7 %, chain momentum +0.9 %) and where it hosts one new setting (`key = inverse`, counted inside its read).** Every other change is engineering (one exponential, compensated per-frame decays, the per-row floor, the double `where`, a compact fp64 backward, encodings, memory, timing) or a hosted where-list join.

---

## The three equations

**One code base, one step.** A setting chooses:
- the second state: `second = size | cert | cause | vol | spread | coupling | chain`;
- the target: `target = lived | td`;
- the rows: `rows = bins | discounts`, and `events = none | channels` (8 learned change marks per person as extra lived channels on S and C);
- for size and cert, the write form: `write_form = delta | slot`;
- the key: `key = encoder | posterior | regressor | inverse`.

**Writers** (per row; J per bin and step): store off, the two seats' pooled closing moments (J = 2); store on, plus 2R replayed records (J = 10); under `target = td`, each seat's previous moment t − 1 (J = 2, no ring); under `second = coupling`, one pooled dyadic writer per bin (rank 1; EK2's `writers = each` arm, C_max sequential rank-1 steps, behind the same interface).

### Setting S: size decides (EF1's lines, unchanged)

$$
\textbf{(1S) map}\qquad M_t \;=\; \underbrace{W_0+\gamma_t\odot(M_{t-1}-W_0-S_{t-1})+\alpha_t\odot S_{t-1}}_{\bar M_t}\;+\;\underbrace{\sum_{i}\operatorname{diag}\!\Big(\beta^i_t\odot m^i_t\odot\big[\,y^i_t-(\bar M_t\odot A^i_t)\,\mathbf 1_K\big]\Big)\,\hat A^i_t}_{U_t}
$$

$$
\textbf{(2S) elastic part}\qquad S_t \;=\; \operatorname{clip}\!\big(\sigma_t\odot S_{t-1}+U_t,\;-\tau,\;\tau\big)
$$

### Setting C: certainty decides (EG1's lines, unchanged)

$$
\textbf{(1C) map}\qquad M_t \;=\; \underbrace{W_0+\frac{\rho_t\odot\Lambda_{t-1}}{\underbrace{\rho_t\odot\Lambda_{t-1}+(1-\rho_t)\odot\Lambda_0}_{\bar\Lambda_t}}\odot(M_{t-1}-W_0)}_{\bar M_t}\;+\;\bar\Sigma_t\odot\Big[\mathbf A_t^{\top}\,\underbrace{\big(I_J+\Pi_t\,\mathbf A_t\,\mathrm{diag}(\bar\Sigma_t)\,\mathbf A_t^{\top}\big)^{-1}\Pi_t}_{G_t}\,\big(\mathbf y_t-\mathbf A_t\bar M_t\big)\Big]_{\text{row by row}}
$$

$$
\textbf{(2C) certainty}\qquad \Lambda_{t,j} \;=\; \bar\Lambda_{t,j}\;+\;\check{\mathbf a}_{t,j}^{\top}\,\big(I_J+\Pi_t\,\mathbf A_t\,\mathrm{diag}(\bar\Sigma^{(-j)}_t)\,\mathbf A_t^{\top}\big)^{-1}\Pi_t\,\check{\mathbf a}_{t,j}\qquad\text{(row by row; } \bar\Sigma^{(-j)}=\bar\Sigma \text{ with entry } j \text{ set to } 0\text{)}
$$

With `write_form = slot`, EF1's per-slot forms: Λ_t = Λ̄_t + Σ_i diag(π^i) Ǎ^i; M_t = M̄_t + Λ_t^{⊙−1} ⊙ Σ_i (diag(π^i) Ǎ^i) ⊙ (y^i 𝟏ᵀ − M̄_t).

### Line (3), the read (shared by S, C, chain, both write forms, both store settings, and `events = channels`)

$$
\textbf{(3) read}\qquad \big(\mu^r_t(\tau),\,\sigma^{2\,r}_t(\tau)\big) \;=\; \big(L\,G_\tau\,o^r_t,\ (L\,G_\tau)^{\odot2}\,v^r_t\big)\;\oplus\;D_\theta\Big(\mathrm{VIB}\big(\Pi[\,o^r_t;\ \varrho^r_t;\ M_t q^r_t;\ \bar\kappa^r_t;\ c^r_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big),\quad \underbrace{\big(o^r_t,\ v^r_t+o^{r\,\odot2}_t\big)=\textstyle\sum_{i\in\{0\}\cup\mathcal R^r_t}\operatorname{softmax}_i\big(s^r_{i,t}\big)\,\big(V^r_{i,t},\ V^{r\,\odot2}_{i,t}+\hat\Sigma^r_{i,t}\big)}_{\text{per block } b}
$$

### Hosted settings (each its own three lines; unchanged from EJ1 unless marked)

**`second = cause`** (EH2's lines as written):

$$
\textbf{(1·c) cause}\qquad \lambda^r_{i,h}\;=\;\log\operatorname{softmax}_j\!\Big(\lambda^r_{i,h-1,j}\;-\;\tfrac12\textstyle\sum_{p}O^r_{i,h,p}\big[\tilde\Lambda_{pj}\,(y^r_{i,h,p}-M_{pj})^2-\log\tilde\Lambda_{pj}\big]\Big),\qquad \lambda^r_{i,-1,j}=\log\!\big(\tilde n_j+\tfrac{\alpha_i}{K}\big)
$$

$$
\textbf{(2·c) write}\qquad \eta_t\;=\;\rho_t\odot\eta_{t-1}+(1-\rho_t)\odot\eta_0\;+\;\textstyle\sum_{r}\sum_{h}\sum_{i\in\mathcal C^r_{t,h}}\big(\pi^r_{i,h}\odot(\mathbf 1,\;y^r_{i,h})\big)\otimes e^{\lambda^r_{i,h}}
$$

$$
\textbf{(3·c) read}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=\Big(L G_\tau M_tq^r_t,\;(LG_\tau)^{\odot2}\big[(\tilde\Lambda_t^{\odot-1}+M_t^{\odot2})\,q^r_t-(M_tq^r_t)^{\odot2}\big]\Big)\oplus D_\theta\Big(\mathrm{VIB}\big(\Pi[M_tq^r_t;\,\tilde\Lambda_t^{\odot-1}q^r_t;\,M_t^{\odot2}q^r_t;\,c^r_t]\big),\kappa_t,\varphi(\tau)\Big),\quad q^r_t=e^{\lambda^r_{t,0}}\big|_{O=O_{\rm ctx}}
$$

**`second = vol`** (EG4's lines with the centre c_ℓ; EH5's module):

$$
\textbf{(1·v) content}\qquad M_t=\underbrace{W_0+e^{-\Delta t_t\,e^{A_{t-1}}\oslash 2S_0}\odot\big(M_{t-1}-W_0\big)}_{\bar M_t}\;+\;\sum_r \mathcal N_r\Big[\varsigma^r_t\odot\kappa\big(\underbrace{e^{\bar A_t+u^r_{i}}\odot\tau^r_{i}\odot\pi^r_t\odot K^r_t}_{X^r_t}\big)\Big]\odot\big(Y^r_t\mathbf 1^\top-\bar M_t\big)
$$

$$
\textbf{(2·v) changeability}\qquad A_t=\operatorname{floor}_{\mathcal A}\Big(\underbrace{A_0+e^{-\Delta t_t\,r_A}\odot(A_{t-1}-A_0)}_{\bar A_t}\;+\;\sum_r \mu^r_{i}\odot\kappa\big(X^r_t\big)^{\odot 2}\odot\Big[\big(\varsigma^r_t\odot Z^r_t\big)^{\odot2}-c_\ell\Big]\Big)
$$

$$
\textbf{(3·v) read}\qquad \big(\mu^r_t(\tau),\ \sigma^{2\,r}_t(\tau)\big)=\Big(L\,G_\tau\,M_tk^r_t,\ (L\,G_\tau)^{\odot2}\,(P^+_t+V_t)\,k^r_t\Big)\;\oplus\;D_\theta\Big(\mathrm{VIB}\big(\Pi[\,M_tk^r_t;\ P^+_tk^r_t;\ V_tk^r_t;\ M_tq^r_t;\ c^r_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big)
$$

**`target = td`, `rows = discounts`, `second = spread`** (EF6's lines; EH4's module):

$$
\textbf{(1·t) map}\qquad M_t=W_0+\rho_t\odot(M_{t-1}-W_0)+\textstyle\sum_{r}\big(a^r_{t-1}\,\hat e^{r\top}_{t-1}\big)\odot\Big(\big[(1-\gamma_t)\odot f^r_t+\gamma_t\odot\bar M_tk^r_t\big]\mathbf 1_K^{\top}-\bar M_t\Big)
$$

$$
\textbf{(2·t) spread}\qquad V_t=V_0+\rho_t\odot(V_{t-1}-V_0)+\textstyle\sum_{r}\big(a^r_{t-1}\,\hat e^{r\top}_{t-1}\big)\odot\Big(\big[\,\delta^r_t\odot\delta^r_t+\gamma_t\odot\gamma_t\odot\bar V_tk^r_t\,\big]\mathbf 1_K^{\top}-\bar V_t\Big),\qquad \delta^r_t=y^r_t-\bar M_tk^r_{t-1}
$$

$$
\textbf{(3·t) read}\qquad\big(\mu^r_t(\tau),\,\sigma^{2\,r}_t(\tau)\big)=\big(L\,A(\tau)\,M_tk^r_t,\ (L\odot L)\,B(\tau)\,V_tk^r_t\big)\;\oplus\;D_\theta\Big(\mathrm{VIB}\big(\Pi[\,M_tk^r_t;\ V_tk^r_t;\ M_tq^r_t;\ c^r_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big)
$$

**`target = td`, `rows = discounts`, `second = cert`, `write_form = slot`** (td-C):

$$
\textbf{(1·tC)}\qquad M_t=\bar M_t+\Lambda_t^{\odot-1}\odot\textstyle\sum_{r}\big(\pi^r_t\,\check k^{r\top}_{t-1}\big)\odot\Big(\big[(1-\gamma_t)\odot f^r_t+\gamma_t\odot\bar M_tk^r_t\big]\mathbf 1_K^{\top}-\bar M_t\Big)
\qquad\qquad
\textbf{(2·tC)}\qquad \Lambda_t=\bar\Lambda_t+\textstyle\sum_{r}\pi^r_t\,\check k^{r\top}_{t-1}
$$

$$
\textbf{(3·tC)}\qquad\big(\mu^r_t(\tau),\,\sigma^{2\,r}_t(\tau)\big)=\big(L\,A(\tau)\,M_tk^r_t,\ (L\odot L)\,B(\tau)\,\Lambda_t^{\odot-1}(k^r_t\odot k^r_t)\big)\;\oplus\;D_\theta\Big(\mathrm{VIB}\big(\Pi[\,M_tk^r_t;\ \Lambda_t^{\odot-1}(k^r_t\odot k^r_t);\ M_tq^r_t;\ c^r_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big)
$$

**td-C/delta** is (1C), (2C) and (3·tC) with the TD target, `td_evidence`'s π and the two seats' moments t − 1 as writers (unchanged; no block).

**`target = td`, `rows = discounts`, `second = vol`** (vol × td; lines unchanged; **the floor inside Z is now per row**, v6-1):

$$
\textbf{(1·tA)}\qquad M_t=\underbrace{W_0+e^{-\Delta t_t\,e^{A_{t-1}}\oslash 2S_0}\odot(M_{t-1}-W_0)}_{\bar M_t}+\textstyle\sum_{r}\mathcal N_r\big[\hat e^r_{t-1}\odot\varsigma^r_t\,\kappa\big(e^{\bar A_t+u^r_{t-1}}\Delta t_t\,\pi^r_t\big)\big]\odot\Big(\big[(1-\gamma_t)\odot f^r_t+\gamma_t\odot\bar M_tk^r_t\big]\mathbf 1_K^{\top}-\bar M_t\Big)
$$

$$
\textbf{(2·tA)}\qquad A_t=\operatorname{floor}_{\mathcal A}\Big(A_0+e^{-\Delta t_t r_A}\odot(A_{t-1}-A_0)+\textstyle\sum_r\mu^r_{t-1}\odot\kappa^{r\,\odot2}_t\odot\big(m^r_t\,\hat e^{r\top}_{t-1}\big)\odot\big[(\tilde\varsigma^r_t\odot Z^r_t)^{\odot2}-c_\ell\big]\Big)
$$

$$
\textbf{(3·tA)}\qquad\big(\mu^r_t(\tau),\,\sigma^{2\,r}_t(\tau)\big)=\big(L\,A(\tau)\,M_tk^r_t,\ (L\odot L)\,B(\tau)\,(V_t+P_t)(k^r_t\odot k^r_t)\big)\;\oplus\;D_\theta\Big(\mathrm{VIB}\big(\Pi[\,M_tk^r_t;\ (V_t+P_t)(k^r_t\odot k^r_t);\ M_tq^r_t;\ c^r_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big)
$$

**`second = cause`, `target = td`, `rows = discounts`, `key = posterior`** (cause × td = EH3):

$$
\textbf{(1·x) cause}\qquad a\big(y,O;\varpi\big)\;=\;\operatorname{softmax}_j\!\Big(\log\varpi_j\;-\;\tfrac12\textstyle\sum_{p}O_p\big[\tilde\Lambda_{pj}\,(y_p-\bar M_{pj})^2-\log\tilde\Lambda_{pj}\big]\Big)
$$

$$
\textbf{(2·x) write}\qquad \eta_t\;=\;\rho_t\odot\eta_{t-1}+(1-\rho_t)\odot\eta_0\;+\;\textstyle\sum_{r}\big(\pi^r_t\odot(\mathbf 1,\;y^r_t)\big)\otimes a\big(y^r_t,\,O^r_t;\,\tilde n+\alpha^r_{t-1}/K\big),\qquad y^r_t=\big[(1-\gamma_t)\odot f^r_t+\gamma_t\odot\bar M_t\,\bar q^r_t\,;\ \tilde x^r_{t-1}\big]
$$

$$
\textbf{(3·x) read}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=\Big(L\,A(\tau)\,M_tq^r_t,\;(L\odot L)\,B(\tau)\,\tilde\Lambda_t^{\odot-1}q^r_t+\textstyle\sum_j q^r_{t,j}\big(L\,A(\tau)(M_{t,j}-M_tq^r_t)\big)^{\odot2}\Big)\oplus D_\theta\Big(\mathrm{VIB}\big(\Pi[M_tq^r_t;\,\tilde\Lambda_t^{\odot-1}q^r_t;\,M_t^{\odot2}q^r_t;\,c^r_t]\big),\kappa_t,\varphi(\tau)\Big),\quad q^r_t=a\big(\hat x^r_t,O_{\rm ctx};\tilde n+\alpha^r_t/K\big)
$$

**`second = coupling`, `key = regressor`, `target = lived`, `rows = bins`** (**changed in v6: EJ2's (1)–(3) as written**, ten write groups g = person × validity class; EJ2, deepened by EK2, owns the mechanism):

$$
\textbf{(1·k) coupling}\qquad \Gamma_{t,h,r}\;=\;\underbrace{\Gamma_{0,h,r}+a_{t,h}\,(\Gamma_{t-1,h,r}-\Gamma_{0,h,r})}_{\bar\Gamma_{t,h,r}}\;+\;H_\ell\big(y_{t,h,r}-\bar\Gamma_{t,h,r}\,\tilde x_{t,h}\big)\,\frac{\pi_{t,h,r}\,\tilde x_{t,h}^{\top}\,\bar\Sigma_{t,h,g(r)}}{1+\pi_{t,h,r}\,\tilde x_{t,h}^{\top}\bar\Sigma_{t,h,g(r)}\,\tilde x_{t,h}}
$$

$$
\textbf{(2·k) certainty}\qquad \Sigma_{t,h,g}\;=\;\underbrace{\Sigma_{0}+a_{t,h}^{2}\,(\Sigma_{t-1,h,g}-\Sigma_{0})}_{\bar\Sigma_{t,h,g}}\;-\;\frac{\bar\pi_{t,h,g}\,\bar\Sigma_{t,h,g}\,\tilde x_{t,h}\,\tilde x_{t,h}^{\top}\,\bar\Sigma_{t,h,g}}{1+\bar\pi_{t,h,g}\,\tilde x_{t,h}^{\top}\bar\Sigma_{t,h,g}\,\tilde x_{t,h}}
$$

$$
\textbf{(3·k) read}\qquad \big(\mu^r_t(\tau),\,\sigma^{2\,r}_t(\tau)\big)\;=\;\Big(L\,G_\tau\,P_r\Gamma_t x_t,\ (L\,G_\tau)^{\odot2}\,P_r\big[\omega\odot(1+x_t^{\top}\Sigma_{t,g(\cdot)}\,x_t)\big]\Big)\;\oplus\;D_\theta\Big(\mathrm{VIB}\big(\Pi[\,P_r\Gamma_t x_t;\ P_r\Gamma^{\circ}_t x^{\circ}_t;\ P_r\Gamma^{\bullet}_t x^{\bullet}_t;\ x^{\circ\top}_t\Sigma^{\circ\circ}_{t,g}x^{\circ}_t;\ x^{\bullet\top}_t\Sigma^{\bullet\bullet}_{t,g}x^{\bullet}_t;\ c^r_t\,]_{g}\big),\ \kappa_t,\ \varphi(\tau)\Big)
$$

**`second = chain`, `target = lived`, `rows = bins`** (EJ5's line (1) and read (3); **changed in v6: EJ5's line (2) as written**, both halves masked and centred on the stream's running centre of its own drawn level's capped input; EJ5, deepened by EK5, owns the mechanism):

$$
\textbf{(1·ch) chain}\qquad U_t=\mathcal Y_\tau\Big(\underbrace{e^{-\Delta t_t\lambda}\odot e^{\Delta t_t\,L_t}\,U_{t-1}}_{\bar U_t}+b_t\otimes\sum_i\operatorname{diag}\!\big(\varsigma^i_t\odot\beta^i_t\odot m^i_t\odot\big[y^i_t-(\bar M_t\odot A^i_t)\mathbf 1_K\big]\big)\hat A^i_t\Big),\qquad \bar M_t=W_0+\omega^{\top}\bar U_t
$$

$$
\textbf{(2·ch) momentum}\qquad h_t=e^{-\Delta t_t\lambda_h}\odot h_{t-1}+\big(\mathbf 1-e^{-\Delta t_t\lambda_h}\big)\odot N\big[\bar m_t\odot(\hat z_t-\tilde z_t)\big],\qquad \hat z_t=\big(\bar z_t,\ \log(\mathbf 1+\bar z_t^{\odot2})\big)
$$

**`key = inverse`, `second ∈ {size, cert}`, `target = lived`, `rows = bins`, store off** (**new in v6**: EJ4's join, with the **shared reading R** of CCEJ1's J-b written out and counted in the read; (1S)/(2S) or (1C)/(2C) unchanged; EJ4, deepened by EK4, owns the mechanism):

$$
\textbf{(3·i) read, key = inverse}\qquad \big(\mu^r_t(\tau),\,\sigma^{2\,r}_t(\tau)\big) \;=\; \big(L\,G_\tau\,o^r_t,\ (L\,G_\tau)^{\odot2}\,v^r_t\big)\;\oplus\;D_\theta\Big(\mathrm{VIB}\big(\Pi[\,o^r_t;\ \varrho^r_t;\ M_t q^r_t;\ \bar\kappa^r_t;\ c^r_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big),\quad \underbrace{\big(o^r_t,\ v^r_t+o^{r\,\odot2}_t\big)=\textstyle\sum_{i\in\{0\}\cup\mathcal R^r_t}\operatorname{softmax}_i\big(s^r_{i,t}\big)\,\big(V^r_{i,t},\ V^{r\,\odot2}_{i,t}+\hat\Sigma^r_{i,t}\big)}_{\text{per block } b},\quad k^r_t=\operatorname{sparsemax}\!\Big(\big(W_q\,\big[R(y^p_t,v^p_t)\big]_{p\in r}+\chi\,W_c\,c^r_t\big)/T\Big),\quad R(y,v)=\Big(\tilde q,\ z_0+\textstyle\sum_k\tilde q_k\,\kappa_0\odot\tilde E_k\big(\tfrac{\varpi}{\langle\varpi\rangle_v}\odot v\odot(y-g_k)\big)\Big),\quad \tilde q=\operatorname{softmax}_k\!\Big(\log\pi_k-\tfrac{\psi}{2\bar F_v}\mathbf 1^{\top}\big(\varpi\odot v\odot(y-g_k)^{\odot2}\big)\Big),\quad g_k=G_k(z_0)
$$

- y^p_t, v^p_t are person p's cleaned frame and validity (from `inputs.clean`); F̄_v = Σ_c v_c is the present-channel count; ⟨ϖ⟩_v is ϖ's mean over present channels; ψ ∈ [1, min(ψ̄_s, F̄_v)] (EJ4-m1's cap; ψ starts at 1, the per-channel mean, CCEJ2's collapse concern) ; W_q ∈ ℝ^{128×96}; χ ∈ {1, 0}. **At χ = 1 and W_q = 0 the key is EH1's encoder key exactly** (`key.nest_encoder`).
- **R is one function and one trained body map** (G_k, Ẽ_k, ϖ, π, z_0, κ_0), harness-owned (`harness/reading.py`, d = 32, K = 16), trained by **one pairing term** L_pair on her own present frames only (`inverse_grad = self`). EJ2's `regressor = inverse` reads the same R through a 16 × 32 projection P_R, so the coupling's regressor stays 129-wide (§v6-8).

**Refused, as before** (each would be four assignments): cause × vol; cause × td × vol; cause or vol with the store; td with V and Λ together; coupling with the store, × td, × cause, × vol, × chain; chain × cert, × cause, × vol; chain × td with momentum; a carried reading (a z with its own recurrence) inside the map or the coupling; `key = inverse` with `second = cause`. **Hosted behind the interface, counted by their owners:** chain × td (EJ5's three lines, 296 tokens; EK5 owns its passivity log); `regressor = inverse` and `regressor = events` (the coupling of change timing, CCEJ1's J-a; EK2 writes and counts it) inside the coupling.

### The where-list: what v6 changes (EJ1's v5-1 to v5-13 hold unless amended here)

**v6-1. vol × td: each row's floor on its own baseline** (CCEJ1 EJ1-S1; `voltd.floor_heterogeneous`).
- **The defect:** v5 standardised Z = δ/√max(p, d̄²_g) with d̄²_g the **row group's** running mean of δ² (14 groups of 65 channels). On a quieter channel of a group a calibrated model has p = v_r < d̄²_g, the floor binds, E[Z²] = v_r/d̄²_g < 1, the bracket's mean is negative at every step, A falls, κ falls, p falls, and A reaches floor_𝒜 whatever the row's changeability (CCEJ1's check: E[Z²] = 0.40 on the quiet row at a 4:1 noise ratio).
- **v6:** Z = δ/√max(p, ν·d̄²_r), with **d̄²_r the no-gradient running mean of δ² per row** (the decayed-sum primitive; 910 numbers per stream, discount rows included; population table per row until 100 present frames, v4-4's discipline) and **ν = ½**, an engineering constant labelled like ν ≥ 1 elsewhere.
  - Why ν = ½ and not 1: with ν = 1 the floor sits exactly at a calibrated row's own variance, so E[δ²/max(p, v)] < 1 whenever p fluctuates (a max biases downward). At ν = ½ a calibrated row never meets the floor (identity 23′), and the floor binds only on gross over-confidence (p < v_r/2), which is its job: Z² ≤ 2δ²/d̄²_r is bounded there, and the bracket's positive mean raises A and with it p, the correct direction.
  - Where the floor binds is logged per row group (`voltd.floor_bite`: share of frames, by level).
- **Arms:** `za_floor ∈ {row, model}` (Rule A; `model` is no floor); v5's `group` and v4's form are test flags only (`nest.ej1`, `nest.ei1`).
- **Tests:** `voltd.floor_heterogeneous` (one group, two rows of noise ratio 4, calibrated model, κ ∈ {0.1, 0.5, 0.9}: mean bracket 0 ± 0.02 c_ℓ on both rows); `voltd.floor_overconfident` (p = v_r/4: the floor binds and the bracket's mean is positive); `voltd.floor_unbiased` kept.

**v6-2. S's two-rate step: a double `where`, so autograd is right at the tie** (CCEJ1 EJ1-m1).
- v5's χ = r_ζΔt e^{−Δt min(a,d)} φ₁(|a − d|Δt) had the right value but its autograd derivative at a = d depends on the framework's convention for min and |·| (CCEJ1: 1×, 2× or 3× the truth). Identity 22's "any convention" was false and is withdrawn.
- **v6:** two analytic branches selected by one `where`, each with a safe argument:
  - a ≥ d: χ = r_ζΔt e^{−Δt d} φ₁(x_hi), x_hi = where(a ≥ d, (a − d)Δt, 0);
  - a < d: χ = r_ζΔt e^{−Δt a} φ₁(x_lo), x_lo = where(a ≥ d, 0, (d − a)Δt);
  - φ₁(x) = where(x < 10⁻⁴, 1 − x/2 + x²/6, −expm1(−x_s)/x_s), x_s = where(x < 10⁻⁴, 1, x) (the same double `where`, so the unselected branch never sees 0/0).
  - Each branch is analytic and equals the function on its side, and the function is symmetric in (a, d), so the selected branch's derivative is the true one at the tie under any framework: ∂χ/∂a = ∂χ/∂d = −½ r_ζΔt² e^{−Δt d} (identity 22′; private check (d), **not evidence**).
- **Test:** `s.long_gap` now compares **autograd** gradients (not only finite differences of values) at a = d, at a = d ± 10⁻⁹, and at Δt ∈ {0.1 s, 1 h, 1 day, 30 days}.

**v6-3. One `expm_fixed`, in increment form, with one r_max and one s rule** (CCEJ1 EJ1-m2, EJ5-m2; CCEJ2 K2).
- **v5 had two primitives under one name** (v5's uniformised Taylor that squares E, r_max = 20 s⁻¹, s from 5 r_max Δt; EJ5's increment form that squares F, r_max = 10, s from 10 r_max Δt). The uniformised form computes 1 − (something ≈ 1) in fp32 and loses slow rates (CCEJ2: the deepest level of a 6-level ladder leaked 2.3× its true per-frame loss).
- **v6's one primitive** (EJ5's form, CCEJ2's constants): bounds β_r(x) = r_max tanh(x/r_max) on every generator entry, **r_max = 20 s⁻¹** for every setting; s = max(0, ⌈log₂(10 r_max Δt)⌉) (s = 5 at 0.1 s, 25 at one day, 29 at 30 days, 33 at a year), so X = 2^{−s}ΔtL has ‖X‖₁ ≤ 5 r_max Δt/2^s ≤ ½; F₀ = e^X − I by Horner (`X @ G` with G the Taylor tail); then s doublings F ← 2F + F² with the off-diagonal clamped at 0 after each (a no-op in exact arithmetic).
  - **It returns F, not I + F.** Forming I + F in fp32 is the rounding the increment form exists to avoid (private check (a)/(e): fp32 E's deepest-column loss 3.69·10⁻⁷ against the true 3.86·10⁻⁷; fp32 F's −Σ F_{:,m} equals it to print precision). The chain applies U ← U + F U through `comp_add` (v6-4).
  - **Paths:** frames fp32, degree 8, s = 5; any step whose batch holds a gap: fp64, **degree 12**, s_max = 25 in training, cast after the update. Degree 12 on the gap path is CCEJ1's refinement of identity 26 (squaring multiplies a truncation error in the exponent by up to 2^s); at ‖X‖ ≤ ½ degree 12 leaves ≈ 0.5^{13}/13! × 2^{25} ≈ 10⁻⁹ in the exponent at one day. (Private check (a): on a Benna–Fusi ladder both degrees agree with a 40-digit reference to 2·10⁻¹⁴ at one day and 1.3·10⁻¹¹ at 30 days; the margin is kept, **not evidence**.)
  - **The gate's "share above 0.9 r_max" log stays,** but no longer moves r_max: one constant for the code base (CCEJ1 EJ5-m2).
  - **Fixed cost, no host sync:** s from the host schedule; two compiled variants; the doublings run under `torch.compile` as one fused batched kernel over the [B, 14, K, m, m] stack (EK5's fused-doubling plan; the code base's contract is the function signature and the test, not the kernel).
- **Tests:** `expm.fixed` (both paths against a 40-digit reference at Δt ∈ {0.1 s, 1 min, 1 h, 1 day, 30 days}: fp32 ≤ 2·10⁻⁷ absolute, fp64 ≤ 10⁻¹⁰; non-negative off-diagonal of F; column sums of I + F ≤ 1 to round-off); **`expm.deep_leak`** (CCEJ2 K2: the deepest column's per-frame loss within 1 % of the fp64 reference at Δt = 0.1 s, with every rate at r_max and with the slowest leak at the floor's 1-per-week level); `expm.grad` (fp64 finite differences at 0.1 s and 1 day); `expm.semigroup` (two half steps equal one step within 10⁻¹⁰ in fp64); the uniformised form is kept as an fp64 reference only.

**v6-4. Every per-frame forget as an increment with a compensated add** (CCEJ1 EJ1-m2; `num.slow_decay_semigroup`).
- **The defect:** each setting decays slow entries per frame by a factor e^{−0.1 r} in fp32, which rounds to a multiple of 2⁻²⁴ below 1. CCEJ1: a 3-day rate acts 7 % fast; rates slower than ≈ 3·10⁻⁷ s⁻¹ (≈ 40 days) do not decay at all on frames while the gap step decays them exactly, so 36,000 frames and one 1-h step disagree. Writing the decay as x + expm1(−Δt r)·x alone does not cure it: the decrement is below half an ulp of x for the slowest rates and the addition drops it (private check (b), **not evidence**: multiply and increment forms err by 5 %, 22 % and 100 % at r = 3.9·10⁻⁶, 1.05·10⁻⁶ and 3·10⁻⁷ s⁻¹ over one hour; the compensated form by ≤ 4·10⁻⁸).
- **v6:** every forget is written as x ← x + Δx with Δx from expm1, φ₁ and F forms (S: Δ(M − W₀) = expm1(−Δt d)(M − W₀ − S) + (expm1(−Δt a) + χ)S; C: ΔΛ = expm1(log ρ)(Λ − Λ₀); vol, td, cause and coupling Γ likewise; chain: ΔU = F U, then the uniform leak as an expm1 increment), and every such add is **`comp_add(x, Δx, c)`**: inc = Δx + c; s = x + inc; c ← inc − (s − x) (Fast2Sum, valid because |inc| ≤ |x| for a decay); x ← s.
  - c is a **no-gradient carry**, stored in **bf16** (it holds the low bits of a rounding error; 8 mantissa bits are ample), part of the state, reset at a life's birth. Gradients flow through s = x + Δx exactly as before; the carry changes values at the 10⁻⁷ relative level and no gradient.
  - **Scope:** every fp32 state tensor that a forget decays (M, S, Λ, η, A, V, Γ, U). The coupling's Σ and the gap path are fp64 already. Writes are ordinary adds.
- **Test `num.slow_decay_semigroup`** (CCEJ1): for every setting's forget, 36,000 fp32 frames against one 1-h step in fp64, every learned-rate head at the floor's levels {1 per week, 1 per day, 1 per hour} and at the slowest initialisation, within **10⁻³ relative** on the decayed amount. **Fallback where it fails:** that tensor runs in fp64 (`decay_dtype = fp64`, numerics, never loss). Private check (e), **not evidence**: the chain's 6-level ladder, F with `comp_add`, 36,000 fp32 frames against the 1-h step: 6.8·10⁻⁵ relative; E-multiply: 4.3·10⁻².
- `decay_acc ∈ {compensated, plain}`: `plain` exists for `nest.ej1` only (v5 bit for bit), never trained.

**v6-5. Coupling: EJ2's lines as written, ten write groups, and a compact fp64 backward** (CCEJ1 EJ1-m3, EJ6-m1; CCEJ2 K3, K4, EJ1 objection 2).
- **Lines:** EJ2's (1)–(3) as written, displayed above as (1·k)–(3·k). v5's five-group `cov_per = group` and its per-row (mπ)⁻¹ display are withdrawn (kept as the test path `group5`, never trained).
- **Groups:** `cov_per = group` is EJ2's ten groups, person × validity class {face 52, head 3, f0 1, other voice 8, words 1}, with the AND rule inside a class (a frame where any channel of a class is invalid writes none of its rows). Every K4 group is a union of classes, so `k4_write` and `self_write` are constant within a group and the step is exactly Bayesian for what is kept (EJ2's identity 1; v5's "exact for every draw" is now true). `cov_per = person` is the lean arm under EJ2's calibration condition. **Which is the main arm is EJ2's and EK2's; the code base offers both** (the owner governs, CCEJ1 EJ6-m1).
- **The compact fp64 backward: one `torch.autograd.Function`, `CovStep`** (CCEJ2 K3). Forward, per bin and group, in fp64: Σ̄ = Σ₀ + a²(Σ_{t−1} − Σ₀); u = Σ̄x̃; lev = x̃ᵀu; φ = π̄/(1 + π̄ lev); Σ = Σ̄ − φ u uᵀ; returns (Σ packed, u, lev) to the fp32 line (1·k). **Saved for backward: Σ_{t−1} packed (upper triangle, 8,385 numbers per matrix), Σ₀ packed, x̃, a, π̄** — never Σ̄, u uᵀ or the unpacked result. Backward recomputes Σ̄, u, lev and applies identity 30 (closed-form adjoints). Cost ≈ +8 % on the coupling step (one recomputed matvec and two rank-1 products per matrix).
- **Host-boundary stash** (CCEJ2 EJ2-2): under `partner_maps = per` (live only, and in training only if phase 0's `iter.partner_changes` finds chained lives that change partner; drawn then, no default), the swap of (Γ, Σ, filters) by partner tag happens in `run_chunk`, between compiled segments, from the life index the host knows before the chunk; open ring moments are flushed at a tag change (`coupling.stash_ring`). Nothing syncs inside a compiled step.
- **Reserved inside the coupling (EK2 writes and counts them):** `writers = each` (C_max sequential rank-1 steps; identity 4 of EJ2); the order-free J1 at every level (both seats' innovations against Γ̄, capped before either write; `coupling.j1_order_free`); `regressor = events` (J-a); EK2's lean-arm calibration rule per group.
- **Tests:** `coupling.ej2` (v6's module equals EJ2's reference forward on synthetic tensors bit for bit, both `cov_per`, every pull form); `coupling.cov_backward` (`CovStep`'s backward against autograd through the unpacked fp64 forward, gradcheck in fp64; private check (c) of the formula: 2·10⁻⁹ against central differences, **not evidence**); **`coupling.saved_bytes`** (saved bytes per step ≤ 1.1 × packed Σ plus x̃); `coupling.group_kalman`, `coupling.masked_coverage`, `coupling.ei3_equal_masks`, `nest.eh1c_slot_j1`, `coupling.reset_birth_only`, `coupling.nan_filters`, `coupling.stash_ring`; `data.nan_free` on the fp64 path (the `where` precedes every `.double()`).

**v6-6. The chain: EJ5's momentum line as written, with its per-level centre** (CCEJ1 EJ1-m3; CCEJ3 minor 3 and ruling 11).
- **Line (2·ch)** is EJ5's line (2): ẑ = (z̄, log(1 + z̄²)) stacked, **both halves** masked by m̄ and centred on z̃, so under a strict K4 reading the signed half is centred too (v5 centred only the magnitude half).
- **The centre:** z̃ is the stream's no-gradient ratio of decayed sums of m̄ẑ over m̄, on **the stream's own drawn singular-evening level's capped input** (one stream, one level), decaying e^{−Δt/1 h} per processed frame and not over gaps; before 100 present frames per row it reads **the population table for that level** (frozen between 10 % snapshots). This is CCEJ3's ruling 11: a centre of a level-capped statistic is computed on that level's own capped input, never across levels; no normaliser's *scale* depends on any level.
- **Share normalisation (CCEJ1 EJ5-m1) is EK5's repair, hosted as a where-list flag** `mom_scale ∈ {none, share}`: `share` replaces m̄ by m̄ ⊘ ⟨m̄⟩_g inside N[·] (a closed form of quantities the line computes; ⟨m̄⟩_g = 0 gives input 0). `none` is EJ5's line bit for bit (`chain.ej5`). The display above is EJ5's; EK5 counts the `share` form.
- **`gap_rates`** ∈ {`context`, `static`, `leak_only`} is a hosted interface value (EJ5's arm; `leak_only`, CCEJ3 ruling 7, sets couplings and clock to 0 on gap steps and keeps the leaks, λ and the floor, so "only fades" is representable). Reported beside each other, never adopted by loss; labels as EJ5 and CCEJ3 give them.
- **Tests:** `chain.ej5` (v6's module equals EJ5's reference forward bit for bit at `mom_scale = none`); `mom.gap_decays`, `mom.mask_zero`, `mom.centre` (at every level, dilute caps included), `mom.mask_scale` (under `share`); `chain.s_nest`; `chain.expm_fixed` replaced by the code base's `expm.*`.

**v6-7. `events = channels` (EJ3's J2) behind the interface, with the share target and `host.marks_causal`** (CCEJ3 EK1 slot; CCEJ1 EJ3-m2 and J2; CCEJ2 EJ3 objections 1–2).
- **Rows:** P grows from 2 × 7 × 65 = 910 to **2 × 7 × 73 = 1,022**; event row (o, h, m) holds what the map expects of person o's learned mark m in bin h. Same keys, writers, second state and read; the 14 row-group heads broadcast over 73 channels. **No line changes** (S 273, C 354).
- **The event head** is the harness's `events.py` (EJ3's: cleaned input with three validity channels, a causal convolution over frames t − 7…t, the ζ rank on the fixed ruler, the bank's law, straight-through with T_e fixed), one instance per seat, shared with the standalone event model so their timing scores are comparable.
- **Marks in the context:** the 16 present-frame mark bits enter `build_x` (566 → 582 inputs). **Under `ctx_other = inverse` his 8 bits leave x** (CCEJ3 §5.1: otherwise his raw features re-enter through the marks); his event rows stay targets.
- **The target: the frame share** (CCEJ1 EJ3-m2). For row (o, h, m), y = n/N (n exposed frames with mark m in bin h, N exposed frames in the bin), an unbiased mean of Bernoulli outcomes, so the map's linear averaging (delta or Kalman) respects it; the write's evidence on event rows is scaled by N/N_h (N_h the bin's frame count). v5's reserved rate target −log(1 − n/N)/Δ was Jensen-biased and two-valued on the one-frame bin 1. **`ev_target ∈ {share, lograte}`**: `lograte` is CCEJ2's variance-stabilised alternative, kept so EK3 can compare; which governs is EK3's, by calibration of the score, never by loss.
- **The score:** on event rows the Gaussian NLL is replaced by the Bernoulli frame term L_EV = −Σ m^ev [n log p̂ + (N − n) log(1 − p̂)], p̂ = clamp(μ^ev, ε, 1 − ε), ε = 10⁻⁴; λ̂ = −log(1 − p̂)/Δ per second is reported (the cloglog link, in the score only). Feature rows keep the harness's NLL. **The read variance of event rows carries no likelihood** (labelled; excluded from every variance-based ablation and the K4 phase's variance reads; lint `rows.ev_var_unscored`).
- **Causality (`host.marks_causal`, CCEJ3 ruling 4):** x's marks at t are computed from frames ≤ t only; the event targets come from the chunk's look-ahead pass with no-gradient scratch trackers that never feed x. Test: altering every frame after t leaves x's marks at t (and every weight head's input) unchanged bit for bit. The hosted marks are **context, not size**, under G1 (CCEJ3's ruling; G5 line below).
- **K4:** marks feeding the write copy c_w are computed from the covered copy of his input; his event rows' write weight is the minimum of `k4_write` over the groups his convolution reads (face, head, voice; words is at factor 1), labelled "the code base's placement; EK3 may refine".
- **Non-arrival in the hosted arm** (the `nonarrival` sub-row of `omission.stings`; EK3 owns the row; CCEJ3 serious against EJ3, repaired here for the hosting): the drawn code acts on **his** event rows only. Levels, relabelled as CCEJ3 asks:
  - **"his event rows written"**: his event rows written with their lived shares, zeros included, **plus the feature rows' innovations** (as in every map entrant), with a clock sub-level: absent within-session frames masked (present clock) or written as zeros (session clock);
  - **"his event rows unwritten"**: non-arrival of his learned changes kept out of his event rows (m = 0 on their write); **feature-level non-arrival written as in every map entrant**;
  - **not representable in the hosted arm:** "beliefs only for feature channels" (labelled).
  - **Her event rows** follow an engineering arm `self_nonarrival ∈ {written, unwritten}`, drawn ½ / ½ per stream independently of u, reported, never adopted by loss, labelled **"outside every switch"** (her own non-arrival is not `omission.stings`'s question).
- **Tests:** `host.ev_rows` (C_ev = 0 equals the map bit for bit), `host.ev_score` (against per-frame brute force), `host.ev_share_unbiased` (the written target's mean equals the frame probability on a synthetic Bernoulli stream; the rate target's bias printed), `host.ev_nograd_target`, `host.forecast_only` (the convolution's gradient from L_EV is exactly 0), `host.nonarrival_mask` (his rows at "unwritten": write exactly 0; her rows follow `self_nonarrival`), **`host.marks_causal`**, `guard.marks` (R8-h).

**v6-8. `key = inverse` with one shared reading R** (CCEJ3 EK1 slot; CCEJ1 J-b, EJ2-m2, EJ4-m1, EJ4-m2; CCEJ2 joins 2, EJ2 objection 3).
- **R** is CCEJ1's (R), displayed inside (3·i): the posterior-mean recognition of a mixture of factor analysers around K = 16 templates g_k = G_k(z₀) (Ghahramani and Hinton's MFA, from memory, as CCEJ1 names it), tempered as a power posterior with exponent ψ/F̄_v, precision normalised over present channels, prior untempered. **One instance per programme**, d = 32, trained by one pairing term on her frames.
- **The key:** k = sparsemax((W_q[R(y^p, v^p)]_{p∈r} + χ W_c c)/T), the two persons' readings in seat order. **Writers' keys** recompute logits at closing from the reading stored in the ring at birth (96 fp16 per seat; a covered copy under strict K4 readings), as EH1 recomputes heads from c_s (G1).
- **`ctx_other = inverse`** (Principle 3's strong form at EH1's price, with χ = 0): EH1's x replaces his raw frame block by his reading (q̃^•, ẑ^•); his mark bits leave x (v6-7); **κ_t keeps the components built from her own expressions and zeros his** (EK4's repair; the turn one-hots are split by source in `build_x`), a labelled cost.
- **`regressor = inverse` in the coupling** reads the same R: x = [1; P F_α(P_R ẑ°, w°); P F_α(P_R ẑ•, w•)] with P_R ∈ ℝ^{16×32} a learned projection and w the reading's validity weight Σ_c ϖ_c v_c/Σ_c ϖ_c, so x stays 129-wide and Σ's memory is unchanged. EJ2's own (xR) equals this at full validity, ψ = F̄, T = 1, z₀ = 0, κ₀ = 1 and P_R = I up to the δ-shrinkage of the filter (`reading.ej2_corner`); the residual (prior tempering, the normalised precision) is the shared form's, labelled.
- **The arms follow one fidelity rule** (CCEJ3 ruling 6; EK6 owns its wording): `key` {encoder, inverse at χ = 1}, χ, `ctx_other` and `regressor` are Principle-3 arms: the strong form is kept by fidelity, the weak form is reported with its price, and **none is adopted or demoted by loss**. The code base offers the arms; it chooses none.
- **The join `events = channels` + `key = inverse`** (CCEJ3 §5.1) is EH1's (1C), (2C), (3·i) with 1,022 rows: three lines, 500 tokens (C). Under `ctx_other = inverse` his marks are left out of x (not recomputed from his reading: that would need a convolution over the reading, a new primitive; labelled "his marks: targets only").
- **Tests:** `key.nest_encoder` (χ = 1, W_q = 0: EH1 bit for bit), `reading.ej2_corner`, `reading.isolated` (no gradient from the main NLL reaches G, Ẽ, ϖ, π: `coupling.inverse_isolated` and its key twin), `reading.psi_cap` (ψ ≤ min(ψ̄_s, F̄_v) on masked frames), `p3.ctx_inverse` (his raw block, his marks and his κ components absent from x), `guard.ej4_doors` (D7, D8), `guard.coupling_inverse` (R7-i), `ring.reading_roundtrip`.

**v6-9. Encodings and signatures, reconciled with harness v10** (CCEJ2 K5; CCEJ3 EJ3 minor 3; "the harness follows the code base").
- **Sub-row codes:** {½, 1} and {⅓, ⅔, 1}; 0 always means "not implemented" (v9's choice, kept).
- **`zf`:** one signature, **`zf(f_raw, rp_fast, s2_epi_fast, w_alea, *, m=None, scale='running')`**: v5's four positional arguments, with v9's two further arguments as keyword defaults (CCEJ2's repair); w_alea = `nrm.alea(scale)` is computed outside. Test `zf.signature` (the v9 call form and the v5 call form give identical outputs).
- **The chain's `write_depth` in the `cause_birth` one-hot:** learned ↔ learned, all ↔ erase, top ↔ overlay, with the overlay value **fixed at 1** (unused; v5's 0.5 withdrawn), lint `rows.overlay_const`. The cause entrants keep v = 0.5 + (log₁₀A_rel + 4)/8 and the diagnostic cell 0.25.
- **The `nonarrival` code (u stays 40 slots):** one three-valued code {⅓ off / unwritten, ⅔ on with the present clock, 1 on with the session clock}, a clock meaning nothing when the mark is off (CCEJ3's nesting, CCEJ2's three values). It sits in **sub-row 2 for the map family** (C's sub-row 1 is `hold_stat`; sub-row 2 is otherwise 0 there) and in **sub-row 1 for the standalone event model**. CCEJ3's two-sub-row form {mark ½/1} × {clock ½/1} is an alias that `rows.u` maps to the same three codes and round-trips. EK3 owns the row's levels and draws; EK6 the layout; the code base fixes only that one code means one stance in both families.
- **Test names:** v9's registry names; v6's new tests are listed in §2.7.

**v6-10. A gap-blind baseline, `gap_carry = blind`, and the synthetic gap law labelled** (CCEJ2 K1; the EK brief's data fact).
- **The fact:** gap lengths in training are drawn (0 with p = 0.1, else log-uniform on 10 s – 1 day), independently of the recordings, which carry no dates. So the data can score **whether** carrying state across a gap helps the next interaction's likelihood, and **not how** carry-over should depend on the gap's length: no target depends on Δt except through the model's own state.
- **The label,** printed beside every Δt-shaped quantity across gaps (every `forget` at a gap step, `expm_fixed`'s gap path, the floor's half-life columns, `gap_rates`, the coupling's filters over an absence, the momentum's decay): **"synthetic gap law: shape in Δt set by construction; only the carry is scored."**
- **The baseline:** `gap_carry ∈ {clocked, blind}`. Under `blind`, every gap step uses **Δt_blind = exp(θ_blind)**, one learned scalar per setting (initialised at the gap law's geometric median, ≈ 930 s), in place of the gap's own Δt, in every closed form of the step (decays, two-rate step, `expm_fixed` with s fixed at 25, filters, momentum). Retention per row is then e^{−Δt_blind r}: learned, context-dependent through the rates, **independent of the gap's length** (identity 31: the constant-Δt limit of every clocked form; no line changes). Frames keep Δt = 0.1 s.
- **Its status:** a **baseline cell per family**, never adopted: Rule A reports whether the clocked forms beat it; if they do not, the clocked forms are still the specified forms, but no report may call their Δt-shape learned. Under `blind` the absence-clock row is inert, so the blind cell is **not a reading of `own.time`** (labelled).
- **Tests:** `gap.blind_constant` (retention at a 10-s and a one-day gap identical under `blind`); `gap.blind_frames` (frames unchanged).

**v6-11. Wording corrected** (CCEJ3 minors 1, 2, 4).
- **Hold is protection, not overlay.** §8.1's erasing-or-overlaying row now reads: "overlay where a second place holds the other version (store records, cause births; the chain's depth approximately, at `readout = top`); **hold alone is protection**, not overlay."
- **The coupling's filters do not restart.** The `own.time` row now reads: "the coupling's lag filters decay over the clocked Δt and fade toward the population mean (EJ2's identity 8)."
- **A placement sentence beside `omission.stings`** (§8.2): "In every setting that writes by innovation, a predicted movement that does not come is written as an ordinary innovation; no row separates it. Only `events = channels` carries a drawn row (`nonarrival`, his event rows)." It wires nothing.

**v6-12. Memory: packed Σ, compensation carries, a display guard** (CCEJ2 K3, EJ1 objection 3).
- The packed-Σ backward (v6-5) makes the ten-group coupling fit: two-level 100/10 at B = 64, 16.6–19.4 GiB allocated (CCEJ2's 16.4–19.2 plus the Γ carry), **expected at B = 48 on the home card** by the reserved-memory rule.
- The compensation carries (v6-4) add half of each decayed fp32 tensor per checkpoint boundary (bf16): ≈ 0.3 GiB on two-level runs, ≈ 0.7 GiB on single-level 25 runs, ≈ 1.7–2.2 GiB on the chain (U is m-deep); §3.3 carries them.
- **Headless is a stated precondition of the home run.** If a display process is detected (`nvidia-smi` lists one), the B = 48 trigger drops from 21.5 to **21.0 GiB reserved** (`mem.display_guard`).

**v6-13. Timing on the real data path** (CCEJ2 K7). `perf.card` becomes **`perf.card_timing`**: per run type, one 1,000-step segment on the **real iterator with the session cache warm**, reporting GPU-busy share and κ̂_type; `perf.fp64_latency` folded in, with the gap path's fp64 exponential and the coupling's fp64 `CovStep` both live. The cut trigger (the harness's) compares like with like.

**v6-14. Inputs** (CCEJ2 K6). `inputs.clean(raw, face_present, pop)`: **face zeros are values, not NaN; `face_present` is validity** for `face_bs`, `head_deg` and `face_ch` (identity pose where absent is never an observation; `data.face_zero_is_invalid`); every `where` precedes every `.double()` and every convolution; `data.nan_free` and `data.invalid_invariant` run on the fp64 paths (`CovStep`, the gap path) and on the event head.

**Standard primitives used by name:** EJ1's list (sparsemax, softmax, log-softmax, LayerNorm, the stated MLP 566 (582 with marks) → 576 → 512, fp64 LU, Cholesky, the activation checkpoints, the padded row bucket, `Pct`, the segmented append-only buffer, the generation-stamped circular buffer, the no-gradient ratio of two decayed sums, prefix and suffix sums, the coupling's lag filters F_α), `expm_fixed` (increment form), `inputs.clean`, `comp_add`, the event head's causal convolution, and EJ4's generator MLP inside R (16 → 128 → 65 per module, as EJ4 states it; counted inside (3·i)).

### Identities behind the lines (each pinned by a named test)

EH1's identities 1–14 and EI1's and EJ1's 9′, 15–28 hold; 22, 23 and 26 are restated.

22′. **The two-rate step's derivative at the tie.** χ(a, d) = r_ζ(e^{−Δtd} − e^{−Δta})/(a − d) is symmetric and analytic; each branch of v6-2 is analytic on all of ℝ² (φ₁ is entire) and equals χ on its closed half-plane, so the selected branch's derivative at a = d is ∂χ/∂a = ∂χ/∂d = −½ r_ζΔt²e^{−Δtd} under any framework (`s.long_gap`, autograd).

23′. **The per-row floor is unbiased where the model is calibrated, and corrects where it is over-confident.** With Z = δ/√max(p, ν d̄²_r), ν = ½, d̄²_r → v_r at stationarity: a calibrated row (p = v_r) has max(p, ν v_r) = p, so E[Z²] = 1 and the bracket's mean is 0 at every level by c_ℓ's definition, **whatever the other rows of its group do**. A row with p < ν v_r has E[Z²] = 1/ν = 2 > 1: the bracket's mean is positive, A rises, and with it the process noise and p. The clock part of identity 23 (κ² = X + O(X^{3/2})) is unchanged.

26′. **`expm_fixed` in increment form is non-negative off the diagonal and sub-stochastic, and keeps slow rates.** (I + F)² = I + (2F + F²), so the doublings compute the same matrix as squaring E without forming I + F; F's off-diagonal is ≥ 0 in exact arithmetic (L Metzler), so the clamp is a projection that changes nothing there; column sums of I + F are e^{−ℓΔt}-weighted ≤ 1. A slow column's loss −Σ_i F_{ik} is computed from F's own entries, at full relative precision, instead of as 1 − Σ_i E_{ik}.

29. **`comp_add` makes per-frame decay a semigroup to second order.** For |inc| ≤ |x|, s = fl(x + inc) and e = inc − fl(s − x) is the exact rounding error of the add (Dekker's Fast2Sum, from memory). Carrying e into the next increment makes the running sum's error ≤ 2ε|Σ| + O(Nε²)Σ|terms| (Kahan's bound, from memory) instead of O(Nε), so N frames at rate r reproduce the one-step decay e^{−NΔt r} to O(ε) for every r above 0, including rates whose per-frame decrement is below half an ulp (`num.slow_decay_semigroup`).

30. **`CovStep`'s adjoints** (the compact backward). With Σ̄ = Σ₀ + a²(Σ_p − Σ₀), u = Σ̄x, lev = xᵀu, s = 1/(1 + π̄ lev), φ = π̄s, Σ = Σ̄ − φuuᵀ, and incoming adjoints G = ∂ℓ/∂Σ (symmetric), g_u, g_lev: ū = g_u − 2φGu; λ̄ = g_lev + φ²uᵀGu; π̄̄ = −s²uᵀGu; Σ̄̄ = G + ½(ūxᵀ + xūᵀ) + λ̄xxᵀ; x̄ = Σ̄ū + 2λ̄u; Σ̄_p = a²Σ̄̄; Σ̄₀ = (1 − a²)Σ̄̄; ā = 2a⟨Σ̄̄, Σ_p − Σ₀⟩ (with ⟨·,·⟩ on packed storage weighting off-diagonal entries twice). Every quantity is recomputed from the saved packed Σ_p, Σ₀, x, a, π̄ (`coupling.cov_backward`; private check (c), **not evidence**).

31. **The blind gap is the constant-Δt limit of every clocked form.** Each closed form at a gap step is a function f(Δt, θ) of the step's elapsed time and the learned rates; `blind` evaluates f(Δt_blind, θ) with Δt_blind learned and shared by every gap. So every line is unchanged, the frame steps are unchanged, and retention across a gap is a learned function of context only (`gap.blind_constant`).

32. **The share target is unbiased under the map's linear write.** For a bin of N exposed frames with per-frame mark probability p, E[n/N] = p, so the delta or Kalman average of shares converges to p; the Bernoulli frame term is the exact likelihood of the n marks given p, and λ̂ = −log(1 − p̂)/Δ is the grid's rate (EJ3's bank law), reported, never written (`host.ev_share_unbiased`).

33. **The shared reading contains EH1's key and EJ2's corner.** At χ = 1, W_q = 0, (3·i) is line (3) with EH1's encoder key; at full validity, ψ = F̄, z₀ = 0, κ₀ = 1, ⟨ϖ⟩ = 1 and T = 1, R's z-component is EJ2's R(y) (`key.nest_encoder`, `reading.ej2_corner`).

### Nestings, exact by flags

EJ1's table holds (EI1 v4 by `nest.ei1`; EH1 v3; td-C/slot; EH4-A; EH3; the square of four corners; EI3 = EJ2 at `cov_per = bin` with equal masks; EH1-C/slot at J = 1; EH1-S in the chain; EI6 primary). Added or changed:

| Arm | Flags | What it is | Test |
|---|---|---|---|
| **EJ1 v5** | `za_floor = group`, `two_rate = minabs`, `expm_form = uniformised`, `decay_acc = plain`, `cov_per = group5`, `mom_input = ej1` (test only) | v5 bit for bit wherever v5 was defined | `nest.ej1` |
| **EJ2 as written** | `second = coupling`, `cov_per ∈ {group, person}` | EJ2's lines | `coupling.ej2` |
| **EJ5 line (2) as written** | `mom_scale = none` | EJ5's momentum | `chain.ej5` |
| **EH1 inside `key = inverse`** | χ = 1, W_q = 0 | EH1's encoder key | `key.nest_encoder` |
| **EH1 inside `events = channels`** | C_ev = 0 | EH1's map | `host.ev_rows` |
| **clocked inside blind's family** | `gap_carry = clocked` | every v5 gap form | `gap.blind_constant` (blind), `s.long_gap` (clocked) |

---

## In words

- She keeps one map from "the lived context now" to "what each of us does over each of seven windows of the next minute", corrected as each window is lived; in the certainty setting she also knows how sure each entry is. This is EF1 through EJ1, unchanged.
- **v6 makes it codable as one program, with every hosted state written as its owner wrote it:**
  - **Changeability of outlooks now moves relative to each row's own usual surprise,** not its group's, so a quiet channel is no longer pushed to its minimum.
  - **Slow forgetting is exact in single precision.** A rate of a month or a year decays the same whether it is applied frame by frame or in one step after a gap.
  - **One matrix exponential for every setting,** which never loses the slowest levels.
  - **Who moves whom** keeps its certainty per kind of channel of each person (ten groups), and fits the home card because its double-precision step saves only half of each certainty matrix.
  - **The learned moments of change** can join the map as extra channels, scored by how often they happen in each window; **the map's address can be read through her own body**, by one body map shared with the coupling.
  - **A baseline that ignores how long an absence lasted** shows whether anything about absence length was learned at all; the gaps in training are drawn, not recorded, so their shape cannot be.
- Nothing names a slot, a cause, a change, a delay, a level, a timescale that matters, a situation or a feeling. Keys, causes, slopes, changes, depths, discounts, gains, noise, retention and the body map are learned.

---

Designer EK1, round EK, 2026-12-21. Slot (op-round-EK/00-brief.md, EK1 row): **code base v6, frozen for coding**, deepening EJ1. Every item of the row is done: CCEJ1 S1, the per-row floor (v6-1, identity 23′, `voltd.floor_heterogeneous`); m1, the double `where` with autograd at the tie (v6-2, identity 22′); one `expm_fixed` in increment form with one coupling cap, `num.slow_decay_semigroup` and its fallback (v6-3, v6-4, identities 26′ and 29); coupling hosted with EJ2's ten-group lines as written and a custom backward with packed Σ (v6-5, identity 30); `zf`, the overlay value and the non-arrival encoding reconciled (v6-9); EJ5's momentum line with its per-level centre hosted bit for bit (v6-6); `events = channels` with share targets and `key = inverse` with the shared reading R behind the interface, with `host.marks_causal` (v6-7, v6-8); hold-as-overlay and "filters restart" wording corrected (v6-11); a gap-blind baseline as a hosted arm (v6-10); peaks and budget in both hardware columns (§3.3, §5.4). §13 answers every objection the three EJ critics raised against EJ1, with where each repair sits.

**Read:** the EK brief (its Rules for a design followed as written); problem-core-operation.md (the decision of 2026-12-21); brief.md (Goal, Principles); report.md (the summary, the open list with its context notes through round EJ, Report 135); critic-CCEJ1, CCEJ2 and CCEJ3 (counts, the EJ1 sections, binding facts K1–K7, rulings, joins, slots, and their EJ2–EJ6 objections where the hosting binds them); EJ1 in full; EJ2 (equations, where-list, identities, lattice); EJ3 (equations, where-list, §7 the join); EJ4 (§12 the join); EJ5 (equations, where-list, §10 hosting); EJ6 (§3.3–§3.4 encodings, `zf`, the normaliser rule). training/data/README.md and loader.py were not reopened: v5's reading of their shapes and missing-value conventions (v5-5) and CCEJ2's K6 are used. **No data was opened. Nothing was trained, simulated or run on data.**

**Private checks** in /tmp/claude-0/EK1/ (numpy, mpmath; **not evidence**; the text derives what each confirms): len.py (CCEH1's token script, unchanged) over the display blocks (v6blocks.md); chk.py: (a) increment-form `expm_fixed` at r_max = 20, degrees 8 and 12, against a 40-digit reference at 0.1 s, 1 h, 1 day, 30 days; (b) slow per-frame decay over 36,000 fp32 frames in multiply, increment and compensated forms; (c) `CovStep`'s adjoints against central differences; (d) the a ≥ d branch's derivative at the tie; (e) the chain's 36,000-frame semigroup with F and `comp_add`.

---

## 1. Layout and memory structure

EF1 §1 through EJ1 §1 are kept: rows, channels, groups, bins and widths; K = 128 and sparsemax keys; the pooled closing rule with C_max = 4 and the precomputed closing schedule; `lived` with (Y_clip, Y_raw, m, f); G_τ and the H1 path; ring records with the birth context, fp16, recomputed at closing; the segmented append-only block; `xr` in place with a generation counter; population-until-warm trackers; the running normalisers; (f, v) inputs.

### 1.1 What v6 changes in storage

| Object | EJ1 v5 | v6 | Why |
|---|---|---|---|
| decayed fp32 state | x only | x and a bf16 no-gradient carry c (same shape) | v6-4 |
| vol × td baseline | d̄²_g, 14 per stream | d̄²_r, one per row (910 per stream) | v6-1 |
| coupling Σ | [B, 7, n_g, 129, 129] fp64, n_g ∈ {1, 2, 5}; saved unpacked under autograd | **[B, 7, n_g, 8,385] packed fp64, n_g ∈ {2, 10}**; only packed Σ_{t−1}, x̃, a, π̄ saved by `CovStep` | v6-5 |
| chain exponential | E = e^{ΔtL} | F = e^{ΔtL} − I, applied by `comp_add` | v6-3, v6-4 |
| rows under `events = channels` | 910 | 1,022 (16 event rows per bin) | v6-7 |
| ring under `key = inverse` | birth context | + birth reading (q̃, ẑ) of both persons, fp16, 96 per seat | v6-8 |
| `regressor = inverse` | — | R's z through P_R ∈ ℝ^{16×32}; x stays 129 | v6-8 |

---

## 2. Code base structure

### 2.1 Modules (EJ1's tree; changed files marked)

```
mapfamily/
  layout.py        Layout; Rows: bins | discounts; C_ev in {0, 8} per person                                  [changed]
  inputs.py        clean(raw, face_present, pop) -> (f, v); where before any cast or filter                     [changed]
  ring.py          segmented block; birth contexts; x-at-birth (coupling); birth reading (key = inverse)        [changed]
  schedule.py      Scheduler; fp64 bucket; expm s per step (s = 5 frames, <= 25 gaps); live twin                [changed]
  lived.py         validity-weighted bin means; event shares (n, N); m = presence x validity x K4 x self_write  [changed]
  keys.py          sparsemax, softmax; Key: encoder | posterior | regressor | inverse                           [changed]
  context.py       build_x(f, v, ev, rd, ...); kappa split by source; LN + MLP 566|582 -> 576 -> 512          [changed]
  singular.py, levels.py, hold.py, fidelity.py, writers.py
  norms.py         running normalisers; chain centre per drawn level; vol x td d2 per row                       [changed]
  numerics.py      comp_add (Fast2Sum, bf16 carry); phi1 (double where); two_rate (double where)                [new]
  expm.py          expm_fixed: increment form, r_max = 20, fp32 deg 8 | fp64 deg 12; returns F                   [changed]
  harness/td.py    td_evidence, err_var, zf (one signature), outlook                                            [changed]
  harness/events.py   event head (EJ3's), shared with ctfamily/                                                 [hosted]
  harness/reading.py  the shared body-map reading R (d = 32, K = 16) and L_pair                                 [new]
  second/size.py   forget_S: two_rate + comp_add                                                                [changed]
  second/cert.py, cause.py, vol.py, spread.py   forgets through comp_add                                       [changed]
  second/voltd.py  clocked X; per-row floor (nu = 1/2); clock = bracket arm                                     [changed]
  second/coupling.py  EJ2's lines; CovStep (packed Sigma, custom backward); cov_per group | person              [changed]
  second/chain.py     EJ5's lines (1), (2); expm_fixed (F) + comp_add; gap_rates incl. leak_only                [changed]
  ckpt.py          run_chunk(step, L, outer, inner); partner stash between segments; reserved rule; display guard [changed]
  core.py          MapCore: map_step (pure)
  config.py        Flags; OperatorRows (u in R^40); supported table; rows.no_place lint                         [changed]
  recipe.py        draws (self_nonarrival), curriculum, K4 phase, pop snapshots, gates, phase 0                  [changed]
  tests/
```

### 2.2 Flags: arms the comparison chooses (one value per run)

EJ1 §2.2's table is kept, except:

| Flag | Values (first is the code's starting value; never an operator row) | Chosen by |
|---|---|---|
| `za_floor` (vol × td) | row \| model \| group \| v4 | `row` against `model` by Rule A; `group` (v5) and `v4` test only |
| `two_rate` (S) | where2 \| minabs \| ef1 | **not an arm**: `minabs` and `ef1` for `nest.ej1`, `nest.ei1` |
| `expm_form` | increment \| uniformised | **not an arm**: `uniformised` is an fp64 test reference |
| `decay_acc`, `decay_dtype` | compensated \| plain; fp32 \| fp64 | **numerics, never loss**: `plain` test only; `fp64` where `num.slow_decay_semigroup` fails |
| `cov_per` (coupling) | group \| person \| group5 \| bin | `group` against `person` by EJ2's / EK2's rule (calibration condition); `group5`, `bin` test only |
| `writers` (coupling) | pooled \| each | EK2 (reserved here) |
| `regressor` (coupling) | projection \| inverse \| events | `inverse`: the one fidelity rule (never loss); `events`: EK2 (J-a) |
| `key` (S, C store off) | encoder \| inverse | the one fidelity rule (never adopted or demoted by loss); χ ∈ {1, 0} and `ctx_other` ∈ {raw, inverse} likewise, reported with route shares |
| `events` (S, C store off) | none \| channels | a hosted arm (EK3 owns its comparison) |
| `ev_target` | share \| lograte | EK3, by calibration of the score, never loss |
| `self_nonarrival` | written \| unwritten | **drawn ½ / ½, reported, never adopted**; "outside every switch" |
| `mom_scale` (chain) | share \| none | EK5 (`none` = EJ5 bit for bit) |
| `gap_rates` (chain) | context \| static \| leak_only | reported side by side, never adopted by loss (EJ5, CCEJ3 ruling 7) |
| `gap_carry` (every setting) | clocked \| blind | `blind` is a **baseline cell**, never adopted (v6-10) |
| `clock`, `read_between`, `guard_slices`, `cov`, `key`(coupling), `lag_basis`, `pull_form`, `aux_coupling`, `m`, `readout`, `coupling_form`, `mom`, `mom_bias`, `expm_path` | as EJ1 §2.2 | as EJ1 |

**Not flags** (operator rows, drawn per stream): as EJ1 §2.2, plus the `nonarrival` code (his event rows; EK3's row). **Not flags and not operator rows:** `hold_stat` (fidelity), `zf_scale` (calibration), the checkpoint structure, `guard_slices`, B (memory), `expm_path`, `decay_acc`, `decay_dtype` (numerics).

### 2.3 Operator rows: u ∈ ℝ⁴⁰ (v9's layout; v6's map)

`OperatorRows` is imported from the harness; v6 keeps only its map from codes to parameters, tested by `rows.u`. **No code has a value chosen here.**

| Slot | v6's map |
|---|---|
| sub-row 1 | {½, 1}: **C:** `hold_stat` {deviation ½, certainty 1} (implementation sub-row, by fidelity); **cause:** EH2's statistic; **td family and vol × td:** own form {frame ½, outlook 1}; **cause × td:** {b̃ ⅓, frame ⅔, outlook 1}; **S, vol, store, coupling, chain, `key = inverse`:** 0 |
| sub-row 2 | td-spread `keep_second`; vol and vol × td `keep_changeability` {lower ½, unchanged 1}; **S and C with `events = channels`: the `nonarrival` code {⅓ his event rows unwritten, ⅔ written with the present clock, 1 written with the session clock}** (v6-9); others 0 |
| `cause_birth` one-hot with value | cause, cause × td: learned / erase / overlay with v = 0.5 + (log₁₀A_rel + 4)/8, diagnostic cell v = 0.25; **chain: `write_depth`** learned ↔ learned, all ↔ erase, top ↔ overlay **(value fixed at 1, unused)**, labelled a sub-row of erasing or overlaying; coupling, `key = inverse`, `events`: 0 (not representable, labelled) |
| floor and pull | floor-on bit; log-rate code {0, 0.380, 1}; `keep_vs_floor` bit; pull-off bit (1 only with floor-on 0); every setting maps the pull-off bit through `pull_means` (coupling: a ≡ 1 on Γ; chain: π_pull = 0; R's constants: not pulled); pull off with floor > 0 raises |
| keep, K4, singular evening, store | as v9; `k4_write` per group {0, ½, 1} at (0.4, 0.2, 0.4); his event rows at the minimum over face, head, voice (v6-7) |

**Never inputs:** `absence_clock` (acts through Δt; inert under `gap_carry = blind`, labelled); `partner_drain`, `drain_depth` and `partner_maps` (live only; `partner_maps` drawn in training only if phase 0 finds partner changes in chained lives, and then at equal shares with no default); ϑ_N (no effect); the loader's pair-level turn labels (`who`, `floor`, `silence_kind`, `bc_a`, `bc_b`), which name situations (`rows.no_named_inputs`). κ_t, the known turn inputs built from both people's live voice activity, is split by source in `build_x` so that `ctx_other = inverse` zeros only his part (labelled).

### 2.4 Tensors (EJ1 §2.4, with these changes)

- every decayed fp32 state tensor x has a carry c of the same shape in bf16 (no gradient);
- vol × td: d̄²_r [B, 910] fp32, no gradient;
- coupling: Γ [B, 7, 130, 129] fp32 (30 MB at B = 64; carry 15 MB); Σ [B, 7, n_g, 8,385] packed fp64 (60 MB at n_g = 2, 300 MB at n_g = 10); filters [B, 2, 65, 4] × (n, d); ring x [B, L_seg, 129];
- chain: U [B, m, 910, 128] fp32 (179 MB at m = 6, B = 64; carry 90 MB); F [B, 14, 128, m, m] per step, recomputed in backward;
- `events = channels`: rows 1,022; event shares (n, N) [B, 2, 7, 8] per closing; event head state (the 8-frame window) [B, 2, 8, 68];
- `key = inverse`: R's reading [B, 2, 48] per step; ring + 96 fp16 per seat per step (+ covered copy under strict K4 readings).

### 2.5 Forward pass (30 lines; every setting and flag)

```python
# B streams; seats 0 her, 1 him; rows (o,h,c) 2x7x(65+C_ev); K=128; J writers; sch: host schedule slice (bucket, s_expm, gap)
def map_step(inp, sch, st, W, cfg):                                    # pure: (inputs, schedule, state) -> (reads, state)
    st = tree_where(inp.reset, W.init_state(), st)                     # a life's birth only; partner stash is host-side in run_chunk
    Z2, cz, ring, xr, kp, kw, E, rt, kb, wp, trk, nrm, aux = st        # cz: bf16 no-grad carries of every decayed fp32 tensor
    f, v = inputs.clean(inp.raw, inp.face_present, W.pop)              # where before any cast; face zeros invalid; no NaN below
    ev = W.events(f, v, cfg) if cfg.events == 'channels' else None     # 16 mark bits from frames t-7..t only (host.marks_causal)
    u = inp.u; lv = cfg.level(u); dt = cfg.step_time(inp.dt, inp.gap, u, W.theta_blind)   # absence clock; blind: learned const on gaps
    kap = trk.levels(lv, u, W.pop); H = W.hold(Z2, kap.h, cfg, u)
    Zb, cz = W.second.forget(Z2, cz, dt, rt, inp.gap, H, E * lv.learned, aux, sch.s_expm, cfg, u)   # increments + comp_add; chain: F
    rec = ring.gather(sch.pos) if cfg.target == 'lived' else None
    hr = W.closing_heads(rec, cfg, u) if rec is not None else None    # weights and inverse-key logits from fp16 birth records (G1)
    rd = W.reading(f, v, u, cfg) if cfg.uses_reading else None         # shared R (key = inverse, regressor = inverse); his: detached
    x = W.build_x(f, v, ev, rd, inp, Zb, hr, sch, kp, kb, aux, cfg, u) # ctx_other = inverse: his raw block, marks, kappa part leave x
    with autocast(bf16): hd = W.heads(W.mlp(LN(x)))                    # the only bf16 region
    hw = tree_where(cfg.strict(u), W.heads(W.mlp(LN(W.build_xw(f, v, ev, rd, inp, Zb, hr, sch, kw, aux, u)))), hd) if cfg.k4_phase else hd
    wr = W.target.writers(hr, sch, Zb, hd, hw, wp, ring, dt, f, v, ev, cfg, u)   # event shares; nonarrival code on his event rows
    zs = td.zf(f, W.second.fast_ref(Zb, wp), W.second.fast_epi(Zb, wp), nrm.alea(cfg.zf_scale), m=wr.m) if cfg.target == 'td' else wr.z_raw
    zo = td.outlook(Zb, wp, hd, nrm) if cfg.target == 'td' else None
    wr = W.sing.apply(wr, zs, zo, kap, lv, cfg, u)                     # keep test first; else off | learned | dilute
    Z1, E = W.second.write(Zb, wr, H, nrm, cfg, u, sch.bucket)         # cert: sliced guard; voltd: per-row floor; coupling: CovStep
    aux = W.second.aux_step(aux, f, v, rd, wr, dt, nrm, lv, cfg, u)    # coupling: F_alpha filters; chain: EJ5's line (2)
    k, q = W.key.read_key(hd, rd, Z1, aux, cfg, u)                     # encoder | posterior | regressor | inverse
    o, va, rho2, kb = W.read(Z1, k, ring, hd, inp, cfg, u)             # line (3) of the setting ((3·i) under key = inverse)
    r = cat(W.Pi[0](o), W.Pi[1](rho2), W.Pi[2](W.second.mread(Z1, q)), W.Pk(kb), hd.c, -1)
    if cfg.target == 'lived':
        ring = W.second.update_fields(ring.append(sch.head, ctx=(hd.c16, hw.c16), x=W.key.x_birth(aux), rd=W.key.rd_birth(rd)), sch, wr, cfg)
    xr = xr.write_inplace(hd.k, inp.step, dt) if cfg.key_ring else xr
    trk, nrm = trk.update(W.second.stats(Z2, wr, H, zs, zo, cfg), u), nrm.update(zs, zo, wr, aux, dt, lv)   # no grad, after the write
    st1 = (Z1, cz, ring, xr, k, sparsemax(hw.l / W.T), E, W.rates(hd, cfg, u), kb, hw.wlog, trk, nrm, aux)
    mu, var = W.rows.h1(o, va, inp.tau_emb)                            # G_tau on bins; A(tau), B(tau) on discounts
    return (r, mu, var), st1
```

**The helpers that changed** (shapes asserted in `shapes.all`):

```python
def phi1(x):                                                           # v6-2: -expm1(-x)/x, double where, safe argument
    sm = x < 1e-4; xs = where(sm, 1.0, x)
    return where(sm, 1 - x / 2 + x * x / 6, -expm1(-xs) / xs)
def two_rate(rl, rz, rg, dt):                                          # v6-2: two analytic branches, one where
    a, d = rl + rz, rg; hi = a >= d
    chi = where(hi, rz * dt * exp(-dt * d) * phi1(where(hi, (a - d) * dt, 0.)), rz * dt * exp(-dt * a) * phi1(where(hi, 0., (d - a) * dt)))
    return expm1(-dt * a), chi, expm1(-dt * d)                         # increments: sigma - 1, chi, gamma - 1
def comp_add(x, dx, c):                                                # v6-4: Fast2Sum; |dx| <= |x| for a decay; c no-grad bf16
    inc = dx + c.float(); s = x + inc
    return s, (inc - (s - x)).detach().to(bfloat16)
def expm_fixed(L, dt, s, gap):                                         # v6-3: returns F = e^{dt L} - I; L Metzler, |entries| <= 20
    dty, deg = (float64, 12) if gap else (float32, 8)
    X = (dt / 2.0 ** s)[..., None, None, None, None] * L.to(dty); I = eye_like(X); G = I
    for n in range(deg, 1, -1): G = I + X @ G / n                      # Horner tail of expm1
    F = X @ G
    for i in range(S_MAX[gap]): F = where((i < s)[..., None, None, None, None], offdiag_clamp0(2 * F + F @ F), F)
    return F.float()
class CovStep(Function):                                               # v6-5: (1·k)/(2·k)'s fp64 block; saves packed only
    @staticmethod
    def forward(ctx, Sp_pk, S0_pk, x, a, pg):                          # [B,7,G,8385] fp64, [8385], [B,7,129], [B,7], [B,7,G]
        Sb = unpack(S0_pk) + a2(a) * (unpack(Sp_pk) - unpack(S0_pk)); u = Sb @ x; lev = (x * u).sum(-1); phi = pg / (1 + pg * lev)
        ctx.save_for_backward(Sp_pk, S0_pk, x, a, pg)
        return pack(Sb - phi[..., None, None] * u[..., :, None] * u[..., None, :]), u, lev
    @staticmethod
    def backward(ctx, gS_pk, gu, glev):                                # identity 30, recomputing Sb, u, lev from the packed inputs
        return cov_adjoints(*ctx.saved_tensors, unpack_sym(gS_pk), gu, glev)
```

**Notes on the pass.**
- Every Python branch is on a run-level flag or a host integer (`sch.bucket`, `sch.s_expm`, `sch.gap`); per-stream choices go through `tree_where`, `where` or masks.
- **Compiled variants captured in phase 0:** the four fp64 bucket sizes × each segment length in use, the two `expm_fixed` paths (fp32 s = 5; fp64 s ≤ 25), the guard's slice size, `CovStep` at n_g ∈ {2, 10}, and the 582-wide `build_x` under `events = channels`.
- The autocast boundary is one line; Γ, Σ, U, M, Λ, the carries and every closed form run outside it.
- The partner stash, when drawn, runs in `run_chunk` between compiled segments, never in `map_step`.

### 2.6 The hosted settings' interface, and the supported combinations

EJ1 §2.6's protocols are kept (`Second`, `Target`, `Rows`, `Key`, `stats`, `centre`, `table_dtype`, `fast_ref`, `fast_epi`, `pull_means`, `aux_step`, `ckpt_sizes`, `u_map`). Changed: `Second.forget` and `Second.write` take and return the carries; `Second.stash(tag)` / `restore(tag)` (host-side, coupling); `Key` gains `inverse` with `rd_birth`; `Layout` gains C_ev; `Lived` gains (n, N) per event row.

| Setting | `second` | `target` | `rows` / `events` | `key` | Lines | Store | Hold | Checkpoint (B = 64, L = 600) |
|---|---|---|---|---|---|---|---|---|
| EF1-S, S/slot | size | lived | bins / none | encoder | (1S), (2S), (3) | off, on | deviation | single 25 |
| EF1-C, C/slot | cert | lived | bins / none | encoder | (1C), (2C), (3) | off, on | deviation or certainty | single 25; A0 two-level 100/25 |
| **S or C, `events = channels`** (new) | size, cert | lived | bins / channels | encoder | as S, C | off | as S, C | single 25 |
| **S or C, `key = inverse`** (new) | size, cert | lived | bins / none or channels | inverse | (1S)/(1C), (2S)/(2C), (3·i) | off | as S, C | single 25 |
| EH2 | cause | lived | bins | posterior | (1·c)–(3·c) | off | implemented | two-level 100/25 |
| EH5-V | vol | lived | bins | encoder | (1·v)–(3·v) | off | implemented | single 25 |
| EH4-V | spread | td | discounts | encoder | (1·t)–(3·t) | — | implemented | single 25 |
| EH4-C, td-C/delta | cert | td | discounts | encoder | (1·tC)–(3·tC); (1C), (2C), (3·tC) | — | implemented; deviation | single 25 |
| vol × td | vol | td | discounts | encoder | (1·tA)–(3·tA) | — | not implemented (0) | single 25 |
| cause × td (EH3) | cause | td | discounts | posterior | (1·x)–(3·x) | — | implemented | single 25 |
| **coupling (EJ2)** | coupling | lived | bins | regressor (simplex, the J1 corner) | (1·k)–(3·k) | refused | not implemented (0) | `person`: single 25; **`group` (10): two-level 100/10, B = 48 expected at home** |
| **chain (EJ5)** | chain | lived | bins | encoder | (1·ch), (2·ch), (3) | off; on as an arm | implemented | two-level 50/7 (m = 6, 8) |
| chain × td (EJ5) | chain | td | discounts | encoder | EJ5's (1·tχ), (2·t), (3·t) | — | implemented | two-level 50/7 |
| N1 nestings | spread or cert | lived | bins | encoder | as EH4 | — | as above | single 25 |

Every L = 1,200 run is two-level (100/10; chain 100/7). The reserved-memory rule (v5-9 with v6-12's display guard) overrides any row. `gap_carry = blind` runs on any row as one baseline cell.

### 2.7 Tests (v9's registry names; v6's new and changed tests)

| Test | Content | Item |
|---|---|---|
| **`voltd.floor_heterogeneous`**, **`voltd.floor_overconfident`**, `voltd.floor_unbiased` | two rows of noise ratio 4 in one group, calibrated, κ ∈ {0.1, 0.5, 0.9}: mean bracket 0 ± 0.02 c_ℓ on both; at p = v/4 the bracket's mean is positive | v6-1 |
| **`s.long_gap`** (extended) | v5's cases, plus **autograd** gradients at a = d and a = d ± 10⁻⁹ against the closed form | v6-2 |
| **`expm.fixed`**, **`expm.deep_leak`**, `expm.grad`, `expm.semigroup` | v6-3's tolerances; the deepest column's per-frame loss within 1 % | v6-3 |
| **`num.slow_decay_semigroup`** | 36,000 fp32 frames against one 1-h fp64 step, every forget, rates at the floor's levels: ≤ 10⁻³ relative; failures switch that tensor to fp64 | v6-4 |
| **`coupling.ej2`**, **`coupling.cov_backward`**, **`coupling.saved_bytes`**, **`coupling.stash_ring`**, `coupling.group_kalman`, `coupling.masked_coverage`, `coupling.ei3_equal_masks`, `nest.eh1c_slot_j1`, `coupling.reset_birth_only`, `coupling.nan_filters` | v6-5 | v6-5 |
| **`chain.ej5`**, `mom.gap_decays`, `mom.mask_zero`, `mom.centre`, `mom.mask_scale`, `chain.s_nest`, `chain.primary`, `chain.mass` | v6-6 | v6-6 |
| **`host.ev_rows`**, **`host.ev_score`**, **`host.ev_share_unbiased`**, `host.ev_nograd_target`, `host.forecast_only`, **`host.nonarrival_mask`**, **`host.marks_causal`**, `guard.marks`, `rows.ev_var_unscored` | v6-7 | v6-7 |
| **`key.nest_encoder`**, **`reading.ej2_corner`**, **`reading.isolated`**, **`reading.psi_cap`**, **`p3.ctx_inverse`**, `guard.ej4_doors`, `guard.coupling_inverse`, **`ring.reading_roundtrip`** | v6-8 | v6-8 |
| **`zf.signature`**, **`rows.overlay_const`**, `rows.u` (the `nonarrival` code and its alias) | v6-9 | v6-9 |
| **`gap.blind_constant`**, **`gap.blind_frames`** | v6-10 | v6-10 |
| **`mem.display_guard`**, `mem.reserved`, `mem.long_run` | v6-12 | v6-12 |
| **`perf.card_timing`** (real iterator, warm cache; fp64 latency) | v6-13 | v6-13 |
| **`data.face_zero_is_invalid`**, `data.nan_free` and `data.invalid_invariant` on the fp64 paths and the event head | v6-14 | v6-14 |
| **`nest.ej1`** | v5 bit for bit under its flags | nestings |
| every other EJ1 §2.7 test | as EJ1 | — |

**Nothing trains until every test passes on the home card in phase 0.** Code tests on synthetic tensors, not experiments.

---

## 3. Shapes, parameters, cost and memory

### 3.1 Parameters

| Setting | Learned parameters | Change against EJ1 v5 |
|---|---|---|
| S, C, td family, vol, vol × td, cause, cause × td | 0.95–1.07 M | none (the floor, the carries and the exponential have no parameter); `gap_carry = blind` adds one scalar |
| **S or C with `events = channels`** | ≈ 1.0 M / 1.05 M | +≈ 30 k (convolution 4.4 k; 16 more `build_x` inputs 9.2 k; W₀ on 112 more rows 14.3 k; L and bias for 16 channels) |
| **S or C with `key = inverse`** | ≈ 1.22 M / 1.27 M | +≈ 0.25 M (G 202 k, Ẽ 33 k, W_q 12 k, constants < 1 k); the equal-parameter EH1-C arm widens the context hidden 576 → ≈ 808 |
| **coupling (EJ2)** | ≈ 0.70 M at EH1's MLP width; ≈ 1.02 M at equal parameters; + 0.25 M for R and 0.5 k for P_R under `regressor = inverse` | `cov_per` adds no parameter |
| **chain (EJ5)** | ≈ 1.26 M (m = 6), ≈ 1.28 M with momentum | none |

Every normaliser, tracker, population table, centre, carry, d̄²_r and provenance sum is a no-gradient buffer.

### 3.2 Compute per frame (both seats, B = 1, forward; multiply-adds)

- S and C: EJ1's 3.8–5.9 M, **plus `comp_add`** (≈ 4 flops per decayed entry: ≈ 0.9 M on two 910 × 128 tensors; elementwise and bandwidth-bound, +4–8 % step time, measured by `perf.card_timing`).
- `events = channels`: ×1.12 on the row-dependent parts, plus the event head (≈ 35 k).
- `key = inverse`: +≈ 0.3 M (inverse 2 × 16 × 32 × 65, pairing 16 generator passes, logits).
- vol × td: unchanged (d̄²_r is one decayed sum per row).
- **coupling:** EJ2's ≈ 4.7 M fp64 per frame per stream at ten groups (CCEJ2), ≈ 1 M at `person`; `CovStep`'s backward recompute +≈ 8 %.
- **chain:** EJ5's 13–15.5 M with `expm_fixed`'s fp32 path at s = 5 (one more 6 × 6 doubling than v5's s = 4, ≈ +0.4 M), `comp_add` on U (+≈ 2.8 M flops at m = 6): **≈ 16–19 M**; gap steps add the fp64 path (degree 12, s ≤ 25: ≈ 37 × 216 ≈ 8 k per matrix, ≈ 15 M fp64 once per gap).
- Range across settings: **1.9–19 M per frame**; every setting is inside a live 10-Hz budget on the Mac.

### 3.3 Memory: peaks and headroom on a 24 GB home card

**The card:** 24 GiB; the CUDA context and a display leave ≈ 22.5 GiB (display attached) to 23.5 GiB (headless) to the allocator. **Reserved** is estimated as allocated × 1.05–1.15 (an assumption, replaced in phase 0 by `mem.reserved`). Private arithmetic, **not evidence**. v6's additions per row: the bf16 carries (half of each decayed fp32 tensor per checkpoint boundary: ≈ 0.47 MB per stream on the map pair, 1.4 MB on U at m = 6, 1.9 MB at m = 8, 0.23 MB on Γ), d̄²_r (negligible), packed Σ, event rows (×1.12 on rows), the stored readings.

| Run (B, L; structure) | Allocated, v6 (GiB) | Reserved, est. (GiB) | Headroom: display / headless (GiB) |
|---|---|---|---|
| S (64, 600; single) | 10.9 | 11.4–12.5 | ≥ 10.0 / ≥ 11.0 |
| C, store off / on (64, 600; single) | 12.1–16.3 | 12.7–18.7 | ≥ 3.8 / ≥ 4.8 |
| C in the K4 phase | 12.3–16.4 | 12.9–18.9 | ≥ 3.6 / ≥ 4.6 |
| td family, vol × td (single) | 9.6–12.8 | 10.1–14.7 | ≥ 7.8 / ≥ 8.8 |
| **A0 (64, 600; two-level 100/25)** | **16.3–18.6** | **17.1–21.4** | **≥ 1.1 / ≥ 2.1**; with a display the 21.0 GiB trigger moves A0 to B = 48 at the upper estimate |
| A0 in the K4 phase (48; two-level) | 14.2–17.9 | 14.9–20.6 | ≥ 1.9 / ≥ 2.9 |
| A0 long (48, 1,208; two-level 100/10) | 16.0–17.4 | 16.8–20.0 | ≥ 2.5 / ≥ 3.5 |
| S / EB1 long (64, 1,200; two-level) | 11.8–13.6 | 12.4–15.6 | ≥ 6.9 / ≥ 7.9 |
| cause (EH2; two-level) | 14.0–15.9 | 14.7–18.3 | ≥ 4.2 / ≥ 5.2 |
| cause × td (single) | 11.5–14.3 | 12.1–16.4 | ≥ 6.1 / ≥ 7.1 |
| vol (`xr` in place; single) | 12.2–16.9 | 12.8–19.4 | ≥ 3.1 / ≥ 4.1 |
| **S or C with `events = channels`** (single) | 12.0–14.6 | 12.6–16.8 | ≥ 5.7 / ≥ 6.7 |
| **C with `key = inverse`** (single; K4 phase) | 12.5–13.8; 14.3–16.5 | 13.1–15.9; 15.0–19.0 | ≥ 3.5 / ≥ 4.5 |
| **the join `key = inverse` + `events = channels`** (C, single) | 13.4–15.0 | 14.1–17.3 | ≥ 5.2 / ≥ 6.2 |
| **coupling, `cov_per = person`** (64, 600; single 25; packed) | 11.6–14.4 | 12.2–16.6 | ≥ 5.9 / ≥ 6.9 |
| **coupling, `cov_per = group` (10)** (64; two-level 100/10; packed) | 16.6–19.4 | 17.4–22.3 | **over the trigger at the upper estimate → B = 48** |
| coupling, `group` (10) at B = 48 | 12.6–14.7 | 13.2–16.9 | ≥ 5.6 / ≥ 6.6 |
| **chain m = 6** (64, 600; two-level 50/7) | 12.9–14.7 | 13.5–16.9 | ≥ 5.6 / ≥ 6.6 |
| chain m = 8 (two-level 50/7) | 15.2–18.0 | 16.0–20.7 | ≥ 1.8 / ≥ 2.8 |
| **maximum at B = 64** | **coupling `group` at 19.4; A0 at 18.6** | **22.3; 21.4** | the rule moves both to B = 48 where they bind |
| **maximum after the rule** | **A0 K4 phase at 17.9; chain m = 8 at 18.0** | **20.6; 20.7** | **≥ 1.8 with a display; ≥ 2.8 headless** |

- **Without the packed backward** the ten-group coupling's plain autograd would hold ≈ 24.8 GB in two-level 100/10 and does not fit (CCEJ2 K3); `coupling.saved_bytes` enforces the packed form.
- **Without the carries** every row is EJ1's minus the stated additions; `decay_acc = plain` is not trained, so the table includes them.
- 40 GB and 80 GB cards hold every run at B = 64 with single-level checkpointing except the L = 1,200 runs (two-level by rule) and the ten-group coupling (two-level by its own fp64 transient).

---

## 4. Training data and objective

- **Data:** the Seamless Interaction train split, 100-ms windows of both people, as the harness's loader provides them: per window both people's 65 live channels (`face_bs` 52, `head_deg` 3, `voice` 9, log(1 + `stt_word_emits`)), `face_present`, the window's Δt and gap flags, the reset at a life's start; lives of 4–40 chained interactions with gaps from the harness's law (0 with p = 0.1, else log-uniform on 10 s – 1 day); validation and test on the harness's split with `eval_disjoint`. Similar real dyadic data could enter only through the same feature pipeline; none is booked. **No data was opened for this file.**
- **Input validity (v6-14):** every channel is cleaned before any filter, convolution, normaliser, cast or target; invalid frames (NaN pitch, a missing voice block, absent face, whose zeros are values) are "not seen" (m = 0 on that channel), never zero-valued observations.
- **Objective:** the harness's L_total on every setting: the per-horizon Gaussian negative log-likelihood of both people's future features over the seven windows (μ, σ² from line (3) of the setting), the VIB term, the K4 terms with shares (0.4, 0.2, 0.4) and the word clause at factor 1, (iii)'s two labelled forms; **plus, only where hosted:** the Bernoulli frame term L_EV on event rows under `events = channels` (replacing the Gaussian term there); **one** pairing term α_s L_pair = −α_s Σ log 𝒩(y^her_t; Σ_k q̃_k G_k(ẑ^her), σ²) **on her own present frames only** under `key = inverse` or `regressor = inverse`; and nothing else.
  - **No objective term rewards his expressions.** His future features and his event shares are forecast targets, scored symmetrically with hers; no term rewards any change in what he expresses or how often he changes; no coupling, key, reading, depth, momentum or certainty is a loss target. His frames never train R (`inverse_grad = self`).
  - The chain's probes are trained only by their own losses on stop-gradient h and reach nothing (`guard.probe_grad_zero`).
- **Why this objective makes the state carry what brief.md's Principles ask** (EJ1's argument, extended): the only path from a pair's earlier history to a forecast now, beyond the context MLP's recent window, is the second state. A likelihood over 0.1–60-s horizons, after gaps and across chained interactions, pays the map for holding this pair's own regularities where the population's W₀ predicts worse (Principle 2: structure learned, nothing named); pays certainty for calibration; pays the coupling for slopes of one person's next moves on the other's recent movement (two models as one dyadic system); pays the chain for content that outlasts its cause (timescales from reflex to temperament); pays event rows for when learned changes come in each window (timing, without naming a change); and, under `key = inverse`, makes the map's address a reading of both people **in her own body's coordinates**, trained only on her (Principle 3's strong form at `ctx_other = inverse`). Principle 6 holds because nothing is maximised: every quantity is a forecast of both people.
- **What is learned across gaps, and what is not** (CCEJ2 K1; the EK brief's data fact), **labelled "synthetic gap law":**
  - State is carried and detached across 60-s chunks (L = 600); a gap is one step inside a chunk; about one chunk in four contains a gap step.
  - **Whether carrying helps** is scored: retention at a gap step is a differentiable function of the rates, and every carried value's forecast after the gap pays for it.
  - **How retention should depend on the gap's length is not identifiable:** gap lengths are drawn independently of the recordings, which carry no dates. Every Δt-shape across gaps is **set by construction** (exponential decays, the chain's exponential, the floor's half-lives, the filters' α^{Δt}); `gap_carry = blind` (v6-10) is the baseline that shows whether anything beyond "carry" was gained.
  - **The write side** is credited for what survives a gap only through writes in the same chunk before the gap (≤ 60 s; ≤ 120 s in the L = 1,200 runs); slow rates beyond a day are "initialisation, plus floor row, plus ≤ 120 s of pre-gap credit", labelled so; the gap-chunk gradient share is logged per slow head.
  - His not returning between sessions is not representable in training (gaps are synthetic; the event model's clock never runs over them), labelled beside `omission.stings`.

---

## 5. Recipe, gate, budget and rules

### 5.1 Recipe (EJ1 §5.1 kept; changes)

1. **Phase 0 (≈ 1.5–3 GPU-hours on the home card):** every test of §2.7 on the actual card; `mem.reserved` per run type after pre-warming every varying shape (including `CovStep` at n_g = 10 and the 582-wide `build_x`); `mem.display_guard`; **`perf.card_timing` on the real iterator** (κ̂_type, GPU-busy share, fp64 latency of both fp64 paths); `num.slow_decay_semigroup` (which tensors, if any, fall back to fp64); the deterministic bit-for-bit tests; `iter.partner_changes` (the harness's).
2. **Curriculum (first 15 %):** operator rows drawn without keep codes; trackers, d̄²_r and the centres fill; first population snapshot at 10 %.
3. **Main phase:** keep codes and every operator row drawn per stream (the harness's draws, the `nonarrival` code on `events` streams, `self_nonarrival` ½ / ½); `hold_stat` ½ / ½ where hold is on; `cov_per` and `write_depth` as their owners and the harness draw them.
4. **The K4 phase:** as the harness.
5. **Optimiser and precision:** AdamW, the harness's schedule; bf16 only inside the MLP; fp32 state with bf16 carries; fp64 for C's packed rows, the coupling's Σ, `expm_fixed`'s gap path and any tensor `num.slow_decay_semigroup` sends there; clipping at the harness's norm; B = 64 (48 by the memory rule), L = 600 (long runs 1,200).

### 5.2 The gate (20 % of a full run, every supported setting)

As EJ1 §5.2, with:
- **alive:** no NaN or infinity anywhere, over the gap steps too; ν ≥ 1; τ₁ ≤ 0.3 s; the share of generator entries above 0.9 r_max logged (r_max fixed at 20);
- **vol × td:** the bracket's mean per row group under `za_floor` row and model; `voltd.floor_bite` per level;
- **coupling:** `coupling.masked_coverage` on held-out streams per group; `cov_per` by EJ2's / EK2's calibration rule;
- **chain:** the gap-decay check; the momentum's mean input per row group ≈ 0 at the stream's level;
- **`events = channels`:** the event rows' calibration (mean p̂ against the realised share per bin, per seat);
- **`key = inverse`:** at least two effective modules in R (EJ4's alive condition); ψ at its cap ≤ 1 % of frames;
- **`gap_carry = blind`:** its cell's loss beside the clocked arm, per family;
- the measured reserved peak against §3.3, and κ̂_type against §5.4.

### 5.3 Baselines

The harness's: A0, A4 / A4′, A1 / A1′, A8, EB1's no-map reader, GRU and LSTM of matched size, S4D-style and Mamba-style SSMs of matched size, linear attention and DeltaNet / gated delta (the GDN nesting), the persistence and per-stream mean forecasters. **Per family, the gap-blind cell (`gap_carry = blind`).** For the coupling: EH1-C at equal parameters, the static population local projection, the J1 corner. For the chain: EH1-S, EH1-S at matched parameters. For `events = channels`: EH1 at C_ev = 0 (its booked run), the standalone event model's timing score at EH1's bins on the same frozen event head. For `key = inverse`: EH1-C at equal parameters (context hidden widened), χ = 1 against encoder. Every entrant and baseline sees the same data, loss and operator-row draws.

### 5.4 Budget in both hardware classes (GPU-hours; private arithmetic, not evidence)

**Data-centre class** = A100-80G-class hours. **Home card** = one 24 GB consumer card (RTX 3090/4090 class): × κ = 1.3–2.0 (1.6 central), replaced per run type by κ̂_type from phase 0; fp64-heavy runs may exceed 2.0 (the ten-group coupling: κ ≈ 2.6–3.0, CCEJ2).

| Item | Data-centre class: range (central) | Home card: central × 1.3 / 1.6 / 2.0 | Home card: full span |
|---|---|---|---|
| P1 v5 (EJ1) | 38.9–71.5 (55) | | |
| + `comp_add` on every forget (+4–8 % of step) | +1.5–4.5 | | |
| + the P1 gap-blind cell | +3.0–4.0 | | |
| + phase-0 additions (real-iterator timing, new tests) | +0.2–0.5 | | |
| **P1 v6 total** | **43.6–80.5 (≈ 62)** | **81 / 99 / 124** | 57–161 |
| **coupling hosted, EJ2's full set** (CCEJ2's N3; ×1.15 for B = 48) | ≈ 45–70 (56) | at κ 2.6–3.0: **≈ 167–193** | 135–242 |
| coupling lean (`person`) | ≈ 17–29 (23) | 30 / 37 / 46 | 22–58 |
| **`events = channels` hosted** (3 runs; EJ3 / CCEJ2) | ≈ 18–30 (24.5) | 32 / 39 / 49 | 23–60 |
| **`key = inverse` hosted** (EJ4's §12.4) | 20–35 (28) | 36 / 45 / 56 | 26–70 |
| `key = inverse` lean | 12–21 (17) | 22 / 27 / 34 | 16–42 |
| **chain hosted** (CCEJ2's N6) | ≈ 70–90 (82) | at κ_chain 1.5–2.0: **123–164** | 105–180 |
| chain lean | ≈ 27–45 (35) | at κ_chain 1.5 / 1.6 / 2.0: 53 / 56 / 70 | 41–90 |
| gap-blind cells for the four hosted families | +8–16 (12) | 16 / 19 / 24 | 10–32 |
| store tier, if its gate fires | +22.5–41.0 (32) | 42 / 51 / 64 | 29–82 |

- **This file's own runs (P1 v6) take ≈ 4.1 days on the home card at κ = 1.6** (3.4–5.2 at 1.3–2.0), ≈ 2.6 days on a data-centre card.
- **For scale only, not a choice:** P1 v6 with every hosted family at its full set (coupling, events, key, chain) and their blind cells is ≈ 265 data-centre GPU-h central, ≈ 480–500 home GPU-h (≈ 20–21 days) once the coupling's fp64 factor is included; P1 v6 with the lean coupling, events, the key's lean set and the chain's lean set is ≈ 174 central, ≈ 280 home (≈ 12 days). The sets the critics proposed are priced side by side in EK6; **which runs are made is the harness's and the operator's**; nothing here chooses.
- The hosted families' budgets are their owners' (EK2–EK5) to re-price; the figures above are EJ2–EJ5's as re-priced by CCEJ2, with v6's changes (packed Σ, ×1.15 for B = 48, the fixed r_max, `comp_add`) noted.

### 5.5 Rules

EJ1 §5.5's rules 1–12 are kept, with these changes:
- **Rule 4 and rule 5** (calibration; memory) extend to `decay_acc`, `decay_dtype` and `ev_target`: never chosen by loss.
- **Rule 13 (new):** Principle-3 arms (`key`, χ, `ctx_other`, `regressor`) follow the harness's one fidelity rule: strong form kept by fidelity, weak form reported with its price, never adopted or demoted by loss.
- **Rule 14 (new):** baseline cells (`gap_carry = blind`) and reported arms (`self_nonarrival`, `gap_rates`) are never adopted.
- **Rule 15 (new):** headless is a precondition of the home run; with a display the B = 48 trigger is 21.0 GiB.

### 5.6 Logs (added to EJ1's)

`voltd.floor_bite` per row group and level; which tensors run fp64 after `num.slow_decay_semigroup`; `CovStep`'s saved bytes; the coupling's per-group coverage; the generator entries above 0.9 r_max; event rows' calibration per bin; R's effective module count and ψ's cap share; the share of frames where `ctx_other = inverse` removes his marks; **H1 at every level in every setting**, the hosted joins included; the gap-blind cell beside each family; the gap-chunk gradient share per slow head.

---

## 6. Comparison with existing operations

| Operation | What it keeps | Where this code base agrees | Where it differs |
|---|---|---|---|
| **Attention** | every past token, read by similarity | the store's read is attention over stored records; under `key = inverse` the address is a soft assignment over learned templates | the map, the coupling and the chain are fixed-size states written online; past moments are forgotten unless kept; reads carry a variance; constant cost per frame |
| **SSMs (S4, S4D, Mamba)** | a linear state with learned, input-dependent decay | every forgetting is an exact-in-Δt learned decay; the chain is a positive Cauer-form diagonal SSM for fixed couplings, with `expm_fixed` as its zero-order hold | the state is a key-addressed table written by error correction; certainty, causes, changeability, joint covariances of slopes, event rates and depth are second states an SSM does not carry; **v6's compensated decay makes slow rates exact in fp32, a numerical property SSM kernels usually get by parametrising log-rates and computing in higher precision** |
| **Linear attention, fast weights, DeltaNet, gated delta, Longhorn** | an associative matrix written by outer products | (1S) is a gated delta rule (GDN nestings exact); (1C) its Kalman generalisation with joint writers; (1·k) a recursive-least-squares fast weight (the mesa layer's family, from memory) | per-entry precision, per-validity-group joint covariance, cause filing, changeability, TD over discounts, depth; event rows give the map a timing likelihood no fast-weight layer has |
| **LSTM / GRU** | a gated vector state | gates on retention and write play that role | the state is addressed by a learned sparse key, a regressor or her body's reading, so one context's write does not move another's entries; every rate is exact over gaps |
| **NTM / DNC** | external memory with content and location addressing | content-addressed slots; the store is an append-only external memory | no location heads or link matrix; writes are statistical updates, so each entry means something (a mean with a precision, a slope with its covariance, an event share) |
| **Kalman and Bayesian fast weights** | a posterior over weights | C is the exact J-writer joint step with the leave-one-out marginal; the coupling is the matrix-normal RLS exact per validity group | `CovStep` is the standard information-to-covariance downdate with its adjoint written in closed form, so the fp64 posterior trains on a consumer card |
| **Volatility models (HGF)** | a changeability level above the content | vol and vol × td are HGF levels 2–3 on a key-addressed table | v6's vol × td floors each row on its own baseline, so changeability moves relative to that row's usual surprise |
| **Marked point processes, discrete-time hazards** | event intensities | `events = channels` is a grouped-time Bernoulli hazard per bin whose linear predictor is a key-addressed map entry | the map binds contexts to future event shares; it has no flow state between bins (the standalone event model keeps that) |
| **Mixtures of factor analysers, MOSAIC** | a recognition by soft responsibilities over templates | R is MFA's posterior-mean recognition, tempered (power posterior), with precision normalised over present channels | trained only on her frames and used to read him, so his state enters her map's address in her body's coordinates; no entrant elsewhere does this |
| **Benna–Fusi chains** | a ladder of coupled variables per synapse | the chain is that ladder under every association | trainable, exact over gaps in fp64 and exact per frame in fp32 through F and `comp_add` |

The nearest single operation is still a gated delta network whose write is a Kalman step with joint writers and whose slots carry precision. v6 adds no new state type; it makes the existing ones exact where v5 was not (slow decays, the tie, the floor) and lets two owners' joins (timing as rows; the address read through her body) run on the same lines.

---

## 7. G1–G5 and H1–H3, as the record defines them

CCEF3's G1–G5 and CCEG3's H1–H3, cited as written; EJ1 §7's table holds for S, C, cause, vol, td family, vol × td, cause × td, coupling and chain. Added columns:

| Item | `events = channels` | `key = inverse` |
|---|---|---|
| **G1** "off" means no learned per-moment weight reads the written moment's own size | met: weights recomputed at closing from the stored birth context; the marks at t are **context** (CCEJ3 ruling 4), causal by `host.marks_causal`; the moment's own future marks are its target, never read by its weight | met: logits recomputed at closing from the stored birth reading and context; the reading is of frames at birth, never of the target |
| **G2** a content-selecting gate's neutral value at "off" | none | the key is an address, not a gate (labelled, as EJ4's q) |
| **G3** the joint rule | as S / C | as S / C |
| **G4** one keep code, one meaning of level | as S / C; the `nonarrival` code is its own sub-row | as S / C |
| **G5** the size-and-persistence column | as S / C on feature rows; on event rows a moment born at a change lasts as long as any moment (no selection unless `writer_times = events`, EK3's arm: "only moments born at a change are written, at every level") | as S / C; the box of EJ4's slots does not apply (no carried z) |
| **H1** rate heads see the present innovation at "off": logged | logged at every level, with the 16 mark bits | logged at every level |
| **H2 / H3** | as S / C | as S / C |

**Bounds under their own names:** B-floor (retention ≥ r_min at each floor level; exact everywhere, now also per frame in fp32 through `comp_add`); B-dilute (z_f, ς̃ on Z, H_ℓ in the coupling, ς in the chain); B-hold (held entries frozen where implemented).

**Size against persistence, changed rows** (EJ1 §7.1 otherwise holds):

| Setting | off | learned | dilute at ℓ | keep (n) | keep with hold |
|---|---|---|---|---|---|
| **vol × td (v6)** | a surprise moves A with learned sign, measured against **that row's own** running baseline where the floor binds (it binds only on gross over-confidence); clocked by κ² ∝ φ^TD | as off, Student-t evidence, centred | (ς̃Z)² ≤ ℓ²; centred at c_ℓ | as vol | not implemented |
| **coupling (EJ2)** | as EJ1 §7.1, per validity group | π × ς with ς on the group-pooled statistic | H_ℓ caps each row at ℓ predictive SDs | n·π, ageing at a | not implemented |
| **chain (EJ5 line (2))** | as EJ1 §7.1; h's input is centred on the stream's own level's capped input, so a cap does not move h by itself | = off | as EJ1 | as EJ1 | held entries frozen |

None of this decides a switch. Each entry is the operation's law, chosen by the comparison.

---

## 8. Configuration table (operator rows; none decided here)

Every row is drawn per stream in training where the harness draws it, and set by the operator live. **No row has a default here; none is chosen; none is labelled as chosen.**

### 8.1 Rows the code base implements

| Row (the record's name) | Levels (as recorded; none chosen) | Code path in v6 |
|---|---|---|
| **The singular evening: `innovation_bound`** | off; learned; dilute at 8, 4, 2; `discount` at ℓ (labelled, not drawn) | ς, ς̃, H_ℓ (coupling), ς (chain), ς on event sizes (event head); the centre where squared |
| **`keep_singular`** and the keep criterion | unset; level × budget; criterion common / own; `keep.decay` ages / exempt; hold; sub-rows 1 and 2 (§2.3) | `singular.py`, `hold.py`, `levels.py`, the store |
| `keep_vs_drain` | exempt; reaches | live only |
| **Permanence floor** | none; 1 per week; 1 per day; 1 per hour (with half-life, one-month and one-year columns) | r_min on every rate; **exact per frame in fp32 through `comp_add`**; under `gap_carry = blind` the live columns are not readable (labelled) |
| `keep_vs_floor` | exempt; reaches | `forget`, `hold.py` |
| **The prior pull on means** (the joint (pull, floor) row) | on; off; drawn as the harness draws its cells | `pull_means` in every setting (coupling a ≡ 1 on Γ; chain π_pull = 0; R's constants are parameters, not pulled); pull off with floor > 0 raises |
| **Erasing or overlaying** | erase; overlay; per entrant through store, keep, `cause_birth`; **`write_depth` {top, all, learned} in the chain, a labelled sub-row** | in place everywhere; **overlay where a second place holds the other version (store records, cause births; the chain's depth approximately, at `readout = top`; a blend at `sum`); hold alone is protection, not overlay** (v6-11); **not representable in the coupling, `key = inverse` or `events = channels`** (labelled) |
| **`cause_birth`** | learned; erase; overlay at A_rel (scored at 10⁻³, 1/16, 1/4, 1); the diagnostic cell A_rel = 10⁻⁶ reported beside, never a level | `second/cause.py` |
| **K4 and its readings; K4b** | D172; (i); (ii-a); (ii-b); (iii)-kept; (iii)-excluded; the broader modifiers; `k4_write` per group {0, ½, 1} at **(0.4, 0.2, 0.4)**; K4b coincides with `k4_write` at 0 with his groups still conditioning c | c_w recomputed at closing; coupling x_w, c_w; chain h_w; **event marks for c_w from his covered input; his event rows' write at the minimum of his groups' factors; R's write-key reading with his covered groups out of v** |
| K4's word clause | w-L; w-V, both met at `k4_write[words]` = 1, because nothing credits an act; 0 is the broader third reading, labelled | as the harness |
| **`own.time`** | `absence_clock` raw / warped / stopped; `.sensed`; `gap_replay` budget {0, ¼, ½, 1} | Δt in every `forget`; the chain's consolidation runs on that clock across an absence (`gap_rates` {context, static, leak_only} reported beside, "chosen at the raw clock only; not a reading of `own.time`"); **the coupling's lag filters decay over the clocked Δt and fade toward the population mean** (v6-11); inert under `gap_carry = blind` (a baseline, labelled) |
| **`mourn.drains`** | `partner_drain` none / rate / full; `partner_maps` one / per partner; scope sub-rows per entrant (`drain_changeability`, `drain_precision`; coupling {whole state; his rows and his regressor block}; chain's `drain_depth` {all, top}, a labelled sub-row) | live only; `partner_maps` drawn in training only if chained lives change partner (phase 0), then at equal shares; the stash runs host-side between segments; no state resets at a new partner |
| **`omission.stings`** | off / on; stance rows; **`nonarrival` (EJ3's sub-row, EK3's levels)** | **`events = channels` only:** the `nonarrival` code on his event rows (v6-7: "his event rows written", with present or session clock, plus the feature rows' innovations; "his event rows unwritten", feature-level non-arrival written as in every map entrant; "beliefs only for feature channels: not representable in the hosted arm"); her event rows by `self_nonarrival`, "outside every switch"; **every other setting: no place** (§8.2) |
| ϑ_N (`need_acts_stored`) | realised; need-free; mix | **no effect** in every setting (no generator of her own acts; R generates her features, not acts) |
| **`seek.forecast`** | off (the direct effect); on (the total effect) | **no place; every route to the forecast handle guarded** (§8.3) |

### 8.2 Switches with no place in any setting here (kept)

EH1 §8.1, verbatim: "**Switches with no place in any setting here:** `ache.ages` (beyond `keep.decay`), `detach`, `letgo.*`, `hostile.binds`, `protest.valued`, `bond.any`, L25, `omission.stings`, `attn.feeds`, `disclose.valued`, K4b beyond conditioning, K9/Q36, `send_snippets`, the habit exponents, guests' templates and the prior pull on means. They are listed so that nobody assumes they are wired."

- **Source of truth:** the harness's switch table (v9 §6.11, v10 when it lands). Three updates since EH1, each from the record and none a choice here: **the prior pull on means has a row** (the joint (pull, floor) row, §8.1); **L27** is no place, with handle rows only; **`omission.stings` has a drawn sub-row in one hosted setting only** (`events = channels`, EJ3's `nonarrival`, his event rows), and no place in every other setting.
- **No place in v6:** `hostile.binds`, `bond.any`, `detach`, `letgo.operator` (and `letgo.floor`), L25, L27, `protest.valued`, `ache.ages` (beyond `keep.decay`), `omission.stings` (outside `events = channels`), `attn.feeds`, `disclose.valued`, K4b beyond conditioning, K9/Q36, `send_snippets`, the habit exponents, guests' templates, and the harness's further no-place rows (`depth.zero_sum`, `depth.falls`, `hurt.avoid`, `repay.binds`, `words.return`, `favour.charge`, G.reference, G.clock, visible flush, holding-primes, the not-harm test's strictness, AB4's return window, the 2 % lever bar, the closing certainty, and the rest the harness marks no place). **`rows.no_place`** checks that none of them has a config entry, a slot, a flag or a code path (with `omission.stings`'s one hosted sub-row whitelisted by name).
- **Placement sentence (CCEJ3 minor 4; wires nothing):** in every setting that writes by innovation, **a predicted movement that does not come is written as an ordinary innovation; no row separates it.** So "no place" for `omission.stings` there means "not separable", not "not written".
- **Placement facts recorded by the hosted files, not places:** EJ2's her → him block sits near `detach`'s recorded reading (logged only); EJ5's slow integrator sits near `ache.ages`; R generates her features near ϑ_N's site. v6 wires nothing to any of them.

### 8.3 `seek.forecast`: every route to the forecast handle, guarded

No setting scores, ranks or chooses an act. Every route is private to its module, and every guard carries one label: **"encodes no act path; broader than off; not the record's direct-effect form."**

| Route | Where in v6 | Test |
|---|---|---|
| R1–R6 | every setting (external input; state consumers; gradient from an act path; counterfactual key; counterfactual code; altered-input passes) | `guard.no_external_input`, `guard.consumers`, `guard.probe_grad_zero`, `guard.no_counterfactual_key`, `guard.no_counterfactual_code`, `guard.no_altered_passes` |
| R7, R7-d (coupling) | the read at a substituted her-block of the regressor; the logged direction quantity | `guard.coupling` |
| **R7-i (coupling, inverse)** | his forecast differentiated through R to her frame, or G_k at a counterfactual point to choose a frame of hers | `guard.coupling_inverse` |
| **R8-h (`events = channels`)** | the read at a context whose mark bits of hers are substituted | `guard.marks` (no public caller of `build_x` with substituted marks) |
| **R8′ (event head)** | a change of hers withheld, moving her own non-arrival (standalone; hosted: her event rows' write under `self_nonarrival`) | `guard.marks`, EK3's TE17 |
| **D7, D8 (`key = inverse`)** | a counterfactual frame of hers → R → the key → his rows; G_k(z′) → a frame of hers → the key (planning through her generator) | `guard.ej4_doors` |
| **D9** | the route-share removal passes (his channels absent; never hers altered), evaluation module only | `guard.no_altered_passes` |
| Chain routes, **R-χ5** | the depth head at a counterfactual context; h and the probes at counterfactual inputs; **the step at a counterfactual Δt** (Δt only from the schedule; `expm_fixed` and the forgets private; under `blind`, Δt_blind is a parameter with no public caller) | `guard.chain`, `guard.chain_dt` |

D6 (a counterfactual z^∘ in his seat's context, EJ4's order 2+) has no path in the code base: the map hosts no carried z (labelled).

---

## 9. Hosted settings: what each file owns

| Setting | Owner of the mechanism | Owner of the code path in v6 | What v6 changed in it |
|---|---|---|---|
| cause, vol, td-spread, td-C/slot | EH2, EH5, EH4 | `second/*.py` | forgets through `comp_add` |
| td-C/delta, vol × td | the code base | `second/cert.py`, `second/voltd.py` | per-row floor (ν = ½) |
| cause × td | EH3 | `second/cause.py` | `comp_add` |
| **coupling** | **EJ2, deepened by EK2** | `second/coupling.py`, `keys.py` | EJ2's lines as written; ten groups; `CovStep`; host-side stash; R shared |
| **chain, chain × td** | **EJ5, deepened by EK5** | `second/chain.py`, `expm.py` | EJ5's line (2) as written; one `expm_fixed` returning F; `comp_add`; `gap_rates` with `leak_only` |
| **`events = channels`** | **EJ3, deepened by EK3** | `harness/events.py`, `layout.py`, `lived.py` | hosted; share target; L_EV; `host.marks_causal`; the `nonarrival` code scoped to his rows |
| **`key = inverse`** | **EJ4, deepened by EK4** | `keys.py`, `harness/reading.py` | hosted; the shared reading R; `ctx_other = inverse` with κ split by source |

**The owner's file governs** (CCEJ1 EJ1-m3): each owner's later file may change its lines; the interface (§2.6), the shared functions and the primitives (`expm_fixed`, `comp_add`, `inputs.clean`, R) do not change without a v7. If EK2–EK5 settle a different main arm or form, the module behind the interface changes, its bit-for-bit test (`coupling.ej2`, `chain.ej5`, `host.*`, `key.*`) moves to the new reference, and its count is the owner's.

---

## 10. Ablation predictions (stated before any run; not evidence)

1. `za_floor = group` (v5) against row: under `group`, A on the quieter channels of a row group sits at floor_𝒜 whatever their changeability; under `row`, A's distribution over quiet channels has spread and `voltd.floor_bite` is near 0 on calibrated rows.
2. `decay_acc = plain` against compensated (diagnostic only): over a live hour, entries whose rate is slower than ≈ 40 days do not decay at all under `plain`, and 3-day rates decay ≈ 5–7 % fast; training loss differs by less than seed noise (chunks ≤ 60 s).
3. `expm_form = uniformised` against increment (diagnostic only): the chain's deepest level leaks about twice its learned rate per frame under `uniformised` in fp32, so its learned leak is biased slow.
4. `cov_per = person` against group: the read is over-confident on rows whose group is sparsely valid (mean z² above 1.25 on f0 rows) under `person`; within the band under `group`.
5. `gap_carry = blind` against clocked: if the clocked forms beat the blind cell only by the forgetting at frame rates, the loss difference concentrates in the first seconds after a gap and does not grow with the drawn gap length; the report then says "carry learned, Δt-shape by construction".
6. `ev_target = lograte` against share: event rows in bin 1 carry a two-point target under `lograte`; their calibration (mean p̂ against the realised share) is off at short horizons and on target under `share`.
7. `key = inverse` (χ = 1) against encoder: differences appear where his frames carry little but her body map separates them (a reading close to one of her templates), at 1–15-s horizons; at χ = 0 with `ctx_other = inverse` the route shares show his frames reaching the map only through R.

---

## 11. Ingredients, and what was left out

**Used** (cited to the X-files, as EJ1, EJ2–EJ5 cite them): A7 (stored records re-encoded at use); B2 (the map family); B7 (a gap is one step: every closed form, `expm_fixed`); B10 (divisive normalisation by a pooled lived scale: z_f's normaliser, the centres, d̄²_r); B11 (the bounded-influence weight); X3 A1 (memory that carries its precision); X3 A2 (a stable multi-timescale generator by sign structure: L's Metzler form); X3 B5 (learned forgetting hazards); X3 D1 and X2 I32 (multi-horizon likelihood of both people); X1 S1 (a joint dyad state: the coupling); X1 U4 and X2 I3 (influence both ways, signed); X2 I4 (a spectrum of learned timescales); X2 I5 (population slow weights plus a per-person fast state); X1 S5 (a Benna–Fusi chain); X1 U2 (the yield); X2 I19 (consolidation gated by context); X3 C4 (affect as reads of the operation: probes, labelled probes); EI4's and EJ3's learned events (the event head, the grid likelihood); EI5's and EJ4's inverse of her own generator (R); D1, D6, A6, A8/A9 as EJ1.

**Primary sources for the new numerics, from memory and said so:** Kahan (1965), "Further remarks on reducing truncation errors" (compensated summation); Dekker (1971), "A floating-point technique for extending the available precision" (Fast2Sum); Higham (2002), *Accuracy and Stability of Numerical Algorithms*, ch. 4 (the compensated-summation bound); Moler and Van Loan (2003) and Higham (2005) on scaling and squaring; Higham (2008), *Functions of Matrices* (squaring in increment form, computing e^A − I without forming e^A); Ghahramani and Hinton (1996), mixtures of factor analysers (the form of R); Giles (2008) and the matrix-calculus adjoint of a rank-one downdate (identity 30 is derived here). Nothing in the lines rests on these beyond the stated identities.

**Left out:**
- a learned floor ν or a learned centre (either would make calibration a loss question);
- fp64 for every state tensor (2× state memory; `comp_add` gives the semigroup at bf16-carry cost, and fp64 stays the fallback by test);
- recomputing his marks from his reading under `ctx_other = inverse` (a new convolution over a nonlinear reading);
- a carried reading z inside the map or the coupling (a fourth assignment);
- per-row covariance in the coupling (≈ 7.8 GB per boundary);
- coupling × chain, coupling × td, coupling with the store, chain × cert / cause / vol, chain × td with momentum (each a fourth assignment);
- any mapping of a no-place switch onto an existing row (§8.2).

---

## 12. What could reach Claude

Nothing from this file. No fixed text for Claude is proposed. No number, slope, depth, momentum, probe, event share, reading, template or label from any state is written into a prompt; the forecast handle has no public door in any setting (§8.3).

---

## 13. Objection table: every EJ critic objection against EJ1, with where each repair sits

| Source | Objection | Repair | Where |
|---|---|---|---|
| **CCEJ1 EJ1-S1** | vol × td's floor uses the row group's baseline, so on quieter rows a calibrated model is pushed to floor_𝒜 | each row floored on its own running baseline at ν = ½; `voltd.floor_heterogeneous`, `voltd.floor_overconfident`, `voltd.floor_bite`; identity 23 restated as 23′ | v6-1; identity 23′; §2.7 |
| **CCEJ1 EJ1-m1** | "any subgradient convention" is false at a = d | χ as two analytic branches under one `where` with safe arguments; φ₁ by double `where`; `s.long_gap` compares autograd at the tie | v6-2; identity 22′; `two_rate`, `phi1` |
| **CCEJ1 EJ1-m2** | slow per-frame decays drift in fp32; two `expm_fixed` primitives under one name | one `expm_fixed`, EJ5's increment form, r_max = 20 and one s rule, returning F; every per-frame forget as an increment with `comp_add`; `num.slow_decay_semigroup` with an fp64 fallback; `expm.deep_leak` | v6-3; v6-4; identities 26′, 29 |
| **CCEJ1 EJ1-m3** | the hosted lines are not the owners' (five groups; half-centred momentum) | EJ2's (1)–(3) with ten groups and EJ5's line (2) as written; `coupling.ej2`, `chain.ej5` bit for bit; "the owner's file governs" in §9 | v6-5; v6-6; §9 |
| CCEJ1 EJ6-m1 (binding the code base) | three files, three main arms for coupling | `cov_per` ∈ {group (EJ2's ten), person}; the main arm is the owner's; `group5` a test path | v6-5; §2.2 |
| CCEJ1 EJ6-m3 (tests owed by EJ1) | `voltd.floor_heterogeneous`, autograd at the tie, `num.slow_decay_semigroup` | all three written, plus the hosted families' tests the code base runs | §2.7 |
| CCEJ1 J-b, EJ2-m2, EJ4-m2 | one reading for two uses; the join's count stated once | R as one harness function and one trained body map; counted inside (3·i): 500 / 419 | v6-8; count table |
| CCEJ1 EJ3-m2 and J2 | the event-row target is Jensen-biased and two-valued in bin 1 | the frame share with evidence ∝ N; the Bernoulli frame term; `host.ev_share_unbiased` | v6-7; identity 32 |
| CCEJ1 EJ4-m1 | the tempering ceiling can be colder than Bayes on masked frames | ψ ∈ [1, min(ψ̄_s, F̄_v)] inside R; `reading.psi_cap` | v6-8 |
| **CCEJ2 EJ1-1 (K2)** | the fp32 exponential leaks at the slow end | EJ5's increment form; one r_max; `expm.deep_leak` | v6-3 |
| **CCEJ2 EJ1-2 (K3, K4)** | the coupling's `group` row cannot be met; "group" means 5 or 10 | `CovStep` saving packed Σ (identity 30, `coupling.saved_bytes`); EJ2's ten groups; memory row 16.6–19.4 at B = 64, B = 48 expected at home | v6-5; v6-12; §3.3 |
| **CCEJ2 EJ1-3** | A0 headroom 1.4 GiB at the top estimate with a display | headless a stated precondition; with a display the trigger is 21.0 GiB (`mem.display_guard`) | v6-12; rule 15; §3.3 |
| **CCEJ2 EJ1-4 (K5)** | `zf`, the overlay constant and the non-arrival code cross with the harness | one `zf` signature (four positional, two keyword); the chain's overlay value 1; one three-valued `nonarrival` code (sub-row 2 in the map family, sub-row 1 standalone; CCEJ3's two-sub-row form an alias); `zf.signature`, `rows.overlay_const`, `rows.u` | v6-9; §2.3 |
| **CCEJ2 EJ1-5** | fp64 at 1/64 rate: the ten-group Σ ≈ 4.7 M fp64 MACs per frame | priced at κ ≈ 2.6–3.0 and ×1.15 for B = 48; `perf.card_timing` measures fp64 latency; the cut rule (lean arm first if κ̂_coupling > 2.5) is the harness's | §3.2; §5.4; v6-13 |
| CCEJ2 K1 | the gap law is synthetic: Δt-shape not identifiable | the label on every Δt-shaped quantity; `gap_carry = blind`, a baseline cell per family | v6-10; §4; identity 31 |
| CCEJ2 K6 | face zeros are values; `where` before any `.double()` | `inputs.clean` reads `face_present`; `data.face_zero_is_invalid`; NaN tests on the fp64 paths and the event head | v6-14 |
| CCEJ2 K7 | κ̂ timed on synthetic tensors | `perf.card_timing` on the real iterator, warm cache, GPU-busy share, fp64 latency folded in | v6-13 |
| CCEJ2 EJ2-2, EJ2-3 (binding the hosting) | host sync in the partner stash; the inverse temperature collapses at init | the stash in `run_chunk` between segments (`coupling.stash_ring`); ψ starts at 1 in the shared R (the per-channel mean, ≡ T₀ = F̄) | v6-5; v6-8 |
| CCEJ2 EJ3-1, EJ3-2, EJ3-5 (binding the hosting) | target scale; event-row variance unscored; batch rule | share target (log-rate kept as EK3's alternative); `rows.ev_var_unscored`; hosted runs follow the 64/48 rule | v6-7; §2.6 |
| **CCEJ3 minor 1** | hold is listed as an overlay route | "overlay where a second place holds the other version; hold alone is protection" | v6-11; §8.1 |
| **CCEJ3 minor 2** | "the coupling's filters restart" | "decay over the clocked Δt and fade toward the population mean" | v6-11; §8.1 |
| **CCEJ3 minor 3 and ruling 11** | the hosted momentum line differs from EJ5's; the centre's level | EJ5's line (2) as written; the centre on the stream's own drawn level's capped input, population table per level before warm-up | v6-6 |
| **CCEJ3 minor 4** | `omission.stings` "no place" hides that innovation writes non-arrival | the placement sentence beside the list | v6-11; §8.2 |
| CCEJ3 EK1 slot | host `key = inverse` and `events = channels` with their tests and their join; `host.marks_causal` | both hosted behind the interface; the join at three lines (500 tokens); `host.marks_causal`; his marks out of x under `ctx_other = inverse` | v6-7; v6-8; §2.6 |
| CCEJ3 serious against EJ3 (as it binds the hosting) | the `nonarrival` row covers her own non-arrival; the hosted "beliefs and evidence" level mislabelled | the code acts on his event rows only; her rows by `self_nonarrival` (outside every switch, reported); hosted levels relabelled; "beliefs only for feature channels" not representable | v6-7; §8.1 |
| CCEJ3 ruling 6 (as it binds the hosting) | Principle-3 arms demoted by loss | rule 13: the one fidelity rule for `key`, χ, `ctx_other`, `regressor` | v6-8; §5.5 |
| CCEJ3 ruling 7 (as it binds the hosting) | `gap_rates` keeps her state moving during an absence | `leak_only` hosted as a value; reported beside the others | v6-6 |

## 14. Own objections (EK1 against v6)

1. **ν = ½ is an engineering constant inside a line's where-list.** A row over-confident by less than 2× is not corrected by the floor. *Repair:* the bracket itself raises A on such rows (E[Z²] > 1 there without the floor), so the floor is only a guard; `voltd.floor_bite` and the per-group calibration log show whether ν matters; ν ∈ {½, ¼} can be a gate diagnostic, never a loss choice.
2. **The bf16 carries cost memory on the chain (≈ 1.7–2.2 GiB).** *Repair:* if `num.slow_decay_semigroup` passes for levels 1–2 without them (fast couplings), the carry is dropped there by test (`decay_acc` per level), returning about a third of it; the rule is numerical, never loss.
3. **The `nonarrival` code's position differs between families** (sub-row 2 in the map, sub-row 1 standalone). *Repair:* one code meaning one stance in both; `rows.u` round-trips both positions and CCEJ3's alias; EK6 may move it to one position for both if the standalone model's sub-row 1 is free.
4. **The shared R is d = 32, so the coupling reads it through P_R.** A learned projection could discard what the reading separates. *Repair:* `regressor = inverse` at P_R = I with x at 1 + 2 × 32 × 4 = 257 is a reserved diagnostic (Σ 4× larger, ≈ 1.2 GB per boundary at ten groups: not on the home card); EK2 decides whether it is booked.
5. **His event rows' K4 factor is the minimum over his groups**, which covers a mark whenever any of its input groups is covered. *Repair:* labelled as the code base's placement; EK3 may define per-mark input masks (a convolution per group), which changes no line.
6. **The gap-blind cell cannot show which Δt-shape is right**, only whether any is better than none. *Repair:* none inside training (the data carry no dates); the label says so, and live logs are the only place a Δt-shape could be checked.

## 15. Joins and open items

- **Joins written into the code base (each three lines):** coupling (EJ2's lines), chain (EJ5's), `key = inverse` (EJ4's, through the shared R), `events = channels` (EJ3's, EH1's lines), and **their join `key = inverse` + `events = channels`** (CCEJ3 §5.1: C 500 tokens, three lines). **Hosted behind the interface, counted by their owners:** chain × td (EJ5), `regressor = inverse` (EK2, through R), `regressor = events` (J-a, EK2), `writers = each` (EK2), `writer_times = events` (EK3). **Refused:** coupling × chain (four assignments).
- **[P-EK6]:** the final position of the `nonarrival` code; the registry names; κ̂'s use in the cut trigger; the sets; whether the gap-blind cells run in the first wave.
- **[P-EK2] / [P-EK3] / [P-EK4] / [P-EK5]:** the hosted families' main arms (`cov_per`, `ev_target`, `key_inv`, `mom_scale`), their counts and budgets.
- **Open, decided by measurement, not by loss:** the reserved peaks and κ̂_type on the actual card; whether A0 and the ten-group coupling need B = 48; which tensors fall back to fp64; `zf_scale`; `hold_stat` by fidelity.

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
