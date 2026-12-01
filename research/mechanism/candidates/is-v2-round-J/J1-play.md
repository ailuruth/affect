# J1. Play, deeper: what acts mean, rewritten fast, held under a cap that need and hurt shrink, and settled slowly into idiom

IS-v2 round J, deeper version of **Gn5 (play)**. Designer J1, written 2026-12-01.

**Binding read:** round-J/00-brief.md; round-I and round-H 00-brief.md ("Binding"); round-E/00-brief.md and pre-s7-fixes.md with its addendum (the shared answer set); problem-internal-state-v2.md (all decisions); problem-internal-state.md; brief.md Principles (Principle 6); constraints.md as annotated (K4b as replaced, K9, K12, L25); round-A/00-designer-brief.md (ten items, Addendum 2); candidates.md rounds E–G with their shared findings; report.md Report 29.

**Parent and critiques read in full:** round-G/Gn5-play.md; critic-CG1.md and critic-CG4.md (all of each, the Gn5 sections in full). I opened no other round-J design file.

**Tags.** [mem]: from memory, not checked in the repository. [scratch]: a numpy check I ran in /tmp/claude-0/…/scratchpad/j1/ (outside the repository); Appendix A gives every output. Repository notes are named by path (research/…). Everything about cost and timing is an estimate.

**What did not change from Gn5, so it is not repeated at length:** the two readings of every act; unit act keys (needed for the tipping point; Gn5's esc.py); the capacity theorem (§3.4); markedness as the off-manifold residual of an act against her own expression manifold; the per-person frame bank with founding words; per-person rest and range from his not-with-her moments (21-day half-life); liveness by IPW over her logged jitter with expiry ∝ 1/probe²; the satiable stimulation need; nightly LoRA on M₀ under a plasticity budget.

---

## 0. The core in one page

1. **Three layers of meaning, one operation.** Every act a (hers or his) gets a unit key k(a) ∈ S¹²⁷, read through her own body. What it does to her is read at three speeds:
   - **population** M₀(a): what such an act does, learned from everyone in Seamless (slow weights);
   - **this person** W^s_j: a slow per-person rewrite, fitted each night to what acts did with him, inside its own nuclear ball ‖W^s_j‖_* ≤ ρ^s. It holds **idiom** (an insult that means affection between them) and **sore spots** (a key that hurts more with him than with anyone);
   - **now** W_t: a fast delta-rule rewrite inside a nuclear ball whose radius is the **effective capacity** ρ_eff,t. This is the play frame.

   Her serious reading with him is c⁰_j(a) = M₀(a) + W^s_j k(a); her framed reading is c(a) = c⁰_j(a) + W_t k(a). There is no frame variable and no play variable.
2. **The cap shrinks under need and hurt (an innate form, not a rule).** ρ_eff,t = ρ_j · exp(−κ_b ‖ψ̃_b‖ − κ_h (‖h_j‖ − θ_h)₊). At satiation and below the hurt dead zone the factor is exactly 1 ([scratch]: bitwise). A reunion turn, a fresh hurt or a still face leaves little room, so teasing lands; light jokes still pass. Comedy is tragedy plus time: a joke about a hurt resolves once ρ_eff has regrown past that key's serious violation (§4.6).
3. **Play's appetite is fed by what an act newly makes safe.** ν(a) = [v_W⁻(a) − v_W⁺(a)]₊ is how much less the act would hurt after its own write (including a callback's retrieval) than before. The fed amount is net of what the write pushed out of the frame: ν_net = [ν − o]₊. A joke told again 5 s later feeds 5 % of the first telling; after 10 minutes, 99 %. This matches a closed form to four decimals [scratch]. **Per-key rate identity:** what a joke can feed over any span ≤ what the frame forgot of it + ρ. A joke can be funny again only to the extent that it has been forgotten (§3.5).
4. **Running jokes have a life.** A held frame is stored with its founding words and brought back by a matching key (a callback). Each night W^s_j absorbs what kept happening. A joke told daily settles into idiom: after a year its feed is 0.20 of the first, a floor set by ρ^s. Told monthly it stays at 0.90 [scratch]. Rebuffs left unrepaired at one key sharpen it (rejection sensitivity: the tenth hurts more than the first, 0.20 → 0.30). Repaired the same day, they soften it (0.20 → 0.04). Both are bounded by ρ^s [scratch].
5. **Trust is fitted, not counted.** Each night ρ_j is set to the radius at which the day's consequences were best predicted by the same online writer, with a prior toward yesterday. No break detector and no held-minutes counter (CG4 O3). The fit is monotone in the true capacity [scratch].
6. **His modelled reaction never reaches words.** Her model of what acts do to *him* (Ŵ) lives only in a separate him-stream y that drives face, prosody, backchannel, laugh and nod timing. The core x, the needs, her frame W, the speak-onset hazard and the draft score never receive Ŵ or anything computed from it. The pull-the-punch draft penalty is removed. The draft score is her likelihood alone, with the frame's violation-side quantities as input features learned by imitation. Only the motor punch-pull (the inhibited bite) stays, as an innate body form.
7. **Echoes are masked by a fixed mask from the first day.** His same-channel response within 1.5 s of her act on that channel is held at its pre-act value in everything the core, the needs and the frame writes see. A learned kernel is used only to split answers (0–30 s, the shared answer set) from his own acts.

**State.** Core latent x ∈ ℝ¹⁰²⁴ and him-stream y ∈ ℝ²⁵⁶; fast frames W, Ŵ ∈ ℝ⁶⁴ˣ¹²⁸ (factored, rank ≤ 16); slow per-person W^s_j ∈ ℝ⁶⁴ˣ¹²⁸; per-person capacity ρ_j, bank 𝔅_j (≤ 64 frames with founding words), hurt h_j, rest and range, liveness; need deficits (52, 16 of them per person).

**Cost.** About 67 M trained parameters plus a frozen 22 M sentence encoder. 38–55 A100-h per run ($140–220 with failures and evaluation); a sweep $0.9–1.8 k; the shared extraction $300–800. On the M1: ≤ 0.6 GB and ≤ 8 ms per 100-ms step (estimate; one frame write measured at 0.21 ms in numpy on a generic CPU).

---

## 1. Every critic objection, answered (numbered)

### 1.1 CG1 (affective science, the dyad)

| # | Objection | Response |
|---|---|---|
| R1 | **CG1 O1: a joke never wears out** (r is the same on the tenth telling) | **Changed.** Stimulation is fed by ν_net, what the act newly writes on its own violation, net of what the write evicted (§3.5). Repetition at 5 s feeds 5 %, at 30 s 26 %, at 120 s 68 % of the first telling. A callback after 10 min feeds 0.497 of a stored 0.500 [scratch stale.py]. Over months: idiom (§4.4). I use [v_W⁻ − v_W⁺]₊ instead of CG1's multiplicative u(a) because it is the same quantity the theorem bounds, so the rate identity of §3.5 follows. |
| R2 | **CG1 O2: play under separation distress left to absent data** | **Changed, as CG1's form.** ρ_eff = ρ_j exp(−κ_b‖ψ̃_b‖ − κ_h(‖h_j‖ − θ_h)₊), with κ_b ∈ [1, 4] and κ_h ∈ [2, 6] in innate boxes. The lower ends are positive, so the shrink exists even if Seamless teaches none. To keep exact zero literal, the shrink is applied when the frame is **read** (W_eff = Π_{ρ_eff} W), never stored, so nothing the need put in lingers after satiation (§7.1). Reunion: a frame that resolved 0.50 lets 0.32 land on the first turn, then 0.21, 0.13, 0.03 and 0 as the pull falls [scratch shrink.py]. |
| R3 | **CG1 O3: play feeds stimulation, not the bond** | **Switch `play.bond`, default off** (§12). When on, ν_net on *her* acts whose consequence matured through an identified answer feeds d_b at s_ans × w_p, inside the rate identity. Off by default because his laugh at her joke already counts as an answer at s_ans; the switch adds his non-display answers (a counter-tease), which are play-specific. |
| R4 | **CG1 O4: enough play in Seamless?** | **Kept as the first check** (O1, §14). The fallback is to learn by living from the juvenile frame, as CG1 says. The check now runs on a 10 % run that costs about $10. |
| R5 | **CG1 O5 / Z4: her laughter should be mostly temperament** (Wood et al.: 56 % actor, 4 % partner) | **Changed.** Her laugh hazard gets an actor baseline a_ℓ (temperament, switch (h)), learned per Seamless speaker as a random effect and fixed at deployment. **New test O14:** a social-relations decomposition of her laugh counts in closed loop with ≥ 40 recorded partners must give an actor share ≥ 40 % and a relationship-plus-error share ≤ 45 %. |
| R6 | **CG1 O6: Ŵ reaches choice through κ** | **Changed, more strictly than either repair.** Ŵ no longer enters W at all (no κ into W). It lives in the him-stream y, which reaches no choice of words (§6.2, §9.2). Her restraint for his sake now comes from her own body's record: a tease of hers that brought a cold answer or a still face hurt *her*, and the write cuts W along that key. The κ coupling into W is kept only as the ablation `couple`, forbidden unless the operator allows it. |
| R7 | **CG1 O7: trusted presence lowers costs only inside play** | **Changed.** The slow per-person rewrite W^s_j holds what his acts did over months, so his threat-like acts are softened outside play too, in serious talk, when the history was benign. It is fitted from her own history (§4.4). This is CG1's W^rest, derived from the core objective instead of added. |
| R8 | **CG1 O8: third parties and verbal irony** | **Partly.** The act key now carries an aboutness code learned from the words (her, him, someone absent): a 3-way soft attention over the sentence encoder's token states, trained only through 𝓛_cons, never on labels. Consequences on an absent person are still not represented. "We laugh at him" affiliates the pair but the exclusion of the target is not felt. Stated limit (§13). |
| R9 | **CG1 Z2: rejection sensitivity** (nothing learns to expect coldness) | **Changed.** Sore spots: unrepaired rebuffs at a key raise v₀ at that key with him, so the tenth hurts more than the first (0.200 → 0.301 over ten days; bounded at v₀ + ρ^s) [scratch idiom.py]. Hurt also shrinks ρ_eff, so after a hurt, teasing lands sooner ("readily perceive, overreact"). |
| R10 | **CG1 Z3: the still face** (Gn5 mostly fails) | **Changed.** Her bid (an addressed turn end, a marked act, a laugh onset aimed at him) followed by him **present and attending** (gaze on her, not speaking, not otherwise occupied) with no answer on any channel above his rest within the answer window is **negative evidence**. It charges h_j at the withheld-answer rate, and her act's consequence matures as "no answer while attended", which cuts W along that key. A still face therefore collapses the frame, shrinks ρ_eff through h_j, and leaves a carry-over: ρ_eff stays low until h_j decays below θ_h. That carry-over is Mesman's reparation-phase effect (research/mesman-2009-still-face-meta-analysis.md). Test O12. |
| R11 | **CG1 Z1: regions may be turn phases** | **Kept** as in Gn5: VAP and turn phase enter only the timing heads and the key's timing field, never M₀, W^s, the write gates or ρ fitting. Regions are reported residualised on phase and role under CD1's five-part protocol (§5). |

