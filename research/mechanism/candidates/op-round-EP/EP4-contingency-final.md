# EP4: contingency, final

Designer EP4, round EP, 2026-12-22. Slot: row EP4 of op-round-EP/00-brief.md. **This file deepens EO5 (contingency as the state)** on the three EO critiques:
- L_pair is scored at the lift corner, so base rates and marginals cannot win it;
- the shortest lag is guarded against clock offset and speaker bleed by a dead time measured in phase 0, never chosen by loss;
- shifts are bounded by the recording;
- L_pair is re-priced;
- the readings cache is fp32, which keeps D19;
- "off" and the types are labelled;
- J-ct-inn is written and counted;
- an equal-state comparison with EK2 and J-a strong is booked;
- the operation is hosted as a stand-alone family (`family = ctg`) in v10.1.

**Read for this file:**
- op-round-EP/00-brief.md;
- problem-core-operation.md (both decisions; the 2026-12-21 section in full);
- brief.md (Goal, Long-term goal, Principles);
- report.md: the summary, the open list with its context notes through round EO, and Report 140;
- CCEO1, CCEO2 and CCEO3 in full;
- EO5 in full;
- EO1: count, R-N1, v10-1, v10-12 to v10-15, §2.4 and §A.9;
- EK2 §3 (J-a), for the equal-state comparison;
- training/data/README.md, training/data/loader.py, training/data/qc.py and research/data-prep/README.md §2, **for shapes and for what the data-prep measured about alignment only.** No data was opened.

**Sources for the field.** These are read through their research/ notes, as in EO5:
- watson-1997-contingency-two-indices.md;
- bahrick-watson-1985-proprioceptive-visual-contingency.md;
- gergely-watson-1996-social-biofeedback.md;
- beebe-2016-self-interactive-contingency.md;
- rochat-neisser-marian-1998-interpersonal-contingency.md;
- striano-2005-social-contingency-1-3-months.md;
- murray-trevarthen-1985-double-video.md;
- moulder-2018-synchrony-surrogates.md, for the surrogate types: its "data sliding" is a bounded shift within one recording, and its warning that participant shuffling is inflated by shared prompts bears on the other-session negatives;
- schreiber-2000-transfer-entropy.md;
- contingency-causal-synthesis.md, for the closed-loop confound and sequential exchangeability;
- vandenoord-2018-contrastive-predictive-coding.md.

