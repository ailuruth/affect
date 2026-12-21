# EG1: the map code base v2, frozen for training

Designer EG1, round EG, 2026-12-21. Slot (op-round-EG/00-brief.md, EG1 row): **the code base v2, frozen for training**, deepening EF1. It carries every numerical and consistency repair the three EF critics asked of EF1, and it hosts EF4 (`second = cause`), EF5 (`second = vol`) and EF6 (`target = td`, with EF6-C) as settings: interfaces with unit tests, not tuned.

**Read:** the EG brief (its Rules for a design followed as written); problem-core-operation.md (both decisions, the 2026-12-21 section in full); brief.md (Goal, Principles); the top of report.md (summary, the open list with its context notes through round EF, Report 131); critic-CCEF1, CCEF2 and CCEF3 in full; EF1 in full; EF3 §2–§4 (harness v5's u layout, keep code, K4 phase); EF4, EF5 and EF6 (equations, objects, code, tests, configuration rows, joins); training/data/README.md and the signatures of training/data/loader.py, for shapes only. **No data was opened. Nothing was trained, simulated or run on data.** No source outside the repository was needed: every identity used here is derived in the text.

**Private checks** in /tmp/claude-0/EG1/ (numpy only). They are not evidence; the text derives what each one confirms.
- chk.py:
  - (a) J = 2: the additive certainty line (closed form, sums of squares) against the exact posterior's marginal precision, 2,000 random cases with held entries and zero evidence: largest relative error 6.6·10⁻¹⁶;
  - (b) fp32 with one writer at πΣ̄ = 10⁴…10⁸ (chk_b32.py): the subtraction form of EF1 is 0.02 % low at 10⁴, 1.3 % low at 10⁶, 16 % low at 10⁷ and infinite at 10⁸; the additive form is exact at every value;
  - (c) J = 10: the square-root-free gain (I + ΠB)⁻¹Π equals (Π_a⁻¹ + B_aa)⁻¹ on the active writers and 0 elsewhere, and the fp64 marginal precision equals the exact one: 1.9·10⁻¹⁵ over 500 cases with 40 % zero evidence;
  - (d) the derivative of that gain in π_i at π_i = 0 by forward differences at h = 10⁻⁴, 10⁻⁶, 10⁻⁸: 1.0000 each time (finite, as the algebra says);
  - (e) the LU gain's asymmetry before symmetrising: 1.1·10⁻¹⁶.
- len.py, len2.py: token counts of the changed lines and of the hosted settings' lines against their parents, in one convention (EG1's own; comparisons only within it).

---

## Count and length, first

