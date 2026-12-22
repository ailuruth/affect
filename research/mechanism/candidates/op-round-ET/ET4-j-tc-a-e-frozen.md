# ET4: J-tc-a-e frozen (ES4's evidence bank on ES6's frozen acts line)

Designer ET4, round ET, 2026-12-22. Slot: row ET4 of op-round-ET/00-brief.md (deepens ES4 and ES6). Read: the brief; problem-core-operation.md (last section, the decision of 2026-12-21); brief.md at the repository root (there is no research/mechanism/brief.md); the top of report.md (summary, the open list with its round-ES context notes, Report 144); CCES1, CCES2 and CCES3 in full where they touch ES4, ES6 and the joins, and CCES2's v10.5 list (§1.2–1.4); ES4 and ES6 in full; ES1 (v10.4, harness v18) for the interface. training/data was not reopened: every shape used here is ES4's and ES6's, which CCES1 and CCES2 checked. **No data was opened.**

**Private files** in /tmp/claude-0/ET4/ (not evidence): len.py (CCEH1's script, copied unchanged from ES4's folder; it reproduces ES4's 180 / 430 / 512 and 370 / 339 to the token); the display blocks of this file (ET_*.blk); perm_alg.py (an exact enumeration over labellings: for any positive q on K + 1 members, the labelling average of (K + 1)q₀/Σq equals 1 to 7·10⁻¹⁶; algebra, not evidence).

## Count and length, first

**Counting convention.** CCEB1's rule as kept through CCEN1, R-N1 applied once, CCEO1's R-O1 to R-O6, counted with CCEH1's script over this file's display blocks, labels included. Terms that depend on state or input are displayed; parameter-only terms, schedule facts and operator-row events sit in the where-list. R is given on three footings as ES4 and ES6 count them (strong = weak + 20; R written = weak + 103). CCER1's R-R1 state-rule column is printed beside the count (context, not a test).

| Setting | (1) | (2) | (3) | Weak | Strong, R sym. | R written | State rules | Against (same footing) | **Longer or shorter** |
|---|---|---|---|---|---|---|---|---|---|
| **E: J-tc-a-e frozen** (main) | 180 | 457 | 519 | **1,156** | **1,176** | **1,259** | 5 (ξ̄, s, C, 𝓜, 𝓜⁰) | **ES4's E 1,122 / 1,142 / 1,225** | **longer, +34 (+3.0 % / +3.0 % / +2.8 %)** |
| | | | | | | | | CCES1's estimate for ES4-E on ES6's line (2), 1,129 / 1,149 / 1,232 | +27 (the drift-only twin 𝓜⁰ and the centred read) |
| | | | | | | | | ES6's J-tc-a 942 / 962 / 1,045 | +214 (+22.7 %) |
| **H: J-tc-a-h** (E with `tc.bank = off`) | 180 | 254 | 483 | **917** | **937** | **1,020** | 3 (ξ̄, s, C) | **ES6's J-tc-a 942 / 962 / 1,045** | **shorter, −25 (−2.7 % / −2.6 % / −2.4 %)** (the generic three-view form of (3)); CCES1 estimated 945–965 |
| **I: the bank, act-free** | 180 | 390 | 346 | **916** | **936** | **1,019** | 5 | **ES4's I 889 / 909 / 992** | **longer, +27 (+3.0 % / +3.0 % / +2.7 %)** |
| arm `bank_form = perm` in E (written and counted) | 180 | 549 (2·E-p) | 519 | 1,248 | 1,268 | 1,351 | 5 | E main | +92 (+8.0 %) |
| arm `bank_outcome = types_given_change` | — | E −28; I +6 (ES4's deltas, unchanged) | — | E 1,128; I 922 | E 1,148; I 942 | E 1,231; I 1,025 | 5 | the same setting at main | as ES4 |

**Against my two ES parents, in one sentence:** the frozen join E is **+34 tokens (+3.0 %)** on ES4's E; the acts line without the bank (H) is **−25 tokens (−2.7 %)** on ES6's frozen J-tc-a; Setting I is +27 (+3.0 %) on ES4's I. Every setting keeps three display lines, each one assignment (a tuple in (2), as ES4's).

**Where the length goes.**
- **E against ES4's E (+34):** ES6's K-mean ghost row in the traces (+7; ES6's own figure); the drift-only twin 𝓜⁰ as a third tuple component (+20); the centred read tanh((𝓜 − 𝓜⁰)/𝓜̄) (+7). The per-regime ghost law, the prior tie, the own-view rate (already ES4's), the ghost slot layout and every route sit in the where-list, the iterator or the registries (0 tokens).
- **H against ES6's J-tc-a (−25):** H takes the rate a^C and his mark's timing law from his own view, which needs a third mask in MLP_c's view set; ES4's generic three-view form of (3) costs less than ES6's two views written out in full, so the line is shorter while the state is the same.
- **I against ES4's I (+27):** 𝓜⁰ and the centred read, as in E.
- **E is the longest main setting in the record (1,259 written).** EN3's act head is about 155 tokens of it (ES6's measurement); the bank is about 200 of line (2) (CCES1-m5's print: (2·E) 457 − (2·H) 254 = 203).
- Nothing is hidden. Every function outside the lines is a stated primitive (softmax, softplus, σ, tanh, log-sum-exp, masked LayerNorm, MLPs with stated widths, the linear recurrence F_α, a ring buffer, EN3's G_k readout) or a parameter-only term in the where-list.

---

## The equations

**Line (1), shared by every setting** (ES4's (1·e), byte-identical; ES6's (1·tc-a) but for the label):

$$
\textbf{(1·e) change}\qquad \big(\varepsilon^r_t,\ \bar\xi^r_t,\ s^r_t\big)=\Big(\mathrm{pres}^r_t\,\mathbb 1\big[\|u^r_t\|^2\ge1\big],\ \bar\xi^r_{t-1}+\varepsilon^r_t\,(\xi^r_t-\bar\xi^r_{t-1}),\ (1-g_t)(1-\pi^r_t)(1-\varepsilon^r_t)(1-\varnothing^r_t)\,(s^r_{t-1}+\Delta)\Big),\quad u^r_t=\gamma\odot\big(\xi^r_t-\bar\xi^r_{t-1}\big),\quad \xi^r_t=E\big(x^r_{t-7\ldots t}\big),\quad \varnothing^r_t=o^r\,\mathrm{pres}^r_t\,(1-\varepsilon^r_t)\,\mathbb 1\big[S^{\chi r}_{t-1}(s^r_{t-1}+\Delta)\le\kappa^{\varnothing}\big]
$$

**Setting E: J-tc-a-e frozen (main)**

$$
\textbf{(2·E) contingency and evidence}\qquad \big(C_{t,\ell},\ \mathcal M_t,\ \mathcal M^{0}_t\big)=\Big(\bar C_{0,\ell}+a^{C}_{t,\ell}\,(C_{t-1,\ell}-\bar C_{0,\ell})+m_{t-1}\begin{bmatrix}b_{t-1,\ell}\\ \chi_{t-1,\ell}\end{bmatrix}\begin{bmatrix}e_{t-1}\\ x_{t-1}\end{bmatrix}^{\top},\ \ \log\!\big(\omega+\tilde a_t\,e^{\mathcal M_{t-1}}\big)+\nu_t\big(\theta_t\,o_t-\log\textstyle\sum_j\mathrm{sg}(c^{\bullet}_{t,j})\,e^{\theta_{t,\cdot j}}\big),\ \log\!\big(\omega+\tilde a_t\,e^{\mathcal M^{0}_{t-1}}\big)\Big),\quad \theta_t=\mathrm{diag}\big(s_t\odot P\,\mathrm{vec}(b^{\epsilon}_t-b^{\epsilon'}_t)\big)\,B,\quad o_t=\big[1-\varepsilon^{\bullet}_t;\ e^{\bullet}_{t,1:8}\big],\quad c^{\bullet}_t=\big[1-p^{\chi\bullet}_{t-1}(\Delta);\ p^{\chi\bullet}_{t-1}(\Delta)\,\pi^{\chi\bullet}_{t-1}\big],\quad e^{r}_t=\big[\,\varepsilon^r_t\,\mathrm{softmax}(W_p u^r_t);\ \varnothing^r_t\,\big],\quad b_{t,\ell}=F_{\alpha_\ell}\big([\,\hat e_t(\epsilon_t);\ \tfrac1K\textstyle\sum_{k}\hat e_t(\epsilon'_{t,k});\ e^{\bullet}_t\,]_{t-\delta}\big),\quad \hat e_t(\epsilon)=\big(\varepsilon^{\circ}_t\,\mathrm{softmax}(W_p u^{\circ}_t)\big)\big|_{x^{\circ}_t\to[\mathrm{sg}(\hat q_t);\,\mathrm{sg}(c^{z}_t(\epsilon));\,m^{\circ}_t]},\quad \big(a^{C}_t,\tilde a_t,s_t\big)=\big(e^{-\Delta t_t\,\mathrm{softplus}(W_r\check h)},\ e^{-\Delta t_t\,\mathrm{softplus}(W_{\tilde a}\check h)},\ 4\,\sigma(W_s\check h)\big),\ \check h=h^{\chi_\bullet}_{t-1}
$$

$$
\textbf{(3·E) law, read and act}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=\Big(L^r\big[\bar\xi^r_t+p^r_t(\tau)\,\hat m^r_t\big],\ B^r(\tau)\Big)\oplus D_\theta\Big(\mathrm{VIB}\big(\Pi[\,h^r_t;\ [r{=}\bullet]\tanh\big((\mathcal M_t-\mathcal M^{0}_t)/\bar{\mathcal M}\big);\ \bar\xi_t;\ \log S^r_t(s^r_t);\ \log S^r_t(s^r_t+\tau);\ \mathbf 1_r\,]\big),\ \kappa_t,\ \varphi(\tau)\Big),\quad p^r_t(\tau)=1-\frac{S^r_t(s^r_t+\tau)}{S^r_t(s^r_t)},\quad S^r_t(s)=e^{-\beta^r_t s}\textstyle\sum_k w^r_{t,k}\,\bar\Phi\Big(\frac{\log s-m^r_{t,k}}{\varsigma^r_{t,k}}\Big),\quad \big(\beta,w,m,\varsigma,\hat m,\pi\big)^r_t=\mathrm{MLP}_\ell(h^r_t),\quad (S,p,\pi)^{\chi r}_t=(S,p,\pi)^r_t\big|_{h^r_t\to h^{\chi_r}_t},\quad h^{\circ}_t=h^{\chi_\circ}_t,\ h^{\bullet}_t=h^{\mathbf 1}_t,\quad h^{\chi'}_t=\mathrm{MLP}_c\Big(\mathrm{mLN}_{\chi'}\big(\big[\chi'\odot\log(C_{t,\ell}+\bar\gamma);\ \Lambda_{t,\ell}^{\top}(\chi'^{s}\odot b_{t+1,\ell})\big]_{\ell}\big)\Big),\ \chi'\in\{\mathbf 1,\chi_\circ,\chi_\bullet\},\quad \Lambda_{t,\ell}=\textstyle\sum_{q}\omega_{\ell,q}\log\big(C^{q}_{t,\ell}+\bar\gamma^{q}\big),\quad \big(\hat q,\hat z^{\rm act},\hat s\big)_t=\mathrm{MLP}_g\big(\mathrm{LN}[\mathrm{sg}(\mathrm{VIB}(\Pi[\cdot])|_{r=\circ,\,\tau=0,\,t-1});\,\mathrm{Conv}_g(x^{\circ}_{t-8:t-1});\,\kappa^{\circ}_t]\big),\quad c^{z}_t(\epsilon)=\hat z^{\rm act}_t+e^{\hat s_t/2}\odot\epsilon,\quad a_t=\textstyle\sum_k\hat q_{t,k}G_k\big(c^{z}_t(\epsilon_t)\big),\quad \epsilon_t\overset{\rm train}{=}\operatorname{clip}\big(\mathrm{sg}\big((z^{R}_t-\hat z^{\rm act}_t)\oslash e^{\hat s_t/2}\big),\,\pm\epsilon_{\max}\big)
$$

**Setting H: J-tc-a-h** (E at `tc.bank = off`; ES6's frozen J-tc-a with ES4's own-view rate and his mark timed from his own view)

