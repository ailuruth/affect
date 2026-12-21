# EH3: causes of discounted futures

**Count first.** Three equations: three display lines, and one recurrence. Line (1) is a function: the posterior over causes for one moment, evaluated once. Line (2) assigns η = (Λ, H) by one rule on a stacked state. Line (3) is the read.
- **Counting convention:** CCEB1's, as kept by CCEF1 and CCEG1. A recurrence, or a selection that changes state, is an equation. A stated MLP, a cumulative sum and a ring buffer are primitives. One rule on a stacked state counts once (CCEF1's ruling on η = (Λ, H), restated by CCEG1). Closed forms that are not stored belong to the where-list, and a per-setting table of them counts as part of its line.
- **Tokens:** CCEG1's common footing, its own script (/tmp/claude-0/CCEG1/len.py, copied unchanged to /tmp/claude-0/EH3/len_cceg1.py). It counts LaTeX commands and single symbols, and drops braces, spacing and decoration. I ran it on this file's three lines and on both parents' LaTeX as written.
- **Against the shorter parent (EG3-C): longer.**
  - EG3-C's displayed lines (1), (2C) and (3) are 75 + 52 + 96 = 223 tokens. With its per-setting closed forms for C counted (ρ̃, H, Ŝ: 39), they are 262.
  - **EH3's three lines are 57 + 97 + 145 = 299 tokens: +14 % against EG3-C with its table, and +34 % against its displayed lines alone.**
  - The length comes from EG2's side: the posterior's log-likelihood with its normaliser (line 1), the stacked (1, y) ⊗ a write in place of the slot lines, and the mixture's total variance in the read.
- **Against EG2 (287 tokens on the same footing): +4 %.** The TD target adds 25 tokens to line (2), and A(τ), B(τ) replace G_τ in line (3). Line (1) is 31 tokens shorter than EG2's, because it carries nothing: it loses its carried prior and its initial condition.
- **The where-list.** Two closed forms are new against EG2 (Λ̃ per cause hypothesis, 41 tokens; π, 24 tokens). Both are where-list items like EG3-C's `err_var` and π, which are not in its 262 either.

## The three equations

Seats r ∈ {∘ her, • him}. Processed step t, elapsed time Δt_t. The write at step t is for each seat's **previous moment t − 1**. Rows: P = 910 future rows p = (o, h, c), with person o in the seat's order, h one of 7 learned discounts and c one of 65 channels, followed by D = 64 context rows (P′ = 974). K = 128 causes (columns). The state is η = (Λ, H), with H = Λ ⊙ M, each ℝ^{P′×K}.

$$
\textbf{(1) cause}\qquad a\big(y,O;\varpi\big)\;=\;\operatorname{softmax}_j\!\Big(\log\varpi_j\;-\;\tfrac12\textstyle\sum_{p}O_p\big[\tilde\Lambda_{pj}\,(y_p-\bar M_{pj})^2-\log\tilde\Lambda_{pj}\big]\Big)
$$

$$
\textbf{(2) write}\qquad \eta_t\;=\;\rho_t\odot\eta_{t-1}+(1-\rho_t)\odot\eta_0\;+\;\textstyle\sum_{r}\big(\pi^r_t\odot(\mathbf 1,\;y^r_t)\big)\otimes a\big(y^r_t,\,O^r_t;\,\tilde n+\alpha^r_{t-1}/K\big),\qquad y^r_t=\big[(1-\gamma_t)\odot f^r_t+\gamma_t\odot\bar M_t\,\bar q^r_t\,;\ \tilde x^r_{t-1}\big]
$$

$$
\textbf{(3) read}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=\Big(L\,A(\tau)\,M_tq^r_t,\;(L\odot L)\,B(\tau)\big[(\tilde\Lambda_t^{\odot-1}+M_t^{\odot2})\,q^r_t-(M_tq^r_t)^{\odot2}\big]\Big)\oplus D_\theta\Big(\mathrm{VIB}\big(\Pi[M_tq^r_t;\,\tilde\Lambda_t^{\odot-1}q^r_t;\,M_t^{\odot2}q^r_t;\,c^r_t]\big),\kappa_t,\varphi(\tau)\Big),\quad q^r_t=a\big(\hat x^r_t,O_{\rm ctx};\tilde n+\alpha^r_t/K\big)
$$

- **(1)** is a latent-cause posterior: which cause produced this observation, given each cause's lived count ñ, a learned mass α for "none of these", and the fit of each cause's means and precisions with the Gaussian normaliser. It is EG2's line (1) with the carry removed.
- **(2)** is the conjugate M-step. It forgets toward the population, then writes each seat's previous moment **once**, with its **one** posterior, on all 974 rows: the moment's code on the context rows, and its **TD target** on the seven discount rows of both people. The target is the present frame plus the present context's mixture forecast. This is EG2's line (2) with EG3's target and EG3's evidence clock.
- **(3)** is EG2's predictive mixture for a moment born now (context only, noise inside each cause), read at a horizon τ through EG3's A(τ) for the mean and B(τ) ≥ 0 for the variance.
- **One cause per moment, by construction.** Under TD a moment has exactly one closing: its write at the next frame. So a moment's context and its whole discounted future, at every horizon and for both people, are filed by one belief, computed once. No posterior is carried, nothing is refiled, and nothing waits (CCEF1 join 5; CCEG1 join 5; CCEG3 join 2).

---

Designer EH3, round EH, 2026-12-21. Slot (op-round-EH/00-brief.md, row EH3): **causes of discounted futures**, the new join of EG2 × EG3. The row asks for:
- one cause per moment by construction under TD, in three lines;
- its nesting arms (EG2 with `target = lived`; EG3-C with one cause per slot);
- the calibrated surprise of EH4;
- `cause_birth` levels as in EH2;
- harness entry through the template;
- the budget as an arm of EG1's code base.

The repairs the EG critics asked of EG2 (log-posterior carry, scale-free overlay) and of EG3 (a fresh-part surprise statistic tested on switching keys; a guard labelled broader than "off") are applied where they carry over. §13 answers every carried-over objection.

**Read:**
- the EH brief (its Rules for a design followed as written);
- problem-core-operation.md (both decisions, the 2026-12-21 section in full);
- brief.md (Goal, Long-term goal, Principles); `research/mechanism/brief.md` does not exist, and the brief cited is the repository's brief.md;
- report.md: the summary, the open list with its context notes through round EG, and Report 132;
- critic-CCEG1 in full (its join 5 especially), critic-CCEG2 and critic-CCEG3 in full;
- EG2 and EG3 in full;
- EG1 (equations, hosted settings, ring, u layout, interface, tests, budget, joins).

I did not open training/data/README.md or loader.py. Every shape used here is EG1's, EG2's or EG3's, which cite them. **No data was opened. Nothing was trained, simulated or run on data.**

**Private checks** in /tmp/claude-0/EH3/ (numpy and token counts; not evidence; the text derives what each one confirms):
- len_cceg1.py, lines*.md: the token counts above.
- chk.py:
  1. the per-hypothesis KTD variance Σ_l Σ̄_l(δ_lj − γq̄_l)² equals Σ̄_j(1 − 2γq̄_j) + γ²Σ_l Σ̄_l q̄_l² and is ≥ 0 (2,000 cases, 3.6·10⁻¹⁵);
  2. line (2) in natural form with a = a key equals EG3-C's slot write (forgetting toward W₀ included), 8.9·10⁻¹⁶;
  3. the scale-free overlay α = A_rel(N + 1) gives P(new | equal fit) → A_rel/(1 + A_rel) at every N > 0;
  4. the per-frame scale (1 + γ₁)/(1 − γ₁)·V recovers σ² for i.i.d. frames.
- count.py: parameters, state and multiply-adds.

**Web check** (primary-source pages, abstracts only, for comparison rows): Madarasz and Behrens 2019 (NeurIPS, arXiv 1906.07663), on inferring which of several successor maps applies; Redish, Jensen, Johnson and Kurth-Nelson 2007 (Psychological Review 114(3): 784–805), on a TD learner with a situation-recognition process that adds a state under persistent prediction error. Neither was read in full, and each is cited only for what its abstract states.

### The objects

