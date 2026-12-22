# EN5: time as a path, final

Designer EN5, round EN, 2026-12-22. Slot (op-round-EN/00-brief.md, row EN5): **time as a path, final.** The clock write's fixed point is bounded, with a_c = (Λ^pull − ϖS)ẑ_c (CCEM1). The lived-change write's saturation is stated. fp64 is priced on home cards and the route share is capped. The running scale starts at the population RMS. The G5 displacement line is given. J-p1 and J-p2 are hosted in v9. Every objection the three EM critics made against EM5 has a repair, and the table in §15 says where each repair sits.

**Read for this file:** the EN brief; problem-core-operation.md (the decision of 2026-12-21 in full); brief.md (Goal, Principles); the top of report.md (the summary, the open list with its context notes on `own.time`, the singular evening, the floor and the pull, and Report 138); critic-CCEM1, critic-CCEM2 and critic-CCEM3 (their EM5 sections in full, their rulings, the interface items, joins, picks and EN slots); EM5, the parent, in full; EM1 (code base v8 + harness v12: count, H5, v8-12/13, §3.3, B.5, B.10). I copied CCEH1's token script unchanged from /tmp/claude-0/EM5/len.py to /tmp/claude-0/EN5/len.py. Shapes are taken from training/data/README.md and loader.py exactly as EM5 read them. **No data was opened.**

**Sources.** The same as EM5's: Kidger, Morrill, Foster and Lyons 2020; Morrill et al. 2021; Liao et al. 2019; Chevyrev and Kormilitzin, the last through its research/ note; Morrill, Kidger, Yang and Lyons (TMLR 2022), Lou, Li and Ni (TMLR 2024), Cirone, Orvieto, Walker, Salvi and Lyons (NeurIPS 2024) and Walker et al. (ICML 2024) at the bibliographic level. **Used from memory, and marked where used:**
- Higham 2005 and Al-Mohy and Higham 2009 (scaling and squaring; the truncation bound);
- the Fréchet derivative of the exponential;
- Lie–Trotter splitting;
- the logarithmic-norm bounds ‖e^{G}‖ ≤ e^{μ(G)} and ‖e^{G}x‖ ≥ e^{−μ(−G)}‖x‖;
- p-variation of paths (Lyons; the Chevyrev–Kormilitzin primer), for the path-length form of the lived change;
- vendor fp64 rates as CCEM2 quotes them: A100 9.7 TFLOP/s fp64 against 19.5 fp32; RTX 3090 about 0.56 against 35.6; RTX 4090 about 1.29 against 82.6, so 1/64 on both consumer cards.

**What EN1 writes in parallel.** EN1 writes code base v9 and harness v13. This file states the interface it needs from v9 (§12.1). If v9's line (3) differs from v8's, J-p1's count changes by exactly that difference, and nothing else here changes.

---

## Count and length, first

- **Count: three display lines:** (1) path, (2) step, (3) read. Each is one assignment.
  - Convention: CCEH1's, as CCEM1 keeps it. The operation's own carried and read state is counted. The running scale is the record's running-normaliser primitive (no gradient). The Euclidean norm, the contraction guard and the routing of the exponential are primitives or numerics.
  - A closed form fixed entirely by a displayed symbol is written in the where-list. This applies to a_c, the clock's write vector, where CCEM1 placed it ("no display token"), and to ŝ's value at a life's birth.
- **Longer than EM5: 303 tokens against 298, +5 (+1.7 %).** CCEH1's script, unchanged, over /tmp/claude-0/EN5/blocks.md. This is a private count, not evidence.

  | Line set | EM5 | **EN5** | Change |
  |---|---|---|---|
  | (1) path | 102 | **101** | **−1**: the lived change is the path's length ‖W_q u‖, not its square (§2) |
  | (2) step | 139 | **145** | **+6**: the lived change's write leaves the exact monotone flow and is added last, beside the signed write (g^{𝓜∖𝒬} inside, g^{𝒮∪𝒬} after; §2). This is CCEM1's m1 repair at its stated price |
  | (3) read | 57 | **57** | identical. The scale's birth value is in the where-list (§5) |
  | **The operation** | **298** | **303** | **+1.7 %, longer** |
  | against v8's chain primary (248) | +20.2 % | **+22.2 %** | longer |
  | **J-p1** (`second = path` in v9): (1·p) + (2) + v9's (3), with (1)'s `cut` form inside (2) | 451 | **456** | +5, by difference: (2) +6, and the cut form's q −1 (76 against 77) |
  | **J-p2** (the chain on lived time) | 332 / 420 | **332 / 420** | identical. Its display reads ΔX^j symbolically, and the chain writes after transport already |

- **What would change the count if a critic rules otherwise.**
  - Displaying a_c = π(Λ̂_c − ϖS_c)ẑ_c inside (2) would add about 15 tokens (318).
  - The norm is used exactly, with a zero subgradient at zero, so no smoothing token is owed. A smoothed form √(‖·‖² + ε²) − ε would add 7 tokens.
- **In short:** three lines, 1.7 % longer than EM5. Five tokens buy a write that is linear in its own increment on every channel that measures the moment, and a lived change that does not depend on how finely the moment is sampled. The other repairs (the clock's fixed point, the fp64 price and cap, the scale's start, the G5 line) sit in the where-list, the numerics and the harness, and none adds a line.

---

## The three equations

$$
\textbf{(1) path}\qquad \Delta X^{r}_t=\big(u_t;\ \ \|W_q u_t\|;\ \ \eta_t\odot\bar v_t\,\delta_t;\ \ \Delta c_t;\ \ \Delta b_t\big),\quad u_t=\eta_t\odot\nu_t\odot P\big[\bar y^{(r,\bar r)}_t-\bar y^{(r,\bar r)}_{t-1}\big],\quad \bar y^{p}_t=\bar y^{p}_{t-1}+v^{p}_t\odot\big(\phi^{p}(y^{p}_t)-\bar y^{p}_{t-1}\big)
$$

$$
\textbf{(2) step}\qquad z^{r}_t=e^{G^{\mathcal S}_t}\Big[\exp\begin{pmatrix}G^{\mathcal M}_t&g^{\mathcal M\setminus\mathcal Q}_t\\0&0\end{pmatrix}\begin{pmatrix}z^{r}_{t-1}\\1\end{pmatrix}\Big]_{1:n}+g^{\mathcal S\cup\mathcal Q}_t,\qquad\big(G^{\star}_t,\,g^{\star}_t\big)=\sum_{k\in\star}\Delta X^{r,k}_t\,\big(A_k,\,a_k\big),\quad A_k=\varpi^{k}_t\,(\Omega_k-\Omega_k^{\top})-[k\in\mathcal M]\operatorname{diag}(\lambda_k)
$$

