# EP6: timed contingency (J-tc): EO3's change record, with a clock per person, on EO5's contingency state

Designer EP6, round EP, 2026-12-22. Slot: row EP6 of op-round-EP/00-brief.md. **This file joins two parents: EO3 (point process) and EO5 (contingency).** It writes CCEO3's join J-tc in three lines:
- EO3's change record, with CCEO1's serious repair (a clock per person);
- written into EO5's contingency table;
- read by EO3's survival law, which is conditioned on EO5's lift.

It also:
- gives the drawn `nonarrival` row a contingency state (his mark only; `self_nonarrival` labelled);
- repairs the change detector's two stuck states and the every-frame pull;
- carries EO5's lift-corner scoring;
- places `ache.ages` nowhere;
- prices the join on its own and against EO3 and EO5 apart;
- hosts it as a stand-alone family (`family = tc`) in v10.1.

**Read for this file, in the brief's order:**
- op-round-EP/00-brief.md (its Rules for a design are followed below);
- problem-core-operation.md (the operator decision of 2026-12-21, last section);
- brief.md (Goal, Long-term goal, Principles). There is no research/mechanism/brief.md; the file read is the repository root's brief.md, as CCEO3 also notes;
- report.md: the summary, the open list with its context notes (rounds EL–EO in full), and Report 140;
- critic-CCEO1.md, critic-CCEO2.md, critic-CCEO3.md, in full where they treat EO3, EO5, J-tc, the slot contract and the standing checklist;
- EO3-point-process-state.md and EO5-contingency-state.md in full;
- EO1-code-base-v10-harness-v14.md: the count block, v10-1 (D19 and the flag timing), §A.9 (the slot contract), B.1, B.6, B.7, B.10, B.13;
- training/data/README.md and loader.py, for shapes and QC field names only. **No data was opened.**

**Private checks** are in /tmp/claude-0/EP6/. None of them is evidence.
- len.py is CCEH1's script, copied unchanged. eqs.md, R1.md and parts.md hold the display lines and the pieces counted below.
- chk.py does four algebra checks on synthetic numbers:
  - (a) the per-frame product of a constant law telescopes to the interval form (−1.0901926987914996 both ways);
  - (b) with the law pinned, his non-arrival frames are identical whether she changes never or every 0.5 s under per-person clocks (3 marks and 3 marks). Under EO3's shared clock the 3 marks fall to 0;
  - (c) with proportional pseudo-counts, the lift of independent streams at population rates is exactly 1 at evidence 0, 1, 10 and 100;
  - (d) the distinct-entry table has 400 numbers per lag.
- fwd.py holds the forward pass below, 27 lines.

---

## Count and length, first

- **Count: three equations, three display lines, three assignments:**
  - (1) the change record with one clock per person;
  - (2) the contingency table, written from that record;
  - (3) the lift, the law and the read.

  The body-map input (1s) is counted inside line (1), as in EO3 (CCEM1 R2). It is not a fourth assignment.
- **Counting convention:** CCEB1's as kept through CCEN1, with R-N1 applied once, and CCEO1's rulings R-O1 to R-O5. In detail:
  - **Displayed:** terms that depend on the input or the state, namely the change bit, the held code, the ages, the non-arrival mark, the events, the context-set rate a_t, Λ, h_t and the survival law.
  - **In the where-list:** terms fixed by parameters and operator rows. These are γ's parametrisation, C̄₀, the floor, the proportional pseudo-counts γ̄, the row bit o^r and κ^∅.
  - **Schedule facts in the where-list:** Δt on gap steps and the one-frame buffer.
  - **Primitives:** the traces b and χ (F_α, a validity-gated linear recurrence; CCEJ1), the stated MLPs and convolution, and the straight-through surrogate.
  - g_k = G_k(z₀) sits in the where-list (R-O1).
  - **R is reported on both footings (R-O2).** h_t is a closed form of C and the traces, so EO5's lines (2) and (3) share one line here (R-O5).
  - Tokens are counted with CCEH1's script over /tmp/claude-0/EP6/eqs.md and R1.md.
- **Tokens:**

  | Setting | Footing | Line (1) | Line (2) | Line (3) | R | Total |
  |---|---|---|---|---|---|---|
  | `weak` | — | 177 | 153 | 235 | — | **565** |
  | `strong`, `complete` | R written once, in (1s) | 177 | 153 | 235 | 103 | **668** |
  | `strong` | R symbolic: x^r = [R(y^r, m^r); m^r] | 177 | 153 | 235 | 20 | **585** |
  | R-O4's footing | the non-arrival rule ∅ left as a symbol | −41 | | | | **524 / 627 / 544** |

  ∅ is displayed in the main count because this slot exists to repair the clock that ∅ reads. R-O4's footing is printed beside the main count, not used instead of it.
- **Longer or shorter than the parents (the brief asks for both).**

  | Against | Parent's figure (same footing) | J-tc | Change |
  |---|---|---|---|
  | EO3 alone | weak 435; strong 538 (R written, after R-O1) | 565; 668 | **longer**: +29.9 %; +24.2 % |
  | EO5 alone | 285 (R symbolic); 364 (R written) | 585; 668 | **longer**: +105 %; +83.5 % |
  | EO3 and EO5 side by side (six lines; R once) | 823 (R written); 740 (R symbolic) | 668; 585 | **shorter**: −18.8 %; −20.9 % |
  | CCEO3's estimate for J-tc | ≈ 600 | 565 weak; 668 strong | −6 %; +11 % |

- **Where the length goes:**
  - **Removed from EO3:** its boundary bit b_t; its gated cell (MLP_ζ, MLP_h); the fade line. These are replaced by EO5's table.
  - **Removed from EO5:** its frame-level event map over readings. It is replaced by typed changes of EO3's record.
  - **Added:**
    - the per-person clock and the displayed non-arrival rule (≈ +80 together);
    - the event vector built from changes (typed change plus non-arrival column);
    - EO3's law moved into EO5's read line.
  - Nothing is hidden. No repair in the objection table adds a line.

---

## The three equations

**Notation:**
- **Seats:** r ∈ {∘ her, • him}. Frame t has length Δ = kΔ₀ (Δ₀ = 0.1 s, decimation k).
- **The change record:** ξ^r_t ∈ ℝ³² is a person's learned code, and ξ̄^r_t is the code that person holds between changes. u^r_t is the mark in tolerance units. ε^r_t is the change bit. s^r_t is **that person's own age**, the time since their own last change. ∅^r_t is that person's non-arrival mark.
- **The table:** C_{t,ℓ} is the contingency table at lag ℓ. e_t ∈ [0,1]^{2(K+1)} holds both people's typed change events and non-arrival marks. x_t ∈ [0,1]² is both people's exposure. b and χ are the lagged traces of e and x.
- **Schedule and code:** g_t is the gap-step bit, π^r_t the presence-change bit, and h_t the contingency code.

$$
\textbf{(1) change}\qquad \big(\varepsilon^r_t,\ \bar\xi^r_t,\ s^r_t\big)=\Big(\mathrm{pres}^r_t\,\mathbb 1\big[\|u^r_t\|^2\ge1\big],\ \bar\xi^r_{t-1}+\varepsilon^r_t\,(\xi^r_t-\bar\xi^r_{t-1}),\ (1-g_t)(1-\pi^r_t)(1-\varepsilon^r_t)(1-\varnothing^r_t)\,(s^r_{t-1}+\Delta)\Big),\quad u^r_t=\gamma\odot\big(\xi^r_t-\bar\xi^r_{t-1}\big),\quad \xi^r_t=E\big(x^r_{t-7\ldots t}\big),\quad \varnothing^r_t=o^r\,\mathrm{pres}^r_t\,(1-\varepsilon^r_t)\,\mathbb 1\big[S^r_{t-1}(s^r_{t-1}+\Delta)\le\kappa^{\varnothing}\big]
$$

$$
\textbf{(2) contingency}\qquad C_{t,\ell}=\bar C_{0,\ell}+a_{t,\ell}\,(C_{t-1,\ell}-\bar C_{0,\ell})+m_{t-1}\begin{bmatrix}b_{t-1,\ell}\\ \chi_{t-1,\ell}\end{bmatrix}\begin{bmatrix}e_{t-1}\\ x_{t-1}\end{bmatrix}^{\top},\quad e^{r}_t=\big[\,\varepsilon^r_t\,\mathrm{softmax}(W_p u^r_t);\ \varnothing^r_t\,\big],\quad a_{t}=e^{-\Delta t_t\,\mathrm{softplus}(W_r h_{t-1})}
$$

$$
\textbf{(3) law and read}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=\Big(L^r\big[\bar\xi^r_t+p^r_t(\tau)\,\hat m^r_t\big],\ B^r(\tau)\Big)\oplus D_\theta\Big(\mathrm{VIB}\big(\Pi[\,h_t;\ \bar\xi_t;\ \log S^r_t(s^r_t);\ \log S^r_t(s^r_t+\tau);\ \mathbf 1_r\,]\big),\ \kappa_t,\ \varphi(\tau)\Big),\quad p^r_t(\tau)=1-\frac{S^r_t(s^r_t+\tau)}{S^r_t(s^r_t)},\quad S^r_t(s)=e^{-\beta^r_t s}\textstyle\sum_k w^r_{t,k}\,\bar\Phi\Big(\frac{\log s-m^r_{t,k}}{\varsigma^r_{t,k}}\Big),\quad h_t=\mathrm{MLP}_c\Big(\big[\log(C_{t,\ell}+\bar\gamma);\ \Lambda_{t,\ell}^{\top}b_{t+1,\ell}\big]_{\ell}\Big),\quad \Lambda_{t,\ell}=\textstyle\sum_{q}\omega_{\ell,q}\log\big(C^{q}_{t,\ell}+\bar\gamma^{q}\big)
$$

**Under `strong` and `complete`,** both seats' code inputs are their frames read through her body map (`own_code = reading`, the main value; §5). R is written once, as EK4 and EN2 wrote it, with g_k = G_k(z₀) in the where-list (R-O1):

$$
\textbf{(1s)}\qquad x^{r}_t=\big[R(y^{r}_t,m^{r}_t);\ m^{r}_t\big],\quad R(y,v)=\Big(\tilde q,\ z_0+\textstyle\sum_k\tilde q_k\,\kappa_0\odot\tilde E_k\big(\tfrac{\varpi}{\langle\varpi\rangle_v}\odot v\odot(y-g_k)\big)\Big),\quad \tilde q=\operatorname{softmax}_k\!\Big(\log\pi_k-\tfrac{\psi}{2\bar F_v}\mathbf 1^{\top}\big(\varpi\odot v\odot(y-g_k)^{\odot2}\big)\Big)
$$

