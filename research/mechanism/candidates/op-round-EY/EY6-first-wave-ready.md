# EY6: the first wave made ready

Designer EY6, round EY, 2026-12-22. Slot: the EY6 row of op-round-EY/00-brief.md. Deepens EW5, EW6, EW3 and EW4 (op-round-EW/) with EX2. Hosted as **[P-EY6]**, attachment points Y-1 to Y-5 of EY1's v10.10. This file adds no setting, state, parameter, row or loss term, and chooses nothing.

## Count and length, first

- **Every setting here is one operation of three display lines, each one assignment** (a tuple counts as one, CCES1's R-S1).
- **Every display is the same length as its parent's: 0 tokens added, 0 removed.** The displays were copied by script and compared string for string. What this file adds is code, lists and one engineering rule, all outside the displays.
- **Convention:** CCEH1's `len.py`, unchanged, labels included; CCEN1's R-N1, CCEO1's R-O1 to R-O6, CCER1's state-rule column. "Displayed" is the script's raw figure; R wr. adds R written out where the parent's display names it as a symbol.

| Setting | Lines | Displayed | R wr. (binding) | Parent | Change |
|---|---|---|---|---|---|
| A, J-allo-a | 219 / 123 / 120 | 462 | 541 | EW5 | **0** |
| B, J-vp-n | 365 / 167 / 114 | 646 | 749 | EW5 | **0** |
| J-iv-a (with the Schur null) | 266 / 91 / 435 | 792 (R already written out) | 792 | EQ5 through EV6, EW6 | **0** |
| J-ta″ (`line`) | 161 / 163 / 399 | 723 (R already written out) | 723 | EQ2 through EV6, EW6 | **0** |
| EW3 main | 176 / 93 / 123 | 392 | 495 | EW3 | **0**, not reprinted |
| EW4 main; J-cat-b; J-cat-b·n; J-sm·cat | as filed | as filed | 546; 704; 793; 701 | EW4 | **0**, not reprinted |
| EW6's record line; J-ct-ag·h | as filed | as filed | 1,020; 725 | EW6 | **0**, not reprinted |

**Order:** equations; the two path lists (§1); the two restated steps (§2); the ladder rule (§3); the yes/no print (§4); the first wave step by step (§5); every objection with its repair (§6); training, cost, forward pass (§7, §8); settings rows (§9); comparison and ingredients (§10); what is needed from v10.10 (§11); open points (§12); reading and checks (§13).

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

Where-lists hold as filed: EW5 for A and B, EQ5 and EV6 §4.3 (the Schur null) for J-iv-a, EQ2 and EV6 §4.4 for J-ta″.

**In words.** In A and B her body has levels that move with what she receives. What is lacking changes what she reads from her past, and nothing else. J-iv-a keeps, for seven horizons, how later moments followed from what each did. J-ta″ keeps a small network that this pair's own past keeps retraining. This file changes none of that. It says how to check, step by step, that the code is these lines before a long run is paid for.

---

## 1. Path lists for J-iv-a and J-ta″ (points Y-3 and Y-4)

### 1.1 How a list is written, and three things the two lines need

A list says, for each group of state elements, by which routes her act at real frame s can reach it, and the earliest frame each route allows. EX2 §1.2's form is kept: a path is a list of stages (gate name, count, `wait` or `exact`, post-delay), and the bound is the minimum over paths (EX2's Lemma W′: always a floor).

**(a) The root.** The tangent and the forced change enter at her draw ε_s. On the guard's synthetic lives her typed frame is the frame she rendered, a_s(ε_s), as it is live. So her own typed reading (r°_s, ỹ°_s) moves too. On recorded data it would not, and routes through her typed frames would go untested.

**(b) Some counts are not constants.** Both lines write late: a key or writer born at s is written when its window closes. EE1's schedule closes a window by the clock: record i closes bin h at the step whose time first passes T_i + e_{h+1}. After an absence of D seconds that takes *fewer real frames*. A fixed count of 10·e_{h+1} frames would then be too late a floor, and a correct program would fail the guard. So a count may be a function of the frame, read from the schedule:

```python
def closes(life, h):                          # stage count for bin h: real frames from birth at T to the step that closes it
    return lambda T: life.sched.close_frame(T, h) - T          # INF when an absence or a reset clears the record first
# in EY1's gated_bound, one line changes:    T += d(T) if callable(d) else d
```

On a life without absences this is the constant n_h = 10·e_{h+1}: 1, 5, 10, 20, 50, 150, 600 frames.

**(c) Two kinds of group.** `moves`: the guard asserts the floor on every life and equality on the dense life of the group. `cancels`: a route exists in the code, but the algebra says its effect is zero (a solve that removes her span). In floating point the tangent there is round-off, not zero, so a yes/no print would say "yes" and mean nothing. Such a group has no yes/no claim. Its zero is certified only by `guard.act_reader` at the family's certificate, with its own tolerance.

**The gate on her draw.** Every path starts with (`drw`, 0, exact, 0). For J-iv-a, `drw` = the draw is valid, and some component of W_ε ε_s lies strictly inside clip_ℓ. A saturated clip passes no tangent, though a forced change can still pass. Neither line has a change threshold on the draw. For J-ta″, `drw` = the draw is valid and strictly inside ±ε_max.

### 1.2 J-iv-a (EQ5's lines, `iv_step`'s order)

Order inside one frame: r̂ (from the previous frame) → u → k → β → decay → late write → solve (on the tick) → reads → r̂ for the next frame → push. n_b is `closes(life, b)`. Gates:

| Gate | Open when |
|---|---|
| `lag` | the draw's age in the key ring is 1 to 31. The age counts ring frames. Under `own.time` "moves" an absence ages the ring; under "only fades" it does not |
| `sup` | sparsemax has at least two slots active. With one active slot β is constant and passes nothing |
| `ω_b` | both seats valid at the key frame, and at least one valid frame of each seat in bin b's window |
| `tick` | the solve runs: every 10th frame and every chunk start (every frame in the first gate) |
| `clip•` | some component of his clipped innovation is strictly inside |

| Element group | Paths after `drw` | First frame on the dense life | Kind |
|---|---|---|---|
| ε_s, u°_s, her lag-0 key entries, key ring | none | s | moves |
| her typed reading r°_s; context c_s | none | s | moves |
| her lag outputs in k | (`lag`, 1, wait, 0) | s + 1 | moves |
| joint forecast Γk, his code, ν•, (μ, σ²) for both people | none (through k_s) | s | moves |
| her code | none (k_s and c_s are its inputs) | s | moves |
| act head, a_{t} | (–, 1, –, 0): code at t − 1; r°_{t−8:t−1} | s + 1 | moves |
| β | (`sup`, 1, wait, 0): β_t reads k_{t−1}, c_{t−1} | s + 1 | moves |
| r̂ used at t | β's path, then (–, 1, –, 0) | s + 2 | moves |
| **his key entries u•, his part of k, ν∘** | r̂'s path, then (`clip•`, 0, wait, 0) | **s + 2** | moves |
| his lag outputs | the row above, then (–, 1, –, 0) | s + 3 | moves |
| S, bin b: rows and columns of her key entries | (`ω_b`, n_b, exact, 0); and for m = 1…31: (`lag`, m, exact, 0), (`ω_b`, n_b, exact, 0) | s + n_b | moves |
| S, bin b: her outcome rows | (–, 1, –, 0): the frame is pushed after the write; then (`ω_any`, 0, wait, 0) | s + 1 | moves |
| S, bin b: his rows on his key entries; the slot mass n | β's path, then (`ω_b`, n_b, wait, 0) | s + 1 + n_b | moves |
| Γ, L, ι• , bin b | min of the three S rows above, then (`tick`, 0, wait, 0) | s + 1 (`tick` = every frame) | moves |
| Γ♭, Q♭, ι∘, bin b, **his block** | the slot-weight route: β's path, (`ω_b`, n_b, wait, 0), (`tick`, 0, wait, 0) | s + 1 + n_b | moves |
| Γ♭, Q♭, ι∘, through **her** block of S | S's her-key row, then (`tick`, 0, wait, 0) | — | **cancels** (T1, T2) |

