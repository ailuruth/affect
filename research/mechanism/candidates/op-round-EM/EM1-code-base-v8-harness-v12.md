# EM1: code base v8 and harness v12, in one file

Designer EM1, round EM, 2026-12-21. Slot: row EM1 of op-round-EM/00-brief.md. **Code base v8** (§A, under the three-equation rule) and **harness v12** (§B, exempt from the count). v8 is EL1's v7 with every objection the three EL critics (CCEL1, CCEL2, CCEL3) made against EL1 repaired, and with the settings of EM2–EM6 hosted behind its interface. v12 is EL1's v11 with every EL critic objection to the harness repaired, re-priced on the EL files, and bound to v8. **Every section of EL1 not amended here holds verbatim** (and through it EK1, EK6 and earlier, as EL1 states). Section numbers such as "EL1 v7-7" or "v11 B.6" point into EL1.

EM2–EM6 are written in parallel with this file. Where v8 hosts one of their settings and cannot know its exact line, value or price, the item is marked **[P-EMn] pending**: the interface slot, flag and test exist in v8, and the owner's filed figure replaces the EL figure quoted here.

## Count and length, first

- **Count: three display lines (three assignments) in every supported setting, write form and flag; two in the chain primary.** Twelve settings are displayed, as in v6 and v7. The convention is CCEB1's as kept by CCEC1–CCEL1: R is not a listed primitive, so it is counted inside the line that reads it ((3·i) here). **No setting gains a line, and v8 adds no primitive.**
- **Longer or shorter than EL1: neither. The code base part is identical in length: 2,963 tokens over 28 display blocks, against EL1's 2,963 over 28 (0 tokens, 0.0 %).** Token convention: CCEH1's len.py, copied unchanged to /tmp/claude-0/EM1/len.py and run over EL1 and over this file's display blocks (a private count, not evidence). Every displayed line of v8 is EL1's, token for token.
- **Why nothing moves in the display.** Every v8 repair is a where-list item, a restated primitive, an engineering flag or a test:
  - the calibration ratio keyed by slot (v8-7) changes what c̄_r means inside Z in (2·tA), not a token;
  - the overlap correlation in the coupling's mean and certainty (v8-3) is a whitening of (ỹ, X̃) before (1·k) and (2·k), after which Π and Π̄ are the identity on the whitened rows; the lines read the whitened rows as written;
  - W3 (his blocks of Π zeroed, her rows only in P_m and every summary) is a mask on line (3)'s inputs (v8-6);
  - TF32 off, the allocator setting, staged phase 0, the gate-scale event head and the departure tests are engineering.
- **Hosted settings of EM2–EM6 are counted by their owners** and not displayed here, exactly as EL1 hosted chain × td, `regressor` and J-a. Their filed EL figures (CCEL1's recount) are, per setting, three lines: EL2's `complete` 593 on C / 512 on S, `strong` 485 (= the (3·i) setting above); EL3 hosted on C with `key = inverse` (J-e) 650, on S ≈ 569; EL4 inside the chain (J-b2) 455, 543 with `body_input = reading`; EL5 standalone 276, J-p1 431, J-p2 332; EL6 `second = ttt` 306 (308 with sg(ς)), split by person (J-ts) 343, with `complete` (J-tp) 541. **Each is [P-EMn] pending:** the EM owner's count replaces it, and v8's own count does not change.
- **In short:** three equations per setting; the code base part is the same length as EL1's; every change is engineering, interface or where-list content.

---

# §A. Code base v8 (under the rule: at most three equations per setting)

The displays below are v7's, verbatim. v8 changes no displayed symbol; the where-list (v8-1 to v8-16) says what changes behind them. Labels inside the displays such as "changed in v7" are kept as history.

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

**Hosted behind the interface, counted by their owners:** as in v7 (chain × td; `regressor ∈ {projection, inverse, marks}`; J-a; J-d), and **new in v8** the five settings of EM2–EM6 (§A 2, v8-15). **Refused, as in v7,** every form that would need four assignments; this round adds three refusals already ruled by the EL critics: EL4 inside S or C (J-b3, four lines, CCEL1 R2), EL4's deficit as EL6's query (four lines, CCEL2), EL5's path state as an input to v8's context (a fourth recurrence).

### The where-list: what v8 changes (v7-1 to v7-12 hold unless amended here)

Order: first what blocks the first home run (C/slot, then the GRU gate and the map family), then what binds before each field's gate, then the hosted settings.

**v8-1. Phase 0 staged in two parts** (CCEL2 §1.1 repair 1).
- **Phase 0a** (blocks the first full run; ≈ 3–4 home hours): the harness core, `inputs.clean`, S, C, C/slot and A0, the GRU; `num.*` (TwoSum, `num.slow_decay_semigroup`, `num.no_tf32`), `data.nan_free`, `data.invalid_invariant` on these paths; `rows.u`, `rows.no_place`, `floor.levels` (S's a included); `mem.reserved` and `mem.display_guard` with the allocator setting (v8-4) for S, C, C/slot and A0; `perf.card_timing` (κ̂_S, κ̂_C, κ̂_A0); `det.bitwise`; `iter.partner_changes`; `nest.ek1` and `nest.el1`. **Output:** the card plan for the 0a run types in both columns. Nothing is cut.
- **Phase 0b, per field, each before its own gate and never before the first full run** (≈ 0.3–1 home hour per field, run on the card in the slots between runs). The groups: **R** (`reading.shared`, `R.pre_hash`, `reading.ej2_corner`, `psi.*`, `R.alive`, `R.memory`); **Principle 3** (`p3.*`, v8-6); **events** (`host.ek3` in band, `host.ev_score_finite`, `rows.ev_var_unscored`, `head.gate_scale`); **coupling** (`coupling.*`, v8-3, v8-5); **vol × td** (`voltd.*`, v8-7); **chain** (`chain.*`, `mom.k4_share_kept`, the gap bucket with a forced gap step in `mem.reserved`, `gap.blind_2x2`); and one group per hosted setting (v8-15).
- **The comparison is unchanged** by the split, because v11 B.4 already makes every gate wait for its own tests. What changes is only that the easiest run no longer waits for the hardest code.
- Test: `harness.phase_groups` (every test belongs to exactly one group; a gate refuses to start unless its group passed on this card, with the hash of the passing code logged).

**v8-2. A gate-scale event head, H\*_gate, and the run order around it** (CCEL2 §1.1 repair 2).
- **H\*_gate** is EK3's standalone recipe at gate scale (the head only; EK2's price for this case: 0.5–1.0 data-centre GPU-h), fitted once per programme after phase 0b's events group, frozen and hash-checked (`Hstar.gate_hash`). It is labelled **"gate-scale head"**.
- **Every gate-scale reader of marks uses H\*_gate:** the events hosted gate, the events + key join gate, J-a's head and its gate, EL2's `mark_input = reading` gate cells, EL3's `self_nonarrival_src = efference` arm.
- **Where a full events run is in the set** (its main run, standalone or hosted `learned`), its final checkpoint H\* replaces H\*_gate for every **full** run that reads marks, and that events run moves ahead of every full run that reads H\* (B.3 step 13). Where no full events run is in the set, H\*_gate serves full runs too, labelled "gate-scale head in a full run".
- Test: `head.gate_scale` (H\*_gate's hash in every reader; a full run that reads marks names its head's source).

**v8-3. The overlap correlation in the coupling's mean and certainty, whitened, shrunk, and capped after whitening** (CCEL2 §1.1 repair 3; CCEL1 EL1-m1).
- **Whitening, once per (stream, bin, group):** C_λ = (1 − λ)C + λI with C_jk = |W_j ∩ W_k| / √(|W_j||W_k|) from the schedule and λ = 0.1 (a labelled engineering constant); L Lᵀ = C_λ by Cholesky (fp64, J ≤ 4); then (ỹ, X̃) ← (L⁻¹Π^{1/2}ỹ, L⁻¹Π^{1/2}X̃) on the J writers. **(1·k) and (2·k) then run on the whitened rows as written, with Π and Π̄ the identity on them.** This puts the correlation into the gain (the mean line) as well as into the certainty, as CCEL2 asked, and makes the J chained rank-1 steps inside one `CovDown` exact, as CCEL1 asked.
- **The cap H_ℓ applies after whitening**, on the whitened innovation, so the bound holds on what is written (CCEL1 EL1-m1). On the `pooled` corner (J = 1) whitening is the scalar Π^{1/2} and nothing else changes.
- **Condition bound, corrected.** C has unit diagonal and spectral radius ≤ J, so the eigenvalues of C_λ lie in [λ, (1 − λ)J + λ] and **cond(C_λ) ≤ ((1 − λ)J + λ)/λ = 9J + 1 at λ = 0.1: 19 at J = 2 and 37 at J = 4.** The figure 10(J − 1) + 1 (= 31 at J = 4) quoted in CCEL1 EL1-m1 understates the all-ones case (private check /tmp/claude-0/EM1/chk.py: 37.0 at J = 4; not evidence). Either bound is well inside fp64.
- **The backward:** identity 30′ is unchanged on the whitened rows; the whitening is a fixed linear map per bin (C from the schedule; Π carries gradient), so x̄ and ȳ pass back through L⁻¹Π^{1/2} and Π̄ receives ½ Π^{−1/2} ⊙ (the whitened adjoint) row by row. The J × J cross-leverage X̃U is computed outside `CovPrep` from its outputs (CCEL2 §1.2), so no unpacked Σ escapes.
- **Flag `overlap` ∈ {identity, schedule}.** `identity` is EK2's reference (C = I, no whitening); `schedule` is v8's value, labelled **"exact to the white-noise overlap model"**. It is engineering, not a Rule A arm; `writers` stays the Rule A arm (v11 B.6.1).
- Tests: `coupling.overlap_whiten` (fp64, J ∈ {2, 4}: the dense J × J GLS reference against the chained whitened rank-1 steps for Γ and Σ, including one pair of identical windows; tolerance 10⁻¹²); `coupling.overlap_C` (C from the schedule; the share of steps with J > 1 logged); `coupling.saved_bytes` (whole step) **with one data pointer for Σ_{t−1} across `CovPrep` and `CovDown`** (CCEL1 EL1-m2).

**v8-4. Numerics: TF32 off on every fp32 path, and the allocator setting** (CCEL2 §1.1 repair 5).
- `torch.backends.cuda.matmul.allow_tf32 = False`, `torch.backends.cudnn.allow_tf32 = False`, `torch.set_float32_matmul_precision('highest')`, set once at start-up. The one autocast line (bf16) is the only reduced-precision region. This covers `expm_fixed`'s fp32 path, the compensated decays, C's and the coupling's small solves, R and R†, H\*'s convolution (so marks are identical across hardware classes), EL5's development matrices and EL6's inner gradient.
- **Allocator:** `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True` (PyTorch's CUDA caching-allocator option, from memory; phase 0 confirms the name on the installed version). `mem.reserved` is measured with it set, and the reserved factor 1.05–1.15 is replaced by the measured ratio per run type.
- Tests: `num.no_tf32` (asserts the three settings outside the autocast line, and runs `expm.fixed` and TwoSum once with TF32 forced on to show the test would catch it); `mem.alloc_conf` (the setting is live in the process that trains).

**v8-5. Departure tests where v8 departs from an owner's reference** (CCEL2 §1.1 items 4 and 10). A bit-for-bit test against an owner is only meaningful where v8 runs the owner's form. **Rule:** every place v8 departs from an owner's reference forward has (i) a flag value that restores the owner's form, at which the bit-for-bit test runs, and (ii) a departure test of v8's form, labelled with the critic's objection that caused it.

| Departure | Owner's form (bit-for-bit test) | v8's form (departure test) | Cause |
|---|---|---|---|
| event-row clamp | `ev_clamp = leaky_ek3`: `host.ek3` bit for bit; in addition `host.ek3` bit for bit **on in-band inputs** at v8's value | `ev_clamp = st`: `host.ev_score_finite` out of band; label "v8's clamp differs from EK3's as written" | CCEK1 EK3-m1 |
| coupling overlap | `overlap = identity`: `coupling.ek2` bit for bit | `overlap = schedule`: `coupling.overlap_whiten` | CCEK1 EK2-m1; CCEL2 |
| floor ratio | `floor_key = row`: v7's `voltd.floor_heteroscedastic` | `floor_key = slot`: `voltd.floor_mixed_miscal` | CCEL1 EL1-S1 |
| Π mask at strong | `p3_pi = v7`: v7's strong (`p3.kappa_inverse`, her rows in P_m and summaries) | `p3_pi = w3`: `p3.ctx_rows` | CCEL2 item 7; CCEL3 serious |
| hosted owners' repairs (EL2's R† variance, EL4's rates and gate, EL5's squaring and segment order, EL6's normaliser) | each owner's EL form at its flag: `el2.ref`, `el4.ref`, `el5.ref`, `el6.ref` | the EM owner's form: its departure test **[P-EM2..6]** | the EL critics, per v8-15 |

Test: `nest.departures` (every row reachable by flags; the run log prints the departure table).

**v8-6. W3 in every strong form: his blocks of Π zeroed, her rows only in P_m and every summary, one function for every reader** (CCEL2 §1.1 item 7; CCEL3 §2.1 serious; CCEL1 EL1-m4 and EL2-S1).
- **One function, `p3.ctx_rows_hers`, used by every reader of r and Π:** line (3)'s decoder code VIB(Π[…]); EL3's act head input r (`acts = efference`); EL4's read Π (J-b2, J-ae); EL6's read Π (`second = ttt`); the coupling's D_θ input; the events host. Under `p3_form = strong` it applies all of:
  - **Π's his blocks of o, ϱ (S only) and M_t q are zeroed** (EL2 §4.2's route; the widths stay, so strong and weak keep equal parameters);
  - **P_m (64) and all 14 row-group summaries are computed from her rows only** (v7-10's rule). **One summaries rule, the stricter one:** EL2 W3 kept C's summaries of his rows on the ground that they depend on keys, evidence and validity only; CCEL1 EL2-S1 showed that Λ's evidence π = m φ ς/ω reads his innovation through ς at every singular-evening level but `off` (and through ω's surprise feed at `learned`, and through the keep criterion at `keep (n)`). So no summary of his rows enters x at strong, at any level. The cost is a labelled input loss on her side, already in strong's ledger;
  - κ by `p3.kappa_inverse` (v7-10), e^him recomputed with his body inputs absent (v7-1 #8), s_val-ctx = 0.
- **At `complete`** nothing is masked: his stored rows are readings (EM2).
- **The test, at every level that can change the route:** `p3.ctx_rows` takes finite differences of every input of x, Π, D_θ, κ̄, the key, every head and EL3's act head with respect to his body channels; each is 0 except through R, **with the map not held fixed**, run at **every singular-evening level (off, learned, dilute 8, 4, 2), every keep level and every floor level**, and at both `k4_phase` values. `p3.act_rows` is the same test on EL3's act output a_t (CCEL3 EL3 serious 1). Both are gate prerequisites of every Principle-3 arm (B.4).
- **The strong row's price is printed in two parts** (CCEL3 EL2-m1, hosted from EM2): s_val-dec on **his** targets (the decoder correction of his own forecast, which the record's scope would allow) and on **her** targets, so the strong form's price against weak is not inflated. [P-EM2] for the exact printout.
- **Labels.** B.1's row "Principle 3's strong form in the first wave" reads "strong (W3 hosted)". A run in which `p3.ctx_rows` has not passed is "not implemented", never "worse".

**v8-7. vol × td: the calibration ratio keyed by slot** (CCEL1 EL1-S1, serious).
- **The defect in v7:** c̄_r is one running mean of δ²/p per row. Where the model is over-confident on one regime of the key and calibrated on another, c̄_r averages the two, the floor binds on every frame, and the calibrated regime is floored (E[Z²] = 0.79 at 4 : 1, 0.44 at 8 : 1, 0.24 at 16 : 1; reproduced in /tmp/claude-0/EM1/chk.py: 0.80, 0.44, 0.23; not evidence).
- **v8:** c̄_r(k) is the no-gradient decayed mean of δ²/p over the frames that read slot k, weighted by the key: c̄_r(k) = (decayed Σ_t k_{t,k} δ²_{t,r}/p_{t,r}) / (decayed Σ_t k_{t,k}), the same keyed decayed-sum primitive that gives Ŝ^A(k). The floor reads it through the present key: **Z = δ / √max( p · max(1, ν Σ_k k_{t,k} c̄_r(k)), ν₀ d̄²_r )**, ν = ½ and ν₀ = 1/16 as in v7. Below a visit weight n_min = 64 (decayed Σ_t k_{t,k}; a labelled engineering constant), slot k falls back to the row's c̄_r. Shape 128 × rows fp32 per stream (≈ 0.5 MB; ≈ 30 MB at B = 64).
- **Identity 23‴:** the floor is unbiased wherever the model is calibrated on the frames of the key's slot, at any within-row spread and any mixture of regimes across slots. Calibrated slot: c̄ = 1, so p·max(1, ½) = p and E[Z²] = 1; over-confident slot by k > 2: E[Z²] = 1/ν = 2, the bracket positive, A rises there only. Reproduced: 2.00 / 1.00 at 4 : 1, 8 : 1 and 16 : 1 (chk.py; not evidence). A key that mixes slots mixes their ratios linearly; the bias is then bounded by the key's mass on miscalibrated slots, logged as `voltd.floor_bite` per slot.
- **(2·tA) keeps its tokens** (81); only the where-list meaning of the floor inside Z changes.
- Tests: `voltd.floor_mixed_miscal` (one row, two regimes on two slots, over-confidence 4 on one and calibrated on the other: the calibrated regime's mean bracket is 0 ± 0.02 c_ℓ, and the over-confident regime's is positive), beside v7's `voltd.floor_heteroscedastic` and `voltd.floor_overconfident`; `voltd.floor_fallback` (a slot below n_min reads the row's ratio).

