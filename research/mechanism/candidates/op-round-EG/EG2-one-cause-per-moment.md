# EG2: one cause per moment, neutral at erasing or overlaying

**Count first.** Three equations: three display lines, three assignments. Line (1) assigns a moment's cause posterior, now carried across that moment's bins in a per-moment table. Line (2) assigns η = (Λ, H) by one rule on a stacked state. Line (3) is the read.
- **Counting convention:** CCEB1's, as kept by CCEF1, with CCEF1's round-EF clarification: a line counts once if it is one rule (one gate, one input map) on a stacked state. Tokens are counted in EE1's convention (one token per symbol), with EF4's own token script applied unchanged to both files (/tmp/claude-0/EG2/len.py).
- **Against EF4 (the parent): longer, by about 9 %** (135 tokens against 124). With the read's q written out in both files, it is 146 against 135 (+8 %).
  - Line (1) grows from 37 to 47 tokens: the carried prior and its initial condition.
  - Line (2) grows by one token (the sum over closing moments).
  - Line (3) is the same length (Λ̃ replaces Λ).
- **Against EE1-C/slot** (104 tokens, the shortest earlier design that covers the same ground): +30 %.

## The three equations

Seats r ∈ {∘ her, • him}. Moment i is born at the processed step whose context c_i it carries. Its bins h = 0…6 close later, at EE1's edges (0.1, 0.5, 1, 2, 5, 15, 60 s). 𝒞^r_{t,h} is the set of moments (at most C_max = 4) whose bin h closes at step t in seat r. The state is η = (Λ, H), with H = Λ ⊙ M, each ℝ^{P′×K}: K = 128 causes (columns); P′ = 910 future rows + D = 64 context rows.

$$
\textbf{(1) cause}\qquad a^r_{i,h}\;=\;\operatorname{softmax}_j\!\Big(\log a^r_{i,h-1,j}\;-\;\tfrac12\textstyle\sum_{p}O^r_{i,h,p}\big[\tilde\Lambda_{pj}\,(y^r_{i,h,p}-M_{pj})^2-\log\tilde\Lambda_{pj}\big]\Big),\qquad a^r_{i,-1,j}=\tilde n_j+\tfrac{\alpha_i}{K}
$$

$$
\textbf{(2) write}\qquad \eta_t\;=\;\rho_t\odot\eta_{t-1}+(1-\rho_t)\odot\eta_0\;+\;\textstyle\sum_{r}\sum_{h}\sum_{i\in\mathcal C^r_{t,h}}\big(\pi^r_{i,h}\odot(\mathbf 1,\;y^r_{i,h})\big)\otimes a^r_{i,h}
$$

$$
\textbf{(3) read}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=\Big(L G_\tau M_tq^r_t,\;(LG_\tau)^{\odot2}\big[(\tilde\Lambda_t^{\odot-1}+M_t^{\odot2})\,q^r_t-(M_tq^r_t)^{\odot2}\big]\Big)\oplus D_\theta\Big(\mathrm{VIB}\big(\Pi[M_tq^r_t;\,\tilde\Lambda_t^{\odot-1}q^r_t;\,M_t^{\odot2}q^r_t;\,c^r_t]\big),\kappa_t,\varphi(\tau)\Big),\quad q^r_t=a^r_{t,0}\big|_{O=O_{\rm ctx}}
$$

- **(1)** is the latent-cause posterior of **one moment**. It is updated each time one of the moment's bins closes: the previous posterior is the prior, and the newly lived bin is the evidence. At the moment's first closing, the prior is the finite Chinese-restaurant prior over the pool (lived counts ñ plus a learned new-cause mass α_i/K). This is CCEF1's repair EF4-S1 written into the line. A moment now has one cause across its whole minute, held as a belief that sharpens as the minute is lived.
- **(2)** is the M-step: forgetting toward the population, then the conjugate write. Each closing moment writes its own bin with its **own** posterior. Under `closing = pool`, the moments closing together share the pooled target and evidence (π_{i,h} = w_i π̄_h, y_{i,h} = ȳ_h). Then line (2) writes Σ_i w_i a_{i,h}, the responsibilities pooled per closing (CCEF1 EF4-m1).
- **(3)** is the predictive mixture for a moment born now, given only its context: line (1) at h = 0 with the context rows observed. Its spread is the mixture's total variance, **with the observation noise inside each cause** (Λ̃⁻¹ = Λ⁻¹ + ω; CCEF1 EF4-m2).

---

Designer EG2, round EG, 2026-12-21. Slot (op-round-EG/00-brief.md, EG2 row): **one cause per moment, neutral at erasing or overlaying**, deepening EF4. It covers:
- the sequential prior carried in the ring (CCEF1 EF4-S1), with responsibilities pooled per closing;
- `cause_birth`'s erase side made reachable: erase also files by context alone, with an α floor. The row is drawn in training, and every level is scored (CCEF3 S1);
- a capacity log;
- the design written inside EF1's modules, as `second = cause`;
- the η count stated for a ruling;
- the paired long run booked in the first wave (CCEF2);
- CCEF3's G1–G5 applied.

**Read:**
- the EG brief;
- problem-core-operation.md (both decisions, especially the last section, 2026-12-21);
- brief.md (Goal, Principles);
- the summary of report.md, the open list with its context notes for rounds EA–EF, and Report 131;
- critic-CCEF1, CCEF2 and CCEF3 in full where they concern EF4, G1–G5, F1–F8, the K4 readings and the slots;
- EF4 in full;
- EF1 in full (equations, where-list, modules, flags, rows, forward pass, tests, budget, configuration table);
- EF3 §3.1, §3.2 and §3.7, for v5's draws and keep code;
- training/data/README.md, for the file list only. Shapes are EE1's and EF1's, which cite loader.py.

No data was opened. Nothing was trained, simulated or run on data.

**Primary sources.** These are as EF4 read them in the original; they were not reread for this file, and the provenance check of CCEF3 §10 found them consistent:
- Gershman, Blei and Niv 2010 (Psychological Review 117(1), eq. 1–2; the CRP over causes; the α = 0 lesion);
- Gershman, Monfils, Norman and Niv 2017 (eLife 6:e23763; the time-sensitive CRP, the EM loop, and how the size of an error decides between modifying a cause and opening one);
- Adams and MacKay 2007 (arXiv 0710.3742; the run-length recursion as message passing, conjugate sufficient statistics, pruning the tail below 10⁻⁴);
- Harrison et al. 2020 (MOCA, arXiv 1912.08866; training end to end through a changepoint posterior);
- Lee et al. 2020 (CN-DPM, arXiv 2001.00689, abstract).

The finite symmetric-Dirichlet reading of the prior (Neal 2000; Ishwaran and Zarepour 2002) and the distance-dependent CRP (Blei and Frazier 2011) are cited as CCEF1 cites them. They were not reread here.

**Private checks** (/tmp/claude-0/EG2/; not evidence; the text derives what each one confirms):
- chk.py:
  1. carrying the posterior bin by bin equals the joint posterior that one cause produced all of the moment's bins, with the cause states held fixed (2,000 cases, 1.8·10⁻¹⁵);
  2. with the likelihood off and EE1's sparsemax key as the prior, the carried posterior equals the key at every bin, and zeros stay zeros (1.2·10⁻¹⁵);
  3. pooled responsibilities equal EE1's pooled keys, and evidence is conserved (2·10⁻¹⁵);
  4. **carrying only the top 8 causes (CCEF1's sparse suggestion) can lose a cause that later bins favour.** Under random per-bin log-likelihoods, the median total-variation error is 0.07 and the 95th percentile 0.99. So the carry here is dense (§1.2);
  5. the read variance with ω equals the law of total variance of the predictive mixture;
  6. the harmonic pool of ω reproduces the pooled evidence;
  7. under erase, the carried posterior equals its first value at every bin;
  8. log(K/α_floor) = 18.7 nats.
- len.py: token counts, with EF4's own script. count.py: parameters and state.

### The objects

- **M = H ⊘ Λ** is the map (EE1's). **Λ** is its certainty per association (EE1's setting C). W₀, Λ₀ ∈ ℝ^{P′×K} are trained population parameters, and η₀ = (Λ₀, Λ₀ ⊙ W₀). Column j of (W₀, Λ₀) is a learned **prototype**. The prior is a **finite Dirichlet mixture with learned prototypes**, not exchangeable draws from one base measure (CCEF1 EF4-m3; stated in the identities). The state is **stored as (M, Λ)**, EF1's layout (Z = Λ). Line (2) is evaluated in natural form inside `cause_write` and converted back. This is a change of coordinates, not of rule (test C1).
- **Rows.** EF1's 910 future rows, [o, h, c] = person in seat order × bin × 65 live channels, unchanged. Appended to them are **D = 64 context rows**, which hold the codes of the moments filed into each cause (EF4). P′ = 974.
- **The birth record of moment i** (written once, at its birth, into EF1's block ring at the moment's global index): the code x̃_i = LN(W_x c_i) ∈ ℝ^{64}, the new-cause logit ā_i ∈ ℝ, and the observation-noise logits a_{ω,i} ∈ ℝ^{14} (one per future row group).
  - All three are heads of the context c_i of the moment's own step. c_i has seen nothing of the moment's future: its bin 0 is the next frame.
  - **So every per-moment weight is decided before the moment is seen** (CCEF3 G1; §8.3).
  - Which context, c or c_w, each field comes from under each K4 reading is in §8.2.
- **The cause table** (the carry of line (1)): post ∈ [0, 1]^{R×2×K}, R = 640 positions at 100 ms, bf16. Row (i mod R, r) holds a^r_{i,h} after moment i's latest closing. It is indexed by the same global moment index EF1's schedule already emits (`pos`), so **no new pointer is needed** (§1.2).
- **The observation of a closing** (moment i, seat r, bin h): y^r_{i,h} ∈ ℝ^{P′}.
  - On the 130 bin-h rows it is the lived target. Under `pool`, that is the pooled Ȳ^r_h of the moments closing together (EE1 §1.5, lived-time shares w_i). Under `split`, it is the moment's own.
  - Under keep, flagged moments use unclipped targets (§8.3).
  - At bin 0 (or at the last closing, under `ctx_at = last`) it is also x̃_i on the context rows. It is 0 elsewhere.
- **O, the weighted mask of line (1)**, ∈ [0, ∞)^{P′}:
  - on the bin-h rows: presence m (with the K4 masks of §8.2) ⊘ a learned temperature τ_{y,g} per row group;
  - on the context rows, at bin 0 only: 1/τ_c;
  - 0 elsewhere.
  - **Under `cause_birth = erase`, O is the context rows at bin 0 and 0 at every bin h ≥ 1** (§8.4).
  - At the read, O_ctx is the context rows at 1/τ_c.
  - **No closing ever scores against its own evidence.** Bin h's rows are written by moment i only at this closing, and the context rows are scored only at bin 0, before moment i has written them. Test C19.
- **Λ̃ = (Λ̄^{⊙−1} + ω̄)^{⊙−1}**, the predictive precision of each association for the closing writer.
  - ω̄ is the harmonic pool, weighted by w_i, of the closing moments' noises: ω_{i,p} = max(ω_min, softplus(a_{ω,i,g(p)} + b_{ω,p})) on future rows.
  - The context rows carry a static learned noise ω_ctx,p = softplus(b_{ω,p}), so that ñ counts lived seconds exactly (below).
  - At the read, Λ̃_t uses ω_t, the noise of a moment born now (the present context's head).
- **ñ_j = (1/D) Σ_{p∈ctx} ω_ctx,p (Λ_pj − Λ₀_pj)₊**, the lived seconds filed into cause j. Each moment adds ς · w_i · ΔT₀ / 1 s on the context rows, spread over causes by a_{i,0}. The count decays by the same forgetting as everything else. With a learned kernel, this makes the CRP **distance-dependent** (Blei and Frazier 2011, as CCEF1 reads it; Gershman et al. 2017 fixed the kernel at 1/Δτ).
- **α_i**, the new-cause mass in lived seconds, depends on `cause_birth` (§8.4):
  - learned: exp(ā_i) ≥ α_floor = 10⁻⁶;
  - erase: α_floor;
  - overlay at A: A.
  - The operator's value **replaces** the head and never multiplies it. α enters only the initial prior of line (1) and the read's prior.
- **π^r_{i,h} ∈ ℝ^{P′}**, the evidence per row:
  - on bin-h rows: π = s · m · φ_h · w_i · ς_{i,h} / ω̄, where φ_h = min(1, ΔT_h/w_h) is EF1's evidence clock, ς is EF1's singular-evening factor (override semantics; keep first; §8.3) and s is the operator's write factors (applied once, in m);
  - on the context rows at bin 0: π = ς_{i,0} · w_i · ΔT₀ / (1 s · ω_ctx);
  - 0 elsewhere.
- **ρ_t = exp(−Δt^{clock} r)**, with r = r_min + softplus(a^{row}_g + a^{slot}_j + b_{ρ,p}). The drain on its object is added on gap steps. This is EF1-C's forgetting, with its surprise feed off in the main arm (`surprise_feed` is an arm). Rates come from c_t, carried for the next step. They are forgetting rates, not per-moment weights (CCEE3's ruling on "weight" under K4 (i)).
- **(1, y) ⊗ a** places π ⊙ 1 into the Λ half and π ⊙ y into the H half, each spread over causes by a ∈ Δ^{K−1}.
- **q^r_t**: line (1) at h = 0 for a moment born now, with O = O_ctx, observation x̂_t = x̃_t + G_need d_t (need shifts only the read query; X3 D6; zero and frozen on Seamless), prior ñ + α_t/K, and ω_t.

### Where-list (one named primitive or head each)

- **Context:** c^r_t = MLP_θ(LN(x^r_t)), a stated MLP 506 → 640 → 512 (GELU), deterministic.
  - x^r_t has 506 inputs:
    - both embeddings e (256);
    - the bin-0 innovation of both people for the moment closing bin 0 this step, against that moment's **pre-outcome** posterior, times m (130);
    - the prior read P_m(LN(M̄ q_{t−1})) (64);
    - 17 summaries: 14 row-group log within-cause variances at q_{t−1}, the log between-cause variance, H(q_{t−1}), and the last closing's birth mass;
    - κ (6);
    - u (32: EF1's 29 codes plus the `cause_birth` one-hot, 3);
    - the role bit (1).
  - The write context c_w is EF1's: the same MLP and heads on x_w, with his K4-covered groups removed.
- **Heads of c:** the code W_x (64, LayerNormed); the new-cause logit ā (1); the noise logits a_ω (14); the forgetting heads a^{slot} (128) and a^{row} (15).
- **Temperatures** τ_{y,g} (14 row groups) and τ_c: softplus of learned scalars.
- **The pre-outcome posterior â_{i,h}**, the moment's forecast of bin h as it stood when the bin opened: softmax(log a_{i,−1} − ½ Σ_ctx …) at h = 0 (prior plus context), and a_{i,h−1} at h ≥ 1. It is the part of line (1) before the bin's futures are added.
- **Normalised surprise** ε̃² = (ȳ − M̄ â)² / (â · Λ̄^{⊙−1} + ω̄) per row, against her own forecast before the outcome (as EF1's ε̃ is against a key fixed before the outcome).
- **ς:** EF1's `singular.py` in full (off; learned, the predictive Student-t weight with ν > 1; dilute at ℓ, the Huber factor in rsqrt form; keep at a percentile level with budget n). The keep check comes first, so keep and dilute are defined together (§8.3).
- **b̃_{i,h}, the own keep statistic** (no gradient): the birth mass that the trained head and this bin's full outcome would give, Σ_j a°_j (α°_i/K)/(ñ_j + α°_i/K), where a° = softmax(log(ñ + α°_i/K) + the bin's full log-likelihood) and α°_i = exp(ā_i). It is **the same function at every `cause_birth` level** (CCEF3 EF4-m1; §8.3).
- **Hold** (only under `keep.decay = exempt`): EF1's `hold.py` mask ℍ, per row with top-n_k. Its level is a per-stream percentile of |M − W₀| per row group (CCEF3 EF1-S1's repair). Held entries take ρ = 1 and no evidence.

**Standard primitives used by name:** matrix products and einsums; softmax over the K causes; log, exp, softplus; LayerNorm; one stated MLP; elementwise reciprocal, square, max and min; the harmonic mean; EF1's predictive Student-t weight and Huber factor (as named there); the fixed overlap map G_τ; VIB and the decoder (the harness's); EF1's block ring and a circular table (the cause table), each used as attention uses its KV cache; top-k and rank (in EF1's hold, only when drawn). Nothing else.