- `ω_any` is open at t when a late write of bin b lands whose outcome window contains frame s. Its opening is read from the schedule.
- **Checked by hand against the display, entry by entry.** β_t reads k_{t−1}. r̂_t uses β_{t−1} and k_{t−1}. The write of bin b at t uses key and gate of t − τ_b. Bin 1 is one frame, so a key at s is first written at s + 1.
- **Where the code fixes what the display leaves open:** her outcome rows. `iv_step` pushes r_t at the end of the frame, after the write, so ȳ at t cannot hold frame t. If the host pushes first, the dense life shows movement at s, below the floor, and the guard fails. That is the test doing its work; the display's window (t − τ_b/2, t] then has to be read again by its owner.
- **A route worth stating plainly.** Her draw moves β one frame later. β weights r̂, so two frames later it moves *his* key entries and ν∘, which her code reads. EQ5's certificate (b) covers changes of the stored moments with β held (T1 to T3). It does not cover this route, and the certificate should say so. **It is not an estimate of her effect on him.** It is which of four slots forecasts him, chosen from what she has just done and seen. Her code already reads her own draw directly. Offered sentence for AC-7's row: "*her recent acts can change which part of her memory forecasts him; no estimate of what they did to him is read.*" Masking β's input would change the display and is not proposed.

**Longest count and `max_delay`.** The latest first arrival a schedule can force is: lag 31, plus bin 7's 600 frames, plus at most 9 frames to the next tick = **640**. The host's figure for ring families is 601, which is too short for this line. J-iv-a declares `max_delay = 640`.

**Test schedule.** As for J-allo-a, the list is symbolic in the closing ages. The eight lives use the short ages (1, 2, 3, 5, 10, 20, 40) frames: longest count 80, window 100. One further life uses the real ages: window 660. These are lengths of a test, not a setting.

### 1.3 J-ta″ (EQ2's lines, `ta2_step`'s order)

Order inside one frame: act head (from r̆ of the previous frame) → decay with (λ, η) formed at the previous frame → contexts → gather writers → sweep W₁ then W₂ → box → read → code° for the next act → (λ, η) for the next frame → ring append. The append comes after the write. E_h is `closes(life, h)`; ℋ is the set of bins the host lets fire.

| Gate | Open when |
|---|---|
| `wr°_h`, `wr•_h` | a writer of bin h is gathered this frame with nonzero weight for that person's rows: ω ⊙ m ⊙ ς > 0, m = presence × validity × `k4_write` × `self_write` |
| `fr°_h` | a writer of bin h is gathered whose target window contains frame s, with her rows valid |
| `disp^p` | W^p ≠ W₀^p, the pull is on, and the learned rate is above the floor, so λ matters |
| `step^p` | a writer of p is live and the trust clip and the box are not both binding on every element |

| Element group | Paths after `drw` | First frame on the dense life | Kind |
|---|---|---|---|
| a_s, ỹ°_s, e°_s, x^cd_s, her context c°_s | none | s | moves |
| his context c•_s, writers' contexts c^w_s | none | s, or never where the `strong` mask removes her typed block; the owner declares which | moves or no path |
| query q, reads o, (μ, σ²), code r̆_s; (λ, η) for s + 1 | none (through c_s) | s | moves |
| act head, a_t | (–, 1, –, 0): r̆_{t−1}; e°_{t−8:t−1} | s + 1 | moves |
| ring record of s (contexts, her target, keep flag) | none; the flag (–, 1, –, 0) | s; s + 1 | moves |
| her rows of a gathered target, bin h | (`fr°_h`, 1, wait, 0) | s + 1 | moves |
| **key k^i of the writer born at s, bin h ∈ ℋ** | (`wr°_h` or `wr•_h`, E_h, exact, 0) | s + E_h | moves |
| W° | (`disp°`, 1, wait, 0); (`step°`, 1, wait, 0); (`fr°_h`, 1, wait, 0); (`wr°_h`, E_h, wait, 0) | s + 1 | moves |
| **W•** | (`disp•`, 1, wait, 0); (`step•`, 1, wait, 0); (`wr•_h`, E_h, wait, 0) | **s + 1** | moves |
| later reads through W^p | that row, then none | s + 1; already moved at s | moves |

- **W• moves at s + 1, not only when a writer closes.** One rate vector and one step size, both read from her context c°, serve both people's networks. So her act changes how fast his network fades and how far it moves, one frame later. *What* it learns about him through her act arrives with the writer, at s + E_h. Offered sentence: "*her act changes at once how fast this memory of him moves, and only later what it holds.*"
- **Why the key has its own row.** On the dense life W• has already moved at s + 1, so its first frame says nothing about the later route. The gathered key k^i is an intermediate value the step already forms. Recording whether it moved certifies the route without a second run.
- **ℋ is not settled by the files I read.** EP2 and EQ2 say writers fire "at ≥ 2 s", and give J ≤ 14, which is two seats at all seven bins. The list is symbolic in ℋ; the owner's declaration fills it. If the 60-s bin is in ℋ, `max_delay` = 1 + 600 = **601**, the host's figure.
- **Test schedule:** short closing ages as in §1.2: longest count 41, window 61; one life at the real ages, window 621.
- **What stays labelled:** W₀• carries an association from training (AC-7), as EV6 states. The list does not touch it.

### 1.4 What the lists buy, and their price

- With them attached, the fallback label "late gated effects not certified on sparse lives" comes off J-iv-a and J-ta″ **only once the guard has passed on both**. Until then it stays beside the common sentence, L27's sentence and every result.
- **Price, a guess.** Rows per draw: J-iv-a 8 × 100 + 50 + 660 = 1,510; J-ta″ 8 × 61 + 50 + 621 = 1,159. EX2's tc and ctg line has 8 × 60.3 ≈ 482, for several forms, at 3.58 GPU-h. Each of these is one form at about 2.4 to 3.1 times the rows, with dearer solves. I plan ≈ 3 GPU-h each (1.5 to 9). `perf.block_profile` replaces it. It sits beside a set. **Neither line is in any EW5 set, so no total in §5 moves.**

---

## 2. EW3 §9.1 and EW4's `cat_step`, restated (points Y-1 and Y-2)

### 2.1 EW3's particle step

▲ marks every changed line. The rest is EW3's text, byte for byte. 30 lines.

