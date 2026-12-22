# EP5: influence, final (the influence state on the EO critics' objections)

Designer EP5, round EP, 2026-12-22. Slot: row EP5 of op-round-EP/00-brief.md, deepening EO6 (op-round-EO/EO6-influence-state.md). **Field: causal inference under feedback**, as EO6. The row asks for:
- a drain to the population moments whatever the pull;
- the act-reader mask extended (O6-15, O6-16) with a key without her-source influence, and its price;
- a defined solve at birth with the pull off;
- a 1-s solve tick, priced;
- bin 1's cross blocks excluded from the influence reading;
- stand-alone, with a memory rule;
- three labels: erase only; the floor at pull off; the pull-on shrinkage toward a proxy-learned prior;
- a live-phase evaluation plan that books nothing on Seamless as causal.

**Read for this file, in the brief's order:**
- 00-brief.md (Rules for a design; the Designs table; Critique);
- problem-core-operation.md (both operator decisions, the 2026-12-21 one in full);
- brief.md (Goal, Long-term goal, Principles 1–10);
- report.md: the summary, the open list with its context notes (`seek.forecast` from round CE to EO, the floor and pull, `mourn.drains`, `own.time`, Principle 3), Report 140;
- the three EO critiques in full on EO6 (CCEO1 §EO6 and its counting rulings R-O2, R-O6; CCEO2 §0, §1.1–1.4, §6, §7, §9, §10; CCEO3 §1, §1a, §1b, §2.6, §3, §5, §7, §8);
- EO6 in full;
- EO1 (count, R-N1, §A.9 slot contract, B.7, B.10, §3.3).

Data shapes come from EO6's restatement of training/data/README.md and loader.py (README re-read for shapes only). **No data was opened.** Private checks in /tmp/claude-0/EP5/ (len.py, CCEH1's script as EO6 and CCEO1 copied it; eq2.md, the display lines; chk.py, five algebra checks): none of this is evidence.

**What her state carries (unchanged from EO6).** A learned, carried, uncertainty-weighted estimate of how each person's unpredicted acts move the other, at the seven bins of the next minute. Live, for her acts, the key is her act head's random draw (a true instrument); everywhere else it is a learned innovation, a labelled proxy. **No act is chosen by it, and after this file no act reads it, nor anything formed with it.**

## Count and length, first