### Honest count, for a ruling

- **Three display lines and three assignments:** a (line 1, now carried in a table across the moment's bins), η (line 2), and the read (line 3).
  - M = H ⊘ Λ, Λ̃, ñ, â, ε̃ and b̃ are reads of η and of line (1), listed above.
  - The initial condition a_{i,−1} = ñ + α_i/K is the start of line (1)'s recurrence, as an SSM's initial state is part of its one line. It is not a second rule.
- **What changed in the count since EF4.** In EF4, line (1) was a function evaluated afresh at each closing. Here it is a **recurrence over the bins of one moment**, so its output is stored (in the cause table) between closings.
  - It is still one rule: one softmax of the stored log-posterior plus one log-likelihood.
  - Its storage is a ring buffer, a primitive, as EE1's ring stores key logits. CCEF1 already proposed this repair as "no line added".
  - **The count stays 3. A critic who counts each stored quantity as an equation counts a (table), η and the read: still 3.**
- **η = (Λ, H) (the ruling asked).** Line (2) assigns two halves of one stacked tensor by **one** linear recurrence: one forgetting factor ρ, one input map π ⊙ (1, y), one responsibility.
  - This is the device of linear attention's appended normaliser ([S; z] updated by [v; 1]kᵀ). CCEF1 ruled it one equation, and CCEF2 and CCEF3 concurred.
  - Nothing in line (2) changed except the sum over closing moments, which is the same rule applied per writer.
  - **The ruling asked is the same as in round EF, unchanged:** one rule on a stacked natural-parameter state is one equation. If a critic counted the halves separately, EE1-C/slot would count 3 by the same rule, and the token comparison against 104 would be unchanged.
- **Length:** 135 against EF4's 124 (+9 %), all in line (1); with q written out in both, +8 %. Against EE1-C/slot: +30 %.
- **The where-list:**
  - **Leaves:** EF4's `alpha_scope` (α is the moment's, always); `resp_map` (the EE1 nesting now enters as a prior, below); `ctx_share`.
  - **Gains:** the birth record's noise logits; the cause table; â; b̃.

### Identities (each pinned by a test, §2.7)

- **One cause per moment, exactly in the filter's sense (C15).** If the cause states do not change between a moment's closings, the carried posterior after bin h equals softmax(log prior + Σ_{h′≤h} ℓ_{i,h′}): the posterior that **one** cause produced the moment's context and all its lived bins (chk.py 1).
  - With the states changing between closings, it is assumed-density filtering, the online E-step of Gershman et al. 2017.
  - Earlier bins were written with the posterior available when they closed and are not refiled. This is stated in §7.2.
- **The bins of one moment are scored on disjoint rows (C19).** Bin h's likelihood uses only bin-h future rows, which moment i has not yet written. Its context rows are scored only at bin 0, before moment i writes them. So the carried product never counts the moment's own evidence twice.
- **Line (2) in natural parameters equals EF1's (1C/slot) + (2C/slot)** with the address replaced by the responsibility, forgetting included (C1; EF4's chk.py, 1.8·10⁻¹⁵).
- **The EE1-C/slot nesting at C_max = 4 (C2).** Set `prior = key` (a_{i,−1} = sparsemax(ℓ_i/T) from EE1's stored key logits), `lik = off`, `count_prior = off`, D = 0. Then a_{i,h} = a_{i,−1} at every h, because softmax(log a) = a for a probability vector, zeros included (chk.py 2). Line (2) writes Σ_i w_i sparsemax(ℓ_i/T) ⊗ π̄(1, ȳ), which is EE1's pooled step (chk.py 3). **Exact with any number of closings per bin** (CCEF1 EF4-m1).
- **Evidence is conserved (C6).** Σ_j a_{i,h,j} = 1, so each closing adds exactly π to each row's total certainty across causes, however it is split. Under hold, held entries take none, so the sum is ≤ π.
- **Hull bound (C5).** Every M_pj is the information-weighted mean of W₀_pj and the targets filed into it.
- **The prior.** At equal fit, P(new) = α(K_free/K)/(N + α). This is the finite symmetric-Dirichlet truncation of the DP, with learned prototypes, and tends to Gershman, Blei and Niv's CRP as K → ∞ (C3).
- **Birth mass.** b_{i,h} = Σ_j a_{i,h,j}(α_i/K)/(ñ_j + α_i/K) ∈ [0, 1] is the posterior mass on an unborn cause. With the carry, **b can rise late:** a moment that looked familiar at 0.1 s can turn out new by 15 s.
- **Occam from the normaliser.** −log Λ̃ rewards a certain cause whose forecast fits and penalises a broad one. Small errors revise the held cause, and large ones open another. Between them lies a "sweet spot" whose position is learned (α, τ, ω, Λ₀, W₀, rates), not set.
- **The read is the mixture's posterior predictive for a new moment (C4):** σ² = Σ_j q_j(Λ̃_j⁻¹) + Σ_j q_j(M_j − μ)², the law of total variance with the observation noise inside each cause (chk.py 5).
- **Erase is exact (C17).** Under `cause_birth = erase`, O = context rows at bin 0 and 0 thereafter, so a_{i,h} = a_{i,0} for every h (chk.py 7). a_{i,0} is a function of the moment's code and the state before its future, so **the address is decided before the moment is seen**, which is what "erase" means in every erase-only entrant (EE1's key is fixed by c). An empty column must beat a cause holding one lived second by log(K/α_floor) ≈ 18.7 nats on context alone.
- **A gap is one step (C7).** π = 0 on gap steps; forgetting composes. In-flight moments whose bins fall inside a gap are dropped, as EF1 drops windows cut at an interaction's end.

### Nestings, exact by flags

