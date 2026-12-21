# EF4: a new cause instead of overwriting

Designer EF4, round EF, 2026-12-21. Slot (op-round-EF/00-brief.md, EF4 row): **new field, latent-cause inference and changepoint detection.** When what follows a moment no longer fits what a slot holds, the state can open a new cause (a learned "new cause" logit, a slot birth) instead of overwriting the old one. Causes are learned and unnamed; three lines; on EE1's layout where possible.

**Read:** the EF brief; problem-core-operation.md (both decisions, especially the last section, 2026-12-21); brief.md (Goal, Principles); Report 130 with the round-EE context notes in the open list; EE1 in full (the frozen layout and code base); EE6 §0–§4 and §7 (harness v4); the summaries, checklists, shared objections and EF slot proposals of critic-CCEE1, CCEE2 and CCEE3; the X-files of op-round-EA (X1, X2, X3) for the ingredients cited below; training/data/README.md for the file list only (shapes are taken from EE1 §1, which cites loader.py). No data was opened. Nothing was trained, simulated or run on data.

**Primary sources read in the original for this file:**
- Gershman, S. J., Blei, D. M., Niv, Y. 2010. *Context, learning, and extinction.* Psychological Review 117(1), 197–209 (pp. 199–203 read: eq. 1, the CRP prior with concentration α over causes; eq. 2, the posterior over partitions; Beta/Dirichlet–multinomial features per cause; particle filter; renewal, latent inhibition, and "hippocampal lesion" as α = 0 at the lesion, so that no new cause can be inferred).
- Gershman, S. J., Monfils, M.-H., Norman, K. A., Niv, Y. 2017. *The computational nature of memory modification.* eLife 6:e23763 (PMC5391211; eqs. 1–8: a time-sensitive CRP prior with a temporal kernel K(Δτ) = 1/Δτ; Gaussian feature likelihood per cause; an EM loop whose E-step is the posterior over causes and whose M-step is a delta rule per cause weighted by that posterior; the finding that a small prediction error modifies the old cause, a large one opens a new cause, and an intermediate "sweet spot" both changes weights and keeps the cause).
- Adams, R. P., MacKay, D. J. C. 2007. *Bayesian online changepoint detection.* arXiv 0710.3742 (eqs. 1–13 and Algorithm 1: the run-length posterior; growth and changepoint probabilities with a hazard H(τ), constant 1/λ for a geometric gap prior; conjugate-exponential sufficient statistics ν ← ν + 1, χ ← χ + u(x), reset to the prior at r = 0; pruning of the run-length tail below 10⁻⁴).
- Harrison, J., Sharma, A., Finn, C., Pavone, M. 2020. *Continuous meta-learning without tasks* (MOCA). NeurIPS 2020, arXiv 1912.08866 (§4, eqs. 2–6, Algorithm 1: BOCPD's run-length belief with one copy of the learner's posterior statistics per run length, a constant hazard λ, the predictive mixture as the training likelihood, trained end to end by backpropagating the summed NLL through the run-length belief; "resets to prior predictions when tasks switch").
- Lee, S., Ha, J., Zhang, D., Kim, G. 2020. *A neural Dirichlet process mixture model for task-free continual learning* (CN-DPM). ICLR 2020, arXiv 2001.00689 (abstract only: experts added under a Dirichlet-process prior; expansion, not overwriting, as the remedy for forgetting).
- **Not reached:** Gershman and Niv 2012 (*Learning & Behavior* 40, 255–268); only its 2020 erratum's index entry (a particle-filter importance-weight error; corrected results consistent with the 2010 implementation) was seen. Nothing here rests on it.

**Private checks** in /tmp/claude-0/EF4/ are not evidence; the text derives what each one confirms:
- chk.py: line (2) in natural parameters equals EE1's (1C/slot) and (2C/slot) with the key replaced by a responsibility (2,000 random cases, max error 1.8·10⁻¹⁵); the prior's new-cause probability equals α·(K_free/K)/(N + α) exactly; the read variance equals the law of total variance (9·10⁻¹⁶); steady-state counts under forgetting.
- count.py: parameters, state and multiply-adds. len.py: token counts in EE1's convention (EE1's own len.py, same token rule).

---

## The three equations

Seats r ∈ {∘ her, • him}; processed step t; bins h = 0…6 as in EE1. The state is one tensor of natural parameters η = (Λ, H) with H = Λ ⊙ M, each ℝ^{P′×K}: K = 128 causes (columns), P′ = 910 + D future and context rows.

$$
\textbf{(1) cause}\qquad a(x,O;\alpha)\;=\;\operatorname{softmax}_j\!\Big(\log\big(\tilde n_j+\tfrac{\alpha}{K}\big)\;-\;\tfrac12\textstyle\sum_{p}O_p\big[\tilde\Lambda_{pj}\,(x_p-M_{pj})^2-\log\tilde\Lambda_{pj}\big]\Big)
$$

$$
\textbf{(2) write}\qquad \eta_t\;=\;\rho_t\odot\eta_{t-1}+(1-\rho_t)\odot\eta_0\;+\;\textstyle\sum_{r}\sum_{h}\big(\pi^r_{t,h}\odot(\mathbf 1,\;y^r_{t,h})\big)\otimes a\big(y^r_{t,h},\,O^r_{t,h};\,\alpha^r_{t,h}\big)
$$

$$
\textbf{(3) read}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=\Big(L G_\tau M_tq^r_t,\;(LG_\tau)^{\odot2}\big[(\Lambda_t^{\odot-1}+M_t^{\odot2})\,q^r_t-(M_tq^r_t)^{\odot2}\big]\Big)\oplus D_\theta\Big(\mathrm{VIB}\big(\Pi[M_tq^r_t;\,\Lambda_t^{\odot-1}q^r_t;\,M_t^{\odot2}q^r_t;\,c^r_t]\big),\kappa_t,\varphi(\tau)\Big),\quad q^r_t=a(\hat x^r_t,O_{\rm ctx};\alpha^r_t)
$$

- **(1)** is the latent-cause posterior (the E-step): which of the K causes produced an observation x seen on rows O, given each cause's lived mean M and certainty Λ, under a time-sensitive Chinese-restaurant prior. Its learned "new cause" logit is log α. A cause that holds nothing is a free table: its entries sit at the population prior (W₀, Λ₀), its count is 0, and its prior mass is α/K. **So a slot birth is simply the posterior choosing an empty column**; there is no separate birth move.
- **(2)** is the M-step: forgetting toward the population and the conjugate write of what followed, both linear in the natural parameters, into the causes the posterior chose.
- **(3)** is the predictive mixture: line (1) evaluated with only the present context observed, then the mixture's mean and its total variance (within causes plus between causes).

### The objects

