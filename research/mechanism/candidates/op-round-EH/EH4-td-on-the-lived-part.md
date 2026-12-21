# EH4: TD on the lived part

**Count and length, stated first.**
- **Three display lines and three assignments per setting:** the map M (line 1), one second state Z (line 2, in one of three forms chosen per run by `second ∈ {cert, spread, vol}`: EH4-C, EH4-V, EH4-A), and the read (line 3). This is the same structure as EG3. No setting adds a line, and no line assigns a new stored variable.
- **Counting convention:** CCEB1's, as kept by CCEF1 and CCEG1. One linear map followed by one named primitive is a projection. A recurrence, or a selection that changes state, is an equation. A line that assigns two stored variables by two rules counts twice; one rule on a stacked state counts once. Underbraced sub-expressions that are not stored are accepted, and a per-setting table of closed forms counts as part of its line (CCEG1). Running-percentile trackers are stored bookkeeping without gradient, outside the three lines, as CCEG2 H2 and CCEG3 rule for EG1's trackers and EG5's γ̄.
- **Against EG3, in EG3's own whitespace convention** (its len.py, re-run unchanged in /tmp/claude-0/EH4/len_eg3.py):
  - EH4-C: 128 tokens against EG3-C's 128, **0 %**.
  - EH4-V: 117 against 117, **0 %**.
  - EH4-A: 138 against 138, **0 %**. The only change in any displayed line is in (2A): the bracket's centre −1 becomes −c_ℓ, and ς becomes ς̃ (the level's bound read on Z itself).
- **On CCEG1's common LaTeX footing** (its len.py, run over this file's and EG3's display blocks; /tmp/claude-0/EH4/len_ccg.txt): lines (1), (2C), (2V) and (3) are identical token for token. (2A) is **+1 token**, because c_ℓ is two tokens where 1 was one (about +0.3 % of the A set).
- **The where-list** grows by two items net: the fresh-part statistic z_f with its frame-scale variance ŝ²_f, and the consistency constant c_ℓ (A only). Nothing leaves it: err_var stays, but it now feeds only A's per-entry Z and the calibration logs; it no longer sets ς or the keep flag.
- **So EH4 is as long as EG3 in every displayed line**, except (2A), which is one token longer on CCEG1's footing and equal in EG3's. It is two where-list items longer.

## The three equations

Seats r ∈ {∘ her, • him}, processed step t, elapsed time Δt_t. Rows p = (o, h, c): person o in the reading seat's order, learned discount h (7), channel c (65), so P = 910. Slots j, K = 128. The write at step t is for the **previous moment** (key k^r_{t−1}); its target is formed from the present frame and the present key.

$$
\textbf{(1) map}\qquad M_t=\underbrace{W_0+\tilde\rho_t\odot(M_{t-1}-W_0)}_{\bar M_t}\;+\;\sum_{r}H^r_t\odot\Big(\big[\underbrace{(1-\gamma_t)\odot f^r_t+\gamma_t\odot\bar M_t\,k^r_t}_{y^r_t\ \text{(TD target)}}\big]\mathbf 1_K^{\top}-\bar M_t\Big)
$$

$$
\textbf{(2C) certainty}\qquad \Lambda_t=\underbrace{\rho_t\odot\Lambda_{t-1}+(1-\rho_t)\odot\Lambda_0}_{\bar\Lambda_t}\;+\;\sum_r\operatorname{diag}(\pi^r_t)\,\check K^r_{t-1}
$$

$$
\textbf{(2V) spread}\qquad V_t=\underbrace{V_0+\rho_t\odot(V_{t-1}-V_0)}_{\bar V_t}+\sum_r H^{r}_t\odot\Big(\big[\delta^r_t\odot\delta^r_t+\gamma_t\odot\gamma_t\odot\bar V_tk^r_t\big]\mathbf 1_K^{\top}-\bar V_t\Big),\qquad \delta^r_t=y^r_t-\bar M_tk^r_{t-1}
$$

$$
\textbf{(2A) changeability}\qquad A_t=\operatorname{clip}_{\mathcal A}\Big(\underbrace{A_0+e^{-\Delta t_t r_A}\odot(A_{t-1}-A_0)}_{\bar A_t}+\sum_r\mu^r_{t-1}\odot\kappa^{r\,\odot2}_t\odot\big(m^r_t\,\hat e^{r\top}_{t-1}\big)\odot\big[(\tilde\varsigma^r_t\odot Z^r_t)^{\odot2}-c_\ell\big]\Big)
$$