| Arm | Flags | What it is |
|---|---|---|
| **EE1-C/slot** | `prior = key`, `lik = off`, `count_prior = off`, `ctx_rows = 0` | EE1's setting C, slot form, at any C_max (C2) |
| **EF4 (per-bin filing)** | `cause_per = bin`: each bin starts from a_{i,−1} instead of a_{i,h−1}, and bins h ≥ 1 take the pooled code on the context rows as EF4 did | EF4 as written, with pooled responsibilities; the comparison for CCEF1's S1 |
| **no births** (Gershman, Blei and Niv's α = 0 lesion, as an architecture) | α head replaced by α_floor; outcome term on | content and outcome choose among held causes only |
| **prior-only filing** | `resp_input = context` with the learned α | content addressing with counts and context births, filed by context alone; this is **the erase level with α learned**, reported beside it (§8.4) |
| **no between-cause spread** | `mix_var = off` | σ² from Λ̃⁻¹q only |
| **split closings** | `closing = split` (EF1's flag) | each closing moment writes its own Y_i with its own a_i; exact one cause per moment under jitter |

---

## In words

- She keeps a pool of 128 causes. Each holds what she has lived under it: the codes of the moments it produced, what followed them for both people over the next minute, how sure she is of each entry, and how much lived time it has explained.
- **A moment now belongs to one cause for its whole minute.** When its first tenth of a second is lived, she asks which cause produced it, weighing each cause's lived time and a small mass for "none of these" against how well it fits. That answer becomes her prior for the moment's next window. As each later window is lived, the belief sharpens, or moves.
- What followed is written into causes in proportion to that belief. A future that contradicts a firm cause can be filed apart, and the old association stays as it was.
- To forecast, she asks the same question of a moment born now, with only its context known, and reads the mixture of her causes' futures, including the noise within each and their disagreement.
- Whether a contradiction is filed apart or revises in place is a line the operation learns, and the operator can set it to either side or leave it learned. Each side is trained.
- Nothing names a cause, a situation or an emotion.

---

## 1. Inside EF1's code base: `second = cause`

EF1 §1 is kept: the layout, the bins and widths, the channels and groups, K, the pooled closing rule (C_max = 4, lived-time shares), the precomputed closing schedule and `lived` targets, G_τ, the H1 path, and the ring of fixed blocks. Three additions follow, each with its reason.

### 1.1 Layout: context rows

`layout.py` gains `ctx_rows ∈ {64, 32, 0}`. P′ = 910 + D. Under `second = cause`, M and Z = Λ are [n_m, 974, K]. W₀, Λ₀ and b_ρ, b_ω gain D rows. At D = 0 with `prior = key`, the layout is EF1's (C2).

### 1.2 The cause table (the carry of line (1))

- **What it holds:** for each in-flight moment and seat, the posterior after its latest closing. Shape [B, R = 640, 2, K], bf16.
- **Indexing:** row i mod R, where i is the global moment index the schedule already emits as `pos`. At decimation 1, bin 6 closes 600 steps after the moment; R = 640 leaves EE1's margin for jitter.
- **Writing:** at each step, the closing moments' new posteriors are written back out of place, at up to 7 × C_max positions (one `index_put` that returns a copy). This is the same per-step copy as EF1's current-block write, ≈ 21 MB at B = 64.
- **Gradient:** attached within a chunk. Detached at chunk boundaries, as EF1's ring blocks are.
- **Why dense, not top-8:** CCEF1 suggested the top 8 causes as a cheaper carry. chk.py 4 shows that a pruned carry can lose the cause that later bins favour, which would bring back the defect this repair removes. Dense costs 164 k numbers per stream, EE1's original ring size. The cost is booked in §3.
- **Same-step chains:** under a jitter drop at decimation 3, two bins of one moment can close in the same step. The schedule then emits a chain mask [7, 4, 7, 4] (no gradient). The later bin's update adds both log-likelihoods to the earlier prior. Because both are computed on the same state M̄, this equals two sequential updates exactly (C20). Its share is logged.

### 1.3 The birth record in EF1's blocks

EF1's ring of fixed blocks stores, per moment and seat, (x̃_i, ā_i, a_{ω,i}): 79 fields in bf16, against EF1's 128 key logits. Under `prior = key` it stores EE1's key logits instead, so C2 imports EF1's own key path. Blocks older than 64 s are dropped at chunk boundaries (store off). **The store is off under `second = cause`.** Adding EE2's store to causes is the refused fourth assignment (CCEF1, CCEF3).

---

## 2. Code

### 2.1 Modules (additions to EF1's `mapfamily/`)

```
mapfamily/
  second/cause.py   birth_prior, loglik (per bin and seat; context part per moment at bin 0; O per cause_birth and K4),
                    carry (line 1 on the cause table, chains), birth_stat (b̃, no grad), evidence_cause, cause_write (line 2,
                    natural form, stored as (M, Λ)), read_resp and mix_read (line 3's q and state reads)
  ring.py           + CauseTable: circular [B,R,2,K] bf16, gather/put by global moment index, detach at chunk ends
  schedule.py       + `first` (bin 0 of the moment) and the same-step chain mask; live variant updated together (T24, C21)
  lived.py          + per-moment choice of clipped or unclipped prefix sums before pooling (flagged moments unclipped; EF1 S4)
  singular.py       + `own` statistic b̃ for `second = cause`; percentile level (v5)
  layout.py         + ctx_rows
  core.py           MapCore: `second = 'cause'` dispatches to cause_step (§2.5); checkpoint every 25 steps; logs()
  config.py         + flags of §2.2; OperatorRows + `cause_birth` (u: 29 -> 32)
  tests/            + C1-C25 (§2.7); EF1's T24, T29(c, d), T30, T31, T37 imported
```

Everything else is imported from EF1 unchanged: `forget` in setting C (whose natural form is line (2)'s first half; C1), `writers` (late writers, both seats), `singular.py`, `hold.py`, `context.py` (build_x, build_xw, LN, MLP, heads; one call per context), `keys.py` (for the EE1 nesting), and `recipe.py`.

### 2.2 Flags: arms chosen by comparison (one value per run), never by the operator

| Flag | Values (first is the run's main arm, not an operator default) | What it selects |
|---|---|---|
| `cause_per` | moment \| bin | carried prior (line 1), or EF4's per-bin filing |
| `closing` | pool \| split | EF1's flag: shared pooled target, or each closing moment its own writer and likelihood |
| `prior` | crp \| key | log(ñ + α/K), or EE1's sparsemax key (the nesting) |
| `count_prior` | on \| off | the count term of the prior |
| `lik` | on \| off | the likelihood term of line (1) |
| `resp_input` | context+outcome \| context | the prior-only-filing arm, with α learned (the operator's erase level fixes α at the floor; §8.4) |
| `ctx_rows` | 64 \| 32 \| 0 | D |
| `ctx_at` | first \| last | context rows written at bin 0 with a_{i,0}, or at the moment's last closing with its final posterior (counts lag up to 60 s; windows cut at an interaction's end never write their context) |
| `mix_var` | on \| off | the between-cause variance in line (3) |
| `read_noise` | on \| off | Λ̃ (with ω) in the read's within-cause term, or Λ (EF4's) |
| `score_lik` | gauss \| student | the log-likelihood in line (1) (filing robust to glitches) |
| `surprise_feed` | off \| on | EF1's w_g E in the rates and v_g ē in ω (off: persistent surprise is answered by filing apart) |
| `evidence_clock` | phi \| learned | EF1's |
| `maps` | one \| two | one pool for both seats, or one per seat |

### 2.3 Operator rows (configurations; drawn per stream; given to c in u ∈ ℝ^{32})

u is EF1's 29-code layout (or its successor, whichever EG1 and harness v6 freeze), with the store codes at 0, plus the **`cause_birth` one-hot (3)**. §8 gives each row, its map in EG2 and its training draw. **None has a chosen value.**

### 2.4 Tensors

**State per stream**

| Tensor | Shape | Type | Numbers |
|---|---|---|---|
| M, Λ | [974, 128] each | fp32 | 249,344 |
| cause table | [640, 2, 128] | bf16 | 163,840 |
| birth-record blocks (store off) | ≤ 3 × [600, 2, 79] | bf16 | ≤ 284,400 |
| q_{t−1} | [2, 128] | fp32 | 256 |
| rates for the next step | [15] + [128] | fp32 | 143 |

About 0.70 M numbers (≈ 1.9 MB) per stream (count.py), against EF4's 0.33 M and EF1's 0.7 M. It does not grow with the life lived.

**Per step (B streams, both seats):**
- e, e_w [B, 2, 128]; κ [B, 6]; u [B, 32]; dt, gap, reset [B];
- the schedule slice as EF1's, plus `first` [B, 7, 4] and the chain mask;
- birth records gathered [B, 7, 4, 2, 79]; carried posteriors [B, 7, 4, 2, K];
- log-likelihood ℓ: the future part [B, 7, 2, K], plus the context part per moment at bin 0 [B, 4, 2, K];
- new posteriors a [B, 7, 4, 2, K]; evidence π [B, 7, 4, 2, 2, 65] and π_ctx [B, 4, 2];
- q [B, 2, K]; the read vector r [B, 2, 848]; mu_lin, var_lin [B, 2, 2, 7, 69].

### 2.5 Forward pass (24 lines)

```python
# B streams; seats s=0 her, 1 him; rows: future (o,h,c) = 2x7x65 = 910, then context D=64 -> 974; K=128 causes; C_max=4
def cause_step(inp, sch, st, W, cfg):                                   # EF1 `second='cause'`; pure, checkpoint-safe
    st = tree_where(inp.reset, W.init_state(), st)                      # every cause unborn: M=W0, Λ=Λ0; tables zeroed
    M, Lam, blk, post, qp, rt = st                                      # M,Lam [B,974,K]; blk: EF1 Blocks; post [B,640,2,K] bf16
    u = inp.u; Tg = cfg.absence_clock(inp.dt, inp.gap, u)               # own.time: the Δt the decays see
    Hh = W.hold(M, u)                                                   # EF1 hold.py, only under keep.decay = exempt; else None
    Mb, Lb = W.forget(M, Lam, Tg, rt, inp.gap, Hh, cfg, u)              # (2), first half: EF1 forget_C (natural form, C1)
    rec = blk.gather(sch.pos)                                           # [B,7,4,2,79]: code, ā, a_ω of the closing moments
    wb = W.harm_pool(sch.w, rec.a_om)                                   # ω̄ per seat, bin, row group (harmonic, weights w)
    ll, llc = W.loglik(sch.Y, sch.m, rec.code, Mb, Lb, wb, cfg, u)      # future part [B,7,2,K]; context part at bin 0 [B,4,2,K]
    a0 = W.birth_prior(Lb, rec, cfg, u)                                 # log(ñ + α_i/K), α by cause_birth; or log sparsemax key
    lp = where(sch.first[..., None, None], a0, log(post.gather(sch.pos).float()))   # log a_{i,h-1}  [B,7,4,2,K]
    ah = softmax(lp + cfg.bin0(llc), -1)                                # â: pre-outcome forecast (prior + context at bin 0)
    a = softmax(lp + cfg.bin0(llc) + sch.chain(ll), -1)                 # (1): one cause per moment, carried  [B,7,4,2,K]
    post = post.put(sch.pos, a.to(post.dtype), valid=sch.w > 0)         # the carry, out of place
    bt = W.birth_stat(Lb, rec.na, ll, llc) if cfg.keep_own(u) else None # b̃: head α, full outcome, no grad (same at every level)
    pi, pc = W.evidence_cause(sch, wb, rec, Mb, Lb, ah, bt, cfg, u)     # s·m·φ·w·ς/ω̄; ς·w·ΔT0/ω_ctx; keep first, then level
    dL, dH = W.scatter(pi, pc, sch.Y_keep, rec.code, a, Hh)             # Σ_r Σ_h Σ_i (π ⊙ (1,y)) ⊗ a_i; held entries take none
    Lam = Lb + dL; M = (Lb * Mb + dH) / Lam                              # (2): the write, natural form, stored as (M, Λ)
    x = W.build_x(inp, Mb, Lb, qp, sch, ah, a, u)                       # [B,2,506]: EF1's build_x with the cause summaries
    hd = W.heads(W.mlp(LN(x)))                                          # c and heads: code, ā, a_ω, rates
    hw = W.heads(W.mlp(LN(W.build_xw(inp, Mb, Lb, qp, sch, u)))) if cfg.strict(u) else hd   # c_w (K4), same weights
    q = W.read_resp(M, Lam, hd, cfg, u)                                 # (3)'s q: line (1) at h=0, context only, ω_t, need query
    o, v, vw, m2 = W.mix_read(M, Lam, q, hd.a_om, cfg)                  # Mq; (Λ̃⁻¹+M²)q−(Mq)²; Λ̃⁻¹q; M²q
    r = cat(W.Pi[0](o), W.Pi[1](vw), W.Pi[2](m2), hd.c, -1)            # [B,2,848] -> harness W_z, VIB, D
    blk = blk.write(sch.head, W.birth_record(hd, hw, cfg, u))           # code, ā, a_ω at birth, each from c or c_w (§8.2)
    return (r, W.L(o), (W.L * W.L)(v)), (M, Lam, blk, post, q, W.rates(hd, hw, cfg, u))
```

**The helpers** (each one where-list item):

```python
def loglik(Y, m, code, Mb, Lb, wb, cfg, u, W):          # line (1)'s evidence term, never a [B,2,7,4,974,K] tensor
    At = W.pred_prec(Lb, wb)                            # Λ̃ per seat on future rows [B,2(s),2(o),7,65,K] (ω̄ per seat, bin)
    Oy = cfg.resp_mask(m, u) / W.tau_y                  # presence × K4 masks ⊘ temperature [B,2,2,7,65]; 0 under erase
    Mf = Mb[:, :910].view(-1, 2, 7, 65, W.K)[:, None]   # [B,1,2,7,65,K], broadcast over seats
    ll = -0.5 * (einsum('bsohc,bsohcj->bhsj', Oy * Y**2, At) - 2 * einsum('bsohc,bsohcj->bhsj', Oy * Y, At * Mf)
                 + einsum('bsohc,bsohcj->bhsj', Oy, At * Mf**2 - log(At)))          # [B,7,2,K]: per bin and seat, shared by its closings
    Ac, Mc = W.pred_prec_ctx(Lb), Mb[:, 910:]           # context rows [B,D,K]
    llc = -0.5 / W.tau_c * (einsum('bisd,bdj->bisj', code[:, 0]**2, Ac) - 2 * einsum('bisd,bdj->bisj', code[:, 0], Ac * Mc)
                            + (Ac * Mc**2 - log(Ac)).sum(1)[:, None, None])         # per moment at bin 0 [B,4,2,K]
    return ll * cfg.lik, llc * cfg.lik                  # score_lik = student swaps the Gaussian term (same shapes)

def birth_prior(Lb, rec, cfg, u, W):                    # log a_{i,-1}: the only place α enters a write  [B,7,4,2,K]
    if cfg.prior == 'key': return mlog(sparsemax(rec.code / W.T))  # EE1 nesting (C2): blocks hold EE1's key logits; mlog(0) = -1e30
    al = cfg.cause_birth_alpha(u, exp(rec.na.clamp_min(log(1e-6))))   # learned | α_floor | A: replaces, never multiplies
    return log(W.count(Lb)[:, None, None, None] * cfg.count_prior + al / W.K)

def count(L, W):                                        # ñ_j: lived seconds filed into cause j
    return (W.om_ctx[:, None] * (L[:, 910:] - W.L0[910:]).clamp_min(0)).mean(1)

def scatter(pi, pc, Y, code, a, Hh, W):                 # line (2)'s write half; each closing moment with its own a
    # pi, Y [B,7(h),4(i),2(s),2(o),65(c)] (Y per moment: unclipped where flagged); pc [B,4,2,D] at bin 0; a [B,7,4,2,K]
    dLf = einsum('bhisoc,bhisj->bohcj', pi, a).flatten(1, 3); dHf = einsum('bhisoc,bhisj->bohcj', pi * Y, a).flatten(1, 3)
    dLc = einsum('bisd,bisj->bdj', pc, a[:, 0]);  dHc = einsum('bisd,bisj->bdj', pc * code[:, 0], a[:, 0])
    dL, dH = cat(dLf, dLc, 1), cat(dHf, dHc, 1)         # [B,974,K] each
    return (dL, dH) if Hh is None else (dL * ~Hh, dH * ~Hh)   # EF1's masked address: held entries take no evidence
```

**Notes on the pass:**
- **Cost of the likelihood.** Under `pool`, the future part of the likelihood is computed once per bin and seat and shared by the moments closing together. Only their priors differ, so the per-moment cost is one softmax over K per closing. The context part is per moment at bin 0: 64 × K per moment. Under `split`, the future part is per moment (§3).
- **Gradients.** These flow through the responsibilities into the codes, the new-cause head, the noise head, the temperatures, W₀, Λ₀ and the rates, as MOCA backpropagates through its run-length belief.
  - The carried posterior is attached within a chunk and detached at chunk ends.
  - **The code enters filing only at bin 0**, one step after its moment, which is inside the chunk for 599 of 600 moments.
  - Far bins inherit the code's choice through the carry, whose gradient is cut at chunk ends (CCEF2 F3). EF1's `key_regrad = head` cannot restore this here: re-running the code head at closing would need the cause state at bin-0 time. The answer is the logged share and the long run (§5).
- **Numerical safety.** log a_{i,h−1} is −∞ only at exact zeros, which arise only under `prior = key`. There, softmax(−∞ + x) = 0 is exact (the code uses a masked log with value −1e30). log Λ̃ and 1/Λ are safe because Λ ≥ min(Λ₀, Λ_init) > 0. log(ñ + α/K) is finite because α ≥ α_floor.
- **Compilation (CCEF2 EF4-minor 3):** `torch.compile` of `cause_step` only, with CUDA graphs per checkpoint segment of 25 steps, never the 600-step unroll.

### 2.6 Initial state and initialisation

- **At a reset:** Λ = Λ₀, H = Λ₀ ⊙ W₀ (every cause unborn, ñ = 0); the tables zeroed (never read before written: `first` selects the birth prior); q_{t−1} uniform; rates from the biases.
- **W₀:** future rows at the population mean future per bin plus small noise per column; context rows as 128 random unit-norm prototype codes. **Λ₀ = 1**; ω ≈ 1 (b_ω so that softplus = 1).
- **New-cause bias:** at log α = 0 (α = 1 lived second).
- **Temperatures:** τ_{y,g} = 130/8 and τ_c = 64/8, about eight effective rows per block at the start.
- **Slot forgetting rates:** log-spaced over lifetimes of 1 s to 1 h across columns; the context rows share each column's head.

### 2.7 Unit tests (code tests, not experiments; nothing trains until all pass)

Tolerances are fp64 unless stated.

| # | Test | Pins |
|---|---|---|
| C1 | line (2) in natural form, stored as (M, Λ), equals EF1's `forget` (C) followed by `slot_C` with A → a (10⁻¹²) | natural form inside EF1 |
| C2 | `prior = key`, `lik = off`, `count_prior = off`, D = 0: 600 steps with jitter (up to 4 closings per bin) equal EF1's C/slot step bit for bit (EF1's code imported) | EE1 nesting at C_max = 4 (CCEF1 m1) |
| C3 | equal likelihoods: P(new) = α(K_free/K)/(N + α) | finite CRP prior |
| C4 | σ² of line (3) = Σ_j q_j(1/Λ_j + ω_t + (M_j − μ)²) | read with ω (CCEF1 m2) |
| C5 | 10⁵ random steps: M in [min(W₀, y), max(W₀, y)] entrywise, at every level | hull |
| C6 | Σ_j ΔΛ_pj = π_p (no hold); ≤ π_p with hold | evidence |
| C7 | a gap of Δt equals n substeps of Δt/n at held rates | gap |
| C8 | forward and every gradient finite at a reset, after a gap, at α_floor, with zero closings, zero presence, `prior = key` zeros, every singular-evening level and every `cause_birth` level | NaN guards |
| C9 | permuting causes (prototypes, biases, the a^{slot} rows, the state and the table) permutes a, q and the state and leaves every output unchanged | exchangeability given the prototypes |
| C10 | seat swap with the role bit flipped gives the same update | tied seats |
| C11 | K4 compliance: under (i), a, π and the lasting state are invariant to his covered targets, and ω is invariant to his covered inputs, while codes and ā come from c; under "(i), codes masked", codes and ā are also invariant to his covered inputs; under (ii), every birth field is invariant to his covered inputs; under both forms of (iii), every write quantity is (rates included), with "(iii), her targets excluded" also invariant to her rows' targets | K4 rows (§8.2) |
| C12 | checkpointed and plain chunk forwards give identical states and gradients | pure step |
| C13 | b and b̃ lie in [0, 1], and both equal 1 on a fresh state | birth mass |
| C14 | leak test, as EF1's, with the birth records and the table | H3 |
| C15 | with cause states frozen between closings, the carried posterior after bin h equals softmax(log prior + Σ_{h′≤h} ℓ_{h′}) | one cause per moment (CCEF1 S1) |
| C16 | `lik = off` at h ≥ 1: a_{i,h} = a_{i,0} for every h | the carry is a prior, not a new choice |
| C17 | `cause_birth = erase`: a_{i,h} is invariant to every future target of the moment and equals a_{i,0}; α ≡ α_floor in every prior, write and read | erase reachable (CCEF3 S1) |
| C18 | **G1 invariance at `innovation_bound = off`:** perturbing a closing's own target leaves π_{i,h} (every row), ω_i, ς ≡ 1 and Σ_j ΔΛ_pj unchanged, and the moment's stored code and ā unchanged; under erase, a_{i,h} is unchanged too | "off" (CCEF3 G1) |
| C19 | the rows scored at closing (i, h) received no evidence from moment i before that closing | no self-scoring |
| C20 | a same-step chain (two bins of one moment in one step) equals two sequential updates on the same M̄ | chains |
| C21 | live step-by-step scheduler, trailing sums and cause table reproduce the precomputed schedule, the `first` and chain masks, and every carried posterior bit for bit (EF1's T24 extended) | live parity (CCEF2) |
| C22 | at `learned`, `erase` and `overlay at A`, the operator's α replaces the head (the gradient to the ā head is zero at erase and overlay) | override semantics |
| C23 | b̃ is the same function of (state, head, outcome) at every `cause_birth` level | one keep statistic (CCEF3 m1) |
| C24 | **structural guard at `seek.forecast`:** no module outside the decoder consumes a linear functional of M or Λ, and no gradient reaches the codes from any act-selection or draft-scoring path (none exists) | the switch's "off" holds by construction (CCEF3 §7.5, applied here) |
| C25 | shape asserts in every helper at B ∈ {1, 3}, n_m ∈ {1, 2}, `closing` ∈ {pool, split} | no silent broadcast (EF1 T30) |

EF1's T29(c, d) (slot hull with hold; held entries unchanged), T31 (K4 compliance of c_w) and T37 (blocks under checkpointing) are imported as they stand.

---

## 3. Shapes, parameters, cost

### Parameters (P′ = 974, K = 128, D = 64, c = 512; count.py)

| Parameter | Shape | Count |
|---|---|---|
| W₀ | 974 × 128 | 124,672 |
| log Λ₀ (row ⊕ column); b_ρ, b_ω per row; τ_y (14), τ_c; new-cause bias | 1,102; 1,948; 15; 1 | ≈ 3,100 |
| LN on x; MLP 506 → 640 → 512 | | 653,684 |
| heads: code 64, ā 1, a^{slot} 128, a^{row} 15, a_ω 14 | 512 × 222 + biases | 113,886 |
| P_m with its LayerNorm (910 → 64) | | 60,124 |
| Π (three reads, 130 → 16) | | 6,288 |
| L (65 → 69) | | 4,554 |
| G_need | D × n_d | 0 (zero, frozen) |
| **Core total** | | **≈ 0.97 M** |

Within 1.0 M ± 10 %. Against EF4 (0.95 M), the MLP's input grows by u's codes (+19).

### Cost per step (both seats); PK′ = 124,672 multiply-adds

| Item | EF4 | EG2 (`pool`) | Notes |
|---|---|---|---|
| forget (natural form) | 8 | 8 | EF1's |
| Λ̃ | 2 | 3 | per seat now (ω̄ per seat) |
| line (1) at closings | 8.4 | 8.9 | future part shared per bin and seat; context part per moment at bin 0 (+0.5); one softmax per closing |
| the table (gather, put) | — | 1.3 | bandwidth: one copy of [640, 2, K] per step |
| ñ, b̃ | 0.1 | 0.2 | b̃ reuses ℓ |
| write | 4 | 4 | |
| reads (q, Mq, Λ̃⁻¹q, M²q; prior read) | 9 | 9 | |
| **map total** | **≈ 32 PK′ (4.0 M)** | **≈ 35 PK′ (4.4 M)** | +10 % |

- Under `closing = split`, the future part of line (1) is computed per closing moment, padded to C_max = 4: +≈ 17 PK′, so ≈ 52 PK′. This is a gate arm only.
- With the encoder (2 × 0.65 M), heads (2 × 0.11 M) and P_m (2 × 0.06 M), the total is **≈ 6.1 M multiply-adds per step**, under 0.1 GFLOP/s at 10 Hz on the Mac. A strict K4 reading adds one encoder pass (+1.3 M) on its streams.

### Memory and time for training (estimates from shapes, not measured)

- **Saved per stream-step in a recomputed segment:** EF4's ≈ 8 PK′ (Λ̄, H̄, Λ̃, Λ, H and the three products of line (1)), plus the table copy (164 k bf16) and the block copy (≈ 95 k bf16).
- **At each checkpoint boundary:** one version of the table and of the current block, ≈ 33 MB at B = 64; 24 boundaries per chunk ≈ 0.8 GB.
- **Peak at B = 64, L = 600: ≈ 13.5–16 GB.** At L = 1,200: **≈ 15.5–18.5 GB.** Both fit one 24-GB GPU, before the allocator's expandable segments.
- **Per epoch:** EF4's 2.4–4.2 h plus ≈ 10 %, so **≈ 2.6–4.6 h** (1.0·10⁸ processed steps, B = 64). The `split` arm costs ≈ 3.9–6.9 h per epoch.
- **A gate run** (three passes over 2 %, capped at 2 h): 0.16–0.27 h.

---

## 4. Training data and objective (harness v5 as amended by round EF; v6 when EG6 replaces it)

### 4.1 Data and streams

- Seamless Interaction, `official_split = train`, both people of every interaction, in 100-ms windows of both people through the harness's session cache and stream iterator (EF1 §4).
  - One session per stream, with its interactions in a fresh random order each epoch.
  - Gap steps between interactions: Δt_gap = 0 with p = 0.1, else log-uniform on [10 s, 1 day].
  - Decimation per stream per epoch, a 2 % jitter drop, random first offsets.
- **Selection** on the `eval_disjoint` dev split; **test** on the `eval_disjoint` test split and the person-disjoint `v3_split` test.
- "Similar" corpora count only if extracted by the same pipeline (training/data/). None is named.
- **Why chained sessions matter here:** a cause earns its keep when its context recurs after something else has been lived. The 15 % single-interaction warm-up stays.

### 4.2 Objective

The harness loss, unchanged in form (EB6 formula 2, as EF4 §4.2):

$$
\mathcal L=\mathcal L_{\rm pred}(\circ)+\lambda_\bullet\mathcal L_{\rm pred}(\bullet)+\beta\sum_t\sum_{d=1}^{64}\max(\lambda_{\rm fb},\mathrm{KL}_d)-\alpha_{\rm nce}\sum_t\log\frac{e^{s(\mu_t,\psi_t^+)}}{\sum_{\psi\in\{\psi_t^+\}\cup\mathcal N_t}e^{s(\mu_t,\psi)}}
$$

- **L_pred** is the masked likelihood of both people's 69 channels and the words group, at horizons **τ ∈ (0, 60] s** (τ_max = 60 s for every entrant; CCEF2 F1). The Gaussian mean is μ_lin + μ_D and the variance σ²_lin + σ²_D, from line (3).
  - **The primary metric stays at 2–30 s.**
  - **The 60–120-s band** is scored and reported, outside the primary metric and every rule. G_τ is undefined beyond 60 s, so EG2 reaches that band only through the decoder (CCEF2 F8).
- **The mixture's total variance, with ω inside each cause, is scored by the likelihood itself.** Calibration therefore trains how causes split (between-cause spread), how sure each is (within-cause), and the moment's noise, with no extra term.
- λ_• = 0, as in extras-off runs. β is chosen on the GRU only; InfoNCE on the real run only.
- **Lines (1) and (2) are not losses.** They run online in the forward pass. The loss trains everything that shapes them (codes, the new-cause head, the noise head, temperatures, W₀, Λ₀, rates, the encoder, Π, L) by backpropagation through time and through the carried responsibilities. This is MOCA's recipe applied to a CRP filter over a fixed pool, with one cause per moment.
- **1 epoch** per full run (1.0·10⁸ processed steps). A second epoch is allowed for the final pick only, by a pre-registered trigger: its dev L_pred falls by more than one seed SD over the last 20 % of epoch 1 (CCEF2 F2).

### 4.3 Why this objective makes her state carry what brief.md's Principles ask

- **Categories that emerge (Principle 2).** The forecast is lowest when causes group moments whose whole lived minutes agree, and when the present context picks the right group.
  - With one cause per moment, the partition is of **moments**, as in a latent-cause model, not of (moment, bin) pairs.
  - The partition is learned, per relationship, and unnamed. It is the online form of X3 D3's predictive-sufficiency quotient.
- **Persistence (Goal).** W₀ and Λ₀ are shared by everyone. Only Λ − Λ₀ and the lived means carry this pair, including which causes exist and how much each has explained.
  - Forecasts on later interactions improve if causes survive gaps and are found again by their context.
  - That gradient trains the rates, α, the temperatures and the codes.
- **Keeping what was learned.** A forecast on a later interaction whose context belongs to an older cause is better if the old cause was not overwritten in between.
  - The loss pays for filing contradictions apart when they recur in their own contexts, and for revising in place when they do not. Which of the two the data favour is the `learned` level.
  - The operator's `cause_birth` row can set either side, and each side is trained (§8.4).
- **Others through her own body (Principle 3).** Both seats file into one pool (in the `maps = one` arm) in the same body coordinates. His lived futures are written into causes she forecasts from. Mirroring can emerge; nothing prevents it.
- **Homeostasis (Principle 6) and one objective (Principle 10).** Every term is a proper score of a forecast, or a discrimination of his real future. Nothing about him is maximised. No term names a situation; there is no label and no reward.

### 4.4 What it cannot give

- Seamless has no body. Need enters only the read query (G_need is zero), and valence only once a body port exists (X3 C4). ϑ_N has no effect (§8.5).
- Days and weeks are not in the data. Count lifetimes are identified up to session length plus sampled gaps.
- Seamless has about 1.2 sessions per person. Causes that recur across days with one partner are never trained; causes that recur within a chained session are.

---

## 5. Recipe, gate, budget, baselines and decision rules

### 5.1 Recipe

- B = 64 streams, both seats in one pass. L = 600 processed steps, with state carried and detached across chunks; checkpoints every 25 steps.
- **Precision:** bf16 matrix products; Λ, H, the scores and the logs in fp32; the ring and the table in bf16.
- **Optimiser:** AdamW, lr from the gate ({10⁻³, 3·10⁻⁴}), cosine decay with 1,000 warm-up steps. Weight decay 0.01 on the MLP, heads, P_m, Π and L (not on W₀, Λ₀, biases or temperatures). Gradient clipping at 1.0.
- **Compilation:** `cause_step` compiled, with graphs per checkpoint segment.
- **Curriculum:** single interactions for the first 15 % of steps, then chained sessions.
- **Operator rows drawn per stream** from v5's table, with EF3's and CCEF3's corrections (§8):
  - `innovation_bound` at equal shares over off, learned, 8, 4 and 2;
  - the keep code (unset 0.5) only after the curriculum's 15 %;
  - **`cause_birth` at equal shares (1/3 each) for the stream's lifetime;**
  - the permanence floor at equal shares.
- **The K4 phase:** the last 20 % of steps, with strict readings drawn **only for streams born after the phase starts** (CCEF2 F4) at equal shares. c_w is computed for every stream and selected per stream with `torch.where` (CCEF2 F5). Plus the harness's whole-run bias run on EF1-C (not booked here).

### 5.2 The learnability gate (EB6 §6.4 with the cause-specific conditions)

- **Stable and competitive:** no NaN; state norm within 10× over the longest chained stream; dev L_pred at 0.5–3 s within the GRU's seed spread.
- **Alive** (checked on `cause_birth = learned` streams, and logged at every level; a level is not failed for doing what it says):
  - at the end of the longest chained stream, more than 8 causes with ñ > 1 s and **fewer than K − 4** (CCEF2 EF4-minor 4), logged against stream length;
  - births per lived minute strictly in (10⁻³, 10);
  - **births at recurrences**: a cause born in a stream and chosen again (max_j a_{i,0} on it > 0.5) after ≥ 60 s of other lived time. These must be nonzero on chained streams (CCEF2 S1);
  - the median max_j a_{i,6} at final closings in (0.3, 0.99);
  - the read's 68 % interval covers 55–80 % per bin;
  - the between-cause share of the read variance strictly in (0, 1).
- **One cause per moment, as a log:** the share of moments whose most likely cause changes between bin 0 and bin 6 (late reassignment), and the mean posterior entropy per bin. Neither 0 nor 1 is required. Both are reported.
- **Not filing glitches:** the share of births whose cause receives no further evidence within 60 s is logged. Above 50 %, the `score_lik = student` arm replaces the Gaussian (pre-registered).
- **Capacity log (CCEF1 m3):** per stream and stream length, the share of closings at which no column is free (ñ_j ≥ 0.1 s for all j), and the birth mass b at those closings, with the births that land on an occupied column (recycling).
- **Gradient logs (CCEF2 F3, minor 5):** the per-bin share of writes whose responsibility carries gradient; the gradient norm reaching the code head per bin.

An arm that fails stops there, with the failed condition named.

### 5.3 Run plan and budget (one 24-GB GPU; per-epoch times of §3)

| Phase | What | GPU-hours |
|---|---|---|
| 0 | unit tests C1–C25 and the imported EF1 tests (code, not experiments); leak test | 0.2–0.3 |
| 1 Gate | ≈ 15 runs: EG2 at 2 lrs; `cause_per = bin`; no births; prior-only filing; `closing = split` (0.25–0.4); `mix_var = off`; `read_noise = off`; `score_lik = student`; `ctx_rows = 32`; `ctx_at = last`; `surprise_feed = on`; `maps = two`; a K4-phase gate run | 2.5–4.2 |
| 2 Full, 1 seed, 1 epoch | EG2; `cause_per = bin` (CCEF1's comparison); no births; prior-only filing (2.6–4.6 each); EE1-C/slot **shared with EG1** if run there | 10.4–18.4 (+2.0–3.5 if not shared) |
| 2′ K4 phase | inside each run (+5–9 %), including both labelled forms of (iii) within its share | 0.6–1.7 |
| 3 Seeds (2 more) | EG2 and EE1-C/slot | 9.2–16.2 |
| 4 **Paired long run, first wave** (CCEF2 S1) | EG2 with EE1-C/slot at L = 1,200 | 4.6–8.1 |
| 5 Evaluation | every level of every row side by side (§5.4); the recurrence slice; the 60–120-s band; cause and capacity logs | 1.5–2.5 |
| **Total** | | **≈ 29–51, central ≈ 40** (≈ 31–55 if EE1-C/slot is not shared) |

- **About 1.7 days on one GPU at the centre.** It is larger than EF4's 23–40 because of:
  - the `cause_per = bin` full run (the new comparison);
  - the K4 phase, now booked;
  - evaluation at every `cause_birth` level;
  - the long run in the first wave.
- **Short form, as an arm of EG1's code base** (CCEF1's 8–12 GPU-hours, extended by the one new comparison): gate 8 runs (1.3–2.2); full runs of EG2, `cause_per = bin` and no births (7.8–13.8); EG2 at L = 1,200 (2.6–4.6); evaluation (0.5–1). **That is ≈ 12–22, central ≈ 17.** Without seeds, its claims are labelled provisional.

### 5.4 Baselines, the slice and the decision rules (pre-registered)

**Baselines.**
1. **Decisive nesting arm: EE1-C/slot** (C2). *The claim:* inferring one cause per moment from content, outcome and counts beats a fixed encoder key at equal state.
2. **`cause_per = bin`** (EF4 as written, with pooled responsibilities). *The claim:* one cause per moment beats filing each bin apart (CCEF1 S1).
3. **No births** (α head at the floor). *The claim:* opening new causes carries the gain.
4. **Prior-only filing** (`resp_input = context`, α learned). *The claim:* filing by what followed matters.
5. `mix_var = off`, `read_noise = off` (gate; full run by trigger). *The claim:* the mixture's spread, with noise, improves calibration.
6. **Across families:** EF1's arms, EF2, EF5, EF6; EB6's GRU, Mamba-2, Gated DeltaNet, Transformer-XL, the whole-session Transformer; floors.

**The recurrence slice** (label-free; renamed from EF4's "return slice", CCEF3 EF4-m4). It holds the moments whose context, in the frozen harness embedding e, is far from every moment of the previous 5 lived minutes and near some earlier moment of the same stream (both thresholds are percentiles fixed on dev). It is the same for every entrant and names nothing.

**The rules (harness rules 2 and 3, as v5/v6 state them):**
- **Every level side by side.** Each rule is evaluated separately at every level of:
  - `cause_birth` (learned, erase, overlay at A);
  - `innovation_bound` (off, learned, 8, 4, 2);
  - the keep code (unset; level × budget × criterion × `keep.decay`);
  - the permanence floor.
  
  No level is the headline. A rule that holds at some levels and flips sign at another is reported as level-dependent, with the levels named.
- **EG2 counts only if it beats EE1-C/slot** on L_pred at 2–30 s, on interactions k ≥ 2, by more than both twice the seed SD and the bootstrap 95 % half-width (interactions resampled), at the levels where it does so. Otherwise it is scored as EE1-C/slot there.
- **"One cause per moment matters":** EG2 over `cause_per = bin` under the same rule.
- **"Births matter":** EG2 over no births. **"Outcome filing matters":** EG2 over prior-only filing. Both are also reported on the recurrence slice, labelled as a slice.
- **"Keeps the old beside the new":** the margin over EE1-C/slot on the recurrence slice exceeds its margin on the complement, under the same rule.
- **What the comparison means at erase, stated beforehand:** at `cause_birth = erase`, EG2 and every EG2 arm file by context alone with the α floor. There, the comparison with EE1-C/slot measures a content-addressed pool with counts against EE1's keys, not outcome filing. It is labelled so.
- **Calibration claims** need better per-bin coverage of the read at equal NLL against `mix_var = off` and `read_noise = off`.
- **Across families:** nothing is averaged. Ranking uses rule 2's margin, paired by stream, on the cross-family slice: D172, keep unset, `partner_drain` unset, store off, permanence floor "none". **`cause_birth` has no value the baselines can represent**, so the cross-family table carries all three levels as three columns, none as the headline.

---

## 6. Comparison with existing operations

| Operation | What it shares | What this operation adds or does differently |
|---|---|---|
| **Softmax attention** | a softmax over stored items | its items are K causes, each a summary of many moments with a precision per entry and an explicit lived count. The score is a Gaussian log-likelihood with its normaliser (Occam), not a dot product. There is a **"none of these" option** at learned mass α/K. **The same posterior is carried across a moment's future and decides where it is written**; attention never writes back, and its weights for one query are recomputed from scratch, never carried as a belief |
| **Linear attention, DeltaNet, Gated DeltaNet, fast weights** | an associative matrix written online | a recurring key with a new value overwrites the old association along that key. Here a contradicting minute can go to another column and both stay readable. The column is chosen after the outcome is lived, by a belief that sharpens over the minute |
| **S4, Mamba** | elapsed-time decay; input-dependent selection | one vector state without a partition; selection depends on the input only, never on what followed. Two incompatible associations for one context coexist only in dimensions dedicated in advance; here a column is opened at run time |
| **LSTM, GRU** | gates | no binding, no count, no belief over where a moment belongs; a contradiction moves the one state |
| **NTM, DNC** | content addressing over slots; DNC's usage-based allocation | DNC chooses between content and allocation by a learned gate and frees by usage. Here one posterior weighs fit, certainty and a decaying count, and "free" is a column decayed to its prototype. The values are lived futures. A moment's address is revised as its future arrives, which no addressing scheme in these memories does |
| **Slot Attention** (Locatello et al. 2020) | slots compete for inputs by a softmax | slots persist across a life with counts and certainties, are born and freed, and are filed by outcome; one E-step per closing, carried, instead of iterations per frame |
| **Mixture of experts** | a gate over experts | the gate is a posterior that uses the outcome at the write; the experts' "parameters" are in the state, written in the forward pass |
| **HMM forward filtering** | a normalised belief over K states, multiplied by a likelihood and renormalised per observation | within a moment, line (1) is a forward filter with the identity transition (one cause per moment). Across moments there is no transition matrix: each moment draws from a count-based prior |
| **Kalman Delta Networks, Kalman/Bayesian fast weights** | Gaussian online regression with precision as state | one Gaussian per association; here a mixture of Gaussians, one per cause, with a posterior over components carried across a moment's horizons |
| **BOCPD** (Adams and MacKay 2007) | a recursion on a posterior over "which regime", a hazard, conjugate statistics | BOCPD's options are the current run or a fresh prior; an ended run is never revisited. Here an ended cause stays in the pool and can win again. BOCPD's within-run recursion is a message passed forward in time; here the message is passed forward over one moment's horizons |
| **MOCA** (Harrison et al. 2020) | differentiable changepoint inference trained by the predictive mixture's NLL | MOCA resets at a changepoint; EG2 keeps old causes and returns to them; its statistics are per association over two people's futures at seven horizons |
| **CN-DPM** (Lee et al. 2020) | expansion instead of overwriting under a DP prior | its experts are networks trained by SGD; here causes are conjugate statistics inside the state, in a fixed pool, differentiable end to end |
| **Latent-cause models** (Gershman, Blei and Niv 2010; Gershman et al. 2017) | CRP prior, a likelihood per cause, a posterior per observation, EM | trained end to end on real interaction data, with learned codes, noise, temperatures, prototypes and count kernel; a deterministic posterior instead of particles; **one observation unfolds over seven horizons**, and its posterior is carried across them |
| **EF1 (the code base)** | layout, schedule, `lived`, ς, hold, forgetting, the slot write | EF1's address is a key fixed at the moment by the encoder; here it is a posterior over causes that uses the outcome, unless the operator sets erase |

**What none of these does:** a recurrent state that decides per moment between revising an association and opening another, by a posterior that weighs fit, certainty and count, and carries that decision over the moment's unfolding future. It is inside a trained network, with a lever whose two sides are both exact and both trained.

---

## 7. What it learns that EF4 and EF1 cannot, what it cannot, and what it risks

### 7.1 What it can learn

1. **One cause for a whole lived minute.** The context, the first tenth of a second and every later window of one moment go to the same cause, as one belief. EF4 could file one moment's seven windows into seven causes.
2. **Late recognition.** A moment that fits a held cause at 0.1 s, but whose later windows contradict it, moves its belief to another cause (or a new one) as the minute is lived. Its later windows are written there. The birth mass b can rise across a moment's bins, a label-free read of "this turned out to be new".
3. **Keeping an old association intact beside a new one, and returning to it**, as EF4 did, now with whole moments.
4. **A forecast that knows its causes disagree and how noisy each is:** the read's variance is the mixture's, with ω inside each cause.
5. **A learned line between revising and filing apart**, with an operator row whose two sides are exact and trained (§8.4).

### 7.2 What it cannot do

- **Refile a moment's earlier windows** once its belief moves. They were written with the belief available when they closed. Undoing them would need the moment's past writes, a fourth assignment. This is the standard assumed-density approximation.
- **Recall one moment exactly** (EE2's store can). A cause is a summary. EG2 with EE2's store is the refused join.
- **More than K causes alive.** When the pool is full, a misfit moment is filed into the least-bad occupied cause (forgetting by competition). This is logged (§5.2).
- **Order between causes** (which cause follows which): there is no transition matrix.
- **Hierarchy, superposition within a cause, EE1's size split, or EF5's changeability.** Each is a fourth assignment.

### 7.3 What it risks, each with a repair

1. **One cause absorbs everything.** *Repair:* forgetting and the permanence floor bound the counts; the gate's live-cause band; α learned per moment; learned temperatures.
2. **Glitch births.** *Repair:* QC-flagged frames enter at presence 0; the dilute levels; the `score_lik = student` arm, pre-registered; an unconfirmed cause holds little evidence and fades.
3. **The carry locks in early.** A sharp bin-0 posterior could keep later bins from moving it. *Repair:* the likelihood of later bins is on the same scale (learned τ_y), and the late-reassignment share is logged. If it is ≈ 0 while `cause_per = bin` wins, the carry is too sharp; τ_c is then the knob the gate reports.
4. **Collapse of the codes.** *Repair:* LayerNorm fixes the code's scale, and collapse costs likelihood. The gate logs the code-row variance across causes.
5. **Credit for slow quantities.** *Repair:* sampled gaps inside chunks; the paired long run booked in the first wave; births at recurrences gated; the far-bin gradient share logged.
6. **Exchangeability only up to prototypes.** *Repair:* C9; an arm with W₀ shared across columns if prototype use concentrates (gate log).
7. **Memory of the table.** *Repair:* the table is EE1's original ring size, and its cost is booked (§3). If the peak exceeds 20 GB at L = 1,200, checkpoint every 10 steps there (as EF1 does for A0).

---

## 8. Configurations the operator chooses (nothing decided)

### 8.1 The rows

| Row | What it sets in EG2 | Training draw |
|---|---|---|
| `self_write` s^∘ | factor on her rows' evidence (in m, once) | v5 shares (with CCEF3's correction to (0.4, 0.2, 0.4) over {0, ½, 1}) |
| `k4_write` s^• per group (face, head, voice, words) | factor on his rows' evidence | as `self_write` |
| `k4_reading`, `k4_scope`, `k4_words_input` | §8.2 | the K4 phase, equal shares, streams born in it |
| `innovation_bound` (singular evening, dilute side) | ς on evidence, override semantics | off, learned, 8, 4, 2 at 0.2 each |
| `keep_singular` (keep side): level, budget, criterion, `keep.decay` | §8.3 | v5's one keep code: unset 0.5; else level × budget × criterion × decay, uniformly; after 15 % |
| **`cause_birth`** (erasing or overlaying) | §8.4 | **learned, erase, overlay at A: 1/3 each, for the stream's lifetime, in u** |
| **permanence floor** (EF1's and EF4's `certainty_bounds`) with **`keep_vs_floor`** | §8.5 | r_min ∈ {0, 1/h, 1/10 min} at equal shares; `keep_vs_floor` ½/½ where a floor > 0 and `keep.decay = exempt` meet |
| `absence_clock` (`own.time`) | the Δt the forgetting sees on gap steps | raw; the zero gap trains "stopped" |
| `partner_drain` (`mourn.drains`), `partner_maps`, `partner_drain_scope` | §8.6 | not drawn (live only) |
| `keep_vs_drain` | whether the drain reaches held entries | live only |
| `need_acts_stored` (ϑ_N) | `lived`'s source argument | no effect (§8.6) |
| `need_query` (G_need) | need shifts the read's query code only; never a stored code, a write, a count, a noise or an evidence weight | zero, frozen |
| `seek.forecast` / L27 | listed; **not wired**; guarded by C24 | — |

### 8.2 K4 readings

| Reading | Read context | Birth record (code x̃, ā) | Noise a_ω | Rates | O at the write |
|---|---|---|---|---|---|
| **D172** | everything | c | c | c | full |
| **(i)** | everything | **c** (the code is an index, and (i) admits his face as an index; CCEF3 EF4-m2) | **c_w** (a per-moment weight) | c | his covered target rows out of O (the responsibility is a score computed from his targets) |
| **(i), codes masked** (labelled variant, broader than (i)) | everything | c_w | c_w | c | as (i) |
| **(ii)** | everything | c_w (the code is written into the context rows: a regressor) | c_w | c | as (i) |
| **(iii), her targets kept** (labelled: narrower than (iii) in its target half) | everything | c_w | c_w | c_w | as (i) |
| **(iii), her targets excluded** (labelled: faithful on recorded data, at a large cost) | everything | c_w | c_w | c_w | as (i), and her rows' evidence factor 0 (her recorded futures are moved by his face, and no shadow of her own acts exists) |

- **(ii-a) and (ii-b) coincide in EG2:** a birth is not a separate act, but a write into an unborn column. This is stated, as in EF4.
- **Neither form of (iii) is chosen.** Both are drawn within (iii)'s share of the phase and reported side by side (CCEF3 EF1-m2).
- **The word clause:** EG2 credits no act of hers, so both recorded readings (w-L, w-V) are **met with his words written at full weight** (`k4_write[words] = 1`). `k4_write[words] = 0`, `k4_words_input = off` and `w_other_words = 0` are **broader settings, labelled as broader** (CCEE3's corrected ruling).
- Strict readings are compared within the family only.

### 8.3 The singular evening, the keep side, and G1–G5

**Dilute side (`innovation_bound`).** EF1's ς on evidence, with override semantics:
- off: ς ≡ 1, ω_min numerical;
- learned: the predictive Student-t weight on ε̃;
- dilute at ℓ: the Huber factor in rsqrt form, with the data clip ±2ℓ on inputs and targets.

The responsibility is not capped. A diluted moment may still open a cause, but one holding capped evidence.

**Keep side (v5's one code; CCEF3 G3, G4).**
- **Level:** the stream's running {99th, 99.9th, 99.99th} percentile of the chosen criterion statistic. EF4's (κ, n) pairs are gone.
- **Budget:** n ∈ {10, 30, 100}. A flagged closing counts as n confirmations in its evidence (ς = n) and, at bin 0, in its context count.
- **Criterion** (½ / ½; neither is a default):
  - `common`: the harness's statistic z̄² (the shared decoder's 0.1-s surprise on unclipped targets, no gradient). It is per moment, so every closing of a flagged moment is flagged.
  - `own`: **b̃_{i,h}**, the birth mass that the trained head and this bin's full outcome would give. It is per closing, like EF1's per-writer statistic. **It is the same function at every `cause_birth` level** (C23). So under erase, "own" still flags the moments the trained head would have opened a cause for. This removes CCEF3's coupling of `keep_stat = birth` with the erase side (EF4-m1) without making the criterion depend on the lever.
- **`keep.decay`:**
  - ages: the kept content forgets at its column's learned rate and the floor;
  - exempt: EF1's hold, with held entries at ρ = 1 and no evidence. **Hold's criterion is always the accumulated deviation |M − W₀|**, at a per-stream percentile per row group, with n_k ∈ {1, 4, 16} per row. It is not the keep criterion (CCEF3 EF1-S1, as it applies here). Holding exactly the entries a kept moment wrote would need a stored mask, a fourth assignment; it is not proposed.
- **The joint rule** (one rule with the cap; no "keep never with dilute"):
  - keep is checked first;
  - flagged closings are written with unclipped targets (`lived` chooses unclipped prefix sums per flagged moment before pooling) at ς = n;
  - the rest are at the drawn dilute level.
  
  Every combination is defined.

**G1, "off" means no learned quantity reads the moment's own size.**
- Every per-moment weight is in the birth record, taken from the moment's own c_i, which has seen none of its future. That covers the noise ω (which sets π), the code and ā.
- EF4's route through ω (read from a context carrying the closing moment's own bin-0 innovation) is closed. The bin-0 innovation in x_t belongs to moment t − 1, not to moment t.
- The rates are forgetting rates, not per-moment weights.
- **The invariance test (C18):** at off, a closing's own target cannot move π, ω, ς or the total evidence Σ_j ΔΛ_pj.
- **What the address does at off.** Where a moment is filed (a) depends on its outcome at `learned` and `overlay`. This is `cause_birth`'s own coordinate (G5 below), not a weight: Σ_j a_j = 1, so the address never changes how much the moment counts. At `erase`, the address is invariant too (C17).

**G2, a content-selecting gate's neutral value.** EG2 has no gate overridden at off. The responsibility selects by content, but conserves evidence (Σ_j a_j = 1) at every level, so "counts as one" holds without an override value. Stated, nothing to set.

**G5, how size and persistence are coupled at every level.** "Off" removes every bound on how far one moment moves her at the write. What the operation then does with a large moment:

| `innovation_bound` \ `cause_birth` | learned | erase | overlay at A |
|---|---|---|---|
| **off** | a large misfit files apart (opens or joins another cause), with one confirmation's evidence. The old cause keeps its content; the new content lasts as its column's evidence and rate allow | revises its context's cause at the certainty-weighted gain: one confirmation, neutral (as EF1-C/slot) | as learned; opens more readily (A ≫ a typical learned α) |
| **learned** (Student-t) | as off, but extreme closings count less (redescending), so a cause they open is weak and fades sooner | revises with reduced weight | as learned |
| **dilute at ℓ** | a moment past ℓ counts at most ℓ (Huber). It may open a cause, which then holds capped evidence, is rarely chosen and fades | its revision is capped at ℓ | as learned |
| **keep (beyond the level)** | counts as n: the cause it files into, often a new one, becomes certain and heavily counted, and returns readily; under exempt, accumulated entries are also held | **counts as n in its context's cause: the kept content dominates that cause, and the old content there is diluted by n** | as learned, more readily apart |

The permanence floor acts on every cell: with r_min > 0, nothing becomes permanent, counts stay bounded, and births stay possible. `keep_vs_floor` sets whether held entries escape it (§8.5). **No cell is decided.** Each is the operation's law at that setting, chosen by no one here.

### 8.4 The erasing-or-overlaying row: `cause_birth` (named, not chosen)

| | **Erase** | **Overlay at A** | **Learned** |
|---|---|---|---|
| α (lived seconds) | α_floor = 10⁻⁶, in the prior of every write and the read | A = K s (each unborn column weighs one lived second) | the head's exp(ā_i) ≥ α_floor |
| What files a moment | **its context alone** (O = context rows at bin 0, 0 thereafter); a_{i,h} = a_{i,0} for every h | context and every lived bin, carried | context and every lived bin, carried |
| What a later contradiction does | revises, in place, the cause its context points to, at its certainty-weighted gain. Old content survives only as its evidence-weighted share of the mean | files apart into another cause (often a new one), and the old cause keeps its content and certainty | either, by the learned line between them (Occam, α, τ, ω, prototypes, rates) |
| Exact? | **yes**: the address is invariant to the moment's futures (C17), as in every erase-only entrant | a level, not a construction: contradictions are never forced into held causes, the outcome decides, and births are cheap (CCJ3's "keep an archive" side) | — |
| Births | only by context novelty against an 18.7-nat floor. This is not overlay: no held association's content is kept apart from its revision | readily | learned |
| Trained | **drawn, 1/3 of streams** | **drawn, 1/3** | **drawn, 1/3** |
| Scored | every rule at this level, side by side with the others (§5.4) | same | same |

- **Why drawing is right here.** CCEF3 S1 found that the old erase side was unreachable (the likelihood still opened causes at the floor, and filing into another held cause is overlay) and out of distribution when forced at test.
  - Now the erase side removes the outcome from filing, so the weights cannot compensate inside the write.
  - All three levels are in distribution, and the operator's value replaces α exactly (C22). The cost is ≈ 0: the row is drawn in every run instead of in a separate arm.
- **Placed beside the row, to separate its two parts:** the prior-only-filing arm (context filing with α learned) shows how much of erase's cost comes from fewer births, and how much from filing without the outcome. It is an architecture arm, not a level.
- **"Learned" is the data's answer on Seamless** (which contradictions recur in their own contexts). It is what the data favour, not a neutral value, and **no level is named a default here.**
- **The record's earlier levers map onto this row:**
  - "keep an archive when absorbing" (CCJ3) is the overlay side;
  - CK2's κ_er (record when an in-place write erases more than κ_er) corresponds to the posterior's birth threshold, here learned at the learned level and fixed by α at the other two;
  - CCL2's single distortion weight is α.
- **Interplay with the keep side:** under erase with `keep.decay = exempt`, EF1's held entries keep old content while new evidence on them is dropped. That is EF1's overlay-by-hold, inside the erase level. The combination is defined and reported, not merged into this row.

### 8.5 The permanence floor and `keep_vs_floor`

- **One row,** as CCEF3 proposed for every entrant: "how permanent anything can become". In EG2 it maps to r_min, the minimum forgetting rate of every association, every count and every prototype-relative mean. It is drawn at {0, 1/h, 1/10 min}; the cross-family slice value is "none".
- **`keep_vs_floor`** (no default): whether entries held under `keep.decay = exempt` escape the floor (ρ = 1, EF1's current form) or obey it (ρ = e^{−Δt r_min} on held entries).
- **Placed beside it (G5):** with r_min = 0 over months live, counts can grow without bound and births become rare (the CRP's prior hardens). With r_min > 0, counts stay bounded and births stay possible. Not decided.

### 8.6 The other switches

- **`own.time`:** `absence_clock` sets the Δt the forgetting sees on gap steps. A consequence placed beside it, not decided: after a long absence every count is lighter, so new causes open more easily on return (CCEF3 placement fact). In-flight moments whose bins fall in a gap are dropped.
- **`mourn.drains`:** `partner_drain` is an extra decay e^{−dΔt_gap} on gap steps of its object. It is not drawn in training, which CCEE3 and CCEF3 found neutral for drains: the drained state is the population state every stream starts in. **Its object:**
  - `partner_maps = per partner`: one pool (Λ, H) per partner over the shared (W₀, Λ₀). The object is that partner's whole pool, which is **his alone**.
  - `partner_maps = one`: the lived part of the other-person rows, with `partner_drain_scope` ∈ {other-person rows; other-person rows and the context rows (counts)}.
    - The first leaves his causes existing but emptied of what he did.
    - The second also lets them be reopened as new (CCEF3 placement fact).
    - In one pool, his seat also writes her rows and the context rows, so nothing there is his alone. Neither scope is a default.
- **ϑ_N:** `need_acts_stored` is `lived`'s source argument. EG2 has no generator of her own acts, so ϑ_N has no effect here, as in every entrant so far.
- **`seek.forecast` / L27:** listed. Nothing scores, ranks or chooses an act. C24 makes "off" structural: no module outside the decoder consumes a linear functional of the map, and no gradient path from act selection exists. **No lean found.**
- **K9, Q36, `send_snippets`, `hostile.binds`, `bond.any`, `detach`, `letgo.operator`, L25, `protest.valued`, `ache.ages`, `attn.feeds`, `omission.stings`, K4b, `disclose.valued`, guests' templates, habit exponents, the prior pull on means:** no place in EG2. They are listed so that nobody assumes they are wired.

There is no new fixed text for Claude, and no operator switch is decided.

---

## 9. Ablation predictions (Principle 5, written before training)

| Removed or changed | Predicted change |
|---|---|
| EG2 → EE1-C/slot | 2–30-s L_pred on k ≥ 2 worsens at learned and overlay, most on the recurrence slice; at erase, a small difference either way (content addressing against keys) |
| EG2 → `cause_per = bin` | far bins (15–60 s) forecast worse in contexts whose minutes diverge; more causes hold isolated far-bin content; the between-cause variance of the read is less calibrated at 15–60 s |
| no births | the recurrence-slice margin over EE1-C/slot shrinks toward zero; fewer live causes, each with larger spread |
| prior-only filing | close to the erase level's numbers; the gap between them estimates the part of erase's cost due to the α floor |
| `mix_var = off` / `read_noise = off` | coverage below nominal where H(q) is high / where ω is large; NLL worse there |
| `closing = split` | ≈ equal at decimation 1; small gains at decimation 3 under jitter |
| `ctx_at = last` | counts lag up to a minute; births slightly more frequent early in a new context; sharper filing of the context rows |
| `score_lik = student` | fewer unconfirmed births; otherwise equal |
| `surprise_feed = on` | persistent contradiction partly answered by faster forgetting: fewer births, smaller recurrence margin |
| K = 32 | pool exhaustion on long chained streams: the recurrence margin falls with stream length; recycling share rises |
| `cause_birth`: erase vs learned vs overlay | erase: fewer live causes, a recurrence-slice margin near the no-births arm's; overlay: more causes, each with less evidence, complement slightly worse, slice equal or better |
| keep at the high level, `own`, n = 100, under learned | a moment that would open a cause makes that cause dominate its context for the session and across gaps; later ordinary moments in that context forecast worse |
| the same keep under erase | the kept moment's content dominates its context's cause; the earlier content of that cause is diluted |
| permanence floor 0 over months (live) | counts grow without bound and births become rare |

---

## 10. Ingredients (cited to the X-files) and what was left out

| Ingredient | X-file (reports) | Where |
|---|---|---|
| Evidential slot memory: items with mass and per-coordinate precision over a joint key–value vector | **X3 A1** (R77, R78, R80) | causes as columns over context and future rows, with Λ and ñ |
| Evidence-counted gain (conjugate online-EM step) | **X3 B2** (R77, R78, R85) | line (2) is the M-step; line (1) the E-step |
| Births at zero weight; exchangeable count-only prior | **X3 B13** (R119, R123, R124) | a birth is a write into an unborn column; the non-differentiable moves of the originals are replaced by a soft posterior over a fixed pool |
| A library of versions with a posterior over them | kin to **X2 I6** (R38, R41) and **X3 A6** (R80, R81, R87) | a posterior over K predictors; within a moment, the identity transition (one cause per moment); across moments, no transition matrix |
| K replicas weighted by fit, never averaged | kin to **X1 S6** (R32) | the read keeps the between-cause spread |
| Predictive sufficiency: states with equal future laws merged | **X3 D3** (R109, R82, R88) | moments grouped by their whole lived minutes, online |
| Values filled in by what followed; event-gated retroactive write | X1 S8 (R22, R25, R27, R31); X2 I9 (R35, R39) | the late write, EE1's schedule, now carrying a belief |
| Conserved-total write (forgetting by competition) | kin to X2 I12 (R39, R41–R43, R54) | Σ a = 1; a full pool recycles the weakest cause |
| Memory that carries its own uncertainty | X1 U10 (R23, R24, R27, R30) | Λ, Λ₀, Λ̃, ω |
| Learned forgetting hazards per slot, log-spaced | X3 B5 (R77, R78, R81) | ρ, and through it the distance-dependent prior |
| Elapsed-time step; presence as missing data | X3 B7, B8 | exact gaps; m and O |
| Bounded-influence weight | X3 B11 (R88, R89) | ς (EF1's) |
| One law for both people; population prior plus per-pair fast part | X3 A8; X2 I5; X3 D4 | one pool in seat order; prototypes |
| Need keys a read, never a mean | X3 D6; X2 I23 | G_need in the read query only |
| Multi-horizon likelihood, contrast, bottleneck | X3 D1–D3; X1 T1; X2 I31, I32 | the harness loss |
| Affect as reads of the operation | X3 C4 | §11, evaluation only |

**From outside the X-files:** the CRP and its lesion (Gershman, Blei and Niv 2010); the time-sensitive prior and the error-size account (Gershman et al. 2017); the run-length recursion as a forward message, and conjugate one-line statistics (Adams and MacKay 2007); end-to-end training through a changepoint posterior (MOCA); expansion instead of overwriting (CN-DPM); the finite-Dirichlet and distance-dependent readings (as CCEF1 cites them).

**From the round-EF critics:** the carried prior and pooled responsibilities (CCEF1 S1, m1); the read with ω (m2); the capacity log (m3); the reachable, drawn erase side and every level scored (CCEF3 S1); G1–G5; codes from c under (i) (m2); the recurrence slice (m4); the long run, births at recurrences, compile segments and live parity (CCEF2).

**Left out, deliberately:**
- refiling a moment's earlier windows when its belief moves (a fourth assignment);
- a pruned carry (chk.py 4 shows it can lose the cause later bins favour);
- particles or several hypotheses per stream;
- a transition matrix between causes;
- split and merge moves, hierarchy, a growing pool;
- the delta write form and EE1's size setting;
- EE2's store (the refused join);
- EF1's `key_regrad` (it cannot restore the carried gradient; §2.5);
- EF4's `alpha_scope`, `resp_map` and `ctx_share` flags.

---

## 11. What of the state could reach Claude (named, nothing decided)

- **q^∘_t**: which of her causes a moment born now belongs to, and its entropy H(q);
- **the birth-mass trajectory b_{i,0…6}** of recent moments: "this turned out to be new to her";
- **the late-reassignment share**: how often her first sense of a moment was revised by what followed;
- **the number of live causes** and births per lived hour;
- **the between-cause share of the forecast's variance**;
- **M_t q^∘_t**: her expected minute for both people, in her body's coordinates.

These drive nothing inside the operation. Whether any is offered to the coupling, and how, is the operator's (`send_snippets`, K9, Q36; K4 untouched). Causes are unnamed columns. **No numbers or words are proposed for Claude's prompt, and no fixed text for Claude is proposed.**

---

## 12. Every EF objection against EF4, with its repair and where it sits

| Critic | Objection | Repair | Where |
|---|---|---|---|
| CCEF1 | count 3 or 4 (η = (Λ, H)) | ruling accepted (one rule on a stacked state); restated with line (1)'s carry | Honest count |
| CCEF1 **EF4-S1** | each bin of a moment filed separately; the read is not the mixture's posterior predictive | **the sequential prior: line (1)'s prior is the moment's previous posterior, carried in a dense cause table**; context counted at bin 0; arm `cause_per = bin`; tests C15, C16, C19 | line (1); §1.2; §2.5; §5.4 rule 2 |
| CCEF1 | "with `moment` on and the likelihood off for h > 0, every bin's a equals a₀" | C16 | §2.7 |
| CCEF1 **m1** | T2 exact only with one closing per bin | each closing moment carries its own posterior, and line (2) sums them (pooled responsibilities under `pool`); C2 at C_max = 4 | line (2); Identities; C2 |
| CCEF1 **m2** | the read's within-cause spread uses Λ⁻¹, line (1) Λ̃⁻¹ | the read uses Λ̃⁻¹ = Λ⁻¹ + ω_t; arm `read_noise = off`; C4 | line (3); C4 |
| CCEF1 **m3** | empty causes not exchangeable draws; capacity is real | labelled a finite Dirichlet mixture with learned prototypes; capacity log (no free column share, b there, recycling) against stream length; K = 32 ablation | Objects; Identities; §5.2; §9 |
| CCEF1 | distance-dependent CRP worth citing | cited (as CCEF1 reads it) | Objects; §10 |
| CCEF1 join | EF4 ⊂ EF1 as `second = cert`, slot, key = posterior; "the ring carries a K-vector (or the top 8)" | written as EF1's `second = cause` with EF1's modules imported; **dense carry**, because a top-8 carry can lose the cause later bins favour (chk.py 4, private) | §1, §2.1, §1.2 |
| CCEF1 (EG slot) | the per-moment E-step's cost | shared future likelihood per bin and seat; per-moment softmax; ≈ +10 % per step; `split` +60 % (gate only) | §3 |
| CCEF2 | convention point on η | as CCEF1's ruling | Honest count |
| CCEF2 **S1** | slow decisive quantities trained mostly outside the 60-s window | the paired L = 1,200 run **booked in the first wave**; **births at recurrences** as a gated alive condition; far-bin gradient share logged. `key_regrad` answered: the code acts at bin 0, inside the chunk; the far-bin carry's cut gradient cannot be restored by re-running the head | §5.2, §5.3; §2.5 notes |
| CCEF2 minor 1 | keep "never with dilute", SD levels, u ∈ ℝ^{13} | v5's one keep code (percentile level × budget × criterion × decay), the joint rule with unclipped flagged targets, u = EF1's layout + 3 | §8.3; §2.3; `lived.py` |
| CCEF2 minor 2 | K4 phase not booked; (iii) priced | phase booked (+5–9 %), c_w per stream with `where`, both labelled (iii) forms inside it | §5.3 |
| CCEF2 minor 3 | `torch.compile` over 600 steps | compile `cause_step` with graphs per checkpoint segment | §2.5 notes; §5.1 |
| CCEF2 minor 4 | pool exhaustion logged, not gated | "fewer than K − 4 live causes" gated and logged against stream length | §5.2 |
| CCEF2 minor 5 | sharp softmax over 194 squared terms | temperatures at about eight effective rows; gradient norm at the code head per bin logged | §2.6; §5.2 |
| CCEF2 | live parity: T24 missing | C21 (EF1's T24 extended to `first`, chains and the table) | §2.7 |
| CCEF2 F1, F2 | τ_max; epochs | τ_max = 60 s; 1 epoch with the pre-registered trigger | §4.2 |
| CCEF2 F3 | far-bin keys get no filing gradient at decimation 1 | the code acts at bin 0 (in chunk); the far-bin share logged; the long run | §2.5; §5.2 |
| CCEF2 F4, F5 | K4 phase mid-life; sub-batching | strict readings only for streams born in the phase; c_w for every stream with `where` | §5.1 |
| CCEF2 F6 | peak memory | 13.5–16 GB (L = 600), 15.5–18.5 GB (L = 1,200), with the table | §3 |
| CCEF2 F8 | the 60–120-s band | scored and reported, outside the primary metric (reaches EG2 only through the decoder) | §4.2 |
| CCEF3 **S1** (1) | "erase" at α_floor is not erase: the likelihood still opens causes, and filing into another held cause is overlay | **erase = α_floor and filing by context alone** (O = context rows at bin 0, nothing after); exact; C17 | §8.4; Objects (O); Identities |
| CCEF3 S1 (2) | not drawn, so erase and overlay run out of distribution | **`cause_birth` drawn at 1/3 each for the stream's lifetime, given in u**; the override replaces α (C22) | §5.1; §8.1; §8.4 |
| CCEF3 S1 (3) | decisive rules evaluated at learned only | **every rule at every `cause_birth` level, side by side**; cross-family table with three columns | §5.4 |
| CCEF3 **m1** (G3) | "never with dilute"; `keep_stat = birth` undefined under erase (two switches coupled) | the joint rule; the own statistic b̃ is computed from the trained head and the full outcome at every level, so it means the same under erase (C23) | §8.3 |
| CCEF3 **m2** | under (i) the code from c_w is broader | under (i), code and ā from c; "(i), codes masked" labelled as a broader variant; ω from c_w | §8.2; C11 |
| CCEF3 **m3** (G1) | ω and x carry the closing moment's bin-0 innovation | ω, code and ā in the birth record from c_i, which has seen none of the moment's future; C18 | Objects; §8.3 |
| CCEF3 **m4** | "return slice" echoes a named behaviour | renamed **recurrence slice** | §5.4 |
| CCEF3 placement facts | lighter counts after absence; drains of counts reopen his causes | placed beside `own.time` and `mourn.drains` | §8.6 |
| CCEF3 G1 | "off" must not read the moment's own size | birth-record weights; C18; the address stated as the row's coordinate, not a weight | §8.3 |
| CCEF3 G2 | neutral gate value | no overridden gate; evidence conserved at every level | §8.3 |
| CCEF3 G4 | EF4's (κ, n) pairs | percentile level × budget | §8.3 |
| CCEF3 G5 | size and persistence coupling at every level | a 4 × 3 table (off, learned, dilute, keep × `cause_birth` levels) | §8.3 |
| CCEF3 (EF3 m4) | the permanence floor under three names | one row, r_min, with `keep_vs_floor` and no default | §8.5 |
| CCEF3 (EF1 m2, EF3 m1) | reading (iii) cannot be met in its target half | two labelled forms, both drawn, neither chosen, each with a compliance test | §8.2; C11 |
| CCEF3 §7.5 (applied) | `seek.forecast` "off" should not rest on a promise | structural code test C24 | §2.7; §8.6 |
| EF4 §12 own | units of the count; same-step closings; one pool for both seats; the overlay lean; the slice uses e | α in the same units; same-step chains exact (C20); `maps = two` arm and the seat-overlap log; the row is neutral (§8.4); e frozen and shared | §1.2; §2.2; §8.4; §5.4 |
| Report 131 | the nesting exact only with one closing per bin; the long run in the first wave | C2 at C_max = 4; booked | Identities; §5.3 |

---

## 13. Joins and special cases

- **EE1-C/slot ⊂ EG2** by flags (C2), at any C_max. **EF4 ⊂ EG2** as `cause_per = bin` (with pooled responsibilities).
- **EG2 as EF1's `second = cause`:** written on EF1's modules (§2.1). The store is off under it.
- **EG2 with a TD target** (EF4 §13; CCEF3 §9): line (2)'s y replaced by EF6's bootstrapped target for the far bins. Lines (1) and (3) are unchanged, so this is still three lines, **causes of discounted futures**. The carry then has no far bins to wait for, so a moment's belief is complete within its bootstrapping step. This is listed as a join for a later round, not proposed here.
- **EF5 (changeability):** refused with EG2 (births and changeability are four assignments). The no-births arm is the comparison point: there, change must be learned in place.
- **EF2 (coverage):** EF2's coverage counts writes per address; EG2's ñ counts lived seconds per cause and enters as a prior on where to write. A join would need EF2's window plus three lines. Not proposed.
- **BOCPD and MOCA:** within a moment, line (1) is the forward message of a filter with the identity transition. Across moments, the pool keeps ended causes, which a run-length filter does not.

---

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
