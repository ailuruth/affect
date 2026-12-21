# EI1: the map code base v4, frozen for training

## Count and length, first

- **Count: three display lines and three assignments in every supported setting, write form and flag.** Same as EH1 and EG1. No setting gains a line. Nine settings are supported (S, C, cause, vol, td-spread, td-C in two write forms, vol × td, cause × td); each is its own three lines, and none is added to another.
  - **Convention:** CCEB1's, as kept by CCEC1–CCEH1: a linear map followed by one named primitive is a projection; a stated MLP, a convolution, a cumulative sum, a histogram count or a ring buffer is a primitive; a recurrence, or a selection that changes state, is an equation; one rule on a stacked state counts once; underbraced sub-expressions that are not stored are accepted; a per-setting table of closed forms counts as part of its line; the level-consistent centre c_ℓ counts as part of the line that uses it (CCEH1's ruling, about 16 tokens, on both sides of every comparison below).
  - **Bookkeeping without gradient stays outside the count** under CCEH1's four conditions (no learned parameter, no gradient, a histogram count or a no-gradient ratio of linear running sums, entering a line only as a level or as a scale of a where-list statistic). v4 adds two such objects, both ratios of exponentially decayed linear sums: the running normaliser of the frame surprise z_f and the running scale of the outlook shift. If a critic counted them as recurrences, every TD entrant since EG3 would count its trackers the same way, and the comparison would not move.