$$
\textbf{(2·H) contingency}\qquad C_{t,\ell}=\bar C_{0,\ell}+a^{C}_{t,\ell}\,(C_{t-1,\ell}-\bar C_{0,\ell})+m_{t-1}\begin{bmatrix}b_{t-1,\ell}\\ \chi_{t-1,\ell}\end{bmatrix}\begin{bmatrix}e_{t-1}\\ x_{t-1}\end{bmatrix}^{\top},\quad e^{r}_t=\big[\,\varepsilon^r_t\,\mathrm{softmax}(W_p u^r_t);\ \varnothing^r_t\,\big],\quad b_{t,\ell}=F_{\alpha_\ell}\big([\,\hat e_t(\epsilon_t);\ \tfrac1K\textstyle\sum_{k}\hat e_t(\epsilon'_{t,k});\ e^{\bullet}_t\,]_{t-\delta}\big),\quad \hat e_t(\epsilon)=\big(\varepsilon^{\circ}_t\,\mathrm{softmax}(W_p u^{\circ}_t)\big)\big|_{x^{\circ}_t\to[\mathrm{sg}(\hat q_t);\,\mathrm{sg}(c^{z}_t(\epsilon));\,m^{\circ}_t]},\quad a^{C}_{t}=e^{-\Delta t_t\,\mathrm{softplus}(W_r h^{\chi_\bullet}_{t-1})}
$$

$$
\textbf{(3·H) law, read and act}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=\Big(L^r\big[\bar\xi^r_t+p^r_t(\tau)\,\hat m^r_t\big],\ B^r(\tau)\Big)\oplus D_\theta\Big(\mathrm{VIB}\big(\Pi[\,h^r_t;\ \bar\xi_t;\ \log S^r_t(s^r_t);\ \log S^r_t(s^r_t+\tau);\ \mathbf 1_r\,]\big),\ \kappa_t,\ \varphi(\tau)\Big),\quad p^r_t(\tau)=1-\frac{S^r_t(s^r_t+\tau)}{S^r_t(s^r_t)},\quad S^r_t(s)=e^{-\beta^r_t s}\textstyle\sum_k w^r_{t,k}\,\bar\Phi\Big(\frac{\log s-m^r_{t,k}}{\varsigma^r_{t,k}}\Big),\quad \big(\beta,w,m,\varsigma,\hat m\big)^r_t=\mathrm{MLP}_\ell(h^r_t),\quad S^{\chi r}_t=S^r_t\big|_{h^r_t\to h^{\chi_r}_t},\quad h^{\circ}_t=h^{\chi_\circ}_t,\ h^{\bullet}_t=h^{\mathbf 1}_t,\quad h^{\chi'}_t=\mathrm{MLP}_c\Big(\mathrm{mLN}_{\chi'}\big(\big[\chi'\odot\log(C_{t,\ell}+\bar\gamma);\ \Lambda_{t,\ell}^{\top}(\chi'^{s}\odot b_{t+1,\ell})\big]_{\ell}\big)\Big),\ \chi'\in\{\mathbf 1,\chi_\circ,\chi_\bullet\},\quad \Lambda_{t,\ell}=\textstyle\sum_{q}\omega_{\ell,q}\log\big(C^{q}_{t,\ell}+\bar\gamma^{q}\big),\quad \big(\hat q,\hat z^{\rm act},\hat s\big)_t=\mathrm{MLP}_g\big(\mathrm{LN}[\mathrm{sg}(\mathrm{VIB}(\Pi[\cdot])|_{r=\circ,\,\tau=0,\,t-1});\,\mathrm{Conv}_g(x^{\circ}_{t-8:t-1});\,\kappa^{\circ}_t]\big),\quad c^{z}_t(\epsilon)=\hat z^{\rm act}_t+e^{\hat s_t/2}\odot\epsilon,\quad a_t=\textstyle\sum_k\hat q_{t,k}G_k\big(c^{z}_t(\epsilon_t)\big),\quad \epsilon_t\overset{\rm train}{=}\operatorname{clip}\big(\mathrm{sg}\big((z^{R}_t-\hat z^{\rm act}_t)\oslash e^{\hat s_t/2}\big),\,\pm\epsilon_{\max}\big)
$$

**Setting I: the bank, act-free** (ES4's I with the drift-only twin and the centred read)

$$
\textbf{(2·I) contingency and evidence}\qquad \big(C_{t,\ell},\ \mathcal M_t,\ \mathcal M^{0}_t\big)=\Big(\bar C_{0,\ell}+a^{C}_{t,\ell}\,(C_{t-1,\ell}-\bar C_{0,\ell})+m_{t-1}\begin{bmatrix}b_{t-1,\ell}\\ \chi_{t-1,\ell}\end{bmatrix}\begin{bmatrix}e_{t-1}\\ x_{t-1}\end{bmatrix}^{\top},\ \ \log\!\big(\omega+\tilde a_t\,e^{\mathcal M_{t-1}}\big)+\nu_t\big(\theta_t\,o_t-\log\textstyle\sum_j\mathrm{sg}(c^{\bullet}_{t,j})\,e^{\theta_{t,\cdot j}}\big),\ \log\!\big(\omega+\tilde a_t\,e^{\mathcal M^{0}_{t-1}}\big)\Big),\quad \theta_t=\mathrm{diag}\big(s_t\odot P\,\mathrm{vec}(b^{e^\circ}_t-b^{c^\circ}_t)\big)\,B,\quad o_t=\big[1-\varepsilon^{\bullet}_t;\ e^{\bullet}_{t,1:8}\big],\quad c^{r}_t=\big[1-p^{\chi r}_{t-1}(\Delta);\ p^{\chi r}_{t-1}(\Delta)\,\pi^{\chi r}_{t-1}\big],\quad e^{r}_t=\big[\,\varepsilon^r_t\,\mathrm{softmax}(W_p u^r_t);\ \varnothing^r_t\,\big],\quad b_{t,\ell}=F_{\alpha_\ell}\big([\,e^{\circ};\ c^{\circ}_{1:8};\ e^{\bullet}\,]_{t-\delta}\big),\quad \big(a^{C}_t,\tilde a_t,s_t\big)=\big(e^{-\Delta t_t\,\mathrm{softplus}(W_r\check h)},\ e^{-\Delta t_t\,\mathrm{softplus}(W_{\tilde a}\check h)},\ 4\,\sigma(W_s\check h)\big),\ \check h=h^{\chi_\bullet}_{t-1}
$$

$$
\textbf{(3·I) law, null and read}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=\Big(L^r\big[\bar\xi^r_t+p^r_t(\tau)\,\hat m^r_t\big],\ B^r(\tau)\Big)\oplus D_\theta\Big(\mathrm{VIB}\big(\Pi[\,h_t;\ \tanh\big((\mathcal M_t-\mathcal M^{0}_t)/\bar{\mathcal M}\big);\ \bar\xi_t;\ \log S^r_t(s^r_t);\ \log S^r_t(s^r_t+\tau);\ \mathbf 1_r\,]\big),\ \kappa_t,\ \varphi(\tau)\Big),\quad p^r_t(\tau)=1-\frac{S^r_t(s^r_t+\tau)}{S^r_t(s^r_t)},\quad S^r_t(s)=e^{-\beta^r_t s}\textstyle\sum_k w^r_{t,k}\,\bar\Phi\Big(\frac{\log s-m^r_{t,k}}{\varsigma^r_{t,k}}\Big),\quad \big(\beta,w,m,\varsigma,\pi\big)^r_t=\mathrm{MLP}_\ell\big(h_t\big),\quad (S,p,\pi)^{\chi r}_t=(S,p,\pi)^r_t\big|_{h_t\to h^{\chi_r}_t},\quad h^{\chi'}_t=\mathrm{MLP}_c\Big(\mathrm{mLN}_{\chi'}\big(\big[\chi'\odot\log(C_{t,\ell}+\bar\gamma);\ \Lambda_{t,\ell}^{\top}(\chi'^{s}\odot b_{t+1,\ell})\big]_{\ell}\big)\Big),\ \chi'\in\{\mathbf 1,\chi_\bullet\},\ h_t=h^{\mathbf 1}_t,\ \chi_\circ=\mathbf 1,\quad \Lambda_{t,\ell}=\textstyle\sum_{q}\omega_{\ell,q}\log\big(C^{q}_{t,\ell}+\bar\gamma^{q}\big)
$$

**Arm `bank_form = perm` in E: the newest-set permutation form** (written and counted; replaces (2·E); (1·e) and (3·E) unchanged)

$$
\textbf{(2·E-p) contingency and evidence, permutation arm}\qquad \big(C_{t,\ell},\ \mathcal M_t,\ \mathcal M^{0}_t\big)=\Big(\bar C_{0,\ell}+a^{C}_{t,\ell}\,(C_{t-1,\ell}-\bar C_{0,\ell})+m_{t-1}\begin{bmatrix}b_{t-1,\ell}\\ \chi_{t-1,\ell}\end{bmatrix}\begin{bmatrix}e_{t-1}\\ x_{t-1}\end{bmatrix}^{\top},\ \ \log\!\big(\omega+\tilde a_t\,e^{\mathcal M_{t-1}}\big)+\nu_t\log\frac{(K+1)\,q_t(o_t\mid0)}{\sum_{k=0}^{K}q_t(o_t\mid k)},\ \log\!\big(\omega+\tilde a_t\,e^{\mathcal M^{0}_{t-1}}\big)\Big),\quad q_t(\cdot\mid k)=\mathrm{softmax}\big(\log\mathrm{sg}(c^{\bullet}_t)+\mathrm{diag}\big(s_t\odot P\,\mathrm{vec}[X^{k}_{t-\lambda}-\bar X_{t-\lambda}]_{\lambda\in\Lambda}\big)B\big),\quad X^{k}_{s}=\hat e_{s}(\epsilon^{(k)}_{s}),\ \epsilon^{(0)}=\epsilon,\ \epsilon^{(k)}=\epsilon'_{k},\ \bar X_s=\tfrac{1}{K+1}\textstyle\sum_{k}X^{k}_s,\quad o_t=\big[1-\varepsilon^{\bullet}_t;\ e^{\bullet}_{t,1:8}\big],\quad c^{\bullet}_t=\big[1-p^{\chi\bullet}_{t-1}(\Delta);\ p^{\chi\bullet}_{t-1}(\Delta)\,\pi^{\chi\bullet}_{t-1}\big],\quad e^{r}_t=\big[\,\varepsilon^r_t\,\mathrm{softmax}(W_p u^r_t);\ \varnothing^r_t\,\big],\quad b_{t,\ell}=F_{\alpha_\ell}\big([\,\hat e_t(\epsilon_t);\ \tfrac1K\textstyle\sum_{k}\hat e_t(\epsilon'_{t,k});\ e^{\bullet}_t\,]_{t-\delta}\big),\quad \hat e_t(\epsilon)=\big(\varepsilon^{\circ}_t\,\mathrm{softmax}(W_p u^{\circ}_t)\big)\big|_{x^{\circ}_t\to[\mathrm{sg}(\hat q_t);\,\mathrm{sg}(c^{z}_t(\epsilon));\,m^{\circ}_t]},\quad \big(a^{C}_t,\tilde a_t,s_t\big)=\big(e^{-\Delta t_t\,\mathrm{softplus}(W_r\check h)},\ e^{-\Delta t_t\,\mathrm{softplus}(W_{\tilde a}\check h)},\ 4\,\sigma(W_s\check h)\big),\ \check h=h^{\chi_\bullet}_{t-1}
$$

