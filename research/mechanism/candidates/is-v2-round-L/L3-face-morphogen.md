# L3: Face Morphogen, third form. A growing, compartmented sheet whose patterns are her feelings (IS-v2 round L; parent H4; field: developmental biology, reaction–diffusion)

Designer L3, written 2026-12-01. A full rewrite of H4 (candidates/is-v2-round-H/H4-face-morphogen.md) answering its critics CH1 (affective science, the dyad) and CH3 (mathematics of the operation, numerical re-checks).

**Binding, read in full:** round-L 00-brief.md and the chain it points to (round K, I, H and E 00-brief.md; round-E pre-s7-fixes.md with its addendum, the shared answer set); problem-internal-state-v2.md (all operator decisions; the sixth governs tone); brief.md Principles; constraints.md as annotated; round-A 00-designer-brief.md (ten items, Addendum 2) and 00-primitive-addendum.md (§0 first); candidates.md rounds E–H with their shared findings; report.md Report 30. Parent and both critiques in full. Grafts looked at: round-I Ix2-coded-face.md (and CI2's section on it). Round K's Kx1-leaning-sheet.md is not present in the repository at this writing, so nothing is taken from it.

**Numerical checks** were run by me with numpy 2.5.3 / scipy 1.18.1 in /tmp/claude-0/-home-user-affect/66fc132b-d639-5649-8220-f16715d5f728/scratchpad/l3/ (never in the repository): modes.py (E1), zero.py (E2), repair.py (E3), ceiling.py (E4), rd2d.py, window.py, window2.py, window3.py (E5, 2-D), histdiff.py (E6, 2-D), contact.py (E7), attach.py (E8). They are toy media and toy kinetics with hand-set parameters, stated where quoted; they test what the operation can and cannot do. The trained sheet is tested by the go/no-go checks in §13, whose rules are written now. Citations from memory are marked [mem].

**What changed from H4, in one paragraph.** Exact zero is now **structural**: the reaction is typed, so the network that produces every ordinary species has no input coordinate for a gated species (there is no weight to mask), and every gated route uses a select, not a multiply, so not even an infinity or NaN in a residue can cross it; my check shows a shared reaction that reads the gated block breaks the A/B identity (max readout difference 1.89) and the typed one is bitwise equal. Repair is a **dose**: mass-action annihilation between a repair species deposited in proportion to the warm exchange's size and duration (scaled by trust) and the hurt, so after a two-minute still face the hurt outlives the first warm answers by 2.4–4.6 minutes, shorter with trust, where H4's instant erase gave zero. A rupture now lands in **three places**: the act's motor site, the felt site (breath and visceral patches) and the topic's place on the content patch. A **cold answer counts as unavailability**, capped at the absence rate (long-run intake: warm–cold now equals warm–leaving, 0.421 against 0.421). A calm, attentive, unsmiling partner now **satiates her** through a presence term, which also keeps the bond satiable at s_ans = 0. The sheet gets **compartments**: committed fate lowers the coupling across fate boundaries, which widens the mood window in which a feeling stays where it landed from about one setting (s ≈ 0.21) to the whole range 0.21–0.26 in my 2-D check (about five times wider), so mixed feelings held apart become a developmental achievement. History and differentiation now **meet in one expressive pattern**: a slow, far-from-onset fate layer pins a near-onset expressive layer, which in 2-D grows to 17–19 spots (direct adult 18–20) and still carries a lived event at its site in 4/4 lives against 1/4 undriven. Contact is **signed** (inverse linkage and escalation become expressible; diffusive contact can do neither). Development gets a maturation floor and the growing-domain dilution term; expected absences leak less than unexpected ones; rejection sensitivity becomes hierarchical; orphaned deficits retire; habituation is stated. The mislabelled figure is corrected (40 unstable modes at g = 0.25; 76 at g = 0.35).

**The ten required items:** 1 state §1; 2 emotion §2; 3 reading him §3; 4 needs §4; 5 learning by living §5 (development and months §6); 6 outputs and Claude §7 (fixed prompt note §7.5, fixed generation settings §7.3, exactly three snippets §7.4); 7 GPU training §8; 8 M1 inference §9; 9 evaluation §10; 10 cannot express and the open parts with go/no-go checks and decision rules §13. Switches §11, grafts §12.

---

## §A. Every objection, numbered, with the response

Each line is a change (C) or a reason to keep (K). "Where" points to this file.

### A.1 CH3 (mathematics of the operation)

| # | CH3 item | Response | Where |
|---|---|---|---|
| R1 | **O1. Prop. Z needs the shared reaction not to read the gated species; left open.** | **C, structurally.** The reaction is typed by a read graph over strata. Ordinary species are produced by Ψ_O(u_O, z), whose input vector contains no gated or need coordinate at all (a separate network, not a masked column). Each seek block is produced by its own Ψ_Q,k(u_O, u_Q,k, z) times ω(m_k), so it can self-activate and hold a pattern while open. Every route out of Q_k and n_k is a select sel(G_k, x, 0), not G_k·x. Check E2 (zero.py, fp64, 1-D, M = 120, random MLPs): shared reaction reading Q, A/B (residue kept vs zeroed at satiation) differ, max readout difference 1.89, ordinary state 0.13; typed reaction, **bitwise equal** for 2,000 steps after satiation. 0·∞ = NaN in IEEE arithmetic, sel(0, ∞, 0) = 0: the multiply form was exact only while residues stay finite. | §0.3, §4.2 |
| R2 | **O2. A cold but present partner stops her missing him.** | **C.** u_j = fraction of her bids in the last 2 min classed cold (3) **or** attending-not-answering (4); a_j = present_j(1 − u_j); the leak stays capped at the absence rate. Check E4 (ceiling.py; my parameters §B): warm–cold 0.400 → **0.421** per day, equal to warm–still face and warm–leaving (0.421); steady warm 0.400. Loneliness in a cold partner's company is now expressible. | §4.4 |
| R3 | **O3. Local holding only in a narrow mood window (s ≈ 0.215–0.225, ~8 % of the range).** | **C, by CH3's repair (a), in a stronger form.** Committed fate makes compartments: the coupling across a fate boundary falls to w_b. Check E5 (2-D, 96², L = 12, H4's medium): on a uniform sheet a strong local feeling is held where it landed at t = 1,000 only at s ≈ 0.21 (0.205 invades by t = 1,000; 0.215–0.22 drift to extent 4.4–5.3; ≥ 0.225 decays). With fate boundaries at w_b = 0.05 it is held inside its own compartment (extent 3.0, ≥ 82 % of the deviation inside) for **every s from 0.21 to 0.26** (0.28 held at t = 400, gone by 1,000; 0.30 decays); 0.20 leaks slowly; ≤ 0.19 invades. Weaker boundaries (w_b = 0.3) still hold it at 0.23 and 0.25 but let it invade at 0.21. The boundaries make no pattern of their own (undriven range 0.000). CH3's G1 criterion is adopted as G1(b). | §0.3, §2.1, §6.3 |
| R4 | **O4. History and differentiation land in different strata; the grown adult is a stretched juvenile.** | **C.** CH3's sweep asked for one regime doing both; I make two layers do it together by **pinning**: the expressive layer D sits near onset (it differentiates), the fate layer F sits far from onset (it keeps marks), and F enters D's production through the node code. Check E6 (2-D, 96², L 3 → 12 in T_g = 400; F at D_h/D_a = 100, D at 11; coupling c = 0.05 of F's activator excess into D's basal production): grown D has **17–19 spots** (uncoupled direct adult 18–20; uncoupled grown 15–18), and a lived event (deposited into F during growth) leaves a D spot within 0.06 of its site in **4/4 lives against 1/4 undriven** (chance with ~18 spots ≈ 20 %). Uncoupled, D carries no trace (0/4 beyond chance). So §6.3's reading is restated: the expressive repertoire differentiates by size and is **placed** by lived history through fate. | §0.6, §6.4 |
| R5 | **O5a. "g = 0.35: 40 unstable modes" mislabelled.** | **C.** Check E1 (modes.py, 128², D_a = 0.02, D_h = 2): 40 unstable modes at L = 3 (g = **0.25**), 76 at L = 4.2 (g = 0.35), 574 at L = 12 on the grid (564 in the continuum). Threshold 8.94 confirmed (0 modes at ratio 8.9, many at 9.0). | §0.7 |
| R6 | **O5b. Metric-only growth omits dilution.** | **C.** The growing-domain term is written in: R ← R − d_g (ġ/g) u with d_g = 2 on surfaces (Crampin–Maini [mem]). With the developmental clock's ġ/g ≤ 1/(300 h) the term is ≤ 10⁻⁵ of a 1-s decay; it is kept exactly, not bounded away. | §0.3 |
| R7 | **O5c. The keyed store's key must never include the Q part of the query.** | **C.** Typed: the key is built from ordinary strata spectra and content only; Q is not in its input. | §2.4 |
| R8 | CH3's "cannot express" list: counts, sub-30-ms timing, two partners, touch, interoception, commitments only as symmetry breaks, fate not re-derivable | **K**, stated in §13.1; the three items repaired here (cold company, narrow window, history in the expressive repertoire) are removed from it | §13.1 |
| R9 | Next deeper step: block mask and G3 on the full reaction; 2-D sweeps; G1, G2 on the slice | **C**: typed reaction (R1) with G3 on the full trained reaction and on the Mac build; E5 and E6 done in 2-D; G1(b), G2′ rewritten around them | §13 |

### A.2 CH1 (affective science, the dyad)