- **Longer or shorter than EH1.** Tokens on CCEG1/CCEH1's common footing: CCEH1's len.py, copied unchanged to /tmp/claude-0/EI1/len.py, run over EH1's, EH2's, EH3's and this file's display blocks. Ratios are the comparable quantity.

  | Line set | Parent as written | EI1 | Change |
  |---|---|---|---|
  | S: (1S), (2S), (3) | EH1 273 | 273 | **identical** |
  | C: (1C), (2C), (3) | EH1 354 | 354 | **identical** (the leave-one-out guard is a where-list item; (2C) as displayed already is the leave-one-out form) |
  | cause: (1·c)–(3·c) | EH1 300 (EG2's lines, log carry) | 298 (EH2's lines as written; EH2's labels carry 2 tokens fewer per line) | **−0.7 %** against EH1; **identical** to EH2 with labels normalised (292) |
  | vol: (1·v)–(3·v) | EH1 278 | 278 | **identical** (`vol_centre` at sg(ν) changes a where-list item) |
  | td-spread: (1·t)–(3·t) | EH1 257 | 257 | **identical** |
  | td-C: (1·tC)–(3·tC) | EH1 193 | 193 | **identical** |
  | **td-C/delta** (new combination) | — | (1C), (2C), (3·tC), already displayed | **no new block**: EH1's own lines with the TD target (CCEH1 join J1) |
  | vol × td: (1·tA)–(3·tA) | EH1 297 | 303 | **+2.0 %** (the level-3 clock φ^TD in (2·tA); the bracket's level read ς̃ on Z, which is free on this footing) |
  | **cause × td**: (1·x)–(3·x) | EH3 299 (reserved in EH1) | 316 raw; 310 with labels normalised to EH3's | **+3.7 %** against EH3 (the read's between-cause variance mapped through A(τ), CCEH1 EH3-m1) |
  | **All display blocks** | EH1 1,796; EH1 + EH3 2,095 | 2,116 | **+1.0 % against EH1 with EH3 hosted** (+0.7 % label-normalised). Against EH1's file alone +18 %, all of it EH3's three lines, now supported instead of reserved |

- **In short:** the lines EH1 owns are unchanged token for token; the hosted cause lines are EH2's as written; two hosted settings grow by 2–4 %, each from one repair a critic asked for. Every other v4 change is engineering (checkpointing, numerics, shapes, warm-up, synchronisation, names) or a where-list definition.

---

## The three equations

**One code base, one step.** A setting chooses:
- the second state: `second = size | cert | cause | vol | spread`;
- the target: `target = lived | td`;
- the rows: `rows = bins | discounts`;
- for size and cert, the write form: `write_form = delta | slot`.

**Writers** (per row; J per bin and step): store off, the two seats' pooled closing moments (J = 2); store on, plus 2R replayed records (J = 10); under `target = td`, each seat's previous moment t − 1 (J = 2, no ring).

### Setting S: size decides (EF1's lines, unchanged)

$$
\textbf{(1S) map}\qquad M_t \;=\; \underbrace{W_0+\gamma_t\odot(M_{t-1}-W_0-S_{t-1})+\alpha_t\odot S_{t-1}}_{\bar M_t}\;+\;\underbrace{\sum_{i}\operatorname{diag}\!\Big(\beta^i_t\odot m^i_t\odot\big[\,y^i_t-(\bar M_t\odot A^i_t)\,\mathbf 1_K\big]\Big)\,\hat A^i_t}_{U_t}
$$

$$
\textbf{(2S) elastic part}\qquad S_t \;=\; \operatorname{clip}\!\big(\sigma_t\odot S_{t-1}+U_t,\;-\tau,\;\tau\big)
$$

### Setting C: certainty decides (EG1's lines, unchanged)

$$
\textbf{(1C) map}\qquad M_t \;=\; \underbrace{W_0+\frac{\rho_t\odot\Lambda_{t-1}}{\underbrace{\rho_t\odot\Lambda_{t-1}+(1-\rho_t)\odot\Lambda_0}_{\bar\Lambda_t}}\odot(M_{t-1}-W_0)}_{\bar M_t}\;+\;\bar\Sigma_t\odot\Big[\mathbf A_t^{\top}\,\underbrace{\big(I_J+\Pi_t\,\mathbf A_t\,\mathrm{diag}(\bar\Sigma_t)\,\mathbf A_t^{\top}\big)^{-1}\Pi_t}_{G_t}\,\big(\mathbf y_t-\mathbf A_t\bar M_t\big)\Big]_{\text{row by row}}
$$

$$
\textbf{(2C) certainty}\qquad \Lambda_{t,j} \;=\; \bar\Lambda_{t,j}\;+\;\check{\mathbf a}_{t,j}^{\top}\,\big(I_J+\Pi_t\,\mathbf A_t\,\mathrm{diag}(\bar\Sigma^{(-j)}_t)\,\mathbf A_t^{\top}\big)^{-1}\Pi_t\,\check{\mathbf a}_{t,j}\qquad\text{(row by row; } \bar\Sigma^{(-j)}=\bar\Sigma \text{ with entry } j \text{ set to } 0\text{)}
$$

With `write_form = slot`, EF1's per-slot forms: Λ_t = Λ̄_t + Σ_i diag(π^i) Ǎ^i; M_t = M̄_t + Λ_t^{⊙−1} ⊙ Σ_i (diag(π^i) Ǎ^i) ⊙ (y^i 𝟏ᵀ − M̄_t).

### Line (3), the read (shared by S and C, both write forms and both store settings)

$$
\textbf{(3) read}\qquad \big(\mu^r_t(\tau),\,\sigma^{2\,r}_t(\tau)\big) \;=\; \big(L\,G_\tau\,o^r_t,\ (L\,G_\tau)^{\odot2}\,v^r_t\big)\;\oplus\;D_\theta\Big(\mathrm{VIB}\big(\Pi[\,o^r_t;\ \varrho^r_t;\ M_t q^r_t;\ \bar\kappa^r_t;\ c^r_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big),\quad \underbrace{\big(o^r_t,\ v^r_t+o^{r\,\odot2}_t\big)=\textstyle\sum_{i\in\{0\}\cup\mathcal R^r_t}\operatorname{softmax}_i\big(s^r_{i,t}\big)\,\big(V^r_{i,t},\ V^{r\,\odot2}_{i,t}+\hat\Sigma^r_{i,t}\big)}_{\text{per block } b}
$$

Item 0 is the second state's read at the seat's present key; items in 𝓡 are stored records (store on). With the store off the line is EE1's line (3) exactly.

### Hosted settings (each its own three lines)

**`second = cause`** (EH2's lines as written; state η = (Λ, H) on P′ = 910 + 64 rows; `key = posterior`; EH2's module):

$$
\textbf{(1·c) cause}\qquad \lambda^r_{i,h}\;=\;\log\operatorname{softmax}_j\!\Big(\lambda^r_{i,h-1,j}\;-\;\tfrac12\textstyle\sum_{p}O^r_{i,h,p}\big[\tilde\Lambda_{pj}\,(y^r_{i,h,p}-M_{pj})^2-\log\tilde\Lambda_{pj}\big]\Big),\qquad \lambda^r_{i,-1,j}=\log\!\big(\tilde n_j+\tfrac{\alpha_i}{K}\big)
$$

$$
\textbf{(2·c) write}\qquad \eta_t\;=\;\rho_t\odot\eta_{t-1}+(1-\rho_t)\odot\eta_0\;+\;\textstyle\sum_{r}\sum_{h}\sum_{i\in\mathcal C^r_{t,h}}\big(\pi^r_{i,h}\odot(\mathbf 1,\;y^r_{i,h})\big)\otimes e^{\lambda^r_{i,h}}
$$

$$
\textbf{(3·c) read}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=\Big(L G_\tau M_tq^r_t,\;(LG_\tau)^{\odot2}\big[(\tilde\Lambda_t^{\odot-1}+M_t^{\odot2})\,q^r_t-(M_tq^r_t)^{\odot2}\big]\Big)\oplus D_\theta\Big(\mathrm{VIB}\big(\Pi[M_tq^r_t;\,\tilde\Lambda_t^{\odot-1}q^r_t;\,M_t^{\odot2}q^r_t;\,c^r_t]\big),\kappa_t,\varphi(\tau)\Big),\quad q^r_t=e^{\lambda^r_{t,0}}\big|_{O=O_{\rm ctx}}
$$

**`second = vol`** (EG4's lines with the centre c_ℓ, as in EH1; EH5's module):

$$
\textbf{(1·v) content}\qquad M_t=\underbrace{W_0+e^{-\Delta t_t\,e^{A_{t-1}}\oslash 2S_0}\odot\big(M_{t-1}-W_0\big)}_{\bar M_t}\;+\;\sum_r \mathcal N_r\Big[\varsigma^r_t\odot\kappa\big(\underbrace{e^{\bar A_t+u^r_{i}}\odot\tau^r_{i}\odot\pi^r_t\odot K^r_t}_{X^r_t}\big)\Big]\odot\big(Y^r_t\mathbf 1^\top-\bar M_t\big)
$$

$$
\textbf{(2·v) changeability}\qquad A_t=\operatorname{floor}_{\mathcal A}\Big(\underbrace{A_0+e^{-\Delta t_t\,r_A}\odot(A_{t-1}-A_0)}_{\bar A_t}\;+\;\sum_r \mu^r_{i}\odot\kappa\big(X^r_t\big)^{\odot 2}\odot\Big[\big(\varsigma^r_t\odot Z^r_t\big)^{\odot2}-c_\ell\Big]\Big)
$$

$$
\textbf{(3·v) read}\qquad \big(\mu^r_t(\tau),\ \sigma^{2\,r}_t(\tau)\big)=\Big(L\,G_\tau\,M_tk^r_t,\ (L\,G_\tau)^{\odot2}\,(P^+_t+V_t)\,k^r_t\Big)\;\oplus\;D_\theta\Big(\mathrm{VIB}\big(\Pi[\,M_tk^r_t;\ P^+_tk^r_t;\ V_tk^r_t;\ M_tq^r_t;\ c^r_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big)
$$

**`target = td`, `rows = discounts`, `second = spread`** (EF6's lines as EG1 displays them; EH4's module):

$$
\textbf{(1·t) map}\qquad M_t=W_0+\rho_t\odot(M_{t-1}-W_0)+\textstyle\sum_{r}\big(a^r_{t-1}\,\hat e^{r\top}_{t-1}\big)\odot\Big(\big[(1-\gamma_t)\odot f^r_t+\gamma_t\odot\bar M_tk^r_t\big]\mathbf 1_K^{\top}-\bar M_t\Big)
$$

$$
\textbf{(2·t) spread}\qquad V_t=V_0+\rho_t\odot(V_{t-1}-V_0)+\textstyle\sum_{r}\big(a^r_{t-1}\,\hat e^{r\top}_{t-1}\big)\odot\Big(\big[\,\delta^r_t\odot\delta^r_t+\gamma_t\odot\gamma_t\odot\bar V_tk^r_t\,\big]\mathbf 1_K^{\top}-\bar V_t\Big),\qquad \delta^r_t=y^r_t-\bar M_tk^r_{t-1}
$$

$$
\textbf{(3·t) read}\qquad\big(\mu^r_t(\tau),\,\sigma^{2\,r}_t(\tau)\big)=\big(L\,A(\tau)\,M_tk^r_t,\ (L\odot L)\,B(\tau)\,V_tk^r_t\big)\;\oplus\;D_\theta\Big(\mathrm{VIB}\big(\Pi[\,M_tk^r_t;\ V_tk^r_t;\ M_tq^r_t;\ c^r_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big)
$$

**`target = td`, `rows = discounts`, `second = cert`, `write_form = slot`** (td-C = EG3-C as EH4 repairs it; state (M, Λ); no ring):

$$
\textbf{(1·tC)}\qquad M_t=\bar M_t+\Lambda_t^{\odot-1}\odot\textstyle\sum_{r}\big(\pi^r_t\,\check k^{r\top}_{t-1}\big)\odot\Big(\big[(1-\gamma_t)\odot f^r_t+\gamma_t\odot\bar M_tk^r_t\big]\mathbf 1_K^{\top}-\bar M_t\Big)
\qquad\qquad
\textbf{(2·tC)}\qquad \Lambda_t=\bar\Lambda_t+\textstyle\sum_{r}\pi^r_t\,\check k^{r\top}_{t-1}
$$

$$
\textbf{(3·tC)}\qquad\big(\mu^r_t(\tau),\,\sigma^{2\,r}_t(\tau)\big)=\big(L\,A(\tau)\,M_tk^r_t,\ (L\odot L)\,B(\tau)\,\Lambda_t^{\odot-1}(k^r_t\odot k^r_t)\big)\;\oplus\;D_\theta\Big(\mathrm{VIB}\big(\Pi[\,M_tk^r_t;\ \Lambda_t^{\odot-1}(k^r_t\odot k^r_t);\ M_tq^r_t;\ c^r_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big)
$$

**`target = td`, `rows = discounts`, `second = cert`, `write_form = delta`** (**td-C/delta, new as a supported combination**; CCEH1 join J1). The lines are (1C), (2C) and (3·tC) above, with no new block:
- writers: the two seats' moments t − 1 (J = 2), with 𝐀's rows the write keys k^r_{t−1};
- 𝐲: each seat's TD target (1 − γ_t) ⊙ f^r_t + γ_t ⊙ M̄_t k^r_t on the discount rows;
- Π: `td_evidence` (one return's information per discount-length lived);
- J = 2 takes the fp32 closed forms (`kalman2` and `cert_inc2`) on every row; there is no store under TD, so the fp64 path never runs here.

It is Kalman TD with the exact joint two-writer step and the leave-one-out marginal precision, in the semi-gradient form td-C/slot already uses (the bootstrap is a target, not a regressor). It nests td-C/slot exactly on one-hot keys in distinct slots, and at J = 1 its certainty line is EH5's forward-KL arm in the TD metric (a kinship, test `tdC.delta`).

**`target = td`, `rows = discounts`, `second = vol`** (**vol × td: one module**, owned here; EH4-A and EH1's (·tA) merged; CCEH1 EH1-m3, J2):

$$
\textbf{(1·tA)}\qquad M_t=\underbrace{W_0+e^{-\Delta t_t\,e^{A_{t-1}}\oslash 2S_0}\odot(M_{t-1}-W_0)}_{\bar M_t}+\textstyle\sum_{r}\mathcal N_r\big[\hat e^r_{t-1}\odot\varsigma^r_t\,\kappa\big(e^{\bar A_t+u^r_{t-1}}\Delta t_t\,\pi^r_t\big)\big]\odot\Big(\big[(1-\gamma_t)\odot f^r_t+\gamma_t\odot\bar M_tk^r_t\big]\mathbf 1_K^{\top}-\bar M_t\Big)
$$

$$
\textbf{(2·tA)}\qquad A_t=\operatorname{floor}_{\mathcal A}\Big(A_0+e^{-\Delta t_t r_A}\odot(A_{t-1}-A_0)+\textstyle\sum_r\mu^r_{t-1}\odot\phi^{\rm TD}_t\odot\kappa^{r\,\odot2}_t\odot\big(m^r_t\,\hat e^{r\top}_{t-1}\big)\odot\big[(\tilde\varsigma^r_t\odot Z^r_t)^{\odot2}-c_\ell\big]\Big)
$$

$$
\textbf{(3·tA)}\qquad\big(\mu^r_t(\tau),\,\sigma^{2\,r}_t(\tau)\big)=\big(L\,A(\tau)\,M_tk^r_t,\ (L\odot L)\,B(\tau)\,(V_t+P_t)(k^r_t\odot k^r_t)\big)\;\oplus\;D_\theta\Big(\mathrm{VIB}\big(\Pi[\,M_tk^r_t;\ (V_t+P_t)(k^r_t\odot k^r_t);\ M_tq^r_t;\ c^r_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big)
$$

**`second = cause`, `target = td`, `rows = discounts`, `key = posterior`** (**cause × td = EH3, now supported**; filing on one observation model; CCEH1 EH3-S1, EH3-m1):

$$
\textbf{(1·x) cause}\qquad a\big(y,O;\varpi\big)\;=\;\operatorname{softmax}_j\!\Big(\log\varpi_j\;-\;\tfrac12\textstyle\sum_{p}O_p\big[\tilde\Lambda_{pj}\,(y_p-\bar M_{pj})^2-\log\tilde\Lambda_{pj}\big]\Big)
$$

$$
\textbf{(2·x) write}\qquad \eta_t\;=\;\rho_t\odot\eta_{t-1}+(1-\rho_t)\odot\eta_0\;+\;\textstyle\sum_{r}\big(\pi^r_t\odot(\mathbf 1,\;y^r_t)\big)\otimes a\big(y^r_t,\,O^r_t;\,\tilde n+\alpha^r_{t-1}/K\big),\qquad y^r_t=\big[(1-\gamma_t)\odot f^r_t+\gamma_t\odot\bar M_t\,\bar q^r_t\,;\ \tilde x^r_{t-1}\big]
$$

$$
\textbf{(3·x) read}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=\Big(L\,A(\tau)\,M_tq^r_t,\;(L\odot L)\big[B(\tau)\,\tilde\Lambda_t^{\odot-1}q^r_t+\textstyle\sum_j q^r_{t,j}\big(A(\tau)(M_{t,j}-M_tq^r_t)\big)^{\odot2}\big]\Big)\oplus D_\theta\Big(\mathrm{VIB}\big(\Pi[M_tq^r_t;\,\tilde\Lambda_t^{\odot-1}q^r_t;\,M_t^{\odot2}q^r_t;\,c^r_t]\big),\kappa_t,\varphi(\tau)\Big),\quad q^r_t=a\big(\hat x^r_t,O_{\rm ctx};\tilde n+\alpha^r_t/K\big)
$$

- (1·x) is a function (the posterior over causes for one moment), evaluated three times: the moment's filing (inside (2·x)), the bootstrap posterior q̄ on the forgotten state, and the read's q. One function at three arguments is one equation (CCEH1, CCEH3 on EH3).
- (2·x) writes each seat's moment t − 1 once, with its one posterior, on all 974 rows: one cause per moment by construction (EH3's identity X1).
- (3·x) is EH3's mixture read with **the between-cause variance mapped through A(τ) exactly**: the law of total variance at horizon τ needs Var_j(A(τ)M_j), which differs from B(τ)[Σq_jM_j² − (Mq)²] whenever A(τ) mixes discounts with signed weights (CCEH1 EH3-m1). The within-cause noise is mapped by B(τ) ≥ 0, and L by L ⊙ L, as every read in this code base maps it.

**Refused, as before** (each would be four assignments): cause × vol; cause × td × vol; cause or vol with the store; EG5's count inside this code base; td with V and Λ together.

### The where-list: what v4 changes (EH1's items 1–11 hold unless amended here)

**v4-1. The leave-one-out guard at J > 2** (CCEH1 EH1-S1). On packed rows (store on, J_eff > 2):
- q_j = a_jᵀ G a_j with B in fp64 from fp64 inputs (EH1's item 2, kept);
- for the top J slots of each row by s_j = Σ̄_j q_j, the leave-one-out precision x_j = a_jᵀ(I + ΠB^{(−j)})⁻¹Π a_j is solved directly in fp64, with B^{(−j)} **rebuilt** from the fp64 inputs with Σ̄_j set to 0 (no subtraction);
- the increment is x_j where s_j > 0.99, and q_j/(1 − s_j) elsewhere, selected with a safe denominator (1 where s_j > 0.99) so the unselected branch carries no infinite gradient.
- **Fixed shape (identity 15):** Σ_j s_j = tr(GB) = tr((I + ΠB)⁻¹ΠB) < J, so fewer than J/0.99 slots, hence at most J, can pass 0.99 on any row. J candidate solves per packed row cover every flag with no data-dependent shape.

**v4-2. Birth heads on the fp16 context** (CCEH1 EH1-m1). c is cast to fp16 before the birth heads run, so stored and recomputed logits are one function of the same numbers and T49′ holds bit for bit.

**v4-3. Memory structure** (CCEH2 J1, EH5-S1):
- **two-level checkpointing** is the core's default for every L = 1,200 run (outer segments of 100 steps, inner of 10), and for any L = 600 run whose phase-0 single-level peak exceeds 20 GB (outer 100, inner 25);
- **the ring's current block is append-only and segmented:** each inner segment appends its own records to its own buffer, and earlier segments' buffers are immutable and held by reference, so a checkpoint boundary references the chunk's records instead of copying the block (the 600-step block is never versioned per boundary). Reads gather by (segment, offset) over a fixed number of segments. Values and gradients equal EH1's out-of-place block bit for bit (`ring.segments`);
- **the key-only ring `xr` (EH5's) is written in place with a generation counter:** capacity span + L records (5,296 at a 409.6-s span and L = 1,200), each record stamped with its step index; a read at step t masks records with generation ≥ t or < t − span. A recompute in the backward pass therefore reads exactly what the forward read, and the ring is held once, never per boundary (`xr.generation`). It carries no gradient (τ is data, EH5);
- **every memory table states its boundary term** as (live boundaries) × (map state + tables + the segment's own records) + the chunk's records once (§3.3);
- **a phase-0 memory test** runs one L = 1,200 chunk in the K4 phase at B = 64 (B = 48 for A0) for every map entrant and hosted setting, and logs `torch.cuda.max_memory_allocated`.

**v4-4. Trackers: population until warm** (CCEH2 J2; harness v7 §4, binding). A level code at percentile p reads the stream's own histogram once it holds 10/(1 − p) samples and **the population table before that**. The table is the sum, without gradient, of the training batch's own trackers at each 10 % checkpoint (no extra pass), frozen between checkpoints and frozen at the last one for live use. Before the first snapshot the level is +∞ (never active), never `nan`; keep codes are drawn only on streams born after the curriculum, which starts after the first snapshot. The population share per code is logged.

**v4-5. No host synchronisation inside compiled segments** (CCEH2 J7):
- the fp64 bucket for a segment is a Python integer computed on the host from the precomputed schedule when the batch is built (the maximum over the segment's steps of the share of rows whose bins receive a replay closing), so the segment's shape is known before it runs;
- the fp64 path runs unconditionally on that bucket, padded rows carrying π = 0 (G = 0 exactly);
- the denominator's minimum accumulates on device, and `torch._assert_async` checks it every 1,000 steps; there is no `if idx.n` and no `assert` on a device tensor inside a segment.

**v4-6. Three shared TD functions and one test-name table** (CCEH2 J3). `harness/td.py` holds:
- `td_evidence(m, g, vs, om, v_boot, clock='fresh', boot_noise='off') → π` (EH4's signature): π = m φ^TD ς ⊘ (ω [+ γ²v under the gate arm `boot_noise = pi`]), φ^TD = 1 − γ;
- `err_var(Sig_bar, kp, kb, g, om, setting, qbar=None) → predicted Var(δ)`: C, Σ_j Σ̄_j(kp_j − γkb_j)² + (1 − γ²)ω; V, (1 − γ²)(V̄kp + ω_min); A, (1 − γ²)ω ⊘ (1 − κ(kp)); and with `qbar` given (per hypothesis, [·, K]), Σ̄_j(1 − 2γq̄_j) + γ²(Σ̄q̄^{⊙2}) + (1 − γ²)ω (EH3's identity X6);
- `zf(f_raw, rp_fast, s2_epi, nrm, m, scale) → z_f²` (v4-7).
Every file imports them by name, and every test is named, not numbered (§2.8).

**v4-7. The frame surprise z_f, with a running normaliser** (EH4's frame form; CCEH1 EH4-S1; CCEH2 EH4-S1; CCEH1 EH3-m2; CCEH2 EH3-S1). Per person o and channel c, identical on every discount row of (o, c):
- **reference:** e_f = m ⊙ (f^raw_t − r̂_t), with r̂_t the fastest row's forecast from the state before the frame: (M̄_t k_{t−1})_{h=1} in key settings, (M̄_t q_{t−1})_{h=1} in cause × td;
- **epistemic part** s²_epi (no gradient): Σ_j Σ̄_{1j} k²_{t−1,j} in C, td-C and td-C/delta; 0 in `spread` and vol × td, whose second states do not separate the epistemic part (the running normaliser then carries the whole scale); in cause × td, Σ_j q_{t−1,j}Σ̄_{1j} + Σ_j q_{t−1,j}(M̄_{1j} − M̄_1q_{t−1})² (epistemic and between-cause parts unscaled, CCEH1 EH3-m2);
- **aleatoric part:** ŵ_f = S_e/S_n, per stream and (o, c), the ratio of two exponentially decayed sums of m ⊙ (e_f² − s²_epi) and of m (decay e^{−Δt/1 h} per processed frame; nothing decays over a gap, and over a gap the ratio would not move either way because both sums scale together); read at t from the sums after t − 1; floored at ω^f_min; **EH4's η₁ω₁ until S_n ≥ 100 frames**;
- ŝ²_f = s²_epi + ŵ_f; z_f² = e_f² ⊘ ŝ²_f. Where s²_epi = 0, ŝ²_f is the running mean of e_f² itself.
- **Every present frame enters the sums, at every level** (kept, held and diluted frames included). An exclusion by level would make the scale depend on the level, so ℓ would mean different SD units at different levels; including all frames keeps one statistic at every level (identity 16).
- **`zf_scale`** ∈ {running (the code base's form), model (EH4's η₁ω₁ as written), tracker (the stream's running median of z_f² ÷ 0.455, CCEH2's self-normalised arm)}. **Decided by calibration, never by loss** (as EH4 decided the statistic itself): `running` is kept if the gate's calibration condition holds (mean z_f² per person × channel group in [0.8, 1.25] at "off"); if it fails and `tracker` passes, `tracker` replaces it, labelled; `model` is reported only.
- **τ₁ ≤ 0.3 s is a gate condition** (alive): at the gate's end the fastest learned discount must be at most 0.3 s. If it fails, the fastest discount's parametrisation is boxed to [Δt_min, 0.3 s] for the full runs, an engineering bound like ν ≥ 1, labelled. The normaliser fixes the scale for any τ₁; the box limits the context bias that returns if the fastest row becomes a smoothed outlook (CCEH1 EH4-m3).
- At `target = lived` the singular statistic stays EG1's |z_raw| on the moment's innovation (unchanged).

**v4-8. The outlook keep form** (CCEH3 EH4-S1). Beside the frame form, a keep-only statistic in every TD setting:
- z_o² per person o × channel group g = mean over rows h ≥ 2 (all but the fastest) and channels c ∈ g of (M̄_h k_t − M̄_h k_{t−1})²_{(o,c)} ⊘ v̄_{o,h,c}, with v̄ the stream's no-gradient running mean of the same squared shift (the same decayed-sum primitive); in cause × td, q̄_t and q_{t−1} in place of k_t and k_{t−1};
- ranked by its own tracker instance (per person × channel group, 8 groups), so a keep level is a percentile and absolute calibration is not needed;
- it never enters ς: the dilute side stays on z_f;
- **labelled:** "partly a property of a change of context; includes key motion". The key-motion share of outlook keeps is reported at every level by `outlook.keymotion` (TT31's jitter case);
- the own keep criterion in TD settings becomes {frame (z_f), outlook}, ½ / ½ within `own` (sub-row 1); "whole" is retired as a name. In cause × td it is {b̃, frame, outlook}, ⅓ each.

**v4-9. vol × td as one module** (CCEH1 EH1-m3, EH4-m1, EH4-m2, EH1-m4; CCEH2 J2, J6):
- **gain:** X = e^{Ā + u}Δt π with π = m ⊘ ((1 − γ²) ω) **without φ^TD** (the HGF gain at its Riccati point is a steady state, not an accumulator);
- **level-3 clock:** the bracket's step carries φ^TD (line (2·tA)), so A receives about one independent bracket per discount-length lived, matching the evidence clock, **at every singular-evening level**;
- **per-entry Z:** Z = (y − M̄_j) ⊙ √((1 − κ_j) ⊘ ŝ^A), with ŝ^A = max((1 − γ²)ω + γ²Ŝ^A(k_t), d̄²_g): the bootstrap read's own uncertainty enters the noise (EH4), and d̄²_g, a no-gradient running mean of δ² per stream and row group, raises the floor so that A moves when changeability rises **relative to the row's baseline**, not with the level-free successor dispersion of slow rows (CCEH1 EH4-m1). The model-only noise is the arm `za_floor = model`, under Rule A;
- **ς** (content write) reads z_f; **ς̃** (bracket) reads Z; one level code bounds both, each on its own innovation;
- **c_ℓ = `vol_centre(level, sg(ν), form)`**, EH5's function with 64 Gauss–Hermite nodes and ν ≥ 1, evaluated at stop-gradient ν, one function imported by vol and vol × td. With a gradient, ν would become a second knob on every association's changeability and could lower A's bias by moving the centre; that confounds the learned singular level with a volatility offset, which c_ℓ exists to separate (CCEH1 EH1-m4). The differentiable form is the reported gate arm `centre_grad = on`, never adopted by loss (CCEH2 J6 asked for the derivative; the 64 nodes and ν ≥ 1 are adopted from it);
- **floor_𝒜:** A ≥ log(2S₀ r_min) at the permanence floor's level; no upper clip in training;
- hold: not implemented (EH4's TT35; the bit maps to 0).

**v4-10. cause × td's where-list** (EH3's, amended):
- **`lik_temper = phi` is the main arm:** O ← φ^TD ⊙ O on future rows, so the E-step uses the M-step's evidence clock and a slow row contributes about one return's worth of nats per discount-length, matching what it adds to Λ (identity 20; CCEH1 EH3-S1);
- the per-hypothesis Λ̃ from `err_var(..., qbar=q̄)`;
- z_f at q_{t−1} with the running normaliser (v4-7);
- `cause_birth` from EH2's `birth_prior` and `resp_mask`, imported unchanged (erase's relative floor, overlay scale-free, the three-slot one-hot);
- X5 (the hull and a non-negative Jacobian) is stated **at fixed a**: the responsibilities depend on M̄ through the likelihood and the softmax Jacobian has both signs; the responsibility-Jacobian norm and the clip share are logged, and `lik_grad = sg_state` is a gate arm reported if the clip share exceeds 5 % (CCEH2 EH3-minor 2);
- line (1·x) is private: no public method takes an external observation, code or act (the guard, §8.1).

**v4-11. `hold_stat` decided by fidelity** (CCEH3's ruling on EH1 and EH6). In C, `hold_stat` ∈ {deviation, certainty} is **an implementation sub-row of hold**, drawn ½ / ½ in training where hold is on, and **decided by fidelity to the singular-evening switch**: the share of held mass that traces to a keep-triggered write (§5.5, rule 11). It is never chosen by loss, never under Rule A, and it is not an operator row. Elsewhere hold means deviation by construction.

**v4-12. A code path for the prior pull on means** (CCEH3 H4). `pull_means = off` sets the retention of every lived mean toward its population value to 1 (S: the γ-relaxation of M − W₀; C, td-C, cause: the ρ-relaxation of the mean, while certainty still forgets; vol: the OU relaxation of M; spread: of M), and leaves every second state's forgetting unchanged. "Pull off with floor > 0" demands opposite things of one rate, is not defined, and raises. Whether the cell is drawn is the harness's (EI2's) budget question; if it is not drawn, the row carries the label "off is outside every trained entrant; choosing it live needs a training run; its cost is unscored". Nothing is decided.

**Standard primitives used by name:** EG1's and EH1's lists (sparsemax, softmax, log-softmax, LayerNorm, the stated MLP 566 → 576 → 512, fp64 LU, Cholesky, the per-step activation checkpoint, the padded row bucket, the `Pct` histogram), plus a two-level activation checkpoint, a segmented append-only buffer, a generation-stamped circular buffer, and the no-gradient ratio of two exponentially decayed sums.

### Identities behind the lines (each pinned by a named test, §2.8)

EH1's identities 1–14 hold unchanged (re-derived by CCEH1 and CCEH2). Identity 9 is restated and seven are added.

9′. **The J > 2 increment's error bound includes the condition number** (CCEH1 EH1-S1). The relative error of q_j/(1 − s_j) is about ε·cond(I + ΠB)·(1 + x_j). With two dominant writers on one slot, cond ≈ πΣ̄ and the factors multiply to ε(πΣ̄)², which is the 31×, negative case. The direct solve has error ≈ ε·cond(I + ΠB^{(−j)}), and beside a held slot that matrix is well conditioned.
- **Private check** (loo_guard.py, numpy against a 50-digit mpmath reference; **not evidence**). The fixed-shape guard of v4-1, every slot of 12 random rows per cell:

  | Case | J | πΣ̄a² per dominant writer | worst relative error | negative | slots flagged per row (max) | max Σ_j s_j |
  |---|---|---|---|---|---|---|
  | two dominant writers, held slot beside | 6, 10 | 10⁴, 10⁶, 10⁸ | ≤ 1.1·10⁻¹⁴ | 0 | 1 | 7.1 (< J) |
  | three dominant writers, held slot beside | 6, 10 | 10⁴, 10⁶, 10⁸ | ≤ 2.2·10⁻¹⁵ | 0 | 1 | 6.7 (< J) |
  | two dominant writers, no held slot | 6, 10 | 10⁴, 10⁶, 10⁸ | ≤ 6.3·10⁻⁸ | 0 | 2 | 8.2 (< J) |

  Without a held slot the residual sits in the leave-one-out quantity itself (its matrix stays nearly singular in the two parallel writers; loo_guard2.py: lowering the threshold to 0.9 or 0.5 makes it worse, 9·10⁻⁸ and 1.3·10⁻⁷), so it is the forward error of a backward-stable solve, not a cancellation. CCEH1's j10c.py found the same 5·10⁻⁸.
- **T26‴'s tolerance follows:** 10⁻⁸ beside a held slot (CCEH1's), and 10⁻¹⁵·πΣ̄a² (10⁻⁷ at 10⁸) without one.

15. **At most J slots can be flagged per row.** s_j = Σ̄_j q_j = [diag(Σ̄)𝐀ᵀG𝐀]_jj, so Σ_j s_j = tr(G𝐀diag(Σ̄)𝐀ᵀ) = tr((I + ΠB)⁻¹ΠB) = Σ_k λ_k/(1 + λ_k) < J, with λ_k ≥ 0 the eigenvalues of ΠB (similar to the symmetric Π^{½}BΠ^{½}). Hence fewer than J/0.99 slots exceed 0.99: at most J for J ≤ 98. The table's last column (≤ 8.2 at J = 10) agrees.

16. **The running normaliser is calibrated under any autocorrelation, and equals EH4's scale under i.i.d. frames.** At stationarity within a regime, E[S_e/S_n] = E[e_f²] − E[s²_epi]. If the epistemic part is calibrated (E[(r̂ − E[f | past])²] = E[s²_epi]), E[ŝ²_f] = E[e_f²], so E[z_f²] ≈ 1 for any lag structure, which removes the 0.08–0.68 factor CCEH1 computed for AR(1) features with lag-one coefficient 0.5–0.95. For i.i.d. frames, E[e_f² − s²_epi] = σ², which is what η₁ω₁ estimates (EH4's §2.2), so `running` and `model` agree in expectation there (`zf.ar1`, `zf.iid`). The sums use the same m as the write, so the normaliser is row-local in (o, c), and his covered rows under a strict K4 reading never set her scale.

17. **The level-3 clock in vol × td.** Successive TD targets share their bootstrap, so a row receives about 1/(1 − γ) correlated brackets per independent return. With the step multiplied by φ^TD = 1 − γ, the summed step per discount-length is about one bracket's worth, on every row (CCEH1 EH1-m3). At γ = 0 (the fastest limit) it is EG4's step.

18. **The read of cause × td at horizon τ is the law of total variance through A(τ).** For a mixture with weights q, cause means M_j and within-cause variances Λ̃_j⁻¹, the horizon-τ mean is LA(τ)Mq, and the variance of A(τ)y is Σ_j q_j Var_j(A(τ)y) + Σ_j q_j(A(τ)(M_j − Mq))². The first term is mapped by B(τ) ≥ 0 (the code base's i.i.d.-noise kernel, initialised at a lower envelope, EH4), the second exactly; L enters as L ⊙ L, as in every read here. EH3's form B(τ)[Σq_jM_j² − (Mq)²] equals this only when A(τ) has one discount per horizon.

19. **The generation-stamped ring reads the same in recompute as in the forward** if its capacity is at least span + L. A record written at step g occupies slot g mod N; it is overwritten only at step g + N ≥ g + span + L, which is past the chunk's end for every g a step of the chunk may read (g ≥ t − span ≥ chunk start − span). Records written later in the chunk are masked by generation. A recompute rewrites its own records with identical values (idempotent).

20. **φ-tempered filing scores a slow row at one return's worth.** On a row with γ ≈ 1 the TD target is ≈ M̄q̄_t, so under `lik_temper = none` the hypothesis q̄'s dominant cause gains ≈ ½(m_{j*} − m_k)²/(Σ̄_k + Σ̄_{j*} + (1 − γ²)ω) nats over any other cause k per slow row (CCEH1's algebra, 10²–10⁴ nats). Under φ^TD the gain is multiplied by 1 − γ (2.4·10⁻⁴ on the slowest row), the same factor that sets that row's contribution to Λ through π. So filing and writing use one observation model, which is the principle EH2 applied to pooling shares.

21. **Two-level checkpointing and the segmented block change no number.** Both recompute the same deterministic step from the same inputs (the ring's earlier segments are the same tensors), so the outputs and gradients equal the plain forward bit for bit (`ckpt.two_level`, `ring.segments`). They are engineering, not arms.

### Nestings, exact by flags

EH1's table holds (EE1; GDN-λ/γ/κ; Longhorn eq. 6; two-rate; EB1; EC6; X3 B2; ED4/EE3 map; EE2 A2; A0, A4, A4′, A1/A1′, A8; `gain = scalar`; EE1-C/slot inside cause; VOL-off inside vol; EE1-S/slot at τ = 0 inside td; C/slot inside td-C; EF1 through `gain_form = ef1`; store-off rows inside store-on; EG1's records; vol × td at VOL-off). Added:

| Arm | Flags | What it is | Test |
|---|---|---|---|
| **EH1's step** | `loo_guard = off`, `zf_scale = model`, `own_forms = frame`, vol × td at `clock = off`, `za_floor = model`, `centre_grad = on` | EH1 v3 bit for bit, wherever v3 was defined | `nest.eh1` |
| **td-C/slot inside td-C/delta** | `write_form = delta`, one-hot keys in distinct slots | the same step | `tdC.delta` |
| **EH4-A** | vol × td with `clock = off`, `za_floor = model`, `centre_grad = on` | EH4-A as written | `voltd.eh4` |
| **EH3 as written** | cause × td with `lik_temper = none`, `read_between = B`, `zf_scale = model` at q̄_t | EH3 as written (its per-row z_f included, test-only) | `causetd.eh3` |
| **the square of four corners** | cause × td; `target = lived` (EH2); `prior = key, lik = off` (EH4-C); both (EE1-C/slot) | EH3's square, exact by flags | `causetd.corner_*` |

---

## In words

- She keeps one map from "the lived context now" to "what each of us does over each of seven windows of the next minute", corrected as each window is lived; in the certainty setting she also knows how sure each entry is. This is EF1, EG1 and EH1, unchanged.
- **v4 changes what training can run and measure, not what she is:**
  - **Certainty with replays is now right even when two kept moments that look alike close on one row next to a held one.** Where the usual formula would subtract nearly equal numbers, the code solves the leave-one-out quantity directly, in a fixed number of small solves.
  - **Long training chunks fit one GPU,** because the records of a chunk are held once and referenced, and the long key history is written in place with a stamp, so recomputing a stretch reads exactly what it read the first time.
  - **"Rare" has a meaning from a life's first frame:** until her own history can estimate a percentile, the population's is used.
  - **"Was this frame unusual" is measured on each channel's own realised scale,** so a level bounds the same share of frames on a slow, smooth channel as on a jumpy one.
  - **A moment after which everything she expects changes can now be kept,** even if no single frame in it was unusual (the outlook form, labelled as partly a change of context).
- **Every setting runs on this code base,** each in its deepened file's form: causes filed per moment (EH2), causes of discounted futures (EH3, now supported, with filing and writing on one observation model), TD futures with certainty or spread (EH4), changeability (EH5), and changeability of bootstrapped futures (one module, on the evidence clock).
- Nothing names a slot, a cause, a timescale that matters, a situation or a feeling. Keys, causes, discounts, gains, noise and retention are learned.

---

Designer EI1, round EI, 2026-12-21. Slot (op-round-EI/00-brief.md, EI1 row): **code base v4, frozen for training**, deepening EH1 with EH3's and EH4's repairs folded in as settings. Every item of the row is done: the direct leave-one-out solve with T26‴ (v4-1, identity 9′); two-level checkpointing with boundary terms in every memory table, the key ring written in place with a generation counter, and a phase-0 memory test (v4-3, §3.3); population-until-warm trackers (v4-4); per-segment buckets without host sync (v4-5); `td_evidence`, `err_var(per_hypothesis)` and `zf` as three shared functions with one test-name table (v4-6, §2.8); one vol × td module with the evidence clock at every level and `vol_centre` at stop-gradient ν, 64 points (v4-9); td-C/delta supported; EH3 hosted with `lik_temper = phi` as its main arm (v4-10); EH4's frame-form z_f with a running normaliser and τ₁ ≤ 0.3 s as a gate condition (v4-7); the outlook keep form (v4-8); `hold_stat` by fidelity (v4-11); the budget restated (§5.4). §13 answers every objection the EH critics raised against EH1, EH3 and EH4, with where each repair sits.

**Read:** the EI brief (its Rules for a design followed as written); problem-core-operation.md (the 2026-12-21 decision); brief.md (Goal, Principles); report.md (the summary, the open list with its context notes through round EH, Report 133); critic-CCEH1, CCEH2 and CCEH3 in full; EH1 in full; EH3 (equations, objects, where-list, code, tests, budget, rules, harness entry); EH4 (equations, §1–§7, §9, §12–§13, §16); EH5 (Part V's where-list and the shared functions); EH6 (§3.3, §4, §5.8–§5.9, §7–§9, §11.2, §12, §14); EH2's equations; X3 (ingredients A7, B2, B10, B11). training/data/README.md was skimmed for stream names only. **No data was opened. Nothing was trained, simulated or run on data.**

**Private checks** in /tmp/claude-0/EI1/ (numpy and mpmath; **not evidence**; the text derives what each confirms): len.py, len2.py (CCEH1's token script, unchanged) over ei1_blocks.md, new_lines*.md and the EH files; loo_guard.py and loo_guard2.py (identity 9′'s table and identity 15); arith.py (the floor's half-life, month and year columns; the memory boundary terms of §3.3).

---

## 1. Layout and memory structure

EF1 §1, EG1 §1 and EH1 §1 are kept: rows, channels, groups, bins and widths; K = 128 and sparsemax keys; the pooled closing rule with C_max = 4 and the precomputed closing schedule; `lived` with (Y_clip, Y_raw, m, f); G_τ and the H1 path; ring records with the birth context c_s (and c_{w,s} under a strict K4 reading), fp16, recomputed at closing.

### 1.1 What v4 changes in storage

| Object | EH1 v3 | v4 | Why |
|---|---|---|---|
| current ring block (600 steps) | one tensor, updated out of place each step; each checkpoint boundary saves its version (≈ 101 MB at B = 64; ≈ 199 MB in the K4 phase) | **segmented and append-only:** one buffer per inner segment (10 or 25 steps), earlier buffers immutable and referenced; the chunk's records are held once | CCEH2 J1: 24 versions at L = 600 cost ≈ 3.9 GB (6.2 GB in the phase); 120 at L = 1,200 cost ≈ 19 GB |
| fields updated after birth (cause's log-posterior table, [640, 2, 128] fp32) | versioned per boundary | versioned per boundary, with two-level checkpointing in long runs (22 live boundaries) | it is updated at closings of old moments, so it cannot be append-only |
| key-only ring `xr` (EH5's τ) | interface only; EH5 versioned it per boundary (6.5–32 GB) | **in place, generation-stamped,** capacity span + L | EH5-S1; identity 19 |
| trackers | cold start, `nan` sentinel | population until warm, +∞ sentinel; population table from the batch's own trackers | CCEH2 J2 |
| running normalisers | — | per stream × (o, c): (S_e, S_n) for z_f; per (o, h, c): the outlook shift's running mean; per row group: d̄² (vol × td) | v4-7, v4-8, v4-9 |
| provenance sums for `hold_stat` fidelity | — | evaluation streams and an 8-stream logging sub-batch only: (P_keep, P_all) per entry, no gradient, never read by a line | v4-11 |

**Under `target = td` there is no ring.** The state carries k_{t−1} (or q_{t−1}) and the heads decided at t − 1 (EG3's discipline).

---

## 2. Code base structure

### 2.1 Modules (EH1's tree; changed files marked)

```
mapfamily/
  layout.py        Layout (EF1); Rows: bins (G_tau) | discounts (A(tau), B(tau) heads of phi(tau))
  ring.py          segmented append-only block (1.1); birth contexts (fp16 before heads); key_ring: xr in place  [changed]
  schedule.py      Scheduler (EF1); host-side fp64 bucket per segment (v4-5); live twin                          [changed]
  lived.py         Lived: (Y_clip, Y_raw, m, f); theta_N source argument
  keys.py          sparsemax, softmax, relu_l2; Key: encoder | posterior
  context.py       build_x (566), build_xw; LN + MLP 566 -> 576 -> 512; heads; closing_heads on fp16 c           [changed]
  singular.py      keep first (criterion; own forms frame | outlook | b~) | off | learned | dilute(l); d1          [changed]
  levels.py        Pct: own once warm, population table before; +inf sentinel; pop snapshot per 10 %            [changed]
  norms.py         running ratio-of-sums normalisers (z_f; outlook; vol x td baseline); no grad; parity          [new]
  harness/td.py    td_evidence, err_var(per_hypothesis), zf, outlook (shared; imported by name)                  [new place]
  writers.py       Target: lived | td (td.td_evidence)
  hold.py          hold bit; hold_stat in C (fidelity sub-row); tracker over touched unheld entries
  fidelity.py      provenance sums (P_keep, P_all) on eval and logging streams only; never read by a line        [new]
  second/size.py   forget_S (pull_means path), gain_S, write_S
  second/cert.py   kalman2 + cert_inc2 (J=2, fp32); kalman_joint (fp64) + loo_guard (top-J, fixed shape); delta|slot under td [changed]
  second/cause.py  EH2's module; + the td path (EH3): lik_temper=phi main, err_var(qbar), A(tau) read           [changed]
  second/vol.py    EH5's module (vol); vol_centre(level, sg(nu), form)                                           [changed]
  second/voltd.py  one vol x td module (v4-9)                                                                    [new]
  second/spread.py EH4's spread module behind the interface
  store/           scores.py, read.py (EF1); standing input masked at off and dilute
  ckpt.py          single-level (every 25) and two-level (100/10, 100/25) drivers; memory test                   [new]
  core.py          MapCore: map_step (pure); chunk forward through ckpt.py                                       [changed]
  config.py        Flags; OperatorRows imported from the harness (v7's 39 slots; v8 when EI2 lands); supported table [changed]
  recipe.py        draws, curriculum, K4 phase, pop snapshots, gate checks, LU timing plan, memory rule           [changed]
  tests/           named tests (2.8)
```

`MapCore` implements EB6 §5.5's interface as in EG1. Any new family may enter behind the `Second` protocol (§2.6) if it is three lines on this state; otherwise it stands alone through the harness's template.

### 2.2 Flags: arms the comparison chooses (one value per run)

EH1 §2.2's table is kept, except:

| Flag | Values (first is the code's starting value) | Chosen by |
|---|---|---|
| `loo_guard` | on \| off | **not an arm**: `off` exists for `nest.eh1` only, never trained |
| `zf_scale` | running \| tracker \| model | **calibration** (v4-7), never loss |
| `za_floor` (vol × td) | running \| model | Rule A |
| `centre_grad` (vol, vol × td) | off \| on | reported at the gate, never adopted |
| `lik_temper` (cause × td) | **phi** \| none | Rule A, with `cause_birth` levels among the cells |
| `lik_rows` (cause × td) | all \| fast (the fresh-part filing arm: the fastest discount row and the context rows) | Rule A, as above |
| `lik_var` (cause × td) | ktd \| plain | Rule A, as above |
| `lik_grad` (cause × td) | full \| sg_state | gate arm, reported if the responsibility clip share exceeds 5 % |
| `read_between` (cause × td) | A \| B (EH3's form) | **not an arm**: B exists for `causetd.eh3` only |
| `write_form` under `target = td`, `second = cert` | slot \| delta | Rule A |
| `boot_noise` | off \| pi | Rule A (EH4's) |
| `record_ctx`, `rate_input` | as EH1 | reported, never adopted (EH1's rule 10) |

**Not flags** (operator rows, drawn per stream): the dilute level, the keep code and its criterion and sub-rows, hold, `keep.decay`, `keep_vs_floor`, the permanence floor, ψ, `ring_seconds`, the `gap_replay` budget, `cause_birth`, K4's readings and factors, and the prior pull's cell where drawn. **Not flags and not operator rows:** `hold_stat` (fidelity, v4-11), `zf_scale` (calibration), the checkpoint structure (memory).

### 2.3 Operator rows: harness v7's u ∈ ℝ³⁹ (v8 when EI2 lands)

`OperatorRows` is imported from the harness. EI1 keeps only its map from codes to parameters, tested against the harness's layout by `rows.u`. **No code has a value chosen here.** v7's layout is followed as written (floor: on bit, log-rate code, `keep_vs_floor` bit; store: `ring_seconds`, ψ, `gap_replay` budget with budget 0 ≡ off; `cause_birth`: three-slot one-hot). Changes in what EH1 mapped, each proposed to EI2's table [P-EI2]:

| Slot | EI1's map |
|---|---|
| `cause_birth` overlay slot | **its value encodes the overlay level** (CCEH2 J4): v = ½ + ½ z_A, z_A = (log A_rel − log A_min)/(−log A_min) ∈ [0, 1], with A_min the low end of the harness's overlay span (EH2's 1/16, or ≈ 10⁻⁴ if EI2 adopts CCEH3's span); any nonzero value means overlay; round trip in `rows.u` |
| sub-row 1 (own-statistic form), per entrant | **C:** `hold_stat` {deviation ½, certainty 1}, labelled an implementation sub-row decided by fidelity and frozen after that decision (v4-11); **cause:** `keep_stat` {z ½, b̃ 1}; **td-spread, td-C (slot, delta), vol × td:** own form {frame ½, outlook 1}; **cause × td:** {b̃ ⅓, frame ⅔, outlook 1}; **S, vol, store:** 0 |
| sub-row 2 | td-spread `keep_second`; vol and vol × td `keep_changeability`; others 0 (v7's meaning) |
| prior pull | the `pull_means` code path exists in every setting; its slot (or its label, if not drawn) is EI2's [P-EI2] |

**Never inputs:** `absence_clock` (acts through Δt), `partner_drain` (not drawn), ϑ_N (no effect). If v8 changes the layout, this map follows v8 and `rows.u` is re-run; every entry names the row, not the slot position.

### 2.4 Tensors (EH1 §2.4, with these changes)

- ring: segment buffers [B, L_seg, 2, 1,313 B] for the inner segment being written, plus references to the chunk's earlier segments (K4 phase: +2,560 B per step for c_w and ℓ_w);
- `xr` (when the vol module asks for it): [B, n_m, 5,296, 128] fp64 cumulative key mass, [B, 5,296] fp64 clock, [B, 5,296] int64 generation;
- C at J_eff > 2: on packed rows only, Bp and G in fp64 [n_bucket, J, J]; the guard's leave-one-out solves [n_bucket, J, J, J] fp64 (at J = 10, n_bucket = all 910 rows × B = 64: ≈ 47 MB, inside the per-step checkpoint);
- normalisers: z_f sums [B, 2, 2, 65] × 2 fp32; outlook running means [B, 2, 2, 6, 65] fp32; vol × td baseline [B, 14] fp32;
- trackers: [B, n_stat ≤ 6, ≤ 14, 128] int64 plus counts; population table [n_stat, 14, 128] int64, shared;
- cause × td: EH3's state (M, Λ on [974, 128]), q_{t−1}, the heads of t − 1.

### 2.5 Forward pass (29 lines; every setting and flag)

```python
# B streams; seats 0 her, 1 him; nm maps; rows (o,h,c) 2x7x65 (bins or discounts; cause adds 64 context rows); K=128; J writers
def map_step(inp, sch, st, W, cfg):                                   # pure: (inputs, schedule slice, state) -> (reads, state)
    st = tree_where(inp.reset, W.init_state(), st)                    # a life starts: map, ring, xr, trackers, normalisers
    Z2, ring, xr, kp, kw, E, rt, kb, wp, trk, nrm = st                # trk, nrm: no grad, part of the state, in the parity tests
    u = inp.u; lv = cfg.level(u); Tg = cfg.absence_clock(inp.dt, inp.gap, u)
    kap = trk.levels(lv, u, W.pop)                                    # own percentile once warm, population table before, +inf if none
    H = W.hold(Z2, kap.h, cfg, u)                                     # hold bit; hold_stat (C only, fidelity sub-row); None if off or n/i
    Zb = W.second.forget(Z2, Tg, rt, inp.gap, H, E * lv.learned, cfg, u)   # exact in Δt; floor; pull_means path; held per keep.decay
    rec = ring.gather(sch.pos) if cfg.target == 'lived' else None     # [B,7,C,2,·] by (segment, offset); no concatenation
    hr = W.closing_heads(rec, cfg, u) if rec is not None else None    # keys and weight logits from the fp16 birth context (c or c_w)
    x = W.build_x(inp, Zb, hr, sch, kp, kb, u)                        # [B,2,566]; rate heads read it (G5 column, H1)
    hd = W.heads(W.mlp(LN(x)))                                        # present context c (cast to fp16 before any birth head)
    hw = tree_where(cfg.strict(u), W.heads(W.mlp(LN(W.build_xw(inp, Zb, hr, sch, kw, u)))), hd) if cfg.k4_phase else hd
    wr = W.target.writers(hr, sch, Zb, hd, hw, wp, ring, Tg, inp, cfg, u)  # lived: late writers (+ replays); td: moment t-1, td_evidence
    zs = td.zf(inp.f_raw, W.second.fast_ref(Zb, wp), W.second.fast_epi(Zb, wp), nrm, wr.m, cfg.zf_scale) if cfg.target == 'td' else wr.z_raw
    zo = td.outlook(Zb, wp, hd, nrm) if cfg.target == 'td' else None  # outlook shift per person x group: keep side only
    wr = W.sing.apply(wr, zs, zo, kap, lv, cfg, u)                    # keep test first (criterion, own form); else off|learned|dilute on zs
    Z1, E = W.second.write(Zb, wr, H, cfg, u, sch.bucket)             # the setting's lines (1),(2); cert: J=2 closed forms + fp64 rows + guard
    k, q = W.key.read_key(hd, Z1, cfg, u)                             # encoder sparsemax, or the cause posterior (private: guard)
    o, v, rho2, kb = W.read(Z1, k, ring, hd, inp, cfg, u)             # line (3); cause x td: between-cause part through A(tau)
    r = cat(W.Pi[0](o), W.Pi[1](rho2), W.Pi[2](W.second.mread(Z1, q)), W.Pk(kb), hd.c, -1)   # [B,2,864] -> W_z, VIB, D
    if cfg.target == 'lived':
        ring = ring.append(sch.head, ctx=(hd.c16, hw.c16), logits=(hd.l, hw.l, hw.wlog), flag=inp.flag, tag=u.partner)
        ring = W.second.update_fields(ring, sch, wr, cfg)             # cause: the log-posterior table (versioned per boundary)
    xr = xr.write_inplace(hd.k, inp.step, Tg) if cfg.key_ring else xr # generation-stamped; no grad; read with generation < t
    trk = trk.update(W.second.stats(Z2, wr, H, zs, zo, cfg), u)       # after the write, no grad
    nrm = nrm.update(zs, zo, wr, Tg)                                  # ratio-of-sums normalisers after the read (read at t+1)
    st1 = (Z1, ring, xr, k, sparsemax(hw.l / W.T), E, W.rates(hd, cfg, u), kb, hw.wlog, trk, nrm)
    mu, var = W.rows.h1(o, v, inp.tau_emb)                            # G_tau on bins; A(tau), B(tau) on discounts
    return (r, mu, var), st1
```

**The helpers that changed** (each one where-list item, written out so the code is complete; shapes asserted in `shapes.all`):

```python
def cert_write(Mb, Lb, wr, H, inn, pi, cfg, W, bucket):              # (1C),(2C), J writers; bucket: a host int from the schedule
    if cfg.write_form == 'slot': return slot_C(Mb, Lb, wr, H, pi)    # C/slot, td-C/slot
    Sb = (1 / Lb) if H is None else (~H) / Lb; A = wr.A               # Σ̄ [B,nm,2,7,65,K]; A [B,7,J,K]
    G, dL = ckpt(kalman2_inc2, Sb, A, H, pi, wr.sup)                  # J=2 fp32 closed forms on every row (also td-C/delta)
    if bucket:                                                        # store on only; shape fixed for the segment, no device read
        idx = W.pack(wr.row_jeff > 2, bucket)                         # padded rows carry π = 0, so G = 0 and dL = 0 exactly
        S, A64, p = Sb[idx].double(), A[idx].double(), pi[idx].double()
        Gj = kalman_joint(pair_contract(S, A64), p); q = diag_AGA(Gj, A64); s = S * q      # B in fp64 from fp64 inputs
        top = s.topk(A64.shape[-2], -1).indices                       # at most J slots can pass 0.99 (identity 15)
        x = loo_solve(S, A64, p, top)                                 # Σ̄_j := 0 rebuilt, fp64 solve per candidate; [n, J]
        flag = s.gather(-1, top) > 0.99; safe = where(s > 0.99, 1.0, 1 - s)
        inc = (q / safe).scatter(-1, top, where(flag, x, (q / safe).gather(-1, top)))
        W.den_min.copy_(minimum(W.den_min, where(s > 0.99, 1.0, 1 - s).amin()))   # on device; torch._assert_async every 1,000 steps
        G = G.scatter_rows(idx, Gj.float()); dL = dL.scatter_rows(idx, inc.float() * notheld(H, idx))
    z = (G.to(inn.dtype) @ inn.movedim(2, -1)[..., None])[..., 0]
    return Mb + Sb * einsum('bnohci,bhik->bnohck', z, A), Lb + dL

class Pct:                                                            # harness PercentileTracker (v7 §4)
    def levels(self, p, pop):                                         # TR6: own once warm, population before; +inf if no snapshot yet
        pre = pop.interp(p) if pop.ready else full_like(self.n, inf, dtype=float32)
        return where(self.n >= 10 / (1 - p), self.interp(p), pre)
    def update(self, x, w): self.h += hist(x.detach(), self.edges, w); self.n += w.sum()   # int64; reset via tree_where

def zf(f_raw, r_fast, s2_epi, nrm, m, scale):                         # v4-7; [B,2,2,65], one value per (o,c), the same on every row
    e2 = m * (f_raw - r_fast) ** 2
    w = where(nrm.Sn >= 100, nrm.Se / nrm.Sn.clamp_min(1), nrm.eta1_om1)   # running aleatoric part; EH4's η₁ω₁ until warm
    s2 = s2_epi + (w if scale != 'model' else nrm.eta1_om1)
    z2 = e2 / s2.clamp_min(nrm.wf_min)
    return z2 / nrm.med_z2 * 0.455 if scale == 'tracker' else z2     # CCEH2's self-normalised arm

def outlook(Mb, kp, hd, nrm):                                         # v4-8; keep side only; key settings (cause x td: q in place of k)
    d = einsum('bpohck,bpk->bpohc', Mb[:, :, :, 1:], hd.k - kp)       # shift of the outlook on rows h >= 2
    return group_mean(d ** 2 / nrm.v_out, over=('h', 'c in group'))  # per person x channel group; ranked by its own Pct
```

**Notes on the pass.**
- `td_evidence` and `err_var` are called inside `Target.writers` and the second modules; `zf` and `outlook` read the state before the write (the forgotten state M̄ and the previous key), so neither sees the moment it judges beyond its own frame, and the normalisers are read from the sums after t − 1 (identity 12's ordering, extended).
- `nrm.update` adds m ⊙ (e_f² − s²_epi) and m to the decayed sums of z_f at every present frame, whatever the level, the keep decision or hold (v4-7); the outlook running means and vol × td's baseline likewise.
- The fidelity sums (v4-11) are updated by `fidelity.py` on evaluation streams and on an 8-stream logging sub-batch only, outside the step's outputs.
- Every Python branch above is on a run-level flag or on a host integer; per-stream choices go through `tree_where` (H4).

### 2.6 The hosted settings' interface, and the supported combinations

EH1 §2.6's protocols are kept (`Second`, `Target`, `Rows`, `Key`, plus `stats`, `centre`, `table_dtype`). Added to `Second`: `fast_ref(Z, wp)` and `fast_epi(Z, wp)` (the fastest row's forecast and its epistemic variance at the write key or posterior), and `pull_means`.

| Setting | `second` | `target` | `rows` | `write_form` | `key` | Lines | hold (the module's own test governs; CCEH2 J5) |
|---|---|---|---|---|---|---|---|
| EF1-S, S/slot | size | lived | bins | delta, slot | encoder | (1S), (2S), (3) | deviation |
| EF1-C, C/slot | cert | lived | bins | delta, slot | encoder | (1C), (2C), (3) | deviation or certainty (`hold_stat`, by fidelity) |
| EH2 | cause | lived | bins | (slot) | posterior | (1·c)–(3·c) | **implemented** (EH2's C31) |
| EH5-V | vol | lived | bins | (slot) | encoder | (1·v)–(3·v) | implemented (EH5's own bit) |
| EH4-V | spread | td | discounts | (slot) | encoder | (1·t)–(3·t) | implemented |
| EH4-C (td-C/slot) | cert | td | discounts | slot | encoder | (1·tC)–(3·tC) | implemented |
| **td-C/delta** (new) | cert | td | discounts | delta | encoder | (1C), (2C), (3·tC) | deviation, through `hold.py` as in C |
| vol × td (one module) | vol | td | discounts | (slot) | encoder | (1·tA)–(3·tA) | **not implemented** (raises; the bit maps to 0) |
| **cause × td (EH3)** (now supported) | cause | td | discounts | (natural) | posterior | (1·x)–(3·x) | implemented (EH3's own bit) |
| N1 nestings | spread or cert | lived | bins | slot | encoder | as EH4 | as above |

- `store = on` is supported for size and cert with `target = lived` only.
- Hold is its own bit in every setting; where a setting cannot support it, `rows.u` checks that the bit maps to 0 and the row is reported "not implemented".

### 2.7 The test-name table (one table; CCEH2 J3)

Every test is imported **by name**. EI2's harness v8 owns the final table; this is the code base's part of it, mapping every old number that collided.

| Name | Content | Was (EH1) | Was (EH4) | Was (EH6 / EH3 / EH5) |
|---|---|---|---|---|
| `td.rate` | one-hot constant key, i.i.d. features, `fresh`: Λ − Λ₀ grows by 1/ω per lived τ_h; `pi` below it while v > 0; `step` overcounts by 1/(1 − γ), reported | TT30 | TT20 | T-TD1; TX11 |
| `td.errvar` | err_var per setting against fp64 closed forms (C: brute Var(δ) under N(M̄, diag Σ̄) + (1 − γ²)ω) | TT17 | TT17 | T-TD2 |
| `td.errvar_hyp` | per-hypothesis form ≥ 0 and equal to brute force; one-hot q̄ gives C's form | — | — | TX6 |
| `td.same_object` | `td_evidence`, `err_var`, `zf` are one function object in every module | TT32 (first half) | — | — |
| `zf.switch` | two-state Markov key with state-dependent means, with and without jitter: mean z_f² per discount equals its closed form (≈ 1 + pΔμ²) on every row | TT31 | TT31 | T-TD3; TX17′ (now with different means) |
| `zf.ar1` | AR(1) features (φ ∈ {0.5, 0.9}) with a switching mean: under `running`, mean z_f² = 1 ± 0.02 per discount after warm-up; η₁ω₁'s value reported beside it | — | — | CCEH1's TT31′ |
| `zf.iid` | one-hot constant key, i.i.d. features at the exact mean: `running` and `model` agree within 10⁻³ | — | TT39 | TX17 |
| `zf.rowlocal` | his frame changes no ς and no normaliser on her rows, and the reverse | — | TT38 | — |
| `zf.level_free` | the normaliser's sums are identical at every dilute level, keep code and hold value on one stream | — | — | new |
| `outlook.keymotion` | outlook keeps on TT31's jitter case: the key-motion share reported per level; z_o never enters ς | — | — | new |
| `tdC.nest_slot` | N1-C (`lived`, bins, cert, slot) = EF1-C/slot bit for bit | TT21 | TT19 | T-TD4 |
| `tdC.delta` | td-C/delta = td-C/slot on one-hot keys in distinct slots; `td.rate` under delta; at J = 1 the increment equals EH5's arm F in the TD metric | — | — | new |
| `voltd.offline` | `vol_line = off` gives A ≡ A₀; δ₂ = κ(Z² − c), w₂ = κ at the Riccati point | TT22 | TT23 | T-TD5 |
| `voltd.bracket` | the bracket's mean is 0 at every level on a calibrated i.i.d. stream **and on the switching key of `zf.switch` under `za_floor = running`**; the summed step per discount-length ≈ one bracket under φ^TD | TT33 | TT33 | — |
| `vol.centre` | `vol_centre` by 64 nodes against adaptive quadrature to 2·10⁻⁵ for ν ∈ [1, 10³]; evaluated at sg(ν): zero gradient into ν through c | TV17 | — | V16 |
| `guard.doors` | every function that maps (context, key, code, posterior or act) to a forecast is private; its only caller is the step; a probe loss outside the harness's terms gives zero gradient into keys, codes, α, discounts, W₀ and the state; import lint | T46; TT23 (guard); TV14 | TT24 | TX20 |
| `keyroute.jvp` | the key-route diagnostic: zero under `key_detach`; JVPs equal finite differences | — | TT32 | TX18 |
| `compiled.eager` | compiled = eager bit for bit on a 25-step segment with a gap, a reset and every row draw | TT29 | TT30 | TX15 |
| `cert.loo_guard` (T26‴) | J = 10, two (and three) dominant writers with fractional, nearly parallel keys, πΣ̄a² ∈ {10⁶, 10⁸}: every slot's increment against a 50-digit reference within 10⁻⁸ beside a held slot and 10⁻¹⁵πΣ̄a² without; no negative increment; flagged slots per row ≤ J | — | — | CCEH1 |
| `cert.fp64_B` (T26″), `cert.j2_fp32` (T26′), `cert.store_rows` (T27′), `cert.tiny_writers` (T28″), `cert.buckets` (T56) | as EH1 | T26″, T26′, T27′, T28″, T56 | — | — |
| `cert.no_sync` | a compiled store-on segment has no graph break and no device-to-host copy; the bucket comes from the host schedule; `_assert_async` fires on a forced negative denominator | — | — | CCEH2 J7 |
| `ring.birth_ctx` (T49′) | recomputed logits equal stored ones bit for bit **with c cast to fp16 before the heads**; far-bin closings send gradient to every weight head | T49′ | — | — |
| `ring.segments` | the segmented append-only block equals EH1's out-of-place block in values and gradients over 600 steps with closings across segments | — | — | new |
| `g1.recompute` (T40′) | perturbing any target frame leaves every per-moment weight unchanged at off and every dilute level; **the logit change across one optimiser step with the moment's own loss masked against unmasked is reported** | T40′ | TT21 | — |
| `ckpt.two_level` | plain, single-level and two-level forwards and gradients equal bit for bit (B = 4, L = 1,200) | — | — | new |
| `mem.phase0` | one L = 1,200 chunk in the K4 phase at B = 64 (A0 at 48) per entrant; peak logged; the checkpoint structure per run type set by the 20-GB line | — | — | CCEH2 J1 |
| `xr.generation` | forward and recompute read identical τ; capacity span + L; a forced wrap raises | — | — | EH5-S1 |
| `trk.*` | TR1–TR7 (EH6), with TR6 population-until-warm and the +∞ sentinel; T51–T54 folded in | T51–T54 | TT34 | TR1–TR7 |
| `hold.certainty` (T55); `hold.fidelity` | T55 as EH1; the provenance sums equal a brute-force trace on a synthetic stream | T55 | TT35 | — |
| `rows.u` | round trip of every code through `OperatorRows` (v7, then v8), z_A in the overlay slot's value, sub-row tables; not-implemented rows map to 0 | T45 | TT36 | U1–U3; TX24 |
| `floor.levels` | retention ≥ r_min at each level; none leaves retention free; `keep_vs_floor` both values; pull off with floor > 0 raises | T47 | TT37 | — |
| `causetd.*` | TX1–TX26 as EH3 wrote them (TX17′ with different means per state, TX20 with both doors), plus **`causetd.temper` (TX27, CCEH1):** two causes with identical contexts and distinct slow outlooks; switching q̄_t between them moves a moment's posterior by < 1 nat under `phi` and by the full slow-row margin under `none` (reported); and `causetd.read_tau`: σ² of (3·x) equals the brute-force variance of A(τ)y under the mixture | — | — | TX1–TX26 |
| `nest.eh1`, `voltd.eh4`, `causetd.eh3`, `causetd.corner_*` | the nestings of the table above | — | — | — |

EH1's T1–T50 not listed keep their names `eg1.Tn`; TC1–TC10 become `cause.Cn` (EH2's numbering); TV1–TV16 become `vol.Vn` (EH5's); TT1–TT16 become `td.ef6_Tn`.

### 2.8 Unit tests

**Nothing trains until every test of §2.7 passes.** Code tests on synthetic tensors, not experiments. `cert.loo_guard`, `ring.segments`, `ckpt.two_level`, `xr.generation`, `zf.ar1`, `zf.level_free`, `outlook.keymotion`, `tdC.delta`, `voltd.bracket` (switching case), `causetd.temper`, `causetd.read_tau`, `cert.no_sync` and `mem.phase0` are new; the rest are imported by name.

---
## 3. Shapes, parameters, cost and memory

### 3.1 Parameters

| Setting | Learned parameters | Change against EH1 v3 |
|---|---|---|
| S (store off) | 0.97 M | none |
| C (store off or on) | 1.02 M | none (the guard has no parameter) |
| td-spread, td-C/slot, td-C/delta | 0.95–1.0 M (EH4's heads; A(τ), B(τ) heads of φ(τ)) | td-C/delta adds none over td-C/slot |
| vol, vol × td | 1.0–1.05 M (EH5's ν, μ, r_A, A₀ heads) | vol × td: one module instead of two copies; the d̄² baseline and c_ℓ have no parameter |
| cause | EH2's 1.06 M | none |
| cause × td | EH3's 1.07 M (EH3's count) | the A(τ) read and φ-tempering add none |

Every normaliser, tracker, population table and provenance sum is a no-gradient buffer.

### 3.2 Compute per frame (both seats, B = 1, forward)

EH1's 3.8–5.9 M MACs per frame hold for S and C. Additions:
- the leave-one-out guard: J candidate fp64 solves of J × J per packed row; at J = 10 and the typical packed share (≤ 0.4 of rows at the closing frames, 0 elsewhere): ≈ 0.4 M fp64 multiply-adds per closing frame, about 0.15 M averaged per frame;
- z_f and its normaliser: O(2·2·65·K) ≈ 33 k; outlook: O(2·6·65·K) ≈ 0.1 M per seat;
- cause × td's read: (L ⊙ L) applied once after the bracket, ≈ 0.25 M per horizon for both seats (applying L inside the sum costs ≈ 1.3 M per horizon per seat and was not used);
- vol × td: the 64-node centre is a table lookup per level and ν (cached per step under sg).
Range across settings: 3.8–6.4 M MACs per frame.

### 3.3 Memory: per-stream sizes, boundary terms and peaks

**Per stream** (private arithmetic, arith.py; **not evidence**): map state and tables 59.6 MB at B = 64 across the batch (0.93 MB per stream); trackers 4.6 MB; one step's ring record 2.63 kB per stream (K4 phase 5.19 kB); the 600-step block 101 MB at B = 64 (K4 199 MB); the 1,200-step block 202 MB (K4 398 MB); cause's log-posterior table 42 MB; `xr` 271 MB at 4,096 records, 350 MB in place at 5,296.

**Boundary terms** (B = 64; live boundaries × (state + tables + the segment's own records) + the chunk's records once):

| Checkpoint structure | EH1 v3 as written (block versioned per boundary) | v4 (segmented block) |
|---|---|---|
| single, every 25 steps, L = 600 | 3.85 GB (K4 6.21) | 1.64 GB (K4 1.74) |
| two-level 100/25, L = 600 | — | 0.68 GB |
| single, every 10 steps, L = 1,200 | 19.3 GB | 7.3 GB |
| two-level 100/10, L = 1,200 | — | 1.45 GB (K4 1.49; B = 48, K4: 1.11) |
| cause, L = 600 (log-posterior table versioned) | 12.9 GB at every 10 | 2.37 GB two-level |
| vol with `xr` | EH5: 6.5–32 GB (versioned) | 0.35 GB (in place, held once) |

**Peaks** (upper estimates; activations of one inner segment + boundary term + parameters and optimiser + working set; the phase-0 test replaces each with a measured number before any full run):

| Run | Structure | Peak (GB) |
|---|---|---|
| S | single, L = 600 | 11.0 |
| C (store off / on) | single, L = 600 | 12.0–16.5 (K4 phase 12.2–16.7) |
| C/slot | single | 11.0–14.0 |
| td-C/delta, td-C/slot, td-spread, vol × td | single | 9.6–13.0 |
| A0 (B = 64, L = 600) | single: 17.9–20.5, crosses the 20-GB line, so **two-level 100/25** | 17.0–19.5 |
| A0 in the K4 phase (B = 48) | two-level 100/25 | 14.8–18.8 |
| A0 long (B = 48, L = 1,208) | two-level 100/10 | 16.4–17.9 |
| S / EB1 long (L = 1,200) | two-level 100/10 | 12–14 (K4 12.5–14.5) |
| cause (EH2) | two-level | 14.7–16.7 (long 11.5–14.1) |
| cause × td | single (no ring) | 11.6–14.6 (long ≈ 12–15) |
| vol (`xr` in place) | single | 12.4 compiled, 17.4 eager |
| **maximum** | | **≈ 19.5**, inside a 24-GB card with margin; every 40-GB and 80-GB card holds every run at B = 64 |

**The memory rule** (engineering, not an arm): any run type whose single-level phase-0 peak exceeds 20 GB runs two-level; every L = 1,200 run is two-level. Neither changes a number (identity 21).

---

## 4. Training data and objective

- **Data:** the Seamless Interaction train split, 100-ms windows of both people, as harness v7's loader provides them: per window both people's features (65 channels per person; vision, voice, words), the window's Δt and gap flags, the session's reset at a life's start. Validation and test splits as the harness fixes them. EI1 read `training/data/README.md` for stream names only and opened no data.
- **Objective:** harness v7's L_total, unchanged, on every setting: the per-horizon Gaussian negative log-likelihood of both people's future features over the seven windows (μ, σ² from line (3) of the setting), the VIB term, the K4 terms with shares (0.4, 0.2, 0.4) and the word clause at factor 1, (iii)'s two labelled forms as the harness defines them, and nothing else.
  - **No objective term rewards his expressions:** his future features are forecast targets with her own, weighted as the harness weights them; no term rewards any change in what he expresses, and the map's write path receives no gradient from a quantity defined on his reaction to her.
  - TD settings learn their discount rows from the same loss through the read's A(τ), B(τ) heads; the TD target is a write-side quantity under stop-gradient (semi-gradient), as EH4 and EH3 specify.
  - No auxiliary loss is added in v4. The z_f normaliser, the outlook scale, the population tables and the fidelity sums are statistics, not objectives.

---

## 5. Recipe, gate, budget and rules

### 5.1 Recipe (EH1 §5.1 kept; changes)

1. **Phase 0 (≈ 0.3 GPU-hours):** every test of §2.7; `mem.phase0` per run type; the fp64 LU timing plan (EH1's); the τ₁ check is armed.
2. **Curriculum (the first 15 %):** operator rows drawn without keep codes; trackers fill; the first population snapshot at 10 %.
3. **Main phase:** keep codes and every operator row drawn per stream (v7's draws); population snapshots each 10 %; `hold_stat` drawn ½ / ½ in C where hold is on; the own-form sub-row drawn per v4-8's table.
4. **The K4 phase:** as v7 (shares, factor, readings), with c_w stored and the heads recomputed.
5. **Optimiser and precision:** AdamW, the harness's schedule; bf16 activations, fp32 state, fp64 where §where-list items say so; gradient clipping at the harness's norm; B = 64 streams (A0 at 48 in the K4 phase), L = 600 (long runs 1,200).

### 5.2 The gate (the short run before full runs)

The gate runs every supported setting at 20 % of a full run and checks, each as a pass / fail logged before any loss is compared:
- alive: no NaN or infinity; the device denominator minimum > 0; ν ≥ 1 held; **τ₁ ≤ 0.3 s** (v4-7: if it fails, the box is applied for the full runs, labelled);
- **calibration of z_f:** mean z_f² per person × channel group in [0.8, 1.25] at "off" under `zf_scale = running`; if it fails and `tracker` passes, `tracker` is adopted, labelled; `model`'s value is reported beside;
- the bracket's mean (`voltd.bracket`) on the held-out stream;
- the responsibility clip share (cause × td; `lik_grad = sg_state` reported if > 5 %);
- `centre_grad = on` reported against off;
- the measured peak against §3.3.

### 5.3 Baselines

The harness's: A0 (attention over the stream, matched parameters), A4 / A4′ (the map with the keep switch only), A1 / A1′, A8, EB1's no-map reader, a GRU and an LSTM state of matched size, an SSM of matched size (S4D-style diagonal, Mamba-style selective), linear attention and DeltaNet / gated delta (the GDN nesting, exact by flags), and the persistence and per-stream mean forecasters. Every entrant and baseline sees the same data, loss and operator-row draws.

### 5.4 Budget (GPU-hours, A100-80G class; private arithmetic, not evidence)

| Item | v4 | EH1 v3 | Note |
|---|---|---|---|
| **P1″ (this code base's own runs):** gate | 7.3–15.7 | 7.1–15.4 | + the guard and normalisers |
| full runs (S, C; store off and on) | 14.5–24.9 | 14.5–24.9 | |
| K4 phase | 0.8–2.4 | 0.8–2.4 | |
| seeds | 12.5–21.5 | 12.5–21.5 | |
| long runs (two-level recompute) | 2.9–5.0 | 2.3–4.0 | +25 % recompute |
| bias run | in H | 3.3–6.7 | moved to H (v7's ownership) |
| **P1″ total** | **38.0–69.5 (central ≈ 54)** | 43–79 (61) first wave | |
| H (harness, EH6's restated) | 10.5–20.7 (15.6) | | |
| E (evaluation) | 6.7–10.4 (8.6) | 1.7–3.3 within EH1 | |
| P2′ (cause, EH2) | 30–53 (41) | | |
| P3″ (EH4 C pair; N2-C, N3-C, N4 at the gate; `zf_scale` arms) | 16.2–28.4 (22.3) | | |
| EH3 (cause × td) arm | 9.7–17.8 (13.7) | reserved | `lik_temper` and filing arms by Rule A |
| **first wave** | **≈ 111–200 (central ≈ 155, about 6.5 days on one card)** | | without EH3 ≈ 101–182 (142); lean (one seed fewer, gate at 15 %) ≈ 123 |
| store tier (if the store is drawn) | +23–43 (≈ 33) | +22–40 | |

How these sets are combined into one schedule, and which are cut if the budget binds, is EI2's.

### 5.5 Rules

1. **Rule A** for every arm choice (v7 §11.2): the arm is chosen on the validation loss averaged over every operator-row cell, with a paired bootstrap and simultaneous intervals over cells; a tie keeps the code's starting value, labelled "tie".
2. **Cells are not pooled over floor levels or keep criteria:** each floor level and each keep criterion is its own cell in every comparison.
3. Arms that are diagnostics (`centre_grad`, `read_between = B`, `loo_guard = off`, `record_ctx`, `rate_input`) are reported, never adopted.
4. `zf_scale` is decided by calibration (§5.2), never loss.
5. The checkpoint structure is decided by memory (§3.3), never loss.
6. No switch row is chosen, and no row's draw distribution is tuned on loss.
7. Every log is per level and per cell (§5.6).
8. Seeds: three per full run; a choice that flips across seeds is reported "unstable" and keeps the starting value.
9. The live twin runs the same code path (`compiled.eager`, the live scheduler), with the population table frozen at the last snapshot.
10. Reported-only flags stay reported.
11. **`hold_stat` by fidelity** (v4-11): on evaluation streams and the logging sub-batch, per held entry, P_keep (write weight that came from keep-triggered writes, decayed as the entry's own retention decays it) and P_all (all write weight, decayed alike); F = mean over held entries of P_keep / P_all, per keep code and level. The value with the higher F wins per a paired bootstrap with simultaneous intervals over keep-code cells; if the winner differs by level, the choice is made per keep code by F; if no difference is resolved, `deviation` is kept, labelled an engineering tie-break. Loss is reported beside F and never decides.

### 5.6 Logs (added to EH1's)

The device denominator minimum and the flagged-slot count per row; population share per code; the z_f calibration per person × group and level; the outlook keep share and its key-motion share per level; the bracket mean per row group; the responsibility-Jacobian norm and clip share; the self-filing share and the realised birth rate in cause × td beside EH2's at the same A_rel; **rate-response logs at every level**, with `rate_input = masked` reported per level; the T40′ logit change; the fidelity F per keep code and level; the measured memory peak per run type.

---

## 6. Comparison with existing operations

| Operation | What it keeps | Where this code base agrees | Where it differs |
|---|---|---|---|
| **Attention** (Transformer) | every past token, read by similarity | the store's read (line (3)) is an attention read over stored records with a softmax score | the map is a fixed-size summary written online; past moments are forgotten unless kept; the read carries a variance; cost per frame is constant, not growing with the past |
| **SSMs** (S4, S4D, Mamba) | a linear state with learned (Mamba: input-dependent) decay | the forgetting (γ, ρ, the OU decay, discount rows) is a learned, input-dependent, exact-in-Δt decay of a state, like a selective SSM | the state is a key-addressed table (rows × slots) written by an error-correcting rule, not an additive input projection; certainty, causes and changeability are second states an SSM does not carry |
| **Linear attention and fast weights** (Schmidhuber's fast weights; DeltaNet; gated delta) | an associative matrix written by outer products | (1S) is a gated delta rule (the GDN-λ/γ/κ nestings are exact by flags); (1C) is its Kalman generalisation with joint writers | the write is per-entry precision-weighted (C), per-moment filed (cause), changeability-scaled (vol), or bootstrapped over discounts (td); keep, hold and floor are operator rows on that write |
| **LSTM / GRU** | a gated vector state | gates on retention and write (ρ, γ, β) play the same role | the state is addressed by a learned sparse key, so what is written for one context does not move another's entries; every rate is exact in Δt over gaps |
| **NTM / DNC** | an external memory with content and location addressing, usage and link matrices | content-addressed slots with sparse keys; the store is an external, append-only memory with a learned read | no location heads or temporal link matrix; writes are statistical updates (Kalman, Bayesian filing, TD), so each entry has a meaning (a mean with a precision or a changeability); allocation of new causes is a learned birth, not a usage heuristic |

The nearest single operation is a gated delta network whose write is a Kalman step with joint writers and whose slots carry precision; the settings add the hypotheses of the other families as second states on the same table.

---

## 7. The G5 table (EH1's, with v4's column changes)

| Bound | S | C | cause | vol | td family | vol × td | cause × td |
|---|---|---|---|---|---|---|---|
| G1: a kept moment's weight does not depend on its own target | live exact; training O(lr/B), reported by T40′ | as S | as S | as S | as S (writes at t − 1) | as S | as S |
| G2: retention ≥ the floor at each floor level | exact | exact | exact | exact (floor_𝒜) | exact | exact | exact |
| G3: dilute bounds the write per level | exact | exact | exact | exact (ς, ς̃) | exact on z_f | exact (ς on z_f, ς̃ on Z) | exact on z_f |
| G4: hold freezes held entries | exact | exact (both `hold_stat` values) | exact | exact | exact | not implemented | exact |
| **G5: response to his rate** | bounded at dilute levels by the input clip, **unbounded at off** | as S | as S | as S | as S | as S | as S |
| H1–H3 | as EH1 | as EH1 | as EH1 | as EH1 | as EH1 | as EH1 | as EH1 |

The G5 column is reported with the rate-response logs at every level, and `rate_input = masked` is reported per level beside it. In cause × td the G5 cell is rewritten: his rate reaches the filing through the context rows of (1·x), bounded at dilute levels by the same clip, unbounded at off, with the self-filing share logged.

---

## 8. Configuration table (switches as operator configurations)

Every switch is a row of u, drawn per stream in training, set by the operator live. **No row has a default here; none is chosen; none is labelled as chosen.**

| Switch (decision name) | Operator row(s) it maps to | What the code does at each value |
|---|---|---|
| hostile.binds | K4 readings (v7 slots) | which writer's context binds under a strict reading (c or c_w) |
| bond.any | K4 factor slot | the factor on his writes |
| detach | key-route rows | `key_detach` on or off for the write keys |
| letgo.operator | keep.decay, floor | how a kept moment's weight decays; retention floor level |
| L25 / L27 | dilute level, keep code | the singular-evening rows' values |
| protest.valued | K4 word clause | the word clause's factor (bound at 1 by the brief; the row exists) |
| own.time | absence clock | Δt as seen by the decay (gap handling) |
| ache.ages | keep.decay | age dependence of a kept weight |
| mourn.drains | partner rows | the drain of a partner's entries (not drawn in v7; maps to 0) |
| **seek.forecast** | **guarded, no row** | **every route to a forecast handle is private:** the read (line (3) of each setting), the cause posterior (1·c)/(1·x), `fast_ref`, `mread`, `vol_centre`, the store read and the key function; `guard.doors` checks each, and an import lint forbids any public caller |
| attn.feeds | rate-input rows | whether his rate enters x (G5) |
| omission.stings | gap rows | gap replay budget (0 ≡ off) |
| K4 and its readings, K4b | K4 slots | shares (0.4, 0.2, 0.4), the readings, (iii)'s two labelled forms |
| K9 / Q36 | v7's slots | as v7 |
| send_snippets | none in the map | not a map operation; outside this code base |
| habit exponents | keep.decay exponent | the exponent of age |
| erasing-or-overlaying | `cause_birth` one-hot, overlay value v = ½ + ½ z_A | erase, overlay at A_rel, or no birth |
| the singular evening, keep_singular | keep code, criterion, own-form sub-row | which statistic, at which percentile, triggers keep |
| disclose.valued | v7's slot | as v7 |
| ϑ_N | none (no effect) | the source argument exists; no line reads it |
| the prior pull on means | `pull_means` path; slot pending EI2 | off sets retention of means toward the population to 1; with floor > 0 undefined, raises. If not drawn: "off is outside every trained entrant; choosing it live needs a training run; its cost is unscored" |
| guests' templates | v7's slot | as v7 |
| cause_birth | three-slot one-hot | as above |
| **any permanence floor** | floor on bit, log-rate code, `keep_vs_floor` | drawn at levels spanning the gap law; none chosen. Columns below |

**The floor's levels** (private arithmetic):

| Floor level (rate) | Half-life | Retention after one month | after one year |
|---|---|---|---|
| 1 / week | 4.85 d | 0.0138 | 10^−22.6 |
| 1 / day | 16.6 h | 9.4·10⁻¹⁴ | 10^−158.5 |
| 1 / hour | 41.6 min | ≈ 10^−313 | 10^−3804 |

---

## 9. Hosted settings: what each file owns

| Setting | Owner of the mechanism | Owner of the code path in v4 | What v4 changed in it |
|---|---|---|---|
| cause | EH2 (EI's cause slot) | `second/cause.py` | z_A in the overlay value; two-level checkpointing |
| vol | EH5 | `second/vol.py` | `vol_centre` at sg(ν), 64 nodes; `xr` in place |
| td-spread, td-C/slot | EH4 | `second/spread.py`, `second/cert.py` | z_f running normaliser; τ₁ gate; outlook |
| td-C/delta | this file | `second/cert.py` | new |
| vol × td | this file (one module) | `second/voltd.py` | clock, Z floor, centre, ς / ς̃ split |
| cause × td | EH3 (EI's cause × td slot if any) | `second/cause.py` (td path) | `lik_temper = phi` main; A(τ) read; X5 at fixed a; guard |

Each owner's later file may change its lines; the interface (§2.6) and the shared functions (v4-6) do not change without a v5.

---

## 10. Ablation predictions (stated before any run; not evidence)

1. `loo_guard = off` against on: identical loss at store off; at store on, a difference only on rows with two dominant replay writers beside a held slot, visible in the flagged-slot log, not in the mean loss.
2. `zf_scale = model` against running: under autocorrelated features, `model` keeps fewer frames at "off" than its nominal share and dilutes less than its level says; `running` meets the calibration band.
3. vol × td without the φ clock: A drifts upward on slow rows over a life (the overcount of identity 17); with it, the bracket's mean stays at 0.
4. cause × td `lik_temper = none` against phi: under `none`, more moments self-file to the current cause (the self-filing share rises) and fewer causes are born at the same A_rel.
5. outlook against frame keeps: the outlook form keeps fewer moments and more of them sit at changes of context; its key-motion share is non-zero at every level.
6. td-C/delta against td-C/slot: equal on near one-hot keys; delta better calibrated where keys overlap.

---

## 11. Ingredients, and what was left out

**Used:** A7 (stored records re-encoded at use: the birth context recomputed at closing); B2 (the map family); B10 (divisive normalisation by a pooled lived scale: the running normaliser of z_f and of the outlook); B11 (a bounded-influence weight: the dilute ς); B7; A6; D1; A8 / A9; X1 U10, U2, S5, S8; X2 I8, I2, I32; X3 B12; D6.

**Left out:**
- a learned normaliser (it would make calibration a loss question);
- an exclusion of kept or held frames from the normaliser's sums (level-dependent scale; v4-7);
- the derivative form of `vol_centre` as an adopted arm (it confounds ν with A);
- a cause × vol or cause × td × vol setting (four assignments);
- an upper clip on A in training;
- hold in vol × td;
- any learned prior over operator rows.

---

## 12. What could reach Claude

Nothing from this file. No fixed text for Claude is proposed. The forecast handle has no public door (§8, `guard.doors`).

---

## 13. Objection table: every EH critic objection against EH1, and the EH3 and EH4 objections folded in

| Source | Objection | Repair | Where |
|---|---|---|---|
| CCEH1 EH1-S1 | the J > 2 leave-one-out increment loses digits and can turn negative with two dominant writers beside a held slot | direct fp64 leave-one-out solve for slots with Σ̄q > 0.99, fixed shape, safe denominator; T26‴ | v4-1; identities 9′, 15; `cert.loo_guard` |
| CCEH1 EH1-m1 | stored and recomputed birth logits differ in precision | fp16 cast of c before the heads | v4-2; `ring.birth_ctx` |
| CCEH1 EH1-m2 | G1 holds live, not exactly in training | the note "live exact; training O(lr/B)" and T40′'s reported logit change | §7; `g1.recompute` |
| CCEH1 EH1-m3 | vol × td receives ≈ 1/(1 − γ) correlated brackets per return | the φ^TD level-3 clock at every level; one module | v4-9; identity 17; (2·tA) |
| CCEH1 EH1-m4 | the gradient through c_ℓ makes ν a second knob on A | `vol_centre` at sg(ν); the derivative form a reported arm | v4-9; `vol.centre` |
| CCEH2 J1 | memory tables omit boundary terms; the ring block is versioned per boundary | segmented append-only block; two-level checkpointing; every table states its boundary term; phase-0 test | v4-3; §3.3; `ring.segments`, `ckpt.two_level`, `mem.phase0` |
| EH5-S1 (with J1) | `xr` versioned per boundary costs 6.5–32 GB | in place with a generation counter, capacity span + L | v4-3; identity 19; `xr.generation` |
| CCEH2 J2 | trackers cold at a life's start; `nan` sentinel | population until warm; +∞ sentinel; keep codes after the curriculum | v4-4; `trk.*` |
| CCEH2 J3 | TD functions duplicated; test numbers collide | three shared functions; one test-name table | v4-6; §2.7 |
| CCEH2 J4 | the overlay level is not in the operator row | z_A encoded in the overlay slot's value | §2.3; `rows.u` |
| CCEH2 J5 | hold support differs by setting | each module's own test governs; not-implemented maps to 0 | §2.6 |
| CCEH2 J6 | `vol_centre` quadrature and ν range unstated | 64 nodes, ν ≥ 1 adopted; derivative reported only | v4-9 |
| CCEH2 J7 | host synchronisation inside compiled segments | host-side buckets from the schedule; device minimum with `_assert_async` | v4-5; `cert.no_sync` |
| CCEH2 S1 / minors | the store's fp64 path data-dependent in shape | fixed bucket per segment; padded rows at π = 0 | v4-5 |
| CCEH3 on `hold_stat` | `hold_stat` chosen by loss, or as an operator row, decides a switch's meaning | decided by fidelity to the singular-evening switch; an implementation sub-row | v4-11; rule 11; `hold.fidelity` |
| CCEH3 m2 | G5 at dilute levels unreported per level | rate-response logs at every level; `rate_input = masked` per level; G5 column wording | §5.6; §7 |
| CCEH3 m3 | the floor's levels lack their consequences | half-life, month and year columns | §8 |
| CCEH3 m4 | labels on undrawn rows | every undrawn row labelled; none chosen | §8 |
| CCEH3 H4 | no code path for the prior pull's "off" | `pull_means` path; with floor > 0 raises; label if undrawn | v4-12; `floor.levels` |
| CCEH3 H5 | the frame form ignores an outlook that changes without an unusual frame | the outlook keep form, keep side only, labelled | v4-8; `outlook.keymotion` |
| CCEH1 EH3-S1 | filing counts slow rows at 1/(1 − γ) the nats that writing does | `lik_temper = phi` the main arm; TX27 | v4-10; identity 20; `causetd.temper` |
| CCEH1 EH3-m1 | (3·x)'s between-cause variance is wrong when A(τ) mixes discounts | the variance mapped through A(τ) exactly; L as L ⊙ L | (3·x); identity 18; `causetd.read_tau` |
| CCEH1 EH3-m2; CCEH2 EH3-S1 | z_f's scale in cause × td excludes between-cause and epistemic parts / is miscalibrated | both parts unscaled in s²_epi; running aleatoric normaliser | v4-7 |
| CCEH2 EH3-minor 2 | X5 claimed with a responsibility Jacobian of both signs | X5 stated at fixed a; Jacobian and clip logs; `lik_grad = sg_state` arm | v4-10 |
| CCEH3 on EH3 [F1]–[F4] | the forecast handle's doors; `cause_birth` levels pooled; capacity; G5 cell | line (1·x) private, both doors in `guard.doors`; `cause_birth` levels as cells under Rule A; capacity log and a K = 32 gate ablation; G5 cell rewritten | v4-10; §5.5 rule 2; §7 |
| CCEH1 EH4-S1; CCEH2 EH4-S1 | z_f's model scale is miscalibrated under autocorrelated features | running normaliser; `zf_scale` by calibration; `zf.ar1` | v4-7; identity 16 |
| CCEH1 EH4-m1 | vol × td's Z moves A with the level-free dispersion of slow rows | ŝ^A floored by the row group's running δ² baseline; model-only noise a Rule-A arm | v4-9 |
| CCEH1 EH4-m2 | φ inside vol × td's gain double-counts the clock | π without φ in X; φ on the bracket | v4-9 |
| CCEH1 EH4-m3 | the fastest row may become a smoothed outlook, biasing z_f | τ₁ ≤ 0.3 s gate condition; box if it fails | v4-7; §5.2 |
| CCEH3 EH4-S1 | keep only on unusual frames misses outlook changes | the outlook keep form (as H5) | v4-8 |
| CCEH2 EH4 (tests) | TT numbers collide with EH1's | names | §2.7 |

## 14. Own objections (EI1 against v4)

1. **The running normaliser lags a change of regime by about its hour-long decay.** For that hour z_f is scaled by the old regime; a level bounds a slightly different share of frames. Accepted: a faster decay makes the scale follow the frames it judges. The lag is logged through the calibration per level.
2. **The outlook form includes key motion.** It is labelled, and the share is reported; separating the two would need a key-motion model, which is a fourth line.
3. **The segmented block is new code.** If `ring.segments` fails, the fallback is CCEH2's accounting with two-level checkpointing (§3.3's left column, two-level), within 24 GB for every run but A0 single-level.
4. **Fidelity is measured on an 8-stream logging sub-batch and evaluation streams only.** Its interval may be wide; a null result keeps `deviation`, labelled.
5. **cause × td's budget assumes EH3's arms run at the gate's length.** If the self-filing share is unstable across seeds, EH3's arm budget grows by a seed.

## 15. Joins and open items

- **[P-EI2]** the prior pull's slot or label; harness v8's layout (the overlay value's span A_min; sub-row tables); the final test-name table; the budget sets and cuts.
- **[EI cause slot]** cause × td's sub-row 1 {b̃, frame, outlook} pending the cause designer's agreement.
- Open: whether `tracker` or `running` passes the calibration band (the gate decides); whether τ₁'s box is needed; the measured peaks (phase 0).

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