**Order at each step:**
1. Line (1), on both seats.
2. Line (2): the decay, then the write of moment t − 0.1, from a one-frame buffer.
3. The traces advance to b_{t+1}, χ_{t+1}.
4. Line (3).

A gap is one absence step: g_t = 1, no write (m = 0), Δt_t = κ_u(Δ), and the traces frozen.

### Where-list

**Line (1): the change record and the clocks**
- **x^r_t:**
  - under `weak`: [f̃; v] for both seats (`inputs.clean`, validity from `face_present`);
  - under `strong` and `complete`: (1s) for both seats. R is called with its validity mask, and his covered K4 groups are zeroed before R.
  - Arm `own_code = raw` (§5): her seat raw, his through (1s).
- **E** is a stated causal convolution over 8 frames (in → 128, kernel 8), then GELU, then a linear 128 → 32. There is one weight set per input type (raw 68, reading 49), shared by both seats. E's body runs in bf16. **Its last layer, ξ − ξ̄ and q run in fp32** (CCEO2 EO3-Obj 2).
- **γ = ρ·γ̂** is a parametrisation, so it sits in the where-list.
  - γ̂ = exp(θ − mean θ) ∈ ℝ³²_{>0}. It is the tolerance's shape, with its geometric mean pinned at 1.
  - **ρ is a no-gradient running population quantile** (a running normaliser, a primitive). It is set so that the share of present frames, pooled over both seats and the batch, whose ‖γ̂ ⊙ (ξ − ξ̄)‖ exceeds 1/ρ is the pre-registered population change share ρ̄ = 5 %. Its EMA half-life is 200 optimiser steps. At the first batch it is set by one no-gradient pass. **It is frozen at the end of training,** so live a person who moves more crosses the ball more often.
  - γ̂ and E's last layer are excluded from weight decay.
  - These items are the repair of the stuck states, the every-frame pull and the scale gauge (§2).
- **The indicator** is hard forward, with a straight-through surrogate backward on log q: σ(log q / T_e), T_e = 0.25 fixed. Its live band, q ∈ [0.47, 2.1], holds a share of frames that does not vanish, because ρ pins the population share (§2).
- **π^r_t** = |pres^r_t − pres^r_{t−1}|. Under the `nonarrival` row's sub-row 2 = `session`, **his** presence factor is dropped from his clock, so his absence counts toward his age (EO3's encoding).
- **g_t** = 𝟙[gap step]·𝟙[κ_u(Δt_t) > 0]. Under `absence_clock = stopped` there is no gap step, so the change record, the ages, the table and the traces are all held.
- **o^r** is a row bit:
  - **his:** the `nonarrival` row's sub-row 1 (off 0, on 1);
  - **hers:** `self_nonarrival`, an engineering arm outside every switch (§6).
  - Under strict K4 readings o^• is multiplied by the whole-seat `k4_write` factor (the minimum over his covered groups).
- **κ^∅ = 0.05 is fixed** (engineering: "the mark's level; its effect is learned and can be inert"); the arm 0.2 is reported.
- **S^r_{t−1} is line (3)'s law at the previous step.** It is a closed form of a displayed line (R-O4).

**Line (2): the table**
- **Events.** e^r_t ∈ [0,1]^{K+1}, with K = 8 learned types:
  - the first K entries are the change's soft type, softmax(W_p u^r_t), times the change bit (W_p ∈ ℝ^{K×32}, with a bias; **one W_p for both seats**, so type j means the same change in her and in him whenever both codes share an input type);
  - the last entry is that person's non-arrival mark.
  - e_t = [e°_t; e•_t] ∈ [0,1]^{18}.
