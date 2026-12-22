# EZ6: the first wave, buildable

Designer EZ6, round EZ, 2026-12-22. Slot: the EZ6 row of op-round-EZ/00-brief.md. Deepens EY6 (op-round-EY/EY6-first-wave-ready.md), and through it EW5 and EX2. Hosted as **[P-EZ6]** on EZ1's v10.11, which was not on file when this was written. This file adds no setting, state, parameter, row or loss term. It writes no engine code into the repository, and it chooses nothing.

## Count and length, first

- **Every setting here is one operation of three display lines, each one assignment** (a tuple counts as one, CCES1's R-S1).
- **Every display is the same length as in EY6: 0 tokens added, 0 removed.** Neither longer nor shorter. The twelve displays were copied by script and compared string for string.
- **Convention:** CCEH1's `len.py`, unchanged, labels included. "R wr." adds the body map R written out where a display names it as a symbol.

| Setting | Lines | Displayed | R wr. (binding) | Change against EY6 |
|---|---|---|---|---|
| A, J-allo-a | 219 / 123 / 120 | 462 | 541 | **0** |
| B, J-vp-n | 365 / 167 / 114 | 646 | 749 | **0** |
| J-iv-a (with the Schur null) | 266 / 91 / 435 | 792 | 792 | **0** |
| J-ta″ (`line`) | 161 / 163 / 399 | 723 | 723 | **0** |

J-iv-a and J-ta″ are in no first-wave set. They are printed because their path lists are repaired here (§6).

**What a reader can do after this file that EY6 did not allow:** see which files to write and from which text (§1), type one line per step and know what "pass" is (§2, §3), stop the desktop and go on later (§4), and see on which day each answer arrives under either run order (§5). Everything here is **listed, not run**.

---

## The three equations, per setting

**A, J-allo-a: a need read through her own past.**

$$
\textbf{(1·b) body}\qquad b^p_t=\mathcal S_{\Delta t^b_t}\big(b^p_{t-1};\,x^p_t,\,\mathbb 1^{\rm gap}_t\big),\quad \mathcal S_\Delta(b;x,\gamma)=b^\ast+(b-b^\ast)\odot e^{-\Delta\odot(\iota(x)+\ell(x,\gamma))},\ b^\ast=\iota(x)\oslash\big(\iota(x)+\ell(x,\gamma)\big),\quad \big(\iota(x),\ \ell(x,\gamma)\big)=\big(\Lambda(\mathrm{MLP}_{\iota}\,x),\ \Lambda(\mathrm{MLP}_\ell[x;\gamma])\big),\quad \Lambda(u)=r_{\rm lo}\big(r_b/r_{\rm lo}\big)^{\sigma(u)},\quad x^p_t=\big[\hat g^p_t;\ \hat g^{\bar p}_t\big],\quad \hat g^p_t=\Big(m^p_t\odot\textstyle\sum_k\tilde q^p_kG_k(\hat z^p),\ m^p_t\Big),\ (\tilde q^p,\hat z^p)=R(f^p_t,m^p_t)
$$

$$
\textbf{(2·s) incentive}\qquad s^p_{i,t}=\Big[\Psi\big(\hat b^p_t\big)-\Psi\big(\mathcal S_{\tau_c}(\hat b^p_t;\,P^pg_i,\,0)\big)\Big]_+,\quad \Psi(b)=\big\|\omega\odot[\theta-b]_+\big\|_4^2,\quad \hat b^p_t=b^p_t\odot e^{-T_a\odot\ell(x^p_t,0)},\quad g_t=\Big[\hat g^{\circ}_t-(1-\vartheta)\odot\mathrm{sg}\big(\hat a_t-\hat a^{\rm tw}_t\big);\ \hat g^{\bullet}_t\Big]
$$

$$
\textbf{(3·r) read}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=D_\theta\Big(\mathrm{VIB}\big(\Pi[\,x^{\circ}_t;\ o^r_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big),\quad o^r_t=\Big[\textstyle\sum_{i\in\{t\}\cup\mathcal W_t}\operatorname{softmax}_i\big(x^{\circ\top}_tW_{Q,j}^{\top}W_{K,j}\,g_i/\sqrt{d_k}+\beta_j\,s^{p(r)}_{i,t}\big)\,W_{V,j}\,g_i\Big]_{j=1}^{H}
$$

**B, J-vp-n: a need that turns the key of a turn-taking memory.**

$$
\textbf{(1·n) projection and body}\qquad \big(\pi_t,\ b_t\big)=\Big(\operatorname{softmax}\big(U_\pi h_t+U_r^{\top}M_{t-1}^{\top}k_t\big),\ \mathcal S_{\Delta t^b_t}\big(b_{t-1};\,\hat g_t,\,\mathbb 1^{\rm gap}_t\big)\Big),\quad h_t=a_t\odot h_{t-1}+(1-g_t)(1-a_t)\odot W_h\big[\xi^{\circ}_t;\ \xi^{\bullet}_t;\ \xi^{\circ}_t\odot\xi^{\bullet}_t\big],\quad a_t=e^{-\Delta t_t\,\mathrm{softplus}(W_a[\xi^{\circ}_t;\,\xi^{\bullet}_t]+b_a)},\quad k_t=\mathrm{nrm}(W_k h_t),\quad \xi^r_t=E\big(x^r_{t-7\ldots t}\big),\quad \mathcal S_\Delta(b;x,\gamma)=b^\ast+(b-b^\ast)\odot e^{-\Delta\odot(\iota(x)+\ell(x,\gamma))},\ b^\ast=\iota(x)\oslash\big(\iota(x)+\ell(x,\gamma)\big),\quad \big(\iota(x),\ \ell(x,\gamma)\big)=\big(\Lambda(\mathrm{MLP}_{\iota}\,x),\ \Lambda(\mathrm{MLP}_\ell[x;\gamma])\big),\quad \Lambda(u)=r_{\rm lo}\big(r_b/r_{\rm lo}\big)^{\sigma(u)},\quad \hat g_t=\big[\hat g^{\circ}_t;\ \hat g^{\bullet}_t\big],\quad \hat g^p_t=\Big(m^p_t\odot\textstyle\sum_k\tilde q^p_kG_k(\hat z^p),\ m^p_t\Big),\ (\tilde q^p,\hat z^p)=R(f^p_t,m^p_t)
$$

$$
\textbf{(2) memory}\qquad M_t=\bar M_0+\operatorname{clip}_{\rho_P}\Big(a^M_t\,(M_{t-1}-\bar M_0)+m_s\,k_s\big(U_r(\hat y_s-\pi_s)\big)^{\top}\Big),\quad s=t-H-1,\quad \hat y_s=\mathrm{onehot}\Big(\big[\mathbb 1\big[\tfrac{1}{|\beta_j|}\textstyle\sum_{i\in\beta_j}\mathbb 1[w_v^{\top}x^r_{s+i}+b_v>0]>\tfrac12\big]\big]_{r,j}\Big),\quad m_s=\varsigma_s\,n_s\,\sigma(w_\eta^{\top}h_{s-1}+b_\eta),\quad a^M_t=e^{-\Delta t_t\max(\mathrm{softplus}(w_M^{\top}h_{t-1}),\,r_{\min})}
$$

$$
\textbf{(3·n) need-keyed read}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=D_\theta\Big(\mathrm{VIB}\big(\Pi[\,h_t;\ U_r\pi_t;\ M_t^{\top}q_t;\ \mathbf 1_r\,]\big),\ \kappa_t,\ \varphi(\tau)\Big),\quad q_t=\mathrm{nrm}\big(W_k h_t+W_d\,\hat d_t\big),\quad \hat d_t=\big[\theta-b_t\odot e^{-T_a\odot\ell(\hat g_t,0)}\big]_+
$$

**J-iv-a: the influence state, with an act head.** In no EW5 set; printed because §1.2's list is read off these lines.

$$
\textbf{(1·iv-a) draw, innovation and key}\qquad k_t=\big[\,1;\ u_t;\ \mathrm{Conv}_u(u_{t-31:t-1})\,\big],\quad u^{\circ}_t=\operatorname{clip}_{\ell}\big(W_\epsilon\,\epsilon_t\big),\quad u^{\bullet}_t=\operatorname{clip}_{\ell}\Big(W^{\bullet}_u\,\mathrm{sg}\big((r^{\bullet}_t-\hat r^{\bullet}_t)\oslash s^{\bullet}_{t-1}\big)\Big),\quad \hat r_t=\textstyle\sum_s\beta_{s,t-1}\Gamma^{\flat}_{1,s,t-1}\big(\bar\chi\odot k_{t-1}\big),\quad \beta_t=\operatorname{sparsemax}\big(W_\beta\,\mathrm{mLN}[k_{t-1};\,c_{t-1}]\big),\quad r^p_t=\big(\log\tilde q,\ z\big)=R(f^p_t,m^p_t),\quad R(y,v)=\Big(\tilde q,\ z_0+\textstyle\sum_k\tilde q_k\,\kappa_0\odot\tilde E_k\big(\tfrac{\varpi}{\langle\varpi\rangle_v}\odot v\odot(y-g_k)\big)\Big),\ \tilde q=\operatorname{softmax}_k\!\Big(\log\pi_k-\tfrac{\psi}{2\bar F_v}\mathbf 1^{\top}\big(\varpi\odot v\odot(y-g_k)^{\odot2}\big)\Big)
$$

$$
\textbf{(2·iv) influence moments}\qquad S_{b,s,t}=\bar S_{0,b,s}+e^{-\Delta t_t\lambda_b}\odot\big(S_{b,s,t-1}-\bar S_{0,b,s}\big)+\omega_{b,t}\,\beta_{s,t-\tau_b}\,\big[\,\bar y_{b,t};\ k_{t-\tau_b}\,\big]\,k_{t-\tau_b}^{\top}
$$

$$
\textbf{(3·iv-a) read and act}\qquad \big(\mu_t(\tau_b),\,\sigma^2_t(\tau_b)\big)=\Big(R^{\dagger}\big(\textstyle\sum_s\beta_{s,t}\Gamma_{b,s,t}\,k_t\big),\ 0\Big)\oplus D_\theta\Big(\mathrm{VIB}\big(\Pi[\,\chi_p\odot\iota^p_t;\ \nu^p_t;\ k_t;\ c_t\,]\big),\ \kappa_t,\ \varphi(\tau_b)\Big),\quad \Gamma_{b,s,t}=S^{yk}_{b,s,t}P_{b,s,t},\quad P_{b,s,t}=\big(S^{kk}_{b,s,t}+\rho_b\,n_{b,s,t}I\big)^{-1},\quad \Gamma^{\flat}=S^{\flat,yk}P^{\flat},\quad P^{\flat}=\big(S^{\flat,kk}+\rho_b\,n\,I^{\flat}\big)^{-1},\quad S^{\flat}=S-\zeta\,S^{[\circ]}_{0},\quad \iota^p_t=\big[\log\big(\epsilon+\|\Gamma^{(p)\,q\leftarrow p',j}_{b,s,t}\|\big)\big],\quad \nu^p_t=\big[(\chi'_p\odot k_t)^{\top}P^{(p)}_{b,s,t}(\chi'_p\odot k_t)\big],\quad R^{\dagger}(\hat y)=\Big[\textstyle\sum_k\operatorname{softmax}_k(\hat y^{q,p})\,G_k(\hat y^{z,p})\Big]_{p\in\{\circ,\bullet\}},\quad \hat c_t=\big(\hat q,\hat z,\hat s\big)_t=\mathrm{MLP}_g\Big(\mathrm{LN}\big[\mathrm{sg}\big(\mathrm{VIB}(\Pi[\,\chi_{\circ}\odot\iota^{\circ}_{t-1};\ \nu^{\circ}_{t-1};\ k_{t-1};\ c_{t-1}\,])\big);\ \mathrm{Conv}_g(r^{\circ}_{t-8:t-1});\ \kappa^{\circ}_t\big]\Big),\quad a_t=\textstyle\sum_k\hat q_{t,k}\,G_k\big(\hat z_t+e^{\hat s_t/2}\odot\epsilon_t\big),\quad \epsilon_t\overset{\mathrm{train}}{=}\operatorname{clip}\big(\mathrm{sg}\big((z^{\circ}_t-\hat z_t)\oslash e^{\hat s_t/2}\big),\,\pm\epsilon_{\max}\big)
$$

**J-ta″: the test-time memory, with an act head.** In no EW5 set; printed for §1.3.

$$
\textbf{(1·ta″) inner loss}\qquad \ell_t(W)\;=\;\tfrac12\sum_{i\in\mathcal W_t}\Big\|\underbrace{\big(\omega^i_t\odot m^i_t\odot\mathrm{sg}(\varsigma^i_t)\big)^{\odot\frac12}\odot\big(y^i_t-f_W(k^i_t)\big)}_{r^i_t(W)}\Big\|^2,\qquad f_W(k)=\big[\,W^{p}_2\tanh(W^{p}_1k+b^{p}_1)\,\big]_{p\in\{\circ,\bullet\}},\quad k^i_t=\mathrm{nrm}\big(\Theta_K[\,c^{w,i};\,e_{h(i)}\,]\big),\quad y^{\circ}_t=\tilde y^{\circ}_t-(1-\upsilon)\odot\mathrm{sg}\big(a^{w}_t-a^{{\rm tw},w}_t\big)
$$

$$
\textbf{(2s) update}\qquad W_t\;=\;W_0+\operatorname{clip}\!\Big(\bar W_t-W_0-\big[\Delta^b_t\big]_{b\in\mathfrak B},\quad \Delta^b_t=\operatorname{clip}_{\epsilon^b}\!\Big(\bar\eta^b_t\,\frac{\|g^b_t\|^2\,g^b_t}{\epsilon_0+\|\partial_{W^b}r_t(\bar W^{<b}_t)\,g^b_t\|^2}\Big),\;-\tau,\;\tau\Big),\quad g^b_t=\nabla_{W^b}\ell_t(\bar W^{<b}_t),\quad \bar W^{<b}_t=\bar W_t-\big[\Delta^{b'}_t\big]_{b'<b},\quad \bar W_t=W_0+\min\!\big(e^{-\lambda_t\Delta t^{\ell}_t},\,e^{-r_{\min}\Delta t_t}\big)\odot(W_{t-1}-W_0)
$$

$$
\textbf{(3·ta″) read and act}\qquad\big(\mu^r_t(\tau),\,\sigma^{2\,r}_t(\tau)\big)\;=\;\big(L\,G_\tau\,o^r_t,\ 0\big)\;\oplus\;D_\theta\Big(\mathrm{VIB}\big(\Pi[\,o^r_t;\ \bar\kappa^r_t;\ c^r_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big),\qquad o^r_t=\Big[f_{W_t}\big(\mathrm{nrm}(\Theta_Q[\,c^r_t;\,e_h\,])\big)\Big]_{h=1}^{7},\quad R(y,v)=\Big(\tilde q,\ z_0+\textstyle\sum_k\tilde q_k\,\kappa_0\odot\tilde E_k\big(\tfrac{\varpi}{\langle\varpi\rangle_v}\odot v\odot(y-g_k)\big)\Big),\ \tilde q=\operatorname{softmax}_k\!\Big(\log\pi_k-\tfrac{\psi}{2\bar F_v}\mathbf 1^{\top}\big(\varpi\odot v\odot(y-g_k)^{\odot2}\big)\Big),\quad \hat c_t=\big(\hat q_t,\hat z_t,\hat s_t\big)=\mathrm{MLP}_g\big(\mathrm{LN}[\mathrm{sg}(\breve r_{t-1});\,\mathrm{Conv}_g(e^{\circ}_{t-8:t-1});\,\kappa^{\circ}_t]\big),\ c_t=\big(\hat q_t,\,\hat z_t+e^{\hat s_t/2}\odot\epsilon_t\big),\ a_t=\textstyle\sum_k\hat q_{t,k}G_k\big(c^{z}_t\big),\ c^{\rm tw}_t=c_t\big|_{W_{t-1}\to W_0},\ e^{\circ}_t=R(\tilde y^{\circ}_t,v^{\circ}_t)-(1-\upsilon)\odot\mathrm{sg}\big(c^{w}_t-c^{{\rm tw},w}_t\big),\ x^{\rm cd}_t=\big[e^{\circ}_t;\,v^{\circ}_t\odot(y^{\circ}_t-\mathrm{sg}(\bar a^{\circ}_t))\big],\ \epsilon_t\overset{\rm train}{=}\operatorname{clip}\big(\mathrm{sg}\big((z^{R}_t-\hat z_t)\oslash e^{\hat s_t/2}\big),\,\pm\epsilon_{\max}\big)
$$

Where-lists hold as filed: EW5 for A and B, EQ5 and EV6 §4.3 for J-iv-a, EQ2 and EV6 §4.4 for J-ta″.

**In words.** In A and B her body has levels that move with what she receives. What is lacking changes what she reads from her past, and nothing else. J-iv-a keeps how later moments followed from what each did. J-ta″ keeps a small network that this pair's own past keeps retraining. This file is about getting A and B, and the base beside them, from paper to a run on one home desktop.

---

## 1. Step 0: the file map

### 1.1 What the repository holds today

I looked at file names and code, never at data.

| Found | What it means for step 0 |
|---|---|
| `training/data/` (fetch, extract, shards, index, loader, qc) | the feature side exists. `loader.interaction()` gives one interaction, both people, on one 100-ms clock |
| `training/face_fate`, `face_lam`, `face_uika`, `timing_maai` | separate earlier work; none of it is a trainer for this engine |
| no trainer, iterator, map family, body law, harness, loss or guard | **everything the walk calls has to be created** |
| `engine/` is already a live package, with its own `engine/state/body.py` (an innate 2-Hz body) and `tests/test_body.py` | the round files' `engine/body/law.py` lands inside a live package. It collides with no path, but two things are then called "body" |
| `python tools/ci.py`: a data guard, a label lint over `engine`, `eval`, `web`, `tools`, `tests`, `training`, then pytest on `tests/` | every new file must pass it. Tests placed anywhere but `tests/` do not run by default |

**`Windows` cannot feed this training.** It cuts each interaction into separate windows and drops the last partial one. With 60-s windows an interaction under 60 s vanishes. It chains no lives, inserts no absences and carries no state. A lives iterator over `loader.interaction()` is a new file (F9).

**Two names the lint refuses.** I ran the lint's own word test over every identifier in the code blocks of 34 round files. Three identifiers fail: `surprise_feed` and `slot_surprise` (EF1), and the test name `hurt.avoid`. Use `innov_feed` and `slot_innov`. Leave the third out of scanned code and address that row by its number. The word "surprise" also fails in comments, so EN2's and EO1's comments cannot be pasted as they stand.

**Where to put it: a coder's choice, not settled here.** Two layouts pass the checks as far as I can read them:
- (a) `engine/body/law.py` as the round files name it, and everything else under one new root `training/core/`, with the round files' names kept below it (`harness/`, `num/`, `data/`, `mapfamily/`, `slots/`);
- (b) the round files' names at the top of the repository. `num` and `data` are then very general top-level names, and none of them is scanned by the lint.

The map below writes ⟨R⟩ for the root. The test `body.module_of_record` compares the class with `engine.body.law.BodyLaw`, so that one path has to stay whichever layout is taken, or EZ1 has to change the test.

### 1.2 The map

- **Source** gives the text to start from, then the later texts that change it, oldest first. The last one wins.
- **Size** is my guess at lines of Python, from the length of the listings. It is for planning only.
- **Tier** says which sets need the file (§1.3). **Order** is the row order: a file needs only files above it.

| # | File to create | ← round file, section | Owner | Size | Tier |
|---|---|---|---|---|---|
| F1 | `⟨R⟩/run.py` (the commands of §2), `⟨R⟩/journal.py` (§4) | **EZ6 §2, §4, §8** | EZ6 | 350 | T0 |
| F2 | `⟨R⟩/num/{precision,norm,safe,sg,hard,det,tol,sigma,nrm}.py` | EM1 §2.1 (precision); EO1 §2.1 (norm); EP1 §2.1 (safe); ES1, ET1 §2.1 (sg, hard); EU1, EV1, EW1 §2.1; EX1 §1.1–1.2; **EY1 §6.1 (tol)**; nrm is a re-export of F15 | host | 600 | T0 |
| F3 | `⟨R⟩/harness/{registry,names,routes,phase}.py` | EM1, EN1 §2.1; EW1 §2.1, EX1 §4.1, §6.1; EY1 §8 | host | 450 | T0 |
| F4 | `⟨R⟩/harness/{rows,sets}.py` | EE6 §2; EX2 §4 (row block); EY1 B.10; EW5 §12; **§10 here** | host; each owner his column | 500 | T0 |
| F5 | `⟨R⟩/harness/time.py` | EY1 §3.1; EZ1's flag for EW3 main | host | 90 | T0 |
| F6 | `⟨R⟩/harness/{ring,drain}.py` | EY1 §5, §6.3; EZ1's rule for births and drains inside a chunk | host | 160 | T0 |
| F7 | `⟨R⟩/p0/input_stage.py` | EQ4 §2.2–2.6 (V1, the voice columns' rule); ER5 §2.6 (the one procedure, with Q′, M1, M2); **ET1 §2.6 (V2.pk-d)** | ER6, ET1 | 450 | T0 |
| F8 | `⟨R⟩/harness/reading.py`: R, its pre-fit, R†, the readings cache | EL2, EM2 §2; **EN2 §2, §11**; EP1 §2.1 (cache) | EN2 | 400 | T0 |
| F9 | `⟨R⟩/data/iterator.py`: lives over `loader.interaction()`, absences, keys, the 65 channels, person and life ids | EB6 §3.3; EE1 §4.2; EK1 §4 (gap law); ES1, ET1, EV1 §2.1; EZ1's event rule; **§7 (units)** | host | 500 | T0 |
| F10 | `⟨R⟩/data/targets.py`: seven windows by prefix sums, with masks | EB6 §3.4; EE1 §1.6 | host | 150 | T0 |
| F11 | `⟨R⟩/harness/loss.py`: L_total; encoder, bottleneck, decoder D_θ | EB6 §1, §5.1; EK1 §4; EN2 §11 (decoder per person); EE6 §2.4 (K4 shares) | host | 350 | T0 |
| F12 | `⟨R⟩/harness/{keep,bites}.py` | EO1 §2.4 (`keep_flag`); EQ1, ES1, ET1 §2.1; EO1 B.4 (Wilson rule) | EN2, host | 300 | T0 |
| F13 | `⟨R⟩/slots/protocol.py`; `⟨R⟩/harness/{loop,opt,train,ckpt,groups,mem,perf,alive}.py` | EP1, EQ1 §2.1; ER5 A.10; EV1 A.11; **EY1 §10 (loop), §6.2 (OneCard)**; EX2 §2.3, §7 (group rules); §4 here (ckpt) | host | 1,100 | T0 |
| F14 | `⟨R⟩/baselines/{gru,mamba2,gdn,txl,wst}.py` | EB6 §5.3, §5.5 | host | 450 | T0 (GRU); T1 (rest) |
| F15 | **`engine/body/law.py`** and `tests/body_ref.py` | EW5 §1.2; **EX2 §3.1–3.2 (shapes, `rest`)**; EY6 §3.3 and **§7 here** (ladder) | EW5 | 200 | T2 |
| F16 | `⟨R⟩/slots/families/allo.py` (A) | ET2 §2–4, §9; EU2 §2–3; EW5 §6 with EY6 §2.3's line | EW5 | 350 | T3 |
| F17 | `⟨R⟩/harness/{acts,gated_bound,guard}.py`; A's act loop | ER5, ES1, ET1 §2.1; ET1 §2.5, EU1, EV1, EW1 §2.2 (lattice, certificates); EX2 §1.3–1.5; EY1 §2.1; EY6 §4; ET2 §6, §9 (acts) | EX2, host | 700 | T4 |
| F18 | `⟨R⟩/slots/families/vpn.py` (B; J-vp is `need = False`) | ER2 §4, §6; ES3 §1, §6; **ET5 §1, §7.1–7.2**; EW5 §6 | ET5, EW5 | 400 | T5 |
| F19 | in F18: the port, the sham V-N, J-vp at equal parameters | EW5 §1.2 (`NeedPort`, `derange`); ET5 §2 | EW5 | 80 | T6 |
| F20 | `⟨R⟩/mapfamily/{layout,ring,schedule,lived,keys,context,singular,writers,hold,config,recipe}.py` | EE1 §1; **EF1 §2.1–2.7**; EG1, EH1, EI1, EJ1, EK1 §2; EL1, EM1, EN1 §2; EO1 §2 | EO1 | 1,700 | T1 |
| F21 | `⟨R⟩/mapfamily/second/{size,cert}.py`, `core.py` (`map_step`) | EF1 §2.5; EK1 §2 (numerics); **EO1 §2.4** | EO1 | 700 | T1 |
| F22 | `⟨R⟩/mapfamily/store/{scores,read}.py` (gated only) | EE2; EF1 §2.1, §5.2 | EF1 | 400 | T1 |
| F23 | `⟨R⟩/mapfamily/second/{cause,cause_table}.py` (EH2) | EH2 §2.1–2.8, §5 | EH2 | 500 | T1 |
| F24 | `⟨R⟩/harness/events.py`: the event head H\*_gate, the events gates | EK3 §2–5, §8; EM1 v8-2 | EK3 | 400 | T1 |
| F25 | in F20–F21: EN2's three rows | EN2 §3–5, §11, §12 | EN2 | 250 | T1 |
| F26 | `⟨R⟩/slots/families/tc.py` (EQ6) with its pair rows and score | EP6 §7; **EQ6 §2–6, §10**; ET1 v10.5-11 (`nest.tc_er3`); EY1 §5 (its ring) | EQ6 | 550 | T1 |
| F27 | `⟨R⟩/mapfamily/second/coupling.py`, gate only (g3) | EK2; EM1 §2.1 (`whiten`); EK6 §11.3 | EK2 | 450 | T7 |
| F28 | `⟨R⟩/harness/evaluate.py` | EB6 §6.1, §6.5; EE6 §7; EK6 §11.3 (E₃′); EV5 §5.3; ET2 §8.1; ET5 §1.5 | host | 600 | T0 (part); T1 |
| F29 | `tests/test_core_*.py` | the "Tests" section of each file named above; **§3 here** | each owner | 1,500 | with its tier |

Total: about 14,600 lines, of which the map family and its companions (F20–F25, F27) are about 4,400.

**What I could not settle by reading.** The map family's text is layered over eleven files. The map above gives the order in which to apply them, taken from their "modules" sections. I did not compile the result, and I did not check that no later file quietly contradicts an earlier one on a line it does not mention. `nest.*` tests exist for this: each version claims to equal the one before it, bit for bit, with its new flags off. EZ1 is the better owner for one flattened listing of `map_step`. §9 asks for it.

### 1.3 The smallest module set for each named set

| Tier | Files | Lines, guess |
|---|---|---|
| **T0** every set | F1–F13, GRU of F14, first part of F28, their tests | ≈ 6,300 |
| **T1** the base's training | F20–F26, rest of F14 and F28, their tests | ≈ 6,000 |
| **T2** a body | F15 | 200 |
| **T3** A lean, with A-N | F16 | 350 |
| **T4** A with acts | F17 | 700 |
| **T5** B's memory | F18 | 400 |
| **T6** B with the need | F19 | 80 |
| **T7** the g3 gate | F27 | 450 |

| Set | Tiers | Tiers that the first block needs, base training left for later (§5) |
|---|---|---|
| Z4 | T0, T1, T5 | T0, T5 |
| Z5 | T0–T3, T5 | T0, T2, T3; or T0, T5 |
| Z1 | T0–T3, T5, T6 | T0, T2, T3; or T0, T2, T5, T6 |
| Z6 | T0–T5 | as Z5 |
| Z8 | T0–T3, T7 | T0, T2, T3 |
| Z9 | T0–T4, T7 | T0, T2, T3 |
| Z10, Z11 | T0–T7 | as Z1 |

T1's phase-0b tests for the base come with T1. EW5's table makes B's stage wait for them (S4 needs S1). Its text gives one reason, B's price "with EQ6 in the set". If T1 is not yet coded, B's stage needs its owner to say that this dependency is a price footing and not a code need. I read it as a price footing; **the owner rules.** A's stage (S7) waits for S3 only, so nothing stands in its way.

"Smallest" is a statement about code, not a reason to prefer a set.

---

## 2. One command per step

The two variables have no default. The runner stops with "SET not given" or "ORDER not given" and never fills them in.

```
export SET=...            # one of Z4 Z5 Z1 Z6 Z8 Z9 Z10 Z11: the operator's
export ORDER=...          # base_first | blocks_first, and B_then_A | A_then_B where the set holds both: the operator's (§5)
export SHARDS=...         # where the extracted Seamless features lie (about 0.33 TB)
export W=...              # a run folder outside the repository; about 0.12 TB for the cleaned features, plus checkpoints
alias wave='python -m <R>.run --set "$SET" --order "$ORDER" --shards "$SHARDS" --out "$W"'
```

**The features exist.** The operator has said that the Seamless features are extracted (2026-12-21). Step 4 needs their path and the disk, and no paid job.

| Step | Command | Writes to `$W` | Pass |
|---|---|---|---|
| **0** files | `wave map` ; `python tools/ci.py` | `00-files.json`: each file, its source section, its hash, "missing" | no file of the set's tiers missing; `ci.py` exits 0 |
| **1** text and calls | `wave check text` | `01-text.json` | 0 failed; one `BodyLaw`; 0 retired duration calls |
| **2** rules and rows | `wave check rows` | `02-rows.json` | 0 empty cells; every required sham cell present; every operator row printed as "drawn" or with its reason |
| **3** the card | `wave profile` | `03-card.json`: **card name**, driver, GiB total and in use by the display, headroom per block, seconds per chunk per block, **host seconds per step apart from the state loop**, κ̂ per block, kernel read-back | headroom ≥ 1.8 GiB for every block of the set; no refused kernel |
| **4** inputs | `wave inputs` | `04-inputs.json` (V1, V2.pk-d and Q′ results, kept columns, δ, R's checks, one hash); `clean/`; `readings/` | same hash on a second pass over 1 % of the shards; R: N_eff ≥ 2, ψ at its cap on ≤ 1 % of frames |
| **5** first backward | `wave check first` | `05-first.json` | `body.rest_grad_finite`, `cat.no_nan`, `tc.ring_index`, `own_time.frame_unmoved`, `own_time.gap_once`, the dead-drain test, **`resume.equal`** (§4): all pass |
| **5b** the common β | `wave gru` | `05b-gru.json` | β chosen by the filed rule (§3, row 7); two seeds' spread stored |
| **6** base | `wave check base` ; `wave train base` | `06-tests.json`; `06-base/` per run; `06-report.json` | 0b groups pass; then §3 rows 8–14 |
| **7** body and port | `wave check body` | `07-body.json` | §3 rows 15–18; with acts also row 19 |
| **8** B's memory | `wave train B` | `08-B/`, `08-report.json` | §3 row 20 |
| **9** B with the need | `wave train BN` | `09-BN/`, `09-report.json`, `09-ladder.json` | rows 21–23 printed; the group finished with one outcome hash |
| **10** A lean | `wave train A` | `10-A/`, `10-report.json`, `10-ladder.json` | rows 21–24 printed; one outcome hash |
| **11** A with acts | `wave guard A` ; `wave train AA` | `11-guard.json`, `11-AA/`, `11-report.json` | guard: 0 undeclared paths. "Coverage not run" is allowed and prints the fallback label |
| **12** the two copies | `wave compare` | `12-copies.json` | the file exists. There is no pass value: it is a print |
| Z11 only: J-vp-n in full | `wave train BN --full` | `09-BN-full/` | as step 9. See below |
| any time | `wave status` ; `wave stop` ; `wave go` | `journal.jsonl` | §4 |

- **Every report file has the same head:** set, order, card, code hash, input hash, seed, outcome hash, hours busy, hours paused.
- **"Pass" on a training step means the run is sound, not that the result is good.** A sham that ties is a finding. It passes.
- **Z11's last run.** EW5 trains J-vp-n in full only if the admission rule admits it. If the operator chose Z11, that would let a rule remove a part of his set (CCEY3 E6-1). So the step prints the rule's result, reports it to the operator, and **the run stays in the set unless he takes it out.**
- **Z4, Z5 and Z6 hold B's memory without its need.** The need-keyed B is compared at gate scale in Z1, Z10 and Z11, and trained in full only in Z11.

**Time and price of the steps that train nothing** (EY6 gave none):

| Item | What the files give | Status |
|---|---|---|
| all phase-0 tests and timing, in the base's 16.2-hour harness block | EI2: 2.3–3.5 GPU-h; EJ6: up to +0.6; EK6: +0.5–1.0. Together about 3.1–5.1 | derived, inside the base's sum |
| phase 0a on the home card | 3–4 home hours (EN1 B.3) | as filed |
| each phase-0b group | 0.3–1 home hour (EN1 B.3) | as filed. Step 7 holds up to five groups: at most 5 home hours |
| J-vp's and the port's 0b tests | 0.30 GPU-h, beside every sum (ET5 §8) | as filed |
| R's pre-fit; the readings cache | 1.0–2.0 (1.5); 0.75 GPU-h | as filed, inside the base |
| V2.pk-d | 0.1–0.3 GPU-h-equivalent, on the CPU | as filed |
| V1, Q′, and writing the cleaned features (75–110 GB) | nothing | **unknown; timed on the first 1 % of shards in step 4** |
| A-with-acts guard | ≈ 1.2 GPU-h, beside the sum | planning figure |
| host seconds per step | counted four ways in round EY | **unknown; step 3 measures it apart.** It is already inside the first-wave blocks' run prices. New fields book 13.5 GPU-h a run until then; none is in this wave |

One pass at B = 64 and L = 600 is 4,016 dyad-hours × 36,000 / 38,400 = **3,765 steps** (3,640 on the official train part). EY6's "about 3,800" is this figure. With each person in turn as her it doubles.

---

## 3. One list of gate numbers

"Stops" means the next step does not start. "Prints" means it is written down and nothing follows. **No row here picks a set, an order or an operator's level.**

| # | Step | Number | Where it is read | Pass value | If not | From |
|---|---|---|---|---|---|---|
| 1 | 3 | free memory with the display on | `mem.reserved`, device level | ≥ 1.8 GiB (expected: A 7.5, acts 17, B 11.5) | stops that block | EO1 §3.3; EW5 §9.3 |
| 2 | 3 | compiled kernels with a bit claim | `compile_readback` | no flush to zero; no late fusing of a product and a sum | stops | EX1 §1.2 |
| 3 | 3 | J-vp's fast path | seconds against its estimate | ≤ 1.25 × the estimate, else the filed price stays | prints | ET5 §1.3 |
| 4 | 4 | effective modules of R | pre-fit, held-out train part | N_eff ≥ 2 | stops every Principle-3 arm: "not implemented", never "worse" | EL1; EN1 B.3 |
| 5 | 4 | sharpness ψ at its cap | same | ≤ 1 % of frames, then frozen | as row 4 | EK1 §5.2 |
| 6 | 5 | broken run against unbroken run | `resume.equal` | 0 differing bits in deterministic mode | stops all training | §4 |
| 7 | 5b | bottleneck weight β | GRU, dev L_pred, β ∈ {0, 10⁻², 10⁻¹} | the largest β that costs ≤ 1 % | — | EB6 §6.4 |
| 8 | every gate | finite state and loss | every step | no NaN or infinity, over absences too | §4's crash rule | EK1 §5.2 |
| 9 | base gates | against the GRU | dev L_pred at 0.5–3 s | not worse by more than the GRU's two-seed spread | that entrant stops; reported | EB6 §6.4 |
| 10 | base gates | the entrant's own statistic | its log | neither 0 nor 100 % | same | EB6 §6.4 |
| 11 | base gates | S and C | ν; first time constant | ν ≥ 1; τ₁ ≤ 0.3 s | same | EK1 §5.2 |
| 12 | base gates | bites of a bound at "off" | ≥ 5,000 flagged moments per person, Wilson interval | pass: upper end ≤ 1.5 %. Fail: lower end > 1 %. Otherwise extend | stops that arm | EO1 B.4 |
| 13 | EN2's gate | R†'s variance in training precision | first `complete` checkpoint | ≤ 10⁻⁴ relative at `all_fp32`; the cheaper form only if ≤ 10⁻² on 99 % of entries | keeps `all_fp32` | EN2 §12.3 |
| 14 | EQ6's gate | present frames in the change detector's live band; share of each type | running, per seat | ≥ 10 % (`tc.band_alive` in 0b); 0.5–60 % of changes, a dead type re-seeded | prints; label | EQ6 §2; EP6 item 25 |
| 15 | 7 | forward of the body against the reference | 600 frames, B = 64 | 0 differing bits | stops | EW5 §1.3 |
| 16 | 7 | its backward | same, against fp64 | ≤ (4L + 5)·2⁻²⁴·S plus the subnormal floor: 1.44·10⁻⁴ at L = 600, S = 1 | stops | EY1 §6.1 |
| 17 | 7 | one step against the display | same | ≤ 64·2⁻²⁴ = 3.8·10⁻⁶ | stops | EW5 §1.3 |
| 18 | 7 | clock seconds given over an absence row and the next frame | `own_time.gap_once` | κ_u(D) + 0.1, once | stops | EY6 §11 |
| 19 | 11 | first frame each group moves | the dense lives | equal to the list. Else "earlier than listed", "missing", or "gate did not open inside the window" (§6) | first two stop; the third prints | EX2 §1.5; §6 |
| 20 | 8 | J-vp's bars, per vendor | dev | reading's balanced accuracy ≥ 0.75; ≥ 5 % of moments written with weight ≥ 0.01, and median ‖M − M̄₀‖ ≥ 0.1 at the end of lives of ≥ 4 interactions; bound active ≤ 50 %; tilt ≥ 1 % of the logits' variance | label; the no-memory corner is the reported result there | ET5 §1.5 |
| 21 | 9, 10, 11 | **the ladder** | step max(⌈0.2 · gate⌉, 150), over the 100 steps before it | share ≥ 10⁻² **and** p ≤ 0.01, with ≥ 20 units | whole group restarts at ×10, once; the second read is a label | §7 |
| 22 | 9 | the need in B | dev, per vendor | active on 5–95 % of frames; port gradient > 0 from step 1 and ≥ 10⁻³ of the read's update at the gate | label | ET5 §1.5 |
| 23 | 9, 10 | **the admission rule** | dev, 2–30 s, both people, lives of ≥ 4 interactions, per vendor | (a) beats its sham by more than the seed spread; (b) within one seed SD of its equal-state reference without the need, or better; (c) its alive rows hold | prints "no need-keyed gain at equal state on [setting]" | EV5 §5.3 |
| 24 | 10, 11 | A1–A4 per body variable; A2′ | dev | satiated on 1–99 % of frames; ≥ 5 % of satiated frames within 0.185 of the level; ≤ 50 % pinned at a rate bound; ≥ 1 % of unsatiated frames with a satisfier in the minute. A2′: gradient median ≥ 10⁻² of the unsatiated one | printed and counted, "alive k of 8"; nothing cut | ET2 §8.1; EV5 §10.2 |
| 25 | end | does a setting count against its own nesting baseline | held-out L_pred, 2–30 s, interactions k ≥ 2 | margin above twice the seed SD **and** above the bootstrap half-width, at every level it is claimed for | reported as that baseline | EB6 §6.5; EF1 §5.4 |
| 26 | end | J-tc and J-vp against general models | same | within one seed SD of the best ≈ 1 M baseline, plus their filed second and third clauses | reported as a diagnostic | EQ6 §10.3; ET5 §7.4 |

**Two things found while making the list.**
- **The rule for J-vp-n exists in two forms.** ET5 §2.3 has a fourth clause: its turn-timing loss L_VAP within one seed SD of J-vp's. EV5's "one admission rule" leaves it out, and EW5 freezes EV5's. Row 23 follows EV5. The L_VAP figure is printed beside it, labelled "ET5's clause; not in the rule in force". The owner may put it back before any run.
- **Row 23 needs a seed spread, and a gate has one seed.** I found no text that says whose spread is meant. The only one in hand at that point is the GRU's, from its two seeds. The print names the spread it used. The owner of the rule should fix this before any run; it changes what "beats" means.

---

## 4. Stop and resume

A home desktop is also used for other things. A run must stop within a minute and go on later as if it had not stopped.

**What is saved,** in one file per run:
- model weights; both optimiser moments; learning-rate schedule; the body's rung;
- the optimiser step; the counter keys (all draws are keyed by run, life, real frame and site, so no generator state is needed; the host's own generators are saved as well);
- the iterator's place: epoch, life list, cursor per slot, operator-row draws;
- **the state each of the 64 lives carries** (A: about 2.7 MB a life, 175 MB in all; B: 1.1 MB in all; others measured in step 3);
- the running normalisers and trackers;
- **the ladder's 256 rows and their map from lives to rows**, if a read window is open;
- figures recorded at read points; the group's outcome and restart count; the registry's logs;
- the hashes of code, inputs, card and driver, and the compile flags.

**When.** At every registered read point, every 30 minutes of running time, and on `wave stop`. The file is written under a temporary name, flushed, read back, then renamed. The last two are kept, and all those at read points. A crash therefore costs at most 30 minutes.

**`wave stop`** ends after the current chunk (a few seconds), saves, and leaves exit code 75. Between two training steps nothing is on the card. `wave go` reads the journal and continues at the first unfinished step.

**The crash rule** (none of it reads whether a loss is good):

| What happened | What the runner does |
|---|---|
| power cut, system restart, killed process | resumes from the last file whose hash is right |
| out of memory because another program took the card | waits for `wave go`. Batch size is never changed to fit |
| a non-finite loss or gradient | no batch is skipped. Reloads the last file and replays once in deterministic mode. **If it returns at the same step,** the run stops and the batch key is printed: a finding about the code. **If it does not,** the run goes on, and both hashes are written in the report |
| the same run stops twice this way | stops for a person |
| code, inputs, card or driver differ from the file's | refuses. `--accept-new-host` resumes, and the run's report then carries "resumed on a changed host; not bit-comparable" |
| a crash between a ladder reading and its restart | the outcome is written to the journal before the restart begins, so the restart is finished, not repeated |

**The test, `resume.equal`** (step 5, on synthetic streams; a coder runs it, I did not). One unbroken run of 160 steps on each family. The same run stopped at: step 1; a step inside an open ladder window; the read point itself; a chunk that holds a birth; a chunk that holds an absence; and killed during a save. **Pass: weights, moments, carried state, ladder rows, next batch and logs have 0 differing bits in deterministic mode.** In the ordinary mode two unbroken runs may already differ. There the broken run must differ by no more than two unbroken ones do, and the figure is printed. **Controls that must fail:** the carried state left out; the ladder's rows left out; the optimiser's second moment left out; the iterator restarted at the chunk after.

---

## 5. Both run orders, by day

**Carried above every table here:** "The cut order applies only inside a set the operator has chosen, on an overrun the operator has accepted. It never selects, ranks or proposes a set. The order of columns follows the critics' files (Z-numbers), not any preference." And: "'First wave' names what this table freezes. It does not say which set the operator should train first, and a set absent here is not placed later by it." **For the run orders the same holds: neither is chosen here.**

**Why there are two orders.** A's stage needs the body's tests and the common inputs. B's needs the inputs and the base's *tests* (§1.3). Neither needs the base's *trained runs* (EW5 §9.1). So the 177 hours of base training can come before the need blocks or after them.

- **Base first:** steps 0–5b, 6, then 7, then the blocks. EY6's numbering.
- **Blocks first:** steps 0–5b, the 0b tests of 6, 7, then the blocks, then the base's training. (If B's owner confirms that S4 waits for S1 only through its price, the base's tests may move behind the blocks too, and T1's code with them.)
- **A third form,** step 7 moved before step 6 and nothing else: every result arrives as in "base first". Only the news that the body's code is wrong comes 10 to 15 days earlier.

**Both share a head** of about 7.0 GPU-h: phase-0 tests 4.1, their 0.3 add-on, R 1.5, cache 0.75, GRU gate 0.35. The head is part of the base's 184.10, so no total moves. The split of the base's harness block is mine, from EI2's, EJ6's and EK6's items.

### 5.1 Day each result arrives

Days from the start of step 3, on one card running without pause, at **κ 1.3 / 1.6 / 2.0** (home hours per data-centre hour, not yet measured). A result's day is the end of its block. Gate results inside a block come sooner. "B, A": B's blocks before A's. "A, B": the other way.

**Base first**

| Set, block order | base | B's memory (8) | **B's need against its sham (9)** | A lean (10) | **A's need against its sham (10)** | A with acts (11) | all |
|---|---|---|---|---|---|---|---|
| Z4 | 10.0 / 12.3 / 15.3 | 10.5 / 12.9 / 16.1 | – | – | – | – | 10.5 / 12.9 / 16.1 |
| Z5, B, A | 10.0 / 12.3 / 15.3 | 10.5 / 12.9 / 16.1 | – | 11.2 / 13.8 / 17.3 | 11.3 / 13.9 / 17.4 | – | 11.3 / 13.9 / 17.4 |
| Z5, A, B | same | 11.3 / 13.9 / 17.4 | – | 10.7 / 13.2 / 16.5 | 10.8 / 13.3 / 16.6 | – | same |
| Z1, B, A | 10.0 / 12.3 / 15.3 | 10.5 / 12.9 / 16.1 | 10.6 / 13.0 / 16.3 | 11.3 / 14.0 / 17.4 | 11.4 / 14.0 / 17.6 | – | 11.4 / 14.0 / 17.6 |
| Z1, A, B | same | 11.3 / 13.9 / 17.4 | 11.4 / 14.0 / 17.6 | 10.7 / 13.2 / 16.5 | 10.8 / 13.3 / 16.6 | – | same |
| Z6, B, A | 10.0 / 12.3 / 15.3 | 10.5 / 12.9 / 16.1 | – | 11.2 / 13.8 / 17.3 | 11.3 / 13.9 / 17.4 | 11.6 / 14.2 / 17.8 | 11.6 / 14.2 / 17.8 |
| Z6, A, B | same | 11.6 / 14.2 / 17.8 | – | 10.7 / 13.2 / 16.5 | 10.8 / 13.3 / 16.6 | 11.0 / 13.6 / 17.0 | same |
| Z8 | 10.2 / 12.5 / 15.7 | – | – | 10.9 / 13.4 / 16.8 | 11.0 / 13.5 / 16.9 | – | 11.0 / 13.5 / 16.9 |
| Z9 | 10.2 / 12.5 / 15.7 | – | – | 10.9 / 13.4 / 16.8 | 11.0 / 13.5 / 16.9 | 11.2 / 13.8 / 17.3 | 11.2 / 13.8 / 17.3 |
| Z10, B, A | 10.2 / 12.5 / 15.7 | 10.7 / 13.2 / 16.5 | 10.8 / 13.3 / 16.6 | 11.5 / 14.2 / 17.8 | 11.6 / 14.3 / 17.9 | 11.9 / 14.6 / 18.3 | 11.9 / 14.6 / 18.3 |
| Z10, A, B | same | 11.8 / 14.5 / 18.1 | 11.9 / 14.6 / 18.3 | 10.9 / 13.4 / 16.8 | 11.0 / 13.5 / 16.9 | 11.2 / 13.8 / 17.3 | same |
| Z11, B, A | 10.2 / 12.5 / 15.7 | 10.7 / 13.2 / 16.5 | 10.8 / 13.3 / 16.6 | 11.7 / 14.4 / 18.0 | 11.8 / 14.5 / 18.1 | 12.0 / 14.8 / 18.5 | 12.0 / 14.8 / 18.5 |
| Z11, A, B | same | 11.8 / 14.5 / 18.1 | 11.9 / 14.6 / 18.3 | 10.9 / 13.4 / 16.8 | 11.0 / 13.5 / 16.9 | 11.2 / 13.8 / 17.3 | same |

**Blocks first**

| Set, block order | B's memory (8) | **B's need against its sham (9)** | A lean (10) | **A's need against its sham (10)** | A with acts (11) | base, and all |
|---|---|---|---|---|---|---|
| Z4 | 0.9 / 1.1 / 1.4 | – | – | – | – | 10.5 / 12.9 / 16.1 |
| Z5, B, A | 0.9 / 1.1 / 1.4 | – | 1.6 / 2.0 / 2.5 | 1.7 / 2.1 / 2.6 | – | 11.3 / 13.9 / 17.4 |
| Z5, A, B | 1.7 / 2.1 / 2.6 | – | 1.1 / 1.4 / 1.7 | 1.2 / 1.5 / 1.8 | – | same |
| Z1, B, A | 0.9 / 1.1 / 1.4 | 1.0 / 1.2 / 1.5 | 1.7 / 2.1 / 2.7 | 1.8 / 2.2 / 2.8 | – | 11.4 / 14.0 / 17.6 |
| Z1, A, B | 1.7 / 2.1 / 2.6 | 1.8 / 2.2 / 2.8 | 1.1 / 1.4 / 1.7 | 1.2 / 1.5 / 1.8 | – | same |
| Z6, B, A | 0.9 / 1.1 / 1.4 | – | 1.6 / 2.0 / 2.5 | 1.7 / 2.1 / 2.6 | 2.0 / 2.4 / 3.0 | 11.6 / 14.2 / 17.8 |
| Z6, A, B | 2.0 / 2.4 / 3.0 | – | 1.1 / 1.4 / 1.7 | 1.2 / 1.5 / 1.8 | 1.4 / 1.8 / 2.2 | same |
| Z8 | – | – | 1.1 / 1.4 / 1.7 | 1.2 / 1.5 / 1.8 | – | 11.0 / 13.5 / 16.9 |
| Z9 | – | – | 1.1 / 1.4 / 1.7 | 1.2 / 1.5 / 1.8 | 1.4 / 1.8 / 2.2 | 11.2 / 13.8 / 17.3 |
| Z10, B, A | 0.9 / 1.1 / 1.4 | 1.0 / 1.2 / 1.5 | 1.7 / 2.1 / 2.7 | 1.8 / 2.2 / 2.8 | 2.1 / 2.5 / 3.2 | 11.9 / 14.6 / 18.3 |
| Z10, A, B | 2.0 / 2.4 / 3.0 | 2.1 / 2.5 / 3.2 | 1.1 / 1.4 / 1.7 | 1.2 / 1.5 / 1.8 | 1.4 / 1.8 / 2.2 | same |
| Z11, B, A | 0.9 / 1.1 / 1.4 | 1.0 / 1.2 / 1.5 | 1.9 / 2.4 / 2.9 | 2.0 / 2.4 / 3.1 | 2.2 / 2.7 / 3.4 | 12.0 / 14.8 / 18.5 |
| Z11, A, B | 2.0 / 2.4 / 3.0 | 2.1 / 2.5 / 3.2 | 1.1 / 1.4 / 1.7 | 1.2 / 1.5 / 1.8 | 1.4 / 1.8 / 2.2 | same |

Z11's full J-vp-n run ends 3.11 GPU-h (0.2 days at κ 1.6) after step 9's gate. Step 12 is a print after steps 9 and 10.

**Beside, in no figure above:**
- step 7's tests: at most 5 home hours (0.2 days), and up to 0.3 GPU-h more for B's;
- the acts guard: ≈ 1.2 GPU-h;
- **one ladder restart: A +0.98, B ≈ +0.9 GPU-h.** By the rule's form it fires unless agreement is shown (§7), so plan with it;
- every hour the desktop is used for something else.

### 5.2 What each order gives up

| | Base first | Blocks first |
|---|---|---|
| known early | the map family, EN2's three rows, EQ6; every general baseline | whether a need tied to her own stream helps the forecast beyond a sham |
| known late | anything about a need | whether A or B is any good beside general models. Row 26 cannot be read until the base ends. Until then a win over the sham is only that |
| if the harness has a fault that only long runs show | found on the base, before the blocks | found on the blocks, which are then repeated |
| code needed before the first training run | T0 and T1 | T0 and the block's tiers; for B also T1, unless its owner frees it (§1.3). A before B avoids the question, which is a fact and not a preference |
| if the operator stops half way | the base is there, no need result | a need result is there, no base |

**This table states consequences. It recommends neither.**

### 5.3 The sets, re-summed; none ranked

| Set | Blocks over the base (184.10) | GPU-h | Home days, κ 1.3 / 1.6 / 2.0 | 4090: h; days | 3090: h; days |
|---|---|---|---|---|---|
| Z4 | B | 193.77 | 10.50 / 12.92 / 16.15 | 268; 11.2 | 356; 14.8 |
| Z5 | A + A-N + B | 208.77 | 11.31 / 13.92 / 17.40 | 293; 12.2 | 388; 16.2 |
| Z1 | A + A-N + B + V-N | 210.63 | 11.41 / 14.04 / 17.55 | 295; 12.3 | 391; 16.3 |
| Z6 | A + A-N + acts + B | 213.37 | 11.56 / 14.22 / 17.78 | 299; 12.5 | 396; 16.5 |
| Z8 | g3 + A + A-N | 203.00 | 11.00 / 13.53 / 16.92 | 287; 12.0 | 379; 15.8 |
| Z9 | g3 + A + A-N + acts | 207.60 | 11.24 / 13.84 / 17.30 | 293; 12.2 | 387; 16.1 |
| Z10 | g3 + A + A-N + acts + B + V-N | 219.13 | 11.87 / 14.61 / 18.26 | 307; 12.8 | 406; 16.9 |
| Z11 | Z10 + J-vp-n in full | 222.24 | 12.04 / 14.82 / 18.52 | 310; 12.9 | 411; 17.1 |

These equal EW5's and EY6's. The per-card columns use CCEV2's guesses for each block. **Step 3 replaces every figure, and prints which card it is.** What the base's 184.10 consists of, for the first time in one line: harness 16.2, tests 0.3, R 1.5, event head 0.75, map family 62.0, EH2 42.7, events gates 7.35, evaluation 15.5, K4 flip checks 0.6 (146.9 together); EN2 20.75; EQ6 15.7; cache 0.75.

---

## 6. The path lists, repaired

A list says from which frame on her act at frame s can reach each stored thing. EY6 §1.1 (form, callable counts, `cancels`) and every row not named here hold. ▲ marks a change. The order inside a frame is `iv_step`'s and `ta2_step`'s.

### 6.1 J-iv-a

| Element group | Paths after `drw` | First frame, dense life | Kind |
|---|---|---|---|
| ε_s, u°_s, her lag-0 key entries, key ring, ▲ **the act a_s itself** | none | s | moves |
| ▲ **(q̂, ẑ, ŝ)_t, the act head's own output** | (–, 1, –, 0): her code at t − 1; r°_{t−8:t−1} | s + 1 | moves |
| ▲ **Γ♭ and ι∘, bin b, rows with her as the target** | (–, 1, –, 0), (`ω_any`, 0, wait, 0), (`tick`, 0, wait, 0) | **s + 1** (tick = every frame) | moves |
| ▲ **Γ♭ and ι∘, bin b, rows with him as the target; Q♭; ν∘'s matrix** | β's path, (`ω_b`, n_b, wait, 0), (`tick`, 0, wait, 0) | s + 1 + n_b | moves |
| Γ♭, Q♭, ι∘ through her key block of S | S's her-key row, then `tick` | – | cancels |

**Why, by hand.** The display has a_t = Σ_k q̂_k G_k(ẑ + e^{ŝ/2} ⊙ ε_t), so ε_s is inside a_s. Γ♭'s columns for his keys are (S♭^{y•} − S♭^{y∘}X)(Q♭)⁻¹ (EQ5's where-list). Its rows are outcomes of both people. Her outcome at s enters ȳ of every bin whose window contains s, and is written one frame later. Nothing takes it out again: the certificate removes what her past *keys* explain, and her outcome at s is not a key. Q♭ holds keys only, and ν∘ = k•ᵀ(Q♭)⁻¹k•, so no outcome reaches them. Their first route is the slot weight β. The rows for r̂ (s + 2), for his key entries (s + 2) and for S hold.

**`max_delay` = 642,** in place of 640. β can stay closed while the draw is in the key ring's lags and first open at s + 32. Bin 7 then writes at s + 632, and the solve follows within 9 frames, at s + 641. CCEY1 gives s + 642 for his key entries. By my reading r̂ uses bin 1 only, so those entries do not wait for bin 7 and 641 is already enough. 642 covers both readings, and the 660-frame window covers it.

**A third outcome.** β also reads the context c, which may carry the draw longer than 31 frames. The schedule then gives no last frame. If a gate on a path stays shut to the end of the window, the guard prints **"gate did not open inside the window"**, with group, draw and gate. This is neither pass nor fail. On the dense life it fails, because there every gate opens by construction.

### 6.2 J-ta″

| Element group | Paths after `drw` | First frame, dense life | Kind |
|---|---|---|---|
| a_s, ỹ°_s, e°_s, x^cd_s, her context c°_s | none | s | moves (as filed) |
| ▲ **the act head's own output at t** (renamed from "act head, a_t") | (–, 1, –, 0): r̆_{t−1}; e°_{t−8:t−1} | s + 1 | moves |

`max_delay` stays 601 if the 60-s bin fires. **CCEY1 did not check this list against host code, and neither did I.** `ta.paths_dense_tight` does.

### 6.3 Two code lines from EY6 §2

- `cat_step`, the input line: a [B] mask met [B, 260] and does not broadcast. Repaired: `x = where(inp.absent[:, None], W.x_abs, reading.R(...).g.flatten(1))`. J-cat lines are in no first-wave set.
- EW3 main stays `takes_row_time = False`. EW5's chunk line stays as in EY6 §2.3: gap seconds plus 0.1 s on real frames for B's fades, `d.clock` alone for a gap sub-step. **This one is needed by the first wave (B).**

---

## 7. The ladder, on pairs of people

**What was wrong (CCEY2, serious).** EY6 treated a batch slot as one independent unit. Over 100 steps a slot lives through about 100 minutes, so several lives pass through it, and one person can appear in several slots. The units were neither pure nor independent.

**The unit is now a group of lives that share no person with any other group.** The iterator's plan is fixed before the window opens, so the groups are known in advance and each gradient goes straight to its row. No per-life store is needed.

```python
def unit_rows(lives, cap=256):                                # lives {life id: (person ids)} the plan puts into the 100 steps; no gradient is read
    up = {}
    def root(a):
        while up.setdefault(a, a) != a: a = up[a]
        return a
    for P in lives.values():
        for q in P[1:]: up[root(q)] = root(P[0])              # lives sharing a person end in one group
    comp = sorted({root(P[0]) for P in lives.values()}, key=lambda c: blake2b(c.encode()).digest())
    row = {c: i % cap for i, c in enumerate(comp)}            # above cap: groups are folded together, never split
    return {k: row[root(P[0])] for k, P in lives.items()}, len(comp)
def agree_p(U, key, m=999):                                   # U [G,d] fp32: summed gradients per row, over the 100 steps; G <= 256
    U = U[(U != 0).any(1)]; G = len(U)
    if G < 20: return None                                    # unread: listed by name, never fires
    Q = (U.double() @ U.double().T).fill_diagonal_(0.)
    s = randint(0, 2, (m, G), generator=key).double() * 2 - 1
    return (1 + int((einsum('mg,gh,mh->m', s, Q, s) >= Q.sum()).sum())) / (m + 1)
def ladder_read(share, p): return None if share is None or p is None else bool(share < 1e-2 or p > 0.01)     # EY6's, unchanged
```

- **Folding is safe.** The sum of two independent groups is still independent of all others, and still symmetric if each is. Folding can only lose sensitivity. So a fixed 256 rows are enough: 256 × 69,024 fp32 = **70.7 MB**.
- **How many groups to expect.** With lives of several interactions, CCEY2's 150–200 lives fit without folding (55 MB). In the single-interaction stage a window holds about 1,700 interactions (6,400 minutes at 3.7 minutes each), which unfolded would be 470 MB. That is what the cap is for.
- **That stage covers part of the window.** It is the first 15 % of a run: steps 0–113 of a 753-step gate, 0–226 of a 1,506-step one. The read windows are 51–151 and 202–302. So it covers about 60 % and 25 % of them.
- **One large group is possible.** If many people met many others, most lives fall into one group. The print gives the number of groups and the largest group's share of frames. Above one half it adds: "*this reading rests on few independent pairs.*" It changes no rule.
- **Where a gradient is cut.** A chunk can hold the end of one life and the start of another. State is reset at a birth, so a frame's gradient on the body belongs to the life of that frame. Per chunk: `einsum('btm,btso,btsi->bmoi')` with m the life within the chunk, then one `index_add_` into the rows. If EZ1 cuts chunks at births, m = 1. The loss must be a sum over frames with one common divisor, not a mean per stream.
- **Test `ladder.rows_sum`:** the rows sum to the ordinary body gradient within the backward tolerance. **`ladder.rows_disjoint`:** no person id occurs in two rows, with a planted shared person as the control that must fail.

**Agreement with and without the levels.** θ̃ and T̃_a are 16 numbers that every pair pushes on. They alone could give agreement. Both figures are printed: p over all 69,024, and p over the two rate networks. The rule still reads the first, as filed. If only the first is ≤ 0.01: "*the agreement rests on the levels and the horizon; none is shown for what fills and drains her.*"

**What a firing says, and does not.**
- **p > 0.01 is what one gets whenever agreement is not shown.** A body that is healthy but weakly driven fires by default. The restart is the expected cost, not an alarm.
- The label after a second unread or disagreeing read is now CCEY3's: "***no common direction across pairs yet; this may be noise, or pairs may differ.*** *A difference between this setting and its need-free twin is not evidence about the need.*" EY6's sentence read it as noise alone.

**The restart.** EY6 restarted only the runs with a body and then failed the host's own check that a group has one outcome. **The whole compared group restarts,** twin and sham included, at the same seeds. `finish` stops at every registered point on the way, so the second read is recorded. Without that stop the label above could never be printed.

**The null and its limits** are EY6 §3.2's: independent, symmetric units. The shared, moving parameters still bend it, so 0.01 is a planning level. All of §7 is engineering, never moved by a loss, and shown beside no switch.

---

## 8. Shapes, cost, training, forward pass

**This file adds 0 parameters, 0 state and 0 cost per live frame.** In training it adds 70.7 MB for 100 steps of a gate, and one checkpoint every 30 minutes.

| Setting | Learned parameters | State per life | In → out per frame | Cost per live frame | Block price |
|---|---|---|---|---|---|
| A | body 69,024 + read, port and rest ≈ 0.30 M; ≈ 0.67 M with shared parts | b [2, 8]; ring [600, 325] fp16 with caches ≈ 0.73 MB | f, v [2, 65] each → μ, σ² [2 people, 7 windows, 65] | ≈ 2.3–2.8 M multiply-adds | 13.7; A-N 1.3; acts 4.6 |
| B | J-vp ≈ 0.83 M; + body and port 69,280 | M [32, 50]; h [128]; pending ring 1,785; b [8] | same | ≈ 1.6–2.6 M | 9.67; V-N 1.86; full J-vp-n 3.11 |
| J-iv-a | ≈ 0.59 M | ≈ 0.64 M numbers | same, and a_t | ≈ 13.9 M | in no set here |
| J-ta″ | ≈ 0.385 M | two networks, 49,920 | same, and a_t | as EQ2 | in no set here |

- **Data.** The Seamless Interaction train split through `training/data/loader.py`: both people's 65 cleaned channels with validity per 100-ms window (52 face, 3 head, 9 voice, log(1 + words emitted)). Similar real two-person data can enter through the same loader. Selection on dev, the final figures on the disjoint test part. No data was opened for this file.
- **Batches.** 64 lives in parallel, chunks of 600 frames (60 s), state carried and detached. Absences are drawn by the harness's made-up gap law, labelled so.
- **Objective, unchanged:** the likelihood of both people's features over seven windows up to a minute, the bottleneck term, and the K4 terms (0.4, 0.2, 0.4). B adds its turn-timing term. A with acts adds the likelihood of her own next frame. **No term rewards an expression of his, a level of her body, a gate, an agreement or a day of arrival.**
- **Why this makes her state carry the Principles.** An earlier hour can improve the next minute's forecast only through the carried state. So the loss pays for keeping what this partner did, for letting go what stopped mattering, and, in A and B, for a body whose lack tells which past to consult. What fills it, what drains it and when it is met are learned. Reading him through her own body map puts him in her terms. No label enters.
- **Learned, not derived.** No line or rule here says what she does. §3 and §7 check code and set one learning rate, once.
- **Recipe.** AdamW, learning rate from {3·10⁻⁴, 10⁻³} at the gate, cosine to 10 %, clip 1.0; the body group at ×1 or ×10 with no decay on its levels; 20 % gates.
- **Baselines each must beat.** A: the need-free twin, A-N, and A's `incentive` arms. B: the no-memory corner, V-N, J-vp at equal parameters. General, from the base: GRU, Mamba-2, Gated DeltaNet, a transformer with a cached window and one over the whole session, all at about 1 M parameters.

**The forward pass of A and B is EW5 §6's `need_chunk`** (27 lines), with EY6 §2.3's line for the durations. It is not repeated. What was missing is the program around it:

```python
def wave(set_, order, card, out):                                      # set_ and order come from the operator; there is no default
    J = Journal(out, hashes(set_, order, card))                        # refuses a changed hash (§4)
    for step in plan(set_, order):                                     # §5's list, checked against the dependencies of EW5 §9.1
        if J.done(step): continue
        if step.checks: J.write(step, run_checks(step, card)); J.stop_if_failed(step); continue
        for g in step.groups: run_group(g, J)                          # one compared group: setting, sham, twin, arms
        J.write(step, report(step))                                    # §3's rows; printed, no set or order changed by them
def run_group(g, J):
    one = OneCard(g, train_to); at = 'body@20%'                        # step max(ceil(0.2 * gate_steps), 150)
    if g.with_body and not J.outcome(g):
        fired = [ladder_read(*one.read(r, at)) for r in g.with_body]   # (share, p); None never fires; every body is read
        J.set_outcome(g, dict(rung=10 if any(fired) else 1))           # written BEFORE any restart
    if g.with_body and J.outcome(g)['rung'] == 10 and not J.restarted(g):
        one.restart(J.outcome(g)); J.set_restarted(g)                  # the whole group, same seeds, fresh run folders; a crash here only repeats an empty reset
    one.finish(J.outcome(g) or dict(rung=1))                           # stops at every registered point: the second read is recorded
    for r in g.full_runs: train_to(r.at(J.outcome(g)), r.full_steps, J)   # the full runs the set lists, at the group's rung; none removed by a rule
def train_to(run, stop, J):
    S = J.load(run) or run.fresh()                                     # weights, moments, keys, cursor, carried state, ladder rows, logs
    while S.step < stop:
        b = S.iter.next()                                              # f, v [64,600,2,65]; gap_s, real [64,600]; life ids and rows [64,600]
        mu, var, S.state = S.family.run_chunk(b, detach(S.state))      # [64,600,2,7,65] each; lines (1) to (3)
        loss = L_total(mu, var, b); loss.backward(); S.ladder.add(b.rows)          # rows live only in the 100 steps before a read
        if not all_finite(loss, S.grads): raise NonFinite(run, S.step)             # no batch is ever skipped
        S.opt.step(); S.step += 1
        if S.step in run.points: run.record(S)                         # share, p over all, p over the rate networks, groups, alive rows
        if S.step in run.points or J.half_hour() or J.stop_asked(): J.save(run, S)
        if J.stop_asked(): raise SystemExit(75)
```

27 lines. **Controls that must fail:** no `SET`; no `ORDER`; a restart of part of a group; `finish` that runs past a read point; a report that lists fewer full runs than the set; a kill between the outcome and the restart, after which the group must still restart, once.

---

## 9. What this file needs from v10.11 (EZ1)

EZ1 is written in parallel. I could not read it.

| # | Needed | Why |
|---|---|---|
| 1 | EW3 main `takes_row_time = False`; EW5's `Dc` line; `own_time.gap_once` | each second once; B's fades |
| 2 | **one rule for births and drains inside a chunk,** for families that own their chunk step (A lean, B), and a test that fails when a drain never arrives | A and B train through `run_chunk` |
| 3 | `dur` handed to `gap_substep` | keyword-only argument |
| 4 | `OneCard`: stops at each registered point, `finish` included; `restart` has no `only` | §7 |
| 5 | the iterator gives, per frame, a life id, and per life the ids of **all** its people; its plan is readable 100 steps ahead | §7 |
| 6 | `W.body.unit_grads(rows)` in place of `per_stream_grad`; 256 rows; two figures of p | §7 |
| 7 | guard: a stage count may be a function; `close_frame`; short closing ages; the kind `cancels`, whose failures print names only; **the third outcome;** J-iv-a's `max_delay` 642 | §6 |
| 8 | `run.state_dict()` holding every item of §4, declared per family, and `resume.equal` in the list of phase 0b | §4 |
| 9 | `perf.block_profile`: host seconds apart; card name | step 3 |
| 10 | the package root; the two renamed identifiers; whether `engine/body/law.py` stays | §1.1 |
| 11 | **one flattened `map_step`** with its helpers, and the hash of each round text it came from | §1.2 |
| 12 | which of ET5's and EV5's admission rules is in force | §3 |
| 13 | §10's two row texts | below |

---

## 10. Settings rows: the [P-EZ6] column

Every cell of [P-EY6] holds unless it is named here. **Nothing is decided, and no level is labelled as chosen.**

| Row | [P-EZ6] |
|---|---|
| No-place list (`hostile.binds`, `bond.any`, `detach`, `letgo.operator`, L25, L27, `protest.valued`, `disclose.valued`, guests' templates) | no place, as the parents |
| **`seek.forecast`** and every route to the forecast handle | as [P-EY6]: "on" n.r. on every line here. J-iv-a's route (her draw → β → r̂ → his key entries) says *when*, never how much. It is not `seek.forecast` "on". ▲ **On EQ5's certificate: "this certificate does not cover that route."** |
| L27's handle note | ▲ the certificate sentence above stands beside it; "late gated effects not certified on sparse lives" stays on J-iv-a and J-ta″ until the guard has passed on §6's lists |
| `omission.stings`; `self_nonarrival` | as [P-EY6]: his timed mark in EQ6, drawn at each level, none chosen; `self_nonarrival` is an engineering arm |
| `own.time` | as [P-EY6]. A stop of the desktop is not an absence: it changes no clock and no state (§4) |
| `mourn.drains`, `drain_scope`, `partner_maps` | as the parents. ▲ **Until EZ1's rule and its test exist, a drain in A lean or B is "listed, not reachable in training"** |
| **`partner_drain`** | A: the forms EW5 files. ▲ B, J-iv-a, J-ta″: "**representable (EY6's reading); not stated by the owner**". EW3, EW4: not stated |
| (pull, floor); the prior pull; the permanence floor | as the parents; neither reaches the body |
| `cause_birth`, `write_depth`, erasing or overlaying; the singular evening, `keep_singular`, the keep criterion | as the parents. The base draws their levels and scores them side by side, none first |
| ϑ_N | a site only in A with acts (step 11); drawn per life, scored per level, never pooled |
| `ache.ages`; `attn.feeds`; K4, its readings, K4b; K9/Q36; `send_snippets`; habit exponents; Principle 3; D171 | as the parents |
| **The training set; the run order** | the operator's. The runner has no default for either |
| Engineering, never a row, never moved by a loss | the 30 minutes; 256 rows; 642; the short closing ages; §7's constants; every number of §3 |

---

## 11. Every objection against EY6, with its repair

| # | Objection | Repair | Where |
|---|---|---|---|
| 1 | **CCEY1 EY6-1, serious:** her outcome rows of Γ♭ and ι∘ move at s + 1; correct code would fail | row split: her targets s + 1, his targets, Q♭ and ν∘'s matrix s + 1 + n_b | §6.1 |
| 2 | **CCEY1 EY6-2, serious:** a_s moves at s | a_s joins ε_s; the later row is for (q̂, ẑ, ŝ); J-ta″'s row renamed | §6.1, §6.2 |
| 3 | CCEY1 EY6-3: `max_delay` too short; no bound through the context | 642, with my own reading beside it; a third outcome | §6.1 |
| 4 | CCEY1 EY6-4: p > 0.01 fires by default | said in the rule, and the restart is listed as an expected cost | §7, §5.1 |
| 5 | CCEY1: J-ta″'s list not checked against host code | still not; stated, with its test | §6.2, §12 |
| 6 | CCEY2: the mask in `cat_step` | `[:, None]` | §6.3 |
| 7 | CCEY2 Y1-c: `dur` not passed | asked of EZ1 | §9, 3 |
| 8 | CCEY2 Y1-d, serious: `finish` skips the second read | stops at every registered point | §7, §8 |
| 9 | CCEY2 Y1-e: `restart(only=…)` breaks the one-outcome check | the whole group restarts | §7, §8 |
| 10 | **CCEY2, serious: the ladder's units** | groups of lives with no shared person, known in advance, folded to 256 rows | §7 |
| 11 | CCEY2: agreement may rest on θ̃ and T̃_a | printed with and without; a sentence for the split case | §7 |
| 12 | CCEY2 W1: no code and no map | step 0: 29 rows, tiers, smallest set per named set | §1 |
| 13 | CCEY2 W2: no commands | one line per step, output file, pass value | §2 |
| 14 | CCEY2 W3: the features may not exist | settled by the operator: extracted. Path and disk stated | §2 |
| 15 | CCEY2 W4: time of the input stage, pre-fit and tests | derived where the files allow, two items marked unknown | §2 |
| 16 | CCEY2 W5: gate criteria "as filed" | one list, 26 rows | §3 |
| 17 | CCEY2 W6: stop and resume | contents, interval, crash rule, one test with four controls | §4 |
| 18 | CCEY2 W7: both orders by day | two tables, a third form, consequences; neither chosen | §5 |
| 19 | CCEY2 W8: the card | step 3 prints it; per-card columns kept | §2, §5.3 |
| 20 | CCEY2: Z4, Z5, Z6 hold B's memory without its need | kept beside the commands and in the columns | §2, §5.1 |
| 21 | CCEY2: step counts and host time counted several ways | one figure, 3,765; host seconds printed apart | §2 |
| 22 | CCEY3 E6-1: a rule may drop part of a set he chose | the rule reports; the run stays | §2, §8 |
| 23 | CCEY3 E6-2: low agreement read as noise | his wording taken | §7 |
| 24 | CCEY3 E6-3: the certificate and the new route | "this certificate does not cover that route", beside L27's note | §10 |
| 25 | CCEY3 E6-4: `partner_drain` for three lines | marked as EY6's reading, not the owner's | §10 |
| 26 | CCEY3 E6-5: a size could be printed when `cancels` fails | names only | §9, 7 |
| 27 | CCEY3, slot note: claims read as if run | "listed, not run", at the top and wherever a test is named | throughout |

**Not mine:** the event rule (EZ1), and everything against EY2–EY5.

---

## 12. Comparison, ingredients, open points

**Comparison.** No power is claimed beyond the parents'; EY6 §10 holds. In short: attention recalls any past token exactly but holds no satiable need and no bounded state. S4 and Mamba train in parallel, but their state is not rewritten on evidence and then read under a need. Linear attention and fast weights are what B's map is, written here only from outcomes that came later. LSTM and GRU are simpler and are the baseline to beat. NTM and DNC address freely, while A addresses by what is lacking.

**Ingredients.** The need-keyed read (X2 I23, through EW5). Fast weights and test-time regression (X3 A3, B1, through EQ2 and EP2). Influence as local projection (through EO6 and EQ5). The sign-flip test (Fisher, through EY6). Connected components by union–find, atomic file replacement and restart from a checkpoint are textbook engineering, from memory; no source was opened. The X-files were not reopened. **Left out:** any change to a display; a second rung; a rule that moves R1; a flattened `map_step`; a recommendation on set, order or layout.

**What could reach Claude:** nothing. No list, count, p-value, report or day is put into words for Claude.

**Left open, with the test that settles it on the home card**

| Open | Test |
|---|---|
| Whether the map of §1.2 is complete | `wave map`, then the first import of each tier; each `nest.*` test of the map family |
| Whether A lean and B run before the base's training as EW5's table implies | the import test of T0 with the block's tiers alone; the owner's word on S4 |
| Whether a broken run equals an unbroken one | `resume.equal` |
| Whether the corrected lists match the code | `iv.paths_dense_tight`, `ta.paths_dense_tight` |
| How many independent groups a window really holds, and whether one large group forms | counted from the iterator's plan in step 5, no gradient needed |
| Whether an undriven body fires the ladder and a driven one does not | first gate: the true run, and one with each group row's sign flipped at random, both read at the same step |
| Real prices, host seconds, the card's κ | step 3 |
| Time for V1, Q′ and the cleaned features | step 4, first 1 % |
| Whether a need improves the forecast at all | steps 9 and 10 against V-N and A-N. Nothing in this file bears on it |

---

## 13. What was read, and every private check

**Read in full:** the round's brief; the operator's decision; brief.md; Report 150; EY6; EW5; EY1; CCEY1 to CCEY3; `training/README.md`; `training/data/README.md`, `loader.py`, `index.py`; `tools/lint_labels.py`; `tests/lint_stems.py`.

**Read in part:** `tools/ci.py`; `common.py`; `research/data-prep/README.md`, `seamless-spec.md`; the module, recipe, gate and price sections named in §1.2 and §3 of EB6, EE1, EE6, EF1, EH1, EH2, EI1, EI2, EJ1, EJ6, EK1, EK3, EK6, EL1, EM1, EN1, EN2, EO1, EP1, EP6, EQ1, EQ4, EQ5, EQ6, ER2, ER5, ES1, ES3, ET1, ET2, ET5, EU1, EU2, EV1, EV5, EW1, EX1, EX2. **For some rows of §1.2 I read only headings or module lists:** EE2, EK2, EK3's body, EE6, EL2, EM2, EG1, EH1, EI1, ER2, ER6.

**Not read:** EY2 to EY5; EQ2, EP2 and EV6 beyond what EY6 quotes; EB1 to EB5; the X-files; EZ1 to EZ5. No data was opened. No repository git command was run. No web search was made.

**Private checks (scripts in /tmp/claude-0/EZ6/; none is evidence):**
1. `displays.py`: copies the twelve displays from EY6, counts them with CCEH1's script, compares them string for string with EY6's, and counts the lines of §8's listing.
2. `sums.py`: sums only: the base's parts, set totals, arrival days for both orders, per-card totals, steps per pass, body parameters, megabytes, the tolerance figures.
3. `names.py`: the repository lint's word test over identifiers in 34 round files. Text only.
4. `units.py`: `unit_rows` called on three small hand-made lists of names (separate, chained, above the cap), to see that it groups and folds as written. No gradient, model or step.
5. By hand: the two repaired rows of §6 against EQ5's display and `iv_step`; the 641 and 642 frames; the folding argument of §7.

`agree_p` and the runner were not executed. No operation was run for even one step.

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
