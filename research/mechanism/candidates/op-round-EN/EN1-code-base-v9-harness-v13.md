# EN1: code base v9 and harness v13, in one file

Designer EN1, round EN, 2026-12-22. Slot: row EN1 of op-round-EN/00-brief.md. **Code base v9** (§A, under the three-equation rule) and **harness v13** (§B, exempt from the count). v9 is EM1's v8 with every objection the three EM critics (CCEM1 mathematics, CCEM2 trainability on the home card, CCEM3 goal and principles) made against EM1 repaired, with every v8.1 interface item CCEM2 lists reconciled, and with the settings of EM2–EM6 hosted behind its interface at the owners' EM figures. v13 is EM1's v12 with every EM-critic objection to the harness repaired, re-priced on the EM files, and bound to v9. **Every section of EM1 not amended here holds verbatim** (and through it EL1, EK1 and earlier, as EM1 states). "v8-n" and "v12 B.n" point into EM1.

EN2–EN6 are written in parallel with this file, each deepening one EM file. Where v9 hosts one of their settings and cannot know its EN line, value or price, the item is marked **[P-ENn] pending**: the interface slot, flag and test exist in v9, the EM owner's filed figure (and the EM critics' recount) is quoted, and the EN owner's figure replaces it. No item of v9 waits on an EN file to be codable.

Private files (not evidence): /tmp/claude-0/EN1/len.py (CCEH1's script as EM1 copied it, unchanged), eqs_em1.md (EM1's display blocks), sets.py (the table's arithmetic), floor.py (the floor columns and the memory rescaling).

## Count and length, first

- **Count: three display lines (three assignments) in every supported setting, write form and flag; two in the chain primary.** Twelve settings are displayed, as in v6–v8. **Convention:** CCEB1's, as kept by CCEC1–CCEM1: one rule on a stacked state counts once; a recurrence or a state-changing selection is an equation; ring buffers, running normalisers, no-gradient decayed ratios and stated MLPs are primitives; a closed form fixed entirely by a displayed line counts inside the line that uses it (CCEL1 R1); R, which is not a listed primitive, is counted **once per setting**, inside a line that reads it (CCEM1 R2). Tokens are counted with CCEH1's len.py.
- **Longer or shorter than EM1 (the parent): neither. The code-base part is identical in length: 2,963 tokens over 28 display blocks, against EM1's 2,963 over 28 (0 tokens, 0.0 %).** I re-ran the script over EM1's blocks and over the blocks of this file: 28 blocks, 2,963 tokens each, and the blocks are copied byte for byte (a private count, not evidence). **No setting gains a line, and v9 adds no primitive.**
- **Why nothing moves in the display.** Every v9 repair is a where-list item, a restated primitive's meaning, an engineering flag, a harness statistic or a test:
  - W3′ per target (v9-1) is a pair of constant masks on line (3)'s Π input, evaluated once per target person inside the existing D_θ(VIB(Π[…])), plus a change in which channels the harness's keep flag reads. EM2 counted the same: `strong` 485, identical to EK4's join and to (3·i);
  - the shrinkage blend of the slot ratio (v9-12) changes what c̄ means inside Z in (2·tA), not a token;
  - masked LayerNorm (v9-4), the fresh scheduled-sampling draw, the body's birth reset, the path's scale start, the memory's shrink rule and every interface name are engineering or hosted owners' items.
- **Hosted settings are counted by their owners and are not displayed here**, as in v7 and v8. Their EM figures, with the EM critics' recounts and the repaired counts the critics gave, are in v9-15. **Each is [P-ENn]:** the EN owner's count replaces it; v9's own count does not change.
- **In short:** three equations per setting; the code base is the same length as EM1's; everything that changed sits behind the lines.

---

# §A. Code base v9 (under the rule: at most three equations per setting)

The displays below are v8's (and v7's), verbatim. v9 changes no displayed symbol; the where-list (v9-1 to v9-16) says what changes behind them. Labels inside the displays such as "changed in v7" are kept as history.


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

**Hosted behind the interface, counted by their owners:** as in v8 (chain × td; `regressor ∈ {projection, inverse, marks}`; J-a; J-d; the five settings of EM2–EM6), now at the EM owners' figures with the EN owners' to replace them (v9-15). **Refused, as in v8,** every form that would need four assignments: J-b3 (the body inside S or C), EM4's deficit as `ttt`'s query, the path state as an input to v8's context, J-p2 with momentum and the body, the body inside `ttt` or the standalone path. This round adds no refusal and no join of its own; the joins the EM critics wrote (J-ae′, J-ta, J-tp, J-p2, J-ae on lived time) are hosted slots, counted by their owners (v9-15).

### The where-list: what v9 changes (v8-1 to v8-16 hold unless amended here)

Order: first what the first home run needs (v9-3), then Principle 3 (v9-1, v9-2, v9-4), then memory (v9-5), then the hosted fields (v9-6 to v9-10), then the operator-facing rules (v9-11, v9-14), then numerics and labels (v9-12, v9-13), then the hosted table and identities (v9-15, v9-16).

