# EJ4: the model of the other, without collapse (deepens EI5)

## Count and length, first

- **Count: three display lines, the same three as EI5.** (1) is the stacked slot state Z, one rule on a stacked state; (2) is her manner β; (3) is the read, a function. Nothing new is stored. Every repair in this file is one of the following:
  - a where-list definition: the tempering head ψ_t; the present-channel mean ⟨ϖ⟩_M; the held-slot set 𝒮^o; the log-rate form of A;
  - an engineering bound: the slot box clip_b, a named primitive like ν ≥ 1;
  - an initialisation: clustering;
  - an optimisation intervention outside the step: the dead-or-starved re-seed;
  - a log.
- **Longer than EI5, by 4.4 %.** Tokens on one footing: CCEH1's script (/tmp/claude-0/CCEH1/len.py, copied unchanged to /tmp/claude-0/EJ4/len.py) run over these lines and EI5's lines as EI5 wrote them (/tmp/claude-0/EI5/eq2.md).

  | Line | EI5 | EJ4 | Change | Where the change comes from |
  |---|---|---|---|---|
  | (1) | 140 | 160 | +20 | ψ_t/F̄_t (tempering, written in the line); ϖ/⟨ϖ⟩_M (normalised precision in the write); clip_b (bounded slot); Z̄ moved from an underbrace into a where-clause (a net cost of 0–2 tokens) |
  | (2) | 70 | 70 | 0 | unchanged |
  | (3) | 174 | 171 | −3 | z^{𝒮^o} (the seat's held-slot set, which carries `order = 2+`) replaces z^s; z^{s′} |
  | **Total** | **384** | **401** | **+4.4 %** | |

  Against EH1-S (273), the ground CCEI1 accepted for EI5, EJ4 is **+47 %** (EI5 was +41 %). Against EH4-C (223) it is +80 %.
- **The join `key = inverse` inside EH1's code base (§12) is EH1's own three lines, one setting.** It has its own display line (3·i) in §12, which is not a fourth line of EJ4. EH1's (1C) and (2C) are unchanged.
  - If the key is written into line (3) as an underbrace, the join's lines are **+137 tokens**: C 354 → 491 (+39 %), S 273 → 410 (+50 %).
  - If the key is ruled a where-list function of the frame, as CCEI1 (J3) and CCEI3 (§5) ruled it ("a per-frame function, count 3"), the join's lines are **identical** to EH1's.
  - The shorter `key_inv = resp` arm (responsibilities only) adds ≈ 97 tokens (C 451, +27 %).
- Files: /tmp/claude-0/EJ4/eq.md (these lines), join.md and join_norm.md (the join's line (3), with its label normalised to EH1's for counting), key.md and key2.md (the key in its two forms). These are private and **not evidence**.

---

## The three equations

Slots s ∈ {∘, •, ⋄} are stacked in Z_t ∈ ℝ^{3×d}:
- z^∘ is her state;
- z^• is his state, read through her generator;
- z^⋄ is his expectation of her, held in his seat.

Y_t = [y^∘_t; y^•_t; y^∘_t] gives each slot its source frame. k = 1…K indexes her paired forward models and inverse (recognition) gains.

$$
\textbf{(1) write through her inverse}\qquad Z_t=\operatorname{clip}_b\Big(\bar Z_t+\sum_{k=1}^{K}\underbrace{\operatorname{softmax}_k\!\Big(\log p_{t,k}-\tfrac{\psi_t}{2\bar F_t}\mathbf 1^{\top}\rho_\ell\big(\varpi_t^{1/2}\odot\varepsilon_{t,k}\big)\Big)}_{q_{t,k}}\,\kappa_t\odot\tilde E_k\Big(\tfrac{\varpi_t}{\langle\varpi_t\rangle_M}\odot\varsigma_{t,k}\odot\varepsilon_{t,k}\Big)\Big),\qquad \varepsilon_{t,k}=M_t\odot\big(Y_t-G_k(\bar Z_t)-\beta_{t-1,k}\big),\quad \bar Z_t=Z^{\infty}_t+A_t^{\Delta t}\odot\big(Z_{t-1}-Z^{\infty}_t\big)
$$

$$
\textbf{(2) her manner}\qquad \beta_{t,k}=(1-r_t)^{\Delta t}\odot\beta_{t-1,k}+\eta_t\,q^{\circ}_{t,k}\,M^{\circ}_t\odot\varsigma^{\circ}_{t,k}\odot\big(y^{\circ}_t-G_k(z^{\circ}_t)-\beta_{t-1,k}\big)
$$

$$
\textbf{(3) read through her generator}\qquad \big(\mu^{o,p}_t(\tau),\sigma^{2\,o,p}_t(\tau)\big)=(\bar g,\bar v)\oplus D_\theta\Big(\mathrm{VIB}\big(\Pi[z^{\mathcal S^o}_t;\hat e^{o}_t;c^{o}_t]\big),\varphi(\tau)\Big),\quad \underbrace{\big(\bar g,\ \bar v+\bar g^{\odot2}\big)=\textstyle\sum_k\operatorname{softmax}_k\!\big(\log p^{s}_{t,k}+\psi(\tau)\log\tfrac{q^{s}_{t,k}}{p^{s}_{t,k}}\big)\big(g_k,\ \sigma^2_k+g_k^{\odot2}\big)}_{g_k=G_k(Z^{\infty}_t+A_t^{\tau}\odot(z^{s}_t-Z^{\infty}_t))+\beta_{t,k}}
$$

### Where-list (EI5's items hold unless amended; B streams, d = 32, K = 16, F = 65)

1. **Channels and validity (input validity, CCEI2 K3).**
   - y^p_t ∈ ℝ^65 holds person p's live channels: `face_bs` (52), `head_deg` (3), the 9 `VOICE_COLS`, and `stt_word_emits` (1).
   - **Every input is cleaned before anything touches it**, by the harness's single cleaning function (CCEI2 K3; EJ6's harness rule):
     - z-scoring statistics are computed over valid entries only;
     - every invalid entry is set to 0 and carries a validity bit;
     - invalid means: `f0_st` NaN when unvoiced; the whole `voice` block NaN where the voice stream is missing; face and head where `face_present` = 0 (the loader writes zeros there).
   - Nothing in EJ4 is a filter or a convolution, but the context MLP, the generator, the trackers and the K-means initialisation all read cleaned values only.
2. **Masks.** M_t ∈ [0,1]^{3×65} = validity × presence × the operator factors, exactly as in EI5:
   - `face_present` (a share in [0, 1]) on the face and head groups;
   - per-channel validity on voice, so f0 alone is masked in unvoiced frames;
   - words 1;
   - `self_write` on ∘; `k4_write[g]` on •; and the (iii) forms.
   - Because ε = M ⊙ (·) is computed on cleaned Y, no NaN can reach ε, even where M = 0. A NaN times zero would be NaN, which is why the cleaning comes first.
3. **Present-channel count and mean.**
   - F̄_t = max(1, 𝟏ᵀM_t) per slot.
   - ⟨ϖ_t⟩_M = 𝟏ᵀ(M_t ⊙ ϖ_t) / 𝟏ᵀM_t per slot, or the unmasked channel mean when 𝟏ᵀM_t = 0 (then ε = 0 and nothing is written).
   - ϖ = ϖ_min + softplus(·) > 0, so the ratio is always finite.