```python
def ps_step(inp, sch, st, W, cfg, *, dur):                  # B streams, N particles, d = 64
    Z, l = st.Z, st.l                                      # [B,N,d] in [-1,1]^d; [B,N] normalised log-weights
    x, k = inp.x, inp.valid * inp.k4_write                 # [B,2,d_x] (via R under strong); k = 0 on gap rows
    d = dur['Z']                                           # gap seconds only; the row's own two lines follow (▲)
    ab = inp.absent[:, None]; clk, dfl = where(ab, d.clock, inp.dt), where(ab, d.flow, inp.dt)   # [B,1]; dt = 0.1 real, 0 pad (▲)
    e = W.E(torch.cat([x.flatten(1), torch.log1p(dfl)], -1))   # [B,128], once per frame, shared by all particles
    mg, lvg = W.G(Z)                                       # [B,N,2,d_r]; log-variance clamped to [-6, 6]
    ll = (k[:, None] * gauss_logpdf(readings(x)[:, None], mg, lvg)).sum(-1)   # [B,N,2]
    lg = torch.logsumexp(l + ll.sum(-1), 1)                # [B]: L_G's predictive term (untempered)
    u = inp.keep_n[:, None] * (W.beta * ll).sum(-1)        # [B,N] tempered evidence x keep multiplicity
    om = W.fade(clk, W.r_om, cfg)                          # [B,1]; 1 exactly under ps.exact_cell
    lam = log_softmax(om * l + (u - u.mean(1, keepdim=True)).clamp(-W.c, W.c), 1)   # line (1): lambda_t
    q = W.alpha * lam.exp() + (1 - W.alpha) / W.N          # [B,N] soft law, every stream
    qc = q.detach() if cfg.ps_grad == 'sg' else q          # arm (1.sg): the whole proposal stop-gradiented
    A = hard.categorical(q, inp.key_u, site='ps.anc')     # [B,N] inverse CDF on keys by real frame
    lc = lam.gather(1, A) - torch.log(qc.gather(1, A))     # [B,N] corrected, unnormalised log-weights
    rs = sch.resample[:, None]                             # [B,1] per-stream bit: real ticks only
    lm = rs[:, 0] * (torch.logsumexp(lc, 1) - math.log(W.N))   # [B] carried log-mass (ps.logmass)
    l = torch.where(rs, log_softmax(lc, 1), lam)           # line (1): ell_t
    Zp = Z.gather(1, torch.where(rs, A, W.idx)[..., None].expand_as(Z))   # [B,N,d] ancestors
    w0 = (torch.tanh(W.w0t) * inp.u.pull_on[:, None])[:, None]   # [B,1,d]; 0 on a pull-off stream (▲)
    ga = W.fade(clk[..., None], W.r_z, cfg)                # [B,1,d] relaxation (clock; floor-clamped)
    zf, ef = Zp.flatten(0, 1), e.repeat_interleave(W.N, 0) # [B*N,d], [B*N,128]
    s = W.s(torch.cat([zf, ef], -1)).clamp(math.log(1e-4), 0.)   # [B*N,d] log-variance, bounded
    g = W.gru(torch.cat([ef, (0.5 * s).exp() * inp.eps.flatten(0, 1)], -1), zf).view_as(Zp)  # noise inside
    g = torch.where(sch.held[:, None, None], Zp, g)        # 'only fades', per stream (drawn in training)
    Z = w0 + ga * (g - w0)                                 # line (2): stays in [-1,1]^d (P-B)
    mu, var, comp = W.read_mixture(Z, l, sch.horizons)     # line (3) on [B*N] rows
    aux = dict(comp=comp, lg=lg + lm, logmass=lm, ess_pre=1 / lam.exp().pow(2).sum(1), anc=A, rs=rs)
    return StepOut(None, mu, var, aux), st.replace(Z=Z, l=l)   # cd_her = None: acts refused
```

What changed, and why:

1. **Durations.** `dur['Z']` is the host's triple. It holds gap seconds only. The absence row reads the operator's clock and flow. A real frame reads 0.1 s for both, whatever the row says, so "only fades" cannot still her inside a session.
2. **EW3 main must declare `takes_row_time = False`. This differs from EY1 §3.1, and I think EY1's cell is wrong.** EY1's loop forms `dur` once per frame and hands the *same* object to the absence row and to the real frame after it. EW3 main has its own absence row (`gap_form = substep`). With `row_time` applied, both rows would hold D + 0.1 s. The gap would fade the weights twice, and the absence row would gain 0.1 s. Choosing by `inp.absent`, as `cat_step` already does, gives each second once. EX5 has no absence row, so its cell is right. The test that settles it is §11, item 4.
3. **The pull** is read per stream, since v10.9 draws rows per stream. At a uniform row it is the parent's value.
4. **Provenance.** `W.prov.check` leaves the step. EX1's content seal checks the chunk at launch (`seal.launch`).
5. **The stance** `sch.held` is now one draw per stream per life in training (EX1 §3.4). Live, the operator's change applies from the next absence.

Shapes: part `Z` declares `d_part = 1`, so clock and flow are [B, 1] and `W.E`'s input width is unchanged. EW3 §9.2 (J-ps·sm) is restated by EX1 §2.3 and needs nothing from here.

### 2.2 EW4's `cat_step`

30 lines. One helper, `cat.place`, holds EX2 §2.4's guards.

```python
def cat_step(inp, st, W, u, *, dur):                                     # one row: a real frame, or the absence row (inp.absent)
    st = tree_where(inp.reset, W.init_state(u), st)                      # life's birth: Xi <- Xi0 (n0 = n_min + softplus); ring, cbuf <- 0; b <- body.rest()
    n, U, Y, ring, cbuf, b = st                                           # [B,K] [B,K,32] [B,K,780] [B,150,K] [B,10,260] [B,8] (b only in .b/.bn)
    x = where(inp.absent, W.x_abs, reading.R(*inputs.clean(inp, W.pop, W.k4mask(u)), detach=True).g.flatten(1))  # [B,260]
    ring, cbuf, dt = zero_where(inp.absent, ring), zero_where(inp.absent, cbuf), where(inp.absent[:, None], dur['cat'].clock, inp.dt)[:, 0]  # ▲ [B]
    if u.body:                                                           # .b/.bn: engine/body/law.py, durations keyword-only
        A, Bc, l = W.body.composed(x, inp.gap[:, None], D_flow=dur['body'].flow)   # ▲ x [B,260], gap [B,1], D_flow [B,8]: gap seconds only; dt = 0.1 inside
        b = where(inp.absent[:, None], b, W.body.apply(b, A, Bc))                  # absence row holds b; first real frame applies the pair once
    cbuf = push(cbuf, x); h = inp.h if u.slow else W.conv(cbuf)          # [B,260]; .z: h from the pre-pass (the z pass reads it too)
    pm = need.derange(len(x), inp.chunk_key('sham')) if u.sham else None         # ▲ local; one index per chunk; None outside a gate cell
    e = W.ln(W.mlp_e(cat(h, pick(b, pm if u.sham == 'C-N' else None)) if u.body else cat(h, pick(inp.z_prev, pm)) if u.slow else h))
    born = n >= W.n_die; ks = first_true(~born & (ring.sum(1) == 0))     # held set; k* (-1 at capacity); num.hard
    nS, US, NS = sg3(n, U, u.state_grad)                                  # detached under the sg arm, else identity
    nb = nS.clamp_min(W.n_die); s = log(nb) - W.lam / 2 * sqdist(e, US / nb[..., None])   # held categories
    la = W.log_alpha(u.cb, e, NS, born)                                   # learned: log(N+1) + logsigmoid(MLP_a): never log 0
    s_new = la - W.lam0 / 2 * sqdist1(e, W.u0) + W.d / 2 * log(W.lam0 / W.lam)
    q = W.place(where(born, s, -inf), ks, s_new, la)                     # ▲ cat.place, below: capacity, erase and all-empty guards
    w = (~inp.absent) * inp.present * W.keep_n(inp.kf, u)                 # 0 on the absence row
    rho = exp(-dt[:, None] * (u.r_fl + softplus(W.mlp_r(e, log(nS.clamp_min(1e-6))))))
    pull = u.pull * (1 - rho); nt = rho * n + pull * W.n0 + w * q        # mass part of Xi~
    c = (nt >= where(onehot(ks.clamp_min(0), W.K).bool() & (ks >= 0)[:, None], W.n_min, W.n_die)).float()   # capacity-guarded one-hot; birth at n_min, death below n_die
    out = einsum('blk,blc->bkc', ring[:, W.lag_idx], W.lag_place(x))
    n, U = c * nt, c[..., None] * (rho[..., None] * U + pull[..., None] * W.U0 + (w * q)[..., None] * e[:, None])
    Y = c[..., None] * (rho[..., None] * Y + pull[..., None] * W.Y0 + out); ring = push(ring, w * c * q)
    Yb = (Y[..., W.val] + W.k0 * W.ybar0) / (Y[..., W.msk] + W.k0); m1 = einsum('bk,bkc->bc', q, Yb)
    v = W.Pi(cat(e, inp.z, m1, einsum('bk,bkc->bc', q, Yb ** 2) - m1 ** 2, (q * log(q.clamp_min(1e-12))).sum(-1, keepdim=True)), slow=u.slow)
    if u.need:                                                           # .bn: the port of record on the read only
        k, k0 = W.port(W.Wk(e)[:, None], W.body.lack(b, l), perm=pm if u.sham == 'V-N-cat' else None)   # (key, twin = key at d-hat = +0)
        v = v + W.Pi_d(einsum('bk,bkc->bc', q * einsum('bkd,bd->bk', U / n.clamp_min(W.n_die)[..., None], (k - k0)[:, 0]), Yb))
    return (v, *W.dec(W.vib(v), inp.kappa, inp.tau_emb)), (n, U, Y, ring, cbuf, b)
```

