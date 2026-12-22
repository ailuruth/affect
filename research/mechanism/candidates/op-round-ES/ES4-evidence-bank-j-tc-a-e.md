# ES4: the evidence bank operational, and J-tc-a-e

Designer ES4, round ES, 2026-12-22. Slot: row ES4 of op-round-ES/00-brief.md (deepens ER3 and ER6). Read: the operator decision (problem-core-operation.md, last section); brief.md at the repository root (there is no research/mechanism/brief.md); the top of report.md (summary, the open list with its context notes, Report 143); CCER1, CCER2 and CCER3 in full where they touch ER3, ER6 and the joins; ER3 and ER6 in full; ER5 (v10.3 and harness v17) for the interface. training/data was not reopened: every shape used here is ER3's and ER6's, which CCER1 and CCER2 checked. **No data was opened.**

**Private files** in /tmp/claude-0/ES4/ (not evidence): len.py (CCEH1's script, copied unchanged from ER3's folder; it reproduces ER3's 177 / 353 / 308 and J-tc-a's 183 / 249 / 503); disp.md and arm.md (the display blocks of this file); chk2.py (an antithetic random-number check of Proposition G and of the newest-pair swap e-value; the largest mean increment over 5,000 random miscalibrated nulls was 4·10⁻¹⁶, and every swap e-value averaged exactly 1.0); fwd.py (the forward pass, 29 lines).

## Count and length, first

- **Two settings, three equations each.** **Setting E is J-tc-a-e** (ER3's bank on ER6's J-tc-a; `tc.source = draw`, `bank = on`). **Setting I is the evidence bank operational**, act-free (ER3 deepened; `tc.source = innovation`, `bank = on`). Line (1) is shared by both and is J-tc-a's line (1) unchanged. Each setting then has its own (2) and (3). Every line is one display line and one assignment (a tuple in (2), as ER3's (2·e)).
- **Counting convention.** CCEB1's as kept through CCEN1, R-N1 applied once, CCEO1's rulings R-O1 to R-O6, counted with CCEH1's script over this file's display blocks, labels included. R is given on both footings at EQ6's increments (strong = weak + 20; R written = weak + 103), as ER3 and ER6 count. Masks are displayed where they index state (as ER3 did). CCER1's R-R1 column (state rules) is printed beside the count.

| Setting | (1) | (2) | (3) | Weak | Strong, R sym. | R written | State rules | Against (same footing) | **Longer or shorter** |
|---|---|---|---|---|---|---|---|---|---|
| **E: J-tc-a-e** | 180 | 430 | 512 | **1,122** | **1,142** | **1,225** | 4 (ξ̄, s, C, 𝓜) | J-tc-a (ER6) 935 / 955 / 1,038 | **longer, +187 (+20.0 % / +19.6 % / +18.0 %)** |
| | | | | | | | | CCER1's estimate for this join, ≈ 1,085 / 1,105 / 1,188 | +37 over the estimate |
| **I: the bank operational** | 180 | 370 | 339 | **889** | **909** | **992** | 4 (ξ̄, s, C, 𝓜) | ER3 main 838 / 858 / 941 | **longer, +51 (+6.1 % / +5.9 % / +5.4 %)** |
| arm `bank_outcome = types_given_change` | — | 402 in E (−28); 376 in I (+6) | — | E 1,094; I 895 | E 1,114; I 915 | E 1,197; I 998 | 4 | the same setting at main | E shorter by 28; I longer by 6 (her compensator still needs c^r) |

**Where the length goes.**
- **E against J-tc-a (+187):**
  - line (2) +181: the bank's recursion, the bet on the draw-minus-ghost trace, his outcome and his own-view null, and the triple (a^C, ã, s) read from his own view;
  - line (3) +9: three views of one MLP_c written once (J-tc-a wrote two views in full, so the generic form saves about 40 tokens); the bounded bank read on his targets only; π added to MLP_ℓ's outputs; the own-view restriction for S, p and π;
  - line (1) −3: the label only; the line is J-tc-a's.
- **I against ER3 (+51):** the bounded read tanh(𝓜/𝓜̄); the own-view restriction (S, p, π)^{χr}; his read law and her law both from h (ER3 read his law from the null view); the triple written with one shared argument.
- **E is now the longest setting in the record (1,225 written).** The act head is about 170 tokens of it (CCER1 ER6-m4's print): without the head, E is about 1,055 written.
- Nothing is hidden. Every function outside the lines is a stated primitive (softmax, softplus, σ, tanh, log-sum-exp, masked LayerNorm, MLPs with stated widths, the linear recurrence F_α, a ring buffer, EN3's G_k readout) or a parameter-only term in the where-list.

---

## The equations

**Line (1), shared by both settings** (J-tc-a's line (1), byte-identical but for the label):

$$
\textbf{(1·e) change}\qquad \big(\varepsilon^r_t,\ \bar\xi^r_t,\ s^r_t\big)=\Big(\mathrm{pres}^r_t\,\mathbb 1\big[\|u^r_t\|^2\ge1\big],\ \bar\xi^r_{t-1}+\varepsilon^r_t\,(\xi^r_t-\bar\xi^r_{t-1}),\ (1-g_t)(1-\pi^r_t)(1-\varepsilon^r_t)(1-\varnothing^r_t)\,(s^r_{t-1}+\Delta)\Big),\quad u^r_t=\gamma\odot\big(\xi^r_t-\bar\xi^r_{t-1}\big),\quad \xi^r_t=E\big(x^r_{t-7\ldots t}\big),\quad \varnothing^r_t=o^r\,\mathrm{pres}^r_t\,(1-\varepsilon^r_t)\,\mathbb 1\big[S^{\chi r}_{t-1}(s^r_{t-1}+\Delta)\le\kappa^{\varnothing}\big]
$$

**Setting E: J-tc-a-e**

$$
\textbf{(2·E) contingency and evidence}\qquad \big(C_{t,\ell},\ \mathcal M_t\big)=\Big(\bar C_{0,\ell}+a^{C}_{t,\ell}\,(C_{t-1,\ell}-\bar C_{0,\ell})+m_{t-1}\begin{bmatrix}b_{t-1,\ell}\\ \chi_{t-1,\ell}\end{bmatrix}\begin{bmatrix}e_{t-1}\\ x_{t-1}\end{bmatrix}^{\top},\ \ \log\!\big(\omega+\tilde a_t\,e^{\mathcal M_{t-1}}\big)+\nu_t\big(\theta_t\,o_t-\log\textstyle\sum_j\mathrm{sg}(c^{\bullet}_{t,j})\,e^{\theta_{t,\cdot j}}\big)\Big),\quad \theta_t=\mathrm{diag}\big(s_t\odot P\,\mathrm{vec}(b^{\epsilon}_t-b^{\epsilon'}_t)\big)\,B,\quad o_t=\big[1-\varepsilon^{\bullet}_t;\ e^{\bullet}_{t,1:K}\big],\quad c^{\bullet}_t=\big[1-p^{\chi\bullet}_{t-1}(\Delta);\ p^{\chi\bullet}_{t-1}(\Delta)\,\pi^{\chi\bullet}_{t-1}\big],\quad e^{r}_t=\big[\,\varepsilon^r_t\,\mathrm{softmax}(W_p u^r_t);\ \varnothing^r_t\,\big],\quad b_{t,\ell}=F_{\alpha_\ell}\big([\,\hat e_t(\epsilon_t);\ \hat e_t(\epsilon'_t);\ e^{\bullet}_t\,]_{t-\delta}\big),\quad \hat e_t(\epsilon)=\big(\varepsilon^{\circ}_t\,\mathrm{softmax}(W_p u^{\circ}_t)\big)\big|_{x^{\circ}_t\to[\mathrm{sg}(\hat q_t);\,\mathrm{sg}(c^{z}_t(\epsilon));\,m^{\circ}_t]},\quad \big(a^{C}_t,\tilde a_t,s_t\big)=\big(e^{-\Delta t_t\,\mathrm{softplus}(W_r\check h)},\ e^{-\Delta t_t\,\mathrm{softplus}(W_{\tilde a}\check h)},\ 4\,\sigma(W_s\check h)\big),\ \check h=h^{\chi_\bullet}_{t-1}
$$

$$
\textbf{(3·E) law, read and act}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=\Big(L^r\big[\bar\xi^r_t+p^r_t(\tau)\,\hat m^r_t\big],\ B^r(\tau)\Big)\oplus D_\theta\Big(\mathrm{VIB}\big(\Pi[\,h^r_t;\ [r{=}\bullet]\tanh(\mathcal M_t/\bar{\mathcal M});\ \bar\xi_t;\ \log S^r_t(s^r_t);\ \log S^r_t(s^r_t+\tau);\ \mathbf 1_r\,]\big),\ \kappa_t,\ \varphi(\tau)\Big),\quad p^r_t(\tau)=1-\frac{S^r_t(s^r_t+\tau)}{S^r_t(s^r_t)},\quad S^r_t(s)=e^{-\beta^r_t s}\textstyle\sum_k w^r_{t,k}\,\bar\Phi\Big(\frac{\log s-m^r_{t,k}}{\varsigma^r_{t,k}}\Big),\quad \big(\beta,w,m,\varsigma,\hat m,\pi\big)^r_t=\mathrm{MLP}_\ell(h^r_t),\quad (S,p,\pi)^{\chi r}_t=(S,p,\pi)^r_t\big|_{h^r_t\to h^{\chi_r}_t},\quad h^{\circ}_t=h^{\chi_\circ}_t,\ h^{\bullet}_t=h^{\mathbf 1}_t,\quad h^{\chi'}_t=\mathrm{MLP}_c\Big(\mathrm{mLN}_{\chi'}\big(\big[\chi'\odot\log(C_{t,\ell}+\bar\gamma);\ \Lambda_{t,\ell}^{\top}(\chi'^{s}\odot b_{t+1,\ell})\big]_{\ell}\big)\Big),\ \chi'\in\{\mathbf 1,\chi_\circ,\chi_\bullet\},\quad \Lambda_{t,\ell}=\textstyle\sum_{q}\omega_{\ell,q}\log\big(C^{q}_{t,\ell}+\bar\gamma^{q}\big),\quad \big(\hat q,\hat z^{\rm act},\hat s\big)_t=\mathrm{MLP}_g\big(\mathrm{LN}[\mathrm{sg}(\mathrm{VIB}(\Pi[\cdot])|_{r=\circ,\,\tau=0,\,t-1});\,\mathrm{Conv}_g(x^{\circ}_{t-8:t-1});\,\kappa^{\circ}_t]\big),\quad c^{z}_t(\epsilon)=\hat z^{\rm act}_t+e^{\hat s_t/2}\odot\epsilon,\quad a_t=\textstyle\sum_k\hat q_{t,k}G_k\big(c^{z}_t(\epsilon_t)\big),\quad \epsilon_t\overset{\rm train}{=}\operatorname{clip}\big(\mathrm{sg}\big((z^{R}_t-\hat z^{\rm act}_t)\oslash e^{\hat s_t/2}\big),\,\pm\epsilon_{\max}\big)
$$

**Setting I: the bank operational (act-free)**

$$
\textbf{(2·I) contingency and evidence}\qquad \big(C_{t,\ell},\ \mathcal M_t\big)=\Big(\bar C_{0,\ell}+a^{C}_{t,\ell}\,(C_{t-1,\ell}-\bar C_{0,\ell})+m_{t-1}\begin{bmatrix}b_{t-1,\ell}\\ \chi_{t-1,\ell}\end{bmatrix}\begin{bmatrix}e_{t-1}\\ x_{t-1}\end{bmatrix}^{\top},\ \ \log\!\big(\omega+\tilde a_t\,e^{\mathcal M_{t-1}}\big)+\nu_t\big(\theta_t\,o_t-\log\textstyle\sum_j\mathrm{sg}(c^{\bullet}_{t,j})\,e^{\theta_{t,\cdot j}}\big)\Big),\quad \theta_t=\mathrm{diag}\big(s_t\odot P\,\mathrm{vec}(b^{e^\circ}_t-b^{c^\circ}_t)\big)\,B,\quad o_t=\big[1-\varepsilon^{\bullet}_t;\ e^{\bullet}_{t,1:K}\big],\quad c^{r}_t=\big[1-p^{\chi r}_{t-1}(\Delta);\ p^{\chi r}_{t-1}(\Delta)\,\pi^{\chi r}_{t-1}\big],\quad e^{r}_t=\big[\,\varepsilon^r_t\,\mathrm{softmax}(W_p u^r_t);\ \varnothing^r_t\,\big],\quad b_{t,\ell}=F_{\alpha_\ell}\big([\,e^{\circ};\ c^{\circ}_{1:K};\ e^{\bullet}\,]_{t-\delta}\big),\quad \big(a^{C}_t,\tilde a_t,s_t\big)=\big(e^{-\Delta t_t\,\mathrm{softplus}(W_r\check h)},\ e^{-\Delta t_t\,\mathrm{softplus}(W_{\tilde a}\check h)},\ 4\,\sigma(W_s\check h)\big),\ \check h=h^{\chi_\bullet}_{t-1}
$$

$$
\textbf{(3·I) law, null and read}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=\Big(L^r\big[\bar\xi^r_t+p^r_t(\tau)\,\hat m^r_t\big],\ B^r(\tau)\Big)\oplus D_\theta\Big(\mathrm{VIB}\big(\Pi[\,h_t;\ \tanh(\mathcal M_t/\bar{\mathcal M});\ \bar\xi_t;\ \log S^r_t(s^r_t);\ \log S^r_t(s^r_t+\tau);\ \mathbf 1_r\,]\big),\ \kappa_t,\ \varphi(\tau)\Big),\quad p^r_t(\tau)=1-\frac{S^r_t(s^r_t+\tau)}{S^r_t(s^r_t)},\quad S^r_t(s)=e^{-\beta^r_t s}\textstyle\sum_k w^r_{t,k}\,\bar\Phi\Big(\frac{\log s-m^r_{t,k}}{\varsigma^r_{t,k}}\Big),\quad \big(\beta,w,m,\varsigma,\pi\big)^r_t=\mathrm{MLP}_\ell\big(h_t\big),\quad (S,p,\pi)^{\chi r}_t=(S,p,\pi)^r_t\big|_{h_t\to h^{\chi_r}_t},\quad h^{\chi'}_t=\mathrm{MLP}_c\Big(\mathrm{mLN}_{\chi'}\big(\big[\chi'\odot\log(C_{t,\ell}+\bar\gamma);\ \Lambda_{t,\ell}^{\top}(\chi'^{s}\odot b_{t+1,\ell})\big]_{\ell}\big)\Big),\ \chi'\in\{\mathbf 1,\chi_\bullet\},\ h_t=h^{\mathbf 1}_t,\ \chi_\circ=\mathbf 1,\quad \Lambda_{t,\ell}=\textstyle\sum_{q}\omega_{\ell,q}\log\big(C^{q}_{t,\ell}+\bar\gamma^{q}\big)
$$

