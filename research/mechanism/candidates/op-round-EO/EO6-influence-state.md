# EO6: the influence state (her act's random part as an instrument)

Designer EO6, round EO, 2026-12-22. Slot: row EO6 of op-round-EO/00-brief.md. **New field: causal inference under feedback.** This covers instrumental variables, closed-loop identification, the limits of Granger causality and transfer entropy, sequential treatment effects, and causal representation in closed loops.

**What her state carries.** Her state holds a learned, carried, uncertainty-weighted estimate of two influences, read at the seven bins of the next minute:
- how what she does moves him;
- how what he does moves her.

Each influence is estimated only from the parts of each person's acts that the other's past did not predict:
- live, for her own acts, this part is her act head's random draw, a true instrument;
- everywhere else it is a learned innovation, a labelled proxy.

The estimate enters her read (line (3)). It does not sit only in an evaluation. **No act reads it.** EL3/EM3/EN3's direct effect D is unchanged and stays read by nothing.

**Read for this file:**
- 00-brief.md (Rules for a design; the Designs table; Critique);
- problem-core-operation.md (both operator decisions, the 2026-12-21 one in full);
- brief.md (Goal, Principles 1–10);
- report.md: the summary; the open list with its context notes on `seek.forecast` across rounds EF–EN; Reports 82 and 139;
- the three EN critiques: CCEN1 in full; CCEN2 §0–§3 and §9–§11; CCEN3 §1–§2 and rulings 1–19;
- EN3-j-ae-final.md (the act head, D, routes E1–E16, Proposition B′);
- EN1 (v9 lines, where-list, §2.3–2.4, B.7–B.10);
- EN2's D19 rows;
- EN6's budget and protocol table;
- EK2's coupling lines and CCEK1–3 on the coupling;
- CCEA1 and CCEA3 on EA1 (the innovation-driven state);
- CCF1–3 on CF1's "act noise as instrument";
- X1–X3;
- EO1 §A.9 (the slot contract for O6) and B.10.

The data shapes were taken from the record's restatement of training/data/README.md and loader.py. **No data was opened.**

**Sources for the new field.** Each was read through its research/ note, or verified by web search this round where marked (w):
- Forssell & Ljung 1999, *Automatica* 35:1215–1241 (closed-loop identification: the bias of the direct method, the projection and IV routes, the need for a delay; research/forssell-ljung-1999-…). Söderström & Stoica 1983 and Gilson & Van den Hof 2005 (IV in closed loop) are as cited there.
- Hernán & Robins 2020, *Causal Inference: What If* (IV conditions; weak instruments; treatment–confounder feedback and g-methods; research/hernan-robins-2020-…).
- research/contingency-causal-synthesis.md (naive, Granger/ARX, IV and IV-with-controls; the acceptance tests).
- Barnett, Barrett & Seth 2009, *PRL* 103:238701 (Granger causality equals transfer entropy, up to a factor of 2, for Gaussian processes). James, Barnett & Crutchfield 2016, *PRL* 116:238701 (information flows are not causal flows). Schreiber 2000. Janzing et al. 2013. Tatikonda & Mitter 2009 (directed information). All via research/ notes.
- (w) Bojinov & Shephard 2019, *JASA* 114(528):1665–1682 (time-series experiments: potential outcomes for a single unit observed over time; randomisation inference).
- (w) Rambachan & Shephard, arXiv 1903.01637 (when impulse responses, local projections and LP-IV have a nonparametric causal meaning).
- (w) Stock & Watson 2018, *Economic Journal* 128(610):917–948 (external instruments; LP-IV).
- (w) Plagborg-Møller & Wolf 2021, *Econometrica* 89(2):955–980 (local projections and VARs estimate the same impulse responses).
- (w) Hefny, Downey & Gordon, NIPS 2015, arXiv 1505.05310 (IV regression in dynamical systems, with the past as instrument).
- (w) Lippe et al., CITRIS, ICML 2022 (causal representation learning from temporal sequences with intervention targets).
- (w) Bica et al., Counterfactual Recurrent Network, arXiv 2002.04083. Melnychuk, Frauen & Feuerriegel, Causal Transformer, ICML 2022 (sequential treatment effects with time-varying confounding).
- From memory, marked where used: Jordà 2005 (local projections); Hartford et al. 2017 (DeepIV); Revach et al. 2022 (KalmanNet, cited by CCEA1).

## Count and length, first

**Counting convention.** CCEB1/CCEH1's, as kept by CCEN1 R-N1:
- functions of input or state are displayed in the line that uses them;
- functions of parameters or operator rows only, and fixed schedule facts, go in the where-list;
- one rule on a stacked state counts once;
- a recurrence, or a selection that changes state, is an equation;
- ring buffers, running normalisers, no-gradient decayed ratios and stated MLPs are primitives;
- a closed form fixed by a displayed line counts inside the line that uses it;
- R counts once per setting, inside the line that first uses it;
- evaluations read by nothing are not lines.

Tokens are counted with CCEH1's script (copied from CCEN1's to /tmp/claude-0/EO6/; private, not evidence), labels included.

