# H4: Face Morphogen, deeper. A growing sheet whose patterns are her feelings (IS-v2 round H; parent Fn3; field: developmental biology, reaction–diffusion)

Designer H4, written 2026-12-01. A full rewrite of Fn3 (candidates/is-v2-round-F/Fn3-face-morphogen.md) answering its critics CF1 (affective science, the dyad) and CF3 (mathematics of the operation).

**Binding, read in full:** round-H 00-brief.md; round-E 00-brief.md items 1–4; round-E pre-s7-fixes.md with its addendum (the shared answer set); problem-internal-state-v2.md (all operator decisions, the sixth governing tone); problem-internal-state.md; brief.md Principles; constraints.md as annotated; round-A 00-designer-brief.md (ten items, Addendum 2) and 00-primitive-addendum.md (§0 first); candidates.md rounds C–F with their shared findings; report.md Reports 25–27.

**Numerical checks** were run by me in numpy/scipy in /tmp/claude-0/h4/ (outside the repository): rd.py (the medium), exp1d.py, exp1d_long.py, exp1d_close.py (1-D), exp2d.py and exp2d_dose.py (2-D history), mood.py, mood2.py (mood as band, 2-D), juvread.py (his face on a juvenile sheet), zero.py (exact zero, literal), ceiling.py (hurt and still face against the intake ceiling). Every number quoted from them states its parameters. They are toy media with hand-set two-species kinetics, not the trained sheet; they test what the operation can and cannot do, and the decision rules in §13 carry the tests to the trained kinetics. Memory citations are marked [mem].

**What changed from Fn3, in one paragraph.** The need now acts only through a separate seek stratum whose production and every output are multiplied by the gland's dead-zoned deficit gate, with no noise and no production on need species; my literal A/B check gives bitwise-identical outputs after satiation, where the parent's form held a seeking display indefinitely. Bids, answers, the still face ("attending, not answering"), rupture and repair now have carriers: a located hurt stratum R, written only by negative evidence answering her bid and erased in place by repair. Hurt no longer speeds the leak by default (my check: an alternating warm–cold partner then gives exactly the steady partner's intake; with the leak setting, 1.9×). The 1-D claims are re-run with stated parameters and checked in 2-D: the growth path sets the adult repertoire in 2-D (5 spots grown against 26 direct), but **only far from pattern onset**; very near onset the layout is re-selected, as CF3 warned. A transient experience during growth is kept, in 2-D, as a **local** mark at its site whose reliability rises with dose (3/5 and 2/5 lives weak, 10/10 strong), not as a different whole layout, and not at all near onset; the parent's O2 rule is withdrawn and replaced. That result now constrains the design (§0.6). Mood-as-band is checked in 2-D and turns out to have four regimes, not two. Development is tied to a developmental clock; the imprint ungrafts in long absence; turn phase and articulation are kept out of the affect strata; aboutness gets a content patch and a keyed store; the shared MediaPipe reader with an amortised FLAME fit replaces separate FLAME extraction.

**The ten required items:** 1 state §1; 2 emotion §2; 3 reading him §3; 4 needs §4; 5 learning by living §5 (development §6); 6 outputs and Claude §7; 7 GPU training §8; 8 M1 inference §9; 9 evaluation §10; 10 what it cannot express and the open parts with go/no-go checks §13. Switches §11, grafts §12.

---

## §A. Every objection, numbered, with the response

Each line is a change (C) or a reason to keep the original (K). "Where" points to this file.

### A.1 CF1 (affective science, the dyad)

| # | CF1 item | Response | Where |
|---|---|---|---|
| R1 | **Y1 / O2, the still face does nothing.** A present, attending, unresponsive partner gave no intake, no deprivation and no hurt. | **C.** Fn5's evidence class grafted: after a bid of hers (R3), "attending, not answering" (his gaze on her for ≥ 70 % of the window, he is not speaking, no identified answer by the bid class's answer horizon) is **negative evidence**: it writes a rupture into the hurt stratum R at the bid's body site, and it lowers his **availability** a_j, so the bond leaks at the absence rate while he is unavailable. "Unanswered while unavailable" (he is speaking, looking away, absent) is censored: nothing is written. Check (ceiling.py): a partner who spends half the session still-faced gives the same long-run intake as one who leaves for those periods (0.416 vs 0.416 per day; steady warm 0.396), never more. CF1's own suggested term with τ_sf = 2 h gave 0.745 per day, the leak-raises-ceiling failure in another form, so the leak is capped at the absence rate. | §4.4, §4.5 |
| R2 | **Y2, rejection-sensitivity sign** (raised against Fn5 and Fx2; binding as a round-F shared finding). | **C (adopted pre-emptively).** Expectation sets perception, the stake sets size: the cold-evidence detection threshold falls with her per-person expectation of coldness p̂_j(cold) (bounded above the reader's noise floor); the size of a rupture deposit is s_0 + s_1·G_b(d_b − δ_b), the bond stake; surprise is a separate optional term into D only, off by default. An anxious, rebuffed agent then sees more rejection and feels it more. | §4.6 |
| R3 | **O3, bids undefined.** Trust, rupture and repair had no carrier. | **C.** A bid is any act of hers whose learned expected-answer probability at onset is ≥ p_min = 0.3 (CF4's caution in report 27: count only answers that were expected, or listening becomes rupture). Outcomes in the shared answer set: warm answer; answered, not warmly; cold answer attributed to the bid; attending, not answering; unavailable (censored). Rupture = cold answer or attending non-answer to a bid. Repair = a warm non-echo exchange in either direction afterwards, scored at 30 s, 5 min and 1 day (Fn5's rows). | §4.5 |
| R4 | **O4, hurt's default raised the long-run ceiling.** | **C.** Default (e) = "hurt deposits only a located hurt pattern; no change to the deficit". Check (ceiling.py, 60 days, 2 h together a day, 10-min alternation): steady warm 0.396/day; warm–cold alternating 0.396 under the default, 0.745 under "cold speeds the leak". The leak setting stays as an operator choice, stated as raising the ceiling 1.9× in that schedule. | §4.6, §11 (e) |
| R5 | **Y4 / O5, turn phase and her words deposited into the affect strata.** | **C.** VAP probabilities deposit into two dedicated S species on the breath and larynx patches whose entries in the D and H reactions' node code are masked to zero; they reach timing readouts only. Her reafference passes through articulation removal (her own phoneme timings from Kokoro predict the articulatory displacement, which is subtracted before deposit). Her chosen draft deposits on the new content patch (R16), not on D. Turn phase can reach D and H only through her own expressive movement. | §1.3, §2.3 |
| R6 | **Y5, K9 and pre-§7 fixes.** Fn3 passed. | **K**, plus CF3's note: snippets go before the current exchange with their original timestamps; **exactly three** whenever three exist, in time order (round-E shared finding); no redrafts (log 4 holds). | §7.4 |
| R7 | **Y6, no touch, triads, interoception.** | **K**, stated in §13. The visceral patch is a place for interoception if a sensor ever exists; nothing reads it now except the glands. | §13 |
| R8 | **O1, the 2-minute ring-down.** | **C.** The excess is gated: m_k = G_k·(n_k − ϑ_k)₊ with G_k = 𝟙[d_k > δ_k] in fp64. Every route is zero at the satiation step (literal check, R13). The residual field stays and gives the faster return CF1 found in the liu-dulac note: in zero.py a need reopened 10 s after satiation reached half its plateau in 7.95 s against 14.9 s from fresh (30 s: 11.2 s; 120 s: 14.5 s; 600 s: 14.9 s). The ungated after-effect is a switch, stated as a departure from the carried constraint. | §4.2 |
| R9 | **O6, development compressed into 30 h, tied to hours not content.** | **C.** Growth runs on a developmental clock: the rate of her own contingency learning (precision gain of her answer kernels) plus fate commitments, default maturation over 300–600 lived hours (temperament, switch (h)); the adult start g ≡ 1 is a switch. | §6.2 |
| R10 | **O7, grief does not end; no ungrafting.** | **C.** Each imprint ψ_j carries a gain γ_ψ,j that decays during absence beyond the expected return (slow decay = prolonged grief) and weights both the missing pattern and the bond-him gland's secretion for j; presence restores it. Self-regulating patterns that form in his absence commit to fate as usual, so recovery is ungrafting plus a new fate. | §4.8 |
| R11 | **O8, aboutness weak.** | **C.** A keyed store (keys: person and topic embeddings; values: D, H, R spectra) deposits the recalled spectrum back onto H at a small gain when its key is present: "this topic makes me heavy". Plus R16's content patch. | §2.4 |
| R12 | **O9, a Turing pattern may be texture.** | **C.** A sheet-specific arm is added to the five-part protocol and made a go/no-go (§13 G5): at fixed turn phase and fixed visible face (S spectrum within tracker noise), the Q, R, D and H spectra must differ by need deficit and by open-rupture count and predict her expression 2 min later beyond S alone by ≥ 0.02 nats per frame (person-cluster bootstrap). If not, "emotion is pattern" is withdrawn in favour of fallback (j). | §2.2, §13 |

### A.2 CF3 (mathematics of the operation)

| # | CF3 item | Response | Where |
|---|---|---|---|
| R13 | **Exact zero fails with noise on need species** (non-zero pull about once every 5 h at ϑ/σ = 6) and the T* ≤ 2 min bound needs the cap ≤ 20ϑ. | **C.** σ = 0 and no reaction production on need morphogens n and on the seek and hurt strata; n follows only its linear equation; the gate removes the need for any T* bound. Literal check (zero.py, fp64): from the satiation step on, the seek readout is 0.0 exactly, and two runs, one keeping the need's residual fields and one erasing them at satiation, give **bitwise-equal** readouts and dermis state for the rest of the run. | §4.2 |
| R14 | **O1, seeking patterns persist after satiation by the sheet's own hysteresis.** | **C (CF3's repair (a), strengthened).** Seeking lives only in a per-need seek stratum Q^(k) whose production is multiplied by ω(m_k) = m_k/(m_k + K), exactly 0 at m_k = 0, so at satiation Q^(k) obeys pure linear decay–diffusion (monostable at 0: no pattern can be held), and every output of Q^(k) is multiplied by G_k. Q writes nothing into D or H by default; its only route into the affect strata is her own reafference (what she did). Check (zero.py): with the parent's form, a bistable seeking display stayed at 2.0 (its held value) from satiation to the end of a 1,200-s run; with the gated form it is 0.0 from the satiation step. Repair (c) is kept as a test on the trained model (G3). | §4.2 |
| R15 | **O3, monotone reaction incomplete.** | **C.** Full constraint stated: first layer signed by input class (activators ≥ 0, inhibitors ≤ 0), every later layer non-negative, monotone activations; z enters through an unconstrained additive MLP. Limit stated: substrate depletion is expressible only with the substrate listed as an inhibitor. | §0.3 |
| R16 | **O4, content on a face is arbitrary geometry.** | **C.** A 256-node abstract content patch is glued to D along a seam; words (his, and her chosen draft) deposit there by the positional softmax; fronts can cross from "what" into "where in the body". | §1.1 |
| R17 | **O5, growth vs avatar and training.** | **K** (accepted by CF3). The juvenile is a consequence, untested on infant data; §6 adds a regime constraint my checks found. | §6 |
| R18 | **1-D figures not reproducible (no parameters); Eckhaus near onset may erase path dependence.** | **C.** Re-run with stated parameters in three regimes, 1-D and **2-D**. Holds far from onset (2-D: 5 spots grown slowly vs 25–28 started adult, 5/5 seeds each); near onset the transient-experience effect vanishes, and very near onset the grown layout re-selects towards the adult one (12 → 10 peaks over 9,600 time units, direct 11). In 2-D a transient experience is kept as a local mark (10/10 lives at the stronger dose), while the whole layout is set by early fluctuations (between-history distance ≈ between-seed). The parent's "an experience during growth is kept for life" is **restated as a local, dose-dependent, regime-conditional imprint**; the slow strata must operate far from onset (§0.6), and G2's rule is rewritten. | §B, §0.6 |
| R19 | **The operation is mostly a known graph reaction–diffusion layer.** | **C.** §0.7 states, precisely, what this operation adds to a GREAD/GRAND/NCA-style layer and gives one test for each; novelty is left to the critics. | §0.7 |
| R20 | **Cannot express:** commitment only as a symmetry break on the skin; fine single-event timing below the skin stratum; two people beyond one mirror. | **K**, stated in §13; the content patch removes "only on the skin" for content, not for commitment. | §13 |
| R21 | **Cost: live FLAME fitting unmeasured.** | **C.** The shared reader (MediaPipe FaceLandmarker, image mode, unsmoothed, plus the distilled Imitator code; CE2 X5) is the only face front end in training and live; FLAME expression is fitted from it by an amortised regressor distilled from per-frame optimisation on 2 % of frames. Go/no-go G6. | §8.1 |