```python
def place(s, ks, s_new, la):                                  # cat.place: s [B,K], -inf where not held; ks [B], -1 at capacity; s_new, la [B]
    hit = onehot(ks.clamp_min(0), s.shape[1]).bool() & ((ks >= 0) & isfinite(la))[:, None]
    lg = where(hit, s_new[:, None], s)                        # no write at capacity, none when the birth term forbids it
    some = isfinite(lg).any(-1, keepdim=True)                 # num.hard site
    return where(some, softmax(where(some, lg, 0.), -1), 0.)  # an all-empty row is masked BEFORE the softmax: no NaN in the backward
```

What changed:

1. **Durations.** Ξ's fade reads `dur['cat'].clock` on the absence row and `inp.dt` on real rows. The body reads `dur['body'].flow` in the keyword. It is gap seconds only, because `composed` adds its own 0.1 s. The absence row holds b; the first real frame applies the pair once. Each second is used once, on both parts.
2. **Shapes.** x [B, 260], gap [B, 1], D_flow [B, 8], b [B, 8]: EX2's contract. The absence flag is widened where it meets b, or [B] would broadcast against [B, 8].
3. **The sham index** is a local value from `need.derange`, one per chunk, never a field of the operator's row object. It exists only in a gate cell: C-N for the store key, V-N-cat for the read, C-z for J-sm·cat.
4. **The empty row** uses EX2's masked form. EW4's clamp in q·log q stays (`cat.no_nan`).
5. J-sm·cat's `inp.h`, `inp.z` and `inp.z_prev` are filled by EX1 §2.4's first pass, unchanged.

### 2.3 EW5's chunk step: the same trap, one line

`need_chunk` unpacks the triple correctly. But B's fades take `Dc`, which now holds gap seconds only: on a real frame they would last 0 s and nothing would ever fade in a session. Restated, for A, B and C alike:

```python
d = W.own_time(bt.gap_s, cfg, part='body'); Df = d.flow; Dc = d.clock + DT * bt.real      # [B,L,8]: gap only, composed adds 0.1; [B,L,1]: B's and C's fades
```

B's chunk step has no absence row, so gap and frame belong together there. C's `gap_substep` must read `d.clock` alone and its frame step `DT`, for the reason in §2.1.

---

## 3. A ladder rule a gate of 150 to 300 steps can use (point Y-5)

### 3.1 What it must see

A body can fail to learn in two ways. Its gradient is tiny beside the read's (EW5's share). Or its gradient has a normal size but no direction: under Adam it still steps by about the learning rate, and only wanders. EW5's walk ratio was for the second case. It needs about 1,900 steps, and a gate's 20 % point has 150 to 300 (CCEX2). So in every gate it says nothing.

The walk ratio asks "did 1,900 steps add up?". The same question can be asked *across dyads*: **do different pairs of people push the body the same way?** A batch holds 64 streams, so the answer does not wait for many steps.

### 3.2 The statistic

- g_{i,t} is the gradient of the loss of stream i at step t with respect to the body group (MLP_ι, MLP_ℓ, θ̃, T̃_a: 69,024 numbers), before the optimiser.
- G_i = Σ_t g_{i,t} over the 100 steps before the read. Streams that share a person are summed into one unit. K holds the inner products of the units.
- U = Σ_{i≠j} ⟨G_i, G_j⟩, only products *between* units.
- Compare U with U(s) = Σ_{i≠j} s_i s_j ⟨G_i, G_j⟩ for 999 random sign vectors. p is the rank of U among them.

**What the null says, by hand.** Suppose the units' summed gradients are independent and each is as likely to be G_i as −G_i. Then U and every U(s) have the same joint law under relabelling, so P(p ≤ 0.01) ≤ 0.01. Nothing is assumed about Adam, β₁, step count, tails, or dependence *inside* a unit over time. That last point matters: a stream carries its state from chunk to chunk, so its gradients are correlated in time, and any test that treats steps as independent would be wrong.

**What it can see, by hand.** Let each unit's sum have mean n·m and white noise of variance n·σ² spread over D_eff directions, with G units. U's mean is G(G−1)·n²‖m‖². Its null spread is about √(2G(G−1)/D_eff)·n·σ². Their ratio grows as G·n·‖m‖²·√(D_eff/2)/σ². So it gains from both the number of dyads and the number of steps.

**Its limits.** (i) Every unit shares the parameters, which move during the 100 steps because of all of them, so independence is approximate. (ii) Real noise need not be symmetric. (iii) An agreed direction is not a useful one: it says the body is being taught, not that the lesson is right. So the level 0.01 is a planning figure, not a guarantee.

### 3.3 The rule

```python
def agree_p(K, unit, key, m=999):                             # K [64,64] fp64: <G_i, G_j>; unit [64]: streams that share a person share an index
    G = int(unit.max()) + 1
    A = zeros(G, 64, dtype=K.dtype); A[unit, arange(64)] = 1.
    Q = A @ K @ A.T; Q.fill_diagonal_(0.)                     # only products between units
    if G < 20 or not bool((Q != 0).any()): return None        # unread: listed by name, never fires
    s = randint(0, 2, (m, G), generator=key).to(K.dtype) * 2 - 1
    null = einsum('mg,gh,mh->m', s, Q, s)
    return (1 + int((null >= Q.sum()).sum())) / (m + 1)
def ladder_read(share, p):                                    # ONE read per gate, at step max(ceil(0.2 * gate_steps), 150), over the 100 steps before it
    if share is None or p is None: return None                # 0/0, or an unread body such as the need-free twin's
    return bool(share < 1e-2 or p > 0.01)
```

- **True** moves the body group from ×1 to ×10, once, and restarts the gate. This is the parents' action, unchanged. **After the restart the same two numbers are read again and only printed.** If agreement is still not shown, every result of that run carries: "*the body's gradient was not told apart from noise in this run; a difference between this setting and its need-free twin is not evidence about the need.*"
- **Why one read.** CCEX2 notes that 5 % of a gate is 40 to 75 steps. Reading the share there judges an almost untrained body. Both numbers now rest on the same 100 steps and are read once. EX2's `group_rules` changes in one place: `fire = any([ladder_read(*read(m, 'body@20%')) for m in bodies])` replaces its two lines.
- **What ×10 can and cannot do.** It helps a body whose signal is real but slow to matter. It does not create a signal. That is why the second read is a label and not a second rung.
- **The walk** (`ladder_walk`) stays as an alive print at the end of the *full* run, where 1,900 steps exist. It fires nothing.
- **It reads no loss**, no operator row, and no estimate of anyone's effect on anyone. Every firing prints its step, share, p and number of units.
- **Engineering, on the never-list:** 10⁻², 0.01, 100 steps, 150, 20 units, 999, the sign key. None is moved by a loss, by a settled level or by an alive report.
- **False firing.** A healthy but weakly driven body may fire once. That costs the parents' booked re-run (A +0.98, B about +0.9 GPU-h) and changes the learning rate for its whole compared group together (one outcome per group, EX2).

### 3.4 Its cost

- **No second backward.** The launch's adjoint already yields the cotangents on the body's rates for each stream and frame. The two small MLPs' gradients are then formed per stream with one `einsum` per layer ('bto,bti->boi'); θ̃ and T̃_a are expanded to one row per stream.
- 64 × 69,024 fp32 numbers = 17.7 MB, accumulated over 100 steps; one 64 × 64 product at the end. Per-stream losses must be summed, not averaged over valid frames across the batch.
- The hook `W.body.per_stream_grad` is live only in the 100 steps before the read. `ladder.stream_sum_equal`: summed over streams it equals the ordinary gradient within the backward tolerance.

**Held to:** A, B, C, and any join that opts in, each with its own read group, as in EW5 §3.3. J-cat-b reads neither θ̃ nor T̃_a; its group is the two MLPs.

