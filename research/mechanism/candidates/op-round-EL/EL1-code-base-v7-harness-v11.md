# EL1: code base v7 and harness v11, in one file, frozen and codable

Designer EL1, round EL, 2026-12-21. Slot: row EL1 of op-round-EL/00-brief.md. **Code base v7** (§A, under the three-equation rule) and **harness v11** (§B, exempt from the count). v7 is EK1's v6 with every EK critic's objection to EK1 repaired. v11 is EK6's v10 with every EK critic's objection to EK6 repaired. **Every section of EK1 and EK6 that is not amended here holds verbatim.** Section numbers such as "EK1 §2.3" or "v10 §6.1" point into those files.

## Count and length, first

- **Count: three display lines and three assignments in every supported setting, write form and flag.** This is unchanged from EK1 to EF1. No setting gains a line. Twelve settings are supported, as in v6. The convention is CCEB1's as kept by CCEC1–CCEK1: R is not a listed primitive, so it is counted inside the line that reads it. That line is (3·i) here, and EK2's line (3) under `regressor = inverse`.
- **v7 adds no primitive.** Four existing primitives are restated.
  - `comp_add` is now Knuth's TwoSum with an fp32 carry (it was Dekker's Fast2Sum with a bf16 carry).
  - `CovStep` is split into `CovPrep` and `CovDown`. Each is still the fp64 block of lines (1·k) and (2·k).
  - `expm_fixed` runs its fp64 path on a bucket of gapped streams. It does not run on the whole batch.
  - R is one object at d = 32 with one pairing term.
  - None of these changes a displayed value. Identities 29′, 30′ and 33′ below pin each one.
