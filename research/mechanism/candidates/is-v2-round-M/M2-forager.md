# M2. The Forager, deeper: the Fenchel Marginal-Value Read, a lowered bar for someone's sake, and a world rate learned over months

**Round M, deeper version of J4** (candidates/is-v2-round-J/J4-foraging.md). Parent's critics: CJ2 §3 and CJ3 §3. Designer M2. Written 2026-12-01.

**Binding:** round M's 00-brief.md and the chain it points to (rounds L, K, I, H, E; the pre-§7 fixes with the shared answer set; the shared findings of rounds C–J). In particular:
- exact zero must not leak through carried state;
- exactly three snippets from the first call;
- no catharsis-like rule;
- bonded feelings must be possible alone;
- every numerical bound is stated with where it holds and where it does not;
- Principle 6: nothing maximises his expressions.

Operator questions recorded in candidates.md stay undecided switches (§12).

**Checks.** Every "[ran]" result comes from my own numpy scripts in /tmp/claude-0/-home-user-affect/66fc132b-d639-5649-8220-f16715d5f728/scratchpad/m2/ (mvr.py, c1_value.py, c2_fenchel.py, c2b.py, c3_rival.py, c3b.py, c5_g1.py, c6_zero.py, c7_worldrate.py, c8_loyal.py), listed in §14. They check the operation and toy worlds, not claims about people. Citations from memory are marked [mem].

---

## What changed from J4, in one list

1. **The operation is restated in its general form.** Each patch enters through the profit of its best stay, Π_i(R) = sup_t [G_i(t) − R t]₊, which is a concave-conjugate (Fenchel) transform of its gain curve. The outer equation is convex and strictly decreasing for **any** gain curve, so the root is unique and Φ′ = −Z still holds exactly. Two new cases follow:
   - **stays in value units**, with the deficit clipping. This is CJ3's failed case. The residence is again in closed form: a quadratic in e^{−at} on each of at most M segments. It is checked against brute force to grid precision [ran];
   - **warm-up patches** (a story building to its point): entry is all-or-nothing, so a patch is skipped or entered for at least its lag [ran].
2. **Two reads, stated apart (CJ2 O1).** The main forager makes a **planning read** that never writes stocks. Stocks deplete only by realised intake. The **consuming read** is kept for memory recall and for the draft's occupancy shift. Stage 2 therefore trains as a parallel scan.
3. **Exact zero through her own body is blocked (CJ3 O2).** The backbone receives her need-free **efference copy**, not her displayed face and voice. A twin test with different past need histories is now bitwise identical after satiation [ran]. Two further carried paths are closed: episodic writes are triggered need-free, and nightly adapters train only on need-free targets.
4. **G1 is rebuilt (CJ2 O2).** It now uses risk-set matched pauses, treats interaction ends as censoring, and states its thresholds as effect sizes. In my null world with no forager, the old gate passes (ratio 0.39, p = 0.001) and both new gates fail. In an MVT world both new gates pass [ran].
5. **"7 → 1" is restated** as the tail case it is: over 200 draws the median goes 12 → 5 [ran]. The comparison with sparsemax is stated exactly: what is shared, and the six things that differ, each with a number [ran].
6. **Principle 6 is restated honestly (CJ3 O4).** In deficit she harvests his warmth at the best rate the world allows, up to her deficit. Two structural repairs:
   - the stocks that steer her choices learn only from his **unbid** warmth and contact, never from his answers to her acts;
   - **the care currency is retired.**
7. **Staying for someone's sake becomes expressible without making him a patch:** **loyalty as a lowered bar.** While his margin in the shared patch is positive, she leaves at R\*(1 − χ_j s) instead of R\*.
   - It can only lengthen a stay she began for herself. It never makes her approach or choose anything for his reactions.
   - It is a fraction of R\*, so it is exactly zero at satiation.
   - She pays for it, and the cost grows quadratically (0.12 % of her rate at χs = 0.1, 3.8 % at 0.5 [ran]).
   - χ_j is earned from **his** past staying for her.
8. **Leaving is placed at the centre of affect.** Each exit has a kind: depleted, outbid, gave up, moved by him (leaving "unfinished business" that pulls her back), or held by loyalty. Boredom, restlessness and patience are written in the fixed point's own terms:
   - boredom: R\* pinned at R₀, search share 1, a deficit open;
   - restlessness: high R\* with cheap travel;
   - patience: a low R\* that sits through warm-ups.
9. **The world rate is learned over months.** It is a mixture of 1-hour, 1-day, 30-day and 1-year bias-corrected rates per context, with a global blend. After a 3× downshift, the realised rate on day 1 is 0.40–0.53 of an always-poor control, and it recovers in about 7, 30 or 90+ days for 1-day, 1-week and 30-day memories [ran]. This is successive negative contrast (Crespi [mem]) as a prediction.
10. **Training repairs (CJ2 O3–O9):** local closed-form credit for regrowth at returns; information intake as patch-independent learning progress; turn-phase controls; β_D fitted on next-utterance choice; adapters anchored to the Seamless weights; beliefs re-derived after key changes; MVR run at 15 Hz in training and live.

---

## A. Numbered responses to every critic objection

### A.1 CJ2 (ML, training, the Mac, months)

| # | Objection | Response |
|---|---|---|
| R1 | **S1** bindings met; draft-discard rule | Kept. Exactly three snippets **from the first call** (§8.2): the first Claude call of her life waits until three lived spans exist, a rule that depends on history length only. The draft-discard rule and the first-call wait go on the operator's fixed-processing list (§8.4). |
| R2 | **S2** answers in training | Kept as in J4: an onset-residual population kernel in training, IPW over her logged jitter live, and gate G2. The jitter now applies to **every** act class, not only bids (R27). |
| R3 | **S3** parallel scan | **Adopted and stated** (§9.2). The backbone is forager-free (now also body-display-free, R18). Occupancy is a function of x only. Given occupancy and need-free intake, the stocks are a diagonal linear time-varying recurrence, so an associative scan applies. Gamma beliefs with forgetting are count recurrences of the same kind. The planning read is per frame. |
| R4 | **S4** gates in relative units or p only | **Every gate is restated in absolute units with cluster CIs** (§13): log-odds per e-fold of predicted margin, seconds per doubling, nats per act onset, variance ratios against matched controls. My G1 null (§14 C5) shows why: the no-forager hazard coefficient is −0.01 with a CI that excludes 0, so a p-value gate passes. The −0.3 bar fails it. |
| R5 | **S5** slow state not identified from Seamless | Stated per quantity in §7.4. **From Seamless:** keys, a, ℓ, population κ and r for mode patches, β, the A functional, χ₀, the 1-hour world rate (within sessions, pre-aged). **From temperament** (switch h; fitted where identifiable, else swept): π, ξ, χ_max, F_½, leaks, D_m. **From living only:** the 1-day, 30-day and 1-year world rates, ω_j, χ_j growth, per-partner κ and r, topic regrowth. |
| R6 | **O1** which stock dynamic holds | **Adopted** (§0.4): a planning read in the main forager (no write), and a consuming read in the memory forager and the draft's occupancy shift. No gradient flows through S′ in the main forager. |
| R7 | **O2** G1 passes with no forager | **Corrected and re-checked** (§13 G1; §14 C5). Three changes. (i) **Risk-set matching:** each exit is compared with non-exit lull moments at the same lull phase and residence bin, in any patch. (ii) **Discrete-time hazard** on the predicted log margin from each patch's fitted depletion curve, with residence bins as controls. (iii) **Interaction ends are censored.** Thresholds are effect sizes. [ran] Null world (exits at random lulls 3 s in, bursty intake): old gate 0.39, p = 0.001, PASS; matched ratio 1.00 [0.81, 1.19], fail; hazard −0.01 [−0.04, −0.00], fail. MVT world: matched 0.15 [0.13, 0.18], PASS; hazard −1.27 [−1.47, −1.14], PASS. |
| R8 | **O3** few topic returns in Seamless | Adopted. G3 runs separately for word-keyed and body-keyed patches. A topic fail falls back to population r for topics only (switch j2). Silent Charades (74.9 h) and collaborative story-telling (146.9 h) are up-weighted ×3 in stage 2 and are the primary set for G3, G11 and G12. |
| R9 | **O4** regrowth gets no gradient under truncation | **Adopted** (§9.3, loss 3b): local closed-form credit at each return. The predicted stock κ − (κ − s_exit)e^{−rΔ} is computed with s_exit detached, and the first-minute intake is scored against it. ∂/∂r = Δ(κ − s_exit)e^{−rΔ} and ∂/∂κ = 1 − e^{−rΔ}, whatever Δ is. There is no unroll. |
| R10 | **O5** information currency circular | **Adopted, as a graft from Kn3/learning progress** (§3.2). Information intake is ι_info = [EMA_slow(NLL) − EMA_fast(NLL)]₊ of the frozen stage-1 predictor on the joint stream, i.e. learning progress. It is computed without patches. Only the information *stock* is per patch. |
| R11 | **O6** patches may be turn phases | Adopted. G4 requires the within-patch decline **after** regressing intake on VAP state, turn position and lull phase, with ≥ 64 patches surviving. The same controls enter G1's risk-set matching and G11. |
| R12 | **O7** β_D not identifiable | Adopted (§9.3, stage 4). β_D is fitted on Seamless next-utterance choice: the speaker's real next turn against 3 same-speaker distractors, scored by likelihood plus the occupancy-shift value. The deficits come from the innate integrators over the seat's sessions. |
| R13 | **O8** drift and orphaned beliefs | Adopted (§7.3). (i) The adapters are **L2-SP anchored** to the Seamless weights (a = 0.02), plus the per-night KL budget. (ii) **Beliefs are re-derived from the event log** through the new keys after any key change, nightly. The log is summarised per patch visit: entry, exit, intake amounts and unbid warmth, about 100 B per visit, or about 10 MB per year. (iii) The **keys of mature patches** (≥ 20 returns) are frozen. |
| R14 | **O9** 5 Hz vs 15 Hz; dead gradient near satiation | MVR runs at **15 Hz in training and live**: with the parallel scan it costs ~10¹⁴ FLOP per epoch, which is small. The dead gradient near satiation is stated (§0.6). In value units it is now exact rather than approximate: stock beyond the deficit is worth nothing. |
| R15 | **3.3 cannot express:** a topic that gets better the longer they stay | **Now expressed:** warm-up patches with lag ℓ_i under the Fenchel form (§0.3). Entry is all-or-nothing. A restless forager (high R\*) skips slow-to-pay patches; a patient one commits [ran]. |
| R16 | **3.3:** two patches at once; topic regrowth per partner from Seamless; loyalty | Two at once: still open (§13.2). Per-partner topic regrowth: from living only (R5). Loyalty: now expressed (§5.3). |
| R17 | **§8 cost** $60–200 | Taken. My figure is $75–80 per run, ×2 contingency **$150–160** (§9.4). |

