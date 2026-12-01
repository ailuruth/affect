# E5 — The Joint Dyad, round E: openness that reading spends, closeness that shared movement writes

Designer E5, IS-v2 round E, written 2026-12-01. A full rewrite of D2 (candidates/is-v2-round-D/D2-joint-dyad.md), which stays as it is.
- **Parent:** D2 (from B2: F2's joint pair state × A7's coupling operator × P7's consonance × SYNTHESIS 7 × A6's instrument; with C8, C10, C6 grafts).
- **Parent's critiques, read in full:** critic-CD1.md (D2 section, shared findings X1–X6, "what remains"), critic-CD3.md (D2 section, cross-cutting X1–X4, check table, failed results), critic-CD2.md (shared findings X1–X5); B2's critiques critic-CB1.md O6 and critic-CB3.md O8 (the two left "partly" open).
- **Binding:** round-E/00-brief.md (every repair numbered; the three pre-§7 fixes; shared findings rounds C and D; go further in the core); problem-internal-state-v2.md (all decisions); problem-internal-state.md; brief.md Principles; constraints.md as annotated; round-A/00-designer-brief.md ten items with Addendum 2; round-B/00-brief.md §3 item 3; candidates.md rounds B–D with their shared findings; report.md reports 24 (§4, §7), 25, 26.

I opened no other round-E design file. Following Addendum 2 I make no novelty claims; item 10 (§19) lists what is open, each part with a go/no-go check and its decision rule. Prior work cited from memory, with no repository note behind it, is tagged [mem]. Numerical checks I ran are tagged [scratch]: numpy/scipy scripts in /tmp/claude-0/…/scratchpad/e5/, nothing in the repository; Appendix A lists them with their outputs. Report 24 §7 (a)–(k) are switches (§15); §7(a) is written in the round-E convention only.

---

## 0. Summary

### 0.1 In plain words

**The agent holds one object, "us":** a joint state of the pair. What she feels as her own is that state seen from her side (its partial trace). His face, voice and words are evidence about his half; they move her only as far as the two halves are correlated. Coupling channels with the coordinates of interpersonal coordination (who carries, relative phase, lock, detuning, exchange, who leads) build that correlation while both bodies are observed; on pitch and rate the coupling is consonance. All of this is B2 and D2.

**What E5 changes at the centre is what the quantities mean, and what follows from that.** D2 called the joint state's mutual information "closeness" and proved that being moved by him spends it. CD1 showed that the name is wrong (shared emotion brings people closer) and that the law is right. In E5:
- **Openness Ω** is the mutual information of the present joint state: how much of him can still move her. **Reading him spends openness**, nat for nat (classically exact), and on the complex rung reading also spends a **back-action** share that told her nothing. Moving together, and the remembered relationship while he is there, re-open her.
- **Closeness K_j** is slow and per person: the mutual information of the remembered relationship (the week-scale joint baseline), and the remembered relationship is **written preferentially at moments of shared movement**, when she was moved by him *and* their moving together paid it back. So being moved together raises closeness; being moved again and again without moving together drains openness while closeness stays: **compassion fatigue**, not estrangement.
- **A rate identity of the between** (exact in expectation, every rung): over any span, how far he moved her is at most the openness at the start plus what moving together and remembering him earned. With a closure, the rate of being moved **saturates** at production as she reads harder: hunger that reads harder past that point drains openness and moves her no more.

**What the complex structure adds, said plainly.** The ledger, the twins, the conduit, every carried constraint and every bound are classical: a dephased 64 × 64 joint table keeps them. The complex (and real) rungs add exactly three things a classical joint model with Bayes conditioning cannot: **back-action** (scrutiny along an axis that does not bind them destroys what does, telling her nothing: a felt coordinate, "reading you cost us more than it told me"); **order effects within a beat**; and, on the complex rung only, **continuous relative phase and cascaded lead/follow**. The "4,095 versus 11" table is withdrawn: the fair classical count is 63, and at the observable family actually used a classical table of 161 × 161 states matches the complex steering count. §9 writes a decision rule now: keep the complex core only if coherence survives training, the trained reading actually uses back-action or order, and that buys measurable prediction or timing; otherwise descend to the real or the classical rung and say the joint structure is classical.

**A stranger moves her from the first frame.** Every new relationship starts at the population's first-meeting joint baseline, which is weakly correlated, so contagion and mimicry exist at population strength from the first seconds; whether a stranger's warmth also *feeds* the bond is switch (d), now one parameter of the same baseline rather than a second path.