**Order at each step** (J-tc-a's order, with the bank added):
1. On a gap frame, v10.4's gap sub-step first (one absence step: no write, no bet, ν = 0, Δt = κ_u(Δ), the restart weight ω added once, ring and traces frozen); then the frame step.
2. Line (1) on both seats; her mark timed by S^{χ∘}, his by S^{χ•}.
3. Line (2): the bank's increment at frame t, read from what was held before frame t (h^{χ•}_{t−1}, the traces through t − δ, the own-view law held before the frame); then the table's decay and the write of moment t − 0.1 with that moment's own keep flag.
4. The dead-time ring takes frame t's source rows and exposures; the traces advance.
5. Line (3): the views (one stacked MLP_c call), the laws, the read; in E the act head's draw for t + 1 is formed after the step (v10.3's `ActDraw`).

### Where-list (J-tc-a's and EQ6's where-lists hold unless amended; changes marked ▲)

**Shared**
- r ∈ {∘ her, • him}. x^r_t = [R(y^r_t, m^r_t); m^r_t] is EQ6's (1s), counted on the strong and written footings. E (the change encoder over 8 frames), γ, W_p, Δ, g_t (gap), π^r_t (presence change), F_α, δ (`qc.dead_time`, phase 0a), C̄₀, γ̄, γ̄^q, ω_{ℓ,q}, κ^∅, o^r, L^r, B^r, ⊕ and φ(τ) are EQ6's.
- ▲ **Three masks, one MLP_c** (2,240 → 256 → 128, masked LayerNorm; one weight set):
  - **𝟏** keeps every entry: h_t = h^𝟏_t;
  - **χ∘ (her view)**: in E, J-tc-a's mask (zeroes the draw and ghost rows of log C at every quantity q and lag, and of the traces through χ∘^s). In I, χ∘ = 𝟏;
  - **χ• (his own view)** ▲: keeps only the entries indexed by **his** source rows (his 8 typed change rows and his mark row), his exposure row, **his** 9 target columns and his exposure column; χ•^s keeps his rows of the traces; mLN_{χ'} takes its statistics over the kept entries and zeroes the rest, including the Λᵀ block's columns that are not his. Kept: 100 entries per lag of log C and 10 per lag of the Λᵀ block, 440 inputs of 2,240.
  - **Stacked views** (CCER2 ER3-T2): the views are one MLP_c call on 3B rows in E (2B in I) with a per-row mask in mLN; `slot.conform.view_stack` checks it equals the separate calls.
- ▲ **(S, p, π)^{χr}**: each person's survival, change mass and type law read from that person's view: hers from h^{χ∘} (her law, her mark), **his from h^{χ•}** (his null law, and the timing law of his mark). His read law (S•, p•, used for his targets) stays on h (full).
- ▲ **π^r ∈ Δ^8 is added to MLP_ℓ's outputs** (his and her type law given a change; ER3 had it; J-tc-a's display had left it implicit). MLP_ℓ 128 → 256 → 2 × 41.

**Line (2): the table** (E: J-tc-a's 27 × 20 per lag, 2,160 fp64; I: J-tc-inn's 28 × 20 per lag, 2,240 fp64)
- E: source rows [ê(ε); ê(ε′); e•] (her draw, her ghost, his changes and mark), J-tc-a's. I: [e°; c°_{1:K}; e•] (her typed changes and mark, her compensator, his), J-tc-inn's; c°_t = sg(p^{χ∘}_{t−1}(Δ) π^{χ∘}_{t−1}), with χ∘ = 𝟏.
- ε_t: v10.4's `ActDraw.eps` (EN3's implied, clipped draw in training; one truncated-normal draw per frame live; no draw on a gap frame, `valid = 0`). ε′_t: **`inp.ghost`**, a truncated normal at ±ε_max from the iterator's counter-keyed generator (v10.4; CCER2 ER6-T2), never rendered. With `ghost_k > 1` (ES6's arm) the ghost rows hold the mean of k ghosts' ê.
- m_{t−1} = ς(h^{χ∘}_{t−2}) · n_{t−1} · (1 − g), the keep flag from aux(h^{χ∘}); m reaches the table only.
- ▲ **The table's rate a^C reads his own view h^{χ•}_{t−1}** (J-tc-a read h^χ). Reason: Proposition G (§2) needs every entry h^{χ•} reads to be written without her. Cost: the table's forgetting no longer sees her rows (power, not validity). Arm `rate_view = her` restores J-tc-a's form; Proposition G then holds at pull off only (§2.3).

