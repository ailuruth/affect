# EX2: the run-time rules and guards, closed in one file (deepens EW6, EW4, EW5)

Designer EX2, round EX, 2026-12-22. This file changes no display line of any parent and adds no setting. It repairs how the parents are checked (the acts line's coverage guard), how their engineering rules are read (the categories' churn, gradient and ladder rules; the need family's ladder), what shapes their code accepts, and what an operator sees per training set.

## Count and length, first

- **Equations: three display lines per setting, each one assignment** (a tuple is one assignment, CCES1 R-S1). Nothing outside the lines computes a modelled quantity. The guards and rules below are harness: they run on synthetic lives or read gradients and counts, and no forward pass reads them.
- **Longer or shorter than the EW parents: the same length, 0 tokens, in every setting.** The two `sg` arms of the joins existed in EW4 only as arithmetic (740 / 819 and 648 / 727). They are displayed here and counted by script for the first time. EW4's arithmetic holds to the token.
- **Counting convention:** CCEB1's, as kept through CCEN1 R-N1 and CCEO1's R-O rulings, labels included; CCEH1's `len.py`, copied unchanged. R footings are each parent's own: acts line R sym. = weak + 20 and R wr. = weak + 103 (J-ct-ag·h wr. = weak + 79); categories and the need family's A and C wr. = sym. + 79; B wr. = sym. + 83. A private count, not evidence.

| Setting | Lines (script, run here) | weak / R sym. / R wr. | Parent | Difference |
|---|---|---|---|---|
| Acts line of record (EW6) | 180 / 254 / 483 | 917 / 937 / **1,020** | the same | 0 |
| E; permutation arm (EW6) | 180 / 457 / 519; 180 / 549 / 519 | 1,156 / 1,176 / **1,259**; 1,248 / 1,268 / **1,351** | the same | 0 |
| J-ct-ag·h (EW6) | 259 / 150 / 237 | 646 / — / **725** | the same | 0 |
| Categories, main (EW4); its `sg` arm | 199 / 165 / 103; 218 / 172 / 103 | — / 467 / **546**; — / 493 / **572** | the same | 0 |
| J-cat-b (EW4); its `sg` arm | 357 / 165 / 103; **376 / 172 / 103** | — / 625 / **704**; — / 651 / **730** | the same; arm not filed | 0; first count |
| J-cat-b·n (EW4) | 357 / 165 / 192 | — / 714 / **793** | the same | 0 |
| **J-cat-b·n, `sg` arm** | **376 / 172 / 192** | — / **740 / 819** | EW4's arithmetic 740 / 819 | 0; **now displayed** |
| J-sm·cat (EW4) | 247 / 267 / 108 | — / 622 / **701** | the same | 0 |
| **J-sm·cat, `sg` arm** | **266 / 274 / 108** | — / **648 / 727** | EW4's arithmetic 648 / 727 | 0; **now displayed** |
| Need family A / B / C (EW5) | 219 / 123 / 120; 365 / 167 / 114; 352 / 206 / 186 | 462 / **541**; 619 / 666 / **749**; 744 / **823** (de-glued 746 / 825) | the same | 0 |

State rules per setting are the parents'. Added parameters, state, operator rows and settings: **zero**.

## The equations

The four settings whose rules or guards change most are printed. Every block is copied by script from its owner's file (string-equal) or, for the two new `sg` displays, built by script from the owner's block with EV4's substitutions only. The remaining blocks (E, the arm, `fd`, J-ct-ag·h, main and its `sg` arm, B, C) are the owners', governed by their files and not reprinted; §9 lists the hash of each.

**1. The acts line of record (EW6), lines (1·r), (2·r), (3·r):**

$$
\textbf{(1·r) change}\qquad \big(\varepsilon^r_t,\ \bar\xi^r_t,\ s^r_t\big)=\Big(\mathrm{pres}^r_t\,\mathbb 1\big[\|u^r_t\|^2\ge1\big],\ \bar\xi^r_{t-1}+\varepsilon^r_t\,(\xi^r_t-\bar\xi^r_{t-1}),\ (1-g_t)(1-\pi^r_t)(1-\varepsilon^r_t)(1-\varnothing^r_t)\,(s^r_{t-1}+\Delta)\Big),\quad u^r_t=\gamma\odot\big(\xi^r_t-\bar\xi^r_{t-1}\big),\quad \xi^r_t=E\big(x^r_{t-7\ldots t}\big),\quad \varnothing^r_t=o^r\,\mathrm{pres}^r_t\,(1-\varepsilon^r_t)\,\mathbb 1\big[S^{\chi r}_{t-1}(s^r_{t-1}+\Delta)\le\kappa^{\varnothing}\big]
$$

$$
\textbf{(2·r) contingency}\qquad C_{t,\ell}=\bar C_{0,\ell}+a^{C}_{t,\ell}\,(C_{t-1,\ell}-\bar C_{0,\ell})+m_{t-1}\begin{bmatrix}b_{t-1,\ell}\\ \chi_{t-1,\ell}\end{bmatrix}\begin{bmatrix}e_{t-1}\\ x_{t-1}\end{bmatrix}^{\top},\quad e^{r}_t=\big[\,\varepsilon^r_t\,\mathrm{softmax}(W_p u^r_t);\ \varnothing^r_t\,\big],\quad b_{t,\ell}=F_{\alpha_\ell}\big([\,\hat e_t(\epsilon_t);\ \tfrac1K\textstyle\sum_{k}\hat e_t(\epsilon'_{t,k});\ e^{\bullet}_t\,]_{t-\delta}\big),\quad \hat e_t(\epsilon)=\big(\varepsilon^{\circ}_t\,\mathrm{softmax}(W_p u^{\circ}_t)\big)\big|_{x^{\circ}_t\to[\mathrm{sg}(\hat q_t);\,\mathrm{sg}(c^{z}_t(\epsilon));\,m^{\circ}_t]},\quad a^{C}_{t}=e^{-\Delta t_t\,\mathrm{softplus}(W_r h^{\chi_\bullet}_{t-1})}
$$

$$
\textbf{(3·r) law, read and act}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=\Big(L^r\big[\bar\xi^r_t+p^r_t(\tau)\,\hat m^r_t\big],\ B^r(\tau)\Big)\oplus D_\theta\Big(\mathrm{VIB}\big(\Pi[\,h^r_t;\ \bar\xi_t;\ \log S^r_t(s^r_t);\ \log S^r_t(s^r_t+\tau);\ \mathbf 1_r\,]\big),\ \kappa_t,\ \varphi(\tau)\Big),\quad p^r_t(\tau)=1-\frac{S^r_t(s^r_t+\tau)}{S^r_t(s^r_t)},\quad S^r_t(s)=e^{-\beta^r_t s}\textstyle\sum_k w^r_{t,k}\,\bar\Phi\Big(\frac{\log s-m^r_{t,k}}{\varsigma^r_{t,k}}\Big),\quad \big(\beta,w,m,\varsigma,\hat m\big)^r_t=\mathrm{MLP}_\ell(h^r_t),\quad S^{\chi r}_t=S^r_t\big|_{h^r_t\to h^{\chi_r}_t},\quad h^{\circ}_t=h^{\chi_\circ}_t,\ h^{\bullet}_t=h^{\mathbf 1}_t,\quad h^{\chi'}_t=\mathrm{MLP}_c\Big(\mathrm{mLN}_{\chi'}\big(\big[\chi'\odot\log(C_{t,\ell}+\bar\gamma);\ \Lambda_{t,\ell}^{\top}(\chi'^{s}\odot b_{t+1,\ell})\big]_{\ell}\big)\Big),\ \chi'\in\{\mathbf 1,\chi_\circ,\chi_\bullet\},\quad \Lambda_{t,\ell}=\textstyle\sum_{q}\omega_{\ell,q}\log\big(C^{q}_{t,\ell}+\bar\gamma^{q}\big),\quad \big(\hat q,\hat z^{\rm act},\hat s\big)_t=\mathrm{MLP}_g\big(\mathrm{LN}[\mathrm{sg}(\mathrm{VIB}(\Pi[\cdot])|_{r=\circ,\,\tau=0,\,t-1});\,\mathrm{Conv}_g(x^{\circ}_{t-8:t-1});\,\kappa^{\circ}_t]\big),\quad c^{z}_t(\epsilon)=\hat z^{\rm act}_t+e^{\hat s_t/2}\odot\epsilon,\quad a_t=\textstyle\sum_k\hat q_{t,k}G_k\big(c^{z}_t(\epsilon_t)\big),\quad \epsilon_t\overset{\rm train}{=}\operatorname{clip}\big(\mathrm{sg}\big((z^{R}_t-\hat z^{\rm act}_t)\oslash e^{\hat s_t/2}\big),\,\pm\epsilon_{\max}\big)
$$

**2. J-cat-b·n, the categories over her body's level, read by her need (EW4), lines (1·b), (2), (3·n):**

$$
\textbf{(1·b) categorize}\qquad \big(b_t,\,q_t\big)=\Big(\mathcal S_{\Delta t^b_t}\big(b_{t-1};\,x_t,\,\mathbb 1^{\rm gap}_t\big),\ \operatorname{softmax}_k\Big(\big[\log n_{k}-\tfrac{\lambda}{2}\|e_t-U_{k}/n_{k}\|^2\big]_{k\in\mathcal B_{t-1}}\oplus\big[\log\alpha_t-\tfrac{\lambda_0}{2}\|e_t-u_0\|^2+\tfrac{d}{2}\log\tfrac{\lambda_0}{\lambda}\big]_{k=k^\ast_t}\Big)\Big),\quad e_t=\mathrm{MLP}_e\big[\mathrm{Conv}(x)_t;\ b_t\big],\quad \mathcal S_\Delta(b;x,\gamma)=b^\ast+(b-b^\ast)\odot e^{-\Delta\odot(\iota(x)+\ell(x,\gamma))},\ b^\ast=\iota(x)\oslash\big(\iota(x)+\ell(x,\gamma)\big),\quad \big(\iota(x),\ \ell(x,\gamma)\big)=\big(\Lambda(\mathrm{MLP}_{\iota}\,x),\ \Lambda(\mathrm{MLP}_\ell[x;\gamma])\big),\quad \Lambda(u)=r_{\rm lo}\big(r_b/r_{\rm lo}\big)^{\sigma(u)},\ x_t=\big[\hat g^{\circ}_t;\hat g^{\bullet}_t\big],\ \hat g^p_t=\Big(m^p_t\odot\textstyle\sum_j\tilde q^p_jG_j(\hat z^p),\ m^p_t\Big),\ (\tilde q^p,\hat z^p)=R(f^p_t,m^p_t),\quad \alpha_t=(N_{t-1}+1)\,\sigma\big(\mathrm{MLP}_\alpha[e_t;\log(N_{t-1}+1)]\big)
$$

$$
\textbf{(2) write}\qquad \Xi_t=c_t\odot\tilde\Xi_t,\quad \tilde\Xi_t=\rho_t\odot\Xi_{t-1}+(1-\rho_t)\odot\pi\,\Xi_0+w_tq_t\otimes(1,\,e_t,\,\mathbf 0)+\textstyle\sum_{\ell\in\mathcal L}w_{t-\ell}\,p_{t-\ell}\otimes(0,\,\mathbf 0,\,\mathbf 1_\ell\otimes x_t),\quad p_t=c_t\odot q_t,\quad c_{t,k}=\mathbb 1\big[\tilde n_{t,k}\ge n_{\rm die}+(n_{\min}-n_{\rm die})\,\mathbb 1[k=k^\ast_t]\big],\quad \rho_{t,k}=e^{-\Delta t_t\,(r_{\rm fl}+\operatorname{softplus}\,\mathrm{MLP}_r[e_t;\log n_k])}
$$

$$
\textbf{(3·n) need-keyed read}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=D_\theta\Big(\mathrm{VIB}\big(\Pi^r[\,e_t;\ \bar Y_t^{\top}q_t;\ (\bar Y_t^{\odot2})^{\top}q_t-(\bar Y_t^{\top}q_t)^{\odot2};\ q_t^{\top}\log q_t\,]+\Pi_d\big(\bar Y_t^{\top}\big(q_t\odot\bar U_t(k_t-k_t\big|_{\hat d=0})\big)\big)\big),\ \kappa_t,\ \varphi(\tau)\Big),\quad \bar Y_t=\big(Y^{v}_t+\kappa_0\bar y_0\big)\oslash\big(Y^{m}_t+\kappa_0\big),\quad \bar U_t=U_t\oslash n_t,\quad k_t=\mathrm{nrm}\big(W_k e_t+W_d\,\hat d_t\big),\quad \hat d_t=\big[\theta-b_t\odot e^{-T_a\odot\ell(x_t,0)}\big]_+
$$

**2-sg. J-cat-b·n with `cat.state_grad = sg` (displayed here for the first time), lines (1·b·sg), (2·sg), (3·n):** line (3·n) is the one above, and (2·sg) is EV4's.

$$
\textbf{(1·b·sg) categorize}\qquad \big(b_t,\,q_t\big)=\Big(\mathcal S_{\Delta t^b_t}\big(b_{t-1};\,x_t,\,\mathbb 1^{\rm gap}_t\big),\ \operatorname{softmax}_k\Big(\big[\log\mathrm{sg}(n_{k})-\tfrac{\lambda}{2}\|e_t-\mathrm{sg}(U_{k}/n_{k})\|^2\big]_{k\in\mathcal B_{t-1}}\oplus\big[\log\alpha_t-\tfrac{\lambda_0}{2}\|e_t-u_0\|^2+\tfrac{d}{2}\log\tfrac{\lambda_0}{\lambda}\big]_{k=k^\ast_t}\Big)\Big),\quad e_t=\mathrm{MLP}_e\big[\mathrm{Conv}(x)_t;\ b_t\big],\quad \mathcal S_\Delta(b;x,\gamma)=b^\ast+(b-b^\ast)\odot e^{-\Delta\odot(\iota(x)+\ell(x,\gamma))},\ b^\ast=\iota(x)\oslash\big(\iota(x)+\ell(x,\gamma)\big),\quad \big(\iota(x),\ \ell(x,\gamma)\big)=\big(\Lambda(\mathrm{MLP}_{\iota}\,x),\ \Lambda(\mathrm{MLP}_\ell[x;\gamma])\big),\quad \Lambda(u)=r_{\rm lo}\big(r_b/r_{\rm lo}\big)^{\sigma(u)},\ x_t=\big[\hat g^{\circ}_t;\hat g^{\bullet}_t\big],\ \hat g^p_t=\Big(m^p_t\odot\textstyle\sum_j\tilde q^p_jG_j(\hat z^p),\ m^p_t\Big),\ (\tilde q^p,\hat z^p)=R(f^p_t,m^p_t),\quad \alpha_t=(\bar N_t+1)\,\sigma\big(\mathrm{MLP}_\alpha[e_t;\log(\bar N_t+1)]\big),\ \bar N_t=\mathrm{sg}(N_{t-1})
$$

$$
\textbf{(2·sg) write}\qquad \Xi_t=c_t\odot\tilde\Xi_t,\quad \tilde\Xi_t=\rho_t\odot\Xi_{t-1}+(1-\rho_t)\odot\pi\,\Xi_0+w_tq_t\otimes(1,\,e_t,\,\mathbf 0)+\textstyle\sum_{\ell\in\mathcal L}w_{t-\ell}\,p_{t-\ell}\otimes(0,\,\mathbf 0,\,\mathbf 1_\ell\otimes x_t),\quad p_t=c_t\odot q_t,\quad c_{t,k}=\mathbb 1\big[\tilde n_{t,k}\ge n_{\rm die}+(n_{\min}-n_{\rm die})\,\mathbb 1[k=k^\ast_t]\big],\quad \rho_{t,k}=e^{-\Delta t_t\,(r_{\rm fl}+\operatorname{softplus}\,\mathrm{MLP}_r[e_t;\log\mathrm{sg}(n_k)])}
$$

**3. J-sm·cat, the categories over the slow state (EW4), lines (1·z), (2·z), (3·z):**

$$
\textbf{(1·z) population and categorize}\qquad \big(s_t,\,q_t\big)=\Big(\tanh\big(\tilde U z_{t-1}+W h_t+\eta\big),\ \operatorname{softmax}_k\Big(\big[\log n_{k}-\tfrac{\lambda}{2}\|e_t-U_{k}/n_{k}\|^2\big]_{k\in\mathcal B_{t-1}}\oplus\big[\log\alpha_t-\tfrac{\lambda_0}{2}\|e_t-u_0\|^2+\tfrac{d}{2}\log\tfrac{\lambda_0}{\lambda}\big]_{k=k^\ast_t}\Big)\Big),\quad e_t=\mathrm{MLP}_e\big[h_t;\ z_{t-1}\big],\ h_t=\mathrm{Conv}(x)_t,\ x_t=\big[\hat g^{\circ}_t;\hat g^{\bullet}_t\big],\ \hat g^p_t=\Big(m^p_t\odot\textstyle\sum_j\tilde q^p_jG_j(\hat z^p),\ m^p_t\Big),\ (\tilde q^p,\hat z^p)=R(f^p_t,m^p_t),\quad \alpha_t=(N_{t-1}+1)\,\sigma\big(\mathrm{MLP}_\alpha[e_t;\log(N_{t-1}+1)]\big)
$$

$$
\textbf{(2·z) slow state and write}\qquad \big(z_t,\,\Xi_t\big)=\Big(\bar z_0+e^{-r_{\rm fl}\Delta t_t}\big(a_t\,z_{t-1}+(1-a_t)\,\tfrac1M\tilde V^{\top}s_t-\bar z_0\big),\ c_t\odot\tilde\Xi_t\Big),\quad a_t=1-\Delta t^{f}_t/\tau_t,\quad \tau_t=\tau_{\rm lo}\big(\tau_{\rm hi}/\tau_{\rm lo}\big)^{\sigma(w_\tau^{\top}h_t+b_\tau)},\quad \tilde\Xi_t=\rho_t\odot\Xi_{t-1}+(1-\rho_t)\odot\pi\,\Xi_0+w_tq_t\otimes(1,\,e_t,\,\mathbf 0)+\textstyle\sum_{\ell\in\mathcal L}w_{t-\ell}\,p_{t-\ell}\otimes(0,\,\mathbf 0,\,\mathbf 1_\ell\otimes x_t),\quad p_t=c_t\odot q_t,\quad c_{t,k}=\mathbb 1\big[\tilde n_{t,k}\ge n_{\rm die}+(n_{\min}-n_{\rm die})\,\mathbb 1[k=k^\ast_t]\big],\quad \rho_{t,k}=e^{-\Delta t_t\,(r_{\rm fl}+\operatorname{softplus}\,\mathrm{MLP}_r[e_t;\log n_k])}
$$

$$
\textbf{(3·z) read}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=D_\theta\Big(\mathrm{VIB}\big(\Pi^r[\,e_t;\ z_t;\ \bar Y_t^{\top}q_t;\ (\bar Y_t^{\odot2})^{\top}q_t-(\bar Y_t^{\top}q_t)^{\odot2};\ q_t^{\top}\log q_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big),\quad \bar Y_t=\big(Y^{v}_t+\kappa_0\bar y_0\big)\oslash\big(Y^{m}_t+\kappa_0\big)
$$

**3-sg. J-sm·cat with `cat.state_grad = sg` (displayed here for the first time), lines (1·z·sg), (2·z·sg), (3·z):** line (3·z) is the one above.

$$
\textbf{(1·z·sg) population and categorize}\qquad \big(s_t,\,q_t\big)=\Big(\tanh\big(\tilde U z_{t-1}+W h_t+\eta\big),\ \operatorname{softmax}_k\Big(\big[\log\mathrm{sg}(n_{k})-\tfrac{\lambda}{2}\|e_t-\mathrm{sg}(U_{k}/n_{k})\|^2\big]_{k\in\mathcal B_{t-1}}\oplus\big[\log\alpha_t-\tfrac{\lambda_0}{2}\|e_t-u_0\|^2+\tfrac{d}{2}\log\tfrac{\lambda_0}{\lambda}\big]_{k=k^\ast_t}\Big)\Big),\quad e_t=\mathrm{MLP}_e\big[h_t;\ z_{t-1}\big],\ h_t=\mathrm{Conv}(x)_t,\ x_t=\big[\hat g^{\circ}_t;\hat g^{\bullet}_t\big],\ \hat g^p_t=\Big(m^p_t\odot\textstyle\sum_j\tilde q^p_jG_j(\hat z^p),\ m^p_t\Big),\ (\tilde q^p,\hat z^p)=R(f^p_t,m^p_t),\quad \alpha_t=(\bar N_t+1)\,\sigma\big(\mathrm{MLP}_\alpha[e_t;\log(\bar N_t+1)]\big),\ \bar N_t=\mathrm{sg}(N_{t-1})
$$

$$
\textbf{(2·z·sg) slow state and write}\qquad \big(z_t,\,\Xi_t\big)=\Big(\bar z_0+e^{-r_{\rm fl}\Delta t_t}\big(a_t\,z_{t-1}+(1-a_t)\,\tfrac1M\tilde V^{\top}s_t-\bar z_0\big),\ c_t\odot\tilde\Xi_t\Big),\quad a_t=1-\Delta t^{f}_t/\tau_t,\quad \tau_t=\tau_{\rm lo}\big(\tau_{\rm hi}/\tau_{\rm lo}\big)^{\sigma(w_\tau^{\top}h_t+b_\tau)},\quad \tilde\Xi_t=\rho_t\odot\Xi_{t-1}+(1-\rho_t)\odot\pi\,\Xi_0+w_tq_t\otimes(1,\,e_t,\,\mathbf 0)+\textstyle\sum_{\ell\in\mathcal L}w_{t-\ell}\,p_{t-\ell}\otimes(0,\,\mathbf 0,\,\mathbf 1_\ell\otimes x_t),\quad p_t=c_t\odot q_t,\quad c_{t,k}=\mathbb 1\big[\tilde n_{t,k}\ge n_{\rm die}+(n_{\min}-n_{\rm die})\,\mathbb 1[k=k^\ast_t]\big],\quad \rho_{t,k}=e^{-\Delta t_t\,(r_{\rm fl}+\operatorname{softplus}\,\mathrm{MLP}_r[e_t;\log\mathrm{sg}(n_k)])}
$$

**4. The need family's A (EW5), lines (1·b), (2·s), (3·r):**

$$
\textbf{(1·b) body}\qquad b^p_t=\mathcal S_{\Delta t^b_t}\big(b^p_{t-1};\,x^p_t,\,\mathbb 1^{\rm gap}_t\big),\quad \mathcal S_\Delta(b;x,\gamma)=b^\ast+(b-b^\ast)\odot e^{-\Delta\odot(\iota(x)+\ell(x,\gamma))},\ b^\ast=\iota(x)\oslash\big(\iota(x)+\ell(x,\gamma)\big),\quad \big(\iota(x),\ \ell(x,\gamma)\big)=\big(\Lambda(\mathrm{MLP}_{\iota}\,x),\ \Lambda(\mathrm{MLP}_\ell[x;\gamma])\big),\quad \Lambda(u)=r_{\rm lo}\big(r_b/r_{\rm lo}\big)^{\sigma(u)},\quad x^p_t=\big[\hat g^p_t;\ \hat g^{\bar p}_t\big],\quad \hat g^p_t=\Big(m^p_t\odot\textstyle\sum_k\tilde q^p_kG_k(\hat z^p),\ m^p_t\Big),\ (\tilde q^p,\hat z^p)=R(f^p_t,m^p_t)
$$

$$
\textbf{(2·s) incentive}\qquad s^p_{i,t}=\Big[\Psi\big(\hat b^p_t\big)-\Psi\big(\mathcal S_{\tau_c}(\hat b^p_t;\,P^pg_i,\,0)\big)\Big]_+,\quad \Psi(b)=\big\|\omega\odot[\theta-b]_+\big\|_4^2,\quad \hat b^p_t=b^p_t\odot e^{-T_a\odot\ell(x^p_t,0)},\quad g_t=\Big[\hat g^{\circ}_t-(1-\vartheta)\odot\mathrm{sg}\big(\hat a_t-\hat a^{\rm tw}_t\big);\ \hat g^{\bullet}_t\Big]
$$

$$
\textbf{(3·r) read}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=D_\theta\Big(\mathrm{VIB}\big(\Pi[\,x^{\circ}_t;\ o^r_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big),\quad o^r_t=\Big[\textstyle\sum_{i\in\{t\}\cup\mathcal W_t}\operatorname{softmax}_i\big(x^{\circ\top}_tW_{Q,j}^{\top}W_{K,j}\,g_i/\sqrt{d_k}+\beta_j\,s^{p(r)}_{i,t}\big)\,W_{V,j}\,g_i\Big]_{j=1}^{H}
$$

**What the two `sg` displays say.** `sg` sits at four sites: n_k and U_k/n_k in the held scores, N in α, and n_k in the fading rate's logarithm. Nothing is stopped on b, on z, or on the content sums Ȳ. The value of every quantity is the same as without `sg`; only the backward differs.

### Where-list (the owners' lists hold item for item; ▲ marks what this file changes)

- ▲ **Exact and waiting stages, clocks, floor:** §1.
- ▲ **Real-frame index.** Every ring, trace, buffer and table write of the acts line advances on real frames and is held on absence rows. All of its first-effect counts are therefore counts of real frames. An absence row only fades what is there; it is never a first effect.
- ▲ **The birth score on an all-empty row; `put_at`; the lifetime statistic; the compared group:** §2.
- ▲ **Shapes of `composed`'s inputs; `rest()`'s backward; the two ladder functions:** §3.
- Everything else, including every parameter, width and initial value, is the owner's.

### In words

- **The guard.** Her act line promises that what her own act did to him is held apart and read only by her model of him. The check of that promise asks when each stored number could first feel one of her draws. EW6 answered with lists of gated steps. Those lists were right in kind and wrong in four places. They are now counted on one clock, frame by frame, from the lines themselves.
- **The categories' rules.** Whether her categories die too fast is now judged with the living ones counted, with each level of the operator's birth row weighted alike, and with one answer for all runs that will be compared.
- **The need family.** A body that has learned nothing can now be caught at the first reading, without waiting for the second. The level a body settles at when no one is there can now be learned through without breaking the first step.
- **The sets.** For each training set the operator sees which rows it would draw, which it cannot represent, and which its files are silent about.

---

## 1. S-2 closed: the coverage guard

### 1.1 What was wrong

| # | Defect | Found by |
|---|---|---|
| 1 | One dense life cannot open every gate: by (1·r), ∅ carries the factor (1 − ε), so a change and a mark exclude each other on a frame, and a mark also needs S^χ ≤ κ^∅ | CCEW1 S-2 |
| 2 | Lemma W (i), "opening a gate never lands a path later", is false when an exact stage follows a waiting one | CCEW1 S-2 |
| 3 | The sparse life's key rule asks four exact gates at probability 0.1 to be open at once, for several draws; it may never end | CCEW1 S-2 |
| 4 | `guard_gated` uses `s` outside its comprehension (`NameError`) and keeps only the last draw's bound | CCEW2 EW6-T1 |
| 5 | An exact stage counts calendar frames, while the members' ring advances on real frames only | CCEW2 EW6-T2 |
| 6 | **New: the path counts and the display's indices disagree by one frame.** (3·r) reads b_{t+1}, which holds draws through t + 1 − δ, so the views first move at s + δ − 1; EW6's table says s + δ. (2·E-p) reads X_{t−λ} at frame t, so the arm's lag-λ gate is at s + λ; EW6's table puts it at s + λ + 1. On a waiting stage a long count only weakens the check. On an exact stage it asks the gate at the wrong frame, so a correct kernel can raise "undeclared path" and a wrong one can pass | this file |
| 7 | **New: the draw has its own gate.** ê_t(ε) is ε^∘·softmax(·) evaluated on the commanded frame. If the command itself does not cross the change threshold, nothing is written, whatever his gates do | this file |
| 8 | **New: a path is declared where the masks forbid one.** EW6's table gives h^{χ∘}, her law, her clock and her mark a path through the traces. χ∘ zeroes the draw and ghost rows of the counts and the traces (EV6's where-list, and the common sentence: "never by her code, … her law, her marks"). A leak of her draws into her own view would have been accepted as declared, at exactly the leaf the promise is about | this file |

### 1.2 The repaired declaration

A **path** is a list of stages (gate, count d, kind, post-delay p), all on the **real-frame index** of one life. This is one declared clock: the map from real frames to calendar frames is a schedule fact and not a gate.
- **Waiting:** the effect is carried in storage. It passes at the first real frame at or after T + d whose gate is open, and lands p real frames later.
- **Exact:** the effect is readable at real frame T + d only. If the gate is closed there, the path is cut (∞).
- A stage without a gate is a fixed delay.

B(e, s) is the minimum over e's declared paths of the landing frame, for element group e and draw frame s. The gate at a frame is evaluated by **the same expression the step uses** (for the arm: ν_t = pres^•_{t−1}(1 − g_t) k4^•_t), never by a second formula. So whether a read on the first real frame after an absence counts is answered by the code's own value.

**Lemma W′ (replaces Lemma W).** Let T_P(s; G) be the landing frame of path P under gate schedule G, on real frames.
1. **Floor.** For every G, T_P(s; G) ≥ s + Σ_k (d_k + p_k). Equality holds when each gate of P is open at the frame where the all-open itinerary asks for it.
2. **Order, only where it is true.** If no waiting gate comes before an exact stage of P, then opening more gates never makes T_P later. Without that condition this is false.
3. **Upper bound, on the tangent run.** If each stage's own statement holds in the step, then on the tangent run around the control run no element of group e first moves later than B(e, s; G_control), and an element with B = ∞ does not move. A gate that reads her own changes or marks takes its control-run value. A forced run that flips such a decision has different gates, so (3) says nothing about it.

*Proof.* (1) Each stage maps T to a value ≥ T + d + p, with equality when its gate is open at T + d; induct. (2) Before the first waiting gate T is the same under both schedules, so an exact stage there keeps its frame and can only turn from cut to uncut. After it, the map T ↦ first open frame ≥ T + d is non-decreasing in T and non-increasing in the open set; induct. (3) Induct along the earliest uncut path. A tangent cannot change a gate, because a gate is a step decision with zero derivative in this run. ∎

**Check against CCEW1's counterexample** (EW6's own `compose`; lag 33 at δ = 3; ν open only at frame 36). With two real frames removed the path lands at 36. With every real frame open it is ∞.
- (1) holds: the floor is 0 + 33 + 1 = 34, and both 36 and ∞ are ≥ 34.
- (2) makes no claim here: that path has a waiting "real" gate before an exact stage.
- On the repaired declaration the case cannot be written. "Real" is the clock and not a gate, the arm's path is the single exact stage (ν, λ), and (2) covers it. Removing two real frames changes the clock, and no part of the lemma compares two clocks.
- *Private arithmetic* (`/tmp/claude-0/EX2/lemma.py`; not evidence): both landings reproduce. Over 20,000 random stage lists and schedules, the floor was never violated. Order was never violated under the condition of (2). Where the condition fails it was violated 337 times, so the condition is needed. A small Boolean index model written from (2·r), (2·E) and (2·E-p) agreed with the list below on all 3,000 random schedules.

### 1.3 The lists, written from the lines' own indices

Every path starts with an exact stage of count 0 on the draw's own gate, **cmd_s** = [the commanded frame crosses the change threshold] ∧ [the draw is valid]. Guard draws are placed at frames where cmd is open, read from the control run. y is the target column, and m the write weight.

**tc (record line, E, arm) and ctg (J-ct-ag·h).** All counts are real frames.

| Element group | Stages after cmd_s | Dense landing | EW6 had |
|---|---|---|---|
| ring rows (draw, ghost K-mean); members | none | s | s |
| traces b_{t+1}, χ_{t+1} (draw, ghost rows); h^𝟏; his read law; his read outputs | (no gate, δ − 1) | **s + δ − 1** | s + δ |
| table C, draw and ghost rows × column y (tc, ctg) | (y·m, δ, wait, 1) | **s + δ + 1** | s + δ + 2 |
| 𝓜 of E (tilt) and what reads it | (ν, δ, wait, 0) | **s + δ** | s + δ + 1 |
| 𝓜 of the arm, lag λ ∈ Λ, and what reads it | (ν, λ, **exact**, 0) | **s + λ**, at most s + δ + 30 | s + λ + 1 |
| **h^{χ∘}, her law, clock, mark, code∘, ς, keep flag, act head** | **no path** from a draw | ∞ | **s + δ, s + δ + 1** |
| h^{χ•}, his mark, a^C, ã, s_t, c^•, 𝓜⁰ | no path | ∞ | ∞ |
| the realised route (her rendered act in her next input), closed-loop lives only | (no gate, 1), then the leaf's path from real inputs; its class is `realised`, never 𝓗 | s + 1 onward | the same |

- The realised route is a separate declared source. On the guard's open-loop lives the inputs are data and this route is absent, so any movement of her own view raises. On the closed-loop lives of `guard.realised_paths` it is allowed, typed `realised`.
- **The counts follow the display: `ring_push` at frame t must hand the traces the row of t + 1 − δ.** EW6's note calls `b` "the traces through t − δ", which agrees. Its table corresponds to a pop of row t − δ at frame t, one frame later throughout. I could not see `ring_push`'s body, so test `tc.ring_index` (one impulse, exact frame) settles it before any other coverage test. If it fails, the code is changed and not the list.
- `max_delay` stays **δ + 31 (tc)** and **δ + 2 (ctg)**, the owners' declarations. They remain upper bounds, one frame loose.
- δ ≥ 1 is needed for the views' count, which `qc.dead_time` already guarantees.

**J-allo-a (need family A with acts; the list EW5 owed; max 601).** The draw reaches state only through the share field σ_s = sg(â_s − â^tw_s), which is not gated by a change threshold. Its first gate is **shr_s** = [draw valid] ∧ [her validity m^∘_s]. N is the ring length (600).

| Element group | Stages after shr_s | Dense landing |
|---|---|---|
| σ of record s | none | s |
| g of record s, its key, value and rate caches | exact, 0, on [1 − ϑ > 0]; cut at ϑ = 1 | s |
| reads at s, her code, the twin's code (record t is in its own read) | the same gate, 0 | s |
| the past part of the draw at s + 1; σ of record s + 1 | that gate, then (shr, 1, exact, 0) | s + 1 |
| slot of the record born j real frames later, 2 ≤ j ≤ N, and its caches | the previous row iterated: a later draw reads a read that held record s | s + j |
| the slot that held record s, after it leaves | (no gate, N), then the write that replaces it, 1 | s + N + 1 = s + 601 |
| b^∘, b^•; the lived half of g | realised route only | s + 1 onward |
| his half of any record; durations; birth and validity flags; ring clock | no path (data-driven inputs) | ∞ |

- The incentive s_{i,t} has two ramps, on the lack and on the improvement. Both are read-time gates and neither holds state. They can only close a read. A chain cut at one frame is reopened at the next, because record s stays in the ring. The list therefore gives the earliest landing with ramps open, asserted as an equality only on a life started below θ. Elsewhere the read's landing is the first real frame at which the control run's read weight on record s is nonzero.
- On an absence row the draw is invalid and the ring is held. The re-formed draw after the gap belongs to the next real frame.
- `source` = ∅ and `own_cf` = {σ}, as EV6 files. This list certifies timing. It does not make σ an estimate of anything.
- J-iv-a and J-ta″ have no list yet: "late gated effects not certified on sparse lives" stays beside them.

### 1.4 Eight lives, two of them dense

| Life | Schedule | What it asserts |
|---|---|---|
| **Change-dense** (1) | both people cross the change threshold at every real frame, both present, every exposure on; no mark can occur | dense equality and `window_covers` for every group except mark columns |
| **Mark-dense** (1) | both present, neither changes; every frame carries a mark. The clock restarts after each mark, so S^χ(Δ) ≤ κ^∅ must hold at every frame: a test-only offset adds β₀ = 40 s⁻¹ to β^r, and S ≤ e^{−β₀Δ} = e^{−4} = 0.018 < 0.05 whatever the state. The formula is unchanged and still reads the state | dense equality and `window_covers` for the mark and exposure columns |
| **Sparse** (1) | each gate open with probability 0.1; one run of 50 absence rows from frame 200 | the gated bound |
| **Mixed** (5) | each gate open with probability 0.5 | the gated bound |

- The guard's draws are commands, not rendered acts, so on the mark-dense life a command can cross the threshold while her real channels hold still.
- **`Family.dense_life(group)`** names the life on which each group's gates are all open. Each group is asserted there, and every group has one.
- **Key rule, waiting paths only:** the sparse and mixed keys are the first in a fixed sequence for which every waiting-only path of every guard draw lands inside the life. It ends: each waiting gate opens again with probability one, and life length is max(600, `max_delay` + 140 + 50 + 40·n_wait).
- **A cut path prints "cut on this life"** with its group, draw and lag. Each declared path must be uncut on at least one life. That holds by construction on the dense lives, where ν is open at every frame.
- **Two companions of the dense test.**
  - `tc.paths_dense_tight`: the measured first effect must **equal** the listed landing. EW6 compared the list with itself through `gated_bound`, which cannot see an index error.
  - `tc.exact_frame_probe`: on the change-dense life ν is closed at the single frame s + λ. The arm's lag-λ element must not move for that draw. With ν closed at s + λ + 1 instead, it must move at s + λ. One case places an absence between s and s + λ.

### 1.5 The guard, keyed per draw

```python
# harness/gated_bound.py: the object imported as guard.gated_bound (EX1 X-1); INF = float("inf")
def gated_bound(s, path, gate, end):                          # s: draw's real-frame index; gate(name, u) = the step's own expression, control run
    T = s
    for name, d, kind, post in path:                          # name None: a fixed delay, always open
        T += d
        if name is None: T += post; continue
        if kind == 'exact' and not gate(name, T): return INF  # readable at one real frame only: cut on this life
        while kind == 'wait' and not gate(name, T):           # carried: first open real frame at or after T + d
            T += 1
            if T > end: return INF
        T += post
    return T
def bounds(slot, form, life):                                 # {(group, draw): [landing per declared path]}; draws sit where cmd (or shr) is open
    G = life.gates(keep=life.control_keep_flags())
    return {(e, s): [gated_bound(s, p, G, life.end) for p in slot.first_effect_paths(form, e)] for e in slot.element_groups(form) for s in life.draws}
def window(slot, form, life):                                 # rows to run after each draw: one maximum per life; read BEFORE the runs
    cal = life.calendar                                       # real-frame index -> row
    lag = [cal(T) - cal(s) for (_, s), Ts in bounds(slot, form, life).items() for T in Ts if T < INF]
    return max([slot.max_delay(form)] + lag) + 20
def check(slot, form, lives, first, log):                     # first[life.name][e, s]: first real frame the tangent moves group e for draw s (else absent)
    uncut, want = set(), {(e, i) for e in slot.element_groups(form) for i in range(len(slot.first_effect_paths(form, e)))}
    for life in lives:                                        # change-dense, mark-dense, sparse, five mixed
        B = bounds(slot, form, life)
        uncut |= {(e, i) for (e, _), Ts in B.items() for i, T in enumerate(Ts) if T < INF}
        for (e, s), Ts in B.items():
            b, t = min(Ts, default=INF), first[life.name].get((e, s), INF)
            if t < INF: assert b < INF, f'undeclared path: {e}, draw {s}, {life.name}'
            if t < INF: assert t <= b, f'declared path too short: {e}, draw {s}, {life.name}'
            if life.name == slot.dense_life(e): assert t == b, f'dense landing: {e}, draw {s}: measured {t}, listed {b}'
            if t < b: log(('early', life.name, e, s, t, b))   # printed; blocks the gate run until explained
            if b == INF and Ts: log(('cut on this life', life.name, e, s))
    assert uncut == want, f'cut on every life: {want - uncut}'
```

- Four functions, 31 lines; harness, exempt from the count. The class lattice, certificates and forced flips stay the host's.
- **Order in EX1's `run_guard`:** the host calls `window(slot, form, life)` for every life first, makes its leaf records with that window (tangent, value, and forced at t and at t_s, each lasting the same W), and then calls `check` with the tangent records, keyed by (element group, draw). EX1's `G.check(slot, lives, traced)` stands for this call.
- **Executed privately** on eight synthetic Boolean lives against a small forward index model written apart from the lists (δ = 3; not evidence). The correct model passes. Each of four planted faults is refused: the ring popped one frame late, a draw row leaked into her own view, the arm's gate one frame off, and a mark-column write one frame late. The last is refused on the mark-dense life and not on the change-dense one.
- An early arrival fails on a dense life, by the equality. Elsewhere it is printed: a gate may be more open than the control expression says only if the list is wrong, so the print blocks the line's gate run until it is explained.
- **Scope, printed with the result:** "timing is certified for the tangent run around the control run. A forced run that flips a change, a mark or a keep flag is checked over the window from its first-taint frame, not against the bound."

### 1.6 The price, as one maximum per life

Planning arithmetic, not measured, at δ = 3, on EW6's base of 25 frames for the 2.1 GPU-h line.
- The two dense and five mixed lives need δ + 51 = **54** frames. The arm's path has the longest count and no waiting gate, and no waiting path overtakes it (500 random mixed schedules: always 54). The sparse life needs **≈ 104** (54 plus the 50 absence rows; mean 105 over 500 schedules, maximum 142).
- The mean is (7·54 + 104)/8 = 60.3 frames, so r = 2.41. The price is 2.1·[(1 − w) + w·r] = **3.58 GPU-h central** (2.99 at w = 0.3; 5.06 at w = 1), or 3.2 / 3.9 h on a 4090 / 3090. EW6 had 3.74 (3.08–5.38). CCEW1 expected a figure nearer 3.32, which is the uniform 54-frame window. The remaining 0.26 is the absence inside the sparse life's window.
- **J-allo-a's own line, never inside the above (CCEW2 EW6-T4):** the list is symbolic in the ring length N, so the eight lives run at N = 40 (window 61), and one full-length run at N = 600 checks the last row of its list. Scaling EW6's per-form share gives ≈ 0.85 + 0.36 = **≈ 1.2 GPU-h (0.6–2.4)**, a guess until `perf.block_profile`.
- Both lines sit beside a set, not in it.

### 1.7 Labels that go with the guard

- **Fallback, wherever v10.9 does not yet run this guard (CCEW3 EW6 obj. 3):** "late gated effects not certified on sparse lives" stands beside the common sentence, beside L27's sentence and beside **every set holding acts**, not only beside results. The masks hold by construction; what is missing is the check.
- **The inherited clause, in both sentences (obj. 1):** "and except the tied population rows of the record line and J-ct-ag·h, placed at birth at either pull; at pull on the rows relax toward them, at pull off they fade from birth, …", the rest unchanged.
- **The contrast (obj. 2):** "the pull adds nothing to the contrast and cannot bias it toward the population; it can change how fast the contrast fades, through his own view." This replaces "on the contrast the pull has no reach".

---

## 2. The categories' rules

### 2.1 R1 on a censored median

The lifetime of a category born in this life runs from birth to clearing, in real frames. A category still alive at the reading, or at its life's end, is **censored** there: it lived at least that long. One cleared on an absence row is censored at the last real frame before it, because a long absence ends categories at any setting of n_die and says nothing about churn. Those are counted and printed. Inherited slots and cleared ones that were never born in this life do not enter.

For each `cause_birth` level and each (pull, floor) cell, form the Kaplan–Meier survival Ŝ(a) = Π_{j ≤ a}(1 − d_j/y_j), with d_j deaths at age j and y_j categories known to have reached age j. On whole frames, "median below 10" is exactly **Ŝ(9) ≤ ½**, so R1 reads one number and needs no search. If Ŝ never falls to one half, the rule does not fire.

*Why it matters (exact arithmetic, an illustration and not data).* Take a healthy bank with a constant death rate, a true median of 27.7 frames, read 12 frames after the births. The categories that have already died have median 5.6. EW4's rule would fire on that. Ŝ(9) = e^{−9/40} = 0.80 does not.

*What it assumes:* censoring is unrelated to how long a category would have lived. That holds for the reading time and a life's end. It is approximate for absences, hence the count.

### 2.2 Pooling with equal weight per level

R1 and R2 are pooled as **an equal-weight mean over contributing levels of an equal-weight mean over that level's contributing cells**: of Ŝ(9) for R1, and of the log of the through-state to direct gradient ratio for R2. The first is the survival of a population in which every level counts the same, so "pooled median below 10" keeps its meaning.
- A cell with fewer than 20 births does not contribute and is **named** in the print. (`erase`, pull on) forms no category in this life and is always named.
- If no cell contributes, the rule is "not read", nothing fires, and EW4's birth bars report why.
- Per-level medians, deaths, censored counts and births are printed and **read by nothing**. A single churning level can be outweighed by two healthy ones. This is the price of one rule for all levels, and the print says it: "level X alone would have fired".

### 2.3 One outcome per compared group

A **compared group** is every run whose results will be set side by side as one lesion of another: main, A1, A2, A4, J-cat-b, J-cat-b·n, J-sm·cat, and the cells C-N, V-N-cat, L-b, L-z, C-z that the set holds. The EH2 cell has no such state and is outside.
1. All members run to 5 % of the gate. R1 is read on each. If any fires, **all** restart with n_die = n_min/25 and `sg`.
2. Otherwise all run to 10 %. R2 is read on each. If any fires, all restart with `sg`.
3. Then R3 is read once per body-holding member (§3.3). If any fires, all body-holding members restart at ×10.

Each rule fires at most once per group. The registry stores the outcome's hash, and `group.same_rule_outcome` refuses a comparison across two hashes. So "L-b = main" and "L-z = main" compare runs that differ only in the lesioned part. A member added to a set later runs at the group's stored outcome; if its own reading would have fired, that is printed and the group is rerun or the member is booked as not comparable. **The rules read no loss, set no `cause_birth` level and see no operator choice.**

Cost when a rule fires: for the four EW4 blocks together (68.7 GPU-h; the gate is 20 % of a run) at most 0.7 for R1, 1.4 for R2 and ≈ 1.1 for R3 of repeated work. It is zero if none fires.

### 2.4 The all-empty backward

softmax of a row of −∞ is NaN forward and backward. Masking the result afterwards repairs only the forward: the backward still multiplies a zero by NaN. The repair makes the row finite **before** the softmax:

```python
hit = onehot(ks.clamp_min(0), K).bool() & ((ks >= 0) & isfinite(la))[:, None]   # free slot exists and birth is possible
lg = where(born, s, -inf); lg = where(hit, s_new[:, None], lg)                  # put_at: a choice by where, never a product with a mask
some = isfinite(lg).any(-1, keepdim=True)                                      # num.hard site
q = where(some, softmax(where(some, lg, 0.), -1), 0.)                          # empty row: softmax of zeros, then masked
```

- On an empty row the softmax sees zeros, so its Jacobian is finite. The outer `where` sends it a zero cotangent, and the inner one sends zero to `s` and `s_new`. No NaN can form. On every other row the values are EW4's, bit for bit.
- `U/n` uses `n.clamp_min(n_die)` inside `s`, and `la`'s −∞ at `erase` is a constant outside the graph, as in EW4.
- `cat.no_nan` now runs the backward: an all-empty batch, a batch with one empty row, a full bank, and MLP_α pushed to ±200, at each level. The gradients must be finite, and the empty row's must be exactly zero.
- This settles CCEW2's open question 3 by fixing `put_at`'s form. I had no autograd library in my environment, so the argument is on paper and the test is owed in phase 0b.

### 2.5 The joins' `sg` arms and the minor items

- The two arms are displayed above and counted: 740 / 819 and 648 / 727. After R1 or R2 fires, those lines are the lines of the run and are printed as such.
- **`perm` (CCEW2 EW4-T4):** the caller writes `perm_d = need.derange(B, key)` in the same function that calls the port, and v10.9's lint follows local assignments. No field of the row object carries an index.
- **P-Z3 (CCEW1 m1):** the bound on the slow states' distance, √(8.39·τ_hi/D), is unconditional. The bound on their share of e_t holds on frames whose pre-LayerNorm spread is at least s₀, a registered constant. The share of frames below it is printed (`catz.spread_below`).
- **P-Z2 (m2):** through one chunk ‖∂Ξ_T/∂z_0‖ ≤ Σ_t ‖X_t‖, with X_t the cross block of frame t, in norms where both diagonal blocks are at most 1. It can grow linearly with length and never exponentially. The sum is printed beside the per-frame `catz.gain_bound`.
- **The need's read (m3):** with a_k = Ū_k(k − k⁰) and ā = Σ_k q_k a_k, the port's term splits exactly into ā·Ȳᵀq (a gain on what she already expects) and Ȳᵀ(q ⊙ (a − ā)) (a choice among categories). The RMS share of the second is printed as **`catbn.select_share`**. The sentence "her lack changes which categories her forecast leans on" is claimed only where that share is above the seed spread. When one category holds all the mass it is exactly zero.
- **Price of J-sm·cat (CCEW2 EW4-T5):** with one third of the block at the slow state's κ̂, 23.8 / 32.0 h on a 4090 / 3090, beside the filed 25.3 / 33.7. Neither is measured.
- **One sentence for one fact (CCEW3 obj. 3):** "on a 'moves' stream only z (or the body) moves; the categories only fade, by construction. This is not a mixed level of the operator's row." It replaces the three wordings in EW1 and EW4.
- **Two labels (CCEW3):** J-cat-b·n: "the need selects only among the categories the moment was placed in; how long the lack has lasted is not read." J-sm·cat: "all four (pull, floor) cells are drawn: at floor 0 the pull still reaches the categories, though not z."

---

## 3. The need family's module

### 3.1 The shape contract

| Argument of `composed` | Shape | Who shapes it |
|---|---|---|
| `x` | [..., 260] | the family |
| `gap` | [..., 1], bool, same leading dims as x | the caller |
| `D_flow` | [..., 8], same leading dims as x; keyword-only | the caller, from `W.own_time(..., part = 'body')` |
| returns (A, B, ℓ) | [..., 8] each | |

One assertion sits in `composed`: the leading dims agree exactly, and nothing is broadcast silently. As filed, x is [B, L, S, 260] and D_flow is [B, L, 8]; concatenating the γ column raises (reproduced on arrays of those shapes, and the contract form passes).

| Caller | x | `gap` passed | `D_flow` passed |
|---|---|---|---|
| A, B, C by chunk (S seats) | [B, L, S, 260] | `gap[:, :, None, None].expand(B, L, S, 1)` | `Df[:, :, None].expand(B, L, S, 8)` |
| A with acts, per frame | [B, S, 260] | `gap[:, None, None].expand(B, S, 1)` | `Df[:, None].expand(B, S, 8)` |
| J-cat-b, J-cat-b·n (EW4), per frame | [B, 260] | `gap[:, None]` | [B, 8] |
| J-sm·𝒮 and J-sm-b (EW2), one body | [B, L, 260] | `gap[..., None]` | [B, L, 8] |

Here `gap` before shaping is [B, L], or [B] per frame. `body.shape_contract` runs every row of this table, and one deliberately wrong call that must raise. The expansion copies one stream's stance to both of its seats, so "one stance per stream" is kept by the shape itself.

### 3.2 `BodyLaw.rest()`: the repair filed here (BL-12; CCEW2 EW2-T1; 0 display tokens)

No other file of this round owns this line, and EX1 blocks J-sm-b until it is met. It is filed here as the text of record for `rest` in engine/body/law.py, in place of EW5's:

```python
    def rest(s):                                              # birth balance b*(x_abs, 1); no duration enters
        i, l = s.Lam(s.MLPi(s.x_abs)), s.Lam(s.MLPl(cat([s.x_abs, ones(1)], -1)))
        return i / (i + l)                                    # [8]; never exp(-inf * r)
```

- **What failed.** EW5 formed the balance as `coef(..., D = inf)[1]`, that is (1 − e^{−∞·(ι+ℓ)})·ι/(ι+ℓ). The value is right. In the backward the exponential contributes g·e^{−∞}·(−∞) = g·0·∞, which is NaN for **every** cotangent g, zero included. So J-sm-b fails on its first step even though W_b starts at 0 and sends rest() a zero cotangent. The NaN enters both rate networks.
- **What holds now.** ι and ℓ are both at least r_lo > 0, so the quotient is defined and its gradients, ℓ/(ι+ℓ)² and −ι/(ι+ℓ)², are finite. The value is bit-equal to EW5's: there 1 − 0 = 1 and 1·ι = ι exactly, and the division is the same operation.
- **The displays are untouched.** The balance b^∗ = ι ⊘ (ι + ℓ) is already the displayed definition in 𝒮, and EW2's (1·𝒮b) writes b^∗ at the absent input. The code now computes what the line says. No equation, parameter, state or row changes.
- **Who calls it.** Births in every setting that holds a body, where no gradient flows and nothing changes, and J-sm-b's level term b_{t−1} − b^∗, on every frame, with gradient.
- **Test `body.rest_grad_finite`** (phase 0b, float32 and float64): (i) bit equality with a test-side copy of the old form's value; (ii) with a random cotangent, finite gradients on MLP_ι and MLP_ℓ, not all zero, equal to finite differences in float64; (iii) with a **zero** cotangent, gradients exactly 0; (iv) one full J-sm-b forward and backward at W_b = 0 under the host's `num.nan_scan`: no non-finite gradient anywhere, W_b's own gradient nonzero, and rest()'s two networks receiving exactly zero **through this term**.
- **Negative controls:** the old form must give NaN in (ii) **and in (iii)**. A control that uses only a random cotangent would miss the case that actually occurs at step 0. The old form behind an outer mask, `where(on, b − rest(), 0)` with `on` false, must also give NaN: masking after the fact does not repair it. A stop-gradient on rest() must fail (ii): it would hide the NaN by freezing the balance the line lets the body learn.
- By hand arithmetic at two scalar rates, the old reverse step is NaN at g = 1 and at g = 0, and the new one is finite and exactly zero at g = 0. No autograd library was available here, so the test itself has not been run.

### 3.3 The ladder, split in two

```python
def rho_null(n_w, beta1=0.9): return math.sqrt((1 + beta1) / ((1 - beta1) * n_w))     # Adam's walk on pure noise (EW5 Prop. W)
def ladder_share(share5): return bool(share5 < 1e-2)                                 # read at 5 % of the gate, alone
def ladder_walk(walk, n_w, beta1=0.9):                                               # read at 20 %, only if the share did not fire
    read = [w for w in walk if w is not None]                                        # None: total path 0, "unread", listed by name
    if not read or 2 * rho_null(n_w, beta1) > 0.20: return None                      # n_w < 1,900: not read, reason printed
    return statistics.median(read) <= 2 * rho_null(n_w, beta1)
```

- Either function returning True moves the body group from ×1 to ×10, once, and the gate restarts. `None` never fires.
- `2·rho_null` is 0.50 at 300 steps, 0.28 at 1,000 and 0.20 at 1,900. Below 1,900 steps a healthy body could read as inert, so the walk is not read there.
- **There is one text, in engine/body/law.py.** `ladder.body_alive` in the host calls these functions. The bar 0.1 is deleted wherever it is quoted (EW1, EW2, EW4).
- **The walk statistic is declared by the family.** A, B, C and J-cat-b·n use θ̃ and T̃_a (`body.theta_walk`). J-cat-b reads neither, so it declares `body.rate_walk` on MLP_ι and MLP_ℓ, against the same 2·ρ_null. A matrix's ratio concentrates near ρ_null, so the factor 2 catches an inert one.
- The read group of `share5` stays each owner's.

### 3.4 Wording corrected in EW5 (CCEW1 m1–m5)

- m1: "at 1,000 steps the bar 0.1 lies below the walk's mean, so it misses an inert body more often than not" (about 0.44 of single parameters fall below it), instead of "would never fire".
- m2: heavier tails and positively correlated gradients **raise** the ratio of a pure walk; the factor 2 absorbs both. EW5 §16 had the sign reversed.
- m3: "B ≥ 5.5·10⁻⁷ in exact arithmetic, ≥ 5·10⁻⁷ in fp32".
- m4: the backward's subnormal floor is (2L + 1)·2⁻¹²⁶·max(1, S).
- m5: at the slowest rates A turns subnormal after about 87 days, not "many hours".

---

## 4. The per-set block of operator rows

**Label on the table's name (CCEW3 EW5 obj. 1):** "'First wave' names what this table freezes. It does not say which set the operator should train first, and a set absent here is not placed later by it." The heading "Not in the first wave" becomes "**not trained by this set**".

Nothing below is a recommendation or a default. "Drawn" means drawn in training and scored side by side. n.r. = not representable; n.s. = not separable.

**4.1 Rows of the base (map family with EH2, EN2 lean, EQ6, cache), the same in all eight sets**

| Row | What is drawn, and where it is filed |
|---|---|
| **(pull, floor) cells** | map family: (on × {none, 1/week, 1/day, 1/hour}) and (off, none), five cells at 0.2 each; (off, floor > 0) raises (v13 B.10, EN1). EQ6: every cell definable; (off, floor > 0) fades counts toward 0; birth at C₀ at either pull. Never pooled |
| **Absence clock** | drawn at raw; warped and stopped are reached live without training (v13 B.10). In EQ6, κ_u(Δ) reaches the decay |
| **Absence flow** | map family: no site. EQ6: only fades, by construction |
| **`gap_replay`** | the map's budget {0, ¼, ½, 1} drawn |
| **K4** | shares (0.4, 0.2, 0.4) for `k4_write` {0, ½, 1} per group; word clause at factor 1; (iii)'s two forms labelled; other readings as v13 B.10; K4b, K9/Q36, `send_snippets`, habit exponents no place |
| **Principle 3** | EN2's rows: `strong` live; `complete` beside, labelled broader; `weak` beside |
| **`cause_birth`** | **EH2 draws it**: learned / erase / overlay at 0.3 each, and 0.1 for a diagnostic cell; per life; scored at each level; none chosen. EQ6: no place |
| **Erasing or overlaying; `write_depth`** | map: erase in S's map; overlay through store records and `cause_birth`. EQ6: erase only; overlay n.r. `write_depth`: no chain in these sets, so no site |
| **Singular evening; `keep_singular`; keep criterion** | map: off, learned, dilute 8 / 4 / 2; keep levels × budgets drawn; criterion ½ / ½. EQ6: off and learned; dilute n.s. |
| **`omission.stings`** | EQ6: his timed mark, off / on-present / on-session at ½ / ¼ / ¼; "off = no timed mark; untimed non-arrival still written as exposure without event (n.s.)". Map: n.s. Never pooled across families, never decided |
| **`mourn.drains`, `drain_scope`, `partner_maps`** | live only, not drawn; `partner_maps` only where partners change |
| **`ache.ages`** | no place in any part of the eight sets |
| **`seek.forecast`** | "on" n.r.; no act reads or is chosen by a forecast. L27: no place |
| **`attn.feeds`** | no place |
| **No-place list** (`hostile.binds`, `bond.any`, `detach`, `letgo.operator`, L25, L27, `protest.valued`, `disclose.valued`, guests' templates) | no place |

**4.2 Rows that differ between sets**

| Row | Z4 | Z5 | Z1 | Z6 | Z8 | Z9 | Z10 | Z11 |
|---|---|---|---|---|---|---|---|---|
| Added parts | B | A, A-N, B | A, A-N, B, V-N | A, A-N, acts, B | g3, A, A-N | g3, A, A-N, acts | g3, A, A-N, acts, B, V-N | Z10 + J-vp-n main |
| (pull, floor) beyond the base | B: every cell, inside the centred ball | B as Z4; A: not reached, n.s., not drawn | as Z5 | as Z5 | A: not reached | A: not reached | as Z5 | as Z5; J-vp-n's body not reached |
| Absence flow beyond the base | B only fades | A's body moves / only fades, ring held; B only fades | as Z5, and J-vp-n's body follows the stream's one stance | as Z5 | A as Z5 | A as Z5 | as Z1 | as Z1 |
| Absence clock beyond the base | κ_u in B's fades | + κ_u in A's body flow | as Z5 | as Z5 | A's body flow | A's body flow | as Z5 | as Z5 |
| **ϑ_N** | no site | site, no effect (no acts) | site, no effect | **live** | site, no effect | **live** | **live** | **live** |
| Erasing or overlaying; `cause_birth`; `write_depth`, added parts | B erase only; no place; n.r. | A, B erase only; no place; n.r. | as Z5 | as Z5 | A erase only; g3 erase only | as Z8 | as Z5 and Z8 | as Z10 |
| Singular evening, added parts | B: ς in the write | A: `reader_only`, levels n.s.; B as Z4 | as Z5 | as Z5 | A as Z5 | A as Z5 | as Z5 | as Z5 |
| `omission.stings`, added parts | B n.s. | A n.r.; B n.s. | as Z5 | as Z5 | A n.r.; g3 written by construction | as Z8 | as Z5 and Z8 | as Z10 |
| K4, added parts | his half of ĝ at `k4_write` | both seats at `k4_write` | as Z5 | as Z5 | as Z5 | as Z5 | as Z5 | as Z5 |
| Principle 3, added parts | door to b, d̂ (B) | `strong` (A), door (B) | as Z5 | as Z5 | `strong` (A) | `strong` (A) | as Z5 | as Z5 |
| Coverage lines beside | — | — | — | J-allo-a ≈ 1.2 | — | J-allo-a ≈ 1.2 | J-allo-a ≈ 1.2 | J-allo-a ≈ 1.2 |
| GPU-h (EW5 §9.3, unchanged) | 193.77 | 208.77 | 210.63 | 213.37 | 203.00 | 207.60 | 219.13 | 222.24 |
| **Not trained by this set** | acts, needs in a ring, replay, any EW2–EW4 field | acts, replay, new fields | as Z5 | replay, new fields, other act lines | acts, B, replay, new fields | B, replay, new fields | replay, new fields, other act lines | as Z10 |

- **ϑ_N in stage S8 (Z6, Z9, Z10, Z11):** its levels (realised, need-free, mix) are drawn per stream in A with acts, **scored per level, never pooled, none chosen**, settable live. Labels: "on Seamless every act and draw is a proxy", the live-change fact, and the acts-adder label. S8 also carries §1.7's fallback label until the guard runs on §1.3's list.
- **g3 (the coupling gate) is a gate cell and trains nothing to a full run.** Its (pull, floor) cells are drawable, and (off, floor > 0) raises. **Not stated in the files I read:** its absence flow, and its ϑ_N cell beyond "no effect".
- **Sources, so that a reader can correct a cell:** v13's table (EN1 B.10) for the map family; v14 to v16 (EO1, EP1 and EQ1 B.10) where they amend it; EQ6 §13.2; EW5 §9.2 and §12; EW1 B.10. v13's cells were not re-derived against the oldest files. If v10.9's B.10 differs from a base cell, v10.9's cell governs and this one is reprinted.

---

## 5. Training data, objective, and why it carries the Principles (unchanged)

- **Data:** the Seamless Interaction **train** split, through training/data/README.md's features and training/data/loader.py's shapes as the parents record them: both people's 65 channels and validity per 100-ms window, chunks of 600 frames at B = 64, state carried between chunks and reset at a life's birth, lives of 4–40 chained interactions under the synthetic gap law. I opened neither data nor loader. The guards run on synthetic lives only. Validation is for gates and evaluation; test is untouched.
- **Objective, per owner:**
  - every setting: masked Gaussian likelihood of **both** people's observed features at 2–30 s, plus the bottleneck's KL term;
  - the acts line adds EW6 §7's timing, type and pair likelihoods and, on E and the arm, the growth term that reaches the bet's parameters only;
  - A with acts adds the act head's likelihood; B its voice-activity prediction loss;
  - the categories add nothing.

  **This file adds no loss term.** No objective rewards, scores or selects either person's expressions.
- **Why it makes her state carry what brief.md asks:** forecasting both people from a state carried over gaps makes the state hold what of their past still matters (Principles 1, 2). Reading him only through her own body map puts him in her coordinates (Principle 3). The need, satiable by form, only changes what she reads (Principle 6). The rules here protect that claim: a dead body, a churning memory or a leaking act line would otherwise pass as a trained one.
- **Learned, not derived:** every behaviour. What is fixed here are test schedules, thresholds of engineering rules and shapes.

## 6. Parameters, state, inputs, outputs, cost

| | Parameters | Carried state per stream | Cost per frame |
|---|---|---|---|
| Acts line of record; E and arm | EW6 §11.5's, unchanged | C 2,160 fp64, rings, traces, clocks; banks 64 + 64 on E and the arm | unchanged |
| J-cat-b·n; J-sm·cat | EW4 §9: ≈ 0.64 M; ≈ 0.82 M beyond the decoder | Ξ 52,032, + b 8 or + z 32; ring 9,600 | ≈ 0.86 M; ≈ 1.01 M multiply-adds + D_θ |
| Need family A / B / C | EW5 §8, unchanged | b 8 per seat; A's ring of 600 records; B's M 1,600; C's store | unchanged |
| **Added by this file** | **0** | **0** (lifetime counters live in the log) | one comparison and one `where` per frame in the categories |

Inputs: both people's 65 features and validity, durations, gap flag, operator rows. Outputs: μ, σ² per target person and horizon; on act lines also her drawn command. Live: inside the 10-Hz budget, as the parents state.

**Prices beside a set:** coverage 3.58 (2.99–5.06) GPU-h with any tc or ctg line; ≈ 1.2 (0.6–2.4) with J-allo-a; repeated work when a rule fires ≤ 3.2 for all four category blocks. No block's own price changes.

## 7. The rules as code, and the forward pass

The forward passes are the parents' and remain at most 30 lines: EW6 §11.1, EW4 §11 with §2.4's four lines in place of its `lg` and `q` lines (32 lines with them spelled out; they move into one named helper, `cat.place`, so the step stays at 29), and EW5 §6 with §3.1's shaped arguments. The rules, one function per rule (24 lines; executed privately with stub readings: no rule, R1, R2, the share and the walk each fire or stay silent as written):

```python
def km(dur, dead, at):                                        # Kaplan-Meier survival past `at` real frames; dur [n], dead [n] bool
    S = 1.
    for t in range(1, at + 1):
        y = sum(d >= t for d in dur)                          # known to have reached age t
        if y: S *= 1 - sum(d == t and e for d, e in zip(dur, dead)) / y
    return S
def pooled(cells, stat, n_min=20):                            # {(level, cell): (dur, dead)} -> equal weight over levels, then cells
    by, silent = {}, [k for k, r in cells.items() if len(r[0]) < n_min]
    for (lv, c), r in cells.items():
        if (lv, c) not in silent: by.setdefault(lv, []).append(stat(r))
    return (sum(sum(v) / len(v) for v in by.values()) / len(by) if by else None), silent
def group_rules(group, read):                                 # group: every run to be compared; read(run, what) waits for that step
    out = dict(n_die=N_MIN / 5, state_grad='full', rung=1)
    r1 = [pooled(read(m, 'life@5%'), lambda r: km(*r, 9)) for m in group.with_categories]
    if any(p is not None and p <= .5 for p, _ in r1): out.update(n_die=N_MIN / 25, state_grad='sg'); group.restart(out)
    else:
        r2 = [read(m, 'log_through_over_direct@10%') for m in group.with_categories]            # nested equal weight inside
        if any(p is not None and p > log(10) for p in r2): out.update(state_grad='sg'); group.restart(out)
    bodies = group.with_body                                  # R3 last: it reads gradient shares, which `sg` changes
    fire = any([ladder_share(read(m, 'share@5%')) for m in bodies])
    if not fire: fire = any([ladder_walk(*read(m, 'walk@20%')) is True for m in bodies])
    if fire: out.update(rung=10); group.restart(out, only=bodies)
    group.registry.write(out, sha(out)); log.rules(group, r1, out)   # per level, per cell, per member: printed, read by nothing
    return out                                                # no loss, no cause_birth level, no operator row is read
```

**Training recipe:** each parent's (AdamW, lr from {3·10⁻⁴, 10⁻³} at the gate, cosine to 10 %, clip 1.0). **Baselines:** each parent's, run at the group's stored outcome.

**Phase-0b tests this file adds or changes:** `tc.ring_index`, `tc.paths_dense_tight`, `tc.exact_frame_probe`, `slot.conform.first_effect_paths` (every group has a path list or "no path"), `allo.paths_dense_tight` (N = 40) and `allo.ring_exit` (N = 600); `cat.no_nan` with its backward, `rules.km_exact` (hand-worked lists with censoring), `rules.pool_weights`, `group.same_rule_outcome`; `body.shape_contract`, `body.rest_grad_finite`, `ladder.two_reads`.

**Negative controls, written before any run (each must fail as stated):**

| Control | Must produce |
|---|---|
| ring popped one frame late | `tc.ring_index` and dense equality fail; EW6's list-against-list test passes |
| the arm's gate read at s + λ + 1 | `tc.exact_frame_probe` fails |
| **her draw row left unmasked in χ∘** | "undeclared path: h^{χ∘}" on the change-dense life; under EW6's table it passes |
| his mark timed from a view holding draw rows | "undeclared path" on the **mark-dense** life |
| the bound keyed by element only | a true landing on the sparse life judged against another draw's bound |
| a table write moved one frame late, on mark columns only | the mark-dense life fails and the change-dense life passes, so both are needed |
| σ also written into his half of a J-allo-a record | "undeclared path: his half" |
| a healthy synthetic bank read early | EW4's median fires; Ŝ(9) does not |
| a bank whose categories die in 6 frames at every level | R1 fires |
| an all-empty batch with the mask after the softmax only | non-finite gradient |
| `rest()` in the old form, at a random and at a zero cotangent; behind an outer mask | NaN each time |
| `rest()` under a stop-gradient | `body.rest_grad_finite` (ii) fails |
| a body whose gradients are replaced by noise | `ladder_walk` fires at n_w = 2,000 and returns `None` at 500 |

**What would refute the use of these rules on real training (predictions, held-out validation, never test):** (a) if R1 under the old and the new statistic agree in every run, censoring did not matter on Seamless and §2.1 only cost code; (b) if J-cat-b·n beats V-N-cat with `catbn.select_share` near zero, the gain is a need-scaled gain and not selection, and the sentence about selection is withdrawn; (c) if L-b compared at a split outcome gives the same ranking as at a shared one, §2.3 was not needed in that set.

## 8. Every objection from the EW critics against the three parents

**EW6 (acts line)**

| Objection | Repair | Where |
|---|---|---|
| CCEW1 S-2.1: no single dense life | change-dense and mark-dense lives; dense equality per group on the life where its gate is open | §1.4 |
| CCEW1 S-2.2: Lemma W (i) false | Lemma W′ (floor for all; order only without a waiting gate before an exact stage) | §1.2 |
| CCEW1 S-2.3: key rule may not end | waiting-only paths; "cut on this life"; each path uncut on at least one life | §1.4, §1.5 |
| CCEW1 S-2 (d): scope of the upper bound | tangent run only; the sentence printed | §1.2, §1.5 |
| CCEW1 EW6-m1: window adds waits to the wrong path | one maximum per life; 3.58 | §1.6 |
| CCEW1 EW6-m2: the C-ct floor loop is right | none needed; kept | — |
| CCEW2 EW6-T1: `NameError`, one draw's bound | keys (element, draw); the code executed on synthetic lives | §1.5 |
| CCEW2 EW6-T2: calendar count on a real-frame ring | one declared clock; the gate is the step's own expression; an absence case in the probe | §1.2, §1.4 |
| CCEW2 EW6-T3: longest window ≈ 122 | ≈ 104 typical (142 at most in private schedules); still < 1 GiB | §1.6 |
| CCEW2 EW6-T4; EW5-T5; CCEW3 obj. 3: J-allo-a's list and its own price line | the list; its own line | §1.3, §1.6 |
| CCEW3 obj. 1: birth at either pull | clause extended in both sentences | §1.7 |
| CCEW3 obj. 2: "the pull has no reach" | narrowed sentence | §1.7 |
| CCEW3 obj. 3: fallback label's place | beside both sentences and every set with acts | §1.7, §4.2 |

**EW4 (categories)**

| Objection | Repair | Where |
|---|---|---|
| CCEW1 (count): the joins' `sg` arms not displayed | displayed and counted, 819 and 727 | top |
| CCEW1 EW4-m1: P-Z3's constant may not exist | conditional on the pre-norm spread; share printed | §2.5 |
| CCEW1 EW4-m2: P-Z2 understated | linear-in-length bound; sum printed | §2.5 |
| CCEW1 EW4-m3: the need may be a pure gain | exact split; `catbn.select_share` | §2.5 |
| CCEW1 EW4-m4; CCEW2 EW4-T3: bar 0.1 below noise | 2·ρ_null, with the 1,900-step minimum | §3.3 |
| CCEW1 S-1 as it touches EW4 (`sm.Step`'s form) | EW2's file governs; EX1 restates the call; nothing decided here | §10 |
| CCEW2 EW4-T1: median of the dead | Kaplan–Meier; both counts printed | §2.1 |
| CCEW2 EW4-T2: all-empty backward | zeros before the softmax, mask after; `put_at` by `where` | §2.4 |
| CCEW2 EW4-T4: `perm` cannot be traced | bound in the calling function | §2.5 |
| CCEW2 EW4-T5: one κ̂ for two shares | split price beside the filed one | §2.5 |
| CCEW3 obj. 1: pooling by count | nested equal weight; silent cells named | §2.2 |
| CCEW3 obj. 2: a rule can break a lesion | one outcome per compared group | §2.3 |
| CCEW3 obj. 3: three wordings | one sentence | §2.5 |
| CCEW3 labels on J-cat-b·n and J-sm·cat | both printed | §2.5 |

**EW5 (need family)**

| Objection | Repair | Where |
|---|---|---|
| CCEW2 EW5-T1: `composed` does not broadcast | shape contract, assertion, test, call table | §3.1 |
| CCEW2 EW5-T2: the 5 % check cannot fire | two functions | §3.3 |
| CCEW2 EW5-T3: short windows | not read below 1,900 steps | §3.3 |
| CCEW2 EW5-T4: 0/0 walk | "unread", excluded, listed | §3.3 |
| CCEW2 EW2-T1 (in EW5's module; no owner this round): NaN through `rest()` blocks J-sm-b | the balance returned as ι/(ι + ℓ); test and three negative controls | §3.2 |
| CCEW1 EW5-m1 to m5 | wording and floor corrected | §3.4 |
| CCEW1 EW1-m1: two ladder texts | one text, imported | §3.3 |
| CCEW3 obj. 1: the name "first wave" | label; column renamed | §4 |
| CCEW3 obj. 2: rows missing per set | the block; ϑ_N in S8 | §4.1, §4.2 |

## 9. Blocks not reprinted, by hash

sha-256 (first 12 digits) of each block from its opening to its closing `$$`, in the owner's file:

| Block | Owner | Hash |
|---|---|---|
| (2·E) | EW6 | `395084654120` |
| (3·E) | EW6 | `83429cba7d3b` |
| (2·E-p) | EW6 | `cce382d69414` |
| (fd) | EW6 | `4c11e0081f3b` |
| (1·ct-ag·h) | EW6 | `3f0afe4e644f` |
| (2·ct-a·h) | EW6 | `b076eca75a60` |
| (3·ct-ag) | EW6 | `a5447db4a6c1` |
| (1) | EW4 (main) | `d346485dfc8b` |
| (3) | EW4 (main) | `7553eb3fdc19` |
| (1·sg) | EV4 (`sg`) | `1aed7ad3e82e` |
| (2·sg) | EV4 (`sg`) | `ffefdcf858f9` |
| (1·n) | EW5 | `5279de67dfb8` |
| (2) | EW5 | `89e0ffbee69e` |
| (3·n) | EW5 | `34a0f757a06f` |
| (1·rp-𝒮) | EW5 | `e8068fc31197` |
| (2·rp) | EW5 | `99cd2a19e71e` |
| (3·rp-n) | EW5 | `0914e8149751` |

## 10. The interface needed from v10.9

EX1's file landed while this one was being written. I read its §1 items 3 to 22, §3.5, §4.1, §6.2 and §B.2a–B.4, and not the rest. Its eight attachment points and what this file files at each:

| EX1's point | Object filed here | Where |
|---|---|---|
| **X-1** coverage guard | `Family.first_effect_paths`; `guard.gated_bound` with `window` and `check`; eight lives; key rule; tangent scope | §1.2–§1.5 |
| **X-2** J-allo-a's list | §1.3's second table; 601 | §1.3 |
| **X-3** category rules, ranks 1–3 | `group_rules`, `pooled`, `km` | §2.1–§2.3, §7 |
| **X-4** all-empty backward | `cat.place`; `cat.no_nan` under `num.nan_scan` | §2.4 |
| **X-5** `body.shape_contract` | the contract and call table | §3.1 |
| **X-6** split ladder | `ladder_share`, `ladder_walk`, `rho_null` | §3.3 |
| **X-7** row block | §4.1, §4.2 | §4 |
| **X-8** displays and counts | J-cat-b·n and the two joins' `sg` arms: 793, 819, 727 (and J-cat-b's own arm, 730) | top |
| **BL-12**, a requirement of its §4.1 | `BodyLaw.rest()`; `body.rest_grad_finite` | §3.2 |

**Names that differ, and which text governs** (EX1 §4.1: this file governs on X-1 to X-8):
- `harness.ladder.rule` pointed at `ladder_rule`; it now points at the pair `ladder_share`, `ladder_walk`. `ladder_rule` becomes a raising alias.
- EX1's X-3 calls the compared group "one pooling key". Here the group shares one **outcome**. The statistic is pooled within each member and never across members, because a churning join would be averaged away by a healthy main.
- EX1 item 4 accepts a sham index from a registered row field; §2.5's local binding also passes it.
- EX1 prints coverage at 3.74 until measured; §1.6's 3.58 replaces the central figure, and both are planning figures.
- EX1's driver makes its records before it calls the guard; it must call `window` first (§1.5).

What the host must supply, item by item:

| # | Item |
|---|---|
| 1 | `Family.first_effect_paths(form, group)`, `Family.element_groups(form)`, `Family.draw_gate`, `Family.dense_life(group)`; replaces `Family.gate_events` |
| 2 | `guard.gated_bound`'s module as §1.5: `window` before the runs, `check` after them on tangent records keyed (element group, draw) |
| 3 | Eight lives as §1.4, with `life.calendar`, `life.gates` built from the step's own expressions, and the mark-dense rate offset as a test-only argument that raises outside phase 0b |
| 4 | `ring_push` returning row t + 1 − δ at frame t, with `tc.ring_index` first in the order |
| 5 | The class lattice's `realised` source kept apart from the draw source, open-loop against closed-loop lives |
| 6 | A constructor argument for J-allo-a's ring length (600 in every training and live run; 40 in the guard) |
| 7 | A compared-group registry: members, barrier at 5 %, 10 % and 20 % of the gate, group restart, outcome hash, `group.same_rule_outcome` |
| 8 | A lifetime log per category: birth, last real frame, dead / censored / cleared on absence, `cause_birth` level, (pull, floor) cell |
| 9 | `put_at` by `where`; `cat.place`; `cat.no_nan` with backward |
| 10 | `ladder_share`, `ladder_walk`, `rho_null` and `rest()` (BL-12, §3.2) from engine/body/law.py; `ladder.body_alive` calls them; the walk statistic is declared by the family; no 0.1 anywhere |
| 11 | The shape contract at every `composed` call; `W.own_time` returns [B, L, 8] and the caller expands |
| 12 | The `need.derange` lint follows assignments inside the function |
| 13 | §4's block printed with every set; "not stated" kept where printed |
| 14 | §1.7's sentences and §2.5's labels at their places; `rows.one_stance_per_stream` passes on parts that only fade by construction |
| 15 | B.2: coverage 3.58 (2.99–5.06) and J-allo-a's ≈ 1.2 (0.6–2.4), both beside |
| 16 | J-sm·cat's slow part called as [P-EW2]'s module states it; this file prescribes no form |

If item 1 or 2 is not hosted, §1.7's fallback label stands. If item 7 is not hosted, every lesion of the categories prints "rule outcomes may differ".

## 11. Settings rows: the [P-EX2] column (placement facts; no switch decided; no level labelled as chosen)

No row, level or site is added. Each cell of [P-EW4], [P-EW5] and [P-EW6] holds, except for the text below.

| Row | [P-EX2] |
|---|---|
| No-place list (`hostile.binds`, `bond.any`, `detach`, `letgo.operator`, L25, L27, `protest.valued`, `disclose.valued`, guests' templates) | no place, as the parents. "A category's death is not `detach`", kept |
| `seek.forecast`; L27's handle note | "on" n.r.; both sentences carry §1.7's clause. The bound, its paths and its prints are read by nothing in the engine. `catbn.select_share` is a print on what she expects and not an estimate of her effect on him |
| `cause_birth`; erasing or overlaying; `write_depth` | as [P-EW4]: three levels at ⅓, scored side by side, none chosen. R1–R3 weight them equally and set none. `write_depth` as the parents (n.r. or no place) |
| `omission.stings` | as the parents: his timed mark is a row on the acts line, n.s. on J-ct-ag·h and the categories, n.r. / n.s. / n.s. on A / B / C. The mark-dense life is a test schedule and says nothing about a level |
| (pull, floor); the prior pull; any permanence floor | as the parents; the contrast's narrowed sentence; J-sm·cat draws all four cells |
| `own.time` | as the parents; the one sentence of §2.5; the stance is one per stream |
| `ache.ages` | as the parents: a placement fact on J-cat-b, J-cat-b·n and C; no place elsewhere. "How long the lack has lasted is not read" |
| ϑ_N | site only in A with acts; its levels drawn, scored per level, never pooled, none chosen. At ϑ_N = 1 the path through g is cut, a fact of the form |
| `mourn.drains`, `drain_scope`, `partner_maps` | as the parents; a drain is not a first effect and is outside the guard |
| Singular evening; `keep_singular`; keep criterion | as the parents; keep flags enter the gates as realised on the control run |
| K4, its readings, K4b; K9/Q36; `send_snippets`; habit exponents | as the parents; k4^• is part of ν and so of a gate |
| `attn.feeds`; Principle 3; D171 | as the parents |
| `protest.valued`, `disclose.valued` | no place; no loss or rule reads an expression as worth anything |
| Engineering, never a row and never by loss | the lives, β₀, N = 40, the 20-birth minimum, Ŝ(9) ≤ ½, 10×, 10⁻², 2·ρ_null, 1,900, s₀ |

## 12. Comparison with existing operations

The displays are the parents', so their comparisons hold and nothing new in expressivity is claimed. In one line each:

| Against | What the three lines hold that it does not |
|---|---|
| Attention | the acts line keeps a matched negative control (ghost rows) inside its state; the categories write lived groups instead of keeping every token; in J-cat-b·n and A the need tilts a read and is exactly silent when met |
| S4, Mamba | their state is input-driven and never opens or clears a slot on evidence, nor holds a part whose contrast is centred under "my act does not move him" for every parameter value |
| Linear attention, fast weights | the count table is one, with a control row; without that row its her → him entries mix her effect with what would have followed anyway |
| LSTM, GRU | gates act on unnamed units; none is a satiable level whose shortfall reads but never writes |
| NTM, DNC | content addressing without birth on evidence, and without separable writes for counterfactual draws |
| Kalman-type fast weights | certainty by precision; no birth, no counterfactual row |

For the harness part, the nearest existing objects are these.
- **Timed event graphs in max-plus algebra:** a waiting stage is a max-plus delay with a time-varying gate, which is why the floor and order statements hold. An exact stage is not max-plus: a token that is not taken expires. That is where Lemma W broke.
- **Taint tracking and leakage tests by masked gradients** ask whether a value can depend on a source. The guard also asks when, on a schedule where most gates are shut.
- **The product-limit estimator** (Kaplan and Meier, 1958) is used as it stands.

## 13. Ingredients and what was left out

| Ingredient | Source | Use |
|---|---|---|
| Typed, decayed counts with ghost rows; the bank | the acts line's lineage as EW6 §15 cites it (EQ6, ES4, ET4, EV6; X-files through it) | displays, unchanged |
| Categories as a growing mixture; clearing; EH2 | EV4, EH2, as EW4 §16 cites them | displays, unchanged |
| Body with two rates; satiable need; share field | ER1, ET2, EU2, EV5, as EW5 §14 cites them (X2 I25; X3 B7) | displays, unchanged |
| Slow learned flow | EV2, EW2 | J-sm·cat's z |
| Gated stage lists | EW6 §5, corrected | §1 |
| Censored survival | the product-limit estimator, a standard statistic; no X-file entry was looked up for it | §2.1 |
| Adam's walk on noise | EW5 Proposition W | §3.3 |

**Left out, with the reason:** a per-level n_die (it would let engineering differ along an operator row); a R1 that fires on the worst level (it would let one level set the constant of the others; printed instead); a single dense life with changes and marks alternating (dense equality would hold at half the frames only); forcing the mark by `hard.force` instead of a rate offset (the mark would no longer depend on the state, so a leak into its law would go unseen); a tighter `max_delay` (the owners' declaration binds, and one frame of slack costs almost nothing); bounds for forced runs (they need gates of a run that does not exist yet).

## 14. What could reach Claude

Nothing. No path, bound, survival curve, rule outcome, share, category, need or operator row in this file enters a prompt or produces text. A failed guard stops a training run and is read by the operator.

## 15. Left open (recorded; nothing decided)

1. Whether `ring_push` pops row t + 1 − δ or t − δ. The displays say the first; the code body is not filed. The test settles it.
2. J-iv-a's and J-ta″'s path lists.
3. g3's silent cells in §4.2, and whether v10.9's B.10 confirms v13's cells for the base.
4. Whether 20 births per cell are reached at 5 % of a gate. If not, R1 is "not read" more often, and its reading point is the owner's to move, by argument and before any run.
5. Whether one churning level should stop a run although the pooled rule does not fire. As filed it is printed and left to the operator.
6. Every price here is arithmetic; `perf.block_profile` replaces it.

**Read for this file:** the slot text, the round's brief, brief.md, the last section of problem-core-operation.md, the three EW critiques, EW4 and EW5 in full, EW6 in full except part of its §12 table. **Read in part:** report.md, EW1, EW2, EV6, EV5, EV1, EU1, ET2, ET4, EQ5, EQ6, EQ1, EP1, EO1, EN1, EG6 and EH1 (rows, displays or code cited above). EX1 as §10 says. **Not read:** EW3, EX3 to EX6, the data documentation and loader, the X-files themselves. No web source was consulted; the 1958 citation is from memory.

The coverage guard's yes/no logic was run on many random synthetic event schedules while drafting: a check of the harness's control flow, not of any design's dynamics, and not evidence (sentence added by the coordinator after CCEX3). No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
