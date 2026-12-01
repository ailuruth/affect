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
- Hence the steering count is **not** an advantage at the family used; M2 becomes a diagnostic (§9.4). I also found that the D rung as D2 built it (flows as $|U_{ab}|^2$) erodes openness during her own motion: one 0.1-s step of a unit-norm flow takes a strongly correlated 8 × 8 table from 1.253 to 1.248 nats, and two seconds to 1.158, while the complex rung holds it to 10⁻¹⁶ [scratch, A.3]. That is a defect of the rung, not a capability of the complex state: a classical rung carrying her rhythms as cyclic permutations of a phase register keeps openness exactly. E5's D rung is rebuilt that way (§9.5), so the comparison in §9 is fair.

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
