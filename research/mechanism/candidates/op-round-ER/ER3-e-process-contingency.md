# ER3: an e-process of contingency (sequential testing as her state)

Designer ER3, round ER, 2026-12-22. Slot: row ER3 of op-round-ER/00-brief.md. **New field: sequential testing (test martingales, e-processes, e-detectors; anytime-valid inference).** The nearest earlier line, and the one this file is measured against, is **EQ6's J-tc-inn** (op-round-EQ/EQ6-timed-contingency-final.md, setting `tc.source = innovation`). EQ4 (contingency, frozen) is the second line it is compared with.

## Count and length, first

- **Three equations, three display lines, three assignments.** Line (1) is **EQ6's line (1), byte-identical**. Line (2·e) assigns one tuple: the contingency table and the evidence bank. Line (3·e) is EQ6's line (3) with the law of each seat read from its own view of the table and the decoder reading the bank. Under `strong` and `complete`, EQ6's block (1s) applies unchanged.
- **Counting convention.** CCEB1's as kept through CCEN1, with R-N1 applied once and CCEO1's rulings R-O1 to R-O6, counted with CCEH1's script (EQ6's copy, unchanged, in /tmp/claude-0/ER3/len.py) over the display blocks of this file. R is given on both footings. The written-out mask in line (3·e) is displayed, not put in the where-list (a compact `|_{1,χ}` form would be 18 tokens shorter; it is not used).
- **Length:**

| Setting | (1) | (2) | (3) | Weak | Strong, R symbolic | Strong, R written | R-O4 footing |
|---|---|---|---|---|---|---|---|
| **ER3 main** | 177 | 353 | 308 | **838** | **858** | **941** | 797 / 817 / 900 |
| J-tc-inn (EQ6, the nearest earlier line) | 177 | 203 | 230 | 610 | 630 | 713 | 569 / 589 / 672 |
| EQ6 main (J-tc) | 177 | 153 | 230 | 560 | 580 | 663 | 519 / 539 / 622 |

- **Longer than the nearest earlier line: +228 tokens against J-tc-inn (+37.4 % weak; +36.2 % strong with R symbolic; +32.0 % with R written)**, and +278 against EQ6 main. Where the 228 tokens go:
  - line (2·e), +150: the bank's recursion (the decayed Shiryaev–Roberts sum in log form and the exponential-tilt increment), the bet θ_t built from the difference of two trace blocks that J-tc-inn already holds, his outcome o• on the simplex and the null compensator c• (written once for both seats), and the three predictable read-outs (a, ã, s) from the null view;
  - line (3·e), +78: the two views of one MLP_c (full and masked, with the mask written out), the per-seat law assignment (his law from the masked view: the null), and the bank as a decoder input.
- Nothing is hidden: every function outside the three lines is a stated primitive (softmax, softplus, σ, log-sum-exp, masked LayerNorm, MLPs with stated widths, a linear recurrence F_α, a ring buffer) or a parameter-only term in the where-list.

---

## The three equations

$$
\textbf{(1) change}\qquad \big(\varepsilon^r_t,\ \bar\xi^r_t,\ s^r_t\big)=\Big(\mathrm{pres}^r_t\,\mathbb 1\big[\|u^r_t\|^2\ge1\big],\ \bar\xi^r_{t-1}+\varepsilon^r_t\,(\xi^r_t-\bar\xi^r_{t-1}),\ (1-g_t)(1-\pi^r_t)(1-\varepsilon^r_t)(1-\varnothing^r_t)\,(s^r_{t-1}+\Delta)\Big),\quad u^r_t=\gamma\odot\big(\xi^r_t-\bar\xi^r_{t-1}\big),\quad \xi^r_t=E\big(x^r_{t-7\ldots t}\big),\quad \varnothing^r_t=o^r\,\mathrm{pres}^r_t\,(1-\varepsilon^r_t)\,\mathbb 1\big[S^r_{t-1}(s^r_{t-1}+\Delta)\le\kappa^{\varnothing}\big]
$$

$$
\textbf{(2·e) contingency and evidence}\qquad \big(C_{t,\ell},\ \mathcal M_t\big)=\Big(\bar C_{0,\ell}+a_{t,\ell}\,(C_{t-1,\ell}-\bar C_{0,\ell})+m_{t-1}\begin{bmatrix}b_{t-1,\ell}\\ \chi_{t-1,\ell}\end{bmatrix}\begin{bmatrix}e_{t-1}\\ x_{t-1}\end{bmatrix}^{\top},\ \ \log\!\big(\omega+\tilde a_t\,e^{\mathcal M_{t-1}}\big)+\nu^{\bullet}_t\big(\theta_t\,o^{\bullet}_t-\log\textstyle\sum_j\mathrm{sg}(c^{\bullet}_{t,j})\,e^{\theta_{t,\cdot j}}\big)\Big),\quad \theta_t=\mathrm{diag}\big(s_t\odot P\,\mathrm{vec}(b^{e^\circ}_t-b^{c^\circ}_t)\big)\,B,\quad o^{\bullet}_t=\big[1-\varepsilon^{\bullet}_t;\ \varepsilon^{\bullet}_t\,\mathrm{softmax}(W_pu^{\bullet}_t)\big],\quad c^{r}_t=\big[1-p^{r}_{t-1}(\Delta);\ p^{r}_{t-1}(\Delta)\,\pi^{r}_{t-1}\big],\quad b_{t,\ell}=F_{\alpha_\ell}\big([\,e^{\circ};\ c^{\circ}_{1:K};\ e^{\bullet}\,]_{t-\delta}\big),\quad \big(a_t,\tilde a_t,s_t\big)=\big(e^{-\Delta t_t\,\mathrm{softplus}(W_rh^{\chi}_{t-1})},\ e^{-\Delta t_t\,\mathrm{softplus}(W_{\tilde a}h^{\chi}_{t-1})},\ 4\,\sigma(W_sh^{\chi}_{t-1})\big)
$$

$$
\textbf{(3·e) law, null and read}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=\Big(L^r\big[\bar\xi^r_t+p^r_t(\tau)\,\hat m^r_t\big],\ B^r(\tau)\Big)\oplus D_\theta\Big(\mathrm{VIB}\big(\Pi[\,h_t;\ \mathcal M_t;\ \bar\xi_t;\ \log S^r_t(s^r_t);\ \log S^r_t(s^r_t+\tau);\ \mathbf 1_r\,]\big),\ \kappa_t,\ \varphi(\tau)\Big),\quad p^r_t(\tau)=1-\frac{S^r_t(s^r_t+\tau)}{S^r_t(s^r_t)},\quad S^r_t(s)=e^{-\beta^r_t s}\textstyle\sum_k w^r_{t,k}\,\bar\Phi\Big(\frac{\log s-m^r_{t,k}}{\varsigma^r_{t,k}}\Big),\quad \big(\beta,w,m,\varsigma,\pi\big)^r_t=\mathrm{MLP}_\ell\big(h^{r}_t\big),\ h^{\circ}_t=h^{\mathbf 1}_t,\ h^{\bullet}_t=h^{\chi}_t,\quad h^{\chi'}_t=\mathrm{MLP}_c\Big(\mathrm{mLN}_{\chi'}\big(\big[\chi'\odot\log(C_{t,\ell}+\bar\gamma);\ \Lambda_{t,\ell}^{\top}(\chi'^{s}\odot b_{t+1,\ell})\big]_{\ell}\big)\Big),\ \chi'\in\{\mathbf 1,\chi\},\quad \Lambda_{t,\ell}=\textstyle\sum_{q}\omega_{\ell,q}\log\big(C^{q}_{t,\ell}+\bar\gamma^{q}\big)
$$