- **M = H ⊘ Λ** is the map. Column j is cause j: on the future rows, the discounted future of both people at seven learned discounts that cause j predicts; on the context rows, the code of the moments filed into it. **Λ** is the certainty per association, a tempered count (§5.5 of EG3, kept). W₀ and Λ₀ ∈ ℝ^{P′×K} are trained population parameters, with η₀ = (Λ₀, Λ₀ ⊙ W₀). Column j of (W₀, Λ₀) is a learned prototype. The prior is a finite Dirichlet mixture with learned prototypes (EG2, as CCEF1 labelled it). The state is stored as (M, Λ), and line (2) is evaluated in natural form inside `cause_write` (EG2's C1).
- **Rows.** EG3's layout: [o, h, c] with h a learned discount, γ_{t,h} = e^{−Δt_t/τ_h}, τ_h ordered and bounded at a day (EF6's parametrisation). Then EG2's D = 64 context rows.
- **The moment t − 1 of seat r** carries only heads of its own context c^r_{t−1}, decided before f_t existed and kept in the state as `gh` (EG3's discipline):
  - the code x̃^r_{t−1} = LN(W_x c^r_{t−1}) ∈ ℝ⁶⁴;
  - the new-cause logit ā^r_{t−1};
  - the noise logits a_ω (14 row groups), on the **return** scale (EG3-C's ω).
  Under a strict K4 reading these come from c_w (§9.2).
- **The TD target y^r_t ∈ ℝ^{P′}:** on future rows (1 − γ_t) ⊙ f^r_t + γ_t ⊙ M̄_t q̄^r_t, with f the present frame (clipped at ±2ℓ at a dilute level, raw when the moment is kept); on context rows x̃^r_{t−1}.
- **q̄^r_t = a(x̂^r_t, O_ctx; ñ + α^r_t/K) evaluated on the forgotten state η̄_t:** the present context's posterior over causes before this step's write. It is **the bootstrap posterior**: line (1) at the context only, as EG2's read query is, so it is the same function and not a fourth line. M̄_t q̄^r_t is the mixture's discounted forecast from now, which TD uses as the rest of the past moment's future. It replaces EG3's M̄_t k_t.
- **O^r_t, the weighted mask of line (1):** on future rows, presence m (with the K4 masks) ⊘ a learned temperature τ_{y,g} per row group; on context rows 1/τ_c. **Under `cause_birth = erase`, O = context rows only.** At the read, O_ctx = the context rows.
- **Λ̃, the predictive precision of the observation under the hypothesis "this moment is cause j":**
  - on future rows, at line (1): Λ̃_{pj} = [Σ̄_{pj}(1 − 2γ_p q̄_j) + γ_p² (Σ̄ q̄^{⊙2})_p + (1 − γ_p²) ω_p]^{−1}, with Σ̄ = (1 − ℍ) ⊘ Λ̄. This is the Kalman-TD innovation variance of EG3-C (Geist and Pietquin's regressor h = k_{t−1} − γk_t), with the hypothesis e_j in place of the previous key and q̄ in place of the bootstrap key: δ_j = y − m_j has variance Σ_l Σ̄_l(δ_lj − γq̄_l)² + (1 − γ²)ω (chk.py 1, ≥ 0 always). The aleatoric part (1 − γ²)ω is the TD error's own scale (EG3 §5.1).
  - on context rows: (Λ̄^{⊙−1} + ω_ctx)^{⊙−1}, EG2's, with ω_ctx = softplus(b_ω,ctx) static.
  - at the read: (Λ_t^{⊙−1} + ω_t)^{⊙−1}, with ω_t the noise head of the present context, on the return scale (the noise inside each cause of a discounted average).
- **ñ_j = (1/D) Σ_{p∈ctx} ω_ctx,p (Λ_pj − Λ₀_pj)₊**, the lived seconds filed into cause j (EG2's). Each moment adds ς Δt_t/1 s on the context rows, spread over causes by its posterior. **N_t = Σ_j ñ_j** is the total.
- **α^r_{t−1}**, the new-cause mass in lived seconds, set by `cause_birth` (EH2's levels; §9.4):
  - learned: exp(ā^r_{t−1}) ≥ α_floor = 10⁻⁶;
  - erase: α_floor, with filing by context alone (a construction);
  - overlay: **A_rel · (N_t + 1)**, scale-free (CCEG3's repair): at equal fit and a free pool, P(new) stays A_rel/(1 + A_rel) whatever she has lived (chk.py 3).
  - The operator's value replaces the head and never multiplies it.
- **π^r_t, the evidence per row:**
  - on future rows, **EH1's `td_evidence`** in EG3-C's form, π = m ⊙ φ^TD ⊙ ς ⊘ ω, with φ^TD = 1 − γ (one return's information per discount-length lived; CCEG1 EG1-m2) and with EG3's rate test;
  - on context rows, ς Δt_t / (1 s · ω_ctx);
  - 0 on and after a gap step (no TD write crosses a gap; EG3).
- **ς**, the singular-evening factor, is EG1's `singular.py` with override semantics. It reads **the fresh-part statistic z_f** (EH4's repair of EG3-S1, written here for the mixture; next item). Keep sets ς = n.
- **z_f, the calibrated surprise.** z²_{f,p} = (f^r_{t,(o,c)} − (M̄_t q̄^r_t)_p)² / ŝ²_p on every future row p = (o, h, c). ŝ²_p = ((1 + γ_{h₁})/(1 − γ_{h₁})) · v̄_{(o,h₁,c)} is the per-frame variance implied by the mixture's predictive variance v̄ at the **fastest** discount row h₁ of the same person and channel (CCEG1's form for V, with the mixture's total variance in place of V̄k_t; chk.py 4). It asks whether this frame was unusual for this row's outlook, on one per-frame scale on every row. It does not read the outlook shift M̄q̄_t − M̄q̄_{t−1}, which on slow rows is key jitter (CCEG1 EG3-S1). The outlook-shift share of the TD error is kept as a gate log per row group.
- **ρ_t = exp(−Δt^{clock} r)**, r = r_min + softplus(a^{row}_g + a^{slot}_j + b_{ρ,p}): EG2's forgetting, from c_t, applied at t + 1. The surprise feed is off in the main arm (`surprise_feed` is an arm, and it is forced off at "off" and every dilute level, EG1's G1 rule).
- **(1, y) ⊗ a** places π ⊙ 1 into the Λ half and π ⊙ y into the H half, spread over causes by a ∈ Δ^{K−1}.
- **x̂^r_t = x̃^r_t + G_need d_t**: need shifts only the read query (X3 D6); zero and frozen on Seamless.

### Where-list (one named primitive or head each)

- **Context:** c^r_t = MLP_θ(LN(x^r_t)), a stated MLP 513 → 640 → 512 (GELU). x^r_t has 513 inputs:
  - both embeddings e (256);
  - the fresh part on the fastest row, m ⊙ (f_t − M̄_{h₁} q_{t−1}) (130; feeds c only, so keys of the **next** moment, the bootstrap posterior and the read);
  - the prior read P_m(LN(M̄ q_{t−1})) (64);
  - 17 summaries (EG2's: 14 row-group log within-cause variances at q_{t−1}, the log between-cause variance, H(q_{t−1}), the last write's birth mass);
  - κ (6); u (39, harness v6's `OperatorRows`, or v7's as EH6 freezes it); the role bit (1).
- **c_w:** EG1's write context (the same MLP and heads on x_w, with his K4-covered groups removed), selected per stream with `where`.
- **Heads of c:** code W_x (64, LayerNormed); new-cause logit ā (1); noise a_ω (14); forgetting a^{slot} (128) and a^{row} (14). Under `prior = key` only: EG3's key head ℓ (128).
- **Temperatures** τ_{y,g} (14) and τ_c: softplus of learned scalars.
- **Discounts** τ_h: EF6's ordered parametrisation; **A(τ)** and **B(τ) = softplus(head of φ(τ)) ≥ 0**, B initialised at a lower envelope (the 5th percentile of s(τ) over the τ grid, CCEG1 EG3-m2).
- **Λ̃, π, z_f, ñ, N:** above.
- **b̃^r_t, the own keep statistic** (no gradient): the birth mass that the trained head and the full raw target would give, Σ_j a°_j (α°/K)/(ñ_j + α°/K), with a° = a(y_raw, O_full; ñ + α°/K) and α° = exp(ā). It is the same function at every `cause_birth` level (EG2's C23).
- **ℍ, hold:** EG1's `hold.py`, **its own bit** (§9.3): entries with |M − W₀| at or above the tracker's percentile of **unheld** entries per row group, top n_k per row; held entries take ρ = 1 under `keep.decay = exempt` and no evidence.
- **Trackers:** EH1's and EH6's running-percentile class (128 log bins over [10⁻⁴, 10⁴], per stream × statistic × row group, reset at a life's start, a level active after ≥ 10/(1 − p) samples), stored state without gradient.

**Standard primitives used by name:** matrix products and einsums; softmax and log_softmax over K; log, exp, softplus; LayerNorm; one stated MLP; elementwise reciprocal, square, max and min; sparsemax (nesting only); EF1's Student-t weight and Huber factor as named there; A(τ), B(τ) and VIB with the harness's decoder. No ring buffer, no table, no solve.

### Honest count, for a ruling

- **Three display lines.** Assignments: a (line 1, evaluated per seat per step and **not stored**), η (line 2), the read (line 3). The one recurrence is η.
- **q̄ and q are evaluations of line (1)** at the context rows, on η̄_t and on η_t. EG2's read query and EG1's (3·c) are the same device. They are not new rules.
- **y, Λ̃, π, z_f, ñ, b̃ are reads** of η and of the inputs, listed above.
- **η = (Λ, H) is one rule on a stacked state**, the [S; z] device of linear attention. CCEF1 ruled it one equation, and CCEG1 repeated the ruling. If a critic counted the halves separately, EG2 and EG3-C would count the same way, so the comparison is unchanged.
- **Against EG2:** EG2's line (1) is a recurrence stored in a table across a moment's seven closings. Here it is a function again, as CCEG1 join 5 predicted: under TD the table is never read.
- **Against EG3-C:** EG3-C's (1) and (2C) are two assignments to (M, Λ). Here they are line (2) in natural form, with the key replaced by the posterior (chk.py 2).

### Identities (each pinned by a test, §2.6)

1. **One cause per moment, exactly (X1).** Each seat's moment t − 1 is written at step t only, with one a over all 974 rows. Its code, both people's fast futures and its bootstrapped slow futures are filed together, and nothing about it is written later. So a = softmax(log prior + ℓ_ctx + ℓ_fut) is the exact posterior that **one** cause produced the moment's context and its TD target, given the state before the write. This needs no assumed-density step across bins: there are no later bins.
2. **No self-scoring (X2).** The rows scored at moment t − 1 received nothing from moment t − 1 before its write, because it has no earlier write.
3. **The write in natural form equals EG3-C's slot write with the posterior in place of the key** (X3; chk.py 2, 8.9·10⁻¹⁶). Forgetting to (W₀, Λ₀) is included: H̄ = ρH + (1 − ρ)Λ₀W₀ gives M̄ = W₀ + ρΛ(M − W₀)/Λ̄, EG3-C's ρ̃.
4. **Evidence is conserved (X4).** Σ_j a_j = 1, so each moment adds exactly π to each row's total certainty, however it is filed. With hold, ≤ π.
5. **The hull (X5).** M̄ is a convex mix of W₀ and M. y is a convex mix of f and of M̄'s entries in the same row (q̄ ∈ Δ). Each M_pj is an information-weighted mean of M̄_pj and targets. So every future-row entry stays in [min(W₀, f), max(W₀, f)] at every level, gap and seat order, and the one-step Jacobian ∂M_t/∂M̄_t is entrywise non-negative. EG3's bounded backpropagation (T16, T20) carries over. The bootstrap term is not detached.
6. **The per-hypothesis variance is non-negative and exact for the diagonal prior** (X6; chk.py 1). With one-hot q̄ on cause j it reduces to Σ̄_j(1 − γ)² + (1 − γ²)ω, EG3-C's err_var at k_{t−1} = k_t.
7. **The prior (X7).** At equal fit, P(new) = α(K_free/K)/(N + α), the finite symmetric-Dirichlet truncation of the CRP with learned prototypes. At overlay, α = A_rel(N + 1), so P(new) → A_rel/(1 + A_rel) at every N > 0.
8. **Erase is exact (X8).** Under erase, O = context rows, so a depends on the moment's code and the state before its target. The address is decided before the moment's future is seen. An empty column must beat a cause holding one lived second by log(K/α_floor) ≈ 18.7 nats on context alone (EG2's figure).
9. **The read (X9).** σ² = Σ_j q_j Λ̃_j⁻¹ + Σ_j q_j (M_j − μ)²: the law of total variance with the noise inside each cause, mapped to τ by B(τ) ≥ 0.
10. **The fresh-part statistic is calibrated (X10).** Under i.i.d. features of variance σ² at the exact mixture means, the fastest row's predictive variance is v = (1 − γ₁)/(1 + γ₁)σ², so ŝ² = σ² and E[z_f²] = 1 on every row (chk.py 4). With switching contexts it stays 1, because z_f never reads the outlook shift (TX17′).
11. **Evidence clock (X11).** With a one-hot constant posterior and i.i.d. features, Λ − Λ₀ grows by 1/ω per lived τ_h (EG3's T30, imported as EH1 renumbers it).
12. **A gap is one step (X12).** π = 0 on and after a gap step, and forgetting composes in elapsed time. The moment before a gap has no next frame and is dropped, as EG3 drops it.

### Nestings, exact by flags: the square of four corners

| Corner | Flags (on EG1's code base) | What it is | Test |
|---|---|---|---|
| **EH3** | `second = cause`, `target = td`, `rows = discounts`, `key = posterior` | this file | — |
| **EG3-C** (one cause per slot) | `prior = key` (a = sparsemax(ℓ_{t−1}/T) from the carried key logits; q̄ = sparsemax(ℓ_t/T)), `lik = off`, `count_prior = off`, D = 0, `read_form = sum` (Λ⁻¹(q ⊙ q)), `mix_var = off`, `read_noise = off` | EG3-C as EH4 repairs it, step for step: the module calls EG1's `slot_C` with a = the key, which is EG3-C's own call. At `surprise = whole` (a test-only flag), EG3-C as written | TX21 |
| **EG2** | `target = lived`, `rows = bins` | the moment now has seven closings, so line (1)'s prior after the first closing is the moment's carried log-posterior. That is EG2's line (1), with **EH2's log-posterior table in fp32**, the same module | TX22 |
| **EE1-C/slot** | both sets of flags | EG2's C2 and EG3's T21 meet here | imported (TC2, TT19) |

- **The two parents are the two edges into EH3.** EG3-C → EH3 changes a key fixed by context into a posterior that uses counts and the moment's TD target. EG2 → EH3 changes lived targets at seven bins into a bootstrapped target at seven discounts.
- **Exactness.** Under `lik = off` the module bypasses the log and the exp and uses the prior's probabilities directly (CCEG2 EG2-S1's repair, bypass form), so the key corner is bit for bit, not "to the third digit".
- **Other arms, exact by flags:** no births (α = α_floor, outcome term on); prior-only filing (`resp_input = context`, α learned: the erase construction with α learned); fresh-only filing (`lik_rows = fast`: O on the fastest discount row and the context rows only); `lik_var = plain` (Λ̃ without the bootstrap overlap, (Σ̄ + (1 − γ²)ω)⁻¹); `lik_temper = phi` (O ← φ^TD O on future rows); `maps = two`.

---

## In words

- She keeps a pool of 128 causes. Each holds, for both people, what tends to follow the moments it produced, as averages over the next tenth of a second up to many minutes, at seven timescales she learns. It also holds the codes of those moments, how sure she is of each entry, and how much lived time it has explained.
- After every frame she asks of the moment just past: which cause produced it? She weighs each cause's lived time, a small mass for "none of these", the moment's context, the frame that followed, and what her causes now expect from the present context onward. She answers once. The moment's whole outlook is then written into causes in proportion to that answer.
- The answer is not revisited, and nothing waits a minute for the future to arrive. The rest of the moment's future is her own present forecast, as in EG3.
- A contradicting outlook can go to another cause, so the old long-range expectation stays readable beside the new one. EG3 could only revise in place.
- To forecast, she asks the same question of a moment born now, from its context only, and reads the mixture of her causes' outlooks at the horizon wanted, with their noise and their disagreement.
- Nothing names a cause, a situation, an emotion or a timescale that matters.

---

## 1. On EG1's code base: one more supported combination

EG1 §2.6 lists "cause × td" as not supported and leaves it to this slot, "behind the same interface, with a test". It enters as:

| Setting | `second` | `target` | `rows` | `write_form` | `key` | Lines |
|---|---|---|---|---|---|---|
| **EH3, causes of discounted futures** | cause | td | discounts | (natural by construction) | posterior | (1)–(3) here |

- **Modules.** EH2's `second/cause.py` (the cause module) gains a `td` path. EH4's `td.py` supplies the target, φ^TD, z_f, the discount parametrisation, A(τ) and B(τ). EH1's `td_evidence` supplies π. EG1's `layout.py`, `context.py`, `singular.py`, `levels.py`, `hold.py`, `config.py` and `recipe.py` are imported. **Nothing from `ring.py`, `schedule.py` or the cause table is used** under `target = td`. Those paths exist only in the EG2 corner.
- **Interface assumptions, marked as in EG3's [E#] discipline:**
  - [F1] EH1's supported-combination table accepts (cause, td, discounts, posterior) and refuses the store with it;
  - [F2] EH1's `td_evidence(m, γ, ς, ω)` returns EG3-C's π and passes the rate test;
  - [F3] EH4's z_f helper takes a forecast at the present posterior and a per-frame scale;
  - [F4] EH2's `cause_birth` code returns (α, O-mask) per stream, with overlay scale-free.
  If a name differs, the mapping is one table. No line depends on it.
- **The store is off,** as for every cause setting (cause with the store is the refused fourth assignment).

---

## 2. Code

### 2.1 Flags: arms chosen by comparison (one value per run), never by the operator

| Flag | Values (the first is the run's main arm, not an operator default) | What it selects |
|---|---|---|
| `prior` | crp \| key | log(ñ + α/K), or EG3-C's sparsemax key (the EG3-C corner) |
| `lik` | on \| off | the likelihood term of line (1) |
| `count_prior` | on \| off | the count term |
| `lik_rows` | all \| fast | filing on all seven discounts, or on the fastest discount and the context only (does bootstrapped outlook evidence help filing?) |
| `lik_var` | ktd \| plain | Λ̃ with the bootstrap overlap per hypothesis, or without it |
| `lik_temper` | none \| phi | the E-step at full per-moment precision, or tempered by φ^TD like the M-step (§8.3, risk 3) |
| `resp_input` | context+target \| context | the prior-only filing arm, with α learned |
| `ctx_rows` | 64 \| 32 \| 0 | D |
| `read_form` | mixture \| sum | (Λ̃⁻¹ + M²)q − (Mq)², or EG3-C's Λ⁻¹(q ⊙ q) (corner only) |
| `mix_var`, `read_noise` | on \| off | EG2's |
| `score_lik` | gauss \| student | the filing likelihood; **student is a labelled gate arm only**: it bounds how far one moment's size moves its address, so it is never substituted for the Gaussian at "off" by a trigger (CCEG3's ruling on EG4's log1p, applied here) |
| `surprise_feed` | off \| on | forced off at "off" and at every dilute level |
| `maps` | one \| two | one pool, or one per seat |
| `target`, `rows` | td, discounts \| lived, bins | the EG2 corner |
| `surprise` | fresh \| whole | **test only**: EG3-C's old statistic, for the corner's equality with EG3-C as written |

`nstep = ring` is not offered. It brings back the ring, the late write and the far-bin cut that this join removes.

### 2.2 Operator rows (configurations; drawn per stream; given to c in u)

u is harness v6's 39-slot layout through one `OperatorRows` class (CCEG2 H3), or v7's as EH6 freezes it. The hosted codes used here are `cause_birth` (two slots: erase, overlay; both 0 = learned) and the own-criterion form bit (b̃ or z_f, §9.3). **None has a chosen value.** §9 gives each row, its map here and its training draw.

### 2.3 Tensors

**State per stream**

| Tensor | Shape | Type | Numbers |
|---|---|---|---|
| M, Λ | [974, 128] each | fp32 | 249,344 |
| `gh`: code, ā, a_ω of moment t − 1, both seats (+ key logits under `prior = key`) | [2, 79] (+[2, 128]) | fp32 | 158 (+256) |
| q_{t−1}, both seats | [2, 128] | fp32 | 256 |
| rates for the next step | [14] + [128] | fp32 | 142 |
| z_f summaries | [2, 14] | fp32 | 28 |
| trackers (no gradient) | per statistic × row group × 128 bins | fp32 | ≈ 7 k |
| **Total** | | | **≈ 0.26 M numbers ≈ 1.0 MB** |

That is EG3-C's state plus the context rows: about a third of EG2's 0.70 M, which held the table and the ring. It does not grow with the life lived.

**Per step (B streams, both seats):** e, e_w [B, 2, 128]; f, f_raw, m [B, 2, 2, 7, 65]; κ [B, 6]; u [B, 39]; dt, gap, reset [B]; the common flag [B, 2]; per seat: q̄ [B, 2, K]; y [B, 2, 974]; Λ̃ is formed lazily inside the likelihood einsums and never stored as [B, 2, 974, K]; ℓ [B, 2, K]; a [B, 2, K]; π [B, 2, 974]; the read vector r [B, 2, 848]; μ_lin, σ²_lin [B, 2, 2, 7, 69].

### 2.4 Forward pass (28 lines)

```python
# B streams; seats s=0 her, 1 him; rows: future (o,h,c) = 2x7x65 = 910 with h a learned discount, then context D=64 -> 974; K=128
def cxtd_step(inp, st, W, cfg):                                        # EG1 second='cause', target='td', rows='discounts'; pure
    st = tree_where(inp.reset, W.init_state(), st)                     # every cause unborn: M=W0, Λ=Λ0; gh = head biases; q uniform
    M, Lam, gh, qp, rt, zs = st                                        # M,Lam [B,974,K]; gh: code, ā, a_ω of moment t-1 [B,2,79]
    u = inp.u; Tg = cfg.absence_clock(inp.dt, inp.gap, u)              # own.time: the Δt the forgetting sees (gap steps only)
    Hh = W.hold(M, u, W.trk)                                           # hold bit (its own bit); tracker over unheld entries; None if off
    Mb, Lb = W.forget(M, Lam, Tg, rt, inp.gap, Hh, cfg, u)             # (2), first half, natural form; floor r_min; drain live only
    f, fr = W.feats(inp, u)                                            # clipped ±2ℓ / raw, seat order, rows expanded  [B,2,2,7,65]
    m = W.presence(inp, u) * W.nogap(inp.gap, inp.gap_prev)            # presence × write factors (s°, s•), 0 on and after a gap
    hd = W.heads(W.mlp(LN(W.build_x(inp, Mb, Lb, qp, f, zs, u))))      # c_t and heads: code, ā, a_ω, rates
    hw = W.write_ctx(inp, Mb, Lb, qp, f, zs, u, hd)                    # c_w by per-stream where; ≡ hd under D172
    g = exp(-inp.dt[:, None] / W.tau())                                # γ per discount row  [B,7]
    qb = W.resp_ctx(Mb, Lb, W.code(hd, hw, cfg, u), W.alpha(hd, hw, Lb, cfg, u))   # q̄_t: (1) at the context, pre-write  [B,2,K]
    rb = einsum('bpk,bsk->bsp', Mb[:, :910], qb)                       # M̄ q̄_t, the bootstrap forecast  [B,2,910]
    y, yr = W.target(f, rb, g, gh.code), W.target(fr, rb, g, gh.code)  # [(1-γ)f + γ M̄q̄ ; x̃_{t-1}]  [B,2,974]
    zf2 = (W.frame(f) - rb) ** 2 / W.frame_var(Mb, Lb, qb, gh, g)      # fresh part on the per-frame scale (EH4's z_f)
    bt = W.birth_stat(Mb, Lb, yr, qb, gh, g) if cfg.own_b(u) else None # b̃: head α, raw target, all rows; no grad
    kf = W.keep_flag(zf2, bt, inp.zbar_flag, W.trk, u)                 # criterion ≥ running percentile; keep first (joint rule)
    yw = where(kf, yr, y)                                              # kept moments write their raw target
    O, al = cfg.O(m, u), W.alpha_prev(gh, Lb, cfg, u)                  # mask per cause_birth and K4; α: head | floor | A_rel(N+1)
    la = W.loglik_post(Mb, Lb, yw, O, al, qb, gh, g, cfg)              # (1): log_softmax in fp32, never log of a probability
    a = where(cfg.lik_off, W.prior_prob(gh, Lb, al, cfg), exp(la))    # bypass under lik = off: exact corner (no log/exp round trip)
    pi = W.td_evidence(m, g, gh, W.sigma(zf2, kf, u), inp.dt, cfg, u) # EH1's: m(1-γ)ς/ω; context rows ς Δt/ω_ctx; keep: ς = n
    M, Lam = W.cause_write(Mb, Lb, pi, yw, a, Hh)                      # (2): Λ = Λ̄ + Σ_r π⊗a ; H = H̄ + Σ_r (π⊙y)⊗a ; held take none
    q = W.resp_ctx(M, Lam, W.query(hd, u), W.alpha(hd, hw, Lam, cfg, u))   # (3)'s q, post-write; need shifts the query only
    o, v, vw, m2 = W.mix_read(M, Lam, q, hd.a_om, cfg)                 # Mq; (Λ̃⁻¹+M²)q − (Mq)²; Λ̃⁻¹q; M²q
    r = cat(W.Pi[0](o), W.Pi[1](vw), W.Pi[2](m2), hd.c, -1)            # [B,2,848] -> harness W_z, VIB, D
    out = (r, W.L(W.A_tau(o)), (W.L * W.L)(W.B_tau(v)))                # (3): L A(τ) Mq and (L⊙L) B(τ) v
    return out, (M, Lam, W.moment_heads(hd, hw, cfg, u), q, W.rates(hd, hw, cfg, u), W.zsum(zf2, m))
```

**Notes.**
- **`loglik_post`** computes, per seat, ℓ_j = −½ Σ_p O_p[Λ̃_pj(y_p − M̄_pj)² − log Λ̃_pj] as three einsums over the future rows (Λ̃ formed lazily from Σ̄, q̄, γ, ω), plus the context part, then `log_softmax(log(ñ + α/K) + ℓ)` in fp32. The carry that CCEG1 found unsafe (log of a bf16 probability) does not exist. In the EG2 corner, the carried value is a log-posterior in an fp32 table (EH2's), and the same function adds to it.
- **Gradients.** All write weights come from `gh` (c_{t−1}) and the write happens one frame later, so every write is in its chunk except the first step after a chunk boundary, where `gh` is detached (1 in 600). **CCEG2's H1 far-bin cut does not occur**, as in EG3: the far horizons train from every stream.
- **No Python branch on a per-stream row:** `where` throughout (CCEG2 H4). One compiled graph serves every row draw. CUDA graphs per checkpoint segment of 25 steps (10 in L = 1,200 runs).

### 2.5 Initial state and initialisation

- **At a reset:** Λ = Λ₀, H = Λ₀ ⊙ W₀ (every cause unborn, ñ = 0); `gh` at the head biases; q_{t−1} uniform; rates from the biases; trackers empty (keep and hold inactive until warm, share logged).
- **W₀:** future rows at the population mean discounted future per discount plus small noise per column; context rows as 128 random unit-norm prototype codes. Λ₀ = 1; ω ≈ 1 on the return scale.
- **New-cause bias:** log α = 0 (one lived second). **Temperatures:** τ_y = 130/8 per row group, τ_c = 64/8 (EG2's).
- **Discounts:** EF6's initial τ_h, log-spaced to about 7 min. **A(τ):** the least-squares fit of the box window by the seven initial kernels (EG3's btau.py computation, no data). **B(τ):** A_h(τ)² at the lower envelope of s(τ).
- **Slot forgetting rates:** log-spaced over lifetimes of 1 s to 1 h across columns.

### 2.6 Unit tests (code tests, not experiments; nothing trains until all pass)

Numbered TX to avoid colliding with EG1's T, TC, TV and TT (CCEG2 EG3-S1). Tolerances fp64 unless stated.

| # | Test | Pins |
|---|---|---|
| TX1 | one cause per moment: each seat's moment is written exactly once, with one a over all 974 rows; with the state frozen, a equals softmax(log prior + ℓ_ctx + ℓ_fut) | X1 |
| TX2 | no row scored at moment t − 1 received evidence from it before its write | X2 |
| TX3 | line (2) in natural form equals EG1's `slot_C` with the key replaced by a, forgetting included (10⁻¹²) | X3 |
| TX4 | Σ_j ΔΛ_pj = π_p (no hold), ≤ π_p with hold | X4 |
| TX5 | 10⁵ random steps: future-row M in [min(W₀, f), max(W₀, f)] at every level, keep code and hold; Jacobian ≥ 0 with row sums ≤ 1 | X5 |
| TX6 | Λ̃'s variance ≥ 0 and equals the brute-force Var(δ_j) under N(M̄, diag Σ̄) plus (1 − γ²)ω, per hypothesis j | X6 |
| TX7 | equal likelihoods: P(new) = α(K_free/K)/(N + α); at overlay, P(new) constant in N | X7; CCEG3 |
| TX8 | erase: a is invariant to every future-row target of the moment; α ≡ α_floor in every prior and the read | X8 |
| TX9 | σ² of line (3) = Σ_j q_j(1/Λ_j + ω_t + (M_j − μ)²) before B(τ) | X9 |
| TX10 | forward and every gradient finite at a reset, after a gap, at α_floor, with zero presence, a forced 200-nat gap between causes, at every singular-evening level and every `cause_birth` level (CCEG1's C8′ case, here without a carry) | NaN guards |
| TX11 | the rate test: one-hot constant posterior, i.i.d. features, `fresh` clock: Λ − Λ₀ grows by 1/ω per lived τ_h | X11 |
| TX12 | a gap of Δt equals n substeps of Δt/n at held rates; no write on or after a gap step | X12 |
| TX13 | permuting causes permutes a, q and the state and leaves every output unchanged | exchangeability up to prototypes |
| TX14 | seat swap with the role bit flipped gives the same update | tied seats |
| TX15 | checkpointed and plain chunk forwards give identical states and gradients; compiled equals eager on a 25-step segment with a gap, a reset and every row draw | purity |
| TX16 | **G1 invariance at `innovation_bound = off`:** perturbing f_t leaves π (every row), ω, α, the code, ς ≡ 1 and Σ_j ΔΛ_pj for moment t − 1 unchanged; under erase, a too | "off" |
| TX17 | z_f: on a one-hot constant cause with i.i.d. features at the exact means, mean z_f² = 1 per discount (10⁻³ over 10⁶ frames, fp64) | X10 |
| **TX17′** | **z_f on switching causes:** contexts drawn from a two-state Markov chain (switch probability 0.05 per frame), each with its own cause and i.i.d. features; mean z_f² = 1 per discount, and the old whole-error statistic's mean reported beside it (it grows with τ_h) | CCEG1 EG3-S1, on switching keys |
| TX18 | the key route: the derivative of the write with respect to f_t through q̄_t and through the direct route are both reported (the invariance diagnostic of §9.3); no assertion on their ratio | CCEG3 EG3-S1 |
| TX19 | K4 row compliance per reading (§9.2), on streams born in the phase; both (iii) forms; c_w ≡ c bitwise under D172 | K4 |
| TX20 | the `seek.forecast` guard (EG1's T46 for this setting): the consumers of M, Λ and their reads equal the stated list; a probe loss outside the harness's terms gives zero gradient into codes, α, discounts, W₀ and the state; no method accepts an external key, query or act code | guard |
| TX21 | **EG3-C corner:** with the flags of the nesting table, 600 steps with gaps and jitter equal EG3-C (EH4's form) bit for bit, EG3-C's code imported; at `surprise = whole`, EG3-C as written | nesting |
| TX22 | **EG2 corner:** with `target = lived`, `rows = bins`, 600 steps equal EH2's EG2 bit for bit, its table in fp32 | nesting |
| TX23 | live step-by-step run equals the chunked forward bit for bit, trackers included (reset at a life's start, warm-up counts) | live parity (CCEG2 H2) |
| TX24 | u map round trip through `OperatorRows`; `cause_birth`'s operator value replaces the head (zero gradient to ā at erase and overlay); hold bit independent of `keep.decay` | rows; CCEG3 H3 |
| TX25 | b̃ is the same function at every `cause_birth` level | one keep statistic |
| TX26 | shape asserts in every helper at B ∈ {1, 3}, `maps` ∈ {one, two} | no silent broadcast |

EH1's tests for `td_evidence`, `hold.py`, the trackers and `levels.py`, and EH4's z_f helper tests, are imported as they stand.

---

## 3. Shapes, parameters, cost

### 3.1 Parameters (P′ = 974, K = 128, D = 64; count.py)

| Parameter | Shape | Count |
|---|---|---|
| LN on x; MLP 513 → 640 → 512 | | 658,178 |
| heads: code 64, ā 1, a_ω 14, a^{slot} 128, a^{row} 14 | 512 × 221 + biases | 113,373 |
| W₀ | 974 × 128 | 124,672 |
| log Λ₀ (row ⊕ column), b_ρ, b_ω (per row), τ_y (14), τ_c, new-cause bias, discount increments (14) | | 3,080 |
| P_m with its LayerNorm (910 → 64) | | 60,124 |
| Π (three reads, 130 → 16) | | 6,288 |
| L (65 → 69) | | 4,554 |
| A(τ), B(τ) | φ(τ) (16) → 7 per person, each | 476 |
| **Core total** | | **≈ 0.97 M** |

Within EB6's 1.0 M ± 10 %. The EG3-C corner adds the key head (+65,664). G_need is zero and frozen.

### 3.2 Cost per frame (live, both seats; PK′ = 124,672 multiply-adds)

| Item | PK′ |
|---|---|
| forget (natural form) | 8 |
| Λ̃ with the per-hypothesis bootstrap overlap | 3 |
| line (1) for two moments (one per seat), all 974 rows | 6 |
| q̄ at the context rows, the bootstrap recall M̄q̄ | 3 |
| write | 4 |
| reads (q, Mq, Λ̃⁻¹q, M²q, prior read) | 9 |
| **map total** | **≈ 33 PK′ ≈ 4.1 M** |

With the encoder, heads and P_m (≈ 1.7 M), **≈ 5.8 M multiply-adds per frame**, under 0.1 GFLOP/s at 10 Hz on the Mac. Under keep with the own b̃ criterion, one more likelihood evaluation (+3 PK′) on those streams. Against EG2: no table copy and no gather, but a full 974-row likelihood per moment instead of one shared per bin. Against EG3-C: about +10 % over its ≈ 30 PK.

### 3.3 Training memory and time (estimates from shapes, not measured)

- **Saved per stream-step in a recomputed segment:** Λ̄, H̄, the two seats' likelihood products (≈ 3 × 2 PK′) and the write: about EG2's 8 PK′ without the table and block copies.
- **Peak at B = 64, L = 600, checkpoints every 25 steps: ≈ 10–13 GB.** At L = 1,200 with the K4 phase and checkpoints every 10 steps: ≈ 12–15 GB. Both fit one 24-GB GPU.
- **Per epoch** (1.0·10⁸ processed steps, B = 64): **≈ 2.2–3.9 h**, between EG3-C's 1.9–3.4 and EG2's 2.6–4.6. The 60–120-s band adds ≈ 3 %.

---

## 4. Training data and objective

### 4.1 Data and streams (the harness's)

- Seamless Interaction, `official_split = train`, both people of every interaction, in 100-ms windows of both people, through the harness's session cache and stream iterator (training/data/loader.py's features, as EG1 §4 describes them). Selection on `eval_disjoint` dev; test on `eval_disjoint` test and the person-disjoint `v3_split` test. "Similar" corpora count only if extracted by the same pipeline.
- One session per stream, interactions in a fresh order each epoch. Gaps: 0 with p = 0.1, else log-uniform on [10 s, 1 day]. Decimation k ∈ {1, 2, 3} with `drop_mode = aggregate` (f is the frame mean over Δt, as the continuous-time γ assumes), 2 % jitter drop, B = 64, L = 600, state carried and detached across chunks.
- **1 epoch** per full run, with the pre-registered second-epoch trigger for a final pick only.

### 4.2 Objective (the harness's, unchanged in form)

$$
\mathcal L=\mathcal L_{\rm pred}(\circ)+\lambda_\bullet\mathcal L_{\rm pred}(\bullet)+\beta\sum_t\sum_{d}\max(\lambda_{\rm fb},\mathrm{KL}_d)-\alpha_{\rm nce}\sum_t\log\frac{e^{s(\mu_t,\psi^+_t)}}{\sum_{\psi\in\{\psi^+_t\}\cup\mathcal N_t}e^{s(\mu_t,\psi)}}
$$

(The harness's loss, not one of the operation's three lines.)

- **L_pred:** the masked Gaussian likelihood of both people's 69 channels and the words group at horizons τ log-uniform on (0.1, 60] s (τ_max = 60 s for every entrant). Mean μ_lin + μ_D, variance σ²_lin + σ²_D from line (3). Scoring is on unclipped targets. **The primary metric is 2–30 s.**
- **The 60–120-s band** is trained in this entrant (it is a discount entrant, like EG3-C's pair) on frames with a 120-s future, scored for every entrant, and kept outside the primary metric and every cross-family rule.
- **Lines (1) and (2) are not losses.** They run online in the forward pass. The outer loss is Monte-Carlo: it scores forecasts against what really followed. Codes, α, ω, temperatures, discounts, W₀, Λ₀, rates, A(τ), B(τ), the encoder, Π and L are all trained by backpropagation through time, through the responsibilities (MOCA's recipe) and through the bootstrap (EG3's). λ_• = 0 in extras-off runs; β is set on the GRU; InfoNCE on the real run only.

### 4.3 Why this objective makes her state carry what brief.md's Principles ask

- **Categories that emerge (Principle 2).** The forecast at every horizon is a mixture over causes, so the loss is lowest when causes group moments whose discounted futures agree, at every timescale and for both people, and when the present context picks the right group. With one cause per moment, the partition is of moments. It is learned per relationship and unnamed. It is the online form of X3 D3's predictive sufficiency, now at the reach of discounts instead of 60 s.
- **Expectation as the state (EG3).** What a cause holds is an outlook. Bootstrapping is right only when the context's posterior is Markov enough, and the Monte-Carlo outer loss pays for every aliasing error. That pushes codes and filing toward predictive sufficiency.
- **Persistence (Goal).** W₀ and Λ₀ are shared by everyone. Only Λ − Λ₀ and the lived means carry this pair, including which causes exist, how much each explained and what each expects. Forecasts after gaps, the band and the carry metric pay for causes that survive gaps and are found again by their context.
- **Keeping what was learned.** A later forecast whose context belongs to an older cause is better if that cause's long outlook was not overwritten in between. The loss therefore pays for filing a contradiction apart where contexts recur, and for revising in place where they do not. Which of the two the data favour is the `learned` level. The operator's row sets either side, and each side is trained (§9.4).
- **Others through her own body (Principle 3).** Both seats file into one pool (`maps = one`) in the same body coordinates. His discounted futures are written into causes she forecasts from. Mirroring may emerge, and nothing prevents it (D171).
- **Homeostasis (Principle 6) and one objective (Principle 10).** The TD has no reward. Its cumulants are both people's features. There is no value, no policy and no act score, and the guard keeps that structural (§9.5). Every term is a proper score of a forecast or a discrimination of a real future. No term names a situation; there is no label.

### 4.4 What it cannot get from the data

- Seamless has no body. Need enters only the read query (G_need is zero), and ϑ_N has no effect (no generator of her own acts).
- Seamless has about 1.2 sessions per person. Causes that recur within a chained session are trained; causes that recur across days with one partner are not.
- Pairs live each sequence once, so slow rows may hold mostly the population's bootstrap (EG3 §14.4). That would be a finding, reported as a tie.

---

## 5. Recipe, gate, budget (as an arm of EG1's code base), decision rules, logs

### 5.1 Recipe

- AdamW, lr ∈ {10⁻³, 3·10⁻⁴} from the gate, cosine to 10 %, 1,000 warm-up steps. Weight decay 0.01 on the MLP, heads, P_m, Π, L, A and B; not on W₀, Λ₀, biases, temperatures or τ. Gradient clip 1.0.
- **Precision:** bf16 matrix products; Λ, H, Λ̃, the log-likelihoods, the log-posterior, γ and the rates in fp32.
- **Curriculum:** single interactions for the first 15 % of steps, then chained sessions. Keep codes only on streams born after the 15 %.
- **Operator rows drawn per stream** (§9): `innovation_bound` at 0.2 each over off, learned, 8, 4, 2; the keep code as harness v6/v7 draws it; **`cause_birth` at 1/3 each for the stream's lifetime**; the permanence floor at equal shares over the harness's levels; `self_write` and `k4_write` at (0.4, 0.2, 0.4) over {0, ½, 1}.
- **The K4 phase:** the last 20 % of steps; strict readings only for streams born after it starts, at equal shares; (iii)'s two forms ½ / ½; c_w for every stream with `where`.

### 5.2 Gate (one-epoch subsample, 1 seed; ≈ 11 runs at 0.14–0.26 h)

- **Runs:** EH3 at 2 learning rates; no births; prior-only filing; `lik_rows = fast`; `lik_var = plain`; `lik_temper = phi`; `mix_var = off`; `maps = two`; `score_lik = student` (labelled); a K4 gate run. The two corners (EG3-C, EG2) are imported from their own gates, not rerun.
- **Stable and competitive:** no NaN; the hull check; dev L_pred at 0.5–3 s within the GRU's seed spread.
- **Alive** (checked on `cause_birth = learned` streams, logged at every level; a level is not failed for doing what it says):
  - more than 8 causes with ñ > 1 s and fewer than K − 4 at the end of the longest chained stream;
  - births per lived minute strictly in (10⁻³, 10);
  - births at recurrences nonzero on chained streams (a cause chosen again, max_j a > 0.5, after ≥ 60 s of other lived time);
  - discounts spread (max τ/min τ > 100; none within 10 % of another);
  - coverage of the 68 % interval 55–80 % per row group and horizon;
  - mean z_f² per row group within [0.5, 2] at "off".
  - If births at recurrences are near zero, the gate is run once at a learned share of ½ to tell a dead α head from a starved one (≈ 0.2 GPU-hours; CCEG2 EG2-m4).
- **Logs that decide nothing:** the outlook-shift share of the TD error per row group (gate log, CCEG1); the posterior's entropy; the share of moments filed apart from their context's most likely cause (the TD analogue of EG2's late reassignment); the capacity log (no free column share, birth mass there, recycling).

### 5.3 Budget, as an arm of EG1's code base (one 24-GB GPU; 1 epoch; estimates, not measured)

| Phase | What | GPU-hours |
|---|---|---|
| 0 | TX1–TX26 and the imported tests; the hosted smoke run (1,000 steps) | 0.1–0.2 |
| 1 | gate (§5.2) | 1.5–2.9 |
| 2 | full run, 1 seed: EH3 with the band (2.3–4.0) and its K4 phase (+5–9 %) | 2.4–4.4 |
| 3 | seeds (2 more) of EH3 | 4.6–8.0 |
| 4 | long run at L = 1,200, half epoch, checkpoints every 10 | 1.1–2.0 |
| 5 | evaluation: every level of every row side by side; the 2 × 2 square on the recurrence slice; the band; the carry metric with reset re-passes | 0.5–1.0 |
| **Total, corners shared** | | **≈ 10–18.5, central ≈ 14 (about 0.6 days)** |
| If the EG3-C pair is not in the first wave | one EG3-C run with the band; its seed SD borrowed from EH3's, labelled | +2.0–3.5 |
| Lean (no seeds; claims labelled provisional) | phases 0–2, 4, 5 | ≈ 5.5–10.5, central ≈ 8 |

- **Shared corners, not booked here:** EG2 inside EG1 (EH2's runs and seeds), the EG3-C pair (EH4's), and EE1-C/slot (EH1's). The square's comparisons import them.
- **Where it sits in the plan:** the critics' first-wave picks (EG1; EG2 inside EG1; EG3-C or EG5) already train three of the four corners. EH3 is then one more hosted arm at ≈ 14 central, cheaper than EG2 alone (≈ 40) or EG3 alone (≈ 44), because it adds one corner to a square whose other three are paid for. Whether it enters the first wave or the second is for EH6's re-pricing and the critics, not this file.

### 5.4 Decision rules (fixed before training; harness rules 1–3 as v6/v7 state them)

Every rule is evaluated separately at every level of `innovation_bound` (off, learned, 8, 4, 2), the keep code, `cause_birth` (learned, erase, overlay) and the permanence floor. No level is the headline. A rule that flips sign between levels is reported as level-dependent, with the levels named. A cell counts as a flip only if its own paired bootstrap interval excludes zero on the opposite side (CCEG2's repair of EG5's rule, applied to every rule here).

1. **Causes matter under TD:** EH3 beats EG3-C on L_pred at 2–30 s, on interactions k ≥ 2, by more than both twice the seed SD and the bootstrap half-width (interactions resampled). Otherwise it is scored as EG3-C there.
2. **Bootstrapping matters under causes:** EH3 against EG2 by the same margin at 2–30 s, and separately on **reach**: the 60–120-s band and the carry metric at its longest horizon. EG2's state reaches 60 s; the band reaches it only through its decoder, which is labelled (as EG3 labels its own pair). EG2 is not band-trained, so the 2–30-s comparison carries a label, and the band-off gate run measures the band's effect on 2–30 s.
3. **What neither parent can do (the interaction):** on the recurrence slice, (EH3 − EG3-C) − (EG2 − EE1-C/slot) is positive beyond the pooled margin. That is, causes help more under bootstrapping than under lived targets. Reported per level. It is a reported contrast, not a selection.
4. **Overlay of discounted futures:** EH3's margin over EG3-C on the recurrence slice exceeds its margin on the complement, at learned and overlay. At erase the same comparison measures content filing by context with counts against a fixed key, and it is labelled so.
5. **Filing evidence:** `lik_rows = all` against `fast`, `lik_var = ktd` against `plain`, `lik_temper = none` against `phi`, by rule 1's margin; on a tie the simpler form is kept and the tie reported.
6. **Across families:** the harness's slice (D172, keep unset, `partner_drain` unset, store off, the floor at its slice value), with `cause_birth` as three columns, none the headline, because no baseline represents it.
7. Logs decide nothing.

**The recurrence slice** is EG2's (label-free): moments whose context, in the frozen harness embedding, is far from every moment of the previous 5 lived minutes and near some earlier moment of the same stream. It names nothing.

---

## 6. Harness entry (through the template)

| Template field | EH3 |
|---|---|
| Entrant | `cause_td` (EH3), a hosted setting of EG1/EH1 |
| Code-base flags | `second = cause`, `target = td`, `rows = discounts`, `key = posterior`, store off |
| Lines | (1)–(3) of this file; one recurrence (η) |
| Input layout | x ∈ ℝ⁵¹³ = e 256 + fresh part 130 + prior read 64 + summaries 17 + κ 6 + u 39 + role 1 |
| u | harness `OperatorRows` (v6's 39, or v7's), with `cause_birth` (2) and the own-criterion form bit (1) as hosted codes |
| State | (M, Λ) [n_m, 974, 128]; `gh` [2, 79]; q_{t−1} [2, 128]; rates; z_f summaries; trackers |
| Per-moment weights from | c_{t−1} (c_{w,t−1} under strict readings), decided before the moment's target |
| ς's statistic | z_f (fresh part, per-frame scale); dilute: Huber on z_f with the data clip ±2ℓ; learned: Student-t on z_f |
| Centre of a squared statistic | **none accumulates into state** (no V, no A), so no c(level) is needed; ς multiplies evidence only |
| Keep criterion | common (harness z̄²) ½; own ½, with the form bit: b̃ (birth mass) or z_f, ¼ each |
| Hold | supported, its own bit; tracker over unheld entries |
| Nesting arms | EG3-C corner (TX21), EG2 corner (TX22), EE1-C/slot through either |
| Band | trained (discount entrant); scored for all |
| Carry metric | EG3's reset-against-carried difference per gap decade |
| Far-bin gradient cut (H1) | absent (write one frame later) |
| Budget | §5.3 |
| Switch rows | §9, each row with every recorded level, drawn as stated, no default |

---

## 7. Comparison with existing operations

| Operation | What it shares | What this operation adds or does differently |
|---|---|---|
| **Softmax attention** | a softmax over stored items | Its items are K causes, each a summary of many moments, with a precision per entry and an explicit lived count. The score is a Gaussian log-likelihood with its normaliser, not a dot product, and there is a "none of these" option at mass α/K. **The values are discounted futures at seven learned timescales, revised by the operation's own later forecasts.** Attention holds no expectation about an item's future and nothing beyond its window, and it never writes back |
| **S4, Mamba, LRU** | exponential kernels exact in elapsed time; learned timescales | An SSM holds the discounted **past** of its input in one vector. This holds discounted **futures**, partitioned into causes opened at run time, each chosen by what followed. Input-dependent selection in Mamba never uses what followed |
| **Linear attention, DeltaNet, Gated DeltaNet, fast weights, Longhorn, TTT** | an associative matrix written online against its own recall | Their write target is an input value, and a recurring key with a new value overwrites. Here the target contains the memory's own forecast at the present posterior (a Bellman fixed point solved online), and a contradicting outlook can go to another column, both staying readable. In the EG3-C corner, the write is Longhorn's proximal step in a carried certainty metric |
| **LSTM, GRU** | gates | No binding, no count, no belief over where a moment belongs, no horizon structure |
| **NTM, DNC** | content addressing; usage-based allocation; DNC's temporal links | DNC's link matrix gives "what was written after slot j" one step at a time. Here each column holds the discounted sum over all later steps, and allocation is a posterior that weighs fit, certainty and a decaying count, using the outcome |
| **Latent-cause models** (Gershman, Blei and Niv 2010; Gershman et al. 2017) | CRP prior; a likelihood per cause; one posterior per observation; online EM | The observation is a moment's **discounted future at seven timescales**, bootstrapped one frame later, not a trial's outcome. It is trained end to end on real interaction data, with learned codes, noise, temperatures, prototypes, count kernel and discounts, and a deterministic posterior instead of particles |
| **BOCPD, MOCA** | a posterior over regimes; conjugate statistics; MOCA trains through it | They reset at a changepoint and never revisit an ended run. Here ended causes stay and can win again, and each holds an outlook, not a run's observations |
| **TD(λ), successor representation, successor features** (Sutton 1988; Dayan 1993; Barreto et al. 2017) | the Bellman equation for discounted futures of features | There the map is one slow parametric function of state. Here it is a per-pair fast weight written in the forward pass, **split into causes inferred per moment**, with a count prior, certainty and a population prior, trained by an unbiased likelihood. No reward, no value (§9.5) |
| **Inferred successor maps** (Madarasz and Behrens 2019) | several successor maps, a nonparametric prior over them, and inference of which map applies from accumulated evidence | Their unit of inference is a task context, with reward used to cluster tasks and policies; their maps are learned slowly per task. Here the unit is one **moment**, filed after one frame, with no reward; the maps are fast weights over two people's features in her body's coordinates, certainty-weighted, with codes and timescales trained end to end. As far as the abstract states, they do not file single moments or use a TD target as the filing evidence |
| **Situation recognition with TD** (Redish et al. 2007) | a TD learner beside a process that sorts observations into situations and adds a situation under persistent prediction error | There the split is a separate hand-set rule on the TD error. Here a new cause opens through the same posterior that files every moment (Occam from the normaliser, the learned α), inside one trained operation, with the operator's `cause_birth` row able to set either side |
| **Kalman TD, KTD-SR** (Geist and Pietquin 2010; Geerts et al. 2019) | the innovation variance hᵀΣh with h = φ_t − γφ_{t+1} | It is used here as the **per-hypothesis** likelihood variance for filing (h = e_j − γq̄), and the write stays an averager (no signed address), so the hull and bounded backpropagation hold |
| **γ-models** (Janner et al. 2020) | a bootstrapped target over continuous horizons; a mixture | γ-models are generative and slow, trained offline with a delayed target. Here the first two moments of each cause's discounted future are fast weights, and the mixture is over causes inferred online |
| **Horde, nexting** (Sutton et al. 2011; Modayil, White and Sutton 2014) | many online TD predictions of sensor channels at several timescales | Here the predictions are split by inferred cause, with learned discounts and keys, two seats and a calibrated surprise |
| **EG2** | the cause posterior, the conjugate write, the mixture read, `cause_birth` | Targets are bootstrapped at seven discounts instead of lived at seven bins; there is no carry table, no ring, no 60-s wait and no far-bin gradient cut; reach beyond 60 s |
| **EG3-C** | the TD target, φ^TD, B(τ), Kalman-TD variance, the guard | The key fixed by context becomes a posterior that uses counts and the moment's target; overlay becomes representable |

**What none of these does:** a recurrent state that files each moment, once and whole, into one of a pool of inferred causes by how well that cause's **discounted future** explains the moment's context, its next frame and its present forecast, and that keeps a superseded cause's long-range expectation intact beside the new one. It is inside a trained network, with a lever whose two sides are both exact and both trained.

---

## 8. What it learns that neither parent can, what it cannot, what it risks

### 8.1 What it can learn that EG2 and EG3 cannot

1. **Overlay at the reach of discounts.** EG3 is erase-only: every revision of an outlook is in place, and "overlay is not representable" (EG3 §8.4). EG2 can keep two versions of an association, but only of the next 60 s, because its targets are lived bins. Here a context's expectation over minutes can be kept as it was in one cause while a contradicting one opens beside it, and the old one can be found again when its context recurs.
2. **Splitting an aliased context by its outlook.** In EG3 a key comes from context alone, so two moments that look alike but lead to different futures share slots, and their outlooks are averaged (EG3's R1). Here the filing reads the moment's TD target, so moments that look alike can go to different causes when what followed them differs. That reduces exactly the aliasing that biases bootstrapping. EG2 can split by outcome, but its outcomes end at 60 s.
3. **Causes grouped by successor consistency.** The TD target's slow rows are the present context's mixture forecast. So a moment files into the cause whose long outlook matches what the context it led to now expects. Causes then group moments by where they lead at every timescale, as successor-representation clustering does, but online and per relationship. Neither parent has both an inferred partition and a bootstrapped future.
4. **Backward travel across causes.** A revision of one cause's outlook reaches the causes whose moments led into it, on the next such transition, through the bootstrap. EG3 does this between slots, not between inferred causes. EG2 cannot do it without replay.
5. **Filing at once, without waiting.** EG2 sharpens a moment's belief over its minute and writes its far bins up to 60 s late. Here every moment is filed and written at the next frame, with its far future bootstrapped. So causes train from every stream at every horizon, with no far-bin cut.
6. **Everything EG2's read gave:** a forecast that knows its causes disagree and how noisy each is, now at every horizon through B(τ).

### 8.2 What it cannot do

- **Late recognition.** A moment filed at the next frame is never refiled, and there is no carried belief to sharpen. EG2 can move a moment's belief between 0.1 s and 60 s. Here the bootstrapped slow rows stand in for the minute, which is only as good as the present forecast.
- **Monte-Carlo unbiasedness under aliasing.** Bootstrapping inherits the map's bias where posteriors alias (EG3's R1), reduced (§8.1 item 2) but not removed. `nstep = ring` is deliberately not offered.
- **Exact recall of one moment; more than K causes alive; order between causes; hierarchy; changeability per association.** Each is a fourth assignment or the refused store join (cause × vol, cause with the store).
- **A certainty that is a posterior precision.** Λ is a tempered count of confirmations of an outlook per discount-length (EG3-C's label, kept).

### 8.3 What it risks, each with a repair

1. **A self-confirming filing loop.** Slow-row evidence asks whether a cause's outlook matches the present mixture forecast, which comes from the same map. Filing could collapse into the cause that dominates the present mixture, or follow posterior jitter. *Repair:* the per-hypothesis Λ̃ counts the bootstrap's own uncertainty (γ²Σ̄q̄²); learned temperatures per row group can down-weight slow rows; `lik_rows = fast` isolates the slow rows' share; collapse costs likelihood; the gate's live-cause band and births at recurrences.
2. **Early misfiling is permanent.** *Repair:* nothing is refiled, but a misfiled moment carries one moment's evidence, and forgetting and later confirmations outweigh it. The share of moments filed apart from their context's most likely cause is logged per level.
3. **The E-step and the M-step see different precisions on purpose.** Filing uses each moment's own predictive precision (one moment, one closing). The write tempers evidence by φ^TD because successive targets share their bootstrap. If that mismatch makes slow rows decide filing too strongly, `lik_temper = phi` is the arm (rule 5).
4. **Correlated pseudo-observations overcount certainty.** *Repair:* φ^TD; the logged mean of the standardised error minus 1 per row group; the rate test TX11.
5. **Glitch births.** *Repair:* QC-flagged frames at presence 0; the dilute levels; an unconfirmed cause holds one moment's evidence and fades; `score_lik = student` as a labelled gate arm only.
6. **The key route around a large moment.** q̄_t reads c_t, which saw f_t, so a large frame can move which causes the past moment's future is bootstrapped from. It is an index, not a weight. *Repair:* the invariance diagnostic (TX18) and the G5 entry (§9.3).
7. **Pool exhaustion on long chained streams.** *Repair:* the capacity log; K = 32 as an ablation; the floor keeps counts bounded when set.
8. **Budget surprise.** *Repair:* the lean form; the corners are shared.

---

## 9. Configurations the operator chooses (nothing decided)

### 9.1 Rows

| Row | What it sets in EH3 | Training draw |
|---|---|---|
| `self_write` s^∘ | factor on her rows' evidence (in m, once) | {0, ½, 1} at (0.4, 0.2, 0.4) |
| `k4_write` s^• per group (face, head, voice, words) | factor on his rows' evidence. At 0 his rows keep their content and **nothing bootstraps into them** (bootstrapping is row-local) | as `self_write` |
| K4 readings, `k4_scope`, `k4_words_input` | §9.2 | the K4 phase, equal shares, streams born in it |
| K4's word clause | EH3 credits no act, so both recorded readings (w-L, w-V) are **met at `k4_write[words]` = 1**. `k4_write[words] = 0`, `k4_words_input = off` and `w_other_words = 0` are the broader third reading, **labelled broader** | the K4 phase |
| `innovation_bound` (dilute side) | ς on z_f, override semantics: off (ς ≡ 1, every per-moment weight decided at t − 1), learned (Student-t), dilute at ℓ (Huber on z_f, data clip ±2ℓ on f, ω_min = ℓ⁻² on the return scale). The filing likelihood is Gaussian at every level | off, learned, 8, 4, 2 at 0.2 each |
| `keep_singular` (keep side): level, budget, criterion, `keep.decay`, hold | §9.3 | the harness's one keep code; unset ½; after the curriculum |
| **`cause_birth`** (erasing or overlaying) | §9.4 | **learned, erase, overlay at 1/3 each, for the stream's lifetime** |
| **permanence floor** with `keep_vs_floor` | r_min on every forgetting rate, counts included (with r_min > 0, counts stay bounded and births stay possible) | **the harness's levels spanning the gap law** (for example none, 1 per week, 1 per day, 1 per hour; v7's as EH6 freezes them), equal shares; `keep_vs_floor` ½ / ½ where it acts; none chosen |
| the prior pull on means | **built in**: line (2) relaxes η toward η₀ at the learned rate. Placed beside the floor: the pull and the floor act on the same rate from opposite ends (pull off ⇒ rate 0 on means; floor ⇒ rate ≥ r_min). Not a row here; nothing drawn | — |
| `absence_clock` (`own.time`) | the Δt the forgetting sees on gap steps. γ is not reached, because no TD write crosses a gap. After a long absence every count is lighter, so new causes open more easily on return (EG2's placement fact) | raw; zero gaps train "stopped" |
| `partner_drain` (`mourn.drains`), `partner_maps`, scope | an extra decay toward η₀ on gap steps of its object. **Per partner:** one (Λ, H) pool per partner over shared (W₀, Λ₀), **his alone**. **One pool:** the lived part of the other-person rows, which also holds what his seat wrote there about her, or those rows and the context rows (counts), which also lets his causes reopen as new. Neither scope is a default. Bootstrapping is row-local, so a drain never travels into her rows through later targets | **not drawn** |
| `keep_vs_drain` | whether the drain reaches held entries | live only |
| ϑ_N (`need_acts_stored`) | the source of f^∘ on her rows; **no effect** (no generator of her own acts) | n/a |
| `need_query` | need shifts only the read's query code; never a stored code, a write, a count, a noise or an evidence weight | zero, frozen |
| `seek.forecast` / L27 | handle row: "R1-effect in EH3: w · M q at her counterfactual context; sits at `seek.forecast` / L27; not proposed, not wired." Guarded (§9.5) | — |

### 9.2 K4 readings

| Reading | Codes x̃, ā (moment and bootstrap) | Noise a_ω | Rates | O at filing; π |
|---|---|---|---|---|
| **D172** | c | c | c | full |
| **(i)** | c (indices; (i) admits his face as an index) | **c_w** (a per-moment weight) | c | his covered target rows out of O and m |
| (i), codes masked (labelled, broader than (i)) | c_w | c_w | c | as (i) |
| (i), rates masked (labelled, broader than (i)) | c | c_w | c_w | as (i) |
| **(ii-a) = (ii-b)** (no separate birth act) | c_w, for the moment's code **and the bootstrap posterior's**, since in a TD write the bootstrap selects the target | c_w | c | as (i) |
| **(iii), her targets kept** (labelled narrower than (iii) in its target half) | c_w | c_w | c_w | as (i) |
| **(iii), her targets excluded** (labelled faithful on recorded data, at a large cost: his rows lose conditioning on her context) | c_w | c_w | c_w | as (i), and her rows take no writes |

Neither form of (iii) is chosen; both are drawn within (iii)'s share and reported side by side. Strict readings are compared within the family only. A reading whose TX19 fails is reported as not implemented, never as a reading.

### 9.3 The singular evening, the keep side, hold, and G1–G5

**Dilute side.** ς on z_f, as in §9.1. The address is not capped: a diluted moment may still open a cause, but one holding capped evidence.

**Keep side (the harness's one code).**
- **Level:** the stream's running {99th, 99.9th, 99.99th} percentile of the criterion statistic per row group (higher is rarer).
- **Budget:** n ∈ {10, 30, 100} (ς = n, on the context count too) and n_k ∈ {1, 4, 16} held entries per row.
- **Criterion** (none a default): `common`, the harness's z̄²; `own`, with the form bit: **b̃**, the birth mass the trained head and the full raw target would give (the same function at every `cause_birth` level; under erase it still flags the moments the head would have opened a cause for, while the moment files by context), or **z_f**, the fresh-part statistic. EG3's "whole TD error" form is not offered here: on slow rows it measures key motion (CCEG1 EG3-S1), which is a measurement defect, not a level.
- **The joint rule:** keep is checked first; flagged moments write their raw target at ς = n; the rest take the drawn dilute level. Every combination is defined.
- **`keep.decay`:** `ages` (kept content forgets at its column's learned rate and the floor) or `exempt` (held entries take ρ = 1).
- **Hold is its own bit** (CCEG3 H3). When on, ℍ is computed by accumulated deviation |M − W₀| at the tracker's percentile **over unheld entries** per row group (EG1-m1's repair), top n_k per row; held entries take no evidence. `keep.decay` decides whether they also skip forgetting. Hold's criterion is never the keep criterion; it is labelled "broader than singular: a fixed tail share", and the share held without a keep trigger is logged. Holding exactly what a flagged moment wrote would need a provenance mask, a fourth assignment, not proposed.

**G1: "off" means no learned per-moment weight reads the moment's own size.** Every per-moment weight of moment t − 1's write (ω, hence π; α; the code; φ^TD from lived time) is a head of c_{t−1} or a clock, decided before f_t existed. At "off", ς ≡ 1. TX16 pins it. The address a reads the target: that is `cause_birth`'s coordinate, not a weight (Σ_j a_j = 1 never changes how much the moment counts). Under erase, the address is invariant too.

**G2.** No gate is overridden at "off"; evidence is conserved at every level. Nothing to set.

**G5: how size and persistence are coupled at "off" and at every level, with where a rate head or an index can see the present moment (H1).**

| `innovation_bound` \ `cause_birth` | learned | erase | overlay (scale-free) |
|---|---|---|---|
| **off** | A large misfit files apart (opens or joins another cause) with one moment's evidence; the old cause keeps its outlook. A fresh column's gain is π/(Λ₀ + π) against π/(Λ + π) in an established cause, **so a large moment persists more as its own cause** (CCEG1 EG2-m3) | Revises its context's cause in place at the certainty-weighted gain: one moment's evidence | As learned; opens more readily, at a rate that does not drift with lived time |
| **learned** | As off, with extreme moments counting less, so a cause they open is weak and fades sooner | Revises with reduced weight | As learned |
| **dilute at ℓ** | Counts at most ℓ; may open a cause holding capped evidence, which is rarely chosen and fades | Revision capped at ℓ | As learned |
| **keep** | Counts as n: the cause it files into, often a new one, becomes certain, heavily counted and returns readily; under hold, accumulated entries are also held | Counts as n in its context's cause: the kept outlook dominates that cause, and its earlier content is diluted by n | As learned, more readily apart |

Beside every cell, three routes that "off" leaves to learning, each logged and none removed:
- **Rates read the present moment.** The forgetting heads for step t + 1 come from c_t, which reads the fresh part of f_t. A rate head can learn "forget faster after an unusual frame". *Logged:* the rate response to z_f beyond its 99th percentile at "off". Masking the fresh part from rate heads is an optional labelled arm.
- **The bootstrap index reads the present moment.** q̄_t comes from c_t, so a large frame can move which causes the past moment's future is bootstrapped from, and so how long its effect persists. It is an index, not a weight (CCEG3's ruling on EG3). *Logged:* the invariance diagnostic TX18 (the write's derivative in f_t through q̄_t against the direct route), at every level.
- **The effect travels backward:** contexts that lead into a changed cause bootstrap from it on later visits.

The permanence floor acts on every cell: with r_min > 0 nothing becomes permanent and births stay possible; `keep_vs_floor` sets whether held entries escape it. **No cell is decided.** Each is the operation's own law at that setting.

### 9.4 The erasing-or-overlaying row: `cause_birth` (EH2's levels; named, not chosen)

| | **Erase** (a construction) | **Overlay** (a scale-free level) | **Learned** |
|---|---|---|---|
| α | α_floor = 10⁻⁶ in every prior and the read | A_rel · (N_t + 1): an unborn column's mass grows with what she has lived, so P(new \| equal fit) stays A_rel/(1 + A_rel) | the head's exp(ā) ≥ α_floor |
| What files a moment | **its context alone** (O = context rows): decided before its TD target is seen | context and the TD target | context and the TD target |
| What a contradicting outlook does | revises, in place, the cause its context points to | files apart (often into a new cause); the old cause keeps its outlook and certainty | either, by the learned line (Occam, α, τ, ω, prototypes, rates) |
| Exact? | yes (TX8) | a level, not a construction; its meaning no longer drifts toward erase as counts grow (CCEG3's EG2 objection) | — |
| A_rel | — | **EH2's value or grid**; if EH2 lists several, each is drawn within overlay's third. No value is chosen here | — |
| Trained | drawn, 1/3 of streams | drawn, 1/3 | drawn, 1/3 |
| Scored | every rule at this level, side by side | same | same |

- Placed beside the row: the prior-only filing arm (context filing with α learned) separates the cost of fewer births from the cost of filing without the target. It is an architecture arm, not a level.
- "Learned" is the data's answer on Seamless, not a neutral value; no level is named a default here.
- Under TD, erase means something specific: the moment's **whole discounted future** revises its context's cause in place. That is EG3-C's behaviour with content addressing and counts in place of a fixed key.
- Births per lived minute at each level are reported over the long run.

### 9.5 The `seek.forecast` guard (structural; labelled broader than "off")

- **Why.** w · M q evaluated at a counterfactual context of her own act would be one linear head: a forecast of his response used to score her act. Nothing in EH3 scores, ranks or chooses an act, and the outer loss is the likelihood of real futures.
- **The guard** (EG3's §5.4 and EG1's T46, here TX20): one door to the state (no method takes an external key, query or act code); a graph test of the consumers of M, Λ and their reads; a gradient test with a probe loss; an import lint; the handle row of §9.1.
- **Label (CCEG3's ruling):** the guard **encodes no act path at all. It is broader than `seek.forecast = off`**, whose recorded neutral form is the separable or interventional direct effect, and it is not that form. No entrant yet computes the narrower form. If the operator ever sets the switch on, that form must be computable here before "on" is wired. This is a note beside the switch, not a decision.

### 9.6 Switches with no place in EH3

`hostile.binds`, `bond.any`, `detach`, `letgo.operator`, L25, `protest.valued`, `ache.ages`, `attn.feeds`, `omission.stings`, K4b beyond conditioning, `disclose.valued`, K9/Q36, `send_snippets`, guests' templates, habit exponents. Listed so that nobody assumes they are wired. **No operator switch is decided, and no default is labelled as chosen.**

---

## 10. Ablation predictions (Principle 5; written before training)

| Removed or changed | Predicted change |
|---|---|
| EH3 → EG3-C (key corner) | 2–30-s L_pred on k ≥ 2 worse at learned and overlay, most on the recurrence slice; at erase, a small difference either way; EG3-C's bootstrap bias higher where contexts alias |
| EH3 → EG2 (lived corner) | about equal or slightly better for EG2 at 2–15 s where posteriors alias; EH3 better in the 60–120-s band and in carry beyond a minute; EG2 better at reassigning moments whose minutes diverge late |
| the square's interaction | positive on the recurrence slice at learned and overlay; near zero at erase |
| no births | the recurrence-slice margin over EG3-C shrinks toward zero; fewer live causes, each with a wider spread |
| prior-only filing | close to the erase level's numbers; the gap estimates the part of erase's cost due to the α floor |
| `lik_rows = fast` | fewer causes split by long outlook; band and carry worse; 0.5–5 s about equal |
| `lik_var = plain` | sharper, more jittery filing on slow rows; more births in stable contexts |
| `lik_temper = phi` | filing driven more by context and fast rows; closer to `lik_rows = fast` |
| `mix_var = off`, `read_noise = off` | coverage below nominal where H(q) is high or ω large |
| `score_lik = student` | fewer unconfirmed births; at "off", large moments less often persist as their own cause |
| K = 32 | pool exhaustion on long chained streams; the recurrence margin falls with stream length |
| `cause_birth`: erase vs learned vs overlay | erase: fewer live causes, a recurrence margin near the no-births arm's; overlay: more causes, each with less evidence, a constant birth rate over life |
| keep at the high level, `own` = b̃, n = 100, at learned | a moment that would open a cause makes that cause dominate its context and the contexts that lead into it |
| permanence floor none over months (live) | counts grow without bound at learned and erase; births become rare except at overlay |

---

## 11. Ingredients (cited to the X-files) and what was left out

| Ingredient | X-file (reports) | Where |
|---|---|---|
| Evidential slot memory with mass and per-coordinate precision over a joint key–value vector | X3 A1 (R77, R78, R80) | causes over context and future rows, with Λ and ñ |
| Evidence-counted conjugate write (online-EM step) | X3 B2 (R77, R78, R85) | line (2) the M-step, line (1) the E-step |
| Births at zero weight; count-only prior | X3 B13 (R119, R123, R124) | a birth is a write into an unborn column |
| A library of versions with a posterior over them | kin to X2 I6 (R38, R41), X3 A6 (R80, R81, R87) | posterior over K outlooks |
| K replicas weighted by fit, never averaged | kin to X1 S6 (R32) | the read keeps the between-cause spread |
| Predictive sufficiency | X3 D3 (R82, R88, R109) | moments grouped by their discounted futures |
| Multi-horizon prediction of both people, bootstrapped | X1 T1 (R22–R24) | lines (2), (3) |
| Occupancy forecast at several horizons (SR) | X1 R5 (R25) | M |
| A log-spaced bank of timescales | X1 S5 (R22–R26); X2 I4 (R41, R42, R46) | τ_h, learned and ordered |
| Write by innovation | X3 B1 (R123–R125) | the TD error per cause |
| Memory carrying its own uncertainty | X1 U10 (R23–R30) | Λ, Λ̃, ω |
| Learned forgetting hazards per slot | X3 B5 (R77–R81) | ρ; the distance-dependent prior |
| Elapsed-time step; presence as missing data | X3 B7, B8 | γ, ρ exact in Δt; m and O; no write across gaps |
| Bounded-influence weight | X3 B11 (R88, R89) | ς on z_f |
| One law for both people; population prior plus per-pair fast part | X3 A8; X2 I5; X3 D4 | one pool in seat order; prototypes |
| Need keys a read, never a mean | X3 D6; X2 I23 | G_need in the read query only |
| Multi-horizon likelihood, contrast, bottleneck | X3 D1–D3; X2 I31, I32 | the harness loss |
| Affect as reads of the operation | X3 C4 (R89, R112) | §12, evaluation only |

**From outside the X-files:** the CRP and the latent-cause EM loop (Gershman, Blei and Niv 2010; Gershman et al. 2017); run-length recursion and conjugate statistics (Adams and MacKay 2007); training through a changepoint posterior (MOCA); TD, SR and successor features (Sutton 1988; Dayan 1993; Barreto et al. 2017); Kalman TD's innovation variance (Geist and Pietquin 2010, from memory; Geerts et al. 2019); γ-models (Janner et al. 2020); nexting (Modayil, White and Sutton 2014). For comparison only: inferred successor maps (Madarasz and Behrens 2019) and situation recognition with TD (Redish et al. 2007), from their abstracts.

**From the round-EG critics:** CCEG1 join 5 (the line structure); the log-posterior form (EG2-S1); the fresh-part statistic with its switching-key test (EG3-S1); B at a lower envelope (EG3-m2); `td_evidence` (EG1-m2, EG3-m1); the scale-free overlay and the floor's levels (CCEG3); hold as its own bit (H3); the guard's label; the key route in G5 (CCEG3 EG3-S1); u, trackers and per-stream `where` (CCEG2 H2–H4).

**Left out, deliberately:**
- a carried posterior under TD (nothing to carry; one closing);
- refiling a moment once filed (a fourth assignment);
- `nstep = ring` (brings back the ring and the far-bin cut);
- the full KTD write along e_j − γq̄ (signed addresses break the hull);
- a second state beside Λ (V, A: four assignments);
- EE2's store (refused with causes);
- a transition matrix between causes, hierarchy, split and merge moves, a growing pool;
- a value, a reward, a weight vector over M, and any act scoring (Principle 6; §9.5).

---

## 12. What of the state could reach Claude (named; nothing decided)

- q^∘_t: which of her causes a moment born now belongs to, and its entropy;
- the birth mass of recent moments ("this was new to her"), and births per lived hour;
- M_t q^∘_t at a horizon: her expected course of both people, from seconds to minutes, in her body's coordinates;
- the between-cause share of the forecast's variance;
- the outlook shift M̄q̄_t − M̄q̄_{t−1}: how much the present moment changed her expectation, apart from its fresh surprise.

These drive nothing inside the operation, and §9.5's guard keeps it so. Whether any is offered to the coupling, and how, is the operator's (`send_snippets`, K9, Q36; K4 untouched). **No numbers or words are proposed for Claude's prompt, and no fixed text for Claude is proposed.**

---

## 13. Objections from the EG critics against EG2 and EG3 that carry over, each with its repair

| # | Critic | Objection (against) | Carries over? | Repair in EH3 | Where |
|---|---|---|---|---|---|
| 1 | CCEG1 EG2-S1 | the carry takes the log of a bf16 probability; NaN on underflow | **the carry does not exist under TD**; the risk returns only in the EG2 corner | line (1) computed as log_softmax in fp32, exp only for the write; the EG2 corner uses EH2's fp32 log-posterior table; TX10 with a forced 200-nat gap | §2.4; TX10, TX22 |
| 2 | CCEG1 EG2-m1 | writes follow a moving belief; earlier bins are not refiled | **vanishes**: one closing per moment, one belief over all rows | one cause per moment exactly (X1); `ctx_at` vanishes (first and last closing coincide) | Identities; TX1 |
| 3 | CCEG1 EG2-m2 | E-step and M-step use different precisions; temper by w_i | pooling vanishes (w = 1, one writer per seat); the φ^TD difference between E and M is new | stated as deliberate (per-moment filing vs tempered accumulation); `lik_temper = phi` arm under rule 5 | §8.3 risk 3; §2.1 |
| 4 | CCEG1 EG2-m3 | filing reads the moment's size at "off" (G5) | yes | in the G5 table, with the effective-gain log against z_f at "off" | §9.3 |
| 5 | CCEG2 EG2-S1 | the nesting C2 cannot pass bit for bit through a bf16 table | yes, for the key corner | bypass under `lik = off` (prior probabilities used directly); the EG3-C corner calls `slot_C` itself | §2.4; TX21 |
| 6 | CCEG2 H1, EG2-m1 | far-bin gradient cut on weights and the carried posterior | **vanishes**: write one frame later; 1 in 600 writes crosses a chunk boundary | — | §2.4 notes |
| 7 | CCEG2 H2 | trackers unspecified | yes | EH1/EH6's tracker class, reset, warm-up, parity (TX23) | where-list; TX23 |
| 8 | CCEG2 H3 | u layouts do not meet | yes | v6/v7 `OperatorRows`; hosted codes only | §2.2; TX24 |
| 9 | CCEG2 H4 | Python branch on a per-stream row | yes | per-stream `where` only | §2.4 |
| 10 | CCEG2 H5 | long-run memory with the K4 phase | yes, smaller | checkpoints every 10 steps at L = 1,200 by default (≈ 12–15 GB) | §3.3 |
| 11 | CCEG2 EG2-m4 | the α head trains on a third of streams | yes | α-head gradient norm logged per `cause_birth` level; the ½-share gate run if births are near zero | §5.2 |
| 12 | CCEG3 EG2-S1 | overlay at a fixed A drifts toward erase as counts grow | yes | α = A_rel·(N + 1); erase labelled a construction and overlay a level; births per lived minute per level over the long run | §9.4; TX7 |
| 13 | CCEG3 H2 | the floor's levels lean toward "none" | yes | the harness's levels spanning the gap law, equal shares, none chosen; the prior-pull fact beside the row | §9.1 |
| 14 | CCEG3 H1 | rate heads see the present moment at "off" | yes | written in the G5 table; logged; masking a labelled arm | §9.3 |
| 15 | CCEG3 H3 | hold tied to `exempt` | yes | hold its own bit, tracker over unheld entries | §9.3; TX24 |
| 16 | CCEG3 EG2-m3 | the own keep statistic reads a different object under erase | yes | b̃ the same function at every level, and the row says what it flags under erase | §9.3; TX25 |
| 17 | CCEG1 EG3-S1 | on slow rows the TD error is outlook shift, so the statistic measures key jitter; T17 uses a constant key | yes, and it touches filing too | ς and keep read z_f (fresh part, per-frame scale, at the mixture's forecast); TX17′ on switching causes; the outlook-shift share as a gate log; for filing, the per-hypothesis Λ̃ and the `lik_rows = fast` arm | where-list; TX17, TX17′; §2.1 |
| 18 | CCEG1 EG3-m1, EG1-m2; CCEG2 EG3-S1 | two td-C interfaces and clocks; test names collide | yes | EH1's one `td_evidence` with φ^TD and the rate test (TX11); tests named TX | Objects; §2.6 |
| 19 | CCEG1 EG3-m2 | B(τ) a function of τ only; the decoder can only add variance | yes | B initialised at the lower envelope of s(τ); PIT and coverage per horizon at the gate | where-list; §5.2 |
| 20 | CCEG1 EG3-m3, EG4-S1 | the volatility bracket centred only at "off" | **no squared statistic accumulates here** (no A, no V) | stated in the harness entry; ς multiplies evidence only | §6 |
| 21 | CCEG2 H7 | band training in both of EG3's pairs; N1 cannot share | partly | EH3 trains the band; the EG3-C corner is band-trained in EH4's pair; EG2 is not, and the 2–30-s comparison with it is labelled, with the band-off gate run | §5.4 rule 2 |
| 22 | CCEG2 EG3-m3 | `nstep = ring` brings the far-bin cut back | yes | not offered | §2.1 |
| 23 | CCEG3 EG3-S1 | the key route is absent from G5 | yes, as the bootstrap posterior's route | in the G5 table, with the invariance diagnostic TX18 at every level | §9.3 |
| 24 | CCEG3 EG3-m1 | the guard is broader than "off" | yes | labelled "encodes no act path; broader than off; not the record's direct-effect form" | §9.5; TX20 |
| 25 | CCEG3 EG3-m2 | K4 write shares (0.25, 0.25, 0.5) | yes | (0.4, 0.2, 0.4) | §5.1; §9.1 |
| 26 | CCEG3 (EG4 ruling, applied) | a robust form at "off" is a bound on one moment | yes, for `score_lik = student` | Gaussian filing at every level; student a labelled gate arm, never substituted at "off" by a trigger | §2.1 |
| 27 | CCEG2 EG3-m2 | the averager is a full run with seeds | not applicable (no averager here) | — | — |
| 28 | Report 132 | the join must be three lines and one cause per moment by construction | — | three display lines, one recurrence; X1; TX1 | top |

---

## 14. Joins and special cases

- **EH3 as EG1's (cause, td, discounts, posterior):** one more supported combination, behind the interface, with TX1–TX26.
- **The square:** EE1-C/slot ⊂ {EG2, EG3-C} ⊂ EH3 by flags (§ Nestings), so every comparison is between neighbours on one code base.
- **SR-Dyna with the store** (EG3 §12): refused here, because cause with the store is a fourth assignment.
- **Cause × td × vol** (changeability per cause outlook): refused (four assignments).
- **EH3 with EG5's window:** not proposed (EG5 is a different family; its n beside Λ would be a fourth state).

## 15. What remains open (own objections, each with a repair or a stated limit)

1. **Does slow-row filing help or hurt?** It may be the join's gain (§8.1 item 3) or its risk (§8.3 item 1). *Repair:* `lik_rows`, `lik_var` and `lik_temper` under rule 5, at every level.
2. **A_rel** is EH2's. If EH2 gives a grid, its values are drawn inside overlay's third; nothing is chosen here.
3. **The exact z_f form is EH4's.** This file writes it at the mixture's forecast with the fastest row's per-frame scale. If EH4 freezes another per-frame scale, the mapping is one where-list item, and TX17′ stays.
4. **The interfaces [F1]–[F4]** are assumed of EH1, EH2 and EH4, written in parallel. *Repair:* a mapping table; no line depends on them.
5. **The first-wave place** of this arm (≈ 14 GPU-hours with corners shared) is for EH6's re-pricing and the critics.

---

## 16. Sources

- **Relied on as the parents read them:** Gershman, Blei and Niv 2010; Gershman, Monfils, Norman and Niv 2017; Adams and MacKay 2007; Harrison et al. 2020 (MOCA) (as EG2 and EF4 report them); Sutton 1988; Dayan 1993; Barreto et al. 2017; Janner, Mordatch and Levine 2020; Fedus et al. 2019; Geerts, Stachenfeld and Burgess 2019; Modayil, White and Sutton 2014 (as EG3 and EF6 report them).
- **From memory, not re-read:** Geist and Pietquin 2010 (Kalman TD's regressor); Sutton et al. 2011 (Horde); Stachenfeld, Botvinick and Gershman 2017 (successor-representation structure), named only as kin of §8.1 item 3.
- **Checked on the web this round, abstracts only:** Madarasz and Behrens, "Better Transfer Learning with Inferred Successor Maps", NeurIPS 2019 (arXiv 1906.07663); Redish, Jensen, Johnson and Kurth-Nelson, "Reconciling reinforcement learning models with behavioral extinction and renewal", Psychological Review 114(3): 784–805, 2007 (PMID 17638506).
- **Private checks:** /tmp/claude-0/EH3/len_cceg1.py, lines.md, lines2.md (token counts), chk.py (algebra), count.py (parameters and cost). Algebra and counts, not evidence.

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