---

## 4. The yes/no tangent print

**The point (CCEX3 E2-2).** The guard follows a small change of her act into the outputs that read him. *Whether* and *when* it arrives is a fact about the code. *How much* would be a figure of her effect on him. So the size must never leave the kernel.

EY1's `rec.first_moved()` already keeps a frame number only. This is the kernel it needs, and the test that it leaks nothing:

```python
def moved(tangent, base, forced, dim):                        # inside the kernel; one element group, one row; returns bool tensors only
    yes_t = (tangent != 0).any(dim)                           # tangent: did a derivative arrive
    yes_f = (forced != base).any(dim)                         # forced change: did any bit differ (bit comparison; no difference is formed)
    return yes_t, yes_f                                       # [B_draws] bool each; tangent, base, forced are freed on return
def first_moved(prev, yes, t):                                # prev [B_draws] int, NONE = -1
    return where((prev < 0) & yes, t, prev)
```

- **What is kept:** for each (group, draw), two integers (first frame by tangent, first frame by forced change) or "never". Nothing else is written, printed, or put in an exception's text. A failed assertion names group, draw and frame.
- **Non-finite values.** `nan != 0` is true, so a NaN would read as "moved". `isfinite` is asserted on the group first, and a failure prints the group's name only.
- **`cancels` groups** (§1.1 c) are listed as "certified by `guard.act_reader`". Their yes/no is not printed.
- **A zero has a reason or is a finding.** A saturated clip or a one-slot sparsemax gives an exact zero tangent though the route exists. Those are gates in the lists. A listed path with an open bound and no movement prints "missing: listed, never moved"; on the dense life it fails.
- **Where it may run.** On synthetic lives only. In phase 0b on untrained copies for every family. At a gate checkpoint only where the family's `leaf_scope` allows it. The particle family never on a trained copy.
- **Where it may not appear.** Never beside `seek.forecast`, L27 or any switch. It decides nothing and is read by nothing in the engine. Heading: "*engineering print: whether and when, never how much.*"
- **Negative controls.** A stub that returns `tangent.norm()` must raise at the log's type check. A stub that puts a float in an exception's text must fail `guard.no_size_logged`, which greps the captured log and error streams of the guard's own process for anything but names, frames, `yes`, `no`, `never`.

---

## 5. EW5's frozen sets, from phase 0a to the gate

**Carried above every table here:** "The cut order applies only inside a set the operator has chosen, on an overrun the operator has accepted. It never selects, ranks or proposes a set. The order of columns follows the critics' files (Z-numbers), not any preference." And: "'First wave' names what this table freezes. It does not say which set the operator should train first, and a set absent here is not placed later by it."

### 5.1 Which stage belongs to which set

