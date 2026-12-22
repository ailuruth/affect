# EO5: contingency as the state

Designer EO5, round EO, 2026-12-22. Slot: row EO5 of op-round-EO/00-brief.md. **New field: developmental contingency detection.** Her state is a learned estimate of **what in his behaviour is contingent on hers, and what in hers is contingent on his**. It is learned from timing (lags) and content (a learned alphabet read through her own body map). Three lines are given: the state, its read, and the decoder. The file says what this adds over the coupling line (EI3 → EJ2 → EK2, with J-a), how Principle 3 is kept (`strong` with D19 in EN2's form), and how it hosts behind v9's interface (v10's is pending: [P-EO1]).

**Read for this file:**
- op-round-EO/00-brief.md;
- problem-core-operation.md (both operator decisions; the last section in full);
- brief.md (Goal, Long-term goal, Principles);
- report.md: the summary, the open list with the context notes of rounds EG–EN, and Report 139;
- the three EN critiques in full where they rule on D19, the counting rule, the v9.1 list and the labels;
- EN1 (count, v9-1, v9-15, v9-16, §2.4, §3–§8, B.2, B.3, B.4);
- EN2 §W3′.1–W3′.3 (D19, the pinned door) and EN5's count block (the standalone read form);
- EK2 and the coupling sections of CCEI1–3, CCEJ1–3 and CCEK1–3 (the objections answered in §9);
- training/data/README.md, for shapes only. **No data was opened.**

**Sources for the new field.** These are read through their research/ notes, which were written from the primaries as each note says:
- Watson 1997 (the two conditional-probability indices; research/watson-1997-contingency-two-indices.md);
- Bahrick & Watson 1985 (perfect against imperfect contingency; bahrick-watson-1985-…);
- Gergely & Watson 1996 (social biofeedback; read in the authorised Hungarian translation; gergely-watson-1996-…);
- Beebe et al. 2016 (self- and interactive contingency estimated together; beebe-2016-…);
- Rochat, Neisser & Marian 1998 and Striano 2005 (live against replay and imitation); Mesman et al. 2009 (still-face meta-analysis); Murray & Trevarthen 1985 (double video);
- the record's synthesis contingency-causal-synthesis.md, for the closed-loop confound.

The still-face and replay paradigms are theory only. **No situation they name enters the mechanism, the objective or any row.**

A web search this round confirmed the bibliographic details of two items:
- Gergely & Watson 1999, in Rochat (ed.), *Early Social Cognition*, pp. 101–137. Its text was not read.
- Levy & Goldberg, NIPS 2014: skip-gram with negative sampling factorises a shifted PMI matrix. This is used for one comparison in §6.

Used from memory, and marked where used: Ba et al. 2016 (Hebbian fast weights); Graves et al. 2016 (the DNC's temporal link matrix); Katharopoulos et al. 2020 (linear attention).

**Private checks** are in /tmp/claude-0/EO5/ and are **not evidence**:
- len.py is CCEH1's token script, copied unchanged from /tmp/claude-0/EN5/;
- eqs.md and jct.md hold the display lines;
- chk.py reproduces Watson's two worked schedules from the four counts:
  - his "forward .5, backward 1.0" schedule gives sufficiency 0.500 and necessity 1.000;
  - his "forward 1.0, backward .5" schedule gives 1.000 and 0.527;
  - the lift equals ω·log C at ω = (1, −1, −1, 1) to machine precision;
- chk2.py takes independent streams whose target observability depends on the source. Pairwise exposure gives lift 1.002, and per-stream marginals give 0.608.

---

## Count and length, first

- **Count: three equations:** (1) the contingency state, (2) its read, (3) the decoder. Each is one display line and one assignment.
- **Counting convention:** CCEB1's, as kept by CCEN1, with CCEN1's rule from round EN:
  - input- or state-dependent terms are displayed. That covers the event map, R, the context-set rate a_t, and the learned contrast Λ inside the read;
  - terms fixed by parameters or by operator rows go in the where-list. That covers C₀, the floor r_min, Δt on absence steps (EN4's ruling), the pull's off form and γ₀'s floor;
  - the lag traces b and χ are a validity-gated linear recurrence (F_α, a primitive per CCEJ1);
  - MLP_c is a stated MLP; D_θ, VIB and Π are v9's read machinery, counted where they appear;
  - R is counted once, inside line (1), the only line that reads it (CCEM1 R2).
- **Length: 285 tokens** on CCEH1's script (line (1) 159, line (2) 76, line (3) 50). This is a private count, not evidence.
- **This is a new field, so length is measured against the shortest earlier operation of comparable scope.** Comparable scope means a dyadic state with its own read, standing alone:

  | Comparison (same script) | Tokens | EO5 against it |
  |---|---|---|
  | **EI3**, the first coupling state (the shortest of the coupling line) | 307 | **−7.2 % (shorter)** |
  | EN5, time as a path, standalone (the shortest current standalone state) | 303 | −5.9 % (shorter) |
  | EJ2 / EK2, the coupling | 360 / 367 | −20.8 % / −22.3 % |
  | J-a with (xe), the coupling of change timing | 422 | −32.5 % |
  | J-a strong (`mark_input = reading`), the nearest earlier form (§3) | 528 | −46 % |

- **J-ct1, hosted as `second = ctg` in v9** (like J-p1): lines (1) and (2), with v9's line (3) reading h_t in the slot where the map's second-state read M_t q^r_t sits. By difference that is 159 + 77 + 156 − 2 ≈ **390 tokens**, against J-p1's 456.
- **In short:** three equations, shorter than every earlier operation of comparable scope. No displayed term is hidden: the four count blocks N, B, E, T are a partition of C (a naming, no computation), and the lift, both of Watson's indices and the base rates are points of the learned contrast ω in line (2).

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

**Order at each step:** (1), then (2), then (3), then the traces advance (b_{t+1}, χ_{t+1}) and the running scales update (no gradient). A gap is one absence step of line (1) with m_t = 0 and Δt_t = κ_u(Δ), the absence clock.

### Where-list

**Persons, readings, events.**
- p ∈ {∘ her, • him}. **ẑ^p_t = R(y^p_t, v^p_t) ∈ ℝ³²** is v9's one frozen body map:
  - d = 32 and R-S1's pairing term; `reading.shared` and `R.pre_hash` hold;
  - it is called detached, with `reading_grad = pair_only`, and nothing in this file trains it;
  - **v^p carries K4's mask** (his covered groups are zeroed before R) and the validity bits. R is never called without the validity mask (CCEN2's EN5 item);
  - G_k's last layer runs in fp32 (EN2).
- **Her own frames are also read through R** (`ct_own = reading`). That is seat symmetry, not asked by Principle 3. Its cost is printed apart from any Principle-3 price, with `ct_own = raw` as the arm: her events from her 65 cleaned channels through a separate W_e° (CCEN3's EN4 label).
- **x^p_t ∈ [0, 1]^K is person p's exposure**, broadcast over that person's K event types. It is the product of:
  - the **step-valid bit**, which is 1 only if frames t and t − 1 are both valid with the same validity pattern, no gap lies between them, and t is not a life's first frame (D19's c• rule, so a face appearing or vanishing is never an event);
  - `self_write` on her seat, and K4's `k4_write` factor η̄• on his (the mean over the groups his reading draws on). The word clause is at factor 1, because words enter R at factor 1.
- **e^p_t ∈ [0, 1]^K** is a soft event of each of K learned types. W_e ∈ ℝ^{K×65} acts on [ẑ; Δẑ; 1] (the bias is folded in as the last column). **One W_e serves both seats (`alphabet = shared`)**, so type j means the same reading-space change in her and in him.
  - K = 8 is the main value; 16 is a Rule-A arm.
  - e_t = [e°_t; e•_t] ∈ [0, 1]^{2K} and x_t = [x°_t; x•_t].
- **Traces** (F_α, a validity-gated linear recurrence; CCEJ1 ruled it a primitive):
  - b_{t,ℓ} = α_ℓ^{Δt} b_{t−1,ℓ} + (1 − α_ℓ^{Δt}) e_{t−1};
  - χ_{t,ℓ} = α_ℓ^{Δt} χ_{t−1,ℓ} + (1 − α_ℓ^{Δt}) x_{t−1};
  - the traces read the **strictly earlier** frame, so lag 0 never enters (a same-frame relation carries no direction; Beebe et al. 2016);
  - L = 4 learned time constants, initialised at 0.3, 1, 3 and 10 s. The traces are frozen across gaps (a gap step writes nothing and does not advance them).
- **b_{t+1,ℓ}** in line (2) is the trace after e_t, so it is known at t.

**The state.**
- **C_{t,ℓ} ∈ ℝ^{4K×4K} per lag**, partitioned into four 2K × 2K blocks:

  | Block | Product | What it counts |
  |---|---|---|
  | **N** | Σ b eᵀ | joint |
  | **B** | Σ b xᵀ | source trace where the target could be seen |
  | **E** | Σ χ eᵀ | target event where the source could be seen |
  | **T** | Σ χ xᵀ | joint exposure |

  The rows are sources (what happened, lagged), and the columns are targets (what happens now). Each block has four person quadrants:
  - her → him: what in him follows her;
  - him → her: what in her follows him;
  - her → her and him → him: self-contingency.
- **The stored state is 4 × 32² = 4,096 numbers per stream at K = 8**, kept in **fp64** (a few hundred kilobytes per batch). The logs are taken in fp64 and cast to fp32.
- **The write is exact under any mask by construction.** Each entry's four counts share one pairwise exposure, so the lift of two independent streams is 1 whatever the validity pattern (chk2.py: 1.002, against 0.608 with per-stream marginals). This is the count form of the group-exact Kalman step that EI3 lacked (CCEI1 EI3-S1).
- **m_t is the frame's write weight, decided before the moment's content is read (G1):**
  - 0 on gap steps;
  - otherwise the host's singular-evening weight ς_t (1 at "off"; a learned gain read from h_{t−1} at "learned") × the keep flag's confirmation count n_t.
- **C₀ ∈ ℝ^{L×4K×4K}_{>0}** is the learned population counts (softplus), and the birth state of every life.

**Rates, pull and floor.**
- **The rate a_t ∈ (0, 1]^L** is decided at t − 1 from h_{t−1} (W_r ∈ ℝ^{L×128}), clocked in Δt. Δt is 0.1 s within an interaction, and κ_u(Δ) on absence steps (`own.time`'s first ground).
- **The floor** (the operator row's r_min level) clamps the softplus below at r_min.
- The four rate forms are CCEK1's 2 × 2 {clocked, blind} × {context, static} (§7):
  - `blind`: a learned constant Δt on gap steps;
  - `static`: W_r h replaced by a learned vector.
- The pull is written in increment form, C̄ = C − (1 − a)(C − C₀) with 1 − a = −expm1(−Δt·rate), so slow rates do not round (v6's `num.slow_decay_semigroup`).
- **Pull off** (the prior pull on means, an operator row; never chosen here): C₀ → 0 in the pull term, and the rate is r_min alone (a ≡ 1 at floor "none"):
  - with no floor, the counts accumulate over the whole life;
  - **(pull off, floor > 0) fades the counts toward zero, which is lift 1, "holding nothing"**, not toward the birth state C₀ (EN5's label, carried).
  - So every cell of the joint (pull, floor) row is **definable** here. Whether it is drawn is the harness's engineering (as in the path family); none is chosen.

**The read.**
- **γ₀ > 0** is a learned pseudo-count (softplus, floored at 0.1 frame of mass). At zero evidence every Λ is a combination of log γ₀ terms, and at the lift corner it is exactly 0.
- **ω_ℓ ∈ ℝ⁴** is a learned contrast per lag, in the order (N, B, E, T), **initialised at the lift (1, −1, −1, 1)**. Named points of the same contrast:

  | Quantity | ω |
  |---|---|
  | log lift, the pointwise mutual information | (1, −1, −1, 1) |
  | Watson's sufficiency index, log p(target \| source) | (1, −1, 0, 0) |
  | Watson's necessity index, log p(source \| target) | (1, 0, −1, 0) |
  | the base rates | (0, 0, 1, −1) and (0, 1, 0, −1) |

  All are linear in log C, so **MLP_c's first layer can form any of them from log(C + γ₀)**. The displayed Λ is needed only for the bilinear term.
- **Λ_{t,ℓ}ᵀ b_{t+1,ℓ} ∈ ℝ^{2K} is the content-addressed read:** for each event type of each person, the contrast expected at the next frame given what each of them just did. It is the one place where her current traces select what of the table she reads, at the level of attention's QKᵀ: the traces are the query and the rows of Λ are keys and values in one.
- **MLP_c** is 4·L·(2K)² + L·2K = 4,160 → 256 → 128, GELU, with masked LN (v9-4) at its input. That equals LN here, because no input entry is ever masked.
- **h_t ∈ ℝ¹²⁸** is the contingency code. It is read by line (3) and by the next step's rate head.

**The decoder.**
- **Line (3) is v9's decoder** in the standalone form EN5 uses. Π, VIB and D_θ (fp32 throughout, EN2), κ_t (with v9's `p3.kappa_inverse` mask under strong, which keeps her VAD, both presences and the gap bits) and the horizon embedding φ(τ) are all v9's.
- c^r_t is v9's context code, built from her rows only (W3′(a)).
- **No raw stored row of his exists in this operation**, so code° = code• (§5).

---

## In words

Her state is a table, kept per lag, of how often each kind of change in either person has been followed by each kind of change in either person, held beside how often each could have been seen. From those counts she reads, for every pair of types:
- how much more likely the second becomes after the first than it is anyway (the lift);
- how often the first is followed by the second (Watson's sufficiency);
- how often the second was announced by the first (Watson's necessity);
- how much evidence there is.

What counts as "a kind of change" is learned. It is a soft alphabet over her body map's reading of each person's 100-ms step, shared by both seats, so "he changed the way I just changed" is a diagonal entry and "he answered with something else" is off the diagonal.

Her current traces address the table, and the decoder forecasts both people from what it reads. The table forgets at a rate she sets from what she read last, and relaxes toward a learned population's table across absences. Nothing names a partner, a situation or a feeling. A partner who copies, one who answers, one who ignores her, and her own way of following him would each be a region of this state if training puts them there, and none is built in.

---

## 1. The field, and what it gives a short trained operation

Four ideas from developmental contingency detection survive as structure. None survives as a law.
1. **Two indices, not one** (Watson 1997). Sufficiency (forward: is her act followed?) and necessity (backward: was his change announced by her?) are nearly independent: Watson's two schedules give (.5, 1.0) and (1.0, .5). Each is judged against its base rate, not against zero, and the time base is explicit. Here the indices, the base rates and the evidence mass are all linear in log C. The time base is the lag ℓ.
2. **Perfect against high-but-imperfect contingency** (Bahrick & Watson 1985; Gergely & Watson 1996). A source with sufficiency ≈ necessity ≈ 1 at a fixed lag is self-like; others are imperfect. Here that distinction is a region of (Watson's two indices × lag), readable from h_t and never thresholded.
3. **Self- and interactive contingency estimated together** (Beebe et al. 2016). The four person quadrants of C are exactly that, in one object.
4. **The detector learns from live structure, not from labels.** The marked-mirroring account (Gergely & Watson 1996) needs a contingency analysis over the infant's own internal and behavioural cues. Here the alphabet and the contrast are learned, and her own events are read in the same coordinates as his.

**Deliberately left out:**
- Watson's "contingency maximising" (an objective that would reward his contingency on her: Principle 6 forbids it; §4).
- Bower's logical implication (no notion of chance).
- Any fixed efferent-afferent delay or "self" threshold (Stoytchev's frozen delay; Gold & Scassellati's P(self)): both are derived rules.
- Every named paradigm.

---

## 2. Parameters, state, inputs, outputs, cost

| Object | Shape | Note |
|---|---|---|
| W_e (shared alphabet) | 8 × 65 | 520; `ct_own = raw` adds W_e° 8 × 66 |
| α_ℓ | 4 | the trace time constants |
| W_r | 4 × 128 | the rate head |
| C₀ | 4 × 32 × 32 | 4,096 learned population counts |
| γ₀, ω | 1, 4 × 4 | |
| MLP_c | 4,160 → 256 → 128 | ≈ 1.10 M |
| L_pair scorer MLP_s | 2·L·K² = 512 → 64 → 1 | ≈ 33 k; training only |
| Π, VIB, D_θ, heads | v9's | ≈ 0.7 M |
| R | frozen, v9's | not counted here |
| **Total learned** | | **≈ 1.85 M** (≈ 1.1 M without MLP_c's first layer at K = 6) |

- **State per stream:** C (4,096 fp64); traces b and χ (4 × 2 × 16 fp32); h_{t−1} (128); the previous readings ẑ_{t−1} (2 × 32). About 34 KB in all.
- **Inputs:** both persons' 65 cleaned features and validity per 100-ms window, `face_present`, the gap flag and Δt, and the operator rows u (v9's ℝ⁴⁰).
- **Outputs:** (μ, σ²) of both persons' features at the 2–30 s horizons (v9's targets), and h_t.
- **Cost per frame, both seats, forward:**
  - R: ≤ 0.3 M MAC, shared with any v9 reader. In training it is ≈ 0, because frozen readings are cached (§7);
  - events: 1 k;
  - the write: 4 k fp64;
  - the logs: 16 k;
  - Λ and the bilinear read: 4 k;
  - MLP_c: 1.1 M;
  - D_θ: as v9 (1–2 M).
  - **≈ 2.5–3.5 M MAC per frame. The live 10-Hz budget on the Mac is met with large margin.**
- **Memory in training** (B = 64, 600-frame chunks): MLP_c input activations 0.64 GB fp32; C saved at 50-frame checkpoints 0.1 GB (1.26 GB if saved at every step; `ctg.saved_bytes` asserts the checkpointed form); L_pair candidates +0.6–1.0 GB; D_θ as v9's. **Peak ≈ 6–9 GiB allocated, ≥ 12 GiB headroom on the 24-GiB card with a display.** The 1.8 GiB rule holds without a named condition.

---

## 3. What it adds over the coupling line (EI3 → EJ2 → EK2, and J-a), and where it is a special case

**The nesting, stated first and honestly.** Take J-a (the coupling with regressor x = [1; F_α(marks)]) at its corner: no pull (a ≡ 1), flat prior, π ≡ 1, no cap, full validity, one writer per frame. Its sufficient statistics are Σ⁻¹ = Σ x xᵀ and ΓΣ⁻¹ = Σ y xᵀ. With x = [1; b] and y = e, they contain T, Σb, Σe and Σ e bᵀ (N), plus Σ b bᵀ, which EO5 does not keep.
- **At that corner, with the same alphabet and lags, C's blocks are a linear projection of J-a's sufficient statistics.**
- EO5 is **not** a special case of J-a anywhere else:
  - J-a pulls the mean Γ, not the moments, so the correspondence fails at any a < 1;
  - its masks are AND-rule groups, not pairwise exposure;
  - its read is Γx and xᵀΣx, from which neither necessity nor the base rates are recoverable (they need Σ⁻¹'s first row, which the read never exposes);
  - its alphabet is EK3's frozen timing head H*, trained for event timing, not for contingency.

**What EO5 adds (each is mechanism, not a label):**
1. **The read is the contingency, not the forecast.** The coupling reads "what is expected next". EO5 reads "how much what is expected next depends on what each of them did, against how often it happens anyway, in both directions of time". The backward index (necessity) is the one the infant literature says matters socially: in a world where others can produce the same outcomes, coincidence is inevitable (Watson 1997, p. 134). No entrant of the coupling line exposes it.
2. **An alphabet learned for contingency, shared across seats.** J-a's marks are fixed per channel group and frozen. EO5's types are learned end to end by L_pred and L_pair (§4). Because one map serves both seats, a content-matched answer (the diagonal of the her → him quadrant) and a complementary one (off the diagonal) are different positions of the state.
3. **An objective that isolates contingency.** The coupling's only objective is prediction, which rewards any predictive regressor, including his own persistence and session-level drivers. L_pair asks the state to tell a partner's aligned stream from the same partner's stream shifted in time. Marginal statistics are nearly equal in both, so only moment-level co-occurrence across the two people separates them.
4. **Principle 3 by construction.** His part enters only as R at his recorded frames t − 1 and t. There is no weak form, no `regressor` arm and no fidelity choice to make. J-a's strong form needed a join (`mark_input = reading`, 528 tokens).
5. **No inverse, no fp64 covariance.** 4,096 fp64 numbers per stream against the coupling's Σ of 7 × 10 × 129² (J-a: 7 × 12 × 65²) with a J × J block solve. The fp64 κ penalty on the home card (CCEJ2 item 4) does not arise.
6. **An admissible surprise of him in her coordinates** (§5): the residual of his events against the content-addressed read. It is offered as an evaluation reference only.

**What it loses:**
- the partialled slope (Granger/APIM, net of his own past). The lift is bivariate: Watson's, not Beebe's. The four quadrants sit side by side in h_t, so the read can learn to discount his persistence, but it is not partialled exactly (Σ b bᵀ is not kept);
- amplitude beyond what a soft event carries;
- the coupling's exact posterior certainty. Here log T is evidence mass in frames, not an independent sample count.

**Against the events line (EI4 → EJ3 → EK3).** EO5 has no point-process likelihood and no non-arrival marks, and its events are never prediction targets. So the grid-density bias (CCEI1 EI4-S1) and the self-predictable-event trap do not arise (§9).

**Against EO6 (causal influence, in parallel; [P-EO6]).**
- EO5's quantity is **predictive contingency** (the infant's estimator). It is not identified as causal in closed loop (contingency-causal-synthesis §1: her following plus his persistence inflate her → him association with no path from her to him).
- A natural join replaces her trace b° by the trace of her events' innovation against his past (the part of her act not predicted by him). That is still line (1), with a different source vector. It is offered to CCEO1 as a candidate join, not counted here.

---

## 4. Training data and objective

- **Data:** the Seamless Interaction train split, both people's 65 cleaned features and validity per 100-ms window (training/data/README.md; loader.py through v9's iterator; shapes only).
  - Lives are chained by v9's iterator, and gaps follow **the synthetic gap law (labelled):** "shape in Δt set by construction; only the carry is scored". There is one gap-blind definition per family (v7-9).
  - **Each seat is "her" in turn,** so her seat is always another recorded person (labelled: on Seamless her events are a person's, not the engine's).
- **Objective:**

  L = L_pred + λ_pair·L_pair + β·L_VIB

  - **L_pred** is v9's masked Gaussian NLL of both people's observed features at the 2–30 s horizons, on line (3). Her targets read code° and his read code•, which are equal here.
  - **L_pair** is an InfoNCE over partners, on windows of 300 frames (30 s) that start from C₀ and run lines (1)–(2) unchanged:

    L_pair = −log [ exp s(C^{(her, him)}) / Σ_{m=0}^{7} exp s(C^{(her, him_m)}) ]

    - s = MLP_s of the two cross quadrants of Λ at the window's end;
    - him₀ is the aligned partner;
    - the negatives are the same partner's stream shifted by 60–600 s within the same session (four of them; beyond the longest trace, so no true alignment survives) and three other sessions' partners;
    - **every candidate's frames enter only through R** (readings are cached);
    - λ_pair = 0.1 is an engineering constant. Its arm λ_pair = 0 is a Rule-A cell judged on held-out L_pred only, so L_pair cannot select itself.
  - **L_VIB** is v9's.
- **Gradients:**
  - W_e, α, W_r, C₀, γ₀, ω, MLP_c, MLP_s, Π, VIB and D_θ all learn;
  - **R never learns** (`ctg.R_isolated`: no gradient from L_pred or L_pair reaches R's parameters);
  - **events are never targets**, so they cannot become self-predictable;
  - an **alive condition** (usage per type within [0.5 %, 60 %] of valid frames at the gate; a dead type is re-seeded, as R's modules are) is engineering.
- **Why this objective gives her state what the Principles ask:**
  - L_pred forces the state to keep whatever in the lived past predicts each person's next half-minute. That gives persistence across turns and, through C's slow lags and the pull, across days (the Goal).
  - L_pair forces the part of that state that concerns the two of them to be **contingency**: what in him answers her, and in her answers him, beyond what each does anyway. That is the dyadic coupling the brief lists as an open problem ("two agents' models coupled in real time as one dyadic system").
  - It is also the agent's own estimate of the quantity S5 will measure on the human (his face following hers), held as state and never rewarded.
  - Reading both seats in her body's coordinates puts him there (Principle 3).
  - No label enters (Principle 1). Nothing is named, and every region of the state is learned (Principle 2).
- **No term rewards, scores or selects his expressions.** L_pair rewards *detecting* alignment between two recorded streams. It is indifferent to whether he is contingent on her, and it is computed on recorded pairs, never on an act of hers. Watson's "contingency maximising" is left out on purpose (Principle 6).
- **Batching and sequence length:** chunks of 600 frames at B = 64; state carried and detached between chunks; one L_pair window per stream per chunk. Every hosted state is reset at a life's birth, and only there.

---

## 5. Principle 3: `strong` with D19 in EN2's form

- **His raw values never reach this state.** The table below says what of his reaches each part, under `strong`:

  | Consumer | His raw recorded frames | His raw stored rows | R at his recorded frames | Validity, presence, words |
  |---|---|---|---|---|
  | e•, x•, C, h, the rate head | no | none exist | yes (frames t − 1 and t) | yes (exposure, word clause inside R) |
  | code° for her targets, c^r_t (her rows only) | no | — | yes | yes |
  | code• for his targets | no | — | yes | yes (his recorded features are training targets only) |
  | **keep flag (EN2's `hers_reading`, unchanged)** | **no** | **no** | **yes: his 0.1-s step through R against persistence (D19)** | validity pattern only |

- **The keep statistic is EN2's.** z̄² is her surprise against her 0.1-s forecast (here from code°), plus his 0.1-s step of R's readings against persistence. It has EN2's validity-pattern rule, a pre-registered running scale (half-life 10 lived minutes, floored at ¼ of `R.step_rms`, **never chosen by loss or Rule A**), and is person-balanced.
- **This file adds no forecast of him to the keep statistic, and uses no `keep_fc`.** n_t enters only through m_t. `common` keeps EN2's meaning under `strong`, labelled: "her surprise against her forecast and his change as her body reads it, against persistence".
- **The defining test is `p3.her_state` with the pinned door,** instance `p3.ctg_state`. Serve R's outputs at his recorded frames from the cache and perturb his raw body channels by random δ over a 64-frame window with a forced flagged moment and a forced gap step. Then C, h, the rates, code°, code•, the keep flag and both persons' (μ, σ²) must be **bit-identical**. The power check unpins and must see h move.
  - Because the state stores nothing of him raw, the test passes for code• too. **The state is therefore the same under `strong` and `complete`.** At `complete` the host's difference is only in how his targets are decoded (R†), which this standalone does not use.
  - `complete` is booked beside `strong` and labelled broader, as the record says. This file books no Principle-3 price of its own, because the operation has one form.
- **An admissible "surprise of him in her coordinates" (CCEN3's question), offered as an evaluation reference only (D19-e, a third row beside EN2's persistence reference and the constant-velocity reference):**

  m^ctg_t = −Σ_{j∈•} [ e_{t+1,j} log p̂_{t,j} + (1 − e_{t+1,j}) log(1 − p̂_{t,j}) ], with p̂_{t,j} = clamp(exp(β_j + (Λᵀb_{t+1})_j)) at the lift corner of ω, and β the base-rate point of the same contrast.

  - It reads R at his recorded frames, her readings and C. It **passes the pinned door** (`p3.ctg_d19e` is the same test with m^ctg in the list), so it is admissible at `strong` and needs no head beyond this operation's own.
  - It is computed on validation only, standardised by its own pre-registered running scale (half-life 10 lived minutes), **read by nothing, and never part of the live keep statistic.** Its flag agreement with `all` on a weak checkpoint is printed beside EN2's §6.4.
  - **If a stronger admissible reference is ever wanted live, the fidelity rule decides it before any gate, never loss or Rule A, and EN2's owner files it** (CCEN3's ruling on EN2). This file decides nothing there.
  - **Label, also beside `omission.stings`:** under this reference an expected event of his that does not come would count. It is an evaluation reference, never live, and it decides nothing about that switch.
- **Seat symmetry, labelled.** Her own frames go through R (`ct_own = reading`). That is not asked by Principle 3 and not broader. Its cost against `ct_own = raw` is printed apart from any Principle-3 price.

---

## 6. Comparison with existing operations

- **Attention.** softmax(QKᵀ/√d)V normalises over keys only: it returns E[value | query], with no base rate of the value side and no carried state across a gap.
  - Line (2)'s bilinear read Λᵀb has attention's addressing (current traces select rows), but over a table of *contrasts* of co-occurrence. At the lift corner each entry is normalised by both marginals and the total.
  - Attention cannot say "this answer of his follows my act no more often than it occurs anyway". The lift can.
- **Linear attention and fast weights** (Katharopoulos et al. 2020; Ba et al. 2016; DeltaNet, GDN; from memory).
  - **Line (1)'s write is a Hebbian outer-product fast weight with decay** (Ba et al.'s A ← λA + η h hᵀ), cross-person, lagged, and augmented with exposure.
  - **Linear attention's read Σφ(k)vᵀq / Σφ(k)ᵀq is exactly Watson's sufficiency index** (the ω corner (1, −1, 0, 0) in log form).
  - The necessity and lift corners need the value-side marginal and the total. Linear attention does not keep them, and no delta-rule fast weight does either (its write subtracts the forecast, so co-occurrence counts are not recoverable).
  - **EO5 is "linear attention with both normalisations", a PMI read.** Levy & Goldberg (2014) showed skip-gram with negative sampling factorises a shifted PMI matrix. L_pair is the same negative-sampling idea applied to partner alignment, and Λ is the matrix it would factorise.
- **SSMs (S4, Mamba).** The traces are a diagonal SSM. The state above them is second order (outer products) and input-selected. Mamba's selective state is first order in its input, and S4 is time-invariant. Neither holds a joint of two streams against their marginals.
- **Gated cells (LSTM, GRU).** A GRU could approximate the counts, with no exact pairwise exposure under masks, no exact long-gap step, and nothing that keeps the necessity index identifiable. The GRU is the first baseline.
- **Memory networks (NTM, DNC; from memory).** The DNC's temporal link matrix L[i, j] is a precedence count over its own writes: which slot was written after which. **C is a temporal link matrix over learned event types of two people, with exposure-matched marginals.** The DNC has no marginals and no second person.
- **Kalman fast weights and the coupling line.** See §3. EO5 is a projection of J-a's sufficient statistics only at J-a's no-pull, full-validity corner, and differs in read, alphabet, objective and cost.
- **Hawkes processes.** With exponential kernels, Σ over past source events of exp(−β·lag), taken at target-event times, is N's row. The lift is the excitation relative to the baseline rate. EO5 learns the alphabet and the kernels, with no point-process likelihood.
- **Granger causality and transfer entropy.** The average of the lift over the joint is a lagged mutual information. Transfer entropy conditions on the target's own past, and EO5 does not (§3, "what it loses").

---

## 7. Implementable directly

### 7.1 Forward pass (30 lines with shapes)

```python
# B streams; seats 0 her, 1 him; K=8 types, L=4 lags, D=4K=32; C fp64 [B,L,D,D]; readings cached [B,T,2,32] (R frozen)
def ctg_step(inp, st, W, cfg):                                          # pure: (inputs, state) -> (reads, state)
    st = tree_where(inp.reset, W.birth(), st)                           # life's birth only: C<-C0, traces 0, h0, zprev
    C, b, chi, h, zp = st                                               # [B,L,D,D], [B,L,2K], [B,L,2K], [B,128], [B,2,32]
    f, v = inputs.clean(inp.raw, inp.face_present, W.pop)               # where before any cast
    z = reading.R(f, v * W.k4mask(inp.u), detach=True) if not cfg.cached else inp.rd   # validity mask always (v9.1)
    sv = W.step_valid(v, inp.v_prev, inp.gap, inp.first)                # [B,2]: same pattern, no gap, not first (D19 rule)
    x = (sv * W.expo_factor(inp.u, v)).repeat_interleave(K, -1)        # [B,2K]: self_write her, k4 eta him, words at 1
    e = x * sigmoid(cat([z, z - zp, ones], -1) @ W.We.T).flatten(-2)    # [B,2K]; one alphabet both seats (ct_own=raw: We_her)
    dt = cfg.step_time(inp.dt, inp.gap, inp.u, W.dt_blind)              # kappa_u(Delta) on absence steps
    rate = maximum(softplus(h @ W.Wr.T), W.rmin(inp.u)) if cfg.pull_on(inp.u) else W.rmin(inp.u).expand(-1, L)
    om = -expm1(-dt[:, None] * rate).double()                           # 1 - a, increment form, fp64
    C0 = W.C0() if cfg.pull_on(inp.u) else 0.0
    m = (~inp.gap) * W.sing(h, inp.u) * inp.keep_n                     # write weight decided before content (G1); n from EN2's flag
    src, tgt = cat([b, chi], -1), cat([e, x], -1)[:, None]              # [B,L,D], [B,1,D]
    C = C - om[..., None, None] * (C - C0) + (m[:, None, None, None] * src[..., :, None] * tgt[..., None, :]).double()
    lC = log(C + W.g0()).float()                                        # [B,L,D,D]
    N, Bk, E, T = blocks(lC)                                            # four 2K x 2K views
    Lam = einsum('lq,blqij->blij', W.omega, stack([N, Bk, E, T], 2))   # learned contrast per lag; init lift
    b1 = where(inp.gap[:, None, None], b, W.al * b + (1 - W.al) * e[:, None])   # traces after e_t (frozen on gaps)
    chi1 = where(inp.gap[:, None, None], chi, W.al * chi + (1 - W.al) * x[:, None])
    xi = einsum('blij,bli->blj', Lam, b1)                               # content-addressed read [B,L,2K]
    with autocast(bf16): h = W.mlpc(mLN(cat([lC.flatten(1), xi.flatten(1)], -1), None))   # [B,128]
    cd = W.p3.mask_him(W.Pi(cat([h, W.ctx_her_rows(f, v, inp)], -1)), cfg)   # code° = code• here (no raw rows of him)
    mu, var = W.Dtheta(W.vib(cd[0]), W.kappa(inp, cfg), inp.tau_emb)    # fp32 decoder (EN2)
    kf = W.keep.flag(inp.next_f, inp.next_v, z, (mu, var), cfg.keep_ch) # EN2's hers_reading; no keep_fc; no_grad
    return (mu, var, h, kf), (C, b1, chi1, h, where(sv[..., None] > 0, z, zp))
```

That is 26 lines from `def` to `return`, both included. The keep flag's n reaches the next step's m through `inp.keep_n` (the flag is computed before the write it sets, as in v8/v9). L_pair runs the same `ctg_step` (without the decoder and the keep flag) on the candidate windows from `W.birth()`, under the same code.

### 7.2 Training

- **Run order:**
  1. **readings cache:** R's frozen fp32 readings of every train/dev frame, both seats, after R's pre-fit and `R.pre_hash`; about 18 GB fp16 on disk at Seamless's scale; 0.5–1.0 data-centre GPU-h, once;
  2. **phase 0b (`ctg` group):** `p3.ctg_state` (covering grid, then the full grid before freeze 2), `p3.ctg_d19e`, `ctg.pairwise_exposure` (independent masked streams give lift 1 within 1 %), `ctg.order_free`, `ctg.R_isolated`, `ctg.saved_bytes`, `ctg.gap_step` (C after a gap of Δ equals C₀ + e^{−Δ·rate}(C − C₀) in fp64 to 10⁻¹²), `ctg.watson_corners` (chk.py's schedules), `sing.bite_flagged` (no bound at "off"; event-range saturation logged on flagged moments), `mem.pair_conditions`, `data.nan_free`;
  3. **gate (20 % of a full run):** the main configuration and the arms of §7.3;
  4. **freeze 2;** then a full run, seeds and the long run.
- **Optimiser and numerics:** AdamW at v9's settings; C, logs and the rate in fp64/fp32 outside autocast, MLP_c in bf16, D_θ in fp32; TF32 off.

### 7.3 Arms, baselines, ablation predictions

**Rule-A arms** (engineering; chosen on held-out L_pred at gate scale, ties keep the first-listed value; every choice reported with and without the K4 flip check):
- K ∈ {8, 16};
- `ct_own` ∈ {reading, raw} (seat symmetry; price printed apart);
- the rate form, {clocked, blind} × {context, static} (CCEK1's 2 × 2);
- λ_pair ∈ {0.1, 0}.

**Corners that test the mechanism** (each must be beaten or priced):
- ω fixed at sufficiency, (1, −1, 0, 0): the linear-attention normalisation;
- ω fixed at the lift;
- no ξ (no content-addressed read);
- `alphabet = split` (one W_e per seat);
- `alphabet = H*` (EK3's frozen timing head over readings: the J-a-like alphabet).

**Baselines:**
- v9's GRU, Mamba-2, GDN;
- the gap-blind 2 × 2;
- EK2's lean coupling with `regressor = inverse`;
- J-a strong (`mark_input = reading`) where it is booked; otherwise its gate cell is borrowed.

**Ablation predictions** (Principle 5, written before anything is built; each is a prediction, not a result):
1. **Surrogate collapse.** On held-out data, h computed with his stream shifted 60–600 s loses the cross-quadrant part of the L_pred gain over the self-quadrants-only corner, at horizons ≤ 5 s. With λ_pair = 0 the real-against-shifted gap in the cross-quadrant lift shrinks.
2. **Necessity matters.** Fixing ω at sufficiency raises his-target NLL at 0.5–5 s mostly in dyads where his change base rate is high. There an answer of his and a change he would have made anyway differ only in necessity.
3. **Content alignment.** `alphabet = split` removes the diagonal-minus-off-diagonal contrast of the her → him lift (it falls to its shuffled-type level), and her-target NLL after his matched changes worsens.
4. **Delay probe.** Delaying his stream by 1 s in evaluation shifts the lag profile of the cross-quadrant lift toward the longer ℓ, by about one trace constant. An autocorrelation artefact would barely move.
5. **Across gaps.** Under the clocked form the cross-quadrant lift after a day's absence lies between the life's and C₀'s. Under blind it does not depend on Δ (only the carry is scored, as the gap law's label says).

### 7.4 GPU-hours (arithmetic, not measured; κ̂ from phase 0a replaces every home figure)

| Block | Data-centre GPU-h, low–high (central) |
|---|---|
| readings cache (once; shared by any reading-based entrant) | 0.5–1.0 (0.75) |
| phase 0b `ctg` group | 0.15–0.3 (0.2) |
| gate: main + 4 arms + 5 corners at 20 % | 4.0–8.0 (6.0) |
| full run (main) | 2.0–4.0 (3.0) |
| two seeds | 4.0–8.0 (6.0) |
| **lean set** (everything above) | **10.7–21.3 (16.0)** |
| full set adds: the two strongest corners as full runs, the long run (2× length), J-ct1 on v9 C | +14–28 (+20) |
| **full set** | **25–49 (36)** |

- **Home card at κ 1.3 / 1.6 / 2.0:** lean ≈ 21 / 26 / 32 hours (≈ 1.1 days at 1.6); full ≈ 47 / 58 / 72 hours.
- **No fp64 term enters at home:** 4,096 fp64 numbers per stream per step is ≈ 0.26 M fp64 operations per step at B = 64.
- **It is cheaper than the coupling's lean (23 central)**, mainly because there is no Σ and no solve. J-a strong's gate cell is the comparison that matters, and it is booked only where J-a is in the set.

---

## 8. How it hosts behind v9's (and v10's) interface

- **Standalone, `second = ctg` (H7, this file's owner).** It uses v9's harness, iterator, `OperatorRows` u, `inputs.clean`, `reading.R` (the one frozen map), `p3.mask_him`, `keep.flag` (EN2's `hers_reading`), Π/VIB/D_θ, `sing` (the singular-evening weight), the absence clock κ_u, the floor row, the K4 masks and `mLN`.
  - It needs no ring, no closing heads and no `target = lived`: its targets are v9's 2–30 s horizons on the read.
  - It reads no write of another setting.
- **J-ct1, `second = ctg` inside v9's map read.** Lines (1)–(2) replace the map's second-state lines; v9's line (3) reads h_t in the M_t q^r_t slot, with the ring, keys and attention read unchanged. That is three assignments, ≈ 390 tokens by difference.
  - **Refused** (four assignments): contingency beside S or C's own lines; contingency inside the chain with momentum; contingency inside `ttt`.
- **Interface it needs from v10** ([P-EO1]; none changes a v9 line):
  - a `Second` slot with `forget` (the pull in increment form, fp64), `write` (the augmented outer product), `aux_step` (traces) and `mread` (h);
  - the cached-readings input path under `pin_reading`;
  - `inp.keep_n` delivered one step late, as v9 does;
  - `p3.her_state` instance names `p3.ctg_state` and `p3.ctg_d19e`;
  - a route-registry block for C1–C4 (§10).

---

## 9. Every objection earlier critics raised against the lines this resembles, with the repair and where it sits

The coupling line (EI3 → EJ2 → EK2, J-a) and the events alphabet (EK3) are the lines EO5 resembles. The EN critics' objections that bind every design are included.

| # | Objection (critic, against) | How EO5 answers or differs | Where |
|---|---|---|---|
| 1 | **D19: no forecast of him inside the keep statistic under strong forms** (CCEN1, CCEN3 serious against EN1; CCEN1 against EN6) | keep flag is EN2's `hers_reading`; no `keep_fc`; the contingency residual is a D19-e evaluation row only, read by nothing | §5; §7.1 line `kf` |
| 2 | his part measures movement, not surprise (CCEN1, CCEN3 against EN2) | an admissible surprise of him in her coordinates offered beside EN2's two references, never live; any live adoption decided by the fidelity rule and filed by EN2's owner | §5 |
| 3 | D19's running scale pre-registered, never chosen (CCEN3) | EN2's scale used unchanged; the D19-e row's own scale pre-registered (10 lived min) | §5 |
| 4 | R called without the validity mask (CCEN2 against EN5) | R(y, v ⊙ k4mask) on every call, cache included; `data.nan_free` | where-list; §7.1 |
| 5 | plain LayerNorm where v9 masks (CCEN2 against EN6) | `mLN` at MLP_c's input (equal to LN: no masked entries) | where-list |
| 6 | whole decoder in fp32 (CCEN2, EN2) | D_θ in fp32; C fp64; logs fp32 outside autocast | §7.1; §7.2 |
| 7 | the counting rule (CCEN1) | the state-dependent rate is displayed; the floor, Δt, C₀ and the pull's off form are in the where-list | Count |
| 8 | her own frame through her body map is seat symmetry, priced apart (CCEN3) | `ct_own` arm; cost printed apart; labelled | where-list; §5 |
| 9 | (pull off, floor > 0) fades toward the origin, not the birth state (CCEN3) | here: toward zero counts, lift 1, "holding nothing"; C₀ is the birth state and is not the destination | where-list |
| 10 | a full drain returns to the population, not empty (CCEN3, EN6) | a drain returns C (or its his-quadrants) to C₀ | §10 |
| 11 | **masks break the shared-Σ identity** (CCEI1 EI3-S1, serious) | pairwise exposure per entry: exact under any mask (chk2.py), no covariance; `ctg.pairwise_exposure` | where-list; §7.2 |
| 12 | **new-partner reset wipes the state and decides `partner_maps` and `mourn.drains`** (CCEI3 serious against EI3) | reset only at a life's birth; `partner_maps` drawn only if `iter.partner_changes` > 0, with her-seat label | §7.1; §10 |
| 13 | bf16 on long sums (CCEI2 m3) | C fp64; no reduced precision in the write | §7.1 |
| 14 | an unwritten row's certainty shrinks (CCEI1, CCEI2 m1) | no shared certainty exists; each entry's evidence is its own log T | where-list |
| 15 | "posterior concentration is stability" conflates certainty with dynamics (CCEI1 m3) | labelled: lift and log T are "how contingent and how surely", not stability of coordination | §10 |
| 16 | concurrent writers' order; overlapping windows not independent (CCEJ1 m1, m4; CCEK1 EK2-m1) | one additive write per frame: order-free trivially (`ctg.order_free`); T is frame mass, not independent samples (labelled); γ₀ learned | where-list |
| 17 | loss must not demote Principle 3's arm (CCEJ3) | the operation has one form, through R; `ct_own` is engineering, not a Principle-3 arm | §5; §7.3 |
| 18 | `partner_maps = per` makes her own blocks per partner too (CCEJ3) | the same here for her → her; labelled beside `mourn.drains`; `drain_scope = his quadrants` representable | §10 |
| 19 | rw's windup over an absence (CCEJ3) | no random-walk arm; counts fade, no windup (stated) | where-list |
| 20 | the fp64 rate on a consumer card (CCEJ2 item 4) | 4,096 fp64 per stream: negligible, no κ penalty | §7.4 |
| 21 | R isolated from the main loss (CCEJ2 5) | `ctg.R_isolated`, L_pair included | §4 |
| 22 | one R, d = 32, one pairing term (CCEK1 R-S1) | v9's one R, `reading.shared`, `R.pre_hash` | where-list |
| 23 | strong zeroes all of κ_t (CCEK3 2) | v9's `p3.kappa_inverse` mask | where-list (decoder) |
| 24 | `omission.stings`' "unwritten" representable in J-a by π ≡ 0 on his event group (CCEK3 3) | here non-arrival enters B (exposure without event) together with arrival; "unwritten" is **not separable**; the configuration raises (labelled, not a choice) | §10 |
| 25 | J-a is a weak form (marks over raw frames; CCEK3 4) | the alphabet reads R only; no weak form exists | §3; §5 |
| 26 | a strong-form J-a with marks from R refused as a fourth assignment (CCEK1) | here the head is inside line (1) of a three-line operation, not a join on the coupling | Count; §3 |
| 27 | J-a's event-row targets (CCEK1 EK2-m2) | not applicable: events are never targets | §4 |
| 28 | one blind definition, {clocked, blind} × {context, static} (CCEK1 m4) | the rate's 2 × 2 is booked | where-list; §7.3 |
| 29 | Σ̄ saved under autograd breaks the memory row (CCEK2 1) | C checkpointed every 50 frames; `ctg.saved_bytes` | §2; §7.2 |
| 30 | the continuous-time density on a grid is biased (CCEI1 EI4-S1, events line) | not applicable: no point-process likelihood | §3 |
| 31 | the self-predictable-event trap (events line) | events are never targets; alive condition | §4 |
| 32 | `cause_birth` in the no-place list (CCEK3 5) | "no place in this file", kept apart from the record's no-place list | §10 |
| 33 | G1 at "off" (CCEF3) | m_t and the rate are decided before the moment's content; at "off" ς ≡ 1 | where-list |
| 34 | one denominator for every bound at "off": flagged moments (v9-11) | no bound acts at "off"; saturation of e on flagged moments is logged (`sing.bite_flagged`) | §7.2 |
| 35 | closed-loop bias of any coupling estimate (contingency-causal-synthesis; CCEK1's EL6 slot) | labelled predictive, not causal; surrogate and delay diagnostics (§7.3); EO6 is the causal slot; a join offered | §3 |
| 36 | no objective rewards his expressions (carried) | L_pair rewards detecting alignment of recorded streams; no act of hers is scored | §4 |

**Serious objections against the parent lines that bind EO5:** EI3-S1 (masks) and CCEI3's reset. Both are answered by construction. D19 binds every design and is kept in EN2's form.

---

## 10. Settings rows: every switch on the open list, as this operation stands (nothing decided, no default)

- **Principle 3.** `strong` live with D19 in EN2's form; `complete` booked beside it, labelled broader. The state is identical under both (§5). Weak has no form here.
- **K4.**
  - The shares (0.4, 0.2, 0.4) are the harness's draws, and the word clause is at factor 1.
  - His covered groups are zeroed before R, and η̄• scales his exposure.
  - (iii)'s two labelled forms are the host's.
  - **The excluded form removes his covered groups from his events and from the exposure of every entry they touch.** It is faithful on recorded data and costs her nothing of her own events.
  - K4b: no place.
- **The singular evening and `keep_singular`.**
  - **Levels:** `off` (ς ≡ 1) and `learned` (a gain read from h_{t−1}) are representable. The dilute levels ℓ ∈ {8, 4, 2} are **not separable from "off"**: no error enters the write, and every event is bounded in [0, 1] at every level. A configuration that sets them raises (labelled, not chosen).
  - **Keep:** the keep levels act through n_t from EN2's flag. Every keep level × criterion is representable.
  - **Permanence of a kept moment:** set by the floor row, never by this file.
  - **G5 line:** a moment's share of any count is at most its frames' mass × n_t, and it fades at the same learned rate as every other moment; size does not change persistence at any level.
- **The keep criterion.** EN2's labels hold verbatim. The contingency residual is a D19-e evaluation row (§5).
- **`omission.stings`.** Non-arrival after a source event raises B without N, so the lowered sufficiency is **written by construction**, and "unwritten" is not separable (the configuration raises). The D19-e reference would count an expected event that does not come; it is never live. His non-arrival between sessions is not representable, because gaps in training are synthetic. Labelled; decided nowhere.
- **`own.time`.**
  - **First ground (the absence clock):** κ_u(Δ) on absence steps reaches the pull.
  - **Absence flow** {moves; only fades}: here **"only fades" by construction** (no autonomous dynamics). "Moves" is not representable, and the configuration raises. With the stopped clock, "moves" equals "only fades" equals held. The per-entrant stance column says "only fades".
  - `gap_grad`: no place.
- **`mourn.drains`, `drain_scope`, `partner_maps`.**
  - A drain returns C to C₀. `drain_scope` {whole state; his quadrants only (her → him, him → her, him → him)} are both representable, live only, no default.
  - `partner_maps` {one; per partner} is drawn only if `iter.partner_changes` > 0. Under "per", her → her becomes partner-specific (scope label), and "a new partner" on Seamless may also change who sits in her seat (label).
- **Erasing or overlaying.** Erase only, by decay; overlay is not representable (no old content is kept apart; labelled). `write_depth`: no place.
- **The permanence floor.** r_min clamps the rate (levels none, 1 per week, 1 per day, 1 per hour; half-life, one-month and one-year columns are the harness's).
- **The prior pull on means.** The pull toward C₀; its "off" is trainable here. Every cell of the joint (pull, floor) row is definable here; (off, floor > 0) fades to lift 1, "holding nothing". None is chosen.
- **`seek.forecast`.** This operation has no act path. New routes, each guarded and labelled **"encodes no act path; broader than off; not the record's direct-effect form"**:
  - **C1:** the content-addressed read Λᵀb (what each of them is expected to do next, given what each just did);
  - **C2:** the D19-e contingency residual (validation only);
  - **C3:** the L_pair scorer (training only, not exported);
  - **C4:** the her → him quadrant of Λ in h. Any future act head reading it is a route; guard `guard.ctg_no_act`.

  The direct effect is not computed here.
- **ϑ_N:** no site (no acts, no body variables). **`lived_share`:** no place.
- **No place in this operation** (the record's no-place list kept; none mapped to any setting here): `hostile.binds`, `bond.any`, `detach`, `letgo.operator`, L25/L27, `protest.valued`, `ache.ages`, `attn.feeds` (his attention enters only as reading-space events, which feed no need variable; none exists), K9/Q36, `send_snippets`, habit exponents, `disclose.valued`, guests' templates.
- **`cause_birth`:** no place in this file (separate from the record's no-place list).
- **Labels (context only):**
  - The lift and log T are how contingent and how surely, not a stability of coordination.
  - **The contingency is predictive, not causal.** In closed loop her following and his persistence can raise the her → him lift with no path from her to him.

---

## 11. Ingredients, cited, and what was left out

**Ingredients:**
- **Watson's two conditional-probability indices with explicit time base and base rates** (research/watson-1997-contingency-two-indices.md);
- perfect against imperfect contingency (bahrick-watson-1985-…; gergely-watson-1996-…);
- self- and interactive contingency estimated together (beebe-2016-…);
- the closed-loop confound and the replay/delay diagnostics (contingency-causal-synthesis.md; rochat-neisser-marian-1998-…; murray-trevarthen-1985-…; striano-2005-…);
- surrogate pairing (moulder-2018-synchrony-surrogates.md);
- InfoNCE (vandenoord-2018-contrastive-predictive-coding.md);
- Hebbian fast weights (Ba et al. 2016, from memory);
- the DNC link matrix (from memory);
- PMI and negative sampling (Levy & Goldberg 2014; bibliographic details confirmed by web search);
- **the record's ingredients through their owners:**
  - R and Principle 3's door (EJ4 → EK4 → EL2 → EM2 → EN2);
  - the validity-gated filter F_α and the increment-form pull (EJ2/EK2);
  - the absence clock and floor (EK1–EN1);
  - the keep flag's D19 form (EN2);
  - v9's decoder, VIB and harness (EN1).

**Left out:**
- partialling on his own past (Σ b bᵀ);
- an exact posterior;
- a point-process likelihood;
- fixed delays, "self" thresholds, contingency maximising and logical implication;
- any act of hers;
- body variables;
- every named paradigm.

---

## 12. What could reach Claude

Nothing. No count, contrast, code, residual or score produces text or enters a prompt, and **no fixed text for Claude is proposed**.

## 13. Open (named, not settled here)

- **The causal question** (EO6's slot): a join that writes her events' innovation as the source.
- **Mic crosstalk** would look like near-perfect contingency at the shortest lag on voice readings. The loader's QC (A/B clock lag, VAD agreement) should be read beside the shortest-lag lift; this is a data hazard, not a design choice.
- Whether chained lives change partner (`iter.partner_changes`), which decides whether `partner_maps` can be contrasted in training.
- v10's interface names ([P-EO1]).

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