**Order at each step** (ES4's order, unchanged but for 𝓜⁰):
1. On a gap frame, v10.5's gap sub-step first (ES6's absence-row reference: no write, no bet, ν = 0, Δt = κ_u(Δ), ω added once to **both** 𝓜 and 𝓜⁰, ring and traces frozen, the keep tracker advanced on the sub-step's aux); then the frame step, with **her draw for that frame re-formed after the sub-step**.
2. Line (1) on both seats; her mark timed by S^{χ∘}, his by S^{χ•}.
3. Line (2): the bank's increment at frame t from what was held before t (h^{χ•}_{t−1}, the traces through t − δ, his own-view law held before t); 𝓜⁰ by the same recursion with every stake zero; then the table's decay and the write of moment t − 0.1 with its own keep flag.
4. The ring takes frame t's source rows (and, in the perm arm, the K + 1 member rows); the traces advance.
5. Line (3): the three views in one stacked MLP_c call, the laws, the read; in E the act head's draw for t + 1 is formed after the step.

### Where-list (ES4's and ES6's where-lists hold unless amended; ▲ marks a change in this file)

**Shared**
- r ∈ {∘ her, • him}. x^r_t = [R(y^r_t, m^r_t); m^r_t] is EQ6's (1s). E, γ, W_p, Δ, g_t, π^r_t, F_α, δ (`qc.dead_time`, phase 0a), C̄₀, γ̄, γ̄^q, ω_{ℓ,q}, κ^∅, o^r, L^r, B^r, ⊕, φ(τ) are EQ6's.
- ▲ **Indices.** K is the number of ghosts (`ghost_k`) and nothing else. His outcome has 9 cells (no change, or his change of type 1…8): the display writes 1:8 where ES4 wrote 1:K (same tokens), so the two K's of ES4 and ES6 no longer clash.
- **Three masks, one MLP_c** (2,240 → 256 → 128; masked LayerNorm; one weight set), ES4's: 𝟏 (every entry), χ∘ (her view: zeroes every 𝓗 entry of log C at every quantity and lag, and the draw and ghost rows of the traces), χ• (his own view: keeps only his source rows × his target columns, his exposure row and column, his rows of the traces; 440 of 2,240 inputs). One stacked call on n_v·B rows with per-row mLN masks (E, H: 3B; I: 2B).
- (S, p, π)^{χr}: hers from h^{χ∘}, **his from h^{χ•}** (his null law, and the timing law of his mark). His read law (for his targets) stays on h = h^𝟏.

**Line (2): the table** (E, H: 27 × 20 per lag, 2,160 fp64; I: 28 × 20 per lag, 2,240 fp64)
- E, H: source rows [ê(ε); (1/K)Σ_k ê(ε′_k); e•]: her draw, the mean of K ghosts, his changes and mark. I: [e°; c°_{1:8}; e•].
- ε_t: v10.5's `ActDraw.eps` (EN3's implied, clipped draw in training; one truncated-normal draw per frame live; no draw on a gap frame, `valid = 0`).
- ▲ **The ghosts (ES6's law per regime; CCES2 O-2's tensor):** ε′_{t,1…K} = `inp.ghost[..., 0:K, :]`, counter-keyed (seed, stream, interaction, frame, slot), **clip(𝒩(0, I₃₂), ±ε_max) in training, 𝒩(0, I₃₂) truncated at ±ε_max live**, never rendered, reaching only the ghost rows (and, in the perm arm, the ring's member rows). **Slot 0 is the one exchangeable copy** (display index k = 1): it is always among the K averaged ghosts, and it is the ghost every law-exchangeability form reads at K = 1. Slot K is the ghost bank's extra ghost ε″ (evaluation); slot K + 1 is `tc.draw_as_ghost`'s fresh key (evaluation). So `inp.ghost` is [B, L, K + 2, 32] (CCES2 asked K_g = max(K, 2) + 1; one more slot is needed because the ghost bank's ghost must be outside the mean the draw is bet against, and the lesion key must be outside both).
- ▲ **The prior tie** (`tc.c0_tie = on`; ES6 §3.3; CCES3's carry): C̄₀'s ghost rows ≡ its draw rows, every quantity and lag (1,520 distinct entries of 2,160). Main in E and H; the untied form exists only as `nest.es4_E` and `nest.er6_tca`.
- ▲ **The rate** a^C reads his own view ȟ = h^{χ•}_{t−1} (ES4's `rate_view = his`, now main in H too). **It is one scalar per lag and stream, as EQ6 files it.** If a per-entry rate is ever configured, its ghost rows are gathered from its draw rows (the rate's analogue of the tie); otherwise Proposition C (§1.4) fails at pull on.
- m_{t−1} = ς(h^{χ∘}_{t−2}) · n_{t−1} · (1 − g); m reaches the table only.
- G_k, MLP_g, Conv_g, κ°, VIB, Π, ε_max are EN3's and EQ6's. **ε_max is EN3's single constant in both regimes** (ET6 states its value; nothing here depends on the number except the size of printed biases).

**Line (2): the bank** (E, I; ES4's unless marked)
- 𝓜_t ∈ ℝ^64 fp64; bettor i = (her type k, trace constant ℓ, forgetting scale κ ∈ {fast, slow}).
- θ_t: E: diag(s_t ⊙ P vec(b^ε_t − b^{ε′}_t)) B, **the draw trace minus the K-mean ghost trace** (CCES1-m4: Proposition G holds with the mean; §1.2); I: b^{e°} − b^{c°}. P ∈ {0,1}^{64×32} the fixed index map; B = tanh(B̃) ∈ (−1, 1)^{64×9}; s_t = 4σ(W_s ȟ) ∈ (0, 4)^{64}; |θ| < 4, |g| < 8 nats per frame.
- c•_t: his own-view no-change and typed change mass at his age s•_{t−1}, held before t; under sg.
- ν_t = pres•_{t−1} · (1 − g_t) · k4•_t: predictable presence, no gap, his whole-seat `k4_write` factor.
- ω_i = ω_max σ(w_{ω,i}), **ω_max = 19/36,000** (ES4's engineering constant, fixed before any run).
- ã_t = e^{−Δt_t softplus(W_ã ȟ)}; the permanence floor's r_min bounds the rate where its row asks for one.
- ▲ **𝓜⁰_t, the drift-only twin** (CCES1-m1): the same recursion with every stake zero, 64 fp64. It depends only on ω, the clock and his own view's forgetting; it reads nothing of her and nothing of his outcomes. At B = 0, 𝓜 ≡ 𝓜⁰ bit for bit (`et4.m0_twin`). Born at 0, drained to 0, with 𝓜.
- Births and drains: 𝓜 = 𝓜⁰ = 0 at birth; a drain sets both to 0 whatever the pull; the bank has no population point.
- Gradient routing (a training fact): L_grow reaches B̃ and W_s only; s and ã read ȟ under sg; c• under sg. The decoder's gradient reaches B̃, W_s, W_ã and w_ω through the read and nothing upstream.

**Line (2): the perm arm only**
- Λ = {δ, δ + 3, δ + 10, δ + 30} frames (four lags, ≈ 0.1 to 3 s after the dead time): an engineering constant fixed here, never by loss. The bettor index (k, ℓ, κ) becomes (k, λ, κ): the vec[·]_{λ∈Λ} block replaces the 4 trace constants, so P, B and s are reused at their shapes.
- X^k_s, k = 0…K: the change rows that her draw (k = 0) and each ghost (k ≥ 1) would have made at frame s, from her state before s. **The ring holds these K + 1 member rows for max Λ + 1 frames** ([B, ≤ 34, K + 1, 8] fp32; a ring is a stated primitive). Each bettor reads only the set at its own lag.
- **Measurability clause (CCES1-m3, made structural):** q_t reads his own view (c•, s), the fixed parameters P, B, and the members of one set, as an unordered set apart from the index it scores. It reads nothing of her after frame t − λ. §2 proves the arm exact under this clause.

**Line (3)**
- ▲ **The centred bounded read**: Π reads tanh((𝓜 − 𝓜⁰)/𝓜̄), 𝓜̄ = 10 nats (engineering; the saturation rule of §3.3 may move it to 30 once, by a measured share, never by loss). In E only **his** targets read it ([r = •]); her targets, her code, her law, her marks and the act head never do. In I both targets read it (no act exists).
- E, H: her targets read h^{χ∘}, his read h. The act head is EN3's on sg(VIB(Π[·])) at r = ∘, τ = 0, t − 1: Π at r = ∘ has no bank input.

---

## In words

- **What she holds.** A decayed table, per lag, of whose changes were followed by whose, beside how often each could have been seen; a clock per person; and in E and I a bank of 64 running bets on what he does next, staked against his own forecast of himself (the forecast formed from his own record only).
- **Her source rows (E, H).** Each frame her act head draws a command; the change it would make is her source row. Beside it sits the mean change that K other draws from the same head would have made. Those are never rendered: they are ghosts. Live, her draw can reach him and the ghosts cannot.
- **The bank (E).** It bets on the difference between her draw's trace and the ghosts' trace. Live, whatever his forecast of himself is, right or wrong, the bank cannot grow on average at fixed times unless some draw of hers moves him by some path (Proposition G′, §1).
- **What is new in this file.** (i) The bank and the table now carry ES6's three repairs: the ghost's law per regime, the prior tie, the K-mean. (ii) The table forgets at a rate read from his own record, and his non-arrival is timed from his own record, so the table's draw-against-ghost counts are centred at every (pull, floor) cell, not only at pull off (Proposition C, §1.4). (iii) A twin of the bank with no stakes, so the read shows evidence rather than the restart mass's lived-time clock. (iv) A permutation form of the bank, written as an arm: live, it is valid at any time, with no model of him needed (§2).
- **What reads the bank.** In E only her model of him (his targets, through h). Her code, her act head, her law, her marks, the table's rate, gain and keep flag never see it.
- Nothing in any setting names a partner, a situation, a behaviour or a feeling.

---

## 1. The growth proposition, restated with ES6's tie and per-regime ghost law, and proved

### 1.1 Objects

- **F_{s−1}**: everything recorded through frame s − 1 (both seats' features and presence, her draw and ghost records, harness draws, the gap schedule, operator rows), parameters fixed. **F⁺_{s−1}** = F_{s−1} ∨ σ(her frame s), her own frame at s before her draw at s acts (her draw at s is rendered at s and re-enters her inputs at s + 1).
- **𝒢**: his whole record over the life (features, presence; hence his changes and their types, which line (1) forms from his features with shared parameters), the exogenous schedule (gaps, Δ, operator rows, drains) and the harness draws on his seat. Nothing of her draws, her ghosts or her lived frames is in 𝒢.
- **The regimes.** Live: ε_s is a fresh truncated-normal draw and the ghosts are i.i.d. with the same truncated law. Training: ε_s = clip(ε̃_s, ±ε_max), ε̃_s = (z^R_s − ẑ^act_s)/e^{ŝ_s/2} her recorded deviation, and the ghosts are i.i.d. clip(𝒩(0, I), ±ε_max) (ES6 §3.1).
- **The null H₀^d, as a total effect (CCES1-m2):** for every frame s, ε_s ⟂ 𝒢 | F⁺_{s−1}. It fails if a draw moves him by any path: directly, or through anything later that carries it (her re-entered frames, her later code, her later mean acts, her later draws' change maps). Her deterministic part may move him only through what does not carry her past draws.
- **Training-regime conditions** (the per-regime law makes these sufficient): (T1) ε̃_s | F⁺_{s−1} ~ 𝒩(0, I) (the head calibrated in law); (T2) ε̃_s ⟂ 𝒢 | F⁺_{s−1} (her recorded deviation carries no information about his record beyond the pre-draw past). T2 is H₀^d read on recorded data.

### 1.2 Statement

**Proposition G′ (non-positive growth, whatever his null; ES4's G with ES6's repairs).** In Setting E, for every value of every parameter, every `ghost_k` K ≥ 1, the tie on or off, every null law c• (calibrated or not), every bettor i and every frame t, in the scope of §1.3:
- **live, under H₀^d**, and **in training, under T1 and T2**:

  E[ν_t g_{t,i} | 𝒢] ≤ −½ ν_t E[θ_{t,i}ᵀ(diag c•_t − c•_t c•_tᵀ)θ_{t,i} | 𝒢] + O(E|θ|³) ≤ 0.

Consequences (ES4's, unchanged): at the pure corner (ω → 0, ã ≡ 1) the expected log-wealth at any 𝒢-measurable time is ≤ 0; every started term of the decayed sum has E[log V^{(s)}_t | 𝒢] ≤ log ω; the same for any fixed average of bettors and in the arm `types_given_change`.

**Corollary (live).** If a bettor's mean log-growth over the frames he is present, at times fixed in advance, is positive, H₀^d is false: some draw of hers moves him, by some path. **Corollary (training).** On Seamless a positive mean growth means T1 or T2 fails; `acts.implied_pit` prints T1's per-coordinate fit, so where the PIT is good the growth reads as predictive dependence of his record on her recorded deviations (T2 false), never as an effect.

### 1.3 Scope (printed beside every E result; ES4's G-1 to G-6 revised)

| # | Scope | Why | Outside it |
|---|---|---|---|
| S-1 | **Regime.** Live under H₀^d; training under T1 and T2 | step 1 needs the draw and every ghost to have one law given F⁺ | training without T1: the contrast is an innovation contrast with a Monte-Carlo compensator, not centred (ES6 §4's label); P1′ still holds with his own-view null calibrated |
| S-2 | **Keep rows off and the singular-evening level off** | h^{χ•} reads his block, whose writes are weighted by m, and m reads h^{χ∘} (her lived frames) | a residual printed per level by `es4.growth_null`; P1′ unaffected |
| S-3 | **`rate_view = his`** (main in E and H) | the table's rate then reads only his block | `rate_view = her`: G′ at pull off only |
| S-4 | **Every bank input from his own view:** c•, s, ã, his mark's timing; ν from his presence | steps 3–4 | ES3's compensator view or J-tc-a's S^χ for the null: G′ fails |
| S-5 | **Fixed times, not stopping times** | conditioning on F_{t−1} reveals which earlier member was rendered | the perm arm (§2) is valid at stopping times |
| S-6 | **The total effect of each draw** | H₀^d as worded in §1.1 | a positive growth says some draw moves him, never by which path, never anything about her act as a whole or about him beyond this engine |

**The G-5 label (CCES3 ruling 1), printed wherever O10-4 is shown to the operator as context:** "a bank read when it looks large is not evidence under Proposition G′; only values at times fixed in advance carry its meaning."

### 1.4 Proof of G′, and Proposition C (count level at every pull)

**Step 1 (draw and ghosts, one law).** Fix s and let Z_s be the F⁺_{s−1}-measurable arguments of ê (her window, q̂, ẑ, ŝ, her validity, ξ̄°). Live, ε_s is fresh and independent of F⁺_{s−1}; under H₀^d it is independent of 𝒢 given F⁺_{s−1}; each ghost ε′_{s,k} is independent of everything and has the live draw's law (the iterator's live law is the truncated normal). In training, under T1 the clipped draw clip(ε̃_s) has law clip(𝒩(0, I)) given F⁺_{s−1}, which is the training ghost's law (ES6's repair: a truncated ghost would not match the clipped draw's point masses); under T2 it is independent of 𝒢 given F⁺_{s−1}. Either way, given (F⁺_{s−1}, 𝒢), ε_s and each ε′_{s,k} have the same law. Hence for X_s = ê(Z_s, ε_s) − (1/K)Σ_k ê(Z_s, ε′_{s,k}),

E[X_s | F⁺_{s−1}, 𝒢] = E[ê(Z_s, ε)] − (1/K)Σ_k E[ê(Z_s, ε′_k)] = 0,

for **any K** (only equal conditional means are used; CCES1-m4). By the tower rule, E[X_s | 𝒢] = 0.

**Step 2 (the trace difference).** b^ε_t − b^{ε′}_t = Σ_{s ≤ t−δ} w_{t,s} X_s, with weights from the fixed filter constants, the dead time and the gap freezes (all in 𝒢). Her rendered draw re-entering her inputs makes Z_{s+1} depend on ε_s; each X_s is still centred given (F⁺_{s−1}, 𝒢). So E[b^ε_t − b^{ε′}_t | 𝒢] = 0.

**Step 3 (the bet).** In scope S-2 to S-4, s_t reads h^{χ•}_{t−1}, a function of his block of C, written with weight m (a schedule fact at keep and ς off), his changes and his mark; his mark is timed by S^{χ•}, again a function of his block. So h^{χ•}_{t−1}, s_t, c•_t, ν_t and o_t are 𝒢-measurable. B and P are parameters. θ_t is linear in the trace difference, so E[θ_t | 𝒢] = 0.

**Step 4 (Jensen on log-sum-exp).** E[g_t | 𝒢] = E[θ_t | 𝒢]·o_t − E[log Σ_j c•_{t,j}e^{θ_{t,j}} | 𝒢] ≤ 0 − log Σ_j c•_{t,j} = 0, by convexity with c• on the simplex; the second-order term is −½θᵀ(diag c − ccᵀ)θ. Multiplying by ν_t ∈ [0, 1] keeps the sign. **The tie plays no part in G′** (the bet reads traces, never C̄₀). ∎

**What K changes.** The variance of the trace difference falls from 2v to (1 + 1/K)v, so θ's second-order (negative) drift under H₀^d shrinks in magnitude, and power under an alternative rises. Nothing else changes.

**Proposition C (count-level centring at every (pull, floor) cell; J-tc-a-h; CCES1's join).** In Settings E and H, with the tie on, the rate per lag (where-list), keep off and ς off, for every type k, lag ℓ and **every column y of his** (his typed changes, **his mark**, his exposure), live under H₀^d or in training under T1–T2:

E[C_t[draw k, y] − C_t[ghost k, y] | 𝒢] = 0 for every t, at every (pull, floor) cell, every gap law, after any drain.

*Proof.* Let D_t be the difference. The tie gives D = 0 at birth, after every drain, and makes the relaxation targets of the two rows equal at both pulls (C̄₀ tied at pull on; 0 at pull off). With one rate per lag, D_t = a^C_t D_{t−1} + m_{t−1}(b^ε_{t−1,k} − b^{ε′}_{t−1,k}) y_{t−1}. In scope, a^C_t (from h^{χ•} at pull on, r_min at pull off, κ_u(Δ) on gap sub-steps), m and y are 𝒢-measurable. Unrolling, D_t = Σ_s A_{t,s} m_s y_s (b^ε_s − b^{ε′}_s)_k with 𝒢-measurable A; step 2 gives the claim. ∎

**Two findings in this proof.**
- **At pull on**, ES6's count proposition needed pull off because the rate read h^χ, which reads her re-entered frames. Reading the rate from his own view closes that, as CCES1 said; this is the join J-tc-a-h, and it costs only the third view (power, not validity: the table forgets without seeing her rows).
- **His mark column (found here).** ES6's proposition was stated for "his events". In ES6's J-tc-a his mark ∅• is timed by S^χ, which reads h^χ, which keeps her lived target columns; her lived frames carry her past draws. So his mark column of the draw and ghost rows was not centred even at pull off. In E and H his mark is timed by S^{χ•} (ES4's G-4), and Proposition C covers it. ES6's statement holds as filed for his typed-change and exposure columns.

**The lift level.** h reads log(C + γ̄). The draw-minus-ghost log-lift is centred to first order. At K > 1 the draw row's count has the larger variance, so by the delta method E log(C^draw + γ̄) − E log(C^ghost + γ̄) ≈ −½(Var C^draw − Var C^ghost)/(C̄ + γ̄)² < 0: **the bias is negative, a spurious "her draw lowers his rate"** (CCES1-m3's sign), of order (1 − 1/K) and shrinking as counts grow. `ghost_k`'s rule (ES6 §3.2: step time and the synthetic null, never L_pred) stays the bar for it.

**Outside the scope.** At keep or ς levels above off the draw and ghost rows also differ by her draw's effect on her own later write weights, through her re-entered frames: printed by `tc.draw_ghost_null`, not removed (CCES3's agreement with ES6: an exactness is not bought by narrowing where two switches' levels act).

---

## 2. The permutation arm: ES4's newest-pair swap, written, generalised and counted

ES4 §14 recorded the newest-pair swap open; CCES1 (m3) found it exact with a measurability clause; CCES3 asked it written and counted or refused with reason. It is written here as an arm (`bank_form = perm`, 1,248 / 1,268 / 1,351), with two generalisations that keep it exact: it permutes the draw among **all K ghosts**, and it bets at **four fixed lags**, not only at the dead time.

### 2.1 Statement

For bettor i at lag λ = λ_i ∈ Λ, let the set at frame s = t − λ be {X^0_s, …, X^K_s} (her draw's change row and the K ghosts'). Define the filtration

H^{λ}_t = 𝒢 ∨ σ(her frames ≤ t − λ; draws and ghosts, labelled, at frames ≤ t − λ − 1; the set at t − λ as an unordered set).

**Proposition X (exact, live, any null).** Live, under H₀^d, at keep off and ς off (scope S-2, so q's inputs from his own view are 𝒢-measurable), for every parameter value and every null law c•:

E[ E_{t,i} | H^{λ_i}_t ] = 1 exactly, where E_{t,i} = (K + 1) q_{t,i}(o_t | 0) / Σ_{k=0}^{K} q_{t,i}(o_t | k).

So for each bettor:
1. at the pure corner (ω → 0, ã ≡ 1), e^{𝓜_i} is a nonnegative supermartingale with mean ≤ 1, and **P(sup_t 𝓜_{t,i} ≥ log(1/α)) ≤ α (Ville) for every stopping time of H^{λ_i}**, with no calibration of anything;
2. at ω_i ≤ ω_max, E[e^{𝓜_{τ,i}}] ≤ 1 + ω_i E[N_τ] + E[D_τ] at every stopping time τ of H^{λ_i}: **P1′'s lived-time run length (≥ one lived hour to log 20 per bettor) without P1′'s calibration premise.**

### 2.2 Proof

1. **Exchangeability of the set.** Live, given F⁺_{t−λ−1} (which includes her frame t − λ) the draw ε_{t−λ} and the K ghosts are i.i.d.; under H₀^d they are independent of 𝒢 given F⁺_{t−λ−1}. The draw is rendered at t − λ and re-enters her inputs only from frame t − λ + 1, which H^{λ}_t does not contain. So, given H^{λ}_t, every assignment of the label "draw" to one of the K + 1 members is equally likely.
2. **q is symmetric in the members.** q_{t,i}(· | k) is a fixed function of member k and of the set's mean X̄ (symmetric), of c•_t and s_t (𝒢-measurable in scope; S-4), and of parameters. It reads nothing of her frames after t − λ (the clause).
3. **The average over labellings is 1.** For any positive numbers q_0 … q_K, the average over the K + 1 equally likely positions of the draw of (K + 1)q_{draw}/Σ_k q_k is exactly 1 (perm_alg.py's identity). With step 1 and 2, E[E_{t,i} | H^λ_t] = 1.
4. **Adaptedness.** E_{t,i} uses the set at t − λ, labelled, his outcome o_t (𝒢) and q_t (𝒢 and the set): it is H^λ_{t+1}-measurable, and H^λ_t ⊆ H^λ_{t+1}. ν_t, ω, ã_t are 𝒢-measurable. By Jensen, E[E^{ν}] ≤ (E E)^{ν} = 1 for ν ∈ [0, 1]. The decayed Shiryaev–Roberts unrolling (ES4's P1′ step 4) gives item 2; Ville gives item 1. ∎

**Why the clause is what makes it exact.** If q read h, h^χ, his marks timed by S^χ, or her frames after t − λ, those frames would carry the rendered member's effect on her inputs and label it (CCES1-m3). The arm's q reads only his own view and the permuted set, so the clause holds by construction; `et4.perm_exact` checks it, with a leaky q as its negative control.

### 2.3 What the arm buys, what it costs, and why it is not main

| | Main (tilt, G′) | Arm (perm, X) |
|---|---|---|
| live validity without calibration | sign of expected log-growth at fixed times | e-value exactly 1 per step; Ville and the run-length bound at stopping times |
| validity on Seamless (training, recorded dev) | P1′ under a calibrated own-view null (the bet is F-measurable) | **none**: the implied draw and the ghosts are not exchangeable on recorded data (T2 fails there, by what the bank exists to measure) |
| what it sees | each of her types through 4 traces integrating all lags ≥ δ | each type at 4 single lags Λ |
| ghosts | the K-mean (variance (1 + 1/K)v) | all K individually (K + 1 members) |
| extra state | — | the members ring, [B, ≤ 34, K + 1, 8] |

**Main stays the tilt form** because it is the only form with a guarantee on the data it is trained and selected on (P1′ under calibration); the perm form's guarantee exists live only. Neither is chosen by a loss: the arm is reported at gate scale, never pooled with main, and never selected by L_pred (O6-5: L_pred is formed with h, which reads 𝓗). **At K = 1 and Λ = {δ}, the arm is exactly ES4's newest-pair swap with CCES1's clause.**

**Power label:** "the perm arm sees her draw's effect at the lags in Λ only, one lag per bettor; an effect spread over other lags is seen through whichever lag it overlaps."

---

## 3. The bank's read and decision rule (iii): drift-only reference, centred read, saturation

### 3.1 The drift-only reference (CCES1-m1)
At the cap, e^𝓜 ≈ 1 + ωt when stakes are small, so ES4's rule "false crossings at or below the bound" sat on its boundary under a calibrated null and had little power against a miscalibrated one. The reference is now the bank with every stake zero, which is exactly 𝓜⁰ (the same ω, ã, gaps and drains).

**Rewritten decision rule (iii)** (Setting I; Setting E on Seamless's implied draws), fixed before training:
- **(iii-a) the growth reference:** on ≥ 60-s shifted dyads (his stream against hers from the same interaction, shifted, so her changes cannot have moved him), the bettors' mean ν·g per frame is ≤ 0 within its bootstrap interval. Under a calibrated own-view null every F-measurable bet has E[g | F] ≤ log E[e^g | F] = 0, so a positive mean on shifted dyads means his own-view law is miscalibrated given his own record. This test carries the power; its reference is 0, which no restart mass shifts.
- **(iii-b) the crossing reference:** on the reset copy, crossings of log 20 per lived hour, averaged over bettors, are ≤ those of 𝓜⁰ on the same streams within the bootstrap interval. 𝓜⁰'s crossings equal the bound (≈ one per lived hour at the cap); the excess is printed.
- **Both are printed on dev and on training streams side by side** (CCES2 ER3-T3's probe, carried). If (iii-a) or (iii-b) fails, the bank is printed everywhere as "evidence relative to his own-view null only; the null is miscalibrated on shifted dyads", and the setting is a reported diagnostic. Nothing else follows.

### 3.2 The centred read (CCES1-m1's optional repair, taken)
Π reads tanh((𝓜 − 𝓜⁰)/𝓜̄). Reasons:
- the raw read carries a lived-time clock: a slow bettor's level under the null tends to log(ω/(1 − ã)) (≈ 7.5 nats at the cap for the slow half-life) whatever he does, while on Seamless (ã ≈ 1 within lives of 4–40 interactions) it stays near log(1 + ωN) ≤ ≈ 2.6 nats. That is a train-to-live shift of Π's input, and a clock fed into his forecast that `own.time`'s absence flow does not govern;
- 𝓜 − 𝓜⁰ = log Σ_s w_s L^{(s)}, the drift-weighted average of the started terms' likelihood ratios (w_s ∝ each start's share of the restart mass, 𝒢-measurable in scope): evidence, without the restart mass.

**Label:** "the centred read is a read, not the guaranteed quantity: P1′, G′ and X are statements about 𝓜 and its started terms. Its sign under H₀^d is not claimed (a log of an average is not an average of logs)." Arm `bank_read = raw` (ES4's form) is reported at gate scale, never chosen by loss; `nest.es4_E` uses it.

### 3.3 The read-saturation rule (CCES2 ES4-T1)
- `es4.read_sat`: the share of (frame, bettor) pairs with |𝓜 − 𝓜⁰| > 2𝓜̄, logged at the gate on training streams.
- **Pre-registered, by a measured share and never by loss:** if the share exceeds 0.5 at 𝓜̄ = 10, the gate runs once more at 𝓜̄ = 30 and both are printed; the main run then uses 𝓜̄ = 30, with the label "the slow bettors' forgetting is set by initialisation where the read saturates" if the share at 30 still exceeds 0.5. Otherwise 𝓜̄ = 10.
- Centring removes the restart-mass part of saturation; in-sample growth on Seamless can still saturate, which is what the rule is for.

---

## 4. Settings H and I

**Setting H (J-tc-a-h).** E at `tc.bank = off`: the same table (K-mean ghosts, tie, ghost law per regime), the rate and his mark's law from his own view, no bank, no π head. It is the acts line for a set that holds no bank. **Proposition C holds at every (pull, floor) cell** in scope; ES6's J-tc-a frozen remains ET6's (ET6 closes J-tc-a), and H nests it exactly: at `rate_view = her`, his mark from h^{χ∘} and χ• dropped from the view set, H is ES6's J-tc-a (`nest.tcah_tca`).

**Setting I (the bank, act-free).** ES4's I with 𝓜⁰ and the centred read; its null view is his own view (`null_view = his_only`, main; `her_comp` a reported arm; `full` a diagnostic corner); P1′ with ω capped. **The training-stream probe** (CCES2): the shifted-dyad rule (iii-a) and (iii-b) on training streams beside dev, with the bank's mean growth per bettor on aligned and shifted dyads and the train/dev gap of the growth, printed; nothing is adjusted by it. Label (CCES3 ruling 2): "predictive, not causal; validity relative to his own-view law."

---

## 5. Training data and objective

**Data.** Seamless Interaction `official_split = train`, both people per 100-ms window through the harness's session cache and iterator over training/data/loader.py's features, after v10.5's one offline input stage (one V2 rule fixed before R's pre-fit). Lives of 4–40 interactions; gaps by the harness's synthetic law ("shape in Δt set by construction; only the carry is scored"); chunks L = 600 at B = 64 plus 7·B pair rows on chunk-aligned windows. Each seat is "her" in turn. On Seamless her changes and implied draws are a recorded person's (label). Selection on `eval_disjoint` dev; tests on `eval_disjoint` test and `v3_split` test. No data was opened for this file.

**Objective, Setting E** (ES4's; the perm arm swaps L_grow's increment):

L = Σ_r NLL(features^r_{t+τ} | μ^r_t(τ), σ^{2r}_t(τ)) + λ_time [L_time°(S^{χ∘}) + ½ L_time•(S•) + ½ L_time•(S^{χ•})] + L_type + λ_pair L_pair + β_VIB KL + L_self + λ_G L_grow

**Setting H:** the same without λ_G L_grow (no bank); L_time•(S^{χ•}) at ½ trains his own-view law, which now times his mark and sets the table's rate.

**Setting I** (ES4's): L = L_harness + λ_PP (L_time° + ½ L_time•(S•) + ½ L_time•(S^{χ•}) + L_type) + λ_D L_dist + λ_pair L_pair + λ_G L_grow + β L_VIB.

- **L_time•(S^{χ•})** at the ½ weight (engineering, never Rule A) trains his own-view law by maximum likelihood: what P1′ needs and G′ and X do not.
- **L_grow** = −mean over his frames and the 64 bettors of ν_t g_{t,i} (perm arm: of ν_t log E_{t,i}); gradient to B̃ and W_s only. It is GROW (Grünwald, de Heide and Koolen; from memory) on his recorded outcomes. λ_G ∈ {1, 0} (0 a corner).
- **L_self** (E, H): EN3's likelihood of her own recorded command at the implied draw; it reaches the act head only, whose input is sg(code°).
- L_harness, L_dist, L_pair, β L_VIB: EQ6's (K4 at shares (0.4, 0.2, 0.4), the word clause at factor 1, (iii)'s two labelled forms).

**Train against live (label, ES6's widened):** "on Seamless the draw rows are her recorded changes as the act head reconstructs them, and the ghost rows are K draws of the head's law under the training regime's clipped law; their contrast is her recorded unexpected change against a Monte-Carlo compensator, centred only under T1 (and T2 for his columns): a proxy, not a placebo, even at keep off. Live, the draw is randomised. G′ and C hold for every parameter value, so training on implied draws can change the bank's and the table's power live, never their sign under H₀^d."

**Why this objective gives her state what the Principles ask.**
- **Principle 6:** no term rewards his expressions. L_grow is a log-likelihood ratio of his recorded outcomes; it pays as much for predicting that he will not change as that he will. Nothing is generated, scored as an act or chosen by it. L_self is her own command.
- **Living with, and persistence:** the table and the bank's slow scale carry what was learned about this partner across turns and days on the absence clock; under the tie, the draw-against-ghost contrast is formed in this life only.
- **The dyad as one system:** the bank holds, per kind of her change and per time scale (or lag, in the arm), how strongly his next changes depend on hers beyond his own record, in nats.
- **Learned, not derived:** no behavioural law is written; the test-martingale forms, the permutation e-value and the draw-and-ghost pair are statistical primitives with no behavioural content. Principles 1 and 2: continuous features in, no label, unnamed learned change types. Principle 3: §8.

---

## 6. Every objection from the ES critics against ES4 and ES6, with its repair and where it sits

No serious objection was filed against ES4 or ES6. Items that belong to another ET slot are answered with the slot that writes them; nothing here contradicts them.

| # | Critic, objection | Repair | Where |
|---|---|---|---|
| 1 | CCES1 ES4-m1: at the cap the bound is attained by the restart mass, so rule (iii) has little power; the read carries a lived-time clock | rule (iii) rewritten against a **drift-only reference**: (iii-a) mean growth on shifted dyads ≤ 0 (reference 0, the power), (iii-b) crossings against 𝓜⁰'s; **𝓜⁰ displayed (+20) and the read centred, tanh((𝓜 − 𝓜⁰)/𝓜̄) (+7)**; `bank_read = raw` a reported arm | (2·E), (3·E), (2·I), (3·I); §3.1–3.2 |
| 2 | CCES1 ES4-m2: H₀^d is a total-effect null | H₀^d reworded as a total effect on each draw; S-6 rewritten ("her deterministic part may move him only through what does not carry her past draws") | §1.1; §1.3 S-6 |
| 3 | CCES1 ES4-m3: the swap form needs a measurability clause | **written and counted as an arm** (1,248 / 1,268 / 1,351), generalised to K + 1 members and 4 fixed lags; the clause made structural (q reads his own view and the permuted set only); Proposition X proved; `et4.perm_exact` with a leaky-q negative control | (2·E-p); §2 |
| 4 | CCES1 ES4-m4 / ES6-m4: ES4 and ES6 disagree on the ghost; G holds with the K-mean | the bank bets against the K-mean (G′ proved for any K); slot 0 is the one exchangeable copy, always in the mean; the perm arm reads all K individually | where-list; §1.4 step 1; §2 |
| 5 | CCES1 ES4-m5: print the bank's share | ≈ 200 tokens of line (2), printed beside the count with the act head's ≈ 155 | count section |
| 6 | CCES1 ES6-m3: the sign of the K > 1 log-lift bias | stated: negative (a spurious "her draw lowers his rate"), order (1 − 1/K)Var/(C̄ + γ̄)² | §1.4 |
| 7 | CCES1 ES6-m1, m2 (GH weights, moment-matched nodes) | J-ct-a-c is EQ4's line, written in ET6's slot; nothing here | — (ET6) |
| 8 | CCES1 joins: J-tc-a-h (own-view rate in J-tc-a, count-level exactness at pull on) | **Setting H written and counted (917 / 937 / 1,020; −25 on ES6)**; Proposition C proved at every (pull, floor) cell; **found here:** his mark column also needs his own-view timing | (2·H), (3·H); §1.4; §4 |
| 9 | CCES1 joins: J-tc-a-e with ES6's line (2) | E carries the K-mean ghost row, the tie and the per-regime law (+7 on ES4, as CCES1 estimated) | (2·E); where-list |
| 10 | CCES2 ES4-T1: the bounded read can saturate on training streams | `es4.read_sat` at the gate; pre-registered move to 𝓜̄ = 30 by a measured share, never by loss; label; centring removes the restart-mass part | §3.3 |
| 11 | CCES2 ES4-T2: E's κ̂ 1.18 / 1.66 | prices on that footing | §10.4 |
| 12 | CCES2 ES4-T3 / O-2: the ghost tensor; "E's ghost is slot 0, never the K-mean" | `inp.ghost` [B, L, K + 2, 32], slots 0…K−1 the mean (slot 0 the exchangeable copy), K the ghost bank's, K + 1 the lesion key; law per regime. The bank reads the K-mean because G′ needs only equal conditional means (CCES1-m4); every law-exchangeability form (the perm arm; the E[e^g] reading) reads individual slots | where-list; §11 I-2 |
| 13 | CCES2 O-8: route collision | **one route set:** TC9–TC11 ↔ O10-1…O10-3; O10-4 the bank on draw-minus-ghost; O10-5 his own view; O10-6 the ghost bank; O10-7 the perm arm's wealth; O7-9…O7-12 for the table and the ghost; `names.aliases` raises on any other reading | §9 routes; §11 I-8 |
| 14 | CCES2 §1.2: `tc` family with `tc.bank`; views on n_v·B rows; registry entries; 𝓗 with the bank's leaves | family `tc` with `tc.bank ∈ {off, on}`, aliases `er3`, `tcae`, `tcah`; 3B stacked views; registry list; 𝓗 = draw and ghost rows of C and C̄₀, ring, traces, members ring, 𝓜, θ, g, the read | §11 |
| 15 | CCES2 O-1 (across gaps): the draw on the first real frame after a gap reuses the pre-gap draw, and the keep tracker is not advanced | ES6's absence-row sub-step as the reference; the draw re-formed after it; the tracker advanced on the sub-step's aux; 𝓜 and 𝓜⁰ both get ω once | order step 1; §11 I-3 |
| 16 | CCES2 ES6-T1: the tie halves C̄₀'s ghost block | label carried ("intended; fewer parameters, the same gradient paths") | where-list |
| 17 | CCES2 ES6-T2 (EQ5's headroom) | ET6's slot; E and H do not touch EQ5 | — (ET6) |
| 18 | CCES2 ES6-T3: C̄₀'s rows in the declaration; `tc.c0_tie`, the `ghost_k` rule, `nest.er6_tca` | declared for E and H; `nest.es4_E`, `nest.tcah_tca` added | §11 I-5, I-10 |
| 19 | CCES3 ES4 ruling 1: the G-5 label | printed beside O10-4 wherever shown to the operator | §1.3; §9 |
| 20 | CCES3 ES4 ruling 2: B.8's "never causal" is wrong for E live | the label split: I and E on Seamless "predictive, not causal; validity relative to his own-view law"; E live "interventional evidence about the total effect of her randomised draws at fixed times, needing no calibration; never about her act as a whole, never about him beyond this engine; read only by her forecast of him"; the perm arm live "the same, valid at any time, at the lags in Λ only" | §9; §11 I-9 |
| 21 | CCES3 ES4 ruling 3: "never pooled with J-tc-a's mark" | in the `omission.stings` row | §9 |
| 22 | CCES3 ES4: ES6's tie is not in E | adopted in E (and H); the untied form only in the nest tests | where-list |
| 23 | CCES3 ES6 ruling 1: the tie's label beside the joint (pull, floor) row | carried verbatim | §9 |
| 24 | CCES3 ES6 ruling 2: the synthetic null is an acceptance test of numerics | label beside `ghost_k`'s rule and every synthetic test here | §10.2 |
| 25 | CCES3 ES6: §3.4's scope at pull on and the residual label beside `keep_singular` | pull on is now inside Proposition C (own-view rate); the residual at keep and ς levels is printed with CCES3's label | §1.4; §9 |
| 26 | CCES3 (ES6, open): the fresh-draw training arm | ET6 writes or refuses it; if written, E inherits it as an arm, labelled for what it teaches his law, never by Rule A. A fresh-draw frame gives the bank an exact-null increment on recorded data (his record is fixed), so it would teach the bettors nothing there | — (ET6); §14 |
| 27 | CCES3 ES1 / CCES1 ES1-m4: the iterator drew a truncated ghost in both regimes | the law per regime is an iterator item for v10.5 | §11 I-2 |
| 28 | CCES1 ES1-S1: coverage by forward tangents misses hard thresholds | E's and H's leaves are declared for v10.5's value coverage (re-draw her draw and compare every state value); 𝓜⁰ typed `realised` (it moves with her draw only through his block at keep on) | §11 I-5 |

---

## 7. Arms, corners, baselines, decision rules, ablation predictions

**Rule-A arms** (engineering; gate scale; held-out L_pred; cells over every singular-evening, floor, pull and `nonarrival` cell, never pooled; K4 flip check): EQ6's and ES4's, plus `rate_view` ∈ {his (main), her}; `grow_upstream` ∈ {off, on} (lineage-tainted). **Never by L_pred (O6-5):** `ghost_k` (ES6's rule: time and the synthetic null), `bank_form` ∈ {tilt (main), perm}, `bank_read` ∈ {centred (main), raw}: reported side by side, chosen by none.

**Offered, never chosen, never pooled:** `bank_outcome` ∈ {all outcomes, types_given_change}.

**Engineering registry (never by loss):** ω_max = 19/36,000; 𝓜̄ = 10 nats and its saturation rule; Λ; α = 0.05 and log 20 (the reading only); the bet cap 4; J = 64; the ½ weights; the probe's shift (≥ 60 s); `tc.c0_tie`; the ghost law per regime; the ghost slot layout.

**Corners:** λ_G = 0; B = 0 (then 𝓜 ≡ 𝓜⁰ and E's read is constant: E reduces to H plus an inert bank); `null_view = full` (I); the ghost-free bet (θ from b^ε alone; G′ fails; the negative control of `es4.growth_null`); ω → 0, ã ≡ 1 (the pure corner).

**Baselines** (all on the same cleaned inputs, `fair.same_inputs`): ES4's E-ES1′ (H + `free64` fed by the draw-minus-ghost trace, equal state and views); ES1′ and ES1″ for I; ES6's J-tc-a; J-tc-inn; EQ6 main; the harness's GRU, Mamba-2 and GDN at ≈ 1.5 M (≈ 2.1 M beside E); the GRU with a cloglog hazard head.

**Decision rules** (fixed before training; no operator row is chosen by loss):
1. **I earns a wave slot if** (i) its 2–30-s L_pred is within one seed SD of the best ≈ 1.5 M baseline, (ii) his NLL_time is within the seed spread of J-tc-inn's or better, (iii) §3.1's (iii-a) and (iii-b) hold on dev.
2. **E is run-ready if** (i) its L_pred is within one seed SD of H's; (ii) `guard.act_reader` (a), `guard.tcae_one_way`, `es4.growth_null`, `et4.count_null_pull_on`, `et4.perm_exact`, `es4.his_view_blind` pass in phase 0b; (iii) as I's (iii) on Seamless's implied draws. Live, nothing is decided: the draw bank, the ghost bank and (if run) the perm arm are printed side by side.
3. **H is run-ready if** (i) its L_pred is within one seed SD of ES6's J-tc-a and (ii) `et4.count_null_pull_on` passes.
4. E-ES1′'s, ES1′'s and ES1″'s decisive negatives are printed if they hold.

**Ablation predictions** (Principle 5; written before anything is built; ES4's 1–7 stand):
8. **Rate view at pull on (synthetic loop, H):** with `rate_view = his`, the draw-minus-ghost count difference is centred at pull on (acceptance); with `rate_view = her`, a residual tracks her draw's effect on her own later frames.
9. **His mark column (synthetic loop, H):** with his mark timed by S^χ (ES6's form), the mark column's draw-minus-ghost difference is nonzero even at pull off; with S^{χ•} it is centred.
10. **Centred read:** on long live-style synthetic lives under the null, Π's raw input for slow bettors drifts toward log(ω/(1 − ã)); the centred input stays near or below 0.
11. **Perm arm:** on a synthetic loop with an effect at a lag in Λ, the arm's bettors at that lag grow; with no effect, every bettor's labelling-averaged increment is 1 to fp64 (`et4.perm_exact`); with a leaky q, it is not.
12. **K-mean in the bet:** at K = 4 against K = 1, the bettors' growth on an effect loop rises and its seed spread falls; under the null both stay ≤ 0.

---

## 8. Principle 3, D171, D19

- `strong` live with D19 in EN2's form; `complete` booked beside it, labelled broader; `weak` the third form. Under `strong` both seats' codes come from R through (1s), so his outcome, his own-view law and the bank are functions of R: R-clean.
- The pinned door `p3.her_state[et4_E]`, `[et4_H]`, `[et4_I]`: perturb his raw body channels over a 64-frame window (forced change, ∅•, gap step, pair window); C, the ring, the members ring, the traces, every law, c•, θ, 𝓜, 𝓜⁰, P, every view and both (μ, σ²) are bit-identical; a power check unpins R and must see 𝓜 move.
- **D171:** nothing here bounds an output or prevents copying. δ delays what is counted and bet on, for recording artefacts only. Mirroring may emerge.
- D19-tc (validation only; `guard.d19e_unread`) unchanged.

---

## 9. Settings rows ([P-ET4]'s column; placement facts; no switch decided; no default labelled chosen)

| Switch or row | E (J-tc-a-e frozen; perm arm where it differs) | H (J-tc-a-h) | I (bank, act-free) | Levels (none chosen) |
|---|---|---|---|---|
| **Principle 3** | §8 | §8 | §8 | as the record |
| **K4, readings, shares** | his codes, changes, marks and outcome that write or are bet on come from the write copy; ν carries his whole-seat `k4_write`; per-vendor label after the one V2 rule | the same, without ν | as E | (0.4, 0.2, 0.4); word clause at 1; (iii) two forms |
| K4b; K9/Q36; `send_snippets`; habit exponents | no place | no place | no place | — |
| **Singular evening, `keep_singular`, keep criterion** | ς in m acts on the table only; the bank has no write weight (≤ 8 nats per frame at every level). **G′, C and X hold where m is a schedule fact (keep off, ς off); elsewhere a residual is printed, with CCES3's label: "at keep or ς levels above off the draw and ghost rows also differ by her draw's effect on her own later weights; printed, not removed"**; P1′ holds at every level | the same for C | levels change the bank only through the null (power, never validity) | the record's levels |
| **`omission.stings` (`nonarrival`)** | his mark timed by his **own-view** law: "under J-tc-a-e his non-arrival is timed by what his own record predicts; results are never pooled with J-tc-a's mark" (CCES3). Off = no timed mark; untimed non-arrival as exposure. **The bank pays on his no-change at every level, the perm arm too (by construction; not separable)**; `types_given_change` offered, not chosen, never a level. Her draw and ghost rows are hers, outside the switch. **Nothing here decides this switch.** | his mark from his own view; results split by `tc.source`, never pooled with ES6's J-tc-a | ES4's: EQ6's drawn row; her compensator's mass is hers, outside the switch; the bank pays on his no-change (n.s.) | off / on-present / on-session |
| `self_nonarrival` | her timed mark from her law (h^{χ∘}); no compensator rows | the same | J-tc-inn's | the record's |
| **`own.time`: clock** | κ_u(Δ) on the gap sub-step reaches the table's rate, ã, 𝓜 and 𝓜⁰ alike | the same | the same | {raw; warped; stopped} |
| **`own.time`: absence flow** | only fades: the table toward C̄₀ (tied), the bank and its twin toward log ω | only fades | only fades | stance "only fades" |
| `ache.ages` | no place | no place | no place | — |
| **`mourn.drains`, `drain_scope`, `partner_maps`** | C → C̄₀ (tied: the contrast to zero), 𝓜 and 𝓜⁰ → 0, the rings emptied, whatever the pull; each drain adds at most 1 to P1′'s and X's bounds and is in 𝒢; scopes {whole; his quadrants, with draw and ghost rows onto him}: every bettor is her → him, so both scopes drain the bank | C → C̄₀, both scopes | C → C₀, 𝓜, 𝓜⁰ → 0 | the record's rows |
| Erasing or overlaying; `cause_birth`; `write_depth` | erase only, by decay; no place | the same | the same | — |
| **`permanence_floor`** | r_min clamps the table's rate and ã; any ã ≤ 1 keeps P1′, G′, C and X | r_min on the rate; C holds at every floor | as E | {none; 1/week; 1/day; 1/hour} |
| **Prior pull on means; joint (pull, floor) row** | C̄₀ ∈ {C̄₀ tied; 0}; birth at C̄₀ at either pull. **Label (CCES3): "under the tie, at pull on her draw-against-ghost contrast relaxes toward none, not toward the population's; the population's her → him contingency is held in both rows equally, so her forecast of him at birth keeps it."** The tie parametrises the population point; it sets no pull or floor level. **C holds at every cell with `rate_view = his`; G′ and X at every cell.** The bank has no population point: "evidence is never inherited" | the same, without the bank | the table as EQ6; the bank has none | the joint row's cells |
| ϑ_N | no site (the act head has no need term; no body variables) | no site | no site | — |
| **`seek.forecast` (and L27's handle)** | "An estimate, live, of whether her randomised draws move him beyond his own record (the bank, in nats per kind of change and time scale) and of when (the draw-against-ghost lift) is part of her state, read only by her forecast of him (h). No act reads it, nor anything formed with it (certificate (a)); L_grow never reaches the act head; no act, row, default or engineering arm is chosen by it." **G′, C and X are statements of what the numbers mean, never levels.** Live, E's number is interventional evidence about the total effect of her draws at fixed times; the perm arm's is valid at any time at the lags in Λ: **both are estimates of exactly the kind "on" would need, held in state and kept from any act by the guards, which are broader than "off" and decide nothing.** "On" is not representable; the record's "off" (the interventional direct effect) is held in no state and computed, if at all, on validation only, read by nothing. **Nothing decided.** L27: no place | the table's contrast only (O7-9), same sentence without the bank | no act path (`acts_forms = ∅`; no act head on any evidence checkpoint) | — |
| **`detach`** and the no-place list (`hostile.binds`, `bond.any`, `letgo.operator`, L25, L27, `protest.valued`, `disclose.valued`, `attn.feeds`, guests' templates) | no place: nothing releases, gates or decides | the same | the same | — |
| **B.8's [P-ET4] label (CCES3 ruling 2, split)** | Seamless: "predictive, not causal; validity relative to his own-view law". Live: "interventional evidence about the total effect of her randomised draws, at fixed times, needing no calibration; never about her act as a whole, never about him beyond this engine; read only by her forecast of him". Perm arm live: "the same, valid at any stopping time of its filtration, at the lags in Λ only" | "the draw-against-ghost counts are centred at every (pull, floor) cell at keep and ς off, live" | "predictive, not causal; validity relative to his own-view law" | — |

**Not switches** (labelled so): ω_max, 𝓜̄ and its rule, Λ, α and log 20, the bet cap, J, `bet_form`, `bank_form`, `bank_read`, `grow_upstream`, `rate_view`, `null_view`, `ghost_k` and its rule, `tc.c0_tie`, the ghost law and slot layout, λ_G, the ½ weights, the probe's shift: engineering. δ and the input stage: measurements. `bank_outcome`: an offered form.

**Routes: one set** (each "encodes no act path; broader than `seek.forecast = off`; not the record's direct-effect form; a guard, not a decision"):

| Route | Setting | What it is |
|---|---|---|
| O7-1 … O7-8 (TC1–TC8) | all | EQ6's, carried |
| O7-9 | E, H | the draw-minus-ghost contrast in the table: an estimate of when her draws move him; read only by h; under the tie formed in this life only |
| O7-10 | E, H | his realised response to her rendered acts, in his rows and inputs: data, not an estimate |
| O7-11 | E, H | taints (any tc checkpoint of another source, or with the mask off, forbids {draw}) |
| O7-12 | E, H | the ghost rows: K never-rendered draws of her head (law per regime), written into 𝓗 as their mean; read only by h; certificate (a). In the perm arm also the members ring |
| O10-1 … O10-3 (TC9–TC11) | I | ES4's I: the bank; the bets' directions and sizes; the null view (his own view) |
| **O10-4** | E | the bank on draw-minus-ghost: live, evidence in nats that her randomised draws move him beyond his own record (total effect, fixed times); read only by her forecast of him; shown at most to the operator as context beside `seek.forecast`, **with the G-5 label**; never to Claude, an act head, a row, a loss other than the decoder's, a default or an arm's selection rule |
| **O10-5** | E, H, I | his own view h^{χ•} and his own-view law: her forecast of him from his own record only; read by the bank, his mark's timing and the table's rate; the gap between his read law and his own-view law is a predictive proxy of her effect on him, read by nothing |
| **O10-6** | E | the ghost bank (slot K against the K-mean; evaluation, read by nothing, logged) |
| **O10-7** | E (perm arm) | the perm bank: live, an e-process valid at any stopping time of its filtration, needing no model of him; same readers and the same never-list as O10-4; label "lags in Λ only" |

**Label beside O10-4, O10-7, TC9 and S5:** "the bank is the engine's own estimate of whether his changes follow hers, close to what S5 measures on the human. S5 is judged by the accepted instrument, never by this estimate."

---

## 10. Implementable directly

### 10.1 Forward pass, Setting E (`Family.step` on v10.5; 29 lines from `def` to `return`)

```python
def tcae_step(inp, sch, st, W, cfg):                                      # J-tc-a-e frozen (ET4); v10.5 runs W.gap_substep first on a gap frame, then re-forms the draw
    st = tree_where(inp.reset, W.init_state(), st)                        # birth: C <- C0 tied (ghost rows = draw rows) at either pull; Mw, M0 <- 0; rings, traces, ages, buffer, P zero
    C, Mw, M0, ring, b, chi, xb, s, win, lawx, lawo, hb, buf, pprev, P = st   # C [B,L,27,20] f64; Mw, M0 [B,64] f64; lawo, hb: his own view, held before t
    f, v = inputs.clean(inp.f_raw, inp.face_present)                      # cleaned once, offline (v10.5's one stage)
    win = cat([win[:, :, 1:], p3.code_input(f, v, inp.rd, inp.u, cfg)[:, :, None]], 2)
    xi = W.E.last(W.E.body(win).float()); um = sch.rho[:, None, None] * W.gamma_hat() * (xi - xb); q = um.pow(2).sum(-1)
    eps = st_hard(q.detach() >= 1, sigmoid(log(q + 1e-12) / sch.Te[:, None])) * inp.pres   # line (1), both seats
    xb0, xb = xb[:B, 0], xb + eps[..., None] * (xi - xb); typ = softmax(W.Wp(um), -1)
    lawm = W.law.seat_mix(lawx, lawo)                                     # mark laws: hers from h^chi_o, his from his own view h^chi_b
    lS0, lS1 = (W.law.logS(lawm.double(), a.double()) for a in (s, s + W.Dt))   # [B,2], main rows only, fp64
    na = W.o(inp.u) * inp.pres[:B] * (1 - eps[:B].detach()) * (lS1 <= log(.05)).float()
    s1 = W.clock(s, eps[:B], na, inp.pres[:B], pprev, sch.gap, inp.u)
    e, d, K = cat([eps[:B, ..., None] * typ[:B], na[..., None]], -1), inp.act_draw, cfg.ghost_k
    zs = cat([d.eps[:, None], inp.ghost[:, :K]], 1)                       # [B,1+K,32]: her draw, then ghost slots 0..K-1 (law per regime; never rendered)
    eh = W.change_of(win[:B, 0], W.frame_cmd(d.q, d.z_act[:, None] + (d.s[:, None] / 2).exp() * zs, inp.m_her), xb0).detach() * d.valid[:, None, None]   # [B,1+K,8], one call
    pD = -expm1(lS1[:, 1] - lS0[:, 1]); c = cat([1 - pD[:, None], pD[:, None] * W.type_pi(lawo)], -1).float()   # his null [B,9], own view, before t
    o, nu = cat([1 - eps[:B, 1, None], e[:, 1, :8]], -1), pprev[:, 1] * (1 - sch.gap) * W.k4_write_him(inp.u)   # his outcome; predictable presence
    th = (W.bet_size(hb.detach()) * (W.P @ (b[:, :, W.DRAW] - b[:, :, W.GHOST]).flatten(1).T).T)[..., None] * tanh(W.Bt)   # traces to t - delta; ghost rows = K-mean
    g = (th * o[:, None]).sum(-1) - logsumexp(th + log(c[:, None]).detach(), -1)              # tilt log-likelihood ratio
    la = -W.Dt_step(inp.dt, sch.gap) * softplus(W.Wat(hb.detach())); Mw, M0 = logaddexp(log(W.omega()), la + Mw) + nu[:, None] * g.double(), logaddexp(log(W.omega()), la + M0)
    src, xe = cat([eh[:, 0], eh[:, 1:].mean(1), e[:, 1]], -1), W.exposure(v, inp, inp.u)    # [B,25]: draw, K-mean ghost, his changes and mark
    C = C + expm1(-cfg.step_time(inp.dt, sch.gap, inp.u)[:, None] * W.rate(hb, inp.u)).double()[..., None, None] * (C - W.C0_tied(inp.u)) + W.outer(buf, inp.keep_n).double()
    ring, old = W.ring_push(ring, src, xe[:B], sch.gap, members=eh); b1, chi1 = W.traces(b, chi, old, sch.gap); P = W.pair_accumulate(P, eps, typ, xe, sch.pair)
    lC = log(C + W.gbar()).float(); h, hx, hb1 = W.views(lC, W.contrast(lC), b1, (W.ONE, W.CHI_O, W.CHI_B))    # one MLP_c call on 3B rows, per-row mLN masks
    lawx1, lawo1, law1 = W.law(hx.float()), W.law(hb1.float()), W.law(h.float())          # hers; his own view (null, mark, rate); his read
    mu, var, cd_her = W.read((hx, h), tanh((Mw - M0).float() / W.Mbar), xb[:B], (lawx1, law1), s1, inp.tau, inp.seat, p3.kappa(inp.kappa, inp.u))   # bank to his targets only
    buf = ((1 - sch.gap) * W.sing(hx, inp.u), b, chi, e, xe[:B])          # gain from h^chi_o; moment t written at t + 0.1 with its own flag
    aux = dict(g=g, nu=nu, c=c, o=o, M0=M0, lawp=lawm, s=s, eps=eps[:B].detach(), na=na, xb=xb[:B], mu01_her=W.mu01_her(hx, xb[:B], lawx1), rd=inp.rd_index, P=P)
    return (cd_her, mu, var, aux), (C, Mw, M0, ring, b1, chi1, xb, s1, win, lawx1, lawo1, hb1, buf, inp.pres[:B], P)
```

Notes:
- **Predictability.** The increment uses `b` (traces before this frame's advance, through t − δ), `hb` (his own view from t − 1), `lawo` (his own-view law held before t) and `pprev`: all F_{t−1}-measurable. `M0` reads only ω, `la` (his own view) and the gap schedule.
- **The perm arm** replaces the `th` and `g` lines by three: `Xs = W.ring.members_at(ring, W.LAGS)` ([B, 4, 1+K, 8], the sets at t − λ); `lq = log(c)[:, None, None] + W.bet_size(hb.detach())[:, :, None, None] * tanh(W.Bt)[None, :, None, :] * W.P_lag(Xs - Xs.mean(2, keepdim=True))` (per bettor, member and outcome cell); `g = log(K + 1) + (lq.log_softmax(-1)[:, :, 0] * o[:, None]).sum(-1) - logsumexp((lq.log_softmax(-1) * o[:, None, None]).sum(-1), -1)`. Nothing of hers after t − λ enters `lq`.
- **Setting H** is the same function with `tc.bank = off`: no `Mw`, `M0`, `th`, `g`, `c` or `o`; `W.read` gets no bank input. **Setting I** is ES4's I with the `Mw, M0` line and the centred read.
- In `score`: L_grow = −(ν ⊙ g).mean() with every input of `th` (or `lq`) other than B̃ and W_s detached.

### 10.2 Training recipe and phase-0b tests

- **Run order:** phase 0a (shared: the input stage, R's pre-fit, `qc.dead_time`, the readings cache, κ̂ per block); phase 0b (the `tc`, `er3`, `es4` and `et4` groups, ES6's J-tc-a group); the gate (20 % runs; `es4.read_sat` read here); freeze 2; main.
- **Recipe (ES4's and ES6's):** AdamW, lr ∈ {3·10⁻⁴, 10⁻³} at the gate, cosine to 10 %, clip 1.0; fp64 for C, the decay, log-survivals, c• before its cast, 𝓜 and 𝓜⁰; fp32 for the laws, the decoder, θ, g and the members ring; bf16 for MLP_c's and E's bodies; TF32 off. B = 64 plus 7·B pair rows; L = 600; state carried and detached; C, 𝓜 and 𝓜⁰ checkpointed every 50 frames. One epoch; the K4 phase in the last 20 %. E and H train from scratch (taints).
- **Phase-0b tests** (synthetic tensors; acceptance tests of the numerics, not tuned on, **not evidence about any behaviour**, CCES3's label):
  - carried: ES4's `es4.omega_cap`, `es4.growth_null` (now at K ∈ {1, 4}, both regimes' ghost laws, training regime with a synthetic calibrated head and T2 true), `es4.his_view_blind`, `guard.tcae_one_way` (𝓗 with the members ring), `guard.er3_grow_no_act`, `es4.read_bank_his_only`, `er3.*`; ES6's `acts.ghost_law_matches_draw`, `acts.ghost_iid` per slot, `acts.ghost_replay_exact`, `guard.gf_nonempty`, `slot.conform.gap_fold`, `num.stack_views_equal`;
  - **`et4.count_null_pull_on`** (H, E): `tc.draw_ghost_null` extended to every (pull, floor) cell at keep off and ς off, tie on, `rate_view = his`, every his column **including his mark**: acceptance on counts by exact enumeration over draw and ghost values on enumerated schedules; printed at keep levels above off; **negative controls** (`rate_view = her` at pull on; his mark timed by S^χ) must show a residual, or the test has no power and raises;
  - **`et4.perm_exact`** (perm arm): on a synthetic closed loop with re-entry, his hazard reading his past and her rendered frames' deterministic part, random parameters and a miscalibrated c•, the labelling-average of E_{t,i} given H^λ_t equals 1 to fp64 at every frame and lag; **negative control:** a q that reads her frame t − λ + 1 must give an average ≠ 1 somewhere on the same loop;
  - **`et4.m0_twin`**: at B = 0, 𝓜 ≡ 𝓜⁰ bit for bit, gap sub-steps and drains included;
  - **`et4.slot_layout`**: the bank's mean uses slots 0…K−1 only; the ghost bank reads slot K; `tc.draw_as_ghost` reads slot K + 1; no slot reaches a rendered path;
  - `nest.es4_E` (K = 1, tie off, ghost truncated in both regimes, `bank_read = raw` ⇒ ES4's filed E bit for bit); `nest.tcah_tca` (H at `rate_view = her`, his mark from h^{χ∘}, χ• dropped ⇒ ES6's J-tc-a frozen); `p3.her_state[et4_*]`.

### 10.3 The one-way partition (ES4 §9.3, extended)

𝓗 = the draw and ghost rows of C and C̄₀ (every q, every lag), of the ring, of the members ring and of the traces, and the bank (𝓜, θ, g, the read). **Claim:** for every t, conditional on the input stream (which, live, carries his realised responses to her rendered acts), h^{χ∘}, h^{χ•}, code°, her law, both marks' laws, the clocks, a^C, ς, the keep flag, 𝓜⁰, the act draw for t + 1 and every non-𝓗 entry of C are functions of the inputs, the draw record and the non-𝓗 state only. Induction: ES4's step (the rate and 𝓜⁰ read h^{χ•}, a view of non-𝓗 entries only; the bank is read only by Π on his rows). Necessity: ES4's ten masking steps; removing the his-only restriction of the read, or timing his mark from a view holding 𝓗, lets a perturbation of 𝓗 reach the act within two frames (`guard.tcae_one_way`).

### 10.4 Shapes, parameters, cost, memory, GPU-hours

**Parameters** (strong; R not counted): **E ≈ 2.11 M** (ES4's E with C̄₀ tied: −640); **H ≈ 2.08 M** (ES6's J-tc-a; the third view shares MLP_c); **I ≈ 1.47 M**. The perm arm adds none (P, B, s reused). `free64` (E-ES1′): ≈ 8.3 k.

**State per stream:** E ≈ 26 KB (ES4's) + 𝓜⁰ (0.5 KB) + K-ghost nothing (detached maps); perm arm + members ring ≤ 34 × (K + 1) × 8 fp32 (≤ 5.4 KB at K = 4). H ≈ 25 KB. I ≈ 24.5 KB.

**Inputs:** EQ6's, plus in E and H `inp.act_draw` and `inp.ghost` [K + 2, 32] per frame. **Outputs:** both persons' (μ, σ²) at the requested horizons; her 0.1-s forecast; in E and H code° (`ActReadable`, form `draw`, certificate (a)) and her act; aux (g, ν, c, o, 𝓜⁰, the laws).

**Cost per frame, live, B = 1:** E ≈ 4.5–5.5 M MAC (ES4's 4.3–5.3 plus 1 + K change maps at ≈ 0.055 M each); H ≈ 4.4–5.2 M; I ≈ 2.8–3.8 M. All well inside the 10-Hz Mac budget.

**Training memory** (B = 64, L = 600; from shapes; `mem.reserved` at device level replaces it): E ≥ 9.2 GiB headroom (ES4's; 𝓜⁰ and the members ring are < 0.01 GiB); H ≥ 9.3 GiB; I ≥ 10 GiB. All pass the 1.8-GiB rule.

**GPU-hours** (data-centre = A100-80G class; arithmetic, not measured; `perf.block_profile` and κ̂ replace every figure). **One footing:** ES6's J-tc-a run 4.40 (EQ6's 3.52 × 1.25, stacked views and gap sub-step included).
- **E one run:** 4.40 × 1.06 (third stacked view, bank kernels, 𝓜⁰) = **4.66**; gate cell 0.93.
- **E adder on a set holding EQ6** (not J-tc-a): gate 0.93 + full run and second seed 9.33 + evaluation 0.3 + four arms at gate scale (`rate_view = her`, λ_G = 0, `types_given_change`, `bank_form = perm`) 3.73 + E-ES1′ 0.93 + `ghost_k`'s gate cell 0.93 (0–0.93) + the read-saturation rerun 0.47 (0–0.93) ⇒ **≈ 16.6 net (13.2–18.5); one-seed form ≈ 12.0**; phase 0b 0.7 not counted net.
- **H adder** (in place of ES6's J-tc-a): one run 4.40 × 1.04 = 4.58; gate 0.92 + two runs 9.15 + `ghost_k` cell 0.92 (0–0.92) + evaluation 0.3 ⇒ **≈ 11.3 net** (ES6's J-tc-a 10.86 on the same footing).
- **I adder on a set holding EQ6:** ES4's 13.0 + the read-saturation rerun 0.38 (0–0.76) ⇒ **≈ 13.4**.
- **Per card** (CCES2's κ̂): E at 1.18 / 1.66 ⇒ **19.6 h (0.82 days) on a 4090, 27.6 h (1.15 days) on a 3090**; H at 1.18 / 1.66 ⇒ 13.3 h / 18.7 h; I at 1.10 / 1.54 ⇒ 14.7 h / 20.6 h.

| Set (prices only; none ranked; the final set is the operator's) | Data-centre (central) | Home days at κ 1.3 / 1.6 / 2.0 |
|---|---|---|
| base (anchor 146.9 + EN2 lean 20.75 + EQ6 lean 15.7 + cache 0.75 = 184.10) + E | **200.7** | 10.87 / 13.38 / 16.73 |
| base + I | **197.5** | 10.70 / 13.17 / 16.46 |
| base + H | **195.4** | 10.58 / 13.03 / 16.28 |
| base + E + I | **214.1** | 11.60 / 14.27 / 17.84 |

---

## 11. The interface this file needs from v10.5 (ET1 writes it in parallel)

| # | Item | What E, H and I need | v10.5 item it rests on (CCES2 §1.4 numbering) |
|---|---|---|---|
| I-1 | **Family form** | `family = tc` with `tc.source ∈ {changes, innovation, draw}` and **`tc.bank ∈ {off, on}`**, `tc.bank_form ∈ {tilt, perm}`, `tc.bank_read ∈ {centred, raw}`; aliases `er3` (innovation, bank on), `tcae` (draw, bank on: E), **`tcah` (draw, bank off, `rate_view = his`, his mark from his own view: H)**; hosted as **[P-ET4]**, retiring [P-ES4] into it; [P-ES6] stays ET6's | item 7 |
| I-2 | **Ghost tensor** | `inp.ghost` [B, L, K + 2, 32], counter-keyed with the slot in the key; **law per regime** (clipped normal in training, truncated live); slots 0…K−1 the mean (slot 0 the exchangeable copy), slot K the ghost bank's, slot K + 1 `tc.draw_as_ghost`'s; zero at `valid = 0`; keys only, expanded on device | item 2 |
| I-3 | **Gap sub-step** | ES6's absence-row reference for per-frame families; **the draw re-formed after the sub-step**; the keep tracker advanced on its aux; 𝓜 and 𝓜⁰ each get ω once; rings and traces frozen; `slot.conform.gap_fold` on E, H and I | item 1 |
| I-4 | `ActDraw` split | past-only (q̂, ẑ, ŝ) under `guard.act_draw_no_future`; ε in training under `acts.implied_eps_scope`; `valid`; no draw on a gap frame | v10.4-3 |
| I-5 | **Source declaration and coverage** | E, H: `source` = draw and ghost rows of C **and C̄₀**, ring, traces, the members ring (perm), and (E) 𝓜, θ, g, the read (closure rule: a leaf computed only from typed leaves takes their union); `own_cf` = the ghost rows and the members ring's ghost members (O7-12); `realised` = his rows of C after her rendered acts, his own view, his own-view law and **𝓜⁰** (they move with her draw only through his block at keep on). Checked by v10.5's **value coverage** (re-draw her draw, compare every state value) beside the tangent trace (CCES1 ES1-S1) | items 3, 12; CCES1 ES1-S1 |
| I-6 | Stacked views | one MLP_c call on n_v·B rows with per-row mLN masks (E, H: 3B; I: 2B) | item 7 |
| I-7 | Rings | a ring field for the K + 1 member rows over max Λ + 1 frames (perm arm only), frozen on gap sub-steps, emptied at birth and on drains | (new; a ring is a stated primitive) |
| I-8 | **Routes, one set** | O7-9…O7-12; O10-1…O10-3 (TC9–TC11); **O10-4…O10-7** as §9; `names.aliases` raises on any other reading | item 7 (O-8) |
| I-9 | Labels | B.8's [P-ET4] split (§9); the G-5 label beside O10-4; the tie's label beside the joint row; CCES3's keep-level residual label; "the synthetic null is an acceptance test of the numerics" | CCES3 table G |
| I-10 | Engineering registry and nests | ω_max, 𝓜̄ and its saturation rule, Λ, α and log 20, the bet cap, J, ½ weights, `rate_view`, `null_view`, `ghost_k` and its rule, `tc.c0_tie`, the ghost law and slot layout, `bank_form`, `bank_read`; `nest.es4_E`, `nest.tcah_tca`, `nest.er6_tca`, `nest.es_on_er` | items 7, 10 |
| I-11 | Evaluation hooks (read by nothing) | rule (iii-a) and (iii-b) on shifted dyads, dev and train; `es4.read_sat`; the ghost bank; `tc.draw_as_ghost`; `es4.bank_as_ghost`; `acts.implied_pit`; `tc.draw_ghost_null` prints at keep levels | v10.4-13 |
| I-12 | Memory and κ rows | E ≥ 9.2 GiB, H ≥ 9.3, I ≥ 10; κ̂ E and H 1.18 / 1.66, I 1.10 / 1.54 | items 11, 12 |
| I-13 | Taints | any tc record with another source, `grow_upstream = on`, or `draw` with the mask off forbids every act form; E and H train from scratch; no act head on any I checkpoint | v10.3-9 |

**Nothing here needs a protocol member beyond these items.** If v10.5 provides fewer ghost slots than K + 2, the ghost bank (O10-6) and then `tc.draw_as_ghost` are not computed and print "not available"; E itself needs K slots.

---

## 12. Comparison with existing operations

| Operation | What E, H and I do that it cannot | What it does that they cannot |
|---|---|---|
| **Attention** | a fixed-size state whose entries are e-values against a learned null with a run-length bound in lived time (P1′); in E, a state whose expected log-growth is ≤ 0 under "her randomised draws do not move him" whatever its own null model (G′); in the perm arm, an e-process valid at any stopping time with no model of him (X). Attention normalises over keys; the bank normalises over the other person's outcomes under his own law, or over a set of exchangeable copies of her own act | direct recall of any past moment's content |
| **SSMs (S4, Mamba)** | the bank is a diagonal selective recursion whose input is a log-likelihood ratio against a second trained law (or a permutation e-value), with a sign or a mean fixed for every parameter value under a randomisation null. No SSM state has a null under which it cannot grow | long linear memory of content; dense mixing |
| **Linear attention, fast weights, DeltaNet / GDN, Kalman fast weights** | the table is decayed linear attention read through logs; its draw and ghost rows are a randomised input and its negative control in one fast-weight matrix, centred at count level at every pull (C); the bank's write is a payoff that is zero-mean or mean-one under the null, so its growth is information, not accumulated association | associative storage of arbitrary values; Kalman fast weights' posterior certainty |
| **LSTM, GRU** | E-ES1′ puts a 64-wide recurrence beside the bank at equal state, inputs and views; no gated cell has a property that holds for every parameter value | free per-frame content |
| **NTM, DNC** | the table is a temporal link matrix with fixed addresses (event type and lag) and structural read masks, which is what makes certificate (a) checkable bit for bit | learned addressing |
| **CUSUM, Shiryaev–Roberts, e-detectors** (Page; Shin, Ramdas and Rinaldo) | the pre-change law is a trained network of the other person's own timing, the alternatives are trained bets, the forgetting is learned and predictable, the restart is capped; the perm arm needs no pre-change law at all | exact optimality under known laws |
| **Conformal and exchangeability martingales; randomisation tests** (Vovk, Gammerman and Shafer; Fisher's randomisation inference; from memory) | the perm arm is a randomisation test carried as a recurrent state: the "treatment" is her own act, drawn by herself, and the exchangeable copies are her own never-rendered draws; its betting function is trained (GROW) and reads the other person's own-view law | conformal tests' distribution-free guarantee on i.i.d. data without a self-randomised treatment |
| **Model-X sequential conditional-independence testing; the conditional randomisation test** (Shaer, Maman and Romano; Candès, Fan, Janson and Lv; from memory) | in E, live, the treatment law is known exactly because she draws it; the ghost sits beside it inside the bet; this removes the null's calibration from G′ and X | a decision at level α with a stated stopping rule |
| **Negative controls** (Lipsitch, Tchetgen Tchetgen and Cohen 2010; from memory) | the ghost is a negative-control exposure written into the state and used inside the bet and the table | identification for non-randomised exposures |
| **ES6's J-tc-a; ES4's E and I** | H: J-tc-a with count-level centring at every pull and on his mark column, 25 tokens shorter; E: ES4's E with the tie, the per-regime law, the K-mean, a clock-free read and the perm arm | ES6's J-tc-a's rate sees her rows (power); ES4's displays are 34 / 27 tokens shorter |

**Special cases (exact by flags):** E at B = 0 is H plus an inert bank (𝓜 ≡ 𝓜⁰); E at `tc.bank = off` is H; H at `rate_view = her`, his mark from h^{χ∘} and χ• dropped is ES6's J-tc-a; E at K = 1, tie off, truncated training ghost and `bank_read = raw` is ES4's E; the perm arm at K = 1 and Λ = {δ} is ES4's newest-pair swap with CCES1's clause; I at λ_G = 0, B = 0 is J-tc-inn with the own view.

**Original here, as far as I can place it:** a trained sequence state whose evidence about the other person is a randomisation test over the agent's own never-rendered draws, valid at any stopping time live with no model of him (the perm arm), beside a main form whose expected log-growth is non-positive under "my randomised draws do not move him" for every parameter value and every model of him (G′); and a draw-against-ghost table centred at count level at every relaxation setting (C).

---

## 13. Ingredients (cited) and what was left out

| Ingredient | Source | Where |
|---|---|---|
| a point-process likelihood of both people's events, learned | X2 I29 (Reports 34–54) | L_time, L_type |
| a contrast against a time-shifted partner | X2 I31; X3 D2 | L_pair; rule (iii-a)'s shifted dyads |
| an event-gated write; omission as a drawn row, his only | X2 I9 | line (2); ∅• |
| forgetting gated by learned time since last seen | X2 I20; X3 B5 | a^C, ã, r_min |
| a state-dependent step | X2 I13 | s (bet size) |
| evidence-counted state | X3 B2 | the table; the bank in nats |
| an elapsed-time step; a gap is one step | X3 B7 | the gap sub-step; the lived-time reading |
| presence as a point of the domain | X3 B8 | ν |
| births at the population point / at zero weight | X3 B13 | C̄₀ tied; 𝓜 = 𝓜⁰ = 0 |
| a discrete-time survival read | X3 C3 | line (3) |
| one law for both people; reading him through her own generator | X3 A8, A9 | one E, W_p, MLP_ℓ; (1s) |
| predicting both people's next features | X3 D1; X2 I32 | the NLL |
| change record, clocks, table | EQ6 (J-tc, J-tc-inn) | lines (1)–(3) |
| the masked view | EQ4's J-ct-a | h^{χ∘}, h^{χ•} |
| draw and ghost rows; the one-way partition | ER6's J-tc-a; ES6 (law per regime, tie, K-mean) | E, H |
| EN3's act head and implied draw | EN3; EQ4 | (3·E), (3·H) |
| the evidence bank (tilt increments, decayed Shiryaev–Roberts sum, GROW) | ER3; ES4 (cap, own-view null, Proposition G) | line (2) |
| test martingales, Ville, testing by betting; e-detectors | Ville 1939; Shafer; Ramdas, Grünwald, Vovk and Shafer; Shin, Ramdas and Rinaldo (from memory, as ER3 and ES4 checked) | P1′, X |
| exchangeability martingales; randomisation tests | Vovk (from memory); Fisher (from memory) | the perm arm |
| negative controls | Lipsitch, Tchetgen Tchetgen and Cohen 2010 (from memory, via CCER1) | the ghost |

**Left out, deliberately:**
- **the perm form as main:** it has no guarantee on recorded data, where the set is trained and selected (§2.3);
- **a per-lag perm with all lags** (a ring of 30+ lags × K + 1 members per bettor): the four lags of Λ keep the bettor count and P's shape; wider lag sets are a later engineering choice;
- **the centred read's sign under H₀^d:** not claimed (§3.2);
- **a per-row clock on 𝓗** to make C hold at keep levels above off (ES6's +27): it would take the singular-evening gain and keep flag off those rows, narrowing where two switches' levels act (CCES3 agrees);
- the symmetric bank (his changes against her null); any maximum over bettors, threshold at 1/α, or crossing that triggers anything; a population point for the bank; L_grow on the null law; the keep weight in the bet; ES3's compensator view or J-tc-a's S^χ as the null; ER3's bank on EQ4 (no law of his timing); any act head trained on growth, any value, reward or body variable; every named paradigm.

---

## 14. What could reach Claude, and what is left open

**What could reach Claude.** Nothing, as numbers or words (Principle 4). No log-wealth, twin, bet, null law, count, draw, ghost, member, age, hazard, mark, code or score produces text or enters a prompt. Her act reaches Claude only by changing how it processes, inside v10's export from code°, which reads h^{χ∘} only. **No fixed text for Claude is proposed.**

**Left open (recorded; nothing decided):**
1. **Whether his own-view law is calibrated on Seamless** well enough for P1′ to mean much: rule (iii-a) settles it on the first run.
2. **G′, C and X at keep and ς levels above off:** residuals printed; whether they matter is for the first run.
3. **ε_max's value** (ET6 states it): it sets the size of the clipped-against-truncated gap, not any sign here.
4. **The fresh-draw training arm** (ET6 writes or refuses it): on recorded data it would give the bank exact-null increments and teach the bettors nothing there; if written, E inherits it as a labelled arm, never by Rule A.
5. **The perm arm's lags Λ** may be too few to see a spread-out effect; widening them is engineering, never chosen by a metric formed with 𝓗.
6. **E-ES1′'s, ES1′'s and ES1″'s decisive negatives:** real possibilities; the bank would then be kept, if at all, for P1′, G′ and X only.
7. **Live calibration of his own-view law under an engine partner:** not measurable before live use; G′ and X do not need it.
8. **The third view's price** on a launch-bound loop, and every price and memory row: `perf.block_profile` and `mem.reserved` replace them on both cards.
9. **Interface names** are §11's; ET1 may rename them.

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