$$
\textbf{(3) read}\qquad\big(\mu^r_t(\tau),\,\sigma^{2\,r}_t(\tau)\big)=\Big(L\,A(\tau)\,M_tk^r_t,\ (L\odot L)\,B(\tau)\,\hat S_t(k^r_t)\Big)\;\oplus\;D_\theta\Big(\mathrm{VIB}\big(\Pi[\,M_tk^r_t;\ \hat S_t(k^r_t);\ M_tq^r_t;\ c^r_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big)
$$

**Per setting** (where-list closed forms; nothing here is stored):

| | ρ̃ (retention of M) | H^r_t (entry gain of seat r) | Ŝ_t(k) (spread at a key) | err_var (predicted Var δ, row h) |
|---|---|---|---|---|
| **C (main arm)** | ρ ⊙ Λ_{t−1} ⊘ Λ̄_t | Λ_t^{⊙−1} ⊙ diag(π^r_t) Ǩ^r_{t−1}, π = `td_evidence` (§3) | Λ_t^{⊙−1}(k ⊙ k) | Σ_j Σ̄_j (k_{t−1,j} − γk_{t,j})² + (1 − γ²) ⊙ ω |
| **V (averager)** | ρ | a^r_t ê^{r⊤}_{t−1}, seats renormalised | V_t k | (1 − γ²) ⊙ (V̄ k_{t−1} + ω_min) |
| **A (arm)** | e^{−Δt e^{A_{t−1}} ⊘ 2S₀} (OU), or ρ under `forget = free` | 𝒩_r[ê^r_{t−1} ⊙ ς^r κ(e^{Ā_t+u^r_{t−1}} Δt π^r_t)] | [S₀ ⊙ (1 − e^{−e^{A_t}τ_h ⊘ S₀}) + κ ⊘ π](k ⊙ k) | (1 − γ²) ⊙ ω ⊘ (1 − κ(k)) |

**Shared where-list items that are new or changed in EH4:**
- **The fresh-part statistic** (CCEG1 EG3-S1, §2). Per person o and channel c, identical on every discount row h of (o, c):

  z²_{f} = e²_f ⊘ ŝ²_f,  e_f = m ⊙ (f^raw_t − (M̄_t k_{t−1})_{h=1}),  ŝ²_f = err_var_{h=1}(k_{t−1}, k_{t−1}) ⊘ (1 − γ₁)², floored at ω^f_min.

  That is: the present frame against the fastest row's outlook at the write key (the one-step forecast the map already holds), on the frame's own scale, read from the setting's own predicted error variance with the bootstrap key set to the write key (no transition term).
- **ς** (every setting, line (1) through H): the singular-evening level read on **z_f**. Off: ς ≡ 1. Learned: Student-t weight (ν + 1)/(ν + z_f²). Dilute at ℓ: ℓ · rsqrt(max(z_f², ℓ²)). The operator's level replaces the learned weight.
- **ς̃ and c_ℓ** (A only, line 2A): the same level read on the per-entry Z (EG4's bracket), with Huber's consistency constant c_ℓ = E_{Z∼N(0,1)}[(ς̃(Z)Z)²]: 1 at off; P(|Z| < ℓ) − 2ℓφ(ℓ) + ℓ²P(|Z| > ℓ) at dilute (1.0000, 0.9999, 0.9205 at ℓ = 8, 4, 2); a 32-point Gauss–Hermite sum at learned, differentiable in ν (0.624 at ν = 1, 0.668 at 4, 0.750 at 8, 0.895 at 30; /tmp/claude-0/EH4/cl.py).
- **A's per-entry Z:** Z = (y − M̄_j) ⊙ √((1 − κ) ⊘ s^A), with s^A = (1 − γ²) ⊙ ω + γ² ⊙ Ŝ^A(k_t): the bootstrap read's own uncertainty enters the noise (CCEF1 join 4's term, as EG3-C already has it through Σ̄).
- **B(τ)** initialised at the lower envelope (§4). The form B(τ) = softplus(head of φ(τ)) ≥ 0 is EG3's.

---

Designer EH4, round EH, 2026-12-21. Slot (op-round-EH/00-brief.md, row EH4): **TD on the lived part**, deepening EG3. The row asks for eight things, each done here:
1. the fresh-part surprise statistic z_f, with a test on switching keys (CCEG1 EG3-S1): §2, TT31;
2. B(τ) at a lower envelope (CCEG1 EG3-m2): §4;
3. the key route in the size-and-persistence (G5) column, with an invariance diagnostic (CCEG3 EG3-S1): §5, §16.3, TT32;
4. the `seek.forecast` guard labelled broader than "off", a guard and not a decision of that switch (CCEG3 m1): §6;
5. K4 write shares (0.4, 0.2, 0.4) (CCEG3 m2): §16.1;
6. EG3-A (changeability on TD) with the level-consistent bracket (CCEG1 EG3-m3, EG4-S1): §7, TT33;
7. the 60–120-s band trained in the C pair by default and in the V pair by trigger (CCEG2 H7, minor 1): §8, §12.3;
8. the carry metric handed to the harness as one function (CCEG2 §2.6): §8.2.

Every objection the three EG critics raised against EG3, and every shared item (CCEG2 H1–H7, CCEG3 H1–H3) that touches it, is answered with a repair in §20, with where each repair sits.

**Read:** the EH brief (Rules for a design, followed as written); problem-core-operation.md (the 2026-12-21 decision in full); brief.md (Goal, Principles); report.md (the summary, the open list with its context notes through round EG, Report 132); critic-CCEG1, CCEG2 and CCEG3 in full; EG3 in full (the file deepened); EG1 (the three equations, the hosted settings and their where-lists, §2.3 u, §2.6 interface, §2.8 tests, §7.1 G5, §8 rows); EG4 (equations, objects, sources); EG6 §2–§3 (band, carry, u). I did not open training/data/README.md or loader.py: EE1's frozen layout, as EG1 and EG3 restate it, gives every shape used here. **No data was opened. Nothing was trained or simulated.**

**Private checks** in /tmp/claude-0/EH4/ (algebra and counts only; **not evidence**):
- len_eg3.py: EG3's whitespace counts, re-run; the (2A) change counted (37 tokens before and after).
- zf.py: **exact expectations** (no sampling) on a two-state Markov key with frame mean depending on the state, the map at its TD fixed point, with and without signed key jitter. It compares E[ε̃²] of EG3's whole-error statistic, CCEG1's per-row fresh form, and EH4's frame form, per discount (§2.3).
- benv.py: EG3's kernel construction of the initial A(τ) and s(τ) = AᵀCA / Σ A_h²C_hh over a 64-point log grid of horizons from 0.3 to 120 s. s ranges 0.058–0.304; its 5th percentile is **0.060** (§4).
- cl.py: c_ℓ in closed form and by Gauss–Hermite quadrature (32 and 200 points).
- len_ccg.txt: CCEG1's LaTeX token script over EG3's and this file's display lines.

---

## In words

- Her state is, as in EG3, a map from "the lived context now" to "what each of us will be doing, on average, over the next tenth of a second, …, several minutes", one average per learned discount. Every frame corrects the moment just past toward the present frame plus what the map now expects from the present context on.
- **What changes is which part of that correction counts as surprise.**
  - The correction on a slow row is almost all *outlook shift*: the context moved, so the expected future moved. Only a sliver is the present frame.
  - EG3 measured surprise on the whole correction, so on slow rows "singular" meant "the context jumped", and with sparse keys even "the key wobbled".
  - EH4 measures surprise only on the present frame, against what the map expected for this frame, on the frame's own scale. That is one statistic per person and channel, the same on every timescale. Shifts of outlook still flow through the map at full gain at every level; they are what TD is for.
- Every other change is a repair the critics asked for: one shared evidence function with the code base; a variance read that starts below its target so the decoder can add the rest; the key route shown in the size-and-persistence column, with a diagnostic; the guard labelled for what it is; the K4 shares; a level-consistent bracket in the changeability arm; the band where it is cheapest; and the carry metric moved to the harness.
- Nothing names a slot, a timescale that matters, a situation or a feeling. Keys, discounts, gains, noise and retention are learned.

---

## 1. What changes from EG3

| EG3 item | EH4 | Reason |
|---|---|---|
| ς and the own keep statistic read the calibrated **whole** TD error per row | they read **z_f**, the present frame against the fastest row's outlook at k_{t−1}, on the frame scale; the same value on all seven rows of (o, c) | CCEG1 EG3-S1: on slow rows the whole error is outlook shift (§2) |
| `keep_statistic` ∈ {common, own-whole, own-present} | {common, own (= z_f)}, ½ / ½. "Whole" is withdrawn as a keep criterion: on rows slower than about 1 s it ranks key motion, not moments (§2.3). It stays as a gate arm (`stat = whole`) and a log | CCEG1 EG3-S1 (ii) |
| π = m φ^TD ς ⊘ ω in a private where-list; EG1's hosted td-C had another form | **one `td_evidence` and one `err_var`**, written as functions for EH1 to host; EG1's γ²v term in π is a gate arm (`boot_noise = pi`) | CCEG1 EG3-m1, EG1-m2; CCEG2 S1 |
| B(τ) initialised at A²·s(τ) (the i.i.d. value) | B(τ) initialised at A²·s₅, s₅ = 0.060, the 5th percentile of s over the horizon grid | CCEG1 EG3-m2 |
| G5 column: C "neutral at the write" | the key route and the rate route written into every G5 cell, with an invariance diagnostic | CCEG3 EG3-S1, H1 |
| guard: "off by construction" | labelled "encodes no act path; broader than `seek.forecast = off`; not the record's direct-effect form; a guard, not a decision" | CCEG3 m1 |
| `self_write`, `k4_write` at (0.25, 0.25, 0.5) | (0.4, 0.2, 0.4) | CCEG3 m2 |
| (2A) bracket [(ςZ)² − 1], ς read on z | [(ς̃Z)² − c_ℓ], ς̃ read on Z itself; squared form at every level; the bootstrap's uncertainty in A's noise | CCEG1 EG3-m3, EG4-S1; CCEG3 on EG4 |
| band trained in both pairs | in the C pair by default; in the V pair by trigger | CCEG2 H7, minor 1 |
| carry metric owned by EG3 | handed to the harness as `carry_metric`, specified in §8.2 | CCEG2 EG6 S1 |
| EG3-V and N1-V with two more seeds each | seeds by trigger only | CCEG2 minor 2 |
| permanence floor {none, 1/h, 1/10 min} | {none, 1/week, 1/day, 1/hour} at equal shares, none chosen; the prior-pull fact beside it | CCEG3 H2 |
| hold only under `keep.decay = exempt` | hold its own bit (EG1's layout), supported in C and V, "not implemented" in A; its tracker over unheld entries | CCEG3 H3; CCEG3 EG1-m1 |
| "running percentile" unspecified | the harness's tracker class (CCEG2 H2), as state, reset and parity tested | CCEG2 H2 |
| u ∈ ℝ³² of EG3's own | the harness's `OperatorRows` (v6's 39 slots, or v7's), with EH4's code map only | CCEG2 H3 |
| decision rules: "a sign flip at any level" | only **significant** flips count, over a pre-registered cell list | CCEG2 H6 |
| long runs at L = 1,200 checkpointed every 25 steps | every 10 steps, with expandable segments | CCEG2 H5 |
| tests T17–T30 | renumbered into EG1's TT namespace (§13) | CCEG2 S1 |

---

## 2. The fresh-part statistic z_f (CCEG1 EG3-S1)

### 2.1 The split, and where the fresh part is zero-mean

At step t the TD error on row h is

δ_h = y_h − M̄_h k_{t−1} = (1 − γ_h)(f_t − M̄_h k_t) + (M̄_h k_t − M̄_h k_{t−1}),

a fresh part and an outlook shift (CCEG1's split). On the slowest row 1 − γ ≈ 2.4·10⁻⁴, so the fresh part is of order 10⁻⁴σ and the shift dominates by orders of magnitude.

CCEG1's repair reads the fresh part on its own per-frame scale: (f − M̄_h k_t)² ⊘ ŝ²_h. One more step is needed. Let s_t be the true context and g(s) = E[f_t | s_t = s]. At the TD fixed point M_h(s) is the discounted future from s, not g(s). So

E[(f_t − M_h k_t)² | s_t] = σ² + (g(s_t) − M_h(s_t))²,

which is biased on slow rows whenever the frame's mean depends on the context, and that is the normal case, since keys are trained to be predictive. The zero-mean fresh innovation is f_t − E[f_t | what was known before the frame]. The map already holds that forecast on its fastest row: M̄_{h=1} k_{t−1}, the discounted future at the shortest learned discount from the write key. Hence EH4's reference:

e_f = f_t − (M̄ k_{t−1})_{h=1}.

It is the present part of the shortest row's TD error, the quantity EG3 already feeds to c as i1, so it costs nothing new.

### 2.2 Its scale

The predicted variance of e_f, from the state before the frame, is the setting's own predicted TD-error variance on the fastest row with the bootstrap key set equal to the write key (no transition term), divided by (1 − γ₁)²:

ŝ²_f = err_var_{h=1}(k_{t−1}, k_{t−1}) ⊘ (1 − γ₁)².

Per setting this is:
- **C:** Σ_j Σ̄_{1,j} k²_{t−1,j} + η₁ω₁, with η₁ = (1 + γ₁)/(1 − γ₁). That is the epistemic uncertainty of the one-step forecast plus the fastest row's return-scale noise converted to the frame scale (Var of a discounted average of i.i.d. noise is (1 − γ)/(1 + γ) of the frame variance).
- **V:** η₁ V̄_1 k_{t−1}, as CCEG1 proposed for V, but at k_{t−1}.
- **A:** η₁ ω₁ ⊘ (1 − κ_1(k_{t−1})), EF5's predicted innovation variance on the fastest row.

The floor is ω^f_min = ℓ⁻² at a dilute level and 10⁻⁴ otherwise, on the frame scale, so ℓ means the same SD units on every channel.

**Why the fastest row and not a new head.** A per-frame noise head would get gradient only through ς at non-off levels, so nothing would calibrate it. The fastest row's ω (C, A) and V̄ (V) are already trained or estimated by the operation, and on that row the conversion η₁ is mild: 2.2 at τ₁ = 0.1 s and Δt = 0.1 s. If τ₁ is learned upward, η₁ grows (8.5 at 0.4 s), and the autocorrelation that η₁ ignores grows with it. So η₁ and τ₁ are logged, and calibration is a gate condition (§12.2).

### 2.3 What the algebra shows (zf.py; exact expectations, not evidence)

Two contexts switch with probability p per 0.1-s frame. The frame mean differs by Δμ (frame SD 1). Keys are exact or carry signed jitter of SD 0.05 (the slot weight wobbles by 0.05). The map is at its TD fixed point, and the slot is confirmed (epistemic term 0). EG3's normaliser is taken at its i.i.d. value. Each column below is E[statistic²], which is 1 when the statistic is calibrated.

| τ_h | EG3 whole error (p = 10⁻³, Δμ = 1, no jitter) | same, jitter 0.05 | CCEG1 per-row fresh (jitter 0.05) | **EH4 frame form z_f (jitter 0.05)** |
|---|---|---|---|---|
| 0.1 s | 1.0 | 1.01 | 1.003 | **1.004** |
| 1.6 s | 1.3 | 2.5 | 1.003 | **1.004** |
| 6.4 s | 4.3 | 20 | 1.005 | **1.004** |
| 25.6 s | 30 | 173 | 1.030 | **1.004** |
| 102 s | 114 | 676 | 1.113 | **1.004** |
| 410 s | 199 | 1,190 | 1.199 | **1.004** |

With Δμ = 2 the per-row fresh form reaches 1.80 on the 410-s row, while z_f stays at 1.014 on every row. Its excess over 1 is p·Δμ², the frames at which the context really switched: a real frame surprise, the same on every row.

So:
- EG3's statistic is off by 10²–10³ on slow rows **even with exact keys**, because true transitions are outlook shift. Key jitter multiplies that further. This is CCEG1's objection, and stronger than stated.
- CCEG1's per-row fresh form removes the shift but keeps a context-dependent bias. On slow rows it fires on frames that are ordinary for the present context but far from its long-run future.
- z_f is calibrated on every row, and key jitter enters only through the fastest row's outlook differences (excess 0.0035 here).

### 2.4 What changes in the operation

- ς (line 1, every setting) and the own keep statistic read z_f. Because z_f is the same on every row of (o, c), **a frame bounded or kept is bounded or kept at every timescale at once**, and the singular test means "was this frame unusual for what was expected now" on one scale on every row (CCEG1's aim).
- **Outlook shifts are never shrunk by ς.** At "learned" and every dilute level, the writes that carry a revised outlook into the slow rows go through at full gain unless the frame itself was unusual. The mechanism of TD is left intact at every level.
- ς is row-local in (o, c): his frame's surprise never bounds her rows' writes, and the reverse.
- err_var (EG3's calibrated whole-error variance) stays. It enters A's per-entry Z (§7), and the log of mean ε̃² − 1 per row group (C's count tempering).

### 2.5 Arms and tests

- Gate arms (one run each, cheap): `zf_ref = row` (CCEG1's literal per-row form) and `stat = whole` (EG3's statistic). Neither is an operator level. They show what the choice of statistic does to the level columns.
- **TT31 (CCEG1's T17′, on switching keys):** a two-state Markov-switching key with features whose mean depends on the state, with and without signed key jitter, the map held at its fixed point. Mean z_f² per discount equals its closed form (≈ 1 + p·Δμ² at exact keys, the same on every discount), to fp64 tolerance; the old statistic's mean ε̃² per discount is reported beside it, as in §2.3. A second case, with i.i.d. features independent of the key and W₀ differing per slot (the map away from its fixed point), checks that z_f's mean is 1 while the old statistic's is not. These are code tests on synthetic tensors, not experiments.

---

## 3. One `td_evidence`, one `err_var` (CCEG1 EG3-m1, EG1-m2; CCEG2 S1)

EG1's hosted td-C and EG3-C differed in the evidence and in the surprise. Both critics rule that EG3's forms govern. EH4 writes them as the two functions EH1 hosts, and renumbers its tests into EG1's TT namespace.

```python
def td_evidence(m, g, vs, om, v_boot, clock='fresh', boot_noise='off'):   # [B,2,2,7,65] each
    phi = (1 - g) if clock == 'fresh' else 1.0                           # φ^TD: one return's information per τ_h lived
    den = om + (g * g * v_boot if boot_noise == 'pi' else 0.0)           # EG1's γ²v in π: gate arm only
    return m * phi * vs / den                                            # π; ω on the return scale
def err_var(Sig_bar, kp, kb, g, om, setting):                            # predicted Var(δ) from the state before the moment
    # C: Σ_j Σ̄_j (kp_j − γ kb_j)² + (1 − γ²) ω   (KTD innovation variance, diagonal prior)
    # V: (1 − γ²)(V̄ kp + ω_min);   A: (1 − γ²) ω / (1 − κ(kp))
```

- **The rate test (TT20, replacing EG1's TT20; CCEG1 EG1-m2):** on a one-hot constant key with i.i.d. features, with `clock = fresh` and `boot_noise = off`, Λ − Λ₀ grows by 1/ω per τ_h lived (fp64, small Δt/τ_h). With `boot_noise = pi`, the same holds in the limit v → 0, and the growth is below it while v > 0. With `clock = step`, it grows by 1/((1 − γ)ω) per τ_h, the 4,000× overcount on the slowest row, and is reported, not offered.
- **Why γ²v is not in π by default.** In C the bootstrap read's uncertainty already enters the surprise through err_var's Σ̄(k_{t−1} − γk_t)² term. In π it is consistent (CCEG1 EG3-m1) and slows confirmation while the successor is unknown, which is a modelling choice that bootstrapping's comparison should make. So it is a gate arm (`boot_noise = pi`), decided under rule 3.
- **The surprise interface** is now ŝ²_f (§2.2), built from err_var with the bootstrap key equal to the write key. EG1's hosted ε̃² form (ǩᵀΛ̄⁻¹ǩ + ω + γ²v) is replaced by err_var for logs and by z_f for ς and keep.
- **vol × td is supported** (CCEG1 EG1-m4; CCEG2 S1): EH4-A is three lines behind EG1's interface, with TT23 (EG4's Riccati test, imported) and TT33 (the bracket).

---

## 4. B(τ) at a lower envelope (CCEG1 EG3-m2)

- **The fact.** The decoder can only add variance, and B(τ) depends on τ alone, so it cannot follow a state-dependent cross-discount covariance. Starting B at the i.i.d. value s(τ) puts it above the truth wherever the real s is lower, and then nothing can correct downward.
- **The repair.** B_h(τ) is initialised at A_h(τ)² · s₅, with s₅ = 0.060, the 5th percentile of s(τ) over a 64-point log grid of the harness's horizons (0.3–120 s; benv.py; the minimum is 0.058). Then BŜ ≤ AᵀCA at about 95 % of horizons under the i.i.d. model, and further below under autocorrelation, which raises s. The decoder's one-sided correction has room everywhere.
- **The form is unchanged:** B = softplus(head of φ(τ)) ≥ 0, learned, with the same weight decay as A. Initialisation touches no data: it is a computation on the seven initial kernels.
- **Gate condition** (as in EG3): coverage of the 68 % interval 55–80 % per horizon and row group, with PIT. The `var_read = diag` arm stays.
- **TT18 amended:** at initialisation, BŜ ≤ AᵀCA at ≥ 95 % of grid horizons under the i.i.d. kernel model; B ≥ 0 always.

---

## 5. The key route, shown, with an invariance diagnostic (CCEG3 EG3-S1, H1)

**The ruling stands:** the bootstrap key k_t is an index, not a per-moment weight, so it is not on the singular-evening row, and prevention is not required (CCEG3). But a frame reaches its own persistence by three routes, and the G5 column must show all three.

1. **Direct:** the frame enters y_t for slot k_{t−1} through (1 − γ)f_t at a gain that, at "off", does not read it (π and a come from c_{t−1}; TT21).
2. **Key route:** c_t reads the frame (the embeddings e^r_t and i1), so k_t depends on it. k_t sets which outlook the moment bootstraps from, and it is also the **write key of the next step**, so it sets which slots the frame's context is filed under, and so whose retention and certainty govern how long its effect lasts.
3. **Rate route (CCEG3 H1):** c_t also sets the next step's retention ρ and the next write's gains, and it reads the frame and the cached z summaries. A rate head can learn "forget faster after an unusual frame". Rates are not per-moment weights, so this is outside G1, and it is the operation's learned law.

Masking i1 from the key head would not close route 2, because the frame also enters c_t through the harness's embeddings. Moving the key to c_{t−1} would change what the TD target means (EG3 §5.3). Neither is proposed.

**The invariance diagnostic.** Scale the frame's innovation, f^λ_t = rp + λ(f_t − rp), and take forward-mode derivatives at λ = 1 (JVPs through the step, eval and every 1,000 training steps on a sub-batch of 8 streams):
- **R_dir:** d/dλ of the write ΔM_t with k_t, c_t and every head held fixed;
- **R_key:** d/dλ of ΔM_t and ΔM_{t+1} through k_t only;
- **R_rate:** d/dλ of ρ̃_{t+1} and of the gains at t + 1 through c_t's non-key heads;
- **two persistence derivatives:** P_key = d/dλ Σ_j k_{t,j}(−log ρ̃_{t+1,j}) (whether a larger frame is filed under slots that forget more slowly), and in C, P_cert = d/dλ Σ_j k_{t,j} log Λ_{t,j} (under more certain slots).

They are reported per row group and per level (off, learned, 8, 4, 2, and each keep code), as the key-route share R_key/(|R_dir| + |R_key|) and the signed P values. "Invariant" means 0. **They decide nothing.** They sit beside the singular-evening row and the G5 table (§16.3).

**TT32:** with a test-only `key_detach` (k_t stop-gradient from c_t), R_key = 0 and P_key = 0 exactly. Without it, each JVP equals central finite differences in fp64 to 10⁻⁶ relative.

---

## 6. The `seek.forecast` guard, labelled (CCEG3 m1)

The guard is EG3's §5.4, unchanged in code: one door to the state (`TDCore` exposes `read()` only, at keys and queries its own heads produce); an fx-graph consumer test; a gradient probe that must give exactly zero into keys, discounts, W₀ and the state for any loss outside the harness's terms; an import lint; and no method that takes an external key, query or act code (TT24, which is EG1's T46 specialised).

**Label, in the file and on the handle row:** "The guard encodes no act path at all. It is **broader than `seek.forecast = off`**: the record's 'off' form is the separable or interventional direct effect (rounds CF–CH), which would still allow some act paths. So the guard is not the record's off form and not a decision of the switch. It is a guard on the present code. No entrant yet computes the narrower form; if the operator ever sets the switch, that form must be computable here before anything is wired."

---

## 7. EH4-A: changeability on TD, with the level-consistent bracket (CCEG1 EG3-m3, EG4-S1)

- **Lines:** (1) with H = 𝒩_r[ê ⊙ ς κ(e^{Ā+u}Δtπ)], and (2A) with [(ς̃Z)² − c_ℓ]. Everything else is EG3-A: κ²-weighted steps (Mathys et al. 2011, eq. 30 at the Riccati fixed point, as EG4 checked in the original), signed μ first (μ ≥ 0 the arm), u's per-slot bias at log(K/support), `forget = free` decisive at the gate.
- **The bracket's centre at every level.** At calibration Z ∼ N(0, 1), but ς̃ ≠ 1 away from "off", so −1 biased every association's changeability by level: by −0.38 at learned (ν = 1) and by −0.08 at ℓ = 2 (CCEG1's table, re-derived in cl.py). With −c_ℓ the bracket has mean 0 at the right changeability at every level. **The level effect then falls only on unusual moments, not on all associations.**
- **The squared form at every level, "off" included** (CCEG3's ruling on EG4: log1p at off is a bound on one moment). EH4-A has no log1p arm.
- **Two statistics, one level.** ς (content write) reads z_f: was the frame unusual. ς̃ (bracket) reads Z: was this association's error unusual. The same level code ℓ (or ν) bounds both, each on its own innovation, so c_ℓ is exact for ς̃. At "off" both are 1 and c = 1.
- **A's noise now carries the bootstrap's uncertainty:** s^A = (1 − γ²)ω + γ²Ŝ^A(k_t). This is EG3-C's Σ̄-term in A's terms.
- **The stated limit.** A's Z is the whole per-entry error, so on slow rows it also carries successor dispersion: true transitions, and key jitter. In §2.3's algebra that is 10²–10³ in E[Z²] at an i.i.d. ω. Only a learned ω that absorbs it keeps A calibrated there. EH4 does not hide this:
  - TT31 reports A's E[Z²] per discount on the switching key;
  - the gate requires mean (ς̃Z)² − c_ℓ per row group within [−0.5, 1] at every level;
  - a row group that fails is reported as "A reads successor dispersion here; changeability not shown". Using z_f in the bracket would make A a frame-surprise rate rather than outlook changeability, so it is named and not taken.
- **TT33:** at Z ∼ N(0, 1) (fp64 quadrature), the bracket's mean is 0 at off, at ℓ ∈ {8, 4, 2} and at learned for ν ∈ {1, 4, 8, 30}. c_ℓ by 32-point Gauss–Hermite is within 10⁻³ of a 200-point sum at ν = 1 and 10⁻⁶ at ν ≥ 4. ∂c/∂ν is finite.
- **Status:** gate arm; a full run by trigger (§12.3).

---

## 8. The band and the carry metric

### 8.1 The 60–120-s band (CCEG2 H7, minor 1; CCEG1 EG6-m3)

- **Default:** the fifth horizon τ ∈ U[60, 120] s (on frames with a 120-s future) is trained in the **C pair** only: EH4-C and N1-C (EF1-C/slot with `target = lived`). N1-C trained on the band is then not EG1's C/slot run. That is booked (§12.3).
- **The V pair by trigger:** EH4-V and N1-V train the band only if EH4-V passes rule 1 against N1-V at 2–30 s. Otherwise the V pair's band is scored untrained and labelled: "untrained band: A(τ) and B(τ) at 60–120 s are extrapolations of φ(τ), and the decoder was never asked for those horizons" (CCEG1 EG6-m3).
- Scored for every entrant on the same frames, outside the primary metric and outside every rule except rule 4 within the C pair.

### 8.2 The carry metric, handed to the harness

EG3 defined it, and EG6 had another. CCEG2 asks the harness to adopt the reset difference. Its specification for the harness's library, which **EH4 no longer owns**:

```python
def carry_metric(entrant, stream, gaps, taus=(30.0,), band=(60.0, 120.0), window_s=120.0):
    # for each gap g before interaction k >= 2 of a stream:
    #   L_carried = L_pred over the first window_s of interaction k, state carried as trained
    #   L_reset   = the same frames, state set to entrant.birth_state() at the gap (keys 0; GRU hidden reset)
    #   Carry_g(tau) = L_reset - L_carried   (positive: the state carried something that predicts after g)
    # report per gap decade {10 s-1 min, 1-10 min, 10 min-1 h, 1 h-1 day}, at tau in taus and in the band,
    # with a bootstrap CI over interactions; no gradient; never in a rule except EH4's rule 4 within its pair
```

- **Requirements on every entrant:** `birth_state()` and a pure step, so the reset re-pass equals a fresh stream from the gap (TT28). Cost: one evaluation re-pass per gap, ≈ 0.5–1 GPU-hour for the whole field (CCEG2).
- **Why the reset difference:** it isolates what the carried state contributes, and holds the decoder, context and weights fixed.

---

## 9. Shapes, parameters, state, cost

### 9.1 Inputs x^r_t (seat order)

| Part | Size |
|---|---|
| e^r_t and e^{r̄}_t, the harness's per-person embeddings | 2 × 128 |
| e_f (the present frame against the fastest row's outlook; = EG3's i1) | 2 × 65 |
| the prior read P_m(LN(M̄_t k_{t−1})) | 64 |
| 14 row-group summaries of log Ŝ(k_{t−1}) | 14 |
| 14 row-group RMS of the last step's calibrated whole error (cached; context only) | 14 |
| **8 RMS of the last step's z_f per person × channel group (face, head, voice, words)** | 8 |
| κ (with log(δt + 0.01 s)) | 6 |
| u: the harness's `OperatorRows` (v6's 39 slots; v7's if it differs) | 39 |
| role bit | 1 |
| **Total** | **532** |

**Never input:** EE1's list (offline `speech`, `word_onsets`, released VAD, `who`, `floor`, `silence_kind`, `bc_a`, `bc_b`).

### 9.2 Parameters

As EG3 §2.2, with the MLP's first layer at 532 inputs:
- W₀: 116,480;
- second-state prior and b_ρ: 1,948;
- τ increments, b_ν, b_β: 42;
- LN and the MLP 532 → 576 → 512: ≈ 603,500;
- heads of c: ≈ 225,700;
- b_ω: 910;
- P_m: 60,124;
- Π: 6,288;
- L: 4,554;
- A(τ), B(τ): 476;
- T: 1.

**Core total, C and V: ≈ 1.02 M.** The A arm adds ≈ 81,000, giving **≈ 1.10 M**. All are inside 1.0 M ± 10 %. c_ℓ, s₅ and η₁ are not parameters.

### 9.3 State per stream

| Tensor | Shape | Numbers |
|---|---|---|
| M; Z = Λ, V or A | 2 × [2, 7, 65, 128] fp32 | 232,960 |
| k_{t−1} (or c_w's key under (ii)/(iii)) | [2, 128] | 256 |
| heads decided at t − 1 (gains, shares, ω; u, μ in A) | [2, 42] (+[2, 156]) | 84 (+312) |
| retention for the next step | [14] + [128] | 142 |
| cached summaries (whole RMS, z_f RMS) | [2, 14] + [2, 8] | 44 |
| **percentile trackers** (no gradient; CCEG2 H2): z_f² per person × channel group (8); \|M − W₀\| over unheld touched entries per row group (14); 128 log bins each | [22, 128] | 2,816 |
| **Total** | | **≈ 0.236 M numbers ≈ 0.94 MB** |

### 9.4 Cost per frame

The map is as EG3 (≈ 30–34 PK, PK = 116,480 multiply-adds). z_f adds one row-1 slice of err_var at k_{t−1} (≈ 0.03 PK). The trackers add 22 histogram increments. The diagnostic runs at logging steps only. **≈ 5.2–5.7 M multiply-adds per frame**, under 0.1 GFLOP/s at 10 Hz on the Mac.

### 9.5 Training memory and time (estimates from shapes, not measured)

- **Peak** at B = 64, L = 600, checkpoints every 25 steps: C 8.5–10 GB; V 8–9 GB; A 9–11 GB. Long runs (L = 1,200) checkpoint every 10 steps with the K4 phase's second context pass: C ≈ 11–13 GB (CCEG2 H5). All fit one 24-GB GPU.
- **Per epoch** (1.0·10⁸ processed steps): C 1.9–3.4 h; V 1.8–3.2 h; A 2.0–3.6 h. The diagnostic's JVPs on 8 streams every 1,000 steps add < 1 %.

---

## 10. Forward pass (30 lines; every setting; shapes)

```python
# B streams; seats s=0 her, 1 him; rows (o,h,c) 2x7x65, h a learned discount (h=0 fastest); K=128; cfg.second in {cert, spread, vol}
def eh4_step(inp, st, W, cfg):                                        # pure in (inputs, state): checkpoint-safe; live = training
    st = tree_where(inp.reset, W.init_state(), st)                    # birth: M=W0, Z=Z0, kp=0, gh=head biases, trackers empty
    M, Z, kp, gh, zs, tr = st                                         # M,Z [B,2,7,65,K]; kp [B,2,K]; gh heads from t-1 (G1); tr trackers
    u = W.rows(inp.u); Tg = cfg.absence_clock(inp.dt, inp.gap, u)    # OperatorRows -> parameters; Δt the retention sees (own.time)
    H = W.hold(M, u, tr)                                              # hold bit: |M-W0| >= tracker pct (over UNHELD entries), top n_k; C,V only
    Mb, Zb = W.forget(M, Z, Tg, gh, inp.gap, H, cfg, u)               # ρ̃ per setting; floor r_min; keep.decay; keep_vs_floor
    f, fr = (W.rowexp(seat_order(v, inp.need_src)) for v in (inp.feat, inp.feat_raw))   # clipped ±2ℓ / raw [B,2,2,7,65]
    m = W.rowexp(seat_order(inp.pres)) * W.write_factors(u) * W.nogap(inp.gap, inp.gap_prev)   # (0.4,0.2,0.4) draws live in u
    rp = W.recall(Mb, kp)                                             # M̄ k_{t-1}  [B,2,2,7,65]
    ef = (m * (fr - rp))[..., 0, :]                                   # fresh part: raw frame vs fastest row's outlook  [B,2,2,65]
    x = W.build_x(inp, rp, Zb, kp, ef, zs, u)                         # ef feeds c only (keys, read, NEXT heads)
    hd = W.heads(W.mlp(LN(x))); hw = W.write_ctx(inp, rp, Zb, kp, zs, u, hd)   # c_t; c_w (≡ hd under D172)
    k = sparsemax(hd.l / W.T); q = sparsemax((hd.q + W.need(u) @ W.Gn.T) / W.T)
    kb = where(W.keys_from_cw(u), sparsemax(hw.l / W.T), k)          # bootstrap key = next write key
    g = exp(-inp.dt.view(-1, 1, 1, 1, 1) / W.tau().view(1, 1, 2, 7, 1))   # γ per row group
    rn = W.recall(Mb, kb)                                             # M̄ k_t, the bootstrap read
    y, yk = (1 - g) * f + g * rn, (1 - g) * fr + g * rn               # TD target; unclipped twin for kept moments
    d = y - rp                                                        # TD error = fresh part + outlook shift
    s2 = W.err_var(Zb, kp, kp, g, gh, cfg, u)[..., 0, :] / (1 - g[..., 0, :]) ** 2   # ŝ²_f (§2.2), no transition term
    zf2 = (ef * ef / s2.clamp_min(W.omf_min(u))).unsqueeze(-2)        # z_f², broadcast over the 7 rows of (o,c)
    kf = W.keep_flag(zf2, inp.zbar_flag, tr, u)                       # common flag or own z_f² >= tracker pct; level codes
    Hg = W.gain(gh, kp, zf2, kf, m, Zb, H, cfg, u)                    # ς(z_f) replaces learned; keep n-fold; π = td_evidence(...)
    M1, Z1 = W.write(Mb, Zb, Hg, where(kf, yk, y), d, g, kp, kb, kf, gh, cfg, u)   # (1) and (2C | 2V | 2A: ς̃(Z), c_ℓ)
    S = W.spread_at(Z1, k, cfg)                                       # Ŝ(k)
    rk, rq = W.recall(M1, k), W.recall(M1, q)
    r = cat(W.Pi[0](rk), W.Pi[1](S), W.Pi[2](rq), hd.c, -1)           # -> harness W_z, VIB, D
    mu_lin, var_lin = W.L(W.A_tau(rk)), (W.L * W.L)(W.B_tau(S))       # (3)
    tr1 = W.track(tr, zf2.detach(), M1.detach(), H, m)                # trackers: no gradient; reset at birth
    return (r, mu_lin, var_lin), (M1, Z1, kb, W.next_heads(hd, hw, u), W.zsum(d, zf2, m, Zb), tr1)
```

**Notes.**
- **`W.write`** dispatches on `second`: C is `slot_C` with π = `td_evidence`; V is EF6's two slot einsums; A is EG4's `vol_write` with the innovation y − M̄_j, the noise s^A (§7), ς̃ read on Z and the centre c_ℓ. Entry gains are formed lazily inside the einsums, never stored as [B, 2, 2, 7, 65, K].
- **`W.gain` reads only `gh`** (heads from t − 1), the operator's rows, and z_f for ς and keep. At "off", ς ≡ 1, so no per-moment weight reads the written moment (TT21).
- **No Python branch on a per-stream value.** Every row is a tensor; `where` selects. One compiled graph serves every row draw (TT30).
- **The diagnostic of §5** is a separate no-update call (`W.diag_jvp`) at logging steps; it does not change the step.

---

## 11. Training data and objective

### 11.1 Data and streams

- **Data:** Seamless Interaction `official_split = train`, both people of every interaction, per 100-ms window, through the harness's session cache and stream iterator (training/data/). Selection is on `eval_disjoint` dev; tests are on `eval_disjoint` test and the person-disjoint `v3_split` test. "Similar" corpora count only through the same extraction pipeline.
- **Streams (the harness's):**
  - one session per stream, its interactions in a fresh order each epoch;
  - gaps 0 with p = 0.1, else log-uniform on [10 s, 1 day];
  - decimation k ∈ {1, 2, 3} (p = 0.6, 0.25, 0.15), `drop_mode = aggregate`;
  - B = 64, L = 600, state carried and detached across chunks;
  - **1 epoch**, with the pre-registered second-epoch trigger for the final pick only.

### 11.2 Objective (the harness's; nothing new)

$$
\mathcal L=\mathcal L_{\rm pred}(\circ)+\lambda_\bullet\mathcal L_{\rm pred}(\bullet)+\beta\sum_t\sum_{d}\max(\lambda_{\rm fb},\mathrm{KL}_d)-\alpha\sum_t\log\frac{e^{s(\mu_t,\psi^+_t)}}{\sum_{\psi\in\{\psi^+_t\}\cup\mathcal N_t}e^{s(\mu_t,\psi)}}
$$

- **L_pred:** the masked Gaussian likelihood of both people's 69 channels and the words group, at horizons τ log-uniform on (0.1, 60] s, scored on unclipped targets, with mean μ_lin + μ_D and variance σ²_lin + σ²_D from line (3). The fifth horizon (60–120 s) is trained in the C pair (§8.1).
- **The TD write is not a loss.** Lines (1)–(2) regress the map online by bootstrapping. The outer loss scores forecasts against what really followed, and it trains keys, T, discounts, W₀, the second-state prior, gains, ω, retention, ν, A(τ), B(τ), L and Π through time.
- **z_f gets no gradient of its own.** At "off" it acts on nothing differentiable. At learned and dilute levels it enters through ς, so the shared ω and τ₁ receive gradient through it, as through every other use.

### 11.3 Why this objective makes her state carry what brief.md's Principles ask

- **Expectation as state:** the forecast at every horizon is L A(τ) M k, so the state is an outlook. The likelihood is lowest when slots group moments whose discounted futures agree, which pushes keys toward predictive sufficiency (VIB too).
- **Persistence across turns and days:** only M − W₀ and Z − Z₀ carry a pair's history. Later interactions, the band and the carry metric reward what survives a gap, which trains retention, discounts and, in C, certainty.
- **Surprise that means one thing (new in EH4):** the singular-evening level, which the operator chooses, now acts on "was this frame unusual for what was expected", on one scale for every timescale. The comparison across levels then measures what bounding unusual frames does, not what bounding outlook revision does.
- **Others through her own body (Principle 3):** both seats write one map in body coordinates. Mirroring may emerge and is not prevented (D171).
- **Homeostasis, not reward (Principle 6):** the TD has no reward. Its cumulants are both people's features; nothing is maximised; no act is scored. The guard (§6) makes that a property of the code, labelled broader than the switch's "off".
- **One objective (Principle 10):** one likelihood of both futures, one bottleneck, one contrast. No term names a situation; there is no label (Principles 1–2).

---

## 12. Recipe, gate, budget, decision rules, logs

### 12.1 Recipe

EG3 §6.1 kept, with these changes:
- the K4 phase draws strict readings on streams born in the last 20 %, at equal shares over D172, (i), (ii-a), (ii-b) and (iii), with (iii)'s two labelled forms at ½ each; the harness's whole-run bias run measures what the phase costs (shared, EG1's);
- keep codes start after the 15 % curriculum;
- trackers warm after ≥ 10/(1 − p) samples at their percentile;
- long runs checkpoint every 10 steps;
- `torch.compile` once with static shapes, CUDA graphs per checkpoint segment, recompiles logged, eager fallback.

### 12.2 Gate (one-epoch subsample, 1 seed; ≈ 23 runs at 0.11–0.19 h, ×1.3 for A and `nstep`)

- **Runs:**
  - EH4-C and EH4-V at two learning rates each;
  - N1-C and N1-V; N2-C (`discounts = fixed`); N3-C and N3-V; N4 (`bootstrap = zero`);
  - `nstep = ring`; EH4-A; A(τ) as a softmax mixture; `var_read = diag`; `td_clock = step`; `write_form = delta` (V); `target_detach = on`; `write_after_gap = on`; `target_net = ema`;
  - the K4 gate;
  - **new:** `zf_ref = row`, `stat = whole`, `boot_noise = pi`; a band-off EH4-C (shows what training the fifth horizon does to 2–30 s).
- **Stable and competitive:** no NaN; the hull check; dev L_pred at 0.5–3 s within the GRU's seed spread.
- **Alive:**
  - more than 8 slots in use; median key support ≤ 3; key entropy not falling over the last 20 %;
  - discounts spread (max/min τ > 100, none within 10 % of another);
  - coverage 55–80 % per row group and horizon;
  - **calibration of z_f:** mean z_f² per person × channel group within [0.5, 2] at "off" in all three settings; η₁ and τ₁ logged;
  - in A: mean (ς̃Z)² − c_ℓ per row group within [−0.5, 1] at every level (§7), and median |μ| > 10⁻³, or A is reported as VOL-off on the failing row groups.

### 12.3 Budget (one 24-GB GPU; 1 epoch; estimates, not measured)

| Phase | What | GPU-hours |
|---|---|---|
| 0 | unit tests TT1–TT40 (code, not experiments) | 0.3–0.4 |
| 1 | gate (§12.2) | 2.7–4.6 |
| 2 | full, 1 seed: **EH4-C** (band) 2.0–3.5; **EH4-V** (no band) 1.85–3.2; **N1-C** (band) 2.1–3.6; N1-V (no band; shared with EG1's GDN-γ slot run when EG1 runs it, else 1.45–2.4); N2-C 1.9–3.4; N3-C 1.6–2.9; N4 1.3–2.3; N3-V at the gate only | 12.2–21.3 |
| 3 | K4 phase inside the runs | 1.0–2.0 |
| 4 | seeds (2 more): EH4-C and N1-C only | 8.2–14.2 |
| 5 | paired long runs at L = 1,200 (half epoch), EH4-C and N1-C, checkpoints every 10 | 2.5–4.4 |
| 6 | evaluation: every level and keep code; each K4 reading; the band; the harness's carry metric; the key-route diagnostic at every level | 1.8–3.0 |
| **Total** | | **≈ 29–50, central ≈ 39 (about 1.6 days)** |
| **Hosted minimum inside EG1/EH1** | the C pair with the band: gate share, EH4-C and N1-C full, 1 seed | **≈ 4.5–8** |
| Triggers (shared reserve) | V pair on the band (+≈ 0.2 and N1-V unshared, 1.5–2.5); EH4-V seeds (3.7–6.6); `nstep = ring` full (2.3–4.2); EH4-A full (2.0–3.6) | +0–17 |

Against EG3's 33–58 (central 44): ≈ −5 central. The V pair's band and seeds move to triggers, and N3-V moves to the gate. The new gate arms, the diagnostic, denser checkpoints in long runs and more tests add ≈ +1.5.

### 12.4 Decision rules (fixed before training)

**A cell's sign counts only if it is significant** (CCEG2 H6): the difference at that cell exceeds both twice the seed SD and the bootstrap half-width (interactions resampled).

**The cell list is pre-registered:** 5 innovation levels × (keep unset + 9 keep codes) × 2 criteria × 2 decays (where keep is set), plus hold on/off in C and V. "Level-dependent" means at least one significant cell of each sign.

1. **EH4-C counts only if it beats N1-C** on L_pred at 2–30 s on interactions k ≥ 2, by the margin above, pooled. It is scored at every level and keep code side by side. If a significant opposite sign appears in any cell, it is reported as level-dependent, with the cells named. No winning setting is picked at one level. EH4-V against N1-V likewise.
2. **C against V at equal state:** C replaces V as the main form only if rule 1's pooled margin holds and no cell is significantly opposite. Otherwise both stay, labelled.
3. **Within the main arm**, each under rule 1:
   - learned discounts must beat N2-C; the certainty line must beat N3-C; bootstrapping must beat N4;
   - B(τ) replaces `diag` if coverage per horizon is nearer nominal at equal L_pred;
   - `td_clock = fresh` against `step`; `boot_noise = pi` against `off`;
   - `nstep` replaces `td` only if it wins with no significantly opposite cell.
   - **z_f against `zf_ref = row` and `stat = whole`** is reported, never chosen by L_pred alone. The statistic is kept on calibration (the gate's z_f condition) and on the level columns being distinct operations.
4. **Reach:** within the C pair, EH4-C beats N1-C in the 60–120-s band, or in the harness's Carry at its longest horizon, by rule 1's margin. Otherwise reach is reported as not shown.
5. **Across families:** the representable slice (`k4_write` = 1, `self_write` = 1, keep unset, D172), with every level beside it. Strict K4 readings and keep codes are compared within family only.
6. **Logs decide nothing.**

### 12.5 Logs (every 1,000 steps; per run and level)

- τ_h and η₁; the shares of each discount in A(τ) and B(τ).
- Mean z_f² per person × channel group; mean ε̃² per row group (the old statistic, beside it); in C, mean ε̃² − 1 (tempering).
- The fresh part against the outlook shift in δ per row group (now a gate log, CCEG1).
- **The key-route diagnostic** (§5): R_key share, R_rate, P_key, P_cert per row group and level.
- The rate response to z_f beyond its 99th percentile at "off" (CCEG3 H1).
- V's 99.9th percentile per row group; key entropy, support, dead slots; the hull check.
- Keep, dilute and held shares per level and code; the share held without a keep trigger; tracker warm-up shares.
- In A: the sign distribution of μ, A − A₀, and mean (ς̃Z)² − c_ℓ per row group and level.

---

## 13. Unit tests (code tests, not experiments), in EG1's TT namespace

TT1–TT16 are EF6's T1–T16 as EG1 imports them (hull, V ≥ 0, discounted average, SR fixed point, variance fixed point, continuous-time γ, N1-V, N4, gap, finiteness, purity, seat swap, K4, override and renormalisation, ordered τ, Jacobian ≥ 0 with row sums ≤ 1).

| # | Test | Was (EG3) | Pins |
|---|---|---|---|
| TT17 | `err_var` per setting against closed forms in fp64 (V: (1 − γ²)V* at the exact mean; C: brute Var(δ) under N(M̄, diag Σ̄) + (1 − γ²)ω; A: s = (1/π)/(1 − κ)) | T17 | calibration |
| TT18 | B ≥ 0; at initialisation BŜ ≤ AᵀCA at ≥ 95 % of grid horizons (i.i.d. kernel model); `diag` reproduces (LA)²Ŝ | T19 | CCEG1 EG3-m2 |
| TT19 | N1-C (`target = lived`, `rows = bins`, `cert`, slot) = EF1-C/slot bit for bit | T21 | nesting |
| TT20 | `td_evidence`: the rate test (Λ − Λ₀ grows by 1/ω per τ_h, `fresh`, `boot_noise = off`); `pi` below it while v > 0 and equal as v → 0; `step` overcounts by 1/(1 − γ) | T30 | CCEG1 EG1-m2, EG3-m1 |
| TT21 | V6 at "off": every per-moment weight has zero derivative in f_t and the bootstrap read; at other levels only ς (through z_f) and, in A, ς̃ | T18 | G1 |
| TT22 | C: hull with the TD target at every keep level and with hold; Λ ≥ Λ̄; the ceiling at r_min > 0 | T20 | |
| TT23 | A: `vol_line = off` gives A ≡ A₀; δ₂ = κ(Z² − 1), w₂ = κ at the Riccati fixed point (EG4's, imported) | T22 | join |
| TT24 | the guard: consumers list; zero gradient from any probe loss; import lint; no external-key method (EG1's T46 specialised) | T23 | §6 |
| TT25 | keep codes as tracker percentiles {99th, 99.9th, 99.99th} (higher rarer); a moment beyond the level writes its unclipped target at the keep gain at every ℓ; `keep.decay` and `keep_vs_floor` both values | T24 | G3, G4 |
| TT26 | `keep_second` (V once / n-fold; A lower / unchanged) | T25 | |
| TT27 | K4 row compliance per reading on phase-born streams; (iii) both forms; D172 c_w ≡ c bitwise | T26 | |
| TT28 | band hook (fifth horizon only with a 120-s future); `carry_metric`'s reset re-pass equals a fresh stream from the gap | T27 | §8 |
| TT29 | `nstep`: reverse recurrence = direct sum; n = 1 is TD(0); Γ_n = 0 gives Monte-Carlo | T28 | |
| TT30 | compiled = eager bit for bit on a 25-step segment with a gap, a reset and every row draw | T29 | |
| **TT31** | **z_f on switching keys** (§2.5): mean z_f² per discount equals its closed form (≈ 1 + pΔμ²) on a two-state Markov key with state-dependent mean, with and without jitter; the old statistic and `zf_ref = row` reported beside it; with i.i.d. features and W₀ off the fixed point, mean z_f² = 1; A's E[Z²] per discount reported | new | CCEG1 EG3-S1 |
| **TT32** | key-route diagnostic: zero under `key_detach`; JVPs equal finite differences | new | CCEG3 EG3-S1 |
| **TT33** | the bracket's mean is 0 at every level; c_ℓ quadrature tolerance; finite ∂c/∂ν | new | CCEG1 EG3-m3 |
| **TT34** | trackers: 128 log bins over [10⁻⁴, 10⁴]; reset at birth; inactive until warm; checkpoint-safe; live = training bit for bit; hold's tracker counts unheld entries only | new | CCEG2 H2; CCEG3 EG1-m1 |
| **TT35** | hold as its own bit: drawn only with keep on; supported in C and V; in A it raises at construction and the bit maps to 0 | new | CCEG3 H3 |
| **TT36** | `OperatorRows` round trip for every code EH4 reads (including the four floor levels and the (0.4, 0.2, 0.4) write draws) | new | CCEG2 H3 |
| **TT37** | the permanence floor: retention ≥ r_min at each level; "none" leaves retention free; `keep_vs_floor` both values on held entries | new | CCEG3 H2 |
| **TT38** | z_f is row-local in (o, c): perturbing his frame changes no ς on her rows, and the reverse | new | §2.4 |
| **TT39** | ŝ²_f equals err_var₁(k, k)/(1 − γ₁)² per setting in fp64; at a one-hot constant key with i.i.d. features at the exact mean, mean z_f² = 1 | new | §2.2 |
| **TT40** | ς at "off" ≡ 1 whatever z_f; the operator's level replaces the learned weight, never multiplies it | new | singular-evening row |

---

## 14. Comparison with existing operations

| Operation | What it shares | What EH4 adds or does differently |
|---|---|---|
| **Softmax attention** | a content-selected read; values can be futures | A fixed-size state of expectations of the discounted future at seven learned timescales, revised by its own later expectations. Attention keeps items, holds no expectation about an item's future, and holds nothing beyond its window |
| **S4, Mamba, LRU** | exponential kernels exact in elapsed time; learned timescales | An SSM with timescale τ holds the discounted **past**. EH4 holds the discounted **future**, content-addressed and learned by bootstrapping, which an SSM cannot compute causally |
| **Linear attention, DeltaNet, Gated DeltaNet, fast weights, TTT, Longhorn** | a key–value fast weight written against its own recall | Their target is an input value. Here the target contains the memory's own read at the next key, so the memory solves a Bellman equation online. In C the write is a proximal step in a carried certainty metric |
| **LSTM, GRU** | gates that read the state | O(C) numbers and no binding; here P × K bindings of context to discounted futures, each with a second state |
| **NTM, DNC, memory networks** | content addressing over slots | DNC's link matrix walks one step at a time; EH4 holds the discounted sum over all later steps |
| **TD(λ), SR, successor features** | the Bellman equation; features as cumulants | The map is a per-pair fast weight written in the forward pass, its learner trained end to end by a likelihood; two people in her body's coordinates; no reward, no value |
| **Kalman TD, KTD-SR** (Geist and Pietquin 2010; Geerts et al. 2019) | the innovation variance hᵀΣh with h = φ_t − γφ_{t+1} | Kept for err_var and the calibration log. EH4 also separates the **frame innovation** from the regressor's transition part for its surprise, and tempers its evidence by φ^TD (correlated pseudo-observations), which KTD does not need |
| **GVF surprise, "unexpected demon error"** (White et al. 2014; White 2015, as summarised by Ady 2017) | a normalised TD error as a surprise signal for many predictions | That measure normalises the **whole** TD error by its running scale: EG3's old statistic, which on slow predictions reads outlook shift and key motion (§2.3). z_f reads the frame against the one-step forecast, on one scale for every prediction |
| **HGF, volatile Kalman filter** (Mathys et al. 2011; Piray and Daw 2020) | volatility sets the learning rate | EH4-A applies the κ²-weighted signed step to a keyed TD fast weight, with a bracket centred at every level |
| **Changepoint detection** (Adams and MacKay 2007, from memory) | a frame-level surprise under a predictive distribution | EH4 has no run-length state. Its frame surprise only bounds or keeps a write; changes of context propagate as outlook shifts, not as resets |
| **Horde, nexting** (Sutton et al. 2011; Modayil, White and Sutton 2014) | many online TD predictions at several timescales | The nearest prior operation. EH4 makes it a trained fast-weight state with learned sparse keys and discounts, calibrated surprise, a second state and two seats |
| **Multi-timescale discounting** (Fedus et al. 2019; Tano, Dayan and Pouget 2020) | a bank of discounts combined to other horizons | A(τ) and a non-negative B(τ) starting at a lower envelope are learned per horizon |

**What EH4 cannot do:** exact box windows; Monte-Carlo unbiasedness under aliasing (`nstep` narrows it); exact recall of one moment; overlay of two versions of one association (that is EH3's join).

---

## 15. Ingredients (cited to the X-files) and what was left out

| Ingredient | X-file (reports) | Where |
|---|---|---|
| Multi-horizon prediction of both people, bootstrapped | X1 T1 (R22–R24) | lines (1), (3) |
| Occupancy forecast (SR) | X1 R5 (R25) | M |
| Log-spaced bank of timescales | X1 S5; X2 I4 | τ_h |
| Values filled by what followed | X1 S8 | N1, `nstep` |
| Matrix fast-weight state | X3 A3; X1 U1 | M, Z |
| Write by innovation | X3 B1 (R123–R125) | δ |
| Evidence-counted conjugate write per association | X3 B2 (R77, R78, R85) | (2C), `td_evidence` |
| Memory carrying its own uncertainty | X1 U10 | Λ, V, A |
| Learned forgetting hazards; drift volatility | X3 B5 | ρ; A |
| Low-dimensional modulation of learning rates | X1 R4 | μ, u |
| Elapsed-time step; a gap is one step | X3 B7 | γ, ρ |
| Presence as missing data | X3 B8 | m; no write across gaps |
| **Bounded-influence weight on the innovation**, now on the frame innovation and with a consistency constant | X3 B11 (R88, R89) | ς(z_f); ς̃, c_ℓ |
| Births at zero weight | X3 B13 | reset to priors |
| One law for both people | X3 A8; X2 I2; X1 S2 | one map, seat order |
| Population prior plus per-pair fast part | X2 I5; X3 D4 | W₀, Z₀; `partner_maps` |
| Act residual as input | X2 I28 | e_f in x |
| Need keys a read, never shifts a mean | X3 D6; X2 I23 | G_need in q only |
| Multi-horizon likelihood; contrast; predictive sufficiency | X3 D1–D3; X2 I31, I32 | the harness loss |

**Outside the X-files:** Huber's Proposal 2 consistency constant (Huber 1964; Huber and Ronchetti 2009, from memory, as CCEG1 cites it); the Gauss–Hermite rule (standard); GVF surprise as summarised secondarily (Ady 2017 poster, citing White et al. 2014).

**Left out, deliberately:**
- a value, a reward, a weight vector over M, and any act scoring (Principle 6; §6);
- the full KTD write along k_{t−1} − γk_t (signed addresses break the hull);
- V and Λ together (four assignments);
- a per-frame noise head for z_f (no calibration pressure would reach it; §2.2);
- a log1p bracket in A (a bound on one moment at "off");
- z_f in A's bracket (it would make A a frame-surprise rate; §7);
- masking the frame from the key head (it does not close the key route; §5);
- TD(λ) traces, a target network, state-dependent discounts and a store in the default (arms or joins, as in EG3);
- a provenance mask for hold (a fourth assignment).

---

## 16. Configurations the operator chooses (nothing decided)

"Trained" means sampled per stream and given in u through `OperatorRows`, so one set of weights serves every value. Equal shares apply wherever a row's levels are all trained settings with no default.

### 16.1 Rows

| Row | What it sets in EH4 | Training |
|---|---|---|
| `self_write` s^∘ | write factor on her rows, in m | {0, ½, 1} at **(0.4, 0.2, 0.4)**; ½ an interpolation |
| `k4_write[group]` s^• | whether his features write his rows; at 0 his rows keep their retained content and nothing bootstraps into them (row-local) | **(0.4, 0.2, 0.4)** per group |
| K4 readings, `k4_scope`, (iii) form | §16.4 | the K4 phase, streams born in it |
| K4's word clause | both recorded readings (w-L, w-V) are met at `k4_write[words]` = 1, because nothing here credits an act (§6). Factor 0, `k4_words_input = off` and `w_other_words = 0` are the **broader third reading, labelled broader** | the K4 phase |
| ϑ_N (`need_acts_stored`) | **no effect:** there is no generator of her own acts; on Seamless, realised = need-free | n/a |
| `need_query` | need enters q only, never a key, write, target, discount or weight | zero, frozen |
| `innovation_bound` (dilute side) | off: ς ≡ 1 (and ς̃ ≡ 1, c = 1 in A). Learned: Student-t on z_f (ς̃ on Z, c_ℓ by quadrature). Dilute at ℓ ∈ {8, 4, 2}: Huber cap on z_f, data clip ±2ℓ on f, ω^f_min = ℓ⁻²; in A the same ℓ on Z with c_ℓ. **The operator's value replaces the learned one** | off, learned, 8, 4, 2 at 0.2 each |
| `keep_singular` (keep side) | one keep code: unset ½, else level {low, mid, high} = tracker {99th, 99.9th, 99.99th} (higher rarer) × budget n ∈ {10, 30, 100}, n_k ∈ {1, 4, 16}; a moment beyond the level writes its unclipped target at the keep gain (C: ς = n; V, A: 1 − (1 − H)^n), every other moment takes the drawn dilute level | the harness's keep code |
| `keep_criterion` | **common:** the harness's decoder statistic z̄² (identical for every entrant). **own:** z_f² per person × channel group. Label: z_f makes "singular" a property of the frame, not of a change of context | ½ / ½ |
| `keep_second` | V: `once` / `n-fold`; A: `lower` / `unchanged`; C: n/a (the keep is the n-fold count) | ½ / ½ |
| `keep.decay` | exempt: held entries do not fade; ages: they fade at the learned rate | ½ / ½ |
| **hold** (its own bit) | held entries ℍ take no writes: \|M − W₀\| beyond the tracker's percentile **over unheld entries**, top n_k per row. Label: "broader than singular: a fixed tail share". **C and V: supported. A: not implemented** (raises; the bit maps to 0) | ½ when keep is set |
| `keep_vs_drain` | whether `partner_drain` reaches held entries | live only |
| **`permanence_floor`** (one row) | r_min on ρ (C: also the certainty ceiling Λ ≤ Λ₀ + 2n(1 − γ_min)/(ω_min(1 − e^{−r_minΔt}))); A: A ≥ log(2S₀ r_min). **Levels {none, 1/week, 1/day, 1/hour}** at equal shares; 1/week is close to "none" inside training gaps (≤ 1 day), labelled so. No level chosen; the slice value is the harness's | ¼ each |
| **`keep_vs_floor`** | whether a held entry escapes the floor | ½ / ½; **no default** |
| the prior pull on means (placement only) | built in: relaxation toward W₀, Λ₀, V₀, A₀ at learned rates, so "off" is not represented. It and the floor act on the same rate from opposite ends: pull off forces permanence, the floor forbids it. Not a switch decided here; no row drawn | — |
| `absence_clock` (`own.time`) | which Δt retention (and Ā's relaxation) sees on gap steps. γ is not reached: no TD write crosses a gap | the harness's |
| `partner_drain` (`mourn.drains`), `partner_maps` | extra decay toward (W₀, Z₀) on gap steps of the object `partner_maps` names. **One map:** the lived part of the other-person rows, which also holds what his seat wrote there about her (said, not hidden). **Per partner:** his alone. Scope in C: whether Λ is drained too ("yes" is the record's neutral scope; "no" narrower); in A: `drain_changeability`, labelled the same way. Bootstrapping is row-local, so a drain never travels into her rows | **not drawn** |
| `map_rebuild` | rewrite (M, Z) under new weights by replaying the stored live feature stream | n/a |
| `seek.forecast` / L27 | handle row: "R1-effect in EH4: w · M at her counterfactual key; sits at `seek.forecast` / L27; not proposed, not wired." The guard (§6) is **broader than off**, labelled, and decides nothing | — |
| Switches with no place in EH4 | `hostile.binds`, `bond.any`, `detach`, `letgo.*`, `protest.valued`, L25, `ache.ages`, `omission.stings`, `attn.feeds`, `disclose.valued`, K4b beyond conditioning, K9/Q36, `send_snippets`, habit exponents, guests' templates, `cause_birth` (EH3's) | listed so that nobody assumes they are wired |

**u:** the harness's `OperatorRows` (v6's 39 slots). EH4 adds no slot. Its code map is tested by TT36. EG1's hosted td slot `keep_statistic` (whole/present) has no use in EH4: the keep criterion bit carries common/own, and EH6 may free that slot.

### 16.2 Erasing or overlaying

Erase only: every revision is in place. In C a well-confirmed outlook is erased slowly; in A a changeable one fast. Bootstrapping widens what an in-place revision reaches. Under hold, held entries keep old content, which is protection, not two versions of one association. **Overlay is not representable here.** Its route is EH3's join (causes of discounted futures).

### 16.3 G5: what a moment's size does to its persistence (every cell has the key and rate routes; CCEG3 EG3-S1, H1)

| Setting | off | learned | dilute at ℓ | keep (n) | keep with hold |
|---|---|---|---|---|---|
| **C** | **At the write:** one confirmation whatever its size (π reads no target). **Not neutral overall:** (key) k_t reads the frame, so a larger frame can be filed under, and bootstrap from, other slots, whose retention and certainty set how long it lasts; (rate) the next retention and gains read the frame through c_t. Both learned; P_key, P_cert and R_rate shown beside the switch | the Student-t weight on z_f counts an unusual frame less in mean and certainty, so it is revised sooner; key and rate routes as off | capped at ℓ on z_f; certainty weight ≤ 1 beyond ℓ; outlook shifts uncapped | n confirmations of the unclipped frame: n times harder to revise; at every timescale at once (z_f is row-free) | held entries take no writes; decay per `keep.decay`, `keep_vs_floor` |
| **V** | ρ size-free; it widens V in its slot by about δ², so later moments there are judged against a wider spread (z_f's scale reads V̄ on the fastest row only, so the slow rows' widening does not change the singular test); key and rate routes as C | as C | as C | `once` or `n-fold` on V | as C |
| **A** | it moves its association's changeability in a **learned direction** (signed μ) through the squared bracket centred at 1; key and rate routes as C | ς̃ Student-t on Z with c_ℓ, so ordinary associations are unbiased and unusual ones move A less | (ς̃Z)² ≤ ℓ² with c_ℓ: a singular moment's content can last differently at a dilute level than at off, and ordinary associations are no longer shifted by level | −log n or 0 on A (`keep_second`) | not implemented |
| **All** | its effect **travels backward**: contexts that lead into its slot bootstrap from the changed row on later visits | | | | |

None of these decides the switch; each is the operation's law, chosen by the comparison. The diagnostic numbers sit beside it at every level.

### 16.4 K4 readings in a TD map

c_w is computed with his covered groups masked, for every stream in the phase, and selected per stream with `where`.

| Reading | What must not read his covered groups | Label |
|---|---|---|
| D172 | nothing | base |
| **(i)** | his covered rows: m = 0, so z_f there is 0 and flags nothing. Per-moment weights (gains, seat shares, ω; u, μ in A) come from c_{w,t−1}. **Keys and retention come from c** (indices and rates) | strict |
| (i), rates masked | as (i), with retention from c_w | **broader, labelled** |
| **(ii-a)/(ii-b)** | as (i), and both keys of a write (ê_{t−1} and the bootstrap key k_t) from c_w | strict |
| **(iii), her targets kept** | every write quantity from c_w, retention included; her rows' targets still enter | **narrower than (iii) in its target half** |
| **(iii), her targets excluded** | as above, and her rows take no writes | **faithful on recorded data**, at the cost of his rows' conditioning on her context and her rows' learning in that stream |

Neither (iii) form is chosen; both are drawn ½ / ½ inside (iii)'s share. A reading whose TT27 fails is reported as not implemented, never as a reading.

**There is no new fixed text for Claude, and no operator switch is decided.**

---

## 17. What of the state could reach Claude (named; nothing decided)

- M_t q^∘_t: her expected future of both people at seven learned timescales, in her body's coordinates.
- Ŝ(k^∘_t): in C how confirmed that outlook is, in V how variable, in A how changeable.
- The outlook shift γ(M̄k_t − M̄k_{t−1}), and now separately **z_f**: how unusual the present frame was against what was expected. The two are different quantities: a change in what she expects versus a surprise in what happened.
- k^∘_t: which slots are active, and their entropy.

They drive nothing inside the operation, and the guard keeps it so. Whether any is offered to the coupling, and how, is the operator's (`send_snippets`, K9, Q36; K4 untouched). **No numbers or words are proposed for Claude's prompt.**

---

## 18. Ablation predictions (Principle 5; written before training)

| Removed or changed | Predicted change |
|---|---|
| `stat = whole` (EG3's statistic) at test | on rows ≥ 6 s, dilute levels cap outlook-shift writes; 2–30-s L_pred at ℓ = 2 worse than with z_f; keep picks frames after context changes; level columns differ more on slow rows than fast |
| `zf_ref = row` | on rows ≥ 25 s, keep and dilute fire more often in minority contexts; mean z² per row group rises with τ_h (1.1–1.8 in §2.3's algebra) |
| N1-C (`target = lived`) | at 2–30 s about equal where keys alias; EH4-C better in a session's first minutes and after a context's successor changed; N1-C worse in the band and in Carry beyond a minute |
| `td_clock = step` | slow-row certainty saturates within seconds; outlooks freeze; band and Carry worse |
| `boot_noise = pi` | early-session gains on slow rows smaller; little change after the first minutes |
| B at the i.i.d. value instead of s₅ | coverage above nominal at some horizons that the decoder cannot correct; NLL slightly worse at equal mean |
| c_ℓ → 1 in A | A lower on every association at learned and ℓ = 2; level columns differ on ordinary associations |
| N3-C (`cert_line = off`) | confirmed outlooks rewritten by single aliased successors; 2–30-s L_pred worse on k ≥ 4 |
| N4 (`bootstrap = zero`) | near a next-frame map; long-horizon Carry lost |
| `key_detach` (test-only, for the diagnostic) | R_key = 0; L_pred unaffected (it detaches the diagnostic, not training) |
| H1 path (the decoder's read of the map) removed | EH4's advantage over the GRU shrinks; A(τ), B(τ) drift from their starts |

---

## 19. Joins and special cases (each at most three equations)

- **EH4 ⊂ EG1's code base** as `target = td`, `rows = discounts`, `second ∈ {cert, spread, vol}`, with `td_evidence` and `err_var` as the hosted forms (§3). These are settings, not one operation.
- **Nestings:** with `target = lived` and `rows = bins`, EH4-C is EF1-C/slot (TT19) and EH4-V is EE1-S/slot at τ = 0 (TT7); with `vol_line = off`, EH4-A is a TD slot write (TT23); with `bootstrap = zero`, a next-frame map (N4).
- **With EH3 (causes of discounted futures):** EH3 may take z_f as its surprise (the brief names "the calibrated surprise of EH4"). Under one cause per moment, z_f's reference is the fastest row's read at the moment's cause posterior in place of k_{t−1}. Three lines, written in EH3, not here.
- **SR-Dyna with EG1's store:** replayed records write the TD target from stored logits. Second wave, as EG3 §12.
- **Refused (more than three assignments):** V with Λ; A with Λ; traces with any second state; a target copy inside equal state.

---

## 20. Every EG critic objection against EG3, and its repair

| # | Critic | Objection | Repair | Where |
|---|---|---|---|---|
| 1 | CCEG1 EG3-S1 | on slow rows the TD error is mostly outlook shift, so the calibrated statistic measures key motion; T17 used a constant key | z_f: the present frame against the fastest row's outlook at k_{t−1}, on the frame scale ŝ²_f = err_var₁(k, k)/(1 − γ₁)², the same on all rows of (o, c). Shown calibrated where the per-row fresh form is biased (§2.3). TT31 on switching keys, with and without jitter; the shift share a gate log | §2; where-list; TT31, TT39; §12.2, §12.5 |
| 2 | CCEG1 EG3-S1 (ii), keep | at keep, the percentile picks key jitter | own keep statistic = z_f; "whole" withdrawn as a criterion and kept as a gate arm and a log | §1; §16.1 |
| 3 | CCEG1 EG3-m1; EG1-m2; CCEG2 S1 | EG1's hosted td-C and EG3-C differ (evidence, surprise); EG1's TT20 would fail; tests collide | one `td_evidence` and one `err_var`, written as functions; EG3's forms govern; EG1's γ²v in π a gate arm; the rate test; tests renumbered into TT | §3; §13 |
| 4 | CCEG1 EG1-m4; CCEG2 S1 | vol × td refused by EG1 | EH4-A supported behind the interface, three lines, TT23 and TT33 | §3; §7 |
| 5 | CCEG1 EG3-m2 | B(τ) a function of τ only; the decoder can only add | B initialised at the lower envelope s₅ = 0.060 (5th percentile of s over the grid); TT18 amended; coverage at the gate | §4 |
| 6 | CCEG1 EG3-m3; EG4-S1 | the A arm's bracket is centred only at "off" | [(ς̃Z)² − c_ℓ], c_ℓ exact per level (closed form, Gauss–Hermite at learned); squared form at every level; TT33; gate condition per level | line (2A); §7 |
| 7 | CCEG1 EG6-m3 | A(120 s) is an extrapolation unless trained | band trained in the C pair; V pair's untrained band labelled as extrapolation | §8.1 |
| 8 | CCEG2 H7, minor 1 | band in both pairs: N1-C cannot share C/slot; under-booked | band in the C pair by default, V pair by trigger; N1-C with the band booked | §8.1; §12.3 |
| 9 | CCEG2 minor 2 | the averager is a full run with seeds | EH4-V seeds by trigger; N3-V at the gate | §12.3 |
| 10 | CCEG2 minor 3 | `nstep` brings F3 back | when the arm runs, c is stored in the ring and keys and weight heads are recomputed at closing (CCEG2 H1's default) | §12.2 (arm); EG3 §5.7 kept |
| 11 | CCEG2 H2 | running percentiles unspecified as state | the harness's tracker class as state, reset at birth, warm-up, parity; TT34 | §9.3; TT34 |
| 12 | CCEG2 H3 | u ℝ³² of its own | `OperatorRows` imported; no new slot; TT36 | §9.1; §16.1 |
| 13 | CCEG2 H5 | long runs with the K4 phase near the memory limit | checkpoint every 10 steps in long runs | §9.5; §12.1 |
| 14 | CCEG2 H6 | every-level sign rules with three seeds almost always say "level-dependent" | only significant flips count, over a pre-registered cell list | §12.4 |
| 15 | CCEG2 EG6 S1 (carry) | two carry definitions | the reset difference specified as the harness's `carry_metric`; EH4 no longer owns it | §8.2; TT28 |
| 16 | CCEG3 EG3-S1 | key route absent from G5; "C neutral at the write" misstated | key and rate routes in every G5 cell; invariance diagnostic (R_dir, R_key, R_rate, P_key, P_cert) at every level; TT32 | §5; §16.3 |
| 17 | CCEG3 H1 | rate heads read the present innovation at "off" | stated in every G5 cell; rate response to z_f beyond the 99th percentile logged at "off"; masking not required | §5; §12.5; §16.3 |
| 18 | CCEG3 m1 | guard broader than off | labelled "encodes no act path; broader than off; not the record's direct-effect form; a guard, not a decision" | §6; §16.1 |
| 19 | CCEG3 m2 | shares (0.25, 0.25, 0.5) | (0.4, 0.2, 0.4) | §16.1 |
| 20 | CCEG3 m3 = H3 | hold tied to `exempt` | hold its own bit (EG1's layout); C and V supported, A not implemented; TT35 | §16.1 |
| 21 | CCEG3 EG1-m1 (hold.py imported) | hold's tracker ratchets over held entries | tracker over unheld entries; "fixed tail share" label; share held without a keep trigger logged | §16.1; TT34 |
| 22 | CCEG3 S2 = H2 | floor levels lean toward none | {none, 1/week, 1/day, 1/hour} at equal shares, none chosen; `keep_vs_floor` drawn; prior-pull fact beside it | §16.1; TT37 |
| 23 | CCEG3 (EG6 m2, shared) | the prior pull and the floor | placement row: pull built in, same rate, opposite ends; nothing drawn or decided | §16.1 |
| 24 | CCEG3 count; CCEG1 count; CCEG2 count | length against the parent | stated first: displayed lines equal to EG3, (2A) +1 token on CCEG1's footing; where-list +2 | top |

---

## 21. What remains open (own objections, each with a repair or stated limit)

1. **z_f's reference is the fastest row, whose τ₁ is learned.** If τ₁ drifts up, M̄₁k_{t−1} becomes a smoother forecast and η₁ ignores more autocorrelation. *Repair:* τ₁ and η₁ logged; z_f's calibration is a gate condition per channel group. If it fails, the operation is reported with the statistic uncalibrated on that group, and `zf_ref = row` is the comparison.
2. **A's per-entry Z carries successor dispersion on slow rows** (§7). *Limit, stated:* only a learned ω absorbs it. The gate reports row groups where A reads dispersion as "changeability not shown".
3. **The key and rate routes are shown, not closed.** *Repair:* none required (CCEG3). The diagnostic is beside the switch at every level.
4. **C's certainty is a tempered count**, as in EG3. *Repair:* the logged ε̃² − 1 measures the overcount; `td_clock = step` is the opposite arm.
5. **EH1 hosts `td_evidence` and `err_var`.** If EH1's names differ, the mapping is one table. No line depends on it.
6. **The band oversamples openings and middles.** *Limit:* band numbers are compared between entrants on the same frames only.

---

## 22. Sources

- **Read in the original for the parent, relied on as EF6 and EG3 report them:** Sutton 1988; Dayan 1993; Barreto et al. 2017 (arXiv 1606.05312); Janner, Mordatch and Levine 2020 (arXiv 2010.14496); Fedus et al. 2019 (arXiv 1902.06865); Geerts, Stachenfeld and Burgess 2019 (arXiv 1910.02532); Modayil, White and Sutton 2014 (arXiv 1112.1133).
- **Mathys et al. 2011** eqs. 27–34, as EG4 read them in the PMC text and CCEG1 re-derived them.
- **Found this round (search results only; not read in full):**
  - A. White, PhD thesis, University of Alberta, 2015 (sites.ualberta.ca/~amw8/phd.pdf), on GVFs;
  - the "unexpected demon error" surprise measure of White et al. 2014 (AAAI workshops), known here only through a secondary summary (Ady, WiML 2017 poster, ualberta.ca/~pilarski/docs/posters/Ady_WiML_2017.pdf) as a moving average of the TD error over its variance. The comparison in §14 rests on that summary and is labelled so.
- **Cited from memory, not re-read:** Geist and Pietquin 2010 (KTD); Huber 1964 and Huber and Ronchetti 2009 (Proposal 2's consistency constant); Adams and MacKay 2007 (Bayesian online changepoint detection); Piray and Daw 2020; Tano, Dayan and Pouget 2020; Sutton et al. 2011 (Horde).
- **Private checks** (/tmp/claude-0/EH4/): len_eg3.py, len_ccg.txt, zf.py, benv.py, cl.py. Algebra and counts only, not evidence.

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