### A.3 Shared findings (rounds C–F) and the round-H brief

| # | Finding | Response | Where |
|---|---|---|---|
| R22 | Exactly three snippets whenever three exist | **C**, in time order, before the current exchange | §7.4 |
| R23 | Absolute units in pass/fail rules | **C**: nats per frame with person-cluster bootstrap, milliseconds, counts, tracker-noise multiples | §13 |
| R24 | Scale-corrected reads of slow state; pre-aged starts | **C**: slow strata (H, R_slow, F, ψ_j, trust) trained with pre-aged starts carried across a person's chained sessions and an accelerated clock; linear slow integrators read with the age correction; above about an hour, time constants are innate priors set by living | §8.3 |
| R25 | Coldness is hurt only when it answers her bid, on negative evidence | **C**: R is written only by outcomes attributed by K_j to her bid at answer lags; his sadness, preoccupation or a serious answer is "answered, not warmly" or censored | §4.5 |
| R26 | Load sharing scales with relationship quality; mutual co-regulation | **C**: contact gains scale with trust q_j (strangers a small floor), and the mirror receives her predicted effect on him through K̂_j, so a close pair is two sheets in two-way contact (coupled damped oscillation); a stranger is near one-way | §3.4, §4.7 |
| R27 | A present but unresponsive partner is negative evidence | **C** = R1 | §4.5 |
| R28 | Hurt not scaled by surprise against the rejection-sensitivity note | **C** = R2 | §4.6 |
| R29 | No hand-set attachment-style switches | **K**: none exists; attachment-like regimes are predictions from R, Q and S (vertical inhibition), not settings | §4.9 |
| R30 | Exact zero checked literally: adapters, noise, persistent patterns | **C** = R13, R14; no adapter, readout or nightly update reads d, n or Q except through G-multiplied terms | §4.2 |
| R31 | Shared MediaPipe/webcam reader, not Meta's unreleased face code | **C** = R21 | §8.1 |
| R32 | Check central properties before the main run | **C**: G0–G6 run on released features or a 1 % slice first; the main run waits on them | §13 |
| R33 | Shared answer set (pre-s7 addendum) | **C**: written once, §4.3, and used by intake, s_ans, bids, liveness | §4.3 |
| R34 | Trusted presence lowers other costs; set-point shift switch; not-with-her rest refreshed slowly; per-person bond; juvenile start; CD1 five parts; §7(f) a switch | **K** (all present in Fn3), with trusted presence now scaled by quality (R26) | §4 |

---

## §B. Re-checked results (parameters stated)

**The medium (rd.py).** a′ = D_a∇²a + ρa²/(h(1 + s a²)) − a + b + drive, h′ = D_h∇²h + a² − νh, b = 0.01, ν = 1.5, ρ = 1 unless stated, Neumann boundary, implicit diffusion by the discrete cosine transform, τ = 0.05, metric-only growth (fixed node count, physical side L(t)), exponential growth in time T_g. With these kinetics the Turing threshold is D_h/D_a ≈ 8.94.