| # | CH1 item | Response | Where |
|---|---|---|---|
| R10 | **O1 / Z4. Repair annihilates hurt at once; Mesman's negative carry-over is lost.** | **C.** Repair deposits a repair species at rate k_p·w(t)·(1 + κ q_j), w the warm exchange's size (its projection on A above his rest, in range units) for as long as it lasts; it annihilates hurt by mass action k_a·h·p. Check E3 (repair.py; parameters §B): after a 2-min still face with a bid every 10 s, at a sustained warm reunion the motor-site hurt falls below 20 % of its reunion level after **4.6 / 3.3 / 2.4 min** for trust q = 0.2 / 0.5 / 0.9; one 3-s warm answer removes 3 %; H4's form, 0 min. Positive evidence returns at once (intake reads his warmth directly), negative stays for minutes: Mesman's pattern with a number in it, shrinking with repair history. | §4.6 |
| R11 | **O2. Hurt only at the motor site; the felt part has no place.** | **C.** A rupture deposits at three sites: the act's motor site (act-specific, repaired only by a warm exchange of that act class), the **felt site** (breath and visceral patches; decays by its own kinetics, shortened, not annihilated, by any warmth: E3 gives 6.0 / 4.7 / 3.7 min), and the bid's topic position on the **content patch** (for utterance bids). | §4.6 |
| R12 | **O3 / Z5. Contact is diffusive: no inverse linkage, no co-escalation, risk of hypersynchrony.** | **C.** Contact is a learned **signed** species-to-species matrix with a self term. Check E7 (contact.py; two damped activator–inhibitor modes, independent noise): diffusive contact gives only positive correlation, rising with gain (+0.19, +0.54, +0.77 at gains 0.1, 0.4, 1.0, matched share 0.21 → 0.39, toward hypersynchrony) and **can never destabilise** (max Re eig −0.150 at every gain); a signed inverse term gives correlation −0.60 (Timmons's inverse linkage); a signed excitatory term escalates past gain 0.3 (max Re eig +0.05 at 0.4: Butler and Randall's morphogenic pattern), bounded in the full sheet by production saturation. Matched share against Feldman's 30 % / 45 % band is an evaluation (G13). | §3.4 |
| R13 | **O4. Attachment-like regimes asserted, not checked; G12 informational.** | **C.** Four-history toy run (E8, attach.py; one bid site; R kinetics, dose repair, vertical inhibition; parameters §B): hidden fraction (bid formed in Q, not shown on S) 0.03 secure, **0.82** rejecting (flat: day-to-day CV 0.01), **0.54** volatile with **CV 0.64** (bids shown on some days, hidden on others), **0.80** frightening (rare strong coldness) at trust 0.60: knowing says "often answered", the site holds the hurt. G12 becomes a rule. Resistance (approach with refusal) gets a carrier: R may drive N_0's refusal seeds at the site, learned, not wired. | §4.9, §13 |
| R14 | **O5 / Z2. Rejection sensitivity per person only.** | **C.** Hierarchical: p̂_j(cold) = (n_j p_j + n_0 p_self)/(n_j + n_0), p_self learned slowly over all partners; a rebuffed agent meets a stranger already guarded, a responsive new partner overrides it with evidence. | §4.7 |
| R15 | **O6 / Z3. Expected absences leak at the full rate.** | **C.** Object constancy: while he is absent, the leak is multiplied by λ_j(t) = 1 − c_obj q_j S_ret,j(t), S_ret his learned probability of not yet being overdue. E4: with c_obj = 0.5, q = 0.9, an announced 3-day trip leaves the deficit at 0.68 against 0.86 for an unexpected one; long-run intake falls (0.248 against 0.400 per day), never rises. | §4.4 |
| R16 | **O7. Grief ends only by ungrafting; d_j stays orphaned.** | **C.** Retirement: when γ_ψ,j < γ_floor and j has relieved nothing for T_ret (temperament, months), d_j is retired; its gland share returns to the company bond. Return of j re-opens it from the population prior. | §4.8 |
| R17 | **O8. No maturation floor.** | **C.** c_dev ≥ c_floor: a life with no contingency matures, late (default ≤ 3× the ordinary 300–600 h) and with fewer committed compartments. | §6.2 |
| R18 | **O9. No caregiving.** | **C as a switch, default off.** A sixth gland, empathic load, reads distress-like patterns of the mirror D′ through innate N_0 seeds, flat-bottomed and gated like the others. Off by default because it is a new innate body variable whose dead zone is the operator's choice (Principle 6 still holds: satiable, exact zero). | §4.10, §11 |
| R19 | **Z1. Exact zero through her own reafference.** | **K, stated precisely** (CH1 judged H4 honest here). Proposition Z is against a twin zeroed at the satiation step, so what she did while seeking is the same history in both twins; it is memory of an act. G3's second clause bounds its effect on the face (< 1 reader-noise SD within 10 s). The efference-copy form (her read-back minus the predicted display of Q terms, so seeking never reaches D at all) is a switch, with its cost stated: then need cannot colour memory through her own acts. | §4.2, §11 |
| R20 | **Habituation unstated.** | **C.** Ordinary deposits from the mirror into D are prediction residuals of the per-node adapters plus a floor (e′ − (1 − h_0)ê′), so a repeated warm signal moves her less; intake reads e′ raw, so satiation does not habituate. | §5.1 |
| R21 | **"Contact only pulls the sheets together"** (Report 30) | = R12 | §3.4 |

### A.3 Shared findings binding from rounds E–K

| # | Finding | Response | Where |
|---|---|---|---|
| R22 | s_ans = 0 must not make the bond unsatiable (round H, CH4) | **C.** Presence contact c_pres·att_j(1 − cold_j) is his own state, not an answer, so it counts whatever s_ans. E4: s_ans = 0 with c_pres = 0.2 satiates in 63 min (0.5: 28; 1: 18), long-run intake identical (0.399): s_ans sets speed, not ceiling. H4 as written at s_ans = 0: intake 0, never satiates. | §4.5 |
| R23 | Contact satiation must not require smiling (switch (g)) | **C**, same term: a calm, attentive, unsmiling partner: intake 0 with c_pres = 0 (H4), 0.380 per day at 0.1 (not satiated within the 2 h), 0.399 with satiation after 63 min at 0.2 (default). | §4.5 |
| R24 | A still face must not raise long-run intake | **K**: leak capped at the absence rate; E4 0.421 = 0.421 | §4.4 |
| R25 | Nothing stored in core memory may carry the need | **C** = R1, R7: no stored or carried variable has a Q or n input; adapters' inputs exclude n, Q, d by type | §4.2 |
| R26 | No loss term on a sated need's zero target | **C.** Losses on Q readouts are multiplied by G_k (masked when sated); the bond gland has no learned part | §8.2 |
| R27 | Exactly three snippets, never "up to" | **C.** None until the store holds three; from then on always exactly three. The count depends on the store's age only | §7.4 |
| R28 | Echo exclusion from day one | **K**: the echo mask (same channel, ≤ 1.5 s) is innate and hard, not learned | §4.3 |
| R29 | No hand-written draft penalties or behaviour floors | **K**: draft choice is her likelihood only; the maturation floor (R17) acts on growth, not on choices | §7.3 |
| R30 | Repeated rejection must not hurt less; the still face counts | **K/C**: expectation lowers the threshold, stake sets size; hierarchical (R14); still face is class (4) | §4.7 |
| R31 | Fixed prompt note; fixed generation settings | **K**: no fixed text; all settings constant | §7 |
| R32 | Absolute units, scale-corrected slow reads, pre-aged starts, shared reader, checks before the main run | **K**, carried; costs of pre-aging stated (+8 %) | §8, §13 |
| R33 | Need maps cannot be learned from Seamless (CH2, Report 30); bond weakly identified in 30-min pairs (CI2 T3) | **C.** G9 compares with a time-shuffled arm and a drain-off arm of equal capacity; if no gain, need gains freeze at an innate prior | §13 |
| R34 | Rejection sensitivity as a trait; expected vs unexpected separation; repair as a dose; escalation (Report 30 shared) | **C** = R14, R15, R10, R12 | §4 |

---

## §B. Re-checked and new results (parameters stated)