- **Longer or shorter than EK1: longer by 21 tokens over all display blocks (+0.7 %).** The tokens are CCEH1's: its len.py, copied unchanged to /tmp/claude-0/EL1/len.py, was run over EK1's display blocks and over this file's. This is a private count and not evidence. Every line v7 owns is identical to EK1's. The change comes only from hosting the owners' lines as they wrote them:

  | Line set | EK1 (v6) | **EL1 (v7)** | Change |
  |---|---|---|---|
  | S: (1S), (2S), (3) | 273 | **273** | identical |
  | C: (1C), (2C), (3) | 354 | **354** | identical |
  | cause, vol, td-spread, td-C | 298, 278, 257, 193 | **298, 278, 257, 193** | identical |
  | vol × td: (1·tA)–(3·tA) | 297 | **297** | identical. The floor in calibration units is a where-list change (v7-3), and (2·tA) keeps 81 tokens |
  | cause × td: (1·x)–(3·x) | 315 | **315** | identical |
  | coupling: (1·k)–(3·k) | 366 raw | **373 raw (367 label-normalised = EK2's own block lines)** | **+1.9 %, longer**, because v7 hosts EK2's block form (`writers = each`) and no longer EJ2's pooled scalar form (CCEK2 M1 #10) |
  | chain primary: (1·ch), (3) | 248 | **248** | identical |
  | chain with momentum: (1·ch), (2·ch), (3) | 321 raw | **336 raw** | **+4.7 %, longer**. Line (2·ch) is EK5's line, with the weight w written out (73 → 88 tokens; CCEK1 EK1-m1) |
  | `key = inverse`: (1C), (2C), (3·i) / (1S), (2S), (3·i) | 500 / 419 raw | **499 / 418 raw (485 / 404 label-normalised = EK4's)** | **−0.2 %, shorter by one token**: EK4's display of the join. Moving d from 16 to 32 changes a shape, not a symbol |
  | `events = channels` on S or C | 273 / 354 | **273 / 354** | identical (it adds rows, not lines) |
  | **All display blocks** | **2,942 (28 blocks)** | **2,963 (28 blocks)** | **+21 tokens, +0.7 %: longer** |

- **In short:** v7 keeps three equations per setting, and every line it owns is the same as v6's. The file is 0.7 % longer in display tokens: +7 tokens for the coupling's block form and +15 for the chain's weighted momentum, against −1 for the join. Everything else in v7 is engineering, interface, or where-list content: the floor in calibration units, TwoSum, the gap bucket, the split backward, R's single owner, the masks, the event clamp, and S's floor scope.

---

# §A. Code base v7 (under the rule: at most three equations per setting)

## The three equations

**One code base, one step.** EK1's choices hold unchanged: `second`, `target`, `rows`, `events`, `write_form`, `key`. **Writers** are as in EK1. The one difference is under `second = coupling`: the J ≤ C_max = 4 moments whose bin closes at t write as one block (EK2's `writers = each`). `pooled` (J = 1) is the corner of that block, and is tested bit for bit.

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

### Hosted settings (each its own three lines; unchanged from EK1 unless marked)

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

**`target = td`, `rows = discounts`, `second = vol`** (vol × td; lines unchanged; **the floor inside Z is now in calibration units**, v7-3):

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

**`second = coupling`, `key = regressor`, `target = lived`, `rows = bins`** (**changed in v7: EK2's block lines as written**, `writers = each` main, ten write groups g = person × validity class; `pooled` is the J = 1 corner, bit for bit; EK2 owns the mechanism):

$$
\textbf{(1·k) coupling}\qquad \Gamma_{t,h,r}\;=\;\underbrace{\Gamma_{0,h,r}+a_{t,h}\,(\Gamma_{t-1,h,r}-\Gamma_{0,h,r})}_{\bar\Gamma_{t,h,r}}\;+\;H_\ell\big(y_{t,h,r}-\tilde X_{t,h}\bar\Gamma^{\top}_{t,h,r}\big)^{\top}\big(I+\Pi_{t,h,r}\tilde X_{t,h}\bar\Sigma_{t,h,g(r)}\tilde X^{\top}_{t,h}\big)^{-1}\Pi_{t,h,r}\tilde X_{t,h}\bar\Sigma_{t,h,g(r)}
$$

$$
\textbf{(2·k) certainty}\qquad \Sigma_{t,h,g}\;=\;\underbrace{\Sigma_{0}+a_{t,h}^{2}\,(\Sigma_{t-1,h,g}-\Sigma_{0})}_{\bar\Sigma_{t,h,g}}\;-\;\bar\Sigma_{t,h,g}\tilde X^{\top}_{t,h}\big(I+\bar\Pi_{t,h,g}\tilde X_{t,h}\bar\Sigma_{t,h,g}\tilde X^{\top}_{t,h}\big)^{-1}\bar\Pi_{t,h,g}\tilde X_{t,h}\bar\Sigma_{t,h,g}
$$

$$
\textbf{(3·k) read}\qquad \big(\mu^r_t(\tau),\,\sigma^{2\,r}_t(\tau)\big)\;=\;\Big(L\,G_\tau\,P_r\Gamma_t x_t,\ (L\,G_\tau)^{\odot2}\,P_r\big[\omega\odot(1+x_t^{\top}\Sigma_{t,g(\cdot)}\,x_t)\big]\Big)\;\oplus\;D_\theta\Big(\mathrm{VIB}\big(\Pi[\,P_r\Gamma_t x_t;\ P_r\Gamma^{\circ}_t x^{\circ}_t;\ P_r\Gamma^{\bullet}_t x^{\bullet}_t;\ x^{\circ\top}_t\Sigma^{\circ\circ}_{t,g}x^{\circ}_t;\ x^{\bullet\top}_t\Sigma^{\bullet\bullet}_{t,g}x^{\bullet}_t;\ c^r_t\,]_{g}\big),\ \kappa_t,\ \varphi(\tau)\Big)
$$

**`second = chain`, `target = lived`, `rows = bins`** (EK5's line (1) and read (3); **changed in v7: EK5's line (2) with its weight w** (validity only normalised; K4 and `self_write` pass through); EK5 owns the mechanism):

$$
\textbf{(1·ch) chain}\qquad U_t=\mathcal Y_\tau\Big(\underbrace{e^{-\Delta t_t\lambda}\odot e^{\Delta t_t\,L_t}\,U_{t-1}}_{\bar U_t}+b_t\otimes\sum_i\operatorname{diag}\!\big(\varsigma^i_t\odot\beta^i_t\odot m^i_t\odot\big[y^i_t-(\bar M_t\odot A^i_t)\mathbf 1_K\big]\big)\hat A^i_t\Big),\qquad \bar M_t=W_0+\omega^{\top}\bar U_t
$$

$$
\textbf{(2·ch) momentum}\qquad h_t=e^{-\Delta t_t\lambda_h}\odot h_{t-1}+\big(\mathbf 1-e^{-\Delta t_t\lambda_h}\big)\odot N\big[w_t\odot(\hat z_t-\tilde z_t)\big],\qquad \hat z_t=\big(\bar z_t,\ \log(\mathbf 1+\bar z_t^{\odot2})\big),\quad w_t=\bar\eta_t\odot\bar v_t\oslash\langle\bar v_t\rangle_G
$$

Read: line (3), unchanged. Order at each step: (1·ch), then (2·ch), then (3).

**`key = inverse`, `second ∈ {size, cert}`, `target = lived`, `rows = bins`, store off** (EK4's display of the join, R written out and counted inside the read; (1S)/(2S) or (1C)/(2C) unchanged; **v7: R at d = 32, one owner, one pairing term**, so W_q ∈ ℝ^{128×96}; the symbols are unchanged):

$$
\textbf{(3·i) read, key = inverse}\qquad \big(\mu^r_t(\tau),\,\sigma^{2\,r}_t(\tau)\big) \;=\; \big(L\,G_\tau\,o^r_t,\ (L\,G_\tau)^{\odot2}\,v^r_t\big)\;\oplus\;D_\theta\Big(\mathrm{VIB}\big(\Pi[\,o^r_t;\ \varrho^r_t;\ M_t q^r_t;\ \bar\kappa^r_t;\ c^r_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big),\quad \underbrace{\big(o^r_t,\ v^r_t+o^{r\,\odot2}_t\big)=\textstyle\sum_{i\in\{0\}\cup\mathcal R^r_t}\operatorname{softmax}_i\big(s^r_{i,t}\big)\,\big(V^r_{i,t},\ V^{r\,\odot2}_{i,t}+\hat\Sigma^r_{i,t}\big)}_{\text{per block } b},\quad \underbrace{k^r_t=\operatorname{sparsemax}\!\Big(\big(W_q\big[R(y^{p}_t,m^{p}_t)\big]_{p\in r}+\chi\,W_c\,c^r_t\big)/T\Big),\quad R(y,v)=\Big(\tilde q,\ z_0+\textstyle\sum_k\tilde q_k\,\kappa_0\odot\tilde E_k\big(\tfrac{\varpi}{\langle\varpi\rangle_v}\odot v\odot(y-g_k)\big)\Big),\ \tilde q=\operatorname{softmax}_k\!\Big(\log\pi_k-\tfrac{\psi}{2\bar F_v}\mathbf 1^{\top}\big(\varpi\odot v\odot(y-g_k)^{\odot2}\big)\Big)}_{g_k=G_k(z_0)}
$$

**Hosted behind the interface, counted by their owners (unchanged):** chain × td (EK5's (1·tχ) with v6's (2·t) and (3·t)); `regressor ∈ {projection, inverse, marks}` (EK2's (xP), (xR) and (xe), each a definition that (1·k)–(3·k) read, counted in EK2's table); J-a; J-d (the chain through the body map; 376 label-normalised, CCEK1's figure). **Refused, as in v6**, each because it would need four assignments.

### The where-list: what v7 changes (v6-1 to v6-14 hold unless amended here)

The items come first in the order of **what blocks the first home run**. That run is phase 0 and then the GRU gate. Items v7-1 to v7-7 are phase-0 prerequisites of some setting in every critic's set. Items v7-8 to v7-12 bind before their own setting's gate.

**v7-1. The ten-item interface reconciliation, each with a bit-for-bit test against the owner's reference forward** (CCEK2 M1). These are interface values only, and none is a switch:

| # | Item | v7 value (owner's unless stated) | Test (phase 0, bit for bit unless marked) |
|---|---|---|---|
| 1 | `nonarrival` code position | **map family: EK1's three-valued code {⅓, ⅔, 1} in sub-row 2.** C's sub-row 1 is `hold_stat`. **Standalone events: EK3's nested form**, where sub-row 1 is the mark and sub-row 2 is the clock. `rows.u` maps both layouts | `rows.u` (both layouts; it fails if the hosted code touches sub-row 1 on C); `rows.nonarrival_alias` |
| 2 | `zf` signature | EK1's: `zf(f_raw, rp_fast, s2_epi_fast, w_alea, *, m=None, scale='running')`, with `w_alea` computed outside | `zf.signature` |
| 3 | `za_floor` values | **{row, model}**, tie `row`. After v7-3, `row` means the ratio floor | `rows.za_floor_names` |
| 4 | Event-row target and clamp | **EK3's share ratio** ỹ = (n/N)/p̄_m with p̄_m = 1 − e^{−r_m Δ}, and evidence × n_eff = N p̄_m/(1 − p̄_m), in v7 and in J-a. **The clamp is changed (CCEK1 EK3-m1):** the value is hard-clamped to [ε, 1 − ε] with ε = 10⁻⁵, and the gradient passes straight through with slope 0.01 outside the band: p̂ = clamp(x) + 0.01·(x − sg(x))·𝟙[x ∉ band]. The log reads clamp(x) only, so it never sees a value ≤ 0. J-a's mark scale ω_r is initialised at (1 − p̄_m)/p̄_m (EK2-m2) | `host.ek3` (against EK3's reference); `host.ev_score_finite` (x at −1, 0, 2; the loss is finite and the gradient is non-zero) |
| 5 | `self_nonarrival` | **One statement:** a run-level gate arm, reported, outside every switch, never drawn, never adopted by loss. In main runs each host keeps its own written form, and the per-stream draw happens at gate scale only. v6's per-stream draw in main runs is removed | `host.self_nonarrival_runlevel` |
| 6 | R | One owner, at d = 32, with one pooled pairing term (v7-2) | `reading.shared` (≡ `R.shared_identity` ≡ `guard.reading_shared`); `R.pre_hash` |
| 7 | κ_t under `ctx_other = inverse` | EK4's mask, as one function `p3.kappa_inverse` used by every host (v7-10). EK2 adopts it | `p3.kappa_inverse` (the same tensor from the join, the coupling and the events host) |
| 8 | his embedding e^him under `ctx_other = inverse` | Recomputed by E_in with his face, head, voice and Mimi inputs absent and his words kept. This adds one E_in pass for his seat, in `build_x`'s inverse branch | `p3.ctx_inverse_eh1` (passes on the Mimi route) |
| 9 | the chain's momentum weight | EK5's w = η̄ ⊙ v̄ ⊘ ⟨v̄⟩_G. Validity alone is normalised, with a floor of ¼. K4 and `self_write` pass through. v6's m̄ form becomes a test path (`mom_scale = share_v6`) | `chain.ek5`; `mom.k4_share_kept` (`k4_write = ½` stays ½ inside h) |
| 10 | coupling lines | EK2's `CouplingStep` (block form) with `writers = each` as main. `pooled` is its J = 1 corner | `coupling.ek2`; `coupling.ej2_pooled` |

Also fixed as a single value, and never a switch:
- **r_max is a fixed constant (20).** A share above 0.9 r_max is an alive check. If the check fails, the programme stops for a v8, and r_max never moves mid-programme. EK5's "r_max moves" is withdrawn by its host's rule.
- **K4's phase:** EK2 follows v10's phase (strict readings are trained on streams born in the last 20 %).
- **Aliases** (one table, printed in the run log): R7-ε ≡ R7-e; `guard.R_doors` ≡ `guard.reading_callers` ≡ `guard.reading_shared`; `R.shared_identity` ≡ `reading.shared`. **R8-k is not R8-hi.** R8-k stays "not opened" (§B.7).

**v7-2. One reading R: one owner, d = 32, one pooled pairing term, pre-fit once and frozen** (CCEK1 R-S1; CCEK2 M1 #6; CCEK3 §2.2 item 3 and §2.2 m1).
- **Owner:** `harness/reading.py`, which is one parameter object per programme. Its symbols are as displayed inside (3·i): G_k, Ẽ_k, ϖ, π, z₀, κ₀, ψ.
- **Shapes:**
  - K_R = 16 modules, **d = 32**.
  - G_k is a stated MLP 32 → 128 → 65 (tanh; 12.6 k parameters each, 202 k in total).
  - Ẽ_k ∈ ℝ^{32×65} with ‖Ẽ_k‖₂ ≤ 1 (33 k in total).
  - The key's W_q ∈ ℝ^{128×96}: two persons × (q̃ 16 + ẑ 32).
  - The coupling reads R through P_R ∈ ℝ^{16×32}, so its regressor stays 129 wide (1 + 2·16·4). The coupling's Σ is therefore unchanged by d.
- **One pairing term**, which decodes the **pooled** reading the hosts read and scores it with R's own precision:

  L_pair = Σ_t Σ_c v^∘_{t,c} [ ½ ϖ_c ( y^∘_{t,c} − Σ_k q̃^∘_{t,k} G_k(ẑ^∘_t)_c )² − ½ log ϖ_c ],  with (q̃^∘, ẑ^∘) = R(y^∘, v^∘).

  The training data are her present frames only. EK4's per-module term may be added as a second summand at the pre-fit, never in place of the pooled term. The choice is recorded in the hash.
- **Rule:** `pair_only`. R's parameters receive gradient from L_pair only, and every host calls R detached. `inverse_grad = self` keeps its EJ4 meaning in EK4's standalone only. **The standalone's carried slots are a different object (labelled).** Because both use d = 32, the standalone may later share G_k without a size change.
- **Pre-fit:** done once per programme, after phase 0 and before any Principle-3 run (§B.3 step 2).
  - ψ starts at 1, under the cap ψ ≤ min(ψ̄_s, F̄_v).
  - EK4's ceiling schedule applies. At 80 % of the pre-fit, ψ̄_s ← the no-gradient P99 of ψ over the last 1,000 steps, and it is then held (`psi.freeze`).
  - The pre-fit must pass three alive checks: N_eff ≥ 2, `psi.cap`, `psi.freeze`.
  - Then R is frozen and its hash is logged (`R.pre_hash`). Every run that loads R checks the hash.
  - `body_map = joint` stays a check arm only.
- **Special case:** at full validity with ψ = F̄, z₀ = 0, κ₀ = 1 and P_R = I, R's z-component is EJ2's R(y) (`reading.ej2_corner`).

**v7-3. vol × td: the floor in calibration units** (CCEK1 EK1-S1). This replaces v6-1's variance-unit floor. The tokens of (2·tA) are unchanged.
- **The defect in v6:** Z = δ/√max(p, ν d̄²_r) is unbiased only where a row's variance is constant in time. A model calibrated per frame sits below ½ d̄²_r on its quiet frames. In the critic's check, E[Z²] was 0.80 at a 4:1 within-row ratio and 0.23 at 16:1, so changeability reads low wherever context matters.
- **v7:** Z = δ / √max( p · max(1, ν c̄_r), ν₀ d̄²_r ).
  - c̄_r is the no-gradient running mean of δ²/p per row, using the same decayed-sum primitive.
  - ν = ½ and ν₀ = 1/16 are labelled engineering constants.
- **Identity 23″ (restated):** the floor is unbiased wherever the model is calibrated on the row's own frames, at any within-row spread.
  - Calibrated: c̄_r = 1, so p·max(1, ½) = p and E[Z²] = 1 on every frame.
  - Over-confident by a factor k > 2: E[Z²] = 1/ν = 2. The bracket is positive and A rises, which is the floor's job.
  - The absolute guard ν₀ d̄²_r keeps CCEI1's purpose (p → 0 on slow rows).
- **Tests:** `voltd.floor_heteroscedastic` uses one row with two context regimes at ratio 16, with p_t tracking the regime; the mean bracket must be 0 ± 0.02 c_ℓ in both regimes. `voltd.floor_heterogeneous` and `voltd.floor_overconfident` are kept. `voltd.floor_bite` is logged per regime of the key.

**v7-4. The chain's momentum: EK5's weight w is hosted, so K4's write shares survive** (CCEK1 EK1-m1; CCEK2 M1 #9). The definition is displayed in (2·ch): w_t = η̄_t ⊙ v̄_t ⊘ ⟨v̄_t⟩_G, where only validity v̄ is normalised (floor ¼). The K4 write factor and `self_write` sit in η̄ and pass through unnormalised. Under the strong row (χ = 0, `ctx_other = inverse`), η̄ = 0 on his rows, as in J-d. Test: `mom.k4_share_kept` (`k4_write = ½` gives a weight of ½ inside h, not 1). `mom.mask_scale` is restated on the common component, as EK5 does.

**v7-5. Compensated forgets: TwoSum with an fp32 carry, where the rate can be slow** (CCEK2 M3; CCEK1 EK1-m3, EK5-m1).
- **TwoSum** (Knuth: six flops, no ordering condition) replaces Fast2Sum on every forget. Fast2Sum fails where |Δx| > |x|. That happens in the relaxation of M toward W₀ ≠ 0, and in the chain's transfer of mass into a near-empty deeper level.
- **The carry is fp32.** In the critic's check at 1/year, the bf16 carry had a relative error of 5.4·10⁻³ on the decayed amount; the fp32 carry had 2·10⁻⁸.
- **Where it applies:** on a tensor or chain level wherever **the current per-step decrement r·Δt < 2⁻¹⁶**. This is a per-step no-gradient mask, so a level that *learns* a slow rate from a fast initialisation is compensated too (CCEK1 EK5-m1). It also applies wherever the tensor's rate head can reach below ≈ 1/30 days. Under floor "none" that is every learned rate, so the mask is computed every step and costs one compare. Elsewhere the carry is not stored.
- **One arithmetic for the chain and the code base:** EK5's deep-level residue becomes this rule. Memory: on the chain, EK5's figure (+0.72 GB at m = 6, +1.43 at m = 8); on the map pair, < 0.1 GB.
- **Test:** `num.slow_decay_semigroup` is extended with three cases:
  - the rate head's **lowest representable rate**, not only the floor's levels;
  - a TwoSum case with |W₀| ≫ |x|;
  - a chain transfer into an empty level.

  The tolerance stays ≤ 10⁻³ relative over 36,000 fp32 frames against one fp64 step.

**v7-6. `expm_fixed`'s gap path: on gapped streams only, with a bounded blind constant, and the true bound printed** (CCEK2 M4; CCEK1 EK1-m2).
- **The fp64 path (degree 12, s ≤ 25) runs on a fixed bucket of the gapped streams**, padded to 8 with the bucket mechanism v6 already uses for C. Frame streams stay on the fp32 path. Without the bucket, the fp64 path on the whole batch adds a transient of 1.2–2.0 GB (m = 6) or 2.1–3.5 GB (m = 8).
- `mem.reserved` **forces one gap step** inside the measured segment, and `perf.card_timing` already forces one for timing.
- **Δt_blind = 86,400 s · σ(θ_blind)**, bounded by the gap law's maximum (one day). Then s = 25 keeps ‖X‖₁ ≤ ½ (it holds up to ≈ 1.9 days). `gap.blind_constant` checks the bound.
- **The degree-12 bound at one day is printed as ≈ 7·10⁻⁷** (0.5¹³/13! · 2²⁵ = 6.6·10⁻⁷), with EK5's measured worst case of 8.6·10⁻¹¹ beside it. `expm.fixed`'s fp64 tolerance (10⁻¹⁰) is a measured margin, not a consequence of the bound.

**v7-7. The coupling's fp64 step: `CovPrep` and `CovDown`, whole-step saved bytes, a packed gradcheck, J writers inside one Function** (CCEK2 M2).
- **The split.** The evidence π̄ includes ς and the cap H_ℓ, which are formed from lev = x̃ᵀΣ̄x̃. A single Function taking π̄ as input therefore forces lev outside it under autograd.
  - `CovPrep(Σ_{t−1}, Σ₀, X̃, a) → (U, lev)` computes the pull Σ̄, SX = Σ̄X̃ᵀ and lev inside.
  - `CovDown(Σ_{t−1}, Σ₀, X̃, a, Π̄, C) → Σ_t` recomputes Σ̄ and U.
  - **Each saves only packed Σ_{t−1}** plus the small inputs. Cost: about +4 % on the step (one recomputed matvec).
  - Identity 30 splits cleanly at lev (30′ below).
- **`writers = each`:** the J ≤ 4 rank-1 steps run **inside one `CovDown`**, which saves Σ̄ once. Four separate calls would save four packed Σ: +6.3 GiB at B = 48.
- **The overlap correlation** (CCEK1 EK2-m1): the writers that close together share most of their lived frames. CovDown therefore uses Π^{1/2} C⁻¹ Π^{1/2} in place of Π, with C_jk = |W_j ∩ W_k| / √(|W_j||W_k|) known from the schedule. The step stays order-free and J ≤ 4. The share of steps with J > 1 is logged. If that share is below 1 %, `writers` is labelled "unpowered by schedule".
- **Tests:**
  - `coupling.saved_bytes` runs **on the whole step**, over every tensor the coupling module saves.
  - `coupling.cov_backward` runs fp64 `gradcheck` **with packed inputs and packed outputs** end to end. Off-diagonal adjoints carry the factor 2.
  - `coupling.writers_one_function` checks that saved bytes do not grow with J.
- **Optional fused kernel:** a Triton kernel doing pull, matvec, leverage and the rank-1 downdate in shared memory. It is built **only if phase 0's κ̂_coupling > 2.0**, and tested by `cov.fused_parity`. **No budget here assumes it.**

**v7-8. S's floor scope** (CCEK2 M9). The drawn r_min also applies to **S's elastic rate a = r_l + r_ζ** (`floor_scope = uniform` in S). `plastic`, the unfloored elastic rate, is a test path for `nest.ej1` only. The code then does what the row already says ("r_min on every rate"). `floor.levels` checks every rate of every setting, S's a included. EK5's TE1 nests S exactly at every floor level. **No floor level is added, chosen or moved.** *If CCEL3 or a later critic rules that "does the floor reach the elastic part" is itself a scope reading of the permanence row,* it becomes a labelled scope sub-row with both values drawn, like `drain_depth`. Both code paths exist, so that change costs nothing.

**v7-9. One gap-blind definition, crossed {clocked, blind} × {context, static}, and one floor rule under it** (CCEK1 EK1-m4, EK5-m3, EK6-m2; CCEK2 M7; CCEK3 §2.1 item 2 and §2.6 item 5).
- **The definition (one, in every family):** on gap steps, Δt is replaced by **one bounded learned scalar per family**, Δt_blind (v7-6). This is the constant-Δt limit of every clocked form (identity 31). Frame steps are unchanged.
- **Crossed with the rate arm where a family has one:** {clocked, blind} × {context, static}. Under `static`, the rates on gap steps are context-free learned constants per row group. EK5's own contrast (blind against static) is one cell of this 2 × 2. Families without a rate arm run {clocked, blind} at `context`.
- **Second labelled baseline, at gate scale only:** EK2's and EK4's context-free constants are labelled **"blind in Δt and in context"**. They are never pooled with the definition above.
- **The floor rule under `blind`:**
  - The floor acts on the **real** Δt: a ≤ e^{−r_min Δt}, EK2's form. The floor is the operator's row, not the clock's.
  - The blind constant replaces only the **learned** part of the retention, so a = min(learned part at Δt_blind, e^{−r_min Δt}).
  - Rule A compares blind with clocked **per floor level, never pooled** (§B.6).
- Tests: `gap.blind_constant` (the bound, and the same scalar in every gap of a family); `gap.blind_floor_real_dt` (at floor 1 per day, a blind gap of one day removes exactly e^{−1} of the floored part); `gap.blind_2x2` (all four cells reachable by flags).
- **The synthetic gap law (labelled):** gaps are 0 with probability 0.1, else log-uniform from 10 s to 1 day, independent of the recordings. The label reads **"synthetic gap law: shape in Δt set by construction; only the carry is scored."** EK5's G1 consequence is carried as a label on every clocked result: under this law the population optimum is flat in Δt, so training pushes carried content to slow levels.

**v7-10. EK4's mask in every strong form, and the strong form defined once** (CCEK3 EK4 ruling 2; CCEK2 M1 #7, #8; CCEK3 §2.6 item 2).
- **One function, `p3.kappa_inverse`.** Under `ctx_other = inverse` it keeps her `vad_live`, both face presences, the gap flag and log δt. It zeroes his `vad_live`, `who_live` (4), `floor_live` (3) and log(1 + seconds since the floor changed). It is used by the join, the coupling and the events host alike.
- **Her rows only in the context summaries:** under `p3_form = strong`, the prior read P_m (64) and the 14 row-group summaries in x are computed **from her rows only**. o^r of his rows is unchanged, because it is a prediction, not context. `p3.ctx_inverse_eh1` runs **without holding the map fixed**.
- **s_val is split** into s_val-read and s_val-ctx. s_val-ctx = 0 by construction, and that is a check.
- **e^him** is recomputed as in v7-1 #8.
- **The strong form is defined once,** for every host: `regressor = inverse` ∧ `ctx_other = inverse` in the coupling, and χ = 0 ∧ `ctx_other = inverse` in the join. With `ctx_other = raw` the coupling's arm is printed **"weak form (inverse regressor, raw context)"**.

**v7-11. Hosted event rows: the keep and dilute scale, and the K4 factor label** (CCEK3 §2.1 items 4–5).
- The singular-evening statistic (ς on z̄²) and the common keep criterion (z̄²) **use the Bernoulli scale √(p̂(1 − p̂)/N) of the scored term on event rows**, never the unscored read variance. This keeps one meaning of each level whether or not `events = channels` (G4). `rows.ev_var_unscored` is extended to assert which scale is in use, and the G5 column states it.
- His event rows' K4 factor stays the **minimum over his groups**, labelled **"broader than the drawn reading on mark rows whose convolution reads a covered group"**. EK3's per-mark input masks, if written, replace it without a line.
- `nonarrival` results are reported **per K4 reading, never pooled**, because ∅^•'s jump is scaled by `k4_write`.
- J-a's "unwritten" means π ≡ 0 on his event group.

**v7-12. Identities restated** (the rest of EK1's identities hold):
- **23″**: v7-3 above.
- **29′.** TwoSum gives s = fl(x + inc), with e = (x − (s − (s − x))) + (inc − (s − x)) the exact rounding error, **with no condition on |inc| against |x|**. Carried in fp32, the running sum's error is ≤ 2ε|Σ| + O(Nε²)Σ|terms|. The fp32 carry does not stall while the decrement is above 2⁻²⁴ of the carry. The bf16 carry stalls at 2⁻⁹, which is what failed CCEK2's year test.
- **30′.** With Σ̄ = Σ₀ + a²(Σ_p − Σ₀), u = Σ̄x, lev = xᵀu, s = 1/(1 + π̄ lev), φ = π̄s:
  - `CovPrep`'s adjoint from (g_u, g_lev) is ū₀ = g_u, λ̄₀ = g_lev.
  - `CovDown`'s adjoint from G adds ū = −2φGu, λ̄ = φ²uᵀGu, π̄̄ = −s²uᵀGu.
  - The two sum to identity 30's: ū = g_u − 2φGu, λ̄ = g_lev + φ²uᵀGu, Σ̄̄ = G + ½(ūxᵀ + xūᵀ) + λ̄xxᵀ, x̄ = Σ̄ū + 2λ̄u, ā = 2a⟨Σ̄̄, Σ_p − Σ₀⟩ (packed inner product weighting off-diagonals twice).
  - For J writers inside `CovDown`, the J rank-1 steps chain in the same form with Π̄ replaced by Π^{1/2}C⁻¹Π^{1/2}. The result is order-free because the block update is.
  - This is a private algebra check (/tmp/claude-0/EL1), not evidence.
- **31′.** Under `blind`, a = min(f(Δt_blind, θ), e^{−r_min Δt}). Clocked and blind agree at Δt = Δt_blind, at every floor level.
- **33′.** At χ = 1 with W_q = 0, (3·i) is line (3) with EH1's encoder key. R at d = 32 contains EJ2's corner (as v7-2).

### Nestings, exact by flags (EK1's table holds; added or moved)

| Arm | Flags | What it is | Test |
|---|---|---|---|
| EK1 v6 | `floor_form = variance`, `comp = fast2sum_bf16`, `gap_path = whole_batch`, `cov = covstep`, `mom_scale = share_v6`, `floor_scope = plastic` (test only) | v6 bit for bit | `nest.ek1` |
| EJ2's pooled coupling | `writers = pooled` | the J = 1 corner of EK2's block | `coupling.ej2_pooled` |
| EK2, EK3, EK4, EK5 as written | the owner's flags | the owner's reference forward | `coupling.ek2`, `host.ek3`, `key.ek4`, `chain.ek5` |
| EH1 inside `key = inverse` | χ = 1, W_q = 0 | EH1's encoder key | `key.nest_encoder` |
| clocked inside blind's family | `gap_carry = clocked` | every v6 gap form | `gap.blind_2x2` |

## In words

- Nothing she does differs from v6. She keeps one map from "the lived context now" to "what each of us does over each window of the next minute", corrected as each window is lived. In the certainty setting she also knows how sure each entry is. Each hosted setting adds one learned state of its owner's kind behind the same interface.
- v7 makes the code agree with its owners, item by item, and makes four numerical parts safe on a 24-GB card:
  - slow decays are exact to fp32 at year-scale rates;
  - the fp64 exponential runs only on streams that have a gap;
  - the coupling's fp64 step saves only packed matrices;
  - the changeability floor no longer misreads quiet frames.
- One body map (R) is shared, frozen, by every Principle-3 strong form. "Strong" means the same masks in every host.

---

## 1. Layout and memory structure (EK1 §1 holds; changes)

- **R's ring entry** stays at 96 fp16 per seat (q̃ 16 + ẑ 32, ×2 persons, read by W_q). EK1 already wrote 96, and EK4's 64 is withdrawn.
- **The carry** is fp32 under v7-5's mask only, and is not kept on every decayed tensor.
- **The gap bucket** is a padded index list of ≤ 8 gapped streams per step, built by the host schedule (`sch.gap_idx`), with compiled variants for 0, 8 and 16.
- **Packed Σ** only, across `CovPrep`/`CovDown`.

## 2. Code base structure (EK1 §2 holds; changed files and lines only)

### 2.1 Modules changed

`harness/reading.py` (sole owner of R; d = 32; L_pair pooled; pre-fit, hash). `second/voltd.py` (v7-3). `second/chain.py` (v7-4, v7-5, the 2 × 2 blind cells). `second/coupling.py` (`CovPrep`, `CovDown`, C, EK2's block). `expm.py` (the bucket, Δt_blind's bound). `num/comp.py` (TwoSum, mask). `keys.py` and `build_x.py` (`p3.kappa_inverse`, her-rows-only summaries, e^him). `harness/events.py` (EK3's ratio target, the straight-through clamp, the Bernoulli scale). `second/size.py` (v7-8).

### 2.2 Flags: arms the comparison chooses (EK1 §2.2; changes)

- `writers` ∈ {pooled, each}. This is a Rule A arm, tie pooled, labelled "exact to the logged spread"; when the share of J > 1 steps is below 1 % it is also labelled "unpowered by schedule".
- `gap_carry` ∈ {clocked, blind} × `gap_rates` ∈ {context, static} where a family has the rate arm. These are a baseline and an arm (v7-9).
- `p3_form` ∈ {weak, strong}, under the fidelity rule, never loss.
- **Test paths only:** `floor_form = variance`, `comp = fast2sum_bf16`, `gap_path = whole_batch`, `mom_scale = share_v6`, `floor_scope = plastic`, `cov = covstep`.

### 2.3 Operator rows: u ∈ ℝ⁴⁰ (or ⁴¹ if `partner_maps` is drawn; EK1 §2.3 holds)

There is one new slot use, which takes no new slot: **the absence-flow sub-row** (§B.5) uses the chain's existing `gap_rates` code slot. It is three-valued {⅓ context, ⅔ static, 1 `leak_only`}, and only `leak_only` against Rule A's chosen value is drawn ½ / ½ per life. `rows.u` tests the map.

### 2.4 Forward pass (30 lines; every setting and flag)

```python
# B streams; seats 0 her, 1 him; rows (o,h,c) 2x7x(65+C_ev); K=128; J<=4 writers; sch: host slice (bucket, s_expm, gap_idx)
def map_step(inp, sch, st, W, cfg):                                    # pure: (inputs, schedule, state) -> (reads, state)
    st = tree_where(inp.reset, W.init_state(), st)                     # a life's birth only; partner stash host-side
    Z2, cz, ring, xr, kp, kw, E, rt, kb, wp, trk, nrm, aux = st        # cz: fp32 no-grad TwoSum carries under v7-5's mask
    f, v = inputs.clean(inp.raw, inp.face_present, W.pop)              # where before any cast; face zeros invalid
    ev = W.events(f, v, cfg) if cfg.events == 'channels' else None     # 16 mark bits from frames t-7..t only
    u = inp.u; lv = cfg.level(u); dt = cfg.step_time(inp.dt, inp.gap, u, W.dt_blind)   # blind: 86400*sigmoid(theta) on gaps
    kap = trk.levels(lv, u, W.pop); H = W.hold(Z2, kap.h, cfg, u)
    Zb, cz = W.second.forget(Z2, cz, dt, inp.dt, rt, sch.gap_idx, H, E * lv.learned, aux, sch.s_expm, cfg, u)  # floor on real dt
    rec = ring.gather(sch.pos) if cfg.target == 'lived' else None
    hr = W.closing_heads(rec, cfg, u) if rec is not None else None    # from fp16 birth records (G1)
    rd = reading.R(f, v * W.k4mask(u), detach=True) if cfg.uses_reading else None   # one frozen R, d=32, hash-checked
    x = W.build_x(f, v, ev, rd, inp, Zb, hr, sch, kp, kb, aux, cfg, u) # strong: p3.kappa_inverse; her rows only in P_m, summaries; e_him
    with autocast(bf16): hd = W.heads(W.mlp(LN(x)))                    # the only bf16 region
    hw = tree_where(cfg.strict(u), W.heads(W.mlp(LN(W.build_xw(f, v, ev, rd, inp, Zb, hr, sch, kw, aux, u)))), hd) if cfg.k4_phase else hd
    wr = W.target.writers(hr, sch, Zb, hd, hw, wp, ring, dt, f, v, ev, cfg, u)   # event ratio target; nonarrival sub-row 2 (map)
    zs = td.zf(f, W.second.fast_ref(Zb, wp), W.second.fast_epi(Zb, wp), nrm.alea(cfg.zf_scale), m=wr.m) if cfg.target == 'td' else wr.z_raw
    zo = td.outlook(Zb, wp, hd, nrm) if cfg.target == 'td' else None
    wr = W.sing.apply(wr, W.rows.sing_scale(zs, wr, nrm), zo, kap, lv, cfg, u)   # event rows: Bernoulli scale (v7-11)
    Z1, E = W.second.write(Zb, wr, H, nrm, cfg, u, sch.bucket)         # voltd: ratio floor; coupling: CovPrep -> CovDown(J, C)
    aux = W.second.aux_step(aux, f, v, rd, wr, dt, nrm, lv, cfg, u)    # coupling: F_alpha; chain: (2·ch) with EK5's w
    k, q = W.key.read_key(hd, rd, Z1, aux, cfg, u)                     # encoder | posterior | regressor | inverse
    o, va, rho2, kb = W.read(Z1, k, ring, hd, inp, cfg, u)             # line (3) of the setting ((3·i) under key = inverse)
    r = cat(W.Pi[0](o), W.Pi[1](rho2), W.Pi[2](W.second.mread(Z1, q)), W.Pk(kb), hd.c, -1)
    if cfg.target == 'lived':
        ring = W.second.update_fields(ring.append(sch.head, ctx=(hd.c16, hw.c16), x=W.key.x_birth(aux), rd=W.key.rd_birth(rd)), sch, wr, cfg)
    xr = xr.write_inplace(hd.k, inp.step, dt) if cfg.key_ring else xr
    trk, nrm = trk.update(W.second.stats(Z2, wr, H, zs, zo, cfg), u), nrm.update(zs, zo, wr, aux, dt, lv)   # no grad; c_bar_r here
    st1 = (Z1, cz, ring, xr, k, sparsemax(hw.l / W.T), E, W.rates(hd, cfg, u), kb, hw.wlog, trk, nrm, aux)
    mu, var = W.rows.h1(o, va, inp.tau_emb)                            # G_tau on bins; A(tau), B(tau) on discounts
    return (r, mu, var), st1
```

**The helpers that changed** (shapes asserted in `shapes.all`):

```python
def two_sum(x, inc):                                                   # v7-5: Knuth; no ordering condition
    s = x + inc; bp = s - x; return s, (x - (s - bp)) + (inc - bp)
def comp_add(x, dx, c, slow):                                          # slow: no-grad mask r*dt < 2**-16 (or head can reach < 1/30 d)
    s, e = two_sum(x, dx + where(slow, c, 0.))
    return s, where(slow, e, 0.).detach()                              # fp32 carry, stored only where slow
def expm_gap(L, dt_gap, gap_idx, s):                                   # v7-6: fp64, degree 12, on the gapped bucket only (<= 8, padded)
    Lg = L.index_select(0, gap_idx).double(); X = (dt_gap / 2.0 ** s)[:, None, None, None, None] * Lg
    I = eye_like(X); G = I
    for n in range(12, 1, -1): G = I + X @ G / n
    F = X @ G
    for i in range(25): F = where((i < s)[:, None, None, None, None], offdiag_clamp0(2 * F + F @ F), F)
    return F.float()                                                   # scattered back by the caller; frame streams use fp32 degree 8
class CovPrep(Function):                                               # v7-7: (Sp, S0, X, a) -> (U, lev); saves packed Sp only
    @staticmethod
    def forward(ctx, Sp, S0, X, a):                                    # [B,7,G,8385] fp64, [8385], [B,7,J,129], [B,7]
        Sb = unpack(S0) + a2(a) * (unpack(Sp) - unpack(S0)); U = Sb @ X.transpose(-1, -2)
        ctx.save_for_backward(Sp, S0, X, a); return U, (X * U.transpose(-1, -2)).sum(-1)
class CovDown(Function):                                               # J rank-1 steps with Pi^(1/2) C^-1 Pi^(1/2), one save
    @staticmethod
    def forward(ctx, Sp, S0, X, a, Pib, C):
        Sb = unpack(S0) + a2(a) * (unpack(Sp) - unpack(S0)); Pw = whiten(Pib, C)
        ctx.save_for_backward(Sp, S0, X, a, Pib, C); return pack(block_downdate(Sb, X, Pw))
def floor_ratio(delta, p, cbar, d2bar, nu=0.5, nu0=1 / 16):           # v7-3: calibration units
    return delta / sqrt(maximum(p * maximum(1.0, nu * cbar), nu0 * d2bar))
```

Backward functions recompute Σ̄, U and lev from the packed inputs (identity 30′). **Notes:**
- Every Python branch is on a run-level flag or a host integer. `sch.gap_idx` has the fixed sizes 0, 8 and 16, captured in phase 0.
- The autocast boundary is one line. Γ, Σ, U, M, Λ, the carries and every closed form run outside it.

### 2.5 Tests: new or changed in v7 (EK1 §2.7 holds otherwise)

| Test | Content | Item |
|---|---|---|
| `coupling.ek2`, `host.ek3`, `key.ek4`, `chain.ek5`, `coupling.ej2_pooled` | bit for bit against each owner's reference forward; pooled = J = 1 corner | v7-1 |
| `rows.u` (both layouts), `rows.nonarrival_alias`, `zf.signature`, `rows.za_floor_names`, `host.self_nonarrival_runlevel` | v7-1 #1, #2, #3, #5 | v7-1 |
| `host.ev_score_finite` | x ∈ {−1, 0, 2}: the log reads clamp(x), the loss is finite, the gradient is non-zero (slope 0.01) | v7-1 #4 |
| `reading.shared`, `R.pre_hash`, `reading.ej2_corner`, `psi.cap`, `psi.freeze`, `R.alive` (N_eff ≥ 2) | one parameter object, bit-identical (q̃, ẑ) for every caller; the hash in every run | v7-2 |
| `voltd.floor_heteroscedastic`, `voltd.floor_bite` (log) | ratio 16, two regimes: bracket 0 ± 0.02 c_ℓ on both | v7-3 |
| `mom.k4_share_kept` | `k4_write = ½` stays ½ inside h | v7-4 |
| `num.slow_decay_semigroup` (extended) | the head's lowest rate; |W₀| ≫ |x|; transfer into an empty level; mask by r·Δt | v7-5 |
| `mem.reserved` (forced gap step), `gap.blind_constant` (bound), `expm.fixed` (bound 7·10⁻⁷ printed beside the measured value) | v7-6 | v7-6 |
| `coupling.saved_bytes` (whole step), `coupling.cov_backward` (packed gradcheck, fp64), `coupling.writers_one_function`, `coupling.overlap_C` (C from the schedule; J > 1 share logged), `cov.fused_parity` (only if built) | v7-7 | v7-7 |
| `floor.levels` (every rate, S's a included), `nest.ej1` at `floor_scope = plastic` | v7-8 | v7-8 |
| `gap.blind_2x2`, `gap.blind_floor_real_dt` | v7-9 | v7-9 |
| `p3.kappa_inverse` (one tensor for all hosts), `p3.ctx_inverse_eh1` (map not held fixed; Mimi route), `p3.her_rows_summaries`, `p3.sval_ctx_zero` | v7-10 | v7-10 |
| `rows.ev_var_unscored` (extended: which scale), `host.ev_k4_min_label` | v7-11 | v7-11 |
| `seat.swap_tie` (EK4-m1: mix starts at a_g = −6), `chain.c3_share` (log: the per-step eigenvalue share of C3, relabelled "time-varying certified where L_t + L_tᵀ ⪯ 0 at every step", EK5-m2) | owners' items hosted | — |
| `nest.ek1` | v6 bit for bit under its test flags | nestings |

**Nothing trains until every test passes on the home card in phase 0.** These are code tests on synthetic tensors, not experiments.

## 3. Shapes, parameters, cost and memory

### 3.1 Parameters (EK1 §3.1 holds; changes)

| Setting | Learned parameters | Change against v6 |
|---|---|---|
| S, C, td family, vol, vol × td, cause, cause × td | 0.95–1.07 M | none. c̄_r, the carries and the bucket are no-gradient buffers; Δt_blind is one scalar per family |
| S or C with `events = channels` | ≈ 1.0 M / 1.05 M | none. ω_r's initialisation changes, not its size |
| S or C with `key = inverse` | ≈ 1.22 M / 1.27 M | none. d = 32 was already v6's (G 202 k, Ẽ 33 k, W_q 12.3 k, constants < 1 k). R is frozen in every host, so its 0.25 M are pre-fit parameters, not trained in the host |
| coupling | ≈ 0.70 M at EH1's width; ≈ 1.02 M at equal parameters; + P_R 0.5 k under `regressor = inverse` (R frozen) | none (C is from the schedule) |
| chain | ≈ 1.26 M (m = 6); ≈ 1.28 M with momentum | none |

### 3.2 Compute per frame (both seats, B = 1, forward; multiply-adds)

These are EK1's figures with three changes:
- TwoSum costs 6 flops instead of 4, but only under the mask. The map pair stays ≈ +4–8 % step time, and the chain falls toward EK5's +1–2 %.
- `CovPrep`/`CovDown` add ≈ +4 % on the coupling step.
- e^him adds one E_in pass for his seat under `ctx_other = inverse` (≈ +0.2 M).

The range across settings stays **1.9–19 M per frame**. Every setting fits a live 10-Hz budget on the Mac.

### 3.3 Memory: peaks and headroom, in both hardware classes

**Home card:** 24 GiB. The CUDA context and a display leave ≈ 22.5 GiB (display) to 23.5 GiB (headless). Reserved is taken as allocated × 1.05–1.15, an assumption that `mem.reserved` replaces in phase 0. The B = 48 trigger is 21.5 GiB reserved headless and 21.0 with a display. **Data-centre class:** 80 GiB, where every row fits at B = 64 with ≥ 55 GiB to spare, so only the home column binds. These figures are private arithmetic from the EK files and CCEK2 M5, not evidence.

| Run (B, L; structure) | Allocated (GiB) | Reserved, est. (GiB) | Home headroom, display / headless (GiB) | Data-centre (80 GiB) |
|---|---|---|---|---|
| S (64, 600; single) | 10.9 | 11.4–12.5 | ≥ 10.0 / ≥ 11.0 | fits, ≥ 67 |
| C, store off / on (64, 600; single) | 12.1–16.3 | 12.7–18.7 | ≥ 3.8 / ≥ 4.8 | fits |
| **A0 (64, 600; two-level 100/25)** | 16.3–18.6 | 17.1–21.4 | with a display, the 21.0 trigger moves it to **B = 48** at the upper estimate: ≥ 1.9; headless at 64: ≥ 2.1 | fits at 64 |
| C with `key = inverse` (join; R frozen; e^him) | 12.6–13.9 | 13.2–16.0 | ≥ 3.5 / ≥ 4.5 | fits |
| S or C with `events = channels`; join with key | 12.0–15.0 | 12.6–17.3 | ≥ 5 / ≥ 6 | fits |
| Coupling lean (`cov_per = person`) | 9.5–14.4 | 10.0–16.6 | ≥ 5.9 / ≥ 6.9 | fits |
| **Coupling, ten groups, B = 48, `CovPrep`/`CovDown`, J inside one Function** | 12.6–14.7, + the backward's unpacked working set 1.8–2.7 (its own line) | 15.1–19.5 | **≥ 3.0 / ≥ 4.0** (without the split: 17–24, no headroom) | fits at 64 |
| **Chain m = 6 (two-level 50/7), gap bucket, fp32 carry under mask** | 12.9–15.2 (+0.72 carry included) | ≤ 17.8 | **≥ 4.7 / ≥ 5.7** (without the bucket: ≥ 2.7) | fits |
| **Chain m = 8, B = 48, gap bucket** | 15.9–18.9 at 64 (reserved 17.6–21.8, so B = 48 by the trigger); ≤ 19.7 at 48 | ≤ 20.7 at 48 | **≥ 1.8 / ≥ 2.8** (negative at 64 without the bucket) | fits at 64 |
| td family, vol × td (single) | 9.6–12.8 | 10.1–14.7 | ≥ 7.8 / ≥ 8.8 | fits |
| EK4 standalone; **R pre-fit (d = 32)** | 3.7–8.6; < 2.3 | ≤ 9.9; < 2.6 | ≥ 12.6 / ≥ 13.6 | fits |
| Events standalone (128) | 6.7–10.7 | ≤ 12.3 | ≥ 10.2 / ≥ 11.2 | fits |

**The binding rows are A0, the ten-group coupling and the chain at m = 8.** With v7-6 and v7-7 in place, **every run keeps ≥ 1.8 GiB reserved headroom with a display** (A0 and chain m = 8 through their B = 48 triggers). **Headless, every run keeps ≥ 2.1 GiB** (A0 at B = 64, upper estimate), and every other row keeps ≥ 2.8. This is CCEK2 M5's conclusion re-derived on v7's rows, with A0's headless figure stated separately. Headless remains a stated precondition (`mem.display_guard`).

## 4. Training data and objective (EK1 §4 holds)

- **Data:** the Seamless Interaction **train** split. Both people's 65 cleaned features and validity are cut into 100 ms windows. Lives are chained by the harness's iterator. Gaps between interactions follow the **synthetic gap law** (labelled, v7-9).
- **Input validity (v6-14 kept):**
  - face zeros are values, not NaN;
  - `face_present` is validity for `face_bs`, `head_deg` and `face_ch`;
  - every `where` precedes every cast and convolution;
  - `data.nan_free` and `data.invalid_invariant` run on both fp64 paths (`CovPrep`/`CovDown`, the gap bucket), on the event head and on R.
- **Objective:** L_pred is the masked Gaussian NLL of both people's observed features at 2–30 s horizons, on the reads (3)/(3·i)/(3·k). Added terms:
  - each setting's own learned-state terms, as EK1 lists them;
  - EK3's event score L_EV on hosted event rows, with the ratio target and the straight-through clamp;
  - the VIB term;
  - R's L_pair, **in R's pre-fit only**, on her frames only.
- **No term rewards, scores or selects his expressions.** His features appear only as prediction targets and, in weak forms, as context. Under the strong forms they reach context only through R, its responsibilities and his validity bits (v7-10). No act is generated or scored.
- **Learned, not derived:** every rate, gain, key, depth head, momentum weight, reading and noise is fitted to this objective. The constants are labelled engineering constants (ν, ν₀, ε, r_max = 20, the 2⁻¹⁶ mask, the bucket of 8, the 0.01 straight-through slope). None encodes a behavioural law. **No named situation, behaviour or emotion category appears in any line, head or row.**
- **Batching and sequence length:** EK1 §5.1, unchanged. Chunks of 600 frames (60 s) at B = 64, or 48 by the reserved-memory rule. State is carried and detached between chunks. Two-level checkpoints are used where EK1 §2.6 lists them.

## 5. Recipe, gate, baselines (EK1 §5 holds)

- **Gate:** 20 % of a full run, for every supported setting. The setting's prerequisites in v11's §B.4 must have passed.
- **Baselines** are EK1's: GRU, Mamba-2, GDN, TXL, WST, EB1, ν = ∞, GDN-κ. **The gap-blind 2 × 2** is a baseline cell per family (v7-9).
- **Budget:** priced in §B.1 and §B.2 in both columns.

## 6. Comparison with existing operations (EK1 §6 holds; what v7 changes in the comparison)

- **Attention (Transformer, TXL):** retrieval over a window with no carried state across a gap. Under the synthetic gap law, attention has nothing to carry beyond its cache, while each setting here carries a learned state over an exact Δt (or Δt_blind). R plays the role of a learned, frozen read-out of her own body, like an encoder, but it is generative-inverse: the reading is the posterior under her own generator, not a learned query.
- **SSMs (S4, S4D, Mamba):** the chain is a diagonalisable positive SSM at fixed couplings, with time-varying couplings, a yield, depth access and an exact long-gap step. v7's TwoSum carry makes year-scale modes exact in fp32, which S4-class models get from fp64 kernels or a log-parameterisation.
- **Linear attention and fast weights (DeltaNet, GDN, Titans):** S is a delta-rule fast weight with an elastic part. C is the Kalman fast weight (a per-row precision). The coupling is a Kalman fast weight on a regressor of both people, with an exact block update over concurrent writers. v7's overlap correlation makes that block update honest about shared frames, which none of these models represents.
- **LSTM/GRU:** gated cells with fixed capacity per unit and no exact long-gap step. The GRU is the first gate baseline.
- **NTM/DNC:** content addressing with allocation. Here addressing is by sparsemax keys (encoder or R's reading) with no allocation. The store tier is the nearest analogue.
- **What is original in v7 is engineering, not mechanism:** one body map literally shared and hash-checked by every Principle-3 strong form; a changeability floor in calibration units; a compensated decay that is exact at the operator's one-year column.

## 7. Ingredients, and what was left out (EK1 §11 holds; additions)

- **Ingredients added:**
  - Knuth's TwoSum (TAOCP vol. 2, §4.2.2, from memory);
  - Bryson–Henrikson correlated-measurement Kalman update (from memory, via CCEK1);
  - the pooled-latent pairing term, as in mixtures of factor analysers with common loadings (Baek, McLachlan and Flack 2010, from memory, via CCEK1);
  - EK3's share ratio and EK5's weight w;
  - EK4's mask.

  The X-files are cited through their owners: EF1–EK1 for the map, EJ2/EK2 for the coupling, EJ3/EK3 for events, EJ4/EK4 for R and the join, EJ5/EK5 for the chain.
- **Left out:**
  - a fused Triton coupling kernel (conditional on κ̂ > 2.0; no budget assumes it);
  - EK4's per-module pairing term as a replacement (allowed only as an addend);
  - a per-stream `self_nonarrival` draw in main runs;
  - a moving r_max;
  - EK2's and EK4's context-free blind constants as the main blind definition (kept only as a second labelled baseline);
  - any carried reading inside the map or the coupling (refused, as before);
  - R8-k's `mark_input = reading` (EL2's item; the route stays "not opened").

## 8. What could reach Claude

Nothing. No line, head or row produces text, and **no fixed text for Claude is proposed**. The forecast handle and every route to it are guarded (§B.7).

---

# §B. Harness v11 (exempt from the count)

v11 is EK6's v10 with every EK critic objection to EK6 repaired, re-priced on the EK files, and bound to code base v7. **It decides no operator switch, chooses no training set, ranks no set, and proposes no fixed text for Claude.** The final training set is the operator's (brief.md S0, Q16). The run order and the cut order are engineering, fixed here.

## B.0 What v11 changes from v10, in one list

1. **The decision-ready table is re-summed on the EK files' prices.** It covers the three EK critics' sets and the three EJ critics' sets, side by side, in both hardware columns, and none is ranked (B.1, B.2).
2. **The run order** places R's pre-fit, EK3's frozen head H\* and J-a's head before their hosts. Events standalone now comes before hosted (B.3).
3. **The K4 flip check is extended to tie-breaks**, and the file states where the check can be read (B.6).
4. **`own.time`'s second ground** becomes a labelled sub-row, "absence flow" {moves; only fades (`leak_only`)}. It is drawn, settable live and has no default, and a per-entrant stance column is added (B.5).
5. **Eight new route rows** are added, and R8-k is marked "not opened" (B.7).
6. **The event-row scale** for the keep and dilute statistics is set (v7-11; B.10's singular-evening row).
7. **One gap-blind definition** (a 2 × 2) and one floor rule under it, compared per floor level (v7-9; B.6).
8. **The strong form of Principle 3 is defined once** for every host (v7-10; B.8).
9. **Cut step 1 gains its eligibility condition, and step 10 counts the EK critics' picks** (B.9).
10. **Registry additions** from all three EK critics (v7 §2.5). `reading.shared`, `R.pre_hash` and `psi.freeze` are gate prerequisites of every Principle-3 arm (B.4).

## B.1 The decision-ready table: six critics' first sets, re-summed on the EK files (none ranked, none chosen)

**Columns.**
- *Data-centre* is A100-80G-class GPU-hours.
- *Home* is one 24-GB RTX 3090/4090-class card: data-centre × κ, with κ = 1.3 / 1.6 / 2.0 on the central figure. Phase 0's κ̂_type replaces κ.
- *Span* runs from data-centre low × 1.3 to data-centre high × 2.0.
- *Days* = home hours ÷ 24, on one card running continuously.

**The order of the columns is the critics' round and numbering, not a ranking.** Which set is trained is the operator's decision. The arithmetic is private (/tmp/claude-0/EL1/sets.py) and is not evidence.

**Every figure includes v7's deltas where the set touches them:**
- R pre-fit at d = 32: 1.0–2.0, central 1.5 (EK2's figure; EK4's 0.3–0.8 was at d = 16);
- `CovPrep`/`CovDown` on the coupling: +0.5–1.5;
- e^him on the join: +0.1–0.3.

| | **CCEK1's set** | **CCEK2's set** | **CCEK3's set** (= CCEJ3's) | **CCEJ1's set** | **CCEJ2's set** |
|---|---|---|---|---|---|
| **What the critic named** | the map family on v6 (now v7) with EH2 inside; EK2's coupling lean, hosted; EK4's `key = inverse` join, lean, with one R; H, E, g4, flip ×2 | H10 + E₃′ + P1 + P2 + EK4 join lean + EK2 lean + g4 + flip ×2 | EK1 C and S with EH2; EK4's key, both rows, with the mask; EK5's chain lean with `leak_only`; EK2 and EK3 gates | map family with EH2 inside; EJ2 lean, hosted; events gates | A+ (map family, EH2, EH4-C pair, EH3); EJ2 lean (`cov_per = person`); events hosted |
| **Blocks on EK prices** | H + E₃′ + P1 + P2 + K2-lean + K4J-lean + R + g4 + flip ×2 | the same blocks as CCEK1's (the critic's sum omitted R) | H + E₃′ + P1 + P2 + K4J + K5-lean + R + g3 + g4 + flip ×2 | H + E₃′ + P1 + P2 + K2-lean + R + g4 + flip | H + E₃′ + P1 + P2 + P3 + P5 + K2-lean + K3-hosted + R + g4s + flip ×2 |
| The critic's own figure (data-centre central) | 181.4 (on v10 blocks) | 188.2 | 207.8 (on v10 blocks) | 151.4 | ≈ 218 |
| **Data-centre, low–high (central)** | **134.8–251.9 (190.8)** | **133.2–248.1 (188.2) as summed; 134.8–251.9 (190.8) with R and v7's deltas** | **152.1–285.4 (218.8)**; with EK5's own lean figure 27.4: 148.7–273.6 (211.2); with the join lean in place of both rows: 137.1–259.4 (197.8) | **124.5–234.4 (177.4)** | **165.8–308.9 (235.3)** |
| Data-centre days (central) | 8.0 | 7.8 / 8.0 | 9.1 (8.8; 8.2) | 7.4 | 9.8 |
| **Home central at κ = 1.3 / 1.6 / 2.0 (GPU-h)** | **248 / 305 / 382** | **245 / 301 / 376** (with R: 248 / 305 / 382) | **284 / 350 / 438** (274 / 338 / 422; 257 / 316 / 396) | **231 / 284 / 355** | **306 / 376 / 471** |
| **Days on the home card at κ = 1.3 / 1.6 / 2.0** | **10.3 / 12.7 / 15.9** | **10.2 / 12.5 / 15.7** (with R: 10.3 / 12.7 / 15.9) | **11.8 / 14.6 / 18.2** (11.4 / 14.1 / 17.6; 10.7 / 13.2 / 16.5) | **9.6 / 11.8 / 14.8** | **12.7 / 15.7 / 19.6** |
| Home span (GPU-h); days | 175–504; 7.3–21.0 | 173–496; 7.2–20.7 | 198–571; 8.2–23.8 | 162–469; 6.7–19.5 | 216–618; 9.0–25.7 |
| v10's figure for the same set (EJ prices), and why it moved | — | — | 207.8 → 218.8: P1 58.7 → 62.0 (EK1 prices `comp_add`); join 28 → 34 (EK4); R +1.5 | 163.7 → 177.4: P1 +3.3; coupling lean 23 → 31 (EK2: `writers = each`, J-a gate arm, packed Σ); R +1.5; v7 +1.0 | 222.1 → 235.3: P1 +3.3; coupling lean +8; events hosted 24.5 → 23.9; R +1.5; v7 +1.0 |
| **Trained to full runs in the first wave** | S, C, C/slot, store gated, gap-blind 2 × 2 cells; EH2; coupling lean (lean ×3, inverse ×1, static ×1); join lean (χ = 1 and the strong row, EH1-C at equal parameters) | as CCEK1's | S, C, C/slot, store gated, blind cells; EH2; join both rows (χ = 1 ×3; strong ×1); chain lean (main, Foster-positive, matched S, long run) | S, C, C/slot, store gated, blind cells; EH2; coupling lean | as CCEJ1's, plus EH4-C pair, EH3, events hosted |
| **Gated only** | events standalone and hosted (g4), including the join gate if priced | as CCEK1's | coupling (g3, J-a as an arm after its head); events (g4) | events (g4) | events standalone (g4s) |
| **Principle 3's strong form in the first wave** | the join's strong row (χ = 0 ∧ `ctx_other = inverse`), 1 seed. The coupling's `regressor = inverse` seed is **"weak form (inverse regressor, raw context)"** unless it runs at `ctx_other = inverse` | as CCEK1's | the join's strong row, 1 seed | **"weak form (inverse regressor, raw context)"** unless booked at `ctx_other = inverse` | as CCEJ1's |
| **Operator rows drawn and scored beyond the shared ones** (singular evening, keep, floor and pull, K4, `cause_birth`) | `partner_maps` in the coupling only if `iter.partner_changes` > 0. **No `omission.stings` level is trained beyond gate scale.** The absence flow is not trained | as CCEK1's | `write_depth` (× 3, per `readout`); **the absence flow {moves; only fades}**, drawn ½ per life (chain). `nonarrival` at gate scale only | as CCEK1's (no `omission.stings` level beyond gate scale) | `nonarrival` (hosted levels × 3, per K4 reading); `partner_maps` as CCEK1's |
| Not trained in the first wave (second-wave slots) | EH4-C pair, EH3, events, model of the other standalone, chain | as CCEK1's | EH4-C pair, EH3, coupling, events, model of the other standalone | EH4-C pair, EH3, events, join, model of the other, chain | join, model of the other, chain |

**Reading the table (facts, no ranking).**
- **On the EK files, CCEK1's and CCEK2's sets are the same blocks.** They differ only in that CCEK2's sum left out R's pre-fit, which its join's strong row needs. Both are 190.8 central with v7's deltas.
- CCEK3's set equals CCEJ3's. It differs from CCEK1's and CCEK2's by putting the chain lean (35) in place of the coupling lean (31), and the join's two rows at full form (34) in place of the lean join (13).
- At κ = 1.6, the sets run from **11.8 days (CCEJ1's) to 15.7 days (CCEJ2's)**. The spans overlap widely, because per-epoch figures are estimates and κ has not yet been measured; phase 0 narrows both.
- **Adders and substitutes, each priced alone** (data-centre central; home at 1.6; days at 1.6):

  | Change | Data-centre | Home | Days |
  |---|---|---|---|
  | store tier | +31.8 | 51 | 2.1 |
  | EH4-C pair | +22.9 | 37 | 1.5 |
  | EH3 | +14.8 | 24 | 1.0 |
  | EK5 chain lean | +35.0 | 56 | 2.3 |
  | (EK5's own figure) | (+27.4) | (44) | (1.8) |
  | two more join seeds | +6.4 | 10 | 0.4 |
  | EK3 events hosted lean **in place of** the coupling lean | −19.4 | −31 | −1.3 |
  | EK3 standalone | +20.0 | 32 | 1.3 |
  | EK3 both | +≈ 44 | 70 | 2.9 |
  | EK2 full **in place of** lean (main arm at κ ≈ 2.3) | +43 | ≈ 99 | 4.1 |
  | EK4 standalone | +53 | 85 | 3.5 |
  | EK4 standalone lean | +23 | 37 | 1.5 |
  | chain full | +84 | 134 (147 at κ_chain 1.75) | 5.6 |
  | without the coupling (CCEK1's and CCEK2's sets) | −32.0 | −51 | −2.1 |

## B.2 Blocks on the EK files (data-centre, low–high (central))

| Block | v10 (EJ prices) | **v11 (EK files)** | Source |
|---|---|---|---|
| H10 harness items | 10.9–21.5 (16.2) | 10.9–21.5 (16.2) (v7's tests are inside its +0.3–0.6) | EK6 |
| E₃′ evaluation | 10.4–20.5 (15.5) | 10.4–20.5 (15.5) (tie-break flip passes ≤ +0.1, inside) | EK6 |
| **P1 map family on v6/v7, store gated, blind cells** | 41.9–75.5 (58.7) | **43.6–80.5 (62.0)** (carried until κ̂; v7's masked carry can lower it toward v10's) | EK1 |
| P2 EH2; P3 EH4-C pair; P5 EH3 | 42.7; 22.9; 14.8 | unchanged | EK6 |
| **K2 coupling full; K2-lean** | 56; 23 | **51–102 (74); 22–44 (31)**, + `CovPrep`/`CovDown` 0.5–1.5 | EK2 |
| **K3 events standalone; hosted; both; join; hosted lean** | 20.5; 24.5; 45 | **13.5–26.5 (20.0); 17.5–30.4 (23.9); ≈ 44; 12.1–21.0 (16.6); 8.5–14.8 (11.6)** | EK3 |
| **K4 model of the other standalone; lean; join; join lean** | 42; 22; 28; 17 | **36–70 (53); 16–30 (23); 25–43 (34); 10–17 (13)**, + e^him 0.1–0.3 | EK4 |
| **R pre-fit (d = 32)** | 0.3–0.8 (0.55) | **1.0–2.0 (1.5)** | EK2's figure at d = 32 |
| **K5 chain full; lean (harness block); lean (EK5's own)** | 82; 35; 27 | **54.9–113.2 (84); 22–48 (35); 18.6–36.2 (27.4)** | EK5 |
| g3; g4; g4s; flip per block | 3.9; 7.35; 3.4; 0.2 | unchanged | EK6 |

## B.3 Run order, in one list (engineering, fixed)

1. **Phase 0** (≈ 6 home hours, CCEK2's figure):
   - every v7 test (§A 2.5) and every v10 test, for every entrant in the set and for the gated fields;
   - `perf.card_timing` on the real iterator (κ̂_type, both fp64 paths live);
   - `mem.reserved` with a **forced gap step** and `mem.display_guard`;
   - `det.bitwise`;
   - `iter.partner_changes`.

   **Output:** the card plan restated in both columns. Nothing is cut.
2. **R's pre-fit** (once per programme, before any Principle-3 run: the coupling's `regressor = inverse`, the join, J-d, any strong row).
   - Alive checks: N_eff ≥ 2, `psi.cap`, `psi.freeze`.
   - Then `R.pre_hash` is logged. A failed alive check means "not implemented" for every strong form, never "worse".
3. **GRU gate** (fixes β; two seeds give the borrowed SD for gate-scale choices).
4. **EH5-P's gate**, if P4 is in the set.
5. **The map family's gate**, v7 against v6 (`nest.ek1`). Then the **hosted smokes** for every supported setting and the gap-blind 2 × 2 cells.
6. **After C/slot passes:** EH2's gate and EH4's C-pair gate. After both, EH3's gate if P5 is in the set.
7. **The store gate**, after C passes.
8. **Events: the standalone gate (g4s), then H\*.**
   - **H\*** is EK3's frozen head. It is fitted by the events standalone main run if that run is in the set, or otherwise by the hosted lean `learned` run.
   - H\* comes before any run that reads it: the hosted events gate, the events + key join gate, and J-a.
9. **J-a's head:** H\* frozen on both people's frames, with ω_r initialised at (1 − p̄_m)/p̄_m. It comes before the coupling's J-a arm.
10. **General baselines' gates, then the new-field gates, whatever the set.**
    - The coupling's gate (g3, with J-a as one arm after step 9).
    - The events hosted gate (g4's hosted part).
    - The join gate.
    - The chain's gate and the model of the other's gates, only if they are in the set.
    - A gate whose prerequisites (B.4) have not passed does not run. It is reported "not run: repair pending".
11. **Pre-registration freeze**, written to the run log before any full run:
    - Rule A's list and cells;
    - the flip check's readings, fractions and where each choice can be read (B.6);
    - κ̂_type;
    - T2's budget;
    - the fidelity rule;
    - **the EK critics' pick counts for cut step 10** (B.9).
12. **Full runs:**
    1. **the map family's C/slot** (the first full run; it arms the trigger);
    2. GRU;
    3. the map family (C, S, GDN-κ, the better GDN, EB1, ν = ∞);
    4. the gap-blind 2 × 2 cells;
    5. the bias run;
    6. EH2 (EH2, `cause_per = bin`, no births, prior-only);
    7. EH4's pair;
    8. EH3;
    9. EH5-P;
    10. **new-field blocks in the set:** coupling, then the `key = inverse` join, then the chain, then **events standalone** (where in the set: H\*'s source), then **events hosted** (after the standalone), then the model of the other standalone;
    11. Mamba-2, GDN, TXL, WST.

    The K4 phase applies to streams born in each run's last 20 %.
13. **Seeds** (Rule A's first), then **long runs**; Rule A's choices; **the K4 flip check on every winner and every tie-break** (B.6); the fidelity reports; the gap-blind labels per floor level.
14. **Evaluation** on `eval_disjoint` test, after all selection on dev.
15. **Second wave:** v10 §13 step 12's order and substitutions, with the block names of B.2. The `key = inverse` join cannot enter the second wave before R's pre-fit has passed. Events hosted cannot enter it before H\* exists.

## B.4 Gate prerequisites per field (v10 §9.2 holds; additions)

- **Every Principle-3 arm** requires `reading.shared`, `R.pre_hash`, `psi.freeze`, `p3.kappa_inverse` and `p3.ctx_inverse_eh1` (map not held fixed).
- **Coupling** requires `coupling.ek2`, `coupling.saved_bytes` (whole step), `coupling.cov_backward` (packed), `coupling.writers_one_function` and `coupling.overlap_C`.
- **Events** require `host.ek3`, `host.ev_score_finite`, `rows.ev_var_unscored` (scale), and H\* for the hosted gate.
- **Chain** requires `chain.ek5`, `mom.k4_share_kept`, `num.slow_decay_semigroup` (lowest rate), `mem.reserved` (forced gap step) and `gap.blind_2x2`.
- **vol × td** requires `voltd.floor_heteroscedastic`.
- **S** requires `floor.levels` (S's a included).

## B.5 `own.time`'s second ground: a labelled sub-row with `leak_only` settable live, and the per-entrant stance column

### B.5.1 The sub-row (CCEK3's serious objection on EK6; EK1 m1)

- **"Absence flow"** is a labelled sub-row of `own.time`'s second ground: whether her state keeps moving during an absence, or only what she holds fades.
- **Values: moves**, which is Rule A's value, `gap_rates` ∈ {context, static}; and **only fades**, which is `leak_only`.
- It applies to the chain only. It is **drawn ½ / ½ per life, scored per cell, settable live, and has no default.** None of its values is labelled default or chosen.
- **Rule A chooses only between context and static, inside "moves"** (at the raw clock, per floor level). It never chooses between "moves" and "only fades".
- **`leak_only` leaks from the same source as Rule A's value.** Its leaks ℓ_k are the same heads, so it is paired with whichever of context and static Rule A keeps. Both pairs are trained, because the draw happens before Rule A's choice.
- **The sentence printed beside every result:** "At pull off and floor none, `leak_only` leaves U changed only by the chain's own learned leaks ℓ_k; it is not the stopped clock."
- It costs nothing extra in training (the draw is already booked) and takes no new u slot (§A 2.3).
- It is added to B.13's "not decided" list.

### B.5.2 Per-entrant stance column (a placement fact by construction, not a realisation; CCEK3 §2.6 item 1)

| Entrant | Stance during an absence, by the lines as written | Settable? |
|---|---|---|
| EH1-S (S, S/slot) | **moves**: the two-rate step transfers elastic content into the map across a gap (consolidation) | no; by construction |
| EH1-C, C/slot, td-C | **fades**: relaxes toward the prior (Λ₀, W₀) | no |
| EH2, EH3 (cause) | **fades**: η relaxes toward η₀ | no |
| vol, vol × td | **fades**: A toward A₀, M toward W₀ | no |
| td-spread | **fades** | no |
| coupling (EK2) | **fades**: Γ toward Γ₀, Σ toward Σ₀; the lag filters fade toward the population mean | no |
| events (EK3) | **fades**: the fast part relaxes onto the slow part, and the slow part toward its rest | no |
| model of the other (EK4) | **moves**: the slots relax toward a context-set Z^∞; `gap_target` {context, static} is reported | no |
| `key = inverse` join; `events = channels` | the host's stance (S moves; C fades) | no |
| **chain (EK5)** | **both**: moves (context or static) or only fades (`leak_only`) | **yes: the absence-flow sub-row** |
| any entrant at `gap_carry = blind` | its clocked stance, evaluated at Δt_blind (a baseline, labelled) | — |

## B.6 Rule A v11 and the K4 flip check

### B.6.1 Rule A's list (v10 §10.1 holds; changes)

- **Map:** `za_floor` takes the values **{row, model}**, tie `row`; `row` is the ratio floor (v7-3). `gap_carry = blind` is compared **per floor level, never pooled**, in its 2 × 2 cell (v7-9), and it changes only a label.
- **Coupling:** `writers` {pooled, each}, tie pooled, labelled "exact to the logged spread"; it is also labelled "unpowered by schedule" if fewer than 1 % of steps have J > 1. `regressor` stays under the fidelity rule.
- **Chain:** `gap_rates` {context, static}, **inside "moves" only**, at the raw clock, per floor level, tie context. **`leak_only` is no longer in this list.** It is a drawn sub-row value (B.5).
- **Events:** `self_nonarrival` is a run-level gate arm, reported and outside every switch.
- **Cells:** the chain's extension is `write_depth` (3, per `readout`) × absence flow (2) = **1,050 cells**, at f = 1/32 on keep-unset cells and 1/64 on keep-set cells. The total evaluation is unchanged. Every other extension is as in v10. `nonarrival` cells are **reported per K4 reading**.

### B.6.2 The K4 flip check, extended to tie-breaks, and where it can be read (CCEK3 §2.6 item 4; CCEK2 M8)

Steps 1–4 and 6–7 of v10 §10.4 hold. **Changes:**
1. **Scope:** the check runs on every Rule A outcome: a winner, a level-dependent result, **and a labelled tie-break.**
2. **Outcomes:**
   - **A significant difference in either direction under any powered reading** turns a winner into **"reading-dependent: both kept"**, and turns a tie-break into "reading-dependent: both kept" as well.
   - **The printout names every underpowered reading** for every choice.
   - **"Checked under all six K4 readings" is printed only if no reading was underpowered.** Otherwise it prints "checked under k of six; underpowered: …".
3. **Carry rule:**
   - Downstream runs (joins, the second wave, the cross-family slice) use the arm the labelled tie-break names, labelled **"reading-dependent upstream"**. No reading is preferred by position.
   - When the operator sets a reading under which the comparison was underpowered, the live arm is Rule A's outcome, labelled **"unchecked at this reading"**.
4. **Where it can be read** (fixed at the freeze, step 11):

| Choice made at | Readable? | Where printed |
|---|---|---|
| full scale (after seeds, step 13) | **yes**, on the same `eval_disjoint` dev chains as Rule A | the Rule A report, beside each choice, with d_ρ, power per reading and the bias run's d_ρ |
| gate scale, where the gate drew K4 from step 0 (EK3's K4-phase gate run; any gate paired with a bias-run arm) | **yes, at gate scale**, labelled "gate scale" | the gate report |
| gate scale, any other gate | **no**: printed **"not checkable at gate scale"**; the choice carries that label until a full-scale run re-checks it | the gate report and every downstream label |

**Cost:** the tie-break passes add ≤ 0.1 GPU-h data-centre per set, inside E₃′. **The check chooses no reading.** It never names a reference, never weights readings, never changes a K4 share or phase, and never feeds a loss.

## B.7 `seek.forecast`: the route registry, with the eight new rows (CCEK3 §2.6 item 3)

v10 §7 holds. **No entrant scores, ranks or chooses an act.** Every guard carries one label: **"encodes no act path; broader than off; not the record's direct-effect form."** A route that an entrant's file does not list is a compliance failure.

| # | Route | Entrant | Test |
|---|---|---|---|
| **R7-e** (≡ v10's R7-ε) | the read of his event rows at a substituted mark history of hers ("how his timing would follow a change of hers"); the frozen head and F_α's mark input are private | coupling, J-a (EK2) | `guard.ja_marks` |
| **R7-s** | the frozen body map is one object for several callers; the guard covers every caller, EK4's included | shared R (EK2) | `guard.reading_callers` ≡ `guard.reading_shared` ≡ `guard.R_doors` |
| **R8-hi** | a counterfactual frame of hers sent through H\* into x's mark bits and through R into the key, then to his event rows | events + key join (EK3) | `guard.marks` with `guard.ej4_doors`, jointly: `guard.join_marks_key` |
| **R8-f** | H\*'s convolution applied to frames she did not produce | events evaluation (EK3) | `guard.frozen_head_inputs` (H\* callable only by the stream iterator on recorded frames) |
| **D2′** | a counterfactual frame of hers → the third slot written with her seat's gains → W_⋄, Π_⋄ → his forecast (order 1+) | model of the other (EK4) | TI8b′ |
| **D10** | R's `pre` checkpoint: no public function takes a candidate frame, latent or module of hers and returns a reading used by a forecast; loading is read-only and hash-checked | R (EK4, every host) | `R.pre_hash`, `guard.R_doors` |
| **D11** | her `vad_live` kept in κ_t → D_θ → his rows: a recorded input only; no argument takes a candidate κ | strong rows (EK4; every host by v7-10) | `guard.ek4_doors` |
| **R-χ6** | the passivity log's H(iν) and the carry curve's reset pass: logs and evaluation only; no public function returns them to a module | chain (EK5) | `guard.chain_logs` |
| R8-k | his marks computed from his inverse reading at a substituted frame of hers | events + key join | **"not opened"**: his marks are targets only under the strong form. The row opens only when `mark_input = reading` is written (EL2's item) |

**Handle rows (not proposed, not wired), each at `seek.forecast` / L27:** as v10, plus R7-e, R7-s, R8-hi, D2′ and D11.

## B.8 One fidelity rule for every Principle-3 arm (v10 §8 holds; the strong form defined once)

| Arm | Strong form | Weak form |
|---|---|---|
| coupling `regressor` | `regressor = inverse` **∧** `ctx_other = inverse` | `projection`; or **"weak form (inverse regressor, raw context)"** at `ctx_other = raw` |
| model of the other `ctx_other` | `inverse`, with EK4's mask | `raw` |
| the join | χ = 0 ∧ `ctx_other = inverse`, with EK4's mask, her rows only in P_m and the summaries | χ = 1 |
| events hosted under `ctx_other = inverse` | his marks out of x; κ by `p3.kappa_inverse` | as written |

- **One body map:** R as in v7-2. If `reading.shared` fails, every strong form is "not implemented", never "worse".
- Rule 2's compliance tests add `p3.kappa_inverse`, `p3.her_rows_summaries`, `p3.sval_ctx_zero` and `R.pre_hash`.

## B.9 The cut rule (engineering; fixed)

**Trigger:** v10 §12.1 is unchanged.
- **Before the first full run, nothing is cut.**
- The trigger is armed after the map family's C/slot full run.
- **T1 (timing):** measured time per epoch > 1.3 × κ̂_type × the table's top for that run type, both on the real data path.
- **T2 (calendar):** spent hours plus remaining hours exceed the budget. The budget is the operator's stated figure, or otherwise the set's restated card-plan high.
- Steps are applied one at a time until T2 no longer holds. Each step is logged and reported, and open to the operator's override.

**Cut order (changes to v10 §12.2):**
1. **κ̂_coupling > 2.5 swap**, applied only where K2 full is in the set **and the lean arm (`cov_per = person`) has passed EK2's calibration rule.** That rule requires mean z² per person × validity class, on frames ranked by masked share, to lie in [0.8, 1.25].
   - If the lean arm has not passed, the swap is not available. The step is skipped and logged.
   - The fused kernel (v7-7) is tried first if it was built and passed `cov.fused_parity`.
2. Through 8: as in v10.
9. **Lean forms, block by block,** lowest-ranked by step 10's count first, new-field blocks first among equals:
   - K5 full → K5 lean;
   - K4 standalone → K4 lean, and K4J → K4J-lean;
   - K2 full → K2-lean;
   - K3 both → K3 hosted, then K3 hosted → K3 hosted lean;
   - then P3 → P3-lean; P5 → P5-lean; P4 → P4-lean; P1 → P1-lean.
10. **One pick moves to the second wave:** the pick with the **fewest first-wave picks among the three EK critics** (the latest completed critique round at the freeze; if round EL's critics have completed by the freeze, their counts replace these). Ties go to the larger central cost, then to the pick later in the run order. **P1 is never moved.** Labelled "engineering".

    *For illustration only, on the EK critics' picks:*
    - P1 three, P2 three, the `key = inverse` join three (CCEK1 lean, CCEK2 lean, CCEK3 both rows), coupling lean two (CCEK1, CCEK2), chain lean one (CCEK3).
    - Every other pick has none: events standalone and hosted, EH4-C pair, EH3, EH5-P, the store tier, the model of the other standalone, full coupling, full chain.
    - So any pick with none moves before the chain lean (35.0). The chain lean moves before the coupling lean (31). Among the threes, P2 (42.7) moves before the join, and P1 never moves.

**Never cut** (v10 §12.3 holds) adds the following:
- R's pre-fit and its alive checks;
- H\* before its readers;
- **every value of the absence-flow sub-row**;
- the flip check on tie-breaks (its fraction may halve at step 7, never reach zero);
- every cell of the blind 2 × 2 per floor level.

## B.10 The configuration table: every switch on the operator's open list, one row each, all levels, none labelled default or chosen

"No place" means that no entrant has a quantity the switch could act on. A placement is a fact about where a switch could act, never a realisation. **Sub-rows are labelled sub-rows of existing switches and are never new operator questions:**
- `write_depth` is a sub-row of erasing or overlaying.
- `drain_depth` and `drain_expectation` are scope sub-rows of `mourn.drains`.
- `nonarrival` is a sub-row of `omission.stings`.
- The absence flow is a sub-row of `own.time`'s second ground.
- `gap_rates` is an engineering arm inside "moves".
- `leak_only` is a value of the absence flow.

Section references inside the cells are v10's (EK6) unless marked v11 or v7. **This file decides none of these switches.**

| Switch | Levels (as recorded) | Map family, EH2–EH5 (as written) | New fields (EK2–EK5 as written, hosted in v7) | Training |
|---|---|---|---|---|
| **The singular evening: `innovation_bound`** | off; learned; dilute at 8, 4, 2; `discount` at ℓ (labelled, not drawn) | ς or the clip (v9 §6.1); on hosted event rows the statistic uses the Bernoulli scale (v7-11) | coupling π and H_ℓ; events content; model of the other ρ_ℓ (**and the slot box at every level, "off" included: bite printed beside this row**); chain increment and h | drawn, 0.2 each |
| **`keep_singular`** | unset; level {low, mid, high} × budget {small, mid, large}; criterion {common, own}; `keep.decay` {ages, exempt}; hold {off, on}; sub-rows per §3.3 | v9 §6.2 | coupling: hold, exempt not implemented, keep cells other than `ages` "not comparable"; events: ∅ never in the keep statistic; model of the other: hold, exempt not implemented; chain: implemented | drawn |
| The keep criterion (a column of the singular evening) | common; own | v9 | per entrant (§2.4) | ½ / ½ |
| `keep_vs_drain` | exempt; reaches | live only | events, chain held units; coupling, model of the other: no kept object | live only |
| **Any permanence floor** | none; 1 per week; 1 per day; 1 per hour (half-life, one-month, one-year columns) | v9 §5.8 | §5 above | joint row, 0.2 each |
| `keep_vs_floor` | exempt; reaches | v9 | coupling reaches only; model of the other not implemented | drawn where both set |
| **The prior pull on means** | on; off (with floor none only) | `pull_means` | drawable in coupling, events, chain; model of the other on β only | cell 1 of the joint row, 0.2 |
| **Erasing or overlaying** | erase; overlay; "keep an archive when absorbing" (named) | store records, `cause_birth` (hold is protection, not overlay) | coupling, events, model of the other erase only (labelled); chain by `write_depth` | — |
| ↳ **`write_depth`** (labelled sub-row of erasing or overlaying; chain only) | top; all; learned | — | chain; meaning per `readout` (§6.2) | drawn ⅓ each, lifetime |
| **`cause_birth`** | learned; erase; overlay at A_rel (scored at 10⁻³, 1/16, ¼, 1); diagnostic cell beside, never a level | EH2, EH3 | no place in any new field | 0.3 / 0.3 / 0.3 + 0.1 |
| **K4 and its readings** | D172; (i); (ii-a); (ii-b); (iii)-kept (narrower); (iii)-excluded (faithful on data); (iii) targets-only (not drawn); broader: rates, recall, codes, retention masked; `k4_evidence`; `k4_words_input = off`; `k4_write[words] = 0`; `k4_pretraining_scope` {lived; lived and population}; `k4_scope` {face; face + head; face + head + voice}; `k4_write` per group {0, ½, 1} at shares (0.4, 0.2, 0.4) | v9 §6.5 | coupling: which streams write the coupling, the inverse masked under strict readings; events: write copy for marks and ∅; model of the other: which reach the inverse write, index, heads (W5/W6 by Principle 3); chain: gains, depth, h's input | K4 phase; bias run; **the K4 flip check (§B.6.2, v11), on winners and on tie-breaks, chooses no reading** |
| K4's word clause | w-L; w-V (both met at factor 1); factor 0 the broader third reading | every entrant | every entrant | — |
| **K4b** | as recorded (conditioning allowed; optimising and learning not); replaced by D172 | as `k4_write` at 0 with his groups still conditioning c | coupling: his channels in the regressor under (i) are conditioning | as `k4_write` |
| **ϑ_N** | realised; need-free; mix | no effect | **no effect anywhere** (EJ2's and EJ4's body maps generate her features, not acts; placement: EJ4's G the first possible site) | not trainable |
| **`own.time`** (first ground: the clock) | `absence_clock` raw / warped / stopped; `.sensed` raw / clock; `gap_replay` {0, ¼, ½, 1} | Δt in every forget | Δt in every forget; stance per entrant in §B.5.2 (v11) | raw; budget drawn |
| ↳ **absence flow** (labelled sub-row of `own.time`'s second ground; chain only; v11) | **moves** (Rule A's value, `gap_rates` ∈ {context, static}); **only fades** (`leak_only`) | — (stance by construction, §B.5.2 (v11)) | chain; `leak_only` leaks from the same source as Rule A's value | **drawn ½ / ½ per life; scored per cell; settable live; no default** |
| ↳ `gap_rates` (an engineering arm **inside "moves"**; chain only; not a level of `own.time`) | context; static | — | chain | Rule A between context and static at the raw clock, per floor level |
| **`mourn.drains`** | `partner_drain` none / configured rate / full; scopes per entrant | §6.5 | §6.5 | not drawn |
| ↳ **`drain_depth`** (labelled scope sub-row; chain only) | all (neutral); top (narrower) | — | chain | live only |
| ↳ `drain_expectation` (labelled scope sub-row; model of the other only) | yes (neutral); no (narrower) | — | EJ4 | live only |
| **`partner_maps`** | one; per partner | §6.3 | §6.3 | by `iter.partner_changes` (§6.3) |
| **`omission.stings`** (results per K4 reading, never pooled over readings) | off / on; stance rows: missing at random; not missing at random (exponential tilt); compensator in the write; non-arrival entering written state / beliefs only / evidence only | **no row; written by construction through feature innovations (not separable)** | events: evidence and beliefs always; written state through `nonarrival` (§6.1); coupling, model of the other, chain: as the map family's wording | `nonarrival` drawn |
| ↳ **`nonarrival`** (labelled sub-row of `omission.stings`; events only) | off; on with the present clock; on with the session clock (his mark only); her mark a reported arm | — | §6.1 | ½ / ¼ / ¼ |
| **`ache.ages`** | urgency grows with how long a deficit lasts / does not | **no place** | **no place**; placement fact only: in the chain kept but unheld content ages on its kernel | — |
| **`seek.forecast`** | off (the separable or interventional direct effect); on (the total effect) | **no place**; R1–R6 guarded | **no place**; R7–R10 and this round's routes guarded (§7) | — |
| **L25, L27** | L25 as recorded / narrowed; L27 off / on | **no place**; handle rows at L27 | **no place**; EJ4's ⋄ sits near L27 (placement only) | — |
| **`hostile.binds`** | off / on; scope clauses (his comfort relieving strain he caused; need his harm caused; raw or regret form) | **no place** | **no place** | — |
| **`bond.any`** | off / on | **no place** | **no place** | — |
| **`detach`** | off / on; readings (his answers; his live share; his affection toward her) | **no place** | **no place. Three candidate placements recorded, none chosen:** the coupling's her → him block with its certainty (EJ2, near "his answers"); v8's placeholder; events none (the ∅ mark writes, never releases) | — |
| **`letgo.operator`** (and `letgo.floor`) | off / on | **no place** | **no place** | — |
| **`protest.valued`** | off / on | **no place** | **no place** | — |
| **`attn.feeds`** | off / on | **no place** | **no place** | — |
| **`disclose.valued`** | off / on | **no place** | **no place** | — |
| **K9 / Q36** | as recorded | untouched | untouched | — |
| **`send_snippets`** | as recorded | untouched | untouched | — |
| **Habit exponents** (curiosity and need exponents; retention exponent ϑ_R) | each open, no value | **no place** (no act generator) | **no place** | — |
| **Guests' templates** | as recorded | no enrolment; placement `partner_maps` | **no place**; placement only: in EJ4 a guest would get his own (z^•, z^⋄) | — |
| `depth.zero_sum`, `depth.falls` | off / on each | **no place** | **no place** | — |
| `hurt.avoid`, `repay.binds`, `words.return`, `favour.charge` | off / on each | **no place** | **no place** | — |
| G.reference, G.clock, visible flush, holding-primes (built in or learned) | as recorded | **no place** | **no place** | — |
| How strict the not-harm test should be | strict / lenient | **no place** | **no place** | — |
| AB4's return window for a late gift | a fixed window / a coin-estimated discount | **no place** | **no place** | — |
| The 2 % lever bar in the first months | per year / from the second quarter on | **no place** | **no place** | — |
| The closing certainty (round AI) | as recorded | **no place** | **no place** | — |
| A partner who looks but has stopped tracking her may feed her; recalling him slows the bond's leak; reliable care earns him more of her; a cold man who understands her feeds the bond | yes / no each | **no place** | **no place** | — |
| IS-9's "world" (a recorded reading, not a switch) | its cells as recorded | **no place** | **no place** | — |
| LOW-PAST | its two wordings | **no place** | **no place** | — |
| Whether a first experiment is allowed (round AL) | the operator's | the 2026-12-21 decision names the home desktop; this harness is what would run | — | — |
| **The final training set** (a recorded decision point, not a switch; S0, Q16) | §B.1's sets (v11), full or lean, with or without the store tier and any new field | priced, none chosen | priced, none chosen | — |

**Labels added in v11 to rows above:**
- **`nonarrival`, hosted "off":** "event rows unwritten (π ≡ 0 on his event group); the feature rows still write non-arrival by construction (not separable)". EK3's standalone label is printed beside it: "off writes nothing at the moment of non-arrival; the next change writes from a state that depends on the quiet span's length (elapsed time, not separable)".
- **`nonarrival` with K4:** results are reported per K4 reading, never pooled, because ∅^•'s jump is scaled by `k4_write`.
- **K4 on his event rows:** the minimum over his groups, labelled "broader than the drawn reading on mark rows whose convolution reads a covered group" (v7-11).
- **The singular evening on hosted event rows:** the Bernoulli scale √(p̂(1 − p̂)/N) (v7-11), so a level means the same with and without `events = channels`.
- **Any permanence floor:** under `gap_carry = blind`, the floor acts on the real Δt (v7-9). S's elastic rate is floored (v7-8). If a later ruling makes this a scope reading, it becomes a labelled scope sub-row with both values drawn.
- **`cause_birth`:** "no place in any new field". EK2's misplacement of this row is corrected to the table above.
- **`partner_maps`:** unchanged. Training is decided by `iter.partner_changes` (a count, not a choice).

### B.10.1 Switches with no place in any setting (kept)

EH1 §8.1, verbatim: "**Switches with no place in any setting here:** `ache.ages` (beyond `keep.decay`), `detach`, `letgo.*`, `hostile.binds`, `protest.valued`, `bond.any`, L25, `omission.stings`, `attn.feeds`, `disclose.valued`, K4b beyond conditioning, K9/Q36, `send_snippets`, the habit exponents, guests' templates and the prior pull on means. They are listed so that nobody assumes they are wired."

**Updates since EH1, each taken from the record and none a choice made here (kept from EK1 §8.2):**
- the prior pull on means has a row (the joint (pull, floor) row);
- **L27** has no place, only handle rows;
- `omission.stings` has a drawn sub-row in the hosted events setting only (`nonarrival`, his event rows). Everywhere else a predicted movement that does not come is written as an ordinary innovation and is **not separable**.

**No place in v7:** `hostile.binds`, `bond.any`, `detach`, `letgo.operator` (and `letgo.floor`), L25, L27, `protest.valued`, `ache.ages` (beyond `keep.decay`), `omission.stings` (outside events), `attn.feeds`, `disclose.valued`, K4b beyond conditioning, K9/Q36, `send_snippets`, the habit exponents, guests' templates, and the further no-place rows in the table above. **`rows.no_place`** checks that none of them has a config entry, slot, flag or code path in any entrant in a set. `omission.stings`'s one hosted sub-row is whitelisted by name.

## B.11 Logs (decide nothing; v10 §14 holds; added)

- R: N_eff per 1,000 pre-fit steps; ψ's share at its cap; the hash.
- H\*'s hash in every reader.
- The share of steps with J > 1, and C's spread.
- `voltd.floor_bite` per regime of the key.
- The mask share of compensated tensors, per level, per 1,000 steps.
- The gap bucket's occupancy and padding share.
- Δt_blind per family, and its distance to the bound.
- C3's per-step eigenvalue share (chain).
- The absence flow's draw per life, with results per value and per cell.
- The flip check, per choice: d_ρ per reading, power per reading, "checked under k of six", and tie-break outcomes.
- The Bernoulli-scale share of singular flags on event rows.

## B.12 Every objection the EK critics made against EK1 and EK6, with the repair and where it sits

### B.12.1 Against EK1 (code base v6)

| # | Critic | Objection | Repair in v7 | Where |
|---|---|---|---|---|
| 1 | CCEK1 EK1-S1 (serious) | The per-row floor is biased on heteroscedastic rows (quiet frames read low) | The floor in calibration units: Z = δ/√max(p·max(1, ν c̄_r), ν₀ d̄²_r); identity 23″; `voltd.floor_heteroscedastic`, `voltd.floor_bite` | v7-3; §A 2.5 |
| 2 | CCEK1 EK1-m1 | v6's share normalisation undoes K4's write shares inside h | EK5's w hosted and displayed in (2·ch); `mom.k4_share_kept`; m̄ form a test path | v7-4; (2·ch) |
| 3 | CCEK1 EK1-m2 | The degree-12 figure at one day is 6.6·10⁻⁷, not ≈ 10⁻⁹ | Bound printed as ≈ 7·10⁻⁷ with the measured 8.6·10⁻¹¹ beside it | v7-6 |
| 4 | CCEK1 EK1-m3 | Fast2Sum's precondition fails on relaxation toward W₀ ≠ 0 | TwoSum on every forget; a |W₀| ≫ |x| test case | v7-5; identity 29′ |
| 5 | CCEK1 EK1-m4 | One gap-blind baseline defined five ways | One definition (a bounded learned Δt per family) crossed {clocked, blind} × {context, static}; EK2's and EK4's constants as a second labelled baseline | v7-9; B.6.1 |
| 6 | CCEK1 R-S1 (serious, with EK2 and EK4) | "One body map" is two maps (d 16 against 32; two pairing terms) | One owner, d = 32, one pooled pairing term with R's own precision, `pair_only`, pre-fit and frozen; `reading.shared`, `R.pre_hash` | v7-2; B.3 step 2; B.4 |
| 7 | CCEK2 M1 | Ten interface items differ from the owners | Each set to one value, with a bit-for-bit test | v7-1 (table) |
| 8 | CCEK2 M2 | `CovStep` cannot take an evidence that depends on its own leverage; EK2's forward saves unpacked Σ̄; packed adjoints need a factor 2 | `CovPrep`/`CovDown`, each saving packed Σ only; whole-step `coupling.saved_bytes`; packed fp64 gradcheck; J inside one Function; fused kernel only if κ̂ > 2.0, assumed by no budget | v7-7; identity 30′ |
| 9 | CCEK2 M3 | The bf16 carry fails at year-scale rates | fp32 carry under a per-step mask (r·Δt < 2⁻¹⁶, or a head that can reach < 1/30 d); test at the head's lowest rate | v7-5 |
| 10 | CCEK2 M4 | The fp64 gap path's transient on the whole batch; Δt_blind unbounded | Bucket of gapped streams (≤ 8, padded); `mem.reserved` forces a gap step; Δt_blind = 86,400·σ(θ) | v7-6 |
| 11 | CCEK2 M5 | Peaks and headroom to reconcile | Table in both columns; ≥ 1.8 GiB with a display; A0's headless figure stated separately | §A 3.3 |
| 12 | CCEK2 M6 | Hard clamps stop gradients (the event row) | Straight-through slope 0.01 outside the band, the log on the clamped value; `host.ev_score_finite` | v7-1 #4 |
| 13 | CCEK2 M7 | (as #5) | (as #5) | v7-9 |
| 14 | CCEK2 M9 | S's `floor_scope` is owed; ψ's freeze must be hosted | Drawn r_min on S's elastic rate (`plastic` a test path; a scope sub-row if ruled so); EK4's ceiling schedule and freeze in R's pre-fit | v7-8; v7-2 |
| 15 | CCEK2 on EK1, item 5 | P1 priced at 62 (EK1), not 58.7 | 62 carried until κ̂; the masked carry may lower it | B.2 |
| 16 | CCEK3 §2.1 item 1 | `own.time`'s second ground tabulated as "reported beside" | Absence-flow sub-row: drawn, settable live, no default | B.5; B.10 |
| 17 | CCEK3 §2.1 item 2 | The floor runs through Δt_blind | The floor acts on the real Δt; blind replaces only the learned part; compared per floor level | v7-9; B.6.1 |
| 18 | CCEK3 §2.1 item 3 | R's d crossed between files | d = 32 as the contract | v7-2 |
| 19 | CCEK3 §2.1 item 4 | The keep and dilute statistics on hosted event rows are not stated | Bernoulli scale; `rows.ev_var_unscored` extended; G5 column | v7-11 |
| 20 | CCEK3 §2.1 item 5 | His event rows' K4 factor is the minimum over groups | Kept and labelled "broader than the drawn reading on …" | v7-11; B.10 labels |
| 21 | CCEK3 EK4 ruling 2 | EK4's mask must hold in every strong form (κ, and his rows out of P_m and the summaries) | `p3.kappa_inverse` for all hosts; her rows only; s_val split; map not held fixed | v7-10 |
| 22 | CCEK1 EK3-m1 (hosted) | The leaky clamp can go negative inside the log | Hard value clamp, straight-through gradient | v7-1 #4 |
| 23 | CCEK1 EK2-m1 (hosted) | Concurrent writers share frames | Overlap correlation C, Π^{1/2}C⁻¹Π^{1/2}; J > 1 share logged; "unpowered by schedule" label | v7-7; B.6.1 |
| 24 | CCEK1 EK2-m2 (hosted) | J-a's mark scale | ω_r initialised at (1 − p̄_m)/p̄_m | v7-1 #4; B.3 step 9 |
| 25 | CCEK1 EK5-m1 (hosted) | Compensation chosen by initial timescale | Per-step mask on the current r·Δt | v7-5 |
| 26 | CCEK1 EK5-m2, EK5-m3; EK4-m1 (hosted) | C3 relabel; blind with static is one cell; seat swap tie | `chain.c3_share` and relabel; the 2 × 2; `seat.swap_tie` (mix starts at a_g = −6) | §A 2.5; v7-9 |

### B.12.2 Against EK6 (harness v10)

| # | Critic | Objection | Repair in v11 | Where |
|---|---|---|---|---|
| 1 | CCEK1 EK6-m1 | `reading.shared` binds a map the files do not share | R's row: d = 32, R-S1's pairing term; `reading.shared` and `R.pre_hash` are prerequisites of every Principle-3 arm | v7-2; B.4 |
| 2 | CCEK1 EK6-m2 | §3.4's blind arm contradicts the code base's | One definition, a 2 × 2, compared per floor level | v7-9; B.6.1 |
| 3 | CCEK1 EK6-m3 | Registry additions | `voltd.floor_heteroscedastic`, `mom.k4_share_kept`, the TwoSum case, `host.ev_score_finite`, `seat.swap_tie`, `reading.shared`, `R.pre_hash`, the J > 1 share log, C3's eigenvalue share | §A 2.5; B.11 |
| 4 | CCEK1 EK6-m4 | Two names for one arm (`za_floor`) | {row, model}, tie `row` (the ratio floor) | v7-1 #3; B.6.1 |
| 5 | CCEK2 on EK6, item 1 | The table is priced on EJ files | Re-summed on the EK files, six sets, both columns, none ranked | B.1; B.2 |
| 6 | CCEK2 on EK6, item 2 | Encodings and names out of line (hosted sub-row collision with `hold_stat`) | Sub-row 2 for the map family; the nested form standalone; `rows.u`; alias table | v7-1 #1–#3 |
| 7 | CCEK2 on EK6, item 3 | The run order misses three dependencies | R's pre-fit after phase 0; H\* before any frozen-head run, J-a included; hosted events after standalone | B.3 steps 2, 8, 9, 12 |
| 8 | CCEK2 M8 / on EK6, item 4 | The flip check cannot be read at gate scale | Gate scale only where K4 was drawn from step 0, else "not checkable at gate scale"; a carry rule; "unchecked at this reading" | B.6.2 |
| 9 | CCEK2 on EK6, item 5 | Cut step 1 needs EK2's eligibility condition | Added: the swap only if the lean arm passed the calibration rule | B.9 step 1 |
| 10 | CCEK2 on EK6, item 6 | Memory rows | A0 at B = 48 with a display; the coupling row with the split's figure; the chain rows with the bucket | §A 3.3 |
| 11 | CCEK2 on EK6, item 7 | Two owed items | ψ's freeze done (EK4) and hosted in R's pre-fit; `floor_scope` done | v7-2; v7-8 |
| 12 | CCEK2 on EK6, item 8 | Step 10 should count the EK critics | Counts on the EK critics, recomputed at the freeze; illustration given | B.9 step 10; B.3 step 11 |
| 13 | CCEK3 §2.6 item 1 (serious) | `own.time`'s second ground is decided by the table | Labelled absence-flow sub-row {moves; only fades}, drawn ½ per life, settable live, no default; Rule A only inside "moves"; per-entrant stance column; listed as not decided | B.5; B.10; B.13 |
| 14 | CCEK3 §2.6 item 2 | The coupling's strong form is defined without its context | Strong = `regressor = inverse` ∧ `ctx_other = inverse`; otherwise "weak form (inverse regressor, raw context)"; the table's row says so | v7-10; B.1; B.8 |
| 15 | CCEK3 §2.6 item 3 | The route registry is behind the files | Eight rows added; R8-k "not opened" | B.7 |
| 16 | CCEK3 §2.6 item 4 | The flip check does not reach tie-breaks | Run on tie-breaks; underpowered readings printed; "all six" only if none is underpowered | B.6.2 |
| 17 | CCEK3 §2.6 item 5 | The floor under blind is unstated | One rule: the real Δt | v7-9 |
| 18 | CCEK3 §2.6 item 6 | `self_nonarrival`; §1.1's row omissions; the hosted "off" label | One statement (run-level gate arm); the absence flow listed for CCEK3's set, and "no `omission.stings` level beyond gate scale" for CCEK1's, CCEK2's and CCEJ1's; EK3's standalone label printed beside the hosted "off" | v7-1 #5; B.1; B.10 labels |

## B.13 What this file decides, and what it does not

**Decided here (engineering and interface only):**
- the ten interface values;
- R's single owner, d and pairing term;
- the floor's units;
- TwoSum and the fp32 carry mask;
- the gap bucket and Δt_blind's bound;
- the split backward;
- S's floor scope (unless it is ruled a scope reading);
- one blind definition and the floor rule under it;
- the strong-form masks;
- the event clamp and scale;
- the run order;
- the cut trigger and order;
- where the flip check is read;
- the registry rows.

**Not decided (none is chosen, none has a default, none is ranked):**
- every operator switch in B.10, including the singular evening and `keep_singular`, any permanence floor, the prior pull on means, erasing or overlaying, `cause_birth`, K4 and its readings, K4b, ϑ_N;
- `own.time`'s clock and **its second ground (the absence flow, `leak_only`)**;
- `mourn.drains`, `partner_maps`, `omission.stings`, `seek.forecast`, L25/L27, `hostile.binds`, `bond.any`, `detach`, `letgo.operator`, `protest.valued`, `ache.ages`, `attn.feeds`, `disclose.valued`, K9/Q36, `send_snippets`, the habit exponents, guests' templates;
- every sub-row (`write_depth`, `drain_depth`, `drain_expectation`, `nonarrival`, the absence flow);
- the final training set (B.1 prices six sets and ranks none);
- whether a first run happens at all.

**Open (named, not settled here):**
- Whether S's floor scope is a scope reading of the permanence row (v7-8). Both code paths exist.
- `mark_input = reading` (R8-k) is EL2's item.
- κ̂_type and the real reserved memory are measured only in phase 0. Every figure here is an estimate, and the B = 48 fallbacks are triggered by measurement, not assumed.
- Whether the fused coupling kernel is built (κ̂_coupling > 2.0).
- Whether `writers = each` is powered at all (the J > 1 share).

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