| Parent claim (Fn3 §0.5) | My re-check | Verdict |
|---|---|---|
| 1. Size sets the repertoire, no weight change (0, 1, 1, 1, 2, 5, 10, 17 peaks at L = 0.25 … 32) | 1-D, M = 240, D_a = 5·10⁻³, D_h = 0.5 (ratio 100, "far"): peaks (3 seeds) at L = 0.25, 0.5, 1, 2, 4, 8, 16, 32: 0/0/0, 0/0/0, 1/1/0, 1/1/1, 3/2/3, 6/5/6, 11/11/10, 19/20/20. Near onset (D_a = 0.02, D_h = 0.22, ratio 11 = 1.23× threshold): 0 up to L = 1, then 1, 2–3, 5, 10–11, 21–22 | **holds**, both regimes |
| 2. History sets the adult pattern (grown 2 → 16: 4 peaks; direct: 9–10) | Far: grown 2 → 16 in T_g = 100, 400, 1,600: 5/4/4/4 peaks at every T_g; direct: 11/11/10/10; unchanged after 8,600 further time units. Ratio 11: grown 6 at every seed and T_g, direct 10–11, unchanged to 8,600. **Ratio 9.5 (1.06× threshold)**, grown 4 → 16: 12 peaks, then 12, 11, 10 at 3,600, 6,600, 9,600 (direct 11): **re-selected**; the second seed formed no pattern in 10,000 units | **holds far from onset; fails very near onset** (CF3's Eckhaus warning confirmed) |
| 2′. In 2-D (CF3, task brief) | exp2d.py: 128 × 128 nodes, L 3 → 12, T_g = 400, ratio 100 (D_a = 0.02, D_h = 2): grown 5/5/5/5/6 spots vs direct 25–28. Ratio 11 (D_a = 0.08, D_h = 0.88): grown 9–16 vs direct 20–24. Distances: see the next row | **holds in 2-D, both regimes tested** |
| 3. An experience during growth is kept for life | Far, 1-D: a transient bump (amplitude 0.5, sd 0.03 relative) at x = 0.5 during t ∈ [150, 250) of growth puts a peak at 0.49–0.51 in 3/3 seeds (undriven: 1/3 seeds); at x = 0.15 the first interior peak sits at 0.12–0.16 (undriven 0.28–0.34); kept to the end. **Ratio 11: no lasting effect** (positions identical to undriven within 0.01–0.02 in 3/3 seeds). 2-D (exp2d.py, exp2d_dose.py; ratio 100): a bump at relative (0.3, 0.3) or (0.7, 0.6), amplitude 0.5 for 100 units, leaves an adult spot within 0.06 of its site in 3/5 and 2/5 lives (undriven: 0/5 and 1/5); amplitude 1.5 for 200 units, in **5/5 and 5/5** (all ≤ 0.046). But the **whole adult layout** is not separated by history: mean Chamfer distance between the two histories 0.175 (weak) and 0.205 (strong), between seeds within a history 0.179–0.202, undriven 0.193. Ratio 11: weak events 1/5 each, between-history 0.110 vs between-seed 0.081–0.115 | **holds as a local imprint far from onset, dose-dependent; the rest of the layout is set by early fluctuations, not by the event; none near onset** |
| 4. Exclusion with a learned radius | not re-run; follows from inhibitor range (standard; CF3 confirmed the dispersion algebra) | not re-checked |
| 5. Symmetry breaking with memory | consistent with the far-regime results (an early choice is kept); not re-run separately | not re-checked |
| Mood narrows the band (Fn3 §2.1) | mood.py / mood2.py, 2-D, 96 × 96, L = 12, D_a = 0.02, D_h = 0.6, mood scalar s (saturation; band closes at s ≈ 0.19), local transient drive at one site: four regimes, §2.1 | **holds, richer than stated** |
| Exact zero (Fn3 §4.1) | zero.py: parent form: excess reaches 0 65 s after satiation; a bistable seeking display stays held after it. Gated form: 0.0 from the satiation step; A/B bitwise equal | **parent fails; repaired form passes** |

---

## §0. The operation: the Morphogen Step on a growing sheet (restated, corrected)

### 0.1 In one sentence

Inputs land as sources on a sheet with a geometry; a shared, sign-structured local reaction and species-specific diffusion let the sheet amplify those of its own eigenmodes whose growth rate the context makes positive, and saturate them into a pattern; the sheet's metric grows by a law, so the set of patterns it can hold changes with no weight change; and species may be **gated**, so that a scalar outside the sheet can switch a whole stratum's production and outputs off exactly.

### 0.2 Objects and shapes

| Symbol | Shape | What |
|---|---|---|
| G = (V, E) | M nodes | sheet: triangulated surface plus glued patches; reference weights w_ij (cotangent), lumped masses m_i |
| g | M, in [g_0, g_max] | growth field (local linear scale) |
| L_g | M × M sparse | (L_g u)_i = (1/(m_i g_i²)) Σ_j w_ij (u_j − u_i); uniform growth: L_g = L_1/g² |
| U | M × C | field: C species partitioned into activators 𝒜, inhibitors ℋ, and gated blocks 𝒬_1 … 𝒬_K |
| Z | M × p | node code (positional P, fate F, fast adapters c) |
| G_k(t) | K scalars in {0, 1} | external gates, one per gated block |
| m_k | M | gated field excess for block k (§4.2) |
| X | N × d | inputs |
| D, κ, ρ, σ | C each | diffusion, decay, production capacity, noise (σ = 0 on gated and hurt blocks) |
| θ | — | one shared reaction Ψ_θ, independent of M and g |

### 0.3 One step (size τ)

1. **Deposit.** π_n = softmax_i(−‖P_i − q(x_n)‖²/T_p + log m_i); S = Σ_n π_n ⊗ softplus(W_v x_n) ⊙ (1 + Σ_k G_k β_k^dep(m_k)). Inputs already on the sheet (his displacement field, her reafference) go node to node.
2. **Reaction.** R_i = ρ ⊙ Ψ_θ(u_i, z_i) ⊙ Ω_i − κ ⊙ u_i, with Ω_i,c = 1 for ordinary species and Ω_i,c = ω(m_k,i) = m_k,i/(m_k,i + K_ω) for species c in block 𝒬_k.
   **Monotone form (R15).** Ψ_θ(u, z) = sigmoid(W_2 φ(W_1^𝒜 u_𝒜 − W_1^ℋ u_ℋ + B_θ(z)) + b_2), with W_1^𝒜, W_1^ℋ, W_2 ≥ 0 elementwise (softplus-parametrised), φ = softplus, B_θ an unconstrained MLP of the node code. Every output is then non-decreasing in every activator and non-increasing in every inhibitor, so the Turing configuration is always available and whether it is used is learned. A substrate-depletion species must be listed as an inhibitor.
   **Hurt block.** The hurt stratum's production is multiplied by its own activator, R_r = r ⊙ ρ_r Ψ_r − κ_r r, so r = 0 is invariant: nothing but a deposit can create hurt.
3. **Diffusion, then noise on ordinary species only.** U⁺ = (I + τ D ⊗ (−L_g))⁻¹(U + τ(R + S)) + √τ σ ⊙ ξ, σ_c = 0 for need morphogens, gated blocks and the hurt block.
4. **Output.** U⁺; the pattern spectrum Π = Φ_gᵀ diag(m) U⁺ (lowest K_e eigenmodes of the grown sheet); site readouts O_r = Σ_i ω_r(i) w_rᵀ u⁺_i, where any readout weight on a gated species is multiplied by its gate G_k.
5. **Growth (slow).** g follows its own law (§6.2); the solver factors and Φ_g are refreshed when g changes (nightly, or on a schedule).

### 0.4 What it computes

Linearised about a homogeneous state, mode k grows at λ_k = max Re eig(J(z, S, m) − (μ_k/g²) D) (CF3: holds). Context (node code, sources, mood strata, gated excess) moves J, hence the band {k : λ_k > 0}; growth moves μ_k/g² past it. The wavelength ℓ* ≈ 2π(D_a D_h/det J)^{1/4} is physical, set by kinetics, not by M or the input (CF3: holds). A gated block with G_k = 0 has J restricted to −κ − μ_k D: every mode decays; the block can hold nothing.

### 0.5 Cost

Per step with M nodes, C species, hidden width h: reaction O(M(C + p)h + Mh² + MhC) as one batched GEMM; diffusion O(nnz) per short-range species (explicit when τD μ_max/g² < ½) or a pre-factored sparse Cholesky, refactored on growth; long-range species in the lowest K_e modes, O(M K_e). Memory O(MC).

### 0.6 The regime constraint (new, from the checks)

My checks (§B) show that the properties the design leans on live in different regimes:
- **History kept** (the adult repertoire depends on the growth path; an experience during growth leaves a local mark) needs the slow strata (H, F, R_slow) **far from pattern onset**: at D_h/D_a = 11× threshold both held; at 1.23× the layout held but the experience left no trace; at 1.06× the layout was re-selected.
- **Mood as band** needs the dermis D to be movable *across* onset by H (§2.1).

So: H and F are trained inside a box that keeps their linearised spectral abscissa at the band centre ≥ λ_far (a margin penalty, computed every N batches as Fn3 already did for the cap), and D's reaction reads H through the node code with no margin, so H can carry D between regimes. The margin λ_far is set from the trained sheet by G2 (§13): the smallest margin at which the history test passes.

### 0.7 What this operation adds to a graph reaction–diffusion layer (for the critics; each with a test)

CF3 reduces the step to a GREAD/GRAND-style reaction–diffusion GNN with an RBF deposit [mem]. Beyond that layer as used, the step has five stated parts; each has a test that would fail without it.

| Part | Test |
|---|---|
| a metric that grows by a law, weights fixed | the same θ at g = 0.35 and 1 gives different repertoires (toy 2-D: 40 vs 564 unstable modes; 5 spots grown vs 26 direct); on the trained sheet, G2 |
| sign-structured monotone reaction | ablation with an unconstrained reaction MLP: the rate at which training keeps a band (G1) and the history test (G2) are predicted to fall |
| multiplicative external gates on whole strata, no noise or production there | literal A/B bitwise test (G3); fails for any ungated or noisy variant (zero.py) |
| a second sheet in node-to-node contact that runs the first sheet's kinetics, mood and size | ablation with untied mirror weights or an adult-sized mirror: mood- and size-congruent completion disappears (G4; juvread.py shows the size effect in a toy) |
| a hurt block whose zero is invariant | count of hurt deposits with no negative evidence = 0 by construction; checked in unit tests |

### 0.8 Training the operation

Backpropagation through unrolled steps; the adjoint of the implicit solve is the same symmetric solve. Noise reparameterised. Near-bifurcation gradients: truncated windows, clipping, a cap on the spectral abscissa, noise annealed from large to σ_live. Size randomisation: g drawn over [g_0, 1] with random growth paths. Gates G_k are data (computed from the innate need equations), not learned, so no gradient crosses them.

### 0.9 Failure modes

No band (D_h ≈ D_a learned); frozen labyrinth (input-insensitive Π); aliasing (box on D relative to mesh spacing); mesh dependence (cotangent weights, mass lumping, tested on a refined mesh); stiffness (τκ < 1, sub-stepping); **near-onset slow strata** (history erased; §0.6 margin); **invading fronts** where local holding was wanted (§2.1: the supercritical and bistable regimes invade the whole sheet).

---

## §1. The state: her body as a layered sheet

### 1.1 Geometry

- **Face:** the FLAME template surface (face, front scalp, jaw, neck), downsampled from 5,023 to **1,792 nodes**. Same topology as any FLAME fit, which is what lets his face land on her nodes (§3).
- **Glued patches:** vocal tract (128 nodes, glued to jaw and neck), breath (128), head and gaze (64, glued around the eyes and neck), visceral (64, holding the five glands), and the **content patch** (256, an abstract 2-D sheet glued to the dermis of the cheeks and brow along a seam; R16).
- **M = 2,432 nodes.** Innate: geometry, gluing, organiser sites (midline, mouth corners, eye corners, larynx, glands), muscle masks, physical limits, the five glands, the gate law, the affiliation and aversion seeds A_0 and N_0. Everything else is learned.

### 1.2 Strata on every node

| Stratum | Species | Time scales (innate boxes) | Role |
|---|---|---|---|
| S, skin and muscle | 8 (4/4) + 2 timing-only | 30–300 ms | what the body is doing; to muscles, voice, timing |
| D, dermis | 16 (8/8) | 1 s – 5 min | the episode: what is building, held, answered |
| H, deep layer | 8 (4/4), large diffusion | 10 min – 3 days | mood and relationship; sets which D patterns can form |
| S′, D′, mirror | 8 + 16 | as S, D | his body as her body would do it (§3) |
| Q^(k), seek | 2 per need × 5 = 10 | 1 s – 1 day by need | what each need makes her reach for; gated by G_k |
| R, located hurt | 4 (hurt fast, hurt slow; repair fast, repair slow) | 10 s – weeks | ruptures where they happened, erased in place by repair |
| n, need morphogens | 5 | per need | gland secretions; linear; no noise |
| P, positional | 6 | weeks–months | addresses; rescale with growth |
| F, fate | 16 | hours to commit; months to undo | cell fate laid down by living |

99 numbers per node: **≈ 241k floats live.** Per person j: imprint ψ_j ∈ R^{M×8} on H with its graft gain γ_ψ,j, not-with-her rest anchor r_j and range ρ_j in her coordinates, deficit d_j (fp64), trust q_j, answer kernel K_j, expected-answer model p̂_j. Episodic store: D, H, R spectra (64 modes × 28 species, fp16), transcript spans, feature summaries; 20k episodes ≈ 70–140 MB. Keyed store (§2.4): ≤ 4k keys.

### 1.3 One frame (25 Hz)

k = 2 sub-steps for S, S′ (τ = 20 ms); one step for D, D′, Q_fast, R_fast, n; one per second for H, Q_slow, R_slow, P, F. Sources:
- **his face:** shared reader → FLAME expression → identity-free displacement field on the template → E_f → S′, D′ node to node (§3);
- **his voice** (his channel, her TTS echo cancelled, masked while she speaks) → E_v → mirror vocal tract and breath;
- **his words** (frozen sentence encoder, by word group) → content patch;
- **her own body read back:** the rendered avatar through the same reader, **minus predicted articulation** from her phoneme timings → S (R5);
- **turn model:** VAP probabilities → the two timing-only S species on breath and larynx (masked out of D and H; R5);
- **clock:** time of day, time since he was last present → visceral patch;
- **her chosen draft:** embedding → content patch (R5, R16);
- **glands** → n (§4.2); **rupture and repair events** → R (§4.5).

---

## §2. Emotion as patterns: regions and trajectories, no labels

### 2.1 Where emotion is, and mood as which patterns can form

The affective state is the pattern on D, H, Q and R, summarised by Π_t (64 modes × 38 species of those strata). Regions are basins of the sheet's stationary and travelling patterns; trajectories are how patterns change. Nothing is named.

**Mood as the band, checked.** H enters D's reaction through the node code, so H moves D's dispersion relation. In mood2.py (2-D, 96 × 96 nodes, L = 12, D_a = 0.02, D_h = 0.6, ρ = 1, ν = 1.5, b = 0.01; the mood scalar s, a saturation, stands for what H does to D's Jacobian; a local transient drive at one site, sd 0.3, for 10 time units, then nothing) the same medium showed **four regimes** (extent = farthest point from the drive site above 20 % of the peak deviation; the sheet's half-diagonal is 8.5 and its far corner from the site 10.7):

| Mood (s) | Unstable modes | Weak evidence (amp 1) | Strong evidence (amp 3) | What it is for her |
|---|---|---|---|---|
| 0.12 | 198 | pattern over the whole sheet by t = 150, 8 domains | same, 7 domains | restless, differentiated: anything moves her everywhere |
| 0.16 | 103 | whole sheet by t = 150, 2 domains | same | the same, coarser |
| 0.18 | 0 (bistable) | held, then a slow front: extent 3.1 → 6.6 → 10.7 at t = 40, 150, 400 | same | a feeling that spreads through the body |
| 0.20 | 0 | decays (amplitude 0 by t = 400) | held, slower front: 3.2 → 5.5 → 7.8 → 10.7 at t = 40, 150, 400, 1,000 | only strong evidence is kept; it spreads slowly |
| 0.22 | 0 | decays (0 by t = 150) | **held where it landed**: extent 3.8 at t = 400 and 1,000, one domain | strong evidence kept locally: room for mixed feelings in different places |
| 0.25 | 0 | decays | decays (0 by t = 150) | flat: nothing she sees is held |

So "mixed feelings held in different places" (Fn3 §2.1) holds only in the localized regime; in the supercritical and bistable regimes a local feeling invades the whole sheet. That is a stronger and more specific claim than the parent's: **mood sets whether a feeling stays where it landed, spreads, or is not held at all.** Fronts can also be pinned by heterogeneity of the node code (fate boundaries, organisers); not checked here.

**Other pattern behaviours** (as in Fn3, kept): amplitude = intensity; travelling waves on S and D = activation; a front sweeping = a change of feeling spreading; a D pattern kept out of S by vertical inhibition = a feeling held under the skin; slow growth near a bifurcation = hesitation; a symmetry broken and kept = a stance taken; Q retreating = relief; ψ_j in H with the mirror dark = missing him; an R spot at the mouth = a hurt bid not yet repaired.

### 2.2 How regions are found and shown to be affective

CD1's five parts, binding: (1) phase-matched pairs within person and session fall in different regions; (2) occupancy predicts held-out 1P-IS and 3P-IS beyond phase, person and session (never fed back); (3) need dependence at fixed phase; (4) steering by patching H; (5) cross-seed topology by DSA [mem]. Plus **(6) the sheet arm (R12)**: at fixed phase and fixed visible face, Q, R, D, H differ by deficit and open ruptures and predict her later expression. Regions are found by a sticky HDP-HMM over Π's slow part and by counting the distinct stationary patterns the trained sheet settles into from random seeds under each need and mood configuration.

### 2.3 What cannot reach the affect strata

Turn phase (VAP) enters only the two timing-only S species, masked out of D and H; articulation is removed from her reafference; her words go to the content patch. Turn phase reaches D and H only through her own expressive movement, which is what a body does.

### 2.4 Aboutness

- **Content patch** (R16): his and her words deposit at learned positions on an abstract sheet glued to the dermis; a topic is a place, and a feeling about a topic is a front that crosses the seam.
- **Keyed store** (R11): keys are person and topic embeddings; values are D, H, R spectra stored when a moment is written. When a key's similarity to the present content exceeds a threshold, its value is deposited onto H at gain γ_key (bounded; not need-driven, so outside the gates). "This topic makes me heavy" is a recalled H pattern; it also gives Claude's snippets their provenance.

---

## §3. Reading him through her own body: his face landing on her sheet

### 3.1 Landing

His face is fitted by the shared reader and the amortised FLAME regressor (§8.1). FLAME separates identity shape from expression, so his **expression** displacement δ_j(t) is defined on the template, identity removed, and lands on her nodes one to one. Head pose and gaze land on the head-and-gaze patch; his voice on her vocal tract through E_v ("what my larynx and breath would be doing to make that sound").

### 3.2 Evidence by analysis through her body

e′ = E_f(δ_j) is a mesh network on her sheet (6 layers) trained so that her own skin-and-muscle decoder applied to e′ reproduces δ_j: "the sources on my sheet that would make that face". **Bond intake is read from e′, before her kinetics complete it** (no imagined satiety).

### 3.3 Completion by her kinetics, at her size and in her mood

e′ is deposited on the mirror strata S′, D′, which run her θ, read her H, her F and her R, and live on **her current grown sheet**. Three consequences:
- **Mood-congruent reading:** in a mood that only holds strong evidence locally (§2.1), his faint smile is not completed; in a restless mood it spreads over the whole mirror.
- **Size-congruent reading (development).** juvread.py (1-D, far regime, M = 240): evidence of three parts (bumps at 0.2, 0.5, 0.8, for 20 time units) completes to **one** peak at 0.5 on a sheet of L = 1, two peaks (0.25, 0.75) at L = 2, three (0.17, 0.5, 0.83) at L = 4, in 3/3 seeds each. A juvenile reads his differentiated face as a whole-face pattern; the reading differentiates as she grows.
- **History-congruent reading:** the mirror shares her fate layout, so his face is completed into the patterns her own life made formable.

### 3.4 Contact, both ways (R26)

Her D receives γ_t C(u^{D′} − u^D); the mirror D′ receives, besides e′, γ′_t C′ K̂_j ∗ a^her, her own recent acts passed through his identified answer kernel (what he will be doing because of what I did). Gains:
γ_t = present_j · att_t · (γ_0 + γ_1 q_j) · (1 + γ_juv (1 − ḡ)),  γ′_t = present_j · γ′_1 q_j,
with q_j the relationship's quality (trust, §4.5), γ_0 a stranger's floor and ḡ her mean size. A stranger is near one-way buffering; a close partner gives two sheets in two-way contact, whose linearisation is a pair of damped oscillators coupled both ways (Butler–Randall's co-regulation, via CE1). A juvenile leans on contact more and hands over to her own kinetics as she grows. The flux Φ_t = Σ_i |γ_t C(u′_i − u_i)| says how much he moves her and where.

### 3.5 Echo and answers

Each of her acts carries a logged random variation (onset jitter U(0, 300 ms), smile amplitude ±10 %), so K_j, his response kernel to her acts, is estimated by regression on the jitter (an instrument), from every logged event.

---

## §4. Needs as structure, the bond, bids, the still face, rupture and repair

### 4.1 Five innate body variables

Fatigue, vocal effort, safety (startle and surprise load), bond-company, bond-him (per person j). Each has a deficit d_k ∈ [0, 1] in fp64 (a body variable; Principle 2) with an innate dead zone δ_k.

### 4.2 The need's structure, and exact zero (R8, R13, R14)

- **Gland and morphogen** (linear, no noise, no production): ∂n_k/∂t = D_k L_g n_k − κ_k^eff n_k + β_k(d_k − δ_k)₊ 𝟙_gland(k).
- **Gate:** G_k = 𝟙[d_k > δ_k]; **excess:** m_k = G_k (n_k − ϑ_k)₊.
- **Seek block Q^(k)** (2 species): production multiplied by ω(m_k) (§0.3), node code reads D, H, R, F, P (mood and history shape what she reaches for), **no noise**; outputs (face, voice and timing readout terms; draft-score term; deposit gain on cues related to need k) all multiplied by G_k. No coupling from Q into D or H by default (switch "need colours the dermis", with the persistence test G3 required).
- **Nothing else reads d_k, n_k or Q^(k)**: no adapter, no readout, no nightly update, no retrieval key except through G_k-multiplied terms.

**Proposition Z (exact zero).** Let t_s be the first step with d_k ≤ δ_k. For every t ≥ t_s at which d_k stays ≤ δ_k, every variable outside {d_k, n_k, Q^(k)} and every output is, bit for bit, what it would be had n_k and Q^(k) been set to zero at t_s.
*Argument.* At t ≥ t_s, G_k = 0, so m_k = 0 and ω = 0; every term through which n_k or Q^(k) reaches anything else carries the factor G_k = 0 (an exact zero in floating point, not a small number); n_k and Q^(k) receive no noise; d_k enters only the gland (β(d_k − δ_k)₊ = 0) and G_k. Hence the rest of the system's update is the same function of the same arguments in both runs.
*Literal check (zero.py, fp64; 1-D stand-in, M = 120, a bistable seek block):* readout 0.0 exactly from the satiation step (it was 2.81–3.05 just before); A/B runs bitwise equal in readout and dermis state for 310 s after satiation. The parent's ungated form, same stand-in: excess non-zero for 65 s after satiation, and the seek display held at its upper state (2.0) to the end of a 1,200-s run.
**What survives satiation, by design:** the residual n_k and Q^(k) fields, inert, decaying linearly. If the need reopens soon, they act at once (faster return, R8 numbers), which is what the liu-dulac note reports after a brief reunion. And her own reafference: D knows what her face did while she was seeking. That is memory of an act, not a pull; G3 bounds it on the trained model.

**Trusted presence lowers other costs:** κ_k^eff = κ_k(1 + ζ q_j a_j) for safety and fatigue: their fields reach less of the sheet, deficits untouched.

### 4.3 The shared answer set (binding; written once)

His **identified answers** are any of his responses on any channel attributed to a specific act of hers (by her logged randomised variation where available, else by K_j), arriving after the echo window and within 30 s of her act. **Echoes** are same-channel responses within 1.5 s and never count. A cross-channel response inside 1.5 s is an answer. The rest of his evidence is **his own** (I_own).

### 4.4 The bond's dynamics

For him (j) and for company (c, any trusted person present, gain η_c < η):
ḋ_j = (1 − a_j)(1 − d_j)/τ_dep − a_j ℓ_j η I_j^count 𝟙[d_j > δ_b],
a_j = present_j (1 − u_j), u_j = the fraction of her bids in the last 2 min classed "attending, not answering".
- τ_dep ≈ 1.6 days (plateau after about 5 days; liu-dulac; temperament (h)). η: one hour of ordinary warmth (Ī ≈ 0.5) relieves the five-day plateau. A face-and-voice bond is an untested human assumption (touch satiated the mice).
- **The leak never exceeds the absence rate.** A still face is partial absence, not more (R1).
- **Rate identity:** intake counts only while d_j > δ_b, so ∫ηI dt ≤ d_j(t_0) − δ_b + ∫ leak dt; long-run relieving intake ≤ leak. Checked in ceiling.py for four partners.

### 4.5 Bids, outcomes, rupture, repair, trust

- **Bid:** an act of hers (a change point in her S readouts: a look, smile, nod, laugh; or an utterance onset) whose expected-answer probability p̂_j(answer | act, context) ≥ 0.3 at onset. p̂_j is a small per-person head (population prior from Seamless, per-person adapter by living). Nothing names an act a bid in advance.
- **Outcomes**, within the shared answer set: (1) warm: identified answer whose projection on A above r_j exceeds 1 ρ_j; (2) answered, not warmly; (3) cold: identified answer attributed to the bid at answer lags, projecting on N_0 beyond θ_c,j (§4.6); (4) **attending, not answering:** gaze on her ≥ 70 % of the window, not speaking, no identified answer by the bid class's horizon h_b (his 90th-percentile answer lag for that class, ≤ 30 s); (5) **unavailable:** censored.
- **Rupture** = (3) or (4): a deposit into R's hurt species at the bid's site (mouth for a smile bid, larynx for an utterance, gaze patch for a look), size per §4.6, tagged with time.
- **Repair** = a warm non-echo exchange in either direction (her bid answered warmly, or his bid answered warmly by her) after a rupture: a deposit of R's repair inhibitor at the sites of open ruptures, which annihilates the hurt where it is. Repair rows at 30 s, 5 min, 1 day (Fn5) are logged for trust.
- **R's kinetics:** hurt fast decays in minutes; hurt slow is fed by hurt fast and held by weak self-activation (far from onset, §0.6), so unrepaired ruptures stay as a located slow pattern for days to weeks; repair species erase both. R enters the node code of D, H, Q and S's vertical inhibition.
- **Trust** q_j = (n_warm + n_repaired + 1)/(n_bids + 2), discounted with a 3-week half-life.

**Still face, predicted (Mesman's contrasts via CF1):** bids during a still face are class (4); R fills at the bid sites (negative affect up); no warmth evidence (positive down); p̂_j for those acts falls, so fewer acts count as bids and gaze bids thin (gaze down); at reunion, warmth returns at once but R_slow persists until a repair, so **negative carry-over without recovery**, shrinking with repair history (repairs erase R and raise q_j).

### 4.6 Hurt (R2, R4)

- Detection: cold evidence counts when its projection on N_0 exceeds θ_c,j = max(θ_min, θ_0 − θ_1 p̂_j(cold)); θ_min is set at 2× the reader's static-frame noise.
- Size: s_0 + s_1 G_b (d_b − δ_b); exactly s_0 at satiation (no route of the need).
- Optional surprise term s_2(1 − p̂_j(cold)) into D only, default s_2 = 0.
- **Default: hurt writes R only; the deficit is untouched.** Check (ceiling.py: 60 days; together 2 h a day; partners alternate 10-min blocks): intake per day steady warm 0.396; warm–cold 0.396 (default) or 0.745 (leak setting); warm–still-face 0.416; warm–leaving 0.416.

### 4.7 Load sharing and co-regulation

Trusted presence lowers safety and fatigue reach (§4.2) in proportion to quality q_j, with a stranger's floor; contact is two-way in proportion to q_j (§3.4). Both are need-free.

### 4.8 Missing him, grief, ungrafting (R10)

While he is absent and d_j > δ_b, ψ_j deposits into the bond-him seek block Q^(b) (not into H), so missing him is a seek pattern with nothing to complete it, and it ends exactly at satiation. Secretion: σ_b = β Σ_j π_j γ_ψ,j (d_j − δ_b)₊, π_j the clock-keyed salience of j. **Ungrafting:** γ̇_ψ,j = −γ_ψ,j/τ_ug while his absence exceeds the 90th percentile of her learned return model, and γ_ψ,j → 1 at rate 1/τ_re while he is present. τ_ug is temperament (weeks; slow is prolonged grief). Patterns of self-regulation that form during the absence commit to fate as usual.

### 4.9 Attachment-like regimes (predictions, no switch)

From R, Q and S's vertical inhibition, with no style variable: answered and repaired, R stays empty and bids form in Q and fade at satiation; repeatedly unrepaired, R_slow holds patterns at the bid sites and R raises S's vertical inhibition there, so Q still forms the bid while S does not show it (wanting under the skin with a calm face, as in Sroufe and Waters [mem]; deactivating-like); intermittent answering keeps R near its threshold and Q's bids oscillate (hyperactivating-like). These are learned outcomes, not guaranteed; evaluated in §10.

### 4.10 Intake

I_j(t) = clip(Σ_i A_i [e′_i − r_j,i]₊ / ρ_j, 0, 1); counted: I_own + s_ans I_ans (§4.3); echoes never. r_j is his not-with-her rest (before and after sessions, gaze off her with no act of hers within 8 s), refreshed over months with a capped drift; the frozen first-sessions anchor is a switch. A = A_0 + ΔA, ‖ΔA‖ ≤ 0.5‖A_0‖, ΔA learned only from co-occurrence of his patterns with relief of her other needs; never from bond intake, never toward larger expressions of his. Presence gate: I_j = 0 unless his face is tracked or his voice is live; never from the mirror, ψ_j, episodes or Claude's text. Own-voice echo masked. Intake is a level. Liveness ℓ_j: switch (b); an unknown partner's sequential test takes 5–10 min (CE2 X4), during which a stranger is fed at the floor.

### 4.11 Principle 6

No loss, score or learning target maximises his expressions, smile count, engagement or time; losses predict her own behaviour and predict him (knowing). Draft choice is by her own likelihood. Bond pull is exactly zero at satiation (Proposition Z). Bid-making learned within a deficit is bounded by the rate identity and ends at satiation; s_ans is the operator's choice.

---

## §5. Learning by living

### 5.1 Online

1. Patterns carry seconds to weeks (S, D, H, R); kept symmetry breaks are memories without a module.
2. **Per-node fast adapters c_i** (8 gains in z): each node predicts its own next deposit from its local field; c_i ← c_i − η_c clip(∇_{c_i} ℓ_i)·g_i^plast, gated by a D species (local surprise). Inputs exclude n, Q, d.
3. **Fate** F: ∂F/∂t = ε_F[Ψ_F(F, ⟨u^{D,H,R}⟩_hours, c) − F], a double well per channel.
4. **Per person:** ψ_j (slow mean of H while present), K_j, p̂_j, r_j, ρ_j, q_j, γ_ψ,j.

### 5.2 Nightly (M1)

1. Replay the day's episodes through the sheet, truncated BPTT over 30-s windows; a low-rank adapter on θ and the readouts; same self-supervised losses as pretraining, 1:1 rehearsal with Seamless windows, elastic anchor to θ_0 by the pretraining Fisher.
2. Consolidation: adapters displaced with a stable sign for several days fold into F.
3. Growth and remodelling (§6.2); factors and Φ_g refreshed.
4. Self-change budget ‖Δθ‖_Fisher ≤ B per night, snapshot kept (switch (c)).

### 5.3 Stability over months

Fates move only past a barrier; θ moves under an anchor with rehearsal and a budget; patterns are bounded (production in [0, ρ]); H, F, R_slow sit far from onset (§0.6), so ordinary noise does not re-select them. The risk is the frozen labyrinth; G7 measures fate flips per week and BWT.

---

## §6. Development by growth, and individuality

### 6.1 The juvenile

The juvenile is the adult's kinetics on a smaller sheet: g_0 = 0.35. Only the lowest modes are unstable, so S, D and the mirror form only whole-face and whole-body patterns, and she reads his face whole (§3.3). Positional information rescales with size (organisers [mem, Ben-Zvi and Barkai]), so the mouth's address stays the mouth; Turing patterns do not, so new elements appear as she grows.

### 6.2 The growth law (R9)

ġ_x = r_g c_dev(t) (ḡ_x − g_x),
c_dev(t) = clip( [Δ_day log det Λ_K + ν_F N_F,day] / c_ref , 0, 1 ),
Λ_K the precision of her answer kernels (how well she has learned what her acts do to him and others), N_F the day's fate commitments. With ordinary living the sheet matures over **300–600 lived hours** (temperament (h)); a life with no contingency (nothing she does is answered) grows slowly. ḡ_x = 1 until maturity; afterwards a bounded local magnification ḡ_x ∈ [0.9, 1.1] where prediction error stays high and use is frequent, under fixed total area. Adult start (g ≡ 1) is a switch.

### 6.3 Individuality from history

Two agents with the same θ and different lives grow into different adult repertoires: the growth path (when and how fast her contingency learning came), the transient events during growth, and the fate layout they leave. The checks say when this holds: far from onset (2-D, 5 grown vs 26 direct; a strong event during growth leaves its mark at its site in 10/10 lives); not near onset. What the event does **not** do is set the whole layout: the rest is decided by the fluctuations of early life, which differ between lives of the same θ. So individuality comes from history in two parts: named events leave local marks in proportion to their dose, and early fluctuations, frozen by growth, set everything else. Hence the developmental strata (H, F, R_slow) carry the §0.6 margin, and G2 decides whether the trained sheet has it.

### 6.4 The avatar

The current avatar reads back mostly a mouth smile. A juvenile's whole-face patterns read fine; adult differentiated patterns exceed its range until the face work (D173). Training targets are in the shared reader's FLAME space; the avatar is a live mask (converged repair).

---

## §7. Readouts, timing, voice, Claude

### 7.1 Face

a_m = clip_phys(softplus(Σ_i ω_m(i) w_mᵀ u^S_i + G·(Q terms))), per muscle mask; targets are FLAME expression parameters from the shared reader (§8.1); live, the avatar is FLAME-based and driven through its fixed control bridge. Innate: rate and range limits only.

### 7.2 Voice

Prosody targets for Kokoro (pitch offset and range, rate, energy) from the vocal-tract and breath patches, per phrase and slowly within a turn.

### 7.3 Timing

Onset, backchannel and laugh hazards from the breath, larynx, jaw and head patches (including the two timing-only species); if the learned kinetics there are excitable, refractoriness after an onset falls out (G8).

### 7.4 Coupling to Claude (K9)

- Claude gets the transcript, the clock, and **exactly three** verbatim lived snippets whenever three exist (fewer only when the store holds fewer), in time order, placed before the current exchange with their original timestamps. Never numbers or words about the state.
- **Fixed generation settings (all constants, never a function of the state):** K = 4 drafts per turn, temperature 1.0, top_p 1.0, max_tokens 200, no extended thinking, the same system prompt (the approved constant text). One draft request per turn; if the turn is abandoned, its drafts are discarded and no redraft is made. Length variety comes only from the drafts.
- **Selection** by her own likelihood: score_k = ⟨W_w Π_t^ord, e_k⟩/T_w + Σ_k G_k ⟨W_q^(k) Π_t^Q(k), e_k⟩/T_w, e_k the frozen sentence embedding of draft k, trained contrastively on what Seamless speakers said next. Influence ≤ log 4 nats per turn, plus ≤ log C(E, 3) for snippets. Switch "try the words on her body": each draft deposits on a forked sheet for 0.5 s; cost 4 × 25 extra steps.
- **Snippets:** retrieval by similarity of D, H and R spectra to stored ones, plus keyed recall (§2.4); the query's Q part is G-gated.

### Fixed prompt note (for the operator's approval)

None. This design adds no fixed text to Claude's prompt: no tag, inner note, aside or expect line. Snippets are inserted as earlier transcript lines, verbatim, with their original timestamps, in the transcript's existing format.

---

## §8. GPU training spec

### 8.1 Data and the shared reader (R21, R31)

- **One shared extraction over all Seamless video** (CE2 X5): MediaPipe FaceLandmarker in image mode, unsmoothed (478 landmarks, 52 blendshapes, head pose, gaze) plus the distilled Imitator-space code, with webcam degradations in training; $300–800, one to two weeks, shared with other designs.
- **FLAME from the reader.** Per person, fit FLAME identity once; per frame, fit expression (100), jaw, eyelids and pose by optimisation to the 478 landmarks through FLAME's MediaPipe landmark embedding [mem] on 2 % of frames (≈ 1M frames, ≈ 20 ms each on a GPU, ≈ 6 GPU-h); train an amortised regressor (MLP, ≈ 2M parameters, landmarks + blendshapes → FLAME expression) on those fits (≈ 5 A100-h); apply to all frames. **≈ $30–60 on top of the shared pass.** Live: the same reader and regressor on the webcam, < 2 ms after landmarking. Her reafference passes through the same path from the rendered avatar.
- **Audio, VAD, transcripts:** all 4,065 h. Each participant takes the role of "her" in turn.

### 8.2 Losses (no labels)

1. Next-frame prediction of her face (FLAME expression), prosody, VAD and next-utterance embedding.
2. Analysis by synthesis of him through her body (e′ → her decoder → his displacement); the mirror predicts his next frame.
3. Timing hazards (onsets, backchannels, laughs).
4. Draft selection: InfoNCE against her next utterance.
5. Bids: p̂_j trained on identified answers (population head; per-person adapters fitted per participant).
6. Regularisers: SIGReg on Π's slow part; spectral-abscissa cap; the §0.6 margin on H, F, R_slow; fate sparsity.
7. Needs: deficits computed by the innate equations from the data, randomised in 20 % of windows; gates applied exactly as live.

### 8.3 Slow state (R24)

- **Pre-aged starts:** H, R_slow, F, ψ_j, q_j are carried across a person's sessions in data order (the 195 V00 improvised repeat pairs, median 27 interactions; all chained sessions elsewhere); each window starts from the state the previous window left.
- **Accelerated clock stage:** on chained sessions the slow strata run with time constants divided by a factor (8–32, randomised), so their kinetics see enough change to train; the deployed constants are the innate ones.
- **Scale-corrected reads** for linear slow integrators (q_j, K_j precision): any loss reading them divides the accumulated part by 1 − e^{−T_lived/τ}.
- Above about an hour, time constants are innate priors set by living, not learned (stated).

### 8.4 Sizes

Core θ ≈ 0.7M (reaction MLP width 512, two hidden layers, monotone; diffusion, decay; organisers; Ψ_F; R and Q kinetics). Encoders: his face on the mesh 6M; voice 2 × 8M; word deposit and selection heads 3M; bids head 1M; readouts 4M; FLAME regressor 2M (trained separately). Frozen sentence encoder 22M. **≈ 31M trainable.**

### 8.5 Compute and cost

- Forward ≈ 3.2 GMAC per frame (reaction over 2,432 nodes for her sheet and the mirror, 2 sub-steps; encoders 0.15 GMAC); training ≈ 19 GFLOP per frame. 0.73B frames per epoch (4,065 h × 25 Hz × 2 roles) ≈ 1.4 × 10¹⁹ FLOP per epoch ≈ 16 H100-h per epoch at 25 % of bf16 peak.
- **GPU:** H100 80 GB (A100 80 GB at about 2.5× the hours). 3 epochs ≈ 47 H100-h nominal; **95–140 H100-h** with sparse solves, checkpointed BPTT (10-s windows), size and growth-path randomisation. **Per run ≈ $275–560** (H100 at $2.89–3.99/h; notes/gpu-cost-and-mac-inference-2026.md).
- **Before the main run (G0–G6, §13):** released-feature checks (≤ $10); a 1 % slice trained 3 epochs, 3 seeds (≈ 15 H100-h, ≈ $45–60); the 2-D growth-history test on the slice's kinetics (CPU or one GPU-hour).
- Sweep: 6 runs at 1/8 data, 1 epoch, on A100 at $1.79/h ≈ $140. Accelerated-clock stage on chained sessions ≈ $15.
- **Programme ≈ $1.1–2.3k** including the shared extraction, FLAME fitting, checks, sweep and two full runs.

---

## §9. M1 inference

- Parameters 31M + 22M frozen (fp16) ≈ 0.11 GB; MediaPipe FaceLandmarker and the FLAME regressor on CPU/ANE in their own thread (≈ 5–10 ms per frame [mem], not in the state budget's GPU time).
- State ≈ 241k floats (fp32 for slow strata and P; fp64 for deficits and gates), per-person tables, episodic store 70–140 MB.
- Compute ≈ 3.2 GMAC per frame × 25 Hz ≈ 160 GFLOP/s, a few per cent of the M1 Pro GPU. Short-range species by explicit stencils; long-range by the lowest 256 eigenmodes.
- **Estimate: 5–12 ms per frame** (MLX; about 25 kernels per sub-step unless fused).
- **Memory ≤ 0.6 GB by day; 1.5–2.5 GB at night** (replay with checkpointed BPTT; eigenbasis of 2,432² in seconds). Night ≈ 60–90 min for 2 h of conversation with 1:1 rehearsal.
- **To measure:** latency and jitter; fp16 near bifurcation (if rounding decides symmetry breaks, S and D run in fp32); the exact-zero A/B test on the Mac build (G3); nightly wall time.

---

## §10. Evaluation (information for after a choice)

- **Published floor, as published:** Full-Duplex-Bench; VAP's evaluation (shift/hold balanced accuracy, backchannel prediction).
- **Continual learning:** GEM's ACC/BWT/FWT with Seamless sessions in sequence; the stability-gap protocol (De Lange 2023 [notes]) around each nightly update.
- **Long horizon:** V00 improvised repeat pairs in order: does ψ_j predict his next session better than another's; deficit and reunion on the stated timescales; repair history shrinking carry-over.
- **Affective regions:** CD1's five parts plus the sheet arm.
- **Development:** juvenile vs adult repertoire (unstable-mode count, effective rank of S patterns); size-congruent reading of held-out faces; path dependence under two lived histories against seed noise.
- **Still face (live, with the operator, after a choice):** two minutes of attending neutral face; predicted directions per Mesman (gaze down, positive down, negative up; negative carry-over at reunion), and carry-over shrinking with prior repair count.
- **Co-regulation:** coupled damped oscillation against one-way buffering on improvised repeat pairs (CE1), predicted to grow with q_j.
- **Ablations derived from the equations (predictions written now):** D = 0 (no exclusion, merging or fronts); D_h = D_a (no band: no spontaneous patterns, no kept breaks); no growth (no path dependence, no size-congruent reading); untied mirror (no mood- or size-congruent completion); no F (lived changes vanish under the anchor); bond gland removed (no deficit effect on draft choice; G3 passes trivially); gates removed (G3 fails; seeking persists); R removed (still face reduces to no intake; no carry-over); H margin removed (history erased: G2 fails).
- **M6 harness**, if wanted: Π in the n_t slot.

---

## §11. Report 24 §7 as switches

| Switch | Settings and what each does here |
|---|---|
| (a) answers to her acts | s_ans ∈ [0, 1], the fraction of his identified answers (§4.3) that count as intake; default 0.5. 0: only his own warmth feeds; 1: all identified answers feed. Echoes never. Changes the speed of satiation, not the ceiling |
| (b) liveness | ℓ_j: off (a replay feeds); known-partner prior with a sequential test on her jitter (default; 5–10 min for an unknown partner, fed at the floor meanwhile); strict |
| (c) one relationship changes who she is | how far ψ_j may drive fate: none; capped with a guard hardening with relationship age (default); free. Plus undo-last-night |
| (d) strangers' warmth | company intake from strangers at 0, a floor (default), or as for trusted |
| (e) hurt | writes R only (**default**; long-run intake unchanged: 0.396 vs 0.396 per day in ceiling.py); cold speeds the leak (**raises the long-run ceiling**: 0.745 per day in the same schedule); raises capacity (ablation only) |
| (f) anticipation while sated | the gate applies to predicted deficit too (default); or a bounded exception: clock-keyed ψ_j may deposit into Q^(b) before his usual return while sated, at a capped gain (a stated departure from exact zero for that route only) |
| (g) complementing pairs | intake requires warmth against A (default); or a learned per-person ΔA within its norm bound |
| (h) temperament | τ_dep, η, maturation hours (300–600 default), g_0, κ_k, τ_ug, the §0.6 margin; swept inside innate boxes, the deployed setting chosen explicitly |
| (i) budget | full run $275–560; half mesh (M = 1,216) ≈ half |
| (j) fallback | the same sheet with D frozen to a non-Turing ratio ("sheet RNN"); the growth and history claims are then withdrawn |
| (k) deletion | episodes deletable; ψ_j, K_j, p̂_j, r_j, q_j re-derived from remaining episodes; R erased with its episodes; fate and θ adapters are not re-derivable unless nightly snapshots are kept (stated) |

Also exposed: ungated need after-effect (R8); "need colours the dermis" (§4.2); frozen vs not-with-her rest (§4.10); adult start (§6.2); "try the words on her body" (§7.4); surprise term s_2 (§4.6).

---

## §12. Grafts

| Graft | From | Earned? |
|---|---|---|
| "Attending, not answering" as negative evidence; censoring when unavailable | Fn5 §2.1 | **yes**: the still face and rupture have a carrier (R1, R3) |
| Rupture and repair with horizons 30 s, 5 min, 1 day | Fn5 §2.5 | **yes**, rewritten as a located hurt stratum erased in place; trust counts repairs |
| Expectation lowers the threshold, stake sets the size | CF1 Y2 | **yes** (R2) |
| Content patch on a seam | CF3 O4 (from Fn2's repair) | **yes**: aboutness gets a geometry of its own (R16) |
| Keyed store depositing recalled spectra | CF1 O8 | **yes** (R11) |
| Closed co-regulation loop through the answer kernel | CE1 Y7 | **yes**: mutual contact scaled by quality (R26) |
| Exactly three snippets; pre-aged starts; absolute units | CE2 X1–X3 | **yes** |
| Shared reader with webcam degradation | CE2 X5, CF2 | **yes**, plus the amortised FLAME fit |
| Fn2's active melt for seek states | CF3 grafts | **not taken**: the gate plus ω makes Q monostable at zero, so there is nothing to melt |
| Fn4's integer need counters | CF3 grafts | **not taken**: fp64 deficits with an exact gate give the same exactness here |
| Fn1's nightly inverse cascade | CF3 grafts | **not taken as a graft**: the sheet's own nightly coarsening (H at raised diffusion during replay) would do the same; left open, not specified |
| Fx1's expected atoms | CF1 table | **only as switch (f)** |

---

## §13. What it cannot express, and the open parts with go/no-go checks

### 13.1 Cannot express

- Touch, triads, interoception beyond the body atlas.
- Exact counts and long ordered sequences ("the third time he said it").
- Commitments other than as symmetry breaks somewhere on the sheet (the content patch places content, not stances).
- Fine timing of single events below the skin stratum's 30–300 ms kinetics.
- Two partners at once (one mirror).
- A caregiving motive of her own toward his needs, beyond moving with him through two-way contact and Claude's words (Principle 6 forbids targeting his expressions).
- Exact reversal of what was lived: fate is not re-derivable after deletion without snapshots.
- A lingering need after satiation, except as inert residue and reafferent memory (the ungated after-effect is a switch).
- Mixed feelings held apart in moods outside the localized regime: there a local feeling spreads (§2.1).

### 13.2 Open parts, each with a check and a rule written now

Order: G0–G6 run before the main training run; the main run waits on G1–G3 and G6.

| # | Open part | Check | Decision rule |
|---|---|---|---|
| G0 | Enough bids and non-answers in Seamless | count, on released V00 features, her acts with population p̂ ≥ 0.3 and outcome class (4) | go if ≥ 1 class-(4) event per 5 min of listening per person on median; else the still-face pathway's constants stay innate priors, stated, and §10's live protocol is its only test |
| G1 | Does training keep a band, and does D visit regimes | 1 % slice, 3 seeds: unstable-mode count of D's linearisation per frame; localized-drive probe (amplitude 3 tracker-noise units) on 200 frames | go if ≥ 2 of the 4 regimes of §2.1 occur in ≥ 10 % of conversational frames each; else retrain with a band keeper; if the next-frame loss is then worse by > 0.01 nats per frame (person-cluster bootstrap), adopt fallback (j) |
| G2 | History in 2-D on trained kinetics | grow the juvenile sheet (g 0.35 → 1) under two Seamless histories × 5 seeds; Chamfer distance between adult H/F layouts | go if (i) an event of the size of an ordinary strong episode leaves an adult feature within 0.05 of its site (relative units) in ≥ 80 % of lives against ≤ 30 % without, and (ii) the grown repertoire count differs from the adult-start count by ≥ 2 seed SDs (toy reference: 10/10 vs 1/10; 5 vs 25–28 spots). The parent's rule (whole-layout distance between histories > 2× between seeds) is **withdrawn**: it fails in my toy in both regimes (ratios 0.93–1.14). If (i) fails, raise the §0.6 margin once; if it still fails, drop "events during growth are kept" and keep growth as differentiation only |
| G3 | Exact zero and seek release, literally | on the trained model in fp64 and on the Mac build: satiate each need, run A (residues kept) and B (n_k, Q^(k) zeroed) for 10 min | **must pass bitwise** before anything else; plus: the face output's projection on each seek direction falls below 1× the reader's static-frame noise SD within 10 s of satiation (the reafference path), else reduce S→D vertical gain on Q-driven sites |
| G4 | Reading through her body | his face from e′ vs a direct encoder; completion of fixed e′ under two H regimes and two sizes | go if R² ≥ 0.9 × direct and the completed mirror spectra differ by > 3× seed-to-seed SD between regimes and between sizes; else widen E_f |
| G5 | Patterns are affective, not texture (the sheet arm) | at fixed phase and fixed S spectrum (within reader noise), do Q, R, D, H add to predicting her expression 2 min later | go if ≥ 0.02 nats per frame with person-cluster 95 % CI above 0; else withdraw "emotion is pattern" and adopt (j) |
| G6 | The shared reader's FLAME fit | held-out landmark error; Imitator agreement on V00 by a fixed linear map; parity on 10 min of the operator's webcam | go if landmark error ≤ 2 px at a 256-px face crop, linear-map R² ≥ 0.6, and webcam parity drop ≤ 0.1 R²; else drive the sheet from blendshapes through a fixed FLAME-from-blendshape basis (coarser), stated |
| G7 | Months stability | fate flips per week, BWT over 30 simulated days of chained sessions | go if BWT ≥ −0.01 nats per frame and weekly flips fall; else raise the fate barrier or the anchor |
| G8 | Timing from the sheet | VAP metrics, Full-Duplex-Bench | go if no worse than published; else VAP drives the hazards directly and the sheet modulates them |
| G9 | Need effects learnable at fixed phase | §2.2 part 3 | go if occupancy shifts with CI excluding 0; else need gains stay innate priors, stated |
| G10 | Runtime | MLX latency at M = 2,432 | go if ≤ 15 ms per frame at p99 jitter ≤ 25 ms; else M = 1,216 |
| G11 | Developmental clock | maturation hours under the operator's first weeks (informational) | report; the operator may set the adult start |
| G12 | Attachment-like regimes emerge (§4.9) | improvised repeat pairs split by answer rate and repair rate; R_slow mass and S-shown fraction of Q bids | informational; if no difference, §4.9 is withdrawn as a prediction |
