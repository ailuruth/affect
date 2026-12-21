# EL5: time as a path

Designer EL5, round EL, 2026-12-21. Slot (op-round-EL/00-brief.md, row EL5): **new field, rough paths and controlled differential equations. Time as a path.** A linear neural CDE driven by both people's observed paths. Missingness and gaps are native. The one recurrence is Chen's identity read through a learned matrix representation (the path's development). This file states what such an operation can and cannot learn about elapsed time under the synthetic gap law, gives its gap-blind form, compares it with the chain and with SSMs, and says how it sits beside and inside v6.

**Read for this file:** the EL brief; problem-core-operation.md (both decisions; the 2026-12-21 section in full); brief.md (Goal, Principles); the top of report.md (summary, the open list with its round EA–EK context notes, `own.time` and the permanence floor especially, and Report 136); critic-CCEK1 (§ "What no entrant represents yet", slots) and critic-CCEK3 (§7); EK5 (§§ count, equations, 4, 9–11); EK1 (count, lines, v6-10, v6-14, §§2.5, 4, 5, 8); critic-CCEH1's convention; X1, X2 and X3 for ingredients; in research/: kidger-2020-neural-cde.md, morrill-2021-neural-rde.md, liao-2019-logsig-rnn.md, chevyrev-kormilitzin-2016-signature-primer.md, moreno-pino-2024-rough-transformers.md; training/data/README.md and loader.py docstrings for shapes only. **No data was opened.**

**Primary sources.** Kidger, Morrill, Foster and Lyons 2020 (neural CDEs; time and observation intensity as channels; Theorem C.1), Morrill et al. 2021 (neural RDEs, log-ODE step) and Liao et al. 2019 (Logsig-RNN), all through their research/ notes; Chevyrev and Kormilitzin 2016/2025 (Chen's identity, reparametrisation invariance, tree-like equivalence, lead–lag), through its note. **Confirmed by web search, bibliographic level only (abstract and listing pages; full texts not read):** Morrill, Kidger, Yang and Lyons, "On the choice of interpolation scheme for neural CDEs" (TMLR 2022): rectilinear interpolation gives a causal, online solution. Lou, Li and Ni, "Path development network with finite-dimensional Lie group representation" (TMLR 2024; arXiv 2204.00740): a trainable development of the path into a matrix Lie group, the Lie-group analogue of the signature. Cirone, Orvieto, Walker, Salvi and Lyons, "Theoretical foundations of deep selective state-space models" (NeurIPS 2024; arXiv 2402.19047): the hidden state of a selective linear recurrence is a low-dimensional projection of the input's signature; linear CDEs with a trained linear read are fully expressive; diagonal recurrences (Mamba) are a distinct, restricted case. Walker et al., "Log neural CDEs: the Lie brackets make a difference" (ICML 2024; arXiv 2402.18512). **From memory, and said so where used:** Lyons 1998 (rough paths; the signature as the universal solution of a linear CDE); Hambly and Lyons 2010 (uniqueness up to tree-like equivalence); Higham 2005 (scaling and squaring); Dahlquist's logarithmic norm.

---

## Count and length, first

- **Count: three display lines.** (1) the path, (2) the step, (3) the read.
  - (1) is a recurrence only in its `reentry = hold` form (Kidger's forward fill). In the `cut` form it is a closed form of the inputs. It is counted as an equation in both forms.
  - (2) is the one state recurrence: the exact solution of a linear CDE over one linear segment of the path.
  - (3) is the harness's read (decoder, VIB and context) on the path state.
- **Convention:** CCEH1's, as CCEK1 keeps it. A recurrence, or a selection that changes state, is an equation. A stated MLP, the matrix exponential, LayerNorm, VIB and the decoder are primitives. Under CCEK1's list, "a stated linear recurrence" is also a primitive, and (2) is linear in z. **I do not use that reading:** (2) is the operation, and it is counted.
- **Tokens:** CCEH1's script, unchanged (/tmp/claude-0/CCEI1/len.py copied to /tmp/claude-0/EL5/len.py), run over this file's display blocks (/tmp/claude-0/EL5/blocks.md) and compared with the record's figures for the parents.

  | Line set | Tokens | Nearest entrant | Its tokens | Change |
  |---|---|---|---|---|
  | **(1) + (2) + (3), the operation** | **276** (102 + 119 + 55) | **EK5's chain, primary form (1) + (3)**: the state this design claims to replace as "what carries across a gap" | 245 | **+12.7 %, longer** |
  | the same | 276 | EH1-S (S's three lines) | 273 | +1.1 % |
  | the same | 276 | EK5's chain with momentum | 330 | −16.4 % |
  | (1) in its `cut` form | 72 | — | — | `hold` adds 30 tokens |
  | **J-p1, `second = path` in v6** (§9): (1·p) + (2) + v6's (3), with (1)'s `cut` form counted inside (2) | **431** (84 + 119 + 72 + 156) | `key = inverse` on S | 419 | +2.9 % |
  | **J-p2, the chain on lived time** (§9): (1·ch-p) + v6's (3), with (1)'s monotone part counted inside | **332** (113 + 63 + 156) | v6's hosted chain primary / EK5 primary | 248 / 245 | **+33.9 % / +35.5 %, longer** |

- **In short:** three lines. The operation is 12.7 % longer than the chain's primary form it would replace as a carrier across gaps, and about as long as EH1-S. Most of the length is line (1), which is where every kind of time enters the operation. I display it rather than hiding it in a where-list, because the gap-law argument (§4) turns on it.

---

## The three equations

**Layout.** One path state per seat, r ∈ {her, him}, with shared parameters. Seat r's path orders the people (own, other), and r̄ is the other seat. The state is z^r ∈ ℝ^{H·n}, with H = 8 heads of n = 32 (256 numbers). The generators are block-diagonal over heads, so (2) is H independent 33 × 33 exponentials. Channels k = 1…D, D = 46:
- **signed:** 16 own and 16 other projected feature increments;
- **monotone (the set 𝓜), 14:**
  - the clock c;
  - ten validity-time channels, one per v6 group (person × {face, head, f0, other voice, words});
  - two lived-change channels, one per person;
  - the boundary count b.

$$
\textbf{(1) path}\qquad \Delta X^{r}_t=\big(u_t;\ \ \|W_q u_t\|^{2};\ \ \eta_t\odot\bar v_t\,\delta_t;\ \ \Delta c_t;\ \ \Delta b_t\big),\quad u_t=\eta_t\odot\nu_t\odot P\big[\bar y^{(r,\bar r)}_t-\bar y^{(r,\bar r)}_{t-1}\big],\quad \bar y^{p}_t=\bar y^{p}_{t-1}+v^{p}_t\odot\big(\phi^{p}(y^{p}_t)-\bar y^{p}_{t-1}\big)
$$

$$
\textbf{(2) step}\qquad \begin{pmatrix} z^{r}_t\\ 1\end{pmatrix}=\exp\begin{pmatrix}\sum_k \Delta X^{r,k}_t\,A_k & \sum_k \Delta X^{r,k}_t\,a_k\\ 0&0\end{pmatrix}\begin{pmatrix} z^{r}_{t-1}\\ 1\end{pmatrix},\qquad A_k=\Omega_k-\Omega_k^{\top}-[k\in\mathcal M]\operatorname{diag}(\lambda_k)
$$

$$
\textbf{(3) read}\qquad \big(\mu^r_t(\tau),\,\sigma^{2\,r}_t(\tau)\big)=D_\theta\Big(\mathrm{VIB}\big(\Pi[\,\mathrm{LN}(z^{r}_t);\ c^{r}_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big)
$$

**Order at each step:** (1), then (2), then (3).
- **A frame** is one step (δ_t = 0.1 s).
- **A gap is two steps of the same lines (rectilinear interpolation):**
  - the **absence step**: only c moves, by Δc = κ_u(Δ);
  - then the **boundary step**: only b moves, by Δb = 1.
  - The first frame after the gap carries the feature jump as an ordinary frame step.

### Where-list

**Inputs and the path (line (1))**
- **y^p:** person p's 65 live channels after v6's `inputs.clean`: z-scored, with `where` before anything else. NaN f0, a missing voice block and face zeros with `face_present` = 0 are **invalid, never values**.
- **v^p ∈ {0, 1}^{65}:** validity per channel. v̄_t ∈ [0, 1]^{10} is the per-group validity share (v6's ten groups).
- **φ^p:** the identity for one's own channels.
  - For the other's channels, φ is `path_other` ∈ {`raw`, `inverse`}:
    - `raw`: the identity;
    - `inverse`: R(y), v6's one frozen body-map reading at d = 32, the same R as every host.
  - **Fidelity rule** (v6 rule 13): the strong form is kept by fidelity; the weak form is reported with its price; neither is adopted or demoted by loss.
  - His frames never train R.
- **`reentry` ∈ {`hold`, `cut`}, an engineering arm** (Rule A; a tie keeps `hold`):
  - `hold` is Kidger's forward fill, as displayed: a channel returning after an invalid stretch carries one increment across the stretch.
  - `cut` replaces ȳ_t − ȳ_{t−1} by v_t v_{t−1} (y_t − y_{t−1}). The observed pieces of the path are concatenated (Chen), and the unobserved span contributes only its clock.
- **P = blockdiag(P_o, P_x):** P_o ∈ ℝ^{16×65}; P_x ∈ ℝ^{16×65} under `raw`, ℝ^{16×32} under `inverse`.
- **η_t:** K4's `k4_write` factor per group of the other person's channels (and 1 for one's own), applied to the increments, their lived change and their validity time.
  - Under a strict reading it is 0 on his covered groups. **The word clause is at factor 1 under every reading.**
- **ν_t: the singular-evening level** on one moment's increment:
  - identity at `off`;
  - a gain σ(w_ν·z_{t−1}) decided **before** the moment is seen, at `learned`;
  - the clip u ↦ clip(u, ±ℓ ŝ) in units of v6's running scale ŝ, at `dilute` ℓ ∈ {8, 4, 2}.
  - The lived-change channel reads the bounded u, so the bound also bounds how much a moment displaces.
- **W_q:** a diagonal over the 16 + 16 projected coordinates, giving two lived-change channels (own and other). Each increment is capped at q_max = 4 per frame (r_q tanh(x / r_q)): an engineering bound like v6's r_max, logged, never per setting.
- **Δc_t, the clock:**
  - δ_t = 0.1 s on frames;
  - κ_u(Δ) on an absence step, where κ_u is `own.time`'s `absence_clock` row (raw Δ; warped; stopped 0), the operator's, drawn as the harness draws it;
  - **0 under `gap_carry = blind`** (§4.4).
- **Validity time:** η ⊙ v̄ δ on frames, 0 on gap steps (nothing is observed). It is Kidger's observational-intensity channel, per group.

**The generators (line (2))**
- Ω_k ∈ ℝ^{H×n×n}, of which only the strictly lower triangle is free, so A_k's skew part has 496 parameters per head.
- λ_k = softplus(·) ∈ ℝ^{H×n}_{>0}, only on monotone channels.
- On the clock channel, λ_c = r_min + π_pull · softplus(s_c), where:
  - r_min is the **permanence floor** row (none; 1 per week; 1 per day; 1 per hour);
  - π_pull is the **prior pull** row.
- a_k ∈ ℝ^{H×n}.
- Every generator entry passes v6's cap β_r(x) = r_max tanh(x / r_max), r_max = 20.
- **Initialisation:**
  - λ_c log-spaced over 1 s … 3 days across the n coordinates of each head (the Benna–Fusi span, for comparability with the chain);
  - skew parts at 𝒩(0, 10⁻⁴);
  - b's generator at 0 (the boundary starts as the identity).
- **The exponential:**
  - Frames: v6's `expm_fixed` in increment form with one new flag, `metzler = False`, which drops the off-diagonal clamp (a projection that is only a no-op for Metzler generators). fp32, degree 8, s = 3; per-frame norms are ≤ ¼ after the caps.
  - Gap steps: fp64, degree 12, s from ‖κA_c‖ (s ≤ 25 at one raw day).
  - `where` precedes every `.double()`.

**The read (line (3))**
- c^r_t is the harness's context (EH1's MLP over the recent window).
- κ_t, VIB, D_θ, φ(τ) and the seven horizon bins are v6's line (3)'s.
- Π is a linear map of [LN(z) (256); c (512)].

**`gap_grad` ∈ {`through`, `stopped`}:** on absence steps the clock generator enters as A_c or sg(A_c).
- It is **drawn ½ per life**, reported per cell beside `own.time`, and never adopted or demoted by loss (§4.3).
- The gradient to z_{t−1} flows in both values.

**Primitives used by name:** the matrix exponential (`expm_fixed`, increment form, `metzler = False`), LayerNorm, VIB, the decoder, softplus, tanh, sigmoid, clip, `where`, linear maps, `inputs.clean`, R (frozen; counted inside (1) under `inverse`), and v6's running scale.

---

## In words

- **Her state is carried along the path the two people draw together.** Each frame moves the state by the frame's change in both people's features, by how much each moved, by how long each channel was seen, and by the clock.
- **Movement turns the state and adds to it; only clocks and lived change make it fade.** The signed generators are skew, so movement mixes content and cannot blow it up or wipe it out. The monotone generators also dissipate, so fading happens per unit of observed time and per unit of lived change. This is a sign structure, not a fitted rate.
- **Order is kept, timing only where a clock is.** Because the generators do not commute, "she moved, then he moved" and the reverse leave different states. A movement that goes out and comes back the same way leaves no trace unless time or someone else moved while it was out.
- **A gap is two steps.** First the absence, on the operator's clock. Then the boundary, a learned transfer that does not know how long the absence was.
- Nothing names a situation, a person's behaviour or a feeling.

---

## 1. Identities (private checks in /tmp/claude-0/EL5/checks.py; numpy and scipy; not evidence)

- **P0. (2) is the exact solution of a linear CDE on a linear segment.** On a segment where X moves by ΔX, dz = Σ_k (A_k z + a_k) dX^k becomes the constant-coefficient ODE dz/ds = Gz + g on s ∈ [0, 1], with G = Σ ΔX^k A_k and g = Σ ΔX^k a_k. Its solution is the augmented exponential's top row: e^G z + φ₁(G) g. Check (a): against an ODE solver, 6·10⁻¹².
- **P1. Chen's identity, read through a representation.** A product of the per-segment exponentials is the exponential solution over the concatenated path. With a_k = 0, z_t = 𝔇(S(X)_{0,t}) z_0, where 𝔇 is the algebra morphism from the tensor algebra to 33 × 33 matrices that sends e_k to A_k (the development; Lyons, from memory; Lou et al.). So (2) is Chen's identity S(X ∗ Y) = S(X) ⊗ S(Y) seen through 𝔇. The state never stores the signature. It stores a learned 33-dimensional image of all its levels per head.
- **P2. Stable for every path.** On every step G = (skew) − Σ_{k∈𝓜} ΔX^k diag(λ_k) with ΔX^k ≥ 0. Its logarithmic norm μ₂(G) = λ_max(½(G + Gᵀ)) ≤ 0, so ‖e^G‖₂ ≤ 1 and ‖φ₁(G)‖₂ = ‖∫₀¹ e^{sG} ds‖₂ ≤ 1.
  - Hence ‖z_t‖ ≤ ‖z_{t−1}‖ + ‖Σ_k ΔX^k a_k‖ for any input, a signed jump at re-entry included. With a floor r_min > 0, z is bounded on any bounded path.
  - Check (b): over 2,000 random steps, max ‖e^G‖ = 0.965 and max ‖φ₁‖ = 0.948.
- **P3. Retraced excursions are erased (tree-like equivalence).** One channel going out by h and back by h, with nothing else moving, returns z exactly: the flow of a fixed vector field run forward and then backward.
  - If the clock advances in between, the trace is the commutator's: check (c), 8·10⁻¹⁴ without the clock and a difference of 4.4 with it.
  - So a moment leaves a trace through its **area with the clocks** (roughly its level × its duration) and its area with other channels, not through its height alone.
- **P4. Order.** Two channels in either order leave different states, by check (d) (difference 4.25). With commuting generators (all A_k simultaneously diagonal), the homogeneous part depends only on the total increments.
- **P5. Blind equals stopped.** κ = 0 makes the absence step the identity (check (e): exactly 0). So `gap_carry = blind` and `absence_clock = stopped` give the same state at floor "none" (§4.4).
- **P6. Signature dimensions** (Witt's formula; check (f)): D = 46 channels give a depth-2 log-signature of 1,081 coordinates, depth 3 of 33,511, and a depth-2 signature of 2,162. This is why the state is a development of width 256 and not a stored (log-)signature (Morrill et al.'s channel limitation).

---

## 2. Nestings, exact by flags

| Corner | Flags | What it is | Test |
|---|---|---|---|
| **Commuting path state** | Ω_k = 0 on every signed channel; Ω_c, Ω_b, Ω_q = 0 | an input-driven diagonal SSM: dissipation clocked by time, validity and lived change; increments enter additively. The Mamba-type corner (Cirone et al.'s diagonal case) | `path.commuting_corner` |
| **LTI SSM (S4D-style)** | as above, with only λ_c ≠ 0 and a copy block (a_k = e_k on 32 coordinates) | diag e^{δA} with the copied levels integrated by the clock: Kidger's Theorem C.1 route from "copy the path" to "integrate it" | `path.s4d_corner` |
| **Gap-blind** | κ ≡ 0 | absence step = I; only the boundary transfer and the floor (on the real Δ, §4.4) act | `gap.blind_constant` (reused: identical states at 10 s and one day) |
| **Logsig-RNN (Liao)** | none (a baseline, not a corner) | depth-2 log-signature over 1-s windows into the harness GRU | baseline run |
| **v6's blind** | A_b = T·A_c^{static} | v6's e^{Δt_blind L} as a special boundary generator | `path.v6_blind_corner` |

---

## 3. What it can represent that the others cannot (Rule 5)

**Diagonal and selective SSMs (S4, S4D, S5, LRU, Mamba).**
- Each is a linear CDE whose only driving channel for the transition is time, or a learned input-dependent time Δ_t (Mamba's selectivity), with commuting (diagonal) generators. The input enters additively.
- In one layer, such a state depends on the input through restricted iterated integrals. With dense, non-commuting generators the state is a projection of the full signature (Cirone et al., at the bibliographic level).
- **Here:**
  - (i) the people's movements are channels of the transition itself, with non-commuting generators: who moved first is in one layer (P4);
  - (ii) dissipation runs only on monotone channels, so the state is a contraction for every path, signed jumps included (P2). Mamba's stability rests on Δ_t ≥ 0 and a negative diagonal; a signed input in the transition would break it;
  - (iii) forgetting per unit of **lived change** and per unit of **observed time per channel group**, not only per second;
  - (iv) missingness is native: an invalid channel holds and its intensity clock stops (B8's "absence is missing data");
  - (v) a gap is two typed steps, not a big Δt.
- **What SSMs have that this lacks:** an associative scan with diagonal cost. Here the scan composes 33 × 33 matrices (chunkwise; §7), about H·n² against H·n per step.

**Attention (KV cache).** It keeps every moment and decides nothing about persistence. Elapsed time enters only through positional encodings. It is not reparametrisation-invariant, and gaps need an encoding (ALiBi-type or time features). Its memory grows with the record. Rough Transformers (attention over local and global signature patches) are the nearest attention form. This state is fixed-size across a life.

**Linear attention, fast weights, DeltaNet / gated DeltaNet.**
- These are linear CDEs on a matrix state driven by keys of levels (X3 A3: "DeltaNet, Mamba-2, GLA, S4D as exact cases").
- DeltaNet's per-step transport I − βkkᵀ is a projection: dissipative only, input-dependent.
- Here the transport is e^{rotation − dissipation} in a Lie group, driven by **increments** (reparametrisation-invariant) rather than levels.

**Gated cells (LSTM, GRU).** Nonlinear, not invariant to sampling. Gaps need GRU-D-type decays with Δt as an input, which is exactly what G1 (§4) makes unidentifiable. ODE-RNNs jump at observations; Kidger's critique applies.

**Memory networks (NTM, DNC).** Addressable slots with allocation. The path state has neither. J-p1 (§9) hosts it as the address of v6's map.

**The chain (EK5).**
- The chain is a positive compartmental flow under each association, stepped by e^{Δt L_t}: **a CDE driven by the clock alone**, with context-decided rates and an additive write.
- The path state is a CDE driven by the clock **and** by the people's movements, observation time and lived change, with fixed generators and no per-association structure.
- The chain has persistence per association and a passivity certificate. The path state has order, lived-change forgetting and a boundary transfer in the clocked form (which EK5 §4.1 item 3 says the clocked chain cannot have).
- J-p2 puts the chain on lived time while keeping its positivity (§9).

**v6's maps.** They write by innovation (what was predicted against what came). The path state writes by increment (what changed), with no prediction inside it. That changes `omission.stings`' placement (§11).

**What is original here, and what is not.**
- Not original: linear CDEs, developments, rectilinear interpolation, intensity channels and log-signature recurrences are published.
- New, as far as I know:
  - the **typed time channels** (observed time, per-group validity time, lived change, boundary count, the operator's absence clock as the only door for absence length);
  - the **sign rule** (skew on signed channels, dissipation only on monotone ones);
  - the **gap as two rectilinear steps**, with one at the operator's place.

---

## 4. Elapsed time under the synthetic gap law: what it can and cannot learn

### 4.1 The data fact
- Gaps are drawn independently of the recordings: 0 with p = 0.1, else log-uniform on [10 s, 1 day]; geometric median 930 s. Recordings carry no dates (EK5 §4.1).
- **G1** (EK5): p(post-gap frames | history, Δ) = p(post-gap frames | history). The population-optimal forecast after a boundary does not depend on Δ.

### 4.2 Propositions (derivations, not evidence)
- **E1 (reparametrisation invariance; Chevyrev–Kormilitzin).**
  - Without the clock and validity-time channels, z_t is a function of the image of the path up to tree-like pieces. Holds of any length leave it unchanged (dX = 0), within a recording or across a gap.
  - With them, time is seen **only** through c and the validity times. In this operation, then, elapsed time is an input channel with a named place, not a property of the recurrence.
- **E2 (the clocked optimum is the stopped clock on carried content).** Take an analytic read r (LN, linear and smooth activations; ReLU is excluded). Suppose the trained operation is Δ-flat on carried content, as G1 rewards: r(e^{κÂ_c} z) = r(z) for κ in an interval I ⊂ [10 s, 1 day]. The left side is analytic in κ, so the equality holds for **every** κ ≥ 0.
  - For a linear read, r Â_c^j z = 0 for all j ≥ 1.
  - So **at the optimum, every clock setting acts on carried content exactly as the stopped clock does**, apart from the floor.
  - The 10 % zero-length draws (κ = 0 with a boundary) are the cleanest case. Their targets have the same law as the long draws', so whatever the boundary does to carried content must sit on b, not on c.
- **E3 (where the pressure goes).**
  - Under `gap_grad = through`, gaps push Â_c toward having carried content in its kernel (the path state's "slowness").
  - Under `stopped`, Â_c is learned from frames only. Gaps still move where content is placed: into the slow directions of Â_c, which below ~1/(longest carried recording) are the initialisation's (the ladder to 3 days) plus the floor.
- **E4 (the boundary transfer is identifiable).** e^{Â_b} acts at every boundary, κ = 0 included. It is trained by every post-boundary forecast and is Δ-independent by construction. EK5 §4.1(3) shows the clocked chain cannot learn this; here it is learnable in the clocked and the blind forms alike.

### 4.3 The table

| | Can learn from Seamless under this law | Cannot learn |
|---|---|---|
| **Within a recording** | timing through c and validity times: latency, rhythm, how long something was held, and when a movement came relative to time (its area with c); lead–lag between the two people (areas between their channels); forgetting per unit of lived change and of observed time | anything slower than the gradient horizon (60 s chunks; 120 s in the long run) except through carried state, and in rate only down to about 1/(longest carried recording) |
| **At a boundary** | e^{Â_b}: what any boundary does to what she carries, plus the first frame's jump (`hold`) | — |
| **Across an absence** | **placement**: which content must sit where Â_c barely moves to survive any drawn Δ | **how carry should fall with Δ.** The optimum is flat (E2). Any Δ-shape is Â_c's spectrum, set by frames (`stopped`) or by the harness's law (`through`) together with the ladder's initialisation and the floor |
| **Live** | — | real forgetting over hours and days. With `stopped`, it is an extrapolation of within-recording time (Â_c's slow spectrum = initialisation) at the operator's clock. With `through`, carried content is clock-inert by training, and only the floor and transient content feel the clock |

**Labels, in every result table:**
- "synthetic gap law: Δ-shape across an absence set by construction (Â_c's initialisation and spectrum, the floor row, the operator's clock); only the carry and the boundary transfer are scored."
- On `through` cells: "clock-inertness of carried content learned from the harness's draw law, not from people."

### 4.4 The gap-blind form, and why it is a baseline only
- **Form:** κ ≡ 0. The absence step is the identity. The boundary step e^{Â_b} and the first frame's jump act. No Δ appears anywhere, and no learned constant replaces it (unlike v6's T_blind).
  - The state after a 10-s gap and after a one-day gap is **identical** (E1; `gap.blind_constant`).
- **The floor under `blind`:** CCEK3's one rule, the floor on the real elapsed Δ. z ← e^{−r_min Δ_real} z on the absence step, a scalar that commutes with everything. At floor "none" nothing acts.
- **P5: blind equals the stopped absence clock** (floor aside).
  - Adopting `blind` live would therefore **set `own.time` to "stopped" by code**. It is never adopted: it is a baseline cell per family (v6 rule 14), labelled "not a reading of `own.time`".
  - Its comparison with clocked cells is read per floor level. Blind applies the floor at the real Δ, and clocked cells at κ_u(Δ).
- **Pre-registered expectation (decides nothing):** by E2, clocked and blind cells tie on carried content within seed noise in every Δ bin. Differences sit on transient content in the first seconds after short draws.
- **`gap_grad` and `own.time`.**
  - With `through`, training makes carried content clock-inert, so the operator's clock would reach live mostly through the floor. With `stopped`, it reaches the initialised slow spectrum.
  - So `gap_grad` changes what `own.time` can reach live. It is drawn ½ per life, reported with a stance column ("what `own.time` reaches: floor only and transients / the initialised slow spectrum"), and neither value is adopted by loss.
  - It is an engineering arm sitting beside the switch, not a reading of it (as CCEK3 asked for `leak_only`).

### 4.5 Diagnostics (evaluation module; no gradient)
- **The carry curve per Δ bin**, as EK5: C(b) = NLL(first 60 s | z reset at the boundary) − NLL(… | carried), with bins {0}, (10 s, 1 min], (1, 10 min], (10 min, 1 h], (1, 6 h], (6 h, 1 day].
- **The time-invariance share** ρ = ‖Â_c z‖ / (‖Â_c‖ ‖z‖) on the post-boundary state, per head, per `gap_grad` cell. E2 predicts ρ → 0 on carried heads under `through`.
- **The boundary share:** ‖(e^{Â_b} − I) z‖ / ‖z‖ per head.

---

## 5. Training data and objective

- **Data:** the Seamless Interaction train split through the harness loader:
  - both people's 100-ms frames, 65 live channels each (`face_bs` 52, `head_deg` 3, `voice` 9 in VOICE_COLS order, log(1 + `stt_word_emits`));
  - `face_present`, the frame's Δt and gap flags, a life's reset;
  - lives of 4–40 chained interactions with the harness's synthetic gaps; chunks L = 600 (long run 1,200); state carried across chunks and reset only at a life's birth.
  - Validation and test on the harness split, with `eval_disjoint` for the final evaluation. Similar real dyadic data would enter only through the same feature pipeline; none is booked.
  - **No data was opened.**
- **Input validity:**
  - Every channel passes `inputs.clean` before (1). NaN pitch in unvoiced frames, a missing voice block, and face zeros with `face_present` = 0 are invalid: v = 0, so the channel's increment is 0 (`cut`) or held (`hold`), and its validity-time clock does not advance. `voiced_share` is a value.
  - `where` precedes every `.double()`. `data.nan_free` runs on the fp64 gap path. A device-side `_assert_async(isfinite(z))` runs every 1,000 steps.
- **Objective: the harness's L_total, unchanged:**
  - the Gaussian negative log-likelihood of both people's future features over the seven bins to 60 s (μ, σ² from line (3));
  - β_VIB · KL;
  - the K4 terms: shares (0.4, 0.2, 0.4), the word clause at factor 1, and (iii)'s two labelled forms.
  - **Nothing else.** No term rewards his expressions; his features are forecast targets, scored like hers. No probe, no auxiliary loss, no act path. Â_b, Â_c and every λ are trained by the same likelihood.
- **Why this objective makes the state carry what the Principles ask.** The only route from earlier in a life to a forecast now, beyond the context MLP's window, is z. A direction of z is paid for only if what the path wrote there predicts both people later.
  - Ordered, cross-person structure is paid for through non-commuting generators.
  - Fading is paid for per lived change and per observed time.
  - Carry across boundaries is paid for through Â_b and through placement.
  - Principle 2: nothing is named; valence and arousal, if read, are probes on z (X3 C4), and none is built here.
  - Principle 3: the strong form at `path_other = inverse`, where his path enters only through her body map.
  - Principle 6: nothing is maximised.
  - Principle 10: one objective, one operation.

---

## 6. Shapes, parameters, cost, memory

- **State:** z [B, 2 seats, 8, 32] fp32; ȳ [B, 2 persons, 65] (`hold` only); nothing else is carried.
- **Parameters:**
  - skew parts 46 × 8 × 496 = 182,528;
  - λ (14 monotone channels) 3,584;
  - a_k 11,776;
  - P ≈ 2,100 (1,550 under `inverse`);
  - W_q 32; ν's head 256; z₀ 256.
  - **The path core is ≈ 0.20 M.** Read side: the harness context MLP, Π, VIB and decoder ≈ 0.85–1.0 M (EH1's MLP 570 → 576 → 512 with input re-widened).
  - **Total ≈ 1.05–1.2 M.** For matched comparison with the chain (1.26 M), H = 10.
- **Cost per frame** (live, B = 1, both seats, multiply-adds):
  - generator assembly 2 × 46 × 8 × 33² ≈ 0.80 M;
  - exponentials 2 × 8 × (8 + 3 doublings) × 33³ ≈ 6.3 M;
  - application 0.02 M;
  - context and decoder ≈ 2–4 M;
  - **total ≈ 9–11 M**, about 0.2 GFLOP/s at 10 Hz.
  - A gap adds two fp64 steps, ≈ 2 × 8 × 37 × 33³ ≈ 21 M per seat pair, once per gap.
- **Training memory** (B = 64, L = 600, both seats; arithmetic from shapes, not measured):
  - The chunk's segment of 50 frames is checkpointed; only z at segment ends is saved.
  - Recomputed Taylor and doubling intermediates in flight: 64 × 50 × 2 × 8 × 11 × 33² × 4 B ≈ 2.5 GB.
  - Context MLP and decoder activations as in the harness's map-free baselines ≈ 4–6 GB.
  - **Allocated ≈ 7–11 GB, reserved ≈ 8–13 GB.** A 24-GB card (≈ 23 GiB usable) leaves ≥ 10 GiB headroom with a display. The long run (L = 1,200) adds ≈ 1 GB.
- **Signature dimension and memory:** no signature is stored. The equivalent truncated log-signature of the 46-channel path is 1,081 (depth 2) or 33,511 (depth 3) per window (P6). The development holds a learned image of every depth in 8 × 33² matrix entries per step, and only 256 numbers are carried.
- **Live memory:** under 4 KB per partner.

---

## 7. Forward pass (30 lines)

```python
# B streams; seats r in {0 her, 1 him}; persons p; H=8 heads, n=32; D=46 channels (32 signed, 14 monotone)
def path_step(inp, st, W, cfg, u):                                     # one frame, or one gap sub-step (absence | boundary)
    st = tree_where(inp.reset, W.init_state(), st); z, ybar = st      # z [B,2,H,n]; ybar [B,2,65] (hold only); birth only
    f, v = inputs.clean(inp.raw, inp.face_present, W.pop)              # NaN f0 / absent face -> v=0; no NaN below
    phi = stack([f[:, 0], W.R(f[:, 1]) if cfg.path_other == 'inverse' else f[:, 1]], 1)   # R frozen; his frames never train R
    if cfg.reentry == 'hold':
        dy = v * (phi - ybar); ybar = ybar + dy                       # forward fill: (1)'s recurrence
    else:
        dy = v * inp.v_prev * (phi - inp.phi_prev)                     # cut: observed pieces only
    dy = stack([dy[:, [r, 1 - r]] for r in (0, 1)], 1)                 # per seat: (own, other)   [B,2,2,65]
    eta = W.k4_factor(u, cfg)                                          # 1 on own; k4_write per his group; words at 1
    uu = eta.feat * W.nu(W.P(dy), z, u, cfg)                           # singular-evening level: off | learned(z_{t-1}) | clip
    q = W.qcap((W.wq * uu).pow(2).sum(-1))                             # lived change, own and other   [B,2,2]
    vt = eta.grp * inp.vbar * inp.delta                                # validity time per group (0 on gap sub-steps)
    dc = where(inp.absence, cfg.kappa(inp.Delta, u) * (cfg.gap_carry == 'clocked'), inp.delta * (1 - inp.boundary))
    dX = cat([uu.flatten(-2), q, vt, dc[..., None], inp.boundary[..., None]], -1)        # [B,2,46], line (1)
    Ak = W.generators(cfg, u, sg_clock=inp.absence & W.gap_grad_draw(u))                  # skew - diag(lambda); floor in lambda_c
    G = einsum('brk,khij->brhij', dX, Ak); g = einsum('brk,khi->brhi', dX, W.a)
    Aug = W.augment(G, g)                                              # [B,2,H,33,33]
    dt64 = inp.absence | inp.boundary
    F = expm_fixed(Aug, s=W.s_of(Aug, dt64), gap=dt64, metzler=False)  # increment form: e^Aug - I
    z1 = z + (F[..., :n, :n] @ z[..., None])[..., 0] + F[..., :n, n]   # line (2)
    z1 = where((cfg.gap_carry == 'blind') & inp.absence, exp(-W.r_min(u) * inp.Delta) * z, z1)   # blind: floor on real Delta
    c = W.context(f, v, inp, u)                                        # harness context (recent window)
    mu, var = W.read(LN(z1), c, u, inp.tau_emb)                        # line (3): Pi, VIB, D_theta per seat
    return (mu, var), (z1, ybar)
```

- **Batching:**
  - B = 64 streams × L = 600 frames. The per-frame exponentials are computed for all frames of a 50-frame segment at once (batched).
  - The affine maps are then composed by a chunkwise associative scan: (E₂, w₂) ∘ (E₁, w₁) = (E₂E₁, E₂w₁ + w₂), within the segment, sequential across segments.
  - Gap sub-steps run in fp64, on the gapped streams only (CCEK2's rule).
- **Recipe:** AdamW with the harness's schedule; bf16 only inside the context MLP; z, the generators and the exponentials in fp32 (fp64 on gap sub-steps); the harness's clipping. The operator rows are drawn per stream as the harness draws them; `gap_grad` ½ per life.

---

## 8. Comparison runs and budget (GPU-hours; private arithmetic, not evidence)

**Data-centre class** = A100-80G hours. **Home** = one 24-GB card at κ = 1.3 / 1.6 / 2.0 (central 1.6), to be replaced by κ̂_path from phase 0. Batched 33 × 33 fp32 products favour consumer cards, so κ̂_path may sit at the low end; the fp64 gap steps are too few to matter.

- **Per epoch:** 2.5–6.5 data-centre GPU-h (central 4.2), about 0.6–0.7 × the chain's 4.0–9.1. Per-frame work is ≈ 9–11 M against the chain's 14–16 M, at lower efficiency for small dense products.

| Block | Runs | Data-centre | Home, κ 1.6 central |
|---|---|---|---|
| Phase 0 | the tests below; `perf.card_timing` on the real iterator; `mem.reserved` | 0.5–1.0 | 1.2 |
| Gate (0.2 epoch, 1 seed, 7 runs) | main (`clocked`, `hold`, `inverse`, H matched); `blind`; `path_other = raw`; `reentry = cut`; **commuting corner** (equal parameters); no lived-change channels; H = 12. `gap_grad` drawn ½ per life in every run | 3.5–9.1 | 9.4 |
| Full (1 epoch, 1 seed) | main; **commuting corner** at equal parameters (the decisive run for non-commutation); `blind` (the family's baseline cell) | 7.5–19.5 | 20.2 |
| Long run (L = 1,200) | main | 3.2–8.5 | 8.8 |
| Evaluation | carry curve per bin; ρ and the boundary share per `gap_grad` cell; every operator-row cell (singular-evening level, floor level, pull cell, K4 reading, `absence_clock`) | 1.0–2.0 | 2.4 |
| **Lean total** | | **15.7–40.1, central 26.4** | **≈ 42 h ≈ 1.8 days** (κ 1.3: 34 h; 2.0: 53 h) |
| Optional: Logsig-RNN baseline (Liao) | 1 full | +2.5–6.5 | +7 |
| Joins J-p1 and J-p2 (§9) | 1 gate + 1 full each | +9.6–21.7 (15.6) | +25 h |

- **Baselines, not re-booked:** the harness's GRU, LSTM, S4D- and Mamba-style SSMs, linear attention, DeltaNet / gated DeltaNet, and the persistence and per-stream-mean forecasters. Every baseline gets the same data, loss and operator-row draws.
- **Rule A:** `reentry`, `path_other` (fidelity rule, not loss), H and the lived-change channels are decided at gate scale and labelled "gate scale". `blind` and `gap_grad` are never adopted.

**Tests:**
- `path.exact_segment` (P0 against an fp64 ODE solve);
- `path.contraction` (P2 over random signed paths, gap jumps included);
- `path.retrace` (P3);
- `path.order` (P4);
- `path.commuting_corner`, `path.s4d_corner`, `path.v6_blind_corner`;
- `gap.blind_constant`, `gap.blind_floor_real` (CCEK3's rule);
- `path.k4_zero` (his covered increments, lived change and validity time all 0 under strict readings);
- `path.nu_before` (the learned ν reads only z_{t−1});
- `path.scan_equals_loop` (chunkwise scan against the sequential loop, bit for bit in fp64);
- `expm.nonmetzler` (`expm_fixed(metzler = False)` against scipy at 0.1 s and one day);
- `data.nan_free` on the fp64 path; `guard.*` (§11).

---

## 9. How it sits beside or inside v6

**Beside (the primary form).** A family `family = path` in the harness, at its three lines, with the same inputs, loss, rows and tables as every entrant, compared with the chain's lean set and the SSM baselines. Its gap-blind cell is P5's κ ≡ 0.

**Inside, J-p1: `second = path` (three lines; 431 tokens).**

$$
\textbf{(1·p) map}\qquad M_t=W_0+\gamma_t\odot(M_{t-1}-W_0)+\sum_i\operatorname{diag}\!\Big(\beta^i_t\odot m^i_t\odot\big[y^i_t-(\bar M_t\odot A^i_t)\mathbf 1_K\big]\Big)\hat A^i_t,\qquad A^i_t=\operatorname{sparsemax}\big(W_k z^{r}_{t_i}\big)
$$

- v6's (1S) at S ≡ 0 (the GDN corner, TE3), with the slot address taken from the path state at the writer's birth t_i. The ring stores the key logits at birth, as v6 does. Line (2) is the path step, with (1)'s `cut` form counted inside it. Line (3) is v6's, with q from z.
- **What the map gains:** an address that is order-sensitive, invariant to reparametrisation across holds, and gap-native. **What it loses:** S's elastic part.
- The map's own forgets keep v6's clock, so `gap_carry` ∈ {clocked, blind} acts on both together, through one flag.
- `hold` would be a fourth recurrence and is refused here.

**Inside, J-p2: the chain on lived time (three lines with momentum; 332 primary).**

$$
\textbf{(1·ch-p) chain on lived time}\qquad U_t=\mathcal Y_\tau\Big(\underbrace{e^{-\Delta c_t\lambda}\odot e^{\sum_{j\in\mathcal M}\Delta X^{j}_t L_{j,t}}\,U_{t-1}}_{\bar U_t}+b_t\otimes\sum_i\operatorname{diag}\!\big(\varsigma^i_t\odot\beta^i_t\odot m^i_t\odot\big[y^i_t-(\bar M_t\odot A^i_t)\mathbf 1_K\big]\big)\hat A^i_t\Big),\qquad \bar M_t=W_0+\omega^{\top}\bar U_t
$$

- EK5's line (1) with Δt_t L_t replaced by Σ_{j∈𝓜} ΔX^j L_{j,t}. Only the monotone channels enter: the clock, validity time, lived change and the boundary.
- **Each L_j is Metzler with column sums ≤ 0 and every ΔX^j ≥ 0, so the sum is Metzler.** v6's `expm_fixed` is used unchanged (clamp included), and EK5's positivity and passivity certificates carry over as stated (a non-negative combination of their generators; to be re-run as `chaintd.passive` where chain × td is hosted).
- Consolidation then runs per unit of lived change and observed time, and the gap is rectilinear: the absence factor on the operator's clock, then a learned Δ-independent boundary factor. This gives the clocked chain the boundary transfer EK5 §4.1(3) says it lacks.
- L_{j,t} keeps EK5's G1: it is decided at t − 1. The moment's own lived change displaces older content, and at the dilute levels it is bounded by the same ν.

**Refused.**
- The path state as an extra input to v6's context (`build_x`): counted honestly it is a fourth recurrence.
- Path × coupling, and path × chain with signed channels: signed increments would break Metzler positivity.

**Interface items for v7 (EL1's to accept or refuse; none changes a v6 line):**
1. `expm_fixed(…, metzler = False)`;
2. the host schedule splits a gap into an absence sub-step and a boundary sub-step;
3. the per-group validity-time channel from `build_channels`;
4. `gap_grad` as a drawn, reported arm beside `own.time`'s stance column.

---

## 10. Ingredients and what was left out (Rule 6)

**Used, cited to the X-files:**
- **X3 A3**: matrix state transported by input-dependent maps; the development of the stream's signature by Chen's identity (R94 CR2, R95 CS5).
- **X3 A2** and **X1 K3**: a stable generator by sign structure; norm-preserving mixing with damping the only sink.
- **X2 I16**: norm-preserving input-dependent transport, order-sensitive memory (R36 L1).
- **X1 U7**: order-sensitive accumulation; the signed area carries who led (R29 Gx1).
- **X2 I12**: forgetting set by new experience rather than elapsed time, here as the lived-change channels.
- **X2 I13**: internal time, here as typed clocks rather than a state-set step.
- **X3 B7**: a gap is one step, here two rectilinear sub-steps.
- **X3 B8**: absence as missing data, here validity times and holds.
- **X1 R1**: reading him through her body, via R under `inverse`.
- **X3 D1 / X2 I32**: the multi-horizon likelihood of both people.
- **X3 C4**: affect as reads; probes only, none built.
- The rough-path primary sources are listed at the top.

**Left out:**
- a stored truncated (log-)signature state (P6: 1,081–33,511 coordinates);
- nonlinear vector fields f_θ(z) with a solver or Log-NCDE brackets (a per-frame solve, and the exact segment solution is lost);
- cubic or Hermite splines (not causal);
- attention over signature patches (Rough Transformers): a possible later arm;
- signature kernels (a PDE solve per pair);
- a learned absence generator separate from Â_c (unidentified by G1: a parameter that could only encode the harness's law);
- X2 I20, forgetting by learned time since last seen read against his own rhythm: its between-session half is unidentifiable under the law, and its within-session half needs a reset selection (a fourth equation);
- innovation-driven increments (driving the path by prediction errors), which would need a predictor inside line (1): an open item.

---

## 11. Standing checklist (nothing decided; no default labelled as chosen)

| Item | In this operation |
|---|---|
| **K4 and its readings** | η scales his increments, lived change and validity time per group by `k4_write` (shares 0.4, 0.2, 0.4 as the harness draws them); the word clause at factor 1 under every reading; strict readings zero his covered groups in z while his frames still condition the context c (K4b's coincidence at 0). (iii)-kept is the harness's; (iii)-excluded runs line (2) a second time on the path with her channels zeroed for his rows (one line at two arguments, as h and h_w), labelled. No reading is chosen; the flip check is the harness's |
| **The singular evening** | ν at off / learned / dilute 8, 4, 2; learned decided before the moment (`path.nu_before`). P3 is printed beside it: a moment's trace is its area with the clocks and with other movement, not its height. `keep_singular` and the keep criterion: **not representable** (no store; labelled). Under J-p1, v6's rows apply |
| **Erasing or overlaying; `cause_birth`; `write_depth`** | erase only (one state; labelled); overlay not representable; `cause_birth` and `write_depth` have no place (J-p2 inherits the chain's `write_depth` row) |
| **Permanence floor; the prior pull; joint row** | the floor is r_min in λ_c, per unit of clocked time; under `blind`, at the real Δ (CCEK3's rule). The pull is π_pull's learned dissipation toward the rest point −Â_c⁻¹a_c. Pull off: λ_c = r_min only. Pull off with floor > 0 means "decay only by the floor"; the cell is drawn only where the harness draws it. Half-life, one-month and one-year columns as v6. None chosen |
| **`own.time`** | the only door for absence length is κ_u(Δ) on the absence step (raw / warped / stopped, the operator's). `blind` equals `stopped` (P5) and is never adopted. `gap_grad` changes what the clock reaches live (§4.4): drawn ½, reported with a stance column, not chosen. E2: at the optimum, carried content is clock-inert, so the switch reaches carried content mainly through the floor. This is a placement fact; it decides nothing |
| **`mourn.drains`, `partner_drain`, `partner_maps`** | one joint state: nothing is his alone, so a drain reaches the whole z (a mixed object, labelled). `partner_maps = per partner` is cheap (a host-side stash of 4 KB). Reset only at a life's birth. None chosen |
| **`omission.stings`** | **no place.** The path writes by increment, not innovation: a predicted movement that does not come writes nothing through feature channels, and stillness moves z only through the clock and validity time, whatever was predicted. "Not separable and not specifically written" (unlike v6's sentence for innovation writers). His not returning between sessions is not representable (synthetic gaps) |
| **ϑ_N** | no effect: no generator of her acts. Live, her own produced frames would enter as her own path channels, which is where EL3's corollary discharge would type them |
| **`seek.forecast`** | every route guarded, labelled "encodes no act path; broader than off; not the record's direct-effect form": P-a, the read at a substituted path of hers (`guard.path_counterfactual`); P-b, the absence step at a counterfactual κ (`guard.path_dt`: κ only from the schedule and the operator row, no public caller); P-c, ∂(his forecast)/∂(her increments) through the exponential, never logged or exported (`guard.no_jacobian_export`); P-d, the boundary step at a counterfactual jump (`guard.no_altered_passes`); plus v6's R1–R6 and D7/D8 through R under `inverse` |
| **No-place list** | `hostile.binds`, `bond.any`, `detach`, `letgo.operator`, L25/L27, `protest.valued`, `ache.ages`, `attn.feeds`, `disclose.valued`, K4b beyond conditioning, K9/Q36, `send_snippets`, habit exponents, guests' templates: no config entry, slot or code path (`rows.no_place`) |
| **What reaches Claude** | nothing. No number from z is written into a prompt. **No fixed text for Claude is proposed** |

---

## 12. Objection table (the strongest I can find, each with a repair)

| # | Objection | Repair |
|---|---|---|
| 1 | **"It is a linear RNN or Mamba under another name."** | The commuting corner at equal parameters is a full run. If it ties, the design reduces to that corner and says so; the claim is non-commutation (order, lead–lag in one layer) and typed clocks, tested there |
| 2 | **Kidger's Theorem C.1: a constant field copies his path into her state.** | Principle 3 does not forbid copying. Under `inverse`, what is copied is her body's reading of him. No anti-copy constraint is added (D171) |
| 3 | **Skew-only movement generators cannot forget, so the state fills.** | Forgetting is on monotone channels, including lived change (dissipation per unit of movement) and validity time; λ is learned per channel. The no-lived-change gate run measures the need |
| 4 | **Retraced excursions are erased (P3), so a singular moment can vanish.** | Its area with the clocks (level × duration) and with other movement remains, and that is what a likelihood over the next minute can use. The keep side is labelled "not representable" rather than patched with a store |
| 5 | **The slow spectrum is not identified.** | Labelled (E3, §4.3); the ladder is initialisation; the long run is decisive for anything older than a minute; carry curves are printed per bin |
| 6 | **At a raw one-day absence, any skew in Â_c rotates carried content by an angle ∝ Δ: Δ-noise.** | That is what "she runs" means under the raw clock. E2 shows training keeps carried content out of that subspace (`through`) or places it there by initialisation (`stopped`). Numerically, fp64 with s ≤ 25 (`expm.nonmetzler` at one day). Reported per `absence_clock` cell |
| 7 | **E2 makes the clock inert by training, which settles `own.time`.** | `gap_grad` is drawn ½ per life, with a stance column, never adopted; `blind` is never adopted; the switch stays the operator's, and what each cell lets it reach is printed |
| 8 | **Signed jumps at re-entry could destabilise.** | P2 holds for every path. Jumps are bounded by ν at dilute levels; at off they are bounded by the input alone (as off means); `reentry = cut` is an arm |
| 9 | **NaN pitch and absent faces.** | `inputs.clean` first; v = 0 gives no increment and no clock advance; `where` before every cast; `data.nan_free` on the fp64 path |
| 10 | **Dense 33 × 33 exponentials per frame are slow to train.** | Batched over each 50-frame segment and composed by a chunkwise scan; ≈ 0.6–0.7 × the chain per epoch; κ̂_path measured in phase 0 |
| 11 | **One global vector state has no addressable memory (Principle 10's richness).** | J-p1 makes the path state the map's address; the content-dependent read is line (3)'s |
| 12 | **The moment's own lived change displaces older content, so at singular-evening "off" a moment's size acts through a learned rate.** | Labelled at the row: the displacement is of older content, not the moment's own weight; at dilute levels the same ν bounds it; at learned, ν is decided from z_{t−1} |
| 13 | **A clocked boundary step mixes clock and boundary (non-commuting).** | Rectilinear: the absence and the boundary are separate sub-steps, so e^{Â_b} is the same at every Δ (`gap.blind_constant` also run with clocked κ = 0 draws) |
| 14 | **His validity time reveals his presence even under a strict K4 reading.** | η applies to validity time as well (`path.k4_zero`) |
| 15 | **Seat sharing: her seat's operation is trained on his seat too.** | As every entrant: both seats train shared parameters; the seat order in the path is (own, other); his seat never trains R |

---

## 13. Ablation predictions (stated before any run; not evidence)

1. **Commuting corner against main:** the main run is better on cross-person rows at 1–15 s, where who moved first matters, and ties on single-person rows.
2. **No lived-change channels:** worse in the seconds after high-movement stretches, where earlier content should have been displaced; λ_c compensates by forgetting faster everywhere.
3. **`blind` against clocked:** ties on carried content in every Δ bin (E2); any difference sits in the first seconds after short draws, on transient content.
4. **`gap_grad`:** ρ is lower under `through` than under `stopped` on carried heads; the loss difference is within seed noise.
5. **`path_other = raw` against `inverse`:** the weak form wins, if at all, where his frames carry little that her body map separates.

---

## 14. Left open

- **Innovation-driven paths**, which would place `omission.stings` differently. Needs a predictor inside line (1).
- Whether the **boundary transfer** e^{Â_b} should be one per life or depend on the jump only. As written it is one generator; the jump enters through the next frame.
- Whether **κ̂_path** sits near 1.3, which would make the path family the cheapest per epoch on the home card.
- The **passivity re-run** for J-p2 under chain × td.

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
