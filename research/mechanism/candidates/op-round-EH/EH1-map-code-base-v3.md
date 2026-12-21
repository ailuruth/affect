# EH1: the map code base v3, frozen

## Count and length, first

- **Count: three display lines and three assignments in every setting, write form and flag.** That is the same as EG1. No setting gains a line.
  - **Convention:** CCEB1's, as kept by CCEC1–CCEG1:
    - a linear map followed by one named primitive is a projection;
    - a stated MLP, a convolution, a cumulative sum, a histogram count or a ring buffer is a primitive;
    - a recurrence, or a selection that changes state, is an equation;
    - a line that assigns two stored variables by two rules counts twice, and one rule on a stacked state counts once;
    - underbraced sub-expressions that are not stored are accepted;
    - a per-setting table of closed forms counts as part of its line (CCEG1).
  - Each hosted setting (cause, vol, td, td-C, vol × td) is its own three lines. None is added to another.
  - **The percentile trackers are now state in `MapCore`'s state dict** (CCEG2 H2). They carry no gradient and sit outside the three lines, as EG5's clock and γ̄ do. CCEG1 ruled them a primitive in round EG (count 3). The population-table fallback is kept for a critic who rules otherwise.
- **Longer or shorter than EG1.** Every display line was counted with one script, applied to EG1's and EH1's LaTeX alike: commands and single symbols are counted; braces, spacing, sizing and equation labels are dropped (/tmp/claude-0/EH1/len.py; compare only within it).

  | Line set | EG1 | EH1 | Change |
  |---|---|---|---|
  | S: (1S), (2S), (3) | 246 | 246 | **identical** |
  | C: (1C), (2C), (3) | 296 | 296 | **identical** |
  | cause: (1·c)–(3·c) | 246 (EF4's form with EG2's options) | 270 (EG2's lines, with the carry in log form) | **+10 %** (+2.7 % against EG2's own 263) |
  | vol: (1·v)–(3·v) | 238 (EF5 with interim repairs) | 247 (EG4's lines, with the bracket's centre c_ℓ) | **+4 %** (+0.4 % against EG4's 246) |
  | td (spread): (1·t)–(3·t) | 236 | 236 | **identical** (where-list: EG3-V's surprise) |
  | td-C: (1·tC)–(3·tC) | 182 | 182 | **identical** (where-list: EG3-C's evidence and surprise, one `td_evidence`) |
  | **vol × td**: (1·tA)–(3·tA) | refused in EG1 | 284 | **new setting.** Against EG3-A as EG3 wrote it, with its table row (317): −10 % |
  | **All six shared line sets** | 1,444 | 1,477 | **+2.3 %** |

- **In short: the lines EG1 owns (S, C and the read) are unchanged.** All the growth is in the hosted settings, where the deepened files' forms (EG2, EG4) replace EG1's interim forms. The where-list grows by four items net (§"What changes", below).

---

## The three equations

**One code base, one step.** A setting chooses:
- the second state: `second = size | cert | cause | vol | spread`;
- the target: `target = lived | td`;
- the rows: `rows = bins | discounts`;
- for size and cert, the write form: `write_form = delta | slot`.

Each supported combination is three display lines and three assignments. The flags `store` and `hold`, and the write context, change only definitions, as in EF1 and EG1.

**Writers** (per row; J per bin and step):
- store off: the two seats' pooled closing moments (J = 2);
- store on: plus 2R replayed records (J = 2 + 2R = 10);
- under `target = td`: the writer of seat r is its previous moment t − 1 (J = 2, no ring).

### Setting S: size decides (EF1's lines, unchanged)

$$
\textbf{(1S) map}\qquad M_t \;=\; \underbrace{W_0+\gamma_t\odot(M_{t-1}-W_0-S_{t-1})+\alpha_t\odot S_{t-1}}_{\bar M_t}\;+\;\underbrace{\sum_{i}\operatorname{diag}\!\Big(\beta^i_t\odot m^i_t\odot\big[\,y^i_t-(\bar M_t\odot A^i_t)\,\mathbf 1_K\big]\Big)\,\hat A^i_t}_{U_t}
$$

$$
\textbf{(2S) elastic part}\qquad S_t \;=\; \operatorname{clip}\!\big(\sigma_t\odot S_{t-1}+U_t,\;-\tau,\;\tau\big)
$$

With `write_form = slot`, U_t takes its per-slot form, Σ_i (diag(β^i ⊙ m^i) Â^i) ⊙ (y^i 𝟏ᵀ − M̄_t).

### Setting C: certainty decides (EG1's lines, unchanged)

$$
\textbf{(1C) map}\qquad M_t \;=\; \underbrace{W_0+\frac{\rho_t\odot\Lambda_{t-1}}{\underbrace{\rho_t\odot\Lambda_{t-1}+(1-\rho_t)\odot\Lambda_0}_{\bar\Lambda_t}}\odot(M_{t-1}-W_0)}_{\bar M_t}\;+\;\bar\Sigma_t\odot\Big[\mathbf A_t^{\top}\,\underbrace{\big(I_J+\Pi_t\,\mathbf A_t\,\mathrm{diag}(\bar\Sigma_t)\,\mathbf A_t^{\top}\big)^{-1}\Pi_t}_{G_t}\,\big(\mathbf y_t-\mathbf A_t\bar M_t\big)\Big]_{\text{row by row}}
$$

$$
\textbf{(2C) certainty}\qquad \Lambda_{t,j} \;=\; \bar\Lambda_{t,j}\;+\;\check{\mathbf a}_{t,j}^{\top}\,\big(I_J+\Pi_t\,\mathbf A_t\,\mathrm{diag}(\bar\Sigma^{(-j)}_t)\,\mathbf A_t^{\top}\big)^{-1}\Pi_t\,\check{\mathbf a}_{t,j}\qquad\text{(row by row; } \bar\Sigma^{(-j)}=\bar\Sigma \text{ with entry } j \text{ set to } 0\text{)}
$$

With `write_form = slot`, EF1's per-slot forms are unchanged:
- Λ_t = Λ̄_t + Σ_i diag(π^i) Ǎ^i;
- M_t = M̄_t + Λ_t^{⊙−1} ⊙ Σ_i (diag(π^i) Ǎ^i) ⊙ (y^i 𝟏ᵀ − M̄_t).

### Line (3), the read (shared by S and C, both write forms and both store settings)

$$
\textbf{(3) read}\qquad \big(\mu^r_t(\tau),\,\sigma^{2\,r}_t(\tau)\big) \;=\; \big(L\,G_\tau\,o^r_t,\ (L\,G_\tau)^{\odot2}\,v^r_t\big)\;\oplus\;D_\theta\Big(\mathrm{VIB}\big(\Pi[\,o^r_t;\ \varrho^r_t;\ M_t q^r_t;\ \bar\kappa^r_t;\ c^r_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big),\quad \underbrace{\big(o^r_t,\ v^r_t+o^{r\,\odot2}_t\big)=\textstyle\sum_{i\in\{0\}\cup\mathcal R^r_t}\operatorname{softmax}_i\big(s^r_{i,t}\big)\,\big(V^r_{i,t},\ V^{r\,\odot2}_{i,t}+\hat\Sigma^r_{i,t}\big)}_{\text{per block } b}
$$

- Item 0 is the second state's read at the seat's present key.
- Items in 𝓡 are stored records (store on). With the store off, 𝓡 = ∅, and the line is EE1's line (3) exactly.

### Hosted settings (each its own three lines; the deepening slots EH2–EH5 own their values)

**`second = cause`** (EG2's lines; state η = (Λ, H) on P′ = 910 + 64 rows; `key = posterior`). The carry is held as a **log-posterior** ℓ = log a (CCEG1 EG2-S1). The line is EG2's, with log-softmax in place of softmax.

$$
\textbf{(1·c) cause}\qquad \ell^r_{i,h}\;=\;\operatorname{log\,softmax}_j\!\Big(\ell^r_{i,h-1,j}\;-\;\tfrac12\textstyle\sum_{p}O^r_{i,h,p}\big[\tilde\Lambda_{pj}\,(y^r_{i,h,p}-M_{pj})^2-\log\tilde\Lambda_{pj}\big]\Big),\qquad \ell^r_{i,-1,j}=\log\big(\tilde n_j+\tfrac{\alpha_i}{K}\big)
$$

$$
\textbf{(2·c) write}\qquad \eta_t\;=\;\rho_t\odot\eta_{t-1}+(1-\rho_t)\odot\eta_0\;+\;\textstyle\sum_{r}\sum_{h}\sum_{i\in\mathcal C^r_{t,h}}\big(\pi^r_{i,h}\odot(\mathbf 1,\;y^r_{i,h})\big)\otimes e^{\ell^r_{i,h}}
$$

$$
\textbf{(3·c) read}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=\Big(L G_\tau M_tq^r_t,\;(LG_\tau)^{\odot2}\big[(\tilde\Lambda_t^{\odot-1}+M_t^{\odot2})\,q^r_t-(M_tq^r_t)^{\odot2}\big]\Big)\oplus D_\theta\Big(\mathrm{VIB}\big(\Pi[M_tq^r_t;\,\tilde\Lambda_t^{\odot-1}q^r_t;\,M_t^{\odot2}q^r_t;\,c^r_t]\big),\kappa_t,\varphi(\tau)\Big),\quad q^r_t=e^{\ell^r_{t,0}}\big|_{O=O_{\rm ctx}}
$$

**`second = vol`** (EG4's lines; state (M, A); `write_form = slot`). The only change from EG4 is the bracket's centre c_ℓ: 1 at "off", which is EG4's line exactly, and the level-consistent constant at the other levels (CCEG1 EG4-S1). Its values are EH5's.

$$
\textbf{(1·v) content}\qquad M_t=\underbrace{W_0+e^{-\Delta t_t\,e^{A_{t-1}}\oslash 2S_0}\odot\big(M_{t-1}-W_0\big)}_{\bar M_t}\;+\;\sum_r \mathcal N_r\Big[\varsigma^r_t\odot\kappa\big(\underbrace{e^{\bar A_t+u^r_{i}}\odot\tau^r_{i}\odot\pi^r_t\odot K^r_t}_{X^r_t}\big)\Big]\odot\big(Y^r_t\mathbf 1^\top-\bar M_t\big)
$$

$$
\textbf{(2·v) changeability}\qquad A_t=\operatorname{floor}_{\mathcal A}\Big(\underbrace{A_0+e^{-\Delta t_t\,r_A}\odot(A_{t-1}-A_0)}_{\bar A_t}\;+\;\sum_r \mu^r_{i}\odot\kappa\big(X^r_t\big)^{\odot 2}\odot\Big[\big(\varsigma^r_t\odot Z^r_t\big)^{\odot2}-c_\ell\Big]\Big)
$$

$$
\textbf{(3·v) read}\qquad \big(\mu^r_t(\tau),\ \sigma^{2\,r}_t(\tau)\big)=\Big(L\,G_\tau\,M_tk^r_t,\ (L\,G_\tau)^{\odot2}\,(P^+_t+V_t)\,k^r_t\Big)\;\oplus\;D_\theta\Big(\mathrm{VIB}\big(\Pi[\,M_tk^r_t;\ P^+_tk^r_t;\ V_tk^r_t;\ M_tq^r_t;\ c^r_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big)
$$

**`target = td`, `rows = discounts`, `second = spread`** (EF6's lines, kept as EG1 displays them; the where-list is EG3-V's):

$$
\textbf{(1·t) map}\qquad M_t=W_0+\rho_t\odot(M_{t-1}-W_0)+\textstyle\sum_{r}\big(a^r_{t-1}\,\hat e^{r\top}_{t-1}\big)\odot\Big(\big[(1-\gamma_t)\odot f^r_t+\gamma_t\odot\bar M_tk^r_t\big]\mathbf 1_K^{\top}-\bar M_t\Big)
$$

$$
\textbf{(2·t) spread}\qquad V_t=V_0+\rho_t\odot(V_{t-1}-V_0)+\textstyle\sum_{r}\big(a^r_{t-1}\,\hat e^{r\top}_{t-1}\big)\odot\Big(\big[\,\delta^r_t\odot\delta^r_t+\gamma_t\odot\gamma_t\odot\bar V_tk^r_t\,\big]\mathbf 1_K^{\top}-\bar V_t\Big),\qquad \delta^r_t=y^r_t-\bar M_tk^r_{t-1}
$$

$$
\textbf{(3·t) read}\qquad\big(\mu^r_t(\tau),\,\sigma^{2\,r}_t(\tau)\big)=\big(L\,A(\tau)\,M_tk^r_t,\ (L\odot L)\,B(\tau)\,V_tk^r_t\big)\;\oplus\;D_\theta\Big(\mathrm{VIB}\big(\Pi[\,M_tk^r_t;\ V_tk^r_t;\ M_tq^r_t;\ c^r_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big)
$$

**`target = td`, `rows = discounts`, `second = cert`, `write_form = slot`** (td-C = EG3-C; state (M, Λ); no ring). The lines are EG1's. **The where-list is EG3-C's,** through one function, `td_evidence` (CCEG1 EG1-m2, EG3-m1; CCEG2 EG1-minor 5, EG3-S1):

$$
\textbf{(1·tC)}\qquad M_t=\bar M_t+\Lambda_t^{\odot-1}\odot\textstyle\sum_{r}\big(\pi^r_t\,\check k^{r\top}_{t-1}\big)\odot\Big(\big[(1-\gamma_t)\odot f^r_t+\gamma_t\odot\bar M_tk^r_t\big]\mathbf 1_K^{\top}-\bar M_t\Big)
\qquad\qquad
\textbf{(2·tC)}\qquad \Lambda_t=\bar\Lambda_t+\textstyle\sum_{r}\pi^r_t\,\check k^{r\top}_{t-1}
$$

$$
\textbf{(3·tC)}\qquad\big(\mu^r_t(\tau),\,\sigma^{2\,r}_t(\tau)\big)=\big(L\,A(\tau)\,M_tk^r_t,\ (L\odot L)\,B(\tau)\,\Lambda_t^{\odot-1}(k^r_t\odot k^r_t)\big)\;\oplus\;D_\theta\Big(\mathrm{VIB}\big(\Pi[\,M_tk^r_t;\ \Lambda_t^{\odot-1}(k^r_t\odot k^r_t);\ M_tq^r_t;\ c^r_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big)
$$

with, from `td_evidence`:
- **π^r_t = m^r φ^TD ς^r ⊘ ω^r_{t−1}**, where φ^TD = 1 − γ (`td_clock = fresh`, EG3's first arm) or 1 (`step`, the arm);
- **predicted Var(δ^r_t) = Σ_j Σ̄_{t,j} (k^r_{t−1,j} − γ k^r_{t,j})² + (1 − γ²) ⊙ ω^r_{t−1}**, with Σ̄ = (1 − ℍ) ⊘ Λ̄ and ω ≥ ω_min on the return scale;
- M̄_t = W₀ + ρΛ_{t−1} ⊘ Λ̄_t ⊙ (M_{t−1} − W₀), as in C.

EG1's form π = mς ⊘ (ω + γ²v) is retired. It had no evidence clock (CCEG1 EG1-m2).

**`target = td`, `rows = discounts`, `second = vol`** (vol × td = EG3-A; **new as a supported setting**; CCEG1 EG1-m4; CCEG2 EG1-minor 5). Three assignments: M, A and the read. A replaces V; it is not added to it.

$$
\textbf{(1·tA)}\qquad M_t=\underbrace{W_0+e^{-\Delta t_t\,e^{A_{t-1}}\oslash 2S_0}\odot(M_{t-1}-W_0)}_{\bar M_t}+\textstyle\sum_{r}\mathcal N_r\big[\hat e^r_{t-1}\odot\varsigma^r_t\,\kappa\big(e^{\bar A_t+u^r_{t-1}}\Delta t_t\,\pi^r_t\big)\big]\odot\Big(\big[(1-\gamma_t)\odot f^r_t+\gamma_t\odot\bar M_tk^r_t\big]\mathbf 1_K^{\top}-\bar M_t\Big)
$$

$$
\textbf{(2·tA)}\qquad A_t=\operatorname{floor}_{\mathcal A}\Big(A_0+e^{-\Delta t_t r_A}\odot(A_{t-1}-A_0)+\textstyle\sum_r\mu^r_{t-1}\odot\kappa^{r\,\odot2}_t\odot\big(m^r_t\,\hat e^{r\top}_{t-1}\big)\odot\big[(\varsigma^r_t\odot Z^r_t)^{\odot2}-c_\ell\big]\Big)
$$

$$
\textbf{(3·tA)}\qquad\big(\mu^r_t(\tau),\,\sigma^{2\,r}_t(\tau)\big)=\big(L\,A(\tau)\,M_tk^r_t,\ (L\odot L)\,B(\tau)\,(V_t+P_t)(k^r_t\odot k^r_t)\big)\;\oplus\;D_\theta\Big(\mathrm{VIB}\big(\Pi[\,M_tk^r_t;\ (V_t+P_t)(k^r_t\odot k^r_t);\ M_tq^r_t;\ c^r_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big)
$$

The where-list for vol × td:
- π = m ⊘ ((1 − γ²) ⊙ ω) is the TD pseudo-observation's precision;
- Z = (y − M̄_j)√((1 − κ_j)π_j) per entry;
- V_t = S₀ ⊙ (1 − e^{−e^{A_t}τ_h ⊘ S₀}) is the OU drift over the discount's time constant;
- P_t = κ ⊘ π is the steady-state posterior term;
- the eligibility is m ê_{t−1}, one step;
- u's per-slot bias is initialised at log(K/support).

These are EG3 §5.6's forms. The read's weights k ⊙ k are EG3's. EG4's `slot_var = mixture` (weights k) is the arm (§14.8).

**Reserved, not supported until EH3's module and tests land:** `second = cause, target = td` (causes of discounted futures, CCEG1 join 5). Under TD each moment has one closing, so line (1·c) needs no carry. It enters through the same interface (§2.6), and it raises at construction until then.

### What changes from EG1 in the objects and the where-list

EG1's layout, objects and where-list are kept. Only the items below change or enter.

1. **The birth context is the record, by default** (CCEG2 S2, H1). Each ring record stores the moment's own contexts at birth: c_{s} under D172, and c_{w,s} beside it under a strict K4 reading (fp16, 512 per seat each).
   - **At closing, every key logit and every per-moment weight logit is recomputed from the stored context with the current head weights.** This covers S's a_ρ and a_π, C's a_ω, cause's code, new-cause logit and a_ω, and vol's ω, μ and u.
   - The context is still the moment's birth context, so nothing it computes has seen any frame of the moment's target. G1 holds as in EG1 (T40).
   - The head weights now get gradient from every closing, including the far bins that close in a later chunk. Within a chunk, the MLP gets it too, as before.
   - EG1's stored weight logits are kept as a field for live use and for parity. Live, the weights are frozen, so the stored and recomputed logits are equal (T49′).
   - EG1's form, logits only, survives as the gate arm `record_ctx = logits`.
2. **B = 𝐀 diag(Σ̄) 𝐀ᵀ is built in fp64 from fp64 inputs on every row with J_eff > 2** (CCEG1 EG1-S1; CCEG2 S1). Σ̄ and 𝐀 are cast to fp64 **before** the contraction. Then B, q and the Σ̄_j in the subtraction are the same fp64 numbers, and identity 2's error bound holds as stated (identity 9).
3. **J_eff is decided per row, not per batch** (CCEG2 minor 1). A row on which no replay carries evidence takes `kalman2` + `cert_inc2` (fp32 closed forms), bit for bit the store-off step. The other rows are packed and solved by fp64 LU (§2.5).
4. **`cert_inc2` runs under autograd inside a per-step checkpoint** (CCEG2 minor 2). EG1's hand-written backward is removed. The O(s²) algorithm adds only non-negative terms (identity 10).
5. **Inactive writers in the LU fallback enter at first order** (CCEG1 EG1-m5). In `chol_active`, a writer with π_i ≤ 10⁻¹⁵ · max π contributes G_ii = π_i and nothing off the diagonal. That matches the exact gain's value and derivative up to O(π_i²) (identity 11). There is no 1/π of a tiny number.
6. **The levels κ_k and κ_h come from trackers that are state** (CCEG2 H2):
   - one `Pct` histogram per stream × statistic × row group;
   - 128 log bins over [10⁻⁴, 10⁴];
   - reset at a life's start;
   - **read at t from the histogram as it stood after t − 1**;
   - a level active only after at least 10/(1 − p) samples at its percentile p;
   - no gradient;
   - inside the live parity tests (§2.7).
7. **Hold's tracker runs over touched, unheld, pre-write entries** (CCEG1 EG1-m5; CCEG3 m1). Held entries never enter the population that sets κ_h, so the level cannot ratchet up with the held set.
8. **`hold_stat` ∈ {deviation, certainty}** is a keep sub-row in C (CCEG1 EG1-m5):
   - deviation: |M_{t−1} − W₀|, EG1's;
   - certainty: Λ_{t−1} − Λ₀, the certainty gained, in the setting's own units.
   - It is drawn ½ / ½ where hold is on, with no default (§8). S and the hosted settings keep deviation.
9. **`td_evidence`** is one function shared with EG3-C's module: π, φ^TD and the predicted Var(δ) as displayed above (TT30, TT32).
10. **`td_stat` ∈ {whole, fresh}** is the td family's surprise statistic (CCEG1 EG3-S1). Both are hosted behind one interface method:
    - whole: z² = δ²/Var(δ), as EG3 wrote it;
    - fresh: z_f² = (f − M̄_h k_t)²/ŝ²_h, on the fresh part's per-frame scale.
    - **EH4 owns which is the form.** EH1 neither chooses nor tunes it (TT31).
11. **c_ℓ, the centre of the squared volatility bracket at each singular-evening level** (CCEG1 EG4-S1; CCEG3's binding repair):
    - at "off", c = 1: the squared form, unchanged;
    - at a dilute level ℓ, c_ℓ = E[min(Z², ℓ²)] for Z ~ N(0, 1);
    - at "learned", c = E[(ς(Z)Z)²] at the learned ν, by quadrature without gradient.
    - A robust (log1p) form is allowed only at dilute levels, as EH5 decides. EH5's values bind.

**Standard primitives used by name:** EG1's list, plus three items:
- a per-step activation checkpoint;
- a padded row bucket (pack, solve, scatter);
- the `Pct` histogram (a count per bin, read by cumulative sum and linear interpolation).

### Identities behind the lines (each pinned by a unit test, §2.7)

EG1's identities 1–8 hold unchanged:
1. the gain without a square root;
2. the additive certainty line, with its J = 2 closed form through Lagrange and Cauchy–Binet;
3. off is off;
4. hold units;
5. what (1C)/(2C) are;
6. the ceiling;
7. hulls;
8. G2's value.

All of them were re-derived by CCEG1 and CCEG2. Added:

9. **The J > 2 increment is exact only when B and Σ̄_j are the same numbers** (CCEG1 EG1-S1, with its algebra).
   - x_j = q_j/(1 − Σ̄_j q_j) uses B = B^{(−j)} + Σ̄_j a_j a_jᵀ.
   - If B is rounded in fp32, Bp = B(1 + e) with |e| ≈ 6·10⁻⁸. One writer then dominates a slot whose other key slots carry no prior variance, for example held or very certain slots, so b′ = 0. There, 1 − Σ̄_j q̃ = (1 + πΣ̄a²e)/(1 + πΣ̄a²(1 + e)), and the increment is off by a factor of about 1 + πΣ̄a²e.
   - With Σ̄ and 𝐀 cast to fp64 first, e ≈ 10⁻¹⁶. The residual relative error is about 10⁻¹⁶ · πΣ̄ · cond(I + ΠB), which is ≤ 10⁻⁷ at the largest evidence any level produces (n/ω_min = 10⁸).
   - **Private check** (chk_a2.py; not evidence). Dominant writer split over slot 0 and a held slot, 300 cases per value:

     | πΣ̄a² | B built in fp32 (EG1 as coded) | B built in fp64 |
     |---|---|---|
     | 10⁴ | worst relative error 8.7·10⁻⁴ | 6.5·10⁻¹² |
     | 10⁶ | 9.7·10⁻² | 6.7·10⁻¹⁰ |
     | 10⁷ | 14×, and one negative increment | 9.7·10⁻⁹ |
     | 10⁸ | 112×, and **negative in 105 of 300 cases** | 6.9·10⁻⁸ |

     With one-hot dominant keys (chk.py (a)) the fp32 build is harmless (≤ 2.5·10⁻⁷), because Σ̄ · 1 · 1 is exact. So the defect bites on fractional keys next to held or very certain slots, which is exactly the keep-and-hold regime.
10. **The exclusive Cauchy–Binet sum in O(s²) with additions only** (CCEG2 minor 2).
    - (2C) at J = 2 needs, for each slot j of the union support, S_j = Σ_{k<l; k,l≠j} Q_kl with Q_kl = Σ̄_kΣ̄_l(a_{0k}a_{1l} − a_{0l}a_{1k})² ≥ 0.
    - Subtracting the pairs that contain j from the total would reintroduce cancellation. Instead, split the pairs by their position relative to j: S_j = Σ_{l<j} r_l + Σ_{k>j} R_k + Σ_{k<j} U_{k,j+1}, where:
      - r_l = Σ_{k<l} Q_kl (row prefix sums);
      - R_k = Σ_{l>k} Q_kl (row suffix totals);
      - U_{k,m} = Σ_{l≥m} Q_kl (row suffix sums), summed by a prefix over k.
    - Every term is a sum of non-negative numbers. The Lagrange numerator Σ_{k≠j} Σ̄_k(a_{0j}a_{1k} − a_{1j}a_{0k})² is a row sum of an s × s matrix of squares, and its k = j term is 0 by itself.
    - Private check (chk.py (c)): equal to brute force within 1.2·10⁻¹⁵.
    - Cost: s ≤ 16, so the pair matrix is [B, n_m, 2, 7, 65, s, s] ≈ 60 MB per step in fp32 at B = 64. It is kept only inside the per-step checkpoint.
11. **Tiny writers at first order** (CCEG1 EG1-m5).
    - G = (I + ΠB)⁻¹Π = diag(π) − diag(π) B diag(π) + O(π³). So a writer with π_i ≪ 1/B_ii has G_ii = π_i + O(π_i²), with off-diagonals O(π_iπ_k).
    - `chol_active` therefore solves the active block (π_i > 10⁻¹⁵ max π) by `cholesky_ex` of Π_a⁻¹ + B_aa and puts π_i on the diagonal for the rest.
    - Private check (chk.py (d), 300 cases with 30 % of writers at π ∈ [10⁻³⁰, 10⁻¹⁶]): largest entry difference from the LU gain 6.7·10⁻¹⁶. The derivative ∂G_ii/∂π_i is exactly 1, which the exact gain gives in the limit (finite difference: 1 − 1.1·10⁻⁸).
    - No reciprocal of a tiny π is formed, so the gradcheck at π = 10⁻³⁰ is finite by construction (T28″).
12. **The tracker's ordering keeps the level from reading the moment it judges.**
    - κ at step t is the percentile of the histogram after step t − 1. The step's own statistics enter afterwards.
    - So a moment's own size never moves the threshold that decides whether it is kept. Without this ordering it would, by up to one sample in 10/(1 − p).
    - The tracker is not a per-moment weight. G1 is not at stake; this is a consistency rule (T53).
13. **`td_evidence`'s clock** (EG3 §5.5; CCEG1 EG1-m2, re-derived there ✓).
    - With ω on the return scale, π = (1 − γ)/ω per frame accrues 1/ω per τ_h lived: one return's information per discount-length.
    - Without φ^TD, a slow row (1 − γ ≈ 2.4·10⁻⁴) gains certainty about 4,000× too fast.
    - TT30 is EG3's rate test, imported. EG1's TT20, which checked only the mean ε̃² and could not see a rate error, is retired.
14. **c_ℓ makes the bracket unbiased at every level on a calibrated stream.**
    - With ς at dilute ℓ, (ςZ)² = min(Z², ℓ²), so E[(ςZ)²] = (2Φ(ℓ) − 1) − 2ℓφ(ℓ) + 2ℓ²(1 − Φ(ℓ)).
    - That is 1.0000 at ℓ = 8 and 4, and **0.9205 at ℓ = 2** (chk.py (e); Monte Carlo 0.9196).
    - At "learned", E[(ςZ)²] is 0.64, 0.78 and 0.90 at ν = 3, 10 and 30.
    - **A bracket centred at 1 at those levels drifts A down by μκ²(1 − c_ℓ) per touch on a calibrated stream:** stiffening at ℓ = 2 and at "learned", none at "off". That is CCEG1's EG4-S1, now one constant per level at the interface (TV17).

### Nestings, exact by flags (each pinned by a unit test)

EG1's table holds:
- EE1 with EG1's forms;
- GDN-λ, GDN-γ, GDN-κ and Longhorn eq. 6;
- two-rate; EB1; EC6; X3 B2;
- ED4/EE3 map; EE2 A2;
- A0, A4, A4′, A1/A1′, A8;
- `gain = scalar`;
- EE1-C/slot inside cause (TC2);
- VOL-off inside vol (TV2);
- EE1-S/slot at τ = 0 inside td (TT7);
- C/slot inside td-C (TT21);
- EF1 through `gain_form = ef1` (T26′).

T27's frozen reference is **EG1's step with EH1's forms**:
- B in fp64 at J_eff > 2 per row;
- weights recomputed from the stored birth context (equal to EG1's stored logits at unchanged parameters);
- trackers read at t − 1.

Added:

| Arm | Flags | What it is | Test |
|---|---|---|---|
| **store-off rows inside store-on** | `store = on`, a row on which no replay carries evidence | EG1's J = 2 step on that row, bit for bit | T27′ |
| **EG1's records** | `record_ctx = logits` | EG1 v2 (weights fixed at birth, no far-bin regrad) | T49′ |
| **vol × td at VOL-off** | `second = vol, target = td, vol_line = off` | a TD slot write with gain κ(e^{A₀+u}Δtπ) | TT22 |

---

Designer EH1, round EH, 2026-12-21. Slot (op-round-EH/00-brief.md, EH1 row): **the code base v3, frozen**, deepening EG1. It carries every repair the three EG critics asked of EG1, and it is the one code base on which EH2–EH5 enter as settings.

**Read:**
- the EH brief, with its Rules for a design followed as written;
- problem-core-operation.md (both decisions; the 2026-12-21 section in full);
- brief.md (Goal, Principles);
- the top of report.md (the summary; the open list with its context notes through round EG; Report 132);
- critic-CCEG1, CCEG2 and CCEG3 in full;
- EG1 in full;
- EG3 (equations, §1–§8);
- EG4 (equations, objects, identities, §1, §2.4, §8);
- EG6 (§3, §4, §5.2–§5.12, §6, §8–§11);
- EG2's equations, objects and where-list, for the hosted cause interface.

The data documentation was not reopened. EG1's frozen layout gives every shape used here. **No data was opened. Nothing was trained, simulated or run on data.**

**Private checks** in /tmp/claude-0/EH1/ (numpy only). They are not evidence; the text derives what each confirms.
- chk.py:
  - (a) J = 10 with one-hot dominant keys: harmless in fp32;
  - (b) the J = 2 closed form in fp32 with nearly parallel keys against fp64 (worst 4.4·10⁻⁷, 2.6·10⁻⁵ and 2.2·10⁻⁴ at πΣ̄ ≈ 10⁴, 10⁶, 10⁸), inside the tolerance max(10⁻⁶, 4ε₃₂√(πΣ̄)) = 2.4·10⁻⁵, 2.4·10⁻⁴, 2.4·10⁻³;
  - (c) the exclusive Cauchy–Binet sum with additions only;
  - (d) tiny writers at first order;
  - (e) c_ℓ.
- chk_a2.py: the fp32-built B against the fp64-built B (identity 9's table).
- len.py: the token counts above.

---

## In words

- She keeps one map from "the lived context now" to "what each of us does in each of seven windows of the next minute", corrected late as each window is lived. In the certainty setting the map also says how sure it is. This is EF1 and EG1, unchanged.
- **What v3 changes is engineering that decides what training can reach:**
  - **A moment's record keeps the context she had when it happened, not only the numbers computed from it.** When its future arrives, even a minute later and in a later training chunk, the parts that decide where it is filed and how much it counts are recomputed from that context. They therefore learn from every moment, including the far windows. They still never see the moment's own future.
  - **Certainty with replays is computed in double precision from start to end,** so it cannot come out negative or many times too large when a kept moment meets a held one.
  - **"Rare" is measured against her own history so far, by a tracker that is part of her state,** with stated resolution, warm-up, reset and live parity. The level that decides "kept" never includes the moment it is judging.
  - **What is held is judged against what is not held,** so the bar for holding cannot creep up as more is held.
- **The other operations run on this code base as settings,** each now in its deepened file's form:
  - one files a contradicting future under its own cause (EG2);
  - one keeps how changeable each association is (EG4);
  - one writes each moment's future from the map's own next forecast (EG3), with certainty or spread;
  - **new:** one keeps changeability on those bootstrapped futures.
- Nothing names a slot, a cause, a future that matters, a situation or a feeling.

---

## 1. The frozen layout, and what changes

EF1 §1 and EG1 §1 are kept:
- the rows, channels, groups, bins and widths;
- K = 128 and sparsemax keys;
- the pooled closing rule with C_max = 4 and the precomputed closing schedule;
- `lived` with (Y_clip, Y_raw, m, f);
- G_τ and the H1 path;
- the fixed-block ring, written out of place and held by reference.

### 1.1 Ring records (written once at birth unless a field says otherwise)

| Field | Shape per record | Type | When | Why |
|---|---|---|---|---|
| **birth context c_s** | 2 × 512 | fp16 | **always** (`target = lived`, `record_ctx = birth_c`) | CCEG2 S2, H1: keys and weights recomputed at closing |
| **write context c_{w,s}** | 2 × 512 | fp16 | streams under a strict K4 reading (allocated at the phase start) | the weights under (i)–(iii) and the keys under (ii)–(iii) come from it (§8.2) |
| write-key logits ℓ (and ℓ_w) | 2 × 128 (× 2) | bf16 | always | live path; parity; store records |
| per-moment weight logits | 2 × 16 | bf16 | always | live path; parity (T49′) |
| common flag bit | 2 | bool | always | eviction under `common` (EG1) |
| cause: code and new-cause logit | 2 × 65 | bf16 | `second = cause` | recomputed from c at closing; stored for live |
| vol: log τ (128), Δt (1) | 2 × 129 | bf16, fp32 | `second = vol` | τ is data without gradient (EG4); heads recomputed from c |

**Which fields a strict reading reads:**

| Reading | Keys from | Per-moment weights from |
|---|---|---|
| D172 | c | c |
| (i) | c | c_w |
| (ii-a), (ii-b) | c_w | c_w (ℓ from c is also kept, for the read under (ii-b)) |
| (iii) | c_w | c_w |

**Sizes, with the store off.** The ring holds at most three blocks of 600 steps:
- 3 × 600 × 2 × (512 + 128 + 16 + 1) ≈ 2.37 M numbers per stream, ≈ 4.5 MB;
- ≈ 0.29 GB at B = 64;
- in the K4 phase, with c_w allocated, ≈ 0.55 GB at B = 64 and ≈ 0.41 GB at B = 48.

**Gradient through records.**
- Within a chunk, a record's stored c keeps its graph, so a closing sends gradient to the heads and the MLP (EE1's T22).
- Across a chunk boundary, the record is detached, so a closing sends gradient to the heads only. **That is the repair:** in EG1 the far-bin weight heads got nothing from 60 % of streams.
- Store records (EG1 §1.2) keep their logits and no context. Their weights were decided at birth and are not recomputed; a store of ≈ 21 k records per session would need ≈ 21 MB of contexts per stream. Replay weights are therefore unchanged from EG1 and logged.

**Cause's carry.** It is EG2's dense table, now of **log-posteriors in fp32**: [640, 2, 128] = 0.16 M numbers per stream, +0.33 MB against bf16, ≈ 42 MB at B = 64. It is owned by `second/cause.py` and indexed by the schedule's moment index (EG2 §1.2). EG1's top-8 field is withdrawn: EG2's check 4 shows it can lose a cause that later bins favour.

**Updating a field after birth** stays an out-of-place `index_put` on the blocks that hold the closing positions (EG1).

**Under `target = td` there is no ring.** The state carries k_{t−1} and the heads decided at t − 1 (EG3).

### 1.2 The extended key ring (an interface for EH5)

`ring.key_ring(span)` keeps only write-key logits for `span` seconds beyond the main ring:
- 409.6 s × 10 Hz × 2 × 128 bf16 ≈ 1.05 M numbers ≈ 2.1 MB per stream;
- ≈ 134 MB at B = 64.

EG4's τ needs it to measure an association's own interval past the main ring (CCEG2's EH4/EH5 slot). It is off unless the vol module asks for it. Its span is EH5's.

---

## 2. Code-base structure

### 2.1 Modules (EG1's tree; changed files marked)

```
mapfamily/
  layout.py        Layout (EF1); Rows: bins (G_tau) | discounts (A(tau), B(tau) heads of phi(tau))
  ring.py          Blocks; record fields (1.1): birth contexts by default; key_ring(span) (1.2)            [changed]
  schedule.py      Scheduler (EF1); slice with Yr, f; live twin (T24)
  lived.py         Lived: (Y_clip, Y_raw, m, f); theta_N source argument
  keys.py          sparsemax, softmax, relu_l2; Key: encoder | posterior
  context.py       build_x (562), build_xw; LN + MLP 562 -> 576 -> 512; heads; closing_heads(rec) [new]   [changed]
  singular.py      keep first (raw target, keep gain) | off | learned | dilute(l); d1 for replays
  levels.py        Pct trackers as state: levels(t-1), update(t), reset at a life; frozen-table fallback   [changed]
  writers.py       Target: lived | td (td_evidence; td_stat interface)                                     [changed]
  td.py            td_evidence (shared with EG3-C's module), err_var per setting, td_stat (whole | fresh)  [new]
  hold.py          H by hold_stat (deviation | certainty in C); tracker over touched unheld entries        [changed]
  second/size.py   forget_S, gain_S (weights from closing_heads), write_S
  second/cert.py   kalman2 + cert_inc2 (autograd, per-step checkpoint, O(s^2) additions);                 [changed]
                   kalman_joint (fp64 B, fp64 LU, chol_active with first-order tiny writers); row buckets
  second/cause.py  EG2's module (EH2 replaces it): log-posterior table; cause_per; cause_birth           [changed]
  second/vol.py    EG4's module (EH5 replaces it): kappa, OU, vol line with c_l, read with P+             [changed]
  second/spread.py EF6/EG3-V module behind the interface (EH4 replaces it)
  store/           scores.py, read.py (EF1); standing input masked at off and dilute; psi as clear probability
  core.py          MapCore: eh1_step (pure); chunk forward; checkpoint every 25 steps (10 in every long run) [changed]
  config.py        Flags; OperatorRows imported from the harness (v6's 39 slots, v7 when it lands); supported table [changed]
  recipe.py        draws (harness v6/v7), curriculum, K4 phase, epoch trigger, gate checks, LU timing plan  [changed]
  tests/           T1-T56, TC1-TC10, TV1-TV17, TT1-TT33 (2.7)
```

`MapCore` implements EB6 §5.5's interface as in EG1. Its state now carries the trackers.

### 2.2 Flags: arms the comparison chooses (one value per run)

EG1 §2.2's table is kept, except where it changes or enters below.

| Flag | Values (first is the code's starting value) | What it selects |
|---|---|---|
| **`record_ctx`** | birth_c \| logits | stored birth contexts with closing-time heads, or EG1's stored logits. **`key_regrad` is retired:** `birth_c` is its `head` value, made the default |
| **`rate_input`** | full \| masked | gate only and reported. `masked` removes the bin-0 innovation and its summaries from what the forgetting-rate heads read (CCEG3 H1's optional labelled arm) |
| `gain_form` | lu \| ef1 | `ef1` for T26′ only, never trained |
| `td_clock` | fresh \| step | φ^TD in `td_evidence` (EG3's arms) |
| **`td_stat`** | interface: whole \| fresh | **EH4's to set as the form** (see where-list item 10); not compared here |
| `second = vol` arms | EG4's: `vol_line`, `vol_weight`, `mod_sign`, `vol_pe`, `obs_interval`, `head_time`, `gain_map`, `slot_var`, PH-off, `key_grad`, `forget` | imported. `vol_pe = log1p` is legal only at dilute levels (CCEG3), and EH5 rules it |
| `second = cause` arms | EG2's (`cause_per`, `count_prior`, `lik`, `key_prior`, `resp_map`, `ctx_at`, …) | imported; EH2's values |

**Not flags.** These are operator rows, drawn per stream: the hold side and **`hold_stat`**, the keep criterion and its sub-rows, the write context, `keep.decay`, `keep_vs_floor`, the permanence floor, the `gap_replay` budget, ψ and `cause_birth`. Choosing any of them by loss would decide what "kept", "held", "permanent" or a K4 reading means (EG1's line, kept).

### 2.3 Operator rows: harness v6's u ∈ ℝ³⁹ (CCEG2 H3), with v7's levels when they land

`OperatorRows` is imported from the harness. EH1 keeps only its map from codes to parameters, tested by T45 against the harness's layout. **None of the codes has a value chosen here.**

| v6 slots | Row | EH1's map from the code to the operation |
|---|---|---|
| 1 | `self_write` | s^∘ on m, rows holding her features, once |
| 4 | `k4_write` face, head, voice, words | s^• per group on his rows, once |
| 1 | `k4_words_input` | words reach x_w or not |
| 6 | K4 reading one-hot: D172, (i), (ii-a), (ii-b), (iii)-kept, (iii)-excluded | which stored context feeds each head (§1.1, §8.2); m = 0 on her rows under (iii)-excluded |
| 3 | `k4_scope` | his groups covered |
| 4 | broader bits: rates masked under (i); recall masked under (i); codes masked under (i) (cause only); `k4_evidence` | labelled broader. `k4_evidence` has no path here (0) |
| 3 | 1/ℓ; the learned bit; the discount bit (0 in every budgeted run) | ς's level; Y_clip at ±2ℓ; ω_min = ℓ⁻²; the surprise feeds only at "learned"; c_ℓ in vol |
| 8 | keep on; level code {⅓, ⅔, 1}; budget code {⅓, ⅔, 1}; criterion bit; `keep.decay` bit; hold bit; sub-row bit 1; sub-row bit 2 | see the list below |
| 2 | floor code; `keep_vs_floor` bit | r_min at the harness's levels (§8) |
| 3 | `cause_birth` one-hot: learned, erase, overlay | replaces α in cause; the overlay value as EH2 makes it scale-free |
| 4 | `ring_seconds`; ψ; `gap_replay` bit; `gap_replay` budget | **bit 0 ⇔ budget 0**, so "bit on, budget 0" is undefined and raises (CCEG2 EG6-minor 1; T48′) |

**The 8 keep slots in detail:**
- **Level code:** κ_k = the tracker's {99th, 99.9th, 99.99th} percentile of the criterion statistic. **κ_h is the same percentile of the hold statistic over touched unheld entries.**
- **Budget code:** (n, n_k, N_keep) = (10, 1, 16), (30, 4, 64), (100, 16, 256).
- **Hold bit:** its own bit, in every setting that implements hold (§2.6).
- **Sub-row bit 1:**
  - C: `hold_stat` (deviation, certainty);
  - cause: `keep_stat` (z, birth);
  - td and td-C: `keep_statistic` (whole, present/fresh);
  - vol and vol × td: `keep_changeability` (lower, unchanged).
- **Sub-row bit 2:** td (spread) only: `keep_second` (once, n-fold).

- **Never inputs:** `absence_clock`, which acts through Δt, and `partner_drain`, which is not drawn.
- **EG1's u ∈ ℝ³⁵ is withdrawn.** It now fits v6's 39 slots exactly, with no extra slot.
- **If harness v7 (EH6) changes the layout, this map follows v7 and T45 is re-run.** Every entry above names the row, not the slot position.

### 2.4 Tensors

EG1 §2.4 is kept, with these changes:
- the ring record carries c (and c_w in the phase) (§1.1);
- `closing_heads` forms [B, 7, C_max, 2, 144] logits per step (keys 128 + weights 16), recomputed in the backward;
- C at J_eff > 2 forms Bp and G **in fp64 only on the packed rows** ([n_bucket, J, J]; at most ≈ 47 MB at B = 64, J = 10, all rows);
- C at J = 2 forms the support-restricted pair matrix [B, n_m, 2, 7, 65, s, s] (≈ 60 MB fp32 at s = 16, B = 64) inside a per-step checkpoint;
- the trackers hold [B, n_stat ≤ 5, 14, 128] counts in int64, plus the sample counts (≤ 0.07 MB per stream);
- cause's log-posterior table is [B, 640, 2, 128] fp32.

### 2.5 Forward pass (27 lines; every setting and flag)

```python
# B streams; seats 0 her, 1 him; nm maps; rows (o,h,c) 2x7x65 (bins or discounts; cause adds 64 context rows); K=128; J writers
def eh1_step(inp, sch, st, W, cfg):                                   # pure: (inputs, schedule slice, state) -> (reads, state)
    st = tree_where(inp.reset, W.init_state(), st)                    # per-stream reset: map, ring, trackers (a life starts)
    Z2, ring, kp, kw, E, rt, kb, wp, trk = st                         # trk: percentile histograms, no grad, part of the state
    u = inp.u; lv = cfg.level(u); Tg = cfg.absence_clock(inp.dt, inp.gap, u)
    kap = trk.levels(lv, u)                                           # κ_k, κ_h at the drawn code, from the histograms after t-1; inactive until warm
    H = W.hold(Z2, kap.h, cfg, u)                                     # hold bit: deviation (or Λ-Λ0 in C) >= κ_h, top n_k; None if off
    Zb = W.second.forget(Z2, Tg, rt, inp.gap, H, E * lv.learned, cfg, u)   # exact in Δt; feeds only at learned; floor; held per keep.decay
    rec = ring.gather(sch.pos) if cfg.target == 'lived' else None     # [B,7,C,2,·]: birth contexts, flags, fields
    hr = W.closing_heads(rec, cfg, u) if rec is not None else None    # keys and per-moment weight logits from the birth context (c or c_w)
    x = W.build_x(inp, Zb, hr, sch, kp, kb, u)                        # [B,2,562]; rate heads see it (G5 column, H1)
    hd = W.heads(W.mlp(LN(x)))                                        # present context c and its heads
    hw = W.heads(W.mlp(LN(W.build_xw(inp, Zb, hr, sch, kw, u)))) if cfg.k4_phase else hd
    hw = tree_where(cfg.strict(u), hw, hd)                            # per-stream select, never a Python branch on a row (F5)
    wr = W.target.writers(hr, sch, Zb, hd, hw, wp, ring, Tg, inp, cfg, u)   # lived: late writers (+ replays); td: moment t-1 via td_evidence
    wr = W.sing.apply(wr, Zb, kap, lv, cfg, u)                        # keep test first on the raw innovation; else off|learned|dilute; d1
    Z1, E = W.second.write(Zb, wr, H, cfg, u)                         # the setting's lines (1),(2); per-row J_eff dispatch in cert
    k, q = W.key.read_key(hd, Z1, cfg, u)                             # encoder sparsemax, or the cause posterior at the context
    o, v, rho2, kb = W.read(Z1, k, ring, hd, inp, cfg, u)             # line (3): item 0 from the second; + records when the store is on
    r = cat(W.Pi[0](o), W.Pi[1](rho2), W.Pi[2](W.second.mread(Z1, q)), W.Pk(kb), hd.c, -1)   # [B,2,864] -> W_z, VIB, D
    if cfg.target == 'lived':
        ring = ring.write(sch.head, ctx=(hd.c, hw.c), logits=(hd.l, hw.l, hw.wlog), flag=inp.flag, tag=u.partner)
        ring = W.second.update_fields(ring, sch, wr, cfg)             # cause: the log-posterior table; identity otherwise
    trk = trk.update(W.second.stats(Z2, wr, H, cfg), u)               # after the write, no grad: |z_raw|; touched unheld |M-W0| or Λ-Λ0; hosted stats
    st1 = (Z1, ring, k, sparsemax(hw.l / W.T), E, W.rates(hd, cfg, u), kb, hw.wlog, trk)
    mu, var = W.rows.h1(o, v, inp.tau_emb)                            # G_tau on bins, or A(tau), B(tau) on discounts
    return (r, mu, var), st1
```

**The helpers that changed** (each one where-list item, written out so the code is complete; shapes asserted in T30):

```python
def cert_write(Mb, Lb, wr, H, inn, pi, cfg, W):                      # (1C),(2C) for J writers; held entries as constants
    if cfg.write_form == 'slot': return slot_C(Mb, Lb, wr, H, pi)    # C/slot with the store raises (CCEF2 m6)
    Sb = (1 / Lb) if H is None else (~H) / Lb; A = wr.A               # Σ̄ [B,nm,2,7,65,K]; A [B,7,J,K]
    G, dL = ckpt(kalman2_inc2, Sb, A, H, pi, wr.sup)                  # fp32 closed forms on every row (J = 2 writers), autograd
    idx = W.bucket(wr.row_jeff > 2)                                   # rows where a replay carries evidence; pad to {1/8,1/4,1/2,1}
    if idx.n:
        Bp = pair_contract(Sb[idx].double(), A.double())              # B in fp64 from fp64 inputs (EG1-S1)
        Gj = kalman_joint(Bp, pi[idx].double()); q = diag_AGA(Gj, A.double())
        den = 1 - Sb[idx].double() * q; W.log_min(den); assert (den > 0).all()   # no clamp
        G = G.scatter_rows(idx, Gj.float()); dL = dL.scatter_rows(idx, (q / den).float() * notheld(H, idx))
    z = (G.to(inn.dtype) @ inn.movedim(2, -1)[..., None])[..., 0]
    return Mb + Sb * einsum('bnohci,bhik->bnohck', z, A), Lb + dL

def chol_active(Bp, pi):                                              # LU fallback (expected never): active block + first-order rest
    act = pi > 1e-15 * pi.amax(-1, keepdim=True)
    Ga = cholesky_solve_ex(diag_embed(where(act, 1 / pi.clamp_min(1e-300), 1.)) + Bp, act)   # (Π_a^-1 + B_aa)^-1 on the active block
    return where(outer(act, act), Ga, 0.) + diag_embed(where(act, 0., pi))   # inactive writers: G_ii = π_i (identity 11)

def td_evidence(m, s, om, g, Sb, kp, kn, clock):                      # one function for td-C here and EG3-C's module (TT32)
    phi = (1 - g) if clock == 'fresh' else ones_like(g)               # φ^TD: one return's information per discount-length
    pi = m * phi * s / om                                             # evidence of the TD pseudo-observation
    h = kp[..., None, None, None, :] - g[..., None] * kn[..., None, None, None, :]   # KTD regressor k_{t-1} - γ k_t
    return pi, (Sb * h * h).sum(-1) + (1 - g * g) * om                # predicted Var(δ): epistemic + aleatoric (return scale)

class Pct:                                                            # harness library; per stream × statistic × row group (H2)
    edges = logspace(-4, 4, 129)                                      # 128 log bins
    def levels(self, p): return where(self.n >= 10 / (1 - p), self.interp(p), nan)   # nan = inactive; share logged
    def update(self, x, w): self.h += hist(x.detach(), self.edges, w); self.n += w.sum()   # int64 counts; reset via tree_where
```

**Notes on the pass.**
- `closing_heads` applies the same head weights as `heads` to the stored context. Under D172, c_w ≡ c and one field is read. Under a strict reading, `tree_where` picks the field per head, per the reading table of §1.1.
- `gain_S` and `evidence` read a_ρ, a_π and a_ω from `hr`. Then come ς and normalisation, as in EG1.
- `kalman2_inc2` runs **on every row** because it is cheap (≈ 0.2–0.3 M multiply-adds per frame). Its output is overwritten on the packed rows, so no shape is dynamic. The buckets give four compiled shapes; padding rows carry π = 0, which gives G = 0 exactly.
- **The trackers are read before the write and updated after it:**
  - `levels` uses the histogram after t − 1 (identity 12);
  - `update` adds this step's own-surprise |z_raw| per writer and row group, hold's statistic over the entries the step's writes touched that were not held at t − 1 (pre-write values), and the hosted modules' own statistics (cause: birth mass; td: the `td_stat` statistic; vol: |Z|).
- `hold` takes `hold_stat` from sub-row bit 1 in C. Everywhere else it reads |M_{t−1} − W₀|.
- **Long runs checkpoint every 10 steps by default** (CCEG2 H5), with the allocator's expandable segments.

### 2.6 The hosted settings' interface, and the supported combinations

EG1 §2.6's `Second`, `Target`, `Rows` and `Key` protocols are kept. Three methods are added to `Second`:
- `stats(Z, wr, H, cfg)` returns the no-grad statistics for the trackers;
- `centre(level)` returns c_ℓ (vol only);
- `table_dtype` (cause: fp32 log values).

`Target.writers` for td calls `td.td_evidence` and `td.err_var`, and `td.td_stat` returns the statistic the keep test and ς read.

| Setting | `second` | `target` | `rows` | `write_form` | `key` | Lines | hold |
|---|---|---|---|---|---|---|---|
| EF1-S, S/slot | size | lived | bins | delta, slot | encoder | (1S), (2S), (3) | deviation |
| EF1-C, C/slot | cert | lived | bins | delta, slot | encoder | (1C), (2C), (3) | deviation or certainty (`hold_stat`) |
| EG2 | cause | lived | bins | (slot) | posterior | (1·c)–(3·c) | **not implemented** (reported so) |
| EG4 | vol | lived | bins | (slot) | encoder | (1·v)–(3·v) | deviation; held entries take no write, factor 1 in the OU step, dA = 0 (EG4 §1) |
| EG3-V | spread | td | discounts | (slot) | encoder | (1·t)–(3·t) | deviation (masked address) |
| EG3-C (td-C) | cert | td | discounts | slot | encoder | (1·tC)–(3·tC) | deviation (Ǩ) |
| **EG3-A (vol × td)** | vol | td | discounts | (slot) | encoder | (1·tA)–(3·tA) | deviation |
| N1 nestings | spread or cert | lived | bins | slot | encoder | TT7, TT21 | as above |
| reserved: cause × td (EH3) | cause | td | discounts | (slot) | posterior | EH3's | — (raises until EH3 lands) |

- **Hold is its own bit in every setting** (CCEG3 H3). It is never folded into `keep.decay = exempt`:
  - hold off: no held entries, whatever `keep.decay` is;
  - hold on: held entries follow `keep.decay` (exempt: factor 1; ages: their learned rate) and `keep_vs_floor`.
  - Where a setting cannot support hold (cause), the row is reported "not implemented" for that setting, and T45 checks that the bit maps to 0 there.
- `store = on` is supported for size and cert with `target = lived` only, as in EG1.
- **Refused as more than three assignments:** cause × vol; cause or vol with the store; EG5's count inside this code base; td with V and Λ together.

### 2.7 Unit tests (code tests, not experiments; nothing trains until all pass)

**T1–T50 are EG1's**, kept with these amendments:
- **T23:** `gradcheck` of `kalman2_inc2` under autograd (no hand-written backward) and of `kalman_joint` in fp64, at π = 0, with empty seats, J ∈ {2, 6, 10}.
- **T26′** (CCEG1 EG1-m1):
  - additive (2C) equals EF1's subtracting form in fp64 to 10⁻¹²;
  - **in fp32 the J = 2 closed form is within max(10⁻⁶, 4ε₃₂√(πΣ̄)) of the fp64 value** (ε₃₂ = 2⁻²⁴), with nearly parallel keys included;
  - det ≥ 1 and numerators ≥ 0 in fp32.
- **T28′:** as EG1, plus the case of T26″.
- **T29, T42:** κ_h and κ_k come from the trackers.
- **T45:** maps against the harness's `OperatorRows` (39 slots, or v7's); hold maps to 0 where not implemented; bit 0 ⇔ budget 0 for `gap_replay`.
- **T46** keeps EG1's guard, **labelled broader than the record's "off" form** (it forbids any act path; the record's "off" is the direct effect; CCEG3's ruling on EG3, applied here).
- **T49** is superseded by T49′.

| # | Test | Pins |
|---|---|---|
| **T26″** | J = 10 with fp32 state, πΣ̄a² ∈ {10⁶, 10⁷, 10⁸}, including dominant fractional keys next to held slots: the increment equals the brute fp64 leave-one-out marginal precision to 10⁻⁶ relative; the denominator is positive | CCEG1 EG1-S1; CCEG2 S1 |
| **T27′** | store on: every row with J_eff = 2 equals the store-off step on that row bit for bit; the bucketed fp64 rows equal an unbucketed fp64 solve | CCEG2 minor 1 |
| **T28″** | `chol_active` gradcheck at π ∈ {10⁻³⁰, 10⁻²⁰, 10⁻¹⁰} beside π ~ 1: values and gradients finite and equal to the LU path within 10⁻¹² | CCEG1 EG1-m5 |
| **T49′** | `record_ctx = birth_c`: recomputed key and weight logits equal the stored ones at unchanged parameters, bit for bit; closings of bins 5–6 in the next chunk send gradient to the key head and to every weight head (a_ρ, a_π, a_ω; cause's code, logit, a_ω; vol's ω, μ, u); under each strict reading the heads read the field of §1.1's table | CCEG2 S2, H1 |
| **T40′** | T40 (V6) with recomputed weights: perturbing any frame of a moment's target window leaves every per-moment weight of its writes unchanged at off and every dilute level | G1, after the regrad change |
| **T51** | tracker: on a stream of known distribution, each level code's threshold is within one bin (×1.155) of the true percentile once warm; inactive before 10/(1 − p) samples; reset at a life's start; checkpointed run = plain run bit for bit | CCEG2 H2 |
| **T52** | tracker live parity: the live twin's histograms equal training's bit for bit over a cached stream with jitter, gaps and interaction ends (inside T24 and T39) | CCEG2 H2 |
| **T53** | level ordering: the level at t is invariant to every statistic of step t | identity 12 |
| **T54** | hold's population: held entries never enter hold's tracker; on a stream that holds n_k entries per row, κ_h stays within one bin of the unheld population's percentile (no ratchet); the held share and the share held without a keep trigger are logged | CCEG1 EG1-m5; CCEG3 m1 |
| **T55** | `hold_stat = certainty` (C): ℍ selects Λ_{t−1} − Λ₀ ≥ κ_h with top n_k; held entries take no certainty and no content; a kept write (n confirmations) on an unheld entry raises its statistic by nπ | CCEG1 EG1-m5 |
| **T56** | buckets: padded rows give G = 0 and dL = 0 exactly; four bucket shapes compile once each; the share of rows per bucket is logged | §2.5 |
| T48′ | `gap_replay` bit 0 with any budget code raises; budget 0 equals `gap_replay = off` bit for bit | CCEG2 EG6-minor 1 |

**Hosted settings: cause** (TC1–TC9 are EG1's, kept):
- **TC5′:** under `cause_per = moment` with the likelihood off for h > 0, every bin's ℓ equals ℓ₀; with it on and the state frozen, the carried field equals log a₀ + Σ log lik, normalised.
- **TC10:** EG2's C8′ (CCEG1): a forced 200-nat gap between causes at bin 0 leaves the forward pass and gradients finite over the next six bins.
- The exact nesting with C/slot under `lik = off` (EH2's bypass) is TC2, owned by EH2.

**Hosted settings: vol.** EG1's TV1–TV9 are retired into EG4's set:
- **TVn = EG4's Vn, for n = 1…14** (κ identity; VOL-off; the error centred for fractional keys; hull; finiteness; strict G1; OU; the HGF identity; the interval; log1p; live parity; key-gradient floor; keep semantics; the guard).
- **TV15** = EG1's old TV6 (the read includes P⁺).
- **TV16** = EG1's old TV9 (μ signed; a gradient of either sign reaches it).
- **TV17 (new):** on a calibrated stream, the mean bracket (ςZ)² − c_ℓ is 0 at every level (off, learned at ν ∈ {3, 10, 30}, ℓ ∈ {8, 4, 2}), with EH5's c_ℓ. Without c_ℓ it is −0.080 at ℓ = 2 (identity 14).

**Hosted settings: td.** **EG3's tests take the TT prefix, number for number** (CCEG1 m2; CCEG2):
- TT1–TT16 are EF6's T1–T16 as EG3 restated them for the three settings;
- **TTn = EG3's Tn for n = 17…30.** That covers err_var per setting, V6, B(τ), the C hull, the N1-C nesting, vol × td at VOL-off with the HGF identity, the guard, keep, `keep_second`, K4, band and carry hooks, `nstep`, compiled = eager, and the `td_clock` rate.

EG1's own TT17–TT21 are folded in:

| EG1's test | Becomes |
|---|---|
| TT17 (z² under (1 − γ²)) | ⊂ TT17 |
| TT18 (B ≥ 0) | ⊂ TT19 |
| TT19 (td-C nesting) | = TT21 |
| TT21 (V6) | ⊂ TT18 |
| **TT20** (γ²v in the noise) | **retired** with its form; the rate is now TT30's |

Added:
- **TT31:** `td_stat = fresh` on a two-state Markov-switching key with i.i.d. features: mean z_f² = 1 per discount, with the mean z² under `whole` reported beside it (CCEG1's T17′; the interface for EH4).
- **TT32:** `td_evidence` is the same function object in EH1's td-C and in the td module; on i.i.d. features with a one-hot constant key and `fresh`, Λ − Λ₀ grows by 1/ω per lived τ_h (CCEG1 EG1-m2, EG3-m1).
- **TT33:** vol × td at every level: mean (ςZ)² − c_ℓ = 0 on a calibrated i.i.d. stream; the hull after 𝒩; finite gradients at π = 0.

---

## 3. Shapes, parameters and cost

### 3.1 Parameters (n_m = 1)

EG1 §3.1 is unchanged, except that the MLP input grows by 4 (u at 39 codes, +2.3 k):

| | S | C |
|---|---|---|
| store off | ≈ 0.97 M | ≈ 1.02 M |
| store on (+70 k) | ≈ 1.04 M | ≈ 1.09 M |

- The weight heads are the same heads; v3 only changes the context they read.
- The trackers have no parameters.
- Hosted settings, with the shared 562 → 576 → 512 context: cause ≈ 0.94 M; vol ≈ 1.0 M; spread and td-C ≈ 1.0 M; vol × td ≈ 1.09 M (EG3-A's count).
- The harness's VIB and decoder are not counted, as before.

### 3.2 Cost per frame (live, B = 1, both seats; multiply-adds)

| Item | Store off |
|---|---|
| MLP and heads | ≈ 1.0 M |
| late write (J = 2) and decay | 1.5–3.5 M |
| additive (2C), J = 2 | 0.2–0.3 M |
| read | ≈ 0.6 M |
| hold mask (when drawn) | ≈ 0.12 M |
| trackers | ≈ 0.01 M |
| **Total** | **3.8–5.9 M**, under 0.06 GFLOP/s at 10 Hz |

**Live, the closing heads are not recomputed.** With frozen weights the stored logits equal the recomputed ones (T49′), so the live cost is EG1's. In training, the recompute costs ≈ 14 closings × 144 × 512 ≈ 1.0 M multiply-adds per stream-step on average (C_max = 4 gives up to 4× that in bursts). The store on, per lived hour, is as EG1 (13–42 M), with the fp64 block only on rows where a replay carries evidence.

### 3.3 Training memory (peaks; my arithmetic from shapes, not measured)

| Entrant (B, L) | Peak | Change from EG1 |
|---|---|---|
| S (64, 600) | ≈ 9.3 GB | +0.3 GB ring contexts |
| C (64, 600) | 10.3–14.8 GB | + contexts; the pair matrix only inside a per-step checkpoint (transient ≈ 0.12 GB) |
| C/slot (64, 600) | 9.3–12.3 GB | + contexts |
| A0 (64, 600) | 16.3–18.8 GB | + contexts; the fp64 block only on packed rows |
| A0 in its K4 phase, B = 48 | 13.5–16 GB, ≤ 17.5 GB with the strict pass and c_w | c_w at B = 48 ≈ 0.12 GB more |
| A0 long run (48, 1,208), checkpoint every 10 | ≈ 15.3–16.8 GB | + contexts |
| S and EB1 long runs (64, 1,200), checkpoint every 10 | ≈ 11–12 GB | checkpoint every 10 by default (H5) |
| cause (64, 600 / 1,200) | 12.1–14.1 / 14.1–16.1 GB | + the fp32 log table (+42 MB) |
| vol (64, 600) | 10.3 GB compiled, 15.3 GB eager | + contexts; + the key ring (≈ 0.13 GB) if EH5 uses it |
| spread, td-C, vol × td (64, 600) | 8–11 GB | no ring |

**Every arm fits one 24-GB GPU.**

---

## 4. Data and objective, and why it carries the Principles

- **Data.** The Seamless Interaction train split, as the harness serves it from training/data/loader.py's features:
  - paired streams of both people's face, head and voice features at 10 Hz in 100-ms windows, interactions grouped per person;
  - gaps from the harness's gap law: 0 with p = 0.1, else log-uniform from 10 s to 1 day;
  - chunks of L = 600; B = 64 streams (A0 at 48 in its K4 phase and long run); streams carried across chunks and interactions and reset at a new life; lives of 4–40 interactions;
  - validation and test on the harness's split, with `eval_disjoint` for the final evaluation.
  - **No data was opened for this design.**
- **Objective:** the harness's L_total:
  - the negative log-likelihood of both people's futures at H1 over τ ∈ (0, 60] s (τ_max = 60 s for every entrant);
  - plus β_VIB · KL;
  - plus α_s · the state read's own likelihood (arm);
  - plus λ_• · his-seat loss (arm);
  - plus the harness's auxiliary terms.
  - Loss targets are clipped at ±2ℓ at dilute levels; scoring is on unclipped targets. The primary metric is the 2–30-s band. The 60–120-s band is reported for every entrant and enters no rule.
- **Why this makes her state carry what brief.md's Principles ask** (EG1 §4, unchanged in substance):
  - The only path from a moment long ago to a forecast now is the state: the map, its second state and the store's records. A loss over 2–60-s horizons after gaps of up to a day pays only for state that keeps what predicts these two people.
  - **Learned, not derived.** What lasts (rates), how much a moment counts (the weight heads), where it is filed (keys), which moments are re-lived, when a new cause opens, how changeable an association is and how far ahead it looks: each is a head trained by that loss. **v3 makes the weight heads learn from every closing,** so the far windows' weights are no longer decided by the 40 % of streams at decimation 2–3. The forms (Kalman step, conjugate cause write, local-level gain, TD target) are stated primitives of the write, as the delta rule is. No behavioural law is written by hand.
  - **The operator** reaches only the rows of §8, through u, and never fixes a learned function to a value it was not trained over.
  - **The hold side, its statistic and the keep criterion are the operator's,** not the loss's. The loss never sees a "kept" or "held" label.
- **What the state carries beyond a forecast** (EG1 §4, unchanged): certainty; replay-restored certainty; cause and how new it is; changeability; outlook shift. **New: changeability of bootstrapped outlooks (vol × td).** Each is a native quantity a later readout could attach to. None is named or wired.

---

## 5. Recipe, gate, budget, decision rules and logs

### 5.1 Training recipe (per run)

EG1 §5.1 is kept:
- AdamW; lr ∈ {3·10⁻⁴, 1·10⁻³} at the gate, then cosine to 10 %;
- bf16 MLP, fp32 state, **fp64 on packed J_eff > 2 rows**;
- one epoch with the pre-registered second-epoch trigger (final pick's main arm only);
- the harness's curriculum;
- the K4 phase in the last 20 %, for streams born in it, with c_w by per-stream selection.

Changes:
- **Operator rows are drawn from harness v6's table, or v7's when it lands:**
  - ℓ at 0.2 each;
  - keep unset at p = 0.5, else level × budget uniform; criterion ½ / ½; `keep.decay` ½ / ½; hold ½ / ½ when keep is set; **`hold_stat` ½ / ½ in C when hold is on**; `keep_vs_floor` ½ / ½ where it acts;
  - `self_write` and `k4_write` at {0, ½, 1} with p = (0.4, 0.2, 0.4);
  - the floor at v7's levels at equal shares (§8);
  - ψ, `ring_seconds` and the `gap_replay` budget at equal shares;
  - the hosted rows at equal shares on their own streams.
- **Trackers start empty at each life.** Keep and hold codes act only once warm; the warm-up share is logged per code.
- **A0's K4 phase resets every stream at the boundary (B = 48).** Its strict-reading costs are compared **within A0 only**, with the learning rate unchanged, and its effective strict share is reported beside the other entrants' ≈ 19 % (CCEG2 minor 6).

### 5.2 Phase 0 and the LU timing plan (CCEG2 minor 1)

**Tests.** T1–T56 with T26′, T26″, T27′, T28′, T28″, T40′, T49′, plus TC1–TC10, TV1–TV17 and TT1–TT33. Nothing trains until all pass.

**Timing run.** Time `kalman_joint` forward and backward with the checkpoint recompute:
- at B ∈ {48, 64} and J ∈ {6, 10};
- with the share of rows carrying replay evidence ∈ {0.1, 0.3, 1.0};
- logged in ms per step and as a share of A0's step time.

**Pre-registered use of the timing:**
- If the fp64 block exceeds 25 % of A0's step time at the share measured at the store gate, the store tier's full runs are re-priced from the measurement, inside the +2–4 GPU-hour contingency booked below.
- If the contingency is exceeded, R = 2 (J = 6), which the gate already runs, takes A0's place in the store tier, and the report says so.
- No other run changes.

**Other phase-0 items:** a tracker warm-up check, a 1,000-step throughput run per arm and per hosted setting, and the τ pre-run.

**Cost:** 0.8–1.2 GPU-hours.

### 5.3 Gate (a one-epoch subsample, 1 seed)

- **Map runs (34):** EG1's 31, plus `record_ctx = logits` in S and C (EG1's records, to measure what the far-bin regrad buys), plus `rate_input = masked` in C (CCEG3 H1's optional labelled arm, reported only).
- **Store runs (9):** A0, A1′, A1, A4, A4′, R-off, `gain = scalar`, R = 2, A8.
- **K4 gate runs (3):** C, S, and A0 at B = 48, each with the phase at strict shares.
- **Hosted settings: interface smoke only** (1,000 steps each): cause, vol, td, td-C, vol × td. No selection and no tuning; their gates are EH2–EH5's.
- **Gate checks** (EG1's, plus):
  - the J > 2 denominator's minimum above 10⁻¹² and no clamp;
  - the LU, `chol_active` and first-order-writer shares (expected 0);
  - **the per-bin share of weight-head gradient beside the key share** (bins 5–6 must now receive gradient from every decimation);
  - the tracker warm-up share under 20 % of post-curriculum steps;
  - T40′ on a held-out chunk at off and at ℓ = 2.
- **Cost: 7.1–15.4 GPU-hours.**

### 5.4 Budget (one 24-GB GPU; EG1's per-epoch figures, +4 % on map runs for closing heads and contexts)

Per epoch:

| Run | GPU-hours per epoch |
|---|---|
| S | 1.8–3.1 |
| C | 3.0–5.1 |
| C/slot | 2.1–3.6 |
| GDN | 1.4–2.4 |
| GDN-κ | 2.5–4.2 |
| EB1 | 0.5–0.8 |
| ν = ∞ | 3.0–5.1 |
| A0 and A4 | 4.8–8.6 |
| A1′ | 0.5–0.8 |

| Phase | Runs | GPU-hours |
|---|---|---|
| 0 | tests, LU timing plan, trackers, throughput, τ pre-run | 0.8–1.2 |
| Gate | §5.3 | 7.1–15.4 |
| Full runs, 1 epoch, 1 seed | S, C, C/slot, the better of GDN-λ/γ, GDN-κ, EB1, ν = ∞ | 14.5–24.9 |
| K4 phase | inside each full run, with c_w stored on born streams | 0.8–2.4 |
| Bias run | EF1-C with the K4 draw over the whole run (never cut) | 3.3–6.7 |
| Seeds | S, C and the better GDN, 2 more each | 12.5–21.5 |
| Long runs | S and EB1 at L = 1,200, checkpoint every 10 | 2.3–4.0 |
| Evaluation | every level, keep level, hold level and `hold_stat`, floor level, reading; the slice; the 60–120-s band; the carry metric | 1.7–3.3 |
| **First wave (store gated only)** | | **≈ 43–79, central ≈ 61** |
| Store tier, if A0 beats A2 at the gate by more than the GRU's seed spread | A0, A4, A1′ full (phase at B = 48), A0 one more seed, A0 long run at (48, 1,208), **+2–4 of fp64 contingency** | +22–40 |
| **With the store tier** | | **≈ 65–119, central ≈ 92** |
| Reserved: the epoch-2 trigger | one arm, one seed | ≤ 5 |

- **About 2.5 days on one GPU at the centre for the first wave, and 3.8 days with the store tier.** That is EG1's 57 and 86, +4 and +6. The causes are the closing heads, the contexts, the three added gate runs and the fp64 contingency, which CCEG2 asked to book.
- **Not booked here** (their slots book them; listed so the joint total is visible):
  - cause inside this code base (EH2) ≈ 10–16;
  - the td-C pair with the band (EH4) ≈ 4–8;
  - vol (EH5) ≈ 21–36 (second wave);
  - vol × td at gate scale ≈ 0.4–0.8 (EH4 or EH5);
  - cause × td as an arm (EH3).
- **With the picks of Report 132** (this code base; EG2 inside it; the EG3-C pair; EG5), the first wave is about 61 + 13 + 6 + 16 ≈ 96 here, before the harness's GRU, baselines and shared evaluation. EH6 re-prices the whole.

### 5.5 Decision rules (fixed before any run)

EG1's rules 1–9 hold. Changes:
- **Rule 2:** the level grid adds `hold_stat` (in C) and v7's floor levels. **The G5 column (§7.1, with the H1 coupling) is printed beside every level.**
- **Rule 3:** "slot replaces delta" is an arm choice. It **uses the harness's arm-choice rule** (EH6's: significant flips only, pre-registered cells and minimum detectable differences; null at every level → the simpler arm; level-dependent → keep both, labelled) [P-EH6]. EG1's "rule 1 at every level" is kept as the report.
- **Rule 4 (store):** A0 is compared with A1 and A1′ under ψ = 1 at evaluation (EE2's definition) and `ring_seconds = 64`, as in EG1. A0's strict-reading costs are compared within A0 only (§5.1).
- **Rule 10 (new):** `record_ctx` and `rate_input` are reported, never adopted by loss. `birth_c` is the code base's form; `logits` measures what it buys.

### 5.6 Logs (decide nothing)

EG1 §5.5's logs, plus:
- the per-bin share of weight-head gradient beside the key share;
- the J > 2 denominator's minimum on packed rows; the bucket shares;
- the LU, `chol_active` and first-order shares;
- tracker warm-up shares per code; κ_k and κ_h per row group and level; the held share; the share held without a keep trigger; the held share under each `hold_stat`;
- **the rate heads' response to the innovation beyond the 99th percentile at "off"** (CCEG3 H1), per setting;
- td: the outlook-shift share of δ and mean z² under both `td_stat` forms;
- vol and vol × td: the mean bracket per level beside c_ℓ.

---

## 6. Comparison with existing operations

EG1 §6's table holds. The rows below add what v3 changes.

| Mechanism | What it shares | What this code base adds or differs in |
|---|---|---|
| **Attention with a KV cache** | records are a cache | A KV cache stores keys computed once, by the weights of the time. Here each record keeps **the context itself**, and the filing key and the weights are re-encoded by the current heads when the moment's future arrives (X3 A7, "stored records with keys recomputed under the current encoder"), so the cache stays trainable across chunk boundaries. Values are lived futures, not inputs |
| **S4, Mamba** | input-dependent decay, exact over Δt | how much a moment counts is decided from its birth context and applied when its future arrives; no SSM separates the two |
| **Linear attention, DeltaNet, Gated DeltaNet, Longhorn** | (1S) nests GDN-λ/γ; GDN-κ with one seat is Longhorn's eq. 6 | J writers in one exact step, with the exact leave-one-out marginal precision; **now exact in fp32 at J = 2 and in fp64 at J > 2 for any key geometry, including keys next to held slots** |
| **Fast weights** | outer-product writes | targets are lived futures or the map's own discounted forecast; bounded; per-row learned gains |
| **LSTM, GRU** | gated state | addressable state with per-association certainty; gates exact over Δt |
| **NTM, DNC** | content addressing; usage-based allocation | allocation by the store's standing, or by an exact posterior over causes; hold by an operator row. **DNC's usage vector decides what is protected by gates; here "rare" is a percentile of her own lived history, read before the moment it judges** |
| **Kalman, RLS, Bayesian fast weights** | (1C)/(2C) are one Kalman step for J observations | forgetting toward a learned population; learned noise decided at the moment and **re-encoded at closing**; delayed observations; replay labelled as power-likelihood evidence |
| **Running statistics** (batch-norm running moments; streaming quantile estimators such as P², Jain and Chlamtac 1985, from memory) | per-stream running summaries without gradient | a fixed-resolution log histogram per stream, statistic and row group, reset per life, read one step late, carried as state with live parity. It sets operator levels only, never a learned weight |
| **Latent-cause models, BOCPD** (cause) | CRP prior, E- and M-steps | one cause per moment across its bins, carried in log space, so a cause 200 nats down stays finite |
| **HGF, volatile Kalman filter** (vol, vol × td) | volatility as state; the level-3 step | at steady state, keyed; **the bracket centred at every singular-evening level** (c_ℓ), so a cap does not stiffen associations by itself |
| **TD, successor features, nexting, Kalman TD** (td, td-C, vol × td) | TD(0) on discounted cumulants; KTD's innovation variance | the TD evidence clock (one return's information per discount-length); **changeability of each context's outlook at each learned timescale** (vol × td), which neither nexting nor KTD keeps |

**What v3 can represent that EG1 could not:**
- **One new setting:** vol × td, changeability on bootstrapped futures.
- **Otherwise nothing new in kind.** v3 changes which functions training can reach:
  - far-window weights trained from every stream;
  - certainty that cannot come out negative with replays;
  - levels that cannot ratchet up or read their own moment.
- EG1's limits are unchanged: no exact recall of one moment from the map (the store gives it within its window), and no intensities in continuous time.

---

## 7. Properties

- **Bounds:**
  - S: |S| ≤ τ; slot forms in the hull.
  - C: Λ ≥ Λ₀; an additive increment ≥ 0 at J = 2 by construction, and asserted > 0 at J > 2 with fp64 B; ceilinged under r_min > 0 (EG1 identity 6).
  - Store: bounded by `ring_seconds` + N_keep.
  - td-C: within the averager hull (EG3 §5.5).
  - vol, vol × td: the hull after 𝒩.
- **Numerics:**
  - nothing in C divides by a difference at J = 2;
  - at J > 2 the one difference is taken in fp64, from fp64 B, and asserted;
  - no square root of evidence anywhere;
  - no reciprocal of a tiny π in any fallback;
  - det ≥ 1 in every solve;
  - cause's carry is in log space.
- **Absence:** a gap is one step; the drain acts only on its object and only live; replay over a gap is capped by the budget; held entries follow `keep.decay`, `keep_vs_floor` and `keep_vs_drain`; the trackers do not change over a gap (no samples).
- **Determinism and parity:** the step is pure. Live equals training for:
  - the schedule (T24);
  - the store (T39);
  - the trackers (T52);
  - the recomputed heads (T49′);
  - the identities (T27, T27′).

### 7.1 Size against persistence, per setting and level (printed beside every level in rule 2)

"Off" removes every bound on how far one moment moves her at the write. The table states what each setting's own law then does with the moment's size, and, **in every column, whether a forgetting-rate head can see the present moment** (CCEG3 H1).

**The rates-read-the-present fact** applies in S, C, the store and cause:
- forgetting rates come from the present context c_t, whose input x carries the bin-0 innovation × m and the row-group summaries;
- so a rate head can learn "forget faster (or slower) after an unusual stretch";
- that is a learned size-to-persistence coupling at every level, "off" included;
- it is logged (§5.6) and not removed; `rate_input = masked` is the labelled gate arm.

| Setting | off | learned | dilute at ℓ | keep (n) | keep with hold |
|---|---|---|---|---|---|
| **S** | a large innovation crosses τ, and its excess lands in the plastic part, which lasts: **larger lasts longer**. Rates see the present (as above) | = off | influence capped at ℓ, so the plastic excess is capped | gain 1 − (1 − β)^n with the raw target | held entries never overwritten; per `keep.decay`, `keep_vs_floor`; **permanent up to displacement** under exempt and floor-exempt; **under `keep_vs_floor = reaches` they decay at r_min** |
| **C** | **neutral at the write** (one confirmation; Λ never reads a target; the surprise feeds are 0). **Not neutral overall:** the rates see the present | the Student-t weight makes a larger moment count less; the surprise feeds move forgetting with learned sign | capped; certainty weight ≤ 1 beyond ℓ | n confirmations: n times harder to revise. Under `hold_stat = certainty` this raises the entry toward being held | as S; under `hold_stat = certainty` hold prefers entries that keep or many confirmations made certain |
| **Store** | records live by age and a size-free standing: neutral at the write; rates see the present | the standing reads the birth surprise, with learned sign | as off | kept records (N_keep) by the criterion; ageing per `keep.decay` | — |
| **cause** (EG2) | a misfit opens its own cause, where one moment's gain is π/(Λ₀ + π) against π/(Λ + π) in an established cause: **a large moment persists more as its own cause** (CCEG1 EG2-m3). Rates see the present (x carries inn0 and the last birth mass) | as off, with the Student-t evidence | evidence capped; its cause is weak and fades | n × evidence and count | not implemented |
| **vol** (EG4) | a surprise moves its association's changeability in the learned direction (signed μ). Forgetting is the OU rate e^A/2S₀, which is state; no rate head reads the present. u, μ and ω are decided at birth | as off, with the Student-t evidence, **centred at c_learned** | (ςZ)² ≤ ℓ² limits the move. **With c_ℓ, a cap no longer stiffens associations on its own** (identity 14) | −log n on A under `lower`, 0 under `unchanged` | held entries: no write, factor 1, dA = 0 |
| **td, td-C** (EG3) | one TD step, neutral at the write; bootstrapping later carries the revision back to the contexts that lead to it. Retention is decided at t − 1 (it saw frame t − 1, not the target f_t). **The bootstrap key k_t is an index chosen after the moment; its route is shown with an invariance diagnostic** (EH4) | the Student-t weight on the `td_stat` statistic | capped on that statistic | n repeats, which travel backward through later bootstraps | held entries: no write |
| **vol × td** | as vol, on the TD error; plus td's backward travel | as vol | as vol, centred | as vol | as vol |

**Rates are not per-moment weights,** so they are outside G1's test, as CCEE3 ruled. None of this decides the switch. Each entry is the operation's law, chosen by the comparison.

---

## 8. Configuration table (operator rows; none decided here)

### 8.1 Rows

EG1 §8.1's rows hold. Changed rows:

| Row | Codes (training range) | What it does here | Code path |
|---|---|---|---|
| **`keep_singular`** | unset p = 0.5; level {⅓, ⅔, 1}; budget {⅓, ⅔, 1}; criterion ½ / ½; `keep.decay` ½ / ½; **hold ½ / ½ (its own bit)**; **`hold_stat` ½ / ½ in C when hold is on**; hosted sub-rows ½ / ½ | the keep test (raw target, keep gain); held entries; kept records. **Levels from the trackers, read at t − 1** | `singular.py`, `hold.py`, `levels.py`, `store/` |
| **permanence floor** | **the harness's levels.** CCEG3 asks for levels that span the gap law, for example {none, 1/week, 1/day, 1/h} at equal shares, with 1/week ≈ none inside training, labelled so. EH6 owns them; v6's {none, 1/h, 1/10 min} applies only until v7 lands | r_γ ≥ r_min (S); r ≥ r_min (C, cause, td, td-C); A ≥ log(2S₀r_min) (vol, vol × td) | `forget` |
| `keep_vs_floor` | exempt / reaches, ½ / ½ where it acts | **exempt:** held entries keep factor 1 and are permanent up to displacement by a larger deviation (or certainty) in their row. **reaches:** held entries decay toward W₀ (C: also Λ toward Λ₀) at r_min (CCEG3 m3) | `forget`, `hold.py` |
| `store_persistence` ψ | {0, .1, .25, .5, 1} | EE2's: the probability that the store is cleared at an interaction start (CCEG3 m4; T43) | store, iterator |
| `gap_replay` | bit and budget {0, ¼, ½, 1} | bit 0 ⇔ budget 0 (T48′); g learned below the cap | `writers` |
| `cause_birth` | learned / erase / overlay, equal shares on cause streams | replaces α; erase files by context alone; **overlay scale-free as EH2 writes it** (CCEG3: α = A_rel · (N + 1)) | `second/cause.py` |
| `keep_statistic` (td, td-C) | own: whole / present (fresh), ½ / ½; common through the criterion bit | what "singular" means in td; the "whole" form is labelled "partly a property of a change of context" | `td.py` |
| `keep_changeability` (vol, vol × td) | lower / unchanged, ½ / ½ | −log n on A, or dA = 0 exactly on kept entries | `second/vol.py` |
| `keep_second` (td spread) | once / n-fold, ½ / ½ | V at the ordinary gain or the keep gain on kept entries | `second/spread.py` |
| ϑ_N (`need_acts_stored`) | — | **no effect:** there is no generator of her own acts in any setting | `lived`'s source argument |
| `seek.forecast` / L27 | listed, **not wired**; T46, TT23 and TV14 keep it unwired | — | — |

**The prior pull on means** (no row; a fact placed beside the floor, as CCEG3 asked of the harness):
- Every setting relaxes lived means toward the population (W₀; and Λ₀, A₀ or V₀) at learned rates.
- The floor bounds that rate from below, so permanence is forbidden. Turning the pull off would set the rate to 0 on means, so permanence is forced.
- So they act on the same rate from opposite ends, and they are not the same coordinate.
- **No operator row is wired for the pull, and nothing is decided.**

**The keep criterion** (EG1 §8.1's table, kept), with two changes on the hold line:
- **Hold's criterion is the accumulated deviation, or the certainty gained under `hold_stat` in C, whatever the criterion bit says.**
- **Hold is labelled "broader than singular: a fixed tail share"** (CCEG3 m1). Content that drifted far, or was confirmed often, without a singular moment can be held. Holding by provenance would need a fourth assignment and is not proposed.

**The permanence floor, per setting** (EG1 §8.1's table, plus one row):

| Setting | What the floor bounds | Where `keep_vs_floor` acts |
|---|---|---|
| vol × td | A ≥ log(2S₀r_min) | the kept moment's −log n step, and held entries |

At r_min = 0 there is no floor in any setting. No floor level and no `keep_vs_floor` value is chosen.

**Object of the drain** (EG1's, unchanged):
- `maps = one`: the other person's rows, which also hold what his seat wrote about her (said, not hidden);
- per-partner maps: his alone;
- the store: records tagged with him;
- hosted settings: their files' objects (vol × td: the other person's rows, row-local, with `drain_changeability` as EG4 labels it).

**Erasing or overlaying** (EG1's row, kept):
- **erase:** in-place revision in every setting;
- **overlay:** store records, held entries, and under cause a contradiction filed into another cause, through `cause_birth`.
- No separate switch is invented, and no side is a default.

**Switches with no place in any setting here:** `ache.ages` (beyond `keep.decay`), `detach`, `letgo.*`, `hostile.binds`, `protest.valued`, `bond.any`, L25, `omission.stings`, `attn.feeds`, `disclose.valued`, K4b beyond conditioning, K9/Q36, `send_snippets`, the habit exponents, guests' templates and the prior pull on means. They are listed so that nobody assumes they are wired.

### 8.2 K4 readings and the write context

EG1 §8.2's table holds, with one change: **where each quantity is recomputed from.**
- **(i):** the per-moment weights come from the stored c_{w,s}, recomputed at closing; keys and rates from c. That is exactly CCEE3's ruling: "weight" means per-moment weights, never rates.
- **(ii-a), (ii-b):** keys too from c_{w,s}.
- **(iii):** every write quantity from c_{w,s}, rates included. Her targets are kept or excluded (m = 0 on her rows), two labelled forms, ½ / ½, neither chosen.
- **The word clause:** both recorded readings (w-L, w-V) are met at `k4_write[words]` = 1, because nothing here credits an act. 0 is the broader third reading, labelled.
- **Shares:** `k4_write` and `self_write` at {0, ½, 1} with (0.4, 0.2, 0.4) (v6).

---

## 9. The hosted settings: what this file fixes and what it leaves

**Hosting means** that each setting runs on this code base's layout, `lived`, schedule, ring with birth contexts, context, ς, trackers, K4 path, u and harness hook, behind the interfaces of §2.6, with the tests of §2.7. **It is not tuned here:** no arm is chosen and no gate is run here. The deepened forms enter by replacing the module behind the interface, keeping the tests that pin it.

| Setting | Fixed here | Left to its slot |
|---|---|---|
| **cause** | EG2's lines; the fp32 log-posterior table (CCEG1 EG2-S1) with TC10; heads recomputed from c at closing (H1); `cause_birth` replaces α; hold "not implemented" | EH2: the C2 bypass under `lik = off`; overlay's α = A_rel(N + 1); likelihood tempered by w_i; `ctx_at = last` at the gate; the far-bin comparison from the L = 1,200 run; the α head's gradient per level |
| **vol** | EG4's lines; TV1–TV17; c_ℓ at the interface with c_off = 1 (the squared form at "off"); heads recomputed from c; τ stored; the key ring as an interface (§1.2); hold as its own bit | EH5: c_ℓ's values; log1p only at dilute levels; the key-only ring's span; both seats in τ |
| **td (spread)** | EF6's lines with EG3-V's surprise (1 − γ²)(V̄k + ω_min); TT1–TT33 | EH4: B(τ) at a lower envelope; `td_stat`; the band's pairs |
| **td-C** | EG3-C's forms through one `td_evidence` (φ^TD; KTD innovation variance); TT30 and TT32; the C hull | EH4: `td_stat` (the fresh-part statistic, TT31); B(τ)'s initialisation; the key route's invariance diagnostic in the G5 column; the carry metric to the harness |
| **vol × td** (new) | EG3-A's lines; c_ℓ; TT22 and TT33 | EH4 or EH5: whether it gates; the interval form under TD (it needs the key ring) |
| **cause × td** (reserved) | the supported-table row and the interface; raises until it lands | EH3: its three lines, nesting arms and budget |

**The handle row for td** (EG1's, kept): "R1-effect in td: w · M at her counterfactual key; sits at `seek.forecast` / L27; not proposed, not wired." T46 and TT23 keep it unwired by construction. **They are labelled broader than the record's "off" form,** because they forbid any act path, while the record's "off" is the direct effect. If the operator ever sets `seek.forecast` on, the record's neutral "off" form must be computable first. That is a note beside the switch, not a decision.

---

## 10. Ablation predictions (Principle 5; stated, not tested)

EG1 §10's predictions hold. Added:
- **`record_ctx = birth_c` against `logits`:**
  - the weight heads of bins 5–6 receive gradient on every decimation (logged share ≈ 1, against ≈ 0.4–0.5 under `logits`);
  - the 15–60-s bin's calibration (PIT, coverage) improves on decimation-1 streams more than on others;
  - the 2–30-s band moves only through bin 6's overlap with it;
  - with C and S affected differently under `logits`, rule 1's C-against-S margin can shift sign between the two.
- **fp64 B against EG1's fp32 B** (a code check, not a training arm): on store-on keep streams at "off" with hold, EG1's code would stop on its own assertion or write negative certainty (identity 9); v3 does neither.
- **The tracker over unheld entries:** κ_h stays flat over a life where EG1's would rise with the held set. The held share stays near the level's tail share.
- **`hold_stat = certainty` against deviation:** holds entries that kept moments or many confirmations made certain. It differs in the keep-with-hold columns only, not in the average.
- **c_ℓ:** without it, at ℓ = 2 and at "learned", mean A drifts below A₀ on calibrated streams (stiffer associations). With it, there is no drift at any level. The vol level columns move; the average barely does.
- **`td_clock = step` against `fresh`:** slow-row gains freeze within seconds (EG3's prediction, imported).

---

## 11. Ingredients (cited to the X-files) and what was left out

**Ingredients:**
- EG1's, unchanged:
  - X3 B2 (evidence-counted gain) and X1 U10 (memory that carries its own uncertainty) for (1C), (2C) and the slot forms;
  - X1 U2 (elastic yield) and X1 S5 (timescale bank) for (1S), (2S);
  - X3 B12 (implicit step) for the proximal reading of (1C);
  - X1 S8 and X2 I8 (episodic stores filled by what followed) for the store;
  - X3 B11 (bounded-influence weight) for ς;
  - X3 B7 (a gap is one step) for the decays;
  - X3 D1 and X2 I32 (multi-horizon likelihood of both people) for the objective;
  - X3 A8/A9 and X2 I2 (one law for both seats) for the seats.
- **New in v3:**
  - **X3 A7 (stored records with keys recomputed under the current encoder)** for the birth context in each record. It is the ingredient as listed: "no new equation, only a statement of what is stored".
  - The trackers are bookkeeping without gradient. They are not an ingredient of the operation; they serve the operator's level codes.
- **Hosted, through their files:**
  - X3 A1 and B5 and the latent-cause sources (EG2);
  - X2 I20 (time since last seen) and the HGF (EG4);
  - X1 R5 and T1 (occupancy forecast, bootstrapped multi-horizon prediction) for TD (EG3).

**Left out:**
- a leave-one-out solve at J > 2 (the fp64 identity replaces it);
- holding by provenance (a fourth assignment);
- re-encoding store records (memory: ≈ 21 MB of contexts per stream);
- a forgetting tracker (levels over the whole life, as G4 states);
- a generator of her own acts (so ϑ_N has no effect);
- `seek.forecast`;
- cause × vol, and cause or vol with the store (more than three assignments).

---

## 12. What could reach Claude

Nothing is decided here. The read r and (μ, σ²) are the harness's outputs, and how they are worded for Claude is not this design's. **No fixed text for Claude is proposed.**

---

## 13. Objections from the EG critics against EG1, each with its repair and where it sits

| Objection | Repair | Where |
|---|---|---|
| **CCEG1 EG1-S1 / CCEG2 S1:** at J > 2, B is formed in fp32 before the fp64 solve; the increment is wrong from πΣ̄ ≈ 10⁶ and can turn negative at 10⁸ | Σ̄ and 𝐀 cast to fp64 **before** `pair_contract`, so B, q and Σ̄_j are the same fp64 numbers; denominator asserted, minimum logged; new test T26″ with dominant fractional keys next to held slots (where the defect bites; private check: 112× and negative in 105/300 cases at 10⁸ in fp32; 6.9·10⁻⁸ in fp64) | where-list 2; identity 9; `cert_write`; T26″; T28′ |
| **CCEG1 EG1-m1:** "nothing cancels" at J = 2 holds only up to the Lagrange differences; T26′'s 10⁻⁶ would fail at 10⁸ | T26′'s tolerance is max(10⁻⁶, 4ε₃₂√(πΣ̄)) (private check: worst 2.2·10⁻⁴ against 2.4·10⁻³ at 10⁸); fused multiply-adds allowed for the differences | T26′; header checks (b) |
| **CCEG1 EG1-m2 / EG3-m1 / EG6-m2; CCEG2 minor 5 / EG3-S1:** the hosted td-C has no evidence clock (overcounts up to 4,000×) and is not EG3-C; TT20 cannot see a rate error; the test numbers collide | one `td_evidence` (π = m φ^TD ς ⊘ ω; KTD innovation variance) shared by EH1's td-C and the td module; EG1's γ²v form and TT20 retired; the rate test TT30 and identity test TT32; EG3's tests take the TT prefix number for number, EG1's TT17–TT21 folded in | where-list 9; identity 13; td-C where-list; §2.7 |
| **CCEG1 EG1-m3:** the vol interface is EF5's with interim repairs; EG4 supersedes it | EG4's three lines behind the interface; EG4's V1–V14 as TV1–TV14; TV15–TV17 added | (1·v)–(3·v); §2.7 |
| **CCEG1 EG1-m4; CCEG2 minor 5:** refusing vol × td as "four assignments" is a miscount | vol × td supported in three lines (M, A, read), EG3-A's, with c_ℓ, TT22 and TT33 | (1·tA)–(3·tA); §2.6 |
| **CCEG1 EG1-m5 (a):** a criterion closer to keep exists in C without new state | `hold_stat` ∈ {deviation, certainty} in C, **an operator sub-row drawn ½ / ½, no default**, rather than a loss-chosen arm, because hold's criterion is what "held" means | where-list 8; §2.3; §8.1; T55 |
| **CCEG1 EG1-m5 (b) / CCEG3 m1:** the tracker's population is undefined; computed over held entries it ratchets | hold's tracker over touched, unheld, pre-write entries; hold labelled "broader than singular: a fixed tail share"; the share held without a keep trigger logged | where-list 7; §2.5 notes; §8.1; T54 |
| **CCEG1 EG1-m5 (c):** `chol_active` differentiates through 1/π on tiny π, untested | writers with π ≤ 10⁻¹⁵ max π enter at first order (G_ii = π_i), so no reciprocal of a tiny π is formed; gradcheck at π ∈ {10⁻³⁰, 10⁻²⁰, 10⁻¹⁰} | where-list 5; identity 11; `chol_active`; T28″ |
| **CCEG2 S2 / H1:** weights decided at birth live in ring records, so bins 5–6's weight heads get no gradient on 60 % of streams | the birth context c_s (and c_{w,s} under strict readings) is the default record field; every key and per-moment weight logit is recomputed at closing with the current heads; G1 holds unchanged (T40′); `key_regrad` retired into the default; EG1's form kept as the gate arm `record_ctx = logits` | where-list 1; §1.1; `closing_heads`; T49′; T40′; §5.3 |
| **CCEG2 H2 / minor 3:** the percentile trackers are state that no file specifies | `Pct` in the harness library, inside `MapCore`'s state: 128 log bins over [10⁻⁴, 10⁴], per stream × statistic × row group, reset per life, active after 10/(1 − p) samples, read at t − 1, no gradient, in the parity tests; the frozen table kept as the fallback for a critic who counts it | where-list 6; identity 12; `Pct`; T51–T53 |
| **CCEG2 minor 1:** fp64 LU timing unmeasured; J_eff per batch sends every row to fp64 | per-row J_eff with four padded buckets (T27′, T56); the LU timing plan in phase 0 with a pre-registered use; +2–4 GPU-hours of contingency booked in the store tier | where-list 3; §2.5; §5.2; §5.4 |
| **CCEG2 minor 2:** `cert_inc2`'s hand-written backward | autograd inside a per-step checkpoint; the O(s²) additions-only algorithm stated (row prefix and suffix sums, then a prefix over k); T23 covers it | where-list 4; identity 10; §2.4 |
| **CCEG2 minor 4 / H3:** u at 35 slots against v6's 39; `cause_birth` in 2 slots | `OperatorRows` imported from the harness; EH1's map onto v6's 39 slots with no extra slot; follows v7 when it lands; T45 against the harness's layout | §2.3; T45 |
| **CCEG2 minor 6:** A0's K4 phase differs from every other entrant's | A0's strict-reading costs compared within A0 only, learning rate unchanged at B = 48, effective strict share reported | §5.1; rule 4 |
| **CCEG2 H5:** long runs with the K4 phase peak high | checkpoint every 10 steps by default in every long run, expandable segments | §2.5 notes; §3.3 |
| **CCEG2 H6:** every-level sign rules with three seeds cannot choose | arm choices (slot against delta) use the harness's arm-choice rule [P-EH6]; every-level results are still reported | §5.5 rule 3 |
| **CCEG2 H7:** EG3's band pair cannot share EG1's C/slot run | the td-C pair is booked by EH4, not inside this file's C/slot run; listed in the joint total | §5.4 |
| **CCEG2 EG6-minor 1:** the `gap_replay` bit and budget are redundant | bit 0 ⇔ budget 0; "bit on, budget 0" raises | §2.3; T48′ |
| **CCEG2 EG6-minor 3 / minor 4:** the harness cites EF1's tests; the far-bin log covers keys only | the full test list is in §2.7 for EH6 to cite; the far-bin log includes the weight heads | §2.7; §5.6 |
| **CCEG3 S1 = H2:** the permanence floor's levels {none, 1 h, 10 min} lean toward "none" | the floor code maps to the harness's levels; levels spanning the gap law (for example none, 1/week, 1/day, 1/h) are EH6's to draw; the prior-pull fact beside the row | §2.3; §8.1 |
| **CCEG3 m2 = H1:** "neutral at off" columns say more than the code; rate heads read the present innovation | the G5 table states, per setting, whether a forgetting-rate head can see the present moment; rates' response beyond the 99th percentile at "off" logged; `rate_input = masked` a labelled gate arm | §7.1; §5.6; §5.3 |
| **CCEG3 m3:** "held permanent up to displacement" should say what the floor does | one sentence per `keep_vs_floor` value | §8.1 (`keep_vs_floor`); §7.1 |
| **CCEG3 m4:** ψ under EE2's definition | adopted (clear probability per interaction start; T43; rule 4 at ψ = 1) | §8.1; §5.5 |
| **CCEG3 H3 (shared):** hold has two meanings across files | hold is its own bit in every setting; implemented through `hold.py` in S, C, vol, td, td-C and vol × td; "not implemented" in cause, reported so | §2.6; T45 |
| **CCEG3 (binding on every slot):** a guard broader than "off" is labelled broader | T46, TT23 and TV14 labelled broader than the record's "off" form | §2.7; §9 |
| **CCEG3 (binding):** overlay levels scale-free | `cause_birth`'s overlay value is the hosted module's; EH2's α = A_rel · (N + 1) enters through it | §8.1; §9 |
| **CCEG3 (binding); CCEG1 EG4-S1 / EG3-m3:** a statistic centred at "off" only biases every other level | c_ℓ at the vol interface (squared form, c_off = 1; dilute and learned constants; log1p only at dilute levels by EH5); TV17, TT33 | where-list 11; identity 14 |
| **CCEG3 (binding):** K4 shares (0.4, 0.2, 0.4); the word clause at factor 1; (iii)'s two labelled forms | as in v6, kept | §5.1; §8.2 |
| **CCEG1 count ruling:** trackers are inputs (count 3) | now state without gradient; the count stays 3 under that ruling; the fallback kept | Count section |

---

## 14. Objections to this file (mine)

1. **Recomputed weights use the current head weights, not those at birth.**
   - Across a chunk boundary, a moment's weights move by one optimiser step between its birth and its far closings.
   - Live, the weights are frozen, so there is no difference. In training it is the same drift any parameter shows.
   - G1 is about the moment's target, which the context never sees. So G1 is unaffected.
2. **The ring is about 3.5× larger** (contexts in place of logits), and the K4 phase holds two contexts. Every peak stays under 19 GB (§3.3), but A0 has less headroom than in EG1.
3. **At J > 2 one subtraction remains,** in fp64 and asserted. A sum-of-squares form for general J needs the leave-one-out solve, at J times the cost. T26″ would catch a breach.
4. **The trackers never forget within a life.**
   - Live lives are months long, so the levels describe her whole history with this partner.
   - That is what "the stream's running percentile" means in G4. A forgetting tracker would change what a level code means, and it is not proposed.
   - The histogram's resolution (×1.155 per bin) bounds how exactly "the 99.99th percentile" is met.
5. **Hold remains a quota under either `hold_stat`.** That is stated and labelled, not repaired. Provenance would need a fourth assignment.
6. **The buckets waste up to half a bucket in padding** and add three compiled shapes. The timing plan measures this.
7. **The hosted forms are pending EH2–EH5.**
   - This file fixes interfaces and tests, not values: c_ℓ's learned-level constant, `td_stat`, the key ring's span, the overlay form.
   - A hosted module could pass its interface tests and still fail to train. That is its slot's gate.
8. **vol × td reads with weights k ⊙ k (EG3), vol with weights k (EG4).** The two hosted reads differ by `slot_var`. It is reported, not reconciled here; EH4 or EH5 may align them.
9. **Store records are not re-encoded,** so replay weights keep EG1's far-bin limitation for records older than a chunk. Their gradient share is logged.

---

## 15. Joins, hand-offs and what is open

- **EH2 (cause):** replaces `second/cause.py` and keeps TC1–TC10. This file fixes the fp32 log table, the recomputed heads, `cause_birth` as a replacement for α, and hold "not implemented".
- **EH3 (cause × td):** enters the reserved row of §2.6 with its own tests. Under TD it needs no table (one closing per moment).
- **EH4 (td):** replaces `second/spread.py` and the td parts of `td.py`. It keeps `td_evidence` as one function (TT32) and TT1–TT33. It sets `td_stat`, B(τ)'s initialisation, the band's pairs and the key-route diagnostic.
- **EH5 (vol):** replaces `second/vol.py` and keeps TV1–TV17. It sets c_ℓ's values, the log1p levels and the key ring's span.
- **EH6 (harness v7):** owns u's layout, the tracker class's spec (this file states the one it implements), the floor levels, the arm-choice rule and the total budget. **This file asks v7 for no new slot.**
- **Joins, each at most three equations:**
  - EG2 ⊂ EH1 as `second = cause`;
  - EG4 ⊂ EH1 as `second = vol`;
  - EG3 ⊂ EH1 as `target = td` with `second ∈ {cert, spread, vol}`;
  - cause × td reserved for EH3.
- **Refused** (more than three assignments): cause × vol; cause or vol with the store; EG5's count inside this code base; td with V and Λ together.
- **Open:**
  - whether hold's quota stands or a provenance hold is wanted (the operator's; not decided);
  - the live `ring_seconds`;
  - whether the second epoch fires;
  - the floor's levels (EH6);
  - every operator switch.

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
