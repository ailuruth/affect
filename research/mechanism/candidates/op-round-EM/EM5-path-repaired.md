# EM5: time as a path, repaired

Designer EM5, round EM, 2026-12-21. Slot (op-round-EM/00-brief.md, row EM5): **time as a path, repaired.** The norm is fed to the read so the floor acts on the first read after an absence; "off" gets one ordering; `gap_grad` becomes settable live with no default; the exponential gets an accuracy guarantee (scaling by ‖ΔX‖) and the gap gradient gets a bound; J-p1 and J-p2 are hosted in v8, with the passivity re-run for J-p2. **`gap_grad` decides nothing about `own.time`.** Every objection the three EL critics made against EL5 is answered with a repair (§12).

**Read for this file:** the EM brief; problem-core-operation.md (the 2026-12-21 decision in full); brief.md (Goal, Principles); the top of report.md (summary, the open list with its context notes on `own.time`, the singular evening and the permanence floor, Report 137); critic-CCEL1, critic-CCEL2 and critic-CCEL3 in full on EL5 and on EL1's rows for it; EL5 (the parent); EL1 (code base v7 and harness v11: count, lines, v7-1 to v7-12, §B.5, §B.7, §B.10); EK5 §§2, 7 (the chain's certificates); CCEH1's token script, through /tmp/claude-0/EL5/len.py, copied unchanged to /tmp/claude-0/EM5/len.py. Shapes only from training/data/README.md and loader.py, as EL5 read them. **No data was opened.**

**Sources.** As EL5's, unchanged: Kidger, Morrill, Foster and Lyons 2020; Morrill et al. 2021; Liao et al. 2019; Chevyrev and Kormilitzin, all through their research/ notes; Morrill, Kidger, Yang and Lyons (TMLR 2022), Lou, Li and Ni (TMLR 2024), Cirone, Orvieto, Walker, Salvi and Lyons (NeurIPS 2024) and Walker et al. (ICML 2024) at the bibliographic level. **From memory, and said so where used:** Higham 2005 and Al-Mohy and Higham 2009 (scaling and squaring, the truncation bound); the Fréchet derivative of the exponential as ∫₀¹ e^{(1−s)X} E e^{sX} ds; Trotter–Strang splitting (an ordered product of exponentials is the exact flow of a rectilinear path whose segments move one group of channels at a time); the passivity theorem and positive-real transfer functions (Desoer and Vidyasagar).

**What EM1 writes in parallel.** EM1 writes code base v8 and harness v12. This file states the interface it needs from v8 (§9.1). Where v8's line (3) differs from v7's, J-p1's count changes by exactly that difference, and nothing else here changes.

---

## Count and length, first

