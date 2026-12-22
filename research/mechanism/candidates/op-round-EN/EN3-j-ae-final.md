# EN3: J-ae final (her acts on a seat-symmetric, typed body inside the chain), with J-ta priced beside it

Designer EN3, round EN (deepening EM3 into J-ae′; slot EN3 of op-round-EN/00-brief.md), 2026-12-22, under the operator decision of 2026-12-21. Nothing was trained, simulated or opened; no data was read.

**Read:** the EN brief; problem-core-operation.md (the decision of 2026-12-21 last); brief.md at the repository root; the top of report.md (summary, the open list with its context notes, Report 138); CCEM1, CCEM2 and CCEM3 in full where they concern EM3, EM4, J-ae, J-ta and the EN slots; EM3 in full; EM4 (its lines, where-list, forward pass, §3.4, §5, §7.3–7.4, §9); EM1 (v8's lines, where-list H3/H3′, §3.3 memory, B.3, B.6, B.7); EM6's lines, §5, §9 (for J-ta); CCEM1's private joins file (the J-ae′ and J-ta displays). The X-files X1–X3 were consulted for the ingredient tags only.

**Private files in /tmp/claude-0/EN3/** (not evidence): len.py (CCEH1's script, identical apart from CCEM1's `__main__` guard) and cnt.py (raw and label-stripped counts); eq.md (J-ae′), weak.md (its weak row), rd.md (the readings form of the body line), h2.md (H′), ta.md (J-ta′); chk.py (a numpy check of the typed partner slot's bound and of the clamped draw).

## Count and length, first

- **Count: three display lines per setting, in every setting this file writes.**
  - **J-ae′ (the operation of this file):** (1·ch·e) chain, (1·b′) body, (3·ae′) read and act.
  - **H′** (her acts hosted on C, no body; kept as a setting, its proxy moved to `lived_share`): (1C·e′), (2C), (3·e′).
  - **J-ta′** (EM3's act head on EM6's test-time memory, priced beside): (1·ta′), (2′), (3·ta′).
  - The direct effect D is an evaluation consumed by nothing (CCEM1 ruling R3) and is not a line. If a reader of D were ever added, it would be a fourth line and the setting would be out; the guards of §6 forbid it.
- **Counting convention:** CCEH1's script, as kept by CCEM1 (raw tokens of each display block, the bold label included; "stripped" = label removed). One rule on a stacked state counts once; a stated MLP, LN, a ring, sparsemax, softmax, clip and a no-gradient decayed ratio are primitives; a closed form fixed by a displayed line counts inside the line that uses it (CCEL1 R1); the training draw ε counts where written (CCEM1 R1); R is displayed once per setting, inside a line that reads it (CCEM1 R2); a symbol defined in one line and used in a sibling line is ordinary.

  | Setting | Lines (raw tokens) | Total | Against the EM parent | Verdict |
  |---|---|---|---|---|
  | **J-ae′, strong and `complete` rows** | (1·ch·e) 124, (1·b′) 178, (3·ae′) 590 | **892** (stripped 852) | EM3's AE **790 → 892: +102, +12.9 %**; CCEM1's J-ae′ 844 → 892: +48, +5.7 % | **longer** |
  | J-ae′, weak row | (1·ch·e) 124, (1·b′ weak) 168, (3·ae′) 590 | 882 | +11.6 % against 790 | longer |
  | J-ae′ with EN4's readings form of the body, if EN4 files it | (1·ch·e) 124, (1·b″) 155, (3·ae′) 590 | 869 | +10.0 % | longer |
  | **H′** (C, `key = inverse`, `strong`) | (1C·e′) 137, (2C) 94, (3·e′) 510 | **741** | EM3's H **729 → 741: +12, +1.6 %** | **longer** |
  | **J-ta′** (act head on EM6, `strong`) | (1·ta′) 161, (2′) 132, (3·ta′) 398 | **691** | CCEM1's J-ta 666 → 691: +25, +3.8 %; against EM3's H 729: −5.2 % | longer than its join, shorter than EM3's H |

- **Where J-ae′'s 102 extra tokens go** (against EM3's AE): EM4's body line made seat-symmetric and typed in place of EM3's own (1·b), +54 (CCEM1's J-ae′); EM4's bounded precision gate and the variance floor after it, now displayed instead of being a where-list item, +38; the training draw clamped to ±ε_max, +10. Nothing else changed in a line. The fresh draw for scheduled sampling, the `lived_share` code, the reset at a life's birth and Δt^b from the absence clock are a training-sampler change, a symbol and two where-list items respectively (§1 says why none is a hidden sub-equation).
- **In short:** three equations per setting; **longer than the EM parent** (J-ae′ +12.9 % against EM3's AE; H′ +1.6 % against EM3's H), because the repairs the three EM critics asked for are now displayed. CCEM2 and CCEM3 had estimated J-ae on EM4's lines at about 950; the honest count on one footing is 892.

## The three equations (J-ae′: her acts on a body, inside the chain; `p3_form = strong`; D unwired)

$$
\textbf{(1·ch·e) chain}\qquad U_t=\mathcal Y_\tau\Big(\underbrace{e^{-\Delta t_t\lambda}\odot e^{\Delta t_t\,L_t}\,U_{t-1}}_{\bar U_t}+b_t\otimes\sum_i\operatorname{diag}\!\big(\varsigma^i_t\odot\beta^i_t\odot m^i_t\odot\big[y^i_t-(\bar M_t\odot A^i_t)\mathbf 1_K\big]\big)\hat A^i_t\Big),\qquad \bar M_t=W_0+\omega^{\top}\bar U_t,\quad y^{\circ}_t=\tilde y^{\circ}_t-(1-\vartheta)\odot\mathrm{sg}\big(a^{w}_t-a^{{\rm tw},w}_t\big)
$$

$$
\textbf{(1·b′) body}\qquad \zeta^p_t=\zeta^{*p}_t+\big(\zeta^p_{t-1}-\zeta^{*p}_t\big)\odot e^{-\Delta t^b_t\,(\iota^p_t+\ell^p_t)},\quad \zeta^{*p}_t=\iota^p_t\oslash(\iota^p_t+\ell^p_t),\quad (\iota^p_t,\ell^p_t)=r_{\rm lo}\,\big(r_b/r_{\rm lo}\big)^{\sigma(\mathrm{MLP}_b[\,\hat g(o^{p}_t);\ \hat g(o^{\bar p\to p}_t);\ \mathbb 1^{\rm gap}_t\,])},\quad \hat g(o)=\big(m\odot\textstyle\sum_k q_kG_k(z),\ m\big),\ o^{p}_t=R(f^{p}_t,m^{p}_t),\ o^{\circ\to\bullet}_t=e^{\circ}_t,\ o^{\bullet\to\circ}_t=o^{\bullet}_t
$$

$$
\textbf{(3·ae′) read and act}\qquad \big(\mu^r_t(\tau),\,\sigma^{2\,r}_t(\tau)\big)=\Big(\hat\mu^r_t,\ \max\!\big(\sigma^2_{\min},\ \hat\sigma^{2\,r}_t\oslash\big(\mathbf 1+\tfrac{g_{\max}}{n}\,\sigma(W^r_\pi)\,\delta^0_t(\tau)\big)\big)\Big),\quad \big(\hat\mu^r_t,\hat\sigma^{2\,r}_t\big)=\big(L\,G_\tau\,o^r_t,\ (L\,G_\tau)^{\odot2}\,v^r_t\big)\oplus D_\theta\Big(\mathrm{VIB}\big(\Pi[\,o^r_t;\ \varrho^r_t;\ M_t\check q^r_t;\ \bar\kappa^r_t;\ c^r_t;\ \delta^1_t(\mathcal T)\,]\big),\ \kappa_t,\ \varphi(\tau)\Big),\quad \check q^r_t=\operatorname{sparsemax}\big(s^{q,r}_t+W_Q\,\delta^0_t(\mathcal T)\big),\quad \delta^p_t(\tau)=\Big[\,\xi-\zeta^{*p}_t-\big(\zeta^p_t-\zeta^{*p}_t\big)\odot e^{-\tau(\iota^p_t+\ell^p_t)}\Big]_+\oslash\xi,\quad \underbrace{\big(o^r_t,\ v^r_t+o^{r\,\odot2}_t\big)=\textstyle\sum_{i\in\{0\}\cup\mathcal R^r_t}\operatorname{softmax}_i\big(s^r_{i,t}\big)\,\big(V^r_{i,t},\ V^{r\,\odot2}_{i,t}+\hat\Sigma^r_{i,t}\big)}_{\text{per block } b},\quad R(y,v)=\Big(\tilde q,\ z_0+\textstyle\sum_k\tilde q_k\,\kappa_0\odot\tilde E_k\big(\tfrac{\varpi}{\langle\varpi\rangle_v}\odot v\odot(y-g_k)\big)\Big),\ \tilde q=\operatorname{softmax}_k\!\Big(\log\pi_k-\tfrac{\psi}{2\bar F_v}\mathbf 1^{\top}\big(\varpi\odot v\odot(y-g_k)^{\odot2}\big)\Big),\quad \hat c_t=\big(\hat q_t,\hat z_t,\hat s_t\big)=\mathrm{MLP}_g\big(\mathrm{LN}[\mathrm{sg}(\breve r_{t-1});\,\mathrm{Conv}_g(e^{\circ}_{t-8:t-1});\,\kappa^{\circ}_t]\big),\ c_t=\big(\hat q_t,\,\hat z_t+e^{\hat s_t/2}\odot\epsilon_t\big),\ a_t=\textstyle\sum_k\hat q_{t,k}G_k\big(c^{z}_t\big),\ c^{\rm tw}_t=c_t\big|_{\delta^0\to 0},\ e^{\circ}_t=R(\tilde y^{\circ}_t,v^{\circ}_t)-(1-\vartheta)\odot\mathrm{sg}\big(c^{w}_t-c^{{\rm tw},w}_t\big),\ x^{\rm cd}_t=\big[e^{\circ}_t;\,v^{\circ}_t\odot(y^{\circ}_t-\mathrm{sg}(\bar a^{\circ}_t))\big],\ \epsilon_t\overset{\rm train}{=}\operatorname{clip}\big(\mathrm{sg}\big((z^{R}_t-\hat z_t)\oslash e^{\hat s_t/2}\big),\,\pm\epsilon_{\max}\big)
$$

**Other settings, each its own three lines** (displayed in full so that the count can be re-run; only the marked parts differ from their parents).

*J-ae′, weak row of the body line* (his raw frames; the Principle-3 weak arm booked beside strong under the fidelity rule; (1·ch·e) and (3·ae′) unchanged):

$$
\textbf{(1·b′ weak) body}\qquad \zeta^p_t=\zeta^{*p}_t+\big(\zeta^p_{t-1}-\zeta^{*p}_t\big)\odot e^{-\Delta t^b_t\,(\iota^p_t+\ell^p_t)},\quad \zeta^{*p}_t=\iota^p_t\oslash(\iota^p_t+\ell^p_t),\quad (\iota^p_t,\ell^p_t)=r_{\rm lo}\,\big(r_b/r_{\rm lo}\big)^{\sigma(\mathrm{MLP}_b[\,\hat g^{p}_t;\ \hat g^{\bar p\to p}_t;\ \mathbb 1^{\rm gap}_t\,])},\quad \hat g^{p}_t=\big(m^p_t\odot f^p_t,\ m^p_t\big),\ \hat g^{\circ\to\bullet}_t=\big(m^\circ_t\odot y^{\circ}_t,\ m^\circ_t\big),\ \hat g^{\bullet\to\circ}_t=\hat g^{\bullet}_t
$$

*H′: her acts hosted on C, no body* (EM3's H with ϑ replaced by the engineering code υ = `lived_share`, and the training draw clamped; (2C) is EM3's unchanged):

$$
\textbf{(1C·e′) map}\qquad M_t \;=\; \underbrace{W_0+\frac{\rho_t\odot\Lambda_{t-1}}{\underbrace{\rho_t\odot\Lambda_{t-1}+(1-\rho_t)\odot\Lambda_0}_{\bar\Lambda_t}}\odot(M_{t-1}-W_0)}_{\bar M_t}\;+\;\bar\Sigma_t\odot\Big[\mathbf A_t^{\top}\,\underbrace{\big(I_J+\Pi_t\,\mathbf A_t\,\mathrm{diag}(\bar\Sigma_t)\,\mathbf A_t^{\top}\big)^{-1}\Pi_t}_{G_t}\,\big(\mathbf y_t-\mathbf A_t\bar M_t\big)\Big]_{\text{row by row}},\quad \mathbf y^{\circ}_t=\tilde y^{\circ}_t-(1-\upsilon)\odot\mathrm{sg}\big(a^{w}_t-a^{{\rm tw},w}_t\big)
$$

$$
\textbf{(2C) certainty}\qquad \Lambda_{t,j} \;=\; \bar\Lambda_{t,j}\;+\;\check{\mathbf a}_{t,j}^{\top}\,\big(I_J+\Pi_t\,\mathbf A_t\,\mathrm{diag}(\bar\Sigma^{(-j)}_t)\,\mathbf A_t^{\top}\big)^{-1}\Pi_t\,\check{\mathbf a}_{t,j}\qquad\text{(row by row; } \bar\Sigma^{(-j)}=\bar\Sigma \text{ with entry } j \text{ set to } 0\text{)}
$$

$$
\textbf{(3·e′) read and act}\qquad \big(\mu^r_t(\tau),\,\sigma^{2\,r}_t(\tau)\big) \;=\; \big(L\,G_\tau\,o^r_t,\ (L\,G_\tau)^{\odot2}\,v^r_t\big)\;\oplus\;D_\theta\Big(\mathrm{VIB}\big(\Pi[\,o^r_t;\ \varrho^r_t;\ M_t q^r_t;\ \bar\kappa^r_t;\ c^r_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big),\quad \underbrace{\big(o^r_t,\ v^r_t+o^{r\,\odot2}_t\big)=\textstyle\sum_{i\in\{0\}\cup\mathcal R^r_t}\operatorname{softmax}_i\big(s^r_{i,t}\big)\,\big(V^r_{i,t},\ V^{r\,\odot2}_{i,t}+\hat\Sigma^r_{i,t}\big)}_{\text{per block } b},\quad \underbrace{k^r_t=\operatorname{sparsemax}\!\Big(\big(W_q\big[R(y^{p}_t,m^{p}_t)\big]_{p\in r}+\chi\,W_c\,c^r_t\big)/T\Big),\quad R(y,v)=\Big(\tilde q,\ z_0+\textstyle\sum_k\tilde q_k\,\kappa_0\odot\tilde E_k\big(\tfrac{\varpi}{\langle\varpi\rangle_v}\odot v\odot(y-g_k)\big)\Big),\ \tilde q=\operatorname{softmax}_k\!\Big(\log\pi_k-\tfrac{\psi}{2\bar F_v}\mathbf 1^{\top}\big(\varpi\odot v\odot(y-g_k)^{\odot2}\big)\Big)}_{g_k=G_k(z_0)},\quad \hat c_t=\big(\hat q_t,\hat z_t,\hat s_t\big)=\mathrm{MLP}_g\big(\mathrm{LN}[\mathrm{sg}(\breve r_{t-1});\,\mathrm{Conv}_g(e^{\circ}_{t-8:t-1});\,\kappa^{\circ}_t]\big),\ c_t=\big(\hat q_t,\,\hat z_t+e^{\hat s_t/2}\odot\epsilon_t\big),\ a_t=\textstyle\sum_k\hat q_{t,k}G_k\big(c^{z}_t\big),\ c^{\rm tw}_t=c_t\big|_{\breve r\to\breve r^0},\ e^{\circ}_t=R(\tilde y^{\circ}_t,v^{\circ}_t)-(1-\upsilon)\odot\mathrm{sg}\big(c^{w}_t-c^{{\rm tw},w}_t\big),\ x^{\rm cd}_t=\big[e^{\circ}_t;\,v^{\circ}_t\odot(y^{\circ}_t-\mathrm{sg}(\bar a^{\circ}_t))\big],\ \epsilon_t\overset{\rm train}{=}\operatorname{clip}\big(\mathrm{sg}\big((z^{R}_t-\hat z_t)\oslash e^{\hat s_t/2}\big),\,\pm\epsilon_{\max}\big)
$$

*J-ta′: her act head on EM6's test-time memory* (CCEM1's J-ta, with υ = `lived_share` in place of ϑ, EM6's residual named in (1) and its directional derivative written on it in (2) (CCEM1 R4), and the training draw clamped):

$$
\textbf{(1·ta′) inner loss}\qquad \ell_t(W)\;=\;\tfrac12\sum_{i\in\mathcal W_t}\Big\|\underbrace{\big(\omega^i_t\odot m^i_t\odot\mathrm{sg}(\varsigma^i_t)\big)^{\odot\frac12}\odot\big(y^i_t-f_W(k^i_t)\big)}_{r^i_t(W)}\Big\|^2,\qquad f_W(k)=\big[\,W^{p}_2\tanh(W^{p}_1k+b^{p}_1)\,\big]_{p\in\{\circ,\bullet\}},\quad k^i_t=\mathrm{nrm}\big(\Theta_K[\,c^{w,i};\,e_{h(i)}\,]\big),\quad y^{\circ}_t=\tilde y^{\circ}_t-(1-\upsilon)\odot\mathrm{sg}\big(a^{w}_t-a^{{\rm tw},w}_t\big)
$$

$$
\textbf{(2′) update}\qquad W_t\;=\;W_0+\operatorname{clip}\!\Big(\bar W_t-W_0-\Big[\bar\eta^b_t\,\operatorname{clip}_{\epsilon^b}\!\Big(\frac{\|g^b_t\|^2\,g^b_t}{\epsilon_0+\|\partial_{W^b}r_t(\bar W_t)\,g^b_t\|^2}\Big)\Big]_{b\in\mathfrak B},\;-\tau,\;\tau\Big),\quad g^b_t=\nabla_{W^b}\ell_t(\bar W_t),\quad \bar W_t=W_0+\min\!\big(e^{-\lambda_t\Delta t^{\ell}_t},\,e^{-r_{\min}\Delta t_t}\big)\odot(W_{t-1}-W_0)
$$

$$
\textbf{(3·ta′) read and act}\qquad\big(\mu^r_t(\tau),\,\sigma^{2\,r}_t(\tau)\big)\;=\;\big(L\,G_\tau\,o^r_t,\ 0\big)\;\oplus\;D_\theta\Big(\mathrm{VIB}\big(\Pi[\,o^r_t;\ \bar\kappa^r_t;\ c^r_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big),\qquad o^r_t=\Big[f_{W_t}\big(\mathrm{nrm}(\Theta_Q[\,c^r_t;\,e_h\,])\big)\Big]_{h=1}^{7},\quad R(y,v)=\Big(\tilde q,\ z_0+\textstyle\sum_k\tilde q_k\,\kappa_0\odot\tilde E_k\big(\tfrac{\varpi}{\langle\varpi\rangle_v}\odot v\odot(y-g_k)\big)\Big),\ \tilde q=\operatorname{softmax}_k\!\Big(\log\pi_k-\tfrac{\psi}{2\bar F_v}\mathbf 1^{\top}\big(\varpi\odot v\odot(y-g_k)^{\odot2}\big)\Big),\quad \hat c_t=\big(\hat q_t,\hat z_t,\hat s_t\big)=\mathrm{MLP}_g\big(\mathrm{LN}[\mathrm{sg}(\breve r_{t-1});\,\mathrm{Conv}_g(e^{\circ}_{t-8:t-1});\,\kappa^{\circ}_t]\big),\ c_t=\big(\hat q_t,\,\hat z_t+e^{\hat s_t/2}\odot\epsilon_t\big),\ a_t=\textstyle\sum_k\hat q_{t,k}G_k\big(c^{z}_t\big),\ c^{\rm tw}_t=c_t\big|_{\breve r\to\breve r^0},\ e^{\circ}_t=R(\tilde y^{\circ}_t,v^{\circ}_t)-(1-\upsilon)\odot\mathrm{sg}\big(c^{w}_t-c^{{\rm tw},w}_t\big),\ x^{\rm cd}_t=\big[e^{\circ}_t;\,v^{\circ}_t\odot(y^{\circ}_t-\mathrm{sg}(\bar a^{\circ}_t))\big],\ \epsilon_t\overset{\rm train}{=}\operatorname{clip}\big(\mathrm{sg}\big((z^{R}_t-\hat z_t)\oslash e^{\hat s_t/2}\big),\,\pm\epsilon_{\max}\big)
$$

### Where-list (only what J-ae′ changes against EM3's and EM4's where-lists, which hold otherwise)

- **Seats and slots.** ∘ her, • him; p̄ the other seat. MLP_b has two input slots per seat: **own** (ĝ(o^p)) and **other** (ĝ(o^{p̄→p})), plus the gap bit. **One input type in all four slot-seat pairs:** under `strong` and `complete` every slot holds ĝ of a 48-wide reading through the one frozen R; under `weak` every slot holds a masked raw frame (weak display). θ_b trains on her seat only (`body_grad = self`), so the law his seat runs is the law trained on her seat **on the same input types** (CCEM1 EM4-S1 closed).
- **ĝ(o) = (m ⊙ Σ_k q_k G_k(z), m) ∈ ℝ¹³⁰:** the frame her own body would show for a reading o = (q, z), masked by that person's validity (EM4's R†∘R mean at one frame, applied to any reading). MLP_b keeps EM4's width (261 → 128 → 16).
- **The four slots:**
  - her own slot: **o°_t = R(f°_t, m°_t), her sensed frame, untyped** at every ϑ (EM3 §5.4; CCEM3 ruling 5: the body is moved by what she did; it holds no record of acts);
  - her other slot: o^{•→∘} = o•_t, her reading of him;
  - his own slot: o•_t;
  - **his other slot: o^{∘→•} = e°_t, her typed reading of her own sensed frame** (CCEM1 EM3-S2): "his body, as she models it, receives her acts as remembered (typed)". At ϑ = 1, e° = o° and the line is EM4's seat-symmetric line bit for bit.
  - **e° is always formed on her sensed frame ỹ°** (training: the recorded frame; live: her rendered frame), never on a frame generated by scheduled sampling. Generated frames reach her context inputs only (§8); they never reach ζ⁰ or ζ¹ (CCEM2 item 10; `body.sched_never_zeta`, EM4's B9 as a hard test).
  - **The typed q-part is affine, not convex:** q = q̃ − (1 − ϑ)(q̂^w − q̂^{tw,w}) sums to 1 but may hold negative weights, so ĝ(e°) is an affine combination of her generators, bounded by 3B_G (Proposition B′; chk.py found ≤ 1.01 B_G on random draws, not evidence). MLP_b's other slot is trained on convex readings of him. The negative mass is logged per ϑ level (`body.partner_negmass`); a ReLU-normalised projection exists only as a test path labelled "inexact typing", never drawn.
- **Δt^b_t:** 0.1 s on frames. On an absence step, by the life's one `absence flow` draw: **"moves" ↦ κ_u(Δ), `own.time`'s `absence_clock` row as the operator sets it** (raw / warped / stopped; CCEM3 EM4 ruling 8), so "stopped" with "moves" equals "held" for the body; "only fades" ↦ 0 (ζ held); `gap_carry = blind` ↦ the body family's Δt_blind. One draw per life for chain, body and act ring.
- **Reset at a life's birth** (CCEM2 EM4 defect 1): ζ^p_{t−1} is replaced by the rest balance ζ* at (ĝ = 0, gap = 1) at a birth, in the streamed step, in the 300-s window's scan and in its buffer (the scan's carry multiplied by 0 at the birth). This is v8's reset convention for every carried state (a where-list item in every family), not a selection by content; `body.reset_birth` pins it at a birth placed mid-chunk. The window, the gradient leak, r_b, r_lo, ξ_max, g_max and the stale-ζ₀ log are EM4's (EN4's) unchanged.
- **(3·ae′)'s variance:** EM4's bounded gate, entries (g_max/n)σ(W^r_π) ∈ (0, g_max/n), so the gate lies in [1, 1 + g_max] = [1, 16]; v8's floor σ²_min applied once, after the gate, to the combined variance (EM4's structure governs; EM3's gate on the first summand only is withdrawn).
- **r̆_{t−1}:** v8's read vector of her seat at t − 1 built by **W3′ per target** (EM2's strong-form function, hosted by EN1 under its one name; `p3.mask_him`, with `w3` and `p3.ctx_rows_hers` as aliases): her act is one of her targets, so it reads code° (his half of o zeroed before Π), her rows only in P_m and every summary; LayerNorm over the unmasked entries (CCEM2 item 3).
- **The twin c^tw = c|_{δ⁰→0}:** the act head on v8's read line evaluated at δ⁰ ≡ 0 (query unshifted, gate 1), δ¹ kept, same chain state, same draw. `read_at` is one enum, {current, `delta0_zero`, `prior`, `w0`}: J-ae′ uses `delta0_zero`; H′ uses `prior` (W₀, Λ₀); J-ta′ uses `w0` (EM6's resting network).
- **ε_t:** live, one draw per frame from 𝒩(0, I₃₂) truncated at ±ε_max; in training, the draw implied by her recorded frame, **clamped to ±ε_max** (CCEM1 EM3-m2, CCEM2 objection 2), its clamped share and first two moments logged (alive: mean near 0, variance near 1 after warm-up). One constant serves live and training. **The scheduled-sampling frame uses a third, fresh truncated draw ε′** (pseudo-code only; §8).
- **ϑ ∈ [0, 1]:** ϑ_N's drawn code, **read only where `twin = delta0_zero`** (J-ae′). **υ ∈ [0, 1]: `lived_share`**, an engineering code that takes the same place in H′ and J-ta′; it is never in u, never settable live, fixed at 1 live on those hosts (labelled: "no ϑ_N site on this host"), drawn at gate and stage-B scale only as a diagnostic, and never reported against ϑ_N (CCEM3 serious, ruling 4).
- **Everything else** (y°, ā°, x^cd, the ring, the EMA target copy, ŝ and ŝ^y floors and caps, Conv_g, MLP_g, κ°) is EM3's.

### In words

- She carries eight slow, bounded, satiable numbers, and so does her model of him. Each is filled and drained by two learned rates read from what both people's faces and voices are doing, **always through her own body map, in the same way on both seats**.
- How far below "enough" each of her numbers is expected to be over the next minute keys which lived moments she reads and how sure she is, never what she writes. From what she reads and her last 0.8 s she issues a command in her body's coordinates, and her body renders it.
- **Her twin is the same act with her deficit at zero, at the same random draw.** The difference is exactly what her present need put into the act. What her memory writes as hers, everything she reads back about her own act, **and what her model of his body takes in of her act**, carry only a ϑ-share of that difference. When she lacks nothing, act and twin coincide, and every level of ϑ writes the same thing.
- Without a body (H′, J-ta′) the same machinery can only remove what her lived history put into an act; that share is an engineering code, `lived_share`, not ϑ_N.

---

## 1. Objection table: every EM critic's objection against EM3 (and against the body line J-ae′ takes from EM4), with its repair and where it sits

| # | Critic | Objection | Repair | Where |
|---|---|---|---|---|
| 1 | **CCEM1 EM3-S1 (serious); CCEM2 obj. 1** | Scheduled sampling reuses the implied draw, so c^z = z^R and the "generated" frame is her recorded latent; the context never sees its own latent errors | The scheduled frame uses a **fresh** draw ε′ ~ 𝒩(0, I) truncated at ±ε_max: a_gen = Σ_k q̂_k G_k(ẑ + e^{ŝ/2}ε′). The implied draw stays only in the typing of what is written. **Found here:** the typing draw must follow the frame: a generated context frame is typed with the act-minus-twin difference at ε′, the recorded frame at ε, so "ϑ removes the need share of this frame" holds for both. `guard.em3_draw` extended: "the scheduled frame never uses the implied draw"; tests `en3.fresh_draw`, `en3.typing_draw_follows_frame` | §8 lines 9–12; §10 |
| 2 | **CCEM1 EM3-S2 (serious)** | In AE his body ζ¹ reads her untyped frame, so at ϑ = 0 her need-driven acts persist in a slow state that enters Π (via δ¹) in both act and twin: a fifth leak route | His other slot reads **her typed reading e°** (o^{∘→•} = e°); her own ζ⁰ keeps her sensed frame. At ϑ = 1 identical to the untyped line. Label: "his body, as she models it, receives her acts as remembered (typed)". `em3.typing` extended to ζ¹ and δ¹ (`ae.partner_typed`: at ϑ = 0 and fixed draw, ζ¹ changes by 0 when the head's input is perturbed along δ⁰) | (1·b′); where-list; §10 |
| 3 | **CCEM1 EM3-m1** | The need share depends on the coupling of act and twin noise, which data cannot identify | Label everywhere the share is reported: "**need share under the comonotone (shared-noise) counterfactual; a choice of the search, not identified by data**". Test path `twin_draw = independent` at gate scale: an evaluation of the trained head with independent draws for act and twin, reported beside, never adopted, never a Rule A arm | §5.3; §9 |
| 4 | **CCEM1 EM3-m2; CCEM2 obj. 2** | The implied draw is untruncated in training, so live and training noise laws differ and Proposition B has two constants | ε clamped to ±ε_max in training (in the display); clamped share and moments logged as an alive check; Proposition B′ with one constant | (3·ae′), (3·e′), (3·ta′); §7 |
| 5 | **CCEM1 EM3-m3; CCEM2 item 9; CCEM3 EM3-m3** | J-ae's (1·b) is not EM4's; with EM4's line as filed AE inherits EM4's seat asymmetry | J-ae′ takes EM4's body line, made seat-symmetric and typed (CCEM1's (1·b′)), with EM4's bounded gate and floor displayed in (3·ae′). Counted: 892. If EN4 files the 48-wide readings form instead, J-ae′ takes EN4's line (869); EN4 owns the body line, and `ae.nest_jb2` is run against EN4's J-b2 | (1·b′), (3·ae′); Count |
| 6 | **CCEM1 EM4-S1 (serious, against the body line taken)** | One law on both seats but on swapped input types, so his seat runs the law off-distribution | One map in all four slot-seat pairs (ĝ of a reading under strong/complete; raw frames under weak, with his other slot reading y°) | where-list; weak display |
| 7 | **CCEM1 R1, R2, R3** (rulings) | ε counts where written; R once per setting; D not counted | Taken: ε (now clamped) counted in (3··); R displayed once in (3·ae′), (3·e′), (3·ta′); D in `eval/el3_direct.py`, guarded | Count; §6 |
| 8 | **CCEM1 (expressivity)** | Influence identified under feedback (her live ε as an instrument) is not represented | Not written here (the EN brief has no slot for it). Placement: any such evaluation would be a new route to the forecast handle and must be registered and wired to nothing, like D. Listed as left out | §14 |
| 9 | **CCEM2 obj. 3; item 10** | `own_src = sched_ctx` would feed generated frames into her body | Generated frames reach the ring, her x block and x^cd only; ζ⁰ reads her sensed frame and ζ¹'s other slot reads the typed reading of her sensed frame; `body.sched_never_zeta` (EM4's B9) is a hard test in J-ae′ | where-list; §8 line 24 |
| 10 | **CCEM2 obj. 4; item 5** | A0 with acts breaks the 1.8 GiB rule | `acts = efference` is not hosted on A0 in any form; EN1 drops the row | §3 |
| 11 | **CCEM2 memory** | C + `key = inverse` + acts with the store on sits at the 21 GiB trigger (≈ 1.5 GiB headroom) | H′: store off at every gate (≥ 5.1 GiB); store on only at B = 48 (estimated ≥ 4.6 GiB, to be replaced by `mem.reserved`; headless if it reads below 1.8). J-ae′ (chain, no store): ≥ 3.1 GiB with a display at B = 64 | §3 |
| 12 | **CCEM2 item 6** | `own_src` absent from v8's Rule A list; `theta_scope` vs `own_typing`; `read_at_prior` vs an enum | `own_src` and `ring_src` are Rule A arms (free-running self-likelihood); `own_typing = typed` is an engineering flag; `theta_scope` is nowhere; `read_at` ∈ {current, delta0_zero, prior, w0} | §8; §9.1; §11 |
| 13 | **CCEM2 items 2–3** | Three names for one Principle-3 function; LN over the full width vs over unmasked entries | The act head, its twin and its EMA copy call EN1's one name (`p3.mask_him`; aliases listed) with W3′ per target; LN over unmasked entries, full width as the empty-mask case | where-list |
| 14 | **CCEM2 EMA copy** | Decay 0.999 trails by a quarter epoch: acceptable | Kept; drift logged (`em3.target_drift`) | §9.1 |
| 15 | **CCEM2 budget; count** | AE will grow (≈ 950 estimated); lean H 9.6, AE adder 5.0 + a J-b2 checkpoint | Counted on one footing: 892. Re-priced in §9 with the new items: J-ae′ lean adder 6.1 central; J-ta′ lean 8.3 | Count; §9.3 |
| 16 | **CCEM3 EM3 serious; ruling 4** | In H the lived-state proxy still sits in ϑ_N's live slot, so which host is live would decide what ϑ_N means | **H′ and J-ta′ read υ = `lived_share`**, an engineering code (gate and stage-B scale only, never settable live, 1 live, never reported against ϑ_N). **ϑ_N's u slot is read only where `twin = delta0_zero`** (J-ae′); `rows.u` checks it. On an H′ or J-ta′ host live, ϑ_N has no site (a placement fact) | displays H′, J-ta′; §5 |
| 17 | **CCEM3 EM3-m1; ruling 5** | Her body reads what she did at every ϑ | Outside the switch (the body holds no record of acts). A gate-scale **stage-B** diagnostic `body_own = typed` (ζ⁰ fed e° instead of o°) is reported beside, never drawn as a ϑ sub-row, never adopted, so the operator sees how much need carries forward through her body. In stage A ϑ = 1 and the diagnostic is vacuous, so it is booked at stage B only | §5.4; §9.3 |
| 18 | **CCEM3 EM3-m2** | §16 said "the body relaxes over a gap" | "Relaxes under 'moves' (over κ_u(Δ)); held under 'only fades'; one draw per life with the chain" | §16 |
| 19 | **CCEM3 EM3-m4** | `own_src = sched_all` writes generated frames into her rows in training | Label beside ϑ's results: "**under `sched_all`, what training writes as hers is partly her generated act, typed by ϑ**"; stage-B results per `own_src`, never pooled | §9.1 |
| 20 | **CCEM3 EM3-m5** | AE's D has a body part Δζ⁰, the nearest the record has come to "off"'s score ingredient | Placement sentence beside `seek.forecast`; E12 kept. **Found here:** with the typed partner slot, Φⁿ also moves ζ¹ under her substituted act, so D has a part Δζ¹ (her model of his body taking in her act, his frames held). Route E15 registered and guarded | §6 |
| 21 | **CCEM3 EM4 ruling 8; EM4-m1** | Under "moves" the body must step over `absence_clock`'s κ_u(Δ), not the drawn Δt | Δt^b = κ_u(Δ) under "moves"; `body.clock_row` (stopped + moves ≡ held for ζ) | where-list; §10 |
| 22 | **CCEM2 EM4 defect 1** | The body scan does not reset at a life's birth | Reset in the streamed step, the window scan and the buffer; `body.reset_birth`; the typed ring is also masked at a birth | where-list; §8 line 22 |
| 23 | **CCEM3 checklist (G4, G5, H1)** | Keep `own` on her rows reads y°; G5 line; H1 | Keep results per ϑ level; G5 line: "the residual in x^cd is the new moment's context, not the written target's size"; rate heads reading x^cd logged at every level. Under `strong`, the keep statistic is EN2's (her channels plus his surprise through her body map, D19), which J-ae′ reads unchanged | §11 |
| 24 | **EM4's own items (CCEM1 EM4-m1–m3; CCEM2 EM4 defect 2)** | `rates_read_state` breaks two exact facts; k̂·L_b per variable; leak drift; stale ζ₀ | EN4's; J-ae′ inherits whatever EN4 files, unchanged. None touches (3·ae′) or the act head | §16 |

**EM3's own table (§1 of EM3) carries** with these changes: row 3 (typing) now has six routes (§5.3); row 6 (exposure bias) is repaired by row 1 above; row 15/23 (stability) is Proposition B′.

---

## 2. Parameters, state, inputs, outputs, cost

| Item | Shape | Count |
|---|---|---|
| Act head: Conv_g (49 → 64, width 8); MLP_g with LN (1,796 → 256 → 256 → 145); `build_x` widened by x^cd (113 inputs) | | **≈ 0.66 M** (EM3's) |
| EMA target copy of the act head (stage B only; no gradient) | | 0.59 M stored, not learned |
| Body: MLP_b 261 → 128 → 16 (fp32), θ_ξ, W^r_π (2 × 65 × 8), W_Q (K × 56), δ¹ into Π | | ≈ 0.05–0.10 M (EM4's; unchanged by the typing) |
| Chain (m = 6) | | ≈ 1.26 M (v8's) |
| R, G_k (frozen, one object, d = 32, K = 16) | | 0.25 M pre-fit, not trained here |
| **J-ae′ trained in total** | | **≈ 1.97–2.02 M** |
| J-ta′: EM6's own 0.385 M + v8's shared 0.83–0.95 M + act head 0.66 M | | ≈ 1.88–2.0 M |

- **State:** the chain's U (v8); ζ [B, 2, 8] fp32 with its TwoSum carry; the typed ring [B, 8, 49] fp16, masked at a gap or a birth; training only, EM4's body window buffer [B, 3000, 2, 130] fp16 (his other slot's records are ĝ(e°), already typed when buffered).
- **Inputs:** her cleaned sensed frame and validity; his cleaned frame and validity through R; κ°; Δt, gap and reset bits; u (ϑ_N's code, the absence-flow and clock rows, K4 reading, `p3_form`); ε (drawn live; implied and clamped in training; ε′ fresh for scheduled frames).
- **Outputs:** live, her face and head frame a_t (55 channels; voice and word channels as a prediction of her speech act, EM3 §7); both people's (μ, σ²) at seven windows; y°, x^cd and her typed x block into v8; validation only, D.
- **Cost per frame (B = 1, forward, multiply-adds; private arithmetic):** the chain 16–19 M; body ≈ 0.5 M (EM4) plus ĝ(e°) for his other slot ≈ 0.2 M (16 generator passes; replaces the R†∘R pass on her frame that EM4's asymmetric line did not need); act head two passes (act, twin) ≈ 1.1 M; the twin's read at δ⁰ = 0 ≈ 0.2–0.5 M; G mixtures ≈ 0.4–0.8 M. **≈ 19–22 M live**, inside a 10-Hz budget on the Mac. Training adds the EMA copy's two passes, the fresh-draw frame (one G mixture and one R pass, no gradient, ≈ 0.35 M on substituted frames only) and EM4's window recompute.

---

## 3. Memory under the 1.8 GiB rule (24 GB home card; private arithmetic, not evidence)

Usable ≈ 22.5 GiB with a display, ≈ 23.5 headless (v8 §3.3). Reserved = allocated × 1.05–1.15 until `mem.reserved` measures it; headroom = usable − reserved (upper). **Rule: ≥ 1.8 GiB with a display on every run this file books.**

| Run (B, L; structure) | Allocated (GiB) | Reserved, est. | Headroom display / headless | Verdict |
|---|---|---|---|---|
| **J-ae′ stage A** on a frozen J-b2′ checkpoint (64, 600; host under `no_grad`, gradient only through the act pass) | 7–10 | 7.4–11.5 | ≥ 11.0 / ≥ 12.0 | pass |
| **J-ae′ stage B (joint)** (64, 600; chain m = 6, two-level 50/7; body window 300 s; EMA copy; fresh-draw frames under `no_grad`) | J-b2's 13.2–15.5 + acts 0.5–1.3 + ≈ 0.05 = **13.8–16.9** | 14.5–19.4 | **≥ 3.1 / ≥ 4.1** | pass |
| J-ae′ gate cells (`own_src` × `ring_src`, `body_own = typed`) | as stage B | as stage B | ≥ 3.1 / ≥ 4.1 | pass |
| J-ae′ on chain m = 8 | — | — | **not offered** (J-b2 alone is ≥ 1.5 at B = 48) | — |
| **H′** (C, `key = inverse`, strong W3′), store off (64, 600) | 13.0–15.1 | 13.7–17.4 | ≥ 5.1 / ≥ 6.1 | pass |
| H′, store on, B = 64 | ≤ 18.3 | ≈ 21.0 | ≈ 1.5 | **fail: not booked** |
| **H′, store on, B = 48** | ≈ 15.6 (assuming ≈ 60 % of the peak scales with B) | ≈ 17.9 | ≈ 4.6 / ≈ 5.6 | pass, to be confirmed by `mem.reserved`; headless if it reads below 1.8 |
| A0 + `acts = efference` | — | — | **not hosted** (CCEM2 item 5) | — |
| **J-ta′** (EM6 `ttt`, `person` split, strong, 64, 600) | 9.8–12.2 + 0.5–1.3 = 10.3–13.5 | 10.8–15.5 | **≥ 7.0 / ≥ 8.0** | pass |

- **What the acts add:** gradient only through the act pass (≈ 0.2 GB activations at B = 64, L = 600, bf16, with v8's checkpointing); twin, write copies, EMA copy, fresh-draw frames and ĝ(e°) run without gradient (ĝ is detached from the act head by EM4's `body.act_detached`).
- **The binding J-ae′ row is stage B at ≥ 3.1 GiB with a display.** Data-centre class (80 GiB): every row fits at B = 64.

---

## 4. Training data and objective

- **Data:** the Seamless Interaction train split through the harness's loader (training/data/README.md and loader.py, for shapes only, as EM3 and EM4 recorded them): per 100-ms window, both people's 65 live channels (`face_bs` 52, `head_deg` 3, `voice` 9 with f0 NaN where unvoiced, log(1 + `stt_word_emits`)), `face_present`, Δt, gap flags, resets; lives of 4–40 chained interactions under the harness's **synthetic gap law** (labelled); validation and test on the harness's split with `eval_disjoint`. Whoever the loader puts in seat 0 is "her" for that stream. Similar real dyadic data only through the same pipeline; none booked. **No data was opened for this file.**
- **Input validity:** `inputs.clean` before R, MLP_b, the residual, any normaliser or cast; NaN pitch, a missing voice block or an absent face are "not seen" (v = 0, never zeros); ε is 0 where no channel of her frame is valid; ĝ is multiplied by the owner's validity, so his other slot's ĝ(e°) is masked by her validity v°; gap steps mask the ring and step the body by Δt^b with the gap bit set.
- **Objective: one likelihood of the recorded features** (Principle 10's one objective): −log p(both people's future features over v8's seven windows | lived state) − log p(her next frame | her command law), i.e. v8's L_total on (3·ae′)'s (μ, σ²) (masked Gaussian NLL of both people, VIB, K4 terms with shares (0.4, 0.2, 0.4), the word clause at factor 1, (iii)'s two labelled forms) plus EM3's L_self on her **recorded** frame:
  L_self = − Σ_t m°_t [ log 𝒩(z^R_t; ẑ_t, e^{ŝ_t}) + Σ_k q̃^R_{t,k} log q̂_{t,k} ] − Σ_{t,c} m°_{t,c} log 𝒩(ỹ°_{t,c}; ā_{t,c}, e^{ŝ^y_{t,c}}).
  The two factors share no gradient (r̆ under sg; every act quantity enters v8 under sg; `guard.el3_grad_split`): an engineering split, not a second objective. **The body has no loss of its own** (no term on ζ, δ, ι, ℓ or ξ); it is paid only through the read. **Scheduled sampling never changes a target:** every loss term scores recorded frames.
- **No objective term about his expressions:** his frames are never a target of L_self; nothing rewards, maximises or scores any change in what he does; satisfiers are never a loss term; D is never a loss.
- **Why this objective makes her state carry what brief.md's Principles ask:**
  - *Principle 2:* the body variables are unnamed, bounded and satiable in form; what fills and drains them is learned only because it predicts what in her lived record matters next. The act head is a population fit (labelled "innate start: a population manner, broader than a few reflexes"); what is hers is learned by living, through what the chain writes of her typed acts.
  - *Principle 3:* under `strong` he reaches her act, her body, her model of his body and her memory only through R; **both seats and both slots of the body read through one map**.
  - *Principle 6:* no act is chosen by any value. Need reaches her act only by choosing what she reads and how sure she is (X3 D6); the carried state never reads δ (X2 I23). At zero deficit her act is exactly need-free, so nothing pulls her once satiated.
  - *Principle 10:* the twin, ϑ_N's site, the typed partner slot and D all follow from one separation: her act from his frames, and her present need from her lived state.

---

## 5. ϑ_N and `lived_share`: the site, as a labelled placement (levels drawn, none chosen)

### 5.1 The site (J-ae′ only)
- **The record's question:** may need-driven acts be remembered as her acts? Levels: realised; need-free; mix. **Site:** what her state writes and reads back of her own act: y° (her rows' write values and her x block), e° (the ring and x^cd) **and, new in J-ae′, the other slot of her model of his body** (e° into ζ¹). At ϑ = 1 all are exactly what she did. The act never reads u; ϑ never changes the act at the frame whose write it decides; later acts change through what is remembered, which is the switch's point (`guard.el3_act_blind_to_theta`).
- **Levels drawn per stream at the harness's equal shares** (realised, need-free, mix with ϑ ~ U(0, 1)), settable live, **no default, none labelled chosen**, never adopted by loss, never read by Rule A, a gate or the cut. **Labelled "proxy on Seamless":** her seat is another person, and δ⁰ is an exteroceptive inference of a slow budget, data-silent beyond about five minutes (EM4 §4).
- **Exact at satiation:** where δ⁰_t(𝒯) = 0, a = a^tw and every ϑ writes the same (`ae.satiation_theta_blind`).

### 5.2 `lived_share` (H′ and J-ta′; not ϑ_N)
- Without body variables the twin can only be the population map (H′) or the resting network (J-ta′), so act minus twin is **what her lived history put into the act**, not need. That share is read from **υ = `lived_share`**, an engineering code: drawn {1, 0, U(0, 1)} at gate and stage-B scale as a diagnostic of how much of her act her lived state carries; **never in u; never settable live; 1 live** (her memory stores what she did); never reported against ϑ_N.
- **On an H′ or J-ta′ host, ϑ_N has no site** (a placement fact, printed in the configuration table). `rows.u` asserts that u's ϑ_N slot is read only by code paths with `twin = delta0_zero`.

### 5.3 Typing, so that "0" means 0 (the search's repair; not an operator row)
At every ϑ < 1, nothing her state reads back about her own act carries the part ϑ removes. Six routes, each closed:
1. her rows' writes (y°, frame space; no R reads it);
2. ring, her x block, x^cd's reading (e°, y°; CCS3's typing);
3. the twin's read (evaluated at δ⁰ = 0, not only the head);
4. the spread of her random part (act and twin at one common draw);
5. **her model of his body** (ζ¹'s other slot reads e°; CCEM1 EM3-S2);
6. **the draw of a generated context frame** (typed at ε′, the draw that made it; found here).

Label wherever the need share is reported: **"need share under the comonotone (shared-noise) counterfactual; a choice of the search, not identified by data"**; `twin_draw = independent` prints its sensitivity (CCEM1 EM3-m1). `own_typing = typed` is fixed; `write_only` remains only as a test path labelled "narrower: lived-state part carried forward".

### 5.4 Outside the site (placement facts, not proposals)
- **Her body is moved by what she did, at every ϑ:** ζ⁰ reads her sensed, untyped frame (CCEM3 ruling 5). `body_own = typed` (stage-B gate diagnostic) shows how much need carries forward through her body; it is never a ϑ sub-row.
- **Need reaching her turn-taking through her speech path** (κ°) is outside this operation.
- **K4:** the correction uses write copies; under (iii)-excluded her rows do not write and ϑ is inert there (labelled).

---

## 6. `seek.forecast`: the direct effect, computed on validation only and wired to nothing

- **Definition (evaluation module `eval/el3_direct.py`; not a line):** D^{(n)}_t(a′, a″) = Φⁿ(S_{t−1}; a′, ĥ) − Φⁿ(S_{t−1}; a″, ĥ), ĥ_{t+j} = μ•_{t−1}(τ_j): n steps of the three lines with her frame at t set to a′ or a″, her later frames from the head at ε = 0, his frames set in both arms to v8's forecast of him made at t − 1. Evaluated at (ā, ā^tw): **the effect on her own state of the part her present need put into her act.** n ∈ {1, 10}; 1 % of validation frames; `no_grad`. Two rows side by side, none chosen: `dir_form = controlled` ("mediator at its forecast mean (smoothed)") and `interventional` (eight common draws).
- **D's parts:** ΔU (the chain), Δζ⁰ (her body; CCEM3 m5), and, **new in J-ae′, Δζ¹: her model of his body taking in her act, with his frames held.** Δζ¹ is part of her own state, not his response, so D is still the direct-effect contrast; it is labelled "**direct-effect contrast on her state, including her model of his body (the ingredient of off's score; nothing scores)**". **D is a vector, never a score**; the "on" form (his frames from a forecast that has seen the substituted act) is not written (placement fact).
- **Routes (EM3's E1–E14 hold, each with the harness's label "encodes no act path; broader than off; not the record's direct-effect form", except E1):**

| # | Route | Guard (test) |
|---|---|---|
| E1 | D itself | `guard.el3_direct`; `guard.el3_direct_unread` (no Rule A, gate, cut, probe or log consumer reads it) |
| E2–E8 | twin; G at a counterfactual command; ∂forecast/∂act; several draws and a choice; total effect; x^cd at a counterfactual act; the head reading a forecast of his response | EM3's guards, unchanged |
| E9 | the common (implied, clamped) draw | `guard.em3_draw`: computed once per frame, `no_grad`, consumed only by c, c^tw and their write copies; **never by the scheduled frame** |
| E10 | the read at δ⁰ = 0 | `guard.ae_read_twin`: the literal zero is the only counterfactual argument |
| E11 | her body step at a frame she did not produce | callable only inside E1 |
| E12 | a value on D (deficit on D's arms) | `guard.ae_no_score` |
| E13 | generated frames into her context | `guard.em3_sched`, now with the fresh draw: one draw per substituted frame, no selection, Rule A reads only free-running self-likelihood and v8's L_pred on recorded context; **never into ζ** (`body.sched_never_zeta`) |
| E14 | the EMA target copy | `guard.em3_target` |
| **E15 (new)** | ζ¹ or δ¹ at a counterfactual act of hers through his other slot (her model of his body taking in a candidate act), and any forecast of him that reads it | `guard.ae_partner_doors`: his other slot's input is the realised e° only, except inside E1's Φⁿ; Φⁿ exports no forecast of him; no function maps a candidate act to δ¹ |
| **E16 (new)** | the `twin_draw = independent` test path (a second draw for the twin) | `guard.en3_twin_draw`: evaluation only, consumed by its log, never by a write, a Rule A arm or E1 |

- Under J-ta′ the routes are E1–E14 with EM6's T1–T7 (EM6's E2 twin is the read at W₀); E15 has no analogue (no body). In J-ta′ her frames reach his network W• only through writers' keys, whose her block is typed (y°), and his network's targets are his frames.
- **Placement fact (EM3's, kept):** the act head is a fit of how people act; if recorded people chose acts by forecasting their partner, that regularity is in the fit; nothing here computes, scores or optimises an effect.

---

## 7. Stability: Proposition B′ (by construction; private algebra, not evidence)

**Claim.** With ŝ ∈ [s_min, s_max] and ε, ε′ ∈ [−ε_max, ε_max] in training and live (one constant), every quantity J-ae′ adds to v8 is bounded uniformly in t, ϑ ∈ [0, 1] and the inputs:
1. ‖a‖_∞, ‖ā‖_∞, ‖a^tw‖_∞, ‖a_gen‖_∞ ≤ B_G := max_k sup_z ‖G_k(z)‖_∞ (convex mixtures of tanh-MLP generators with linear outputs);
2. ‖y° − ỹ°‖_∞ ≤ 2B_G; the residual block ≤ ‖ỹ°‖ + 3B_G;
3. e°: q-part in [−1, 2] componentwise with Σ_k q_k = 1 and Σ_k |q_k| ≤ 3; z-part bounded by sup|z^R| + 2 sup|ẑ| + 2e^{s_max/2}ε_max;
4. **his other slot:** ‖ĝ(e°)‖_∞ ≤ 3B_G (affine weights of total mass ≤ 3 on bounded generators; chk.py ≤ 1.01 B_G on random draws, not evidence);
5. ζ ∈ (0, 1)ⁿ for any rates and Δt^b; δ ∈ [0, 1]^{7n}; the gate ∈ [1, 16]; σ² ≥ σ²_min;
6. v8's chain bound 𝒴_τ then holds for the written state, so **the act–memory–body loop cannot diverge at any ϑ.** ϑ is never offered as a stability remedy.

**Not bounded by construction:** settling into a fixed manner. `em3.closed_loop` reports, per ϑ level, the power-iteration estimate of ∂a_{t+10}/∂a_t (his frames from a held-out recording), the 60-s drift of her act statistics, of the chain state and forecast of him, of ζ⁰ **and of ζ¹**: logged, never a condition, never a reason to choose ϑ. Label: "open-loop data, closed-loop use; his frames do not respond to her generated acts".

---

## 8. Forward pass (≤ 30 lines; shapes; J-ae′, with H′ and J-ta′ by flag)

```python
# B streams; seats 0 her, 1 him; host st (chain U or C or ttt W; body zeta [B,2,8]); typed ring [B,8,49]; R, G frozen; u operator rows
def en3_step(inp, st, ring, W, Wt, cfg, u, live, p_sched):                       # cfg.twin in {'delta0_zero', 'prior', 'w0'}
    rb  = host.mask_him(st.r, cfg.p3_form, target=0).detach().flatten(1)            # [B,1728] her read at t-1, W3' per target
    rb0 = host.mask_him(host.read_at(st, cfg.twin), cfg.p3_form, target=0).detach().flatten(1)   # twin's read, no grad
    head = lambda Wh, rr: Wh.heads(Wh.mlp_g(LN(cat(rr, Wh.conv_g(ring), inp.kappa_her, -1))))
    qh, zh, sh, sy = head(W, rb); sh, sy = vfloor(sh), vfloor(sy)                   # [B,16],[B,32],[B,32],[B,65]
    y_s, v_s = inputs.clean(inp.her_sensed if live else inp.raw[:, 0], inp.face_present[:, 0], W.pop)   # NaN -> v = 0
    o_s = R(y_s, v_s); anyv = v_s.any(-1, keepdim=True)                             # [B,48] her reading of her SENSED frame
    eps = trunc_randn(zh, cfg.eps_max) if live else (((o_s.z - zh) * exp(-sh / 2)).clamp(-cfg.eps_max, cfg.eps_max) * anyv).detach()
    a = mix((softmax(qh), zh + exp(sh / 2) * eps), W.G); a_bar = mix((softmax(qh), zh), W.G)   # act [B,65]; corollary discharge
    gen = bern(p_sched, B)[:, None] & (not live) & (cfg.own_src != 'recorded')      # scheduled sampling (Rule A arm; training only)
    eps_g = trunc_randn(zh, cfg.eps_max)                                            # FRESH truncated draw for generated frames
    y_c = where(gen, mix((softmax(qh), zh + exp(sh / 2) * eps_g), W.G).detach(), y_s)   # context frame [B,65]
    o_c = where(gen, R(y_c, v_s), o_s); eps_c = where(gen, eps_g, eps)              # the typing draw follows the frame
    with no_grad():
        Wh = Wt if cfg.stage_b else W                                               # EMA target copy in stage B
        hw, htw = head(Wh, host.wcopy(rb)), head(Wh, host.wcopy(rb0))              # K4 write copies of act and twin
        dC = lambda e: flat(cmd(hw, e)) - flat(cmd(htw, e))                         # act - twin, body coordinates, one draw
        dA = lambda e: mix(cmd(hw, e), W.G) - mix(cmd(htw, e), W.G)                 # act - twin as frames, one draw
    share = u.theta if cfg.twin == 'delta0_zero' else (cfg.lived_share if not live else ones(B))   # theta_N only at the need-free twin
    s = (1 - share)[:, None]
    y_own = (y_c - s * dA(eps_c)) if cfg.own_src == 'sched_all' else (y_s - s * dA(eps))   # her rows' write value (sched_all labelled)
    x_her = y_c - s * dA(eps_c)                                                     # her typed block of x
    e_s, e_c = o_s - s * dC(eps), o_c - s * dC(eps_c)                               # typed readings: sensed frame; context frame
    x_cd = cat(e_c, v_s * (x_her - (a_bar.detach() - s * dA(0))), -1)               # [B,113] typed reading + typed residual
    ring = ring.push(cat(e_c, anyv, -1)).mask(inp.gap | inp.reset)                  # typed ring; cleared at a gap or a birth
    body_in = (o_s, v_s, e_s) if cfg.body else None                                 # (1·b'): her own slot sensed; his other slot typed
    loss = None if live else self_nll(o_s, qh, zh, sh, a_bar, sy, y_s, v_s)         # L_self on RECORDED frames only
    return dict(a=a, y_own=y_own, x_her=x_her, x_cd=x_cd, body_in=body_in), ring, loss
```

- In J-ae′, the host's body step (EN4's, as EM4's `body_step`) takes `body_in`: ĝ(o_s) into her own slot, ĝ(R(his frame)) into her other slot and his own slot, **ĝ(e_s) into his other slot**; Δt^b from `cfg.body_dt` (κ_u(Δ) under "moves", 0 under "only fades"); `tree_where(inp.reset, body_birth, st)` at a birth, also inside the window scan and buffer. Generated frames (`y_c`) never reach it. Under `weak`, `body_in` carries frames (y_s, his raw frame, y_own) instead of readings.
- `host.map_step` takes `y_own` for her rows wherever `target.writers` reads her frames, `x_her` as her block of x, `x_cd` as 113 `build_x` inputs. Every Python branch is on a run-level flag; per-stream rows go through `where`.

---

## 9. Recipe, baselines, budget

### 9.1 Recipe
1. **R** pre-fitted by the harness and frozen (one owner, `R.pre_hash`). **Phase 0b** adds §10's tests and `perf.card_timing` with `acts = efference` on the chain host.
2. **Stage A (`el3_train = frozen_host`), second wave:** on a frozen **J-b2′** checkpoint (EN4's seat-symmetric J-b2, strong). Only L_self trains MLP_g and Conv_g; ϑ = 1, x^cd off, so the host is untouched (and the typed partner slot equals the untyped one). B = 64, L = 600, AdamW on the harness's schedule.
3. **Stage B (`el3_train = joint`):** host and act head in one run from stage A's head; x^cd and her typed x block in `build_x`; ϑ drawn per stream; EMA target copy for the write targets; L_total on the host's parameters, L_self on the head's; the K4 phase as the harness's. L_pred and keep results reported per ϑ cell beside the nest.
4. **Exposure bias:** `ring_src ∈ {reading, emitted}` and `own_src ∈ {recorded, sched_ctx, sched_all}`, Rule A arms at gate scale (never operator rows), **now with the fresh draw**, p ramped 0 → p_max ∈ {¼, ½}; criterion held-out free-running self-likelihood over 60 s with v8's L_pred on recorded context within Rule A's tolerance. Loss targets always recorded. Label beside `sched_all`: "under `sched_all`, what training writes as hers is partly her generated act, typed by ϑ". Scheduled sampling is improper in the limit (Huszár 2015, from memory), which is why it is an arm judged on free-running likelihood (Bengio et al. 2015, from memory).
5. **Diagnostics at stage-B gate scale (reported, never adopted):** `body_own = typed`; `twin_draw = independent` (evaluation only); `lived_share` draws on H′ and J-ta′.
6. **Closed-loop evaluation and D** as §7 and §6.

### 9.2 Baselines (same data, loss on her seat, operator-row draws)
- persistence of her last frame; v8's own forecast of her first window;
- **the reflex forms** (the decisive Principle-5 comparison): context-only head and ring-only head;
- a GRU and a Mamba-style SSM of matched size reading both people's frames (behavioural cloning; under `strong`, his through R);
- the frame-space head (no G_k);
- **the need-ablated head** (W_Q = W_π = 0 in the read it sees; act ≡ twin);
- **the untyped partner slot** (EM3's AE body wiring, his other slot = o°): what typing his model of her costs on v8's forecast of him;
- **J-ta′ against J-ae′ on one data stream and seed:** what a body adds to an act head over a conversation-trained memory, and what that memory adds over a body;
- stage B: the host at x^cd = 0, ϑ = 1 (the nest) against the host with x^cd.

### 9.3 Budget (private arithmetic, not evidence; data-centre = A100-80G-class GPU-hours, low–high (central); home = one 24 GB card, chain-host runs at κ_chain 1.5 / 1.75 / 2.0 (EM4), C and `ttt` hosts at κ 1.3 / 1.6 / 2.0; replaced by phase 0's κ̂)

| Item | Data-centre | Home (central) |
|---|---|---|
| **J-ae′ lean adder:** phase 0b additions 0.3–0.6; stage A on J-b2′ + the need-ablated head 3.9–6.2 (EM3); closed loop at ϑ = 1 0.3–0.6; `twin_draw = independent` 0.1–0.3 | **4.6–7.7 (6.1)** | **9.2 / 10.7 / 12.2 h ≈ 0.45 day at 1.75** |
| J-b2′ checkpoint, if not in the set (EM4's adder, EN4's line) | +5.7–12.0 (9.0) | +13.5 / 15.8 / 18.0 h |
| **J-ae′ full set:** phase 0b 0.45; stage A 3.2; stage A comparisons (need-ablated, context-only, ring-only, untyped partner) 3.5; stage B joint with the fresh-draw arms 7.4–10.0 (8.6; EM3's 8.2 + 5 % for the generated frame); Rule A arms on the chain 4.0; `body_own = typed` stage-B gate 1.65; `twin_draw` 0.2; closed loop at three ϑ 1.0; D 1.1 | **19.1–29.0 (23.7)** | **35.6 / 41.5 / 47.4 h ≈ 1.5 / 1.7 / 2.0 days** |
| **H′ lean** (EM3's lean H unchanged: stage A on the strong C checkpoint, two reflex forms, closed loop, D; store off at gates) | 7.3–12.0 (9.6) | 12.5 / 15.4 / 19.2 h |
| **J-ta′ lean:** phase 0b 0.45; stage A on the frozen EM6 lean checkpoint (strong, W3′) 2.4–3.8 (3.0); two reflex forms 2.4–3.6 (3.0); closed loop 0.5–1.0 (0.75); D 0.8–1.5 (1.1) | **6.4–10.5 (8.3)** | **10.8 / 13.3 / 16.6 h ≈ 0.55 day at 1.6** |
| EM6 lean checkpoint, if not in the set | +14.5–28.9 (20.8) | +27.1 / 33.3 / 41.7 h |
| J-ta′ full set (stage A, three baselines, stage B ≈ 1.3 × an EM6 run, Rule A arms, closed loop, D, `twin_draw`, phase 0b) | ≈ 15–23 (18.6) | ≈ 24 / 30 / 37 h |

- **Beside the critics' proposed sets** (none chosen; the final set is the operator's):
  - on **CCEM3's set** (J-b2 adder and EM3's AE gate already in it): J-ae′'s lean adder replaces the AE gate (5.0 → 6.1), **+1.1 central**, ≈ 14.7 home days at 1.6 instead of 14.6;
  - on **CCEM1's B′** (EM6 lean in the first wave): **J-ta′ lean adds 8.3 central** and needs no new host checkpoint; J-ae′ would need the J-b2′ checkpoint as well (6.1 + 9.0 = 15.1);
  - on **CCEM2's set** (coupling lean): either needs its host checkpoint (J-ae′ 15.1; J-ta′ 29.1).
- **J-ae′ against J-ta′, in one line:** J-ta′ is cheaper on a set that already trains EM6 and has wider memory headroom (≥ 7.0 against ≥ 3.1 GiB); only J-ae′ gives ϑ_N its need-driven argument. On J-ta′ ϑ_N has no site.

---

## 10. Tests (named before any code; code tests on synthetic tensors, not experiments)

- **Kept from EM3:** `el3.nest_v8`; `ae.nest_jb2` (now against EN4's seat-symmetric J-b2′: J-ae′ at ϑ = 1, x^cd = 0, act unused, bit for bit); `ae.satiation_theta_blind`; `ae.theta_blind_at_zero_need`; `p3.act_rows` (map not held fixed); `em3.typing` (extended to six routes); `em3.spread`; `el3.twin_prior`, `ae.twin_zero`; `el3.self_only`; `guard.el3_grad_split`; `guard.el3_act_blind_to_theta`; E1–E14's guards; `el3.k4_wcopy`; `el3.nan_pitch`; `el3.gap_ring`; `el3.no_effect`; `em3.bounded` (now B′); `em3.closed_loop`; `em3.target_drift`; `rows.no_place`.
- **New:**
  - `en3.fresh_draw`: on substituted frames c^z ≠ z^R in general and the generated frame's draw is not the implied one; ε′ ~ truncated 𝒩(0, I) by moments over 10⁵ draws.
  - `en3.typing_draw_follows_frame`: at ϑ = 0, a generated context frame's typed reading equals the twin's reading at ε′.
  - `en3.eps_clamp`: training ε ∈ [−ε_max, ε_max]; clamped share and first two moments logged.
  - `ae.partner_typed`: at ϑ = 0 and fixed draw, ζ¹, δ¹ and the read change by 0 when the head's input is perturbed along δ⁰; at ϑ = 1, (1·b′) equals the untyped seat-symmetric line bit for bit.
  - `ae.seat_symmetric`: all four slot-seat inputs are ĝ of a reading under `strong`/`complete`, raw frames under `weak`; MLP_b's input statistics per slot logged by seat.
  - `body.partner_negmass`: the negative mass of e°'s q-part logged per ϑ level.
  - `body.sched_never_zeta` (EM4's B9, hard): no generated frame reaches ζ⁰, ζ¹ or the window buffer.
  - `body.reset_birth` (birth mid-chunk; streamed, scan and buffer); `body.clock_row` (Δt^b = κ_u(Δ) under "moves"; "stopped" + "moves" ≡ "held" for ζ).
  - `rows.u`: ϑ_N's slot is read only where `twin = delta0_zero`; `lived_share` is never in u and is 1 live.
  - `guard.ae_partner_doors` (E15); `guard.en3_twin_draw` (E16).
  - `mem.reserved` on every §3 row; `mem.display_guard` on H′ store on at B = 48.

---

## 11. Settings rows: switches and the configuration table (none decided; no default; none labelled chosen)

| Row | What J-ae′ (and H′, J-ta′) does with it |
|---|---|
| **ϑ_N** (`need_acts_stored`) | its site only in J-ae′ (§5.1): her rows, her x block, ring, x^cd and her model of his body's other slot; drawn, settable live, no default, "proxy on Seamless"; on H′ and J-ta′ **no site** (`lived_share` is engineering, 1 live) |
| **`seek.forecast`** | D computed as a contrast on validation only, two rows, read by nothing, now with parts ΔU, Δζ⁰, Δζ¹; E1–E16 guarded; no score; the "on" form not written (placement fact) |
| **K4 and its readings; K4b** | her-row correction from write copies; shares (0.4, 0.2, 0.4) and the word clause at factor 1 untouched; (iii)'s two forms as the host's; EM4's label "under (i) his covered groups leave her body's rates as well: broader than (i) on the rate part"; no reading chosen; no act credited to anyone; K4b: ζ¹ conditions only |
| **`own.time`** | first ground: Δt^b = κ_u(Δ) under "moves" (the operator's `absence_clock`, trained at raw only, labelled); second ground: one absence-flow draw per life for chain, body and act ring (moves / only fades), settable live, no default; the ring carries nothing across a gap |
| **The singular evening, `keep_singular`, the keep criterion** | the host's at every level; her written act passes the chain's bounds; keep `own` on her rows reads y°, so keep results are reported per ϑ level (G4); under `strong` the keep statistic is EN2's (her channels plus his surprise through her body map); the body's r_b is a timescale bound, not a surprise bound (labelled) |
| **Erasing or overlaying; `cause_birth`; `write_depth`** | the host's; not representable in ζ |
| **The permanence floor; the prior pull on means** | act on the chain as v8; neither reaches ζ (labelled); r_lo is a speed bound, not a floor level |
| **`mourn.drains`, `partner_maps`** | ζ⁰ never drained; ζ¹ carries across partners until his frames move it (no reset at a new partner; reset only at a life's birth) |
| **`omission.stings`** | no place; `self_nonarrival` (efference source) is her command's, outside the switch |
| **`bond.any`, `attn.feeds`** | no place; context note kept: any of his channels may become an intake by learning, under `strong` only through R |
| **No place here** | `hostile.binds`, `detach`, `letgo.operator`, L25, L27, `protest.valued`, `ache.ages`, `disclose.valued`, K9/Q36, `send_snippets`, the habit exponents (mapped onto neither ϑ, `lived_share` nor any typing flag), guests' templates, and every row the harness marks no place |
| **Engineering, never operator rows** | `lived_share`, `own_typing`, `own_src`, `ring_src`, `twin_draw` (test path), `body_own` (diagnostic), `read_at`, ε_max, s_min, s_max |

**Never inputs to the act head:** u, D, his raw frames or stored raw values under `strong` (only through R), the loader's turn labels, any deficit on D's arms, `lived_share`.

---

## 12. Ablation predictions (stated before any run; not evidence)

- **Remove r̆ (reflex forms):** her self-likelihood falls most beyond the 0.8-s ring; act ≡ twin, so ϑ is inert.
- **Remove the deficit's read (W_Q = W_π = 0):** act ≡ twin; ϑ inert; self-likelihood falls only at horizons where the slow budget changed what she read, if anywhere.
- **Untype his other slot:** at ϑ < 1, δ¹ drifts with her need-driven acts; v8's forecast of him moves with her past need at need-free, which the typed form forbids.
- **Implied draw in place of the fresh one for scheduled frames:** the `own_src` arms differ only in q̂, so Rule A's free-running criterion cannot separate them on the latents; larger 60-s drift in the closed-loop log.
- **Remove G_k (frame-space head):** worse calibration on channels her body map couples.
- **Remove the residual from x^cd:** v8's forecast of him after her unpredicted acts worsens.
- **ϑ (live only; a proxy in training):** at need-free, her rows and her model of his body drift less from their population values over a life than at realised, by the share her need contributes; at zero need, no difference.
- **J-ta′ against J-ae′:** J-ta′ better on within-conversation self-likelihood where her manner with this partner differs from the population; J-ae′ better at horizons where slow deficits changed what she read.

---

## 13. Comparison with existing operations

| Operation | Where J-ae′ agrees | What J-ae′ represents that it cannot, or why it is not just it |
|---|---|---|
| **Attention** | the read is content-addressed (the chain's sparsemax key) | need is an additive query term that is exactly zero at satiation; and the operation knows which of its inputs it caused, at what need share |
| **SSMs (S4, Mamba, LRU)** | the body is an S6-class input-dependent diagonal relaxation with log-space rates; the ring is a short linear filter | bounded in (0, 1), satiable, read only as a key and a gate; its own past outputs re-enter typed, not as ordinary inputs |
| **Linear attention, fast weights, DeltaNet** | the chain's writes are an associative state | which content is "hers" is decided before the write by a twin at a common draw |
| **LSTM / GRU** | a matched GRU is a baseline | her act passes through a frozen body generator and returns through the same body's reading; a GRU's output has no body and no efference path |
| **Memory networks (NTM, DNC)** | the chain is the memory | the write head decides what of her own act is written as hers; the read address is chosen by need |
| **World models (Dreamer, RSSM)** | acts and the other's frames are separate inputs, so Φⁿ exists | no return, value or imagination in training; roll-outs only in E1 |
| **Active inference; comparator models** | the act is a prediction of her own next frame in her body; the corollary discharge is subtracted | no free-energy objective over policies; precision of the self-signal is not scaled |
| **Homeostatic RL** | body variables with deficits zero at satiation | no act is chosen by drive reduction |
| **Behavioural cloning** | the head imitates her seat | its output re-enters her state as hers, typed, with a need-free twin |
| **Pearl's counterfactual** | abduction (implied draw), action (δ⁰ → 0), prediction (twin) under a location–scale model | used as a memory-typing operation inside a trained recurrent system, applied to every slow state that reads her act, including her model of him |
| **J-ta′ (beside it)** | the same act head, typing and twin machinery | J-ta′'s twin is the resting network W₀ (lived share, not need); its memory learns features of this partner within the conversation; it has no body and no ϑ_N site |

---

## 14. Ingredients (cited to the X-files) and what was left out

**Used:** X3 B3 (own acts as known inputs, efference not evidence); X2 I24 (stored state reads her need-free act: the twin, as a placement of ϑ_N, not a fixed rule) and X1 K1 (need overlay with an efference copy); X2 I11 (efference-copy cancellation inside adaptation: the residual); X3 B4 (self/other attribution by prediction error); X3 C5 (output factorised through a body: G_k); X3 D1 (likelihood with her own acts given); X3 C4 (affect as reads); X2 I23 (the carried state never reads the deficit) and X3 D6 (need keys a read or scales precision, never shifts a mean); X3 A7 (the ring primitive); EM4's body step, bounded gate and window (from EL4); EM2's W3′ and one R; EM6's test-time memory (J-ta′); v8 throughout. Primary sources as in EM3 §14 (von Holst and Mittelstaedt 1950; Sperry 1950; Wolpert, Ghahramani and Jordan 1995; Crapse and Sommer 2008; Brown et al. 2013), plus, from memory and said so: Bengio et al. 2015; Huszár 2015; Pearl 2001; Orvieto et al. 2023 (LRU); Gu and Dao 2023.

**Left out, and why:** a motor state of its own (a fourth recurrence); any value, return or homeostatic cost over acts (Principle 6; it would make D a score); deficit as a direct input of the head (D6); precision scaling of the self-signal (a fourth line); learning by living inside the head (frozen live; learning by living is the host's); a model of his response to her candidate acts; DAgger and professor forcing (no expert; an adversary); **her live ε as an instrument for influence under feedback** (not in this slot; it would be a registered route wired to nothing); a twin of her speech path; J-ae on EM6 (≈ 1,000 tokens; CCEM1 did not propose it) and J-ae on lived time (EN4's slot).

---

## 15. What could reach Claude

Nothing. No act, command, residual, twin, ϑ value, `lived_share`, deficit, body variable, mark or D is written into a prompt. J-ae′ changes only the frames she shows and what her state writes and reads of her own acts. No fixed text for Claude is proposed.

---

## 16. The synthetic gap law, and what is left open

- **Labelled "synthetic gap law":** gap lengths in training are drawn independently of the recordings, which carry no dates. The typed ring is masked at a gap or a birth and learns nothing about elapsed time. **The body relaxes toward the rest balance at the rest rates over κ_u(Δ) under "moves", and is held under "only fades"; one draw per life with the chain and the act ring.** That exponential shape in Δt is set by construction; the rest rates are learned from synthetic gap steps inside the 300-s window only, mostly short gaps (labelled beside the absence-flow row). How her body, or her model of his, should move over real hours is not identifiable from Seamless. Under `gap_carry = blind`, J-ae′ is the host's blind cell with `acts = efference`; never adopted.
- **Open (for the critics; none an operator question):**
  - whether CCEN1 counts EM4's bounded gate and floor in (3·ae′) as displayed here (+38) or as a where-list item (as EM3 did);
  - EN4's final body line (ĝ or readings form: 892 or 869) and its EM4 items (window, leak, `rates_read_state`, staleness), which J-ae′ inherits unchanged;
  - whether the affine typed q-part in his other slot needs more than a log (`body.partner_negmass`);
  - the residual's calibration between training and live (only measurable live);
  - `own_src` and `ring_src` by Rule A;
  - whether J-b2′ or EM6's lean is in the first set, which decides whether J-ae′ or J-ta′ is the cheaper second-wave adder.

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