**v8-8. One R price and one R memory figure** (CCEL1 EL1-m3; CCEL2 §1.1 item 6).
- R's pre-fit is booked **once per programme at 1.0–2.0 data-centre GPU-h (central 1.5)**, EL1's figure, in every set that has any Principle-3 arm. EL2's 0.6 and EK2's "phase 0, BodyMap pre-fit 1.6–3.0" are withdrawn as separate bookings; K2-lean is priced **without** R (21.5–43.5, central 30.5 with `CovPrep`/`CovDown`), and EL2's lean **without** R and without its phase-0 items (13.3–24.9, central 18.5; phase 0b books those tests inside H10).
- **Memory:** EL1's < 2.6 GiB reserved and EK2's 3–5 GB differ; phase 0b's `R.memory` measures one figure, and every file quotes it. Every budget here assumes EL1's until then.

**v8-9. The cut rule's step 10 counts the EL critics, logs the rows a move would leave untrained, and yields to the operator's own order** (CCEL3 §2.1 m4). B.9.

**v8-10. `self_nonarrival`: one run-level arm, two labelled sources** (CCEL3 §2.1 m2 and its ruling 6). `self_nonarrival` ∈ {written, unwritten} stays a run-level gate arm, reported, outside every switch, never drawn in main runs, never adopted by loss (v7-1 #5). Its source is a second label, `self_nonarrival_src` ∈ {forecast (v7's: her forecast's predicted change does not come), efference (EL3's: a change mark in her corollary discharge ā that her sensed frame lacks)}. `efference` exists only where `acts = efference`; both are outside every switch. Test `host.self_nonarrival_runlevel` (extended: the source printed).

**v8-11. ϑ_N's site, relabelled, with the typing as the search's** (CCEL3 §2.1 m1, its ruling 4 and EL3 serious 2). Where `acts = efference` is hosted, ϑ_N's site is the write of her own rows (EL3's line (2)). Until a need-free twin exists (J-ae, EM3), the drawn levels are labelled **"ϑ_N, lived-state proxy: realised / lived-state-free / mix"** and nothing is reported against ϑ_N's own levels. CCS3's typing is applied at every ϑ < 1: her ring, her block of x **and** x^cd's efference record read R(y°); `theta_scope` is an engineering label of that typing (`all`), with `write` kept as a test path labelled "narrower: lived-state part carried forward". It is **not** a sub-row of ϑ_N. The act never reads u (`guard.el3_act_blind_to_theta`). [P-EM3] for the J-ae twin and its labels.

**v8-12. The absence flow across entrants, and `gap_grad` as a labelled sub-row of `own.time`'s first ground** (CCEL3 §2.1 m6, rulings 7 and 11; EL5 serious 2).
- **`body_gap` is the absence flow's body value** (CCEL3 ruling 7): rest ↦ moves, held ↦ only fades. Under J-b2 and J-ae **one draw per life** sets both the chain's and the body's value, so no cell mixes "chain moves, body held" (`absflow.one_draw`).
- **EL5's "only fades"** is a flag that sets Ω_c's skew part to 0 on absence steps (dissipation only), drawn with the absence flow where the path family runs [P-EM5].
- **`gap_grad` ∈ {through, sg}** (EL5: the absence step's gradient into the clock generator kept or stopped) is a **run-level arm**: both values trained to full runs, both checkpoints kept, the live one set by checkpoint, **settable live, no default**, tabulated as a **labelled sub-row of `own.time`'s first ground** ("what the clock reaches: floor and transients / the initialised slow spectrum"; CCEL3 ruling 11). It is never drawn ½ per life inside one run. Cost: one more full run of the family (≈ 2.5–6.5 data-centre GPU-h). [P-EM5] for EM5's names.
- Test: `own.gap_grad_runlevel` (the two checkpoints differ only by the arm; a run refuses a per-life draw of it).

**v8-13. The floor rule for every family, new ones included** (CCEL3 §2.1 m6, EL6 m3). Under `gap_carry = blind` the floor acts on the **real** Δt and the blind constant replaces only the learned part: a = min(learned retention at Δt_blind, e^{−r_min Δt_real}), per unit, per entry or per level, in S, C, the td family, vol, cause, the coupling, the chain, EL5's λ_c, EL6's per-unit decay toward W₀ (`second = ttt`). EL4's ζ is not held content, so no floor reaches it (labelled). Test `gap.blind_floor_real_dt` runs on every family in the set.

**v8-14. S's floor scope: closed** (CCEL3 ruling 15). `floor_scope = uniform` (the drawn r_min also on S's elastic rate) is the permanence row's own reading; `plastic` stays a test path for `nest.ej1`, labelled narrower. EL1's open item is closed; no scope sub-row is added.