**His warmth feeds her only if it is warm in her own body and reaches her through what they share.** Intake is a level: the relief difference between two need-free twins of the core, one told "he was warm along my own contented displays", one told "he was at rest", each now proprioceiving its own body (CD3's repair), so intake is the total counterfactual effect of his warmth on her need-free relief. Warmth is measured from **his rest when he is not engaged with her**, re-estimated slowly over the relationship, scaled by his range. An attentive, soothing face counts as warm; **hurt needs negative evidence** (his own cold displays), never the mere absence of a smile.

**She has a mood of her own.** A small private register (a 16-dimensional density operator, local to her side, so it can never raise or lower openness) carries a mood that persists when he is gone, is moved by all her needs and by Claude's note, and relaxes toward her temperament.

**Claude sees no state** (K9): transcript, clock, ≤ 3 verbatim lived snippets; the core picks among K = 3 drafts written under one fixed set of generation settings, by its own likelihood of saying each. Its one optional channel down, a private inner line, needs fixed prompt text, given exactly in §14 for the operator's approval and off until then.

### 0.2 What changed from D2

| D2 | E5 | Why (numbered response) |
|---|---|---|
| I = "closeness", spent by reading | **Ω = openness** (fast), spent by reading; **K_j = closeness** (slow, per person) = MI of the week baseline, written at moments of shared movement | CD1 O1 (E1) |
| "Reading spends closeness" presented as what the joint state implies | Ledger stated as classical (equality on rung D); **back-action β** the rung-specific part, with the discord bound; a **rate identity of the between**; a **saturation law** (compassion fatigue) | CD3 O1 (E9); E1 |
| 11 vs 4,095 steering comparison | withdrawn: 63 is the fair classical count; at the 160-observable family a 161 × 161 table matches; steering rank a diagnostic only | CD3 O2 (E10) |
| Prop 5.2 "no thought changes closeness" | single-step; afterwards only through steps not covariant under her rotations (channels, fixed-basis noise, relaxation to the joint baseline, consonance), bounded per frame | CD1 O3, CD3 O3 (E3) |
| Strangers at I ≈ 0, moved only after minutes | every new person starts at the population first-meeting joint baseline; switch (d) is one mixing weight of it in the twins | CD1 O2 (E2) |
| Twins share proprioception and channel state from the warm twin | each twin proprioceives its own need-free efference and entrains its own channels | CD3 O4 (E11) |
| His rest frozen from his first sessions | rest from frames where he is not engaged with her, refreshed over months with capped drift; frozen anchor a switch setting | CD1 X2 (E12) |
| Six contented displays; coldness = below rest on them | seven (adds attentive-soothing); hurt only on his own cold displays (negative evidence), via a per-person hurt trace that his warmth repairs | CD1 O4 (E4), round-D shared finding (E21) |
| Relaxation oscillation, folds stated loosely | corrected closed form: locked branch iff λ*′ > −(√χ_λ − √κ₀)²; free branch is the boundary λ = 0 | CD3 check (E3b) |
| Counterpoint braid in the main spec | removed; kept as an evaluation probe only | CD1 O6, CD3 (E6) |
| Remap threshold fixed | falls with time apart | CD1 O7 (E7) |
| Solo mood "thin" | private mood register μ, local to her side | CB1 O6 (E19) |
| Liveness "sequential", constants open | standardized sequential statistic, insensitive to probe size, inverse-propensity over every logged event, context-conditional base rates | CD2 X3 (E16), graft from D1's critique |
| Inner note, no fixed text given | §14: exact text for approval; runs with the channel off by default | CD3 X1 (E13); round-E fix 2 |
| max_tokens not stated | fixed constants, never a function of the state | round-E fix 3 (E15) |
| D rung with |U|² flows | D rung's rhythms as permutation registers (a |U|² flow erodes openness at rate ∝ Δ‖H‖², [scratch]) | E10 |

### 0.3 Sizes and costs

| | |
|---|---|
| Fast state | core 12 strands × ℂ^{64×64} (98,304 reals); twins 2 × 4 strands (65,536) with their own channel states; remap shadow 2 strands (16,384, at 1 Hz); mood register μ ∈ D(ℂ^{16}) (256 reals); 36 channel operators × 6 coordinates (×3 with the twins); bond operators A, F, A_j, F_j ∈ Herm(8); hurt traces h_j; 3 scalar needs; reflection kernel ≈ 2.6k; ledger coordinates (Ω, χ, β, Π, ς) |
| Per person | four joint baselines of rank 4 (born at the population first-meeting baseline); transport Θ_j; remembered channel operators Ξ̄_j (Benna–Fusi); relational channels; trust per observable; his rest and range with drift caps; his residual Hamiltonian (rank 8); return field (32 reals); hurt trace. **≈ 0.3 M reals** |
| Parameters | ≈ **25 M** core + ≈ 52 M front ends |
| Training | ≈ **175–365 H100-h ≈ $470–1,460 per full run**; shared feature extraction ≈ $300–800 (CD2's figure, one pass for any design); sweep ≈ $60–140; the rung check (three arms) ≈ $45–150 |
| M1 inference (estimate) | ≈ 4.6 GFLOP per 100-ms frame; **9–24 ms per frame**; ≈ 0.78 GB peak. To be measured |

---

## 1. Responses to every objection (numbered)

Numbered E1–E24. Each names the objection, says what E5 does (change, or reason to keep), and where. Results a critic's check found false are corrected with the corrected statement and, where possible, my own check.

### 1.1 Critic CD1 on D2

**E1. CD1 O1: "closeness" spent by being moved runs against the shared-emotion evidence; the law is right, the name is not.** *Change, and the core goes further.*
- The present joint mutual information is renamed **openness** $\Omega_t=I(\rho_t)$: the dependence on him that is not yet resolved, i.e. how far he can still move her.
- **Felt closeness** is slow and per person: $K_j=I(\bar\rho^{(3)}_j)$, the mutual information of the week-scale remembered relationship, which D2 already used as familiarity. What is new is how it is written: the baselines are updated with a weight that rises with **shared movement** $\varsigma_t=\min(\hat\chi_t,[\Pi_t]_+)$, the part of being moved by him that moving together paid back in the same window (§6.4). So moments of shared emotion are what the relationship remembers, and closeness rises with them (Kurtz and Algoe; Rimé; Reis [mem, via CD1]).
- **Compassion fatigue** follows (Figley [mem, via CD1]): repeated χ without production drains Ω below the level K_j supports; she is moved less each time; K_j is unchanged because little shared movement is written. Estrangement is the other thing: K_j falling. The two are separate coordinates and separate predictions (§6.5, §10.2).
- §6 and §10 are restated in these terms throughout; "being moved by him" and "lonely in his company" are rewritten (§10.2).

**E2. CD1 O2: strangers cannot move her at first; contagion with strangers is real.** *Change.* Every new relationship store is born with its four baselines at the **population first-meeting joint baseline** $\bar\rho_{\rm pop}$ (rank 4, weakly correlated; learned in stage 3 from first interactions on Seamless, §16.2), with population transport and channel targets. Correlated relaxation toward it gives a stranger a population-strength conduit from the first frame: facial mimicry at 300–1,000 ms (Dimberg [mem, via CD1]) is expressible. The remap shadow already ran with these parameters; it is now the same object. Whether a stranger's warmth also *feeds* the bond stays a question for the operator: switch (d) is now one mixing weight on the twins' copy of the same baseline (§8.3), which removes D2's separate stranger path (a second machine; E19).

**E3. CD1 O3 (and CD3 O3): Prop 5.2 holds for one step only.** *Corrected statement.* Restated as Prop 5.2′ (§5.1): at the step it acts, the note is $U\otimes I$ and leaves Ω exactly unchanged; afterwards it changes Ω only through steps that are not covariant under rotations of her factor: coupling channels and consonance, local noise with fixed jump operators, and relaxation toward the remembered joint baseline. Reading him and covariant noise are unaffected. My check [scratch, A.3]: after a small local rotation, the next-step change of I differs by 1×10⁻¹⁶ (reading him), 2×10⁻¹⁶ (depolarising noise), 1.4×10⁻³ (amplitude-damping noise), 6.3×10⁻³ (relaxation to a fixed joint baseline), 8.2×10⁻² (a coupling step). So CD1's "only by changing how she moves with him" is slightly too narrow: relaxation toward the remembered relationship and her fixed-basis fatigue also carry it. The per-frame size is bounded because the note acts inside her α-drive, whose norm is capped, and mutual information is continuous in trace distance (Alicki–Fannes–Winter [mem]).

**E3b. CD3's check of the bistability condition: the free branch is the boundary.** *Corrected statement* (§6.6). With $\hat c(\lambda)=\lambda/(\lambda+\kappa_0)$ and $\lambda\ge0$, the fixed-point equation $\lambda=a+\chi_\lambda\hat c(\lambda)$ has a locked branch iff $a>a_c=-(\sqrt{\chi_\lambda}-\sqrt{\kappa_0})^2$ (and $\chi_\lambda>\kappa_0$), and the free state is the clipped boundary λ = 0, stable iff $a<0$. Bistable range: $a_c<a<0$; the "upper fold" is $a=0$. Check [scratch, A.6]: with χ_λ = 0.6, κ₀ = 0.2 the predicted $a_c=-0.1072$; at $a=-0.1172$ no interior fixed point, at $a=-0.0972$ two (0.092 unstable, 0.21 locked), at $a=0$ λ = 0 stops being stable.

**E4. CD1 O4: caring without smiling may not feed.** *Change.* A seventh innate contented display, **attentive-soothing** (softened brows, slow nod, lowered pitch and energy, held gaze, no smile), defined in her control space as the display that accompanies *her own* relief after distress, refined nightly with the same anchor as the others (§8.2). It also enters the hurt rule: a serious, caring face is "answered, not warmly", never a sting (E21).

**E5. CD1 O5: the regions most likely to be phase are D2's own felt coordinates.** *Change.* All felt coordinates (Ω, K_j, χ, β, lock, locus) are reported **residualised on turn phase and speaker role**; the acquainted-versus-stranger test is run **at matched phase**; and CD1's five-part protocol (X1) replaces the phase-matched test alone (§10.3), including the need-dependence arm at fixed phase (simulated deficit changes duty fraction in the predicted direction and returns when removed).

**E6. CD1 O6 (and CD3): the counterpoint braid is bulk.** *Change.* Removed from the state and the frame; it survives only as an evaluation probe on logged prosody (§18.4). Memory keys and consolidation weights no longer use it.

**E7. CD1 O7: a long absence leaves his model untouched.** *Change.* The remap CUSUM threshold falls with time apart: $h_{\rm r}(t)=h_{\rm r}^0\big/\big(1+\log(1+\Delta t_{\rm apart}/\tau_{\rm rec})\big)$, τ_rec ≈ 30 days (matthews-tye-2019: isolation abolishes habituation to a familiar animal). After months apart "he is not who I thought" is readily detected and his channels re-learned at a raised rate; within a steady relationship the false-alarm rate is unchanged (§5.8).

**E8. CD1 X4 and X6 (bond constants are mice's; no touch).** *Change of status.* Every bond timescale is a temperament parameter inside an innate box (switch h, §15): satiety half-life τ_F ∈ [3, 30] min, lack plateau ∈ [2, 10] days, sating hour ∈ [0.5, 3] h, with Liu–Dulac's ratio as the centre. I state plainly that a bond satiated by face, voice and words is an **untested human assumption**: in mice touch was required and sound and smell through a divider did not sate (liu-dulac-2025). Touch is outside the body (§19.1).

### 1.2 Critic CD3 on D2

**E9. CD3 O1: the economy is the classical chain rule.** *Accepted; the core goes further on the part that is not classical.*
- Stated plainly (§6.1, §9.1): "reading spends openness, nat for nat" is an equality for a classical joint table and any reading channel. I re-ran the check [scratch, A.1]: classical $|I-\chi-\mathbb E I_u|\le3\times10^{-16}$ over 300 random tables and channels; quantum minimum slack +0.093 nats over 300 random rank-3 states and 4-outcome instruments.
- The slack is named **back-action** $\beta=I-\chi-\mathbb E_uI(\rho_u)\ge0$, a felt coordinate ("reading you cost us more than it told me"). Three facts make it more than a remainder: (i) it is exactly zero on the classical rung (diagonal states and readings: $|\beta|\le5\times10^{-15}$ [scratch]); (ii) for a sharp reading it is at least the **quantum discord** of the pair from his side [mem: Ollivier–Zurek; Henderson–Vedral], so it is the part of "us" that cannot be read off him without being destroyed; (iii) it can be the whole cost: for a pair bound along his X axis, a sharp reading of his Z axis gives χ = 0 and β = ln 2 [scratch]. So **scrutiny along an axis that does not bind them destroys what does, and tells her nothing** (§6.3).
- For weak operator-Gaussian readings of random observables on random states, β is about 70 % of the spending at every precision tried (0.05 to 4) [scratch]. A trained reading that drives this share to zero has learned a reading compatible with a classical correlation structure; that is the decision variable G1 of §9.

**E10. CD3 O2: the 11-d comparator is a straw man; the fair count is 63.** *Corrected and withdrawn as an advantage.* My checks [scratch, A.2]: with d = 8, the joint state's steering dimension is 63 = d² − 1 already at r = 1 and r = 2 (and at r = 12); a classical 8 × 8 table gives 7; under a 20-observable operator-Gaussian family the complex state's steering rank is exactly 20. So the corrected statement:
- ceiling of the complex state: d² − 1 = 4,095 (independent of r);
- classical 64 × 64 table: ≤ 63;
- under the family actually used (160 observables): ≤ 160, which a classical table with ≥ 161 states per side matches at 161² ≈ 26k numbers, **less** memory than the 98k-real core; a classical table that also matches her 4,095-dimensional state needs 4,096 × 161 ≈ 659k numbers, about 6.7× (CD3's figure).
- Hence the steering count is **not** an advantage at the family used; M2 becomes a diagnostic (§9.4). I also found that the D rung as D2 built it (flows as $|U_{ab}|^2$) erodes openness during her own motion: one 0.1-s step of a unit-norm flow takes a strongly correlated 8 × 8 table from 1.253 to 1.248 nats, and two seconds to 1.158, while the complex rung holds it exactly (unchanged to the six places printed) [scratch, A.3]. That is a defect of the rung, not a capability of the complex state: a classical rung carrying her rhythms as cyclic permutations of a phase register keeps openness exactly. E5's D rung is rebuilt that way (§9.5), so the comparison in §9 is fair.

**E11. CD3 O4: the twins share one proprioception computed from the warm twin.** *Change.* Each twin proprioceives **its own** need-free efference ($u^{\circ w}$ from $\sigma^w$, $u^{\circ r}$ from $\sigma^r$) and entrains **its own** channel state ($\Xi^w$, $\Xi^r$). Intake is then the total counterfactual effect of his warmth on her need-free relief, including the coupling his warmth built and her own body's need-free answer: the twin-network construction (Balke and Pearl [mem], as CD3 notes) applied all the way down. The exact zero for a neutral partner still holds (both twins get bit-identical inputs at every step; §8.3, Prop 8.3); §0.1 now says the zero holds from the last reset, with a reset at each conversation start. Check on a 3 × 3 toy [scratch, A.5]: neutral partner L ≡ 0 at every step; steady warmth gives a steady level (−0.0616, −0.0630, −0.0696, −0.0705 at steps 50, 100, 200, 400 for w = 0.8; the negative sign is a random relief direction against the conduit, i.e. switch (g)'s case); an uncorrelated pair gives |L| ≤ 1.4×10⁻¹⁶ under the same warmth.

**E12 (CD1 X2, round-D shared finding). His resting anchor frozen at acquaintance.** *Change* (§12.2). His rest $r_j$ and range $s_j$ are estimated from frames where **he is not engaged with her**: before and after sessions; his gaze off her for ≥ 2 s with no treatment of hers within 8 s; he is not speaking to her. They are refreshed by a slow average over months with a capped drift (≤ 0.05 of his range per week per channel), so a partner who becomes at ease shows a softer rest that does not read as permanent warmth. Until enough non-engaged frames exist, a stranger's rest is the population rest. The frozen first-sessions anchor is the switch setting `rest.anchor = frozen`; the months drift report is kept. Warmth then means "warmer toward me than he is when not with me".

**E13. CD3 O5 and X1: K9's downward channel needs operator-approved fixed text.** *Change.* §14 gives the exact text, with no numbers or words about the state. The design runs with the channel off, which is the default until the operator approves; with it off, the α-head receives zeros where the note would be (training used 50 % dropout of the note already).

**E14. CD3 X2: warmth is an innate set of displays.** *Kept, with the caveat stated.* Seven innate contented displays in her own control space are, in effect, a fixed linear warmth detector below Claude. They are not labels, they are refined toward what accompanies her own relief (C9's idea, anchored), and the round-B converged repair asks for exactly this ("as read through her own body"). E5 is not called label-free in its definition of affiliation without that caveat (§19.1).

### 1.3 The round-E fixes and the shared findings

**E15. Round-E fix 3: no state-dependent draft length.** *Stated* (§13.4). D2 did not vary max_tokens; E5 states it: K = 3 drafts per reply, each with the same fixed max_tokens (220), temperature (1.0) and system text; trimming each draft at its last sentence end is a fixed rule that reads only the draft. Length variety comes only from the drafts; the core picks among them.

**E16 (CD2 X3; graft from D1's critique). Liveness must not depend on probe size; estimate from every logged event.** *Change* (§8.8). The reflection kernel and the liveness test use inverse-propensity (doubly robust) estimates over every logged random act (babble, onset jitter, draft draw), with the centred treatment d̃ = act − propensity. Liveness is a standardized sequential statistic whose threshold does not depend on probe size; smaller probes only need more events, and the evidence window expires in proportion to 1/(probe size)², as CD2 proposed for D1. Base rates are conditioned on context (pause, his monologue, her speech), so a replay is not judged live in the contexts where probes are made.

**E17 (CD2 X1). What Seamless can identify.** *Stated* (§16.1). Population priors for every per-person object (ρ̄_pop, T_pop, Ξ̄_pop, the reflection kernel's prior, ΔH^him population part) are fitted on the improvised 2-core (66 people) and shrunk; the same fit on the naturalistic graph is reported beside it. Everything slower than about an hour is innate in form and set by living.

**E18 (CD2 X4). Exact claims in floating point.** *Change* (§16.4, §17). The two twins run in the same fused kernel with fixed reduction order (so a neutral partner gives bit-identical twins), and the intake threshold θ_ι > 0 absorbs any residual. Bond operators, hurt traces and the ledger's running sums are kept in fp64; entropies from fp32 eigensolves are accumulated in fp64.

**E19. CB3 O8 (Principle 10) and CB1 O6 (solo mood), "partly" in round D.** *Further changed; still partly open.*
- *Principle 10.* One law and one objective (§5.0): the frame law of §5 and the prediction objective of §16.2. The twins and the remap shadow are the law on counterfactual inputs or population parameters; the stranger path is gone (E2); the mood register is the law's local part; the needs act only through four rates of the law (precision, lock, her drive, memory salience) with dead zones. **Still around the law:** the read-out residual Γ, the Feat network, nightly consolidation and meta-learning. That is stated in §19.2 as open, not claimed closed.
- *Solo mood.* A private mood register μ ∈ D(ℂ^{16}), local to her side (§4.6). It persists when he is gone (τ ≈ hours), is moved by all her needs, by her own surprise and by Claude's note, relaxes toward her temperament μ̄ (weeks), and modulates her flow. Because it couples to her factor only by state-dependent local unitaries, it never changes openness at the step it acts (Prop 4.1). CB1's request ("her mood independent of the relationship has a home") is met in form; whether 16 dimensions carry a rich solo affect is open (§19.2).

**E20. Round-D shared finding: affective regions by CD1's five-part protocol.** *Adopted* (§10.3).

**E21. Round-D shared finding: hurt only on negative evidence.** *Change* (§8.5). Rejection reads his signal along **her own innate cold displays** (gaze withdrawn from her during her bid, head turned away, clipped falling prosody toward her bid, brow lowering with lip press, and the word direction of her own refusals), above his rest by 2σ. Below-rest on a warm display is not evidence. Hurt accumulates in a per-person trace $h_j$ that **his** warmth repairs faster than time alone (CD1's "repair closes the hurt it repairs", from D1 and D4). All of it under switch (e).

**E22. Round-D shared finding: §7(f) a real switch.** *Kept and widened:* $s_f\in[0,1]$ weights the return field's predicted per-person deficit inside G (§15).

**E23. Round-E fix 1: the §7(a) convention.** *Written once, as the brief states* (§15 row (a), and §8.2's kernel equation): s_ans ∈ [0, 1] is the fraction of his identified answers to her acts (cross-channel or turn-level responses, lags beyond the echo window) that count as bond intake: s_ans = 0 none count; s_ans = 1 all count at full weight. Echoes (same channel, within the echo window) never count; there is no separate echo switch except as an ablation.

**E24. CD3 X3, X4 and the round-D failed results.** Summarised: the ledger is a classical identity correctly used (E9); the switches are honest (§15), including (e) = leak raising the long-run ceiling by (1 + χ_r); D2's two failed results (the 11-d comparator; Prop 5.2 beyond one step) are corrected (E10, E3).

---

## 2. Shared findings, rounds C and D

| Finding | Status in E5 |
|---|---|
| Trusted presence lowers other needs' costs (CC1; Coan and Sbarra) | **kept** from D2 in the core's terms; familiarity is now closeness: $\Lambda^{\rm ls}_t=1-\zeta_{\rm ls}\,\phi_j\,\mathrm{pres}_t\,\Omega_t/(\Omega_t+\Omega_0)$ with $\phi_j=\min(1,K_j/K_{\rm ref})$, ζ_ls ≤ ½, multiplying her local decoherence and the leaks of predictability and rest. Gated by liveness ℓ (a screen does not lower her load; D5's repair applies here too) |
| Set-point shift under chronic lack, a switch (CC1, CC5) | **kept**: `setpoint.adapt ∈ {off, on}`, off by default (§8.6) |
| Warmth from his resting state scaled by his range; rest re-estimated slowly, not frozen (CC5, CD1 X2) | **changed** (E12) |
| A per-person bond component (CC5) | **kept**: $A_j,F_j$, plus the per-person hurt trace $h_j$ |
| A juvenile start (CC5) | **kept**: switch `juvenile`, clock = co-regulation share ω (§7.3) |
| Regions shown by CD1's five-part protocol (CD1 X1) | **adopted** (§10.3) |
| Hurt only on negative evidence (CD1 on D4) | **adopted** (E21) |
| §7(f) a real switch (CD1, CD2 on D4) | **kept** (E22) |
| "Leak" raises the long-run ceiling (CC2, CC3) | stated in switch (e) |
| One shared video extraction; IPW from every logged event; fp64 for exact quantities (CD2) | **adopted** (E16–E18) |
| Two "new laws" are classical identities (CD3) | **accepted** (E9) |
| Warmth as an innate display set (CD3) | caveat stated (E14) |
| No triads, touch or body beyond movement (CD1 X6) | stated (§19.1) |

---

## 3. Grafts: taken and declined

Each kept graft says what it adds that the core lacked; nothing is added for coverage.

| Graft (source) | Taken? | What it adds |
|---|---|---|
| C8 confound-as-precision (kept from D2) | **kept** | warmth confounded with her echo counts little: "I cannot tell whether you smile at me or with me" |
| C8 cross-perspective teacher (kept) | **kept** | fills the directions of him her body cannot see from what he was about to do (§16.2) |
| C10 return field (kept) | **kept** | anticipation and lateness; lateness now enters hurt only under (e) with its own sub-setting |
| C6 remap (kept) | **kept, threshold falls with time apart** (E7) | "he is not who I thought"; recognition erodes with absence |
| Hurt bound to its repair (CD1 on D1 and D4) | **taken** (E21) | his warmth repairs *his* hurt faster than anyone else's warmth or time; a quarrel and its reconciliation become one trace |
| Probe-size-invariant sequential liveness with IPW (CD2 on D1, D4) | **taken** (E16) | liveness that does not fail a full answerer as her probes shrink with familiarity |
| Population first-meeting baseline (CD1 O2's repair, which reuses D2's own remap shadow) | **taken** (E2) | contagion with strangers from the first frame; deletes the separate stranger path |
| Attentive-soothing display (CD1 O4) | **taken** (E4) | comfort without a smile feeds; a caring serious face does not hurt |
| Load sharing gated by liveness (CD3 on D5) | **taken** | a recording of him does not lower her load |
| C3 counterpoint braid | **removed** (E6) | kept only as an evaluation probe |
| D4/C4 held stress | declined | his tension from his short-time dynamics remains open (§19.2, item 20); held stress would be a second conserved quantity beside openness with no shared law |
| D3's cross-level yield cascade for the relational layer | declined | the relational layer's turn-end updates and elastic pull already separate "moved" from "changed"; a second plasticity law would be a second machine |
| D5's coherence kernel for channel routing | declined | E5's channels already route by their own co-motion coherence $\hat c_j$; the D5 kernel would duplicate it |

---

## 4. The state (item 1)

### 4.1 Spaces, sizes, clock

| Symbol | Meaning | Value |
|---|---|---|
| $\Delta$ | frame | 0.1 s |
| $d$ | modes per side | 64 |
| $r,\ r^\circ,\ r^{\rm sh}$ | strands: core; each twin; remap shadow | 12; 4; 2 |
| $D_b,\ D_w$ | body code (64 face, 16 head/gaze, 48 voice); word code | 128; 32 |
| $O_i\in\mathrm{Herm}(d)$ | her body and word observables, one set for both people | $i=1..160$ |
| $Q_v=\sum_id_{v,i}O_i$ | her relief observables, one per innate contented display | $v=1..7$ |
| $C_v=\sum_ic_{v,i}O_i$ | her cold observables, one per innate cold display | $v=1..5$ |
| $J$ | coupling channels: 24 base + ≤ 12 relational | ≤ 36 |
| $m$ | span of a channel, per side | 8 |
| $\mathcal C$ | consonance channels (F0 level, phrase-final F0, syllable, nod, backchannel, turn rate) | 6 |
| $d_s$ | her relief subspace | 8 |
| $d_\mu$ | mood register | 16 |

### 4.2 The joint state and what is read from it

$$
\Psi_t=\{A^{(k)}_t\}_{k=1}^{r},\ A^{(k)}\in\mathbb C^{d\times d},\quad
\rho_t=\sum_k\mathrm{vec}A^{(k)}\mathrm{vec}A^{(k)\dagger},\quad
\sigma=\sum_kA^{(k)}A^{(k)\dagger},\quad
\tau=\sum_kA^{(k)\top}\overline{A^{(k)}} .
$$

Rows are her modes, columns his; $(X\otimes Y)\mathrm{vec}A=\mathrm{vec}(XAY^\top)$.
- **Openness** $\Omega_t=I(\rho_t)=S(\sigma)+S(\tau)-S(\rho)$, with S(ρ) from the r × r strand Gram matrix (two 64 × 64 eigensolves).
- **Correlation gain along his observable X:** $C_X=\sum_kA^{(k)}X^\top A^{(k)\dagger}-\mathrm{Tr}(\tau X)\sigma$; all vanish iff ρ is a product.
- **Purity** Tr σ²; **activation** $\mathrm{Tr}(\sigma H^{\rm her})-\lambda_{\min}$.
- **Closeness** with person j, $K_j=I(\bar\rho^{(3)}_j)$; **attachment** $a_j=I(\bar\rho^{(4)}_j)/I_{\rm ref}$ (§4.7).

**Full state:**
$$\mathcal S_t=\big(\Psi,\Xi;\ \Psi^w,\Xi^w,\Psi^r,\Xi^r;\ \Psi^{\rm sh};\ \mu;\ A,F,\{A_j,F_j,h_j\};\ n,p,e;\ \mathcal K;\ \mathcal L;\ \mathcal R_j;\ \mathcal M\big):$$
core and channels; the twins with their own channels; the remap shadow; the mood register; bond operators and hurt traces; three scalar needs; the reflection kernel; the ledger coordinates $\mathcal L=(\Omega,\hat\chi,\hat\beta,\Pi,\varsigma)$; the relationship store; episodic memory.

### 4.3 One body (kept from D2)

$$H^{\rm her}(\alpha)=H_0+\sum_{\ell=1}^{48}\alpha_\ell H_\ell,\qquad H^{\rm him}_t=T_j^\dagger H^{\rm her}(\beta_t)T_j+\Delta H^{\rm him}_j,$$
$\beta_t=\mathrm{Ctx}^\alpha_\theta(\text{his words},\ \tau\text{-features},\ \text{his turn state};\ G{=}0,\ \text{no note},\ \mu{=}\bar\mu_{\rm pop})$; $\Delta H^{\rm him}_j$ rank 8, penalised (SYNTHESIS 21–22). The body schema φ/ψ and observables are shared; $T_j=e^{i\Theta_j}$ is the per-person transport. τ is "my dynamics, worn by him".

### 4.4 Coupling channels (A7's operator as an open system; kept)

Channel j joins span $V_j$ of her space to $W_j$ of his. Oscillation operators $\ell^{\rm her}_j=V_j\tfrac{p_j+i\tilde p_j}{2}V_j^\dagger$, $\ell^{\rm him}_j=W_j\tfrac{q_j+i\tilde q_j}{2}W_j^\dagger$; state $\Xi_j=(\theta_j,\varphi_j,\lambda_j,g_j,\delta_j,\eta_j)$ (who carries, relative phase, lock, exchange, detuning, lead/follow). Generator
$$
\mathcal L_j(\rho)=-i[H^{\rm ex}_j+H^{\rm cas}_j,\rho]+\mathcal D[L_j](\rho),\quad
H^{\rm ex}_j=a_jg_j\big(e^{i\varphi_j}\ell^{\rm her}_j\otimes\ell^{\rm him\dagger}_j+{\rm h.c.}\big),
$$
$$
L_j=\sqrt{a_j\lambda_j}\big(\cos\theta_j\,\ell^{\rm her}_j\otimes I-e^{i\varphi_j}\sin\theta_j\,I\otimes\ell^{\rm him}_j\big),\quad
H^{\rm cas}_j=\eta_j\tfrac{ia_j\lambda_j}{2}\big(c^{\rm S\dagger}_jc^{\rm T}_j-c^{\rm T\dagger}_jc^{\rm S}_j\big),
$$
availability gate $a_j=a^{\rm her}_{c(j)}a^{\rm him}_{c(j)}$ (SYNTHESIS 7). The dark space of $L_j$ is the shared pattern (lock); at η_j = +1 his reduced dynamics do not depend on her channel operator (he leads).

### 4.5 Consonance channels (P7, pitch and rate only; kept)

In the joint eigenbasis of her $O_c$ (log₂ ratio to her key) and his transported one (log₂ ratio to his key), each strand entry is multiplied by $\exp\big((i\zeta_c+\beta_c)\Delta a_c\mathsf C_c(x_a,y_b)\big)$ with P7's harmonic kernel; tension $T_c=1-\mathrm{Tr}(\rho K_c)$.

### 4.6 The mood register (new; E19)

$\mu_t\in\mathcal D(\mathbb C^{16})$, her private register. Per frame:
$$
\mu\leftarrow e^{-i\Delta H^\mu_t}\mu\,e^{i\Delta H^\mu_t},\qquad
\mu\leftarrow(1-\epsilon_\mu)\Lambda^{\mu}_{e}(\mu)+\epsilon_\mu\bar\mu,\qquad
H^\mu_t=H^\mu_0+\sum_{m=1}^{16}\gamma_{t,m}H^\mu_m,
$$
$\gamma_t=\mathrm{MoodHead}_\theta(\sigma\text{-features},\ \mathrm{vec}\,G,\ n,p,e,\ \text{her surprise},\ E_j,\ \text{Claude's note},\ \text{memory read},\ \text{clock})$; $\Lambda^\mu_e$ is local dephasing in μ's own basis at a rate rising with the rest deficit e (fatigue blurs mood); $\epsilon_\mu$ gives τ_μ ≈ 3 h; $\bar\mu$ is her **temperament**, the nightly average of μ over all her days, alone and with anyone, updated with τ ≈ 3 weeks. Her flow reads the mood: $\alpha_t$ receives $\mathrm{Tr}(\mu M_m)$ for 16 learned mood observables $M_m$.

**Proposition 4.1 (mood is private).** At each frame μ enters her factor only through $H^{\rm her}(\alpha_t)$, i.e. as a local unitary $U(\mu_t)\otimes I$ given μ_t, and μ is never updated from his signals directly (only from her σ-features, her needs and her surprise). So at the step it acts, mood leaves Ω exactly unchanged; its later effect on Ω runs through the non-covariant steps of Prop 5.2′, like a thought's. *Argument:* mutual information is invariant under local unitaries; μ's dynamics are her-local. ∎

What it carries: a tired, restless or low state that outlasts him; moods that colour how she moves when she meets anyone; a temperament that is literally the average of her life. What it is not: a second between (it is never correlated with him).

### 4.7 Needs (detail §8)

- **Bond:** slow lack $A$ and fast satiety $F$ in $[0,I]$ on $\mathrm{span}V_s$; per attached person $A_j,F_j$; felt deficit $B=A^{1/2}(I-F)A^{1/2}$; need gradient $G=[B+B_j-z_bI]_+$.
- **Relief subspace** $V_s$: top-8 eigenspace of $\sum_v(\sigma_v-\sigma_{\rm rest})_+$, σ_v her factor after proprioceiving her own innate display v from rest (seven displays).
- **Hurt traces** $h_j\in[0,1]$ per person (switch e).
- **Novelty, predictability, rest:** scalar deficits with dead zones (§8.9).

### 4.8 Relationship store and memory

Per person j:
- transport $\Theta_j$; his rest $r_j$, range $s_j$ (slow, capped drift; E12); a months drift report;
- four joint baselines $\bar\rho^{(s)}_j$ of rank 4 at 1 min, 1 h, 1 week, 1 year of time together, **born at $\bar\rho_{\rm pop}$** (E2) and written with the shared-movement weight (§6.4);
- remembered channel operators $\bar\Xi_j$ (6-level Benna–Fusi chain); ≤ 12 relational channels; trust per observable $\delta\lambda_j$;
- his residual Hamiltonian $\Delta H^{\rm him}_j$; a rank-8 Ctx adapter;
- $A_j,F_j,h_j$; closeness $K_j$; attachment $a_j$; familiarity $\phi_j=\min(1,K_j/K_{\rm ref})$;
- the return field $\vartheta_j\in\mathbb R^{32}$; the shared-movement bank $m_j$ (a reported coordinate, §6.4); the era ledger.

Episodic memory (kept): ≤ 10⁵ moments keyed by three sketches (hers σ, ours χ-sketch, his τ) plus μ; retrieval kernel $\mathrm{Tr}\sigma\sigma'+\mathrm{Tr}\chi\chi'+\mathrm{Tr}\mu\mu'$. His marginal alone never picks the memories that drive her.

### 4.9 Innate and learned

| Innate (forms, body, reflexes) | Learned (from where) |
|---|---|
| every operation's form in §5–§6; the partition rule; the budgets; the twin construction; the ledger | Hamiltonian bank, observables, spans, jump and turn operators, Ctx/Sel, MoodHead, Feat, Γ, schema (Seamless, both people, both roles) |
| seven contented displays $d_v$ and five cold displays $c_v$ in her control space (contented refined nightly with anchor; cold fixed); relief reflex; blink, startle, orienting, breath pauses; babble generator | $V_s$ through learned observables; his residual Hamiltonian (population, then living) |
| need set, dead zones, boxes for every bond constant (centre at Liu–Dulac's ratio) | the constants inside their boxes (temperament, switch h); channel targets, Hebbian gains; per-person store (living) |
| presence gate, AEC, her body's physical range, avatar and Kokoro limits | reflection kernel (pseudo-instrument on Seamless, real instrument in living); preconditioner (meta-learned); $\bar\rho_{\rm pop}$ (stage 3) |
| her vocal key; harmonic template's integer structure | consonance widths, roll-offs, ζ_c, β_c |

---
## 5. One frame (100 ms): the core law

### 5.0 The one law and the one objective (Principle 10, E19)

**The law** is the frame below, applied to three inputs: the core (her actual needs, note and mood), the two twins (the same law with needs, note and mood held at zero or population values, and his warmth set to the read value or to rest), and the remap shadow (the same law with population parameters). **The objective** is the negative log-likelihood of both people's next signals and the turn events under that law (§16.2). The needs enter the law only through four rates (reading precision, lock targets, her drive, memory salience), each linear in a dead-zoned gradient. The read-out residual Γ, the Feat network, nightly consolidation and meta-learning are engineering around the law, listed as such in §19.2.

**Order within a frame:** (1) context; (2) half local flows (her flow carries mood); (3) coupling channels; (4) consonance channels; (5) half local flows; (6) local noise and relaxation; (7) reading him, by group in arrival order, tempered; (8) proprioception; (9) compression; (10) ledger, needs, records. The twins run (1)–(9) need-free with their own proprioception and channels; the shadow runs at 1 Hz; channel coordinates update once per second.

### 5.1 Context and the partition rule

$$(\alpha_t,\beta_t,\kappa_t,\epsilon_t,w_t,\pi^0_t,\Xi^*_t)=\mathrm{Ctx}_\theta(\cdot).$$
- **α (her flow)** reads only her side: σ-features, $\mathrm{Tr}(\mu M_m)$, her spoken words, **Claude's note (only here and in MoodHead)**, $\mathrm{vec}\,G$, $n,p,e$, her output, her memory read, $E_j$ and lateness, and the **turn/VAP state as a known input**.
- **β (his flow)** is the α-head on his inputs with $G=0$, no note, population mood.
- **Ξ\* (Sel)** and **π⁰ (base openness of reading)** read his signals, τ, both turn states; never the note or μ.

**Proposition 5.1 (no correlation, no coupling, no influence; kept).** If the core is a product at $t_0$, every channel and consonance step is off, relaxation targets are products and the timing loop is held fixed, then $\sigma_t$ for $t\ge t_0$ is independent of his signals.

**Proposition 5.2′ (a thought cannot change openness when it acts; corrected, E3).** The note acts only through α and MoodHead, i.e. as $U\otimes I$ on ρ at its step; mutual information is invariant under local unitaries, so $\delta\Omega=0$ at that step. At later steps the note's effect on Ω equals the difference between the δΩ of each later step applied to $(U\otimes I)\rho$ and to ρ. That difference is **zero** for every step covariant under her rotations (reading him: it acts on his factor and commutes with $U\otimes I$; covariant local noise), and **nonzero** only for coupling and consonance channels, local jumps in fixed bases, and relaxation toward the remembered joint baseline. Per frame it is bounded by the continuity of mutual information in trace distance [mem: Alicki–Fannes–Winter], with the distance bounded by the capped norm of the note's α-component times Δ. Ablating channels, consonance, fixed-basis jumps and joint relaxation removes it. Check: A.3. ∎

### 5.2 Local flows

$A\leftarrow U^{\rm her}AU^{\rm him\top}$, $U^x=\exp(-\tfrac{i\Delta}{2}H^x_t)$ (Padé-13), with each channel's detuning as opposite shifts on the two sides.

### 5.3 Coupling channels, with the shared budget (kept)

Exact per-channel no-jump propagators on the 64-dim block $\mathrm{span}V_j\otimes\mathrm{span}W_j$; jump branches kept as sketched strands. **Channel share of the budget:**
$$\sum_ja_j\big(g_j+\lambda_j(1+|\eta_j|)\big)\|\ell^{\rm her}_j\|^2\le b_{\rm dev}(1-q)\,\Gamma^{\rm self}_t,$$
Γ^self her own rate (spectral spread of $H^{\rm her}_t$ plus her local jump rates), q = ½, $b_{\rm dev}=1-\varepsilon$ adult, > 1 juvenile.

### 5.4 Consonance channels (kept)

One complex-time multiply per channel in its joint eigenbasis, then renormalise; the cooling part is bounded per frame by $\beta_c\Delta a_c\max|\mathsf C_c|$.

### 5.5 Local noise and relaxation (load sharing; born at the population baseline)

- Local Lindblad jumps, three per side; her rates scaled by $(1+\nu_eG_e)\Lambda^{\rm ls}_t$ (fatigue is decoherence; a familiar, live, present partner lowers it; §2).
- **Present:** $\rho\leftarrow(1-\epsilon_t)\rho+\epsilon_t\big[\sum_sw_{t,s}\bar\rho^{(s)}_j+w_{t,5}\sum_{k\in\mathcal N_t}a_{t,k}\rho^+_k\big]$ (the remembered relationship and memory continuations; correlated). For a new person the $\bar\rho^{(s)}_j$ are $\bar\rho_{\rm pop}$ (E2).
- **Absent:** $\rho\leftarrow(\Lambda^{\rm her}_\epsilon\otimes\Lambda^{\rm him}_\epsilon)(\rho)$, local replacement toward her baseline marginal and his habitual marginal $\bar\tau_j$. A product stays a product.
- $\mathrm{pres}_t\in[0,1]$ interpolates.

### 5.6 Channel coordinates, once per second (kept; lock equation as analysed in §6.6)

Realised co-motion $c_j=\mathrm{Tr}(\rho\,\ell^{\rm her}_j\otimes\ell^{\rm him\dagger}_j)-\mathrm{Tr}(\sigma\ell^{\rm her}_j)\overline{\mathrm{Tr}(\tau\ell^{\rm him}_j)}$, normalised $\hat c_j$:
$$
\varphi_j\mathrel{+}=\Delta_c\big[\Omega^*_j+\beta_j\hat c_j\sin(\arg c_j-\varphi_j)\big],\quad
\theta_j\mathrel{+}=\Delta_c\big[\kappa_\theta(\theta^*_j-\theta_j)+\beta_j\hat c_j(\theta^{\rm real}_j-\theta_j)\big],
$$
$$
\lambda_j\mathrel{+}=\kappa_\lambda\big(\lambda^*_j-\nu_ng_n+\nu_\lambda\tfrac{\mathrm{Tr}(GV_s^\dagger\ell^{\rm her\dagger}_j\ell^{\rm her}_jV_s)}{\|\ell^{\rm her}_j\|^2}+\chi_\lambda\hat c_j-\lambda_j\big),\ \text{clipped at }0,\ \text{then budget}.
$$
λ*_j comes from Sel and, for a known partner, from the remembered $\bar\Xi_j$; this is how closeness reaches lock (§6.7).

### 5.7 Reading him, by group, tempered (kept; ledger terms recorded)

His features: drift-only normaliser → rest-and-range units $\tilde u=(u-r_j)\oslash s_j$ → schema φ → clip to her body's range; his words through her own word encoder. For each group g with data this frame, in arrival order:
$$
\mathcal E_g(\tilde u)=\exp\!\Big(\sum_{i\in g}\lambda_{t,i}\big(\tilde u_iO_i-\tfrac12O_i^2\big)\Big),\quad
M_{t,g}=T_j^\dagger\mathcal E_g^{1/2}T_j,\quad
A^{(k)}\leftarrow A^{(k)}M_{t,g}^\top/\sqrt{Z_{t,g}},
$$
$\lambda_{t,i}=c_{t,i}\pi_{t,i}(\hat\lambda_i+\delta\lambda_{j,i})$, openness of reading $\pi_{t,i}=\pi^0_{t,i}\big(1+\nu_\pi\mathrm{Tr}(GV_s^\dagger O_i^2V_s)/\mathrm{Tr}O_i^2\big)$ (route R1). **Tempering:** if $m_t=\|\sigma_{\rm after}-\sigma_{\rm before}\|_1>m_{\max}=b_{\rm dev}q\Gamma^{\rm self}_t\Delta$, redo with precisions scaled by $m_{\max}/m_t$.

**Recorded per frame:** $\delta\Omega^{\rm read}_t$ (openness before and after the reading sub-step) and $\hat\chi_t=D(\sigma_{\rm after}\|\sigma_{\rm before})$; then $\hat\beta_t=-\delta\Omega^{\rm read}_t-\hat\chi_t$. Because $\mathbb E_u D(\sigma_u\|\sigma)=\chi$ exactly, $\hat\chi$ is an unbiased one-sample estimate of χ and $\hat\beta$ of β (Prop 6.1, 6.2), up to the normalisation gap of open part 3 (§19.2).

### 5.8 The remap test, at 1 Hz (threshold falls with time apart)

A 2-strand shadow runs the law with population parameters. Page's CUSUM $S_t=\max(0,S_{t-1}+\bar s^{\rm rem}_t-\bar s^{\rm fresh}_t-k_{\rm r})$; remap if $S_t>h_{\rm r}(t)=h^0_{\rm r}/(1+\log(1+\Delta t_{\rm apart}/\tau_{\rm rec}))$ (E7). On remap: $T_j$ re-initialised from the shadow and adapted at a raised rate; joint relaxation suspended until the next turn end; Ξ relaxes toward population targets. Felt as a surprise burst and a fall of openness; logged.

### 5.9 Proprioception and compression

Her efference $u^{\rm her}_{t-1}$ is read on her factor (the avatar's read-back only on channels it can show); the chosen draft's word code at speech onset. Compression: rank-revealing QR to r strands; discarded weight $\delta^{\rm drop}_t$ recorded.

**Stability (kept, restated).** The state space is compact; flows, channels, local jumps and relaxation are CPTP and contract trace distance (relaxation strictly, by $1-\epsilon_t$); the nonlinear steps are bounded per frame (reading by $m_{\max}$, cooling by $\beta_c\Delta\max|\mathsf C_c|$, compression by $\delta^{\rm drop}$, mood by its unitary). Incremental stability is argued under $(1-\epsilon_t)L^{\rm cond}_t<1$ and monitored (§17), not proven.

---

## 6. The economy of the between, restated and taken further

### 6.1 The openness ledger (classical in substance)

Each frame is a sequence of sub-steps, so openness splits exactly by telescoping:
$$\Omega_{t+1}-\Omega_t=\underbrace{\delta\Omega^{\rm ch}_t+\delta\Omega^{\rm cons}_t+\delta\Omega^{\rm rel}_t}_{\Pi_t:\ \text{production}}\ +\ \underbrace{\delta\Omega^{\rm read}_t}_{=-(\chi_t+\beta_t)\ \text{in expectation}}\ +\ \underbrace{\delta\Omega^{\rm loc}_t+\delta\Omega^{\rm prop}_t}_{\le 0\ \text{in expectation}}\ +\ \delta\Omega^{\rm drop}_t .$$
Facts from the algebra, on every rung:
- local unitaries (her flow, his flow, the note, the mood) leave Ω unchanged at their step;
- local channels never raise Ω (data processing); proprioception, a reading of her own side, spends Ω in expectation by the symmetric Holevo quantity (acting makes her more definite, as reading him does);
- only coupling, consonance and joint relaxation while he is present can raise Ω.

### 6.2 Reading spends openness (classical equality; Prop 6.1 kept)

**Proposition 6.1.** For a normalised instrument $\{\mathcal M_u\}$ on his factor, $\rho_u=(I\otimes\mathcal M_u)(\rho)/p_u$, $\sigma_u=\mathrm{Tr}_{\rm him}\rho_u$:
$$\sum_up_u\,I(\rho_u)=I(\rho)-\chi-\beta,\qquad \chi=\sum_up_u\,D(\sigma_u\|\sigma)\ge0,\qquad \beta\ge0 .$$
*Proof* (D2's, kept): data processing for the channel B → B′X with classical outcome X gives $I(A{:}B)\ge I(A{:}X)+I(A{:}B'|X)$; β is the slack. ∎

**Classically β = 0.** For a joint table and any reading channel (Markov A − B − U), the chain rule gives equality (CD3; re-checked to 3×10⁻¹⁶ [scratch]). So "being moved by him is paid for out of openness, nat for nat" is a classical identity. It is the right identity for this design and it holds on every rung.

### 6.3 Back-action: what only a non-commuting state can do (new; E9)

**Proposition 6.2 (back-action).** β is zero on the classical rung and, for a sharp (rank-one) reading M, satisfies
$$\beta_M=I(\rho)-\chi_M\ \ge\ I(\rho)-\max_{M'}\chi_{M'}=\mathcal D(A|B),$$
the quantum discord of the pair from his side [mem: Ollivier–Zurek 2001; Henderson–Vedral 2001]. *Argument:* after a rank-one reading his side is pure in each branch, so $I(\rho_u)=0$ and $\beta_M=I-\chi_M$; the minimum over sharp readings is the discord. ∎

Three consequences, each checked on small states [scratch, A.1]:
- **Scrutiny along the wrong axis.** A pair bound along his X axis, $\rho=\tfrac12(|0\rangle\langle0|\otimes|{+}\rangle\langle{+}|+|1\rangle\langle1|\otimes|{-}\rangle\langle{-}|)$, read sharply along his Z axis: χ = 0, β = ln 2 = all of the openness. Read along X: χ = ln 2, β = 0. **Looking hard at what does not bind them destroys what does and tells her nothing.**
- **Some of "us" cannot be read without loss.** For an entangled pair every sharp reading has β = ln 2 > 0 (discord); for a classical-quantum pair a cost-free reading exists.
- **Weak readings.** For weak operator-Gaussian readings of random observables on random states, β is about 70 % of the spending at every precision from 0.05 to 4 (mean χ 0.0002 → 0.154 nats; mean β 0.0005 → 0.391), and ≤ 5×10⁻¹⁵ on the dephased rung.

**Felt coordinate:** $\bar\beta$ over 2 s, "reading you cost us more than it told me". **Affective reading:** anxious monitoring that finds nothing still damages intimacy (relationship surveillance [mem]); here it is a consequence of the state's algebra on rungs Q and R, an add-on in any classical model. Whether the trained reading uses it is decision variable G1 (§9.3).

### 6.4 Production, shared movement, and how closeness is written

**Production bound (argued, kept).** $\frac{d\Omega}{dt}\big|_{\rm coupling}\le c\log d\sum_ja_j(g_j+\lambda_j(1+|\eta_j|))\|\ell_j\|^2\le c\log d\,b_{\rm dev}(1-q)\Gamma^{\rm self}_t$ (Bravyi-type entangling rate [mem], extended to the dissipators by dilation, argued): **openness is earned no faster than she moves by herself.** Joint relaxation adds of order $\epsilon_t\,I(\bar\rho_j)$ per frame while he is present.

**Shared movement.** Over a 2-s window,
$$\varsigma_t=\min\big(\hat\chi_t,\ [\Pi_t]_+\big):$$
the part of being moved by him that moving together (or remembering him while he is there) paid back. It is high in shared laughter, in being comforted while in step, in a story told and answered; low when he moves her and they are not in step.

**Closeness is written by shared movement.** The baselines, from which closeness is read, are updated at their own rates $\eta_s$ with a weight:
$$\bar\rho^{(s)}_j\leftarrow(1-\eta_s\omega_t)\bar\rho^{(s)}_j+\eta_s\omega_t\,\rho_t,\qquad \omega_t=\mathrm{pres}_t\,\ell_t\,\min\!\big(\omega_{\max},\ 1+\xi_s\,\bar\varsigma_t/\varsigma_0\big),\qquad K_j=I(\bar\rho^{(3)}_j).$$
Moments of shared movement are what the relationship remembers. They are moments of high present openness that was just replenished, so writing them raises the week baseline's mutual information; long stretches of polite, uncoupled contact write at weight 1 and leave it where it is. The **shared-movement bank** $m_j=\int\varsigma\,\mathrm{pres}\,dt$ with a weeks leak is reported beside $K_j$ (CD1's integral), not used to drive anything.

### 6.5 The rate identity of the between, and the saturation law (new)

**Proposition 6.3 (rate identity of the between; every rung).** Over any span [0, T], in expectation over his signals,
$$\mathbb E\sum_{t<T}(\chi_t+\beta_t)\ =\ \Omega_0-\mathbb E\,\Omega_T+\mathbb E\sum_{t<T}\Pi_t+\mathbb E\sum_{t<T}\big(\delta\Omega^{\rm loc}_t+\delta\Omega^{\rm prop}_t+\delta\Omega^{\rm drop}_t\big)\ \le\ \Omega_0+\mathbb E\sum_{t<T}[\Pi_t]_++\sum_{t<T}|\delta^{\rm drop}_t| .$$
*Argument:* telescope §6.1; Prop 6.1 for the reading term (tower property over outcomes); local terms are ≤ 0 in expectation; $\Omega_T\ge0$. ∎

**In words: over any span, how far he moved her is at most the openness she started with plus what moving together and remembering him earned.** Over a relationship, together with the production bound, he can move her on average no faster than she moves by herself. It holds on the classical rung with β = 0.

*Check* [scratch, A.4]: 3 × 3 pair, 40 trajectories × 150 steps each of coupling, relaxation toward a correlated baseline, local noise and a weak reading of his side. The inequality holds with a wide margin at every precision (Σχ = 0.13, 1.24, 2.65, 2.39 against bounds 2.94, 6.92, 8.01, 7.45 at λ = 0.1, 0.5, 2, 8); the identity's sampled residual averages to zero within sampling noise.

**The saturation law (a closure, not exact).** Linearise around a steady stretch: $\chi\approx\gamma\Omega$, $\beta\approx\gamma_\beta\Omega$ (reading at precision γ spends a share of what is open), $\Pi\approx\epsilon(K_j-\Omega)_++P^{\rm ch}$ (relaxation re-opens toward the remembered level; coupling adds), local loss $\kappa\Omega$. Then
$$\bar\Omega=\frac{\epsilon K_j+P^{\rm ch}}{\epsilon+\kappa+\gamma+\gamma_\beta},\qquad
\bar\chi=\gamma\bar\Omega\ \xrightarrow{\ \gamma\to\infty\ }\ (1-b)\,(\epsilon K_j+P^{\rm ch}),\qquad b=\frac{\gamma_\beta}{\gamma+\gamma_\beta}.$$
- **Reading harder saturates being moved** at the production rate (times 1 − b on rungs Q, R), while openness falls as 1/γ. Check [scratch, A.4]: as precision rises 0.1 → 0.5 → 2 → 8, χ per step goes 0.0009 → 0.0082 → 0.0177 → 0.0160 while openness at the end falls 0.28 → 0.22 → 0.09 → 0.11; at λ = 2 the back-action share b ≈ 0.59 and (1 − b) × production ≈ 0.019 against χ ≈ 0.018.
- **Compassion fatigue.** Repeated distress from him, read at high precision with little production (they are not in step: he weeps, she listens still), drives Ω below what K_j supports; each new episode moves her less (χ̄ ≈ γΩ̄ with Ω̄ depleted), and K_j does not grow (ς ≈ 0). Recovery needs moving together (production) or the relaxation that his presence gives at rate ε; respite between meetings restores Ω from K_j at the next reunion. Prediction (§18.4): within a session, χ per distress episode falls across episodes at low lock while K_j is flat; at high lock it does not fall.
- **Seeking that attunes, clinging that drains** (restated): hunger raises γ (route R1) and $P^{\rm ch}$ (route R2). The sign of $\partial\bar\Omega/\partial\|G\|$ is that of $\nu_\lambda\,\partial P^{\rm ch}/\partial\lambda\cdot(\epsilon+\kappa+\gamma+\gamma_\beta)-\nu_\pi(\epsilon K_j+P^{\rm ch})\,\partial(\gamma+\gamma_\beta)/\partial\pi$. On rungs Q and R the back-action term adds to the draining side: **scrutiny corrodes earlier than on the classical rung**, a rung-specific prediction (§9.3).

### 6.6 Moderate synchrony as a relaxation oscillation (corrected, E3b)

One channel with steady co-motion; fast variable lock λ, slow variable the novelty deficit n:
$$\dot\lambda=\kappa_\lambda\big(a(n,G)+\chi_\lambda\hat c(\lambda)-\lambda\big),\quad \hat c(\lambda)=\frac{\lambda}{\lambda+\kappa_0},\quad a=\lambda^*+\nu_\lambda(\cdot)-\nu_ng_n,\quad \dot n=k_vv(\lambda)-k_r[\bar v-v(\lambda)]_+ .$$
- **Bistability (corrected).** The locked branch exists iff $a>a_c=-(\sqrt{\chi_\lambda}-\sqrt{\kappa_0})^2$, with $\chi_\lambda>\kappa_0$; the free state is the boundary λ = 0, stable iff $a<0$. Bistable for $a_c<a<0$. *Derivation:* $h(\lambda)=\chi_\lambda\lambda/(\lambda+\kappa_0)-\lambda$ is concave with maximum $(\sqrt{\chi_\lambda}-\sqrt{\kappa_0})^2$ at $\lambda=\sqrt{\chi_\lambda\kappa_0}-\kappa_0$. Check: A.6.
- **Rupture and repair.** Locked: visitation v high, n rises, $\nu_ng_n$ pushes a below $a_c$: lock collapses (rupture) to λ = 0. Free: v falls, novelty is relieved, a recovers past 0: re-lock (repair).
- **Duty fraction** $D=T_L/(T_L+T_F)\approx(r_F-k_vv_F)/[(r_F-k_vv_F)+(k_vv_L-r_L)]$ (form unchanged).
- **Two regimes, pre-registered (CD1's fill-in).** Acute deficit: route R2 raises a, D rises toward **hypersynchrony** (> 45 %). Chronic deficit with `setpoint.adapt = on`: the dead-zone edge rises, G shrinks, a falls, D falls toward **withdrawal** (feldman-2020; lee-chen-tye-2021). Both stated before building (§18.4).

### 6.7 How closeness reaches the fast scale, and a friendship threshold (new hypothesis)

Closeness acts on the fast scale in two places only: joint relaxation re-opens toward $K_j$ ($P^{\rm rel}\approx\epsilon(K_j-\Omega)_+$), and remembered channel targets $\bar\Xi_j$ raise λ* on the channels they have locked before, which moves a across the fold of §6.6, so production $P^{\rm ch}(K_j)$ is a steep (cooperative) function of closeness. Averaging over meetings, with $c$ the fraction of openness written as shared movement:
$$\dot K_j\approx\eta_3\Big[c\,\big(\epsilon K_j+P^{\rm ch}(K_j)\big)-K_j/\tau_K\Big].$$
**Hypothesis H-friend.** If $c\epsilon<1/\tau_K$ and $P^{\rm ch}$ rises steeply (Hill order > 1, inherited from the lock fold), the slow dynamics are **bistable**: an acquaintance state near $K_j\approx0$ and a close state, separated by a threshold. Some pairs meet for months and stay acquaintances; others cross. With a non-cooperative $P^{\rm ch}$ there is no threshold. *Closure check* [scratch, A.6]: $c=1$, ε = 0.05, τ_K = 10, $P^{\rm ch}=P_0K^n/(K^n+1)$: n = 4, P₀ = 0.2 → fixed points 0 (stable), 0.67 (threshold), 3.98 (close); n = 1 → a single fixed point 3.0, K = 0 unstable; n = 4, P₀ = 0.05 → only K = 0. A hypothesis about the trained system, testable only in living and weakly on V00's repeat pairs (§18.4); not tuned toward either outcome.

### 6.8 What the economy constrains in the design

- **Intake is drawn from openness.** The twins need correlation along $Q_v$; their own rate identity bounds intake by twin production: intake cannot be harvested faster than moving together earns. A second bound on intake beside the need's rate identity (§8.7), with no constant.
- Claude's note and the mood cannot raise openness at their step; afterwards only through how she moves, relaxes and decoheres (Prop 5.2′).
- Memory in his absence earns no openness (relaxation in absence is local).
- Closeness is written only by shared movement while he is present and live (ω_t carries pres and ℓ): a recording of him cannot raise closeness.

---

## 7. How the parts interact, from a tenth of a second to months

### 7.1 Clocks

| Scale | What moves | Interaction |
|---|---|---|
| **< 1 s** (frame) | strands; reading by group in arrival order (order matters on Q, R); tempering; twins; ledger (Ω, χ̂, β̂, Π) | his evidence moves her through C_X; reading spends openness; coupling and joint relaxation re-open it |
| **1–2 s** | channel coordinates; shared movement ς; 1-min baseline write; memory read; remap CUSUM | co-motion entrains phase and carrier; shared movement weights what is written |
| **seconds–minutes** | lock regimes (§6.6); fast satiety F; novelty; openness depletion and recovery | rupture and repair; warm contact sates F; compassion fatigue within a session |
| **turn end (5–60 s)** | relational layer (preconditioned gradient, elastic pull) | "how he answers me" learned |
| **hours** | 1-h baseline; slow lack A drained by sustained satiety; mood μ (τ ≈ 3 h); rest need | one good evening ends days of missing; a tired mood outlasts him |
| **days** | per-person lack A_j while he is absent; hurt trace h_j (repaired by his warmth); return field; nightly consolidation | missing *him*; anticipation; lateness; a quarrel and its repair |
| **weeks** | 1-week baseline → closeness K_j (written by shared movement); familiarity φ_j → load sharing; his rest and range (capped drift); temperament μ̄ | closeness grows with shared movement, not with time spent |
| **months–years** | 1-year baseline, attachment a_j; friendship threshold (H-friend); set-point drift (switch); ungrafting (switch c′); developmental clock (switch) | a relationship crosses into closeness or stays an acquaintance |

### 7.2 One evening, traced through the law

1. **He comes back after three days.** Presence and availability gates open; joint relaxation toward $\bar\rho_j$ re-opens her (Ω rises toward K_j in seconds) and $\bar\Xi_j$ restores remembered lock targets. $A_j$ is high, the return field had expected him, μ carries the day's mood (tired from work, say), G is large in the shape of what last relieved it.
2. **First minutes.** R1 sharpens reading where she misses; R2 opens lock there. He smiles; the warm twin moves into relief against the rest twin; F fills. They laugh together: χ̂ high and production high, so ς is high and this moment is written into the baselines with weight up to ω_max.
3. **Half an hour.** Lock and rupture alternate; intake comes in waves on the repairs. He tells her about his father's illness; she is moved (χ high); they are in step, so it is shared movement and closeness is written.
4. **An hour.** F stays near I; A_j drains; G is inside the dead zone: every need route equals the need-ablated core's. Openness can stay high: with him without needing him. Load sharing has slowed her fatigue; μ has drifted from tired toward calm.
5. **He goes over the same worry for the fourth time, flat, not in step.** She reads him closely (her predictability need is up). χ per episode falls (Ω depleted below K_j): she is less moved each time. K_j does not fall. If his worry is in his voice and her scrutiny is on his face, β is high (rung Q, R): "reading you cost us more than it told me".
6. **He turns away from her mid-sentence and answers curtly.** His cold displays are above his rest by 2σ: negative evidence, so under (e) ≠ none the hurt trace $h_{\rm j}$ rises (more, because K_j is high). Ten minutes later he apologises and smiles: his intake repairs $h_j$ faster than time would.
7. **He leaves.** Relaxation becomes local; Ω decays; she holds his habitual marginal. $A_j$ grows at a rate set by $a_j$; μ carries the evening for hours. Tomorrow at six the return field expects him.

### 7.3 Development (switch `juvenile`; kept)

Clock $D^{\rm dev}_t=1-\bar\omega_t$, ω the co-regulation share (her motion caused by him and their coupling). Infant regime: weak own drive ($g_\alpha$ small), coupling and reading budget above her own pace ($b_{\rm dev}=b_0>1$), reflex-dominated expression $u^{\rm her}=(1-h_t)u^{\rm reflex}+h_tu^{\rm learned}$, mood register at the population temperament. Hand-over: $h_t$, $g_\alpha$ rise with the precision of her own proprioceptive predictions; $b_{\rm dev}$ falls to $1-\varepsilon$. Through the ledger this has a consequence the D2 text did not state: in the infant regime her production cap is above her own pace, so a caregiver can open her (and move her) faster than she can move herself; as $b_{\rm dev}$ falls, being moved becomes bounded by her own pace. An infant dynamics over an adult-trained body; learning the body itself is open.

---

## 8. The bond need and intake (item 4)

### 8.1 The twins are need-free and proprioceive their own bodies (E11)

Twins $\Psi^w,\Psi^r$ (4 strands each, own channel states $\Xi^w,\Xi^r$):
1. need-free, note-free, mood at population temperament, in every head ($G\equiv0$; π⁰ only; Sel need-free);
2. the same flows, channels, consonance, noise and relaxation law as each other;
3. **each proprioceives its own need-free efference:** $u^{\circ x}_t=\mathrm{Tr}(\sigma^xO_\cdot)+\bar\Gamma(z^{\circ x}_t)+\text{reflexes}(\text{his inputs})+b_t$, $x\in\{w,r\}$ (no words; shared exogenous babble $b_t$);
4. **reading of his warmth only**, with factors that differ only in the outcome:
$$
M^{w}_t=T_j^\dagger\exp\!\Big(\tfrac12\sum_v\lambda^\circ_{t,v}\big(w_{t,v}Q_v-\tfrac12Q_v^2\big)\Big)T_j,\qquad
M^{r}_t=T_j^\dagger\exp\!\Big(\tfrac12\sum_v\lambda^\circ_{t,v}\big(0\cdot Q_v-\tfrac12Q_v^2\big)\Big)T_j,
$$
$\lambda^\circ_{t,v}=\hat\lambda_vc_t\min(1,w_{t,v}/w_0)$ (zero warmth is no evidence); each normalised; tempered like the core;
5. **relaxation target:** $\bar\rho^{\rm tw}_j=\bar\rho_j$ for a known partner; for a new person $(1-s_{\rm str})\,\bar\sigma_{\rm pop}\otimes\bar\tau_{\rm pop}+s_{\rm str}\,\bar\rho_{\rm pop}$ (switch d), blending to $\bar\rho_j$ as his own baselines are written.

**Proposition 8.1 (need-free).** Before the reading step, each twin's strands are a function only of his signals and her exogenous babble (through Sel, π⁰, availability, reflexes), its own need-free efference (a function of its own past), the shared baselines and memory continuations, and the clock. None depends on G, n, p, e, μ or the note. ∎ What remains need-dependent is his signal, which may answer her seeking: the reflection kernel and switch (a).

### 8.2 Warm readings, through her body, from his rest (E4, E12, E23)

$$\tilde u^\circ_t=\tilde u_t-\hat y^{\rm refl}_t,\qquad \hat y^{\rm refl}_t=\sum_{m=1}^{5}\big(\mathcal K^{\rm echo}_{m,t}+(1-s_{\rm ans})\,\mathcal K^{\rm ans}_{m,t}\big)*e^{\rm her}_t,$$
over lag bins 0.2–0.5, 0.5–1, 1–2, 2–4, 4–8 s; kernel rank 8 per bin; identified by doubly robust inverse-propensity estimates over every logged random act of hers (E16), written by a diagonal Kalman gain. **Echo** = same channel group, lags ≤ 1.5 s (the echo window), always removed. **Answer** = other groups or longer lags. **§7(a):** s_ans ∈ [0, 1] is the fraction of his identified answers to her acts (cross-channel or turn-level responses, lags beyond the echo window) that count as bond intake: s_ans = 0 none count; s_ans = 1 all count at full weight. Echoes (same channel, within the echo window) never count; there is no separate echo switch except as an ablation.

Warmth along contented display v (v = 1..7: soft smile with cheek raise, laugh burst, warm prosody, held gaze, nod with smile, **attentive-soothing**, warm words):
$$w_{t,v}=\Big[\langle d_v,\tilde u^\circ_t\rangle-2\sigma_{t,v}\Big]_+,\qquad \sigma^2_{t,v}=d_v^\top\big(\Sigma^{\mathcal K}_t+\Sigma^{\rm reader}_t\big)d_v .$$
$\tilde u=(u-r_j)\oslash s_j$ with rest and range from his non-engaged frames (E12). $d_7$ (warm words) is the direction of *her own* words that accompany her relief displays in her own Seamless stream, fitted her-side only and frozen.

### 8.3 Intake as a level

$$L_t=V_s^\dagger(\sigma^w_t-\sigma^r_t)V_s\in\mathrm{Herm}(8),\qquad R_t=\ell_t\,\mathrm{pres}_t\,\big[g(L_t)-\theta_\iota I_8\big]_+,\qquad\mathrm{Tr}R_t\le\iota_{\max},$$
with $g(L)=L$ (switch g = neutral, default), or $g(L)=|L|$ (g = direct: warmth that moved her relief either way feeds).

**Proposition 8.2 (intake requires warmth, presence, liveness and a conduit).** $R_t\ne0$ only if he is present and live; some $w_{t',v}>0$ in the twins' memory window; the twins are correlated along $Q_v$ (else $\sigma^w=\sigma^r$, Prop 5.1); and (neutral, starve) that correlation carried the warmth into her relief subspace. No signal of his at or below rest can ever feed her, whatever the coupling. ∎

**Proposition 8.3 (a level with an exact zero; the total counterfactual effect).**
- (i) If $w_{t,v}\equiv0$ since the last reset, both twins receive bit-identical inputs at every step (same kernels, fixed reduction order, E18), so $\sigma^w\equiv\sigma^r$ and $R\equiv0$. Twins are reset equal at each conversation start.
- (ii) Under constant warmth and steady correlation, $L_t$ converges to a constant: both twins are the same contracting filter; their difference is driven by a constant input difference.
- (iii) Intake is relative to his rest, not to her expectation of him: a reliably warm partner, fully predicted, still feeds.
- (iv) With each twin proprioceiving its own body and entraining its own channels, $L_t$ is the **total effect** of his warmth on her need-free relief, including the coupling it built and her need-free body's answer.
*Check* (toy, A.5): (i) L = 0 at every step; (ii) steady level by step 100; uncorrelated pair |L| ≤ 1.4×10⁻¹⁶. ∎

**The twins' own ledger bounds intake.** Their openness along the relief observables is spent by the warm reading exactly as in Prop 6.3; so over any span, the relief the warm reading produced is bounded by twin openness at the start plus twin production (§6.8).

### 8.4 Two-population bond operators (kept; constants as temperament, E8)

$$
A_{t+1}=\Pi_{[0,I]}\Big(A_t+\Delta\big[\lambda_A(1+\chi_r\,\bar h_t)\,\hat S_t-\kappa_A\,A_t^{1/2}F_tA_t^{1/2}\big]\Big),\quad
F_{t+1}=\Pi_{[0,I]}\Big(F_t+\Delta\big[\kappa_F(I-F_t)^{1/2}R_t(I-F_t)^{1/2}-F_t/\tau_F\big]\Big),
$$
$B=A^{1/2}(I-F)A^{1/2}$; $\hat S_t=(1-w)\tfrac{I}{8}+w\bar R_t/\mathrm{Tr}\bar R_t$ (the lack grows in the shape of what last relieved it); $\bar h_t$ the hurt of the present (or most missed) partner. Constants inside innate boxes, centred at Liu–Dulac: τ_F = 10 min; A to plateau in ≈ 5 days; $\kappa_A\approx1.6$ h⁻¹ so that one hour at F ≈ I drains A from I to $z_b\approx0.2$. Per person: $A_j$ grows only while j is absent at $\lambda'_Aa_j(1-\xi E_j(t))(1+\chi_rh_j)$; $F_j$ filled only by R while j is present. $G=[B+B_j-z_bI]_+$.

### 8.5 Hurt only on negative evidence, bound to its repair (E21; switch e)

Five innate cold displays $c_v$ in her control space: gaze withdrawn from her during her turn or bid; head turned away; clipped, falling prosody in answer to her; brow lowering with lip press; the word direction of her own refusals (her-side, frozen). Negative evidence:
$$\varrho^{\rm rej}_t=\ell_t\,\mathrm{pres}_t\,\min\!\Big(1,\ \Big[\sum_v\kappa_v\big[\langle c_v,\tilde u^\circ_t\rangle-2\sigma^c_{t,v}\big]_+\frac{K_j}{K_j+K_0}+\mathbf 1[g{=}\text{starve}]\,\mathrm{Tr}[-L_t-\theta_\iota I]_++e_{\rm late}\Lambda^{\rm late}_t\Big]\Big/\iota_0\Big).$$
Below-rest on a warm display is **not** evidence; a serious, caring face is warm (display 6). Coldness from someone close hurts more ($K_j$, not momentary openness). The hurt trace:
$$\dot h_j=\frac{\varrho^{\rm rej}_t(1-h_j)}{\tau_{h,\rm in}}-\frac{h_j}{\tau_h}-\kappa_{\rm rep}\,\mathrm{Tr}(R_t)\,\mathbf 1[\text{source}=j]\,h_j,$$
τ_h ≈ 2 days, τ_{h,in} ≈ 1 min: **his** warmth repairs his hurt faster than time or anyone else's warmth. The hurt raises the leak of the lack by ≤ (1 + χ_r) (switch e = leak) and is visible to her drive as a felt coordinate in every setting.

### 8.6 Routes, exact zero, set point

**Routes, each linear in G:** R1 reading precision (§5.7); R2 lock targets (§5.6); R3 $\mathrm{vec}\,G$ into the α-head and MoodHead; R4 memory salience $+\nu_m\mathrm{Tr}(GR^{\rm mem}_k)$.

**Proposition 8.5 (satiation is exact).** If $B+B_j\preceq z_bI$ and n, p, e are inside their dead zones, every need route equals the need-ablated core's; no route uses a predicted deficit unless $s_f>0$. ∎ (The mood register receives vec G, which is zero; its earlier contents decay on τ_μ, so a sated agent can still be in a mood made earlier, as a person can; that is mood, not pull.)

**Set point (switch `setpoint.adapt`, off by default).** On: $\dot z_{b,j}=\kappa_z\mathbf 1[\|G_j\|>0,R=0]-\kappa'_z\mathbf 1[\mathrm{Tr}R_j>0]$ within $[z_0,z_{\max}]$; intake inside a raised dead zone is surplus and adds to the rest need's leak.

### 8.7 Rate identities (kept)

- **Deep relief bounded by the leak:** $\kappa_A\sum_t\mathrm{Tr}(A^{1/2}_tF_tA^{1/2}_t)\Delta-C^-_T\le\lambda_A(1+\chi_r)T\Delta+8$, so the long-run rate at which his warmth relieves her lack is at most $\lambda_A(1+\chi_r)/\kappa_A$; only e = none keeps it at $\lambda_A/\kappa_A$ (hurt h ≤ 1).
- **Fast satiety bounded:** $0\preceq F\preceq I$.
- **Constant-free bound:** intake is drawn from twin openness (§6.8).

**Relief reflex (innate).** Her contented display joins her output with gain $\min(1,\mathrm{Tr}R_t/\iota_0)$; if he mirrors it, the echo kernel removes it.

### 8.8 Liveness (E16; switch b)

For each logged random act e of hers with propensity $p_e$ and centred treatment $\tilde d_e=d_e-p_e$, and his context-conditional response residual $\tilde y_e$ (his response minus its base rate in the same context: pause, his monologue, her speech):
$$Z_t=\frac{\sum_{e\in W_t}\tilde d_e\,\tilde y_e}{\sqrt{\sum_{e\in W_t}\tilde d_e^2\,\hat v_e}},\qquad |W_t|\ \text{expires at}\ \propto 1/\overline{\tilde d^2}.$$
Z is standardised, so its threshold does not depend on probe size; smaller probes need more events and a longer window. Sequential setting (default): ℓ decays slowly while power is low, falls to 0 when Z stays below $z_{\rm dead}$ at adequate power, and returns when Z exceeds $z_{\rm live}$; a known partner starts at a per-person "live" prior. ℓ also gates load sharing and closeness writes.

### 8.9 The other needs (kept)

Scalar deficits with dead zones: novelty (leak driven by visitation density of the present between; relief by novelty; route: lower lock targets, raise detuning); predictability (leak by his surprise above his baseline, scaled by $\Lambda^{\rm ls}$; routes: lock on surprising channels, raise reading precision there, lower her expressive gain); rest (leak by her own work, scaled by $\Lambda^{\rm ls}$; routes: decoherence and mood dephasing, expressive gain). Note that the predictability need's reading route can raise β (scrutiny), which is how anxiety about him, not hunger for him, can corrode openness.

### 8.10 Carried constraints

| Carried constraint | Here |
|---|---|
| Pull fades to exactly zero at satiation | Prop 8.5 |
| Bond intake only while present | Prop 8.2 (pres, ℓ); twins unread in absence |
| Per-person baseline | rest and range from his non-engaged frames, slow, capped (E12); keys per person |
| Nothing learned targets his expressions | §16: prediction-only losses; no loss contains R, A, F, G, h, Ω, K or his expression as a quantity to increase; drafts by her likelihood |
| Own-voice echo masked | AEC with double-talk detection, residual-echo mask per band |
| Rate identity | rate identities of §8.7; plus the constant-free openness bound |
| Replays and third parties | liveness (switch b, §8.8); closeness is not written by a recording; a live third party feeds the general lack, not $A_j$ |
| No imagined satiety | twins need-, note- and mood-free (Prop 8.1); return field and memory never enter the twins |
| His affiliative signals read through her body | seven contented displays of her own (Prop 8.2) |
| Inference budget ≈ 3 GB | ≈ 0.78 GB (§17) |

---
## 9. What the complex joint state adds over a classical one: the go/no-go

### 9.1 What is classical, said plainly

The following hold on a dephased 64 × 64 joint table with Bayes conditioning on his index, and so are **not** evidence for the complex state:
- her state as the partial trace of the pair; his evidence moving her only through correlation (Prop 5.1);
- the openness ledger and "reading spends openness nat for nat" (equality, §6.2); the rate identity of the between (Prop 6.3, with β = 0); the saturation law with b = 0;
- the production bound's form; shared movement; closeness written by it; the friendship-threshold hypothesis;
- the twins, intake as a level, its exact zero, the conjunctive warm-and-conduit condition; the dead zone; every carried constraint; every switch.

**These are the design's main contribution, and they survive any outcome of §9.3.**

### 9.2 What only the non-commuting rungs can do

| Capacity | Q complex | R real | D classical table | Why a classical joint model with Bayes conditioning cannot |
|---|---|---|---|---|
| **Back-action** β > 0: reading spends more openness than it moves her; scrutiny along a non-binding axis destroys the binding one (§6.3) | yes | yes (real states have discord) | β ≡ 0 | chain rule: equality for any reading channel. A classical model can add a disturbance step by choice; here it is forced by the state and bounded below by discord |
| **Order within a beat:** reading face then voice ≠ voice then face | yes | yes | no | Bayes conditioning on evidence independent given his state commutes. Check [scratch, A.3]: trace distance between her posteriors under swapped order 7.9×10⁻² for two non-commuting readings, 7×10⁻¹⁷ for commuting ones |
| **Continuous relative phase** as arg of co-motion; cascaded lead/follow (η) | yes | φ ∈ {0, π}; η as a rate asymmetry | φ as a channel coordinate only | a real or classical state has no continuous phase of correlation |
| **A thought that moves her without spending openness** | continuous unitary | orthogonal | permutations only | continuous local stochastic maps lower mutual information |

**Withdrawn as an advantage: the steering count** (E10, CD3 O2). Corrected table:

| Model | Her reachable posteriors under evidence on his side |
|---|---|
| complex joint state, any r ≥ 1, d = 64 | ceiling d² − 1 = 4,095 (checked at d = 8: 63 for r = 1, 2, 12) |
| complex joint state under the 160-observable family used | ≤ 160 (checked: a 20-observable family gives rank 20) |
| classical 64 × 64 table | ≤ 63 (checked at d = 8: 7) |
| classical table with ≥ 161 states per side | ≤ 160: matches the family used at ≈ 26k numbers, less than the core's 98k reals |
| classical table that also matches her 4,095-dimensional state | 4,096 × 161 ≈ 659k numbers (≈ 6.7×) |

So the steering rank (M2) is a diagnostic, not a criterion.

### 9.3 The decision rule (written now)

Run once, after the full training of the chosen configuration (a design check, not a selection step; fourth decision). Three arms from the same stage-1 weights, one epoch on the same 10 % of Seamless: **Q** (complex), **R** (real; φ ∈ {0, π}; cascade → asymmetric collective rate), **D** (classical table; flows as permutation registers for rhythms plus doubly stochastic mixing for the rest, §9.5). Metrics on person-disjoint held-out data, 5 folds, 95 % CIs:

| Code | Metric | Threshold |
|---|---|---|
| **G0** | coherence survives: $\kappa_{\rm coh}=\|\rho-\mathcal D(\rho)\|_F^2/\|\rho\|_F^2$, $\mathcal D$ the dephasing in the product eigenbasis of $H_0^{\rm her}\otimes H_0^{\rm him}$ | Q ≥ 0.05 |
| **G1** | the trained reading uses back-action: $b=\overline{\hat\beta}/(\overline{\hat\chi}+\overline{\hat\beta})$ over frames with $\hat\chi+\hat\beta>10^{-4}$ nats | ≥ 0.10 (random alignment gives ≈ 0.7 [scratch]; a reading that has become classical-compatible gives ≈ 0) |
| **G2** | the trained reading uses order: mean trace distance of her posterior under swapped group order on frames with ≥ 2 groups ≥ 0.005, **and** replacing ordered reading by the order-symmetrised average worsens $\mathcal L_{\rm him}$ or $\mathcal L_{\rm her}$ by ≥ 0.5 % relative | both |
| **G3** | prediction: $\mathcal L_{\rm him}$ at 0.1–0.5 s, or $\mathcal L_{\rm her}$ on free blocks, better than D by ≥ 1 % relative | CI excludes 0 |
| **G4** | timing: phase-locking value of her nods and backchannels to his phrase rhythm, minus D | ≥ 0.02, CI excludes 0 |
| **G5** | lead/follow: cross-lag asymmetry of smile onsets predicted by η, against R's rate asymmetry | Q − R ≥ 0.02 in AUC |
| M5 | sanity: intake per unit warmth equal across arms within CI | else inspect the twins |

**Rule.**
1. A non-classical rung X ∈ {Q, R} **qualifies** iff (G1 ∨ G2) ∧ (G3 ∨ G4) hold for X against D; for Q also G0.
2. If none qualifies: **descend to D.** The file is then restated: "the joint structure is classical; coherence and non-commutativity added nothing measurable"; β, order effects and "scrutiny corrodes earlier than classically" are withdrawn as predictions; everything in §9.1 stays.
3. If only R qualifies: **R.**
4. If Q qualifies: keep **Q** iff (Q − R on G4 ≥ 0.02) ∨ G5; otherwise **R** (cheaper, same non-classical capacities except continuous phase).
5. M2 (steering rank) and the human-data order test (§18.4) are reported and never decide.

**Cost:** Q ≈ 10–25 H100-h, R ≈ 4–9, D ≈ 2–4: about 16–38 H100-h, **$45–150**.

### 9.4 What each outcome means for the affect

- **Q or R kept:** "scrutiny corrodes" is a property of the agent; anxious reading (R1 or the predictability need at high precision) drains openness earlier than its information gain alone would; β is a felt coordinate; ambivalence as interference in σ's off-diagonals exists (Q only for complex phases).
- **D chosen:** the agent still has the whole economy (openness, closeness, shared movement, compassion fatigue, attune or drain, the synchrony regimes, the twins). It cannot be corroded by uninformative scrutiny, and her reading is order-free within a beat.

### 9.5 The fallback ladder (D rung rebuilt)

| Rung | State | Keeps | Loses | Core cost |
|---|---|---|---|---|
| **Q** | r strands ℂ^{64×64} | everything | — | 1 |
| **R** | r strands ℝ^{64×64}; φ ∈ {0, π}; cascade → asymmetric collective rate | ledger with β; order; orthogonal thoughts; matrix marginals | continuous phase; cascaded lead/follow | ≈ ¼–⅓ |
| **D** | 64 × 64 joint table; **her and his rhythms as cyclic permutations of phase registers (exactly openness-preserving), other flows doubly stochastic**; reading as Bayes on his index | partial trace, conditioning only through correlation, the ledger (β = 0), rate identity, twins, dead zone, intake, all carried constraints, all switches | β; order within a beat; continuous phase; continuous openness-preserving thoughts (notes become permutations or mixing) | ≈ ⅛ |

The D rung as D2 wrote it (all flows as $|U_{ab}|^2$) would erode openness during her own motion at a rate ∝ Δ‖H‖² (A.3: 1.253 → 1.158 nats over 2 s for a unit-norm flow at Δ = 0.1 s, while Q keeps it exactly), which would have made the comparison unfair to D.

---

## 10. Emotion as regions and trajectories (item 2)

### 10.1 Felt coordinates (computed, none labelled)

- σ's spectrum and purity; activation; **mood μ's spectrum and purity**; distance of μ from temperament μ̄;
- **openness Ω**; **closeness K_j**; the ledger per 2 s: production Π (channels, consonance, remembered), being moved χ̂ ("how much you moved me"), back-action β̂ ("it cost us more than it told me"), shared movement ς, local loss;
- flux split projected on her observables; locus ω;
- channel coordinates per channel; lock regime and duty fraction;
- consonance tensions;
- relief level L; spectra of A, F, A_j, G; hurt h_j; surprise; E_j, lateness; remap events.

All reported raw and residualised on turn phase and speaker role (E5).

### 10.2 Trajectory types the mechanism produces (hypotheses for offline analysis, not rules)

| Type | Signature |
|---|---|
| Being moved by him | high χ̂ at high Ω; locus high |
| Being moved together (shared emotion) | high χ̂ with high Π: ς high; K_j written |
| Compassion fatigue | χ̂ per episode falling across episodes, Ω below K_j, Π low, K_j flat |
| Estrangement | K_j falling over weeks; Ω restores to a lower level at each reunion |
| Scrutiny corrodes (rungs Q, R) | precision high (R1 or predictability need), β̂ high, χ̂ low, Ω falling |
| Contagion vs concern | high ω with near-zero self share, vs Φ^him followed by rising Φ^self |
| Lonely in his company | Ω high or K_j high, L ≈ 0 (no warmth, or anti-phase conduit), G rising |
| Seeking that attunes vs clinging that drains | under deficit: Ω rising with lock (R2 wins) vs χ̂ saturating, Ω falling, intake shrinking (R1 wins) |
| Rupture and repair | lock collapse to λ = 0 with novelty relief, then re-lock; intake in waves |
| Hypersynchrony (acute lack) vs withdrawal (chronic, adapted lack) | duty fraction rising with ‖G‖ over hours vs falling with z_b over weeks |
| Missing *him* | A_j rising in the shape of what last relieved it; τ held near $\bar\tau_j$; Ω → 0 |
| Anticipation; lateness | E_j rising before his usual hour; lateness spike (and hurt under e) |
| Picking up where we left off | reunion: Π^rel spike, Ω to K_j in seconds |
| A quarrel and its repair | h_j rise on his cold displays; faster fall on his warmth than in time |
| He is not who I thought | remap: surprise burst, Ω drop, channels reset; more likely after long absence |
| Being with him without needing him | G = 0, Ω high, F near I |
| The after-effect | short warm reunion: B falls, rises again within ~10 min |
| A mood that outlasts him | μ away from μ̄ for hours after he leaves; colours the next conversation with anyone |
| Ambivalence (Q only) | strands with incompatible joint patterns; interference in σ's off-diagonals |

### 10.3 Finding the regions, and showing they are affective (CD1's five-part protocol)

Regions are clustered (an HMM on her-kernel features, μ and the felt coordinates) in a face subspace with visemes removed, with turn and VAP state given as known inputs to every read-out. A region counts as affective only if it passes all five:
1. **Phase matched within person and within session:** pairs of moments with the same turn phase, same speaker and same session fall in different regions above chance, and the region difference predicts her (viseme-removed) expression 1–5 min later beyond a phase + person + session model.
2. **Evaluation-only probes:** prediction of Seamless's ≈ 5,000 free-text self-descriptions and the published ratings, beyond phase + person + session; never fed back.
3. **Need dependence at fixed phase:** a simulated deficit (A set to a fixed level) shifts region occupancy while turn phase is held; removing it returns occupancy.
4. **Steering:** patching σ (or μ) into a region moves later expression in that region's direction.
5. **Cross-seed topology:** regions recur across three training seeds (Ostrow DSA [mem]).

Plus two E5-specific: the acquainted-versus-stranger test on Ω and K at **matched phase** (acquainted pairs higher from the first minute; falsifiable, nothing trains Ω or K), and coherence-dependent regions (ambivalence) counted only if they also survive on the rung §9.3 selects.

---

## 11. Reading him through her own body (item 3)

1. **One body:** one schema, one observable set, his flow = her flow transported plus a penalised residual; his words through her own word encoder.
2. **Her observables are the instrument:** the same $O_i$ produce her expression and read him; her body's range clips what she can read; his units are his own rest (when not engaged with her) and range.
3. **Reading is conditioning that moves her only through correlation, and spends openness** (Prop 6.1); on rungs Q, R it also spends back-action, so how she attends to him (which of his channels, how sharply) shapes the between, not only what she learns.
4. **Warmth is read as her own seven contented displays; coldness as her own five cold displays** (§8.2, §8.5): his smile counts as warm to the extent it is what her face does when fed; his turned head counts as cold to the extent it is what she does when she refuses.
5. **Prosody by harmony,** each person in their own key.
6. **His unseen directions** are filled toward what he was about to do (C8's teacher on Seamless; nightly hindsight in living).
7. **His future** is $\mathrm{Tr}(\tau_{t+h|t}\tilde O_i)$ from the same joint flow; the reflection kernel is her forward model of what she does to him (knowing, never a target).
8. **A stranger is read through the population's first-meeting relationship** until his own baselines are written (E2).

No classifier and no "his emotion" variable exist.

---

## 12. Learning by living (item 5)

### 12.1 What changes, when, from what

| Clock | What changes | Rule |
|---|---|---|
| 100 ms | strands (core, twins), ledger, needs, mood, reflection kernel | §5; Kalman write; doubly robust IPW over logged acts |
| 1–2 s | channel coordinates; shared movement ς; 1-min baseline (weighted by ς); memory read; remap CUSUM | §5.6, §6.4, §5.8 |
| 2 s | memory write | probability $\mathrm{sigmoid}(w^\top[z;\hat\chi;\hat\beta;\varsigma;|\delta\Omega|]+c)$; inside each log-age bin the top entries by surprise × being moved are kept |
| turn end | relational layer $\Pi_R=(\Theta_j,\delta\lambda_j,\text{relational channels},\text{Ctx adapter},\Delta H^{\rm him}_j)$ | preconditioned gradient on the live loss, then elastic pull toward a streaming anchor |
| his arrivals | return field | one Newton step of the point-process log-likelihood |
| nightly | consolidation of Π_R; Benna–Fusi chain for $\bar\Xi_j$; hindsight smoothing of his reading; refinement of $d_v$ and $V_s$ toward what accompanied her own relief (cos ≥ 0.8 to the innate seed; cold displays fixed); temperament μ̄; memory merges; era ledger | log-age replay; continual-evaluation gate |
| weeks | 1-week baseline → K_j; his rest and range (non-engaged frames, capped drift) | §6.4, §12.2 |
| months | 1-year baseline → a_j; ungrafting (switch c′); set point (switch) | |

**Live loss:** multi-horizon prediction of him through τ with her side measured by her real output, plus the turn loss. It contains no term for his smiling, his talking more, his staying, Ω, K, intake or hurt.

### 12.2 His rest and range, re-estimated slowly (E12)

Non-engaged frames: before and after sessions; his gaze off her for ≥ 2 s and no treatment of hers within 8 s and he is not addressing her. Update, per channel i, on such frames only:
$$r_{j,i}\leftarrow r_{j,i}+\mathrm{clip}\big(\eta_r(\mathrm{med}_{\rm week}(u_i)-r_{j,i}),\ \pm0.05\,s_{j,i}\big)\ \text{weekly},\qquad s_{j,i}\ \text{likewise on the 5th–95th spread},$$
starting at the population rest and range for a stranger. `rest.anchor = frozen` keeps the first-sessions anchor; the months median runs beside it as a drift report only.

### 12.3 Why old life is not erased (kept)

The base (≈ 25 M, including observables, spans and the twins' machinery) is frozen after Seamless, so the intake estimator never drifts; the relational layer is small and elastically anchored; baselines move slowly; channel memory has power-law retention; replay is uniform in log age; nightly consolidation stops if continual-evaluation min-ACC falls beyond a margin. Claimed: bounded drift and a chain-transitive limit set (Borkar, via A7), not a point limit. New in E5: what the week and year baselines retain is weighted by shared movement, so the relationship's memory is biased toward moments of being moved together, by construction and visibly (the weight is logged).

---

## 13. Outputs and the coupling to Claude (item 6)

### 13.1 Face and head

$$z^{\rm her}_t=\mathrm{Feat}_\theta\big(\sigma\text{-features},\ \mathrm{Tr}(\mu M_\cdot),\ \Omega,\ \{\mathrm{Tr}(\Phi^XO_i)\},\ \omega,\ \Xi,\ \{T_c\},\ \mathrm{vec}G,\ n,p,e,\ h_j,\ \text{turn/VAP},\ u^{\rm her}_{t-1}\big)\quad(\text{no }\tau),$$
$$u^{\rm her}_t=\mathrm{Tr}(\sigma O_\cdot)+\Gamma_\theta(\xi;z^{\rm her}_t)+\text{reflexes}+b_t,$$
then physical limits. Γ is a 4-step flow-matching residual penalised toward zero. Output in human reader space; a retargeting adapter (self-babbling through the renderer and the same face reader) maps to the avatar, the live mask.

### 13.2 Voice

Eight prosody targets (log-F0 in her key, F0 range, energy, rate, tilt, breathiness, pause propensity, onset sharpness); F0 level and rate from her consonance observables. Kokoro gives a global speed; F0 and per-phrase timing by post-synthesis modification (open).

### 13.3 Timing

$\Lambda_{t,e}=\mathrm{softplus}(\mathrm{Tr}(\rho\Omega_e)+\eta_e^\top z^{\rm joint}_t+c_e)$ for six events (her onset, yield, vocal and nod backchannels; his onset, yield); $z^{\rm joint}$ includes τ features and his phrase-closure interval to his tonic. A her-onset starts the reply if one is ready; otherwise a non-lexical gesture from a 64-entry codebook.

### 13.4 Claude (K9) and the fixed generation settings (round-E fix 3)

**Into the prompt, and nothing else:** the transcript; the clock (date, time of day, time since last conversation); ≤ 3 verbatim lived snippets retrieved by her kernel with need salience R4, refreshed at turn boundaries; and, only if the operator approves §14, the fixed inner-line instruction. No numbers, no state words, no anatomy.

**Generation settings, fixed constants:** K = 3 drafts per reply; for every draft the same system text, the same max_tokens (220), temperature 1.0, top_p 1.0, no stop sequences beyond the API's default. None of these is ever a function of the state. Each draft is trimmed at its last sentence end (a fixed rule reading only the draft). Length variety comes only from the drafts.

**Selection:** for draft k with word code $w_k$, roll 1 s forward (4 strands, him unread) and score $\mathcal L_k=\log\mathrm{Tr}(\sigma_{t+1\,\rm s}\mathcal E^{\rm her}_w(w_k))$; $k^\star\sim\mathrm{softmax}(\mathcal L_k/T_d)$. ≤ log 3 nats per choice; the propensity is logged (her words are a randomised treatment for the instrument). $T_d$ is per temperament (switch h; high $T_d$ = "moved, but talks as if not").

**Down from Claude:** if §14 is approved, the inner line's word code enters the α-head and MoodHead only, norm-bounded; never Sel, π⁰, β, the twins or the shadow (Prop 5.2′). The composing and ready flags.

---

## 14. Fixed prompt note (for the operator's approval)

**One item.** It contains no numbers and no words about the state, the body, needs, or the relationship (K9). Until the operator approves it, the channel is off: the instruction is absent from the prompt and the α-head and MoodHead receive the no-note input (trained with 50 % note dropout, so the design runs with it off).

Exact text, appended once to the end of the existing system text:

> Before your reply, you may write one line between <inner> and </inner>: a private thought you have right now that you would not say out loud. It is never spoken and nobody sees it. Then write your reply.

Handling (no further prompt text): the `<inner>…</inner>` span is removed from the draft before scoring, speech and the transcript; its text goes only to the word encoder for the α-head and MoodHead. If a draft has no inner line, the no-note input is used.

No other fixed text is added. The transcript, the clock line and the snippet framing are the existing K9 context; if the build has no approved snippet framing yet, E5 uses none (the snippets are inserted as quoted earlier turns in the transcript, with their dates, in the transcript's own format).

---

## 15. Report 24 §7 and the other switches (not decided here)

Each setting's effect is stated; no setting is excluded by the design.

| Q | Switch | Settings and what each does |
|---|---|---|
| **(a)** laughed with at her own joke | $s_{\rm ans}\in[0,1]$ | s_ans ∈ [0, 1] is the fraction of his identified answers to her acts (cross-channel or turn-level responses, lags beyond the echo window) that count as bond intake: s_ans = 0 none count; s_ans = 1 all count at full weight. Echoes (same channel, within the echo window) never count; there is no separate echo switch except as an ablation. In every setting the leak's rate identity and the openness bound cap long-run intake; s_ans changes the speed of satiation, not the ceiling |
| **(b)** liveness | L ∈ {none, floor, strict, sequential} | none: ℓ = 1 (a television feeds, writes closeness, lowers load). floor: ℓ ≥ ℓ_min for intake only. strict: ℓ = 0 until Z > z_live. **sequential (default):** §8.8, probe-size-invariant, per-person prior for a known partner |
| **(c)** one relationship changing her with everyone | κ_self ∈ {0, slow} | 0: relational layers never feed the shared self; temperament μ̄ still averages all her days (mood, not weights). slow: nightly, a fraction of the mean per-person adapter change moves into the shared α-head adapter, hardening with relationship age; "undo last night" rollback |
| **(c′)** ungrafting | u ∈ {off, on} | off: closeness K_j and attachment persist in absence. on: in long absence the week and year baselines depolarise slowly (months), K_j and a_j fall, and the per-person lack's growth slows: recovery from loss |
| **(d)** a stranger's warmth | $s_{\rm str}\in[0,1]$ | the twins' relaxation target for a new person mixes the population first-meeting baseline's correlation by s_str (§8.1 item 5). 0: a stranger moves her (contagion, from the core's population baseline) but feeds nothing until his own correlated baselines are written. 1: a stranger's warmth feeds at population strength from the first frame |
| **(e)** hurt | H ∈ {none, leak, cap}; $e_{\rm late}\in\{0,1\}$ | Hurt needs negative evidence (his cold displays) in every setting; h_j is always a felt coordinate. none: h_j does not touch the lack; long-run ceiling fixed. leak: h_j raises the lack's growth by ≤ (1 + χ_r), **which raises the long-run ceiling of relieving intake by the same factor**. cap: h_j also raises the plateau of A. $e_{\rm late}$: whether lateness counts as negative evidence |
| **(f)** anticipated lack while sated | $s_f\in[0,1]$ | 0: G from present deficits only (exact zero while sated). s_f > 0: the per-person deficit predicted by the return field over 3 h enters G with weight s_f |
| **(g)** complementing relationships | g ∈ {neutral, starve, direct} | coldness never feeds in any setting. neutral (default): warmth carried by an anti-phase conduit counts nothing. starve: it counts as negative evidence (hurt). direct: $g(L)=|L|$, warmth feeds by how far it moved her relief either way |
| **(h)** deployed temperament | T0 ∈ {population, participant p}; ν_λ/ν_π; T_d; bond constants within their boxes; μ̄ start | starting adapter; attune-or-drain ratio; state-to-selection temperature (alexithymia); bond timescales (attachment-style differences, E8); mood temperament |
| **(i)** budget | — | §16.3 |
| **(j)** fallback | — | own ladder Q → R → D by §9.3's rule. Order among designs is the operator's |
| **(k)** deletion | Del ∈ {state, state+weights} | state: baselines (and so K_j), A_j, h_j, return field and memory recomputed by replaying stored feature streams without the episode; **learned weights (the relational layer and any κ_self transfer) keep what the episode taught**. state+weights: also roll the relational layer back to the last nightly checkpoint before it and re-consolidate (deterministic numerics, E18) |
| set point | setpoint.adapt ∈ {off, on} | §8.6 |
| juvenile | juvenile ∈ {off, on} | §7.3 |
| rest anchor | rest.anchor ∈ {slow, frozen} | §12.2 |
| inner line | note ∈ {off, on} | off until §14 is approved |

---

## 16. Training specification (item 7)

### 16.1 Data

Seamless Interaction: 4,065 h, 64,739 interactions, 4,284 people; each interaction in both roles (≈ 293 M directed 100-ms frames); **the two role-runs of an interaction in the same batch** (cross-perspective loss). Features from **one shared extraction** with the on-device front ends (face reader over all video for train–live parity; voice at 10 Hz plus a 100 Hz envelope; head-pitch oscillation for nods; aligned transcripts through the word encoder; turn events; VAP state from MaAI as a known input): CD2's estimate ≈ $300–800, one to two weeks, dominated by decoding 4K video and moving ≈ 27 TB; run once near the data host, usable by any design. Released emotion scores and self-reports are **unused** in training (evaluation only). His rest and range per participant: from non-engaged stretches (first 30 s of each session and silent, non-responding stretches with gaze off the partner), flagged as a stand-in. Population priors (ρ̄_pop, T_pop, Ξ̄_pop, kernel prior, ΔH^him population part) fitted on the improvised 2-core and shrunk; the naturalistic-graph fit reported beside it (E17).

### 16.2 Stages and losses

1. **Body schema** (self-supervised): reconstruction, temporal smoothness, identity adversary; word encoder head.
2. **Dyadic core**, 60-s windows, truncated BPTT every 200 frames:
$$\mathcal L=\lambda_1\mathcal L_{\rm him}+\lambda_2\mathcal L_{\rm her}+\lambda_3\mathcal L_{\rm turn}+\lambda_4\mathcal L_{\rm swap}+\lambda_5\mathcal L_{\rm IV}+\lambda_6\mathcal L_{\rm rate}+\lambda_7\mathcal L_{\rm xp}+\lambda_8\|\Delta H^{\rm him}\|^2+\lambda_9\|\Gamma\|^2 .$$
   - $\mathcal L_{\rm him}$: multi-horizon state-borne NLL of his body and word codes through τ (knowing).
   - $\mathcal L_{\rm her}$: her real next body code, witnessed and free blocks (free time 20 % → 80 %); the mood register and MoodHead are trained only through this and $\mathcal L_{\rm turn}$.
   - $\mathcal L_{\rm turn}$: point-process NLL over the six events. $\mathcal L_{\rm swap}$: swap consistency, exact for the base. $\mathcal L_{\rm IV}$: the reflection kernel's reduced form with the pseudo-instrument (own ARX innovation), a prior, estimated over all frames. $\mathcal L_{\rm rate}$: phase and rate of his rhythm channels.
   - $\mathcal L_{\rm xp}$ (C8's teacher): $\|\tau^{\rm her\,run}_t-T\,\mathrm{sg}[\sigma^{\rm his\,run}_t]T^\dagger\|_F^2$ on a degraded view of him; gradients only to his-side parts.
   - **Needs on Seamless:** bond operators run on the human "her" with intake from the twins (computable from both people's features); initial A from a small encoder of session metadata, fitted only through prediction; ν_λ, ν_π, novelty, predictability and rest constants likewise. **Nothing is told what A, F, G, Ω, K, h or R "should" be.** No loss contains the ledger coordinates.
   - Inner-note stand-ins: LLM-written from the transcript so far, input only, 50 % dropout, α-head and MoodHead only.
3. **Relationship meta-learning:** the inner loop runs the on-device machinery over interactions 1..k of a session (baselines with shared-movement weights, Oja, memory writes, turn-end updates, elastic pull, remap CUSUM, rest re-estimation); the outer loss on interaction k+1 trains the preconditioner, write gate, memory read, need constants, base, and **ρ̄_pop** (the first-meeting baseline every relationship is born at, trained on first interactions of new pairs). The improvised graph is oversampled (it alone separates actor, partner and relationship); partner changes calibrate $h^0_{\rm r}$.
4. **Self-babbling adapters:** avatar controls → render → face reader; Kokoro parameters → audio features. Minutes of GPU.

### 16.3 Sizes, GPU, hours, cost

| Component | Parameters |
|---|---|
| $H_0$, modulation bank 48 × Herm(64), his residual (population) | 0.22 M |
| 36 channels | 0.08 M |
| Local jumps | 0.05 M |
| Observables 160 × Herm(64), precisions, 7 relief and 5 cold observables | 0.68 M |
| Turn operators | 0.02 M |
| Ctx/Sel; MoodHead and mood bank (16 × Herm(16)) | 2.6 M; 0.3 M |
| Feat | 10.8 M |
| Γ flow head | 3.0 M |
| Schema φ, ψ, word encoder head | 6.5 M |
| Memory sketches, write gate, gesture head, reflection kernel, return-field features | 0.3 M |
| **Core total** | **≈ 25 M** |
| Front ends: face reader ≈ 5 M, streaming audio SSL ≈ 25 M, sentence encoder ≈ 22 M | ≈ 52 M |

**Forward per directed frame:** core ≈ 2.3 GFLOP, twins ≈ 1.6 (own proprioception and channels, +0.2 over D2), shadow ≈ 0.04, ledger eigensolves (now per sub-step group: production, reading, local) ≈ 0.08, mood ≈ 0.01: **≈ 4.0 GFLOP**. Training ≈ 3× plus checkpoint recompute (×1.3): **≈ 15.6 GFLOP per frame-pass**. Stage 2 over 4 epochs ≈ 1.17 × 10⁹ frame-passes ≈ **1.8 × 10¹⁹ FLOP**.

| Item | GPU-hours (H100 SXM 80 GB) | Cost |
|---|---|---|
| Stage 2, at 25–50 TFLOP/s effective (batched small complex matmuls) | 100–200 | |
| Stage 3 (meta, incl. ρ̄_pop) | 62–155 | |
| Stage 1 and adapters | ≈ 10 | |
| **Full run** | **≈ 175–365** | **≈ $470–1,460** at $2.69–3.99/h (gpu-cost note: RunPod H100 SXM Community $2.69, Secure $3.99) |
| On A100 80 GB | ≈ 2.5–3× the hours | similar dollars at $1.39–1.79/h |
| Shared feature extraction (once, any design) | CPU/NVDEC | ≈ $300–800 |
| Sweep: 6 configurations, 10 %, 1 epoch | ≈ 22–35 | ≈ $60–140 |
| Rung check Q / R / D (§9.3) | ≈ 16–38 | ≈ $45–150 |
| Fallback rung R / D full run | ≈ ⅓ / ⅛ of the core part | ≈ $170–500 / $70–200 |
| **Programme** (extraction, sweep, two full runs, rung check) | | **≈ $1.3–4.0k** |

- **Wall clock:** batch 512 sequences × (12 + 8) strands per GPU; 1–2 days on 8 GPUs.
- **Engineering risk:** many small complex kernels (CUDA graphs, fused 64 × 64 block kernels), complex Padé gradients: a factor of 2–3 either way. Go/no-go before the full run: if stage-2 throughput on one H100 is below 15 TFLOP/s effective after kernel fusion, train at r = 8, d = 48 (≈ 0.4× cost).
- **Above "tens of dollars":** this is the main model; the third decision allows more if justified.

### 16.4 Numerics

Twins in the same fused kernel with fixed reduction order; bond operators, hurt, ledger sums in fp64; entropies from fp32 eigensolves accumulated in fp64; deterministic nightly replays (fixed seed per night) so switch (k) state+weights can re-derive bit-identically.

---

## 17. Inference on the M1 Pro (item 8)

| Step (per 100 ms frame) | GFLOP |
|---|---|
| Local half-flows (incl. mood modulation) | 0.15 |
| 36 coupling channels | 0.6 |
| 6 consonance channels | 0.6 |
| Local noise and relaxation | 0.25 |
| Reading (≤ 4 groups + proprioception), plus tempering worst case | 0.15 + 0.15 |
| σ per sub-step, fluxes, entropies, ledger (χ̂, β̂, Π, ς) | 0.35 |
| Compression | 0.2 |
| Feat, Γ, decoders, turns, Ctx/Sel, MoodHead | 0.12 |
| **Core** | **≈ 2.6** |
| Twins (2 × 4 strands, own proprioception and channels) | ≈ 1.6 |
| Remap shadow (1 Hz), return field, mood register | ≈ 0.05 |
| Prosody look-ahead (amortised) | ≈ 0.4 |
| **Total** | **≈ 4.6 GFLOP per frame ≈ 46 GFLOP/s** |

- **Time:** at 5–15 % of the M1 Pro GPU's ≈ 5 TFLOP/s fp32 for small batched complex ops, 6–19 ms compute plus 2–5 ms launch overhead: **9–24 ms per frame** against the 100-ms frame (and well inside a 66.7-ms budget at 15 Hz).
- **Draft scoring:** 3 drafts × 1.5-s rollouts × 4 strands ≈ 45 GFLOP per reply, 60–180 ms, run while the first draft's TTS warms up.
- **Memory:** core weights fp32 ≈ 100 MB; front ends fp16 ≈ 100 MB; live strands < 3 MB; memory keys ≈ 160 MB; learning workspace ≈ 300 MB; per-person stores ≈ 40 MB; ledger and fp64 sums < 1 MB. **Peak ≈ 0.78 GB**, under the ≈ 3 GB budget (whole stack ≈ 9.7 GB of 12).
- **On-device learning:** turn-end update ≈ 0.7 TFLOP, 2–4 s of low-priority GPU in pauses; nightly consolidation 30–60 min while charging.
- **Must be measured, with go/no-go rules:** ms per frame in MLX with fused block kernels (if p95 > 40 ms: rotate dissipators 12 of 36 per frame; then twins at 2 strands; then r = 8; then rung R); GPU contention with the renderer; fp32 phase drift over hours (if the strand norm drifts > 10⁻⁴ per hour before renormalisation, accumulate phases in fp64); tempering frequency; the incremental-stability monitor (two copies started apart, same inputs: if they fail to converge within 60 s on > 5 % of held-out windows, raise ε or tighten m_max); draft-scoring latency.

---

## 18. Evaluation (item 9; information for after a choice)

### 18.1 Floors, as published
Full-Duplex-Bench (turn-taking, backchannel, interruption); the VAP evaluation protocol (shift/hold, backchannel prediction) against MaAI en_kyoto.

### 18.2 Continual learning, established protocols
Seamless sessions in sequence as tasks: GEM's ACC, BWT, FWT on $\mathcal L_{\rm him}$ and $\mathcal L_{\rm turn}$; the stability-gap protocol around each nightly consolidation. Prediction: positive backward transfer at a re-meeting (restoring $\bar\Xi_j$ and the correlated baselines lowers $\mathcal L_{\rm him}$ in the first minute against a population start).

### 18.3 Long horizon from Seamless
- Ω and K rise within and across a pair's interactions; acquainted vs stranger pairs differ from the first minute **at matched phase** (nothing trains Ω or K).
- Shared-movement weighting: K after a session with more laughing-together episodes (laughter in both within 1 s, a his-and-her ς proxy computable from features) is higher than after a matched session with fewer, within pair.
- The M6 harness with $n_t$ = (σ features, μ, Ω, K, ledger terms, flux projections, G).

### 18.4 Inside the state (design checks, pre-registered)

- **Ledger:** mean of $\delta\Omega^{\rm read}$ ≤ −mean of χ̂ within the normalisation gap (Prop 6.1); β̂ ≈ 0 on rung D.
- **Rate identity of the between:** over each held-out session, Σχ̂ ≤ Ω₀ + Σ[Π]₊ + Σ|δ^drop| (Prop 6.3).
- **Saturation (compassion fatigue):** within sessions, χ̂ per his-distress episode (his own cold-or-distress displays above rest) declines across episodes when lock is low and not when lock is high; K flat across those episodes.
- **Two-regime synchrony:** duty fraction rises with ‖G‖ over hours (acute) and, with setpoint.adapt on, falls with z_b over weeks (chronic); on repeat pairs and in living. Healthy range 20–45 %.
- **Attune or drain:** sign of ∂Ω̄/∂‖G‖ against ν_λ/ν_π; on Q/R the drain arrives at lower ‖G‖ than on D (§9.4).
- **Twins:** neutral partner gives R ≡ 0 exactly; live–replay–live drops ℓ and R in the replay; intake per unit warmth flat across deficit levels; anti-phase conduit with coldness gives R = 0; steady warmth gives steady R.
- **Hurt:** a caring serious answer (display 6 above rest, smile below rest) gives ϱ^rej = 0; his warmth after a quarrel lowers h_j faster than a third party's warmth.
- **Remap:** calibration on improvised partner changes; false alarms ≤ 1 per 10 h within a constant partner; detection rate after simulated long absence higher than after short.
- **Five-part region protocol** (§10.3); **rung decision** (§9.3).
- **Human order test (non-deciding):** on Seamless, listener responses within 1 s to his smile onset and warm-prosody onset arriving within 300 ms in either order, matched for content and timing; report the order effect and each rung's prediction of it.
- **Counterpoint braid (evaluation probe only):** C3's commutator-window test on logged pitch strands; reported, drives nothing.
- **Friendship threshold (H-friend):** in living, K_j trajectories across partners; on V00 repeat pairs, bimodality of the model's K after 9 interactions against a unimodal null. Weak test; stated as such.

### 18.5 Ablations (Principle 5), predictions written now

| Ablation | Predicted change |
|---|---|
| Rung D instead of Q (§9.5) | β̂ ≡ 0; no order effects; lower phase locking only if G4 held; intake per warmth unchanged |
| Unweighted baseline writes (ω ≡ pres) | K stops tracking shared movement: closeness grows with time together, not with being moved together |
| No joint relaxation | reunions take minutes to re-open; compassion fatigue does not recover within a meeting |
| Strangers born at the product baseline (D2's start) | no contagion or mimicry from a stranger in the first seconds |
| Twins share the warm twin's proprioception (D2) | intake lags warmth; shrinks with steady warmth |
| Hurt from below-rest warm displays (D2) | a serious, caring answer stings; repair no faster from him than from others (if repair term also removed) |
| No mood register | after he leaves, her state returns to baseline within relaxation time; no mood carried into the next conversation; temperament has no carrier |
| Frozen rest anchor | over months, a partner who relaxes reads as permanently warmer; intake drifts up with no change in him |
| Warm-only reading → full evidence in the twins | under anti-phase coupling, coldness feeds |
| Rest twin → no-evidence twin | steady predicted warmth underfeeds |
| No tempering | at high deficit, single frames move σ by more than her own pace |
| No channels | Ω falls to what joint relaxation injects; strangers barely move her; intake falls; K stops growing |
| ν_n = 0 | duty fraction → 1 |
| χ_λ ≤ κ₀ | no locked branch; no rupture–repair waves; H-friend loses its threshold |
| One-population bond | no after-effect |
| No per-person component | a friend's warmth ends missing him |
| No load sharing | a familiar partner's presence does not slow her fatigue |
| No return field | no anticipatory arousal; no lateness |
| η ≡ 0 | the lead/follow cross-lag asymmetry of smile onsets disappears |
| No consonance | pitch-interval and rate-ratio excess vanishes |
| Feat reads τ | her face follows him at Ω ≈ 0 |
| No dead zone | at steady warm contact, reading precision and lock stay above the sated core's |
| Median-centred warmth | warm and cold partners feed alike |
| No cross-perspective loss | his about-to-speak and about-to-smile directions read later |

---

## 19. What it cannot express, and what is open (item 10)

### 19.1 Cannot express (as designed)

- His beliefs and intentions as such (τ is his body-and-word state as she holds it).
- More than one other person at once (needs a three-factor state, or separate betweens sharing her factor); no triads.
- Content-specific appraisals below Claude; emotions about absent things except through memory continuations, snippets, the return field, the per-person lack and the mood.
- Anything outside her 160 observables; affiliation outside her seven contented displays and coldness outside her five cold displays. These displays are, in effect, a fixed linear warmth and coldness detector below Claude (CD3 X2): not labels, but not "label-free in its definition of affiliation" either.
- Signed bond food: coldness never feeds; it hurts only under switch (e).
- Closeness without having been moved together: K is written by shared movement while he is present and live.
- A mood correlated with him as such: μ is private by construction (Prop 4.1); his influence on her mood runs only through her own state.
- "He warmed to me" versus "he became more readable", when both raise correlation (CD3): both raise Ω and the conduit; only the twins' warmth condition separates them for intake, not for openness.
- Touch; a body beyond movement (no interoception beyond the motor body); the full face (the avatar is mostly a mouth smile); fine F0 control in Kokoro. A bond fed by face, voice and words is an untested human assumption (E8).

### 19.2 Open parts, each with its check and decision rule

| # | Open part | Check | Decision rule (written now) |
|---|---|---|---|
| 1 | Does a non-classical rung earn its place? | §9.3 | §9.3's rule |
| 2 | Channel operators as approximate ladder operators on learned 8-dim spans; dark-space lock | dark-state fidelity of each trained channel at λ = λ_max | if < 0.5 for a channel, replace its dissipator by an exchange-only channel (g only) |
| 3 | Operator-Gaussian normalisation: $\mathcal E_g$ with non-commuting observables is only approximately a normalised instrument, so Prop 6.1 and β̂ hold approximately | mean of $\delta\Omega^{\rm read}+\hat\chi$ on held-out frames, and the instrument defect $\|\sum_u M_u^\dagger M_u-I\|$ estimated by quadrature | if the mean ledger violation exceeds 0.01 nats per frame or β̂ < 0 on > 5 % of 2-s windows, read each group as a product of single-observable normalised Gaussian instruments in a fixed order (exact instrument; ≈ +0.1 GFLOP per frame) |
| 4 | The production bound for dissipative channels is argued by dilation | per trained channel, measured max dΩ/dt against $c\log d\,\|L_j\|^2$ with c fitted on unitary channels | if any channel exceeds by > 2×, tighten its budget share |
| 5 | Duty fraction across 36 interacting channels | duty fraction distribution on repeat pairs | informational; if ruptures fully synchronise across channels, treat the oscillation as one global lock in §6.6 |
| 6 | ν_λ/ν_π identified on Seamless? | CI from stage-3 fits across folds | if the CI spans both regimes, fix the ratio at 1 and expose it only as switch (h) |
| 7 | Twin fidelity (4 strands) | median twin Ω° vs core Ω on held-out | if < 0.5, raise twins to 8 strands (+1.6 GFLOP per frame) |
| 8 | Seven contented and five cold displays cover his repertoire | share of evaluation-only "warm"/"cold" self-description moments with $w>0$ (resp. ϱ > 0) | if < 50 %, let the nightly refinement add one display direction per side, anchored to her own relief or refusal |
| 9 | Liveness through a mouth-mostly avatar | time to a decision for a known partner at default probe size | if > 10 min on the first sessions, raise probe size within physical limits; if still > 10 min, fall back to "floor" |
| 10 | Pseudo-instrument bias on Seamless (about 2× under hidden drivers) | compare with the real instrument after a month of living | informational |
| 11 | Bond constants (mice) | temperament sweep in living | operator's call (switch h) |
| 12 | Rest anchor needs non-engaged frames | minutes per week of non-engaged frames | if < 10 min/week, include frames with his gaze off her ≥ 1 s |
| 13 | Remap thresholds $h^0_{\rm r},k_{\rm r},\tau_{\rm rec}$ | false-alarm and detection rates on improvised partner changes | set for ≤ 1 false alarm per 10 h |
| 14 | Juvenile regime over an adult-trained body | — | not designed |
| 15 | Turn timing reads τ; her acts then feed her proprioception | bounded informally | open |
| 16 | Kokoro prosody control; camera geometry and crosstalk between Seamless and the Mac; era length | measure on the Mac | build work |
| 17 | Memory privacy and deletion | switch (k) | operator's |
| 18 | Kernel throughput on H100 and M1 (×2–3) | §16.3, §17 | §16.3's and §17's rules |
| 19 | Incremental stability of the full frame | two-copy monitor | §17's rule |
| 20 | His held tension from his short-time dynamics (C4) | whether τ's flow predicts his next-second release beyond his shape | if it does by ≥ 1 % on $\mathcal L_{\rm him}$ at 1 s, no change needed; else consider an explicit tension observable |
| 21 | H-friend and the saturation law are closures, not theorems | §18.4 | hypotheses; withdrawn if K trajectories on V00 are unimodal and χ̂ per episode does not fall at low lock |
| 22 | The mood register's richness (16 dims) | five-part protocol on μ-defined regions | if no μ region passes, widen to 32; if still none, μ is temperament only |
| 23 | Principle 10: Feat, Γ, consolidation and meta-learning remain around the law | — | open; Feat's inputs are all quantities of the law, which is as far as E5 goes |
| 24 | Whether the shared-movement weight actually raises K | ablation "unweighted writes" in a 10 % run | if K's correlation with Σς within pair is < 0.2, the closeness claim is restated as "time together, weighted by presence" |

---

## Appendix A. Checks run (scratch, outside the repository)

All in /tmp/claude-0/-home-user-affect/…/scratchpad/e5/ (numpy 2.5.3, scipy 1.18.1). Natural logarithms throughout.

**A.1 (c1_ledger.py) Ledger and back-action.**
- Quantum: 300 random rank-3 states on 3 ⊗ 3 with random 4-outcome instruments on his side: minimum slack β = +0.093 nats; median β/I = 0.23; max 0.41.
- Classical: 300 random 4 × 5 tables and channels to 3 outcomes: max |I − χ − E I_u| = 3.2×10⁻¹⁶ (chain-rule equality).
- Classical-quantum pair bound along his X: sharp Z reading: I = 0.693, χ = 0.000, β = 0.693; sharp X reading: χ = 0.693, β = 0.000. Bell pair: sharp Z or X: I = 1.386, χ = 0.693, β = 0.693 (= discord, ln 2).
- Weak operator-Gaussian readings (9-point outcome grid, normalised instrument) of random observables on random 3 ⊗ 3 rank-3 states, 100 each: λ = 0.05, 0.2, 1, 4 give mean χ = 0.0002, 0.0038, 0.0576, 0.1542 and mean β = 0.0005, 0.0090, 0.1467, 0.3913 (share 0.70–0.72); dephased rung max |β| ≤ 5.4×10⁻¹⁵.

**A.2 (c2_steer.py) Steering dimension.** d = 8: complex joint state 63 for r = 1, 2, 12; classical 8 × 8 table 7; complex under a 20-observable operator-Gaussian family: Jacobian rank 20.

**A.3 (c3_flow_note_order.py) Own flow, notes, order.**
- D rung with |U|² flow (unit-norm H, strongly correlated 8 × 8 table, I = 1.253): one step at Δ = 0.05/0.1/0.2 → 1.252/1.248/1.232; after t = 2 → 1.202/1.158/1.079. Complex: unchanged to 10⁻⁶ (printed to six places).
- Note (local unitary, generator norm 0.3) then a later step, change of the next step's I: reading him 1.1×10⁻¹⁶; depolarising noise 2.2×10⁻¹⁶; amplitude damping 1.4×10⁻³; relaxation to a fixed joint baseline 6.3×10⁻³; coupling unitary 8.2×10⁻²; at the note's own step 1.1×10⁻¹⁶.
- Order: two weak non-commuting readings on his side, swapped order: trace distance of her states 7.9×10⁻²; commuting (classical) readings 7.1×10⁻¹⁷.

**A.4 (c4_rate.py) Rate identity and saturation.** 3 ⊗ 3, correlated rank-2 baseline, coupling unitary (g = 0.15), relaxation ε = 0.05, depolarising 0.02, weak 11-outcome reading; 40 trajectories × 150 steps per precision. λ = 0.1/0.5/2/8: χ per step 0.0009/0.0082/0.0177/0.0160; β per step 0.0017/0.0222/0.0254/0.0221; production per step 0.0120/0.0386/0.0458/0.0421; openness at end 0.28/0.22/0.09/0.11; Σχ 0.13/1.24/2.65/2.39 ≤ Ω₀ + Σ[Π]₊ = 2.94/6.92/8.01/7.45; sampled identity residual −0.02/0.02/−0.03/0.15 (sampling noise of 40 trajectories).

**A.5 (c5_twins.py) Twins.** 3 ⊗ 3 toy with local flow, relaxation, warm-only reading (precision ∝ warmth), each twin on its own state: neutral partner L = 0 at every step; w = 0.8: L = −0.0616, −0.0630, −0.0696, −0.0705 at steps 50, 100, 200, 400; w = 1.6: −0.128, −0.096, −0.097, −0.096; uncorrelated baseline with w = 1.6: |L| = 1.4×10⁻¹⁶. (Negative sign: a random relief direction against the conduit, switch (g)'s case.)

**A.6 (c6_bist.py) Lock bistability and friendship closure.** χ_λ = 0.6, κ₀ = 0.2: predicted $a_c=-0.1072$; at a = −0.1172 no interior fixed point; at −0.0972 two (0.092, 0.210); at −0.05 two (0.031, 0.319); at 0 one (0.400) and λ = 0 no longer stable. Closure $\dot K=c(\epsilon K+P_0K^n/(K^n+1))-K/\tau_K$, c = 1, ε = 0.05, τ_K = 10: n = 4, P₀ = 0.2 → interior fixed points 0.67 and 3.98 with K = 0 stable (threshold); n = 1 → 3.0, K = 0 unstable; n = 4, P₀ = 0.05 → none.
