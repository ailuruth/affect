# EW6: the acts line hosted on v10.8

Designer EW6, round EW, 2026-12-22. Slot: row EW6 of op-round-EW/00-brief.md (deepens EV6, the acts line of record frozen). Column filed: **[P-EW6]**, which supersedes [P-EV6] and, through it, [P-EU3].

## Count and length, first

**Counting convention.** CCEB1's rule as kept through CCEN1 (R-N1 applied once) and CCEO1's R-O1 to R-O6, counted with CCEH1's script, copied unchanged from /tmp/claude-0/EV6/len.py into /tmp/claude-0/EW6/len.py and run over this file's display blocks, labels included. A tuple counts as one assignment (CCER1's R-R1, CCES1's R-S1). Terms that depend on state or input are displayed; parameter-only terms (the Schur null among them), schedule facts, operator-row events and every harness rule (the gated first-effect bound of §5 included) sit in the where-list or the harness. R is given on the footing each parent filed: the record line, E and the arm on EQ6/ES3's (R sym. = weak + 20; R written = weak + 103); the contingency line on ER1/EN4's (R written = weak + 79). No block here contains a macro followed by a letter after a thin space, so CCEU1's glue finding does not touch it and the binding and de-glued figures are equal. The script's numbers are binding.

**Equations: three per setting, each one display line.** Against the EV parent (EV6), on the same footing:

| Setting | (1) | (2) | (3) | Weak | R sym. | R written | EV6, same footing | **Longer or shorter** |
|---|---|---|---|---|---|---|---|---|
| **record line J-tc-a·h** (`tc.bank = off`) | 180 | 254 | 483 | **917** | **937** | **1,020** | 917 / 937 / 1,020 | **identical (0 %)**; displays byte-identical |
| E on it (`tc.bank = tilt`) | 180 | 457 | 519 | 1,156 | 1,176 | 1,259 | the same | identical (0 %) |
| perm arm (`tc.bank = perm`) | 180 | 549 | 519 | 1,248 | 1,268 | 1,351 | the same | identical (0 %) |
| **contingency line J-ct-ag·h** (`ctg.rate_view = his`) | 259 | 150 | 237 | **646** | — | **725** | 646 / 725 | **identical (0 %)**; displays byte-identical |
| J-iv-a with the Schur null (EQ5's displays) | — | — | — | 713 | — | 792 | the same | identical (the null stays a parameter-only where-list function) |
| J-ta″ (EQ2's displays) | — | — | — | 644 | — | 723 | the same | identical |
| J-allo-a (EV5's A, owned by EV5 / EW5) | — | — | — | — / 462 | — | 541 | the same | identical (not restated here; EV5 owns it) |
| option `fd` (unbooked) | 180 | 254 | 494 | 928 | 948 | 1,031 | the same | identical |

**In one sentence:** **every display is byte-identical to EV6, so this file is neither longer nor shorter (0 tokens on every footing)**; every repair below is a where-list sentence, a harness rule (the gated first-effect bound and its window), a guard's wording, a registration, a label, a settings cell or a price. State rules (CCER1's R-R1, context): record line 3, E and arm 5, J-ct-ag·h as EQ4's J-ct-a.

**Read for this file:** op-round-EW/00-brief.md (its Rules and the EW6 row); problem-core-operation.md (the decision of 2026-12-21, last section); brief.md at the repository root; report.md's summary, the open list with its context notes through round EV, and Report 147; critic-CCEV1.md, critic-CCEV2.md and critic-CCEV3.md in full where they touch EV6, the act contract, v10.7's coverage, B.10 or table K; EV6 in full; EV1 (v10.7 + harness v21) §A's v10.7-4, -7, -8, -14, §2.2 (the guard v4 revision), A.11 and B.1, B.2, B.4, B.7, B.8, B.10; EV5 §4, §5.2 and §15 (its A cells, which are J-allo-a's column). training/data was not opened; every shape is the filed one. **No data was opened.**

**Private files** in /tmp/claude-0/EW6/ (none of this is evidence): len.py (CCEH1's script; it reproduces EV6's 180 / 254 / 483 / 457 / 519 / 549 / 69 / 259 / 150 / 237 on EV6's file and on this one); gated.py (the gated-delay composition of §5 on the all-open schedule, one closed exact gate and 2,000 random schedules at open rates 0.1–0.9: on the all-open schedule it returns δ + 2 for the table write, δ + 1 for the tilt bank and δ + 31 for the arm's longest lag (so the per-form bounds δ + 2, δ + 2, δ + 31), ∞ for the closed exact gate, and a value no smaller than the all-open one on every random schedule; arithmetic only).

EW1 writes v10.8 and harness v22 in parallel; §13 states the interface this file needs from it.

---

## The equations

**The acts line of record, J-tc-a·h** (EU3's and EV6's, byte-identical; the contract binds it):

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

**The other act lines under the contract** keep their filed displays: J-iv-a is EQ5's (1·iv-a), (2·iv), (3·iv-a), with the Schur null as a where-list function (EV6 §4.3, carried); J-ta″ is EQ2's (1·ta″), (2s), (3·ta″); J-allo-a, the fifth line, is EV5's setting A (owned by EV5 and its EW5 freeze; its column in §10 is copied from EV5 §15).

**Order at each step** (EV6's, unchanged; v10.8's names):
1. On a gap frame, v10.8's reference sub-step first (`gap_form = substep` for every act-line component): the line's own step on an absence row (no write, no bet, ν = 0, decays at D_clock = κ_u(Δ), ω added once to 𝓜 and 𝓜⁰, every ring, trace and window frozen), merged per stream; the keep tracker advanced on its aux; her draw's past part re-formed from the sub-step's typed reader; her pending act nulled (Proposition F).
2. Line (1) on both seats; her mark timed by S^{χ∘}, his by S^{χ•}.
3. Line (2): in E and the arm, the bank's increment at t from what was held before t; 𝓜⁰ with every stake zero; then the table's decay (rate from his own view) and the write of moment t − 0.1 with its own keep flag.
4. The ring takes frame t's source rows (and, in the arm, the K + 1 member rows); the traces advance.
5. Line (3): the three views in one stacked MLP_c call; the laws; the read; the act head's draw for t + 1.

### Where-list (EV6's holds item for item unless marked ▲)

**Shared by the record line, E and the arm** (EV6's, carried): r ∈ {∘ her, • him}; x^r_t = [R(y^r_t, m^r_t); m^r_t] (EQ6's (1s)); three masks on one MLP_c (2,240 → 256 → 128, masked LayerNorm, one stacked call on 3B rows); **χ• with ES4's clause verbatim** ("keeps only the entries indexed by his source rows (his 8 typed change rows and his mark row), his exposure row, his 9 target columns and his exposure column; χ•^s keeps his rows of the traces; mLN_{χ'} takes its statistics over the kept entries and zeroes the rest, including the Λᵀ block's columns that are not his"; 440 inputs of 2,240); the rate a^C and his mark read h^{χ•}_{t−1}; K = `ghost_k` ∈ {1, 4}; ε_max = 3; every act draw and ghost key counter-keyed by the real-frame counter; ghost layout K + 2; the tie `tc.c0_tie = on`; m_{t−1} = ς(h^{χ∘}_{t−2}) · n_{t−1} · (1 − g); the act head's start from R's pre-fit (both biases).