4. **The tempering head ψ_t ∈ [1, ψ̄_s]**, per slot, a projection of the write context:
   - log ψ_t = σ(a_ψᵀc + b_ψ) · log ψ̄_s.
   - ψ̄_s is a **ceiling on a training schedule**: it rises geometrically from 1 at step 0 to F = 65 at the end of the curriculum (15 % of steps) and stays there.
   - b_ψ is initialised so that ψ ≈ 1.
   - **At ψ = 1 the likelihood is the mean over present channels** (CCEI2 S1's 1/F tempering). **At ψ = F̄ it is MOSAIC's sum** (EI5 as written; CCEI1 m1's ψ_q = 1 on the sum).
   - The head learns where to sit between the two. It is a per-moment weight read from the context of frames ≤ t − 1 (G1).
5. **Her forward models** G_k: a stated MLP 32 → 128 → 65 (tanh), with output variances σ²_k. **Her inverses Ẽ_k ∈ ℝ^{d×65}, named recognition gains** (CCEI1 m3), are spectrally normalised (‖Ẽ_k‖₂ ≤ 1) and paired with G_k by the pairing likelihood (§7).
   - What the pairing identifies: κ ⊙ Ẽ_k diag(ϖ̃) acts as a **weighted left-inverse gain** of G_k's Jacobian (Ẽ ϖ̃ J ≈ κ⁻¹I on the latent), up to permutation and per-coordinate scale (CCEI1 m2).
6. **The slot box** clip_b with b = 4: an elementwise clip, an engineering bound. Z^∞ = 3·tanh(·) lies inside it, and Z̄ is a convex combination of Z_{t−1} and Z^∞, so only the correction can reach the box (§3).
7. **Log-rate dynamics.**
   - A_t = e^{−0.1 s · λ_t} per 100 ms, with λ_t = r_min + exp(θ_t), θ_t a head and r_min the permanence floor's rate.
   - A^{Δt} is computed as exp(−Δt λ_t). It never overflows, and its gradient with respect to θ is bounded by 1/e at every gap length (§3.4).
   - (1 − r)^{Δt} in (2) is computed the same way: exp(−Δt λ_β), λ_β = r_min + exp(θ_β).
8. **Held slots per seat, 𝒮^o, by `order`:**

   | `order` | her seat holds | his seat holds | his seat reads her futures from | Relation to order 1 |
   |---|---|---|---|---|
   | **1** | (∘, •) | (•, ∘) | ∘ | — |
   | **2+** (main run) | (∘, •) | (•, ∘) **and ⋄** | ∘ | **contains order 1 exactly** at W_⋄ = 0 and Π_⋄ = 0 (§4) |
   | 2 (EI5 as written) | (∘, •) | (•, ⋄) | ⋄ | non-nested (CCEI1 S1) |

   - At 2+, ⋄ enters his seat only through **its own block**: c^• = MLP(LN(x^•)) + W_⋄ LN_⋄(x^⋄) (its own LayerNorm and input matrix, added to the first hidden pre-activation, gated by the seat bit), and Π[z^{𝒮^o}] = Π_main[z^A; z^B] + Π_⋄ z^⋄.
   - W_⋄ and Π_⋄ are initialised at 0, so the 2+ run starts exactly at order 1.
9. **`ctx_other`** (§5). It sets whether x^o contains his raw frame block y^•_{t−1} (`raw`, EI5 as written) or sees him only through z^•, ê^•, q̂^• and his validity bits (`inverse`). It has **no default**: the config raises if it is unset.
10. **Contexts, heads, singular-evening levels (ς, ρ_ℓ), D_θ, VIB, Π, ⊕:** as in EI5 §1–§6. x^o adds two f0-validity bits (one per person): 287 inputs at `raw`, 222 at `inverse` (u from v8's 40 slots).
11. **State per stream:** Z ∈ ℝ^{3×32}, β ∈ ℝ^{16×65}, y_{t−1} ∈ ℝ^{2×65} (cleaned) with its validity, and the trackers. That is 1,266 floats plus the trackers, the same as EI5.

---

## In words

- She has K of her own body's modes. Each is a forward model (inner state → the frame it would show) and a recognition gain (shown frame → inner state). Every frame of each person is read through them: the modes that predict the frame take responsibility, and their recognition gains move the reading by what was not predicted. When the frame is his, the result is where she would have to be to show it.
- **What changes in EJ4:**
  - **Responsibilities start soft and may sharpen only as far as the data pay for.** Each mode is judged by its average error per present channel, not by the sum over 65 channels, and a learned temperature decides how far toward the sum it moves.
  - **The modes start where her frames cluster.**
  - **A mode that falls out of use during training is replaced by a copy of the busiest one**, which leaves what she computes unchanged except for the dead mode's share.
  - **The step a frame can cause is set by κ alone**: the precision only sets how channels weigh against each other. The slots live in a box, and how close the step is to an expansion is logged.
- **His expectation of her (⋄) is now added beside her actual state in his seat, not instead of it.** So the data can say what it adds beyond her state, with order 1 contained exactly.
- **What Principle 3 holds here is stated as the file supports it.**
  - His frames are read by inverting her generator into his slot under every setting.
  - In EI5 as written, they also enter every context raw.
  - A second arm removes that route, so that his features reach her state only through the inverse.
- Nothing names a mode, a slot's meaning, a situation, a behaviour or a feeling.

---

## 1. Objection table: every EI critic's objection against EI5, with its repair and where it sits

| Source | Objection | Repair | Where |
|---|---|---|---|
| **CCEI1 EI5-S1** | Order 1 is a flag, not a nesting: order 2 adds ⋄ and removes z^∘ from his seat, so a null or a gain cannot be attributed to ⋄ | `order = 2+`: his seat holds (•, ∘, ⋄), with ⋄ through its own LN and input block, both zero-initialised. 2+ ⊇ 1 exactly at W_⋄ = Π_⋄ = 0. Order 1 runs as the 2+ path with those blocks held at 0. 2+ vs 1 is what ⋄ adds; 2 vs 2+ is the price of the restriction. Rule A's null gives order 1, labelled "nested" | where-list 8; §4; tests `order.nest_2plus`, `order.dia_invariance` |
| **CCEI1 EI5-m1** | Responsibilities over 65 channels are near one-hot, so unselected modules starve | ψ_t ∈ [1, ψ̄_s] on the per-channel mean, a learned head; MOSAIC is reached at ψ = F̄; no balancing loss | line (1); where-list 4; §2.1 |
| **CCEI1 EI5-m2** | The pairing identifies a left-inverse gain, not a right-inverse; the initialisation Ẽ = pinv(J) breaks ‖Ẽ‖₂ ≤ 1 | Wording: "weighted left-inverse gain". Init Ẽ_k = pinv(J_k)/max(1, ‖pinv(J_k)‖₂), with κ ⊙ ϖ̃ carrying the scale. Test `inv.init_bound`. Private check: worst ‖Ẽ_init‖₂ = 1.000 over 200 random J (/tmp/claude-0/EJ4/checks.py, not evidence) | where-list 5; §2.2 |
| **CCEI1 EI5-m3** | MOSAIC's inverse is a controller; Ẽ is a recognition gain | Ẽ is renamed a "recognition gain (inverse of her generator)". Nearest formal kin: a switching observation model with amortised gains (Ghahramani–Hinton without a carried regime). MOSAIC's social reading is the responsibility q | where-list 5; §13 |
| CCEI1 (strongest form) | "A deep Kalman / EKF filter" overstates `inverse = bayes` with `gen = linear` | Renamed "a fixed-prior-covariance measurement update with learned transition" | §11.2 |
| CCEI1 J3 | `key = inverse` needs a bridge from K = 16 to EH1's 128 slots | key = sparsemax((W_q[q̃; ẑ] + χ W_c c)/T), with W_q: 96 → 128. K = 128 modules are refused (generator ×8) | §12 |
| **CCEI2 EI5-S1** | The responsibility softmax will collapse | (a) the 1/F tempering with a learned temperature; (b) K-means initialisation; (c) a dead-or-starved trigger with a function-preserving split; (d) effective module count ≥ 2 is an alive condition at the gate | §2 |
| **CCEI2 EI5-S2** | The write has no bound: ϖ is unbounded, Z is unbounded, and the local gain can pass 1 | ϖ/⟨ϖ⟩_M in the write (κ alone sets the step); clip_b with b = 4; a per-slot contraction log (power iteration on ∂z^s_t/∂z̄^s_t); "no slot at the box for more than 1 % of slot-steps" is an alive condition | line (1); §3 |
| CCEI2 EI5-minor 1 | D_θ may carry the forecast | The generator path's NLL share is a gate-reported number before any full run; `read_mix = gen` stays a Rule A arm with that share printed beside it | §10.3 |
| CCEI2 EI5-minor 2 | The read is the dominant cost | In training, the generator read is evaluated only at the harness's drawn τ; the 7 bins are evaluated live only | §8.2 |
| CCEI2 EI5-minor 3 | ⋄ receives direct signal only through λ_• | λ_• = 1 is stated (both seats' reads weighted equally; [P-EJ6] to confirm). At 2+, ⋄'s gradient comes through c^• and Π_⋄; its norm is logged; a zero-gradient ⋄ makes Rule A's null take order 1 | §4.3; §10.3 |
| CCEI2 EI5-minor 4; K4 | Persistence beyond a minute is learned only from gaps inside a chunk | Stated per object (§6.2); the gap-chunk gradient share is logged for A's slow dimensions, λ_β and W_⋄; the L = 1,200 run is decisive for any claim older than a minute | §6.2 |
| CCEI2 K1 | Budgets were in data-centre-class hours | Both columns, at ×1.3–2.0 (CCEI2's estimate), with κ_type measured in phase 0 | §8.4; §12.6 |
| CCEI2 K3 | NaN f0 and missing voice | Cleaned before anything; validity bits; tests `data.nan_free`, `ej4.validity_invariance`, `ej4.finite_grad` | where-list 1–2; §6.1 |
| CCEI2 K6 | The doors are more than v8's R9 placeholder | Doors D1–D9, each with a named test, for the harness's registry | §14.4 |
| **CCEI3 EI5-1 (serious)** | The Principle 3 claim is stronger than the file: his raw frames reach every context and D_θ | The wording is corrected. Arm `ctx_other = inverse` (the contexts see him only through z^•, ê^•, q̂^• and validity), with no default. Both arms are trained and reported with route shares (inverse route vs context route) | §5 |
| CCEI3 EI5-2 | W5/W6 are closed by Principle 3's definition, not by K4 | Labelled so in the W table | §14.1 |
| CCEI3 EI5-3 | Pull off is partial (β only) | z: "pull off: not implemented" with the plain label; β: drawable | §14.3 |
| CCEI3 EI5-4 | "The separable effect would be a cut on one input (z^⋄)" is unverified against the record | Checked against the record's summary notes (rounds CG–CJ in report.md): the claim does not hold as stated and is withdrawn (§14.4) | §14.4 |
| CCEI3 (joins) | `key = inverse` should test Principle 3's strong form at EH1's price | χ = 0 with `ctx_other = inverse` in EH1's x is that form, written and counted | §12 |

---

## 2. Without collapse (CCEI2 S1; CCEI1 m1, m2)

### 2.1 Tempered responsibilities

- q_{t,k} ∝ p_{t,k} · exp(−(ψ_t/2F̄_t) Σ_c ρ_ℓ(·)). This is a **power (tempered) posterior** over her modules: the likelihood raised to ψ_t/F̄_t.
  - At ψ = F̄ it is MOSAIC's posterior responsibility.
  - At ψ = 1 the softmax compares **mean** per-channel fit, so module differences are O(1) nats, not tens.
- **The temperature is learned** (a head on the write context), under a ceiling that rises over the curriculum. Early in training every module gets gradient; later the head may sharpen q as far as the forecast likelihood pays for.
- **No term is added to the objective.** The temperature is a parameter of a stated softmax.
- **The same q is used in all three places:** the write (1), the manner (2) (so β also spreads its update over modules while q is soft) and the read's horizon interpolation (3).
- **Masked channels do not change the scale:** F̄ counts present channels only, so a frame with only the voice present is not judged on a different temperature from a full one.

### 2.2 Clustering initialisation

These are initialisations, not laws. All run once, before step 0, on cleaned frames.
- **Centroids:** K-means with K = 16 on 10⁵ present frames of the self seat drawn from the training split, with a presence-weighted distance (each channel's squared difference times its validity, over the sum of validity).
- **Generator start:** G_k's output bias is the centroid μ_k; its output weights are the shared random draw scaled by 0.1, plus independent noise per module, so G_k(z) ≈ μ_k + a small learned map at the start.
- **Output variances:** σ²_k is the within-cluster variance per channel, floored at 0.05.
- **Prior head:** the bias of log p is log(cluster share).
- **Recognition gains:** Ẽ_k = pinv(J_k(0))/max(1, ‖pinv(J_k(0))‖₂), so ‖Ẽ_k‖₂ ≤ 1 holds at initialisation (CCEI1 m2).
- **Precedent:** codebook learning initialises codes by K-means and replaces rarely used codes, as SoundStream is described as doing in secondary sources (the vector-quantize-pytorch documentation; the SoundStream paper itself, arXiv 2107.03312, not read here). Mixture EM is customarily initialised the same way (from memory).

### 2.3 The dead-or-starved trigger (EH2's pattern: a split, logged)

- **Statistics** (no gradient, over the last 1,000 steps, on slot ∘, whose frames alone train G and Ẽ):
  - usage u_k = mean of q^∘_{t,k} over present frames;
  - learning share g_k = ‖∇_{G_k,Ẽ_k} L‖ / Σ_j ‖∇_{G_j,Ẽ_j} L‖.
- **Dead:** u_k < 1/(10K). **Starved:** u_k ≥ 1/(10K) but g_k < 1/(10K). A starved module holds mass yet never wins enough to learn.
- **Re-seed by splitting the busiest module k\*:**
  - G_k ← G_{k\*} + noise (std 0.01 × each tensor's std); Ẽ_k ← Ẽ_{k\*}; σ²_k ← σ²_{k\*};
  - the prior-head biases b_k, b_{k\*} ← b_{k\*} − log 2;
  - each carried stream's β_{·,k} ← β_{·,k\*};
  - module k's AdamW moments are zeroed.
- **Identity (function-preserving split).** At zero noise, splitting k\* into two identical halves with half its prior each leaves every mixture in (1)–(3) unchanged. The only change in output is removing the dead module's own mass, at most its usage, below 1/(10K) on average.
  - Private check (checks.py; **not evidence**): after the split, the mixture equals the pre-split mixture without the dead module to 2·10⁻¹⁶.
  - Test `reseed.invariant`: outputs within 1/(10K)·max‖g‖ at zero noise, and equal to the renormalised mixture bit for bit.
- **Limits:**
  - at most one re-seed per 1,000 steps;
  - none after 80 % of training (before the K4 phase, so the final model and its compliance tests see a fixed K);
  - **never live:** K is fixed after training, and no module is born or re-seeded while she lives (so the re-seed is not `cause_birth` and not an overlay; §14.5);
  - every re-seed is logged with its step, the statistic that fired and k\*.

### 2.4 The module count as an alive condition (gate)

- **Marginal effective count** N_eff = exp(H(ū)) on slot ∘ at the gate's end: **≥ 2 (alive condition)**. N_eff on slots • and ⋄ and the per-frame sharpness E_t[exp(H(q_t))] are logged.
- **Stability:** at most 2 re-seeds in the gate's last quarter (alive condition).
- **If either fails after the repairs**, K = 16 is not run as a full run. K = 1 runs in its place, labelled "collapse not prevented by the optimisation repairs". It is not labelled "the data prefer one module".

---

## 3. A bounded write (CCEI2 S2)

### 3.1 Normalised precision

- In the write, ϖ̃ = ϖ/⟨ϖ⟩_M has mean 1 over present channels (checks.py, d). **ϖ sets how channels weigh against each other, and κ ∈ (0,1)^d alone sets the step size.**
- In the responsibility, ϖ stays unnormalised: there it is a likelihood precision, and ψ handles the scale.
- **The read is untouched:** its variance comes from σ²_k and D_θ.

### 3.2 The slot box

- **Bounded by construction.** |Z_t| ≤ b = 4 elementwise. Because |Z^∞| ≤ 3 and A ∈ (0,1), |Z̄_t| ≤ 4 whenever |Z_{t−1}| ≤ 4, so the state is bounded for every input, level and gap.
- **Why a clip and not a scaled tanh:** inside the box the clip is the identity, so every nesting of §11.2 (Kalman, MOSAIC, GRU form) holds **exactly** while the box is not reached. A scaled tanh would bend them everywhere.
  - Cost: zero gradient on a clipped coordinate. Hence the alive condition: **no slot at the box on more than 1 % of slot-steps** at the gate.
  - If it fails, `z_bound = tanh` (4·tanh(·/4)) replaces the clip for the full runs, labelled. That is an engineering fallback, not a Rule A arm.
- **The singular evening.** The box applies identically at every level, off included, so it is not a level of the switch.
  - At "off", a moment's influence on a slot is unbounded until the box, and beyond it is capped. EI5's generator already saturated through its tanh hidden layer, so the forecast was bounded there too, but persistence was not.
  - **Logged per level:** the share of writes that reach the box in one step (the box's bite).
  - If at "off" the bite exceeds 0.1 % of writes, b is raised to 8 for the full runs (engineering, labelled), so that "off" stays bound-free in practice.
  - The G5 column says this (§14.2).

### 3.3 The contraction log

- Holding q fixed, the local map Z̄ ↦ Z is I − diag(κ) Σ_k q_k Ẽ_k D_k J_k(Z̄), with D_k = diag(ϖ̃ ⊙ ς_k ⊙ M).
- **Contraction is not guaranteed.** ϖ̃'s largest entry can reach F̄ if one channel takes all the precision. Boundedness comes from the box, and contraction is measured.
- **Log:** every 100 steps, on an 8-stream logging sub-batch, a 5-step power iteration of ∂z^s_t/∂z̄^s_t per slot (jvp; **per-slot diagonal blocks only**, never a cross-slot block; §14.4 D8 guard). The log records the share of samples with estimated spectral radius > 1, per slot and level, and ‖Z_t − Z̄_t‖ per step.
- Not an alive condition (CCEI2 asked for a log). It is printed beside the box share at the gate.
- **Left out:** X3 B12's implicit (proximal) step would contract by construction for quadratic error. Here G is nonlinear, so it is no longer closed form and would need a solve per step.

### 3.4 The gap step (numerical)

- A^{Δt} = exp(−Δt(r_min + e^θ)) lies in [0, 1] in fp32 at every Δt up to a day: no overflow, and underflow to 0 is the correct limit.
- Its derivative with respect to θ is −Δt e^θ exp(−Δt(r_min + e^θ)), **bounded in magnitude by 1/e for every Δt and r_min ≥ 0** (checks.py, b; maximum 0.3679 at Δt = 1 day; not evidence).
- So a day-long gap cannot produce an exploding gradient on the rate heads. The same holds for β's λ_β. EH1's two-rate overflow (CCEI1 S2) has no analogue here.

---

## 4. `order = 2+`, containing order 1 exactly (CCEI1 S1)

### 4.1 The nesting

- **At 2+, his seat's context and read take ⋄ through a separate block:**
  - c^• = GELU(W₁ LN(x^•) + 𝟙[seat = him] W_⋄ LN_⋄(x^⋄) + b₁) …, where x^⋄ = (z^⋄, ê^⋄, q̂^⋄) (52 inputs);
  - Π adds Π_⋄ z^⋄ in his seat.
- **With W_⋄ = 0 and Π_⋄ = 0, every output of 2+ equals order 1's:**
  - LN_⋄ normalises only ⋄'s block, so the main LayerNorm's statistics never see z^⋄;
  - ⋄ is read by nothing else: his seat reads her futures from ∘ at both orders, and her seat never holds ⋄.
- **Order 1 is run as the 2+ path with W_⋄ and Π_⋄ frozen at 0.** The nesting is then exact by construction, not by kernel luck.
  - `order.nest_2plus`: bit-for-bit equality with W_⋄ = Π_⋄ = 0 under deterministic algorithms.
  - `order.dia_invariance`: finite differences of every output with respect to z^⋄ are exactly 0 at order 1.
- **The 2+ run starts at order 1** (zero initialisation), so any departure is paid for by the likelihood.

### 4.2 What each comparison means

| Comparison | What it measures |
|---|---|
| 2+ against 1 (nested) | what a model of her held in his seat adds to his seat's forecasts **beyond her actual state** |
| 2 against 2+ (non-nested) | the price of removing her actual state from his seat and reading her through ⋄ |
| ‖z^⋄ − z^∘‖, W_⋄'s norm, ⋄'s gradient norm | whether ⋄ departs from her state and is used |

- Rule A chooses between 1 and 2+; a null at every level gives **order 1, labelled "nested null"**.
- Order 2 is reported, never adopted by Rule A. Its interest is the comparison, and its non-nesting would make a choice by loss uninterpretable.
- The claim stays modest (EI5 §14, objection 2): ⋄ is the model of her, in his seat, that best predicts his responses; it is not his actual expectation.

### 4.3 Where ⋄ gets its signal

- At 2+, ⋄'s write is her frame read with his seat's gains (c^•, role other). Its only paths to the loss are c^• (his dynamics, his write gains, and so his forecast and her forecast from his seat) and Π_⋄ (D_θ in his seat).
- With both seats' reads in L_pred at weight 1 (λ_• = 1), his seat's forecasts are trained as hers are. ⋄'s gradient norm is logged (CCEI2 minor 3).

---

## 5. Principle 3, worded as the file supports it, and `ctx_other` (CCEI3, serious)

**Principle 3 (brief.md, decided)** has two clauses:
- (a) perceived features drive her own motor and affect pathways (mimicry may emerge);
- (b) she infers another's state by inverting her own generative mapping.

### 5.1 The corrected wording

- **At every arm, clause (b) is met in the write:** slot •'s correction is the recognition-gain step of her own generator, applied to his frame, with G, Ẽ and β learned from her frames only (`inverse_grad = self`).
- **At `ctx_other = raw` (EI5 as written), his raw features also enter every context.**
  - They set his slot's and her slot's gains, prior responsibilities, targets Z^∞, rates and manner rates, and D_θ's input.
  - That route is consistent with clause (a): perceived features driving her pathways.
  - It means z^• is **inverse-corrected, not inverse-only**, and EI5's sentence "his frames enter her state only through the inverse of her own generator" was **false for that arm**. It is withdrawn.
- **At `ctx_other = inverse`**, his features reach any state or read only through:
  - W1, the inverse write;
  - W2, the responsibility index, which reads his frame through her forward models;
  - his validity bits: whether his face and voice are present, never their values.

  So: "his frames enter her state only through her own generator's inverse and its responsibilities; his presence enters as validity". Test `p3.ctx_inverse`: finite differences of every context with respect to y^• are exactly 0.

### 5.2 The arm

- `ctx_other ∈ {raw, inverse}`. **Neither is a default:** the configuration raises if it is unset.
  - It is not an operator switch and not a new operator question. Principle 3 is decided, and the arm only measures how strictly the file realises clause (b).
  - It is **never chosen by loss or by Rule A.** A choice by loss would decide a reading of a decided principle by forecast accuracy.
- **Both arms are trained to full runs and reported together with the route shares.** On evaluation streams, his channels are set absent (M^• = 0, validity 0) in one route at a time:
  - (i) the inverse route only;
  - (ii) the context route only;
  - (iii) both.

  The rise in NLL on her rows and on his rows gives s_inv = Δ(i)/Δ(iii), s_ctx = Δ(ii)/Δ(iii) and the interaction remainder. At `inverse`, s_ctx = 0 by construction.
  - These are removal passes of his channels on recorded data, evaluation only, listed in the run registry (§14.4 D9). They are not her channels, so the harness's R6 is untouched.
- **Under `inverse`, his word rate and his voice activity are also out of x.** The harness's turn one-hots κ_t are not read by EJ4's line (3). In the join (§12) they are, and they are zeroed under `inverse` (labelled cost).

---

## 6. Input validity, and what is learned across gaps

### 6.1 Validity (CCEI2 K3)

- Cleaning happens at the data boundary, before the step (where-list 1).
- **`ej4.validity_invariance`:** on a synthetic stream with NaN f0 in unvoiced frames, a missing voice block and absent faces, every output and every gradient is identical when the invalid entries are replaced, before cleaning, by NaN, 0 or arbitrary finite values.
- **`ej4.finite_grad`:** no NaN or infinity in any gradient over a 600-step chunk of that stream.
- The K-means initialisation uses the same validity weights.

### 6.2 Across gaps (CCEI2 K4)

- **A gap is one step:**
  - Z̄ by exp(−Δt λ), toward Z^∞ set by the context before the gap;
  - β by exp(−Δt λ_β) toward 0 (the prior pull);
  - the first step after the gap reads log(Δt + 0.01 s) and the gap bit in x.
- **What can be learned across a gap:**
  - how much of each slot dimension and of her manner survives a gap of a given length (λ per dimension, from the pre-gap context);
  - how the first post-gap step's gains, prior responsibilities and targets depend on the gap's length.
- **How:** only from gaps inside a 60-s training chunk (≈ 1 chunk in 4 holds a gap step; CCEI2 K4). Only writes made earlier in the same chunk (≤ 60 s, ≈ 30 s on average) are credited for what survives.
- **So the slow end of λ and λ_β is "initialisation (log-spaced, 0.3 s to 1 h) + floor + ≤ 60–120 s of pre-gap credit".** Any claim about content older than a minute rests on the L = 1,200 run.
- **Logged:** the share of each slow head's gradient (A's slowest 8 dimensions, λ_β, W_⋄) that comes from chunks containing a gap step.
- **Re-seeding never happens live**, so nothing structural changes across a live gap.

---

## 7. Training data and objective

- **Data:** the Seamless Interaction train split through `training/data/loader.py`'s windows, as the harness serves them (EI5 §2):
  - paired 100-ms frames of both people;
  - the 65 live channels, cleaned, with validity;
  - lives of 4–40 interactions per person;
  - the gap law (0 with p = 0.1, else log-uniform 10 s – 1 day, one step);
  - chunks L = 600, B = 64, state carried detached and reset only at a life's birth;
  - validation and test on the harness's split, `eval_disjoint` for the final evaluation.

  Each recorded person is "her" in their own lives and "him" in their partners'. **Offline `speech`, `word_onsets` and text are targets only. No input reads the loader's pair-level turn labels.** No data was opened for this file.
- **Objective:** L = the harness's L_total (both people's futures at τ ∈ (0, 60] s from each seat's read (3), both seats at weight 1; β_VIB·KL; the harness's terms, with K4 shares (0.4, 0.2, 0.4) and the word clause at factor 1) + α_s · L_pair.
  - L_pair = −Σ_t log 𝒩(y^∘_t; Σ_k q^∘_{t,k}(G_k(z^∘_t) + β_{t−1,k}), σ²) on her own present frames.
  - L_pair is the same likelihood at τ = 0 under the posterior, and it is what makes Ẽ a recognition gain of G.
- **`inverse_grad = self`:** G, σ², Ẽ and β receive gradient only from targets that are her own frames. Wherever his frame is the target, they are called with detached parameters.
- **No term rewards his expressions.** Every term is a log-likelihood of recorded features. None prefers any value of his face, voice, words or engagement.
  - Tempering, re-seeding, the box and the normalisation are not loss terms.
  - The route-share passes are evaluation only.
- **Why this makes her state carry what the Principles ask:**
  - The only path from a frame long ago to a forecast now is (Z, β), so the loss over 0.1–60 s after gaps up to a day pays only for slots and a manner that keep what predicts these two people.
  - His state is held in her generator's coordinates (Principle 3 clause (b); clause (a) at `raw`).
  - One law runs in both seats, so mirroring may emerge through Z^∞ of ∘ reading z^• and is never prevented.
  - Every behaviour is what this trained operation comes to do. No behavioural law is written.

---

## 8. Shapes, parameters, cost, memory, budget

### 8.1 Parameters (d = 32, K = 16, generator hidden 128)

| Block | Shape | Parameters |
|---|---|---|
| Context LN + MLP | 287 → 576 → 512 (`raw`); 222 → 576 → 512 (`inverse`) | ≈ 462 k / ≈ 424 k |
| ⋄ block (2+) | LN_⋄ (52) + W_⋄ 52 → 576; Π_⋄ 32 → Π width | ≈ 30 k + ≈ 8 k |
| Write heads | [512 + 2] → κ (32), ϖ (65), log p (16), **ψ (1)** per slot | ≈ 59 k |
| Transition heads | θ (32), Z^∞ (32) | ≈ 33 k |
| Manner heads | η (4), θ_β (4) | ≈ 4 k |
| G_k, σ²_k, Ẽ_k | 16 × (32 → 128 → 65); 16 × 65; 16 × 32 × 65 | ≈ 202 k + 1 k + 33 k |
| **Total** (harness VIB, Π, D_θ not counted, as in EH1 and EI5) | | **≈ 0.83 M** (`inverse`: ≈ 0.80 M); equal-parameter arm ≈ 1.06 M (context width 768, K = 24) |

### 8.2 Cost per frame (multiply-adds)

- Live: **≈ 5.3 M**, as in EI5, plus the ⋄ block (≈ 0.03 M), about 0.11 GFLOP/s at 10 Hz.
- Training: ≈ 8.1 M per stream-step at 7 τ draws for both seats. The generator read scales with the harness's number of τ draws (CCEI2 minor 2).
- The contraction probe adds < 1 % (8 streams every 100 steps). K-means is one-time, minutes.
- No fp64, no ring, no data-dependent shape.

### 8.3 Memory (my arithmetic, not measured)

- **Peak ≈ 4–8 GB at (64, 600) and ≈ 5–9 GB at (64, 1,200):**
  - boundaries hold only the state (≈ 1.3 k floats per stream);
  - the per-25-step recompute window is ≈ 0.7 GB;
  - per-step reads ≈ 0.6 GB;
  - the ⋄ block and the probe add < 0.1 GB.
- On a 24-GB card (≈ 23 GiB usable, 0.5–1.5 GB taken by display and context) this leaves > 12 GiB. **Neither CCEI2 K2's two-level rule nor its batch-48 fallback is triggered.** `mem.phase0` logs `max_memory_reserved` beside allocated.

### 8.4 GPU-hours: data-centre class and the 24-GB home card (× 1.3–2.0, CCEI2's estimate; κ_type measured in phase 0)

Per epoch: 1.5–3.0 data-centre-class hours (EI5's estimate; the changes add < 2 %).

| Phase | Runs | Data-centre GPU-h | Home card GPU-h |
|---|---|---|---|
| 0 | EI5's tests plus §10.4's; κ_type timing; `mem.phase0` | 0.4–0.7 | 0.5–1.4 |
| Gate (one-epoch subsample, 1 seed; 17 runs) | main (2+, learned ψ, K-means, re-seed); order 1; order 2; K = 1; ψ = mean; ψ = MOSAIC; init random; re-seed off; `ctx_other = inverse`; `inverse = bayes`; `untied`; `inverse_grad = both`; β off; α_s ∈ {0.1, 1}; `gen = linear`; `read_mix = gen` | 4.6–7.7 | 6.0–15.4 |
| Full, 1 epoch, 1 seed (7 runs) | 2+ (`raw`); 2+ (`inverse`); order 1; order 2; `inverse = bayes` (× 1.4); the 1.06-M arm; `inverse_grad = both` (diagnostic) | 11.6–23.1 | 15.1–46.2 |
| K4 phase (inside the full runs) | c_w pass on phase-born strict streams | 0.8–1.6 | 1.0–3.2 |
| Bias run | 2+ with the K4 draw from step 0 | 1.6–3.0 | 2.1–6.0 |
| Seeds | 2+ and order 1, two more each; 2+ (`inverse`), one more | 7.5–15.0 | 9.8–30.0 |
| Long run | 2+ at (64, 1,200) | 1.0–2.0 | 1.3–4.0 |
| Evaluation | every level, keep code, floor and reading; band; carry; route shares | 1.2–2.4 | 1.6–4.8 |
| **Total** | | **≈ 29–56, central ≈ 42** | **≈ 37–111, central ≈ 69** |
| Lean (gate 11 runs; full: 2+ `raw`, 2+ `inverse`, order 1; one more seed each of 2+ and 1) | | ≈ 15–29, central ≈ 22 | ≈ 20–57, central ≈ 36 |

- The harness's GRU and Mamba-2 runs and EH1's runs are shared, not booked here.
- EJ4 is not proposed for the first wave. With CCEI2, it follows in the second wave once its gate shows N_eff ≥ 2 and the box share ≤ 1 %.

---

## 9. Forward pass (28 lines; every setting and flag)

```python
# B streams; slots 0 her, 1 him, 2 his expectation of her; d=32, K=16, F=65 (4 groups); seats 0 her, 1 him
def ej4_step(inp, st, W, cfg):                                       # pure; inp.y cleaned by harness.clean_inputs (NaN-free), inp.val validity
    st = tree_where(inp.reset, W.init_state(), st)                    # reset only at a life's birth
    Z, beta, yp, trk = st                                             # Z [B,3,d]; beta [B,K,F]; yp [B,2,F] cleaned
    eh, qh = W.post_summ(yp, inp.val_prev, Z, beta)                   # [B,3,4], [B,3,K]; recomputed, not carried
    x, xd = W.build_x(yp, inp.val_prev, Z, eh, qh, inp.u, inp.dt, inp.gap, cfg)  # x [B,2,287|222] (ctx_other); xd [B,52] ⋄ block (2+)
    c = W.ctx(x, xd, cfg)                                             # LN+MLP; + seat_him * W_dia @ LN_dia(xd) at 2+ (zero-init; frozen 0 at order 1)
    cw = tree_where(cfg.strict(inp.u), W.ctx(W.cover(x, cfg, inp.u), xd, cfg), c) if cfg.k4_phase else c
    kap, prec, logp, psi = W.write_heads(c, cw, cfg, inp.u)           # [B,3,d],[B,3,F],[B,3,K],[B,3,1]; psi in [1, ceil(step)]
    lam, Zinf = W.trans_heads(c, cw, cfg, inp.u)                      # lam = r_min + exp(theta) per 1 s; Zinf = 3 tanh(.)
    eta, lamb = W.manner_heads(c, cw, cfg, inp.u)                     # [B,F] each (4 groups broadcast); lamb >= r_min
    Zb = Zinf + torch.exp(-inp.dt[:, None, None] * lam) * (Z - Zinf)  # A^dt in [0,1]; no overflow at a one-day gap
    Y = stack([inp.y[:, 0], inp.y[:, 1], inp.y[:, 0]], 1)             # source per slot: her, him, her
    M = W.masks(inp.val, inp.pres, cfg, inp.u)                        # [B,3,F]: validity x presence x self_write | k4 | (iii)
    eps = M[:, :, None] * (Y[:, :, None] - W.gen(Zb) - beta[:, None]) # [B,3,K,F]; Y finite everywhere, so M=0 gives exactly 0
    u_ = prec.sqrt()[:, :, None] * eps                                # standardised residual (likelihood precision)
    sg, kn, en = W.sing(u_, trk.levels(cfg, inp.u), cfg, inp.u)       # ς per level; keep test from trackers at t-1
    lik = W.k4_index(W.rho_l(u_, cfg, inp.u), cfg, inp.u).sum(-1)     # [B,3,K]
    Fb = M.sum(-1).clamp_min(1)                                       # present channels per slot
    q = softmax(logp - 0.5 * psi * lik / Fb[..., None], -1)           # tempered responsibilities (power posterior)
    pn = prec / W.present_mean(prec, M)[..., None]                    # precision normalised by its present-channel mean
    dZ = einsum('bsk,kdf,bskf->bsd', q, W.Einv, pn[:, :, None] * sg * eps)
    Z1 = (Zb + W.gain(kap, kn) * dZ).clamp(-cfg.b, cfg.b)             # line (1); box (tanh fallback by alive rule)
    rp = M[:, 0, None] * (inp.y[:, 0, None] - W.gen(Z1[:, :1])[:, 0] - beta)          # her posterior residual [B,K,F]
    beta1 = torch.exp(-inp.dt[:, None, None] * lamb[:, None]) * beta + W.gain(eta, en)[:, None] * q[:, 0, :, None] * sg[:, 0] * rp   # (2)
    trk = trk.update(W.stats(u_, q, M, Z1, Zb, cfg), inp.u)           # no grad: usage, box share, box bite, step norm, levels
    reads = W.read(Z1, beta1, q, logp, lam, Zinf, c, eh, inp.tau_emb, cfg)   # line (3); held-slot set S^o by cfg.order
    return reads, (Z1, beta1, inp.y, trk)
```

**Outside the step** (`recipe.py`):
- `kmeans_init` once;
- `reseed_check` every 1,000 steps (statistics from `trk` and per-module gradient norms; split; log);
- the ψ ceiling schedule;
- `contraction_probe` every 100 steps on the logging sub-batch (per-slot jvp, under no live path).

Under `inverse_grad = self`, `W.gen` and `W.Einv` are called with detached parameters wherever the target is his frame. Every Python branch is on a run-level flag; per-stream rows go through `tree_where`.

---

## 10. Training, baselines, gate, rules

### 10.1 Recipe

- AdamW; lr ∈ {3·10⁻⁴, 10⁻³} at the gate, cosine to 10 %; clip 1.0.
- bf16 matmuls with an fp32 state.
- B = 64, L = 600, truncated BPTT over a chunk; one epoch.
- The harness's curriculum (single interactions for the first 15 %), during which the ψ ceiling rises.
- Operator rows drawn per stream from v8's `OperatorRows` at its shares; the K4 phase in the last 20 % for streams born in it.
- No re-seed after 80 %.

### 10.2 Baselines it must beat when trained

- The harness's GRU and Mamba-2 at equal parameters.
- EH1-S and EH1-C at equal parameters. **This is the decisive comparison:** the 2–30-s band, paired by stream, with her rows and his rows reported separately.
- Its own K = 1 and `untied`.
- Order 1 (the nesting).

### 10.3 Gate checks (pass/fail before any loss is compared)

- **Alive:**
  - no NaN or infinity;
  - N_eff ≥ 2 on slot ∘;
  - ≤ 2 re-seeds in the gate's last quarter;
  - box share ≤ 1 % of slot-steps;
  - ψ inside [1, ψ̄].
- **Reported:**
  - the contraction log;
  - the box's bite per level (raise b if it exceeds 0.1 % at "off");
  - the pairing NLL;
  - G1 (TI4) at "off" and at ℓ = 2;
  - **the generator path's share of the NLL improvement against D_θ** (CCEI2 minor 1), printed before any full run and beside `read_mix`;
  - ⋄'s gradient norm and W_⋄'s norm;
  - trackers' population-until-warm share.

### 10.4 Tests added to EI5's TI1–TI16 (named for the harness's registry)

| Test | Checks |
|---|---|
| `order.nest_2plus`, `order.dia_invariance` | 2+ at zero ⋄ blocks equals order 1 bit for bit; outputs invariant to z^⋄ at order 1 |
| `reseed.invariant` | the split leaves the mixture equal to the renormalised one without the dead module |
| `inv.init_bound` | ‖Ẽ_k‖₂ ≤ 1 at initialisation and after every step |
| `psi.range`, `psi.mosaic` | ψ ∈ [1, ψ̄]; at ψ ≡ F̄ the responsibilities equal EI5's |
| `prec.present_mean` | ϖ̃ has mean 1 over present channels; finite at 𝟏ᵀM = 0 |
| `box.bound`, `box.identity` | \|Z\| ≤ b; inside the box the step equals EI5's step with ϖ̃ |
| `gap.grad_bound` | \|∂A^{Δt}/∂θ\| ≤ 1/e at Δt ∈ {0.1 s, 1 h, 1 day} in fp32 |
| `p3.ctx_inverse` | at `ctx_other = inverse`, ∂c/∂y^• = 0 exactly |
| `data.nan_free`, `ej4.validity_invariance`, `ej4.finite_grad` | §6.1 |
| `guard.ej4_doors` | D1–D9 (§14.4) |

### 10.5 Rules (fixed before any run)

- **Rule A** (the only arm rule) chooses:
  - α_s ∈ {0.1, 1};
  - `inverse` ∈ {learned, bayes};
  - `order` ∈ {2+, 1} (null → 1, "nested null");
  - K ∈ {16, 1};
  - `psi_q` ∈ {learned, mean};
  - `read_mix` ∈ {sum, gen}.

  Cells are not pooled over floor levels or keep criteria.
- **Reported, never adopted:**
  - order 2;
  - `psi_q = mosaic`;
  - `init = random`;
  - `reseed = off`;
  - `prec_write = raw`;
  - `inverse_grad = both`;
  - `inverse = untied`.
- **Never chosen by loss, no default:** `ctx_other` (§5.2).
- **Engineering, by alive condition:** `z_bound` (clip → tanh), b (4 → 8), and K = 16 → K = 1 on collapse (labelled).
- **Operator rows are never chosen.**

---

## 11. Settings and nestings

### 11.1 Flags (one value per run; the first listed is the code's starting value, except `ctx_other`)

| Flag | Values | Decided by |
|---|---|---|
| `order` | 2+ (main run) \| 1 \| 2 | Rule A between 2+ and 1; 2 reported |
| `ctx_other` | raw \| inverse (no default; raises if unset) | **not by loss**; both reported with route shares |
| `psi_q` | learned \| mean (ψ ≡ 1) \| mosaic (ψ ≡ F̄) | Rule A (learned, mean); mosaic reported |
| `init` | kmeans \| random | gate diagnostic |
| `reseed` | on \| off | gate diagnostic |
| `prec_write` | mean-normalised \| raw (EI5) | gate diagnostic |
| `z_bound` | clip \| tanh \| none (tests only) | alive condition |
| `K` | 16 \| 1 \| 24 | Rule A; collapse rule |
| `inverse` | learned \| bayes \| untied | Rule A (learned, bayes); untied reported |
| `inverse_grad` | self \| both | both reported |
| `gen` | mlp \| linear | gate |
| `manner` | on \| off | ablation |
| `read_mix` | sum \| gen | Rule A |

### 11.2 Nestings, exact by flags (each inside the box)

- **Order 1 ⊂ 2+:** `order.nest_2plus`.
- **EI5 as written:** order 2, ψ ≡ F̄, `prec_write = raw`, `z_bound = none`, reseed off, init random. Exact up to the log-rate parametrisation of A, which covers the same range (`nest.ei5`).
- **A fixed-prior-covariance measurement update with learned transition** (renamed from "deep Kalman / EKF filter", CCEI1): K = 1, `gen = linear`, `inverse = bayes`, order 1, manner off, ψ irrelevant at K = 1. Exact to the closed form in fp64 (TI3).
- **MOSAIC's selection without carry:** K > 1, κ ≡ 1, A ≡ 0, ψ ≡ F̄ (TI2).
- **A GRU-form update:** a reduction, not an arm (EI5 §6.2).

---

## 12. The join: `key = inverse` inside EH1's code base, written and counted

### 12.1 The setting

`key = inverse` is a new value of EH1's `Key` protocol (encoder | posterior | **inverse**), hosted on EI1 v4's interface (v5 when EJ1 lands).
- It applies to `second ∈ {size, cert}`, `target = lived`, store off.
- **EH1's (1C), (2C), (1S), (2S) are unchanged.** The key enters them as the writers' rows 𝐀_t, as it already does.
- Its line (3) is EH1's, with the key written out:

$$
\textbf{(3$\cdot$i) read, key = inverse}\qquad \big(\mu^r_t(\tau),\,\sigma^{2\,r}_t(\tau)\big) \;=\; \big(L\,G_\tau\,o^r_t,\ (L\,G_\tau)^{\odot2}\,v^r_t\big)\;\oplus\;D_\theta\Big(\mathrm{VIB}\big(\Pi[\,o^r_t;\ \varrho^r_t;\ M_t q^r_t;\ \bar\kappa^r_t;\ c^r_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big),\quad \underbrace{\big(o^r_t,\ v^r_t+o^{r\,\odot2}_t\big)=\textstyle\sum_{i\in\{0\}\cup\mathcal R^r_t}\operatorname{softmax}_i\big(s^r_{i,t}\big)\,\big(V^r_{i,t},\ V^{r\,\odot2}_{i,t}+\hat\Sigma^r_{i,t}\big)}_{\text{per block } b},\quad \underbrace{k^r_t=\operatorname{sparsemax}\!\Big(\big(W_q\big[\tilde q^{\,p}_t;\hat z^{\,p}_t\big]_{p\in r}+\chi\,W_c\,c^r_t\big)/T\Big),\ \big(\tilde q^{\,p}_{t,k},\ \hat z^{\,p}_t\big)=\Big(\operatorname{softmax}_k\!\big(\log\pi_k-\tfrac{\psi}{2\bar F^p_t}\mathbf 1^{\top}\rho_\ell(\hat\varpi^{1/2}\odot\hat\varepsilon^{p}_{k})\big),\ z_0+\textstyle\sum_k\tilde q^{\,p}_{t,k}\,\kappa_0\odot\tilde E_k\big(\tfrac{\hat\varpi}{\langle\hat\varpi\rangle_{m}}\odot\hat\varepsilon^{p}_{k}\big)\Big)}_{\hat\varepsilon^{p}_{k}=m^p_t\odot(y^p_t-G_k(z_0))}
$$

**Where-list of the join:**
- **The one-shot inverse reading of each person p in seat order** (her first in her seat, his first in his; one law):
  - q̃^p ∈ Δ^{K−1} and ẑ^p ∈ ℝ^32, from a learned reference latent z_0 and a learned gain κ_0 ∈ (0,1)^32;
  - G_k, Ẽ_k and σ² have EJ4's shapes, initialisation, tempering (ψ a learned scalar with the same ceiling schedule), normalisation and re-seed;
  - ϖ̂ ∈ ℝ^65_+ and log π ∈ ℝ^16 are learned constants;
  - m^p is EH1's validity × presence mask on person p's channels.
- **No carried z:** the reading is a function of the present frame only. With a carried z it would be a fourth assignment, and it is refused (EI5 §7; CCEI1).
- G_k(z_0) is evaluated once per step and shared over streams. The generator matters through the pairing term at ẑ, which trains G where the readings fall and makes Ẽ a recognition gain.
- **The frame read is the frame EH1's context x reads,** so the inverse key sees nothing the encoder key does not.
- **The bridge (CCEI1 J3):** W_q ∈ ℝ^{128×96} maps [q̃^her; ẑ^her; q̃^him; ẑ^him] (in seat order) to 128 slot logits. W_c c is EH1's encoder key head. T is EH1's temperature.
  - **χ ∈ {1, 0}** (`key_ctx`).
  - **At χ = 1 with W_q = 0 the key is EH1's encoder key exactly:** `key.nest_encoder`, bit for bit. So `key = inverse` with χ = 1 contains EH1.
- **Writers' keys.**
  - Each ring record stores the birth reading (q̃, ẑ) of both persons in fp16, beside EH1's birth context c_s. That is 96 fp16 per seat, plus a covered copy under strict K4 readings.
  - At closing, the logits are recomputed from the stored reading and the stored c_s with the current W_q, W_c, as EH1 recomputes heads from c_s (one function of the same numbers, T49′).
- **K4.** The write key's reading takes his covered groups out of m^• (the c_w analogue), and his covered groups leave the index under (ii) and (iii). His frames never train G or Ẽ (`inverse_grad = self`, detached calls).
- **`ctx_other = inverse` in the join:**
  - EH1's x replaces his raw frame block by (q̃^•, ẑ^•);
  - κ_t and κ̄ (the turn one-hots, built from both people's live voice activity) are zeroed, a labelled cost.
  - **χ = 0 together with `ctx_other = inverse` is Principle 3's strong form at EH1's price** (CCEI3 §5): his frames reach the map's address, its context and D_θ only through her generator's inverse. They remain targets of his rows, which is prediction, not reading.
- **Objective:** EH1's L_total (harness v8) + α_s · L_pair^key, where L_pair^key = −Σ log 𝒩(y^her_t; Σ_k q̃^her_k G_k(ẑ^her), σ²) on her own present frames, masked by m. No term rewards his expressions.

### 12.2 Count

| Setting | Lines | Tokens (CCEH1's script) | Against EH1 |
|---|---|---|---|
| EH1-C, `key = inverse`, key written into (3) | 3 | 104 + 94 + 293 = **491** | **+39 %** |
| EH1-S, `key = inverse` | 3 | 78 + 39 + 293 = **410** | +50 % |
| Either, key ruled a where-list function (CCEI1 J3, CCEI3 §5) | 3 | 354 / 273 | **identical** |
| `key_inv = resp` (q̃ only, no ẑ; MOSAIC's social reading through forward-model errors alone) | 3 | ≈ 451 (C) | +27 % |

- (The label "(3·i) read, key = inverse" is normalised to "(3) read" for counting: join_norm.md.)
- **Refused, each four assignments:** a carried reading (z with its own recurrence) inside EH1; `key = inverse` with `second = cause` (the cause posterior is already a key); K = 128 modules (generator × 8, refused on cost, not count).

### 12.3 Code (the key module; EH1's `map_step` unchanged except one argument)

```python
class KeyInverse(Key):                                               # keys.py; value 'inverse' of cfg.key
    def reading(self, y, m, W):                                      # y,m [B,2,F] cleaned, seat order applied by caller
        g0 = W.gen0()                                                # G_k(z_0) [K,F], once per step
        e = m[:, :, None] * (y[:, :, None] - g0)                     # [B,2,K,F]
        lik = W.rho_l(W.prec_hat.sqrt() * e).sum(-1) / m.sum(-1, keepdim=True).clamp_min(1)
        q = softmax(W.log_pi - 0.5 * W.psi() * lik, -1)              # tempered; [B,2,K]
        z = W.z0 + einsum('bpk,kdf,bpkf->bpd', q, W.Einv, W.kap0 * (W.prec_hat / W.present_mean(W.prec_hat, m)) * e)
        return cat([q, z], -1)                                       # [B,2,48] -> per seat [her;him] or [him;her]
    def logits(self, rd, c, cfg):
        return W.Wq(seat_order(rd).flatten(-2)) + cfg.chi * W.Wc(c)   # [B,2,128]; chi=1 and Wq=0: EH1's encoder key
    def read_key(self, hd, Z1, cfg, u):  return sparsemax(self.logits(hd.inv, hd.c, cfg) / W.T), None
```

- `build_x` computes `hd.inv = reading(y, m)` (and the covered version for c_w) from the frame x reads.
- `ring.append` stores `inv` in fp16 beside c_s; `closing_heads` calls `logits` on the stored reading.
- Under `inverse_grad = self`, the him-reading uses detached G and Ẽ.
- The guard: `reading` and `logits` are private; their only callers are `build_x`, `closing_heads` and `read_key` (`guard.ej4_doors` D7, D8).

### 12.4 Shapes, cost, memory, budget

- **Parameters:** +≈ 0.25 M (G 202 k, Ẽ 33 k, W_q 12 k, constants < 1 k). EH1-C ≈ 1.02 M → ≈ 1.27 M.
  - The equal-parameter EH1-C arm widens EH1's context hidden from 576 to ≈ 808.
- **Per frame:** + ≈ 0.3 M MACs (inverse 2 × 16 × 32 × 65; pairing 16 generator passes at ẑ; logits), +5–8 % on EH1's 3.8–5.9 M.
- **Memory:** ring +192 B per stream-step (+384 under strict readings), ≈ 15–30 MB per 600-step chunk at B = 64; generator activations in the recompute window ≈ 0.1 GB.
  - Peak: EH1-C's counted 12.7–17.2 GB → ≈ 12.9–17.4 (K4 phase 14.8–19.8). Under the 20-GiB reserved rule, so single-level; CCEI2 K2's batch-48 fallback applies only if phase 0 measures reserved memory above 21.5 GiB.
  - **Store on is not booked for the join** (EH1's A0 is already at 18.7–21.2 GB).
- **Budget** (hosted; EH1-C's own runs are booked in EI1's P1; e = 3.2–5.4 h per epoch):

  | Item | Data-centre GPU-h | Home card (× 1.3–2.0) |
  |---|---|---|
  | Phase 0 (`key.nest_encoder`, `guard.ej4_doors`, `p3.ctx_inverse` in EH1, ring round trip) | 0.1–0.2 | 0.1–0.4 |
  | Gate, 6 runs (χ = 1; χ = 0; χ = 0 + `ctx_other = inverse`; K = 1; `untied`; `key_inv = resp`) | 1.2–1.9 | 1.6–3.8 |
  | Full, 3 runs: χ = 1; χ = 0 + `ctx_other = inverse` (strong form); EH1-C at equal parameters | 10.3–17.3 | 13.4–34.6 |
  | Seeds: χ = 1, two more | 6.4–10.8 | 8.3–21.6 |
  | Long run (χ = 1, L = 1,200) | 2.0–3.4 | 2.6–6.8 |
  | Evaluation (incl. route shares) | 0.5–1.5 | 0.7–3.0 |
  | **Total** | **≈ 20–35, central ≈ 28** | **≈ 27–70, central ≈ 46** |
  | Lean (no seeds, no long run) | ≈ 12–21, central ≈ 17 | ≈ 16–42, central ≈ 28 |

- **Rules:**
  - Rule A chooses `key` ∈ {encoder, inverse at χ = 1}. Nested: a tie keeps encoder, labelled.
  - χ = 0 and `ctx_other` are reported with route shares, never chosen by loss (§5.2).
  - `key_inv` ∈ {full, resp} is decided by Rule A at the gate.

### 12.5 The other joins this file touches

- **EJ2's `regressor = inverse`** can import `KeyInverse.reading` unchanged. The per-frame inverse reading is the same function, so that join adds no line here.

---

## 13. Comparison with existing operations

| Operation | What it shares | What EJ4 adds or differs in |
|---|---|---|
| **Attention** | softmax selection by similarity; a weighted sum of values | the keys are **generated** (each module's forward prediction at the present slot, scored per present channel under a learned temperature); the values are paired recognition corrections. It is attention over a fixed bank of her own generators, not over time; time is carried by the slots |
| **SSMs (S4, Mamba)** | input-dependent decay, exact in Δt | input enters only as a prediction error through a recognition gain tied to the output map; the decay target Z^∞ is a nonlinear function of the other slots; the state is boxed. It is not a linear time-invariant system per step |
| **Linear attention, fast weights, DeltaNet** | line (2) is a delta rule | β is a fast weight on the **generator's output**, written from her frames only, through which his frames are also read |
| **Gated cells (LSTM, GRU)** | Z̄ is the GRU's interpolation | the update is a predictive-coding correction through her inverse; no gated cell has a generator, a recognition gain or a residual of what her body cannot make of him |
| **Memory networks (NTM, DNC)** | content addressing by softmax | addressing selects among **procedural** modules; no episodic store (EH1's domain; §12 joins them) |
| **Mixtures of experts** (Jacobs et al. 1991; sparse MoE with balancing losses, Shazeer et al. 2017 and Fedus et al. 2022, from memory) | a gate over experts; collapse onto few experts is the known failure | the gate is a power posterior over experts' prediction errors with a context prior, not a free gate. Collapse is met by tempering, clustering initialisation and function-preserving splits, **with no balancing loss**, so the objective stays one likelihood |
| **Vector-quantised codebooks** (SoundStream as described in secondary sources; Jukebox's restarts, from memory) | K-means initialisation and replacing dead codes | the replaced object is a paired generator and recognition gain; the split is function-preserving at zero noise; it is never done live |
| **Power posteriors and tempered likelihoods** (from memory) | likelihood raised to a power | the power is a learned head on context, ceilinged on a schedule, applied inside a filter's responsibility |
| **Kalman / switching state-space models** (Ghahramani and Hinton 2000, from memory) | measurement update with a gain; switching observation model | amortised, learned gains; no covariance state; the observation model is **her own** generator, applied to him |
| **Predictive coding** (Rao and Ballard 1999, from memory) | the state moves by prediction error through a learned feedback map | the same machinery runs on the other's frames, in her coordinates |
| **MOSAIC** (Haruno, Wolpert and Kawato 2001) | paired forward models; responsibility from forward-model errors with a context prior | Ẽ is a recognition gain, not MOSAIC's controller (CCEI1 m3); MOSAIC's social reading (Wolpert, Doya and Kawato 2003) is q, here also EH1's key (§12) |
| **ToMnet, BToM, I-POMDPs** | models of another learned or inverted; nested models | his state lies in her generator's coordinates. The second order is a point state, added beside her state (2+), with order 1 contained exactly; no planner, no belief over beliefs |

---

## 14. The standing checklist

### 14.1 K4: which of his streams may reach the inverse

EI5 §10.1's table is kept: W1 the target of slot •'s write; W2 the index q^•; W3 the heads; W4 his slot into her context; W5 β; W6 G and Ẽ. Changes:
- **W5 and W6 are closed by Principle 3's definition (`inverse_grad = self`), not by K4,** and labelled so (CCEI3). At every reading none of his streams reaches G, Ẽ or β (tests TI6, TI7).
- **ψ** (a weight) is read from c_w under (i), (ii) and (iii), as κ, ϖ and log p are.
- **At 2+**, ⋄'s block in his seat reads her slot and ⋄ only (her frames). Under (iii)-excluded her targets leave ⋄'s write, as they leave ∘'s.
- **W7, the join's key** (§12): his covered groups leave the write key's reading under (i); they leave the index under (ii) and (iii); D172 at `k4_write[g]`.
- **At `ctx_other = inverse`**, W3 and W4 reach his features only through z^•, ê^• and q̂^•, so the strict readings' c_w differs from c only through his covered groups' effect on z^• from the phase birth. The state remains its own shadow (EI5 §10.1).
- **Carried unchanged:**
  - shares (0.4, 0.2, 0.4);
  - the corrected word clause at factor 1 (his word rate at `k4_write[words]` = 1; factor 0 is the broader reading, labelled);
  - both (iii) forms, labelled: kept is narrower, excluded is faithful on recorded data;
  - K4b coincides with `k4_write` = 0 with conditioning kept.
- **No reading is chosen.**

### 14.2 The singular evening at every level, G1–G5, H1–H3

- **Levels as EI5 §10.2:** off (ς ≡ 1, ρ = u²); learned (Student-t, ν learned); dilute ℓ ∈ {8, 4, 2} (Huber, a cap, never toward 0); keep (n) (raw target, n-fold gains in (1) and (2)); keep with hold not implemented.
- **G1:** every per-moment weight (κ, ϖ, log p, **ψ**, η) and every rate (λ, Z^∞, λ_β) is read from contexts of frames ≤ t − 1.
  - ϖ̃'s normaliser reads M_t, which is validity and presence at t, not the moment's size.
  - q reads the moment as an address, labelled.
- **G2:** q is the content-selecting gate. At "off" its value is the tempered likelihood gate with no cap. ψ is a temperature, not a bound on one moment.
- **G3:** keep is one rule with a cap (the budget).
- **G5 (size against persistence):**
  - at "off", larger lasts proportionally longer, as the slot's decay and β's rate keep it, **up to the box |z| ≤ b**, the same at every level;
  - the box's bite is logged per level, and b is raised if it bites at "off" (§3.2);
  - the rate heads see a moment one step later (logged at every level, H1).
- **H1–H3** as the harness requires, logged at every level.
- The keep criterion (own: max standardised responsibility-weighted residual per slot × group; common: z̄²), tracker population-until-warm, `keep.decay` ages only ("exempt" not implemented), hold not implemented, sub-rows 0: all as EI5 §10.3.

### 14.3 Permanence floor and the prior pull

- **The floor bounds both rates:** λ ≥ r_min (slot decay) and λ_β ≥ r_min (manner relaxation), from v8's log-rate code.
- **Levels {none, 1 per week, 1 per day, 1 per hour}** with EI5's columns (half-life 4.9 d, 17 h, 42 min; one month 0.014, 9·10⁻¹⁴, e^{−720}; one year e^{−52}, e^{−365}, e^{−8760}).
- `keep_vs_floor` "exempt": not implemented (no held entries).
- **The prior pull:**
  - on β, "pull off" is λ_β ≡ 0 (β then a delta-rule offset in the hull of her residuals). It is drawable as v8's joint (pull, floor) row on β; "pull off with floor > 0" is undefined and raises.
  - **on z: "not implemented"** (relaxation toward Z^∞(c) is the slot's own dynamics), with the plain label: "off is outside training; choosing it live needs a training run; its cost is unscored" (CCEI3).
- **No level and no pull setting is chosen.**

### 14.4 `seek.forecast`: every route to the forecast handle

Each door would compute his forecast as a function of a candidate value of her. Every guard carries the harness's label: **"encodes no act path; broader than off; not the record's direct-effect form."**

| Door | Route | Test |
|---|---|---|
| D1 | line (3) at a counterfactual z^∘ (her seat's forecast of him reads c^∘) | TI8a |
| D2 | the second-order door: a counterfactual frame of hers → ⋄'s write → c^• (W_⋄) and Π_⋄ → his forecast | TI8b |
| D3 | her generator at a candidate latent, G_k(z′), fed back as a frame of hers (a planning loop through her generator) | TI8c |
| D4 | gradients of his forecast with respect to her frames, slots, manner or W_⋄ inputs (autograd live) | TI8d |
| D5 | responsibilities at a counterfactual module for her | TI8a |
| **D6** (new at 2+) | a counterfactual z^∘ placed directly into his seat's context → his dynamics → his forecast | TI8e |
| **D7** (join) | a counterfactual frame of hers → `KeyInverse.reading` → EH1's key → his rows of the map | `guard.ej4_doors` |
| **D8** (join, and the probe) | G_k(z′) → a frame of hers → the inverse key (planning through her generator into EH1's address); the contraction probe's Jacobians, restricted to per-slot diagonal blocks (no ∂z^•/∂z^∘) and off live | `guard.ej4_doors`, `probe.diag_only` |
| **D9** (evaluation) | the route-share removal passes (his channels absent; never hers altered), evaluation module only, in the run registry | `guard.no_altered_passes` (harness R6) |

- **Guard:**
  - `ej4_step`, `read`, `KeyInverse.reading` and `logits` are pure in recorded inputs and state;
  - no public argument takes a candidate frame, latent, module, key or manner of hers;
  - live, everything runs under no_grad with inputs not requiring gradient (asserted);
  - a taint check raises if any tensor derived from G's output enters x^•, slot ⋄'s source or a key reading;
  - a static scan lists every call site of `gen`, `step`, `read`, `reading` and `logits`;
  - the harness's R1–R6 apply.
- **EI5's note on the separable effect, checked (CCEI3 minor 4).**
  - EI5 said the record's narrower "off" form "would be a cut on one input (z^⋄)". The record's summaries of rounds CG–CJ (report.md) describe the separable (edge) effect (Stensrud et al. 2022) as a split of her act into an edge through him and a direct edge, among five recorded "off" forms of which only the separable and CH1's coupled form pass the no-effect test. Round CJ found the split partly unidentifiable by any act, with the repair "score off on the identified part only and report the rest as an interval".
  - In EJ4, her frame reaches his forecast through at least four inputs: z^⋄ (D2), z^∘ in his seat at orders 1 and 2+ (D6), her raw frames in his seat's context, and the join's key (D7).
  - **So it is not a cut on one input, and the note is withdrawn.** Nothing is wired or proposed, and no form of "off" is chosen.

### 14.5 Erasing or overlaying, `cause_birth`

- **Erase only:** a later contradiction revises z and β in place (a construction, labelled).
- Filing under another module changes how it is read but keeps no old content, so it is not overlay.
- **The re-seed is not a birth:** it acts on usage, not content, only in training, and never live.
- `cause_birth`: **no place** (K fixed). "Keep an archive when absorbing": no place.

### 14.6 ϑ_N, `own.time`, `mourn.drains`

- **ϑ_N:** no effect (G generates her features, not her acts). G is the first site where it could act; that is a placement fact.
- **`own.time`:** a gap is one step (§6.2); `absence_clock` acts through Δt; `gap_replay`: no place.
- **`partner_drain`:** its object is his alone, (z^•, z^⋄), drained toward the birth state; β is never drained.
  - The scope sub-row `drain_expectation` (whether ⋄ drains with him) is a **labelled sub-row of `mourn.drains`, not a new question**: yes (neutral scope) or no (narrower), no default.
  - Under `partner_maps = per partner`, each partner has his own (z^•, z^⋄).
  - Not drawn in training.

### 14.7 Every other switch (the no-place list, kept; none mapped to a setting)

- **No place:** `hostile.binds`, `bond.any`, `detach`, `letgo.operator` and `letgo.floor`, `protest.valued`, `attn.feeds`, `disclose.valued`, `ache.ages`, L25, L27, `depth.*`, `hurt.avoid`, `repay.binds`, `words.return`, `favour.charge`, the habit exponents (no act generator), K9/Q36 and `send_snippets` (untouched).
- **`omission.stings`:** a masked channel writes nothing; his validity enters only as validity. Placement only, no stance row chosen.
- **Guests' templates (placement):** a guest would get his own (z^•, z^⋄), read through her generator; nothing is enrolled.
- **The singular evening and `keep_singular`, erasing or overlaying, K4 and its readings, K4b, ϑ_N, the prior pull, any permanence floor, `cause_birth`, `partner_maps`:** as above.
- **Nothing is decided, and no default is labelled as chosen.**

### 14.8 u map (v8's 40 slots)

- EI5 §10.10's map is kept, plus the **pull bit** (slot 40): on λ_β only; on z "not implemented".
- The new flags (`order`, `ctx_other`, `psi_q`, `init`, `reseed`, `prec_write`, `z_bound`, `key`, `key_ctx`, `key_inv`) are run-level flags, not operator rows. No new slot.

---

## 15. Ablation predictions (stated, not tested)

- **2+ against 1:** if a model of her in his seat matters, his rows from his seat improve at 0.5–5 s more after large ⋄-residuals than after equally large ∘-residuals, and W_⋄ grows from 0. A null keeps order 1.
- **2 against 2+:** 2 loses on his rows where his responses track her actual state; the gap measures the price of the restriction.
- **ψ = MOSAIC against learned:** N_eff falls and re-seeds rise under MOSAIC; his rows worsen where his frames lie between her modes.
- **`reseed = off`:** N_eff falls during the curriculum; K = 16 approaches K = 1's loss.
- **`prec_write = raw`:** the box share and the contraction-log share above 1 rise; late-chunk NaN or saturation appears first on well-predicted channels.
- **`ctx_other = inverse` against raw:**
  - his rows from both seats worsen most at 0.1–2 s, where raw kinematics carry the forecast;
  - her rows worsen where her responses follow his raw features faster than his inverse reading;
  - s_inv rises to 1 by construction.
- **`key = inverse` (χ = 1) against encoder:** gains, if any, concentrate where her modes separate contexts that the encoder pools; at χ = 0 with `ctx_other = inverse`, the cost is largest on his rows at short horizons.

---

## 16. Ingredients (cited to the X-files) and what was left out

**Used:**
- **X3 A9** (reading him through her own generator; R103, R108, R117, R118) and **X1 R1** (the ridge inverse of her own decoder): line (1) on slot •; the join's reading.
- **X3 A8, X2 I2** (one law by role; one generator in two seats): shared heads; his seat's dynamics.
- **X1 S2** (coupled states with shared weights): slots coupled through Z^∞(c).
- **X3 B4, A6** (attribution by a softmax over prediction errors; soft regime posterior without a carry): q, now tempered.
- **X3 B1** (write by innovation with a learned gain); **X3 B3** (own acts as known inputs: `self_write`).
- **X3 B5, B7** (learned forgetting in elapsed time; a gap is one step): exp(−Δt λ).
- **X3 B8** (presence as a point of the domain): M with validity.
- **X3 B10** (divisive normalisation by a pooled scale): ϖ/⟨ϖ⟩_M.
- **X3 B11** (bounded-influence weight): ς, ρ_ℓ.
- **X3 D4** (population prior with per-person adaptation): line (2).
- **X3 C4** (affect as reads of the operation): EI5 §9's reads, wired to nothing.
- **X3 D1, D3** (multi-horizon likelihood; VIB): the objective.
- **EH1's key and store** (B2, A7 through EI1): the join.
- **EH2's dead-module pattern** (through CCEI2 S1): the re-seed.

**Left out:**
- X3 B12 (implicit step): not closed form under a nonlinear G.
- A covariance over his state (certainty in her coordinates): a fourth assignment (CCEI1).
- A carried responsibility: a fourth assignment.
- A balancing loss: it would add a second objective.
- His own manner offset: it would read him partly in his own coordinates.
- Inverse planning and beliefs over beliefs: too long for three lines.
- Live re-seeding: it would be a birth.
- K = 128 modules in the join: cost.

**Sources.** Checked this round (web search, secondary): SoundStream's K-means codebook initialisation and dead-code replacement, as described by the vector-quantize-pytorch documentation and Google's SoundStream blog post (the paper, arXiv 2107.03312, was not read). From EI5's checks (abstract or citation level): MOSAIC (Neural Computation 13(10):2201–2220, 2001); Wolpert, Doya and Kawato 2003; Rabinowitz et al. 2018; Baker et al. 2017; Gmytrasiewicz and Doshi 2005. **From memory, said so:** Jacobs et al. 1991; Shazeer et al. 2017; Fedus et al. 2022; Dhariwal et al. 2020; power posteriors; Ghahramani and Hinton 2000; Rao and Ballard 1999; Stensrud et al. 2022 (as the record cites it). Nothing in the design rests on a quotation.

---

## 17. What could reach Claude

Nothing is decided. The reads and (μ, σ²) are the harness's outputs; EI5 §9's reads and the route shares are wired to nothing. `send_snippets`, K9 and Q36 are untouched. **No fixed text for Claude is proposed.**

---

## 18. Own objections (EJ4 against itself), each with its repair

1. **The ψ ceiling schedule is a hand-set training schedule.**
   - *Repair:* it is an optimisation schedule, like a learning-rate warm-up, not a behavioural law. ψ itself is learned inside it, and `psi_q = mean` (no schedule) is a Rule A arm.
2. **The box can still bite at "off".**
   - *Repair:* the bite is logged per level and b is raised; the G5 column says so (§3.2, §14.2).
3. **`ctx_other` without a default leaves the file with two main runs.**
   - *Repair:* both are booked (§8.4). Which reading of a decided principle the code base carries is not this file's to choose.
4. **The join's G is trained only at one-shot readings from z_0,** so its generator is coarser than EI5's.
   - *Repair:* stated. `key_inv = resp` and K = 1 bound what the generator adds to the key, and EI5's family remains the place where G is trained along carried slots.
5. **Re-seeds change the optimisation path, so seeds may differ more.**
   - *Repair:* the re-seed count is logged per seed; a choice that flips across seeds is "unstable" and keeps the starting value (harness rule 8).

---

## 19. Open

- Whether a second-order slot adds anything beyond her actual state (2+ against 1): Rule A at training.
- What reading him only through her inverse costs (`ctx_other`; χ = 0): reported, not chosen.
- Whether the modules stay alive under the repairs: the gate.
- λ_• = 1: [P-EJ6] to confirm.
- The join's place in EJ1's v5 interface: EJ1's to host.
- **Every operator switch.**

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
