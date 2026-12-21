# Critic CCEI1, round EI: mathematics and depth

Critic CCEI1, 2026-12-21. This review covers EI1–EI6 against op-round-EI/00-brief.md (its Critique section followed as written) and the operator decision of 2026-12-21: at most three equations; learned, not derived; trained end to end on real interaction data; no named situations or behaviours; every objection with a repair. I read the decision, the EI brief, all six EI files (EI2 where it touches mathematics: §5.6–§5.9, §11.2, the floor table), CCEH1 in full with its token convention, the EH parents' display lines, EF1's where-list (for the two-rate step), and the top of report.md (summary and Report 133).

**My angle.** I re-derive the equations on one token footing, check identities and nestings, and place each operation against attention, SSMs, linear attention and fast weights, gated cells, memory networks, Kalman/Bayesian fast weights, latent-cause, TD and volatility models, and each new field's own literature.

**Method and limits.**
- Every identity marked ✓ was re-derived by hand in this review.
- Private algebra checks in /tmp/claude-0/CCEI1/ are **not evidence**:
  - len.py, len2.py: CCEH1's token script, unchanged, over every EH and EI display line; cslot.md: EH1-C/slot's lines with their predict written out (for the EI3 ruling);
  - checks.py: (a) EF1/EH1's two-rate step at a one-day gap in fp32 and fp64, against a stable form; (b) the expected bracket input E[Z²] in EI1's vol × td with the noise floor, against the repaired form; (c) EI3's shared Σ under row masks, against per-row Kalman; (d) EI6's momentum input on a gap step; (e) EI2's floor table, mean retention over one gap; (f) EI4's continuous-time likelihood on events quantised to a 0.1-s grid, against the interval-censored likelihood;
  - bf.py: the Benna–Fusi ladder in EI6's mass coordinates (column sums, spectrum, kernel·√t).
- **From memory, and said so where used:** Kulhavý and Zarrop 1993 (stabilised forgetting); Primiceri 2005; von Oswald et al. 2023 (mesa layer); Du et al. 2016 (RMTPP); Haslinger, Pipa and Brown 2010 (discrete-time rescaling); Haruno, Wolpert and Kawato 2001; Wolpert, Doya and Kawato 2003; Ghahramani and Hinton 2000; Benna and Fusi 2016; Eldar et al. 2016; Jordà 2005. No web pages were read this round; nothing below rests on a quotation.

---

## Equation count first (one footing), and longer or shorter

**Convention.** CCEB1's, as kept through CCEH1: one rule on a stacked state counts once; a recurrence, or a selection that changes state, is an equation; a ring buffer, a cumulative sum, a histogram count, a stated MLP, a stated linear recurrence and a no-gradient ratio of linear running sums are primitives; a per-setting table of closed forms counts with its line; c_ℓ counts with the line that uses it. Ratios on CCEH1's len.py are the comparable quantity.

