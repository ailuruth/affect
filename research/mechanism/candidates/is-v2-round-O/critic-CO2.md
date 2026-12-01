# Critic CO2, round O: mathematics, ML training, novelty, principles, the M1 budget

Reviewer CO2 designed nothing in this competition and has critiqued no other round. I reviewed all four round-O designs under the sixth decision's REPLACEMENT PROCEDURE: strongest form, objections each with a repair, novelty, then cost as a note. There is no ranking and no averaging. Binding items checked: round O's 00-brief.md and the chain it points to; pre-s7-fixes.md (§7(a) convention, shared answer set); candidates.md shared findings, including round K (hurt sized by depth, not deficit; exact-zero twins that differ in deficit history; need-free efference copy; liveness changed only on evidence of a recording; deficits saturate; exactly three of her own snippets from the first call, no strangers' pool) and round M; Principles 2 and 6.

**Scratch checks** are my own numpy scripts in /tmp/claude-0/co2/ (o1.py, o2.py, o3.py, o4.py, o4b.py), marked **[CO2 ran]**. They test the mathematics on toy settings and say nothing about people. I wrote this file before opening critic-CO1.md. The closing section was added afterwards.

---

## Cross-cutting findings (more than one design)

**X1. Her realised acts recorded as carried state: the own-display rule is applied unevenly.** All four designs admit "what the world did with her realised acts" as a path from the need to carried state. They differ on what counts as world:
- O1 puts the transcript (her need-chosen draft) and the timing of her speech into W, so the brain SSM, the word hands, the molds' attached utterances and Γ_j/G_j all read need-shaped acts of hers.
- O2 writes her side of the accounts, depth M_j and the event store's realised values from her realised (tilted) output.
- O3 and O4 keep the efference copy need-free but read the transcript the same way.

Round N binds "own displays fed back as input must be need-free". A chosen draft and a tilted gift are her own displays. With the world-cut form, O1's twin test passes whatever is labelled W, so it cannot see this path. [CO2 ran, o1.py (c)] In a toy brain that reads the realised transcript, a need that tilts the choice before satiation still changes 86 of 2,000 post-satiation outputs against a never-needy twin that gets the same partner stream.

*Repair, one of two, and the choice is an operator question:*
- (a) carried state reads her **base** choice (the draft log p_self alone would pick; O2 already computes it) and her base timing. Only his reactions, which are genuinely the world's, carry the need.
- (b) declare her realised words and gifts "acts in the world, remembered as acts". Then state the test that separates this path from a leak: the twin test is run with his stream replayed and her realised transcript **not** replayed.

**Operator question:** "may what she did because she was needy be remembered as what she did?"

**X2. Strangers' words.** O3 (§6.2: "empty slots are filled from a fixed pool of Seamless transcript spans") and O4 (§6.2: the 64-span pool, permanent in the store, sent as "earlier conversation overheard") break the binding item: exactly three of her own snippets from the first call, no strangers' pool. O4's pool competes for her whole life, which is CN2's worst case for its parent N1. O1 and O2 pass.

*Repair:* M1's rule as in O1 §8.3 and O2 §9.3: her own molds or lived moments, then clauses of the current transcript. Before the first clause exists, O2's "no words yet" or O1's empty marker, which needs approval. Not FATAL: snippet filling is peripheral to every core.

**X3. Liveness revised without recording evidence.**
- O3 §4.1 closes the latch after any absence over 1 h. It reopens only when his innovations covary with her jitter (LLR > log 20).
- O4 §3.6 inherits N1's b0 as the run setting: live_j = 1 only if he produced an act or answer within 60 s, and "a still face (live = 0)".

Both make a still or quiet partner not live, which round K forbids. O3's latch is the sharper failure: a calm partner who sits with her after a trip and does not react to her jitter never opens it, so engaged presence (which is meant to count at s_ans = 0) feeds nothing.

*Repair:* run the "known partner live until a recording test fails" setting (N1's b2), with an absorbing pass and an expiring prior, the CN2 repair for N2. Handle the still face through the contact statistic, not liveness.

**X4. Answers leak in through the attentive or engaged channel at s_ans = 0.**
- O1's w^att (§5.3) has no (1 − s_ans)ε^ans subtraction.
- O3's e^eng "counts at any s_ans".
- His gaze or orienting that turns to her because she bid is an identified answer under the shared answer set, yet it counts fully at s_ans = 0.

O2 (c^unbid + s_ans c^ans) and O4 (u_unbid + s_ans u_ans plus a contact minimum) apply the convention to every channel.

*Repair:* subtract the jitter-attributed answer part from the attentive and engaged channels too, then re-run the s_ans = 0 satiation checks (O1 G9, O3 G6) on the corrected intake.

---

## O1. The Grasping Body, deeper (parent M3)

### Strongest form

A body that computes by contact, now with **friction**. Inputs are obstacles. A few pull-only cables reach, and mixing is by contact load: exactly zero for an untouched token. O1 adds an ℓ₁ hold term, which gives an exact stick region. That yields:
- **holding**: a configuration kept bitwise against changing drive (C4, C5);
- **order dependence** (C8);
- **slip and release**, decided by a load threshold, not a timer.

From one counterfactual solve per break event, it also gives an exact 2 × 2 **attribution of who began and who ended each shared moment**. That is a classical dyadic measure (Stern, Beebe, Tronick) appearing as an output of a contact problem. Every need effect is memoryless: carried state follows Ψ(𝒮, W, ξ), and the need acts only in an overlay along the gradient of its own predicted reduction. If it works, a shared smile is a stuck contact, "he stopped laughing first" is an attributed slip, and the guard is need-free world evidence. No other design has the timing of a moment's end as an exact event.

### Objections, each with a repair

**O1-1. At s_ans = 0 the bond overlay has no seeking direction; for 0 < s_ans ≤ 1 its strength hardly depends on s_ans.** Serious, ML/principles.
- The bond gradient is ĝ_b = ∇_sΔ̂_b/(‖∇_sΔ̂_b‖ + ε).
- Her command changes predicted intake only through his answers. In w^aff that is the term (1 − (1 − s_ans))·∂Φq^H/∂s = s_ans·∂Φq^H/∂s.
- The attentive term enters through the indicator 1[answer due and absent], whose derivative is zero almost everywhere.
- So ∇Δ̂_b = s_ans·v. [CO2 ran, o1.py (a), ‖v‖ ≈ 0.15, ε = 10⁻³] ‖ĝ‖ = 0 / 0.13 / 0.60 / 0.94 / 0.99 at s_ans = 0 / 0.001 / 0.01 / 0.1 / 1.

The normalisation turns s_ans into an on/off gate at 0, which is CN2's round-N finding again. A needy her at s_ans = 0 makes no bond-driven reach at all. Under the convention, s_ans should change the speed of satiation, not whether she seeks.

*Repair:*
- Drop the normalisation and cap the step instead: s^out = Π(s^nf + η[D]₊ clip(∇Δ̂, g_max)).
- Seek along the gradient of **counted** intake plus the contact term, the latter computed with a smoothed due-gate (a sigmoid over the answer window) so that it has a gradient.
- Then seeking scales continuously with s_ans, and at s_ans = 0 it comes from contact alone.
- G9 adds a seeking-rate check at s_ans ∈ {0, 0.5, 1}.

**O1-2. The attentive receptor counts answers at s_ans = 0.** See X4. Repair there. The [ran] claim that she is "satiable at s_ans = 0 with attentive presence 0.1" stands only for presence that answers nothing.

**O1-3. Realised words and speech timing reach carried state; the world-cut test is blind to it.** See X1. The world-cut form is a good harness, but it certifies only the label on W.

*Repair:*
- the brain and word hands read the **need-free** draft choice (score with nf quantities) and the nf onset hazard as efference;
- the transcript enters only as his side plus her base clause;
- or choose X1 (b) and run the twin test without replaying her realised transcript.

**O1-4. Guard evidence from need-free bids she never displayed.** Moderate.
- G_j is written when her **nf** pose is a bid that is due, and he refuses or does not answer.
- When the rest overlay slackens her out-reach (she is tired), the displayed bid is smaller or absent, he does not answer, and G_j still grows.
- Tiredness thus writes guardedness through the mismatch between the nf bid and the displayed act. It passes the bitwise test, but it is wrong evidence.

*Repair:* write G only when the displayed act matches the nf act within tolerance. Reading the out act would be a one-bit leak, so instead use her rendered face as perceived by the shared reader, recorded as a world observation. Or gate G on ticks where no overlay was active. That gate is a one-bit read of [D]₊ > 0, so state it as an admitted coarse path and include it in G8.

**O1-5. Still face: the bound holds; prefer the stated continuous gate.** With the continuous gate, D_{t+1} = max(D_t + hλ − hρF_t, 0), capped at D_max. That map is nondecreasing in D_t and nonincreasing in F_t, and F is monotone in intake for h(γa/F_max + 1/τ) < 1. So a still face can only raise D and never raise relief. [CO2 ran, o1.py (b)] Over 40 random paired worlds, max(D_without − D_with) = 0 with both gates. My toy did not reproduce the λh chatter, which needs D to land exactly on 0. *Repair:* none needed beyond making the continuous gate the only form.

**O1-6. What trains η_i?** §9.4 says "need gains train only on frames with some D^eff > 0", but no loss is named. Principle 6 forbids intake-based losses, and Seamless has no observed deficits. *Repair:* box η_i as temperament and say so, or fit them by likelihood of acts on stream-derived deficits (time since the pair last met; O4's R16). Name the loss either way.

**O1-7. The needy-tick cost is under-specified.** ĝ_b needs an implicit backward through a 5-s (50-tick) roll-forward of the reading copy under contact and stick/slip changes. "2 hand-equivalents × 5 steps" counts 5 steps, not 50. *Repair:* roll forward at 2 Hz (10 steps) or at 0.5-s macro-steps. G7's fallback (ĝ_b at 2 Hz) should be the default.

Nothing is FATAL. The core (contact equilibrium with friction, need-free carried state) survives every repair.

### Novelty

Friction with an exact stick region inside a learned attention-like layer is new here. It is borrowed from rigid-body contact (Stewart–Trinkle and Anitescu–Potra cones) and from explicit-MPC critical regions. Applying it to attention is new, and attribution by counterfactual solves is new at the level of the operation. Useful on its own: an exactly sparse, order-dependent, hysteretic mixer with a budget. G1's sparsemax arm is the right test of whether "geometric" adds anything over "sparse".

### Cost note

Training $140–460 with the fused kernel, and the kernel decides it. Inference: 48 hand solves per tick at 0.1–0.6 MFLOP plus mold tests and the brain, about 50–100 MFLOP per tick. With a native batched Woodbury kernel, 4–9 ms is plausible. In numpy the designer measured about 10 ms. Add the roll-forward (O1-7): about +5–15 ms on needy ticks unless rolled at 2 Hz. Within the M1 budget either way.

### Against the parent

**Beats M3.** It answers all eight of CM2's M3 objections: memoryless hurt, need-free guard, removal of the innate routes, a real twin test with a positive control, the contact rule on containment, switches restored, no pool. It adds a genuinely deeper core (friction, attribution). What is left open is X1 and O1-1.

---

## O2. The Mirror Account, deeper (parent M4)

### Strongest form

Every act between them is valued by one body, hers:
- its value is how it would land in her receiving body (the mirror on her known controls, at his reliability matched at gift size);
- its weight is how freely and how much for the other it was chosen, read in the giver's seat with a shadow lane.

Imbalances become reflex inputs to two body variables, arousal and strain. Those, not the accounts, are regulated, which repairs Principle 2. The accounts have structure no other design has: a whole-relationship scalar and topic accounts on a presence clock, fast and slow wrong stores (grudges that outlast weeks unless something happens), restitution at the key of the wrong, and a depth law that earns the communal horizon by being fair first. If it works, gratitude and indebtedness dissociate by depth, from one gift.

### Checks of the stated numbers [CO2 ran, o2.py]

- Efficiency form, with x = k_Bτ_Bc = 4.557 (the value the stated numbers imply): relieving intake x/(1 + h + x) = 0.820 / 0.695 / 0.533 at h = 0 / 1 / 3, against the parent's (1 + h)x/(1 + h + x) = 0.820 / 1.390 / 2.130. Satiable while h < x(1 − θ)/θ − 1 = 2.04 at θ_b = 0.6. **Reproduced exactly.** A still face now lowers relief, so the round-H/M binding holds.
- Balance reduction (Δ + Bδ)/(1 + B) = 0.300 / 0.175 / 0.100. **Reproduced.**
- Slow wrong store: the table's numbers imply a slow-store rate of about 0.012 per day together, a half-life of **about 58 days**, not "about 3 months". The numbers stand; the prose is off by a third.

### Objections, each with a repair

**O2-1. Exact zero is shown only right after closure. Sub-dead-zone accounts carry need history and diverge later.** Serious, principles.
- Test C checks bitwise identity "after closure plus one VAP context window".
- But G, S and W, the depth M_j and ω_j are written from **realised** flows (§4.4). A bond deficit that tilts her toward addressing and bidding writes attention and answer goods into G.
- After both twins are inside every dead zone, their G differ by a sub-threshold amount. A later identical gift pushes one twin across δ_G and not the other.
- [CO2 ran, o2.py (d), τ_G = 600 ticks, δ = 0.05] A twin carrying 0.03 of bond-era giving, then hit by the same 0.06 gift 1,200 ticks after closure, has its owe drive open for 149 ticks against 110. Difference at the event: 0.004.

The same holds for ω_j through τ_G, the dead zones and B̃ mixing.

*Repair:*
- (i) Write her side of the accounts and depth from her **base** acts plus his realised answers. The account then records what she would have given, which loses "she gave more because she missed him", and O2 must say so.
- (ii) Or adopt X1 (b) and extend Test C with a **probe phase**: after closure, inject a fixed stimulus that drives each account and depth near its edge, and require identity. Under (b) the probe will fail by design, and the file must say that "exact zero" means "zero until the next above-threshold event".

This is an operator question (X1), not FATAL.

**O2-2. The account tilts are steps at the body's dead zone.**
- log λ_u includes β_i 𝟙[d^y_i > 0](−Σ R Δû). This is a Boolean times an amount that does not vanish at the edge.
- [CO2 ran, o2.py (c)] At y = δ_y + 10⁻⁶ the tilt jumps from 0 to β·R·|Δû| = 0.40 nats.
- Behaviourally it chatters as y crosses the edge with noise. In training, the dead zones (stage 4 lists the δ's) get zero gradient almost everywhere.
- The bond term β_b 𝟙[d^b > 0] d^b ε̃ is continuous; the account terms are not.

*Repair:* multiply by the drive, β_i d^y_i (or a softplus ramp in training and the hard ramp at inference). Exact zero inside the dead zone is kept, and the step and the dead gradient go away.

**O2-3. The pull gift-masks the bond, but the drafts' Δû use the mirror on predicted controls of a Claude draft.** A draft's controls are predicted, so the mirror's value for words is a learned words → receiver map (stage 3). That is fine, but it is the one place where "her body values her act" depends on a predictor of Claude text. *Repair:* report G-words separately and drop words from the currencies if the map's held-out error exceeds its gift size (state the rule).

**O2-4. The base VAP pass is conditional on gates.** §11 runs the base VAP only "while any gate is open or within one VAP window after closure". Whether it runs is then a 1-bit function of the need, which only affects compute. But the switch-over must be bitwise: realised = base exactly once no tilt has acted for a whole window. That holds if the reflex display and the tilts are exactly zero, which they are. *Repair:* none; add it to Test C.

**O2-5. Hurt is depth-sized and stored, which is legal, but it lowers bond efficiency for hours after a still face, including after the deficit closes.** h_j does not act on outputs at satiation, because it enters only B's kinetics, so exact zero holds. Good. *Note:* if h > 2.04, she cannot satiate however warm he is. State this as the design's form of "inconsolable", and bound h_j by a box so it cannot happen with a single still face.

Nothing is FATAL.

### Novelty

The lens (reciprocity weighed by one body) was M4's. O2's new parts are:
- the two-level and two-timescale account structure;
- the developmental clock on dead zones;
- matching evidence at gift size (a real fix to an asymmetric bias);
- the account-to-body reflex.

At the level of the operation, it is linear account memory plus gated valuation. It is less new as computation than as a structure of what is carried.

### Cost note

$150–350 per run, programme $1.2–2.4k. On the M1, 10–16 ms per 66.7-ms frame, or 19–25 ms with a gate open. That is fine; the 15-Hz frame has room. Nightly reattribution takes 15–25 min.

### Against the parent

**Beats M4.** Both of CM2's binding failures are repaired, and I reproduced them: still-face intake, and exact zero through the read-back. Principle 2 is repaired, and the strangers' pool is gone. O2-1 is the residue of the read-back fix: the read-back was removed from z but kept in the accounts.

---

## O3. Expected Return (cross: N3 × L6)

### Strongest form

"He usually comes at six", "he is late", "he is away for two weeks" and loss are one carried object: his clocks. Each clock carries an expectation e_m that sets its own self-sustain through μ_m = μ̄(e_m − e_H):
- a clock that still expects keeps its rhythm through weeks of absence;
- **mourning** lowers e only in the clock's own due window, and only once a **return band** says he is overdue. The return band is an online mixture of log-spaced clocks, type-0 reset at his departure and frozen until he returns;
- this moves the clock across its **Hopf point**: mourned rhythms stop sustaining themselves.

What she knows of him (periods, phases, keys, locks) survives; what is mourned is how much those clocks still expect. Searching is driven by being overdue, not by the deficit, so the carried mourning state is need-free. If it works:
- an announced trip releases nothing while longing is full;
- weekly rhythms are mourned more slowly than daily ones, because they have fewer due windows;
- mourned clocks re-entrain faster at reunion, because they are type-0.

It is the only design in which expectation, lateness and grief are one quantity read at different times.

### Checks of the stated numbers [CO2 ran, o3.py]

- **Closed-form reunion.** c(t) = c∞ + (c₀ − c∞)e^{−kt}, with k = 1/τ_c + κχ/c_max and c∞ = κχ/k. Minutes to D = 0: 72.0 / 120.0 / 25.7 / 42.3 / 5.3 / 8.7, against the stated 72 / 120 / 26 / 42 / 5.5 / 8.8. **Reproduced** (the mourned row is 3–4 % off, rounding).
- **Both settings of §7(a) with the partner held fixed.** The table's two columns change the partner and s_ans together (warm at 0.5 against calm at 0). Holding a warm partner fixed (ρ_e = 0.5, w_own 0.28, w_ans 0.72, which reproduces χ = 0.82 at s_ans = 0.5), the minutes are **92.9 at s_ans = 0, 72.0 at 0.5 and 58.8 at 1**. An answers-only partner gets 120 at s_ans = 0 and 65 at 1. So s_ans changes speed, as the convention requires.
- One small breach: the contact equilibrium c∞ = 1.1755 / 1.1808 / 1.1842 depends on χ, so the **surplus ceiling** moves by 0.7 % with s_ans. Relieving intake is still bounded by (X − δ)/τ_c, so the binding item holds. *Repair (cosmetic):* state that s_ans shifts the surplus equilibrium slightly, or define surplus against c_max.
- **Hopf map.** r* = √((e − e_H)/(1 − e_H)) gives 0.471 and 0.149 at e = 0.3 and 0.12. **Reproduced.** The stated fade (0.30 → 0.11 in 21 days at e = 0.08) implies μ̄ ≈ 2.4 per day at e_H = 0.1. That **answers CN2's N3-O1** ("an expectation never extinguishes"), and with the same repair CN2 proposed, although O3 says no critique existed.
- **Release tail.** e(t) = δ/(1 − A e^{−kδt}): 0.467 / 0.264 / 0.192 / 0.1587 at 30 / 90 / 180 / 365 days. **Reproduced.** But the time to e = 0.5 is **25.9 days**, not "about 1/(k e₀) = 20". Prose only.

### Objections, each with a repair

**O3-1. Strangers' pool** (X2). §6.2. *Repair:* M1's rule.

**O3-2. The liveness latch closes on absence** (X3). This is the most serious objection to O3, because reunion is O3's central scene. A quiet partner just back from a trip never opens the latch, so engaged presence feeds nothing, and G6 "calm, engaged, s_ans = 0: D = 0 within 150 min" would fail for a still-ish listener. *Repair:* a known partner (identity above threshold) is live on return. The latch closes only on positive recording evidence (time-shift or replay match), with an absorbing pass.

**O3-3. The need-tilted memory query is not in the twin test.**
- Ω includes Δq_mem, and the snippet key includes it.
- The twin toy (twin.py) has five carried variables and no memory path.
- If recalled spans act as cue tokens anywhere (cue amplification κ_cue in the rivalry, pain of reminders, J^ro re-opening), the deficit writes R, I and the rivalry through recall.

*Repair:* state that recalled spans are never cue tokens for the rivalry, J^ro or clock kicks, or remove Δq_mem from carried paths' inputs. Add the snippet path to G5's harness.

**O3-4. Engaged presence counts answers at s_ans = 0** (X4).

**O3-5. The return band's evidence is thin, and G2's fallback answers the round's question "no".** With three trips, the "two weeks" case becomes overdue around day 21, which is honest. But the band is trained on Seamless gaps that are minutes long, and "time-scale symmetry" carries it to days. That is an assumption, not a check. *Repair:* keep G2. Add a synthetic-days check (simulated departure histories at day scale against the frozen-at-end mixture) so that the symmetry claim is tested before living, and give the innate base mixture a stated prior.

**O3-6. The re-entrainment result is noisy.** The table (7/13/12, 6/12/13, 8/9/9, 5/6/7 days) comes from one cue sequence and is non-monotone at 3 h and at e = 0.6. *Repair:* report a median over ≥ 20 seeds of cue jitter, and pair it with CN2's note that re-entrainment depends on μ̄. O3 now fixes μ̄ through e_H and the fade rate, so that can be done.

**O3-7. Deficit no longer deepens search.** This is a stated cost (a lonelier twin mourns at the same rate). It is the right price for exact zero, but it removes L6's most human signature. *Repair, if wanted:* let the deficit shape only the memoryless overlay's orienting (it already does), and expose `search.drive` as an operator question rather than an ablation, because the two settings differ in what longing does.

Nothing is FATAL.

### Novelty

Mourning as a **bifurcation**: expectation is the bifurcation parameter of the clock that holds it. Its release is gated by a learned return-time mixture and applied only at each clock's own due phase. I have not seen this in the affective-computing or chronobiology-applied literature I know. The return band (a mixture of log-spaced type-0-reset oscillators as a survival model) is a neat reuse of N3's machinery. Useful on its own: a timing memory that distinguishes "absent as expected" from "overdue" without a hazard table.

### Cost note

$105–235 per run, programme $700–1,500. On the M1, 7–16 ms per 40-ms frame; the clocks cost almost nothing. Fine.

### Against the parents

**Beats N3** on extinction (CN2's O1 answered with the Hopf repair) and on lateness during announced absence. **Beats L6** on exact zero of the mourning state: twin carried state is bitwise equal, against 0.013 / 0.89 divergence for L6's form, which I accept as a toy of the wiring. But it inherits the pool from N3 and makes liveness worse than L6's (X3).

---

## O4. Wondering Play (cross: N1 × J1)

### Strongest form

One operation, N1's **Certified Gap Read**, over two kinds of evidence:
- what comes next (wondering);
- what acts mean (play). Its key is an act read through her body, and its value is what the act did to her, as a violation residual against the serious reading.

The play frame is J1's capped read copy, now under the certificate. It decays in minutes, is held in a trust ball ρ_j, and is read at a radius shrunk by every need. In this reading:
- **humour** is a certified gap in meaning that the frame closes safely;
- **"too far"** is a gap larger than the cap;
- **"it wasn't a joke"** is an escrow retraction.

Both appetites satiate and obey one telescoping identity. In 𝓜 the build includes the frame's own forgetting, so a joke is funny again only as far as it has been forgotten. If it works, wondering and play share an event class: a joke that teaches is a kept escrow in both families. His laughter can only lower her play intake, so nothing she does is for his laugh.

### Checks [CO2 ran, o4.py, o4b.py]

- **The cap's gradient.** For a rank-4 64 × 128 frame with one singular value kept, the projection is ρ u₁v₁ᵀ. Its derivative involves only the denominators s₁² − s_j² (minimum 858 here), never zero-against-zero pairs. My analytic JVP matches central differences at a relative error of **7.7 × 10⁻⁸**, and ‖JVP‖ = 0.057 ≤ 1 (a projection onto a convex set is nonexpansive). **Reproduces C4's claim.** The map is non-smooth where a singular value enters or leaves the kept set; training's softplus handles that.
- **Cost arithmetic.** With the designer's inputs, the 𝓜 path is 2.9 × 10⁸ × 0.3 × 8 × 0.9 MFLOP / 5 ≈ **1.3 × 10¹⁴** FLOP per epoch, not 1.3 × 10¹⁶. Three Choleskys at d = 128 are about 2.1 MFLOP, not 0.9. Correcting both and counting both folds gives about 6 × 10¹⁴. Either way the 𝓜 path is under 1 % of the backbone's 1.1 × 10¹⁷, so the stated cost is conservative. Live: about 34 MFLOP of fp64 Choleskys per 5-Hz tick (8 banks × partner and world × 3), so 3–7 ms on one core. Fits.

### Objections, each with a repair

**O4-1. Strangers' pool for life** (X2). This is the worst instance in the round. *Repair:* remove the pool; use M1's rule.

**O4-2. The run liveness b0 makes a still partner not live** (X3). *Repair:* run b2. The still face is then handled by the contact minimum a̲_j, which already falls to 0 for a still face.

**O4-3. Î_bond values predicted answer warmth, which is an amount of his reaction.** Principle 6.
- §6.3 sets Î_bond to "need-free predicted contact and answer warmth at s_ans", while §3.8 says "no term in … any predicted reaction amount".
- Under a bond deficit and s_ans > 0, drafts are then chosen for how warmly he is predicted to answer. That is the round-K finding "answers gate, not amount".

*Repair:* Î_bond = predicted contact plus the predicted **probability** of an identified answer (a gate), with the warmth amount masked, as in O2's gift-masked ε̃_b.

**O4-4. The play hazard's attention acts are valued by the forgotten frame, which rewards waiting.** Î_play for attention acts is the certified gap her frame holds at a theme key. It grows as the frame decays, and that growth is bounded by λ_Wρ_j. A needy her therefore prefers themes she has partly forgotten. That is fine and is the design. But if ρ_eff is shrunk by need, then needy reads land less and the gap is closed less, so the same theme stays "valuable" longer. Under play deficit she could circle a theme without closing it.

*Repair:* add to T3 a check that the play-deficit hazard does not raise the revisit rate of an unclosed key above the sated rate by more than the leak can explain. Alternatively, compute Î_play at ρ_j, not ρ_eff, which also matches the write rule.

**O4-5. The "net of overflow" term needs a definition the gradient can see.** Overflow o^c is what the ball pushed out. In training through the softened [·]₊, o^c is differentiable only away from active-set changes. *Repair:* define o^c as ‖W* − Π(W*)‖_* at the write and include it in the D-K backward (the same divided differences).

**O4-6. 𝓜 identification on Seamless.** G-P1's difference in differences against a generic TTT consequence learner is the right control. The ≥ 500 tip positives may not exist. The design says that ρ then stays in its box. Accepted as stated.

Nothing is FATAL.

### Novelty

The certified version of play is new. J1's appetite was fed by noise and randomness (C1: random partner 4.18 against certified 0.33), and the certificate removes that. "Humour and insight as one event class" is a strong, testable hypothesis that neither parent had. The operation itself is N1's. The novelty is the family 𝓜 and the decaying, capped read copy under a certificate.

### Cost note

The stated $290–360 per run ($860–1,080 with contingency) and $3.7–5.1k programme are conservative (see the arithmetic above). On the M1, 8–16 ms per frame plus 3–12 ms of CPU-side certified reads per 5-Hz tick on two cores. It fits, with the fp64 threads beside STT and TTS still to be measured.

### Against the parents

**Beats J1** clearly: certified appetite, exact zero through the stored frame (C6), an exact cap gradient, and two stores for sore spots and repair. Against **N1** it adds the meaning family without weakening N1's guarantees, and adopts the block folds that answer CN2's false-certification finding. It inherits N1's pool (CN2 X1) and b0 liveness unrepaired.

---

## Most original

**O3, Expected Return.** Expectation as the bifurcation parameter of the clock that carries it, released only at the clock's own due phase and only once a learned return band says he is overdue, is a new mechanism for letting go. It is mathematically crisp: I reproduced its closed forms. It makes predictions no other candidate makes: weekly rhythms are mourned more slowly than daily ones; mourned rhythms re-entrain faster; an announced absence releases nothing. Close second: O1 (friction holds and counterfactual attribution of who ended a shared moment).

## Fatal objections

None. Every objection has a repair that keeps its design's core.

## Stated results that failed or changed under my checks

1. **O1:** the normalised bond gradient is 0 at s_ans = 0 and about 1 for any s_ans ≥ 0.1 (an on/off gate). The [ran] satiation at s_ans = 0 counts attentive answers (X4).
2. **O2:** Test C's "bitwise after closure" does not cover later above-threshold events. Sub-dead-zone accounts written from realised acts diverge (149 against 110 open ticks in my toy). The slow-store half-life is about 58 days, not about 3 months.
3. **O3:** the reunion table mixes partner and s_ans. With the partner fixed: 93 / 72 / 59 min at s_ans 0 / 0.5 / 1. The release half-life is 26 days, not about 20.
4. **O4:** the 𝓜-path FLOP count is about 100× too high (conservative). Î_bond contradicts §3.8.
5. **O1, O3, O4:** the toy twin tests do not include the transcript path (O1) or the memory query (O3); O4's history arm C6 does not include draft choice.

## Operator questions

- May what she did because she was needy be remembered as what she did (X1: O1 transcript and molds, O2 accounts and depth)?
- `search.drive` in O3: may longing deepen searching at the cost of exact zero?
- O1's empty snippet marker `(—)` or `snip.start = wait`.
- `letgo.operator` (O1).
- `G.reference`, `protest.valued`, `avoid` and `G.clock` (O2).
- `words.duration` and δ_j against e_H, that is, whether a lost person's clocks ever stop sustaining themselves (O3).
- `play.bond` and `residue.recall` (O4).

---

## After reading critic-CO1.md: agreement and disagreement

I opened critic-CO1.md only after everything above was written.

**Agreement.**
- **No design has a fatal objection.**
- **Most original: O3** for both of us, for the same reason (letting go as a Hopf bifurcation, gated by overdue silence at the clock's own due phase). **Close second: O1's friction hold** for both of us.
- **Strangers' pool** in O3 and O4: CO1's Z1 is my X2, with the same repair (M1's rule).
- **Release half-life in O3** is about 26 days, not "about 20". CO1 reproduced the same tail (0.467 / 0.264 / 0.192 / 0.159).
- **Beating parents.** O1 beats M3, O2 beats M4, O3 beats L6 and N3, and O4 beats J1 and adds to N1. Both of us note the inherited pool, and that N1's open objections pass into O4.

**What CO1 found that I missed, and accept.**
- **O1's hurt is sized by the deficit** (CO1 O1-1 and Z2). hurt = [D^eff]₊ · u · (1 + βG) is memoryless, so it meets the round-N wording. But it breaks the round-K binding finding, "hurt sized by relationship depth, never the current deficit". I should have caught it under principles. CO1's repair, a need-free depth term ϑ̄_j plus the memoryless deficit term, keeps the twin test and is the right one. It also interacts with my O1-4: the depth term must be built from need-free mold strength or attribution volume, not from G_j's mismatched bids.
- **O3: own-time placement sets mourning speed by orders of magnitude** (CO1 O3-2: 26 wall days running all day, about 171 at his hour, about 621 at a random hour, never opposite his hour). This follows from g_m and is a real operator question that O3 leaves implicit.
- **O4: deficits are unbounded**, so hazard multipliers grow without bound (CO1 O4-4). The round-K binding says deficits saturate. I missed this binding check. CO1's tanh(d/D) repair is right, and the same check should be applied to O2's arousal and strain and to O1's D_max. O1 clips D at D_max, so it passes. O2's y is a leaky integrator, bounded only if R u is bounded; R u is bounded because u is a clipped read of bounded accounts, so it passes.

**Partial disagreement.**
- **O1-2 (CO1), learning guardedness from needy bids.** CO1's partial repair (the guard reads the refusal of the need-free component of every needy bid) is close to the mismatch I raise in my O1-4, from the other direction. Taken together: the need-free component of a bid she displayed is legitimate evidence only if the displayed act contained it. So the guard should read his refusal of her **displayed** act, perceived as a world observation, scaled to its need-free part. Otherwise tiredness writes guardedness (my O1-4) and need hides refusals (CO1's O1-2).
- **Neither of us has the other's main mathematical finding.** CO1 does not raise X1 (realised acts recorded as carried state: O1's transcript and molds, O2's accounts and depth), X3 (liveness latch and b0) or X4 (answers counted through attention at s_ans = 0). I do not raise CO1's affective gaps: anniversaries (O3-4), protest at reunion (O3-5), role reversal in play (O4-2), and affiliative humour (O4-5). They do not conflict. O3-5, writing a wrong at reunion into an O2-like account, would itself have to pass X1, because the wrong is built from o, e and the return band. Those are need-free, so it does.
- **O2.** CO1 finds that exact zero "holds literally, with a real Test C". I disagree on scope: it holds only until the next above-threshold event, because her side of the accounts and her depth are written from her realised, need-tilted acts (my O2-1, toy: 149 against 110 open ticks). This is the most consequential difference between our reviews. Under X1 it goes to the operator as one question.