- **Count: three display lines and three assignments in every setting, write form and flag.** Convention: CCEB1's, as kept by CCEC1–CCEF1. A linear map followed by one named primitive is a projection; a stated MLP, convolution, cumulative sum or ring buffer is a primitive; a recurrence, or a selection that changes state, is an equation; a line that assigns two stored variables by two rules counts twice; **one rule on a stacked state counts once** (CCEF1's ruling on EF4); underbraced sub-expressions that are not stored are accepted. Each hosted setting (cause, vol, td, td-C) is its own three lines; none is added to another.
- **Against EF1, line by line** (EG1's token convention, len.py):

  | Line set | EF1 | EG1 | Change |
  |---|---|---|---|
  | S (delta) and S/slot | 219 (S, with the store-on line (3)) | 219 | **identical** |
  | C/slot | as EF1 | as EF1 | **identical** |
  | C (delta): (1C) | 80 | 80 | **same length**: the gain is rewritten square-root-free, (I + ΠB)⁻¹Π in place of Π(I + BΠ)⁻¹, the same symbols reordered |
  | C (delta): (2C) | 23 | 39 | **longer**: the certainty line is now additive, with the leave-one-out gain written out in full |
  | C (delta), whole set | 237 | 253 | **+7 %** (named G^{(−j)}, as EF1 names G, it would be 234, −1 %; I report +7 %) |

- **The where-list** is two items longer net: the per-moment weights now come from the moment's own ring record (one item replaced), and three items enter (the harness's two percentile levels κ_k and κ_h as inputs; the pair (Y_clip, Y_raw) with the common flag; the G2 value of the replay drift weight), while EF1's SD levels leave.
- **Hosted settings against their EF parents** (same convention, len2.py): cause 228 → 229 tokens (+0.4 %; the carried prior ϖ moves into the where-list); vol 224 → 227 (+1 %; the κ² factor and the read's posterior term); td: line (3) 77 → 78 (+0.5 % of the set; the variance map B(τ)); td-C, which has no parent file, 206 against EF1-C/slot's 188 (+10 %).
- **In all: EG1 is as long as EF1 in every line set except C (delta), whose certainty line makes the set 7 % longer.**

---

## The three equations

**One code base, one step.** A setting chooses the second state (`second = size | cert | cause | vol | spread`), the target (`target = lived | td`), the rows (`rows = bins | discounts`) and, for size and cert, the write form (`write_form = delta | slot`). Each supported combination is three display lines and three assignments. Line (3), the read, is shared in form by all of them. The flags `store`, `hold` and the write context change only definitions, as in EF1.

**Writers** (per row; J per bin and step): the two seats' pooled closing moments (J = 2) with the store off; plus 2R replayed records (J = 2 + 2R = 10) with the store on. Under `target = td` the writer of seat r is its previous moment t − 1 (J = 2, no ring).

### Setting S: size decides (EF1's lines, unchanged)

$$
\textbf{(1S) map}\qquad M_t \;=\; \underbrace{W_0+\gamma_t\odot(M_{t-1}-W_0-S_{t-1})+\alpha_t\odot S_{t-1}}_{\bar M_t}\;+\;\underbrace{\sum_{i}\operatorname{diag}\!\Big(\beta^i_t\odot m^i_t\odot\big[\,y^i_t-(\bar M_t\odot A^i_t)\,\mathbf 1_K\big]\Big)\,\hat A^i_t}_{U_t}
$$

$$
\textbf{(2S) elastic part}\qquad S_t \;=\; \operatorname{clip}\!\big(\sigma_t\odot S_{t-1}+U_t,\;-\tau,\;\tau\big)
$$

With `write_form = slot`, U_t is its per-slot form, Σ_i (diag(β^i ⊙ m^i) Â^i) ⊙ (y^i 𝟏ᵀ − M̄_t) (EF1's (1S/slot)).

### Setting C: certainty decides (the gain without a square root; the certainty line additive)

$$
\textbf{(1C) map}\qquad M_t \;=\; \underbrace{W_0+\frac{\rho_t\odot\Lambda_{t-1}}{\underbrace{\rho_t\odot\Lambda_{t-1}+(1-\rho_t)\odot\Lambda_0}_{\bar\Lambda_t}}\odot(M_{t-1}-W_0)}_{\bar M_t}\;+\;\bar\Sigma_t\odot\Big[\mathbf A_t^{\top}\,\underbrace{\big(I_J+\Pi_t\,\mathbf A_t\,\mathrm{diag}(\bar\Sigma_t)\,\mathbf A_t^{\top}\big)^{-1}\Pi_t}_{G_t}\,\big(\mathbf y_t-\mathbf A_t\bar M_t\big)\Big]_{\text{row by row}}
$$

$$
\textbf{(2C) certainty}\qquad \Lambda_{t,j} \;=\; \bar\Lambda_{t,j}\;+\;\check{\mathbf a}_{t,j}^{\top}\,\big(I_J+\Pi_t\,\mathbf A_t\,\mathrm{diag}(\bar\Sigma^{(-j)}_t)\,\mathbf A_t^{\top}\big)^{-1}\Pi_t\,\check{\mathbf a}_{t,j}\qquad\text{(row by row; } \bar\Sigma^{(-j)}=\bar\Sigma \text{ with entry } j \text{ set to } 0\text{)}
$$

With `write_form = slot`, EF1's per-slot (conjugate, evidence-counted) forms, unchanged:
Λ_t = Λ̄_t + Σ_i diag(π^i) Ǎ^i and M_t = M̄_t + Λ_t^{⊙−1} ⊙ Σ_i (diag(π^i) Ǎ^i) ⊙ (y^i 𝟏ᵀ − M̄_t).

### Line (3), the read (EF1's, shared by S and C, both write forms and both store settings)

$$
\textbf{(3) read}\qquad \big(\mu^r_t(\tau),\,\sigma^{2\,r}_t(\tau)\big) \;=\; \big(L\,G_\tau\,o^r_t,\ (L\,G_\tau)^{\odot2}\,v^r_t\big)\;\oplus\;D_\theta\Big(\mathrm{VIB}\big(\Pi[\,o^r_t;\ \varrho^r_t;\ M_t q^r_t;\ \bar\kappa^r_t;\ c^r_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big),\quad \underbrace{\big(o^r_t,\ v^r_t+o^{r\,\odot2}_t\big)=\textstyle\sum_{i\in\{0\}\cup\mathcal R^r_t}\operatorname{softmax}_i\big(s^r_{i,t}\big)\,\big(V^r_{i,t},\ V^{r\,\odot2}_{i,t}+\hat\Sigma^r_{i,t}\big)}_{\text{per block } b}
$$

Item 0 is the second state's read at the seat's present key; items in 𝓡 are stored records (store on). With the store off, 𝓡 = ∅ and the line is EE1's line (3) exactly (EF1's identity, kept).

### Hosted settings (interfaces; each is its own three lines; deepened in EG2, EG4 and EG3)

**`second = cause`** (EF4; state η = (Λ, H) on P′ = 910 + 64 rows; `key = posterior`). With CCEF1's EF4-S1 and m1 repairs as interface options (one cause per moment; responsibilities pooled per closing moment):

$$
\textbf{(1·c) cause}\qquad a(x,O;\varpi)\;=\;\operatorname{softmax}_j\!\Big(\log\varpi_j\;-\;\tfrac12\textstyle\sum_{p}O_p\big[\tilde\Lambda_{pj}\,(x_p-M_{pj})^2-\log\tilde\Lambda_{pj}\big]\Big)
$$

$$
\textbf{(2·c) write}\qquad \eta_t\;=\;\rho_t\odot\eta_{t-1}+(1-\rho_t)\odot\eta_0\;+\;\textstyle\sum_{r,h,i} w_i\,\big(\pi^r_{t,h}\odot(\mathbf 1,\;y^r_{t,h})\big)\otimes a\big(y^r_{t,h},\,O^r_{t,h};\,\varpi_{h,i}\big)
$$

$$
\textbf{(3·c) read}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=\Big(L G_\tau M_tq^r_t,\;(LG_\tau)^{\odot2}\big[(\tilde\Lambda_t^{\odot-1}+M_t^{\odot2})\,q^r_t-(M_tq^r_t)^{\odot2}\big]\Big)\oplus D_\theta\Big(\mathrm{VIB}\big(\Pi[M_tq^r_t;\,\tilde\Lambda_t^{\odot-1}q^r_t;\,M_t^{\odot2}q^r_t;\,c^r_t]\big),\kappa_t,\varphi(\tau)\Big),\quad q^r_t=a\big(\hat x^r_t,O_{\rm ctx};\tilde n+\alpha^r_t/K\big)
$$

ϖ_{h,i} is the prior of closing moment i at bin h: ñ + α_i/K at bin 0, and, under `cause_per = moment`, the moment's carried responsibility (a ring field) at h > 0; under `cause_per = bin` (EF4 as written) ñ + α_i/K at every bin. w_i are EE1's lived-time pooling shares.

**`second = vol`** (EF5; state (M, A)). With CCEF1's EF5-S1 (κ² weighting) and m1 (posterior term in the read), and CCEF3's signed μ, as interface defaults:

$$
\textbf{(1·v) content}\qquad M_t=W_0+e^{-\Delta t_t\,e^{A_{t-1}}\oslash 2S_0}\odot\big(M_{t-1}-W_0\big)+\textstyle\sum_r \mathcal N_r\Big[\hat K^r_t\odot\varsigma^r_t\,\kappa\big(e^{\bar A_t+u^r_{t-1}}\Delta t_t\pi^r_t\big)\Big]\odot\big(Y^r_t\mathbf 1^\top-\bar M_t\big)
$$

$$
\textbf{(2·v) changeability}\qquad A_t=\operatorname{clip}_{\mathcal A}\Big(A_0+e^{-\Delta t_t r_A}\odot(A_{t-1}-A_0)+\textstyle\sum_r \mu^r_{t-1}\odot\big(\phi_h m^r_tK^r_t\big)\odot\kappa^{r\,\odot2}_t\odot\big[(\varsigma^r_t\odot Z^r_t)^{\odot2}-1\big]\Big)
$$

$$
\textbf{(3·v) read}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=\big(LG_\tau M_tk^r_t,\ (LG_\tau)^{\odot2}(V_t+P_t)\,k^r_t\big)\oplus D_\theta\Big(\mathrm{VIB}\big(\Pi[M_tk^r_t;\,V_tk^r_t;\,P_tk^r_t;\,M_tq^r_t;\,c^r_t]\big),\kappa_t,\varphi(\tau)\Big)
$$

κ_t^r is the gain κ(·) of (1·v) on the touched entries; P_t = κ_t ⊘ π_t is the steady-state posterior variance; V_t is EF5's OU drift spread over the bin's lag.

**`target = td`, `rows = discounts`, `second = spread`** (EF6; state (M, V); no ring). With CCEF1's EF6-S1 (surprise normalised by (1 − γ²)V, in the where-list) and m2 (the variance map B(τ)), and CCEF3's gain heads from c_{t−1}:

$$
\textbf{(1·t) map}\qquad M_t=W_0+\rho_t\odot(M_{t-1}-W_0)+\textstyle\sum_{r}\big(a^r_{t-1}\,\hat e^{r\top}_{t-1}\big)\odot\Big(\big[(1-\gamma_t)\odot f^r_t+\gamma_t\odot\bar M_tk^r_t\big]\mathbf 1_K^{\top}-\bar M_t\Big)
$$

$$
\textbf{(2·t) spread}\qquad V_t=V_0+\rho_t\odot(V_{t-1}-V_0)+\textstyle\sum_{r}\big(a^r_{t-1}\,\hat e^{r\top}_{t-1}\big)\odot\Big(\big[\,\delta^r_t\odot\delta^r_t+\gamma_t\odot\gamma_t\odot\bar V_tk^r_t\,\big]\mathbf 1_K^{\top}-\bar V_t\Big),\qquad \delta^r_t=y^r_t-\bar M_tk^r_{t-1}
$$

$$
\textbf{(3·t) read}\qquad\big(\mu^r_t(\tau),\,\sigma^{2\,r}_t(\tau)\big)=\big(L\,A(\tau)\,M_tk^r_t,\ (L\odot L)\,B(\tau)\,V_tk^r_t\big)\;\oplus\;D_\theta\Big(\mathrm{VIB}\big(\Pi[\,M_tk^r_t;\ V_tk^r_t;\ M_tq^r_t;\ c^r_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big)
$$

**`target = td`, `rows = discounts`, `second = cert`, `write_form = slot`** (EF6-C: Kalman TD on EF1-C/slot's certainty lines; state (M, Λ); no ring):

$$
\textbf{(1·tC)}\qquad M_t=\bar M_t+\Lambda_t^{\odot-1}\odot\textstyle\sum_{r}\big(\pi^r_t\,\check k^{r\top}_{t-1}\big)\odot\Big(\big[(1-\gamma_t)\odot f^r_t+\gamma_t\odot\bar M_tk^r_t\big]\mathbf 1_K^{\top}-\bar M_t\Big)
\qquad\qquad
\textbf{(2·tC)}\qquad \Lambda_t=\bar\Lambda_t+\textstyle\sum_{r}\pi^r_t\,\check k^{r\top}_{t-1}
$$

$$
\textbf{(3·tC)}\qquad\big(\mu^r_t(\tau),\,\sigma^{2\,r}_t(\tau)\big)=\big(L\,A(\tau)\,M_tk^r_t,\ (L\odot L)\,B(\tau)\,\Lambda_t^{\odot-1}(k^r_t\odot k^r_t)\big)\;\oplus\;D_\theta\Big(\mathrm{VIB}\big(\Pi[\,M_tk^r_t;\ \Lambda_t^{\odot-1}(k^r_t\odot k^r_t);\ M_tq^r_t;\ c^r_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big)
$$

with π^r_t = m^r ς^r ⊘ (ω^r_{t−1} + γ_t ⊙ γ_t ⊙ v^r_t), v^r_t = Λ̄_t^{⊙−1}(k^r_t ⊙ k^r_t) the read variance at the bootstrap key (CCEF1's join 4: the bootstrapped target's noise is γ² times the map's own read variance there).

### What changes from EF1 in the objects and the where-list

EF1's layout and objects are kept (EF1 §1 and its "objects", frozen). Only the items below change or enter.

- **Σ̄^{(−j)}, the leave-one-out prior variance** (C, delta). Σ̄ with entry j set to 0. It is never formed as a tensor.
  - At J = 2 the three entries of 𝐀 diag(Σ̄^{(−j)}) 𝐀ᵀ are sums over k ≠ j, taken as **exclusive prefix plus suffix sums** over the union of the two keys' supports. Nothing is subtracted.
  - At J > 2 the same increment is taken from the fp64 gain by an exact identity (Identities, 2).
- **Ǎ = (1 − ℍ) ⊙ A**, the masked address. In (2C) it makes a held entry's increment exactly 0.
- **G_t = (I_J + Π_t B_t)⁻¹Π_t**, B_t = 𝐀 diag(Σ̄) 𝐀ᵀ, per row. Computed in closed form at J = 2 and by a batched LU solve in fp64 at J > 2. No square root anywhere.
- **Per-moment weights are decided at the moment** (CCEF3 G1). The heads that set how much a moment counts are taken from the moment's own write context c_{w,s} at its birth s and stored in its ring record:
  - S: the gain rate logit a_ρ (14 row groups) and the seat-share logit a_π (1);
  - C: the noise logit a_ω (14), so ω = max(ω_min, softplus(a_ω(c_{w,s}) + 𝟙[learned] · v_g ē + b_ω,p));
  - hosted settings: their own per-moment heads (cause: code, new-cause logit, ω; vol: ω, μ, u from c_{t−1}; td: a, ω from c_{t−1}).
  
  No per-moment weight of a write is computed from a context that has seen any frame of that write's target. EF1 took them from the context at closing, which had seen them.
- **The surprise feeds act only at `learned`.** w_g E in the forgetting rate and v_g ē in ω are learned functions of past moments' sizes (including the written moment's nearer bins). At `off` and at every dilute level they are 0. At `learned` they are as in EF1, and the arm `surprise_feed = off` stays.
- **`lived` returns (Y_clip, Y_raw) and the common flag.** Y_clip is clipped at ±2ℓ at a dilute level (the harness's data clip); Y_raw is unclipped. The flag f_s ∈ {0, 1} is the harness's common statistic for moment s (the shared decoder's 0.1-s surprise z̄²_s on unclipped targets, no gradient) at or above the stream's percentile at the drawn level code. The harness keeps it per frame in the cache, as it keeps the targets.
- **The keep test** (one per writer, seat and row) reads the raw innovation:
  - `common`: f_s = 1;
  - `own` (EF1's statistic, renamed **own-surprise**): |z_raw| ≥ κ_k, with z_raw the writer's standardised innovation on Y_raw (δ in S, ε̃ in C), and κ_k the stream's running percentile of |z_raw| per row group at the level code.
  
  A writer that passes writes **Y_raw** at the keep gain. Otherwise it writes Y_clip and the drawn level applies.
- **ℍ_t, the held entries:** 𝟙[|M_{t−1} − W₀| ≥ κ_h] ⊙ 𝟙[rank_j ≤ n_k]. κ_h is the stream's running percentile of |M − W₀| on touched entries, per row group, at the same level code. Same quantity, same units (CCEF3 S1; CCEF2 S4). The hold level is named κ_h, apart from the keep level κ_k (CCEF1 m3).
- **The percentile levels κ_k and κ_h are inputs, like ℓ.** They come from the harness's per-stream trackers: a fixed 128-bin log histogram over [10⁻³, 10³] per row group and statistic, without gradient, carried with the stream, warm after 10⁴ samples. Until then the keep and hold levels are inactive, and that share is logged. A critic who counts a tracker as a recurrence of the operation can take the fallback: a population table of the same percentiles, re-measured without gradient at every 10 % checkpoint and frozen live. It is stateless and keeps "higher level = rarer".
- **ψ is EE2's store clear probability** (CCEF2 S3). At each interaction start after the first, the store is cleared with probability ψ. EF1's read-correction exponent, also called ψ, is renamed **p_n**: V_t(k) = (Λ₀ + n_eff(k)^{p_n} ⊙ (Λ_t − Λ₀)₊)^{⊙−1} in the delta form.
- **Replays.**
  - A replayed record writes with its own stored noise logit, so it has the same ω as its late write.
  - The drift weight is d = ε̃²/(ν_d + ε̃²). At `off` and at every dilute level, **a record whose birth was flagged takes d₁ = 1/(ν_d + 1)**, the drift weight of an ordinary moment (ε̃² = 1, the calibrated mean). Unflagged records keep d (CCEF3 G2).
  - The standing's input is z_j = LN([ℓ_j; ε_j]) at `learned` and LN([ℓ_j; 0]) at `off` and every dilute level (G1).
- **The `gap_replay` budget:** g_t = b_gap · sigmoid(a_g + b_g log(Δt^clock + 0.01 s)) on gap steps, with b_gap ∈ {0, ¼, ½, 1} the operator's budget code (CCEF3 m5). b_gap = 0 is `gap_replay = off`.
- **The permanence floor** r_min reaches every setting through one row (§8): r_γ ≥ r_min in S; r ≥ r_min in C, cause, td and td-C; A ≥ log(2S₀ r_min) in vol.

**Hosted where-lists** are their EF files' where-lists, imported unchanged except:
- cause: ϖ; per-closing pooling of a;
- vol: the κ² factor; u's per-slot bias initialised at log(K/support), the expected log inverse touch rate (CCEF1 EF5-S2); μ a linear head, without softplus (signed);
- td: z² = δ²/((1 − γ²) ⊙ V̄k_{t−1} + ω_min); gains a and noise ω from c_{t−1}; B(τ) = softplus(head of φ(τ)) over the seven V rows, initialised at the diagonal times the AR(1) factor;
- td-C: ε̃² = δ²/(ǩ_{t−1}ᵀΛ̄^{⊙−1}ǩ_{t−1} + ω_{t−1} + γ² ⊙ v_t).

**Standard primitives used by name:** EF1's list, with "a J × J Cholesky solve" replaced by **a closed-form 2 × 2 solve, or a batched J × J LU solve in fp64 with a checked `cholesky_ex` fallback**, and with **exclusive prefix and suffix sums** added. Hosted settings add their files' primitives: EF5's κ(x) closed form; EF6's ordered discounts; EF4's log-sum normaliser.

### Identities behind the lines (each pinned by a unit test, §2.7)

1. **The gain without a square root** (CCEF1 m1; CCEF2 S1).
   - (I + ΠB)Π = Π(I + BΠ), so G = (I + ΠB)⁻¹Π = Π(I + BΠ)⁻¹, which is EF1's G. Where Π > 0 it also equals (Π⁻¹ + B)⁻¹.
   - The eigenvalues of ΠB are ≥ 0: for Π > 0, ΠB is similar to Π^½BΠ^½; a writer with π_i = 0 contributes a zero row and an eigenvalue 0. So det(I + ΠB) ≥ 1 and the solve never fails in exact arithmetic.
   - G is a rational function of π whose denominator is at least 1, so it is smooth at π_i = 0. Row and column i of G vanish there (chk.py (c)), and the derivative is finite (chk.py (d)).
   - The Cholesky form C(I + CBC)⁻¹C with C = Π^½ is the same matrix. Its autograd differentiates √π, which gives 0 · ∞ = NaN at π_i = 0; that path is removed.
2. **The certainty line is additive and exact** (CCEF1 S1).
   - On an unheld entry Λ̄_jΣ̄_j = 1. Write q_j = a_jᵀGa_j and x_j = a_jᵀG^{(−j)}a_j, with G^{(−j)} = (I + ΠB^{(−j)})⁻¹Π and B^{(−j)} = 𝐀 diag(Σ̄^{(−j)})𝐀ᵀ. Then B = B^{(−j)} + Σ̄_j a_ja_jᵀ.
   - By Sherman–Morrison, q_j = x_j/(1 + Σ̄_jx_j). Hence Λ̄_j/(1 − Σ̄_jq_j) = Λ̄_j(1 + Σ̄_jx_j) = Λ̄_j + x_j: EF1's (2C) equals (2C) here, the leave-one-out precision gain.
   - x_j ≥ 0, because G^{(−j)} is positive semidefinite. On held entries Ǎ = 0, so the increment is exactly 0.
   - **At J = 2**, with a₀ = a_{0j}, a₁ = a_{1j}, and b_uv = Σ_{k≠j} Σ̄_k a_{uk}a_{vk}:

     x_j = [π₀a₀² + π₁a₁² + π₀π₁ Σ_{k≠j} Σ̄_k (a₀a_{1k} − a₁a_{0k})²] / [1 + π₀b₀₀ + π₁b₁₁ + π₀π₁ Σ_{k<l; k,l≠j} Σ̄_kΣ̄_l (a_{0k}a_{1l} − a_{0l}a_{1k})²].

     Every term is a non-negative product or square (the denominator's last sum is Cauchy–Binet for b₀₀b₁₁ − b₀₁²), so **nothing cancels in fp32** (chk.py (a), (b)). Both sums run over the union of the two keys' supports, s ≤ 16 slots, so the cost is O(s²) per row.
   - **At J > 2** (store on), the code evaluates the same number as q_j/(1 − Σ̄_jq_j) with G and q in fp64. The subtraction then has relative error at most about 10⁻¹⁶ · πΣ̄ ≤ 10⁻⁸ at the largest evidence any level produces (n/ω_min = 10⁸). There is no clamp: the denominator is asserted positive, and its minimum is logged. The leave-one-out solve per touched (row, slot) would cost about 5 GFLOP per training step in fp64 (58,240 rows × up to 80 touched slots × one 10 × 10 solve), +2–4 GPU-hours per epoch at consumer fp64 rates. That is why the identity is used instead (T26′ pins the two equal).
3. **Off is off: per-moment weights do not read the written moment** (CCEF3 G1; the V6 test of T40).
   - A late write of moment s at bin h uses weights that are functions of (c_{w,s}, the lived time ΔT_h, the operator's row, the state). c_{w,s} sees frames up to s, and every frame of the target is later than s.
   - **The per-moment weights of a late write** are the evidence π = m φ ς/ω in C, and the gain β and its seat share in S. None of them reads the state's content: ω and β come from the ring, φ from lived time, and ς is 1 at off. So the weights applied to all seven of moment s's writes are invariant to every frame of its target, along the whole trajectory. The surprise feeds would break this, which is why they are 0 at off and dilute.
   - **The joint gain G also involves the certainty Λ.** Λ is a function of evidences and addresses only, never of any target value. It can depend on a target's frames only through where later moments are filed, because their keys come from contexts that saw those frames. Keys are indices, which may vary under every reading (CCEE3 §7). The test (T40) therefore checks the per-moment weights along the trajectory, and checks G with the later moments' keys held fixed.
   - **Replays.** A replayed record's target was absorbed into the state long before the present context selects it, so its weights are tested at the step, with the carried state held fixed. The replay writes only bins that closed by t − 1, so the present frame t, the only new input its weights see, lies in none of its targets. The two routes by which a replay weight would read the record's own size are removed at off and dilute: the birth surprise in the standing is masked, and a flagged record's drift weight is d₁.
   - **What is not a per-moment weight:** forgetting rates read the present context, which sees present frames. CCEE3's ruling on "weight" excludes rates, and the G5 table (§7) says what each setting's rates do with a moment's size.
4. **Hold has matching units and the criterion it states.**
   - ℍ compares |M − W₀| with a percentile of |M − W₀| in the same stream and row group, so its units match by construction. The level codes mean the same as everywhere else: higher is rarer (G4).
   - **Hold's criterion is always the accumulated deviation**, whatever the keep-criterion bit says. Non-singular content that has drifted far can be held, and a singular moment's entries are held only if its kept write moves them past κ_h. This is stated in the criterion table (§8.1).
   - Holding by provenance (exactly the entries a flagged moment wrote) would need a stored mask, a fourth assignment. It is not proposed.
   - Held entries are permanent up to displacement under `keep.decay = exempt` and `keep_vs_floor = exempt`: a held entry leaves the set only when a larger deviation in its row takes its place under the top-n_k cap (CCEF1 m3). The operator sees this; nothing is chosen.
5. **What (1C)/(2C) are.** For 𝒲 = the late writers, they are the exact posterior mean and the exact moment-matched marginal precision of all writers' observations under N(M̄, diag Σ̄) (EF1's identity, now in exact arithmetic for any J and in exact fp32 for J = 2). **With replays, Λ counts power-likelihood evidence at weight ς_R · d**, not a posterior precision: a replay re-observes a moment the map has already absorbed (CCEF1 m2). The read can also hear one moment twice, through its record and through the map. Both belong in the reading of A0 against A4.
6. **The ceiling**, unchanged in form: with r_min > 0, Λ ≤ Λ₀ + (2π_max + 2/ω_min)/(1 − e^{−r_minΔt}), with π_max = ς_max/ω_min (ς_max = 2 at learned, 1 at off and dilute, n at keep). At r_min = 0 there is no ceiling: that is the permanence floor's "none".
7. **Kept content is unclipped, and the hulls hold on it.** The slot forms stay in the hull of W₀ and the targets written, which are Y_raw for kept moments and Y_clip otherwise. The S delta form has no reflection, as before (Σ_iβ^i ≤ 1 after ς, keep and normalisation).
8. **G2's value is an ordinary record's gate.** E[ε̃²] = 1 when ω and Σ̄ are calibrated, so d₁ = d(ε̃² = 1) is what an ordinary moment receives. It needs no running state, which a stream mean gate would (T41 logs the stream's actual mean d beside d₁).

### Nestings, exact by flags (each pinned by a unit test)

EF1's table holds unchanged (EE1 with EG1's forms, GDN-λ, GDN-γ, GDN-κ and Longhorn eq. 6, two-rate, EB1, EC6, X3 B2, ED4/EE3 map, EE2 A2, A0, A4, A4′, A1/A1′, A8, `gain = scalar`). T27's frozen reference is now **EF1's step with EG1's forms**: the square-root-free gain, the additive (2C), per-moment weights from the ring, and the surprise feeds at learned only. Added:

| Arm | Flags | What it is | Test |
|---|---|---|---|
| **EE1-C/slot inside cause** | `second = cause`, `count_prior = off`, `lik = off`, `key_prior = head`, `resp_map = sparsemax`, D = 0, pooling per closing | EF1-C/slot bit for bit, at C_max = 4 (CCEF1 EF4-m1 makes this exact) | TC2 |
| **VOL-off inside vol** | `second = vol`, `vol_line = off` | a slot write with gain κ(e^{A₀+u}Δtπ) | TV3 |
| **EE1-S/slot at τ = 0 inside td** | `target = lived`, `rows = bins`, `second = spread` | EF1's (1S/slot) at τ = 0 (EF6's T7) | TT7 |
| **C/slot inside td-C** | `target = lived`, `rows = bins`, `second = cert`, `write_form = slot`, pooled delayed keys | EF1-C/slot bit for bit | TT19 |
| **EF1 (round EF)** | `gain_form = ef1` (test only) | EF1's Cholesky gain and subtracting (2C): equal to EG1 in fp64 wherever π > 0 and πΣ̄ < 10⁴ | T26′ |

---

## In words

- She keeps one map from "the lived context now" to "what each of us does in each of seven windows of the next minute". Each window, once lived, corrects the map along the key of the moment whose future it was. Read at the present key, the map is a forecast of both people. In the certainty setting it also says how sure that forecast is.
- What lasts is decided by size or by certainty; how a write lands is decided by correcting the recall or by moving each touched slot. The store keeps lived moments themselves and re-writes a few. The hold side lets the operator keep an entry whole. The write context lets the operator decide that his face may not set how much a moment counts or where it is filed. This is all EF1.
- **What v2 changes is how exactly this is computed, and when a moment's weight is decided.**
  - Certainty now only ever adds, so it never loses its value to rounding.
  - The joint write has no square root, so its gradient is finite everywhere.
  - How much a moment counts is decided when the moment happens, before any of its future is seen. With the operator's "off", nothing learned can then discount a moment for being unusual.
  - A kept moment is written as it was, unclipped.
  - Hold uses a level in the units of what it compares.
- **Three other operations run on the same code base as settings:** one that files a contradicting future under a new cause instead of overwriting; one that keeps how changeable each association is; and one that writes each moment's future from the map's own next forecast, to any horizon.
- Nothing names a slot, a cause, a future that matters, a situation or a feeling.

---

## 1. The frozen layout, and what changes

EF1 §1 is kept verbatim: rows, channels, groups, bins and widths, K = 128, sparsemax keys from stored logits, the pooled closing rule with C_max = 4, the precomputed closing schedule, the `lived` targets, G_τ and the H1 path. So is EF1 §1.1's ring of fixed blocks, written out of place and held by reference. The ring and `lived` change as follows.

### 1.1 Ring records (fixed fields per setting; written once at birth unless a field says otherwise)

| Field | Shape per record | Type | When | Why |
|---|---|---|---|---|
| write-key logits ℓ (and ℓ_w under a strict reading) | 2 × 128 (× 2) | bf16 | always (`target = lived`) | EF1 |
| **per-moment weight logits** from c_{w,s} | 2 × 16 (S: a_ρ 14 + a_π 1; C: a_ω 14; padded) | bf16 | always | G1: weights decided at the moment |
| cause code and new-cause logit | 2 × 65 | bf16 | `second = cause` | EF4 |
| **carried responsibility**, top 8 (index, value) | 2 × 8 × 2 | int16, bf16 | `cause_per = moment` | EF4-S1's sequential prior; the only field updated after birth, out of place at the closing positions |
| context c, for regrad | 2 × 512 | fp16 | arm `key_regrad = head` | CCEF2 F3 |

- With the store off, the ring holds at most three blocks of 600 steps: ≤ 3 × 600 × 2 × 144 ≈ 0.52 M numbers per stream (EF1: 0.46 M).
- The arm `key_regrad = head` adds 1.84 M fp16 numbers per stream (≈ 3.7 MB; ≈ 236 MB at B = 64).
- Store fields are EF1 §1.2's, plus the weight logits and a **flag bit** (the common flag of the record's frame, copied from `lived` for eviction under `common`).
- **Updating a field after birth** is an out-of-place `index_put` on the blocks that hold the closing positions. Earlier blocks are copied once per step only when such a field exists; at top-8 this is ≈ 0.06 M numbers per stream and step. Without `cause_per = moment`, the ring is written only at `head`, as in EF1.
- Under `target = td` there is no ring. The state carries the previous keys k_{t−1}, ê_{t−1} and the per-moment weights decided at t − 1 (EF6).

### 1.2 `lived`, with the raw targets and the common flag

- `lived(frames) → (Y_clip, Y_raw, m, f)`. Y_raw is the cached unclipped value (the cache has stored unclipped values since harness v3). Y_clip clips at ±2ℓ at a dilute level and equals Y_raw otherwise. f is the harness's common flag per moment.
- The live variant keeps trailing sums of both, and the flags of the last 64 s, so T24's live-against-training parity covers all four.
- The schedule's slice gains `Yr` and `f` beside `Y` and `m`.

### 1.3 Semantics pinned (EF1 §1.3, kept)

- A window cut at an interaction's end is dropped, not flushed.
- `write_steps = events` masks records, not steps.

---

## 2. Code-base structure

### 2.1 Modules

```
mapfamily/
  layout.py        Layout (EF1); + Rows: bins (G_tau) | discounts (ordered tau_h <= 1 day; A(tau), B(tau) heads of phi(tau))
  ring.py          Blocks (EF1); record fields per setting (1.1); out-of-place field update at closing positions
  schedule.py      Scheduler (EF1); slice adds Yr, f; live twin (T24)
  lived.py         Lived: (Y_clip, Y_raw, m, f); prefix and trailing sums; theta_N source argument
  keys.py          sparsemax, softmax, relu_l2; Key: encoder | posterior
  context.py       build_x (562), build_xw; LN + MLP 562 -> 576 -> 512; heads; per-stream select of c_w (F5)
  singular.py      sigma: keep first (raw target, keep gain) | off | learned | dilute(l) | discount(l); G2 value d1 for replays
  levels.py        the harness's level inputs: kappa_k, kappa_h per row group (trackers or the frozen table; no grad)
  writers.py       Target: lived (late writers from the schedule; replay writers) | td (previous moment, bootstrap target)
  hold.py          H (kappa_h, top n_k per row; no state); masked addresses; keep.decay; keep_vs_floor; keep_vs_drain
  second/size.py   forget_S (exact two-rate step; floor on r_gamma), gain_S (weights from the ring; normalisation), write_S
  second/cert.py   forget_C, evidence, cert_write: kalman2 (closed form) + cert_inc2 (additive, sums of squares),
                   kalman_joint (fp64 LU, cholesky_ex fallback, scalar last resort), slot_C; var_read (p_n)
  second/cause.py  EF4's module behind the Second interface (resp, count, scatter, mix_read); cause_per; pooling per closing
  second/vol.py    EF5's module behind the Second interface (kappa, OU forget, vol line with kappa^2, read with P)
  second/spread.py EF6's module behind the Second interface (TD map and spread; (1 - gamma^2) z; B(tau) read)
  store/           scores.py, read.py (EF1); standing input masked at off and dilute; psi as clear probability
  core.py          MapCore(Entrant): eg1_step (pure); chunk forward, checkpoint every 25 steps (10 for A0 long runs)
  config.py        Flags (arms) and OperatorRows (u in R^35; 2.3); the supported-combination table (2.6)
  recipe.py        draws (harness v6, else v5 with the critics' corrections), curriculum, K4 phase, epoch trigger, gate checks
  tests/           T1-T50, TC1-TC9, TV1-TV9, TT1-TT21 (2.8)
```

`MapCore` implements EB6 §5.5's interface as in EF1 (`init_state`, `forward`, `extra_loss`, `logs`, and (mu_lin, var_lin) to the H1 hook). The additions to it are `sched` (EF1), `e_w` (EF1), and **`kappa_lv`**, the per-stream levels from `levels.py` ([B, 2, 14], no gradient).

### 2.2 Flags: arms the comparison chooses (one value per run), each with its code path

EF1 §2.2's table is kept: `second` (now size | cert | cause | vol | spread), `write_form`, `cert_line`, `tau`, `r_zeta`, `beta_norm`, `reach`/`rows`, `row_channels`, `key_map`, `closing`, `gap_rates`, `cov_form`, `evidence_clock`, `t_weight`, `robust`, `read_corr`, `slot_var`, `surprise_feed`, `maps`, `alpha_s`, `his_seat_loss`, `write_steps`, `store`, `gain`, `replay_evidence`, `replay_conf`, `store_reader`, `replays`. **Changed or new:**

| Flag | Values (first is the code's starting value; the comparison chooses) | What it selects |
|---|---|---|
| `surprise_feed` | on \| off | as EF1, **and forced off at `off` and at every dilute level** (G1) |
| `target` | lived \| td | late lived writes, or the TD bootstrap (EF6) |
| `rows` | bins \| discounts | G_τ over EE1's bins, or A(τ), B(τ) over learned discounts |
| `key` | encoder \| posterior | sparsemax of the key head, or cause line (1·c) at the context only |
| `key_regrad` | off \| head | far-bin filing gradient through the key head (CCEF2 F3) |
| `gain_form` | lu \| ef1 | `ef1` (EF1's Cholesky with √π and subtracting (2C)) exists **for T26′ only**; it is never trained |
| cause: `cause_per`, `count_prior`, `lik`, `key_prior`, `resp_map`, `resp_input`, `ctx_rows`, `ctx_share`, `mix_var`, `score_lik`, `alpha_scope` | EF4 §2.2 plus `cause_per = moment | bin` | EF4's arms, imported; values are EG2's |
| vol: `vol_line`, `vol_weight` (hgf \| none), `mu_sign` (signed \| nonneg), `vol_pe` (sq \| log), `gain_map`, `forget`, `read` | EF5's arms plus CCEF1's and CCEF2's | EF5's arms, imported; values are EG4's |
| td: `bootstrap`, `write_after_gap`, `spread`, `nstep`, `B_map` (learned \| diagonal) | EF6's arms plus CCEF1's | EF6's arms, imported; values are EG3's |

**Not flags** (reached through operator rows, §2.3, and drawn per stream): the hold side, the keep criterion, the write context, `keep.decay`, `keep_vs_floor`, the permanence floor, `gap_replay`'s budget, ψ and `cause_birth`. Choosing any of them by loss would decide what "kept", "permanent" or a K4 reading means (EF1's line, kept).

### 2.3 Operator rows: one input vector u ∈ ℝ³⁵ (harness v5's 28 slots, plus 3, plus 4 for the hosted settings)

EF3 owns the layout. If harness v6 (EG6) changes it, this map follows v6. Every code is 0 when its row is unset. **None has a value chosen here.**

| Slots | Row | EG1's map from the code to the operation |
|---|---|---|
| 1 | `self_write` | s^∘ on m, rows holding her features, once |
| 4 | `k4_write` (face, head, voice, words) | s^• per group on his rows, once |
| 1 | `k4_words_input` | words reach x_w or not |
| 1 | 1/ℓ | ς's dilute level; Y_clip at ±2ℓ; ω_min = ℓ⁻² |
| 1 | the learned bit | ς = Student-t weight; surprise feeds allowed |
| 1 | keep on | the keep test is active |
| 1 | keep level code {⅓, ⅔, 1} | κ_k = the stream's {99th, 99.9th, 99.99th} percentile of the criterion statistic; **κ_h at the same percentile of \|M − W₀\|** |
| 1 | keep budget code {⅓, ⅔, 1} | (n, n_k, N_keep) = (10, 1, 16), (30, 4, 64), (100, 16, 256) |
| 1 | `keep_criterion` | common (the harness's flag) or own (own-surprise in the map; EE2's standing in the store); **hold's criterion is never this bit** (§8.1) |
| 1 | `keep.decay` | exempt (held entries factor 1; kept records `ages = none`) or ages (held entries forget at their learned rate; kept records age) |
| 5 | K4 reading, one-hot | D172, (i), (ii-a), (ii-b), (iii) |
| 3 | `k4_scope` | which of his groups are covered |
| 3 | broader modifiers | (i) rates masked; (i) recall masked; `k4_evidence` (0 here: EF1 has no such path) |
| 1 | the floor code | r_min ∈ {0, 1/h, 1/10 min} (the permanence floor, every setting, §8) |
| 3 | store codes | `ring_seconds` {∞, 409.6, 64}; ψ {0, .1, .25, .5, 1}; **`gap_replay` budget {0, ¼, ½, 1}** in v5's n_gap slot (CCEF3 EF3-m5) |
| **1** | **hold bit** | the held entries ℍ are computed (only with keep on) |
| **1** | **`keep_vs_floor`** | exempt or reaches (acts only with hold, `keep.decay = exempt` and r_min > 0) |
| **1** | **(iii) target form** | "(iii), her targets kept" or "(iii), her targets excluded" (CCEF3 m2) |
| **4** | **hosted rows** | cause: `cause_birth` one-hot (erase, overlay; both 0 = learned) (2); td: `keep_statistic` (whole TD error / present part) (1); vol: `keep_changeability` wording bit (1) |

Two rows are never inputs (EF3 §2.2): `absence_clock`, which acts through Δt, and `partner_drain`, which is not drawn.

### 2.4 Tensors

EF1 §2.4 is kept, with these changes:
- the ring record grows by the weight logits (§1.1);
- x and x_w are [B, 2, 562];
- `kappa_lv` [B, 2, 14] enters per step;
- the schedule slice adds Yr [B, 2, 2, 7, 65] and f [B, 7, 4];
- the writers carry (y_clip, y_raw, f);
- C at J > 2 forms Bp and G in fp64 ([B, n_m, 2, 7, 65, J, J]; ≈ 47 MB at B = 64, J = 10, recomputed in the backward);
- C at J = 2 forms the support-restricted pair sums [B, n_m, 2, 7, 65, s, 3] with s ≤ 16 (≈ 0.2 GB in fp32 at B = 64, recomputed).

**Hosted state per stream** (equal state, two P × K matrices): cause (Λ, H) [n_m, 974, 128]; vol (M, A) [n_m, 2, 7, 65, 128]; spread (M, V) the same; td-C (M, Λ) the same.

### 2.5 Forward pass (24 lines; every setting and flag)

```python
# B streams; seats 0 her, 1 him; nm maps; rows (o,h,c) 2x7x65 (bins or discounts; cause adds 64 context rows); K=128; J writers per bin
def eg1_step(inp, sch, st, W, cfg):                                  # pure function of (inputs, schedule slice, state)
    st = tree_where(inp.reset, W.init_state(), st)                   # per-stream reset (EB6 §5.5)
    Z2, ring, kp, kw, E, rt, kb, wp = st                             # Z2: the second's two tensors; wp: td weights decided at t-1
    u = inp.u; lv = cfg.level(u); Tg = cfg.absence_clock(inp.dt, inp.gap, u)
    H = W.hold(Z2.M, inp.kappa_lv, u)                                # held: |M-W0| >= κ_h (same-unit percentile), top n_k; None if off
    Zb = W.second.forget(Z2, Tg, rt, inp.gap, H, E * lv.learned, cfg, u)   # exact in Δt; feeds only at 'learned' (G1); floor; held per keep.decay
    rec = ring.gather(sch.pos) if cfg.target == 'lived' else None    # [B,7,C,2,·]: write logits, weight logits, fields
    x = W.build_x(inp, Zb, rec, sch, kp, kb, u)                      # [B,2,562] read-context input
    hd = W.heads(W.mlp(LN(x)))                                       # c and every head
    hw = W.heads(W.mlp(LN(W.build_xw(inp, Zb, rec, sch, kw, u)))) if cfg.k4_phase else hd
    hw = tree_where(cfg.strict(u), hw, hd)                           # per-stream select, never a Python branch on a row (F5)
    wr = W.target.writers(rec, sch, Zb, hd, hw, wp, ring, Tg, inp, cfg, u)   # A [B,7,J,K]; y_clip, y_raw, m [B,nm,J,2,7,65]; f; weight logits
    wr = W.sing.apply(wr, Zb, inp.kappa_lv, lv, cfg, u)              # keep test first (raw y, keep gain); else off|learned|dilute; d1 (G2)
    Z1, E = W.second.write(Zb, wr, H, cfg, u)                        # the setting's lines (1),(2)
    k, q = W.key.read_key(hd, Z1, cfg, u)                            # encoder sparsemax, or the cause posterior at the context
    o, v, rho2, kb = W.read(Z1, k, ring, hd, inp, cfg, u)            # (3): item 0 from the second; + records when the store is on
    r = cat(W.Pi[0](o), W.Pi[1](rho2), W.Pi[2](W.second.mread(Z1, q)), W.Pk(kb), hd.c, -1)   # [B,2,864] -> W_z, VIB, D
    if cfg.target == 'lived':
        ring = ring.write(sch.head, hd.l, hw.l, hw.wlog, W.fields(hd, hw), eps=W.eps(wr, x, cfg), tag=u.partner)
        ring = W.second.update_fields(ring, sch, wr, cfg)            # cause_per = moment only; identity otherwise
    st1 = (Z1, ring, k, sparsemax(hw.l / W.T), E, W.rates(hd, cfg, u), kb, hw.wlog)   # wp: weights for td's next write
    mu, var = W.rows.h1(o, v, inp.tau_emb)                           # G_tau on bins, or A(tau), B(tau) on discounts
    return (r, mu, var), st1
```

**The helpers that changed** (each one where-list item, written out so the code is complete; shapes asserted in T30):

```python
def kalman_joint(Bp, pi):                                            # J > 2: G = (I + ΠB)^-1 Π in fp64; no square root
    Bp, pi = Bp.double(), pi.movedim(2, -1).double()                 # [B,nm,2,7,65,J,J], [B,nm,2,7,65,J]
    G, info = linalg.solve_ex(eye_like(Bp) + pi[..., :, None] * Bp, diag_embed(pi))   # batched LU; det(I + ΠB) >= 1
    G = 0.5 * (G + G.mT); bad = (info != 0)                          # symmetrise; failure share logged (expected 0)
    if bad.any(): G = where(bad[..., None, None], chol_active(Bp, pi), G)   # cholesky_ex of Π_a^-1 + B_aa, zeros off the active set
    return G                                                         # chol_active's own failures fall to Π/(1 + tr ΠB), logged

def cert_inc2(Sb, A, H, pi, sup):                                    # (2C) at J = 2: Λ - Λ̄ = aᵀ G^(-j) a, never a subtraction
    a = A.gather(-1, sup)                                            # [B,7,2,s]: both keys on their union support (s <= 16)
    S = Sb.gather(-1, sup)                                           # [B,nm,2,7,65,s]
    t = stack([S * a[:, :, 0] ** 2, S * a[:, :, 1] ** 2], -1)        # Σ̄_k a_uk², per slot
    b = excl_sum(t, dim=-2)                                          # Σ_{k≠j}: exclusive prefix + suffix sums (no subtraction)
    cr = pair_sq(S, a, excl=True)                                    # Σ_{k≠j} Σ̄_k (a0j a1k - a1j a0k)²            [.., s]
    cb = cauchy_binet(S, a, excl=True)                               # Σ_{k<l; k,l≠j} Σ̄_k Σ̄_l (a0k a1l - a0l a1k)²  [.., s]
    p0, p1 = pi.movedim(2, -1).unbind(-1)
    num = p0[..., None] * a[:, :, 0] ** 2 + p1[..., None] * a[:, :, 1] ** 2 + (p0 * p1)[..., None] * cr
    den = 1 + p0[..., None] * b[..., 0] + p1[..., None] * b[..., 1] + (p0 * p1)[..., None] * cb      # >= 1
    inc = scatter_to_K(num / den, sup)                               # [B,nm,2,7,65,K]; 0 off the support
    return inc if H is None else inc * ~H                            # Ǎ: held entries take no certainty

def cert_write(Mb, Lb, wr, H, inn, pi, cfg, W):                      # (1C),(2C) for J writers; held entries as constants
    if cfg.write_form == 'slot': return slot_C(Mb, Lb, wr, H, pi)    # C/slot with J = 10 raises: unsupported (CCEF2 m6)
    Sb = (1 / Lb) if H is None else (~H) / Lb; A = wr.A
    Bp = pair_contract(Sb, A)                                        # 𝐀 diag(Σ̄) 𝐀ᵀ per row [B,nm,2,7,65,J,J]
    if wr.J_eff == 2:                                                # batch-level: no replay carries evidence anywhere (T27 bitwise)
        G = kalman2(Bp, pi); dL = cert_inc2(Sb, A, H, pi, wr.sup)    # fp32 closed forms; hand-written backward recomputes both
    else:
        G = kalman_joint(Bp, pi); q = diag_AGA(G, A)                 # fp64
        dL = (q / (1 - Sb.double() * q)).float() * (1 if H is None else ~H)   # = aᵀ G^(-j) a exactly; min denominator logged
    z = (G.to(inn.dtype) @ inn.movedim(2, -1)[..., None])[..., 0]
    return Mb + Sb * einsum('bnohci,bhik->bnohck', z, A), Lb + dL

def apply(wr, Zb, kap, lv, cfg, u, W):                               # ς per writer: keep first, then the drawn level (override)
    z_raw = W.second.zscore(wr.y_raw, Zb, wr)                        # δ (S) or ε̃ (C) on the raw target
    keep = lv.keep & where(cfg.criterion(u) == 'common', wr.f[..., None], z_raw.abs() >= rowexp(kap.k))
    y = where(keep, wr.y_raw, wr.y_clip); z = W.second.zscore(y, Zb, wr)
    s = where(lv.off, 1., where(lv.learned, W.t_weight(z), lv.l * rsqrt(max(z * z, lv.l ** 2))))   # one dilute function
    s = where(keep, W.second.keep_factor(cfg, u), s)                 # C: n; S: gain 1-(1-β)^n (applied in gain_S)
    d = where(wr.flag_birth & (lv.off | lv.dilute), 1 / (W.nu_d + 1), wr.d)   # G2: a flagged record's d is an ordinary one's
    return wr.replace(y=y, sigma=s, keep=keep, d=d)
```

**Notes on the pass.**
- `gain_S` reads a_ρ and a_π from the record's weight logits (`wr.wlog`). The rest is EF1's: then ς, then β ← β/max(1, Σ_iβ^i).
- `evidence` reads a_ω from the record. v_g ē enters only at learned and never under a strict reading.
- `hold` is EF1's, with κ_h from `kappa_lv` and `warm(u)` from the tracker.
- `forget` applies r_min to r_γ in S and to r in C. Held entries get factor 1 under `keep.decay = exempt` and `keep_vs_floor = exempt`, e^{−Δt r_min} under exempt and reaches, and their learned rate under `ages`.
- **The keep test is on the raw innovation, the content written is raw, and the cap acts only below the criterion** (harness v5's joint rule; CCEF3 G3).

### 2.6 The hosted settings' interface

```python
class Second(Protocol):                        # second/: size | cert | cause | vol | spread
    rows: int                                  # P = 910, or P' = 974 (cause)
    weight_heads: dict                         # per-moment heads stored at birth (G1), e.g. {'rho': 14, 'pi': 1} | {'om': 14}
    ring_fields: dict                          # extra record fields (cause: code+logit; carried responsibility)
    def init_state(self, B, nm): ...           # two [B, nm, rows, K] tensors: equal state across settings
    def forget(self, Z, Tg, rates, gap, H, feeds, cfg, u): ...    # exact in Δt; floor; drain on gap steps; held per keep.decay
    def write(self, Zb, wr, H, cfg, u): ...    # the setting's lines (1), (2); returns (Z, E)
    def item0(self, Z, k): ...                 # (o, Σ̂0, ϱ) for line (3)
    def zscore(self, y, Zb, wr): ...           # the writer's normalised surprise (the own-surprise statistic)
    def keep_factor(self, cfg, u): ...         # what "counts as n" means here
    def update_fields(self, ring, sch, wr, cfg): ...   # identity unless a field is updated at closings
class Target(Protocol):                        # lived | td
    def writers(self, rec, sch, Zb, hd, hw, wp, ring, Tg, inp, cfg, u): ...   # -> Writers(A, y_clip, y_raw, m, f, wlog, J_eff, sup, replay)
class Rows(Protocol):                          # bins | discounts
    def h1(self, o, v, tau_emb): ...           # (mu_lin, var_lin) per horizon
class Key(Protocol):                           # encoder | posterior
    def read_key(self, hd, Z, cfg, u): ...
```

**Supported combinations.** Every other combination raises at construction, and a test checks that it does.

| Setting | `second` | `target` | `rows` | `write_form` | `key` | Lines |
|---|---|---|---|---|---|---|
| EF1-S, S/slot | size | lived | bins | delta, slot | encoder | (1S), (2S), (3) |
| EF1-C, C/slot | cert | lived | bins | delta, slot | encoder | (1C), (2C), (3) |
| EF4 | cause | lived | bins | (slot by construction) | posterior | (1·c)–(3·c) |
| EF5 | vol | lived | bins | (slot by construction) | encoder | (1·v)–(3·v) |
| EF6 | spread | td | discounts | (slot by construction) | encoder | (1·t)–(3·t) |
| EF6-C | cert | td | discounts | slot | encoder | (1·tC)–(3·tC) |
| EF6's N1 nesting | spread | lived | bins | slot | encoder | EE1-S/slot at τ = 0 (TT7) |

- `store = on` is supported for size and cert with `target = lived` only, as in EF1.
- `hold` is supported for size and cert only. The other settings raise if it is drawn, and their streams map the hold bit to 0, which T45 checks.
- **Not supported here, by design:**
  - cause × td ("causes of discounted futures", CCEF3) and vol × td (CCEF1's join 5): their slots (EG2, EG3) may add them behind the same interface, with a test;
  - cause or vol with the store, refused as more than three assignments (CCEF1, CCEF2).

### 2.7 Initial state and initialisation

EF1 §2.6, with these changes:
- the weight-logit heads are initialised as EF1's closing-time heads were;
- p_n = 0.95 in delta (EF1's ψ);
- the trackers start empty;
- κ_k and κ_h are inactive until warm;
- the hosted settings use their files' initialisations, plus u's per-slot bias at log(K/support) for vol (CCEF1 EF5-S2) and B(τ) at the diagonal times the stationary AR(1) factor for td (CCEF1 EF6-m2).

### 2.8 Unit tests (code tests, not experiments; nothing trains until all pass)

Tolerances are fp64 unless stated. **T1–T38 are EF1's**, kept with these amendments:
- T5 checks (2C) in the additive form against the brute posterior.
- T9 and T25 use the raw targets on kept moments.
- T23 now passes as written: `gradcheck` of `kalman2` + `cert_inc2` and of `kalman_joint` in fp64, at π = 0, with empty seats, J ∈ {2, 6, 10}.
- T27's frozen reference is EF1's step with EG1's forms.
- T29 uses κ_h from the tracker.
- T32 also checks that the surprise feeds are 0 at off and dilute.

| # | Test | Pins |
|---|---|---|
| T26′ | additive (2C) = EF1's subtracting form in fp64 to 10⁻¹²; in fp32 the additive form is within 10⁻⁶ of the fp64 value at πΣ̄ up to 10⁸ (the fp32 subtraction is off by > 1 % from 10⁶ and infinite at 10⁸, chk.py (b)); det ≥ 1 and numerators ≥ 0 in fp32; `gain_form = ef1` equals `lu` in fp64 where π > 0 | CCEF1 S1 |
| T28′ | `kalman_joint` (LU, fp64) against the brute posterior, J ≤ 10, random zero evidence; inputs π ∈ {0, 10⁸} in fp32: finite values and gradients; equal to `kalman2` at J = 2 to 10⁻¹²; a forced LU failure takes `chol_active`, which equals it; a forced `chol_active` failure takes the scalar gain, logged | CCEF1 m1; CCEF2 S1 |
| T39 | **live store parity:** a cached stream run through live blocks at a random phase offset gives the same read set, replay picks, eviction and compaction as training, bit for bit | CCEF2 m4 |
| T40 | **V6 at off and at each dilute level:** perturbing any frame in one moment's target window, run over the window, leaves every per-moment weight applied to that moment's writes unchanged (π or β with seat share, ω, the record's weight logits; G with the later keys held fixed); replays at the step with state held fixed (β^R, χ, standing, d); at off, the written content's derivative in the moment's size beyond 10 SD is at least half its value at 1 SD | CCEF3 G1 |
| T41 | at off and dilute, a flagged record's d = 1/(ν_d + 1) whatever its ε̃; unflagged records keep d; at learned, d is free; the stream's mean d is logged beside d₁ | CCEF3 G2 |
| T42 | keep with a cap (v5's compliance row): a moment that passes the criterion writes Y_raw at the keep gain at every ℓ; below it, H_ℓ acts on the clipped target; the criterion is read on the raw innovation | CCEF2 S4; CCEF3 G3 |
| T43 | ψ: at ψ = 1 the store is empty at every interaction start after the first; at ψ = 0 it is never cleared; the iterator's clear frequency equals ψ | CCEF2 S3 |
| T44 | K4 phase and keep codes: strict readings appear only on streams born after the phase starts, and keep codes only on streams born after the curriculum; T31 holds on those streams; c_w selected per stream equals a sub-batched run bit for bit | CCEF2 F4, F5 |
| T45 | u map: every code of the layout maps to the stated parameter (κ_k, κ_h, n, n_k, N_keep, hold, `keep.decay`, `keep_vs_floor`, r_min, ψ, `ring_seconds`, the `gap_replay` budget, the (iii) form, the hosted codes), round trip; hold is 0 on the settings that do not support it | CCEF2 m1 |
| T46 | **structural guard** (`seek.forecast`): the only consumers of the second state are `forget`, `write`, `read`, `build_x`'s summaries and the no-grad logs; no module outside the decoder consumes a linear functional of it; no gradient reaches the keys from any act-scoring or draft-scoring module (there is none; the test fails if one is added) | CCEF3 §7.5 (for every setting) |
| T47 | the permanence floor in every setting (r_γ, r, A's clip); `keep_vs_floor`: held entries decay at r_min under "reaches" and keep factor 1 under "exempt"; vol's kept −log n step respects the clip under "reaches" only | CCEF3 EF3-m4 |
| T48 | `gap_replay` budget: g ≤ b_gap at every Δt; b_gap = 0 equals `gap_replay = off` bit for bit | CCEF3 m5 |
| T49 | `key_regrad = head`: recomputed logits equal the stored ones at unchanged parameters; far-bin writes send gradient to the key head | CCEF2 F3 |
| T50 | the epoch trigger is computed from dev logs alone and is deterministic | CCEF2 S2, F2 |

**Hosted settings** (interface tests; they fix behaviour behind the interface, not values):

| # | Test | Pins |
|---|---|---|
| TC1 | (2·c) in natural form = (1C/slot), (2C/slot) with the key replaced by a, forgetting included (10⁻¹²) | EF4 T1 |
| TC2 | the EE1-C/slot nesting bit for bit at C_max = 4, with a per closing moment then pooled | EF4 T2; CCEF1 EF4-m1 |
| TC3 | equal likelihoods: P(new) = α(K_free/K)/(N + α) | EF4 T3 |
| TC4 | the read variance equals Σ_j q_j(1/Λ̃_j + (M_j − μ)²) | CCEF1 EF4-m2 |
| TC5 | `cause_per = moment`: with the likelihood off for h > 0, every bin's a equals a₀; with it on and the state frozen, the carried field equals the normalised product a₀ · lik₁ ⋯ lik_h | CCEF1 EF4-S1 |
| TC6 | exchangeability up to prototypes (EF4 T9); hull (T5); evidence conserved (T6); gap = substeps (T7); finiteness (T8) | EF4 |
| TC7 | K4 (i) and (ii) compliance (EF4 T11), with the codes and α taken from c under (i) and from c_w in the labelled broader variant | CCEF3 EF4 (i) labelling |
| TC8 | `cause_birth` override: at erase α = α_floor and, under erase, filing by context alone; at overlay α = A; the operator's value replaces α and never multiplies it | CCEF3 §7.3 (the interface only) |
| TC9 | V6 for cause (codes, α and ω decided at the moment) | CCEF3 G1 |
| TV1 | κ(x) satisfies κ²/(1 − κ) = x | EF5 |
| TV2 | at the Riccati fixed point, δ₂ = κ(Z² − 1) and w₂ = κ, so `vol_weight = hgf` is the HGF's level-3 step with σ₃ folded into μ | CCEF1 EF5-S1 |
| TV3 | VOL-off nesting; MOD-const; PH-off | EF5 |
| TV4 | OU identity; a gap is one step | EF5 |
| TV5 | hull after 𝒩 | EF5 |
| TV6 | the read's variance includes P = κ/π | CCEF1 EF5-m1 |
| TV7 | V6: ω, μ, u decided at t − 1 | EF5 V6 |
| TV8 | E[Z²] = 1 with one-hot keys at the calibrated A; the mean (ςZ)² − 1 is logged per key-support bin | CCEF1 EF5-m2 |
| TV9 | μ is signed (a gradient of either sign reaches it); `mu_sign = nonneg` reproduces EF5 as written | CCEF3 EF5-S1 |
| TT1–TT16 | EF6's T1–T16, imported (hull, V ≥ 0, discounted average, SR fixed point, variance fixed point, continuous-time γ, N1, N4, gap, finiteness, purity, seat swap, K4, override, ordered τ, Jacobian) | EF6 |
| TT17 | on an i.i.d. stream at the fixed point, mean z² = 1 per discount under the (1 − γ²) normalisation | CCEF1 EF6-S1 |
| TT18 | B(τ) ≥ 0; the variance read can fall below the diagonal sum | CCEF1 EF6-m2 |
| TT19 | td-C at `target = lived`, `rows = bins`, pooled keys = EF1-C/slot bit for bit | EF6-C nesting |
| TT20 | td-C: the bootstrap's noise uses γ² × the read variance at k_t; on an i.i.d. stream at the fixed point, mean ε̃² = 1 | CCEF1 join 4 |
| TT21 | V6 for td and td-C: gains and ω from c_{t−1}, which never saw frame t | CCEF3 EF6-S1 |

---

## 3. Shapes, parameters and cost

### 3.1 Parameters (n_m = 1)

| Block | S | C | Notes |
|---|---|---|---|
| LN + MLP 562 → 576 → 512 | 621,000 | 621,000 | EF1's 556 inputs with u at 35 codes (+6) |
| key and query heads, need G_n | 132,000 | 132,000 | EF1 |
| per-moment weight heads (S: a_ρ, a_π; C: a_ω), now written to the ring | 8,000 | 7,000 | the same heads as EF1's, moved in time, not added |
| other row-group and slot heads (rates; C slot forgetting) | 28,000 | 81,000 | EF1 |
| W₀; Λ₀ or τ factors | 117,500 | 117,500 | EF1 |
| readouts Π₀–Π₂, P_κ, L, G_n | 62,000 | 62,000 | EF1 |
| static biases, w_g, v_g, p_n, g (a_g, b_g) | 3,000 | 3,000 | EF1 |
| **Total, store off** | **≈ 0.97 M** | **≈ 1.02 M** | as EF1 (+6 k for u) |
| store | +70,000 | +70,000 | EE2's |
| **Total, store on** | ≈ 1.04 M | **≈ 1.09 M** | as EF1 |

**Hosted settings** use the shared context module (562 → 576 → 512) for paired comparisons, so their counts move slightly from their files: cause ≈ 0.94 M (EF4: 0.95 M with a 640-wide MLP); vol ≈ 1.0 M; spread (td) ≈ 1.0 M; td-C ≈ 1.0 M (C's heads, the discount and A(τ), B(τ) heads, no key-delay ring). The harness's VIB and decoder are not counted, as before.

### 3.2 Cost per frame (live, B = 1, both seats; multiply-adds)

| Item | Store off | Notes |
|---|---|---|
| MLP and heads | ≈ 1.0 M | ×2 seats |
| late write (J = 2) and decay | 1.5–3.5 M | EF1 |
| **additive (2C), J = 2** | **+0.2–0.3 M** | O(s²) per row on the union support, s ≤ 16 |
| read (both seats) | ≈ 0.6 M | EF1 |
| hold mask (when drawn) | ≈ 0.12 M | EF1 |
| **Total** | **3.8–5.9 M** | under 0.06 GFLOP/s at 10 Hz |
| strict K4 reading | +1.3 M | the second context pass |
| store on, one lived hour | 13–42 M | CCEF2's count of the scan (13–15 M) to EF1's upper bound; the fp64 J = 10 block adds ≈ 0.9 M fp64 multiply-adds per frame |

Live behaviour beyond the trained pool size (≈ 21 k records per session in training) is **untested**. A two-level scan (block summaries, then the records in the top blocks) is the live code path; T39 covers parity within the trained pool (CCEF2 m3). A live `ring_seconds` inside the trained range is one of the operator's choices, named and not chosen.

### 3.3 Training memory (peaks; my arithmetic from shapes, not measured)

| Entrant (B, L) | Peak | Note |
|---|---|---|
| S (64, 600) | ≈ 9 GB | EF1, CCEF2 |
| C (64, 600) | 10–14.5 GB | +≈ 0.3 GB for the support-restricted increments (recomputed in the backward) |
| C/slot (64, 600) | 9–12 GB | |
| A0 (64, 600) | 16–18.5 GB | the fp64 J × J block ≈ 47 MB per step, recomputed |
| **A0 in its K4 phase, B = 48** | **13–15.5 GB, ≤ 17 GB with the strict pass** | CCEF2 F6's repair: B = 48 from the phase boundary, where every stream is reset (F4), with the allocator's expandable segments |
| A0 long run (48, 1,208), checkpoint every 10 | ≈ 15–16.5 GB | |
| `key_regrad = head` arm | +≈ 0.25 GB | stored contexts |
| cause (64, 600 / 1,200) | 12–14 / 14–16 GB | EF4, CCEF2 |
| vol (64, 600) | 10 GB compiled, 15 GB eager | EF5, CCEF2 |
| spread (td) and td-C (64, 600) | 8–9 GB; ≈ C/slot | EF6, CCEF2 |

**Every arm fits one 24-GB GPU.**

---

## 4. Data and objective, and why it carries the Principles

- **Data.** The Seamless Interaction train split, as the harness serves it from training/data/loader.py's features: paired streams of both people's face, head and voice features at 10 Hz in 100-ms windows, interactions grouped per person, with gaps drawn from the harness's gap law (0 with p = 0.1, else log-uniform from 10 s to 1 day).
  - Chunks: L = 600 (one minute). Streams: B = 64 (A0 at B = 48 in its K4 phase and long run). Streams are carried across chunks and interactions and reset at a new life. Lives are 4–40 interactions long.
  - Validation and test: the harness's split, with `eval_disjoint` for the final evaluation. **No data was opened for this design.**
- **Objective:** the harness's L_total, which is the negative log-likelihood of both people's futures at H1 over **τ ∈ (0, 60] s** (τ_max = 60 s, CCEF2 F1), plus β_VIB · KL, plus α_s · the state read's own likelihood (arm), plus λ_• · his-seat loss (arm), plus the harness's auxiliary terms.
  - Loss targets are clipped at ±2ℓ at dilute levels. Scoring is on unclipped targets.
  - The primary metric is the 2–30-s band.
  - **The 60–120-s band is reported for every entrant and used in no rule** (CCEF2 F8). For bin settings it reaches the forecast only through the decoder, because G_τ ends at 60 s. For `rows = discounts` it reaches the forecast through A(τ), and it is trained only inside EF6's own nesting pair, at EG3's and EG6's decision.
- **Why this makes her state carry what brief.md's Principles ask** (EF1 §4, unchanged in substance):
  - The only path from a moment long ago to a forecast now is the state: the map, its second state and the store's records. A loss over 2–60-s horizons after gaps of up to a day pays only for state that keeps what predicts these two people.
  - **Learned, not derived:** what lasts (rates), how much a moment counts (the weight heads, decided at the moment), where it is filed (keys), which moments are re-lived (the replay query), and in the hosted settings when a new cause opens, how changeable an association is and how far ahead it looks: every one is a head trained by that loss. No behavioural law is written by hand. The forms (Kalman step, conjugate cause write, local-level gain, TD target) are stated primitives of the write, as the delta rule is.
  - **The operator** reaches only the rows of §8, through u, and never fixes a learned function to a value it was not trained over.
  - **The hold side and the keep criterion are the operator's, not the loss's.** The loss never sees a "kept" label.
- **What the state carries beyond a forecast** (CCEF3 §8): certainty and the information a moment gave (C); replay-restored certainty and the only replay inside an operation (store); and in the hosted settings, which of her causes this is and how new it is (cause), how changeable an association is (vol), and how much the outlook shifted (td). Each is a native quantity a later readout could attach to. None is named or wired here.

---

## 5. Recipe, gate, budget, decision rules and logs

### 5.1 Training recipe (per run)

- AdamW; lr ∈ {3·10⁻⁴, 1·10⁻³} at the gate, then cosine to 10 %; weight decay 0.01 (not on W₀, Λ₀ or the biases); bf16 MLP, fp32 state, fp64 for the J > 2 block; gradient clip 1.0.
- **One epoch (1.0·10⁸ processed steps) for every full run** (CCEF2 S2, F2).
- **A pre-registered trigger for a second epoch, for the final pick's main arm only:** its dev L_pred falls by more than one seed SD over the last 20 % of epoch 1. The second epoch continues at epoch 1's final learning rate, with no warm restart, and its own K4 phase in its last 20 %. Nothing else gets a second epoch. At 3 epochs everywhere the plan would cost ≈ 170–300 GPU-hours, so that is refused.
- **Curriculum:** the harness's (v5: the first 15 % of steps single-interaction, gaps ≤ 10 min).
- **Operator rows drawn per stream** from harness v6's table (EG6). Where v6 is silent, v5's draws apply with the critics' corrections:
  - ℓ: off, learned, 8, 4, 2 at 0.2 each (CCEF1 m4);
  - keep unset at p = 0.5, otherwise level × budget uniform, criterion ½ / ½, `keep.decay` ½ / ½ (CCEF3 m1, m4);
  - hold on at ½ when keep is set;
  - `keep_vs_floor` ½ / ½ where it acts;
  - r_min, ψ, `ring_seconds` and the `gap_replay` budget at equal shares;
  - `self_write` and `k4_write` at {0, ½, 1} with p (0.4, 0.2, 0.4), as CCEF3 EF3-m3 proposes, or v6's shares;
  - the hosted rows at equal shares on their own streams.
- **Keep and hold codes start only on streams born after the curriculum.** Before a stream's trackers are warm, keep and hold are inactive, and that share is logged.
- **The K4 phase** (CCEF2 F4, F5; CCEF3 m6):
  - it is the last 20 % of each run;
  - strict readings are drawn only for streams born after the phase starts, with equal shares D172, (i), (ii), (iii) at 0.25 each; (ii) splits 0.125 / 0.125 into (ii-a) and (ii-b) when the store is on; (iii) splits ½ / ½ into its two target forms;
  - a broader modifier rides on a stream with p = 0.2;
  - c_w is computed for every stream in the phase and selected per stream (no sub-batching);
  - A0 resets every stream at the boundary and runs the phase at B = 48.
- **Phase 0:** every unit test passes (T1–T50 with T26′ and T28′, and TC, TV, TT); the τ pre-run; a 1,000-step throughput run per arm and per hosted setting; a tracker warm-up check. 0.5–0.8 GPU-hours.

### 5.2 Gate (a one-epoch subsample, 1 seed)

- **Map runs (31):** EF1's 30 (§5.2 of EF1), plus `key_regrad = head` in C. The `ν = ∞` arm is the fixed off-level weight at learned.
- **Store runs (9):** A0, A1′, A1, A4, A4′, R-off, `gain = scalar`, R = 2, A8.
- **K4 gate runs (3):** C, S, and A0 at B = 48, each with the phase at strict shares.
- **Hosted settings: interface smoke only** (1,000 steps each for cause, vol, td, td-C: finiteness, throughput, logs). **No selection, no tuning:** their gates are their slots' (EG2–EG4).
- **Gate checks:**
  - every test passes in training;
  - the (2C) denominator's minimum is above 10⁻¹² in fp64 and no clamp exists;
  - the LU failure share is 0 (or is logged with `chol_active`'s share);
  - T40 holds on a held-out chunk at off and at ℓ = 2;
  - the tracker warm-up share is under 20 % of steps;
  - the far-bin share of writes whose key carries gradient is logged per bin.
- **Cost:** ≈ 0.1–0.25 GPU-hours per map run and 0.3–0.5 per store run. **6.5–14 GPU-hours.**

### 5.3 Budget, restated (one 24-GB GPU; CCEF2 F7's per-epoch figures, with C-delta arms +5 % for the additive increments)

Per epoch: S 1.7–3.0; C 2.9–4.9; C/slot 2.0–3.5; GDN 1.4–2.4; GDN-κ 2.5–4.2; EB1 0.5–0.8; ν = ∞ 2.9–4.9; A0 and A4 4.6–8.3; A1′ 0.5–0.8.

| Phase | Runs | GPU-hours |
|---|---|---|
| 0 | tests (EF1's, EG1's, hosted), τ pre-run, throughput, trackers | 0.5–0.8 |
| Gate | §5.2 | 6.5–14 |
| Full runs, 1 epoch, 1 seed | S, C, C/slot, the better of GDN-λ/γ, GDN-κ, EB1, ν = ∞ | 13.9–23.9 |
| K4 phase | inside each full run, +5–9 % with per-stream c_w | 0.7–2.2 |
| Bias run | EF1-C with the K4 draw over the whole run (never cut) | 3.2–6.4 |
| Seeds | S, C and the better GDN, 2 more each | 12.0–20.6 |
| Long runs | S and EB1 at L = 1,200 | 2.2–3.8 |
| Evaluation | every level, keep level, hold level and reading; the slice; the 60–120-s band | 1.5–3.0 |
| **First wave (store gated only)** | | **≈ 40–75, central ≈ 57** |
| Store tier, if A0 beats A2 at the gate by more than the GRU's seed spread | A0, A4, A1′ full (with the phase at B = 48), A0 one more seed, A0 long run at (48, 1,208) | +20–36 |
| **With the store tier** | | **≈ 60–111, central ≈ 86** |
| Reserved: the epoch-2 trigger | one arm, one seed | ≤ 5 |

- **About 2.4 days on one GPU at the centre for the first wave, and 3.6 days with the store tier.** EF1 booked 61–107 (central 82) for the same scope. The figures agree once the store tier is counted; v2's numerical forms cost under 5 %.
- **Not booked here** (their slots book them; listed so the joint total is visible): cause inside this code base ≈ 9–16 (gate 1.8–3.0 plus full and nesting runs sharing C/slot, CCEF2); td with the band ≈ 21–37 (second wave); vol ≈ 21–36 (second wave); td-C ≈ 2.5–4.5 (one gate run and one full run beside C/slot).
- The GRU and the general baselines are the harness's and are not booked here.

### 5.4 Decision rules (fixed before any run)

EF1's rules 1–7 hold, amended:
1. **A setting counts only if it beats its nesting arm** on the primary metric at 2–30 s, on interactions k ≥ 2 of a life, by more than both twice the seed SD and the bootstrap half-width (interactions resampled). The pairs are S against GDN-λ/γ and two-rate; C against GDN-κ; C against S; slot against delta per setting.
2. **Every level side by side:** innovation levels (off, learned, 8, 4, 2) × keep levels (unset; three levels × three budgets) × hold (off, on). **No level is the headline.** A rule that flips sign between levels is reported as level-dependent, with the levels named. **The G5 column (§7) is printed beside every level.**
3. slot replaces delta in a setting only if rule 1 holds at every level.
4. **The store:**
   - A0 counts if it beats A2 under rule 1 at every level, **and** beats A1 and A1′ under store loss **at ψ = 1** (EE2's definition; CCEF2 S3) and under `ring_seconds = 64`;
   - A4 decides whether replay raises certainty;
   - R-off and R = 2 follow EF1.
   - A0's result is read with identity 5's labels: power-likelihood evidence, and one moment heard twice.
5. **Across families:** the slice D172, keep unset, hold off, `partner_drain` unset, store off, `gap_replay` budget 0 (CCEF3 EF3-m7, ruled neutral). Strict readings, keep and hold levels are compared within the family only.
6. **Strict readings:** D172, (i), (i) with recall masked, (i) with rates masked, (ii-a), (ii-b), (iii) with her targets kept, (iii) with her targets excluded. Each reports the loss on his covered rows and on her rows separately. Every cost carries the bias run's sentence (harness v5 §4).
7. **Epochs:** the trigger of §5.1 only. No other run is extended.
8. **Hosted settings** are each compared with their nesting arm inside this code base under rules 1–3, by their own slots. Nothing here selects a value of theirs.
9. Logs decide nothing (§5.5).

### 5.5 Logs

EF1 §5.5's logs, plus:
- the (2C) denominator's minimum (J > 2) and the J = 2 increment's ratio to its fp64 value on a sampled row;
- the LU, `chol_active` and scalar fallback shares;
- T40's weights at off on a held-out chunk;
- the stream's mean replay drift weight beside d₁ (G2);
- tracker warm-up shares; κ_k and κ_h per row group and level; the held share and the share held without a keep trigger (accumulated deviation);
- kept moments' |Y_raw − Y_clip| per level;
- the far-bin share of writes whose key carries gradient (F3);
- c_w against c per reading;
- ψ's actual clear frequency;
- the epoch-trigger statistic.

---

## 6. Comparison with existing operations

EF1 §6's table holds. The rows below add what v2 and the hosted settings change.

| Mechanism | What it shares | What this code base adds or differs in |
|---|---|---|
| **Attention (with a KV cache)** | the store's read is attention over records; the ring is a cache | the map item competes in the same softmax; the cache holds lived **futures**; records are evicted by a learned standing; each record also carries the weights decided at its moment (v2) |
| **S4, Mamba** | input-dependent decay, exact over Δt | decay toward a learned population; per-entry certainty; late writes to delayed keys; a held side. Mamba's Δ is a present-input gate. Here how much a moment counts is fixed at the moment and applied when its future arrives, which no SSM separates |
| **Linear attention, DeltaNet, Gated DeltaNet, Longhorn** | (1S) nests GDN-λ/γ; GDN-κ with one seat is Longhorn's eq. 6; (1C)'s mean is Longhorn's proximal step | J writers in one exact step, with the **exact leave-one-out marginal precision in closed form** (identity 2). KDN's and KLA's diagonal precision is mean-field (CCEF1) |
| **Fast weights** | outer-product writes | targets are lived futures (or, under td, the map's own discounted forecast); bounded; per-row learned gains |
| **LSTM, GRU** | gated state; the harness's GRU is the baseline | an addressable state (K slots × rows) whose read gives a variance; gates exact over Δt |
| **NTM, DNC** | content addressing; usage-based allocation | allocation by the store's standing, or, under `cause`, **by an exact posterior over causes**; hold replaces free gates with an operator row |
| **Kalman, RLS, Bayesian fast weights** | (1C)/(2C) are one Kalman step for J observations, solved without a square root | forgetting toward a learned population; learned noise decided at the moment; delayed observations; replay labelled as power-likelihood evidence |
| **Latent-cause models, BOCPD** (hosted `cause`) | a CRP prior, an E- and an M-step | made differentiable, with a learned temporal kernel and learned prototypes, trained end to end; old causes are kept, which BOCPD cannot do (CCEF1) |
| **HGF, volatile Kalman filter** (hosted `vol`) | process noise as state; a volatility step | after the κ² repair, the HGF's level-3 step at steady state, in a keyed, trained memory; sign learned |
| **TD, successor features, γ-models, nexting** (hosted `td`, `td-C`) | TD(0) on discounted cumulants; multiple discounts | nexting as a fast-weight state inside a trained network, with learned ordered discounts, a variance recursion, both people as cumulants; td-C is per-association Kalman TD (Geerts et al.) with certainty in confirmations |

**What v2 can represent that EF1 could not:** nothing new in kind. EF1's function class is unchanged. v2 changes **which functions training can reach and keep**:
- certainty can rise past 10⁶ without silently losing its value;
- the joint write's gradient is finite where evidence is zero;
- with "off", no learned head can drift toward discounting unusual moments.

The hosted settings each change what the state represents (filing apart, changeability, outlook), as their files say. EF1's limits are unchanged: no exact recall of one moment from the map (the store gives it within its window), and no intensities in continuous time.

---

## 7. Properties

- **Bounds.** S: |S| ≤ τ, the slot forms stay in the hull, and the delta form has no reflection. C: Λ ≥ Λ₀ and Λ is non-decreasing at a write (an additive increment ≥ 0); ceilinged under r_min > 0 (identity 6). The store is bounded by `ring_seconds` + N_keep.
- **Numerics.**
  - Nothing in C divides by a difference at J = 2.
  - At J > 2 the one difference is taken in fp64 and asserted positive.
  - No square root of evidence is taken anywhere.
  - det ≥ 1 in every solve.
- **Absence.** A gap is one step (rates exact over Δt). The drain acts only on named rows and only live. Replay over a gap is a function of Δt with a budget cap. Held entries follow `keep.decay`, `keep_vs_floor` and `keep_vs_drain`.
- **Determinism and parity.** The step is pure. Live equals training for the schedule (T24), the store (T39) and the identities (T27).

### 7.1 Size against persistence, per setting and level (CCEF3 G5; printed beside every level in rule 2)

"Off" removes every bound on how far one moment moves her at the write. What each setting's own law then does with the moment's size is in this table. None of it decides the switch: each entry is the operation's law, chosen by the comparison.

| Setting | off | learned | dilute at ℓ | keep (n) | keep with hold |
|---|---|---|---|---|---|
| **S** | a large innovation crosses τ, and its excess lands in the plastic part, which lasts: **larger lasts longer** | = off (S has no learned weight) | influence capped at ℓ, so the plastic excess is capped | gain 1 − (1 − β)^n with the raw target: it crosses τ at once | also never overwritten; decays per `keep.decay` and `keep_vs_floor`; permanent up to displacement under exempt |
| **C** | one confirmation whatever its size: **neutral** (Λ never reads a target; the surprise feeds are 0) | the Student-t weight makes a larger moment count less, in mean and certainty, so it is revised sooner; the surprise feeds, with learned sign, move the slot's forgetting | influence capped at ℓ; certainty weight ≤ 1 beyond ℓ, so it is revised sooner | n confirmations: n times harder to revise; it decays at the slot's rate, never below r_min | as S |
| **Store** | records live by age and a size-free standing: **neutral** | the standing reads the birth surprise, with learned sign | as off | kept records (N_keep) by the criterion; ageing per `keep.decay` | — |
| **cause** | a misfit opens its own cause and is kept apart; it lasts as long as its evidence and the rates allow | as off, with the Student-t evidence | evidence capped, so its cause is weak and fades | n × evidence and count: its cause returns readily | not supported |
| **vol** (signed μ) | a surprise moves its association's changeability **in the learned direction**: faster forgetting if the learned sign is positive, slower if negative | as off, with the Student-t evidence | (ςZ)² ≤ ℓ² limits the move, so with a positive learned sign a singular moment's content lasts **longer at a dilute level than at off** (CCEF3 G5) | −log n on A: it lasts about n times longer (unless the floor reaches it, `keep_vs_floor`) | not supported |
| **td, td-C** | one TD step: **neutral at the write**; bootstrapping later carries the revision back to the contexts that lead to it | the Student-t weight on the (1 − γ²)-normalised surprise (td) or ε̃ (td-C) | capped | n repeats, which travel backward through later bootstraps | not supported |

**Rates are not per-moment weights,** so they are outside G1's test. In every setting the forgetting rates read the present context, which sees present frames. A rate head could learn to forget faster after unusual stretches. That coupling is the operation's learned law, and it is reported through the logged rates per level, not removed.

---

## 8. Configuration table (operator rows; none decided here)

### 8.1 Rows

| Row | Codes (training range) | What it does here | Code path |
|---|---|---|---|
| `self_write` s^∘ | {0, ½, 1}, shares per v6 | multiplies m on her rows, once | `writers` |
| `k4_write[group]` s^• | {0, ½, 1} per face, head, voice; words in the K4 phase | multiplies m on his rows, once | `writers` |
| `k4_reading`, `k4_scope`, `k4_words_input`, broader modifiers, (iii) form | K4 phase (§5.1) | which heads read c_w (§8.2) | `build_xw`, `heads`, `read` |
| `innovation_bound` | off, learned, 8, 4, 2 at 0.2; `discount` at ℓ only if v6 draws it | ς's level, override semantics; the surprise feeds only at learned | `singular.py`, `forget`, `evidence` |
| **`keep_singular`** | unset p = 0.5; level {⅓, ⅔, 1}; budget {⅓, ⅔, 1}; criterion (common, own) ½ / ½; `keep.decay` (exempt, ages) ½ / ½; hold ½ | the keep test (raw target, keep gain); held entries; kept records | `singular.py`, `hold.py`, `store/` |
| `keep_vs_drain` | exempt / reaches (live only; the drain is not drawn) | whether the drain reaches held entries and kept records | `forget`, store eviction |
| **permanence floor** (EF1's `certainty_bounds`; EF5's `volatility_bounds` floor; EF6's `retention_bounds`) | r_min ∈ {0, 1/h, 1/10 min} | how permanent anything in the second state can become, every setting (table below) | `forget` |
| **`keep_vs_floor`** | exempt / reaches, ½ / ½ where it acts | whether the floor reaches held (or, in vol, kept) content | `forget`, `hold.py` |
| `ring_seconds` | {∞, 409.6, 64} | the store's recent window | store eviction |
| `store_persistence` ψ | {0, .1, .25, .5, 1}: **the probability that the store is cleared at an interaction start** (EE2's) | at ψ = 1 nothing survives an interaction; at 0 everything (within `ring_seconds`, N_keep) | store, iterator |
| **`gap_replay`** | budget {0, ¼, ½, 1} | caps g on gap steps; 0 is off; g is learned below the cap | `writers` |
| `own.time` / `absence_clock` | the harness's (raw in training; the zero gap trains "stopped") | the Δt the decays see | `absence_clock` |
| `partner_drain` (`mourn.drains`) | **not drawn**; live only | e^{−dΔt} on its object on gap steps | `forget` |
| `partner_maps` | one / per partner (live) | which maps a partner tag reads and writes | state indexing |
| `map_rebuild` | live only | rebuild M from the store's kept records, or (td) from the stored feature stream | store |
| `cause_birth` (hosted cause) | learned / erase / overlay, equal shares on cause streams | replaces α; under erase, filing by context alone (the interface for EG2) | `second/cause.py` |
| `keep_statistic` (hosted td) | whole TD error / present part, ½ / ½ when keep is set | what "singular" means in td | `second/spread.py` |
| `keep_changeability` (hosted vol) | the kept moment's −log n on A, or none, ½ / ½ when keep is set | whether keep also makes the association less changeable | `second/vol.py` |
| ϑ_N (`need_acts_stored`) | — | **no effect**: there is no generator of her own acts in any setting | `lived`'s source argument |
| `seek.forecast` / L27 | listed, **not wired**; T46 keeps it unwired by construction | — | — |

**The keep criterion** (CCEF3 G3, S1; CCEF2 S4). One harness-owned common statistic; each setting's own statistic beside it; **no default** (CCEF3 m1).

| Where | `common` | `own` |
|---|---|---|
| Map keep factor (S gain, C confirmations; hosted keeps) | the harness's flag: the shared decoder's 0.1-s surprise z̄² on unclipped targets, at the stream's percentile for the level | **own-surprise**: the writer's \|z_raw\| (δ in S, ε̃ in C; td's TD error by `keep_statistic`; cause's birth mass b) at the stream's percentile per row group |
| Store's kept records | the flag of the record's frame | EE2's learned age-free standing, at its percentile |
| **Held entries (hold)** | **always the accumulated deviation \|M − W₀\| ≥ κ_h**, at the same level code's percentile of the same quantity, top n_k per row, **whatever the criterion bit says**. Content that drifted far without a singular moment can be held. Holding by provenance would need a fourth assignment and is not proposed | (the same) |

**The permanence floor, one row, per setting** (CCEF3 EF3-m4):

| Setting | What r_min bounds | Where `keep_vs_floor` acts |
|---|---|---|
| S | r_γ ≥ r_min (the plastic part's decay; r_λ ≥ r_γ follows) | held entries under `keep.decay = exempt` |
| C, C/slot | r ≥ r_min (forgetting toward Λ₀, W₀) | held entries under exempt |
| cause | the forgetting of η ≥ r_min | n/a (no hold) |
| vol | A ≥ log(2S₀ r_min), i.e. the OU reversion e^{A}/2S₀ ≥ r_min | the kept moment's −log n step: under exempt it may pass the clip; under reaches it may not |
| td, td-C | retention r ≥ r_min | n/a |
| store | n/a: bounded by `ring_seconds` and N_keep; kept records age per `keep.decay` | n/a |

At r_min = 0 there is no floor in any setting. No value of the floor or of `keep_vs_floor` is chosen.

**Object of the drain:** EF1's, unchanged.
- `maps = one`: the other person's rows in her map, which also mixes what his seat wrote about her.
- `maps = two`: his seat's map.
- `partner_maps = per partner`: that partner's whole lived part, his alone.
- The store: records tagged with him.
- Hosted settings: their files' objects (cause: his pool under per-partner, with `partner_drain_scope`; vol: with `drain_changeability`; td: the other person's rows, row-local, so a drain never travels into her rows).

**Erasing or overlaying** (the owed row):
- **Erase:** every write revises in place, in every setting.
- **Overlay:** store records and held entries; under the hosted cause setting, a contradiction filed into another cause. There the line is learned through `cause_birth`, whose erase side (α_floor and filing by context alone) is the interface EG2 needs (TC8).
- No separate switch is invented, and no side is a default.

**Switches with no place in any setting here:** `ache.ages` (beyond `keep.decay`), `detach`, `letgo.*`, `hostile.binds`, `protest.valued`, `bond.any`, L25, `omission.stings`, `attn.feeds`, `disclose.valued`, K4b, K9/Q36, `send_snippets`, the habit exponents, guests' templates, and the prior pull on means. They are listed so that nobody assumes they are wired.

### 8.2 K4 readings and the write context (CCEE3 §7 ruling; CCEF3 m2)

| Reading | Read context c | Write context c_w | Label |
|---|---|---|---|
| **D172** | everything | ≡ c | the base reading |
| **(i)** | everything | the per-moment weights stored at birth (gains, seat shares, ω), replay weights (β^R, the query that sets χ), eviction (ε_j, standing); **keys and rates from c**; `k4_reading` = 1 | strict |
| (i), recall masked | his rows of stored values masked at the read | as (i) | **broader** |
| (i), rates masked | as (i) | rates also from c_w | **broader, labelled** |
| **(ii-a)** | his rows masked at the read | (i) plus the write-key logits ℓ_w | strict |
| **(ii-b)** | everything | (i) plus ℓ_w; ℓ also stored | strict |
| **(iii), her targets kept** | everything | every write quantity, rates included | **narrower than (iii) in its target half**: her rows' targets are recorded futures his face moved |
| **(iii), her targets excluded** | everything | as above, and m = 0 on her rows | **faithful to (iii) on recorded data**, at the cost of learning nothing of her rows in that stream |

- Neither (iii) form is chosen; both are drawn ½ / ½ inside (iii)'s share.
- **The word clause:** both recorded readings (w-L, w-V) are met at `k4_write[words]` = 1, because nothing here credits an act. 0 is the broader third reading, labelled.
- **"Weight" in (i)** covers per-moment weights only, never forgetting rates. Because v2 stores the weights at birth from c_{w,s}, (i)'s weights are fixed at the moment from a context with his covered groups removed, which is exactly the ruling.
- **Hosted settings under (i)** (labels for EG2–EG3):
  - cause's codes and α are filing (indices): from c is faithful, and from c_w is the labelled broader variant (CCEF3 on EF4);
  - td's retention heads from c are faithful, and from c_w is "(i), rates masked", labelled (CCEF3 on EF6);
  - under (ii), td's bootstrap key k_t comes from c_w (EF6 §8).

---

## 9. The hosted settings: what this file fixes and what it leaves

**Hosting means:** each setting runs on this code base's layout, `lived`, schedule, ring, context, ς, levels, K4 path, u and harness hook. It is selected by `second`, `target`, `rows` and `key`, and it has interface tests (TC, TV, TT). **It is not tuned:** no arm is chosen, no gate is run here, and the initialisation is its file's. The deepened forms (EG2 for cause, EG4 for vol, EG3 for td) enter by replacing the module behind the interface, keeping the tests that pin the interface.

| Setting | Lines | Repairs placed at the interface | Left to its slot |
|---|---|---|---|
| **cause** (EF4) | (1·c)–(3·c) | the ring field for the carried responsibility and `cause_per = moment \| bin` (CCEF1 EF4-S1); a per closing moment, then pooled (m1; makes TC2 exact at C_max = 4); the read with Λ̃ (m2); `cause_birth` as an operator code that replaces α, with filing by context alone at erase (CCEF3 §7.3's interface); codes and α decided at the moment (G1); capacity logs (K_free = 0 share, birth mass there; m3) | whether `moment` replaces `bin`; drawing and scoring `cause_birth` at every level; the TD-target variant; the η count for a ruling; the paired long run |
| **vol** (EF5) | (1·v)–(3·v) | κ² weighting as `vol_weight = hgf \| none` (CCEF1 EF5-S1, TV2); u's per-slot bias at log(K/support) and `forget = free` as an arm (S2); μ signed by `mu_sign` (CCEF3 EF5-S1); the read with P = κ/π (m1); `vol_pe = sq \| log` (CCEF2's glitch-robust arm); `keep_changeability`; the floor as A's lower clip with `keep_vs_floor` | which arm wins; the log-error centring; whether the OU tie is kept for forgetting |
| **td** (EF6) | (1·t)–(3·t) | z normalised by (1 − γ²)V (CCEF1 EF6-S1, TT17); B(τ) for the variance (m2, TT18); gains and ω from c_{t−1} (CCEF3 EF6-S1, TT21); T46's structural guard (CCEF3 §7.5); `keep_statistic`; the 60–120-s band through A(τ) (reported) | the carry-across-gaps metric; `nstep = ring`; the softmax-mixture A(τ); the join with vol's changeability |
| **td-C** (EF6-C) | (1·tC)–(3·tC) | the bootstrap's noise ω + γ²v_t from C's own read variance (CCEF1 join 4, TT20); certainty labelled power-likelihood (correlated pseudo-observations); the nesting with C/slot (TT19) | whether it is the main td arm beside the averager (EG3's slot) |

The handle row CCEF3 asked for td, written here because the setting is hosted: **"R1-effect in td: w · M at her counterfactual key; sits at `seek.forecast` / L27; not proposed, not wired."** T46 makes "not wired" hold by construction in every setting. If the operator ever sets `seek.forecast` on, the record's neutral "off" form (the interventional direct effect, rounds CF–CH) must be computable before "on" is wired. That is a note beside the switch, not a decision.

---

## 10. Ablation predictions (Principle 5; stated, not tested)

EF1 §9's predictions hold. Added:
- **The additive (2C) against EF1's form** (`gain_form = ef1`, fp32; a code check, not a training arm): identical below πΣ̄ ≈ 10⁴; above it, EF1's Λ is low by the share in chk.py (b), which shows on keep streams at off (ω_min = 10⁻⁶) as forecasts too wide after a kept moment.
- **Weights at the moment against weights at closing** (G1): no difference at learned and dilute on the average metric. At off, decided-at-closing weights would let ω grow on extreme moments, which the off-level columns of the keep and singular-evening tables would show as dilution where none was set.
- **Unclipped keep:** at ℓ = 2 with keep set, kept moments' content differs from the clipped content by the logged |Y_raw − Y_clip|. Keep moves the level columns, not the average.
- **Hold by percentile:** hold fires at about the level's tail share on every level code, where EF1's SD levels almost never fired at ℓ ≤ 4. The held share without a keep trigger is about the same as the held share, because hold's criterion is accumulated deviation.
- **`key_regrad = head`:** improves bins 5–6 at decimation 1 more than other bins, if far-bin filing matters.

---

## 11. Ingredients (cited to the X-files) and what was left out

**Ingredients:**
- EF1's: X3 (Kalman, RLS; B2 per association) for (1C), (2C) and the slot forms; X2 (two-rate consolidation) for (1S), (2S); X5 (delta rule, Gated DeltaNet, Longhorn) for the nestings; X6 (episodic stores, replay) for the store; X1 (predictive coding, surprise) for ε̃, z and the keep criterion; X4 (Student-t, robust filtering) for ς; EE3's keep masks, repaired.
- **New in v2:** no new ingredient. The square-root-free gain and the leave-one-out precision are exact rewrites of X3's step (identities 1, 2). The weights decided at the moment are X1's "precision set before the error is seen", applied to the write (EF5's V6 discipline, CCEF3 G1).
- **Hosted, through their files:** X3 A1 and B5 (slots as Gaussians with mass; mixtures of exponentials) and the latent-cause and changepoint sources (EF4); X1 and X3 on volatility and the three-factor rule (EF5); TD, successor features and nexting (EF6).

**Left out:**
- a leave-one-out solve at J > 2 (replaced by the exact identity in fp64);
- holding by provenance (a fourth assignment);
- a learned allocator;
- a generator of her own acts (so ϑ_N has no effect and (iii)'s target half has only its two labelled forms);
- `seek.forecast`;
- EF1's 8 pruned flags (second wave);
- the hosted joins cause × td and vol × td (their slots may add them);
- cause or vol with the store, which would be more than three assignments.

---

## 12. What could reach Claude

Nothing is decided here. The read r and (μ, σ²) are the harness's outputs, and how they are worded for Claude is not this design's. **No fixed text for Claude is proposed.**

---

## 13. Objections from the EF critics against EF1, each with its repair and where it sits

| Objection | Repair | Where |
|---|---|---|
| **CCEF1 EF1-S1:** (2C) divides by 1 − Σ̄ diag(AᵀGA), clamped at 10⁻⁶; in fp32 it cancels | the additive leave-one-out form Λ_j = Λ̄_j + a_jᵀG^{(−j)}a_j. At J = 2 it is in closed form with sums of squares, the prefix/suffix sums accumulated over k ≠ j and never subtracted. At J > 2, q/(1 − Σ̄q) is taken in fp64 with no clamp and asserted positive | line (2C); `cert_inc2`, `cert_write` (§2.5); identity 2; T26′; private check (b) |
| **CCEF1 m1:** √π under autograd at π = 0 | G = (I + ΠB)⁻¹Π, solved by fp64 batched LU and symmetrised; `cholesky_ex` on active writers as a fallback (its share logged); the scalar gain as a last resort; J_eff = 2 dispatch to `kalman2` | line (1C); `kalman_joint`; identity 1; T23, T28′; checks (c)–(e) |
| **CCEF1 m2:** with replay, (1C)/(2C) are a power-likelihood count; the read hears one moment twice | identity 5 states the exact claim for the late writers and names replay "power-likelihood evidence at weight ς_R d"; A0's result is read with both labels | identity 5; §5.4 rule on A0; §6 |
| **CCEF1 m3:** one symbol for two thresholds; the ratchet | κ_h for hold, κ_k for keep; "held entries are permanent up to displacement" is stated in §7.1 and not decided | where-list; u slot 1; §7.1; §8.1 |
| **CCEF1 m4:** the ℓ draw | 0.2 each | §5.1 |
| **CCEF1 note:** line (3) is the store-on line | the count states store-on lengths for the code base and EE1's for the store-off arm | Count section |
| **CCEF2 S1:** NaN at π = 0; Cholesky fails at large π | as CCEF1 m1, plus T28′'s π ∈ {0, 10⁸} in fp32 with finite gradients and a forced fallback | §2.5; T28′ |
| **CCEF2 S2 / F2:** 3 epochs against a 1-epoch budget | 1 epoch; a pre-registered trigger for a second (final pick's main arm only; dev L_pred falls by > 1 seed SD over epoch 1's last 20 %); 3 epochs priced and refused | §5.1; §5.3; T50 |
| **CCEF2 S3:** ψ meant the opposite of EE2's | ψ is EE2's per-interaction clear probability, drawn and in u; rule 4 uses ψ = 1 at evaluation; the read-correction exponent is renamed p_n | §2.3; §8.1; T43; §5.4 |
| **CCEF2 S4:** keep with a cap; the clipped criterion; hold's units; the name "common" | `lived` returns Y_clip and Y_raw; the test reads the raw innovation; kept moments write Y_raw at the keep gain; κ_h is a percentile of \|M − W₀\|; `common` is the harness flag; EF1's z is `own-surprise` | §1.2; §8.1 keep-criterion table; T42; T29 |
| **CCEF2 minor 1:** the u layout | v5's 28 slots + the hold bit + `keep_vs_floor` + the (iii) form + 4 hosted codes = 35; the K4 one-hot has 5 entries; codes map to parameters | §2.3; T45 |
| **CCEF2 minor 2:** a Python branch on a per-stream row | c_w computed for every stream in the phase, selected by `torch.where` | §2.5 `build_xw`; T44 |
| **CCEF2 minor 3:** the live store grows without bound and meets pools larger than in training | the two-level scan as the live path; behaviour beyond the trained pool size reported as untested; a live `ring_seconds` inside the trained range is named as the operator's (not chosen) | §3.2 |
| **CCEF2 minor 4:** live store parity untested | T39 | §2.8 |
| **CCEF2 minor 5 / F3:** no far-bin filing gradient at decimation 1 | the arm `key_regrad = head` (stored c, recomputed logits); per-bin gradient share logged | §1.1; §2.2; T49; §5.5 |
| **CCEF2 minor 6:** `slot_C` at J = 10 is ≈ 300 MB per tensor | C/slot with the store is unsupported and raises | §2.5; §2.6 supported-combination table |
| **CCEF2 minor 7 / F6:** A0's K4-phase peak of ≈ 20.5 GB | B = 48 from the phase boundary, expandable segments: 13–15.5 GB, ≤ 17 GB | §3.3 |
| **CCEF2 minor 8 / F5:** c_w booked on 15 % of steps | the per-stream `where`: every phase step pays +≈ 10 % | §3.2; §5.3 |
| **CCEF2 F1:** τ_max | 60 s for every entrant; primary metric 2–30 s | §4 |
| **CCEF2 F4:** the K4 phase starts mid-life | strict readings and keep codes only on streams born after their start; reset at the boundary for A0 | §5.1; T44 |
| **CCEF2 F7:** per-epoch figures | used as given, with C-delta +5 % for the additive increment and fp64 | §5.3 |
| **CCEF2 F8:** the 60–120-s band | reported for every entrant, in no rule; trained only in td's own nesting pair (when hosted) | §4; §9 |
| **CCEF3 S1:** hold keeps by accumulated deviation, in mismatched units | stated in the keep-criterion table: hold's criterion is always accumulated deviation, whatever the bit; its level is a same-unit percentile per row group; holding by provenance is not proposed (a fourth assignment). The held share without a keep trigger is logged | where-list (ℍ); identity 4; §8.1; §5.5 |
| **CCEF3 m1:** "common (default)" | struck; ½ / ½; no default anywhere | §8.1; §5.1 |
| **CCEF3 m2:** (iii) narrower in its target half | two labelled forms, kept and excluded, ½ / ½ inside (iii), neither chosen; a test for each | §8.2; u; T31 |
| **CCEF3 m3 (G1):** the bin-0 gain reads its own innovation; ω reads ē | per-moment weights decided at the moment's birth from c_{w,s} (a context without that moment's target) and stored in the ring; the surprise feeds only at "learned"; ε_j masked at off and dilute | lines (1S), (1C) where-lists; §1.1; §2.5; T40 |
| **CCEF3 m4:** the draw differs from v5 | v5's shares and unclipped `lived`; `own-surprise` named; the harness's flag added | §5.1; §1.2 |
| **CCEF3 m5:** `gap_replay` lost "how many minutes" | a budget b_gap ∈ {0, ¼, ½, 1}, with g learned below it | §2.3; §8.1; T48 |
| **CCEF3 m6:** (ii) split with the store | 0.125 / 0.125 | §5.1 |
| **CCEF3 G1** (shared) | as m3; V6 as T40, with the rates excluded and stated | §7.1; T40 |
| **CCEF3 G2** (shared; EF1's analogue is the replay drift weight) | at off and dilute, a flagged record's d is d₁ = 1/(ν_d + 1), an ordinary record's weight, never 1 | §2.5; T41 |
| **CCEF3 G3** (shared) | the joint rule: kept unclipped, the rest diluted; every combination defined | §1.2; T42 |
| **CCEF3 G4** (shared) | percentile levels for keep and hold; `keep.decay` its own bit | u slots 1–3; §8.1 |
| **CCEF3 G5** (shared) | size against persistence per setting and level, printed beside every level | §7.1; rule 2 |
| **CCEF3 §7.6 ruling** (c_w under (i)–(iii)) | applied; "weight" means per-moment weights; rates from c; the labels of §8.2 | §8.2 |
| **CCEF3 EF3-m4** (the permanence floor, three names) | one row, per setting, with `keep_vs_floor` and no default | §8.1; T47 |
| **CCEF3 EF3-S1** (EF1 misrepresented in the harness's table) | §8.1 is written so it can be copied cell for cell: hold, `ages`, `keep_vs_drain`, overlay, `gap_replay`, ψ | §8.1 (for EG6) |

---

## 14. Objections to this file (mine)

1. **Decided at birth costs some expressivity at "learned".**
   - EF1's bin-0 gain could use the frame it writes. v2's weights see only the moment's own context, as EF5's do.
   - "Learned" keeps the surprise feeds, but a learned weight from the present frame is gone from every level.
   - EF5's result suggests the cost is small, but nothing here measures it.
   - Repair if it matters: an arm `weights_at = birth | present`, legal only at "learned". It is **not added**, because it would make "learned" a different function class from "off", and the comparison is between levels.
2. **At J > 2 the identity still takes one difference**, in fp64 and asserted. A sum-of-squares form for general J exists through the leave-one-out solve, at J times the cost. I did not take it: the fp64 margin covers πΣ̄ up to about 10¹³, and T26′ would catch a breach.
3. **Hold's percentile tracker needs warm-up.**
   - Before 10⁴ samples, hold is inactive.
   - Under ψ = 1, the trackers persist (they are harness-owned), but a fresh stream is cold.
   - Warm-up shares are logged. They could bias the held share low early in a stream.
4. **The hosted settings share this file's tests but not its gate.**
   - Their smoke runs check shapes and finiteness only.
   - A hosted setting could pass its interface tests and still fail to train. That is EG2–EG4's gate to run.
5. **The epoch trigger is one-sided.** It allows a second epoch for the final pick only, so the other arms' ranking is at one epoch. That is the intended comparison, stated.
6. **Correlated pseudo-observations in td-C and replay** make Λ a count, not a precision. Its read spread can be too narrow. The calibration of σ² is logged per setting and not repaired here.

---

## 15. Joins and hand-offs

- **EG2 (cause):** replaces `second/cause.py` behind the interface and keeps TC1–TC9. This file fixes the ring field for the carried responsibility, `cause_per`, the pooling per closing, the read with Λ̃, and `cause_birth` with its erase side.
- **EG4 (vol):** replaces `second/vol.py` and keeps TV1–TV9. This file fixes κ² weighting as an arm, μ's learned sign, the read with κ/π, `forget = free`, the floor as A's clip, and `keep_changeability` at "unchanged" meaning dA = 0. **Left to EG4:** CCEF3 EF5-m5's learned gain map.
- **EG3 (td):** replaces `second/spread.py` and keeps TT1–TT21. This file fixes the (1 − γ²)V normalisation, B(τ), gains from c_{t−1}, T46 and `keep_statistic`. **Left to EG3:**
  - `keep_spread` (CCEF3 EF6-m2) is not hosted here;
  - the join with vol is refused here (four assignments);
  - td-C as the main td arm is EG3's choice.
- **EG6 (harness v6):** owns u's layout. This file asks for 7 more slots and supplies the cells of §8.1 and §8.2 to copy, plus the §7.1 table as a column.
- **Refused here** (more than three assignments): cause × vol; cause or vol with the store; vol × td; EF2's coverage inside EF1.
- **Open:**
  - whether hold's accumulated criterion stands or a provenance hold is wanted (the operator's, not decided);
  - the live `ring_seconds`;
  - whether the second epoch fires;
  - every operator switch.

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