**Rulings on the comparators the brief asks for** (EI3–EI6: "the shortest EH design covering the same ground"; I rule on each designer's choice):
- **EI3.** The designer reports −13 % against EH1-C (354) and +59 % against td-C as EH1 displays it (193). Neither is the same ground: EH1-C also carries the J-writer joint step and the leave-one-out marginal; td-C hides its predict in the where-list and has a TD target. **Ruled comparator: EH1-C/slot (one write per seat, per-slot certainty, lived target) with its predict written out as (1C) writes it,** 78 + 35 + EH1's read 156 = **269** (cslot.md). **EI3 is +14 %.**
- **EI4.** No EH design has intensities (CCEH1's "what no entrant represents"). The designer's nearest ground, a state stepped exactly over gaps and read into both futures, is fair. **Accepted: EH4-C (223), +27 %;** on EH1's compact transcription of the same lines (193), +47 %.
- **EI5.** No EH design reads him through her generator. **Accepted: EH1-S (273), a first-order state forecasting both people from both seats, +41 %.**
- **EI6.** The designer counted with EH1's own script (EH1-S = 246), which is not the common footing. **On CCEH1's script: EH1-S 273; EI6's primary form (1) + (3) 245, −10 %; with the momentum arm 307, +12 %.** The ruled comparator (EH1-S, which it nests) is right.

| Design | Count | Comparator | Designer's figure | Common footing (this review) | Serious | Minor | Out? |
|---|---|---|---|---|---|---|---|
| **EI1** code base v4 | **3 per setting** (S, C, cause, vol, td-spread, td-C slot and delta, vol × td, **cause × td** now supported) | EH1 (and EH3 for cause × td) | S, C identical; cause −0.7 %; vol × td +2.0 %; cause × td +3.7 % (labels normalised) | **S 273 =, C 354 =; cause 298 vs 300 (−0.7 %); vol 278 =; td 257 =; td-C 193 =; vol × td 303 vs 297 (+2.0 %); cause × td 316 vs EH3's 299 (+5.7 % raw, +3.7 % label-normalised)** ✓ | 2 | 3 | no |
| **EI2** harness v8 | exempt | EH6 | — | — | 0 | 2 | — |
| **EI3** dyadic coupling | **3** (coupling, joint certainty, read) | ruled: EH1-C/slot with its predict (269) | −13 % (EH1-C), +59 % (td-C) | **307: +14 % vs ruled; −13 % vs EH1-C; +59 % vs td-C** | 1 | 3 | no |
| **EI4** continuous-time events | **3** (flow and jump on (c, c̄, ρ), compensators, read) | EH4-C (accepted) | +27 % | **283: +27 % vs EH4-C; +47 % vs EH1's td-C** ✓ | 1 | 4 | no |
| **EI5** internal models of the other | **3** (stacked slots, her manner, read) | EH1-S (accepted) | +41 % | **384: +41 % vs EH1-S; +72 % vs EH4-C** ✓ | 1 | 3 | no |
| **EI6** persistence | **3** (chain, momentum arm, read); primary form 2 | EH1-S (accepted) | −6 % / +15 % (on EH1's own script) | **primary 245, −10 %; full 307, +12 %** (line (3) = EH1's (3), 156 tokens, identical ✓) | 1 | 3 | no |

**Verdicts on the count.**
- **None is out.** Every operation is three display lines per setting or arm, and every hidden object I could find is a listed primitive.
- **EI1 kept every line it owns identical token for token;** its two hosted growths (+2.0 %, +5.7 %) are each one critic's repair. That is again the strongest result a deepening round can give.
- **The new fields are longer than the ground they enter, except EI6's primary form,** which is shorter than the setting it nests by one line. EI5 is the longest operation in the competition (384): the MOSAIC responsibility written inside line (1) and the mixture read are its price, and nothing is hidden.
- **Rulings on the designers' open counting questions:**
  - **EI4's straight-through threshold** is a primitive (Bengio et al.'s estimator) and the tracker passes CCEH1's four conditions, **provided the surrogate's temperature T_e is a fixed constant** (EI4-m3 below). Learned, T_e receives a gradient from a forward pass that does not depend on it; that is an artefact, not a parameter.
  - **EI5's line (1) on the stacked Z counts once.** The three slots share one functional form with different index maps (source frame, head seat, role). The order-1 overwrite of slot ⋄ is a flag. ✓
  - **EI6's h and h_w are one line at two arguments,** as c and c_w are. **The yield is a primitive** (a clip whose excess has a destination); (2S) counted as a line in EH1 only because S was a separately stored state. ✓
  - **EI3's lag filters** are the brief's listed "linear recurrence". ✓
  - **EI1's three running normalisers** (ŵ_f, the outlook scale, d̄²) are no-gradient ratios of decayed linear sums: primitives, count 3. ✓

---

## EI1: the map code base v4, frozen for training

### Strongest form

**The one code base on which every map, cause, TD, changeability and precision family is a three-line setting, with every numerical defect the EH critics found either removed or bounded by a test, and EH3 now a supported setting on one observation model.** Re-derived:
- **Identity 9′ and the guard** ✓. The relative error of q_j/(1 − s_j) is ≈ ε·cond(I + ΠB)·(1 + x_j); with two dominant writers on one slot cond ≈ πΣ̄, so the factors multiply. The direct solve's error is ε·cond(I + ΠB^{(−j)}), well conditioned beside a held slot. The 2.2·10⁻¹⁵–1.1·10⁻¹⁴ figures match CCEH1's j10c.py.
- **Identity 15** ✓. s_j = Σ̄_j a_jᵀGa_j ≥ 0 (G = Π^{½}(I + Π^{½}BΠ^{½})⁻¹Π^{½} is symmetric PSD), Σ_j s_j = tr((I + ΠB)⁻¹ΠB) = Σ_k λ_k/(1 + λ_k) < J, so at most J slots pass 0.99 for J ≤ 98. A fixed-shape top-J guard therefore covers every flag. The safe denominator keeps the unselected branch's gradient finite; the two branches agree in exact arithmetic at 0.99, so the switch is continuous to rounding.
- **Identity 19 (generation-stamped ring)** ✓. A record at step g is overwritten at g + N ≥ g + span + L, past the end of every chunk that may read it; later records are masked by generation; a recompute rewrites identical values. It needs one forward–backward per chunk of a stream (truncated BPTT, as specified).
- **Identity 21 (segmented block)** ✓ **under one condition the file implies but does not state:** ring records are data (birth contexts stored in fp16 and read by heads recomputed at closing), so holding earlier segments by reference changes no gradient. If any record ever carried a graph to its producer, references to first-forward tensors would cut it.
- **Identity 16** ✓ (asymptotically, ratio of expectations): the running normaliser makes E[z_f²] ≈ 1 for any lag structure if the epistemic part is calibrated, and equals EH4's scale for i.i.d. frames.
- **Identity 18** ✓ through A(τ) (see m2 for L). **Identity 20** ✓ (CCEH1's algebra, the φ factor on slow rows).

### Serious objections

**EI1-S1. vol × td: the noise floor is applied inside the (1 − κ)-standardisation, so E[Z²] ≈ 1 − κ wherever the floor binds, and with unclocked evidence κ ≈ 1 on slow rows. The bracket then drives A to its floor exactly on the rows the floor was added for.** (This partly revises CCEH1's own EH1-m3 advice; see the repair.)

*The algebra.* κ(X) = 2√X/(√X + √(X + 4)) is the Riccati steady-state gain of a random walk with process variance X·r against noise r (✓: it equals (√(X² + 4X) − X)/2). The predictive variance of y is r/(1 − κ), so Z = (y − M̄)√((1 − κ)/r) is standardised. v4-9 replaces r by ŝ^A = max((1 − γ²)ω + γ²Ŝ^A, d̄²_g), with d̄²_g a running mean of δ² itself, that is of the **predictive** variance. Where the floor binds,
- E[Z²] = (1 − κ)·E[δ²]/d̄² ≈ 1 − κ (checks.py (b): 0.73, 0.38, 0.084, 0.010 at X = 0.1, 1, 10, 100);
- the bracket [(ς̃Z)² − c_ℓ] has mean ≈ −κ·c_ℓ < 0, so A falls until κ → 0, i.e. to floor_𝒜, whatever the row's true changeability;
- and v4-9 computes X from π = m/((1 − γ²)ω) **without** φ^TD. On the slowest row (1 − γ ≈ 2.4·10⁻⁴) that π is ≈ 1/(2(1 − γ)) ≈ 2,000 times the clocked one, so X ≫ 1 unless e^AΔt is tiny, κ ≈ 1 − 1/X, E[Z²] ≈ 1/X, and the bracket is ≈ −c_ℓ at every step. The same κ ≈ 1 also makes the content write TD(0) at step size ≈ 1 on slow rows (no averaging over visits), and ∂κ/∂A ≈ 1/X → 0, so A has almost no lever on the content it is meant to govern.

*Why CCEH1-m3's "π without φ in X" was wrong.* The Riccati fixed point is itself the balance of process noise against **accumulated** per-step information; it assumes independent observation noise each step. Successive TD targets on a slow row share their bootstrap, so the effective noise per step is larger by ≈ 1/(1 − γ). The steady state inherits the overcount that `td_evidence` removes for the C settings.

*Repair (where-list only; no line, (2·tA) loses its φ factor so it returns toward EH1's 297 tokens).*
- X from `td_evidence`'s clocked π (EH4-A's form, φ^TD in π);
- **floor the predictive variance, not the noise:** Z = (y − M̄)/√max(ŝ^A/(1 − κ), d̄²_g), with ŝ^A the model noise;
- **drop the separate φ^TD on the bracket:** with clocked X ≪ 1, κ² ≈ X ∝ φ already supplies the level-3 clock (HGF scales the level-3 step by the level-2 gain); keep the bracket clock only as the labelled arm `clock = bracket`, under Rule A;
- **test `voltd.floor_unbiased`:** a stationary row with the floor binding, κ ∈ {0.1, 0.5, 0.9}: mean bracket 0 ± 0.02 c_ℓ; and `voltd.bracket` in the switching case at γ ∈ {0.9, 0.999}.

**EI1-S2. The S setting's exact two-rate step, inherited unchanged from EF1, returns NaN in fp32 on a one-day gap whenever the learned plastic rate exceeds the elastic one. EI6's claim is confirmed, with a far lower threshold than it states.**

*The algebra.* EF1 forms σ = γ·e^{−Δtρ} and χ = γ r_ζ Δt φ₁(ρΔt) with ρ = r_λ + r_ζ − r_γ and φ₁(x) = −expm1(−x)/x. If ρ < 0, e^{−Δtρ} and φ₁(ρΔt) grow as e^{Δt|ρ|} while γ = e^{−Δt r_γ} underflows: in fp32, inf·0 = NaN once Δt|ρ| > 88.7 and Δt r_γ > ≈104 (fp64: 709 and 745). checks.py (a), r_γ = 10⁻² s⁻¹, r_λ = r_ζ = 10⁻³ s⁻¹, Δt = 1 day: fp32 gives σ = χ = NaN; fp64 gives 0 where the true values are 9·10⁻⁷⁶ and 1.1·10⁻⁷⁶. Nothing in the parametrisation keeps the elastic part faster than the plastic one; the gap law reaches one day; the state is fp32. The "alive" gate would stop the run, and S is the code base's first setting.

*Repair (three code lines; no line of the operation changes).* With a = r_λ + r_ζ, d = r_γ:
- σ = e^{−Δt·a} directly;
- χ = r_ζ·Δt·e^{−Δt·min(a, d)}·φ₁(|a − d|·Δt), with φ₁ evaluated only on non-negative arguments (it lies in (0, 1]);
- this equals r_ζ(e^{−Δt d} − e^{−Δt a})/(a − d) for either sign of a − d (✓), and checks.py (a) gives 0 (fp32, correct underflow) and 9.0·10⁻⁷⁶ (fp64);
- **test `s.long_gap`:** fp32, Δt ∈ {1 h, 1 day}, ρ of both signs, against an mpmath reference and finite gradients.

### Minor objections

- **EI1-m1. §3.2 omits the guard's real cost: rebuilding B^{(−j)}, not the solves.** Rebuilding one J × J matrix from the fp64 inputs costs ≈ J²K multiply-adds, so J candidates cost ≈ J³K ≈ 1.3·10⁵ per packed row at J = 10, K = 128, against ≈ 3·10³ for the J solves. *Repair:* the exclusive-sum construction of identity 10 applied to slots: prefix and suffix cumulative sums P_{<j}, S_{>j} of Σ̄_s a_s a_sᵀ in slot order, so B^{(−j)} = P_{<j} + S_{>j} with additions of non-negative terms only (keys are sparsemax, Σ̄ ≥ 0), ≈ 2KJ² + J³ per row, no subtraction, no cancellation; restated in §3.2 with the packed-row count.
- **EI1-m2. Identity 18 is exact through A(τ) but not through L.** L maps 65 channels to 69 with mixing; the between-cause deviations are fully correlated across channels within a cause, so Var_j(L A(M_j − Mq)) = Σ_j q_j (LA(M_j − Mq))², which differs from (L ⊙ L)Σ_j q_j(A(M_j − Mq))² by the cross-channel terms. The file chose the outer form for cost (§3.2) but still calls it exact. *Repair:* apply L inside for the top 8 causes by q (≈ 80 k multiply-adds per horizon), with the remainder by L ⊙ L; or keep the outer form and label identity 18 "exact through A(τ); diagonal through L".
- **EI1-m3. Identities 19 and 21 need their conditions stated as tests.** *Repair:* `ring.records_detached` (no record requires gradient) and a note that one forward–backward per chunk of a stream is assumed (no gradient accumulation across a stream's chunks).

### Expressivity

Unchanged from CCEH1: EI1 nests GDN-λ/γ/κ, Longhorn and EE1 by flags, and holds the only exact joint J-writer Kalman step with the leave-one-out marginal. td-C/delta is Kalman TD (Geist–Pietquin) with ADF's diagonal projection and an evidence clock. cause × td is the CRP mixture of successor-like outlooks on one observation model. What it still lacks is exactly what EI3–EI6 add: an explicit coupling structure, intensities over time, a reading of him in her own generator's coordinates, and intrinsic multi-timescale persistence under one address.

---

## EI2: harness v8 (exempt; only where it touches the mathematics)

Re-derived and correct: the floor table (mean retention over one gap 0.986, 0.921, 0.627 by checks.py (e); 0.74/0.57, 0.12/0.02 and 2·10⁻²²/4·10⁻⁴¹ over a training life; e^{−52.1} over a year at 1/week); the log-rate code 0.380 = ln 7/ln 168; 1 − 0.975⁴⁰ ≈ 0.64 and 1 − 0.975⁵⁵ ≈ 0.75; the closed-form c(ℓ) column (0.92054 at ℓ = 2); the five-cell joint (pull, floor) row.

- **EI2-m1. Rule A's grid pools floor levels inside the keep-set cells.** 𝒞₀ = 5 × [keep unset × (pull, floor) (5) ∪ keep set × budget (3) × criterion (2)] crosses the (pull, floor) cell only with "keep unset", so every keep-set cell pools all five (pull, floor) cells, against the rule printed beside it ("never pooled over floor levels"). *Repair:* cross keep-set cells with the (pull, floor) cell (5 × (5 + 30) = 175 cells, most underpowered and then labelled so), or print "keep-set cells pool the floor" as a stated exception.
- **EI2-m2. Pending rows to carry.** *Repair:* [P-EI1] rows for EI1-S1 (`voltd.floor_unbiased`, X from clocked π) and EI1-S2 (`s.long_gap`); [P-EI3] Σ per write group (EI3-S1); [P-EI4] the interval-censored likelihood (EI4-S1).

---

## EI3: a state of who moves whom

### Strongest form

**An online, mean-reverting time-varying-parameter local projection of both people's futures on both people's lag summaries, with a joint matrix-normal posterior, trained end to end: a recursive-least-squares fast weight (the "mesa layer" family) with delayed multi-horizon targets and a learned population prior.** Re-derived:
- **Matrix-normal = per-row Kalman** ✓ when every row is written with the same weight: per-row covariance ω_rΣ and noise ω_r/π give the gain ω_rΣx/(ω_r/π + ω_rxᵀΣx), in which ω_r cancels.
- **The predict is the exact AR(1) prior** ✓: Γ_t = Γ₀ + a(Γ_{t−1} − Γ₀) + w, w ~ MN(0, ω, (1 − a²)Σ₀), gives Γ̄ and Σ̄ = a²Σ + (1 − a²)Σ₀; exact over Δt (a₁a₂ and a₁²a₂²).
- **Positivity** ✓: Σ̄ ≽ (1 − a²)Σ₀ ≻ 0, and the rank-1 downdate leaves xᵀΣx = lev/(1 + π·lev) > 0. In fp64 the subtraction loses ≈ ε·π·lev relative digits, harmless to π·lev ≈ 10¹². (The file's "Σ ≼ max(Σ_{t−1}, Σ₀)" is not a Loewner statement; λ_max(Σ̄) ≤ max(λ_max(Σ_{t−1}), λ_max(Σ₀)) is what holds.)
- **Stability** ✓, and a strength: one Γ per horizon bin is a local projection (Jordà), so no forecast iterates Γ, and no explosive VAR root can arise however Γ moves.
- **Read** ✓: ω(1 + xᵀΣx) is the matrix-normal predictive variance; the actor and partner parts and their quadratic forms are exact decompositions.

### Serious objection

**EI3-S1. The masks break the matrix-normal identity the design rests on. Σ is shared by all 130 rows of a bin and downdated at full evidence, while m multiplies only the innovation, so rows written at m < 1 get a shrunk, non-Bayesian gain and rows written at m = 0 become overconfident.**

*The algebra.* For a row with write weight m_r, the Kalman step is the one with evidence m_rπ: gain Σ̄x/(1/(m_rπ) + lev) and its own downdate. Line (1) instead gives m_r·Σ̄x/(1/π + lev) and the one shared downdate. So:
- at m_r = ½ the gain is wrong (checks.py (c), one step: 0.22 against the Kalman 0.41);
- at m_r = 0 the row's mean stays put while its covariance shrinks with every other row's write. After 50 writes in a 5-dimensional toy, the read's factor 1 + xᵀΣx for an unwritten row is 1.007 against the true 2.42 (checks.py (c)): the read's variance is understated, and when the row is written again its gain is too small.
- **Where this happens is not rare.** The K4 shares (0.4, 0.2, 0.4) draw `k4_write` per group at 0, ½ or 1 on every stream, `self_write` likewise on her rows, and presence differs by channel group. Identity 1 holds only on streams where all of these are equal.

*Repair (one rule on a stacked state; still three lines).*
- Move m into the evidence per **write group**: π_g = m_g·π, with groups g = {her rows; his rows × K4 group}, and give each group its own Σ_g (Γ unchanged; the update for a row in group g uses Σ̄_g and π_g). Presence enters as the group's presence share. Exact matrix-normal within each group.
- Its cost is 5 Σ per bin (≈ 0.58 M fp64 numbers per stream, ≈ 0.3 GB per boundary at B = 64), so the lean main arm is **Σ per person** (the file's own `cov_per = person`), with π scaled by each person's mean m, plus a logged diagnostic: the read's coverage on rows with m = 0.
- **Tests:** `coupling.group_kalman` (each group equals per-row Kalman with evidence m_gπ, fp64, 10⁻¹²); `coupling.masked_coverage` (unwritten rows keep Σ̄'s width).

### Minor objections

- **EI3-m1. "Contains EH1-C as a special case" holds only at one corner.** Identity 2 needs one-hot x̃ (so the intercept column off, a third flag), diagonal Σ, and the information-form pull, an alternative line that the file does not display. It then gives EH1-C/slot at J = 1. EH1-C's joint J-writer step, its leave-one-out marginal and its per-row certainty are not inside EI3, and EI3's shared full covariance is not inside EH1-C. *Repair:* state the lattice. Both are projections of a per-row, full-covariance, J-writer recursive least squares. **EH1-C is its per-row diagonal projection,** which is why it needs the leave-one-out marginal. **EI3 is its J = 1, shared-across-rows projection,** whose block downdate Σ − Σ̄Xᵀ(Π⁻¹ + XΣ̄Xᵀ)⁻¹XΣ̄ is exact and needs no leave-one-out at all. Display the information-form pull if it is a nesting arm.
- **EI3-m2. The "Primiceri limit" is not Primiceri's.** With a ≡ 1 on Γ and Σ̄ = a²Σ + (1 − a²)Σ₀, the predict is a random walk with state-dependent process noise Q_t = (1 − a²)(Σ₀ − Σ_{t−1}), which is ≽ 0 while Σ ≼ Σ₀. That is Kulhavý–Zarrop stabilised forgetting, which is bounded. Primiceri's coefficients have a constant Q, so Σ̄ = Σ + Q and unexcited directions wind up without bound. *Repair:* rename identity 3's limit; if the literature's limit is wanted, add `pull_form = rw` (Σ̄ = Σ + (1 − a²)Σ₀) as a labelled arm, with the windup stated.
- **EI3-m3. "Posterior concentration is the stability" (the rotating arm) conflates certainty with dynamics.** In coordination dynamics, stability is the relaxation rate of the relative phase after a perturbation (the potential's curvature), not how surely its coefficient is estimated. *Repair:* label the logged quantity "certainty of the phase relation". A stability reading would be the response of Γ's phase to its own deviations, which the state does not hold, and is said to be absent.

### Expressivity

Against **attention**: no retrieval; a consolidated, partialled, carried coefficient. Against **SSMs**: the lag bank is a diagonal SSM, but the state above it is second-order (129² statistics) and re-estimated per pair. Against **linear attention, DeltaNet and Longhorn**: same outer-product write with a full inverse-covariance preconditioner, the mesa layer's recursive least squares (from memory), with forgetting toward a learned population (Γ₀, Σ₀) at a context-set rate. Against **Kalman fast weights (EH1-C, KDN)**: the lattice above. Against **TVP-VAR and APIM**: online over 100-ms frames, with learned projection, lags, prior and rates. It drops Primiceri's stochastic volatility and contemporaneous relations. Its lagged actor and partner blocks are the over-time (cross-lagged) APIM, not the cross-sectional one. Against **Ferrer–Helm**: approximate, as the file says. Against **latent-cause, TD and volatility models**: none of them, which is the gap it fills. **The gap is real:** no other entrant holds a signed, partialled slope of one person on the other with its certainty.

---

## EI4: when each person's next change comes

### Strongest form

**A fixed-size, event-driven continuous-time state whose read is the exact compensator of a marked point process for both people, exact over any gap, with what counts as an event learned from the forecast.** Re-derived:
- **The flow** ✓. In coordinates g = c − c̄ and d̄ = c̄ − c₀ it is two independent exponential decays, so it is the exact flow of the linear ODE c′ = −δ(c − c̄) − r̄(c̄ − c₀), c̄′ = −r̄(c̄ − c₀). E1 (the semigroup) follows, since ρ is constant between events.
- **E3** ✓: c(s) = c₀(1 − e^{−r̄s}) + c̄(e^{−r̄s} − e^{−δs}) + c·e^{−δs}, every coefficient ≥ 0 when δ ≥ r̄.
- **Line (2)** ✓: Λ is ∫₀ˢ λ exactly; λ = b + wᵀc(s) ≥ b_min.
- **Consistency across horizons** ✓: Λ_t(s₁ + s₂) = Λ_t(s₁) + Λ_{t+s₁}(s₂) without events, by the semigroup.
- **The "next event of any type" score** ✓ is a proper conditional log score for each start (competing risks), and a sum of proper scores is proper.
- **The Hawkes nesting** ✓ at c̄ ≡ c₀ ≡ 0 with an additive jump (but see m2).

### Serious objection

**EI4-S1. The likelihood is the continuous-time density, but the events live on a 0.1-s grid at rates where λΔt is not small. The fit is biased, ties are mis-scored, and the file's own calibration test (time-rescaled KS) fails by construction.**

*The algebra.* Events are indicators on frames, so an event time is known only to within its frame, and several marks fire in one frame (the file expects an event of either person in about half the frames). The bank's top mark is 2 s⁻¹; the summed rate behind "the next event of any type" is ≈ 8 s⁻¹, so λΔt ≈ 0.8. Under the density form log λ(T) − Λ(T) with T on the grid, the rate is underestimated. checks.py (f), a constant-rate process recorded on a 0.1-s grid: the density-form estimate is 0.487, 1.81 and 5.51 for true rates 0.5, 2 and 8; the interval-censored estimate is 0.500, 2.00 and 8.01. Ties have no density at all. Time rescaling of grid data needs its discrete correction (Haslinger, Pipa and Brown 2010, from memory), so the KS check would report miscalibration that is an artefact of the likelihood.

*Repair (same line (2); no new line).*
- **Score the frame-resolution likelihood of the same continuous process:** with ΔΛ^k_n the compensator over frame n (from line (2), Λ(nΔ) − Λ((n − 1)Δ)), the per-start term is −Σ_{n<N}Σ_kΔΛ^k_n + Σ_k[ε_{k,N} log(1 − e^{−ΔΛ^k_N}) − (1 − ε_{k,N})ΔΛ^k_N], censored as now. This is exact for a continuous-time process observed per frame, handles ties, and is exact at every decimation (ΔΛ over kΔt).
- **The rate bank's percentile** p_m(k) = 1 − (1 − e^{−k r_m Δt}), the same law, instead of 1 − k r_m Δt.
- **Calibration:** discrete-time rescaling (Haslinger et al.) per type.
- **Tests:** `pp.grid_unbiased` (a constant rate on the grid is recovered at 0.5, 2 and 8 s⁻¹ within 1 %); `pp.ties` (co-firing marks scored as their product).

### Minor objections

- **EI4-m1. r̄ ≡ 0 is drawn (pull-off cell; held units under exempt), and −expm1(−r̄s)/r̄ is then 0/0.** TE4 checks the value; a `torch.where` over it still gives a NaN gradient. *Repair:* the double-`where` form (r̄_safe = 1 where r̄ < ε; the value s − r̄s²/2 there), and TE4 extended to the gradient.
- **EI4-m2. N-H is exact only when at most one mark fires per frame.** ε̄ = min(1, Σε) clamps, and the nested rate bank makes co-firing common: a large change crosses several thresholds. *Repair:* under `jump = additive`, ε̄ := 1 and z := Σ_k ε_k α_k; TE5 with co-firing marks.
- **EI4-m3. T_e learned through the straight-through surrogate.** The forward does not depend on T_e, so its gradient only moves the fictitious surrogate and drives T_e to its box. *Repair:* T_e a fixed constant (the file's own fallback), which also settles the count ruling above.
- **EI4-m4. Kinship wording.** Mei and Eisner's c̄ is constant between events; EI4's c follows c̄'s drift (the ODE above). That is a different, valid model; "relaxes toward its moving level" would instead carry a factor δ/(δ − r̄). *Repair:* say "tracks its level's drift and relaxes to it at δ", and call N-C kin, as the file already does.

**On the brief's questions.** The learned threshold is not differentiable (a rank selection); its surrogate is a primitive with T_e fixed; the event set is piecewise constant in the convolution's parameters, which is why `mark_grad = forecast_only` is the honest arm. The compensator is closed-form and correct. Horizons are consistent.

### Expressivity

Against **attention, Transformer Hawkes and self-attentive Hawkes**: a fixed state and a closed compensator, against a growing cache and Monte-Carlo integrals. Against **SSMs**: a selective SSM whose selection is a hard, rank-thresholded learned change, with a two-level flow and an intensity read; no SSM has a hazard. Against **RMTPP (Du et al. 2016, from memory)**: also closed form, but one exponential per inter-event gap; EI4 has 256 two-exponential units per type. Against the **neural Hawkes process**: its flow with non-negative cells and a linear read, so Λ is exact; inhibition survives through the jump. Against **neural CDEs**: a jump ODE driven by the counting process, with the dt part solved exactly, causal live. Against **EH4**: the Laplace-transform remark is right; seven Laplace points do not determine the first-passage law. **Limit:** no associations, no certainty; between events every unit's contribution has at most one extremum, so delayed responses need many units.

---

## EI5: reading him through her own model

### Strongest form

**A role-masked, three-slot predictive-coding filter whose observation model is her own learned generator: his frames enter only as errors of her forward models, through their paired inverses, and his futures are decoded by her generator with her manner; a second slot in his seat is a model of her that only his forecasts see.** Re-derived:
- **One rule on a stacked state** ✓ (count ruling above).
- **`inverse = bayes`** ✓ is one Gauss–Newton/MAP step with prior covariance I: (JᵀWJ + I)⁻¹JᵀWε. With `gen = linear` it is a Kalman measurement update with a fixed prior covariance, not a Kalman filter, since no covariance is propagated. "A deep Kalman / EKF filter" (§6.2) overstates it; "a fixed-prior-covariance measurement update" is exact.
- **Stability** ✓: G is bounded (tanh hidden layer, linear output), Z^∞ = 3·tanh(·), A < 1, so Z is bounded; with Ẽ near a weighted pseudo-inverse, ∂Z_t/∂Z_{t−1} ≈ (I − κẼϖJ)A is a contraction.
- **The horizon-tempered read** ✓: softmax(log p + ψ(τ) log(q/p)) interpolates prior and posterior responsibilities by horizon.

### Serious objection

**EI5-S1. Order 1 is a flag, not a nesting, so a null cannot be read as "the second-order slot adds nothing", and a gain cannot be read as "a model of her that lags or updates selectively".**

*The algebra.* Order 2 differs from order 1 in two ways at once: ⋄ is written with his seat's gains, and his seat **loses** z^∘ (it "never reads z^∘ at order 2"). For order 2's function class to contain order 1, the heads would have to give ⋄ the same gains and dynamics as ∘ from c^• instead of c^∘. By induction z^⋄ = z^∘ makes x^• a seat permutation of x^∘, so this needs the shared context MLP to be invariant to the seat permutation and the heads to ignore the role bit. That corner removes the distinction between seats everywhere, not only in ⋄. So:
- the two orders are non-nested classes;
- order 2 can win or lose for a reason unrelated to ⋄: removing her actual state from his seat is an information restriction;
- §1's attribution ("a gain on order 2 means a model of her that lags her or updates selectively predicts his responses better") does not follow.

*Repair (a reading arm; Z stays three slots, the count stays 3).*
- **Add `order = 2+`:** his seat reads (z^•, z^∘, z^⋄) and her seat reads (z^∘, z^•), as now. Order 2+ **contains order 1 exactly** at Π's weights on z^⋄ = 0 and ⋄'s heads unused, a parameter nesting.
- **Read the three as:** 2+ against 1 is what ⋄ adds beyond her actual state; 2 against 2+ is the price of the restriction.
- Rule A's tie-break on a null between 1 and 2 becomes "order 1 by parsimony, labelled non-nested".
- **Test `order.nest_2plus`:** with ⋄'s read weights at 0, order 2+ equals order 1 bit for bit.

### Minor objections

- **EI5-m1. Responsibilities over 65 standardised channels are near one-hot,** so non-selected forward models get almost no gradient: the module collapse the file names (objection 8) with only a log as repair. *Repair:* a learned likelihood temperature, q = softmax(log p − ½ψ_q Σ ρ_ℓ(·)), with ψ_q ∈ (0, 1] a head on c (a projection), equal to MOSAIC at ψ_q = 1. It is the line-(1) analogue of the read's ψ(τ) and of EH3's φ-tempering; no balancing loss, the objective stays one likelihood.
- **EI5-m2. What the pairing term identifies.** G_k: ℝ³² → ℝ⁶⁵, so no right-inverse exists. L_pair drives κẼϖ toward a weighted left-inverse gain of G_k's Jacobian (a Kalman-like gain, ẼϖJ ≈ κ⁻¹I on the latent), and the latent is identified only up to permutation and the per-coordinate scale that ‖Ẽ‖₂ ≤ 1 and Z^∞'s bound leave. **Also, the initialisation (Ẽ = pinv(J) at 0) violates ‖Ẽ‖₂ ≤ 1** whenever σ_min(J) < 1. *Repair:* say "left-inverse gain"; initialise Ẽ = pinv(J)/max(1, ‖pinv(J)‖₂) and let κ ⊙ ϖ carry the scale; test that the initial Ẽ satisfies the bound.
- **EI5-m3. "MOSAIC's inverse" is a controller,** mapping a desired state to a command. EI5's Ẽ is a recognition (amortised measurement-update) gain. The social reading of MOSAIC in Wolpert, Doya and Kawato 2003 recognises others through one's forward models' errors, which is EI5's responsibility, not its Ẽ. *Repair:* call Ẽ an "inverse of her generator (recognition gain)", and the nearest formal kin a switching observation model with amortised gains (Ghahramani–Hinton without a carried regime).

### Expressivity

Against **attention**: generated keys (forward-model predictions) over a fixed bank, not stored encodings. Against **SSMs**: input only as an error through an inverse tied to the output map, with a nonlinear, content-dependent decay target. Against **fast weights**: β is a delta rule on the generator's output. Against **gated cells**: a GRU's interpolation plus a predictive-coding correction. Against **memory networks**: procedural, not episodic, addressing. Against **Kalman fast weights**: no covariance state. Against **ToMnet**: the mental-state embedding is in her generator's coordinates, not free. Against **BToM and I-POMDPs**: no planner, no belief over beliefs; level 2 as a point state. **It is the only entrant whose representation of him is constrained by her own body model,** and the only one with a second-order quantity; both are real additions.

---

## EI6: a chain under every association, and a slow mode of her own errors

### Strongest form

**A compartmental (positive, Metzler, tridiagonal) multi-timescale flow under every association, stepped exactly by the matrix exponential, written by EH1-S's delta rule at a learned depth, with time-varying transfer between levels: Benna–Fusi's consolidation chain as a trainable layer that nests EH1-S at m = 2 in fewer lines.** Re-derived:
- **I1** ✓: for the lower-triangular generator [[−a, 0], [r_ζ, −d]], e^{ΔtL} has off-diagonal r_ζ(e^{−Δt d} − e^{−Δt a})/(a − d) = γ r_ζ Δt φ₁(ρΔt) with ρ = a − d, which is EF1's χ; σ = e^{−Δt a}. **The overflow note is right** (EI1-S2): in fp32 the threshold is Δt|ρ| > 88.7, not EI6's −709 (which is fp64's).
- **The m = 2 nesting** ✓ with U = (S, M − W₀ − S): the write lands in level 1, the yield moves the clip's excess to level 2, and the visible map is W₀ + 𝟏ᵀU, which reproduces (1S) and (2S) with M̄ = W₀ + 𝟏ᵀe^{ΔtL}U.
- **Benna–Fusi's coordinates** ✓: U is the mass (charge) coordinate q_k = C_ku_k, not BF's u. In it, BF's chain has (L)_{k+1,k} = γ_k/C_k, (L)_{k,k+1} = γ_k/C_{k+1} and zero column sums, which is exactly EI6's `reciprocal` arm. `top` reads q₁ = C₁u₁, BF's weight up to a constant.
- **I2** ✓: Metzler with non-positive column sums gives a non-negative, sub-stochastic e^{ΔtL}; the off-diagonal products a_kb̃_k ≥ 0 make L diagonally similar to a symmetric matrix, so its spectrum is real. Products of such steps stay non-negative under time-varying L.
- **I3** ✓: the uniform leak commutes, so ‖e^{−Δtλ}e^{ΔtL}‖₁ ≤ e^{−Δt r_min}. **I4** ✓: 𝟏ᵀL = 0 conserves mass.
- **I5** ✓ in form: under `top` the kernel is e₁ᵀe^{tL}e₁ = Σv_{1k}²e^{λ_kt} after symmetrisation, completely monotone. bf.py: kernel·√t is flat (0.448 → 0.433 → 0.441) from 1 s to 10⁴ s at m = 6, ρ = 2√2; beyond the deepest timescale it plateaus at the stationary share C₁/ΣC_k until the last leak. Under `sum` or `learned` the kernel stays positive but need not be completely monotone.
- **Against diagonal SSMs** ✓: for fixed couplings the chain is a positive diagonal SSM in Cauer form (same completely monotone kernels as the Foster form), and the file says so. The difference is real only through time-varying transfer (deepening one trace without ageing others), the yield, and per-level access for the operator's rows.

### Serious objection

**EI6-S1 (momentum arm). On gap steps and masked rows the centred input is −c_ℓ, not 0, so a long absence sets h to a fixed "everything predicted" state rather than letting it decay, and K4 masking shifts h by the masked share.**

*The algebra.* Line (2) feeds N_u[log(1 + z̄²) − c_ℓ]. On a gap step m = 0, so z̄ = 0 and the input is −N_u c_ℓ 𝟏 (c_ℓ ≈ 0.532 at "off"; checks.py (d)). The exact ZOH step then moves h toward −N_u c_ℓ 𝟏 by a factor 1 − e^{−Δtλ_h}, which is ≈ 1 for a day-long gap. So §where-list's "on gap steps … h only decays" is false. Every row with m = 0 (absent channels, his covered groups under K4) contributes the same −c_ℓ at every step. And c_ℓ is the Gaussian expectation, while z̄ is a pooled sum over J writers with heavy tails, so even present rows have a non-zero mean input. The valence-like probe would then read absence and K4 masking as "her world becoming more predictable".

*Repair (where-list; line (2) keeps its form).*
- **Mask the centred input:** N_u[m̄ ⊙ (log(1 + z̄²) − c̃)], with m̄ the row's write mask;
- **c̃ a no-gradient running mean of log(1 + z̄²)** over present rows per row group (the decayed-sum primitive), not the Gaussian c_ℓ;
- on a gap step the input is then exactly 0 and h decays;
- **test `mom.gap_decays`:** over a one-day gap, h equals e^{−Δtλ_h}h bit for bit.

### Minor objections

- **EI6-m1. The m = 2 nesting is exact only at floor "none".** EH1-S floors only r_γ (r_γ ≥ r_min); EI6 adds r_min to every level. At a floor > 0, TE1 cannot be bit for bit unless the elastic rate is reparametrised as ℓ₁ = r_λ − r_min. *Repair:* state "exact at floor none; at floor > 0 EI6's floor is stricter on level 1" and run TE1 at both.
- **EI6-m2. The matrix exponential's backward cost is not booked.** Autograd's block form exponentiates a 2m × 2m matrix per generator, and Padé with squaring needs ≈ log₂‖ΔtL‖ squarings (≈ 17 at a one-day gap with a 1-s level). *Repair:* since L is diagonally similar to a symmetric tridiagonal matrix, use the batched symmetric eigendecomposition of the m × m symmetrised generator (exact, real, cheap at m ≤ 8), with matrix_exp as the reference test; book the backward in §7.
- **EI6-m3. The arm's Eldar kinship is loose.** Eldar's mood integrates signed reward prediction errors. N_s z̄ integrates signed feature-forecast errors, whose sign carries no valence. *Repair:* say so beside the probe. The sign anchor is the probe's target (change in her surprise), not h's input.

### Expressivity

Against **attention**: compressed depth instead of a cache. Against **SSMs**: same class for fixed couplings (the file's own claim, correct). Against **linear attention, GDN and Titans**: GDN at m = 1, the momentum memory at m = 2 one-way. Against **gated cells and MTRNN**: fixed timescales without mass flow. Against **NTM and DNC**: no allocation. Against **EH5**: the opposite immediate prediction for the same history (plastic but transient, against damped), a sharp testable contrast. Against **Fusi–Drew–Abbott**: the continuous chain reaches the cascade's power law without stochastic metaplastic states. Against **Nair et al.**: the pull-off, floor-none cell is an exact line attractor per association, with a computable line-attractor score.

---

## Expressivity across the round (one table)

| Family | EI1 (maps, C; all settings) | EI3 (coupling) | EI4 (events) | EI5 (inverse of her generator) | EI6 (chain) |
|---|---|---|---|---|---|
| **Attention** | the store's read is attention over records | no retrieval; a carried partialled slope | fixed state, closed compensator | generated keys over a module bank | compressed depth |
| **SSMs (S4, Mamba)** | key-addressed joint Kalman write | lag bank is a diagonal SSM; second-order state above it | selective SSM with hard learned selection and a hazard read | error-driven input through a tied inverse | **same class** for fixed couplings (Cauer vs Foster); differs by time-varying transfer and the yield |
| **Linear attention, fast weights (DeltaNet, GDN, Longhorn)** | nests GDN-λ/γ/κ | RLS fast weight (mesa layer) with a learned prior | none | β is a delta rule on the generator's output | GDN at m = 1 |
| **Gated cells** | gates are rates | — | CT-LSTM flow | GRU interpolation + correction | one level |
| **Memory networks** | evidence-counted slots, exact hold | — | — | procedural addressing | no allocation |
| **Kalman / Bayesian fast weights** | exact J-writer step, leave-one-out marginal | full shared covariance (the lattice, EI3-m1) | — | fixed-prior measurement update (`bayes`) | — |
| **Latent-cause** | cause, cause × td | — | — | switching observation model without carried regime | — |
| **TD / successor** | td, td-C, td-C/delta, cause × td | — | Laplace points vs first-passage law (EI4 §1) | — | chain × td reserved |
| **Volatility (HGF)** | vol, vol × td (EI1-S1) | — | — | — | opposite immediate prediction to EH5 |
| **The field's own** | — | TVP-VAR (stabilised forgetting, not Primiceri's RW), cross-lagged APIM, local projections; HKB as a labelled arm | Hawkes (nested), neural Hawkes (flow kin), RMTPP, NCDE (jump form) | MOSAIC responsibility, predictive coding, ToMnet, BToM and I-POMDP truncated | Benna–Fusi (exact in mass coordinates), Fusi–Drew–Abbott, Nair line attractor, Eldar (loose) |

**What no entrant represents yet:** a coupling slope that is itself persistent across timescales (EI3 × EI6 is four lines); an intensity read over a content-addressed map (EH1 + EI4's line (2) is four lines; see J2 for the three-line route); a certainty over his state in her coordinates (EI5 has no covariance).

---

## Most promising and boldest

- **Most promising: EI1.** It is the code base every hosted family runs on. Its own lines are identical, and both of its serious defects have short repairs that change no displayed line: a where-list fix for vol × td, and a stable two-rate step. EI3, EI6 and the J2 and J3 joins below all enter through it. (Among the new fields alone, EI3 is the nearest to training: it hosts on EI1, trains on Seamless as it is, and its one serious defect is repaired by stacking Σ per write group.)
- **Boldest: EI5.** It is the only operation whose representation of him is constrained by her own body model (Principle 3 in the operation itself), the only one with a second-order quantity, and the longest written honestly in three lines. Its serious defect is about what a comparison can show, not about whether it works, and the repair (order 2+) makes its central claim testable.

---

## Joins and special cases (each at most three equations)

1. **J1, EI3 inside EI1** (`second = coupling`, `key = regressor`). Three lines; it is EI3's own hosting. **Special cases** (EI3-m1): EH1-C/slot at J = 1 ⊂ EI3 at one-hot regressors with the intercept off and the information-form pull. **New:** `key = sparsemax` with Σ per write group gives "EH1-C/slot with shared full covariance", whose J-writer form is the exact block downdate and needs no leave-one-out guard. That is three lines and a cheaper route to EH1-C's joint certainty wherever sharing Σ across a row group is acceptable.
2. **J2, EI4's events timing EH1's writers and scored at EH1's bins** (new, three lines). EI4's J-a (writers gated by learned events) gives EH1 sparse, learned write times but no timing likelihood. **Adding EI4's learned-event counts per mark as channels of `lived`** lets EH1's map forecast the expected count per bin. Scored with EI4-S1's interval-censored term on bin counts, that is a discretised compensator at EH1's seven bins. No flow state and no fourth line: EH1's (1C), (2C) and (3) with 16 more channels per person and one more loss term.
3. **J3, EI5's key = inverse inside EH1** (EI5 §7). This is a per-frame function, count 3. It needs a dimension bridge: q is a softmax over K = 16 modules, EH1's keys are sparsemax over 128 slots. *Form:* key = sparsemax(W_q q + W_c c) with W_q learned (16 → 128), or K = 128 modules (generator cost ×8).
4. **J4, EI6 inside EI1** (`second = chain`), already EI6's hosting. EH1-S ⊂ EI6 at m = 2, exact at floor none (EI6-m1).
- **Refused, each four assignments:** EI3 × EI6 (a chain under every coupling coefficient), EI6 × vol, EI3 × td, EI1's map with EI4's line (2) as an extra read, EI5 with a carried responsibility or a covariance.

---

## For the home desktop (proposed, not decided): picks from all rounds since EA

GPU-hours are the files' estimates (EI1 §5.4, EI3 §8, EH5 via EH6/EI2), central with ranges; not measured.

1. **EI1 code base v4, store gated,** with EI1-S1 and S2 repaired (EF1 → EG1 → EH1 → EI1): P1″ ≈ **54** (38–70); **EH2 inside it** (cause): ≈ **41** (30–53).
2. **EI3 as a hosted setting** (`second = coupling`), lean set after EI3-S1: ≈ **21** (16–27). It is the cheapest new field, trains on Seamless as it is, and its decisive comparison (`key = simplex`, `cov = diagonal`) runs inside EI1's booked C runs.
3. **EH5's precision family (Part P, three arms)** as the only non-map family: ≈ **23** (15–31).
- **With the harness (H ≈ 15.6) and evaluation (E ≈ 8.6): ≈ 163 central (≈ 116–212).** Store tier +23–43 if drawn.
- **Second wave, in order:** EH4-C pair (≈ 22); EH3 as cause × td (≈ 14); EI4 after EI4-S1 (≈ 16); EI6 lean (≈ 29); EI5 (≈ 33) after EI5-S1's order-2+ arm is coded.

---

## Slots for round EJ (a deepening round)

### Six designers, three critics (if EJ starts before 2026-12-23 03:00 KST)

| Slot | Start | Task |
|---|---|---|
| **EJ1** | EI1 | **Code base v5:** EI1-S1 (X from clocked π; the floor on the predictive variance; the bracket clock as an arm; `voltd.floor_unbiased`); EI1-S2 (the stable two-rate step; `s.long_gap`); EI1-m1–m3; `second = coupling` (EI3) and `second = chain` (EI6) behind the interface, with their tests. |
| **EJ2** | EI3 | **Coupling, Bayesian under masks:** Σ per write group, with Σ per person as the lean arm (EI3-S1); the lattice with EH1-C written as flags, including J1's sparsemax-key form; `pull_form = rw` beside stabilised forgetting; the equal-parameter comparison restated. |
| **EJ3** | EI4 | **Events on the grid:** the interval-censored likelihood and the rate bank's law (EI4-S1); EI4-m1–m4; **J2** (EI4's events as EH1 channels, scored at EH1's bins) written as a hosted arm. |
| **EJ4** | EI5 | **Order made testable:** `order = 2+` (EI5-S1); tempered responsibilities (m1); the inverse's bound and initialisation (m2); **J3** (`key = inverse` in EH1) written. |
| **EJ5** | EI6 | **Chain and momentum, honest at gaps:** EI6-S1's masked, running-centred input; the floor nesting (m1); an eigen-based step with booked backward (m2); chain × td from reserved to written, if it stays three lines. |
| **EJ6** | EI2 | **Harness v9:** Rule A's grid crossing keep-set cells with the (pull, floor) cell or the stated exception (EI2-m1); every EI-critic row; EI3–EI6 entered through the template; re-priced sets. |

### Two designers, one critic (if EJ starts after 2026-12-23 03:00 KST)

| Slot | Start | Task |
|---|---|---|
| **EJ-a** | EI1 + EI3 | Code base v5 with EI1-S1 and S2 repaired and EI3 hosted with Σ per write group (J1). This keeps the first pick codable and brings in the new field nearest to training. |
| **EJ-b** | EI5 | The boldest design deepened: `order = 2+`, tempered responsibilities, the inverse's bound, and J3 written. If the operator prefers the timing field, EJ-b becomes EI4 with the interval-censored likelihood and J2. |

The single critic covers all three angles.

---

## Statement

No experiments, training, simulations or data access were run for this review; the private algebra checks in /tmp/claude-0/CCEI1/ are not evidence. No operator switch is decided here: levels, rows, cells and readings are named only as the files name them, and the repairs change implementations, never a switch's value or default. No fixed text for Claude is proposed.