Used from memory and marked where used: Ba et al. 2016; Katharopoulos et al. 2020; Graves et al. 2016 (the DNC's link matrix); RetNet's multi-decay heads; Levy & Goldberg 2014. EO5 confirmed the bibliographic details of the last of these.

**Private checks** are in /tmp/claude-0/EP4/. **None of them is evidence:**
- len.py is CCEH1's script, copied unchanged from /tmp/claude-0/EO5/;
- main.md and inn2.md hold the display lines;
- chk.py checks four things:
  - the shrunk lift used by L_pair is invariant when either person's type rates are rescaled;
  - window counts mixed with C₀ give an independent pair a lift of 1.257, where window-only counts give 1.000;
  - CCEO1's pseudo-count example reads 1.669 with a uniform pseudo-count and 1.000 with a proportional one;
  - the equal-state sizes and the parameter counts;
- price.py holds the arithmetic of §10.4.

---

## Count and length, first

- **Count: three equations in every setting.**
  - **Main setting:** (1) the contingency state, (2) its lift read, (3) the decoder. Each is one display line and one assignment.
  - **J-ct-inn** (`ctg.source = innovation`): line (1·inn) replaces (1); lines (2) and (3) are unchanged.
- **Counting convention:** CCEB1's, as kept by CCEN1, with CCEN1's R-N1 (EO1, "The counting rule"):
  - input- or state-dependent terms are displayed;
  - parameter-only terms and operator-row terms go in the where-list. These are C₀, the floor, Δt on absence steps, the pull's off form, the proportional pseudo-count vector, the trace constants' bounds, and the **dead time δ**. δ is a schedule fact measured once in phase 0 (§3), like v8's Δt;
  - the lag traces are F_α, a validity-gated linear recurrence: a primitive (CCEJ1). Their delay line of δ frames is a ring buffer: a primitive;
  - R counts once per setting (CCEM1 R2);
  - evaluations read by nothing are not lines (CCEM1 R3).
  - **Both R footings are given** (CCEO1 R-O2):
    - R symbolic: R written as R(y, v);
    - R written: + 79 tokens.
- **Length on CCEH1's script (a private count, not evidence):**

  | Setting | Line (1) | (2) | (3) | Total, R symbolic | Total, R written | Against EO5 (285 / 364) |
  |---|---|---|---|---|---|---|
  | **main** | 159 | 76 | 50 | **285** | **364** | **equal (0.0 %)** |
  | **J-ct-inn** | 246 | 76 | 50 | **372** | **451** | +30.5 % / +23.9 % |

- **Longer or shorter than the EO parent: the same length, 285 tokens, token for token.** Every repair in this file is one of:
  - an objective term's form;
  - a where-list parametrisation (proportional pseudo-counts; bounded trace constants; the dead time);
  - a storage layout (distinct entries);
  - a harness item (the fp32 cache, the keep lag, the family protocol);
  - a label.

  None changes a displayed term. On CCEO1's common reference for the new fields, EN5's 303 / 382, the main setting is −5.9 % / −4.7 %.
- **J-ct-inn is 372 tokens, not the ≈ 320 that CCEO3 estimated.** It displays three things the estimate left implicit:
  - the trace's new input, b = F_α([ι°; e•]);
  - the stop-gradient on the forecast;
  - the base-rate point inside p̂°.

  Each reads the state, so R-N1 displays it. A non-negative source is needed because C is read through logs (§6). Against the two other forms of an innovation-sourced contingency: CCEO2's J-ct-iv estimate is ≈ 315 (the same join, unwritten); CCEO1's J-ci is 356 / 435, and it uses EO6's learned innovation key and solve machinery instead of EO5's own closed form.

---

## The three equations

$$
\textbf{(1) contingency}\qquad C_{t,\ell}=C_{0,\ell}+a_{t,\ell}\,(C_{t-1,\ell}-C_{0,\ell})+m_t\begin{bmatrix}b_{t,\ell}\\ \chi_{t,\ell}\end{bmatrix}\begin{bmatrix}e_t\\ x_t\end{bmatrix}^{\top},\quad e^{p}_t=x^{p}_t\odot\sigma\big(W_e\big[\hat z^{p}_t;\ \hat z^{p}_t-\hat z^{p}_{t-1}\big]\big),\quad \hat z^{p}_t=R(y^{p}_t,v^{p}_t),\quad a_{t}=e^{-\Delta t_t\,\mathrm{softplus}(W_r h_{t-1})}
$$

$$
\textbf{(2) lift}\qquad h_t=\mathrm{MLP}_c\Big(\big[\,\log(C_{t,\ell}+\gamma_0);\ \Lambda_{t,\ell}^{\top}b_{t+1,\ell}\,\big]_{\ell}\Big),\qquad \Lambda_{t,\ell}=\textstyle\sum_{q}\omega_{\ell,q}\,\log\big(C^{q}_{t,\ell}+\gamma_0\big),\quad q\in\{N,B,E,T\}
$$

$$
\textbf{(3) read}\qquad \big(\mu^r_t(\tau),\,\sigma^{2\,r}_t(\tau)\big)=D_\theta\Big(\mathrm{VIB}\big(\Pi[\,h_t;\ c^{r}_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big)
$$

**J-ct-inn**, the setting `ctg.source = innovation`. Line (1·inn) replaces (1); lines (2) and (3) are unchanged:

$$
\textbf{(1·inn) contingency}\qquad C_{t,\ell}=C_{0,\ell}+a_{t,\ell}\,(C_{t-1,\ell}-C_{0,\ell})+m_t\begin{bmatrix}b_{t,\ell}\\ \chi_{t,\ell}\end{bmatrix}\begin{bmatrix}e_t\\ x_t\end{bmatrix}^{\top},\quad b_{t,\ell}=F_{\alpha_\ell}\big([\,\iota^{\circ};\ e^{\bullet}\,]_{t-\delta}\big),\quad \iota^{\circ}_t=e^{\circ}_t\odot\big(1-\mathrm{sg}(\hat p^{\circ}_t)\big),\quad \hat p^{\circ}_t=\min\Big(1,\ \exp\big(\Lambda^{s}_{t-1}\big|_{\omega_{\beta}}+\tfrac1L\textstyle\sum_{\ell}\Lambda^{\top}_{t-1,\ell}\big|_{\omega^{\star}}b_{t,\ell}\big)\Big)^{\circ},\quad e^{p}_t=x^{p}_t\odot\sigma\big(W_e\big[\hat z^{p}_t;\ \hat z^{p}_t-\hat z^{p}_{t-1}\big]\big),\quad \hat z^{p}_t=R(y^{p}_t,v^{p}_t),\quad a_{t}=e^{-\Delta t_t\,\mathrm{softplus}(W_r h_{t-1})}
$$

**Order at each step:**
1. line (1);
2. line (2);
3. line (3);
4. the delay line takes frame t's events and exposure, and the traces advance (b_{t+1}, χ_{t+1}) on the frame δ steps back;
5. under J-ct-inn, p̂°_{t+1} is formed from C_t and b_{t+1} (no gradient);
6. the running scales update (no gradient).

A gap is one absence step of line (1), with m_t = 0 and Δt_t = κ_u(Δ), the absence clock. The delay line and the traces are frozen on gap steps.

### Where-list (changes from EO5 marked ▲; everything else is EO5's where-list verbatim)

**Persons, readings, events.**
- p ∈ {∘ her, • him}.
- ẑ^p_t = R(y^p_t, v^p_t) ∈ ℝ³² is v10's one frozen body map, called with K4's mask and the validity bits on every call (`reading.shared`, `R.pre_hash`, `reading_grad = pair_only`).
- ▲ **The cache is fp32** (§5). A frame whose K4 mask pattern differs from the cached pattern is re-read live in fp32.
- Her frames are also read through R (`ct_own = reading`, seat symmetry, priced apart). `ct_own = raw` is the arm.
- **x^p_t ∈ [0, 1]^K is p's exposure**, as in EO5: the step-valid bit (D19's c• rule), times `self_write` on her seat or K4's η̄• on his. The word clause is at factor 1.
- **e^p_t ∈ [0, 1]^K:** soft events from one shared W_e ∈ ℝ^{K×65} (`alphabet = shared`); K = 8 in main and 16 as a Rule-A arm.
  - ▲ **Label (CCEO3):** "learned event types over the reading and its step". They are not "change types": e can respond to a level as well as to a movement. "Types are unnamed; a probe's reading of a type is never a category of the operation, a row, a log name or a word for Claude."
  - Events are never prediction targets.
- **▲ Traces, with a dead time.**
  - b_{t,ℓ} = α_ℓ^{Δt} b_{t−1,ℓ} + (1 − α_ℓ^{Δt}) e_{t−δ}, and χ_{t,ℓ} likewise with x_{t−δ}.
  - δ ≥ 2 frames is the dead time measured in phase 0 (§3). A source event therefore meets a target event no fewer than δ frames later: lag 0 never enters, and with δ ≥ 2 neither does lag 1.
  - The delay line is a ring of δ frames. It is frozen across gaps and zeroed at a life's birth.
  - **Trace constants are bounded:** τ_ℓ = 0.3 s + 14.7 s · σ(θ_ℓ), so τ ∈ (0.3 s, 15 s) (CCEO2's floor; the ceiling keeps L_pair's shortest shift at ≥ 4τ_max). They are initialised at 0.3 s, 1 s, 3 s and 10 s (θ at the matching logits), and α_ℓ = e^{−0.1 s/τ_ℓ}.
  - b_{t+1,ℓ} in line (2) is the trace after the step's advance, so it is known at t.

**The state.**
- C_{t,ℓ}'s four 2K × 2K blocks are as in EO5:

  | Block | Product | What it counts |
  |---|---|---|
  | N | Σ b eᵀ | joint |
  | B | Σ b xᵀ | source trace where the target could be seen |
  | E | Σ χ eᵀ | target event where the source could be seen |
  | T | Σ χ xᵀ | joint exposure |

  The rows are sources and the columns are targets, each with four person quadrants.
- ▲ **Stored as distinct entries** (CCEO1 EO5-m2): x and χ are per-person scalars broadcast over the K types, so per lag:

  | Block | Distinct entries |
  |---|---|
  | N | 2K × 2K = 256 |
  | B | 2K × 2 = 32 |
  | E | 2 × 2K = 32 |
  | T | 2 × 2 = 4 |
  | **per lag** | **324** |

  That is **1,296 numbers per stream in fp64**, against EO5's 4,096 stored. `blocks()` broadcasts the distinct entries into the displayed 4K × 4K view. The operation is unchanged.
- The write is exact under any validity mask (pairwise exposure; EO5's chk2: 1.002 against 0.608 with per-stream marginals).
- **m_t is the frame's write weight, decided before the moment's content (G1):** 0 on gap steps; otherwise ς_t (the singular-evening weight: 1 at "off", or a learned gain from h_{t−1}) × n_{t−1}.
  - ▲ **n_{t−1} is the keep flag of moment t − 0.1.** v10 computes it at step t (v10-1 c) and delivers it from its flag ring.
  - **Label:** "keep applies one frame late: the flag of moment t − 0.1 weights the write of moment t". The flagged moment's events reach that write through the traces, as sources; its own targets were written a frame earlier.
  - A one-frame write buffer would weight each moment by its own flag. It costs +10 tokens, because line (1)'s subscripts shift. It is not taken, and it is printed as the alternative under slot item 6′ (§11).
- **C₀ ∈ ℝ^{L×1,296}_{>0}** is the learned population counts (softplus) and the birth state of every life.

**Rates, pull and floor.** These are EO5's, unchanged:
- a_t is decided at t − 1 from h_{t−1} and clocked in Δt;
- the floor r_min clamps the rate below;
- the pull is in increment form, 1 − a = −expm1(−Δt·rate), in fp64;
- the four rate forms are {clocked, blind} × {context, static};
- **pull off:** C₀ → 0 in the pull term and the rate is r_min alone, so (pull off, floor > 0) fades the counts toward zero, which is lift 1, "holding nothing". Every (pull, floor) cell is definable; none is chosen.

**The read.**
- ▲ **γ₀ is a proportional pseudo-count vector** (CCEO1 EO5-m1): γ₀^{(N,B,E,T)} = γ̄ · (p̄_s p̄_t, p̄_s, p̄_t, 1).
  - p̄ are the population base rates read from C₀ (no gradient through this use).
  - γ̄ is a learned scalar (softplus), floored at 0.1 frame of mass.
  - It is parameter-only, so it sits in the where-list.
  - The lift of two independent streams at the population rates is then exactly 1 at every evidence level (chk.py: 1.669 with a uniform pseudo-count, 1.000 with this one).
- **ω_ℓ ∈ ℝ⁴ is a learned contrast per lag**, initialised at the lift (1, −1, −1, 1). Its named points:

  | Quantity | ω |
  |---|---|
  | log lift (the pointwise mutual information) | ω⋆ = (1, −1, −1, 1) |
  | Watson's sufficiency, log P(target \| source) | (1, −1, 0, 0) |
  | Watson's necessity, log P(source \| target) | (1, 0, −1, 0) |
  | the base rates | ω_β = (0, 0, 1, −1) and (0, 1, 0, −1) |

  ω is trained by L_pred only (§2).
- **Λ_{t,ℓ}ᵀ b_{t+1,ℓ}** is the content-addressed read: the current traces select rows of a table of contrasts.
- ▲ **MLP_c** reads the distinct entries: 1,296 + L·2K = 1,360 → 256 → 128, GELU, with masked LN at its input (equal to LN here, since no entry is masked). That is ≈ 0.38 M parameters, against EO5's 1.1 M.
- **h_t ∈ ℝ¹²⁸** is read by line (3) and by the next step's rate head.

**The decoder.** Line (3) is v10's decoder in its stand-alone form:
- Π, VIB and D_θ are in fp32; κ_t carries `p3.kappa_inverse` under strong; φ(τ) is the horizon embedding;
- c^r_t is built from her rows only;
- no raw stored row of his exists, so code° = code•, **for the state** (§5).

**J-ct-inn only (line (1·inn)).**
- ι°_t ∈ [0, 1]^K is **her unpredicted arrivals**: each of her events weighted by how unexpected it was. It replaces her rows of the source trace in every quadrant (her → him and her → her). His source rows stay his events.
- p̂°_t is a closed form of the state at t − 1:
  - Λ|_{ω⋆} is line (2)'s contrast at the fixed lift corner;
  - Λ^s|_{ω_β} is its target-base-rate point on the self rows (her exposure against her events);
  - 1/L averages the per-lag log-lifts (a geometric mean over lags);
  - min(1, ·) caps it as a probability.
- sg stops gradients through p̂°, so the source cannot be trained to explain itself away.
- The exposure χ° is unchanged.
- **Label:** "proxy: sequential ignorability. The her → him lift on unpredicted arrivals removes what the dyad's past predicts of her events, her following of him included. It is never causal." The arm `inn_sign = both` also writes her expected-but-absent events, (1 − e°) ⊙ p̂°, as K further source rows (§6).

---

## In words

Her state is a table, kept per lag, of how often each learned kind of event in either person has been followed by each kind in either person, held beside how often each could have been seen. From it she reads, for every pair of types:
- how much more likely the second is after the first than anyway (the lift);
- how often the first is followed by the second (Watson's sufficiency);
- how often the second was announced by the first (Watson's necessity);
- how much evidence there is.

Her current traces address the table, and the decoder forecasts both people from what it reads.

Two things are new in this final form:
- **What the training term rewards.** It can now only be won by the lift, which no base rate or marginal moves, between moments of the same recording.
- **What counts as "after".** It begins only past a dead time that the operator's phase 0 measures from the recordings themselves, so a recording artefact cannot pass for an answer.

The innovation setting asks the same question of her surprising events only. Nothing names a partner, a situation or a feeling.

---

## 1. What changed from EO5, in one list

| # | Change | Kind | Where |
|---|---|---|---|
| 1 | L_pair scored at the lift corner with stop-gradient to ω, on the window's own counts, as a shrunk lift invariant to both marginals; other-session negatives leave the trained term | objective | §2 |
| 2 | Shifts drawn within the recording, bounded on both sides | objective | §2 |
| 3 | Dead time δ, measured in phase 0 (offset and bleed), frozen with R's hash; trace constants in (0.3 s, 15 s); `pair_lag_min = 2`; four diagnostics read by nothing | where-list; harness | §3 |
| 4 | L_pair windows run line (1) at its (pull off, floor none) corner, with no MLP_c and no rate head: ≈ 20 k MAC per main frame, not 4.4 M | objective; price | §2, §10.4 |
| 5 | Readings cache in fp32; `keep.flag_fp32_source`; `cache.bit_equal` | harness | §5 |
| 6 | Proportional pseudo-counts; distinct-entry state and MLP_c input | where-list | where-list |
| 7 | "Off", the types, `complete` "for the state", predictive-not-causal and S5 labels; D19-e facts (a)–(c) | labels | §5, §13 |
| 8 | J-ct-inn written and counted (372 / 451) | a setting | §6 |
| 9 | Equal-state comparisons with J-a strong and EK2, plus J-a's corner identity as a test | baselines | §7 |
| 10 | `family = ctg` in v10.1: the `Family` protocol, the `score` hook, keep lag 6′, route prefix O5-, `needs_reading`, κ types | hosting | §11 |

---

## 2. The lift-corner score (L_pair, repaired)

**What EO5 had and why it failed (CCEO1 EO5-S1; CCEO2 Objection 1b, 1c).** The scorer read Λ at the learned ω, which can move to the base-rate points. Three of the seven negatives came from other sessions, whose marginals differ, and the four shifts could exceed the recording. So the term could be won by recognising the partner, the recording or the session phase rather than co-occurrence.

**The repaired term.** In each 600-frame chunk, each stream contributes one window of W = 300 frames (30 s), starting at a valid frame w₀ with no gap inside:

L_pair = −log [ exp s(Λ^pair(her, him₀)) / Σ_{m=0}^{M} exp s(Λ^pair(her, him_m)) ]

1. **Window-own counts.** Each candidate's counts come from line (1) run on the window alone:
   - from zero counts;
   - at a ≡ 1, the (pull off, floor none) cell, which is a configuration of line (1), not a new operation;
   - with m ≡ 1;
   - with the same alphabet, dead time and traces.

   **C₀ is not mixed in.** Mixing a prior table into the window makes an independent pair's lift depend on how its rates differ from the prior's (chk.py: 1.257 where the window alone gives 1.000).
2. **The fixed lift corner, shrunk toward 1:**

   Λ^pair_{ij,ℓ} = log( (N_{ij}T_{ij} / (B̃_{ij}Ẽ_{ij}) + g) / (1 + g) ), with B̃ = max(B, 1 frame), Ẽ likewise, and g = 0.1 fixed (engineering).
   - **It is invariant to rescaling either person's type rates**: source ×c multiplies N and B by c; target ×c multiplies N and E (chk.py).
   - An independent pair reads 0 at any marginal.
   - **The base-rate points have weight zero by construction.** ω is not read by L_pair, and no gradient flows from L_pair to ω, C₀ or γ̄.
3. **What is scored:** only the two cross quadrants (her → him, him → her), at lags ℓ ≥ 2 (`pair_lag_min = 2`, fixed engineering; τ₂ starts at 1 s).
   - s = MLP_s: 2K²(L − 1) = 384 → 64 → 1, ≈ 25 k parameters, training only.
4. **The negatives (shifts bounded by the recording; CCEO2 1c):**
   - him_m for m ≥ 1 is **the same person in the same interaction**, his window starting at w₀ + s_m;
   - s_m is drawn uniformly from the admissible set S(w₀) = [−w₀, −s_min] ∪ [s_min, n_int − W − w₀] (in frames), with s_min = 60 s = 4τ_max;
   - M = 7 shifts, drawn without replacement and at least 10 s apart;
   - there is no circular shift and no seam;
   - w₀ is drawn so that S(w₀) is non-empty whenever n_int ≥ W + s_min = 90 s;
   - **if the interaction is shorter**, the shifts come from the same pair's other interactions in the same session, flagged `pair.neg_cross_interaction` and counted;
   - if there is none, the stream contributes no L_pair term in that chunk;
   - **the composition of the negatives is logged per chunk** (in-interaction share, cross-interaction share, skipped share).
5. **Other-session partners are out of the trained term.** They enter only the diagnostic L_pair^other, computed on validation and read by nothing. Moulder et al. 2018 warn that participant shuffling is inflated when dyads share prompts, which Seamless's do.
6. **The gradient** reaches W_e, θ (the trace constants) and MLP_s only.
7. λ_pair = 0.1 is engineering; its arm λ_pair = 0 is a Rule-A cell judged on held-out L_pred.

**What can still separate aligned from shifted windows, and how it is measured (labelled, not hidden):**
- **Co-variation of the two people's rates on timescales between the longest trace (≤ 15 s) and the shortest shift (60 s).** The aligned window shares it and a shifted one does not. It is co-variation, not moment-level contingency. The lift corner removes rate *levels*, not rate co-variation inside the window.
  - **Arm `pair_ref = longest`** (engineering; judged on held-out L_pred like every arm): the scorer reads Λ^pair_ℓ − Λ^pair_L for 2 ≤ ℓ < L. Slow co-variation inflates every lag alike and cancels in this contrast, leaving lag-specific timing. That is Watson's explicit time base. The arm gives up contingency that is flat across lags.
  - **`pair.drift_probe`** (read by nothing): accuracy with shifts in [60, 120] s against [120 s, max]. A rise with shift length prints "aligned windows share slow co-variation" beside every cross-quadrant result.
- **`pair.marginal_probe`** (read by nothing): the same InfoNCE scored by a probe that sees only the window's B, E and T. Its accuracy above chance is printed. It measures how much the candidates' marginals alone could tell; the trained scorer never sees them.

**Why the term still asks for contingency.** Every candidate shares her window. The candidates differ only in which stretch of the same man's recording sits beside it, and the score sees only lifts that his rate level cannot move. What separates them is which of his events fall δ frames to 15 s after which of hers, and the reverse. That is co-occurrence at the moment level, beyond the residual co-variation labelled above.

---

## 3. The shortest lag: a dead time measured in phase 0, never chosen by loss

**The hazard (CCEO2 1a; EO5 §13).** The data-prep could not measure the A/B clock offset or residual speaker bleed. qc.py dropped both whole-envelope measures (r < 0.4 with lags at the window edges). Two artefacts would therefore look like contingency at a one-frame lag:
- a co-movement that is simultaneous in true time but displaced by an offset;
- the partner's voice leaking into a channel.

Binning at 100 ms also splits a simultaneous pair across adjacent frames.

**The guard: a dead time δ.** Every source trace reads the event δ frames back (where-list), so no source–target pair closer than δ frames is ever counted.

**δ is fixed in phase 0a, before any `ctg` parameter is trained, by the pre-registered rule below.** It is stored with R's hash and printed. **It is never an arm, never chosen by loss or Rule A, and never changed after freeze 1.**

**The two measurements (`ctg.dead_time`, on the dev split; both use no learned parameter of this operation):**
- **M1, bleed and offset from voice.**
  - It uses the loader's native 100-Hz voice arrays (energy) with its speech labels (released VAD ∪ timed words).
  - It selects spans of at least 1 s where one person speaks and the other is silent by the other's own VAD and words, with both faces present.
  - In those spans it cross-correlates the speaker's energy envelope with the silent person's at lags of ±300 ms in 10-ms steps.
  - It returns the bleed share b̂ (peak r), the offset ô_v (peak lag) and an interaction-bootstrap spread ŝ_v.
  - **Why it can work where qc's whole-envelope measure did not:** restricting to one-speaker spans removes the second speaker and the listener's jaw, which swamped the whole-envelope correlation.
  - If the peak's bootstrap interval includes r = 0 or the peak sits at the window edge, M1 returns "unmeasured" (bleed below detection).
- **M2, offset from co-movement in readings.**
  - It uses a fixed, untrained event definition: per person and reading coordinate, |Δẑ| above its 90th percentile.
  - It computes the cross-person lift profile at signed lags −5 … +5 frames, then the centre of its peak by a parabolic fit over −2 … +2 frames, ô_r, with a bootstrap spread ŝ_r.
  - Genuine asymmetric answers can shift this centre. That can only lengthen δ, so the measurement errs toward the guard.
- **Per vendor** (V00–V03 differ in recording set-up), with δ the maximum over vendors.

**The rule (pre-registered):**

δ = 2 + ⌈(max(|ô_v|, |ô_r|) + 2·max(ŝ_v, ŝ_r)) / 0.1 s⌉ frames

- With no offset this gives δ = 2, which excludes the bin-split frame.
- If M1 and M2 are both unmeasured, the fallback is **δ = 3**, labelled "offset unmeasured".
- The bleed share b̂ is printed beside every voice-type result.

**Diagnostics that check the guard (read by nothing; each prints a label if it fires; CCEO2 1a):**
1. **Near-aligned negatives:** his stream shifted by ±1 and ±2 frames.
   - With δ ≥ 2 the scorer should not tell these from aligned any better than chance allows.
   - If it rejects them as easily as 60-s shifts, it prints "short-lag alignment may reflect clock offset or bleed".
2. **Face-only and voice-only L_pair:** his voice groups (respectively his face groups) masked before R on validation. The difference is printed beside the bleed share.
3. **L_pair^other** (§2).
4. **The lag profile of the learned cross-quadrant lift.** A peak at the shortest admissible lag that is shared by every type pair is printed as suspect.

**What the guard costs.**
- Self-contingency at lags under δ frames is also not counted (the delay is uniform; one source vector).
- It is mostly a person's own persistence. The decoder still sees her rows through c^r_t, and the self quadrants keep every lag from δ on.
- A quadrant-specific delay would need two source vectors in line (1); it is not offered.

---

## 4. Training data and objective

- **Data:** the Seamless Interaction train split: both people's 65 cleaned features and validity per 100-ms window (training/data/README.md; loader.py through v10's iterator; shapes only).
  - Lives are chained by v10's iterator. Gaps follow **the synthetic gap law (labelled):** "shape in Δt set by construction; only the carry is scored". There is one gap-blind definition per family.
  - **Each seat is "her" in turn** (labelled: on Seamless, her events are a recorded person's, not the engine's).
  - Phase 0a's `ctg.dead_time` also reads the loader's native voice arrays and speech labels on the dev split.
- **Objective:** L = L_pred + λ_pair·L_pair + β·L_VIB.
  - **L_pred** is v10's masked Gaussian NLL of both people's observed features at the 2–30 s horizons on line (3). Her targets read code° and his read code• (equal here).
  - **L_pair** is the lift-corner InfoNCE of §2.
  - **L_VIB** is v10's.
- **Gradients:**
  - W_e, θ, W_r, C₀, γ̄, ω, MLP_c, MLP_s, Π, VIB and D_θ learn;
  - **R never learns** (`ctg.R_isolated`);
  - events are never targets.
  - ▲ **Alive condition, defined for soft events** (CCEO2): each type's usage, the mean of e^p_j over valid frames, lies within [0.5 %, 60 %] at the gate, checked before Rule A. A dead type is re-seeded. This is engineering.
  - ▲ **Gradient through the logs:** ∂ log(C + γ₀)/∂C ≤ 1/γ₀. Global clipping applies, and the share of clipped steps in the first chunk of each life is logged.
- **Why this objective gives her state what the Principles ask:**
  - L_pred makes the state keep whatever in the lived past predicts each person's next half-minute: persistence across turns and, through the slow lags and the pull, across days (the Goal).
  - L_pair makes the dyadic part of that state be **contingency**: what in him answers her and in her answers him, beyond what each does anyway. After this round's repairs, the only lever it leaves is the lift, so neither base rates nor a recording's identity can satisfy it. This is the coupling of two agents' models the brief lists as an open problem.
  - It is also the agent's own estimate of the quantity S5 will measure on the human (his face following hers). It is held as state and never rewarded.
  - Both seats are read in her body's coordinates (Principle 3). No label enters (Principle 1). Nothing is named, and every region of the state is learned (Principle 2).
- **No term rewards, scores or selects his expressions.** L_pair rewards *detecting* alignment between two recorded streams. It is indifferent to whether he is contingent on her, and it scores no act of hers. Watson's "contingency maximising" stays out (Principle 6).
- **Batching:** chunks of 600 frames at B = 64; state carried and detached between chunks; one L_pair window per stream per chunk through v10.1's chunk-level `score` hook. Every state resets at a life's birth, and only there.

---

## 5. Principle 3, D19 and the readings cache

- **His raw values never reach this state.** His part enters only as R at his recorded frames (t − δ … t), through events and exposure. That holds in both settings: p̂° in J-ct-inn reads C and the traces, both built from readings.
- **The keep statistic is v10's (EN2's `hers_reading`; D19 by persistence).**
  - This operation builds no keep statistic of its own (slot item 6).
  - It reads n only through v10's flag ring, one frame late (§11, item 6′).
  - It supplies the harness tracker her 0.1-s forecast from code° (D_θ at φ(0.1 s)), as v10's `trk.update` requires.
- ▲ **The cache in fp32 (CCEO2 Objection 3).** D19's part for him is a 0.1-s *difference* of readings. fp16's ≈ 5·10⁻⁴ relative precision would put ≈ 5 % rounding error on a 1 % step, so the flag would not be EN2's fp32 statistic.
  - **R's readings of every train and dev frame are cached in fp32**: ≈ 36 GB on disk, the same GPU time as fp16.
  - Frames whose K4 mask pattern differs from the cached (unmasked) pattern are re-read live in fp32.
  - **`cache.bit_equal`** (phase 0b): on 10⁴ sampled frames, the cached reading equals R(f, v · k4mask) recomputed in fp32 with TF32 off, bit for bit.
  - **`keep.flag_fp32_source`**: the flag reads fp32 readings only.
- **The defining test** is `p3.her_state` with the pinned door, as instances `p3.ctg_state` and `p3.ctg_inn_state`.
  - It serves R's outputs at his recorded frames from the cache and perturbs his raw body channels by random δ over a 64-frame window, with a forced flagged moment and a forced gap step.
  - Then C, the delay line, the traces, h, the rates, p̂°, code°, code•, the keep flag and both persons' (μ, σ²) must be bit-identical.
  - The power check unpins and must see h move.
- ▲ **"`strong` = `complete`" holds for the state only (CCEO3 ruling 4).**
  - **Label:** "`complete` = `strong` for the state; `complete`'s target space (his targets as readings, decoded through R†) is not represented stand-alone; hosted, the host's Δ(complete ‖ strong) applies and is never printed as zero."
  - `strong` stays live and `complete` is booked beside it, labelled broader.
- **The D19-e entry `contingency_R`** (validation only, read by nothing; `guard.d19e_unread`):

  m^ctg_t = −Σ_{j∈•} [e_{t+1,j} log p̂_{t,j} + (1 − e_{t+1,j}) log(1 − p̂_{t,j})], where p̂• is formed as p̂° in line (1·inn) but on his target columns.

  - It passes the pinned door (`p3.ctg_d19e`) and has its own pre-registered running scale (half-life 10 lived minutes).
  - ▲ **What it would change if it were ever adopted live,** printed in the D19-e row so that the fidelity rule weighs it (CCEO3 §2.5):
    - **(a)** it counts his non-arrival: an expected event of his that does not come raises it, giving `common` an omission sense that persistence lacks;
    - **(b)** it is conditioned on her own traces, so his surprise would depend on what she just did;
    - **(c)** it lives on learned event types, not reading steps, so its flags compare with persistence's only through flag agreement (Jaccard).
  - Nothing is adopted. Any live change is decided by the fidelity rule before any gate and filed by the Principle-3 owner, never by loss or Rule A.
- **Seat symmetry, labelled:** `ct_own = reading` is not asked by Principle 3 and is not broader. Its cost against `raw` is printed apart from any Principle-3 price.

---

## 6. J-ct-inn, written and counted

**What it asks.** The same table, but her rows count only her *unpredicted* arrivals. In closed loop, her following of him plus his persistence inflate the her → him lift with no path from her to him (contingency-causal-synthesis §1). J-ct-inn removes from her source what the dyad's own past, as this state reads it, predicts of her events. Her following of him is part of that.

**Why the source is ι° = e° ⊙ (1 − sg(p̂°)) and not e° − p̂°.**
- C is read through logs, so every source count must be non-negative.
- e° − p̂° is signed, so the N and B rows on her side could go negative and the log would be undefined. This is a defect of the estimates in CCEO3 and CCEO2, repaired here.
- e − p̂ = e(1 − p̂) − (1 − e)p̂. The first term is the unpredicted arrival; the second is her expected-but-absent event.
- Main keeps the first. The arm `inn_sign = both` adds the second as K further source rows: 2K + K = 24 source rows per lag, and 452 distinct entries per lag.
- For independent streams the lift stays 1, because ι° is a function of her stream and the dyad's past.

**Why the forecast is a closed form, not a head.**
- p̂° uses line (2)'s own contrast at two fixed points:
  - the base rate ω_β on her self rows;
  - the lift ω⋆ addressed by the current traces, averaged over lags.
- It needs no new parameter and no target, and events stay non-targets.
- sg keeps L_pair and L_pred from shaping p̂° so that her source vanishes.
- It is computed from C_{t−1} and b_t, before frame t's content (G1).

**Count.** Line (1·inn) is 246 tokens. The setting is **372 tokens (R symbolic) / 451 (R written)**, three equations.

**Placement and labels.**
- **"Proxy: sequential ignorability"**, never "causal".
  - On Seamless her seat is another person, so the proxy assumes her unpredicted part is as-if random given the past.
  - Only a live random draw of hers would make it an instrument. That is EO6's line and the join J-ct-a (≈ 560, CCEO3), which this file does not write. It would carry EO6's whole guard set.
- **New route O5-5:** the her-source innovation weight 1 − p̂°. It is a forecast of her own events, not of him, and it encodes no act path. It is guarded and labelled like C1–C4.
- **`omission.stings`:** under `inn_sign = both`, *her* expected-but-absent events become sources. That is her own non-arrival, outside the switch (the record's `self_nonarrival` precedent). Labelled; decided nowhere.

**Against the other innovation forms:**
- **J-ci** (CCEO1; EO6's learned innovation key; 356 / 435): it needs EO6's key machinery and predictor. J-ct-inn needs none and is cheaper (no solve, no key head). It removes less: only what the contingency table itself predicts, not a learned forecast from raw-reading history.
- **J-ct-iv** (CCEO2, ≈ 315 estimated) is the same join; written here, it is 372.

**Booked:** one gate cell in the lean set and one full run in the full set (§10.4).

**Ablation prediction (written before anything is built):**
- the her → him cross-quadrant lift under J-ct-inn is lower than under main in dyads where her following of him is strong (high him → her lift at short lags);
- the difference shrinks where he rarely leads.

---

## 7. Equal-state comparison with J-a strong and EK2

**What "equal state" means here.**
- The same number of carried numbers per stream, within ±5 %.
- The same R, decoder (Π, VIB, D_θ), targets (v10's 2–30 s features), validity rule, chunking, iterator and harness.
- The same alphabet wherever the comparator has one.
- The match is reached by the knob each operation has. **EO5's knob is the number of lags L** (K and the alphabet held fixed). The comparators' knobs are their regressor width, target rows, groups and horizon bins.

**The size arithmetic** (chk.py; a private check):

| Operation | Configuration | Carried numbers per stream |
|---|---|---|
| this file, main | K = 8, L = 4 | 1,296 |
| J-a strong as filed (EK2 §3, `mark_input = reading`) | Γ 7 × 146 × 65, Σ 7 × 12 × 65² packed | 246,610 |
| EK2 `regressor = inverse` as filed | Γ 7 × 130 × 129, Σ 7 × 10 × 129² packed | 704,340 |
| **J-a-eq** | J-a's lines with **this operation's frozen W_e** as marks (soft, over R; x = [1; F_α(e)] at its four constants, n = 65); targets its own 16 event rows at one horizon bin; `cov_per = person` (2 groups) | **5,330** |
| **ctg L = 16** (equal to J-a-eq) | K = 8, 16 lags log-spaced in (0.3 s, 15 s) | **5,184 (−2.7 %)** |
| **EK2-eq** | EK2's lines with x = [1; F_α(ẑ°); F_α(ẑ•)] at one constant (n = 65); targets both persons' readings (64 rows) at one bin; `cov_per = person` | **8,450** |
| **ctg L = 26** (equal to EK2-eq) | K = 8, 26 lags | **8,424 (−0.3 %)** |

**Why the comparators are shrunk rather than this operation grown.** The filed J-a and EK2 hold their size in target rows × horizon bins. This operation has neither knob: 246,610 numbers would need about 760 lags. So each comparator is taken at its smallest faithful corner (its own lines, groups and solve; fewer rows and bins), and the filed forms are borrowed as as-filed references wherever they are in the set:
- EN2's Principle-3 gate cell holds J-a strong (1.6 with the coupling `complete` cell);
- g3 holds EK2's lean coupling (3.9).

**Each pair isolates one thing:**
- **J-a-eq against ctg L = 16 (same alphabet, same budget).**
  - J-a spends its budget on the partialled slope: Σ b bᵀ, net of his own past, Granger/APIM.
  - This operation spends it on twelve more lags, the base rates in both directions and the necessity index.
  - It also isolates moment pull against mean pull, and pairwise exposure against AND-rule groups.
- **EK2-eq against ctg L = 26:** a Kalman coupling on continuous readings against contingency on learned events, at equal budget.
- **The alphabet's own share** is the existing corner `alphabet = H*` (EK3's timing head on readings, J-a's own alphabet).

**The corner identity as a test:** `nest.ja_corner` (phase 0b, synthetic tensors). At a ≡ 1, full validity, one writer, the same alphabet and lags, and δ applied to both, C's blocks equal a linear projection of J-a-eq's {Σ x xᵀ, Σ y xᵀ} with Σ b bᵀ dropped. So **this state is a strict sub-statistic of J-a's at J-a's corner** (CCEO1), and of no comparator anywhere else.

**Predictions (written before anything is built):**
1. **J-a-eq is better on his-target NLL at 0.5–5 s in dyads with high self-persistence.** There partialling removes what the bivariate lift cannot.
2. **ctg L = 16 is better where his change base rate is high.** There an answer of his and a change he would have made anyway differ only in necessity (EO5's prediction 2), and on streams with validity masks (pairwise exposure).
3. **EK2-eq against ctg L = 26:** EK2-eq is better at the 10–30 s horizons on amplitude; ctg is better at 2–5 s after his matched events.
4. **If J-a-eq wins everywhere at equal state**, the contingency read adds nothing over a coupling of the same size. That is the decisive negative, and it is printed as such.

**Booked:** four gate cells (§10.4). Parameters differ (ctg L = 26's MLP_c has ≈ 2.3 M against J-a-eq's read); both counts are printed beside each result.

---

## 8. Comparison with existing operations

- **Attention.** softmax(QKᵀ/√d)V normalises over keys only: it returns E[value | query], with no base rate of the value side and no state carried across a gap.
  - Line (2)'s Λᵀb addresses rows by the current traces, as attention does, but the rows hold contrasts of co-occurrence. At the lift corner each entry is normalised by both marginals and the total.
  - Attention cannot say "this answer of his follows my act no more often than it occurs anyway"; the lift can.
- **Linear attention and fast weights** (Katharopoulos et al. 2020; Ba et al. 2016; RetNet; DeltaNet and GDN; from memory).
  - C is an exponentially decayed outer-product memory with key = lagged trace and value = current event, plus its normalisers. **It is linear attention with Katharopoulos's denominator at four decay rates (RetNet-like heads), read through logs** (CCEO1).
  - Linear attention's read Σφ(k)vᵀq / Σφ(k)ᵀq is Watson's sufficiency, the ω-point (1, −1, 0, 0).
  - The necessity and lift points need the value-side marginal and the total, which linear attention does not keep. No delta-rule fast weight keeps them either: its write subtracts the forecast, so co-occurrence counts are not recoverable.
  - **J-ct-inn** writes the *source* side against a forecast (ι° = e°(1 − p̂°)) while keeping the counts. It is a delta-rule-like correction on keys, not on values, so the marginals survive.
  - With Levy & Goldberg's result (skip-gram with negative sampling factorises a shifted PMI matrix), L_pair at the lift corner is negative sampling aimed at exactly the PMI table that Λ|_{ω⋆} holds.
- **SSMs (S4, Mamba).** The traces are a diagonal SSM with a dead-time input. The state above them is second order (outer products) and input-selected. Mamba's selective state is first order in its input, and S4 is time-invariant. Neither holds a joint of two streams against their marginals.
- **Gated cells (LSTM, GRU).** A GRU could approximate the counts, but with no exact pairwise exposure under masks, no exact long-gap step and no identifiable necessity index. The GRU is the first baseline.
- **Memory networks (NTM, DNC; from memory).** The DNC's temporal link matrix is a precedence count over its own writes. C is a precedence count over learned event types of two people, at several lags, with exposure-matched marginals. The DNC has no marginals and no second person.
- **Kalman fast weights and the coupling line (EK2, J-a).** At J-a's corner C is a strict sub-statistic of J-a's sufficient statistics (§7). Elsewhere they differ in pull, exposure, read and alphabet. §7 books the equal-state contest.
- **Hawkes processes.** N's row is a discrete exponential-kernel excitation sum at target times, and the lift is excitation relative to the baseline. J-a's static corner is the discrete Hawkes process (EK2 identity 11). This operation learns the alphabet and the kernels and has no point-process likelihood.
- **Granger causality and transfer entropy** (Schreiber 2000). The joint-weighted average of the log-lift is a lagged mutual information. Transfer entropy conditions on the target's own past; this operation does not (the partialling J-a-eq keeps). J-ct-inn conditions the *source* on the dyad's past instead: an innovation-sourced MI, still bivariate in the target.

---

## 9. Parameters, state, inputs, outputs, cost

| Object | Shape | Count |
|---|---|---|
| W_e (shared alphabet) | 8 × 65 | 520 (`ct_own = raw` adds W_e° 8 × 66) |
| θ (trace constants, bounded) | 4 | 4 |
| W_r | 4 × 128 (+ 4) | 516 |
| C₀ (distinct) | 4 × 324 | 1,296 |
| γ̄; ω | 1; 4 × 4 | 17 |
| MLP_c | 1,360 → 256 → 128 | ≈ 381 k |
| MLP_s (L_pair; training only) | 384 → 64 → 1 | ≈ 25 k |
| Π, VIB, D_θ, heads | v10's | ≈ 0.7 M |
| R | frozen, v10's | not counted |
| **Total learned** | | **≈ 1.11 M** (EO5: 1.85 M) |

- **State per stream:**
  - C: 1,296 fp64;
  - the delay line: δ × 2 × (2K + 2) fp32;
  - traces b, χ: 4 × 2 × 18 fp32;
  - h_{t−1}: 128;
  - ẑ_{t−1}: 2 × 32;
  - p̂° (J-ct-inn): K.

  About 12 KB in all (EO5: 34 KB).
- **Inputs:**
  - both persons' 65 cleaned features and validity per 100-ms window;
  - `face_present`, the gap flag, Δt, the operator rows u ∈ ℝ⁴⁰;
  - the cached fp32 readings;
  - n from v10's flag ring.
- **Outputs:**
  - (μ, σ²) of both persons' features at the 2–30 s horizons;
  - her 0.1-s forecast, for v10's tracker;
  - h_t.
- **Cost per frame, both seats, forward:**

  | Part | Multiply-adds |
  |---|---|
  | R | ≤ 0.3 M, ≈ 0 in training (cached) |
  | events | 1 k |
  | write | 1.3 k fp64 |
  | logs | 1.3 k |
  | Λ and the bilinear read | 4 k |
  | MLP_c | 0.38 M |
  | D_θ | 1–2 M |
  | **total** | **≈ 1.8–2.8 M** |

  The live 10-Hz budget on the Mac is met with a large margin.
- **L_pair:**
  - per candidate frame ≈ 5 k (W_e on his readings, the trace scan, and the window counts as one matmul per lag over the window);
  - 8 candidates × 300 frames per 600-frame chunk is ≈ 20 k per main frame forward, ≈ 60 k with backward;
  - that is about 2 % of a step. EO5's design ran MLP_c and the rate head inside every window: ≈ 4.4 M per main frame (CCEO2).
- **Memory in training** (B = 64, 600-frame chunks; my arithmetic, which `mem.reserved` replaces):

  | Item | Size |
  |---|---|
  | MLP_c activations (bf16) | ≈ 0.13 GB |
  | per-frame logs saved for backward | ≈ 0.2 GB (C checkpointed every 50 frames, fp64, ≈ 8 MB) |
  | L_pair windows | ≈ 0.1 GB |
  | D_θ | as v10's |

  - **Peak ≈ 5–8 GiB allocated, ≥ 13 GiB headroom on the 24-GiB card with a display.**
  - The widest equal-state cell (L = 26) adds ≈ 1.3 GB of logs and ≈ 0.6 GB of MLP_c input: ≈ 7–10 GiB.
  - The 1.8 GiB rule holds without a named condition.

---

## 10. Implementable directly

### 10.1 Forward pass (`Family.step`; 27 lines from `def` to `return`, both included)

```python
# B streams; seats 0 her, 1 him; K=8, L=4, D=4K=32 (C stored as 1,296 distinct fp64 per stream); rd: cached fp32 readings [B,2,32]
def ctg_step(inp, st, W, cfg):                                            # pure: (inputs, state) -> (reads, aux, state); TF32 off
    st = tree_where(inp.reset, W.init_state(), st)                        # life's birth only: C<-C0, ring 0, traces 0, h0, zprev, phat 0
    C, ring, b, chi, h, zp, ph = st                                       # C [B,L,1296] fp64; ring [B,delta,2(2K+2)]; b,chi [B,L,2K],[B,L,2]
    f, v = inputs.clean(inp.raw, inp.face_present, W.pop)                 # where before any cast
    z = inp.rd if cfg.cached else reading.R(f, v * W.k4mask(inp.u), fp32=True)   # fp32 cache (cache.bit_equal); K4-masked frames re-read live
    sv = W.step_valid(v, inp.v_prev, inp.gap, inp.first)                  # [B,2]: same pattern, no gap, not a life's first frame (D19 rule)
    x = (sv * W.expo_factor(inp.u, v)).repeat_interleave(K, -1)           # [B,2K]: self_write her, k4 eta him, words at factor 1
    e = x * sigmoid(cat([z, z - zp, ones], -1) @ W.We.T).flatten(-2)      # [B,2K] event types of the reading and its step; one alphabet
    src_e = cat([e[:, :K] * (1 - ph), e[:, K:]], -1) if cfg.source == 'innovation' else e   # J-ct-inn: iota (her rows); ph carries no grad
    dt = cfg.step_time(inp.dt, inp.gap, inp.u, W.dt_blind)                # kappa_u(Delta) on absence steps
    rate = maximum(softplus(h @ W.Wr.T), W.rmin(inp.u)) if cfg.pull_on(inp.u) else W.rmin(inp.u).expand(-1, L)
    om = -expm1(-dt[:, None] * rate).double()                             # 1 - a, increment form, fp64
    C0 = W.C0() if cfg.pull_on(inp.u) else 0.0
    m = (~inp.gap) * W.sing(h, inp.u) * inp.flag_ring[:, -1]               # n of moment t-0.1 (v10-1 c): keep applies one frame late (6')
    C = C - om[..., None] * (C - C0) + (m[:, None, None] * W.outer_distinct(b, chi, e, x)).double()   # line (1) on distinct entries
    lC = log(C + W.g0_prop()).float()                                      # proportional pseudo-counts (where-list)
    Lam = einsum('lq,blqij->blij', W.omega, stack(W.blocks(lC), 2))       # learned contrast per lag, 2K x 2K views
    ring, old = W.ring_push(ring, src_e, x, inp.gap)                       # dead time delta (phase 0a, frozen with R's hash); frozen on gaps
    b1 = where(inp.gap[:, None, None], b, W.al * b + (1 - W.al) * old.e[:, None])   # traces after the advance; tau in (0.3 s, 15 s)
    chi1 = where(inp.gap[:, None, None], chi, W.al * chi + (1 - W.al) * old.x[:, None])
    xi = einsum('blij,bli->blj', Lam, b1)                                 # content-addressed read [B,L,2K]
    with autocast(bf16): h = W.mlpc(mLN(cat([lC.flatten(1), xi.flatten(1)], -1), None))   # [B,128], distinct entries in
    ph = W.phat_her(lC, b1).detach() if cfg.source == 'innovation' else ph  # min(1, exp(Lam|w_beta self + mean_l Lam|w* b1)), her types
    cd = W.p3.mask_him(W.Pi(cat([h, W.ctx_her_rows(f, v, inp)], -1)), cfg)   # code° = code• here (for the state)
    mu, var = W.Dtheta(W.vib(cd[0]), W.kappa(inp, cfg), inp.tau_emb)     # fp32 decoder; includes her 0.1-s forecast for v10's tracker
    aux = (z, W.mu01_her(mu))                                              # to the harness: fp32 readings (D19) and her 0.1-s forecast
    return (cd[0], mu, var), aux, (C, ring, b1, chi1, h, where(sv[..., None] > 0, z, zp), ph)
```

That is 27 lines from `def` to `return`, both included (the shape comment is not counted).
- The keep flag itself is v10's `keep_flag`, run by the harness on `aux`. The slot builds no keep statistic.
- Under J-ct-inn the trace input is ι° for her rows, which line 9 makes. `phat_her` reads C_t and b_{t+1}, so ph at step t + 1 is p̂°_{t+1}, as line (1·inn) states.

### 10.2 The chunk-level `score` hook (`Family.score`; training only)

```python
def ctg_score(chunk, W, cfg):                                             # v10.1 C-2; reads no frame beyond the chunk; scores no act
    w0, n = W.pair_start(chunk), chunk.n_int                              # 300-frame window, no gap inside; n_int: interaction length (frames)
    shifts, src = W.draw_shifts(w0, n, M=7, smin=600, Wn=300, sep=100)   # uniform on [-w0,-smin] U [smin, n-Wn-w0]; else same pair's other interaction
    her = W.events_window(chunk.rd_her[w0:w0 + 300])                      # her events once, shared by every candidate
    S = []
    for s in [0] + shifts:
        him = W.events_window(chunk.rd_him_at(w0 + s, src))               # same alphabet, same dead time, same traces
        N, Bk, E, T = W.window_counts(her, him)                           # line (1) at a = 1, m = 1, from zero; no C0; window matmul per lag
        lam = log((N * T / (clamp(Bk, 1) * clamp(E, 1)) + 0.1) / 1.1)     # shrunk lift at the fixed corner; omega, C0, gamma not read
        S.append(W.mlps(lam[:, cross, 1:].flatten(1)))                   # cross quadrants, lags >= 2 (pair_lag_min = 2)
    W.log.pair_composition(src, shifts)
    return cfg.lam_pair * cross_entropy(stack(S, -1), zeros_long())       # aligned partner is index 0
```

### 10.3 Training, arms, baselines, ablation predictions

**Run order:**
1. **Phase 0a:**
   - R's pre-fit and `R.pre_hash` (v10);
   - **`ctg.dead_time`** (M1, M2, per vendor; δ frozen with R's hash);
   - the fp32 readings cache.
2. **Phase 0b (the `ctg` group):**
   - `p3.ctg_state` and `p3.ctg_inn_state` (covering grid, then the full grid before freeze 2);
   - `p3.ctg_d19e`, `cache.bit_equal`, `keep.flag_fp32_source`;
   - `ctg.pairwise_exposure` (independent masked streams give lift 1 within 1 %);
   - **`ctg.pair_invariance`** (rescaling either person's type rates in a window leaves Λ^pair unchanged to 10⁻⁶);
   - **`ctg.dead_time_applied`** (no N entry is written from a source–target pair closer than δ frames);
   - `ctg.order_free`, `ctg.R_isolated`, `ctg.saved_bytes`;
   - `ctg.gap_step` (C after a gap of Δ equals C₀ + e^{−Δ·rate}(C − C₀) in fp64 to 10⁻¹²);
   - `ctg.watson_corners` (EO5's chk.py schedules);
   - **`nest.ja_corner`**;
   - `sing.bite_flagged` (event saturation on flagged moments, Wilson);
   - `mem.pair_conditions`, `data.nan_free`;
   - the conformance suite `slot.conform.*` for `family = ctg` (§11).
3. **Gate** (20 % of a full run): the cells below.
4. **Freeze 2;** then the full run and two seeds; in the full set, the long run.

**Optimiser and numerics:** AdamW at v10's settings; C and the rate in fp64; the logs in fp32 outside autocast; MLP_c in bf16; D_θ in fp32; TF32 off.

**Gate cells (each one seed at 20 %):**
- **main**;
- **Rule-A arms** (engineering; chosen on held-out L_pred; ties keep the first-listed; every choice reported with and without the K4 flip check):
  - K ∈ {8, 16};
  - `ct_own` ∈ {reading, raw};
  - the rate form (three further cells of the 2 × 2);
  - λ_pair ∈ {0.1, 0};
  - `pair_ref` ∈ {none, longest};
- **corners that test the mechanism** (each must be beaten or priced): ω fixed at sufficiency; ω fixed at the lift; no ξ; `alphabet = split`; `alphabet = H*`;
- **J-ct-inn** (a setting, not a Rule-A arm: its comparison with main is printed, never chosen by loss);
- **equal state:** ctg L = 16; J-a-eq; ctg L = 26; EK2-eq.

**Baselines** (the harness's; not re-booked): v10's GRU, Mamba-2, GDN, linear attention; persistence and the per-stream mean; the gap-blind 2 × 2; J-a strong and EK2's lean coupling as filed, where the set holds them (EN2's P3 gate; g3).

**Ablation predictions** (Principle 5, written before anything is built; each a prediction, not a result):
1. **Surrogate collapse.** On held-out data, h computed with his stream shifted within the recording loses the cross-quadrant part of the L_pred gain over the self-quadrants-only corner, at horizons ≤ 5 s. With λ_pair = 0 the aligned-against-shifted gap in the cross-quadrant lift shrinks.
2. **Necessity matters.** Fixing ω at sufficiency raises his-target NLL at 0.5–5 s, mostly in dyads where his event base rate is high.
3. **Content alignment.** `alphabet = split` removes the diagonal-minus-off-diagonal contrast of the her → him lift (to its shuffled-type level).
4. **Delay probe.** Delaying his stream by 1 s in evaluation shifts the cross-quadrant lift's lag profile toward longer ℓ, by about one trace constant.
5. **Dead time.** The near-aligned negatives (±1–2 frames) are rejected at chance. If they are not, the guard has failed, and the label prints.
6. **Across gaps (labelled: tests the construction only, under the synthetic gap law).** Under the clocked rate form, the cross-quadrant lift after a day's absence lies between the life's and C₀'s; under `blind` it does not depend on Δ.
7. **J-ct-inn** (§6) and **equal state** (§7), as written there.

### 10.4 GPU-hours (arithmetic, not measured; κ̂ from phase 0a replaces every home figure)

| Block | Data-centre GPU-h, low–high (central) |
|---|---|
| readings cache, fp32 (once; shared with any reading-based entrant; 36 GB disk) | 0.5–1.0 (0.75) |
| phase 0a `ctg.dead_time` (mostly CPU) | 0.05–0.15 (0.1) |
| phase 0b `ctg` group | 0.2–0.4 (0.3) |
| gate: 14 family cells (main, 7 arm cells, 5 corners, J-ct-inn) | 5.6–11.2 (8.4) |
| gate: 2 wide equal-state cells (ctg L = 16, L = 26) | 1.0–2.0 (1.5) |
| gate: 2 comparator cells (J-a-eq, EK2-eq) | 1.2–2.0 (1.6) |
| full run, main (L_pair at +5 %) | 2.1–4.2 (3.15) |
| two seeds | 4.2–8.4 (6.3) |
| evaluation passes and diagnostics (D19-e, the four guard diagnostics, the probes, the predictions) | 0.2–0.5 (0.3) |
| **lean set** | **15.05–29.85 (22.4)** |
| lean set without the equal-state block | 12.85–25.85 (19.3) |
| lean, net of phase 0 (for set sums) | (21.25) |
| full set adds: J-ct-inn full run; the two strongest corners as full runs; the long run (2× length); J-ct1 on a v10.1 C host (gate + full) | +13.5–27.0 (+20.25) |
| **full set** | **28.55–56.85 (42.65)** |

- **Home card at κ 1.3 / 1.6 / 2.0:**
  - lean ≈ 29 / 36 / 45 hours (≈ 1.5 days at κ 1.6);
  - full ≈ 55 / 68 / 85 hours.
- **Against EO5's figures and CCEO2's correction:** EO5 filed 16.0. CCEO2 put it at ≈ 24 with L_pair as filed and ≈ 19 with its repair. This file's 19.3 without the equal-state block is CCEO2's repaired figure: L_pair now costs ≈ 2 % of a step, and the gate is wider. The equal-state block adds 3.1.
- **κ block types (v10-15):**
  - MLP_c: "bf16 MLP";
  - the decoder: "fp32 decode";
  - the traces and the L_pair window scan: "fp32 recurrence";
  - C's write and expm1: "fp64 exponential", at about 1.3 k fp64 operations per stream-step, under 1 % of a step at ρ̂_home.
- **Sums for the operator's table** (none ranked; v14's footing):
  - CCEO1's / CCEO2's A (199.3) + this lean net: **220.55**, home days 11.95 / 14.7 / 18.4;
  - CCEO3's set (anchor 146.9 + EN2 lean 20.75 + this lean net + g3 3.9): **192.8**, home days 10.4 / 12.85 / 16.1;
  - A + this lean without the equal-state block: 217.45, home days 11.8 / 14.5 / 18.1.

---

## 11. Hosting as a stand-alone family in v10.1

`family = ctg` (CCEO2 C-1). The operation runs none of the map's lines. J-ct1 (`second = ctg` inside the map read, ≈ 390) is kept as the hosted alternative, and J-ct-inn is `family = ctg` with `ctg.source = innovation`.

**The `Family` protocol, filled:**

| Method | What `ctg` gives |
|---|---|
| `step` | §10.1 (27 lines) |
| `init_state` | C ← C₀ (distinct, fp64); ring, traces and p̂ zeroed; h₀; ẑ_prev invalid. At a life's birth only, mid-chunk included; no reset at a partner change |
| `read` | (μ, σ²) for both persons through D_θ(VIB(Π[·])) per target person; her 0.1-s forecast to the tracker |
| `score` | §10.2: L_pair through the chunk-level hook (C-2), weight λ_pair |
| `u_map` | §13, every B.10 row |
| `ckpt_sizes` | C every 50 frames (≈ 8 MB at B = 64); `ctg.saved_bytes` |
| `needs_reading` | True under every form; fp32 cache path under `pin_reading` |

**The slot contract (EO1 §A.9), item by item:**
1. **Lines:** 285 / 364 (main) and 372 / 451 (J-ct-inn), on both R footings.
2. **Protocol:** `Family`. `slot.conform.protocol` checks that no line of the map runs.
3. **Read:** code° = code• for the state. `dec.her_targets_equal`.
4. **Time:** Δt only from `cfg.step_time`. The absence-flow stance column reads "only fades".
5. **Validity and R:** R(f, v · k4mask) on every call, the cache included; pinned door `p3.ctg_state` and `p3.ctg_inn_state`.
6. **Keep:** reads n only from v10's flag ring.
   - **Item 6′ (CCEO2): `keep_lag = 1`, form `next_write`**, labelled "keep applies one frame late". The buffer form is printed as the alternative (+10 tokens), not taken.
   - `slot.conform.keep_lag`: under `strong`, no slot quantity at step t depends on his frame at t + 0.1.
   - D19-e entry `contingency_R`, with facts (a)–(c).
7. **"Off":** the construction bound is registered in `sing.bounds` and measured on flagged moments under the Wilson rule (event saturation share, e > 0.99). The label is in §13.
8. **Rows:** §13. No new u slot. The (pull, floor) cells are all definable.
9. **Routes:** prefix **O5-**, with EO5's C1–C4 as aliases O5-1 to O5-4, plus O5-5 (J-ct-inn's her-source weight) and O5-6 (`pair.marginal_probe` and the diagnostics' scorer, training and validation only). Each carries the label "encodes no act path; broader than off; not the record's direct-effect form". Guard `guard.ctg_no_act`.
10. **Memory:**
    - stand-alone: B = 64, ≥ 13 GiB headroom;
    - J-ct1 on a C host at B = 48: + ≈ 0.4–0.7 GiB with this file's L_pair, against CCEO2's 1.2–1.6 GiB as filed. So C + acts + `complete` keeps ≈ 2.4–3.2 GiB, above 1.8 (my arithmetic; `mem.reserved` replaces it). If phase 0a's `mem.reserved` says otherwise, B = 40 is named there.
11. **Price:** §10.4, with κ types.
12. **Objective:** L_pred + λ_pair·L_pair + β·L_VIB. `slot.conform.objective`: no term reads his expression as a reward, and `score` reads no frame beyond the chunk.
13. **Births:** `slot.conform.birth`.
14. **Comparison:** O5 against EK2's coupling (EI3 → EJ2 → EK2) and J-a strong, at equal state (§7). Its relation to Γ is printed beside EK2's row.
15. **Claude:** `guard.no_prompt`.

**Interface items for EP1 (v10.1), none of which changes a v10 line:**
- the `Family` kind with `score`;
- `keep_lag` item 6′;
- the fp32 cache path with `cache.bit_equal`;
- phase 0a's `ctg.dead_time` block, with δ stored in R's bundle;
- the D19-e entry `contingency_R` and its three facts;
- the route prefix O5-1 to O5-6;
- `ctg.*` tests in phase 0b;
- the equal-state comparator cells (J-a-eq, EK2-eq) as harness configurations of EK2's lines (`regressor = marks` with an external frozen alphabet; `regressor = inverse` at n = 65; one horizon bin);
- the label rows of §13.

**For EP6 (J-tc), written in parallel:** J-tc writes this line (1) at EO3's boundaries. The dead time, the lift-corner score and the bounded shifts apply to it unchanged if it keeps L_pair.

---

## 12. Every objection the EO critics raised against EO5, with the repair and where it sits

| # | Objection (critic) | Repair | Where |
|---|---|---|---|
| 1 | **L_pair can be won on marginals:** the scorer reads learned ω, which moves to the base-rate points; other-session negatives differ in marginals; same-session shifts differ by session drift (CCEO1 EO5-S1, serious) | the score reads the fixed lift corner, stop-gradient to ω, C₀ and γ̄; window-own counts (no C₀ mixed in: chk.py 1.257 → 1.000); a shrunk lift invariant to both marginals (chk.py); other-session negatives out of the trained term (diagnostic only); session drift labelled, with `pair_ref = longest` as an arm and `pair.drift_probe` | §2; §10.2 |
| 2 | **The shortest lag:** trace constants without a floor; unmeasured A/B clock offset and residual bleed make a one-frame lag winnable without contingency (CCEO2 1a, serious for what L_pair learns) | a dead time δ ≥ 2 frames on every source trace, measured in phase 0a (M1 bleed and offset in one-speaker spans; M2 co-movement centre), by a pre-registered rule, frozen with R's hash, never chosen by loss; τ ∈ (0.3 s, 15 s); `pair_lag_min = 2`; four diagnostics read by nothing (near-aligned negatives, face-only and voice-only, L_pair^other, lag-profile peak) | §3; where-list |
| 3 | **Other-session negatives** detect "different recording" and corrupt the contrast the read uses (CCEO2 1b) | out of the trained term; ω not read by L_pair | §2 |
| 4 | **Shifts longer than the recording** (60–600 s against 160–282-s interactions) (CCEO2 1c) | shifts uniform on the admissible set inside the same interaction; the same pair's other interaction where it is empty (flagged); no circular shift; composition logged | §2 |
| 5 | **L_pair under-priced:** 8 × 300 extra frame-steps through MLP_c, ≈ 4.4 M MAC per main frame; lean ≈ 24, ≈ 19 repaired (CCEO2 Objection 2) | windows run line (1) at its (pull off, floor none) corner with no MLP_c and no rate head; the counts are a window matmul: ≈ 20 k MAC per main frame; lean re-priced at 19.3 without the equal-state block and 22.4 with it | §2; §9; §10.4 |
| 6 | **The fp16 readings cache breaks D19's precision** (CCEO2 Objection 3) | fp32 cache (≈ 36 GB); K4-masked frames re-read in fp32; `cache.bit_equal`, `keep.flag_fp32_source` | §5 |
| 7 | **No EO file follows v10's one-frame keep-flag lag;** EO5 calls `keep.flag(inp.next_f, …)`, the input v10 removed (CCEO2 §1.1) | n from v10's flag ring; `keep_lag = 1`, form `next_write`, labelled "keep applies one frame late"; the buffer form printed (+10 tokens); `slot.conform.keep_lag` | where-list (m_t); §10.1; §11 item 6 |
| 8 | **The stand-alone slot kind is missing; no chunk-level loss hook** (CCEO2 C-1, C-2) | `family = ctg` with the `Family` protocol filled; L_pair in `score` | §11; §10.2 |
| 9 | Route prefix C1–C4, not O5- (CCEO2) | O5-1 to O5-4 with C1–C4 as aliases; O5-5 and O5-6 added | §11 item 9; §13 |
| 10 | `needs_reading` must be declarable (CCEO2) | `needs_reading = True` | §11 |
| 11 | The fp64 block has no κ type, "within fp64 exponential?" (CCEO2 §1.2 item 11) | declared "fp64 exponential", < 1 % of a step; the other blocks typed | §10.4 |
| 12 | J-ct1's memory on a C host is unstated and fails at C + acts + `complete` (CCEO2 §1.3) | with the repaired L_pair, + ≈ 0.4–0.7 GiB, which passes; B = 40 is named if `mem.reserved` disagrees | §11 item 10 |
| 13 | The alive band must be defined for soft events (CCEO2) | usage = mean of e over valid frames, within [0.5 %, 60 %], before Rule A | §4 |
| 14 | Gradient through the logs at low counts (CCEO2) | bounded by 1/γ₀; global clipping; the clipped share in each life's first chunk logged | §4 |
| 15 | `inp.keep_n` one step late needs a label (CCEO2) | the same label as item 7 | where-list |
| 16 | Prediction 5 across gaps tests only the construction (CCEO2 §7) | labelled so | §10.3 prediction 6 |
| 17 | **The uniform pseudo-count biases the lift at low evidence** (CCEO1 EO5-m1) | proportional pseudo-counts γ̄·(p̄_s p̄_t, p̄_s, p̄_t, 1) from C₀ (chk.py 1.669 → 1.000) | where-list |
| 18 | **Most of C and MLP_c's input are redundant copies** (CCEO1 EO5-m2) | distinct entries stored and fed: 1,296 per stream; MLP_c ≈ 0.38 M | where-list; §9 |
| 19 | Length footing: −31.1 % on J-a strong, not −46 % (CCEO1 EO5-m3, R-O2) | both footings everywhere: 285 / 364 | Count |
| 20 | EO5 is a sub-statistic of J-a only at J-a's corner, a strict one (CCEO1) | stated, and tested as `nest.ja_corner` | §7; §10.3 |
| 21 | Linear attention with Katharopoulos's denominator at four decay rates, read through logs (CCEO1, expressivity) | taken into the comparison | §8 |
| 22 | J-ci / J-ct-iv / J-ct-inn joins (CCEO1, CCEO2, CCEO3) | J-ct-inn written and counted (372 / 451) with a non-negative source; J-ct-iv identified with it; J-ci related | §6 |
| 23 | **"Off" in the singular evening:** "no bound acts at off" contradicts the G5 line (CCEO3 §2.5 m1) | the label "a moment's write is bounded by its frames' mass by construction (events in [0, 1]); size does not change persistence; the dilute levels are not separable and raise"; "off" not renamed; the bound registered in `sing.bounds` | §13; §11 item 7 |
| 24 | The types are "of the reading and its step", not of change; probes never categories (CCEO3 ruling 9) | labelled in the where-list and the u_map | where-list; §13 |
| 25 | D19-e facts (b) and (c) are missing (CCEO3 §2.5) | (a)–(c) printed in the D19-e row | §5 |
| 26 | "`complete` identical" is true for the state only (CCEO3 ruling 4) | labelled "for the state"; Δ(complete ‖ strong) never zero | §5 |
| 27 | Predictive, not causal, beside every her → him quantity and beside EO6's comparison (CCEO3 §2.5 m4) | label row in §13; printed beside EO6's results when both run | §13 |
| 28 | S5 label: the engine's estimate, never the instrument (CCEO3 §2.6 item 4) | beside the her → him quadrant | §13 |
| 29 | **Equal-state comparison with EK2 and J-a strong** (CCEO3, EP slot; contract item 14) | J-a-eq against ctg L = 16; EK2-eq against ctg L = 26; the filed forms borrowed as references | §7 |

**Serious objections against the parent: two, both repaired** (rows 1 and 2; CCEO1's S1 and CCEO2's Objection 1). No repair adds a line or a token to the main setting.

---

## 13. Settings rows: every switch on the open list, as this operation stands (nothing decided, no default)

- **Principle 3.**
  - `strong` is live with D19 in EN2's form; `complete` is booked beside it, labelled broader.
  - `complete` = `strong` **for the state**; `complete`'s target space is not represented stand-alone. Weak has no form here.
- **K4.**
  - The shares (0.4, 0.2, 0.4) are the harness's draws, and the word clause is at factor 1.
  - His covered groups are zeroed before R (fp32 re-read for masked frames), and η̄• scales his exposure.
  - (iii)'s two labelled forms are the host's. The excluded form removes his covered groups from his events and from every entry's exposure they touch.
  - K4b: no place.
- **The singular evening and `keep_singular`.**
  - **Levels:** `off` (ς ≡ 1) and `learned` are representable. The dilute levels are not separable from "off" and raise (labelled, not chosen).
  - **Label beside "off" for this family:** "a moment's write is bounded by its frames' mass by construction (events in [0, 1]); size does not change persistence; the dilute levels are not separable and raise."
  - **Keep:** through n from v10's flag ring, one frame late (labelled). Every keep level × criterion is representable. Permanence of a kept moment is the floor row's.
  - **G5 line:** a moment's share of any count is at most its frames' mass × n, and it fades at the same learned rate as every other moment.
- **The keep criterion.** EN2's labels verbatim. `contingency_R` is a D19-e evaluation with facts (a)–(c) (§5); nothing is adopted.
- **`omission.stings`.**
  - Non-arrival after a source event raises B without N, so lowered sufficiency is **written by construction**. "Unwritten" is not separable (the configuration raises).
  - The D19-e reference would count an expected event of his that does not come; it is never live.
  - Under J-ct-inn's `inn_sign = both`, her own expected-but-absent events become sources: her own non-arrival, outside this switch.
  - His non-arrival between sessions is not representable (synthetic gaps). Labelled; decided nowhere.
- **`own.time`.**
  - First ground: κ_u(Δ) on absence steps reaches the pull.
  - Absence flow {moves; only fades}: **"only fades" by construction**. "Moves" is not representable and raises. Stance column: "only fades".
  - The delay line and traces are frozen across gaps. `gap_grad`: no place.
- **`mourn.drains`, `drain_scope`, `partner_maps`.**
  - A drain returns C to C₀, whatever the pull. `drain_scope` {whole state; his quadrants only} are both representable, live only, no default.
  - `partner_maps` is drawn only if `iter.partner_changes` > 0. Under "per", her → her becomes partner-specific (scope label), and on Seamless a new partner may also change who sits in her seat (label).
- **Erasing or overlaying.** Erase only, by decay; overlay is not representable (labelled). `write_depth`: no place.
- **The permanence floor.** r_min clamps the rate (levels none, 1 per week, 1 per day, 1 per hour; the half-life columns are the harness's). None is chosen.
- **The prior pull on means.** The pull toward C₀; its "off" is trainable. Every cell of the joint (pull, floor) row is definable; (off, floor > 0) fades to lift 1, "holding nothing". None is chosen.
  - L_pair's windows run at the (pull off, floor none) cell internally. That is a training computation, not a setting of the row, and the live state never takes it from there.
- **`seek.forecast`.** No act path. Routes, each guarded and labelled "encodes no act path; broader than off; not the record's direct-effect form":
  - O5-1 (C1): the content-addressed read Λᵀb;
  - O5-2 (C2): the D19-e contingency residual (validation only);
  - O5-3 (C3): the L_pair scorer (training only, not exported);
  - O5-4 (C4): the her → him quadrant of Λ in h; any future act head reading it is a route (`guard.ctg_no_act`);
  - O5-5: J-ct-inn's her-source weight 1 − p̂°;
  - O5-6: the probes and diagnostics' scorers (training and validation only).

  The direct effect is not computed here.
- **ϑ_N:** no site (no acts, no body variables). **`lived_share`:** no place.
- **No place in this operation** (the record's no-place list kept; none mapped to any setting here): `hostile.binds`, `bond.any`, `detach`, `letgo.operator`, L25/L27, `protest.valued`, `ache.ages`, `attn.feeds` (his attention enters only as reading-space events, which feed no need variable), K9/Q36, `send_snippets`, habit exponents, `disclose.valued`, guests' templates.
- **`cause_birth`:** no place in this file (separate from the record's no-place list).
- **Not switches (labelled so):** the dead time δ is a measurement fixed in phase 0a. `pair_lag_min`, g and s_min are engineering constants. None is an operator question, and none is chosen by loss.
- **Labels (context only):**
  - The lift and log T are "how contingent and how surely", not a stability of coordination.
  - **"Predictive, not causal":** in closed loop, her following and his persistence can raise the her → him lift with no path from her to him. This prints beside every her → him quantity and beside EO6's comparison when both run. J-ct-inn is "proxy: sequential ignorability".
  - **S5:** the her → him quadrant is the engine's own estimate, inside her state, of what S5 measures. S5 is judged by the accepted instrument, never by this estimate.
  - The types are "learned event types over the reading and its step"; a probe's reading of a type is never a category.

---

## 14. Ingredients, cited, and what was left out

**Ingredients:**
- Watson's two conditional-probability indices with explicit time base and base rates (research/watson-1997-contingency-two-indices.md);
- perfect against imperfect contingency (bahrick-watson-1985-…; gergely-watson-1996-…);
- self- and interactive contingency estimated together (beebe-2016-…);
- the closed-loop confound, sequential exchangeability and the replay and delay diagnostics (contingency-causal-synthesis.md; rochat-neisser-marian-1998-…; murray-trevarthen-1985-…; striano-2005-…);
- bounded within-recording shifts and the shared-prompt warning against participant shuffling (moulder-2018-synchrony-surrogates.md);
- transfer entropy, for what is not partialled (schreiber-2000-transfer-entropy.md);
- InfoNCE (vandenoord-2018-contrastive-predictive-coding.md);
- Hebbian fast weights, linear attention's denominator, RetNet's multi-decay heads and the DNC link matrix (from memory);
- PMI and negative sampling (Levy & Goldberg 2014);
- the data-prep's alignment findings (research/data-prep/README.md §2; training/data/qc.py), as the hazard the dead time guards;
- **the record's ingredients through their owners:**
  - R and Principle 3's door (EJ4 → EN2);
  - F_α and the increment-form pull (EJ2/EK2);
  - the absence clock and floor (EK1–EN1);
  - D19 and its flag ring (EN2; v10-1);
  - the slot contract and `Family` kind (EO1; CCEO2 C-1, C-2);
  - J-a and EK2's lines (EK2) for the equal-state comparators;
  - EO5's three lines, unchanged.

**Left out:**
- partialling on his own past in the operation (kept in J-a-eq as the comparator);
- a signed innovation source (it breaks the log read);
- a quadrant-specific dead time (it would need two source vectors);
- a circular shift;
- other-session negatives in the trained term;
- an exact posterior; a point-process likelihood;
- fixed delays chosen by hand, "self" thresholds, contingency maximising and logical implication;
- any act of hers; body variables; every named paradigm.

---

## 15. What could reach Claude

Nothing. No count, contrast, code, residual, dead time, probe or score produces text or enters a prompt, and **no fixed text for Claude is proposed**.

## 16. Open (named, not settled here)

- **Whether M1 or M2 can measure the offset on Seamless at all.** If both return "unmeasured", δ = 3 is a guard by assumption, labelled. A true lip-sync check (data-prep open question 6) would sharpen it.
- Whether chained lives change partner (`iter.partner_changes`), which decides whether `partner_maps` can be contrasted in training.
- J-ct-a (her draw as the source, with an act head), left to the owners of the act line and EO6's guards.
- v10.1's exact interface names (EP1).

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