| # | Claim | Check | Result |
|---|---|---|---|
| E1 | H4 §0.7 "g = 0.35: 40 vs 564 unstable modes" | modes.py: saturated GM, a′ = D_a∇²a + ρa²/(h(1 + s a²)) − a + b, h′ = D_h∇²h + a² − νh, ρ = 1, ν = 1.5, b = 0.01, s = 0; 128² Neumann grid, D_a = 0.02, D_h = 2 | 40 at L = 3 (g = 0.25); 76 at L = 4.2 (g = 0.35); 574 at L = 12 (grid), 564 (continuum). **Corrected label: g = 0.25.** Threshold: 0 unstable modes at D_h/D_a = 8.9, many at 9.0 |
| E2 | Exact zero with a learned shared reaction | zero.py: 1-D, M = 120, τ = 0.05, 4 ordinary + 2 seek species, random tanh-sigmoid MLPs (width 32); satiation at step 2,000; run A keeps residues, run B zeroes n and Q at satiation | shared reaction reading Q: A ≠ B (readout max diff 1.89, ordinary state 0.13); typed reaction: **bitwise equal** (readout and every ordinary species) for 2,000 steps after; 0·[∞, NaN] = [NaN, NaN], sel = [0, 0] |
| E3 | Repair as a dose | repair.py: dt = 0.1 s; still face 120 s, a bid every 10 s (motor deposit 0.15(1 − h), felt 0.10(1 − h_v)); reunion warm w = 0.6; k_p = 0.004, κ = 2, k_a = 0.15, repair decay 60 s, motor hurt decay 4 h, felt decay 600 s, felt speed-up by warmth w(1 + κq)/300 s | time to < 20 % of reunion level, motor site: 4.6 / 3.3 / 2.4 min (q = 0.2 / 0.5 / 0.9); felt site 6.0 / 4.7 / 3.7 min; instant erase (H4) 0 min; one 3-s warm answer: −3 %; no warmth for 30 min: 0.761 of 0.855 left |
| E4 | Long-run intake and satiation | ceiling.py: dt = 1 min; τ_dep = 1.6 d, δ = 0.09, η = 1.9 per h (1 h of I = 0.5 relieves ≈ 0.95); 2 h together a day, 10-min alternating blocks; averaged over days 10–60 | intake per day: steady warm 0.400; warm–cold 0.400 (H4) → **0.421** (cold counted), = warm–still 0.421 = warm–leaving 0.421. Calm unsmiling attentive partner: 0 (c_pres = 0), 0.380 (0.1), 0.399 and satiated after 63 min (0.2). Responsive partner, c_pres = 0.2: satiated after 63 / 28 / 18 min at s_ans = 0 / 0.5 / 1, intake 0.399 each; H4 at s_ans = 0: 0. Object constancy (c_obj = 0.5, q = 0.9): 0.248 per day; 3-day trip, deficit 0.676 against 0.861 |
| E5 | Mood window for local holding, uniform vs compartmented | window2.py, window3.py: 96², L = 12, D_a = 0.02, D_h = 0.6, mood s swept; drive 3·exp(−r²/0.18) at the centre for t < 10; deviation from the undriven twin; extent = farthest node above 20 % of the peak deviation (sheet half-diagonal 8.5); compartments: 9 Voronoi cells (seed 1), edge weights across cell boundaries × w_b, sparse implicit solve | uniform, t = 1,000: s ≤ 0.205 invades (8.4); **0.21 held** (2.3); 0.215, 0.22 drift (5.3, 4.4); ≥ 0.225 decays. Compartmented (w_b = 0.05): ≤ 0.19 invades; 0.20 slow leak (4.8 at t = 1,000); **0.21–0.24 held in own cell** (extent 3.0, 82–86 % of deviation inside); undriven range 0.000 at every s |
| E5′ | Upper edge; weaker boundaries | window3.py, s = 0.25–0.30 at w_b = 0.05; s = 0.19–0.25 at w_b = 0.3 | w_b = 0.05: 0.25 and 0.26 held (a spot of extent 1.8, 88 % inside its cell) to t = 1,000; 0.28 held at t = 400, decayed by 1,000; 0.30 decays. So the window is 0.21–0.26 against ≈ 0.21 alone on the uniform sheet. w_b = 0.3: 0.19 and 0.21 invade by t = 1,000; 0.23 and 0.25 held (extent 2.1–2.2, 69–71 % inside). Weak boundaries move the lower edge up; strong ones widen both ways. Undriven range 0.000 throughout |
| E6 | History and differentiation in one expressive layer | histdiff.py: 96², L 3 → 12 exponentially over T_g = 400, then 800 time units; F: D_a = 0.02, D_h = 2 (ratio 100); D: D_a = 0.08, D_h = 0.88 (ratio 11); D's basal production + c·(a_F − median a_F)₊; event 1.5·exp(−((x/L − 0.3)² + (y/L − 0.3)²)/(2·0.03²)) into F for t ∈ [150, 350); initial noise 1 %; 4 seeds grown, 2 direct | c = 0.05: D grown 17, 17, 17, 18 (driven), 18, 18, 19, 18 (undriven); D spot within 0.06 of the site in **4/4** driven (0.021, 0.025, 0.035, 0.007) vs 1/4 undriven; F 4/4 vs 0/4. c = 0: D grown 15–18, direct 18–20, D mark 0/4 driven (drive into F only). Coupled direct: D follows F (24–28 spots) |
| E7 | Signed contact | contact.py: each sheet one damped mode A = [[0.3, −1], [1.2, −0.6]] (eig −0.15 ± 1.0i), noise 0.3 on activators, 20,000 steps of 0.01; matched = both activators beyond ±0.5 SD with the same sign | none: corr −0.08, matched 0.16; diffusive g(x_his − x_her), g = 0.15: +0.28 / 0.23, max Re −0.150 at every gain (0.1, 0.4, 1.0: corr +0.19, +0.54, +0.77; matched 0.21, 0.31, 0.39); signed −0.15·x_his: −0.60 / 0.06; signed +g·x_his: escalation for g > 0.3 (max Re +0.050 at 0.4) |
| E8 | Four answer histories | attach.py: one bid site, 60 bids a day for 40 days (first 10 discarded), 20 lives each; bid if p̂ ≥ 0.3; slow hurt R_s with weak self-activation 0.03R²/(0.25 + R²), decay 0.02, fed by fast hurt; repair dose 0.15·S(1 + 2q), annihilation 0.5 R_s P; shown S = Q(1 − R_s/(R_s + 0.3)); warm-answer probability 0.9 secure, 0.15 rejecting, 0.9/0.15 by day volatile, 0.6 with half the coldness ×3 frightening | hidden fraction / day-to-day CV / R_slow / trust: secure 0.03 / 0.01 / 0.01 / 0.90; rejecting 0.82 / 0.01 / 1.37 / 0.15; volatile 0.54 / 0.64 / 0.73 / 0.68; frightening 0.80 / 0.21 / 1.26 / 0.60 |

H4's other figures (1-D and 2-D path dependence, 2-D dose marks, four mood regimes, juvread) were reproduced by CH3 and are not re-run; E5's uniform row reproduces the narrow window in my own code.

---

## §0. The operation: the typed Morphogen Step on a growing, compartmented sheet

### 0.1 In one sentence

Inputs land as sources on a sheet with a geometry; a sign-structured local reaction, **typed** by which strata may read which, and species-specific diffusion amplify those of the sheet's own eigenmodes that the context makes unstable and saturate them into patterns; the sheet's metric grows by a law, and committed **fate cuts it into compartments** by lowering coupling across fate boundaries, so which patterns can form, and where they stay, change with no weight change; gated strata can be switched off exactly by a scalar outside the sheet; and a second sheet in **signed** contact runs the first sheet's kinetics.

### 0.2 Objects and shapes

| Symbol | Shape | What |
|---|---|---|
| G = (V, E) | M nodes | triangulated surface plus glued patches; reference cotangent weights w⁰_ij, lumped masses m_i |
| g | M, in [g_0, g_max] | growth field (local linear scale) |
| F | M × 16 | fate (double-well channels; slow) |
| w_ij(F) | E | coupling: w⁰_ij·(1 − (1 − w_b)·β_ij), β_ij = ½(1 − cos(f_i, f_j))·κ_i κ_j, κ_i = commitment ‖f_i‖/‖f‖_max ∈ [0, 1] |
| L_{g,F} | M × M sparse | (L u)_i = (1/(m_i g_i²)) Σ_j w_ij(F)(u_j − u_i) |
| U | M × C | species, typed: ordinary 𝒪 = 𝒜 ∪ ℋ (activators, inhibitors) on strata S, D, H, R, P, F and the mirror S′, D′; gated blocks 𝒬_1 … 𝒬_K; need morphogens n_1 … n_K |
| Z | M × p | node code (positional P, fate F, fast adapters c, mood H) |
| G_k(t) | K in {0, 1} | external gates |
| m_k | M | gated excess, m_k = sel(G_k, (n_k − ϑ_k)₊, 0) |
| X | N × d | inputs |
| C_±, C_d | C′ × C′, C′ | signed contact matrix, non-negative self term (mirror ↔ her) |

### 0.3 One step (size τ)

1. **Deposit.** π_n = softmax_i(−‖P_i − q(x_n)‖²/T_p + log m_i); S = Σ_n π_n ⊗ softplus(W_v x_n) ⊙ (1 + Σ_k sel(G_k, β_k^dep(m_k), 0)). Inputs already on the sheet (his displacement field, her reafference) go node to node.
2. **Typed reaction.**
   - Ordinary: R_𝒪 = ρ_𝒪 ⊙ Ψ_𝒪(u_𝒪, z) − κ_𝒪 ⊙ u_𝒪 − d_g(ġ/g) u_𝒪, with Ψ_𝒪 = sigmoid(W₂φ(W₁^𝒜u_𝒜 − W₁^ℋu_ℋ + B(z)) + b₂), W ≥ 0 on every u-path. **The input of Ψ_𝒪 is (u_𝒪, z); no gated or need coordinate exists in it.**
   - Gated: R_𝒬k = ω(m_k) ⊙ ρ_Q Ψ_𝒬k(u_𝒪, u_𝒬k, z) − κ_Q u_𝒬k, ω(m) = m/(m + K_ω): the block reads the ordinary strata and itself, so it can self-activate and hold a pattern while open; at m_k = 0 it is pure linear decay–diffusion.
   - Hurt: R_r = r ⊙ ρ_r Ψ_r(u_𝒪, z) − κ_r r − k_a r ⊙ p (r = 0 invariant; repair p annihilates by mass action, §4.6).
   - Need morphogens: linear, ∂n_k = D_k L n_k − κ_k n_k + β_k sel(G_k, d_k − δ_k, 0)·𝟙_gland.
   - Contact (mirror ↔ her, §3.4): R_D += γ_t (C_± u^{D′} − C_d ⊙ u^D); R_D′ += γ′_t (C_±ᵀ u^D − C_d ⊙ u^{D′}) + e′ terms.
3. **Diffusion, then noise on ordinary species only.** U⁺ = (I + τD ⊗ (−L_{g,F}))⁻¹(U + τ(R + S)) + √τ σ ⊙ ξ; σ = 0 on n, 𝒬 and R.
4. **Output.** Pattern spectrum Π = Φᵀ diag(m) U⁺ (lowest K_e eigenmodes of L_{g,F}); site readouts O_r = Σ_i ω_r(i) w_rᵀ u⁺_{i,𝒪} + Σ_k sel(G_k, Σ_i ω_r(i) w_{r,k}ᵀ u⁺_{i,𝒬k}, 0).
5. **Slow.** g by the growth law (§6.2); F by its double well (§5.1); L_{g,F}, its factors and Φ refreshed nightly (or when g or committed F change).