- ▲ **One target symbol (CCEV1 EV6-m1).** C₀ in (1·ct-ag·h) and C̄₀ in (2·r), (2·E) and (2·E-p) name **one object, the pull row's relaxation target** `W.C0_tied(u)`: the tied population point (ghost rows ≡ draw rows) at pull on, **0 at pull off**. Birth and a drain set each table to the tied population point at either pull, as each line filed (ET6's `ctgag_step` and EV6's record line). So C-ct's "at pull off the target is 0 in both rows" reads off the display: (C_{t−1} − C₀) relaxes toward 0 there. The bar on the record line is typographical, not a second object; `nest.c0_one_object` asserts that both families call the same accessor.
- ▲ **Durations, keyword-only (v10.8's S-1 rule, applied to the act path).** Every act-line decay reads D_clock = κ_u(Δ) on the absence row; ages and stamps read Δ_raw; only J-iv-a's key ring under `own.time` "moves" reads D_flow. Each is passed by keyword (`D_clock=`, `D_raw=`, `D_flow=`) wherever an act-line step or sub-step calls a host or shared primitive; positional durations raise. The body is called on the act path only by J-allo-a (EV5's A), through the module of record's one signature; `body.call_sites` covers that call (§13 I-6).
- ▲ **No subnormal path (W-5, applied here).** Every act-line decay is formed as expm1 of a non-positive argument in fp64 (the table) or as logaddexp in fp64 (𝓜, 𝓜⁰), and log-survivals stay in the log domain; none forms e^{−D·rate} as a value that can fall into the subnormal range. `tc.long_gap_no_subnormal` (a synthetic absence of 10⁶ s at the fastest rate the softplus can give, under `det_mode()` with and without flush-to-zero) must be bit-equal.

**E and the arm only** (EV6's, carried): 𝓜, 𝓜⁰ ∈ ℝ^64 fp64; θ the draw trace minus the K-mean ghost trace; B = tanh(B̃); s_t = 4σ(W_s ȟ); c• his own-view null held before t, under sg; ν_t = pres•_{t−1}(1 − g_t) k4•_t; ω_max = 19/36,000; Λ = {δ, δ + 3, δ + 10, δ + 30}; 𝓜̄ one value per forgetting scale; only his targets read tanh((𝓜 − 𝓜⁰)/𝓜̄); L_grow reaches B̃ and W_s only.
- ▲ **The registered statistics of the bank outside the read are exactly three** (CCEV3 EV6 objection 2): `bank.scale_q90`, `es4.read_sat` and `es4.null_calib_fixed_time` (§3.2 item 3).

**J-ct-ag·h only** (EV6's, carried): the table per lag 24 source rows × 16 event columns plus exposure blocks, 468 distinct entries per lag, 1,872 per stream, fp64; `ctg.c0_tie = on`; `ctg.draw_form = ghost`; h (full) serves his targets' decoder; h^χ (= h^{χ∘}) serves her targets, her code° and export, her 0.1-s forecast, the gain ς and the act head; χ• for this table keeps his 8 event rows and his exposure row against his 8 event columns and his exposure column, and his trace rows, with the non-his Λᵀ columns zeroed (356 inputs of 1,936); the rate a^C reads h^{χ•}_{t−1} (`ctg.rate_view = his`); W_r keeps its shape (4 × 128).

**Sizes:** record line 27 rows × 20 target columns per lag, 2,160 per stream, fp64; J-ct-ag·h 1,872 per stream.

---

## In words

- **What she holds.** Per lag, a decayed table of whose changes were followed by whose, beside how often each could have been seen, and a clock per person. Her source rows are the change her drawn command makes and, beside it, the mean change that K never-rendered draws of the same head would have made (the ghosts). Live, her draw can reach him; the ghosts cannot. The table forgets at a rate read only from his own record. E adds 64 running bets on his next change, staked on her draw's trace minus the ghosts' trace against his own forecast of himself, read only by her forecast of him. Nothing in any setting names a partner, a situation, a behaviour or a feeling.
- **What this round changes.** No equation. The coverage check now measures how late a first effect may legitimately arrive on a life where the triggering events are rare: each stage's delay is counted from the frame at which its own gating event happens, so the check no longer fails on the sparse synthetic life by design, and no late effect is silently missed. The coverage price is recomputed for the longer window. The contingency line's host rows are written for v10.8. Two settings cells are worded per line, the bank's third registered statistic is named, and the population's starting contingency that the tied tables hold at pull on is named in the common sentence and in L27's.

---

## 1. What this file does (by argument; never by loss; sets no switch)

1. **The displays of record stay EV6's** (§1.1 of EV6 carried: exactness at every cell and column; E and the arm nest on the record line; the contract untouched). `nest.ew6_ev6` asserts that every line on v10.8 equals EV6's filed code bit for bit at equal shapes (deterministic kernels).
2. **Coverage on sparse lives (CCEV2 W-18, O-5).** The guard's delay check is restated so that first effects are measured from gating events (§5.2): a declared stage list per element group, composed on each life's own gate schedule, gives a per-life bound that equals the declared `max_delay` on the event-dense life and is never shorter on any other. The window follows that bound per life. `window_covers` keeps its strict assertion on the event-dense life only (W-18's repair), and the gated assertion runs on all eight.
3. **The coverage price at δ + 51 under v10.8's forcing (CCEV2 W-17)**, recomputed with the gate-following window (§5.4).
4. **J-ct-ag·h's host rows (CCEV2 W-20)**, item by item (§13), and its count-null test enumerating the floor (CCEV1 EV6-m2, §2.2).
5. **Wording and labels (CCEV3 objections 1–3):** `attn.feeds` and `ache.ages` per line; three registered bank statistics; the tie's inherited contingency in the common sentence and L27's.
6. **J-allo-a's column from EV5** (§10), with the acts-adder label and one `own.time` stance per stream.
7. **Numerics carried to v10.8** (W-5, W-15): no subnormal path; length-scaled trajectory tolerances against fp64 references wherever a test compares two reduction orders over a chunk.

None of these is a level of any switch, none is chosen by any loss, none is a Rule-A arm.

---

## 2. The statements the lines rest on (EV6 §2 carried; two items amended)

### 2.1 Carried unchanged
F⁺ and T1–T2 (EV6 §2.1); Proposition G′ for E (EV6 §2.2); Proposition C on the record line with the χ• clause (EV6 §2.3, proof by induction on the measurability of h^{χ•}); Lemma A with its five instances (EV6 §2.5); Proposition F, the gap fold (EV6 §2.6); Proposition X per bettor, the union over lags at α/4 and the reason the lags are not combined (EV6 §2.7). **These bounds are statements of meaning, never computations; no code forms any crossing indicator.**

### 2.2 Proposition C-ct, with the floor enumerated in its test (CCEV1 EV6-m2)
**Statement (EV6's).** On J-ct-ag·h, with `ctg.c0_tie = on`, `ctg.rate_view = his`, keep and ς off, for every type k, lag ℓ and every column y of his: E[C_t[draw k, y] − C_t[ghost k, y] | 𝒢] = 0 for every t, at every (pull, floor) cell, every gap law, after any drain.

*Proof* (EV6's, with the target named per the where-list): D_t = a^C_t D_{t−1} + m_t(b^ε − b^{ε′})_{t,k} y_t, because the tie makes the target C₀ (the population point at pull on, 0 at pull off) equal in the draw and ghost rows, so it cancels in the difference at every pull; r_min clamps a^C from below by a 𝒢-measurable constant, so the floor changes a^C's value and not its measurability; h^{χ•}_{t−1} is 𝒢-measurable by the induction of EV6 §2.3 on his rows, his columns and his Λᵀ columns; m is a schedule fact at keep and ς off; the draw's and the ghosts' mean are exchangeable given (F⁺, 𝒢). ∎

▲ **The test now enumerates the floor.** `ctg.count_null_pull_on` (renamed in the registry **`ctg.count_null_cells`**, the old name an alias) loops over the joint (pull, floor) row exactly as `et4.count_null_pull_on` does: pull ∈ {off, on} × floor ∈ {0, the smallest filed r_min > 0, a large r_min that binds on most frames}, every column of his, exact enumeration over the draw's sign on a two-valued synthetic law; negative control at every floor cell: `ctg.rate_view = her` at pull on must fail (EV6's control), and **at pull off with floor > 0 it must still pass** (the floor is 𝒢-measurable; a failure there would mean the floor reads her rows). The record line's `et4.count_null_pull_on` is renamed `tc.count_null_cells` with the same three-floor loop, so the two tests are one shape.

### 2.3 Scope table (EV6 §2.4, carried)
| Line | His columns covered | Cells |
|---|---|---|
| J-ct-ag·h | every column (no mark column; non-arrival written by construction) | keep off, ς off, every (pull, floor) cell, by C-ct |
| ET6's J-ct-ag (`nest.ctgh_ctg`) | every column | keep off, ς off, pull off (P) |
| ET6's J-tc-a closed (`nest.tcah_tca`) | his typed-change and exposure columns | keep off, ς off, pull off (P) |
| the record line | every column, his mark included | every (pull, floor) cell, by C |

Outside the scope (keep or ς above off): the draw and ghost rows also differ by her draw's effect on her own later write weights; printed by `tc.draw_ghost_null` and `ctg.draw_ghost_null`, not removed; the label beside `keep_singular` (§10).

---

## 3. E and the arm: labels, guards, three registered statistics, no crossing anywhere

### 3.1 Labels (EV6 §3.1, carried)
O10-4 (E): "a bank read when it looks large is not evidence under Proposition G′; only values at times fixed in advance carry its meaning." O10-7 (the arm): "valid at any time: a crossing, whenever it is looked at, says only that some draw of hers moves him at a lag in Λ; it is read by nothing, triggers nothing, and no row, act, default, arm, log alarm or prompt reads a crossing event." B.8's split label and EV6 §2.7's lag sentence. The S5 label: "the bank is the engine's own estimate of whether his changes follow hers, close to what S5 measures on the human. S5 is judged by the accepted instrument, never by this estimate, and no bank value is reported as evidence for or against S5."

### 3.2 The guards (EV6 §3.2; item 3 reworded ▲)
**`guard.perm_no_crossing_reader`** and **`guard.bank_no_crossing_reader`**, in the record line's 0b group:
1. No crossing indicator of any bettor, any lag mean or any bank mean is a registered output, aux key, derived leaf or log field. Inside the forward dispatch, the scan raises on any comparison whose operand derives from 𝓜, 𝓜 − 𝓜⁰, θ, g or E_{t,i}; no `num.hard` site is registrable on these leaves (the blacklist).
2. No log hook, harness branch, scheduler, early-stop rule, checkpoint selector or alarm reads any threshold read as evidence: log(1/α), log 20, or any level reported as evidence about her effect on him. The log prints 𝓜's path, never events.
3. ▲ **"The registered statistics of the bank outside the read are exactly `bank.scale_q90`, `es4.read_sat` and `es4.null_calib_fixed_time`. Each is computed offline, outside the forward dispatch, as a fixed-time value, a quantile or a share over pairs, never as an event in time. Only `bank.scale_q90` has a consumer: 𝓜̄ in Π's read at his targets. `es4.read_sat` and `es4.null_calib_fixed_time` have no consumer; each changes at most a printed label."** (CCEV3 EV6 objection 2, verbatim in substance.) **`bank.scale_only_consumer`** now checks all three: the consumer graph of `bank.scale_q90` is exactly {𝓜̄}, and the consumer graphs of the other two are empty (a print is not a consumer). None is shown beside `seek.forecast` or reported as evidence.
4. No crossing is computed, on any stream, offline or live. The registration list of evaluation hooks may hold no hook whose output is a count, rate or indicator of 𝓜 against an evidence level; the guard checks it.
5. Negative controls: a stub that writes a crossing flag into aux raises; a stub hook that counts 𝓜 ≥ log 20 on recorded streams raises; a stub that reads `bank.scale_q90` anywhere but the read raises; ▲ a stub that reads `es4.null_calib_fixed_time` or `es4.read_sat` from any training, selection or row code raises.

### 3.3 The read's scale (EV6 §3.3, carried)
At the 20 % gate (𝓜̄ = 10 there), `es4.read_sat` on both signs; then 𝓜̄_κ = max(10, `bank.scale_q90`_κ) per forgetting scale, two numbers frozen for the main run; ET4's saturation label if a scale's two-sided share still exceeds 0.5. AC-9's clause stands: a metric of fit formed with 𝓗 never selects an arm; a magnitude statistic of an 𝓗 leaf may set that leaf's own read scale, once, by this pre-registered rule.

### 3.4 Decision rule (iii) without any crossing (EV6 §3.4; one clause added ▲)
- **(iii-a):** on ≥ 60-s shifted dyads, the bettors' mean ν·g per frame is ≤ 0 within its bootstrap interval (a mean of increments).
- **(iii-b′):** on the reset copy and on ≥ 60-s shifted dyads, the bettors' mean of 𝓜 − 𝓜⁰ at the last frame of each interaction is ≤ 0 within its bootstrap interval; its 0.5- and 0.9-quantiles printed beside. ▲ **"The last frame of each interaction" is the iterator's interaction boundary (`iter.interaction_end`, fixed by the session cache before any stream is read), never a frame chosen by a condition on the stream** (CCEV3). `es4.fixed_time_is_boundary` asserts that the evaluation index set equals the iterator's boundary set on every stream.
- Both run only on tilt banks, only on recorded dev and training streams, offline, registered as `es4.null_calib_fixed_time`. They test the calibration of his own-view null where her changes cannot have moved him; they say nothing about her effect on him; they change only the printed label "evidence relative to his own-view null only; the null is miscalibrated on shifted dyads".

### 3.5 What E and the arm add (EV6 §3.5, carried)
The tilt form is the only one with a guarantee on the data it is trained and selected on; the perm form's holds live only, at four lags. `bank_form` and `bank_read` are reported side by side at gate scale, never pooled, never selected by L_pred.

---

## 4. The contract: five act lines (EV6 §4 carried; amendments ▲)

| # | Item | State after this file |
|---|---|---|
| AC-1 | one act head (EN3's, ≈ 0.66 M) | binds five lines; `acts.head_same_form` |
| AC-2 | one draw record (`ActDraw`) | keyed by real frame; J-allo-a's twin at the same ε (`acts.twin_same_draw`) |
| AC-3 | one noise law, ε_max = 3 | both ẑ^act's and ŝ's biases from R's pre-fit; `acts.head_init_matches_prefit`; `acts.placebo_after_calib` |
| AC-4 | one ghost tensor | K + 2 slots; J-iv-a, J-ta″ and J-allo-a declare no ghost leaf and read no slot |
| AC-5 | one gap rule | Proposition F; ▲ **`gap_form = substep` declared per component on all five lines** (W-27's per-component declaration; none uses `own_line(n)`, so EV2's tick plan moves none of them and `nest.v20_1`'s non-interference part holds); every ring, trace, input window and members ring frozen on the absence row; none `cleared_at_gap` |
| AC-6 | one guard | `guard.act_reader` v4 as revised in v10.8, ▲ **with the gated first-effect bound and the gate-following window (§5)** |
| AC-7 | no estimate of her effect on him inherited | ties for C and J-ct-ag·h's C₀; J-iv-a by the Schur null with its ridge; J-allo-a vacuous; J-ta″ labelled (W₀•); ▲ **and the tied rows' inherited her → him contingency named in the common sentence (§6)**: it is an inherited association, held equally in draw and ghost rows, never an estimate of her effect |
| AC-8 | one route registry | O7-9…O7-12; O10-4…O10-7; O5-8, O5-10; EQ5's O6 set; EQ2's; O8-1…O8-5 |
| AC-9 | one evaluation rule | EU3's clause; "no evaluation hook forms a crossing; ▲ **the three registered statistics** are the only bank statistics outside the read" |
| AC-10 | one lineage rule | — |

### 4.1 J-allo-a under the contract (EV6 §4.5, with EV5's filing ▲)
EV5 owns its display and body law; this file binds it to the contract and carries its column (§10) from EV5 §15's A cells:
- AC-1 to AC-3 as EV6; AC-4: no ghost leaf, no slot read; AC-5: its draw re-formed after the sub-step, its ring **held** on the absence row; the body on the absence row moves or only fades by the stream's one `own.time` stance (▲ `rows.one_stance_per_stream`: one stance per stream binds the body; the ring is held at both stances, so the stance reaches the body only).
- AC-6: `guard.act_reader` v4, certificate (a) through value and tangent coverage with `source` = ∅ and `own_cf` = {the share field}, over `max_delay` = 601 (EV5 §4). ▲ Its gated stage list is the owner's to declare (EW5); until it is filed, the host prints its first effects by life (W-18) and asserts only on the event-dense life.
- AC-7 vacuous; AC-8: O8-1…O8-5.
- ▲ **Acts-adder label (EV5, carried here verbatim in substance):** "A-N, the sham-need cell, is booked on A lean only and is not drawn on the acts adder: with acts, a sham changes her acts and so her later inputs, so the cell would not be equal-state." Without the acts adder, ϑ_N's site has no effect.

### 4.2 J-ct-ag·h, J-iv-a, J-ta″ (EV6 §4.2–4.4, carried)
J-ct-ag·h: route O5-10; nests `nest.ctgh_ctg` and `nest.eq4_ctga`. J-iv-a: the Schur null S₀′ = blockdiag(S₀^{∘∘}, S₀^{ρρ} − S₀^{ρ∘}(S₀^{∘∘} + λ_T I)⁻¹S₀^{∘ρ}) with λ_T one constant with T3 (`iv.schur_same_ridge`); PSD at every λ_T; her columns born at 0 at every λ_T; his-key coefficients the joint partial ones up to the ridge, exactly at λ_T = 0 (Frisch–Waugh–Lovell); `iv.schur_ridge_gap` printed, read by nothing. J-ta″: `SecondBase.gap_substep` on the map path; W₀•'s inherited association labelled. ▲ J-iv-a's key ring under `own.time` "moves" reads `D_flow=` by keyword, declared through A.11 N4 as its own part (W-21); one stance per stream binds the ring and its host's map.

### 4.3 The head start, the calibration gate, `fd` (EV6 §4.6–4.7, carried)
Both biases from R's pre-fit; `en3.eps_clamp` every 1,000 steps against 2Φ̄(3) = 0.27 %; every training-time placebo print reported only from the first step at which the clip share is within 2× of 0.27 % on every coordinate group. `fd` written, unbooked, never adopted by Rule A, a gate cell or a score.

---

## 5. Coverage: first effects measured from gating events (CCEV2 W-17, W-18, O-5)

### 5.1 The defect, stated exactly
v10.7's guard asserts `window_covers` on all eight synthetic lives at one window, `max_delay` + 20, while its declaration is the bound on the event-dense life. On the act lines most first effects are **gated**: the table's write of a draw needs its target column to be nonzero at the written moment and the write weight m to be nonzero; the tilt bank's increment needs his presence (ν); the arm's lag-λ bet on the member of frame s happens only at s + λ and only if ν is on then; the ring and the traces advance only on real frames (they are frozen on absence rows). On the event-sparse life those events are rare, so a first effect can come after δ + 31, and the guard raises "declared delay too short" by design. If instead the guard were relaxed to print, an effect arriving after the window would be **silently uncovered**: the tangent, value and forced runs stop at the window, so a leaf first moved later would never be checked against the declaration. Neither is acceptable.

### 5.2 The repair: a declared stage list per element group, composed on each life's gate schedule
Each family declares, per group of stored or derived elements, the **paths** by which a perturbation of her draw at frame s can first reach it. A path is a list of stages; each stage is (gate g, count d, kind, post-gate delay p):
- **waiting** stage: the effect, once present at frame T, is carried in state until d frames at which g is open have passed after T; it lands p frames after the d-th open frame;
- **exact** stage: the effect is present only at frame T + d; if g is closed at that frame the path is cut (its time is ∞); otherwise it lands p frames later.

Write G for a life's gate schedule (which gate is open at which frame). The path's time T_path(s; G) is the composition of its stages from T₀ = s. The element group's **gated bound** is B_e(s; G) = min over its declared paths of T_path(s; G) (∞ if every path is cut). Gates read only the life's inputs, its schedule and operator rows (presence, his changes and marks, exposure per column, the gap bit, `k4_write`), and, at keep levels above off, the keep flags **as realised on the control run** (the forced flip of the `keep` site covers the other side, at its first-taint frame t_s, as v10.8's forcing already does).

**Lemma W (what the gated bound certifies).** (i) *Monotone:* opening more gates never makes T_path later (each stage's landing frame is non-increasing in the open set; an exact stage that was cut can only become uncut). (ii) *Dense equality:* on the event-dense life every gate is open at every frame, so T_path = s + Σ_k (d_k + p_k) and B_e = s + d⁰_e, the declared per-element dense bound. (iii) *Upper bound:* if each stage's own statement holds (an effect present before a waiting stage reaches its output no later than p frames after the d-th open frame of its gate; an exact stage passes its input at its one frame or not at all), then on every life the element's first effect, if it ever moves, comes no later than B_e(s; G).
*Proof.* (i) and (ii) by induction on the stages. (iii) by induction along the earliest uncut path, each stage being EV6 §5's per-element argument read with "frame" replaced by "open frame of this stage's gate". ∎ (*Private check:* gated.py composes the three tc paths below on the all-open schedule, one closed exact gate and 2,000 random schedules at open rates 0.1–0.9; arithmetic only.)

So **"first effects measured from gating events"** has an exact meaning: each stage's delay is counted from the frame at which its gating event happens, and the life's bound is the composition. On the event-dense life it reduces to the declared `max_delay` (W-18's dense assertion is the special case G = all open).

### 5.3 The act lines' declared paths (the record line, E, the arm; J-ct-ag·h)
Real = a frame that is not an absence row. y = the element's target column (his typed change, his mark, his exposure, or, through the realised route, hers). m = the write weight (presence × keep × gain; a schedule fact at keep and ς off).

| Element group | Path (stages in order) | Dense bound | Kind of the last gate |
|---|---|---|---|
| ring rows (draw, ghost K-mean, members) | (real, 0, waiting, 0) | s | — |
| traces b, χ (draw and ghost rows) | (real, δ, waiting, 0) | s + δ | real frames |
| views h^𝟏, h^{χ∘}; her law, his read law; read outputs | traces, then (none) | s + δ | real frames |
| realised route (her rendered act in her next input, certificate (a); non-𝓗) | (real, 1, waiting, 0) then the leaf's own path | s + 1 onward | as the leaf's |
| table C, draw and ghost rows × column y (tc) | traces; then (y·m open at the moment, 1, waiting, 1) | **s + δ + 2** | **his event, mark or exposure at the written moment** |
| her clock and her mark ∅∘ | views; then (her presence ∧ no change of hers ∧ o∘, 0, waiting, 1) | s + δ + 1 | her presence |
| tilt bank 𝓜 (E) | traces; then (ν open, 1, waiting, 0) | s + δ + 1 | **his presence (ν)** |
| arm 𝓜, lag λ ∈ Λ | (real, λ, waiting, 0) (the members ring advances on real frames only); then (ν open, 1, **exact**, 0) | **s + λ + 1, at most s + δ + 31** | **ν at that one frame; else cut** |
| 𝓜⁰; ã, s_t, a^C, c•, S^{χ•}, his mark ∅•; h^{χ•} | **no path** (B = ∞) | — | any movement raises (`et4.m0_twin`, `guard.tcah_his_view_cols`) |
| J-ct-ag·h: table C × column y | traces; then (y·m open at the moment, 1, waiting, 1) | s + δ + 2 | his event or exposure at the moment |
| J-ct-ag·h: h^{χ•}, a^C | no path | — | `guard.ctgh_his_view_cols` |

The per-form dense bounds, `tc.first_effect_bound`, are the maxima of this table's dense column: **off δ + 2, tilt δ + 2, perm δ + 31, ctg δ + 2**. The family-wide `max_delay` stays **δ + 31 for tc and δ + 2 for ctg** (EV6's, and the owner's declaration binds under v10.7-7, as CCEV2 W-17 confirms).

### 5.4 The guard, restated (harness; exempt; implements W-18 exactly and closes the silent gap)
For each life ℓ and each draw frame s used by the guard:
1. **Dense life:** `window_covers` asserts, as in v10.7, that every first effect lies within `max_delay` of s (Lemma W (ii) makes this the same as the gated assertion at G = all open).
2. **Every life (eight):** **`guard.gated_bound`** asserts t_first(e) ≤ B_e(s; G_ℓ) for every element that moves, on the tangent run with two independent random tangent keys (an exact cancellation on both keys is a measure-zero event on generic synthetic states; a raise prints both keys), and asserts that no element with B_e = ∞ moves. A failure raises "declared path too short" (or "undeclared path"), naming the element group and the stage.
3. **The window follows the gate:** the tangent, value and forced runs on life ℓ use **W_ℓ = max(max_delay, max over e with finite B_e of (B_e − s)) + 20**, capped at the life's end. A path whose bound lies beyond the life's end is printed "not reached in this life" (not a failure); the synthetic lives are drawn so that this cannot happen on the event-sparse life (item 5). Forcing stays v10.8's: at the draw frame and at each site's first-taint frame t_s, the forced run lasting W_ℓ from t₀.
4. **`guard.first_effect_by_life`** (W-18's print) records, per life and element group, t_first − s, B_e − s and the dense bound; `tc.first_effect_bound` is printed beside it and checked ≤ `max_delay` (dense tightness printed: measured dense maximum against the declared one). Read by nothing.
5. **The event-sparse life, specified:** each gating channel (his change, his mark, his presence, each exposure column, her presence) open i.i.d. per frame with probability 0.1 on a fixed key, one run of 50 consecutive absence rows starting at frame 200, and frames = max(600, `max_delay` + 140 + 50 + 40·n_wait), n_wait the largest number of waiting stages on any declared path (2 for tc and ctg). The key is the first in a fixed key sequence for which every declared path's bound, at every draw frame the guard uses, lies inside the life; the rule reads only the gate schedule, so it is fixed before any run. The other six mixed lives open each channel with probability 0.5.

**What this closes.** No element can first move after the window without the guard seeing it: either it moves within W_ℓ and is checked against the declaration, or its gated bound lies beyond W_ℓ, which item 3's definition excludes, or it moves with no declared path, which item 2 raises. The sparse life no longer raises by design, and the label stays: "an event-gated first effect may arrive later on real lives; coverage is certified on every synthetic life by the gated bound, and on the event-dense life by the declared delay."

**Offered to every family (host rule; nothing chosen for any other owner).** A family that declares stage lists gets the gated assertion on all eight lives; one that does not gets W-18's dense-only assertion and the print. J-allo-a's lists are EW5's to file.

### 5.5 The coverage price at δ + 51 under v10.8's forcing (W-17), recomputed
Arithmetic, not measured; data-centre (A100-80G-class) GPU-h; κ̂ for coverage runs 0.9 / 1.1 (4090 / 3090, CCEV2 §3: launch-bound).

- **v10.7's line:** 2.1 = 1.5 (v10.6's coverage) + 0.1 (eight lives) + 0.5 (forcing at t and t_s), at the tc window δ + 22 (25 frames at δ = 3).
- **Assumption, stated:** a share w of the line is window-proportional for the tc family (its three forms' tangent, value and forced runs); the rest (compilation, life generation, determinism checks, the other families' runs) does not scale. Central w = 0.5; low 0.3; high 1.0 (EV6's and CCEV2's upper bound).
- **Uniform δ + 51 window (54 frames at δ = 3; ratio r = 54/25 = 2.16):** price = 2.1 × [(1 − w) + w·r] = **3.32 central (2.83 low, 4.54 high)**. This is W-17's figure with its share made explicit.
- **With the gate-following window (§5.4):** dense life 54 frames; six mixed lives: at open probability 0.5 the two waiting stages add on average 2 × (1/0.5 − 1) = 2 frames, so ≈ 56; sparse life: 54 + 2 × 9 + 50 (the absence run, when it falls inside the window) ≈ 122. Mean over the eight lives (54 + 6·56 + 122)/8 = 64.0 frames; r = 64.0/25 = 2.56. Price = **3.74 central (3.08 low, 5.38 high)**.
- **At other dead times:** the windows are δ + 51 (dense), δ + 53 (mixed) and δ + 119 (sparse), so the mean is δ + 61 and r(δ) = (δ + 61)/(δ + 22): 2.70 at δ = 1, 2.56 at δ = 3, 2.22 at δ = 10. `qc.dead_time` fixes δ in phase 0a and the line is re-printed then.
- **Home hours:** 3.74 × 0.9 / 1.1 = **3.4 h on a 4090, 4.1 h on a 3090** (high 4.8 / 5.9).
- **Where it sits:** **beside, not in**, every set holding an act line (EV6's and CCEV2's footing). The ctg family's window is unchanged at δ + 22 and its stage list adds only the gate-following part (≈ +0.1 inside the figure above at w's central share). `perf.block_profile` replaces every figure.

### 5.6 Why the bound is not tightened per form
Running each form at its own per-form bound (δ + 2 for off and tilt) would shorten the dense window to δ + 22 for two of the three forms and save about 0.8 at central w. It is not done: a per-form value is how the two conflicting numbers arose in round EU (the host had to read `tc.bank`), and EV6's family-wide value cannot be too short. The saving is printed beside (`tc.per_form_saving`), read by nothing.

---

## 6. `seek.forecast`, L27 and `omission.stings`: placement sentences, nothing decided

**The common sentence (EV6's, ▲ the tie clause added per CCEV3 EV6 objection 3):** "On each act line, an estimate of how her randomised act moves him is part of her state. It is read only by her model of him, never by her code, her act head, her law, her marks, the state's rates, gain or keep flag, a row, a loss, a default, or the selection rule of any engineering arm. No act reads it, nor anything formed with it. No act is chosen by it. Under the contract it is formed in this life only, except on J-ta″, whose resting network for him (W₀•) holds the population's association of both persons' contexts with his futures (inherited, read only by his code; labelled), **and except, at pull on, the tied population rows of the record line and J-ct-ag·h, which hold the population's her → him contingency equally in draw and ghost rows (inherited, read only by her forecast of him, never a contrast; the draw-against-ghost contrast is formed in this life only at every cell)**."

**Why the clause is exact.** At pull on, C̄₀ (= C₀) holds in both the draw and the ghost rows the population's association of her changes with his later changes; only the full view h reads draw and ghost rows (h^{χ∘} zeroes them, h^{χ•} never reads them), and h serves his targets only. So this inherited association reaches her forecast of him and nothing else; and since it is equal in both rows, the contrast between her real and never-rendered draws holds none of it (C and C-ct at every cell). At pull off the target is 0 and nothing is inherited after relaxation; birth still places the tied population point in both rows (the label beside the joint row says so).

**What this file adds.**
- No crossing is computed or read anywhere (§3.2 item 4, §3.4); the three registered statistics change at most a printed label and are never evidence.
- The gated first-effect bound (§5) reads only gate schedules of synthetic lives; it reads no 𝓗 leaf's value, forms no estimate of her effect on him, and selects nothing.
- G′, C, C-ct, P and X are statements of what the numbers mean, never levels. **"On" is not representable on any line** (no function maps a candidate act to an estimate of its effect). The record's "off" (the interventional direct effect with his responses at their law) is held in no state and computed, if at all, on validation only, read by nothing. **Nothing decides `seek.forecast`.**

**L27 (▲ the same clause added):** "L27 has no place on any act line. No row, level, loss or default values her acts by any estimate in 𝓗, by the bank, by the perm bank or by any crossing. The inherited associations on the act lines, J-ta″'s W₀• **and, at pull on, the tied population rows of the record line and J-ct-ag·h (her → him contingency held equally in draw and ghost rows)**, are read only by her forecast of him and value nothing." **Nothing decides L27.**

**`omission.stings` (EV6's, carried):** on the record line, E and the arm his non-arrival is timed by his own-view law S^{χ•} (with the Λᵀ clause, so that law reads nothing of hers); never pooled with ET6's J-tc-a's mark or any other family's row; off = no timed mark. The banks pay on his no-change at every level (n.s.); `types_given_change` offered, never a level, never reported against this switch. J-ct-ag·h: written by construction (n.s.); J-iv-a n.s.; J-ta″ n.s.; J-allo-a n.r. (EV5's A). In the gated bound, his mark is a "no path" element (it reads nothing of her draw), so coverage asserts that her draw never moves it. **Nothing decides `omission.stings`.**

---

## 7. Training data and objective (EV6 §7, carried)

**Data.** Seamless Interaction `official_split = train`, both people per 100-ms window through the harness's session cache and iterator over training/data/loader.py's features (65 per person: face and head 55, voice 9, word emissions 1; validity per window), after the one offline input stage (V2.pk-d, before R's pre-fit). Lives of 4–40 interactions; gaps by the harness's synthetic law ("shape in Δt set by construction; only the carry is scored"); chunks L = 600 at B = 64 plus 7·B pair rows. Each seat is "her" in turn. On Seamless her changes and implied draws are a recorded person's (label). Selection on `eval_disjoint` dev; tests on `eval_disjoint` test and `v3_split` test. Other similar real interaction data enter only through the same features and the same cleaning, with the vendor recorded per column (K4).

**Objective, the record line:** L = Σ_r NLL(features^r_{t+τ} | μ^r_t(τ), σ^{2r}_t(τ)) + λ_time [L_time°(S^{χ∘}) + ½ L_time•(S•) + ½ L_time•(S^{χ•})] + L_type + λ_pair L_pair + β_VIB KL + L_self. **E and the arm:** + λ_G L_grow (gradient to B̃ and W_s only). **J-ct-ag·h:** EQ4's J-ct-a objective; the view changes no term. **Other lines:** their own. L_self, the likelihood of her own recorded command, reaches only the act head, whose input is under sg.

**Why this objective gives her state what the Principles ask** (EV6's reasons hold): continuous features of both people through her own body map, no label (P1, P2); she reads him only through her R, `strong` live, nothing bounds mirroring (P3, D171); Claude reads no state, the export is from code°, which reads h^{χ∘} only (P4); no term rewards his expressions: L_grow is a log-likelihood ratio of his recorded outcomes and pays as much for predicting that he will not change as that he will, and no estimate of her effect on him is read by any act (P6); the tables and the bank's slow scale carry what was learned about this partner across turns and days on the absence clock; every behaviour is learned, the martingale, permutation, tie and Schur forms being statistical primitives and parametrisations with no behavioural content. **This file changes no term**: the gated bound and the window are harness facts with no gradient.

**Train against live (EV6's label, carried):** on Seamless the draw rows are her recorded changes as the act head reconstructs them and the ghost rows are K draws of the head's law under the training regime's clipped law; their contrast is a proxy, not a placebo. Live, the draw is randomised; G′, C, C-ct and X hold for every parameter value, so training on implied draws can change their power live, never their sign under H₀^d.

---

## 8. Every objection from the EV critics against EV6, with its repair and where it sits

No serious objection was filed against EV6. Items addressed to EV1 that bind this line are included where this file answers them.

| # | Critic, objection | Repair | Where |
|---|---|---|---|
| 1 | CCEV1 EV6-m1: (1·ct-ag·h) writes C₀ where the record line writes C̄₀ for the pull-dependent target | one where-list sentence: C₀ and C̄₀ are one object, the pull row's target (tied population point at pull on, 0 at pull off), one accessor `W.C0_tied(u)`; `nest.c0_one_object` | where-list; §2.2 |
| 2 | CCEV1 EV6-m2: `ctg.count_null_pull_on` should enumerate the floor | the test loops over pull × three floor values, every column of his, with negative controls at every floor cell; renamed `ctg.count_null_cells` (old name an alias); the record line's test gets the same loop (`tc.count_null_cells`) | §2.2; §11.3 |
| 3 | CCEV2 W-18, O-5, §2.5: `window_covers` raises on the event-sparse life by design; relaxed, late effects would be silently uncovered | first effects measured from gating events: declared stage lists, Lemma W (monotone, dense equality, upper bound), `guard.gated_bound` on all eight lives, the dense assertion kept on the dense life only, the window following each life's gated bound, `guard.first_effect_by_life` printed, the sparse life specified | §5.2–5.4 |
| 4 | CCEV2 W-17: `max_delay` of tc and the coverage price at δ + 51 | δ + 31 family-wide kept (owner's binds); price recomputed with the share made explicit: uniform window 3.32 central (2.83–4.54); with the gate-following window **3.74 central (3.08–5.38)**; 3.4 / 4.1 home h; beside every set with an act line | §5.5 |
| 5 | CCEV2 W-19: the crossing hook | EV6's three changes taken: (iii-b′) in place of (iii-b), "log 20" in the narrowed wording, no crossing hook registrable, `bank.scale_q90` by name; with the third statistic (row 9) | §3.2; §3.4; §13 I-9, I-10 |
| 6 | CCEV2 W-20: J-ct-ag·h's host rows | written item by item: flag and alias, third mask, h^{χ•} declared `realised`, guards, nests, the test name, B.2 row at 8.8 with κ̂ 1.16 / 1.51, memory ≥ 11.5 GiB, routes, the B.10 column, `max_delay` δ + 2 with its stage list | §13 I-1, I-2, I-4, I-5, I-8, I-16, I-17 |
| 7 | CCEV2 W-21: J-iv-a's key ring under "moves" | reads `D_flow=` by keyword, declared through N4 as its own part; one stance per stream binds it with its host's map | §4.2; §13 I-6 |
| 8 | CCEV2 W-26: the meaning of `max_delay` | the act lines' values are the largest first-effect lag in frames on the event-dense life, as W-26 defines it; the window stays `max_delay` + 20 on the dense life | §5.3 |
| 9 | CCEV2 W-27: one family, two gap forms | `gap_form = substep` declared per component on all five act lines; none uses `own_line(n)` | AC-5 |
| 10 | CCEV2 W-28: never-list, routes, labels, B.10 columns | the registries listed in §12 and §13 I-12 to I-14; the [P-EW6] column in §10 | §10; §13 |
| 11 | CCEV2 O-6: B.2 stale | J-ct-ag·h 8.8; coverage 3.74 central beside | §11.5; §13 I-17 |
| 12 | CCEV3 EV6 objection 1: `attn.feeds` cell contradicts its J-allo-a column; `ache.ages`' pointer to [P-EU2] C superseded | `attn.feeds`: "no place on the record line, E, J-ct-ag·h, J-iv-a or J-ta″; on J-allo-a, EV5's described site (a mask on his half of the body's intake; not written)"; `ache.ages`: "no place on any act line (its placement is the need family's C: [P-EV5] C, and its EW5 freeze once filed)" | §10 |
| 13 | CCEV3 EV6 objection 2: three statistics registered where two are named | item 3 reads "exactly three"; only `bank.scale_q90` has a consumer; `bank.scale_only_consumer` checks all three; the fixed time is the iterator's interaction boundary (`es4.fixed_time_is_boundary`) | §3.2; §3.4 |
| 14 | CCEV3 EV6 objection 3: the tie's inherited contingency belongs in the common sentence | the clause added to the common sentence and to L27's, with why it is exact | §6 |
| 15 | CCEV3 table K and slot text: J-allo-a's column from EV5; no silent sub-cell; EU-only labels marked | the [P-EW6] column filled per line, J-allo-a's from EV5 §15's A cells with the acts-adder label; every sub-cell stated or "not stated" printed; the EU/EV-only labels that do not carry are listed | §10 |
| 16 | CCEV3 (to EV1; binds here): `rows.one_stance_per_stream` | on J-allo-a one stance binds the body (the ring held at both); on J-iv-a it binds the key ring and its host's map; the other act lines only fade | §4.1; §4.2; §10 |
| 17 | CCEV2 W-5 (to EV5; binds here as a check): subnormals on long gaps | every act-line decay in expm1 or logaddexp form in fp64; `tc.long_gap_no_subnormal` | where-list |
| 18 | CCEV2 W-15 (to EV1; binds here): fixed tolerances over long recurrences | EV6's "fp32 10⁻⁵ relative for a cheaper sub-step" and "batch-shape comparisons at 10⁻⁶ relative" replaced: one-step teacher-forced comparisons at 10⁻⁶ + 10⁻⁶\|x\|; chunk trajectories against an fp64 loop at L·c·u(1 + \|x\|), c = log₂ of the reduction width; bit tests stay bit under deterministic kernels | §11.3 |
| 19 | CCEV1 S-1 (to EV1/EV5; binds the act path through J-allo-a) | durations keyword-only on every act-line call; the body called only by J-allo-a through the one signature; `body.call_sites` covers it | where-list; §13 I-6 |

---

## 9. Arms, engineering, baselines, decision rules, ablation predictions

**Reported arms** (EV6's; gate scale; never pooled; never chosen by L_pred): `tc.rate_view = her`; `bank_form` ∈ {tilt (main), perm}; `bank_read` ∈ {centred (main), raw}; λ_G = 0; `iv.prior_her_null = zero`. **Offered, never a level:** `bank_outcome = types_given_change`. **Nest only (phase 0b):** `ctg.rate_view = her`. **Rule-A arms:** `grow_upstream` ∈ {off, on} and EQ6's; nothing on 𝓗's construction.

**Engineering registry (never by loss, never operator rows):** EV6's list, ▲ plus the stage lists of §5.3, the event-sparse life's specification (open probability 0.1, one 50-row absence run), the gate-following window rule, the two-key tangent rule for `guard.gated_bound`, `nest.c0_one_object`, the floor values of the count-null loop.

**Baselines** (same cleaned inputs, `fair.same_inputs`; EV6's): ET6's J-tc-a closed for the record line; ET6's J-ct-ag for J-ct-ag·h; ES4's E-ES1′ for E; EQ6 main; J-tc-inn; each line's host without acts; the harness's GRU, Mamba-2 and GDN at ≈ 1.5 M (≈ 2.1 M beside E); the GRU with a cloglog hazard head.

**Decision rules (fixed before training; prints, not set selection):** EV6's 1–4, with `tc.count_null_cells` and `ctg.count_null_cells` in place of the pull-only names, and ▲ **5: the act lines' coverage is printed as certified if `guard.gated_bound` passes on all eight lives and `window_covers` on the dense life; a failure blocks the line's gate run (a harness error, not a result)**.

**Ablation predictions** (Principle 5; written before anything is built; EV6's 1–7 stand), ▲ added:
8. **Gated against ungated coverage (synthetic):** on the event-sparse life the measured first effects of the table's draw rows exceed δ + 31 on some draws (so v10.7's all-lives assertion raises, reproducing W-18), while t_first ≤ B_e holds on every element and every life.
9. **Negative control of the stage lists:** declaring the write's post-gate delay as 0 instead of 1 makes `guard.gated_bound` raise "declared path too short" on the dense life; deleting the ν stage from the tilt bank's path makes it raise on the sparse life only.
10. **Silent-gap control:** with the window fixed at δ + 51 on the sparse life and the gated window switched off, at least one element's first effect falls outside the window and the print `guard.first_effect_by_life` shows it uncovered; with the gate-following window it is covered.
11. **Floor loop:** `ctg.count_null_cells` passes at every (pull, floor) cell; its negative control (rate from her view at pull on) fails at every floor value.

---

## 10. Settings rows: the [P-EW6] column (supersedes [P-EV6] and [P-EU3]; placement facts; no switch decided; no default labelled chosen)

(n.r. = not representable; n.s. = not separable; every n.r. or n.s. cell is not drawn and is printed. Every sub-cell is stated; a sub-cell this file does not state prints "not stated".)

| Switch or row | Record line J-tc-a·h | E and the perm arm on it | J-ct-ag·h | J-iv-a (Schur null) | J-ta″ | J-allo-a (EV5's A cells, copied from EV5 §15; EV5 / EW5 own them) |
|---|---|---|---|---|---|---|
| **No-place list** (`hostile.binds`, `bond.any`, `detach`, `letgo.operator`, L25, L27, `protest.valued`, `disclose.valued`, guests' templates) | no place; no row reads C's draw or ghost rows, h or any contrast; nothing releases | no place; no row reads the bank, the perm bank, a registered statistic or any crossing | no place | no place; no row reads Γ or Γ♭ | no place | no place; beside `bond.any`, as context: no variable is named, `allo.his_share` reports; "a share is not a name" |
| ▲ **`attn.feeds`** | **no place** | **no place** | **no place** | **no place** | **no place** | **EV5's described site: a mask on his half of the body's intake would be its site; not written; no level** |
| ▲ **`ache.ages`** | no place on any act line (its placement is the need family's C: [P-EV5] C, and its EW5 freeze once filed) | the same | the same | the same | the same | no place (the drive reads the present and anticipated state) |
| **`seek.forecast`** | the common sentence (§6) **with the tie clause**; certificate (a); O7-9…O7-12; the contrast formed in this life only (tie); "on" n.r.; the record's "off" held in no state. **Nothing decided** | + O10-4 (G-5 label), O10-5, O10-6, O10-7 (its own label); both crossing guards; **no crossing computed or read anywhere; three registered statistics, one consumer (𝓜̄), never evidence**; S5 clause. **Nothing decided** | event-count form; O5-8, O5-10; the contrast formed in this life only at every cell (C-ct); **the tie clause**. **Nothing decided** | certificate (b), T3; her columns born at 0 at every ridge; no population her-key coefficient. **Nothing decided** | certificate (a); W₀•'s inherited association named. **Nothing decided** | no place; "on" n.r.; O8-1…O8-5 guarded; the drive-gradient fence; no estimate held; his responses enter as data. **Nothing decided** |
| **L27** | no place; **the tied rows' inherited her → him contingency at pull on read only by her forecast of him, valuing nothing** | no place; no bank, perm bank or crossing values any act | no place; the same tie clause | no place | no place; W₀• values nothing | no place |
| **`omission.stings`** | his mark timed by his own-view law (Λᵀ clause in force); off = no timed mark; never pooled with ET6's J-tc-a's mark; her rows outside; **coverage asserts her draw never moves his mark (no path)**. **Nothing decided** | the same; the banks pay on his no-change at every level (n.s.); `types_given_change` offered, never a level, never reported against this switch | written by construction (n.s.) | n.s. | n.s. | n.r. |
| `self_nonarrival` | her timed mark from h^{χ∘} | the same | not stated (no mark column) | not stated | not stated | not stated |
| **Joint (pull, floor) row; prior pull** | every cell; birth at the tied population point at either pull; C at every cell; label: "under the tie, at pull on her draw-against-ghost contrast relaxes toward none, not toward the population's; the population's her → him contingency is held in both rows equally, so her forecast of him at birth keeps it"; **on the contrast the pull has no reach** | the same; G′ and X at every cell; the bank has no population point: "evidence is never inherited" | C-ct at every (pull, floor) cell, **tested at three floor values**; the same tie label; **on the contrast the pull has no reach**; C₀ is the pull row's target (0 at pull off) | both labels per cell, "up to the ridge"; pull on and off coincide on her-key columns (n.s.) | (off, > 0) n.s.; W₀•'s label | do not reach the body or the ring; n.s.; not drawn |
| **Permanence floor** | r_min clamps the rate; C at every floor | r_min clamps the rate and ã; any ã ≤ 1 keeps P1′, G′, C, X | r_min clamps the rate; C-ct at every floor (the clamp is 𝒢-measurable) | sets a rate only | sets a rate only | does not reach |
| **`own.time`: absence flow** {moves; only fades} | only fades (toward the tied target); "moves" n.r. | only fades (bank and twin toward log ω); "moves" n.r. | only fades; "moves" n.r. | "moves" advances the key ring (`D_flow=`); "only fades" holds it; **one stance per stream binds the ring and its host's map** | only fades; "moves" n.r. | the body both (through `D_flow=` in the one body law); the ring held; **one stance per stream binds the body**; label: "after an absence her recall still holds the last minute before it, whatever the absence flow; only the body moves or fades" |
| **`own.time`: absence clock** {raw; warped; stopped} | κ_u reaches every decay through `D_clock=`; stamps read Δ_raw | the same (ã, the table) | the same | the same; the ring through D_flow | the same | κ_u in D_flow (body) |
| **`mourn.drains`, `drain_scope`, `partner_maps`** | C → the tied target whatever the pull; under the tie a drain zeroes the contrast; scopes {whole; his quadrants with draw and ghost rows onto him}; none chosen | 𝓜, 𝓜⁰ → 0, rings emptied; both scopes drain the bank | C → C₀ tied; the contrast zeroed | toward S₀′; a full drain zeroes the joint Γ's her columns | toward W₀ | full: every record dead, body not drained; his-only: (i) n.r. / (ii) `his_half_mask`, offered, none chosen; destinations independent of the pull |
| **Singular evening; `keep_singular`; keep criterion** | G5: a frame's mass × n, the ghost row a K-mean ≤ 1; label: "at keep or ς levels above off the draw and ghost rows also differ by her draw's effect on her own later weights; printed, not removed"; C at keep and ς off; `keep_singular` not stated beyond this (no level chosen) | the bank has no write weight (≤ 8 nats per frame at every level); residual printed; `keep_singular` not stated | the same label; C-ct at keep and ς off | EQ5's G5 line | EQ2's G5 per arm | `reader_only`; levels n.s.; `keep_singular` n.r.; G5: "one moment is one record of at most 601 in a softmax, its logit shifted by need by at most β_jΨ(b̂); one frame moves each body variable by at most 18.1 % of its distance to balance" |
| **Erasing or overlaying** / **`cause_birth`** / **`write_depth`** | erase only, by decay / no place / no place | erase only / no place / no place | erase only / no place / no place | erase only / no place / n.r. | erase only / no place / n.r. | erase only, overlay n.r. / no place / n.r. |
| **ϑ_N** | no site | no site | no site | no site (warning) | no site (warning) | site: the share field σ of the record of the moment her act produced, live with the acts adder; placement fact: "live, a change of ϑ_N's level reaches moments written after it; the last minute's records keep the level they were written under until they leave the ring"; "no effect" without the acts adder; **no level chosen** |
| **K4, readings, shares; K4b; K9/Q36; `send_snippets`; habit exponents** | K4 at (0.4, 0.2, 0.4), word clause at 1, (iii) two forms, per vendor; the others no place | ν carries his whole-seat `k4_write`; the others no place | as EQ4; the others no place | as EQ5 | as EQ2 | K4 per setting, m from `k4_write` on both seats; the rest no place (Ψ's (4, 2) innate form) |
| **Principle 3; D171; D19** | `strong` live, `complete` booked beside, labelled broader; nothing bounds mirroring; D19-tc evaluation, read by nothing | doors pinned for E and the arm | as EQ4 | as EQ5 | as EQ2 | `strong` live (`guard.allo_p3`); `complete` = `strong` for the state; `weak` booked beside, labelled; nothing bounds mirroring |
| **What reaches Claude** | nothing | nothing | nothing | nothing | nothing | nothing |
| **Drawing** | n.r./n.s. cells not drawn; never pooled across lines or `tc.source`; `fd` not drawn (unbooked) | `bank_form` never pooled | never pooled with ET6's J-ct-ag | the same | the same | **A-N booked on A lean only and not drawn on the acts adder (label: "with acts, a sham changes her acts and so her later inputs; the cell would not be equal-state")** |
| **Engineering this file fixes (never rows, never Rule A on 𝓗)** | EV6's, plus the stage lists, the gate-following window, `nest.c0_one_object`; `max_delay` δ + 31 | 𝓜̄'s rule; (iii-b′) at the iterator boundary; three registered statistics | `ctg.rate_view = his`; `max_delay` δ + 2; the floor loop | `schur` and λ_T; memory order | `gap_substep` on the map path | the contract only; `max_delay` 601 (stage lists EW5's) |

**Not switches** (labelled so): every engineering entry above; `tc.rate_view`, `ctg.rate_view`, `tc.mark_view`; `null_view`; `bank_outcome`; the three registered statistics; the stage lists and the gated bound; δ and the input stage (measurements).

**Labels of earlier columns that do not carry into [P-EW6]** (printed as superseded, so no set reads them from this column):
- [P-EU3]'s "`attn.feeds`: no place on any act line" and [P-EV6]'s "no place on any act line (its site is the body family's)": replaced by the per-line cells above (J-allo-a holds EV5's described site).
- [P-EU3]'s and [P-EV6]'s "`ache.ages`: its placement is [P-EU2] C's": replaced by the need family's C ([P-EV5] C, EW5 once filed).
- [P-EU3]'s and [P-EV6]'s "two scale statistics": replaced by "three registered statistics, one consumer".
- [P-EU3]'s "(iii-b) counts crossings offline": withdrawn in EV6; nothing in [P-EW6] counts a crossing.
- [P-EV6]'s common sentence without the tie clause: replaced (§6).
- v10.7's "coverage certified on event-dense lives" label: kept, completed by the gated-bound clause (§5.4).

---

## 11. Implementable directly

### 11.1 Forward pass: the record line, with E and the arm on run-level flags (EV6 §11.1, unchanged; 30 lines from `def` to `return`; on v10.8 the gap sub-step, keyed draws and keyword durations are the host's)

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

Notes (EV6's, carried): the bank's increment uses `b` (traces through t − δ), `hb` (his own view at t − 1, with his Λᵀ columns only), `lawo` and `pprev`: F_{t−1}-measurable; `M0` reads only ω, `la` and the gap schedule; `W.Mbar_per_scale()` returns the two frozen numbers set from `bank.scale_q90`, and no code inside the step compares 𝓜 with anything; hard sites `chg`, `mark` and `keep` go through `num.hard`. `W.C0_tied(inp.u)` is the one target accessor (`nest.c0_one_object`). At `bank = off` the function is ET4's H, EU3's and EV6's record line (`nest.ew6_ev6`). ▲ On v10.8, `cfg.step_time(inp.dt, sch.gap, inp.u)` and `W.Dt_step(...)` return D_clock on absence rows by keyword from `W.own_time(Δ, cfg, part)`.

J-ct-ag·h's step is EV6 §11.2's (ET6's `ctgag_step` with one line added and two changed; 29 lines), unchanged.

### 11.2 The gated first-effect bound (harness; exempt from the count; phase 0b; synthetic lives; two functions, 30 lines)

```python
def gated_bound(path, s, G):                                            # one declared path; G(gate, frame) -> bool from the life's inputs and schedule
    T = s
    for gate, d, kind, post in path:                                    # stage: (gate, count, 'wait' | 'exact', post-gate delay)
        if kind == 'exact':
            T = T + d
            if not G(gate, T): return INF                               # the effect exists only at that frame: cut
        else:
            while d == 0 and not G(gate, T):                            # d = 0: the first open frame at or after T
                T += 1
                if T > G.end: return INF
            k = 0
            while k < d:                                                # d > 0: the d-th open frame after T
                T += 1
                if T > G.end: return INF
                k += G(gate, T)
        T = T + post
    return T

def guard_gated(slot, form, lives, draws, rng):                          # v10.8 guard v4, coverage part; W-18 exactly
    for life in lives:                                                  # eight lives: dense, sparse, six mixed
        G = life.gates(ctl_keep=life.control_keep_flags())              # inputs, schedule, rows; keep flags as realised on the control run
        B = {e: min(gated_bound(p, s, G) for p in slot.paths(form, e)) for e in slot.element_groups(form) for s in draws}
        W = max([slot.max_delay(form)] + [b - s for b in B.values() if b < INF]) + 20
        assert life.end >= draws[-1] + W, 'sparse key rule violated'    # the key sequence guarantees it (§5.4 item 5)
        tf = first_effects(slot, form, life, draws, win=W, keys=rng.split(2))   # tangent run, two random keys
        for e, t in tf.items():
            assert B[e] < INF, f'undeclared path: {e}'
            assert t <= B[e], f'declared path too short: {e}'
        if life.kind == 'event_dense': assert window_covers(slot, life, slot.max_delay(form), rng)
        log.first_effect_by_life(slot.name, form, life.kind, tf, B, slot.first_effect_bound(form))   # print; read by nothing
        yield life, W                                                   # the value, forced (at t and t_s) and tangent runs use W on this life
```

The dense branch of `gated_bound` returns s + Σ(d + post) at G ≡ open (Lemma W (ii)); `slot.paths` is §5.3's table as a declared protocol member (`Family.first_effect_paths`); no 𝓗 value is read.

### 11.3 Phase-0b tests (synthetic tensors; acceptance tests of the numerics; not tuned on; not evidence about any behaviour)
EV6 §11.3 holds, with these changes ▲:
- **Contract group:** `guard.act_reader` v4 as revised in v10.8, with **`guard.gated_bound`** on all eight lives and **`window_covers` on the event-dense life only**; `guard.first_effect_by_life` (print); `tc.first_effect_bound` checked ≤ `max_delay`; `slot.conform.first_effect_paths` (every element group of every form has a declared path list or is declared "no path"); `tc.paths_dense_equal` (on the dense life `gated_bound` equals each group's dense bound); the negative controls of predictions 9 and 10; `iter.interaction_end` and `es4.fixed_time_is_boundary`; `nest.c0_one_object`; `tc.long_gap_no_subnormal`.
- **The record line:** `tc.count_null_cells` (pull × three floors, every column of his, exact enumeration; old name `et4.count_null_pull_on` an alias), with its negative controls; the rest as EV6.
- **E and the arm:** `bank.scale_only_consumer` over **three** registered statistics, with the new stub control; the rest as EV6.
- **J-ct-ag·h:** **`ctg.count_null_cells`** (old name an alias) over pull × three floors with negative controls at every floor cell; the rest as EV6.
- **Tolerances (W-15):** every bit-for-bit test stays bit-for-bit under deterministic kernels at equal op order and shapes; ▲ every comparison of two reduction orders over a chunk (a cheaper declared sub-step against the reference sub-step under Proposition F; batch-shape comparisons) becomes (i) a one-step teacher-forced comparison at 10⁻⁶ + 10⁻⁶|x| and (ii) a chunk trajectory against an fp64 loop at L·c·u(1 + |x|), u = 2⁻²⁴, c = log₂ of the reduction width. The fp64 tables, banks and log-survivals are compared at the same rule with u = 2⁻⁵³.

### 11.4 Training recipe (EV6 §11.4, carried)
AdamW, lr ∈ {3·10⁻⁴, 10⁻³} at the gate, cosine to 10 %, clip 1.0; fp64 for C, decays, log-survivals, c• before its cast, 𝓜 and 𝓜⁰; fp32 for laws, decoder, θ, g, members ring; bf16 for MLP_c's and E's bodies; TF32 off. B = 64 plus 7·B pair rows; L = 600; state carried and detached across chunks; C, 𝓜, 𝓜⁰ checkpointed every 50 frames. One epoch; the K4 phase in the last 20 %. Trained from scratch (taints). Run order: phase 0a (input stage, R's pre-fit, the two head-start statistics, `qc.dead_time` and so `max_delay` and the stage lists' δ, readings cache, κ̂ per block); phase 0b (§11.3, the gated coverage included); the gate (20 % runs; `es4.read_sat` two-sided; `bank.scale_q90` read); freeze; main.

### 11.5 Parameters, state, inputs, outputs, cost, memory, GPU-hours (EV6 §11.5; coverage row ▲)
**Parameters (strong; R not counted):** change encoder E, γ, W_p as EQ6; C̄₀ (tied), γ̄, γ̄^q, ω ≈ 1.6 k; MLP_c (one weight set, three masks, 2,240 → 256 → 128) ≈ 0.61 M; W_r 4 × 128; MLP_ℓ, L^r, B^r, D_θ, VIB, Π ≈ 0.8 M; act head MLP_g, Conv_g ≈ 0.66 M. **Record line ≈ 2.08 M; E ≈ 2.11 M (B̃ 64 × 9, W_s, W_ã 64 × 128, w_ω 64); J-ct-ag·h ≈ 1.92 M (no parameter added).** The harness changes add no parameter.

**State per stream:** record line ≈ 25 KB (C 2,160 fp64, ξ̄ 2 × 32, s 2, ring ≤ δ + 1 frames × 25 rows, traces 4 × 27, three held views 3 × 128, laws); E ≈ 26 KB; arm + members ring ≤ 5.4 KB at K = 4; J-ct-ag·h ≈ 17.5 KB. **Inputs per frame:** both persons' 65 features and validity, `inp.act_draw` [32], `inp.ghost` [K + 2, 32], Δt, the gap bit, operator rows u. **Outputs:** both persons' (μ, σ²) at the requested horizons; her 0.1-s forecast; code° (`ActReadable`, form `draw`, certificate (a)) and her act; aux.

**Cost per frame, live, B = 1:** record line ≈ 4.4–5.2 M MAC; E ≈ 4.5–5.5 M; J-ct-ag·h ≈ 3.9–4.9 M; well inside the 10-Hz Mac budget. **Training memory** (B = 64, L = 600; from shapes; `mem.reserved` replaces it): record line ≥ 9.3 GiB headroom on 24 GB, E ≥ 9.2, J-ct-ag·h ≥ 11.5, J-iv-a's first gate 2.1–2.6 (automatic step 2), J-ta″ ≥ 6.4. The coverage runs (B = 8, synthetic, `det_mode()`) take < 1 GiB at the longest window (122 frames).

**GPU-hours** (data-centre = A100-80G class; arithmetic, not measured; net of phase 0b; κ̂ on CCEV2 §3's footing):

| Block | Data-centre | κ̂ 4090 / 3090 | Home h 4090 / 3090 | Beside (not in) |
|---|---|---|---|---|
| **record line J-tc-a·h** | **10.4** | 1.18 / 1.66 | **12.3 / 17.3** | `ghost_k` cell +0.92 |
| **E on it** | **15.2** | 1.18 / 1.66 | **17.9 / 25.2** | `ghost_k` +0.93; confirmation gate +0.47 |
| I (hosted) | 13.0 | 1.10 / 1.54 | 14.3 / 20.0 | +0.38 |
| **J-ct-ag·h** (on EQ4 main 21.9) | **8.8** (8.6–9.1) | 1.16 / 1.51 | **10.2 / 13.3** | — |
| J-iv-a with the Schur null | 4.85 | 1.25 / 1.65 | 6.1 / 8.0 | step 2 +8 % if it fires |
| J-ta″ | 8.6 | 1.34 / 1.85 | 11.5 / 15.9 | — |
| contract 0b group (the floor loops and the gated stage lists add seconds) | 0.3 | — | 0.4 / 0.5 | — |
| **all four act adders + contract** | **≈ 33.0** | — | **≈ 40.5 / 55.0 h (1.7 / 2.3 days)** | coverage beside |
| ▲ **coverage line, beside every set holding an act line** | **3.74** (3.08–5.38); uniform-window figure 3.32 (2.83–4.54) beside | 0.9 / 1.1 | **3.4 / 4.1** (high 4.8 / 5.9) | — |

**Set sums for scale only** (none ranked, none proposed; the final set is the operator's), on CCEV2's base 184.10, home days at κ 1.3 / 1.6 / 2.0, coverage beside: base + the record line 194.5 (10.54 / 12.97 / 16.21); base + E 199.3 (10.80 / 13.29 / 16.61); base + every act line with its host (EQ4 main, EQ5 gates, EQ2 memory) ≈ 274.8 (14.89 / 18.32 / 22.90). The coverage line (3.74 central) sits beside each, ≈ +0.20 / +0.25 / +0.31 days at the three κ.

---

## 12. The freeze (EV6 §12's F1–F22 hold; rows changed or added ▲)

| # | Item | Fixed value or rule | Fixed how | Checked by | Never moved by |
|---|---|---|---|---|---|
| F1 | the acts line of record | (1·r), (2·r), (3·r) byte-identical to EV6 and EU3 (917 / 937 / 1,020) | argument | `nest.ew6_ev6`, `nest.ev6_eu3`, `nest.eu3_et4H` | any loss, arm or score |
| F5 | the contingency line | J-ct-ag·h byte-identical to EV6 (646 / 725) | argument | `nest.ctgh_ctg` | any loss |
| ▲ F6′ | ties and the target | `tc.c0_tie = on`, `ctg.c0_tie = on`; C₀ ≡ C̄₀ one accessor | parametrisation | `tc.count_null_cells`, `ctg.count_null_cells` (pull × three floors), `nest.c0_one_object` | the pull and floor levels |
| ▲ F15′ | `max_delay` and coverage | tc δ + 31; ctg δ + 2; J-allo-a 601; stage lists §5.3; window per life by the gated bound; the event-sparse life's specification and key rule | proof (§5, Lemma W); δ in phase 0a | `guard.gated_bound` on eight lives; `window_covers` on the dense life | — |
| ▲ F16′ | guards and names | `guard.act_reader` v4 (v10.8 revision); one-way and view-column guards; both crossing guards; the blacklist; **`bank.scale_only_consumer` over three statistics** | registry | negative controls | — |
| ▲ F17′ | evaluation hooks | (iii-a), (iii-b′) at the iterator boundary, `es4.read_sat`, `bank.scale_q90`, ghost bank, lesions, `iv.schur_ridge_gap`; **no crossing hook** | registry | `guard.eval_unread`, hook registration, `es4.fixed_time_is_boundary` | — |
| ▲ F23 | numerics | expm1 / logaddexp decays; no subnormal path; length-scaled trajectory tolerances against fp64 loops | registry | `tc.long_gap_no_subnormal`; §11.3's tolerance rule | — |
| ▲ F24 | coverage price | 3.74 central (3.08–5.38), beside every set with an act line, re-printed at the measured δ | arithmetic | `perf.block_profile` replaces it | — |
| — | **not fixed here** | every operator switch row; which set or wave any line joins; the final training set | the operator's | — | — |

---

## 13. The interface this file needs from v10.8 (EW1 writes it in parallel)

| # | Item | What the act lines need | W-item / source |
|---|---|---|---|
| I-1 | **family flags** | `tc.bank ∈ {off, tilt, perm}` (one flag; `bank_form` alias); `tc.bank_read`; `tc.rate_view ∈ {his, her}`; `tc.mark_view ∈ {his_own, her_masked}`; aliases `tcah`, `tcae`; **`ctg.rate_view ∈ {his, her}` with alias `ctgh`** = (ghost form, tie on, rate his); hosted as **[P-EW6]**, retiring [P-EV6] and [P-EU3] into it | W-20 |
| I-2 | **views** | a third mask χ• for the ctg family (his rows, columns, trace rows; non-his Λᵀ columns zeroed) in the same stacked MLP_c call; `W.CHI_B` for tc carrying the Λᵀ clause | W-20 |
| I-3 | **ghost layout and keys** | `inp.ghost` [B, L, K + 2, 32]; act draws and ghosts keyed by the real-frame counter | v10.7-8 |
| I-4 | **leaves and lattice** | EV6's slices; ctg's h^{χ•} declared `realised` | W-20 |
| I-5 | **coverage** | ▲ **`Family.first_effect_paths`** (a protocol member: per form, per element group, a list of paths of stages (gate, count, wait/exact, post), or "no path"); **`guard.gated_bound`** on all eight lives; `window_covers` asserted on the event-dense life only; the window per life by §5.4 item 3; `guard.first_effect_by_life` print; the event-sparse life's specification and key rule; families that declare no paths get W-18's dense-only assertion and the print; `max_delay` tc δ + 31, ctg δ + 2, J-allo-a 601 (the owner's binds); `tc.first_effect_bound` print | W-17, W-18, W-26 |
| I-6 | **durations, keyword-only** | `D_clock=` for every act-line decay; `D_raw=` for stamps; `D_flow=` for J-iv-a's key ring under "moves" (its own part through N4) and J-allo-a's body; the body called on the act path only by J-allo-a through the module of record's one signature; `body.call_sites` covers that call | S-1; W-2; W-9; W-21 |
| I-7 | **`num.hard` and the blacklist** | sites `chg`, `mark`, `keep`; none registrable on 𝓜, 𝓜 − 𝓜⁰, θ, g, E | v10.7-6 |
| I-8 | **guards** | `guard.act_reader` v4 (one name; v10.8 revision with I-5); `guard.tcah_one_way`, `guard.tcah_his_view_cols`; **`guard.ctgh_one_way`, `guard.ctgh_his_view_cols`**; `guard.tcae_one_way`; `guard.perm_no_crossing_reader`, `guard.bank_no_crossing_reader` with B.4's wording narrowed ("any threshold read as evidence: log(1/α), log 20, or any level reported as evidence") and **no crossing hook registrable**; **`bank.scale_only_consumer` over three statistics** | W-19, W-20 |
| I-9 | **registered statistics** | exactly three: `bank.scale_q90` (one consumer, 𝓜̄), `es4.read_sat` and `es4.null_calib_fixed_time` (none); offline, outside the forward dispatch; listed in B.4 by name | W-19; CCEV3 obj. 2 |
| I-10 | **evaluation hooks** | (iii-a); (iii-b′) at `iter.interaction_end` (`es4.fixed_time_is_boundary`); the ghost bank; `tc.draw_as_ghost`, `ctg.draw_as_ghost`; `acts.implied_pit`; `iv.prior_null_cost`; `iv.schur_ridge_gap`; `ctg.centre_bias`, `ctg.centre_scale` | W-19 |
| I-11 | **inits** | `Family.inits`: ẑ^act's and ŝ's biases from R's pre-fit | v10.6-13 as amended |
| I-12 | **registries** | engineering: EV6's I-12 list plus the stage lists, the window rule, the sparse life, `nest.c0_one_object`, the floor values; reported arms as §9; never in Rule A: all of these and `fd`; **never-list** (`names.never` / B.6): `fd` as a level, any crossing statistic, `ctg.rate_view = her` as a gate arm | W-28 |
| I-13 | **routes** | O7-9…O7-12; O10-4 (G-5 label), O10-5, O10-6, O10-7 (own label); O5-8, O5-10; EQ5's O6; EQ2's; O8-1…O8-5 | W-28 |
| I-14 | **labels (B.8)** | EV6's lag sentence; the S5 clause; the ridge label; ▲ the coverage label completed ("… certified on every synthetic life by the gated bound, and on the event-dense life by the declared delay"); ▲ the common sentence with the tie clause; ▲ L27's with the same clause; the acts-adder label beside any set holding J-allo-a | W-28; CCEV3 obj. 3 |
| I-15 | **gap rule** | `SecondBase.gap_substep`; `gap_form = substep` per component on all five act lines; rings, traces and windows frozen (no `cleared_at_gap`) | W-27 |
| I-16 | **nests and tests** | `nest.ew6_ev6`; `nest.ev6_eu3`; `nest.eu3_et4H` and `nest.er6_tca` as aliases; **`nest.ctgh_ctg`**; `nest.eq4_ctga`; `nest.es4_E`; `nest.eq5_jiva`, `nest.eq5_jiva_code`; `nest.fd_off`; `nest.c0_one_object`; **`tc.count_null_cells`, `ctg.count_null_cells`** (old names aliases); `tc.long_gap_no_subnormal` | W-20; CCEV1 EV6-m2 |
| I-17 | **hosted rows** | [P-EW6] at this file's counts (identical to EV6); B.2: record line 10.4, E 15.2, I 13.0, **J-ct-ag·h 8.8** (κ̂ 1.16 / 1.51; ≥ 11.5 GiB), J-iv-a 4.85, J-ta″ 8.6; **coverage 3.74 central (3.08–5.38) beside**; §10's column as table K's act-line column | W-20; O-6 |
| I-18 | **memory, determinism, tolerances** | `mem.reserved`; `expandable_segments`; EQ5's automatic step 2; deterministic kernels for every bit test; W-15's length-scaled rule against fp64 loops for every two-order comparison; W-5's no-FTZ `det_mode()` clause (the act lines need it only for the check, having no subnormal path) | W-5; W-15 |

**Nothing here changes a display, and nothing needs a protocol member beyond these items** (`Family.first_effect_paths` is the one new member). If v10.8 provides fewer than K + 2 ghost slots, the ghost bank and `tc.draw_as_ghost` print "not available"; the lines need K slots. If v10.8 does not add `Family.first_effect_paths`, the act lines run W-18's dense-only assertion with the print, and the label "late gated effects not certified on sparse lives" is printed beside every act-line result until it does.

---

## 14. Comparison with existing operations (EV6 §14 holds; one row added ▲)

| Operation | What these lines do that it cannot | What it does that they cannot |
|---|---|---|
| **Attention** | a fixed-size state partitioned by provenance: one part indexed by the model's own randomised input and its never-rendered placebo, read by one readout only; counts centred at every relaxation and floor setting under "my draws do not move him" (C, C-ct); in E an e-value state with non-positive expected growth for every parameter value (G′); in the arm an e-process valid at any stopping time with no model of him (X) | direct recall of any past moment's content |
| **SSMs (S4, Mamba)** | lines (1)–(2) are gated linear recurrences, but the state is a typed co-occurrence table whose rows are split into a randomised input, its placebo and the partner's events, with structural read masks and a decay read only from the partner's own block (provably blind to her columns); no SSM state has a sub-state certified unread, or a null under which it cannot grow | long linear memory of content; dense mixing |
| **Linear attention, fast weights, DeltaNet / GDN; Kalman fast weights** | decayed linear attention read through logs, with a negative-control row inside the same fast-weight matrix and a forgetting gate that reads only the partner's rows and columns; the bank's write zero-mean or mean-one under the null; the Schur null keeps any population estimate of her effect out of the start | associative storage of arbitrary values; posterior certainty |
| **LSTM, GRU** | E-ES1′ puts a 64-wide recurrence beside the bank at equal state; no gated cell has a property holding for every parameter value, or a sub-state provably unread by its own output head (Lemma A) | free per-frame content |
| **NTM, DNC** | fixed addresses (event type, lag, provenance) make the masks structural and certificates checkable bit for bit | learned addressing |
| **Model-X sequential CRT; testing by betting** (Shaer, Maman and Romano 2023; Ramdas, Grünwald, Vovk and Shafer; from memory, as CCET1 and CCEU1 placed them) | the treatment law is the agent's own randomiser, known exactly live; resamples written into a trained recurrent state; no decision is ever taken: no crossing is formed | a decision at level α with a stated stopping rule |
| **Negative controls; ITT under randomisation** (Lipsitch, Tchetgen Tchetgen and Cohen 2010; from memory) | the ghost is a negative-control exposure stored in state; J-iv-a's her columns an ITT coefficient on a randomised key, born at zero by a ridge-Schur prior | identification for non-randomised exposures |
| ▲ **Receptive-field and latency bounds** (a dilated convolution's receptive field; the first-passage latency of an event-driven or spiking network; max-plus composition of delays in timed event graphs, from memory) | the bound composes stage delays counted in the stage's own gating events, so it is exact on the always-on input and an upper bound on every input schedule, and it decides which window a checker must run, per input, before any value is read | a receptive field is input-independent; a learned network's latency is not declared per stage |

**Special cases (exact by flags; EV6's):** the record line is EV6's and EU3's (`nest.ew6_ev6`, `nest.ev6_eu3`) and ET4's H; at `rate_view = her`, `mark_view = her_masked`, χ• dropped it is ET6's J-tc-a closed; E at `tc.bank = off` is the record line, at B = 0 the record line with an inert bank; J-ct-ag·h at `ctg.rate_view = her` is ET6's J-ct-ag, at `draw_form = share` and tie off EQ4's J-ct-a; J-iv-a at `off` is EQ5's; `fd` at p_f = 0 is the record line. The gated bound at G ≡ open is v10.7's `window_covers`.

**Original here, as far as I can place it:** EV6's (two trained sequence states whose forgetting gates read only the partner's own block, so that their own randomised acts' counts are centred against never-rendered placebos at every relaxation and floor setting; an evidence bank whose crossings are structurally never formed), and the coverage certificate made input-schedule-exact: each stage of a first effect counted in its own gating events, so the checker's window follows each synthetic life and no gated effect can arrive unseen.

---

## 15. Ingredients (cited) and what was left out

EV6 §15's table holds (point-process likelihood X2 I29; time-shifted partner contrast X2 I31, X3 D2; event-gated write and omission as a drawn row X2 I9; forgetting gated by time since last seen X2 I20, X3 B5; evidence-counted state and elapsed-time step X3 B2, B7; presence as a point of the domain X3 B8; births at the population point or at zero X3 B13; a discrete-time survival read X3 C3; one law for both people, reading him through her own generator X3 A8, A9; predicting both people's next features X3 D1, X2 I32; EQ6's change record, clocks and table (Report 142); EQ4's and ET6's event-count table (Reports 142, 145); the masked view and his own view with the Λᵀ clause (EQ4; ES4, Report 144; CCEU1, Report 146); draw and ghost rows and the one-way partition (ER6, ES6, ET6; Reports 143–145); EN3's act head (Report 139); the bank, the twin, the perm arm (ER3, ES4, ET4; Reports 143–145); the act contract (ET6, EU3; Reports 145–146); the Schur null (CCET1 on ER6's T3 prior; CCEU1); test martingales, Ville, e-detectors, exchangeability martingales, randomisation tests (from memory, as checked by earlier critics)).

▲ Added: **the gated first-effect bound**, harness engineering with no X-file ingredient and no behavioural content (a composition of per-stage delays counted in gating events; CCEV2 W-18 and CCEU1 EU1-m1, Reports 146–147).

**Left out, deliberately:** any crossing statistic, threshold count, maximum over bettors or alarm, live or logged; a product of e-values across lags; a per-form `max_delay` read through a flag; per-form windows (§5.6); relaxing the coverage assertion on sparse lives to a print without the gated bound (it would leave late effects silently uncovered); `ctg.rate_view = her` as a gate arm; a per-row clock on 𝓗 to extend C to keep levels above off; `fd` as a booked cell; a ghost or `fd` for J-iv-a, J-ta″ or J-allo-a; any change to EQ2's, EQ5's, EV5's or the record line's displays; any stage list for J-allo-a (EW5's to file).

---

## 16. What could reach Claude, and what is left open

**What could reach Claude.** Nothing, as numbers or words (Principle 4). No count, draw, ghost, member, bank value, twin, bet, registered statistic, coefficient, law, age, mark, code, score, stage list, gated bound or coverage record produces text or enters a prompt; no crossing exists to reach anything. Her act reaches Claude only by changing how it processes, through v10's export from code°, which reads h^{χ∘} only. **No fixed text for Claude is proposed.**

**Left open (recorded; nothing decided):**
1. Whether his own-view law is calibrated on Seamless well enough for P1′ to mean much: (iii-a) and (iii-b′) settle it on the first run.
2. C, C-ct, G′ and X at keep and ς levels above off: residuals printed.
3. Whether the measured 𝓜̄ still saturates in the main run: printed with the label if so.
4. The Schur null's cost to his early-life forecast and the ridge gap at the filed λ_T: printed, not bounded in advance.
5. J-ct-ag·h's power cost against ET6's J-ct-ag: EV6's prediction 3, settled by the first run that includes it.
6. The coverage line's true cost: 3.74 central rests on an assumed window-proportional share w = 0.5; `perf.block_profile` measures it, and δ re-prints it.
7. J-allo-a's stage lists (EW5's to declare); until filed it runs the dense-only assertion with the print.
8. Whether v10.8 adds `Family.first_effect_paths` under that name (EW1 may rename it); §13's fallback label holds until it does.
9. Live calibration of his own-view law under an engine partner: not measurable before live use; G′ and X do not need it.
10. Every price, κ̂ and memory row is arithmetic; `perf.block_profile` and `mem.reserved` replace them on both cards.

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