**v8-15. EM2–EM6 hosted behind the interface** (the brief's EM1 row; CCEL1, CCEL2 and CCEL3 EM1 slot lists). Each is one hosted setting or flag, three lines counted by its owner, behind v8's existing `Second`, `Key`, `Read`, `build_x` and schedule interfaces. **None changes a v8 line.** Owners' exact lines, values and prices are [P-EMn].

| # | Setting (flag) | Owner | Lines (owner's EL figure; [P]) | What v8 provides | Gate prerequisites (phase 0b group) |
|---|---|---|---|---|---|
| H2 | **`p3_form` ∈ {weak, strong, complete}**; `rows_other` ∈ {raw, inverse}; `mark_input` ∈ {raw, out, reading} | EM2 (EL2) | strong 485 (= (3·i)); complete 593 C / 512 S; coupling complete 627; J-a strong 528 [P-EM2] | **his rows padded to 65 per bin** (48 reading rows + 17 dead rows, validity 0, never written, excluded from Π and R†; W₀ and biases of dead rows frozen at 0 and not counted), so every v8 tensor keeps its shape (`rows.layout` checks the live-row mask); `harness/reading.py` with `decode` (R†) private; **R†'s variance in centred form Σ_k q̂_k (g_k − m)² in fp32** (G's matmuls may stay bf16); `q_norm` ∈ {relu, softplus} an engineering arm chosen by the alive rule (fallback share and negative-mass share < 1 %), never by loss; per-module Jacobians J_k(z₀) (16 × 65 × 32, ≈ 33 k constants) where EM2 adopts them; F_dec at frame and window scale (evaluation) | R group; `p3.*`; `decode.var_nonneg` **in the training precision**; `p3.complete`; `rows.raw_is_ek4`; `marks.his_only` |
| H3 | **`acts = efference`** (J-e); `ring_src` ∈ {reading, emitted}; scheduled sampling on her context inputs | EM3 (EL3) | J-e 650 on C with `key = inverse`, ≈ 569 on S [P-EM3] | `act/` reads r **through `p3.ctx_rows_hers`** (his raw stored values reach her act only through R at strong); `map_step` accepts her written frame y° and x^cd (113) in her block of `build_x`; `read_at_prior` (line (3) at W₀, Λ₀) for the twin; softplus floors on ŝ, ŝ^y; the closed-loop drift evaluation (v8's state and his forecast over 60 s, her seat generated, his recorded; label "open-loop data, closed-loop use"); `eval/el3_direct.py` only for D | R; `p3.act_rows`; `el3.nest_v6` (now `el3.nest_v8`); `el3.closed_loop` at every drawn ϑ level by v8's bounds; `guard.el3_*` |
| H3′ | **J-ae** (EL3 + EL4 inside the chain; three lines; D unwired) | EM3 | [P-EM3] | the chain host with the body's (1·b) and the act head on (3·b″); the need-free twin at δ⁰ ≡ 0; one absence-flow draw per life for chain and body | chain; body; act groups |
| H4 | **`body` (J-b2 inside the chain)**; `body_input` ∈ {raw, reading}; `gate_sign` ∈ {nonneg, free} (gate-scale arm) | EM4 (EL4) | J-b2 455; 543 with `body_input = reading` [P-EM4] | the read key's addend W_Q δ⁰ before the sparsemax; the precision gate **capped (≤ 16, bite logged) with v8's variance floor applied after it**; **log-space rates** k = exp(log r_lo + (log r_b − log r_lo)σ(x)); ζ initialised at the rest balance MLP_b(0); the gap flag as one more input bit to MLP_b; TwoSum with the fp32 carry on ζ; the satiated-share alive check ([1 %, 99 %] per variable) as a gate prerequisite | chain; `body.*`; `body.alive_satiated`; `body.write_blind` |
| H5 | **`second = path`** (EL5 standalone and J-p1); **`chain_time = lived`** (J-p2) | EM5 (EL5) | 276; J-p1 431; J-p2 332 [P-EM5] | `expm_fixed(metzler = False)`; the host schedule splits a gap into an absence sub-step and a boundary sub-step; the per-group validity-time channel from `build_channels`; **s per frame from ‖G‖₁, bucketed into compiled values {3, 6, 10}**, share per bucket logged; a per-absence-sub-step gradient clip (hook on Â_c's contribution, scaled to the median frame-step norm) under `gap_grad = through`; segment order monotone-first; the norm of z fed to the read beside LN(z) (so the floor acts on the first read after an absence); sequential apply inside 50-frame segments | `path.*` in training precision; `expm.nonmetzler`; `chaintd.passive` re-run for J-p2; `own.gap_grad_runlevel` |
| H6 | **`second = ttt`**; `ttt_split` ∈ {person, shared}; `f` ∈ {mlp, linear}; `inner` ∈ {learned, fixed} | EM6 (EL6) | 306; J-ts 343; J-tp 541 [P-EM6] | the `Second` protocol slot (EL6 §6.2); **blockwise normalisation with a carried no-gradient power iteration on W̄₂** and the clip on the normalised step (relative to ‖W₀‖); η̄ from c⁰_{t−1}; the normaliser over live writers only; v8's floor rule under blind (v8-13); Π through `p3.ctx_rows_hers`; his half of the targets as readings at `complete` (J-tp) | `ttt.*`; `nest.gdn_lambda`; `ttt.alive_step` (clip binds on < 1 % of steps; the effective step and innovation reduction logged); `ttt.jac_norm` ≤ 1.05 as an alive check |

**v8-16. Identities restated** (the rest of v7's hold):
- **23‴**: v8-7.
- **30″.** On whitened rows (ỹ, X̃) = L⁻¹Π^{1/2}(y, X) with LLᵀ = C_λ, the noise of the whitened pseudo-targets is L⁻¹Π^{1/2}(Π^{−1/2}C_λΠ^{−1/2})Π^{1/2}L⁻ᵀ = I. So the block update with precision Π^{1/2}C_λ⁻¹Π^{1/2} on the raw rows, the block update at unit precision on the whitened rows, and J chained rank-1 steps at unit precision on the whitened rows are one posterior (Γ and Σ), order-free. Identity 30′'s adjoint applies on the whitened rows; the chain rule through the fixed L⁻¹ and through Π^{1/2} returns it to the raw rows. Private check (chk.py, three random draws): the three agree to ≤ 10⁻¹⁴ (not evidence).
- **31″.** Under `blind`, a = min(f(Δt_blind, θ), e^{−r_min Δt}) in every family of v8-13.
- **34.** Under `p3_pi = w3` and `p3_form = strong`, every input of D_θ, the key, κ̄, every head and EL3's act head is a function of her rows, R's outputs of his frames, his validity bits and his words, and of nothing else of his; so ∂(any of these)/∂(his body channels) factors through R. `p3.ctx_rows` is the finite-difference form of 34.

### Nestings, exact by flags (v7's table holds; added)

| Arm | Flags | What it is | Test |
|---|---|---|---|
| EL1 v7 | `floor_key = row`, `overlap = schedule_v7` (C in `CovDown` only, unwhitened), `p3_pi = v7`, `phase0 = monolithic`, TF32 as the library default | v7 bit for bit | `nest.el1` |
| EK2's coupling as written | `overlap = identity`, `ev_clamp = leaky_ek3` | EK2's reference | `coupling.ek2` |
| EL2–EL6 as filed | `el2.ref` … `el6.ref` | each EL owner's reference forward | `nest.departures` |
| v8 at `acts = efference`, ϑ = 1, x^cd = 0 | — | v8 itself | `el3.nest_v8` |
| v8's chain at `body`, W_Q = W_π = w_δ¹ = 0 | — | the chain primary | `body.nest_chain` |
| v8's S at S ≡ 0 | `second = ttt`, `f = linear`, `key_map = kron_sparsemax`, `step_norm = khat` | GDN-λ | `nest.gdn_lambda` |

## In words

- Nothing she does differs from v7. She keeps one map from "the lived context now" to "what each of us does over each window of the next minute", corrected as each window is lived. Each hosted setting adds one learned state of its owner's kind behind the same interface: certainty, causes, changeability, a coupling of both people, a chain of depths, a memory of him in her body's coordinates, her own acts, slow body variables, a path of both people through time, a small network trained during the conversation.
- v8 makes four things true that v7 did not:
  - **the first home run waits only for its own code** (phase 0a);
  - **where her model is right on one kind of moment and over-sure on another, the changeability floor now treats each kind by its own calibration;**
  - **concurrent writers that share lived frames are counted once in both what is written and how sure it is;**
  - **"strong" means the same in every reader of her context:** nothing of his raw stored values reaches what she forecasts for herself, how she addresses memory, or (where hosted) what she does, except through her body map.

---

## 1. Layout and memory structure (v7 §1 holds; changes)

- **His rows under `rows_other = inverse`:** padded to 65 per bin (48 live, 17 dead), so P stays 910 (1,022 with events) in memory and every tensor keeps v7's shape. EL2's "−13 % map state" is not taken.
- **The slot-keyed ratio** c̄_r(k): 128 × rows fp32 per stream, plus its visit weight, both no-gradient buffers.
- **The whitening factor L:** computed per (stream, bin, group) from the schedule's C and Π, J ≤ 4, never stored across steps.
- **Hosted states** `hs`: the act ring (8 × 49 per seat, fp16), ζ (8 per seat, fp32), the path state z (2 × 8 × 32 fp32), the fast memory W (ttt); each is carried and detached at chunk edges like v7's state.

## 2. Code base structure (v7 §2 holds; changed files and lines only)

### 2.1 Modules changed or added

`harness/phase.py` (0a/0b groups, v8-1). `harness/events.py` (H\*_gate, `ev_clamp`, v8-2, v8-5). `second/coupling.py` (`whiten`, `overlap`, H_ℓ after whitening, v8-3). `num/precision.py` (TF32 off, allocator, v8-4). `p3/mask.py` (`p3.ctx_rows_hers`, `p_pi`, v8-6). `second/voltd.py` (slot-keyed ratio, v8-7). `harness/reading.py` (`decode` with centred variance, padded rows, v8-15 H2). `act/` (H3). `body/` (H4). `second/path.py` and `second/chain.py` (`chain_time`, H5). `second/ttt.py` (H6). `harness/cut.py` (v8-9).

### 2.2 Flags (v7 §2.2; changes)

- **Engineering flags (never Rule A, never an operator row):** `overlap` ∈ {identity, schedule}; `floor_key` ∈ {row, slot}; `p3_pi` ∈ {v7, w3}; `ev_clamp` ∈ {leaky_ek3, st}; `phase0` ∈ {monolithic, staged}; `q_norm` (H2); `ring_src` (H3, Rule A on free-running self-likelihood, as EL3 wrote); `theta_scope` (typing label, v8-11).
- **Fidelity items (never loss):** `p3_form`, `rows_other`, `mark_input`, `body_input`.
- **Rule A arms (v11 B.6.1 holds):** `writers`; `gap_carry` × `gap_rates`; `za_floor`; hosted arms per owner (`need_reach`, n, `his_body`, `reentry`, `path_other`, H, `f`, `inner`, `ttt_split`) [P-EMn].
- **Run-level arms outside every switch:** `self_nonarrival` with `self_nonarrival_src`.
- **Labelled sub-rows of operator switches (drawn or run-level, settable live, no default):** v12 B.10.

### 2.3 Operator rows: u ∈ ℝ⁴⁰ (or ⁴¹; v7 §2.3 holds)

No new u slot. The absence flow keeps the chain's code slot; `body_gap` reads the same slot under J-b2 and J-ae (one draw); EL5's "only fades" reads it in the path family. ϑ_N's code is the existing `need_acts_stored` slot, read only by EL3's line (2). `gap_grad` is run-level and takes no slot. `rows.u` tests the map.

### 2.4 Forward pass (30 lines; every setting and flag)

```python
# B streams; seats 0 her, 1 him; rows (o,h,c) 2x7x(65+C_ev), his rows padded to 65 under rows_other=inverse; K=128; J<=4; sch: host slice
def map_step(inp, sch, st, W, cfg):                                    # pure: (inputs, schedule, state) -> (reads, state); TF32 off (v8-4)
    st = tree_where(inp.reset, W.init_state(), st)                     # a life's birth only; partner stash host-side
    Z2, cz, ring, xr, kp, kw, E, rt, kb, wp, trk, nrm, aux, hs = st    # hs: hosted states (act ring | zeta | path z | W_ttt) [P-EM3..6]
    f, v = inputs.clean(inp.raw, inp.face_present, W.pop)              # where before any cast; face zeros invalid
    f, v, hs = W.acts.reenter(f, v, hs, cfg, inp.u) if cfg.acts else (f, v, hs)   # y° on her rows only; x_cd into hs [P-EM3]
    ev = W.events(f, v, cfg, head=W.hstar(cfg.scale)) if cfg.events == 'channels' else None   # H*_gate at gate scale (v8-2)
    u = inp.u; lv = cfg.level(u); dt = cfg.step_time(inp.dt, inp.gap, u, W.dt_blind)   # gap split in two sub-steps under path [P-EM5]
    kap = trk.levels(lv, u, W.pop); H = W.hold(Z2, kap.h, cfg, u)
    Zb, cz = W.second.forget(Z2, cz, dt, inp.dt, rt, sch.gap_idx, H, E * lv.learned, aux, sch.s_expm, cfg, u)  # floor on real dt (v8-13)
    rec = ring.gather(sch.pos) if cfg.target == 'lived' else None; hr = W.closing_heads(rec, cfg, u) if rec is not None else None   # G1
    rd = reading.R(f, v * W.k4mask(u), detach=True) if cfg.uses_reading else None   # one frozen R, d=32, hash-checked
    hs = W.hosted.step(hs, f, v, rd, dt, cfg, u)                       # body (1·b) | path (1)-(2); never reads a write [P-EM4,5]
    x = W.build_x(f, v, ev, rd, inp, Zb, hr, sch, kp, kb, aux, hs, cfg, u)   # p3.ctx_rows_hers: her rows only in P_m and all 14 summaries
    with autocast(bf16): hd = W.heads(W.mlp(LN(x)))                    # the only reduced-precision region
    hw = tree_where(cfg.strict(u), W.heads(W.mlp(LN(W.build_xw(f, v, ev, rd, inp, Zb, hr, sch, kw, aux, hs, u)))), hd) if cfg.k4_phase else hd
    wr = W.target.writers(hr, sch, Zb, hd, hw, wp, ring, dt, f, v, ev, cfg, u)   # his targets as readings at complete [P-EM2]
    zs, zo = W.td_scores(f, Zb, wp, hd, nrm, wr, cfg) if cfg.target == 'td' else (wr.z_raw, None)   # zf, outlook as v7
    wr = W.sing.apply(wr, W.rows.sing_scale(zs, wr, nrm), zo, kap, lv, cfg, u)   # event rows: Bernoulli scale (v7-11)
    wr = W.second.whiten(wr, sch.C, cfg) if cfg.overlap == 'schedule' else wr   # coupling: L^-1 Pi^1/2 (v8-3); H_l after, inside write
    Z1, E = W.second.write(Zb, wr, H, nrm, cfg, u, sch.bucket)         # voltd: slot-keyed ratio (v8-7); ttt: blockwise step [P-EM6]
    aux = W.second.aux_step(aux, f, v, rd, wr, dt, nrm, lv, cfg, u)    # coupling: F_alpha; chain: (2·ch) with EK5's w
    k, q = W.key.read_key(hd, rd, Z1, aux, hs, cfg, u)                 # encoder | posterior | regressor | inverse; + W_Q delta0 [P-EM4]
    o, va, rho2, kb = W.read(Z1, k, ring, hd, inp, hs, cfg, u)          # the setting's line (3); R-dagger on his blocks at complete
    r = W.p3.pi_mask(cat(W.Pi[0](o), W.Pi[1](rho2), W.Pi[2](W.second.mread(Z1, q)), W.Pk(kb), hd.c, -1), cfg)  # W3 at strong (v8-6)
    hs = W.acts.act(sg(r), hs, cfg) if cfg.acts else hs                # her act from the masked r only; D never here [P-EM3]
    ring = W.second.update_fields(ring.append(sch.head, ctx=(hd.c16, hw.c16), x=W.key.x_birth(aux), rd=W.key.rd_birth(rd)), sch, wr, cfg) if cfg.target == 'lived' else ring
    trk, nrm = trk.update(W.second.stats(Z2, wr, H, zs, zo, cfg), u), nrm.update(zs, zo, wr, aux, dt, lv, k)   # no grad; c_bar_r(k) here
    st1 = (Z1, cz, ring, W.key.ring(xr, hd, inp, dt, cfg), k, sparsemax(hw.l / W.T), E, W.rates(hd, cfg, u), kb, hw.wlog, trk, nrm, aux, hs)
    mu, var = W.rows.h1(o, va, inp.tau_emb)                            # G_tau on bins; A(tau), B(tau) on discounts; precision gate [P-EM4]
    return (r, mu, var), st1
```

That is 30 lines from `def` to `return`, both included (the shape comment above `def` is not counted, as in v7). **The helpers that changed:**

```python
def whiten(y, X, Pi, C, lam=0.1):                                      # v8-3: per (stream, bin, group); J<=4; fp64
    L = cholesky((1 - lam) * C + lam * eye_like(C)); s = Pi.sqrt()     # C from the schedule (no grad); Pi carries grad
    return solve_triangular(L, s[..., None] * y[..., None], upper=False)[..., 0], solve_triangular(L, s[..., None] * X, upper=False)
def floor_ratio_slot(delta, p, k, cnum, cden, d2bar, nu=0.5, nu0=1 / 16, nmin=64.0):   # v8-7: c_bar_r(k), key-weighted
    cslot = where(cden >= nmin, cnum / cden.clamp_min(1e-12), (cnum.sum(-2) / cden.sum(-2).clamp_min(1e-12))[..., None, :])
    return delta / sqrt(maximum(p * maximum(1.0, nu * (k[..., :, None] * cslot).sum(-2)), nu0 * d2bar))
def pi_mask(r_blocks, cfg):                                            # v8-6: W3; his blocks of o, rho2, M q zeroed at strong
    return r_blocks if cfg.p3_form != 'strong' else r_blocks * W.HIS_BLOCK_KEEP   # constant 0/1 mask, widths unchanged
```

Every Python branch is on a run-level flag or a host integer; `sch.gap_idx` and the bucketed s values have fixed sizes, captured in phase 0. The autocast boundary is one line; Γ, Σ, U, M, Λ, L, the carries, R†'s variance and every closed form run outside it, in fp32 or fp64 with TF32 off.

### 2.5 Tests: new or changed in v8 (v7 §2.5 holds otherwise)

| Test | Content | Item | Phase |
|---|---|---|---|
| `harness.phase_groups` | every test in one group; a gate needs its group passed on this card | v8-1 | 0a |
| `num.no_tf32`, `mem.alloc_conf` | three settings asserted outside autocast; TF32 forced on is caught; allocator live | v8-4 | 0a |
| `nest.el1`, `nest.departures` | v7 bit for bit; every owner's form reachable and bit for bit at its flag | v8-5 | 0a / 0b |
| `head.gate_scale`, `Hstar.gate_hash` | H\*_gate fitted after the events group; its hash in every reader | v8-2 | 0b events |
| `host.ek3` (in band, and at `leaky_ek3`), `host.ev_score_finite` | departure test | v8-5 | 0b events |
| `coupling.overlap_whiten`, `coupling.overlap_C`, `coupling.saved_bytes` (+ one data pointer), `coupling.ek2` at `identity` | v8-3 | v8-3, v8-5 | 0b coupling |
| `p3.ctx_rows` (every singular-evening, keep and floor level; both K4 phases; map not held fixed), `p3.act_rows`, `p3.kappa_inverse`, `p3.her_rows_summaries` (all 14), `p3.sval_ctx_zero`, `p3.price_split` | v8-6 | v8-6 | 0b P3 |
| `voltd.floor_mixed_miscal`, `voltd.floor_fallback`, `voltd.floor_bite` per slot (log) | v8-7 | v8-7 | 0b vol × td |
| `R.memory` | one measured figure for R's pre-fit | v8-8 | 0b R |
| `host.self_nonarrival_runlevel` (source printed) | v8-10 | v8-10 | 0b events |
| `guard.el3_act_blind_to_theta`, `el3.theta_typing` (ring, x block and x^cd read R(y°) at ϑ < 1) | v8-11 | v8-11 | 0b acts |
| `absflow.one_draw`, `own.gap_grad_runlevel` | v8-12 | v8-12 | 0b chain / path |
| `gap.blind_floor_real_dt` on every family | v8-13 | v8-13 | 0b per family |
| hosted groups (H2–H6 of v8-15), each with its owner's tests | v8-15 | [P-EMn] | 0b per field |
| `guard.*` for E1–E8, B1–B7, P-a–P-d, T1–T5, D12–D15, R8-k (B.7) | routes | B.7 | 0b per field |

**Nothing trains until phase 0a passes; no gate runs until its own 0b group passes.** These are code tests on synthetic tensors, not experiments.

## 3. Shapes, parameters, cost and memory

### 3.1 Parameters (v7 §3.1 holds; additions)

| Setting | Learned parameters | Change against v7 |
|---|---|---|
| every v7 setting | as v7 (0.70–1.28 M) | none. c̄_r(k), its visit weight and L are no-gradient buffers or per-step values |
| `p3_form = complete` on C | ≈ 1.27 M + the dead rows' frozen zeros (not counted) | none learned beyond v7's join |
| `acts = efference` | + ≈ 0.66 M (MLP_g, Conv_g, heads) [P-EM3] | — |
| `body` (J-b2) | + ≈ 0.10 M [P-EM4] | — |
| `second = path` | ≈ 0.20 M core, ≈ 1.05–1.2 M total [P-EM5] | — |
| `second = ttt` | + ≈ 0.32 M; split by person [P-EM6] | — |

### 3.2 Compute per frame

v7's figures (1.9–19 M multiply-adds per frame, both seats, forward) with: the whitening (≤ 4 × 4 Cholesky and two triangular solves on 129-wide rows per bin and group: < 0.1 M); the slot-keyed ratio (one 128-wide weighted sum per row: < 0.2 M); R† at `complete` (+ ≈ 2.8 M); the act head (+ ≈ 1–2 M) [P]; the body (+ ≈ 0.1 M) [P]; the path (≈ 9–11 M standalone) [P]; ttt (≈ S's plus the closed-form gradient) [P]. **Every hosted setting stays inside a 10-Hz live budget on the Mac.**

### 3.3 Memory: peaks and headroom, in both hardware classes

**Home card:** 24 GiB; ≈ 22.5 GiB usable with a display, ≈ 23.5 headless. Reserved = allocated × the ratio `mem.reserved` measures with `expandable_segments` set; until then × 1.05–1.15. The B = 48 trigger stays 21.5 GiB reserved headless and 21.0 with a display. **Data-centre class:** 80 GiB, where every row fits at B = 64 with ≥ 55 GiB spare, so only the home column binds. Private arithmetic from the EL files and CCEL2 §1.3, not evidence.

| Run (B, L; structure) | Allocated (GiB) | Reserved, est. (GiB) | Home headroom, display / headless (GiB) | Data-centre (80 GiB) |
|---|---|---|---|---|
| S (64, 600; single) | 10.9 | 11.4–12.5 | ≥ 10.0 / ≥ 11.0 | fits |
| C, store off / on (64, 600) | 12.1–16.3 | 12.7–18.7 | ≥ 3.8 / ≥ 4.8 | fits |
| **A0 (64, 600; two-level 100/25)** | 16.3–18.6 | 17.1–21.4 | display: B = 48 by the trigger, ≥ 1.9; headless at 64: ≥ 2.1 | fits at 64 |
| vol × td with the slot-keyed ratio | 9.6–12.8 (+0.03) | 10.1–14.7 | ≥ 7.8 / ≥ 8.8 | fits |
| C, `key = inverse`, `p3_form = strong` (W3; e^him) | 12.6–13.9 | 13.2–16.0 | ≥ 3.5 / ≥ 4.5 | fits |
| **C, `p3_form = complete`, padded rows, R† (EM2)** | 12.9–14.5 | 13.5–16.6 | ≥ 5.9 / ≥ 6.9 (store off); store on ≥ 3.2 / ≥ 4.2 | fits |
| **A0 + `complete`, or A0 + `acts = efference`** | 16.6–19.8 | 17.4–22.8 | **B = 48 by the trigger, with or without a display**; ≥ 1.8 / ≥ 2.0 at 48 | fits at 64 |
| **C with `key = inverse` + `acts = efference` (EM3)** | 13.0–15.1 | 13.7–17.4 | ≥ 5.1 / ≥ 6.1 (store off); store on ≥ 2.4 / ≥ 3.4 | fits |
| Coupling lean (`cov_per = person`), whitened | 9.5–14.4 | 10.0–16.6 | ≥ 5.9 / ≥ 6.9 | fits |
| **Coupling, ten groups, B = 48, `CovPrep`/`CovDown`, J inside one Function, whitened** | 12.6–14.7 + the backward's unpacked working set 1.8–2.7 | 15.1–19.5 | **≥ 3.0 / ≥ 4.0** (whitening adds < 0.05) | fits at 64 |
| **Chain m = 6 (two-level 50/7), gap bucket, fp32 carry** | 12.9–15.2 | ≤ 17.8 | ≥ 4.7 / ≥ 5.7 | fits |
| **Chain m = 8, B = 48** | ≤ 19.7 at 48 | ≤ 20.7 at 48 | **≥ 1.8 / ≥ 2.8** | fits at 64 |
| **J-b2 (body in the chain, m = 6) (EM4)** | 13.3–15.2 | 14.0–17.5 | ≥ 5.0 / ≥ 6.0 | fits |
| **J-ae (acts + body in the chain, m = 6) (EM3)** | 13.7–16.4 | 14.4–18.9 | ≥ 3.6 / ≥ 4.6 [P-EM3] | fits |
| **J-p2 (chain on lived time, m = 6) (EM5)** | 13.4–16.0 | 14.1–18.4 | ≥ 4.1 / ≥ 5.1 [P-EM5] | fits |
| **`second = path` standalone (EM5)** | 7–11 | 8–13 | ≥ 9.5 / ≥ 10.5 | fits |
| **`second = ttt`, h = 256 (EM6); split by person at equal width** | 9.6–12.0 | 10.1–13.8 | ≥ 8.7 / ≥ 9.7; at doubled hidden width ≥ 6.9 / ≥ 7.9 [P-EM6] | fits |
| EL4 standalone (J-b1) | 5.5–8.5 | 5.8–9.8 | ≥ 12.7 / ≥ 13.7 | fits |
| R pre-fit (d = 32); H\*_gate | < 2.3; ≤ 6 | < 2.6 (EK2's 3–5 GB to be measured, v8-8); ≤ 7 | ≥ 15 / ≥ 16 | fits |

**The binding rows stay A0, the ten-group coupling and the chain at m = 8;** A0 with `complete` or with `acts = efference` joins them, and the B = 48 trigger handles all four. **Every run keeps ≥ 1.8 GiB reserved headroom with a display and ≥ 2.0 GiB headless** (A0 + a hosted adder at B = 48, upper estimate); every other row keeps ≥ 2.4 GiB with a display. Headless remains a stated precondition for the binding rows (`mem.display_guard`). The allocator setting is expected to lower the reserved ratio on the binding rows; no figure here assumes it.

## 4. Training data and objective (v7 §4 holds)

- **Data:** the Seamless Interaction **train** split, both people's 65 cleaned features and validity per 100-ms window (training/data/README.md, loader.py, for shapes only; no data was opened). Lives are chained by the harness's iterator; gaps between interactions follow the **synthetic gap law (labelled):** gaps are 0 with probability 0.1, else log-uniform from 10 s to one day, independent of the recordings; **"shape in Δt set by construction; only the carry is scored."** Under this law the population optimum is flat in Δt, so training pushes carried content to slow levels (EK5's G1 consequence; EL5's E2), and a gap-blind baseline (v7-9's one definition, the 2 × 2) is booked per family.
- **Input validity (v6-14, v7 kept, extended):**
  - face zeros are values, not NaN; `face_present` is validity for `face_bs`, `head_deg`, `face_ch`;
  - every `where` precedes every cast and convolution;
  - his padded dead rows have validity 0 and are never written, never read by Π or R†;
  - EL4's gap flag is a separate input bit, so "absence" and "nothing seen" are not the same value;
  - `data.nan_free` and `data.invalid_invariant` run on both fp64 paths, the whitening, the event head, R and R†, and every hosted state.
- **Objective:** L_pred, the masked Gaussian NLL of both people's observed features at 2–30 s horizons on the setting's read. Added terms: each setting's own learned-state terms (v7); EK3's event score with the ratio target and the straight-through clamp; the VIB term; R's L_pair **in R's pre-fit only**, on her frames only. Hosted: EL3's L_self (her seat's next frame under the act head's law), stated as one more term of the one likelihood of recorded features, with the stop-gradient an engineering choice [P-EM3]; EL4, EL5, EL6 add no term (the inner loss of `ttt` is never a term of the objective).
- **No term rewards, scores or selects his expressions.** His features appear only as prediction targets and, in weak forms, as context; under strong forms only through R (v8-6). No act of hers is scored: EL3's act is fitted by self-prediction on her seat, and D is computed on validation only and read by nothing.
- **Learned, not derived:** every rate, gain, key, depth head, momentum weight, reading, act head, body law, path generator and inner-loss weight is fitted to this objective. The constants are labelled engineering constants (v7's, plus λ = 0.1, n_min = 64, the gate cap 16, the s buckets {3, 6, 10}); none encodes a behavioural law. **No named situation, behaviour or emotion category appears in any line, head or row.**
- **Why this objective gives her internal state what the Principles ask** (v7 §4 and EK1 §4 hold): forecasting both people over 2–30 s from a state carried across gaps forces the state to hold what of the lived past predicts each person's next minute (persistence across turns and days, Goal); reading him through her own body map at strong forms puts the other in her coordinates (Principle 3); body variables with satiable form (H4) give Principle 2 and 6's innate form with learned satisfiers and no reward; no label enters (Principle 1).
- **Batching and sequence length:** chunks of 600 frames at B = 64, or 48 by the reserved-memory rule; state carried and detached between chunks (v7).

## 5. Recipe, gate, baselines (v7 §5 holds)

- **Gate:** 20 % of a full run, for every supported setting, after its 0b group (v8-1).
- **Baselines:** GRU, Mamba-2, GDN, TXL, WST, EB1, ν = ∞, GDN-κ; the gap-blind 2 × 2 per family; hosted owners' baselines (EL3's context-only and ring-only heads as the Principle-5 comparison; EL4's free-latent control and no-body reader; EL5's commuting corner; EL6's `f = linear` and `inner = fixed`) [P-EMn].
- **Budget:** §B.1 and §B.2, both columns.

## 6. Comparison with existing operations (v7 §6 holds; what v8 adds)

- **Attention:** retrieval over a window with no carried state across a gap. v8's settings carry learned state over an exact Δt; R is a frozen, generative-inverse read-out of her own body that every strong form shares.
- **SSMs (S4, Mamba):** the chain is a positive SSM with time-varying couplings and an exact long-gap step; EL5's path (hosted) is a linear CDE whose generators are driven by both people's increments, so it represents order and lead–lag in one layer; v8's TwoSum carry makes year-scale modes exact in fp32.
- **Linear attention and fast weights (DeltaNet, GDN, Titans, TTT):** S is a delta-rule fast weight with an elastic part; C a Kalman fast weight; EL6's `ttt` a two-layer fast network whose linear corner is S at S ≡ 0. **The coupling's write is now a GLS step under overlapping windows with correlation in both gain and certainty**, which none of these represents.
- **LSTM/GRU:** fixed capacity per unit, no exact long-gap step.
- **NTM/DNC:** content addressing with allocation; here sparsemax keys and no allocation; the store tier is the nearest analogue.
- **What is original in v8 is engineering, not mechanism:** one masking function that makes "strong" the same object in every reader of her context, act included; a changeability floor calibrated per address; one schedule-derived correlation used identically in the mean and the certainty.

## 7. Ingredients, and what was left out (v7 §7 holds; additions)

- **Added:** GLS whitening of correlated measurements by Cholesky (Kailath, Sayed and Hassibi 2000, from memory, via CCEL1); covariance shrinkage toward the identity (Ledoit–Wolf's idea, from memory; here a fixed λ, labelled); key-weighted calibration ratios (the keyed decayed-sum primitive v7 already uses for Ŝ^A(k)); scheduled sampling on context inputs (Bengio et al. 2015, from memory, via CCEL2, for H3). The X-files are cited through their owners: EF1–EL1 for the map, EJ2/EK2 for the coupling, EJ3/EK3 for events, EJ4/EK4/EL2 for R and Principle 3, EJ5/EK5 for the chain, EL3–EL6 for the hosted new fields.
- **Left out:** a fused Triton coupling kernel (conditional on κ̂ > 2.0; no budget assumes it); EL2's narrower summaries rule (C's summaries of his rows kept; refused by EL2-S1); a per-life draw of `gap_grad`; `theta_scope` as an operator sub-row; any cap on a moment at singular-evening "off" beyond the labelled ones whose bite is printed; the hosted joins refused for four lines (J-b3, deficit as `ttt`'s query, path into context).

## 8. What could reach Claude

Nothing. No line, head, act, residual, deficit, path state, weight or reading produces text or enters a prompt, and **no fixed text for Claude is proposed**. Every route to the forecast handle is guarded (§B.7).

---

# §B. Harness v12 (exempt from the count)

v12 is EL1's v11 with every EL critic objection to EL1's harness part repaired, re-priced on the EL files, and bound to code base v8. **It decides no operator switch, chooses no training set, ranks no set, and proposes no fixed text for Claude.** The final training set is the operator's (brief.md S0, Q16). The run order and the cut order are engineering, fixed here.

## B.0 What v12 changes from v11, in one list

1. **The decision-ready table is re-summed with R booked once** and H\*_gate added, and it now prices **eight sets side by side**: the EJ critics' (CCEJ1, CCEJ2, CCEJ3), the EK critics' (CCEK1 = CCEK2 on the same blocks, CCEK3 = CCEJ3) and the EL critics' (CCEL1 A and B, CCEL2, CCEL3 with and without EL3's gate), in both hardware columns, none ranked (B.1, B.2).
2. **Phase 0 is staged** (0a before the first full run; 0b per field before its gate), and **the pre-registration freeze is staged with it** (B.3).
3. **H\*_gate** is fitted after the events group of 0b and before every gate-scale reader of marks (B.3).
4. **One fidelity rule with W3 hosted** in every strong form, the live arm under the record's scope stated as the record has it, and `complete` booked beside it, labelled broader (B.8).
5. **The route registry** gains E1–E8, B1–B7, P-a–P-d, T1–T5, D12–D15 and opens R8-k (B.7).
6. **`own.time`:** the stance column gains the new entrants; `body_gap` is the absence flow's body value with one draw per life; EL5's "only fades" flag; `gap_grad` a labelled run-level sub-row of the first ground (B.5, B.10).
7. **ϑ_N's row** names EL3's site, relabelled as a lived-state proxy (B.10).
8. **The cut rule's step 10** counts the EL critics' picks, logs the operator rows a move would leave untrained, and yields to the operator's own order among his set's picks (B.9).
9. **Registry and logs** from all three EL critics (v8 §2.5; B.11).

## B.1 The decision-ready table: eight critics' first sets, re-summed on the EL files (none ranked, none chosen)

**Columns.**
- *Data-centre* is A100-80G-class GPU-hours; *data-centre days* = central ÷ 24 on one card.
- *Home* is one 24-GB RTX 3090/4090-class card: data-centre × κ, with κ = 1.3 / 1.6 / 2.0 on the central figure. Phase 0a's κ̂ per run type replaces κ.
- *Span* runs from data-centre low × 1.3 to data-centre high × 2.0. *Days* = home hours ÷ 24 on one card running continuously.

**The order of the rows is the critics' round and numbering, not a ranking.** Which set is trained is the operator's. The arithmetic is private (/tmp/claude-0/EM1/sets.py) and is not evidence.

**One footing for every set** (the blocks of B.2):
- **R booked once** (1.0–2.0, central 1.5) in every set, and K2-lean priced without it (CCEL2 §1.1 item 4; v8-8). This lowers v11's CCEK1/CCEK2, CCEJ1 and CCEJ2 figures by 1.5 central; CCEK3's is unchanged.
- **H\*_gate** (0.5–1.0, central 0.75) in every set, because every set runs at least one gate that reads marks (an events gate, or J-a's arm of the coupling gate).
- EL2's lean is booked at 18.5 central (its 19.3 less its own R and phase-0 items, which v8 books once); e^him 0.2 wherever a strong row runs.
- CCEJ2's blocks beyond CCEJ1's (P3, P5, K3 hosted, g4s in place of g4, one more flip pass) are carried as their v11 difference, 41.3–74.5 (57.9).
- v8's other changes (whitening, the slot-keyed ratio, W3, TF32 off, the departure tests) are inside H10's +0.3–0.6 test allowance and the coupling's `CovPrep`/`CovDown` delta; none moves a central figure by 0.1 or more.

| Set (critic's round and number; not a ranking) | What the critic named | Data-centre, low–high (central) | Data-centre days | Home central at κ 1.3 / 1.6 / 2.0 (GPU-h) | **Days on the home card at κ 1.3 / 1.6 / 2.0** | Home span (GPU-h); days | The critic's own figure |
|---|---|---|---|---|---|---|---|
| **CCEJ1** | map family with EH2; coupling lean, hosted; events gates | **123.9–233.5 (176.7)** | 7.4 | 230 / 283 / 353 | **9.6 / 11.8 / 14.7** | 161–467; 6.7–19.5 | 151.4 (EJ blocks) |
| **CCEJ2** | A+ (map family, EH2, EH4-C pair, EH3); coupling lean; events hosted | **165.2–308.0 (234.6)** | 9.8 | 305 / 375 / 469 | **12.7 / 15.6 / 19.5** | 215–616; 8.9–25.7 | ≈ 218 (EJ blocks) |
| **CCEJ3 = CCEK3** | map family with EH2; EK4's join, both rows, with the mask; EK5's chain lean with the absence flow; coupling and events gates | **153.5–285.5 (219.5)** | 9.1 | 285 / 351 / 439 | **11.9 / 14.6 / 18.3** | 200–571; 8.3–23.8 | 207.8 (v10 blocks) |
| **CCEK1 = CCEK2** (the same blocks) | map family with EH2; EK2 coupling lean, hosted; EK4's join lean, one R; events gates | **134.1–251.1 (190.1)** | 7.9 | 247 / 304 / 380 | **10.3 / 12.7 / 15.8** | 174–502; 7.3–20.9 | 181.4; 188.2 |
| **CCEL1 set A = CCEL2's set** (the same blocks) | map family on v7/v8 with EH2; EK2 coupling lean, hosted, strong arm at `ctx_other = inverse`; EL2's lean, three rows, on one frozen R; events gates | **137.4–259.0 (195.6)** | 8.2 | 254 / 313 / 391 | **10.6 / 13.0 / 16.3** | 179–518; 7.4–21.6 | 196.1; 195.1 |
| **CCEL1 set B** (the critic's new-field variant, "for the operator's comparison") | set A with EL6's lean (`ttt_split = person`, `f = linear` and `inner = fixed` at the gate) in place of the coupling lean | **128.1–239.9 (182.7)**; with the coupling gate g3 beside it: 186.6 | 7.6 | 237 / 292 / 365 | **9.9 / 12.2 / 15.2** (with g3: 10.1 / 12.4 / 15.6) | 167–480; 6.9–20.0 | 182.1 (CCEL2's variant with g3: 186.5) |
| **CCEL3** | map family with EH2; EL2's lean, three rows; EK5's chain lean with the absence flow drawn; coupling and events gates | **141.8–267.4 (204.0)** | 8.5 | 265 / 326 / 408 | **11.0 / 13.6 / 17.0** | 184–535; 7.7–22.3 | 203.3 |
| **CCEL3 with EL3's stage-A gate** | as CCEL3, plus EL3's act head on a frozen C checkpoint (lean, ϑ drawn as a labelled proxy) | **149.8–279.4 (214.0)** | 8.9 | 278 / 342 / 428 | **11.6 / 14.3 / 17.8** | 195–559; 8.1–23.3 | 213.3 |

**Second table: what each set trains, gates and draws** (facts from each critique; none chosen).

| Set | Trained to full runs in the first wave | Gated only | Principle 3's strong form in the first wave | Operator rows drawn and scored beyond the shared ones (singular evening, keep, floor and pull, K4, `cause_birth`) | Not in the first wave |
|---|---|---|---|---|---|
| CCEJ1 | S, C, C/slot, store gated, blind cells; EH2; coupling lean | events (g4) | "weak form (inverse regressor, raw context)" unless booked at `ctx_other = inverse` | no `omission.stings` level beyond gate scale | EH4-C pair, EH3, events, join, model of the other, chain, EL fields |
| CCEJ2 | as CCEJ1, plus EH4-C pair, EH3, events hosted | events standalone (g4s) | as CCEJ1 | `nonarrival` (hosted levels × 3, per K4 reading); `partner_maps` by `iter.partner_changes` | join, model of the other, chain, EL fields |
| CCEJ3 = CCEK3 | S, C, C/slot, store gated, blind cells; EH2; EK4's join both rows; chain lean | coupling (g3, J-a after its head), events (g4) | the join's strong row (W3 hosted), 1 seed | `write_depth` (× 3 per `readout`); **the absence flow** drawn ½ per life (chain); `nonarrival` gate scale only | EH4-C pair, EH3, coupling, events, model of the other, EL fields |
| CCEK1 = CCEK2 | S, C, C/slot, store gated, blind cells; EH2; coupling lean (lean ×3, strong ×1 at `ctx_other = inverse`, static ×1); EK4's join lean | events (g4) | the join's strong row; the coupling's strong arm (both W3 hosted) | `partner_maps` only if `iter.partner_changes` > 0; no `omission.stings` level beyond gate scale; the absence flow not trained | EH4-C pair, EH3, events, model of the other, chain, EL fields |
| CCEL1 A = CCEL2 | as CCEK1, with EL2's lean (weak, strong with W3, complete on padded rows) in place of EK4's join lean | events (g4) | EL2's strong row and the coupling's strong arm, on one frozen R; `complete` beside, labelled broader | as CCEK1's; the absence flow not trained | chain, events, EL3–EL6 (CCEL1's second wave: EK3 hosted, EL5 lean, chain lean, EL3 stage A, EL4 standalone gate) |
| CCEL1 B | as A with EL6's lean in place of the coupling lean | events (g4) | EL2's strong row (the coupling not trained); EL6's row "weak on the memory's features" unless J-tp is booked [P-EM6] | as A | coupling, chain, events, EL3–EL5 |
| CCEL3 | S, C, C/slot, store gated, blind cells; EH2; EL2's lean, three rows; chain lean | coupling (g3), events (g4) | EL2's strong row (W3), 1 seed; `complete` beside, labelled broader | `write_depth` (× 3); **the absence flow** drawn ½ per life; `nonarrival` gate scale only | coupling full, events, EL4–EL6 |
| CCEL3 + EL3 gate | as CCEL3 | as CCEL3, plus EL3 stage A (C only) | as CCEL3; the act head reads r through W3 | as CCEL3, plus ϑ drawn as "lived-state proxy" (gate scale) | as CCEL3 |

**Reading the tables (facts, no ranking).**
- **Two pairs of sets are the same blocks:** CCEK1's and CCEK2's (190.1), and CCEL1's set A and CCEL2's (195.6). CCEK3's equals CCEJ3's.
- CCEL1 A differs from CCEK1/CCEK2 only by EL2's lean (18.5) in place of EK4's join lean (13). CCEL3 differs from CCEK3 only by EL2's lean in place of EK4's two full join rows (34).
- At κ = 1.6, the sets run from **11.8 days (CCEJ1) to 15.6 days (CCEJ2)**; the EL critics' sets from **12.2 days (CCEL1 B) to 14.3 days (CCEL3 with EL3's gate)**. The spans overlap widely, because per-epoch figures are estimates and κ is not yet measured; phase 0a narrows both.
- **Adders and substitutes, each priced alone** (data-centre central on v12's footing; home at κ 1.6; days at 1.6):

  | Change | Data-centre | Home | Days |
  |---|---|---|---|
  | store tier | +31.8 | 51 | 2.1 |
  | EH4-C pair; EH3 | +22.9; +14.8 | 37; 24 | 1.5; 1.0 |
  | EK5 chain lean (harness block; EK5's own figure 27.4) | +35.0 (+27.4) | 56 (44) | 2.3 (1.8) |
  | EL2 lean **in place of** EK4's join lean | +5.5 | 9 | 0.4 |
  | EL2 full (three rows, seeds, coupling complete, J-a strong) **in place of** its lean | +30.7 | 49 | 2.0 |
  | EL3 stage-A lean (gate) [P-EM3] | +10.0 | 16 | 0.7 |
  | EL3 full (stages A and B) [P-EM3] | +36 | 58 | 2.4 |
  | EL4 lean [P-EM4] | +8.7 | 14 | 0.6 |
  | EL5 lean [P-EM5]; with `gap_grad`'s second full run | +25.7; +30.2 | 41; 48 | 1.7; 2.0 |
  | J-p2 (gate + full) [P-EM5] | ≈ +8 | 13 | 0.5 |
  | EL6 lean **in place of** the coupling lean [P-EM6] | −12.9 | −21 | −0.9 |
  | EL6 lean as an adder [P-EM6] | +17.6 | 28 | 1.2 |
  | J-ae (EL3 + EL4 inside the chain) | [P-EM3] | — | — |
  | EK3 events hosted lean **in place of** the coupling lean | −18.9 | −30 | −1.3 |
  | EK3 standalone; both | +20.0; ≈ +44 | 32; 70 | 1.3; 2.9 |
  | EK2 full **in place of** lean (main arm at κ ≈ 2.3) | +43 | ≈ 99 | 4.1 |
  | chain full | +84 | 134 (147 at κ_chain 1.75) | 5.6 |
  | without the coupling (its gate g3 instead) in CCEK1/CCEK2/CCEL1 A/CCEL2 | −26.6 | −43 | −1.8 |
  | two more strong-row seeds (CCEK2's three-seed rule for Rule A's `key`) | +6.4 | 10 | 0.4 |

## B.2 Blocks on the EL files (data-centre, low–high (central))

| Block | v11 | **v12** | Source |
|---|---|---|---|
| H10 harness items (phase 0a and 0b tests inside) | 10.9–21.5 (16.2) | 10.9–21.5 (16.2) | EK6, EL1 |
| E₃′ evaluation | 10.4–20.5 (15.5) | unchanged | EK6 |
| P1 map family on v8, store gated, blind cells | 43.6–80.5 (62.0) | unchanged | EK1 |
| P2 EH2; P3 EH4-C pair; P5 EH3 | 42.7; 22.9; 14.8 | unchanged (P2 30.6–54.8) | EK6 |
| **R pre-fit (d = 32), once per programme** | 1.0–2.0 (1.5), booked in every set **and** inside K2-lean | **1.0–2.0 (1.5), once** | v8-8 |
| **H\*_gate** | — | **0.5–1.0 (0.75)** | EK2's price; v8-2 |
| **K2-lean**, without R, with `CovPrep`/`CovDown` and whitening | 22–44 (31) + 0.5–1.5 | **21.5–43.5 (30.5)** | EK2; CCEL2 |
| K2 full | 51–102 (74) | unchanged, without R | EK2 |
| K3 standalone; hosted; both; join; hosted lean | 20.0; 23.9; ≈ 44; 16.6; 11.6 | unchanged | EK3 |
| K4 standalone; lean; join; join lean; e^him | 53; 23; 34; 13; 0.2 | unchanged | EK4 |
| **EL2 lean (three rows), without R and phase 0** | — | **13.3–24.9 (18.5)** | EL2 §10.4 |
| EL2 full, without R and phase 0 | — | 36.2–65.4 (49.2) [P-EM2] | EL2 §10.4 |
| K5 chain full; lean (harness block); lean (EK5's own) | 84; 35; 27.4 | unchanged | EK5 |
| **EL3 stage-A lean; full** | — | **8–12 (10); 30–43 (36)** [P-EM3] | EL3 §9 |
| **EL4 lean; full** (phase 0 stripped) | — | **5.8–11.6 (8.7); 22–42 (31.7)** [P-EM4] | EL4 §7.3 |
| **EL5 lean; joins J-p1 + J-p2** (phase 0 stripped) | — | **15.2–39.1 (25.7); 9.6–21.7 (15.6)** [P-EM5] | EL5 §8 |
| **EL6 lean; full** (phase 0 stripped) | — | **12.2–24.4 (17.6); 24.3–48.6 (34.6)** [P-EM6] | EL6 §5.3 |
| g3; g4; g4s; flip per block | 3.9; 7.35; 3.4; 0.2 | unchanged | EK6 |

## B.3 Run order, in one list (engineering, fixed)

1. **Phase 0a** (≈ 3–4 home hours; v8-1): the 0a tests; `perf.card_timing` (κ̂ for S, C, C/slot, A0, GRU); `mem.reserved` with the allocator setting and `mem.display_guard`; `det.bitwise`; `iter.partner_changes`. **Output:** the card plan for the 0a types in both columns. Nothing is cut.
2. **GRU gate** (fixes β; two seeds give the borrowed SD for gate-scale choices).
3. **The map family's gate**, v8 against v7 (`nest.el1`), and the hosted smokes of S, C, C/slot, A0.
4. **Freeze 1** (written to the run log before the first full run): Rule A's list and cells **for the map family**; the flip check's readings, fractions and where each choice can be read; κ̂ for the 0a types; T2's budget; the fidelity rule; the EL critics' pick counts for cut step 10 (or the operator's own order, B.9).
5. **First full run: the map family's C/slot.** It arms the cut trigger.
6. **Phase 0b, field by field, in the card's slots between runs** (each group ≈ 0.3–1 home hour, never on the critical path of a run in progress): R, then events, then Principle 3, then the coupling, then vol × td, then the chain, then each hosted setting in the set (H2–H6).
7. **R's pre-fit** (after 0b's R group; before any Principle-3 run). Alive checks N_eff ≥ 2, `psi.cap`, `psi.freeze`; `R.pre_hash` logged. A failed alive check means "not implemented" for every strong form, never "worse".
8. **H\*_gate** (after 0b's events group): fitted, frozen, hashed (v8-2).
9. **J-a's head:** H\*_gate frozen on both people's frames, ω_r initialised at (1 − p̄_m)/p̄_m; before the coupling's J-a arm.
10. **Gates, each only after its 0b group:** EH2's and EH4's C-pair gates after C/slot's gate; EH3's if P5 is in the set; the store gate; EH5-P's if P4 is in the set; the coupling gate (g3, J-a as one arm); the events standalone gate (g4s) and hosted gate; the join gate (EL2's rows, or EK4's join); the chain gate; the model of the other's gates; the hosted new-field gates in the set (`ttt`, J-b2, path / J-p2, EL3 stage A once its host checkpoint exists, J-ae [P-EM3]); the gap-blind 2 × 2 cells. A gate whose group has not passed is reported "not run: repair pending".
11. **Freeze 2, per field, before that field's first full run:** its Rule A list and cells; κ̂ for its run type; for EL5, both `gap_grad` runs booked (v8-12).
12. **Full runs** (C/slot already done):
    1. GRU;
    2. the map family (C, S, GDN-κ, the better GDN, EB1, ν = ∞);
    3. the gap-blind 2 × 2 cells;
    4. the bias run;
    5. EH2 (EH2, `cause_per = bin`, no births, prior-only);
    6. EH4's pair; EH3; EH5-P;
    7. **events main run, where a full events run is in the set** (its H\* then replaces H\*_gate for every later full run that reads marks; v8-2);
    8. **new-field blocks in the set:** the coupling; the join (EL2's three rows, or EK4's); the chain; events hosted (after the standalone); the model of the other standalone; `second = ttt`; J-b2; the path family and J-p2 (both `gap_grad` runs); EL3 stage A (needs a trained C checkpoint; with `key = inverse`, the join's checkpoint), then stage B; J-ae [P-EM3];
    9. Mamba-2, GDN, TXL, WST.

    The K4 phase applies to streams born in each run's last 20 %.
13. **Seeds** (Rule A's first), then **long runs**; Rule A's choices; **the K4 flip check on every winner and every tie-break** (v11 B.6.2); the fidelity reports; the gap-blind labels per floor level.
14. **Evaluation** on `eval_disjoint` test, after all selection on dev. EL3's D (E1) on 1 % of validation frames only, under `no_grad`, read by nothing.
15. **Second wave:** v11 B.3 step 15's order, with the block names of B.2. A Principle-3 setting cannot enter it before R's pre-fit; events hosted cannot enter before an H\* exists; EL3 cannot enter before its host checkpoint exists.

## B.4 Gate prerequisites per field (v11 B.4 holds; additions)

- **Every gate:** its phase 0b group passed on this card (`harness.phase_groups`), and freeze 1.
- **Every Principle-3 arm:** `reading.shared`, `R.pre_hash`, `psi.freeze`, `p3.kappa_inverse`, **`p3.ctx_rows` at every singular-evening, keep and floor level** (map not held fixed), `p3.her_rows_summaries` (all 14), `p3.price_split`.
- **Coupling:** v11's list, plus `coupling.overlap_whiten` and the one-data-pointer assertion.
- **Events and every gate-scale reader of marks:** `head.gate_scale`, `Hstar.gate_hash`, `host.ek3` (in band), `host.ev_score_finite`.
- **vol × td:** `voltd.floor_mixed_miscal`, `voltd.floor_fallback`.
- **Hosted settings:** `p3.act_rows` and `el3.closed_loop` at every drawn ϑ level (acts); `body.alive_satiated` and the gate cap's bite (body); `path.contraction` in training precision with large signed jumps and `chaintd.passive` (path, J-p2); `ttt.alive_step` and `ttt.jac_norm` (ttt); each owner's further list [P-EMn].

## B.5 `own.time`: the absence flow, the stance column, and `gap_grad`

### B.5.1 The absence flow (v11 B.5.1 holds; extended)

- **"Absence flow"** stays a labelled sub-row of `own.time`'s second ground: whether her state keeps moving during an absence, or only what she holds fades. **Values: moves; only fades.** Drawn ½ / ½ per life, scored per cell, **settable live, no default.** None of its values is labelled default or chosen.
- **Per entrant where it is settable:** the chain (moves = Rule A's `gap_rates` ∈ {context, static}; only fades = `leak_only`); **EL4's body** (moves = `body_gap = rest`; only fades = `body_gap = held`; CCEL3 ruling 7); **EL5's path** (moves = rotation and fading on absence steps; only fades = Ω_c's skew part set to 0 on absence steps) [P-EM5]. Under J-b2 and J-ae **one draw per life** sets chain and body together.
- **Sentences printed beside every result:** "At pull off and floor none, `leak_only` leaves U changed only by the chain's own learned leaks ℓ_k; it is not the stopped clock." "Under `body_gap = held`, ζ is unchanged across an absence; `absence_clock = stopped` coincides with it."

### B.5.2 Per-entrant stance column (a placement fact by construction, not a realisation)

| Entrant | Stance during an absence, by the lines as written | Settable? |
|---|---|---|
| EH1-S (S, S/slot) | moves (consolidation of the elastic part across a gap) | no |
| EH1-C, C/slot, td-C; EH2, EH3; vol, vol × td; td-spread | fades toward the prior | no |
| coupling (EK2) | fades (Γ → Γ₀, Σ → Σ₀) | no |
| events (EK3) | fades | no |
| model of the other (EK4) | moves (slots toward a context-set Z^∞) | no |
| `key = inverse` join; EL2's three rows; `events = channels` | the host's stance (S moves; C fades) | no |
| chain (EK5) | both | **yes: the absence flow** |
| **EL3 (`acts = efference`)** | nothing of its own carried (the act ring is masked at a gap); the host's stance | no |
| **EL4 (body; J-b1, J-b2)** | both: rest (moves) or held (only fades) | **yes: the absence flow (one draw with the chain under J-b2)** |
| **EL5 (path; J-p1, J-p2)** | moves (rotation and fading) as filed; only fades by the flag [P-EM5] | **yes, once the flag is hosted** |
| **EL6 (`second = ttt`)** | fades toward the population network W₀ | no |
| any entrant at `gap_carry = blind` | its clocked stance at Δt_blind (a baseline, labelled; in EL5 it equals the stopped clock) | — |

### B.5.3 `gap_grad`: a labelled sub-row of `own.time`'s first ground (EL5's family only)

- **Values:** `through` (the absence step's gradient reaches the clock generator; carried content tends to become clock-inert, the clock reaching it through the floor and transients) and `sg` (the gradient is stopped; carried content sits in the initialised slow spectrum, which the raw clock reaches). **Run-level, both trained to full runs, both checkpoints kept, settable live by checkpoint, no default** (CCEL3 ruling 11). Never drawn per life inside one run, never adopted by loss, never chosen by Rule A.
- Label beside every EL5 result: "the absence clock is trained at raw only; warped and stopped are reached live without training" (CCEL3 §2.1 m5); "the blind-against-clocked comparison is raw against stopped under the synthetic gap law and carries no evidence on how the operator should set the clock".
- [P-EM5] for EM5's names and the exact gradient form.

## B.6 Rule A v12 and the K4 flip check

v11 B.6 holds (the flip check on winners and tie-breaks; where it can be read; the carry rule). Changes:
- **Map:** `floor_key` is engineering (v8-7), not a Rule A arm; `za_floor` {row, model}, tie `row`, now the slot-keyed ratio floor.
- **Coupling:** `overlap` is engineering; `writers` {pooled, each} stays Rule A, tie pooled, labelled "exact to the logged spread" and, where fewer than 1 % of steps have J > 1, "unpowered by schedule".
- **Hosted arms:** each owner's list, at gate scale unless booked to seeds, labelled "gate scale" [P-EMn]; `ring_src` (EL3) by Rule A on held-out free-running self-likelihood; **never in Rule A:** `p3_form`, `rows_other`, `mark_input`, `body_input` (fidelity), `body_form` (`satiable` is kept by Principles 2 and 6; `free` is a priced control), ϑ, `theta_scope`, `gap_grad`, the absence flow, `self_nonarrival`.
- **Cells:** v11's, plus the absence flow × `body_gap` as one draw under J-b2 and J-ae; EL5's `gap_grad` as two runs, not cells.

## B.7 `seek.forecast`: the route registry (v11 B.7 holds; added)

**No entrant scores, ranks or chooses an act.** Every guard carries the label **"encodes no act path; broader than off; not the record's direct-effect form,"** except E1, labelled **"direct-effect contrast on her state (the ingredient of off's score; nothing scores); computed; consumed by nothing"** (CCEL3 EL3 m2 and ruling 5). A route that an entrant's file does not list is a compliance failure. Routes are owned by EM2–EM6; their exact tests are [P-EMn].

| # | Route | Entrant | Test |
|---|---|---|---|
| **E1** | D: the effect of her act on her own state with his frames held at their pre-act forecast | acts (EL3) | `guard.el3_direct` (one caller, `no_grad`, log only, 1 % of validation frames); **`guard.el3_direct_unread`**: never read by Rule A, a gate condition, the cut rule, a probe or a log consumer that feeds any of these |
| E2 | the act head at a counterfactual state (the twin) | acts | `guard.el3_twin` |
| E3 | her generator at a counterfactual command (planning through her body) | acts | `guard.ej4_doors` extended |
| E4 | the gradient of any forecast with respect to her act | acts | `guard.el3_grad_split` |
| E5 | several draws of her act's random part and a selection among them | acts | `guard.el3_one_draw` |
| E6 | the total-effect roll-out | acts | `guard.el3_no_total` |
| E7 | x^cd at a counterfactual act | acts | `guard.no_altered_passes` extended to x^cd |
| E8 | the act head reading a forecast of his response to a candidate act | acts | `guard.el3_causal_read` (none exists) |
| B1, B3 | δ or ζ (hers, or his read through her law) at counterfactual inputs | body (EL4) | `guard.body_no_counterfactual` |
| B2 | ∂δ/∂(her frame) used outside the training loss | body | `guard.body_grad_consumers` |
| B4 | δ as a score of candidate frames from any generator | body (with acts) | `guard.body_no_scorer` |
| B5, B7 | the ring read or the chain's key at a counterfactual δ | body | `guard.body_query_realised` |
| B6 | the body step over a counterfactual Δt | body | Δt only from the schedule |
| P-a | the read at a substituted path of hers | path (EL5) | `guard.path_counterfactual` |
| P-b | the absence step at a counterfactual clock value | path | `guard.path_dt` |
| P-c | ∂(his forecast)/∂(her increments) through the exponential, exported | path | `guard.no_jacobian_export` |
| P-d | the boundary step at a counterfactual jump | path | `guard.no_altered_passes` |
| T1 | an inner step with a substituted target of hers | ttt (EL6) | `guard.ttt_target_lived` |
| T2 | his forecast differentiated live through W | ttt | `guard.ttt_no_live_grad` |
| T3 | the fast memory queried at a substituted context of hers | ttt | `guard.no_counterfactual_key` extended |
| T4 | several inner steps on imagined futures | ttt | `guard.ttt_single_step` |
| T5 | the decay at a chosen Δt | ttt | `guard.chain_dt` extended |
| D12 | a candidate reading of hers → R† → a frame → a forecast | P3 (EL2) | `guard.decode_doors` |
| D13 | a candidate frame of hers → his reading-marks | P3 | `marks.his_only` |
| D14 | a candidate frame → his reading-row targets | P3 | `lived.reading` |
| D15 | P_m's masked LayerNorm at substituted rows | P3 | evaluation-only removal passes (D9) |
| **R8-k** (opened) | his marks from his reading at a substituted frame of hers | P3 with `mark_input = reading` | `marks.his_only` |

**Handle rows (not proposed, not wired), each at `seek.forecast` / L27:** as v11, plus E2–E8, B1–B7, P-a–P-d, T1–T5, D12–D15 and R8-k. **The "on" form of `seek.forecast` is not representable in any entrant** (no function rolls her state with his frames from a read that saw her substituted act): a placement fact, labelled.

## B.8 One fidelity rule for every Principle-3 arm (v11 B.8 holds; W3 and the three rows)

| Arm | Strong form | Weak form | Broader, booked beside |
|---|---|---|---|
| coupling `regressor` | `regressor = inverse` ∧ `ctx_other = inverse`, W3 | `projection`; or "weak form (inverse regressor, raw context)" | coupling `complete` [P-EM2] |
| the join / EL2's rows | χ = 0 ∧ `ctx_other = inverse`, EK4's κ mask, W3 (her rows only in P_m and all 14 summaries; his blocks of Π zeroed) | χ = 1 | `complete` (his rows stored as readings, decoded by R†) |
| events hosted under `ctx_other = inverse` | his marks out of x; κ by `p3.kappa_inverse`; `mark_input = reading` at J-a strong | as written | — |
| EL3's act head | reads r through W3 | reads r unmasked | reads r from a `complete` host |
| EL4's body | `body_input = reading` | `raw` | — |
| EL6's `ttt` | W3 on Π; "weak on the memory's features" unless J-tp | — | J-tp (EL6 × `complete`) [P-EM6] |

- **The live arm under the record's scope is `strong` (with W3).** This is what the record already says (CCEI3 §5, CCEJ3 §2.4, CCEK3 ruling 2 (a), CCEL3 ruling 1): his raw stored futures may be read back as his own forecast, and no further. **`complete` is booked to full runs where a set books it and reported beside `strong`, labelled "broader than the record's scope on the value route".** Making `complete` the live arm would widen a decided Principle's scope; that is the operator's, and a context note sits beside the final training set (B.10). If `strong` is not implemented, the row below it stands; `complete` does not replace it.
- **One body map:** R as in v7-2. If `reading.shared` fails, every strong form is "not implemented", never "worse".
- Each strong row's price against weak is printed in two parts (v8-6): s_val-dec on his targets, and on hers.
- Person asymmetry under strong and complete is tested (`p3.person_asym`); beside every Principle-3 price the placement fact is printed: "her body in training is the population of recorded self-seats".

## B.9 The cut rule (engineering; fixed)

**Trigger:** v11 B.9 holds. Nothing is cut before the first full run; the trigger is armed after the map family's C/slot full run; T1 (timing) and T2 (calendar) as in v11, with κ̂ per run type from phase 0a or the field's 0b.

**Cut order (changes to v11):**
1. **κ̂_coupling > 2.5 swap**, only where K2 full is in the set and the lean arm passed EK2's calibration rule (v11); the fused kernel first if built and passed.
2. Through 8: as in v10/v11.
9. **Lean forms, block by block,** lowest-ranked by step 10's count first, new-field blocks first among equals: K5 full → lean; K4 standalone → lean, K4J → K4J-lean; K2 full → lean; K3 both → hosted → hosted lean; **EL2 full → EL2 lean; EL3 full → stage-A lean; EL4, EL5, EL6 full → lean** [P-EMn]; then P3 → P3-lean; P5; P4; P1.
10. **One pick moves to the second wave:** the pick with the fewest first-wave picks among **the latest completed critique round at freeze 1** (round EL's critics unless round EM's critics complete first). Ties go to the larger central cost, then to the pick later in the run order. **P1 is never moved.** Labelled "engineering".
    - **The log names every operator row (or labelled sub-row) that would lose its only trained form** with the moved pick, before the move (CCEL3 §2.1 m4). Example: moving the chain lean removes the only first-wave entrant where the absence flow is trained and settable, unless J-b2 or the path family is in the set.
    - **If the operator states his own order among the picks of his chosen set, that order replaces the critics' counts.** The counts are a default for engineering only.
    - *For illustration only, on the EL critics' picks* (CCEL1 A and CCEL2 as written; CCEL1 B counted as an alternative, not a pick; CCEL3's EL3 gate counted as a gate): P1 three, P2 three, EL2's lean three, coupling lean two, chain lean one, EL3 stage-A gate one, EL6 lean zero (alternative). Every other block has none. So any pick with none moves first; then, among picked blocks, the chain lean (35.0) before the EL3 gate (10.0); then the coupling lean (30.5); among the threes, P2 (42.7) before EL2's lean (18.5); P1 never moves. The log would name the absence flow when the chain lean moves.

**Never cut** (v11 B.9 holds) adds: H\*_gate before its readers; every value of the absence flow and of `body_gap` where hosted; both `gap_grad` runs where the path family is in the set; the departure tests; `p3.ctx_rows` at every level.

## B.10 The configuration table (v12): every switch on the operator's open list, one row each, all levels, none labelled default or chosen

"No place" means that no entrant has a quantity the switch could act on. A placement is a fact about where a switch could act, never a realisation. **Sub-rows are labelled sub-rows of existing switches and are never new operator questions:**
- `write_depth` is a sub-row of erasing or overlaying.
- `drain_depth` and `drain_expectation` are scope sub-rows of `mourn.drains`.
- `nonarrival` is a sub-row of `omission.stings`.
- The absence flow is a sub-row of `own.time`'s second ground; `body_gap` (EL4) and EL5's "only fades" flag are its values in those entrants, not further sub-rows.
- `gap_grad` is a sub-row of `own.time`'s first ground (EL5's family only; run-level).
- `gap_rates` is an engineering arm inside "moves".
- `leak_only` is a value of the absence flow.

Section references inside the cells are v10's (EK6) unless marked v11, v12, v7 or v8. **New-field entries are EL2–EL6 as hosted in v8 (v8-15) and are [P-EMn] where their owners may restate them. This file decides none of these switches.**

| Switch | Levels (as recorded) | Map family, EH2–EH5 (as written) | EK2–EK5 hosted in v8 | EL2–EL6 hosted in v8 (v8-15) | Training |
|---|---|---|---|---|---|
| **The singular evening: `innovation_bound`** | off; learned; dilute at 8, 4, 2; `discount` at ℓ (labelled, not drawn) | ς or the clip (v9 §6.1); on hosted event rows the statistic uses the Bernoulli scale (v7-11) | coupling π and H_ℓ (H_ℓ after whitening, v8-3); events content; model of the other ρ_ℓ (**and the slot box at every level, "off" included: bite printed beside this row; EK4's fallback label: under `z_bound = tanh` every level, off included, is bounded on every write**); chain increment and h | EL2: levels in reading coordinates on his rows at `complete`. EL3: the written act passes v8's bounds. EL4: the rate cap r_b is a timescale bound at every level (labelled; bite logged). EL5: q_max on this row (∞ at off, ℓ elsewhere) and the monotone-first segment order so a moment is not damped by its own lived change at off [P-EM5]. EL6: the clip's bite at off printed beside this row, raised if it binds on > 0.1 % of steps [P-EM6]; the box τ labelled a state bound at every level | drawn, 0.2 each |
| **`keep_singular`** | unset; level {low, mid, high} × budget {small, mid, large}; criterion {common, own}; `keep.decay` {ages, exempt}; hold {off, on}; sub-rows per §3.3 | v9 §6.2 | coupling: hold, exempt not implemented, keep cells other than `ages` "not comparable"; events: ∅ never in the keep statistic; model of the other: hold, exempt not implemented; chain: implemented | EL2: the host's. EL3: the host's. EL4: no kept object. EL5: **not representable** (no store); the path family scores the singular evening on its dilute side and off only, never reported as the row's keep side; J-p1 hosts v8's keep rows. EL6: keep (n) only; hold not representable (labelled) | drawn |
| The keep criterion (a column of the singular evening) | common; own | v9 | per entrant (§2.4) | EL3: `own` on her rows is computed on y°, which depends on ϑ, so keep results are reported per ϑ level | ½ / ½ |
| `keep_vs_drain` | exempt; reaches | live only | events, chain held units; coupling, model of the other: no kept object | EL2, EL3: the host's; EL4, EL5, EL6: no kept object | live only |
| **Any permanence floor** | none; 1 per week; 1 per day; 1 per hour (half-life, one-month, one-year columns) | v9 §5.8; S's elastic rate floored (`uniform`, the row's own reading; v8-14) | §5; under `gap_carry = blind` on the real Δt (v8-13) | EL5: r_min in λ_c on the real Δt; EL6: per-unit decay toward W₀ floored on the real Δt (v8-13); EL4's ζ is not held content, not reached (labelled); EL2, EL3: the host's | joint row, 0.2 each |
| `keep_vs_floor` | exempt; reaches | v9 | coupling reaches only; model of the other not implemented | EL2, EL3: the host's; EL4: not reached; EL5, EL6: no kept object | drawn where both set |
| **The prior pull on means** | on; off (with floor none only) | `pull_means` | drawable in coupling, events, chain; model of the other on β only | EL5: π_pull's dissipation toward the rest point; EL6: pull off sets the per-unit rate to 0; EL4: not reached (labelled) | cell 1 of the joint row, 0.2 |
| **Erasing or overlaying** | erase; overlay; "keep an archive when absorbing" (named) | store records, `cause_birth` (hold is protection, not overlay) | coupling, events, model of the other erase only (labelled); chain by `write_depth` | EL2, EL3: the host's; EL4: not representable (ζ holds no content); EL5, EL6: erase only (labelled) | — |
| ↳ **`write_depth`** (labelled sub-row of erasing or overlaying; chain only) | top; all; learned | — | chain; meaning per `readout` (§6.2) | J-b2, J-ae, J-p2 inherit the chain's row | drawn ⅓ each, lifetime |
| **`cause_birth`** | learned; erase; overlay at A_rel (scored at 10⁻³, 1/16, ¼, 1); diagnostic cell beside, never a level | EH2, EH3 | no place in any new field | no place | 0.3 / 0.3 / 0.3 + 0.1 |
| **K4 and its readings** | D172; (i); (ii-a); (ii-b); (iii)-kept (narrower); (iii)-excluded (faithful on data); (iii) targets-only (not drawn); broader: rates, recall, codes, retention masked; `k4_evidence`; `k4_words_input = off`; `k4_write[words] = 0`; `k4_pretraining_scope` {lived; lived and population}; `k4_scope` {face; face + head; face + head + voice}; `k4_write` per group {0, ½, 1} at shares (0.4, 0.2, 0.4) | v9 §6.5 | coupling: which streams write the coupling, the inverse masked under strict readings; events: write copy for marks and ∅; model of the other: which reach the inverse write, index, heads; chain: gains, depth, h's input | EL2: his covered groups zeroed in v before R (write reading under (i); every use under (ii), (iii)). EL3: credits none of her acts; the ϑ correction uses ā^w from the write copy; under (iii)-excluded ϑ has no effect (labelled). EL4: his covered groups leave her body's intake at `k4_write`, labelled "broader than (i) on the rate part". EL5: η scales his increments, lived change and validity time. EL6: m with `k4_write` in the inner loss | K4 phase; bias run; **the K4 flip check (v11 B.6.2), on winners and on tie-breaks, chooses no reading** |
| K4's word clause | w-L; w-V (both met at factor 1); factor 0 the broader third reading | every entrant | every entrant | every entrant; EL2's `words_other = absent` carries the label "factor 0: the broader third reading", not a fourth Principle-3 row | — |
| **K4b** | as recorded (conditioning allowed; optimising and learning not); replaced by D172 | as `k4_write` at 0 with his groups still conditioning c | coupling: his channels in the regressor under (i) are conditioning | EL4: his seat's ζ¹ conditions only; θ_b never trained by his pass (`body_grad = self`); EL5: strict readings zero his covered groups in z while his frames still condition c | as `k4_write` |
| **ϑ_N** | realised; need-free; mix | no effect | no effect (EK2–EK5 generate no act of hers) | **EL3 (`acts = efference`): its first site, the write of her own rows (EL3's line (2)); her acts never read u.** Until a need-free twin exists the drawn levels are labelled **"ϑ_N, lived-state proxy: realised / lived-state-free / mix"** and nothing is reported against ϑ_N's own levels; with J-ae the twin at δ⁰ ≡ 0 gives the record's need-free argument [P-EM3]. CCS3's typing at every ϑ < 1 (ring, x block and x^cd read R(y°)) is the search's; `theta_scope` is an engineering label, not a sub-row. EL2, EL4–EL6: no effect | drawn per stream where EL3 is hosted, labelled "proxy on Seamless" (her seat is another person); settable live; no default; never adopted by loss |
| **`own.time`** (first ground: the clock) | `absence_clock` raw / warped / stopped; `.sensed` raw / clock; `gap_replay` {0, ¼, ½, 1} | Δt in every forget | Δt in every forget; stance per entrant in B.5.2 (v12) | EL5: κ_u(Δ) on the absence step is the only door for absence length; label "absence clock trained at raw only; warped and stopped are reached live without training" | raw; budget drawn |
| ↳ **absence flow** (labelled sub-row of `own.time`'s second ground) | **moves**; **only fades** | — (stance by construction, B.5.2 (v12)) | chain: moves = Rule A's `gap_rates` ∈ {context, static}, only fades = `leak_only` (same leak source) | EL4: rest ↦ moves, held ↦ only fades (`body_gap`), one draw per life with the chain under J-b2 and J-ae; EL5: only fades = Ω_c's skew part 0 on absence steps [P-EM5]; EL6: fades only; EL2, EL3: the host's | **drawn ½ / ½ per life; scored per cell; settable live; no default** |
| ↳ `gap_rates` (an engineering arm **inside "moves"**; chain only; not a level of `own.time`) | context; static | — | chain | — | Rule A between context and static at the raw clock, per floor level |
| ↳ **`gap_grad`** (labelled sub-row of `own.time`'s first ground; EL5's family only; v12) | through (what the clock reaches: the floor and transients); sg (what the clock reaches: the initialised slow spectrum) | — | — | EL5: the absence step's gradient into the clock generator kept or stopped [P-EM5] | **run-level: both trained to full runs, both checkpoints kept; settable live by checkpoint; no default; never drawn per life, never adopted by loss** |
| **`mourn.drains`** | `partner_drain` none / configured rate / full; scopes per entrant | §6.5 | §6.5 | EL2: his reading rows drained, R never. EL4: ζ⁰ never drained; ζ¹ carries to the next partner (placement fact). EL5, EL6: one joint state holds both people, so a drain reaches everything lived with him (labelled "mixed object") | not drawn |
| ↳ **`drain_depth`** (labelled scope sub-row; chain only) | all (neutral); top (narrower) | — | chain | J-b2, J-ae, J-p2 inherit | live only |
| ↳ `drain_expectation` (labelled scope sub-row; model of the other only) | yes (neutral); no (narrower) | — | EJ4 | — | live only |
| **`partner_maps`** | one; per partner | §6.3 | §6.3 | EL5: a host-side stash (4 KB); EL6: one W per dyad, per partner an input slot; EL4: no reset at a new partner (v6's rule) | by `iter.partner_changes` (§6.3) |
| **`omission.stings`** (results per K4 reading, never pooled over readings) | off / on; stance rows: missing at random; not missing at random (exponential tilt); compensator in the write; non-arrival entering written state / beliefs only / evidence only | **no row; written by construction through feature innovations (not separable)** | events: evidence and beliefs always; written state through `nonarrival` (§6.1); coupling, model of the other, chain: as the map family's wording | EL2: at `complete` the drawn row acts on a change in her rendering of him; results per `p3_form`, never pooled. EL4: his absence (presence bits) can move her body by learning; non-arrival not separable. EL5: writes by change, not prediction: standing alone only "off" is representable for feature channels ("not separable and not specifically written"). EL6: written by construction (not separable). EL3's `self_nonarrival` concerns her own command and stays outside this switch | `nonarrival` drawn |
| ↳ **`nonarrival`** (labelled sub-row of `omission.stings`; events only) | off; on with the present clock; on with the session clock (his mark only); her mark a reported arm | — | §6.1 | reported per `p3_form` under EL2 | ½ / ¼ / ¼ |
| **`ache.ages`** | urgency grows with how long a deficit lasts / does not | **no place** | **no place**; placement fact only: in the chain kept but unheld content ages on its kernel | **no place** (EL4's δ reads the present ζ and its forecast, never the deficit's history) | — |
| **`seek.forecast`** | off (the separable or interventional direct effect); on (the total effect) | **no place**; R1–R6 guarded | **no place**; R7–R10 and v11's routes guarded | **no place.** EL3 computes the direct-effect contrast D (E1) on validation only, read by nothing; it is a vector, not a score; the "on" form is not representable anywhere (placement fact). E2–E8, B1–B7, P-a–P-d, T1–T5, D12–D15 and R8-k guarded (B.7) | — |
| **L25, L27** | L25 as recorded / narrowed; L27 off / on | **no place**; handle rows at L27 | **no place**; EJ4's ⋄ sits near L27 (placement only) | **no place**; handle rows at L27 (B.7) | — |
| **`hostile.binds`** | off / on; scope clauses (his comfort relieving strain he caused; need his harm caused; raw or regret form) | **no place** | **no place** | **no place** | — |
| **`bond.any`** | off / on | **no place** | **no place** | **no place.** Placement fact (EL4): no variable is the bond; any of his channels may become an intake of any body variable by learning | — |
| **`detach`** | off / on; readings (his answers; his live share; his affection toward her) | **no place** | **no place. Three candidate placements recorded, none chosen:** the coupling's her → him block with its certainty (EJ2, near "his answers"); the earlier V8 design's placeholder (history; not code base v8); events none (the ∅ mark writes, never releases) | **no place** | — |
| **`letgo.operator`** (and `letgo.floor`) | off / on | **no place** | **no place** | **no place** | — |
| **`protest.valued`** | off / on | **no place** | **no place** | **no place** | — |
| **`attn.feeds`** | off / on | **no place** | **no place** | **no place.** Placement fact (EL4): his head channels enter MLP_b like every other channel; if a probe ever identified a social-need-like variable, an input mask on his head group into its intake is where this switch would act; not wired | — |
| **`disclose.valued`** | off / on | **no place** | **no place** | **no place** | — |
| **K9 / Q36** | as recorded | untouched | untouched | untouched | — |
| **`send_snippets`** | as recorded | untouched | untouched | untouched | — |
| **Habit exponents** (curiosity and need exponents; retention exponent ϑ_R) | each open, no value | **no place** (no act generator) | **no place** | **no place** | — |
| **Guests' templates** | as recorded | no enrolment; placement `partner_maps` | **no place**; placement only: in EJ4 a guest would get his own (z^•, z^⋄) | **no place** | — |
| `depth.zero_sum`, `depth.falls` | off / on each | **no place** | **no place** | **no place** | — |
| `hurt.avoid`, `repay.binds`, `words.return`, `favour.charge` | off / on each | **no place** | **no place** | **no place** | — |
| G.reference, G.clock, visible flush, holding-primes (built in or learned) | as recorded | **no place** | **no place** | **no place** | — |
| How strict the not-harm test should be | strict / lenient | **no place** | **no place** | **no place** | — |
| AB4's return window for a late gift | a fixed window / a coin-estimated discount | **no place** | **no place** | **no place** | — |
| The 2 % lever bar in the first months | per year / from the second quarter on | **no place** | **no place** | **no place** | — |
| The closing certainty (round AI) | as recorded | **no place** | **no place** | **no place** | — |
| A partner who looks but has stopped tracking her may feed her; recalling him slows the bond's leak; reliable care earns him more of her; a cold man who understands her feeds the bond | yes / no each | **no place** | **no place** | **no place** | — |
| IS-9's "world" (a recorded reading, not a switch) | its cells as recorded | **no place** | **no place** | **no place** | — |
| LOW-PAST | its two wordings | **no place** | **no place** | **no place** | — |
| Whether a first experiment is allowed (round AL) | the operator's | the 2026-12-21 decision names the home desktop; this harness is what would run | — | — | — |
| **The final training set** (a recorded decision point, not a switch; S0, Q16) | B.1's sets (v12), full or lean, with or without the store tier and any new field | priced, none chosen | priced, none chosen | priced, none chosen. **Context only:** if a Principle-3 strong-form row is booked, the record's scope makes `strong` (with W3) its faithful form; EL2's `complete` is broader; booking `complete` as the live arm would widen a decided Principle's scope, which is the operator's | — |

**Labels added in v11 to rows above:**
- **`nonarrival`, hosted "off":** "event rows unwritten (π ≡ 0 on his event group); the feature rows still write non-arrival by construction (not separable)". EK3's standalone label is printed beside it: "off writes nothing at the moment of non-arrival; the next change writes from a state that depends on the quiet span's length (elapsed time, not separable)".
- **`nonarrival` with K4:** results are reported per K4 reading, never pooled, because ∅^•'s jump is scaled by `k4_write`.
- **K4 on his event rows:** the minimum over his groups, labelled "broader than the drawn reading on mark rows whose convolution reads a covered group" (v7-11).
- **The singular evening on hosted event rows:** the Bernoulli scale √(p̂(1 − p̂)/N) (v7-11), so a level means the same with and without `events = channels`.
- **Any permanence floor:** under `gap_carry = blind`, the floor acts on the real Δt (v7-9). S's elastic rate is floored (v7-8). If a later ruling makes this a scope reading, it becomes a labelled scope sub-row with both values drawn.
- **`cause_birth`:** "no place in any new field". EK2's misplacement of this row is corrected to the table above.
- **`partner_maps`:** unchanged. Training is decided by `iter.partner_changes` (a count, not a choice).

**Labels added in v12 to rows above:**
- **The singular evening:** EK4's fallback label printed beside the row; EL5's q_max and EL6's clip bite printed beside it where those settings are hosted.
- **ϑ_N:** "lived-state proxy" until a need-free twin exists; "proxy on Seamless" on every draw; nothing reported against ϑ_N's own levels before J-ae [P-EM3].
- **`own.time`:** `gap_grad` (first ground) and the absence flow's values per entrant (second ground) are labelled sub-rows; neither is a new operator question; neither has a default.
- **`seek.forecast`:** E1 is labelled "direct-effect contrast on her state (the ingredient of off's score; nothing scores); computed; consumed by nothing"; "on" is not representable anywhere.
- **`omission.stings` with EL2:** results per `p3_form`, never pooled over rows.
- **The final training set:** the context note on `strong` and `complete` (B.8).

### B.10.1 Switches with no place in any setting (kept)

EH1 §8.1, verbatim: "**Switches with no place in any setting here:** `ache.ages` (beyond `keep.decay`), `detach`, `letgo.*`, `hostile.binds`, `protest.valued`, `bond.any`, L25, `omission.stings`, `attn.feeds`, `disclose.valued`, K4b beyond conditioning, K9/Q36, `send_snippets`, the habit exponents, guests' templates and the prior pull on means. They are listed so that nobody assumes they are wired."

**Updates since EH1, each taken from the record and none a choice made here (kept from EK1 §8.2):**
- the prior pull on means has a row (the joint (pull, floor) row);
- **L27** has no place, only handle rows;
- `omission.stings` has a drawn sub-row in the hosted events setting only (`nonarrival`, his event rows). Everywhere else a predicted movement that does not come is written as an ordinary innovation and is **not separable**.

**No place in v8 (EL2–EL6 hosted included):** `hostile.binds`, `bond.any`, `detach`, `letgo.operator` (and `letgo.floor`), L25, L27, `protest.valued`, `ache.ages` (beyond `keep.decay`), `omission.stings` (outside events), `attn.feeds`, `disclose.valued`, K4b beyond conditioning, K9/Q36, `send_snippets`, the habit exponents, guests' templates, and the further no-place rows in the table above. **`rows.no_place`** checks that none of them has a config entry, slot, flag or code path in any entrant in a set. `omission.stings`'s one hosted sub-row is whitelisted by name.

## B.11 Logs (decide nothing; v11 B.11 holds; added)

- Phase groups: which 0b group passed when, with the code hash, per field.
- H\*_gate's hash in every gate-scale reader; each full run's head source.
- The coupling: the share of steps with J > 1; cond(C_λ) quantiles; the whitened innovation's share capped by H_ℓ.
- `voltd.floor_bite` per slot of the key; the share of slots below n_min.
- `p3.ctx_rows` maximum finite difference per input, per level; s_val-dec on his targets and on hers.
- `num.no_tf32` at start-up; the measured reserved ratio per run type with the allocator setting.
- Hosted: the act head's free-running self-likelihood per `ring_src` and the closed-loop drift per ϑ level (acts); per-variable time constants, satiated share, the gate cap's bite (body); the s-bucket shares and the gap sub-steps' share of the gradient norm per `gap_grad` run (path); the effective inner step, the clip bind share and `ttt.jac_norm` (ttt) [P-EMn].
- The cut log: for every candidate move, the operator rows that would lose their only trained form.

## B.12 Every objection the EL critics made against EL1, with the repair and where it sits

### B.12.1 Against EL1's code base (v7)

| # | Critic | Objection | Repair in v8 | Where |
|---|---|---|---|---|
| 1 | **CCEL1 EL1-S1 (serious)** | The calibration-unit floor biases rows whose miscalibration differs by regime of the key (E[Z²] 0.79 / 0.44 / 0.24 on the calibrated regime at 4 : 1, 8 : 1, 16 : 1) | The ratio keyed by slot, c̄_r(k), read through the present key, with a fallback below n_min; identity 23‴; `voltd.floor_mixed_miscal`, `voltd.floor_fallback`, bite per slot; reproduced 2.00 / 1.00 privately | v8-7; §A 2.4 helper; §A 2.5 |
| 2 | CCEL1 EL1-m1 | The whitening is stated imprecisely (chained rank-1 steps need whitened rows); C can be near-singular; H_ℓ before whitening does not bound what is written | C_λ = 0.9C + 0.1I, Cholesky-whitened rows, (1·k) and (2·k) at unit precision on them, H_ℓ after whitening; `coupling.overlap_whiten` (dense reference, J ∈ {2, 4}, identical windows); **the condition bound corrected to 9J + 1 (37 at J = 4)** | v8-3; identity 30″ |
| 3 | CCEL1 EL1-m2 | Two Functions each "saving packed Σ" save one tensor only if they share storage | `coupling.saved_bytes` asserts one data pointer for Σ_{t−1} across `CovPrep` and `CovDown` | v8-3; §A 2.5 |
| 4 | CCEL1 EL1-m3 | One R, two prices (1.5 in EL1, 0.6 in EL2) | One price, EL1's 1.0–2.0 (1.5), booked once per programme; EL2's lean reprinted without it (18.5) | v8-8; B.1; B.2 |
| 5 | **CCEL1 EL1-m4; CCEL2 §1.1 item 7; CCEL3 §2.1 (serious)** | v7's strong form misses the route from his stored raw rows through Π into D_θ for her targets (EL2 §4.2); EL2's W3 misses C's summaries (EL2-S1) | W3 hosted as one function for every reader of r and Π (decoder, act head, body read, `ttt` read, coupling, events): his blocks of Π zeroed; P_m and **all 14** summaries from her rows only (one rule, the stricter); `p3.ctx_rows` at every singular-evening, keep and floor level and both K4 phases, map not held fixed; `p3.act_rows`; gate prerequisites | v8-6; B.4; B.8 |
| 6 | CCEL2 §1.1 item 4 | `host.ek3` "bit for bit against EK3" fails by construction out of band (v7's clamp differs) | `ev_clamp` flag: bit for bit at `leaky_ek3` and in band at v8's value; `host.ev_score_finite` as the departure test; label | v8-5 |
| 7 | CCEL2 §1.1 item 10 | `coupling.ek2` fails whenever J > 1 with overlapping windows | `overlap` ∈ {identity, schedule}; `coupling.ek2` at `identity`; `schedule` labelled "exact to the white-noise overlap model" | v8-3; v8-5 |
| 8 | **CCEL2 §1.1 repair 1** | Read literally, nothing trains until every field's tests pass: the hardest code sits on the critical path of the easiest run | Phase 0a (blocks C/slot) and 0b (per field, before its gate); `harness.phase_groups`; freeze staged with it | v8-1; B.3 steps 1–6, 11 |
| 9 | **CCEL2 §1.1 repair 2** | H\* is the output of a full run scheduled after its readers; in sets with events gated only no head exists | H\*_gate (EK3's recipe at gate scale, 0.5–1.0), fitted after 0b's events group, used by every gate-scale reader; a full events run's H\* replaces it in full runs and moves ahead of them | v8-2; B.3 steps 8, 12.7; B.2 |
| 10 | **CCEL2 §1.1 repair 3** | The overlap correlation sits only in the certainty; the mean's gain must change too, in whitened form | Whitening once per (stream, bin, group) before both (1·k) and (2·k); the adjoint through the fixed whitening | v8-3; identity 30″ |
| 11 | CCEL2 §1.1 repair 4 | The table counts R twice in four of six sets | R once; K2-lean without R; corrected figures (CCEK1/CCEK2 190.1 with H\*_gate; 189.3 without) | v8-8; B.1; B.2 |
| 12 | CCEL2 §1.1 repair 5 | TF32 and the allocator setting are unstated | TF32 off on every fp32 path (H\*'s convolution included); `expandable_segments`; `num.no_tf32`, `mem.alloc_conf` | v8-4 |
| 13 | CCEL2 §1.1 item 6 | R's pre-fit price and memory differ across files | One price; one measured memory figure (`R.memory`) quoted everywhere | v8-8 |
| 14 | CCEL2 §1.2 (note) | The J × J cross-leverage is needed outside `CovPrep` | Computed outside from X̃ and U (whitened), so no unpacked Σ escapes | v8-3 |
| 15 | CCEL2 §1.3 | EL3 (+0.4–1.2 GiB) and EL2's `complete` (+0.25–0.55) cross A0's display trigger | Rows for A0 + either, at B = 48 by the trigger; every hosted row priced | §A 3.3 |
| 16 | CCEL2 §1.4 | The table lacks EL2's join lean and the EL lean sets; the registry lacks EL2's rows | EL2 lean and every EL lean set in B.2 and the adders; D12–D15 and R8-k opened | B.1; B.2; B.7 |
| 17 | CCEL3 §2.1 m3 | The singular-evening row omits EK4's fallback label | Printed beside the row: under `z_bound = tanh` every level, off included, is bounded on every write | B.10 |
| 18 | CCEL3 ruling 15 (on v7-8) | Is S's floor scope a scope reading of the permanence row? | Ruled no: `uniform` is the row's own reading; `plastic` a narrower test path; the open item closed | v8-14 |

### B.12.2 Against EL1's harness (v11)

| # | Critic | Objection | Repair in v12 | Where |
|---|---|---|---|---|
| 1 | **CCEL3 §2.1 (serious)**; CCEL2 | B.1's "strong form in the first wave" rows overstate the strong form while the decoder route is open | W3 hosted (B.12.1 #5); the rows read "strong (W3 hosted)" | B.1; B.8 |
| 2 | CCEL3 §2.1 m1 | ϑ_N's row is stale ("EJ4's G the first possible site") | EL3's site named; levels relabelled "lived-state proxy"; CCS3's typing the search's; `theta_scope` an engineering label; J-ae for the need-free twin [P-EM3] | v8-11; B.10 |
| 3 | CCEL3 §2.1 m2 | `self_nonarrival` has two meanings across files | One run-level arm with `self_nonarrival_src` ∈ {forecast, efference}, both outside every switch | v8-10 |
| 4 | CCEL3 §2.1 m4 | The cut rule can remove the only entrant where the absence flow is settable | Step 10's log names every row a move would leave untrained; the operator's own order replaces the critics' counts | v8-9; B.9 |
| 5 | CCEL3 §2.1 m5 | The clock row trains `absence_clock` at raw only, which matters more under EL5 | Label beside EL5's family results and in the `own.time` row | B.5.3; B.10 |
| 6 | CCEL3 §2.1 m6; ruling 9 | New-field rows owed: ϑ_N's site, `body_gap`, `gap_grad`, routes E1–E8, B1–B7, P-a–P-d, T1–T5, D12–D15, R8-k | All booked: ϑ_N row; `body_gap` as the absence flow's body values with one draw per life; `gap_grad` a run-level sub-row of the first ground; every route row with its guard; E1's own label and `guard.el3_direct_unread` | v8-11, v8-12; B.5; B.7; B.10 |
| 7 | CCEL3 ruling 1 (EL2's question, hosted here) | Which Principle-3 form is the live arm | Stated as the record has it: `strong` with W3; `complete` booked beside, labelled broader; making it live is the operator's (context note at the final training set) | B.8; B.10 |
| 8 | CCEL3 EM1 slot; ruling 16 | The floor rule for every new family | One rule: the real Δt under blind, in every family; EL4's ζ not reached (labelled) | v8-13 |
| 9 | CCEL2 §1.1 repair 2, §1.4 | The run order contradicts itself on H\*'s source | B.3 steps 8, 9, 12.7 | B.3 |
| 10 | CCEL2 §1.4; CCEL1 EM1 slot | The table must add the EL critics' sets, R once, both columns, none ranked | Eight sets side by side with a second table of what each trains; two pairs identified as the same blocks | B.1 |
| 11 | CCEL2 §5 (run order on the card) | The first full run should start while 0b's code is written and tested | Freeze 1 before C/slot; 0b in the card's slots between runs; freeze 2 per field | B.3 |
| 12 | CCEL2 EL2 obj. 1–2; CCEL1 EL2-m2 (hosted) | R†'s variance cancels in bf16; q̂'s fallback; per-module Jacobians | Centred variance in fp32; `decode.var_nonneg` in the training precision; `q_norm` by the alive rule; J_k where EM2 adopts them [P-EM2] | v8-15 H2 |
| 13 | CCEL2 EL2 layout (hosted) | `complete` is ragged against v7's rectangular rows | His rows padded to 65 (17 dead rows), live-row mask in `rows.layout` | v8-15 H2; §A 1 |
| 14 | CCEL3 EL3 serious 1; CCEL2 EL3 obj. 1, 3 (hosted) | Her act reads his raw stored values at strong; exposure bias through v7; unfloored log-variances | Act head reads r through W3 (`p3.act_rows`); closed-loop drift evaluation and the context-level scheduled-sampling arm; softplus floors [P-EM3] | v8-6; v8-15 H3 |
| 15 | CCEL2 EL4 obj. 1–4 (hosted) | Sigmoid rates freeze slow timescales; unbounded gate; ζ's initial value; gap and invalid frames share an input | Log-space rates; gate cap 16 with the variance floor after it; ζ at the rest balance; the gap bit [P-EM4] | v8-15 H4 |
| 16 | CCEL2 EL5 obj. 1–4; CCEL1 EL5-S1; CCEL3 EL5 serious 1–2 (hosted) | Fixed squaring; the gap gradient grows with κ; LayerNorm erases uniform fading; "off" self-damps; `gap_grad` drawn per life | s from ‖G‖₁ in buckets; per-sub-step clip; the norm of z fed to the read; monotone-first order and q_max on the row; `gap_grad` run-level [P-EM5] | v8-12; v8-15 H5 |
| 17 | CCEL2 EL6 obj. 1–3; CCEL1 EL6-S1; CCEL3 EL6 m1–m3 (hosted) | The inner step cannot move at initialisation; normaliser display and code disagree; shared hidden layer lets his raw futures change her recall; η̄ reads the present context; floor under blind | Blockwise normalisation with a power iteration, the clip on the normalised step, live writers only, `ttt_split = person`, η̄ from c_{t−1}, v8's floor rule [P-EM6] | v8-13; v8-15 H6 |

## B.13 What this file decides, and what it does not

**Decided here (engineering and interface only):**
- the staged phase 0 and the staged freeze;
- H\*_gate and the run order around it;
- the coupling's whitening, its shrinkage, the cap after whitening, and the `overlap` flag;
- TF32 off and the allocator setting;
- the departure-test rule and its flags;
- W3 as one function for every reader, with one summaries rule (her rows only, all 14);
- the slot-keyed calibration ratio and its fallback;
- one R price; the cut log and step 10's counts;
- one source label for `self_nonarrival`;
- the floor rule in every family; S's floor scope closed as ruled;
- the hosted interface slots for EM2–EM6 and their tests;
- the run order, the cut trigger and order, the registry rows.

**Not decided (none is chosen, none has a default, none is ranked):**
- every operator switch in B.10: the singular evening and `keep_singular`, any permanence floor, the prior pull on means, erasing or overlaying, `cause_birth`, K4 and its readings, K4b, ϑ_N, `own.time` (its clock, `gap_grad`, and the absence flow including `body_gap` and `leak_only`), `mourn.drains`, `partner_maps`, `omission.stings`, `seek.forecast`, L25/L27, `hostile.binds`, `bond.any`, `detach`, `letgo.operator`, `protest.valued`, `ache.ages`, `attn.feeds`, `disclose.valued`, K9/Q36, `send_snippets`, the habit exponents, guests' templates;
- every sub-row (`write_depth`, `drain_depth`, `drain_expectation`, `nonarrival`, the absence flow, `gap_grad`);
- whether `complete` is ever the live Principle-3 arm (the operator's scope);
- the final training set (B.1 prices eight sets and ranks none);
- whether a first run happens at all.

**Open (named, not settled here):**
- **Every [P-EMn] item:** the exact lines, counts, values, prices and memory of EM2–EM6's hosted settings; J-ae's display, count and twin (EM3); EL5's "only fades" flag and `gap_grad`'s names (EM5); `ttt_split`'s width and EL6 × `complete` (EM6); EL2's per-module Jacobians and the strong row's price printout (EM2). v8's interface slots and tests exist for each; the owners' figures replace the EL figures quoted here.
- κ̂ per run type, the real reserved ratio with the allocator setting, and R's memory: measured only in phase 0a/0b.
- Whether the fused coupling kernel is built (κ̂_coupling > 2.0), and whether `writers = each` is powered at all (the J > 1 share).
- Whether the slot-keyed ratio's fallback constant n_min bites (logged per slot).

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
