# Critic CCER1, round ER: mathematics and depth

Critic CCER1, 2026-12-22. This review covers ER1–ER6 against op-round-ER/00-brief.md. It follows the brief's Critique section bullet by bullet. Every objection carries a repair. A design is out only if no repair keeps it at most three equations, learned and unnamed. I decide no operator switch, label no default as chosen, and rank no training set.

**Read:**
- the ER brief; problem-core-operation.md (the decision of 2026-12-21, last section); brief.md at the repository root (Principles 2, 3, 6 and 10 especially);
- the top of report.md: the summary, the open list with its context notes (the ϑ_N notes in particular) and Report 142;
- CCEQ1, CCEQ2 and CCEQ3 in full;
- all six ER files in full where they touch mathematics, counts, interfaces and prices;
- the parents where an ER file builds on them: EQ1 (count), EQ2 (count table), EQ4 (J-ct-a lines), EQ5 (flat solve), EQ6 (lines and J-tc-inn), EN4 (J-b1 lines), EK3 (lines);
- CCEO1's rulings R-O1 to R-O6 and CCEN1's R-N1 to R-N4;
- research/data-prep/README.md, for the clock-offset fact only.

No data was opened. training/data/README.md and loader.py were not reopened, because the ER files quote shapes that CCEQ1 and CCEQ2 already checked.

**Private files** in /tmp/claude-0/CCER1/. None of this is evidence.
- len.py and len2.py: CCEH1's script, copied unchanged from /tmp/claude-0/CCEH1/ and run over every display block of ER1–ER6 and their parents (EQ1, EQ2, EQ4, EQ5, EQ6, EN4, EK3).
- piece.py: token prices of sub-terms (the R block, ER4's o-term, ER1's outcome maps).
- cmp.py: a byte comparison of ER blocks with their EQ parents.
- er1full.py: monotonicity and concavity of a full-step outcome map, on random scalars.
- sets.py: the arithmetic of the set table, plus a random-number check of the sign of mean growth under symmetric bets (§ joins).

**Web (primary source, read for one fact):** the VAP paper, Ekstedt and Skantze, "Voice Activity Projection: Self-supervised Learning of Turn-taking Events", arXiv 2205.09812 (abstract page and the ar5iv HTML rendering). Nothing was downloaded on purpose. One fetch of the PDF returned binary, which the tool cached automatically; I did not open or use that copy.

**From memory, and said so where used:**
- Ville 1939;
- Shiryaev–Roberts;
- Shin, Ramdas and Rinaldo (e-detectors);
- Grünwald, de Heide and Koolen (GROW);
- Shah and Peters (GCM);
- negative-control exposures (Lipsitch, Tchetgen Tchetgen and Cohen 2010);
- dynamic evaluation (Krause et al. 2018);
- Juechems and Summerfield 2019;
- the stereo VAP successors.

---

## Equation count first, and longer or shorter

**Footing.**
- CCEH1's script, run unchanged by me over every display block, labels included as on every earlier footing.
- Convention: CCEB1's, as kept through CCEN1's R-N1 and CCEO1's R-O1 to R-O6.
- Both R footings are given. "R sym." means R as a symbol. "R wr." means R's definition written once, +79 tokens on this script; my piece count of the block alone is 78. EQ6-type strong rows carry +83 on their own filed footing, as CCEQ1 accepted.
- Nearest lines: each new-field design (ER1–ER4) is compared with the line it names. ER5 and ER6 are compared with their EQ parents.