**Line (2): the bank** (as ER3 unless marked)
- **𝓜_t ∈ ℝ^J, J = 64, fp64.** Bettor i = (k, ℓ, κ): her type k (1…8), trace constant ℓ (4), forgetting scale κ ∈ {fast, slow} (ã initialised at half-lives of 2 min and 3 days).
- **His outcome** o_t ∈ Δ^K (K + 1 = 9 cells: no change, or his change of type 1…8); his mark is not an outcome.
- ▲ **His null** c•_t ∈ Δ^K: the no-change mass and typed change mass of his **own-view** law held before frame t, at his age s•_{t−1} (Setting I writes c^r for both seats, her c° being her compensator).
- ▲ **The bet.** E: θ_t = diag(s_t ⊙ P vec(b^ε_t − b^{ε′}_t)) B: **her draw rows' trace minus her ghost rows' trace**, through frame t − δ (CCER1's join). I: b^{e°} − b^{c°}, ER3's innovation trace. P ∈ {0,1}^{64×32} the fixed index map (arm `bet_form = dense`); B = tanh(B̃) ∈ (−1, 1)^{64×9}; s_t = 4σ(W_s ȟ) ∈ (0, 4)^{64}. So |θ| < 4 and |g| < 8 nats per frame.
- ▲ **ν_t = pres•_{t−1} · (1 − g_t) · k4•_t** (CCER1 ER3-m3): predictable presence (frame t − 1), no gap, his whole-seat `k4_write` factor (a harness draw). A frame at which he has left counts as the no-change cell with that weight.
- ▲ **The restart weight is capped** (CCER1 ER3-S1): **ω_i = ω_max σ(w_{ω,i})**, with **ω_max = 19/36,000 ≈ 5.3·10⁻⁴ per step**, an engineering constant fixed here, before any run, never chosen by loss (the value that gives every bettor an average run length of at least one lived hour to a crossing of log 20; §1). It is a parameter-only term (R-N1).
- ▲ **ã_t = e^{−Δt_t softplus(W_ã ȟ)}** and **s_t** read his own view ȟ = h^{χ•}_{t−1} (ER3 read h^χ; J-tc-a has no bank). The permanence floor's r_min bounds the rate where its row asks for one.
- **Births and drains:** a life is born with 𝓜 = 0; a drain sets 𝓜 ← 0 whatever the pull; the bank has no population point.
- **Gradient routing (a training fact, not a line):** L_grow reaches B̃ and W_s only; s and ã read ȟ under stop-gradient; c• enters under stop-gradient (displayed). The decoder's gradient reaches B̃, W_s, W_ã and w_ω through tanh(𝓜/𝓜̄) and nothing upstream of them.

**Line (3)**
- ▲ **The bounded read** (CCER2 ER3-T1): Π reads tanh(𝓜_t/𝓜̄), **𝓜̄ = 10 nats**, an engineering constant fixed here. In E only **his** targets read it ([r = •]); her targets, her code, her law, her marks and the act head never do (the bank is in 𝓗, §3.6). In I both targets read it (no act exists).
- E: her targets read h^{χ∘} (her view), his read h (full), as J-tc-a. The act head is EN3's, on sg(VIB(Π[·])) at r = ∘, τ = 0, t − 1: Π at r = ∘ has no bank input.
- Everything else is EQ6's line (3): the closed-form part L[ξ̄ + p m̂], the log-normal mixture in fp64 with the cast before log S, `p3.kappa_inverse` under strong.

---

## In words

- **What she holds.** EQ6's change record and timed contingency table, and a bank of 64 running bets. Each bet stakes, after a kind of change of hers seen through a trace, on what he does next, against **his own forecast of himself**: the forecast of his next change that is formed from his own record only.
- **Setting I (no acts).** Her changes are her recorded changes, centred by her own expectation of them (her compensator). The bank is ER3's, with three repairs: its null is his own record (a Granger null, not a view that knows when she last changed), its restart weight is capped so the number has a fixed operational meaning (at most one false crossing per lived hour per bettor on average), and it is read through a bounded transform.
- **Setting E (with her randomised act).** Her changes are the changes her act head's draw would make, and beside each sits the change a second, never-rendered draw from the same head would have made (the ghost). The bank bets on the **difference** of the two traces. Live, the ghost can never reach him. So, whatever she has learned about him, and **whatever his null forecast is, right or wrong**, the bank cannot grow on average unless her randomised act moves him (§2). In training on Seamless her "draw" is her recorded deviation from her head's mean, and the bank is then Setting I's kind of statistic with a one-sample compensator.
- **What reads the bank.** In E only her model of him (her forecast of him and his read law, through h). Her code, her act head, her own law and marks, the rate, the gain and the keep flag never see it.
- **What is learned:** what a change is, its types, both people's laws, his own-view law, the table and its read, which kinds of her change to bet on, how much, on which of his outcomes, how fast evidence is forgotten, and (E) the act head. **What is not learned and cannot be:** the bound on false crossings (fixed by ω_max), the validity of the bank under a calibrated null, and in E live, the non-positive growth under "her draw does not move him". These hold for every value of every parameter.
- Nothing in either setting names a partner, a situation, a behaviour or a feeling.

---

## 1. CCER1's serious objection first: the restart weight

**The objection (ER3-S1).** The guarantee's content is set by ω and ã, which only the decoder trains. With ω ≈ 0.5 a correct detector crosses log 20 under H₀ within seconds, and nothing stops the decoder raising ω until the bank is a recency feature with a void guarantee. ER3's decision rule (iii) and prediction 1 read the detector against a type-I level (5 %) that holds only at the pure corner.

**Repair 1: ω capped at a fixed engineering constant (0 tokens; where-list).** ω_i = ω_max σ(w_{ω,i}) with ω_max = 19/36,000. The decoder still trains w_ω, but only within (0, ω_max). Test `es4.omega_cap`: for w_ω drawn from ±10⁶, ω ≤ ω_max bit for bit.

**Repair 2: the guarantee restated with its operational reading.**

*Proposition P1′ (validity for every parameter value; ER3's P1 with the wording of CCER1 ER3-m4).* Let F_{t−1} be everything recorded through frame t − 1 (both seats' features and presence, the draw and ghost records, the harness draws, the gap schedule), parameters fixed. Let H₀ be: at every frame where ν_t > 0, E[o_t | F_{t−1}] = c•_t (his own-view null law is mean-calibrated given the whole past). Then for every parameter value, every keep weight, every singular-evening level, every (pull, floor) cell, every gap law and every dead time δ ≥ 1, for each bettor i and every stopping time τ:

E[e^{𝓜_{τ,i}}] ≤ 1 + ω_i · E[N_τ] + E[D_τ],

where N_τ is the number of steps of the life up to τ and D_τ the number of drains. So **(e^{𝓜_i} − 1)/ω_i is an e-detector in the sense of Shin, Ramdas and Rinaldo**, and the average run length to a crossing of log(1/α) is at least (1/α − 1)/ω_i steps. At ω_i = ω_max and α = 0.05 that is **36,000 steps: one lived hour**. Ville's inequality holds at the pure corner (ω → 0, ã ≡ 1), reported only.

*Proof.* ER3's four steps, unchanged, with three checks for this file:
1. the increment is an e-value under H₀ for any F_{t−1}-measurable θ (convexity of exp on the simplex);
2. ν_t is now F_{t−1}-measurable by construction (pres•_{t−1}, the gap bit, a harness draw), so step 2 no longer needs ER3's missing-at-random label;
3. θ_t reads the traces through t − δ (draw, ghost and his rows in E; her changes and compensator in I), and s_t, ã_t and c•_t read h^{χ•}_{t−1}. All are F_{t−1}-measurable. **Live in E, her rendered act re-enters her inputs at t + 1** (CCER3's item "owed"). That changes nothing here: re-entry adds her later frames to F, and every bet input at t is formed from F_{t−1};
4. the decayed Shiryaev–Roberts unrolling: each started term is a nonnegative supermartingale with initial conditional mean at most ω_i; optional stopping and summation give the bound; a drain adds at most 1. ∎

**The lived-time run-length reading.** The bound counts **steps of the life**: lived frames, plus one step per absence (v10.4's gap sub-step), whatever the absence's length. So "one hour" is one hour **of lived time**, not of wall-clock time, and a long absence costs the guarantee one step. Label beside every bank quantity: "at most one false crossing of log 20 per lived hour per bettor on average (ω capped); evidence relative to his own-view null; never causal (Setting I)".

**Repair 3: false alarms per hour replace the 5 % reading.**
- **Measured quantity.** On an evaluation copy of the bank that is reset to 0 at each crossing of log 20 (read by nothing; never trained), the number of crossings per lived hour, per bettor and averaged.
- **Bound under H₀.** By the renewal argument, the long-run crossing rate is at most ω_i/(1/α − 1) per step, i.e. at most ω_i · 36,000/19 per lived hour: **≤ 1 per lived hour at ω_i = ω_max**, lower at the learned ω_i (printed per bettor).
- **Where it is measured.** Setting I: on ≥ 60-s shifted dyads (his stream against hers from the same interaction, shifted; her changes cannot have moved him) on dev, **and on training streams** (CCER2 ER3-T3; the train/dev gap of the bank's growth printed). Setting E: the same on Seamless (implied draws), and live the ghost bank (§3.7).
- **ER3's 5 % reading** is kept for the reported pure corner only, run on the same shifted dyads.
- **Decision rule (iii)** is rewritten in §6.

**Why the cap does not decide anything.** ω_max is an engineering constant of the detector's run length, like the bet cap (4) or J. It sets no level of any operator row, reads nothing of him, and no behaviour follows from a crossing (nothing reads a crossing at all; the decoder reads tanh(𝓜/𝓜̄)).

---

## 2. J-tc-a-e's growth proposition: stated, proved, scope labelled

### 2.1 Statement

**The null H₀^d ("her draw does not move him").** For every frame s, her draw ε_s is conditionally independent of his whole record given F_{s−1}. In words: the randomised part of her act carries no information about anything he does, beyond what her pre-draw past already held. Her head's mean (her deterministic part) may move him freely; H₀^d is about the draw only.

**The σ-field 𝒢.** His whole record over the life (his features, presence, changes, marks and types), the exogenous schedule (gaps, Δ, operator rows, drains) and the harness draws for his seat. Nothing of her draws, her ghosts or her lived frames is in 𝒢.

**Proposition G (non-positive growth, whatever his null model).** In Setting E, live, under H₀^d, for every value of every parameter, for **every null law c•, calibrated or not**, for every bettor i and every frame t, in the cells named in §2.3:

E[ν_t g_{t,i} | 𝒢] ≤ −½ ν_t E[θ_{t,i}ᵀ (diag c•_t − c•_t c•_tᵀ) θ_{t,i} | 𝒢] + O(E|θ|³) ≤ 0,

with equality only where the bettor stakes nothing. Consequently:
1. at the pure corner (ω → 0, ã ≡ 1) the expected log-wealth at any fixed (𝒢-measurable) time is ≤ 0;
2. each started term of the decayed sum, log V^{(s)}_t = log ω + Σ_{r=s}^{t} (log ã_r + ν_r g_r), has E[log V^{(s)}_t | 𝒢] ≤ log ω: **no started bet gains in expected log terms**;
3. the same holds for any fixed average of bettors, and in the arm `bank_outcome = types_given_change`.

**Corollary (what a positive growth rate means, live).** If a bettor's mean log-growth over the frames he is present is positive, H₀^d is false: her randomised act moves him. This is an intention-to-treat statement about her own draws, and it needs no calibration of anything.

### 2.2 Proof

1. **Her draw and her ghost are exchangeable given 𝒢 and her pre-draw past.** Live, ε_s is a fresh truncated-normal draw, independent of F_{s−1}. Under H₀^d it is also independent of his record given F_{s−1}. So ε_s ⟂ (F_{s−1}, 𝒢). The ghost ε′_s comes from the counter-keyed generator and is independent of everything, with the same law. Let Z_s collect the F_{s−1}-measurable arguments of ê (her window, q̂, ẑ, ŝ, her validity, ξ̄°). Then, given (Z_s, 𝒢), the pair (ε_s, ε′_s) is i.i.d., so X_s = ê(Z_s, ε_s) − ê(Z_s, ε′_s) has conditional mean zero, and E[X_s | 𝒢] = 0.
2. **The trace difference has conditional mean zero.** b^ε_t − b^{ε′}_t = Σ_{s ≤ t−δ} w_{t,s} X_s, where the weights w come from the fixed filter constants, the dead time and the gap freezes (all in 𝒢). Hence E[b^ε_t − b^{ε′}_t | 𝒢] = 0. Her rendered act re-entering her inputs makes Z_{s+1} depend on ε_s, which does not matter: each X_s is centred given (Z_s, 𝒢).
3. **The bet has conditional mean zero.** s_t reads h^{χ•}_{t−1}, which is 𝒢-measurable in the cells of §2.3, and B and P are parameters. θ_t is linear in the trace difference, so E[θ_t | 𝒢] = 0.
4. **Jensen on log-sum-exp.** o_t, c•_t and ν_t are 𝒢-measurable (his outcome, his own-view law held before t, his presence at t − 1, a schedule bit, a harness draw). So

   E[g_t | 𝒢] = E[θ_t | 𝒢]·o_t − E[log Σ_j c•_{t,j} e^{θ_{t,j}} | 𝒢] ≤ 0 − log Σ_j c•_{t,j} e^{0} = −log 1 = 0,

   because log-sum-exp is convex and c• lies on the simplex. The second-order term is −½ θᵀ(diag c − ccᵀ)θ, strictly negative unless θ is constant across his outcomes. Multiplying by ν_t ∈ [0, 1] keeps the sign. Items 1–3 of the statement follow by summing at fixed times, by log ã ≤ 0, and by linearity. ∎

*Private check (chk2.py, not evidence):* 5,000 random draws of a miscalibrated null on 9 cells, a fixed outcome, a bettor's tilt and size, and a hard-threshold change map whose magnitude depends on her pre-draw state; the antithetic mean of g was at most 4·10⁻¹⁶.

**Where it differs from P1′.** P1′ needs c• calibrated and gives a run-length guarantee at any stopping time. Proposition G needs no calibration but gives a sign of the expected log-growth at fixed times. Neither implies the other. Together: live, a wrong model of him cannot manufacture evidence on average (G), and a right one bounds false crossings per lived hour (P1′).

### 2.3 Scope (labelled beside every result of Setting E)

| # | Scope | Why | Outside it |
|---|---|---|---|
| G-1 | **Live only.** | Step 1 needs ε to be a fresh draw. In training ε is EN3's implied draw, her recorded deviation from the head's mean; it has the ghost's law only if the head is calibrated **in law** (CCER1 ER6-m1). | On Seamless only P1′ holds (with his own-view null calibrated). The implied-draw PIT per coordinate is printed beside every E result (`acts.implied_pit`). |
| G-2 | **Cells where the table's write weight m is a schedule fact:** keep rows off and the singular-evening level off. | h^{χ•} reads his rows of C, whose writes are weighted by m, and m reads her surprise through h^{χ∘} (her lived frames, which live depend on her past draws). | A residual is printed per keep level by `es4.growth_null` (§9.2); validity under P1′ is unaffected (m enters only F_{t−1}-measurable quantities). This is the same scope as ER6's draw-minus-ghost identity (ER6 §4.3). |
| G-3 | **The table's rate read from his own view** (main). | Otherwise the rate of his rows reads her view, and her lived frames with it. | Arm `rate_view = her`: G holds at pull off only (rate = r_min, a parameter). |
| G-4 | **The bank's inputs from his own view:** c•, s, ã and his mark's timing law from h^{χ•}; ν from his presence. | Step 3 and step 4. CCER1's "if the null view excludes her rows" is made exact here: it must also exclude her through the rate (G-3), the write weight (G-2) and his mark's law. | With ER3's null view (her compensator kept) or J-tc-a's marks' law S^χ (her lived target columns kept), G fails: c• can correlate with past draws through her rendered frames. Neither is used in E. |
| G-5 | **Fixed times, not stopping times.** | Conditioning on F_{t−1} reveals which earlier pair was rendered, so the bet is not centred given F_{t−1}. | A bank stopped when it looks large can show growth by selection. Anytime validity without calibration needs the swap form (§14, recorded, not written). |
| G-6 | **Her draw, not her act.** | H₀^d concerns the randomised part only. | Her deterministic part may move him; G says nothing about it. The corollary is ITT evidence about her own draws, never about her act as a whole, and never about him in the world beyond this engine. |

---

## 3. The rest of the slot

### 3.1 `null_view = his_only` (CCER1 ER3-m1)
- **The defect.** ER3's null view kept her compensator rows, whose hazard resets at each of her changes, so his "null" knew when she last changed and could absorb most of the timed contingency the bank exists to carry.
- **Repair.** In both settings the null is read from **his own view** χ•: his rows and columns and his exposure only. It is the Granger null (his next change given his own record), and it is the view Proposition G needs.
- **Arms (Setting I only; reported, never adopted by loss):** `null_view = her_comp` (ER3's filed view, labelled "reads her compensator, which encodes her change times") and `null_view = full` (diagnostic corner: the bank should collapse toward zero).

### 3.2 The decisive cell split so that it tests one change (CCER1 ER3-m2)
- **The defect.** ER3's ES1 changed both the bank's form and where his law was read from.
- **Repair.** In Setting I his **read** law is from h, as in J-tc-inn; only his **null** is from h^{χ•}. Two cells, each changing one thing:
  - **ES1′ (form):** J-tc-inn + h^{χ•} (his own-view law trained at the same ½ weight) + `free64`: a 64-wide diagonal linear recurrence z_t = λ ⊙ z_{t−1} + U[vec(b^{e°}_t − b^{c°}_t); o_t; c•_t], λ = σ(learned), read as tanh(z/𝓜̄). Equal state (2,240 + 64), equal inputs, equal views. Only the bank's form differs.
  - **ES1″ (the validity-making term):** Setting I with the normaliser −log Σ_j c•_j e^{θ_j} replaced by a learned per-bettor bias. Same nonlinearity and recursion; no e-process property.
  - **E-ES1′** for Setting E: J-tc-a with h^{χ•} plus `free64` fed by the draw-minus-ghost trace.
- **Decisive negatives (printed if they hold):** `free64` ties Setting I on 2–30-s L_pred and his timing (the form adds nothing to forecasting at equal state); ES1″ ties it (the normaliser adds nothing to forecasting). The bank then keeps only its guarantees (P1′, and G in E).

### 3.3 Predictable presence (CCER1 ER3-m3)
ν_t = pres•_{t−1}(1 − g_t) k4•_t, and a frame at which he has left is the no-change cell. P1′'s step 2 then needs no missing-at-random assumption. Under Proposition G presence never mattered (his presence is in 𝒢). Label: "a frame at which he leaves counts as no change; P1′ holds where his own-view law is calibrated including such frames".

### 3.4 A bounded read and stacked views (CCER2 ER3-T1, T2)
- Π reads tanh(𝓜/𝓜̄) with 𝓜̄ = 10 nats. Validity is untouched (the read is not the state).
- Label (CCER2): "the slow bettors' forgetting is set by initialisation on Seamless (ã ≈ 1 on every lived frame there); live, a slow bettor's level under the null tends to log(ω/(1 − ã)), which the bounded read keeps inside the training range of Π's input".
- The views are one MLP_c call (§ where-list); `slot.conform.view_stack`.

### 3.5 The training-stream null-drift probe (CCER2 ER3-T3)
The shifted-dyad probe (false crossings per lived hour, §1) runs on training streams and on dev, printed side by side, with the bank's mean growth per bettor on aligned and shifted dyads. The train/dev gap measures the in-sample optimism ER3 §4 loss 4 names. Nothing is adjusted by it.

### 3.6 Fences on L_grow and on the bank (CCER3 ER3, ruling 7)
- **In E the bank is in the her-source set 𝓗** (with the draw and ghost rows of C, the ring and the traces): 𝓜, θ, g and the read tanh(𝓜/𝓜̄). Certificate (a) is unchanged: her code, act head, law, marks, rate, gain and keep flag are formed from no 𝓗 leaf.
- **L_grow's gradient reaches B̃ and W_s only, never an act head or any input of one** (`guard.er3_grow_no_act`). An act head trained on growth would be contingency-seeking, the "on" form of `seek.forecast`, which is not representable here.
- **Lineage:** any record with `grow_upstream = on` forbids every act form; a Setting I checkpoint forbids every act form (no act head on an evidence checkpoint, as ER3); J-tc-a-e trains from scratch (J-tc-a's taints).
- **The bank is read only by her model of him:** "read only by her forecast of him (h), never by her code, her act head, her law, her marks, a row, a loss other than the decoder's, or a default" (CCER3's wording for ER6, applied here).

### 3.7 The ghost bank (CCER3's live placebo; evaluation, read by nothing)
- With one more ghost ε″ (v10.4's `ghost_k + 1`), an evaluation copy of the bank bets on b^{ε″} − b^{ε′}, never rendered on either side. It is computed live and on dev, logged, and read by nothing.
- **What it gives:** under H₀^d the draw bank and the ghost bank have the **same conditional law of each pair given her pre-draw state and his record**, so the ghost bank's crossings per lived hour are a live reference for the draw bank's, with no calibration.
- **Label (its limit):** "same law per pair, not the same joint law across frames: her rendered draw re-enters her inputs and the extra ghost does not". It is a reference, not a test.

### 3.8 The `types_given_change` arm (CCER3 ER3, ruling 6; offered, not chosen)
- The bettor tilts only his type law given a change: g = ε•_t(θ_t · softmax(W_p u•_t) − log Σ_{j=1}^{8} sg(π^{χ•}_{t−1,j}) e^{θ_j}), B ∈ (−1, 1)^{64×8}. His no-change then pays exactly 0.
- P1′ holds under "his own-view type law given a change is calibrated"; Proposition G holds unchanged (ε•, the type outcome and π^{χ•} are in 𝒢).
- Display: (2·E) 402 (−28; c• is no longer needed); (2·I) 376 (+6; her compensator still needs c^r). Results under the two forms are never pooled. **Neither is chosen; neither is a level of `omission.stings`** (§8).

---

## 4. Training data and objective

**Data.** The Seamless Interaction `official_split = train`, both people per 100-ms window, through the harness's session cache and iterator over training/data/loader.py's features, after v10.4's one offline input stage (V1 and the one V2 rule fixed before R's pre-fit). Lives of 4–40 interactions; gaps by the harness's synthetic law ("shape in Δt set by construction; only the carry is scored"); chunks L = 600 at B = 64, plus 7·B pair rows on chunk-aligned windows (frames 293–599). Each seat is "her" in turn. On Seamless her changes and implied draws are a recorded person's (label). Selection on `eval_disjoint` dev; tests on `eval_disjoint` test and `v3_split` test. No data was opened for this file.

**Objective, Setting E** (J-tc-a's, with the own-view law and the bank):

L = Σ_r NLL(features^r_{t+τ} | μ^r_t(τ), σ^{2r}_t(τ)) + λ_time [L_time°(S^{χ∘}) + ½ L_time•(S•) + ½ L_time•(S^{χ•})] + L_type + λ_pair L_pair + β_VIB KL + L_self + λ_G L_grow

**Objective, Setting I** (ER3's, with his read and null laws apart):

L = L_harness + λ_PP (L_time° + ½ L_time•(S•) + ½ L_time•(S^{χ•}) + L_type) + λ_D L_dist + λ_pair L_pair + λ_G L_grow + β L_VIB

- **L_time•(S^{χ•})** at the ½ weight (J-tc-a's engineering constant, never Rule A) is the only term that trains his own-view law: maximum likelihood is what makes the null calibrated, which P1′ needs and G does not. L_type trains π and π^{χ•} on the same split.
- **L_grow** = −mean over his frames and the 64 bettors of ν_t g_{t,i}, gradient to B̃ and W_s only. With c• fixed under sg, it is his log-likelihood under each bettor's alternative law minus a constant: GROW (Grünwald, de Heide and Koolen) and prequential likelihood. λ_G ∈ {1, 0} (0 is a corner).
- **L_self** (E only): EN3's likelihood of her own recorded command at the implied draw; it reaches the act head only, whose input is sg(code°).
- L_harness, L_dist, L_pair and β L_VIB are EQ6's (K4 at shares (0.4, 0.2, 0.4), the word clause at factor 1, (iii)'s two labelled forms).

**What learns from what.** E, γ̂, W_p, W_r, C̄₀, ω_{ℓ,q}, MLP_c, MLP_ℓ, Π, VIB, D_θ, L^r, B^r: the likelihoods. B̃, W_s: L_grow and the decoder. W_ã, w_ω: the decoder only, w_ω within (0, ω_max). The act head (E): L_self. R never learns; ρ_{ι,k} and T_e are family buffers; δ and the input stage are phase-0a measurements.

**Train against live (E; label, with CCER1 ER6-m1's sentence).** "On Seamless the draw rows are her recorded changes through the act head, and the draw-minus-ghost contrast is an innovation contrast whose compensator is one draw from the head's law; it is null-centred only where the head is calibrated in law. Live the draw is randomised. Proposition G holds for every parameter value, so training on implied draws can change the bank's power live, never its sign under H₀^d."

**Why this objective gives her state what the Principles ask.**
- **Principle 6: no term rewards his expressions.** L_grow is a log-likelihood ratio of his recorded outcomes. It pays as much for predicting that he will not change as that he will; more changes of his do not raise it. Nothing is generated, scored as an act or chosen by it. L_self is her own command.
- **"Living with" and persistence:** the table and the bank's slow scale carry what was learned about this partner across turns and days on the absence clock.
- **The dyad as one system:** the bank holds, per kind of her change and per time scale, how strongly his next changes depend on hers beyond his own record, in nats that mean the same in every dyad. Live in E, that dependence is on her own randomised acts.
- **Learned, not derived:** no behavioural law is written. The test-martingale form (a tilt likelihood ratio, a decayed sum of starts) and the draw-and-ghost pair are statistical primitives with no behavioural content.
- **Principles 1 and 2:** continuous features in, no label, no emotion variable, unnamed learned change types. **Principle 3:** §7.

---

## 5. Every objection from the ER critics against ER3 and ER6, with its repair and where it sits

Serious objections first (one: CCER1 ER3-S1). Items that belong to another ES slot are answered with the critic's repair and the slot that writes it; nothing here contradicts it.

| # | Critic, objection | Repair | Where |
|---|---|---|---|
| 1 | **CCER1 ER3-S1 (serious):** the restart weight is trained only by the decoder; the 5 % reading applies only at the pure corner | **ω = ω_max σ(w_ω), ω_max = 19/36,000 fixed before any run, never by loss; P1′ restated with the lived-time run length (≥ 1 lived hour to log 20 per bettor); false alarms per lived hour on shifted dyads replace the 5 % rule; 5 % kept for the pure corner only; `es4.omega_cap`** | where-list (bank); §1; §6 rule (iii) |
| 2 | CCER1 ER3-m1: the null view reads her compensator, which encodes her change times | the null is his own view χ• in both settings (the Granger null); `null_view = her_comp` a reported arm in I, `full` a diagnostic corner | where-list (masks); §3.1 |
| 3 | CCER1 ER3-m2: the decisive cell mixes the bank's form with the null view | his read law from h in I, only the null from h^{χ•}; ES1′ (form only, against `free64` at equal state and views) and ES1″ (normaliser only, against a learned bias); E-ES1′ for E | §3.2; §6 |
| 4 | CCER1 ER3-m3: ν reads his presence at frame t | ν = pres•_{t−1}(1 − g)k4•; a frame he leaves is the no-change cell; label | where-list; §3.3 |
| 5 | CCER1 ER3-m4: the e-detector citation | "(e^𝓜 − 1)/ω is an e-detector in Shin, Ramdas and Rinaldo's sense; ARL to 1/α ≥ (1/α − 1)/ω steps" | §1 P1′ |
| 6 | CCER1 ER3-m5: two recurrences in one tuple line | state rules printed beside the count: 4 in each setting | count table |
| 7 | CCER2 ER3-T1: the decoder reads raw log-wealth that drifts live | Π reads tanh(𝓜/𝓜̄), 𝓜̄ = 10 nats (engineering); the slow-bettor label | where-list (3); §3.4 |
| 8 | CCER2 ER3-T2: the second MLP_c pass is launch-bound | one stacked MLP_c call on 2B (I) or 3B (E) rows with per-row mLN masks; `slot.conform.view_stack`; priced at ≈ ×1.08 per extra view (§9.4) | where-list; §9.4 |
| 9 | CCER2 ER3-T3: in-sample optimism trains the decoder on a biased bank | the shifted-dyad probe on training streams beside dev; train/dev growth gap printed | §3.5 |
| 10 | CCER3 ER3 ruling 6: `omission.stings` not separable as filed | `bank_outcome = types_given_change` written and counted (402 / 376), offered, not chosen, never pooled | §3.8; §8 |
| 11 | CCER3 ER3 ruling 7: TC9–TC11 decide nothing; the decoder reads 𝓜 for her targets; L_grow must never reach an act head | in E the bank is in 𝓗 and read only by his targets ([r = •]); `guard.er3_grow_no_act`; lineage taints; routes registered with "decides nothing" | §3.6; §8 |
| 12 | CCER3 ER3: the probe's nominal level is engineering | kept as engineering (α = 0.05 and log 20 for the reading only; never a threshold that decides anything) | §6 registry |
| 13 | **CCER1 joins: J-tc-a-e owed, with its growth property** | written in three lines (1,122 / 1,142 / 1,225); Proposition G stated and proved; its six scope items labelled, including two CCER1's sketch did not name (the write weight and the table's rate) | equations; §2 |
| 14 | CCER3 joins: J-tc-a-e with null = S^χ•, ghost bettors as live placebo, validity under re-entry owed | the null is his marks' law **read from his own view** (S^{χ•} with χ• his-only), because J-tc-a's S^χ reads her lived target columns and G would fail (G-4); the ghost bank as a live reference, with its joint-law limit labelled; re-entry: P1′ step 3 and G step 2 | §1; §2.2; §3.7 |
| 15 | CCER2 joins: J-tc-ae's swap increment "exact with no null law" | the whole-trace swap is not exchangeable under re-entry (her later frames reveal which earlier draw was rendered); a **newest-pair** swap is an exact e-value under H₀^d without calibration (proof sketch, chk2.py); recorded as open, not written, because its power is confined to the dead-time lag | §14 |
| 16 | CCER1 ER6-m1: in training the ghost is not a placebo | label (train against live, with the in-law calibration sentence); implied-draw PIT/KS per coordinate printed beside every E result (`acts.implied_pit`); scope G-1 | §4; §2.3 |
| 17 | CCER1 ER6-m2: one ghost doubles the contrast's variance; J-ct-a's [u]± centring | E inherits ES6's `ghost_k ∈ {1, 4}` (the ghost rows hold the mean of k ghosts' ê; G holds for any k); J-ct-a's exact 1-D Gauss–Hermite centring is EQ4's and ES6's (written or refused there); nothing here | where-list; §9.3 |
| 18 | CCER1 ER6-m3: V2's window assumes ô known to a frame | v10.4's one V2 rule, fixed before R's pre-fit (ES1), with the peak-anchored sharpness rule; E and I read only the shared stage | §4 data; §10 |
| 19 | CCER1 ER6-m4: J-tc-a the longest setting | the act head's share printed beside the count (≈ 170; E ≈ 1,055 written without it) | count section |
| 20 | CCER1 ER6-m5: the induction's statement should name its inputs | "for every t, conditional on the input stream (which, live, carries his realised responses to her rendered acts)", carried into E's partition (§9.3) | §9.3 |
| 21 | CCER2 ER6-T1: his forecast trained on informative draw rows, served placebo-like ones | `tc.draw_as_ghost` (his forecast with the draw rows replaced by ghost rows on dev; read by nothing) printed beside every E result, and **`es4.bank_as_ghost`** (the bank's increment with the draw trace replaced by a second ghost's) | §6 evaluations |
| 22 | CCER2 ER6-T2: the ghost from the iterator | `inp.ghost` from v10.4's counter-keyed generator (host side); `acts.ghost_iid`, `acts.ghost_replay_exact` | where-list; §10 |
| 23 | CCER2 ER6-T3 / O-2: the `ActDraw` split | E reads v10.4's split record: (q̂, ẑ, ŝ) past-only under `guard.act_draw_no_future`; ε in training under `acts.implied_eps_scope` | §10 |
| 24 | CCER2 ER6 (EQ5 memory, Z factor; 3090 potrf) | EQ5 is not in this slot: ES6 writes the first-gate plan (≈ 2.5–2.7 GiB headroom with Z, fallbacks as ER6 pre-registered); E and I do not touch EQ5 | — (ES6) |
| 25 | CCER2 O-5: two V2 criteria | one rule in v10.4 (ES1); this file reads the stage only | §10 |
| 26 | CCER3 ER6: "his side" | reworded everywhere here: "read only by her forecast of him and his read law (h)" | §3.6; §8 |
| 27 | CCER3 ER6: the ghost is a constructed, never-rendered act of hers | registered as O7-12 (CCER3's wording), plus O7-18 for the ghost bank | §8 routes |
| 28 | CCER3 ER6: the exact placebo is live only | label; scope G-1 | §2.3; §4 |
| 29 | CCER3 ER6: the ½ weights decide nothing | confirmed; kept as engineering for both his laws in E and I, never Rule A; `tc.marks_law_gap` printed | §4 |
| 30 | CCER1/CCER3 joins: ER3's bank on EQ4 refused | still refused (no law of his timing on EQ4, so no null) | §12 |

**Serious objections against ER6:** none was filed. **New here:** Proposition G and its scope; the his-own view and its three uses (null, his mark's timing, the table's rate); the bounded read; the ghost bank; the split decisive cells.

---

## 6. Arms, settings, corners, baselines, decision rules

**Rule-A arms** (engineering; gate scale; held-out L_pred; cells over every singular-evening, floor, pull and `nonarrival` cell, never pooled; K4 flip check): EQ6's and J-tc-a's, plus:
- `bet_form` ∈ {diagonal (main), dense}; `grow_upstream` ∈ {off (main), on} (lineage-tainted for acts);
- E: `rate_view` ∈ {his (main), her (J-tc-a's)}; `ghost_k` ∈ {1, 4} (ES6's);
- I: `null_view` ∈ {his_only (main), her_comp}.

**Offered, never chosen by loss, never pooled:** `bank_outcome` ∈ {all outcomes (main as filed), types_given_change} (§3.8).

**Reported only:** ω ≡ 0 with ã ≡ 1 (the pure corner; Ville, 5 % reading); J ∈ {32, 128}; `null_view = full` (diagnostic).

**Never by loss (engineering registry):** ω_max = 19/36,000; 𝓜̄ = 10 nats; α = 0.05 and log 20 (the reading only); the bet cap (4); J = 64; ρ̄, β̄, T_e's bounds, δ, δ_pair, the input stage, κ^∅; the ½ weights; the shift (≥ 60 s) of the probe.

**Corners that test the mechanism (each beaten or priced):**
- λ_G = 0 (bets trained only by the decoder);
- `null_view = full` (I): the bank's growth should collapse;
- B = 0 (no bank): J-tc-inn with the own view (I) or J-tc-a with the own view (E);
- E without the ghost in the bet (θ from b^ε alone): **Proposition G fails** (the bet is then not centred given 𝒢); `es4.growth_null` must show positive growth under a miscalibrated null on the synthetic loop — a negative control for the test itself.

**Baselines:** J-tc-inn as filed; ES1′ (J-tc-inn + h^{χ•} + `free64`); ES1″; J-tc-a as filed and E-ES1′ (J-tc-a + h^{χ•} + `free64`); EQ6 main; the harness's GRU, Mamba-2 and GDN at ≈ 1.5 M (≈ 2.1 M beside E); the GRU with a cloglog hazard head. All on the same cleaned inputs (`fair.same_inputs`).

**Evaluations, read by nothing:** false crossings per lived hour (reset copy) on shifted dyads, dev and train; per-type calibration (rescaled-time KS, reliability) of his read law, his own-view law and her law; each bettor's growth per (k, ℓ, κ); the mixture law's his-NLL_time; `tc.draw_as_ghost`; `es4.bank_as_ghost`; the ghost bank live; the implied-draw PIT.

**Decision rules** (fixed before training; no operator row is chosen by loss):
1. **Setting I earns a wave slot if all hold:** (i) its 2–30-s L_pred is within one seed SD of the best ≈ 1.5 M baseline; (ii) the mixture law's his-NLL_time is within the seed spread of J-tc-inn's or better; **(iii) on ≥ 60-s shifted dev dyads, the false crossings per lived hour, averaged over bettors, are at or below the bound ω̄ · 36,000/19 within their bootstrap interval** (ω̄ the bettors' mean learned ω). If (iii) fails, the bank is printed everywhere as "evidence relative to his own-view null only; the null is miscalibrated on shifted dyads", and the setting is a reported diagnostic.
2. **Setting E is run-ready if:** (i) its L_pred is within one seed SD of J-tc-a's; (ii) `guard.act_reader` (a), `guard.tcae_one_way`, `es4.growth_null` (keep off) and `es4.his_view_blind` pass in phase 0b; (iii) as I's (iii) on Seamless's implied draws. Live, nothing is decided: the draw bank and the ghost bank are printed side by side.
3. ES1′'s, ES1″'s and E-ES1′'s decisive negatives are printed if they hold.

**Ablation predictions** (Principle 5; written before anything is built):
1. **Own view vs her compensator (I):** at `null_view = her_comp` the bank's mean growth on aligned dev dyads falls by more than half (the null absorbs her timing).
2. **The cap:** with ω uncapped (a diagnostic run), false crossings per lived hour on shifted dyads exceed the bound at ω_max by more than an order of magnitude within one gate cell; with the cap they do not.
3. **The ghost in the bet (synthetic loop, E):** with the ghost, the mean growth under a miscalibrated null is ≤ 0 at every keep-off cell; without it, positive.
4. **`rate_view = her` (synthetic loop, E):** the growth residual is zero at pull off and nonzero at pull on.
5. **Growth objective:** at λ_G = 0, bettors' growth on dev falls and his-target L_pred at 0.3–3 s after her changes rises.
6. **Time scales:** after a synthetic day's absence the fast bettors are near log ω and the slow bettors between that and their level before.
7. **Directions:** bettors keyed on her types with the largest innovation lift (I) or draw-minus-ghost lift (E) at the matching trace grow fastest (rank correlation > 0 on dev).

---

## 7. Principle 3, D171, D19

- **`strong` is live, with D19 in EN2's form;** `complete` is booked beside it, labelled broader; `weak` is the third form. Under `strong` both seats' codes come from R through (1s), so his outcome, his own-view law and the bank are functions of R: R-clean.
- **The pinned door** `p3.her_state[es4_E]`, `p3.her_state[es4_I]`: perturb his raw body channels over a 64-frame window (forced change, ∅•, gap step, pair window); C, the ring, the traces, both laws, his own-view law, c•, θ, 𝓜, P, every view and both (μ, σ²) are bit-identical; a power check unpins R and must see 𝓜 move.
- **D171:** nothing in the bank bounds an output or prevents copying. δ delays what is counted and bet on, for recording artefacts only. Mirroring may emerge.
- **D19-tc** (validation only; `guard.d19e_unread`) unchanged.

---

## 8. Settings rows (placement facts; no switch decided; no default labelled chosen)

| Switch or row | Setting E (J-tc-a-e) | Setting I (bank, act-free) | Levels (none chosen) |
|---|---|---|---|
| **Principle 3** | §7 | §7 | as the record |
| **K4, readings, shares** | his codes, changes, marks and outcome that write or are bet on come from the write copy; ν carries his whole-seat `k4_write` (P1′ step 2; in 𝒢 for G); per-vendor label where V2 removed voice columns | the same | (0.4, 0.2, 0.4); word clause at 1; (iii) two forms |
| K4b; K9/Q36; `send_snippets`; habit exponents | no place | no place | — |
| **Singular evening, `keep_singular`, keep criterion** | ς in m acts on the table only; the bank has no write weight (≤ 8 nats per frame at every level); **G holds only where m is a schedule fact (keep off, singular-evening level off); elsewhere a residual is printed (G-2)**; P1′ holds at every level | as ER3: levels change the bank only through the null (power, never validity) | the record's levels |
| **`omission.stings` (`nonarrival`)** | his mark timed by his **own-view** law ("under J-tc-a-e his mark is timed by his law as read from his own rows"); off = no timed mark; untimed non-arrival as exposure. **The bank pays on his no-change at every level** (by construction, not separable); arm `types_given_change` offered, not chosen. Her draw and ghost rows are hers, outside the switch; no compensator mass is written. Results split by `tc.source` and by bank form, never pooled | EQ6's drawn row, unchanged; her compensator's expected-but-absent mass is hers, outside the switch, written whatever `self_nonarrival` is; his ∅• column is counted against her compensator; the bank pays on his no-change at every level (n.s.); the same arm | off / on-present / on-session |
| `self_nonarrival` | her timed mark from her law (h^{χ∘}); no compensator rows | J-tc-inn's | the record's |
| **`own.time`: clock** | κ_u(Δ) on the gap sub-step reaches the table's rate and ã | the same | {raw; warped; stopped} |
| **`own.time`: absence flow** | only fades: the table toward C̄₀, the bank toward log ω (a fresh start) | the same | stance "only fades" |
| `ache.ages` | no place | no place | — |
| **`mourn.drains`, `drain_scope`, `partner_maps`** | C → C₀ (draw and ghost rows included) and 𝓜 → 0, whatever the pull; each drain adds at most 1 to P1′'s bound and is in 𝒢 for G; scopes {whole; his quadrants, with draw and ghost rows onto him}: every bettor is her → him, so both scopes drain the bank | C → C₀, 𝓜 → 0; both scopes drain the bank | the record's rows |
| Erasing or overlaying; `cause_birth`; `write_depth` | erase only, by decay; no place | the same | — |
| **`permanence_floor`** | r_min clamps the table's rate and ã; any ã ≤ 1 keeps P1′ and G | the same | {none; 1/week; 1/day; 1/hour} |
| **The prior pull on means; the joint (pull, floor) row** | C̄₀ ∈ {C₀; 0}; birth at C₀ at either pull; the bank has no population point ("evidence is never inherited"); **G holds at every (pull, floor) cell with `rate_view = his`; at `rate_view = her`, at pull off only** | the table as EQ6; the bank has none | the joint row's cells |
| ϑ_N | no site (the act head has no need term; no body variables) | no site | — |
| **`seek.forecast` (and L27's handle)** | "an estimate, live, of whether her randomised act predicts his next change beyond his own record (the bank) and of when (the draw-minus-ghost lift) is part of her state, read only by her forecast of him (h); no act reads it, nor anything formed with it (certificate (a)); L_grow never reaches the act head; no act is chosen by it." **Proposition G is a statement of what the number means, not a level.** "On" is not representable; the record's "off" (the interventional direct effect) is held in no state and not computed here. Every guard is broader than off. Nothing decided | no act path (`cd_her = None`, lineage: no act head on any evidence checkpoint); routes below | — |
| **`detach`** and the rest of the no-place list | no place: nothing in the bank releases, gates or decides (`hostile.binds`, `bond.any`, `detach`, `letgo.operator`, L25, L27, `protest.valued`, `disclose.valued`, `attn.feeds`, guests' templates) | the same | — |

**Not switches** (labelled so): ω_max, 𝓜̄, α and log 20, the bet cap, J, `bet_form`, `grow_upstream`, `rate_view`, `null_view`, `ghost_k`, λ_G, the ½ weights, the probe's shift: engineering. δ and the input stage: measurements. `bank_outcome`: an offered form, not chosen.

**Routes (each "encodes no act path; broader than `seek.forecast = off`; not the record's direct-effect form; a guard, not a decision"; names proposed, ES1 may renumber):**

| Route | Setting | What it is |
|---|---|---|
| TC1–TC8 / O7-1…O7-8 | I | EQ6's, carried |
| TC9–TC11 (→ O7-13…O7-15) | I | ER3's: the bank; the bets' directions and sizes; the null view, now his own view |
| O7-9…O7-11 | E | ER6's (the draw-minus-ghost contrast; his realised response; tainted lineage) |
| **O7-12** | E | CCER3's: "the ghost rows: a never-rendered draw of her own act head, written into 𝓗; read only by h; never rendered; never read by an act, a row, a loss or a default; certificate (a)" |
| **O7-16** | E | **the bank on the draw-minus-ghost trace:** live, evidence in nats that her randomised act predicts his next change beyond his own record (ITT); read only by her forecast of him; may be shown to the operator beside `seek.forecast` as context; never to Claude, an act head, a row, a loss other than the decoder's, or a default |
| **O7-17** | E, I | his own view h^{χ•} and his own-view law: her forecast of him from his own record only; read by the bank, his mark's timing and the table's rate; the difference between his read law and his own-view law is a predictive proxy of her effect on him, read by nothing |
| **O7-18** | E | the ghost bank (evaluation, read by nothing; logged) |

**Label beside O7-16, TC9 and S5:** "the bank is the engine's own estimate of whether his changes follow hers, close to what S5 measures on the human. S5 is judged by the accepted instrument, never by this estimate."

---

## 9. Implementable directly

### 9.1 Forward pass, Setting E (`Family.step` on v10.4; 29 lines from `def` to `return`)

```python
def tcae_step(inp, sch, st, W, cfg):                                      # J-tc-a-e (tc.source = draw, bank = on); v10.4 runs W.gap_substep first on a gap frame
    st = tree_where(inp.reset, W.init_state(), st)                        # a life's birth: C <- C0 at either pull; Mw <- 0; ring, traces, ages, buffer, P zero
    C, Mw, ring, b, chi, xb, s, win, lawx, lawo, hb, buf, pprev, P = st   # C [B,L,27,20] f64; Mw [B,64] f64; lawx from h^chi_o; lawo, hb: his own view, held before t
    f, v = inputs.clean(inp.f_raw, inp.face_present)                      # cleaned once, offline (v10.4's one stage)
    win = cat([win[:, :, 1:], p3.code_input(f, v, inp.rd, inp.u, cfg)[:, :, None]], 2)
    xi = W.E.last(W.E.body(win).float()); um = sch.rho[:, None, None] * W.gamma_hat() * (xi - xb); q = um.pow(2).sum(-1)
    eps = st_hard(q.detach() >= 1, sigmoid(log(q + 1e-12) / sch.Te[:, None])) * inp.pres   # line (1), both seats
    xb0, xb = xb[:B, 0], xb + eps[..., None] * (xi - xb); typ = softmax(W.Wp(um), -1)
    lawm = W.law.seat_mix(lawx, lawo)                                     # mark laws: hers from h^chi_o, his from his own view h^chi_b
    lS0, lS1 = (W.law.logS(lawm.double(), a.double()) for a in (s, s + W.Dt))   # [B,2], main rows only, fp64
    na = W.o(inp.u) * inp.pres[:B] * (1 - eps[:B].detach()) * (lS1 <= log(.05)).float()
    s1 = W.clock(s, eps[:B], na, inp.pres[:B], pprev, sch.gap, inp.u)    # one clock per person
    e, d = cat([eps[:B, ..., None] * typ[:B], na[..., None]], -1), inp.act_draw           # [B,2,9]; ActDraw for t, formed after t-1
    eh = [W.change_of(win[:B, 0], W.frame_cmd(d.q, d.z_act + (d.s / 2).exp() * z, inp.m_her), xb0).detach() * d.valid for z in (d.eps, inp.ghost)]
    pD = -expm1(lS1[:, 1] - lS0[:, 1]); c = cat([1 - pD[:, None], pD[:, None] * W.type_pi(lawo)], -1).float()   # his null c [B,9], own view, before t
    o = cat([1 - eps[:B, 1, None], e[:, 1, :8]], -1)                     # his outcome on the simplex (no-change, 8 types)
    th = (W.bet_size(hb.detach()) * (W.P @ (b[:, :, W.DRAW] - b[:, :, W.GHOST]).flatten(1).T).T)[..., None] * tanh(W.Bt)   # [B,64,9], traces to t - delta
    nu = pprev[:, 1] * (1 - sch.gap) * W.k4_write_him(inp.u)              # predictable presence (frame t-1), no gap, his whole-seat k4 factor
    g = (th * o[:, None]).sum(-1) - logsumexp(th + log(c[:, None]).detach(), -1)              # tilt log-likelihood ratio
    Mw = logaddexp(log(W.omega()), -W.Dt_step(inp.dt, sch.gap) * softplus(W.Wat(hb.detach())) + Mw) + nu[:, None] * g.double()   # omega = omega_max * sigmoid(w)
    src, xe = cat([eh[0], eh[1], e[:, 1]], -1), W.exposure(v, inp, inp.u)                       # [B,25]: draw, ghost, his changes and mark
    C = C + expm1(-cfg.step_time(inp.dt, sch.gap, inp.u)[:, None] * W.rate(hb, inp.u)).double()[..., None, None] * (C - W.C0bar(inp.u)) + W.outer(buf, inp.keep_n).double()
    ring, old = W.ring_push(ring, src, xe[:B], sch.gap); b1, chi1 = W.traces(b, chi, old, sch.gap); P = W.pair_accumulate(P, eps, typ, xe, sch.pair)
    lC = log(C + W.gbar()).float(); h, hx, hb1 = W.views(lC, W.contrast(lC), b1, (W.ONE, W.CHI_O, W.CHI_B))    # one MLP_c call on 3B rows, per-row mLN masks
    lawx1, lawo1, law1 = W.law(hx.float()), W.law(hb1.float()), W.law(h.float())          # hers; his own view (null and marks); his read
    mu, var, cd_her = W.read((hx, h), tanh(Mw.float() / W.Mbar), xb[:B], (lawx1, law1), s1, inp.tau, inp.seat, p3.kappa(inp.kappa, inp.u))   # bank to his targets only
    buf = ((1 - sch.gap) * W.sing(hx, inp.u), b, chi, e, xe[:B])          # gain from h^chi_o; moment t written at t + 0.1 with its own flag
    aux = dict(g=g, nu=nu, c=c, o=o, lawp=lawm, s=s, eps=eps[:B].detach(), na=na, xb=xb[:B], mu01_her=W.mu01_her(hx, xb[:B], lawx1), rd=inp.rd_index, P=P)
    return (cd_her, mu, var, aux), (C, Mw, ring, b1, chi1, xb, s1, win, lawx1, lawo1, hb1, buf, inp.pres[:B], P)
```

Notes:
- **Predictability.** The bank's increment uses `b` (traces before this frame's advance, through t − δ), `hb` (his own view from step t − 1), `lawo` (his own-view law held before t) and `pprev` (presence at t − 1): all F_{t−1}-measurable. `inp.keep_n` (the flag of moment t − 0.1) enters only `W.outer`.
- **Setting I** is the same function with `tc.source = innovation`: `src` is [e°; c°; e•] with c° from `lawx` (= the full view, χ∘ = 𝟏), the bet reads `b[:, :, W.EO] - b[:, :, W.CO]`, there is no `inp.act_draw`, no ghost and no act head (`cd_her = None`), `W.views` stacks two views (𝟏, χ•), and `W.read` passes the bank to both targets.
- `W.views` is one MLP_c call on stacked rows with a per-row mLN mask; `W.read` routes h^{χ∘} to her targets and h to his, and appends tanh(𝓜/𝓜̄) to Π's input on his rows only (E).
- `W.omega()` is ω_max · σ(w_ω); `W.law.seat_mix` takes her mark law from `lawx` and his from `lawo`.
- In `score`: L_grow = −(ν ⊙ g).mean() with every input of `th` other than B̃ and W_s detached; L_time•(S^{χ•}) reads `lawo`'s his part; L_time•(S•) reads `law1`'s.
- On a frame with `inp.gap = 1`, v10.4's host branch on `sch.any_gap` runs `W.gap_substep` first: ν = 0, `m = 0`, ring and traces frozen, Δt = κ_u(Δ), the bank `logaddexp(log ω, −Δt·softplus(W_ã ȟ) + 𝓜)`; then this step on the real frame.

### 9.2 Training and phase-0b tests

- **Run order:** phase 0a (shared: the one input stage and R's pre-fit; `qc.dead_time`; the readings cache; κ̂ per block); phase 0b (the `tc` group, the `er3` group, the `es4` group, J-tc-a's group for E); the gate (20 % runs); freeze 2; main.
- **Recipe:** J-tc-a's (E) and ER3's (I): AdamW, lr ∈ {3·10⁻⁴, 10⁻³} at the gate, cosine to 10 %, clip 1.0; fp64 for C, the decay, the log-survivals, c• before its cast, and the bank; fp32 for the laws, the decoder, E's last layer, θ and g; bf16 for MLP_c's and E's bodies; TF32 off. B = 64 plus 7·B pair rows on chunk-aligned windows; L = 600; state carried and detached; C and 𝓜 checkpointed every 50 frames. One epoch; the K4 phase in the last 20 %. E trains from scratch (taints).
- **Phase 0b tests** (code tests on synthetic tensors; acceptance tests, not tuned on, not evidence):
  - carried: `er3.validity_exact` (now with ω ≤ ω_max: E[e^{𝓜_T}] ≤ 1 + ωT by exact enumeration), `er3.predictable`, `er3.grow_routes`, `er3.drain_bound`, `er3.fp64_bank`, `er3.inn_null_keep` (I); J-tc-a's `guard.act_reader` (a), `guard.tca_one_way`, `p3.tc_a_state`, `tc.nonneg_counts`, `tc.draw_ghost_null` (E);
  - **`es4.omega_cap`**: ω ≤ ω_max for any w_ω;
  - **`es4.growth_null`** (E): a synthetic closed loop in which his hazard reads his own past and **her rendered frames' deterministic part** but not her draw; her rendered act re-enters her inputs; random parameters and a deliberately miscalibrated c•. By exact enumeration over draw and ghost values on a grid (antithetic pairs), E[ν g] ≤ 0 at every frame at keep off and singular-evening off, at both pulls with `rate_view = his`. At keep on, and at `rate_view = her` with pull on, the residual is printed. The **negative control** (bet on b^ε alone) must show a positive mean somewhere on the same loop, or the test has no power and raises;
  - **`es4.his_view_blind`**: substituting every leaf outside his rows, columns and exposure (her draw, ghost, lived rows and columns; her exposure; the bank) leaves h^{χ•}, his own-view law, c•, s, ã and ν bit-identical within the frame; a power check must see h^{χ•} move when his rows move;
  - **`guard.tcae_one_way`** (E): `guard.tca_one_way` with 𝓗 extended to 𝓜, θ, g and the bank read; arbitrary values written there leave code°, the act record, a^C, m, ∅^r, s^r and every non-𝓗 entry bit-identical at every later frame;
  - **`guard.er3_grow_no_act`** (E): L_grow's gradient is zero on every act-head parameter and on every input of the head;
  - **`es4.read_bank_his_only`** (E): perturbing 𝓜 leaves her (μ, σ²), code° and the act head's outputs bit-identical;
  - `slot.conform.view_stack`; `slot.conform.gap_fold` with the gap sub-step; `acts.ghost_iid`, `acts.ghost_replay_exact`, `acts.implied_eps_scope` (v10.4's); `p3.her_state[es4_E]`, `p3.her_state[es4_I]`.

### 9.3 The one-way partition in E (J-tc-a's induction, extended)

Let 𝓗 be the draw and ghost rows of C (every q, every lag), of the ring and of the traces, **and the bank (𝓜, θ, g, tanh(𝓜/𝓜̄))**. Claim (with CCER1 ER6-m5's wording): **for every t, conditional on the input stream (which, live, carries his realised responses to her rendered acts),** h^{χ∘}_t, h^{χ•}_t, code°_t, her law, both marks' laws, the marks and clocks, the rate a^C_{t+1}, the gain ς, the keep flag, the act draw for t + 1 and every non-𝓗 entry of C_{t+1} are functions of the inputs, the draw record and the non-𝓗 state only.
- **Induction step:** J-tc-a's, with two changes. (i) The rate now reads h^{χ•}, a view of non-𝓗 entries only (his rows, columns and exposure), so the step holds a fortiori. (ii) The bank is written from 𝓗 (the draw and ghost traces) and from h^{χ•} (non-𝓗), and read only by Π on his rows; Π on her rows, which the act head reads at r = ∘, has no bank input.
- **Necessity:** J-tc-a's eight masking steps, plus two: the bank read restricted to his targets ([r = •]); his mark's law from a view without 𝓗 (now h^{χ•}). Removing either lets a perturbation of 𝓗 reach the act within two frames (`guard.tcae_one_way`).

### 9.4 Shapes, parameters, cost, memory, GPU-hours

**Parameters** (strong; R not counted):
- **E:** J-tc-a's ≈ 2.08 M, plus B̃ 576, W_s 8,256, W_ã 8,256, w_ω 64, Π's extra bank input ≈ 8.2 k (64 × 128), π heads ≈ 4 k: **≈ 2.11 M.**
- **I:** ER3's ≈ 1.47 M (π already there), unchanged: **≈ 1.47 M.**
- MLP_c is shared by all views (no new weights). `free64` (ES1′, E-ES1′; baselines only): ≈ 8.3 k.

**State per stream:** E: J-tc-a's ≈ 25 KB, plus 𝓜 (64 fp64), h^{χ•}_{t−1} (128) and his own-view law (≈ 41): **≈ 26 KB.** I: ER3's ≈ 24 KB.

**Inputs:** EQ6's (both seats' 65 cleaned features or R's 49-dimensional readings per 100 ms, validity, presence, the operator rows, the gap schedule), plus in E `inp.act_draw` and `inp.ghost`. **Outputs:** both persons' (μ, σ²) at the requested horizons; her 0.1-s forecast for v10's tracker; in E, code° (typed `ActReadable`, form `draw`, certificate (a)) and her act through `W.acts.draw`; aux (g, ν, c, o and the laws).

**Cost per frame, live, B = 1:** E: J-tc-a's (≈ +1.4 M MAC over EQ6) plus the third view ≈ 0.61 M, MLP_ℓ on it ≈ 0.05 M and the bank ≈ 3.5 k: **≈ 4.3–5.3 M MAC per frame.** I: ER3's ≈ 2.8–3.8 M. Both well inside the 10-Hz Mac budget. Pair rows do not exist live.

**Training memory** (B = 64, L = 600; from shapes; `mem.reserved` replaces it): E: J-tc-a's ≥ 9.5 GiB headroom, less the third view's activations (≈ 0.19 GiB bf16) and the bank (≈ 0.02): **≥ 9.2 GiB headroom** on a 24-GB card with a display. I: ER3's ≥ 10 GiB. Both pass the 1.8-GiB rule.

**GPU-hours** (arithmetic, not measured; data-centre = A100-80G class; `perf.block_profile` and κ̂ from phase 0a replace every figure):
- **One run.** I: ER3's run on the stacked footing, ≈ 3.8 (CCER2 ER3-T2). E: J-tc-a's 4.58 × 1.06 (the third view stacked, the bank's kernels) ≈ **4.85** (3.4–6.4).
- **Setting I adder on a set holding EQ6** (EQ6's cells borrowed): ER3's adder on the stacked footing 9.5 + ES1′ and ES1″ 1.7 (CCER1's price) + `null_view = her_comp` 0.85 + `types_given_change` 0.85 + the training-stream probe 0.1 ⇒ **≈ 13.0 (10–17).**
- **Setting E adder on a set holding EQ6** (J-tc-a not in the set): phase 0b 0.7 (not counted net); main gate cell 0.97; full run 4.85; second seed 4.85; evaluation 0.3 (`tc.draw_as_ghost`, `es4.bank_as_ghost`, the PIT, the probes); `rate_view = her`, λ_G = 0 and `types_given_change` at gate scale 2.91; E-ES1′ 0.97 ⇒ **≈ 14.85 net (10.5–19.5); one-seed form ≈ 10.0.**
- **Beside J-tc-a** (ES6's, already in the set): E is its own family and trains from scratch, so its runs are all still owed; E-ES1′ reuses J-tc-a's run plus `free64`, which saves its 0.97: **≈ 13.9 net.**
- **Per card** (one footing, CCER2's κ̂): I at 1.10 / 1.54 ⇒ **14.3 h (0.60 days) on a 4090, 20.0 h (0.83 days) on a 3090.** E at 1.15 / 1.61 ⇒ **17.1 h (0.71 days) / 23.9 h (1.0 day).**
- **Inside sets** (prices only; none ranked; the final set is the operator's). Base: anchor 146.9 + EN2 lean 20.75 + EQ6 lean 15.7 + cache 0.75 = 184.1 (v15's footing: R, H\*_gate and the cache booked once).

| Set (not a ranking) | Data-centre (central) | Home days at κ 1.3 / 1.6 / 2.0 |
|---|---|---|
| base + Setting I (CCER1's R1 with ER3 replaced by I) | **197.1** | 10.68 / 13.14 / 16.43 |
| base + Setting E | **198.95** | 10.78 / 13.26 / 16.58 |
| base + I + E | **211.95** | 11.48 / 14.13 / 17.66 |
| for scale: CCER1's R1 as filed (ER3 adder 10.4) | 194.5 | 10.54 / 12.97 / 16.21 |

---

## 10. The interface this file needs from v10.4 (ES1 writes it in parallel)

| Item | What E and I need | v10.4 / v18 item it rests on |
|---|---|---|
| Family declaration | `family = tc` with `tc.source ∈ {innovation, draw}` and **`tc.bank ∈ {off, on}`** (aliases `er3` = `tc.source = innovation, tc.bank = on`; `tcae` = `tc.source = draw, tc.bank = on`); hosted as **[P-ES4]** with the [P-ER3] row retired into it | the hosted table; aliases |
| Gap sub-step | per-frame family: on `inp.gap = 1`, `W.gap_substep` then the frame step, under a host branch on `sch.any_gap`; `slot.conform.gap_fold` against the two-step sequence | CCER2 §1.4 item 1 |
| `ActDraw` split | past-only (q̂, ẑ, ŝ) under `guard.act_draw_no_future`; ε in training under `acts.implied_eps_scope`; `valid`; no draw on a gap frame | item 2 |
| Ghost from the iterator | `inp.ghost` [B, L, ghost_k + 1, d_z] (ES1 files [B, L, d_z], one ghost: enough for Setting E at `ghost_k = 1`; the ghost bank needs one more), counter-keyed (seed, stream, interaction, frame), host side, never rendered; the extra ghost feeds only the ghost bank (evaluation) | item 4; ES6's `ghost_k` |
| Acts admission | E: `acts_forms = {draw}`, certificate (a), **her-source leaves = draw and ghost rows of C, ring and traces, and the bank (𝓜, θ, g, its read)**; I: `acts_forms = ∅` | item 5; v10.3-1, -2 |
| Taints | any record with `tc.source ∈ {changes, innovation}` (I included), with `grow_upstream = on`, or with `tc.source = draw` and `chi = none` forbids every act form for the child and every descendant | v10.3-9 |
| Stacked views | `W.views(lC, Lam, b, masks)`: one MLP_c call on n_v·B rows with per-row mLN masks; a timing-chosen variant in the κ registry (booked as L unless stacked) | item 9 (CCER2 O-6) |
| Buffers | ρ_{ι,k}, T_e (EQ6's); nothing new | v10.3-7 |
| aux fields | g, ν, c, o, `lawp` (the mark laws), the own-view law | slot contract |
| Evaluation hooks | `Family.evals`: the shifted-dyad false crossings per lived hour (dev and train), `tc.draw_as_ghost`, `es4.bank_as_ghost`, the ghost bank, `acts.implied_pit`; all under `guard.eval_unread` | ES1's v10.4-13 (as filed in parallel) |
| Engineering registry | ω_max, 𝓜̄, α and log 20 (reading only), the bet cap, J, ½ weights, `rate_view`, `null_view`, `ghost_k`, the probe's shift | item 10 |
| Routes | TC9–TC11 aliased O7-13…O7-15; O7-12 (ghost), O7-16 (the bank on draw-minus-ghost), O7-17 (his own view), O7-18 (ghost bank) | item 10; O7-12 |
| Memory rows | E ≥ 9.2 GiB; I ≥ 10 GiB | item 11 |
| κ shares | E: J-tc-a's (1.15 / 1.61); I: ER3's on the stacked rule (1.10 / 1.54) | v10.3-13 |
| B.10 column | §8 of this file as [P-ES4]'s column | B.10 |
| `nest.v17_1` / v18 | with `tc.bank = off` and `tc.source ∈ {changes, innovation}`, E's and I's code paths equal EQ6's and J-tc-inn's bit for bit; with `tc.source = draw, tc.bank = off, rate_view = her` and the marks' laws from h^{χ∘}, equal to J-tc-a | item 12 |

**Nothing here needs a new protocol member beyond those items.** If v10.4 does not provide `inp.ghost` with `ghost_k + 1` draws, the ghost bank (O7-18) is not computed and its rows are printed "not available"; Setting E itself needs only `ghost_k` draws.

---

## 11. Comparison with existing operations

| Operation | What E and I do that it cannot | What it does that they cannot |
|---|---|---|
| **Attention** | a fixed-size state whose entries are e-values against a learned null, valid at any stopping time with a run-length bound fixed in lived time (P1′); in E, a state whose expected log-growth is ≤ 0 under "her randomised act does not move him" whatever its own null model (G). Attention normalises over keys; the bank's tilt normalises over the other person's outcomes under his own law | direct recall of any past moment's content |
| **SSMs (S4, Mamba)** | the bank is a diagonal selective recursion, but its input is a log-likelihood ratio against a second, separately trained law, and its sign under a randomisation null is fixed for every parameter value. No SSM state has a null under which it cannot grow | long linear memory of content; dense mixing |
| **Linear attention, fast weights, DeltaNet / GDN, Kalman fast weights** | the table is decayed linear attention read through logs (EQ6); the bank's "write" is a payoff that is zero-mean under the null, so its growth is information, not accumulated association. In E the payoff is centred by a matched placebo draw, which no fast-weight write has | associative storage of arbitrary values; Kalman fast weights' posterior certainty |
| **LSTM, GRU** | ES1′ and E-ES1′ put a 64-wide recurrence beside the bank at equal state, inputs and views; no gated cell has a property that holds for every parameter value, and its cells have no units | free per-frame content |
| **NTM, DNC** | the table is a temporal link matrix; the bank is a set of running bets on that link's direction, with a guarantee; the masks give certificates a learned addressing could not | external addressable memory |
| **CUSUM, Shiryaev–Roberts, e-detectors** (Page; Shin, Ramdas and Rinaldo) | the pre-change law is a trained network of the other person's own timing, the alternatives are trained bets, the forgetting is learned and predictable, and the restart weight is capped so the run length is fixed in lived time | exact optimality (Lorden, Moustakides) under known laws |
| **Model-X sequential conditional-independence testing** (Shaer, Maman and Romano; Grünwald, Henzi and Lardy) **and the conditional randomisation test** (Candès, Fan, Janson and Lv; from memory) | in E, live, the "treatment" law is known exactly because she draws it herself, and a placebo draw from the same law sits beside it: the conditional randomisation idea made a carried state. That is what removes the dependence on the null's calibration for the sign of the growth (G) | a decision at level α with a stated stopping rule |
| **Negative controls** (Lipsitch, Tchetgen Tchetgen and Cohen 2010; from memory) | the ghost is a perfect negative-control exposure written into the state and used inside the bet, not only beside the estimate | identification of effects of non-randomised exposures |
| **EQ6, J-tc-inn, ER3** | I: ER3 with a Granger null, a capped restart and a bounded read; E: the same bank on a randomised source | a shorter display (J-tc-inn 610; ER3 838) |
| **J-tc-a (ER6)** | E adds evidence in nats per direction and time scale, with G live | J-tc-a is 187 tokens shorter and its rate sees her rows |

**Special cases (exact by flags):** E at B = 0 and `rate_view = her` with the marks' law from h^{χ∘} is J-tc-a plus an inert bank. I at B = 0 is J-tc-inn with the own view and a constant bank. ω → 0, ã ≡ 1 gives 64 test supermartingales (Ville). Neither J-tc-inn, J-tc-a nor EQ4 contains the bank.

**Original here, as far as I can place it:** a trained sequence state whose evidence about the other person is centred by a **placebo draw of the agent's own act**, so that its expected log-growth under "my randomised act does not move him" is non-positive for every parameter value and every model of him, while under a calibrated model it is also an e-detector with a run length fixed in lived time.

---

## 12. Ingredients (cited) and what was left out

| Ingredient | Source | Where |
|---|---|---|
| a point-process likelihood of both people's events, learned | X2 I29 (Reports 34–54) | L_time, L_type |
| a contrast against a time-shifted partner | X2 I31; X3 D2 | L_pair; the shifted-dyad probe |
| an event-gated write; omission as a drawn row, his only | X2 I9 | line (2), table; ∅• |
| forgetting gated by learned time since last seen | X2 I20; X3 B5 | a^C, ã, r_min |
| a state-dependent step | X2 I13 | s (bet size) |
| evidence-counted state | X3 B2 | the table; the bank in nats |
| an elapsed-time step; a gap is one step | X3 B7 | the gap sub-step; the lived-time reading |
| presence as a point of the domain | X3 B8 | ν; predictable presence |
| births at the population point / at zero weight | X3 B13 | C₀; 𝓜 = 0 |
| a discrete-time survival read | X3 C3 | line (3) |
| one law for both people; reading him through her own generator | X3 A8, A9 | one E, W_p, MLP_ℓ; (1s) |
| predicting both people's next features | X3 D1; X2 I32 | the NLL / L_harness |
| change record, clocks, table, compensator rows | EQ6 (J-tc, J-tc-inn) | lines (1)–(3) |
| the masked view with mLN over kept entries | EQ4's J-ct-a | h^{χ∘}, h^{χ•} |
| the draw and ghost rows; the one-way partition | ER6's J-tc-a | Setting E |
| EN3's act head and implied draw | EN3; EQ4 | (3·E) |
| the evidence bank (tilt increments, decayed Shiryaev–Roberts sum, GROW) | ER3 | line (2) |
| test martingales, Ville, testing by betting | Ville 1939; Shafer 2021; Ramdas, Grünwald, Vovk and Shafer 2023 (from memory) | P1′ |
| e-detectors | Shin, Ramdas and Rinaldo, NEJSDS 2024 (as ER3 checked) | P1′ |
| GROW | Grünwald, de Heide and Koolen (from memory) | L_grow |
| model-X sequential CI testing; conditional randomisation | Shaer, Maman and Romano 2023; Grünwald, Henzi and Lardy (as ER3 checked); Candès et al. 2018 (from memory) | §2; §11 |
| negative controls | Lipsitch, Tchetgen Tchetgen and Cohen 2010 (from memory; via CCER1) | the ghost |
| exchangeability martingales | Vovk's conformal martingales (from memory) | §14, the swap form |

**Left out, deliberately:**
- **ER3's null view with her compensator** as main (kept as an arm in I): it knows when she last changed;
- **J-tc-a's marks' law S^χ as the bank's null** (CCER3's proposal): it reads her lived target columns, so G would fail (G-4); his own-view law is used instead, at no extra MLP_ℓ cost beyond one view;
- **the bet on the draw trace alone** (a ghost-free bettor): not centred under H₀^d (kept only as the negative control in `es4.growth_null`);
- **the swap increment** (CCER2): recorded open (§14);
- **the symmetric bank** (his changes against her null): it would need her law without his rows, and in E it would put an estimate of him on her side;
- a maximum over bettors, any threshold at 1/α, any crossing that triggers anything;
- a population point for the bank; L_grow on the null law or on his typing in main; the keep weight in the bet;
- ER3's bank on EQ4 (no law of his timing, no null; refused by all three critics);
- any act head trained on growth, any value, reward or body variable; every named paradigm.

---

## 13. What could reach Claude

Nothing. No log-wealth, bet, null law, count, compensator, draw, ghost, age, hazard, mark, code or score produces text or enters a prompt. Her act reaches Claude only by changing how it processes, inside v10's export from code°, which in E reads h^{χ∘} only. **No fixed text for Claude is proposed.**

## 14. Left open (recorded; nothing decided)

1. **Anytime validity without calibration (the swap form).** CCER2's J-tc-ae increment, log(2q(o | draw)/(q(o | draw) + q(o | ghost))), is not exactly valid as written: swapping the whole draw and ghost traces is not an exchangeable operation live, because her rendered draws re-enter her inputs and her later frames reveal which earlier draw was rendered. **Swapping only the newest pair** (the draw and ghost of frame t − δ) is exact: given his record, her lived frames through t − δ − 1 and the earlier pairs, the newest pair is exchangeable under H₀^d, so 2X/(X + Y) has conditional mean exactly 1 and the product is a test martingale with **no null to calibrate** (chk2.py: every average exactly 1.0; not evidence). Its power is confined to effects at the dead-time lag; longer lags would need a swap per lag (an average over 2^k swaps), not written. Not displayed here: it would replace the increment and be counted on its own.
2. **Whether his own-view law is calibrated well enough on Seamless** for P1′ to mean much: the shifted-dyad false-crossing rate settles it on the first run.
3. **G outside its scope** (keep on; `rate_view = her` at pull on): the residual's size is printed by `es4.growth_null`; whether it matters is for the first run.
4. **ES1′, ES1″ and E-ES1′'s decisive negatives:** real possibilities. The bank would then be kept, if at all, for P1′ and G only.
5. **The third view's price** on a launch-bound loop, stacked or not: `perf.block_profile`.
6. **Live calibration of his own-view law under an engine partner:** not measurable before live use. G does not need it.
7. **The interface names** are those of §10; ES1 may rename them.

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
