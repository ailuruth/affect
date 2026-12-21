# EH2: causes, numerically safe and scale-free

**Count first.** **Three equations**: three display lines, three assignments. Line (1) assigns a moment's **log-posterior** over causes, carried across that moment's bins in a per-moment table. Line (2) assigns η = (Λ, H) by one rule on a stacked state. Line (3) is the read.
- **Counting convention:** CCEB1's, as kept by CCEF1 and CCEG1: one rule on a stacked state counts once; a recurrence, or a selection that changes state, is an equation; a ring buffer or a circular table of a line's own output is a primitive (EE1's key ring; CCEG1's ruling on EG2's line (1)). Tokens are counted on **CCEG1's common footing**: its len.py run unchanged over both files (one token per command or symbol; braces, spacing and decoration dropped; /tmp/claude-0/EH2/len.py, a copy).
- **Against EG2 (the parent): longer, by 1.7 %** (292 tokens against 287).
  - Line (1): 91 against 88. `log softmax` replaces `softmax` (+1), λ replaces `log a` (−1), and the initial condition gains `log(·)` (+3).
  - Line (2): 66 against 65 (e^λ in place of a).
  - Line (3): 135 against 134 (q = e^λ).
- **Against EF4** (271 on the same footing): +7.7 %. **Against EE1-C/slot**, the shortest earlier design covering the same ground, the ratio is EG2's (+30 % in EG2's own convention) plus this 1.7 %.
- **Nothing was added to any line by the scale-free levels, the tempering or the numerical repairs.** They change definitions in the where-list (α's level map, the mask O, the stored dtype, the likelihood's evaluation order), each listed and marked ★.

## The three equations

Seats r ∈ {∘ her, • him}. Moment i is born at the processed step whose context c_i it carries. Its bins h = 0…6 close later, at EE1's edges (0.1, 0.5, 1, 2, 5, 15, 60 s). 𝒞^r_{t,h} is the set of moments (at most C_max = 4) whose bin h closes at step t in seat r. The state is η = (Λ, H), H = Λ ⊙ M, each ℝ^{P′×K}: K = 128 causes (columns); P′ = 910 future rows + D = 64 context rows.

$$
\textbf{(1) cause}\qquad \lambda^r_{i,h}\;=\;\log\operatorname{softmax}_j\!\Big(\lambda^r_{i,h-1,j}\;-\;\tfrac12\textstyle\sum_{p}O^r_{i,h,p}\big[\tilde\Lambda_{pj}\,(y^r_{i,h,p}-M_{pj})^2-\log\tilde\Lambda_{pj}\big]\Big),\qquad \lambda^r_{i,-1,j}=\log\!\big(\tilde n_j+\tfrac{\alpha_i}{K}\big)
$$

$$
\textbf{(2) write}\qquad \eta_t\;=\;\rho_t\odot\eta_{t-1}+(1-\rho_t)\odot\eta_0\;+\;\textstyle\sum_{r}\sum_{h}\sum_{i\in\mathcal C^r_{t,h}}\big(\pi^r_{i,h}\odot(\mathbf 1,\;y^r_{i,h})\big)\otimes e^{\lambda^r_{i,h}}
$$

$$
\textbf{(3) read}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=\Big(L G_\tau M_tq^r_t,\;(LG_\tau)^{\odot2}\big[(\tilde\Lambda_t^{\odot-1}+M_t^{\odot2})\,q^r_t-(M_tq^r_t)^{\odot2}\big]\Big)\oplus D_\theta\Big(\mathrm{VIB}\big(\Pi[M_tq^r_t;\,\tilde\Lambda_t^{\odot-1}q^r_t;\,M_t^{\odot2}q^r_t;\,c^r_t]\big),\kappa_t,\varphi(\tau)\Big),\quad q^r_t=e^{\lambda^r_{t,0}}\big|_{O=O_{\rm ctx}}
$$

- **(1)** is EG2's per-moment latent-cause filter, now **carried in log space**. The previous log-posterior is the prior; the newly lived bin is the evidence. At the first closing the prior is the finite Chinese-restaurant prior over the pool: lived counts ñ plus the new-cause mass α_i/K. What is stored between closings is λ = log a, in fp32. So no logarithm of a stored probability is ever taken (CCEG1 EG2-S1).
- **(2)** is the M-step: forgetting toward the population, then the conjugate write. Each closing moment writes its bin with its own posterior e^λ.
- **(3)** is the predictive mixture for a moment born now, given only its context: line (1) at h = 0 with the context rows observed. The spread is the mixture's total variance, with each cause's observation noise inside (Λ̃⁻¹ = Λ⁻¹ + ω).

**What changed in meaning, in one place (★ in the where-list):**
1. **The carry is a log-posterior in fp32.** Under `lik = off` (the nesting) the table is bypassed, which makes the EE1-C/slot nesting exact by construction (CCEG1 EG2-S1; CCEG2 S1).
2. **The likelihood is evaluated residual-first ("direct form").** EG2 expanded the square into three contractions, which cancel catastrophically in fp32 when causes are certain. That is a new finding of this file, §2.6.
3. **The future-row likelihood is tempered by the moment's pooling share w_i** (O ← w_i O on future rows), so the E-step and the M-step use one observation model (CCEG1 EG2-m2).
4. **α's operator levels are scale-free:** α = A_rel·(N + 1) at overlay and α_floor,rel·(N + 1) at erase, with N the pool's lived seconds. Erase is labelled a **construction** and overlay a **level** (CCEG3 EG2-S1).
5. **The per-moment noise head is recomputed at closing from the moment's stored birth context** (EH1's record field; CCEG2 H1).

---

Designer EH2, round EH, 2026-12-21. Slot (op-round-EH/00-brief.md, EH2 row): **causes, numerically safe and scale-free**, deepening EG2. Every item in the row is covered:
- the log-posterior table (CCEG1 EG2-S1);
- the nesting test exact (CCEG2 S1), by bypassing the table when the likelihood is off, with the fp32 table as well;
- overlay scale-free, α = A_rel·(N + 1), with erase labelled a construction and overlay a level (CCEG3);
- the likelihood tempered by w_i (CCEG1 m2);
- `ctx_at = last` at the gate, and the refiling log (CCEG1 m1);
- the far-bin comparison reported from the L = 1,200 run with checkpoints every 10 (CCEG2 minor 1, H5);
- the α head's gradient per `cause_birth` level (CCEG2 minor 4);
- written against EH1's interfaces (§1).

Every other objection from the three EG critics against EG2 is answered with a repair in §12.