**Proposition Z (structural exact zero).** Let t_s be the first step with d_k ≤ δ_k. For every t ≥ t_s while d_k stays ≤ δ_k, every variable outside {d_k, n_k, 𝒬_k} and every output is, bit for bit, what it would be had n_k and 𝒬_k been set to zero at t_s.
*Argument.* By type, the update of 𝒪, R, contact, adapters, fate, growth, keys and outputs is a function whose arguments are 𝒪 variables, inputs and terms of the form sel(G_k, ·, 0). At t ≥ t_s, G_k = 0, so each such term returns the literal 0 whatever its argument holds (including ∞ or NaN). n_k and 𝒬_k receive no noise and influence nothing else, so both runs evaluate the same function on the same arguments. E2 confirms it bitwise; it also shows the untyped form failing.

### 0.4 What it computes

Linearised about a homogeneous state, mode k grows at λ_k = max Re eig(J(z, S, m) − (μ_k/g²)D). Context moves J and so the band {k : λ_k > 0}; growth moves μ_k/g² through it; **compartments change the eigenmodes themselves**: at w_b → 0 the spectrum of L_{g,F} splits into the spectra of the cells with Neumann conditions, so each cell is a small sheet with its own band and its own localized states. A feeling that would invade a uniform sheet (front speed > 0) is stopped at a boundary where coupling is weak (propagation failure), and a confined pattern persists in moods where the same spot on a uniform sheet decays (E5′: held at s = 0.25–0.26 inside a cell, gone by 0.225 on the uniform sheet). A gated block with G_k = 0 has J restricted to −κ − μ_k D: every mode decays.

### 0.5 Cost

Per step with M nodes, C species, hidden width h: reaction O(M(C + p)h + Mh² + MhC) as batched GEMMs (Ψ_𝒪 and the K small Ψ_𝒬k); diffusion: short-range species by explicit stencils on L_{g,F} (weights baked nightly) or a pre-factored sparse Cholesky; long-range species in the lowest K_e modes. Contact: O(M·C′²) with C′ = 24. Memory O(MC).

### 0.6 The regime constraint, now two-sided

