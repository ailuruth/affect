# EU3: the acts line of record (ET6's contract on ET4's H, with E and the perm arm hosted on it)

Designer EU3, round EU, 2026-12-22. Slot: row EU3 of op-round-EU/00-brief.md (deepens ET4 and ET6 together).

**Read for this file:** the EU brief; problem-core-operation.md (the 2026-12-21 decision in full); brief.md at the repository root; report.md's summary, the open list with its context notes (`seek.forecast`, L27, `omission.stings` from round CE on) and Report 145; CCET1, CCET2 and CCET3 in full where they touch ET4, ET6, the act contract and v10.5's act plumbing (CCET2 §1.2–1.4 and §3); ET4 and ET6 in full; ET1 (v10.5 + harness v19) §A where-list v10.5-1 to v10.5-11, B.6–B.10. training/data was not reopened: every shape is ET4's and ET6's, which CCET1 and CCET2 checked. **No data was opened.**

**Private files** in /tmp/claude-0/EU3/ (none of this is evidence): len.py (CCEH1's script, copied unchanged from ET4's folder; it reproduces ET4's 180 / 457 / 519 / 254 / 483 / 549 and ET6's 183 / 256 / 503 / 256 / 237 / 69, and was run on this file); schur.py (a random PSD check of the Schur null: PSD, her columns born at 0, his-key coefficients at birth equal to the joint partial ones to 10⁻¹⁶, the zero form's differing; algebra, not evidence).

EU1 writes v10.6 in parallel; §11 states the interface this file needs from it.

---

## Count and length, first

**Counting convention.** CCEB1's rule as kept through CCEN1, R-N1 applied once, CCEO1's R-O1 to R-O6, counted with CCEH1's script over this file's display blocks, labels included. Terms that depend on state or input are displayed; parameter-only terms, schedule facts and operator-row events sit in the where-list. R on three footings as ET4 and ET6 count them on the EQ6/ES3 footing (strong = weak + 20; R written = weak + 103). CCER1's R-R1 state-rule column beside (context, not a test).

| Setting | (1) | (2) | (3) | Weak | Strong, R sym. | R written | State rules | Against (same footing) | **Longer or shorter** |
|---|---|---|---|---|---|---|---|---|---|
| **J-tc-a·h, the acts line of record** (main; `tc.bank = off`) | 180 | 254 | 483 | **917** | **937** | **1,020** | 3 (ξ̄ and s; C; none in (3)) | **ET4's H 917 / 937 / 1,020** | **identical (0 %)** |
| | | | | | | | | **ET6's J-tc-a closed 942 / 962 / 1,045** | **shorter, −25 (−2.7 % / −2.6 % / −2.4 %)** |
| **E on the record line** (`tc.bank = tilt`) | 180 | 457 | 519 | **1,156** | **1,176** | **1,259** | 5 (ξ̄, s, C, 𝓜, 𝓜⁰) | ET4's E 1,156 / 1,176 / 1,259 | **identical (0 %)**; +239 on the record line (the bank and its read) |
| **perm arm** (`tc.bank = perm`) | 180 | 549 | 519 | 1,248 | 1,268 | 1,351 | 5 | ET4's perm arm 1,248 / 1,268 / 1,351 | identical (0 %) |
| J-ct-ag (EQ4's act form; ET6's display) | 256 | 133 | 237 | 626 | — | 705 | as EQ4's J-ct-a | ET6's J-ct-ag 626 / 705 | identical |
| J-iv-a with the Schur null (EQ5's display) | — | — | — | 713 | — | 792 | as filed | ET6's J-iv-a 713 / 792 | identical (the null is a where-list function) |
| J-ta″ (EQ2's display) | — | — | — | 644 | — | 723 | as filed | ET6's 644 / 723 | identical |
| option `fd` on the record line (unbooked) | 180 | 254 | 494 | 928 | 948 | 1,031 | 3 | the record line | +11 (+1.2 %), its own setting only |

**In one sentence:** the acts line of record is **917 / 937 / 1,020, identical to ET4's H and 25 tokens (−2.7 %) shorter than ET6's J-tc-a closed**; E and the perm arm hosted on it are identical to ET4's; every other act line is identical to ET6's. **No repair in this file adds a line or a displayed token.** Every setting keeps three display lines, each one assignment (a tuple in E's and the arm's line (2)). Setting I (ET4's act-free bank, 916 / 936 / 1,019) is hosted unchanged and not displayed here; it takes §3.3's saturation rule.

**Where the length goes, and why nothing grew.** Every repair the ET critics asked of ET4 and ET6 is a wording of a statement (F⁺, P's scope, X per bettor, Lemma A in law), a label, a guard, an initialisation, a where-list function (the Schur null, the per-scale read constant 𝓜̄, 64 nodes), a registry entry or a test. The one line choice this file makes, H as the record line, is the shorter of ET6's two options for CCET1's ET6-m1.

---

## The equations

**The acts line of record, J-tc-a·h** (ET4's H, byte-identical but for the labels; ET6's contract binds it):

$$
\textbf{(1·r) change}\qquad \big(\varepsilon^r_t,\ \bar\xi^r_t,\ s^r_t\big)=\Big(\mathrm{pres}^r_t\,\mathbb 1\big[\|u^r_t\|^2\ge1\big],\ \bar\xi^r_{t-1}+\varepsilon^r_t\,(\xi^r_t-\bar\xi^r_{t-1}),\ (1-g_t)(1-\pi^r_t)(1-\varepsilon^r_t)(1-\varnothing^r_t)\,(s^r_{t-1}+\Delta)\Big),\quad u^r_t=\gamma\odot\big(\xi^r_t-\bar\xi^r_{t-1}\big),\quad \xi^r_t=E\big(x^r_{t-7\ldots t}\big),\quad \varnothing^r_t=o^r\,\mathrm{pres}^r_t\,(1-\varepsilon^r_t)\,\mathbb 1\big[S^{\chi r}_{t-1}(s^r_{t-1}+\Delta)\le\kappa^{\varnothing}\big]
$$

$$
\textbf{(2·r) contingency}\qquad C_{t,\ell}=\bar C_{0,\ell}+a^{C}_{t,\ell}\,(C_{t-1,\ell}-\bar C_{0,\ell})+m_{t-1}\begin{bmatrix}b_{t-1,\ell}\\ \chi_{t-1,\ell}\end{bmatrix}\begin{bmatrix}e_{t-1}\\ x_{t-1}\end{bmatrix}^{\top},\quad e^{r}_t=\big[\,\varepsilon^r_t\,\mathrm{softmax}(W_p u^r_t);\ \varnothing^r_t\,\big],\quad b_{t,\ell}=F_{\alpha_\ell}\big([\,\hat e_t(\epsilon_t);\ \tfrac1K\textstyle\sum_{k}\hat e_t(\epsilon'_{t,k});\ e^{\bullet}_t\,]_{t-\delta}\big),\quad \hat e_t(\epsilon)=\big(\varepsilon^{\circ}_t\,\mathrm{softmax}(W_p u^{\circ}_t)\big)\big|_{x^{\circ}_t\to[\mathrm{sg}(\hat q_t);\,\mathrm{sg}(c^{z}_t(\epsilon));\,m^{\circ}_t]},\quad a^{C}_{t}=e^{-\Delta t_t\,\mathrm{softplus}(W_r h^{\chi_\bullet}_{t-1})}
$$

$$
\textbf{(3·r) law, read and act}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=\Big(L^r\big[\bar\xi^r_t+p^r_t(\tau)\,\hat m^r_t\big],\ B^r(\tau)\Big)\oplus D_\theta\Big(\mathrm{VIB}\big(\Pi[\,h^r_t;\ \bar\xi_t;\ \log S^r_t(s^r_t);\ \log S^r_t(s^r_t+\tau);\ \mathbf 1_r\,]\big),\ \kappa_t,\ \varphi(\tau)\Big),\quad p^r_t(\tau)=1-\frac{S^r_t(s^r_t+\tau)}{S^r_t(s^r_t)},\quad S^r_t(s)=e^{-\beta^r_t s}\textstyle\sum_k w^r_{t,k}\,\bar\Phi\Big(\frac{\log s-m^r_{t,k}}{\varsigma^r_{t,k}}\Big),\quad \big(\beta,w,m,\varsigma,\hat m\big)^r_t=\mathrm{MLP}_\ell(h^r_t),\quad S^{\chi r}_t=S^r_t\big|_{h^r_t\to h^{\chi_r}_t},\quad h^{\circ}_t=h^{\chi_\circ}_t,\ h^{\bullet}_t=h^{\mathbf 1}_t,\quad h^{\chi'}_t=\mathrm{MLP}_c\Big(\mathrm{mLN}_{\chi'}\big(\big[\chi'\odot\log(C_{t,\ell}+\bar\gamma);\ \Lambda_{t,\ell}^{\top}(\chi'^{s}\odot b_{t+1,\ell})\big]_{\ell}\big)\Big),\ \chi'\in\{\mathbf 1,\chi_\circ,\chi_\bullet\},\quad \Lambda_{t,\ell}=\textstyle\sum_{q}\omega_{\ell,q}\log\big(C^{q}_{t,\ell}+\bar\gamma^{q}\big),\quad \big(\hat q,\hat z^{\rm act},\hat s\big)_t=\mathrm{MLP}_g\big(\mathrm{LN}[\mathrm{sg}(\mathrm{VIB}(\Pi[\cdot])|_{r=\circ,\,\tau=0,\,t-1});\,\mathrm{Conv}_g(x^{\circ}_{t-8:t-1});\,\kappa^{\circ}_t]\big),\quad c^{z}_t(\epsilon)=\hat z^{\rm act}_t+e^{\hat s_t/2}\odot\epsilon,\quad a_t=\textstyle\sum_k\hat q_{t,k}G_k\big(c^{z}_t(\epsilon_t)\big),\quad \epsilon_t\overset{\rm train}{=}\operatorname{clip}\big(\mathrm{sg}\big((z^{R}_t-\hat z^{\rm act}_t)\oslash e^{\hat s_t/2}\big),\,\pm\epsilon_{\max}\big)
$$

**E on the record line** (`tc.bank = tilt`; replaces (2·r) and (3·r); ET4's E, byte-identical):

$$
\textbf{(2·E) contingency and evidence}\qquad \big(C_{t,\ell},\ \mathcal M_t,\ \mathcal M^{0}_t\big)=\Big(\bar C_{0,\ell}+a^{C}_{t,\ell}\,(C_{t-1,\ell}-\bar C_{0,\ell})+m_{t-1}\begin{bmatrix}b_{t-1,\ell}\\ \chi_{t-1,\ell}\end{bmatrix}\begin{bmatrix}e_{t-1}\\ x_{t-1}\end{bmatrix}^{\top},\ \ \log\!\big(\omega+\tilde a_t\,e^{\mathcal M_{t-1}}\big)+\nu_t\big(\theta_t\,o_t-\log\textstyle\sum_j\mathrm{sg}(c^{\bullet}_{t,j})\,e^{\theta_{t,\cdot j}}\big),\ \log\!\big(\omega+\tilde a_t\,e^{\mathcal M^{0}_{t-1}}\big)\Big),\quad \theta_t=\mathrm{diag}\big(s_t\odot P\,\mathrm{vec}(b^{\epsilon}_t-b^{\epsilon'}_t)\big)\,B,\quad o_t=\big[1-\varepsilon^{\bullet}_t;\ e^{\bullet}_{t,1:8}\big],\quad c^{\bullet}_t=\big[1-p^{\chi\bullet}_{t-1}(\Delta);\ p^{\chi\bullet}_{t-1}(\Delta)\,\pi^{\chi\bullet}_{t-1}\big],\quad e^{r}_t=\big[\,\varepsilon^r_t\,\mathrm{softmax}(W_p u^r_t);\ \varnothing^r_t\,\big],\quad b_{t,\ell}=F_{\alpha_\ell}\big([\,\hat e_t(\epsilon_t);\ \tfrac1K\textstyle\sum_{k}\hat e_t(\epsilon'_{t,k});\ e^{\bullet}_t\,]_{t-\delta}\big),\quad \hat e_t(\epsilon)=\big(\varepsilon^{\circ}_t\,\mathrm{softmax}(W_p u^{\circ}_t)\big)\big|_{x^{\circ}_t\to[\mathrm{sg}(\hat q_t);\,\mathrm{sg}(c^{z}_t(\epsilon));\,m^{\circ}_t]},\quad \big(a^{C}_t,\tilde a_t,s_t\big)=\big(e^{-\Delta t_t\,\mathrm{softplus}(W_r\check h)},\ e^{-\Delta t_t\,\mathrm{softplus}(W_{\tilde a}\check h)},\ 4\,\sigma(W_s\check h)\big),\ \check h=h^{\chi_\bullet}_{t-1}
$$

$$
\textbf{(3·E) law, read and act}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=\Big(L^r\big[\bar\xi^r_t+p^r_t(\tau)\,\hat m^r_t\big],\ B^r(\tau)\Big)\oplus D_\theta\Big(\mathrm{VIB}\big(\Pi[\,h^r_t;\ [r{=}\bullet]\tanh\big((\mathcal M_t-\mathcal M^{0}_t)/\bar{\mathcal M}\big);\ \bar\xi_t;\ \log S^r_t(s^r_t);\ \log S^r_t(s^r_t+\tau);\ \mathbf 1_r\,]\big),\ \kappa_t,\ \varphi(\tau)\Big),\quad p^r_t(\tau)=1-\frac{S^r_t(s^r_t+\tau)}{S^r_t(s^r_t)},\quad S^r_t(s)=e^{-\beta^r_t s}\textstyle\sum_k w^r_{t,k}\,\bar\Phi\Big(\frac{\log s-m^r_{t,k}}{\varsigma^r_{t,k}}\Big),\quad \big(\beta,w,m,\varsigma,\hat m,\pi\big)^r_t=\mathrm{MLP}_\ell(h^r_t),\quad (S,p,\pi)^{\chi r}_t=(S,p,\pi)^r_t\big|_{h^r_t\to h^{\chi_r}_t},\quad h^{\circ}_t=h^{\chi_\circ}_t,\ h^{\bullet}_t=h^{\mathbf 1}_t,\quad h^{\chi'}_t=\mathrm{MLP}_c\Big(\mathrm{mLN}_{\chi'}\big(\big[\chi'\odot\log(C_{t,\ell}+\bar\gamma);\ \Lambda_{t,\ell}^{\top}(\chi'^{s}\odot b_{t+1,\ell})\big]_{\ell}\big)\Big),\ \chi'\in\{\mathbf 1,\chi_\circ,\chi_\bullet\},\quad \Lambda_{t,\ell}=\textstyle\sum_{q}\omega_{\ell,q}\log\big(C^{q}_{t,\ell}+\bar\gamma^{q}\big),\quad \big(\hat q,\hat z^{\rm act},\hat s\big)_t=\mathrm{MLP}_g\big(\mathrm{LN}[\mathrm{sg}(\mathrm{VIB}(\Pi[\cdot])|_{r=\circ,\,\tau=0,\,t-1});\,\mathrm{Conv}_g(x^{\circ}_{t-8:t-1});\,\kappa^{\circ}_t]\big),\quad c^{z}_t(\epsilon)=\hat z^{\rm act}_t+e^{\hat s_t/2}\odot\epsilon,\quad a_t=\textstyle\sum_k\hat q_{t,k}G_k\big(c^{z}_t(\epsilon_t)\big),\quad \epsilon_t\overset{\rm train}{=}\operatorname{clip}\big(\mathrm{sg}\big((z^{R}_t-\hat z^{\rm act}_t)\oslash e^{\hat s_t/2}\big),\,\pm\epsilon_{\max}\big)
$$

**The perm arm on the record line** (`tc.bank = perm`; replaces (2·E); (1·r) and (3·E) unchanged; ET4's (2·E-p), byte-identical):

$$
\textbf{(2·E-p) contingency and evidence, permutation arm}\qquad \big(C_{t,\ell},\ \mathcal M_t,\ \mathcal M^{0}_t\big)=\Big(\bar C_{0,\ell}+a^{C}_{t,\ell}\,(C_{t-1,\ell}-\bar C_{0,\ell})+m_{t-1}\begin{bmatrix}b_{t-1,\ell}\\ \chi_{t-1,\ell}\end{bmatrix}\begin{bmatrix}e_{t-1}\\ x_{t-1}\end{bmatrix}^{\top},\ \ \log\!\big(\omega+\tilde a_t\,e^{\mathcal M_{t-1}}\big)+\nu_t\log\frac{(K+1)\,q_t(o_t\mid0)}{\sum_{k=0}^{K}q_t(o_t\mid k)},\ \log\!\big(\omega+\tilde a_t\,e^{\mathcal M^{0}_{t-1}}\big)\Big),\quad q_t(\cdot\mid k)=\mathrm{softmax}\big(\log\mathrm{sg}(c^{\bullet}_t)+\mathrm{diag}\big(s_t\odot P\,\mathrm{vec}[X^{k}_{t-\lambda}-\bar X_{t-\lambda}]_{\lambda\in\Lambda}\big)B\big),\quad X^{k}_{s}=\hat e_{s}(\epsilon^{(k)}_{s}),\ \epsilon^{(0)}=\epsilon,\ \epsilon^{(k)}=\epsilon'_{k},\ \bar X_s=\tfrac{1}{K+1}\textstyle\sum_{k}X^{k}_s,\quad o_t=\big[1-\varepsilon^{\bullet}_t;\ e^{\bullet}_{t,1:8}\big],\quad c^{\bullet}_t=\big[1-p^{\chi\bullet}_{t-1}(\Delta);\ p^{\chi\bullet}_{t-1}(\Delta)\,\pi^{\chi\bullet}_{t-1}\big],\quad e^{r}_t=\big[\,\varepsilon^r_t\,\mathrm{softmax}(W_p u^r_t);\ \varnothing^r_t\,\big],\quad b_{t,\ell}=F_{\alpha_\ell}\big([\,\hat e_t(\epsilon_t);\ \tfrac1K\textstyle\sum_{k}\hat e_t(\epsilon'_{t,k});\ e^{\bullet}_t\,]_{t-\delta}\big),\quad \hat e_t(\epsilon)=\big(\varepsilon^{\circ}_t\,\mathrm{softmax}(W_p u^{\circ}_t)\big)\big|_{x^{\circ}_t\to[\mathrm{sg}(\hat q_t);\,\mathrm{sg}(c^{z}_t(\epsilon));\,m^{\circ}_t]},\quad \big(a^{C}_t,\tilde a_t,s_t\big)=\big(e^{-\Delta t_t\,\mathrm{softplus}(W_r\check h)},\ e^{-\Delta t_t\,\mathrm{softplus}(W_{\tilde a}\check h)},\ 4\,\sigma(W_s\check h)\big),\ \check h=h^{\chi_\bullet}_{t-1}
$$

**The option `fd` (unbooked; not in any first-wave setting).** In (3·r) the last clause is replaced by ET6's clause:

$$
\textbf{(fd) training draw}\qquad \epsilon_t\overset{\rm train}{=}(1-f)\operatorname{clip}\big(\mathrm{sg}\big((z^{R}_t-\hat z^{\rm act}_t)\oslash e^{\hat s_t/2}\big),\,\pm\epsilon_{\max}\big)+f\,\epsilon''_t
$$

**The other act lines under the contract** keep their filed displays: J-ct-ag is ET6's (1·ct-ag), EQ4's (2·ct-a), ET6's (3·ct-ag); J-iv-a is EQ5's (1·iv-a), (2·iv), (3·iv-a); J-ta″ is EQ2's (1·ta″), (2s), (3·ta″); J-allo-a (a fifth line under the contract, §4.5) is EU2's display.

**Order at each step** (ET4's, unchanged):
1. On a gap frame, v10.6's reference sub-step first: the line's own step on an absence row (no write, no bet, ν = 0, Δt = κ_u(Δ), ω added once to both 𝓜 and 𝓜⁰, rings and traces frozen), merged per stream; the keep tracker advanced on its aux; **her draw's past part re-formed from the sub-step's typed reader**; her pending act nulled (Proposition F, §2.6).
2. Line (1) on both seats; her mark timed by S^{χ∘}, **his by S^{χ•}**.
3. Line (2): in E and the arm, the bank's increment at t from what was held before t; 𝓜⁰ by the same recursion with every stake zero; then the table's decay (rate from his own view) and the write of moment t − 0.1 with its own keep flag.
4. The ring takes frame t's source rows (and, in the perm arm, the K + 1 member rows); the traces advance.
5. Line (3): the three views in one stacked MLP_c call; the laws; the read; the act head's draw for t + 1.

### Where-list (ET4's and ET6's hold unless amended; ▲ marks a change in this file)

**Shared (record line, E, arm)**
- r ∈ {∘ her, • him}. x^r_t = [R(y^r_t, m^r_t); m^r_t] is EQ6's (1s). E, γ, W_p, Δ, g_t, π^r_t, F_α, δ (`qc.dead_time`, phase 0a), C̄₀, γ̄, γ̄^q, ω_{ℓ,q}, κ^∅ = 0.05, o^r, L^r, B^r, ⊕, φ(τ) are EQ6's.
- **Three masks, one MLP_c** (2,240 → 256 → 128; masked LayerNorm; one weight set): 𝟏 (every entry), χ∘ (her view: zeroes every 𝓗 entry of log C at every quantity and lag, and the draw and ghost rows of the traces), χ• (his own view: his source rows × his target columns, his exposure row and column, his rows of the traces; 440 of 2,240 inputs). One stacked call on 3B rows with per-row mLN masks.
- **The rate** a^C reads h^{χ•}_{t−1}, one scalar per lag and stream (`rate_view = his`, **main by argument, §1; not a Rule-A arm** ▲, CCET3 ET4 objection 1).
- **His mark** ∅• is timed by S^{χ•} (his own-view law); hers by S^{χ∘}. His read law (his targets) stays on h = h^𝟏.
- K is `ghost_k` ∈ {1, 4} (ES6's rule: step time and a synthetic null, never loss); his outcome has 9 cells (no change, or his change of type 1…8).
- ε_t: `ActDraw.eps` (EN3's implied, clipped draw in training; one truncated-normal draw per frame live; none on a gap frame, `valid = 0`). **ε_max = 3**, one registry constant (ET6 §4), unchanged.
- ▲ **The ghost layout (K + 2; CCET2 O-1, all three critics):** ε′_{t,1…K} = `inp.ghost[..., 0:K, :]`, slot 0 the one exchangeable copy, always in the mean; **slot K the ghost bank's ghost (O10-6); slot K + 1 the fresh key** (`tc.draw_as_ghost`'s lesion on dev; `fd`'s draw ε″ if ever booked). `inp.ghost` is [B, L, K + 2, 32], counter-keyed (seed, stream, interaction, frame, slot); law per regime (clip(𝒩(0, I₃₂), ±3) in training, 𝒩(0, I₃₂) truncated at ±3 live); never rendered; zero at `valid = 0`. ET6's "ET4 may claim slot 1" is withdrawn (slot 1 is in the mean at K ≥ 2).
- **The prior tie** `tc.c0_tie = on`: C̄₀'s ghost rows ≡ its draw rows (1,520 distinct entries of 2,160). A parametrisation of the population point, not a pull level.
- m_{t−1} = ς(h^{χ∘}_{t−2}) · n_{t−1} · (1 − g); m reaches the table only.
- G_k, MLP_g, Conv_g, κ°, VIB, Π are EN3's and EQ6's.
- ▲ **The act head's start (CCET2 ET6-T1):** MLP_g's output biases for ẑ^act and ŝ are initialised at, respectively, R's pre-fit mean of her reading and the per-coordinate log-variance of her reading's residual about it (two phase-0a statistics of R's pre-fit, registered in `Family.inits`). Engineering, fixed before any run, never by loss (§4.6).

**E and the arm only** (ET4's unless marked)
- 𝓜_t, 𝓜⁰_t ∈ ℝ^64 fp64; bettor i = (her type k, trace constant ℓ or lag λ, forgetting scale κ ∈ {fast, slow}).
- θ_t: draw trace minus K-mean ghost trace; P ∈ {0,1}^{64×32}; B = tanh(B̃); s_t = 4σ(W_s ȟ); |θ| < 4, |g| < 8 nats per frame.
- c•_t his own-view null at his age, held before t, under sg; ν_t = pres•_{t−1}(1 − g_t)k4•_t; ω_i = ω_max σ(w_{ω,i}), ω_max = 19/36,000; ã_t from his own view; r_min bounds rates where the floor row asks.
- 𝓜⁰: the same recursion with every stake zero. 𝓜 = 𝓜⁰ = 0 at birth; a drain sets both to 0 whatever the pull; the bank has no population point.
- ▲ **𝓜̄ ∈ ℝ^64, one value per forgetting scale** (fast, slow), broadcast over bettors: **the measured-quantile rule** of §3.3 (CCET2 ET4-T1; CCET1 ET4-m3). Division is elementwise; the display symbol is unchanged.
- Perm arm: Λ = {δ, δ + 3, δ + 10, δ + 30}; the members ring [B, ≤ 34, K + 1, 8] fp32; the measurability clause (q reads his own view, P, B and one unordered set; nothing of her after t − λ).
- Gradient routing: L_grow reaches B̃ and W_s only; the decoder's gradient reaches B̃, W_s, W_ã and w_ω through the read and nothing upstream.
- E's read: only **his** targets read tanh((𝓜 − 𝓜⁰)/𝓜̄) ([r = •]); her targets, her code, her law, her marks and the act head never do.

**Sizes:** 27 source rows (8 draw, 8 ghost K-mean, 9 his) × 20 target columns per lag, 2,160 per stream, fp64.

---

## In words

- **What she holds on the record line.** A decayed table, per lag, of whose changes were followed by whose, beside how often each could have been seen; a clock per person. Her source rows are the change her drawn command makes and, beside it, the mean change that K never-rendered draws of the same head would have made (the ghosts). Live, her draw can reach him; the ghosts cannot.
- **What changed from ET6's J-tc-a closed.** The table forgets at a rate read from his own record, and his non-arrival is timed by what his own record predicts. Both were read from her masked view, which carries her own past draws. With the change, the draw-against-ghost counts are centred at every (pull, floor) cell and on every column of his, his mark included (Proposition C). That is ET4's H: 25 tokens shorter.
- **E and the perm arm on it.** E adds a bank of 64 running bets on his next change, staked on her draw's trace minus the ghosts' trace against his own forecast of himself, with a drift-only twin. The perm arm replaces the bet by a permutation e-value over her draw and its K ghosts. Both are read only by her forecast of him. **No crossing of either is read by anything.**
- **The contract** (ET6's AC-1 to AC-10) now binds five act lines: the record line, J-ct-ag, J-iv-a (with the Schur null), J-ta″ and J-allo-a.
- Nothing in any setting names a partner, a situation, a behaviour or a feeling.

---

## 1. Which acts line is of record, and why (by argument; never by loss; sets no switch)

**The record line is ET4's H**, written J-tc-a·h, under ET6's contract. ET6's J-tc-a closed becomes the nest `nest.tcah_tca` (the record line at `rate_view = her`, his mark from h^{χ∘}, χ• dropped from the view set ⇒ ET6's J-tc-a closed bit for bit). The reasons, all by argument:
1. **Exactness.** On ET6's J-tc-a, Proposition P is false for his mark column at every cell (CCET1 ET6-m1, ET4's finding), and needs pull off for the others. On H, Proposition C holds at every (pull, floor) cell and on every column of his (§2.3).
2. **Length.** 25 tokens shorter (917 against 942 weak).
3. **Nesting.** E (bank on) and the perm arm are the record line plus a bank: E at `tc.bank = off` is the record line; E at B = 0 is the record line plus an inert bank (𝓜 ≡ 𝓜⁰). One line serves a set with or without the bank.
4. **The contract is untouched.** The rate's reader and his mark's law move from h^χ to his own view, which lies outside 𝓗, so Lemma A's hypothesis (i) still holds (`guard.tcah_one_way`).

**What this costs.** A third view in the stacked MLP_c call (power, not validity: the table forgets without seeing her rows). CCET2 prices the record line at **10.4** data-centre GPU-h on one footing, against 10.86 for ET6's J-tc-a.

**What it is not.** It is not a level of any switch. It reads no operator row and no metric formed with 𝓗. `rate_view` stays a reported arm (`her`), printed beside main, never chosen by loss and **removed from the Rule-A arm list** (CCET3 ET4 objection 1).

---

## 2. The statements the line rests on, restated

### 2.1 The conditioning field F⁺ (CCET1 ET4-m1)

ET4 wrote F⁺_{s−1} = F_{s−1} ∨ σ(her frame s). In training ε̃_s is formed from her recorded frame s, so T1 would condition on its own argument and could not hold. **Restated:**

**F⁺_{s−1} = F_{s−1} ∨ σ(m°_s, pres°_s)**: the past, plus her validity mask and presence at s, and nothing else of her frame s.

What ê(ε) reads from frame s is exactly m°_s (her substituted frame is [sg(q̂); sg(c^z(ε)); m°_s], and the window's other frames are past). So every step of G′, C, X and P goes through with F⁺ in place of F⁺_old. The training conditions become meaningful:
- **(T1)** ε̃_s | F⁺_{s−1} ~ 𝒩(0, I₃₂): her recorded reading at s, standardised by the head's past-only prediction, is standard normal given the past, her mask and her presence. It is the head's calibration in law; `acts.implied_pit` prints its per-coordinate fit.
- **(T2)** ε̃_s ⟂ 𝒢 | F⁺_{s−1}: her recorded deviation carries no information about his record beyond the pre-draw past, her mask and her presence. T2 is H₀^d read on recorded data.

Live, the convention that the act rendered at s re-enters her inputs at s + 1 is the one the host loop implements; under it F⁺ holds nothing of the draw at s.

### 2.2 Proposition G′ (E; ET4's, with F⁺)

In E on the record line, for every parameter value, every K ≥ 1, the tie on or off, every null law c•, every bettor i and frame t, in scope S-1 to S-6 (ET4 §1.3, printed beside every E result): **live under H₀^d, and in training under T1 and T2,** E[ν_t g_{t,i} | 𝒢] ≤ −½ ν_t E[θᵀ(diag c• − c•c•ᵀ)θ | 𝒢] + O(E|θ|³) ≤ 0. The proof is ET4's four steps with F⁺ as restated: step 1 uses only that, given (F⁺_{s−1}, 𝒢), the draw and each ghost have one law, which (T1) gives in training and freshness gives live. Unchanged consequences; the G-5 label (CCES3) stays beside O10-4.

### 2.3 Proposition C (the record line; every cell, every column)

**Statement.** On the record line (and E, and the arm), with the tie on, one rate per lag and stream read from his own view, keep off and ς off, for every type k, lag ℓ and **every column y of his** (his typed changes, his mark, his exposure), live under H₀^d or in training under T1–T2:

E[C_t[draw k, y] − C_t[ghost k, y] | 𝒢] = 0 for every t, **at every (pull, floor) cell**, every gap law, after any drain.

*Proof* (ET4 §1.4, with F⁺). D_t = a^C_t D_{t−1} + m_{t−1}(b^ε − b^{ε′})_{t−1,k} y_{t−1}; the tie gives D = 0 at birth and after drains and equal relaxation targets at both pulls; a^C (his own view at pull on, r_min at pull off, κ_u(Δ) on gap sub-steps), m (a schedule fact at keep and ς off) and y (his columns; his mark timed by S^{χ•}, a function of his block) are 𝒢-measurable; step 1 of G′ centres each increment. ∎

**Outside the scope** (keep or ς above off): the draw and ghost rows also differ by her draw's effect on her own later write weights. Printed by `tc.draw_ghost_null`, not removed; label beside `keep_singular` (§9).

**Log level.** At K > 1 the draw-minus-ghost log-lift is biased negative (a spurious "her draw lowers his rate"), size ≈ ½(1 − 1/K)vW_eff/(C̄ + γ̄)², shrinking as counts grow; zero to first order at K = 1. It reaches only h; `ghost_k`'s rule bounds it.

### 2.4 Proposition P, narrowed (J-ct-ag; and ET6's J-tc-a as a nest)

**Statement (ET6's, with F⁺ and the scope narrowed per CCET1 ET6-m1 and CCET3 ruling 4).** Take frame t and lag ℓ ≥ δ; let A_t be the product of every factor applied to frame t's increment after it is formed. Suppose (a) his events at t + ℓ are independent of (ε_t, ε′_t) given F⁺_{t−1} (the total-effect null), and (b) A_t is F⁺_{t−1}-measurable. Then the draw row's and the ghost K-mean's expected count increments are equal at every lag; under the tie the prior adds equally to both. Live, for any draw law.

**Scope, now written per column:**

| Line | His columns covered | Cells |
|---|---|---|
| J-ct-ag (EQ4's act form) | every column (the line has no mark column; non-arrival is written by construction) | keep off, ς off, **pull off** (its rate reads h^χ) |
| ET6's J-tc-a closed (`nest.tcah_tca`) | **his typed-change and exposure columns only; his mark column is outside P's scope at every cell** (his mark is timed by the law at her masked view, which reads her lived frames) | keep off, ς off, pull off |
| **the record line** | every column, his mark included | **every (pull, floor) cell, by Proposition C** |

`tc.draw_ghost_null` and `ctg.draw_ghost_null` print per column; the J-tc-a nest's mark column is printed with "outside P's scope".

**An offered join, not taken:** an own-view rate for J-ct-ag would extend its P to pull on as H did for J-tc-a. EQ4's line has no his-own view; adding one changes (3·ct-ag)'s view set. Left open (§14).

### 2.5 Lemma A, strengthened (CCET1 ET6-m4)

ET6's Lemma A (one-way partition: with readers, rates, gains and her decoders outside 𝓗, every later act, reader and non-𝓗 leaf is unchanged by any perturbation of 𝓗) holds **conditional on the input stream** as filed. **Strengthened:** live, every rendered act is a function of non-𝓗 state, so the law of his responses, hence of the whole input stream, is invariant to 𝓗. **Live: unconditionally, in law. In training: conditional on the recorded stream.** This also makes `fd`'s "only h learns differently" a statement about laws live (where f ≡ 0 anyway).

Instances: the record line (ER6's eight masks plus χ•, which lies outside 𝓗: `guard.tcah_one_way`), E (bank leaves in 𝓗, read only by Π at r = •: `guard.tcae_one_way`), J-ct-ag (EQ4 §7.2's three masks), J-ta″ (EQ2 §4), J-allo-a (`source` = ∅; `own_cf` = its share field; certificate (a) only through value and tangent coverage). J-iv-a is certificate (b) with T3. **Label carried:** "one-way in the state, not in the parameters."

### 2.6 Proposition F (the gap fold; ET6's Proposition C, renamed)

ET6 named its gap-fold statement "Proposition C", which collides with ET4's count-level Proposition C now on the same line. **Renamed Proposition F**, unchanged: the folded loop (the line's own step on an absence row, merged per stream; the draw's past part re-formed and the tracker advanced on its result; her pending act nulled; then the frame step) gives the unfolded sequence's states, draws, flags and outputs on every stream. Bit-equality under deterministic kernels at equal op order and shapes (CCET2 O-3); fp32 10⁻⁵ relative for a cheaper declared sub-step.

### 2.7 Proposition X per bettor, and the bank-level bound (CCET1 ET4-m2)

**X (ET4's, with F⁺).** Live, under H₀^d, at keep off and ς off, for each bettor i at lag λ_i: E[E_{t,i} | H^{λ_i}_t] = 1 exactly, with H^λ_t = 𝒢 ∨ σ(her frames ≤ t − λ; draws and ghosts labelled at frames ≤ t − λ − 1; the set at t − λ unordered). Ville per bettor at the pure corner; the decayed Shiryaev–Roberts run-length bound at ω_i ≤ ω_max.

**Per bettor, and what a statement about the bank needs.**
- Each bettor's filtration depends only on its lag. **The 16 bettors at one lag λ share H^λ**, so their average e^{𝓜} (at the pure corner) is a test supermartingale on H^λ: a mixture on one filtration is valid.
- **Across the four lags there is no common filtration** of this kind; a statement about the whole arm needs a union bound: with α_λ = α/4 per lag, P(the lag-λ mean of e^{𝓜_i} ever reaches 1/α_λ for some λ) ≤ α.
- **Label (0 tokens):** "X's Ville bound is per bettor; within one lag the bettors' mean is valid at stopping times of that lag's filtration; across lags the bound is a union bound at α/4 per lag."
- **This bound is a statement of meaning, never a computation.** No code forms any bettor's or any mean's crossing indicator (§3.2's guard).

---

## 3. E and the perm arm on the record line

### 3.1 Labels

- **O10-4 (E, tilt):** the G-5 label, CCES3's: "a bank read when it looks large is not evidence under Proposition G′; only values at times fixed in advance carry its meaning."
- **O10-7 (the perm arm), its own label (CCET3 §3.5, verbatim):** "valid at any time: a crossing, whenever it is looked at, says only that some draw of hers moves him at a lag in Λ; it is read by nothing, triggers nothing, and no row, act, default, arm, log alarm or prompt reads a crossing event." With §2.7's per-bettor label beside it.
- **B.8's split label** (ET4's, carried): Seamless "predictive, not causal; validity relative to his own-view law"; E live "interventional evidence about the total effect of her randomised draws at fixed times, needing no calibration; never about her act as a whole, never about him beyond this engine; read only by her forecast of him"; the perm arm live "the same, valid at any stopping time of its filtration, at the lags in Λ only"; the perm arm on Seamless "no guarantee on recorded data".
- **Beside O10-4, O10-7, TC9 and S5:** "the bank is the engine's own estimate of whether his changes follow hers, close to what S5 measures on the human. S5 is judged by the accepted instrument, never by this estimate."

### 3.2 The guard: no crossing reader (CCET3 §3.5; extended to the tilt bank)

**`guard.perm_no_crossing_reader`**, in the record line's 0b group, and its companion **`guard.bank_no_crossing_reader`** for O10-4 (the same reason holds for the tilt bank: any code path reading a crossing would map evidence about her effect on him to something else):
1. No crossing indicator of any bettor, any lag mean or any bank mean is a registered output, aux key, derived leaf or log field. The dispatch scan raises on any comparison whose operand derives from 𝓜, 𝓜 − 𝓜⁰, θ, g or E_{t,i} (num.hard sites on these leaves are not registrable).
2. No log hook, harness branch, scheduler, early-stop rule, checkpoint selector or alarm reads sup 𝓜 ≥ log(1/α) or any threshold of 𝓜. **The log prints 𝓜's path, never events.**
3. The one offline evaluation that counts crossings, ET4's rule (iii-b), **runs only on the tilt bank of Setting I and of E on recorded dev and training streams**, compares against 𝓜⁰ on the same streams and changes nothing but a printed label. It is never registered for a perm-form bank and never runs on live streams (the guard checks the hook's registration list).
4. Negative control: a stub that writes a crossing flag into aux must raise.

### 3.3 The read and its saturation rule: measured quantile, both signs (CCET2 ET4-T1; CCET1 ET4-m3)

**The defect.** ET4's single fallback (𝓜̄ = 10, else 30) can still saturate: on Seamless the slow bettors barely forget within a life, so in-sample growth can carry 𝓜 − 𝓜⁰ to hundreds of nats, and then w_ω and W_ã (trained by the decoder alone) stay at initialisation. And 𝓜 − 𝓜⁰ can be large and negative under H₀^d (a bad tilt), so saturation is two-sided.

**The rule (pre-registered; engineering; by a measured magnitude, never by loss):**
1. At the 20 % gate (𝓜̄ = 10 there), log `es4.read_sat` **on both signs**: the shares of (frame, bettor) pairs with 𝓜 − 𝓜⁰ > 2𝓜̄ and with 𝓜 − 𝓜⁰ < −2𝓜̄, per forgetting scale.
2. Set **𝓜̄_κ = max(10, Q_{0.9}(|𝓜 − 𝓜⁰|))** per forgetting scale κ ∈ {fast, slow}, the 0.9-quantile over (frame, bettor of that scale) on training streams at the gate's end. Two numbers, frozen for the main run.
3. Print `es4.read_sat` at 10 and at the measured 𝓜̄ on the gate, and again at the end of the main run at the measured 𝓜̄. If the main run's two-sided share still exceeds 0.5 for a scale, print ET4's label beside every E result: "the slow (or fast) bettors' forgetting is set by initialisation where the read saturates."
4. A confirmation gate cell at the measured 𝓜̄ (0.47 data-centre GPU-h, booked beside E as a sensitivity, as ET4 booked its rerun) prints the shares; nothing is adjusted by it.

**Why this does not breach AC-9** (which forbids selecting an engineering arm by a metric formed with a her-source leaf). AC-9 is about **fit**: a held-out loss that h improves by reading 𝓗 (route O6-5). 𝓜̄ is a **magnitude statistic of an 𝓗 leaf used only to scale that same leaf's read into h**, the one reader 𝓗 already has. It selects among no arms, reads no loss, reaches no act, row, default or other reader, and is fixed once at the gate. **AC-9 is amended to say so explicitly** (§4.1); the scale is listed in the engineering registry with its rule and label. The same rule applies to Setting I.

**Centred read label (ET4's, carried):** "the centred read is a read, not the guaranteed quantity: P1′, G′ and X are statements about 𝓜 and its started terms. Its sign under H₀^d is not claimed."

### 3.4 What E and the arm add, what they cost, and why main stays the tilt

ET4 §2.3 holds: the tilt form is the only one with a guarantee on the data it is trained and selected on (P1′ under a calibrated own-view null); the perm form's guarantee exists live only, at four lags. **Neither is chosen by a loss**; `bank_form` and `bank_read` are reported side by side at gate scale, never pooled, never selected by L_pred.

---

## 4. The contract, amended: five act lines

### 4.1 AC-1 to AC-10 (ET6's, with these amendments ▲)

| # | Item | Amendment in this file |
|---|---|---|
| AC-1 | one act head (EN3's, ≈ 0.66 M) | ▲ binds five lines; `acts.head_same_form` covers five heads, J-allo-a's included (CCET2 §2.6) |
| AC-2 | one draw record (`ActDraw`) | — |
| AC-3 | one noise law, ε_max = 3 | ▲ the calibration-gated head start and print gate (§4.6) |
| AC-4 | one ghost tensor | ▲ **K_g = K + 2**: slots 0…K − 1 the mean (slot 0 exchangeable), K the ghost bank, K + 1 the fresh key; `acts.ghost_slots_disjoint` at every K the registry allows |
| AC-5 | one gap rule | ▲ statement renamed **Proposition F**; v10.6's hook name `SecondBase.gap_substep` on the map path (CCET2 item 6); absence rows freeze every ring and FIFO, the members ring included |
| AC-6 | one guard | ▲ `guard.act_reader` **v3** (one name, CCET2); value coverage over each line's declared `max_delay` (§11); declared slices with the class lattice (§11) |
| AC-7 | no inherited estimate of her effect on him | ▲ J-iv-a by the **Schur null** (§4.3); J-allo-a: vacuous (no population point holds her-draw rows); J-ta″: labelled, with the L27 sentence (§5) |
| AC-8 | one route registry | ▲ adds O10-4 … O10-7 on the record line (E, arm) and J-allo-a's O8-4, O8-5 |
| AC-9 | one evaluation rule | ▲ **clause added:** "a metric of fit formed with 𝓗 never selects an arm; a magnitude statistic of an 𝓗 leaf may set a scale of that leaf's own read into h only, once, by a pre-registered rule (§3.3); training-time placebo prints are reported only after the calibration gate (§4.6)" |
| AC-10 | one lineage rule | — |

### 4.2 J-ct-ag (EQ4's act form)

ET6's §3.2 holds: `ctg.draw_form = ghost` by argument (exact for any draw law, same state size, 12 tokens shorter than EQ4's share form); `ctg.c0_tie = on`; route O5-10; `nest.eq4_ctga`. Proposition P with §2.4's scope (every column, pull off). **J-ct-a-c** (the centred alternative, not booked) now takes **64 Gauss–Hermite nodes throughout** (CCET1 ET6-m3: ET6's 40-node accuracy is about 2.5× optimistic at s = 4; 64 nodes give ≈ 1.2·10⁻³ at s = 8 on CCET1's grid; the cost is trivial), with normalised weights ϖ_j = w_j/√π and the moment-matched scale ζ_j = √(2v)·x_j per regime. **Label:** "for units dominated by a few coordinates the projection of a truncated draw is not Gaussian, so the moment match removes truncation bias only to second order." `ctg.centre_scale` logs the share of units with s > 4, read by nothing.

### 4.3 J-iv-a with the Schur null (CCET1 ET6-m2)

**The defect in ET6's zero form.** Zeroing the cross-blocks between her key block (∘) and the rest (ρ: his outcomes y and his keys •) moves the population's her → him association into his-key coefficients wherever her keys covary with his (omitted-variable transfer), and changes her code's birth maps from D − BᵀA⁻¹B to D.

**The Schur null (0 tokens; a parameter-only function of S₀ in the where-list):**

S₀′ = blockdiag( S₀^{∘∘}, S₀^{ρρ} − S₀^{ρ∘}(S₀^{∘∘})⁻¹S₀^{∘ρ} ),

with the same regularised inverse that ER6's T3 Schur prior forms. Facts:
- **PSD** (a Schur complement of a PSD matrix, beside a PSD block).
- **Her columns of the joint Γ are born at 0**, relax toward 0 at pull on, and return to 0 after a drain: formed in this life only, at every cell.
- **His-key coefficients at birth are the partial ones** (his keys' coefficients in the joint population regression), so nothing of her → him is transferred into them. *Private check (schur.py, random PSD, not evidence):* partial and Schur-born coefficients agree to 1.3·10⁻¹⁶; the zero form's differ by 0.36.
- **T3 untouched:** the Schur complement of S₀′ with respect to her block is S₀^{ρρ} − S₀^{ρ∘}(S₀^{∘∘})⁻¹S₀^{∘ρ}, ER6's. So her code's maps at birth equal EQ5's in exact arithmetic (`nest.eq5_jiva_code`, fp64, 10⁻¹² relative).
- **Configuration:** `iv.prior_her_null ∈ {schur (main), zero (printed for comparison), off (= `nest.eq5_jiva`)}`. Engineering by argument; **never moved by `iv.prior_null_cost` or any loss** (CCET3 ruling 2; the never-list).

**Labels beside the joint (pull, floor) row (CCET3 ruling 2, completed):**
- "on the influence line with acts, the population point holds no her-key coefficient: her influence on him is estimated from this life only, at every cell; the population's his-side moments are kept, partialled on her keys";
- "on her-key columns pull on and pull off coincide (n.s.): both relax toward no association, so no estimate of her influence is inherited; printed per cell".

**Memory (CCET2 ET6-T2):** step 1 (Z recomputed from the saved Cholesky factor) on by default; `expandable_segments` on in phase 0a; **fallback step 2 (10-frame segments, values bit-equal, ≈ +8 % time) fires automatically when device-level headroom reads below 2.5 GiB over the first 50 steps**; step 3 (fp32 moments, labelled, never pooled) only after step 2. Printed per card; never by loss.

### 4.4 J-ta″

ET6 §3.4 holds: the reference sub-step is `map_step` on the absence row (now called through v10.6's `SecondBase.gap_substep`; `forget` stays the per-frame decay); `ta.gap_redraw`, `ta.gap_reenter_masked`. No ghost, no `fd`. W₀•'s inherited association is labelled (§5).

### 4.5 J-allo-a, a fifth line under the contract (CCET2 §2.6)

EU2 owns its display and its body law; this file only brings it under AC-1 to AC-10: one head class (`acts.head_same_form`), one draw record with its twin at the same ε (`acts.twin_same_draw`), ε_max = 3, the calibration-gated start, AC-5's gap rule (its draw re-formed after the sub-step; rings frozen on the absence row), certificate (a) through value and tangent coverage with `source` = ∅ and `own_cf` = {the share field} (O8-4), the twin code O8-5. **AC-7 is vacuous** for it: no population point holds rows indexed by her draw. It holds no estimate of her effect on him; his realised responses enter as data (`realised`).

### 4.6 ε_max's calibration-gated head start (CCET2 ET6-T1)

**The defect.** If ŝ starts below the log-variance of her recorded residual, the implied ε sits at ±3 on many coordinates early; the clipped-normal ghost then does not match the implied draw, and the training-time placebo statements (exact only where the head is calibrated in law) do not hold.

**Repair (engineering, before any run, never by loss):**
- initialise MLP_g's ẑ^act output bias at R's pre-fit mean of her reading and its ŝ output bias at the per-coordinate log-variance of her reading's residual about that mean (phase-0a statistics; `Family.inits`; `acts.head_init_matches_prefit`);
- print `en3.eps_clamp` (the clipped share per coordinate, against 2Φ̄(3) = 0.27 %) every 1,000 steps;
- **`acts.placebo_after_calib`:** every training-time placebo print (`tc.draw_ghost_null` and `ctg.draw_ghost_null` on training streams, `es4.growth_null`'s training-regime print, the bank's growth on implied draws, `acts.implied_pit`) is reported only from the first step at which the clip share is within 2× of 0.27 % on every coordinate group (0.135 %–0.54 %), and is marked with that step. The gate reads her own implied draw only, never 𝓗.

ε_max = 3 itself is unchanged (ET6 §4; CCET1 reproduced every constant).

### 4.7 `fd`, left unbooked

The option is written (the (fd) clause, +11 in its own setting) and **not booked**: no gate cell, no adder. ET6's label stands verbatim. **Condition added (CCET3 ruling 1):** if any later report books it, its label is printed in the operator's context note beside `seek.forecast`; it is never adopted by Rule A, a gate cell or a score. One name with v10.6 (`acts.train_draw ∈ {implied, fresh}`, `fresh_flag` per interaction). Refused for J-iv-a, J-ta″ and J-allo-a (a fresh draw would change her code or her own body's record).

---

## 5. `seek.forecast`, L27 and `omission.stings`: placement sentences, nothing decided

**The common sentence (CCET3 ruling 3, repaired):** "On each act line, an estimate of how her randomised act moves him is part of her state. It is read only by her model of him, never by her code, her act head, her law, her marks, the state's rates, gain or keep flag, a row, a loss, a default, or the selection rule of any engineering arm. No act reads it, nor anything formed with it. No act is chosen by it. **Under the contract it is formed in this life only, except on J-ta″, whose resting network for him (W₀•) holds the population's association of both persons' contexts with his futures (inherited, read only by his code; labelled).**"

**Per line:** the record line: the draw-minus-ghost contrast in 𝓗, read by h (certificate (a); O7-9, O7-12). E: also the bank, read only by Π at his targets (O10-4); the arm: the perm bank (O10-7). J-ct-ag: the same in event-count form (O5-8, O5-10). J-iv-a: the joint Γ's her columns, born at 0 under the Schur null, read by his code and the linear forecast term (O6-12), never by her code (certificate (b), T3). J-ta″: his network W•, read by his code (certificate (a)), with W₀•'s inherited association labelled. J-allo-a: no estimate held; his realised responses are data.

**What the numbers mean, and what they do not decide.** G′, C, P and X are statements of what the numbers mean, never levels. Live, E's bank and the perm bank are estimates of exactly the kind "on" would need; every guard (certificates (a) and (b), `guard.tcae_one_way`, `guard.er3_grow_no_act`, the crossing guards of §3.2, the lineage taints) keeps them from any act, row, default and arm-selection rule. **The guards are broader than "off" and decide nothing.** "On" is not representable on any line (no function maps a candidate act to an estimate of its effect). The record's "off" (the interventional direct effect with his responses at their law) is held in no state and computed, if at all, on validation only, read by nothing. **Nothing decides `seek.forecast`.**

**L27 (the sentence naming J-ta″'s inherited association):** "L27 has no place on any act line. No row, level, loss or default values her acts by any estimate in 𝓗, by the bank, by the perm bank or by any crossing; the one inherited association on the act lines, J-ta″'s W₀•, is read only by his code and values nothing." **Nothing decides L27.**

**`omission.stings`:** on the record line (and E, the arm) his non-arrival is timed by **his own-view law** S^{χ•}: "under the acts line of record his non-arrival is timed by what his own record predicts; results are never pooled with ET6's J-tc-a's mark (timed by the law at her masked view, which reads her lived frames) or with any other family's row." Off = no timed mark (untimed non-arrival enters as exposure). The bank and the perm bank pay on his no-change at every level (not separable); `types_given_change` is offered, never a level, and **never reported against `omission.stings`** (CCET3 ruling 2 on ET4). J-ct-ag: written by construction (n.s.); J-iv-a: n.s.; J-ta″: not separable. Her draw and ghost rows and her own non-arrival are hers, outside the switch. **Nothing decides `omission.stings`.**

---

## 6. Training data and objective

**Data.** Seamless Interaction `official_split = train`, both people per 100-ms window through the harness's session cache and iterator over training/data/loader.py's features (65 per person: face and head 55, voice 9, word emissions 1; validity per window), after v10.6's one offline input stage (V2.pk-d, before R's pre-fit). Lives of 4–40 interactions; gaps by the harness's synthetic law ("shape in Δt set by construction; only the carry is scored"); chunks L = 600 at B = 64 plus 7·B pair rows. Each seat is "her" in turn. On Seamless her changes and implied draws are a recorded person's (label). Selection on `eval_disjoint` dev; tests on `eval_disjoint` test and `v3_split` test. No data was opened for this file.

**Objective, the record line:**

L = Σ_r NLL(features^r_{t+τ} | μ^r_t(τ), σ^{2r}_t(τ)) + λ_time [L_time°(S^{χ∘}) + ½ L_time•(S•) + ½ L_time•(S^{χ•})] + L_type + λ_pair L_pair + β_VIB KL + L_self

**E and the arm:** + λ_G L_grow, with L_grow = −mean over his frames and the 64 bettors of ν_t g_{t,i} (arm: ν_t log E_{t,i}); gradient to B̃ and W_s only (GROW on his recorded outcomes). **Other lines:** each line's own, unchanged (ET6 §10). L_self, the likelihood of her own recorded command, reaches only the act head, whose input is under sg.

**Why this objective gives her state what the Principles ask.**
- **P1, P2:** continuous features of both people through her own body map; learned change, types, timing; no label anywhere.
- **P3:** she reads him only through her R; `strong` live with D19 in EN2's form; `complete` booked beside it, labelled broader. Nothing bounds mirroring (D171).
- **P4:** Claude reads no state; the export is v10's, from code°, which reads h^{χ∘} only.
- **P6:** no term rewards his expressions. L_grow is a log-likelihood ratio of his recorded outcomes and pays as much for predicting that he will not change as that he will. Her act head reproduces her own commands. No estimate of her effect on him is read by any act.
- **Living with, persistence:** the table and the bank's slow scale carry what was learned about this partner across turns and days on the absence clock; under the tie and the Schur null every estimate of her effect on him is formed in this life only (except J-ta″'s labelled W₀•).
- **The dyad as one system:** the table holds, per lag, whose changes follow whose; E's bank holds, per kind of her change and time scale, how strongly his next changes depend on her draws beyond his own record.
- **Learned, not derived:** no behavioural law is written; the change map, the table, the laws, the act head and the bettors are trained; the martingale, permutation, tie and Schur forms are statistical primitives and parametrisations with no behavioural content.

**Train against live (label, ET4's and ET6's):** "on Seamless the draw rows are her recorded changes as the act head reconstructs them and the ghost rows are K draws of the head's law under the training regime's clipped law; their contrast is her recorded unexpected change against a Monte-Carlo compensator, centred only under T1 (and T2 for his columns): a proxy, not a placebo. Live, the draw is randomised. G′, C and X hold for every parameter value, so training on implied draws can change their power live, never their sign under H₀^d."

---

## 7. Every objection from the ET critics against ET4 and ET6, with its repair and where it sits

No serious objection was filed against ET4 or ET6. Items on the code base proper (CCET1 ET1-S1; CCET2 O-2 to O-4) are EU1's; the interface this line needs from them is in §11.

| # | Critic, objection | Repair | Where |
|---|---|---|---|
| 1 | CCET1 ET4-m1: F⁺ holds "her frame s", so T1 is unsatisfiable as worded | F⁺_{s−1} = F_{s−1} ∨ σ(m°_s, pres°_s); G′, C, X and P restated; T1, T2 meaningful | §2.1–2.4, 2.7 |
| 2 | CCET1 ET4-m2: X is per bettor | label; within a lag the bettors' mean is valid on one filtration; across lags a union bound at α/4; the bound is a statement, never computed | §2.7; §3.2 |
| 3 | CCET1 ET4-m3: saturation is two-sided | `es4.read_sat` on both signs; the measured rule uses |𝓜 − 𝓜⁰| | §3.3 |
| 4 | CCET2 ET4-T1: the single fallback can still saturate | 𝓜̄ per forgetting scale = max(10, 0.9-quantile of |𝓜 − 𝓜⁰|) at the gate; printed at 10 and measured, at the gate and the main run's end; label where the share still exceeds 0.5; AC-9 clause | §3.3; §4.1 |
| 5 | CCET2 ET4-T2: the arm needs the members ring and O10-7 in v10.6 | interface items I-7, I-8 | §11 |
| 6 | CCET2 O-1 (ET4's layout, all three critics) | K_g = K + 2 with fixed claims; ET6's "slot 1" withdrawn | where-list; AC-4; §11 |
| 7 | CCET2 O-6: ET4 booked sensitivities inside central figures | one footing: record line 10.4, E 15.2, I 13.0; `ghost_k` cell and the confirmation gate beside | §10.4 |
| 8 | CCET3 ET4 objection 1: `rate_view` both Rule-A arm and engineering | removed from Rule-A arms; reported arm, never by loss; main `his` by argument | §1; §8 |
| 9 | CCET3 ET4 objection 2: "I earns a wave slot" reads as set selection | "printed as run-ready if …; whether it joins any set or wave is the operator's", for I, E and the record line | §8 |
| 10 | CCET3 §3.5: the perm arm needs its own label and a guard | O10-7's label verbatim; `guard.perm_no_crossing_reader`, extended to O10-4 as `guard.bank_no_crossing_reader`; (iii-b) confined to tilt banks on recorded streams | §3.1–3.2 |
| 11 | CCET3 ruling 2 (ET4): `types_given_change` | "never reported against `omission.stings`" | §5 |
| 12 | CCET1 ET6-m1; CCET3 ruling 4: Proposition P false for his mark column | **ET4's H taken as the acts line of record** (Proposition C at every cell and column); P narrowed per column for J-ct-ag and the J-tc-a nest | §1; §2.3–2.4 |
| 13 | CCET1 ET6-m2: the zero null moves the association and changes her code's birth maps | **Schur null** `iv.prior_her_null = schur`; PSD; her columns born at 0; partial his-key coefficients; T3 and her code's birth maps = EQ5's; `zero` printed for comparison; `nest.eq5_jiva_code` | §4.3 |
| 14 | CCET1 ET6-m3: 40 nodes ≈ 2.5× optimistic at s = 4 | 64 nodes throughout J-ct-a-c; non-Gaussian projection label; `ctg.centre_scale` at s > 4 | §4.2 |
| 15 | CCET1 ET6-m4: Lemma A can be strengthened | "live, unconditionally in law; in training, conditional on the recorded stream" | §2.5 |
| 16 | CCET2 ET6-T1: an uncalibrated head makes ε_max bind | head start at R's pre-fit statistics; `en3.eps_clamp` per 1,000 steps; `acts.placebo_after_calib` | §4.6 |
| 17 | CCET2 ET6-T2: EQ5's first gate thin at device level | `expandable_segments`; automatic step 2 below 2.5 GiB over 50 steps | §4.3 |
| 18 | CCET2 ET6-T3: J-ta″ and J-ct-ag κ̂ off the footing | 1.34 / 1.85 and ≈ 1.16 / 1.51; all prices on CCET2 §3's κ̂ | §10.4 |
| 19 | CCET2 §2.6: J-allo-a under no contract | a fifth line under AC-1 to AC-10; AC-7 vacuous | §4.5 |
| 20 | CCET3 ruling 1: `fd` | unbooked; any booking prints its label beside `seek.forecast`; never by data | §4.7 |
| 21 | CCET3 ruling 2: the null prior makes pull on and off coincide on her columns | label beside the joint row, per cell; never moved by its cost | §4.3; §9 |
| 22 | CCET3 ruling 3: the common sentence overclaims for J-ta″ | repaired verbatim; the L27 sentence names W₀• | §5 |
| 23 | CCET2 §1.2 (ET4 I-1, I-10; ET6 I-3…I-11): family items, registries, nests | `tcah` as the record alias; `bank_form`, `bank_read`; ε_max; one `fd` name; O5-10; ctg and iv registries; nests | §11 |
| 24 | CCET2 §1.2 (ET6 AC-6): v2 against v3 | one name, `guard.act_reader` v3 | AC-6 |
| 25 | CCET2 item 6: the gap hook's name | `SecondBase.gap_substep` on J-ta″'s map path; `forget` per-frame | §4.4 |
| 26 | CCET2 O-4: raw comparisons in the filed steps | the record line's three hard sites routed through `num.hard` (`chg`, `mark`, `keep`); gap-bit comparisons exempt | §10.1; §11 |
| 27 | (found here) ET6's "Proposition C" (gap fold) collides with ET4's Proposition C on one line | renamed Proposition F | §2.6 |
| 28 | (found here) rule (iii-b) counts crossings, which the perm arm must never expose | confined to tilt banks on recorded streams, offline, label only; registered hook list checked | §3.2 |
| 29 | (found here) AC-9 as worded forbids the measured-scale rule | AC-9's clause distinguishes a fit metric (forbidden) from a magnitude scale of an 𝓗 leaf's own read (allowed once, pre-registered) | §3.3; §4.1 |

---

## 8. Arms, engineering, baselines, decision rules, ablation predictions

**Reported arms** (gate scale; never pooled; **never chosen by L_pred**): `rate_view = her`; `bank_form` ∈ {tilt (main), perm}; `bank_read` ∈ {centred (main), raw}; λ_G = 0; `iv.prior_her_null = zero`. **Offered, never chosen, never a level:** `bank_outcome = types_given_change`. **Rule-A arms** (held-out L_pred, cells never pooled, K4 flip check): `grow_upstream` ∈ {off, on} (lineage-tainted) and EQ6's; nothing on 𝓗's construction.

**Engineering registry (never by loss, never operator rows):** ε_max = 3; the K + 2 slot layout and the law per regime; `ghost_k` and its rule; `tc.c0_tie`, `ctg.c0_tie`; `ctg.draw_form = ghost`; `iv.prior_her_null = schur`; GH constants (64 nodes, ϖ = w/√π, ζ per regime); ω_max = 19/36,000; 𝓜̄'s measured rule; Λ; α and log 20 (the reading only); the bet cap 4; J = 64; the ½ weights; the probe's shift (≥ 60 s); the head-start inits; the calibration gate's band; EQ5's memory order; `fd` (option, unbooked).

**Baselines** (same cleaned inputs, `fair.same_inputs`): ET6's J-tc-a closed (`nest.tcah_tca`) for the record line; ES4's E-ES1′ (the record line + `free64` fed by the draw-minus-ghost trace, equal state and views) for E; EQ6 main; J-tc-inn; each other line's host without acts; the harness's GRU, Mamba-2 and GDN at ≈ 1.5 M (≈ 2.1 M beside E); the GRU with a cloglog hazard head.

**Decision rules (fixed before training; wording per CCET3 objection 2):**
1. **The record line is printed as run-ready if** (i) its L_pred is within one seed SD of ET6's J-tc-a closed and (ii) `et4.count_null_pull_on` and `guard.tcah_one_way` pass in phase 0b. Whether it joins any set or wave is the operator's.
2. **E is printed as run-ready if** (i) its L_pred is within one seed SD of the record line's; (ii) `guard.act_reader` (a) v3, `guard.tcae_one_way`, `es4.growth_null`, `et4.perm_exact`, `es4.his_view_blind`, both crossing guards pass; (iii) rule (iii-a) and (iii-b) hold on Seamless's implied draws after the calibration gate. Live, nothing is decided: the draw bank, the ghost bank and (if run) the perm bank are printed side by side.
3. **I is printed as run-ready if** ET4's conditions hold; whether it joins any set is the operator's.
4. Decisive negatives (E-ES1′, ES1′, ES1″) are printed if they hold.

**Ablation predictions** (Principle 5; written before anything is built):
1. **Record against J-tc-a closed (synthetic loop, β = 0):** at pull on, the record line's draw-minus-ghost counts are centred on every column of his; ET6's J-tc-a shows a residual on every column at pull on and on his mark column at pull off.
2. **F⁺ (synthetic calibrated head):** with T1 true in the restated form, `es4.growth_null`'s training print is ≤ 0 within its interval; conditioning on her reading at s makes the print undefined (the negative control raises).
3. **Saturation rule:** on synthetic lives with an in-sample growth of 0.01 nat per frame, the slow bettors' read saturates at 𝓜̄ = 10 and 30 and does not at the measured scale; the gradients to w_ω and W_ã are non-zero only at the measured scale.
4. **Schur against zero (synthetic population whose her keys predict him and covary with his keys):** under `schur` his-key coefficients at birth equal the joint partial ones and her code's birth maps equal EQ5's; under `zero` his-key coefficients absorb the her-key association. His early-life NLL on Seamless differs from `off` by less than the seed spread (`iv.prior_null_cost`, printed).
5. **Head start:** at the filed initialisation the clip share exceeds 0.54 % for the first steps; at the pre-fit initialisation it starts within the band.
6. **Crossing guard:** a stub that writes a crossing flag into aux, or registers (iii-b) for a perm bank, raises.
7. ET4's 8–12 and ET6's 1–6 stand (ET6's 6 now at 64 against 20 nodes).

---

## 9. Settings rows ([P-EU3]'s column; placement facts; no switch decided; no default labelled chosen)

(n.r. = not representable; n.s. = not separable; every n.r. or n.s. cell is not drawn and is printed.)

| Switch or row | Record line J-tc-a·h | E and the perm arm on it | J-ct-ag | J-iv-a (Schur null) | J-ta″ | J-allo-a (contract only; EU2's cells) |
|---|---|---|---|---|---|---|
| **No-place list** (`hostile.binds`, `bond.any`, `detach`, `letgo.operator`, L25, L27, `protest.valued`, `disclose.valued`, `attn.feeds`, `ache.ages`, guests' templates) | no place; no row reads C's draw or ghost rows, h or any contrast; nothing releases | no place; no row reads the bank, the perm bank or any crossing | no place | no place; no row reads Γ or Γ♭ | no place | EU2's |
| **`seek.forecast`; L27** | §5's sentence; certificate (a); O7-9…O7-12; formed in this life only (tie); "on" n.r.; the record's "off" held in no state; guards broader than off. **Nothing decided.** L27: no place | + O10-4 (G-5 label), O10-5, O10-6, O10-7 (its own label); both crossing guards; G′, C, X statements of meaning, never levels. **Nothing decided** | the same, event-count form; O5-8, O5-10 | certificate (b), T3; her columns born at 0; B4′, B4″ prices never live with acts. **Nothing decided** | certificate (a); **W₀•'s inherited association named (§5)**. **Nothing decided** | no estimate held; his responses data |
| **`omission.stings`** | his mark timed by his own-view law; off = no timed mark; never pooled with ET6's J-tc-a's mark; her rows outside. **Nothing decided** | the same; the banks pay on his no-change at every level (n.s.); `types_given_change` offered, never a level, never reported against this switch | written by construction (n.s.) | n.s. | n.s. | EU2's |
| `self_nonarrival` | her timed mark from h^{χ∘} | the same | — | — | — | — |
| **Joint (pull, floor) row; prior pull** | every cell; birth at C̄₀ at either pull; **C at every cell**; label: "under the tie, at pull on her draw-against-ghost contrast relaxes toward none, not toward the population's; the population's her → him contingency is held in both rows equally, so her forecast of him at birth keeps it" | the same; G′ and X at every cell; the bank has no population point: "evidence is never inherited" | the same label for `ctg.c0_tie`; P at pull off only | **both labels of §4.3, per cell** (pull on and off coincide on her-key columns, n.s.) | (off, > 0) n.s.; W₀•'s label | EU2's |
| **Permanence floor** | r_min clamps the rate; C at every floor | r_min clamps the rate and ã; any ã ≤ 1 keeps P1′, G′, C, X | sets a rate only | the same | the same | EU2's |
| **`own.time`** | clock {raw; warped; stopped} reaches the rate via κ_u(Δ); absence flow: only fades (toward C̄₀ tied) | only fades (bank and twin toward log ω) | only fades; "moves" n.r. | "moves" advances the key ring; "only fades" holds it | only fades; "moves" n.r. | EU2's |
| **`mourn.drains`, `drain_scope`, `partner_maps`** | C → C̄₀ whatever the pull; under the tie a drain zeroes the contrast; scopes {whole; his quadrants with draw and ghost rows onto him} | 𝓜, 𝓜⁰ → 0, rings emptied; both scopes drain the bank; each drain adds ≤ 1 to P1′'s and X's bounds | C → C₀; the contrast zeroed | toward S₀′; a full drain zeroes the joint Γ's her columns | toward W₀; "a drain of his network only does not reach her acts" | EU2's |
| **Singular evening; `keep_singular`; keep criterion** | G5: a frame's mass × n, the ghost row a K-mean ≤ 1. **Label: "at keep or ς levels above off the draw and ghost rows also differ by her draw's effect on her own later weights; printed, not removed"**; C at keep and ς off. No level chosen | the bank has no write weight (≤ 8 nats per frame at every level); residual printed | the same label (and at pull on) | EQ5's G5 line | EQ2's G5 per arm | EU2's |
| **Erasing or overlaying; `cause_birth`; `write_depth`** | erase only, by decay; no place | erase only | erase only | erase only; n.r. | erase only; n.r. | EU2's |
| **ϑ_N** | no site | no site | no site | no site (warning) | no site (warning) | EU2's site |
| **K4, readings, shares; K4b; K9/Q36; `send_snippets`; habit exponents** | K4 at (0.4, 0.2, 0.4), word clause at 1, (iii) two forms, on the kept columns per vendor; the others no place | ν carries his whole-seat `k4_write` | as EQ4 | as EQ5 | as EQ2 | EU2's |
| **Principle 3; D171; D19** | `strong` live, `complete` booked beside it, labelled broader; `p3.her_state[eu3_r]`; nothing bounds mirroring; D19-tc evaluation, read by nothing | doors pinned for E and the arm | as EQ4 | as EQ5 | as EQ2 | EU2's |
| **Drawing** | n.r./n.s. cells not drawn; never pooled across lines or `tc.source` | the same; `bank_form` never pooled | the same | the same | the same | EU2's |
| **Engineering this file fixes (never rows, never Rule A on 𝓗)** | the line of record by argument; ε_max = 3; K + 2 layout; `ghost_k` and its rule ("the synthetic null is an acceptance test of the numerics, not evidence about any behaviour"); `tc.c0_tie`; head start; `fd` unbooked | 𝓜̄'s measured rule; Λ; ω_max; `bank_form`, `bank_read` reported | `ctg.draw_form`; `ctg.c0_tie`; 64 nodes (J-ct-a-c) | `iv.prior_her_null = schur`; memory order | `gap_substep` on the map path | the contract only |

**Not switches** (labelled so): every engineering entry above; `rate_view`; `null_view`; `bank_outcome` (an offered form); δ and the input stage (measurements).

---

## 10. Implementable directly

### 10.1 Forward pass: the record line, with E and the perm arm on run-level flags (`Family.step` on v10.6; 30 lines from `def` to `return`)

```python
def tcar_step(inp, sch, st, W, cfg):                                      # J-tc-a·h, the acts line of record; cfg.bank in {off, tilt, perm}. v10.6 runs W.gap_substep first, re-forms the draw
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
    lC = log(C + W.gbar()).float(); h, hx, hb1 = W.views(lC, W.contrast(lC), b1, (W.ONE, W.CHI_O, W.CHI_B))   # one MLP_c call on 3B rows
    lawx1, lawo1, law1 = W.law(hx.float()), W.law(hb1.float()), W.law(h.float())          # hers; his own view (mark, rate, null); his read
    rd = tanh((Mw - M0).float() / W.Mbar_per_scale()) if cfg.bank != 'off' else None   # measured scale per forgetting scale; his targets only
    mu, var, cd_her = W.read((hx, h), rd, xb[:B], (lawx1, law1), s1, inp.tau, inp.seat, p3.kappa(inp.kappa, inp.u))
    buf = ((1 - sch.gap) * W.sing(hx, inp.u), b, chi, e, xe[:B])          # gain from h^chi_o; moment t written at t + 0.1 with its own keep flag (hard site 'keep' in W.keep)
    return (cd_her, mu, var, dict(eps=eps[:B].detach(), na=na, s=s, xb=xb[:B], lawp=lawm, mu01_her=W.mu01_her(hx, xb[:B], lawx1), rd=inp.rd_index, P=P, M0=M0)), (C, Mw, M0, ring, b1, chi1, xb, s1, win, lawx1, lawo1, hb1, buf, inp.pres[:B], P)
```

Notes:
- **Predictability:** the bank's increment uses `b` (traces through t − δ, before this frame's advance), `hb` (his own view at t − 1), `lawo` and `pprev`: F_{t−1}-measurable. `M0` reads only ω, `la` and the gap schedule.
- **`W.bet('perm', …)`** is ET4's three lines (members at t − λ from the ring; per-bettor, member and cell log-q; the log e-value); nothing of hers after t − λ enters.
- **Hard sites** `chg`, `mark` and `keep` go through `num.hard`; the gap bit and Δ comparisons are input-only and exempt (CCET2 O-4).
- In `score`: L_grow = −(ν ⊙ g).mean() with every input of θ (or log q) other than B̃ and W_s detached. At `bank = off` the function is ET4's H; `nest.eu3_et4H` checks it bit for bit.
- The act is rendered by ET6's `act_family_loop` (§9.1 of ET6; v10.6's per-frame host loop), which forms the past part for t + 1 from `cd_her`'s masked reader.

### 10.2 Training recipe

ET4's and ET6's: AdamW, lr ∈ {3·10⁻⁴, 10⁻³} at the gate, cosine to 10 %, clip 1.0; fp64 for C, the decay, log-survivals, c• before its cast, 𝓜 and 𝓜⁰; fp32 for the laws, the decoder, θ, g and the members ring; bf16 for MLP_c's and E's bodies; TF32 off. B = 64 plus 7·B pair rows; L = 600; state carried and detached; C, 𝓜, 𝓜⁰ checkpointed every 50 frames. One epoch; the K4 phase in the last 20 %. The record line and E train from scratch (taints). Run order: phase 0a (input stage, R's pre-fit, **the head-start statistics**, `qc.dead_time`, readings cache, κ̂ per block); phase 0b (the contract group, the record line's group, E's group, the J-ct-ag, J-iv-a, J-ta″ groups); the gate (20 % runs; **`es4.read_sat` two-sided and 𝓜̄'s quantile read here**); freeze; main.

### 10.3 Phase-0b tests (synthetic tensors; acceptance tests of the numerics, not tuned on, not evidence about any behaviour)

- **Contract group (once per set holding any act line):** `guard.act_reader` v3 with tangent and value coverage over each line's `max_delay`; `guard.realised_paths`; `guard.leaf_pure` on the declared slices; `num.sg_transparent_jvp`; `guard.act_draw_no_future`; `acts.implied_eps_scope`; `acts.head_same_form` (five heads); `en3.eps_clamp`; `acts.eps_max_one_constant`; **`acts.head_init_matches_prefit`**; `acts.ghost_iid` per slot; `acts.ghost_replay_exact`; `acts.ghost_law_matches_draw`; **`acts.ghost_slots_disjoint` at K ∈ {1, 4}**; `slot.conform.gap_fold` with `acts.gap_redraw`; `slot.conform.absence_freezes_rings`; `slot.conform.routes`; `rows.no_place`; `guard.eval_unread`; `guard.lineage_*`; `mem.reserved`.
- **The record line:** `guard.tcah_one_way` (χ• outside 𝓗); `et4.count_null_pull_on` at every (pull, floor) cell at keep and ς off, every column of his including his mark, by exact enumeration, with its negative controls (`rate_view = her` at pull on; his mark from S^χ); `tc.draw_ghost_null` per column at keep levels (print); `tc.nonneg_counts`; `p3.her_state[eu3_r]`; `num.stack_views_equal`; `nest.eu3_et4H`; `nest.tcah_tca`; `nest.er6_tca`.
- **E and the arm:** ET4's `es4.omega_cap`, `es4.growth_null` (K ∈ {1, 4}, both regimes, training regime with a synthetic calibrated head under the restated T1), `es4.his_view_blind`, `guard.tcae_one_way`, `guard.er3_grow_no_act`, `es4.read_bank_his_only`, `et4.m0_twin`, `et4.slot_layout` (K + 2), `et4.perm_exact` with its leaky-q control, **`guard.perm_no_crossing_reader`**, **`guard.bank_no_crossing_reader`**, `nest.es4_E`.
- **J-ct-ag:** ET6's group; `ctg.draw_ghost_null` per column; J-ct-a-c only if booked: `ctg.gh_weights_sum`, `ctg.gh_scale_regime`, `ctg.gh_nodes_64`, `ctg.centre_bias`.
- **J-iv-a:** ET6's group with **`iv.prior_her_null_schur`** (PSD; T3 passes; her columns zero at birth and after a full drain; his-key coefficients equal the joint partial ones), **`nest.eq5_jiva_code`** (code° at birth equal to EQ5's, fp64 10⁻¹²), `nest.eq5_jiva`, `iv.z_recompute_equal`, `mem.step2_auto`.
- **J-ta″:** ET6's group, `ta.gap_redraw` through `gap_substep`.
- Every bit-for-bit test runs under deterministic kernels at equal shapes; batch-shape comparisons at 10⁻⁶ relative fp32 (CCET2 O-3).

### 10.4 Shapes, parameters, cost, memory, GPU-hours (κ̂ on CCET2 §3's one footing)

**Parameters** (strong; R not counted): record line ≈ 2.08 M (C̄₀ 1,520 distinct under the tie); E ≈ 2.11 M; the perm arm adds none. J-ct-ag ≈ 1.92 M; J-iv-a EQ5's ≈ 0.59 M new + shared + head 0.66 M (the Schur null adds none); J-ta″ ≈ 1.88–2.0 M.

**State per stream:** record line ≈ 25 KB; E ≈ 26 KB; the arm + members ring ≤ 5.4 KB at K = 4. **Inputs:** EQ6's plus `inp.act_draw` and `inp.ghost` [K + 2, 32] keys per frame. **Outputs:** both persons' (μ, σ²) at the requested horizons; her 0.1-s forecast; code° (`ActReadable`, form `draw`, certificate (a)) and her act; aux.

**Cost per frame, live, B = 1:** record line ≈ 4.4–5.2 M MAC; E ≈ 4.5–5.5 M; well inside the 10-Hz Mac budget. **Training memory** (B = 64, L = 600; from shapes; `mem.reserved` replaces it): record line ≥ 9.3 GiB headroom, E ≥ 9.2, J-ct-ag ≥ 12, J-iv-a's first gate 2.1–2.6 (with the automatic step 2) and ≥ 8.1 at the 1-s tick, J-ta″ ≥ 6.4.

**GPU-hours** (data-centre = A100-80G class; arithmetic, not measured; net of phase 0b; sensitivities beside, CCET2 O-6):

| Block | Data-centre | κ̂ 4090 / 3090 | Home h 4090 / 3090 | Sensitivities beside |
|---|---|---|---|---|
| **record line J-tc-a·h** (in place of J-tc-a's 10.86) | **10.4** | 1.18 / 1.66 | **12.3 / 17.3** | `ghost_k` cell +0.92 |
| **E on it** (replaces the record line in a set) | **15.2** | 1.18 / 1.66 | **17.9 / 25.2** | `ghost_k` +0.93; confirmation gate at measured 𝓜̄ +0.47; perm arm at gate scale inside the arms |
| I (hosted, unchanged) | 13.0 | 1.10 / 1.54 | 14.3 / 20.0 | measured-𝓜̄ gate +0.38 |
| J-ct-ag (on EQ4 main 21.9) | 7.95 | ≈ 1.16 / 1.51 | 9.2 / 12.0 | — |
| J-iv-a with the Schur null (on EQ5 gates 10.4) | 4.85 | 1.25 / 1.65 | 6.1 / 8.0 (+0.6–1.5 on a 3090) | step 2 +8 % of its first gate if it fires |
| J-ta″ (on EQ2 memory 25.45) | 8.6 | 1.34 / 1.85 | 11.5 / 15.9 | — |
| contract 0b group | 0.3 | — | 0.4 / 0.5 | — |
| **all four act adders + contract (record line in place of J-tc-a)** | **32.1** | — | **39.4 / 53.7 h (1.6 / 2.2 days)** | — |
| `fd` | not booked | — | — | — |

**Set sums for scale only** (none ranked, none proposed; the final set is the operator's), on CCET2's base (anchor 146.9 + EN2 lean 20.75 + EQ6 lean 15.7 + cache 0.75 = 184.10), home days at κ 1.3 / 1.6 / 2.0:
- base + the record line: **194.5**; 10.54 / 12.97 / 16.21;
- base + E on it: **199.3**; 10.80 / 13.29 / 16.61;
- base + every act line with its host (EQ4 main, EQ5 gates, EQ2 memory): 273.95; 14.84 / 18.26 / 22.83.

---

## 11. The interface this file needs from v10.6 (EU1 writes it in parallel)

| # | Item | What the record line, E, the arm and the contract need | CCET2 §1.4 item / critic |
|---|---|---|---|
| I-1 | **Family form** | `family = tc`, `tc.source = draw`, `tc.bank ∈ {off, tilt, perm}` (one flag replacing `tc.bank` × `bank_form`), `tc.bank_read ∈ {centred, raw}`, `tc.rate_view ∈ {his, her}`; **alias `tcah` = the acts line of record** (draw, bank off, rate and his mark from his own view); `tcae` = E on it; hosted as **[P-EU3]**, retiring [P-ET4] and [P-ET6] into it; [P-ES4] I hosted unchanged | 9 |
| I-2 | **Ghost layout** | `inp.ghost` [B, L, K + 2, 32]: slots 0…K−1 the mean (0 exchangeable), K the ghost bank (O10-6), K + 1 the fresh key; law per regime; `acts.ghost_slots_disjoint`; `tc.bank_ghost = kmean` for the tilt, all K + 1 members for the arm | 1; O-1 |
| I-3 | **Leaves as declared slices, with the class lattice** | `LeafSpec(tensor, index_set)`: C's draw rows `source`; C's ghost rows `{source, own_cf}` (allowed pair; route O7-12); C's his rows `realised`; C̄₀'s draw and ghost rows `source` (`prior_her_rows`); ring and trace draw/ghost slices `source`/`{source, own_cf}`; members ring `{source, own_cf}` (ghost members) and `source` (the draw member); 𝓜, θ, g and the read `source`; **𝓜⁰, h^{χ•} and his own-view law `realised`**; purity per element | 2; O-2 |
| I-4 | **Value coverage window** | `Family.max_delay(cfg)`: δ + 2 frames for the record line and E (ring dead time, then the write at t − 0.1); **δ + 31 for the perm arm** (lag δ + 30 plus one); coverage over max_delay + 20; taint by value or derivative; forced flips at `chg`, `mark`, `keep` with every moving leaf typed; a same-ε control re-run | CCET1 ET1-S1; 3; O-3 |
| I-5 | **`num.hard`** | sites `chg` (change indicator, also inside ê for draw and ghosts), `mark` (S ≤ κ^∅), `keep` (the keep flag); input-only comparisons (gap bit, Δ, pads) exempt; **no site registrable on 𝓜, 𝓜 − 𝓜⁰, θ, g or E_{t,i}** (§3.2) | 4; O-4 |
| I-6 | **Gap reference and rings** | v10.6's per-frame reference sub-step (own step on an absence row; tracker; draw re-formed; pending act nulled); `SecondBase.gap_substep` on the map path (`forget` per-frame); absence rows freeze the ring, traces and the members ring; ω added once to 𝓜 and 𝓜⁰ | 6 |
| I-7 | **Members ring** | [B, ≤ 34, K + 1, 8] fp32, perm arm only; frozen on absence rows; emptied at birth and drains | 9 |
| I-8 | **Routes** | O7-9…O7-12; O10-1…O10-3 (I); **O10-4 with the G-5 label; O10-5; O10-6; O10-7 with its own label**; O5-8, O5-10 (J-ct-ag); EQ5's O6 set; EQ2's; O8-4, O8-5 (J-allo-a); `names.aliases` raises otherwise | 9; 11; 12 |
| I-9 | **Guards** | `guard.act_reader` v3 (one name); `guard.tcah_one_way`; `guard.tcae_one_way`; **`guard.perm_no_crossing_reader`, `guard.bank_no_crossing_reader`** (a registered-hook list for rule (iii-b): tilt banks, recorded streams, offline only) | CCET3 §3.5 |
| I-10 | **Registries** | engineering: ε_max = 3; K + 2; `ghost_k` and its rule; `tc.c0_tie`, `ctg.c0_tie`; `ctg.draw_form = ghost`; `iv.prior_her_null ∈ {schur, zero, off}` (schur main); GH 64 nodes, ϖ, ζ; ω_max; **𝓜̄'s measured rule (per scale, two-sided)**; Λ; the bet cap; J; ½ weights; head-start inits; the calibration band. Reported arms: `rate_view = her` (out of Rule A), `bank_form`, `bank_read`, λ_G = 0, `iv.prior_her_null = zero`. Never in Rule A: all of the above, `fd` | 11; 13; CCET3's never-list |
| I-11 | **Inits and prints** | `Family.inits`: ẑ^act and ŝ output biases from R's pre-fit statistics; `en3.eps_clamp` every 1,000 steps; `acts.placebo_after_calib` (print gate) | CCET2 ET6-T1 |
| I-12 | **Evaluation hooks, read by nothing** | (iii-a), (iii-b) on shifted dyads (tilt only); `es4.read_sat` two-sided at 10 and measured; the ghost bank; `tc.draw_as_ghost` (slot K + 1); `ctg.draw_as_ghost`; `acts.implied_pit` (f = 0 only); `iv.prior_null_cost`; `ctg.centre_bias`, `ctg.centre_scale` | — |
| I-13 | **The `fd` hook (option, unbooked)** | one name: `acts.train_draw ∈ {implied, fresh}`, `fresh_flag` per interaction, `W.acts.complete(drw, fr, cfg, eps_src)`; absent ⇒ bit-identical | 11 |
| I-14 | **Contract members** | `W.acts.null_act`; `acts.head_same_form` over five lines (J-allo-a included); one `ActDraw` | 11 |
| I-15 | **Memory** | `mem.reserved` at device level; `expandable_segments` in phase 0a; EQ5's step 1 by default and **step 2 automatic below 2.5 GiB over 50 steps** | 13; O-7 |
| I-16 | **Nests** | `nest.eu3_et4H` (record = ET4's H bit for bit); `nest.tcah_tca` (→ ET6's J-tc-a closed); `nest.es4_E`; `nest.er6_tca`; `nest.eq4_ctga`; `nest.eq5_jiva`; `nest.eq5_jiva_code`; `nest.fd_off`; `nest.et_on_es` for each | 13 |
| I-17 | **Hosted rows and labels** | [P-EU3] at this file's counts (§Count), memory and κ̂ rows (§10.4), B.8 labels (§3.1, §4.3, §5), B.10 column (§9) | 13 |
| I-18 | **Determinism** | every bit-for-bit test under deterministic kernels at equal shapes; `pair_accumulate` as a deterministic segment sum in guard runs | 3; O-3 |

**Nothing here needs a protocol member beyond these items, and none changes a display.** If v10.6 provides fewer than K + 2 slots, the ghost bank and then `tc.draw_as_ghost` print "not available"; the record line itself needs K slots.

---

## 12. Comparison with existing operations

| Operation | What the record line, E and the arm do that it cannot | What it does that they cannot |
|---|---|---|
| **Attention** | a fixed-size state partitioned by provenance: one part indexed by the model's own randomised input and its never-rendered placebo, read by one readout only; counts centred at every relaxation setting under "my draws do not move him" (C); in E, an e-value state with non-positive expected growth for every parameter value (G′); in the arm, an e-process valid at any stopping time with no model of him (X) | direct recall of any past moment's content |
| **SSMs (S4, Mamba)** | lines (1)–(2) are gated linear recurrences, but the state is a typed co-occurrence table whose rows are split into a randomised input, its placebo and the partner's events, with structural read masks and a decay read from the partner's own block. No SSM state has a sub-state certified unread, or a null under which it cannot grow | long linear memory of content; dense mixing |
| **Linear attention, fast weights, DeltaNet / GDN; Kalman fast weights** | the table is decayed linear attention read through logs, with a negative-control row inside the same fast-weight matrix; the bank's write is a payoff zero-mean or mean-one under the null, so growth is information, not association. Kalman fast weights carry a posterior; here the randomisation, not a prior, makes the her → him estimate unconfounded live, and the Schur null keeps any population estimate of it out of the start | associative storage of arbitrary values; posterior certainty |
| **LSTM, GRU** | E-ES1′ puts a 64-wide recurrence beside the bank at equal state; no gated cell has a property holding for every parameter value, or a sub-state provably unread by its own output head (Lemma A) | free per-frame content |
| **NTM, DNC** | fixed addresses (event type, lag, provenance) make the masks structural and certificate (a) checkable bit for bit | learned addressing |
| **Model-X sequential CRT; testing by betting** (Shaer, Maman and Romano 2023, as CCET1 placed it; Candès et al.; Ramdas, Grünwald, Vovk and Shafer; from memory) | the treatment law is the agent's own randomiser, known exactly live; the resamples are written into a trained recurrent state and used both inside a count table and inside the bet | a decision at level α with a stated stopping rule (here no crossing is ever read) |
| **Negative controls; ITT under randomisation** (Lipsitch, Tchetgen Tchetgen and Cohen 2010; from memory) | the ghost is a negative-control exposure stored in state; J-iv-a's her columns are an ITT coefficient on a randomised key, born at zero by a Schur-partialled prior | identification for non-randomised exposures |
| **ET4's H and E; ET6's J-tc-a closed** | the same displays, now one line of record under one contract, with the statements restated, the arm labelled and guarded, the scale measured, J-iv-a's prior partialled | ET6's J-tc-a's rate sees her rows (power at pull off) |

**Special cases (exact by flags):** E at `tc.bank = off` is the record line; E at B = 0 is the record line plus an inert bank; the record line at `rate_view = her`, his mark from h^{χ∘}, χ• dropped is ET6's J-tc-a closed; at K = 1, tie off and ER6's ghost law it is ER6's J-tc-a; the arm at K = 1, Λ = {δ} is ES4's newest-pair swap with CCES1's clause; J-iv-a at `iv.prior_her_null = off` is EQ5's J-iv-a; `fd` at p_f = 0 is the record line.

**Original here, as far as I can place it:** one acts line for sets with and without evidence, under which a trained sequence state's own randomised acts and their never-rendered placebos give counts centred at every relaxation setting and on every column of the partner (C), an e-value state with a sign for every parameter value (G′), and an anytime-valid e-process whose crossing is structurally unreadable; and a Schur-partialled population prior that keeps any inherited estimate of the agent's effect out of a regression state without changing what its own code sees at birth.

---

## 13. Ingredients (cited) and what was left out

| Ingredient | Source | Where |
|---|---|---|
| a point-process likelihood of both people's events, learned | X2 I29 (Reports 34–54) | L_time, L_type |
| a contrast against a time-shifted partner | X2 I31; X3 D2 | L_pair; rule (iii-a) |
| an event-gated write; omission as a drawn row, his only | X2 I9 | line (2); ∅• |
| forgetting gated by learned time since last seen | X2 I20; X3 B5 | a^C, ã, r_min |
| evidence-counted state; an elapsed-time step | X3 B2, B7 | the table, the bank; the gap sub-step |
| presence as a point of the domain | X3 B8 | ν |
| births at the population point / at zero | X3 B13 | C̄₀ tied; 𝓜 = 𝓜⁰ = 0; S₀′ |
| a discrete-time survival read | X3 C3 | line (3) |
| one law for both people; reading him through her own generator | X3 A8, A9 | E, W_p, MLP_ℓ; (1s) |
| predicting both people's next features | X3 D1; X2 I32 | the NLL |
| change record, clocks, table | EQ6 | lines (1)–(3) |
| the masked view; his own view | EQ4's J-ct-a; ES4 | h^{χ∘}, h^{χ•} |
| draw and ghost rows; the one-way partition | ER6; ES6; ET6 | the record line |
| EN3's act head and implied draw | EN3; EQ4 | (3·r) |
| the bank, the twin, the perm arm | ER3; ES4; ET4 | (2·E), (2·E-p) |
| the act contract | ET6 | §4 |
| the Schur null | CCET1 ET6-m2 on ER6's T3 prior (EQ5) | §4.3 |
| test martingales, Ville, e-detectors, exchangeability martingales, randomisation tests | Ville 1939; Shafer; Ramdas et al.; Shin, Ramdas and Rinaldo; Vovk; Fisher (from memory, as ER3, ES4 and CCET1 checked) | G′, X |

**Left out, deliberately:**
- ET6's J-tc-a closed as the record line (kept as a nest; its P fails on his mark column);
- an own-view rate for J-ct-ag (a view-set change in (3·ct-ag); §14);
- the perm form as main (no guarantee on recorded data);
- any bank-level crossing statistic, maximum over bettors, threshold or alarm, live or logged;
- a per-row clock on 𝓗 to extend C to keep levels above off (it would narrow where the singular-evening and keep levels act);
- `fd` as a booked cell; a ghost or `fd` for J-iv-a, J-ta″ or J-allo-a;
- any change to EQ2's, EQ4's, EQ5's or EU2's displays.

---

## 14. What could reach Claude, and what is left open

**What could reach Claude.** Nothing, as numbers or words (Principle 4). No count, draw, ghost, member, bank value, twin, bet, crossing, coefficient, law, age, mark, code or score produces text or enters a prompt. Her act reaches Claude only by changing how it processes, through v10's export from code°, which reads h^{χ∘} only. **No fixed text for Claude is proposed.**

**Left open (recorded; nothing decided):**
1. Whether his own-view law is calibrated on Seamless well enough for P1′ to mean much: rule (iii-a) settles it on the first run.
2. C, G′ and X at keep and ς levels above off: residuals printed; whether they matter is for the first run.
3. Whether the measured 𝓜̄ still saturates in the main run: printed with the label if so.
4. The Schur null's cost to his early-life forecast (`iv.prior_null_cost`): printed, not bounded in advance; a parametrisation by argument for the critics to confirm.
5. An own-view rate for J-ct-ag (extending its P to pull on): a candidate join for a later round.
6. `fd`'s adoption: no admissible data rule; only a critic's argument booked in a report, with its label beside `seek.forecast`.
7. ε_max = 3 awaits countersignature by EN3's line; the head start may move the clip share, never ε_max.
8. Live calibration of his own-view law under an engine partner: not measurable before live use; G′ and X do not need it.
9. Every price, κ̂ and memory row is arithmetic: `perf.block_profile` and `mem.reserved` replace them on both cards.
10. Interface names are §11's; EU1 may rename them.

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