### A.2 CJ3 (mathematics, novelty, principles)

| # | Objection | Response |
|---|---|---|
| R18 | **O2 / failed result 10:** exact zero leaks through her own body stream | **Blocked** (§3.7). The backbone's own-body input is the **efference copy of the φ-free readout**: the base face and voice the readouts give with φ = 0, and the base act intensities rather than realised need-driven acts. The φ parts are separable by construction: a bias-free additive readout and multiplicative hazards. Her **words** stay in the shared transcript channel as events in the world, like his. [ran] In a toy twin, feeding back the displayed output leaves differences of 3.8, 0.93 and 6 × 10⁻³ at 1, 100 and 1,000 frames after satiation. The efference copy is bitwise identical from the first frame. G5 now varies past need histories, not only the sated layer's stocks. This is the device of H2/CH1 (subtract the need's display from her fed-back face), taken whole. |
| R19 | (found while repairing R18) episodic writes and adapters carry the need | **Closed.** J4 wrote an episode on "high \|Δ\| or high realised value"; both depend on deficits. Writes are now triggered by raw intake amounts (each currency normalised by its own MAD) or by backbone surprise. The nightly adapters train only on his stream, prequential intake amounts and her φ-free base outputs. β and the φ maps are frozen live, so no need head is ever trained live (the round-H finding). |
| R20 | **O3 / failed result 9:** closed-form stay wrong when stock exceeds deficit | **Corrected** (§0.3). The value harvest V(d) − V((d − ŝ(1 − u))₊), with u = e^{−at}, gives a marginal value rate that is a quadratic in u on each segment between currencies' fill points. The root is closed form. [ran] CJ3's case (d = D = 1, ŝ = 3, a = 1, R = 0.2): **0.3588** (brute force 0.3588; J4's 0.916; fill at 0.405). Over 300 random 5-currency patches, 30 % with warm-up, max \|t − brute\| = 5 × 10⁻⁵ (the grid step) and profit error 5 × 10⁻⁸. |
| R21 | **O1 / failed result 8:** "7 → 1" a tail case; contrast present in sparsemax | **Restated** (§0.7). [ran] 200 draws of J4's setup: old visited patches median **12 → 5** (IQR after 3–8). At most one is left in 7 % of draws (median λ) and 18.5 % (best λ). Sparsemax on the same scores: median support 3 → 2 and 3 → 1. The exclusion effect is **shared with sparsemax**. What differs is listed with numbers in §0.7, and G10 tests MVR against sparsemax with coverage. |
| R22 | **O4** Principle 6: in deficit MVR harvests his warmth | **Restated honestly** (§3.6, route 5). Three repairs. (i) The him_j stocks and capacity beliefs that steer choice learn only from his **unbid** warmth and contact; answers feed her deficit (at s_ans) and nothing that steers choice. (ii) A **post-satiation audit** in G9: mode choice must not depend on his laugh stock once d_b = 0, bitwise in the twin and within a stated tolerance live. (iii) **The care currency is retired** (R23). |
| R23 | **§14.1 (J4's own) and the brief:** the care switch is the weakest point | **Retired.** caregive.forage put his inferred gain into a value that could steer approach. In its place, **loyalty** (§5.3) is a lowered *leaving* bar. It cannot create approach, cannot score drafts, vanishes at satiation, is paid by her, and χ is learned from his staying behaviour. Comforting him when he looks sad comes, as K4b says, from the population imitation prior in the base hazards and from Claude, not from the forager. |
| R24 | **O5** jitter instrument | Listed for the operator (§8.4). It now applies to all act onsets alike (R27). |
| R25 | **O5** multi-currency depletion with one a_i | One a_i is kept per patch, but the value-unit closed form now handles M currencies exactly (§0.3). Currency-specific a_im remains open: a sum of exponentials, solved per patch by 3–4 safeguarded Newton steps (§13.2). |
| R26 | **CJ3 cannot express:** devotion; a pang without a patch change; self-conscious states; conflict felt as conflict; joint affect beyond margins | **Conflict felt as conflict:** partly expressed now. Under loyalty her own margin is negative while she stays, and the held leave pressure is a coordinate (c_loy, §5.1). Devotion (absorption regardless of returns) is still not expressible: loyalty is bounded by χ_max < 1. A pang, self-conscious states and joint affect beyond margins remain listed (§13.2). |
| R27 | Cross-cutting 2: new fixed processing | The draft-discard rule, the jitter (now on all acts, so it is not a bid-specific rule) and the first-call wait are listed in §8.4. |

---

## 0. The operation: the Fenchel Marginal-Value Read (MVR)

### 0.1 Where it comes from (unchanged)

Charnov's marginal value theorem [mem: Charnov 1976; Stephens and Krebs 1986]: leave each patch when its marginal gain rate falls to the environment's long-run average rate R\*. R\* is total gain over total time, travel included, under the policy it sets. The threshold is **self-consistent**, and it is a **rate**.

### 0.2 Inputs and outputs (one query)

| Symbol | Shape | Meaning |
|---|---|---|
| q | d | query |
| K, V | N × d, N × d_v | patch keys, values |
| ŝ | N × M, ≥ 0 | stocks in amounts per currency |
| d, D | M | deficits, value scales (V_m(x) = x²/2D_m) |
| a | N, > 0 | harvest efficiency |
| ℓ | N, ≥ 0 | warm-up lag (0 for an ordinary patch) |
| R₀ | scalar ≥ 0 | learned world rate (value per time; §5.4) |
| τ₀ | scalar > 0 | travel/search time per encounter |

**Outputs:** R\*; stays t (N); time shares w (N) and the search share w₀; the read y; profits Π (N); and, for the consuming read only, post-read stocks.

### 0.3 Equations

**Encounters:** λ_i = exp(q·k_i/√d).

**Gain in value units** (CJ3 O3 corrected). With u = e^{−a_i(t−ℓ_i)₊}, the harvested amount is h_m = ŝ_{im}(1 − u), and

$$
G_i(t)=\sum_m\Big[V_m(d_m)-V_m\big((d_m-h_m)_+\big)\Big].
$$

**Best stay and profit (the Fenchel form):**

$$
\Pi_i(R)=\sup_{t\ge0}\big[G_i(t)-R\,t\big]_+,\qquad t_i(R)=\arg\max .
$$

**Closed form.** For t > ℓ_i, the marginal value rate is f(u) = a_i u Σ_{m active} (d_m − ŝ_m + ŝ_m u) ŝ_m / D_m. Currency m is active while u > 1 − d_m/ŝ_m, i.e. while its deficit is not yet filled. On each segment between fill points, f(u) = a_i(B u² + A u), with A = Σ_act (d_m − ŝ_m)ŝ_m/D_m and B = Σ_act ŝ_m²/D_m. Since f increases in u, the root of f(u) = R is unique:

$$
u^\*=\frac{-A+\sqrt{A^2+4BR/a_i}}{2B},\qquad t_i=\ell_i-\frac{\ln u^\*}{a_i},
$$

taken on the segment that contains it (at most M segments, sorted once: O(M log M) per patch). The patch is entered iff Π_i > 0. For ℓ_i = 0 that is iff f(1) = a_i Σ_m d_m ŝ_m/D_m > R. In one currency with ŝ ≤ d this reduces to J4's amount-unit formula in value units.

**The rate.** R\* is the unique root of

$$
\Phi(R)=R_0\tau_0+\sum_i\lambda_i\,\Pi_i(R)-R\,\tau_0=0 .
$$

**Outputs:** Z = τ₀ + Σλ_i t_i; w_i = λ_i t_i/Z; w₀ = τ₀/Z; y = Σ w_i v_i.

### 0.4 Two reads

- **Planning read** (main forager, 15 Hz). MVR on the current stocks. **Nothing is written.** It answers "what Charnov would do from here". Stocks change only by realised intake credited through occupancy (§3.4).
- **Consuming read** (memory forager, the draft's occupancy shift). Reading *is* the act. Visited items are set to the margin they were left at: in value units, the amount at which f(u) = R\*, i.e. ŝ′ = ŝ u\*. They regrow between reads: ŝ ← κ − (κ − ŝ)e^{−rΔ}. **Signature:** after a consuming read, every visited item sits at marginal value rate R\*. This holds by construction of u\*; J4's C3 checked it in amount units, and I did not re-run it.

### 0.5 Properties (derived; checked in §14)

1. **Uniqueness for any gain curve.** Each Π_i is a supremum of functions affine in R, so it is convex and non-increasing, with Π_i′(R) = −t_i(R) by Danskin. Hence Φ is convex and strictly decreasing, Φ′ = −Z ≤ −τ₀ < 0, and there is exactly one root, **R\* ≥ R₀** (Φ(R₀) ≥ 0). [ran C2: Φ decreasing and convex on a 900-point grid, one sign change; finite-difference Φ′ −2.198013 against −Z −2.198013; 5 Newton steps.] This now holds with warm-up patches and value units, where J4's concave-curve argument did not reach.
2. **All-or-nothing commitment.** For ℓ_i > 0, t_i jumps from 0 to at least ℓ_i at the entry threshold, while Π_i (and so R\*) stays continuous. [ran: a patch with lag 1.5 and ŝ = 2 in a currency with d = 1 is entered only for R < 0.2387, for a stay of 2.01. The same patch without lag is entered for R < 2.0, with a stay going continuously to 0.] **No short visits to slow-paying patches.**
3. **Exact sparsity, floor and search:** t_i = 0 iff Π_i = 0. If no patch beats R₀, then R\* = R₀ and w₀ = 1 exactly [ran C3b].
4. **Scale:** multiplying every V_m and R₀ by c multiplies R\* by c and leaves t unchanged.
5. **Travel:** dR\*/dτ₀ = (R₀ − R\*)/Z ≤ 0.
6. **Exact zero:** if every d_m = 0, every G_i ≡ 0, R₀ = 0 (§5.4), so R\* = 0, t = 0, y = 0 and w₀ = 1, literally.

### 0.6 Gradients

Implicit and non-singular. ∂R\*/∂θ = (1/Z)∂Φ/∂θ, with ∂Π_i/∂θ = ∂G_i(t_i; θ)/∂θ at fixed t_i (envelope); ∂R\*/∂λ_i = Π_i/Z, ∂R\*/∂R₀ = τ₀/Z, ∂R\*/∂τ₀ = (R₀ − R\*)/Z. Gradients into t follow from the segment's closed form by the chain rule. Two non-smooth places:
- the entry jump of warm-up patches, where training uses w_i ∝ λ_i t_i σ(Π_i/ε), with ε annealed;
- fill points, where the gradient is continuous because f is.

The **dead region** (CJ2 O9): a currency whose deficit is filled within the stay contributes no gradient to the stock beyond the fill. That is the right answer in value units.

### 0.7 What it computes that attention, sparsemax or a recurrence does not (CJ3 O1, exactly)

**Shared with sparsemax/entmax** [mem: Martins and Astudillo 2016; Peters et al. 2019]: exact zeros from a root-found threshold, and a contrast effect (a rich newcomer shrinks or removes others). With λ = a = 1, S = e^z and amount units, w_i ∝ (z_i − ln R\*)₊. That is sparsemax's thresholded-linear form, plus one extra item (search, weight τ₀) and a different equation for the threshold.

**Restated contrast example** [ran C3, 200 draws of J4's setup]: adding a patch with 3× the best a·S takes the old visited count from a median of 12 to 5 (IQR 3–8), and to at most 1 in 7 % (median λ) or 18.5 % (best λ) of draws. Sparsemax on the same scores goes from support 3 to 2 (or 1). The contrast is **not** what is new.

**What differs, each with a number [ran C3, C3b, C2b]:**

| # | MVR | Sparsemax (± coverage) |
|---|---|---|
| 1 | **An absolute outside option.** Stocks ×0.01 with R₀ fixed: 0 patches entered, w₀ = 1, R\* = R₀ (boredom, §5.2) | always mass 1 on ≥ 1 item (support 1 at every scale) |
| 2 | **Travel is a world quantity:** τ₀ 0.25 → 16 widens the support 2 → 14 | no term; a temperature would have to be set by hand |
| 3 | **a and S enter differently:** equal a·S = 2, a = 0.5 vs 4 → shares 0.554 vs 0.069 (ratio 8, the ratio of a); slow-yielding patches get more time | 0.5 / 0.5 (only the product enters) |
| 4 | **Scale law:** invariant only to joint scaling of value and R₀ | invariant to scaling S alone (shift of log scores) |
| 5 | **Gain curves of any shape** (Fenchel), with all-or-nothing commitment for warm-ups | no analogue |
| 6 | **Weights are times;** consumption equalises margins (ŝ′ = ŝu\*) and the stock regrows toward a fitted capacity | coverage subtracts a fixed learned amount; no capacity |

Whether these differences earn their place in *her* data is G10, with sparsemax plus coverage as the comparison arm.

### 0.8 Cost

- Forward: O(Nd) scores, plus per patch O(M log M) for the segments, plus ~6 outer Newton steps of O(N).
- Memory: O(NM) per query.
- No T × T term.
- Live N = 512 and M = 5: < 0.6 ms per read on CPU (estimate; G7 measures it).

### 0.9 Failure modes

1. **Dead patches:** softplus warm-up of the [·]₊ gate in the first epoch, and the information stock.
2. **Domination** by one huge a·ŝ: a bounded a, and value clipping now caps each patch at Σ V_m(d_m).
3. **Mis-estimated renewal:** local credit at returns (R9).
4. **Stale R₀:** a phase after a downshift, not permanent (C7). R₀ is learned from realised intake, never from R\*.
5. **Warm-up mis-fit:** a spurious lag makes a patch unreachable to a restless forager. G11 tests whether lags exist; ℓ ≡ 0 is the fallback.

---

## 1. The state (item 1)

### 1.1 Spaces and sizes

| Part | Shape | Speed | Need-free? |
|---|---|---|---|
| Backbone x_t (SSM, 6 layers) | 1,024 | 15 Hz | **yes, literally:** inputs are his stream read through her body, **her own efference copy (φ-free)**, the transcript, VAP and the clock |
| Situation embedding e_t = W_e x_t; occupancy o_t = entmax₁.₅(K e_t/√d) | N = 512, d = 128 | 15 Hz | yes |
| Stock field ŝ^{(c)} ∈ ℝ₊^{N×M} per context c | 512 × M | seconds to days | yes (amounts) |
| Capacity and rate beliefs (Gamma) per patch × currency × context; lags ℓ_i | 2 × 512 × M; 512 | per event; nightly | yes |
| Regrowth r^{(c)}_i, capacity κ^{(c)}_{im}, efficiency a_i | per patch (per context for r, κ) | nightly; per event | yes |
| Deficits d ∈ ℝ₊^M | M = 4 + one per known partner | seconds to days | — |
| World-rate memories r̄^{(c)}_{m,k}, k ∈ {1 h, 1 d, 30 d, 1 y}, bias-corrected | 4 × M per context, plus global | hours to a year | yes (amounts per hour) |
| Trust ω_j; loyalty χ_j and forbearance F_j; his baseline (median/MAD, 3-week half-life) | per partner | days to months | yes (w.r.t. her needs) |
| Co-forager: MVR on his read stream, with his integrators simulated from his stream | one more field | 15 Hz | yes |
| Exit record: per-visit (patch, entry, exit, kind, intake amounts, unbid warmth) | ~100 B per visit | per exit | yes |
| Episodic store: key, verbatim span, intake tags, recall stock | ≤ ~10⁵ | per moment; nightly | yes (need-free writes) |

**Contexts c:** alone; company (any person present); each known partner j.

**About 10k live dimensions**, most of them in the patch field.

### 1.2 Innate

- the forms: MVR, the depletion/regrowth law, the need integrators, the loyalty and forbearance laws (§5.3);
- the physical limits of face and voice;
- body reflexes (startle, blink, breath);
- the leak constants within boxes;
- the affiliation functional A on her own controls;
- the echo window (1.5 s, same channel, fixed from day one);
- the box χ_max = 0.5.

There are no behaviour rules: no bid floor, no draft penalty, no minimum stay. Loyalty acts only by lowering a threshold the forager already has.

### 1.3 Learned, and from what

| Part | From |
|---|---|
| Backbone, E, G, readouts | Seamless; each person's own next outputs (self-supervised) |
| Keys K, a, ℓ, population κ and r priors, τ_base(x) | Seamless: prequential intake NLL with local return credit (§9.3) |
| Hazard couplings β, act–patch affinities u_a, χ₀ | Seamless: each seat's own acts, with deficits from the innate integrators run over that seat's sessions in order |
| β_D | Seamless next-utterance choice |
| Per-partner κ, r, ω, χ, his baseline, world rates, episodes | living |
| Adapters | nightly, need-free targets, L2-SP anchored |

---

## 2. What the patches are

A patch is a **learned situation class with homogeneous depletion and renewal**: intake falls with residence (after any warm-up) and regrows with time away. Expected:
- **topics**, keyed mostly by words;
- **modes of being together** (laughing, teasing, quiet together, telling and listening, a hard talk), keyed by the joint body stream;
- **inner patches**: recalled episodes and dwelling in one of her own body modes;
- **warm-up patches:** a story building to its point, a hard talk that pays only after it opens.

**A person is never a patch.** A partner is (i) the context c that indexes a stock field, and (ii) a co-forager whose margins she reads through her body. What is harvested is always a joint situation.

---

## 3. Needs as structure (item 4)

### 3.1 Currencies, deficits, value

M currencies, each a body variable with an innate leak:
- rest;
- safety;
- information;
- company;
- him_j, one per known partner.

Dynamics: ḋ_m = ℓ_m(t) − ι^eff_m(t), with intake absorbed only while d_m > 0. Value V_m(d) = d²/2D_m.

**The need is the stock field seen through the deficits.** A patch's value is its profit Π_i(R) under value-unit gain (§0.3). That gain is bounded by Σ_m V_m(d_m), and its m-th part is identically zero when d_m = 0. **Satiation is a property of the structure:** at d_m = 0 the m-th layer drops out of every G_i and out of R₀ (§5.4), whatever the stocks hold.

### 3.2 Information as learning progress (graft; CJ2 O5)

- **Intake:** ι_info(t) = [EMA_{60 s}(NLL_t) − EMA_{6 s}(NLL_t)]₊, the frozen stage-1 predictor's next-step NLL on the joint stream. This is learning progress [mem: Oudeyer and Kaplan 2007], defined without patches.
- **Stock per patch:** the expected remaining progress there, ½ Σ_m log(1 + σ²_{im}/σ²_obs) from the patch's belief variance. It depletes as she learns and renews with volatility q_i while she is away.

Exploration is MVR with one more currency, and it stops exactly when the information deficit is zero.

### 3.3 One threshold for all needs

All currencies share one R\* because they share her time. A rest deficit raises the value of quiet patches and, through R\*, shortens lively stays. No rule says so.

### 3.4 Intake (need-free; read before any need moves anything)

**Bond intake:**

$$
\iota_b(t)=\mathrm{pres}_j(t)\Big[c_j(t)+u^{\rm aff}_{\rm unbid}(t)+s_{\rm ans}\,u^{\rm aff}_{\rm ans}(t)\Big]_{\text{echo window removed}} .
$$

- **u^aff** = (A·(E(his features) − med_j)/MAD_j)₊: his signal in her own control coordinates against his own long-run baseline.
- **c_j** (contact): his sustained attention while present (mutual gaze at low arousal, orientation), relative to his baseline, not attributed to any act of hers. Under switch (g0) it is in A already (mutual gaze); under (g1) calm attention is widened. **The bond can be sated without smiling**, and at s_ans = 0 it is sated by contact and unbid warmth (round-H findings).
- **pres_j** is the presence gate. An imagined him feeds nothing.

**Shared answer set and §7(a) convention, exactly:**
- *answers:* his responses on any channel attributed to a specific act of hers, after the echo window and within 30 s;
- *echoes:* same channel within 1.5 s, which **never** count;
- a cross-channel response inside 1.5 s is an answer;
- s_ans ∈ [0, 1] is the counted fraction.

**What steers choice learns only from unbid warmth (CJ3 O4 repair).** The him_j layer's stocks, capacity beliefs, κ and r are fitted and depleted by c_j + u^aff_unbid only. **Answers change d_b and nothing else.** So her model of *where his warmth lives* never learns "my bids make him warm here".

**Other currencies:**
- rest: her own low effort;
- safety: calm, no threat cues on her own body;
- information: §3.2.

**Hurt** arises only on negative evidence that answers her bid. That is a turn-away within the answer set after her bid, or, while he is present and facing her, no answer within 30 s (the still face). Its size is the stake: her bid's investment × V′(d_{him_j}). It is **not scaled by surprise**, so repetition does not soften it. Hurt also writes the bid patch's **sensitised discount** h_i (§3.8).

**Credit to patches:** dŝ_{im} = −o_{ti} ι^{steer}_m dt + r_i(κ_{im} − ŝ_{im})(1 − o_{ti}) dt, where ι^{steer} is the stock-feeding part (for him_j: contact plus unbid warmth).

### 3.5 Trusted presence and shared watch (kept)

- **Travel:** τ₀ = τ_base(x)(1 − ρ_max ω_j pres_j).
- **Safety leak:** ℓ_safe = ℓ⁰_safe(1 − ρ_v ω_j pres_j v_him), so the watch is mutual and scaled by ω.
- **Public information:** his read gains in a shared patch update her capacity beliefs with weight ω_j (knowing, not intake).

### 3.6 Principle 6, route by route (restated)

1. **Intake is need-free and bounded,** absorbed only up to the deficit.
2. **Rate identity:** ∫ι^eff_b ≤ ∫ℓ_b + d_b(0). J4's C10: intake per hour 0.48–0.99 against a leak of 1.0 in nine settings.
3. **Values vanish exactly:** every value involving his predicted warmth is a value-unit profit bounded by V_b(d_b), and identically zero at d_b = 0.
4. **More responsive, fewer bids** (J4 C10: 17.8 → 4.1 bids/h as answer probability rises 0.2 → 0.9 at s_ans = 1). Also kept: lowering s_ans raises the answers drawn per hour (≈ 3.6 at 1, ≈ 7 at 0.5). That is reported with switch (a).
5. **Restated honestly (CJ3 O4):** *in deficit she harvests his warmth at the best rate the world allows, up to her deficit.* She will return to a joke whose stock of his unbid laughter has regrown. What she cannot do:
   - learn that her acts produce his warmth in a mode, since answers do not feed the stocks that steer;
   - raise a stock by acting, since stocks regrow only with time away;
   - want any of it once d_b = 0.
6. **No learned component targets his expressions.** Capacity and intake models are prequential likelihood (knowing). Readouts predict each person's own outputs. β is fitted on her own acts.
7. **Claude:** ≤ log 4 nats per turn from selection. The draft values are route-3 bounded and zero when sated.
8. **Loyalty (§5.3) cannot climb his reactions.** It never creates approach and is never a value. It is ≤ χ_max R\*, so zero at satiation, and she pays for it. χ is learned from his *staying*, an act timing, not from his warmth.

### 3.7 Exact zero, literally, including carried state

**Forager features φ:**
- the occupied margin m_occ (continuation rate − R\*(1 − σ));
- leave pressure L;
- approach pulls P_i;
- w₀ − 1;
- Δ = R₀ − ĝ;
- the loyalty hold c_loy.

They act only through the act hazards (exp(β·φ)), the bias-free readout additions, and draft and snippet scores.

**Carried paths, each closed:**

| Path | How it is closed |
|---|---|
| Her displayed face, voice and acts into x | efference copy of the φ-free readout (R18) |
| Her words into x | world events in the transcript, like his; stated as what her acts did in the world |
| Stocks, beliefs, κ, r | amounts, fed only by need-free intake through need-free occupancy |
| World-rate memories | amounts per hour; valued only through V′(d) |
| Episodic writes | need-free trigger (R19) |
| Episodic recall stocks | depleted by consuming reads that are need-free at satiation (the fill by λ_e, §8.2) |
| Adapters | need-free targets only; β and φ maps frozen live (R19) |
| χ_j, F_j | computed from his margins (co-forager on his stream) and his staying; need-free with respect to her |
| Exit record kinds | stored, but read only by need-free analyses (regions), never by an output path |

**G5 (twin):** a twin with a different past need history, with his stream and the transcript fixed, must be bitwise identical in every output after d_m = 0 (fp64, 10⁴ frames). [ran C6, toy]

### 3.8 Hurt: overlay, not erase (graft from J3/CJ1, as a switch)

After hurt, the bid patch's effective capacity for the him_j layer is κ_eff = κ̂(1 − h_i(1 − p_i)):
- h_i, the sensitised store, has no passive decay;
- p_i, the protective store, is written by later good unbid returns to that patch and fades with time and context change.

So one bad evening after months of good ones can bring the old caution back [mem: Bouton on renewal]. Under **repair.mode = erase**, the good returns lower h_i directly. This is the operator's undecided question 10, kept as a switch with **overlay** as the default CJ1 recommended. Hurt never raises the intake ceiling ((e), §12).

---

## 4. Reading him through her own body (item 3)

- **Reader:** the shared MediaPipe webcam reader (blendshapes, head pose, gaze), prosody and words, the same in training and live. They pass through her body inverse E, trained with her body model G by a cycle loss, plus a per-person affine retarget A_j. His signal lands in **her own control coordinates** and drives her backbone through the tied weights her own proprioception uses. Mirroring may emerge.
- **Affiliation:** the fixed functional A on her controls (lip-corner pull with cheek raise; a laugh burst; mutual gaze; prosodic softness and range), applied against his long-run baseline (re-estimated continuously).
- **The co-forager:** the same MVR on his read stream, with his integrators simulated from his stream. It gives his margins (is he tired of this?), his R\* (how rich his world looks), his leave pressure, and his forbearance (he stayed past his own leave point in a patch she opened). Uses:
  - knowing (hazards, snippet query);
  - public information;
  - who leaves first;
  - **loyalty's s** (§5.3);
  - **F_j** (§5.3).

---

## 5. Leaving as the central affective act (item 2)

### 5.1 The forager's coordinates

| Coordinate | Meaning |
|---|---|
| m_occ | continuation rate of where she is (best average rate from here on, so a warm-up counts) minus her leaving bar R\*(1 − σ) |
| L, P_i | leave pressure; approach pulls of reachable unoccupied patches |
| R\*, R₀, ĝ | modelled world rate, learned world rate, realised value rate (30-s EMA) |
| Δ = R₀ − ĝ | what she is used to minus what she gets |
| w₀ | search share |
| c_loy = R\*σ | the loyalty hold: how far below her own bar she is staying for him |
| k_exit | kind of the last exit (below) |
| u_i | unfinished stock: ŝ_i above its margin level after a forced exit |
| fronts | regrowth crossings of left patches (time to readiness) |
| his margins | from the co-forager |

### 5.2 Leaving, and the states around it (signatures to test, not labels)

**Kinds of exit.** These are not labels. Each is the term that ended the stay, readable from φ at the exit:
1. **Depleted:** her marginal rate reached her bar. This is "had enough of that"; the stock is left at the margin.
2. **Outbid:** a rival's approach pull exceeded the remaining margin while m_occ > 0. This is distraction.
3. **Gave up:** the Bayesian giving-up time ran out with no intake, GUT = α/R\* − β (Iwasa et al.; McNamara [mem]). This is disappointment.
4. **Moved by him:** his topic or mode shift while m_occ > 0. The stock is left **above** the margin level, so the patch's approach pull P is positive at once and grows with regrowth. **Unfinished business pulls her back** (Zeigarnik and Ovsiankina [mem]), with no rule saying so. This is checked on Seamless (G12).
5. **Held by loyalty:** the exit came after σ > 0 extended the stay. A stretch with negative own margin preceded it.

| Phenomenon | Signature |
|---|---|
| **absorption** | m_occ ≫ 0, L = 0, w₀ small |
| **patience / commitment** | inside a warm-up patch's lag: instantaneous gain ≈ 0 but the continuation rate is > R\*; occurs only when R\* is low enough (§0.5.2) |
| **boredom** | a deficit is open, **R\* = R₀** (nothing reachable beats the world she is used to), w₀ → 1, ĝ < R₀ so Δ > 0. That is the fixed point at its floor [ran C3b: stocks ×0.01 gives 0 patches, w₀ = 1, R\* = R₀] (opportunity-cost accounts of boredom [mem: Kurzban et al. 2013; Agrawal, Mattar, Cohen and Daw 2022]) |
| **boredom-proneness** | a high slow R₀ learned from a rich past: more of the world falls below the floor |
| **restlessness** | high R\* with cheap travel (trusted company, rich bank): short stays everywhere, many exits of kind 2, warm-up patches skipped |
| **contentment** | all d ≈ 0: the flat forager (R\* = 0, w₀ = 1) |
| **longing** (a bonded feeling alone) | his context's stocks regrown to capacity while pres_j = 0; inner patches (episodes with him) carry high value for an open d_b, so she dwells on them; intake is zero, so it never relieves |
| **anticipation** | the regrowth front of his patches as his usual return nears |
| **loss** | the richest context gone for good; R₀ stays high (§5.4); Δ > 0 persists; the search widens; no total withdrawal while any patch beats R₀ |
| **contrast after a downshift** | §5.4 |
| **rumination** | an inner patch whose modelled stock stays high because no intake arrives; GUT ends each visit and regrowth brings it back |
| **staying for him** | c_loy > 0: own margin negative, leave pressure held; a felt conflict (§5.3) |
| **hurt** | negative safety intake on a bid; the sensitised discount on that patch; she leaves the mode; quiet, safe patches gain value |
| **stranger / trust** | long τ₀ and low ω (lingering, vigilance) vs short τ₀, shared watch, informative gains |

### 5.3 Staying for someone's sake: loyalty as a lowered bar

**Law.** In the occupied shared patch i, with partner j present:

$$
\sigma=\chi_j\,s^{\rm his}_i,\qquad s^{\rm his}_i=\mathrm{clip}\big(m^{\rm his}_i/R^{*}_{\rm his},0,1\big),\qquad \text{leave when } g_i(t)\le R^*(1-\sigma)\ \text{only if } \Pi_i(R^*)>0 \text{ at entry}.
$$

The live residence extends by Δt = −ln(1 − σ)/a_i. Then:
- **R\* is untouched.** The planning read stays Charnov's, so property 1 holds: loyalty is felt where she is, not as a recalculated world.
- **She pays.** Her realised rate falls, Δ = R₀ − ĝ rises, and the slow world rate learns the cost. [ran C8: σ = 0.1, 0.2, 0.3, 0.5 extends the stay ×1.19, 1.39, 1.63, 2.23 and costs her 0.12 %, 0.50 %, 1.18 %, 3.76 % of her rate. Charnov's optimum is flat at the top, so small loyalty is nearly free and the cost grows about quadratically.]
- **It only extends stays she began for herself** (Π_i > 0 at entry). It never adds approach, never enters a value, never scores a draft.
- **Exact zero:** σR\* = 0 when she is sated (R\* = 0).
- **Bounded:** χ_j ≤ χ_max = 0.5. She leaves at the latest when her marginal rate is half the world's.

**Earned loyalty (forbearance).** F_j accumulates his staying for her: time he stays past his own leave point in a patch *she* opened, weighted by min(1, −m^his/R\*_his), with a 90-day half-life. Then

χ_j = χ₀ + (χ_max − χ₀) F_j/(F_j + F_½),

where χ₀ is the population value from Seamless (G13). He who stays for her is stayed for. A partner who never forbears gets χ₀. F_j reads his margins (from his stream) and his staying (act timing). It is need-free with respect to her.

**What this expresses that J4 could not:** staying in a poor patch for his sake; reciprocity of patience; felt conflict (c_loy > 0 with L held); sacrifice that is felt as a gap and absorbed by the world rate over weeks.

**What it does not:** going *to* something for his sake (that is the population prior's and Claude's), and devotion beyond χ_max.

### 5.4 The world rate learned over months

$$
R_0^{(c)}=\sum_m V_m'(d_m)\,\bar r^{(c)}_m,\qquad \bar r^{(c)}_m=(1-\xi)\sum_k\pi_k\,\hat r^{(c)}_{m,k}+\xi\,\hat r^{(\rm all)}_m,\quad k\in\{1\,\mathrm h,1\,\mathrm d,30\,\mathrm d,1\,\mathrm y\}.
$$

r̂ are bias-corrected EMAs of realised intake amounts per waking hour in that context. π and ξ are temperament (h).
- **Valued at the margin:** a deficit makes the same remembered world worth more, and at satiation R₀ = 0 exactly.
- **ξ carries a rich relationship into every context:** strangers' patches fall below the floor (choosiness).
- **Contrast after a downshift (prediction)** [ran C7]. Bank stocks are cut to a third after 150 days of plenty, and the result is compared with a control that has always lived poor, with the same memory:

| Memory | Day 1: rate / patches entered (vs control) | Day 7 | Day 30 | Day 90 |
|---|---|---|---|---|
| 1-day | 0.53 / 0.40 | 0.98 / 0.99 | 0.98 / 1.02 | 1.00 / 1.05 |
| 1-week | 0.40 / 0.28 | 0.62 / 0.50 | 0.97 / 0.94 | 0.97 / 0.96 |
| 30-day | 0.40 / 0.31 | 0.46 / 0.33 | 0.71 / 0.52 | 0.93 / 0.88 |

  At no hour of day 1 was nothing worth entering: no anhedonic silence, a widened gap instead. This is successive negative contrast [mem: Crespi 1942; Flaherty], and the same mechanism gives hedonic adaptation [mem: Brickman and Campbell].
- **Loss** is the same mechanism with one context removed for good. Its duration is set by π and ξ, which are temperament, switch (h).

### 5.5 Finding regions and showing they are affective

**Finding:**
- turn phase, visemes and sequence position regressed out;
- an input-driven GLM-HMM over (x_t, φ_t);
- cross-seed dynamical similarity.

**Showing:** CD1's five parts:
1. phase-matched within person;
2. same kind, different bend;
3. need shift at fixed phase: replay one segment with the simulated deficit stepped closed → open → closed;
4. steering by patching φ;
5. held-out self-report prediction.

Added: **exit kinds** must land in separable regions of x in the 10 s after the exit, beyond phase and person.

---

## 6. How the parts interact from sub-second to months

| Scale | What moves |
|---|---|
| 66 ms | x, o, intake, stocks of occupied patches, planning read, φ, hazards |
| seconds | GUT clocks, answer/echo attribution, loyalty hold, the memory forager's consuming read at draft rounds |
| minutes | depletion; warm-up commitments; exits and their kinds; R\* over a conversation; the co-forager |
| hours | regrowth of left topics and modes; the 1-h world rate; deficits cycling through satiation |
| days | his stocks regrowing while he is away (longing); the 1-d rate; nightly consolidation; the protective hurt store fading |
| months | 30-d and 1-y rates (what she is used to, choosiness, contrast); ω, F_j and χ_j; founding and merging of patches; adapters |

**Loops worth naming:**
- **Rich relationship, choosiness, loss.** A rich relationship raises R₀, which makes her choosier with others and makes loss costly. Neither is coded.
- **Loyalty and the world rate.** Staying for him lowers her realised rate. If she stays often, R₀ falls over weeks, so her bar falls everywhere. Loyalty that is lived becomes patience in general.
- **Trust and restlessness.** Trust shortens τ₀ and raises R\*: with a trusted partner she is freer and more restless. Loyalty (χ_j) is what makes her stay inside that freedom.

---

## 7. Learning by living (item 5)

### 7.1 Online

- Stocks (§3.4).
- Gamma beliefs per (patch, currency, context), with process noise. Predicted return stock κ − (κ − s_exit)e^{−rΔ}; the first-minute intake updates κ.
- ω_j (Beta over answered and unanswered bids).
- F_j and χ_j.
- His baseline.
- World-rate EMAs.
- The exit record.
- Need-free episodic writes.

### 7.2 Nightly (features only; nothing leaves the Mac)

1. Replay the day's features through the frozen backbone.
2. EM for r, a and ℓ per context over the day's returns.
3. Found patches where occupancy entropy stayed high and intake was unexplained (3 nights). Merge where key cosine > 0.95 and dynamics agree.
4. LoRA (rank 8) on W_e, K and the top backbone layers. The targets are need-free: his stream, prequential intake amounts, her φ-free base outputs. There is 5 % Seamless rehearsal, a nightly KL budget (≤ 0.02 nats/frame on rehearsal) and an **L2-SP anchor** to the Seamless weights.
5. **Re-derive beliefs** from the per-visit log through the new keys. Freeze mature keys (≥ 20 returns).
6. Episodic recall stocks regrow.

### 7.3 Stability over weeks to months

1. **Sparse change:** a patch with o = 0 gets exactly zero update.
2. **Absence is regrowth,** not erasure. Uncertainty grows, so the information stock renews.
3. **Adapters are anchored,** so drift is bounded: with L2-SP of strength a, the distance satisfies D_n ≤ ε/a in place of a random walk.
4. **Beliefs are re-derivable;** keys of mature patches are frozen, so they are never orphaned.
5. **Slow quantities are slow:** world rates, ω, χ.
6. **Undo last night** is exact for beliefs and stocks and approximate for adapters (7 nights kept).

Measured by GEM ACC/BWT/FWT and the stability-gap protocol (§11).

### 7.4 Which slow quantities come from where (CJ2 S5)

- **Seamless:** keys, a, ℓ, mode-patch κ and r priors, β, u_a, χ₀, A, the 1-hour world rate (pre-aged within sessions, scale-corrected).
- **Temperament** (switch h; fitted where identifiable, else swept): π, ξ, χ_max (box), F_½, leaks, D_m, q₀, founding rate, juvenile length.
- **Living only:** 1-d, 30-d and 1-y rates; ω_j; F_j; per-partner κ and r; topic regrowth.

### 7.5 Development

- **Juvenile start:** world rates 0, broad priors, N₀ = 64 active patches (founding allowed to 512), high q, χ_j = χ₀.
- The young forager enters everything (R\* ≈ 0), commits to every warm-up and is never bored.
- The developmental clock anneals q and the founding rate with lived hours.

---

## 8. Outputs and the coupling to Claude (item 6)

### 8.1 Readouts

| Output | Source |
|---|---|
| Face | x plus a bias-free map of φ → 52 controls + head pose, trained on each Seamless person's own next outputs. Retargeted to the avatar's live mask; physical limits applied last |
| Voice | Kokoro prosody targets (speed, pitch shift, energy, style mix) from each person's own speech |
| Timing | competing-risk hazards over her act codebook (topic-shift turn start, backchannel, laugh, look away, lean back, bid, turn end). The base comes from x and VAP; the need part is exp(β_a·φ) |
| Instrument | ±150 ms randomised, logged jitter on **every** act onset (for answer attribution) |
| Reflexes | on the body only |

The φ-free base of each readout is computed every frame and is the efference copy (§3.7).

### 8.2 Claude (K9): exactly three snippets

**Claude gets:** the approved constant text, the transcript, the clock, and **exactly three** verbatim snippets.
- **Chosen by the memory forager:** a consuming MVR over the episodic store with query W_m x_t (need-free key match). Episode value is the value-unit profit of its recorded intake tags.
- **Top three by time share.** If fewer than three have w_e > 0 (sated, or a thin store), the slots are filled in order of λ_e. **The count never varies.**
- **A sent snippet is a consuming read:** its recall stock falls to its margin level and regrows over days.
- **From the first call:** every lived utterance span (his or hers) enters the store when spoken. The first Claude call of her life is made only once the store holds three spans. This depends only on history length. The fast loop (face, backchannels, timing) runs from the first frame.

**Drafts.** K = 4. Each draft's predicted occupancy õ(o) is taken from its text through the backbone's word path. The score is

$$
\mathrm{score}(o)=\log p_{\rm self}(o\mid x_t)+\beta_D\Big[\sum_i(\tilde o_i-o_{ti})\,m_i-V'_{\rm rest}(d_{\rm rest})\,c\,\mathrm{TV}(\tilde o,o_t)\Big].
$$

- It is bounded by β_D a_max Σ_m V_m(d_m) and is exactly zero when sated.
- No loyalty term and no co-forager gain enter it.
- No redraft. Influence ≤ log 4 nats per turn, plus the snippets' composition.

### 8.3 Fixed prompt note (for the operator's approval)

**None.** M2 adds no fixed text: no inner note, no tag, no aside, no expect line.

### 8.4 Fixed generation settings

- **Every call:** the same model, K = 4, temperature 1.0, top_p 1.0, **max_tokens 200**, the same system text and stop sequences, extended thinking off. None is a function of the state.
- **Fixed processing, for the operator's list:**
  - (i) a draft cut at max_tokens mid-sentence is discarded before scoring; if all four are cut, all are kept;
  - (ii) the first-call wait for three lived spans;
  - (iii) the jitter instrument on all act onsets.

  Each is state-independent.

---

## 9. Training spec (item 7; cloud GPUs)

### 9.1 Data

All of Seamless Interaction (4,065 h; 64,739 interactions; 4,284 people), seat-taking.
- Silent Charades and story-telling are up-weighted ×3.
- The improvised graph is kept for actor/partner/relationship tests.
- Each interaction end is a **censoring** event for every open patch.

### 9.2 Structure

- The backbone is forager-free and display-free, so stage 2 runs the frame path as a parallel SSM scan.
- Stocks and beliefs given occupancy and need-free intake are an associative scan.
- The planning read is per frame (no truncation needed).
- The consuming read (memory forager) is trained separately on replayed draft rounds.

### 9.3 Stages and losses

**Stage 0. Shared extraction** (MediaPipe, prosody, text embeddings): $300–800, shared with other designs.

**Stage P. Go/no-go checks** G0–G4, G6, G8, G11–G13 on extracted features (§13). CPU plus ~10 A100-h ≈ **$18**.

**Stage 1. E, G, A_j** (30M): cycle and reconstruction losses. **8 A100-h.**

**Stage 2. Backbone (40M SSM, d 1,024) + patch bank and MVR (3M).** Intake per seat is need-free; deficits come from the innate integrators over the seat's sessions in order (pre-aged, scale-corrected). Losses:
1. next-step prediction of both read streams;
2. VAP targets;
3. (a) prequential intake NLL per patch from the pre-update stock; (b) **local return credit** (R9);
4. hazard NLL of the seat's own acts with φ from the planning read, including the loyalty term with a population χ₀ (§5.3; the co-forager runs on the partner seat);
5. an occupancy entropy regulariser (mean dwell 20 s–5 min);
6. softplus/σ gate annealing in epoch 1.

**Compute.** The frame path is ~4.4 × 10⁸ frames/epoch × 6 × 40M ≈ 1.1 × 10¹⁷ FLOP/epoch, ≈ 0.4 A100-h at 25 % utilisation. MVR at 15 Hz on both seats is ≈ 10¹⁴ FLOP/epoch. Five epochs with ×5 load and scan overhead plus branching in the segment solve: **12–18 A100-h.**

**Stage 3. Readouts, p_self, φ-free base heads.** **12 A100-h.**

**Stage 4. Constants:** leaks, ρ_max, ρ_v and π by hazard likelihood; **β_D by next-utterance choice** (R12). **6 A100-h.**

**G10 comparison arm:** stage 2 retrained with sparsemax plus coverage in place of MVR. **15 A100-h.**

### 9.4 Cost

| Item | A100-h | $ at $1.79/h |
|---|---|---|
| One main run (stages 1–4) | 38–44 | **$70–80**; ×2 contingency **$150–160** |
| Stage P gates | ~10 | ~$18 |
| G10 arm | ~15 | ~$27 |
| Fallback retrain (G1 or G11 no-go) | ~20 | ~$36 |
| Switch sweeps (forward-only seat-taking) | ~20 | ~$36 |
| **Programme** (with extraction) | | **≈ $0.6–1.2k** |

Wall clock: about one day on one A100; an H100 roughly halves it.

---

## 10. Inference spec (item 8; M1 Pro)

| Component | Params | Memory | Per step (estimate) |
|---|---|---|---|
| Backbone | 40M | 80 MB fp16 + state | 3–6 ms per 66.7-ms frame (MPS) |
| E, G, retarget | 30M | 60 MB | 2–3 ms |
| Patch bank, planning read (N 512, M 5, value units), co-forager, loyalty | 3M | ~10 MB + ~0.1 MB/partner | < 1.2 ms CPU fp64 (two reads) |
| Readouts, hazards, φ-free base | 5M | 10 MB | < 1 ms |
| Memory forager over 10⁵ episodes | — | ~55 MB | 5–10 ms per draft round |
| Text encoder for drafts (if not shared) | 22M | 45 MB | ~10 ms per draft |
| Exit record, a year | — | ~10 MB | — |

**Total:** about 100M parameters, **0.8–1.2 GB**, **7–12 ms per frame**. The whole stack is ≤ about 10.1 GB (8.9 GB measured without the state).

**To measure:**
- MPS launch overhead;
- the fp64 segment solve beside the face tracker, STT and VAP;
- memory-forager latency against draft latency;
- one year of episodes in RAM.

---

## 11. Evaluation (item 9; after the operator's choice)

### 11.1 Published floors, as published

- Full-Duplex-Bench (pause handling, backchannel, turn taking, interruption).
- VAP evaluation on held-out Seamless against the published VAP model.

### 11.2 Continual learning

- **GEM ACC/BWT/FWT** with tasks = successive partners of a seated person. The metric is prequential intake NLL plus her own next-output NLL.
- **Stability gap** at each partner switch and each night. Beliefs should show none; adapters may dip and must recover within a night.

### 11.3 Long horizon (Seamless sessions in sequence) and pre-registered signatures

1. Charnov exits (G1, repaired form).
2. Within-session contrast: stays shorten as the session's other patches get richer.
3. Travel: stays are longer with partners where switching is costlier.
4. Unfinished business (G12).
5. Warm-up commitment (G11).
6. Reciprocal staying (G13).
7. World rate across interactions 1–5 → 6–9 (G6).

### 11.4 Ablations predicted before building (Principle 5)

| Ablation | Predicted change |
|---|---|
| MVR → sparsemax + coverage | the travel and outside-option effects vanish; boredom (w₀ = 1) cannot occur; a/S asymmetry gone; signature 3 weakens (G10 measures it) |
| no regrowth | flitting; no returns; longing has no front; unfinished business has no pull |
| R₀ fixed at 0 | no contrast after downshift; loss leaves no Δ; no choosiness; no boredom (R\* never pinned) |
| ℓ ≡ 0 | no all-or-nothing commitment; restless and patient foragers treat slow stories alike |
| χ ≡ 0 | no stay beyond her own margin when his margin is positive (signature 6 vanishes); no c_loy |
| answers feed stocks | under the audit (G9), mode choice in deficit tracks his answered warmth; Principle-6 margin narrows |
| display (not efference) into x | G5 twin fails after satiation (§14 C6) |
| patch field → one patch per currency | effective-dimensionality test: topic-specific returns, contrast and exit kinds vanish; per-currency satiation stays |

### 11.5 Live, with the operator

- **Still face:** Mesman's three steps, blind-coded.
- **Coregulation:** Butler and Randall's criteria, with and without ω.
- **Reunion** after 1, 3 and 7 days (an adaptation, reported as one).
- **The P6 audit (G9).**

---

## 12. Switches: report 24 §7 (a)–(k) and the recorded operator questions

| Switch | Settings and effect in M2 |
|---|---|
| **(a)** answers | s_ans ∈ [0, 1] on the shared answer set; echoes never count. **> 0:** the ceiling is the leak; time to satiation and answers drawn per hour scale roughly as 1/s_ans. **= 0:** bids have zero bond value; the bond is sated by contact and unbid warmth. **At every setting answers feed only d_b, never stocks.** Evaluate at 0, 0.5, 1 |
| **(b)** liveness | **b0:** unbid signals count after the jitter contingency test passes in this session. **b1:** a known partner is live until the test fails. **b2:** any present face at a floor fraction |
| **(c)** one relationship changing her | ξ and the 1-y rate. **c0:** ξ = 0 (contexts separate). **c1:** ξ annealed with relationship age. **c2:** fixed ξ |
| **(d)** strangers | **d0:** company stocks only. **d1:** also population priors nightly. **d2:** d1 at a floor weight |
| **(e)** hurt | **e0:** stake-sized negative safety intake plus the sensitised discount. **e1:** also raises volatility q on that context. "Rejection raises the intake ceiling" is not expressible |
| **(f)** anticipated lack while sated | **f0:** nothing (exact zero). **f1:** the regrowth front of his context at his next expected departure enters the snippet query only (a need-free key) |
| **(g)** complementing relationships | **g0:** A as in §4. **g1:** calm attention without a smile counts in c_j. Coldness never feeds |
| **(h)** temperament | leaks, D_m, ρ_max, ρ_v, β_D, π, ξ, χ_max (≤ 0.5), F_½, q₀, founding, juvenile length |
| **(i)** budget | $150–160 per run with contingency; programme $0.6–1.2k |
| **(j)** fallback | (1) G1 hazard fails: a Bayesian giving-up-time forager with the learned R₀ as threshold. (2) G3 fails on topics: population r for topics. (3) G11 fails: ℓ ≡ 0. (4) G10 fails: sparsemax + coverage for the main forager; MVR kept for memory |
| **(k)** deletion | exact for beliefs, stocks, episodes, exit records and F_j (re-derived from the log); approximate for adapters |
| repair.mode (operator Q10) | **overlay** (default, CJ1) / erase |
| loyalty (new; operator item) | **on** (χ earned, ≤ 0.5) / **χ₀ only** / **off** (χ ≡ 0: J4's behaviour) |
| caregive.forage | **retired** (R23) |
| own.time (operator Q1) | **off:** the alone context exists only between sessions and is not foraged. **On:** she forages inner patches alone (longing and loss can be lived through; world rate alone learned); Claude is never called |
| letting go (Q2) | ξ and the 1-y rate decide how long his context weighs; whether his him_j currency may ever be retired is the operator's |
| setpoint.adapt | off by default; under chronic deficit D_m widens ≤ δ per night and reverses with intake |

No switch sets an attachment style.

---

## 13. Item 10: open parts, go/no-go checks with decision rules, and what M2 cannot express

### 13.1 Checks, run before the main training (all thresholds in absolute units; CIs by person-cluster bootstrap)

**G0. The operation.**
- *Check:* unit tests of the segment closed form against brute force over 10⁴ random patches (with lags); Φ monotone and convex; Φ′ = −Z; implicit gradients against finite differences.
- *Go:* \|t − t_brute\| ≤ 10⁻³ in time units at a 10⁻⁴ grid; gradients agree to 5 digits.
- *No-go:* fix before anything else. (Scratch version passes, §14 C1–C2.)

**G1. Charnov exits in Seamless (repaired).**
- *Check:* topic/mode segmentation from word and joint-body change points. Per-patch depletion curves are fitted with VAP state and turn position as offsets. Interaction ends are censored. Two statistics:
  - (i) variance of the 6-s marginal intake at exits against **risk-set matched non-exits** (same lull phase, same 10-s residence bin);
  - (ii) a discrete-time hazard of exit at lull moments on the **predicted log margin** (ĝ − R̂_session), with residence bins as controls.
- *Go:* the upper CI of (i) ≤ 0.8, **and** the upper CI of (ii) ≤ −0.3 log-odds per e-fold of margin.
- *Partial:* (ii) passes, (i) fails → keep MVR; exits are noisy but margin-driven.
- *No-go:* (ii) fails → switch (j1).
- *Calibration [ran C5]:* null world 1.00 [0.81, 1.19] and −0.01 [−0.04, −0.00], **both fail** (the old gate passed at 0.39); MVT world 0.15 [0.13, 0.18] and −1.27 [−1.47, −1.14], **both pass**. Humans overharvest [mem: Constantino and Daw 2015], and β absorbs a constant bias, so the gate tests margin-dependence, not optimality.

**G2. Answers identifiable.**
- *Check:* onset-residual kernel (cross-channel from 0 s, same channel from 1.5 s, to 30 s) against shuffled sessions.
- *Go:* kernel peak ≥ 0.05 of his MAD units, with CI excluding 0, in ≥ 30 % of naturalistic sessions.
- *No-go:* turn-level answers only (he took up her turn within 5 s).

**G3. Renewal identifiable, separately for body-keyed and word-keyed patches.**
- *Check:* first-minute return intake against time away, with person and phase controls; charades and story-telling first.
- *Go:* return intake rises ≥ 10 % per e-fold of time away (CI excluding 0).
- *No-go on topics only:* population r for topics (j2). *No-go on modes:* r learned live only, stated as unvalidated.

**G4. Patches form, beyond turn phase.**
- *Check:* stage-2 key objective on a 1 % slice; intake regressed on VAP state, turn position and lull phase first.
- *Go:* ≥ 64 patches with a residual within-patch decline of ≥ 15 % over their median dwell; median dwell 20 s–5 min.
- *No-go:* word-only topics plus 16 innate-form body modes.

**G5. Exact zero, literally.**
- *Check:* fp64 twins differing only in past need history (his stream and transcript fixed). For each currency, d_m = 0 from frame t₀. Compare every output (hazards, readouts, draft scores, snippet choice, episodic writes, adapter targets) for 10⁴ frames.
- *Go:* bitwise identical.
- *No-go:* cut the differing path.

**G6. World rate learned from experience.**
- *Check:* within sessions, does the realised rate of interactions 1–5 predict the predicted-margin threshold at exits in 6–9, beyond person and partner?
- *Go:* elasticity ≥ 0.2 (CI excluding 0).
- *No-go:* the 1-h rate is set by temperament. The 1-d to 1-y rates are kept but validated only live (stated). If live too (operator weeks) shows no downshift contrast, π moves all weight to 1 h.

**G7. M1 latency.**
- *Go:* 99th-percentile frame ≤ 40 ms with the full stack for 30 min; state process ≤ 1.5 GB.
- *No-go:* backbone d 768; memory forager only at draft rounds (already so).

**G8. Affiliation through A.**
- *Check:* A on the partner's read predicts the seat's own later approach acts beyond the partner's word embedding.
- *Go:* held-out gain ≥ 0.01 nats per act onset.
- *No-go:* add a word-to-listener-affiliation map trained on listeners' own bodies.

**G9. Principle-6 audit.**
- *Twin (before deployment):* at d_b = 0, scale the him_j stocks ×0 and ×50; mode choice and draft scores must be bitwise identical.
- *Live (first 30 operator sessions):*
  - bids/h regressed on his answer rate: slope ≤ 0;
  - intake/h ≤ leak;
  - in sated stretches, mode-choice log-odds on his laugh stock: \|slope\| ≤ 0.02 per SD, with CI inside ±0.05.
- *No-go:* s_ans = 0 for that life and inspect β_a for the bid act; if the sated slope fails, the twin has missed a path, so stop and find it.

**G10. Does MVR earn its place over sparsemax plus coverage?**
- *Check:* the stage-2 arm (§9.3).
- *Go:* hazard NLL ≥ 0.02 nats per topic-shift onset better, **and** signature 3 (travel) present only under MVR.
- *No-go:* the main forager becomes sparsemax plus coverage; MVR stays for memory and snippets.

**G11. Warm-up patches exist.**
- *Check:* within-patch intake curves after turn-phase control; fit the lag.
- *Go:* ≥ 10 % of used patches have ℓ̂ ≥ 10 s (CI excluding 0), concentrated in story-telling.
- *No-go:* ℓ ≡ 0 (the value-unit closed form still holds).

**G12. Unfinished business.**
- *Check:* within interactions, are topics left by the *partner's* shift while the speaker's predicted margin was positive returned to more often than topics the speaker left?
- *Go:* odds ratio ≥ 1.3, CI excluding 1.
- *No-go:* any exit resets the stock to the margin level (forced exits leave nothing unfinished); the signature is withdrawn.

**G13. Staying for someone, and its reciprocity.**
- *Check:* on Seamless, in the exit hazard, the coefficient on the partner's normalised margin s^his when her own margin is negative; then, within sessions, whether that coefficient grows after the partner's own forbearance earlier in the session.
- *Go:* the first stay-lengthening effect ≥ 0.2 log-odds reduction per unit s^his (CI excluding 0) → χ₀ fitted. The reciprocity step ≥ 0.1 → the F_j law is kept.
- *No-go:* first fails → loyalty off by default (χ ≡ 0), and staying for someone is again inexpressible (stated). Only the second fails → χ_j = χ₀ fixed (loyalty as temperament, not earned).

### 13.2 Open, stated plainly

- Currency-specific efficiencies a_im: no closed form; 3–4 Newton steps per patch inside the outer root.
- A travel matrix τ_ij (semi-Markov) instead of one τ₀.
- Risk-sensitive foraging (preferring variance under high deficit) [mem: Stephens]: not in the core.
- Whether inner patches obey the same renewal as topics.
- Whether χ_max = 0.5 is the right box.
- Whether loyalty should also slow her *search* (w₀) in his company. Not done, because it would make her stay with him rather than in a patch.
- The first-call wait is a fixed processing rule that needs approval.
- How exit kinds separate in x is untested.

### 13.3 What M2 cannot express

- **Devotion:** absorption in someone regardless of returns. Loyalty is bounded by χ_max < 1 and extends only stays she began for herself.
- **Going toward something for his sake:** approach on his behalf. It comes from the population prior and Claude, not from her forager.
- **Two patches at once** (talk about work while flirting): occupancy splits time, not attention.
- **Two partners present with separate relationships** in one moment: one context per moment.
- **A pang without a patch change:** affect not about the allocation of time.
- **Self-conscious states:** being seen and evaluated.
- **Joint affect beyond margins:** the co-forager's margins and his forbearance are all she has of "us".
- **Mixed feelings beyond mixed currencies.** The one felt conflict is the loyalty hold (c_loy).
- **Insight that permanently changes a patch:** only a capacity revision.

---

## 14. The scratch checks ([ran]; reductions, not evidence)

Directory: /tmp/claude-0/-home-user-affect/66fc132b-d639-5649-8220-f16715d5f728/scratchpad/m2/

**C1. Value-unit residence (c1_value.py).**
- CJ3's case (d = D = 1, ŝ = 3, a = 1, R = 0.2): closed form 0.35885, brute 0.35880. J4's value-unit formula ln(a S^val/R) with S^val = 0.5 gives 0.916. Fill time 0.405.
- 300 random 5-currency patches, 30 % with lags: max \|t − brute\| = 5.0 × 10⁻⁵ (the grid), max profit error 5.2 × 10⁻⁸.

**C2. Fenchel outer root (c2_fenchel.py, c2b.py).**
- N = 64, M = 4, 30 % warm-up patches.
- Φ strictly decreasing and convex on 900 points up to 3R\*, one sign change.
- R\* = 2.4113 in 5 steps; Φ′ by finite difference −2.198013 against −Z −2.198013.
- **Warm-up jump:** lag 1.5, entered only for R < 0.2387 with a stay of 2.01; without the lag, entered for R < 2.0 with the stay going to 0 continuously.
- In that draw none of the 20 warm-up patches was entered at R\* = 2.41: a rich world skips slow stories.

**C3. Rival and sparsemax (c3_rival.py, c3b.py).**
- 200 draws: old visited median 12 → 5 (IQR 3–8). At most 1 left in 7.0 % (median λ) and 18.5 % (best λ) of draws. Sparsemax support median 3 → 2 and 3 → 1.
- Equal a·S: shares 0.554 / 0.069 against sparsemax 0.5 / 0.5.
- Stocks ×0.05, 0.02, 0.01: visited 4, 2, 0, with w₀ 0.39, 0.58, 1.000 and R\* → R₀ = 0.2. Sparsemax support 1 throughout.
- τ₀ 0.25, 1, 4, 16: visited 2, 4, 9, 14. Sparsemax unchanged.

**C5. G1 calibration (c5_g1.py).**
- 200 sessions × 9 interactions × 210 s; lulls (rate 1/12 s, 4 s, intake ×0.05); bursty gamma-Poisson intake; exits decided 3 s into a lull; interaction ends censored.
- **NULL** (exit at a lull with p = 0.18, independent of depletion; 4,948 exits): old gate ratio 0.39, permutation p = 0.001 → **pass** (CJ2's finding reproduced). Risk-set matched ratio 1.00 [0.81, 1.19] → fail. Hazard −0.01 [−0.04, −0.00] → fail on the effect-size bar, though "p < .01" would pass.
- **MVT** (exit at the first lull after g < threshold × lognormal 0.25; 6,929 exits): matched 0.15 [0.13, 0.18] → pass; hazard −1.27 [−1.47, −1.14] → pass.
- Real effect sizes will be smaller. The bars (0.8; −0.3) are set between the two worlds.

**C6. Exact zero through the body (c6_zero.py).**
- A 64-d recurrent toy; twins differing in need history until t₀.
- Displayed output fed back: max output difference 3.8 at t₀ + 1, 0.93 at + 100, 6.4 × 10⁻³ at + 1,000.
- Efference copy: bitwise identical from t₀ + 1.

**C7. World rate over months (c7_worldrate.py).**
- 32 patches, 16 waking reads/day, bias-corrected EMAs, a 3× downshift after 150 days.
- Results as in §5.4's table.
- No hour on day 1 with nothing worth entering.
- Before the shift R₀ ≈ 2.1–2.2 against a poor-world settled realised rate of 0.71.

**C8. Loyalty (c8_loyal.py).**
- R\* = 3.2735.
- σ = 0.1, 0.2, 0.3, 0.5: stay ×1.19, 1.39, 1.63, 2.23; rate loss 0.12 %, 0.50 %, 1.18 %, 3.76 %; leaving margin (1 − σ)R\*.
- At R\* = 0 the subsidy is zero by construction.

**Not re-run here** (J4's, unchanged by the repairs, cited as J4's): C10's bond life (intake ≤ leak; bids fall with responsiveness) and C11's loss (realised 0.68 → 0.33; R₀ relearns over ~50 h at a 1-day EMA). C10's bids were valued in J4's amount-unit form. Under value-unit profits the ceiling argument (route 2) is unchanged; the bid counts would shift and are to be re-run with stage P.