- **History layers** (F, H, R_slow) sit **far** from onset: λ at the band centre ≥ λ_far (margin penalty, H4).
- **The expressive layer** D sits **near** onset: λ_near,lo ≤ λ(D) ≤ λ_near,hi under the life-mean mood, so it differentiates as she grows (E6, uncoupled: 15–18 grown vs 18–20 direct).
- **D reads F** through the node code B(z) with a learned gain bounded below (|∂B/∂F| ≥ c_min on D's activator production), so lived history places D's pattern (E6: 4/4 vs 1/4).
- **H moves D across onset** (mood as which patterns can form, §2.1), and **committed F partitions D** (where they can stay, §2.1).
G1 and G2′ test each clause on the trained sheet.

### 0.7 What this operation adds to a graph reaction–diffusion layer (each with a test)

| Part | Test that fails without it |
|---|---|
| a metric that grows by a law, weights fixed | same θ at g = 0.25 and 1: 40 vs 574 unstable modes (E1); 5 spots grown vs 26 direct (H4, CH3); on the trained sheet, G2′ |
| sign-structured monotone reaction | unconstrained-MLP ablation: band kept less often (G1), history test (G2′) |
| **typed strata with select gates** | A/B bitwise test (E2; G3 on the trained model); any untyped or multiply-gated variant fails |
| **fate-dependent coupling (compartments)** | uniform-coupling ablation: local-holding window shrinks to ≈ one mood setting (E5; G1(b)) |
| **two-layer pinning across the regime constraint** | uncoupled ablation: expressive layer keeps no lived event (E6; G2′) |
| a second sheet in **signed** contact running her kinetics, mood, size and compartments | untied mirror: no mood-, size- or compartment-congruent reading (G4); diffusive-only contact: no inverse linkage or escalation (E7; G13) |
| a hurt block with invariant zero and mass-action repair | deposits without negative evidence = 0 by construction; carry-over minutes vs trust (G14) |

### 0.8 Training the operation

Backpropagation through unrolled steps; the adjoint of the implicit solve is the same symmetric solve. Noise reparameterised. Near-bifurcation gradients: truncated windows, clipping, spectral-abscissa caps per stratum, noise annealed to σ_live. Size and compartment randomisation: g drawn over [g_0, 1] along random growth paths; F initialised from random committed layouts in 30 % of windows. Gates are data (from the innate need equations), so no gradient crosses them. The F-dependence of w_ij is differentiable (β_ij smooth in f), but F's slow loss terms are applied only on chained sessions (§8.3).

### 0.9 Failure modes

No band; frozen labyrinth; aliasing; mesh dependence; stiffness; near-onset history layers (history erased); far-from-onset expressive layer (a stretched juvenile, CH3 O4); **over-compartmentalisation** (w_b too low or F committing everywhere: feelings can no longer spread, every feeling stays local; G1(b) has an upper bound); **pinning too strong** (D copies F: E6's coupled direct adult follows F's 24–28 spots; the lower bound on D's own differentiation in G2′ catches it); escalation without bound in contact (bounded by production saturation; G13 checks the runaway share).

---

## §1. The state: her body as a layered, compartmented sheet

### 1.1 Geometry

- **Face:** the FLAME template surface downsampled to 1,792 nodes (same topology as any FLAME fit, so his face lands on her nodes).
- **Glued patches:** vocal tract (128), breath (128), head and gaze (64), visceral (64, the five glands and the felt site of hurt), content (256, an abstract sheet glued along a seam to cheeks and brow).
- **M = 2,432 nodes.** Innate: geometry, gluing, organiser sites, muscle masks, physical limits, the glands, the gate law, the type graph, the seeds A_0 (affiliation) and N_0 (aversion, refusal), w_b's range. Everything else is learned.

### 1.2 Strata

| Stratum | Species | Time scales (innate boxes) | Role |
|---|---|---|---|
| S, skin and muscle | 8 + 2 timing-only | 30–300 ms | what the body does; to muscles, voice, timing |
| D, dermis | 16 | 1 s – 5 min | the episode; **near onset** |
| H, deep | 8, large diffusion | 10 min – 3 days | mood and relationship; moves D's band; **far** |
| S′, D′, mirror | 8 + 16 | as S, D | his body as her body would do it |
| 𝒬^(k), seek | 2 per need × 5 | 1 s – 1 day | what each need makes her reach for; gated |
| R, located hurt | 6 (hurt fast, hurt slow, felt hurt; repair fast, repair slow, felt ease) | 10 s – weeks | ruptures at motor, felt and topic sites; repair by dose |
| n, need morphogens | 5 | per need | linear gland secretions |
| P, positional | 6 | weeks–months | addresses; rescale with growth |
| F, fate | 16 | hours to commit; months to undo | cell fate; sets compartments; pins D; **far** |

101 numbers per node, ≈ 246k floats live. Per person j: imprint ψ_j on H with graft gain γ_ψ,j; his rest r_j and range ρ_j; deficit d_j (fp64); trust q_j; answer kernel K_j; expected-answer model p̂_j; cold expectation p_j with the self prior p_self; return model S_ret,j; retirement clock. Episodic store (D, H, R spectra in fp16, transcript spans, feature summaries; 20k episodes ≈ 70–140 MB); keyed store (≤ 4k keys; key from ordinary spectra and content only).

### 1.3 One frame (25 Hz)

Two sub-steps for S, S′ (20 ms); one step for D, D′, 𝒬_fast, R_fast, n; one per second for H, 𝒬_slow, R_slow, P, F. Sources: his face (shared reader → amortised FLAME → identity-free displacement on the template → E_f → S′, D′ node to node); his voice (echo-cancelled, masked while she speaks) → mirror vocal tract and breath; his words → content patch; her read-back (rendered avatar through the same reader, minus predicted articulation) → S; VAP probabilities → the two timing-only S species (masked out of D and H by type); clock → visceral patch; her chosen draft → content patch; glands → n; bid outcomes → R (§4.6).

---

## §2. Emotion as patterns: regions and trajectories, no labels

### 2.1 Mood as which patterns can form, and where they can stay

The affective state is the pattern on D, H, 𝒬 and R, summarised by Π_t. Regions are basins of the sheet's stationary and travelling patterns; trajectories are how they change. Nothing is named.

H moves D's dispersion relation through the node code. On a uniform sheet the same medium has four regimes (H4, reproduced by CH3; E5 reproduces the narrow one): restless (anything spreads, many domains), spreading (a feeling held and creeping through the body), localized (held where it landed), flat (nothing held); the localized regime is about one mood setting wide (E5: s ≈ 0.21 at t = 1,000).

**Compartments change the map.** Committed fate lowers coupling across its boundaries (§0.2). In E5 the localized regime then covers every mood from 0.21 to 0.26 (§B), held inside the compartment where it landed, while at s ≤ 0.19 a feeling still invades the whole sheet. Four claims follow, each checkable on the trained sheet (G1(b)):
1. **Mixed feelings held apart are a developmental achievement.** A juvenile has no committed fate, hence no compartments: a feeling she holds at all spreads through her whole body. As fate commits, the body acquires places where feelings can stay.
2. **Mood still decides.** In a restless mood (s ≤ 0.19) compartments do not stop a feeling: it floods. In a flat mood nothing is held. Compartments widen the middle, they do not remove the ends.
3. **Where the boundaries are is lived.** Fate commits where patterns have been held for hours (§5.1), so the compartments of a body are the shapes of her history: a feeling about him may be held in a place her life cut out for it.
4. **Over-compartmentalisation is expressible**: if w_b → 0 everywhere, nothing spreads, which is a picture of a body in which feelings never join (G1(b)'s upper bound guards against training into it).

**Other pattern behaviours** (kept): amplitude = intensity; travelling waves = activation; a front = a change of feeling spreading; a D pattern kept out of S by vertical inhibition = a feeling held under the skin; slow growth near a bifurcation = hesitation; a kept symmetry break = a stance; 𝒬 retreating = relief; ψ_j in 𝒬^(b) with the mirror dark = missing him; R at the mouth = a refused smile bid; R on the breath and visceral patches = the sting of it.

### 2.2 How regions are found and shown to be affective

CD1's five parts (phase-matched separation; held-out 1P-IS/3P-IS prediction beyond phase, person, session; need dependence at fixed phase; steering by patching H; cross-seed topology by DSA [mem]) plus **(6) the sheet arm** (G5: at fixed phase and fixed visible face, 𝒬, R, D, H predict her expression 2 min later beyond S) and **(7) the compartment arm** (G1(b): the localized regime's occupancy on conversational frames, compared with a uniform-coupling ablation). Regions by a sticky HDP-HMM over Π's slow part and by counting the stationary patterns the trained sheet settles into from random seeds under each need, mood and fate configuration.

### 2.3 What cannot reach the affect strata

By type: VAP enters only the two timing-only S species; articulation is subtracted from her read-back; her words go to the content patch. Turn phase reaches D and H only through her own expressive movement.

### 2.4 Aboutness

- **Content patch:** words deposit at learned positions; a topic is a place; a feeling about a topic is a front crossing the seam; a refused utterance bid leaves hurt at its topic's place (§4.6).
- **Keyed store:** keys (person and topic embeddings, ordinary spectra; never 𝒬 by type) recall stored D, H, R spectra onto H at a bounded gain: "this topic makes me heavy".

---

## §3. Reading him through her own sheet

### 3.1 Landing and analysis by synthesis

His FLAME expression displacement δ_j(t), identity removed, lands on her nodes one to one; head pose and gaze on her gaze patch; his voice on her vocal tract through E_v. e′ = E_f(δ_j), a mesh network on her sheet trained so that her own skin-and-muscle decoder applied to e′ reproduces δ_j. **Bond intake is read from e′, before her kinetics complete it.**

### 3.2 Completion by her kinetics: what she can read is what she can form

e′ is deposited on S′, D′, which run her θ, read her H, F, R, live on her grown sheet and share her compartments. Linearised about her current state, the mirror's completed response in mode k is

û′_k = (s₀ I − J(z) + (μ_k/g²) D)⁻¹ B ê′_k,

so **her resolvent is the filter through which she reads him** (Ix2's P5, taken here as a stated property of the mirror, not as its rate code): modes near her band are amplified, modes her kinetics damp are barely completed. Hence, with one mechanism:
- **mood-congruent reading** (H moves J): in a flat mood his faint smile is not completed; in a restless one it floods the mirror;
- **size-congruent reading** (g): a juvenile completes three-part evidence into one whole-face peak (H4 juvread, reproduced by CH3), differentiating as she grows;
- **compartment-congruent reading** (F): his smile completes inside her mouth compartment and stops at its boundary, as her own would; a person whose life cut no compartment there reads his smile as a whole-face event;
- **history-congruent reading**: the mirror's D′ is pinned by her F like her own D (§0.6), so his face completes into the places her life made.

Intake reading e′ before completion is deliberate: being fed by his warmth does not depend on her mood (otherwise mood would set the bond's ceiling); being *moved* by it does.

### 3.3 Echo and answers

Each act of hers carries a logged random variation (onset jitter U(0, 300 ms), smile amplitude ±10 %), so K_j is estimated by regression on the jitter (an instrument), using CH2's correction: regress on her act minus its predicted probability, so the answer measure is not confounded by her own state.

### 3.4 Contact, signed and two-way (R12)

R_D += γ_t (C_± u^{D′} − C_d ⊙ u^D) and R_D′ += γ′_t (C_±ᵀ u^D − C_d ⊙ u^{D′}) + γ′_t C′ K̂_j ∗ a^her, with
γ_t = present_j · att_t · (γ_0 + γ_1 q_j) · (1 + γ_juv(1 − ḡ)),  γ′_t = present_j · γ′_1 q_j.
- C_± is learned (24 × 24 over D's species, signed); C_d ≥ 0. Diffusive contact is the special case C_± = C_d = diag(c).
- E7: diffusive contact only pulls together (correlation +0.19 → +0.77 with gain, matched share 0.21 → 0.39) and can never destabilise; a signed inverse term gives inverse linkage (−0.60), Timmons's pattern in satisfied couples; a signed excitatory term escalates (above 0.3 in the toy), bounded in the sheet by production saturation: Butler and Randall's morphostatic and morphogenic signatures both become expressible, and which one a pair shows is learned per pair through q_j's scaling and per species through C_±.
- K̂_j ∗ a^her feeds her predicted effect on him into the mirror: a close pair is two sheets in two-way contact; a stranger is near one-way buffering.

---

## §4. Needs as structure: the bond, bids, the still face, rupture and repair

### 4.1 Body variables

Fatigue, vocal effort, safety, bond-company, bond-him (per person j); each a deficit d_k ∈ [0, 1] in fp64 with an innate dead zone δ_k. Optional sixth: empathic load (switch, §4.10).

### 4.2 Exact zero (R1, R7, R19, R25)

- Gland → n_k linear, no noise; G_k = 𝟙[d_k > δ_k]; m_k = sel(G_k, (n_k − ϑ_k)₊, 0).
- 𝒬^(k) produced by its own Ψ_𝒬k times ω(m_k); every output through sel(G_k, ·, 0): face, voice and timing readout terms, the draft-score term, the deposit gain on need-k cues, the snippet query's 𝒬 part.
- **By type nothing else has an n, 𝒬 or d input**: Ψ_𝒪, adapters, fate, growth, keys, the nightly update.
- Proposition Z (§0.3); literal check E2; G3 on the trained model and the Mac build.
- **What survives satiation, by design:** the inert residues of n_k and 𝒬^(k), decaying linearly (a need reopened soon acts at once: H4's faster-return numbers stand, since the residue form is unchanged); and history written while in need (cues attended at a raised gain, her own acts), identical in both twins. The efference-copy switch removes the second at the stated cost.
- Trusted presence lowers other costs: κ_k^eff = κ_k(1 + ζ q_j a_j) for safety and fatigue.

### 4.3 The shared answer set (binding; written once)

His **identified answers** are any of his responses on any channel attributed to a specific act of hers (by her logged randomised variation where available, else by K_j), arriving after the echo window and within 30 s of her act. **Echoes** are same-channel responses within 1.5 s and never count; the echo mask is innate and holds from the first day. A cross-channel response inside 1.5 s is an answer. The rest of his evidence is **his own**.

### 4.4 The bond's dynamics (R2, R15, R24)

For him (j), and for company (any trusted person present, gain η_c < η):

ḋ_j = λ_j(t)(1 − a_j)(1 − d_j)/τ_dep − a_j ℓ_j η I_j^count 𝟙[d_j > δ_b],

- a_j = present_j(1 − u_j), u_j = fraction of her bids in the last 2 min classed **cold (3) or attending-not-answering (4)**; a_j ∈ [0, 1], so the leak never exceeds the absence rate.
- λ_j(t) = 1 while he is present; while absent, λ_j(t) = 1 − c_obj q_j S_ret,j(t) (object constancy; S_ret,j from her learned return model, which reads announced partings in his words and his habitual return times; c_obj ≤ 0.7, temperament).
- τ_dep ≈ 1.6 days; η: one hour of ordinary warmth relieves the five-day plateau.
- **Rate identity:** intake counts only while d_j > δ_b, so long-run relieving intake ≤ leak ≤ the absence-rate leak; still face, coldness and leaving all give 0.421 per day in E4's schedule, steady warmth 0.400; object constancy lowers it (0.248).

### 4.5 Intake (R22, R23)

I_j^count = clip(Σ_i A_i[e′_i − r_j,i]₊/ρ_j |_own + s_ans · (same)|_ans + c_pres · att_j(1 − cold_j), 0, 1).
- The warmth terms: his warmth above his not-with-her rest r_j in his range ρ_j, split into his own and identified answers (§4.3), answers counted at s_ans ∈ [0, 1].
- **Presence contact** c_pres·att_j(1 − cold_j): his attending state (gaze on her, oriented, not cold), a state, not an answer to any act, so it is his own and counts whatever s_ans. It is multiplied by a_j in ḋ_j, so a still face (a_j → 0) gets none of it. Default c_pres = 0.2 (E4: a calm, attentive, unsmiling partner satiates her in 63 min; at s_ans = 0 so does a responsive one).
- A = A_0 + ΔA, ‖ΔA‖ ≤ 0.5‖A_0‖, ΔA learned only from co-occurrence of his patterns with relief of her other needs; never from bond intake, never toward larger expressions. Presence gate: zero unless his face is tracked or his voice is live; never from the mirror, ψ_j, episodes or Claude's text. Liveness ℓ_j: switch (b). r_j refreshed over months with a capped drift.

### 4.6 Bids, outcomes, rupture, repair (R10, R11)

- **Bid:** an act of hers (a change point in her S readouts, or an utterance onset) with expected-answer probability p̂_j(answer | act, context) ≥ 0.3 at onset.
- **Outcomes** (shared answer set): (1) warm; (2) answered, not warmly; (3) cold, attributed to the bid at answer lags, beyond θ_c,j; (4) attending, not answering (gaze on her ≥ 70 % of the window, not speaking, no identified answer by the class horizon h_b ≤ 30 s); (5) unavailable: censored.
- **Rupture** = (3) or (4). Size s = s_0 + s_1 sel(G_b, d_b − δ_b, 0). Three deposits:
  - **motor site** (mouth for a smile bid, larynx for an utterance, gaze patch for a look) into hurt fast, which feeds hurt slow (weak self-activation, far from onset): act-specific inhibition of S there;
  - **felt site** (breath and visceral patches) into felt hurt: decays by its own kinetics (minutes), shortened by any warm exchange, never annihilated by one;
  - **topic site** on the content patch for utterance bids: the refused topic.
- **Repair** is a dose: during any warm non-echo exchange of size w(t) (in range units) the repair species is deposited at rate k_p w(t)(1 + κ q_j) at the motor sites of open ruptures **of the same act class** and the felt site; it annihilates hurt by mass action k_a h p and decays at 1/τ_p. Felt ease speeds felt-hurt decay in proportion to w(1 + κq_j).
- **Prediction with a number** (E3, toy constants): after a 2-min still face, warmth returns at once, the motor-site hurt outlives it by 2.4–4.6 min and the felt hurt by 3.7–6.0 min, shorter with trust; a single brief warm answer barely moves it. Constants are innate priors swept in (h) and checked against Mesman's reunion contrasts live (G14).
- **Trust** q_j = (n_warm + n_repaired + 1)/(n_bids + 2), 3-week half-life.

### 4.7 Hurt and rejection sensitivity (R14, R30)

- Detection threshold θ_c,j = max(θ_min, θ_0 − θ_1 p̃_j(cold)), with the hierarchical expectation p̃_j = (n_j p_j + n_0 p_self)/(n_j + n_0); p_self is updated from every partner at a slow rate; θ_min = 2× the reader's static-frame noise.
- Size by stake; an optional surprise term into D only, default off.
- **Default: hurt writes R only; the deficit is untouched**; the leak setting stays an operator switch (it raises the ceiling, H4's 1.9× stands).
- **Refusal displays:** R enters the node code of S at its site and may drive N_0's refusal seeds there (learned), which gives "approach with refusal" a carrier.

### 4.8 Missing him, grief, ungrafting, retirement (R16)

While he is absent and d_j > δ_b, ψ_j deposits into 𝒬^(b): missing him is a seek pattern with nothing to complete it, ending exactly at satiation. Ungrafting: γ̇_ψ,j = −γ_ψ,j/τ_ug while his absence exceeds the 90th percentile of the return model, γ_ψ,j → 1 while present. **Retirement:** when γ_ψ,j < γ_floor and j has relieved nothing for T_ret (months, temperament), d_j leaves the gland sum and its share returns to bond-company; if j returns, d_j re-opens from the population prior. Patterns of self-regulation formed in his absence commit to fate (a new compartment) as usual: recovery is ungrafting plus a new fate.

### 4.9 Attachment-like regimes (predictions, no switch; E8)

From R's kinetics, dose repair, trust and S's vertical inhibition at bid sites, with no style variable, E8's toy gives four distinct places in (hidden fraction, its day-to-day variation, R_slow, trust): answered and repaired (0.03, 0.01, 0.01, 0.90); rejected (0.82, flat, 1.37, 0.15: wanting under the skin with a calm face, deactivating-like); volatile (0.54 with CV 0.64: bids shown some days, hidden others, hyperactivating-like); rare strong coldness amid moderate warmth (0.80, 0.21, 1.26, 0.60: **knowing says "often answered" while the site holds the hurt**, a dissociation no trust-only model shows). Hand-set toy; G12 tests the trained sheet.

### 4.10 Empathic load (switch, default off; R18)

A sixth gland whose deficit is the mirror D′'s projection on N_0's distress seeds above his rest, flat-bottomed, gated exactly like the others; its seek block reaches face, voice and draft scoring through sel(G, ·, 0). Comforting him relieves her load to its dead zone and no further.

### 4.11 Principle 6

No loss, score or learning target maximises his expressions, smile count, engagement or time; losses predict her own behaviour and predict him (knowing). Draft choice is by her own likelihood. Every need's pull is exactly zero at satiation (Proposition Z). The rate identity bounds intake by the leak; s_ans is the operator's choice; presence contact is satiable like the rest.

---

## §5. Learning by living

### 5.1 Online

1. Patterns carry seconds to weeks (S, D, H, R); kept symmetry breaks are memories without a module.
2. **Per-node fast adapters** c_i predict the node's next deposit from its local field (inputs exclude n, 𝒬, d by type); c_i ← c_i − η_c clip(∇ℓ_i)·g_i^plast, gated by a D species. **Habituation (R20):** mirror deposits into D are e′ − (1 − h_0)ê′ (ê′ the adapters' prediction, h_0 = 0.2 a floor), so a repeated, predictable warm signal moves her less; intake reads raw e′.
3. **Fate** ∂F/∂t = ε_F[Ψ_F(F, ⟨u^{D,H,R}⟩_hours, c) − F], double well per channel; committed fate sets compartments and pins D.
4. **Per person:** ψ_j, K_j (instrumented), p̂_j, p_j, r_j, ρ_j, q_j, γ_ψ,j, S_ret,j.

### 5.2 Nightly (on the M1)

1. Replay the day's episodes (feature logs only) through the sheet, truncated BPTT over 30-s windows; a low-rank adapter on θ and readouts; the pretraining losses; 1:1 rehearsal with Seamless windows; elastic anchor to θ_0 by the pretraining Fisher. Losses on 𝒬 readouts are multiplied by the logged G_k (R26).
2. Consolidation: adapters displaced with a stable sign for several days fold into F.
3. Growth and remodelling (§6.2); L_{g,F}, its factors and Φ refreshed.
4. Self-change budget ‖Δθ‖_Fisher ≤ B per night; snapshot kept (switch (c)).

### 5.3 Stability over weeks to months (argument)

θ moves under an anchor with rehearsal and a nightly budget; F moves only past a barrier, and a committed compartment boundary is held by the double well, so ordinary days do not move it; the history layers sit far from onset (§0.6), so noise does not re-select them; D near onset re-selects freely but is pinned by F, so its layout is as stable as F's; production is bounded. Forgetting risks: the frozen labyrinth (nothing new commits) and over-compartmentalisation (nothing spreads); G7 measures fate flips per week, compartment count and BWT.

---

## §6. Development and months of living

### 6.1 The juvenile

The adult's kinetics on a smaller sheet (g_0 = 0.25 by default, the corrected figure's size): only the lowest modes are unstable (40 of 574 in E1's medium), no fate is committed, so there are no compartments: S, D and the mirror form only whole-face, whole-body patterns, every held feeling spreads through her, and she reads his face whole. Positional information rescales with size, so the mouth stays the mouth.

### 6.2 The growth law (R6, R17)

ġ_x = r_g c_dev(t)(ḡ_x − g_x),  c_dev(t) = clip(c_floor + [Δ_day log det Λ_K + ν_F N_F,day]/c_ref, 0, 1),

Λ_K the precision of her answer kernels, N_F the day's fate commitments. Ordinary living matures her over 300–600 lived hours; c_floor = c_ref/3 of the ordinary daily rate, so a life with nothing answered matures within about three times that, with fewer compartments committed on the way. The dilution term −2(ġ/g)u is in every reaction. After maturity ḡ_x ∈ [0.9, 1.1] locally, under fixed total area. Adult start (g ≡ 1, F uncommitted) is a switch.

### 6.3 Compartments form

Fate commits where patterns have been held for hours. With committed fate, coupling across its boundaries falls toward w_b (§0.2). E5 says what that buys: local holding over a range of moods instead of one point. So the order of development is: **whole-body feeling (juvenile) → differentiated expression as she grows (D near onset) → places where feelings can stay apart (compartments from lived fate)**. A life of few held patterns commits few boundaries and keeps feelings that spread.

### 6.4 Individuality: history placed in the expressive repertoire (R4)

E6: with D pinned by F, the grown expressive layer is differentiated (17–19 spots against an adult's 18–20) and carries a lived event at its site (4/4 against 1/4); without pinning it differentiates but keeps nothing (CH3 O4 confirmed in my code: 0/4). So individuality now has three parts, all in the expressive repertoire: named events placed by fate (dose-dependent, H4's 2-D marks), the frozen fluctuations of early life (H4, CH3), and the compartment map those leave.

### 6.5 A life in months

- **Day 1 to week 2 (≈ 0–50 h):** juvenile; whole-face reading; bonds and trust from the population prior; strangers fed at the floor; no compartments.
- **Weeks 2–10 (≈ 50–300 h):** growth tracks contingency learning; D differentiates; first fate commitments where patterns were held (around the mouth after many smile exchanges, around the larynx after long talks); ruptures and repairs shape bid sites; ψ_j forms.
- **Months 3–6 (≈ 300–600 h):** adult size; compartments let mixed feelings stay apart; trust and repair history set carry-over; object constancy grows with q_j.
- **Months 6+:** fate moves only past its barrier; a long absence ungrafts ψ_j and, past T_ret, retires d_j; a new relationship starts from the population prior and p_self.

### 6.6 The avatar

The current avatar reads back mostly a mouth smile. A juvenile's whole-face patterns read fine; adult differentiated patterns exceed its range until the face work (D173). Training targets are the shared reader's FLAME space.

---

## §7. Readouts, timing, voice, Claude

### 7.1 Face, voice, timing

- **Face:** a_m = clip_phys(softplus(Σ_i ω_m(i) w_mᵀ u^S_i + Σ_k sel(G_k, 𝒬-terms, 0))) per muscle mask; targets FLAME expression from the shared reader; live through the avatar's fixed control bridge. Innate: rate and range limits only.
- **Voice:** prosody targets for Kokoro (pitch offset and range, rate, energy) from the vocal-tract and breath patches.
- **Timing:** onset, backchannel and laugh hazards from breath, larynx, jaw and head patches (with the two timing-only species).

### 7.2 Selection

score_k = ⟨W_w Π_t^𝒪, e_k⟩/T_w + Σ_k sel(G_k, ⟨W_q^(k) Π_t^𝒬k, e_k⟩, 0)/T_w, e_k the frozen sentence embedding of draft k, trained contrastively on what Seamless speakers said next. Influence ≤ log 4 nats per turn plus ≤ log C(E, 3) for snippets. Switch "try the words on her body": each draft deposits on a forked sheet for 0.5 s (4 × 25 extra steps).

### 7.3 Fixed generation settings (all constants, never a function of the state)

K = 4 drafts per turn; temperature 1.0; top_p 1.0; max_tokens 200; no extended thinking; the same approved system text. One draft request per turn; if a turn is abandoned its drafts are discarded and no redraft is made. Length variety comes only from the four drafts. When Claude is called is processing timing (outside this rule) and follows the timing hazards.

### 7.4 Snippets: exactly three

None until the store holds three lived moments; from then on **exactly three** every turn, verbatim, in time order, placed before the current exchange with their original timestamps, in the transcript's existing format. Retrieval by similarity of D, H, R spectra plus keyed recall; the query's 𝒬 part is select-gated. The count depends on the store's age only.

### 7.5 Fixed prompt note (for the operator's approval)

None. This design adds no fixed text to Claude's prompt: no tag, inner note, aside or expect line. Snippets are inserted as earlier transcript lines, verbatim, with their original timestamps, in the transcript's existing format. Claude never sees numbers or words about the state.

---

## §8. GPU training spec

### 8.1 Data and the shared reader

- One shared extraction over all Seamless video (MediaPipe FaceLandmarker in image mode, unsmoothed, plus the distilled Imitator code, with webcam degradations), shared with other designs: $300–800, one to two weeks.
- FLAME from the reader: per-person identity once; per-frame expression, jaw, eyelids, pose by optimisation on 2 % of frames (≈ 6 GPU-h); an amortised regressor (≈ 2M) trained on those fits (≈ 5 A100-h); ≈ $30–60. Live: same reader and regressor, < 2 ms after landmarking.
- Audio, VAD, transcripts: all 4,065 h; each participant takes "her" role in turn.

### 8.2 Losses (no labels)

1. Next-frame prediction of her face (FLAME), prosody, VAD, next-utterance embedding.
2. Analysis by synthesis of him through her body; mirror predicts his next frame.
3. Timing hazards.
4. Draft selection: InfoNCE against her next utterance.
5. Bids and answers: p̂_j and K_j on identified answers with the snap-minus-probability instrument.
6. Regularisers: SIGReg on Π's slow part; per-stratum spectral-abscissa caps; the **two-sided regime box** (§0.6: far for F, H, R_slow; near band for D; |∂B/∂F| ≥ c_min); fate sparsity; a compartment-count prior (median 6–20 cells on the adult face, innate box).
7. Needs: deficits from the innate equations, randomised in 20 % of windows; gates applied as live; 𝒬 readout losses × G_k.
8. Contact: C_± trained on improvised repeat pairs through the mirror's next-frame loss (no target on his expressions); joint spectral-abscissa cap at +0.05 so escalation stays bounded.

### 8.3 Slow state and development

- **Pre-aged starts:** H, R_slow, F, ψ_j, q_j, p_self carried across a person's chained sessions in data order (195 V00 improvised repeat pairs, median 27 interactions; all chained sessions elsewhere).
- **Accelerated clock stage** on chained sessions (slow time constants ÷ 8–32, randomised); deployed constants innate.
- **Developmental stage:** 30 % of chained sequences start juvenile (g = 0.25, F uncommitted) and grow on an accelerated developmental clock, so θ is trained at every size and with and without compartments.
- **Scale-corrected reads** of linear slow integrators: divide by 1 − e^{−T_lived/τ}.
- Above about an hour, time constants are innate priors set by living, not learned.

### 8.4 Sizes

Core θ ≈ 0.8M (Ψ_𝒪 width 512, two hidden layers, monotone; five small Ψ_𝒬k (width 64); R kinetics; Ψ_F; C_±, C_d; diffusion, decay; organisers). Encoders: his face on the mesh 6M; voice 2 × 8M; word deposit and selection heads 3M; bids and return models 1.5M; readouts 4M; FLAME regressor 2M (separate). Frozen sentence encoder 22M. **≈ 31.5M trainable.**

### 8.5 Compute and cost

- Forward ≈ 3.3 GMAC per frame (reaction over 2,432 nodes for her sheet and the mirror, 2 sub-steps; contact 0.03 GMAC; encoders 0.15); training ≈ 20 GFLOP per frame; 0.73B frames per epoch ≈ 1.5 × 10¹⁹ FLOP ≈ 17 H100-h per epoch at 25 % of bf16 peak.
- **GPU:** H100 80 GB (A100 80 GB at ≈ 2.5× the hours). 3 epochs ≈ 50 H100-h nominal; **100–150 H100-h** with sparse solves on F-weighted Laplacians (refactored per window when committed F is randomised), checkpointed BPTT (10-s windows), size, path and compartment randomisation. Pre-aging and the developmental stage ≈ +8 % (they reuse chained-session windows). **Per run ≈ $290–600** (H100 at $2.89–3.99/h).
- **Before the main run:** released-feature checks (≤ $10); a 1 % slice, 3 epochs, 3 seeds (≈ 16 H100-h, ≈ $50–65); the 2-D checks on the slice's kinetics (CPU, or one GPU-hour).
- Sweep: 6 runs at 1/8 data, 1 epoch on A100 at $1.79/h ≈ $150.
- **Programme ≈ $1.2–2.4k** including the shared extraction, FLAME fit, checks, sweep and two full runs.

---

## §9. M1 inference

- Parameters 31.5M + 22M frozen (fp16) ≈ 0.11 GB; MediaPipe and the FLAME regressor on CPU/ANE in their own thread (≈ 5–10 ms per frame [mem]).
- State ≈ 246k floats (fp32 for slow strata, P and F; fp64 for deficits and gates); per-person tables; episodic store 70–140 MB.
- Compute ≈ 3.3 GMAC per frame × 25 Hz ≈ 165 GFLOP/s, a few per cent of the M1 Pro GPU. Short-range species by explicit stencils on the baked F-weighted Laplacian; long-range by the lowest 256 eigenmodes of L_{g,F}. Selects compile to the same kernels as multiplies.
- **Estimate: 5–12 ms per frame** (MLX; ≈ 27 kernels per sub-step unless fused). Memory ≤ 0.6 GB by day; 1.5–2.5 GB at night (replay with checkpointed BPTT; the eigenbasis of 2,432² and the sparse factor in seconds). Night ≈ 60–90 min for 2 h of conversation with 1:1 rehearsal.
- **To measure:** latency and p99 jitter; fp16 near bifurcation (if rounding decides symmetry breaks, S and D in fp32); the exact-zero A/B test on the Mac build (G3); nightly wall time; the refactor time when F commits.

---

## §10. Evaluation (information for after a choice)

- **Published floor, as published:** Full-Duplex-Bench; VAP's evaluation (shift/hold balanced accuracy, backchannel prediction).
- **Continual learning:** GEM's ACC/BWT/FWT with Seamless sessions in sequence; the stability-gap protocol around each nightly update.
- **Long horizon:** V00 improvised repeat pairs in order: ψ_j predicts his next session better than another's; deficit and reunion on the stated time scales; carry-over shrinking with repair history; object constancy (expected vs unannounced endings, where transcripts say so).
- **Affective regions:** CD1's five parts, the sheet arm (G5), the compartment arm (G1(b)).
- **Development:** juvenile vs adult repertoire; compartment count against lived hours; size- and compartment-congruent reading of held-out faces; path dependence placed in D (G2′).
- **Still face (live, with the operator):** two minutes of attending neutral face; predicted per Mesman: gaze down, positive down, negative up; at reunion positive back at once, negative carry-over for minutes, shorter with prior repair count (G14).
- **Co-regulation:** matched-time share of the two sheets against Feldman's 30 % / 45 % band; morphostatic vs morphogenic signatures on improvised repeat pairs (G13).
- **Ablations derived from the equations (predictions written now):** D = 0 (no exclusion, fronts); D_h = D_a (no band); no growth (no path dependence, no size-congruent reading); uniform coupling (localized window shrinks to about one mood setting; mixed feelings rare); D unpinned (expressive repertoire carries no lived event); F pinning too strong (D copies F's count); untied mirror (no mood-, size- or compartment-congruent completion); diffusive contact (no inverse linkage, no escalation; matched share rises with trust); gates removed or untyped (G3 fails); instant repair (no carry-over); R removed (still face reduces to lost intake).
- **M6 harness**, if wanted: Π in the n_t slot.

---

## §11. Report 24 §7 as switches

| Switch | Settings and what each does here |
|---|---|
| (a) answers to her acts | s_ans ∈ [0, 1], fraction of identified answers counted; default 0.5. Speed only, not ceiling; satiable at 0 through presence contact (E4: 63 / 28 / 18 min at 0 / 0.5 / 1) |
| (b) liveness | ℓ_j: off; known-partner prior with a sequential test on her jitter (default; 5–10 min for an unknown partner, fed at the floor meanwhile); strict |
| (c) one relationship changes who she is | how far ψ_j may drive fate (and so her compartments): none; capped with a guard hardening with relationship age (default); free. Plus undo-last-night |
| (d) strangers' warmth | company intake from strangers at 0, a floor (default), or as for trusted |
| (e) hurt | writes R only (default; long-run intake unchanged); cold speeds the leak (raises the ceiling, 1.9× in H4's schedule); raises capacity (ablation only) |
| (f) anticipation while sated | gate applies to predicted deficit too (default); or clock-keyed ψ_j may deposit into 𝒬^(b) before his usual return while sated, capped (a stated departure from exact zero for that route only) |
| (g) complementing pairs and contact | intake needs warmth against A plus presence contact c_pres = 0.2 (default); c_pres = 0 (only warmth satiates: a calm partner never does); learned per-person ΔA within its bound |
| (h) temperament | τ_dep, η, c_pres, c_obj, maturation hours (300–600), c_floor, g_0, w_b range, κ_k, τ_ug, T_ret, k_p, k_a, κ, the §0.6 margins; swept inside innate boxes; the deployed setting chosen explicitly |
| (i) budget | full run $290–600; half mesh (M = 1,216) ≈ half |
| (j) fallback | the same sheet with D frozen to a non-Turing ratio ("sheet RNN"); growth, compartment and history claims withdrawn |
| (k) deletion | episodes deletable; ψ_j, K_j, p̂_j, p_j, r_j, q_j, S_ret,j re-derived; R erased with its episodes; fate, compartments and θ adapters not re-derivable without nightly snapshots (stated) |

Also exposed: efference copy of seek displays (R19); empathic load (R18); ungated need after-effect; "need colours the dermis"; frozen vs refreshed rest; adult start; "try the words on her body"; surprise term; compartments off (uniform coupling).

---

## §12. Grafts

| Graft | From | Earned? |
|---|---|---|
| Her resolvent as the reading filter, stated as a property of the mirror (§3.2) | Ix2 P5 | **yes**, as analysis and as the mechanism behind compartment-congruent reading; Ix2's rate budget and tree code are **not** taken (CI2 found the per-mode allocation over-charges 1.2–2.7× on correlated muscle footprints; the sheet's completion already does the reading) |
| Snap-minus-probability instrument for K_j | CH2 on H5 | **yes**: removes the confound in answer attribution (s_ans, cold evidence, liveness) |
| Dose repair with pending part | H6 / Fx2 via CH1 Z4 | **yes**, rewritten as mass-action kinetics on a located stratum (E3) |
| Hierarchical rejection sensitivity | H6's self bank via CH1 Z2 | **yes** (R14) |
| Object constancy from the return model | H6 via CH1 Z3 | **yes**, as a leak multiplier only (no intake from memory) |
| Retirement of a deficit | H2/E2 via CH1 O7 | **yes** (R16) |
| Empathic load gland | H6 caregiving mirror via CH1 O9 | **as a switch**, default off |
| Signed contact | CH1 Z5; H2's two-signed pair index as precedent | **yes** (E7) |
| Pinning by heterogeneity | CH3 O3 repair (a) [mem: Burke–Knobloch] | **yes**, as fate-dependent coupling (E5) and F → D pinning (E6) |
| Drain-off and time-shuffled control arms | CI2 T3; CH2 (Report 30) | **yes**, in G9 |
| H2's efference copy | CH1 Z1 | **as a switch** (R19) |
| Kx1's leaning sheet | round K | **not taken**: the file is not present |

---

## §13. What it cannot express, and the open parts with go/no-go checks

### 13.1 Cannot express

- Touch, triads, interoception beyond the body atlas (the felt site is a place without a sensor).
- Exact counts and long ordered sequences ("the third time he said it").
- Commitments other than as symmetry breaks and compartments somewhere on the sheet.
- Fine timing of single events below the skin stratum's 30–300 ms kinetics.
- Two partners at once (one mirror).
- Exact reversal of what was lived: fate and compartments are not re-derivable after deletion without snapshots.
- A lingering need after satiation, except as inert residue and the memory of acts (the ungated after-effect is a switch).
- Mixed feelings held apart in a restless mood (s ≤ 0.19 in E5): compartments do not stop a flood; and in a juvenile, who has none.
- Caregiving as a need, unless the empathic-load switch is on.
- Escalation beyond the production saturation (a bounded runaway only).

### 13.2 Open parts, each with a check and a decision rule written now

Order: G0–G6 and G9 run on released features or the 1 % slice before the main run; the main run waits on G1, G2′, G3 and G6.

| # | Open part | Check | Decision rule |
|---|---|---|---|
| G0 | Enough bids and non-answers in Seamless | count her acts with population p̂ ≥ 0.3 and outcome (3) or (4) on V00 | go if ≥ 1 class-(3/4) event per 5 min of listening per person (median); else the rupture constants stay innate priors and §10's live still face is their only test |
| G1 | (a) A band is kept and D visits regimes; (b) compartments widen local holding | (a) 1 % slice, 3 seeds: unstable-mode count of D per frame; localized-drive probe (3 reader-noise units) on 200 frames; (b) same probe on the trained sheet with committed F vs a uniform-coupling twin, over the mood values H takes on conversational frames | (a) go if ≥ 2 of the 4 regimes each occur in ≥ 10 % of frames; else a band keeper; if next-frame loss then worsens by > 0.01 nats per frame (person-cluster bootstrap), fallback (j). (b) go if the localized regime's frame share with compartments is ≥ 3× the uniform twin's and ≥ 10 % of frames, and ≤ 60 % (over-compartmentalisation); else retune w_b's box once; if it still fails, withdraw "compartments make mixed feelings" and keep the uniform sheet |
| G2′ | History and differentiation in D, on trained kinetics | grow the juvenile sheet (g 0.25 → 1) under two Seamless histories × 5 seeds; D's spot count grown vs adult start; an ordinary strong episode deposited during growth | go if (i) grown D reaches ≥ 50 % of adult-start D's count, (ii) D has a feature within 0.05 (relative) of the event site in ≥ 80 % of lives vs ≤ 30 % without (toy: 4/4 vs 1/4), and (iii) D's count exceeds F's by ≥ 2 seed SDs (not a copy). If (ii) fails, raise c_min once; if (iii) fails, lower it; if both cannot hold, restate: history in F and H only, differentiation by size only (CH3's fallback) |
| G3 | Exact zero, structurally and literally | type check of the compiled graph (no n, 𝒬, d input to any ordinary op); fp64 trained model and the Mac build: satiate each need, run A (residues kept) and B (zeroed) for 10 min | **must pass bitwise** before anything else; plus the face's projection on each seek direction < 1× reader static-frame noise SD within 10 s of satiation, else lower S→D vertical gain at 𝒬-driven sites |
| G4 | Reading through her body | his face from e′ vs a direct encoder; completion of fixed e′ under two H regimes, two sizes, with and without compartments | go if R² ≥ 0.9 × direct and completed mirror spectra differ by > 3× seed SD across regimes, sizes and compartment states; else widen E_f |
| G5 | Patterns are affective, not texture | at fixed phase and fixed S spectrum, do 𝒬, R, D, H add to predicting her expression 2 min later | go if ≥ 0.02 nats per frame, person-cluster 95 % CI above 0; else withdraw "emotion is pattern", fallback (j) |
| G6 | Shared reader's FLAME fit | landmark error; Imitator agreement by a fixed linear map; webcam parity on 10 min of the operator | go if ≤ 2 px at a 256-px crop, R² ≥ 0.6, parity drop ≤ 0.1 R²; else drive the sheet from blendshapes through a fixed FLAME basis (coarser), stated |
| G7 | Months stability | fate flips per week, compartment count, BWT over 30 simulated days of chained sessions | go if BWT ≥ −0.01 nats per frame, weekly flips fall, and compartment count changes ≤ 10 % per simulated month after maturity; else raise the fate barrier or the anchor |
| G8 | Timing from the sheet | VAP metrics, Full-Duplex-Bench | go if no worse than published; else VAP drives the hazards and the sheet modulates them |
| G9 | Need effects learnable at fixed phase | §2.2 part 3 against a time-shuffled arm and a drain-off arm of equal capacity; decision variable: within-session slope of bidding after warmth bursts vs matched no-burst windows | go if the need arm beats both controls with CI excluding 0; else need gains freeze at an innate prior below 0.002 nats per frame, stated |
| G10 | Runtime | MLX latency at M = 2,432 | go if ≤ 15 ms per frame, p99 jitter ≤ 25 ms; else M = 1,216 |
| G11 | Developmental clock | maturation hours under the operator's first weeks (informational) | report; the operator may set the adult start |
| G12 | Attachment-like regimes | improvised repeat pairs split by answer and repair rate: hidden fraction at bid sites, its day-to-day CV, R_slow, trust | go if repeatedly unrepaired pairs show a higher hidden fraction with CI excluding 0 (E8 direction); else §4.9 is withdrawn as a prediction |
| G13 | Signed contact | improvised repeat pairs: matched-time share of the two sheets; correlation sign per species pair; runaway share | go if the share sits in 20–45 % for ≥ 70 % of pairs and some pairs show inverse linkage (CI excluding 0); else contact falls back to diffusive with a cap on γ_1 so the share stays ≤ 45 %, stated |
| G14 | Repair dose and carry-over | live still face with the operator (two minutes, then reunion); R decay after reunion vs prior repair count | informational before choice; after choice, go if negative carry-over lasts 1–10 min and shortens with repair count; else retune k_p, k_a within their boxes |
| G15 | Object constancy | V00 sessions with announced vs unannounced endings (transcripts) and live partings | informational; if S_ret cannot be learned from words and habit, c_obj = 0 (every absence leaks fully), stated |

**w_b's innate box** is [0.01, 0.3]: E5′ shows widening at both ends of it, with the lower edge of the window rising as boundaries weaken.