**Read:**
- the EH brief;
- problem-core-operation.md (both decisions, the 2026-12-21 section in full);
- brief.md (Goal, Principles);
- the top of report.md (summary, the open list with its context notes through round EG, Report 132);
- critic-CCEG1, CCEG2 and CCEG3 (EG2's sections in full, and the shared facts H1–H7 and H1–H3);
- EG2 in full;
- EG1: the equations, the hosted settings, where-list changes, ring records, modules, flags, u, the interface, tests, G5 table and rows;
- EG6 §3.3 (u) and §4.6, §5.5 (floor, `cause_birth`).

Shapes are EG2's and EG1's, which cite training/data/loader.py; I did not need to reopen it. **No data was opened. Nothing was trained, simulated or run on data.**

**Primary sources.** As EG2 used them, read in the original by EF4 and not reread here: Gershman, Blei and Niv 2010; Gershman, Monfils, Norman and Niv 2017; Adams and MacKay 2007; Harrison et al. 2020 (MOCA); Lee et al. 2020 (CN-DPM). **From memory, and said so where used:**
- the log-space forward recursion as standard HMM practice (Rabiner 1989, the scaling discussion);
- tempered ("power") likelihoods in generalised Bayes (Grünwald 2012, "safe Bayes"; Bissiri, Holmes and Walker 2016);
- √n gradient checkpointing (Chen, Xu, Zhang and Guestrin 2016, arXiv 1604.06174).

None is load-bearing for an identity. Each identity is derived in the text.

**Private checks** (/tmp/claude-0/EH2/; not evidence; the text derives what each confirms):
- chk.py:
  1. the log carry with a w-tempered likelihood equals the joint tempered posterior with cause states held fixed (2,000 cases, 2.3·10⁻¹⁴);
  2. a 200-nat gap: the probability carry stores 0 in fp32 (so its log is −∞ and its backward pass is 1/0), while the log carry stores −204.8, with a finite Jacobian (I − softmax);
  3. at the scale-free levels, P(new cause at equal fit) is constant in N from N ≈ 10/A_rel on, while at EG2's fixed A it falls from 0.46 at N = 10 s to 6·10⁻⁴ at N = 10⁵ s;
  4. the own keep statistic −log(1 − b̃) in log space equals the direct form (2.7·10⁻¹¹);
  5. the erase bar log(K ñ/α) stays at 18.67 nats at every N with the relative floor; with the fixed floor it grows to 32.5 nats at N = 10⁶ s.
- chk_lik2.py: **EG2's expanded likelihood against the direct form, in fp32 against an fp64 reference,** on 130 rows with causes within O(1) nats of each other. The largest error in log-likelihood differences:
  - expanded: 1.6 nats at Λ̃ ≈ 10⁴ with targets near 5 SD; 216 nats at Λ̃ ≈ 10⁶; 3,300 nats at Λ̃ ≈ 10⁶ with targets near 20 SD;
  - direct: at most 2.7·10⁻³ nats in every cell.
- count.py: parameters, state and the memory arithmetic of §3. len.py: CCEG1's token script.

### The objects (EG2's, with ★ where this file changes them)

- **M = H ⊘ Λ** is the map. **Λ** is its certainty per association. W₀, Λ₀ ∈ ℝ^{P′×K} are trained population parameters, and η₀ = (Λ₀, Λ₀ ⊙ W₀). Column j of (W₀, Λ₀) is a learned prototype. The prior is a **finite Dirichlet mixture with learned prototypes**. The state is stored as (M, Λ), EH1's layout. Line (2) is evaluated in natural form inside `cause_write` and converted back (test C1).
- **Rows:** EG1's 910 future rows, [o, h, c] = person in seat order × bin × 65 live channels, plus D = 64 context rows holding the codes of the moments filed into each cause. P′ = 974.
- ★ **The birth record of moment i** is one record of EH1's ring, written at birth:
  - **EH1's birth-context field c_{w,i}** (fp16, 512 per seat). Under D172 it equals c_i. Under a strict K4 reading it is the write context.
  - **The code x̃_i = LN(W_x c_i) ∈ ℝ⁶⁴ and the new-cause logit ā_i**, computed at birth from the context that the K4 reading names (§8.2) and stored (65 fields, bf16).
  - EG2's stored noise logits a_{ω,i} are gone. **The noise head is recomputed at every closing from c_{w,i}** with the current head weights (CCEG2 H1).
  - c_{w,i} is the moment's birth context, which has seen nothing of the moment's future. So every per-moment weight is still decided before the moment is seen (CCEF3 G1; test C18). The far-bin noise heads now get gradient from every closing (test C32).
- ★ **The cause table** (the carry of line (1)): λ ∈ ℝ^{R×2×K}, R = 640 positions at 100 ms, **fp32 log-posteriors**. Row (i mod R, r) holds λ^r_{i,h} after moment i's latest closing. It is indexed by the global moment index (`pos`) the schedule emits, so no new pointer is needed.
- **The observation of a closing** (moment i, seat r, bin h): y^r_{i,h} ∈ ℝ^{P′}.
  - On the 130 bin-h rows it is the lived target: under `pool`, the pooled Ȳ^r_h of the moments closing together (lived-time shares w_i); under `split`, the moment's own. Flagged moments use unclipped targets.
  - On the context rows it is x̃_i at bin 0 (or at the moment's last closing under `ctx_at = last`). It is 0 elsewhere.
- ★ **O, the weighted mask of line (1),** ∈ [0, ∞)^{P′}:
  - **on the bin-h future rows: w_i · m ⊘ τ_{y,g}**. Here m is presence with the K4 masks of §8.2, τ_{y,g} a learned temperature per row group, and **w_i the moment's lived-time pooling share** (1 under `split` or when it closes alone; CCEG1 m2);
  - on the context rows, at bin 0 only: 1/τ_c (not tempered: the code is the moment's own);
  - 0 elsewhere;
  - **under `cause_birth = erase`: the context rows at bin 0 only, and 0 on every future row at every bin**;
  - at the read, O_ctx is the context rows at 1/τ_c.
  - No closing ever scores against its own evidence (test C19).
- **Λ̃ = (Λ̄^{⊙−1} + ω̄)^{⊙−1}**, the predictive precision for the closing writer.
  - ω̄ is the harmonic pool, weighted by w_i, of the closing moments' noises ω_{i,p} = max(ω_min, softplus(a_ω(c_{w,i})_{g(p)} + b_{ω,p})) on future rows.
  - The context rows carry the static noise ω_ctx,p = softplus(b_{ω,p}).
  - Λ̃ ≤ min(Λ̄, 1/ω̄) entrywise. Under the numerical floor ω_min = 10⁻⁶ (at "off" and "learned"), certain causes reach Λ̃ ≈ 10⁴–10⁶. That is the range in which EG2's expanded likelihood fails (§2.6).
- **ñ_j = (1/D) Σ_{p∈ctx} ω_ctx,p (Λ_pj − Λ₀_pj)₊**, the lived seconds filed into cause j, decaying with everything else (EG2's count; a distance-dependent CRP with a learned kernel).
- ★ **N = Σ_j ñ_j**, the lived seconds the pool holds (no gradient where it enters α's level map). It is a read of η, not a state.
- ★ **α_i, the new-cause mass in lived seconds,** by `cause_birth` (§8.4). The operator's level **replaces** the head and never multiplies it:
  - learned: max(exp(ā_i), α_rel,floor · (N + 1));
  - **erase (a construction):** α_rel,floor · (sg N + 1), with α_rel,floor = 10⁻⁶;
  - **overlay (a level): A_rel · (sg N + 1)**, with log A_rel drawn uniformly on [log 1/16, 0] in training and evaluated at A_rel ∈ {1/16, 1/4, 1}.
  - sg is stop-gradient: the network cannot move a level's α by changing its own counts.
  - α enters only line (1)'s initial prior and the read's prior.
- **π^r_{i,h} ∈ ℝ^{P′}**, the evidence per row:
  - on bin-h rows: π = (1 − ℍ) ⊙ s ⊙ m ⊙ φ_h · w_i · ς_{i,h} ⊘ ω̄. Here φ_h = min(1, ΔT_h/w_h) is EH1's evidence clock, ς is the singular-evening factor (override semantics; keep first; §8.3), s is the operator's write factors (applied once, in m), and ★ **ℍ is hold, its own bit** (§8.3; held entries take none);
  - on the context rows at bin 0 (or the last closing): π = ς_{i,0} · w_i · ΔT₀ / (1 s · ω_ctx). Context rows are never held;
  - 0 elsewhere.
- **ρ_t = exp(−Δt^{clock} r)**, r = max(r_min, r_lo + softplus(a^{row}_g + a^{slot}_j + b_{ρ,p})). ★ r_min is the permanence floor, at the gap-law-spanning levels of §8.5. Rates come from c_t and are carried for the next step. They are forgetting rates, not per-moment weights. The drain on its object is added on gap steps.
- **(1, y) ⊗ e^λ** places π ⊙ 1 into the Λ half and π ⊙ y into the H half, each spread over causes by e^λ ∈ Δ^{K−1}.
- **q^r_t**: line (1) at h = 0 for a moment born now, with O = O_ctx, observation x̂_t = x̃_t + G_need d_t (need shifts only the read query; zero and frozen on Seamless), prior log(ñ + α_t/K), and noise ω_t from the present context.

### Where-list (one named primitive or head each)

- **Context:** c^r_t = MLP_θ(LN(x^r_t)), a stated MLP 515 → 640 → 512 (GELU), deterministic. x^r_t has 515 inputs:
  - both embeddings e (256);
  - the bin-0 innovation of both people for the moment closing bin 0 this step, against its pre-outcome posterior, times m (130);
  - the prior read P_m(LN(M̄ q_{t−1})) (64);
  - 18 summaries: 14 row-group log within-cause variances at q_{t−1}, the log between-cause variance, H(q_{t−1}), the last closing's birth statistic, and ★ **log(N + 1)**, so the learned α head can represent an absolute or a relative birth mass;
  - κ (6);
  - ★ u (40): harness v6's 39-slot `OperatorRows` layout plus one owed slot for the overlay level code (§2.3);
  - the role bit (1).
- **The write context c_w:** the same MLP and heads on x_w, with his K4-covered groups removed. It is computed for every stream in the K4 phase and selected per stream with `tree_where` (CCEG2 H4).
- **Heads of c:** code W_x (64, LayerNormed); ā (1); a_ω (14; ★ evaluated at closing on c_{w,i}); the forgetting heads a^{slot} (128) and a^{row} (15).
- **Temperatures:** τ_{y,g} (14 row groups) and τ_c, softplus of learned scalars.
- **The pre-outcome log-forecast λ̂_{i,h}:** log softmax(λ_{i,−1} − ½ Σ_ctx …) at h = 0, and λ_{i,h−1} at h ≥ 1.
- **Normalised surprise** ε̃² = (ȳ − M̄ â)² / (â · Λ̄^{⊙−1} + ω̄) per row, against her own forecast before the outcome (â = e^{λ̂}).
- **ς:** EH1's `singular.py` in full: off; learned (the predictive Student-t weight); dilute at ℓ (the Huber factor in rsqrt form, data clip ±2ℓ); keep at a percentile level with budget n. The keep check comes first.
- ★ **The own keep statistic ν̃_{i,h} = −log(1 − b̃_{i,h})**, in nats of novelty, no gradient.
  - b̃ is EG2's birth mass with the trained head and this bin's full outcome: Σ_j a°_j (α°_i/K)/(ñ_j + α°_i/K), with a° = softmax(log(ñ + α°_i/K) + the bin's full log-likelihood, untempered) and α°_i = exp(ā_i).
  - It is computed in log space as ν̃ = −logsumexp_j(log a°_j + log ñ_j − log(ñ_j + α°_i/K)). It is finite as b̃ → 1, and unbounded above, so its running percentiles are informative.
  - It is the same function at every `cause_birth` level (test C23).
- ★ **Trackers** (EH1's tracker class, specified in CCEG2 H2; no gradient; outside the three lines, as the clock is):
  - 128 log bins over [10⁻⁴, 10⁴], per stream × statistic × row group;
  - reset at a life's start, carried across chunks, checkpoint-safe, and reproduced live;
  - a level code at percentile p is active only after ≥ 10/(1 − p) samples.
  - Two statistics here: ν̃ (one group) for the own keep criterion; and |M − W₀| per future row group for hold, **sampled over unheld entries only**, at the closing rows of each closing's most likely cause.
- ★ **Hold ℍ (its own bit; §8.3):** 𝟙[|M − W₀| ≥ κ_h] ⊙ 𝟙[rank_j ≤ n_k] on future rows only.

**Standard primitives used by name:**
- matrix products and einsums; log softmax and softmax over the K causes; log, exp, softplus, logsumexp;
- LayerNorm; one stated MLP;
- elementwise reciprocal, square, max and min; the harmonic mean;
- EH1's predictive Student-t weight and Huber factor; the fixed overlap map G_τ; VIB and the decoder (the harness's);
- EH1's block ring and a circular table, used as attention uses its KV cache;
- top-k and rank (hold, only when drawn);
- EH1's histogram tracker (no gradient).

Nothing else.

### Honest count, for a ruling

- **Three display lines and three assignments:** λ (line 1, carried in a table across the moment's bins), η (line 2), and the read (line 3).
  - M = H ⊘ Λ, Λ̃, ñ, N, λ̂, ε̃, ν̃, ℍ and the level map of α are reads of η, of line (1) and of the operator's row. Each is listed above.
  - The trackers are no-gradient histograms in EH1's harness library. A critic who counts them as a recurrence can use EH1's frozen population-table fallback.
- **Storing log a instead of a changes no rule.** In exact arithmetic, log softmax(λ + ℓ) = log(softmax(log a + ℓ)). Line (1) is the same recursion in its natural coordinate, as an HMM's forward message is kept in log space (Rabiner 1989, from memory). **The count stays 3.**
- **The tempering and the scale-free levels** are definitions of O and α, both already where-list items in EG2. Neither adds a rule. A critic who wanted w_i shown in the line would add one token to line (1).
- **η = (Λ, H):** one rule on a stacked state (CCEF1's ruling, kept by CCEG1).

### Identities (each pinned by a test, §2.8)

- **The log carry is EG2's carry, and is exact sequential Bayes (C15).** If the cause states do not change between a moment's closings, λ after bin h equals log softmax(λ_{−1} + Σ_{h′≤h} ℓ_{i,h′}). This is the log of the posterior that one cause produced the moment's context and all its lived bins (chk.py 1, with tempering).
- **Assumed-density filtering, stated (CCEG1 m1).** With the states changing between closings, line (1) is the online E-step of Gershman et al. 2017.
  - Bins 0…h−1 were written with the belief available when they closed, and are **not refiled** when the belief later moves.
  - So "one cause per moment" means **one belief per moment, filtered**. Cause j's far rows can hold futures of moments whose context went elsewhere.
  - The exact partition would hold every write back to 60 s, which is EE1's waiting form. `ctx_at = last` is the middle arm (gate run), and the refiling log measures the gap (§5.2).
- **Numerical safety, by construction:**
  - λ is finite wherever its inputs are. Neither the forward pass nor the backward pass takes the log of a stored probability (C8′).
  - The only −∞ would come from `prior = key`'s exact zeros. These are written −10³⁰ through a **safe masked log**: log(max(p, 10⁻³⁸)) inside the `where`, so the discarded branch's gradient is finite (C8).
  - log Λ̃ and 1/Λ are safe because Λ ≥ min(Λ₀, Λ_init) > 0. log(ñ + α/K) is finite because α ≥ 10⁻⁶(N + 1) > 0.
- **E and M use one observation model (CCEG1 m2; C27).** Under `pool`, line (2) writes moment i at the evidence w_i π̄_h, and line (1) scores it at likelihood weight w_i. Σ_i w_i = 1 over the moments closing together, so the pooled target is counted **once** across their posteriors, as it is counted once in the write (Σ_i π_{i,h} = π̄_h).
  - Under `split`, or with one closing per bin, w_i = 1 and line (1) is EG2's exactly.
  - This is a power likelihood (generalised Bayes with learning rate w_i). The temperature τ_y stays learned for the rest.
- **The bins of one moment are scored on disjoint rows (C19).** Bin h's likelihood uses only bin-h future rows, which moment i has not written yet. Its context rows are scored only at bin 0, before it writes them.
- **Line (2) in natural parameters equals EH1's (1C/slot) + (2C/slot)** with the address replaced by the responsibility e^λ, forgetting included (C1).
- **The EE1-C/slot nesting at C_max = 4, exact by construction (C2; CCEG2 S1).** Set `prior = key`, `lik = off`, `count_prior = off`, D = 0. Then:
  - **the table is bypassed**: a_{i,h} = a_{i,−1} = sparsemax(ℓ_i/T) is recomputed at every bin from the record. Under EH1's default the key logits are recomputed at closing from c_{w,i}, by the same function EH1's C/slot imports;
  - line (2) writes Σ_i w_i sparsemax(ℓ_i/T) ⊗ π̄(1, ȳ), EE1's pooled step;
  - so **C2 holds bit for bit with pooled targets** (CCEG1 m4's reading). It never passes through a log/exp round trip or a bf16 store.
  - C16 (with `lik = off` the carry equals a_{i,0}) shows the bypass computes what the table would hold in exact arithmetic.
- **Evidence is conserved (C6).** Σ_j e^{λ_j} = 1, so each closing adds exactly π to each row's total certainty across causes. Held entries take none (≤ π).
- **Hull bound (C5).** Every M_pj is the information-weighted mean of W₀_pj and the targets filed into it.
- **The scale-free prior (C28; chk.py 3).** At equal fit, P(new) = (K_free/K) · α/(N + α).
  - At overlay, α = A_rel(N + 1), so P(new) = (K_free/K) · A_rel(N + 1)/(N + A_rel(N + 1)) → (K_free/K) · A_rel/(1 + A_rel). This is **independent of how long she has lived**, so the level means the same in the first hour and after months (CCEG3 S1).
  - At erase, the context-novelty bar against a cause holding all N is log(K N/α) → log(K/α_rel,floor) = 18.67 nats at every N.
  - At learned, α is the head's. It sees log(N + 1), so it can learn a relative or an absolute mass. Which one it learns is the data's answer, not a level.
- **Birth mass.** b_{i,h} = Σ_j e^{λ_{i,h,j}} (α_i/K)/(ñ_j + α_i/K) ∈ [0, 1] can rise late: a moment that looked familiar at 0.1 s can turn out new by 15 s.
- **Occam from the normaliser.** −log Λ̃ rewards a certain cause whose forecast fits and penalises a broad one. Small errors revise the held cause, and large ones open another. The position of the line between them is learned (α at learned, τ, ω, Λ₀, W₀, rates).
- **The read is the mixture's posterior predictive for a new moment (C4):** σ² = Σ_j q_j Λ̃_j⁻¹ + Σ_j q_j(M_j − μ)².
- **Erase is a construction, exact (C17).** Under `cause_birth = erase`, O is the context rows at bin 0 and 0 on every future row. So λ_{i,h} = λ_{i,0} for every h, a function of the moment's code and the state before its future. **The address is decided before the moment is seen.** A contradicting outcome revises in place the cause its context points to.
- **A gap is one step (C7).** π = 0 on gap steps, and forgetting composes. In-flight moments whose bins fall inside a gap are dropped.

### Nestings, exact by flags

| Arm | Flags | What it is |
|---|---|---|
| **EE1-C/slot** | `prior = key`, `lik = off` (table bypassed), `count_prior = off`, `ctx_rows = 0` | EH1's C/slot, bit for bit with pooled targets, at any C_max (C2) |
| **EG2 as written** (numerics aside) | `lik_temper = none`, levels `abs` (EG2's fixed α_floor and A = K s) | EG2's lines; the table in fp32 logs and the direct likelihood change rounding only (C26, C27) |
| **EF4 (per-bin filing)** | `cause_per = bin` | each bin starts from λ_{i,−1}; CCEF1 S1's comparison; tempered as the main arm |
| **no births** | α ≡ α_rel,floor(N + 1), outcome term on | Gershman, Blei and Niv's α = 0 lesion as an architecture |
| **prior-only filing** | `resp_input = context`, α learned | content addressing with counts and context births; the erase level with α learned |
| **no between-cause spread** | `mix_var = off` | σ² from Λ̃⁻¹q only |
| **split closings** | `closing = split` | each closing moment its own target and likelihood; w_i = 1; exact one cause per moment under jitter |

---

## In words

- She keeps a pool of 128 causes. Each holds what she has lived under it: the codes of the moments it produced, what followed them for both people over the next minute, how sure she is of each entry, and how much lived time it has explained.
- A moment belongs to one cause for its whole minute, as a belief that sharpens as the minute is lived. That belief is now kept as log-odds. However sure she becomes that a cause is wrong, the arithmetic cannot break.
- When several moments close together and share one pooled future, each is filed by that future only in proportion to its share of it, the same share with which it is written.
- Whether a contradiction is filed apart or revises in place is learned, or set by the operator. The "apart" setting now means the same thing after an hour and after a year: the chance of opening a new cause at equal fit no longer shrinks as her life fills up. The "in place" setting is exact by construction: the outcome never decides where a moment goes.
- Nothing names a cause, a situation or an emotion.

---

## 1. On EH1's code base: `second = cause`

EH1 freezes EG1's code base as v3. EH2 is its `second = cause` module behind the `Second` interface (EG1 §2.6, as EH1 freezes it). Where EH1's final names differ, the map is by role. **What EH2 uses from EH1, and what it adds behind the interface:**

| EH1 interface item | Use here |
|---|---|
| `rows`, layout | P′ = 974 (`ctx_rows ∈ {64, 32, 0}`) |
| **ring record with the birth context c_{w,s}** (EH1's default field, CCEG2 H1) | read at every closing; the noise head a_ω re-evaluated on it; the key logits re-evaluated on it under `prior = key` (C2); code and ā stored beside it (65 bf16) |
| **in-place, no-gradient storage of c_{w,s}** (proposed to EH1) | the field carries no gradient: CCEG2 H1's recompute trains the head weights, not the encoder through the stored context. So it can be written in place without versions. That is safe for chunks of L ≤ (ring − 600) steps: three 600-step blocks give L ≤ 1,200 (C33). If EH1 versions it with the current block instead, add ≈ 79 MB per checkpoint boundary at B = 64 (§3) |
| `ring_fields`, `update_fields` | the cause table is **not** a ring field. It is the module's own state, [B, 640, 2, K] fp32, indexed by `pos`. EG1's top-8 carried field is not used (EG2's chk 4: a pruned carry loses the cause later bins favour) |
| `weight_heads` | {'om': 14}, recomputed at closing |
| trackers (EH1's class, CCEG2 H2) | two statistics (ν̃; |M − W₀| over unheld entries) |
| **hold as its own bit** (CCEG3 H3) | supported here, on future rows (§8.3). EG1 listed cause × hold as unsupported. EH2 supplies the path and its tests (C31), so the supported-combination row for cause gains hold. If EH1 keeps it unsupported, the hold bit maps to 0 on cause streams and the cells read "not implemented" (EG1's T45 rule) |
| `OperatorRows` (harness v6's 39 slots; v7 from EH6) | imported; EH2 keeps only its code-to-parameter map (§2.3), tested by EH1's T45 equivalent; one slot owed (overlay level code) |
| per-row J_eff dispatch; B = 𝐀diag(Σ̄)𝐀ᵀ in fp64 | **not used**: the cause write is the conjugate slot form, with no joint solve. Stated so the fp64 rule is not mistaken for missing here |
| `td_evidence`, `target = td` | not used. Causes of discounted futures are EH3's join. EH2 supplies the line (1)–(3) module EH3 imports at `target = lived` |
| `forget` (setting C, natural form), `singular.py`, `lived.py` (Y_clip, Y_raw, common flag), schedule with `first` and the chain mask, live twin | imported unchanged |

---

## 2. Code

### 2.1 Modules (behind EH1's `second/` interface)

```
mapfamily/second/cause.py
  birth_prior   log(ñ + α_i/K); α by cause_birth: learned | erase (relative floor) | overlay A_rel (scale-free); sg(N) in levels
  loglik        DIRECT form, residual first; future part per bin and seat, tempered by w_i per closing moment; context part at bin 0
  carry         line (1) on the fp32 log table; table bypass under lik = off; same-step chains
  birth_stat    ν̃ = −log(1 − b̃) in log space, no grad, same at every level
  evidence      π (hold mask, keep first, ς, clock, ω̄ from heads recomputed on c_w); π_ctx
  cause_write   line (2), natural form, stored as (M, Λ); ctx_at first | last
  read_resp, mix_read   line (3)'s q (log space) and the state reads
  logs          refiling TV per bin; effective gain vs |ε̃| at off; rate response at off; α-head grad norm per level;
                births per lived minute per level; table minimum; likelihood magnitude; fp64 spot check
mapfamily/second/cause_table.py   CauseTable: circular [B,R,2,K] fp32, gather/put by global moment index, detach at chunk ends
tests/cause/    C1–C35 (§2.8)
```

Everything else comes from EH1: `forget` in setting C, `writers`, `singular.py`, `hold.py` (with the tracker over unheld entries), `context.py` (build_x, build_xw, per-stream select), `keys.py` (for the nesting), `levels.py`, the trackers, `recipe.py`, and the checkpoint driver (with the two-level option of §5.1, proposed for EH1's `core.py`).

### 2.2 Flags: arms chosen by comparison (one value per run), never by the operator

| Flag | Values (the first is the run's main arm, not an operator default) | What it selects |
|---|---|---|
| `cause_per` | moment \| bin | the carried prior (line 1), or EF4's per-bin filing |
| `closing` | pool \| split | shared pooled target, or each closing moment its own |
| ★ `lik_temper` | w \| none | future-row likelihood × w_i (CCEG1 m2), or EG2's untempered form |
| `prior` | crp \| key | log(ñ + α/K), or EE1's sparsemax key (the nesting) |
| `count_prior`, `lik` | on \| off | the count term; the likelihood term (off bypasses the table) |
| `resp_input` | context+outcome \| context | the prior-only-filing arm |
| `ctx_rows` | 64 \| 32 \| 0 | D |
| `ctx_at` | first \| last | context rows written at bin 0 with λ_{i,0}, or at the last closing with the final posterior (**a gate run**, CCEG1 m1) |
| `mix_var`, `read_noise` | on \| off | the between-cause variance; Λ̃ or Λ in the read |
| `score_lik` | gauss \| student | the log-likelihood of line (1) |
| `surprise_feed` | off \| on | the feeds into rates and ω, at learned only (EH1's rule) |
| ★ `rate_input` | full \| masked | the rate heads read c, or a context with the bin-0 innovation and the birth statistic zeroed (one extra MLP pass); a **labelled arm** for CCEG3 H1, gate only |
| `maps` | one \| two | one pool for both seats, or one per seat |
| ★ `table_dtype` | fp32 \| bf16 | the log table's storage. bf16 holds log values clamped at −10⁴ and is a memory fallback only (its rounding of log a near 0 is ≈ 0.4 % in probability, as EG2's was) |
| ★ `lik_eval` | direct \| expanded | **expanded exists for test C26 only** (EG2's form, kept to show the difference); it is never trained |

### 2.3 Operator rows (configurations; drawn per stream; in u)

- u is harness v6's 39-slot layout (EG6 §3.3), imported through `OperatorRows` (CCEG2 H3), or v7's when EH6 freezes it.
- EH2 owes one slot: **the overlay level code** z_A = 1 + log₂(A_rel)/4 ∈ [0, 1] (A_rel ∈ [1/16, 1]), zero unless `cause_birth = overlay`. It is listed for EH6.
- EH2's map from the codes:
  - `cause_birth` one-hot → the α level map;
  - the floor code → r_min at the levels of §8.5;
  - the hold bit → ℍ (its own bit);
  - `keep.decay` → held entries' factor;
  - `keep_vs_floor`;
  - the criterion bit (common, own) → the keep statistic: the harness's flag, or ν̃;
  - the K4 one-hot and form bits → §8.2;
  - 1/ℓ, the learned bit → ς;
  - the store codes → zeros (no store under cause).
- **None has a chosen value.**

### 2.4 Tensors

**State per stream** (count.py)

| Tensor | Shape | Type | Numbers |
|---|---|---|---|
| M, Λ | [974, 128] each | fp32 | 249,344 |
| ★ cause table (log-posteriors) | [640, 2, 128] | **fp32** | 163,840 |
| birth records: code, ā | ≤ 3 × [600, 2, 65] | bf16 | ≤ 234,000 |
| EH1's c_w field (no gradient, in place) | ≤ 3 × [600, 2, 512] | fp16 | ≤ 1,843,200 |
| trackers | 15 × 128 | fp32 | 1,920 |
| q_{t−1}, rates for the next step | [2, 128]; [15] + [128] | fp32 | 399 |

About 2.5 M numbers (≈ 5.8 MB) per stream, of which 3.7 MB is EH1's c_w field. Without it, ≈ 0.65 M numbers (≈ 2.1 MB), against EG2's 0.70 M (1.9 MB). It does not grow with the life lived.

**Per step (B streams, both seats):**
- e, e_w [B, 2, 128]; κ [B, 6]; u [B, 40]; dt, gap, reset [B];
- the schedule slice, `first` [B, 7, 4] and the chain mask;
- records gathered: c_w [B, 7, 4, 2, 512] (no gradient), code and ā [B, 7, 4, 2, 65];
- carried log-posteriors [B, 7, 4, 2, K];
- the residual R and Λ̃ per seat [B, 2, 2, 7, 65, K];
- log-likelihood ℓ, future part [B, 7, 4, 2, K] after tempering (shared part [B, 7, 2, K]), context part [B, 4, 2, K];
- new log-posteriors λ [B, 7, 4, 2, K]; evidence π [B, 7, 4, 2, 2, 65] and π_ctx [B, 4, 2];
- q [B, 2, K]; the read vector r [B, 2, 848]; mu_lin, var_lin [B, 2, 2, 7, 69].

### 2.5 Forward pass (29 lines)

```python
# B streams; seats s=0 her, 1 him; rows: future (o,h,c) = 2x7x65 = 910, then context D=64 -> 974; K=128 causes; C_max=4
def cause_step(inp, sch, st, W, cfg):                                    # EH1 `second='cause'`; pure, checkpoint-safe
    st = tree_where(inp.reset, W.init_state(), st)                       # new life: M=W0, Λ=Λ0, table 0, trackers reset
    M, Lam, blk, lam_t, trk, qp, rt = st                                 # lam_t [B,640,2,K] fp32 log-posteriors
    u = W.rows(inp.u); Tg = cfg.absence_clock(inp.dt, inp.gap, u)        # OperatorRows (v6/v7); own.time's Δt
    Hh = W.hold(M, trk.hold, u)                                          # own bit; future rows; κ_h from the unheld tracker
    Mb, Lb = W.forget(M, Lam, Tg, rt, inp.gap, Hh, u)                    # (2) first half: r ≥ r_min; keep.decay; keep_vs_floor
    rec = blk.gather(sch.pos)                                            # c_w (no grad), code, ā of closing moments
    wb = W.harm_pool(sch.w, W.head_om(rec.cw))                           # ω̄: noise heads recomputed at closing (H1)
    ll, llc, lls = W.loglik(sch.Y, sch.m, sch.w, rec.code, Mb, Lb, wb, u)  # direct; × w_i [B,7,4,2,K]; ctx [B,4,2,K]; shared lls
    N = W.count(Lb).sum(-1).detach()                                     # lived seconds in the pool [B]
    l0 = W.birth_prior(Lb, rec, N, u)                                    # log(ñ + α_i/K): learned | erase | overlay A_rel(N+1)
    lp = l0 if not cfg.lik else where(sch.first, l0, lam_t.gather(sch.pos))  # C2: table bypassed when lik is off (exact, C16)
    lh = log_softmax(lp + cfg.bin0(llc), -1)                             # λ̂: pre-outcome log-forecast (prior + context)
    lam = log_softmax(lh + sch.chain(ll), -1)                            # (1): the moment's log-posterior, carried
    lam_t = lam_t.put(sch.pos, lam, valid=sch.w > 0)                     # the carry, fp32, out of place
    nu = W.birth_stat(Lb, rec, N, lls, llc)                              # ν̃ = −log(1 − b̃), log space, no grad, every level alike
    trk = trk.update(own=nu, hold=W.hold_sample(Mb, Hh, lam), valid=sch.w > 0)   # trackers as state (EH1; H2)
    pi, pc = W.evidence(sch, wb, rec, trk, nu, Hh, u)                    # (1-ℍ)·s·m·φ·w·ς/ω̄ (keep first); ς·w·ΔT0/ω_ctx
    dL, dH = W.scatter(pi, pc, sch.Y_keep, rec.code, lam.exp(), cfg)     # Σ (π ⊙ (1,y)) ⊗ e^λ; ctx_at first | last
    Lam = Lb + dL; M = (Lb * Mb + dH) / Lam                              # (2): natural form, stored as (M, Λ)
    x = W.build_x(inp, Mb, Lb, qp, sch, lh, lam, nu, N, u)               # [B,2,515]: + log(N+1)
    hd = W.heads(W.mlp(LN(x)))                                           # c and heads: code, ā, a_ω, rates
    hw = tree_where(W.strict(u), W.heads(W.mlp(LN(W.build_xw(inp, Mb, Lb, qp, sch, N, u)))), hd)  # c_w per stream (H4)
    q = W.read_resp(M, Lam, hd, N, u).exp()                              # (3)'s q: line (1) at h=0 in log space, then exp
    o, v, vw, m2 = W.mix_read(M, Lam, q, W.head_om(hd.c), cfg)           # Mq; (Λ̃⁻¹+M²)q−(Mq)²; Λ̃⁻¹q; M²q
    r = cat(W.Pi[0](o), W.Pi[1](vw), W.Pi[2](m2), hd.c, -1)             # [B,2,848] -> harness W_z, VIB, D
    blk = blk.write(sch.head, W.birth_record(hd, hw, u))                 # code, ā from the reading's context; c_w (no grad)
    return (r, W.L(o), (W.L * W.L)(v)), (M, Lam, blk, lam_t, trk, q, W.rates(hd, hw, u))
```

`build_xw` is evaluated only on chunks in the K4 phase. Outside it, `hw = hd` by a per-run branch, not a per-stream one.

### 2.6 The helpers that changed, and the numerical finding

```python
def loglik(Y, m, w, code, Mb, Lb, wb, u, W):                 # line (1)'s evidence, residual first
    At = W.pred_prec(Lb, wb)                                  # Λ̃ [B,2s,2o,7,65,K] ≤ 1/ω̄ (fp32)
    O  = W.resp_mask(m, u) / W.tau_y                          # [B,2s,2o,7,65]; zero on every future row under erase
    R  = Y[..., None] - Mb[:, None, :910].view(-1, 1, 2, 7, 65, W.K)  # residual: the misfit, never y² and M² apart
    lls = -0.5 * einsum('bsohc,bsohcj->bhsj', O, At * R * R - log(At))  # [B,7,2,K], shared by the bin's closings
    ll = lls[:, :, None] * w[..., None, None] if cfg.lik_temper == 'w' else lls[:, :, None].expand(-1, -1, 4, -1, -1)  # × w_i
    Rc = code[:, 0, ..., None] - Mb[:, None, None, 910:]      # context residual [B,4,2,D,K]
    llc = -0.5 / W.tau_c * (W.pred_prec_ctx(Lb)[:, None, None] * Rc * Rc - log(W.pred_prec_ctx(Lb))[:, None, None]).sum(3)
    return ll * cfg.lik, llc * cfg.lik, lls * cfg.lik          # score_lik = student swaps the Gaussian term (same shapes)

def birth_prior(Lb, rec, N, u, W):                            # λ_{i,-1}: the only place α enters a write
    if W.cfg.prior == 'key': return safe_mlog(sparsemax(W.key_logits(rec.cw) / W.T))   # EE1 nesting; log(max(p,1e-38)) then where
    a_rel = W.rows.alpha_level(u)                              # erase: 1e-6 | overlay: A_rel | learned: None
    al = where(a_rel is None, maximum(exp(rec.na), 1e-6 * (N + 1)), a_rel * (N + 1))     # N detached: levels are not learnable
    return log(W.count(Lb)[:, None, None, None] * W.cfg.count_prior + al / W.K)
```

**The numerical finding (a new serious objection to EG2, repaired here).** EG2's `loglik` expanded the square: Σ O Y² Λ̃ − 2 Σ O Y Λ̃ M + Σ O(Λ̃ M² − log Λ̃).
- Each term is of size O Λ̃ y². Their difference, the misfit, is small exactly when a cause fits well. In fp32 the absolute error is about 10⁻⁷ · Σ_p O Λ̃ y², whatever the fit.
- Λ̃ reaches 10⁴–10⁶ for certain causes under ω_min = 10⁻⁶ ("off" and "learned").
- At those sizes the error in log-likelihood **differences between competing causes** is of the order of nats to hundreds of nats (chk_lik2.py: 1.6 nats at Λ̃ ≈ 10⁴ with targets near 5 SD; 216 at Λ̃ ≈ 10⁶). That is enough to file a moment by rounding.
- It strikes **exactly the causes that are certain and fit**: the established causes that the overlay-or-erase line is about.
- **The direct form** forms the residual first. Its error is proportional to the misfit itself: ≤ 3·10⁻³ nats in every cell of the same check.
- **Cost:** EG2's expanded form already materialised Λ̃ and Λ̃ ⊙ M per seat at [B, 2, 2, 7, 65, K]. The direct form materialises Λ̃ and R at the same shape, so the cost is equal.
- Under `split`, the residual is per moment (×4). It is computed in a loop over the C_max slots, gate only.
- **Test C26** pins it against an fp64 reference. **The spot log** recomputes one stream's ℓ differences in fp64 every 10⁴ steps.
- **Remaining sensitivity, stated:** at "off", a frame hundreds of SD out on a row where all causes share M and Λ̃ makes the choice among those causes depend on the other rows at fp32 resolution of the large common term. Centring over causes per row before summing did not help in the check (the error is in the term itself). QC-flagged frames enter at presence 0. The fp64 spot log reports such steps. No repair is claimed beyond that.

```python
def birth_stat(Lb, rec, N, lls, llc, W):                       # ν̃ = −log(1 − b̃): nats of novelty, no grad
    al = maximum(exp(rec.na), 1e-6 * (N + 1)); nt = W.count(Lb)
    lo = log_softmax(log(nt + al / W.K) + lls[:, :, None] + W.cfg.bin0(llc), -1)   # untempered full outcome
    return -logsumexp(lo + log(nt) - log(nt + al / W.K), -1).detach()           # log(nt)=-inf for empty columns: excluded
```

### 2.7 Initial state and initialisation

EG2's, with:
- the table zeroed (never read before written; `first` selects the prior);
- trackers empty and inactive until warm;
- the learned new-cause bias at log α = 0 (α = 1 lived second);
- the log(N + 1) input's weights at 0, so training starts from EG2's absolute head.

### 2.8 Unit tests (code tests, not experiments; nothing trains until all pass)

Tolerances are fp64 unless stated. **C1–C25 are EG2's, kept with the amendments marked.**

| # | Test | Pins |
|---|---|---|
| C1 | line (2) in natural form = EH1's `forget` (C) then `slot_C` with A → e^λ (10⁻¹²) | natural form inside EH1 |
| **C2** ★ | `prior = key`, `lik = off` (**table bypassed**), `count_prior = off`, D = 0: 600 steps with jitter (≤ 4 closings per bin) equal EH1's C/slot step **bit for bit with pooled targets**, EH1's key recompute imported | CCEG2 S1; CCEG1 m4 |
| C3 | equal likelihoods: P(new) = (K_free/K)·α/(N + α) | finite CRP prior |
| C4 | σ² of line (3) = Σ_j q_j(1/Λ_j + ω_t + (M_j − μ)²) | read with ω |
| C5 | hull, 10⁵ random steps, every level | hull |
| C6 | Σ_j ΔΛ_pj = π_p without hold; ≤ with hold | evidence |
| C7 | a gap of Δt = n substeps of Δt/n at held rates | gap |
| **C8** ★ | forward and every gradient finite at a reset, after a gap, at the relative α floor, with zero closings, zero presence, every singular-evening and `cause_birth` level, **and with `prior = key`, `lik = on` (safe masked log: no NaN from the discarded `where` branch)** | NaN guards |
| **C8′** ★ | **a forced 200-nat gap between causes at bin 0, and a cause at −10⁴: forward and gradient finite over the next six bins; the bf16 fallback clamps at −10⁴ and stays finite** | CCEG1 EG2-S1 |
| C9 | permuting causes permutes λ, q and the state, and leaves every output unchanged | exchangeability |
| C10 | seat swap with the role bit flipped gives the same update | tied seats |
| C11 ★ | K4 compliance (§8.2), with c_w selected **per stream by `tree_where`** equal to a sub-batched run bit for bit | K4; CCEG2 H4 |
| C12 | checkpointed and plain chunk forwards give identical states and gradients | pure step |
| C13 | b, b̃ ∈ [0, 1]; ν̃ ≥ 0; on a fresh state b = b̃ = 1 and ν̃ = +∞ is reported as the tracker's top bin | birth mass |
| C14 | leak test with the records, the c_w field and the table | H3 (leaks) |
| C15 | with states frozen between closings, λ after bin h = log softmax(λ_{−1} + Σ_{h′≤h} w_i ℓ_{h′}) | one belief per moment, filtered |
| C16 | `lik = off`: the table, if read, holds λ_{i,0} at every h (exact in fp64), so the bypass computes the same posterior | the carry is a prior |
| C17 | erase: λ_{i,h} invariant to every future target of the moment and equal to λ_{i,0}; α ≡ 10⁻⁶(N + 1) in every prior, write and read | erase is a construction |
| **C18** ★ | G1 at `innovation_bound = off`: perturbing a closing's own target leaves π (every row), ω (recomputed from c_w at closing), w_i, ς ≡ 1 and Σ_j ΔΛ_pj unchanged; code and ā unchanged; under erase, λ unchanged too | "off" |
| C19 | rows scored at closing (i, h) received no evidence from moment i before it | no self-scoring |
| C20 | a same-step chain equals two sequential updates on the same M̄ | chains |
| C21 | live scheduler, trailing sums, table, **trackers and the c_w ring** reproduce training bit for bit | live parity |
| **C22** ★ | at erase and overlay the operator's α replaces the head, **and no gradient reaches the ā head or N through α** (sg N); at learned it does | override semantics; CCEG2 minor 4 |
| C23 | ν̃ is the same function of (state, head, outcome) at every `cause_birth` level | one keep statistic |
| **C24** ★ | structural guard at `seek.forecast`: no module outside the decoder consumes a linear functional of M or Λ; no gradient reaches the codes from any act-selection path. **Labelled: this forbids every act path, which is broader than the record's "off" form (the interventional direct effect)** | guard, labelled broader |
| C25 | shape asserts at B ∈ {1, 3}, n_m ∈ {1, 2}, `closing` ∈ {pool, split} | no silent broadcast |
| **C26** ★ | the direct likelihood's cause differences match an fp64 reference to 10⁻² nats for Λ̃ ∈ [1, 10⁶] and targets to 20 SD; the `expanded` form is run beside it and its error logged (expected to fail the same bar; §2.6) | the numerical finding |
| **C27** ★ | tempering: with one closing or under `split`, `lik_temper = w` equals `none` bit for bit; under `pool`, Σ_i w_i = 1 and each moment's ℓ equals w_i times the shared ℓ | CCEG1 m2 |
| **C28** ★ | scale-free levels: P(new) at equal fit matches (K_free/K)·A_rel(N + 1)/(N + A_rel(N + 1)) at N ∈ {0, 10³, 10⁶}; the erase bar is 18.67 nats at each; at learned the head's α passes unchanged above the floor | CCEG3 S1 |
| **C29** ★ | ν̃ in log space equals −log(1 − b̃) where b̃ < 1 − 10⁻⁹, and is finite and monotone as b̃ → 1 | keep statistic |
| **C30** ★ | trackers: reset at a life's start; level inactive below 10/(1 − p) samples; checkpoint-safe; live parity; **hold's tracker never samples held entries** | CCEG2 H2; brief |
| **C31** ★ | hold, its own bit: held entries take no evidence and follow `keep.decay` and `keep_vs_floor`; context rows are never held; hold bit 0 equals a run without hold bit for bit; the hold bit is independent of `keep.decay` | CCEG3 H3 |
| **C32** ★ | the noise head recomputed at closing equals its birth-time value at unchanged parameters; at decimation 1 a bin-6 write sends gradient to the a_ω head | CCEG2 H1 |
| **C33** ★ | the in-place c_w ring: every record read in a chunk was written ≥ 0 and < (ring − L) steps before (asserted on a write-generation counter); checkpointed recompute equals plain forward at L = 1,200 | memory repair |
| **C34** ★ | two-level checkpointing (inner 10, outer 100) equals plain forward and gradients at L = 1,200 | long run |
| **C35** ★ | the refiling log equals its definition; under `ctx_at = last` the context rows are written once, at the last closing, with the final posterior | CCEG1 m1 |

EH1's interface tests for cause (EG1's TC1–TC9, renumbered by EH1) are implemented by C1, C2, C3, C4, C15/C16, C5–C8, C11, C17/C22 and C18, in that order.

---

## 3. Shapes, parameters, cost and memory

### Parameters (P′ = 974, K = 128, D = 64, c = 512; count.py)

| Parameter | Shape | Count |
|---|---|---|
| W₀ | 974 × 128 | 124,672 |
| log Λ₀ (row ⊕ column); b_ρ, b_ω per row; τ_y (14), τ_c; new-cause bias | | ≈ 3,100 |
| LN on x; MLP 515 → 640 → 512 | | 659,462 |
| heads: code 64, ā 1, a^{slot} 128, a^{row} 15, a_ω 14 | 512 × 222 + biases | 113,886 |
| P_m with its LayerNorm (910 → 64) | | 60,124 |
| Π (three reads, 130 → 16) | | 6,288 |
| L (65 → 69) | | 4,554 |
| G_need | D × n_d | 0 (zero, frozen) |
| **Core total** | | **≈ 0.97 M** (972 k; EG2 0.97 M) |

### Cost per step (both seats); PK′ = 124,672 multiply-adds

| Item | EG2 | EH2 | Notes |
|---|---|---|---|
| forget | 8 | 8 | |
| Λ̃ per seat | 3 | 3 | |
| line (1) at closings | 8.9 | 8.9 | direct form: R and At·R·R − log At, the same count as the expansion's three contractions |
| tempering | — | 0.1 | one multiply per closing moment and cause |
| the table (gather, put) | 1.3 | 2.6 | fp32: twice the bytes |
| ñ, N, b̃/ν̃ | 0.2 | 0.3 | logsumexp |
| noise head at closing | — | 0.1 | 7 × 4 × 2 × 512 × 14 per stream-step |
| trackers | — | 0.1 | ≤ 7 k samples per stream-step, bincount |
| write | 4 | 4 | |
| reads | 9 | 9 | |
| **map total** | **≈ 35 PK′** | **≈ 36 PK′ (4.5 M)** | +4 % |

With the encoder, heads and P_m, the total is **≈ 6.2 M multiply-adds per step**, under 0.1 GFLOP/s at 10 Hz live. `rate_input = masked` adds one MLP pass (+1.3 M) on its gate run only.

### Memory for training (my arithmetic from shapes, not measured; count.py)

**The model.**
- Peak ≈ (boundaries) × S + (segment length) × A + L × d + F.
  - S is the state held at a checkpoint boundary. At B = 64 that is M, Λ 64 MB + the fp32 table 42 MB + the current record block 10 MB ≈ **0.117 GB**.
  - A is the per-step activations inside the segment being recomputed, 0.27–0.33 GB (Λ̃ and R per seat and their products, after CCEG2's ≈ 3 × 60 MB).
  - d ≈ 2.5 MB is the per-step read and decoder outputs kept for the loss.
  - F is 2–3 GB fixed (parameters, optimiser, buffers, the c_w ring's 0.24 GB).
- **A correction to EG2's estimate:** its boundary count (33 MB) omitted the (M, Λ) state of 64 MB per boundary. Its totals were nevertheless in range, because its fixed part was generous.

| Run | Checkpointing | Peak (my arithmetic) | With the K4 phase (+1–2 GB) |
|---|---|---|---|
| L = 600 | every 25 | 13.3–15.8 GB | 14.3–17.8 GB |
| L = 1,200 | every 25 | 17.6–20.1 GB | 18.6–22.1 GB |
| L = 1,200 | **every 10, single level (CCEG2 H5 as written)** | **21.9–23.5 GB** | **22.9–25.5 GB: over a 24-GB card** |
| L = 1,200 | **every 10 inside every 100 (two levels)** | **10.5–12.1 GB** | **11.5–14.1 GB** |

**Why single-level checkpointing every 10 is the wrong repair for a heavy-state entrant.** It multiplies the boundaries (120 × 0.117 GB = 14 GB) to save activations (2.7–3.3 GB against 6.8–8.3). The optimum for one level is a segment of about √(L·S/A) ≈ 23 steps.
- **Repair (proposed to EH1's checkpoint driver):** two-level checkpointing in long runs. Outer segments of 100 steps keep 12 boundaries; inside the active outer segment, checkpoints every 10, as the brief asks.
- Cost: one extra forward pass per chunk on those runs (**≈ +25 % time**). The far-bin comparison is then reported from this run (§5.4).
- With EH1's c_w versioned per boundary instead of in place, add 79 MB per boundary. Two-level checkpointing then still holds L = 1,200 under ≈ 14 GB.

**Per epoch:** EG2's 2.6–4.6 h plus ≈ 4 % (table bandwidth, trackers, the closing-time noise head), so **≈ 2.7–4.8 h** (1.0·10⁸ processed steps, B = 64). The `split` arm costs ≈ 4.1–7.2 h per epoch (gate only). **A gate run** (three passes over 2 %, capped at 2 h) costs 0.16–0.28 h.

---

## 4. Training data and objective (harness v6 as amended by round EG; v7 when EH6 replaces it)

### 4.1 Data and streams

- **Seamless Interaction**, `official_split = train`: both people of every interaction, in 100-ms windows of both people, through the harness's session cache and stream iterator. The features are those of training/data/README.md and loader.py, as EG1 tabulates them.
  - One session per stream, with its interactions in a fresh random order each epoch.
  - Gap steps between interactions: Δt_gap = 0 with p = 0.1, else log-uniform on [10 s, 1 day].
  - Decimation per stream per epoch; a 2 % jitter drop; random first offsets.
- **Selection** on the `eval_disjoint` dev split; **test** on the `eval_disjoint` test split and the person-disjoint `v3_split` test.
- "Similar" corpora count only if extracted by the same pipeline (training/data/). None is named.
- **Why chained sessions matter:** a cause earns its keep when its context recurs after something else has been lived. The 15 % single-interaction warm-up stays.

### 4.2 Objective

The harness loss, unchanged in form (EB6 formula 2):

$$
\mathcal L=\mathcal L_{\rm pred}(\circ)+\lambda_\bullet\mathcal L_{\rm pred}(\bullet)+\beta\sum_t\sum_{d=1}^{64}\max(\lambda_{\rm fb},\mathrm{KL}_d)-\alpha_{\rm nce}\sum_t\log\frac{e^{s(\mu_t,\psi_t^+)}}{\sum_{\psi\in\{\psi_t^+\}\cup\mathcal N_t}e^{s(\mu_t,\psi)}}
$$

- **L_pred** is the masked likelihood of both people's 69 channels and the words group, at horizons τ ∈ (0, 60] s. The Gaussian mean is μ_lin + μ_D and the variance σ²_lin + σ²_D, from line (3).
  - The primary metric is 2–30 s.
  - The 60–120-s band is scored and reported outside every rule (it reaches EH2 only through the decoder).
- The mixture's total variance, with ω inside each cause, is scored by the likelihood itself. So calibration trains how causes split, how sure each is and the moment's noise, with no extra term.
- λ_• = 0 in extras-off runs. β is chosen on the GRU only; InfoNCE on the real run only.
- **Lines (1) and (2) are not losses.** They run online in the forward pass. The loss trains everything that shapes them by backpropagation through time and through the carried log-posteriors: codes, the new-cause head (at learned), the noise head (now from every closing), temperatures, W₀, Λ₀, rates, the encoder, Π and L. This is MOCA's recipe applied to a CRP filter over a fixed pool.
- 1 epoch per full run; a second for the final pick only, by the pre-registered trigger.

### 4.3 Why this objective makes her state carry what brief.md's Principles ask

- **Categories that emerge (Principle 2).** The forecast is lowest when causes group moments whose whole lived minutes agree, and when the present context picks the right group. The partition is of moments, learned per relationship, unnamed. With tempering, a moment is grouped by the part of a pooled future that is its own.
- **Persistence (Goal).** W₀ and Λ₀ are shared by everyone. Only Λ − Λ₀ and the lived means carry this pair, including which causes exist and how much each has explained. Forecasts on later interactions improve if causes survive gaps and are found again by their context. That gradient trains the rates, α at learned, the temperatures and the codes.
- **Keeping what was learned.** A forecast on a later interaction whose context belongs to an older cause is better if the old cause was not overwritten in between. The loss pays for filing contradictions apart when they recur in their own contexts, and for revising in place when they do not. Which of the two the data favour is the learned level. The operator's `cause_birth` row sets either side, each trained. With scale-free levels, each side means the same at every age of the relationship.
- **Others through her own body (Principle 3).** Both seats file into one pool (`maps = one`) in the same body coordinates. His lived futures are written into causes she forecasts from. Mirroring can emerge; nothing prevents it.
- **Homeostasis (Principle 6) and one objective (Principle 10).** Every term is a proper score of a forecast, or a discrimination of his real future. Nothing about him is maximised. No term names a situation; there is no label and no reward.

### 4.4 What it cannot give

- Seamless has no body. Need enters only the read query (G_need zero), and valence only once a body port exists. ϑ_N has no effect (§8.6).
- Days and weeks are not in the data. Count lifetimes and the floor's slow levels are identified only up to session length plus sampled gaps: 1/week is ≈ none inside training, labelled so.
- About 1.2 sessions per person. Causes that recur across days with one partner are never trained; causes that recur within a chained session are.
- **The scale-free levels' long-life meaning is a property of the construction** (C28). It is not shown by data: training streams hold hours, not months.

---

## 5. Recipe, gate, budget, baselines and decision rules

### 5.1 Recipe

- B = 64 streams, both seats in one pass. L = 600 processed steps, with state carried and detached across chunks; checkpoints every 25 steps.
- **Long runs: L = 1,200 with two-level checkpointing** (every 10 inside every 100; C34).
- **Precision:** bf16 matrix products; Λ, H, the residuals, the scores, **the log table** and the logs in fp32; records in bf16; c_w in fp16 (no gradient).
- AdamW, lr from the gate ({10⁻³, 3·10⁻⁴}), cosine decay with 1,000 warm-up steps. Weight decay 0.01 on the MLP, heads, P_m, Π and L. Gradient clipping at 1.0.
- `cause_step` is compiled with graphs per checkpoint segment, never the 600-step unroll.
- **Curriculum:** single interactions for the first 15 % of steps, then chained sessions.
- **Operator rows drawn per stream** (harness v6, with CCEG3's corrections; §8.1):
  - `innovation_bound` at 0.2 each over off, learned, 8, 4, 2;
  - keep codes after the curriculum;
  - **`cause_birth` at ⅓ each for the stream's lifetime, the overlay level log-uniform within its third**;
  - **the permanence floor at ¼ each over {none, 1/week, 1/day, 1/h}**;
  - `self_write` and `k4_write` at (0.4, 0.2, 0.4) over {0, ½, 1}.
- **The K4 phase:** the last 20 % of steps. Strict readings are drawn only for streams born after the phase starts, at equal shares, with both labelled (iii) forms ½ / ½ inside (iii)'s share. c_w is computed for every stream in the phase and selected per stream. The harness's whole-run bias run is booked in EH1.

### 5.2 Learnability gate and logs

**Stable and competitive:** no NaN; state norm within 10× over the longest chained stream; dev L_pred at 0.5–3 s within the GRU's seed spread; ★ the log table's minimum and the share of entries below −10³ logged; ★ the fp64 spot check of ℓ differences within 10⁻² nats.

**Alive** (checked on `cause_birth = learned` streams, logged at every level; a level is not failed for doing what it says):
- more than 8 causes with ñ > 1 s and fewer than K − 4 at the end of the longest chained stream;
- births per lived minute in (10⁻³, 10);
- births at recurrences nonzero on chained streams;
- the median max_j e^{λ_{i,6}} at final closings in (0.3, 0.99);
- per-bin 68 % coverage in 55–80 %;
- the between-cause share of the read variance in (0, 1).

**★ Dead or starved (CCEG2 minor 4).**
- The ā head's gradient norm is logged per `cause_birth` level. It is zero at erase and overlay by construction (C22), so the log checks the construction.
- If births at recurrences are ≈ 0 on learned streams at the gate, the gate is run once with the learned share at ½ (≈ 0.2 GPU-hours). This tells a dead head from a starved one. The main draw stays at ⅓.

**★ One belief per moment, and the refiling log (CCEG1 m1):**
- per bin h, the mean TV(e^{λ_{i,h}}, e^{λ_{i,6}}) over moments that reach bin 6;
- **the refiled evidence share**: Σ_h π-weighted TV(a_{i,h}, a_{i,final}) / Σ_h π, the share of written evidence placed under a belief the moment later left;
- the late-reassignment share (argmax at bin 0 ≠ argmax at bin 6) and the mean posterior entropy per bin;
- `ctx_at = last` is a gate run. Its share of context written under a final belief differing from bin 0's is the comparison.

**★ G5 logs at "off":**
- the **effective gain** π/(Λ_pj + π) of a closing on its most likely cause against |ε̃|, in 20 bins (CCEG1 m3): a large misfit opening a fresh column shows a gain near 1;
- **the rate response** (log r) against the previous moment's bin-0 innovation beyond the stream's 99th percentile (CCEG3 H1), with the same log from the `rate_input = masked` gate run.

**★ Every level over the long run (CCEG3 S1):** births per lived minute at erase, overlay at each evaluated A_rel, and learned, plotted against N, from the L = 1,200 run.

**Kept from EG2:** glitch births (above 50 %, the `score_lik = student` arm replaces the Gaussian, pre-registered); the capacity log (no free column, b there, recycling); the per-bin gradient share of the responsibility and the gradient norm at the code head per bin; ★ now also at the a_ω head per bin (C32), at L = 600 and at L = 1,200.

An arm that fails stops there, with the failed condition named.

### 5.3 Run plan and budget (one 24-GB GPU; per-epoch times of §3)

**Inside EH1's code base, with EH1's C/slot shared** (CCEG2's recommended placement):

| Phase | What | GPU-hours |
|---|---|---|
| 0 | tests C1–C35 and EH1's imported tests; leak test; the fp64 likelihood reference | 0.3 |
| 1 Gate | ≈ 17 runs: EH2 at 2 lrs; `cause_per = bin`; no births; prior-only; `closing = split` (0.27–0.48); `mix_var = off`; `read_noise = off`; `score_lik = student`; `ctx_rows = 32`; **`ctx_at = last`**; `surprise_feed = on`; `maps = two`; **`lik_temper = none`**; **`rate_input = masked`**; a K4-phase gate run; (+ the learned-share-½ run by trigger, 0.2) | 2.8–5.0 |
| 2 Full, 1 seed, 1 epoch | EH2; `cause_per = bin`; no births; prior-only filing (2.7–4.8 each) | 10.8–19.2 |
| 2′ K4 phase | inside each run (+5–9 %; (iii) ≈ ×1.1 per CCEG2's re-pricing) | 0.6–1.7 |
| 3 Seeds (2 more) | EH2 (C/slot's seeds from EH1) | 5.4–9.6 |
| 4 **Long runs, L = 1,200, two-level checkpointing** | **EH2 and `cause_per = bin`** (3.0–5.3 each; the far-bin comparison; births per level over N); C/slot's long run shared with EH1 | 6.0–10.6 |
| 5 Evaluation | every level of every row side by side (overlay at three A_rel, the floor at four levels); the recurrence slice; the 60–120-s band; cause, refiling, capacity and G5 logs | 1.8–2.8 |
| **Total** | | **≈ 28–49, central ≈ 38** |

- If C/slot is not shared (EH2 run alone): add its full run, 2 seeds and long run, +11–20 (**≈ 39–69, central ≈ 54**).
- **The short form with seeds (CCEG2's EH2 slot):**
  - gate 8 runs (1.4–2.4);
  - full EH2, `cause_per = bin` and no births (8.1–14.4);
  - K4 phase (0.4–1.2);
  - the long pair EH2 and `cause_per = bin` (6.0–10.6);
  - evaluation (0.6–1.1).
  - **That is ≈ 16.5–29.7, central ≈ 23 without seeds; with 2 more seeds of EH2 (+5.4–9.6), ≈ 22–39, central ≈ 30.** Without seeds, its claims are labelled provisional.
- Against EG2's 29–51 (central 40):
  - the per-bin arm moves into the long run;
  - the seeds of C/slot move to EH1;
  - +4 % per epoch;
  - +25 % on long runs for the two-level checkpointing.
- **About 1.6 days on one GPU at the centre.**

### 5.4 Baselines and decision rules (pre-registered)

**Baselines.**
1. **Decisive nesting arm: EE1-C/slot** (C2). *Claim:* inferring one cause per moment from content, outcome and counts beats a fixed encoder key at equal state.
2. **`cause_per = bin`.** *Claim:* one belief per moment beats filing each bin apart.
3. **No births.** *Claim:* opening new causes carries the gain.
4. **Prior-only filing.** *Claim:* filing by what followed matters.
5. `mix_var = off`, `read_noise = off`, `lik_temper = none` (gate; full run by trigger). *Claims:* the mixture's spread with noise improves calibration; tempering helps where several moments close together (decimation 3 under jitter).
6. **Across families:** EH1's arms, EH3, EH4, EH5; EB6's GRU, Mamba-2, Gated DeltaNet, Transformer-XL, the whole-session Transformer; floors.

**The recurrence slice** (label-free, as EG2): moments whose context, in the frozen harness embedding e, is far from every moment of the previous 5 lived minutes and near some earlier moment of the same stream (percentile thresholds fixed on dev). The same for every entrant.

**The rules (harness rules 2 and 3):**
- **Every level side by side:** `cause_birth` (learned; erase; overlay at A_rel = 1/16, 1/4, 1), `innovation_bound` (5 levels), the keep code, hold, and the permanence floor (4 levels). No level is the headline. A rule that flips sign at some level is reported as level-dependent, with the levels named.
- **Significant flips only** (CCEG2 H6, as EG5's repair, applied here as a reporting rule): a cell counts as a flip only if its margin exceeds both twice the seed SD and the bootstrap half-width with the opposite sign. Cells are pre-registered as the product above, and the minimum detectable margin per cell is reported from the seed SD.
- **EH2 counts only if it beats EE1-C/slot** on L_pred at 2–30 s, on interactions k ≥ 2, by more than both twice the seed SD and the bootstrap 95 % half-width (interactions resampled), at the levels where it does. Otherwise it is scored as EE1-C/slot there.
- **★ "One belief per moment matters":** EH2 over `cause_per = bin` under the same rule, at L = 600; **and, reported separately, at bins 5–6 from the L = 1,200 pair**, where bin 6 closes inside the chunk for about half the moments. The per-bin gradient-share logs of the two run lengths are printed beside it (CCEG2 minor 1). If the margin at bins 5–6 is larger at L = 1,200 than at L = 600, the L = 600 result is labelled "far bins under-trained".
- **"Births matter"**, **"outcome filing matters"** and **"keeps the old beside the new"** are as EG2's, on the slice and its complement.
- **What the comparison means at erase, stated beforehand:** at erase, every EH2 arm files by context alone with the relative α floor. The comparison with EE1-C/slot then measures a content-addressed pool with counts against EE1's keys, not outcome filing. It is labelled so.
- **Across families:** nothing is averaged. `cause_birth` has no value the baselines can represent, so the cross-family table carries learned, erase and overlay as columns (overlay at its three A_rel), none as the headline.

---

## 6. Comparison with existing operations

| Operation | What it shares | What this operation adds or does differently |
|---|---|---|
| **Softmax attention** | a softmax over stored items | its items are K causes, each a summary of many moments with a precision per entry and a lived count. The score is a Gaussian log-likelihood with its normaliser (Occam), not a dot product. There is a "none of these" option whose mass is scale-free at the operator's levels. **The same posterior is carried across a moment's future and decides where it is written**; attention never writes back, and its weights for one query are recomputed from scratch |
| **Linear attention, DeltaNet, Gated DeltaNet, fast weights** | an associative matrix written online | a recurring key with a new value overwrites along that key. Here a contradicting minute can go to another column and both stay readable. The column is chosen after the outcome is lived, by a belief that sharpens over the minute |
| **S4, Mamba** | elapsed-time decay; input-dependent selection | one vector state with no partition; selection depends on the input only, never on what followed. Incompatible associations coexist only in dimensions dedicated in advance; here a column is opened at run time |
| **LSTM, GRU** | gates | no binding, no count, no belief over where a moment belongs; a contradiction moves the one state |
| **NTM, DNC** | content addressing; DNC's usage-based allocation | DNC chooses content or allocation by a learned gate and frees by usage. Here one posterior weighs fit, certainty and a decaying count, and "free" is a column decayed to its prototype. A moment's address is revised as its future arrives |
| **Slot Attention, mixture of experts** | slots or experts compete by a softmax | slots persist with counts and certainties, are born and freed, and are filed by outcome. The gate is a posterior that uses the outcome at the write |
| **HMM forward filtering (in log space)** | a normalised belief multiplied by a likelihood, kept as log-messages | within a moment, line (1) is a forward filter with the identity transition, kept in log space as HMM practice does. Across moments there is no transition matrix: each moment draws from a count-based prior |
| **Generalised (tempered) Bayes** | a likelihood raised to a learning rate | the learning rate is the moment's share of a pooled observation, matched to the share with which it is written. That is a consistency of E and M, not a robustness device |
| **Kalman Delta Networks, Kalman/Bayesian fast weights** | Gaussian online regression with precision as state | one Gaussian per association; here a mixture of Gaussians, one per cause, with a posterior over components carried across a moment's horizons |
| **BOCPD** (Adams and MacKay 2007) | a recursion on "which regime", a hazard, conjugate statistics | an ended run is never revisited; here an ended cause stays in the pool and can win again. Here the message passes forward over one moment's horizons |
| **MOCA** (Harrison et al. 2020) | differentiable changepoint inference trained by the predictive NLL | MOCA resets at a changepoint; EH2 keeps old causes and returns to them |
| **CN-DPM** (Lee et al. 2020) | expansion instead of overwriting under a DP prior | its experts are networks trained by SGD; here causes are conjugate statistics inside the state, differentiable end to end, and expansion's prior is scale-free at the operator's levels |
| **Latent-cause models** (Gershman, Blei and Niv 2010; Gershman et al. 2017) | CRP prior, a likelihood per cause, a posterior per observation, EM | trained end to end on real interaction data, with learned codes, noise, temperatures, prototypes and count kernel; one observation unfolds over seven horizons and its posterior is carried across them; the CRP's concentration has scale-free operator levels instead of one fixed α |
| **EH1 (the code base)** | layout, schedule, `lived`, ς, hold, forgetting, the slot write | EH1's address is a key fixed at the moment by the encoder; here it is a posterior over causes that uses the outcome, unless the operator sets erase |

**What none of these does:** a recurrent state that decides per moment between revising an association and opening another, by a posterior that weighs fit, certainty and count. It carries that decision over the moment's unfolding future, inside a trained network, with a lever whose two sides are both trained and each mean the same at every age of the state.

---

## 7. What it learns that EG2 and EH1 cannot, what it cannot, and what it risks

### 7.1 What it can learn (beyond EG2, in the same function class)

1. **The same filing as EG2, without rounding deciding it.** Certain, well-fitting causes compete on their true likelihoods (direct form), and a cause can be ruled out to any degree without NaN (log carry).
2. **Filing by one's own share of a pooled future.** Moments that close together at decimation 3 are not each filed by the others' futures.
3. **A birth propensity that the operator's overlay fixes in relative terms over her whole life,** and a learned one that can be relative or absolute, as the data say.
4. **Far-bin noise heads that learn from far-bin outcomes** (recomputed at closing), so the weight of a 15–60-s future is learned where it is lived.

### 7.2 What it cannot do

- **Refile a moment's earlier windows** once its belief moves (assumed-density filtering; logged, not removed).
- **Recall one moment exactly** (EE2's store; the refused join).
- **More than K causes alive** (logged).
- **Order between causes** (no transition matrix).
- **Hierarchy, superposition within a cause, EE1's size split, changeability** (each a fourth assignment).

### 7.3 What it risks, each with a repair

1. **One cause absorbs everything.** Forgetting and the floor bound the counts; the gate's live-cause band; learned temperatures.
2. **Glitch births.** QC frames at presence 0; the dilute levels; `score_lik = student` pre-registered.
3. **The carry locks in early.** The refiling log, the late-reassignment share and `ctx_at = last` at the gate; τ_c is the knob the gate reports.
4. **Tempering blurs filing under pooling.** A moment holding a 5 % share is now filed mostly by its prior. *Repair:* `split` at the gate, and `lik_temper = none` beside it; the share of pooled closings is logged per decimation.
5. **Overlay with a full pool.** At overlay the unborn mass grows with N, but when K_free = 0 no birth is possible, and a misfit recycles the weakest cause. *Repair:* the capacity log per level; the K = 32 ablation.
6. **Memory of the fp32 table in long runs.** Two-level checkpointing (§3); the `table_dtype = bf16` fallback with a −10⁴ clamp.
7. **The c_w ring written in place.** It is wrong if a record is overwritten within its chunk. *Repair:* C33's write-generation assert; EH1 may version it instead, at the stated cost.

---

## 8. Configurations the operator chooses (nothing decided)

### 8.1 The rows

| Row | What it sets in EH2 | Training draw |
|---|---|---|
| `self_write` s^∘ | factor on her rows' evidence (in m, once) | {0, ½, 1} at (0.4, 0.2, 0.4) |
| `k4_write` s^• per group (face, head, voice, words) | factor on his rows' evidence | as `self_write`; words in the K4 phase |
| `k4_reading`, `k4_scope`, `k4_words_input`, broader modifiers, (iii) form | §8.2 | the K4 phase, equal shares, streams born in it |
| `innovation_bound` (singular evening, dilute side) | ς on evidence, override semantics; filing is not capped (§8.3) | off, learned, 8, 4, 2 at 0.2 |
| `keep_singular` (keep side): level, budget, criterion, `keep.decay` | §8.3 | unset 0.5; else level × budget × criterion × decay uniformly; after 15 % |
| **hold** (its own bit) | ℍ on future rows (§8.3) | ½ where keep is on |
| **`cause_birth`** (erasing or overlaying) | §8.4 | **learned, erase, overlay: ⅓ each for the stream's lifetime; overlay's A_rel log-uniform on [1/16, 1]** |
| **permanence floor** with **`keep_vs_floor`** | §8.5 | **{none, 1/week, 1/day, 1/h} at ¼ each**; `keep_vs_floor` ½ / ½ where hold, `keep.decay = exempt` and a floor > 0 meet |
| `absence_clock` (`own.time`) | the Δt the forgetting sees on gap steps | raw; the zero gap trains "stopped" |
| `partner_drain` (`mourn.drains`), `partner_maps`, `partner_drain_scope` | §8.6 | not drawn (live only) |
| `keep_vs_drain` | whether the drain reaches held entries | live only |
| `need_acts_stored` (ϑ_N) | `lived`'s source argument | no effect (§8.6) |
| `need_query` (G_need) | need shifts the read's query code only | zero, frozen |
| `seek.forecast` / L27 | listed; **not wired**; C24 guard, labelled broader than "off" | — |

### 8.2 K4 readings

| Reading | Read context | Code x̃, ā (stored at birth) | Noise a_ω (recomputed at closing on) | Rates | O at the write |
|---|---|---|---|---|---|
| **D172** | everything | c | c (= c_w) | c | full |
| **(i)** | everything | **c** (the code is an index) | **c_w** (a per-moment weight) | c | his covered target rows out of O |
| **(i), codes masked** (labelled broader than (i)) | everything | c_w | c_w | c | as (i) |
| **(ii)** | everything | c_w (the code is written into the context rows: a regressor) | c_w | c | as (i) |
| **(iii), her targets kept** (labelled narrower than (iii) in its target half) | everything | c_w | c_w | c_w | as (i) |
| **(iii), her targets excluded** (labelled faithful on recorded data, at a large cost) | everything | c_w | c_w | c_w | as (i), and her rows' evidence factor 0 |

- The record's c_w field holds the write context under every strict reading. Under D172 it is c.
- **(ii-a) and (ii-b) coincide here:** a birth is a write into an unborn column, not a separate act.
- **Neither form of (iii) is chosen.** Both are drawn ½ / ½ within (iii)'s share and reported side by side.
- **The word clause:** EH2 credits no act of hers, so both recorded readings (w-L, w-V) are **met with his words at full weight** (`k4_write[words] = 1`). `k4_write[words] = 0`, `k4_words_input = off` and `w_other_words = 0` are **broader settings, labelled as broader**.
- K4 shares: `self_write` and `k4_write` at (0.4, 0.2, 0.4) over {0, ½, 1}.
- Strict readings are compared within the family only.

### 8.3 The singular evening, the keep side, hold, and G1–G5

**Dilute side (`innovation_bound`).** EH1's ς on evidence, with override semantics:
- off: ς ≡ 1, ω_min numerical;
- learned: the predictive Student-t weight on ε̃;
- dilute at ℓ: the Huber factor in rsqrt form, data clip ±2ℓ.

**The responsibility is not capped and not tempered by ς**, at any level. A diluted moment may still open a cause, but one holding capped evidence. Tempering filing by ς would make a level change where moments go as well as how much they count. That is reported as a G5 fact (below), not built in.

**Keep side (v6's one code).**
- **Level:** the stream's running {99th, 99.9th, 99.99th} percentile of the criterion statistic, from EH1's tracker, active only when warm.
- **Budget:** n ∈ {10, 30, 100}. A flagged closing counts as n confirmations in its evidence and, at bin 0, in its context count.
- **Criterion** (½ / ½; neither is a default):
  - `common`: the harness's flag (the shared decoder's 0.1-s surprise on unclipped targets);
  - `own`: **ν̃ = −log(1 − b̃)**, the novelty that the trained head and this bin's full outcome would give.
    - It is the same function at every `cause_birth` level (C23).
    - **What it reads differs by level, stated (CCEG3 EG2-m3):** under learned and overlay it flags moments that the trained head would open a cause for and that are filed so. Under erase the same moments are flagged, but their content revises the cause their context points to. So "own" under erase keeps, at n confirmations, a moment whose novelty the erase construction does not let open a cause.
- **`keep.decay`:** exempt (held entries at ρ = 1, or e^{−Δt r_min} under `keep_vs_floor = reaches`) or ages (held entries forget at their learned rate). Without hold, kept content in a cause decays with its cause at every `keep.decay` value. **In the cause setting, `keep.decay` has an object only through hold**; this is stated, not folded.
- **Hold, its own bit (CCEG3 H3):**
  - ℍ = 𝟙[|M − W₀| ≥ κ_h] ⊙ 𝟙[rank_j ≤ n_k] on **future rows only**. Context rows (codes and counts, the prior) are never held: holding a count would make the prior itself permanent, which is the floor's row.
  - Hold's criterion is always the accumulated deviation, at the level code's percentile of the same quantity, **from a tracker over unheld entries only** (so the level does not ratchet on its own held set). n_k ∈ {1, 4, 16} by budget.
  - **Labelled:** hold is broader than "singular". It is a fixed tail share of drifted entries, whether or not anything singular occurred; the share held without a keep trigger is logged.
- **The joint rule:** keep is checked first; flagged closings are written with unclipped targets at ς = n; the rest are at the drawn dilute level. Every combination is defined.

**G1, "off" means no learned quantity reads the moment's own size.**
- Every per-moment weight comes from the moment's own birth context: the code and ā stored at birth, and the noise head recomputed at closing on the stored c_{w,i}. c_{w,i} has seen none of the moment's future.
- The tempering weight w_i is a lived-time share fixed by the schedule, not a function of content.
- **C18:** at off, a closing's own target cannot move π, ω, w_i, ς or the total evidence.
- **What the address does at off:** where a moment is filed depends on its outcome at learned and overlay. That is `cause_birth`'s own coordinate, not a weight: Σ_j e^{λ_j} = 1 at every level. At erase the address is invariant too (C17).

**G2.** No gate is overridden at off. Evidence is conserved at every level, so "counts as one" holds without an override value.

**G5, how size and persistence are coupled at every level.** "Off" removes every bound on how far one moment moves her at the write. What the operation then does with a large moment:

| `innovation_bound` \ `cause_birth` | learned | erase (a construction) | overlay at A_rel (a level) |
|---|---|---|---|
| **off** | a large misfit files apart, into another cause or a fresh column. **In a fresh column one moment's gain is π/(Λ₀ + π), against π/(Λ + π) in an established cause, so its content is adopted nearly whole and persists as its own cause: at "off", larger persists more as its own cause** (CCEG1 m3; effective-gain log). The old cause keeps its content | revises its context's cause at the certainty-weighted gain: **one confirmation, neutral** (as EH1-C/slot) | as learned, opening apart at the same equal-fit odds at every age |
| **learned** (Student-t) | as off, but extreme closings count less, so a cause they open is weak and fades sooner | revises with reduced weight | as learned |
| **dilute at ℓ** | counts at most ℓ. It may still open a cause (filing is not capped), which then holds capped evidence, is rarely chosen and fades | revision capped at ℓ | as learned |
| **keep (beyond the level)** | counts as n: the cause it files into, often new, becomes certain and heavily counted, and returns readily | counts as n in its context's cause: the kept content dominates that cause, and the cause's earlier content is diluted by n | as learned, more readily apart |
| **keep with hold** | as keep; drifted entries of its cause may also be held (by deviation, not provenance) | as keep; the dominated cause's drifted entries may be held, which is EH1's overlay-by-hold inside the erase construction | as learned |

**Every column, at every level (CCEG3 H1, written in):** the forgetting-rate heads read c, which carries the previous moment's bin-0 innovation and the last closing's birth statistic. **So a rate head can learn "forget faster (or slower) after an unusual stretch": a size-to-persistence coupling through rates, at "off" included.** Rates are not per-moment weights, so G1 holds; the coupling is the operation's learned law. It is logged (rate response beyond the 99th percentile at off), and the `rate_input = masked` gate run shows it removed. **No column says "neutral at off" without this sentence.**

The permanence floor acts on every cell (§8.5). **No cell is decided.**

### 8.4 The erasing-or-overlaying row: `cause_birth` (named, not chosen)

| | **Erase (a construction)** | **Overlay at A_rel (a level)** | **Learned** |
|---|---|---|---|
| α (lived seconds) | 10⁻⁶ · (sg N + 1) | **A_rel · (sg N + 1)**; trained over A_rel ∈ [1/16, 1], evaluated at 1/16, 1/4, 1 | the head's exp(ā_i) ≥ 10⁻⁶(N + 1); it reads log(N + 1) |
| Equal-fit P(new), N large | (K_free/K) · 10⁻⁶ | (K_free/K) · A_rel/(1 + A_rel): **constant over her life** (C28) | learned |
| What files a moment | **its context alone**; λ_{i,h} = λ_{i,0} | context and every lived bin, carried | context and every lived bin, carried |
| What a later contradiction does | revises in place the cause its context points to | files apart, often into a new cause; the old cause keeps its content | either, by the learned line |
| Exact? | **yes, by construction**: the address is invariant to the moment's futures (C17), at every N | **a level, not a construction**: the outcome decides, births are cheap at fixed relative odds | — |
| Births | only by context novelty, against a bar of 18.67 nats at every N | readily, at the same relative rate at every N | learned |
| Trained | drawn, ⅓ | drawn, ⅓ (A_rel log-uniform within) | drawn, ⅓ |
| Scored | every rule at this level | every rule at each evaluated A_rel | every rule |

- **Why scale-free (CCEG3 S1).** At EG2's fixed A, P(new) at equal fit fell from 0.46 at 10 lived seconds to 6·10⁻⁴ at 10⁵ s (chk.py 3). So "overlay" meant overlay on the first evening and nearly erase after months. A level that slides toward one side over a life leans toward it. With α ∝ N + 1, the odds are fixed by A_rel alone.
- **The same was true of erase's births by novelty** (the bar grew from 18.7 to 32.5 nats). The relative floor keeps that bar fixed too. Erase's defining property, filing without the outcome, never depended on N.
- **The span A_rel ∈ [1/16, 1]** sets equal-fit odds of a birth between ≈ 6 % and 50 % of the free share. It is a range for the operator to read, not a value. No level is named a default, and "learned" is what the data favour on Seamless, not a neutral value.
- **The record's earlier levers map onto this row:** "keep an archive when absorbing" (CCJ3) is the overlay side; CK2's κ_er corresponds to the posterior's birth threshold, fixed by A_rel at overlay; CCL2's single distortion weight is α, now relative.
- **Placed beside the row:** the prior-only-filing arm (context filing with α learned) separates the cost of fewer births from the cost of filing without the outcome.
- **Interplay with hold:** under erase with hold on, held entries keep old content while new evidence on them is dropped. That is overlay-by-hold inside the erase construction, defined and reported, not merged into this row.

### 8.5 The permanence floor and `keep_vs_floor`

- **One row** (CCEG3 H2; EG6 §4.6, with its levels repaired): r_min, the minimum forgetting rate of every association, every count and every prototype-relative mean.
- **Levels spanning the gap law:** none, 1/week, 1/day, 1/h, at ¼ each. Over a one-day gap these retain 1, 0.87, 0.37 and e^{−24} ≈ 0 of what was lived. Inside training (gaps ≤ 1 day, sessions of hours) 1/week is ≈ none, labelled so. **None is chosen.** The cross-family slice uses "none" only because the baselines cannot represent a floor.
- **`keep_vs_floor`** (no default): whether held entries escape the floor (ρ = 1) or obey it (ρ = e^{−Δt r_min}).
- **Placed beside it:**
  - with r_min = 0 over months live, counts can grow without bound. With EG2's fixed α, births would then become rare at every level but learned. With scale-free levels, overlay's and erase's births no longer depend on N; only learned's can.
  - With r_min > 0, counts stay bounded at every level.
- **The prior pull on means acts on the same rate from the opposite end.** In this operation the pull is the forgetting toward η₀ = (Λ₀, Λ₀ ⊙ W₀) at the learned rate r, and the floor is its minimum. "Floor none" leaves the pull wholly learned; a floor forces it on at least that rate. Whether the recorded pull is this floor or a separate coordinate is not decided here.

### 8.6 The other switches

- **`own.time`:** `absence_clock` sets the Δt the forgetting sees on gap steps. Placed beside it, not decided: after a long absence every count is lighter. At learned, new causes then open more easily on return. **At erase and overlay the equal-fit odds do not change** (scale-free), though the counts that make old causes win on fit are lighter. In-flight moments whose bins fall in a gap are dropped.
- **`mourn.drains`:** `partner_drain` is an extra decay e^{−dΔt_gap} on gap steps of its object. It is not drawn in training (the drained state is the population state every stream starts in). **Its object:**
  - `partner_maps = per partner`: that partner's whole pool (Λ, H) over the shared (W₀, Λ₀), **his alone**;
  - `partner_maps = one`: the lived part of the other-person rows, with `partner_drain_scope` ∈ {other-person rows; other-person rows and the context rows (counts)}. The first leaves his causes existing but emptied of what he did. The second also lets them reopen as new.
  - In one pool his seat also writes her rows and the context rows, so nothing there is his alone. Neither scope is a default.
  - **Placed beside it:** a drain of counts lowers N, so at learned it raises birth odds. At erase and overlay the relative odds are unchanged.
- **ϑ_N:** `need_acts_stored` is `lived`'s source argument. EH2 has no generator of her own acts, so ϑ_N has no effect, as in every entrant so far.
- **`seek.forecast` / L27:** listed, not wired. C24 makes it structural: no act path of any kind. **This guard is broader than the record's "off" form** (the interventional direct effect, which no entrant computes yet), and is labelled so. No lean found.
- **The singular evening and `keep_singular`:** §8.3, every level scored, the keep-criterion column stated per level.
- **K9, Q36, `send_snippets`, `hostile.binds`, `bond.any`, `detach`, `letgo.operator`, L25, `protest.valued`, `ache.ages`, `attn.feeds`, `omission.stings`, K4b, `disclose.valued`, guests' templates, habit exponents, the prior pull on means (beyond the placement in §8.5):** no place in EH2. They are listed so that nobody assumes they are wired.

There is no new fixed text for Claude, and no operator switch is decided.

---

## 9. Ablation predictions (Principle 5, written before training)

| Removed or changed | Predicted change |
|---|---|
| EH2 → EE1-C/slot | 2–30-s L_pred on k ≥ 2 worsens at learned and overlay, most on the recurrence slice; at erase, a small difference either way |
| EH2 → `cause_per = bin` | far bins (15–60 s) forecast worse in contexts whose minutes diverge; **the gap is larger at bins 5–6 in the L = 1,200 run than at L = 600** |
| no births | the recurrence-slice margin over C/slot shrinks toward zero |
| prior-only filing | close to the erase level's numbers |
| `lik_temper = none` | ≈ equal at decimation 1; at decimation 3 under jitter, more late reassignment and a larger refiled share, with slightly worse 0.5–2-s calibration |
| `lik_eval = expanded` (test only) | at learned and off, with ω near its floor: filing among certain causes partly random. Expected signs: entropy at bin 6 on established causes above the direct form's; spurious births |
| the probability carry in bf16 (EG2 as written) | a NaN in the backward pass once a cause falls below ≈ −92 nats; the run stops (C8′ shows the log carry does not) |
| overlay at A_rel = 1 vs 1/16 | more causes, each with less evidence; births per lived minute flat in N at both; slice margin equal or better at 1, complement slightly worse |
| fixed A (EG2's overlay, as an evaluation-only control) | births per lived minute falling with N; late in long streams, close to the erase level's numbers |
| `ctx_at = last` | counts lag up to a minute; sharper filing of the context rows; the refiled share of context evidence → 0 |
| `rate_input = masked` | the rate response at off beyond the 99th percentile flattens; L_pred equal or slightly worse |
| hold on vs off (with keep) | held entries' causes keep their early content through contradictions; the forecast of contexts that recur after a contradiction is better at held entries and worse elsewhere |
| floor 1/h vs none | everything lived across an overnight gap is lost; counts small; births frequent after gaps at learned |
| floor 1/week vs none | indistinguishable inside training (labelled) |
| K = 32 | pool exhaustion on long chained streams; the recycling share rises, most at overlay |

---

## 10. Ingredients (cited to the X-files) and what was left out

| Ingredient | X-file (reports) | Where |
|---|---|---|
| Evidential slot memory: items with mass and per-coordinate precision over a joint key–value vector | **X3 A1** (R77, R78, R80) | causes as columns over context and future rows, with Λ and ñ |
| Evidence-counted gain (conjugate online-EM step) | **X3 B2** (R77, R78, R85) | line (2) is the M-step; line (1) the E-step, now with a matched power likelihood |
| Births at zero weight; exchangeable count-only prior | **X3 B13** (R119, R123, R124) | a birth is a write into an unborn column; the concentration is now relative at the operator's levels |
| A library of versions with a posterior over them | kin to **X2 I6** (R38, R41), **X3 A6** (R80, R81, R87) | a posterior over K predictors; within a moment, the identity transition |
| K replicas weighted by fit, never averaged | kin to **X1 S6** (R32) | the read keeps the between-cause spread |
| Predictive sufficiency | **X3 D3** (R109, R82, R88) | moments grouped by their whole lived minutes |
| Values filled in by what followed; event-gated retroactive write | X1 S8 (R22, R25, R27, R31); X2 I9 (R35, R39) | the late write, carrying a belief |
| Conserved-total write | kin to X2 I12 (R39, R41–R43, R54) | Σ e^λ = 1; a full pool recycles the weakest cause |
| Memory that carries its own uncertainty | X1 U10 (R23, R24, R27, R30) | Λ, Λ₀, Λ̃, ω |
| Learned forgetting hazards per slot, log-spaced | X3 B5 (R77, R78, R81) | ρ, the distance-dependent prior, the floor |
| Elapsed-time step; presence as missing data | X3 B7, B8 | exact gaps; m and O |
| Bounded-influence weight | X3 B11 (R88, R89) | ς (EH1's) |
| One law for both people; population prior plus per-pair fast part | X3 A8; X2 I5; X3 D4 | one pool in seat order; prototypes |
| Need keys a read, never a mean | X3 D6; X2 I23 | G_need in the read query only |
| Multi-horizon likelihood, contrast, bottleneck | X3 D1–D3; X1 T1; X2 I31, I32 | the harness loss |

**From outside the X-files:** the CRP and its lesion (Gershman, Blei and Niv 2010); the time-sensitive prior and the error-size account (Gershman et al. 2017); the run-length recursion and conjugate statistics (Adams and MacKay 2007); end-to-end training through a changepoint posterior (MOCA); expansion instead of overwriting (CN-DPM). Engineering, from memory: log-space forward messages (Rabiner 1989); tempered likelihoods (Grünwald 2012; Bissiri, Holmes and Walker 2016); √n checkpointing (Chen et al. 2016).

**From the round-EG critics:** the log-posterior table and C8′ (CCEG1 S1); ADF stated, the TV log, `ctx_at = last` at the gate (m1); tempering (m2); the G5 statement and the effective-gain log (m3); the table bypass for C2 (CCEG2 S1); the far-bin report from L = 1,200 (minor 1); `where` (H4); the α-head log and the gate's dead-or-starved run (minor 4); u from `OperatorRows` (H3); c_w at closing (H1); trackers (H2); the scale-free overlay and erase labelled a construction (CCEG3 S1); the floor's levels (H2); hold its own bit (H3); the rate coupling in G5 (H1); ν̃ under erase stated (m3).

**Left out, deliberately:**
- refiling a moment's earlier windows (a fourth assignment);
- a pruned carry (EG2's chk 4);
- particles; a transition matrix; split and merge moves; hierarchy; a growing pool;
- EE2's store (the refused join);
- tempering filing by ς (a level would then change where moments go; §8.3);
- centring the likelihood over causes (no gain in the check; §2.6);
- an fp64 likelihood throughout (the direct form meets the bar at the same cost; the fp64 path is a spot log only).

---

## 11. What of the state could reach Claude (named, nothing decided)

- q^∘_t: which of her causes a moment born now belongs to, and its entropy;
- the birth-statistic trajectory ν̃_{i,0…6} of recent moments ("this turned out to be new to her");
- the refiled share: how often her first sense of a moment was revised by what followed;
- the number of live causes and births per lived hour;
- the between-cause share of the forecast's variance;
- M_t q^∘_t: her expected minute for both people, in her body's coordinates.

These drive nothing inside the operation. Whether any is offered to the coupling, and how, is the operator's (`send_snippets`, K9, Q36; K4 untouched). Causes are unnamed columns. **No numbers or words are proposed for Claude's prompt, and no fixed text for Claude is proposed.**

---

## 12. Every EG objection against EG2, with its repair and where it sits

| Critic | Objection | Repair | Where |
|---|---|---|---|
| CCEG1 count | line (1) is now a recurrence; η stacked | accepted: still one equation each; count 3; +1.7 % against EG2 on CCEG1's footing | Count first; Honest count |
| CCEG1 **EG2-S1** | the carry takes log of a bf16 probability: an underflowed cause gives NaN in the backward pass; the safety note was wrong | **the table stores log-posteriors λ in fp32** (bf16 clamped at −10⁴ as a fallback only); line (1) in log softmax form; the read and write use e^λ; safe masked log under `prior = key`; **C8′** (200-nat gap) and C8 extended | line (1); Objects; §2.5, §2.6; C8, C8′ |
| CCEG1 **m1** | "one cause per moment" is one belief, filtered; earlier bins not refiled | ADF stated in the identities; **refiling log** (TV per bin, refiled evidence share); **`ctx_at = last` a gate run**; C35 | Identities; §5.2; §5.3; §2.8 |
| CCEG1 **m2** | E-step and M-step see different precisions; a 5 %-share moment is filed at full strength | **likelihood tempered by w_i on future rows** (O ← w_i O); E and M count the pooled target once; `lik_temper = none` arm; C27 | Objects (O); Identities; §2.2; §2.6 |
| CCEG1 **m3** | filing reads the moment's own size at "off": a large misfit persists more as its own cause | printed in G5 ("at off, larger persists more as its own cause"); **effective-gain-against-\|ε̃\| log** at off | §8.3 G5; §5.2 |
| CCEG1 m4 | α_t at the read vs α_i at filing; shared likelihood counted per moment | nothing to repair; C2 is read "bit for bit with pooled targets" | Identities; C2 |
| CCEG1 join 1 | EG2 ⊂ EG1 needs the log-posterior table | delivered; written as EH1's `second = cause` | §1 |
| CCEG1 join 5 | causes of discounted futures | EH3's slot; EH2 supplies the `target = lived` module EH3 imports | §13 |
| CCEG2 **S1** | C2 cannot pass bit for bit with a bf16 carry | **under `lik = off` the table is bypassed** and a_{i,−1} recomputed from the record at every bin (exact by C16); the main table is fp32 as well | Identities (C2); §2.5 line 12; C2, C16 |
| CCEG2 minor 1 | far-bin cut on the carried posterior | **the L = 1,200 run with checkpoints every 10** (two-level, §3) runs **both** EH2 and `cause_per = bin`; "one belief per moment" reported separately at bins 5–6 from it; per-bin gradient-share logs at L = 600 and 1,200 side by side; a pre-registered label if far bins are under-trained | §5.3 phase 4; §5.4; §5.2 |
| CCEG2 minor 2 (H4) | Python branch on a per-stream row | `tree_where` per stream; C11 | §2.5; C11 |
| CCEG2 minor 3 (H5) | long run near 20.5 GB; checkpoint every 10 | checkpoints every 10 **inside outer segments of 100**: single-level every 10 would raise the peak to 22.9–25.5 GB for this state size (boundaries dominate); two-level gives 11.5–14.1 GB at +25 % time; C34 | §3; §5.1 |
| CCEG2 minor 4 | the α head trains on ⅓ of streams | the α-head gradient norm logged per level (zero at erase and overlay by C22); the learned-share-½ gate run by trigger (0.2 GPU-h) | §5.2; C22 |
| CCEG2 minor 5 (H3) | u ∈ ℝ³² is not v6's 39 | `OperatorRows` imported (39 slots, v7 when frozen) plus one owed slot (overlay level code), listed for EH6 | §2.3 |
| CCEG2 **H1** | per-moment heads in the ring miss far-bin gradient | the noise head **recomputed at closing from EH1's stored c_{w,i}**; code and ā act at bin 0 (in chunk); C32; the a_ω gradient per bin logged | Objects; §1; §2.5; C32 |
| CCEG2 **H2** | percentile trackers unspecified | EH1's tracker class; two statistics (ν̃; \|M − W₀\| over unheld entries); reset, warm-up, checkpoint, parity; C30 | Where-list; C30 |
| CCEG2 (re-pricing) | (iii) stale at ×1.18; per-bin run under-booked; short form with seeds | (iii) at ≈ ×1.1; per-bin full run and long run booked; **short form with seeds** priced (central ≈ 30; 23 without seeds) | §5.3 |
| CCEG2 (peaks) | peaks confirmed | re-derived with (M, Λ) counted at boundaries (EG2 omitted 64 MB per boundary) | §3 |
| CCEG3 **S1** | overlay at fixed A drifts toward erase as counts grow | **α = A_rel·(sg N + 1)**; the erase floor relative too; erase labelled **a construction**, overlay **a level**; A_rel trained over [1/16, 1] and scored at three points; births per lived minute per level over the long run; C28 | Objects (α); §8.4; §5.2; C28 |
| CCEG3 **S2 (H2)** | floor levels {none, 1 h, 10 min} lean toward none | **{none, 1/week, 1/day, 1/h}** at ¼ each, none chosen; 1/week labelled ≈ none in training; the prior pull placed on the same rate | §8.5; §5.1 |
| CCEG3 m1 (H3) | hold tied to `keep.decay = exempt` | **hold its own bit**, on future rows, its tracker over unheld entries; `keep.decay` has an object only through hold here (stated); C31; supported-combination change handed to EH1 | §8.3; §1; C31 |
| CCEG3 m2 (H1) | rates read bin-0 innovation and birth mass at "off" | written into every G5 column; rate response at off logged; `rate_input = masked` labelled gate arm | §8.3; §5.2; §2.2 |
| CCEG3 m3 | b̃ under erase reads a different object | stated in the keep row; the statistic is unchanged (now ν̃ = −log(1 − b̃), log space) | §8.3 |
| CCEG3 checklist | `seek.forecast` guard; K4 shares; word clause; (iii) forms; ϑ_N; `own.time`; `mourn.drains` object | C24 labelled broader than "off"; (0.4, 0.2, 0.4); words at 1, 0 labelled broader; both (iii) forms ½ / ½; ϑ_N no effect; placement facts at scale-free levels | §8.2; §8.6; C24 |
| Report 132 | EG2-S1; C2; scale-free overlay; far-bin report | as above | — |
| **Own (new)** | **EG2's expanded likelihood cancels catastrophically in fp32 for certain causes** (1.6–3,300 nats of error in cause differences, private check) | **direct form, residual first**, same cost; C26; fp64 spot log; the remaining sensitivity stated | §2.6; C26 |
| **Own** | single-level checkpointing every 10 is counterproductive for heavy-state entrants | two-level; proposed to EH1's driver | §3 |
| **Own** | the learned α head could not become scale-free without seeing N | log(N + 1) in x | Where-list |

---

## 13. Joins and special cases

- **EE1-C/slot ⊂ EH2** by flags, at any C_max, exact by the table bypass (C2). **EG2 ⊂ EH2** as `lik_temper = none` with absolute levels (up to rounding). **EF4 ⊂ EH2** as `cause_per = bin`.
- **EH2 as EH1's `second = cause`:** written against EH1's interface (§1). The store is off under it.
- **Causes of discounted futures (EH3):** under `target = td` every moment has one closing, so line (1) needs no table and EH2's numerical repairs reduce to two: the direct likelihood and the scale-free α. Both carry over unchanged. EH2's `target = lived` module is EH3's nesting arm. Not proposed here.
- **Changeability (EH5's EG4) with causes:** refused, four assignments. The no-births arm is the comparison point.
- **The store with causes:** refused, four assignments.

---

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
