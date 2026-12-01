# Kx1: the Leaning Sheet. Her face as a growing, prestressed sheet, in which held and leaning stress tune which feelings can form (IS-v2 round K; cross-breed H4 × H2)

Designer Kx1, written 2026-12-01. **Core:** H4 (Face Morphogen, deeper; candidates/is-v2-round-H/H4-face-morphogen.md). **Donor:** H2 (the Held Frame, third form; candidates/is-v2-round-H/H2-prestress.md). Critiques read in full: CH1 (H2, H4), CH2 (H2), CH3 (H4); CH4 for the round-H shared findings it raised.

**Binding, read:** round-K 00-brief.md (with the round-H findings so far); round-I and round-H 00-brief.md; round-E 00-brief.md and pre-s7-fixes.md with its addendum (the shared answer set); problem-internal-state-v2.md (all operator decisions, the sixth governing tone); problem-internal-state.md; brief.md Principles; constraints.md as annotated; round-A 00-designer-brief.md (ten items, Addendum 2); candidates.md rounds E–H with their shared findings. I opened no other round-K design file.

**Marks.** **[ran]**: a numpy/scipy script I ran for this file in /tmp/claude-0/-home-user-affect/66fc132b-d639-5649-8220-f16715d5f728/scratchpad/kx1/ (numpy 2.5.3, scipy 1.18.1; never in the repository): disp.py, orient2.py, lean.py, lean2.py, lean3.py, zero.py, bond.py, repair.py, pin.py, pin2.py. They are toy media with hand-set kinetics (H4's saturated Gierer–Meinhardt pair, a planar braced membrane, a 1-D chain), not the trained sheet; they test what the operation can and cannot do, and §13 carries each test to the trained model with a rule. **[H4]**, **[H2]**, **[CH3]**, **[CH2]**: a figure from that file, not re-run here. **[mem]**: from memory.

---

## S. The cross

### S.0 In one paragraph

H4's sheet (her FLAME face mesh with glued patches, patterns selected by growth rate, needs in gated seek strata, hurt written where the bid was made) gets **a skin**: the face part of the sheet is also a prestressed membrane, with skin and dermal members that carry tension, tissue struts to the skull, and muscle members along innate masks. Its tension is split exactly as in H2: **own held stress** (silent in shape, held by her own members), **leaning stress** (exists only with his supports, which attach node to node to his face as it lands on her template), and carried stress. The new coupling is one law: **each chemical species' conductance across a skin edge is multiplied by exp(β_c · tension on that edge)**. Because a uniform field has no gradient, stress never deposits and never moves a uniform stratum (exact silence at rest); it changes only the growth rate of every pattern that varies across tense edges. So **composure and his supporting presence decide which patterns can form, where, and in which direction**: composure can close her face's band or leave only one orientation open; leaning stress tunes her band while he is there; and when he leaves, her tension falls (in the frame's linear range) exactly to the own-stress projection, so **her band without him can be computed while he is still present** (the hidden regulator made readable). A remembered support keeps an ordinary goodbye on the present side. Needs keep H4's exact gates and use H2's overlay for the display, with her own face felt through the commanded need-free posture, so in closed loop a life with a need episode and one without are bitwise identical in every carried variable after satiation [ran].

### S.1 What each parent brings

