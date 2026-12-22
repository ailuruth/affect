# EV6: the acts line of record, frozen

Designer EV6, round EV, 2026-12-22. Slot: row EV6 of op-round-EV/00-brief.md (deepens EU3, the acts line of record).

## Count and length, first

**Counting convention.** CCEB1's rule as kept through CCEN1 (R-N1 applied once) and CCEO1's R-O1 to R-O6, counted with CCEH1's script (copied unchanged into /tmp/claude-0/EV6/len.py) over this file's display blocks, labels included. Terms that depend on state or input are displayed; parameter-only terms (the Schur null among them), schedule facts and operator-row events sit in the where-list. R is given on the footing each parent filed: the record line, E and the arm on EQ6/ES3's (strong = weak + 20; R written = weak + 103); the contingency line on ER1/EN4's (R written = weak + 79). CCEU1's glue finding does not touch any block here: none contains a macro followed by a letter after a thin space. The script's numbers are binding.

**Equations: three per setting, each one display line.** Against the EU parent (EU3), on the same footing:

| Setting | (1) | (2) | (3) | Weak | Strong, R sym. | R written | Against EU3 | **Longer or shorter** |
|---|---|---|---|---|---|---|---|---|
| **record line J-tc-a·h** (`tc.bank = off`) | 180 | 254 | 483 | **917** | **937** | **1,020** | 917 / 937 / 1,020 | **identical (0 %)**; the displays are byte-identical |
| E on it (`tc.bank = tilt`) | 180 | 457 | 519 | 1,156 | 1,176 | 1,259 | the same | identical |
| perm arm (`tc.bank = perm`) | 180 | 549 | 519 | 1,248 | 1,268 | 1,351 | the same | identical |
| **contingency line J-ct-ag·h** (`ctg.rate_view = his`; new in form) | 259 | 150 | 237 | **646** | — | **725** | EU3's J-ct-ag 626 / 705 | **longer, +20 (+3.2 % / +2.8 %)**: one view definition (+17 in (2)), one subscript and two label tokens (+3 in (1)) |
| J-iv-a with the Schur null (EQ5's displays) | — | — | — | 713 | — | 792 | the same | identical (the null, now written with its ridge, is a parameter-only where-list function) |
| J-ta″ (EQ2's displays) | — | — | — | 644 | — | 723 | the same | identical |
| option `fd` (unbooked) | 180 | 254 | 494 | 928 | 948 | 1,031 | the same | identical |

**In one sentence:** the acts line of record, E and the arm are **identical to EU3 to the token**; every repair to them is a where-list clause, a guard, a registration, a declaration or a test; the one new display is **J-ct-ag·h, the contingency line with an own-view rate, at 646 / 725, 20 tokens longer than the J-ct-ag it replaces under the contract**, and it buys Proposition C at every (pull, floor) cell for that line. State rules (CCER1's R-R1, context): record line 3, E and arm 5, J-ct-ag·h as EQ4's J-ct-a (the view adds no state rule).

**Read for this file:** op-round-EV/00-brief.md (its Rules and the EV6 row); problem-core-operation.md (the 2026-12-21 decision); brief.md at the repository root; report.md's summary, the open list with its context notes through round EU, and Report 146; critic-CCEU1.md, critic-CCEU2.md and critic-CCEU3.md in every section that touches EU3, EU1's act plumbing or the switch table; EU3 in full; EU1 (v10.6 + harness v20) §A where it hosts the act lines (v10.6-1, -2, -3, -8, -11, -13, -15) and B.4, B.6–B.8, B.10; ET6's J-ct-ag displays and step; EQ4's (2·ct-a) and where-list; ES4's definition of χ•. training/data was not opened; every shape is the filed one. **No data was opened.**

**Private files** in /tmp/claude-0/EV6/ (none of this is evidence): len.py (CCEH1's script; it reproduces EU3's 180 / 254 / 483 / 457 / 519 / 549 / 69, ET6's 256 / 237 and EQ4's 133, and was run on this file); schur_ridge.py (a random PSD instance: the ridge Schur null stays PSD, her columns are born at exactly 0, and his-key coefficients differ from the joint partial ones by ≈ 1.9λ: 1.3·10⁻¹⁶ at λ = 0, 1.9·10⁻⁴ at 10⁻⁴, 1.8·10⁻² at 10⁻²).

EV1 writes v10.7 and harness v21 in parallel; §13 states the interface this file needs from it.

---

## The equations

**The acts line of record, J-tc-a·h** (EU3's, byte-identical; the contract binds it):

$$
\textbf{(1·r) change}\qquad \big(\varepsilon^r_t,\ \bar\xi^r_t,\ s^r_t\big)=\Big(\mathrm{pres}^r_t\,\mathbb 1\big[\|u^r_t\|^2\ge1\big],\ \bar\xi^r_{t-1}+\varepsilon^r_t\,(\xi^r_t-\bar\xi^r_{t-1}),\ (1-g_t)(1-\pi^r_t)(1-\varepsilon^r_t)(1-\varnothing^r_t)\,(s^r_{t-1}+\Delta)\Big),\quad u^r_t=\gamma\odot\big(\xi^r_t-\bar\xi^r_{t-1}\big),\quad \xi^r_t=E\big(x^r_{t-7\ldots t}\big),\quad \varnothing^r_t=o^r\,\mathrm{pres}^r_t\,(1-\varepsilon^r_t)\,\mathbb 1\big[S^{\chi r}_{t-1}(s^r_{t-1}+\Delta)\le\kappa^{\varnothing}\big]
$$

$$
\textbf{(2·r) contingency}\qquad C_{t,\ell}=\bar C_{0,\ell}+a^{C}_{t,\ell}\,(C_{t-1,\ell}-\bar C_{0,\ell})+m_{t-1}\begin{bmatrix}b_{t-1,\ell}\\ \chi_{t-1,\ell}\end{bmatrix}\begin{bmatrix}e_{t-1}\\ x_{t-1}\end{bmatrix}^{\top},\quad e^{r}_t=\big[\,\varepsilon^r_t\,\mathrm{softmax}(W_p u^r_t);\ \varnothing^r_t\,\big],\quad b_{t,\ell}=F_{\alpha_\ell}\big([\,\hat e_t(\epsilon_t);\ \tfrac1K\textstyle\sum_{k}\hat e_t(\epsilon'_{t,k});\ e^{\bullet}_t\,]_{t-\delta}\big),\quad \hat e_t(\epsilon)=\big(\varepsilon^{\circ}_t\,\mathrm{softmax}(W_p u^{\circ}_t)\big)\big|_{x^{\circ}_t\to[\mathrm{sg}(\hat q_t);\,\mathrm{sg}(c^{z}_t(\epsilon));\,m^{\circ}_t]},\quad a^{C}_{t}=e^{-\Delta t_t\,\mathrm{softplus}(W_r h^{\chi_\bullet}_{t-1})}
$$

$$
\textbf{(3·r) law, read and act}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=\Big(L^r\big[\bar\xi^r_t+p^r_t(\tau)\,\hat m^r_t\big],\ B^r(\tau)\Big)\oplus D_\theta\Big(\mathrm{VIB}\big(\Pi[\,h^r_t;\ \bar\xi_t;\ \log S^r_t(s^r_t);\ \log S^r_t(s^r_t+\tau);\ \mathbf 1_r\,]\big),\ \kappa_t,\ \varphi(\tau)\Big),\quad p^r_t(\tau)=1-\frac{S^r_t(s^r_t+\tau)}{S^r_t(s^r_t)},\quad S^r_t(s)=e^{-\beta^r_t s}\textstyle\sum_k w^r_{t,k}\,\bar\Phi\Big(\frac{\log s-m^r_{t,k}}{\varsigma^r_{t,k}}\Big),\quad \big(\beta,w,m,\varsigma,\hat m\big)^r_t=\mathrm{MLP}_\ell(h^r_t),\quad S^{\chi r}_t=S^r_t\big|_{h^r_t\to h^{\chi_r}_t},\quad h^{\circ}_t=h^{\chi_\circ}_t,\ h^{\bullet}_t=h^{\mathbf 1}_t,\quad h^{\chi'}_t=\mathrm{MLP}_c\Big(\mathrm{mLN}_{\chi'}\big(\big[\chi'\odot\log(C_{t,\ell}+\bar\gamma);\ \Lambda_{t,\ell}^{\top}(\chi'^{s}\odot b_{t+1,\ell})\big]_{\ell}\big)\Big),\ \chi'\in\{\mathbf 1,\chi_\circ,\chi_\bullet\},\quad \Lambda_{t,\ell}=\textstyle\sum_{q}\omega_{\ell,q}\log\big(C^{q}_{t,\ell}+\bar\gamma^{q}\big),\quad \big(\hat q,\hat z^{\rm act},\hat s\big)_t=\mathrm{MLP}_g\big(\mathrm{LN}[\mathrm{sg}(\mathrm{VIB}(\Pi[\cdot])|_{r=\circ,\,\tau=0,\,t-1});\,\mathrm{Conv}_g(x^{\circ}_{t-8:t-1});\,\kappa^{\circ}_t]\big),\quad c^{z}_t(\epsilon)=\hat z^{\rm act}_t+e^{\hat s_t/2}\odot\epsilon,\quad a_t=\textstyle\sum_k\hat q_{t,k}G_k\big(c^{z}_t(\epsilon_t)\big),\quad \epsilon_t\overset{\rm train}{=}\operatorname{clip}\big(\mathrm{sg}\big((z^{R}_t-\hat z^{\rm act}_t)\oslash e^{\hat s_t/2}\big),\,\pm\epsilon_{\max}\big)
$$

**E on the record line** (`tc.bank = tilt`; replaces (2·r) and (3·r); EU3's, byte-identical):

$$
\textbf{(2·E) contingency and evidence}\qquad \big(C_{t,\ell},\ \mathcal M_t,\ \mathcal M^{0}_t\big)=\Big(\bar C_{0,\ell}+a^{C}_{t,\ell}\,(C_{t-1,\ell}-\bar C_{0,\ell})+m_{t-1}\begin{bmatrix}b_{t-1,\ell}\\ \chi_{t-1,\ell}\end{bmatrix}\begin{bmatrix}e_{t-1}\\ x_{t-1}\end{bmatrix}^{\top},\ \ \log\!\big(\omega+\tilde a_t\,e^{\mathcal M_{t-1}}\big)+\nu_t\big(\theta_t\,o_t-\log\textstyle\sum_j\mathrm{sg}(c^{\bullet}_{t,j})\,e^{\theta_{t,\cdot j}}\big),\ \log\!\big(\omega+\tilde a_t\,e^{\mathcal M^{0}_{t-1}}\big)\Big),\quad \theta_t=\mathrm{diag}\big(s_t\odot P\,\mathrm{vec}(b^{\epsilon}_t-b^{\epsilon'}_t)\big)\,B,\quad o_t=\big[1-\varepsilon^{\bullet}_t;\ e^{\bullet}_{t,1:8}\big],\quad c^{\bullet}_t=\big[1-p^{\chi\bullet}_{t-1}(\Delta);\ p^{\chi\bullet}_{t-1}(\Delta)\,\pi^{\chi\bullet}_{t-1}\big],\quad e^{r}_t=\big[\,\varepsilon^r_t\,\mathrm{softmax}(W_p u^r_t);\ \varnothing^r_t\,\big],\quad b_{t,\ell}=F_{\alpha_\ell}\big([\,\hat e_t(\epsilon_t);\ \tfrac1K\textstyle\sum_{k}\hat e_t(\epsilon'_{t,k});\ e^{\bullet}_t\,]_{t-\delta}\big),\quad \hat e_t(\epsilon)=\big(\varepsilon^{\circ}_t\,\mathrm{softmax}(W_p u^{\circ}_t)\big)\big|_{x^{\circ}_t\to[\mathrm{sg}(\hat q_t);\,\mathrm{sg}(c^{z}_t(\epsilon));\,m^{\circ}_t]},\quad \big(a^{C}_t,\tilde a_t,s_t\big)=\big(e^{-\Delta t_t\,\mathrm{softplus}(W_r\check h)},\ e^{-\Delta t_t\,\mathrm{softplus}(W_{\tilde a}\check h)},\ 4\,\sigma(W_s\check h)\big),\ \check h=h^{\chi_\bullet}_{t-1}
$$

$$
\textbf{(3·E) law, read and act}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=\Big(L^r\big[\bar\xi^r_t+p^r_t(\tau)\,\hat m^r_t\big],\ B^r(\tau)\Big)\oplus D_\theta\Big(\mathrm{VIB}\big(\Pi[\,h^r_t;\ [r{=}\bullet]\tanh\big((\mathcal M_t-\mathcal M^{0}_t)/\bar{\mathcal M}\big);\ \bar\xi_t;\ \log S^r_t(s^r_t);\ \log S^r_t(s^r_t+\tau);\ \mathbf 1_r\,]\big),\ \kappa_t,\ \varphi(\tau)\Big),\quad p^r_t(\tau)=1-\frac{S^r_t(s^r_t+\tau)}{S^r_t(s^r_t)},\quad S^r_t(s)=e^{-\beta^r_t s}\textstyle\sum_k w^r_{t,k}\,\bar\Phi\Big(\frac{\log s-m^r_{t,k}}{\varsigma^r_{t,k}}\Big),\quad \big(\beta,w,m,\varsigma,\hat m,\pi\big)^r_t=\mathrm{MLP}_\ell(h^r_t),\quad (S,p,\pi)^{\chi r}_t=(S,p,\pi)^r_t\big|_{h^r_t\to h^{\chi_r}_t},\quad h^{\circ}_t=h^{\chi_\circ}_t,\ h^{\bullet}_t=h^{\mathbf 1}_t,\quad h^{\chi'}_t=\mathrm{MLP}_c\Big(\mathrm{mLN}_{\chi'}\big(\big[\chi'\odot\log(C_{t,\ell}+\bar\gamma);\ \Lambda_{t,\ell}^{\top}(\chi'^{s}\odot b_{t+1,\ell})\big]_{\ell}\big)\Big),\ \chi'\in\{\mathbf 1,\chi_\circ,\chi_\bullet\},\quad \Lambda_{t,\ell}=\textstyle\sum_{q}\omega_{\ell,q}\log\big(C^{q}_{t,\ell}+\bar\gamma^{q}\big),\quad \big(\hat q,\hat z^{\rm act},\hat s\big)_t=\mathrm{MLP}_g\big(\mathrm{LN}[\mathrm{sg}(\mathrm{VIB}(\Pi[\cdot])|_{r=\circ,\,\tau=0,\,t-1});\,\mathrm{Conv}_g(x^{\circ}_{t-8:t-1});\,\kappa^{\circ}_t]\big),\quad c^{z}_t(\epsilon)=\hat z^{\rm act}_t+e^{\hat s_t/2}\odot\epsilon,\quad a_t=\textstyle\sum_k\hat q_{t,k}G_k\big(c^{z}_t(\epsilon_t)\big),\quad \epsilon_t\overset{\rm train}{=}\operatorname{clip}\big(\mathrm{sg}\big((z^{R}_t-\hat z^{\rm act}_t)\oslash e^{\hat s_t/2}\big),\,\pm\epsilon_{\max}\big)
$$

**The perm arm** (`tc.bank = perm`; replaces (2·E); (1·r) and (3·E) unchanged; EU3's, byte-identical):

$$
\textbf{(2·E-p) contingency and evidence, permutation arm}\qquad \big(C_{t,\ell},\ \mathcal M_t,\ \mathcal M^{0}_t\big)=\Big(\bar C_{0,\ell}+a^{C}_{t,\ell}\,(C_{t-1,\ell}-\bar C_{0,\ell})+m_{t-1}\begin{bmatrix}b_{t-1,\ell}\\ \chi_{t-1,\ell}\end{bmatrix}\begin{bmatrix}e_{t-1}\\ x_{t-1}\end{bmatrix}^{\top},\ \ \log\!\big(\omega+\tilde a_t\,e^{\mathcal M_{t-1}}\big)+\nu_t\log\frac{(K+1)\,q_t(o_t\mid0)}{\sum_{k=0}^{K}q_t(o_t\mid k)},\ \log\!\big(\omega+\tilde a_t\,e^{\mathcal M^{0}_{t-1}}\big)\Big),\quad q_t(\cdot\mid k)=\mathrm{softmax}\big(\log\mathrm{sg}(c^{\bullet}_t)+\mathrm{diag}\big(s_t\odot P\,\mathrm{vec}[X^{k}_{t-\lambda}-\bar X_{t-\lambda}]_{\lambda\in\Lambda}\big)B\big),\quad X^{k}_{s}=\hat e_{s}(\epsilon^{(k)}_{s}),\ \epsilon^{(0)}=\epsilon,\ \epsilon^{(k)}=\epsilon'_{k},\ \bar X_s=\tfrac{1}{K+1}\textstyle\sum_{k}X^{k}_s,\quad o_t=\big[1-\varepsilon^{\bullet}_t;\ e^{\bullet}_{t,1:8}\big],\quad c^{\bullet}_t=\big[1-p^{\chi\bullet}_{t-1}(\Delta);\ p^{\chi\bullet}_{t-1}(\Delta)\,\pi^{\chi\bullet}_{t-1}\big],\quad e^{r}_t=\big[\,\varepsilon^r_t\,\mathrm{softmax}(W_p u^r_t);\ \varnothing^r_t\,\big],\quad b_{t,\ell}=F_{\alpha_\ell}\big([\,\hat e_t(\epsilon_t);\ \tfrac1K\textstyle\sum_{k}\hat e_t(\epsilon'_{t,k});\ e^{\bullet}_t\,]_{t-\delta}\big),\quad \hat e_t(\epsilon)=\big(\varepsilon^{\circ}_t\,\mathrm{softmax}(W_p u^{\circ}_t)\big)\big|_{x^{\circ}_t\to[\mathrm{sg}(\hat q_t);\,\mathrm{sg}(c^{z}_t(\epsilon));\,m^{\circ}_t]},\quad \big(a^{C}_t,\tilde a_t,s_t\big)=\big(e^{-\Delta t_t\,\mathrm{softplus}(W_r\check h)},\ e^{-\Delta t_t\,\mathrm{softplus}(W_{\tilde a}\check h)},\ 4\,\sigma(W_s\check h)\big),\ \check h=h^{\chi_\bullet}_{t-1}
$$

**The option `fd`** (unbooked; not in any setting; EU3's clause, byte-identical):

$$
\textbf{(fd) training draw}\qquad \epsilon_t\overset{\rm train}{=}(1-f)\operatorname{clip}\big(\mathrm{sg}\big((z^{R}_t-\hat z^{\rm act}_t)\oslash e^{\hat s_t/2}\big),\,\pm\epsilon_{\max}\big)+f\,\epsilon''_t
$$

**The contingency line under the contract, J-ct-ag·h** (EQ4's act form with its table forgetting at a rate read from his own view; ET6's (1·ct-ag) with one subscript changed, EQ4's (2·ct-a) with his own view added, ET6's (3·ct-ag) unchanged):

$$
\textbf{(1·ct-ag·h) contingency}\qquad C_{t,\ell}=C_{0,\ell}+a^{C}_{t,\ell}\,(C_{t-1,\ell}-C_{0,\ell})+m_t\begin{bmatrix}b_{t,\ell}\\ \chi_{t,\ell}\end{bmatrix}\begin{bmatrix}e_t\\ x_t\end{bmatrix}^{\top},\quad b_{t,\ell}=F_{\alpha_\ell}\big([\,\hat e^{\circ}_t(\epsilon_t);\ \tfrac1K\textstyle\sum_{k}\hat e^{\circ}_t(\epsilon'_{t,k});\ e^{\bullet}\,]_{t-\delta}\big),\quad \hat e^{\circ}_t(\epsilon)=x^{\circ}_t\odot\sigma\big(W_e\big[\mathrm{sg}(c^{z}_t(\epsilon));\,\mathrm{sg}(c^{z}_t(\epsilon))-\hat z^{\circ}_{t-1}\big]\big),\quad e^{p}_t=x^{p}_t\odot\sigma\big(W_e\big[\hat z^{p}_t;\ \hat z^{p}_t-\hat z^{p}_{t-1}\big]\big),\quad \hat z^{p}_t=R(y^{p}_t,v^{p}_t),\quad a^{C}_{t}=e^{-\Delta t_t\,\mathrm{softplus}(W_r h^{\chi_\bullet}_{t-1})}
$$

$$
\textbf{(2·ct-a·h) lift}\qquad h_t=\mathrm{MLP}_c\Big(\big[\,\log(C_{t,\ell}+\gamma_0);\ \Lambda_{t,\ell}^{\top}b_{t+1,\ell}\,\big]_{\ell}\Big),\qquad \Lambda_{t,\ell}=\textstyle\sum_{q}\omega_{\ell,q}\,\log\big(C^{q}_{t,\ell}+\gamma_0\big),\quad q\in\{N,B,E,T\},\quad h^{\chi}_t=\mathrm{MLP}_c\Big(\mathrm{mLN}_{\chi_\circ}\big(\big[\,\chi_{\circ}\odot\log(C_{t,\ell}+\gamma_0);\ \Lambda_{t,\ell}^{\top}(\chi^{s}_{\circ}\odot b_{t+1,\ell})\,\big]_{\ell}\big)\Big),\quad h^{\chi_\bullet}_t=h^{\chi}_t\big|_{\chi_\circ\to\chi_\bullet}
$$

$$
\textbf{(3·ct-ag) read and act}\qquad \big(\mu^r_t(\tau),\,\sigma^{2\,r}_t(\tau)\big)=D_\theta\Big(\mathrm{VIB}\big(\Pi[\,h^{r}_t;\ c^{r}_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big),\quad h^{\circ}_t=h^{\chi}_t,\ h^{\bullet}_t=h_t,\quad \hat c_t=\big(\hat q_t,\hat z^{\rm act}_t,\hat s_t\big)=\mathrm{MLP}_g\big(\mathrm{LN}[\mathrm{sg}(\mathrm{VIB}(\Pi[\,h^{\chi}_{t-1};\,c^{\circ}_{t-1}\,]));\,\mathrm{Conv}_g(\hat z^{\circ}_{t-8:t-1});\,\kappa^{\circ}_t]\big),\ c^{z}_t(\epsilon)=\hat z^{\rm act}_t+e^{\hat s_t/2}\odot\epsilon,\ a_t=\textstyle\sum_k\hat q_{t,k}G_k\big(c^{z}_t(\epsilon_t)\big),\ \epsilon_t\overset{\rm train}{=}\operatorname{clip}\big(\mathrm{sg}\big((z^{R}_t-\hat z^{\rm act}_t)\oslash e^{\hat s_t/2}\big),\,\pm\epsilon_{\max}\big)
$$

**The other act lines under the contract** keep their filed displays: J-iv-a is EQ5's (1·iv-a), (2·iv), (3·iv-a), with the Schur null as a where-list function (§4.3); J-ta″ is EQ2's (1·ta″), (2s), (3·ta″); J-allo-a, the fifth line, is EU2's A, owned by EU2 and EV5 (§4.5).

**Order at each step** (EU3's, unchanged; J-ct-ag·h as ET6's J-ct-ag with the third view):
1. On a gap frame, v10.7's reference sub-step first: the line's own step on an absence row (no write, no bet, ν = 0, decays at D_clock = κ_u(Δ), ω added once to 𝓜 and 𝓜⁰, every ring, trace and window frozen), merged per stream; the keep tracker advanced on its aux; her draw's past part re-formed from the sub-step's typed reader; her pending act nulled (Proposition F).
2. Line (1) on both seats; her mark timed by S^{χ∘}, his by S^{χ•}.
3. Line (2): in E and the arm, the bank's increment at t from what was held before t; 𝓜⁰ with every stake zero; then the table's decay (rate from his own view) and the write of moment t − 0.1 with its own keep flag.
4. The ring takes frame t's source rows (and, in the arm, the K + 1 member rows); the traces advance.
5. Line (3): the three views in one stacked MLP_c call; the laws; the read; the act head's draw for t + 1.

### Where-list (EU3's holds unless marked; ▲ marks a change in this file)

**Shared by the record line, E and the arm**
- r ∈ {∘ her, • him}. x^r_t = [R(y^r_t, m^r_t); m^r_t] is EQ6's (1s). E, γ, W_p, Δ, g_t, π^r_t, F_α, δ (`qc.dead_time`, phase 0a), C̄₀, γ̄, γ̄^q, ω_{ℓ,q}, κ^∅ = 0.05, o^r, L^r, B^r, ⊕, φ(τ) are EQ6's.
- **Three masks, one MLP_c** (2,240 → 256 → 128; masked LayerNorm; one weight set; one stacked call on 3B rows with per-row masks):
  - 𝟏: every entry.
  - χ∘ (her view): zeroes every 𝓗 entry of log C at every quantity and lag, and the draw and ghost rows of the traces.
  - ▲ **χ• (his own view), with ES4's clause restored verbatim (CCEU1 EU3-m1):** "keeps only the entries indexed by **his** source rows (his 8 typed change rows and his mark row), his exposure row, **his** 9 target columns and his exposure column; χ•^s keeps his rows of the traces; **mLN_{χ'} takes its statistics over the kept entries and zeroes the rest, including the Λᵀ block's columns that are not his.** Kept: 100 entries per lag of log C and 10 per lag of the Λᵀ block, 440 inputs of 2,240." Without the Λᵀ clause, h^{χ•} would read Λ[his rows, her columns], which counts her changes after his and so carries her draws; a^C, S^{χ•}, c• and the arm's q would not be 𝒢-measurable and Propositions C, G′ (step 3) and X would fail. Test: **`guard.tcah_his_view_cols`** (§11.3).
- The rate a^C reads h^{χ•}_{t−1}, one scalar per lag and stream (`tc.rate_view = his`, main by argument; `her` a reported arm, never by loss, outside Rule A).
- His mark ∅• is timed by S^{χ•} (`tc.mark_view = his_own`); hers by S^{χ∘}. His read law (his targets) stays on h = h^𝟏.
- K = `ghost_k` ∈ {1, 4} (ES6's rule: step time and a synthetic null, never loss). His outcome has 9 cells.
- ε_t: `ActDraw.eps`; ε_max = 3, one registry constant. ▲ **Every act draw and every ghost key is counter-keyed by the real-frame counter** (seed, stream, interaction, real frame, slot), never by chunk position, so pads and moved chunk boundaries change nothing (`iter.pad_identity`; CCEU2 item 8).
- Ghost layout K + 2 (EU3's): slots 0…K − 1 the mean (slot 0 exchangeable); slot K the ghost bank's ghost; slot K + 1 the fresh key (lesion; `fd` if ever booked). `inp.ghost` [B, L, K + 2, 32]; law per regime; never rendered; zero at `valid = 0`.
- The prior tie `tc.c0_tie = on`: C̄₀'s ghost rows ≡ its draw rows (1,520 distinct entries of 2,160).
- m_{t−1} = ς(h^{χ∘}_{t−2}) · n_{t−1} · (1 − g); m reaches the table only.
- ▲ **Durations (v10.7's three; CCEU2 item 1):** every decay on the act lines (a^C, ã, the table's relaxation, the floor's r_min clamp) reads **D_clock = κ_u(Δ)** on the absence row; ages and time stamps (s^r, the clocks) read **Δ_raw**; no act line reads D_flow except J-iv-a's key ring under `own.time` "moves" (its host's).
- G_k, MLP_g, Conv_g, κ°, VIB, Π are EN3's and EQ6's. ▲ **The act head's start:** MLP_g's output biases for ẑ^act and ŝ are set from R's pre-fit mean of her reading and the per-coordinate log-variance of her reading's residual about it (phase-0a statistics in `Family.inits`; **both biases**, which v10.6-13 carried only for ŝ; CCEU2 EU3-T1).

**E and the arm only** (EU3's unless marked)
- 𝓜_t, 𝓜⁰_t ∈ ℝ^64 fp64; bettor i = (her type k, trace constant ℓ or lag λ, forgetting scale κ ∈ {fast, slow}). θ_t: draw trace minus K-mean ghost trace; P ∈ {0,1}^{64×32}; B = tanh(B̃) ∈ (−1, 1)^{64×9}; s_t = 4σ(W_s ȟ); |θ| < 4, |g| < 8 nats per frame. c•_t his own-view null held before t, under sg; ν_t = pres•_{t−1}(1 − g_t) k4•_t; ω_i = ω_max σ(w_{ω,i}), ω_max = 19/36,000; ã_t from his own view.
- 𝓜 = 𝓜⁰ = 0 at birth; a drain sets both to 0 whatever the pull; the bank has no population point.
- ▲ **𝓜̄ ∈ ℝ^64, one value per forgetting scale**, set once by the measured-quantile rule (§3.3), now a **registered scale statistic** (`bank.scale_q90`), computed offline at the gate's end and read only as the divisor of the read (`bank.scale_only_consumer`).
- Arm: Λ = {δ, δ + 3, δ + 10, δ + 30}; the members ring [B, ≤ 34, K + 1, 8] fp32; q reads his own view, P, B and one unordered set; nothing of her after t − λ.
- Gradient routing: L_grow reaches B̃ and W_s only; the decoder's gradient reaches B̃, W_s, W_ã and w_ω through the read and nothing upstream.
- E's read: only **his** targets read tanh((𝓜 − 𝓜⁰)/𝓜̄).

**J-ct-ag·h only** (ET6's J-ct-ag where-list holds; ▲ new)
- Table: per lag, 24 source rows (8 draw events ê°(ε), 8 ghost K-mean, 8 his events e•) and 2 exposure rows, against 16 event columns (8 hers, 8 his) and 2 exposure columns; blocks N 24 × 16, B 24 × 2, E 2 × 16, T 2 × 2; 468 distinct entries per lag, 1,872 per stream, fp64; `ctg.c0_tie = on`; `ctg.draw_form = ghost`.
- h (full) serves his targets' decoder; h^χ (= h^{χ∘}) serves her targets, her code° and export, her 0.1-s forecast, the gain ς and the act head (EQ4 §7.2).
- ▲ **χ• (his own view) for the contingency table:** keeps only his 8 event rows and his exposure row against his 8 event columns and his exposure column (N: 64, B: 8, E: 8, T: 1 entry per lag), and his rows of the traces (χ•^s); mLN_{χ•} takes its statistics over the kept entries and **zeroes the rest, including the Λᵀ block's columns that are not his** (8 of 16 kept). Kept: 81 entries per lag of log C and 8 of the Λᵀ block, 356 inputs of 1,936. h^{χ•} = h^χ|_{χ∘→χ•} is the same MLP_c on the third mask (one stacked call on 3B rows).
- ▲ **The rate a^C reads h^{χ•}_{t−1}** (`ctg.rate_view = his`, by argument, §1.2). At `ctg.rate_view = her` the line is ET6's J-ct-ag bit for bit (`nest.ctgh_ctg`). The gain ς and the act head stay on h^{χ∘}. W_r keeps its shape (4 × 128); no parameter is added.

**Sizes:** record line 27 rows (8 draw, 8 ghost K-mean, 9 his, 2 exposure) × 20 target columns per lag, 2,160 per stream, fp64; J-ct-ag·h 1,872 per stream.

---

## In words

- **What she holds on the record line.** Per lag, a decayed table of whose changes were followed by whose, beside how often each could have been seen, and a clock per person. Her source rows are the change her drawn command makes and, beside it, the mean change that K never-rendered draws of the same head would have made (the ghosts). Live, her draw can reach him; the ghosts cannot. The table forgets at a rate read only from his own record, and his non-arrival is timed only by what his own record predicts.
- **What this round fixes.** His own view is now defined so that it cannot see her columns, which is what makes the draw-against-ghost counts centred everywhere. The two numbers that scale the evidence bank's read are registered as scale statistics, so the guard that forbids any reading of a crossing can stay strict. The one offline check that used to count crossings now compares values at times fixed in advance, so no crossing is formed anywhere. One maximum delay is declared for the family. The event-count line (J-ct-ag) gets the same own-view rate as the record line, so its counts are also centred at every setting of the pull.
- **E and the arm on it.** E adds a bank of 64 running bets on his next change, staked on her draw's trace minus the ghosts' trace against his own forecast of himself, with a drift-only twin; the arm replaces the bet by a permutation e-value. Both are read only by her forecast of him. No crossing of either is formed or read by anything.
- **The contract** (AC-1 to AC-10) binds five act lines: the record line, J-ct-ag·h, J-iv-a with the Schur null, J-ta″ and J-allo-a.
- Nothing in any setting names a partner, a situation, a behaviour or a feeling.

---

## 1. What is of record, and why (by argument; never by loss; sets no switch)

### 1.1 The record line stays ET4's H (EU3 §1)
EU3's four reasons hold (exactness at every cell and column; 25 tokens shorter than ET6's J-tc-a; E and the arm nest on it; the contract untouched), and CCEU1, CCEU2 and CCEU3 each confirmed it. This file changes no display of it. `nest.ev6_eu3` asserts that the record line, E and the arm on v10.7 equal EU3's filed code bit for bit at equal shapes (deterministic kernels).

### 1.2 The contingency line takes the own-view rate (J-ct-ag·h; EU3's open item 5, written)
**The defect it closes.** On ET6's J-ct-ag the table's rate reads h^χ, her masked view. Her masked view zeroes her draw and ghost rows, but still reads her own event columns, which her rendered draws move live. At pull on, a^C then depends on her past draws, and Proposition P holds at pull off only (EU3 §2.4's table).

**The repair.** The rate reads his own view h^{χ•}, as on the record line. Everything h^{χ•} reads is written without her (his rows, his columns, his exposure, his trace rows; her columns zeroed in both blocks). So a^C is 𝒢-measurable at every cell, and Proposition C-ct (§2.4) holds at every (pull, floor) cell, keep and ς off, on every column of his.

**Why it is of record, by argument:**
1. **Exactness:** P at pull off becomes C-ct at every cell; J-ct-ag has no mark column, so no column is left outside.
2. **Nesting:** `ctg.rate_view = her` gives ET6's J-ct-ag bit for bit (`nest.ctgh_ctg`), so nothing filed is lost.
3. **The contract is untouched:** h^{χ•} lies outside 𝓗 (it reads no draw or ghost row), so Lemma A's hypothesis (i) holds (`guard.ctgh_one_way`).
4. **Cost:** +20 displayed tokens (+3.2 %), one more MLP_c row per stream, and a rate that no longer sees her rows (power, not validity).

**What it is not.** Not a level of any switch, not chosen by any loss, not a Rule-A arm. `ctg.rate_view = her` is a nest checked in phase 0b, not a gate arm (it would add a gate cell for a question of power only).

---

## 2. The statements the lines rest on

### 2.1 F⁺ and the training conditions (EU3 §2.1, carried)
F⁺_{s−1} = F_{s−1} ∨ σ(m°_s, pres°_s): the past, plus her validity mask and presence at s, and nothing else of her frame s. (T1) ε̃_s | F⁺_{s−1} ~ 𝒩(0, I₃₂) (the head's calibration in law; `acts.implied_pit`). (T2) ε̃_s ⟂ 𝒢 | F⁺_{s−1} (H₀^d read on recorded data). Live, the act rendered at s re-enters her inputs at s + 1.

### 2.2 Proposition G′ (E; EU3 §2.2, carried)
In E, for every parameter value, every K ≥ 1, the tie on or off, every null law c•, every bettor i and frame t, in scope S-1 to S-6, live under H₀^d and in training under T1 and T2: E[ν_t g_{t,i} | 𝒢] ≤ −½ ν_t E[θᵀ(diag c• − c•c•ᵀ)θ | 𝒢] + O(E|θ|³) ≤ 0. ▲ Step 3's measurability of s_t, ã_t and c•_t now cites χ•'s Λᵀ clause explicitly.

### 2.3 Proposition C, with the χ• clause restored (CCEU1 EU3-m1)

**Statement.** On the record line (and E, and the arm), with the tie on, one rate per lag and stream read from his own view **as χ• is defined in the where-list (his rows and columns only, the Λᵀ block's non-his columns zeroed by mLN_{χ•})**, keep off and ς off, for every type k, lag ℓ and every column y of his (his typed changes, his mark, his exposure), live under H₀^d or in training under T1–T2:

E[C_t[draw k, y] − C_t[ghost k, y] | 𝒢] = 0 for every t, at every (pull, floor) cell, every gap law, after any drain.

*Proof.* D_t = a^C_t D_{t−1} + m_{t−1}(b^ε − b^{ε′})_{t−1,k} y_{t−1}. The tie gives D = 0 at birth and after drains and equal relaxation targets at both pulls.
- *Measurability of h^{χ•} (the restored step).* By induction on t: h^{χ•}_{t−1} reads log C at his source rows × his target columns and his exposure row and column, and Λᵀ(χ•^s ⊙ b) at his columns only. With the non-his columns zeroed, the Λᵀ term is Σ over his rows of Λ[his row, his column] × his trace, and Λ is a fixed combination of log C^q at the same entries. Each of those entries is written by m × (his trace) × (his event or exposure) and decays at a^C, which is 𝒢-measurable at t − 1 by the induction hypothesis; at birth they hold C̄₀'s parameters. So h^{χ•}_{t−1} is 𝒢-measurable, hence a^C (his own view at pull on, r_min at pull off, D_clock on gap sub-steps) and S^{χ•} (so his mark column y) are too.
- m is a schedule fact at keep and ς off; y is a function of his block.
- Step 1 of G′ centres each increment given (F⁺, 𝒢). ∎

**Where the clause is load-bearing.** If mLN_{χ•} kept all 20 Λᵀ columns, the term would contain Λ[his row, her column], which counts her changes after his; live, her changes carry her past draws, so a^C would correlate with D_{t−1} and the expectation of the product would not factor. `guard.tcah_his_view_cols` (perturbing any entry outside χ•'s kept set, her columns of C, her trace rows, the draw and ghost rows, leaves h^{χ•} bit-identical) makes the clause a test, not a reading.

**Outside the scope** (keep or ς above off): the draw and ghost rows also differ by her draw's effect on her own later write weights. Printed by `tc.draw_ghost_null`, not removed; label beside `keep_singular` (§10).

**Log level** (EU3's, carried): at K > 1 the draw-minus-ghost log-lift is biased negative by ≈ ½(1 − 1/K)vW_eff/(C̄ + γ̄)², shrinking as counts grow; it reaches only h; `ghost_k`'s rule bounds it.

### 2.4 Proposition C-ct (J-ct-ag·h; new here)

**Statement.** On J-ct-ag·h, with `ctg.c0_tie = on`, `ctg.rate_view = his`, keep and ς off, for every type k, lag ℓ and every column y of his (his event columns and his exposure column), live under H₀^d or in training under T1–T2:

E[C_t[draw k, y] − C_t[ghost k, y] | 𝒢] = 0 for every t, at every (pull, floor) cell, every gap law, after any drain.

*Proof.* As §2.3, line for line: D_t = a^C_t D_{t−1} + m_t(b^ε − b^{ε′})_{t,k} y_t, with the tie (C₀'s ghost rows ≡ its draw rows, so the pull's relaxation target is equal in both rows; at pull off the target is 0 in both). h^{χ•} reads his 8 event rows and his exposure row against his 8 event columns and his exposure column, and his 8 Λᵀ columns; his events e• = x• ⊙ σ(W_e[ẑ•; ẑ• − ẑ•_{prev}]) with ẑ• = R(y•, v•), a fixed map of his record. So by the same induction h^{χ•}_{t−1}, hence a^C, is 𝒢-measurable; m is a schedule fact; ê°(ε) and the ghosts' mean are exchangeable given (F⁺, 𝒢). ∎

**Scope table (EU3 §2.4, updated ▲):**

| Line | His columns covered | Cells |
|---|---|---|
| ▲ **J-ct-ag·h** (the contract's contingency line) | every column (no mark column; non-arrival written by construction) | keep off, ς off, **every (pull, floor) cell**, by C-ct |
| ET6's J-ct-ag (`nest.ctgh_ctg`) | every column | keep off, ς off, pull off (P) |
| ET6's J-tc-a closed (`nest.tcah_tca`) | his typed-change and exposure columns; his mark column outside P at every cell | keep off, ς off, pull off (P) |
| **the record line** | every column, his mark included | every (pull, floor) cell, by C |

`tc.draw_ghost_null` and `ctg.draw_ghost_null` print per column; `et4.count_null_pull_on` and **`ctg.count_null_pull_on`** (new) check C and C-ct by exact enumeration at every cell, each with its negative control (rate from her view at pull on).

### 2.5 Lemma A (EU3 §2.5, carried; one instance added)
Live, every rendered act is a function of non-𝓗 state, so the law of the whole input stream is invariant to 𝓗: unconditionally, in law. In training: conditional on the recorded stream. Instances: the record line (`guard.tcah_one_way`), E (`guard.tcae_one_way`), ▲ **J-ct-ag·h (EQ4 §7.2's three masks plus χ•, outside 𝓗: `guard.ctgh_one_way`)**, J-ta″, J-allo-a (`source` = ∅; `own_cf` = its share field). J-iv-a is certificate (b) with T3. Label carried: "one-way in the state, not in the parameters."

### 2.6 Proposition F (the gap fold; EU3 §2.6, carried)
The folded loop gives the unfolded sequence's states, draws, flags and outputs on every stream; bit-equality under deterministic kernels at equal op order and shapes; fp32 10⁻⁵ relative for a cheaper declared sub-step. ▲ With v10.7's three durations named: the absence row's decays read D_clock, its stamps Δ_raw.

### 2.7 Proposition X per bettor, the union over lags, and why the lags are not combined (CCEU1 EU3-m3)
**X (carried).** Live, under H₀^d, at keep off and ς off, for each bettor i at lag λ_i: E[E_{t,i} | H^{λ_i}_t] = 1 exactly, H^λ_t = 𝒢 ∨ σ(her frames ≤ t − λ; draws and ghosts labelled at frames ≤ t − λ − 1; the set at t − λ unordered). Within one lag the 16 bettors share H^λ, so their mean is a test supermartingale there. Across the four lags: a union bound at α/4 per lag.

▲ **Why not one statement at α by a product across lags.** A product of e-values is a test martingale only on a filtration in which every factor has conditional mean one given the past of all factors. The lag-λ bettor at time s + λ + 1 has already used which member at frame s was her draw. The lag-λ′ bettor (λ′ > λ) at time s + λ′ needs that label still hidden (its set at s is unordered in H^{λ′}). Since s + λ + 1 ≤ s + λ′, any filtration that carries the short lag's past reveals the label before the long lag's bet on it. So the four lag filtrations, run forward in time, are not nested in the order a product needs. **Label (0 tokens):** "X's Ville bound is per bettor; within one lag the bettors' mean is valid at stopping times of that lag's filtration; across lags the bound is a union bound at α/4, because a shorter lag reveals the label a longer lag must not see."

▲ **One sentence for v10.7's B.8** (EU1 filed "the bank-level bound is the sum over bettors at a fixed α_i"): both are valid; the per-lag mixture form above is the one this line carries; EU1's is the looser special case with one bettor per lag group. v10.7 prints this file's sentence.

**These bounds are statements of meaning, never computations.** No code forms any bettor's, any lag mean's or any bank mean's crossing indicator (§3.2).

---

## 3. E and the arm: labels, guards, the two scale statistics, and no crossing anywhere

### 3.1 Labels (EU3 §3.1, carried; one clause added ▲)
- O10-4 (E): "a bank read when it looks large is not evidence under Proposition G′; only values at times fixed in advance carry its meaning."
- O10-7 (the arm): "valid at any time: a crossing, whenever it is looked at, says only that some draw of hers moves him at a lag in Λ; it is read by nothing, triggers nothing, and no row, act, default, arm, log alarm or prompt reads a crossing event." With §2.7's label beside it.
- B.8's split label (carried): Seamless "predictive, not causal; validity relative to his own-view law"; E live "interventional evidence about the total effect of her randomised draws at fixed times, needing no calibration; never about her act as a whole, never about him beyond this engine; read only by her forecast of him"; the arm live "the same, valid at any stopping time of its filtration, at the lags in Λ only"; the arm on Seamless "no guarantee on recorded data".
- ▲ **The S5 label, completed (CCEU3 EU3 objection 3):** "the bank is the engine's own estimate of whether his changes follow hers, close to what S5 measures on the human. S5 is judged by the accepted instrument, never by this estimate, **and no bank value is reported as evidence for or against S5**." Beside O10-4, O10-7, TC9 and S5.

### 3.2 The guards, with the wording narrowed (CCEU3 EU3 objection 1; EU1 objection 4)
**`guard.perm_no_crossing_reader`** and **`guard.bank_no_crossing_reader`**, in the record line's 0b group:
1. No crossing indicator of any bettor, any lag mean or any bank mean is a registered output, aux key, derived leaf or log field. **Inside the forward dispatch**, the scan raises on any comparison whose operand derives from 𝓜, 𝓜 − 𝓜⁰, θ, g or E_{t,i}; no `num.hard` site is registrable on these leaves (the blacklist, CCEU2 item 6).
2. ▲ No log hook, harness branch, scheduler, early-stop rule, checkpoint selector or alarm reads **any threshold read as evidence: log(1/α), log 20, or any level reported as evidence about her effect on him.** The log prints 𝓜's path, never events.
3. ▲ **Two scale statistics are registered by name and are the only statistics of the bank outside the read** (§3.3): `bank.scale_q90` (the gate-end 0.9-quantile of |𝓜 − 𝓜⁰| per forgetting scale) and `es4.read_sat` (the shares of (frame, bettor) pairs with 𝓜 − 𝓜⁰ beyond ±2𝓜̄, per scale). Each is computed offline, outside the forward dispatch, at the gate's end (and `es4.read_sat` again at the main run's end), as a quantile or share over pairs, never as an event in time. **`bank.scale_only_consumer`** asserts that the only consumer of `bank.scale_q90` is 𝓜̄ in Π's read at his targets, and that `es4.read_sat` has no consumer at all. Neither is shown beside `seek.forecast` or reported as evidence.
4. ▲ **No crossing is computed, on any stream, offline or live.** EU3's rule (iii-b), the one offline count of crossings, is replaced by (iii-b′) (§3.4). The registration list of evaluation hooks may hold no hook whose output is a count, rate or indicator of 𝓜 against an evidence level; the guard checks it.
5. Negative controls: a stub that writes a crossing flag into aux raises; a stub hook that counts 𝓜 ≥ log 20 on recorded streams raises; a stub that reads `bank.scale_q90` anywhere but the read raises.

### 3.3 The read's scale (EU3 §3.3, carried, with the registration)
At the 20 % gate (𝓜̄ = 10 there), `es4.read_sat` on both signs; then **𝓜̄_κ = max(10, `bank.scale_q90`_κ)** per forgetting scale, two numbers frozen for the main run; `es4.read_sat` printed at 10 and at the measured 𝓜̄ on the gate and at the main run's end; if a scale's two-sided share still exceeds 0.5, ET4's label beside every E result ("the slow (or fast) bettors' forgetting is set by initialisation where the read saturates"). Confirmation gate cell at the measured 𝓜̄, +0.47 beside. AC-9's clause stands: a metric of fit formed with 𝓗 never selects an arm; a magnitude statistic of an 𝓗 leaf may set that leaf's own read scale, once, by this pre-registered rule.

### 3.4 Decision rule (iii) without any crossing (▲ found here, under this slot's rule that no crossing is computed)
- **(iii-a)** (ET4's, carried): on ≥ 60-s shifted dyads, the bettors' mean ν·g per frame is ≤ 0 within its bootstrap interval. A mean of increments, not a crossing.
- ▲ **(iii-b′) replaces (iii-b):** on the reset copy and on ≥ 60-s shifted dyads, the bettors' mean of 𝓜 − 𝓜⁰ **at the last frame of each interaction** (a time fixed before the stream is read) is ≤ 0 within its bootstrap interval; its 0.5- and 0.9-quantiles are printed beside. G′ and P1′ make exactly this prediction, and O10-4's label says that only such fixed-time values carry the bank's meaning. It tests the calibration of his own-view null on streams where her changes cannot have moved him; it says nothing about her effect on him and changes nothing but the printed label "evidence relative to his own-view null only; the null is miscalibrated on shifted dyads".
- Both run only on tilt banks (Setting I and E), only on recorded dev and training streams, offline. They are registered by name (`es4.null_calib_fixed_time`) under §3.2 item 3's rule.

### 3.5 What E and the arm add, and why main stays the tilt (EU3 §3.4, carried)
The tilt form is the only one with a guarantee on the data it is trained and selected on; the perm form's holds live only, at four lags. `bank_form` and `bank_read` are reported side by side at gate scale, never pooled, never selected by L_pred.

---

## 4. The contract: five act lines

### 4.1 AC-1 to AC-10 (EU3's table, with ▲ this file's amendments)

| # | Item | State after this file |
|---|---|---|
| AC-1 | one act head (EN3's, ≈ 0.66 M) | binds five lines; `acts.head_same_form` covers the five heads |
| AC-2 | one draw record (`ActDraw`) | ▲ keyed by real frame; J-allo-a's twin at the same ε (`acts.twin_same_draw`) |
| AC-3 | one noise law, ε_max = 3 | ▲ the calibrated start sets **both** ẑ^act's and ŝ's biases; `acts.head_init_matches_prefit`; `acts.placebo_after_calib` |
| AC-4 | one ghost tensor | K_g = K + 2; `acts.ghost_slots_disjoint` at K ∈ {1, 4}; ▲ J-iv-a, J-ta″ and J-allo-a declare no ghost leaf and read no slot |
| AC-5 | one gap rule | Proposition F; `SecondBase.gap_substep` on the map path; ▲ every ring, trace, input window and members ring on the five lines is **frozen** on the absence row; none is declared `cleared_at_gap` (EU1-m3's class is not needed here) |
| AC-6 | one guard | ▲ **`guard.act_reader` v4** by name (CCEU1 EU3-m4; CCEU2): tangent, value and forced-flip coverage over each family's declared `max_delay` (§5); declared slices with the class lattice |
| AC-7 | no inherited estimate of her effect on him | ties for C and J-ct-ag·h's C₀; J-iv-a by the Schur null with its ridge label (§4.3); J-allo-a vacuous; J-ta″ labelled (W₀•) |
| AC-8 | one route registry | O7-9…O7-12; O10-4…O10-7; O5-8, O5-10; EQ5's O6 set; EQ2's; O8-1…O8-5 |
| AC-9 | one evaluation rule | EU3's clause; ▲ plus: "no evaluation hook forms a crossing; the registered scale statistics are the only bank statistics outside the read" |
| AC-10 | one lineage rule | — |

### 4.2 J-ct-ag·h
§1.2 and §2.4. `ctg.draw_form = ghost` and `ctg.c0_tie = on` (ET6's, by argument); route O5-10; nests `nest.ctgh_ctg` (→ ET6's J-ct-ag) and `nest.eq4_ctga` (→ EQ4's share form, through it). J-ct-a-c (the centred alternative, not booked) takes 64 Gauss–Hermite nodes throughout (`ctg.gh_nodes_64`), ϖ_j = w_j/√π, ζ_j = √(2v)·x_j per regime; label "for units dominated by a few coordinates the projection of a truncated draw is not Gaussian, so the moment match removes truncation bias only to second order".

### 4.3 J-iv-a and the Schur null, written with its ridge (CCEU1 EU3-m2)
**The null (parameter-only; where-list; 0 displayed tokens):**

S₀′ = blockdiag( S₀^{∘∘}, S₀^{ρρ} − S₀^{ρ∘}(S₀^{∘∘} + λ_T I)⁻¹S₀^{∘ρ} ),

with ∘ her key block, ρ his outcomes and his keys, and **λ_T the one ridge constant that ER6's T3 Schur prior uses** (`iv.schur_same_ridge` asserts one constant).

**Facts, now stated at the ridge:**
- **PSD at every λ_T ≥ 0:** (A + λI)⁻¹ ⪯ A⁻¹ for A ≻ 0, so S^{ρρ} − S^{ρ∘}(A + λI)⁻¹S^{∘ρ} ⪰ S^{ρρ} − S^{ρ∘}A⁻¹S^{∘ρ} ⪰ 0, beside the PSD block S^{∘∘}.
- **Her columns of the joint Γ are born at exactly 0 at every λ_T** (the prior is block-diagonal between her keys and everything else, his outcomes included), relax toward 0 at pull on and return to 0 after a drain: formed in this life only, at every cell.
- ▲ **His-key coefficients at birth are the joint partial ones up to the ridge:** exactly at λ_T = 0 (Frisch–Waugh–Lovell), and within O(λ_T/λ_min(S₀^{∘∘})) otherwise. *Private check (schur_ridge.py, one random instance, not evidence):* gap 1.3·10⁻¹⁶ at λ = 0, 1.9·10⁻⁴ at 10⁻⁴, 1.8·10⁻² at 10⁻². **Label:** "his population moments are kept, partialled on her keys up to the ridge λ_T; at λ_T = 0 exactly." **Print:** `iv.schur_ridge_gap` (the largest gap between his-key coefficients at birth and the joint partial ones, at the filed λ_T, fp64), read by nothing.
- **T3 untouched:** the Schur complement of S₀′ with respect to her block is ER6's T3 prior at the same ridge, so her code's birth maps equal EQ5's (`nest.eq5_jiva_code`, fp64, 10⁻¹² relative).
- `iv.prior_her_null ∈ {schur (main), zero (printed), off (= nest.eq5_jiva)}`; engineering by argument; never moved by `iv.prior_null_cost`, `iv.schur_ridge_gap` or any loss.

**Labels beside the joint (pull, floor) row (carried):** "on the influence line with acts, the population point holds no her-key coefficient: her influence on him is estimated from this life only, at every cell; the population's his-side moments are kept, partialled on her keys (up to the ridge)"; "on her-key columns pull on and pull off coincide (n.s.): both relax toward no association; printed per cell".

**Memory (carried):** step 1 by default; `expandable_segments` in phase 0a; step 2 automatic below 2.5 GiB device headroom over the first 50 steps; step 3 only after step 2.

### 4.4 J-ta″
EU3 §4.4 holds: `SecondBase.gap_substep` on the map path; `forget` per frame; no ghost, no `fd`; W₀•'s inherited association labelled.

### 4.5 J-allo-a, the fifth line under the contract (CCEU2 §2.6; CCEU3's slot text "with EU2's column")
EU2 owns its display and body law (EV5 freezes them); this file binds it to the contract and carries its column in §10:
- AC-1: one head class (`acts.head_same_form`); AC-2: one draw record with its twin at the same ε (`acts.twin_same_draw`); AC-3: ε_max = 3 and the calibrated start (both biases);
- AC-4: no ghost leaf, no slot read; AC-5: its draw re-formed after the sub-step, its ring held on the absence row;
- AC-6: `guard.act_reader` v4, certificate (a) through value and tangent coverage with `source` = ∅ and `own_cf` = {the share field}, over `max_delay` = 601 (§5);
- AC-7 vacuous (no population point holds rows indexed by her draw); AC-8: O8-1…O8-5 (O8-4 the share field, O8-5 the twin code).
It holds no estimate of her effect on him; his realised responses enter as data.

### 4.6 The head start and the calibration gate (EU3 §4.6, carried; both biases ▲)
ẑ^act's and ŝ's output biases from R's pre-fit (phase 0a); `en3.eps_clamp` every 1,000 steps against 2Φ̄(3) = 0.27 %; every training-time placebo print (`tc.draw_ghost_null`, `ctg.draw_ghost_null`, `es4.growth_null`'s training print, the bank's growth on implied draws, `acts.implied_pit`) reported only from the first step at which the clip share is within 2× of 0.27 % on every coordinate group, marked with that step. The gate reads her own implied draw only, never 𝓗.

### 4.7 `fd`, unbooked (carried)
Written, not booked, no gate cell, no adder. One name (`acts.train_draw ∈ {implied, fresh}`). If any later report books it, its label is printed beside `seek.forecast`; it is never adopted by Rule A, a gate cell or a score. Refused for J-iv-a, J-ta″ and J-allo-a.

---

## 5. One `max_delay` per family (CCEU2 I-4; CCEU1 EU1-m1)

**The conflict.** EU1 declared δ + max Λ + 1 = δ + 31 for E and the arm; EU3 declared δ + 2 for the record line and E and δ + 31 for the arm. Two values for one form, read by the host through a flag.

**The declaration (one number per family; no flag read):**

| Family (act line) | `Family.max_delay` | Why it is an upper bound on an event-dense life |
|---|---|---|
| **tc** (record line, E, arm; every `tc.bank`) | **δ + 31** | A draw at frame s is stored in the ring at s (delay 0); it leaves the ring into the traces at s + δ; the table's write of moment s + δ at s + δ + 1 (delay δ + 1); the three held views read the advanced traces at s + δ (delay δ); E's bank reads traces through t − δ, so 𝓜 at s + δ + 1; the arm's lag-λ bettor reads the member at s at s + λ, so 𝓜's lag-(δ + 30) elements at s + δ + 31. Per element, the largest first-effect delay is δ + 2 for `off` and `tilt` (with the keep-flag write at t − 0.1) and δ + 31 for `perm`. One family-wide value δ + 31 covers all three and is never too short. |
| **ctg** (J-ct-ag·h) | **δ + 2** | ring at s, traces at s + δ, the table's write at s + δ + 1 with the keep flag one frame late |
| J-allo-a | 601 (the ring's lifetime + 1; EU1's) | EU2's ring |
| J-iv-a, J-ta″ | as v10.7 declares for their hosts (unchanged here) | — |

**Why one value per family rather than per form.** A per-form value is where the two numbers came from: the host had to choose by reading `tc.bank`. A family-wide upper bound needs no flag and cannot be too short; the only cost is a longer coverage window on the record line and E (max_delay + 20 = δ + 51 frames instead of δ + 22). The per-form bounds (δ + 2, δ + 2, δ + 31) are printed beside as `tc.first_effect_bound`, a check that `guard.window_covers` reports, read by nothing.

**Event-gated first effects (CCEU1 EU1-m1).** The table's write is gated by the target's exposure, the bank's increment by his presence (ν). So the bound is certified on synthetic lives where both are on at every frame. `guard.window_covers` runs on all eight synthetic lives, one event-dense (his change and presence at every frame, every mask 1) and one event-sparse. **Label:** "an event-gated first effect may arrive later on real lives; coverage is certified on event-dense lives."

**Price.** EU1's v10.6-1 coverage line, ≈ 1.5 data-centre GPU-h, booked **beside, not in**, every set holding an act line (CCEU2 EU3-T2). The longer tc window raises its windowed share by at most 54/25 at δ = 3, so the line is ≤ 3.2 beside as an upper bound; central 1.5 until `perf.block_profile` measures it.

---

## 6. `seek.forecast`, L27 and `omission.stings`: placement sentences, nothing decided

**The common sentence (EU3's, carried verbatim; J-ct-ag·h now covered at every cell):** "On each act line, an estimate of how her randomised act moves him is part of her state. It is read only by her model of him, never by her code, her act head, her law, her marks, the state's rates, gain or keep flag, a row, a loss, a default, or the selection rule of any engineering arm. No act reads it, nor anything formed with it. No act is chosen by it. Under the contract it is formed in this life only, except on J-ta″, whose resting network for him (W₀•) holds the population's association of both persons' contexts with his futures (inherited, read only by his code; labelled)."

**What this file adds to it.**
- **No crossing is computed or read** anywhere (§3.2 item 4, §3.4). The banks' paths are logged; their crossings are never formed. The two registered scale statistics scale a read and are never evidence.
- The rate of J-ct-ag·h's table now reads only his own view, so on that line too nothing the rate does depends on her past draws, at every cell.
- G′, C, C-ct, P and X are statements of what the numbers mean, never levels. "On" is not representable on any line (no function maps a candidate act to an estimate of its effect). The record's "off" (the interventional direct effect with his responses at their law) is held in no state and computed, if at all, on validation only, read by nothing. **Nothing decides `seek.forecast`.**

**L27 (carried):** "L27 has no place on any act line. No row, level, loss or default values her acts by any estimate in 𝓗, by the bank, by the perm bank or by any crossing; the one inherited association on the act lines, J-ta″'s W₀•, is read only by his code and values nothing." **Nothing decides L27.**

**`omission.stings` (carried):** on the record line, E and the arm his non-arrival is timed by his own-view law S^{χ•} (now with the Λᵀ clause, so that law reads nothing of hers); never pooled with ET6's J-tc-a's mark or any other family's row; off = no timed mark. The banks pay on his no-change at every level (n.s.); `types_given_change` offered, never a level, never reported against this switch. J-ct-ag·h: written by construction (n.s.); J-iv-a n.s.; J-ta″ n.s.; J-allo-a EU2's (n.r.). Her draw and ghost rows and her own non-arrival are hers, outside the switch. **Nothing decides `omission.stings`.**

---

## 7. Training data and objective

**Data.** Seamless Interaction `official_split = train`, both people per 100-ms window through the harness's session cache and iterator over training/data/loader.py's features (65 per person: face and head 55, voice 9, word emissions 1; validity per window), after the one offline input stage (V2.pk-d, before R's pre-fit). Lives of 4–40 interactions; gaps by the harness's synthetic law ("shape in Δt set by construction; only the carry is scored"); chunks L = 600 at B = 64 plus 7·B pair rows. Each seat is "her" in turn. On Seamless her changes and implied draws are a recorded person's (label). Selection on `eval_disjoint` dev; tests on `eval_disjoint` test and `v3_split` test. Other similar real interaction data enter only through the same features and the same cleaning, with the vendor recorded per column (K4).

**Objective, the record line:**

L = Σ_r NLL(features^r_{t+τ} | μ^r_t(τ), σ^{2r}_t(τ)) + λ_time [L_time°(S^{χ∘}) + ½ L_time•(S•) + ½ L_time•(S^{χ•})] + L_type + λ_pair L_pair + β_VIB KL + L_self

**E and the arm:** + λ_G L_grow (−mean over his frames and the 64 bettors of ν_t g_{t,i}; arm: ν_t log E_{t,i}), gradient to B̃ and W_s only. **J-ct-ag·h:** EQ4's J-ct-a objective (the decoder NLL, λ_pair L_pair, β KL, L_self); the view changes no term. **Other lines:** their own, unchanged. L_self, the likelihood of her own recorded command, reaches only the act head, whose input is under sg.

**Why this objective gives her state what the Principles ask.**
- **P1, P2:** continuous features of both people through her own body map; learned change, types, timing, tables and bets; no label anywhere.
- **P3:** she reads him only through her R; `strong` live with D19 in EN2's form; `complete` booked beside, labelled broader. Nothing bounds mirroring (D171).
- **P4:** Claude reads no state; the export is v10's, from code°, which reads h^{χ∘} only.
- **P6:** no term rewards his expressions. L_grow is a log-likelihood ratio of his recorded outcomes and pays as much for predicting that he will not change as that he will; her act head reproduces her own commands; no estimate of her effect on him is read by any act.
- **Living with, persistence:** the tables and the bank's slow scale carry what was learned about this partner across turns and days on the absence clock; under the ties and the Schur null every estimate of her effect on him is formed in this life only (except J-ta″'s labelled W₀•).
- **The dyad as one system:** the tables hold, per lag, whose changes follow whose; E's bank holds how strongly his next changes depend on her draws beyond his own record.
- **Learned, not derived:** no behavioural law is written; the change map, tables, laws, act head and bettors are trained; the martingale, permutation, tie and Schur forms are statistical primitives and parametrisations with no behavioural content.

**Train against live (carried):** "on Seamless the draw rows are her recorded changes as the act head reconstructs them and the ghost rows are K draws of the head's law under the training regime's clipped law; their contrast is her recorded unexpected change against a Monte-Carlo compensator, centred only under T1 (and T2 for his columns): a proxy, not a placebo. Live, the draw is randomised. G′, C, C-ct and X hold for every parameter value, so training on implied draws can change their power live, never their sign under H₀^d."

---

## 8. Every objection from the EU critics against EU3, with its repair and where it sits

No serious objection was filed against EU3. Items addressed to EU1 that bind this line are included where this file answers them.

| # | Critic, objection | Repair | Where |
|---|---|---|---|
| 1 | CCEU1 EU3-m1: χ•'s definition drops ES4's clause that zeroes the Λᵀ block's non-his columns; without it C, G′'s step 3 and X fail | ES4's clause restored verbatim in the where-list; Proposition C's proof cites it as the measurability step, with the counter-case written; `guard.tcah_his_view_cols`; the same clause for J-ct-ag·h's χ• (`guard.ctgh_his_view_cols`) | where-list; §2.3; §2.4; §11.3 |
| 2 | CCEU1 EU3-m2: with a ridge inverse "partial" holds only up to the ridge | the null written with λ_T (one constant with T3, `iv.schur_same_ridge`); PSD proved at every λ_T; her columns 0 at every λ_T; label "partialled up to the ridge; exactly at 0 (FWL)"; `iv.schur_ridge_gap` printed | §4.3 |
| 3 | CCEU1 EU3-m3: union bound right; say why lags are not combined | the argument (a shorter lag reveals the label a longer lag must not see) and its label | §2.7 |
| 4 | CCEU1 EU3-m4 = EU1-m4; CCEU2: `guard.act_reader` v3 against v4 | one name, v4, everywhere in this file | AC-6; §11.3 |
| 5 | CCEU2 I-1: one bank flag; keep `mark_view` | `tc.bank ∈ {off, tilt, perm}` (`bank_form` an alias); `tc.mark_view ∈ {her_masked, his_own}` kept; `tcah` = (draw, bank off, rate his, mark his_own) | §13 I-1 |
| 6 | CCEU2 I-4: two `max_delay` values for E | one value per family: tc δ + 31, ctg δ + 2, J-allo-a 601; per-form bounds printed; proof per element | §5 |
| 7 | CCEU2 I-5, I-9: the tilt-bank guard and the `num.hard` blacklist | `guard.bank_no_crossing_reader`; no `num.hard` site on 𝓜, 𝓜 − 𝓜⁰, θ, g, E | §3.2 |
| 8 | CCEU2 I-11; EU3-T1: v10.6-13 carries only ŝ's bias | both biases from R's pre-fit; `acts.head_init_matches_prefit` | where-list; §4.6 |
| 9 | CCEU2 I-10: 64 GH nodes | 64 throughout J-ct-a-c; `ctg.gh_nodes_64` | §4.2 |
| 10 | CCEU2 I-16: nest names | `nest.eu3_et4H`, `nest.er6_tca` aliases of `nest.eu_on_et`, `nest.tcah_tca`; new `nest.ev6_eu3`, `nest.ctgh_ctg` | §13 I-16 |
| 11 | CCEU2 EU3-T2, O-6: coverage cost missing | ≈ 1.5 beside every set with an act line (≤ 3.2 upper with tc's longer window) | §5; §11.5 |
| 12 | CCEU3 EU3 objection 1 (and EU1 objection 4): the quantile for 𝓜̄ and `es4.read_sat` collide with the guard as worded | the guard's threshold clause narrowed to evidence levels; the two prints registered by name as offline scale statistics; `bank.scale_only_consumer`; the dispatch scan stays strict inside the forward pass | §3.2–3.3 |
| 13 | CCEU3 EU3 objection 2: `attn.feeds` and `ache.ages` listed inside the no-place list | two cells of their own: "no place on any act line" (`ache.ages`: its placement is [P-EU2] C's; `attn.feeds`: its site is the body family's) | §10 |
| 14 | CCEU3 EU3 objection 3: the S5 label | "and no bank value is reported as evidence for or against S5" | §3.1 |
| 15 | CCEU3 EV slot text: J-allo-a under the contract with EU2's column | AC-1…AC-10 bound item by item; its column in §10 is EU2's A cells as table J carries them | §4.5; §10 |
| 16 | CCEU2 item 1 (to EU1; binds here): which duration a "fades" decay reads | every act-line decay reads D_clock; stamps Δ_raw; D_flow only J-iv-a's key ring under "moves" | where-list |
| 17 | CCEU2 item 8 (to EU1; binds here): draws keyed by chunk position | every act draw and ghost key by the real-frame counter; `iter.pad_identity` | where-list |
| 18 | CCEU1 EU1-m1 (to EU1; binds here): `window_covers` on one life | all eight synthetic lives, one event-dense and one event-sparse; the event-gating label | §5 |
| 19 | CCEU1 EU1-m3 (to EU1; binds here): the freeze clause and `cleared_at_gap` | the five act lines freeze every ring, trace and window; none declares `cleared_at_gap` | AC-5 |
| 20 | (found here) this slot forbids computing any crossing; EU3's (iii-b) counted crossings offline | (iii-b′): fixed-time values on shifted dyads; no hook may count or flag 𝓜 against an evidence level | §3.2 item 4; §3.4 |
| 21 | (found here; EU3 open item 5) J-ct-ag's rate reads her masked view, so P holds at pull off only | J-ct-ag·h: the rate from his own view, +20 tokens, Proposition C-ct at every cell; ET6's J-ct-ag a nest | §1.2; §2.4 |
| 22 | (found here) EU1's B.8 label states the bank bound as a sum over bettors; EU3's as a union over lags | both valid; v10.7 prints this file's sentence | §2.7 |

---

## 9. Arms, engineering, baselines, decision rules, ablation predictions

**Reported arms** (gate scale; never pooled; never chosen by L_pred): `tc.rate_view = her`; `bank_form` ∈ {tilt (main), perm}; `bank_read` ∈ {centred (main), raw}; λ_G = 0; `iv.prior_her_null = zero`. **Offered, never a level:** `bank_outcome = types_given_change`. **Nest only (phase 0b):** `ctg.rate_view = her`. **Rule-A arms** (held-out L_pred, cells never pooled, K4 flip check): `grow_upstream` ∈ {off, on} (lineage-tainted) and EQ6's; nothing on 𝓗's construction.

**Engineering registry (never by loss, never operator rows):** the record line and J-ct-ag·h by argument; ε_max = 3; K + 2 slots and the law per regime; real-frame keys; `ghost_k` and its rule; `tc.c0_tie`, `ctg.c0_tie`; `ctg.draw_form = ghost`; `ctg.rate_view = his`; `iv.prior_her_null = schur` and λ_T; GH 64 nodes, ϖ, ζ; ω_max = 19/36,000; 𝓜̄'s rule; Λ; the bet cap 4; J = 64; the ½ weights; the probe shift (≥ 60 s); both head-start biases; the calibration band; EQ5's memory order; the `max_delay` declarations; `fd` (option, unbooked).

**Baselines** (same cleaned inputs, `fair.same_inputs`): ET6's J-tc-a closed (`nest.tcah_tca`) for the record line; ET6's J-ct-ag (`nest.ctgh_ctg`) for J-ct-ag·h; ES4's E-ES1′ (the record line + `free64` fed by the draw-minus-ghost trace, equal state and views) for E; EQ6 main; J-tc-inn; each line's host without acts; the harness's GRU, Mamba-2 and GDN at ≈ 1.5 M (≈ 2.1 M beside E); the GRU with a cloglog hazard head.

**Decision rules (fixed before training; prints, not set selection):**
1. **The record line is printed as run-ready if** (i) its L_pred is within one seed SD of ET6's J-tc-a closed and (ii) `et4.count_null_pull_on`, `guard.tcah_one_way` and `guard.tcah_his_view_cols` pass in phase 0b. Whether it joins any set or wave is the operator's.
2. **E is printed as run-ready if** (i) its L_pred is within one seed SD of the record line's; (ii) `guard.act_reader` v4 (a), `guard.tcae_one_way`, `es4.growth_null`, `et4.perm_exact`, `es4.his_view_blind`, both crossing guards and `bank.scale_only_consumer` pass; (iii) (iii-a) and (iii-b′) hold on Seamless's implied draws after the calibration gate. Live, nothing is decided: the draw bank, the ghost bank and (if run) the perm bank are printed side by side.
3. **J-ct-ag·h is printed as run-ready if** its L_pred is within one seed SD of ET6's J-ct-ag and `ctg.count_null_pull_on`, `guard.ctgh_one_way`, `guard.ctgh_his_view_cols` pass.
4. I as ET4's; decisive negatives (E-ES1′, ES1′, ES1″) printed if they hold.

**Ablation predictions** (Principle 5; written before anything is built):
1. **The Λᵀ clause (synthetic loop, her draws moving him, then β = 0 under H₀^d):** with the clause, the record line's draw-minus-ghost counts are centred on every column of his at pull on; with χ• keeping all 20 Λᵀ columns, they are not, and the residual grows with how strongly his rows follow her columns.
2. **J-ct-ag·h against J-ct-ag (synthetic, pull on):** centred on every column of his; ET6's J-ct-ag shows a residual on every column at pull on and none at pull off.
3. **Power cost:** on Seamless, J-ct-ag·h's L_pred is within one seed SD of J-ct-ag's (the rate loses her rows, which the decoder still reads through h^{χ∘}).
4. **(iii-b′) against (iii-b):** on synthetic shifted dyads with a calibrated null, the fixed-time mean is ≤ 0 within its interval; with a deliberately miscalibrated null it is > 0, and the label fires without any crossing being formed.
5. **Scale registration:** a stub reading `bank.scale_q90` outside the read raises; a stub counting crossings raises.
6. **Ridge:** `iv.schur_ridge_gap` is linear in λ_T to first order on the synthetic population of EU3's prediction 4, and her columns are 0 at every λ_T.
7. EU3's predictions 1–7 stand.

---

## 10. Settings rows ([P-EV6]'s column, which replaces [P-EU3]'s; placement facts; no switch decided; no default labelled chosen)

(n.r. = not representable; n.s. = not separable; every n.r. or n.s. cell is not drawn and is printed.)

| Switch or row | Record line J-tc-a·h | E and the perm arm on it | J-ct-ag·h | J-iv-a (Schur null) | J-ta″ | J-allo-a (EU2's A cells, as table J carries them; EV5 owns them) |
|---|---|---|---|---|---|---|
| **No-place list** (`hostile.binds`, `bond.any`, `detach`, `letgo.operator`, L25, L27, `protest.valued`, `disclose.valued`, guests' templates) | no place; no row reads C's draw or ghost rows, h or any contrast; nothing releases | no place; no row reads the bank, the perm bank, a scale statistic or any crossing | no place | no place; no row reads Γ or Γ♭ | no place | no place; "a share is not a name" |
| **`attn.feeds`** | no place on any act line (its site is the body family's) | no place | no place | no place | no place | the body family's site (EU2's) |
| **`ache.ages`** | no place on any act line (its placement is [P-EU2] C's) | no place | no place | no place | no place | no place (A) |
| **`seek.forecast`; L27** | §6's sentence; certificate (a); O7-9…O7-12; formed in this life only (tie); "on" n.r.; the record's "off" held in no state. **Nothing decided.** L27: no place | + O10-4 (G-5 label), O10-5, O10-6, O10-7 (its own label); both crossing guards; **no crossing computed or read anywhere**; two scale statistics registered, never evidence; S5 clause. **Nothing decided** | event-count form; O5-8, O5-10; formed in this life only at every cell (C-ct). **Nothing decided** | certificate (b), T3; her columns born at 0 at every ridge. **Nothing decided** | certificate (a); W₀•'s inherited association named. **Nothing decided** | O8-1…O8-5 guarded; no estimate held; his responses data |
| **`omission.stings`** | his mark timed by his own-view law (Λᵀ clause in force); off = no timed mark; never pooled with ET6's J-tc-a's mark; her rows outside. **Nothing decided** | the same; the banks pay on his no-change at every level (n.s.); `types_given_change` offered, never a level, never reported against this switch | written by construction (n.s.) | n.s. | n.s. | n.r. |
| `self_nonarrival` | her timed mark from h^{χ∘} | the same | — | — | — | — |
| **Joint (pull, floor) row; prior pull** | every cell; birth at C̄₀ at either pull; C at every cell; label: "under the tie, at pull on her draw-against-ghost contrast relaxes toward none, not toward the population's; the population's her → him contingency is held in both rows equally, so her forecast of him at birth keeps it" | the same; G′ and X at every cell; the bank has no population point: "evidence is never inherited" | **▲ C-ct at every cell** (was P at pull off only); the same tie label for `ctg.c0_tie` | both §4.3 labels per cell, "up to the ridge" added; pull on and off coincide on her-key columns (n.s.) | (off, > 0) n.s.; W₀•'s label | n.s. |
| **Permanence floor** | r_min clamps the rate; C at every floor | r_min clamps the rate and ã; any ã ≤ 1 keeps P1′, G′, C, X | r_min clamps the rate; C-ct at every floor | sets a rate only | sets a rate only | does not reach |
| **`own.time`** | clock {raw; warped; stopped} reaches the decays through D_clock; only fades (toward C̄₀ tied) | only fades (bank and twin toward log ω) | only fades; "moves" n.r. | "moves" advances the key ring (D_flow); "only fades" holds it | only fades; "moves" n.r. | body both; ring held |
| **`mourn.drains`, `drain_scope`, `partner_maps`** | C → C̄₀ whatever the pull; under the tie a drain zeroes the contrast; scopes {whole; his quadrants with draw and ghost rows onto him} | 𝓜, 𝓜⁰ → 0, rings emptied; both scopes drain the bank | C → C₀ tied; the contrast zeroed | toward S₀′; a full drain zeroes the joint Γ's her columns | toward W₀ | (i) n.r. / (ii) mask, none chosen |
| **Singular evening; `keep_singular`; keep criterion** | G5: a frame's mass × n, the ghost row a K-mean ≤ 1; label: "at keep or ς levels above off the draw and ghost rows also differ by her draw's effect on her own later weights; printed, not removed"; C at keep and ς off. No level chosen | the bank has no write weight (≤ 8 nats per frame at every level); residual printed | the same label; C-ct at keep and ς off | EQ5's G5 line | EQ2's G5 per arm | `reader_only` |
| **Erasing or overlaying; `cause_birth`; `write_depth`** | erase only, by decay; `cause_birth`, `write_depth` no place | erase only; no place | erase only; no place | erase only; n.r. | erase only; n.r. | erase; `cause_birth` no place |
| **ϑ_N** | no site | no site | no site | no site (warning) | no site (warning) | the share field; live-change fact; no level |
| **K4, readings, shares; K4b; K9/Q36; `send_snippets`; habit exponents** | K4 at (0.4, 0.2, 0.4), word clause at 1, (iii) two forms, per vendor; the others no place | ν carries his whole-seat `k4_write` | as EQ4 | as EQ5 | as EQ2 | per setting (EU2's) |
| **Principle 3; D171; D19** | `strong` live, `complete` booked beside, labelled broader; nothing bounds mirroring; D19-tc evaluation, read by nothing | doors pinned for E and the arm | as EQ4 | as EQ5 | as EQ2 | `strong`; doors extended (EU2's) |
| **Drawing** | n.r./n.s. cells not drawn; never pooled across lines or `tc.source` | `bank_form` never pooled | never pooled with ET6's J-ct-ag | the same | the same | EU2's gate cells |
| **Engineering this file fixes (never rows, never Rule A on 𝓗)** | line of record by argument; Λᵀ clause; ε_max; K + 2; real-frame keys; tie; head start; `max_delay` δ + 31 | 𝓜̄'s rule and its registration; (iii-b′); Λ; ω_max | `ctg.rate_view = his`; χ• for ctg; `max_delay` δ + 2; 64 nodes (J-ct-a-c) | `schur` and λ_T; memory order | `gap_substep` on the map path | the contract only; `max_delay` 601 |

**Not switches** (labelled so): every engineering entry above; `tc.rate_view`, `ctg.rate_view`, `tc.mark_view`; `null_view`; `bank_outcome`; the two scale statistics; δ and the input stage (measurements).

---

## 11. Implementable directly

### 11.1 Forward pass: the record line, with E and the arm on run-level flags (`Family.step` on v10.7; 30 lines from `def` to `return`; EU3's, comments updated)

```python
def tcar_step(inp, sch, st, W, cfg):                                      # J-tc-a·h, the acts line of record; cfg.bank in {off, tilt, perm}. v10.7 runs W.gap_substep first, re-forms the draw
    st = tree_where(inp.reset, W.init_state(cfg), st)                     # birth: C <- C0 tied (ghost rows = draw rows); Mw = M0 = 0; rings, traces, ages, buffer zero
    C, Mw, M0, ring, b, chi, xb, s, win, lawx, lawo, hb, buf, pprev, P = st   # C [B,L,27,20] f64; Mw, M0 [B,64] f64 (bank only); lawo, hb: his own view held before t
    f, v = inputs.clean(inp.f_raw, inp.face_present)                      # cleaned once offline (V2.pk-d)
    win = cat([win[:, :, 1:], p3.code_input(f, v, inp.rd, inp.u, cfg)[:, :, None]], 2)
    xi = W.E.last(W.E.body(win).float()); um = sch.rho[:, None, None] * W.gamma_hat() * (xi - xb); q = um.pow(2).sum(-1)
    eps = hard.step('chg', q.detach(), 1.0, soft=sigmoid(log(q + 1e-12) / sch.Te[:, None])) * inp.pres   # line (1), both seats; registered hard site
    xb0, xb = xb[:B, 0], xb + eps[..., None] * (xi - xb); typ = softmax(W.Wp(um), -1)
    lawm = W.law.seat_mix(lawx, lawo)                                     # marks: hers from h^chi_o, HIS FROM HIS OWN VIEW h^chi_b
    lS0, lS1 = (W.law.logS(lawm.double(), a.double()) for a in (s, s + W.Dt))    # [B,2] fp64
    na = W.o(inp.u) * inp.pres[:B] * (1 - eps[:B].detach()) * hard.cmp('mark', lS1, '<=', log(.05))
    s1 = W.clock(s, eps[:B], na, inp.pres[:B], pprev, sch.gap, inp.u)
    e, d, K = cat([eps[:B, ..., None] * typ[:B], na[..., None]], -1), inp.act_draw, cfg.ghost_k
    zs = cat([d.eps[:, None], inp.ghost[:, :K]], 1)                       # [B,1+K,32]: her draw, ghost slots 0..K-1 (layout K+2; K, K+1 never read here)
    eh = W.change_of(win[:B, 0], W.frame_cmd(d.q, d.z_act[:, None] + (d.s[:, None] / 2).exp() * zs, inp.m_her), xb0).detach() * d.valid[:, None, None]   # [B,1+K,8]
    if cfg.bank != 'off':                                                 # E or the perm arm: increment from what was held before t, his own view only
        pD = -expm1(lS1[:, 1] - lS0[:, 1]); c = cat([1 - pD[:, None], pD[:, None] * W.type_pi(lawo)], -1).float()
        o, nu = cat([1 - eps[:B, 1, None], e[:, 1, :8]], -1), pprev[:, 1] * (1 - sch.gap) * W.k4_write_him(inp.u)
        g = W.bet(cfg.bank, b, ring, hb.detach(), c, o, K)                # tilt: draw trace minus K-mean ghost trace (G'); perm: log((K+1)q0/sum q) at lags Lambda (X)
        la = -W.Dt_step(inp.dt, sch.gap) * softplus(W.Wat(hb.detach())); Mw, M0 = logaddexp(log(W.omega()), la + Mw) + nu[:, None] * g.double(), logaddexp(log(W.omega()), la + M0)   # no crossing is ever formed
    src, xe = cat([eh[:, 0], eh[:, 1:].mean(1), e[:, 1]], -1), W.exposure(v, inp, inp.u)    # [B,25]: draw, K-mean ghost, his changes and mark
    C = C + expm1(-cfg.step_time(inp.dt, sch.gap, inp.u)[:, None] * W.rate(hb, inp.u)).double()[..., None, None] * (C - W.C0_tied(inp.u)) + W.outer(buf, inp.keep_n).double()   # rate from HIS OWN VIEW
    ring, old = W.ring_push(ring, src, xe[:B], sch.gap, members=eh if cfg.bank == 'perm' else None); b1, chi1 = W.traces(b, chi, old, sch.gap)
    P = W.pair_accumulate(P, eps, typ, xe, sch.pair)                      # segment-sum kernel; deterministic in guard runs
    lC = log(C + W.gbar()).float(); h, hx, hb1 = W.views(lC, W.contrast(lC), b1, (W.ONE, W.CHI_O, W.CHI_B))   # one MLP_c call on 3B rows; CHI_B keeps his rows, his columns, his Λᵀ columns only
    lawx1, lawo1, law1 = W.law(hx.float()), W.law(hb1.float()), W.law(h.float())          # hers; his own view (mark, rate, null); his read
    rd = tanh((Mw - M0).float() / W.Mbar_per_scale()) if cfg.bank != 'off' else None   # Mbar: registered scale statistic, fixed at the gate; his targets only
    mu, var, cd_her = W.read((hx, h), rd, xb[:B], (lawx1, law1), s1, inp.tau, inp.seat, p3.kappa(inp.kappa, inp.u))
    buf = ((1 - sch.gap) * W.sing(hx, inp.u), b, chi, e, xe[:B])          # gain from h^chi_o; moment t written at t + 0.1 with its own keep flag (hard site 'keep' in W.keep)
    return (cd_her, mu, var, dict(eps=eps[:B].detach(), na=na, s=s, xb=xb[:B], lawp=lawm, mu01_her=W.mu01_her(hx, xb[:B], lawx1), rd=inp.rd_index, P=P, M0=M0)), (C, Mw, M0, ring, b1, chi1, xb, s1, win, lawx1, lawo1, hb1, buf, inp.pres[:B], P)
```

Notes:
- **Predictability:** the bank's increment uses `b` (traces through t − δ), `hb` (his own view at t − 1, with his Λᵀ columns only), `lawo` and `pprev`: F_{t−1}-measurable. `M0` reads only ω, `la` and the gap schedule.
- `W.Mbar_per_scale()` returns the two frozen numbers set from the registered `bank.scale_q90`; no code inside the step compares 𝓜 with anything.
- Hard sites `chg`, `mark` and `keep` go through `num.hard`; the gap bit and Δ comparisons are input-only and exempt.
- At `bank = off` the function is ET4's H (`nest.eu3_et4H`) and EU3's record line (`nest.ev6_eu3`).

### 11.2 J-ct-ag·h's step: ET6's `ctgag_step` with one line added and four changed (29 lines from `def` to `return`)

```python
xib = einsum('blij,bli->blj', Lam, W.chis_b * b1) * W.his_cols        # his trace rows only; non-his Λᵀ columns zeroed (χ•'s clause)
h, hx, hb = W.mlpc_views(lC, xi, xix, xib, (W.ONE, W.CHI_O, W.CHI_B)).split(B)   # one MLP_c call on 3B rows; hb = h^chi_b
rate = maximum(softplus(hb_prev @ W.Wr.T), W.rmin(inp.u)) if cfg.pull_on(inp.u) else W.rmin(inp.u).expand(-1, L)   # from HIS OWN VIEW at t-1
```
The first line is added after ET6's `xi, xix = …` line; the second replaces its `h, hx = …` line; the third replaces its `rate = …` line, reading `hb_prev`, h^{χ•}_{t−1} from the state tuple (the unpack and the return each gain one [B, 128] entry `hb`). At `ctg.rate_view = her` the third line reads `hx` and the step is ET6's bit for bit (`nest.ctgh_ctg`).

### 11.3 Phase-0b tests (synthetic tensors; acceptance tests of the numerics, not tuned on, not evidence about any behaviour)
- **Contract group:** `guard.act_reader` **v4** with tangent, value and forced-flip coverage over each family's `max_delay` + 20, on all eight synthetic lives (one event-dense, one event-sparse); `guard.window_covers` with `tc.first_effect_bound` printed; `guard.realised_paths`; `guard.leaf_pure` on the declared slices; `num.sg_transparent_jvp`; `guard.act_draw_no_future`; `acts.implied_eps_scope`; `acts.head_same_form` (five heads); `en3.eps_clamp`; `acts.eps_max_one_constant`; `acts.head_init_matches_prefit` (both biases); `acts.ghost_iid`; `acts.ghost_replay_exact`; `acts.ghost_law_matches_draw`; `acts.ghost_slots_disjoint` at K ∈ {1, 4}; `iter.pad_identity` for act draws and ghost keys; `slot.conform.gap_fold`; `slot.conform.absence_freezes_rings`; `slot.conform.routes`; `rows.no_place`; `guard.eval_unread`; `guard.lineage_*`; `mem.reserved`.
- **The record line:** `guard.tcah_one_way`; **`guard.tcah_his_view_cols`** (perturb her columns of C, every entry outside χ•'s kept set, her trace rows: h^{χ•}, a^C, S^{χ•} bit-identical; negative control: χ• without the Λᵀ clause must fail it); `et4.count_null_pull_on` at every cell and column, with its negative controls; `tc.draw_ghost_null` per column; `tc.nonneg_counts`; `p3.her_state[ev6_r]`; `num.stack_views_equal`; `nest.ev6_eu3`; `nest.eu3_et4H`; `nest.tcah_tca`; `nest.er6_tca`.
- **E and the arm:** `es4.omega_cap`; `es4.growth_null`; `es4.his_view_blind`; `guard.tcae_one_way`; `guard.er3_grow_no_act`; `es4.read_bank_his_only`; `et4.m0_twin`; `et4.slot_layout`; `et4.perm_exact` with its leaky-q control; `guard.perm_no_crossing_reader`; `guard.bank_no_crossing_reader` (with the blacklist and the hook-registration check); **`bank.scale_only_consumer`**; `nest.es4_E`.
- **J-ct-ag·h:** ET6's J-ct-ag group; **`ctg.count_null_pull_on`** (every cell, every column of his, exact enumeration; negative control `ctg.rate_view = her` at pull on); **`guard.ctgh_one_way`**; **`guard.ctgh_his_view_cols`**; `ctg.draw_ghost_null` per column; `nest.ctgh_ctg`; `nest.eq4_ctga`; J-ct-a-c only if booked (`ctg.gh_nodes_64` and the rest).
- **J-iv-a:** `iv.prior_her_null_schur` (PSD at the filed λ_T; T3 passes; her columns 0 at birth and after a full drain); **`iv.schur_same_ridge`**; `iv.schur_ridge_gap` (print); `nest.eq5_jiva_code`; `nest.eq5_jiva`; `iv.z_recompute_equal`; `mem.step2_auto`.
- **J-ta″, J-allo-a:** their groups; `ta.gap_redraw`; `acts.twin_same_draw`.
- Every bit-for-bit test under deterministic kernels at equal shapes; batch-shape comparisons at 10⁻⁶ relative fp32.

### 11.4 Training recipe (EU3's, carried)
AdamW, lr ∈ {3·10⁻⁴, 10⁻³} at the gate, cosine to 10 %, clip 1.0; fp64 for C, decays, log-survivals, c• before its cast, 𝓜 and 𝓜⁰; fp32 for laws, decoder, θ, g, members ring; bf16 for MLP_c's and E's bodies; TF32 off. B = 64 plus 7·B pair rows; L = 600; state carried and detached across chunks; C, 𝓜, 𝓜⁰ checkpointed every 50 frames. One epoch; the K4 phase in the last 20 %. Trained from scratch (taints). Run order: phase 0a (input stage, R's pre-fit, the two head-start statistics, `qc.dead_time` and so `max_delay`, readings cache, κ̂ per block); phase 0b (§11.3); the gate (20 % runs; `es4.read_sat` two-sided; `bank.scale_q90` read); freeze; main.

### 11.5 Parameters, state, inputs, outputs, cost, memory, GPU-hours
**Parameters (strong; R not counted):**

| Block | Shape | Count |
|---|---|---|
| change encoder E, γ, W_p (EQ6's) | E over 8 frames × (65 + 65 validity) → 32; γ ∈ ℝ^32; W_p ∈ ℝ^{8×32} | as EQ6 |
| C̄₀ (tied), γ̄, γ̄^q, ω_{ℓ,q} | 1,520 distinct of 2,160 per stream; per lag and quantity | ≈ 1.6 k |
| MLP_c (one weight set, three masks) | 2,240 → 256 → 128 with masked LN | ≈ 0.61 M |
| W_r | 4 × 128 | 0.5 k |
| MLP_ℓ, L^r, B^r, D_θ, VIB, Π | EQ6's | ≈ 0.8 M |
| act head MLP_g, Conv_g (EN3's) | ≈ 0.66 M | 0.66 M |
| **record line total** | | **≈ 2.08 M** |
| E adds: B̃ 64 × 9, W_s, W_ã 64 × 128 each, w_ω 64, P fixed | | ≈ 0.02 M (E ≈ 2.11 M) |
| J-ct-ag·h | ET6's J-ct-ag; no parameter added | ≈ 1.92 M |

**State per stream:** record line ≈ 25 KB (C 2,160 fp64, ξ̄ 2 × 32, s 2, ring ≤ δ + 1 frames × 25 rows, traces 4 × 27, the three held views 3 × 128, laws); E ≈ 26 KB (+ 𝓜, 𝓜⁰ 2 × 64 fp64); arm + members ring ≤ 5.4 KB at K = 4; J-ct-ag·h ≈ 17.5 KB (+0.5 KB for h^{χ•}). **Inputs per frame:** both persons' 65 features and validity, `inp.act_draw` [32], `inp.ghost` [K + 2, 32], Δt, the gap bit, operator rows u. **Outputs:** both persons' (μ, σ²) at the requested horizons; her 0.1-s forecast; code° (`ActReadable`, form `draw`, certificate (a)) and her act; aux.

**Cost per frame, live, B = 1:** record line ≈ 4.4–5.2 M MAC; E ≈ 4.5–5.5 M; J-ct-ag·h ≈ 3.9–4.9 M (J-ct-ag's plus one MLP_c row, ≈ +0.53 M); well inside the 10-Hz Mac budget. **Training memory** (B = 64, L = 600; from shapes; `mem.reserved` replaces it): record line ≥ 9.3 GiB headroom on 24 GB, E ≥ 9.2, J-ct-ag·h ≥ 11.5 (J-ct-ag's ≥ 12 less the third view's activations), J-iv-a's first gate 2.1–2.6 (with automatic step 2), J-ta″ ≥ 6.4.

**GPU-hours** (data-centre = A100-80G class; arithmetic, not measured; net of phase 0b; κ̂ on CCEU2 §3's footing):

| Block | Data-centre | κ̂ 4090 / 3090 | Home h 4090 / 3090 | Beside (not in) |
|---|---|---|---|---|
| **record line J-tc-a·h** | **10.4** | 1.18 / 1.66 | **12.3 / 17.3** | `ghost_k` cell +0.92; coverage ≈ 1.5 (≤ 3.2) |
| **E on it** | **15.2** | 1.18 / 1.66 | **17.9 / 25.2** | `ghost_k` +0.93; confirmation gate +0.47 |
| I (hosted) | 13.0 | 1.10 / 1.54 | 14.3 / 20.0 | +0.38 |
| **J-ct-ag·h** (on EQ4 main 21.9) | **≈ 8.8** (7.95 + 8–15 % for the third view; 8.6–9.1) | ≈ 1.16 / 1.51 | **≈ 10.2 / 13.3** | — |
| J-iv-a with the Schur null (on EQ5 gates) | 4.85 | 1.25 / 1.65 | 6.1 / 8.0 | step 2 +8 % if it fires |
| J-ta″ (on EQ2 memory) | 8.6 | 1.34 / 1.85 | 11.5 / 15.9 | — |
| contract 0b group | 0.3 | — | 0.4 / 0.5 | — |
| **all four act adders + contract** | **≈ 33.0** | — | **≈ 40.5 / 55.0 h (1.7 / 2.3 days)** | coverage beside |

**Set sums for scale only** (none ranked, none proposed; the final set is the operator's), on CCEU2's base 184.10, home days at κ 1.3 / 1.6 / 2.0: base + the record line 194.5 (10.54 / 12.97 / 16.21); base + E 199.3 (10.80 / 13.29 / 16.61); base + every act line with its host (EQ4 main, EQ5 gates, EQ2 memory) ≈ 274.8 (14.89 / 18.32 / 22.90). The coverage line sits beside each.

---

## 12. The freeze: what is fixed before any run

Everything in this table is fixed now or by a rule written now and measured once in phase 0a or at the gate, then frozen. None of it is chosen by a loss formed with 𝓗, none is an operator row, and none sets a switch.

| # | Item | Fixed value or rule | Fixed how | Checked by | Never moved by |
|---|---|---|---|---|---|
| F1 | the acts line of record | J-tc-a·h, displays (1·r), (2·r), (3·r) byte-identical to EU3 (917 / 937 / 1,020) | argument (§1.1) | `nest.ev6_eu3`, `nest.eu3_et4H` | any loss, arm or score |
| F2 | E and the arm on it | (2·E), (3·E), (2·E-p) byte-identical; one flag `tc.bank ∈ {off, tilt, perm}` | argument | `nest.es4_E` | L_pred (reported side by side) |
| F3 | his own view χ• (both tables) | ES4's clause verbatim, Λᵀ non-his columns zeroed; 440 of 2,240 (tc), 356 of 1,936 (ctg) | proof (§2.3–2.4) | `guard.tcah_his_view_cols`, `guard.ctgh_his_view_cols` | — |
| F4 | rate and mark views | `tc.rate_view = his`, `tc.mark_view = his_own`; `ctg.rate_view = his` | argument | `et4.count_null_pull_on`, `ctg.count_null_pull_on` | Rule A (outside it) |
| F5 | the contingency line | J-ct-ag·h (646 / 725) | argument (§1.2) | `nest.ctgh_ctg` | any loss |
| F6 | ties | `tc.c0_tie = on`, `ctg.c0_tie = on` | parametrisation | the count nulls | the pull level |
| F7 | the influence null | `iv.prior_her_null = schur` at T3's λ_T | argument | `iv.prior_her_null_schur`, `iv.schur_same_ridge`, `nest.eq5_jiva_code` | `iv.prior_null_cost`, `iv.schur_ridge_gap` |
| F8 | noise law | ε_max = 3; clipped normal in training, truncated live | registry | `acts.eps_max_one_constant` | — |
| F9 | ghost layout and keys | K + 2 slots, fixed claims; keys by real frame | registry | `acts.ghost_slots_disjoint`, `iter.pad_identity` | — |
| F10 | `ghost_k` | ∈ {1, 4} by ES6's rule (step time and synthetic null) | rule now, value in phase 0b | `tc.draw_ghost_null`, `ctg.draw_ghost_null` | loss |
| F11 | head start | ẑ^act and ŝ biases from R's pre-fit | rule now, value in phase 0a | `acts.head_init_matches_prefit` | — |
| F12 | calibration gate for placebo prints | clip share within 0.135–0.54 % | registry | `acts.placebo_after_calib` | 𝓗 |
| F13 | the read scale 𝓜̄ | max(10, `bank.scale_q90`) per forgetting scale | rule now, value at the gate's end | `bank.scale_only_consumer` | any loss; frozen for the main run |
| F14 | bank constants | ω_max = 19/36,000; Λ = {δ, δ + 3, δ + 10, δ + 30}; bet cap 4; J = 64; ½ weights | registry | `es4.omega_cap` | — |
| F15 | `max_delay` | tc δ + 31; ctg δ + 2; J-allo-a 601; window + 20 | proof (§5); δ in phase 0a | `guard.window_covers` on eight lives | — |
| F16 | guards and names | `guard.act_reader` v4; one-way and view-column guards; both crossing guards; blacklist | registry | negative controls | — |
| F17 | evaluation hooks | (iii-a), (iii-b′) (fixed-time), `es4.read_sat`, `bank.scale_q90`, ghost bank, lesions, `iv.schur_ridge_gap`; **no crossing hook** | registry | `guard.eval_unread`, hook-registration check | — |
| F18 | decision rules and ablation predictions | §9 | written now | — | results |
| F19 | GH nodes (J-ct-a-c, unbooked) | 64, ϖ = w/√π, ζ per regime | registry | `ctg.gh_nodes_64` | — |
| F20 | EQ5 memory order | step 1; step 2 automatic below 2.5 GiB over 50 steps | rule | `mem.step2_auto` | loss |
| F21 | `fd` | written, unbooked | — | `nest.fd_off` | any data rule |
| F22 | recipe | §11.4 (lr grid at the gate by held-out L_pred, a fit metric not formed with 𝓗) | registry | — | — |
| — | **not fixed here** | every operator switch row; which set or wave any line joins; the final training set | the operator's | — | — |

---

## 13. The interface this file needs from v10.7 (EV1 writes it in parallel)

| # | Item | What the act lines need | From |
|---|---|---|---|
| I-1 | **family flags** | `tc.bank ∈ {off, tilt, perm}` (one flag; `bank_form` alias); `tc.bank_read`; `tc.rate_view ∈ {his, her}`; `tc.mark_view ∈ {his_own, her_masked}`; alias `tcah` = (draw, bank off, rate his, mark his_own), `tcae` = E on it; **`ctg.rate_view ∈ {his, her}`** with alias `ctgh` = (ghost form, tie on, rate his); hosted as **[P-EV6]**, retiring [P-EU3] into it | CCEU2 I-1 |
| I-2 | **views** | a third mask χ• for the ctg family (his rows, columns, trace rows; Λᵀ non-his columns zeroed) in the same stacked MLP_c call; `W.CHI_B` for tc carrying the Λᵀ clause | CCEU1 EU3-m1 |
| I-3 | **ghost layout and keys** | `inp.ghost` [B, L, K + 2, 32]; act draws and ghosts keyed by the real-frame counter (`iter.keyed_stream`) | CCEU2 item 8 |
| I-4 | **leaves and lattice** | EU3's I-3 slices unchanged; ctg's h^{χ•} declared `realised` | v10.6-3 |
| I-5 | **`max_delay` per family** | tc δ + 31; ctg δ + 2; J-allo-a 601; `window_covers` on eight lives incl. event-dense and event-sparse; `tc.first_effect_bound` print | §5; CCEU1 EU1-m1 |
| I-6 | **durations** | D_clock for every act-line decay; Δ_raw for stamps; D_flow for J-iv-a's key ring under "moves" | CCEU2 item 1 |
| I-7 | **`num.hard` and the blacklist** | sites `chg`, `mark`, `keep`; none registrable on 𝓜, 𝓜 − 𝓜⁰, θ, g, E | CCEU2 item 6 |
| I-8 | **guards** | `guard.act_reader` v4 (one name); `guard.tcah_one_way`, **`guard.tcah_his_view_cols`**; **`guard.ctgh_one_way`, `guard.ctgh_his_view_cols`**; `guard.tcae_one_way`; `guard.perm_no_crossing_reader`, `guard.bank_no_crossing_reader` with B.4's wording narrowed to "any threshold read as evidence (log(1/α), log 20, or any level reported as evidence)" and **no crossing hook registrable**; **`bank.scale_only_consumer`** | CCEU3 obj. 1; EU1 obj. 4 |
| I-9 | **registered scale statistics** | `bank.scale_q90`, `es4.read_sat`: offline, outside the forward dispatch, at the gate's end (and the main run's end for the second); listed in B.4 by name | CCEU3 ruling 8 |
| I-10 | **evaluation hooks** | (iii-a); **(iii-b′) `es4.null_calib_fixed_time`** in place of (iii-b); the ghost bank; `tc.draw_as_ghost`, `ctg.draw_as_ghost`; `acts.implied_pit`; `iv.prior_null_cost`; **`iv.schur_ridge_gap`**; `ctg.centre_bias`, `ctg.centre_scale` | §3.4; §4.3 |
| I-11 | **inits** | `Family.inits`: ẑ^act's and ŝ's biases from R's pre-fit; `acts.head_init_matches_prefit` | CCEU2 EU3-T1 |
| I-12 | **registries** | engineering: EU3's I-10 list, plus `ctg.rate_view = his`, λ_T as one constant with T3, the `max_delay` declarations; reported arms: `tc.rate_view = her`, `bank_form`, `bank_read`, λ_G = 0, `iv.prior_her_null = zero`; never in Rule A: all of these and `fd` | B.6 |
| I-13 | **routes** | O7-9…O7-12; O10-4 (G-5 label), O10-5, O10-6, O10-7 (own label); O5-8, O5-10; EQ5's O6; EQ2's; O8-1…O8-5 | B.7 |
| I-14 | **labels (B.8)** | §2.7's lag sentence (replacing "sum over bettors"); §3.1's S5 clause; §4.3's ridge label; §5's event-gating label | B.8 |
| I-15 | **gap rule** | `SecondBase.gap_substep`; the act lines freeze every ring, trace and window (no `cleared_at_gap` on them) | v10.6-8; CCEU1 EU1-m3 |
| I-16 | **nests** | `nest.ev6_eu3`; `nest.eu3_et4H` and `nest.er6_tca` as aliases of `nest.eu_on_et` and `nest.tcah_tca`; **`nest.ctgh_ctg`**; `nest.eq4_ctga`; `nest.es4_E`; `nest.eq5_jiva`, `nest.eq5_jiva_code`; `nest.fd_off` | CCEU2 I-16 |
| I-17 | **hosted rows** | [P-EV6] at this file's counts; §11.5's memory, κ̂ and price rows with the coverage line beside; §10's column as table J's act-line column | B.1, B.2, B.10 |
| I-18 | **memory and determinism** | `mem.reserved`; `expandable_segments`; EQ5's automatic step 2; deterministic kernels for every bit test | v10.6-16 |

**Nothing here changes a display beyond J-ct-ag·h's, and nothing needs a protocol member beyond these items.** If v10.7 provides fewer than K + 2 slots, the ghost bank and then `tc.draw_as_ghost` print "not available"; the lines themselves need K slots.

---

## 14. Comparison with existing operations

| Operation | What these lines do that it cannot | What it does that they cannot |
|---|---|---|
| **Attention** | a fixed-size state partitioned by provenance: one part indexed by the model's own randomised input and its never-rendered placebo, read by one readout only; counts centred at every relaxation setting under "my draws do not move him" (C, C-ct); in E an e-value state with non-positive expected growth for every parameter value (G′); in the arm an e-process valid at any stopping time with no model of him (X) | direct recall of any past moment's content |
| **SSMs (S4, Mamba)** | lines (1)–(2) are gated linear recurrences, but the state is a typed co-occurrence table whose rows are split into a randomised input, its placebo and the partner's events, with structural read masks and a decay read only from the partner's own block (now provably blind to her columns). No SSM state has a sub-state certified unread, or a null under which it cannot grow | long linear memory of content; dense mixing |
| **Linear attention, fast weights, DeltaNet / GDN; Kalman fast weights** | the table is decayed linear attention read through logs, with a negative-control row inside the same fast-weight matrix and a forgetting gate that reads only the partner's rows and columns; the bank's write is zero-mean or mean-one under the null. Kalman fast weights carry a posterior; here the randomisation makes the her → him estimate unconfounded live, and the Schur null keeps any population estimate of it out of the start | associative storage of arbitrary values; posterior certainty |
| **LSTM, GRU** | E-ES1′ puts a 64-wide recurrence beside the bank at equal state; no gated cell has a property holding for every parameter value, or a sub-state provably unread by its own output head (Lemma A) | free per-frame content |
| **NTM, DNC** | fixed addresses (event type, lag, provenance) make the masks structural and certificates checkable bit for bit | learned addressing |
| **Model-X sequential CRT; testing by betting** (Shaer, Maman and Romano 2023; Ramdas, Grünwald, Vovk and Shafer; from memory, as CCET1 and CCEU1 placed them) | the treatment law is the agent's own randomiser, known exactly live; the resamples are written into a trained recurrent state and used inside a count table and a bet; **no decision is ever taken: no crossing is formed** | a decision at level α with a stated stopping rule |
| **Negative controls; ITT under randomisation** (Lipsitch, Tchetgen Tchetgen and Cohen 2010; from memory) | the ghost is a negative-control exposure stored in state; J-iv-a's her columns are an ITT coefficient on a randomised key, born at zero by a ridge-Schur prior | identification for non-randomised exposures |
| **EU3; ET6's J-ct-ag** | the same record line with the view that its proof needs written into the definition and tested; the event-count line centred at every cell | ET6's J-ct-ag's rate sees her rows (power at pull on) |

**Special cases (exact by flags):** the record line is EU3's (`nest.ev6_eu3`) and ET4's H; at `rate_view = her`, `mark_view = her_masked`, χ• dropped it is ET6's J-tc-a closed; E at `tc.bank = off` is the record line, at B = 0 the record line with an inert bank; J-ct-ag·h at `ctg.rate_view = her` is ET6's J-ct-ag, at `draw_form = share` and tie off EQ4's J-ct-a; J-iv-a at `off` is EQ5's; `fd` at p_f = 0 is the record line.

**Original here, as far as I can place it:** two trained sequence states (a timed and an event-count contingency table) whose forgetting gates read only the partner's own block, so that their own randomised acts' counts are centred against never-rendered placebos at every relaxation and floor setting, with the measurability written into the view's definition and tested by perturbation; an evidence bank whose crossings are structurally never formed, with its only outside statistics registered as scale statistics.

---

## 15. Ingredients (cited) and what was left out

| Ingredient | Source | Where |
|---|---|---|
| a point-process likelihood of both people's events, learned | X2 I29 (Reports 34–54) | L_time, L_type |
| a contrast against a time-shifted partner | X2 I31; X3 D2 | L_pair; (iii-a), (iii-b′) |
| an event-gated write; omission as a drawn row, his only | X2 I9 | line (2); ∅• |
| forgetting gated by learned time since last seen | X2 I20; X3 B5 | a^C, ã, r_min |
| evidence-counted state; an elapsed-time step | X3 B2, B7 | the tables, the bank; the gap sub-step |
| presence as a point of the domain | X3 B8 | ν |
| births at the population point / at zero | X3 B13 | ties; 𝓜 = 𝓜⁰ = 0; S₀′ |
| a discrete-time survival read | X3 C3 | line (3) |
| one law for both people; reading him through her own generator | X3 A8, A9 | E, W_p, MLP_ℓ; R |
| predicting both people's next features | X3 D1; X2 I32 | the NLL |
| change record, clocks, table | EQ6 (Report 142) | lines (1)–(3) |
| the event-count table and its act form | EQ4; ET6 (Reports 142, 145) | J-ct-ag·h |
| the masked view; his own view with the Λᵀ clause | EQ4's J-ct-a; ES4 (Report 144); CCEU1 EU3-m1 (Report 146) | h^{χ∘}, h^{χ•} |
| draw and ghost rows; the one-way partition | ER6; ES6; ET6 (Reports 143–145) | both tables |
| EN3's act head and implied draw | EN3 (Report 139); EQ4 | (3·r), (3·ct-ag) |
| the bank, the twin, the perm arm | ER3; ES4; ET4 (Reports 143–145) | (2·E), (2·E-p) |
| the act contract | ET6; EU3 (Reports 145–146) | §4 |
| the Schur null | CCET1 ET6-m2 on ER6's T3 prior (EQ5); CCEU1 EU3-m2 | §4.3 |
| test martingales, Ville, e-detectors, exchangeability martingales, randomisation tests | Ville 1939; Shafer; Ramdas et al.; Vovk; Fisher (from memory, as ER3, ES4, CCET1 and CCEU1 checked) | G′, X |

**Left out, deliberately:**
- any crossing statistic, threshold count, maximum over bettors or alarm, live or logged (EU3's (iii-b) included);
- a product of e-values across lags (the filtrations do not nest in the needed order, §2.7);
- a per-form `max_delay` read through a flag (§5);
- `ctg.rate_view = her` as a gate arm (a power question only; kept as a nest);
- a per-row clock on 𝓗 to extend C to keep levels above off;
- `fd` as a booked cell; a ghost or `fd` for J-iv-a, J-ta″ or J-allo-a;
- any change to EQ2's, EQ5's or EU2's displays, or to the record line's.

---

## 16. What could reach Claude, and what is left open

**What could reach Claude.** Nothing, as numbers or words (Principle 4). No count, draw, ghost, member, bank value, twin, bet, scale statistic, coefficient, law, age, mark, code or score produces text or enters a prompt; no crossing exists to reach anything. Her act reaches Claude only by changing how it processes, through v10's export from code°, which reads h^{χ∘} only. **No fixed text for Claude is proposed.**

**Left open (recorded; nothing decided):**
1. Whether his own-view law is calibrated on Seamless well enough for P1′ to mean much: (iii-a) and (iii-b′) settle it on the first run.
2. C, C-ct, G′ and X at keep and ς levels above off: residuals printed; whether they matter is for the first run.
3. Whether the measured 𝓜̄ still saturates in the main run: printed with the label if so.
4. The Schur null's cost to his early-life forecast (`iv.prior_null_cost`) and the ridge gap at the filed λ_T (`iv.schur_ridge_gap`): printed, not bounded in advance.
5. J-ct-ag·h's power cost against ET6's J-ct-ag: prediction 3, settled by the first run that includes it.
6. The coverage line's true cost with tc's longer window: ≤ 3.2 beside until `perf.block_profile` measures it.
7. `fd`'s adoption: no admissible data rule; only a critic's argument booked in a report, with its label beside `seek.forecast`.
8. Live calibration of his own-view law under an engine partner: not measurable before live use; G′ and X do not need it.
9. Every price, κ̂ and memory row is arithmetic; `perf.block_profile` and `mem.reserved` replace them on both cards.
10. Interface names are §13's; EV1 may rename them.

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