- **M = H ⊘ Λ** is the map (EE1's), **Λ** its certainty per association (EE1's setting C). W₀, Λ₀ ∈ ℝ^{P′×K} are trained population parameters; η₀ = (Λ₀, Λ₀ ⊙ W₀). Column j of (W₀, Λ₀) is a **population prototype**: what an unborn cause j looks like before anything is lived into it.
- **Rows.** The 910 future rows of EE1's frozen layout, [o, h, c] = person in seat order × bin (edges 0, 0.1, 0.5, 1, 2, 5, 15, 60 s) × 65 live channels, unchanged; plus **D = 64 context rows**, which hold the code of the moments filed into a cause. P′ = 974.
- **Codes.** x̃^r_t = LN(W_x c^r_t) ∈ ℝ^D, a LayerNormed head of the context c (EE1's MLP). It is written into the ring at t (with the new-cause logit) and read back when the moment's bins close, as EE1's ring stores key logits. The read query adds need only there: x̂^r_t = x̃^r_t + G_need d_t (X3 D6; G_need zero and frozen on Seamless).
- **The observation of a closing** (seat r, bin h, at step t): y^r_{t,h} ∈ ℝ^{P′} holds the pooled lived targets Y^r on the 130 rows (·, h, ·) and the pooled code x̄^r_{t,h} = Σ_i w_i x̃^r_i of the closing moments on the context rows, 0 elsewhere (EE1 §1.5's pooling, lived-time shares w_i).
- **O, the weighted mask of line (1)**, ∈ [0, ∞)^{P′}: on a closing, presence m (EE1's, including the K4 masks of §8) divided by a learned temperature τ_y,g per row group on the bin-h rows, and 1/τ_c on the context rows; 0 elsewhere. At the read (O_ctx), 1/τ_c on the context rows only.
- **Λ̃ = (Λ^{⊙−1} + ω)^{⊙−1}**, the predictive precision of each association (the cause's uncertainty plus the learned observation noise ω_p of row p).
- **ñ_j = (1/D) Σ_{p∈ctx} ω_p (Λ_pj − Λ₀_pj)₊**, the lived seconds filed into cause j: each closing adds ω·π = φ·ς·m on the context rows (below), so ñ counts confirmed lived time, decayed by the same forgetting as everything else. Through the forgetting rates, the CRP becomes **time-sensitive with a learned kernel** (a mixture of exponentials over slots and row groups, X3 B5), where Gershman et al. 2017 fixed K(Δτ) = 1/Δτ.
- **α^r_{t,h} = exp(ā)**, with ā the new-cause logit of the closing moments (a head of c at the moment, stored in the ring, pooled); at the read, α^r_t from the present c. "New cause" is learned, depends on context, and is never named.
- **π^r_{t,h} ∈ ℝ^{P′}**, evidence per row (EE1's): on the bin-h rows π = s · m · φ_h · ς / ω, with φ_h = min(1, ΔT_h / w_h) EE1's evidence clock, ς EE1's singular-evening factor (override semantics), s the operator's write factors; on the context rows, only at bin-0 closings, π = ς · ΔT_0 / (1 s · ω_ctx) (one lived second of context per second, counted once per moment). Elsewhere 0.
- **ρ_t = exp(−Δt r)**, r = r_min + softplus(a^row_g + a^slot_j + b_ρ,p) (+ r_drain on the configured object on gap steps): EE1-C's forgetting with its surprise feed off by default (§2.2).
- **(1, y) ⊗ a** places π ⊙ 1 into the Λ half and π ⊙ y into the H half of η, each spread over causes by the responsibility a ∈ Δ^{K−1}.
- **Read (3).** G_τ, L, Π, VIB, D_θ, κ, φ(τ) are EE1's and the harness's. Π maps each of the three reads (130 → 16, shared over bins). The variance read is the mixture's total variance per row (checked: law of total variance).

### Where-list (one named primitive or head each)

- Context c^r_t = MLP_θ(LN(x^r_t)), 487 → 640 → 512 (GELU), deterministic. x^r_t (487): both embeddings e (256); the bin-0 innovation of both people against the prior responsibility, Y₀ − M̄₀ a(x̄, O_ctx) (130); the prior read P_m(LN(M̄ q_{t−1})) (64); 17 summaries (14 row-group log within-cause variances at q_{t−1}, the log between-cause variance, H(q_{t−1}), the last bin-0 birth mass b, §8.3); κ (6); u (13); role bit (1).
- Heads of c: the code W_x (64), the new-cause logit (1), the forgetting heads a^slot (128) and a^row (15), the noise head a_ω (15). ω_p = max(ω_min, softplus(a_ω,g + b_ω,p)).
- Temperatures τ_y,g (14 row groups) and τ_c: softplus of learned scalars.
- ς: EE1's factor in full (off, learned predictive Student-t weight with ν > 1, dilute Huber at ℓ, keep at (κ, n)); the operator's value replaces the learned weight.

**Standard primitives used by name:** matrix products and einsums; softmax over the K causes; log; exp and softplus; LayerNorm; one stated MLP; elementwise reciprocal, square, max; EE1's predictive Student-t score weight and Huber factor (as named there); the fixed overlap map G_τ; VIB (the harness's); a ring buffer used as attention uses its KV cache. Nothing else.

### Honest count, and longer or shorter

- **Three display lines, three assignments of things that are new:** the responsibility a (a function, line 1, used at the write and at the read, as one attention formula is used in many places), η (line 2), and the read (line 3). M = H ⊘ Λ, Λ̃ and ñ are reads of η, listed above.
- **One point a critic may count differently.** Line (2) assigns one tensor, η = (Λ, H), by one linear recurrence with an additive input. EE1 wrote the same update as two lines, (1C/slot) and (2C/slot), in mean form (M and Λ). Written in natural parameters, they are one line (chk.py: identical to 1.8·10⁻¹⁵, forgetting included: Λ̄M̄ = ρΛM + (1 − ρ)Λ₀W₀). This is Adams and MacKay's sufficient-statistics update (ν ← ν + 1, χ ← χ + u(x); their eqs. 12–13) with forgetting toward the prior instead of a reset. A critic who counts the two halves of η separately counts four; the same critic would then count EE1-C/slot as three lines with two in the write. **The freed line is spent on the cause.**
- **The shortest EE design covering the same ground** is EE1 setting C with `write_form = slot` (an evidence-counted, hull-bounded write, X3 B2), 104 tokens in EE1's convention. EF4: line (1) 37, line (2) 27 (EE1's two slot lines: 54), line (3) 60 (EE1's: 50). **Total 124, about 19 % longer than EE1-C/slot and 4 % longer than EE1-C in its delta form (119).** All of the growth is line (1); line (2) is half the length of what it replaces.
- **The where-list is shorter than EE1-C's** by four items: no participation-ratio correction (CCEE1 found it belongs to the delta form only; the slot form's plain read is exact), no ē in the noise head, no cached slot surprise E and its two heads (`surprise_feed = off` by default, §2.2), and no key and query heads over slot indices. It adds four: the code head, the new-cause head, the two temperatures, and ñ.

### Identities (each checked privately or by the unit tests of §2.6)

- **Line (2) is X3 B2's conjugate online-EM step per association,** with the responsibility a as the soft assignment and forgetting toward the population prior: Λ_pj ← ρΛ_pj + (1 − ρ)Λ₀ + Σ π_p a_j, M_pj = H_pj/Λ_pj. Lines (1) and (2) together are **one E-step and one M-step per closing**, the incremental EM of Gershman et al. 2017 (their eqs. 5–7) with a conjugate (evidence-counted) M-step instead of a fixed-rate delta rule.
- **Evidence is conserved.** Σ_j a_j = 1, so a closing adds exactly π to the total certainty of each row across causes, however it is split. An encoder cannot manufacture certainty by spreading responsibility.
- **Hull bound.** Every M_pj is the information-weighted mean of W₀_pj and the targets ever filed into it (nonnegative weights). M stays in [min(W₀, y), max(W₀, y)] entrywise, at any α, rate, clock, gap or order.
- **The prior is a Chinese restaurant over a finite pool.** With equal likelihoods, the probability that a moment goes to one of K_free empty causes is α(K_free/K)/(N + α), N = Σ ñ (chk.py, exact). In the limit K → ∞ with K_free/K → 1 it is the CRP of Gershman, Blei and Niv's eq. 1. With a finite pool, births become harder as the pool fills: capacity enters the prior honestly instead of by a rule.
- **Birth mass.** Splitting each cause's prior into its lived part ñ_j and its new-table part α/K, the posterior probability that an observation opened a new cause is b = Σ_j a_j · (α/K)/(ñ_j + α/K) ∈ [0, 1]. It is a read, not a state.
- **Bayesian Occam, from the normaliser.** The −log Λ̃ term rewards a certain cause whose forecast fits and penalises a broad one. An unborn cause (Λ = Λ₀, broad) therefore wins only where every held cause misfits by more than the prior gap. This is why a small error is filed into the old cause and revises it, and a large one opens a new cause and leaves the old one intact; between the two lies a range where both happen in part, the "sweet spot" of Gershman et al. 2017. Here where those ranges lie is set by learned quantities (α, τ, ω, Λ₀, W₀ and the rates), not by a threshold.
- **Steady hazard.** Under forgetting at lifetime T_life with one lived second of context per second, ñ settles near T_life (chk.py: 60, 600, 3600 s). The per-second new-cause probability at equal fit is then about α/(T_life + α): a constant hazard in Adams and MacKay's sense (H = 1/λ), set jointly by α and the count's lifetime, both learned.
- **Gap.** On a gap step π = 0 and every write vanishes; stabilised forgetting composes (ρ₁ρ₂), so a gap is one step (EE1's identity, unchanged). Counts decay with it: after a long absence every cause is lighter, so new causes open more easily (an emergent consequence, placed beside `own.time` in §8, not decided).

### Nestings, exact by flags

| Arm | Flags | What it is |
|---|---|---|
| **EE1-C/slot** | `count_prior = off`, `lik = off`, `key_prior = head` (the score is EE1's key logit ℓ_j from c), `resp_map = sparsemax`, D = 0 | EE1's setting C, slot form, exactly: keys fixed at the moment by the encoder, revision in place |
| **no births** ("α = 0", Gershman, Blei and Niv's lesion) | α ≡ α_floor = 10⁻⁶ | content and outcome still choose among causes, but an empty cause is almost never opened; contradictions revise held causes |
| **prior-only filing** | `resp_input = context` (O on the context rows only at the write) | a cause is chosen by context alone, as in EE1, but by content addressing with counts and births |
| **no between-cause spread** | `mix_var = off` (σ² from Λ^{−1}q only) | the read's spread ignores disagreement between causes |
| **sticky (run-length-like) prior** | count lifetime forced short on the context rows, dormant causes drained to (W₀, Λ₀) | approximately BOCPD with K run hypotheses: only the current cause has mass, every other option is a fresh prior. Approximate, not exact; stated in §6 |

The first row is an exact nesting (a unit test, T2): with the likelihood and the count off and the key prior on, line (1) is softmax or sparsemax of EE1's key logits, and line (2) is EE1's (1C/slot) + (2C/slot).

---

## In words

- She keeps a pool of 128 causes. Each holds what she has lived under it: the codes of the moments it produced, and what followed them for both people over the next minute, with how sure she is of each entry and how much lived time it has explained.
- When the future of a moment arrives, she asks which cause produced that moment and that future, weighing how much each cause has already explained against how well it fits. If none fits well enough, the moment goes to an empty cause, which starts from the population's prototype. That is a new cause.
- What follows is written into the causes in proportion to that answer. So a future that contradicts a firm cause does not have to overwrite it: it can be filed apart, and the old association stays as it was, beside the new one.
- To forecast, she asks the same question with only the present context known, and reads the mixture of her causes' futures. Its spread includes how much the likely causes disagree.
- Nothing names a cause, a situation or an emotion. How many causes a life has, when one opens, and what counts as "the same context" are all learned.

---

## 1. Layout: EE1's, with two marked additions

EE1 §1 is kept: the 910 future rows and their order, the bins and widths, the channels and groups, K = 128, the pooled closing rule (C_max = 4, lived-time shares), the closing schedule and `lived` targets precomputed per chunk outside autograd, the ring as a functional tensor sized in seconds (R = 640 at 100 ms), the leak test, G_τ and the H1 path. Two deviations, each a flag with a reason:

1. **Context rows** [EF4]: D = 64 rows appended after the 910 future rows (P′ = 974). Reason: causes must be addressed by what they hold, not by a fixed head over slot indices. A head over indices would tie each slot to one population region forever, and a "birth" would mean nothing (X3 A1: a slot as a Gaussian over a joint key–value vector with a mass). Flag `ctx_rows = 64 | 0`; at 0, with `key_prior = head`, EE1 returns (T2).
2. **The ring stores the code and the new-cause logit** [EF4]: [R, 2, D + 1] bf16 (83,200 numbers, half of EE1's [R, 2, 128]), written out of place at `head` as in EE1 §1.4, gradient attached within a chunk.

The schedule (`pos`, `w`, `dT`, `Y`, `m`, `head`) and the `lived` signature are EE1's, unchanged. **The only interface addition to EE1's `MapCore` is none:** the code calls `schedule.py` and `lived.py` as they are.

---

## 2. Code

### 2.1 Modules (inside EE1's `mapfamily/`)

```
mapfamily/
  second/cause.py   forget_nat (natural-parameter forgetting, drain), resp (line 1, per seat and bin, and the read form),
                    count (ñ), evidence_y and evidence_ctx, scatter (line 2's write half), mix_read (line 3's state reads)
  core.py           CauseCore(Entrant): cause_step (pure); chunk forward with checkpointing every 25 steps; logs()
  config.py         + flags of §2.2 and the operator rows of §8 (cause_birth, keep_stat)
  tests/            + T1–T14 of §2.6
```

Everything else (layout, schedule, lived, singular, keys for the nesting arm) is imported from EE1 unchanged, so the EE1-C/slot arm runs EE1's own code.

### 2.2 Flags (arms; one value per run, chosen by the comparison, never by the operator)

| Flag | Values (default first) | What it selects |
|---|---|---|
| `count_prior` | on \| off | log(ñ + α/K) in line (1), or a uniform prior |
| `lik` | on \| off | the likelihood term of line (1) |
| `key_prior` | none \| head | add EE1's key logit ℓ_j(c) to line (1) (the EE1 nesting; it breaks exchangeability of causes) |
| `resp_map` | softmax \| sparsemax | the map in line (1); sparsemax gives exact zeros (EE1's keys) at the cost of the posterior's log-probability meaning |
| `resp_input` | context+outcome \| context | the write's O: context and the closing bin's futures, or context only |
| `ctx_rows` | 64 \| 32 \| 0 | D |
| `ctx_share` | bin0 \| equal | context evidence at bin-0 closings only, or 1/7 at each bin's closing |
| `mix_var` | on \| off | between-cause variance in line (3) |
| `score_lik` | gauss \| student | Gaussian or Student-t log-likelihood in line (1) (glitch-robust filing) |
| `surprise_feed` | off \| on | EE1's w_g E in the forgetting rate and v_g ē in ω (off by default here: persistent surprise is answered by filing apart, which is the operation's point; on as EE1's route) |
| `evidence_clock` | phi \| learned | EE1's |
| `maps` | one \| two | one pool of causes for both seats, or one per seat |
| `alpha_scope` | moment \| present | the new-cause logit stored with the moment, or taken from the present c at closing |

### 2.3 Operator rows (configurations; §8 gives meanings and training)

u ∈ ℝ^{13} given to c: EE1's eleven (s^∘; s^• face, head, voice, words; `k4_words_input`; 1/ℓ; the learned bit; 1/κ; log n_keep; the r_min code) plus `keep_stat` (1 bit) and the `cause_birth` code (1; 0 in the main runs, §8.4).

### 2.4 Tensors

**State per stream**

| Tensor | Shape | Type | Numbers |
|---|---|---|---|
| Λ, H | [974, 128] each | fp32 | 249,344 |
| ring (code, new-cause logit) | [640, 2, 65] | bf16 | 83,200 |
| q_{t−1} | [2, 128] | fp32 | 256 |
| rate heads for the next step | [15] + [128] | fp32 | 143 |
| live only: feature ring for `lived`; metadata | as EE1 | | 83,200; 3,200 |

About 0.33 M numbers (≈ 1.2 MB) per stream, against EE1's 0.40 M. It does not grow with the life lived; a cause pool of fixed size is the price (§7.3).

**Per step (B streams, both seats):** e [B, 2, 128]; κ [B, 6]; u [B, 13]; dt, gap, reset [B]; the schedule slice as EE1; gathered ring records [B, 7, 4, 2, 65]; pooled codes and logits [B, 2, 7, 65]; responsibilities a [B, 2, 7, 128]; evidence π [B, 2, 2, 7, 65] and π_ctx [B, 2]; q [B, 2, 128]; read vector r [B, 2, 848] (3 × 7 × 16 + 512); mu_lin, var_lin [B, 2, 2, 7, 69].

### 2.5 Forward pass (30 lines)

```python
# B streams; seats s=0 her, 1 him; rows: future (o,h,c) = 2x7x65 = 910, then context D=64; K=128 causes; C=4 closings
def cause_step(inp, sch, st, W, cfg):                       # pure function of (inputs, schedule slice, state): checkpoint-safe
    st = tree_where(inp.reset, W.init_state(), st)          # every cause unborn at a session start: Λ=Λ0, H=Λ0⊙W0
    Lam, H, ring, qp, rt = st                               # Lam,H:[B,974,K] fp32; ring:[B,R,2,D+1] bf16; qp:[B,2,K]
    rho = W.forget_rate(cfg.absence_clock(inp.dt, inp.gap, inp.u), rt, inp.gap, cfg, inp.u)  # [B,974,K] e^{-Δt r} (+drain)
    Lb = rho*Lam + (1-rho)*W.L0;  Hb = rho*H + (1-rho)*W.L0*W.W0                            # (2): forgetting, natural form
    Mb, At = Hb/Lb, 1/(1/Lb + W.om[:, None])                # means; predictive precision Λ̃ per association
    rec = einsum('bhc,bhcsd->bshd', sch.w, batched_gather(ring, sch.pos).float())         # pooled [code, ā] [B,2,7,D+1]
    xc, la = rec[..., :W.D], rec[..., W.D]                  # codes of the closing moments; their new-cause logits
    n = W.count(Lb)                                         # [B,K] ñ: lived seconds filed into each cause
    Oy = cfg.resp_mask(sch.m, inp.u) / W.tau_y              # [B,2,2,7,65]: presence (K4 masks under (i)-(iii)) ⊘ temperature
    a = W.resp(n, la, xc, sch.Y, Oy, Mb, At, cfg)           # (1) per seat and bin: [B,2,7,K]
    q0 = W.resp(n, la[..., :1], xc[..., :1, :], None, None, Mb, At, cfg)                   # (1) context only, bin 0: [B,2,1,K]
    inn0 = sch.Y[..., 0, :] - einsum('bocj,bsj->bsoc', Mb[:, :910].view(-1, 2, 7, 65, W.K)[:, :, 0], q0[:, :, 0])  # [B,2,2,65]
    pi = W.evidence_y(sch.m, sch.dT, Mb, At, sch.Y, a, cfg, inp.u)    # s·m·φ·ς/ω on future rows [B,2,2,7,65]
    pc = W.evidence_ctx(sch.dT[:, 0], Mb, At, xc[:, :, 0], a[:, :, 0], cfg, inp.u)   # ς·ΔT0/(1 s·ω_ctx) on context rows [B,2,D]
    dL, dH = W.scatter(pi, pc, sch.Y, xc[:, :, 0], a)       # Σ_r Σ_h π⊙(1, y) ⊗ a, each row with its own bin's a: 2 x [B,974,K]
    Lam, H = Lb + dL, Hb + dH                               # (2): the write
    M = H/Lam
    pr = W.Pm(LN(einsum('bpj,bsj->bsp', Mb[:, :910], qp)))  # [B,2,64] prior read at the last responsibility
    x = cat(inp.e, inp.e.flip(1), inn0.flatten(2), pr, W.summ(Lam, M, qp, a), bc(inp.kap, inp.u, W.role), -1)  # [B,2,487]
    c = W.mlp(LN(x)); hd = W.heads(c)                       # c [B,2,512]; hd.code [B,2,D] (LayerNormed), hd.na [B,2]
    q = W.resp(W.count(Lam), hd.na[:, :, None], (hd.code + cfg.need(inp.u) @ W.Gn.T)[:, :, None], None, None, M, 1/(1/Lam + W.om[:, None]), cfg)[:, :, 0]  # (3)'s q
    mq, wv, m2 = (einsum('bpj,bsj->bsp', T[:, :910], q) for T in (M, 1/Lam, M*M))           # [B,2,910] each
    rk = mq.view(-1, 2, 2, 7, 65); rv = (wv + m2 - mq*mq).view(-1, 2, 2, 7, 65)             # mixture mean; total variance
    r = cat(*[W.Pi[i](v.view(-1, 2, 2, 7, 65).permute(0, 1, 3, 2, 4).flatten(3)).flatten(2) for i, v in enumerate((mq, wv, m2))], c, -1)
    ring = torch.where(onehot(sch.head, W.R)[:, :, None, None], cat(hd.code, hd.na[..., None], -1).to(ring.dtype)[:, None], ring)
    mu_lin, var_lin = W.L(rk), (W.L * W.L)(rv if cfg.mix_var else wv.view(-1, 2, 2, 7, 65))  # H1 path, per bin
    return (r, mu_lin, var_lin), (Lam, H, ring, q, W.rates(c, cfg, inp.u))                # [B,2,848]; next state
```

**The helpers** (each one where-list item, written out so the code is complete):

```python
def resp(n, la, xc, Y, Oy, M, At, cfg, W):          # line (1). la [B,2,H]; xc [B,2,H,D]; Y,Oy [B,2,2,H',65] or None (context only)
    prior = log(n[:, None, None] + exp(la)[..., None]/W.K)                        # [B,2,H,K]  log(ñ + α/K); 0 if count_prior off
    Mc, Ac = M[:, 910:], At[:, 910:]                                              # context rows [B,D,K]
    s = -0.5/W.tau_c * (einsum('bshd,bdj->bshj', xc**2, Ac) - 2*einsum('bshd,bdj->bshj', xc, Ac*Mc)
                        + (Ac*Mc**2 - log(Ac)).sum(1)[:, None, None])             # context part, expanded square
    if Y is not None and cfg.resp_input == 'context+outcome':
        Mf, Af = M[:, :910].view(-1, 2, 7, 65, W.K), At[:, :910].view(-1, 2, 7, 65, W.K)
        s = s - 0.5*(einsum('bsohc,bohcj->bshj', Oy*Y**2, Af) - 2*einsum('bsohc,bohcj->bshj', Oy*Y, Af*Mf)
                     + einsum('bsohc,bohcj->bshj', Oy, Af*Mf**2 - log(Af)))       # bin-h rows only: one contraction per bin
    return cfg.resp_map(prior*cfg.count_prior + s*cfg.lik + cfg.key_prior_term())  # softmax (default) over K

def count(L, W):                                    # ñ_j = mean over context rows of ω (Λ − Λ0)+
    return (W.om[910:, None] * (L[:, 910:] - W.L0[910:]).clamp_min(0)).mean(1)

def scatter(pi, pc, Y, xc0, a, W):                  # line (2)'s write half; each future row takes its own bin's responsibility
    dLf = einsum('bsohc,bshj->bohcj', pi, a).flatten(1, 3); dHf = einsum('bsohc,bshj->bohcj', pi*Y, a).flatten(1, 3)
    dLc = einsum('bsd,bsj->bdj', pc, a[:, :, 0]);       dHc = einsum('bsd,bsj->bdj', pc*xc0, a[:, :, 0])  # context rows: bin-0 a
    return cat(dLf, dLc, 1), cat(dHf, dHc, 1)

def forget_rate(Tg, rt, gap, cfg, u, W):            # EE1-C's rate without the surprise feed (flag); drain on gap steps only
    r = cfg.r_min(u)[:, None, None] + softplus(W.rowexp15(rt.row) + rt.slot[:, None] + W.b_rho[:, None]) + cfg.drain_rows(u, gap)
    return exp(-Tg[:, None, None] * r)
```

Notes on the pass:
- `resp` never forms a [B, 2, 7, 910, K] tensor: the future part contracts per bin over (o, c), so the score costs about 3 × 2 × 910 × K per step (§3).
- `evidence_y` is EE1's `evidence` with ē removed and ε̃ taken against the responsibility-weighted forecast, ε̃² = (Y − M̄a)²/(Σ_j a_j/Λ̄ + ω); ς (all levels, override semantics) is EE1's `W.sing.C` on ε̃. `evidence_ctx` applies ς under `keep_stat = birth` with the birth mass b of §8.3 as its statistic.
- **Gradients.** Through the responsibility into the codes (ring logits attached within a chunk), the new-cause head, the temperatures, ω, W₀, Λ₀ and the rates, as MOCA backpropagates through its run-length belief. The state is detached at chunk ends, as in EE1.
- log Λ̃ and 1/Λ are safe: Λ ≥ min(Λ₀, Λ_init) > 0 (EE1's bound). log(ñ + α/K) is finite with α ≥ α_floor = 10⁻⁶.

### 2.6 Initial state and initialisation

- **State at a reset:** Λ = Λ₀, H = Λ₀ ⊙ W₀ (every cause unborn, ñ = 0); ring zeros (never read before written); q_{t−1} uniform; rates from the biases.
- **W₀ future rows** at the population mean future per bin plus small noise per column (EE1). **W₀ context rows** as 128 random unit-norm prototype codes. **Λ₀** = 1 (standardised units) on future rows, 1 on context rows. ω ≈ 1.
- **New-cause logit** bias at log α = 0 (α = 1 lived second). Temperatures: τ_y,g = 130/8 and τ_c = 64/8, so each block counts about eight effective rows at the start (rows are correlated; the temperatures are learned).
- Slot forgetting rates log-spaced over lifetimes 1 s – 1 h across slots (X3 B5), the context rows' rates sharing the slot's head.

### 2.7 Unit tests (code tests, not experiments; nothing trains until all pass)

| # | Test | Pins |
|---|---|---|
| T1 | line (2) in natural form equals EE1's (1C/slot), (2C/slot) with K → a, forgetting included (fp64, 10⁻¹²) | natural form |
| T2 | `count_prior = off`, `lik = off`, `key_prior = head`, `resp_map = sparsemax`, D = 0: one step equals EE1's C/slot step bit for bit (EE1's code imported) | EE1 nesting |
| T3 | equal likelihoods: P(new) = α(K_free/K)/(N + α) | CRP prior |
| T4 | σ² of line (3) equals Σ_j q_j(1/Λ_j + (M_j − μ)²) | total variance |
| T5 | 10⁵ random steps: M within [min(W₀, y), max(W₀, y)] entrywise | hull bound |
| T6 | Σ_j ΔΛ_pj = π_p for every row | evidence conserved |
| T7 | a gap of Δt equals n substeps of Δt/n at held rates (10⁻¹²) | a gap is one step |
| T8 | first step after a reset and after a gap: forward and every gradient finite, at α = α_floor, zero closings, zero presence, every singular-evening level | NaN guards |
| T9 | permuting causes (W₀, Λ₀ columns, b_ρ, the a^slot head's output rows, the state) permutes a, q and the state and leaves every output unchanged (with `key_prior = none`) | causes are exchangeable up to their prototypes |
| T10 | seat swap with the role bit flipped gives the same update | tied seats |
| T11 | under K4 (i): perturbing his covered targets leaves a, π and the state unchanged; under (ii): perturbing his covered inputs leaves the stored codes and α unchanged (they come from the write context c_w) | K4 row compliance |
| T12 | checkpointed and plain chunk forwards give identical states and gradients | pure step |
| T13 | b = Σ_j a_j(α/K)/(ñ_j + α/K) lies in [0, 1] and equals 1 on a fresh state | birth mass |
| T14 | leak test, as EE1 T17, with the ring's codes | H3 |

---

## 3. Shapes, parameters, cost

### Parameters (P′ = 974, K = 128, D = 64, c = 512; count.py)

| Parameter | Shape | Count |
|---|---|---|
| W₀ | 974 × 128 | 124,672 |
| log Λ₀ (row ⊕ slot); b_ρ, b_ω per row; b_ν per row group; τ_y (14), τ_c; new-cause bias | 1,102; 1,948; 15; 15; 1 | ≈ 3,100 |
| LN on x; MLP 487 → 640 → 512 | | 641,486 |
| heads: code 64, new-cause 1, a^slot 128, a^row 15, a_ω 15 | 512 × 223 + biases | 114,399 |
| P_m with its LayerNorm (910 → 64) | | 60,124 |
| Π (three reads, 130 → 16) | | 6,288 |
| L (65 → 69) | | 4,554 |
| G_need | D × n_d | 0 (zero, frozen) |
| **Core total** | | **≈ 0.95 M** |

Within EB6's 1.0 M ± 10 %. Against EE1-C (0.98 M): the two 128-wide key and query heads (131 k) leave; the code head, context rows and a wider MLP (640 hidden instead of 576, to stay in the band) enter.

### Cost per step (both seats); PK′ = 124,672 multiply-adds

| Forget | Λ̃ | Line (1) at closings (7 bins × 2 seats, future + context) | ñ | Write (Λ, H) | Reads (q, Mq, Λ⁻¹q, M²q; prior read) | Map total |
|---|---|---|---|---|---|---|
| 8 | 2 | ≈ 8.4 | 0.1 | 4 | 2 + 3 + 2 + 2 | **≈ 32 PK′ ≈ 4.0 M** |

Plus the encoder (2 × 0.64 M), heads (2 × 0.11 M) and P_m (2 × 0.06 M): **≈ 5.7 M multiply-adds per step**, under 0.1 GFLOP/s at 10 Hz on the Mac. There is no 2 × 2 solve and no hand-written backward.

### Memory and time for training (estimates from shapes, not measured)

- Bandwidth-bound like EE1 (one [B, P′, K] fp32 tensor at B = 64 is 32 MB). Saved per stream-step in a recomputed segment: Λ̄, H̄, Λ̃, Λ, H and the three products Λ̃M, Λ̃M², log Λ̃ formed by line (1) ≈ 8 PK′ ≈ 4 MB, eager.
- **Peak at B = 64, L = 600, checkpoints every 25 steps: ≈ 12–14 GB** (between EE1-C with and without its hand-written backward); L = 1,200: ≈ 14–16 GB. One 24-GB GPU.
- **Time per epoch:** EE1-C/slot's 2.0–3.5 h plus about 20 % for line (1): **≈ 2.4–4.2 h** (1.0·10⁸ processed steps, B = 64). A gate run (three passes over 2 %, capped at 2 h): 0.15–0.25 h.

---

## 4. Training data and objective (harness v4; v5 when EF3 replaces it)

### 4.1 Data and streams

- Seamless Interaction, `official_split = train`, both people of every interaction, 100-ms windows of both people through EB6's session cache and stream iterator (EE1 §4.1–§4.2, unchanged): one session per stream with its interactions in a fresh random order each epoch, gap steps between interactions (Δt_gap = 0 with p = 0.1, else log-uniform on [10 s, 1 day]), decimation per stream per epoch, a 2 % jitter drop, random first offsets. Selection on `eval_disjoint` dev; test on `eval_disjoint` test and the person-disjoint `v3_split` test.
- "Similar" corpora count only if extracted by the same pipeline (training/data/). None is named.
- **Why chained sessions matter more here than for EE1.** A cause earns its keep when its context recurs after something else has been lived. Chained interactions with sampled gaps are where that happens in Seamless; the 15 % single-interaction warm-up stays.

### 4.2 Objective

The harness loss, unchanged (EB6 formula 2, as EE1 §4.4):

$$
\mathcal L=\mathcal L_{\rm pred}(\circ)+\lambda_\bullet\mathcal L_{\rm pred}(\bullet)+\beta\sum_t\sum_{d=1}^{64}\max(\lambda_{\rm fb},\mathrm{KL}_d)-\alpha_{\rm nce}\sum_t\log\frac{e^{s(\mu_t,\psi_t^+)}}{\sum_{\psi\in\{\psi_t^+\}\cup\mathcal N_t}e^{s(\mu_t,\psi)}}
$$

- **L_pred:** the masked likelihood of both people's 69 channels and the words group at horizons τ log-uniform on [0.1, 30] s; Gaussian mean μ_lin + μ_D and variance σ²_lin + σ²_D from line (3). **The mixture's total variance is scored by the common likelihood itself**, so calibrating the forecast trains how causes split (between-cause spread) and how sure each is (within-cause spread), with no extra term.
- λ_• = 0 and no own extra term: the main runs are extras-off runs. β chosen on the GRU only; InfoNCE on the real run only.
- **The write and the cause posterior are not losses.** Lines (1)–(2) run online in the forward pass. The loss trains everything that shapes them (codes, the new-cause head, temperatures, ω, W₀, Λ₀, rates, the encoder, Π, L) by backpropagation through time and through the responsibilities, exactly MOCA's recipe (summed NLL of the predictive mixture, gradients through the filter), applied to a CRP filter over a fixed pool instead of a run-length filter.

### 4.3 Why this objective makes her state carry what brief.md's Principles ask

- **Expectation as the state, now with structure.** The forecast is the mixture L G_τ M q. It is lowest when causes group moments whose futures agree, and when the present context picks the right group. The lived partition of her experience into causes is what the loss shapes, so the categories are learned, per relationship, and unnamed (Principle 2; X3 D3's "states with equal future laws merged; categories have a place, with nothing named", here online).
- **Persistence (Goal).** W₀ and Λ₀ are shared by everyone; only Λ − Λ₀ and the lived means, including which causes exist and how much each has explained, carry this pair. Forecasts on later interactions improve if causes survive the gaps and are found again by their context. That gradient trains the rates, α and the temperatures.
- **Keeping what was learned (the slot's point).** A forecast on a later interaction whose context belongs to an older cause is better if the old cause was not overwritten in between. The loss therefore pays for filing contradictions apart when they recur in their own contexts, and for revising in place when they do not. Which of the two the data favour is learned; the operator can override it (§8.4).
- **Others through her own body (Principle 3).** Both seats file into one pool of causes (by default) in the same body coordinates, and his lived futures are written into causes she forecasts from. Mirroring can emerge; nothing prevents it.
- **Homeostasis (Principle 6) and one objective (Principle 10).** Every term is a proper score of a forecast or a discrimination of his real future; nothing about him is maximised. No term names a situation; no label; no reward.

### 4.4 What it cannot give

- Seamless has no body: need enters only the read query (G_need zero), valence only once a body port exists (X3 C4). ϑ_N has no effect (§8).
- Days and weeks are not in the data; count lifetimes are identified only up to session length plus sampled gaps. How many causes a long life needs is extrapolated.
- Seamless has about 1.2 sessions per person (X1 S7's caveat). Causes that recur across days with one partner are never trained; causes that recur within a chained session are.

---

## 5. Recipe, gate, run plan, baselines and decision rules

### 5.1 Recipe

- B = 64 streams, both seats in one pass; L = 600 processed steps, state carried and detached across chunks; checkpoint every 25 steps; bf16 matrix products with Λ, H, the score and logs in fp32; ring bf16. AdamW, lr from the gate ({10⁻³, 3·10⁻⁴}), cosine decay with 1,000 warm-up steps, weight decay 0.01 on MLP, heads, P_m, Π, L (not on W₀, Λ₀, biases, temperatures), gradient clipping at 1.0. `torch.compile` of `cause_step` with CUDA graphs per chunk. Curriculum: single interactions for the first 15 % of steps, then chained sessions.

### 5.2 The learnability gate (EB6 §6.4, with the cause-specific conditions)

- **Stable and competitive:** no NaN; state norm within 10× over the longest chained stream; dev L_pred at 0.5–3 s within the GRU's seed spread.
- **Alive:** at the end of the longest chained stream, more than 8 causes with ñ > 1 s and fewer than K − 4 (neither one cause absorbing everything nor the pool exhausted); births per lived minute strictly between 10⁻³ and 10; median max_j a_j at closings between 0.3 and 0.99 (neither uniform nor frozen one-hot); the read's 68 % interval covers 55–80 % per bin; mean between-cause share of the read variance strictly between 0 and 1.
- **Not filing glitches:** the share of births whose cause receives no further evidence within 60 s is logged; above 50 % the `score_lik = student` arm replaces the Gaussian (pre-registered).
- An arm that fails stops there, the failed condition named.

### 5.3 Run plan and budget (one 24-GB GPU; per-epoch times of §3)

| Phase | What | GPU-hours |
|---|---|---|
| 0 | unit tests T1–T14 and EE1's (code, not experiments); leak test | ≈ 0.2 |
| 1 Gate | ≈ 12 runs: EF4 at 2 lrs; no births; prior-only filing; `mix_var = off`; `resp_map = sparsemax`; `score_lik = student`; `ctx_share = equal`; `ctx_rows = 32`; `surprise_feed = on`; `maps = two`; `cause_birth_trained` (§8.4) | 1.8–3.0 |
| 2 Full, 1 seed, 1 epoch | EF4 (2.4–4.2); no births (2.4–4.2); prior-only filing (2.4–4.2); EE1-C/slot (2.0–3.5; **shared with EF1/EE1** if run there) | 7.2–12.6 (+2.0–3.5 if not shared) |
| 3 Seeds (2 more) | EF4 and EE1-C/slot | 8.8–15.4 |
| 4 Paired long run (H5) | EF4 at L = 1,200 with EE1-C/slot | 4.4–7.7 |
| 5 Evaluation | bin windows, every row level side by side, the return slice (§5.4), cause logs | 1.0–1.5 |
| **Total** | | **≈ 23–40, central ≈ 31** (≈ 25–44 if EE1-C/slot is not shared) |

### 5.4 Baselines, the slice, and the decision rules (pre-registered)

**Baselines.**
1. **Decisive nesting arm: EE1-C/slot** (T2). *The claim:* inferring causes from content, outcome and counts beats a fixed encoder key at equal state.
2. **No births** (α = α_floor). *The claim:* opening new causes, not only choosing among held ones, carries the gain (Gershman, Blei and Niv's lesion, as an arm).
3. **Prior-only filing** (`resp_input = context`). *The claim:* filing a moment by what followed it matters.
4. `mix_var = off` (gate; full run by trigger). *The claim:* between-cause spread improves calibration.
5. **Across families:** EE2 (overlay by exact records), EE5 / EF2 (counting coverage), EF5, EF6; EB6's GRU, Mamba-2, Gated DeltaNet, Transformer-XL, whole-session Transformer; floors.

**The return slice (label-free).** Moments whose context, in the frozen harness embedding e, is far from every moment of the previous 5 lived minutes and near some earlier moment of the same stream (both by a percentile fixed on dev). It is defined on data, the same for every entrant, and names nothing. It is where keeping an old cause intact should pay.

**The rules (harness v4 rule 2 and rule 3):**
- EF4 counts only if it beats EE1-C/slot on L_pred at 2–30 s on interactions k ≥ 2 by more than both twice the seed SD and the bootstrap 95 % half-width, **on the primary mixture and at every trained level of every row, side by side**; a sign flip at any level makes the result level-dependent and not a win there. Otherwise it is scored as EE1-C/slot.
- "Births matter" needs EF4 over the no-births arm on the same rule; "outcome filing matters" needs EF4 over prior-only filing. Both are reported on the return slice as well, labelled as a slice.
- "Keeps the old beside the new" needs the margin over EE1-C/slot on the return slice to exceed its margin on the complement, under the same rule.
- Calibration claims (between-cause spread) need better coverage of the read per bin at equal NLL against `mix_var = off`.
- Across families nothing is averaged; ranking only under rule 2's margin, paired by stream, on the slice the baselines can represent.

---

## 6. Comparison

### 6.1 With existing operations

| Operation | What it shares | What this operation adds or does differently |
|---|---|---|
| **Softmax attention** | a softmax over stored items; counts enter implicitly (n similar keys get about n times the mass) | the items are K causes, each a summary of many moments with a precision and an explicit count; the score is a Gaussian log-likelihood with per-entry precision and its normaliser (an L2-type attention with Occam), not a dot product; and there is a **"none of these" option**: an empty cause reading the population prior, at learned prior mass α/K. Attention has no mass for "new": all of it goes to the past (a learned sink token is the nearest thing, and it reads nothing). Attention also never writes back; here the same posterior, with the outcome known, decides where the moment is filed |
| **Linear attention, DeltaNet, Gated DeltaNet, fast weights** | an associative matrix written online | they revise in place: a key that recurs with a new value overwrites the old association (the delta rule's point). Here a contradicting outcome can go to another column, and both associations stay readable; the key used to write is chosen after the outcome is seen |
| **S4, Mamba** | elapsed-time decay; input-dependent selection | one vector state with no partition; selection depends on the input only, never on what followed. Two incompatible associations for one context can coexist only if training dedicates separate dimensions to them in advance; here a new column is opened at run time |
| **LSTM, GRU** | gates | no binding and no count; a contradiction moves the one state |
| **NTM, DNC** | content addressing over slots; DNC's usage-based allocation of free locations (Graves et al. 2016, as known, not reread) | DNC chooses between content and allocation by a learned gate, and its usage rises with writes and falls by read-triggered free gates. Here one posterior decides, with the outcome's likelihood, the cause's certainty and a forgetting count as a CRP prior; "free" means a cause whose lived evidence has decayed to the population prior. The values are lived futures, not the present vector |
| **Slot Attention** (Locatello et al. 2020, research/locatello-2020-slot-attention.md) | a softmax over slots that makes slots compete for inputs | slots persist across a life with counts and certainties, are born and freed, and are filed by outcome; one E-step per closing instead of iterations per frame |
| **Mixture of experts** (Shazeer et al. 2017) | a gate over experts | the gate here is a posterior that uses the outcome at the write, and an expert's "parameters" are in the state, written in the forward pass, not by SGD |
| **Kalman Delta Networks, Kalman Linear Attention** (as read by CCEC1/CCED1/CCEE1) | Gaussian online regression with precision as state | one Gaussian per association; here a **mixture of Gaussians** (one per cause) with a posterior over components; forgetting toward a population prior per component |
| **Switching filters; X2 I6 (library of versions), X3 A6 (soft regime posterior)** | a posterior over K predictors | those use a K × K transition matrix and fixed predictors; here no transition matrix (an exchangeable, count-based prior), predictors written in the forward pass, births from the population, and the filing is per moment and per window, not one regime per frame |
| **BOCPD** (Adams and MacKay 2007) | a posterior over "which regime", a hazard, conjugate sufficient statistics updated in one line | BOCPD's options are "the current run" or "a fresh prior"; an ended run is never revisited, and its statistics are discarded. Here an ended cause stays in the pool with its content and can win again when its context returns. The sticky arm of §Nestings approximates BOCPD with K run hypotheses; the steady hazard is α/(T_life + α) |
| **MOCA** (Harrison et al. 2020) | differentiable BOCPD trained end to end by the NLL of the predictive mixture; one copy of posterior statistics per hypothesis | MOCA keeps one copy per run length and resets at a changepoint; EF4 keeps one copy per cause in a fixed pool and can return to old causes; its statistics are per association over two people's futures at seven horizons |
| **CN-DPM** (Lee et al. 2020) | Dirichlet-process expansion instead of overwriting, for task-free continual learning | its experts are networks added and trained by SGD (as its abstract states); here causes are conjugate statistics inside the state, in a fixed pool, differentiable end to end |
| **Latent-cause models** (Gershman, Blei and Niv 2010; Gershman et al. 2017) | CRP prior, per-cause likelihood, posterior over causes, an EM loop; new cause versus modification decided by prediction error | trained end to end on real interaction data, with learned codes, temperatures, noise, prototypes and a learned count kernel; deterministic soft posterior instead of a particle filter; a finite pool; features are two people's continuous futures at seven horizons, not a few discrete cues |

### 6.2 With EE1–EE5 (what the existing candidates already cover)

| | How a moment is filed | What a later contradiction does | Where an old association can survive | Spread of the forecast |
|---|---|---|---|---|
| **EE1** | by an encoder key fixed at the moment | revises in place at its certainty-weighted gain (erase-like) | nowhere, except by the operator's keep (κ, n) | within one mean (C); none (S) |
| **EE2** | as EE1 for the map; the store keeps exact moments | the map revises; the record stays | exact records in the store (moments, not causes), by standing | EE1-C's |
| **EE3** | EE1's map read by an SSM | revises | held entries under the operator's keep masks | from the SSM |
| **EE4** | event keys | overwrites within a slot | exempt slot-groups (operator) | from the cells |
| **EE5** | attention over a window plus addressed memory | delta revision of values; coverage counts writes | reserved columns (operator) | from the decoder |
| **EF4** | **by a posterior that uses the context, what followed, the causes' certainty and their counts** | **files apart when it misfits by more than the prior gap; revises in place when it fits** | **in its own cause, as a generalising association (not an exact moment), by inference, for ordinary content** | **within-cause plus between-cause (mixture)** |

---

## 7. What it learns that EE1–EE5 cannot, what it cannot, and what it risks

### 7.1 What it can learn that EE1–EE5 cannot

1. **Keeping an old association intact beside a new one, and returning to it.** When the same context comes to be followed by something else, the new futures can be filed under a new cause. The old cause keeps its content and its certainty, and when the old context's cues return, the posterior can choose it again. In EE1, EE3, EE4 and EE5 the later futures revise the same entries; in EE2 an exact moment survives in the store, but the generalising association is revised. None of them does this for ordinary (non-singular) content by inference, without an operator mask.
2. **Filing by what followed (retrospective partition).** A moment's address is decided after its future is known. Two moments with the same context and different futures can be split; two with different contexts and the same future can be joined. The partition of her lived contexts is therefore learned online, per relationship, by the futures they lead to, not fixed at the moment by a population encoder. This is the online form of X3 D3's causal-state quotient.
3. **How many causes a relationship has, and when a new one opens,** as learned, label-free reads: live causes (ñ > 1 s), births per lived minute, birth mass b per moment.
4. **A forecast that knows its causes disagree.** When the present context fits two causes with different futures, the read's variance includes their disagreement, and H(q) is a native measure of "which of my causes is this". EE1's read averages the slots its key touches and reports only within-slot spread.
5. **A learned line between revising and filing apart.** Where a contradiction erases and where it overlays is set by learned quantities (α, the temperatures, ω, the prototypes, the count kernel); the record's erasing-or-overlaying question gets an operator row with a lever that reaches it directly (§8.4).

### 7.2 What it cannot do

- **Recall one moment exactly** (EE2 can, within its store). A cause is a summary.
- **One cause per moment across its bins.** Each lived window is filed by its own evidence (and the context rows by bin 0). Holding one cause per moment across its minute would need the ring to accumulate log-evidence as bins close, a fourth assignment. Stated, not hidden.
- **More than K causes alive at once.** When the pool is full, a birth lands on the cause whose count and fit are lowest and mixes into what is left of it (forgetting by competition, X2 I12). Logged.
- **Order between causes** (which cause tends to follow which): there is no transition matrix (X2 I6, X3 A6 have one).
- **Causes within causes** (hierarchy), and **superposition within a cause** (the delta form's least-squares capacity; EE1 keeps that form).
- **The size split** of EE1-S (a fourth assignment).

### 7.3 What it risks, each with a repair

1. **One cause absorbs everything** (the CRP's rich-get-richer at large counts). *Repair:* forgetting bounds counts (and `certainty_bounds` bounds them from above); the gate's "more than 8 live causes"; α learned per context; temperatures learned.
2. **Glitch births.** A tracking error misfits every cause and opens a new one. *Repair:* QC-flagged frames enter at presence 0 (harness); the data clip at dilute levels; the `score_lik = student` arm, pre-registered to replace the Gaussian if more than half the births are never confirmed within 60 s; an unconfirmed cause has little evidence, so it is rarely chosen and decays.
3. **Collapse of the codes** (all contexts coded alike, so context stops discriminating). *Repair:* LayerNorm fixes the code's scale; collapse costs forecast likelihood, because the read's q then cannot select; the gate logs code-row variance across causes.
4. **Sharp posteriors give small gradients** (a softmax of sums of 194 squared errors). *Repair:* learned temperatures initialised at about eight effective rows per block; the gate's "median max a between 0.3 and 0.99".
5. **Credit for slow quantities** (α and the count kernel act over minutes). *Repair:* the sampled gaps inside chunks train them, as for EE1's rates (EE1 §4.6); the paired L = 1,200 run.
6. **Exchangeability is only up to prototypes.** Columns of W₀ are population prototypes, so a lived cause of a kind no prototype fits starts from a poor prior. *Repair:* the prior is broad (Λ₀ learned); T9 pins exchangeability given the prototypes; an arm with W₀ shared across all columns (one population prototype, fully exchangeable) is the gate's check if prototype use concentrates on few columns.

---

## 8. Configurations the operator chooses (nothing decided)

### 8.1 The rows

| Configuration | What it sets in EF4 | Training |
|---|---|---|
| `self_write` s^∘ | factor on future rows holding her features, both seats | {0, ½, 1} |
| `k4_write` s^• per group (face, head, voice, words) | factor on his rows' evidence | {0, ½, 1} per group |
| K4 readings (D172, (i), (ii), (iii)), `k4_scope` | §8.2 | harness v4/v5's K4 phase |
| K4's word clause | met at `k4_write[words] = 1` (§8.2) | — |
| `need_acts_stored` (ϑ_N) | the `lived` source of her rows (EE1's) | not trainable on Seamless |
| `need_query` (G_need) | need shifts the read query code only; never a stored code, a write, a count or an evidence weight | zero, frozen |
| `innovation_bound` (singular evening, dilute side) | EE1's ς, override semantics, on evidence | the harness's ℓ draw; at ℓ = ∞ off or learned |
| `keep_singular` (keep side) with `keep_stat` | §8.3 | {unset; (4, 10); (4, 100); (6, 100)} × `keep_stat` ∈ {z, birth}, never with a dilute level |
| `cause_birth` (erasing or overlaying) | §8.4 | **not drawn in the main runs**; arm `cause_birth_trained` |
| `certainty_bounds` | r_min: how permanent a cause's content and count can become | {0, 1/h, 1/10 min} |
| `absence_clock` (`own.time`) | the Δt the forgetting sees on gap steps (raw, warped, stopped) | raw; the zero gap trains "stopped" |
| `partner_drain` (`mourn.drains`), `partner_maps`, `partner_drain_scope` | §8.5 | not drawn |
| `seek.forecast` / L27 | listed, not used, not wired | — |

### 8.2 K4

- **D172:** everything on.
- **(i) target only:** his covered groups' evidence factor 0 (no target), **and their rows out of O at the write** (the responsibility is a per-moment write weight, so under (i) it may not be computed from his covered targets), and the stored code and new-cause logit computed from the write context c_w (his covered groups masked), because they are weights on what lasts. T11 pins this.
- **(ii) any write:** as (i), and the code is a regressor in the write (it is written into the context rows), so it must come from c_w in any case. A birth is not a separate act here: it is a write into an empty cause, so **(ii-a) and (ii-b) coincide** in EF4, said so.
- **(iii) the original K4:** a shadow of the write path (codes, responsibilities, evidence) run with his covered groups removed from every input; about ×2 on the write half.
- **The word clause (CCEE3's corrected ruling):** EF4 credits no act of hers, so both recorded readings (w-L, w-V) are **met with his words written at full weight** (`k4_write[words] = 1`), his words entering as recorded futures. `k4_write[words] = 0`, `k4_words_input = off` and `w_other_words = 0` are **broader settings, outside the record's readings, labelled as broader.**
- Strict readings are compared within the family only (EF4 against EE1-C/slot, both carrying the rows).

### 8.3 The singular evening and the keep-criterion

- **Dilute side:** EE1's ς on evidence, unchanged: Huber at ℓ (and the harness's clip), or the learned Student-t weight; "off" replaces every learned weight. The responsibility itself is not capped: a diluted moment may still open a new cause, but one that holds capped evidence, so it is rarely chosen and fades. Said, not decided.
- **What EF4 does without any setting:** a moment that misfits every held cause is filed apart. So by default a singular moment neither overwrites an old cause nor is diluted into it; it opens its own, which then lasts as long as its evidence and the rates allow. This is a lean toward "overlay" in the absence of a setting, and it sits at the `cause_birth` row (§8.4), where the operator can move it.
- **Keep side:** at (κ, n), a moment whose keep statistic exceeds κ counts as n ordinary ones (ς = n) in its evidence and its context count, so its cause is both certain and heavily counted and returns readily. **The keep-criterion (what makes a moment "singular" here), both offered, neither chosen:**
  - `keep_stat = z`: the moment's normalised surprise ε̃ against her own responsibility-weighted forecast (CCEE3's common statistic, comparable across entrants);
  - `keep_stat = birth`: the moment's birth mass b, "it opened a new cause", the design's own statistic (κ on b ∈ [0, 1], at levels 0.5 and 0.9 in place of 4 and 6).
- Every level is scored side by side (harness rule 3). Nothing here picks a winning setting at one level.

### 8.4 The erasing-or-overlaying row (owed; named, not chosen)

| Side | What it is in EF4 |
|---|---|
| **Erase** | a later contradiction is filed into the held cause and revises it in place at its certainty-weighted gain. The old content survives only as the evidence-weighted share it keeps in the mean |
| **Overlay** | the contradiction opens (or joins) another cause; the old cause keeps its content and certainty, both stay readable, and the read chooses between them by context and count |
| **Where old content survives** | in its own cause until its evidence decays toward Λ₀ (`certainty_bounds`, `absence_clock`), or until a birth recycles its column when the pool is full |
| **The lever** | **`cause_birth`** ∈ {learned (α from the head); erase (α = α_floor: almost no births, so contradictions revise held causes; Gershman, Blei and Niv's α = 0); overlay at A (α fixed at A lived seconds, e.g. A = K, so that every empty cause weighs like one lived second)}. The operator's value replaces the learned α; it never multiplies it |
| **Training** | not drawn in the main runs. As with `partner_drain` (EE6 §2.7), the loss always prefers the learned α, so a drawn override given as an input would train the weights to compensate for it (for example by sharpening the codes so that the likelihood alone separates causes) and blunt the operator's setting. The override is exact in the operation: α enters only the prior of line (1), and the state after any setting is made of the same kinds of causes. The arm `cause_birth_trained` (drawn {learned, erase, overlay at K} with equal shares, in u) measures compensation at the gate |
| **What "learned" is** | the data's answer on Seamless (which contradictions recur in their own contexts), a lived default, not neutral; no level is named a default |

The record's earlier levers map onto this row: "keep an archive when absorbing" (CCJ3) is the overlay side; CK2's κ_er (record when an in-place write erases more than κ_er) corresponds to the posterior's birth threshold, which here is learned rather than set; CCL2's single distortion weight is α.

### 8.5 The other switches

- **`own.time`:** `absence_clock` sets the Δt the forgetting sees on gap steps. A consequence placed beside it, not decided: after a long absence every count is lighter, so new causes open more easily on return.
- **`mourn.drains`:** `partner_drain` is an extra decay e^{−dΔt_gap} on gap steps of its object, not drawn in training (EE6 §2.7). **Its object:**
  - `partner_maps = per partner`: one pool of causes (Λ, H) per partner over the shared (W₀, Λ₀); the object is that partner's whole pool, which is **his alone**.
  - `partner_maps = one`: the lived part of the other-person rows, with `partner_drain_scope` ∈ {other-person rows; other-person rows and the context rows (counts)}. The first leaves his causes existing but emptied of what he did; the second also lets them be reopened as new. Both are listed; neither is a default. In one pool, his seat also writes her rows and the context rows, so nothing there is his alone; that is said.
- **ϑ_N:** `need_acts_stored` is `lived`'s source argument. EF4 has no generator of her own acts, so ϑ_N has no effect here, as in every EE design.
- **`seek.forecast` / L27:** listed; nothing scores, ranks or chooses an act.

There is no new fixed text for Claude, and no operator switch is decided.

---

## 9. Ablation predictions (Principle 5, written before training)

| Removed or changed | Predicted change |
|---|---|
| EF4 → EE1-C/slot | 2–30-s L_pred on interactions k ≥ 2 worsens, most on the return slice; first interactions about equal |
| no births (α floor) | the return-slice margin over EE1-C/slot shrinks toward zero; the complement changes little; fewer live causes, each with larger spread |
| prior-only filing | causes split less by future; between-cause variance falls; 5–60-s L_pred worsens in contexts whose futures diverge |
| `mix_var = off` | coverage of the read below nominal where H(q) is high; NLL worse there; equal where one cause dominates |
| `resp_map = sparsemax` | sharper causes, fewer partial revisions; calibration worse in ambiguous contexts |
| `score_lik = student` | fewer unconfirmed births; otherwise equal |
| `ctx_share = equal` | counts lag a minute; births slightly more frequent early in a new context |
| `ctx_rows = 0` with `key_prior = head` | = EE1-C/slot (T2) |
| `surprise_feed = on` | persistent contradiction partly answered by faster forgetting instead of births: fewer births, lower return-slice margin |
| `maps = two` | his-seat forecasts in a session's first minutes worsen; fewer shared causes (seat overlap 0) |
| K = 32 | pool exhaustion on long chained streams: return-slice margin falls with stream length |
| `cause_birth = erase` at test (not trained) | the return-slice margin falls toward the no-births arm's |
| `cause_birth = overlay` at test | more causes, each with less evidence; complement L_pred worsens slightly; return slice equal or better |
| `keep_singular` at (4, 100), `keep_stat = birth` at test | a moment that opened a cause makes that cause dominate its context for the rest of the session and across gaps; ordinary later moments in it forecast worse |
| `certainty_bounds` r_min = 0 over months (live) | counts grow without bound and births become rare (the CRP's prior hardens) |

---

## 10. Ingredients (cited to the X-files) and what was left out

| Ingredient | X-file (reports) | Where |
|---|---|---|
| Evidential slot memory: items with mass and per-coordinate precision over a joint key–value vector | **X3 A1** (R77, R78, R80) | causes as columns over context rows and future rows, with Λ and the count ñ |
| Evidence-counted gain (conjugate online-EM step) | **X3 B2** (R77, R78, R85) | line (2) is the M-step; line (1) the E-step |
| Births at zero weight; exchangeable count-only prior | **X3 B13** (R119, R123, R124) | a birth is a write into an empty column at the population prior; the prior depends on counts alone (plus α); the non-differentiable birth and merge moves of the originals are replaced by a soft posterior over a fixed pool |
| A library of versions with a posterior over them | kin to **X2 I6** (R38, R41) and **X3 A6** (R80, R81, R87) | a posterior over K predictors, without a transition matrix |
| K replicas weighted by fit, never averaged | kin to **X1 S6** (R32) | the read keeps between-cause spread; the decoder sees Mq, Λ⁻¹q and M²q separately |
| Predictive sufficiency: states with equal future laws merged | **X3 D3** (R109, R82, R88) | filing by what followed groups moments by their futures, online |
| Values filled in by what followed; event-gated retroactive write | X1 S8 (R22, R25, R27, R31); X2 I9 (R35, R39) | the late write and EE1's schedule |
| Conserved-total write (forgetting by competition) | kin to X2 I12 (R39, R41–R43, R54) | Σ a = 1 conserves evidence; a full pool recycles the weakest cause |
| Memory that carries its own uncertainty | X1 U10 (R23, R24, R27, R30) | Λ, Λ₀, Λ̃ |
| Learned forgetting hazards per slot, log-spaced | X3 B5 (R77, R78, R81) | ρ, and through it the CRP's time kernel |
| Elapsed-time step; presence as missing data | X3 B7, B8 | exact gaps; m and O |
| Bounded-influence weight | X3 B11 (R88, R89) | ς (EE1's) |
| One law for both people; population prior plus per-pair fast part | X3 A8; X2 I5; X3 D4 | one pool in seat order; W₀, Λ₀ as prototypes |
| Need keys a read, never a mean | X3 D6; X2 I23 | G_need in the read query only |
| Multi-horizon likelihood, contrast, bottleneck | X3 D1–D3; X1 T1; X2 I31, I32 | the harness loss |
| Affect as reads of the operation | X3 C4 | §11, evaluation only |

**From outside the X-files (the new field):** the CRP prior over causes and the lesion α = 0 (Gershman, Blei and Niv 2010); the time-sensitive CRP, the EM loop and the error-size account of modifying versus opening (Gershman et al. 2017); the run-length posterior, hazard and conjugate one-line statistics (Adams and MacKay 2007); end-to-end training through a changepoint posterior (MOCA, Harrison et al. 2020); expansion instead of overwriting (CN-DPM, Lee et al. 2020). From the round-EE critics: CCEE1's finding that the slot form's read needs no participation-ratio correction; CCEE2's and CCEE3's slot proposals; CCEE3's keep-criterion and word-clause ruling; EE6's rule on not drawing a row the loss always opposes.

**Left out, deliberately:**
- a particle filter or several hypotheses per stream (Gershman, Blei and Niv used 3,000 particles); one deterministic soft posterior instead, so the operation stays differentiable and fixed-cost;
- one cause per moment across its bins (a fourth assignment, §7.2);
- a transition matrix between causes (X2 I6, X3 A6);
- split and merge moves, hierarchical causes, a growing pool;
- the delta write form (no one-line natural-parameter form) and EE1's size setting (a fourth assignment);
- EE1's participation-ratio read correction (not needed in the slot form) and its surprise feed (an arm);
- an exact episodic store (EE2's).

---

## 11. What of the state could reach Claude (named, nothing decided)

- **q^∘_t**: which of her causes the present belongs to (a distribution over unnamed columns) and its entropy H(q);
- **birth mass b** of the latest moments: "this is new to her";
- **the number of live causes** and births per lived hour;
- **between-cause share of the forecast's variance**: how much her likely causes disagree about what comes next;
- **M_t q^∘_t**: her expected minute for both people in her body's coordinates.

They drive nothing inside the operation. Whether any is offered to the coupling, and how, is the operator's (`send_snippets`, K9, Q36; K4 untouched). Causes are unnamed columns; naming them would be Claude's, through a handle that is not proposed or wired here. **No numbers or words are proposed for Claude's prompt.**

---

## 12. Objections I can see now, each with a repair

1. **The count is a choice of units** (lived seconds of context per second). *Repair:* α is learned in the same units, so only the ratio matters; `ctx_share` and `evidence_clock = learned` are arms.
2. **Line (1) uses the forgetting-decayed state of the same step for every bin's closing,** so two closings in one step do not see each other's filing. *Repair:* EE1's pooled rule makes at most one closing per bin and step under per-stream decimation; within a step the bins touch disjoint future rows and share only the context rows, and the context rows are written by bin 0 alone.
3. **His seat's code and α are filed into the same pool.** Under one pool, a cause may hold both seats' moments. *Repair:* the role bit lets codes separate; seat overlap of causes is logged; `maps = two` is the arm.
4. **"Overlay by default" leans** (§8.3). *Repair:* the `cause_birth` row with both sides and the learned level side by side, none named a default; the no-births arm reported at every level.
5. **The return slice uses the harness embedding e, which some entrants also read.** *Repair:* e is frozen and shared by every entrant, so the slice is the same for all; it is reported as a slice, never as the primary metric.

---

## 13. Joins and special cases

- **EE1-C/slot ⊂ EF4** by flags (T2). **EF1's code base** can host EF4 as a further `second = cause` setting: it imports the layout, schedule, `lived`, ς and the evidence clock unchanged, and adds the context rows and line (1).
- **EF2 (EE5-K, coverage as certainty):** EE5's coverage counts writes per address; EF4's ñ counts lived time per cause and enters as a prior on where to write. A join (coverage-as-certainty values with a CRP prior on addresses) would need EE5's window plus three lines; not proposed.
- **EF5 (volatility):** a cause's count and certainty already make its gain fall with confirmation; how changeable a cause is (EF5's question) would be a fourth assignment here. The no-births arm is the comparison point: there, volatility must be learned in place; in EF4 a change can be a new cause instead.
- **EF6 (TD, bootstrapped futures):** line (2)'s target y could be EF6's bootstrapped target for far bins without changing lines (1) and (3). Not proposed here.
- **EE2:** its store keeps exact moments; EF4 keeps causes. Joining them needs a fourth assignment (the store).
- **BOCPD and MOCA:** approximately the sticky arm (§Nestings); exactly, they would need K run hypotheses with a reset, which this pool does not do.

Nothing was trained or run on data, no operator switch is decided, and no fixed text for Claude is proposed.