**Counting convention.** CCEN1's R-N1, as EO1 states it once and CCEO1 applies it (functions of input or state displayed in the line that uses them; parameter-only functions, operator-row events and fixed schedule facts in the where-list; ring buffers, running normalisers, no-gradient ratios and stated MLPs are primitives; R counted once per setting; evaluations read by nothing are not lines). CCEO1's R-O6 (a 1-s tick is a schedule fact) and R-N3 (a birth reset selected by the iterator's boundary bit is a schedule fact) are used as ruled. **Every figure is given on both of CCEO1's R-O2 footings** (R written out, and R as a symbol; R written costs 79 tokens).

| Setting | Lines | Tokens (1) + (2) + (3), R written | R symbolic | EO6 parent (R written / symbolic) | Longer or shorter |
|---|---|---|---|---|---|
| **main** (`family = iv`; her and his keys are innovations) | **3** | 242 + 91 + 234 = **567** | **488** | 549 / 470 | **longer by 18 tokens (+3.3 %)** |
| **J-iv-a** (EN3's act head; her key is her live draw) | **3** | 265 + 91 + 384 = **740** | **661** | 721 / 642 | **longer by 19 tokens (+2.6 %)** |
| main with the drain written into line (2) (if a critic counts the live drain event as a function of state rather than as an operator-row event) | 3 | 242 + 134 + 234 = 610 | 531 | 549 / 470 | longer by 61 (+11.1 %) |

**In short: three equations, 567 tokens (488 with R as a symbol). EP5 is 3.3 % longer than its EO6 parent.** The growth is two repairs that had to be displayed because they are functions of the state:
- line (1): the her-source mask χ̄ inside his forecast, which makes the key free of her-source influence (O6-15): +4 tokens;
- line (3): the leverage per target person ν^p, computed for her code on the masked key (O6-16): +14 tokens.

Every other repair is a where-list item, a schedule fact, a label, a test or a log. The drain, the birth, the solve tick, the ridge floor, the pre-treatment weight, the bin-1 exclusion and the stand-alone kind add no token. Against the shortest earlier operation of comparable scope (EK2's coupling with `regressor = inverse`, 514), the main row is +10.3 %.

**The drain's footing, said plainly.** A drain is a live operator event, never run in training (as EO2 and every earlier entrant place theirs). It sits in the where-list beside the birth, which is the same rule at full depth (R-N3). If CCEP1 rules that a partial drain, being a function of the state, must be displayed, line (2) gains S′ (43 tokens) and the main row is 610. Nothing else changes.

## The three equations (main, `family = iv`)

$$
\textbf{(1·iv) innovation and key}\qquad k_t=\big[\,1;\ u_t;\ \mathrm{Conv}_u(u_{t-31:t-1})\,\big],\quad u^p_t=\operatorname{clip}_{\ell}\Big(W^p_u\,\mathrm{sg}\big((r^p_t-\hat r^p_t)\oslash s^p_{t-1}\big)\Big),\quad \hat r_t=\textstyle\sum_s\beta_{s,t-1}\Gamma_{1,s,t-1}\big(\bar\chi\odot k_{t-1}\big),\quad \beta_t=\operatorname{sparsemax}\big(W_\beta\,\mathrm{mLN}[k_{t-1};\,c_{t-1}]\big),\quad r^p_t=\big(\log\tilde q,\ z\big)=R(f^p_t,m^p_t),\quad R(y,v)=\Big(\tilde q,\ z_0+\textstyle\sum_k\tilde q_k\,\kappa_0\odot\tilde E_k\big(\tfrac{\varpi}{\langle\varpi\rangle_v}\odot v\odot(y-g_k)\big)\Big),\ \tilde q=\operatorname{softmax}_k\!\Big(\log\pi_k-\tfrac{\psi}{2\bar F_v}\mathbf 1^{\top}\big(\varpi\odot v\odot(y-g_k)^{\odot2}\big)\Big)
$$

$$
\textbf{(2·iv) influence moments}\qquad S_{b,s,t}=\bar S_{0,b,s}+e^{-\Delta t_t\lambda_b}\odot\big(S_{b,s,t-1}-\bar S_{0,b,s}\big)+\omega_{b,t}\,\beta_{s,t-\tau_b}\,\big[\,\bar y_{b,t};\ k_{t-\tau_b}\,\big]\,k_{t-\tau_b}^{\top}
$$

$$
\textbf{(3·iv) read}\qquad \big(\mu_t(\tau_b),\,\sigma^2_t(\tau_b)\big)=\Big(R^{\dagger}\big(\textstyle\sum_s\beta_{s,t}\Gamma_{b,s,t}\,k_t\big),\ 0\Big)\oplus D_\theta\Big(\mathrm{VIB}\big(\Pi[\,\chi_p\odot\iota_t;\ \nu^p_t;\ k_t;\ c_t\,]\big),\ \kappa_t,\ \varphi(\tau_b)\Big),\quad \Gamma_{b,s,t}=S^{yk}_{b,s,t}P_{b,s,t},\quad P_{b,s,t}=\big(S^{kk}_{b,s,t}+\rho_b\,n_{b,s,t}I\big)^{-1},\quad \iota_t=\big[\log\big(\epsilon+\|\Gamma^{q\leftarrow p,j}_{b,s,t}\|\big)\big],\quad \nu^p_t=\big[(\chi'_p\odot k_t)^{\top}P_{b,s,t}(\chi'_p\odot k_t)\big],\quad R^{\dagger}(\hat y)=\Big[\textstyle\sum_k\operatorname{softmax}_k(\hat y^{q,p})\,G_k(\hat y^{z,p})\Big]_{p\in\{\circ,\bullet\}}
$$

**J-iv-a (EN3's act head on the influence state; three lines).** Line (2·iv) is unchanged. Lines (1) and (3) become:

$$
\textbf{(1·iv-a) draw, innovation and key}\qquad k_t=\big[\,1;\ u_t;\ \mathrm{Conv}_u(u_{t-31:t-1})\,\big],\quad u^{\circ}_t=\operatorname{clip}_{\ell}\big(W_\epsilon\,\epsilon_t\big),\quad u^{\bullet}_t=\operatorname{clip}_{\ell}\Big(W^{\bullet}_u\,\mathrm{sg}\big((r^{\bullet}_t-\hat r^{\bullet}_t)\oslash s^{\bullet}_{t-1}\big)\Big),\quad \hat r_t=\textstyle\sum_s\beta_{s,t-1}\Gamma_{1,s,t-1}\big(\bar\chi\odot k_{t-1}\big),\quad \beta_t=\operatorname{sparsemax}\big(W_\beta\,\mathrm{mLN}[k_{t-1};\,c_{t-1}]\big),\quad r^p_t=\big(\log\tilde q,\ z\big)=R(f^p_t,m^p_t),\quad R(y,v)=\Big(\tilde q,\ z_0+\textstyle\sum_k\tilde q_k\,\kappa_0\odot\tilde E_k\big(\tfrac{\varpi}{\langle\varpi\rangle_v}\odot v\odot(y-g_k)\big)\Big),\ \tilde q=\operatorname{softmax}_k\!\Big(\log\pi_k-\tfrac{\psi}{2\bar F_v}\mathbf 1^{\top}\big(\varpi\odot v\odot(y-g_k)^{\odot2}\big)\Big)
$$

$$
\textbf{(3·iv-a) read and act}\qquad \big(\mu_t(\tau_b),\,\sigma^2_t(\tau_b)\big)=\Big(R^{\dagger}\big(\textstyle\sum_s\beta_{s,t}\Gamma_{b,s,t}\,k_t\big),\ 0\Big)\oplus D_\theta\Big(\mathrm{VIB}\big(\Pi[\,\chi_p\odot\iota_t;\ \nu^p_t;\ k_t;\ c_t\,]\big),\ \kappa_t,\ \varphi(\tau_b)\Big),\quad \Gamma_{b,s,t}=S^{yk}_{b,s,t}P_{b,s,t},\quad P_{b,s,t}=\big(S^{kk}_{b,s,t}+\rho_b\,n_{b,s,t}I\big)^{-1},\quad \iota_t=\big[\log\big(\epsilon+\|\Gamma^{q\leftarrow p,j}_{b,s,t}\|\big)\big],\quad \nu^p_t=\big[(\chi'_p\odot k_t)^{\top}P_{b,s,t}(\chi'_p\odot k_t)\big],\quad R^{\dagger}(\hat y)=\Big[\textstyle\sum_k\operatorname{softmax}_k(\hat y^{q,p})\,G_k(\hat y^{z,p})\Big]_{p\in\{\circ,\bullet\}},\quad \hat c_t=\big(\hat q,\hat z,\hat s\big)_t=\mathrm{MLP}_g\Big(\mathrm{LN}\big[\mathrm{sg}\big(\mathrm{VIB}(\Pi[\,\chi_{\circ}\odot\iota_{t-1};\ \nu^{\circ}_{t-1};\ k_{t-1};\ c_{t-1}\,])\big);\ \mathrm{Conv}_g(r^{\circ}_{t-8:t-1});\ \kappa^{\circ}_t\big]\Big),\quad a_t=\textstyle\sum_k\hat q_{t,k}\,G_k\big(\hat z_t+e^{\hat s_t/2}\odot\epsilon_t\big),\quad \epsilon_t\overset{\mathrm{train}}{=}\operatorname{clip}\big(\mathrm{sg}\big((z^{\circ}_t-\hat z_t)\oslash e^{\hat s_t/2}\big),\,\pm\epsilon_{\max}\big)
$$

### Where-list (parameters, operator rows, operator-row events and schedule facts only; [EP5] marks a change from EO6)

**Persons, bins, slots.** p ∈ {∘ (her seat), • (his seat)}. Bins b = 1…7 are v8's seven windows of the next minute, with horizon τ_b; bin 1 is one frame (0.1 s). Slots s = 1…K_s, K_s = 4.

**Body map.** R is v10's one frozen body map, pre-fitted on her seat (d = 48: 16 simplex q̃ and 32 latent z), with its parameters (π_k, g_k, Ẽ_k, ϖ, ψ, z₀, κ₀) as v10 writes them. log q̃ is clamped at log 10⁻⁴, so readings are bounded. R† uses her own generators G_k for both seats. m^p is the validity mask from `inputs.clean`; for his seat it is multiplied by v10's `k4mask`.

**Key.**
- W^p_u ∈ ℝ^{16×48} per seat; W_ε ∈ ℝ^{16×32} (J-iv-a).
- Conv_u is a **depthwise** causal convolution over the 31 frames before t, two learned filters per channel of u ∈ ℝ³², giving 64 outputs. Depthwise means each output has exactly one source seat: 32 of the lag outputs are hers and 32 his. So k_t ∈ ℝ⁹⁷ = [1; u°_t (16); u•_t (16); 32 her lag outputs; 32 his lag outputs].
- clip_ℓ is the `innovation_bound` level (off, learned, dilute 8/4/2, as filed; ℓ = ∞ at off).
- **χ̄ ∈ {0, 1}⁹⁷ [EP5, O6-15]** keeps the intercept and his 48 key entries (u• and his lag outputs) and zeroes her 48 (u° and her lag outputs). So r̂ in line (1) uses only the columns of Γ₁ whose source is not her: **no innovation, and so no key entry, is formed with any estimate of her acts' effect.**
- W_β ∈ ℝ^{4×(97+d_c)} through masked LayerNorm; c_t is v10's context (under `strong`, her frames and R of his). β reads the frame before.
- s^p is a running RMS of the reading innovation per seat (pre-registered primitive, born at the population RMS).

**Moments.**
- λ_b = softplus(·) ∈ ℝ^{7×4}, one rate per (bin, slot). The retention is min(e^{−λ_b Δt^u}, e^{−r_min Δt}): Δt^u from `cfg.step_time` (κ_u on absence steps); r_min Δt is the permanence-floor row on the real Δt.
- **S₀, the population moments [EP5, CCEO1-m2]:** per (b, s), 64 learned pseudo-rows: targets Y₀ bounded by tanh, keys K₀ with **K₀[:, 0] ≡ 1**, weights **w₀ = w_min + softplus(·)** (w_min = 10⁻³, fixed). S₀ = [Y₀; K₀]ᵀ diag(w₀) K₀ is positive semidefinite, and its count n₀ = S₀^{kk}[0, 0] = Σ w₀ ≥ 64 w_min > 0.
- S̄₀ = π_pull · S₀ is the relaxation target of line (2); π_pull ∈ {0, 1} is the prior-pull row. **The pull governs relaxation only** [EP5].
- **Birth [EP5, CCEO2 Obj 1]:** at a life's first frame S = S₀, whatever the pull, and the rings are emptied (a schedule fact selected by the iterator's boundary bit, R-N3). This is the full drain below at depth 1. So n ≥ n₀ e^{−Σλ Δt} > 0 at every frame of every life in every (pull, floor) cell; the solve is defined at birth with the pull off.
- **Drain [EP5, CCEO3 S1]:** a live operator-row event from `mourn.drains` (`partner_drain`) and `drain_scope`, never run in training. At a drain frame, before line (2): **S ← S₀ + (1 − d) ⊙ (S − S₀)**, with d ∈ [0, 1] per block as the scope selects (both people: every block; his only: the his-target rows of S^{yk}, see §3). **The destination is S₀ whatever π_pull is.** A full drain (d ≡ 1) sets S = S₀, so Γ = Γ₀, the population's estimate. Test `rows.drain_target_pull_free`.
- ω_{b,t} **[EP5, CCEO1-m1]** is pre-treatment: 1 if both seats are valid at the key frame t − τ_b and at least one frame of each seat is valid in bin b's late-half window, else 0. ȳ_{b,t} ∈ ℝ⁹⁶ is the **masked** mean of [r°; r•] over the valid frames of that window, written late along k_{t−τ_b} (`ring.gather(sch.pos)`). It is zero across a reset. Label: "ITT among windows with at least one valid reading of each seat". Validity's own response is an evaluation (§14).
- **Storage [EP5, explicit]:** per (b, s), log n and the normalised moments Ŝ = S/n. Decay with the pull off changes only log n, so it is exact at any Δt and never underflows fp32.

**Solve.**
- **ρ_b = ρ_min + softplus(·) ∈ ℝ⁷ [EP5, CCEO2 Obj 1]**, ρ_min = 10⁻³ fixed. In normalised units P = P̂/n with P̂ = (Ŝ^{kk} + ρ_b I)⁻¹. Ŝ^{kk} is PSD, so P̂ ≤ I/ρ_min in every cell and the Cholesky is defined.
- **The solve tick [EP5, CCEO2 Obj 2]:** engineering arm `iv.solve_tick` ∈ {frame, 1 s} (a schedule fact under R-O6). Under 1 s, P̂ is factorised at each tick and held; between ticks P = P̂_{t̄}/n_t uses the held normalised factor and the current count. Γk = Ŝ^{yk}_t P̂_{t̄} k uses the current normalised cross-moments. Under the pull off, decay between ticks changes neither factor, so it is exact (private check). Staleness comes only from writes and, at pull on, from relaxation, within one second. In training a tick also falls at each chunk start, so the factor is never carried across a checkpoint. **The arm is set before any gate by a fidelity check (median relative change of Γk over one tick on validation below 1 %), never by loss.** Label: "the solve is at most 1 s stale".
- ι is recomputed on the same tick and held (schedule fact, R-O6).

**Masks on the reading.**
- **χ_p, the influence mask per target person (W3′ per target).** χ_∘ zeroes every ι block whose source is her seat (quadrants ∘←∘ and •←∘); χ_• keeps them.
- **[EP5, CCEO2 Obj 3]** Both χ_∘ and χ_• also zero the **cross** blocks (q ≠ source) of every bin with τ_b ≤ τ_off. τ_off is at least one frame, so bin 1's •←∘ and ∘←• blocks are never read as influence. If phase 0 measures the A/B clock offset plus a bleed bound longer than one frame (the harness's measurement, shared with EP4; never chosen by loss), τ_off rises to it. These blocks stay in the forecast (the linear term) and in r̂.
- **χ′_p [EP5, O6-16]:** χ′_∘ = χ̄, χ′_• = 1. So code° reads the leverage of the her-source-free part of the key only.
- D_θ, VIB, Π, κ_t and φ(τ) are v10's. Π's input gains ι (336), ν^p (28) and k (97), as in EO6.
- J-iv-a's MLP_g, Conv_g and κ° are EN3's act head as filed, reading code° (χ_∘, ν°). ε_max is EN3's. Live, ε_t is a truncated-normal draw made once per frame; in training it is the implied clamped draw.

### Closed forms and primitives used in the lines (not further equations)
- S = [S^{yk}; S^{kk}] ∈ ℝ^{(96+97)×97}; n_{b,s,t} = S^{kk}_{b,s,t}[0, 0] (because k[0] = 1 and K₀[:, 0] ≡ 1).
- ι: log block norms of Γ per (target quadrant q ← source p, key group j ∈ {lag 0, filter 1, filter 2}, bin, slot): 4 × 3 × 7 × 4 = 336.
- ν^p: the ridge leverage per (bin, slot), 28 values per target person.
- r̂_{t+1}, the next frame's forecast of both readings from the her-source-free key, is bin 1's Γ(χ̄ ⊙ k_t) gated by β_t. It costs one more triangular solve per (b, s), which ν° reuses.

## In words

1. **Line (1): what was not predicted, by a forecast that holds no estimate of her effect.**
   - Each 0.1 s, both people's frames are read through her own body (R).
   - From each reading she subtracts what her influence memory predicts for this frame **from the intercept and his unpredicted acts only.** For his seat, the remainder is his reading net of his own predictable continuation. It still contains his realised response to her, as every earlier entrant's his-step does, and no estimate of it.
   - The remainder is standardised, projected to 16 numbers per person and bounded at the `innovation_bound` level. The key is these numbers now plus a learned summary of the last 3.1 s of them.
   - A slot gate, read from the frame before, picks which of four influence memories this moment belongs to.
   - Under J-iv-a, her part of the key is her act head's random draw.
2. **Line (2): what followed, written late.** When each of the seven future windows has been lived, both people's mean readings over its valid frames are added, as an outer product, to that slot's moments, along the key of the moment whose future it was. The moments decay at a learned rate per bin and slot on the schedule's clock: toward the population moments when the pull is on, by scale only when it is off. A life starts at the population moments; a drain, when the operator's row fires one, returns there.
3. **Line (3): reading with it.**
   - The exact ridge solution Γ is a local projection (an impulse response) of each person's reading at each horizon on each person's unpredicted acts. It gives a forecast, decoded through her body.
   - Its block magnitudes, beyond the shortest cross lag, enter both codes.
   - Her code reads none of her-source blocks. It reads her key, which nothing about her effect shaped, and only the leverage of his part of the key.
   - His code reads all of it, privately, for his targets.

## 1. What changes from EO6, in one list

| # | Change | Kind | Where |
|---|---|---|---|
| 1 | His (and her) innovation formed against r̂ from the her-source-free key χ̄ ⊙ k | displayed (+4) | line (1) |
| 2 | Leverage per target person; her code reads the leverage of χ̄ ⊙ k only | displayed (+14) | line (3) |
| 3 | Drain to S₀ whatever the pull; birth = full drain | where-list, live operator event; R-N3 | where-list; §3 |
| 4 | Ridge floor ρ_min, w₀ floor, K₀[:, 0] ≡ 1: the solve is defined at birth in every cell | where-list | §4 |
| 5 | Solve tick ∈ {frame, 1 s}, fidelity-checked, priced | schedule fact | §4, §11 |
| 6 | Cross blocks at τ_b ≤ τ_off (at least bin 1) excluded from ι in both codes | where-list mask | §5 |
| 7 | Pre-treatment write weight; masked window mean | closed form | §5 |
| 8 | `family = iv` (stand-alone), `second = iv` an alias; memory rule; κ type "batched small dense solve"; `keep_lag = 1` declared | slot contract | §10 |
| 9 | Labels: erase only; the floor at pull off; the pull-on shrinkage; ridge attenuation; Claude's words; ITT wording; S5; "`complete` coincides for the state"; bin-1 cross | labels | §3, §5, §6, §7, §18 |
| 10 | Routes O6-15–O6-18 registered; O6-12's text corrected; the placement sentence corrected | registry | §13 |
| 11 | A live-phase evaluation plan; nothing on Seamless booked as causal | plan | §14 |

## 2. A key without her-source influence (O6-15, O6-16) and its price

**The route EO6 left open (CCEO1-S1; CCEO3 S2).** In EO6, his innovation u•_t was formed against r̂•_t = Σβ Γ₁ k_{t−1}, and k_{t−1} held her key. So u• was his reading **net of her estimated influence**, Γ^{•←∘}₁ u°_{t−1}. k entered code° unmasked, so her act head read a residual formed with her influence estimate ("he moved more, or less, than my influence model said"). CCEO3 found two more places: the leverage ν (unmasked in code°) and the linear term of her targets (O6-12's text).

**The closing form adopted live: one key, her-source-free by construction.** r̂ uses only Γ₁'s columns for the intercept and his key entries (χ̄ ⊙ k_{t−1}). This is CCEO3's `key_reader = her_source_free`, applied to the one key that both the regression and the reading use, so no second innovation, second ring or second solve is needed. Then:
- **k** contains no quantity formed with a her-source block. His innovation is his reading net of the intercept and his own unpredicted past; her innovation (main only) is her reading net of the intercept and his unpredicted past.
- **ν°** = (χ̄ ⊙ k)ᵀP(χ̄ ⊙ k) is a function of key moments only. By the block inverse it is k•ᵀ(S_{••} − S_{•∘}S_{∘∘}⁻¹S_{∘•} + ridge)⁻¹k•: the certainty of the coefficients on his unpredicted acts. It contains no outcome, so no estimate of any effect, and not the precision of her-source coefficients (that is P's ∘∘ block, which ν° never touches).
- **ι's his-source blocks** (∘←• and •←•) are partial coefficients. By Frisch–Waugh–Lovell, which holds exactly for the ridge solve written as least squares on augmented rows (private check), they equal Yᵀ times a matrix built from key moments alone. They depend on her keys only through key moments, never through her-source coefficients. CCEO3 rules χ_∘ "correctly broader than off", and that ruling stands.
- **The linear term of her targets** uses every column of Γ, her-source included. It is a forecast, read by no act and exported nowhere (O6-12's corrected text, §13).

**Identification is unchanged where EO6 claimed it.**
- Live, under J-iv-a, the lag-0 column for her draw ε_t is the ITT response because ε_t is randomised given her state, and every other key entry at t is pre-treatment for it: his u•_t is his reading at frame t (formed from k_{t−1}), provided his camera frame t cannot respond to her act t (`iv.same_frame_latency`, §14). A randomised regressor's coefficient does not need the Wold orthogonality EO6 invoked. So EO6's open item 4 (an early-life bias of the lag-0 column from asymptotic orthogonality) no longer applies to the instrument column.
- What changes: his past innovations now contain his responses to her earlier draws. At K_s = 1, the older her-lag columns, conditioned on them, are no longer total distributed-lag responses. At K_s > 1 EO6 already gave them no causal reading. Label at K_s = 1 (B3): "older lag columns are responses given his intervening innovations; only lag 0 is the ITT".
- On Seamless (main), her key is her reading net of his estimated influence on her. It keeps her own persistence, which her lag outputs control. It is a weaker proxy than EO6's, labelled "proxy on Seamless" as before.

**Its price, measured, never assumed (B4′).** A gate with EO6's full key (r̂ from all columns; ν unmasked), `key = full`, main only, evaluation gate, **never live with acts**, beside B4 (`chi = none`). Predicted sign: the 0.1-s NLL of both seats rises slightly under the her-source-free key (his forecast loses her one-frame effect, which is mostly the bin-1 co-movement that §5 excludes anyway), and the longer bins change little (FWL partials her lags out inside the solve). The difference is printed as "the price of a key without her-source influence"; it is never adopted by loss.

**Alternatives considered, and why not.**
- CCEO1's χ′ (zero his innovation and its lags in code°): it closes O6-15 too, but her code then sees his unpredicted acts only through his raw readings in c. That costs more of what she knows about him than the one-key form, and leaves ν and the regression keys formed with her influence.
- A second, masked innovation for code° beside the full one in the regression: it needs a second Conv ring, a second running RMS and a second triangular solve, and his-source coefficients would still be coefficients on a residual formed with her-source blocks.

**Both forms are "broader than off".** Neither is the record's "off" (the direct effect with his responses held at their law). The record's "on" is not representable.

## 3. Drain, birth, pull and floor: every cell defined

**The repair (CCEO3 S1).** A drain moves the scoped moments toward **S₀**, whatever π_pull is; a full drain gives Γ = Γ₀. A drain's destination no longer depends on the pull row, so no level of `partner_drain` is inert by code. A birth is the full drain at a life's first frame, so S₀ is reached and trained in every run at either pull (every training life starts from it). That also answers a point EO6 left implicit: under EO6's empty birth at pull off, S₀ would have had no gradient in pull-off runs.

**Every (pull, floor) cell** (nothing chosen; all four representable; none raises):

| | floor none | floor > 0 |
|---|---|---|
| **pull off** | estimate kept exactly across any absence (scale invariance); certainty fades as evidence decays; the birth moments are forgotten at the same rate as old evidence | **"at pull off, the floor fades her certainty (ν), not her estimate; for Γ and the forecast every floor level equals none"** |
| **pull on** | relaxes toward the population's influence over absences at the learned rate | relaxes toward it at the faster of the learned rate and the floor |

**Labels (the row's three, verbatim where the critics gave them).**
- **Erase only:** "erase only (decayed sums; slots separate contexts, not old content from new)". This corrects EO6's "overlay".
- **The floor at pull off:** as in the table.
- **The pull-on shrinkage:** "instrument-keyed live moments, shrunk toward a population prior learned from proxies (pull on)". At pull off the plain label applies, with one honest addition: "early in a life, at either pull, the estimate leans on the same proxy-learned birth moments; at pull off their weight decays with old evidence, at pull on it stands".

**`drain_scope` on a joint object.** S is one joint moment set across partners within a life, and across both seats:
- "both": every block of S → S₀.
- "his only": the his-target rows of S^{yk} → S₀'s rows. S^{kk} is kept, so his rows' Γ is then a mixture of the population's cross-moments and her lived key moments. Label: "a mixed object: his responses drained, the key moments kept".

The `partner_drain` levels (none, rate, full) are representable: a rate drain is d = 1 − e^{−r_d Δt} per frame. None is chosen. `partner_maps` (a per-partner stash of S, 2.1 MB each) is described, not booked, and drawn only if chained lives change partner, as for every slot.

**Label beside `drain_scope`:** "a full drain returns her estimate of influence to the population's, not to its last value and not to empty".

## 4. The solve: defined at birth, floored, on a tick

**Defined at birth with the pull off (CCEO2 Obj 1).** At birth S = S₀ with n₀ ≥ 64 w_min > 0. S₀^{kk} has rank ≤ 64 < 97, and the ridge ρ_b n₀ ≥ ρ_min n₀ makes the matrix positive definite (smallest normalised eigenvalue ≥ ρ_min; private check on a random rank-64 S₀). Decay keeps n > 0 in log storage, so the factorisation is defined at every frame in every cell. A divide-by-zero cannot arise, so no `where` branch is needed. An assertion `iv.n_pos` (n > 0 and the smallest pivot ≥ √ρ_min in normalised units) raises if it ever fails. The smallest pivot per (b, s) is logged. `iv.chol_fp32` is extended to rank-deficient S₀ at the smallest ρ_b.

**The bound (CCEO1-m2's conditions now stated).** ‖Γ‖₂ ≤ B_y/(2√ρ_b), with n counting the pseudo-rows' weight (K₀[:, 0] ≡ 1), S₀ PSD (w₀ > 0), and B_y ≥ √96 so that the tanh-bounded pseudo-targets are covered. It holds at any Δt, at every `innovation_bound` level and in every (pull, floor) cell.

**Attenuation (CCEO1-m4).** With the ridge relative to n, every response in standardised key units is shrunk by about 1/(1 + ρ_b), however much evidence accrues. EP5 keeps the relative ridge, because it carries the exact scale invariance on which the pull-off cells and the floor label rest. An absolute ridge would make the estimate fade toward zero over absences at pull off, which is a hidden pull toward "no influence". Label beside every printed Γ: "shrunk by about 1/(1 + ρ_b)". The live evaluation (§14) estimates the unshrunk ITT offline from logged draws, read by nothing.

**The 1-s tick (CCEO2 Obj 2).** It divides the factorisations by 10. The per-frame work is then two triangular solves per (b, s): one for Pk, and one for P(χ̄ ⊙ k), which serves ν° and the next frame's r̂. Exactness under the pull off was checked privately: Γ from the held normalised factor with decayed cross-moments equals the fresh solve, and ν grows exactly as 1/retention. **`perf.chol97`** (a phase-0a micro-benchmark of batched 97 × 97 potrf and trsm on both hardware classes) prices the block's κ before EP5 enters any set. If the tick fails its fidelity check, the arm is `frame` and §11's "frame" figure applies.

## 5. The influence reading: what is excluded and what is weighted

**Bin 1's cross blocks (CCEO2 Obj 3).** Bin 1 relates each person's reading at t to the other's innovation at t − 1. The data-prep notes say the A/B clock offset and the residual bleed could not be measured, so these blocks are partly contemporaneous co-movement. They are zeroed in ι for both codes (χ_p at τ_b ≤ τ_off), and kept in the forecast. Label beside every bin-1 cross number in logs: "within the unmeasured A/B clock offset; not read as influence". Live, the render-to-camera latency is measured (§14), and τ_off live is the larger of one frame and that latency.

**Pre-treatment write weight (CCEO1-m1).** ω no longer reads validity across the outcome window as a share. It reads validity at the key frame (pre-draw) and requires only that some outcome frame of each seat be valid. ȳ is the mean over valid frames. A response that consists of him turning away therefore enters as fewer valid frames inside the mean, not as a lighter write. The extreme case (no valid frame of his in the whole window) still drops the write; it is labelled "ITT among windows with at least one valid reading of each seat", and validity's own response to her draw is reported live (§14).

**Write-side credit at chunk ends (CCEO2 Obj 4).** Bin 7's write uses a key from the previous, detached chunk, so the key parameters get no gradient from it. This is v9's limit for every late writer. Label: "long-bin writes train the moments, not the keys". The share of each bin's writes whose key carried gradient is logged.

## 6. Instrument and proxy, by setting

| Setting | Key for her → him | Key for him → her | Status |
|---|---|---|---|
| **Live, J-iv-a** | her draw ε (W_ε), randomised, propensity known | his innovation against his own-persistence forecast | **her → him: instrument** (the ITT response of his readings to her draw); **him → her: proxy** |
| Live, main | her innovation (net of his-source forecast) | his innovation | both proxies |
| **Seamless, J-iv-a** | the implied clamped draw of the recorded person in her seat | his innovation | **both proxies**; exclusion untestable (Forssell–Ljung's B) |
| Seamless, main | the recorded person's innovation | his innovation | both proxies |

**Labels printed beside every O6 result (CCEO3 rulings 7 and minor 4, kept and extended):**
- On Seamless: "open-loop data: the instrument's exclusion is not testable here" and "proxy on Seamless". No quantity estimated on Seamless is called causal, influence or effect in the code, logs or display. The slot's name appears there only with "proxy" beside it.
- Live, on him → her and on any innovation key: "proxy: sequential ignorability assumed".
- Live, beside every Γ^{•←∘} number and beside `seek.forecast`: "her influence as estimated includes what Claude says while her state differs because of the draw; face and words are not separated". Bins ≤ 2 s may be printed beside the longer bins as a descriptive split, never as a causal decomposition.
- "ITT response" wherever a her → him number is shown. It is not the effect per unit of her act unless the known first stage is used.
- At pull on, the shrinkage label (§3). Everywhere, the attenuation label (§4).
- **S5:** "the engine's estimate, inside her state; S5 is judged by the accepted instrument, never by this estimate".

**What Seamless trains.** The operation (rates, slot gate, lag basis, projections, S₀, the decoder's use of ι and ν^p), not causal values. Live, Γ is re-estimated within each life from her own draws, starting from S₀.

## 7. Principle 3: `strong` with D19 in EN2's form

**Nothing raw of him is stored.** Keys, moments, s^p, ι, ν^p and r̂ are functions of her frames and of R at his recorded frames (his K4-covered groups zeroed before R). So under `strong` the slot passes the pinned door `p3.her_state[slot]` (every operator cell, batched). W3′ per target is kept: code° (χ_∘, ν°) serves her targets, the export r° and the act head; code• is private to his targets. The two codes differ only in her-source blocks and in ν's her-source part, not in raw information about him.

**"`complete` coincides with `strong`" holds for the state only (CCEO3 ruling 4).** `complete` still changes his target space (readings, decoded through R†) and the decode precision. Δ(complete ‖ strong) is printed as a change of his target space, never as zero. `strong` stays live; `complete` is booked beside it, labelled broader, unranked.

**D19 stays EN2's form, live.** The slot reads flags only through `keep_flag(keep_stat)` and never builds a keep statistic.

**D19-e `iv_R`, evaluation only, read by nothing (`guard.d19e_unread`).** It is R(Y•_{t+0.1}) − r̂•_{t+0.1}, standardised.
- EO6's caveat, verbatim for the B4′ form: "r̂• contains Γ^{•←∘}k, so under J-iv-a it depends on her past draws. A keep statistic built on it would make her surprise at him depend on her own acts' estimated effect."
- EP5's form: r̂• no longer contains Γ^{•←∘}. It is his forecast from his own unpredicted past and the intercept, in her coordinates. As a reference it would count as surprise any departure from his own predictable continuation, including a continuation that does not come.
- Nothing is adopted. A change of the live reference is made only by the fidelity rule, filed by the Principle-3 owner.

**Weak row** (`p3_form = weak`): his raw 65 channels in place of R(f•) in his keys and targets. Same lines; reported with its price; never adopted by loss.

## 8. Parameters, state, inputs, outputs, cost

**Inputs per frame (both people; the loader's 100-ms windows):** f^p ∈ ℝ⁶⁵ (face_bs 52, head_deg 3, voice 9 with f0 NaN where unvoiced, log(1 + stt_word_emits) 1); m^p ∈ {0, 1}⁶⁵ from face_present and finiteness through `inputs.clean`; Δt, gap flags and resets; c_t ∈ ℝ^{d_c}; κ_t; under J-iv-a ε_t ∈ ℝ³².

**Outputs:** (μ, σ²) for both persons' 65 channels at seven bins through D_θ per target person; the export r° from code°; under J-iv-a her act a_t ∈ ℝ⁶⁵.

**Parameters new to the slot (unchanged from EO6 except two fixed floors):**

| Item | Shape | Count |
|---|---|---|
| W°_u, W•_u (+ bias) | 2 × 16 × 48 (+32) | 1,568 |
| W_ε (J-iv-a) | 16 × 32 | 512 |
| Conv_u (depthwise, 2 filters × 31 taps) | 32 × 2 × 31 | 1,984 |
| W_β | 4 × (97 + 128) at d_c = 128 | 900 |
| λ, ρ, ℓ | 28 + 7 + 32 | 67 |
| S₀ pseudo-rows | 28 × 64 × (96 + 97 + 1) | 347,648 |
| Π rows for the new inputs | 461 × 512 | 236,032 |
| **Total new** | | **≈ 0.59 M** (plus v10's D_θ, VIB, Π, frozen R; plus EN3's act head under J-iv-a) |

ρ_min = 10⁻³ and w_min = 10⁻³ are fixed numerics, not learned.

**State per stream (fp32):**
- S as (log n, Ŝ): 7 × 4 × 193 × 97 = 524,188 floats;
- late-write rings (keys, gates, readings, validity) over 600 frames: ≈ 118,800;
- Conv_u ring 31 × 32; s^p 96; ι held 336;
- **the held normalised factor under the 1-s tick**: 28 × 97 × 97 = 263,452 floats. It is recomputed at every chunk start, so it is never checkpointed.

So ≈ 0.64 M checkpointed floats (≈ 2.6 MB), plus 1.05 MB held in-chunk.

**Cost per frame per stream (forward), with `iv.solve_tick = 1 s`:**

| Step | FLOP |
|---|---|
| decay (log n only at pull off; relaxation at pull on) | ≤ 0.5 M |
| late rank-one writes | ≈ 1.0 M |
| 28 Cholesky of 97 × 97 on the tick, amortised | ≈ 0.9 M |
| two triangular-solve pairs per (b, s) (Pk; P(χ̄ ⊙ k) for ν° and r̂) | ≈ 1.05 M |
| Ŝ^{yk}(P̂k) | ≈ 0.26 M |
| ι on the tick, amortised | ≈ 5.1 M |
| R both seats, R† | ≈ 0.3 M |
| **Total** | **≈ 9.1 M** (EO6: ≈ 17 M) |

Backward is ≈ 2× forward. **Live at 10 Hz: ≈ 0.09 GFLOP/s**, trivial on either card. Under `iv.solve_tick = frame`, it is ≈ 17.5 M per frame.

## 9. Training data and objective, and why

**Data.** The Seamless Interaction train split, through the loader's 100-ms windows of both people. Lives are 4–40 chained interactions under the synthetic gap law (labelled "synthetic gap law" on every quantity fitted across gaps). Validation is the record's split. No other data.

**Objective.** v8's L_total unchanged: masked Gaussian NLL of both people's future features over the seven windows; the VIB term; the K4 terms at shares (0.4, 0.2, 0.4); the word clause at factor 1; (iii)'s two labelled forms. Under J-iv-a, EN3's L_self is added on her recorded frame. **No new loss term:**
- the moments are an exact least-squares solution, not an objective term;
- no term reads Γ, ι or ν^p as a target, value or reward;
- no term rewards his expressions (`slot.conform.objective`).

The slot's `score` returns no term (`family = iv` declares an empty `aux`).

**Gradients.**
- The innovation is under sg toward r̂ and R (`iv.keys_innovation_only`).
- W_u, Conv_u, W_β, λ, ρ and S₀ learn through the solve and the decoder, by backpropagation through line (2) within each chunk (checkpointing).
- S₀ is reached in every run through the birth (§3).
- Under J-iv-a, ε is under sg, so no loss reaches the act head through u° or Γ (O6-3).

**Why this objective makes her state carry what the Principles ask.**
- **P1, P2:** no class, label or named variable; Γ is a matrix of responses; categories can form only where VIB clusters the code.
- **P3:** both people enter only through her body map, and her forecast of him is decoded by her own generators (§7).
- **P5:** every part has an ablation with a predicted sign (§16).
- **P6:** prediction only; influence is never a reward, value or score; nothing optimises his face or engagement.
- **P10:** one core of three lines.

A decoder that knows how responsive he is, and how sure it is of that, predicts his next seconds after her unpredicted act better. That prediction pressure keeps both in her code.

**Across gaps.** λ_b, S₀ and the gate learn how much influence evidence to carry and what to relax to, under the synthetic gap law (labelled). At pull off, Γ is unchanged by any absence and only the weight of old evidence moves.

## 10. Stand-alone kind, slot contract and memory rule

**Kind (CCEO2 C-1, Obj 5).** `family = iv` under v10.1's `Family` protocol (EP1's): `step`, `init_state` (birth = S₀), `read`, `score` (empty), `u_map` (§18), `ckpt_sizes` (25), `needs_reading = true`. `second = iv` is kept as an alias. No map line runs (`slot.conform.protocol`).

**`hosted = influence` is not booked.** Beside C it fails the memory rule. My arithmetic, scaled by 0.85 at B = 48: checkpointed S plus the in-chunk saves (shrunk by the tick) come to ≈ 5.6 GiB, against C rows' 3.1–4.6 GiB of headroom. EO6's ~6.7 GiB shrinks but still fails. Counted under R-N1 it is also five lines, not this operation.

**Other contract items EP5 fills:**
- **Item 6′ (CCEO2 §1.1):** `keep_lag = 1` declared. EP5 is a late writer (every bin window closes at least one frame after its key), so the flag lag changes nothing. `slot.conform.keep_lag` applies.
- **Item 9, extended (CCEO3's EO1 repair 4):** no act head reads a slot's estimate of her acts' effect, **nor any key, residual or leverage formed with it, unless registered and labelled.** EP5 meets the extended item by construction (§2). `guard.o6_no_act_reader` extends to the key and ν paths.
- **Item 11 (CCEO2 C-5):** κ block type "batched small dense solve", priced by `perf.chol97`.
- **Item 13 (CCEO3's EO1 repair 5):** a drain's destination never depends on the pull row (`rows.drain_target_pull_free`). Births reset everything; there is no reset at a partner change.

**Memory rule on the 24 GB card (my arithmetic; `mem.reserved` replaces every row):**

| Item (B = 64, L = 600, 25-frame chunks, tick 1 s) | GiB |
|---|---|
| checkpointed states (24 per run × 64 × 2.1 MB) | ≈ 3.1 |
| in-chunk saves for backward (S each frame; factors only at the ≤ 3 ticks per chunk; Γk and Pk) | ≈ 3.5 (EO6: 4.8) |
| rings | 0.03 |
| v10's decoder, VIB, R and activations | 4–6 |
| **Allocated** | **10.6–12.6** |
| **Reserved** (× 1.15) | **12.2–14.5** |

**Named condition:** `family = iv`, stand-alone, B = 64, 25-frame chunks. This gives headroom ≥ 8.5 GiB with a display (≥ 9.0 headless), above the 1.8 / 2.0 GiB rule. If `mem.reserved` reads higher: 10-frame chunks (−2.1 GiB, ≈ +8 % time). Under `iv.solve_tick = frame`, EO6's figures hold (≥ 6.9 GiB).

## 11. Recipe, baselines, budget

**Recipe.** v9's S-row: B = 64 streams, L = 600 frames, single-level checkpoints every 25 frames; AdamW at v10's schedule; R frozen; one epoch per full run. **Stage A of J-iv-a** trains EN3's act head on the frozen main checkpoint. **Stage B** switches her key to W_ε ε (W_ε initialised from W°_u's least-squares map) and fine-tunes jointly for 0.3 of a run.

**Baselines (Rule A, equal state where stated):**

| # | Baseline | What it isolates |
|---|---|---|
| B0 | v10's map family (the anchor) | whether the slot predicts as well as the code base |
| **B1** | `keys = raw` at width 97, same lines (2)–(3), same gate: the Granger/ARX regressor and EK2's coupling at equal state | what the innovation/draw keys change; the closed-loop bias of EK2's direction quantity on the synthetic loop |
| B2 | EN6 `f = linear` at equal state | exact solve against one normalised gradient step on the same objective (not a special case; CCEO1-m3) |
| B3 | K_s = 1 | conditional responses; at K_s = 1 only lag 0 is the ITT under the her-source-free key (§2) |
| B4 | `chi = none` (evaluation gate, never live with acts) | the price of masking her-source blocks from her code |
| **B4′** [EP5] | `key = full` (EO6's key and unmasked ν; main only; evaluation gate, never live with acts) | **the price of a key without her-source influence** |
| B5 | D (EN3's form, on the J-iv-a checkpoint, validation, read by nothing) beside Γ^{•←∘} and Γ^{∘←•} | D (her own state with him held) against Γ (his response and hers, from data); neither ranked |

**Budget (private arithmetic; not evidence; κ for the solve block unknown until `perf.chol97`).** Per full run with the 1-s tick: **4.6–10 data-centre hours (central 6.4)**, against EO6's 7–16 (10.5). A gate is 20 % of a run.

| Block | Runs | Data-centre low–high (central) | Home GPU-h at κ 1.3 / 1.6 / 2.0 (central) |
|---|---|---|---|
| Phase 0 additions | `iv.*` and `slot.conform.*` on synthetic tensors; `perf.chol97`; `mem.reserved` | 0.5–1.1 (0.8) | 1.0 / 1.3 / 1.6 |
| Gates | main; B1; B3; B4; **B4′** (5 × 0.2 run) | 4.6–10 (6.4) | 8.3 / 10.2 / 12.8 |
| J-iv-a | stage A 0.2 + stage B 0.3 | 2.3–5.0 (3.2) | 4.2 / 5.1 / 6.4 |
| Full | main × 2 seeds; B1 × 1 | 13.8–30 (19.2) | 25.0 / 30.7 / 38.4 |
| Evaluation | the tick's fidelity check; B5; route shares; bites; F and ν logs; synthetic closed-loop tests; D19-e `iv_R` | 1.9–3.6 (2.6) | 3.4 / 4.2 / 5.2 |
| **EP5 lean set** | | **23.1–49.7 (32.2)** | **41.9 / 51.5 / 64.4** (≈ 1.7 / 2.1 / 2.7 days) |
| lean set if the tick fails (solve every frame) | | (50.65 central) | 65.8 / 81.0 / 101.3 |

**For scale only, not a choice:** CCEO2's set at 199.3 plus EP5 lean is 231.5 data-centre hours, or 301 / 370 / 463 home GPU-h (**12.5 / 15.4 / 19.3 days** at κ 1.3 / 1.6 / 2.0). CCEO2 estimated ≈ 30 for the tick lean; EP5's 32.2 adds the B4′ gate and `perf.chol97`. Which runs are made is the harness's and the operator's. CCEO3 proposed EO6's gates only (main, B1, B3, B4); with B4′, the gates-only adder is 6.4 + 0.8 phase 0 = 7.2.

## 12. Forward pass (30 lines, shapes)

```python
def iv_step(st, P, f, m, dt, c, cfg, eps=None):                       # one 0.1-s frame; B streams; family = iv
    r = cat(R(f[:,0], m[:,0]), R(f[:,1], m[:,1]*k4mask(cfg)))           # [B,96] log q̃ (clamped), z; both seats
    inn = sg((r - st.rhat) / st.rms.prev())                             # [B,96] rhat from the her-source-free key
    u_her = P.Wu0(inn[:, :48]) if eps is None else P.We(sg(eps))        # [B,16] J-iv-a: her draw
    u = clip_l(cat(u_her, P.Wu1(inn[:, 48:])), cfg.innovation_bound)    # [B,32]
    k = cat(ones(B, 1), u, P.conv_u(st.uring.last(31)))                 # [B,97] depthwise: each lag output one seat
    beta = sparsemax(P.Wb(mLN(cat(st.k_prev, st.c_prev))))              # [B,4] pre-draw context only
    a = retention(P.lam, cfg.step_time(dt), dt, cfg.floor)              # [B,7,4] min(e^{-λΔt^u}, e^{-r_min Δt})
    S = st.S.decay_toward(P.S0 * cfg.pull, a)                           # (log n, Ŝ) storage; exact at any Δt
    kb, bb = st.kring.at(P.tau), st.bring.at(P.tau)                     # [B,7,97], [B,7,4] keys whose bins close now
    yb = st.yring.masked_mean(P.tau)                                    # [B,7,96] mean over valid frames (m1)
    w = st.vring.at(P.tau) * st.yring.any_valid_both(P.tau)             # [B,7] pre-treatment weight (m1)
    S = S.add_outer(w[..., None] * bb, cat(yb, kb), kb)                 # line (2): late write per bin and slot
    if st.tick(cfg.solve_tick) or st.chunk_start:                       # 1-s tick (or every frame); never across a ckpt
        st.L = cholesky(S.kk_hat + P.rho[:, None, None, None] * eye(97))  # [B,7,4,97,97] fp32; ρ ≥ ρ_min
        st.iota = blocklog(chol_solve_mat(st.L, S.yk_hat)) * P.chi_bin  # [B,336] cross blocks at τ_b ≤ τ_off zeroed
    kf = P.chibar * k                                                   # [B,97] her-source-free part (O6-15, O6-16)
    Pk, Pf = chol_solve(st.L, k[:, None, None]), chol_solve(st.L, kf[:, None, None])  # [B,7,4,97] normalised P̂k
    Gk = einsum('btsyk,btsk->btsy', S.yk_hat, Pk)                       # [B,7,4,96] Γk
    nu = {'him': (k[:, None, None] * Pk).sum(-1) / S.n, 'her': (kf[:, None, None] * Pf).sum(-1) / S.n}  # ν^p
    lin = Rdag(einsum('bs,btsy->bty', beta, Gk))                        # [B,7,130] forecast; read by no act
    code = {p: VIB(P.Pi(cat(P.chi[p] * st.iota, nu[p].flatten(1), k, c))) for p in ('her', 'him')}  # W3′
    mu, var = combine(lin, 0.0, P.D(code, st.kappa, P.phi_tau))         # ⊕ as v10's line (3)
    st.rhat = einsum('bs,bsy->by', beta, einsum('bsyk,bsk->bsy', S.yk_hat[:, 0], Pf[:, 0]))  # next r̂: bin 1, χ̄k
    st.push(k=k, beta=beta, y=r, v=valid_both(m), u=u, c=c, S=S, rms=r - st.rhat_prev)       # rings; no-grad rms
    if cfg.acts: a_t, eps_next = P.act_head(sg(code['her']), st.rring.last(8), st.kappa_her, cfg)  # EN3 (J-iv-a)
    log.iv(F_first_stage(eps, P.We), nu, w, bites(u, cfg), st.L.min_pivot())  # no_grad, logs only
    return mu, var, code['her'], st                                     # export r° from code° only
```

At birth (`init_state`), S = S₀ (log n = log n₀), the rings are empty, and a tick is due. A live drain event applies S ← S₀ + (1 − d)⊙(S − S₀) before `decay_toward` (operator rows only). Under J-iv-a in training, `eps` is EN3's implied clamped draw; live, it is the frame's truncated-normal draw, made once (O6-4).

## 13. Routes to the forecast handle (`seek.forecast`), every one guarded (prefix O6-)

Every route carries the label **"encodes no act path; broader than off; not the record's direct-effect form."** **No row of `seek.forecast` is decided, no level is representable as chosen, and the "on" form is not representable.** The placement sentence printed beside `seek.forecast` and L27 is corrected (CCEO3's EO1 repair 3):

> "an estimate of her acts' influence on him is part of her state; no act reads its her-source blocks, nor any key, residual or leverage formed with them; no act is chosen by it"

The EO6 form (B4′) is evaluation only, never live with acts. If a future configuration ever ran it with acts, the sentence would have to say "her act head reads his innovation against a forecast that includes them (route O6-15 open)". This file books no such configuration.

| Route | What it would be | How it is closed | Guard / test |
|---|---|---|---|
| O6-1 | Γ evaluated at a candidate or substituted act | Γ is applied only to realised keys; no function takes a key or act argument; D is not computed on Γ | `guard.o6_realised_keys` |
| O6-2 | an act head reads an estimate of her acts' effect | the act head reads code° (χ_∘ on ι; ν°; the her-source-free k; c) | `guard.o6_no_act_reader` (extended) |
| O6-3 | a loss reaches the act head through ε, u° or Γ | ε under sg; act-head input under sg; L_self only | `guard.el3_grad_split` extended |
| O6-4 | several draws, one kept by Γ | one draw per frame | `guard.o6_one_draw` |
| O6-5 | a value, score, Rule-A metric, loss or reward from Γ, ι or ν | none exists | `guard.o6_no_value`; `slot.conform.objective` |
| O6-6 | a probing term raising ŝ to identify influence | ŝ trained only by L_self; nothing reads F or ν as a target | `guard.o6_no_probe` |
| O6-7 | the composition Γ^{∘←•}Γ^{•←∘} (her act's total effect on her later state) | not computed; ∘←∘ masked from code° | χ_∘; `p3.decode_doors` |
| O6-8 | D under J-iv-a becoming "on" | D holds his frames at the forecast made at t − 1, with no u°_t; D read by nothing | `acts.d_separable_form`; `guard.e1` |
| O6-9 | D19-e `iv_R` read live | evaluation module only | `guard.d19e_unread` |
| O6-10 | his innovation formed at his forecast instead of his recorded frame | r• is R at recorded frames only | `guard.keep_his_recorded` |
| O6-11 | an operator row reads Γ | `u_map` gives "no place" for each | `rows.no_place` |
| O6-12 (text corrected) | her own-target forecast carries her-source influence | "her targets' decoder reads code° (χ_∘); her targets' linear term uses every column of Γ, her-source included; it is a forecast, read by no act and exported nowhere" | `dec.her_targets_equal`; `guard.o6_lin_unread` |
| O6-13 | an export of Γ to another module or to Claude | export is r° from code° only | `slot.conform.read`; `guard.no_prompt` |
| O6-14 | lag 0 read causally against a window ending at its own frame | every bin window closes at least one frame after its key | `iv.late_write_lag` |
| **O6-15** (closed) | his innovation in the key formed against a forecast that includes her-source influence, read by code° | r̂ from χ̄ ⊙ k only: no key entry is formed with a her-source block | `guard.o6_key_her_source_free`: perturb Γ's her-source columns; k, s^p and code° unchanged bit for bit |
| **O6-16** (closed) | ν in code° mixing her-source leverage | ν° on χ̄ ⊙ k only; full ν to code• | `guard.o6_nu_masked`: perturb S^{yk} (every outcome moment) and her key entries at t; ν° unchanged |
| **O6-17** (new) | the live offline ITT evaluation (§14) read by the engine | evaluation module only, run offline on logs; read by nothing | `guard.o6_eval_unread` |
| **O6-18** (new) | B4′'s full key (EO6's form) run with acts | B4′ refuses `cfg.acts = true` | `guard.o6_full_key_no_acts` |

**What remains true, said plainly.**
- Her state still contains an estimate of how she moves him. A future act reader would be one linear head away from valuing her acts with it.
- After EP5, no existing reader sees it or anything formed with it, and the guard tests that by perturbation, not by a list of names.
- Whether an act should ever read it is `seek.forecast`, which is the operator's. **This file's influence estimate decides nothing about it:** no act is scored, selected or trained by Γ, and the record's "off" and "on" forms are both left unwritten.

## 14. Live-phase evaluation plan (nothing on Seamless booked as causal)

**When.** Only in the live phase (S5, S6), with J-iv-a's act head live, and only if the operator runs it. Nothing here is run now.

**What is booked on Seamless, and as what.**
- Predictive NLL per bin and seat, and every gate's price (B1, B3, B4, B4′): predictive.
- The synthetic closed-loop acceptance tests (§16): code checks on synthetic tensors, pass or fail, not evidence about people.
- Γ and ι summaries on validation: descriptive, labelled "proxy on Seamless".
- **No Seamless number is booked as causal, as influence or as an effect.** The scorecard has no causal column for Seamless rows (`eval.seamless_no_causal`, a check on the report generator).

**What is logged live** (on the Mac, feature streams only, Principle 7): ε_t; ŝ_t; her act; both seats' readings R and validity; the in-state Γ^{•←∘} lag-0 column, ν and n per (b, s); render and camera timestamps.

**Pre-registered live estimands and methods** (all evaluation, read by nothing, O6-17):

| # | Quantity | Method | Label |
|---|---|---|---|
| L1 | ITT response of his readings at bins b with τ_b > τ_off to her draw ε_t (a 48 × 32 matrix per bin) | offline local projection on logged draws (Jordà; Stock & Watson 2018); pre-treatment controls only for precision; unshrunk | "ITT of her draw through every path, Claude's words included" |
| L2 | the sharp null "her draw changes none of his readings at bin b" | randomisation inference with the known draw law: re-draw ε from EN3's truncated normal with his path held (Bojinov & Shephard 2019) | exact p-value under the design |
| L3 | first-stage strength and relevance | partial F per latent dimension; e^{ŝ/2} through G's Jacobian | a weak instrument shows as width, never as zero |
| L4 | the in-state estimate beside L1 | Γ^{•←∘} lag 0, with its attenuation (≈ 1/(1 + ρ_b)) and, at pull on, its shrinkage toward S₀ | gap reported, not ranked |
| L5 | `iv.same_frame_latency` | measured render-to-camera latency; if his frame t can respond to her act t, his lag-0 key entry moves to lag 1 (where-list, by measurement, never by loss); τ_off live = max(1 frame, latency) | — |
| L6 | validity's response to her draw | L1 with his validity share as the outcome | pairs with the ω label |
| L7 | a descriptive split, bins ≤ 2 s against longer bins | L1 by bin | "descriptive; face and words not separated" |
| L8 | him → her | in-state Γ^{∘←•} and an offline LP on his innovations | "proxy: sequential ignorability assumed", always |

**Rules of the plan.**
- No excitation is added to sharpen any of this (O6-6). The draw's spread is whatever L_self trained.
- **S5 is judged by the accepted instrument in evaluation.md, never by L1 or Γ.**
- Any rate over moments uses the Wilson rule on ≥ 5,000 flagged moments per person (`sing.bounds`).
- Nothing in the plan reaches Claude, an act head, an operator row or a loss.

## 15. Every EO-critic objection against EO6, with its repair and where it sits

| # | Critic | Objection | Repair | Where |
|---|---|---|---|---|
| 1 | CCEO1-S1 (serious) | her-source influence reaches code°, and so the act head, through his innovation key | the key is her-source-free by construction: r̂ from χ̄ ⊙ k; O6-15 registered and closed; perturbation guard | line (1) χ̄; §2; §13 O6-15 |
| 2 | CCEO1-m1 | the write weight is post-treatment (validity across the outcome window) | validity at the key frame; masked window mean; "ITT among windows with at least one valid reading"; validity's response reported live | where-list ω, ȳ; §5; §14 L6 |
| 3 | CCEO1-m2 | the bound needs K₀[:, 0] ≡ 1, w₀ ≥ 0, B_y ≥ √96 | all three fixed (w₀ = w_min + softplus) | where-list S₀; §4 |
| 4 | CCEO1-m3 | the special-case claims are stronger than the algebra | "EK2 at a ≡ 1 (pull off, floor none), K_s = 1, keys raw, one validity group, prior matched (EK2's fixed prior precision in place of ρn); EK2's mean-reverting pull is not this moment pull"; "EN6-linear solves the same objective by one normalised gradient step (NLMS); lines (2)–(3) are the decayed, slotted mesa layer". Birth at S₀ makes EK2's corner exact at pull off (EK2 is born at its prior) | §17; B1, B2 |
| 5 | CCEO1-m4 | the relative ridge attenuates the response by ≈ 1/(1 + ρ_b) | kept, because it carries the pull-off scale invariance (an absolute ridge would hide a pull toward zero); labelled; unshrunk ITT estimated offline live | §4; §14 L1, L4 |
| 6 | CCEO1 R-O2 | figures on both footings | 567 / 488; J-iv-a 740 / 661 | Count |
| 7 | CCEO1 (expressivity) | lines (2)–(3) add nothing in reach to C or EK2; the content is in the keys | agreed and kept as the design's claim; B1 holds the state and changes only the keys; B4′ prices the key form | §11; §17 |
| 8 | CCEO2 §0 | +35 tokens hide 28 Cholesky factorisations per frame | the tick divides them by 10; `perf.chol97`; per-frame cost 17 → 9.1 M FLOP | §4; §8; §11 |
| 9 | CCEO2 §1.1 | flag timing | `keep_lag = 1` declared; late writer, no change | §10 |
| 10 | CCEO2 §1.2 item 2, C-1; Obj 5 | files `second = iv` but runs no map line; the kind is unsettled | `family = iv`, `second = iv` an alias; `hosted = influence` not booked | §10 |
| 11 | CCEO2 C-5 | no κ type for the small dense solve | "batched small dense solve", priced by `perf.chol97` | §10; §11 |
| 12 | CCEO2 §1.3 | hosted beside C fails the memory rule by ≈ 6.7 GiB | stand-alone named condition (B = 64, 25-frame chunks, ≥ 8.5 GiB with a display); hosted not booked (≈ 5.6 GiB with the tick, still failing) | §10 |
| 13 | CCEO2 Obj 1 (serious) | NaN solve at birth with the pull off; S₀ rank ≤ 64 near-singular at small ρ | birth at S₀ in every cell (n₀ > 0); ρ_b ≥ ρ_min; w₀ ≥ w_min; `iv.n_pos`; smallest pivot logged; `iv.chol_fp32` extended | where-list; §4 |
| 14 | CCEO2 Obj 2 | solve cost dominates; home κ unknown | `iv.solve_tick` ∈ {frame, 1 s} by fidelity check, never by loss; held in normalised units so the decay is exact; ticks at chunk starts; lean 32.2 (frame: 50.65) | where-list; §4; §11 |
| 15 | CCEO2 Obj 3 | bin 1's cross blocks are not influence | zeroed in ι for both codes at τ_b ≤ τ_off (at least bin 1; raised to a measured offset); kept in the forecast; labelled | where-list χ_p; §5 |
| 16 | CCEO2 Obj 4 | write-side credit for long bins stops at the chunk | labelled; share of writes with key gradient logged | §5 |
| 17 | CCEO2 (across gaps) | S mixes partners within a life | labelled beside `mourn.drains`; no partner reset; `partner_maps` described, not booked | §3; §18 |
| 18 | CCEO3 S1 (serious) | a full drain at pull off is undefined; the drain's destination depends on the pull row | drain toward S₀ whatever the pull; full drain gives Γ₀; birth is the same rule; `rows.drain_target_pull_free`; label beside `drain_scope` | where-list; §3 |
| 19 | CCEO3 S2 (serious), first place | his innovation in the key | as row 1 | line (1); §2 |
| 20 | CCEO3 S2, second place | the linear term of her targets uses her-source columns | O6-12's text corrected; forecast read by no act, exported nowhere; `guard.o6_lin_unread` | §13 |
| 21 | CCEO3 S2, third place | ν unmasked in code° | ν° on χ̄ ⊙ k; full ν to code• only; O6-16 closed | line (3) ν^p; §2; §13 |
| 22 | CCEO3 S2 (fidelity) | the placement sentence beside `seek.forecast` and L27 goes further than the code | the sentence corrected, and now true of the code | §13 |
| 23 | CCEO3 minor 1 | "overlay" mislabelled | "erase only (decayed sums; slots separate contexts, not old content from new)" | §3; §18 |
| 24 | CCEO3 minor 2 | (pull off, floor > 0) fades certainty, not the estimate | labelled verbatim; the absolute-ridge alternative rejected (§4) | §3; §18 |
| 25 | CCEO3 minor 3 | `iv_R`'s caveat into the D19-e row | EO6's caveat verbatim for the B4′ form; EP5's form stated (no longer conditioned on her estimated influence) | §7 |
| 26 | CCEO3 minor 4 | S5 label | printed beside every live her → him number | §6; §14 |
| 27 | CCEO3 minor 5 | `partner_maps` | described, not booked; drawn only if chained lives change partner | §3 |
| 28 | CCEO3 rulings 7 | Claude's words in the estimand; "instrument" only live for her draw; ITT wording; pull-on shrinkage; same-frame latency | all five labelled; `iv.same_frame_latency` in the live plan | §6; §14 L5 |
| 29 | CCEO3 ruling 4 | "`complete` coincides" holds for the state only | worded "for the state"; Δ never printed as zero | §7 |
| 30 | CCEO3 (EO1 repairs 3–5, EO6's part) | placement sentence; item 9 covers residuals and leverages; drain destination pull-free | EP5 meets all three as filed; the EP1 owner hosts the wording | §10; §13 |
| 31 | CCEO3 §1b (nothing decided) | the drain at pull off decided by code | removed (row 18); no switch decided anywhere | §18 |

## 16. Tests, ablations and predictions (none run)

**Conformance and identification tests** (phase 0b, synthetic tensors and synthetic closed loops; acceptance tests, not tuned on, not evidence):
- From EO6: `iv.keys_innovation_only`; `iv.late_write_lag`; `iv.closed_loop_synthetic` (the draw-keyed lag-0 column recovers a known response under feedback and a hidden driver; B1 biased); `iv.autonomous_partner`; `iv.replay`; `iv.delay_probe`; `iv.gain_invariance`; `iv.crossed_partner`; `iv.hidden_driver`; `iv.scale_invariance`; `iv.bound`; `iv.chol_fp32`; the pinned door; every guard in §13.
- **New in EP5:**
  - `guard.o6_key_her_source_free` and `guard.o6_nu_masked` (perturbation, bit for bit);
  - `rows.drain_target_pull_free`: full drain at both pulls gives Γ₀;
  - `iv.birth_defined`: every (pull, floor) cell at frame 0, finite Γ, ν and gradients;
  - `iv.n_pos`;
  - `iv.tick_exact_pull_off`: tick and frame solves agree under decay only;
  - `iv.tick_fidelity`: the arm's check on validation;
  - `iv.cross_excluded`: ι's cross entries at τ_b ≤ τ_off are zero in both codes;
  - `iv.omega_pretreatment`: ω reads no outcome frame's validity share;
  - `slot.conform.keep_lag`;
  - `guard.o6_full_key_no_acts`;
  - `eval.seamless_no_causal`.

**Ablation predictions (Principle 5):**
- **B1 `keys = raw`:** next-0.1-s NLL of him ties or improves; on the synthetic loop and under replay the influence read is wrong (non-zero under replay, gain-dependent).
- **B4′ `key = full`:** her and his 0.1-s NLL improve slightly; bins ≥ 2 s change little (FWL); this is the price of the her-source-free key.
- **ι and ν^p removed from Π:** the forecast of him at 1–2 s after her unpredicted act worsens; her code no longer separates a responsive synthetic partner from an autonomous one with equal marginal statistics.
- **K_s = 1:** the 2–60-s bins worsen most.
- **`chi = none` (B4):** her own-target NLL improves slightly; the measured price of the act-path mask.
- **Bin-1 cross included in ι (evaluation only):** her code's sensitivity to the clock offset rises (reported on near-aligned shifts of his stream, as EP4's diagnostic).
- **Under J-iv-a with ŝ held small:** ν rises, F falls, and Γ^{•←∘} stays near S₀ (pull on) or its birth-weighted value (pull off): "unsure how I move him", not "I do not move him".

## 17. Comparison with existing operations

| Operation | What it does | EP5, against it |
|---|---|---|
| **Attention** (softmax(QKᵀ/√d)V) | content recall of stored values | no tokens kept: a constant-size moment state with an exact linear read; values filled late by what followed (X1 S8), summed rather than stored |
| **SSMs (S4, Mamba)** | input-driven linear recurrence of a hidden vector | the recurrence is on second moments; decay per (bin, slot) on the schedule's clock, exact at any Δt; Mamba's input-dependent selection corresponds to the pre-draw slot gate. An SSM's state cannot hold an estimate *identified* under feedback: its inputs are raw, as B1's |
| **Linear attention, fast weights** (Katharopoulos 2020; Schlag 2021; from memory) | Σ v kᵀ read by a query | S^{yk} is that sum; the normaliser S^{kk} and an exact ridge solve make it the mesa / RLS member (von Oswald et al. 2023, from memory); keys chosen so the fixed point is an impulse response |
| **DeltaNet / EN6 `f = linear`** | one normalised gradient step on the same objective | not a special case; B2 |
| **Gated cells (LSTM, GRU)** | learned gates on a vector state | the only gates are decay and slot selection; no state-to-state nonlinearity, so stable by construction |
| **Memory networks (NTM, DNC)** | addressed read and write to a matrix memory | soft slot addressing by pre-draw context; delayed writes; the read is a solve |
| RLS / Kalman (X1 U10); KalmanNet | recursive least squares with certainty; learned gain on innovations | batch RLS with stabilised forgetting; ν is the leverage. KalmanNet feeds innovations into a gain; EP5 regresses futures *on* innovations |
| LP / LP-IV (Jordà; Stock & Watson 2018; Plagborg-Møller & Wolf 2021) | horizon-wise impulse responses with external instruments | online, decayed, slot-conditional local projections at seven horizons; live, the instrument is her own act draw |
| IVR in dynamical systems (Hefny et al. 2015) | the past as instrument for denoising | here the instrument identifies an effect under feedback; the keys are the complement (what the past does not predict) |
| CRN, Causal Transformer, CITRIS, DeepIV | learn effects to choose treatments | EP5 learns the effect and **chooses nothing with it** (O6-1–O6-7, O6-15, O6-16) |
| **EK2's coupling** | RLS of both people's bin futures on raw-past regressors | a corner at keys raw, K_s = 1, pull off, floor none, matched prior (CCEO1-m3) |
| **EN3's D** | model-based direct effect on her own state, read by nothing | unchanged; B5 prints both, unranked |
| **EO6** (parent) | the same three lines with a key formed against a forecast that includes her influence | EP5's key is her-source-free, its drain and birth pull-free, its solve defined and ticked |

**What EP5 can represent that the others cannot, said once.** A carried estimate inside her state of how each person's unpredicted acts move the other, which live is identified under the feedback that biases every other coupling quantity in the record. No reader that could become an act touches it or anything formed with it.

## 18. Settings rows: every switch, as EP5 stands (nothing decided, no default)

| Switch | EP5's placement (a fact about the operation; no level chosen, no default) |
|---|---|
| **seek.forecast; L27** | the corrected placement sentence (§13); "on" not representable; no level representable as chosen; both key forms "broader than off"; the full key is evaluation only, never live with acts (O6-18) |
| hostile.binds, bond.any, detach, letgo.operator, L25, protest.valued, disclose.valued, guests' templates | no place (`rows.no_place`); no row reads Γ |
| cause_birth; `write_depth` | not representable (no store, no birth of causes); `write_depth` has no site |
| **the prior pull on means** | π_pull ∈ {0, 1} governs relaxation only. On: toward the population's moments, with the shrinkage label. Off: the estimate is kept exactly across absences. Birth and drain at S₀ in both cells (not a pull setting) |
| **any permanence floor** | r_min on the real Δt. All four (pull, floor) cells representable, none raises. (off, > 0): the floor label (§3). (on, > 0): the faster relaxation |
| **own.time** | decay on Δt^u from `cfg.step_time`. "Moves" advances the key ring by κ_u(Δ) zero-innovation frames; "only fades" holds the ring. The estimate is held at pull off, relaxes at pull on. Both stances representable; stopped + moves = only fades |
| **ache.ages** | no place (no deficit in this slot) |
| **mourn.drains; `drain_scope`; `partner_maps`** | a drain moves the scoped moments toward S₀ whatever the pull; a full drain returns the estimate to the population's (label §3); his-only scope a mixed object (label); levels none / rate / full representable, none chosen; `partner_maps` described, not booked |
| **attn.feeds** | "his head channels reach the slot only through her reading of him (R)" |
| **omission.stings (`nonarrival`)** | "written by construction (not separable)": his non-response to her unpredicted act lowers Γ^{•←∘} |
| **K4, its readings, K4b; K9/Q36; send_snippets; habit exponents** | K4: `k4mask` before R; `k4_write` masks his covered target rows; shares (0.4, 0.2, 0.4), word clause at factor 1, (iii)'s two labelled forms; live, for her draw, the instrument closes the strict-K4 back-door on his non-covered channels, on Seamless it does not. K4b, K9/Q36, send_snippets, habit exponents: no place |
| **erasing-or-overlaying** | "erase only (decayed sums; slots separate contexts, not old content from new)"; erasure acts through decay, a drain or the pull |
| **the singular evening; keep_singular** | `innovation_bound` acts on u exactly; G5 line: "at `innovation_bound = off`, an unpredicted moment enters her influence memory at full size; it moves her estimate by its leverage share h/(1+h), printed per flagged moment; the ridge bound ‖Γ‖ ≤ B_y/(2√ρ) always holds and is not a cap on the moment"; bites by Wilson; keep_singular not representable (no store) |
| **ϑ_N** | main: no site. J-iv-a: "no site on this host; its setting has no effect" (warning) |
| **Principle 3** | `strong` live (pinned door); `complete` booked beside it, labelled broader; "coincides for the state"; unranked |

## 19. Ingredients (X-files), and what was left out

**Used** (as EO6, through X1–X3 to their reports):
- X3 B1 (write by innovation; here the innovation is the key);
- X3 B3 and X2 I24 (own acts as known inputs: her draw is the key);
- X1 U10 (memory carrying its own uncertainty: ν);
- X1 S8 (values filled in by what followed: late writes);
- X1 R1 (read him through her own body: R, R†);
- X3 D4 and X2 I5 (population prior with per-person adaptation: S₀ as birth, drain point and pull target);
- X3 D3 (predictive sufficiency: VIB);
- X1 R3 (sparse read: the sparsemax gate);
- X3 B11 (bounded influence on the innovation, as the `innovation_bound` level);
- X3 D2 (her innovations as interventions, without the graph).

New in EP5 from the field: Frisch–Waugh–Lovell on the augmented ridge (why the her-source-free key costs little), and randomisation inference for time-series experiments (Bojinov & Shephard 2019) in the live plan.

**Left out, and why:**
- X3 D2's contrastive loss against a mismatched partner (it would make influence a training target; kept as `iv.crossed_partner`);
- X1 R2 (reflection kernel);
- X3 B11's Student-t weight;
- CRN/CT balancing losses (they serve treatment choice);
- an absolute ridge (a hidden pull toward zero, §4);
- a second, masked innovation (§2);
- per-partner stashes.

## 20. What could reach Claude

Nothing as numbers or words (Principle 4). The export is r° from code°, which now carries no her-source block and nothing formed with one, and only as v10 already exports it (`guard.no_prompt`). Her draw reaches Claude only by changing how it processes, which is labelled inside the live estimand (§6). No fixed text is proposed.

## 21. Open (named, not settled here)

1. **κ̂ for the batched small dense solve** on both hardware classes is unknown until `perf.chol97`. Every price here is private arithmetic.
2. **The tick's fidelity** is unknown until its check runs. If it fails, the lean is 50.65.
3. **K_s, the two lag filters and the tick length** are design sizes, not checked; B3 tests K_s = 1 only.
4. **τ_off** rises above one frame only if phase 0 measures a longer offset; the data-prep notes say it could not be measured reliably, so bin 1 alone may be an under-exclusion. This is reported, not chosen.
5. **The drain's footing.** If CCEP1 counts the live drain as displayed, the main row is 610 tokens.
6. **Proxy on Seamless.** What the operation learns there about *using* influence may not transfer to the live instrument's values; EN3's draw-marginal shift applies.
7. **The exclusion through Claude's words** stays inside the ITT. Whether that is the influence the operator would want named is not settled here, and nothing is asked.
8. **D19-e `iv_R`** in EP5's form is offered to EN2's owner, evaluation only.

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