- **Count: three display lines.** (1) path, (2) step, (3) read. Each is one assignment. CCEH1's convention as CCEK1 keeps it: the operation's own carried and read state is counted, not treated as a primitive (CCEL1's ruling R2). Line (2) is a product of two exponentials followed by a write; that is one assignment of z_t and is counted as one line. The running scale in (3) is the record's running-normaliser primitive (no gradient, the same as v8's ŝ for features), as CCEL1 R2 lists it.
- **Longer than EL5: 298 tokens against 276, +22 (+8.0 %).** CCEH1's script, unchanged, over /tmp/claude-0/EM5/blocks.md. Private count; not evidence.

  | Line set | EL5 | **EM5** | Change |
  |---|---|---|---|
  | (1) path | 102 | **102** | identical |
  | (2) step | 119 | **139** | **+20**: the monotone factor first, then the movement's rotation, then its write (one ordering for "off", §1); the absence-flow mask ϖ on the generator |
  | (3) read | 55 | **57** | +2: LN(z) is replaced by z ⊘ ŝ_{t−1} (the norm reaches the read, §2) |
  | **The operation** | **276** | **298** | **+8.0 %, longer** |
  | against v7's chain primary (248), the state it would replace as carrier across gaps | +11.3 % | **+20.2 %** | longer |
  | **J-p1** (`second = path` in v8): (1·p) + (2) + v8's (3), with (1)'s `cut` form counted inside (2) | 431 | **451** (84 + 139 + 72 + 156) | +4.6 % |
  | **J-p2** (the chain on lived time): (1·ch-p) + v8's (3), with (1)'s monotone part counted inside; three lines with v8's (2·ch) | 332 / 420 | **332 / 420** | identical: the chain already writes after transport, and the absence flow uses v8's existing `leak_only` slot |

- **In short:** three lines, 8 % longer than EL5. The length goes where the critics found the defects: twenty tokens buy an ordering in which a moment's own write cannot be shrunk by its own size, and an absence step that can be set to fade only. No repair adds a line.

---

## The three equations

$$
\textbf{(1) path}\qquad \Delta X^{r}_t=\big(u_t;\ \ \|W_q u_t\|^{2};\ \ \eta_t\odot\bar v_t\,\delta_t;\ \ \Delta c_t;\ \ \Delta b_t\big),\quad u_t=\eta_t\odot\nu_t\odot P\big[\bar y^{(r,\bar r)}_t-\bar y^{(r,\bar r)}_{t-1}\big],\quad \bar y^{p}_t=\bar y^{p}_{t-1}+v^{p}_t\odot\big(\phi^{p}(y^{p}_t)-\bar y^{p}_{t-1}\big)
$$

$$
\textbf{(2) step}\qquad z^{r}_t=e^{G^{\mathcal S}_t}\Big[\exp\begin{pmatrix}G^{\mathcal M}_t&g^{\mathcal M}_t\\0&0\end{pmatrix}\begin{pmatrix}z^{r}_{t-1}\\1\end{pmatrix}\Big]_{1:n}+g^{\mathcal S}_t,\qquad\big(G^{\star}_t,\,g^{\star}_t\big)=\sum_{k\in\star}\Delta X^{r,k}_t\,\big(A_k,\,a_k\big),\quad A_k=\varpi^{k}_t\,(\Omega_k-\Omega_k^{\top})-[k\in\mathcal M]\operatorname{diag}(\lambda_k)
$$

$$
\textbf{(3) read}\qquad \big(\mu^r_t(\tau),\,\sigma^{2\,r}_t(\tau)\big)=D_\theta\Big(\mathrm{VIB}\big(\Pi[\,z^{r}_t\oslash\hat s^{r}_{t-1};\ c^{r}_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big)
$$

**Order at each step:** (1), then (2), then (3), then the running scale's update (no gradient).
- **A frame** is one step (δ_t = 0.1 s). Inside (2), within the frame: the monotone channels move first (clock, validity time, lived change, with their writes), then the signed channels turn the state, then the signed channels write.
- **A gap is two steps of the same lines** (rectilinear, as EL5): the **absence step**, where only c moves, by Δc = κ_u(Δ); then the **boundary step**, where only b moves, by Δb = 1. On both, 𝒮 is empty: e^{G^𝒮} = I and g^𝒮 = 0. The first frame after the gap carries the feature jump as an ordinary frame.

### Where-list

**Inputs and the path (line (1)); unchanged from EL5 unless marked**
- **y^p:** person p's 65 live channels after v8's `inputs.clean`, z-scored, with `where` before anything else. NaN f0, a missing voice block and face zeros with `face_present` = 0 are **invalid, never values**.
- **v^p ∈ {0, 1}^{65}:** validity per channel; v̄_t ∈ [0, 1]^{10} the per-group validity share (v8's ten groups).
- **φ^p:** the identity on one's own channels; on the other's, `path_other` ∈ {`raw`, `inverse`}. `inverse` is R(y): v8's one frozen body-map reading at d = 32, the same hash-checked object as every host, called detached. His frames never train R. The fidelity rule decides the arm, never loss (v8's one rule for every Principle-3 arm).
- **`reentry` ∈ {`hold`, `cut`}:** an engineering arm at gate scale (Rule A; a tie keeps `hold`). `cut` replaces ȳ_t − ȳ_{t−1} by v_t v_{t−1}(φ(y_t) − φ(y_{t−1})).
- **P = blockdiag(P_o, P_x)**, P_o ∈ ℝ^{16×65}; P_x ∈ ℝ^{16×65} (`raw`) or ℝ^{16×32} (`inverse`).
- **η_t:** K4's `k4_write` factor per group of the other's channels (1 on one's own), on increments, lived change and validity time. The word clause is at factor 1 under every reading.
- **ν_t, the singular-evening level** on one moment's increment: identity at `off`; a gain σ(w_ν·z_{t−1}) at `learned`, decided before the moment is seen; the clip u ↦ clip(u, ±ℓ ŝ^f_{t−1}) at `dilute` ℓ ∈ {8, 4, 2}, in units of v8's feature running scale **at t − 1** (decided before the moment).
- **Changed: the lived-change channel q = ‖W_q u‖² is not capped.** EL5's q_max = 4 bounded every moment at every level, "off" included (CCEL3). It is removed. At dilute levels the clip on u already bounds q; at `off` and `learned` nothing bounds it, and the exponential's accuracy is held by the scaling rule below, not by a cap.
- **Δc_t:** δ_t on frames; κ_u(Δ) on an absence step, where κ_u is `own.time`'s `absence_clock` row (raw; warped; stopped), the operator's; v8's blind constant Δt_blind under `gap_carry = blind` (§4.4).
- **Validity time:** η ⊙ v̄ δ on frames, 0 on gap steps.

**The generators (line (2))**
- 𝒮 = the 32 signed channels; 𝓜 = the 14 monotone channels (clock c, ten validity times, two lived changes, boundary count b). ⋆ ∈ {𝒮, 𝓜}.
- Ω_k ∈ ℝ^{H×n×n}, strictly lower triangle free (496 per head); λ_k = softplus(·) ∈ ℝ^{H×n}_{>0} on monotone channels only; a_k ∈ ℝ^{H×n}.
- **On the clock:** λ_c = r_min + π_pull · softplus(s_c), with r_min the **permanence floor** row (none; 1 per week; 1 per day; 1 per hour) and π_pull the **prior pull** row. **Changed:** a_c = π_pull · softplus(s_c) ⊙ ẑ_c, with ẑ_c ∈ ℝ^{H×n} a learned rest point. The clock's write is then relaxation toward ẑ_c at the pull's rate and nothing else: the floor fades toward the origin (the read's population point), the pull toward ẑ_c. At pull off, a_c = 0. (EL5's free a_c would let an absence step add a drift proportional to its length; under "only fades" at pull off and floor none that is κ a_c, 2·10³ in a private check at one day: not fading.)
- **Changed: λ_min = 10⁻⁶ per unit on every non-clock monotone channel** (validity time, lived change, boundary), an engineering bound (CCEL1 EL5-m3). It never touches the clock channel, so it never acts during an absence and is not a permanence floor by another name. It is printed beside the floor row: 10⁻⁶ per observed second is a half-life of about 190 hours of observed conversation.
- **ϖ^k_t, the absence-flow mask:** 1 everywhere except on the clock channel's absence step under the absence-flow value "only fades", where it is 0 (the clock's skew part is off; only the diagonal dissipation and the pull's relaxation act). §4.5.
- Every generator entry passes v8's cap β_r(x) = r_max tanh(x / r_max), r_max = 20.
- **Initialisation** (EL5's): λ_c log-spaced over 1 s … 3 days across each head (labelled: initialisation, not a learned span); skew parts 𝒩(0, 10⁻⁴); b's generator at 0; ẑ_c at 0.

**The exponential: accuracy guaranteed by scaling with ‖ΔX‖** (CCEL1 EL5-m1; CCEL2 #1)
- **s per step and head from the increment:** s_t = max(0, ⌈log₂(4 Σ_k |ΔX^k_t| ‖A_k‖₁)⌉). Σ_k |ΔX^k|‖A_k‖₁ bounds ‖G‖₁ and costs one dot product per step (the ‖A_k‖₁ are computed once per parameter update). After scaling, ‖G/2^s‖₁ ≤ ¼.
- **Two paths, routed by s:** s ≤ 3 runs `expm_fixed` in fp32 at degree 8; every step with s > 3, and every gap sub-step, runs v8's fp64 bucket at degree 12 (s ≤ 32). The share of frames routed to fp64 is logged per run.
- **The bound printed:** truncation ≤ 2^s · (¼)^{m+1}/(m+1)! · e^{¼}: 1.1·10⁻¹⁰ on the fp32 path (m = 8, s ≤ 3), below fp32 rounding; 2.6·10⁻⁹ on the fp64 path at s = 30 (m = 12). Check (e): at ‖G‖₁ = 64, EL5's fixed s = 3 gives an orthogonality defect of 0.29; s from the norm gives 1.3·10⁻⁵ in fp32 and 1.5·10⁻¹⁴ in fp64. That is why s > 3 goes to fp64: fp32 rounding grows as 2^s ε.
- **The contraction guard** (no gradient, engineering): the homogeneous image h = e^{G^𝒮}[e^{G^𝓜}]z_{t−1} is rescaled by min(1, ‖z_{t−1}‖/‖h‖) before the writes are added. In exact arithmetic ‖h‖ ≤ ‖z_{t−1}‖ (P2), so the guard removes only rounding growth. Its bite is logged; `path.contraction_fp32` fails if it exceeds 2·10⁻⁶ relative on a training path.
- TF32 is off on every product here (v8's `num.no_tf32`); bf16 never enters (2).

**The read (line (3))**
- **ŝ^r_{t−1} ∈ ℝ^{H}_{>0}:** a per-head running RMS of z^r over lived frames, the record's running-normaliser primitive, with three rules:
  - **lagged:** the read at t uses ŝ_{t−1}, so a moment never scales its own first read;
  - **clipped update:** ŝ²_t = β ŝ²_{t−1} + (1 − β) min(‖z_{t,h}‖²/n, 4 ŝ²_{t−1}), half-life 10 minutes of lived frames (labelled engineering, printed beside the floor's columns), so one large moment moves the scale by at most 0.02 % (unclipped, a moment 100 times the scale would raise it 1.47 times and shrink its own later reads);
  - **frozen on gap sub-steps:** nothing of Δ enters it.
- c^r_t is the harness context (EH1's MLP over the recent window); under the strong form it is built with v8's `p3.kappa_inverse` and her-rows-only summaries. κ_t, VIB, D_θ, φ(τ) and the seven horizon bins are v8's line (3)'s. Π is a linear map of [z ⊘ ŝ (256); c (512)].

**`gap_grad` ∈ {`through`, `stopped`}: a run-level arm, both checkpoints kept, settable live by checkpoint, no default** (§4.3). On absence sub-steps the clock's generator and write enter as w(κ)·(θ − sg θ) + sg θ under `through` (w = min(1, κ₀/κ), κ₀ = 60 s, engineering; forward identical) and as sg θ under `stopped`. The gradient to z_{t−1} flows in both.

**Primitives used by name:** the matrix exponential (`expm_fixed`, `metzler = False`, s from the increment, two precisions), the augmented exponential, the running normaliser, VIB, the decoder, softplus, tanh, sigmoid, clip, `where`, linear maps, `inputs.clean`, R (frozen; counted inside (1) under `inverse`).

---

## In words

- **Her state is carried along the path the two people draw together**, as in EL5. Movement turns the state and adds to it; only clocks, observed time and lived change make it fade.
- **Within each 100 ms, time and amount of change act first, then the movement turns what she holds, then the movement writes.** So what a moment writes is exactly proportional to the moment; its size reaches older content (displacing and turning it), never its own write.
- **What she holds is read at its size.** A uniform fade (the operator's floor) is seen by the first read after an absence, instead of being normalised away.
- **During an absence, what she holds either fades and turns (the absence flow's "moves") or only fades ("only fades").** Which one is the operator's setting.
- **How hard training pushed the clock to leave carried content alone** (`gap_grad`) is two trained checkpoints; which one runs is the operator's setting. Neither value chooses a clock value or an absence flow.
- Nothing names a situation, a person's behaviour or a feeling.

---

## 1. One ordering, so "off" is off (CCEL3 serious 1, extended)

**The defect, in two routes.** In EL5 the moment's write was φ₁(G)g with G containing the moment's own generators.
- **Route (i), CCEL3's:** −q_t diag(λ_q) with q ∝ u². A moment's write shrinks like 1/(λ_q q) ∝ 1/‖u‖: a very large moment counts less than a moderate one.
- **Route (ii), found here:** the moment's own skew part. For skew S with rotation angle θ, φ₁ has singular values |2 sin(θ/2)/θ|, so ‖φ₁(cS)·ca‖ saturates as the moment grows: check (a) gives 2.56, 3.11, 6.59, 4.11, 3.16 at c = 1, 4, 16, 64, 256, where a linear write would be 3.2, 12.8, 51, 205, 822. Monotone-first ordering (CCEL3's repair) removes route (i) but not route (ii).

**The repair: one ordering, as displayed in (2).**
1. The monotone channels move first, with their writes, exactly (the augmented exponential). The moment's own lived change acts on z_{t−1}: it displaces older content.
2. The signed channels turn the result: e^{G^𝒮}, orthogonal. The moment's movement turns older content.
3. The signed channels write: + g^𝒮_t = Σ_{k∈𝒮} ΔX^k a_k, exactly linear in u.

Check (b): from z = 0 the written norm is 3.211, 12.84, 51.37, 205.5 at c = 1, 4, 16, 64, equal to the linear values. **At `off` no learned rate and no cap acts on a moment's own write;** what the moment does to older content (displacement by its lived change, rotation by its movement) stays, as CCEL3 asked. The lived-change write q·a_q (inside step 1) is turned but not shrunk by the moment's rotation (orthogonal).

**What this ordering is.** Each frame's step is the exact solution of the linear CDE on a rectilinear path in a lifted channel space: the monotone channels move, then a transport copy of each signed channel, then a write copy of each (Trotter splitting read as a path; from memory). Chen's identity holds for the concatenation in the affine group, so P1 holds as a product of developments of a rectilinear path.

**What it costs.**
- **P3 now holds for the transport, not the write.** A retraced excursion with nothing else moving returns the homogeneous part exactly (check (d): 1.2·10⁻¹⁵) but leaves h(I − e^{−hS})a ≈ h²Sa on the write part (0.72 at h = 0.3, against 0.76 predicted). The trace of a moment is now its area with the clocks and with other movement, **plus a second-order area of its write with its own turning**. Labelled beside the singular-evening row.
- **Two exponentials per frame instead of one** (33² augmented and 32² skew): ≈ 1.45× the path's compute (§6).
- EL5's single-exponential form stays as a test path only (`step_order = joint`, `nest.el5`), never an arm: choosing between orderings by loss would be choosing how one moment counts, which is the singular-evening row's.

**The singular-evening row, restated:** at `off`, the identity on u, no q cap, the write linear, the read scale lagged and clip-updated; at `learned`, ν from z_{t−1}; at dilute ℓ, the clip at ℓ ŝ^f_{t−1}. `path.off_linear` (the write at `off` is linear in a scaled moment to 10⁻⁶) and `path.nu_before` are tests.

---

## 2. The norm reaches the read (CCEL1 serious EL5-S1)

**The defect.** LN(cz) = LN(z), so the floor's uniform fade e^{−κ r_min} was invisible at the first read after an absence; check (f): 2·10⁻¹⁶ at c = e^{−24}. It also gave training a free route to Δ-flatness by uniform decay.

**Two repairs CCEL1 offered, and why this file takes the second.**
- *Π[LN(z); log(ε + ‖z_h‖); c].* The fade becomes an input, but Π can learn zero weight on the eight log-norm inputs, and G1 rewards exactly that (Δ-flatness). The floor's visibility would then be undone by learning.
- **z ⊘ ŝ_{t−1}, a no-gradient running scale (taken).** A uniform fade now shrinks z's whole contribution against the context c inside Π. No downstream normalisation can restore it, because c is concatenated before Π. A trained read can become blind to the fade only by ignoring z altogether, and that would zero the carry curve, which the diagnostics print.

**What the floor then does, as the row says.** After a one-day absence at floor 1 per hour, the first read sees z shrunk by e^{−24}: what she held reads as the population point plus context. Over the running scale's half-life (10 minutes of lived frames) the scale re-adapts to what is newly written, and from then on the fade is seen relative to new content ("halves anything unrefreshed"). The half-life is printed beside the floor's half-life, one-month and one-year columns, because it sets how long a uniform fade is visible in absolute terms.

**Tests.** `path.floor_visible`: after a one-day absence at floor 1 per hour, the read differs from floor "none" by more than the fp32 tolerance, **at initialisation and on every trained checkpoint**. `path.read_scale_before`: the read at t does not depend on z_t through ŝ. `path.read_scale_off`: one moment 100 times the scale changes ŝ by less than 0.1 %. The diagnostic ‖z‖ per Δ bin is printed beside the carry curve. **No floor level is chosen or moved.**

---

## 3. Identities (private checks in /tmp/claude-0/EM5/checks.py and chk2.py; numpy and scipy; not evidence)

- **P0′. (2) is exact on the lifted rectilinear path** (§1). The monotone factor is the exact segment solution (EL5's P0); e^{G^𝒮} is exact; the write is the write copy's exact flow.
- **P1′. Chen's identity** in the affine group: a product of per-step affine maps is the solution over the concatenated path. With every a_k = 0, z_t = 𝔇(S(X̃)_{0,t})z_0 for the lifted path X̃ (the development; Lou et al.).
- **P2′. Stable for every path.** e^{G^𝒮} is orthogonal; e^{G^𝓜} has μ₂ ≤ 0 (EL5's P2, confirmed by CCEL1 R4). So ‖h‖ ≤ ‖z_{t−1}‖ and ‖z_t‖ ≤ ‖z_{t−1}‖ + ‖φ₁(G^𝓜)g^𝓜‖ + ‖g^𝒮‖. Check (c): max ‖h‖/‖z‖ = 0.9992 over 500 random steps with large signed and lived-change increments. **Bounded in every cell:** λ_min > 0 on validity time dissipates every coordinate per observed second, so with bounded inputs z is bounded at floor "none" with pull off (CCEL1 EL5-m3). The clock's write is now relaxation toward ẑ_c, bounded independently of κ.
- **P3′.** Transport retrace exact; write retrace second-order (§1).
- **P4.** Order: unchanged (non-commuting generators).
- **P5′. Blind and stopped.** At Δt_blind = 0 the absence step is the identity, so blind equals the stopped clock (EL5's P5). Under v8's one blind definition (κ ≡ Δt_blind, a bounded learned scalar), blind is the clocked form at one constant κ (v8's identity 31′). Either way blind is a baseline, never adopted (§4.4).
- **P6.** Signature dimensions as EL5 (1,081 / 33,511 / 2,162): no signature is stored.
- **P7 (new): the gap gradient is bounded.** The Fréchet derivative of e^X is ∫₀¹ e^{(1−s)X}E e^{sX}ds. With X = κÃ_c augmented and every e^{sX} bounded (P2′ and the relaxation write), ‖∂L/∂(A_c, a_c)‖ from one absence sub-step ≤ κ ‖ḡ‖ ‖(z_{t−1}, 1)‖ (1 + ‖ẑ_c‖). The weight w(κ) = min(1, κ₀/κ) makes it ≤ min(κ, κ₀) ‖ḡ‖ ‖(z, 1)‖ (1 + ‖ẑ_c‖), whatever the absence's length. chk2.py: unweighted gradients of 29, 337, 71 and 0.2 at κ = 10 s, 10 min, 1 h, 1 day; weighted 29, 34, 1.2 and 1.5·10⁻⁴, all under the bound (159 to 954).

---

## 4. Elapsed time under the synthetic gap law: what it can and cannot learn

### 4.1 The data fact (labelled in every result table)
- Gaps are drawn independently of the recordings: 0 with p = 0.1, else log-uniform on [10 s, 1 day]; geometric median 930 s. Recordings carry no dates.
- **G1** (EK5): p(post-gap frames | history, Δ) = p(post-gap frames | history). The population-optimal forecast after a boundary does not depend on Δ.
- **Label, printed in every table:** "synthetic gap law: Δ-shape across an absence set by construction (Â_c's initialisation and spectrum, the floor row, the operator's clock, the absence flow); only the carry and the boundary transfer are scored." On `through` cells: "clock-inertness of carried content learned from the harness's draw law, not from people." On every clocked cell (CCEL3's EL1 item 5): "absence clock trained at raw only; warped and stopped are reached live without training."

### 4.2 Propositions (derivations, not evidence)
- **E1 (reparametrisation invariance)**, unchanged: time is seen only through c and validity time.
- **E2′ (restated on the support; CCEL1 EL5-m4).** Let 𝒵 be the support of post-boundary carried states under the trained operation, and r the read (analytic: z ⊘ ŝ linear, VIB and decoder smooth; ReLU excluded). If the trained operation attains the population optimum on 𝒵, then for z ∈ 𝒵, r(e^{κÃ_c}z) = r(z) on the drawn κ interval, hence for all κ ≥ 0 by analyticity. Two consequences:
  - **At floor "none":** carried content sits where the clock acts as the stopped clock does (EL5's E2).
  - **At floor > 0 (new, because the norm now reaches the read):** e^{κA_c} = e^{−κ r_min}e^{κÂ_c} and the read sees the scalar. Flatness on 𝒵 is then impossible unless the read ignores z. **The floor costs likelihood under the synthetic law by construction**, and that cost is what the floor row's columns print. Under LN it was free, which is CCEL1's S1 seen from the training side.
  - ρ is read only on post-boundary states of streams whose carry curve is positive.
- **E3 (where the pressure goes)**, per arm: under `through`, gaps push Â_c toward having carried content in its kernel (weighted by w(κ), which changes how hard, not which way: the gap term's own optimum is flatness); under `stopped`, Â_c is learned from frames only and gaps move only where content is placed.
- **E4 (the boundary transfer is identifiable)**, unchanged: e^{Ã_b} acts at every boundary, κ = 0 included, and is Δ-independent by construction.

### 4.3 `gap_grad`: settable live, no default; it decides nothing about `own.time` (CCEL3 serious 2)
- **The defect.** `gap_grad` changes gradients only. Drawn ½ per life inside one run, it trained one set of parameters under a fixed mixture, so no cell could be separated, and live there was only the mixture. That mixture fixed how much carried content is clock-inert.
- **The repair: a run-level arm.** Both values are trained to full runs and both checkpoints are kept. The value that runs live is chosen by loading a checkpoint. It is a **labelled sub-row printed beside `own.time`'s first ground**, with the stance "what the operator's clock reaches: the floor and transients (`through`) / the initialised slow spectrum (`stopped`)". It has **no default**, Rule A never chooses it, no loss adopts or demotes it, and `guard.gapgrad_no_select` checks that no code path selects a checkpoint by a score.
- **Why it decides nothing about `own.time`.** `own.time`'s values are the operator's `absence_clock` (raw, warped, stopped) and its absence flow (moves, only fades). On either checkpoint every value of both is reachable and runs as set: the absence step reads κ_u(Δ) and ϖ from the operator's rows, not from `gap_grad`. What `gap_grad` changes is what training put where the clock acts. That is a placement fact, printed per cell; it sets no value of the switch.
- **Rejected alternative, recorded:** two copies of the clock generator in one run, one per value, drawn ½ per life. The forward then differs, so cells separate, but every other generator (where content is placed) would still be trained under the ½ mixture, which is CCEL3's objection again. Not taken.
- **Gate scale.** The gate runs (Rule A's engineering arms: `reentry`, H, the lived-change channels) draw `gap_grad` ½ per life and are labelled "made under the gap_grad mixture at gate scale". They decide engineering only, never `gap_grad`.

### 4.4 The gap-blind form, and why it is a baseline only
- **Form:** v8's one definition, κ ≡ Δt_blind = 86,400 s · σ(θ_blind) on every absence step (v7-9 holds in v8). EL5's κ ≡ 0 is its corner (`gap.blind_zero`), equal to the stopped clock (P5′).
- **The floor under `blind`:** on the real Δ, as v8's one rule: the floor part enters as the scalar e^{−r_min Δ_real}, which commutes with everything; the blind constant replaces only the learned part. Now visible at the read (§2).
- **It is never adopted.** Adopting κ ≡ 0 live would set `own.time` to "stopped" by code. Label (CCEL3 minor 3): "a comparison of two `absence_clock` values under the synthetic gap law; it carries no evidence on which the operator should set; not a reading of `own.time`."
- **Pre-registered expectation (decides nothing):** at floor "none", clocked and blind tie on carried content within seed noise in every Δ bin; at floor > 0 both pay the floor's cost, clocked at κ_u(Δ), blind at the real Δ.

### 4.5 The absence flow (`own.time`'s second ground): both values representable (CCEL3 minor 1)
- **Defect:** on an absence step e^{κA_c} rotated carried content by Ω_c's skew part as well as fading it, so EL5's stance was "moves" with no "only fades".
- **Repair (the mask ϖ in (2), no line):** under "only fades" the clock's skew part is 0 on absence steps. The absence step is then e^{−κΛ_c} with the pull's relaxation toward ẑ_c: every coordinate relaxes monotonically toward its rest point, with no mixing and no rotation; at pull off and floor "none" it is the identity. Under "moves" the full Ã_c acts (rotation and fading).
- **Drawn ½ per life in every run of the family, settable live, no default**, as v8's absence-flow sub-row. The forward differs between values, so each cell is reported separately. Stance column for the path family: **both**. The sentence printed beside every result: "only fades relaxes each coordinate toward its rest point at the floor and pull rates; at pull off and floor none it holds what she carries unchanged across the absence; it is not the stopped clock in general."
- **The boundary step is outside the absence flow** (labelled): e^{Ã_b} is Δ-independent and acts at κ = 0 draws as well, so it is a recording change, not an absence. Under "only fades" what she carries still passes the learned boundary transfer at return.

### 4.6 The table: what it can learn

| | Can learn from Seamless under this law | Cannot learn |
|---|---|---|
| **Within a recording** | timing through c and validity times (latency, rhythm, how long something was held, a movement's area with time); lead–lag between the two people; forgetting per unit of lived change and of observed time | anything slower than the gradient horizon (60 s chunks; 120 s in the long run) except through carried state; rates only down to about 1/(longest carried recording) |
| **At a boundary** | e^{Ã_b}: what any boundary does to what she carries, plus the first frame's jump | — |
| **Across an absence** | **placement:** which content must sit where Â_c barely moves to survive any drawn Δ; under floor > 0, how much the floor's fade costs | **how carry should fall with Δ.** At floor "none" the optimum is flat (E2′); any Δ-shape is Â_c's spectrum (set by frames under `stopped`, by the draw law under `through`), the initialisation, the floor, the absence flow and the operator's clock |
| **Live** | — | real forgetting over hours and days: an extrapolation at the operator's clock, through whichever checkpoint and absence flow the operator sets |

### 4.7 Diagnostics (evaluation module; no gradient)
- The carry curve per Δ bin, as EK5 ({0}, (10 s, 1 min], (1, 10 min], (10 min, 1 h], (1, 6 h], (6 h, 1 day]), per `gap_grad` checkpoint × absence flow × floor level, with ‖z‖ per bin beside it.
- ρ = ‖Â_c z‖/(‖Â_c‖‖z‖) per head, on the support only (E2′).
- The boundary share ‖(e^{Ã_b} − I)z‖/‖z‖.
- The gap sub-steps' share of the gradient norm per `gap_grad` arm (CCEL2 #2); the fp64-routed frame share; the contraction guard's bite.

---

## 5. Training data and objective

- **Data:** the Seamless Interaction train split through the harness loader: both people's 100-ms frames, 65 live channels each (`face_bs` 52, `head_deg` 3, `voice` 9 in VOICE_COLS order, log(1 + `stt_word_emits`)); `face_present`, the frame's Δt and gap flags, a life's reset; lives of 4–40 chained interactions with the harness's synthetic gaps; chunks L = 600 (long run 1,200); state carried across chunks and reset only at a life's birth. Validation and test on the harness split, `eval_disjoint` for the final evaluation. Similar real dyadic data enters only through the same feature pipeline; none is booked. **No data was opened.**
- **Input validity:** every channel passes `inputs.clean` before (1). NaN pitch in unvoiced frames, a missing voice block and face zeros with `face_present` = 0 are invalid: v = 0, the increment is 0 (`cut`) or held (`hold`), and the validity-time clock does not advance. `voiced_share` is a value. `where` precedes every `.double()` (now on the fp64-routed frames too). `data.nan_free` runs on both fp64 paths (gap sub-steps and routed frames). A device-side `_assert_async(isfinite(z))` every 1,000 steps. ŝ is floored at 10⁻⁶ and frozen on gaps, so no division is by zero.
- **Objective: the harness's L_total, unchanged.** The Gaussian negative log-likelihood of both people's future features over the seven bins to 60 s (μ, σ² from (3)); β_VIB · KL; the K4 terms (shares 0.4, 0.2, 0.4; the word clause at factor 1; (iii)'s two labelled forms). **Nothing else. No term rewards his expressions;** his features are forecast targets scored like hers. No probe, no auxiliary loss, no act path. Every generator, every λ, ẑ_c and Ã_b are trained by the same likelihood.
- **Why this objective makes the state carry what the Principles ask.** Beyond the context window, the only route from earlier in a life to a forecast now is z. A direction of z is paid for only if what the path wrote there predicts both people later: ordered, cross-person structure through non-commuting generators; fading per lived change and observed time; carry across boundaries through Ã_b and placement. Principle 2: nothing is named; valence and arousal, if read, are probes on z, and none is built. Principle 3: the strong form at `path_other = inverse` with v8's strong context, so his path enters only through her body map. Principle 6: nothing is maximised. Principle 10: one objective, one operation.
- **Learned, not derived.** The ordering inside a frame, the sign rule and the two-step gap are structure (what kind of state, what kind of step), as attention's softmax is; none states a behaviour. Every rate, rotation, rest point and transfer is learned.

---

## 6. Shapes, parameters, cost, memory

- **State:** z [B, 2 seats, 8, 32] fp32; ŝ [B, 2, 8] fp32 (new, no gradient); ȳ [B, 2, 65] (`hold` only).
- **Parameters:** skew parts 46 × 8 × 496 = 182,528; λ (14 monotone) 3,584; a_k on 45 channels and ẑ_c 11,776 (the same count as EL5's a_k); P ≈ 2,100 (1,550 under `inverse`); W_q 32; ν's head 256; z₀ 256. **Path core ≈ 0.20 M.** Read side (context MLP, Π, VIB, decoder) ≈ 0.85–1.0 M. **Total ≈ 1.05–1.2 M** (H = 10 for matched comparison with the chain's 1.26 M). Both `gap_grad` checkpoints have this size.
- **Cost per frame** (live, B = 1, both seats, multiply-adds): generator assembly 2 × 46 × 8 × 33² ≈ 0.80 M; exponentials 2 × 8 × 11 × (33³ + 32³) ≈ 12.1 M (was 6.3 M); application and guard 0.05 M; s from the increment 0.01 M; context and decoder ≈ 2–4 M. **Total ≈ 15–17 M**, about 0.3 GFLOP/s at 10 Hz. A gap adds two fp64 sub-steps, ≈ 21 M per seat pair, once per gap; under "only fades" the absence step is diagonal and costs nothing worth counting.
- **Sequential apply inside segments** (CCEL2 #4): the per-frame exponentials of a 50-frame segment are computed batched; they are then applied to z sequentially (33² per frame) instead of composed by a scan (33³ per compose). The scan stays only as `path.scan_equals_loop`'s reference. This saves ≈ 6 % of the exponential work.
- **Training memory** (B = 64, L = 600, both seats; arithmetic from shapes, not measured): recomputed Taylor and doubling intermediates in flight for two exponentials ≈ 5.0 GB at 50-frame segments (2.5 GB at 25); context and decoder activations ≈ 4–6 GB; the fp64 bucket (8 streams padded) ≈ 0.05 GB. **Allocated ≈ 9.5–12.5 GB, reserved ≈ 10.5–14.5 GB.** A 24-GB card (≈ 23 GiB usable) keeps **≥ 8 GiB reserved headroom with a display**; the long run adds ≈ 1 GB. v8's `mem.reserved` forces one gap step and one fp64-routed frame inside the measured segment, with `expandable_segments` set (CCEL2's allocator item).
- **Live memory:** under 4 KB per partner per checkpoint.

---

## 7. Forward pass (26 lines)

```python
# B streams; seats r in {0 her, 1 him}; H=8 heads, n=32; D=46 channels: S = 32 signed, M = 14 monotone
def path_step(inp, st, W, cfg, u):                                    # one frame, or one gap sub-step (absence | boundary)
    st = tree_where(inp.reset, W.init_state(), st); z, ybar, s2 = st    # z [B,2,H,n]; s2 [B,2,H] running scale^2 (no grad)
    f, v = inputs.clean(inp.raw, inp.face_present, W.pop)                # NaN f0 / absent face -> v = 0, never a value
    phi = stack([f[:, 0], W.R(f[:, 1]) if cfg.path_other == 'inverse' else f[:, 1]], 1)   # R frozen, detached, hash-checked
    dy, ybar = W.increments(phi, v, ybar, inp, cfg.reentry)              # hold: (1)'s forward fill; cut: observed pieces only
    eta = W.k4_factor(u, cfg)                                            # 1 on own; k4_write per his group; words at 1
    uu = eta.feat * W.nu(W.P(dy), z, W.fscale_prev, u, cfg)              # off: identity | learned: gain(z_{t-1}) | dilute: clip(l*s_{t-1})
    q = (W.wq * uu).pow(2).sum(-1)                                       # lived change, own and other; no cap
    vt = eta.grp * inp.vbar * inp.delta                                  # validity time per group; 0 on gap sub-steps
    dc = where(inp.absence, W.kappa(inp.Delta, u, cfg), inp.delta * (1 - inp.boundary))  # absence_clock row; blind: Dt_blind
    dX = cat([uu.flatten(-2), q, vt, dc[..., None], inp.boundary[..., None]], -1)       # [B,2,46], line (1)
    fade = inp.absence & (W.absence_flow(u) == 'only_fades')             # varpi: clock skew off on absence sub-steps
    A, a = W.generators(u, cfg, fade, w_gap=W.gap_w(inp.Delta) * inp.absence)   # through: w(kappa)-scaled grad; stopped: sg
    GM, gM = W.combine(dX, A, a, W.M); GS, gS = W.combine(dX, A, a, W.S) # (G*, g*) = sum_k dX_k (A_k, a_k)
    s = W.s_of(dX, W.A_norm1)                                            # ceil(log2(4 sum|dX_k| ||A_k||_1)); s>3 or gap -> fp64
    E, w = expm_aug(GM, gM, s, metzler=False)                            # 1) monotone factor first, exact, with its writes
    Q = expm_fixed(GS, s, metzler=False)                                 # 2) the movement's rotation (identity on gap sub-steps)
    h = (Q @ (E @ z[..., None]))[..., 0]                                 # homogeneous image
    h = h * (z.norm(dim=-1, keepdim=True) / h.norm(dim=-1, keepdim=True).clamp_min(1e-30)).clamp(max=1).detach()  # guard
    z1 = h + (Q @ w[..., None])[..., 0] + gS                             # 3) the movement writes last: line (2)
    z1 = z1 * W.blind_floor(inp, u, cfg)                                 # blind only: e^{-r_min Delta_real}; else 1
    c = W.context(f, v, inp, u, cfg)                                     # harness context; strong form: v8's p3 context
    mu, var = W.read(z1 / s2.sqrt()[..., None], c, u, inp.tau_emb)       # line (3): scale from t-1
    s2 = where(inp.absence | inp.boundary, s2, W.runscale(s2, z1))       # clipped update after the read; frozen on gaps
    return (mu, var), (z1, ybar, s2)
```

- **Batching:** B = 64 streams × L = 600 frames; 50-frame segments, exponentials batched, sequential apply; frames with s > 3 and gap sub-steps go to v8's fp64 bucket (padded to 8 streams).
- **Recipe:** AdamW with the harness's schedule; bf16 only inside the context MLP; z, ŝ, the generators and the exponentials fp32 (fp64 where routed); TF32 off; the harness's global clipping after the w(κ) weighting. Operator rows drawn per stream as the harness draws them; the absence flow ½ per life; `gap_grad` per run.

---

## 8. Comparison with existing operations (Rule 5)

**Diagonal and selective SSMs (S4, S4D, S5, LRU, Mamba).** Each is a linear CDE whose transition is driven by time or a learned Δ_t, with commuting generators and an additive input. With dense non-commuting generators the state is a projection of the full signature (Cirone et al., bibliographic level). Here: (i) both people's movements drive the transition itself, so who moved first is in one layer (P4); (ii) dissipation only on monotone channels makes the state a contraction for every signed path (P2′), which Mamba's Δ_t ≥ 0 argument does not cover; (iii) forgetting per lived change and per observed time per group; (iv) missingness native; (v) a gap as two typed steps, one at the operator's place; (vi) new: a write that is exactly linear in the moment, whatever the moment's size, by ordering rather than by a cap, where an SSM's discretised input (ZOH: φ₁(Δ_tA)Δ_tB) is shaped by the selected step. What SSMs have that this lacks: a diagonal-cost scan (here 33² per frame to apply, 33³ per exponential).

**Attention (KV cache).** It keeps every moment and decides nothing about persistence; elapsed time enters through positional encodings; memory grows with the record. Rough Transformers are the nearest attention form. This state is fixed-size and reparametrisation-invariant across holds, and its only door for absence length is a named channel.

**Linear attention, fast weights, DeltaNet / gated DeltaNet.** Linear CDEs on a matrix state driven by keys of levels; DeltaNet's transport is a projection (dissipative only). Here the transport is rotation-minus-dissipation in a Lie group, driven by increments. The fast-weight memory is a matrix with an outer-product write; this is a vector per head with a fixed development.

**Gated cells (LSTM, GRU).** Nonlinear and not invariant to sampling; gaps need GRU-D-style decays with Δt as an input, which G1 makes unidentifiable. ODE-RNNs jump at observations.

**Memory networks (NTM, DNC).** Addressable slots with allocation; the path state has neither. J-p1 hosts it as the address of v8's map.

**The chain (EK5, v8).** A CDE driven by the clock alone, with context-decided Metzler rates and an additive write after transport. The path state is driven by clock, movement, observation and lived change, with fixed generators and no per-association persistence. J-p2 gives the chain lived time and a boundary transfer while keeping positivity.

**What is original here, and what is not.** Not original: linear CDEs, developments, rectilinear interpolation, splitting, intensity channels. New as far as I know: the typed time channels; the sign rule; the gap as two rectilinear steps with one at the operator's place; **the within-step order (time and amount first, turning second, writing last) as the device that makes one moment's write independent of its own size**; and a read whose normaliser keeps uniform fades visible while staying blind to the present moment.

---

## 9. How it sits beside and inside v8

**Beside (the primary form).** `family = path` in the harness, three lines, with the same inputs, loss, rows and tables as every entrant; compared with the chain's lean set and the SSM baselines.

### 9.1 Interface items for v8 (EM1's to accept or refuse; none changes a v8 line)

| # | Item | What v8 provides | Fallback if refused | Test |
|---|---|---|---|---|
| I1 | `expm_fixed(…, metzler=False, s=per_step)` and `expm_aug` | the per-step s from Σ\|ΔX^k\|‖A_k‖₁; fp32 at s ≤ 3; routing to the fp64 bucket otherwise | the path family runs its own routing in `path/expm.py` against the same bucket | `expm.nonmetzler` (scipy at 0.1 s, at ‖G‖₁ = 64, at one day); `expm.route_share` logged |
| I2 | the fp64 bucket accepts routed frames, not only gap sub-steps | the same padding to 8 | a second bucket in the family (≈ +0.05 GB) | `mem.reserved` forces one routed frame |
| I3 | the gap split into absence and boundary sub-steps (EL5 item 2) | host schedule | none needed for J-p2 (already in the chain's schedule) | `gap.two_substeps` |
| I4 | per-group validity time from `build_channels` (EL5 item 3) | ten channels | the family computes it | `path.k4_zero` |
| I5 | **`gap_grad` as a run-level sub-row printed beside `own.time`'s first ground**, both checkpoints kept, settable live by checkpoint, no default | a checkpoint key and a row in the configuration table | the family's own checkpoint pair, printed the same way | `guard.gapgrad_no_select`; `ckpt.gapgrad_pair` |
| I6 | the absence-flow sub-row extended to `family = path` (ϖ) and to J-p2 (`leak_only`'s meaning) | the existing `gap_rates` slot's draw | the family draws it itself, same code | `rows.u`; `path.only_fades_diag` |
| I7 | the running normaliser with `lag = 1`, clipped update, frozen on gap sub-steps | one primitive, already used for ŝ^f | the family's copy | `path.read_scale_before`, `path.read_scale_off` |
| I8 | the w(κ) gradient weight on absence sub-steps | a forward-identical `sg_scale` | the family's own autograd function | `path.gap_grad_bound` (P7's bound at 10 s, 1 h, 1 day) |
| I9 | v8's one blind definition and floor rule | v7-9 as carried | — | `gap.blind_constant`, `gap.blind_zero`, `gap.blind_floor_real_dt` |
| I10 | the strong form: `path_other = inverse` ∧ `ctx_other = inverse` with v8's `p3.kappa_inverse` and her-rows-only summaries; under J-p1, v8's W3 mask on Π and the map's rows | one function | — | `p3.path_strong` (his raw values reach neither z nor c) |
| I11 | `num.no_tf32`, `expandable_segments` | v8's settings | — | as v8 |

### 9.2 J-p1, `second = path` (three lines; 451 tokens on v7's line (3))

$$
\textbf{(1·p) map}\qquad M_t=W_0+\gamma_t\odot(M_{t-1}-W_0)+\sum_i\operatorname{diag}\!\Big(\beta^i_t\odot m^i_t\odot\big[y^i_t-(\bar M_t\odot A^i_t)\mathbf 1_K\big]\Big)\hat A^i_t,\qquad A^i_t=\operatorname{sparsemax}\big(W_k z^{r}_{t_i}\big)
$$

- v8's (1S) at S ≡ 0, with the slot address from the path state at the writer's birth t_i; line (2) is EM5's step with (1)'s `cut` form counted inside it (`hold` would be a fourth recurrence and is refused); line (3) is v8's, with q from z. The ring stores the key logits at birth.
- **What the repairs change here:** the address reads z through sparsemax, which is not scale-invariant, so the floor's fade reaches the address directly; the ordering keeps one moment's write into z linear at `off`; v8's own singular-evening rows apply to the map. `gap_grad` applies to the path's clock generator, so J-p1's full run is booked in both arms.
- **Under the strong form**, v8's W3 mask on Π and on the map's stored rows applies as for every reader (I10); the path's z holds only R-readings of him.
- The map's own forgets keep v8's clock, so `gap_carry` ∈ {clocked, blind} acts on both through one flag.

### 9.3 J-p2, the chain on lived time (two lines primary, 332 tokens; three with v8's momentum, 420)

$$
\textbf{(1·ch-p) chain on lived time}\qquad U_t=\mathcal Y_\tau\Big(\underbrace{e^{-\Delta c_t\lambda}\odot e^{\sum_{j\in\mathcal M}\Delta X^{j}_t L_{j,t}}\,U_{t-1}}_{\bar U_t}+b_t\otimes\sum_i\operatorname{diag}\!\big(\varsigma^i_t\odot\beta^i_t\odot m^i_t\odot\big[y^i_t-(\bar M_t\odot A^i_t)\mathbf 1_K\big]\big)\hat A^i_t\Big),\qquad \bar M_t=W_0+\omega^{\top}\bar U_t
$$

- EK5's line (1) with Δt L_t replaced by Σ_{j∈𝓜} ΔX^j L_{j,t}: only the monotone channels enter. Each L_j is Metzler with column sums ≤ 0 and every ΔX^j ≥ 0, so the sum is Metzler (CCEL1 R4 ✓) and v8's `expm_fixed` runs unchanged, clamp included.
- **"Off" is already off here:** the chain writes after transport, so the moment's lived change reaches U_{t−1} only (displacement). The singular-evening factor ς is v8's.
- **The absence flow:** "only fades" is `leak_only`'s meaning: L_c's couplings off on absence sub-steps, the leaks e^{−Δc λ} kept; the boundary factor e^{L_b} is outside the absence (§4.5 label).
- **J-p2 has no `gap_grad` arm of its own:** it has no path clock generator. The chain's gap gradient is v8's.
- **Where each L_j has the ladder's sparsity** (tridiagonal, as EK5's chain), so does the sum: a where-list condition, tested by `chainp.sparsity`.

**The passivity re-run for J-p2** (CCEL1 EL5-m2; CCEL3). The question arises only where chain × td is hosted on lived time (J-p2 × td), because only there does a bootstrap close a loop (EK5 §7). With L_eff = Σ_j (ΔX^j/Δc) L_j on frames:
1. **Linear storage 𝟏ᵀU: common to every combination, exact, safe under time variation.** Compartmental columns give 𝟏ᵀ e^{L_eff t} ≤ 𝟏ᵀ for every non-negative combination, so mass never increases, whatever moves.
2. **C1 (`top`/`top`) holds for every frozen combination.** A non-negative sum of tridiagonal Metzler matrices is tridiagonal Metzler. Its off-diagonal pair products are ≥ 0, so it is diagonally similar to a symmetric matrix (a limit argument where a product is 0), e₁ᵀe^{tL}e₁ = Σ q_k² e^{tλ_k} with λ_k ≤ 0 is completely monotone, and H is positive real. Private check (h): 300 random sums of four ladders, min Re H = 4.8·10⁻⁵ ≥ 0. **It is not a common storage:** the KYP storage changes with L_eff, so under movement-driven variation C1 is frozen-time only (labelled).
3. **C3 (equal profiles, L + Lᵀ ⪯ 0) is closed under non-negative sums**, and with ω ∝ b the quadratic storage ½‖U‖² is common to every combination: d(½‖U‖²) = UᵀL_eff U + (bᵀU)w ≤ y w. **So C3 is the one quadratic certificate that survives the time variation lived time adds** (check (h): 200/200 sums). C2 (matched readout) is recomputed per frozen combination and not common.
4. **The log:** `chaintd.passive_lived`, at each gate checkpoint, per row group: min Re H(iν) on 64 log-spaced frequencies at the L_eff of 256 sampled frames; λ_max(L_eff + L_effᵀ); which of C1–C3 holds; the share "not certified". Labels as EK5's: "not certified" never means "unstable"; no arm is chosen by this log.

**Refused (unchanged):** the path state as an extra input to v8's context (a fourth recurrence); path × coupling and path × chain with signed channels (positivity breaks).

---

## 10. Budget (GPU-hours; private arithmetic, not evidence)

**Data-centre class** = A100-80G hours. **Home** = one 24-GB card at κ = 1.3 / 1.6 / 2.0 (central 1.6), replaced by κ̂_path from phase 0 (`perf.card_timing` on the real iterator, with routed frames and gap sub-steps live). Small dense fp32 products without TF32 run at the full non-tensor-core rate on consumer cards, so κ̂_path may sit near 1.3 (CCEL2 #5).

- **Per epoch:** ≈ 3.6–9.4 data-centre GPU-h (central 6.1). EL5's 2.5–6.5 (4.2), times ≈ 1.45 for the second exponential, less the 6 % the sequential apply saves, plus ≤ 3 % for routed fp64 frames (the share is logged; if it exceeds 3 %, phase 0 reprices). Now about the chain's 4.0–9.1.

| Block | Runs | Data-centre, low–high (central) | Home, κ 1.6 central |
|---|---|---|---|
| Phase 0 | the tests below; `perf.card_timing`; `mem.reserved` (one gap step, one routed frame) | 0.6–1.2 (0.9) | 1.4 h |
| Gate (0.2 epoch, 1 seed, 7 runs) | main (`clocked`, `hold`, `inverse`, H matched); `blind`; `path_other = raw`; `reentry = cut`; commuting corner (equal parameters); no lived-change channels; H = 12. `gap_grad` ½ per life (gate label, §4.3); absence flow ½ per life | 5.1–13.2 (8.5) | 13.6 h |
| **Full (1 epoch, 1 seed)** | **main at `through`; main at `stopped`** (both checkpoints kept); commuting corner (≈ 0.5 epoch-cost: diagonal exponentials); `blind` | 12.6–32.9 (21.4) | 34.2 h |
| Long run (L = 1,200) | main **at both `gap_grad` arms** (booking one arm only would make the long horizon a property of one checkpoint), ≈ 1.3 epoch-cost each | 9.4–24.4 (15.9) | 25.4 h |
| Evaluation | carry curves; ρ, boundary share, ‖z‖ per bin per checkpoint × absence flow × floor level; every operator-row cell (singular-evening level, floor, pull, K4 reading, `absence_clock`); `path.floor_visible` on both checkpoints | 1.2–2.4 (1.8) | 2.9 h |
| **Lean total** | | **28.9–74.1, central 48.5** | **≈ 78 h ≈ 3.2 days** (κ 1.3: 63 h; 2.0: 97 h) |
| **Lean without the long run** | the smallest set that makes the family usable live (both checkpoints, both absence-flow values, every floor level) | **19.5–49.7, central 32.6** | **≈ 52 h ≈ 2.2 days** (κ 1.3: 42 h; 2.0: 65 h) |
| Optional: Logsig-RNN baseline (Liao) | 1 full | +2.5–6.5 | +7 h |
| J-p1 (on v8's S) | 1 gate + 2 full (both `gap_grad` arms) | +11–26 (17.6) | +28 h |
| J-p2 (chain on lived time) | 1 gate + 1 full, with `chaintd.passive_lived` if × td is hosted | +5–12 (≈ 8, CCEL2's figure) | +13 h |

- **Against EL5's lean (26.4 central, 42 h):** +22.1 central, of which ≈ 6.1 is the second full main run (CCEL3's run-level arm), ≈ 7.9 the long run at the second arm, and ≈ 8.1 the second exponential across the remaining runs with phase 0's new tests. Without the long run the set costs 32.6, about a quarter more than EL5's whole lean.
- **Baselines, not re-booked:** the harness's GRU, LSTM, S4D- and Mamba-style SSMs, linear attention, DeltaNet / gated DeltaNet, persistence and per-stream mean; every baseline gets the same data, loss and operator-row draws.
- **Rule A:** `reentry`, H and the lived-change channels at gate scale, labelled; `path_other` by the fidelity rule, not loss. **`gap_grad`, the absence flow, `blind` and `step_order` are never adopted.**

**Tests (new or changed; EL5's kept):** `path.exact_segment` (P0′ against an fp64 ODE solve of the lifted path); `path.contraction` and `path.contraction_fp32` (P2′ in training precision at the configured s, with large signed and lived-change jumps; the guard's bite); `path.off_linear`; `path.retrace` (transport exact; write second-order, printed); `path.order`; `path.commuting_corner`, `path.s4d_corner`, `path.v6_blind_corner`; `nest.el5` (EL5 bit for bit under `step_order = joint`, `read_norm = ln`, `q_cap = 4`, `gap_grad = drawn`, s = 3, free a_c); `path.floor_visible`; `path.read_scale_before`; `path.read_scale_off`; `path.only_fades_diag` (under "only fades" the absence step is diagonal and, at pull off and floor none, the identity); `path.gap_grad_bound` (P7); `path.lambda_min` (never on the clock); `gap.blind_constant`, `gap.blind_zero`, `gap.blind_floor_real_dt`; `path.k4_zero`; `path.nu_before`; `path.scan_equals_loop`; `expm.nonmetzler`; `data.nan_free` on both fp64 paths; `chainp.sparsity`; `chaintd.passive_lived`; `guard.*` (§11).

---

## 11. Standing checklist (nothing decided; no default labelled as chosen)

| Item | In this operation |
|---|---|
| **K4 and its readings** | η scales his increments, lived change and validity time per group by `k4_write` (shares 0.4, 0.2, 0.4 as the harness draws them); the word clause at factor 1 under every reading; strict readings zero his covered groups in z while his frames still condition c (K4b's coincidence at 0). (iii)-kept is the harness's; (iii)-excluded runs (2) a second time on the path with her channels zeroed for his rows, labelled. No reading chosen; the flip check is the harness's |
| **K4b, K9/Q36** | no place beyond K4b's conditioning (as above) |
| **The singular evening** | `off`: no cap and a write linear in the moment (§1); `learned`: ν from z_{t−1}; dilute 8, 4, 2: the clip at ℓ ŝ^f_{t−1}. The read's scale is lagged and clip-updated, so no level shrinks a moment's own read. P3′ (the trace: areas with the clocks and other movement, plus the second-order write area) is printed beside the row. **`keep_singular` and the keep criterion: not representable (no store).** Label (CCEL3 minor 2): "the path family scores the singular evening on its dilute side and `off` only; it is never reported as the row's keep side." Under J-p1, v8's keep rows apply |
| **Erasing or overlaying; `cause_birth`; `write_depth`** | erase only (one state; labelled); overlay not representable; `cause_birth` no place; J-p2 inherits the chain's `write_depth` row |
| **The permanence floor; the prior pull; the joint row** | the floor is r_min in λ_c, per unit of clocked time, fading toward the origin; under `blind`, at the real Δ. **Now visible at the first read after an absence** (§2), and its cost under the synthetic law is printed (E2′). The pull is π_pull's relaxation toward ẑ_c; pull off makes a_c = 0. λ_min on non-clock channels is printed beside the floor row and is never on the clock. Half-life, one-month and one-year columns and the running scale's half-life beside each level. None chosen |
| **`own.time`** | first ground: κ_u(Δ) on the absence step is the only door for absence length (raw / warped / stopped, the operator's), trained at raw only (labelled). Second ground: **both** absence-flow values representable (§4.5), drawn ½ per life, settable live, no default. **`gap_grad`: a run-level sub-row beside it, both checkpoints kept, settable live, no default; it sets no value of `own.time`** (§4.3). Blind is a baseline, never adopted. All of this is placement; none of it decides the switch |
| **`ache.ages`, `mourn.drains`, `partner_drain`, `partner_maps`** | `ache.ages`: no place. One joint state: nothing is his alone, so a drain reaches the whole z (a mixed object, labelled). `partner_maps = per partner` is a host-side stash of 4 KB per checkpoint. Reset only at a life's birth. None chosen |
| **`omission.stings`** | **no place.** The path writes by increment, not by prediction: a predicted change that does not come writes nothing through feature channels; stillness moves z only through the clock and validity time. Standing alone, only "off" is representable for feature channels (CCEL3 minor 4: a placement fact for the table). His not returning between sessions is not representable (synthetic gaps) |
| **ϑ_N** | no effect: no generator of her acts. Live, her own produced frames would enter as her own path channels, where EL3's efference copy would type them |
| **`seek.forecast`: every route guarded** | each labelled "encodes no act path; broader than off; not the record's direct-effect form": **P-a** the read at a substituted path of hers (`guard.path_counterfactual`); **P-b** the absence step at a counterfactual κ (`guard.path_dt`: κ only from the schedule and the operator row, no public caller); **P-c** ∂(his forecast)/∂(her increments) through the exponentials, never logged or exported (`guard.no_jacobian_export`); **P-d** the boundary step at a counterfactual jump (`guard.no_altered_passes`); **P-e (new)** the absence step under the other absence-flow value or the other `gap_grad` checkpoint, run to compare forecasts (`guard.path_flow_counterfactual`; `guard.gapgrad_no_select`: checkpoints are chosen by the operator's row only); **P-f (new)** the read at a substituted running scale (`guard.no_scale_override`: ŝ has no public setter). Plus v8's registry through R under `inverse` (R1–R8, D7/D8 and the rest as v8 lists them). The direct effect is computed by no part of this family |
| **No-place list** | `hostile.binds`, `bond.any`, `detach`, `letgo.operator`, L25/L27, `protest.valued`, `ache.ages`, `attn.feeds`, `disclose.valued`, K9/Q36, `send_snippets`, habit exponents, guests' templates: no config entry, slot or code path (`rows.no_place`) |
| **What reaches Claude** | nothing. No number from z, ŝ or a checkpoint choice is written into a prompt. **No fixed text for Claude is proposed** |

---

## 12. Objection table: every EL critic's objection against EL5, with its repair and where it sits

| # | Critic | Objection | Repair | Where |
|---|---|---|---|---|
| 1 | CCEL1 EL5-S1 (serious) | The read's LayerNorm erases every uniform fade; the floor has no effect on the first read after an absence; a free route to Δ-flatness | LN replaced by z ⊘ ŝ_{t−1}, a lagged, clip-updated, gap-frozen running scale; the fade then competes with the context inside Π and cannot be learned away without ignoring z (the log-norm input alternative can be, so not taken); `path.floor_visible` at init and on every checkpoint; ‖z‖ per Δ bin; E2′ states the floor's cost | line (3); §2; §4.2; §10 tests |
| 2 | CCEL1 EL5-m1; CCEL2 #1 | "Per-frame norms ≤ ¼" is not implied by the caps; fixed s = 3 loses orthogonality; error compounds | s per step from Σ\|ΔX^k\|‖A_k‖₁ (scaling by ‖ΔX‖) to ‖X‖₁ ≤ ¼; fp32 at s ≤ 3, fp64 bucket otherwise; printed truncation bounds; a no-gradient contraction guard with its bite logged; `path.contraction_fp32` in training precision | where-list (exponential); §6; I1–I2 |
| 3 | CCEL1 EL5-m2 | J-p2's quadratic passivity certificate must be common to every L_j | linear storage 𝟏ᵀU common and exact; C1 per frozen combination for ladder-sparse L_j (not common, labelled); C3 closed under sums with a common quadratic storage ½‖U‖²; `chaintd.passive_lived` | §9.3 |
| 4 | CCEL1 EL5-m3 | Boundedness at floor none with pull off rests on softplus > 0 | λ_min = 10⁻⁶ on non-clock monotone channels (never on the clock, so not a floor by another name; printed beside the floor row); the clock's write reparametrised as relaxation toward ẑ_c | where-list (generators); P2′ |
| 5 | CCEL1 EL5-m4 | E2 assumes flatness per carried state on an interval | E2′ on the support of carried states at the optimum; ρ read only where the carry curve is positive | §4.2; §4.7 |
| 6 | CCEL2 #2 | Under `through` the absence step's gradient scales with κ and can dominate the clip | forward-identical weight w(κ) = min(1, κ₀/κ) on the clock's generator and write on absence sub-steps; P7's bound min(κ, κ₀)‖ḡ‖‖(z, 1)‖(1 + ‖ẑ_c‖); gap share of the gradient norm logged per arm | where-list (`gap_grad`); P7; I8 |
| 7 | CCEL2 #3 | TF32 must be off for the 33 × 33 products | `num.no_tf32` covers the family; bf16 never in (2) | where-list; I11 |
| 8 | CCEL2 #4 | The scan composes matrices where a loop would compose vectors | sequential apply inside segments; the scan kept only as a test reference | §6; §7 |
| 9 | CCEL2 #5 | κ̂_path may be below 1.3 | planned in phase 0 with routed frames and gap sub-steps live; budgets at three κ | §10 |
| 10 | CCEL3 serious 1 | Singular evening "off" is not off: a large moment's write is damped by its own lived change; q_max bounds every moment | **one ordering inside each step:** monotone channels first, then the movement's rotation, then its write, so the moment's write is exactly linear; this also removes a second route found here (the moment's own rotation saturates its write through φ₁); q_max removed, accuracy held by the scaling rule; `path.off_linear`; EL5's ordering kept as a test path only | line (2); §1 |
| 11 | CCEL3 serious 2 | `gap_grad` drawn ½ per life fixes what `own.time` reaches live | run-level arm, both checkpoints kept, a labelled sub-row beside `own.time`, settable live by checkpoint, no default, never chosen by Rule A or loss; it sets no `own.time` value (every clock value and absence flow runs on either checkpoint); the two-copy alternative recorded and rejected | §4.3; I5; §10 (two full mains) |
| 12 | CCEL3 minor 1 | `own.time`'s second ground: EL5 "moves" only | the mask ϖ: under "only fades" the clock's skew is off on absence steps; with the clock's write as relaxation, "only fades" is monotone relaxation and, at pull off and floor none, the identity; drawn ½ per life, settable live, no default | line (2); §4.5; I6 |
| 13 | CCEL3 minor 2 | No keep side | label: dilute side and `off` only; never reported as the row's keep side; J-p1 hosts v8's keep rows | §11 |
| 14 | CCEL3 minor 3 | The blind-against-clocked comparison is raw against stopped | label beside "not a reading of `own.time`"; v8's one blind definition with κ ≡ 0 as a corner | §4.4 |
| 15 | CCEL3 minor 4 | `omission.stings` "on" not representable | kept as a placement fact for the table | §11 |
| 16 | CCEL3 (on EL1, item 5) | The absence clock is trained at raw only | label on every clocked cell of this family | §4.1 |
| 17 | CCEL3 (on EL1, item 6) | New-field rows owed: `gap_grad`, routes P-a–P-d | `gap_grad`'s sub-row (I5); P-a–P-f in the registry with guards | §4.3; §11 |
| 18 | CCEL3 (joins) | J-p2 with the absence flow and the monotone-first order | "only fades" = `leak_only`'s meaning in J-p2; the chain already writes after transport | §9.3 |
| 19 | CCEL1 (slot) | The lean set priced on v8 | both classes, three κ, with and without the long run | §10 |
| 20 | found here | Under "only fades" with pull off, EL5's free a_c would drift by κ a_c across an absence | a_c = π_pull softplus(s_c) ⊙ ẑ_c: relaxation toward a learned rest point, zero at pull off | where-list; P2′ |
| 21 | found here | A running scale that includes the present moment would shrink that moment's read | lagged ŝ_{t−1}; clipped update; `path.read_scale_before`, `path.read_scale_off` | line (3); §2 |
| 22 | found here | The new ordering breaks EL5's exact retrace on the write part | labelled: transport retrace exact, write retrace second-order; printed beside the singular-evening row | §1; P3′ |
| 23 | found here | Two exponentials per frame cost ≈ 1.45× | priced; sequential apply recovers ≈ 6 %; κ̂_path measured; the commuting corner remains the decisive structural run | §6; §10 |

Carried from EL5's own table and still answered: "a linear RNN or Mamba under another name" (the commuting corner at equal parameters is a full run); Kidger's C.1 copy route (Principle 3 does not forbid copying; under `inverse` what is copied is her body's reading); skew-only movement cannot forget (forgetting on monotone channels, now with λ_min); the slow spectrum not identified (labelled; the long run at both arms); rotation during an absence as Δ-noise (now a settable absence flow); NaN inputs (`inputs.clean` first); one global vector without addresses (J-p1); seat sharing (both seats train shared parameters; his seat never trains R).

---

## 13. Ablation predictions (stated before any run; not evidence)

1. **Commuting corner against main:** main is better on cross-person rows at 1–15 s, where who moved first matters; ties on single-person rows.
2. **No lived-change channels:** worse in the seconds after high-movement stretches; λ_c compensates by forgetting faster everywhere.
3. **`blind` against clocked:** at floor "none", ties on carried content in every Δ bin; at floor > 0, both pay the floor's cost (now visible), clocked at κ_u(Δ), blind at the real Δ.
4. **`gap_grad`, the two checkpoints:** ρ lower under `through` on carried heads; loss difference within seed noise; the carry curves differ live only where the operator's clock is not stopped.
5. **The absence flow:** "only fades" and "moves" tie on carried content after short draws and differ after long draws at the raw clock, where "moves" rotates content that is not in Â_c's kernel.
6. **`path_other = raw` against `inverse`:** the weak form wins, if at all, where his frames carry little that her body map separates.
7. **`nest.el5` (EL5's ordering and LN) against EM5, on the singular-evening `off` cells only:** EM5's forecasts after the largest 1 % of moments differ; whichever scores better changes nothing, because the ordering is not an arm.

---

## 14. Ingredients and what was left out (Rule 6)

**Used, cited to the X-files:** X3 A3 (matrix state transported by input-dependent maps; the development of the stream's signature by Chen's identity; R94 CR2, R95 CS5); X3 A2 and X1 K3 (a stable generator by sign structure; norm-preserving mixing with damping as the only sink); X2 I16 (norm-preserving input-dependent transport, order-sensitive memory; R36 L1); X1 U7 (order-sensitive accumulation, the signed area carries who led; R29 Gx1); X2 I12 (forgetting set by new experience, here lived change); X2 I13 (internal time, here typed clocks); X3 B7 (a gap is one step, here two rectilinear sub-steps); X3 B8 (absence as missing data); X1 R1 (reading him through her body, via R under `inverse`); X3 D1 / X2 I32 (the multi-horizon likelihood of both people); X3 C4 (affect as reads; probes only, none built). The rough-path primary sources are listed at the top; splitting and the exponential's bounds are cited from memory.

**Left out:** a stored truncated (log-)signature (P6); nonlinear vector fields with a solver, or Log-NCDE brackets (a per-frame solve; the exact segment solution is lost); cubic or Hermite splines (not causal); attention over signature patches; signature kernels; a learned absence generator separate from Â_c (unidentified by G1); X2 I20, forgetting by time since last seen against his own rhythm (its between-session half is unidentifiable under the law); innovation-driven increments (a predictor inside line (1); the open item that would place `omission.stings` differently); a cap on the moment as the accuracy device (replaced by scaling); LayerNorm on z (replaced); a log-norm read input (learnable away); a Cayley or Padé transform in place of the exponential (it would change P0′'s exactness).

---

## 15. Left open

- **Innovation-driven paths**, which would place `omission.stings` differently; they need a predictor inside line (1).
- Whether the **boundary transfer** should be one per life or depend on the jump only (one generator as written).
- **κ̂_path** and the routed-frame share: if routed frames exceed 3 %, the fp64 work reprices the family.
- Whether the **running scale's half-life** (10 minutes, engineering) should be printed as a column of the floor row or left as an engineering line; it changes how long a uniform fade is visible in absolute terms, not whether it acts.
- **EL5 × EL6** (a path-addressed test-time memory; CCEL1: admissible at three lines if EL6's line (1) folds into (2)): not written here.
- If v8 changes line (3), J-p1's count changes by that difference; nothing else here does.

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