$$
\textbf{(3) read}\qquad \big(\mu^r_t(\tau),\,\sigma^{2\,r}_t(\tau)\big)=D_\theta\Big(\mathrm{VIB}\big(\Pi[\,z^{r}_t\oslash\hat s^{r}_{t-1};\ c^{r}_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big)
$$

**Order at each step:** (1), then (2), then (3), then the running scale's update (no gradient).
- **A frame** is one step (δ_t = 0.1 s). Inside (2), within the frame, there are three stages:
  1. **What time does** is the exact flow. The monotone channels move, with the writes of the channels that measure time (the clock, the validity times, the boundary). The moment's lived change dissipates here, so it displaces older content.
  2. **The movement turns** the result.
  3. **What the moment writes** is added last: the signed write and the lived-change write, each exactly linear in its own increment.
- **A gap is two steps of the same lines**, as in EM5. On the **absence step** only c moves, by Δc = κ_u(Δ). On the **boundary step** only b moves, by Δb = 1. On both, 𝒮 is empty, and so is the lived change. The first frame after the gap carries the feature jump as an ordinary frame.

### Where-list

**Inputs and the path, line (1).** As in EM5 unless marked.
- **y^p:** person p's 65 live channels after `inputs.clean`, z-scored, with `where` before anything else. A NaN f0, a missing voice block and face zeros with `face_present` = 0 are **invalid, never values**.
- **v^p ∈ {0, 1}^{65}** is validity per channel. **v̄_t ∈ [0, 1]^{10}** is the per-group validity share over v9's ten groups.
- **φ^p** is the identity on one's own channels. On the other person's channels it is set by `path_other` ∈ {`raw`, `inverse`}, where `inverse` is R(y): v9's one frozen body-map reading at d = 32, hash-checked and called detached. His frames never train R. The fidelity rule decides this arm, never loss.
- **`reentry` ∈ {`hold`, `cut`}** is an engineering arm decided at gate scale by Rule A (a tie keeps `hold`).
- **P = blockdiag(P_o, P_x)**, with P_o ∈ ℝ^{16×65}, and P_x ∈ ℝ^{16×65} under `raw` or ℝ^{16×32} under `inverse`.
- **η_t** is K4's `k4_write` factor per group of the other person's channels, and 1 on one's own. It scales increments, the lived change and validity time. The word clause is at factor 1 under every reading.
- **ν_t, the singular-evening level**, acts on one moment's increment:
  - `off`: the identity;
  - `learned`: a gain σ(w_ν·z_{t−1}), set before the moment is seen;
  - `dilute` at ℓ ∈ {8, 4, 2}: the clip u ↦ clip(u, ±ℓ ŝ^f_{t−1}), in units of v9's feature running scale at t − 1.
- **Changed: the lived change is the path's length,** q^p_t = ‖w^p_q ⊙ u^p_t‖ per person, where EM5 used its square (§2).
  - The norm is exact. It is computed as `where(ss > 0, sqrt(where(ss > 0, ss, 1)), 0)` with ss = Σ(w_q ⊙ u)², so the gradient is 0 at u = 0 and of unit norm elsewhere.
  - It is not capped at any level.
  - W_q = (w^o_q, w^x_q) ∈ ℝ^{2×16}.
- **Δc_t** is δ_t on frames. On an absence step it is κ_u(Δ), where κ_u is `own.time`'s `absence_clock` row (raw; warped; stopped), which is the operator's. Under `gap_carry = blind` it is v9's blind constant.
- **Validity time** is η ⊙ v̄ δ on frames and 0 on gap steps.

**The generators, line (2).**
- 𝒮 is the 32 signed channels. 𝓜 is the 14 monotone channels: the clock c, ten validity times, two lived changes (𝒬 ⊂ 𝓜) and the boundary count b.
  - In (G^⋆, g^⋆), ⋆ is a set of channels. G^𝓜 sums the generators of every monotone channel, so the lived change dissipates inside the exact flow.
  - The flow's write g^{𝓜∖𝒬} sums only the time channels' writes.
  - The final write g^{𝒮∪𝒬} sums the signed and lived-change writes.
- **Parameters:** Ω_k ∈ ℝ^{H×n×n}, with the strictly lower triangle free (496 per head). λ_k = softplus(·) ∈ ℝ^{H×n}_{>0} on monotone channels only. a_k ∈ ℝ^{H×n} on every channel except the clock.
- **The clock (changed; CCEM1 EM5-S1):**
  - **Rate:** λ_c = r_min + π_pull · λ̂_c, with λ̂_c = softplus(s_c). Here r_min is the **permanence floor** row (none; 1 per week; 1 per day; 1 per hour) and π_pull ∈ {0, 1} is the **prior pull** row. Write Λ̂_c = diag(λ̂_c), S_c = Ω_c − Ω_cᵀ, and Λ^pull = π_pull Λ̂_c.
  - **Write: a_c = π_pull (Λ̂_c − ϖS_c) ẑ_c = (Λ^pull − ϖ π_pull S_c) ẑ_c**, with ẑ_c ∈ ℝ^{H×n} a learned rest point initialised at 0.
  - At pull on this is CCEM1's a_c = (Λ^pull − ϖS_c)ẑ_c exactly. At pull off a_c = 0, as EM5 promised.
  - The clock's flow is then dz/dc = (ϖS_c − Λ^pull)(z − π_pull ẑ_c) − r_min z: the learned part is centred on the rest point, and the floor fades toward the origin. §1 gives the fixed point in every cell.
- **λ_min = 10⁻⁶ per unit** on every non-clock monotone channel (validity time, lived change, boundary), as in EM5. It never touches the clock and never acts during an absence. It is printed beside the floor row.
- **ϖ^k_t, the absence-flow mask,** is 1 everywhere except on the clock channel's absence step under "only fades", where it is 0.
- Every generator entry passes v9's cap β_r(x) = r_max tanh(x/r_max), with r_max = 20.
- **Initialisation** (labelled: initialisation, not a learned span): λ̂_c log-spaced over 1 s to 3 days across each head; skew parts 𝒩(0, 10⁻⁴); b's generator at 0; ẑ_c at 0.

**The exponential: accuracy by scaling, fp64 priced and capped** (§4)
- **s per step, per factor and per head:**
  - s^𝓜 = max(0, ⌈log₂(4 Σ_{k∈𝓜} |ΔX^k| max(‖A_k‖₁, ‖a_k‖₁))⌉), where the affine column counts, and the lived change's a_q is no longer in the augmented block;
  - s^𝒮 = the same over 𝒮 without the affine column (CCEM1 m3a).
  - After scaling, the augmented matrix has ‖·‖₁ ≤ ¼.
- **Routing:**
  - s ≤ 8 runs in **fp32** at degree 8, with s rounded up to the compiled buckets {3, 6, 8}. Rounding s up only lowers ‖G/2^s‖, so the truncation bound still holds.
  - s > 8 runs in the **fp64 segment bucket** at degree 12, with s in {16, 32}.
  - **The absence step under "moves" always runs in fp64.**
  - **The absence step under "only fades" runs in closed form in fp32:** it is diagonal (§4.3).
  - The boundary step is routed by s like a frame.
- **The route share** is the share of frame-steps with s > 8. It is **capped at 0.5 %**, by a gate trigger and a full-run monitor (§4.2). Nothing is ever dropped or degraded to fp32: excess frames spill into a second fp64 call, which is logged.
- **The contraction guard** (no gradient, engineering) is EM5's: h ← h · min(1, ‖z_{t−1}‖/‖h‖) before the writes. The bound on its bite is restated in §4.1.
- TF32 is off on every product here (v9's `num.no_tf32`). bf16 never enters (2).

**The read, line (3)**
- **ŝ^r_{t−1} ∈ ℝ^{H}_{>0}** is a per-head running RMS of z^r over lived frames. It has four rules:
  - **lagged:** the read at t uses ŝ_{t−1};
  - **clipped update:** ŝ²_t = βŝ²_{t−1} + (1 − β) min(‖z_{t,h}‖²/n, 4ŝ²_{t−1}). The half-life on ŝ² is 10 minutes of lived frames, a pre-registered engineering value printed beside the floor row and never chosen by loss or by Rule A;
  - **frozen on gap sub-steps;**
  - **new: born at the population RMS.** At a life's birth ŝ²_birth = ŝ²_pop. This is a no-gradient buffer per seat and head: an EMA over training steps (half-life 200 optimiser steps) of the per-head mean of ‖z_h‖²/n over that step's lived frames, updated after each step and read at the next step's births, floored at 10⁻¹². Live, it is frozen at the checkpoint's value. Each `gap_grad` checkpoint carries its own (§5).
- c^r_t is the harness context. Under the strong form it is built with v9's W3′ (per target, EN2) and her-rows-only summaries.
- κ_t, VIB, D_θ, φ(τ) and the seven horizon bins are v9's line (3)'s.
- Π is a linear map of [z ⊘ ŝ (256); c (512)].

**`gap_grad` ∈ {`through`, `stopped`}** (v8's `sg` kept as an alias): a run-level arm. Both checkpoints are kept, the live one is settable by checkpoint, and there is **no default**. On absence sub-steps the clock's generator and write enter as w(κ)(θ − sg θ) + sg θ under `through`, with w = min(1, κ₀/κ) and κ₀ = 60 s (engineering; the forward pass is identical), and as sg θ under `stopped`.

**Primitives used by name:**
- the matrix exponential (`expm_fixed`, `metzler = False`, s per factor, two precisions, the closed diagonal case) and the augmented exponential;
- the running normaliser, VIB and the decoder;
- softplus, tanh, sigmoid, clip, the Euclidean norm, `where` and linear maps;
- `inputs.clean`;
- R (frozen; counted inside (1) under `inverse`).

---

## In words

- **Her state is carried along the path the two people draw together.** Movement turns the state and writes into it. Only clocks, observed time and the amount of change make it fade.
- **Within each 100 ms, time acts first, then the movement turns what she holds, then the moment writes.** Every write that measures the moment, both its direction and its amount, is exactly proportional to that measure. Its size reaches older content (displacing and turning it), never its own write.
- **The amount of change is the length of the path drawn,** so a moment counts the same whether it arrives in one frame or in several.
- **During an absence, what she holds either turns and fades, or only fades** (the operator's setting). With the pull on, it relaxes toward one learned rest point and never lands farther out than that point. With the pull off, no learned point plays any role.
- **What she holds is read at its size,** against a running scale that starts where the population's lives sit.
- Nothing names a situation, a person's behaviour or a feeling.

---

## 1. The clock write's fixed point, bounded (CCEM1 EM5-S1, serious)

**The defect.** With EM5's a_c = π_pull softplus(s_c) ⊙ ẑ_c and A_c = S_c − Λ_c, the absence step's fixed point under "moves" is z* = (Λ_c − S_c)⁻¹Λ^pull ẑ_c, not ẑ_c. With rates spread from 1 s to 3 days, two extreme coordinates coupled at ω ≈ √(λ_max λ_min) amplify it: CCEM1 finds ‖z*‖ ≈ 255‖ẑ_c‖. My private check (a) on 300 draws, about a third of them adversarial pairs, finds up to 80 at floor none and 3.8 at floor 1 per hour. EM5's sentence "relaxation toward ẑ_c, bounded independently of κ" held only under "only fades".

**The repair (where-list; no display token):** a_c = π_pull (Λ̂_c − ϖS_c)ẑ_c. The clock's flow on an absence step is then

  dz/dκ = (ϖS_c − Λ^pull)(z − π_pull ẑ_c) − r_min z.

**The fixed point in every cell.** Write M = Λ^pull − ϖS_c. Its symmetric part is Λ^pull ⪰ 0, so M is accretive.

| Pull | Floor | Absence flow | z* | ‖z*‖ | What the absence does to what she held |
|---|---|---|---|---|---|
| on | none | moves | ẑ_c | = ‖ẑ_c‖ | spirals into ẑ_c at the pull's rates |
| on | none | only fades | ẑ_c | = ‖ẑ_c‖ | each coordinate relaxes monotonically to ẑ_c |
| on | > 0 | moves | (r_min I + M)⁻¹Mẑ_c = (I + r_min M⁻¹)⁻¹ẑ_c | ≤ ‖ẑ_c‖ (the resolvent of an accretive operator has norm ≤ 1) | spirals in at rates ≥ r_min + λ̂_min |
| on | > 0 | only fades | per coordinate λ̂_i ẑ_i/(r_min + λ̂_i) | ≤ ‖ẑ_c‖ | relaxes monotonically |
| off | none | moves | — (centre 0) | — | rotates about the origin, norm preserved (no relaxation; "moves" only) |
| off | none | only fades | — | — | **the identity**: held unchanged across the absence |
| off | > 0 | moves | 0 | 0 | rotates and fades to the origin at rate r_min |
| off | > 0 | only fades | 0 | 0 | fades to the origin at rate r_min |

- **Private check (a)** (/tmp/claude-0/EN5/chk.py; not evidence): max ‖z*‖/‖ẑ_c‖ = 1.000 in every cell, against EM5's 80.5 at (pull on, floor none, moves) and 3.78 at (pull on, floor > 0, moves).
- **The trajectory is bounded too, not only the end point.** z(κ) − z* = e^{κA_c}(z₀ − z*), with sym(A_c) = −r_min I − Λ^pull ⪯ 0. So ‖z(κ)‖ ≤ ‖z₀‖ + 2‖ẑ_c‖ for every κ, cell and absence length. Private check: max ratio 0.70 over 200 draws × 4 lengths.
- **Under every floor > 0, what she held is forgotten at least at the floor's rate:** ‖z(κ) − z*‖ ≤ e^{−r_min κ}‖z₀ − z*‖, and z* does not depend on z₀. So the floor's meaning ("nothing she holds is permanent") holds in all four of its cells, with the destination at or inside the rest point.

**Why the pull gates the centre as well as the rate.** CCEM1's form, taken literally at pull off, keeps a_c = −ϖS_c ẑ_c ≠ 0 under "moves". The learned point ẑ_c would then be the centre of rotation even with the pull off. Multiplying the whole write by π_pull keeps EM5's statement ("pull off: a_c = 0") and CCEM1's bound together. With it, "pull off" means that no learned rest point plays any part in an absence, which is the row's plain reading. Nothing is chosen. Both cells are as the harness draws them: pull off only with floor none, and the cell (pull off, floor > 0) defined here, not drawn (CCEM3 m5; a context note only, §14).

**P7 restated (the gap gradient's bound).** The augmented exponential of κÃ_c is [[e^{sκA}, (I − e^{sκA})π_pull ẑ_c], [0, 1]]. Its operator norm is ≤ 1 + 2‖ẑ_c‖, and ‖e^{sκÃ}(z, 1)‖ ≤ ‖(z, 1)‖(1 + 2‖ẑ_c‖). By the Fréchet integral, the gradient from one absence sub-step under `through` with w(κ) satisfies

  ‖∂L/∂(A_c, a_c)‖ ≤ min(κ, κ₀) ‖ḡ‖ ‖(z_{t−1}, 1)‖ (1 + 2‖ẑ_c‖)²,

in every cell and for every absence length.
- This file's derivation gives (1 + 2‖ẑ_c‖)². CCEM1's (1 + ‖ẑ_c‖)² would need ‖I − e^{sκA}‖ ≤ 1, which a rotation does not give.
- `path.gap_grad_bound` uses the looser constant.
- Private check chk2.py: max (weighted gradient)/bound = 0.27 over 60 draws × κ ∈ {10 s, 10 min, 1 h, 1 day}.

**Tests:**
- `path.fixed_point`: z* against an fp64 solve, all eight cells, ‖z*‖ ≤ ‖ẑ_c‖(1 + 10⁻⁶);
- `path.pull_off_no_centre`: at π_pull = 0, a_c is exactly 0 and ẑ_c receives no gradient from any step;
- `path.only_fades_identity`: at pull off and floor none, the absence step under "only fades" is the identity bit for bit;
- `path.gap_grad_bound`.

---

## 2. The lived change: its length, written last; the saturation stated (CCEM1 EM5-m1 and R8; found here)

**The defect CCEM1 found.** EM5's ordering made the signed write linear, but the lived-change channel wrote inside the exact monotone flow: φ₁(−qλ_q)q·a_q = ((1 − e^{−qλ_q})/λ_q)a_q. **That write saturates at a_q/λ_q.** At λ_q = 0.7, every moment with q ≳ 5 writes the same 1.43 (private check (b): 1.421, 1.429, 1.429, 1.429, 1.429 at moment scale c = 1, 4, 16, 64, 256). So EM5's sentence "at `off` no learned rate and no cap acts on a moment's own write" was false for this channel.

**A second defect, found here: the squared lived change depends on how finely a moment is sampled.**
- One increment d, split into k equal frames, gives Σq = ‖d‖²/k under EM5's square, but ‖d‖ under the norm. Private check (c): 10.65, 5.32, 2.66, 1.06 at k = 1, 2, 4, 10 against a constant 3.26.
- So forgetting per lived change under the square depended on the frame rate, and on whether `hold` delivers a missed stretch in one lump. That contradicts E1, by which time enters only through c and validity time.
- The square also made a moment's generator norm grow quadratically with its size, which is what drove EM5's s, and so the fp64 route share (CCEM2 objection 1). The length is the path's 1-variation: refinement-consistent for straight segments, and homogeneous of degree 1.

**The repair, in two tokens' worth of change (+5 net).**
1. **q = ‖W_q u‖ (the path's length in the W_q metric)**, written exactly, with a zero subgradient at zero.
2. **The lived change's write moves after the rotation** (CCEM1's first repair), beside the signed write: g^{𝒮∪𝒬}. Its dissipation, −q diag(λ_q), stays inside the exact flow, so it still displaces older content.

The split is principled, not ad hoc:
- **channels that measure time** (clock, validity times, boundary) write inside the exact flow, because their writes are relaxations and transfers whose exactness carries the fixed-point and gap statements;
- **channels that measure the moment** (its signed movement and its amount) write last, each exactly linear in its own increment.

**The saturation, stated after the repair (the slot's item).**
- **On the moment's own writes: none, at any level.** The lived-change write is q·a_q = ‖W_q u‖a_q, so it scales by c when the moment scales by c > 0. Private check (b): 2.73, 10.91, 43.66, 174.6, 698.5 at c = 1, 4, 16, 64, 256.
- **What saturates is the displacement of older content,** and that is a bound from below, not a cap on the moment. The monotone factor multiplies older content by at most e^{−λ_q q} per coordinate. As q grows, older content goes to 0: displacement saturates at total. §3 gives this as the G5 line.
- **The old form, kept as a test path only:** `q_form = sq` with `q_write = inside` (`nest.em5`, EM5 bit for bit). It is never an arm, because choosing between the forms by loss would choose how one moment counts, which is the singular-evening row's question (the same rule as EM5's `step_order`).

**What it costs.** Nothing measurable: two fewer entries in the augmented write, and one 2 × H × n add.
- The q channel's skew part (in A_q) still turns content inside the monotone factor.
- P3′ (retrace) is unchanged: q ≥ 0 never retraces.

**Tests:**
- `path.off_linear`, now on both moment writes: the signed write and the lived-change write, scaled moments c ∈ {1, 4, 16, 64}, linear to 10⁻⁶;
- `path.q_refinement`: one increment split into k ∈ {1, 2, 4, 10} frames gives the same Σq to 10⁻⁶;
- `path.q_grad_zero`: a finite gradient at u = 0;
- `nest.em5`.

---

## 3. The G5 displacement line, and its bite (CCEM3 m2)

**What bounds one moment, per singular-evening level.** The moment's own writes are linear at every level (§2). The one effect a moment's size has on older content is displacement through the monotone factor. By the logarithmic-norm bound (from memory),

  ‖e^{G^𝓜}x‖ ≥ e^{−max_i (Σ_{k∈𝓜} ΔX^k λ_{k,i})}‖x‖,

and on a frame the lived change dominates the sum.

**The G5 line, printed beside the singular-evening row:**

| Level | What bounds one moment's displacement of older content | Bound per frame on older content's shrink |
|---|---|---|
| `off` | nothing | none: one moment can displace all older content |
| `learned` | nothing (ν ∈ (0, 1) is a gain read from z_{t−1}, not a bound) | none |
| `dilute` ℓ ∈ {8, 4, 2} | the clip on u | ‖u^p‖ ≤ ℓ‖ŝ^{f,p}_{t−1}‖ ⇒ q^p ≤ ‖w^p_q‖_∞ ℓ‖ŝ^{f,p}_{t−1}‖ ⇒ older content keeps ≥ exp(−r_max Σ_p ‖w^p_q‖_∞ ℓ‖ŝ^{f,p}_{t−1}‖) of its size, with r_max = 20 the generator cap. The factor is learned (w_q) and fixed per checkpoint, and printed per level |

- Under the square of EM5 the dilute bound would have been quadratic in ℓ. Under the length it is linear in ℓ, so the three dilute levels are spaced as their names say.
- **The displacement bite (log, decides nothing):** the share of lived frames on which some head's coordinate loses more than half its size (min_i e^{−λ_{q,i} q} < ½), and the share where it loses more than 99.9 %. Both are per level.
  - Two denominators: all lived frames, and **the moments the harness's keep statistic flags** (CCEM3 ruling 12's denominator for every bound at "off"). Under the strong form that statistic reads her channels plus his surprise through her body map (D19).
  - The path family standalone has no keep side. The flag is used only as the denominator, labelled "denominator only; not a keep criterion of this family".
- **Label, beside the row:** "at off and learned, one moment's lived change displaces older content without bound; at dilute ℓ the clip bounds it as printed; the moment's own writes are linear at every level."

---

## 4. The exponential: accuracy, the fp64 price on home cards, the capped route share (CCEM2 objections 1–2; CCEM1 m3)

### 4.1 Accuracy
- **The truncation bound,** 2^s(¼)^{m+1}/(m+1)! · e^{¼}, from memory:
  - fp32 at m = 8: 1.1·10⁻¹⁰ at s = 3, 8.6·10⁻¹⁰ at s = 6, 3.5·10⁻⁹ at s = 8, all below fp32 rounding;
  - fp64 at m = 12: 3.3·10⁻⁹ at s = 30 (CCEM1 m3b's correction of EM5's 2.6·10⁻⁹, which omitted e^{¼}) and 1.3·10⁻⁸ at s = 32.
- **fp32 rounding in the squaring,** private check (d), on skew G with ‖G‖₁ = 2^s/4:

  | s | 3 | 4 | 6 | 8 | 10 | 12 |
  |---|---|---|---|---|---|---|
  | orthogonality defect | 1.7·10⁻⁶ | 6.1·10⁻⁶ | 1.1·10⁻⁵ | 3.1·10⁻⁵ | 8.3·10⁻⁵ | 3.3·10⁻⁴ |
  | distance to expm | 8.0·10⁻⁷ | 2.9·10⁻⁶ | 5.5·10⁻⁶ | 8.8·10⁻⁶ | 2.7·10⁻⁵ | 1.7·10⁻⁴ |

- **The fp32 path therefore runs to s ≤ 8** (‖G‖₁ ≤ 64). EM5 stopped at 3 and CCEM2 proposed 6. At 8 the direction error stays below 10⁻⁵ per frame, the guard removes the norm growth, and the frames between 6 and 8 are the ones that would otherwise dominate the fp64 bill.
- `path.contraction_fp32` is restated: the per-frame guard bite ≤ 2^s·1.2·10⁻⁷ (≤ 3.1·10⁻⁵ at s = 8), and the bite accumulated over a 600-frame chunk ≤ 10⁻⁴ relative. Both are logged per bucket.

### 4.2 The fp64 price on the home card, and the cap
- **Why the price changes.** EM5 booked fp64 at data-centre rates. On GA102 and AD102, fp64 runs at 1/64 of fp32, against 1/2 on an A100, so κ_fp64 ≈ 7–17 against the fp32 κ of 1.3–2.0 (CCEM2).
- **The model** (arithmetic, not a measurement). Exponentials are f_exp ≈ 0.60–0.75 of the path family's step time on the fp32 path (forward, recompute and backward). On the same card, a routed frame's exponential costs ρ times an fp32 frame's:
  - ρ_home = 30–100: degree 12 plus up to 16 squarings, against 8 plus 3, times the 1/64 rate at the small-matrix efficiencies; this is CCEM2's figure;
  - ρ_dc = 3–5.

  Home time on exponential blocks is then multiplied by

  M(p) = 1 + f_exp [p(ρ − 1) + g + b],

  where:
  - p is the route share;
  - g is the absence sub-steps under "moves": about one per interaction of 1,600–2,800 frames, half the lives, about 0.03 % of steps at s ≤ 32, so g = 0.02–0.06 home and ≤ 0.002 data-centre;
  - b is the extra squarings of the fp32 buckets 6 and 8 against EM5's s = 3, b = 0–0.05.

  | Route share p | Home M (κ-independent) | Data-centre M |
  |---|---|---|
  | 0.10 % | 1.03–1.16 | 1.00–1.04 |
  | 0.25 % | 1.06–1.27 | 1.00–1.05 |
  | **0.50 % (the cap)** | **1.10–1.45** | **1.01–1.05** |
  | 1 % (not allowed without repricing) | 1.17–1.82 | 1.01–1.06 |
  | 2 % (CCEM2's proposed trigger) | 1.31–2.56 | 1.02–1.07 |

- **The cap: 0.5 % of frame-steps** (engineering, fixed before any run; it chooses no arm).
  - **Phase 0** measures ρ̂_home on the real card (`perf.card_timing_fp64`: one fp64 segment bucket against one fp32 bucket on the real iterator). The share itself is about 0 at initialisation (skew 10⁻⁴), so phase 0 cannot measure it (CCEM2).
  - **The gate** measures p̂ over every frame-step of each gate run (`expm.route_share`). If p̂ > 0.5 %, the full runs do not start until the family is repriced with M(p̂) and ρ̂, and the log names the run. The operator's run order then decides; nothing in the operation changes.
  - **Full runs** are monitored: if the share over the last 10⁴ steps exceeds 0.5 %, the run checkpoints and stops for repricing (`expm.route_monitor`).
  - Between 0.25 % and 0.5 % the budget is read at the cap row.
- **Why the cap is reachable without touching a moment.** The two repairs above lower the share at its source:
  - the lived change now grows linearly, not quadratically, in a moment's size;
  - the fp32 path now covers ‖G‖₁ ≤ 64.

  The frames that remain routed are those whose signed and lived-change generators together exceed 64 in 1-norm within 100 ms. **No cap is put on a moment to meet the share;** the singular-evening row is untouched.

### 4.3 The bucket, overflow, and the closed absence step
- **The segment bucket (CCEM2 objection 2).** The exponentials of a 50-frame segment are computed batched (B = 64, so 3,200 frame-steps). The frames with s > 8 go to one fp64 call of fixed capacity K = 32 frame-steps, padded.
  - Poisson overflow P(> 32): 3·10⁻¹¹ at 0.25 %, 1.3·10⁻⁴ at the cap (private check (g)).
  - Overflow spills to a second padded K-call, logged per segment (`expm.spill`). It is never dropped and never computed in fp32.
  - Memory: ≈ 0.06 GB per call.
- **The absence step under "only fades" in closed form.** There, ϖ = 0, so G = −κΛ_c is diagonal and g = κπ_pull Λ̂_c ẑ_c. The augmented exponential is exactly z_i ← z*_i + e^{−κλ_i}(z_i − z*_i), computed in fp32 with `expm1`. `path.only_fades_closed` checks it against the fp64 general path to 10⁻⁶ relative. This removes half of the absence steps from fp64 at no change to the operation.
- **The absence step under "moves"** always runs in fp64, at s ≤ 32.

---

## 5. The running scale: born at the population RMS, printed beside the floor (CCEM2 objection 3, serious; CCEM1 m2; CCEM3 ruling 10 and m3)

**The defect.** EM5 never stated ŝ at a life's birth. From a floor of 10⁻⁶, the clipped update raises ŝ² by at most a factor 1 + 3(1 − β) per frame. That is ŝ growing by 1.00017 per frame, so ≈ 80,000 frames, about 2.2 hours of lived frames, to reach 1 (private check (e)). CCEM2's 66 minutes counts the factor on ŝ² as if it were on ŝ, so the defect is worse than stated. Meanwhile z ⊘ ŝ explodes in the first hours of every life.

**The repair.** ŝ²_birth = ŝ²_pop, a no-gradient buffer (where-list, line (3)).
- It is the population RMS of z per seat and head over training steps' lived frames, updated after each optimiser step, read at the next step's births, and frozen live.
- At initialisation it tracks z's own tiny scale, so the first reads are of order 1 from the first step.
- It is never computed from validation or test streams.
- **Tests:**
  - `path.s_birth`: at every reset, ŝ equals the checkpoint's ŝ_pop bit for bit;
  - `path.s_birth_ratio`: the median ‖z ⊘ ŝ‖ over a life's first 600 frames is within a factor 4 of its median over later frames, an alive check logged per checkpoint;
  - `guard.no_scale_override` is extended to ŝ_pop, which has no public setter.

**Beside the floor row: half-life and visibility window** (CCEM3 ruling 10: beside, not a level, a sub-row or a second floor; CCEM1 m2).
- **The half-life on ŝ²** is 10 minutes of lived frames, pre-registered.
- **The worst-case visibility window.** A uniform fade e^{−F} is fully undone in the read only if almost nothing new is written. Then ŝ² must fall by e^{−2F}, which takes 2F/ln 2 half-lives. CCEM1's log₂(e^{F}) counted the half-life on ŝ.

  | Floor level, absence | Fade F | Worst-case window (lived) |
  |---|---|---|
  | 1 per week, 1 day | 0.14 | 4 min |
  | 1 per day, 1 day | 1.0 | 29 min |
  | 1 per hour, 1 hour | 1.0 | 29 min |
  | 1 per hour, 1 day | 24 | 11.5 h |

  These columns are printed beside each floor level's half-life, one-month and one-year columns.
- **Diagnostics** (CCEM3's repair, diagnostic only):
  - `path.floor_visible` at the first read after return, as in EM5, and also at 10 and 60 lived minutes after return, on every checkpoint;
  - one **gate-scale contrast at a 1-hour scale half-life**, reported beside the row and never adopted (+1.2 data-centre GPU-h, §13).
- **Label** (CCEM3 m3), beside the singular-evening row: "the read scale adapts to large held content over its half-life; it does not shrink one moment against other held content." At "off" a singular moment keeps its share of z, and only z's weight against the context returns to usual.

---

## 6. Identities (private checks in /tmp/claude-0/EN5/chk.py and chk2.py; numpy and scipy; not evidence)

- **P0″. (2) is exact on a lifted rectilinear path:** the monotone channels with their time writes, then a transport copy of each signed channel, then a write copy of each signed and each lived-change channel (Lie–Trotter read as a path; from memory). Chen's identity holds in the affine group (P1′, unchanged).
- **P2″. Stable for every path.** e^{G^𝒮} is orthogonal and e^{G^𝓜} has μ₂ ≤ 0. So ‖z_t‖ ≤ ‖z_{t−1}‖ + ‖φ₁(G^𝓜)g^{𝓜∖𝒬}‖ + ‖g^𝒮‖ + ‖g^𝒬‖. On absence steps ‖z‖ ≤ ‖z₀‖ + 2‖ẑ_c‖ in every cell (§1). With bounded inputs z is bounded at every level of every row (λ_min on validity time).
- **P3′.** The transport retraces exactly; the write retraces to second order (EM5). The lived change never retraces.
- **P4.** Order matters (non-commuting generators).
- **P5′.** Blind and stopped, as in EM5: at Δt_blind = 0 the absence step is the identity.
- **P6.** No signature is stored.
- **P7′.** The gap gradient's bound, with constant (1 + 2‖ẑ_c‖)² (§1).
- **P8 (new). Homogeneity of the moment's writes.** For c > 0, both g^𝒮 and g^𝒬 are exactly c times their values at u (‖W_q cu‖ = c‖W_q u‖).
- **P9 (new). Refinement.** For a straight increment split into k frames with no time elapsing between them, Σq is unchanged. So forgetting per lived change does not depend on the sampling rate along straight segments. On curved paths, a finer sampling measures a longer path, as path length should.

---

## 7. Elapsed time under the synthetic gap law (EM5 §4 holds; changes only)

- **The data fact and G1, unchanged.** Gaps are drawn independently of the recordings: 0 with p = 0.1, else log-uniform on [10 s, 1 day]. The population-optimal forecast after a boundary does not depend on Δ. The label printed in every table, the `through` label and "absence clock trained at raw only" are kept.
- **E2′, restated with the new clock write.** At floor "none", flatness on the support means carried content sits where the clock acts as the stopped clock does. Under the pull, the clock relaxes toward ẑ_c, so a flat optimum also pushes ẑ_c toward the support's centre, or the pull's rates toward the slow end. Which of the two happens is placement, printed per cell (ρ and ‖ẑ_c‖ per head). At floor > 0 the floor's cost is visible at the read and printed, as in EM5.
- **E3, E4 unchanged.** Under `through`, gaps push Â_c toward having carried content in its kernel. The boundary transfer is identifiable.
- **`gap_grad`** is a run-level arm: both checkpoints kept, settable live by checkpoint, no default, never adopted, `guard.gapgrad_no_select`. It sets no value of `own.time`. v9's `own.gap_grad_runlevel` applies to full runs only, and gate runs draw it ½ per life with the gate label (CCEM2 item 12).
- **The absence flow**, both values, drawn ½ per life, settable live, no default. It reads v9's existing absence-flow code slot, the chain's (CCEM2 item 8: not `gap_rates`). The sentence printed beside it: "only fades relaxes each coordinate toward its rest point at the floor and pull rates; at pull off and floor none it holds what she carries unchanged across the absence; it is not the stopped clock in general."
- **The table of what can and cannot be learned:** EM5 §4.6 verbatim.
- **Diagnostics:** EM5's, plus ‖ẑ_c‖ per head, the fixed-point norm ‖z*‖ per cell, the route share per bucket, the spill count, the displacement bite (§3), and the scale's birth ratio (§5).

---

## 8. Training data and objective

- **Data:** the Seamless Interaction train split through the harness loader.
  - Both people's 100-ms frames, 65 live channels each: `face_bs` 52, `head_deg` 3, `voice` 9 in VOICE_COLS order, and log(1 + `stt_word_emits`).
  - `face_present`, the frame's Δt and gap flags, and a life's reset.
  - Lives of 4–40 chained interactions with the harness's synthetic gaps.
  - Chunks of L = 600 frames (1,200 in the long run), with state carried across chunks and reset only at a life's birth, where ŝ is reset to ŝ_pop.
  - Validation and test on the harness split, with `eval_disjoint` for the final evaluation. Similar real dyadic data enters only through the same feature pipeline, and none is booked. **No data was opened.**
- **Input validity:** every channel passes `inputs.clean` before (1).
  - Invalid inputs (NaN pitch in unvoiced frames, a missing voice block, face zeros with `face_present` = 0) give v = 0: the increment is 0 (`cut`) or held (`hold`), and the validity-time clock does not advance.
  - `where` precedes every `.double()` on fp64 paths (the routed frames, the spill call, absence steps under "moves").
  - `data.nan_free` runs on every fp64 path and on the closed-form absence step.
  - The norm in q has a zero subgradient at zero.
  - ŝ is floored, so no division is by zero.
  - A device-side `_assert_async(isfinite(z))` runs every 1,000 steps.
- **Objective: the harness's L_total, unchanged.**
  - The Gaussian negative log-likelihood of both people's future features over the seven bins to 60 s, with (μ, σ²) from (3); β_VIB · KL; and the K4 terms (shares 0.4, 0.2, 0.4; the word clause at factor 1; (iii)'s two labelled forms). **Nothing else.**
  - **No term rewards his expressions;** his features are forecast targets scored like hers.
  - Every generator, λ, ẑ_c, w_q and Ã_b is trained by the same likelihood. ŝ_pop is a statistic, not a parameter.
- **Why this objective makes the state carry what the Principles ask:**
  - Beyond the context window, the only route from earlier in a life to a forecast now is z. A direction of z is paid for only if what the path wrote there predicts both people later.
  - That gives ordered cross-person structure (non-commuting generators); fading per amount of change (now refinement-consistent) and per observed time; and carry across boundaries.
  - Principle 2: nothing is named. Valence and arousal, if read, are probes on z, and none is built.
  - Principle 3: the strong form at `path_other = inverse` with v9's W3′ context, so his path enters only through her body map.
  - Principle 6: nothing is maximised. Principle 10: one objective, one operation.
- **Learned, not derived.** The ordering inside a frame, the split between time and moment writes, the sign rule, the centred clock write and the two-step gap are structure: what kind of state and step this is, as attention's softmax is. None states a behaviour. Every rate, rotation, rest point, transfer and the lived-change metric W_q is learned.

---

## 9. Shapes, parameters, cost, memory

- **State:** z [B, 2 seats, 8, 32] fp32; ŝ² [B, 2, 8] fp32 (no gradient); ȳ [B, 2, 65] (`hold` only).
- **Buffers:** ŝ²_pop [2, 8] (no gradient; per checkpoint); the ‖A_k‖₁, ‖a_k‖₁ table, recomputed per parameter update.
- **Parameters:**

  | Part | Count |
  |---|---|
  | skew parts, 46 × 8 × 496 | 182,528 |
  | λ (14 monotone channels) | 3,584 |
  | a_k on 45 channels and ẑ_c | 11,776 |
  | P | ≈ 2,100 (1,550 under `inverse`) |
  | W_q | 32 |
  | ν's head | 256 |
  | z₀ | 256 |
  | **Path core** | **≈ 0.20 M** |
  | Read side (context MLP, Π, VIB, decoder) | ≈ 0.85–1.0 M |
  | **Total** | **≈ 1.05–1.2 M** |

  H = 10 is used for the matched comparison with the chain's 1.26 M.
- **Cost per frame** (live, B = 1, both seats, multiply-adds):

  | Item | Multiply-adds |
  |---|---|
  | generator assembly | ≈ 0.80 M |
  | exponentials at the s ≤ 3 bucket | ≈ 12.1 M |
  | exponentials at buckets 6 and 8 | ≈ 14.3 M and 15.8 M |
  | application and guard | 0.05 M |
  | s per factor | 0.02 M |
  | context and decoder | ≈ 2–4 M |
  | **Total** | **≈ 15–20 M**, about 0.3–0.4 GFLOP/s at 10 Hz |

  A gap under "moves" adds one fp64 absence sub-step (≈ 21 M per seat pair). Under "only fades" it adds a diagonal closed form (negligible). The boundary sub-step is routed by s.
- **Training memory** (B = 64, L = 600, both seats; arithmetic from shapes, not measured):
  - recomputed Taylor and doubling intermediates ≈ 5.0–5.6 GB at 50-frame segments (bucket 8 adds about 10 %);
  - context and decoder ≈ 4–6 GB;
  - the fp64 segment bucket and one spill call ≈ 0.12 GB.

  **Allocated ≈ 9.6–12.8 GB, reserved ≈ 10.6–14.8 GB.** A 24-GB card keeps **≥ 7.7 GiB reserved headroom with a display**, against the 1.8 GiB rule; the long run adds ≈ 1 GB. v9's `mem.reserved` forces one gap step under "moves", one routed frame and one spill call inside the measured segment, with `expandable_segments` set.
- **Live memory:** under 4 KB per partner per checkpoint.

---

## 10. Forward pass (28 lines, comments included)

```python
# B streams; seats r in {0 her, 1 him}; H=8 heads, n=32; D=46 channels: S = 32 signed; M = 14 monotone, Q = 2 lived changes in M
def path_step(inp, st, W, cfg, u):                                    # one frame, or one gap sub-step (absence | boundary)
    st = tree_where(inp.reset, W.birth_state(), st); z, ybar, s2 = st   # birth: z0, and s2 = W.s2_pop (no-grad buffer)
    f, v = inputs.clean(inp.raw, inp.face_present, W.pop)                # NaN f0 / absent face -> v = 0, never a value
    phi = stack([f[:, 0], W.R(f[:, 1]) if cfg.path_other == 'inverse' else f[:, 1]], 1)   # R frozen, detached, hash-checked
    dy, ybar = W.increments(phi, v, ybar, inp, cfg.reentry)              # hold: (1)'s forward fill; cut: observed pieces only
    eta = W.k4_factor(u, cfg)                                            # 1 on own; k4_write per his group; words at 1
    uu = eta.feat * W.nu(W.P(dy), z, W.fscale_prev, u, cfg)              # off: identity | learned: gain(z_{t-1}) | dilute: clip(l*s_{t-1})
    q = W.pathlen(W.wq * uu)                                             # lived change = path length per person (exact norm, 0-subgrad at 0)
    vt = eta.grp * inp.vbar * inp.delta                                  # validity time per group; 0 on gap sub-steps
    dc = where(inp.absence, W.kappa(inp.Delta, u, cfg), inp.delta * (1 - inp.boundary))  # absence_clock row; blind: Dt_blind
    dX = cat([uu.flatten(-2), q, vt, dc[..., None], inp.boundary[..., None]], -1)       # [B,2,46], line (1)
    fade = inp.absence & (W.absence_flow(u) == 'only_fades')             # varpi: clock skew off on absence sub-steps
    A, a = W.generators(u, cfg, fade, w_gap=W.gap_w(inp.Delta) * inp.absence)   # a_c = pi_pull (Lhat_c - varpi S_c) zhat_c
    GM, gM = W.combine(dX, A, a, W.M, write=W.M_minus_Q)                # exact flow: all monotone generators, time writes only
    GS, gSQ = W.combine(dX, A, a, W.S, write=W.S_or_Q)                  # (G*, g*) = sum_k dX_k (A_k, a_k); moment writes
    sM, sS = W.s_of(dX, W.norm1_aug), W.s_of(dX, W.norm1)               # ceil(log2(4 sum|dX_k| max(|A_k|_1,|a_k|_1))), per factor
    E, w = route_aug(GM, gM, sM, closed=fade)                            # only fades: diagonal closed form; s<=8 fp32 {3,6,8}; else fp64 bucket
    Qr = route_skew(GS, sS)                                              # the movement's rotation (identity on gap sub-steps)
    h = (Qr @ (E @ z[..., None]))[..., 0]                                # homogeneous image
    h = h * (z.norm(dim=-1, keepdim=True) / h.norm(dim=-1, keepdim=True).clamp_min(1e-30)).clamp(max=1).detach()  # guard
    z1 = h + (Qr @ w[..., None])[..., 0] + gSQ                           # the moment writes last, linear in its increments: (2)
    z1 = z1 * W.blind_floor(inp, u, cfg)                                 # blind only: e^{-r_min Delta_real}; else 1
    c = W.context(f, v, inp, u, cfg)                                     # harness context; strong form: v9's W3' (per target)
    mu, var = W.read(z1 / s2.sqrt()[..., None], c, u, inp.tau_emb)       # line (3): scale from t-1
    s2 = where(inp.absence | inp.boundary, s2, W.runscale(s2, z1))       # clipped update after the read; frozen on gaps
    return (mu, var), (z1, ybar, s2)
# after each optimiser step (no grad): W.s2_pop.lerp_(mean over the step's lived frames of |z_h|^2/n, 1 - 0.5**(1/200))
```

- **Batching:** B = 64 streams × L = 600 frames, in 50-frame segments. The exponentials are batched per segment and bucket, then applied sequentially. Frames with s > 8 go to one fp64 segment call (K = 32, padded) plus a logged spill call. Absence sub-steps under "moves" go to fp64 at s ≤ 32; under "only fades" they use the closed form.
- **Recipe:**
  - AdamW with the harness's schedule.
  - bf16 only inside the context MLP. z, ŝ, the generators and the exponentials are fp32 (fp64 where routed), with TF32 off.
  - The harness's global clipping is applied after the w(κ) weighting.
  - Operator rows are drawn per stream as the harness draws them: the absence flow ½ per life, `gap_grad` per full run.
  - The route-share monitor runs throughout.

---

## 11. Comparison with existing operations (Rule 5)

**Diagonal and selective SSMs (S4, S4D, S5, LRU, Mamba).** Each is a linear CDE whose transition is driven by time or by a learned per-token step Δ_t, with commuting generators and an additive input. Against them, this operation has:
- (i) both people's movements drive the transition itself, so who moved first is held in one layer (P4);
- (ii) dissipation only on monotone channels, so the state is a contraction for every signed path (P2″);
- (iii) **new in EN5: forgetting per amount of change measured as path length, which is refinement-consistent (P9).** Mamba's Δ_t = softplus(Wx_t) is chosen per token, so the total forgetting over a stretch changes when the stretch is sampled twice as finely. Here it does not, along straight segments;
- (iv) a write exactly linear in each of the moment's measures, by ordering rather than by a cap (P8). An SSM's discretised input φ₁(Δ_tA)Δ_tB is shaped by its own step;
- (v) missingness handled natively;
- (vi) a gap as two typed steps, one at the operator's place, with a bounded fixed point in every cell.

What SSMs have that this lacks: a diagonal-cost scan. Here applying a step costs 33² per frame and an exponential costs 33³.

**Attention (KV cache).** It keeps every moment, decides nothing about persistence, and grows with the record. Elapsed time enters through positional encodings. Rough Transformers are the nearest attention form. This state is fixed-size and reparametrisation-invariant across holds, and now also across refinement of the amount of change. Its only door for absence length is a named channel.

**Linear attention, fast weights, DeltaNet / gated DeltaNet.** These are linear CDEs on a matrix state driven by keys, and DeltaNet's transport is a projection. Here the transport is rotation minus dissipation in a Lie group, driven by increments: nothing is erased by a new key, only displaced by the amount of change (CCEM1's expressivity note).

**Gated cells (LSTM, GRU).** They are nonlinear in the state and not invariant to sampling. Gaps need GRU-D-style decays with Δt as an input, which G1 makes unidentifiable. No gate here reads the state, so the state is linear in z for every path, and stable.

**Memory networks (NTM, DNC).** They have addressable slots and allocation; the path state has neither. J-p1 hosts the path state as the address of v9's map.

**The chain (v9).** A CDE driven by the clock alone, with context-decided Metzler rates and an additive write after transport. J-p2 gives the chain lived time while keeping positivity.

**What is original, and what is not.**
- Not original: linear CDEs, developments, rectilinear interpolation, splitting, p-variation, scaling and squaring.
- New as far as I know:
  - the typed time channels;
  - the split of writes into time writes inside the exact flow and moment writes after it, which makes every measure of a moment write in proportion;
  - path length as the dissipating control of a learned CDE, chosen for refinement-consistency;
  - a clock write centred on a learned rest point and gated by the pull, with its fixed point inside that point in every cell;
  - a read normaliser that is born at the population scale, keeps uniform fades visible, and is blind to the present moment.

---

## 12. How it sits beside and inside v9

**Beside (the primary form):** `family = path` in the harness: three lines, the same inputs, loss, rows and tables as every entrant, compared with the chain's lean set and the SSM baselines.

### 12.1 Interface items for v9 (EN1's to accept or refuse; none changes a v9 line)

Each item reconciles EM1's H5 with this file. CCEM2 item 11 asks that v9 take EM5's forms. This file's forms supersede EM5's.

| # | Item | What v9 provides (replacing v8's H5 text) | Fallback if refused | Test |
|---|---|---|---|---|
| I1 | `expm_fixed(metzler=False)`, `expm_aug`, with s per factor from Σ\|ΔX^k\| max(‖A_k‖₁, ‖a_k‖₁) | **fp32 compiled buckets {3, 6, 8}; fp64 segment bucket at s > 8 with s ∈ {16, 32}, degree 12**, replacing v8's {3, 6, 10} | the family's `path/expm.py` against v9's fp64 bucket | `expm.nonmetzler` (scipy at 0.1 s, at ‖G‖₁ = 64, at one day); `path.contraction_fp32` per bucket |
| I2 | the fp64 segment bucket accepts routed frames (K = 32 per 3,200 frame-steps, padded) and a logged **spill call** | `expm.route_share`, `expm.route_monitor`, `expm.spill`; the **0.5 % cap** as a gate prerequisite of the path group | a second bucket inside the family | `mem.reserved` forces one routed frame and one spill |
| I3 | the gap split into absence and boundary sub-steps | host schedule | — | `gap.two_substeps` |
| I4 | **the closed-form absence step under "only fades"** | a diagonal branch of `expm_aug` (fp32, `expm1`) | the family's own branch | `path.only_fades_closed` (against fp64, 10⁻⁶) |
| I5 | per-group validity time from `build_channels` | ten channels | the family computes it | `path.k4_zero` |
| I6 | `gap_grad` ∈ {`through`, `stopped`} (`sg` an alias) as a run-level sub-row beside `own.time`'s first ground; `own.gap_grad_runlevel` on **full runs only**; gate runs draw ½ per life and log the label | a checkpoint key and a row in the configuration table | the family's checkpoint pair | `guard.gapgrad_no_select`; `ckpt.gapgrad_pair` |
| I7 | the absence flow read from **v9's existing absence-flow code slot** (not `gap_rates`) | the chain's slot | — | `rows.u`; `path.only_fades_diag` |
| I8 | the running normaliser with `lag = 1`, clipped update, frozen on gap sub-steps, **born at ŝ_pop** (a no-gradient buffer saved per checkpoint) | one primitive with a `birth` buffer; v9's ŝ^f can share it | the family's copy | `path.read_scale_before`, `path.read_scale_off`, `path.s_birth`, `path.s_birth_ratio` |
| I9 | the forward-identical w(κ) weight on absence sub-steps, **replacing v8's per-sub-step clip hook** | `sg_scale` | the family's autograd function | `path.gap_grad_bound` (constant (1 + 2‖ẑ_c‖)²) |
| I10 | the read takes **z ⊘ ŝ_{t−1}, replacing v8's "norm beside LN"** | — | — | `path.floor_visible` (return, +10 and +60 lived min) |
| I11 | v9's one blind definition and floor rule | v8-13 as carried | — | `gap.blind_constant`, `gap.blind_zero`, `gap.blind_floor_real_dt` |
| I12 | the strong form: `path_other = inverse` ∧ v9's W3′ (per target, EN2) on Π and on the context; under J-p1, W3′ on the map's rows, and the keep rows read D19's statistic | one function | — | `p3.her_state` (EN2's name) on the path family; `p3.path_strong` (his raw values reach neither z nor c) |
| I13 | **B.10: EL5's q_max removed** from the singular-evening row (CCEM2 item 11). The G5 line of §3 and the displacement bite are printed in its place | — | — | `rows.no_qmax` |
| I14 | `num.no_tf32`, `expandable_segments`; `perf.card_timing_fp64` in phase 0 | v9's settings | — | as v9 |

### 12.2 J-p1, `second = path` (three lines; 456 tokens on v8's line (3))

$$
\textbf{(1·p) map}\qquad M_t=W_0+\gamma_t\odot(M_{t-1}-W_0)+\sum_i\operatorname{diag}\!\Big(\beta^i_t\odot m^i_t\odot\big[y^i_t-(\bar M_t\odot A^i_t)\mathbf 1_K\big]\Big)\hat A^i_t,\qquad A^i_t=\operatorname{sparsemax}\big(W_k z^{r}_{t_i}\big)
$$

- **The lines:** v9's (1S) at S ≡ 0, with the slot address taken from the path state at the writer's birth t_i. Line (2) is EN5's step, with (1)'s `cut` form counted inside it (`hold` would be a fourth recurrence, so it is refused). Line (3) is v9's.
- **What EN5 changes here:**
  - the bounded clock fixed point keeps the address of a writer born after a long absence inside ‖ẑ_c‖ + ‖z₀‖ (§1);
  - the length form keeps the address from depending on the frame rate.
  - The address reads z through sparsemax, which is not scale-invariant, so the floor's fade reaches it directly.
- **Under the strong form,** v9's W3′ (per target) on Π and on the map's stored rows applies as for every reader (I12), and v9's keep rows read D19's statistic. The path's z holds only R-readings of him.
- `gap_grad` acts on the path's clock generator, so J-p1's full run is booked in both arms. The map's own forgets keep v9's clock.

### 12.3 J-p2, the chain on lived time (332 tokens primary; 420 with v9's momentum)

$$
\textbf{(1·ch-p) chain on lived time}\qquad U_t=\mathcal Y_\tau\Big(\underbrace{e^{-\Delta c_t\lambda}\odot e^{\sum_{j\in\mathcal M}\Delta X^{j}_t L_{j,t}}\,U_{t-1}}_{\bar U_t}+b_t\otimes\sum_i\operatorname{diag}\!\big(\varsigma^i_t\odot\beta^i_t\odot m^i_t\odot\big[y^i_t-(\bar M_t\odot A^i_t)\mathbf 1_K\big]\big)\hat A^i_t\Big),\qquad \bar M_t=W_0+\omega^{\top}\bar U_t
$$

- **Unchanged from EM5** except that the lived-change entries of ΔX are path lengths. Every ΔX^j stays ≥ 0, so the sum is still Metzler, v9's `expm_fixed` runs unchanged with its clamp, and `chainp.sparsity` holds.
- **"Off" is off here by construction:** the chain writes after transport.
- The absence flow's "only fades" is `leak_only`'s meaning, read from v9's absence-flow slot (I7). J-p2 has no `gap_grad` arm of its own. **No fp64 routing is added:** the chain's exponential is v9's Metzler path.
- **The passivity re-run** (EM5 §9.3, confirmed by CCEM1):
  - the mass storage 𝟏ᵀU is common and exact;
  - C1 holds per frozen combination (labelled: not common);
  - C3 is closed under non-negative sums, with the common quadratic storage ½‖U‖²;
  - `chaintd.passive_lived` is logged at each gate checkpoint where chain × td is hosted on lived time. "Not certified" never means "unstable", and no arm is chosen by this log.
- **J-p2 × td on v9** (CCEM1 slot): priced in §13; its memory row is v8's (≥ 4.1 GiB with a display), unchanged.
- **J-ae on lived time** (CCEM3 join 3: EM5's (1·ch-p), EM4's body with Δt^b = Δc on absence sub-steps, and the act line) is EN3's and EN4's to write. This file provides (1·ch-p) unchanged.

**Refused (unchanged):** the path state as an extra input to v9's context, which would be a fourth recurrence; path × coupling and path × chain with signed channels, where positivity breaks; EL5 × EM6, a path-addressed test-time memory. The last is not in this slot. CCEM1 judged it admissible if EM6's line (1) folds into (2), and it is left open (§18).

---

## 13. Budget (GPU-hours; private arithmetic, not evidence)

**Data-centre** means A100-80G hours. **Home** means one 24-GB card at fp32 κ = 1.3 / 1.6 / 2.0 (central 1.6), times M(p) on the exponential blocks (§4.2). κ̂_path and ρ̂_home come from phase 0, and p̂ from the gate.

| Block | Runs | Data-centre, low–high (central), at the cap | Home central at κ 1.6: p = 0.1 % / cap |
|---|---|---|---|
| Phase 0 | the tests below; `perf.card_timing` and `perf.card_timing_fp64`; `mem.reserved` (a gap step under "moves", a routed frame, a spill) | 0.6–1.2 (0.9) | 1.4 / 1.4 h |
| Gate (0.2 epoch, 1 seed, 7 runs) | main (`clocked`, `hold`, `inverse`, H matched); `blind`; `path_other = raw`; `reentry = cut`; commuting corner; no lived-change channels; H = 12; `gap_grad` ½ per life and the absence flow ½ per life (gate labels); **`expm.route_share` read here against the cap** | 5.2–13.9 (8.8) | 14.7 / 17.1 h |
| **New: scale half-life contrast** | one gate-scale run at a 1-hour half-life on ŝ², reported beside the floor row, never adopted (CCEM3) | 0.7–2.0 (1.2) | 2.1 / 2.4 h |
| **Full (1 epoch, 1 seed)** | **main at `through`; main at `stopped`** (both checkpoints kept); commuting corner; `blind` | 12.7–34.7 (22.1) | 37.0 / 43.1 h |
| Long run (L = 1,200) | main at both `gap_grad` arms | 9.5–25.7 (16.4) | 27.5 / 32.0 h |
| Evaluation | carry curves; ρ, ‖ẑ_c‖, ‖z*‖ per cell; boundary share; ‖z‖ per Δ bin; the displacement bite on both denominators; the visibility diagnostics at +10 and +60 min; every operator-row cell | 1.2–2.4 (1.8) | 2.9 / 2.9 h |
| **Lean total** | | **29.8–79.9, central 51.1** | **87 h ≈ 3.6 days / 100 h ≈ 4.2 days** (κ 1.3: 70 / 81 h; κ 2.0: 108 / 125 h; span 40–218 h) |
| **Lean without the long run** | both checkpoints, both absence-flow values, every floor level | **20.3–54.2, central 34.7** | **59 h ≈ 2.5 days / 68 h ≈ 2.8 days** (κ 1.3: 48 / 55; κ 2.0: 73 / 85; span 27–147 h) |
| Optional: Logsig-RNN baseline (Liao) | 1 full | +2.5–6.5 | +7 h |
| J-p1 (on v9's S) | 1 gate + 2 full (both `gap_grad` arms) | +11–28 (≈ 18.3) | +31 / +35 h |
| J-p2 (chain on lived time) | 1 gate + 1 full, with `chaintd.passive_lived` where × td is hosted | +5–12 (≈ 8), unchanged: no path exponentials | +13 h |

- **Against EM5** (48.5 central data-centre; 78 h home at κ 1.6): +2.6 data-centre, of which 1.2 is the scale contrast and about 1.4 the fp64 term and buckets at the cap. On the home card the difference is +9 h at a 0.1 % share and +22 h at the cap. That is the honest price of fp64 at 1/64 rate that EM5 omitted. **Had CCEM2's 2 % trigger been the cap,** the home lean would reach about 150 h central. The cap at 0.5 % and the two source repairs (§2, §4.1) are what keep the family under 4.2 days.
- **Baselines, not re-booked:** the harness's GRU, LSTM, S4D- and Mamba-style SSMs, linear attention, DeltaNet / gated DeltaNet, persistence and per-stream mean. Every baseline gets the same data, loss and operator-row draws.
- **Rule A:** `reentry`, H and the lived-change channels at gate scale, labelled. `path_other` is decided by the fidelity rule. **`gap_grad`, the absence flow, `blind`, `step_order`, `q_form`/`q_write` and the scale's half-life are never adopted.**

**Tests (new or changed; EM5's kept):**
- `path.fixed_point`, `path.pull_off_no_centre`, `path.only_fades_identity`, `path.only_fades_closed`;
- `path.off_linear` (both moment writes), `path.q_refinement`, `path.q_grad_zero`, `nest.em5`, `nest.el5`;
- `path.s_birth`, `path.s_birth_ratio`, `path.floor_visible` (+10 and +60 min);
- `path.gap_grad_bound` (restated constant);
- `path.contraction_fp32` per bucket;
- `expm.route_share`, `expm.route_monitor`, `expm.spill`, `perf.card_timing_fp64`;
- `rows.no_qmax`, `data.nan_free` on every fp64 path and the closed form;
- `chainp.sparsity`, `chaintd.passive_lived`, `guard.*` (§14).

---

## 14. Settings rows and the standing checklist (nothing decided; no default labelled as chosen)

**How the path family appears in v9's configuration table (B.10), row by row.** No level is labelled default or chosen.

| Row | Its levels (the operator's) | In the path family (EN5) | Drawn in training |
|---|---|---|---|
| **The singular evening (`innovation_bound`)** | off; learned; dilute 8, 4, 2 | `off`: ν the identity, both moment writes linear (P8); `learned`: ν = σ(w_ν·z_{t−1}); dilute: the clip at ℓŝ^f_{t−1}. **G5 line and displacement bite printed beside the row (§3);** EL5's q_max removed. Labels: the read scale adapts over its half-life and does not shrink one moment against other held content; P3′'s trace | as the harness draws it |
| `keep_singular`; the keep criterion | as v9 | **not representable** (no store). The keep-flag statistic is used only as the bite's denominator, labelled. "Scored on the dilute side and off only; never reported as the row's keep side." Under J-p1, v9's keep rows | — |
| **Any permanence floor** | none; 1 per week; 1 per day; 1 per hour | r_min in λ_c per unit of clocked time; under `blind`, on the real Δt. **Beside each level:** half-life, one-month and one-year columns; **the running scale's half-life (10 lived min on ŝ²) and the worst-case visibility window (§5)**; λ_min on non-clock channels (10⁻⁶, about a 190-hour half-life of observed time; never on the clock). In every floor > 0 cell, held content is forgotten at rate ≥ r_min (§1) | as the joint row |
| **The prior pull on means** | on; off (with floor none only, as drawn) | on: relaxation toward ẑ_c at λ̂_c; off: **a_c = 0, no learned point plays any role in an absence** (§1). Fixed point ≤ ‖ẑ_c‖ in every cell | as the joint row |
| ↳ the cell (pull off, floor > 0) | — | **defined here** (fades to the origin at r_min; under "moves" while rotating). **Not drawn by the harness.** Context note only | not drawn |
| **`own.time`, first ground** (`absence_clock` raw / warped / stopped) | the operator's | κ_u(Δ) on the absence step is the only door for absence length; label "trained at raw only; warped and stopped reached live without training" | raw |
| ↳ **`gap_grad`** (sub-row) | through; stopped | run-level; both checkpoints kept; settable live by checkpoint; **no default**; decides no `own.time` value | never drawn per life in full runs |
| ↳ **the absence flow** (sub-row of the second ground) | moves; only fades | ϖ on the clock's skew part; "only fades" in closed form, the identity at pull off and floor none; read from v9's absence-flow slot | ½ / ½ per life; settable live; no default |
| **K4 and its readings; K4b** | as v9 | η on his increments, lived change and validity time per group; the word clause at factor 1; strict readings zero his covered groups in z while his frames still condition c (K4b's conditioning only); (iii)-excluded runs (2) a second time with her channels zeroed for his rows, labelled | as v9 |
| **ϑ_N** | as v9 | **no effect** (no generator of her acts) | — |
| **`mourn.drains`, `partner_drain`, `partner_maps`** | as v9 | one joint z: a drain reaches everything lived with him (a mixed object, labelled); `partner_maps = per partner` a host-side stash; reset only at a life's birth | as v9 |
| **`omission.stings`** | as v9 | **no place:** the path writes by increment, not prediction. Standing alone only "off" is representable for feature channels (a placement fact). **Innovation-driven increments are refused in this file** (CCEM3 m4): they need a one-frame predictor inside line (1), a fourth recurrence. If ever written, they are booked as a labelled arm beside increments, with the placement "a predicted change that does not come is written by construction (on, not separable)", and never chosen by loss alone | — |
| **Erasing or overlaying; `cause_birth`; `write_depth`** | as v9 | erase only (labelled); overlay not representable; `cause_birth` no place; J-p2 inherits the chain's `write_depth` row | — |
| **`seek.forecast`** | as v9 | every route guarded and labelled "encodes no act path; broader than off": P-a (`guard.path_counterfactual`), P-b (`guard.path_dt`), P-c (`guard.no_jacobian_export`), P-d (`guard.no_altered_passes`), P-e (`guard.path_flow_counterfactual`, `guard.gapgrad_no_select`), **P-f now also covers ŝ_pop** (`guard.no_scale_override`: no public setter for ŝ or ŝ_pop). **P-g (new): the read at a substituted pull or floor cell** to compare forecasts, guarded by `guard.path_row_counterfactual` (rows come only from the operator's configuration). Plus v9's registry through R. The direct effect is computed by no part of this family | — |
| **No-place list** | — | `hostile.binds`, `bond.any`, `detach`, `letgo.operator`, L25/L27, `protest.valued`, `ache.ages`, `attn.feeds`, `disclose.valued`, K9/Q36, `send_snippets`, habit exponents, guests' templates: no config entry, slot or code path (`rows.no_place`) | — |
| **Engineering values (not operator rows)** | — | the scale's half-life (10 min, pre-registered), κ₀ = 60 s, the fp32/fp64 threshold s = 8, the route-share cap 0.5 %, K = 32, λ_min = 10⁻⁶: each fixed before any run, printed, never chosen by loss | — |
| **What reaches Claude** | — | nothing: no number from z, ŝ, ŝ_pop, a route log or a checkpoint choice enters a prompt. **No fixed text for Claude is proposed** | — |

**The standing checklist, against the EM critics' items:**
- G1 at "off" is met on both moment writes. G5 is given (§3). H1: ν reads z_{t−1}, ŝ is lagged and born at ŝ_pop, so no level reads the present moment.
- The `common` keep statistic has no reader in the standalone family, so route r10 does not arise there. Under J-p1, v9's W3′ with D19 applies.
- No objective term rewards his expressions.

---

## 15. Objection table: every EM critic's objection against EM5, with its repair and where it sits

| # | Critic | Objection | Repair | Where |
|---|---|---|---|---|
| 1 | **CCEM1 EM5-S1 (serious)** | Under "moves" the clock write's fixed point is (Λ_c − S_c)⁻¹Λ^pull ẑ_c, up to about 255‖ẑ_c‖; "relaxation toward ẑ_c" holds only under "only fades" | a_c = π_pull(Λ̂_c − ϖS_c)ẑ_c (CCEM1's form at pull on; zero at pull off). z* = ẑ_c at floor none in both flows; ‖z*‖ ≤ ‖ẑ_c‖ in all eight cells; trajectory ≤ ‖z₀‖ + 2‖ẑ_c‖; held content forgotten at ≥ r_min under any floor; `path.fixed_point`, `path.pull_off_no_centre` | where-list (clock); §1; P2″ |
| 2 | CCEM1 R8, EM5-S1 | P7's constant must carry the fixed point | constant restated as (1 + 2‖ẑ_c‖)² (derived here; CCEM1's (1 + ‖ẑ_c‖)² needs ‖I − e^{sκA}‖ ≤ 1, which rotation does not give); `path.gap_grad_bound` at the looser constant | §1; P7′; I9 |
| 3 | **CCEM1 EM5-m1, R8** | "Linear in size" holds for the signed write only; the lived-change write saturates at a_q/λ_q | the lived-change write moves after the rotation (+6 tokens), so both moment writes are exactly linear; the saturation is stated: none on any write, and what saturates is displacement of older content (G5); EM5's form kept as test path `nest.em5`, never an arm | line (2); §2; P8 |
| 4 | CCEM1 EM5-m2 | A long fade's visibility depends on the running scale's half-life | the worst-case visibility window 2F t½/ln 2 printed beside every floor level (11.5 h at 1 per hour over a day; CCEM1's 6 h counted the half-life on ŝ) | §5; §14 |
| 5 | CCEM1 EM5-m3(a) | The scaling norm must include the augmented matrix's affine column | s^𝓜 from Σ\|ΔX^k\| max(‖A_k‖₁, ‖a_k‖₁); s^𝒮 separately | where-list (exponential); §4.1; I1 |
| 6 | CCEM1 EM5-m3(b) | The fp64 truncation figure omits e^{¼} | 3.3·10⁻⁹ at s = 30 (1.3·10⁻⁸ at 32) | §4.1 |
| 7 | CCEM1 (EN slot) | J-p2 × td priced on v9 | J-p2 unchanged at 332 / 420; passivity log carried; priced at +5–12 data-centre, +13 h home | §12.3; §13 |
| 8 | **CCEM2 objection 1** | fp64 is priced at data-centre rates; κ_fp64 ≈ 7–17 on home cards; the route share cannot be measured before the gate | M(p) home and data-centre per route share; ρ̂_home measured in phase 0; **route share capped at 0.5 %** with a gate trigger and a full-run monitor; fp32 extended to s ≤ 8 (defect ≤ 3.1·10⁻⁵); the absence step under "only fades" in closed form; q's linear growth lowers the share at its source | §4; §13; I1, I2, I4 |
| 9 | **CCEM2 objection 2** | The fp64 bucket (8 streams) overflows at a 10 % share | a per-segment bucket K = 32 per 3,200 frame-steps (P(overflow) = 1.3·10⁻⁴ at the cap); a logged spill call; never dropped or degraded | §4.3; I2 |
| 10 | **CCEM2 objection 3 (serious)** | ŝ at a life's birth is unstated; from 10⁻⁶ it takes hours to reach scale while z ⊘ ŝ explodes | ŝ²_birth = ŝ²_pop, a no-gradient population buffer per seat and head, frozen live; `path.s_birth`, `path.s_birth_ratio`; `guard.no_scale_override` extended. (Recomputed: ≈ 2.2 h from 10⁻⁶, not 66 min) | line (3) where-list; §5; I8 |
| 11 | CCEM2 item 8 | The absence-flow slot is misnamed `gap_rates` | v9's absence-flow code slot (the chain's) | §7; I7 |
| 12 | CCEM2 item 11 | EM5 and v8 differ in four places, and v8's B.10 still cites q_max | v9 takes this file's forms: z ⊘ ŝ (not norm beside LN), fp32 {3, 6, 8} and fp64 > 8 (not {3, 6, 10}), w(κ) (not a clip hook), {through, stopped} (`sg` alias); q_max removed from B.10 | §12.1 I1, I6, I9, I10, I13 |
| 13 | CCEM2 item 12 | v8's `own.gap_grad_runlevel` refuses EM5's gate draws | the test applies to full runs only; gate runs draw ½ per life with the label | §7; I6 |
| 14 | CCEM2 (budget) | Add the fp64 term on the home card | home lean 87–100 h central (3.6–4.2 days), without the long run 59–68 h, at three κ and two shares | §13 |
| 15 | CCEM3 ruling 10 | The running scale belongs beside the floor row: pre-registered, never chosen; diagnostics at 10 and 60 lived minutes; a 1-hour contrast | half-life and visibility window as printed columns; `path.floor_visible` at return, +10 and +60 min; a gate-scale 1-hour contrast, reported, never adopted | §5; §13; §14 |
| 16 | CCEM3 m1 | λ_min off the clock and beside the floor row: neutral | kept as is, printed beside the floor row | where-list; §14 |
| 17 | **CCEM3 m2** | G5 line owed: unbounded displacement at "off" and "learned" | the G5 line per level (none at off and learned; exp(−r_max Σ‖w_q‖_∞ ℓ‖ŝ^f‖) at dilute ℓ); the displacement bite on all lived frames and on keep-flagged moments (ruling 12's denominator) | §3; §14 |
| 18 | CCEM3 m3 | The scale re-adapts to a singular moment | the label beside the singular-evening row | §5; §14 |
| 19 | CCEM3 m4 | Innovation-driven increments would fix `omission.stings`'s representable stances | refused in this file (a predictor inside (1) is a fourth recurrence); if ever written, a labelled arm with the placement printed, never chosen by loss alone | §14 (`omission.stings`); §18 |
| 20 | CCEM3 m5 | The (pull off, floor > 0) cell is defined here and not drawn | defined in all flows (§1 table); context note only; the harness's draw untouched | §1; §14 |
| 21 | CCEM3 (EN slot) | EL5 × EM6 at three lines or refused | not written (outside the EN5 row); CCEM1's admissibility note recorded; left open | §12.3; §18 |
| 22 | found here | The squared lived change depends on sampling: one increment split in k frames gives 1/k of the lived change; it grows s quadratically | lived change = path length ‖W_q u‖ (−1 token); refinement-consistent (P9), degree-1 homogeneous; the exact norm with a zero subgradient at 0 | line (1); §2; `path.q_refinement` |
| 23 | found here | CCEM1's a_c, taken literally, centres rotation on ẑ_c at pull off | the whole write multiplied by π_pull: at pull off no learned point plays any role | where-list; §1 |
| 24 | found here | Half of the absence steps need no general exponential | closed form under "only fades" (fp32, `expm1`) | §4.3; I4 |
| 25 | found here | Under the length form the dilute levels' displacement bounds scale linearly in ℓ (they were quadratic) | stated in the G5 line | §3 |

**Carried from EM5's table and still answered:**
- "A linear RNN or Mamba under another name": the commuting corner at equal parameters is a full run, and P9 is a new difference.
- Kidger's C.1 copy route: under `inverse` what is copied is her body's reading.
- Skew-only movement cannot forget: forgetting sits on monotone channels, with λ_min.
- The slow spectrum is not identified: labelled; the long run covers both arms.
- NaN inputs: `inputs.clean` first.
- One global vector without addresses: J-p1.
- Seat sharing: his seat never trains R.
- Every EL objection EM5 answered (§12 of EM5) keeps its repair. None is undone here.

---

## 16. Ablation predictions (stated before any run; not evidence)

1. **Commuting corner against main:** main is better on cross-person rows at 1–15 s; the two tie on single-person rows.
2. **No lived-change channels:** worse in the seconds after high-movement stretches; λ_c forgets faster everywhere to compensate.
3. **`blind` against clocked:** at floor "none" they tie on carried content in every Δ bin. At floor > 0 both pay the floor's cost.
4. **`gap_grad`, the two checkpoints:** ρ is lower under `through`; the loss differs within seed noise.
5. **The absence flow:** the two values tie after short draws and differ after long draws at the raw clock. Under the pull, both end inside ‖ẑ_c‖ (§1).
6. **`nest.em5` against EN5 (test path, `off` cells only):** forecasts differ after the largest 1 % of moments, and EN5's route share is lower. Whichever scores better changes nothing.
7. **Route share:** below 0.25 % on the gate (prediction only). If it is above, the cap's repricing applies.
8. **Scale half-life contrast (1 h against 10 min):** the floor-visible diagnostic stays larger for longer at 1 h; the loss is within noise. It is not adopted either way.

---

## 17. Ingredients and what was left out (Rule 6)

**Used, cited to the X-files** (as in EM5):
- X3 A3: the development of the stream's signature by Chen's identity (R94 CR2, R95 CS5);
- X3 A2 and X1 K3: a stable generator by sign structure; damping as the only sink;
- X2 I16: norm-preserving input-dependent transport (R36 L1);
- X1 U7: the signed area carries who led (R29 Gx1);
- X2 I12: forgetting set by new experience, here the path's length;
- X2 I13: internal time, here typed clocks;
- X3 B7, B8: a gap as typed steps; absence as missing data;
- X1 R1: reading him through her body, via R;
- X3 D1 / X2 I32: the multi-horizon likelihood of both people;
- X3 C4: affect as reads; probes only.

**New citations, from memory:** p-variation of paths (Lyons; Chevyrev–Kormilitzin) for the length form; logarithmic norms for the displacement bound; the vendor fp64 rates as CCEM2 quotes them.

**Left out:**
- a stored signature;
- nonlinear vector fields with a solver;
- splines;
- signature kernels;
- a separate learned absence generator;
- X2 I20;
- innovation-driven increments (refused here);
- a cap on the moment as the accuracy device or to meet the route share;
- the squared lived change (now a test path);
- a smoothed norm;
- Cayley or Padé in place of the exponential;
- Newton–Schulz re-orthogonalisation in fp32 (it would let fp32 run past s = 8, but it adds a numerics device that the measured defect at s ≤ 8 does not need);
- CCEM2's 2 % trigger (it prices the home lean near 150 h).

---

## 18. Left open

- **ρ̂_home and the route share p̂.** If the gate's share exceeds 0.5 %, the family is repriced before its full runs.
- **Innovation-driven paths**, refused here; placement as in §14 if ever written.
- Whether the **boundary transfer** should be one per life or depend on the jump only (one generator as written).
- **EL5 × EM6** (a path-addressed test-time memory): not written.
- **J-ae on lived time** (CCEM3 join 3) is EN3's and EN4's. This file supplies (1·ch-p) unchanged.
- If v9 changes line (3), J-p1's count changes by that difference; nothing else here does.

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