**v9-1. W3′ per target, hosted as one function in every strong form; r10 closed** (CCEM1 EM1-S1 serious; CCEM3 §2.1 serious and rulings 2–3; CCEM2 interface item 1; CCEM1 EM6-S1). v8's `pi_mask` zeroed his blocks of Π for every target (EM2's `shared_masked`, which over-closes his own forecast's decoder correction) and left the harness's common keep statistic pooling both persons' raw surprise into her rows' confirmation count (route r10). v9 replaces it with **EM2's W3′ in full, as one function `p3.mask_him`**, called by every reader of r, Π and the keep flag, under `p3_form ∈ {strong, complete}`:
- **(a) Summaries:** P_m and all 14 row-group summaries from her rows only (v8-6's rule, kept).
- **(b) Per-target decoder code, `dec_code = per_target`:** one Π and one VIB evaluated at two constant masks: code° = VIB(Π[·] with his blocks of o, ϱ and M_t q zeroed) serves **her targets and every exported reader of r** (act head, body read, `ttt` read, path read, coupling's D_θ, events, probes); code• = VIB(Π[·] unmasked) serves **his targets only** and is private to the decoder (`dec.code_him_private`, route D16). At `weak` and `complete` code° = code• by construction. v8's form stays reachable as the gate diagnostic `dec_code = shared_masked`, so the over-closure is priced, never adopted.
- **(c) The keep statistic, `keep_ch`** (EM2 I9, with CCEM3's ruling 3): the harness's `keep_flag(…, keep_ch)` reads
  - `all` under `weak` (v8's z̄² over both persons' QC-clean channels);
  - **`hers_R` under `strong` and `complete`**: z̄² over her QC-clean channels **plus his surprise in her body's coordinates**. At `complete` that is the standardised innovation of his reading rows (already in reading space). At `strong` it is the standardised distance between R's reading of his recorded frame at t + 0.1 s and R's reading of the forecast of him at 0.1 s, computed under `no_grad` inside `keep_flag` only. This is route **D19**, guarded and labelled "encodes no act path; broader than off": R is evaluated at a forecast of him, never at a frame of hers;
  - `hers` (EM2's filed form), a labelled value **"broader than Principle 3: his surprise leaves the common criterion"**, reported beside `hers_R` at gate scale, never the only form under the live arm.
- **A finding of this file (for EN2 to settle; [P-EN2]).** The forecast of him inside D19 has two forms. With **code•** it carries his raw stored futures into her keep flag through his own forecast, which is "further" than the record's scope (his raw stored futures may be read back as his own forecast, and no further), and `p3.her_state` would fail there. With **code°** (his targets decoded from the masked code) her keep flag depends on his frames only through R. v9 hosts `keep_fc ∈ {code_her, code_his}`, bundles `code_her` into `hers_R` (the form that passes the defining test), and keeps `code_his` as a gate diagnostic labelled "his stored raw futures reach her keep flag through his forecast; fails `p3.her_state`". At `complete` the two coincide.
- **(d) The defining test, `p3.her_state`** (EM2's; v8's `p3.ctx_rows` becomes an alias): finite differences in his body channels, the map **not** held fixed, of her rows' (M, Λ) after a lived window, every input of x, κ̄, the key and the heads, code°, her targets' (μ, σ²), the keep flag, hold, trackers and normalisers, and **every exported reader** (act head, body ζ⁰ and δ⁰ reads, `ttt`'s W^∘ and its step weight ω under keep (n), the path's z and c). All are zero except through R. At `complete` the same plus his rows and code•.
  - **Where it runs:** every singular-evening level (off, learned, dilute 8 / 4 / 2) × every keep level × criterion (common, own) × hold × every floor level × both `k4_phase` values. **As an iteration test** a pairwise covering design over these factors (≈ 40–60 cells, CCEM2 §2) runs on every code change; **the full grid** (≈ 800 cells, synthetic tensors, ≈ 0.2 home hour) runs once per code hash before each Principle-3 field's freeze 2, and whenever a covering cell fails. A strong row whose full grid has not passed on the frozen hash is "not implemented", never "worse".
  - `p3.act_rows` (EM3's act output), `p3.ttt_split_isolated` (now at every keep level × criterion × hold, CCEM1 EM6-S1), `guard.body_p3` and `p3.path_strong` are the same test restricted to one reader; each is a prerequisite of its own field's strong gate.
- **Identity 34′ (per target), restated** in v9-16.
- **The price in two parts** (v8-6) now prints a non-zero s_val-dec on his targets, because code• keeps his decoder correction: strong's price against weak is no longer inflated by construction (CCEM3 §2.1).

**v9-2. One name per function; every other name an alias** (CCEM2 items 2, 6, 7, 8, 13). The harness registers one canonical name and lists the others as read-only aliases (`names.aliases` asserts each alias resolves to the canonical object and that no code path defines a second implementation):

| Canonical (v9) | Aliases (files that used them) | Note |
|---|---|---|
| `p3.mask_him` | `p3.ctx_rows_hers` (EM1), `w3` (EM3), `p3.mask_him` (EM2) | W3′, v9-1 |
| `p3.her_state` | `p3.ctx_rows` (EM1, EL2) | the defining test |
| `keep_ch` | `keep_stat_rows` (EM2 W3′(c)) | v9-1 (c) |
| `own_typing` ∈ {typed, write_only} | `theta_scope` (EM1, EL3) | engineering; `write_only` a test path labelled "narrower: lived-state part carried forward" (EM3 §5.3) |
| `read_at(st, at ∈ {prior, delta0_zero, w0})` | `read_at_prior` (EM1); `read_at(prior | delta0_zero)` (EM3) | one function of the read line at another argument, no gradient; `w0` is J-ta's twin (EM6's W₀) [P-EN3] |
| `p3_form` bundle | `body_input` (EM1 H4; EM4 withdrew it into the bundle) | `body_input` is a read-only alias of the bundle's body value |
| `u.absence_flow` (the u slot) | "the chain's code slot" (EM1), "`gap_rates` slot" (EM4 I-6, EM5 I6) | `gap_rates` stays the Rule A engineering arm **inside** "moves", never the slot's name |
| `gap_grad ∈ {through, stopped}` | `{through, sg}` (EM1) | EM5's names |
| `ttt.step_alive` | `ttt.alive_step` (EM1) | EM6's name |
| `step_norm = gn_line` | "power iteration with a clip relative to ‖W₀‖" (EM1 H6) | EM6 §10 as written; `block_bound` kept as EM6's alternative arm |

**v9-3. `nest.el1` split, so phase 0a depends on 0a code only** (CCEM2 §1 repair). v8's `nest.el1` set `overlap = schedule_v7` and `p3_pi = v7`, which touch coupling and Principle-3 code that v8 puts in 0b, so 0a could fail on 0b code and block C/slot. v9 splits it, and adds the same split for v8:
- **`nest.el1_0a`** (phase 0a): S, C, C/slot, A0 and the GRU paths at `floor_key = row`, `floor_blend = step`, `phase0 = monolithic`, TF32 at the library default: v7 bit for bit on those paths only.
- **`nest.el1_overlap`** (phase 0b, coupling group): `overlap = schedule_v7` against v7's coupling.
- **`nest.el1_p3`** (phase 0b, Principle-3 group): `p3_pi = v7` against v7's strong form.
- **`nest.em1_0a`, `nest.em1_overlap`, `nest.em1_p3`**: the same three tests against v8 (`floor_blend = step`, `dec_code = shared_masked`, `keep_ch = all`, `norm_mask = full`).
- **Phase 0a's list** is v8-1's with `nest.el1` replaced by `nest.el1_0a` and `nest.em1_0a`, plus `norm.masked_ln` (v9-4) and `names.aliases` (v9-2). Nothing in 0a imports `second/coupling.py`, `p3/`, `act/`, `body/`, `second/path.py` or `second/ttt.py` (`harness.phase_imports`, a static import check).

**v9-4. One LayerNorm rule under any mask** (CCEM2 item 3). EM3 normalised over unmasked entries; v8 used LN over the full width with zeros in masked places, so the zeros moved the mean and variance. **v9: masked LN (`mLN`)**: mean and variance over the live entries of the vector only; masked entries output 0 and have zero Jacobian. Full-width LN is the case of an empty mask. It applies wherever a mask meets an LN: `build_x`'s LN before the heads (her-rows-only summaries leave his summary slots at 0 under strong), the act head's input r̆, the body's MLP_b input under J-ae′, and `ttt`'s key normaliser. Tests: `norm.masked_ln` (equals `LN` bit for bit at an empty mask; masked entries' Jacobian 0; invariance to the value written into masked places) and `nest.em1_0a` at `norm_mask = full`. **Consequence stated:** because strong and complete share every tensor shape (EM2's padding), masked LN keeps them comparable as the same trainable objects; the dead rows (17 per bin) are always masked.

**v9-5. Memory: the 1.8 GiB rule for every hosted pair** (CCEM2 §7; items 5 and 10). Three rows failed or sat at the trigger in v8; v9 names, per pair, the condition under which it keeps ≥ 1.8 GiB reserved headroom with a display (or ≥ 2.0 headless), in §A 3.3's table:
- **A0 + `complete`:** headless at B = 48 (≈ 2.4 GiB). Named headless rather than a smaller batch because it keeps A0's own B = 48, so its runs stay paired with A0's by stream and seed. Fallback, labelled "batch differs from A0's; paired by seed only": B = 40 with a display (≈ 4.4 GiB, estimate).
- **A0 + `acts = efference`: dropped.** EM3 refuses A0 as a host for acts; the row is removed (`host.acts_refuses_a0`: the configuration raises). If a later file books it, the named condition is headless at B = 40 (≈ 4.9 GiB).
- **C with `key = inverse` + acts, store on:** the gate runs store off at B = 64 (≥ 5.1 GiB, as EM3 and CCEM2 asked); a full run with the store on runs at B = 48 with a display (≈ 5.9 GiB). The same at `complete` (≈ 5.4 at B = 48).
- **Generated frames never reach the body** (CCEM2 item 10): with a body present, `own_src ∈ {sched_ctx, sched_all}` replaces her recorded frame in the reading, the ring, x's her block and x^cd only; ζ⁰ always reads her sensed frame (on Seamless the recorded person in her seat). EM4's B9 (`guard.body_window_realised`) is a hard test in every AE and J-ae′ configuration.

**v9-6. EM3 hosted (her acts; J-ae and J-ae′)** (CCEM2 items 5, 6, 9, 10; CCEM3 §2.1 m2 and §2.3; CCEM1 EM3-S1, S2, m1–m3, all as interface items; [P-EN3] for EN3's figures).
- **The sampler:** scheduled-sampling frames use a **fresh draw** ε′ ~ 𝒩(0, I) truncated at ±ε_max: a_gen = Σ_k q̂_k G_k(ẑ + e^{ŝ/2} ε′). The implied draw ε = sg((z^R − ẑ) ⊘ e^{ŝ/2}) is used **only** for the typing of y°, e° and ā° (act and twin at one draw), and is **clamped** to ±ε_max in training as live; its clamped share and first two moments are logged (`em3.eps_moments`: mean near 0, variance near 1 after warm-up). `guard.em3_draw` gains "the scheduled-sampling frame never uses the implied draw". Flag `ss_draw ∈ {fresh, implied}`: `implied` is EM3's filed form (bit-for-bit test path), `fresh` v9's (departure test `em3.ss_fresh`).
- **`twin_draw ∈ {common, independent}`:** `common` is the comonotone (shared-noise) counterfactual, labelled "need share under the comonotone counterfactual; a choice of the search, not identified by data" (CCEM1 EM3-m1); `independent` is a gate-scale test path, reported, never adopted.
- **ϑ_N's slot rule** (CCEM3 serious on EM3, ruling 4): ϑ_N's u slot (`need_acts_stored`) is read **only where `twin = need_free`** (J-ae, J-ae′). Under H (`twin = prior_map`) the act-minus-twin share is read from an engineering code **`lived_share`**: drawn at gate and stage-B scale as a labelled proxy, never settable live, never reported against ϑ_N; on an H host live, ϑ_N has "no site" (placement fact) and `lived_share = 1`. `rows.u` asserts that ϑ_N's slot has no reader unless `twin = need_free`.
- **J-ae′ (CCEM1's join, three lines, 844 tokens):** the AE body line is EM4's, seat-symmetric (v9-7), and **his body's partner slot reads her typed reading e°** (o^{∘→•} = e°), while her own ζ⁰ keeps her sensed reading. Flag `partner_typing ∈ {typed, sensed}`: `sensed` is EM3's filed AE (test path; if the record prefers it, the placement sentence "her need-driven acts reach δ¹ at every ϑ" prints beside ϑ_N). The gate is EM4's bounded gate with v8's variance floor after it.
- **`body_own ∈ {sensed, typed}`:** `typed` (ζ⁰ fed y°) is a gate-scale diagnostic only, reported beside, never a ϑ sub-row (CCEM3 §2.3 m1, ruling 5).
- **Rule A list:** `own_src ∈ {recorded, sched_ctx, sched_all}` and `ring_src ∈ {reading, emitted}` at gate scale, judged on held-out free-running self-likelihood with v8's L_pred within tolerance (CCEM2 item 6). Under `sched_all` the label "what training writes as hers is partly her generated act, typed by ϑ" prints beside ϑ's results, and stage-B results are per `own_src`, never pooled (CCEM3 §2.3 m4).
- **AE wording:** "the body relaxes over a gap under 'moves'; held under 'only fades' (one draw per life with the chain)" (CCEM3 §2.3 m2).

**v9-7. EM4 hosted (body variables; J-b1, J-b2)** (CCEM2 items 7, 9; EM4 objections; CCEM3 §2.1 m4; CCEM1 EM4-S1, m1–m3 as interface items; [P-EN4]).
- **One body map for both seats** (CCEM1 EM4-S1): flag `body_map ∈ {rdr, reading}`: `rdr` applies R†∘R to both seats' frames (ĝ^p = (m^p ⊙ Σ_k q̃^p_k G_k(ẑ^p), m^p); EM4's J-b2 at 624 tokens), `reading` feeds the 48-wide reading on both seats (590). Under `weak` both seats read raw. EM4's filed seat-asymmetric ĝ (her raw, his R†∘R under strong) is the test path `body_map = asym`, labelled "his seat runs the shared law on swapped input types"; it is never a hosted value. Which of `rdr` and `reading` is the body's form is EN4's [P-EN4]; both are hosted with equal state.
- **Birth reset** (CCEM2 EM4 defect 1): the body's `lin_scan` carry and the 300-s window buffer are multiplied by 0 at a life's birth inside a window or chunk (`init_state` resets them with v8's state). Test `body.reset_birth` (a birth placed mid-chunk and mid-window: nothing of the previous life reaches ζ or its gradient). The carried ζ⁰'s staleness (chunks since its last refresh) is logged.
- **The clock reaches the body** (CCEM3 §2.1 m4, ruling 8): under "moves", the body's step over an absence uses Δt^b = κ_u(Δ), `own.time`'s `absence_clock` value (raw / warped / stopped), as every other family's forget does; under "only fades" ζ is held. `cfg.body_dt` reads it; test `body.clock_row` (stopped + moves ≡ held, bit for bit).
- **Logs owed** (CCEM1 EM4-m2, m3): k̂·L_b beside each variable's gradient share, with the label "slower than the training horizon: rate set by initialisation and r_lo" where k̂L_b < 0.05; the drift of ξ − ζ* on variables satiated on > 99 % of frames. `rates_read_state`'s two facts ("one Δt step = two Δt/2 steps"; "a gap step is exact over any length") are labelled "primary only", and that arm is tested against an fp64 ODE solve up to one-day gaps (error printed).
- **Chain m = 8 with the body:** not offered (EM4); if booked, B = 40 with a display (v9-5 table).

**v9-8. EM5 hosted (time as a path; J-p1, J-p2)** (CCEM2 items 11–12 and EM5 objections 1–3; CCEM1 EM5-S1, m1–m3; CCEM3 §2.5; [P-EN5]).
- **EM5's forms replace EM1's H5 descriptions:** the read is z ⊘ ŝ_{t−1} (not "the norm beside LN"); gap sub-steps carry the forward-identical weight w(κ) = min(1, κ₀/κ) (not a per-sub-step clip hook); `gap_grad ∈ {through, stopped}`; q_max is removed (and B.10 no longer cites it).
- **The scale at a life's birth** (CCEM2 serious on EM5): ŝ at birth is the **population RMS**, a no-gradient buffer per head updated from training batches (decayed mean of ‖z‖²/n over lived frames across streams), with a lower bound of 10⁻³ of its running value; test `path.s_birth` (at birth z ⊘ ŝ has unit RMS within a factor 2 on synthetic paths).
- **Precision routing:** s per step from Σ_k |ΔX^k| max(‖A_k‖₁, ‖a_k‖₁) (CCEM1 EM5-m3: the affine column included); `path_fp32_smax ∈ {3, 6}`, an engineering arm chosen by the alive rule `path.contraction_fp32` in training precision (the guard's bite ≤ 2·10⁻⁶ relative), never by loss: EM5's 3 by default of the filed file, CCEM2's 6 if it passes. **Route-share trigger:** if the fp64 share exceeds 2 % on the gate, the run stops and is re-priced at the home card's fp64 rate (κ_fp64 ≈ 7–17 on GA102/AD102, CCEM2) before any full run. **Overflow:** a bucket that receives more than 8 streams spills to a second padded call, logged (`path.bucket_spill`).
- **The clock write's fixed point** (CCEM1 EM5-S1): v9's slot accepts EN5's a_c (CCEM1's repair a_c = (Λ^pull_c − ϖS_c)ẑ_c, so z* = ẑ_c at floor none and ‖z*‖ ≤ ‖ẑ_c‖ under any floor) as a where-list change of the path's generator; `path.fixed_point` checks ‖z*‖ ≤ ‖ẑ_c‖ (1 + 10⁻⁶) at every floor level and both absence flows. [P-EN5] for the exact form, including what it gives at pull off.
- **The lived-change write** (CCEM1 EM5-m1): either moved after the rotation (+6 tokens, 304) or kept and its saturation a_q/λ_q printed beside the singular-evening row, labelled. [P-EN5].
- **`gap_grad`'s test runs on full runs only** (CCEM2 item 12): `own.gap_grad_runlevel` refuses a full run in which `gap_grad` varies; gate runs draw it ½ per life to choose engineering arms only and log the per-life label "gate mixture: chooses engineering arms only" (CCEM3 §2.1 m3).

**v9-9. EM6 hosted (`second = ttt`; J-ts, J-tp, J-ta)** (CCEM2 items 4, 13 and its EM6 objection; CCEM1 EM6-S1, R4, R5, m3; CCEM3 §2.6 and ruling 9; [P-EN6]).
- **EM6 §10 as written:** `step_norm = gn_line` (the Gauss–Newton/Cauchy line step per block), the trust region in preactivation (ε_a = 1) and the box τ = 1, four step heads, `singular.py` callable per person, routes T6–T7, decay rates by softplus. v8's "power iteration with a clip relative to ‖W₀‖" is EM6's `block_bound`, an alternative arm.
- **One trust-region form** (CCEM1 R5 (b)): η̄ outside clip_ε, as displayed (the stricter); the non-expansion property is stated and tested on the step **before** the box (R5 (a)).
- **J named in line (2)** (CCEM1 R4; +11 tokens, 352; `complete` 562): an owner's display item, [P-EN6].
- **The joint step's overshoot** (CCEM2 EM6 objection): a log `ttt.residual_ratio` (actual post-step residual over pre-step residual, over the ≤ 14 writers, per person); a **shrink rule** `ttt_shrink`: if the ratio exceeds 1 on more than x % of steps, ε_a halves and the event is logged, with x set at the gate from the log's distribution and frozen at freeze 2 (engineering, never by loss); the alternative `ttt_order = sequential` (W₁ first, h recomputed, then W₂; ≈ +3 % step time) is an engineering arm chosen by the same log. [P-EN6] for the rule's final form.
- **r10 at the step weight** (CCEM1 EM6-S1): keep (n) sets ω^i through `keep_flag`, which now reads `keep_ch` (v9-1 (c)); `p3.ttt_split_isolated` runs at every keep level × criterion × hold.
- **`complete` at per-target price** (CCEM2 item 4): EM6's `complete` row (J-tp) books `dec_code = per_target`; its B.8 row reads "strong with `ttt_split = person` and W3′; `shared` exists only at weak" (CCEM3 §2.1 m5).
- **`drain_scope`** (CCEM3 ruling 9): v9-14's configuration row.
- **The function-space interval** (CCEM1 EM6-m3): labelled "small-departure heuristic; the ceiling ρC(Δ) is the guarantee"; `ttt.floor_function_space` logs the share outside [ρ², ρ].
- **Pull off with floor > 0:** EM6 raises there (its `forget`); v9 keeps the raise and the joint row's cell is labelled "not representable in `ttt`" (v9-14) unless EN6 defines it [P-EN6].

**v9-10. EM2 hosted (Principle 3's numerics)** (CCEM1 EM2-m1–m3; CCEM2 §2; [P-EN2]).
- **fp32 output for G_k's last linear layer** (16 × 65 outputs per bin; negligible), so the deviations in R†'s centred variance are formed before any bf16 rounding; `decode.var_train_precision` compares against an fp64 reference computed **from unrounded module outputs**.
- **The delta-method slope:** `rdag_jac ∈ {z0, oz}`: J_k(z₀) (EM2's filed form) with the calibration of his reading rows printed per band of ‖o^z − z₀‖, or J_k at o^z by forward mode on his blocks only (≈ 0.36 M multiply-adds per bin). Chosen by EN2 [P-EN2]; both are coded.
- **The read-scale bound** printed beside the measured `complete`/`strong` read-scale gap: ½ sup‖∇²G‖ · Σ_i s_i‖V_i − V̄‖².
- **The covering grid** for `p3.her_state` (v9-1 (d)).

**v9-11. One denominator for every bound at "off": the moments the singular-evening criterion flags** (CCEM3 serious on EM6 and ruling 12, extended to every EK4-rule bound in the harness). v12 applied EK4's rule ("raise the bound if it binds on more than 0.1 % of steps"), but singular moments are rarer than 0.1 % of steps, so a bound could bind on every one and pass. v9 measures every bound that can act on a moment at "off" **on flagged moments**: the moments the top keep level flags under each criterion, and the top 0.1 % by innovation norm per person.
- **Bounds covered:** EK4's slot box; EM4's rate cap r_b; EM6's B-trust and B-box; EM5's displacement bite (share of flagged frames on which any head's e^{−λ_q q} < ½; the G5 line, v9-14); EM5's contraction guard; v8's coupling cap H_ℓ at "off".
- **Rule:** if a bound binds on more than 1 % of flagged moments at "off", it is raised (engineering) and the gate re-run; if it cannot be raised without failing its own correctness test (`ttt.gn_nonexpansive`, `path.contraction_fp32`, the box's boundedness test), the singular-evening row at "off" is printed **"bounded on <object> at <bound> for this setting"**: a labelled placement, not a level, and not a choice of the row. The share of steps is printed beside it, as before.
- Test `sing.bite_flagged` (on synthetic streams with planted singular moments, each bound's bite is computed on the flagged set). Logs per setting and level.

**v9-12. vol × td: the slot ratio's fallback becomes a shrinkage blend** (CCEM1 EM1-m2). v8's hard switch at n_min made Z jump when a slot's decayed visit weight crossed 64. v9: c̃_r(k) = (n_k c̄_r(k) + n_min c̄_r) / (n_k + n_min), read through the key as before: **Z = δ / √max(p · max(1, ν Σ_k k_{t,k} c̃_r(k)), ν₀ d̄²_r)**. It is continuous, equals the row ratio at n_k = 0 and tends to the slot ratio.
- **Identity 23⁗:** in a slot calibrated on its own frames (c̄_r(k) = 1), the floor reads c̃ > 2 only if n_min(c̄_r − 2) > n_k; so it is **exactly unbiased once n_k ≥ n_min (c̄_r − 2)**, and at any n_k if the row ratio is ≤ 2. Over-confident slots keep E[Z²] = 2 in the limit. (Algebra: c̃ > 2 ⇔ n_k + n_min c̄_r > 2n_k + 2n_min.)
- **Staleness:** `voltd.slot_staleness` logs the lag of c̄_r(k) behind a short-half-life copy (half-life ⅛ of the main one), per slot.
- Flag `floor_blend ∈ {step, blend}`: `step` is v8's (bit-for-bit test `nest.em1_0a` path; `voltd.floor_fallback`), `blend` v9's (departure test `voltd.floor_blend_continuous`: Z continuous in n_k; the calibrated-slot bracket 0 ± 0.02 c_ℓ above the threshold).

**v9-13. The whitening's label and an information log** (CCEM1 EM1-m1). The coupling's whitened write is labelled **"exact to the shrunk overlap model (λ = 0.1)"**. At λ = 0.1, J identical writers' information is overstated by at most J/((1 − λ)J + λ) (1.08 at J = 4). `coupling.info_ratio` logs 1ᵀC_λ⁻¹1 against 1ᵀC⁺1 on every step with J > 1.

**v9-14. The floor row, its running-scale column, and the (pull off, floor > 0) cell** (the brief's EN1 row; CCEM3 rulings 10 and §8; CCEM1 EM5-m2; CCEM2 EM5 objection 3). v13 B.10's floor row gains, beside each level's half-life, one-month and one-year columns, **the path family's running-scale columns**: the scale's half-life (EM5: 10 lived minutes, pre-registered, never chosen), and the **visibility window** (CCEM1's: scale half-life × log₂ of the fade) after a one-hour, one-day and one-week absence. At floor "1 per week": ≈ 0.1, 2.1 and 14 lived minutes; "1 per day": ≈ 0.6, 14 and 101 lived minutes; "1 per hour": ≈ 14, 346 and 2,424 lived minutes (floor.py; arithmetic, not evidence). These are printed, forget nothing, and are not a level, sub-row or second floor. Gate diagnostics (CCEM3): `path.floor_visible` at 10 and 60 lived minutes after a return, and a 1-hour scale half-life contrast, reported and never adopted. **The (pull off, floor > 0) cell:** EM5 defines it (pull off sets a_c = 0, so the floor fades the path state toward its origin, the read's population point, at r_min). v13 **draws it in the path family only**, as three more cells of the joint (pull, floor) row (pull off × each non-zero floor), so the path family's joint row has eight cells at ⅛ each (equal shares; engineering, as CCEM3 noted: a new drawn cell is the harness's engineering, not a choice of either row). **Everywhere else the cell is labelled "not representable here; the configuration raises"** (map family, EH2–EH5, coupling, events, model of the other, chain; `ttt` unless EN6 defines it). The cell is settable live, with no default, in the path family. [P-EN5] for its meaning under EN5's a_c.

**v9-15. EM2–EM6 hosted behind the interface, at the EM figures; EN2–EN6 pending** (the brief's EN1 row; CCEM1 EM1-m3, m4; CCEM2 §1). Each is one hosted setting or flag, three lines counted by its owner, behind v9's `Second`, `Key`, `Read`, `build_x`, `Hosted` and schedule interfaces. **None changes a v9 line.**

| # | Setting (flags) | Owner (EM → EN) | Count as filed in EM | EM critics' recount; repaired count | What v9 provides (beyond v8-15) | Phase 0b group |
|---|---|---|---|---|---|---|
| H2 | **`p3_form` ∈ {weak, strong, complete}** (bundling χ, `ctx_other`, κ mask, `ctx_rows`, `dec_code`, `keep_ch`, `keep_fc`, `rows_other`, `mark_input`, e^him inputs, the body's map); `mark_input` ∈ {raw, out, reading} | EM2 → EN2 | strong 485 (C), 404 (S); complete 595 (C), 514 (S); with events 615; coupling complete 629; J-a strong 528, complete 634 | CCEM1: strong 485 ✓, complete 595 / 514 ✓ | W3′ as `p3.mask_him` (v9-1); `keep_ch`, `keep_fc`, D19; fp32 last layer of G_k; `rdag_jac`; the covering grid; padded rows (v8) | R; P3 |
| H3 | **`acts = efference`** (setting H, on C or S with `key = inverse`); `twin` ∈ {prior_map, need_free}; `own_src`, `ring_src`; `ss_draw`; `twin_draw`; `own_typing`; `lived_share` | EM3 → EN3 | H on C 729, on S 648 | CCEM1: 729 ✓ | the sampler (v9-6); `read_at`; ϑ_N's slot rule; A0 refused | R; acts |
| H3′ | **J-ae / J-ae′** (acts + body inside the chain; D unwired); `partner_typing`; `body_own` | EM3 → EN3 (with EN4's body line) | AE 790 (R once) | CCEM1: 790 ✓; AE with EM4's line as filed 838; **J-ae′ 844**; CCEM2/CCEM3's estimate with EM4's line and bounded gate ≈ 950 | one absence-flow draw per life for chain, body and act ring; `partner_typing = typed`; the body's map (v9-7); B9 hard | chain; body; acts |
| H4 | **`body`** (J-b2 inside the chain; J-b1 standalone); `body_map`; `need_reach`, `his_body`, n (Rule A); `gate_sign` (reported); `rates_read_state` (gate arm) | EM4 → EN4 | J-b2 strong 638, weak 518; J-b1 strong 451, weak 331 | CCEM1: 638 ✓; **seat-symmetric 624 (`rdr`) or 590 (`reading`)**; `rates_read_state` arm 646 | `body_map`; birth reset; Δt^b = κ_u; the k̂L_b log | chain; body |
| H5 | **`second = path`** (standalone); J-p1; **`chain_time = lived`** (J-p2); J-ae on lived time (CCEM3's join, three lines without momentum) | EM5 → EN5 | 298; J-p1 451; J-p2 332 (420 with momentum) | CCEM1: 298 ✓; **304** with the lived-change write moved | z ⊘ ŝ with the birth start; s routing with the affine column; `path_fp32_smax`; route-share trigger; bucket spill; w(κ); `gap_grad` names; the fixed-point slot; the (pull off, floor > 0) cell | path; chain (J-p2) |
| H6 | **`second = ttt`**; `ttt_split` ∈ {person, shared}; `f` ∈ {mlp, linear}; `inner` ∈ {learned, fixed}; `step_norm`; `ttt_shrink`, `ttt_order`; J-tp; J-ta | EM6 → EN6 | 341; `complete` (J-tp) 551; store-on read 435 (shown) | CCEM1: 341 ✓; **352 with J named; complete 562**; J-ta 666 (CCEM1's join) | EM6 §10 as written; per-person `singular.py`; residual-ratio log and shrink rule; `keep_ch` into ω; per-target code at `complete`; `drain_scope` | ttt |

- **Prices, at the EM owners' figures, on v12's footing** (R once, H\*_gate once, each owner's phase 0 inside H10): EM2 lean 19.7 (14.05–26.5); EM3 lean H 9.15 (7.0–11.4), AE adder 5.0 (3.9–6.2), full 44.35; EM4 adder 9.0 (5.7–12.0) **only on a set that holds the chain primary**, else EM4 lean 18.2 (11.8–24.6); EM5 lean 47.6 (28.3–72.9), without the long run 31.7 (18.9–48.5), J-p2 ≈ 8 (5–12), plus the home card's fp64 term; EM6 lean 20.35 (14.2–28.3), full 47.95. B.2 holds them; B.1 sums them.

**v9-16. Identities restated** (the rest of v8's hold):
- **23⁗:** v9-12.
- **30″** (whitening) holds; its label is v9-13's.
- **31″** (the floor under `blind`) holds in every family, path and `ttt` included.
- **34′ (per target).** Under `p3_form = strong` with W3′ (`dec_code = per_target`, `keep_ch = hers_R`, `keep_fc = code_her`): every input of D_θ **for her targets** (code°), the key, κ̄, every head, the keep flag, her rows' (M, Λ) after any lived window, and **every exported reader of r** (act head, body read, `ttt` read and step weight, path read) is a function of her rows, of R's outputs of his recorded frames and of forecasts made from code°, of his validity bits and of his words, and of nothing else of his. So ∂(any of these)/∂(his body channels) factors through R. **Only code•, which serves his targets alone and is exported to no reader, may read his raw stored rows**, which is the record's scope (his raw stored futures read back as his own forecast, and no further). `p3.her_state` is the finite-difference form of 34′. At `complete`, the same holds with code• included.

### Nestings and departures, exact by flags (v8's tables hold; added)

| Arm | Flags | What it is | Test (phase) |
|---|---|---|---|
| v7 on the 0a paths | `floor_key = row`, `floor_blend = step`, `phase0 = monolithic`, TF32 default | EL1's v7 on S, C, C/slot, A0, GRU | `nest.el1_0a` (0a) |
| v7's coupling; v7's strong | `overlap = schedule_v7`; `p3_pi = v7` | EL1 | `nest.el1_overlap`, `nest.el1_p3` (0b) |
| **v8 on the 0a paths** | `floor_blend = step`, `norm_mask = full` | EM1's v8 | **`nest.em1_0a`** (0a) |
| **v8's strong form** | `dec_code = shared_masked`, `keep_ch = all`, `norm_mask = full` | EM1's W3 | **`nest.em1_p3`** (0b) |
| EM2–EM6 as filed | `em2.ref` … `em6.ref` (`keep_ch = hers`; `ss_draw = implied`; `body_map = asym`; `path_fp32_smax = 3` with EM5's a_c; `ttt_shrink = off`) | each EM owner's reference forward | `nest.departures` (0b per field) |
| v9 at `acts = efference`, ϑ = 1, x^cd = 0 | — | v9 itself | `el3.nest_v9` |
| J-b2 at ϑ = 1, x^cd = 0, act unused | — | AE ⊃ J-b2 | `ae.nest_jb2` |
| v9's chain at `body`, W_Q = W_π = w_δ¹ = 0, gate path off | — | the chain primary | `body.nest_chain` |
| v9's S at S ≡ 0 | `second = ttt`, `f = linear`, `step_norm = khat` | GDN-λ | `nest.gdn_lambda`; `ttt.linear_is_S` within tolerance (CCEM2: not claimed equal unless step and decay coincide) |
| per_target on her targets | `dec_code ∈ {per_target, shared_masked}` | identical on her targets | `dec.her_targets_equal` |

**Departure table** (v8-5's rule: an owner's form at a flag value with its bit-for-bit test, and v9's form with a departure test labelled by its cause):

| Departure | Owner's form (bit for bit) | v9's form (departure test) | Cause |
|---|---|---|---|
| strong form's decoder code | `dec_code = shared_masked` (v8) | `per_target`: `dec.her_targets_equal`, `dec.code_him_private` | CCEM1 EM1-S1; CCEM3 serious |
| keep statistic under strong | `keep_ch = all` (v8); `hers` (EM2) | `hers_R` with `keep_fc = code_her`: `p3.keep_stat_through_R` (the flag's finite difference in his body channels is 0 except through R) | CCEM1 EM1-S1; CCEM3 ruling 3 |
| LN under a mask | `norm_mask = full` (v8) | `mLN`: `norm.masked_ln` | CCEM2 item 3 |
| slot-ratio fallback | `floor_blend = step` (v8) | `blend`: `voltd.floor_blend_continuous` | CCEM1 EM1-m2 |
| scheduled-sampling draw | `ss_draw = implied` (EM3) | `fresh`: `em3.ss_fresh` | CCEM1 EM3-S1; CCEM2 |
| body map | `body_map = asym` (EM4) | `rdr` or `reading`: `body.seat_symmetric` (swapping seats' inputs swaps outputs) | CCEM1 EM4-S1 |
| his body's partner slot (AE) | `partner_typing = sensed` (EM3) | `typed`: `ae.partner_typed` (at ϑ = 1 bit for bit with `sensed`) | CCEM1 EM3-S2 |
| path precision and start | `path_fp32_smax = 3`, ŝ at the floor (EM5) | `path.s_birth`; `path.contraction_fp32` at the chosen smax | CCEM2 EM5 objections 1, 3 |
| `ttt` joint step | `ttt_shrink = off` (EM6) | `ttt.residual_ratio` logged; `ttt.shrink_rule` | CCEM2 EM6 objection |
| bites at "off" | share of steps (v8, EM6) | flagged moments: `sing.bite_flagged` | CCEM3 ruling 12 |

Test: `nest.departures` (every row reachable by flags; the run log prints this table).

## In words

- Nothing she does differs from v8, except in what the strong form lets reach her. She keeps one map from the lived context now to what each of them does over the next minute, corrected as each window is lived. Each hosted setting adds one learned state of its owner's kind behind the same interface.
- v9 makes five things true that v8 did not:
  - **"strong" is now the record's strong form in every reader:** her forecasts, her memory address, her acts, her body, her test-time memory and the flag that decides which of her moments are kept depend on his frames only through her body map; and his own forecast keeps the decoder correction the record allows;
  - **a moment can be singular because of what he did, read in her body's coordinates**, so the keep criterion `common` means under the live arm what it means under weak;
  - **the first home run waits only for its own code**, now literally (no 0a test imports 0b code);
  - **every hosted pair has a named way to fit the home card with 1.8 GiB to spare;**
  - **a bound that would quietly cap a singular moment at "off" is measured on singular moments**, so "off" cannot become a dilute level unseen.

---

## 1. Layout and memory structure (v8 §1 holds; changes)

- **Two decoder codes per step under strong:** code° and code• share Π's output and VIB's parameters; the second evaluation adds one VIB pass on the masked input (≈ 0.1 M multiply-adds per bin). No new parameter.
- **The keep flag's extra input under `hers_R`:** R of his recorded frame at t + 0.1 s and R of the 0.1-s forecast of him (2 × 48 per stream per step, no gradient), already computed where `key = inverse` reads him; otherwise one more R call per step (≈ 0.15 M multiply-adds).
- **Hosted states** as v8, plus: the path's population-RMS buffer (H heads, fp32, no gradient); the slot ratio's short-half-life copy (128 × rows fp32, no gradient); the `ttt` residual-ratio counters (logs).

## 2. Code base structure (v8 §2 holds; changed files and lines only)

### 2.1 Modules changed or added

`p3/mask.py` (`mask_him` with per-target code, v9-1). `harness/keep.py` (`keep_flag` with `keep_ch`, `keep_fc`, D19, v9-1 (c)). `harness/names.py` (aliases, v9-2). `harness/phase.py` (0a split, import check, v9-3). `num/norm.py` (`mLN`, v9-4). `harness/memory.py` (per-pair conditions, `host.acts_refuses_a0`, v9-5). `act/sampler.py` (fresh draw, clamp, v9-6). `body/` (`body_map`, birth reset, `body_dt`, v9-7). `second/path.py` (birth scale, routing, spill, v9-8). `second/ttt.py` (gn_line, shrink, `drain_scope`, v9-9). `harness/reading.py` (fp32 last layer, `rdag_jac`, v9-10). `harness/bites.py` (flagged-moment denominator, v9-11). `second/voltd.py` (blend, staleness, v9-12). `second/coupling.py` (label, info log, v9-13). `harness/rows.py` (floor columns, the joint row's cells per family, v9-14).

### 2.2 Flags (v8 §2.2; changes)

- **Engineering flags (never Rule A, never an operator row):** `overlap`; `floor_key`; **`floor_blend` ∈ {step, blend}**; `p3_pi` ∈ {v7, w3, **w3prime**}; **`norm_mask` ∈ {full, masked}**; `ev_clamp`; `phase0`; `q_norm`; **`ss_draw`**; **`own_typing`**; **`path_fp32_smax`**; **`ttt_shrink`, `ttt_order`**; **`rdag_jac`**.
- **Fidelity items (never loss):** `p3_form` (bundling `dec_code`, `keep_ch`, `keep_fc`, `ctx_rows`, `rows_other`, `mark_input`, the body's map and `partner_typing`), `ttt_split`. `body_input` is an alias.
- **Gate diagnostics and test paths (reported, never adopted):** `dec_code = shared_masked`; `keep_ch = hers`; `keep_fc = code_his`; `twin_draw = independent`; `body_own = typed`; `body_map = asym`; `partner_typing = sensed`; `em2.ref` … `em6.ref`.
- **Rule A arms (v12 B.6 holds):** `writers`; `gap_carry` × `gap_rates`; `za_floor`; **`own_src`, `ring_src`** (EM3; added to the list, CCEM2 item 6); `need_reach`, `his_body`, n (EM4); `reentry`, H (EM5); `f`, `inner` (EM6) [P-ENn].
- **Engineering code, never an operator row:** **`lived_share`** (H's lived-state proxy; v9-6).
- **Run-level arms outside every switch:** `self_nonarrival` with `self_nonarrival_src`.
- **Labelled sub-rows of operator switches (drawn or run-level, settable live, no default):** v13 B.10.

### 2.3 Operator rows: u ∈ ℝ⁴⁰ (or ⁴¹; v8 §2.3 holds)

No new u slot. The absence flow's slot is named `u.absence_flow` (v9-2) and is read by the chain, the body (J-b2, J-ae, J-ae′; one draw per life) and the path family. **ϑ_N's slot (`need_acts_stored`) is read only where `twin = need_free`** (v9-6); `lived_share` is an engineering code, not a slot. `gap_grad` is run-level and takes no slot. The joint (pull, floor) row's cells are drawn per family (v9-14). `rows.u` tests the map, including that ϑ_N's slot has no reader under H and that no u slot reaches `keep_ch`, `dec_code` or `body_map`.

### 2.4 Forward pass (30 lines; every setting and flag)

```python
# B streams; seats 0 her, 1 him; rows (o,h,c) 2x7x(65+C_ev), his rows padded to 65 at rows_other=inverse; K=128; J<=4; sch: host slice
def map_step(inp, sch, st, W, cfg):                                    # pure: (inputs, schedule, state) -> (reads, state); TF32 off (v8-4)
    st = tree_where(inp.reset, W.init_state(cfg), st)                  # birth: v8 state, body scan carry and window (v9-7), path s_hat <- pop RMS (v9-8)
    Z2, cz, ring, xr, kp, kw, E, rt, kb, wp, trk, nrm, aux, hs = st    # hs: hosted states (act ring | zeta | path z, s_hat | W_ttt)
    f, v = inputs.clean(inp.raw, inp.face_present, W.pop)              # where before any cast; face zeros invalid
    f, v, hs = W.acts.reenter(f, v, hs, cfg, inp.u) if cfg.acts else (f, v, hs)   # y°, x_cd; sched frames: fresh truncated draw, never into zeta (v9-5, v9-6)
    ev = W.events(f, v, cfg, head=W.hstar(cfg.scale)) if cfg.events == 'channels' else None   # H*_gate at gate scale (v8-2)
    u = inp.u; lv = cfg.level(u); dt = cfg.step_time(inp.dt, inp.gap, u, W.dt_blind)   # kappa_u(Delta) on absence steps, body included (v9-7)
    kap = trk.levels(lv, u, W.pop); H = W.hold(Z2, kap.h, cfg, u)
    Zb, cz = W.second.forget(Z2, cz, dt, inp.dt, rt, sch.gap_idx, H, E * lv.learned, aux, sch.s_expm, cfg, u)  # floor on real dt; ttt raises at pull off, floor>0
    rec = ring.gather(sch.pos) if cfg.target == 'lived' else None; hr = W.closing_heads(rec, cfg, u) if rec is not None else None
    rd = reading.R(f, v * W.k4mask(u), detach=True) if cfg.uses_reading else None   # one frozen R; G_k last layer fp32 out (v9-10)
    hs = W.hosted.step(hs, f, v, rd, dt, cfg, u)                       # body: one map both seats (v9-7) | path (v9-8); never reads a write
    x = W.build_x(f, v, ev, rd, inp, Zb, hr, sch, kp, kb, aux, hs, cfg, u)   # W3'(a): her rows only in P_m and all 14 summaries
    with autocast(bf16): hd = W.heads(W.mlp(mLN(x, W.live_mask(cfg))))     # masked LN (v9-4); the only reduced-precision region
    hw = tree_where(cfg.strict(u), W.heads(W.mlp(mLN(W.build_xw(f, v, ev, rd, inp, Zb, hr, sch, kw, aux, hs, u), W.live_mask(cfg)))), hd) if cfg.k4_phase else hd
    wr = W.target.writers(hr, sch, Zb, hd, hw, wp, ring, dt, f, v, ev, cfg, u)   # his targets as readings at complete
    zs, zo = W.td_scores(f, Zb, wp, hd, nrm, wr, cfg) if cfg.target == 'td' else (wr.z_raw, None)
    kf = W.keep.flag(sch.next_f, sch.next_v, rd, hd, nrm, cfg.keep_ch, cfg.keep_fc)   # W3'(c): hers + his surprise through R (D19), no_grad
    wr = W.sing.apply(wr, W.rows.sing_scale(zs, wr, nrm), zo, kap, lv, kf, cfg, u)   # keep (n) from kf; bites logged on flagged moments (v9-11)
    wr = W.second.whiten(wr, sch.C, cfg) if cfg.overlap == 'schedule' else wr   # coupling (v8-3); label v9-13
    Z1, E = W.second.write(Zb, wr, H, nrm, cfg, u, sch.bucket)         # voltd: blended slot ratio (v9-12); ttt: gn_line + shrink (v9-9)
    aux = W.second.aux_step(aux, f, v, rd, wr, dt, nrm, lv, cfg, u)    # coupling: F_alpha; chain: (2·ch)
    k, q = W.key.read_key(hd, rd, Z1, aux, hs, cfg, u)                 # + W_Q delta0 under body
    o, va, rho2, kb = W.read(Z1, k, ring, hd, inp, hs, cfg, u)          # the setting's line (3); R-dagger on his blocks at complete
    cd_her, cd_his = W.p3.mask_him(cat(W.Pi[0](o), W.Pi[1](rho2), W.Pi[2](W.second.mread(Z1, q)), W.Pk(kb), hd.c, -1), cfg)  # W3'(b)
    hs = W.acts.act(sg(cd_her), hs, cfg) if cfg.acts else hs           # her act from code° only; D never here
    ring = W.second.update_fields(ring.append(sch.head, ctx=(hd.c16, hw.c16), x=W.key.x_birth(aux), rd=W.key.rd_birth(rd)), sch, wr, cfg) if cfg.target == 'lived' else ring
    trk, nrm = trk.update(W.second.stats(Z2, wr, H, zs, zo, cfg), u), nrm.update(zs, zo, wr, aux, dt, lv, k)   # no grad
    st1 = (Z1, cz, ring, W.key.ring(xr, hd, inp, dt, cfg), k, sparsemax(hw.l / W.T), E, W.rates(hd, cfg, u), kb, hw.wlog, trk, nrm, aux, hs)
    mu, var = W.rows.h1(o, va, cd_her, cd_his, inp.tau_emb)            # D_theta per target person: code° her rows, code• his rows only
    return (cd_her, mu, var), st1
```

That is 30 lines from `def` to `return`, both included (the shape comment is not counted). `sch.next_f`, `sch.next_v` are the recorded frame at t + 0.1 s, which the harness already passes to the keep statistic (v8's flag read it there); the flag is computed before the write it sets, as in v8. **Helpers that changed:**

```python
def mask_him(r, cfg):                                                  # v9-1 (b): one Pi, two constant masks; widths unchanged
    return (r * W.HIS_BLOCK_KEEP, r) if cfg.dec_code == 'per_target' and cfg.p3_form == 'strong' else (r, r)
def keep_flag(fn, vn, rd, hd, nrm, keep_ch, keep_fc):                  # v9-1 (c); no_grad; recorded caches only (D17)
    z2 = nrm.zsq(fn, vn, hd.mu01, seat=0)                              # her QC-clean channels against her 0.1-s forecast
    if keep_ch == 'all': return nrm.flag(cat(z2, nrm.zsq(fn, vn, hd.mu01, seat=1)))
    if keep_ch == 'hers': return nrm.flag(z2)
    mu_him = hd.mu01_her_code if keep_fc == 'code_her' else hd.mu01  # forecast of him from code° (passes p3.her_state) or code•
    return nrm.flag(cat(z2, nrm.zsq_reading(reading.R(fn[1], vn[1]), reading.R(mu_him[1], vn[1]))))   # D19: R at a forecast, never at her frame
def floor_ratio_blend(delta, p, k, cnum, cden, d2bar, nu=0.5, nu0=1 / 16, nmin=64.0):   # v9-12
    crow = cnum.sum(-2) / cden.sum(-2).clamp_min(1e-12)
    cblend = (cnum + nmin * crow[..., None, :]) / (cden + nmin)        # (n_k c_k + n_min c_row) / (n_k + n_min)
    return delta / sqrt(maximum(p * maximum(1.0, nu * (k[..., :, None] * cblend).sum(-2)), nu0 * d2bar))
```

Every Python branch is on a run-level flag or a host integer. The autocast boundary is one line; Γ, Σ, U, M, Λ, L, the carries, R†'s variance (with G_k's last layer in fp32), the keep flag and every closed form run outside it, in fp32 or fp64 with TF32 off.

### 2.5 Tests: new or changed in v9 (v8 §2.5 holds otherwise)

| Test | Content | Item | Phase |
|---|---|---|---|
| `nest.el1_0a`, `nest.em1_0a`, `harness.phase_imports` | v7 and v8 bit for bit on the 0a paths; no 0a test imports 0b code | v9-3 | 0a |
| `nest.el1_overlap`, `nest.el1_p3`, `nest.em1_p3` | v7's and v8's coupling and strong forms at their flags | v9-3 | 0b coupling, P3 |
| `norm.masked_ln` | `mLN` = LN at an empty mask; masked Jacobian 0 | v9-4 | 0a |
| `names.aliases` | one implementation per canonical name | v9-2 | 0a |
| `p3.her_state` (covering on every change; full grid once per hash before freeze 2), `p3.keep_stat_through_R`, `dec.her_targets_equal`, `dec.code_him_private`, `p3.price_split` | W3′ | v9-1 | 0b P3 |
| `mem.pair_conditions`, `host.acts_refuses_a0` | each hosted pair runs only under its named condition (B, display or headless, store) | v9-5 | 0b per field |
| `em3.ss_fresh`, `em3.eps_moments`, `guard.em3_draw` (extended), `ae.partner_typed`, `rows.u` (ϑ_N slot rule) | v9-6 | v9-6 | 0b acts |
| `body.seat_symmetric`, `body.reset_birth`, `body.clock_row`, `guard.body_window_realised` (hard in AE) | v9-7 | v9-7 | 0b body |
| `path.s_birth`, `path.contraction_fp32` (at each smax), `path.bucket_spill`, `path.fixed_point`, `own.gap_grad_runlevel` (full runs only) | v9-8 | v9-8 | 0b path |
| `ttt.step_alive`, `ttt.gn_nonexpansive` (before the box), `ttt.residual_ratio`, `ttt.shrink_rule`, `p3.ttt_split_isolated` (every keep × criterion × hold) | v9-9 | v9-9 | 0b ttt |
| `decode.var_train_precision` (fp64 reference on unrounded outputs) | v9-10 | v9-10 | 0b R |
| `sing.bite_flagged` | flagged-moment denominator for every bound at "off" | v9-11 | 0b per field |
| `voltd.floor_blend_continuous`, `voltd.slot_staleness` (log) | v9-12 | v9-12 | 0b vol × td |
| `coupling.info_ratio` (log) | v9-13 | v9-13 | 0b coupling |
| `rows.joint_cells` | the joint (pull, floor) row has eight cells in the path family and five elsewhere; the three extra cells raise outside the path family | v9-14 | 0b path; 0a for the map family's five |
| `guard.*` for D16–D19, E9–E14, B8–B11, P-e–P-f, T6–T7 | routes | B.7 | 0b per field |

**Nothing trains until phase 0a passes; no gate runs until its own 0b group passes.** These are code tests on synthetic tensors, not experiments.

## 3. Shapes, parameters, cost and memory

### 3.1 Parameters (v8 §3.1 holds)

| Setting | Learned parameters | Change against v8 |
|---|---|---|
| every v8 setting | as v8 (0.70–1.28 M) | none: per-target code reuses Π and VIB; the keep flag, the blend, the staleness copy and the population RMS are no-gradient buffers or per-step values |
| `acts = efference` (H) | + ≈ 0.66 M (MLP_g, Conv_g, heads); EMA copy stored, not learned | none [P-EN3] |
| `body` (J-b2) | + ≈ 0.10 M | `body_map = reading` narrows MLP_b's input (−0.01 M) [P-EN4] |
| `second = path` | ≈ 0.20 M core, ≈ 1.05–1.2 M total | none [P-EN5] |
| `second = ttt` | + ≈ 0.32 M; four step heads | none [P-EN6] |

### 3.2 Compute per frame

v8's figures (1.9–19 M multiply-adds per frame, both seats, forward) plus: the second VIB evaluation under per-target code (< 0.2 M); the keep flag's R calls under `hers_R` (≤ 0.3 M, shared with `key = inverse`); masked LN (no change); the blend (no change). Hosted settings as their owners price them. **Every hosted setting stays inside a 10-Hz live budget on the Mac.**

### 3.3 Memory: peaks and headroom, and the 1.8 GiB rule for every hosted pair

**Home card:** 24 GiB; ≈ 22.5 GiB usable with a display, ≈ 23.5 headless. Reserved = allocated × the ratio `mem.reserved` measures with `expandable_segments`; until then × 1.15 (the upper factor, as CCEM2 used). **The rule: ≥ 1.8 GiB reserved headroom with a display, ≥ 2.0 headless.** Where a smaller batch is named, allocated memory is assumed to scale as 0.15 + 0.85 × B/48 of its B = 48 figure (an assumption, replaced by `mem.reserved`). **Data-centre class:** 80 GiB; every row fits at B = 64. Arithmetic in floor.py; not evidence.

| Run or hosted pair | Allocated (GiB, upper) | Home headroom at v8's condition (display / headless) | **Named condition in v9** | Headroom at the named condition | Source of the figure |
|---|---|---|---|---|---|
| S; C; C/slot; vol × td | as v8 | ≥ 3.8 / ≥ 4.8 (C store on) | as v8 | as v8 | EM1 |
| A0 (two-level 100/25) | 17.9 at 48 | 1.9 at 48 / 2.1 at 64 | B = 48 with a display, or headless at 64 (v8) | ≥ 1.9 / ≥ 2.1 | EM1, CCEM2 |
| **A0 + `complete`** | 18.35 at 48 | **1.4 at 48 (fails)** | **headless at B = 48** (fallback B = 40 with a display, labelled) | **≈ 2.4** (fallback ≈ 4.4) | CCEM2 §7; floor.py |
| **A0 + acts** | 18.9 at 48 | **0.8–1.5 (fails)** | **dropped (EM3 refuses A0 as a host)**; if booked later: headless at B = 40 | — (≈ 4.9) | CCEM2 §7; EM3 |
| A0 + strong (W3′) | as A0 (+ < 0.05) | as A0 | as A0 | ≥ 1.9 / ≥ 2.1 | — |
| C, `key = inverse`, strong (W3′, D19) | 13.9 (+ < 0.05) | ≥ 3.5 / ≥ 4.5 | as v8 | ≥ 3.5 / ≥ 4.5 | EM1 |
| C, `complete`, store off / on | ≤ 14.5 / 16.8 | ≥ 5.9 / ≥ 3.2 (display) | as v8 | as v8 | EM2 I15 |
| **C, `key = inverse` + acts, store off** | ≤ 15.1 | ≥ 5.1 / ≥ 6.1 | **the gate's condition** | ≥ 5.1 | EM3, CCEM2 |
| **C, `key = inverse` + acts, store on** | ≤ 18.3 at 64 | **1.5 (at the trigger)** | **B = 48 with a display** | **≈ 5.9** | CCEM2 §7; floor.py |
| C, `key = inverse` + acts + `complete`, store on | ≤ 18.85 at 64 | 0.8 (fails) | **B = 48 with a display** | ≈ 5.4 | floor.py |
| Coupling, ten groups, whitened | 12.6–14.7 + 1.8–2.7 | ≥ 3.0 / ≥ 4.0 at 48 | as v8 | ≥ 3.0 | EM1 |
| Coupling `complete` / J-a `complete` | ≈ 17.4 at 48 | ≈ 2.5 | as v8 (B = 48) | ≥ 2.5 | floor.py, from EM2's +0.25–0.55 |
| Chain m = 6; m = 8 at 48 | ≤ 15.2; ≤ 19.7 at 48 | ≥ 4.7; ≥ 1.8 | as v8 | as v8 | EM1 |
| **J-b2 (body in the chain, m = 6), 300-s window** | 15.5 | ≥ 4.3 / ≥ 5.3 | as v8 | ≥ 4.3 | EM4, CCEM2 |
| **Chain m = 8 + body** | 18.3 at 48 | 1.5 (fails) | **not offered (EM4)**; if booked: B = 40 with a display | ≈ 4.5 | EM4; floor.py |
| **J-ae / J-ae′ (acts + body in the chain, m = 6)** | ≤ 16.8 | ≈ 3.2 / ≈ 4.2 | as v8 (B = 64) | ≥ 3.2 | EM3 (J-b2 less 0.5–1.3), floor.py |
| J-p2 (chain on lived time, m = 6) | 16.0 | ≥ 4.1 / ≥ 5.1 | as v8 | ≥ 4.1 | EM1 |
| **J-ae on lived time** (CCEM3 join 3) | ≈ 17.6 | ≈ 2.3 / ≈ 3.3 | B = 64 with a display | ≥ 2.3 | floor.py (J-p2 + body + acts) |
| `second = path` standalone (EM5) | 9–12.6 (reserved 10.5–14.5) | ≥ 8 | as v8; the spill bucket +0.05 | ≥ 8 | EM5, CCEM2 |
| `second = ttt` (person, strong); `complete`; long run | ≤ 13.0 | ≥ 7.5 / ≥ 8.5 | as v8 | ≥ 7.5 | EM6 |
| R pre-fit; H\*_gate | < 2.3; ≤ 6 | ≥ 15 | as v8 | ≥ 15 | EM1 |

**Every hosted pair now meets the rule under its named condition.** The binding rows are A0 (and A0 + `complete`, now headless), the ten-group coupling, the chain at m = 8, and C + acts with the store on (now B = 48). `mem.display_guard` asserts "headless" before every run whose named condition says so; `mem.pair_conditions` refuses any hosted pair outside its named condition. The allocator setting is expected to lower the reserved ratio; no figure assumes it.

## 4. Training data and objective (v8 §4 holds)

- **Data:** the Seamless Interaction **train** split, both people's 65 cleaned features and validity per 100-ms window (training/data/README.md, loader.py, read for shapes only; no data was opened). Lives are chained by the harness's iterator; gaps follow the **synthetic gap law (labelled):** 0 with probability 0.1, else log-uniform from 10 s to one day; "shape in Δt set by construction; only the carry is scored". One gap-blind definition (v7-9) per family.
- **Input validity** (v8's list holds): face zeros are values, not NaN; `face_present` is validity for `face_bs`, `head_deg`, `face_ch`; every `where` precedes every cast; his dead rows have validity 0 and are masked in `mLN`; the gap flag is its own input bit; **scheduled-sampling frames never reach ζ**; `data.nan_free` and `data.invalid_invariant` run on both fp64 paths, the whitening, the event head, R and R† (with G_k's fp32 last layer), the keep flag, and every hosted state.
- **Objective:** L_pred, the masked Gaussian NLL of both people's observed features at 2–30 s horizons on the setting's read, with **her targets read from code° and his from code• under strong**. Added terms as in v8 (each setting's own learned-state terms; EK3's event score; the VIB term; R's L_pair in R's pre-fit only, on her frames only; EL3/EM3's L_self on her seat only). EM4, EM5 and EM6 add no term; `ttt`'s inner loss is never a term of the objective. The keep flag, the bites and the logs carry no gradient.
- **No term rewards, scores or selects his expressions.** His features appear as prediction targets and, in weak forms, as context; under strong forms only through R, and through his own decoder code for his own targets. No act of hers is scored; D is computed on validation only and read by nothing.
- **Learned, not derived:** every rate, gain, key, depth head, momentum weight, reading, act head, body law, path generator and inner-loss weight is fitted to this objective. The constants are labelled engineering constants (v8's, plus ε_max, the population-RMS lower bound, the 2 % route-share trigger, the shrink rule's x fixed at the gate, the flagged-moment 1 % rule); none encodes a behavioural law. **No named situation, behaviour or emotion category appears in any line, head, flag or row.**
- **Why this objective gives her internal state what the Principles ask** (v8 §4 holds): forecasting both people over 2–30 s from a state carried across gaps forces the state to hold what of the lived past predicts each person's next minute (persistence across turns and days, the Goal); reading him through her own body map in every reader, the keep flag included, puts the other in her coordinates (Principle 3); body variables of satiable form give Principles 2 and 6 their innate form with learned satisfiers and no reward; no label enters (Principle 1).
- **Batching and sequence length:** chunks of 600 frames at B = 64, or the named condition of §A 3.3; state carried and detached between chunks; resets at a life's birth in every hosted state, the body's scan and window included.

## 5. Recipe, gate, baselines (v8 §5 holds)

- **Gate:** 20 % of a full run, for every supported setting, after its 0b group.
- **Baselines:** GRU, Mamba-2, GDN, TXL, WST, EB1, ν = ∞, GDN-κ; the gap-blind 2 × 2 per family; hosted owners' baselines (EM3's context-only and ring-only heads and the two reflex forms; EM4's free-latent control and no-body reader; EM5's commuting corner and the SSM baselines; EM6's `f = linear` at full scale and `inner = fixed`) [P-ENn]. **Principle-3 diagnostics beside the rows:** `dec_code = shared_masked`, `keep_ch = hers`, `keep_fc = code_his` at gate scale.
- **Budget:** §B.1 and §B.2, both columns.

## 6. Comparison with existing operations (v8 §6 holds; what v9 adds)

- **Attention:** retrieval over a window with no carried state across a gap and no notion of whose coordinates a value is in. v9's strong form makes every value about him that reaches her forecasts, memory address, acts or keep decision a value generated by her own body map; attention has no such typing of its values.
- **SSMs (S4, Mamba):** the chain is a positive SSM with an exact long-gap step; the hosted path is a non-commuting linear CDE with Mamba as its commuting corner. v9 adds nothing to their dynamics; it fixes their numerics (birth scale, routing) and what they may read.
- **Linear attention and fast weights (DeltaNet, GDN, Titans, TTT):** S is a delta-rule fast weight, C a Kalman fast weight, `ttt` a two-layer fast network with a model-exact Cauchy step whose linear corner is GDN-λ. **The coupling's write is a GLS step under overlapping windows, labelled exact to its shrunk overlap model.** None of these has a write whose confirmation count is set by a both-person surprise read through one party's body map.
- **LSTM/GRU:** fixed capacity per unit, no exact long-gap step, no per-target decoder code.
- **NTM/DNC:** content addressing with allocation; here sparsemax keys and evidence-counted slots, and a keep flag that decides which moments' writes are confirmed more than once.
- **Kalman fast weights:** C is one; v9's calibrated floor is unbiased per key slot above an explicit visit threshold (23⁗).
- **What is original in v9 is engineering, not mechanism:** one masking function that makes "strong" the record's strong form in every reader and in the keep decision, with the other's own forecast kept; one denominator for every bound at "off"; one memory rule per hosted pair.

## 7. Ingredients, and what was left out (v8 §7 holds; additions)

- **Added:** per-target evaluation of one decoder at two masks (EM2's W3′, through EL2/EK4's join and EJ4's body map); the keep statistic through the body map (CCEM3's ruling, on EF3/EG6's keep criterion); masked LayerNorm (Ba, Kiros and Hinton 2016's LayerNorm restricted to live entries; from memory); shrinkage of a per-slot ratio toward its pooled ratio by visit weight (the empirical-Bayes credibility form; from memory, via CCEM1); scheduled sampling with a fresh draw (Bengio et al. 2015, from memory, via CCEM1/CCEM2); the Gauss–Newton/Cauchy step (EM6, via CCEM1's R5); the population-RMS start of a running normaliser (CCEM2). X-files through their owners: EF1–EM1 for the map, EJ2/EK2 for the coupling, EJ3/EK3 for events, EJ4/EK4/EL2/EM2 for R and Principle 3, EJ5/EK5 for the chain, EL3–EL6 and EM3–EM6 for the hosted new fields.
- **Left out:** a third decoder code (one per reader); EM2's `hers` as the strong form's keep statistic (kept as a broader diagnostic); D19's forecast from code• (kept as a diagnostic that fails the defining test); a per-slot hard switch for the floor ratio; drawing (pull off, floor > 0) in families where it is undefined; a per-life draw of `gap_grad` in full runs; any new join of this file's own.

## 8. What could reach Claude

Nothing. No line, head, act, residual, deficit, path state, weight, reading, keep flag, bite or checkpoint choice produces text or enters a prompt, and **no fixed text for Claude is proposed**. Every route to the forecast handle is guarded (§B.7).

---

# §B. Harness v13 (exempt from the count)

v13 is EM1's v12 with every EM-critic objection to the harness repaired, re-priced on the EM files, and bound to code base v9. **It decides no operator switch, chooses no training set, ranks no set, and proposes no fixed text for Claude.** The final training set is the operator's (brief.md S0, Q16). The run order and the cut order are engineering, fixed here.

## B.0 What v13 changes from v12, in one list

1. **The decision-ready table is re-summed on the EM owners' prices** (R once, H\*_gate once, owners' phase 0 inside H10, v9's tests as their own small block) and **prices the EM critics' sets beside the eight earlier ones**: CCEM1's B′, B′ with g3, and A′; CCEM2's set and its 3′ variant (with and without g3); CCEM3's set with and without the AE gate. Both hardware columns, each critic's own figure beside, none ranked (B.1, B.2).
2. **Phase 0a no longer imports 0b code** (`nest.el1` split), and the Principle-3 grid runs as a covering design per change and as the full grid once per hash before freeze 2 (B.3).
3. **One fidelity rule with W3′ hosted:** per-target decoder code and the keep statistic through her body map in every strong form; v8's shared mask a priced diagnostic (B.8).
4. **One denominator for every bound at "off":** flagged moments (B.4, B.10, B.11).
5. **The memory rule per hosted pair** with a named condition each (§A 3.3; B.4).
6. **The route registry** gains D16–D19, E9–E14, B8–B11, P-e–P-f and T6–T7 (B.7).
7. **Configuration table v13:** ϑ_N read only at the need-free twin (`lived_share` under H); the body follows the clock row; the keep criterion labelled per `p3_form`; `drain_scope` for `ttt`; the floor row with the running-scale columns and the (pull off, floor > 0) cell drawn in the path family and labelled elsewhere; `gap_grad`'s names and labels; q_max removed; EN2–EN6 entries marked [P-ENn] (B.10).
8. **The cut rule** counts the EM critics' picks, moves a block with every block that needs its checkpoint, and keeps the log of operator rows a move would leave untrained (B.9).

## B.1 The decision-ready table: the EM critics' sets beside the earlier eight, re-summed on the EM files (none ranked, none chosen)

**Columns.**
- *Data-centre* is A100-80G-class GPU-hours; *data-centre days* = central ÷ 24 on one card.
- *Home* is one 24-GB RTX 3090/4090-class card: data-centre × κ, with κ = 1.3 / 1.6 / 2.0 on the central figure. Phase 0a's κ̂ per run type replaces κ. Chain-type runs are expected nearer κ_chain = 1.5 / 1.75 / 2.0 (CCEM3 §6); the central home figures of sets with a chain block are therefore a little low at κ 1.6 (by ≈ 0.15 × the chain blocks' central cost).
- *Span* runs from data-centre low × 1.3 to data-centre high × 2.0. *Days* = home hours ÷ 24 on one card running continuously.

**One footing for every set** (B.2's blocks): R booked once (1.0–2.0, central 1.5); H\*_gate once (0.5–1.0, central 0.75); each owner's phase-0 items stripped (they sit in H10's test allowance); **v9's added tests as their own block, 0.2–0.5 (0.3), in every set** (the covering and full Principle-3 grids, the departure tests, the bites on flagged moments). The EM owners' lean figures replace the EL figures: EM2 lean 19.7 (EL2's 18.5), EM6 lean 20.35 (EL6's 17.55), EM3 lean H 9.15 (EL3's stage-A 10). **The order of the rows is the critics' round and numbering, not a ranking. Which set is trained is the operator's.** Arithmetic in sets.py (private; not evidence).

| Set (critic's round and number; not a ranking) | What the critic named | Data-centre, low–high (central) | Data-centre days | Home central at κ 1.3 / 1.6 / 2.0 (GPU-h) | **Days on the home card at κ 1.3 / 1.6 / 2.0** | Home span (GPU-h); days | The critic's own figure |
|---|---|---|---|---|---|---|---|
| CCEJ1 | map family with EH2; coupling lean; events gates | 124.1–234.0 (177.0) | 7.4 | 230 / 283 / 354 | 9.6 / 11.8 / 14.8 | 161–468; 6.7–19.5 | 151.4 (EJ blocks); v12 176.7 |
| CCEJ2 | A+ (map family, EH2, EH4-C pair, EH3); coupling lean; events hosted | 165.4–308.5 (234.8) | 9.8 | 305 / 376 / 470 | 12.7 / 15.7 / 19.6 | 215–617; 9.0–25.7 | ≈ 218; v12 234.6 |
| CCEJ3 = CCEK3 | map family with EH2; EK4's join both rows; EK5's chain lean with the absence flow; coupling and events gates | 153.7–286.0 (219.8) | 9.2 | 286 / 352 / 440 | 11.9 / 14.7 / 18.3 | 200–572; 8.3–23.8 | 207.8; v12 219.5 |
| CCEK1 = CCEK2 | map family with EH2; EK2 coupling lean; EK4's join lean; events gates | 134.3–251.6 (190.4) | 7.9 | 248 / 305 / 381 | 10.3 / 12.7 / 15.9 | 175–503; 7.3–21.0 | 181.4; 188.2; v12 190.1 |
| CCEL1 A = CCEL2 | map family with EH2; EK2 coupling lean; EL2's lean (now EM2's) | 138.3–261.1 (197.1) | 8.2 | 256 / 315 / 394 | 10.7 / 13.1 / 16.4 | 180–522; 7.5–21.8 | 196.1; 195.1; v12 195.6 |
| CCEL1 B | set A with EL6's lean (now EM6's) in place of the coupling lean | 131.1–245.9 (186.9) | 7.8 | 243 / 299 / 374 | 10.1 / 12.5 / 15.6 | 170–492; 7.1–20.5 | 182.1; v12 182.7 |
| CCEL3 | map family with EH2; EL2's lean (now EM2's); EK5's chain lean with the absence flow; coupling and events gates | 142.8–269.5 (205.5) | 8.6 | 267 / 329 / 411 | 11.1 / 13.7 / 17.1 | 186–539; 7.7–22.5 | 203.3; v12 204.0 |
| CCEL3 with EL3's gate (now EM3's lean H) | as CCEL3 plus the act head on a frozen C checkpoint | 149.8–280.9 (214.7) | 8.9 | 279 / 343 / 429 | 11.6 / 14.3 / 17.9 | 195–562; 8.1–23.4 | 213.3; v12 214.0 |
| **CCEM1 B′** | v8's map family with EH2 (EM1-S1, m1–m2 repaired); EM2's lean (W3′ in full); EM6's lean (`ttt_split = person`, EM6-S1 repaired; `f = linear` full, `inner = fixed` and `complete` at the gate) | **131.1–245.9 (186.9)** | 7.8 | 243 / 299 / 374 | **10.1 / 12.5 / 15.6** | 170–492; 7.1–20.5 | **187.3** (131.3–246.3) |
| **CCEM1 B′ with g3** | B′ plus the coupling gate | **135.0–249.8 (190.8)** | 8.0 | 248 / 305 / 382 | **10.3 / 12.7 / 15.9** | 175–500; 7.3–20.8 | **191.2** |
| **CCEM1 A′** (for comparison) | EK2's coupling lean in place of EM6's lean | **138.3–261.1 (197.1)** | 8.2 | 256 / 315 / 394 | **10.7 / 13.1 / 16.4** | 180–522; 7.5–21.8 | **197.0** |
| **CCEM2** | v8.1 map family with EH2; EM2's lean (per-target code, `keep_ch`); EK2 coupling lean, strong arm at `ctx_other = inverse` | **138.3–261.1 (197.1)** | 8.2 | 256 / 315 / 394 | **10.7 / 13.1 / 16.4** | 180–522; 7.5–21.8 | **≈ 196.8** |
| **CCEM2 3′** | EM6's lean in place of the coupling lean; with g3 beside it | **131.1–245.9 (186.9)**; with g3 **135.0–249.8 (190.8)** | 7.8; 8.0 | 243 / 299 / 374; 248 / 305 / 382 | **10.1 / 12.5 / 15.6; 10.3 / 12.7 / 15.9** | 170–492; 175–500 | **≈ 186.7; ≈ 190.6** |
| **CCEM3** | v8's map family with EH2; EM2's lean (W3′, keep statistic as ruled); EK5's chain lean with the absence flow drawn, with EM4's J-b2 adder; EM3's AE stage-A gate; coupling and events gates | **152.3–287.7 (219.5)** | 9.1 | 285 / 351 / 439 | **11.9 / 14.6 / 18.3** | 198–575; 8.3–24.0 | **219.2** (152.3–287.5) |
| **CCEM3 without the AE gate** | as CCEM3 less EM3's AE adder | **148.4–281.5 (214.5)** | 8.9 | 279 / 343 / 429 | **11.6 / 14.3 / 17.9** | 193–563; 8.0–23.5 | **214.2** |

**Second table: what each EM critic's set trains, gates and draws** (facts from each critique; none chosen). The earlier eight sets' rows are v12 B.1's second table, with EL2 → EM2, EL6 → EM6 and EL3's stage A → EM3's lean H.

| Set | Trained to full runs in the first wave | Gated only | Principle 3's strong form in the first wave | Operator rows drawn and scored beyond the shared ones (singular evening, keep, floor and pull, K4, `cause_birth`) | Not in the first wave |
|---|---|---|---|---|---|
| CCEM1 B′ (and with g3) | S, C, C/slot, store gated, blind cells; EH2; EM2's three rows; EM6 main ×2 and `f = linear` ×1 | events (g4); EM6's `inner = fixed`, `complete`, blind; (g3) | EM2's strong row with W3′ (per-target code, `keep_ch = hers_R`); EM6 strong by the person split with W3′ | `drain_scope` live only (EM6); the absence flow not trained; `nonarrival` gate scale only | coupling (gated in the g3 variant), chain, events full, EM3–EM5 (CCEM1's second wave: EM3 lean H, J-b2 then J-ae′, EM5 lean without the long run, EK3 hosted) |
| CCEM1 A′ = CCEM2 | as B′ with EK2's coupling lean in place of EM6's | events (g4) | EM2's strong row; the coupling's strong arm (`regressor = inverse` ∧ `ctx_other = inverse`, W3′, `keep_ch = hers_R`) | as CCEK1; the absence flow not trained | chain, events full, EM3–EM6 (CCEM2's second wave: EM3, EM5, EM4 without the chain) |
| CCEM2 3′ | as CCEM1 B′ | as B′ | as B′; EM6's row "strong with `ttt_split = person` and W3′" | as B′ | as B′ |
| CCEM3 (and without the AE gate) | S, C, C/slot, store gated, blind cells; EH2; EM2's three rows; EK5's chain lean; EM4's J-b2 (seat-symmetric map) | coupling (g3), events (g4); EM3's AE stage A on the J-b2 checkpoint (the need-ablated head beside) | EM2's strong row with W3′ and the keep statistic through R; J-b2's strong row (his frames through the body's map); the AE act head reads code° | **the absence flow** drawn ½ per life with one draw for chain and body; `write_depth` (× 3); ϑ_N drawn **only at the AE twin**, labelled "proxy on Seamless" (gate scale) | coupling full, events full, EM5, EM6 |

**Reading the tables (facts, no ranking).**
- **Three EM sets coincide with earlier sets on blocks:** CCEM1 A′ = CCEM2 = CCEL1 A (197.1 on this footing); CCEM1 B′ = CCEM2 3′ = CCEL1 B (186.9). CCEM3's set is CCEL3 plus EM4's adder and EM3's AE adder (219.5), and equals CCEJ3/CCEK3's price within 0.3 with different blocks.
- **The critics' own figures differ from this footing by ≤ 0.6 central**, from three sources: CCEM1 booked EM6's lean gross of its phase 0 (20.8, not 20.35) and EM2's lean net of R only (19.9, not 19.7); every figure here adds v9's tests (0.3); rounding.
- **At κ = 1.6 the EM critics' sets run from 12.5 days (CCEM1 B′, CCEM2 3′) to 14.6 days (CCEM3).** The spans overlap widely; phase 0a narrows them.
- **Adders and substitutes, each priced alone** (data-centre central on v13's footing; home at κ 1.6; days at 1.6):

  | Change | Data-centre | Home | Days |
  |---|---|---|---|
  | store tier | +31.8 | 51 | 2.1 |
  | EH4-C pair; EH3 | +22.9; +14.8 | 37; 24 | 1.5; 1.0 |
  | EK5 chain lean (harness block) | +35.0 | 56 (61 at κ_chain 1.75) | 2.3 |
  | EM2 lean **in place of** EK4's join lean | +6.7 | 11 | 0.4 |
  | EM2 full (net of R and phase 0) **in place of** its lean | +30.2 | 48 | 2.0 |
  | EM3 lean H (gate) | +9.15 | 15 | 0.6 |
  | EM3 full (stages A and B, H and AE, net of phase 0) | +44.35 | 71 | 3.0 |
  | EM3 AE adder (stage A on J-b2 + the need-ablated head) | +5.0 | 8 | 0.3 |
  | EM4 adder (J-b2 + gate) **on a set with the chain primary** | +9.0 | 14 (16 at κ_chain) | 0.6 |
  | EM4 lean (without the chain in the set) | +18.2 | 29 | 1.2 |
  | EM5 lean without the long run; with long runs at both `gap_grad` arms | +31.7; +47.6 | 51; 76, **plus the fp64 term: ≈ +3–10 home hours per 1 % of frames routed to fp64** (κ_fp64 ≈ 7–17) | 2.1; 3.2 (+0.1–0.4 per 1 %) |
  | J-p2 (gate + full) | ≈ +8 | 13 | 0.5 |
  | EM6 lean **in place of** the coupling lean | −10.15 | −16 | −0.7 |
  | EM6 lean as an adder | +20.35 | 33 | 1.4 |
  | EK3 events hosted lean **in place of** the coupling lean | −18.9 | −30 | −1.3 |
  | EK3 standalone; both | +20.0; ≈ +44 | 32; 70 | 1.3; 2.9 |
  | EK2 full **in place of** lean | +43 | ≈ 99 (κ ≈ 2.3) | 4.1 |
  | chain full | +84 | 134 (147 at κ_chain 1.75) | 5.6 |
  | without the coupling (g3 instead) in a set that holds it | −26.6 | −43 | −1.8 |
  | two more strong-row seeds | +6.4 | 10 | 0.4 |

## B.2 Blocks on the EM files (data-centre, low–high (central))

| Block | v12 | **v13** | Source |
|---|---|---|---|
| H10 harness items (phase 0a and 0b tests inside) | 10.9–21.5 (16.2) | unchanged | EK6, EL1, EM1 |
| **v9's added tests** (covering and full P3 grids, departure tests, bites on flagged moments, memory conditions) | — | **0.2–0.5 (0.3)** | v9-1 to v9-14 |
| E₃′ evaluation | 10.4–20.5 (15.5) | unchanged | EK6 |
| P1 map family on v9, store gated, blind cells | 43.6–80.5 (62.0) | unchanged | EK1 |
| P2 EH2; P3 EH4-C pair; P5 EH3 | 42.7; 22.9; 14.8 | unchanged | EK6 |
| R pre-fit (d = 32), once per programme | 1.0–2.0 (1.5) | unchanged | v8-8 |
| H\*_gate | 0.5–1.0 (0.75) | unchanged | v8-2 |
| K2-lean (without R; `CovPrep`/`CovDown`; whitening) | 21.5–43.5 (30.5) | unchanged | EK2 |
| K3, K4, K5 blocks; g3; g4; g4s; flip per block | as v12 | unchanged | EK3–EK6 |
| **EM2 lean** (three rows; net of R and phase 0b) | EL2 18.5 | **14.05–26.5 (19.7)** | EM2 §10.4 |
| EM2 full (net of R and phase 0b) | EL2 49.2 | **36.55–66.0 (49.9)** | EM2 §10.4 |
| **EM3 lean H; AE adder; full** (net of phase 0b) | EL3 10; —; 36 | **7.0–11.4 (9.15); 3.9–6.2 (5.0); 36.0–54.0 (44.35)** | EM3 §9.3; CCEM2 |
| **EM4 adder (needs the chain primary); lean; full** (net of phase 0b) | EL4 8.7; —; 31.7 | **5.7–12.0 (9.0); 11.8–24.6 (18.2); 26.8–52.6 (39.7)** | EM4 §7.3 |
| **EM5 lean; lean without the long run; J-p1; J-p2** (net of phase 0) | EL5 25.7; —; 15.6 joint | **28.3–72.9 (47.6); 18.9–48.5 (31.7); 11–26 (17.6); 5–12 (8)**; home fp64 term per 1 % route share | EM5 §10; CCEM2 |
| **EM6 lean; full** (net of phase 0) | EL6 17.6; 34.6 | **14.2–28.3 (20.35); 33.3–66.7 (47.95)** | EM6 §9.2 |

## B.3 Run order, in one list (engineering, fixed)

1. **Phase 0a** (≈ 3–4 home hours): v8-1's 0a list with `nest.el1_0a`, `nest.em1_0a`, `harness.phase_imports`, `norm.masked_ln`, `names.aliases`, `rows.joint_cells` (the map family's five cells); `perf.card_timing` (κ̂ for S, C, C/slot, A0, GRU); `mem.reserved` with the allocator setting and `mem.display_guard`; `det.bitwise`; `iter.partner_changes`. **Output:** the card plan for the 0a types in both columns. Nothing is cut.
2. **GRU gate** (fixes β; two seeds give the borrowed SD for gate-scale choices).
3. **The map family's gate**, v9 against v8 (`nest.em1_0a`), and the hosted smokes of S, C, C/slot, A0.
4. **Freeze 1** (written to the run log before the first full run): Rule A's list and cells for the map family; the flip check's readings and where each choice can be read; κ̂ for the 0a types; T2's budget; the fidelity rule (B.8); **the EM critics' pick counts for cut step 10, or the operator's own order** (B.9).
5. **First full run: the map family's C/slot.** It arms the cut trigger.
6. **Phase 0b, field by field, in the card's slots between runs** (each ≈ 0.3–1 home hour, never on the critical path of a run in progress): R (with `decode.var_train_precision`), then events, then **Principle 3 (the covering grid; `nest.el1_p3`, `nest.em1_p3`)**, then the coupling (`nest.el1_overlap`, `coupling.info_ratio`), then vol × td (`voltd.floor_blend_continuous`), then the chain, then each hosted setting in the set (acts, body, path, ttt), each with `sing.bite_flagged` and `mem.pair_conditions`.
7. **R's pre-fit** (after 0b's R group; before any Principle-3 run). Alive checks N_eff ≥ 2, `psi.cap`, `psi.freeze`; `R.pre_hash` logged.
8. **H\*_gate** (after 0b's events group): fitted, frozen, hashed.
9. **J-a's head** (before the coupling's J-a arm).
10. **Gates, each only after its 0b group:** EH2's and EH4's C-pair gates; EH3's if P5 is in the set; the store gate; the coupling gate (g3, J-a as one arm); events (g4s, hosted); the join gate (EM2's rows, with the diagnostics `shared_masked`, `keep_ch = hers` and `keep_fc = code_his`); the chain gate; the model of the other's gates; the hosted new-field gates in the set (`ttt`, with the shrink rule's x fixed from its log; J-b2; path / J-p2, with the 2 % route-share trigger; EM3 lean H once its host checkpoint exists; J-ae′ once J-b2's exists); the gap-blind 2 × 2 cells. **Every bound at "off" is judged on flagged moments** (v9-11). A gate whose group has not passed is reported "not run: repair pending".
11. **Freeze 2, per field, before that field's first full run:** its Rule A list and cells; κ̂ for its run type; **the Principle-3 full grid on the frozen hash** (every strong-form field); for the path family, both `gap_grad` runs booked and `path_fp32_smax` fixed by its alive rule; for `ttt`, the shrink rule's x.
12. **Full runs** (C/slot already done): GRU; the map family (C, S, GDN-κ, the better GDN, EB1, ν = ∞); the gap-blind 2 × 2 cells; the bias run; EH2 (EH2, `cause_per = bin`, no births, prior-only); EH4's pair; EH3; EH5-P; the events main run where a full events run is in the set (its H\* replaces H\*_gate thereafter); **new-field blocks in the set:** the coupling; EM2's three rows; the chain; events hosted; the model of the other standalone; `second = ttt`; J-b2; the path family and J-p2 (both `gap_grad` runs); EM3 stage A (H on a trained strong C checkpoint; AE on J-b2's), then stage B; J-ae′; Mamba-2, GDN, TXL, WST. The K4 phase applies to streams born in each run's last 20 %.
13. **Seeds** (Rule A's first), then **long runs**; Rule A's choices; **the K4 flip check on every winner and every tie-break**; the fidelity reports (strong's price in two parts; the diagnostics beside); the gap-blind labels per floor level.
14. **Evaluation** on `eval_disjoint` test, after all selection on dev. EM3's D on 1 % of validation frames only, under `no_grad`, read by nothing.
15. **Second wave:** v12 B.3 step 15's order with B.2's names. A Principle-3 setting cannot enter it before R's pre-fit; events hosted cannot enter before an H\* exists; EM3 cannot enter before its host checkpoint exists; J-ae′ cannot enter before J-b2's checkpoint exists.

## B.4 Gate prerequisites per field (v12 B.4 holds; additions)

- **Every gate:** its phase 0b group passed on this card (`harness.phase_groups`), freeze 1, **`mem.pair_conditions` for its run type**, and **`sing.bite_flagged`** for every bound its setting has at "off".
- **Every Principle-3 arm:** `reading.shared`, `R.pre_hash`, `psi.freeze`, `p3.kappa_inverse`, **`p3.her_state` (covering grid at the gate; full grid before freeze 2)**, `p3.keep_stat_through_R`, `dec.her_targets_equal`, `dec.code_him_private`, `p3.her_rows_summaries` (all 14), `p3.price_split`, `decode.var_train_precision`.
- **Coupling:** v12's list, plus `coupling.info_ratio` logged.
- **vol × td:** `voltd.floor_mixed_miscal`, `voltd.floor_blend_continuous`.
- **Acts:** `p3.act_rows`, `em3.ss_fresh`, `em3.eps_moments`, `el3.closed_loop` at every drawn level (ϑ at J-ae′ only; `lived_share` at H), `host.acts_refuses_a0`.
- **Body:** `body.seat_symmetric`, `body.reset_birth`, `body.clock_row`, `body.alive_satiated`, `guard.body_window_realised` (hard in AE), the gate cap's bite on flagged moments.
- **Path, J-p2:** `path.s_birth`, `path.contraction_fp32` at the chosen smax, `path.fixed_point`, the route-share trigger, `chaintd.passive_lived` where × td is hosted.
- **ttt:** `ttt.step_alive`, `ttt.gn_nonexpansive` before the box, `ttt.jac_norm`, `p3.ttt_split_isolated` at every keep × criterion × hold, B-trust and B-box bites on flagged moments.
- Each EN owner's further list [P-ENn].

## B.5 `own.time`: the absence flow, the stance column, and `gap_grad`

### B.5.1 The absence flow (v12 B.5.1 holds; changes)

- **"Absence flow"** stays a labelled sub-row of `own.time`'s second ground. **Values: moves; only fades.** Drawn ½ / ½ per life, scored per cell, **settable live, no default.** None of its values is labelled default or chosen. Its u slot is named `u.absence_flow` (v9-2).
- **Per entrant where it is settable:** the chain (moves = Rule A's `gap_rates` ∈ {context, static}; only fades = `leak_only`); **EM4's body** (moves = `body_gap = rest`, **with the step over an absence at Δt^b = κ_u(Δ), the clock row's value**; only fades = `body_gap = held`); **EM5's path** (moves = rotation and fading on absence steps; only fades = the clock's skew part masked by ϖ on absence steps). Under J-b2, J-ae and J-ae′ **one draw per life** sets chain, body and act ring together (`absflow.one_draw`).
- **Sentences printed beside every result:** v12's two, plus "under `body_gap = rest` the body relaxes for κ_u(Δ), so `absence_clock = stopped` with 'moves' equals 'held' for the body" and "EM6's memory only fades, at rates read from the last context before the gap: the last pre-gap moment sets the whole absence's rates" (placement fact).

### B.5.2 Per-entrant stance column (placement facts by construction; changes to v12 B.5.2)

| Entrant | Stance during an absence, by the lines as written | Settable? |
|---|---|---|
| EH1-S; EH1-C, C/slot, td-C; EH2, EH3; vol; coupling; events; model of the other; `key = inverse` join; EM2's three rows | as v12 (S moves; the others fade; the model of the other moves; EM2 the host's) | no |
| chain (EK5) | both | **yes** |
| **EM3 (`acts = efference`; H)** | nothing of its own carried (the act ring is masked at a gap); the host's stance | no |
| **EM3 AE / J-ae′** | the chain's and the body's, by one draw | **yes (one draw)** |
| **EM4 (body; J-b1, J-b2)** | rest (moves, for κ_u(Δ)) or held (only fades) | **yes** |
| **EM5 (path; J-p1, J-p2)** | moves (rotation and fading) or only fades (ϖ) | **yes** |
| **EM6 (`second = ttt`)** | fades toward W₀ only; "moves" not representable; rates from the last pre-gap context | no |
| any entrant at `gap_carry = blind` | its clocked stance at Δt_blind (a baseline; in EM5 it equals the stopped clock) | — |

### B.5.3 `gap_grad`: a labelled sub-row of `own.time`'s first ground (the path family only)

- **Values: `through`, `stopped`** (EM5's names; v12's `sg` is an alias). Run-level, both trained to full runs, both checkpoints kept, settable live by checkpoint, no default; never drawn per life in a full run, never adopted by loss, never chosen by Rule A.
- **Gate runs draw it ½ per life to choose engineering arms only**, labelled so; `own.gap_grad_runlevel` applies to full runs only (CCEM2 item 12).
- **Labels:** v12's two, plus (CCEM3 §2.1 m3) "on the `through` checkpoint, raw / warped / stopped differ on carried content mainly through the floor"; carry curves printed per (`absence_clock` × checkpoint).

## B.6 Rule A v13 and the K4 flip check

v12 B.6 holds. Changes: `own_src` and `ring_src` (acts) join the hosted arms, at gate scale, on held-out free-running self-likelihood with v8's L_pred within tolerance; `floor_blend`, `path_fp32_smax`, `ttt_shrink`, `ttt_order`, `rdag_jac`, `norm_mask`, `ss_draw` are engineering, never Rule A. **Never in Rule A:** `p3_form`, `dec_code`, `keep_ch`, `keep_fc`, `rows_other`, `mark_input`, `body_map`, `partner_typing` (fidelity); `body_form`; ϑ; `lived_share`; `own_typing`; `twin_draw`; `body_own`; `gap_grad`; the absence flow; `drain_scope`; `self_nonarrival`. Cells: v12's, with the joint (pull, floor) row's eight cells in the path family (v9-14).

## B.7 `seek.forecast`: the route registry (v12 B.7 holds; added)

**No entrant scores, ranks or chooses an act.** Every guard carries the label **"encodes no act path; broader than off; not the record's direct-effect form,"** except E1, labelled "direct-effect contrast on her state (the ingredient of off's score; nothing scores); computed; consumed by nothing". A route that an entrant's file does not list is a compliance failure. v12's rows (E1–E8, B1–B7, P-a–P-d, T1–T5, D12–D15, R8-k) hold.

| # | Route | Entrant | Test |
|---|---|---|---|
| **D16** | code• (his-target code, carrying his stored raw values at `strong`) exported to any reader | P3 (EM2) | `dec.code_him_private` |
| **D17** | the keep statistic evaluated at a candidate frame of hers | P3 | `keep_flag` takes recorded caches only; no public caller |
| **D18** | decode floors and J₀/J_k diagnostics at candidate inputs | P3 | evaluation module only |
| **D19** | R evaluated at a forecast of him inside the keep flag (`keep_ch = hers_R`) | P3 (v9-1) | `guard.keep_R_forecast_only`: R called in `keep_flag` only on his recorded frame and on the forecast of him from code°, under no_grad; never on a frame of hers; consumed only by the flag |
| **E9** | the common draw (implied ε re-used in the twin) | acts (EM3) | `guard.em3_draw` (extended: never in scheduled sampling) |
| **E10** | the read at a counterfactual deficit (AE twin at δ⁰ = 0) | acts | `guard.ae_read_twin` |
| **E11** | her body step at a counterfactual frame of hers | acts | `guard.ae_body_doors` |
| **E12** | a value on D (the deficit on D's arms) | acts | `guard.ae_no_score` |
| **E13** | generated frames in her context (`own_src`) reaching his forecast | acts | `guard.em3_sched` (fresh draw; never into ζ) |
| **E14** | the EMA target copy | acts | `guard.em3_target` |
| **B8** | the need-free read (δ⁰ ≡ 0) | body (EM4) | `guard.body_need_free_only` |
| **B9** | the window recompute fed anything but buffered realised ĝ | body | `guard.body_window_realised` (hard in AE) |
| **B10** | gradient from the body into an act head; her act's effect on ζ used as a value | body | `body.act_detached` |
| **B11** | R† on a candidate frame to feed the body | body | `guard.reading_callers` |
| **P-e** | the absence step under the other absence-flow value or `gap_grad` checkpoint, run to compare forecasts | path (EM5) | `guard.path_flow_counterfactual`; `guard.gapgrad_no_select` |
| **P-f** | the read at a substituted running scale | path | `guard.no_scale_override` (ŝ has no public setter; the birth start reads the buffer only) |
| **T6** | `ttt`'s directional derivative reused along a chosen weight direction | ttt (EM6) | `guard.ttt_jvp_private` |
| **T7** | R† on a substituted reading (`complete`) | ttt | `guard.ttt_rdag_caller` |

**Handle rows (not proposed, not wired), each at `seek.forecast` / L27:** as v12, plus D16–D19, E9–E14, B8–B11, P-e–P-f, T6–T7. **The "on" form of `seek.forecast` is not representable in any entrant** (a placement fact, labelled). [P-ENn] for any route EN2–EN6 add.

## B.8 One fidelity rule for every Principle-3 arm (v12 B.8 holds; W3′)

| Arm | Strong form (the live arm under the record's scope) | Weak form | Broader, booked beside | Diagnostics (gate, never adopted) |
|---|---|---|---|---|
| coupling `regressor` | `regressor = inverse` ∧ `ctx_other = inverse`, W3′, `keep_ch = hers_R` | `projection`; or "weak form (inverse regressor, raw context)" | coupling `complete` | `keep_ch = hers` |
| the join / EM2's rows | χ = 0 ∧ `ctx_other = inverse`, κ mask, **W3′: her rows only in P_m and all 14 summaries; `dec_code = per_target`; `keep_ch = hers_R` with `keep_fc = code_her`** | χ = 1 | `complete` (his rows as readings, decoded by R†) | `shared_masked`; `keep_ch = hers`; `keep_fc = code_his` |
| events hosted under `ctx_other = inverse` | his marks out of x; κ by `p3.kappa_inverse`; `mark_input = reading` at J-a strong | as written | — | — |
| EM3's act head | reads code° (W3′) | reads r unmasked | reads r from a `complete` host | — |
| EM4's body | his frames through the body's one map on both seats (`body_map`) | raw on both seats | = strong for the body | `body_map = asym` (test path) |
| EM5's path | `path_other = inverse` ∧ `ctx_other = inverse`, W3′ on c | `raw` | — | — |
| EM6's `ttt` | **strong with `ttt_split = person` and W3′** (keep (n)'s ω through `keep_ch = hers_R`) | `shared` exists only at weak | J-tp (EM6 × `complete`, per-target code) | — |

- **The live arm under the record's scope is `strong` with W3′.** `complete` is booked to full runs where a set books it and reported beside `strong`, labelled "broader than the record's scope on the value route". Making `complete` the live arm would widen a decided Principle's scope; that is the operator's (context note at the final training set). If `strong` is not implemented, `weak` stands, labelled; `complete` does not replace it.
- **Placement sentence beside every strong row** (CCEM3 on EM2, m1): "his raw stored values shape the read's weights in training only, through code•, as every recorded partner does; live, code° and every reader are functions of her rows and R".
- Each strong row's price against weak is printed in two parts (s_val-dec on his targets, now non-zero by construction, and on hers); "her body in training is the population of recorded self-seats" beside every Principle-3 price and beside the window decode floor.
- Person asymmetry under strong and complete is tested (`p3.person_asym`).

## B.9 The cut rule (engineering; fixed)

**Trigger:** v12 B.9 holds (armed after the map family's C/slot full run; T1 timing, T2 calendar; κ̂ per run type from phase 0a or the field's 0b). **Added: the path family's route-share trigger** (> 2 % on the gate) stops the path's full runs until re-priced (v9-8).

**Cut order (changes to v12):**
1. through 8: as v12.
9. **Lean forms, block by block,** lowest count first, new-field blocks first among equals: K5 full → lean; K4 → lean; K2 full → lean; K3 both → hosted → hosted lean; **EM2 full → lean; EM3 full → lean H (and the AE adder); EM4 full → lean or adder; EM5 lean → without the long run; EM6 full → lean**; then P3 → P3-lean; P5; P4; P1.
10. **One pick moves to the second wave:** the pick with the fewest first-wave picks among **the latest completed critique round at freeze 1** (round EM's critics unless round EN's complete first). Ties go to the larger central cost, then to the pick later in the run order. **P1 is never moved. A moved block takes with it every block that needs its checkpoint** (dependency closure: moving the chain lean moves EM4's adder and EM3's AE gate; moving EM4's J-b2 moves the AE gate), and the log names them all. Labelled "engineering".
    - **The log names every operator row (or labelled sub-row) that would lose its only trained form** with the moved blocks, before the move.
    - **If the operator states his own order among the picks of his chosen set, that order replaces the critics' counts.**
    - *For illustration only, on the EM critics' picks* (CCEM1's B′ as its pick, A′ counted as an alternative; CCEM2's set as its pick, 3′ an alternative; CCEM3's set with its AE gate counted as a gate): P1 three, P2 three, EM2's lean three, EK2's coupling lean one, EM6's lean one, EK5's chain lean one, EM4's adder one, EM3's AE gate one. Every other block has none. So any block with none moves first; then, among the ones, the chain lean (35.0, taking EM4's adder and the AE gate with it) before the coupling lean (30.5), then EM6's lean (20.35); among the threes, P2 (42.7) before EM2's lean (19.7); P1 never moves. The log would name the absence flow and ϑ_N's only site when the chain lean moves.

**Never cut** (v12 B.9 holds) adds: the Principle-3 full grid before freeze 2; `sing.bite_flagged`; both values of the absence flow where hosted; both `gap_grad` runs where the path family is in the set; the departure tests; the diagnostics `shared_masked`, `keep_ch = hers` and `keep_fc = code_his` at gate scale wherever a strong row runs.

## B.10 The configuration table (v13): every switch on the operator's open list, one row each, all levels, none labelled default or chosen

"No place" means that no entrant has a quantity the switch could act on. A placement is a fact about where a switch could act, never a realisation. **Sub-rows are labelled sub-rows of existing switches and are never new operator questions:** `write_depth` (erasing or overlaying); `drain_depth`, `drain_expectation`, **`drain_scope`** (`mourn.drains`); `nonarrival` (`omission.stings`); the absence flow (`own.time`'s second ground; `body_gap` and the path's ϖ are its values in those entrants); `gap_grad` (`own.time`'s first ground; path family only; run-level); `gap_rates` is an engineering arm inside "moves"; `leak_only` is a value of the absence flow.

Section references are v10's (EK6) unless marked. **EM2–EM6 entries are as hosted in v9 (v9-6 to v9-10, v9-15) and are [P-ENn] where EN2–EN6 may restate them. This file decides none of these switches.**

| Switch | Levels (as recorded) | Map family, EH2–EH5 (as written) | EK2–EK5 hosted in v9 | EM2–EM6 hosted in v9 ([P-ENn]) | Training |
|---|---|---|---|---|---|
| **The singular evening: `innovation_bound`** | off; learned; dilute at 8, 4, 2; `discount` at ℓ (labelled, not drawn) | ς or the clip; on hosted event rows the Bernoulli scale | coupling π and H_ℓ (after whitening); events content; model of the other ρ_ℓ and the slot box at every level, "off" included (EK4's fallback label printed); chain increment and h | EM2: levels in reading coordinates on his rows at `complete`. EM3: the written act passes v9's bounds. EM4: r_b a timescale bound at every level. **EM5: q_max removed; at "off" a moment's own write is linear in the moment; G5 line printed: "at off and learned one moment's lived change displaces older content without bound; at dilute ℓ the clip bounds it", with the displacement bite; the label "the read scale adapts to large held content over its half-life; it does not shrink one moment against other held content"; the lived-change write's saturation a_q/λ_q if EN5 keeps that form.** EM6: B-trust and B-box. **Every bound's bite at "off" is measured on flagged moments; > 1 % ⇒ raised and re-gated, or the row printed "bounded on <object> at <bound> for this setting" (v9-11)** | drawn, 0.2 each |
| **`keep_singular`** | unset; level {low, mid, high} × budget {small, mid, large}; criterion {common, own}; `keep.decay` {ages, exempt}; hold {off, on}; sub-rows | v9 §6.2 | coupling: hold, exempt not implemented; events: ∅ never in the keep statistic; model of the other: hold, exempt not implemented; chain: implemented | EM2, EM3: the host's. EM4: no kept object. EM5: not representable (no store); scored on the dilute side and off only; J-p1 hosts the keep rows. **EM6: keep (n) only, per person; ω through `keep_ch`; hold and exempt not representable (labelled)** | drawn |
| The keep criterion (a column of the singular evening) | common; own | as v12 | per entrant | **Under `strong` and `complete`, `common` reads her channels plus his surprise in her body's coordinates (D19), so it keeps the meaning it has under `weak`; label: "under strong and complete, his part of the common statistic is read through her body map"; `keep_ch = hers` reported beside as "broader than Principle 3". Results per `p3_form`, never pooled (G4).** EM3: `own` on her rows reads y°: per ϑ level (AE) or per `lived_share` level (H). EM6: per person | ½ / ½ |
| `keep_vs_drain` | exempt; reaches | live only | events, chain held units; coupling, model of the other: no kept object | EM2, EM3: the host's; EM4, EM5, EM6: no kept object | live only |
| **Any permanence floor** | none; 1 per week; 1 per day; 1 per hour. **Columns:** half-life (none / 116 h / 16.6 h / 0.69 h); one-month retention (1 / 0.014 / 9·10⁻¹⁴ / ≈ 0); one-year (1 / 2·10⁻²³ / ≈ 0 / 0); **beside them, for the path family: the running scale's half-life (10 lived minutes, pre-registered, never chosen) and the visibility window after a 1-h / 1-day / 1-week absence (1 per week: ≈ 0.1 / 2 / 14 lived min; 1 per day: ≈ 0.6 / 14 / 101; 1 per hour: ≈ 14 / 346 / 2,424)** | S's elastic rate floored (`uniform`) | on the real Δt under `blind` | EM5: r_min in λ_c on the real Δt; λ_min = 10⁻⁶ on non-clock channels printed beside (never on the clock); `path.floor_visible` at 10 and 60 lived minutes after a return and a 1-hour scale contrast (gate diagnostics, never adopted). EM6: per-unit decay floored on the real Δt; function-space columns ("small-departure heuristic; the ceiling ρC(Δ) is the guarantee"). EM4: ζ is not held content, not reached; r_lo is a speed bound, not a floor. EM2, EM3: the host's | joint row (next) |
| `keep_vs_floor` | exempt; reaches | v9 | coupling reaches only; model of the other not implemented | EM2, EM3: the host's; EM4: not reached; EM5, EM6: no kept object | drawn where both set |
| **The prior pull on means** (the joint (pull, floor) row) | on; off. **Cells:** (on × each floor level) and (off, none) everywhere; **(off, floor > 0) in the path family only** | `pull_means`; (off, floor > 0) not representable: raises | drawable in coupling, events, chain; model of the other on β only; (off, floor > 0) raises | **EM5: π_pull's relaxation toward ẑ_c; pull off makes a_c = 0; (off, floor > 0) defined: the floor fades the path state toward its origin, the read's population point, at r_min; drawn [P-EN5 for its meaning under EN5's a_c]. EM6: pull off sets the per-unit rate to 0 ("forgets only by overwriting" at floor none, labelled); (off, floor > 0) raises, labelled "not representable in `ttt`" [P-EN6]. EM4: not reached** | **five cells at 0.2 each; in the path family eight cells at ⅛ each** (engineering) |
| **Erasing or overlaying** | erase; overlay; "keep an archive when absorbing" (named) | store records, `cause_birth` | coupling, events, model of the other erase only; chain by `write_depth` | EM2, EM3: the host's; EM4: not representable; EM5, EM6: erase only (labelled; EM6's store join shown, not booked) | — |
| ↳ **`write_depth`** | top; all; learned | — | chain | J-b2, J-ae, J-ae′, J-p2 inherit the chain's row | drawn ⅓ each, lifetime |
| **`cause_birth`** | learned; erase; overlay at A_rel (scored at 10⁻³, 1/16, ¼, 1); diagnostic cell beside | EH2, EH3 | no place in any new field | no place | 0.3 / 0.3 / 0.3 + 0.1 |
| **K4 and its readings** | D172; (i); (ii-a); (ii-b); (iii)-kept (narrower); (iii)-excluded (faithful on data); (iii) targets-only (not drawn); broader: rates, recall, codes, retention masked; `k4_evidence`; `k4_words_input = off`; `k4_write[words] = 0`; `k4_pretraining_scope`; `k4_scope`; `k4_write` per group {0, ½, 1} at shares (0.4, 0.2, 0.4) | v9 §6.5 | as v12 | EM2: his covered groups zeroed in v before R (in the keep flag's R calls too). EM3: credits none of her acts; the ϑ correction from write copies; under (iii)-excluded ϑ has no effect (labelled). EM4: his covered groups leave her body's intake at `k4_write`, labelled "broader than (i) on the rate part". EM5: η on his increments, lived change and validity time. EM6: m with `k4_write` in the inner loss | K4 phase; bias run; **the K4 flip check, on winners and tie-breaks, chooses no reading** |
| K4's word clause | w-L; w-V (both met at factor 1); factor 0 the broader third reading | every entrant | every entrant | every entrant; EM2's `words_other = absent` labelled "factor 0" | — |
| **K4b** | as recorded; replaced by D172 | as `k4_write` at 0 with his groups still conditioning c | coupling: conditioning under (i) | EM4: his seat's ζ¹ conditions only; EM5: strict readings zero his covered groups in z while his frames still condition c | as `k4_write` |
| **ϑ_N** | realised; need-free; mix | no effect | no effect | **EM3: its site is the write of her own rows, read only where `twin = need_free` (J-ae, J-ae′): the argument is what her present need put into an act, exactly zero at satiation. Under H (no body) there is no site; the lived-state proxy is the engineering code `lived_share` (gate and stage-B scale only, never settable live, never reported against ϑ_N); on an H host live, `lived_share = 1`, labelled.** Typing is the search's (`own_typing = typed`). Placement sentences: "her body is moved by what she did at every level; the body holds no record of acts, so this is outside the switch" (with the `body_own = typed` diagnostic beside); under J-ae′ "his body, as she models it, receives her acts as remembered (typed)". EM2, EM4–EM6: no effect | drawn per stream at the AE twin, labelled "proxy on Seamless"; settable live; no default; never adopted by loss |
| **`own.time`** (first ground: the clock) | `absence_clock` raw / warped / stopped; `.sensed` raw / clock; `gap_replay` {0, ¼, ½, 1} | Δt in every forget | Δt in every forget; stance per entrant (B.5.2) | **EM4: the body's step over an absence at κ_u(Δ).** EM5: κ_u(Δ) on the absence step is the only door; label "absence clock trained at raw only; warped and stopped are reached live without training". EM6: Δt in the floor and learned factors; stopped ↦ no decay | raw; budget drawn |
| ↳ **absence flow** (sub-row of the second ground) | **moves**; **only fades** | — | chain: moves = `gap_rates` {context, static}; only fades = `leak_only` | EM4: rest (moves, for κ_u(Δ)) / held; one draw per life with the chain under J-b2, J-ae, J-ae′. EM5: only fades = ϖ masks the clock's skew part on absence steps. EM6: fades only. EM2, EM3 (H): the host's | **drawn ½ / ½ per life; scored per cell; settable live; no default** |
| ↳ `gap_rates` (engineering arm inside "moves"; chain only) | context; static | — | chain | — | Rule A at the raw clock, per floor level |
| ↳ **`gap_grad`** (sub-row of the first ground; path family only) | through; stopped | — | — | EM5: the absence step's gradient into the clock generator kept or stopped; label "on the `through` checkpoint, raw / warped / stopped differ on carried content mainly through the floor"; gate runs draw it ½ per life for engineering arms only (labelled) | **run-level in full runs: both trained, both checkpoints kept; settable live by checkpoint; no default; never adopted by loss** |
| **`mourn.drains`** | `partner_drain` none / configured rate / full; scopes per entrant | §6.5 | §6.5 | EM2: his reading rows drained, R never. EM4: ζ⁰ never drained; ζ¹ carries to the next partner (placement). EM5: one joint state, a drain reaches everything lived with him (mixed object). EM6: see `drain_scope` | not drawn |
| ↳ `drain_depth` | all (neutral); top (narrower) | — | chain | J-b2, J-ae, J-ae′, J-p2 inherit | live only |
| ↳ `drain_expectation` | yes (neutral); no (narrower) | — | EJ4 | — | live only |
| ↳ **`drain_scope`** (labelled scope sub-row; `ttt` only) | **both networks (neutral under `partner_maps = per partner`); his network only (narrower)**; under `partner_maps = one` both are mixed objects (labelled) | — | — | EM6 (CCEM3 ruling 9) | **live only; not drawn; no default** |
| **`partner_maps`** | one; per partner | §6.3 | §6.3 | EM5: a host-side stash (4 KB); EM6: one W per dyad, per partner an input slot; EM4: no reset at a new partner | by `iter.partner_changes` |
| **`omission.stings`** (results per K4 reading, never pooled) | off / on; stance rows | no row; written by construction through feature innovations (not separable) | events: evidence and beliefs always; written state through `nonarrival` | EM2: at `complete` the drawn row acts on a change in her rendering of him; per `p3_form`, never pooled. EM4: his absence can move her body by learning; not separable. **EM5: writes by change, not prediction: only "off" representable for feature channels; any future innovation-driven increment is booked as a labelled arm with the placement "would make non-arrival written by construction", never chosen by loss alone.** EM6: written by construction. EM3's `self_nonarrival` is her command's, outside this switch | `nonarrival` drawn |
| ↳ **`nonarrival`** (events only) | off; on with the present clock; on with the session clock; her mark a reported arm | — | §6.1 | per `p3_form` under EM2 | ½ / ¼ / ¼ |
| **`ache.ages`** | urgency grows with how long a deficit lasts / does not | **no place** | **no place**; placement fact: in the chain kept but unheld content ages on its kernel | **no place** (EM4's δ reads the present ζ and its forecast, never the deficit's history) | — |
| **`seek.forecast`** | off (the separable or interventional direct effect); on (the total effect) | **no place**; R1–R6 guarded | **no place**; R7–R10 and v11's routes guarded | **no place.** EM3 computes D (E1) on validation only, read by nothing; AE's D has a body part Δζ⁰, and E12 forbids any score; EM4 keeps acts from being valued by their effect on her body, labelled "broader than off". The "on" form is not representable anywhere. Routes through D19, E14, B11, P-f, T7 guarded (B.7) | — |
| **L25, L27** | as recorded | **no place**; handle rows at L27 | **no place** | **no place**; handle rows at L27 | — |
| **`hostile.binds`** | off / on; scope clauses | **no place** | **no place** | **no place** | — |
| **`bond.any`** | off / on | **no place** | **no place** | **no place.** Placement fact (EM4): no variable is the bond; any of his channels may become an intake by learning; under strong only through her body map | — |
| **`detach`** | off / on; readings | **no place** | **no place**; three candidate placements recorded, none chosen (as v12) | **no place** | — |
| **`letgo.operator`** (and `letgo.floor`) | off / on | **no place** | **no place** | **no place** | — |
| **`protest.valued`** | off / on | **no place** | **no place** | **no place** | — |
| **`attn.feeds`** | off / on | **no place** | **no place** | **no place.** Placement fact (EM4): his head channels enter the body's intake like every other channel, under strong only through her body map; an input mask on his reading's head part into a body variable's intake is where this switch would act, if a probe ever identified a social-need-like variable; not wired | — |
| **`disclose.valued`** | off / on | **no place** | **no place** | **no place** | — |
| **K9 / Q36**; **`send_snippets`** | as recorded | untouched | untouched | untouched | — |
| **Habit exponents** | each open, no value | **no place** | **no place** | **no place** (not mapped onto ϑ, `lived_share` or any typing flag) | — |
| **Guests' templates** | as recorded | no enrolment; placement `partner_maps` | **no place** | **no place**; a guest would be read through the same R (placement) | — |
| `depth.zero_sum`, `depth.falls`; `hurt.avoid`, `repay.binds`, `words.return`, `favour.charge`; G.reference, G.clock, visible flush, holding-primes; the not-harm test's strictness; AB4's return window; the 2 % lever bar; the closing certainty; the four "may he feed her" questions; IS-9's "world"; LOW-PAST | as recorded | **no place** | **no place** | **no place** | — |
| Whether a first experiment is allowed (round AL) | the operator's | the 2026-12-21 decision names the home desktop; this harness is what would run | — | — | — |
| **The final training set** (a recorded decision point, not a switch; S0, Q16) | B.1's sets (v13), full or lean, with or without the store tier and any new field | priced, none chosen | priced, none chosen | priced, none chosen. **Context only:** under the record's scope `strong` with W3′ is the faithful Principle-3 form; `complete` is broader; booking `complete` as the live arm would widen a decided Principle's scope, which is the operator's | — |

**Labels added in v13 to rows above:** the singular evening (bites on flagged moments; EM5's G5 line and scale label; q_max removed); the keep criterion (through her body map under strong and complete; `hers` broader; per `p3_form`); the floor (running-scale columns; visibility window); the joint row (the (off, floor > 0) cell drawn in the path family, labelled elsewhere); ϑ_N (read only at the need-free twin; `lived_share`; the two placement sentences); `own.time` (κ_u reaches the body; `gap_grad`'s names and labels; EM6's last-context placement); `mourn.drains` (`drain_scope`); `omission.stings` (EM5's innovation paths); `seek.forecast` (AE's body part; EM4's "broader than off").

### B.10.1 Switches with no place in any setting (kept)

v12 B.10.1 holds verbatim. **No place in v9 (EM2–EM6 hosted included):** `hostile.binds`, `bond.any`, `detach`, `letgo.operator` (and `letgo.floor`), L25, L27, `protest.valued`, `ache.ages` (beyond `keep.decay`), `omission.stings` (outside events), `attn.feeds`, `disclose.valued`, K4b beyond conditioning, K9/Q36, `send_snippets`, the habit exponents, guests' templates, and the further no-place rows above. **`rows.no_place`** checks that none has a config entry, slot, flag or code path in any entrant in a set; `omission.stings`'s one hosted sub-row is whitelisted by name. **Two headings are kept apart** (CCEM3 on EM4 §9.2): "the record's no-place list (kept)" and "rows that act on the host, not on a hosted module (placement)"; a module that lacks a row never removes the row's place on its host.

## B.11 Logs (decide nothing; v12 B.11 holds; added)

- Principle 3: `p3.her_state`'s maximum finite difference per input, per cell (covering and full); s_val-dec on his targets and on hers; the diagnostics' prices (`shared_masked`, `keep_ch = hers`, `keep_fc = code_his`); the share of moments whose keep flag changes between `hers_R` and `hers`.
- Bites at "off": per bound, the share of flagged moments on which it binds, the mean shrink factor there, and the share of all steps beside it.
- vol × td: `voltd.slot_staleness`; the share of slots below n_min(c̄_r − 2) (where the blend can bias).
- Coupling: `coupling.info_ratio` per step with J > 1.
- Acts: ε's clamped share and moments; `lived_share` and ϑ draws per stream with their host (`twin`) printed.
- Body: k̂·L_b per variable with the label below 0.05; ξ − ζ* drift on variables satiated > 99 %; ζ⁰'s staleness; the gate cap's bite on flagged moments.
- Path: the fp64 route share per bucket and the spill count; ŝ's start against its running value at birth; the contraction guard's bite; the displacement bite on flagged frames; the visibility window measured at 10 and 60 lived minutes.
- `ttt`: the residual ratio per person; shrink events; B-trust and B-box on flagged moments; the function-space share outside [ρ², ρ].
- Memory: the measured reserved ratio and headroom per run type under its named condition.
- The cut log: for every candidate move, the dependent blocks and the operator rows that would lose their only trained form.

## B.12 Every objection the EM critics made against EM1, with the repair and where it sits

### B.12.1 CCEM1 (mathematics)

| # | Objection | Repair in v9 / v13 | Where |
|---|---|---|---|
| 1 | **EM1-S1 (serious):** v8's strong form misses r10 (the common keep statistic pools his raw surprise into her rows' confirmation count), so `p3.ctx_rows` fails at keep (n) × common; v8-6 zeroes his Π blocks for every target (EL2's `shared_masked`), over-closing and inflating strong's price; identity 34 stated for one decoder code | EM2's W3′ in full as `p3.mask_him`: (a) her-rows summaries, (b) `dec_code = per_target`, (c) `keep_ch` (in the form CCEM3 ruled: her channels plus his surprise through R, D19, with the forecast of him from code° so the defining test passes); `p3.her_state` over her rows' (M, Λ) and every exported reader, at every singular-evening, keep × criterion × hold, floor and K4-phase cell; identity 34′ restated per target; `shared_masked` kept as a priced diagnostic | v9-1; v9-16; §A 2.4; B.4; B.8 |
| 2 | (same, for EM6) the keep statistic reaches EM6's step weight | ω under keep (n) reads `keep_flag` with `keep_ch`; `p3.ttt_split_isolated` at every keep × criterion × hold | v9-1 (c); v9-9 |
| 3 | EM1-m1: the whitening label "exact to the white-noise overlap model" holds at λ = 0 only | "exact to the shrunk overlap model (λ = 0.1)"; overstatement ≤ J/((1 − λ)J + λ), 1.08 at J = 4; `coupling.info_ratio` log | v9-13; B.11 |
| 4 | EM1-m2: the slot ratio's fallback is a step function in the visit weight; the slot ratio goes stale under key drift | shrinkage blend c̃ = (n_k c̄(k) + n_min c̄_r)/(n_k + n_min), continuous; identity 23⁗ (exactly unbiased once n_k ≥ n_min(c̄_r − 2)); `voltd.slot_staleness`; `floor_blend` with v8's form as the bit-for-bit path | v9-12; §A 2.4 helper |
| 5 | EM1-m3: the [P-EMn] figures must be the owners' with the recounts; the interface hosts EM4's seat-asymmetric ĝ and EM3's own (1·b), which must become one line | every EM figure with CCEM1's recount and the repaired count (J-ae′ 844; EM4 624/590; EM5 304; EM6 352/562) in v9-15; `body_map` ∈ {rdr, reading} on both seats, `asym` a test path; J-ae′ hosted on EM4's line with the typed partner slot | v9-6; v9-7; v9-15 |
| 6 | EM1-m4: the budget's pending items (EM2 19.9, EM3 9.6 / 5.0, EM4 18.5 / 9.0, EM5 48.5 / 32.6, EM6 20.8) | B.1 re-summed on the EM owners' figures on one footing (EM2 19.7 and EM6 20.35 net of phase 0, which H10 carries; differences from CCEM1's figures printed) | B.1; B.2 |
| 7 | Ruling R9 (9J + 1 correct and attained) | kept; no change | v8-3 |

### B.12.2 CCEM2 (trainability on the home card)

| # | Objection | Repair in v9 / v13 | Where |
|---|---|---|---|
| 1 | `nest.el1` in 0a touches 0b code (coupling, Principle 3) and a v7 reference not yet coded, so 0a can block the run it was staged to free | `nest.el1_0a` in 0a (S, C, C/slot, A0, GRU only); `nest.el1_overlap`, `nest.el1_p3` in 0b; the same split for v8 (`nest.em1_*`); `harness.phase_imports` | v9-3; B.3 |
| 2 | The table carries EL prices that the EM files re-priced; EM4's adder is conditional on the chain primary | every block at the EM owner's figure; EM4's adder marked "only on a set with the chain primary", its lean beside | B.1; B.2; v9-15 |
| 3 | Item 1: one masking form with `dec_code`; `keep_ch` missing | `dec_code = per_target` and `keep_ch` in the `p3_form` bundle | v9-1 |
| 4 | Item 2: three names for one function | `p3.mask_him` canonical; aliases; `p3.her_state` replaces `p3.ctx_rows` | v9-2 |
| 5 | Item 3: LN over unmasked entries (EM3) against full-width LN (EM1) | one rule, masked LN; full width the empty-mask case; `norm.masked_ln` both ways | v9-4 |
| 6 | Item 4: EM6 keeps the shared-mask cost at `complete` | EM6's `complete` (J-tp) books `per_target` | v9-9; B.8 |
| 7 | Item 5: EM3 refuses A0 as a host; EM1 books A0 + acts | A0 + acts dropped; `host.acts_refuses_a0` | v9-5; §A 3.3 |
| 8 | Item 6: `own_src` missing from Rule A; `theta_scope` against `own_typing`; `read_at_prior` against `read_at(prior | delta0_zero)` | `own_src`, `ring_src` in Rule A; `own_typing` canonical; `read_at` an enum {prior, delta0_zero, w0} | v9-2; v9-6; B.6 |
| 9 | Item 7: `body_input` withdrawn by EM4 into the bundle | `body_input` a read-only alias of `p3_form` | v9-2 |
| 10 | Item 8: the absence-flow slot misnamed `gap_rates` | `u.absence_flow`; `gap_rates` only the arm inside "moves" | v9-2; §A 2.3 |
| 11 | Item 9: AE's (1·b) reads R on both seats; EM4 feeds ĝ; EM3's gate unbounded | AE takes EM4's body line, seat-symmetric by `body_map`, with EM4's bounded gate and the variance floor after it | v9-6; v9-7 |
| 12 | Item 10: `own_src = sched_ctx` feeds generated frames into her body against EM4's B9/B10 | generated frames reach the reading and context only, never ζ; B9 hard in AE | v9-5; B.7 |
| 13 | Item 11: EM5 differs in four places (z ⊘ ŝ; fp32/fp64 routing; w(κ); `gap_grad` names) and q_max is still cited | EM5's forms taken; q_max dropped from B.10; `path_fp32_smax` ∈ {3, 6} by the alive rule | v9-8; B.10 |
| 14 | Item 12: `own.gap_grad_runlevel` refuses EM5's gate draws | the test applies to full runs only; gate runs log the per-life label | v9-8; B.5.3 |
| 15 | Item 13: EM6's `gn_line` and trust region against EM1's power iteration; test names; missing per-person `singular.py`, step heads, T6–T7 | EM6 §10 as written; `ttt.step_alive` canonical; per-person `singular.py`; T6–T7 | v9-9; v9-2; B.7 |
| 16 | §7: A0 + `complete` at B = 48 ≈ 1.4 GiB (fails) | headless at B = 48 (≈ 2.4), fallback B = 40 with a display, labelled | v9-5; §A 3.3 |
| 17 | §7: A0 + acts ≈ 0.8–1.5 GiB (fails) | dropped | v9-5 |
| 18 | §7: C + inverse + acts, store on, ≈ 1.5 GiB (at the trigger) | store off at the gate (≥ 5.1); B = 48 with a display for a full run with the store on (≈ 5.9) | v9-5; §A 3.3 |
| 19 | (hosted, EM2) the ≈ 800-cell test grid | pairwise covering per change; the full grid once per hash before freeze 2 | v9-1 (d); B.3 |
| 20 | (hosted, EM3) the implied draw in scheduled sampling; ε unbounded in training; store on with acts | fresh truncated draw; ε clamped with moments logged; store off at the gate | v9-6 |
| 21 | (hosted, EM4) the scan does not reset at a life's birth; ζ⁰ stale | reset mask in the scan and buffer (`body.reset_birth`); staleness logged | v9-7 |
| 22 | (hosted, EM5) fp64 at 1/64 speed under-priced; the bucket overflows; ŝ at birth | the home fp64 term priced; the 2 % route-share trigger; the spill; ŝ from the population RMS (`path.s_birth`) | v9-8; B.1; B.9 |
| 23 | (hosted, EM6) the joint step can overshoot | `ttt.residual_ratio`; the ε_a shrink rule with x fixed at the gate; `ttt_order = sequential` as the alternative | v9-9 |

### B.12.3 CCEM3 (goal and principles)

| # | Objection | Repair in v9 / v13 | Where |
|---|---|---|---|
| 1 | **Serious:** v8's W3 is not EM2's W3′ (over-closes his own decoder correction; leaves r10 open, so strong prints "not implemented" where the keep criterion is drawn) | W3′ hosted (v9-1); `p3.her_state`; `shared_masked` a diagnostic | v9-1; B.8 |
| 2 | **Serious (on EM2, ruling 3; hosted here):** "her channels only" is broader than Principle 3 and changes what `common` means under the live arm | `keep_ch = hers_R` in the strong bundle: her channels plus his surprise through R (D19); `hers` labelled broader, reported beside; and, found here, the forecast of him inside D19 from code° so that no raw stored value of his reaches the flag | v9-1 (c); B.7; B.10 |
| 3 | m1: the keep-criterion row lacks the Principle-3 label | label printed; results per `p3_form`, never pooled | B.10 |
| 4 | m2 (and serious on EM3, ruling 4): ϑ_N's row lets H's proxy occupy ϑ_N's live slot | ϑ_N's slot read only where `twin = need_free`; `lived_share` an engineering code under H, never settable live; on H live "no site"; `rows.u` | v9-6; §A 2.3; B.10 |
| 5 | m3: `gap_grad` × the clock row; gate runs draw `gap_grad` ½ | the label "on the `through` checkpoint, raw / warped / stopped differ on carried content mainly through the floor"; carry curves per (clock × checkpoint); the gate-mixture label | B.5.3; B.10 |
| 6 | m4 (ruling 8): the body must follow the clock row under "moves" | Δt^b = κ_u(Δ); `body.clock_row` | v9-7; B.5.1 |
| 7 | m5: the B.8 row for `ttt` is stale | "strong with `ttt_split = person` and W3′; `shared` exists only at weak" | B.8 |
| 8 | m6: route rows owed | D16–D19, E9–E14, B8–B11, P-e–P-f, T6–T7 with guards and labels | B.7 |
| 9 | m7: `mourn.drains` for `ttt` (ruling 9); the joint row should carry EM5's (pull off, floor > 0) cell | `drain_scope` {both (neutral under per-partner W); his only (narrower)}, live only, no default; the cell drawn in the path family (eight cells), labelled "not representable here; raises" elsewhere | v9-14; B.10 |
| 10 | Ruling 12 (serious on EM6, extended to every EK4-rule bound in v12): bites at "off" judged on all steps | one denominator: flagged moments, for EK4's box, EM4's r_b, EM6's B-trust and B-box, EM5's displacement bite and contraction guard, the coupling's H_ℓ; > 1 % ⇒ raise or label | v9-11; B.10; B.11 |
| 11 | Ruling 10: EM5's running scale belongs beside the floor row | its half-life and the visibility window printed beside each level; pre-registered; not a level or sub-row; gate diagnostics at 10 and 60 lived minutes and a 1-hour contrast | v9-14; B.10 |
| 12 | §2.4 m4 (EM4's two lists, applied to the harness) | two headings kept apart in B.10.1 | B.10.1 |
| 13 | Rulings 5, 6, 13 and §8's context notes (her body and ϑ_N; D's body part; acts never valued by their effect on her body) | placement sentences in the ϑ_N and `seek.forecast` rows; `body_own = typed` diagnostic | v9-6; B.10 |
| 14 | Ruling 14: the table ranks no set and is faithful except W3′ and the minor items | kept: B.1 ranks none; every switch row above revised | B.1; B.10 |

## B.13 What this file decides, and what it does not

**Decided here (engineering and interface only):**
- W3′ as one function for every reader and the keep flag, with per-target code, `keep_ch = hers_R` and `keep_fc = code_her` in the strong bundle (the fidelity rule as the record and CCEM3's rulings state it, not an operator choice);
- one name per function; masked LayerNorm; the `nest.el1` split and the 0a import rule;
- the memory condition named for every hosted pair;
- the fresh scheduled-sampling draw, the clamp, the body's birth reset and seat-symmetric map slot, the path's birth scale, routing trigger and spill, the `ttt` residual log and shrink rule, the fp32 last layer of G_k;
- the flagged-moment denominator for every bound at "off";
- the slot ratio's blend; the whitening's label;
- the floor row's running-scale columns, and drawing the (pull off, floor > 0) cell where it is defined (engineering);
- the run order, the cut trigger and order with dependency closure, the registry rows.

**Not decided (none is chosen, none has a default, none is ranked):**
- every operator switch in B.10: the singular evening and `keep_singular` (the keep criterion included), any permanence floor, the prior pull on means (every cell of the joint row, (off, floor > 0) included), erasing or overlaying, `cause_birth`, K4 and its readings, K4b, ϑ_N, `own.time` (its clock, `gap_grad`, the absence flow with `body_gap`, ϖ and `leak_only`), `mourn.drains` (with `drain_scope`), `partner_maps`, `omission.stings`, `seek.forecast`, L25/L27, `hostile.binds`, `bond.any`, `detach`, `letgo.operator`, `protest.valued`, `ache.ages`, `attn.feeds`, `disclose.valued`, K9/Q36, `send_snippets`, the habit exponents, guests' templates;
- every sub-row (`write_depth`, `drain_depth`, `drain_expectation`, `drain_scope`, `nonarrival`, the absence flow, `gap_grad`);
- whether `complete` is ever the live Principle-3 arm (the operator's scope);
- the final training set (B.1 prices fifteen rows of sets and ranks none);
- whether a first run happens at all.

**Open (named, not settled here):**
- **Every [P-ENn] item:** EN2's final keep statistic (including whether the forecast inside D19 is code° as v9 bundles it, or a form EN2 argues for), `rdag_jac`, and the covering design; EN3's J-ae′ display and count, the `read_at = w0` twin for J-ta, and the stage plan; EN4's choice between `rdr` and `reading` for the one body map, and its alive conditions; EN5's a_c (and what it gives at pull off), the lived-change write, `path_fp32_smax`'s evidence; EN6's J-named line, its shrink rule, and whether (pull off, floor > 0) is defined in `ttt`. v9's slots, flags and tests exist for each; the owners' figures replace the EM figures quoted here.
- κ̂ per run type, κ_fp64 and the fp64 route share, the real reserved ratio with the allocator setting, the batch-scaling assumption behind the B = 40 fallbacks, R's memory: measured only in phase 0a/0b or at the gate.
- Whether the blend's threshold n_min(c̄_r − 2) bites (logged), and whether `writers = each` is powered (the J > 1 share).

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