| From H4 (core) | From H2 (donor) |
|---|---|
| the sheet: FLAME face (1,792 nodes) + vocal tract, breath, gaze, visceral and content patches; strata S, D, H, mirror S′ D′, seek Q^(k), hurt R, need morphogens n, positional P, fate F | the stress split by augmented null spaces: own, leaning, carried, with exact energies (P10, P11) |
| patterns selected by growth rate λ_k; mood as the band (four regimes [H4], reproduced [CH3]) | composure as co-contraction of counter-drives, priced by P_hold, with four release routes |
| development by metric growth on a contingency clock; individuality from local marks plus frozen early noise | the need overlay solved at the need-free posture (P12, P13) |
| his face landing node to node, inverted by E_f, completed by her kinetics at her size and in her mood | two-population bond (fast satiety F, slow lack D; Liu–Dulac's drift-back) |
| gated seek strata (exact zero, Prop. Z), hurt block with invariant zero, bids with expected answers, the still face as negative evidence | the pair as a delayed loop: Δα_j per soft mode, both signs, loop gain cap 0.5 |
| the regime constraint (§0.6): slow strata far from onset | the solver: deflated PCG with tracked soft modes, implicit adjoints, 1-Hz projections |
| content patch, keyed store, exactly three snippets, no fixed prompt text | remembered support (CH1's repair), familiarity decay, ungrafting by self |

### S.2 What had to change

1. **H2's abstract 6-D frame becomes her real face in 3-D.** 1,856 mechanical nodes (the FLAME face and the head-and-gaze patch), about 12,000 members: skin (mesh edges, cables), dermal braces (second-ring edges, cables, so a self-stress space exists), tissue struts to fixed skull points (two-sided), muscle members along innate masks (cables, actuated). Held stress is now resting skin and muscle tension at named places, as anatomical skin tension is [mem: Langer's lines]. The face output is the skin's position projected onto FLAME's expression basis: an innate linear map, not a learned readout.
2. **The coupling had to be silent at rest.** Putting tension into the reaction's node code (the obvious graft) moves every stratum's resting state. Gating conductance moves nothing uniform (Prop. S), so H2's "held stress is silent" survives in the chemistry.
3. **H2's partner frame H^obs (a Gauss–Newton fit of her frame to his face) is dropped.** H4's evidence e′ = E_f(δ_j) already reads him through her body; supports attach to the mirror's landed positions plus H2's predicted answers (H⁺). This removes 35–90 matvecs per tick [H2's count].
4. **H4's hurt-by-vertical-inhibition gains a mechanical carrier.** The motor-site hurt species write a held-only rest-length offset at the bid site (projected onto own self-stress: no visible change), which stiffens the site and retunes its band. Vertical inhibition stays.
5. **One design rate: 10 Hz**, in training and live (CH2 O2). S is sub-stepped 4× inside each tick in both.
6. **H4's single-population deficit becomes H2's two populations** under H4's exact gate, with availability counting cold answers as well as still faces (CH3 O2) and a need-free contact intake that needs no smile (round-H findings).
7. **H4's reafference ("D knows what her face did while seeking") becomes proprioception of the need-free posture**, and the need's display is H2's overlay; nothing carried ever sees it (Prop. Z, [ran]).
8. **H4's positive diffusive contact becomes signed**, and the mechanical pair loop (H2's Δα) runs on the skin's soft modes.

### S.3 Objections the cross repairs by its own structure (not by a patch on one parent)

| Objection | Parent | How the cross answers it | Check |
|---|---|---|---|
| CH1 Z3: an ordinary goodbye releases all leaning | H2 | H4's learned return model and his landed rest posture give the remembered support: supports re-attach to his rest posture at stiffness × Surv_ret(τ) | lean.py: displacement 0.032 at σ = 0.9 vs 0.902 at σ = 0; band 0.1121 vs 0.1176 present [ran] |
| CH1 Z1 / O1: P12 leaks through her own fed-back face | H2 | H4's discipline (subtract what is not felt) taken one step further: her felt face is the commanded need-free posture | zero.py: bitwise equal (proprioception); 4.0·10⁻¹⁵ (read-back minus efference copy); 27 (raw read-back) [ran] |
| CH3 O3: mixed feelings held locally only in a narrow mood window (s ≈ 0.215–0.225) | H4 | a held-stress seam (low conductance across a line of tension) pins a spreading feeling where it landed | pin.py: s = 0.18 and 0.20 spread to 9.9 and 7.5 without a seam; held at 2.0 with one [ran] |
| CH1 O3: composure's cost is fatigue only | H2 | composure's held stress now retunes the face's band (which feelings can form) and the mirror's (how she completes him) | disp.py: 297 → 0 unstable modes under isotropic composure tension; one orientation left under directional [ran] |
| CH1 Z5 / O3: H4's contact is diffusive only | H4 | H2's pair loop gives settling and escalating as a phase relation on the skin's soft modes | [H2] pairloop figures; G-rule K10 |
| CH2 "learned structure inside the frame small (≈ 40k)" | H2 | the frame's tension steers a ≈ 31M learned medium; the frame itself stays a physical prior | §8 |
| CH1 O2: hurt located only at the motor site | H4 | two deposits (motor site held as stress; felt site on breath and visceral patches), plus the topic on the content patch | repair.py [ran] |

---

## A. Every objection, numbered, with the response

C = changed; K = kept, with the reason. "Where" points to this file.

### A.1 CH1 on H4, and CH1's shared findings as they bear on the cross

| # | Objection | Response | Where |
|---|---|---|---|
| R1 | O1 / Z4: repair annihilates hurt at once, so Mesman's carry-over vanishes | **C.** Repair species p is deposited in proportion to the warm exchange's size × duration × (½ + q_j) and annihilates hurt by mass action at a finite rate. repair.py [ran], still-face protocol (2 min play, 2 min still face with a bid every 20 s, reunion): warmth back at once in every form; hurt at reunion 3.70 (motor) + 2.16 (felt) at trust 0.2, half-life 92 s, 0.20 + 0.33 left at 5 min; trust 0.8: half-life 72 s, 0.03 + 0.18 at 5 min. H4's instant form: motor 0.00 at reunion. Constants are temperament (switch h); the minutes-scale carry-over that shrinks with repair history is the prediction | §4.6 |
| R2 | O2: the felt part of hurt has no place | **C.** A rupture deposits at three places: the act's motor site (written as held stress: §4.6), the breath and visceral patches (felt; decays by its own kinetics, shortened but not erased by warmth: rate 0.3 k_rep), and the content patch at the bid's topic | §4.6 |
| R3 | O3 / Z5: contact diffusive only; hypersynchrony | **C.** D contact γ_t C(u′ − u) with C a learned signed species-to-species matrix, spectral norm ≤ 1, loop gain ≤ 0.5 per tracked mode; the mechanical pair loop (H2 §3.4) on the skin's 16 soft modes. Matched-time share of the two sheets is reported against Feldman's 30 % / 45 % band | §3.4, §10 |
| R4 | O4: attachment-like regimes asserted | **C.** G-rule K18 (written now) on improvised repeat pairs, and the four-history toy run on the stand-in before stage 1; resistance gets a carrier (her refusal seeds N_0 as S patterns R can drive) | §4.9, §13 |
| R5 | O5 / Z2: rejection sensitivity per person | **C.** p̂_j(cold) = shrink(p̂_j^own, p̂_self; n_j), p̂_self learned over all partners at a slow rate; a responsive new partner overrides it with evidence | §4.6 |
| R6 | O6 / Z3: expected absences leak at the full rate | **C.** Two parts. Mechanically, the remembered support (§3.5): leaning stays carried through an expected absence and releases as he becomes overdue. For the bond, the slow lack D accrues at its ordinary rate λ (one day of need per day apart, sated in minutes on return: bond.py, 13 min after 5 days with a warm partner), and the felt deficit drifts back over H2's 30-min scale after contact ends; nothing collapses at an ordinary goodbye. Longing in an expected absence is ψ_j's clock-keyed seek pattern (gated) | §3.5, §4.4 |
| R7 | O7: grief orphans d_j | **C.** Per-person bundles by share of relief with retirement (H2/E2): when bundle j has relieved nothing for a temperament-set time and γ_ψ,j is below a floor, D_j is retired and its share returns to the company bundle | §4.8 |
| R8 | O8: the developmental clock has no floor | **C.** c_dev ≥ c_floor (a fraction 0.1 of c_ref per lived day): a neglected agent matures late, with fewer differentiated patterns, not never | §6.2 |
| R9 | O9: caregiving absent | **C, as a switch (off by default).** A sixth gland "his load" whose deficit is the mirror D′'s projection on her innate aversion seed N_0 above his rest; gated and dead-zoned like the others, so comforting him relieves her own load to its dead zone and no further. Off by default because its default would be the operator's choice (Principle 6 holds either way: no term reads his predicted expressions as a score) | §4.7 |
| R10 | Z1 (stated for H2) | **C.** Prop. Z: proprioception of the need-free posture; read-back minus efference copy only as a switch (exact to rounding, 4.0·10⁻¹⁵ [ran]) | §0.4 |

### A.2 CH3 on H4

| # | Objection | Response | Where |
|---|---|---|---|
| R11 | O1: Prop. Z depends on whether Ψ_θ reads Q | **C.** Block-structured reaction: Ψ_𝒬k(u_𝒜, u_ℋ, u_𝒬k, z)·ω(m_k) for 𝒬_k's outputs; Ψ_θ(u_𝒜, u_ℋ, z) for every other output, with Q's columns masked to zero in its first layer. zero.py's variant "ordinary reaction reads Q" leaks (max difference 5.2) [ran]; K3 runs on the full shared reaction | §0.3 |
| R12 | O2: a cold but present partner stops her missing him | **C.** u_j counts classes (3) cold and (4) attending-not-answering; availability a_j = present(1 − u_j); u_j holds its value between bids. bond.py [ran]: warm–cold alternation gives the same drain as warm–leaving (1.032 vs 1.032 per day; leak 1.000 plus the initial store) | §4.4 |
| R13 | O3: localized holding in a narrow window | **C.** Held-stress seams (§0.6) pin fronts. pin.py [ran]: s = 0.18 spreads to 9.9 by t = 400 without a seam and is held at 2.0 inside a seam of conductance gain 0.02; s = 0.20: 7.5 vs 2.0 (milder seams: §B). K1 measures the localized regime's occupancy | §0.6 |
| R14 | O4: history and differentiation trade off between strata | **K, with the sweep adopted** (D_h/D_a 11–100 × saturation s > 0, before stage 1) and §6.3's statement corrected now: expressive differentiation is size-driven; lived individuality is in the H/F layout, in the fate-pinned seams, and in the own and leaning stress layout written by nights, which gates which D patterns form. The cross adds a second carrier of history that is not near any onset: absorbed prestress | §6.3 |
| R15 | O5: label g = 0.35 should be 0.25; dilution term; keyed store and Q | **C.** Label corrected (40 unstable modes at g = 0.25 [CH3]); dilution bound ġ/g ≤ 0.01 κ_min stated; the keyed store's key never includes Q, and stored values are D, H, R spectra and stress profiles, all need-free | §0.9, §2.4 |

### A.3 CH1 on H2

| # | Objection | Response | Where |
|---|---|---|---|
| R16 | O1: P12 leaks through her fed-back face | = R10 | §0.4 |
| R17 | O2: every goodbye releases leaning | **C.** Remembered support at stiffness k^U_j·Surv_ret(τ), attached to his landed rest posture r_j; release follows the hazard; K9 compares expected and overdue departures | §3.5 |
| R18 | O3: composure costs fatigue only | **C.** Four costs: fatigue (P_hold → rest need); arousal (P_hold into the break-through hazard); memory (episodic write gain × (1 + P_hold/P_ref)⁻¹, so moments held under composure enter fewer snippets); band (her face and mirror bands are retuned by composure's held stress, Prop. G); and the cost to him is learnable (Γ_j carries an interaction with her shown stiffness, identified from her randomised treatments) | §1.4 |
| R19 | O4: regions may carry speaking | **C.** H4's structure: articulation predicted from her phoneme timings is subtracted before her proprioception deposits; mouth and non-mouth held energy reported separately | §1.3 |
| R20 | O5: rejection sensitivity per person | = R5 | §4.6 |
| R21 | O6: he cannot lean on her | **C (partly).** The mirror carries his read held state as a load on her coupling with gain ∝ q_j (self–other overlap); the full second frame stays open (§13) | §3.4 |
| R22 | O7: the rebound "exactly opposite" is linearity | **C.** Stated as a prediction K8(iii) can falsify; withdrawn if the excess above open display is absent | §13 |
| R23 | O8: satiation requires warmth above rest | **C.** Contact intake c_0·att·a_j·ℓ_j needs no smile (round-H finding); switch (g) keeps "templates only" vs "coordination too" for the warmth part | §4.4 |

### A.4 CH2 on H2

| # | Objection | Response | Where |
|---|---|---|---|
| R24 | O1: M1 tight at 15 Hz; G9 after training | **C.** 10 Hz; the native fp32 tick on the M1 under a synthetic stack load is K11, **before stage 1**; projections and the creep adjoint on a second performance core, one tick stale | §9, §13 |
| R25 | O2: training/live rate mismatch | **C.** 10 Hz in both; S's 4 sub-steps identical in both | §0.3 |
| R26 | O3: implicit gradients at 10⁻³ unchecked | **C.** K12: finite differences in ten directions at 10⁻³ and 10⁻⁶; cosine < 0.95 → train at 10⁻⁴ | §13 |
| R27 | O4: held-energy gradient spikes near mechanisms | **C.** Hazard and band inputs use ε_train = 10⁻³ k̄ in training, ε = 10⁻⁶ live; gradient-norm percentile monitored | §0.8 |
| R28 | O5 / Y1: pre-aging costs +45 % | **C.** One aged state per participant and seat per epoch, cached (≈ +3 %) | §8.3 |
| R29 | O6: nights under-costed; ES on the Mac | **C.** Night replay subsampled (top 15 % windows by reaction energy and events, plus every departure, refusal, reunion); ES offline on cloud GPUs | §5.2 |
| R30 | O7: batched PCG stragglers | **C.** Masked per-sample convergence; ×1.4 in the cost | §8.5 |
| R31 | O8: Γ fitted in-sample | **C.** Fitted on a session's first half, applied to the second | §8.2 |
| R32 | O9: weak gradient for the counter-drive | **C.** Model-free auxiliary at Seamless's natural experiments (partner looks away > 3 s, or the session ends): the change in her non-mouth expressivity at fixed words; his gaze is an input, not a target | §8.2 |
| R33 | Y2: need maps learn session time | **C.** Session time and turn count as need-free inputs; time-shuffled-store arm (K13) | §8.2 |
| R34 | Y3: answer-set floor; top_p | **C.** Kernel lags from 0 s (the addendum's set); top_p = 1.0 written | §4.3, §7.4 |

### A.5 Round-H shared findings and round-K binding

| Finding | Kx1 |
|---|---|
| an online adapter must not train while a need is sated | every adapter that reads a need-gated term belongs to the need block and has learning rate × G_k; every other adapter's loss is need-free. zero.py: an ungated adapter on the full face leaks (0.50) [ran] |
| s_ans = 0 must not make the bond unsatiable | contact intake (no answer needed, no smile needed); bond.py: an answer-only partner at s_ans = 0 sates her in 43 min after 5 days apart; without contact, never (D stays at 5.0) [ran] |
| contact satiation must not require smiling (switch g) | contact intake reads attention and availability only |
| a still face must not raise long-run intake | availability falls to 0 under still face and cold answers; drain per day 1.032 for warm–still, warm–cold and warm–leaving, never above steady warm 1.033 [ran] |
| nothing stored in core memory may carry the need | Prop. Z (strong form): carried state is bitwise the same in a life with a need episode as without [ran] |
| exactly three snippets; no draft penalties or behaviour floors; echo exclusion from day one; shared answer set; absolute units; scale-corrected slow reads; pre-aged starts; hurt only on negative evidence answering her bid; no attachment-style switches; shared MediaPipe reader; central checks before the main run | §4.3, §7.4, §8, §13; the echo window is innate (same channel, ≤ 1.5 s), so it holds from the first frame |

---

## B. Checks run for this file

| Script | What | Result |
|---|---|---|
| disp.py | H4's medium (b 0.01, ν 1.5, ρ 1, s 0; threshold 8.94), 96², L = 12, D_a = 0.02; conductance × exp(β_c t) along x and/or y; unstable-mode count | ratio 7: 0 modes; + tension along x with e^{(β_h−β_a)t} = 1.6: **107 (pure-y 0)**; isotropic 1.6: 259. Ratio 12: 297; **composure isotropic 1/1.6: 0**; composure along x only: 140 (pure-x 0). Homogeneous field after one implicit step under any gains: change ≤ 2.2·10⁻¹⁶ (DCT rounding; the edge-sum form is exact) |
| orient2.py | power-weighted share of the pattern's wavevector along x, T = 600, 3 seeds | tension along x: **0.98 / 1.00 / 0.98**; untensioned: 0.50 / 0.50 / 0.51; composure along x: **0.01 / 0.00 / 0.00** |
| lean.py | planar braced membrane 16 × 16 (boundary pinned), supports at all 196 interior nodes; leaning stress = projection of a domed tension target on 𝒮_lean; GM chemistry on the same graph with conductance × exp(β_c t) | dim 𝒮_own 474, 𝒮_aug 866, **𝒮_lean 392 = number of support columns**; force residual while supported **3.0·10⁻¹⁵**; support fraction σ = 1 / 0.9 / 0.8 / 0.6 / 0.4 / 0.2 / 0: max displacement 0 / 0.032 / 0.068 / 0.161 / 0.296 / 0.508 / 0.902; band (β_h = 1, ratio 8) **0.1176 / 0.1121 / 0.1057 / 0.0892 / 0.0647 / 0.0239 / −0.0531** |
| lean2.py | Prop. L | after release, member tension = P_own of the present tension to **2.6·10⁻¹⁵** (16 × 16) and 2.4·10⁻¹⁵ (12 × 12) |
| lean3.py | Prop. L′: can leaning close a band her own stress leaves open, or open one it keeps closed? 10 × 10 membrane; own stress = uniform 0.7 + a heterogeneous own self-stress (range 0.27–1.05); leaning of size max\|t\| = 0.6; 40 random leaning directions, ± the dome, then a coordinate search | tension-stabilising species (β_a = 1, ratio 16): alone **+0.0093**; random leaning min −0.0041, median +0.0149, max +0.1031 (the lowest closes); searched closing **−0.0072** (all members taut, min 0.06); searched opening +0.1140. Tension-destabilising (β_h = 1, ratio 6): alone +0.1043; every leaning found raises it (random min 0.1288; searched lowest 0.1102) |
| zero.py | 1-D stand-in of the whole stack (chain with second-neighbour members, overlay, D with tension-gated conductance, S fed by her own face, creep, adapters); life with a need episode vs without, every carried variable after satiation | **full design: bitwise equal**; read-back minus efference copy: 4.0·10⁻¹⁵; raw read-back: 27; conductance from total (overlay) tension: 2.0; ordinary reaction reads Q: 5.2; ungated adapter: 0.50 |
| bond.py | two-population bond, 60 days, 2 h together a day; availability; contact | drain per day: warm 1.033, warm–cold 1.032, warm–still 1.032, warm–leaving 1.032 (leak 1.000 + initial 2.0/60); calm answerer at s_ans = 0: sated 99 % of time together; without contact: 0 %, D at ceiling. Minutes to satiation after 5 days apart: warm 13, alternations 24–25, contact only 43 |
| repair.py | still-face protocol, dose repair vs instant | R1 above |
| pin.py, pin2.py | H4's mood medium (96², D_h = 0.6), strong local drive; seam of reduced conductance around the site (radius 2) | seam gain 0.02 holds the feeling at extent 2.0 for s = 0.18, 0.20, 0.21 and 0.23 (no seam: 9.9, 7.5, 4.0, gone); s = 0.16 only delayed; gain 0.1 holds s = 0.20 only; 0.5 does little (§0.6 table) |

---

## 0. The operation: the Stress-Tuned Morphogen Step

### 0.1 In one sentence

A pattern-forming sheet (H4's step: deposits, a sign-structured shared reaction, species-specific diffusion on a growing metric, exactly gated strata) is laid on a prestressed membrane whose tension multiplies each species' conductance edge by edge; tension is split exactly into what she holds herself, what she holds because his supports are there, and what she carries; so held and leaning stress move the growth rate of every mode that varies across tense skin, without depositing anything or moving any uniform field, and the band she would have without him is computable while he is there.

### 0.2 Objects

| Symbol | Shape | What |
|---|---|---|
| G = (V, E), M = 2,432 | | H4's sheet (face 1,792; vocal tract 128; breath 128; head-and-gaze 64; visceral 64; content 256) |
| V_m ⊂ V, n_m = 1,856 | | mechanical nodes: face + head-and-gaze |
| X | n_m × 3 | skin positions (FLAME template + displacement); X^sk fixed skull points per identity |
| ℳ, m ≈ 12,000 | | members: skin s (mesh edges ≈ 5,300, cables), braces b (second-ring ≈ 3,600, cables), tissue struts τ (node to skull, 1,856, two-sided), muscle μ (≈ 1,200 along innate FLAME muscle masks, cables, actuated) |
| A_F(X) | 3n_m × m | equilibrium matrix; t_e = k_e(ℓ_e − ℓ⁰_e) (cables [·]₊) |
| ℓ⁰_e | m | ℓ̄_e + c_e − a_e − a^cd_e − e^R_e: base (absorbed at night), creep, drive, counter-drive, hurt's held offset |
| 𝒰 | 1,792 vector springs | supports, node i → y⁺_i; force −k^U_{j,eff,i}(x_i − y⁺_i − o_{j,i}); A_U = −I on the supported dofs |
| 𝒮_own, 𝒮_aug, 𝒮_lean | | null A_F; null [A_F A_U]; 𝒮_aug ⊖_{K⁻¹} 𝒮_own (H2 §0.2) |
| β_c | C | per-species mechanosensitivity, learned in [−β_max, β_max] |
| w_e^c | | conductance of skin edge e for species c: (w_e^0/g_e²)·exp(β_c t̃_e), t̃_e = clip(t^nf_e/t_ref,e, −2, 2); t̃ ≡ 0 off the mechanical patch |
| G_k, m_k, ω | | H4's gates, gated excess, ω(m) = m/(m + K) |
| δX^need | n_m × 3 | H2's overlay (shown only) |
| Λ_t | 256 per stratum | the band: growth rates of the lowest sheet modes, linearised (§0.5) |

### 0.3 One tick (h = 0.1 s, 10 Hz in training and live)

1. **Deposit** (H4 step 1). Her felt face: E_p(X^nf − X^tmpl − X^artic) node to node into S, where X^artic is the articulation predicted from her phoneme timings (R19). Not the rendered avatar: that is switch `own feedback`.
2. **Need-free mechanics.** One dynamic call
   X^nf = argmin_X Π^nf(X) + (1/2h²)‖X − X⁰ − hV⁰‖²_M,  Π^nf = Σ_e Φ_e(ℓ_e) + Σ_i ½k^U_{j,eff,i}‖x_i − y⁺_i − o_{j,i}‖²,
   with drives a_e = A_max tanh(W_S ū^S_e) (S's two muscle species averaged over the member's nodes), slow tone from D's two tone species, counter-drive a^cd = A_cd tanh(W_cd[φ^w, ψ^aud, φ^o]) on antagonist members, held hurt offset e^R (§4.6). 1–2 damped Newton steps, deflated PCG with the 16 tracked soft modes (H2 §0.4). No need term.
3. **Overlay.** If every G_k = 0: δX^need := 0, no solve. Else (K_T(X^nf) + K_U)δX^need = Σ_k G_k f_Q,k(X^nf), f_Q,k = W_Qk u^{Q(k)} on muscle nodes (H2 §0.3).
4. **Conductances** from t^nf only.
5. **Chemistry.** H4 steps 2–3 with L_g replaced by L^c_{g,t} (weights w^c): S, S′ in 4 sub-steps of 25 ms; D, D′, Q_fast, R_fast, n one step; H, Q_slow, R_slow, P, F once a second. **Block-masked reaction** (R11): ordinary outputs never read Q.
6. **Outputs.** Face = Π_FLAME(X^nf + δX^need − X^tmpl) (fixed pseudo-inverse onto FLAME expression, jaw and eyelid parameters), clipped to physical range and rate; voice and timing from the patches (H4 §7.2–7.3); break-through hazard (§2.3).
7. **Learning online.** Creep c_e += h(t^nf_e − t̄_e)/(k_eτ_e) − η_e 1[top-5 %] ∂ℰ/∂ℓ⁰_e (H2); per-node adapters on need-free losses; need-block adapters with rate × G_k.
8. **Every second** (second core, one tick stale): projections E_s, E_ℓ,j, E_c per region (H2's warm-started deflated solve); the band Λ_t and Λ^alone_t (§0.5); Δα_j on the 16 soft modes.

### 0.4 Propositions

**Prop. S (silence at rest).** (i) For any tension field and any β, L^c_{g,t}1 = 0 term by term (each term is w(u_j − u_i) with u_j − u_i = 0 exactly), so stress never deposits and never moves a uniform stratum. (ii) Self-stress in null A_F (and leaning stress in null [A_F A_U] while supports are present) exerts no force at any free node (H2 P1, P10; force residual 3.0·10⁻¹⁵ in lean.py [ran]), so it never moves the face. Stress acts only on gradients (chemistry), on stiffness (mechanics), and by instability (a mode pushed across onset: a break-through, §2.3).

**Prop. G (stress moves growth rates).** Let φ_k, μ_k be the sheet's modes (−W φ = μ M φ) and λ_k = max Re eig(J̄_k − diag(D_c μ_k^c)) with J̄_k the mode-projected Jacobian. To first order in a tension change δt̃,
  δλ_k = −Σ_c D_c π_{k,c} β_c Σ_{e∈skin} w_e^c (φ_k(i_e) − φ_k(j_e))² δt̃_e / (φ_kᵀMφ_k),
with π_{k,c} = ℓ_{k,c} r_{k,c}/(ℓ_kᵀr_k) the left–right eigenvector weights of the 2 × 2 (or C × C) mode matrix. A mode is moved only by tension on the edges across which it varies. For a Turing pair near onset π_{k,h} < 0 < π_{k,a}, so tension opens the band where β_h D_h|π_{k,h}| > β_a D_a π_{k,a}, and closes it in the opposite case. The local ratio on edge e is multiplied by exp((β_h − β_a)t̃_e). Checked as counts (disp.py [ran]): ratio 7 → 0 modes; tension along x at factor 1.6 → 107, none of them pure-y. Ratio 12 → 297; composure (factor 1/1.6, isotropic) → 0.

**Prop. O (orientation).** Anisotropic tension selects the direction in which patterns vary: share of pattern power with its wavevector along the tension 0.98–1.00 against 0.50 without tension; directional composure leaves only the perpendicular orientation (0.00–0.01) (orient2.py [ran]). On the face, tension lines (skin, muscle pull, composure, a held hurt) are where a feeling can or cannot form as a line across them.

**Prop. L (release, and the band without him).** Suppose supports go (stiffness fraction σ: 1 → 0) and her frame re-equilibrates in its linear range (no cable goes slack). Then
  u(σ) = −(A_F K A_Fᵀ + σ k_U A_U A_Uᵀ)⁻¹(1 − σ) A_F t_ℓ,F,  and at σ = 0 her member tension is exactly P^K_own t (the K-orthogonal projection of the present tension onto 𝒮_own).
So **her band without him, Λ^alone = Λ(P_own t), is computable while he is present**, and Δ_j = Λ − Λ^alone says how much his presence changes which patterns can form. lean2.py: |t_after − P_own t_present| ≤ 2.6·10⁻¹⁵ [ran]. lean.py (β_h = 1, β_a = 0, ratio 8: tension opens): band 0.1176 present, 0.1121 at σ = 0.9, 0.0892 at 0.6, −0.0531 at 0 (her own band), with displacement 0 → 0.902 [ran]. In that toy his leaning keeps a band open that her own stress keeps closed: **with him she can form feelings she cannot form alone**; when he goes she does not "fall apart" in the band, she goes flat, and the visible part of the release is the shape change (P11).

**Prop. L′ (the sign of Δ_j is lived, not built in).** Whether leaning opens bands (Δ > 0: "with him I can feel") or closes bands her own stress leaves open (Δ < 0: "he holds me together"; the band opens when he goes) depends on where nights have written leaning relative to her kinetics. lean3.py [ran] (10 × 10 membrane, own stress uniform 0.7 plus a heterogeneous own self-stress, leaning of fixed size): with a tension-stabilising species, her own band is +0.0093; the median of 42 random leaning layouts opens it further (+0.0149, the widest +0.103) and the lowest just closes it (−0.0041), and a search finds a taut layout that closes it at −0.0072. With a tension-destabilising species, no layout found closes it (lowest +0.1102 against +0.1043 alone). So **opening is generic and holding-together is specific**: the part of her tension that his leaving releases, t − P_own t, is K⁻¹-orthogonal to every own self-stress, uniform tension included, so it has zero K⁻¹-weighted mean over her members: it tightens some places and slackens others; and the band is a maximum over places, so most layouts open some local band; closing needs tension-stabilising kinetics and leaning written where her own band is open. That makes "he holds me together" a learned, located, kinetics-dependent achievement of nights of absorption, not a default, and K9 and K16 test whether trained sheets reach it.

**Prop. Z (exact zero, strong form).** Let the need block be {d_k, n_k, F_b, D_b (as stores), Q^(k) (including the stake part of a hurt, §4.6), the need-block adapters W_Qk and W_q}. If (a) ordinary reaction outputs never read Q (block mask), (b) conductances, creep, absorption and every carried variable read t^nf and X^nf only, (c) her felt face is the commanded need-free posture, (d) every adapter that reads a gated term is in the need block with learning rate × G_k, and (e) every route from the need block to outputs carries G_k, then in closed loop (no world response) **every carried variable outside the need block is bitwise the same in a life with a need episode as in a life without one**, at every step, and every output is the same from the satiation step on. zero.py [ran]: full design bitwise equal; each of (a)–(d) broken alone gives a leak (5.2, 2.0, 27 or 4·10⁻¹⁵ with an efference copy, 0.50). In open loop, what she did under the need (words chosen, a bid shown) and what he answered are events in the world and enter through perception like any event; Prop. Z does not and cannot remove them.

### 0.5 The band as an observable

Every second, for the lowest K_e = 256 modes of the grown sheet and each stratum (S, D, H; and the mirror), λ_k is computed from the mode-projected Jacobian of the current field and the tension-corrected μ_k^c (Prop. G's first-order form): 256 small eigenproblems. Outputs: the band Λ_t, the unstable count, λ_max, each region's exposure Σ_{e∈region}(Δ_eφ_k)², Λ^alone_t and Δ_j. These read the state (analysis, hazard, draft score); none is a target of any loss.

### 0.6 The regime constraint, with seams

H4's constraint stands: H, F and R_slow sit far from onset (history kept); D is carried across onset by H (mood as band). The cross adds **seams**: lines of low conductance where held stress (β < 0 on both species alike) or a fate boundary lowers transport. A seam does not change the local ratio; it stops fronts. pin.py, pin2.py [ran] (H4's mood medium, 96², L = 12, D_a 0.02, D_h 0.6; strong drive amplitude 3, sd 0.3, 10 time units; extent at t = 40 / 150 / 400; seam radius 2 around the site):

| s (mood) | no seam | seam gain 0.02 | seam 0.1 | seam 0.2 | seam 0.5 |
|---|---|---|---|---|---|
| 0.16 (restless) | 4.1 / 9.6 / 9.9 | 2.0 / 7.1 / 9.9 | | | |
| 0.18 (spreading) | 3.3 / 7.1 / 9.9 | **2.0 / 2.0 / 2.0** | 2.0 / 5.0 / 9.9 | 2.8 / 6.6 / 9.9 | 3.1 / 7.1 / 9.5 |
| 0.20 (strong spreads slowly) | 2.4 / 4.6 / 7.5 | **2.0 / 2.0 / 2.0** | **2.0 / 2.0 / 2.0** | 2.1 / 2.1 / 3.1 | 2.2 / 3.9 / 7.2 |
| 0.21 | 2.3 / 2.3 / 4.0 | **2.0 / 2.0 / 2.0** | | | |
| 0.23 (strong decays) | 2.3 / 4.6 / 0 (gone; peak 0.01 at t = 150) | **2.0 / 2.0 / 2.0, peak 1.00 at t = 400** | | | |

So the "held where it landed" regime is no longer only a narrow mood window [CH3: s ≈ 0.215–0.225]: a strong seam holds a feeling that would spread (s = 0.18–0.21) and one that would decay (s = 0.23). Two limits found: in the restless regime (s = 0.16) the seam only delays the spread (the whole sheet patterns spontaneously); and **the seam must be strong**: conductance gain ≤ 0.1 holds s = 0.20 but not 0.18, which needs ≈ 0.02. With β ∈ [−2, 2] and t̃ clipped at ±2 the floor is e⁻⁴ ≈ 0.018, so a held-stress seam can just reach it; fate boundaries (H4's node code, a permanent seam) are the more natural carrier of strong seams, and composure the carrier of temporary ones. Composure can thus **contain** a feeling (a ring of held tension around it) as well as close it; a seam that later relaxes (the audience leaves, creep) lets the front go. A rule for the trained sheet is K1(ii).

### 0.7 What the step adds over each parent's operation (each with a test)

| Part | Over | Test |
|---|---|---|
| tension-gated conductance with exact silence at rest | H4's step (no mechanics) and H2's frame (no medium) | β ≡ 0 ablation loses ≥ 0.005 nats per frame event-locked (K7); Prop. S unit test bitwise |
| the band without him, computable while he is present | H2's P11 (release seen only after it happens) | Prop. L on the trained frame with slack switching: predicted vs actual band after release (K16) |
| seams that pin fronts | H4's narrow localized window | K1(ii) occupancy of held-locally states |
| hurt held as self-stress at the bid site | H4's vertical inhibition only | the site's stiffness to his pushes and its band both change after an unrepaired rupture (K12) |
| skin as the face output (innate linear readout) | H2's learned readouts from abstract nodes | readout ablation: a learned readout adds < 0.002 nats per frame over the geometric one (else learned readout kept, stated) |

### 0.8 Training the operation

H4's: unrolled steps for the medium, truncated windows, spectral-abscissa cap, size randomisation, gates as data. H2's: implicit adjoints for the mechanics (never unrolled), deflated capped solves, truncated-Neumann correction above tolerance, held-energy inputs at ε_train = 10⁻³ k̄ (R27), soft-min selection for mechanical λ_g. New: the gradient of the chemistry with respect to tension flows through w^c = w^0 exp(β t̃) into the implicit mechanics adjoint; β_c is clipped to [−β_max, β_max] with β_max = 2 (a factor e^4 at the tension clip), so a learned β cannot make a stratum's conductance collapse to zero or explode.

### 0.9 Failure modes

H4's (no band; frozen labyrinth; aliasing; mesh dependence; stiffness; near-onset slow strata; invading fronts) and H2's (cap hits near mechanisms; slack chatter; spiky held-energy gradients). New: **β learned to ±β_max** (stress becomes the whole story: monitored as the share of D's band variance explained by tension vs by H); **wrinkle chatter** (cables going slack flip conductance terms: t̃ is computed from t^nf with a 3-tick moving minimum before the clip); **seams everywhere** (the sheet fragments into compartments: the mean seam length per area is monitored, and a margin keeps it below a box). Dilution of a growing domain: ġ/g ≤ 0.01 κ_min, stated (R15).

---

## 1. The state

### 1.1 Parts

| Part | Size | What |
|---|---|---|
| sheet strata (H4 §1.2) | 99 per node × 2,432 ≈ 241k floats | S, D, H, S′, D′, Q, R, n, P, F |
| skin frame | X, V (5.6k each), creep c and base ℓ̄ (12k each), drives | the face in 3-D |
| supports | per person: offsets o_j (5.4k), stiffness k^U_j (1,792), remembered rest posture r_j landed on the template | the relationship as mechanics |
| need stores | per bundle (company, each person): F_b, D_b; d_k for fatigue, vocal effort, safety; gates | §4 |
| per person | ψ_j (imprint on H), γ_ψ,j, r_j, ρ_j, q_j, K_j (answer kernel), p̂_j, ê_j, Ĥ_j (return hazard), κ_lean,j | |
| observables | E_s, E_ℓ,j, E_c per region; 16 soft modes; Λ_t, Λ^alone, Δ_j; Δα_j; P_hold | analysis, hazard, draft score |
| stores | episodic (D, H, R spectra, stress profiles, transcript spans; 20k episodes ≈ 80–160 MB); keyed (≤ 4k keys) | |

Live state < 1M floats including deflation bases (64 × 5.6k).

### 1.2 What is innate and what is learned

Innate: geometry (FLAME template, patches, gluing), the member graph and kinds, skull points, muscle masks, organiser sites, physical limits (actuator range and rate, cable law), the gates and the need equations, the warmth and aversion seeds A_0 and N_0, the echo window, the growth law's form. Learned from Seamless: θ (reaction), D_c, κ_c, β_c, stiffnesses and base rest lengths of members (inside a box around form-found values), creep times (below 1 h; above, innate priors set by living), drive and counter-drive maps, E_f, E_p, encoders, bid head, draft head. Written by living: fate, adapters, creep, absorbed own and leaning stress, supports, per-person tables.

### 1.3 Time scales

| Scale | Carrier |
|---|---|
| 25 ms – 300 ms | S sub-steps; skin inertia |
| one tick (100 ms) | equilibrium; overlay; conductances |
| 0.3 – 3 s | break-through hazard (λ_max, mechanical λ_g) |
| 0.2 – 30 s | pair loop (H⁺ via K_j) |
| 1 s – 5 min | D; counter-drive; fast satiety F |
| 1 s – hours | creep (composure wearing thin; habituation) |
| minutes – days | H; slow lack D_b; R_slow; Ĥ_j |
| nightly | absorption (own and leaning), growth, fate commitments |
| weeks – months | ψ_j, q_j, leaning per person, familiarity decay, ungrafting, temperament |

### 1.4 Composure inside the sheet (H2 §1.4, carried and extended)

Counter-drives on antagonist muscle members make the compatible part of a + a^cd small while both act: shown falls, held rises (H2's P2). Five consequences:
1. **Cost:** P_hold = Σ_e |a_e + a^cd_e||t_e|/(k_eℓ̄_e) feeds the rest need [H2: 2.7–21× the cost of showing the same feeling].
2. **Band:** the held stress lies on face members, so by Prop. G it retunes the face's D and S bands: closing them (a still face held from inside, nothing formable there) or leaving one orientation (a line held across the lips) [disp.py, orient2.py].
3. **Containment:** a ring of held tension with β < 0 is a seam; a feeling that would spread is held where it landed (§0.6).
4. **Reading:** the mirror runs on her conductances, so composure narrows how she completes his face (prediction P-read, K8(iv)).
5. **Release** by creep, break-through, night, and the audience leaving (a^cd falls with ψ^aud): the band reopens and a D pattern held under the skin can now form and reach S. Arousal and memory costs: R18.

---

## 2. Emotion as regions and trajectories

### 2.1 Where emotion is

The affective state is the pattern on D, H, Q and R plus the stress layout (E_s, E_ℓ,j, E_c per region; the leading own and leaning self-stress coordinates) and the band Λ_t. Mood (H, through the reaction) sets the regime of D sheet-wide; stress (through conductance) sets where and in which orientation patterns can form; hurt sets it at bid sites; his presence sets part of it through leaning. Nothing is named.

| Description | Structure |
|---|---|
| a still face held from inside | composure stress on face members; face band closed (Λ_face < 0); P_hold high |
| a feeling kept where it landed | a seam of held tension around a D pattern (§0.6) |
| composure wearing thin | creep relaxing the seam or the closing stress; the band edging toward zero; counter-drive rising |
| a feeling that breaks through | a face mode pushed across onset by stress, or by H with stress unchanged: a pattern without a new input |
| with him I can feel | Δ_j > 0: leaning keeps bands open that her own stress closes |
| he holds me together | Δ_j < 0: leaning closes a band her own stress leaves open; release opens it (when he is overdue) |
| going flat when he leaves | σ falls; Λ falls to Λ^alone < 0; shape moves (P11) |
| missing him | ψ_j in Q^(b) with the mirror dark; supports to his remembered posture at Surv_ret |
| hurt held at the mouth | R at the smile site writes held stress there: the site is stiffer to his pushes and its band is closed; Q still forms the bid under the skin |
| settling together / escalating | Δα_j > 0 / < 0 on her soft modes |
| guarded with him | creep and absorption pre-tension the support members of j after unrepaired ruptures |

### 2.2 Shown to be affective

CD1's five parts and H4's sheet arm (G5), run on o_t^{−need} (all need carriers removed: CE1-1). New **stress arm** (K5(ii)): at fixed phase, fixed S spectrum (within reader noise) and fixed D/H spectra, does the stress layout (E_s, E_ℓ per region, Λ_t) add to predicting her expression 2 min later? Regions by sticky HDP-HMM over the slow part of Π and the stress observables; plus counting distinct stationary patterns from random seeds per mood × stress configuration.

### 2.3 Break-throughs and the hazard

Competing-risk hazard over onset, backchannel, vocal burst and facial burst, on VAP's probabilities, the mechanical soft-min λ_g, the chemical λ_max(t) and dλ_max/dt, E_s, E_ℓ, E_c per region. Two routes for bursts: coupled (his burst as load through the supports, shown) and break-through (ν_b exp(λ_max/λ_s), a face mode crossing onset). 300-ms refractory period. Composure raises the break-through route through P_hold (R18).

### 2.4 What cannot reach the affect strata

As H4 §2.3 (VAP only into two timing species; articulation removed; words to the content patch), plus: tension reaches chemistry only through conductance, never through the node code (switch `tension in node code` is an ablation that breaks Prop. S).

---

## 3. Reading him through her own body

### 3.1 Landing and evidence (H4 §3.1–3.2, kept)

Shared reader → amortised FLAME regressor → his identity-free expression displacement δ_j on the template → E_f → evidence e′ on S′ and D′, node to node. **Bond intake reads e′ before completion.**

### 3.2 Completion in her body as it is held

The mirror strata run her θ, her H, F, R, her size, **and her conductances**: her held and leaning stress tune how his face is completed. Under composure the mirror's band at the face narrows (P-read); while she leans on him, his face is completed in the band his own support set.

### 3.3 Supports: the relationship as mechanics

Supports attach her skin nodes to y⁺_i = X^tmpl_i + δ_j,i + Δ̂_i, his landed face plus her predicted answers from him (Δ̂ = Σ_ℓ[Γ_j(ℓ + δ_a) − Γ_j(ℓ)]e_{t−ℓ}, H2 §3.4, carried onto the template by FLAME's shared topology). Effective stiffness
  k^U_{j,eff} = k^U_j · [π_t ℓ_t + (1 − π_t) σ_t] · (f₀ + (f_max − f₀) q_j),
with π_t his presence, ℓ_t liveness, and σ_t the remembered support while he is absent (§3.5). The pull toward his displacement is contagion (allowed: copying is not prevented); its strength scales with quality and a stranger shares at f₀.

### 3.4 Contact both ways, signed

D receives γ_t C(u^{D′} − u^D) with C learned and signed (R3); the mirror D′ receives γ′_t C′ K̂_j ∗ a^her. Mechanically, the pair loop through y⁺ shifts the decay of each of her 16 soft modes by Δα_j = −Re[k_c Ĝ(s_j)/(2s_j + 2ζ_jω_j)] [H2: sign matched the exact closed loop in 6/6 cases]; |L_j| ≤ 0.5. His read held state (from the mirror's band and stiffness signature) loads her coupling at gain ∝ q_j (R21).

### 3.5 The remembered support

On departure, y⁺ → r_j (his not-with-her rest posture landed on her template) and σ_t = Surv_ret(τ_since), from the learned return model (H4) / arrival hazard Ĥ_j (H2). An expected goodbye keeps σ near 1 for hours: leaning stays carried, the band stays near Λ (lean.py: σ = 0.9 keeps 97 % of the band difference between present and alone, with 3.5 % of the displacement [ran]). As he becomes overdue σ falls: the leaning releases (shape moves, P11; band toward Λ^alone), which is a mechanical onset for protest. Nothing in σ reads a deficit.

### 3.6 Echo and answers

Logged random variation of her acts (onset jitter U(0, 300 ms), smile amplitude ±10 %, near-tie draft choice) identifies K_j by regression at lags 0–30 s from every logged event (R34).

---

## 4. Needs, the bond, bids, the still face, rupture and repair

### 4.1 Body variables

Fatigue (rest), vocal effort, safety, bond-company, bond-him (per person j). Each deficit in fp64 with an innate dead zone; gate G_k = 𝟙[D^eff_k > δ_k].

### 4.2 Structure and exact zero

H4 §4.2 (gland, gate, excess, seek block Q^(k) with production × ω and outputs × G_k, no noise) with three changes: the seek block's display acts through H2's overlay (§0.3 step 3); her felt face is the need-free posture (Prop. Z (c)); the reaction is block-masked (R11). Trusted presence lowers other costs: κ_k^eff = κ_k(1 + ζ q_j a_j) for safety and fatigue, and leaning pays part of P_hold (H2 §3.5: holding in 𝒮_lean costs her nothing while he is present and live).

### 4.3 The shared answer set (binding; once)

His **identified answers** are any of his responses on any channel attributed to a specific act of hers (by her logged randomised variation where available, else by K_j), after the echo window and within 30 s of her act. **Echoes** are same-channel responses within 1.5 s and never count. A cross-channel response inside 1.5 s is an answer. The rest of his evidence is **his own**.

### 4.4 The bond: two populations, availability, contact

For each bundle b (company; each person j):
  F_b′ = γ x_b(1 − F_b/F_max) − F_b/τ_F,  D_b′ = λ_b − ρ F_b 𝟙[D_b > 0],  D^eff_b = D_b − c_F F_b,
  x_j = ℓ_j a_j (c_0 att_j + I_own,j + s_ans I_ans,j),  a_j = present_j(1 − u_j),
u_j the 1-min average of her bid outcomes (1 for cold answer or attending-not-answering, 0 for answered), held between bids. I = clip(Σ_i A_i[e′_i − r_j,i]₊/ρ_j, 0, 1) split by the shared answer set. **Contact c_0 att_j** needs no smile and no answer: his sustained attention while available.
- **Rate identity per store:** Σ drain ≤ Σ leak + D(0) (bond.py: 1.033 = 1.000 + 2.0/60 [ran]).
- **s_ans = 0 is satiable:** an answer-only partner sates her through contact (43 min after 5 days apart; 99 % of time together sated) [ran]. s_ans changes the speed (13 min at s_ans = 0.5 with warm answers), not the ceiling.
- **A still face or cold answers never raise long-run intake:** both drive a_j → 0; drain equals the warm–leaving schedule (1.032) [ran].
- Liu–Dulac's form [H2]: 10 min of contact leaves the felt deficit at 0 and drifts back over 30 min; 1 h sates 5 days.
- Switch `surplus` (off): intake past D^eff ≤ 0 tires her through D_rest, bounded.

### 4.5 Bids, outcomes, rupture, repair, trust

H4 §4.5 kept: a bid is an act with p̂_j(answer) ≥ 0.3 at onset; outcomes warm / answered not warmly / cold (attributed, at answer lags, on N_0 beyond θ_c,j) / attending-not-answering (gaze on her ≥ 70 %, not speaking, no answer by the class horizon) / unavailable (censored). Rupture = cold or attending-not-answering. Trust q_j = (n_warm + n_repaired + 1)/(n_bids + 2), 3-week half-life.

### 4.6 Hurt: where it was made, where it is felt, and as held stress

- **Detection:** θ_c,j = max(θ_min, θ_0 − θ_1 p̂_j(cold)), p̂_j(cold) shrunk to p̂_self (R5); θ_min = 2× the reader's static-frame noise. **Size:** s_0 into R (carried), plus a stake part s_1 G_b(D^eff_b − δ_b) deposited into the bond's own seek block Q^(b) at the same site (gated, in the need block): it hurts more when she needs him, and that extra sting ends exactly at satiation, so no carried store holds the need (Prop. Z). No surprise term by default.
- **Three deposits:** (1) motor site: R's hurt species at the bid's site (mouth, larynx, gaze patch); (2) felt site: breath and visceral patches; (3) topic: content patch at the bid's word position.
- **Held at the motor site:** e^R = P_lin(W_R u^R) restricted to the site's members, where P_lin maps a desired tension change to the rest-length offset that produces it as pure self-stress (computed with the 1-Hz projection). The site is tighter with no visible change, stiffer to his pushes (H2 P3), and its band is retuned (Prop. G). Q may still form the bid; S does not show it at that site.
- **Repair** (R1): p′ = κ_p w_rep(½ + q_j) − p/τ_p; hurt′ = … − k_rep p · hurt at the motor site; felt site shortened at 0.3 k_rep. Default "hurt writes R only; the deficit is untouched" (H4's (e) default; long-run intake unchanged).
- **Still face, predicted (Mesman):** bids class (4) fill R; positive affect returns at once at reunion; negative carry-over for minutes, shorter with repair history [repair.py].

### 4.7 Load sharing, co-regulation, caregiving

Trusted presence lowers costs (§4.2) and leaning pays holding; mutual co-regulation through Δα_j and signed contact (§3.4); switch `his load` (R9, off).

### 4.8 Missing him, grief, ungrafting, retirement

H4 §4.8 (ψ_j deposits into Q^(b) while he is absent and D^eff > δ; ends exactly at satiation; γ_ψ,j decays past the return model's 90th percentile) plus H2's `ungraft = by-relief+self`: nightly absorption re-absorbs E_ℓ,j into own self-stress at a slow rate, so she learns to hold without him, and κ_lean,j falls. Retirement (R7).

### 4.9 Attachment-like regimes (predictions, no switch)

From R (now also as held stress at bid sites), Q, S and leaning: answered and repaired → R empty, leaning absorbed where q is high (Δ_j > 0); repeatedly unrepaired → held hurt at bid sites closes their bands (wanting under a calm face, deactivating-like); intermittent → R near threshold, Q oscillates (hyperactivating-like); resistant-like when R drives her refusal seeds (R4). K18 decides.

### 4.10 Principle 6

No loss, score or learning target maximises his expressions, smile count, engagement or time. Losses predict her own behaviour and predict him (knowing). Drafts are scored by her own likelihood and her own band. Bond pull is exactly zero at satiation (Prop. Z). Supports and leaning are written by quality q_j (what he gave relative to her need), never as an objective.

---

## 5. Learning by living

### 5.1 Online

Patterns (seconds to weeks), creep (need-free tension, sparse prediction-error step), per-node adapters (inputs exclude n, Q, d; need-free losses), fate F (double wells), per-person tables (ψ_j, K_j, p̂_j, r_j, ρ_j, q_j, ê_j, Ĥ_j, supports' k^U_j). His signals are knowing targets only.

### 5.2 Nightly (M1)

1. Replay, **subsampled** (top 15 % of windows by reaction energy and events, plus every departure, refusal, reunion) with matched Seamless rehearsal; low-rank adapter on θ and readouts; elastic anchor by the pretraining Fisher; self-change budget ‖Δθ‖_Fisher ≤ B (switch c).
2. **Absorption:** β_abs of each member's held deviation into ℓ̄, split own/leaning by the augmented projection; leaning weighted by q̃_j = f₀ + (f_max − f₀)q_j. Leaning is written where she held while a good partner supported her.
3. Remodelling (load-bearing members stiffen, unused soften to a floor; quarantine for new braces: zero stiffness ramped over 5 nights, ≤ 32 per night).
4. Consolidation of adapters into F; growth (§6.2); factors, Φ_g and deflation bases refreshed exactly.
5. Familiarity decay for absent partners (k^U_j and o_j relax toward population values, τ = 30 d in log time apart).
6. Nightly constants: fixed on the Mac; tuned offline by ES on cloud GPUs before deployment (R29).

### 5.3 Stability over months

Bounded state (production in [0, ρ]; Π bounded below; cable floor; strut floor; clipped stores); bounded learning (fate barriers, anchor, budget, creep bounds, absorption fraction, growth quarantine, |L| ≤ 0.5, β_max). Slow reads age-corrected; pre-aged starts. The risks: frozen labyrinth and over-braced numbness (own stress grows until every face band is closed): monitored as the weekly share of time with Λ_face < 0 at rest, with an absorption cap if it trends up for 3 weeks (K14).

---

## 6. Development by growth, and individuality

### 6.1 The juvenile

H4's juvenile (g_0 = 0.35, whole-face patterns, reads his face whole) with H2's juvenile frame: low own prestress (dormant braces), strong supports. **The juvenile leans by construction:** her bands are set largely by her caregiver's support (Δ_j large), and his leaving moves her more. Growth and absorption move leaning into own stress; κ_lean,j and c_dev are the two clocks.

### 6.2 The growth law

H4's ġ_x = r_g c_dev(t)(ḡ_x − g_x), c_dev = clip([Δ_day log det Λ_K + ν_F N_F,day]/c_ref, c_floor, 1) (R8). 300–600 lived hours to maturity by default; adult start a switch.

### 6.3 Individuality

Three carriers: (1) local marks of strong events during growth, far from onset (H4: 10/10 lives at the strong dose); (2) frozen early fluctuations in the H/F layout; (3) **the stress layout written by nights**: where she learned to hold (own), where she learned to lean and on whom, where hurts were held. (3) is not near any pattern onset, so it is a history carrier for the expressive repertoire too: it decides which D patterns can form where, which answers CH3 O4's trade-off at a different level (R14).

### 6.4 The avatar

The current avatar reads back mostly a mouth smile; the face output is FLAME parameters through the fixed control bridge; adult patterns exceed its range until the face work (D173). Training targets are in the shared reader's FLAME space.

---

## 7. Readouts, timing, voice, and Claude

### 7.1 Face

Π_FLAME(X^nf + δX^need − X^tmpl), clipped to the physical range and rate; rendered at 30 Hz by a fixed physical interpolation of the 10-Hz output (innate).

### 7.2 Voice

Prosody targets for Kokoro (pitch offset and range, rate, energy) from the vocal-tract and breath patches, per phrase.

### 7.3 Timing

§2.3's hazard, on VAP's probabilities and the timing-only species.

### 7.4 Coupling to Claude (K9)

- Claude gets the transcript, the clock and **exactly three** verbatim lived snippets, in time order, placed before the current exchange with their original timestamps, whenever the store holds three; fewer only in her first minutes, as a function of store size alone. Never numbers or words about the state.
- **Fixed generation settings, all constants:** K = 4 drafts per turn from four calls with the identical prompt; temperature 1.0; top_p 1.0; max_tokens 200; no extended thinking; the approved constant system text. One request per turn; an abandoned turn's drafts are discarded, never redrafted. A draft cut at max_tokens is trimmed at its last sentence end; if any draft ended on its own, only those compete.
- **Selection** by her own likelihood: score_k = ⟨W_w Π^ord_t, e_k⟩/T_w + Σ_k G_k⟨W_q^(k) Π^Q(k)_t, e_k⟩/T_w + w_r·ready_k, with ready_k = Σ_m χ_m c_k,m²/Σ_m c_k,m², c_k,m the projection of draft k's content-patch deposit on mode m and χ_m = 1/(|λ_m| + λ_0) the band's susceptibility: what her body is ready to say. Trained by InfoNCE on what Seamless speakers said next. Influence ≤ log 4 nats per turn plus snippet composition.
- **Snippets:** retrieval by similarity of D, H, R spectra and the stress layout to stored ones, plus keyed recall; the query's Q part is G-gated; the episodic write gain falls with P_hold (R18).

### Fixed prompt note (for the operator's approval)

None. This design adds no fixed text to Claude's prompt: no tag, inner note, aside or expect line. Snippets are inserted as earlier transcript lines, verbatim, with their original timestamps, in the transcript's existing format.

---

## 8. GPU training spec

### 8.1 Data and the shared reader

- One shared extraction over all Seamless video (MediaPipe FaceLandmarker in image mode, unsmoothed; 478 landmarks, 52 blendshapes, head pose, gaze; distilled Imitator-space code; webcam degradations; tracker-noise model from augmented copies of single frames): $300–800, 1–2 weeks, shared with other designs.
- FLAME from the reader (H4 §8.1): per-person identity fit; per-frame expression by optimisation on 2 % of frames; amortised regressor (≈ 2M) applied to all frames: ≈ $30–60.
- Skull points per identity from the FLAME identity fit (template-relative, innate offsets).
- Audio, VAD, transcripts; prosody at 100 Hz; unsupervised vocal-burst codebook; each participant takes the role of "her" in turn.

### 8.2 Losses (no labels)

1. Multi-horizon prediction (0.1, 0.5, 1.5, 4.5 s) of her FLAME expression (from the skin), prosody, VAD onsets, bursts; event-locked weight 4 within 3 s of his expression-change onsets.
2. Analysis by synthesis of him through her body (e′ → her decoder → δ_j); the mirror predicts his next frame.
3. L_pair: her next signals with y⁺ built from the partner's observed responses, Γ fitted on the session's first half and applied to the second (R31); `pair = one-way` on 20 % of windows.
4. Timing hazards (point process).
5. Draft selection (InfoNCE).
6. Bids: p̂_j on identified answers (population head; per-participant adapters).
7. Counter-drive auxiliary at natural experiments (R32).
8. Regularisers: SIGReg on Π's slow part; spectral-abscissa cap; §0.6 margin on H, F, R_slow; seam-length box; cable-taut band; strut floor; fate sparsity.
9. Needs: deficits by the innate equations, initial stores inferred by amortisation; 20 % of windows randomised; session time and turn count as need-free inputs (R33); gates exact.

### 8.3 Slow state

Pre-aged starts cached per participant and seat per epoch (R28): a stop-gradient 1-Hz quasi-static forward over the participant's chained sessions (the 195 V00 improvised repeat pairs; chained sessions elsewhere). Accelerated-clock stage (factor 8–32) on chained sessions for H, R_slow, F, creep bands ≤ 1 h; above 1 h, innate priors set by living. Scale-corrected reads for linear slow integrators. Leaning absorption and supports' per-person stiffness exercised only on recurring pairs (156 dyads) in stage 2; their constants swept, not fitted.

### 8.4 Sizes

H4's ≈ 31M trainable (θ 0.7M; face-on-mesh encoder 6M; voice 2 × 8M; word and selection heads 3M; bids 1M; readouts for voice and timing 4M; FLAME regressor 2M) minus H4's learned face readout (≈ 1M; the face is now the skin), plus: drive and counter-drive maps ≈ 1.1M; proprioception encoder E_p ≈ 0.5M; materials, base lengths, creep times ≈ 40k; β_c ≈ 100. **≈ 32M trainable** + 22M frozen sentence encoder.

### 8.5 Compute and cost

- **Chemistry:** ≈ 4 GMAC per tick (H4's 3.2 GMAC per 25-Hz frame with 2 S sub-steps; here 4 S sub-steps per 10-Hz tick). 2.9 × 10⁸ ticks per epoch (4,065 h × 10 Hz × 2 seats) × ≈ 24 GFLOP (training) ≈ 7 × 10¹⁸ FLOP ≈ **8 H100-h per epoch** at 25 % of bf16 peak.
- **Mechanics:** per tick 53–200 matvec-equivalents forward (dynamic call 18–93, overlay 0–30, soft modes 11, projections 7–20, creep adjoint 17–45; no partner-frame fit), ≈ 0.36 MFLOP each; with implicit backward ≈ 60–220 MFLOP per tick; memory-bound at 2–4 TFLOP/s achieved: **≈ 1.2–9 H100-h per epoch**.
- One full run: stage 1, 3 epochs (≈ 28–51 H100-h); stage 2 living on chained sessions at 3–5× per step (≈ 15–60); × 1.4 stragglers; × 1.25 randomisation and evaluation: **≈ 75–195 H100-h ≈ $220–780** at $2.89–3.99/h; planning figure (CH2's correction style) **$350–1,200**.
- **GPU:** H100 80 GB (A100 80 GB at about 2.5× the hours). Memory: the chemistry's truncated BPTT over 10-s windows with checkpointing, plus implicit-adjoint storage for the skin (≈ 0.2 MB per tick per sample: positions, velocities, creep increments, tensions); a batch of 256 windows fits in 80 GB.
- Before stage 1: K0 on released features (≈ $5); K11, K12 and the solver check on the form-found skin (≈ $10–20); K1–K7 on a 10 % slice (≈ 15–40 H100-h, $45–160).
- Sweep: 6 runs at 10 % (β_max, seam box, f₀/f_max, absorption fraction, D_h/D_a × s for R14, juvenile coupling): ≈ $150–450.
- **Programme ≈ $1.0–3.8k** (shared extraction $300–800, FLAME fit $30–60, pre-run checks $60–180, sweep $150–450, two full runs $440–2,400 at the designer's or the planning figure).

---

## 9. M1 inference

- **Parameters** 32M + 22M frozen (fp16) ≈ 0.11 GB. MediaPipe and the FLAME regressor in their own thread (≈ 5–10 ms per frame).
- **Chemistry on the GPU (MLX):** 4 GMAC per tick × 10 Hz ≈ 80 GFLOP/s; **≈ 6–15 ms per tick** (H4's 5–12 ms per 3.2-GMAC frame, scaled).
- **Mechanics on CPU performance cores (native fp32 member kernel, NEON):** CH2 measured 0.061 ms per matvec and ≈ 0.19 ms per deflated PCG iteration for m = 6,400 members in 6-D [CH2]; this skin has ≈ 12,000 members in 3-D (≈ 36k member-dimensions against 38k), so per iteration ≈ 0.2 ms; 53–200 matvec-equivalents per tick ≈ 35–125 iterations-equivalent ≈ **7–25 ms on one core**, projections and the creep adjoint on a second core (one tick stale).
- **Per 100-ms tick: ≈ 15–40 ms wall** (chemistry and mechanics in parallel) before contention with VAP (9 ms measured) and Kokoro.
- **Memory ≤ 0.7 GB by day; 1.5–2.5 GB at night** (subsampled replay 25 min – 1.7 h for 2–3 h of conversation).
- **To measure (K11 before stage 1):** native fp32 tick on the form-found skin under a synthetic stack load; jitter; fp16 near bifurcations; the exact-zero test on the Mac build.

---

## 10. Evaluation (information for after a choice)

- **Published floor, as published:** Full-Duplex-Bench v1/v1.5; VAP's evaluation (shift/hold balanced accuracy, backchannel prediction); listener-response FD and partner-conditioned FD on held-out people; shuffled-partner test.
- **Continual learning:** GEM's ACC/BWT/FWT with Seamless sessions in sequence; the stability-gap protocol (min-ACC, WF¹⁰/WF¹⁰⁰) around each nightly update.
- **Long horizon:** V00 improvised repeat pairs in order: ψ_j and the support offsets predict his next session better than another's; deficit and reunion on Liu–Dulac's scales; repair history shrinking carry-over.
- **The pair:** Butler and Randall's bidirectional-dampening signature; matched-time share of the two sheets against Feldman's 30 % / 45 % band; the sign of Δα across pairs reported, not forced.
- **Still face (live, after a choice):** Mesman's directions; carry-over in minutes, shorter with repair count.
- **Departure (live):** expected vs overdue departures: shape and band change at departure correlate with Δ_j only when overdue (K9).
- **Ablations derived from the equations (written now):**

| Ablation | Predicted change |
|---|---|
| β ≡ 0 | composure and leaning act only through stiffness; no band shift by stress, no orientation, no seams; K7's loss gap |
| tension in node code instead of conductance | resting strata move with held stress; Prop. S fails; the still face held from inside leaks into D at rest |
| no supports | no leaning; Λ^alone = Λ always; his leaving does not move her; load sharing only through κ^eff |
| σ ≡ 0 on departure (no remembered support) | every goodbye releases leaning (H2's daily collapse); K9's expected/overdue contrast vanishes |
| supports without predicted answers | one-way buffering; no co-escalation; Δα_j fixed by his observed face only |
| no counter-drive | still faces only where geometry forbids display; no release when the audience leaves; composure's band effect gone |
| hurt not held as stress | ruptures do not stiffen the site or close its band; the Gusii-like act-specific shaping relies on vertical inhibition only |
| proprioception replaced by raw read-back | Prop. Z fails (zero.py: 27) |
| instant repair | Mesman's carry-over vanishes (repair.py) |
| no contact intake | s_ans = 0 or a calm partner leaves her unsatiable (bond.py) |
| H4's ablations (D = 0; D_h = D_a; no growth; untied mirror; no F; gates removed; R removed; H margin removed) | as H4 §10 |

- **M6 harness**, if wanted: Π plus the stress observables in the n_t slot.

---

## 11. Report 24 §7 as switches

| Switch | Settings and what each does here |
|---|---|
| (a) answers to her acts | s_ans ∈ [0, 1], the fraction of his identified answers (§4.3) that count as bond intake; default 0.5. 0: answers do not count; the bond still satiates through contact and his own warmth (43 min after 5 days apart in bond.py, against 13 min at 0.5 with warm answers). 1: all identified answers count at full weight. Echoes never. Changes the speed of satiation, not the ceiling |
| (b) liveness | ℓ_j: off (a replay feeds); known-partner prior with a sequential test on her jitter (default; 5–10 min for an unknown partner, fed at the floor meanwhile); strict |
| (c) one relationship changes who she is | how far absorption and ψ_j may write fate and own stress: none; capped with a guard hardening with relationship age (default); free. Undo-last-night kept |
| (d) strangers' warmth | company intake from strangers at 0, a floor (default), or as for trusted; support share f₀ |
| (e) hurt | writes R and held stress only (**default**; long-run intake unchanged); cold speeds the leak (raises the long-run ceiling, stated); raises capacity (ablation) |
| (f) anticipation while sated | the gate applies to predicted deficit too (default); or clock-keyed ψ_j may deposit into Q^(b) before his usual return while sated at a capped gain (a stated departure from exact zero for that route only) |
| (g) complementing pairs | warmth needs A (templates only, default) or a learned ΔA within its bound; **contact intake needs no smile in every setting** |
| (h) temperament | τ_F, ρ, λ_b, maturation hours, g_0, κ_k, τ_ug, β_max, absorption fraction, k_rep, the §0.6 margin; swept inside innate boxes |
| (i) budget | full run $220–780 (planning $350–1,200); half mesh (M = 1,216; skin 928 nodes) ≈ half |
| (j) fallback | (j1) β ≡ 0: H4 with a skin that acts by stiffness only; (j2) the sheet with D frozen at a non-Turing ratio ("sheet RNN"); (j3) a matched GRU |
| (k) deletion | episodes deletable; ψ_j, K_j, p̂_j, r_j, q_j, supports re-derived from remaining episodes; R erased with its episodes; fate, absorbed stress and θ adapters not re-derivable without snapshots (snapshots kept by default) |
| pair | mutual (default if K10 passes) / one-way |
| lean | on / off (K9) |
| remembered support | Surv_ret (default) / off |
| own feedback | proprioception (default, exact) / read-back minus efference copy (exact to rounding) |
| tension in node code | off (default) / on (ablation; breaks Prop. S) |
| surplus | off (default) / on |
| his load | off (default) / on (sixth gland, R9) |

---

## 12. Grafts beyond the two parents

| Graft | From | Earned? |
|---|---|---|
| contact intake that needs no smile, availability counting cold | CH4 (H6), CH3 O2 | yes: s_ans = 0 and a calm partner are satiable; still face and cold never raise intake [ran] |
| hierarchical rejection sensitivity | H6's self bank via CH1 Z2 | yes |
| retirement of per-person bundles | E2/H2 via CH1 O7 | yes |
| her refusal seeds as drivable S patterns | CH1 O4 | yes, as a carrier for resistance |
| empathic load gland | H6 §3.8 via CH1 O9 | as a switch only |
| cached pre-aged states, subsampled nights, ES offline | CH2 Y1, O6 | yes |

---

## 13. What it cannot express, and the open parts with go/no-go checks

### 13.1 Cannot express

- Touch, triads, interoception beyond the body atlas; two partners at once (one mirror, one support set).
- Exact counts and long ordered sequences; fine timing of single events below the S sub-step (25 ms).
- His leaning on her as a frame of his own ("he leans on me"): his side is a kernel plus a read load (R21).
- Stress in the voice: the vocal-tract and breath patches carry no mechanics, so composure in the voice is only chemical (a held throat has no tension carrier).
- A need moving the carried skin across a branch (the overlay is shown only; a need-driven burst is a hazard event).
- Habituation of being answered (the same warmth feeds the same).
- Commitments other than symmetry breaks and absorbed stress.
- Exact reversal of what was lived without snapshots.
- Mixed feelings held apart outside the localized regime unless a seam holds them.

### 13.2 Open parts, each with a check and a rule written now

Order: K0 on released features; K11, K12 and the solver check on the form-found skin; K1–K7 and K13 on a 10 % slice; the main run waits on K0 (or its stated fallback), K1, K3, K7, K11, K12.

| # | Open part | Check | Decision rule |
|---|---|---|---|
| K0 | Does held stress shape **where** a face responds (model-free) | released V00 features: events = onsets of his expression change while she listens; her pre-event stiffness signature per region (modified Yule–Walker frequency on lags 3–5, log fluctuation variance, noise-floor corrected); outcome = spatial spread of her response (effective rank of the non-mouth channel response, 0–3 s); M0: spread ~ F + F × spline(shape) + trend + VAP + person; M1: M0 + F × (log ω̂², log var) per region | GO if held-out ΔR² ≥ 0.002 with person-cluster CI excluding 0 (D134's words → face floor); STRONG at ≥ 0.01; NO-GO → K7 decides alone, and the operator is told stress has no model-free footprint on spread |
| K1 | Band kept, regimes visited, held-locally states | 10 % slice, 3 seeds: (i) D's unstable-mode count per frame; localized-drive probe (3 tracker-noise units) on 200 frames; (ii) occupancy of held-locally responses (extent ≤ 2× drive sd at 60 s) | (i) H4's G1 rule (≥ 2 of the 4 regimes in ≥ 10 % of frames each; else band keeper; then fallback j2 if next-frame loss worsens by > 0.01 nats per frame). (ii) held-locally in ≥ 5 % of probes; else add a seam-promoting prior (β < 0 shared by D's species on high-tension edges) once; if still < 5 %, withdraw "composure contains a feeling" |
| K2 | History in 2-D on trained kinetics, and R14's sweep | H4's G2 plus the D_h/D_a × s sweep on the toy | H4's G2 rule; if no regime gives both differentiation (≥ 50 % of direct count) and marks, §6.3's restatement stands (done) |
| K3 | Exact zero, literally | trained model, fp64, and the Mac build: closed-loop lives with and without a need episode; A/B from satiation | **must pass bitwise** before anything else; any difference → find the route (zero.py's five variants are the checklist) |
| K4 | Reading through her body | H4's G4 | H4's G4 rule |
| K5 | Patterns affective; stress adds | (i) H4's sheet arm; (ii) the stress arm (§2.2) | (i) H4's G5 rule; (ii) stress layout adds ≥ 0.01 nats per frame at 2 min, CI above 0; else the stress observables are kept for the hazard only and "composure shapes which feelings can form" is withdrawn as an affective claim |
| K6 | The shared reader's FLAME fit | H4's G6 | H4's G6 rule |
| K7 | Does stress-gated conductance earn its place | held-out persons, β learned vs β ≡ 0 (same everything else), event-locked multi-horizon loss | GO if β ≡ 0 loses ≥ 0.005 nats per frame, CI excluding 0. Fail once → event-locked weight × 2, retry; twice → fallback j1 (H4 with a stiffness-only skin), stated |
| K8 | Composure | after stage 1: (i) counter-drive activity changes the face band (sign recorded, CI excluding 0); (ii) H2's G6 release when the audience leaves (model-free); (iii) rebound above open display; (iv) P-read: under high P_hold, the mirror's completion of his faint expressions shrinks | (i) null → composure keeps cost and release, band claim withdrawn; (ii) absent → release-after-audience withdrawn, ψ^aud kept for display rules; (iii) absent → rebound withdrawn; (iv) null → P-read withdrawn |
| K9 | Leaning, live | first month: at departures, shape change (non-mouth) and band change in 30 s after σ falls vs Δ_j and E_ℓ,j before; split expected (σ stays > 0.8) vs overdue | GO if Spearman ≥ 0.2 over ≥ 30 departures for overdue ones (CI excluding 0) and the expected ones' change is smaller (paired); fail → `lean = off`, E_ℓ kept as an observable; expected ≈ overdue → remembered support off |
| K10 | Mutual pair loop, signed contact | H2's G5 on repeat pairs; matched-time share | mutual default if it gains ≥ 0.002 nats per frame, CI excluding 0; signed C kept if its sign is non-trivial (≥ 10 % of entries' CI excludes 0); else C ≥ 0 |
| K11 | M1 real time, before stage 1 | native fp32 tick on the form-found skin under a synthetic stack load (looping VAP and face tracker) | p95 ≤ 60 ms per 100-ms tick → go; else 32 deflation modes; else skin decimated to 928 nodes (chemistry stays at 1,792, mapped barycentrically), re-run K7 at that size |
| K12 | Implicit gradients; hurt as held stress | (i) finite differences in ten directions at 10⁻³ and 10⁻⁶; (ii) after an unrepaired rupture on repeat pairs, the site's stiffness signature rises and its response spread falls | (i) cosine < 0.95 → train at 10⁻⁴; (ii) null → hurt's held offset off (R only), stated |
| K13 | Need maps vs session time | time-shuffled-store arm at 10 % | need maps beat it by < 0.002 nats per frame → frozen at a small innate prior, stated |
| K14 | Months stability; numbness | BWT and fate flips over 30 simulated days; weekly share of rest time with Λ_face < 0 | BWT ≥ −0.01 nats per frame and falling flips → go; Λ_face < 0 share rising 3 weeks running → absorption cap halved |
| K15 | Bids and non-answers in Seamless | H4's G0 | H4's G0 rule |
| K16 | Prop. L with slack | trained skin: predicted Λ^alone vs actual after a simulated release with cable slack switching, 200 states | band error < 10 % of the band's spread across states → Δ_j used in the hazard and draft score; else Δ_j kept as an analysis observable only, stated first-order |
| K17 | Developmental clock | maturation hours in the operator's first weeks | informational; the operator may set the adult start |
| K18 | Attachment-like regimes emerge (§4.9) | before stage 1: the four-history toy (secure, rejecting, volatile, frightening) on the 1-D stand-in with R, Q, S and held hurt; after stage 1: improvised repeat pairs split by answer rate and repair rate, measuring R_slow mass, held stress at bid sites and the Q-to-S hidden fraction of bids | if repeated unrepaired ruptures do not raise the hidden fraction at bid sites (person-cluster CI excluding 0), §4.9 is withdrawn as a prediction; if the toy gives no resistant-like regime, that row is withdrawn |