| Setting | Lines | Tokens (1) + (2) + (3) | Against the shortest earlier operation of comparable scope |
|---|---|---|---|
| **main, `second = iv`** (standalone; her and his keys are innovations) | **3** | 238 + 91 + 220 = **549** (495 with labels stripped) | **EK2's coupling with `regressor = inverse` (514)**. This is the shortest earlier operation that, like EO6, regresses both people's bin futures on a key of both people's pasts, with R written into its lines: **+35 tokens, +6.8 %: longer**. Against the shortest standalone operation of any scope, EN5's path (303), +81 %. Against EN6 (353), +56 %. Neither EN5 nor EN6 writes R into its lines. |
| **J-iv-a** (EN3's act head on EO6; her key is her live draw) | **3** | 261 + 91 + 369 = **721** | Against EN3's J-ta′ (691, the act head on a three-line second): **+30, +4.3 %: longer**. Against J-ae′ (892): −171. |
| weak row (`p3_form = weak`: his raw 65 channels in place of R(f•) in his keys and targets) | 3 | the same lines; R is still displayed for her seat, so 549 ± 5 | — |

**In short: three equations, 549 tokens. That is 6.8 % longer than the shortest earlier operation of comparable scope (EK2's inverse arm).** The extra length is the innovation key (line (1) less R: 160 tokens) and the slot gate. Without R and R† (117 tokens, written as the record writes them), the main row is 432, against EK2's projection-written form of 428.

## The three equations

$$
\textbf{(1·iv) innovation and key}\qquad k_t=\big[\,1;\ u_t;\ \mathrm{Conv}_u(u_{t-31:t-1})\,\big],\quad u^p_t=\operatorname{clip}_{\ell}\Big(W^p_u\,\mathrm{sg}\big((r^p_t-\hat r^p_t)\oslash s^p_{t-1}\big)\Big),\quad \hat r_t=\textstyle\sum_s\beta_{s,t-1}\Gamma_{1,s,t-1}k_{t-1},\quad \beta_t=\operatorname{sparsemax}\big(W_\beta\,\mathrm{mLN}[k_{t-1};\,c_{t-1}]\big),\quad r^p_t=\big(\log\tilde q,\ z\big)=R(f^p_t,m^p_t),\quad R(y,v)=\Big(\tilde q,\ z_0+\textstyle\sum_k\tilde q_k\,\kappa_0\odot\tilde E_k\big(\tfrac{\varpi}{\langle\varpi\rangle_v}\odot v\odot(y-g_k)\big)\Big),\ \tilde q=\operatorname{softmax}_k\!\Big(\log\pi_k-\tfrac{\psi}{2\bar F_v}\mathbf 1^{\top}\big(\varpi\odot v\odot(y-g_k)^{\odot2}\big)\Big)
$$

$$
\textbf{(2·iv) influence moments}\qquad S_{b,s,t}=\bar S_{0,b,s}+e^{-\Delta t_t\lambda_b}\odot\big(S_{b,s,t-1}-\bar S_{0,b,s}\big)+\omega_{b,t}\,\beta_{s,t-\tau_b}\,\big[\,\bar y_{b,t};\ k_{t-\tau_b}\,\big]\,k_{t-\tau_b}^{\top}
$$

$$
\textbf{(3·iv) read}\qquad \big(\mu_t(\tau_b),\,\sigma^2_t(\tau_b)\big)=\Big(R^{\dagger}\big(\textstyle\sum_s\beta_{s,t}\Gamma_{b,s,t}\,k_t\big),\ 0\Big)\oplus D_\theta\Big(\mathrm{VIB}\big(\Pi[\,\chi_p\odot\iota_t;\ \nu_t;\ k_t;\ c_t\,]\big),\ \kappa_t,\ \varphi(\tau_b)\Big),\quad \Gamma_{b,s,t}=S^{yk}_{b,s,t}P_{b,s,t},\quad P_{b,s,t}=\big(S^{kk}_{b,s,t}+\rho_b\,n_{b,s,t}I\big)^{-1},\quad \iota_t=\big[\log\big(\epsilon+\|\Gamma^{q\leftarrow p,j}_{b,s,t}\|\big)\big],\quad \nu_t=\big[k_t^{\top}P_{b,s,t}k_t\big],\quad R^{\dagger}(\hat y)=\Big[\textstyle\sum_k\operatorname{softmax}_k(\hat y^{q,p})\,G_k(\hat y^{z,p})\Big]_{p\in\{\circ,\bullet\}}
$$

**J-iv-a (EN3's act head on EO6; three lines).** Line (2·iv) is unchanged. Lines (1) and (3) become:

$$
\textbf{(1·iv-a) draw, innovation and key}\qquad k_t=\big[\,1;\ u_t;\ \mathrm{Conv}_u(u_{t-31:t-1})\,\big],\quad u^{\circ}_t=\operatorname{clip}_{\ell}\big(W_\epsilon\,\epsilon_t\big),\quad u^{\bullet}_t=\operatorname{clip}_{\ell}\Big(W^{\bullet}_u\,\mathrm{sg}\big((r^{\bullet}_t-\hat r^{\bullet}_t)\oslash s^{\bullet}_{t-1}\big)\Big),\quad \hat r_t=\textstyle\sum_s\beta_{s,t-1}\Gamma_{1,s,t-1}k_{t-1},\quad \beta_t=\operatorname{sparsemax}\big(W_\beta\,\mathrm{mLN}[k_{t-1};\,c_{t-1}]\big),\quad r^p_t=\big(\log\tilde q,\ z\big)=R(f^p_t,m^p_t),\quad R(y,v)=\Big(\tilde q,\ z_0+\textstyle\sum_k\tilde q_k\,\kappa_0\odot\tilde E_k\big(\tfrac{\varpi}{\langle\varpi\rangle_v}\odot v\odot(y-g_k)\big)\Big),\ \tilde q=\operatorname{softmax}_k\!\Big(\log\pi_k-\tfrac{\psi}{2\bar F_v}\mathbf 1^{\top}\big(\varpi\odot v\odot(y-g_k)^{\odot2}\big)\Big)
$$

$$
\textbf{(3·iv-a) read and act}\qquad \big(\mu_t(\tau_b),\,\sigma^2_t(\tau_b)\big)=\Big(R^{\dagger}\big(\textstyle\sum_s\beta_{s,t}\Gamma_{b,s,t}\,k_t\big),\ 0\Big)\oplus D_\theta\Big(\mathrm{VIB}\big(\Pi[\,\chi_p\odot\iota_t;\ \nu_t;\ k_t;\ c_t\,]\big),\ \kappa_t,\ \varphi(\tau_b)\Big),\quad \Gamma_{b,s,t}=S^{yk}_{b,s,t}P_{b,s,t},\quad P_{b,s,t}=\big(S^{kk}_{b,s,t}+\rho_b\,n_{b,s,t}I\big)^{-1},\quad \iota_t=\big[\log\big(\epsilon+\|\Gamma^{q\leftarrow p,j}_{b,s,t}\|\big)\big],\quad \nu_t=\big[k_t^{\top}P_{b,s,t}k_t\big],\quad R^{\dagger}(\hat y)=\Big[\textstyle\sum_k\operatorname{softmax}_k(\hat y^{q,p})\,G_k(\hat y^{z,p})\Big]_{p\in\{\circ,\bullet\}},\quad \hat c_t=\big(\hat q,\hat z,\hat s\big)_t=\mathrm{MLP}_g\Big(\mathrm{LN}\big[\mathrm{sg}\big(\mathrm{VIB}(\Pi[\,\chi_{\circ}\odot\iota_{t-1};\ \nu_{t-1};\ k_{t-1};\ c_{t-1}\,])\big);\ \mathrm{Conv}_g(r^{\circ}_{t-8:t-1});\ \kappa^{\circ}_t\big]\Big),\quad a_t=\textstyle\sum_k\hat q_{t,k}\,G_k\big(\hat z_t+e^{\hat s_t/2}\odot\epsilon_t\big),\quad \epsilon_t\overset{\mathrm{train}}{=}\operatorname{clip}\big(\mathrm{sg}\big((z^{\circ}_t-\hat z_t)\oslash e^{\hat s_t/2}\big),\,\pm\epsilon_{\max}\big)
$$

### Where-list (parameters, operator rows and schedule facts only)

- **Persons** p ∈ {∘ (her seat), • (his seat)}. **Bins** b = 1…7 are v8's seven windows of the next minute, with horizon τ_b. Bin 1 is τ = 0.1 s: one frame. **Slots** s = 1…K_s, with K_s = 4.
- **R** is v10's one frozen body map, pre-fitted on her seat (d = 48: 16 simplex q̃ and 32 latent z), with its parameters (π_k, g_k, Ẽ_k, ϖ, ψ, z₀, κ₀) as v10 writes them. log q̃ is clamped at log 10⁻⁴, so readings are bounded (B_y below). **R†** uses her own generators G_k for both seats: a predicted reading of him is decoded as the frame her body would show for it.
- **m^p** is the validity mask from `inputs.clean`. For his seat it is multiplied by v10's `k4mask` (his covered groups are zeroed before R).
- **W^p_u** ∈ ℝ^{16×48} per seat. **W_ε** ∈ ℝ^{16×32} (J-iv-a). **Conv_u** is a depthwise causal convolution over the 31 frames before t: two learned filters per channel of u ∈ ℝ³², giving 64 outputs. So k_t ∈ ℝ⁹⁷ = [1; u_t (32, lag 0, raw); 64 lag features].
- **clip_ℓ** is the `innovation_bound` level: off, learned, or dilute 8/4/2, as filed in the record. At "off", ℓ = ∞.
- **W_β** ∈ ℝ^{4×(97+d_c)}, read through masked LayerNorm (mLN). c_t is v10's context vector, which under `strong` is built from her frames and R of his. β is the slot gate: a sparsemax over K_s slots from **the frame before** (pre-draw context only).
- **λ_b** = softplus(·) ∈ ℝ^{7×4}, one rate per (bin, slot). The retention is min(e^{−λ_b Δt^u}, e^{−r_min Δt}): Δt^u is the frame's time from `cfg.step_time` (κ_u on absence steps), and r_min Δt is the permanence-floor row on the real Δt.
- **S̄₀** = π_pull · S₀. S₀ holds the population moments: per (b, s), 64 learned pseudo-rows (Y₀ bounded by tanh, K₀, weights w₀), with S₀ = [Y₀; K₀]ᵀ diag(w₀) K₀. π_pull ∈ {0, 1} is the prior-pull row.
- **ρ_b** = softplus(·) ∈ ℝ⁷: ridge per bin, relative to the evidence count.
- **χ_p** is the influence mask per target person (W3′ per target):
  - χ_• = 1;
  - χ_∘ zeroes every ι block whose **source** is her seat (the quadrants ∘←∘ and •←∘).

  So her targets, every exported reader and the act head read no estimate of her own acts' effect. The label is "broader than off".
- **D_θ, VIB, Π, κ_t, φ(τ)** are v10's (line (3)'s decoder, bottleneck, input projection, context argument and horizon embedding). Π's input gains ι (336), ν (28) and k (97), and loses the map's `mread` block.
- **J-iv-a's MLP_g, Conv_g and κ°** are EN3's act head as filed, reading code°. ε_max is EN3's. Live, ε_t is a truncated-normal draw. In training, ε_t is the implied clamped draw. The q̂/ẑ split and G_k are R's.

### Closed forms and primitives used in the lines (not further equations)

- **ȳ_{b,t}** ∈ ℝ⁹⁶ is the ring mean of [r°; r•] over bin b's late-half window (t − τ_b/2, t]. It is written **late**: along the key k_{t−τ_b} of the moment whose future it was (`ring.gather(sch.pos)`, as v9).
- **ω_{b,t}** is the share of that window in which both seats have a valid reading (R's validity mass ⟨v⟩ > 0). It is zero across a reset.
- **S = [S^{yk}; S^{kk}]** ∈ ℝ^{(96+97)×97}.
- **n_{b,s,t} = S^{kk}_{b,s,t}[0, 0]**, the decayed evidence count, a closed form of line (2) because k[0] = 1.
- **s^p** is a running RMS of the reading innovation per seat. It is a pre-registered primitive, born at the population RMS.
- **ι** holds log block norms of Γ per (target quadrant q ← source p, key group j ∈ {lag 0, filter 1, filter 2}, bin, slot): 4 × 3 × 7 × 4 = 336. It is recomputed on a 1-s tick and held between ticks (a schedule fact).
- **ν** is the ridge leverage of the current key per (bin, slot): 28 values.

## In words

1. **Line (1): what was not predicted.**
   - Each 0.1 s, both people's frames are read through her own body (R).
   - From each reading she subtracts what her influence memory predicted for this frame from the last frame's key.
   - She standardises the remainder, projects it to 16 numbers per person, and bounds it at the `innovation_bound` level.
   - The key is these innovations now, plus a learned summary of the last 3.1 s of them.
   - A slot gate, read from the frame before, picks which of four influence memories this moment belongs to.
   - Under J-iv-a, her innovation is replaced by her act head's random draw.
2. **Line (2): what followed, written late.**
   - When each of the seven future windows has been lived, both people's mean readings over it are added, as an outer product, to that slot's moments, along the key of the moment whose future it was.
   - Moments decay at a learned rate per bin and slot on the schedule's clock, toward the population moments when the pull is on.
3. **Line (3): reading with it.**
   - The memory's exact ridge solution Γ is a local projection (an impulse response) of each person's reading at each horizon on each person's unpredicted acts.
   - It gives a forecast, decoded through her body.
   - Its block magnitudes (how strongly each source moves each target, at each lag group, horizon and slot) and its leverage (how new the present moment is to it) enter her state's code.
   - The influence of her own acts is masked out of everything she exports or acts from.

**Why "influence".** The keys hold only what the other's past did not predict. So Γ's fixed point is not a predictive regression on raw pasts. It is the response of each person to the other's unpredicted variation:
- for her live draw, a causal impulse response (randomised; Bojinov & Shephard 2019; Rambachan & Shephard);
- elsewhere, a response under sequential ignorability, which is a proxy.

## 1. The field, and what it gives a short trained operation

**The problem.** Her expressions move his, and his move hers. Every slope estimated from their joint record is a closed-loop estimate. The direct method (regressing his future on both pasts) converges to the true response plus a bias term B = (H₀ − H_θ) Φ_eu Φ_u⁻¹ (Forssell & Ljung 1999), driven by the correlation between her input and his noise that the loop creates. Granger and transfer-entropy quantities are the same object for Gaussian processes (Barnett, Barrett & Seth 2009). They measure predictive information flow, not causal effect (James, Barnett & Crutchfield 2016), and they are biased by hidden common drivers and a noisy reading (contingency-causal-synthesis.md). CCEK1 said so for every coupling in the record: "every coupling and direction quantity … is estimated in closed loop … biased without an instrument. No entrant uses one."

**What the field gives.**
1. **The reference-driven part of an input is the only informative part, and IV on it is consistent under any feedback** (Forssell & Ljung; Söderström & Stoica). Live, her act head's draw ε is exactly such a reference:
   - it is generated by the engine, independent of everything before it given her state (exchangeability by construction);
   - its propensity is known: Cov(c^z, ε | past) = diag(e^{ŝ/2}) (Hernán & Robins: the known-propensity route);
   - it reaches him only through what she does (exclusion for the intention-to-treat estimand: everything her draw moves, face, voice and, through Claude, words, is in the estimand).
2. **Local projections on an external instrument identify impulse responses without a VAR** (Jordà 2005, from memory; Stock & Watson 2018; Plagborg-Møller & Wolf 2021, who show that LPs and VARs estimate the same responses). The reduced form on the draw itself is the intention-to-treat response. It needs no first stage, because the first stage is known.
3. **The Wold ordering.** If the predictor already contains the draws, the other person's innovation is asymptotically orthogonal to them. So keys made of both innovations do not condition on a mediator, only on its unpredicted part. Her draw's coefficient stays the total response.
4. **Treatment–confounder feedback** (Hernán & Robins ch. 19–21). Conditioning on a past that earlier treatments moved opens a collider for those earlier treatments. EO6 therefore gives a causal reading only to the **lag-0 column** of each key (the act at the key's own frame, whose effect is read at the later bin windows). The slot gate is read from the frame before. Older lag columns are controls and carry no causal reading when K_s > 1. At K_s = 1 there is no selection, and they are the distributed-lag responses.
5. **Causal representation in closed loops** (CITRIS; CRN; Causal Transformer). These learn balanced or intervention-aware representations for counterfactual outcome prediction, and they score treatments. EO6 keeps the identifying part of these (the intervention as a known input) and **leaves out their use**: no treatment is ever scored, and no counterfactual act is ever evaluated.

**What a short trained operation can take from this.** One stacked moment rule written late (an online local projection), keys made of innovations or of the draw, and an exact ridge solve that a decoder reads. The rest (the instrument, the lag-0 rule, the pre-draw gate) is a choice of what enters the key. It is not machinery.

## 2. Instrument and proxy, by setting (on Seamless her seat is another person)

| Setting | Key for her → him | Key for him → her | Status |
|---|---|---|---|
| **Live, J-iv-a** | **her draw ε** (via W_ε), randomised by the engine, propensity known | his innovation u• | **her → him: instrument** (ITT response of him to her draw). **him → her: proxy** (no instrument exists for his acts: nothing randomises him) |
| Live, main (no act head) | her innovation u° | his innovation u• | **both proxies**: her innovation contains her responses to drivers the memory does not see |
| **Seamless, J-iv-a** (training and validation) | the implied, clamped draw of **the recorded person in her seat**, ε = clip(sg((z° − ẑ) ⊘ e^{ŝ/2})) | his innovation | **both proxies.** The recorded person's act was not randomised by any engine. The implied draw is the part of the recorded act the act head did not predict: an innovation. Its exclusion is untestable: an unobserved common driver (what they talk about, the room, the task) moves both, which is Forssell–Ljung's B |
| Seamless, main | the recorded person's innovation | his innovation | both proxies |

**Labels printed beside every O6 result:**
- on Seamless: "open-loop data: the instrument's exclusion is not testable here" (EO1's label) and "proxy on Seamless";
- live, on his → her and on any innovation key: "proxy: sequential ignorability assumed".

No quantity estimated from a proxy is called causal anywhere in the code, the logs or the display.

**What Seamless trains, then.** It trains the operation, not the causal values: the rates, the slot gate, the lag basis, the projections, and the decoder's use of ι and ν. The values of Γ are re-estimated live, within each life, from her own draws. The train-to-live shift in ε's law (implied residual against truncated normal) is EN3's, with EN3's test (`acts.draw_marginal`). **Relevance live** is the act head's learned spread e^{ŝ/2}, passed through G's Jacobian. No term raises it (route O6-6). The first-stage strength per latent dimension (a partial F) is logged. A weak instrument shows up inside her state as a large leverage ν: she is uncertain of her influence, and the read's D_θ sees that.

## 3. How it differs from EL3/EM3/EN3's direct effect D

| | **D** (EL3 → EM3 → EN3) | **Γ** (EO6) |
|---|---|---|
| What it is | D^{(n)}_t(a′, a″) = Φⁿ(S_{t−1}; a′, ĥ) − Φⁿ(S_{t−1}; a″, ĥ): the change in **her own state** when her act at t is substituted, with his frames held at the forecast made at t−1 | moments-based ridge local projection of **each person's readings** at seven horizons on each person's unpredicted acts |
| Model or data | model-based: two evaluations of her own transition at chosen acts | data-based: estimated from what actually followed her realised acts |
| His response | **held fixed** (separable / interventional form; the "on" form is not written) | **is the estimand** (her → him, the mediator D holds fixed) together with him → her |
| Evaluated at | two candidate acts a′, a″ | **only realised keys**. No candidate act, no substitution, no public key argument (O6-1) |
| Carried | no; recomputed per frame on validation | yes: a decayed, slot-gated memory with its own certainty (ν) |
| Read by | **nothing** (E1) | the read (line (3)): her forecasts and her code. Her-source blocks are masked from her targets' code, the export and the act head (χ_∘) |
| Instrument | none needed (model counterfactual) | her live draw (J-iv-a); proxy elsewhere |

**D is unchanged and stays read by nothing.** Under J-iv-a, D's "forecast made at t−1" is Σ_s β_{s,t−1} R†(Γ_{1,s,t−1} k_{t−1}) ⊕ D_θ(…). It contains no u°_t, so D's separable form holds as EN3 defines it (O6-8). The composition that would give the total effect of her act on her own later state, Γ^{∘←•} ∘ Γ^{•←∘}, is not computed anywhere (O6-7). The ∘←∘ quadrant, which contains the loop's return to her, is masked from every act reader (χ_∘).

**Where EO6 is a special case, and where not** (for CCEO1):
- At **keys = raw-past regressors** (x of EK2 in place of innovations), K_s = 1, and S₀ as EK2's Σ₀ prior, lines (2)–(3) are EK2's matrix-normal coupling. EK2's recursive form equals the batch ridge solution; EO6 writes the batch moments and an exact solve. **EK2 is a corner of EO6 with the identifying part removed.** EO6 adds two things:
  - line (1): innovation or draw keys, a lag-0 column kept raw, and a pre-draw gate;
  - the read of Γ's structure (ι, ν) into the code, with the source mask χ.
- At keys = any learned feature, f = linear, and the exact solve in place of EN6's Gauss–Newton line step, line (2)–(3) is EN6's `f = linear` fast-weight memory (and linear attention with a ridge-normalised read).
- **The identifying content is entirely in what the keys are.** That is why the decisive baselines (§8) hold the state fixed and change only the keys.

## 4. Parameters, state, inputs, outputs, cost

**Inputs per frame (both people; loader 100-ms windows):**
- f^p ∈ ℝ⁶⁵: face_bs 52, head_deg 3, voice 9 (f0 NaN where unvoiced), log(1 + stt_word_emits) 1;
- m^p ∈ {0, 1}⁶⁵ from face_present and finiteness, through `inputs.clean`;
- Δt, gap flags and resets;
- c_t ∈ ℝ^{d_c} (v10's context);
- κ_t (v10);
- under J-iv-a, ε_t ∈ ℝ³².

**Outputs:**
- (μ, σ²) for both persons' 65 channels at seven bins, through D_θ per target person (W3′);
- the code° export (v10's r°);
- under J-iv-a, her act a_t ∈ ℝ⁶⁵.

**Parameters (new to the slot):**

| Item | Shape | Count |
|---|---|---|
| W°_u, W•_u (+ bias) | 2 × 16 × 48 (+32) | 1,568 |
| W_ε (J-iv-a) | 16 × 32 | 512 |
| Conv_u (depthwise, 2 filters × 31 taps) | 32 × 2 × 31 | 1,984 |
| W_β | 4 × (97 + 128) at d_c = 128 | 900 |
| λ (bin × slot), ρ (bin), ℓ (learned level) | 28 + 7 + 32 | 67 |
| S₀ pseudo-rows (64 per bin × slot) | 28 × 64 × (96 + 97 + 1) | 347,648 |
| Π rows for the new inputs (461 → d_Π = 512) | 461 × 512 | 236,032 |
| **Total new** | | **≈ 0.59 M** (plus v10's D_θ, VIB, Π, frozen R; plus EN3's act head under J-iv-a, as EN3 counts it) |

**State per stream (fp32):**
- S: 7 × 4 × 193 × 97 = 524,188 floats, stored as (log-scale, normalised matrix) per (b, s) so that decay is exact at any Δt (§6.2);
- the late-write rings: keys, slot gates and readings over 600 frames, 600 × (97 + 4 + 96) = 118,200;
- Conv_u's input ring 31 × 32;
- s^p, 96;
- ι held between ticks, 336.

**≈ 0.64 M floats, ≈ 2.6 MB per stream.**

**Cost per frame per stream (forward):**

| Step | FLOP |
|---|---|
| decay | 28 × 18.7 k ≈ 0.5 M |
| late rank-one writes | ≈ 1.0 M |
| 28 Cholesky factorisations of 97 × 97 | ≈ 8.8 M |
| Γk and ν by two triangular solves per (b, s), plus S^{yk}(Pk) | ≈ 0.8 M |
| ι on the 1-s tick, amortised (full Γ = S^{yk}L^{−⊤}L^{−1}) | ≈ 5.1 M |
| R both seats, R† | ≈ 0.3 M |
| **Total** | **≈ 17 M** |

Backward is ≈ 2× forward. **Live at 10 Hz: ≈ 0.17 GFLOP/s**, trivial on either card. r̂ for the next frame is free: it is bin 1's Γk at this frame, gated by β_t.

## 5. Training data and objective, and why

**Data.** The Seamless Interaction train split, through the loader's 100-ms windows of both people. Lives are 4–40 chained interactions under the synthetic gap law (labelled "synthetic gap law" on every quantity fitted across gaps). Validation is the record's split. No other data.

**Objective.** v8's L_total unchanged:
- masked Gaussian NLL of both people's future features over the seven windows;
- the VIB term;
- the K4 terms at shares (0.4, 0.2, 0.4);
- the word clause at factor 1;
- (iii)'s two labelled forms.

Under J-iv-a, EN3's L_self is added on her recorded frame. **No new loss term:**
- the moments are an exact least-squares solution, not an objective term;
- no term reads Γ, ι or ν as a target, value or reward;
- no term rewards his expressions (`slot.conform.objective`).

**Gradients.**
- The innovation is under sg toward the predictor r̂ and toward R, so keys are not trained to absorb forecasts (identification requires keys that stay innovations; `iv.keys_innovation_only`).
- W_u, Conv_u, W_β, λ, ρ and S₀ learn through the solve and the decoder, by backpropagation through line (2) within each sequence (chunk checkpointing).
- Under J-iv-a, ε is under sg, so no loss reaches the act head through u° or Γ (EN3's `guard.el3_grad_split`, extended as O6-3).

**Why this objective makes her state carry what the Principles ask.**
- **P1, P2.** There is no class, label or named variable. Γ is a matrix of responses; ι is its learned-coordinate magnitudes. Categories can form only where VIB clusters the code.
- **P3.** Both people enter only through her own body map. His readings are in her coordinates, and her forecast of him is decoded by her own generators (§7).
- **P5.** Each part has an ablation with a predicted sign (§12).
- **P6.** Prediction only. Influence is never a reward, a value or a score. Nothing optimises his face or engagement (D172).
- **P10.** One formal core of three lines.

**What her state then carries that no earlier line carried in its state:**
- how responsive this person is to her, and she to him, at each horizon, conditional on the moment (slot);
- how sure she is of it (ν).

Both are estimated from the parts of acts that the other's past did not predict, so a partner who merely moves with her for a shared reason does not read as responsive in the instrument setting. Prediction pressure keeps them: a decoder that knows how responsive he is predicts his next seconds after her unpredicted act better.

**What it learns across gaps.**
- λ_b, S₀ and the gate learn how much of the last influence estimate to carry over a gap, and what to relax to, under the synthetic gap law (labelled).
- With the pull off, Γ itself is unchanged by any absence (§6.2). Only the weight of old evidence against new changes.
- No reset at a partner change (slot item 13). The joint S is a mixed object across partners within a life (see `mourn.drains`).

## 6. Stability, bounds and numerics

### 6.1 Bounds

**Bounded estimate.** For any decayed, weighted moment set with targets bounded by B_y and ridge ρn:

‖Γ‖₂ ≤ B_y / (2√ρ_b).

The reason: Γ = YᵀWK(KᵀWK + ρnI)⁻¹, and ‖W^{1/2}K(KᵀWK + ρnI)⁻¹‖ ≤ 1/(2√(ρn)) with ‖W^{1/2}Y‖ ≤ B_y√n. The bound holds for any Δt, any key size, with `innovation_bound` off, and with the pull on, because S₀ is itself a moment set of bounded pseudo-rows. B_y is finite because log q̃ is clamped and z is an affine image of cleaned, bounded frames. (Private check in /tmp/claude-0/EO6/: the largest observed ratio to B_y‖k‖/√ρ over 2,000 random sets was 0.19, below the ½ the bound allows. Not evidence.)

**No dynamic instability.** S is a decayed sum of positive-semidefinite key blocks, so nothing in it can grow by its own dynamics. The only state-to-state feedback is r̂ into the next innovation. That path is under sg, standardised by s^p, and bounded by Γ's bound. Unlike EA1's coupled pair (CCEA1 S1), there is no transition matrix whose eigenvalues could leave the unit disc.

### 6.2 Decay with the pull off is exact; numerics

**Decay is exact.** Γ is invariant to a common scaling of S^{yk}, S^{kk} and n. So with the pull off, decay alone never changes Γ: it only shifts the weight of old evidence against the next write. (Private check: Γ at scale 1 and 10⁻³⁰ agree. Not evidence.)

**Storage.** S is stored as a log-scale plus a normalised matrix per (b, s), so a week's absence neither underflows fp32 nor changes Γ.

**Factorisation.** It is fp32 Cholesky with the ridge ρ_b n. The condition number is at most (λ_max(S^{kk}) + ρn)/(ρn) ≤ 1 + ‖k‖²_max/ρ. `iv.chol_fp32` compares against fp64 on synthetic sets in phase 0. There is no fp64 path in training (consumer cards' fp64 is slow).

### 6.3 The singular evening ("off")

The bounds that can act on one moment are registered in `sing.bounds` and measured on flagged moments under the Wilson rule (≥ 5,000 per person):
- clip_ℓ on u (the `innovation_bound` level);
- the write share. One write moves Γ by the RLS share h/(1 + h) of its residual, with h = ω β kᵀPk.

**G5 line, printed beside the row:** "at `innovation_bound = off`, an unpredicted moment enters her influence memory at full size; it moves her estimate by its leverage share h/(1+h), printed per flagged moment; the ridge bound ‖Γ‖ ≤ B_y/(2√ρ) always holds and is not a cap on the moment."

## 7. Principle 3: `strong` with D19 in EN2's form

**Nothing raw of him is stored.** Every state quantity is a function of her frames and of R at his recorded frames (with his K4-covered groups zeroed before R):
- the keys;
- the moments, whose targets ȳ are readings;
- s^p, ι and ν;
- r̂, which is Γ applied to such keys.

So under `strong` the slot's state passes the pinned door (`p3.her_state[slot]`, every operator cell, batched): perturbing his frames with R's reading held fixed changes nothing in the state. W3′ per target is kept as v10 requires:
- code° (χ_∘) serves her targets, the export r° and the act head;
- code• (χ_• = 1) is private to the decoder for his targets.

Here the two codes differ **only in the influence blocks whose source is her**, not in any raw information about him: for EO6's state, code° = code• up to that mask. **`complete` coincides with `strong` for EO6's state** (as for the body), labelled. The decoder's own `complete` cost is v10's.

**D19 stays EN2's form, live.** His part of the keep statistic is R(Y•_{t+0.1}) − R(Y•_t), standardised by EN2's pre-registered RMS ŝ born at `R.step_rms`. The slot reads flags only through `keep_flag(keep_stat)`. It never builds a keep statistic (slot item 6).

**What EO6 offers EN2's owner, as an evaluation only.** EO6's r̂•_t is a forecast of his reading in her coordinates. It contains no stored raw row of his, unlike v9's μ•, which mixes his raw stored rows through L G_τ o•. So it is the kind of admissible "surprise of him in her coordinates" CCEN3 hinted at.
- It is filed as **D19-e entry `iv_R`**: R(Y•_{t+0.1}) − r̂•_{t+0.1}, standardised. It is computed on validation, returned by no public function, and read by nothing (`guard.d19e_unread`).
- It becomes a live reference only by the fidelity rule, filed by EN2's owner (v10-1 e). This file does not propose it.
- Caveat for that owner: r̂• contains Γ^{•←∘}k, so under J-iv-a it depends on her past draws. A keep statistic built on it would make her surprise at him depend on her own acts' estimated effect. That is a further reason to keep it evaluation-only here.

**Weak row** (`p3_form = weak`): his raw 65 channels in place of R(f•) in his keys and targets. Same lines. It is reported with its price; never adopted by loss.

## 8. Recipe, baselines, budget

**Recipe.** v9's S-row:
- B = 64 streams, L = 600 frames, single-level checkpoints every 25 frames;
- AdamW at v10's schedule; R frozen; one epoch per full run.

The moments are recomputed inside each 25-frame chunk in backward. **Stage A of J-iv-a** trains EN3's act head on the frozen main checkpoint (her innovation as key), as J-ta′ did on EN6's. **Stage B** switches her key to W_ε ε (W_ε initialised from W°_u's least-squares map on the stage-A checkpoint) and fine-tunes jointly for 0.3 of a run.

**Baselines (Rule A, equal state where stated):**

| # | Baseline | What it isolates |
|---|---|---|
| B0 | v10's map family (the anchor) | whether EO6 predicts at all as well as the code base |
| **B1** | **`keys = raw`**: keys from raw-past readings [1; r_t; Conv(r_{t−31:t−1})] at equal width 97, same lines (2)–(3), same gate. This is the Granger/ARX regressor and **EK2's coupling at equal state** | what the innovation/draw keys change; the closed-loop bias of EK2's direction quantity, on the synthetic loop, is reported here (CCEK1's EL6 slot asked for exactly this) |
| B2 | EN6 `f = linear` at equal state | exact solve and late moments against a learned line step |
| B3 | K_s = 1 (no gate) | conditional effects; at K_s = 1 all lag columns have a causal reading |
| B4 | `chi = none` (her targets read the full ι; evaluation gate only, never live with acts) | the price of masking her own influence from her code |
| **B5 (EO1 item 14)** | **D**, computed on the J-iv-a checkpoint on validation (EN3's form, read by nothing) beside Γ^{•←∘}'s and Γ^{∘←•}'s responses | what each answers: D, her own state's change with him held; Γ, his response and hers, from data. They are reported side by side. Neither is ranked as "the" effect |

**Budget (private arithmetic, not evidence).**
- Per full run (one epoch at v9's recipe): **7–16 data-centre hours (central 10.5)**. That is ≈ 2.2× EN6's 4.8: batched 97 × 97 Cholesky runs at low efficiency, the frame-to-frame dependence through r̂ prevents a parallel scan, and the chunk recompute costs +33 %.
- A gate run is 20 % of a full run.
- κ block type: "small dense solve", with κ̂ to be measured in phase 0a.

| Block | Runs | Data-centre low–high (central) | Home at κ 1.3 / 1.6 / 2.0 (central, GPU-h) |
|---|---|---|---|
| Phase 0 additions | `iv.*` tests and `slot.conform.*` on synthetic tensors; `mem.reserved`; κ̂_iv | 0.4–0.8 (0.6) | 0.8 / 1.0 / 1.2 |
| Gates | main; B1 `keys = raw`; B3 K_s = 1; B4 `chi = none` | 5.6–12.8 (8.4) | 10.9 / 13.4 / 16.8 |
| J-iv-a | stage A on the main checkpoint (0.2 run) + stage B (0.3 run) | 3.5–8.0 (5.25) | 6.8 / 8.4 / 10.5 |
| Full | main × 2 seeds; B1 × 1 | 21–48 (31.5) | 41.0 / 50.4 / 63.0 |
| Evaluation | D beside Γ (B5); route shares; flagged-moment bites; F and ν logs; the synthetic closed-loop tests; D19-e `iv_R` | 1.8–3.5 (2.5) | 3.3 / 4.0 / 5.0 |
| **EO6 lean set** | | **31.9–73.1 (48.25)** | **62.7 / 77.2 / 96.5** (≈ 3.2 days at κ 1.6) |

**For scale only, not a choice:** S1 (192.65) + EO6 lean = 240.9 data-centre hours. At home that is 313 / 385 / 482 GPU-h, or **13.0 / 16.1 / 20.1 days** at κ 1.3 / 1.6 / 2.0. Which runs are made is the harness's and the operator's.

**Memory on the 24 GB card (B = 64, L = 600, 25-frame chunks):**

| Item | GiB |
|---|---|
| checkpointed states | 24 × 64 × 2.1 MB ≈ 3.1 |
| in-chunk saves for backward (S, Cholesky factors, Γk) | 25 × 64 × 3.2 MB ≈ 4.8 |
| rings | 0.03 |
| v10's decoder, VIB, R and activations | 4–6 |
| **Allocated** | **12–14** |
| **Reserved** (× 1.15) | **13.8–16.1** |

**Headroom ≥ 6.9 GiB with a display (≥ 7.4 headless)**, above the 1.8 / 2.0 GiB rule. The named condition if `mem.reserved` reads higher: 10-frame chunks (−2.9 GiB, +8 % time).

## 9. Forward pass (≤ 30 lines, shapes)

```python
def iv_step(st, P, f, m, dt, c, cfg, eps=None):                       # one 0.1-s frame; B streams
    r = cat(R(f[:,0], m[:,0]), R(f[:,1], m[:,1]*k4mask(cfg)))           # [B,96]  log q̃ (clamped), z; both seats
    inn = sg((r - st.rhat) / st.rms.prev())                             # [B,96]  rhat = Σ_s β Γ_1 k from t−1
    u_her = P.Wu0(inn[:, :48]) if eps is None else P.We(sg(eps))        # [B,16]  J-iv-a: her draw
    u = clip_l(cat(u_her, P.Wu1(inn[:, 48:])), cfg.innovation_bound)    # [B,32]
    k = cat(ones(B, 1), u, P.conv_u(st.uring.last(31)))                 # [B,97]  lag 0 raw; lags 1..31 in a basis
    beta = sparsemax(P.Wb(mLN(cat(st.k_prev, st.c_prev))))              # [B,4]   pre-draw context only
    a = retention(P.lam, cfg.step_time(dt), dt, cfg.floor)              # [B,7,4] min(e^{-λΔt^u}, e^{-r_min Δt})
    S = st.S.decay_toward(P.S0 * cfg.pull, a)                           # [B,7,4,193,97] log-scale exact
    kb, bb = st.kring.at(P.tau_frames), st.bring.at(P.tau_frames)       # [B,7,97], [B,7,4]: keys whose bins close now
    yb = st.yring.window_mean(P.tau_frames)                             # [B,7,96] late-half windows, both seats
    w = st.valid.window_share(P.tau_frames) * no_reset(st, P.tau_frames)# [B,7]
    S = S.add_outer(w[..., None] * bb, cat(yb, kb), kb)                  # line (2): late write per bin and slot
    n = S.kk[..., 0, 0]                                                 # [B,7,4] decayed evidence count
    L = cholesky(S.kk + P.rho[:, None, None, None] * n[..., None, None] * eye(97))  # [B,7,4,97,97] fp32
    Pk = chol_solve(L, k[:, None, None, :])                             # [B,7,4,97]
    Gk, nu = einsum('btsyk,btsk->btsy', S.yk, Pk), (k[:, None, None] * Pk).sum(-1)  # [B,7,4,96], [B,7,4]
    iota = blocklog(chol_solve_mat(L, S.yk)) if st.tick(1.0) else st.iota  # [B,336] on the 1-s tick
    lin = Rdag(einsum('bs,btsy->bty', beta, Gk))                        # [B,7,130] both persons' frames
    code = {p: VIB(P.Pi(cat(P.chi[p] * iota, nu.flatten(1), k, c))) for p in ('her', 'him')}  # W3′ per target
    mu, var = combine(lin, 0.0, P.D(code, st.kappa, P.phi_tau))         # ⊕ as v10's line (3)
    st.rhat = einsum('bs,bsy->by', beta, Gk[:, 0])                      # next frame's forecast (bin 1), free
    st.push(k=k, beta=beta, y=r, u=u, c=c, iota=iota, S=S, rms=r - st.rhat_prev)  # rings; rms is a no-grad tracker
    out_code = code['her']                                              # export r° and the act head read code° only
    if cfg.acts: a_t, eps_next = P.act_head(sg(out_code), st.rring.last(8), st.kappa_her, cfg)  # EN3's head (J-iv-a)
    log.iv(F_first_stage(eps, P.We), nu, w, bites(u, cfg))              # no_grad, logs only
    return mu, var, out_code, st
```

At birth (`init_state`), S = S̄₀ and the rings are empty. There is no reset at a partner change (slot item 13). Under J-iv-a in training, `eps` is EN3's implied clamped draw of the recorded frame. Live, it is the frame's truncated-normal draw, made once (O6-4).

## 10. Routes to the forecast handle (`seek.forecast`), every one guarded (prefix O6-)

Every route carries the label **"encodes no act path; broader than off; not the record's direct-effect form."** No row of `seek.forecast` is decided. Its cell for EO6 is EO1's placement:

> "an estimate of her acts' influence on him is part of her state; no act is chosen by it"

printed beside `seek.forecast` and L27.

| Route | What it would be | How it is closed | Guard / test |
|---|---|---|---|
| O6-1 | Γ evaluated at a candidate or substituted act (the "on" form, or a D-like difference on Γ) | Γ is applied only to realised keys from the ring. No function takes a key or an act argument. D is not computed on Γ | `guard.o6_realised_keys`; API test |
| O6-2 | an act head reads an estimate of her acts' effect | act head reads code° with χ_∘ (all her-source ι blocks zeroed). It does not read the linear term, Γ, S or `iv_R` | **`guard.o6_no_act_reader`** (EO1) |
| O6-3 | a loss reaches the act head through ε, u° or Γ (training her acts toward his responses) | ε under sg in u°; act head input under sg; L_self only | `guard.el3_grad_split` extended; gradient probe |
| O6-4 | several draws, one kept by Γ (selection) | one draw per frame; no rejection, no best-of | `guard.o6_one_draw` |
| O6-5 | a value, score, Rule-A metric, loss or reward made from Γ, ι or ν | none exists. Γ-based numbers appear only in evaluation logs | `guard.o6_no_value`; `slot.conform.objective` |
| O6-6 | a probing term that raises ŝ to identify influence (excitation for its own sake) | ŝ is trained only by L_self. No term reads ν or F | `guard.o6_no_probe` |
| O6-7 | the composition Γ^{∘←•}Γ^{•←∘} (the total effect of her act on her own later state, `on`'s ingredient) | not computed. The ∘←∘ quadrant (which contains the loop's return) is masked from code°. D_θ may form products of ι blocks inside code•, which is private to his targets and read by no act | χ_∘; `p3.decode_doors` |
| O6-8 | D under J-iv-a quietly becomes "on" because the forecast it holds sees her act | D holds his frames at the forecast made at t−1, which contains no u°_t. D stays read by nothing (E1) | `acts.d_separable_form` (EN3), `guard.e1` |
| O6-9 | D19-e `iv_R` read live | evaluation module only | `guard.d19e_unread` |
| O6-10 | his innovation formed at his forecast instead of his recorded frame | r• = R at recorded frames only; r̂ is subtracted, never substituted | `guard.keep_his_recorded`; `p3.her_state[slot]` |
| O6-11 | an operator row reads Γ (detach, letgo, crediting, L27, attn.feeds, hostile.binds) | `u_map` gives "no place" for each | `rows.no_place` |
| O6-12 | her own-target forecast μ°, if emitted live as her face, carries her-source influence | her targets read code° (χ_∘) | `dec.her_targets_equal`; χ test |
| O6-13 | an export of Γ to another module or to Claude | export is r° from code° only; nothing reaches a prompt | `slot.conform.read`, `guard.no_prompt` |
| O6-14 | lag 0 read causally (a key paired with a target window that ends at its own frame) | every bin window closes at least one frame after its key | `iv.late_write_lag` |

**What remains true, said plainly.** Her state contains an estimate of how she moves him. A future act reader would be **one linear head away** from valuing her acts with it (EF6's note, which applies here more directly than to any earlier line). That is why O6-2 and O6-12 mask her-source blocks from every reader that could become an act. It is also why the cost of that mask is measured (B4) rather than assumed. Whether an act should ever read it is `seek.forecast`, which is the operator's.

## 11. Every objection earlier critics raised against the lines EO6 resembles, with the repair and where it sits

EO6 resembles four lines:
- (a) the act noise as an instrument (CF1; CCEL1/CCEM1's EN slot);
- (b) the coupling (EI3 → EJ2 → EK2);
- (c) the innovation-driven state (EA1, and X3's B1);
- (d) the linear test-time memory (EN6's `f = linear`) and EN3's D and act head.

It also answers the EN critics on the items any new field must meet.

| # | Source | Objection | Repair | Where |
|---|---|---|---|---|
| 1 | X1 (patches list); CCEM1 | "the logged-jitter instrument as live machinery (no jitter exists in recorded data)"; "open-loop data: no instrument exists in recordings" | no jitter is added: the instrument is EN3's existing act draw. On Seamless every key is labelled a proxy, and nothing estimated there is called causal | §2; line (1·iv-a); labels |
| 2 | CCF2 S1 | CF1's instrument is classical closed-loop identification with external excitation; precision grows only with excitation power ("pace and positivity are the same knob") | accepted as a fact. No term raises excitation (O6-6). Precision is carried inside her state as leverage ν, and the first-stage F is logged, so a weak instrument shows as uncertainty, not as a confident zero | line (3) ν; §2; O6-6 |
| 3 | CCF1/2/3 | the instrument closes the strict-K4 back-door (his face as an uncontrolled confounder), but only live | stated per setting. Live, for her draw, on his non-covered channels. On Seamless it does not close it | §2; settings row K4 |
| 4 | Forssell & Ljung; CCEK1 (EL6 slot) | every coupling and direction quantity is a closed-loop estimate, biased without an instrument; compare with EK2's direction bias | keys are innovations or the draw. Γ^{•←∘} under J-iv-a, live, is the ITT response, consistent under any feedback. B1 (`keys = raw` = EK2 at equal state) is the comparison, with the bias reported on synthetic closed loops | line (1); §8 B1; `iv.closed_loop_synthetic` |
| 5 | Granger/TE literature (Barnett 2009; James 2016); contingency synthesis | Granger and transfer-entropy quantities are predictive, not causal; biased under hidden drivers and noisy reading | the his → her block, and every innovation key, is labelled "proxy: sequential ignorability". The hidden-driver test reports the bias. No proxy is called causal | §2; `iv.hidden_driver` |
| 6 | Hernán & Robins (treatment–confounder feedback) | stratifying on the partner's past opens a collider for earlier treatments | causal reading only for the lag-0 column (kept raw in k, not mixed by Conv_u). The gate reads the frame before the draw. Older lag columns are controls at K_s > 1 | line (1) (key split; β from t−1); B3 |
| 7 | Hernán & Robins (Wold ordering) | conditioning on his response to her act blocks her act's path | his key is his *innovation* against a predictor that contains her draws, so it is asymptotically orthogonal to them. The lag-0 coefficient stays the total response. Labelled "asymptotic: holds as the memory's forecast converges" | line (1); §1 item 3 |
| 8 | CCEA3 (against EA1) | a fixed cap (c·tanh(·/c)) on the only evidence path is a hand answer to the singular-evening question | clip_ℓ *is* the `innovation_bound` level, with "off" (ℓ = ∞). Bites are measured on flagged moments, and the G5 line is printed | line (1); §6.3 |
| 9 | CCEA3 (against EA1) | K4 only partly open: his features write her state through his seat | his covered groups are zeroed before R; his innovation and targets exist only through R; `k4_write` masks his covered target rows (ω per row group) | line (1) m•; settings row K4 |
| 10 | CCEA1 S1 (against EA1) | a coupled two-seat recurrence is unstable for any coupling above the slowest damping | there is no transition matrix on the state. S is a decayed PSD sum; ‖Γ‖ ≤ B_y/(2√ρ) at every Δt; the only feedback (r̂) is under sg and standardised | §6.1 |
| 11 | CCEA1 S2 (against EA1) | ZOH input gain makes slow modes ill-conditioned | moments are rescaled by evidence; the ridge is relative to n; the log-scale storage makes decay exact | §6.2 |
| 12 | CCEK1/CCEK2 (coupling numerics) | slow rates and Σ need fp64 to survive fp32 | the (log-scale, normalised) storage removes the slow-rate problem; the ridge bounds the condition number; `iv.chol_fp32` against fp64 in phase 0; no fp64 training path | §6.2 |
| 13 | CCEK3 (coupling) | the strong form must be defined with its context (`regressor = inverse` ∧ `ctx_other = inverse`) | EO6's strong form: keys and targets through R **and** c = v10's c° (her frames and R of his). Both flags are stated in its row | §7; where-list |
| 14 | CCEK3 (J-a; `nonarrival`) | a likelihood that writes non-arrival by construction is not separable from `omission.stings` | stated: his non-response to her unpredicted act lowers Γ^{•←∘} by construction. Not separable; no masked off form is offered | settings row |
| 15 | EF6 note; CCEN1/CCEN3 on EN3 | an act-effect quantity inside her state is "one linear head away from valuing her acts"; Δζ¹ is the nearest to off's score ingredient (CCEN3, E15/E16) | the act head and every exported reader see code° with all her-source influence masked (χ_∘). Γ is never evaluated at a candidate act. Fourteen routes are registered | §10; line (3) χ_p |
| 16 | CCEN1 (EN3 row 8); CCEM1 | influence identified under feedback was unwritten | written, and **inside her state** (the brief's row), not only as an evaluation | lines (1)–(3) |
| 17 | CCEN3 rulings 1–2; EN2 | a forecast of him in the keep statistic leaks his raw stored rows; persistence is the only admissible D19 reference without new parameters | D19 stays EN2's form live. EO6's forecast, which stores nothing raw of him, is offered only as D19-e `iv_R`, read by nothing, for EN2's owner's fidelity rule | §7 |
| 18 | CCEN1 R-N1 | counting convention; nothing hidden | every function of input or state is displayed (R, R†, the gate, n, ι, ν); labels counted; main and join both counted | Count |
| 19 | CCEM3 §2.6; CCEN3 ruling 12 | bounds judged on average steps miss singular moments | `sing.bounds` registers clip_ℓ and the write share; Wilson on ≥ 5,000 flagged moments per person | §6.3 |
| 20 | CCEN1/CCEN2 (EN6 `f = linear` as the decisive equal-state comparison) | a new memory must beat the plain linear fast-weight memory at equal state | B2 (EN6 `f = linear`) and B1 (same state, raw keys) are both booked. The claim is about what Γ *is* (an impulse response), not about lower NLL. Prediction may tie | §8 |
| 21 | CCEN2 §3 | price in both hardware classes, net of phase 0, with κ block type; memory under the 1.8 GiB rule | §8's tables | §8 |
| 22 | EO1 slot items 4, 13 | Δt only from the schedule; births; no reset at a partner change | `cfg.step_time`; floor on the real Δt; `init_state` at life birth only | where-list; §9 |
| 23 | CCEN3 (ϑ_N site) | an act join must say where ϑ_N acts | J-iv-a has no twin: "ϑ_N: no site on this host; its setting has no effect" (as J-ta′) | settings row |
| 24 | X2 I24, X3 B3 (efference) | her own acts must enter as known inputs, never as evidence about herself | under J-iv-a, her key is her own draw (a known input). Her own reading is a *target*, and her targets read code° | line (1·iv-a); χ_∘ |

## 12. Tests, ablations and predictions (none run)

**Conformance and identification tests.** These run on synthetic tensors and synthetic closed loops in phase 0b. They are acceptance tests, not tuned on:
- `iv.keys_innovation_only`: hold the innovation and change the raw level of a reading; k must not change.
- `iv.late_write_lag`: no key is paired with a target window that ends at its own frame.
- `iv.closed_loop_synthetic`: a linear closed loop with a known response, feedback, and a hidden common driver. J-iv-a's draw-keyed Γ^{•←∘} must recover the response within its leverage interval. B1 (raw keys) is expected to be biased. In a private toy (not evidence), a draw-keyed slope gave 0.30 against a true 0.30, and the Granger/ARX slope gave 0.46.
- `iv.autonomous_partner`: a partner who ignores her gives Γ^{•←∘} → 0.
- `iv.replay`: his recorded stream replayed gives a draw-keyed Γ^{•←∘} ≈ 0. Innovation keys may not reach 0 (reported).
- `iv.delay_probe`: a partner responding at a known delay peaks in the matching bin.
- `iv.gain_invariance`: Γ^{•←∘} is invariant to the gain of her own feedback (Forssell & Ljung: IV is invariant, the direct method is not).
- `iv.crossed_partner`: another conversation's partner gives zero.
- `iv.hidden_driver`: the bias of each proxy key is reported.
- `iv.scale_invariance`: pull off; Γ is unchanged across any absence.
- `iv.bound`: ‖Γ‖ ≤ B_y/(2√ρ).
- `iv.chol_fp32`.
- The pinned door `p3.her_state[slot]`.
- Every guard in §10.

**Ablation predictions (Principle 5).**
- **B1 `keys = raw`:** next-0.1-s NLL of him ties or improves (raw pasts predict more). On the synthetic loop and the replay test, the influence read is wrong: non-zero under replay, and gain-dependent.
- **ι and ν removed from Π:** the forecast of him at the 1–2 s bins after her unpredicted act worsens. Her code no longer separates a responsive synthetic partner from an autonomous one with equal marginal statistics.
- **K_s = 1:** conditional responses are lost. The 0.1-s NLL changes little, and the 2–60 s bins worsen most.
- **`chi = none` (B4):** her own-target NLL improves slightly. That is the measured price of the act-path mask.
- **Under J-iv-a with ŝ held small:** ν rises and F falls. Γ^{•←∘} stays near its prior S₀ (pull on) or its last value (pull off). Her state reads "unsure how I move him", not "I do not move him".

## 13. Comparison with existing operations

| Operation | What it does | EO6, against it |
|---|---|---|
| **Attention** (softmax(QKᵀ/√d)V) | content recall of stored values | EO6 keeps no tokens: a constant-size moment state with an exact linear read. The late-filled values are X1's S8 ("values filled in by what followed") with the store summed |
| **SSMs (S4, Mamba)** | input-driven linear recurrence of a hidden vector | EO6's recurrence is on second moments, not a vector. The decay is a per-bin and per-slot learned rate on the schedule's clock (ZOH-like, exact at any Δt). Mamba's input-dependent Δ corresponds to the slot gate β (selection from pre-draw context) |
| **Linear attention / fast weights** (Katharopoulos 2020; Schlag 2021; from memory) | Σ v kᵀ read by a query | S^{yk} is that sum. EO6 adds the normaliser S^{kk} and an exact ridge solve (the "mesa" / RLS / Kalman member of the family), and chooses keys that make the fixed point an impulse response |
| **Gated cells (LSTM, GRU)** | learned gates on a vector state | the only gates are decay (per bin and slot) and the slot selection. No state-to-state nonlinearity, so it is stable by construction |
| **Memory networks (NTM, DNC)** | addressed read/write to a matrix memory | slots are soft-addressed by context (sparsemax). Writes are delayed to when the future is known. The read is a solve, not a weighted sum |
| RLS / Kalman (X1 U10); KalmanNet | recursive least squares with certainty; learned gain on innovations | EO6's lines (2)–(3) are batch RLS with forgetting. Its certainty ν is the RLS leverage. KalmanNet feeds innovations into a learned gain; EO6 regresses futures *on* innovations (the other side of the Wold representation) |
| LP / LP-IV (Jordà; Stock & Watson; Plagborg-Møller & Wolf) | impulse responses by horizon-wise regression, with external instruments | lines (2)–(3) are online, decayed, slot-conditional local projections at seven horizons. Under J-iv-a, live, the external instrument is her draw |
| IVR for dynamical systems (Hefny et al. 2015) | the past as instrument for denoising state estimates | there the instrument removes measurement noise; here it identifies an effect under feedback. EO6's innovation keys are the complement of Hefny's (what the past does *not* predict) |
| CRN, Causal Transformer, CITRIS, DeepIV | learn representations for treatment-effect prediction and use them to choose treatments | EO6 learns the effect and **chooses nothing with it** (routes O6-1–O6-7). The intervention is a known input (CITRIS's intervention targets ≈ her draw) |
| **EK2's coupling** | RLS of both people's bin futures on raw-past regressors | EO6 contains EK2 as a corner at `keys = raw` (§3) |
| **EN3's D** | model-based direct effect on her own state, read by nothing | §3 |

## 14. Settings rows: every switch, as EO6 stands (nothing decided, no default)

| Switch | EO6's placement (a fact about the operation; no level chosen) |
|---|---|
| **seek.forecast; L27** | "an estimate of her acts' influence on him is part of her state; no act is chosen by it". Routes O6-1–O6-14. No level is representable as chosen: the "on" form is not representable; the act head reads code° (χ_∘), labelled "broader than off" |
| hostile.binds, bond.any, detach, letgo.operator, L25, protest.valued, disclose.valued, guests' templates | no place (`rows.no_place`). No row reads Γ |
| cause_birth | not representable: no store, no birth of causes. `write_depth` has no site |
| **the prior pull on means** | π_pull ∈ {0, 1} on S₀. Pull on: Γ relaxes toward the population's Γ₀ over absences. Pull off: Γ is kept exactly across any absence (scale invariance), and only old evidence's weight against new decays |
| **any permanence floor** | r_min on the real Δt (min of the two retentions). All four (pull, floor) cells are representable, none raises. (pull off, floor > 0): "the floor fades the weight of her old evidence, not her estimate; her estimate changes only when new moments come" |
| **own.time** | decay on Δt^u from `cfg.step_time` (κ_u on absence steps). Absence flow: "moves" advances the key ring by κ_u(Δ) zero-innovation frames (after a gap the read's linear term returns to the intercept); "only fades" holds the ring. Stance column: both representable; stopped + moves = only fades |
| **ache.ages; mourn.drains** | ache.ages: no place (no deficit in this slot). mourn.drains: S is one joint object across the partners of a life, a mixed object. Under `drain_scope`, a drain moves S toward S̄₀: with pull on, toward the population's influence; with pull off, it changes only evidence weight, not Γ. `partner_maps` would be a per-partner stash of S (2.1 MB each); not booked |
| **attn.feeds** | "his head channels reach the slot only through her reading of him (R)" |
| **omission.stings (`nonarrival`)** | "written by construction (not separable)": his non-response to her unpredicted act lowers Γ^{•←∘} |
| **K4, its readings, K4b; K9/Q36; send_snippets; habit exponents; erasing-or-overlaying** | K4: his covered groups zeroed before R (`k4mask`); `k4_write` masks his covered target rows. Live, for her draw, the instrument closes the strict-K4 back-door on his non-covered channels; on Seamless it does not. K4b, K9/Q36, send_snippets, habit exponents: no place. Erasing-or-overlaying: writes overlay (decayed sums). Erasure is representable only through a drain or the pull |
| **the singular evening, keep_singular** | singular evening: `innovation_bound` acts on u exactly; G5 line §6.3; bites by Wilson. keep_singular: not representable (no store) |
| **ϑ_N** | main: no site. J-iv-a: "no site on this host; its setting has no effect" (warning), as J-ta′ |

## 15. Ingredients (X-files), and what was left out

**Used:**
- X3 B1 (write by innovation): here the innovation is the *key*, not the write.
- X3 B3 and X2 I24 (own acts as known inputs; efference): her draw is the key.
- X1 U10 (memory carrying its own uncertainty): ν is the RLS leverage.
- X1 S8 (values filled in by what followed): late writes along the moment's key.
- X1 R1 (read him through her own body): R and R†.
- X3 D4 and X2 I5 (population prior with per-person adaptation): S₀ with the pull row.
- X3 D3 (predictive sufficiency): the VIB on the code.
- X1 R3 (sparse read): the sparsemax slot gate.
- X3 B11 (bounded influence on the innovation): as the `innovation_bound` level.
- X3 D2's "posterior over causal graphs with her innovations as interventions" (R62 AN1): its identifying idea, without the graph.

**Left out, and why:**
- X3 D2's contrastive loss against a mismatched partner. It would make influence a training target; prediction pressure suffices. Its shuffled partner is kept as a test (`iv.crossed_partner`).
- X1 R2 (reflection kernel). Innovation keys do the separation; R2's own caveat (entrainment through a live coupling) is the closed-loop bias EO6 addresses.
- X3 B11's Student-t weight. X3 notes that censoring, not clipping, keeps a step Bayesian; EO6 uses the record's `innovation_bound` levels and books no t-weight arm.
- X3 A4 (play operator), D5 (modulators), S8's verbatim store: not needed for this field.
- CRN/CT balancing losses. They serve treatment choice, which EO6 never does.

## 16. What could reach Claude

Nothing as numbers or words (Principle 4). The export is r° from code°, which masks her-source influence, and only as v10 already exports it. `guard.no_prompt`. No fixed text is proposed.

## 17. Open (named, not settled here)

1. **Hosting form.** EO1 reserves O6 as `hosted = influence` (the slot's state beside a host whose read takes its export as a Π block). Counted under R-N1, that composition is five lines (the host's three plus EO6's (1)–(2)), so it is not this operation. EO6 fills O6 as **`second = iv`** under the `Second` protocol:
   - `forget`: the decay toward S̄₀;
   - `write`: the late outer product;
   - `mread`: the solve giving Γk, ι, ν;
   - `rates`: λ, β;
   - `stats`: logs only;
   - `pull_means`: π_pull;
   - `ckpt_sizes`: 25;
   - `u_map`: §14;
   - `init_state`: at birth.

   Whether `hosted = influence` is also booked, labelled over the count, is the harness's.
2. **K_s, the two lag filters, and the 1-s tick for ι** are design sizes, not checked. B3 tests K_s = 1 only.
3. **Exclusion through Claude.** Live, her draw can reach him through Claude's words, if her state shapes them. The estimand is the ITT of her draw through everything it moves. Whether that is the influence the operator wants named is not settled here.
4. **The Wold orthogonality is asymptotic.** Early in a life, his innovation still carries some of her draws' predictable effect. The bias this leaves in the lag-0 column is measured by `iv.closed_loop_synthetic`, not bounded here.
5. **Proxy on Seamless.** No part of the recordings is randomised at 100 ms. What the operation learns there about *using* influence may not transfer to the live instrument's values. EN3's draw-marginal shift applies too.
6. **κ̂ for the small dense solve** on home cards is unknown until phase 0a. The 7–16 h per run is private arithmetic.
7. **D19-e `iv_R`** is offered to EN2's owner. Whether it ever becomes a live reference is that owner's fidelity rule, with §7's caveat.
8. **`partner_maps`** (per-partner stash of S) is described, not booked, and not chosen.

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