**Order at each step** (EQ6's order, with the bank added):
1. line (1) on both seats;
2. line (2·e): the bank's increment at frame t, read from the state held before frame t (h^χ_{t−1}, the traces b_t through frame t − δ, the law held before the frame); then the table's decay and the write of moment t − 0.1 with that moment's own keep flag;
3. the dead-time ring takes frame t's source vector and exposure, and the traces advance;
4. line (3·e): both views of the table, the two laws, the decoder.

A gap is one absence step: g_t = 1, no write (m = 0), ν• = 0 (no bet), Δt_t = κ_u(Δ); the ring and traces are frozen.

### Where-list (EQ6's where-list holds verbatim for line (1), the table, the traces, the dead time, ρ, T_e, the fp64 score and the decoder; changes marked ▲)

**Line (2·e): the table** (identical in size and content to J-tc-inn's)
- Source rows [e°; c°_{1:K}; e•] ∈ [0,1]^{9+8+9}: her typed changes and her mark, her compensator (her change hazard times her type law, c°_t = sg(p°_{t−1}(Δ)π°_{t−1}), as EQ6's (2·inn)), his typed changes and his mark. Targets e ∈ [0,1]^{18}, exposure x ∈ [0,1]². C_{t,ℓ} ∈ ℝ^{28×20}: **560 per lag, 2,240 fp64 per stream, J-tc-inn's table exactly.** δ = `qc.dead_time`; m_{t−1} = ς · n · (1 − g) with the buffered keep flag; C̄₀ the relaxation target (C₀ at pull on, 0 at pull off); a life is born at C₀ at either pull.
- ▲ **The table's decay a_t now reads the null view h^χ_{t−1}** (EQ6 read h). This keeps the table's forgetting free of her actual-change rows; it changes nothing about the table's size.

**Line (2·e): the evidence bank** ▲ (all new)
- **𝓜_t ∈ ℝ^J, J = 64, fp64:** her log-wealths. Bettor i = (k, ℓ, κ) bets on his next outcome after an unexpected change of her type k (k = 1…8), seen through trace constant ℓ (4 constants), with forgetting scale κ ∈ {1, 2} (its own ã, initialised at a half-life of 2 min and of 3 days).
- **His outcome** o•_t ∈ Δ^{K} (K + 1 = 9 cells: no change, or a change of type 1…8): his hard change bit and his soft type. His non-arrival mark is not an outcome (it is a deterministic function of his age and law given that he did not change).
- **His null compensator** c•_t ∈ Δ^{K}: the no-change mass and the typed change mass of **his law held before frame t, read from the null view h^χ_{t−1}** (line (3·e)). c^r is written once for both seats; her c° is its type part.
- **The bet** θ_t ∈ ℝ^{J×9}. Its input is her innovation trace, b^{e°}_t − b^{c°}_t ∈ [−1, 1]^{8×4} (the trace rows of her actual typed changes minus the trace rows of her compensator, through frame t − δ: the signed, typed point-process innovation dN° − dΛ° seen through each trace). P ∈ {0,1}^{64×32} is the fixed index map that hands bettor (k, ℓ, κ) its own trace entry. B = tanh(B̃) ∈ (−1, 1)^{64×9} is each bettor's learned tilt over his outcomes. s_t = 4σ(W_s h^χ_{t−1}) ∈ (0, 4)^{64} is the bet size. So |θ| < 4 everywhere, and a bettor bets nothing when her innovation trace is zero.
- **The increment** g_{t,i} = θ_{t,i}·o•_t − log Σ_j c•_{t,j} e^{θ_{t,i,j}} is the log of an exponential-tilt likelihood ratio: the bettor's alternative law of his outcome, q¹_j ∝ c•_j e^{θ_j}, against his null law c•. |g| < 8 nats per frame.
- **The forgetting** ã_t = e^{−Δt softplus(W_ã h^χ_{t−1})} ∈ (0, 1]^{64}, with the permanence floor's r_min as a lower bound on the rate where the floor row asks for one. **The restart weight** ω = σ(w_ω) ∈ (0, 1)^{64}, learned. log(ω + ã e^𝓜) is the decayed Shiryaev–Roberts sum of e-processes started at every frame, in log form (fp64, `logaddexp`).
- **ν•_t ∈ [0, 1]:** his seat present and at risk at frame t (EQ6's at-risk mask), no gap, times the whole-seat `k4_write` factor of his seat (a harness draw, independent of his frame-t content).
- **Births and drains:** a life is born with 𝓜 = 0 (e^𝓜 = 1: no evidence), at either pull. A drain sets 𝓜 ← 0 whatever the pull. **The bank has no population point:** evidence is never inherited.
- **Gradient routing (a training fact, not a line):** in L_grow only B̃ and W_s receive gradient; s and ã read h^χ under stop-gradient; c• enters under stop-gradient (displayed, because it is the null). The decoder's gradient reaches B̃, W_s, W_ã and w_ω through 𝓜, and nothing upstream of them.

**Line (3·e)** ▲
- **Two views of one MLP_c** (1,672 → 256 → 128 with masked LayerNorm, as EQ6; one weight set, two passes): h^𝟏 (written h_t) reads the whole table; **h^χ reads the table with every entry indexed by her actual changes removed**: χ zeroes her e° source rows (in N and B) and her e° target columns (in N and E) of log C, and χ^s zeroes her e° rows of the traces in the content read; mLN_χ takes its statistics over the kept entries. Her compensator rows, his rows and columns, and the exposures are kept.
- **His law is the null:** MLP_ℓ (128 → 256 → 66, fp32) reads h^χ for his seat and h for hers. So his change hazard and type law, which are both his clock's law and the bank's null compensator, are formed with no access to her actual changes. Her law reads everything (her own past changes included), because c° should be calibrated.
- **The decoder** reads h, 𝓜 and the rest as EQ6's: both people's features at horizons τ through D_θ(VIB(Π[·])). Π's input grows by 64.
- Everything else is EQ6's line (3): the closed-form part L[ξ̄ + p m̂] (first change only; later changes through D_θ), the log-normal mixture in fp64 with the cast before log S, `p3.kappa_inverse` under strong.

---

## In words

- **Her state is EQ6's table plus a bank of 64 running bets.** The table records how often each learned kind of change in either person was followed, at least δ frames later, by each kind of change in either person, beside how often her own law *expected* her to change. The bank holds, for each kind of unexpected change of hers and each time scale, how much a bettor would have won so far by betting, after her unexpected changes, against **his own null forecast**: the forecast of his next change that is formed from everything except her actual changes.
- **The number is evidence in the strict sense.** If his null forecast is right on average (calibrated given the past), no bettor's wealth is expected to grow, whatever the bettor does, whatever weights the state uses, and whenever anyone looks. So a large log-wealth is evidence, valid at any stopping time, against "his changes are explained without her unexpected changes". It is not proof that she moves him (§4).
- **What is learned:** what a change is, its types, both people's laws, the table and its read, which of her unexpected changes to bet on, how much, on which of his outcomes, and how fast evidence is forgotten. **What is not learned and cannot be:** that a bettor's expected growth is zero when the null is right. That holds for every value of every parameter.
- **Across an absence** the table fades as in EQ6 and the bank fades toward "a fresh start" (log ω). Nothing in the operation names a partner, a situation, a behaviour or a feeling.

---

## 1. The guarantee, stated and shown (algebra, not evidence)

**Filtration.** F_{t−1} is everything recorded up to and including frame t − 1 (both seats' features and presence, the harness's exogenous draws, the gap schedule), with all parameters fixed. His presence at frame t is treated as exogenous (missing at random), as EQ6's likelihood already does.

**The null H₀ (model-based, composite).** At every frame where he is present and at risk, E[o•_t | F_{t−1}] = c•_t: his learned null law is **mean-calibrated** given the whole past. Only the first moment of his outcome is constrained (see P1's proof). Since the null law cannot read her actual changes, H₀ implies in particular that her unexpected changes carry no predictive information about his next outcome beyond what the null view holds.

**Proposition P1 (validity for every parameter value).** For every value of every parameter (E, γ̂, W_p, ρ, the trace constants, C₀, ω_{ℓ,q}, MLP_c, MLP_ℓ, B̃, W_s, W_ã, w_ω, the decoder), every dead time δ ≥ 1, every keep weight m (any keep criterion, any singular-evening level), every (pull, floor) cell and every gap law: under H₀, for each bettor i and every stopping time τ,

E[e^{𝓜_{τ,i}}] ≤ e^{𝓜_{0,i}} + ω_i · E[τ] + D_τ,

where D_τ is the number of drains before τ (each drain resets e^𝓜 to 1). In the corner ω_i → 0 with no drain, e^{𝓜_i} is a nonnegative supermartingale with initial value 1, so **Ville's inequality gives P(sup_t 𝓜_{t,i} ≥ log(1/α)) ≤ α**. For ω_i > 0, e^{𝓜_i} is an **e-detector** in the sense of Shin, Ramdas and Rinaldo: its average run length to a level 1/α is at least of order 1/(ω_i α).

**Proof.**
1. *The increment is an e-value.* For any o on the simplex, exp(θ·o) ≤ Σ_j o_j e^{θ_j} (convexity of exp). Under H₀, E[exp(θ_t·o•_t) | F_{t−1}] ≤ Σ_j c•_{t,j} e^{θ_{t,j}} provided θ_t is F_{t−1}-measurable. So E[e^{g_t} | F_{t−1}] ≤ 1, with equality for one-hot outcomes.
2. *Fractional weights keep it.* For ν ∈ [0, 1] fixed given F_{t−1} (or drawn independently of his frame-t content), E[e^{νg}] ≤ (E[e^g])^ν ≤ 1 (concavity of x ↦ x^ν).
3. *Predictability.* θ_t reads the traces through frame t − δ (δ ≥ 1) and s_t, which reads h^χ_{t−1}. c•_t is the law held before frame t, read from h^χ_{t−1}. ã_t reads h^χ_{t−1} and the step's Δt, a schedule fact. h^χ_{t−1} is built from C_{t−1}, whose last write is moment t − 1.1, weighted by a keep flag computed from frames up to t − 1. All are F_{t−1}-measurable.
4. *The sum.* e^{𝓜_t} = (ω + ã_t e^{𝓜_{t−1}}) e^{ν_t g_t}. Unrolled, e^{𝓜_t} = (∏ã) e^{𝓜_0}(∏e^{νg}) + Σ_{s≤t} V^{(s)}_t, with V^{(s)}_t = ω e^{ν_s g_s} ∏_{r=s+1}^{t} ã_r e^{ν_r g_r}. Each V^{(s)} is, from s on, a nonnegative supermartingale: E[V^{(s)}_t | F_{t−1}] = ã_t V^{(s)}_{t−1} E[e^{ν_t g_t} | F_{t−1}] ≤ V^{(s)}_{t−1}, because ã_t ∈ (0, 1] is predictable. Its value at s has conditional mean at most ω, and {s ≤ τ} ∈ F_{s−1}. Optional stopping on each term and summing over s ≤ τ gives the bound. A drain replaces the running value by 1, which adds at most 1. ∎

**Private checks** (/tmp/claude-0/ER3/chk.py; numbers on random tensors, not evidence): the one-frame bound with soft outcomes and fractional ν over 20,000 random draws (largest value 0.99999); the decayed sum by exact enumeration of all 2⁸ outcome paths with predictable, path-dependent bets and random ã (E[e^{𝓜_T}] − (1 + ωT) ≤ −1.33 at its largest).

**Proposition P2 (what the trained bet estimates).** For a fixed null c and the true conditional law p of his outcome, the bet that maximises the expected increment is θ_j = log(p_j/c_j) + const, and then E_p[g] = KL(p ‖ c). Averaged over frames, the best attainable growth of a bettor that reads her innovation trace and the null view is the **conditional mutual information between her innovation trace and his next outcome given the null view** (when c is calibrated for the null view): a transfer-entropy-type quantity, in nats per frame. A bettor confined to its tilt class attains a lower bound on it. The algebra was checked in chk.py (KL identity to machine precision).

**Proposition P3 (first order: both sides residualised).** For small θ, g = θ·(o• − c•) − ½ θᵀ(diag c• − c•c•ᵀ)θ + O(θ³). With θ_t = diag(s_t ⊙ Pβ_t)B, the first-order part of each bettor's log-wealth is Σ_t s_t β_{t,k,ℓ} B_i·(o•_t − c•_t): **her innovation trace times his innovation.** J-tc-inn's contrast, N_{e°→j} − N_{c°→j} = Σ m_t β_{t,k,ℓ} e•_{t,j}, multiplies her innovation by his *raw* change, weighted by the write weight. That is the whole difference between the two lines at first order (§5).

---

## 2. CCEQ1's EQ6-m2 (the keep weight and the null): closed by construction

**The objection.** In J-tc-inn the null cancellation E[(e° − c°) m e•] = 0 needs the write weight m to be fixed given the past. But m reads the keep flag, which reads her own surprise in the frames after her change, so cov(e°_s, m_t) ≠ 0 at lags within the detector's window, and the contrast is not null-centred at keep on.

**Why it cannot arise here.**
- In ER3 the centring is on **his** outcome at frame t, against a null formed before frame t. The bet, which carries her innovation, multiplies a quantity whose conditional mean is zero (P1, step 1). Any F_{t−1}-measurable factor in the bet leaves it zero, and anything formed after frame t − 1 is barred by step 3.
- **The keep weight never multiplies an increment of the bank.** It weights the table's write (line 2·e, left component). The table reaches the bank only through h^χ_{t−1} (in c•, s and ã), which is built from writes whose flags were computed from frames up to t − 1. So m can change the bank's **power** (how good the null and the bet are), never its **validity**.
- **Labels and test (no tokens):**
  - beside the bank: "valid at every keep level, every singular-evening level and every (pull, floor) cell, under H₀; the keep weight shapes the null view and the bet, never the centring";
  - **an engineering rule fixed here:** no keep weight of moment t − 0.1 (whose flag reads frame t) may enter θ_t, ν_t or ã_t. `er3.predictable` (phase 0b) perturbs every input of frame t on his and her seats and checks that θ_t, s_t, ã_t, ν_t and c•_t are bit-identical;
  - `er3.inn_null_keep` (phase 0b, synthetic tensors): a confounded generator in which his null law is exact by construction and her keep flag reads her own surprise. The bank's E[e^{𝓜_T}] is computed by exact enumeration at keep on and off and must meet P1's bound in both. J-tc-inn's compensator contrast is printed beside it, where CCEQ1 predicts a residual at keep on.
- **What is not closed and is moved, not hidden:** the bank's validity now rests on **his** null law's calibration (H₀), where J-tc-inn's null rested on **her** law's calibration plus fixed weights. §4 states what that costs.

---

## 3. Training data and objective

**Data.** The Seamless Interaction `official_split = train`, both people per 100-ms window, through the harness's session cache and iterator over training/data/loader.py's features, after `inputs.clean` and the one offline debleed stage (EQ4's V1 and V2, before R's pre-fit, as v10.3 fixes it for every family). Shapes only were read (training/data/README.md, loader.py); no data was opened. Lives of 4–40 interactions; gaps by the harness's synthetic law, one step each ("shape in Δt set by construction; only the carry is scored"). Decimation k ∈ {1, 2, 3}. Chunks L = 600 at B = 64, plus 7·B pair rows on **chunk-aligned windows** (frames 293–599; CCEQ2 EQ6-T2 (a)). Each seat is "her" in turn; on Seamless her changes are a recorded person's (label). Selection on `eval_disjoint` dev; tests on `eval_disjoint` test and `v3_split` test.

**Objective:**

L = L_harness + λ_PP (L_time° + L_time• + L_type) + λ_D L_dist + λ_pair L_pair + λ_G L_grow + β L_VIB

- **L_harness, L_dist, L_pair, β L_VIB:** EQ6's, unchanged (the masked Gaussian NLL of both people's features at τ log-uniform on (0.1, 60] s; the K4 terms at shares (0.4, 0.2, 0.4), the word clause at factor 1, (iii)'s two labelled forms; the lift-corner InfoNCE on window-own counts at δ + 7).
- **L_time°, L_type (her seat):** EQ6's exact per-frame score of her change times and types, law from h. This calibrates c°.
- **L_time• (his seat):** the same exact score, **law from h^χ.** This is what makes his null law calibrated: maximum likelihood is the only term that trains c•.
- **L_grow = −mean over his at-risk frames and the 64 bettors of ν•_t g_{t,i}**, with gradient to B̃ and W_s only. Because c• is fixed under sg, L_grow is his negative log-likelihood under each bettor's alternative law q¹ minus a constant: the growth-rate optimal (GROW, Grünwald, de Heide and Koolen) criterion for a bettor, which is also prequential likelihood. λ_G ∈ {1, 0} (0 is a corner, §7).
- λ_PP, λ_D ∈ {0.3, 1, 3}, λ_pair ∈ {0.1, 0} by EQ6's gate rule (engineering).

**What learns from what.**
- E, γ̂, W_p, θ_trace, W_r, C₀, γ₀, ω_{ℓ,q}, MLP_c, MLP_ℓ, M^r, L^r, Π, VIB, D_θ, MLP_s: EQ6's losses.
- B̃, W_s: L_grow and the decoder (through 𝓜). W_ã, w_ω: the decoder only (forgetting is learned by what helps forecasting, never by growth: growth does not depend on ã).
- R never learns; ρ_{ι,k} and T_e are running normalisers; δ and the debleed stage are phase-0a measurements.

**Why this objective gives her state what the Principles ask.**
- **No term rewards his expressions.** L_grow is a log-likelihood ratio of his recorded change record. It is maximised by a calibrated alternative forecast of what he does, and it pays equally for predicting that he will *not* change. More changes of his do not raise it; correct forecasts do. Nothing is generated, scored as an act, or chosen (Principle 6).
- **Persistence and "living with":** the bank's slow scale (initialised at a half-life of 3 days, learned) and the table carry what was learned about this partner across turns and days, by the absence clock (Goal).
- **The dyad as one system** (the brief's open problem): the bank holds, per kind of unexpected change of hers and per time scale, how strongly his next changes have depended on them beyond what his own null forecast held, in units (nats of evidence) that mean the same in every dyad and at every time.
- **Learned, not derived:** no behavioural law is written. The only fixed structure is the test-martingale form (a tilt likelihood ratio, a decayed sum of starts), which is a statistical primitive with no behavioural content, as the log-normal mixture and the decayed outer product are in EQ6.
- **Principles 1 and 2:** continuous features in, no label, no emotion variable, unnamed learned change types. **Principle 3:** §8.

---

## 4. What a learned, trained e-process keeps of anytime validity, and what it loses (plainly)

**It keeps:**
1. **Exact validity relative to its own null, for every parameter value** (P1). Training, the choice of bets, the keep weight, the pull, the floor, the singular-evening level, the gap law and the decay can change only how much evidence accrues, not whether evidence can be manufactured when his null forecast is right.
2. **Any stopping time.** The bank is read at every frame by the decoder, and could be looked at by the operator whenever it seems large. The bound holds at any data-dependent time; looking more often costs nothing.
3. **No dependence on her law's calibration.** Her compensator shapes what the bet bets on (her *unexpected* changes). If her law is wrong, the bets are worse, but validity is untouched. J-tc-inn's null needs her calibration.
4. **Merging.** An average of bettors' e^𝓜 is again an e-detector (Vovk and Wang's averaging). The maximum is not, and nothing reads a maximum as evidence.
5. **Units.** log-wealth is evidence in nats against a stated null, comparable across dyads, lags and time scales, where J-tc-inn's log-ratio is a lift whose spread depends on counts.

**It loses:**
1. **The null is a learned model, not the world.** Validity holds only if his null law is mean-calibrated given the past, and a network fitted to finite data never is exactly. Miscalibration enters directly. Under H₀ in the world but with a wrong c•, a bettor's expected increment is log Σ_j p_j e^{θ_j} − log Σ_j c_j e^{θ_j} per frame, up to log max_j(p_j/c_j), and evidence can grow from that alone. This is the model-X caveat of sequential conditional-independence testing (Shaer, Maman and Romano; Grünwald, Henzi and Lardy): the guarantee transfers from the model to the world only as far as the null model is right. **Repair, as far as one exists:** print his null law's calibration on dev per type (rescaled-time KS, reliability), and the **null-drift probe**: the bank's growth on his stream shifted ≥ 60 s against hers (same interaction), where her innovations cannot have moved him. Its rate of sup 𝓜 ≥ log 20 is printed beside every bank result against the nominal 5 %. Nothing is adjusted by it.
2. **Predictive, not causal.** H₀ is a Granger-type null given what is recorded. A common driver outside the features (the words' content, something both react to) makes her unexpected change informative about his next one, and the bank then correctly rejects H₀. It does not show that she moved him. Label beside every bank quantity: "evidence against predictive independence of his next change from her unexpected changes, given his null view; never causal".
3. **The null view is not her-free.** It cannot read her actual-change rows or columns, but it reads her compensator (her law reads her own past changes) and is written with keep weights that read her surprise. So the null absorbs part of her. This costs power, never validity (P1 holds for any F_{t−1}-measurable null). Label.
4. **No validity in sample.** On the streams the bets and the null were fitted to, the bank is optimistic: both were chosen with the outcomes in view. Validity holds on streams the frozen parameters never saw: dev and test splits, and live, where the parameters are frozen.
5. **Live shift.** Live, he talks with an engine, not with a recorded person. His null law, learned on Seamless, may be miscalibrated for him (loss 1 at its strongest). The bank does not adapt its null to protect validity.
6. **Forgetting turns a test into a detector.** With ω > 0 and ã < 1 the guarantee is about average run length (an e-detector), not a type-I error over a whole life. The pure test martingale is the corner ω → 0, ã ≡ 1, reported only.
7. **Outcomes are defined by a learned detector.** The guarantee is about his changes as the frozen change record defines them (its grain ρ̄, its types). A different detector tests a different null.
8. **It is a state, not a test.** No threshold is set, nothing is decided at 1/α, and no behaviour follows from a crossing. The guarantee describes what the number means, nothing more.

---

## 5. Comparison with J-tc-inn at equal state, and with EQ4

### 5.1 What differs

| | J-tc-inn (EQ6) | ER3 |
|---|---|---|
| Table | [e°; c°; e•] × targets, 2,240 fp64 | **the same table**, 2,240 fp64 |
| Extra state | — | 64 log-wealths (fp64) |
| His law | from the full h (reads her actual changes) | from the null view h^χ (cannot) |
| What is residualised | her side: e° − c° (treatment residualised; Robinson's form) | **both**: the bet carries e° − c°, the payoff is o• − c• (P3); the residual-on-residual form of the generalised covariance measure (Shah and Peters) |
| Null-centred when | her law calibrated, seats conditionally independent within a frame, **write weight fixed given the past** (EQ6-m2) | **his null law mean-calibrated**; nothing about her calibration or the weights |
| What the read sees | the innovation lift, log N_{e°→•} − log N_{c°→•}, through MLP_c | the same lift through h, **and** evidence per direction and time scale through 𝓜 |
| Guarantee | none (a decayed ratio of counts) | P1 (e-detector; Ville at the pure corner) |
| Cost | 1 MLP_c pass | 2 MLP_c passes + 64 small fp64 recursions |

**Nesting.** ER3 at λ_G = 0, B = 0 and `null_view = full` is J-tc-inn plus 64 inert numbers (log ω/(1 − ã) at steady state). J-tc-inn is not a special case of the bank, and the bank is not a sub-statistic of the table. The table's counts are sums of products of traces and raw changes; the bank's increments are nonlinear in his null law, which the table does not store.

### 5.2 Equal-state cells (booked)

| Cell | ER3 | Comparator | State | Difference |
|---|---|---|---|---|
| **ES1** (decisive) | main, 2,240 + 64 | **J-tc-inn + `free64`**: J-tc-inn plus a 64-wide state updated by a learned diagonal linear recurrence of the same inputs (her innovation traces, his outcome, his law's c• from h), read by the decoder as 𝓜 is | 2,304 / 2,304 | **0 %** |
| ES2 | main | J-tc-inn as filed | 2,304 / 2,240 | +2.9 % for ER3 |
| ES3 (∅ off, both o bits 0) | 26 × 18 × 4 + 64 = 1,936 | J-tc-inn ∅ off + `free64`, 1,936 | 1,936 / 1,936 | 0 % |

The same K = 8, δ rule, R, readings cache, decoder, targets, L_pair form (M = 7, s_min = 60 s, chunk-aligned) and Rule-A cells on both sides.

**Predictions** (written before anything is built; evaluation, not mechanism):
1. **Null drift (the property).** On ≥ 60-s shifted dyads, ER3's bank shows a sup-crossing rate near its nominal level, bounded by his null law's measured miscalibration. `free64`'s state and J-tc-inn's innovation lift drift with any confound they absorb, and **J-tc-inn's drift rises at keep on relative to keep off (EQ6-m2), while ER3's does not.**
2. **His timing.** His NLL_time under the wealth-weighted mixture of the bettors' alternative laws is within the seed spread of J-tc-inn's his-NLL_time at 0.3–3 s after her unexpected changes, and worse elsewhere only by what the null view loses (her actual rows).
3. **Feature forecasts.** 2–30-s L_pred: ER3 ≥ J-tc-inn + `free64` only if the bank's form helps the read. **Decisive negative:** if `free64` ties ER3 on L_pred and on his timing, the e-process form adds nothing to forecasting at equal state. That is printed as such; the bank then keeps only its guarantee (prediction 1).
4. **Her calibration.** Replacing her law by the population's (a diagnostic) lowers the bank's growth on aligned dyads and leaves its shifted-dyad drift unchanged. J-tc-inn's shifted-dyad contrast moves.

### 5.3 Against EQ4 (contingency) and earlier lines in the record

- **EQ4 / J-ct-inn:** EQ4's soft frame events, with her source weighted by 1 − p̂° (an uncalibrated product of lifts; EQ4-m2). It has no law of his timing, so it has no null compensator and cannot carry an e-process. **J-ct-a's masked view** (h^χ, mLN over kept entries) is the form borrowed here for the null view, used for the opposite purpose: in J-ct-a the mask keeps her draw out of what serves her and the act head; here it keeps her actual changes out of his null law.
- **EQ6 main:** the change record, clocks, table and decoder are EQ6's. ER3 changes only who reads which view and adds the bank.
- **The record's earlier e-processes** (rounds Z–AF and the CS/CX lines: the contact gate, liveness at 10³, universal-inference reopening; X2's "Dropped" list): those were **hand-built gates** with hand-set thresholds that decided behaviour (opening a gate, crediting a partner) and were named for situations. X2 judged their one learnable form "a clipped evidence accumulator, a gated recurrence I13 and I20 already cover". ER3 differs on each point: no threshold, no gate, nothing decided by the number, no situation named. The bets and the null are learned end to end. And the property that distinguishes it from a gated recurrence (P1) is stated and is the object of the decisive cell ES1, against exactly such a recurrence at equal state.

---

## 6. Every EQ-critic objection on the parent line, and where it sits here

ER3 is a new-field slot. It builds on EQ6's J-tc-inn, so the objections against EQ6 that bear on it are answered here.

| # | Critic, objection | Repair | Where |
|---|---|---|---|
| 1 | **CCEQ1 EQ6-m2:** the null identity needs the write weight fixed given the past | **Closed by construction:** the bank centres his outcome against a null formed before the frame; m never multiplies an increment; P1 holds for every m. Rule: no keep weight of moment t − 0.1 enters θ, ν or ã (`er3.predictable`); `er3.inn_null_keep` | §1 P1; §2 |
| 2 | CCEQ1 EQ6-m1: wording of the positive part against the `both` arm | Wording carried: "the positive part alone removes almost nothing; CCEP1's `both` arm carries the same signed innovation; the compensator form is preferred for its nesting". Here the bet uses the signed innovation trace b^{e°} − b^{c°} directly | where-list (bet) |
| 3 | CCEQ1 EQ6-m3: calibration is relative to her state; print KS per seat and type | Printed per seat and per type for both laws. **His** null law's calibration is now the one validity rests on, and is printed beside every bank result (§4 loss 1) | §4; §7 |
| 4 | CCEQ1 EQ6-m4: her compensator enters his law's address (TC7) | Label kept: "her compensator enters his null law's address; it is her forecast of her own changes, read by no act". It is the one route by which her past reaches the null view (§4 loss 3) | §9 routes |
| 5 | CCEQ1 EQ6-m5: `pair_rows = 7`, warm-up, debleed, `sch` constants | As v10.3 (ER5) names them: `pair_rows = 7`, 7 warm-up frames, one offline debleed, ρ_{ι,k} and T_e in `sch` as family buffers moved in `after_backward` | §10.2 |
| 6 | **CCEQ2 EQ6-T1:** the law, mark and clock lines did not broadcast over pair rows | The law, mark, clock, compensator and bank lines run on `[:B]`; pair rows carry s ≡ 0 and ∅ ≡ 0; `tc.pair_rows_equal` checks that pair rows never touch either law | §10.1 |
| 7 | **CCEQ2 EQ6-T2:** pair rows on per-stream windows break static shapes | **Chunk-aligned windows** (frames 293–599, 7 warm-up); a stream with a gap inside contributes no term (masked, logged) | §3; §10.1 |
| 8 | **CCEQ2 EQ6-T3:** merged rows cost +10 %, not +5 % | Priced at +10 % on EQ6's run, before ER3's own +20 % | §10.3 |
| 9 | CCEQ2 EQ6-T4: the T_e cap rule | Pre-registered as CCEQ2 asks: "if the cap binds on > 5 % of chunks after warm-up, `tc.band_alive` per (ι, k) is printed beside every L_time result"; never adjusted by loss | where-list (EQ6's) |
| 10 | CCEQ2 EQ6-T5: one debleed for every family | The shared offline stage (EQ4's V1 and V2 with the lag-signature criterion), before R's pre-fit; no family-specific b̂ | §3 |
| 11 | CCEQ3 §3.6: the compensator's expected-but-absent mass is written whatever `self_nonarrival` is | Label carried verbatim (§9, `omission.stings` row) | §9 |
| 12 | CCEQ3 §3.6: under J-tc-inn his ∅• column is counted against her compensator | Label carried; in addition, the bank's payoff on his *no-change* outcome is written at every level of the row (§9) | §9 |
| 13 | CCEQ3 ruling 9: β̄ = 10 % is an engineering constant | Registered as engineering, never Rule A | §10.4 |
| 14 | CCEQ1 / CCEQ3: J-tc-inn's `inn_null` test | Kept (`tc.inn_null`), with the keep-on case added (row 1) | §10.2 |

**Serious objections against EQ6:** none was filed. **New here:** the guarantee and its scope (§1, §4), the null view, and the equal-state cell against a free recurrence (ES1).

---

## 7. Arms, settings, corners, baselines, decision rules

**Rule-A arms** (engineering; gate scale; held-out L_pred; cells over every singular-evening, floor, pull and `nonarrival` cell, never pooled; K4 flip check): EQ6's (K ∈ {8, 16}; the rate form; λ_pair; `law`; `def_grad`; λ_PP, λ_D; lr), plus:
- `bet_form` ∈ {diagonal (main: P fixed), dense (P learned, 64 × 32)}: the display is unchanged; validity holds for both (P1 is for every parameter value);
- `grow_upstream` ∈ {off (main), on: L_grow also reaches E, γ̂, W_p}. With on, his change typing is also shaped toward what her unexpected changes predict. Validity on unseen streams is unaffected; the in-sample optimism grows (§4 loss 4).

**Reported only, never by loss:** ω ≡ 0 with ã ≡ 1 (the pure test martingale); J ∈ {32, 128}.

**Never by loss:** ρ̄, β̄, T_e's bounds, δ, δ_pair, the debleed stage, κ^∅, the bet cap (4), the shifted-dyad probe's nominal level (5 %, log 20).

**Corners that test the mechanism** (each must be beaten or priced):
- **λ_G = 0** (bets trained only through the decoder): does the growth objective matter?
- **`null_view = full`** (his law from h; diagnostic only, never adopted): the bank's growth should collapse toward zero, since the null then already holds her actual changes. If it does not, the bets are finding something the table's read misses.
- **B = 0** (no bank): J-tc-inn with the null view and two passes.
- EQ6's corners (`clock = shared`; no table; ω fixed; no Λᵀb; δ = 0 in the state, diagnostic).

**Baselines:** J-tc-inn as filed and J-tc-inn + `free64` (§5.2); EQ6 main; EQ4's J-ct-inn at equal table size where EQ4 is in the set; the harness's GRU, Mamba-2 and GDN at ≈ 1.5 M; the GRU with a cloglog hazard head.

**Evaluations, read by nothing:** the null-drift probe (§4); per-type calibration of both laws; each bettor's growth on dev per (k, ℓ, κ); the wealth-weighted mixture law's NLL for his timing.

**Decision rules** (fixed before training):
1. ER3 earns a wave slot if all hold: (i) its 2–30-s L_pred is within one seed SD of the best ≈ 1.5 M baseline; (ii) the mixture law's his-NLL_time is within the seed spread of J-tc-inn's or better; (iii) the null-drift probe's crossing rate is within its bootstrap interval of 5 %. If (iii) fails, the bank is printed everywhere as "evidence relative to the learned null only; the null is miscalibrated on shifted dyads", and the family is a reported diagnostic.
2. ES1's decisive negative is printed if it holds.
3. **No operator row is chosen by loss.**

**Ablation predictions** (Principle 5; written before anything is built):
1. **Null view:** at `null_view = full` the bank's mean growth on aligned dev dyads falls by more than half.
2. **Growth:** at λ_G = 0, bettors' growth on dev falls, and his-target L_pred at 0.3–3 s after her unexpected changes rises.
3. **Validity under the keep weight:** the shifted-dyad crossing rate is the same at keep on and off (within the bootstrap). J-tc-inn's shifted-dyad contrast is not.
4. **Time scales:** after a synthetic day's absence, the fast bettors' log-wealth is near log ω and the slow bettors' is between that and its value before the absence. Under the blind rate form it does not depend on Δ.
5. **Directions:** bettors keyed on her types with the largest J-tc-inn innovation lift at the matching trace grow fastest (rank correlation > 0 on dev).

---

## 8. Principle 3, D171, D19

- **`strong` is live, with D19 in EN2's form;** `complete` is booked beside it ("equal to `strong` for the state; changes his target space"), labelled broader; `weak` is the third form. Under `strong` both seats' codes come from R through (1s), so his outcome o•, his null law and the bank are functions of R: R-clean.
- **The pinned door** `p3.her_state[er3]`: serve R's outputs from the fp32 cache (after the offline debleed); perturb his raw body channels over a 64-frame window, with a forced change, a forced ∅•, a forced gap step and a forced pair window. C, the ring, the traces, c°, c•, θ, 𝓜, P, h, h^χ, both laws, both (μ, σ²) and the keep flag must be bit-identical. A power check unpins R and must see 𝓜 move.
- **D171:** nothing in the bank bounds an output or prevents copying. δ delays what is counted and what is bet on, for recording artefacts; genuine answers faster than δ frames are not counted as contingency. Mirroring may emerge.
- **D19-tc** (validation only, read by nothing; `guard.d19e_unread`) unchanged.

---

## 9. Settings rows (placement facts only; no switch decided; no default labelled chosen)

| Switch or row | Place in ER3 | Levels (none chosen, none default) |
|---|---|---|
| **Principle 3** | §8 | as the record |
| **K4, its readings, shares** | his codes, changes, marks, exposure and **outcome o•** that write or are bet on come from the write copy; ν• carries his whole-seat `k4_write` factor (validity kept: P1 step 2); his targets from full features; the compensator is hers | shares (0.4, 0.2, 0.4); word clause at 1; (iii) two forms |
| K4b; K9/Q36; `send_snippets`; habit exponents | no place | — |
| **The singular evening, `keep_singular`; keep criterion** | ς in m acts on the table only (EQ6's placement: `off` and `learned` representable; dilute levels not separable from off and raise). **The bank has no write weight:** a moment's increment is at most 8 nats at every level, and keep levels change the bank only through the null view (power, never validity). `keep.decay`, `keep_vs_floor` not representable | the record's levels |
| **`omission.stings`** | EQ6's drawn row, unchanged (his mark; off = no timed mark; untimed non-arrival still written as exposure without event; never pooled with O3's row). **Added:** the bank pays on his *no-change* outcome at every frame he is at risk, so his staying unchanged after her unexpected change moves the evidence **at every level of the row** (by construction, not separable, not a timed mark). Carried labels: her compensator's expected-but-absent mass is hers, outside the switch, written whatever `self_nonarrival` is; his ∅• column is counted against her compensator. Results split by `tc.source`/family and never pooled | off / on-present / on-session |
| **`own.time`: absence clock** | κ_u(Δ) on gap steps reaches both the table's decay and ã | {raw; warped; stopped} |
| **`own.time`: absence flow** | only fades: the table toward C̄₀, the bank toward log ω (a fresh start) | stance column "only fades" |
| **`ache.ages`** | **no place** (no deficit exists; the bank's age structure is forgetting, which belongs to `own.time` and the floor) | — |
| **`mourn.drains`, `drain_scope`, `partner_maps`** | a drain returns C (or its scoped quadrants) to C₀ and **the bank to 𝓜 = 0, whatever the pull**; each drain adds at most 1 to P1's bound (stated, a fact). `drain_scope` {whole; his quadrants}: every bettor is her → him, so both scopes drain the bank | the record's rows |
| **Erasing or overlaying**; `cause_birth`; `write_depth` | erase only, by decay; no place | — |
| **`permanence_floor`** | r_min clamps the table's rate and the bank's forgetting rate; any ã ≤ 1 keeps P1 | {none; 1/week; 1/day; 1/hour} |
| **The prior pull on means** | the table's C̄₀ ∈ {C₀; 0} as EQ6; birth at C₀ at either pull. **The bank has no population point:** born with no evidence at either pull; the pull's levels are not separable on the bank (labelled: "evidence is never inherited") | the joint row's cells |
| **ϑ_N** | no site (no acts, no body variables) | — |
| **`seek.forecast`** (and L27's handle) | no act path; routes below, each guarded; the direct effect is not computed | — |
| **`detach`**, and the rest of the no-place list | no place: `hostile.binds`, `bond.any`, `detach` (no number in the bank releases or decides anything), `letgo.operator`, L25, L27, `protest.valued`, `disclose.valued`, `attn.feeds`, guests' templates, and v13 B.10's further rows | — |

**Not switches** (labelled so): the bet cap, J, `bet_form`, `grow_upstream`, `null_view` (a diagnostic corner), λ_G, the probe's nominal level: engineering. δ and the debleed stage: measurements.

**`seek.forecast`: routes named, none wired.** Guards: `guard.tc_no_act` (no act generated, scored or chosen), `cd_her = None`, `guard.act_reader_formed_with` by **checkpoint lineage** (no act head trained or run on any ER3 checkpoint). Every route carries "encodes no act path; broader than `seek.forecast = off`; not the record's direct-effect form; a guard, not a decision".

| Route | What it is |
|---|---|
| TC1–TC8 | EQ6's, carried (TC7: her compensator rows; TC8: the innovation contrast) |
| **TC9** | **the bank 𝓜: evidence against predictive independence of his next change from her unexpected changes.** It may be shown to the operator beside `seek.forecast` as context. It never reaches Claude, an act head, an operator row, a loss other than the decoder's, or a default |
| **TC10** | the bettors' directions B and bet sizes s: which of his outcomes each kind of unexpected change of hers predicts |
| **TC11** | the null view h^χ and his null law: his forecast without her actual changes. The difference between his two laws (mixture against null) is a proxy of her predictive effect on him |

**Label beside TC9 and S5:** the bank is the engine's own anytime-valid estimate of whether his changes follow her unexpected ones, which is close to what S5 measures on the human. S5 is judged by the accepted instrument, never by this estimate.

---

## 10. Implementable directly

### 10.1 Forward pass (`Family.step`; 30 lines from `def` to `return`, both included)

```python
def er3_step(inp, sch, st, W, cfg):                                        # Family.step -> ((None, mu, var, aux), st); B main rows, then 7*B pair rows (his seat, chunk-aligned)
    st = tree_where(inp.reset, W.init_state(), st)                         # birth: C <- C0 at either pull; Mw <- 0 (e^M = 1); ring, traces, ages, buffer, P zero
    C, Mw, ring, b, chi, xb, s, win, lawp, buf, hx, h, pprev, P = st       # C [B,4,28,20] f64; Mw [B,64] f64; lawp: her law from h, his (null) from hx, held before frame t
    f, v = inputs.clean(inp.f_raw, inp.face_present)                       # voice debleeded once, offline, before R (shared stage)
    win = cat([win[:, :, 1:], p3.code_input(f, v, inp.rd, inp.u, cfg)[:, :, None]], 2)
    xi = W.E.last(W.E.body(win).float()); um = sch.rho[:, None, None] * W.gamma_hat() * (xi - xb)
    eps = st_hard(um.pow(2).sum(-1).detach() >= 1, sigmoid(log(um.pow(2).sum(-1) + 1e-12) / sch.Te[:, None])) * inp.pres
    xb = xb + eps[..., None] * (xi - xb); typ = softmax(W.Wp(um), -1)     # line (1): held code, types [B',2,8]
    lS0, lS1 = (W.law.logS(lawp.double(), a.double()) for a in (s[:B], s[:B] + W.Dt))   # main rows only (CCEQ2 EQ6-T1); fp64 before logS
    pD = -expm1(lS1 - lS0)                                                 # [B,2] change mass of this frame, law held before it
    na = W.o(inp.u) * inp.pres[:B] * (1 - eps[:B].detach()) * (lS1 <= log(0.05)).float()
    s1 = W.clock(s[:B], eps[:B], na, inp.pres[:B], pprev, sch.gap, inp.u)  # one clock per person (EQ6 line 1)
    e = cat([eps[:B, ..., None] * typ[:B], na[..., None]], -1)            # [B,2,9] typed changes and marks
    c = cat([1 - pD[..., None], pD[..., None] * W.type_pi(lawp)], -1).float()    # c^r [B,2,9]: no change + 8 types (his from the null view)
    o_him = cat([1 - eps[:B, 1, None], eps[:B, 1, None] * typ[:B, 1]], -1)       # his outcome on the simplex
    th = (W.bet_size(hx.detach()) * (W.P @ (b[:, :, W.EO] - b[:, :, W.CO]).flatten(1).T).T)[..., None] * tanh(W.Bt)  # [B,64,9]; traces through t - delta
    nu = W.at_risk(inp, pprev, seat=1) * (1 - sch.gap) * W.k4_write_him(inp.u)  # predictable or exogenous, in [0, 1]
    g = (th * o_him[:, None]).sum(-1) - logsumexp(th + log(c[:, 1, None].detach()), -1)  # [B,64] tilt log-likelihood ratio
    Mw = logaddexp(log(W.omega()), -W.Dt_step(inp.dt, sch.gap) * softplus(W.Wat(hx.detach())) + Mw) + nu[:, None] * g.double()  # line (2.e), bank
    src = cat([e[:, 0], c[:, 0, 1:].detach(), e[:, 1]], -1)               # [B,26]: her changes, her compensator, his changes
    C = C + expm1(-cfg.step_time(inp.dt, sch.gap, inp.u)[:, None] * W.rate(hx, inp.u)).double()[..., None, None] * (C - W.C0bar(inp.u)) + W.outer(buf, inp.keep_n).double()
    ring, old = W.ring_push(ring, src, W.exposure(v, inp, inp.u)[:B], sch.gap); b1, chi1 = W.traces(b, chi, old, sch.gap)
    P = W.pair_accumulate(P, eps, typ, sch.pair)                           # window-own counts on chunk-aligned windows, delay delta + 7
    lC = log(C + W.gbar()).float(); Lam = W.contrast(lC)
    h, hx = (W.mlpc(mLN(cat([(k * lC).flatten(1), einsum('blij,bli->blj', Lam, k[..., :1] * b1).flatten(1)], -1), k)) for k in (W.ONE, W.CHI))  # two views
    lawp1 = W.law(h.float(), hx.float())                                   # hers from h, his (the null) from hx
    mu, var = W.read(h, Mw.float(), xb[:B], lawp1, s1, inp.tau, inp.seat, p3.kappa(inp.kappa, inp.u))   # line (3.e), fp32 decoder
    aux = dict(g=g, nu=nu, c=c, o_him=o_him, lawp=lawp, s=s[:B], eps=eps[:B].detach(), typ=typ[:B].detach(), pres=inp.pres, pprev=pprev, na=na, xb=xb[:B], mu01_her=W.mu01_her(h, xb, lawp1), rd=inp.rd_index, P=P)
    buf = ((1 - sch.gap) * W.sing(h, inp.u), b, chi, e, W.exposure(v, inp, inp.u)[:B])
    return (None, mu, var, aux), (C, Mw, ring, b1, chi1, xb, s1, win, lawp1, buf, hx, h, inp.pres[:B], P)
```

Notes:
- The bank's increment uses `b` (traces before this frame's advance) and `hx` from step t − 1: both F_{t−1}-measurable. `inp.keep_n` (the flag of moment t − 0.1, which reads frame t) enters only `W.outer`, never `th`, `nu` or the bank's decay.
- In `score`, L_grow = −(aux.nu[..., None] · g).mean() is computed with `th`'s inputs other than B̃ and W_s detached (`grow_upstream = off`); L_time• reads `lawp`'s his part (from hx).
- `cd_her = None`: the acts path refuses this family.

### 10.2 Training

- **Run order:** phase 0a (shared: R's pre-fit after the offline debleed; `qc.dead_time` with the clock-lag input null; the fp32 readings cache; κ̂ per block on both cards); phase 0b (the `tc` group plus the `er3` group); the gate (20 % runs); freeze 2; main.
- **Recipe:** EQ6's (AdamW, lr ∈ {3·10⁻⁴, 10⁻³} at the gate, cosine to 10 %, clip 1.0; fp64 for C, the decay, the log-survivals, p°, c• before its cast, and the bank; fp32 for the law, the decoder, E's last layer, θ and g; bf16 for MLP_c's and E's bodies; TF32 off). B = 64 plus 7·B pair rows on chunk-aligned windows; L = 600; state carried and detached; C and 𝓜 checkpointed every 50 frames. One epoch; the K4 phase in the last 20 %. Operator rows drawn as the harness draws them.
- **Phase 0b tests** (code tests on synthetic tensors, not experiments): EQ6's list (with `tc.inn_null`, `tc.pair_rows_equal`, `tc.score_fp64_order`, `tc.band_alive`, `tc.dead_time_applied`, `tc.pair_invariance`, `p3.her_state[tc_inn]`, `slot.conform.*`), plus:
  - `er3.validity_exact`: exact enumeration over short outcome paths with his outcome drawn from c•, random parameters, random path-dependent bets and keep flags. E[e^{𝓜_T}] ≤ 1 + ωT, and at ω = 0 the supermartingale property holds step by step;
  - `er3.predictable`: every frame-t input perturbed; θ_t, s_t, ã_t, ν_t, c•_t bit-identical;
  - `er3.inn_null_keep`: §2;
  - `er3.null_blind`: with c° and m held fixed, perturbing her actual-change rows and columns of C and of the traces leaves h^χ and his law bit-identical; a power check must see h move;
  - `er3.grow_routes`: in main, L_grow's gradient is non-zero only on B̃ and W_s;
  - `er3.drain_bound`: a drain sets 𝓜 = 0 and nothing else in the bank;
  - `er3.fp64_bank`: `logaddexp` in fp64, no overflow at |𝓜| ≤ 10⁴;
  - `p3.her_state[er3]`.

### 10.3 Shapes, parameters, cost, memory, GPU-hours

**Parameters** (strong; R not counted): J-tc-inn's ≈ 1.44 M, plus B̃ 576, W_s 8,256, W_ã 8,256, w_ω 64, Π's extra inputs ≈ 8.2 k (64 × 128). **Total ≈ 1.47 M.** MLP_s for L_pair (training only) 41.6 k. MLP_c is shared by the two views (no new weights).

**State per stream:** C 2,240 fp64; 𝓜 64 fp64; the ring δ × 26; traces 104; held codes 64; ages 2; the code window 784; the previous laws 66 × 2; h and h^χ 256; the buffer ≈ 110. ≈ 24 KB.

**Inputs and outputs:** inputs as EQ6 (both seats' 65 cleaned features or R's 49-dimensional readings per 100 ms, presence, validity, the operator rows u, the gap schedule). Outputs: both persons' (μ, σ²) at the requested horizons, the two laws, and aux.

**Cost per frame, live, B = 1:** R ≤ 0.3 M MAC (shared); E on both seats ≈ 0.11 M; the write ≈ 2.2 k fp64; logs and Λ ≈ 10 k; **MLP_c twice ≈ 1.25 M**; MLP_ℓ twice ≈ 0.1 M; the bank ≈ 64 × 9 × 6 ≈ 3.5 k; D_θ 1–2 M. **Total ≈ 2.8–3.8 M MAC per frame**, well inside the 10-Hz Mac budget. Pair rows do not exist live.

**Training memory** (B = 64, L = 600; from shapes; `mem.reserved` measures): J-tc-inn's peak (≈ 5.5–9 GiB allocated, ≈ 6.5–10.5 GiB reserved), plus the second MLP_c view's activations ≈ +0.4 GiB and the bank ≈ +0.02 GiB. **≥ 10 GiB headroom on a 24-GB card with a display.**

**GPU-hours** (arithmetic, not measured; data-centre = A100-80G-class; κ̂ from phase 0a replaces every home figure):
- **One full run:** EQ6's 3.36 × 1.10 (CCEQ2's merged-row footing) = 3.52, × **1.20** for the second MLP_c pass and the bank's kernels in a launch-bound loop (range 1.12–1.30) ⇒ **≈ 4.2 (3.9–4.6)**. Gate cells (20 %) ≈ 0.85.
- **Lean, stand-alone** (net of phase 0b): main gate cell + ρ̄ 2.5 % and 10 % + λ_pair 0 + `law = rmtpp` (5 × 0.85 = 4.25); λ_G = 0, `null_view = full`, `bet_form = dense`, `grow_upstream = on`, ω ≡ 0 (5 × 0.85 = 4.25); J-tc-inn + `free64` (0.74) and J-tc-inn (0.70); main, 1 seed (4.2); the null-drift probe on dev (0.2). **≈ 14.35; with phase 0b (0.4) ≈ 14.75 (11–20).**
- **Adder on a set that already holds EQ6's lean** (EQ6's detector cells, J-tc-inn's cell and its main are borrowed): ER3's five cells 4.25 + its main gate cell 0.85 + `free64` 0.74 + main 4.2 + the probe 0.2 + the `er3` tests 0.15 ⇒ **≈ 10.4 (8–13.5).**
- **Full set** (stand-alone): + a second seed (4.2), the long run (8.4), J-tc-inn at equal state full (3.7), `free64` full (3.9), `bet_form = dense` full (4.2) ⇒ **≈ 39.2.**
- **Per card** (planning κ: EQ6's 1.10 / 1.54 on CCEQ2's footing, raised toward the bf16 share by the second pass, ≈ **1.15 on a 4090, 1.62 on a 3090**): stand-alone lean 17.0 h (0.71 days) / 23.9 h (1.0 day); adder 12.0 h (0.50 days) / 16.8 h (0.70 days). At the record's κ 1.3 / 1.6 / 2.0: stand-alone lean 19.2 / 23.6 / 29.5 h.
- **Inside the EQ critics' sets** (prices only; none ranked; the final set is the operator's; adder 10.4):

| Set (not a ranking) | With the ER3 adder | Home days at κ 1.3 / 1.6 / 2.0 |
|---|---|---|
| CCEQ2 K2 (anchor + EN2 + EQ6 + cache, 183.4) | 193.8 | 10.50 / 12.92 / 16.15 |
| CCEQ3 (anchor + EN2 + EQ6 with g3, 187.26) | 197.66 | 10.71 / 13.18 / 16.47 |
| CCEQ1 P2 (anchor + EN2 + EQ2 + EQ6 + cache, 217.3) | 227.7 | 12.33 / 15.18 / 18.98 |

### 10.4 Hosting under v10.2 / v10.3

`family = er3` (or `tc` with `tc.source = evidence`, aliased). It needs nothing beyond EQ6's items (E1–E6, `sch` with ρ_{ι,k} and T_e, chunk-aligned pair rows, `qc.dead_time`, the offline debleed, `keep_lag = 'buffer'`), plus: `aux_fields` adds g, ν, c, o_him; the running bank is a state tensor (no buffer); `kappa_shares` declares a second bf16 MLP pass; routes TC9–TC11 (prefix TC-, or O7-, aliased); lineage: no act head on any er3 checkpoint. Engineering, never Rule A: β̄, T_e's bounds, the bet cap, J, the probe's nominal level.

---

## 11. Comparison with existing operations

| Operation | What ER3 does that it cannot | What it does that ER3 cannot |
|---|---|---|
| **Attention** | a fixed-size state at constant cost per frame whose entries are e-values: evidence, valid at any stopping time, that one stream's unexpected events predict the other's next events beyond a learned null. Attention's softmax normalises over keys; the bank's tilt normalises over the other person's outcomes under his own null law | direct recall of any past moment's content |
| **SSMs (S4, Mamba)** | the bank is a diagonal recursion (ã a selective, input-dependent decay as in Mamba), but its input is a log-likelihood ratio against a second, separately trained law, and it is a supermartingale under that law's null for every parameter value. No SSM state has a null under which it cannot grow | dense first-order mixing; long linear memory of content |
| **Linear attention, fast weights, DeltaNet / GDN, Kalman fast weights** | the table is decayed linear attention read through logs (EQ6). The bank is not a fast weight: its "write" is a payoff that is zero-mean under the null, so its growth is information (P2), not accumulated association. DeltaNet subtracts the value's prediction from the write; the bank subtracts the *other person's* null prediction from the payoff and leaves the counts intact in the table | associative storage of arbitrary values; Kalman fast weights' posterior certainty |
| **LSTM, GRU** | a GRU with 64 cells could carry a similar number (ES1 tests exactly this); it has no property that holds for every parameter value, and its cells have no units | free per-frame content |
| **NTM, DNC** | the table is a temporal link matrix (EQ6); the bank is a set of running bets on that link's direction, with a guarantee | external addressable memory |
| **CUSUM, Shiryaev–Roberts, e-detectors** (Page; Veeravalli and Banerjee; Shin, Ramdas and Rinaldo) | the classical statistics need known pre- and post-change laws or a fixed family. Here the pre-change law is a trained network of the other person's timing, the post-change alternatives are trained bets, and the detector's forgetting is learned and predictable. The decayed-sum form keeps the e-detector bound (P1) | exact optimality statements (Lorden, Moustakides) under known laws |
| **Model-X sequential conditional-independence tests** (Shaer, Maman and Romano 2023; Grünwald, Henzi and Lardy) and **deep anytime-valid testing** (Pandeva, Forré, Ramdas and Shekhar; from memory) | those test once, with a fixed or estimated conditional law and a learned bettor, and stop. ER3 runs the test as a carried state, per direction and time scale, inside a forecaster that reads it; its null is the other person's own learned law; it forgets | a decision at level α with a stated stopping rule |
| **Generalised covariance measure; double machine learning** (Shah and Peters 2020; Chernozhukov et al. 2018; from memory) | the first-order part of the bank is a residual-on-residual cross-moment (P3), held online per lag and type | asymptotic normality; cross-fitting (here the null and the bets are fitted on the same training streams: §4 loss 4) |
| **Prediction with expert advice; prequential analysis** (Dawid; Cesa-Bianchi and Lugosi; from memory) | log-wealth is exactly the cumulative log-loss advantage of the tilted forecaster over the null forecaster: evidence equals predictive advantage | regret bounds against arbitrary sequences |
| **EQ6 (J-tc, J-tc-inn)** | a guarantee whose scope the keep weight cannot touch; evidence in nats per direction and time scale; a null view of him | one MLP_c pass; a shorter display (610) |
| **EQ4 (contingency)** | when, not only which (EQ6's clocks); a calibrated null and a valid evidence state | level-sensitive frame events; a 285-token display |

**Special cases (exact by flags):** B = 0 gives J-tc-inn with the null view and an inert bank. `null_view = full`, λ_G = 0 and B = 0 give J-tc-inn plus 64 constants. ω → 0, ã ≡ 1 gives 64 test martingales (Ville). Neither J-tc-inn nor EQ4 contains the bank.

**Original here, as far as I can place it:** a learned, trained e-process **as a carried state of a sequence model**, whose null is one person's own learned timing law formed without the other person's actual events, whose bets are keyed on the other person's compensated innovations, and whose validity is stated for every parameter value.

---

## 12. Ingredients (cited) and what was left out

| Ingredient | Source | Where |
|---|---|---|
| a point-process likelihood of both people's events, learned | X2 I29 (Reports 34–54) | L_time°, L_time•, L_type |
| a contrast against a time-shifted partner | X2 I31; X3 D2 | L_pair; the null-drift probe |
| an event-gated write; omission as a drawn row, his only | X2 I9 | line (2·e), table; ∅• |
| forgetting gated by learned time since last seen | X2 I20; X3 B5 | a_t, ã_t, r_min |
| a state-dependent step | X2 I13 | s_t (bet size) |
| evidence-counted state | X3 B2 | the table's counts; the bank as evidence in nats |
| an elapsed-time step; a gap is one step | X3 B7 | Δt_t on gaps |
| presence as a point of the domain (absence is missing data) | X3 B8 | ν•; MAR presence in H₀ |
| births at the population point / at zero weight | X3 B13 | C₀; 𝓜 = 0 |
| a discrete-time survival read | X3 C3 | line (3·e) |
| one law for both people; reading him through her own generator | X3 A8, A9 | one E, W_p, MLP_ℓ; (1s) |
| predicting both people's next features | X3 D1; X2 I32 | L_harness |
| the change record, clocks, compensator rows and table | EQ6 (J-tc, J-tc-inn) | lines (1), (2·e), (3·e) |
| the masked view with mLN over kept entries | EQ4's J-ct-a | h^χ |
| test martingales, Ville's inequality, testing by betting | Ville 1939; Shafer 2021 (JRSS A); Ramdas, Grünwald, Vovk and Shafer 2023 (Statistical Science); from memory | P1 |
| e-values and their averaging | Vovk and Wang 2021 (Annals of Statistics); from memory | §4 keeps 4 |
| GROW (growth-rate optimality) | Grünwald, de Heide and Koolen, "Safe testing" (JRSS B 2024); from memory | L_grow; P2 |
| e-detectors (Shiryaev–Roberts and CUSUM sums of e-processes) | Shin, Ramdas and Rinaldo, arXiv 2203.03532, NEJSDS 2(2), 2024 (abstract checked by web search) | the decayed sum; P1 |
| CUSUM, Shiryaev–Roberts, Lorden's criterion | research/veeravalli-banerjee-2014-quickest-change-detection.md; research/xie-zou-xie-veeravalli-2021-sequential-change-detection-survey.md | §11 |
| model-X sequential CI testing by betting | Shaer, Maman and Romano, AISTATS 2023 (PMLR 206); Grünwald, Henzi and Lardy, arXiv 2209.12637 (abstracts checked by web search); He and Sutherland 2026 on estimated conditionals (abstract seen, not read) | §4 loss 1 |
| exponential tilting / likelihood-ratio bets | standard; Waudby-Smith and Ramdas 2024 (JRSS B) for betting on bounded means; from memory | the increment |

**Left out, deliberately:**
- the symmetric bank (his unexpected changes against **her** null law): it needs a second null view (his actual rows masked from her law), which would miscalibrate her compensator, and it would put a forecast of him in a source; noted, not this slot;
- a maximum over bettors, or any threshold at 1/α: neither is read, nothing alarms, nothing is decided;
- a population point for the bank (evidence would be inherited, breaking P1's initial value);
- L_grow reaching the null law or his change typing in main (it could train the null to be beaten);
- the keep weight in the bet (it reads frame t);
- the dense bettor as main (kept as an arm);
- any act head, value or reward; body variables; every named paradigm.

---

## 13. What could reach Claude

Nothing. No log-wealth, bet, null law, count, compensator, age, hazard, mark, code or score produces text or enters a prompt. **No fixed text for Claude is proposed.**

## 14. Left open (recorded, nothing decided)

- **Whether the null view can be calibrated well enough on Seamless** for the guarantee to mean much: the null-drift probe settles it on the first run. If it fails, the bank stays as "evidence relative to the learned null".
- **ES1's decisive negative** (a free 64-wide recurrence at equal state forecasts as well): a real possibility. The bank would then be kept, if at all, only for its guarantee.
- **The second MLP_c pass's price** on a launch-bound loop (+12 to +30 %): `perf.block_profile` in phase 0a.
- **J and the bettor form** (diagonal against dense): reported arms.
- **Live calibration of his null law** under an engine partner: not measurable before live use.
- **ρ̄, β̄, δ, sustained bleed below detection, her calibration:** as EQ6 §17.
- The interface names are v10.3's (ER5).

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