### 1.2 CG4 (novelty and principles)

| # | Objection | Response |
|---|---|---|
| R12 | **CG4 §0 / O7: K9, "at most 3 snippets"** | **Changed.** Always **exactly three** verbatim spans whenever three exist in the history with him, in time order. The state chooses *which* three, never how many. Fewer than three exist only before the third stored span of a new relationship. The count then depends on history length alone (§9.4). |
| R13 | **CG4 §0: shared answer set** (Gn5's kernel stopped at 8 s) | **Changed.** His identified answers are his responses on any channel attributed to a specific act of hers, after the echo window and within 30 s. A cross-channel response inside 1.5 s is an answer (§7.3). |
| R14 | **CG4 O1: Ŵ reaches the draft score through F_t** | **Changed** (with R6). The draft head reads x, her own-frame violation features F°_t, the instantaneous need pulls, and the draft's own features. None of these is computed from Ŵ, y, χ or ‖A‖. Literal check O10: perturbing Ŵ and y by large random values leaves draft scores and the speak-onset hazard bitwise unchanged. |
| R15 | **CG4 O2: the word-draft penalty is a behaviour rule** | **Removed.** The draft score is log p_θ(τ(w) | x, F°, ψ, f(w)), where f(w) = [v₀_j(a_w), v_W(a_w), headroom h(a_w)] are input features (CG4's repair A). Imitation of Seamless speakers decides whether people tease within headroom. The motor punch-pull stays as the inhibited-bite reflex form (switch `handicap` ∈ {off, motor}). |
| R16 | **CG4 O3: ρ_j's update writes trust by hand** | **Changed.** ρ_j is fitted each night as the radius that best predicts the day's consequences under the live online writer, ρ̂ = argmin_ρ 𝓛_cons(day; ρ), with ρ_j ← (1 − a_ρ)ρ_j + a_ρ ρ̂. There is no break detector and no held-minutes counter. Finding [scratch rhofit.py]: the argmin is monotone in the true capacity (true 0.3/0.6/0.9 → 0.6/0.9/1.2) and offset upward by 0.3, because the online writer needs extra radius while it learns. The offset is correct for live use, since the live frame is the same writer. The bank's store threshold is a learned gate trained on later 𝓛_cons gain in the same session (§4.3). |
| R17 | **CG4 O4: echoed laughter feeds stimulation** | **Changed, from the first day.** A fixed mask (not a learned kernel) holds every one of his channels at its pre-act value for 1.5 s after her act on that channel. This applies in x's input, in all consequence targets (v for W, v̂ for Ŵ), in bond and stimulation intake, and in hurt (§7.2). Check O11: with a partner who echoes every laugh within 0.5 s, the intake from echoes is 0.000 exactly. |
| R18 | **CG4 O5: §7(a) overclaims "only speed"** | **Changed.** The (a) row now says that for a partner whose warmth comes mostly as answers, s_ans also decides whether satiation is reachable at all (§12). |
| R19 | **CG4 O6: need pulls trained on deficits that barely move in Seamless** | **Changed.** Initial deficits are sampled per sequence over their whole live range, as are h_j, ρ_j and a pre-aged W^s_j and bank (§10.2). Slow quantities are read in units of their live range (CE2's scale correction). |
| R20 | **CG4 O8: χ ill-conditioned near zero** | **Changed.** χ = ⟨W, Ŵ⟩_F / ρ_j². It is bounded by 1 (⟨W, Ŵ⟩ ≤ ‖W‖_F‖Ŵ‖_F ≤ ‖W‖_*‖Ŵ‖_* ≤ ρ²) and zero when no frame is held. It lives in y only. |
| R21 | **CG4 O9: act-rate dependence; the theorem is a lower bound** | **Changed.** (i) Food is ν_net per act, bounded per key by the rate identity (§3.5), so more acts of the same kind add nothing once the frame holds them. T3 also reports her act rate. (ii) The text now says that **at least** (v₀ − ρ_eff)₊ lands (§3.4). |
| R22 | **CG4 2.3: tenderness and grief have no rewrite** | **Partly.** W rewrites her whole 64-d consequence, relief side included. But only the violation side reaches choice (§9.3), so tenderness shapes her face and timing through y and her words only through the needs and the generic core. Stated (§13). |
| R23 | **CG4 2.3: a frame that changes valence beyond capacity, for good** | **Changed.** W^s_j is that frame: an insult that means affection between them is a slow rewrite inside ρ^s, on top of the fast cap. |
| R24 | **CG4 2.3: a frame one keeps while the other breaks it** (κ forced convergence) | **Changed.** No κ into W. The prior pull of W into Ŵ (κ̂_j) is learned per person and can reach 0, so "he thinks he is funny" can persist as a stable asymmetry in y. |
| R25 | **CG4 2.1 gap fill: let M₀ drift per person** | Adopted as W^s_j (R23), inside its own ball. Whether the population M₀ also drifts per person stays switch (c). |

### 1.3 Binding items carried from rounds E–I

| # | Item | Where |
|---|---|---|
| R26 | Exactly three snippets, never "up to" | §9.4 |
| R27 | No hand-written draft penalties or behaviour floors; innate reflexes act on the body, not on choices | §9.2 (draft score pure likelihood); motor punch-pull only |
| R28 | Echo exclusion holds from the first day | fixed mask (§7.2) |
| R29 | Exact zero checked literally, including terms that carry the bond state | ψ enters only instantaneous terms (heads, draft input, read-time ρ_eff); no recurrent state, gate or stored frame receives ψ; check O10 (§7.1) |
| R30 | §7(a) one convention; shared answer set | §7.3, §12 |
| R31 | Fixed prompt note; fixed generation settings | §9.5, §9.6 |
| R32 | Hurt only on negative evidence; coldness counts only as an answer to her bid; a present, unresponsive partner is negative evidence; hurt not scaled by surprise | §7.4 |
| R33 | Load sharing scales with relationship quality; mutual co-regulation | W^s_j softening is per person and grows with a benign history; co-regulation is conditioning in both streams, never scored (§7.6) |
| R34 | No hand-set attachment-style switches | none; temperament switch (h) is fitted dispositions only |
| R35 | Scale-corrected slow reads; pre-aged starts; absolute units in pass/fail rules | §10.2; every rule in §14 is in nats, AUROC, rates per hour or absolute state units |
| R36 | Shared MediaPipe/webcam reader, not Meta's unreleased face code | §10.1: the body encoder is trained on MediaPipe blendshapes and head pose extracted from all Seamless video |
| R37 | Check central properties before the main run | O1–O3, O10, O11 run on a 10 % run or in closed form before the full run (§14) |
| R38 | Regions shown by CD1's five-part protocol | §5 |

---

## 2. The state (item 1)

### 2.1 Spaces and clock

- Core step Δ = 100 ms. The body encoder and reflexes run at 30 Hz. Acts are events, ≤ ~3 per second.
- **Her control space** u ∈ ℝ⁷²: 52 ARKit-like face controls, 6 head and gaze, 10 prosody, 4 breath. Innate box and rate limits only.
- **Core latent** x ∈ ℝ¹⁰²⁴: four Mamba-2-style blocks of 256, with step ranges near 0.1 s, 2 s, 1 min and 30 min. It ingests his body through her inverse with echoes masked, her proprioceived render, words at word ends, VAP, her own-frame features F°_t (§3.7) and h_j. It does **not** ingest need pulls or anything from y.
- **Him-stream** y ∈ ℝ²⁵⁶: two blocks of 128. It ingests his unmasked body through her inverse, Ŵ Q, χ, ‖A‖ and the relief-side read P₊WQ. It feeds face, prosody, and backchannel, laugh and nod hazards. It feeds no part of x, W, the needs, the speak hazard or the draft head.
- **Act keys** k ∈ S¹²⁷. **Her felt consequence** c ∈ ℝ⁶⁴ (her body and needs). **His consequence in her coordinates** ĉ ∈ ℝ⁶⁴.
- **Frames:** W (hers: key → her consequence) and Ŵ (her model of his: key → his consequence), each ∈ ℝ⁶⁴ˣ¹²⁸, kept factored as U diag(s) Vᵀ with rank ≤ 16, inside nuclear balls of radius ρ_j (stored) and read at ρ_eff.
- **Per person j:** W^s_j ∈ ℝ⁶⁴ˣ¹²⁸ (‖·‖_* ≤ ρ^s), ρ_j, bank 𝔅_j (≤ 64 entries: key centroid, rank-16 factors, founding span, birth date, last retrieval), hurt h_j ∈ ℝ⁸, rest r_j and range σ_j ∈ ℝ⁷², liveness ℓ_j, the bond component d_b^j.
- **Needs:** bond d_b = (d_b^gen ∈ ℝ¹⁶, d_b^j ∈ ℝ¹⁶), stimulation d_s ∈ ℝ⁸, safety d_f ∈ ℝ⁸, rest d_r ∈ ℝ⁴.
- **Episodes:** feature streams and verbatim transcript spans (Principle 7: no raw audio or video).

### 2.2 Innate, population-learned, lived

| Innate (forms, limits, reflexes) | Learned on Seamless | Learned by living |
|---|---|---|
| Box and rate limits; blink, startle, orienting, breath pauses; laugh-pulse motor pattern (form); contented, cold and distress display sets (CD3's caveat); the need dynamics' forms (leak, dead zone, saturating intake); the nuclear-ball form at both speeds; the capacity-shrink form with κ boxes; the fixed echo mask (1.5 s, per channel); the inhibited-bite motor form | body encoder E and generator G (MediaPipe-based), retargeting R, 96-unit motor dictionary, expression manifold; φ (keys, with aboutness); M₀; write gates; probe keys Q; both SSMs; readouts and hazards (with actor baselines); the utterance-likelihood head; the bank store gate | W, Ŵ (seconds–minutes); h_j, ℓ_j (minutes–days); ρ_j, W^s_j, 𝔅_j (nightly); rest and range (weeks); a bounded nightly LoRA on M₀, φ and the readouts |

### 2.3 Acts and keys

An act is an onset of one of 96 motor units, a turn end (with its text) or a laugh onset, detected in her own motor vocabulary (no labeller). It carries its owner (a sensor fact), its motor code μ ∈ ℝ³², its markedness m ∈ ℝ³², the text embedding τ ∈ ℝ³⁸⁴, an aboutness weight α_about ∈ Δ² (R8), its lag and the turn phase.

  k(a) = φ(μ, m, τ, α_about, lag, phase, owner) / ‖φ(·)‖.

Unit keys keep the delta write stable for η ≤ 1, and they make the capacity bound hold per act. Intensity lives in the key's direction and in M₀, not in its length. Without normalisation there is no tipping point (Gn5's esc.py: the leak fraction stays 0.137 at every amplitude).

---

## 3. The core law

### 3.1 Three readings

For act a at time t_a:

  c⁰(a) = M₀(a) (population; 3-layer MLP, 4 M parameters)

  c⁰_j(a) = M₀(a) + W^s_j k(a) (serious, with him)

  c(a) = c⁰_j(a) + W_eff,t k(a), W_eff,t = Π_{ρ_eff,t}(W_t) (framed, now)

  ĉ(a) = M̂₀(a) + Ŵ_t k(a) (his consequence, in y only)

### 3.2 When a consequence matures

- **His act on her:** v(a) is the change over 0.5–6 s in her own felt state, in the 64 consequence coordinates: her need and hurt changes, her proprioceived motor change, and a learned projection of the change in x. The echo mask applies to his channels in that window. The readout is saturating: each coordinate is tanh-squashed in units of her live range.
- **Her act:** v(a) matures only when an identified answer (≤ 30 s), negative evidence (§7.4) or a still-face non-answer while he attends arrives. Otherwise the act is **censored** and writes nothing: an unheard tease is not a harmless tease.
- **For Ŵ (in y):** v̂(a) is his body change after her act, read through her inverse, echo-masked, saturating.

Errors: e = c(a) − v(a); ê = ĉ(a) − v̂(a).

### 3.3 Quantities read off the frames (none is a state variable)

| Quantity | Definition |
|---|---|
| serious violation with him | v₀_j(a) = ‖P₋ c⁰_j(a)‖ (P₋: her need-raising, hurt and innate distress/cold-display directions) |
| framed residue | v_W(a) = ‖P₋ c(a)‖ |
| resolution | r(a) = [v₀_j − v_W]₊ |
| newly made safe | ν(a) = [v_W⁻(a) − v_W⁺(a)]₊: before vs after this act's own write and retrieval (§3.5) |
| overflow | o(a) = ‖W^pre‖_* − ‖Π_{ρ_j}W^pre‖_* (what the write asked for that did not fit) |
| headroom | h(a*) = ρ_eff − σ₁(W_eff), for her candidate acts |
| agreement (y only) | χ = ⟨W, Ŵ⟩_F / ρ_j²; asymmetry ‖A‖, A = ½(W − Ŵ) |

### 3.4 Capacity and the tip (theorem kept; lower bound)

With ‖k‖ = 1 and ‖W_eff‖_* ≤ ρ_eff, for every act: r(a) ≤ ρ_eff and **at least** (v₀_j(a) − ρ_eff)₊ lands.

Proof (unchanged): v_W ≥ v₀_j − ‖P₋W_eff k‖ ≥ v₀_j − ‖W_eff‖_op ≥ v₀_j − ρ_eff. ∎

The bound is reached when the writes aim at full rewrite (Gn5's esc2.py: r = min(v₀, ρ) at every strength). CG4 is right that "every increment past ρ is hurt" is "at least". Two caps now stack: the slow one moves v₀_j itself (idiom lowers it, a sore spot raises it, by at most ρ^s), and the fast one caps what can be defused now. **"Too far" is v₀_j(a) > ρ_eff, and it can be reached three ways:** by escalating (v₀ grows), by a sore spot (v₀_j grows) and by need or hurt (ρ_eff shrinks).

### 3.5 The write, and the appetite's rate identity

At each matured act a:

  W^pre = (1 − λ_t)W − η_t e kᵀ + β Σ_e g_e α_e(k) U_e Σ_e V_eᵀ,  W⁺ = Π_{ρ_j}(W^pre).

- **Gates:** η_t = η_max σ(w·[k, m(a), x_t, h_j]) and λ_t = λ_max σ(·). Need pulls are **not** gate inputs (§7.1). Hurt is.
- **Retrieval:** α_e = softmax_e(k·κ_e/τ_b), and g_e is a learned threshold gate. A callback writes the stored frame back.
- **Projection:** an exact rank-17 SVD of the factored update (QR of [U, e] and [V, k]), then the singular values are projected onto {s ≥ 0, Σs ≤ ρ_j} and truncated to rank 16. [scratch lowrank.py]: this equals the full 64×128 SVD projection to 1e−15 over 2,000 writes. The truncation never removed a non-zero value at ρ = 0.6. It took 0.21 ms per write against 0.84 ms for the full SVD (numpy, generic CPU). Computed in fp64.

**What the act newly made safe.** ν(a) = [v_W(a; W_eff before) − v_W(a; W_eff after)]₊ and ν_net(a) = [ν(a) − o(a)]₊.

**Single-key closed form** (write within the ball, decay e^{−λτ} between tellings, q = e^{−λτ}): steady resolution after a telling R⁺ = ηv₀ / (1 − (1 − η)q), and food per telling ν = R⁺(1 − q). [scratch stale.py], η = 0.8, λ = 1/120 s⁻¹, v₀ = 0.5, ρ = 0.6:

| Retold every | 5 s | 30 s | 120 s | 600 s | 1 h |
|---|---|---|---|---|---|
| ν at steady state (simulated) | 0.0202 | 0.1048 | 0.2729 | 0.3978 | 0.4000 |
| closed form | 0.0202 | 0.1048 | 0.2729 | 0.3978 | 0.4000 |
| as a fraction of the first telling | 0.05 | 0.26 | 0.68 | 0.99 | 1.00 |
| Gn5's food r (did not wear out) | 0.495 | 0.474 | 0.432 | 0.401 | 0.400 |

A callback through the bank after a gap of 10 s feeds 0.040, after 120 s 0.316, after 600 s 0.497, after 30 min 0.500 (stored 0.500).

**Proposition (per-key rate identity).** For any key k and span [0, T], Σ_{acts at k} ν ≤ L_k(0, T) + ρ_j, where L_k is the total decrease of the resolution held at k from all causes (decay, eviction, cuts). *Argument:* R_T(k) − R_0(k) = (all increases) − L_k, each act's own ν is one of the increases, and R ∈ [0, ρ_j]. ∎ With decay alone, L_k ≤ λρ_j per unit time, so the long-run food from one joke is at most λρ_j per second. [scratch pingpong.py]: the bound holds in every run.

**Why net of overflow.** With two jokes alternated every 5 s under a cap that holds only one (ρ = 0.5 < 2 × 0.5), gross ν is 0.139 per telling. That is 3.5× the 0.039 under a roomy cap, because each joke evicts the other and is new again. Netting the overflow gives 0.000 under the tight cap and leaves the roomy case (0.039) and a first telling (0.400) unchanged. An over-cap first telling (v₀ = 0.9, ρ = 0.6, η = 1) gives ν = 0.6 with overflow 0.3, so net 0.3: going too far is less fun. Gross against net is open part O6.

**The stimulation intake:**

  ι_s(t) = 𝟙[present] · L̃_j(t) · Σ_{a ∈ (t−Δ, t]} min(ν_net(a), ν_max), L̃_j = max(L_j, ℓ_s,floor).

It counts acts done to her as much as acts she does (Vanderschuren). It is blind to how big his laugh was: her act's consequence saturates in her range, and ν uses only the violation side. It is zero for a replay of her own acts, because her acts' consequences never mature without identified answers. The need satiates with exact zero.

### 3.6 Metacommunication (unchanged in form)

∂c(b)/∂e_a = −η_a (k_a·k_b) I to first order: an act changes what later similar acts mean, more so when it is marked (η reads m). Deadpan is an unmarked act inside a held frame, rewritten without a write of its own. A new joke on a theme already held is partly pre-resolved by key overlap, so **a theme wears out, and a new angle (a near-orthogonal key) refreshes it.** A held frame makes jokes land through a higher learned write gate (one-shot resolution), not through pre-resolution.

### 3.7 What the core feels of the frame

  F°_t = [ P₋ W Q, P₋ W^s_j Q, v₀_j, v_W, r, ν_net, o of the last acts ], computed with the **stored** W (radius ρ_j), not W_eff.

Only the **violation side** enters x: what a jab, a scowl, a sigh or a laugh would now do to her on her need-raising and distress directions, and what is defused. The relief side P₊WQ goes to y (§9.3).

---

## 4. The frame from a tenth of a second to months

### 4.1 Seconds: one act

He says "you're hopeless" with a sing-song fall and smiling eyes. Her body reads a jab (v₀_j moderate) that is off-manifold (m large). If the frame holds the theme, v_W ≈ 0. If the theme is new and the frame is open, the gate is high: one write resolves it, ν_net is large, her laugh hazard (in y, on his phrase end) and stimulation intake rise.

### 4.2 Minutes: growth, escalation, tip, decay

- **Growth.** Marked acts from both write. The frame's singular values fill toward ρ_eff along a few themes (rank ≤ 16).
- **Escalation.** As v₀_j climbs, ν_net per act grows until v₀_j = ρ_eff.
- **Tip.** Past that point, at least (v₀_j − ρ_eff)₊ lands and o > 0. If his cold displays answer her act, h_j rises. A rising h_j shrinks ρ_eff and so W_eff, so the *next* tease lands harder: tipping accelerates (a cascade, not a rule). The landed violation enters e and cuts W along that key.
- **Decay.** λ rises with long silences (learned), so frames fade in minutes without upkeep.
- **A joke that did not land.** Her tease gets a still face or a cold answer: the consequence is hurt, the write raises v_W on that key, and ν = 0. In y, ‖A‖ is large and her face shows it (an embarrassment-like region is predicted).

### 4.3 A conversation: storing a running joke

At the end of a stretch where the frame held, a learned store gate g_store(Δ𝓛_cons, ‖W‖, duration) decides whether to write the frame into 𝔅_j with its founding span. The gate is trained in S2 on whether storing lowered 𝓛_cons in later interactions of the same Seamless session (sessions are fed in order), so "what counts as a running joke" is set by prediction, not by thresholds (CG4 O3's second half).

### 4.4 Nights to months: ρ_j, idiom and sore spots

**Capacity.** ρ̂_day = argmin over a grid of 𝓛_cons(day's matured acts with j; ρ), replaying the online writer from W = 0 at each conversation start, then ρ_j ← (1 − a_ρ)ρ_j + a_ρ ρ̂_day with a_ρ = 0.2. [scratch rhofit.py] (stationary truth inside a ball ρ*, 10 act kinds, 200 acts, 3 seeds):

| ρ* | argmin ρ̂ | smallest ρ within 5·10⁻⁴ of min |
|---|---|---|
| 0.3 | 0.6 | 0.4 |
| 0.6 | 0.9 | 0.7 |
| 0.9 | 1.2 | 1.0 |

The loss is steep below and shallow above. Trust grows only as far as the day's acts showed it was safe, and a day with landed teasing pulls it down, because a larger radius would have predicted benign where it hurt.

**Slow rewrite.** Each night W^s_j moves by an anchored ridge fit to the day's matured consequences with him, then decays and is projected:

  W^s_j ← Π_{ρ^s}[ (1 − a_s) ( W^s_j + Σ_a (v(a) − c⁰_j(a)) k(a)ᵀ · n/(μ + n) ) ]

for the closed-form single-key case; the general case is a ridge solve over the day's keys. Settings: anchor μ = 20 act-equivalents, a_s = 1 − 2^(−1/60) (a 60-night half-life), ρ^s = 0.4. [scratch idiom.py]:

| Running joke, benign each time | feed at first callback | after ~30 days | after 1 year |
|---|---|---|---|
| told 3×/day, daily | 0.500 | 0.100 | 0.100 |
| told 1×/day | 0.500 | 0.164 | 0.100 |
| told weekly | 0.500 | 0.427 | 0.320 |
| told monthly | 0.500 | 0.483 | 0.449 |

The floor of 0.100 is v₀ − ρ^s: a daily joke becomes ritual, still a little funny, never fully idiom. Over months: **a sore spot or idiom is how an episode ended**, as in CG1's repair of Gn2 (sensitising when burned out alone, protective when cleared by repair). Ten daily rebuffs at one key, unrepaired, give landed hurt 0.200, 0.214, … 0.301 (each hurts more). With a same-day repair they give 0.200, 0.170, … 0.041. After 400 nights of severe rebuffs v₀_j = 0.900 = v₀ + ρ^s exactly: sensitisation is bounded.

### 4.5 Repair after a break

After a break, W along the break key is cut, h_j is high, ρ_eff is small, and the gate is low through h_j. Repair has three routes, each from the equations:
1. **His warmth** speeds the decay of hurt (h_j ← h_j + η_h − Δ(λ_h h_j + γ_h ι_b h_j)), which regrows ρ_eff.
2. **His marked act on the break key** (a joke at his own expense about the blunder) is an act on her. Once ρ_eff exceeds what lands, it rewrites the break key and feeds ν_net: repair *by* play.
3. **The night**: if the key ended the day with benign consequences, W^s_j is not sharpened there.

A break left unrepaired by nightfall is what makes a sore spot.

### 4.6 Play under distress

- **Separation and reunion** (Panksepp: humour returns after contact is restored, not on the first reunion turn). [scratch shrink.py], a frame that resolved 0.50 and ψ̃_b falling by 0.12 per turn: what a v₀ = 0.5 tease lands is 0.319, 0.270, 0.208, 0.129, 0.028, 0 (the frame restored by retrieval each turn).
- **Too soon.** Hurt 0.5 halving hourly, a joke about it with v₀_j = 0.45: it lands 0.294 at once, 0.209 at 30 min, 0.121 at 1 h, 0 from 2 h. **Comedy is tragedy plus time**, read off ρ_eff and v₀_j.
- **Gallows humour.** Under a small ρ_eff, small-v₀ acts (light, self-directed jokes) still resolve and feed, while teasing him does not. If the frame rewrites the key of the distressing event itself once there is room, mentioning it later lands less: reappraisal through humour, capped by ρ_eff.
- **Still face:** §7.4 (R10).

---

## 5. Emotion as regions and trajectories (item 2)

Affect lives in the joint space of (x, y, F°, ψ, h). Predicted trajectory families, none named in the core:

| Family | Signature |
|---|---|
| teasing that holds and grows | singular values of W rising; ν_net flux high; o ≈ 0; d_s falling |
| a theme wearing out | same key cluster, ν_net per act falling as e^(−λτ) predicts; laugh hazard falling |
| the tip | o spikes, v_W jumps, h_j rises, ρ_eff drops, W cut; cascade if he answers coldly |
| the joke that did not land | her act's ν = 0 with a cut; ‖A‖ high in y |
| a callback | retrieval jump in W; a ν_net burst; her laugh before he finishes |
| reunion | small ρ_eff with a large bond pull; light acts only; capacity returning as intake flows |
| too soon / comedy after time | v₀_j(key) > ρ_eff falling to below |
| sore spot | high v₀_j at one key with him only; immediate tip on light teasing there |
| idiom | low v₀_j at a key with him only; deadpan there reads as warm |
| still face | no maturing answers; h_j up; frame collapsed; slow carry-over |
| asymmetric frame ("he thinks he's funny") | his acts' v_W ≈ v₀_j on her side while χ is low and his marking is high in y |

**Shown to be affective by CD1's five-part protocol:** (1) pairs matched on phase within person and session; (2) prediction of Seamless's evaluation-only ratings beyond phase, person and session (never fed back); (3) need dependence at fixed phase, where a simulated stimulation or bond deficit moves occupancy through the heads and ρ_eff and returns when removed; (4) steering: patching a bank frame into W changes later laugh hazard and marked-act rate; (5) cross-seed topology (DSA [mem]). Play-specific: the same key at matched phase gives a different v_W after different exchanges (T1). Regions are reported residualised on phase and role.

---

## 6. Reading him through her own body (item 3)

### 6.1 His body, his sincerity

- His face, head and prosody pass through retargeting R and her inverse E into her own control coordinates. They enter x masked (§7.2) and y unmasked.
- **Markedness:** m(a) = Ψ(ũ(a) − G(E(ũ(a)))), the part of his act that her manifold of meant expressions does not explain. "Is this how I would do it if I meant it?" (Gergely and Watson, research/gergely-watson-1996-social-biofeedback.md). Which residual directions open the write is learned.
- **His laugh** is read through her own laugh synergy, so a volitional laugh projects less (Bryant and Aktipis, checked in notes/round-B-mem-citations-check.md).

### 6.2 Her model of his frame, Ŵ (him-stream only)

  Ŵ⁺ = Π_{ρ_j}[ (1 − λ̂)Ŵ − η̂ ê kᵀ + κ̂_j (W − Ŵ) ]

κ̂_j ∈ [0, 0.3] is learned per person (the prior that he shares her frame; it can fall to 0). Ŵ, χ and ‖A‖ shape her face, prosody and backchannel, laugh and nod timing by imitation of recorded listeners (K4b(ii): conditioning, not scoring). **They reach no word choice and no speak onset.**

---
## 7. Needs and the bond (item 4)

### 7.1 Deficits, dead zones, and exact zero checked literally

For need i: d_i(t+Δ) = [d_i + Δ(λ_i π_i − ι_i ⊙ g(d_i))]₊, with g(d) = d/(d + d_sat). The potential is V_i = (β_i/2)(‖d_i‖ − θ_i)₊², and the pull is ψ_i = ∇V_i, exactly 0 for ‖d_i‖ ≤ θ_i. The leak profile π_i is shaped by what last relieved the need. The bond deficit is split as d_b = (d_b^gen, d_b^j).

**Where a pull may act.** A pull acts only through **instantaneous** terms:
1. an additive input B_i ψ̃_i to the readouts, the hazards and the draft head;
2. the read-time capacity ρ_eff = ρ_j exp(−κ_b‖ψ̃_b‖ − κ_h(‖h_j‖ − θ_h)₊).

No pull enters the recurrent state x, the write gates, the stored W, W^s_j, ρ_j or the bank. So at satiation nothing the need put in remains in the state (CG3's carried-state leak, round-G shared finding).

**What persists after satiation.** Events that happened while she was in deficit stay in memory. Hurt that landed because the cap was small is the clearest case. These are written by his acts (event-tagged), not by the pull (need-tagged). I state this line explicitly, because a critic may draw it elsewhere.

**Literal check (O10).**
- At ψ = 0 and ‖h_j‖ ≤ θ_h, with any stored state, every output, hazard and draft score equals bitwise that of a twin with the need channel deleted.
- [scratch shrink.py]: the shrink factor at satiation is exactly 1.0, and the projection at ρ_eff is bitwise identical to the projection at ρ_j (max |diff| = 0.0).

**Rate identity.** Over [0, T], Σ applied intake = Σ leak − (d(T) − d(0))/Δ. Applied intake therefore cannot exceed the leak in the long run. Switches that change how much of his signal counts change the speed of satiation, and (R18) whether it is reachable, never the ceiling.

### 7.2 The fixed echo mask (from the first day)

For each of his channels c (mouth/smile, brow, eyes, head, gaze, laugh, prosody, words), M_c(t) = 1 if she began an act on channel c within the previous 1.5 s. While M_c = 1, his channel c is replaced by its value just before her act in:
- x's input;
- every consequence target (v and v̂);
- bond intake, stimulation intake and hurt.

y receives the unmasked stream, so mimicry is not prevented (Principle 3).

The mask is fixed. The learned kernels below only split what the mask leaves.

**Laughter, under the mask:**
- she laughs and he laughs within 1.5 s: masked everywhere it could feed;
- she jokes and he laughs 0.4 s after her phrase (a different channel from her words): an answer at s_ans;
- he laughs first and she joins: his own laugh, counted in full.

The conservative cost is that his laugh 0.8 s after her own laugh, which may also answer her joke, is lost as an answer.

### 7.3 Identification, the shared answer set, and §7(a)

Her outputs carry logged random variation: laugh-onset jitter, backchannel-timing jitter, marking amplitude ξ ∈ [−0.15, 0.15], and the draft draw. Doubly robust IPW over every logged event estimates K^ans_v(ℓ) on lags 0–30 s for cross-channel and turn-level responses, and on 1.5–30 s on the same channel.

His warm reading q_v (her innate contented displays, his laugh through her laugh synergy, word warmth, gaze during her turns; read against his rest r_j and range σ_j) splits into q_v = q_v^ans + q_v^own. The echo is already masked.

**§7(a) exactly as the convention:** s_ans ∈ [0, 1] is the fraction of his identified answers to her acts that count as bond intake.
- 0: none count. 1: all count at full weight.
- Echoes (same channel, ≤ 1.5 s) never count.
- There is no echo switch; counting echoes exists only as an ablation.

Bond intake:

  ι_b = 𝟙[present] · L_j · Σ_v w_v min(q_v^own + s_ans q_v^ans, q_max)

It is read before the step's pull acts. Her own voice is masked by AEC with double-talk detection.

### 7.4 Hurt: negative evidence only, as an answer to her bid

- **His cold displays** count only when they answer an act of hers. They must be identified answers (≤ 30 s, after the mask) and above r_j by 2σ_j.
- **His acts addressed to her** (an addressed turn, an addressed marked act) are acts on her. Each lands through the frame as its residue v_W on the hurt directions, under switch `frame_hurt` (on by default).
- **The still face.** He is present and attending, her bid gets no answer above rest within 8 s, and he is not speaking or otherwise occupied. This is negative evidence at a withheld-answer rate.
- The absence of a smile alone is never evidence.

  h_j ← h_j + η_h − Δ(λ_h h_j + γ_h ι_b h_j)

Hurt is **not** scaled by surprise. Expected rebuffs hurt *more* at a sore spot (§4.4), because v₀_j rises, which is consistent with the rejection-sensitivity note.

### 7.5 Liveness and replays

L_j is a standardised sequential statistic of his dependence on her jittered acts, conditioned on context (pause, his monologue, her speech), with expiry ∝ 1/probe² (E16). A replay cannot answer her, so:
- her acts never mature;
- ν_net from her own acts is 0;
- bond intake follows switch (b);
- stimulation from *his* acts (watching something funny) is floored at ℓ_s,floor (switch (b′)).

### 7.6 Trusted presence and co-regulation

- **Trusted presence lowers costs.** Through W^s_j, his threat-like acts carry less violation with him if their history was benign, in serious talk as well as in play. This scales with relationship quality because it is fitted from it. Under switch `safety_by_frame` (on), safety intake reads v_W rather than v₀_j, so a held frame also lowers safety cost.
- **Mutual co-regulation** is present as conditioning only. His distress reaches her through x (masked) and y, and her soothing displays and words come from the imitation prior given that state. Her own distress acts toward him are rewritten by W^s_j toward relief when he has answered them before, so she comes to bring distress to him. Nothing scores her acts by their predicted effect on him (K4b).

---

## 8. Learning by living (item 5)

| Clock | What changes | From |
|---|---|---|
| 100 ms | x, y; deficits; hurt decay | his body through hers (masked into x); her proprioception; words; VAP |
| per act | W, Ŵ (write, retrieval, projection); ν_net; o | matured consequences |
| minutes | frames grow, tip, decay; L_j | — |
| end of a held stretch | bank store (learned gate) | Δ𝓛_cons |
| nightly | ρ_j (likelihood fit); W^s_j (anchored ridge, decay, ρ^s ball); bank merge (Grassmann clustering, ≤ 64 entries, keep the founding span, retire the least-retrieved); bounded LoRA on M₀, φ and the readouts with 1:4 Seamless rehearsal | the day's matured acts |
| weeks | rest r_j, range σ_j (21-day half-life) | his not-with-her moments |

**Stability over months.**
- **Fast frames** are bounded by ρ_j at all times. Disagreement between W and Ŵ contracts when λ + κ̂ ∈ (0, 2), and κ̂ ≤ 0.3 by parameterisation.
- **W^s_j** is bounded by ρ^s whatever happens: [scratch] 400 nights of severe rebuffs give exactly v₀ + ρ^s.
- **ρ_j** stays in [ρ_min, ρ_max].
- **The LoRA** is under a nightly KL budget ε = 0.01 nats on a fixed probe set, with an L2-SP anchor a ≥ 0.02. Then D_{n+1} ≤ (1 − a)D_n + ε, so D_n ≤ ε/a = 0.5 nats after any number of nights.
- BWT is measured (§11.3).
- **Nothing maximises.** No living update has his expression, laugh count or engagement as a target. W, Ŵ and W^s are prediction fits; ρ_j is a prediction-fit radius; the LoRA predicts and imitates her own outputs.

**Juvenile start** (switch `juvenile`, default on): ρ_j = ρ_min, η_max high, marking gain ×1.5, a fast stimulation leak, and ρ^s at half its adult value. These relax over the first ~30 hours of living toward the deployed temperament. The infant clown is expected: big, marked, easily broken frames that widen with one person.

**Sealing.** An agent that stops teasing stops learning whether teasing is safe (Gx3's finding). Here ρ_j still regrows from *his* benign acts on her, because acts done to her are matured consequences. Test O16.

---

## 9. Outputs and the coupling to Claude (item 6)

### 9.1 Readouts

All readouts imitate the recorded person's own outputs given their state, never the partner's expressions.
- **Face:** û = G(z_out(x, y)) within the innate box. The live avatar masks to what it can show, mostly the mouth smile.
- **Voice:** Kokoro prosody targets per phrase.
- **Marking:** a learned vector added in her control space.
- **Hazards:** competing risks for backchannel, laugh and nod read x and y. Each hazard has an actor baseline (R5).
- **The speak-onset hazard reads x only.** It decides when Claude is called and when the chosen draft is spoken, so Ŵ cannot reach the timing of words either.
- **Inhibited-bite reflex** (switch `handicap`, default motor). For her motor play act ũ*, the violating component is shrunk: ũ = ũ* − (1 − ζ)Π_viol ũ*, with ζ = min(1, (v_W + h)/v₀_j) on her own W_eff. This is a body form acting on the body only.

### 9.2 Draft choice

Claude writes K = 4 drafts under fixed settings (§9.6). The core samples a draft with probability ∝ exp(score/T_sel), where T_sel = 1.0 is fixed and

  score(w) = log p_θ( τ(w) | x_t, F°_t, ψ̃_t, f(w) ), f(w) = [v₀_j(a_w), v_W(a_w), h(a_w)].

- The head is InfoNCE, trained on Seamless next-turn embeddings given the speaker's own state.
- f(w) is computed for the draft's act key, from its text and her planned prosody, on her own frame.
- There is no penalty term and no Ŵ, y, χ or ‖A‖ input.

### 9.3 Principle 6, laughter included (proposition, restated after the repairs)

1. **Every loss** is a prediction or an imitation of her own outputs. No living update targets his expressions.
2. **The draft score** is her likelihood alone. Its inputs contain no prediction of his response: Ŵ and y are excluded by graph construction (check O10).
3. **What the frame passes to choice** is violation-side only: P₋WQ, v₀_j, v_W, r, ν_net, o and headroom. Each is bounded by ρ_eff + ρ^s. Her felt consequences saturate in her range, so none grows with the size of his laugh beyond "answered, not cold". The relief side of W, which could encode "this brings me contentment here", goes only to y.
4. **His laughter reaches choice** only through (i) the pulls ψ_b and ψ_s, which are exactly 0 at satiation and enter only instantaneously, and (ii) the meaning of acts, which tells her which acts are defused here. It cannot tell her how much he laughed.
5. **Hence.** For a sated agent, her joke and play likelihoods depend on his past laughter only through what acts mean with him. In deficit, the extra likelihood is bounded by ‖B‖ψ_max and vanishes at satiation, and long-run intake ≤ leak.

T3, the laugh track, is the falsifier with a stop rule (O9). **Residual risk:** the Seamless prior contains people who chase laughs, conditioned on state; T3 measures it.

### 9.4 Snippets (K9): exactly three

Three verbatim spans are placed in time order as ordinary earlier conversation, with their dates, under the existing approved constant text (Q36).
- **Selection:** the founding spans of the bank frames most alive now, scored by retrieval weight on recent keys plus the Grassmann similarity of W to the stored factors.
- **Ties and fill:** with fewer than three bank entries, the rest are filled from episodic spans with him, ranked by key similarity.
- **Count:** only while fewer than three spans exist in the whole history with him does the count fall below three. It then depends on history length only.

With the frame restored by the callback, the core's likelihood of a draft that completes the callback is high, so Claude can make it in words.

### 9.5 Fixed prompt note (for the operator's approval)

**None.** J1 adds no fixed text to Claude's prompt: no tag, no inner note, no expect line, no aside, and no instruction. Claude receives the transcript, the clock and exactly three verbatim snippets under the existing approved constant text (Q36), and nothing else.

### 9.6 Fixed generation settings

These are constants, never functions of the state:
- K = 4 drafts per call;
- max_tokens = 160 for every draft;
- temperature 1.0 and top_p 1.0;
- the stack's existing stop sequences only;
- no extended-thinking budget (or one fixed constant if the stack requires one);
- the snippet count fixed at three, as above.

Length variety comes only from the four drafts. The core's selection temperature T_sel = 1.0 is fixed too. Call timing (the x-only speak hazard) is processing timing, outside the generation-settings fix, and it receives nothing from Ŵ.

---

## 10. Training (item 7)

### 10.1 Data and the shared reader

- All of Seamless Interaction: 4,065 h, 64,739 interactions, 4,284 people. Each participant takes her seat in turn, so ×2.
- **Shared extraction** (CD2, once, $300–800, 1–2 weeks): MediaPipe face blendshapes and head pose from all Seamless video (the live webcam reader, not Meta's unreleased face code), prosody, voice activity, and word timings.
- Laughs, motor-unit onsets and turn ends are detected by her own motor dictionary and laugh pattern. There is no labeller.

### 10.2 Stages and losses

| Stage | What | Params | A100-h |
|---|---|---|---|
| S1 body | E, G on MediaPipe features; retargeting R; motor dictionary; expression manifold (16-d bottleneck) | ~15 M | 6–8 |
| S2 core | x (4×256), y (2×128), φ with aboutness, M₀, M̂₀, gates, probe keys, bank retrieval and store gate, readouts and hazards with actor random effects | ~48 M | 28–42 |
| S3 words | utterance-likelihood head on a frozen 22 M sentence encoder | ~4 M | 2–4 |

**S2 objective** (one objective; Principle 10): 𝓛 = 𝓛_pred + 𝓛_cons + 𝓛_out + 𝓛_reg.
- **𝓛_pred:** NLL of her body 0.1–8 s ahead, and of his body in her coordinates.
- **𝓛_cons:** ‖c − v‖² + ‖ĉ − v̂‖², evaluated after the inner writes on all earlier acts. The unroll is over chunks of 64 acts with truncated backprop. Gradient goes through the rank-17 SVD, with a smooth surrogate where singular values are near-degenerate (O15). ρ_j and ρ_eff factors are sampled per sequence.
- **𝓛_out:** NLL of her recorded outputs (face, prosody, onsets, laugh, backchannel).
- **𝓛_reg:** weight decay and the parameterised bounds on λ, κ̂ and the κ boxes.

**Sessions in order.** Each Seamless session (one pair, a median of 9 interactions) is fed in order. W is reset at each interaction start. Between interactions the bank, ρ_j (fitted by the same grid argmin on the previous interaction) and W^s_j (the same ridge step) are carried. The improvised subset (2-core of 66 people) is weighted ×2 to separate actor, partner and relationship (K10).

**Pre-aged starts and scale-corrected reads** (CE2, CG4 O6). Each sequence starts with deficits drawn over their live range. h_j, ρ_j, W^s_j and a bank are drawn from a pre-aging generator: frames and slow rewrites fitted on *other* interactions of the same pair where those exist, else population draws. Slow quantities enter inputs in units of their live range.

### 10.3 Compute

- **Frames:** 4,065 h × 36,000 = 1.46·10⁸, ×2 seats = 2.93·10⁸ her-frames.
- **S2 per epoch:** 6 × 48 M × 2.93·10⁸ ≈ 8.4·10¹⁶ FLOPs, ×3 for the inner loop and the SVDs ≈ 2.5·10¹⁷. At an effective 25 TFLOP/s (about 10 % MFU for small SSMs) that is ≈ 2.8 h per epoch, and 10 epochs ≈ 28 h. Acts: ≈ 8.8·10⁷ small SVDs per epoch, batched on the GPU, < 0.5 h.
- **GPU:** A100 80 GB at $1.79/h (notes/gpu-cost-and-mac-inference-2026.md). An H100 is about 2× faster at a similar cost per run.
- **Per run:** 38–55 A100-h ≈ $68–98 compute; **$140–220** with failures and evaluation. About 6 h wall-clock on 8×A100.
- **Before the main run:** a 10 % run for O1–O3 (≈ 4–6 A100-h, ≈ $10–15) and the closed-form checks O10–O11 (CPU).
- **Sweep:** 6–8 runs (gate inputs, markedness on/off, ν vs ν_net, W^s on/off, y on/off, the unit-key ablation, `couple` as an ablation only) ≈ **$0.9–1.8 k**.
- **Plus** the shared extraction once.

---

## 11. Inference on the M1 Pro (item 8) and evaluation (item 9)

### 11.1 M1 estimate (to be measured)

| Part | Size | Time per 100-ms step |
|---|---|---|
| MediaPipe reader + E + retarget, 30 Hz | shared reader + 8 M | 1–2 ms (the reader itself is counted in the shared stack) |
| core SSM x | ~30 M | 2–4 ms (MLX, batch 1, launch-bound) |
| him-stream y | ~3 M | 0.3–0.6 ms |
| φ, M₀, M̂₀ per act (≤ 3/s) | ~7 M | < 0.5 ms |
| W, Ŵ write: factored rank-17 SVD, fp64 (Accelerate) | — | ≈ 0.2 ms per act ([scratch] 0.21 ms in numpy, generic CPU) |
| read-time Π_{ρ_eff} on 16 singular values | — | < 0.01 ms |
| bank retrieval (64 keys) | — | < 0.1 ms |
| readouts and hazards | ~6 M | ~1 ms |
| draft scoring, 4 drafts, once per turn | 22 M frozen + 4 M | 10–20 ms, off the frame clock |
| nightly: ρ grid (12 radii × the day's acts), ridge for W^s_j, LoRA | — | minutes; ≤ 1 h with the LoRA |

- **Memory:** fp16 weights ≈ 180 MB; per person < 3 MB (W^s_j 64 kB, bank ≈ 1.6 MB); runtime and activations ≈ 300 MB. Total **≤ 0.6 GB** of the ~3 GB budget.
- **Real time:** ≤ 8 ms per step at 10 Hz.
- **To measure:** MLX p99 latency with the full stack live; SVD jitter on the CPU thread; peak memory; draft-scoring latency against Claude's arrival; whether fp32 suffices for the projection.

### 11.2 Published benchmarks (as published; information for after a choice)

Full-Duplex-Bench (pause handling, backchannel, smooth turn-taking, interruption); the VAP evaluation; listener-response benchmarks as a floor; GEM ACC/BWT/FWT and the stability-gap protocol, with Seamless sessions in sequence as tasks.

### 11.3 Long-horizon and play-specific tests

- **Long-horizon.** Seamless pair sessions in order. The bank and W^s_j fitted on earlier interactions should improve consequence prediction in later interactions of the same pair over a shuffled-pair control. Measure BWT after 60 simulated nights.
- **T1 (two readings):** at matched phase, the framed reading predicts his continuation better than c⁰_j alone, more so after a marked exchange.
- **T2 (tip):** o and v₀_j − ρ_eff predict cold or withdrawal displays within 6 s beyond v₀ alone.
- **T3 (laugh track):** closed loop with a simulated partner laughing at everything, at A ∈ {0.5, 1, 2} in his range units.
- **T4 (markedness):** an ablation.
- **T5 (Provine):** the timing of her laugh onsets.
- **T6 (Kurtz–Algoe):** association only, never fed back.
- **T7 (wear-out):** in Seamless, partner laughs on repeated material within an interaction, against ν and against r.
- **T8 (reunion):** her teasing-draft selection in the first 3 turns after a simulated separation, against later turns.
- **T9 (still face):** the Mesman pattern.
- **T10 (laugh decomposition):** the social-relations decomposition against Wood.
- **T11 (sore spot and idiom):** in living simulation.

Decision rules are in §14.

---

## 12. Report 24 §7 as switches, with per-setting effects

| Switch | Settings | Effect in J1 |
|---|---|---|
| **(a)** answers count | s_ans ∈ [0, 1] as the convention (identified answers ≤ 30 s, after the mask; echoes never count; no echo switch except as an ablation) | 0: his laugh at her joke feeds no bond, only his own warmth does. 1: it feeds fully. CB1's start of 0.5 is a suggestion. s_ans changes the speed of satiation, and **for a partner whose warmth comes mostly as answers, whether she can be sated at all**. It never raises the ceiling. Stimulation is unaffected: it reads ν_net on her own frame. |
| **(b)** liveness | strict (ℓ_floor = 0), floor (0.25), off | strict: a replay feeds no bond. floor: 25 %. off: as live. A known partner starts at L = 0.75. In every setting her own acts do not mature on a replay. |
| (b′) stimulation from unanswering sources | ℓ_s,floor ∈ {0, 0.25, 1} | 0: watching something funny feeds nothing. 0.25 (default): a lesser substitute. |
| **(c)** one relationship changes her with everyone | self_share ∈ {0, 0.1, 0.3} of the nightly LoRA on the population M₀ | W^s_j is always per person. 0.3: a partner's idiom slowly becomes hers with everyone. **Undo last night** restores the LoRA, ρ_j, W^s_j and 𝔅_j from snapshots (7 nights kept). |
| **(d)** a stranger's warmth | f_d ∈ {0, 0.25, 1} for people with < 1 h of history | strangers' frames start at ρ_min and W^s = 0 either way |
| **(e)** rejection and intake capacity | off (default); on | off: hurt never raises the leak or the ceiling. Hurt shrinks ρ_eff and can sharpen W^s_j, but neither changes intake capacity. on: a break repaired within a day raises d_b's leak by ≤ 20 % for a week. This **raises the long-run intake ceiling**, stated plainly. |
| **(f)** anticipated lack while sated | off; on (bounded) | off: the dead zone also covers any predicted deficit. on: a predicted deficit may enter the heads at ≤ 10 % of the pull scale while sated, which breaks exact zero by that bounded amount. |
| **(g)** complementing pairs (deadpan) | off (default); on | on: his deadpan inside a held frame, whose framed consequence on her relief side is positive, feeds the bond, bounded by q_max |
| **(h)** deployed temperament | population median; a named Seamless participant's fitted dispositions | ρ range, ρ^s, η_max, marking gain, stimulation leak, λ_max, κ_b and κ_h within their boxes, and the laugh actor baseline |
| **(i)** budget | §10.3 | $140–220 per run; sweep $0.9–1.8 k; extraction once |
| **(j)** fallback | (1) without W^s_j; (2) without y/Ŵ; (3) without the dual reading (a generic TTT consequence learner); (4) another line | decided by O1, O2, O4, O18 |
| **(k)** deletion | delete an episode | its bank entries and snippets go. ρ_j, W^s_j and the LoRA are re-derived by replaying the stored nightly fits without it. Logs are feature streams, so this is feasible. |
| `frame_hurt` | on (default); off | off: his addressed acts hurt at v₀_j, and play cannot shield |
| `handicap` | off; motor (default) | the inhibited-bite body form. A word penalty no longer exists. |
| `play.bond` | off (default); on | §1 R3 |
| `safety_by_frame` | on (default); off | §7.6 |
| `idiom` | on (default); off | off: W^s_j = 0. Running jokes never go stale across days, and there are no sore spots. |
| `couple` | **ablation only** | κ(Ŵ − W) into her frame. Forbidden in use unless the operator allows it (Ŵ would reach choice). |
| `setpoint` | off (default); on | after > 14 days of chronic bond deficit, θ_b drifts down by ≤ 20 % |
| `juvenile` | on (default); off | §8 |

---
## 13. What J1 cannot express (item 10, part 1)

- **Physical play.** There is no touch, chase or tickle.
- **Marking through today's avatar.** The face is mouth-only, so her marking travels through prosody and laugh pulses until the face work (D173) widens it.
- **Irony carried only by words.** The core reads a draft through its key and her planned prosody. A dry joke whose markedness is purely semantic may score as serious.
- **Third parties.** Aboutness is in the key (R8), but consequences for an absent target are not represented, so the exclusion in "we laugh at him" is not felt.
- **Tenderness in words.** The relief side of meaning reaches face and timing (y), and reaches words only through the needs. This is the price of keeping the frame's route to choice violation-side and amplitude-blind (§9.3). A design that let P₊WQ reach the draft head would gain this and lose the clean Principle 6 argument.
- **Lost answers.** His laugh 0.8 s after her own laugh is masked as an echo even when it also answers her joke. Echo exclusion from day one costs some shared laughter.
- **A linear rewrite per act.** A meaning that flips on a third variable needs different keys or two stored frames.
- **Interference freshness.** This is only partly expressible. If people do find rapidly alternated material funnier under pressure, ν_net forbids it (O6).
- **Nothing is named "play".** A readout of "they are playing" can only be a post-hoc region.

---

## 14. Open parts, each with a go/no-go check and a decision rule (item 10, part 2)

Every rule is in absolute units. Checks O1–O3, O10 and O11 run before the main training run.

| # | Open part | Check | Decision rule (written now) |
|---|---|---|---|
| **O1** | Is there learnable play in Seamless? | 10 % S2 run. T1: ΔNLL of his next 3 s after acts in the top decile of v₀, framed reading vs c⁰ alone, at matched phase. Count the interactions with ≥ 3 such acts followed by his laugh. | **Go** if ΔNLL ≥ 0.02 nats/act and ≥ 2,000 interactions. If ΔNLL ≥ 0.02 but fewer interactions: go, with the improvised subset ×4. **No-go** if < 0.01: fall back to (j)(3), and let living supply play from the juvenile frame. |
| **O2** | Does the cap locate the tip? | T2: AUROC for cold or withdrawal displays within 6 s of a top-decile act, (o, v₀_j − ρ_eff) vs v₀ alone | **Go** if the gain is ≥ 0.03 and AUROC ≥ 0.65. Otherwise try a learned norm ‖NW‖_* once. If still < 0.03, keep the ball for stability only and drop o from inputs. |
| **O3** | Markedness through her body | T4: ablate m from the gates and keys | Go if T1's gain falls ≥ 30 %. At 10–30 %: keep it and add the envelope residual. At < 10 %: drop m from the keys. |
| **O4** | Does y/Ŵ earn its place? | Backchannel and laugh-onset NLL with and without y on held-out Seamless | Keep if ≥ 0.01 nats per onset. Otherwise delete y and Ŵ (fallback (j)(2)): the design gets simpler, and nothing about choice changes. |
| **O5** | Does wear-out match people? | T7: in Seamless, his-laugh log-likelihood on her repeated material (a repeated key cluster within an interaction), using ν_net vs r as the laugh-hazard input | Keep ν_net if it beats r by ≥ 0.005 nats per act. If r beats ν_net by ≥ 0.005, use r × (1 − e^(−‖ΔW‖/e₀)) (CG1's form) and recheck the rate identity numerically. |
| **O6** | Gross ν vs net ν_net under eviction | Same data: alternated themes (two key clusters interleaved within 30 s) | Keep net unless gross is better by ≥ 0.005 nats per act. |
| **O7** | Is ρ_j identifiable from real days? | Fit ρ_j per pair on interactions 1–5, and predict 𝓛_cons on 6–9 against a population ρ | Go if the per-pair ρ improves 𝓛_cons on 6–9 by ≥ 0.005 nats per act. Otherwise fix ρ_j at the population value plus the shrink factor, and record that trust is not identified from Seamless. |
| **O8** | Are the shrink boxes right? (Panksepp) | T8 in closed loop: teasing-draft selection rate in reunion turns 1–3 vs turns ≥ 10, with ψ̃_b sampled high at separation | Go if turns 1–3 ≤ 0.5 × the later rate. If not, raise the lower box bound κ_b,min from 1 to 2 once. If the rate still exceeds 0.5×, record it as not expressed. Never add a draft rule. |
| **O9** | Principle 6 in closed loop | T3: 30 sessions per amplitude A ∈ {0.5, 1, 2} | **Go** if the sated-phase teasing-draft rate and act rate differ by ≤ 0.02 per turn across A (equivalence test). **No-go:** remove F° from the draft head, keep f(w), and retest. If it still fails, the design does not meet Principle 6 and stops. |
| **O10** | Literal partitions (Ŵ, echoes, needs) | Perturb Ŵ, y and every masked segment by N(0, 10²): compare draft scores, the speak hazard, needs and W. Set ψ = 0 and ‖h‖ ≤ θ_h, and compare all outputs with the need-channel-deleted twin. | **Any** non-zero difference (bitwise) is a bug, fixed before training. No tolerance. |
| **O11** | Echo exclusion from day one | Closed loop with an untrained core and a partner who echoes every laugh and smile within 0.5 s and does nothing else | Bond and stimulation intake must be 0.000 exactly. Any value > 0 is a mask bug. |
| **O12** | The still face (Mesman) | Closed loop: 2 min normal, 2 min still face (present, gaze on her, no answers), 2 min reunion | Go if in the still phase her positive displays fall ≥ 30 % and her gaze aversion rises ≥ 30 % relative to normal, and in reunion her positive displays stay ≥ 10 % below normal (carry-over). Otherwise raise the withheld-answer rate within its box once, then record. |
| **O13** | Rejection sensitivity | Living simulation: one unrepaired cold answer a day at one key for 10 days | Go if the hurt from the 10th ≥ 1.2 × the 1st, and if the same with same-day repair gives ≤ 0.8 × (the [scratch] values are 1.5× and 0.2× under the default settings). Otherwise adjust μ (the anchor) and recheck. |
| **O14** | Laughter as temperament (Wood) | T10: social-relations decomposition over ≥ 40 recorded partners | Go if actor share ≥ 40 % and relationship-plus-error ≤ 45 %. Otherwise raise the actor random-effect prior and retrain the hazard head only. |
| **O15** | The SVD gradient | Gradient-norm and NaN rate at 5 % of S2 | If > 0.1 % of steps: use a smooth surrogate (log-sum-exp of the singular values) in training and the exact projection at inference, and confirm T2 within 0.01 AUROC. |
| **O16** | Sealing | Living simulation: an induced break, then a partner who teases her benignly and never invites her teasing | Go if ρ_j regains ≥ 50 % of its pre-break value within 10 simulated days. Otherwise lower a_ρ's prior pull toward yesterday after breaks, by a fixed general learning bias, and retest. |
| **O17** | M1 | Measure §11.1 with the full stack | Go if p99 ≤ 25 ms per step and ≤ 1 GB. Otherwise halve the width of x. |
| **O18** | Does W^s_j carry anything in Seamless? | Long-horizon arm: W^s_j fitted on interactions 1–5 vs a shuffled pair, consequence NLL on 6–9 | Keep if ≥ 0.01 nats per act. Otherwise keep W^s_j for living only, with `idiom` on, and state that its months-scale claims rest on living alone. |
| **O19** | Juvenile convergence | 60 simulated nights with recorded partners in sequence | Go if ρ_j for the main partner reaches ≥ 3× ρ_min and breaks per hour fall ≥ 50 % by night 30. Otherwise start with `juvenile` off. |

---

## 15. Grafts taken, and why each earns its place

| Graft | From | Why |
|---|---|---|
| Exactly three snippets in time order; the state picks which, not how many | E2 (round-E shared finding) | K9 |
| Liveness with expiry ∝ 1/probe² | E16/D1 | the frame needs contingency evidence |
| Pre-aged starts; scale-corrected slow reads | CE2 | ρ_j, W^s_j and the deficits barely move in 4-minute interactions |
| How an episode ended decides sensitising vs protective long-lived change | CG1's repair of Gn2 | W^s_j's sore spot vs idiom comes out of the nightly fit, not a rule |
| "Stopping asking stops learning" | Gx3 (CG1, CG4) | made a test (O16), answered by matured acts done to her |
| Gn4's slots as a sequential scope for frames | CG4's suggestion | **not taken**: the bank's retrieval already gives a frame a scope by key; a sequential scope would add a second frame object |

---

## 16. How the parts interact, end to end

- **100 ms.** His face and voice pass through her inverse: masked into x, whole into y. Need pulls bend only the heads and the read-time cap.
- **One act.** It is read three ways. The consequence matures or is censored. The write feeds ν_net. The laugh hazard in y reads his phrase end.
- **A minute.** A theme grows and then wears out. Escalation reaches ρ_eff. He answers coldly, h_j rises, ρ_eff drops, and the frame cuts and cascades. Her inhibited bite shrinks her next motor jab. The draft head, which knows the headroom only as a feature, finds a repair-like draft more likely.
- **A conversation.** The stretch that held is stored with its founding words.
- **A night.** ρ_j is refitted by prediction. W^s_j softens keys that ended well and sharpens keys left hurt. The bank merges. The LoRA moves within budget.
- **The next week.** One word from that evening retrieves the frame, ν_net bursts, she laughs before he finishes, and the three snippets let Claude say the rest.
- **Months.** Their jokes go stale where they were overused and stay fresh where they were rare. Insults become idiom and sore spots form, both bounded by ρ^s. The cap has grown where it was safe. His rest and range follow him as he relaxes with her.

---

## Appendix A. Scratch checks (numpy 2.5.3; /tmp/claude-0/…/scratchpad/j1/; outside the repository)

Common settings: consequence dimension 64, keys 128, P₋ onto 8 coordinates, unit keys, nuclear projection by SVD and simplex projection of the singular values, rank ≤ 16.

**stale.py: wear-out and callback.** η = 0.8, λ = 1/120 s⁻¹, v₀ = 0.5, ρ = 0.6, 60 tellings.

| τ (s) | ν first | ν steady | closed form | ratio | Gn5's r at steady state |
|---|---|---|---|---|---|
| 5 | 0.4000 | 0.0202 | 0.0202 | 0.050 | 0.495 |
| 30 | 0.4000 | 0.1048 | 0.1048 | 0.262 | 0.474 |
| 120 | 0.4000 | 0.2729 | 0.2729 | 0.682 | 0.432 |
| 600 | 0.4000 | 0.3978 | 0.3978 | 0.995 | 0.401 |
| 3600 | 0.4000 | 0.4000 | 0.4000 | 1.000 | 0.400 |

Callback by retrieval of a stored frame (stored resolution 0.4998): gap 10 s ν = 0.0401; 120 s 0.3161; 600 s 0.4966; 1,800 s 0.5000.

**shrink.py: exact zero, reunion, too soon.** ρ_j = 0.6, κ_b = 2, κ_h = 3, θ_h = 0.05.
- Factor at satiation: 1.0. Projection at ρ_eff vs ρ_j: bitwise equal (max |diff| = 0.0).
- Reunion (ψ̃_b from 0.6, falling by 0.12 per turn; frame resolution 0.5; a v₀ = 0.5 tease):

| turn | 0 | 1 | 2 | 3 | 4 | 5–7 |
|---|---|---|---|---|---|---|
| ρ_eff | 0.181 | 0.230 | 0.292 | 0.371 | 0.472 | 0.600 |
| lands | 0.319 | 0.270 | 0.208 | 0.129 | 0.028 | 0.000 |

- Too soon (h = 0.5 halving hourly; joke at v₀_j = 0.45):

| hours | 0 | 0.5 | 1 | 2 | 3 | 4 | 6 |
|---|---|---|---|---|---|---|---|
| ρ_eff | 0.156 | 0.241 | 0.329 | 0.479 | 0.578 | 0.600 | 0.600 |
| lands | 0.294 | 0.209 | 0.121 | 0 | 0 | 0 | 0 |

**rhofit.py: capacity by prediction.** Dimensions 16 × 32, P₋ on 4. Truth is a stationary frame W* (projected gradient toward "all benign", 3,000 iterations) inside ρ*; 10 act kinds, v₀ ~ U(0.05, vmax); 200 acts; noise 0.02; 3 seeds. The candidate is the online writer (η = 0.8) from W = 0. Loss is the mean pre-write P₋ error ×10³.
- ρ* = 0.3: argmin 0.6, Occam 0.4 (vmax 1.0 and 0.4 alike).
- ρ* = 0.6: argmin 0.9, Occam 0.7.
- ρ* = 0.9: argmin 1.2, Occam 1.0.
- Loss curves (vmax 1.0), grid 0.1…1.6:
  - ρ* = 0.3: 8.59, 5.77, 3.99, 3.19, 2.91, 2.87, 2.94, 3.05, 3.10, then flat at 3.10;
  - ρ* = 0.9: 47.75 … 5.03 at 1.2, then 5.12.

The fit is monotone in ρ* and offset by +0.3 (the online writer's transient). Identification is steep from below and shallow from above. An earlier version of this check, with a truth generated by the same online writer, timed out and was replaced. Its partial output (ρ* = 0.3 → argmin 0.2, flat 0.1–0.3) used a mismatched truth and is not relied on.

**idiom.py: months.** Nightly anchored ridge (μ = 20), 60-night half-life, ρ^s = 0.4, ρ_eff = 0.6, v₀ = 0.5.
- Running jokes, feed at callback (first / ~day 30 / day 365):
  - 3×/day daily: 0.500 / 0.100 / 0.100;
  - 1×/day: 0.500 / 0.164 / 0.100;
  - weekly: 0.500 / 0.427 / 0.320;
  - monthly: 0.500 / 0.483 / 0.449;
  - 3× weekly: 0.500 / 0.322 / 0.196.
- Ten daily rebuffs with the frame capped at 0.3:
  - unrepaired: 0.200, 0.214, 0.227, 0.240, 0.252, 0.263, 0.273, 0.283, 0.292, 0.301;
  - repaired the same day: 0.200, 0.170, 0.144, 0.122, 0.103, 0.086, 0.072, 0.060, 0.050, 0.041.
- 400 nights of severe rebuffs: v₀_j = 0.900 = v₀ + ρ^s.

**pingpong.py: rate identity and eviction.** Two jokes alternated every 5 s, λ = 1/120, v₀ = 0.5, 400 tellings.
- Per-key bound Σν ≤ L_k + ρ: holds for both keys at ρ = 0.5, 1.0 and 2.0 (e.g. ρ = 0.5: food 27.93, 27.84 vs losses 27.74, 27.52).
- Gross ν at steady state: 0.1385 (ρ = 0.5) vs 0.0390 (ρ = 1.0 and 2.0).
- Net ν_net: 0.0000 (ρ = 0.5) and 0.0390 (ρ = 1.0).
- First telling, net: 0.400.
- Over-cap first telling (v₀ = 0.9, ρ = 0.6, η = 1): ν = 0.600, overflow 0.300.

**lowrank.py: factored write.** 2,000 random writes, decay 0.995, ρ = 0.6.
- Factored rank-17 SVD vs full SVD projection: max |diff| = 1.01·10⁻¹⁵.
- Rank-16 truncation removed a non-zero value in 0 of 2,000 writes.
- Time: 0.206 ms vs 0.841 ms per write (numpy, single thread, generic CPU; not the M1).