| | Z4 | Z5 | Z1 | Z6 | Z8 | Z9 | Z10 | Z11 |
|---|---|---|---|---|---|---|---|---|
| Steps below | 1–6, 8 | 1–8, 10 | 1–10, 12 | 1–8, 10, 11 | 1–7, 10 | 1–7, 10, 11 | 1–12 | 1–12, and J-vp-n main |
| GPU-h (EW5's priors, re-summed, equal) | 193.77 | 208.77 | 210.63 | 213.37 | 203.00 | 207.60 | 219.13 | 222.24 |
| J-allo-a coverage, beside | — | — | — | ≈ 1.2 | — | ≈ 1.2 | ≈ 1.2 | ≈ 1.2 |
| One ladder re-run, if it fires, beside | — | A 0.98 | A 0.98, B ≈ 0.9 | A 0.98 | A 0.98 | A 0.98 | A 0.98, B ≈ 0.9 | A 0.98, B ≈ 0.9 |

In step 7, A's tests go with the sets that hold A; `port.*` and `vpn.*` with Z1, Z10 and Z11 only. **Z4 and Z5 hold B's memory, J-vp, without its need**; the need-keyed J-vp-n is compared at gate scale in Z1, Z10 and Z11, and trained in full only in Z11. "Not trained by this set" lines stay as EX2 §4.2 prints them.

### 5.2 The walk

Seconds of CPU unless said otherwise. **"Stops" means the next step does not start; it never means another set is chosen.**

| Step (EW5 stage) | What is run | What it needs | What would stop it | What is then known |
|---|---|---|---|---|
| **1. Text and calls** (S0) | `body.call_sites`, `sm.call_sites`, `owner_call_sites` on `own_time`; `body.text_of_record`, `body.module_of_record`; `body.ref_independent`, `body.ref_eager`; `lint.one_body_law` | EY1's v10.10 with EX2 imported; §2.3's line | a retired duration call left anywhere; a second copy of the body's law; EX2's shape contract not imported (every body setting raises) | one body, called one way |
| **2. Rules and rows** (S0) | `registry.pending_raises`, `rules.order`, `guard.order`, `rows.*`, `sets.requires_cells` (A-N; V-N), `sets.equal_state`, `sets.coverage_line` | §3's rule in the registry; EX2's row block with §9's two rows | an empty attachment point the set needs; a missing sham cell; a row cell with no text | every label and cell is in place before anything trains |
| **3. Kernels on the card** (S0; minutes of GPU) | `num.compile_readback` per kernel; `mem.reserved`; `perf.block_profile` | the operator's card; the input stage's shapes | headroom under 1.8 GiB with the display on; a compiled kernel that contracts a product and a sum, or flushes subnormals, where a bit claim is made | **measured prices replace every prior above.** Expected headroom: A ≥ 7.5, acts ≥ 17, B ≥ 11.5 GiB |
| **4. Input stage** (S0) | V1, V2.pk-d, Q′ with their hash; the body map R's pre-fit; the readings cache (0.75 GPU-h, in the base); `iter.key_chunk_invariant` | the Seamless train split through the loader | a hash that changes between two passes; R's own acceptance bars | one frozen input for every run in the set |
| **5. First tests under autograd** (S3's head) | **`body.rest_grad_finite`, then `cat.no_nan` with its all-empty backward.** Then `tc.ring_index`, `own_time.frame_unmoved` | step 1 | a NaN or infinite gradient. EX2's `rest()` has been checked by hand only and has never run under an autograd library | the first backward is safe |
| **6. Base** (S1, S2) | the map family's, EN2's and EQ6's 0b groups; then their gates and full runs (184.10 GPU-h; g3 3.9 where present) | steps 1–5; for EQ6: `tc.ring_index` before coverage | a failed 0b group. EQ6's own rules as filed. `self_nonarrival` at ½ here is an engineering arm | the base every set shares |
| **7. Body and port, 0b** (S3) | `body.run_fused_bit` with canary frames, `display_ref`, `lam_ref`, `forward_ftz_invariant`, `law_shared`, `loop_is_ref`, `scan_vs_run`; `port.*`; `allo.*`; `vap.*`, `vpn.*`; coverage at `max_delay` A 601, B 21; for acts, `allo.paths_dense_tight` (N = 40) and `allo.ring_exit` (N = 600) | step 5; the fp64 reference runner | any bit difference in the forward; a margin over its bound; a dense life whose first frame differs from the list; `own_time.gap_once` failing (§11) | the code is the three lines, at one step and over a chunk |
| **8. B's memory** (S4) | J-vp main: gate (20 %), then full | step 6's EQ6 for its price footing; λ_V ∈ {0.3, 1, 3} and lr as Rule-A arms | its own filed bars; its no-memory corner | the reference that step 9 needs |
| **9. B with the need** (S5) | J-vp-n and V-N, with J-vp at equal parameters, at gate scale, **as one compared group** | step 7; step 8's gate; the scheduler (one card trains members in turn, with a checkpoint at each read point) | §3's rule fires: the whole group restarts at ×10, once. Agreement still not shown: the label of §3.3, and (c) of the admission rule fails | EV5's admission rule (a), (b), (c), printed. Not admitted: "no need-keyed gain at equal state on B" |
| **10. A lean** (S7) | J-allo-a's body, no acts: gate, then full; twin β ≡ 0; A-N; `incentive`'s four arms (Rule A, cell by cell) | step 7 | as step 9; the twin's body gets no gradient and reads "unread", which is right | ET2's A1 to A6 printed; the alive report printed and counted, nothing cut |
| **11. A with acts** (S8) | the acts adder: gate, then full | **step 10's gate**; `guard.act_reader` with the share-field declaration; EX2's J-allo-a list (§1.3 there) | a route into her acts not on the list; the act loop over its memory; coverage not run: the fallback label stays, the stage does not stop | the only stage where ϑ_N has an effect. Its levels are drawn per stream, scored per level, never pooled, none chosen |
| **12. The two copies** (S9) | `body.copy_compare` on validation | steps 9 and 10 | nothing | "one law, separate parameter copies" |

In Z11, J-vp-n main (S6, 3.11 GPU-h) follows step 9, and only if the admission rule admits it. {8, 9} and {10, 11} do not depend on each other; the operator gives the order.

### 5.3 What the walk shows that the table did not

1. **The shortest road to the first informative answer** is the same in every set: steps 1 to 5 and 7 train nothing and can refuse the code before the 146.9-hour anchor starts (their own price is not on file; step 3 measures it). **Step 7 depends only on steps 1 to 5, so it can run before step 6.** EW5's stage table already allows this (S3 needs S0 only) and does not say it.
2. **A gate is 760 to 1,520 steps** at one pass (CCEX2's arithmetic: about 3,800 steps, twice that with both seats as her). The ladder reads at step 150 to 304. A restart there repeats at most a fifth of the gate.
3. **The curriculum weakens every early body read.** The harness recipe (EX1) uses single interactions for the first 15 % of a run, so a gate's first steps hold few or no absences. The rate ℓ(x, 1) inside a gap then gets almost no gradient by step 150. §3's print carries the share of gap frames in its window. If that share is under 1 %: "*this read says nothing about how her levels move in an absence.*"
4. **Nothing in the eight sets needs J-iv-a, J-ta″, EW3 or EW4.** Y-1 to Y-4 do not hold back the first wave. Y-5 does not either: without it the share acts alone, and the walk is silent. What does hold it back is EX2's shape contract, `rest()`, `own_time` and §2.3's one line.
5. **Labels that travel with A and B:** "no sham cell on the acts adder; a gain of the acts adder over A lean says nothing about whether the pairing of her own need with her own stream matters; A-N covers A lean only"; "on Seamless every act and draw is a proxy"; EW5's β label.

### 5.4 The other lines this file makes ready

| Line | Attaches | Still needed before its gate | Would stop it |
|---|---|---|---|
| EW3 main (38.79 GPU-h) | §2.1 | EX1's seal with its seven controls; `ps.mass_unbiased`; cells C1, C2, C6; all leaf checks on fresh copies | a trained copy handed to the guard (raises) |
| J-cat-b, J-cat-b·n (13.8, 14.0) | §2.2 | L-b, C-N; and V-N-cat for ·n; §3's rule with the read group its owner declares | `cat.no_nan` failing in step 5 |
| EW4 main; J-sm·cat (21.1; 19.8) | §2.2 | A1, A2, A4, EH2's cell; L-z and C-z, `catz.two_pass_equal` | EX2's R1 in the compared group |
| J-iv-a (4.85) | §1.2 | an O6 checkpoint that passes certificate (b); `iv.prior_her_null_schur`; coverage | headroom 2.1 to 2.6 GiB in its first gate: the filed step 2 (+8 %) if it falls under 1.8 |
| J-ta″ (8.6) | §1.3 | its owner's ℋ; `acts.twin_same_draw`; coverage | dense equality failing on the gathered keys |

No row says which should be trained.

---

## 6. Every objection from the EX critics against this file's parents, with its repair

| # | Objection | Repair | Where |
|---|---|---|---|
| 1 | CCEX1 EX2-m1: a bound past the end of a life | EY1's two end checks, accepted; a callable count inherits them (INF fails `T > end`) | §1.1 |
| 2 | CCEX1 EX2-m2; CCEX2 item 20: no lists for J-iv-a and J-ta″ | both written; `max_delay` 640 and 601 | §1.2, §1.3 |
| 3 | CCEX1 EX2-m3: all rests on `ring_push` | EY1 §5's body; I checked its index statement by hand (slot (t + 1) mod δ holds row t + 1 − δ). `tc.ring_index` stays first | §5.2 step 5 |
| 4 | CCEX1 EX1-m1; CCEX2 item 3 and its EW3, EW4 cells: retired duration calls | both steps restated | §2.1, §2.2 |
| 5 | CCEX2 item 4: 0.1 s of a real frame went through the stance | gap seconds only through the row; the frame's 0.1 s chosen by the absence flag; B's fades repaired | §2 |
| 6 | CCEX1 EX1-m3; CCEX2 item 1: guard order | EY1's driver: window, records, check | §4; §11 |
| 7 | CCEX2 item 2: host members missing | named per line, with the schedule's closing frame | §11 |
| 8 | CCEX2 item 6, 7; §2.2 (c): one outcome per group; one card; restart cost | EX2's registry with EY1's `OneCard`; one read point instead of two | §3.3, §5.2 step 9 |
| 9 | **CCEX2 §2.2 (a), serious: the walk is never read in a gate** | agreement across dyads, read at step 150 or later; the walk becomes an end print that fires nothing | §3 |
| 10 | CCEX2's offered alternative: compare with a group fed shuffled gradients | not taken. It needs a second optimiser group and compares two walks at 150 steps, where one walk's ratio is still wide. The sign flips give the null from the same gradients at no training cost | §3 |
| 11 | CCEX2 §2.2 (b): R1 and the share are read very early | the share moves to step 150 or later. R1 stays EX2's, on EY1's minimum of 50 steps, with step and birth counts printed; not mine to move | §3.3 |
| 12 | CCEX2 item 8: ladder pointer | `ladder_read` and `agree_p` in engine/body/law.py; `ladder_rule` raises; `ladder_walk` is a print | §3.3 |
| 13 | CCEX2 §2.1: non-dense lives pass silently | "missing: listed, never moved" | §4 |
| 14 | CCEX2 §2.1: `ones(1)` has no device or type; all-empty backward untested | `x_abs.new_ones(1)` (EY1's import); both tests first | §5.2 step 5 |
| 15 | CCEX2 item 9, 10: `rest()`; coverage price per set | imported by EY1; ≈ 1.2 beside Z6, Z9, Z10, Z11 only | §5.1 |
| 16 | CCEX2 §1.2: EW6's flags in no code base | registered by EY1 §8.3; both files agree | §11 |
| 17 | CCEX3 E2-1: "level X alone would have fired" reads as evidence | heading "engineering print; not evidence for or against a level"; never beside `cause_birth` | §9 |
| 18 | **CCEX3 E2-2, serious: the size of a tangent is a figure of her effect on him** | yes/no and first frame only, reduced inside the kernel; two leak controls | §4 |
| 19 | CCEX3 E2-3: the test offset | allowed on synthetic lives inside the guard at both points, refused in training and live | §4; EY1 §2.1 |
| 20 | CCEX3 E2-4: no rows for `partner_drain`, `self_nonarrival` | both added | §9 |
| 21 | CCEX3 E2-5: a churning level left "to the operator" | an engineering print; nothing is asked | §9 |
| 22 | CCEX3 E1-1, serious: "one stance per life" would freeze a live switch | training only; live from the next absence | §2.1, §9 |
| 23 | CCEX3 E1-6, E1-7: leaf checks on trained copies | §4's scope line | §4 |
| 24 | CCEX1's note that EX2 ran 20,000 schedules | they were Boolean gate schedules, no operation. This file claims nothing from them and ran none | §13 |

**Not mine, and left where they are:** CCEX2 items 5, 11 to 19 (EY1); CCEX1 EX1-m2, m4, m5 (EY1); everything against EX3 to EX6 (EY2 to EY5).

---

## 7. Training data, objective, baselines

- **Data.** The Seamless Interaction train split, read through the features in training/data/README.md and training/data/loader.py: both people's 65 cleaned channels with validity, per 100-ms window. Similar real two-person data can be added through the same loader. Batches of B = 64 streams, chunks of L = 600 frames with carried state, synthetic absences as the harness draws them, each seat in turn as her. I did not open the loader or the data; shapes are the parents'.
- **Objective, unchanged.** The harness's L_total: the Gaussian negative log-likelihood of both people's future features over seven windows up to a minute, the bottleneck term and the K4 shares (0.4, 0.2, 0.4). B adds L_VAP. Act lines add the likelihood of her own next frame. **No term rewards an expression of his, a level of her body, a gate, or agreement in §3.**
- **Why this makes her state carry what brief.md asks.** The only way an earlier hour can improve the forecast of the next minute is through the carried state. So the loss pays for keeping what this partner did and how it went, for letting what stopped mattering fade, and, in A and B, for a body whose lack tells which past to consult. How much to keep, how fast to fade and what to consult are all learned.
- **Learned, not derived.** No rule here says what she does. §1, §4 and §5 check code. §3 sets a learning rate once.
- **Recipe.** AdamW as the parents set it, gradients checkpointed as filed, body group at ×1 or ×10 with ε = 10⁻¹² and no weight decay on θ̃, T̃_a. A gate is 20 % of a run.
- **Baselines each setting must beat, as filed:** A: the need-free twin, A-N. B: J-vp at equal parameters, V-N. EW3: its C1, C2, C6 cells and J-sm. EW4: A1, A2, A4 and EH2's cell. J-iv-a and J-ta″: as EQ5 and EQ2 file them. Against general models at equal carried state: GRU, a diagonal state-space model and attention over the same window.

## 8. Shapes, cost, forward pass

| Setting | Own parameters | State per stream | Input → output per frame | Cost | max_delay |
|---|---|---|---|---|---|
| A | EW5 §8's; body 69,024 | b 2 × 8; ring of 600 records | 2 × (65 + 65) → (μ, σ²) for two people × 7 horizons | block 13.7; acts 4.6; A-N 1.3 GPU-h | 601 |
| B | EW5 §8's; body 69,024 | h 128; M 32 × 50; b 2 × 8 | same | J-vp 9.67; gate block with V-N 1.86; J-vp-n main 3.11 | 21 |
| EW3 main | ≈ 0.121 M (0.82 M in all) | 16 × 64 + 16 = 1,040 | same | 38.79 | 0 |
| EW4 main; ·b; ·bn; ·z | as filed | Ξ on 64 slots; ring 150 × 64; b 8 | same | 21.1; 13.8; 14.0; 19.8 | 160 |
| J-iv-a | ≈ 0.59 M | ≈ 0.64 M floats (S on 7 bins × 4 slots, key ring) | same, plus a_t | ≈ 13.9 M flop, 0.88 M in fp64; 4.85 | **640** |
| J-ta″ | ≈ 0.385 M | two networks 49,920; ring of writers | same, plus a_t | 8.6 | 601 if the 60-s bin fires |

**This file adds 0 parameters, 0 state and 0 cost to a trained or live step.** §3 costs 17.7 MB and one small `einsum` per layer in 100 steps of a gate.

**Forward pass.** The four operations' steps are the parents' listings: EW5 §6 (27 lines, with §2.3's line), EQ5's `iv_step`, EQ2's and EP2's `ta2_step`; EW3's and EW4's are §2's, 30 lines each. The road from phase 0a to the first gate, as code:

```python
def first_wave(set_, cfg, card):                                       # set_: the operator's; nothing here picks or orders sets
    H = host.load('v10.10'); H.phase0a(set_)                           # steps 1-2: calls, texts, rules, rows; raises with an owner's name
    prices = H.profile(set_, card)                                     # step 3: seconds per chunk, GiB reserved; printed over EW5's priors
    assert min(prices.headroom.values()) >= 1.8
    data = H.input_stage('seamless/train')                             # step 4: {f [B,L,2,65], m [B,L,2,65], gap_s [B,L,1], real [B,L,1]}, hashed
    H.run_tests(['body.rest_grad_finite', 'cat.no_nan', 'tc.ring_index', 'own_time.frame_unmoved', 'own_time.gap_once'])     # step 5
    fams = [F for F in set_.families if F.body]                        # A, B
    for F in fams:                                                     # step 7: needs steps 1-5 only
        H.conform(F.fresh())                                           # one step and one chunk against the fp64 reference
        if F.acts: H.run_guard(F.fresh(), cfg, H.rng)                  # window, records, check; yes/no and first frame only
    H.run_base(set_, data)                                             # step 6: map, EN2, EQ6 (and g3): gates, then full runs
    for g in H.compared_groups(set_):                                  # steps 8-11 in dependency order; a group's runs share one outcome
        if not H.ready(g): continue                                    # e.g. A with acts before A lean's gate: raises if it is the last
        one = H.OneCard(g); out = dict(rung=1)
        for run in g.with_body:                                        # trains to step max(20 %, 150), checkpointing on the way
            share, K, unit, gap_share = one.read(run, 'body@20%')      # share scalar; K [64,64]; unit [64]
            p = agree_p(K, unit, H.key('ladder.signs'))
            H.log.ladder(run, step=run.step, share=share, p=p, units=int(unit.max()) + 1, gap_share=gap_share)
            if ladder_read(share, p): out['rung'] = 10
        if out['rung'] == 10: one.restart(out, only=g.with_body)       # once
        one.finish(out); H.print_gate(g)                               # sham, twin, admission (a)(b)(c), alive report: printed, no loss read by a rule
        H.reprint_ladder(g)                                            # the second read is a label, never a rung
        H.train_full(g.admitted(), then=H.print_walk)                  # the walk: an end print, fires nothing
```

23 lines. **Negative controls, each of which must fail as stated:** a stale `W.own_time.clock(inp)` call (step 1 raises); `row_time` applied to EW3 main (`own_time.gap_once` fails); her outcome pushed before the write (J-iv-a's dense life moves at s); β read at t instead of t − 1 (dense life moves at s); a fixed count in place of `closes` (the sparse life beats its floor); a magnitude in the log (§4); a body whose per-stream gradients have their signs flipped at random must read p > 0.01 about 99 times in 100.

---

## 9. Settings rows: the [P-EY6] column

Placement facts only. **Nothing is decided, and no level is labelled as chosen.** Each cell of [P-EW3] to [P-EW6] and [P-EX2] holds except where text is added here. (n.r. not representable; n.s. not separable.)

| Row | [P-EY6] |
|---|---|
| No-place list (`hostile.binds`, `bond.any`, `detach`, `letgo.operator`, L25, L27, `protest.valued`, `disclose.valued`, guests' templates) | no place, as the parents |
| **`seek.forecast`** and every route to the forecast handle | "on" n.r. on every line here. The lists say *when* her act can reach his forecast in the code, never how much; they are read by nothing and are not shown beside this row. New route names, validation only: the next free O6 number, for EY1 to assign (her draw → β → r̂ → his key entries), and in EQ2's set the shared rate and step on W•. Neither is an estimate of her effect on him |
| L27's handle note | as EV6; the clause "late gated effects not certified on sparse lives" stays on J-iv-a and J-ta″ until the guard has passed on §1's lists |
| **`omission.stings`** | as the parents: his timed mark in EQ6 and on the record line; n.s. on J-ct-ag·h, the categories, J-iv-a and J-ta″; n.r. / n.s. on A / B. No level touched |
| **`self_nonarrival`** (added) | **an engineering arm of EQ6 at ½ in gate runs, not an operator switch.** No place on the other lines |
| `own.time` | A, B, the categories, J-iv-a's ring and EW3 as filed, both stances; now true of absences only: a real frame lasts 0.1 s at every level. One draw per stream per life is a **training** rule. Live, a change applies from the next absence |
| `mourn.drains`, `drain_scope`, `partner_maps` | as the parents; a drain is not a first effect and is outside the lists |
| **`partner_drain`** (added) | A: the forms EW5 files under `mourn.drains`, "no reset at a new partner". B: M → M₀; the body as A's. J-iv-a: T3, to the population moments. J-ta″: W^p → W₀^p, "a drain of his network only does not reach her acts". EW3, EW4: **not stated** as a separate row by their owners. None chosen |
| (pull, floor); the prior pull; the permanence floor | as the parents. EW3's pull is now read per stream. The body is not reached. Where the pull is off, J-ta″'s `disp` gate is closed: a fact of the form |
| `cause_birth`; `write_depth`; erasing or overlaying | as the parents: J-cat lines draw three levels at ⅓, scored side by side; elsewhere no place or n.r. "Level X alone would have fired" is headed "engineering print; not evidence for or against a level" and is not printed beside this row |
| The singular evening at each level; `keep_singular`; the keep criterion | as the parents: `reader_only` in A; ς in the write in B; it enters J-ta″'s `wr` gates as realised on the control run; **not stated** for J-iv-a's gates by the files I read |
| ϑ_N | site only in A with acts; drawn per stream, scored per level, never pooled, none chosen |
| `ache.ages` | A: no place. B: no place. J-cat-b, J-cat-b·n: the placement fact. J-iv-a, J-ta″, EW3: no place |
| K4, its readings, K4b; K9/Q36; `send_snippets`; habit exponents | as the parents; `k4_write` is part of ω and m, and so of a gate |
| `attn.feeds`; Principle 3; D171 | as the parents: `strong` live, `complete` booked beside. Under `strong`, J-ta″'s his context may have no path from her act (§1.3) |
| Engineering, never a row, never by loss | the short closing ages; 640, 601; §3's constants; one read point; the yes/no form |

## 10. Comparison, ingredients, originality

No expressive power is claimed beyond the parents'; their comparisons hold. In one line each:

| Against | What the lines hold that it does not | What it does better |
|---|---|---|
| Attention | A adds a satiable need to the logits, silent when met; the state is bounded | exact recall of any past token |
| S4, Mamba | B rewrites a map on evidence, and a need turns the key it is read with; EW3 carries several whole hypotheses | parallel training over long sequences |
| Linear attention, fast weights | B's M is one, written only from later outcomes; J-ta″ writes a two-layer network, not a matrix | cheaper per step |
| LSTM, GRU | an unnamed body whose resting level depends on the input, with its absence step exact at any length | simplicity; a strong baseline at equal state |
| NTM, DNC | slots born and dropped on evidence (EW4); late writes keyed by the moment that caused them | free addressing |
| Kalman fast weights | J-iv-a is a gated ridge memory at seven horizons with a control for her own span | calibrated uncertainty |

- **§1:** timed event graphs in max-plus algebra, through EX2. A count read from a schedule is a time-varying delay. **§3:** a sign-flip randomisation test (Fisher; the exchangeability argument is standard) on a cross-unit U-statistic. Using agreement between examples' gradients to tell signal from noise is known as gradient signal-to-noise or gradient coherence. Applying it across dyads to decide whether a *body* is being taught is the only new use here. From memory; no primary source was opened. One web search was made, on a self-normalised martingale bound that I then did not use: its ratio form needs the variance bounded, and streams are dependent over time.
- **Ingredients:** the body law and need (X2 I23, through EW5); fast weights and test-time regression (through EQ2, EP2); influence functions as local projections (through EO6, EQ5); particles (through EW3); assignment with birth (through EW4). The X-files were not reopened; the owners' citations stand.
- **Left out:** any change to a display; a mask on β's input; a second ladder rung; a size in any guard print; a rule that moves R1; joins; any order among sets.

**What could reach Claude:** nothing. No list, gate, count, p-value or print is rendered into words, and no text is proposed.

## 11. The interface needed from v10.10

EY1 landed while this file was being written; I read its §2 to §8 and B.3, B.4. Needed, with what it already has:

| # | Needed | In EY1 |
|---|---|---|
| 1 | guard order window → records → check; two end checks; `first_moved` | yes (§2.1) |
| 2 | **a stage count may be a function of the frame**; `life.sched.close_frame(T, h)`; the short closing ages as an argument of `W.synthetic_lives` beside `ring_len` | **no: one line in `gated_bound`, one member, one argument** |
| 3 | `Family.element_groups` with a `kind` in {`moves`, `cancels`}; `draw_gate`; gates `lag`, `sup`, `ω_b`, `tick`, `clip•`, `wr`, `fr`, `disp`, `step` recorded by `num.hard` on the control run | members named; **`cancels` is new** |
| 4 | **`takes_row_time = False` for EW3 main**, and a test: `own_time.gap_once`. By hand on one absence row and one real frame, the sum of clock seconds a part is given over both rows equals κ_u(D) + 0.1 | **EY1 says True; see §2.1** |
| 5 | `dur` passed to `slot.step` and into the absence row, `inp.absent` [B] bool, `inp.dt` [B, 1] (0.1 on real rows, 0 on pads), `inp.gap` [B], `inp.chunk_key` | `dur` yes; the rest as existing fields |
| 6 | `W.body.per_stream_grad(steps)`; per-stream person sets, so that streams sharing a person share a unit | **no** |
| 7 | `OneCard.stats_at` with 'body@20%', its own minimum of 150 steps; `group_rules`' two ladder lines replaced by one | the class yes; the statistic at Y-5 |
| 8 | `rest()`, the shape contract, `ring_push`, the row block, EW6's flags | yes |
| 9 | J-iv-a's `max_delay` 640 in place of the ring families' 601 | **no** |

## 12. Left open, with the home-card test that settles it

| Open | Test |
|---|---|
| Whether the two lists match the code | `iv.paths_dense_tight`, `ta.paths_dense_tight`: equality on the dense lives, phase 0b |
| Which bins fire in J-ta″; whether his context sees her typed block under `strong` | the owner's declaration; the same test shows "never" or s |
| Whether her outcome is pushed before or after the write | J-iv-a's outcome row on the dense life |
| Whether an inert body fires §3's rule and a healthy one does not | at the first gate: a planted run with the body's per-stream signs flipped, and the true run, both read at step 150 |
| Whether 100 steps and 64 streams give enough agreement for a weakly driven body | the printed p at step 150 beside p at the end of the gate, where nothing is fired |
| How far the shared, moving parameters bend the null | the same read with the body frozen for the 100 steps, once, on one seed |
| Whether ×10 helps a body that fired | the second read, printed |
| Coverage prices, all block prices | `perf.block_profile` (step 3) |
| Whether a need improves the forecast at all | steps 9 and 10 against V-N and A-N; no argument in this file bears on it |

## 13. What was read, and every private check

**Read in full:** the round's brief; EX2; EW3; EW5; EW6; CCEX1 to CCEX3. **Nearly in full:** EX1, EW4. **In part:** EW2 §4–5; EQ5 (displays, where-list, §12); EQ2 (displays, where-list, §2–8); EP2 §2 and §7; EV6 §2.5–7; EP5; EE1's schedule lines; EY1 (§2 to §8, B.3, B.4, and searches). **Not read:** EY2 to EY5; CCEW1 to CCEW3 except as quoted by others; the X-files; training/data and research/data-prep, not even for shapes. No data was opened and no git command was run.

**Private checks (scripts in /tmp/claude-0/EY6/; none is evidence):**
1. `displays.py`: token counts with CCEH1's script, and string equality of the twelve displays with the owners' files.
2. `agree.py`: §3's `agree_p`, in numpy, called four times on independent Gaussian draws (no signal; a shared shift; all zeros; too few units), to see that it returns and points the right way. No gradient, model or step was involved, and no rate or power is claimed from it.
3. `agree.py`, sums: the eight set totals, body parameter count (69,024), 17.7 MB, windows and row counts of §1.
4. `build.py`: assembles this file from the owners' text, so that unchanged lines of the two restated steps are theirs byte for byte; counts their lines.
5. By hand: the path lists read off displays and code; the double counting of a gap in §2.1; `ring_push`'s index; the null and the signal ratio of §3.2.

No listing in this file was executed except `agree_p` as stated. No operation was run for even one step, and no gate schedule was run.

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