| Design | Lines (this review's run) | Weak / R sym. / R wr. | Compared with (same footing, recounted) | Byte check | **Longer or shorter** | Serious | Minor | Out? |
|---|---|---|---|---|---|---|---|---|
| **ER1** satiable body | (1·h) 199, (2·s) 128, (3·r) 120 | — / **447 / 526** | EN4 J-b1 strong: 358 / 437 (EN4's (1·b) 237 with R written, (2·b) 54, (3·b) 146; recounted) | new | **longer, +89** (+24.9 % / +20.4 %) | 1 | 4 | no |
| **ER2** J-vp | (1) 145, (2) 156, (3) 60; (1s) 103 | **361 / 381 / 464** | EQ6 main 560 / 580 / 663; EK3 268 (119 + 70 + 79; recounted) | (1s) byte-identical to EQ6's | **shorter than EQ6, −199** (−35.5 % / −34.3 % / −30.0 %); longer than EK3 by 93 (+34.7 %) | 1 | 4 | no |
| **ER3** e-process | (1) 177, (2·e) 353, (3·e) 308 | **838 / 858 / 941** | J-tc-inn 610 / 630 / 713 | (1) byte-identical to EQ6's (1) | **longer, +228** (+37.4 % / +36.2 % / +32.0 %); +278 over EQ6 main | 1 | 5 | no |
| **ER4** replay write | (1·rp) 128, (2·rp) 206, (3·rp) 127 | — / **461 / 461** (R not displayed) | EQ2 memory `line` 385 as filed; 419 with o displayed (my piece count of the o-term without the tag is 30; the designer's is 34) | new | **longer, +76 (+19.7 %) on EQ2's filed figure; +42 (+10.0 %) with o displayed**; shorter than EQ2 `span` memory (467) | 0 | 5 | no |
| **ER5** v10.3 + harness v17 | (1S) 78, (2S) 39, (1C) 104, (2C) 94, (3) 156 | **2,954** | EQ1 2,954 | all five shown blocks byte-identical (cmp.py) | **same (0 %)** | 0 | 5 | no |
| **ER6** J-tc-a (new setting) | (1·tc-a) 183, (2·tc-a) 249, (3·tc-a) 503 | **935 / 955 / 1,038** | EQ6 main 560 / 580 / 663; J-tc-inn 610 / 630 / 713; J-ct-a 638 / 717 | new; EQ4, EQ5 and EQ6 displays untouched | **longer:** +67.0 % / +64.7 % / +56.6 % vs EQ6 main; +53.3 % / +51.6 % / +45.6 % vs J-tc-inn; +49.7 % (R sym.) and +44.8 % (R wr.) vs J-ct-a | 0 | 5 | no |
| ER6's EQ4, EQ5, EQ6 repairs | 285 / 364; 539 / 618; 560 / 580 / 663 | — | their EQ figures | unchanged | **same** | | | |

**Verdicts on the count:**
- **None is out.** Every design keeps three display lines in every setting it offers, each a single assignment. No repair in this review adds a line. The largest token change I propose is about +25, an optional arm in ER1.
- **Every designer's own figure agrees with my run to the token.** ER4's 34-token reconstruction of EQ2's o-term is within 4 of mine, which changes no conclusion.
- **One design got shorter: ER2,** by 30–36 % against EQ6. It is the only design in the record's last four rounds that is shorter than its nearest line on every footing. ER1, ER3, ER4 and ER6 grew. ER6's J-tc-a is now the longest setting in the record (1,038 R wr.), as ER6 says.

**One counting observation, with a proposed ruling (R-R1; it changes no figure).**
- Since EP, tuple assignments have been accepted as one line. Examples: EQ6's (1) assigns (ε, ξ̄, s); ER3's (2·e) assigns (C, 𝓜); ER4's (1·rp) holds a membership selection and a use recurrence.
- That keeps "three equations" a count of **display lines**, which is what the operator's rule counts. But a line can then carry more than one **state rule** (a recurrence, or a selection that changes state).
- *Repair (transparency, 0 tokens):* print the number of state rules beside every count. On this review's reading:

  | Design | State rules | Which |
  |---|---|---|
  | EQ6 | 3 | ξ̄, s, C |
  | ER1 | 1 | h (the ring is a primitive) |
  | ER2 | 2 | h, M |
  | ER3 | 4 | ξ̄, s, C, 𝓜 |
  | ER4 | 3 | membership, u, M |
  | J-tc-a | 3 | ξ̄, s, C |

- The display count stays the binding one. The state-rule count is context for comparing depth, not a test.

---

## The checks the brief names, in one place

| Check | Verdict | Where |
|---|---|---|
| **ER1: the five satiation claims "for every parameter value"** | ✓ **P0 (bounded body), P1 (exactly need-free at satiation, bit for bit), P2 (0 ≤ s ≤ Ψ(ĥ)), P3 (monotone and concave in the outcome) and P5 (telescoping) hold for every parameter value.** Re-derived by hand. P1 also holds in floating point: fl(θ − F) ≤ 0 whenever F ≥ θ, and logit + 0.0 is exact. **P4 is first order**, as filed. **Two wordings to fix.** (i) P3's "saturates" needs τ_cκ → ∞, and κ ≤ r_b, so for a fixed τ_c the ceiling is Ψ(ĥ) − Ψ(1 − (1 − ĥ)e^{−τ_c r_b}). (ii) P5 bounds the *net* reduction only; gross reductions are unbounded under oscillation. **One claim is wrong:** a record's value is not "exactly the drop in need that its moment would bring if lived again", because the outcome map omits the record's load (ER1-S1) | ER1 |
| **ER1: ϑ_N's site, exactly zero when satiated or without acts?** | ✓ **Yes, both.** Without an act head â ≡ â^tw ≡ 0. At satiation of her seat at the draw's frame, every s° is exactly 0.0, so cd_her equals its twin bit for bit and the act equals its twin at the shared draw. Note that "satiated" means all eight coordinates of ĥ° ≥ θ at frame t − 1, the act's frame, not at the record's frame t. **One coordinate caveat under `strong`** (ER1-m2) | ER1 |
| **ER2: the write is exactly one gradient step of the projection loss** | ✓ **The gradient identity is right.** ∂(−log π_ŷ)/∂M = −k(U_r(ŷ − π))ᵀ. **But it is one *stale* step of a *self-labelled* loss, not of L_VAP:** the gradient is taken at M_{s−1} (where π_s was formed), the step is applied to M_{t−1}, 21 frames and up to 21 writes later, after decay, and the target is her thresholded reading ŷ, not the recorded label of L_VAP (ER2-m1) | ER2 |
| **ER2: the 256-state projection against the VAP paper** | ✓ **4 bins per speaker → 8 bits → 256 joint states; bins of 200, 400, 600 and 800 ms over 2 s; cross-entropy over the states** (arXiv 2205.09812, read for this review). **Three citation corrections:** (i) the 2022 paper says a bin is active "if it succeeds a specific threshold" and gives no value; ">½" is the later practice, not "VAP's rule"; (ii) the 2022 model reads the **mixed mono** waveform (CPC at 100 Hz) plus a VA history, with no cross-attention between channels; the cross-attention ER2's product term "stands in for" belongs to the stereo successors; (iii) the 2022 zero-shot events include backchannel prediction, which ER2 rightly leaves out (a named act) (ER2-m2) | ER2 |
| **ER2: the leak criterion** | ✗ **as written** (ER2-S1). L1's "|lag| ≤ 50 ms" assumes the two persons' native streams share a clock to within 50 ms. The record says the A/B clock offset could not be measured (research/data-prep/README.md; ER5 v10.3-5 confirms that no field exists), and δ's fallback is 3 frames. **Repair:** anchor the lag at each span's measured syllabic peak and test its sharpness, not its position. The modulation-rate and pitch-identity arguments are sound and survive | ER2 |
| **ER3: e-detector under a learned, mean-calibrated null** | ✓ **P1 is right for every parameter value.** Step 1 (Jensen on the simplex) needs only mean calibration. Step 2 (fractional ν) and step 4 (the decayed Shiryaev–Roberts unrolling, E[e^{𝓜_τ}] ≤ e^{𝓜₀} + ωE[τ] + D_τ) are re-derived ✓. Ville holds at the pure corner ✓. The e-detector bound gives E[τ_α] ≥ (1/α − 1)/ω_i ✓. **But the content of the guarantee depends on ω, which only the decoder trains;** ER3's decision rule (iii) reads the detector against a type-I level it does not have (ER3-S1) | ER3 |
| **ER3: what is really kept and lost** | Kept ✓ as stated (validity relative to the learned null at any keep level; any stopping time; no dependence on her law's calibration). **Lost, understated:** (a) the null view reads her compensator rows, whose hazard resets with her age, so the null knows **when she last changed** (ER3-m1). That is power, not validity, but it removes much of the timed contingency the bank exists to carry. (b) Presence at frame t enters ν• as if predictable (ER3-m3) | ER3 |
| **ER3: the decisive equal-state cell** | **Confounded as booked** (ER3-m2). ES1 changes two things at once: the bank's form, and where his law is read from (h^χ in ER3, h in the comparator). Repair: ES1′ | ER3 |
| **ER3: the keep weight and the null (EQ6-m2)** | ✓ **closed by construction.** The bank centres his frame-t outcome against a null formed before frame t, and the keep weight enters only F_{t−1}-measurable quantities. The `er3.predictable` rule is the right engineering rule | ER3 |
| **ER4: no amplification at every parameter value** | ✓ **with one qualifier.** At fixed selection, each row's map D ↦ clip(aD(I − P) + r) is non-expansive: 0 ⪯ P ⪯ ηρI, because ς_{jc}/s ≤ 1, Σχ ≤ ρ ≤ 1 and ‖φ‖ = 1. The box is a projection. **But χ, η and λ read the state** through the tag τ_t (her map's read) and c°_{t−1}, so the full map D_{t−1} ↦ D_t is non-expansive only conditional on the selection (ER4-m1). The oscillation CCEA2 found cannot occur ✓ | ER4 |
| **ER4: a special case of EQ2 or of the map family?** | **Neither.** The age-0 corner (N = 0, τ ≡ 0) is a gated delta rule with up to 16 weighted writes per frame. It moves in the same direction as EQ2 with `f = linear` and `line` (NLMS on the summed gradient), but its length is learned (Σηχ), not line-searched. The map family's store at β^L = 0 differs in its write (moment and certainty form against a delta rule), its standing (surprise or learned scores against use) and its read (the store is never read here). ER4 is the LMS rung with a learned, state-tagged replay schedule | ER4 |
| **ER5: one guard definition against EQ5's solve and J-ct-a's partition** | ✓ **one schema, consistent with both:** EQ5's Γ♭ passes certificate (b) (Schur complement = the maximal invariant) and J-ct-a passes (a) (substitution of her draw rows). **Three precisions:** (i) the two certificates certify *different* properties, and (b) is strictly weaker (it lets the reader read her own key Gram A and everything outside the linear span); (ii) G_f is declared by the family, so a family with no source-indexed state passes (a) vacuously; (iii) `num.sg_transparent` changes the backward graph only, while the derivative test uses forward-mode `jvp` (ER5-m1 to m3) | ER5 |
| **ER6: the Schur-complement prior** | ✓ S₀ − S₀^{[∘]} = [[0, 0], [0, S₀/A₀]], PSD. T3 is exact, by the same maximal-invariant argument applied to the pseudo-moments. The code in §2.3 computes D0p and Y0p correctly | ER6 |
| **ER6: the exact envelope gradient** | ✓ dQ = dD − dBᵀX − XᵀdB + XᵀdA X at X = A⁻¹B is the true derivative of D − BᵀA⁻¹B; N's envelope matches d(Y_b − Y_aA⁻¹B). **A further consequence ER6 states correctly:** stationarity makes the sg-honoured and sg-transparent derivatives equal. That is what actually closes CCEQ2's blind spot for EQ5, since ER5's transparency mode as worded does not reach forward mode (ER5-m3) | ER6 |
| **ER6: the ghost draw** | ✓ **live, an exact placebo:** ε and ε′ are i.i.d. and independent of F_{t−1}, so E[(ê(ε) − ê(ε′))·w·e•] = 0 under "her draw does not move him", for any F_{t−1}-measurable w, with no calibration assumption. **In training it is not:** the draw is EN3's implied draw, her recorded deviation from the head's mean, which has the head's law only if the head is calibrated in law (ER6-m1) | ER6 |
| **ER6: the one-way partition by induction** | ✓ **the induction holds.** I traced every read of 𝓗: h^χ (masked log C, masked traces through Λ's kept rows, mLN over kept entries), the rate, the gain, the keep flag, both marks' laws S^χ, the clocks, and the act head on sg(code°_{t−1}). The base case is C̄₀'s non-𝓗 entries (parameters). The necessity list is right; the mark timed by S^χ is a genuinely new requirement beyond J-ct-a | ER6 |
| **ER6: "the critics' [u]± form has a past-dependent mean"** | ✓ **true:** E[σ(w(ẑ + ŝε))] − σ(wẑ) is a Jensen gap that depends on (ẑ, ŝ). **But it has an exact, cheap repair for the sigmoid event map** (centre each unit by its 1-D Gaussian expectation, since a linear projection of the draw is Gaussian up to truncation). That repair does not carry over to the timed family's hard change threshold, so ER6's ghost is the right choice *there* (ER6-m2) | ER6 |
| **Every join written this round** | J-tc-a ✓ 935 / 955 / 1,038; ER1's J-allo-a (the same three lines) ✓; ER4's J-rp-ta (≈ 900, an estimate) is plausible but not written; my proposed J-tc-a-e and J-rp-allo are below, each at three lines | joins |

---

## ER1: a satiable body whose satisfiers are learned, read as drive reduction

### Strongest form
**The first operation in the record in which Principle 6's satiation is a property of the operation itself, true for every parameter value.**
- Eight bounded body variables are filled and drained by learned positive rates. This is a diagonal selective SSM held in (0, 1).
- Every remembered moment of the last minute is valued by Keramati and Gutkin's drive reduction of its own learned outcome.
- That value is a non-negative logit bias on a content read. It is bounded by the present drive, monotone and concave in the outcome, and exactly zero when every variable is past its learned level.
- So at satiation the operation *is* its need-free twin, bit for bit, and ϑ_N's argument (act minus need-free twin) is exactly zero. ϑ_N thus gets a site whose argument vanishes exactly where the need has none.
- Nothing is a loss on the body: satisfiers are whatever helps forecasting both people.

Re-derived: P0, P1, P2, P3 and P5 as above; P4 to first order; reachability (r_b/(r_b + r_lo))·e^{−60r_lo} ≈ 0.99965 > ξ_max ✓; P6's 1 − e^{−0.2} = 18.1 % ✓.

### Serious objection
- **ER1-S1. The outcome map values a record by intake without load, so "exactly the drop in need that its moment would bring if lived again" is false, and the CQ2 tie claimed in §1.2 holds for intake only.**
  - When a moment is lived, (1·h) moves h toward h*_i = k_i/(k_i + ℓ_i) at rate k_i + ℓ_i.
  - The incentive's outcome F = 1 − (1 − ĥ)e^{−τ_c k_i} moves ĥ toward 1 at rate k_i. That is the record's intake with its load ℓ_i(Pg_i) set to zero.
  - So a record with large intake *and* larger load (living it would drain the variable, h*_i < ĥ) is valued positively.
  - This is the shape of CQ2's finding: the value counts something the body would not net-gain. "Nothing can be valued that does not also fill" holds only in the sense "nothing with zero intake".
  - Also, at ϑ < 1 with acts the record's her-half is the need-subtracted moment, so the tie is to a counterfactual moment (by design; it should be said).
  - *Repair (either; neither changes P0–P2):*
    - **(a) wording, 0 tokens:** "a record's value is the drive reduction its intake alone would bring over τ_c, load omitted; the tie is to the intake head";
    - **(b) a full-step arm `incentive = full_step`:** F = max(ĥ, h*_i + (ĥ − h*_i)e^{−τ_c(k_i + ℓ_i)}), with ℓ_i = ρ(MLP_ℓ[Pg_i; 0]). It is about +17–25 tokens (piece.py: 46 against 29 for the outcome term, plus ℓ_i). P0–P2 hold unchanged (F ≥ ĥ), and monotonicity in k holds (0 violations in 20,000 random draws, er1full.py). **Concavity does not** (it fails in about 74 % of draws), so P3 must be restated as "monotone and saturating" under this arm. A Rule-A arm at gate scale, decided by held-out L_pred and never as a level.

### Minor objections
- **ER1-m1. P3 and P5 wording.**
  - P3's saturation needs τ_cκ → ∞, but κ ≤ r_b.
  - P5 bounds the net reduction only.
  - *Repair (wording):* "s ∈ [0, Ψ(ĥ) − Ψ(1 − (1 − ĥ)e^{−τ_c r_b})] ⊂ [0, Ψ(ĥ)]"; "the net drive reduction over any interval is at most one full drive; gross reductions are not bounded".
- **ER1-m2. Under `strong`, the act difference is subtracted in raw-feature coordinates from an R†∘R reading.**
  - ĝ° is her sensed frame reconstructed through R (`proj_R`). â − â^tw is EN3's head output Σq̂_kG_k(c^z), written into ĝ's first 65 coordinates. The two agree only where R†∘R is the identity on the head's image.
  - *Repair (label and log, 0 tokens):* "ϑ_N's site subtracts the need share in R's generative coordinates; exact where R†∘R(a) = a"; log ‖R†R(a) − a‖/‖a‖ on the act head's outputs.
  - *Alternative:* subtract before the projection, at one extra R call per frame on acts-on runs only.
- **ER1-m3. P1's satiation is per seat at the act's frame.** *Repair (wording):* "at satiation of her seat at frame t − 1, the frame her act was drawn", in §2 and §5.
- **ER1-m4. The gradient leak on [·]₊ moves θ, ω and τ even at satiation.** Values are exact, but a satiated variable's θ drifts under the leak, which the alive condition prints only above 99 %. *Repair:* print θ − ĥ's drift per variable at every satiated share, not only at the extreme.

### Expressivity, special cases, literature
- **Against attention.** (3·r) is attention with an additive, non-negative, state-dependent logit bias (ALiBi-like in form). What no attention layer guarantees is that the bias vanishes exactly past a learned level and is bounded by a state functional. ✓ as filed.
- **Against SSMs.** (1·h) is Mamba's zero-order hold with A = −(k + ℓ) and Bx = k, confined to the box. The recurrence is not new; ER1 says so.
- **Against linear attention, fast weights and memory networks.** There is no write memory. The ring is FIFO, so ER1 cannot hold a moment longer than a minute. Against DNC it has no allocation.
- **Against Kalman fast weights (v10's map).** There is no certainty.
- **Special cases:**
  - β = 0 is a one-minute causal attention with a decoder;
  - `incentive = linear` is Keramati and Gutkin's Eq. 13 tied to intake, a bilinear key in EN4's family with a nonlinear outcome map;
  - EN4's J-b1 is not a special case (its precision gate and need-only query differ).
- **Literature placement:** Keramati and Gutkin 2014; Zhang and Berridge 2009, the "firewall" the file quotes. Juechems and Summerfield 2019 (from memory) argue that value is computed from homeostatic state, which is the reading here.
- **Originality:** satiable retrieval without a second memory (Report 22's A8 needed one), by a value tied to the body's own intake head. New in the record.

---

## ER2: voice-activity projection as her timing state (J-vp)

### Strongest form
**The field's own objective as the state.**
- A calibrated joint distribution over the 256 patterns of both persons' voice activity in four bins over the next 2 s.
- It is read from a gated linear recurrence of both persons' body-mapped features.
- It is tilted by a low-rank dyad memory, written once per moment when its two-second future closes, by a step along the projection loss's own gradient, and faded at a learned clocked rate.
- **It is the shortest new state in four rounds** (−30 % to −36 % against EQ6). Its no-memory corner is exactly a VAP head on a gated linear recurrence, a decisive baseline. Its equal-state cell V-T is fair at +1.7 %.
- It answers EQ4's open question with the field's own vocabulary: who holds the floor, lag, modulation rate and pitch.

Re-derived: the gradient identity; the bins against the 100-ms grid (2/4/6/8 frames, exact); V-T's 2,135 against 2,100.

### Serious objection
- **ER2-S1. The leak criterion places a leak at |lag| ≤ 50 ms on a clock the record says is unmeasured.**
  - L1 compares the peak at |ℓ| ≤ 50 ms with the peak at 150 ≤ |ℓ| ≤ 500 ms, on the two persons' native 100-Hz series.
  - research/data-prep/README.md records that "the A/B clock offset could not be measured reliably" (cross-correlation r < 0.4 at the window edges). ER5 v10.3-5 confirms that no field exists. δ's fallback of 3 frames reflects offsets of the order of 100–300 ms.
  - A leak is his sound in her channel. On two unsynchronised clocks it sits at the **offset**, wherever that is, so a leak at a 200-ms offset fails L1's concentration test and is kept.
  - The argument that "no human response is that fast" therefore applies to the true acoustic lag, not to the measured one.
  - *Repair (0 tokens; phase 0a; pre-registered):*
    - per span, locate ℓ* as the argmax of the 2–8-Hz band-passed cross-correlation over ±500 ms;
    - L1 fires on **sharpness, not position:** the peak's half-width ≤ 30 ms and its height above the placebo's, by the bootstrap rule. A syllable-locked copy is sharp wherever the clock puts it, while accommodation and responses are not syllable-locked at any lag;
    - require ℓ* to be **stable across spans of one interaction** (a clock offset is one number per interaction; a human response is not);
    - L2 (pitch identity) then uses that ℓ*, as filed;
    - print ℓ* per interaction as a by-product: it is the first measurement of the A/B offset the record has. Read by nothing, but it could feed `qc.dead_time`'s M1 check.

### Minor objections
- **ER2-m1. "Exactly one gradient step of VAP's loss" should read "one stale step of the self-labelled loss".**
  - The gradient is −log π_s(ŷ_s) at M_{s−1}, applied to M_{t−1} after decay and after up to 21 other writes, with ŷ her reading.
  - That is delayed SGD (staleness H + 1) on her own labels. It is the right design for Principle 3, but it is not L_VAP.
  - *Repair (wording, §1.3):* "the write is one gradient step of the cross-entropy against her own reading, evaluated where the projection was made and applied H + 1 frames later".
- **ER2-m2. VAP citations** (see the table above). *Repair (wording):*
  - "threshold: majority rule, as later implementations use; the 2022 paper leaves it unstated";
  - "the product term stands in for the cross-attention of the stereo successors (2024)";
  - "VAP 2022 reads the mixed waveform".
- **ER2-m3. M has no bound.**
  - Each write is at most m_s‖U_r‖√2 in norm. With r_min = 0 (pull off, floor 0) and a learned decay near zero, noisy outcomes add as a random walk.
  - *Repair:* either (a) clip M − M̄₀ to a box, as ER4 and v10 do (about +6 tokens), or (b) a label and a log of ‖M − M̄₀‖ per life with a test at synthetic long lives. (a) changes the count by 6 tokens and keeps three lines.
- **ER2-m4. Overlap frames and the leak's own VAD effect.** Her released label may itself fire on a leak, which moves leak frames into "both", where neither criterion looks. ER2's crosstalk diagnostic sees this. *Repair:* print the share of "both" frames per vendor beside the kept-column table, before and after V1.

### Expressivity, special cases, literature
- **Against attention and SSMs:** a linear recurrence with a 256-way joint head, plus a fast weight on the logits only.
- **Against fast weights:** M is a Hebbian-form outer product written with a supervised, delayed target. It is the LMS rung (no certainty), set beside v10's Kalman rung.
- **Against EQ2:** the same family (test-time training), restricted to a rank-d_c tilt with a horizon-exact delayed label.
- **Special cases:** at M ≡ M₀ it is a VAP head on a gated linear recurrence; with one bin per person it is a discrete-time two-person hazard of vocal onset.
- **Literature:** this is **dynamic evaluation** (Krause et al. 2018, from memory) of a turn-taking head, restricted to a persistent, low-rank, partner-specific tilt with delayed labels and a clocked fade. As far as I can place it, the persistence across sessions is new for turn-taking models. **Originality:** moderate in form, high in placement.

---

## ER3: an e-process of contingency

### Strongest form
**EQ6's change record and table, unchanged, plus 64 running bets against his null forecast, the forecast his law makes without her actual changes.**
- Each bet is an exponential tilt of his null law, sized by her signed innovation trace.
- Their decayed Shiryaev–Roberts sums are, **for every parameter value**, e-detectors under the null "his law is mean-calibrated given the past". At the pure corner they are test supermartingales, so Ville's bound holds at any stopping time.
- The keep weight's effect on the null (EQ6-m2) is closed by construction: centring is on his frame-t outcome against a predictable null.
- At first order the bank's log-wealth is her innovation times his innovation: a residual-on-residual (GCM-type) statistic where J-tc-inn has residual-on-raw.
- The objective adds only GROW (log-optimal) training of the bets, which is a likelihood of his record and rewards nothing about his expressions.

Re-derived: P1's four steps; |g| < 8; P2 (θ* = log p/c up to a constant, E_p g = KL(p‖c)); P3's expansion.

### Serious objection
- **ER3-S1. The guarantee's content is set by ω and ã, which only the decoder trains. Decision rule (iii) and prediction 1 read the detector against a type-I level it does not have.**
  - With ω_i > 0 the bound is E[τ_α] ≥ (1/α − 1)/ω_i frames. At ω = σ(w_ω) ≈ 0.5, that is about 38 frames, i.e. about 4 s, at α = 0.05.
  - Over a 40-interaction life, a correct detector will cross log 20 under H₀ with probability near 1. "Crossing rate within its bootstrap interval of 5 %" is the pure-corner property (ω = 0, ã ≡ 1), not the main setting's.
  - And nothing stops the decoder from raising ω, which turns the bank into a recency feature with a near-void guarantee.
  - *Repair (0 tokens):*
    - parametrise ω_i = ω_max σ(w_ω), with ω_max an engineering constant fixed before any run and never chosen by loss. For example, ARL ≥ 1 h of lived time at α = 0.05 gives ω_max ≈ 19/36,000 ≈ 5·10⁻⁴ per frame. It is a parameter-only term (R-N1) in the where-list;
    - rewrite decision rule (iii) and prediction 1 as "false alarms per hour on ≥ 60-s shifted dyads, against the bound ω_i/((1/α − 1)·0.1 s), per bettor";
    - keep the 5 % reading for the reported pure corner only, run on the same shifted dyads.

### Minor objections
- **ER3-m1. The null view is not free of her actual changes in information: her compensator rows encode when she last changed.**
  - c°_t = p°_{t−1}(Δ)π°_{t−1}, and her hazard depends on her age s°, which line (1) resets at each change of hers. So the c° rows and their traces carry her change times almost exactly (right after a change, a log-normal hazard is near zero).
  - h^χ keeps them. His null law can therefore learn "he tends to change δ … δ + k frames after she changes" from c° alone, which absorbs much of the timed contingency the bank is meant to accumulate.
  - §4 loss 3 says the null "absorbs part of her" and costs power. In fact it can absorb most of the lag structure.
  - *Repair (0 tokens):* add the reported arm `null_view = his_only` (χ also zeroes the c° rows and their traces; the null is his own record plus exposures, the Granger null). Book it beside main at gate scale. Rename the label "the null view reads her compensator, which encodes her change times".
- **ER3-m2. ES1 confounds the bank's form with the null view.**
  - In ER3 his law reads h^χ. In the comparator (J-tc-inn + `free64`) it reads h.
  - `free64` is linear, while the bank is a log-sum-exp recursion.
  - *Repair (gate cells, priced at about +1.7 data-centre GPU-h):*
    - **ES1′:** J-tc-inn with his law from h^χ, plus `free64`. This isolates the bank;
    - **ES1″:** the bank's own recursion with the normaliser −log Σc e^θ replaced by a learned bias. This is the same nonlinearity, without the e-process property. Decisive for "does the e-process form, not just a nonlinear 64-state, help".
- **ER3-m3. ν•_t reads his presence at frame t.** Presence is not F_{t−1}-measurable. Step 2 needs ν "fixed given F_{t−1} or independent of his frame-t content", and his face presence can correlate with his change (turning away). *Repair:* ν•_t = pres•_{t−1}·(1 − g_t)·k4, and an absent frame counted as the "no change" cell with that weight. Or label "presence missing at random, as EQ6's likelihood assumes".
- **ER3-m4. The e-detector citation.** Shin, Ramdas and Rinaldo's e-detector satisfies E[M_τ] ≤ E[τ]. ER3's process satisfies E[e^{𝓜_τ}] ≤ 1 + ωE[τ]. *Repair (wording):* "(e^𝓜 − 1)/ω is an e-detector in their sense; ARL to 1/α ≥ (1/α − 1)/ω".
- **ER3-m5. Two recurrences in one tuple line** (R-R1). The count stays three. *Repair:* print "4 state rules" beside the count.

### What is really kept and lost (my reading)
- **Kept, exactly:**
  - validity relative to the learned null for every parameter value, every keep weight and any stopping time;
  - no dependence on her law's calibration;
  - averaging of bettors.
- **Kept only after ER3-S1's repair:** a guarantee with operational content (a lived-time ARL).
- **Lost:**
  - the world-level guarantee (H₀ is about a model);
  - causality (a Granger null);
  - validity in sample;
  - live, a null fitted to recorded people;
  - with ER3-m1 unrepaired, most of the lag structure, absorbed into the null through her compensator.
- **One gain ER3 does not claim, and could:** at first order the bank's drift under a *miscalibrated* null is cov(θ, p − c). That is zero whenever her innovation trace is uncorrelated with his null's error. So the bank fails gently: its spurious growth needs both laws wrong in correlated ways.

### Expressivity, special cases, literature
- **Against SSMs and gated cells:** 64 nonlinear scalar recurrences whose sole special property is an invariant (supermartingale under H₀) that no trained gated cell keeps.
- **Against attention, linear attention and memory networks:** nothing is retrieved; the state is a running likelihood ratio.
- **Against Kalman fast weights:** a likelihood-ratio state, not a posterior.
- **Special cases:**
  - λ_G = 0, B = 0 and `null_view = full` is J-tc-inn plus 64 inert numbers ✓;
  - EQ6 main ⊂ J-tc-inn ⊂ ER3 (at that corner).
- **Literature (from memory):**
  - testing by betting and GROW (Grünwald et al.);
  - e-detectors and the decayed Shiryaev–Roberts procedure (Shin, Ramdas and Rinaldo; Shiryaev, Roberts);
  - model-X sequential conditional-independence tests (Shaer, Maman and Romano; Grünwald, Henzi and Lardy);
  - GCM (Shah and Peters).
- **Originality:** high. A trained sequence state that carries a stated anytime-valid invariant for every parameter value is new in the record, and I know of no sequence-model layer with it.

---

## ER4: replay as the write

### Strongest form
**Her map changes only by replay.**
- Each frame, a learned softmax over a store of a few thousand lived moments and the moments closing now picks up to sixteen items, by key, by **state tag** and by age. Each picked item corrects a linear per-person map toward what followed it, under a write key that carries its tag.
- Retention is by use alone, so the store keeps what keeps being replayed (tag-and-capture).
- **The write is non-expansive for every parameter value at fixed selection,** so EA's −1 eigenvalue cannot occur.
- No selection, retention or eviction reads any item's target (G1, tested by perturbation).
- Across an absence, replay runs only under the operator's budget.
- The S6 tag claim becomes two separately ablatable lesions (L-φ in write and read, L-χ in selection) plus a sham.

Re-derived: P_c's spectrum; I − P_c ∈ [1 − ηρ, 1]; the box as a projection; the gap step's ρ ≤ b_gap ≤ 1.

### Serious objection
None.

### Minor objections
- **ER4-m1. "Non-expansive for every θ and every input" is conditional on the selection.**
  - The tag τ_t = nrm(W_τ sg(z_t)) reads code°_{t−1}, which is her map's read. η, λ and q̂ read c°_{t−1}. So χ, η and λ are functions of D_{t−1}, and the full map's Lipschitz constant includes ∂χ/∂D · residual terms.
  - The stop-gradient changes gradients, not this.
  - *Repair (wording):* "for fixed selection weights, rates and step (each a function of the state before the frame), each row's update is non-expansive". The oscillation claim against EA stands as stated.
- **ER4-m2. "No item's residual enters χ" holds except through the operator's keep code.**
  - n_j in π_j is the harness's keep flag, which reads her surprise at the moment. `rp.chi_target_blind` perturbs y_j only, so it passes whatever the flag reads.
  - *Repair (label):* "χ reads no target or residual except the operator's keep code n_j, whose criterion is the row's own"; extend the test to perturb the flag's inputs at keep off.
- **ER4-m3. The symbol τ means three things:** the tag, the clip bound and the horizon. *Repair:* rename the clip bound (b_M) and the tag (ϖ or κ_j). Token-neutral.
- **ER4-m4. Gap replay earns gradient only within the post-gap part of its chunk.** If the iterator places a gap at a chunk's last frames, (a_g, b_g) see almost no credit. *Repair (harness):* place each synthetic gap at least 100 frames before a chunk end, or log the post-gap frames per chunk.
- **ER4-m5. The store's latents are those of θ at birth** (§17; labelled). This is a staleness source that grows with N. *Repair:* log the age distribution of replayed items' parameter versions per chunk; nothing else.

### Expressivity, special cases, literature
- **Against attention:** a constant-size map rewritten in a learned order. The store is never read.
- **Against SSMs:** spaced rewriting by old moments.
- **Against linear attention:** the age-0 corner is gated DeltaNet with multiple writes per step.
- **Against NTM and DNC:** the slots write a separate map instead of being read.
- **Against Kalman fast weights:** LMS, not RLS (no certainty).
- **Special cases:** as the check table says. Neither EQ2 nor the map family is a special case, and ER4 is not a special case of either.
- **Literature:** McClelland, McNaughton and O'Reilly 1995; Mattar and Daw 2018 (the tag-match term as "need"); Redondo and Morris 2011; PER and CLEAR as nulls.
- **Originality:** "living is replay at age 0", with the present competing with the past for the write, is new in the record, and new as a sequence-layer write rule as far as I can place it.

---

## ER5: code base v10.3 and harness v17

### Strongest form
**v10's 2,954 tokens unchanged, with every EQ seam closed in code, tests and labels, and one guard definition for every family.**
- An act reader is admissible iff it is invariant under the family's her-span group.
- It is certified either by not being formed with her source (a) or by invariance with value and derivative tests (b), with a power check, per-state tolerance and rank-change states.
- Acts are admitted only through a typed door.
- The draw record sits inside step t.
- One offline input stage serves every set.
- The QC clock-lag field is marked absent (verified from qc.py).
- Gaps are folded into frames.
- Lineage is a union record.
- Nine sets are re-summed on one κ footing, with the label that the cut order never selects a set.

Checked: byte identity of the five shown blocks (cmp.py); the guard procedure against EQ5's Γ♭ (certificate b) and J-ct-a (certificate a).

### Serious objection
None.

### Minor objections
- **ER5-m1. The two certificates certify different properties; say so beside the definition.**
  - (a) is functional independence from her source.
  - (b) is invariance under the linear her-span group. An admissible (b) reader may read A = S_∘∘ (her own key Gram) and any nonlinear structure outside the span.
  - CCEQ1 judged this acceptable for EQ5 (A holds her own key Gram, not her effect).
  - *Repair (label, B.8):* "certificate (b) is weaker than (a): it removes what her keys linearly explain, not her keys".
- **ER5-m2. G_f is declared by the family, so the definition is vacuous for a family with no source-indexed state.**
  - ER1, ER2 and ER4 hold joint or tagged states with no her-source index. As written, they could declare an empty leaf set and pass (a) trivially.
  - *Repair (harness):*
    - the harness derives G_f from the typed source declaration: a non-empty her-source leaf set is required for any declared form;
    - for moment states, T3 is mandatory wherever a prior has a her block, not "where declared";
    - a family without a source-indexed partition has `acts_forms = ∅` until its owner files one;
    - [P-ER1]'s J-allo-a must therefore declare which of its entries are her-source (for example, the record half re-entered from her rendered acts) before acts can be admitted. That is CCER3's to judge for routes.
- **ER5-m3. `num.sg_transparent` changes the backward graph; the derivative test uses `torch.func.jvp` (forward mode).**
  - Forward-mode AD through `detach` gives a zero tangent, so the blind spot CCEQ2 found is not closed as worded.
  - For EQ5 it does not matter, because ER6's envelope form is stationary (the sg-honoured and transparent derivatives agree).
  - *Repair (code, 0 tokens):* implement the transparent stop-gradient as an `autograd.Function` whose `jvp` and `vjp` are both the identity; test `num.sg_transparent_jvp` (a JVP through a stopped linear map equals the map).
- **ER5-m4. The power check asserts > 10⁻² for every random g on every synthetic state.** On early-life or uncorrelated states the reference reader barely moves, which would fail a correct guard. *Repair:* run the power check on states built with a declared her–his key correlation, and pass on the median over g.
- **ER5-m5. One V2 for every set is filed twice:** ER6's 100-ms lag-signature form (the [P-ER6] fill by v10.3-4) and ER2's V2′ at 10 ms. *Repair:* per ER5's own contract, ER6's rule is the stage. ER2's L1–L3 enter it as printed diagnostics, read by nothing, with ER2-S1's peak-anchored form. A joined criterion is an ES item. This is an engineering rule, not an operator row, and nothing is chosen by loss.

### Expressivity
Unchanged from v10. The guard is now an invariance under a declared group, which is the mathematically right form.

---

## ER6: one guard, three files, and J-tc-a

### Strongest form
**EQ5, EQ4 and EQ6 closed without a display change, and J-tc-a written in three lines.**
- **EQ5:** the population prior is partialled by its Schur complement (T3 exact), the her block is fp64 at tol₀ = 10⁻⁵, the gradient is the exact envelope form, and the price is on the launch footing.
- **EQ4:** V1 is fitted on listener-quiet spans, V2 is decided by a lag signature against a placebo, and the door has a bound test.
- **EQ6:** the broadcast is fixed, windows are chunk-aligned, and the null's keep scope is labelled.
- **J-tc-a:** her draw and a never-rendered ghost draw from the same head, each typed by the lived change definition, are written as source rows.
  - Live, the ghost is an exact placebo, so the lift difference is a randomised, calibration-free estimate of when her act moves him.
  - It is read by his side only, by a one-way partition proved by induction and certified by (a).

### Serious objection
None.

### Minor objections
- **ER6-m1. In training the ghost is not a placebo; the "no calibration assumption" claim holds live only.**
  - In training ε_t = clip((z^R − ẑ)/e^{ŝ/2}) is her recorded deviation. It has the ghost's law (truncated N(0, I), independent of F_{t−1}) only if the act head is calibrated **in law**, a stronger condition than J-tc-inn's mean calibration.
  - The train-time contrast is therefore her recorded unexpected change against a one-sample draw of the head's law: an innovation contrast with a **Monte-Carlo compensator**. ER6's "proxy" label is right but understates this.
  - *Repair (label and test, 0 tokens):*
    - label: "in training, the draw-minus-ghost contrast is an innovation contrast whose compensator is one draw from the act head's law; it is null-centred only where the head is calibrated in law";
    - print the PIT/KS of implied draws per coordinate beside every J-tc-a result.
- **ER6-m2. One ghost doubles the contrast's variance.**
  - Only E[ê(ε′) | F_{t−1}] matters for the null identity. Averaging K i.i.d. ghosts keeps exact centring and divides the ghost's variance by K.
  - *Repair (engineering arm, about +8 tokens if displayed as a mean, or 0 if the mean is a where-listed primitive over the counter-based generator):* `ghost_k ∈ {1, 4}` at gate scale, chosen by measured time and held-out L_pred, never as a level.
  - For J-ct-a's **sigmoid** event map, the critics' [u]± form can be centred exactly at no sampling cost: subtract each unit's E[σ(w·c^z)] by 1-D Gauss–Hermite (w·c^z is Gaussian up to truncation). ER6's objection to that form is then answered there. The timed family's hard threshold has no such reduction, so the ghost is right *there*.
- **ER6-m3. V2's window assumes ô is known to a frame.**
  - Σ_c compares r̂ at ô ± 1 frame with 3 ≤ |ℓ| ≤ 10, but ô is unmeasured (δ's fallback). If |ô| ≥ 2 frames, the comparison window overlaps the true acoustic lag.
  - *Repair:* ER2-S1's peak-anchored sharpness rule, with the 100-ms form kept as the fallback where the native arrays are absent.
- **ER6-m4. J-tc-a is now the longest setting (1,038 R wr.).** The act head accounts for about 170 tokens of it. *Repair (count transparency):* print the act head's share beside the count, as EQ4 did for J-ct-a, so the timed family's own growth (+96 in (2), +100 in (3) without the head) is visible.
- **ER6-m5. The induction's statement should name its inputs.**
  - Live, her inputs include her rendered act at t + 1, and his inputs include his realised response to it. The induction is "given the inputs", and the boundary labels say so (O7-10).
  - *Repair (wording, §5.2):* "for every t, conditional on the input stream (which, live, carries his realised responses to her rendered acts)".

### Expressivity, special cases, literature
- **J-tc-a is an intention-to-treat contingency table whose instrument is her own randomised draw, with a perfect negative-control exposure (the ghost)**: negative controls in causal inference (Lipsitch, Tchetgen Tchetgen and Cohen 2010, from memory). A trained sequence state with a built-in negative control is new in the record.
- **Special cases:**
  - in training, J-tc-a ≈ J-tc-inn with her actual rows replaced by implied-draw rows and her compensator replaced by a one-sample act-head compensator (ER6-m1);
  - replacing the ghost by its conditional mean would be J-tc-inn's form with the head's law in place of her clock's law;
  - EQ6 main is not a special case (its her rows are her lived changes).
- **Against the other operations:** as EQ6 and J-ct-a.

---

## Most promising and boldest

- **Most promising: ER3.**
  - Its line (1) is EQ6's to the byte, and its table is J-tc-inn's.
  - It adds the one property no trained state in the record has: an invariant that holds for every parameter value. It closes CCEQ1's EQ6-m2 by construction.
  - Its objections are a reparametrisation (ω_max), a reported arm (`null_view = his_only`) and two gate cells (ES1′, ES1″), all at 0 tokens.
  - Its adder on a set that holds EQ6 is about 10.4 data-centre GPU-h.
- **Boldest: ER4.** It removes the write of the present ("living is replay at age 0"), so what she keeps is decided by reuse alone. It turns the record's oldest untested claim (S6, state-tagged replay) into two lesions at equal state. It pays honestly: +10–20 % in tokens and the costliest lean of the new fields (31.9).

Noted beside the picks: ER2 is the only design that got shorter, and the cleanest learned operation of the round. ER1 is the first operation whose Principle-6 property is a theorem of the operation.

---

## Joins and special cases (each at most three equations)

**Special cases, in one list:**
- EQ6 main ⊂ J-tc-inn ⊂ ER3 (at λ_G = 0, B = 0, `null_view = full`).
- J-vp at M ≡ M₀ = a VAP head on a gated linear recurrence.
- ER4's age-0 corner = gated DeltaNet with multiple writes, in EQ2 `f = linear`'s direction.
- ER1 at β = 0 = one-minute causal attention.
- ER1 at `incentive = linear` = Keramati and Gutkin's Eq. 13, tied.
- J-tc-a in training ≈ J-tc-inn with a Monte-Carlo compensator (ER6-m1).
- The LMS rungs ER2's M and ER4's map sit beside v10's Kalman rung and EQ5's profiled RLS.

**Joins written this round, checked:**
- J-tc-a (ER6): 935 / 955 / 1,038 ✓, one-way ✓.
- J-allo-a (ER1): the same three lines; needs ER5-m2's declaration before acts.
- J-rp-ta (ER4): about 900, an estimate, not written.

**Joins proposed for ES (estimates from the filed lines on this script):**
- **J-tc-a-e, the e-process on the randomised contrast** (ER3 × ER6).
  - Use ER6's three lines, with ER3's bank added to (2·tc-a) as a tuple component (as ER3's (2·e) does).
  - The bet reads the **draw-minus-ghost** trace b^{ê(ε)} − b^{ê(ε′)} in place of her innovation trace.
  - Estimate: 935 + about 150 ≈ **1,085 weak; about 1,105 strong; about 1,188 R wr.** That is three lines, the longest ever filed.
  - **Its property, derived here:** if the bet size s and his null c• read a view that excludes her rows altogether (ER3-m1's `his_only`, extended to her lived rows), then live θ is symmetric in law (ε ↔ ε′ exchange) and independent of (p, c) under "her draw does not move him". Then E[g] = E[θ·p] − E[log Σc e^θ] ≤ 0 − log Σc e^{Eθ} = 0 **for any null law c, calibrated or not** (Jensen on log-sum-exp).
  - So the bank's log-growth rate under that null is non-positive whatever his null model is (sets.py, random numbers: largest mean growth −0.003; not evidence).
  - Ville's bound on e^𝓜 still needs c calibrated; non-positive growth does not. Read in plain words: live, evidence cannot grow on average from a wrong model of him, only from her draw moving him.
- **J-rp-allo, need-conditioned replay** (ER1 × ER4).
  - ER4's three lines, with ER1's body h as a tuple component of (1·rp) and ER1's incentive s_j (displayed in (2·rp)) added to χ's logit as β·s_j. The tag source becomes [code°; h°].
  - Estimate: 461 + 199 + about 90 ≈ **750 R sym.; about 830 R wr.**
  - It keeps ER4's non-expansiveness (χ is still a softmax with Σχ ≤ ρ) and ER1's P1 (at satiation, replay equals need-free replay bit for bit).
  - It gives ϑ_N's site in the stored item's her-half and turns Mattar and Daw's "need" into a satiable term.
- **J-vp-tc** (ER2 × EQ6): (1) EQ6's change ⊕ ER2's recurrence and projection; (2) table ⊕ M; (3) one read. About 860 weak. Three lines by the tuple precedent (R-R1: 5 state rules). Write it only if V-T shows the two states complementary.

**Refused:**
- ER1's incentive on v10's map read (four lines; ER1 says so);
- ER4 inside the map family's (1S)/(2S) (four assignments);
- ER3's bank on EQ4 (no law of his timing, so no null to bet against).

---

## For the home desktop (proposed, not decided; the final set is the operator's)

**Three designs from rounds EA–ER: EQ6 (timed contingency, with J-tc-inn's gate cell), ER3 (its e-process bank, as an adder on EQ6) and EQ2 (memory with her acts).** All are on the shared anchor (v10.2's map family with EH2, plus EN2 lean: 146.9 + 20.75) and v16/v17's footing (R once, H\*_gate once, the readings cache 0.75 once).

**Blocks (central, net of phase 0b):**

| Block | Data-centre GPU-h | Source |
|---|---|---|
| EQ6 lean | 15.7 | ER6 §4.5, at CCEQ2's +10 % |
| ER3 adder | 10.4 | ER3 §10.3, with EQ6 in the set |
| EQ2 memory and acts | 25.45 + 8.5 | — |
| ER1 lean | 13.1 | — |
| J-tc-a adder | 10.3 | — |
| ER2 with EQ6 in the set | 8.90 | — |

**Footings:**
- Data-centre = A100-80G-class GPU-h. Home = one 24-GB card at κ 1.3 / 1.6 / 2.0.
- The per-card columns use CCEQ2's one footing per block: anchor 1.42 / 1.87; EQ6 1.10 / 1.54; cache 1.80 / 2.35; ER3 1.15 / 1.62; EQ2 1.24 / 1.62 and acts 1.34 / 1.85; ER1 1.67 / 2.15; J-tc-a 1.15 / 1.55; ER2 1.16 / 1.68.
- Planning priors, not measured. Owners' low–high ranges are in their files.

| Proposal (not a ranking) | Blocks | Data-centre (central) | Home GPU-h at κ 1.3 / 1.6 / 2.0 | **Home days at κ 1.3 / 1.6 / 2.0** | 4090 / 3090 (one footing) |
|---|---|---|---|---|---|
| **R1: anchor + EN2 + EQ6 + cache + ER3** | 167.65 + 15.7 + 0.75 + 10.4 | **194.50** | 252.9 / 311.2 / 389.0 | **10.54 / 12.97 / 16.21** | 269 h, 11.2 d / 356 h, 14.9 d |
| **R2: R1 + EQ2 memory and acts** | + 33.95 | **228.45** | 297.0 / 365.5 / 456.9 | **12.37 / 15.23 / 19.04** | 312 h, 13.0 d / 413 h, 17.2 d |
| **R3: anchor + EN2 + EQ2 + EQ6 + cache** (CCEQ1's P2 at EQ6's +10 %) | 167.65 + 33.95 + 15.7 + 0.75 | **218.05** | 283.5 / 348.9 / 436.1 | **11.81 / 14.54 / 18.17** | 300 h, 12.5 d / 396 h, 16.5 d |
| for scale: R1 + ER1 lean (ϑ_N's site; satiable body) | + 13.1 | 207.60 | 269.9 / 332.2 / 415.2 | 11.24 / 13.84 / 17.30 | 291 h, 12.1 d / 385 h, 16.0 d |
| for scale: R1 + J-tc-a adder | + 10.3 | 204.80 | 266.2 / 327.7 / 409.6 | 11.09 / 13.65 / 17.07 | 281 h, 11.7 d / 372 h, 15.5 d |
| for scale: R1 + ER2 (with EQ6's cells borrowed) | + 8.90 | 203.40 | 264.4 / 325.4 / 406.8 | 11.02 / 13.56 / 16.95 | 279 h, 11.6 d / 371 h, 15.5 d |
| for scale: anchor + EN2 + ER4 (ER4's figure) | + 31.9 (incl. its own R and tests) | 199.5 | — | 10.8 / 13.3 / 16.6 | 278 h, 11.6 d / 366 h, 15.2 d |

**What each adds:**
- R1 adds the timed contingency state with its calibrated "when" per person, J-tc-inn's observed-over-expected cell, and the only state with an anytime-valid invariant. ES1′ and ES1″ (+≈ 1.7) are inside the ER3 adder's range.
- R2 adds the most rigorously certified memory and the only act head in a first wave.
- R3 is the EQ-round set on the corrected EQ6 footing.

**Caveats:**
- ER3's adder is priced before ER3-S1's ω_max and ER3-m2's two cells: +≈ 1.7, which moves R1 to about 196.2 (13.08 days at κ 1.6).
- **Prices only. Which set is trained is the operator's. No cut order selects among these.**

---

## Slots for round ES (a deepening round)

If ES starts after 2026-12-23 03:00 KST it has 2 designers and 1 critic, and rounds then run once a day at 14:00 KST. Both versions follow.

**Six designers (all deepening):**

| Slot | Deepens | What it does |
|---|---|---|
| ES1 | ER5 | **v10.4 and harness v18, filling [P-ER1] to [P-ER4] and [P-ER6]:**<br>• G_f derived by the harness from typed source leaves, with non-empty leaves required and T3 mandatory where a prior has a her block (ER5-m2);<br>• the transparent stop-gradient in forward and reverse mode (m3);<br>• the power check on correlated states (m4);<br>• one V2 in the stage (m5, with ER2-S1's peak-anchored rule);<br>• the ER blocks in the set table (none ranked);<br>• R-R1's state-rule column. |
| ES2 | ER3 | **The e-process, operational:**<br>• ω_max and the lived-time ARL reading (S1);<br>• `null_view = his_only` (m1);<br>• ES1′ and ES1″ (m2);<br>• predictable presence (m3);<br>• the e-detector wording (m4). |
| ES3 | ER6 + ER3 | **J-tc-a, final, and J-tc-a-e written:**<br>• the train-time label and the implied-draw PIT (ER6-m1);<br>• `ghost_k` and the 1-D centring of J-ct-a's [u]± (m2);<br>• J-tc-a-e in three lines with the non-positive-growth proposition stated and its scope labelled. |
| ES4 | ER1 + ER4 | **J-rp-allo, need-conditioned replay:**<br>• ER1-S1's wording or the `full_step` arm;<br>• ER1-m2's coordinate label;<br>• P1 and ER4's non-expansiveness restated for the join;<br>• ϑ_N's site in the stored item;<br>• counted on both footings. |
| ES5 | ER2 | **J-vp, final:**<br>• the peak-anchored leak rule (S1);<br>• the stale-step wording (m1);<br>• VAP citations (m2);<br>• M bounded (m3);<br>• the overlap print (m4);<br>• J-vp-tc only if its V-T cell is booked. |
| ES6 | ER4 | **Replay, final:**<br>• conditional non-expansiveness (m1);<br>• the keep-code label and test (m2);<br>• symbols (m3);<br>• gap placement (m4);<br>• J-rp-ta written and counted against EQ2's 723. |

**Two designers (one critic covering mathematics, trainability and principles):**

| Slot | Deepens | What it does |
|---|---|---|
| ES1 | ER3 + ER6 | **J-tc-a-e and the e-process made operational in one file:**<br>• ER3-S1, m1–m4;<br>• ER6-m1, m2;<br>• J-tc-a-e in three lines with its growth proposition;<br>• ER3 main kept as the act-free setting. |
| ES2 | ER5 | **v10.4 and harness v18:**<br>• ER5-m2 to m5;<br>• [P-ER1] to [P-ER4] and [P-ER6] filled from the filed ER designs (with ER1-S1's and ER2-S1's repairs as their owners' wording);<br>• the ER blocks re-summed on CCEQ2's κ footing, none ranked, with the cut-order label. |

---

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