- **Exposure.** x^r_t ∈ [0,1] is a scalar per person: the step-valid bit (EO5's rule, so a face appearing or vanishing is never an event) times `self_write` on her seat, or η̄• (`k4_write`) on his. The word clause is at factor 1.
- **Traces:** b_{t,ℓ} = α_ℓ^{Δt} b_{t−1,ℓ} + (1 − α_ℓ^{Δt}) e_{t−1}, and likewise χ from x.
  - There are L = 4 learned constants, initialised at 0.3, 1, 3 and 10 s, **each floored at 0.3 s** (CCEO2 EO5-Obj 1a).
  - The traces read strictly earlier frames, so lag 0 never enters.
  - They are frozen on gap steps.
- **The distinct-entry state (CCEO1 EO5-m2).** [b; χ] ∈ ℝ^{20}, so C_{t,ℓ} ∈ ℝ^{20×20}. Its four blocks are:
  - **N:** 18 × 18, event sources × event targets;
  - **B:** 18 × 2, event sources × target exposure;
  - **E:** 2 × 18, source exposure × event targets;
  - **T:** 2 × 2, joint exposure.

  That is 1,600 numbers per stream in fp64 and nothing broadcast.
- **C̄₀ = C₀ with the prior pull on, and 0 with it off.** C₀ ∈ ℝ^{4×20×20}_{>0} is the learned population table (softplus) and every life's birth state.
- **The rate a_t ∈ (0,1]^L is decided from h_{t−1}** (W_r ∈ ℝ^{4×128}) and clocked in Δt: 0.1 s in session, κ_u(Δ) on gap steps.
  - The floor row's r_min clamps the softplus below. With the pull off the rate is r_min alone.
  - The decay is computed in increment form, 1 − a = −expm1(−Δt·rate), in fp64.
- **m_{t−1}** is the write weight of moment t − 0.1. It is the singular-evening weight ς (1 at "off"; a learned gain read from h_{t−2} at "learned"), times the keep flag's count n of moment t − 0.1 from v10's flag ring, times (1 − g_{t−1}).
  - The write is held one frame in a buffer (a primitive), so the flag weights the moment it concerns (§7.2; slot item 6′, `keep_lag = 1`, buffered).
  - Only the table lags by one frame. Line (1), the clocks and the traces do not.

**Line (3): the lift, law and read**
- **γ̄** = γ₀ ⊙ (p̄_s p̄_t, p̄_s, p̄_t, 1) per block (N, B, E, T), with p̄ the population base rates read from C₀. These are **proportional pseudo-counts** (CCEO1 EO5-m1). They depend on parameters only, so they sit in the where-list. γ₀ = softplus + 0.1 frames of mass.
- **ω_ℓ ∈ ℝ⁴** is a learned contrast per lag, initialised at the lift (1, −1, −1, 1). The blocks are broadcast to N's shape inside Λ. Its named points are:

  | Point | ω |
  |---|---|
  | lift (pointwise mutual information) | (1, −1, −1, 1) |
  | Watson's sufficiency | (1, −1, 0, 0) |
  | Watson's necessity | (1, 0, −1, 0) |
  | base rates | (0, 0, 1, −1) and (0, 1, 0, −1) |

- **Λᵀb_{t+1} ∈ ℝ^{18} per lag is the content-addressed read:** for each type of each person, and for each person's non-arrival, the contrast expected next given what each of them just did.
- **MLP_c** is 1,672 → 256 → 128, GELU, with mLN at its input. It runs in bf16.
- **MLP_ℓ(h_t)** is 128 → 256 → 2 × 33, in fp32. Per seat it gives:
  - β ≥ 10⁻⁴ s⁻¹;
  - K_ℓ = 8 log-normal components (w by softmax; m; ς = softplus + 0.05);
  - K = 8 type logits (the type law of that person's next change).

  m̂^r = γ^{⊙−1} ⊙ M^r softmax(type logits) is the head's last linear layer, with M^r ∈ ℝ^{32×K}.
- **L^r** (32 → 65 per seat), B^r(τ), Π, VIB, D_θ and κ_t are v9's decoder, as EO5 uses it, in fp32. Under `strong` his half of κ_t is masked by v9's `p3.kappa_inverse`, which keeps her VAD, both presences and the gap bits. 𝟏_r is the seat one-hot.
- **Numerics:**
  - log S = −βs + logsumexp_k(log w_k + log_ndtr(−(log s − m_k)/ς_k)), evaluated at max(s, 10⁻⁶) inside the log branch (safe-where), with S(0) = 1 by `where`. Both the value and the gradient are finite at s = 0 (CCEO2 EO3-Obj 3).
  - The score's logs run in fp64 on [B, L, 2] tensors (§7.1).
- **Label:** "the closed-form part of the read, L[ξ̄ + p m̂], carries the first change only; later changes reach the read through D_θ" (CCEO1 EO3-m3).

---

## In words

- **Her state is a table.** It is kept per lag. It records how often each learned kind of change in either person was followed by each kind of change in either person, and how often a person's expected change failed to come. Beside that it keeps how often each could have been seen.
- **What counts as a change is learned, as in EO3.** Each person's recent frames (under the strong forms, as her body reads them) are compressed to a code. A change is the frame where the code leaves a learned ball around the value it held. The change's content is sorted into one of K learned types, the same alphabet for both people.
- **Each person has their own clock:** the time since that person last changed. Her changes never reset his clock, and his never reset hers.
- **From the table, addressed by what each just did, she reads the law of when each of them will next change, on that person's own clock, and of what kind the change will be.** So "he answers her change of this kind, about this long after, more than he changes anyway" is a region of her state. So is "her changes are followed by his non-arrival".
- **Non-arrival.** When the law gave his change by now probability at least 0.95 and none came, his non-arrival is marked (if the operator's row is on). It is counted in the table like any change, and his clock restarts from it.
- **Across an absence** the table only fades: toward the population's table with the pull on, toward "holding nothing" with it off.
- **Nothing in the operation names a partner, a situation, a behaviour or a feeling.**

---

## 1. Every EO-critic objection against the parents, with its repair and where it sits

The parents are EO3 and EO5. The table lists every objection that CCEO1, CCEO2 and CCEO3 raised against either, and the slot-contract gaps that bind both. Where a parent's part is not carried into J-tc, the row says so and why the objection does not arise.

| # | Critic, objection (against) | Repair in J-tc | Where |
|---|---|---|---|
| 1 | **CCEO1 EO3-S1 (serious):** one shared clock; every boundary of either person renews both laws, so her activity suppresses his non-arrival mark | **A clock per person.** s^r resets only at that person's own change, presence change, own ∅ or a gap. ∅^r reads S^r at its own age. Her changes alter which law reads his age, never the age. With the law pinned, his ∅ frames are invariant to her change times (chk.py (b): 3 = 3; shared clock: 3 → 0). Test `tc.clock_per_person`. The shared clock is kept only as the decisive corner `clock = shared` | line (1); §3; §6 |
| 2 | CCEO1 EO3-S1's likelihood: per-seat ages need left truncation | **The per-frame form is left-truncated by construction:** each frame's term is P(change in this frame \| own age, state before the frame). With the law constant it telescopes to CCEO1's interval form (chk.py (a)) | §3 |
| 3 | CCEO1 EO3-m1: g_k = G_k(z₀) is parameter-only | In the where-list; (1s) counts 103 | (1s); count |
| 4 | CCEO1 EO3-m2: the mark mixture has no variance floor | **No continuous mark density is scored.** The scored mark is the change's type, a K-way categorical, so the density cannot become unbounded. The log-normal scales keep softplus + 0.05 | §3; where-list |
| 5 | CCEO1 EO3-m3: the closed-form read is first-jump only | Labelled verbatim | where-list (line 3) |
| 6 | CCEO1 EO3-m4, **CCEO3 EO3 minor 2:** D19 provenance overstated | Worded as ruled: "under the EN critics' ruling (the pinned door), forecasts that read his raw stored rows are inadmissible; D19-tc passes the door and is an admissible evaluation, read by nothing; it becomes live only by the fidelity rule, filed by the Principle-3 owner" | §5.3 |
| 7 | CCEO1 R-O2: both R footings | Printed: 668 (R written) and 585 (R symbolic) at `strong` | count |
| 8 | CCEO1 R-O4: ∅ may stay a symbol | Displayed, because this slot repairs its clock; R-O4's footing printed beside (−41) | count |
| 9 | **CCEO1 EO5-S1 (serious); CCEO2 EO5-Obj 1b:** L_pair can be won on marginals, through learned ω and other-session negatives | **L_pair is scored at the lift corner:** ω_pair = (1, −1, −1, 1) fixed, no gradient from L_pair to ω. Its negatives are the same pair's in-interaction shifts only. Other-session negatives are reported as a separate diagnostic, never trained on | §4.2 |
| 10 | CCEO1 EO5-m1: a uniform pseudo-count biases the lift at low evidence | Proportional pseudo-counts γ̄; the lift of independent streams at population rates is exactly 1 at every evidence level (chk.py (c)) | where-list (line 3) |
| 11 | CCEO1 EO5-m2: most of C is redundant broadcast copies | The distinct-entry table is native: 20 × 20 per lag (1,600 per stream), and MLP_c reads 1,672 inputs, not 4,160 | line (2); §8 |
| 12 | CCEO1 EO5-m3: the −46 % compared footings across | Every comparison here is on one footing (count table) | count |
| 13 | CCEO1 (EO5 as a J-a sub-statistic only at J-a's corner) | Stated for J-tc: with J-a's alphabet set to J-tc's change types and non-arrival column, at J-a's no-pull, full-validity, one-writer corner, J-tc's N, B, E, T are a projection of J-a's statistics (Σbbᵀ dropped). Nowhere else; the survival law has no counterpart in J-a | §9 |
| 14 | **CCEO2 EO3-Obj 1 (serious for training):** two absorbing stuck states of the change rate (dead surrogate at q ≪ 1 and q ≫ 1.5) | **The population change share is pinned by ρ,** a no-gradient running quantile, at ρ̄ = 5 %. "Never change" and "change every frame" are unreachable by construction. The surrogate acts on log q, and its live band holds a fixed share of frames. The live share of the surrogate and the alive band [0.5 %, 30 %] per seat are logged | where-list (line 1); §2 |
| 15 | **CCEO2 EO3-Obj 1: Rule A on L_pred pulls toward a change every frame (through c_ev)** | **c_ev is removed.** The overall change scale is ρ̄, pre-registered and never in Rule A. Arms 2.5 % and 10 % are reported, never selected by loss. Nothing L_pred can move sets the scale; only which frames change (people, moments, axes) is learned | §2; §7.3 |
| 16 | CCEO2 EO3-Obj 2: scale gauge, with E in bf16 | γ = ρ·γ̂, γ̂'s geometric mean pinned at 1. ρ absorbs any rescaling of E. E's last layer, ξ − ξ̄ and q run in fp32. γ̂ and E's last layer have no weight decay | where-list (line 1) |
| 17 | CCEO2 EO3-Obj 3: NaN gradients at s = 0; precision of log(S_prev − S) | Safe-where (s clamped inside the log branch); `tc.s0` tests finite values and gradients; the score's logs in fp64 on [B, L, 2] | where-list; §3 |
| 18 | CCEO2 EO3-Obj 4: intervals crossing a chunk lose their end | **Does not arise:** every term is per frame. Ages and the previous law are carried across chunks as detached state. Test `tc.chunk_split`: one sequence split at any frame gives the same total score | §3 |
| 19 | CCEO2 EO3-Obj 5: a 32-dimensional mark density outweighs the time term | The scored mark is a categorical over K types (one scalar term). L_time and L_type are reported apart | §3 |
| 20 | CCEO2 EO3 interface: flag timing; v9's names; v9's covering design | `keep_lag = 1` with a one-frame write buffer (slot item 6′); v10 names (`keep_stat = hers_reading`); the Principle-3 test on v10's batched full grid on every change | line (2) where-list; §5; §10 |
| 21 | **CCEO2 EO5-Obj 1a:** the shortest lag is won by clock offset or speaker bleed | Trace constants floored at 0.3 s. L_pair reads lags ℓ ≥ 2 only (`pair_lag_min = 2`, engineering). Clock offset and bleed are **measured in phase 0** from the loader's QC fields (A/B clock lag, VAD agreement; `qc.offset_bleed`) and printed beside every shortest-lag quantity, **never chosen by loss**. Diagnostics read by nothing: a near-aligned negative (±1–2 frames) and L_pair on face-only against voice-only codes | where-list (line 2); §4.2; §7 |
| 22 | CCEO2 EO5-Obj 1c: shifts longer than the recording | Shifts uniform in [60 s, length − 30 s] of the same interaction. Where that is empty, the same pair's other interactions, labelled. No circular shift. The negatives' composition is logged | §4.2 |
| 23 | CCEO2 EO5-Obj 2: L_pair under-priced | L_pair's windows run lines (1)–(2) only, with the rate held at its window-start value and m = 1 (a training-only pass). MLP_c is never evaluated in a window. 4 candidates (1 aligned, 3 shifted). Priced in §8.3 (+≈ 5 %) | §4.2; §8 |
| 24 | CCEO2 EO5-Obj 3: an fp16 readings cache weakens D19 | Readings cache in fp32 (≈ 36 GB on disk; the same GPU time); `keep.flag_fp32_source` | §7.2 |
| 25 | CCEO2 EO5 smaller items | Keep lag labelled (item 20). **Alive band for soft types:** the mean type mass over changes per type in [0.5 %, 60 %] of changes; a dead type is re-seeded. Gradient through the logs: γ̄'s floor bounds 1/(C + γ̄); the share of clipped steps in a life's first chunk is logged | §4; §7 |
| 26 | CCEO2 C-1, C-2 (both parents): no stand-alone slot kind; no chunk-level loss hook | `family = tc` under EP1's `Family` protocol; `score(aux_seq, chunk)` returns L_time, L_type, L_dist and L_pair | §10 |
| 27 | CCEO2 C-3 (hosted output missing from Π) | Does not arise: a family has no host; its own read is line (3) | §10 |
| 28 | CCEO2 C-5 (κ block types) | No new type is needed: per-frame dense MLPs, a small fp64 elementwise write, a stated convolution. Declared as EO5's type | §8.3 |
| 29 | CCEO2 memory (EO3 hosted; J-ct1 hosted) | No hosted arm is carried. Stand-alone at B = 64: ≥ 12 GiB headroom estimated; `mem.reserved` measures | §8.2 |
| 30 | **CCEO3 EO3 minor 3 (ruling 13): `ache.ages` given a placement** | **`ache.ages`: no place** (no deficit exists). The per-person ages are waiting-time arguments, reset at every gap, not a deficit's duration. Over an absence the table ages by κ_u and r_min, which are `own.time`'s and the floor's | §11 |
| 31 | CCEO3 EO3 minor 1, EO5 minor 3 (ruling 4): "`complete` coincides" | "equal to `strong` **for the state**; `complete` still changes his target space (readings, R†), which this stand-alone does not represent; hosted, Δ(complete ‖ strong) applies and is never printed as zero" | §5.2 |
| 32 | CCEO3 EO3 minor 4: naming | v10's `keep_stat = hers_reading`; `keep_ch` and `hers_R` only as aliases | §5.3 |
| 33 | **CCEO3 EO3 ruling 12 (label):** at `nonarrival = off` with her arm on, a shared quiet span is written at her own non-arrival moments | **Repaired by the clocks, and labelled.** Her ∅ resets only her clock and writes only her column. His quiet reaches C at "off" only as exposure without his event. Label: "at `nonarrival = off`, his non-arrival is never a timed mark; it enters the table only as exposure without his event (his sufficiency falls), not separable from elapsed exposure; her own marks write her column only" | §6 |
| 34 | CCEO3 EO5 ruling 9: types are not categories | "Learned types of a change's content (its mark in tolerance units); unnamed; never targets of their own definition; a probe's reading of a type is never a row, a log name or a word for Claude" | §4.1 |
| 35 | CCEO3 EO5 minor 1 (ruling 10): "off" is bounded by construction | "At 'off' a moment's write is bounded by construction: events and exposure lie in [0, 1], so one frame writes at most its own mass; size changes persistence at no level; the dilute levels are not separable and raise" | §11 |
| 36 | CCEO3 EO5 minor 2 (ruling 3): what an admissible forecast would change | D19-tc's three facts: (a) it counts his non-arrival on his own clock; (b) it is conditioned on her own recent changes; (c) it lives on the learned change record, not on reading steps | §5.3 |
| 37 | CCEO3 EO5 minor 4: predictive, not causal | Kept beside every her → him quantity and beside the hazard's dependence on her traces | §11 |
| 38 | EO1 / brief: no EO file follows v10's one-frame keep-flag lag | `keep_lag = 1`, buffered write; test `slot.conform.keep_lag`: under `strong`, no quantity at step t reads his frame at t + 0.1 | line (2); §10 |
| 39 | CCEN1 R-N1, CCEN2 v9.1 items, D19 in EN2's form (carried through both parents) | R with its validity mask; mLN at MLP_c; the decoder in fp32; D19 in EN2's form, read only through v10's `keep_flag` | where-list; §5 |

**Serious objections against the parents:**
- EO3-S1 (clock), repaired in line (1);
- EO5-S1 (marginals), repaired in L_pair;
- CCEO2's EO3-Obj 1 (stuck states and pull), repaired by ρ;
- CCEO2's EO5-Obj 1 (shortcuts), repaired by the lift corner, the lag floor, phase-0 measurement and in-interaction shifts.

None adds a line.

---

## 2. The change detector: the stuck states and the every-frame pull

**What went wrong in EO3 (CCEO2).**
- The overall change rate was set by a price c_ev chosen by Rule A on L_pred.
- L_pred and L_dist both pay for more boundaries, so Rule A drifts toward the cheapest price and a change on most frames.
- The straight-through surrogate is dead far from q = 1, so "never change" and "change every frame" are absorbing.

**The repair in J-tc.**
1. **The scale is not a loss quantity.**
   - ρ, a no-gradient running quantile over present frames of both seats, sets γ's radius so that the population share of frames that cross the ball is ρ̄ = 5 %.
   - ρ̄ is pre-registered engineering ("sets the event scale"), like ŝ^{his}'s half-life. It is never chosen by loss, Rule A or a gate. The arms 2.5 % and 10 % are reported only.
   - So no term L_pred can move reaches the overall rate, and the every-frame pull has nothing to pull on.
2. **How often each person changes is still learned.** ρ pins only the pooled share.
   - A person whose code moves more, in the population-scaled code, crosses more often.
   - Which axes count (γ̂'s shape), what the code encodes (E) and the moments of change are all learned from L_pred, L_dist and L_pair.
   - That keeps EO3's advantage over the events line, whose rank levels fixed each person's share.
3. **The stuck states are unreachable.**
   - Because the pooled share is pinned, the surrogate's live band q ∈ [0.47, 2.1] always holds a non-vanishing share of frames: the frames near the population's 95th percentile of q.
   - So gradient to E and γ̂ never dies globally.
   - The per-seat alive band [0.5 %, 30 %] and the share of frames with σ′ > 10⁻³ are logged per seat. If a seat's stream leaves the band, that is printed beside its results; nothing is redrawn.
4. **The gauge is fixed.** Scaling E by c is absorbed by ρ (it rescales by 1/c). γ̂'s geometric mean is 1. The change decision runs in fp32.
5. **Distortion stays.** L_dist (each present frame's features given the held code) keeps the definition honest: at a pinned rate, changes should fall where the stream moved most, as a rate–distortion trade at a fixed rate.

**Label:** "the overall change rate is pre-registered (ρ̄), never learned; how it varies between people and moments is learned; ρ is frozen live".

---

## 3. The likelihood: exact, per frame, on each person's own clock

**The generative reading.**
- At each frame t, each present seat r changes with probability λ^r_t, where

  λ^r_t = 1 − S^r_{t−1}(s^r_{t−1} + Δ) / S^r_{t−1}(s^r_{t−1}).

  This is the law held before the frame, at that person's own age. If r changes, its type is drawn from the type law of MLP_ℓ(h_{t−1}).
- **∅^r_t is a function of the past and of ε^r_t** (a stopping time of the observed filtration). It resets r's age, and the next frame's hazard is a fresh wait read from a state that holds the mark.
- A presence change, a gap and the other seat's change are exogenous to r's term, or recorded.
- So Π_t Π_r over present seats of [λ^{ε}(1 − λ)^{1−ε} · P(type)^{ε}] is the chain rule of p(record).
  - **The likelihood is exact on the 0.1-s grid.** It is a discrete-time hazard model with duration dependence on each person's own clock, modulated every frame by the state.
  - Within a seat there is at most one change per frame (one code). Across seats the factors multiply, conditionally independent given the state before the frame.
- **When the law is constant across a span, the per-frame product telescopes** to the interval form with left truncation, log[S(s₀ + jΔ)/S(s₀)] (chk.py (a)). That is CCEO1's repair as written, and the per-frame form is its general case, for a law that changes between frames (here because the traces move).

**The score (training only; not part of the operation):**
- **L_time** = −mean over present, at-risk seat-frames of [ε log(−expm1(d)) + (1 − ε) d], where d = log S_{t−1}(s + Δ) − log S_{t−1}(s). It is computed in fp64 on the [B, L, 2] score tensors.
- **L_type** = −mean over changes of Σ_k sg(type_k) log π_k. The scored change's type is a stop-gradient target.
- **Absent seats contribute nothing** (missing at random, labelled as in EO3). `pp_exposure` ∈ {present, session} is chosen by calibration (discretely rescaled KS on dev), never by loss, as in EO3.
- **∅ marks are never scored** (they are self-predictions).
- **No interval crosses a chunk.** Ages and the previous law's parameters (2 × 33 numbers) are carried as detached state, so the score is exact under any chunking (`tc.chunk_split`).

**`def_grad = priced` (main).**
- The scored change (bit and type) is a stop-gradient target inside L_time and L_type. So the definition of a change is never rewarded for producing changes that are easy to predict, and no second backward is needed.
- Past changes reach L_time only as context, through C and the traces, as they reach L_pred.
- `joint` (the target's gradient admitted) is reported with a collapse log, never adopted unless Rule A picks it on L_pred.

---

## 4. Training data and objective

### 4.1 Data and the objective

**Data.**
- The Seamless Interaction `official_split = train`: both people of every interaction, per 100-ms window, through the harness's session cache and stream iterator over training/data/loader.py's features, after `inputs.clean`. Shapes only were read; **no data was opened.**
- Readings: R's frozen fp32 readings of every train/dev frame, cached once (shared with any reading-based entrant).
- Lives of 4–40 interactions, chained by the iterator. Gaps follow the harness's synthetic law, one step each, **labelled: "shape in Δt set by construction; only the carry is scored"**.
- Decimation k ∈ {1, 2, 3}. Chunks L = 600 at B = 64, with state carried and detached. A curriculum of single interactions for the first 15 %.
- Each seat is "her" in turn, so her seat is always another recorded person (labelled: on Seamless her changes are a person's, not the engine's).
- Selection on `eval_disjoint` dev; tests on `eval_disjoint` test and `v3_split` test. Similar corpora only through the same extraction.

**Objective.**

L = L_harness + λ_PP (L_time + L_type) + λ_D L_dist + λ_pair L_pair + β L_VIB

- **L_harness** is the harness's L_total, unchanged:
  - the masked Gaussian NLL of both people's features at τ log-uniform on (0.1, 60] s through line (3);
  - the mismatched-partner contrast;
  - λ_• times his seat's loss;
  - the K4 terms with shares (0.4, 0.2, 0.4), the word clause at factor 1, and (iii)'s two labelled forms.
- **L_time, L_type** are §3's exact per-frame score of both people's change times and types, on their own clocks.
- **L_dist** is the masked Gaussian NLL of each present frame's features given its held code: f̃^r_t ~ 𝒩(L^r ξ̄^r_t, B^r(0)). Under `strong` his targets are his recorded features (targets only).
- **L_pair** is EO5's InfoNCE over partners, at the lift corner (§4.2).
- λ_PP, λ_D ∈ {0.3, 1, 3} and λ_pair ∈ {0.1, 0} are set by the gate rule (engineering).

**What learns from what.**
- E, γ̂, W_p, α, W_r, C₀, γ₀, ω, MLP_c, MLP_ℓ, M, L, Π, VIB and D_θ all learn.
- **R never learns** (`tc.R_isolated`).
- ρ is a running normaliser.
- ω learns from L_harness and L_time only, never from L_pair.

**The types.** Learned types of a change's content (its mark in tolerance units). They are unnamed and never targets of their own definition. A probe's reading of a type is never a row, a log name or a word for Claude. The alive condition on types (§1, item 25) is engineering.

### 4.2 L_pair at the lift corner (EO5's scoring, carried and repaired)

- **The windows.** Windows of 300 frames run lines (1)–(2) from C₀ on 4 candidates for his seat:
  - the aligned stream;
  - three shifts of the same interaction, uniform in [60 s, length − 30 s].

  If that range is empty, the same pair's other interactions are used, labelled. There is no circular shift.
- **Inside the windows** the rate is held at its window-start value and m = 1 (a training-only pass; labelled). MLP_c is not evaluated.
- **The score:** s = MLP_s(the her → him and him → her quadrants of Λ_lift at lags ℓ ≥ 2, at the window's end). Λ_lift is Λ at ω = (1, −1, −1, 1), **fixed, with no gradient from L_pair to ω**.
  - The lift is invariant to both marginals, so neither person's base rate nor the session's phase can win it.
  - MLP_s is 324 → 64 → 1 and is training only.
- **L_pair** = −log softmax(s)[aligned].
- **Diagnostics (read by nothing):**
  - other-session negatives, as a separate term;
  - a near-aligned negative at ±1–2 frames. If it is as easy as the 60-s one, the label "short-lag alignment may reflect clock offset or bleed" is printed beside every cross-quadrant result;
  - L_pair on face-only against voice-only codes;
  - the phase-0 offset and bleed measures (`qc.offset_bleed`).
- **λ_pair = 0 is a Rule-A cell judged on held-out L_pred only,** so L_pair cannot select itself.

### 4.3 Why this objective gives her state what the Principles ask

**No term rewards his expressions.**
- L_time, L_type and L_dist are likelihoods of both people's records under her model. They are maximised by calibrated prediction, never by more or fewer changes of his. The survival terms charge every expected change that did not come, on that person's own clock.
- L_pair rewards *detecting* the alignment of two recorded streams. It scores no act of hers and is indifferent to whether he is contingent on her. Watson's "contingency maximising" is left out (Principle 6).
- No act is generated, scored or chosen.

**What the state is made to carry:**
- **Persistence.** C is the only path from a past change to any later forecast. Its slow lags and the pull carry it across turns and, by the absence clock, across days (Goal). Its carry across gaps is scored; only the carry, not the Δt-shape.
- **Contingency in time.** L_time pays for a state whose read predicts *when* each person's next change comes on their own clock. Because the law's parameters are a function of the lift-normalised table addressed by both people's traces, the cheapest way to predict his next change after hers is to hold "what of his follows what of hers, and how long after, against how often it comes anyway".
  - That is the dyadic coupling the brief names as an open problem ("two agents' models coupled in real time as one dyadic system"), now with its time course.
  - It is also the engine's own estimate of what S5 will measure on the human, held as state and never rewarded. S5 is judged by the accepted instrument, never by this estimate.
- **Contingency, not prediction alone.** L_pair at the lift corner forces the cross quadrants to separate aligned from shifted partners on co-occurrence, beyond each person's rates.
- **Learned, not derived.** All of these are learned:
  - what a change is;
  - its types;
  - how often each person changes, relative to the pinned pooled share;
  - the waiting-time shapes;
  - how the table modulates them;
  - the lags;
  - the forgetting rate;
  - what is read.

  The forms (send-on-delta, a decayed outer-product table, a log-normal mixture) are stated primitives with no behavioural content.
- **Principles 1 and 2.** Continuous features in; no label; no emotion variable; the code h is unnamed.
- **Principle 3.** §5.
- **Principle 6.** No reward term.

---

## 5. Principle 3: `strong` live with D19 in EN2's form; `complete` booked beside

### 5.1 What of him reaches each part (under `strong`)

| Consumer | His raw recorded frames | His raw stored rows | R at his recorded frames | Validity, presence, words |
|---|---|---|---|---|
| ξ•, ε•, ξ̄•, u•, s•, ∅•, e•, C, traces, h, the law, the rates | no | none exist | yes (frames t−7 … t, through (1s)) | yes (exposure, presence, word clause inside R) |
| code for her targets; for his targets | no | — | yes | yes; his recorded features are training targets only |
| keep flag (v10's `keep_flag(keep_stat = hers_reading)`) | no | no | yes: his 0.1-s step through R against persistence (D19) | validity pattern only |

- **The defining test is `p3.her_state[tc]`, the pinned door.**
  - Serve R's outputs at his recorded frames from the fp32 cache. Perturb his raw body channels by random δ over a 64-frame window, with a forced change, a forced ∅• and a forced gap step.
  - Every listed quantity, both persons' (μ, σ²) and the keep flag must be **bit-identical**. A power check unpins R and must see C move.
  - It runs on v10's batched full grid on every code change: every singular-evening, keep, criterion, floor, pull, `nonarrival` and `k4_phase` cell.
- **His half of κ_t** is masked by `p3.kappa_inverse`. His covered K4 groups are zeroed before R.

### 5.2 `complete`

- **"`complete` = `strong` for the state":** nothing of his raw stream is stored at either form.
- **`complete` still changes his target space** (readings, R†). This stand-alone does not represent that. Hosted, Δ(complete ‖ strong) applies and is never printed as zero.
- `complete` is booked beside `strong`, labelled broader, and is never the live arm by this file's choice.

### 5.3 The keep statistic and D19-tc

- **J-tc builds no keep statistic.** It reads v10's flag only (`keep_stat = hers_reading` under the strong forms; `all` under `weak`; `hers` only as v10's gate cell).
- Under `strong`, `common` keeps EN2's meaning, labelled: "her surprise against her forecast and his change as her body reads it, against persistence; an expected change of his that does not come cannot make a moment singular under strong".
- **D19-tc (an evaluation in D19-e, read by nothing).**
  - **Definition:** the per-frame surprise of his recorded change record in her coordinates: −[ε•_{t+1} log λ•_{t+1} + (1 − ε•_{t+1}) log(1 − λ•_{t+1}) + ε•_{t+1} log P(type)].
  - **It passes the pinned door** (`p3.tc_d19e`): his record is a function of R at his recorded frames.
  - It is computed on validation only and standardised by its own pre-registered running scale (half-life 10 lived minutes). `guard.d19e_unread` covers it.
  - **Wording, as ruled:** "under the EN critics' ruling (the pinned door), forecasts that read his raw stored rows are inadmissible; D19-tc passes the door and is an admissible evaluation, read by nothing; it becomes live only by the fidelity rule, filed by the Principle-3 owner."
  - **What it would change if ever adopted** (so that the fidelity rule can weigh it):
    - (a) it counts his non-arrival, timed on his own clock;
    - (b) it is conditioned on her own recent changes, so his surprise would depend on what she just did;
    - (c) it lives on the learned change record, not on reading steps.

    Nothing is adopted.

### 5.4 Seat symmetry

- `own_code = reading` (main) reads her frames through R too. That is not asked by Principle 3 and is not broader (CCEN3's ruling).
- It is the main value here for a mechanical reason: **one E, one γ̂ and one W_p then serve both seats in the same coordinates**, so a type means the same change in her and in him. The diagonal of the her → him quadrant is then a content-matched answer.
- The arm `own_code = raw` (her raw, his through R; two input types) is printed with its cost **apart from any Principle-3 price**, labelled: "types are then comparable across seats only through W_p on tolerance units".

---

## 6. `omission.stings`: the drawn `nonarrival` row on a contingency state

**His mark.**
- ∅•_t = o• · pres•_t · (1 − ε•_t) · 𝟙[S•_{t−1}(s•_{t−1} + Δ) ≤ κ^∅]. In words: under the law held before this frame, read at **his own age**, his staying unchanged through this frame has probability at most 0.05, and he did not change.
- It is written into C as **his non-arrival column**. So the table counts, at each lag, "after her change of type j, his expected change did not come", beside how often it could have come.
  - Watson's sufficiency and necessity of her changes for his non-arrivals become points of the learned contrast.
  - This is what CCEO3 asked of J-tc: ∅• fires from his survival law conditioned on what she just did.
- **Her changes move the law, never his clock** (chk.py (b); `tc.clock_per_person`).
- His clock restarts at his mark, labelled: "with the row on, the law after a mark is the law of a fresh wait, read from a state that holds the mark".
- κ^∅ = 0.05 is engineering ("the mark's level; its effect is learned and can be inert"); the arm 0.2 is reported. ∅ marks are never scored.

**Sub-rows** (EK3's encoding; u stays at 40; drawn as the harness draws EK3's encoding; none chosen, none a default):
- sub-row 1, his mark: off, on;
- sub-row 2, under "on" only: `present` (his clock runs only while he is present) or `session` (his absence counts toward his age).

**`self_nonarrival` ∈ {off, on}** is her own mark by the same rule on her own clock. It is **an engineering arm outside every switch**:
- main stand-alone runs: off;
- a per-stream ½ draw at gate scale only;
- cells split by the arm wherever it varies;
- never reported against `omission.stings` (CCEK3 1).

Her marks write only her column and reset only her clock.

| Stance (DU1–DW2, CCEI3, CCEJ3, CCEO3) | J-tc |
|---|---|
| his non-arrival enters training evidence | always: per-frame survival terms of his law on his own clock |
| enters beliefs | always: every read conditions on his own age s• |
| enters the written state | **row on:** as a timed mark, his ∅ column, conditioned on her recent changes. **Row off:** never as a mark. It still enters C as exposure without his event (his sufficiency falls), untimed. That is EO5's by-construction write: not separable from elapsed exposure; labelled, not repaired |
| at `nonarrival = off` with her arm on | her marks reset her clock and write her column only; a quiet span of both cannot be written as his mark (CCEO3 ruling 12, repaired by the clocks) |
| compensator in the write, graded | not representable: the mark is coarse, at one survival level |
| only evidence (never beliefs) | not representable: the read conditions on s• by construction |
| not missing at random, state side | sub-row 2 |
| not missing at random in beliefs and evidence | not representable (MAR) |
| across a gap step (the switch's main live case) | not representable: ages reset at gaps; the gaps are synthetic |

**B.10's O3 cell for this family:** "drawn `nonarrival` row for the timed mark; at off, his non-arrival still enters as exposure without event (by construction, not separable)". Both are stated. Nothing is decided.

**Long-quiet tail.** Beyond the training support of in-session quiet spans, each person's hazard tends to β(h) by construction (memoryless). The believed chance of his next change then neither falls to 0 nor returns to a population constant. Labelled beside `omission.stings` and `detach`; nothing decided.

---

## 7. Implementable directly

### 7.1 Forward pass (27 lines from `def` to `return`; shapes)

```python
def tc_step(inp, st, W, cfg):                                             # pure: (inputs, state) -> (reads, state, score inputs)
    st = tree_where(inp.reset, W.birth(), st)                             # a life's birth only: C<-C0, traces, ages, buffer 0; xb<-first code
    C, b, chi, xb, s, win, lawp, buf, h, pprev = st                       # [B,L,20,20] f64; [B,L,18]; [B,L,2]; [B,2,32]; [B,2]; ...
    u = W.rows(inp.u); f, v = inputs.clean(inp.f_raw, inp.face_present)  # validity from face_present, never the loader's zeros
    x = p3.code_input(f, v, inp.rd, u, cfg)                               # weak [f;v] both seats; strong/complete [R(y,m);m] both (own_code=reading)
    win = cat(win[:, :, 1:], x[:, :, None], 2)
    xi = W.E.last(W.E.body(win).float())                                  # code [B,2,32]; last layer, difference and q in fp32
    um = W.gamma() * (xi - xb)                                            # gamma = rho * gamma_hat; rho a no-grad population quantile
    q = um.pow(2).sum(-1)
    eps = st_hard(q.detach() >= 1, sigmoid(log(q + 1e-12) / 0.25)) * inp.pres   # line (1): change bit [B,2]
    xb = xb + eps[..., None] * (xi - xb)                                  # line (1): held code
    pc = (inp.pres != pprev).float(); g = cfg.gap_step(inp, u)            # presence change; gap step (none under a stopped clock)
    na = W.o(u) * inp.pres * (1 - eps.detach()) * (law.logS(lawp, s + W.Dt) <= log(0.05)).float()  # his by the row, hers by the arm
    s1 = (1 - g)[:, None] * (1 - W.pc_gate(pc, u)) * (1 - eps.detach()) * (1 - na) * (s + W.Dt)  # line (1): one clock per person
    e = cat([eps[..., None] * softmax(W.Wp(um), -1), na[..., None]], -1).flatten(1)       # [B,18]: typed changes, non-arrival
    xe = W.exposure(v, inp, u)                                            # [B,2] step-valid x self_write (her) / k4 eta (him)
    dt = cfg.step_time(inp.dt, g, u); C0 = W.C0() if pull_on(u) else 0.0
    rate = clamp_min(softplus(h @ W.Wr.T), W.rmin(u)) if pull_on(u) else W.rmin(u)
    C = C + expm1(-dt[:, None] * rate).double()[..., None, None] * (C - C0) + W.outer(buf, inp.keep_n).double()  # line (2)
    m = (1 - g) * W.sing(h, u)                                            # write weight before content (G1); n multiplied in next step
    b1, chi1 = W.traces(b, chi, e, xe, g)                                 # F_alpha, constants floored at 0.3 s, frozen on gaps
    lC = log(C + W.gbar()).float(); Lam = W.contrast(lC)                  # proportional pseudo-counts; omega per lag (init: lift)
    h = W.mlpc(mLN(cat([lC.flatten(1), einsum('blij,bli->blj', Lam, b1).flatten(1)], -1)))  # bf16 body
    lawp1 = W.law(h.float())                                              # per seat: beta, 8 log-normal comps, 8 type logits (fp32)
    mu, var = W.read(h, xb, lawp1, s1, inp.tau, inp.seat, p3.kappa(inp.kappa, u))  # line (3), fp32 decoder
    aux = (lawp, s, eps.detach(), softmax(W.Wp(um), -1).detach(), inp.pres, pprev, na)  # law before the frame, own ages
    return (mu, var), (C, b1, chi1, xb, s1, win, lawp1, (m, b, chi, e, xe), h, inp.pres), aux
```

Notes on the code:
- `W.outer(buf, n)` is m·n·[b; χ][e; x]ᵀ of moment t − 0.1, with n the flag of that moment from v10's ring.
- `W.pc_gate` drops his presence factor under sub-row 2 = `session`.
- (−expm1) is 1 − a, so the decay line is C − (1 − a)(C − C̄₀).

**Score (training only; the `score` hook):**

```python
def tc_score(aux_seq, chunk, cfg):                                        # exact per-frame score; ages carried, no interval spans a chunk
    lawp, s, eps, typ, pres, pprev, na = aux_seq                         # [B,L,2,...]
    d = (law.logS(lawp, s + Dt) - law.logS(lawp, s)).double()             # fp64; safe-where at s = 0
    t_term = where(eps > 0, log(-expm1(d)), d)                            # change in this frame | own age, state before
    k_term = eps * (typ * log_softmax(lawp.type_logits, -1)).sum(-1)     # the scored type: a stop-gradient target
    msk = pres * pprev * at_risk(cfg.pp_exposure)                         # absent seats contribute nothing
    return {'L_time': -(t_term*msk).sum()/msk.sum(), 'L_type': -(k_term*msk).sum()/msk.sum(),
            'L_dist': l_dist(chunk), 'L_pair': l_pair_lift_corner(chunk, cfg)}   # weights declared to the harness
```

### 7.2 Training

- **Run order:**
  1. readings cache: R's frozen readings in **fp32**, about 36 GB on disk, once, shared;
  2. phase 0b (`tc` group, synthetic tensors);
  3. the gate (20 % runs);
  4. freeze;
  5. main.
- **Recipe:**
  - AdamW at v9's settings, lr ∈ {3·10⁻⁴, 10⁻³} at the gate, cosine to 10 %, clip 1.0.
  - In fp32: C and the decay (fp64), the logs, the law, the decoder, E's last layer and the change decision. MLP_c's and E's bodies in bf16. TF32 off.
  - B = 64, L = 600, state carried and detached. C is checkpointed every 50 frames. One epoch. The K4 phase in the last 20 %. Operator rows drawn as the harness draws them, including the `nonarrival` sub-rows inside every run.
- **Phase 0b tests (code tests on synthetic tensors, not experiments):**
  - `tc.clock_per_person`: with C's read pinned, inserting or removing her changes leaves his ∅• frames and his ages unchanged;
  - `tc.s0`: finite values **and gradients** at s = 0;
  - `tc.p_unit`: p ∈ [0, 1], monotone in τ;
  - `tc.grid_exact`: the per-frame product equals the left-truncated interval form under a constant law, with ties and ∅;
  - `tc.chunk_split`;
  - `tc.absent_neutral`;
  - `tc.no_second_backward` (under `priced`);
  - `tc.rho_share`: the pooled change share is within 0.5 points of ρ̄ after warm-up;
  - `tc.R_isolated`;
  - `ctg.pairwise_exposure`: independent masked streams give lift 1 within 1 %;
  - `tc.gbar_unbiased`: chk.py (c) on tensors;
  - `ctg.order_free`;
  - `own.stopped_held`;
  - `p3.her_state[tc]`, `p3.tc_d19e`, `p3.kappa_masked`;
  - `slot.conform.*`, including `keep_lag`;
  - `keep.flag_fp32_source`;
  - `data.face_zero_is_invalid`;
  - `qc.offset_bleed` (a measurement printed, never a selector);
  - `mem.reserved`;
  - `perf.card_timing` on the real iterator, with the session cache warm.

### 7.3 Arms, corners, baselines, decision rules

**Rule-A arms** (engineering; chosen at gate scale on held-out L_pred; cells over every singular-evening, floor, pull and `nonarrival` cell, never pooled; K4 flip check applied):
- K ∈ {8, 16};
- the rate form, {clocked, blind} × {context, static} (CCEK1's 2 × 2; v10's one blind definition);
- λ_pair ∈ {0.1, 0};
- `law` ∈ {lognormmix, rmtpp};
- `def_grad` ∈ {priced, joint};
- λ_PP, λ_D.

**Calibration:** `pp_exposure`.

**Reported only:**
- ρ̄ ∈ {2.5 %, 10 %};
- `own_code = raw`;
- `self_nonarrival`;
- κ^∅ = 0.2.

**Never by loss:** ρ̄, `pair_lag_min`, the trace floor, ω_pair, κ^∅, `p3_form`, `keep_stat`, D19-tc's scale, and the offset and bleed measures.

**Corners that test the mechanism** (each must be beaten or priced):
- **`clock = shared`** (EO3's filed clock: every person's age reset at any change of either). This is the decisive test of the repair. It is never adopted, because it is the repaired defect.
- **no table** (C frozen at C₀, rate 0): the law then reads only traces and ages.
- ω fixed at the lift; ω fixed at sufficiency (linear attention's normalisation).
- no Λᵀb read.
- `alphabet = split` (one W_p per seat).

**Baselines:**
- the harness's GRU, Mamba-2 and GDN at ≈ 1 M;
- **EO3 (repaired: per-person clocks, ρ, fp64 score) and EO5 (repaired: lift corner) at equal state, gate scale**, as EO1's slot item 14 asks;
- the GRU with a cloglog hazard head (EK3's C3);
- EK2's lean coupling and EK3's events line, borrowed where they are in the set.

**Timing comparisons** are made on one frozen change record (J-tc's E\* at decimation 1): J-tc's law, EO3's law, the `clock = shared` corner and the GRU hazard.

**Decision rules (fixed before training):**
1. J-tc earns a wave slot if all three hold:
   - its 2–30-s L_pred is within one seed SD of the best ≈ 1 M baseline;
   - its NLL_time on the frozen record beats both EO3-at-equal-state and `clock = shared` by more than the seed spread;
   - its cross-quadrant L_pred gain over the self-quadrants-only corner falls on the shifted partner (EO5's prediction 1).
2. Otherwise it is a reported diagnostic family.
3. **No operator row is chosen by loss.**

**Ablation predictions** (Principle 5; written before anything is built; predictions, not results):
1. **Clock.** Under `clock = shared`, his ∅• rate falls as her change rate rises (by construction). Under per-person clocks, his ∅• rate given the law does not depend on her change rate. His NLL_time at long ages worsens under `shared`.
2. **Timed answer.** Zeroing her traces in Λᵀb raises his NLL_time over his ages 0.3–3 s after her changes, more than at other ages. Delaying his stream by 1 s in evaluation moves the mode of his hazard after her changes by about 1 s. An autocorrelation artefact would not move it.
3. **Non-arrival column.** With the row on, the her → him lift onto his ∅ column is above its shifted-partner level in dyads where his own change rate is high. With the row off the column is empty, and his sufficiency (from exposure without his event) carries the same information untimed.
4. **Lift corner.** With λ_pair = 0, the real-against-shifted gap in the cross-quadrant lift shrinks. With the scorer at learned ω (EO5 as filed), other-session discrimination rises while same-session discrimination does not.
5. **Across gaps.** Under the clocked rate the cross-quadrant lift after a day's absence lies between the life's and C₀'s. Under blind it does not depend on Δ (only the carry is scored).

---

## 8. Shapes, parameters, cost, memory and price

### 8.1 Parameters (≈ 1.27 M under `strong`; arithmetic in /tmp/claude-0/EP6/)

| Item | Count |
|---|---|
| E, reading input type (49·128·8 + 128 + 128·32 + 32) | 54,432 (raw type, `weak` or the `own_code = raw` arm: 73,888) |
| γ̂ (32); W_p (8 × 33); α (4); W_r (4 × 128 + 4) | 816 |
| C₀ (4 × 20 × 20); ω (4 × 4); γ₀ | 1,617 |
| MLP_c 1,672 → 256 → 128 | 461,184 |
| MLP_ℓ 128 → 256 → 66 | 49,986 |
| M^r (2 × 32 × 8); L^r (2 × (32·65 + 65)) | 4,802 |
| Π, VIB, D_θ, B(τ): v9's decoder, as EO5 uses it | ≈ 0.7 M |
| **Total learned** | **≈ 1.27 M** (EO3 ≈ 0.89 M strong; EO5 ≈ 1.85 M as filed, ≈ 1.1 M with its m2 repair) |
| L_pair scorer MLP_s (324 → 64 → 1), training only | 20,865 |

R is v9's frozen map, trained once by `pre`. It is not counted here.

### 8.2 State, cost per frame, memory

- **State per stream** (≈ 17.5 KB):
  - C: 1,600 fp64;
  - traces b [4, 18] and χ [4, 2];
  - held codes [2, 32]; ages [2]; the code window [2, 8, 49];
  - the previous law [2, 33]; h [128];
  - the one-frame buffer;
  - pres_{t−1}.
- **Cost per frame, live, B = 1:**

  | Part | Multiply-adds |
  |---|---|
  | R | ≤ 0.3 M (shared with any reader; ≈ 0 in training, cached) |
  | E on both seats | ≈ 0.11 M |
  | the write | 1.6 k fp64 |
  | logs and Λ | ≈ 7 k |
  | MLP_c | 0.46 M |
  | MLP_ℓ | 0.05 M |
  | the law at H horizons | 8 erfc per seat per horizon |
  | D_θ | as v9's (1–2 M) |
  | **Total** | **≈ 1.8–2.8 M** (EO3 0.9–1.3 M; EO5 2.5–3.5 M) |

  The 10-Hz live budget on the Mac is met with a large margin. On frames with no change, line (1)'s output and the table's event block are unchanged, but the exposure and traces move, so MLP_c runs every frame.
- **Training memory** at B = 64, L = 600 (an estimate from shapes; `mem.reserved` measures it):
  - MLP_c activations ≈ 0.3 GB;
  - E windows ≈ 0.2 GB;
  - C checkpointed every 50 frames ≈ 0.05 GB;
  - L_pair windows (no MLP_c) ≈ 0.2 GB;
  - the decoder as v9's.

  **Peak ≈ 5–8 GiB allocated, ≈ 6–9.5 GiB reserved: ≥ 12 GiB headroom on the 24-GB card with a display.** The 1.8 GiB rule holds without a named condition.

### 8.3 GPU-hours (arithmetic, not measured; κ̂ from phase 0a replaces every home figure)

**The basis.**
- EO5's per-run footing (3.0 data-centre GPU-h per full run at 2.5–3.5 M MAC per frame), scaled to J-tc's 1.8–2.8 M.
- Plus the stated convolution's window, the per-frame law, and L_pair's windows without MLP_c (+≈ 5 %).
- **One full run: 3.2 (2.4–4.4).**
- No fp64 term matters at home: 1,600 fp64 numbers per stream per step.
- κ block type: EO5's (dense per-frame MLPs; small fp64 elementwise). No new type.

**J-tc on its own:**

| Block | Data-centre GPU-h, central (low–high) | Home h at κ 1.3 / 1.6 / 2.0 |
|---|---|---|
| readings cache, fp32 (once; shared by any reading entrant) | 0.75 (0.5–1.0) | 1.0 / 1.2 / 1.5 |
| phase 0b `tc` group | 0.3 (0.2–0.4) | 0.4 / 0.5 / 0.6 |
| gate, 11 runs at 20 %: main; ρ̄ 2.5 %, 10 %; λ_pair 0; `own_code = raw`; `law = rmtpp`; `clock = shared`; rate blind, static; ω at the lift; no Λᵀb | 7.0 (5.3–9.7) | 9.1 / 11.2 / 14.0 |
| EO3 and EO5 (repaired) at gate scale, equal state (the decisive comparisons) | 1.9 (1.4–2.6) | 2.5 / 3.0 / 3.8 |
| main, 1 seed | 3.2 (2.4–4.4) | 4.2 / 5.1 / 6.4 |
| **lean (net of the cache)** | **12.4 (9.3–17.1)** | **16.1 / 19.8 / 24.8** (0.67 / 0.83 / 1.03 days) |
| lean with the cache | 13.15 | 17.1 / 21.0 / 26.3 |
| full set adds 2 seeds, a long run (2×) and the two strongest corners as full runs | +19.2 | +25.0 / +30.7 / +38.4 |
| **full set (net of the cache)** | **31.6 (23–43)** | **41.1 / 50.6 / 63.2** |

**Against EO3 and EO5 apart** (each on its critic-repaired lean, CCEO2's figures):

| | Data-centre central | Home h at κ 1.6 | Note |
|---|---|---|---|
| EO3 lean (repaired) | ≈ 11.7 | ≈ 18.7 | per-person clock and ρ would not change its price materially |
| EO5 lean (repaired; includes its cache and phase 0b) | ≈ 19 | ≈ 30.4 | L_pair windows repaired |
| **EO3 + EO5 apart** | **≈ 30.7** | **≈ 49.1** | six lines; two families; two gates |
| **J-tc lean with the cache** | **≈ 13.15** | **≈ 21.0** | three lines; one family; both parents at gate scale inside |
| difference | −17.55 (−57 %) | −28.1 h | J-tc costs +1.45 over EO3 alone and −5.85 under EO5 alone |

- If both parents are already in a set at full lean, J-tc's comparisons block (1.9) is borrowed, and J-tc's net adder is 11.25.
- **On the same seed count as EO5's lean (2 seeds),** J-tc is 16.35 against EO5's ≈ 19.

**Inside the sets the critics proposed** (prices only; none ranked; the final set is the operator's):

| Set (not a ranking) | Data-centre central | Home h at κ 1.3 / 1.6 / 2.0 | Home days at κ 1.3 / 1.6 / 2.0 |
|---|---|---|---|
| CCEO1 A / CCEO2 (199.3) + J-tc lean with cache | 212.45 | 276 / 340 / 425 | 11.5 / 14.2 / 17.7 |
| CCEO3's set (187.35) with J-tc lean (net of phase 0b, 12.85) in place of EO5's lean (15.8) | 184.4 | 240 / 295 / 369 | 10.0 / 12.3 / 15.4 |
| the same on CCEO2's repaired EO5 figure (≈ 18.8 net) for comparison | 190.35 (with EO5) vs 184.4 (with J-tc) | — | — |

---

## 9. What J-tc adds over EO3 and EO5 apart, and what it gives up

**What neither parent can represent alone:**
1. **A waiting-time law of each person modulated by a base-rate-normalised, trace-addressed contingency table.**
   - EO3's hazard could come to depend on her changes through its gated cell, but nothing normalises that dependence by either person's rate, and no table holds which of her kinds is followed by which of his.
   - EO5 holds the table, but has no law of *when*. Its lags are four exponential windows.
   - J-tc reads "he answers this kind of change of hers, about this long after, more than he changes anyway" from one state.
2. **Non-arrival as a contingency event.**
   - With the row on, "after her change of type j, his expected change failed to come", counted against exposure, is an entry of N. Its sufficiency and necessity are points of ω.
   - EO3 had the mark but no table.
   - EO5 had only exposure without event, untimed by any law.
3. **Her activity can change the law of his answer but cannot reset his clock.**
   - In EO3 as filed the two were confounded (CCEO1 EO3-S1).
   - Here the dependence of his hazard on her changes is learned content of the table. The age it reads is his own.

**What it gives up:**
- **EO3's free gated content.** Everything the state holds is typed change counts, non-arrival counts and exposure (plus the held codes, which carry the present content). What changed beyond K types reaches the state only through its type. In EO3 MLP_h could write anything.
- **EO5's level-sensitive frame events.** EO5's types responded to a reading level as well as a step. J-tc's events exist only at changes, so a sustained level is not an event.
- **EO3's 32-dimensional mark density.** Content beyond the type is predicted through L_pred, not scored as a mark.
- **EO3's "moves" across an absence.** The table only fades (§11).
- **The partialled slope** (net of his own past; Σbbᵀ not kept), as in EO5.

**Special cases and corners (exact by flags):**
- `clock = shared`: EO3's filed clock (the corner the repair is tested against).
- C frozen at C₀ with `law = rmtpp`: the hazard per frame is 1 − e^{−β(h)Δ}, with h a function of four exponential traces of learned marks. That is a nonlinear multivariate Hawkes intensity with learned exponential kernels on learned events, not normalised by base rates.
- `law = rmtpp` alone: an exponential hazard (RMTPP-type, Du et al. 2016, from memory) modulated by the lift.
- **At J-a's no-pull, full-validity, one-writer corner,** with J-a's alphabet set to J-tc's change types and non-arrival column, N, B, E and T are a linear projection of J-a's sufficient statistics (Σbbᵀ dropped). That is the only overlap; J-a has no waiting-time law.
- Line (2) is EO5's line (1) with the alphabet replaced (typed changes and non-arrival), per-seat exposure scalars (the distinct form) and a buffered write.
- Line (1) is EO3's line (1) without b_t, with per-person clocks and ∅ displayed.
- **Neither parent is a special case of J-tc, and J-tc is not a special case of either.** EO3's gated cell is not a table, and EO5's frame-level reading events are not changes.

**Beside CCEO1's J-sp** (EO3's record on EO4's spectrum):
- J-sp gives EO3 a state that flows between boundaries, and its survival reads "from now" with no clock.
- J-tc gives EO3 a contingency state and keeps per-person clocks.
- A join of all three would need a fourth line (the spectrum and the table are two states), and is not written.

---

## 10. Hosting: a stand-alone family in v10.1

- **The kind:** `family = tc` under EP1's `Family` protocol (CCEO2 C-1):
  - `step` = `tc_step`;
  - `init_state` (a birth resets everything, mid-chunk included; no reset at a partner change);
  - `read` = line (3);
  - `score` = `tc_score` (the chunk-level hook, C-2: L_time, L_type, L_dist, L_pair with their declared weights);
  - `u_map` (§11);
  - `ckpt_sizes`;
  - `needs_reading = True` under `strong`, `complete` or `own_code = reading`.

  No map line runs (`slot.conform.protocol`: a family runs none of the map's line (1)).
- **It reuses by v10's canonical names:**
  - `inputs.clean`, `reading.R` (one frozen map, `R.pre_hash`), `p3.mask_him`, `p3.kappa_inverse`;
  - `keep_flag(keep_stat)` and v10's flag ring;
  - `sing`, `cfg.step_time`, `absence_clock`, `u.absence_flow`, the floor row, `OperatorRows`, `mLN`;
  - Π/VIB/D_θ, the K4 masks and the write copy, `ckpt`.
- **The slot contract, item by item:**

  | Item | J-tc's entry |
  |---|---|
  | 1. lines | 565 / 668 / 585 |
  | 2. protocol | `Family` |
  | 3. read | (μ, σ²) for both persons through D_θ(VIB(Π[·])), fp32 |
  | 4. time | Δt only from `cfg.step_time`; the stance entry "only fades" |
  | 5. validity, R | R(f, v · k4mask); mLN; under the strong forms his frames reach it only through R |
  | 6, 6′. keep | the flag only through `keep_flag`; **`keep_lag = 1`, buffered** |
  | 7. "off" | bounds registered: the write is at most one frame's mass; the tanh-free table has no saturation bound; event-range saturation logged on flagged moments under the Wilson rule |
  | 8. rows | §11; no new u slot; `nonarrival` uses the existing sub-rows |
  | 9. routes | §11, prefix `TC-` (EP1's registry may alias it) |
  | 10. memory | B = 64 |
  | 11. price | §8.3; κ type: EO5's |
  | 12. objective | no term rewards his expressions; `score` reads no frame beyond the chunk |
  | 13. births | as above |
  | 14. comparison | EO3 and EO5 repaired at equal state; EK3's line and EK2's coupling where booked |
  | 15. Claude | nothing reaches a prompt |

- **Interface items for EP1 (v10.1), none changing a v10 line:**
  - the `Family` protocol and `score` hook;
  - slot item 6′ with the buffered option;
  - `needs_reading`;
  - the fp32 readings cache (shared with EP4);
  - `qc.offset_bleed` in phase 0;
  - the route prefix `TC-`;
  - B.10's O3/O5 cells for this family (§6, §11);
  - a B.1 row at 12.4 lean;
  - `tc` in the phase-0b groups.
- **Refused:**
  - J-tc inside S or C as a `second`: the map's own lines plus three is more than three;
  - a hosted arm beside a host: five lines;
  - EO3's gated cell beside the table: four assignments.

---

## 11. The standing checklist and the settings rows (no switch decided; no default labelled chosen)

### 11.1 G1–G5, H1–H3

- **G1 at "off":**
  - the write weight m and the rate are read from h before the moment's content;
  - ∅ reads the law held before the frame;
  - the type (what changed) enters only the written content, never a gate.

  **One exception, stated:** the change bit is a selection by size (‖u‖ ≥ 1), as in EO3.
- **G2–G4:** keep criteria `common` and `own` per `p3_form`, never pooled. Under `strong`, `common` means "her surprise plus his movement through her body", labelled as v10-1 (d).
- **G5 line:** "only changes and marks are events, at every level; a change is selected by its size against a learned tolerance at a pre-registered pooled rate, never by which axes moved; a moment's write is at most its own frame's mass (events and exposure in [0, 1]) times n, and it fades at the same learned rate as every other moment, so size changes persistence at no level."
- **H1:** m sees the present only through n and h_{t−1} (logged).
- **H2:** the floor's levels span the gap law.
- **H3:** hold of individual moments is not representable (no per-moment storage).

### 11.2 Settings rows (placement facts only; every level open)

| Switch or row | Place in J-tc | Levels (none chosen, none default) |
|---|---|---|
| **Principle 3** | `p3_form`; `strong` live with D19 in EN2's form; `complete` booked beside, "equal for the state; changes his target space", labelled broader; `weak` | as the record |
| **K4, its readings, shares** | his codes, changes, marks and exposure that **write** come from the write copy (his E window doubled under strict readings); ∅• scaled by the whole-seat `k4_write` (min over covered groups); his targets from full features | shares (0.4, 0.2, 0.4); word clause at 1; (iii)'s two forms the host's |
| K4b | no place | — |
| **the singular evening, `keep_singular`** | ς in m: `off` (ς ≡ 1; **a moment's write is bounded by construction by its frame's mass**) and `learned` are representable; the dilute levels {8, 4, 2} are **not separable** from off (no error enters the write) and raise; keep × budget × criterion through n (`keep_lag = 1`, buffered); `keep.decay`, `keep_vs_floor` not representable | the record's levels |
| the keep criterion | v10's `keep_stat`; D19-tc an evaluation (§5.3) | as the record |
| **`omission.stings`** | the drawn `nonarrival` row: his mark (sub-row 1) and his clock under absence (sub-row 2); at off his non-arrival enters only as exposure without event (by construction, labelled); `self_nonarrival` an engineering arm outside the switch | off / on-present / on-session, drawn as EK3's encoding |
| **`own.time`: absence clock** | κ_u(Δ) on gap steps reaches the table's decay; stopped ⇒ no gap step ⇒ everything held | {raw; warped; stopped} |
| **`own.time`: absence flow** | **only fades by construction** (no autonomous dynamics in a table); "moves" not representable, and its configuration raises; stopped + moves ≡ only fades ≡ held; stance column: "only fades" | {moves; only fades} as a row; this family hosts one |
| `gap_grad` | no place | — |
| **`ache.ages`** | **no place** (no deficit exists). Placement fact, belonging to other rows: over an absence the table ages by κ_u (`own.time`) and r_min (the floor). The per-person ages are waiting-time arguments reset at every gap, not a deficit's duration | — |
| **`mourn.drains`, `drain_scope`, `partner_maps`** | a drain returns C (or its scoped quadrants) to **C₀, whatever the pull** (a drain's destination never depends on the pull row); the change record (held codes, ages) is the present stream's state, not drained (labelled); `drain_scope` {whole table; his quadrants (her → him, him → her, him → him, his ∅ column)} both representable, live only; `partner_maps` drawn only if `iter.partner_changes` > 0, with the her-seat label | the record's rows |
| **erasing or overlaying** | erase only, by decay; overlay not representable | — |
| `cause_birth`; `write_depth` | no place | — |
| **`permanence_floor`** | r_min clamps the rate; half-life, one-month and one-year columns are the harness's | {none; 1/week; 1/day; 1/hour} |
| **the prior pull on means** | C̄₀ ∈ {C₀; 0}; every (pull, floor) cell definable; (pull off, floor > 0) fades counts toward 0, lift 1, "toward holding nothing", not toward the birth state | the joint row's cells, drawn as the harness draws them |
| **ϑ_N** | no site (no acts, no body variables) | — |
| **`seek.forecast`** | no act path; routes TC1–TC6 below, each guarded; the direct effect is not computed here | — |

**No place in J-tc** (the record's no-place list kept; none mapped onto a setting here): `hostile.binds`, `bond.any`, `detach` (∅ releases nothing; the long-quiet tail label sits beside it), `letgo.operator`, L25, L27, `protest.valued`, `disclose.valued`, `attn.feeds` (his attention enters only as reading-space changes, which feed no need variable; none exists), K4b, K9/Q36, `send_snippets`, the habit exponents, guests' templates, `ache.ages`.

### 11.3 `seek.forecast`: routes named, none wired

**Guard `guard.tc_no_act`.** No act is generated, scored or chosen. Each route below carries the label "encodes no act path; broader than `seek.forecast = off`; not the record's direct-effect form; a guard, not a decision".

| Route | What it is |
|---|---|
| TC1 | his law after a counterfactual change of hers injected into line (1) (EO3's TP1) |
| TC2 | a change of hers withheld, which moves the timing of ∅• through his law. Under per-person clocks this is **through the law only**, never through his clock |
| TC3 | the content-addressed read Λᵀb (EO5's C1) |
| TC4 | D19-tc at a substituted record of hers (EO3's TP4; EO5's C2) |
| TC5 | the L_pair scorer (training only, not exported; EO5's C3) |
| TC6 | the her → him quadrant of Λ in h, and the dependence of his hazard on her traces (EO5's C4). Any future act head reading either is a route |

All six are listed for EP1's registry.

### 11.4 Labels (context only)

- The lift and log T measure how contingent and how surely. They are not a stability of coordination.
- **The contingency and the hazard's dependence on her are predictive, not causal.** In closed loop her following and his persistence can raise the her → him lift and shorten his modelled latency with no path from her to him. EO6/EP5 is the causal slot.
- Gaps are synthetic. Every Δt-shape across a gap is "set by construction; only the carry is scored".

---

## 12. Comparison with existing operations

| Operation | What J-tc does that it cannot | What it does that J-tc cannot |
|---|---|---|
| **Attention** (softmax(QKᵀ/√d)V) | a read normalised by both marginals and the total (the lift), and a law of when the next change comes on each person's clock, from a fixed-size state at constant cost per frame. Attention returns E[value \| query] with no base rate of the value side | direct recall of any past moment's content |
| **SSMs (S4, Mamba)** | a second-order table (outer products of lagged events and exposure) under learned change events; time enters as the argument of a survival law, and a quiet span is a quantity the read conditions on. The traces are a diagonal SSM; nothing above them is | dense first-order mixing of every frame; long linear memory of content |
| **Linear attention, fast weights, Kalman fast weights** (Katharopoulos et al. 2020; Ba et al. 2016; DeltaNet and GDN; from memory) | line (2) is a decayed Hebbian outer-product memory with exposure. Linear attention's read is Watson's sufficiency, one corner of ω; the lift and necessity need the value-side marginal and the total, which no delta-rule memory keeps; and none has a waiting-time law | associative storage of arbitrary values; Kalman fast weights' posterior certainty |
| **LSTM, GRU** | exact pairwise exposure under masks; an exact long-gap step; a scored point process of when each person changes, on their own clock | free per-frame content (EO3's cell is the nearest; §9) |
| **NTM, DNC** (from memory) | C is a temporal link matrix over learned change types of two people, plus non-arrivals, with exposure-matched marginals and a timing law | external addressable memory |
| **Multivariate Hawkes; the neural Hawkes process** (Mei and Eisner 2017) | duration dependence on each person's own clock (any shape, from the log-normal mixture), modulated by a base-rate-normalised table; learned events; an exact grid likelihood without a Monte-Carlo integral. The `rmtpp` + frozen-table corner is a nonlinear Hawkes intensity on learned exponential kernels | a state that flows between events |
| **Modulated renewal processes** (Cox 1972, from memory) | the nearest classical form: a hazard on the time since a person's own last event, modulated by covariates. J-tc learns the events, the baseline shape, and the covariates, which are a contingency table of both people | — J-tc is in this class, trained end to end |
| **RMTPP; LogNormMix** (Du et al. 2016, from memory; Shchur, Biloš and Günnemann, ICLR 2020) | two people on separate clocks with cross-person modulation through a lift-normalised table; learned events from continuous streams; presence, gaps and Principle 3 | — the law is LogNormMix's |
| **EO3** (point process) | per-person clocks; base-rate normalisation; non-arrival in a table | a free gated state; a 32-dimensional mark density; "moves" across an absence |
| **EO5** (contingency) | when, not only which; non-arrival as a timed event | level-sensitive frame events; a shorter display |
| **EK2's coupling and J-a** | the necessity and lift corners; timing; no inverse, no fp64 covariance | the partialled slope; an exact posterior |

**Original here:** Watson's two indices, held per lag between learned send-on-delta changes and non-arrivals of two people, are the state. That state modulates each person's own-clock waiting-time law. So "whether he answers her, and when" is one learned object, with nothing named.

---

## 13. Ingredients (cited to the X-files and the parents) and what was left out

| Ingredient | Source | Where |
|---|---|---|
| a point-process likelihood of both people's events, learned | X2 I29 (Reports 34–54) | L_time, L_type |
| an event-gated write; unwriting on omission as a drawn row, his only | X2 I9 | line (2)'s events; ∅• |
| a hazard read for timing (discrete-time survival) | X3 C3 | line (3); the grid likelihood |
| an elapsed-time step; a gap is one step | X3 B7 | Δt_t; κ_u on gap steps |
| presence as a point of the domain | X3 B8 | presence resets of the clocks; MAR exposure |
| a store of "when" | X2 I7 | the per-person ages and the law |
| learned forgetting hazards | X3 B5 | the rate a_t; r_min |
| evidence-counted state | X3 B2 | the counts and log T |
| one law for both people | X3 A8; X2 I2 | one E, γ̂, W_p and MLP_ℓ |
| reading him through her own generator | X3 A9 | (1s) |
| contrast against a mismatched or time-shifted partner | X3 D2; X2 I31 | L_pair at the lift corner |
| predicting both people's next features | X3 D1; X2 I32 | L_harness |
| a population prior plus a per-pair fast part | X2 I5 | C₀ and C |
| births at the population point | X3 B13 | the reset to C₀ |
| send-on-delta change of a learned code; the log-normal-mixture law | EO3 (Åström and Bernhardsson 2002; Shchur et al. 2020, confirmed by EO3's search) | line (1); line (3) |
| Watson's sufficiency and necessity; self- and interactive contingency together | EO5 (research/watson-1997-contingency-two-indices.md; beebe-2016-…; gergely-watson-1996-…) | ω; the four person quadrants |

**Left out, deliberately:**
- EO3's gated cell and its "moves" step (a fourth assignment beside the table);
- EO3's continuous mark density (CCEO2's weighting; CCEO1's unbounded scale);
- the price c_ev (the every-frame pull);
- EO5's frame-level reading events;
- other-session negatives in the trained term;
- a law of session returns across gaps (it would learn the synthetic law);
- a size-graded write at "off";
- partialling on his own past;
- any act head, value or reward;
- body variables;
- every named paradigm.

---

## 14. What could reach Claude

Nothing. No count, contrast, age, hazard, mark, code or score produces text or enters a prompt. **No fixed text for Claude is proposed.**

## 15. Left open (recorded, nothing decided)

- **ρ̄.** Whether a 5 % pooled change share puts changes at a useful grain is a question for the first run. The arms are reported, never chosen by loss.
- **The cost of per-person clocks.** Whether they beat the shared clock on his long-age NLL_time is the decisive corner. If they do not, the repair stays specified, because it is a correctness repair of the non-arrival mark, not an accuracy arm.
- **Clock offset and bleed.** How much of the shortest lag survives the phase-0 measures is a data question. The labels print beside it.
- **The `Family` protocol's exact names** are EP1's [P-EP1]. The route prefix `TC-` may be aliased there.
- **Whether chained lives change partner** (`iter.partner_changes`), which decides whether `partner_maps` can be contrasted in training.

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
