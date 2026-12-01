# Gx1: Braided Openness. Closeness earned from the order of who moved whom (IS-v2 round G cross-breed; core E5 × donor E1)

Cross-breed designer Gx1, written 2026-12-01.
- **Core parent:** E5, the joint dyad (candidates/is-v2-round-E/E5-joint-dyad.md): openness spent by reading, closeness written by shared movement, a classical ledger with a non-classical surplus, a three-arm rung rule.
- **Donor parent:** E1, the braided dyad (candidates/is-v2-round-E/E1-braid-dyad.md): a pure-braid signature with an exactly commuting synchrony channel; a who-led record from mirror heads and a signed-area (Lévy) ledger.
- **Critiques read:** no round-E critique (critic-CE*.md) existed when this was written. Read for the parents' lines: critic-CC3.md and critic-CC4.md (C3 sections), critic-CD1.md (shared findings X1–X6, D2 section), critic-CD3.md (check table, X1–X4, D2 section, failed results), critic-CD2.md (shared findings X1–X4).
- **Binding:** round-G/00-brief.md; round-F/00-brief.md "Binding"; round-E/00-brief.md items 2–3 and pre-s7-fixes.md; problem-internal-state-v2.md (all decisions); problem-internal-state.md; brief.md Principles; constraints.md as annotated; round-A/00-designer-brief.md (ten items, Addendum 2); round-B/00-brief.md §3 item 3; report.md report 24 §7.

I opened no other round-G design file. Following Addendum 2 I make no novelty claims; item 10 (§14) lists what is open, each part with a go/no-go check and a decision rule written now. **[mem]** marks a citation from memory with no repository note behind it. **[scratch]** marks a numerical check I ran with numpy 2.5.3 / scipy 1.18.1 in /tmp/claude-0/-home-user-affect/66fc132b-d639-5649-8220-f16715d5f728/scratchpad/gx1/ (outside the repository). Appendix A gives the scripts and outputs.

**Scope.** E5 is the whole machine here. Every part of E5 not named as changed in §1.3 stays exactly as E5 states it, with E5's numbered responses E1–E24, its proofs and its checks. This file states the change and what follows from it, and does not repeat E5.

---

## 0. Summary

### 0.1 In plain words

E5's agent holds one object, "us": a joint state of the pair. **Openness** is how far he can still move her (the mutual information of that state). Reading him spends it. Moving together, and the remembered relationship while he is there, re-open it. **Closeness** is slow and per person: the mutual information of the remembered relationship. E5 writes that memory more strongly at moments of "shared movement", defined as the part of being moved by him that production paid back in the same 2 s.

That definition does not ask who moved whom. In E5 these three kinds of movement count the same: he leads and she only follows (contagion); she leads and he only follows (being mirrored); and both drift in step with nobody leading. My check (§A.2) shows E5's shared movement crediting each of them as fully as a real exchange.

**Gx1 makes closeness an exchange.** E1 donates a record of who moved whom. It is the signed area between her motion and his on each channel, computed in her own body's coordinates, unchanged by any re-timing of the same exchange, and blind to exact copying. With that record, E5's ledger is split by direction:
- **he moved her**: the openness she spent being moved by his lead;
- **she moved him**: the openness her own lead created when he followed.

An **exchange ledger** pairs the two within a horizon of about 20 s. Closeness is written at the moments when **each moved the other**: he moved her and she moved him back, or the reverse. These earn no closeness:
- being in step (it re-opens openness, which is felt now, but writes little that lasts);
- being followed without being moved (a partner who mirrors her cannot make himself close);
- being moved without moving him (repeated, this is compassion fatigue);
- jitter near a tie, echoes, a recording that cannot follow her, and answers that come too late.

The record also sets the **direction of coupling**. E5's lead/follow coordinate η_j was the output of a learned head. Here it is measured from the record, so the joint state is coupled in the direction they actually moved.

**What the donor could and could not carry.** My checks found that E1's mirror heads do not carry who led once excursions vary in shape and direction. Which head winds depends on the excursion's orientation and on its angle to the rest offset. Over uniformly rotated excursions the mirror readout is right 34 % of the time, which is chance (§A.1). **The signed-area ledger carries it**: 94–100 % correct, and unchanged under re-timing. So the record that closeness is earned from is the **abelian, level-2 part of E1's signature**: the very terms the braid quotient kills and E1 re-added. E1's crossings serve as a structure test, and its non-abelian holonomy is a gated arm that is off by default.

**The answer to the round's question:** yes, in that form. The order of who moved whom can be the record closeness is earned from if the record is the signed area of lead and lag. The braid's topology does not hold that record by itself. Whether real dyads earn closeness this way is decided by a written test (§12, G-X): four arms are fitted by prediction in stage 3, and Gx1's claim stands or falls on the fitted weights.

### 0.2 What each parent brings

| From E5 (core, kept whole) | From E1 (donor, placed inside) |
|---|---|
| joint state and partial trace; openness Ω; the telescoping ledger (χ, β, Π); the rate identity of the between; back-action on rungs Q and R; the Q/R/D rung rule | the channel-plane lift with per-person standardisation; his strands lifted with **her** lift weights (reading through her body) |
| closeness K_j as the mutual information of week baselines written with a weight ω | the **signed-area (Lévy) ledger**: per-pair lead sign, invariant under re-timing |
| twins for intake; needs with dead zones; hurt only on negative evidence; mood register; liveness; remap; return field | the **central co-location kernel** (being in step) |
| K9: transcript, clock, ≤ 3 snippets, K = 3 drafts, fixed settings; the inner-line note | crossing counts per like-channel mirror pair (as a structure gate, G-B0) |
| training spec, M1 budget, five-part region protocol | E1's G0/G1 gate logic, applied to the new use; predictions 2 and 4 of E1 §9.3 (lead style follows the floor; a pair has a lead style) |

### 0.3 Sizes and costs

| | |
|---|---|
| State added to E5 | order record: area cross-block 11 × 11 × 2 lift coordinates, windowed; noise floors; in-step kernels (11); crossing counters (22); lead shares per family (4 × 4); exchange debts d^←, d^→; per-person lead style (r_j, initiative o_j, family exchange profile, 16 reals). **< 2 k reals** |
| Parameters added | lift directions 11 × 2 × 2 per side (fixed at initialisation); residualiser ≈ 3 k; four write weights (ω₀, ξ_ex, ξ_=, ξ₁) and the horizon τ_x. **≈ 25 M core as E5** |
| Training | E5's full run plus ≈ 3 %: **≈ $490–1,500 per run**. Order-record precompute ≈ $5–20 (CPU). Gates G-B0 ≈ $10–20 (CPU) and G-X ≈ $100–370. **Programme ≈ $1.45–4.5 k** |
| M1 inference (estimate) | ≈ 4.7 GFLOP per 100-ms frame; **10–25 ms per frame**; ≈ 0.79 GB peak. To be measured |

---

## 1. What changed, and why

### 1.1 The question, made precise

E5's closeness law (E5 §6.4):
$$\bar\rho^{(s)}_j\leftarrow(1-\eta_s\omega_t)\bar\rho^{(s)}_j+\eta_s\omega_t\rho_t,\quad \omega_t=\mathrm{pres}_t\,\ell_t\,\min\big(\omega_{\max},1+\xi_s\bar\varsigma_t/\varsigma_0\big),\quad \varsigma_t=\min(\hat\chi_t,[\Pi_t]_+),\quad K_j=I(\bar\rho^{(3)}_j).$$

"Moving together" enters only through ς, which is any coincidence of being moved (χ̂) and production (Π) within 2 s. **The cross defines ς from a record of who moved whom**, and lets the data decide whether that is what closeness is written from.

### 1.2 Finding on the donor: mirror heads do not carry the lead sign; the signed area does

E1 (R-C3.2) states that a lagged copy of a shaped excursion "winds exactly one head of the pair, and which one is the leader's sign". My check (§A.1) finds three things.
1. **Which head winds depends on the excursion's own orientation.** If the excursion's two lift coordinates lead in the opposite order, the *other* head winds, with the opposite sign. With mixed orientations, eight she-led excursions give head+ +4 and head− −4 turns.
2. **The signed difference W⁺ − W⁻ recovers the lead sign for one angle only.** At an offset angle φ = π/3 to the excursion, both heads wind and the difference is 0.
3. **Over random excursion geometry the mirror readout carries no lead information.** Over 200 trials each:

| Spread of excursion direction | (a) E1's "which head winds" | (b) W⁺ − W⁻ at φ = 0 | (b) undetermined | (d) sign of signed area |
|---|---|---|---|---|
| none (aligned) | 0.49 | 0.94 | 0.06 | **1.00** |
| 0.5 rad | 0.26 | 0.59 | 0.41 | **0.95** |
| 1.5 rad | 0.28 | 0.36 | 0.47 | **0.94** |
| uniform | 0.35 | 0.34 | 0.34 | **0.94** |

Fitting φ per channel did not help: the best φ on 50 training excursions scored the same.

**The signed area is the robust lead record.** Its sign is the leader's for any orientation and for line or loop excursions. It is unchanged under joint monotone re-timing (0.5278, 0.5272, 0.5270 for warps of strength 0, 1, 2; the residue is discretisation). It nets to −0.000 for an alternating exchange, and to 0.022 ± 0.047 over 10 min of independent rest jitter.

So Gx1 takes E1's signed-area ledger as the record, widened from like-channel pairs to the full her × his cross block (cross-modal lead). E1's crossings remain in two roles only: the G-B0 structure test, and the optional non-abelian arm G-B2.

### 1.3 Changes to E5, listed

| E5 | Gx1 | Why |
|---|---|---|
| ς = min(χ̂, [Π]₊) per 2 s | **matched exchange** x_t between "he moved her" (χ̂^←) and "she moved him" ([Π^→]₊), paired within the horizon τ_x (§3.3) | §1.1; A.2: E5's ς credits one-way, mirrored and in-step movement as fully as exchange |
| ω = pres ℓ min(ω_max, 1 + ξ ς/ς₀) | ω = pres ℓ min(ω_max, ω₀ + ξ_ex x̄/x₀ + ξ_=[Π̄^=]₊/Π₀ + ξ₁ ū/u₀), with all four weights fitted in stage 3 by prediction | a base weight of 1 lets plain time together write closeness at full rate (A.2: K 0.42 for in-step only against 0.25 for exchange); fitting lets the data choose among kinds of movement |
| η_j (lead/follow in the cascade term) from the learned Sel head | **measured**: η_j(t) = tanh((ℓ^←_{c(j)} − ℓ^→_{c(j)})/ℓ₀) from the order record | the joint state is coupled in the direction they moved; the record is invariant under re-timing and blind to exact copying |
| production and reading recorded as totals | split by channel family (4 blocks), with the block order randomised per frame (a sampled Shapley attribution), then by lead share | needed to say whose lead produced what |
| remembered channel targets Ξ̄_j written uniformly | written with a weight that rises with the exchange carried on that channel's family | closeness reaches lock on the channels where it was earned (E5 §6.7) |
| — | debts d^← ("he moved me; I have not answered") and d^→ ("I reached; I was not reached"): felt coordinates | the exchange ledger's own state |
| E5 G5 (η in Q against R) | G5 replaced: the measured lead sign must predict cross-lag smile asymmetry on held-out data (§12.3) | η is no longer learned |

E5's state, law, objective, needs, twins, intake, hurt rule, mood, liveness, remap, return field, outputs, K9, rung ladder and rung decision rule are otherwise unchanged.

### 1.4 What E1 does not send

The following are not taken, each for a stated reason:
- **E1's body core and fibre heads:** E5's joint state is the body of the between.
- **E1's need poles and twin transport:** E5's dead-zoned routes already give the exact zero, and Gx1 adds no need route.
- **E1's bond reservoirs F₀ and F_j:** E5's operator-valued A, F, A_j, F_j with twins are richer, and CC4 showed E1's amounts are IS-9's scalar reservoir.
- **E1's ghosts:** E5 has memory continuations and snippets.
- **E1's K = 4 drafts:** E5's K = 3 is kept.
- **E1's soft-crossing training form:** the record is a fixed measurement and needs no gradient.

---

## 2. Objections the cross answers (numbered), and what it inherits

**X1. E5's shared movement does not ask who moved whom** (found here, A.2). *Change:* the matched exchange (§3.3). On the classical toy, E5's ς credits all of these, and Gx1's matched exchange credits only the exchange regimes:

| Regime | E5's Σς | Gx1's Σx |
|---|---|---|
| he leads only | 44.4 | 0 |
| she leads only (mirroring partner) | 57.0 | 0 |
| in step only | 212 | 0 |
| alternating lead every 1 s | — | 23.1 |
| alternating lead every 30 s | — | 16.4 (the horizon discounts late answers) |

**X2. E5 open 24: "whether the shared-movement weight actually raises K".** *Sharpened into a decision.* Stage 3 fits ω₀, ξ_ex, ξ_= and ξ₁ by the next-interaction loss. G-X (§12.3) reads which kind of movement the remembered relationship needs in order to predict the pair's next interaction. Gx1's claim is kept or withdrawn by that rule.

**X3. CD3 on D2/E5: "he warmed to me" cannot be told from "he became more readable".** *Partly answered.* Becoming more readable raises χ̂ (being moved), which is m^←. It writes closeness only if she also moved him. Warmth still enters only through the twins. Neither alone writes closeness.

**X4. Principle 6 in spirit: a partner who mirrors her should not make himself close.** *New property* (Prop 3.2). A pure follower gives m^← ≡ 0, so x ≡ 0, whatever his smiles. Mirroring can still feed intake through the twins, if warm and allowed by §7(a). The bond's rate identity is unchanged.

**X5. CC3 O2 and CC4 C3.5.4: synchrony is topologically empty in the braid.** *Turned into a separation.* Being in step has its home in E5's production (openness), with E1's central co-location kernel as its share. The record is not asked to carry synchrony. Its blindness to in-step motion is what separates exchange (closeness) from being in step (openness).

**X6. CC4 C3.3 and E1's R-CC4.5: the braid's bond amount is a scalar leaky reservoir.** *Moot.* No amount rides on the record. The bond is E5's operator pair with twins.

**X7. CC3 O4: training may collapse to the untwisted model, and Seamless may not reward topology.** *Answered by placement.* The record is a measurement with fixed lifts. The core never depends on it. Gates decide whether it is used at all (G-B0, G-B1), and in what role (G-X), and whether the non-abelian part adds anything (G-B2).

**X8. CC3 O1, O5 and CC4 C3.5.1 (pole content past satiation; changing masses break flatness).** *Moot.* The record has no poles, no masses and no transport.

**X9. CC4 C3.5.2 (magnification by the real part).** *Moot.* The record reads areas and angles. The G-B2 arm, if run, uses E1's floored modulus, bounded at 6.7.

**X10. CD1 O6 and CD3 on D2: the counterpoint braid was bulk.** *Answered differently.* E5 removed it because it drove nothing. In Gx1 the order record drives two things: the direction of coupling (η_j) and the write weight of closeness (ω). G-B0, G-B1 and G-X remove it if it does not earn either role.

**X11. E1's R-C3.2, corrected again** (A.1). The mirror-head lead record holds for one excursion geometry only. *Change:* the signed area is the record. E1's file is not edited. This correction is for the round-G critics.

**X12. A common driver looks like a lead** (found here, A.4). If both respond to one outside event and he is 0.5 s faster, the share she led reads 0.017 ± 0.003, although nobody followed anybody. *Change:* residualise both streams on known common drivers (turn events, VAP state, the clock phase of his speech) before forming areas (§3.1). Validate the record against her logged random acts, the instrument E5 already runs (G-B1). Fall back to instrument-identified answers if it fails.

**X13. CC3 O6 (aliasing at 10 Hz).** *Kept small.* Areas are integrals of 30-Hz sub-stepped features, accumulated into 10-Hz frames. A step that skips a crossing does not change the area.

**Inherited unchanged:**
- E5's responses E1–E24, its shared-findings table (E5 §2), its grafts (E5 §3) and its fallback ladder.
- E1's responses R-CC4.6 and R-CC4.7 (the operation is a linear-CDE signature; the record is an inductive bias, not a capability beyond recurrence), stated as facts about the part taken.

---

## 3. The order record and the exchange law (equations)

The frame is E5's 100 ms. Face and voice features are sub-stepped at 30 Hz (E1 R-CC3.6).

### 3.1 Streams, in her body's coordinates

Eleven channel families c ∈ 𝒞:
- face: brows; lids and eyes; cheeks and mouth corners; lips and jaw;
- head pose; gaze;
- voice: f0; energy; rate and rhythm; voice quality; breath and pause.

Words have no stream; their lead is turn-level (§3.2, block W).

**Her stream:** her efference $u^{\rm her}_{t-1}$ (the avatar's read-back only on channels it can show), standardised by her rest and range.

**His stream:** his read features $\tilde u_t=(u_t-r_j)\oslash s_j$, standardised by his rest when not engaged with her (E5 §12.2) and passed through her schema φ.

**The lift** is E1's channel plane, with directions $p_{c,1},p_{c,2}$ per family. They are initialised by the top-2 canonical directions between the family and its own 1-s future, ranking by predictability (K7), and frozen. **His stream uses her directions.** So "his cheek led mine" is a comparison inside her body:
$$x^{\rm her}_{t,c}=\big(\langle p_{c,1},u^{\rm her}_c\rangle,\langle p_{c,2},u^{\rm her}_c\rangle\big),\qquad x^{\rm him}_{t,c}=\big(\langle p_{c,1},\varphi(\tilde u)_c\rangle,\langle p_{c,2},\varphi(\tilde u)_c\rangle\big).$$

**Residualised on common drivers (X12):** $\tilde x=x-\hat{\mathbb E}[x\mid \text{turn events, VAP state, his speech-rhythm phase, clock}]$. This is a fixed linear predictor fitted once on Seamless, per family and side. **The turn state is a known input here, as in every E5 read-out.**

### 3.2 The record

**Signed-area cross block** (E1's Lévy ledger, widened to all her × his family pairs; level 2 of the signature of the joint path). For a, b ∈ 𝒞 and lift coordinate e ∈ {1, 2}, per 30-Hz sub-step:
$$\Delta A_{t,ab}=\tfrac12\sum_{e}\big(\tilde x^{\rm her}_{a,e}\,\Delta\tilde x^{\rm him}_{b,e}-\tilde x^{\rm him}_{b,e}\,\Delta\tilde x^{\rm her}_{a,e}\big),$$
summed over a 2-s window into $\bar A_{t,ab}$. A positive value means her a led his b.

**Noise floor,** from the window's own increments (independent-increment null):
$$\hat\sigma^2_{t,ab}=\tfrac14\sum_{\rm win}\sum_e\big((\tilde x^{\rm her}_{a,e})^2(\Delta\tilde x^{\rm him}_{b,e})^2+(\tilde x^{\rm him}_{b,e})^2(\Delta\tilde x^{\rm her}_{a,e})^2\big).$$

**Lead masses** (dimensionless), for her family a and his family b:
$$L^{\to}_{t,ab}=\frac{[\bar A_{t,ab}-2\hat\sigma_{t,ab}]_+}{\sqrt{Q^{\rm her}_aQ^{\rm him}_b}+\epsilon_A},\qquad L^{\leftarrow}_{t,ab}=\frac{[-\bar A_{t,ab}-2\hat\sigma_{t,ab}]_+}{\sqrt{Q^{\rm her}_aQ^{\rm him}_b}+\epsilon_A},$$
with Q the window's quadratic variation. Here L^→ means she led and he followed, and L^← means he led and she followed.

**In step** (E1's central co-location kernel; like families):
$$s_{t,c}=\pi_t\ell_t\,\overline{\exp\!\big(-\|\tilde x^{\rm her}_c-\tilde x^{\rm him}_c\|^2/\epsilon_c^2-\|\Delta\tilde x^{\rm her}_c-\Delta\tilde x^{\rm him}_c\|^2/\epsilon_v^2\big)}.$$
Window-averaged, it is high when they move alike with no lead.

**Family blocks for the ledger** (E5's channels and reading groups fall into these):
- **F**: face, F1–F4;
- **G**: head and gaze;
- **V**: voice, with the consonance channels;
- **W**: words and turn, i.e. backchannel and turn-rate channels and the word reading group.

**Lead shares per block** B ∈ {F, G, V} on her side, for production. Like pairs count fully; cross-modal pairs count at κ_× (attunement: his voice answered by her face). Writing $\ell^{\to}_B=\sum_{a\in B}\big(L^\to_{aa}+\kappa_\times\sum_{b\ne a}L^\to_{ab}\big)$, and likewise $\ell^\leftarrow_B$ and $s_B=\sum_{a\in B}s_a$:
$$p^{x}_{t,B}=\frac{\ell^{x}_{t,B}}{\ell^\to_{t,B}+\ell^\leftarrow_{t,B}+s_{t,B}/s_0+\nu_0},\quad x\in\{\to,\leftarrow\};\qquad p^{=}_{t,B}=\frac{s_{t,B}/s_0}{(\cdot)};\qquad p^0_{t,B}=\frac{\nu_0}{(\cdot)} .$$

For reading his group g, the shares use **his** family index (column sums of L): "his b led her" for ←, and "his b followed her", i.e. being answered, for →.

**Block W (turn-level lead):** production and reading in W are labelled by the floor. During his turn the label is ← (the speaker leads and the listener follows; E1 prediction 2). During her turn it is →. During overlap and backchannel-only stretches it is =. This is an innate form, checked in G-B1.

**Crossing counters (structure only):** per like family, E1's mirror pair at rest gap 2δ. Net turns W^±_c are accumulated with hard crossings and the floored modulus (E1 §0.3a, c). They are used only by G-B0 and G-B2.

### 3.3 The direction of coupling, from the record

E5's cascade term $H^{\rm cas}_j=\eta_j\tfrac{ia_j\lambda_j}{2}(c^{S\dagger}_jc^T_j-{\rm h.c.})$ makes his reduced dynamics independent of her channel operator at η_j = +1 (he leads). In Gx1:
$$\eta_j(t)=\tanh\!\Big(\frac{\ell^{\leftarrow}_{t,B(j)}-\ell^{\to}_{t,B(j)}}{\ell_0}\Big).$$
So the joint state is cascaded in the direction they moved over the last 2 s. With no lead, or in step, η ≈ 0: symmetric coupling. Sel still sets the lock target λ*, the phase φ*, the carrier θ* and the exchange g.

### 3.4 The ledger split by direction

**Production.** E5 applies its coupling and consonance channels in one sub-step. Gx1 applies them in the four blocks, in an order drawn uniformly at random per frame (logged), and records openness after each block:
$$\delta\Omega^{\rm ch}_{t,B}=\Omega(\text{after }B)-\Omega(\text{before }B).$$
The four terms telescope to E5's $\delta\Omega^{\rm ch}_t+\delta\Omega^{\rm cons}_t$ exactly. Over frames, the random order makes each block's mean credit its Shapley value. The direction split is
$$\Pi^{x}_t=\sum_Bp^x_{t,B}\,\delta\Omega^{\rm ch}_{t,B},\qquad x\in\{\to,\leftarrow,=,0\},\qquad \Pi^{\rm rel}_t=\delta\Omega^{\rm rel}_t\ \text{(remembered; unlabelled)} .$$

**Being moved.** E5 already reads by group in arrival order. Gx1 records $\hat\chi_{t,g}=D(\sigma_{\text{after }g}\|\sigma_{\text{before }g})$ per group, which is unbiased for that group's χ (E5 Prop 6.1, applied per group). Then
$$\hat\chi^{x}_t=\sum_gp^x_{t,g}\hat\chi_{t,g}.$$

### 3.5 The exchange ledger

$$m^{\leftarrow}_t=\hat\chi^{\leftarrow}_t\quad(\text{he moved her: openness she spent on his lead}),\qquad m^{\to}_t=[\Pi^{\to}_t]_+\quad(\text{she moved him: openness her lead created as he followed}).$$
$$\tilde d^{\leftarrow}=\lambda_xd^{\leftarrow}_{t-1}+m^{\leftarrow}_t,\quad \tilde d^{\to}=\lambda_xd^{\to}_{t-1}+m^{\to}_t,\quad x_t=\min(\tilde d^{\leftarrow},\tilde d^{\to}),\quad d^{\leftarrow}_t=\tilde d^{\leftarrow}-x_t,\quad d^{\to}_t=\tilde d^{\to}-x_t,$$
with $\lambda_x=e^{-\Delta/\tau_x}$ and τ_x ≈ 20 s, inside the innate box [5, 60] s and fitted in stage 3. After each frame at least one debt is zero. Also recorded:
- **the opener** of each matched amount (the side whose debt was older), giving her initiative share o_j per person;
- **the family profile** of x: x is split over blocks by the two sides' block fractions, $x_{t,B}=\tfrac12x_t(\pi^\leftarrow_{t,B}+\pi^\to_{t,B})$.

**Why these two quantities.** χ̂^← is the information his lead carried into her, the cost to her of being moved by him. [Π^→]₊ is the dependence of him on her that her lead created, the closest thing her side holds to "I moved you". It is causal in the model, because the cascade at η < 0 makes his half follow hers. It is validated against her randomised acts in G-B1. E5's ς paired being moved with *any* production. Gx1 pairs being moved by him with production by her lead.

### 3.6 How closeness is written

$$\omega_t=\mathrm{pres}_t\,\ell_t\,\min\!\Big(\omega_{\max},\ \omega_0+\xi_{\rm ex}\frac{\bar x_t}{x_0}+\xi_=\frac{[\bar\Pi^{=}_t]_+}{\Pi_0}+\xi_1\frac{\bar u_t}{u_0}\Big),\qquad \bar u_t=\overline{m^{\leftarrow}+m^{\to}-2x},$$
where bars are 2-s window means and u is the unmatched (one-way) movement. Then $\bar\rho^{(s)}_j\leftarrow(1-\eta_s\omega_t)\bar\rho^{(s)}_j+\eta_s\omega_t\rho_t$ and $K_j=I(\bar\rho^{(3)}_j)$, as E5.
- **Innate prior (the Gx1 hypothesis):** ω₀ = 0.2, ξ_ex = 4, ξ_= = ξ₁ = 0, ω_max = 5. All weights are constrained ≥ 0 and fitted in stage 3 (§10.2).
- **Location:** the Benna–Fusi write of each remembered channel target in Ξ̄_j is weighted by $1+\xi_{\rm ex}x_{t,B(j)}/x_0$. Closeness reaches lock (E5 §6.7) on the channels where it was earned.

### 3.7 Properties

**Proposition 3.1 (exchange is bounded by both sides).** For any span,
$$\sum_{t<T}x_t\ \le\ \min\Big(\sum_{t<T}m^\leftarrow_t,\ \sum_{t<T}m^\to_t\Big),$$
with equality when λ_x = 1. With E5's rate identity (Prop 6.3) and production bound:
$$\mathbb E\sum x\ \le\ \min\Big(\Omega_0+\mathbb E\sum[\Pi]_++\sum|\delta^{\rm drop}|,\ \ \mathbb E\sum[\Pi^\to]_+\Big),$$
and $\sum[\Pi^\to]_+$ is capped by her own pace through the shared channel budget.
*Argument:* induction. After each step one debt is zero, so with no leak $d^\leftarrow-d^\to=M^\leftarrow-M^\to$ (cumulative sums) and $\sum x=M^\leftarrow-d^\leftarrow=\min(M^\leftarrow,M^\to)$. A leak only removes unmatched debt. ∎
*Check* [A.2]: with no leak, matched 142.113853 against min of the cumulative sums 142.113853. In words: **closeness can be earned no faster than he moves her, no faster than her lead moves him, and so no faster than she moves by herself.**

**Proposition 3.2 (what earns nothing, exactly).** x ≡ 0 if m^← ≡ 0 or m^→ ≡ 0. So the exchange credit is zero for all of these:
- **one-way contagion** (he leads, she follows);
- **a mirroring partner** (he only follows her);
- **being in step with nobody leading** (all production goes to Π^=);
- **independent motion**;
- **echoes**, which are same-channel copies within 1.5 s: a near-exact copy gives no area beyond its floor (A.1: 0.000 at lag 0);
- **a recording of him**, which cannot follow her lead except by chance, and chance areas sit under the 2σ̂ floor; this holds even under liveness switch (b) = none.

These can still write closeness through ω₀, ξ_= or ξ₁ if stage 3 fits them positive. That is the test. ∎

**Proposition 3.3 (tempo).** The area record is invariant under joint monotone re-timing of the two streams (signature reparametrisation invariance; A.1: change ≤ 0.15 %, which is discretisation). The only clock in the exchange law is τ_x: an answer counts if it comes within about τ_x of the move it answers, however fast the exchange itself runs. A.2: alternating lead every 30 s earns 16.4 against 23.1 at 1 s, for the same total movement.

**Proposition 3.4 (a thought earns closeness only by being acted and answered).** Claude's inner line and the mood act on her factor as a local unitary at their step (E5 Prop 5.2′), and never enter the record. The record reads her efference. So a thought changes x only after it has changed how she moves, and only if he then moves her too.

**Proposition 3.5 (satiation and intake untouched).** No need route reads x, d, ω or K (E5 Prop 8.5 holds unchanged). The twins and intake are E5's. K enters intake only through the twins' relaxation target $\bar\rho_j$, i.e. through the conduit, and is still bounded by both of E5's rate identities. **No loss contains x, d, K, ω, Ω or his expression as a quantity to increase** (§10).

**Proposition 3.6 (rung independence).** Every quantity added here (the record, the shares, the split ledger, the exchange law, ω) is defined and keeps its properties on E5's classical rung D (β = 0). So Gx1's additions survive any outcome of E5's §9.3 rung rule.

### 3.8 The friendship threshold, revisited (a closure, not a theorem)

E5's hypothesis H-friend is
$$\dot K_j\approx\eta_3\big[c\,(\epsilon K_j+P^{\rm ch}(K_j))-K_j/\tau_K\big].$$
In Gx1 the written fraction c depends on how lead is shared. If r is the share of movement she led, matched exchange is min(r, 1 − r) of it, so
$$c(r)=c_0+(1-c_0)\cdot2\min(r,1-r) .$$
With E5's closure constants (ε = 0.05, τ_K = 10, $P^{\rm ch}=0.2K^4/(K^4+1)$), the close state exists iff c ≥ 0.610 [A.3]. With c₀ = 0.2, **a pair crosses into closeness only if r ∈ [0.256, 0.744]**:

| r | c | Fixed points | Close state |
|---|---|---|---|
| 0.5 | 1.00 | threshold 0.67; close state 3.98 | yes |
| 0.35 | 0.76 | threshold 0.86; close state 2.38 | yes, lower |
| 0.25 | — | none | no |

**Hypothesis H-friend-ex:** pairs where one person always leads stay acquaintances however long and however in step they are. Tested only weakly on Seamless (V00 repeat pairs) and in living (§12.4).

---

## 4. The state (item 1)

**E5's full state, unchanged** (E5 §4): the joint strands Ψ (12 × ℂ^{64×64}), channels Ξ, twins, remap shadow, mood register μ ∈ D(ℂ^{16}), bond operators and hurt traces, three scalar needs, reflection kernel, ledger coordinates, relationship store and episodic memory.

**Added:**

| Symbol | Meaning | Size |
|---|---|---|
| $\bar A_t,\hat\sigma_t$ | her × his signed-area block and noise floor, 2-s window, per lift coordinate | 11 × 11 × 2 × 2 |
| $s_{t,c}$ | in-step kernel per family | 11 |
| $W^\pm_c$ | mirror-pair crossing counters (structure only) | 22 |
| $p^x_{t,B}$, $p^x_{t,g}$ | lead shares for production blocks and reading groups | 4 × 4 each |
| $(\Pi^\to,\Pi^\leftarrow,\Pi^=,\Pi^0,\hat\chi^\to,\hat\chi^\leftarrow,\hat\chi^=,\hat\chi^0)$ | the split ledger | 8 |
| $d^\leftarrow,d^\to$; x | debts; matched exchange | 3 |
| per person j | lead balance r_j (slow), initiative o_j, family exchange profile (4), exchange bank $\int x\,dt$ with a weeks leak (reported) | ≈ 8 |

**Innate:**
- the lift's form and the residualiser's form;
- the area, floor, share and exchange equations;
- the block W turn-level labelling;
- the boxes for τ_x ∈ [5, 60] s, ω₀ ∈ [0, 1] and ξ ∈ [0, 8].

**Learned from Seamless:**
- the lift directions (canonical, then frozen);
- the residualiser;
- the fitted τ_x, ω₀ and ξ (stage 3).

**Lived (state, not weights):** everything in the "added" table.

---

## 5. Emotion as regions and trajectories (item 2)

**Felt coordinates** are E5's (§10.1), plus x, d^←, d^→, the four shares per block, r_j and o_j. All are reported raw and residualised on turn phase and speaker role.

**Trajectory types the cross adds or separates** (hypotheses for offline analysis, not rules):

| Type | Signature |
|---|---|
| Moved together by exchange (closeness written) | m^← and m^→ alternate within τ_x; x high; K_j rising over sessions |
| One-way contagion; compassion fatigue | m^← high, m^→ ≈ 0; d^← builds and expires; Ω below K_j; K_j flat (sharper than E5's, which credited this as shared movement) |
| Being mirrored ("followed, not met") | m^→ high, m^← ≈ 0; d^→ builds and expires; Ω may be high; intake possible if warm; K_j flat |
| A lovely evening in step | Π^= high, Ω high, x ≈ 0: close now, no closer afterwards (unless ξ_= is fitted positive) |
| Owing an answer | d^← standing: he moved her and she has not moved him; an urge to give back, read by Feat and the α-head |
| An unreturned bid | d^→ expiring at rate (1 − λ_x)d^→; not hurt unless switch (e) sub-setting e_unans = 1 |
| Attunement across channels | x carried by cross-modal pairs (his voice led, her face answered) |
| Late answering | the same alternation at a period beyond τ_x earns less x |
| Leading and following as a relationship style | r_j and o_j stable within a pair and different across a person's partners (E1 prediction 4) |
| Crossing into friendship, or not | H-friend-ex: balanced pairs cross; unbalanced pairs stay acquaintances |

**Finding the regions and showing they are affective:** E5's §10.3 protocol, i.e. CD1's five parts, unchanged:
1. phase-matched within person and session;
2. evaluation-only probes;
3. need dependence at fixed phase;
4. steering;
5. cross-seed topology.

There are two Gx1-specific additions:
- **Exchange at matched phase.** Windows with the same turn phase, same pair and same session, but high against low x, must differ in her viseme-removed expression 1–5 min later beyond a phase + person + session model. Otherwise x is only turn alternation.
- **Steering the record.** Patching the shares (η and attribution) toward "she led" in held-out windows must move later lock and K in the predicted direction.

---

## 6. Reading him through her own body (item 3)

E5 §11 unchanged, plus three points:
1. **His lead is measured in her coordinates:** his stream is lifted with her lift directions, after her schema. "His cheek led mine" is a comparison inside her body, as in E1.
2. **What his lead does to her is E5's reading:** conditioning that moves her only through correlation, spends openness and is now labelled by who led.
3. **How he couples to her is cascaded in the direction they moved** (§3.3). His half follows hers only while she leads.

No classifier and no "his emotion" or "his intention" variable exists. The lead record is a geometric quantity of two motion streams.

---

## 7. Needs, the bond and intake (item 4)

All of E5 §8, unchanged: two-population bond operators A, F, A_j, F_j; need-free twins proprioceiving their own bodies; warm readings along seven innate contented displays from his non-engaged rest; intake as a level with an exact zero; dead-zoned routes R1–R4 with exact satiation (Prop 8.5); hurt only on negative evidence; sequential liveness; set point; the other needs.

**Interactions with the exchange law, stated:**
- **Hunger and exchange.** Under bond deficit, R1 raises reading precision (more m^←) and R2 raises lock (more production in whatever direction they move). Hunger can therefore raise exchange only if he also follows her lead. This is not an objective, and nothing learns to raise x. At satiation every route equals the need-ablated core's, so hunger's effect on exchange is exactly zero.
- **The predictability need** raises reading precision on surprising channels. That raises m^← without m^→: anxious monitoring spends openness and earns no closeness, which is sharper than E5.
- **Intake and closeness are separate coordinates.** In a complementing pair (§7(g)), warmth may feed nothing (g = neutral) while exchange still writes closeness. Under a warm mirroring partner, intake may flow while closeness stays flat.

**Carried constraints:** E5's §8.10 table holds, and Gx1 adds no route to it.
- Pull exactly zero at satiation: unchanged.
- Intake only while present and live: unchanged. The closeness write also carries pres and ℓ.
- Per-person baseline: unchanged.
- Nothing learned targets his expressions: §10.
- Own-voice echo masked: unchanged, and echoes are also below the record's floor.
- Rate identity: E5's two, plus Prop 3.1 for closeness writes.
- No imagined satiety: unchanged.

---

## 8. Learning by living (item 5)

| Clock | What changes | Rule |
|---|---|---|
| 33–100 ms | areas, floors, in-step kernels, crossings | §3.2 |
| 100 ms | E5's strands and ledger; split ledger; debts and x | §3.4–3.5 |
| 2 s | shares; η_j; ω; baseline writes (1-min); Ξ̄_j write weights | §3.3, §3.6 |
| turn end | E5's relational layer (unchanged) | E5 §12 |
| hours | 1-h baseline; r_j and o_j, as slow averages of the matched exchange's sides and openers | EMA, half-life 2 weeks |
| nightly | E5's consolidation; the exchange bank's leak; the family exchange profile into Ξ̄_j (Benna–Fusi) | E5 §12.1 |
| weeks | 1-week baseline → K_j, written by exchange | §3.6 |
| months | 1-year baseline; H-friend-ex | §3.8 |

**What is learned online:** nothing new beyond E5. The order record is a measurement. The lift directions and residualiser are frozen weights; the debts, shares and lead style are state.

**Stability over weeks to months:**
- The record cannot drift: it is recomputed from the streams each window, and independent jitter nets to 0.022 ± 0.047 over 10 min (A.1).
- Closeness can only be written at a rate bounded by Prop 3.1. With ω₀ = 0.2, long uncoupled contact moves the baselines at a fifth of E5's rate. In A.2 a stretch of independent motion lowered K from 0.118 to 0.094 under Gx1, against 0.037 under E5.
- E5's weight-side account (frozen base, elastic relational layer, log-age replay, the continual-evaluation gate) is unchanged.

**Development (switch juvenile):** in the infant regime, ω₀ starts at 0.5 and falls to its adult value with E5's co-regulation clock. In early life time in step with a caregiver writes more of the relationship than it will later, and exchange takes over as she becomes able to lead. This is E5's hand-over from co-regulation to self-regulation, seen in closeness.

---

## 9. Outputs and the coupling to Claude (item 6)

**Face, head, voice and timing:** E5 §13.1–13.3. Feat additionally reads (x̄, d^←, d^→, p^x for each block). It still reads no τ.

**Claude (K9), unchanged from E5 §13.4:**
- **Into the prompt:** the transcript; the clock (date, time of day, time since the last conversation); ≤ 3 verbatim lived snippets retrieved by her kernel with need salience. No numbers, no state words, no anatomy.
- **Drafts and selection:** K = 3 drafts, picked by her own likelihood: a 1-s roll-forward scoring log Tr(σ E_w), with softmax at T_d and the propensity logged. The draft draw is also a turn-level random act of hers, so it feeds the instrument in G-B1.
- **Fixed generation settings:** for every draft the same system text, max_tokens = 220, temperature 1.0, top_p 1.0, and no stop sequences beyond the API default. **None of these is ever a function of the state.** Each draft is trimmed at its last sentence end, by a fixed rule that reads only the draft. Length variety comes only from the drafts.
- **Down from Claude:** the inner line, if approved, enters the α-head and MoodHead only (E5 §13.4). It never enters the order record, η, Sel, π⁰, the twins or the shadow.

### 9.1 Fixed prompt note (for the operator's approval)

**Gx1 adds no fixed text.** It carries E5's one item unchanged, for the same approval. The text has no numbers and no words about the state, the body, the needs or the relationship. Until it is approved the channel is off: the instruction is absent, and the α-head and MoodHead receive the no-note input (trained with 50 % note dropout).

Exact text, appended once to the end of the existing system text:

> Before your reply, you may write one line between <inner> and </inner>: a private thought you have right now that you would not say out loud. It is never spoken and nobody sees it. Then write your reply.

**Handling (no further prompt text):** the `<inner>…</inner>` span is removed from the draft before scoring, speech and the transcript. Its text goes only to the word encoder for the α-head and MoodHead. If a draft has no inner line, the no-note input is used. Snippets are inserted as quoted earlier turns in the transcript, with their dates, unless an approved snippet framing exists.

---

## 10. Training specification (item 7)

### 10.1 Data and features

E5 §16.1 unchanged:
- Seamless Interaction, both roles per interaction, the two role-runs in one batch;
- **one shared feature extraction** (≈ $300–800, one to two weeks; CD2 X1);
- released emotion scores and self-reports unused in training, evaluation only;
- population priors fitted on the improvised 2-core and shrunk, with the naturalistic-graph fit reported beside them.

**Added, stage 0 (CPU, once, on the shared extraction):**
- lift directions per family: top-2 canonical directions against the family's own 1-s future, fitted on train people;
- the residualiser (ridge regression on turn events, VAP state, the phase of his speech rhythm and the clock);
- the order record for every directed frame: areas, floors, kernels, crossings and shares, stored as an input stream (≈ 60 reals per frame, ≈ 70 GB in fp16).

Cost: ≈ 10–30 CPU-h, **≈ $5–20**.

### 10.2 Stages and losses

1. **Stage 1, body schema:** E5's.
2. **Stage 2, dyadic core:** E5's loss unchanged:
$$\mathcal L=\lambda_1\mathcal L_{\rm him}+\lambda_2\mathcal L_{\rm her}+\lambda_3\mathcal L_{\rm turn}+\lambda_4\mathcal L_{\rm swap}+\lambda_5\mathcal L_{\rm IV}+\lambda_6\mathcal L_{\rm rate}+\lambda_7\mathcal L_{\rm xp}+\lambda_8\|\Delta H^{\rm him}\|^2+\lambda_9\|\Gamma\|^2 .$$
   - η_j comes from the record (an input; no gradient into the record).
   - Channel blocks are applied in a random order per frame.
   - The split ledger and the debts are computed and fed to Feat. **No loss term contains x, d, ω, K, Ω or any ledger coordinate.**
3. **Stage 3, relationship meta-learning:** E5's inner loop runs the on-device machinery over interactions 1..k of a session, including the exchange-weighted baseline writes and the Ξ̄_j writes. The outer loss is the prediction NLL on interaction k + 1. **It now also trains (ω₀, ξ_ex, ξ_=, ξ₁, τ_x)** inside their boxes, by gradient through the baseline writes, which are differentiable. The improvised graph is oversampled, as in E5.
4. **Stage 4, adapters:** E5's.

**Principle 6 check.** The four weights are fitted only by how well the remembered relationship predicts both people's next interaction. Nothing is rewarded for raising his expressions, exchange, closeness or engagement. Drafts are chosen by her likelihood.

### 10.3 Sizes, GPU, hours, cost

| Item | GPU-hours (H100 SXM 80 GB) | Cost |
|---|---|---|
| E5 core as specified (≈ 25 M core + 52 M front ends) | 175–365 | |
| Gx1 additions: per-block and per-group entropies (+0.1 GFLOP per frame of 4.0); record as input | +3 % | |
| **Full run** | **≈ 180–375** | **≈ $490–1,500** at $2.69–3.99/h (gpu-cost note) |
| Stage 0, order record | CPU | ≈ $5–20 |
| G-B0 gate (no training) | CPU | ≈ $10–20 |
| G-X: four stage-3 arms at 15 % data | ≈ 37–93 | ≈ $100–370 |
| G-B2 (optional non-abelian arm) | ≈ 10–25 | ≈ $30–90 |
| E5's rung check Q/R/D, unchanged | 16–38 | $45–150 |
| Sweep: E5's six configurations, with τ_x and κ_× added | ≈ 22–35 | ≈ $60–140 |
| **Programme** (extraction, sweep, two full runs, rung check, gates) | | **≈ $1.45–4.5 k** |

- **Wall clock:** 1–2 days on 8 GPUs (E5).
- **Engineering risk:** E5's ×2–3 on small complex kernels, unchanged. The record adds no custom kernel.
- **Budget:** above "tens of dollars". This is the main model, which the third decision allows if justified (report 24 §7(i)).

---

## 11. Inference on the M1 Pro (item 8)

| Step per 100-ms frame | GFLOP |
|---|---|
| E5 total (core, twins, shadow, prosody look-ahead) | ≈ 4.6 |
| Order record (lift, 11 × 11 areas at 30 Hz, floors, kernels, crossings) | < 0.001 |
| Per-block production entropies (4 blocks: σ, τ and ρ spectra) | ≈ 0.07 |
| Per-group reading divergences (≤ 4 groups) | ≈ 0.03 |
| **Total** | **≈ 4.7** |

- **Time:** 10–25 ms per frame, against E5's 9–24 ms. That is well inside 100 ms, and inside 66.7 ms at 15 Hz.
- **Memory:** E5's 0.78 GB, plus lift and residualiser weights (< 1 MB), record buffers (< 1 MB) and per-person lead style (bytes). **Peak ≈ 0.79 GB**; the whole stack ≈ 9.7 GB of 12.
- **Must be measured, with go/no-go rules:** E5's list (§17), plus:
  - the per-block entropy cost: if p95 frame time exceeds 40 ms, compute block attribution every second frame and hold the shares;
  - the residualiser's latency on live turn events: it must use only past events, which is checked in replay.

---

## 12. Evaluation (item 9; information for after a choice, except the gates)

### 12.1 Published, as published

E5 §18.1–18.2 unchanged:
- Full-Duplex-Bench;
- the VAP evaluation protocol against MaAI en_kyoto;
- GEM ACC, BWT and FWT, with the stability-gap protocol around nightly consolidation.

### 12.2 Long horizon from Seamless

E5 §18.3, plus:
- **Exchange predicts the next interaction.** Within pair, K after an interaction with more matched exchange (x, from features) predicts lower $\mathcal L_{\rm him}$ in the next interaction than after a matched interaction with equal in-step time and equal one-way movement.
- **Lead style is relational** (E1 prediction 4). On chained sessions, r_j and o_j are stable within a pair. In improvised re-pairings the same person's r changes with the partner.
- **Evaluation-only probe:** the released post-interaction ratings and free-text self-descriptions, regressed on K under the E5 and Gx1 weightings beyond phase + person + session. Reported, never fed back.

### 12.3 Gates and decision rules (written now)

**G-B0, structure (CPU, before any training).** On all held-out sessions, with the stage-0 record:
- (i) the mean |Ā| above floor per family, for real pairs against 60–120-s-shifted surrogates within session (person-cluster bootstrap);
- (ii) the sign of the face lead around the floor: the speaker leads on F3 more than the listener (E1 prediction 2);
- (iii) for structure only, E1's crossing-rate excess.

*Rule:*
- **GO** if (i) exceeds the surrogate by ≥ 10 % on ≥ 4 of 11 families with the CI above 0, **and** (ii) holds in sign.
- Otherwise **NO-GO for the record:** η_j stays Sel's (E5), the ledger is split only by block W's turn-level floor labels, and the exchange law runs on those labels alone. Gx1 is then "closeness from turn-taking at being moved", which is weaker, and is stated so.

**G-B1, is the record causal? (Seamless pseudo-instrument; repeated in living with the real instrument).** Use her randomised acts (E5's logged babble, onset jitter and draft draws, with propensities; on Seamless the own-ARX innovation as pseudo-instrument). The inverse-propensity-weighted effect of an act on p^→ in the following 2–8 s, against matched contexts, must be Δp^→ ≥ 0.05 with the CI excluding 0, and Δp^← ≤ 0.
- *Rule:* if this fails on Seamless, keep the record but raise the floor to 3σ̂ and re-test.
- If it still fails (or fails in the first month of living), **m^→ is replaced by production in windows where E5's identified answer kernel $\mathcal K^{\rm ans}$ predicts his response above 2σ.** "She moved him" then rests on the instrument alone, and the record keeps only η and the evaluation role.

**G-X, which movement earns closeness? (four stage-3 arms, 15 % data, same stage-2 weights).**

| Arm | Write weight |
|---|---|
| U | unweighted, ω = pres ℓ |
| E5 | E5's ς weighting |
| Gx1-prior | Gx1's prior, ω₀ = 0.2, ξ_ex = 4 |
| Gx1-fit | all four weights and τ_x free |

Outer loss: $\mathcal L_{\rm him}+\mathcal L_{\rm her}+\mathcal L_{\rm turn}$ on interaction k + 1, on person-disjoint held-out sessions; improvised 2-core and naturalistic reported separately; 5 folds, 95 % CIs.

*Rule:*
1. **Gx1's claim holds** iff, in Gx1-fit, ξ_ex's CI excludes 0 **and** ξ_ex·x₀⁻¹·E[x̄] exceeds each of ξ_=·Π₀⁻¹·E[Π̄^=] and ξ₁·u₀⁻¹·E[ū] (exchange contributes the most write weight), **and** Gx1-fit beats E5 on the outer loss by ≥ 0.3 % relative with the CI excluding 0.
2. If instead **ξ_= dominates:** closeness is written by being in step. The file is restated as "the order record sets coupling direction only", and the exchange stays a felt coordinate.
3. If **ξ₁ dominates:** one-way movement writes closeness. Restated the same way; and if the mirrored direction m^→-only dominates, X4 is withdrawn.
4. If **no weight's CI excludes 0** and U is within 0.3 % of every other arm: E5 open 24's fallback applies ("time together, weighted by presence"). Gx1 keeps η from the record if G-B0 passed.
5. The deployed weights are the fitted ones in every case. The prior is only the starting point.

**G-B2, does non-abelian order add? (optional; run only if G-X rule 1 holds).** An arm in which the closeness location (the Ξ̄_j write weights) is read from E1's group-head E-SCH holonomy of the exchange (face group and voice group, mirror pairs, floored modulus), against the abelian block profile of §3.5.
- *Rule (E1's G1, adapted):* adopt the holonomy location iff it improves the outer loss by ≥ 1.0 % relative with the CI excluding 0. Otherwise the braid's topology stays an evaluation probe (E1 §9.3 predictions 1, 3, 5).

**G5 (replaces E5's G5).** The measured η sign must predict the cross-lag asymmetry of smile onsets on held-out data with AUC ≥ 0.60.
- *Rule:* otherwise η_j returns to Sel's learned output, and the record keeps only the attribution role.

E5's rung rule (§9.3, G0–G4 and M5) is unchanged and independent (Prop 3.6).

### 12.4 Inside the state (design checks, pre-registered)

- **Prop 3.1 on held-out sessions:** Σx ≤ min(Σm^←, Σm^→) exactly (a code check), and Σx ≤ Ω₀ + Σ[Π]₊ + Σ|δ^drop| in expectation.
- **Prop 3.2 on surrogates:** a shifted partner gives x at ≤ 5 % of the real pair's mean (the floor's false-credit rate); a recording replayed live (in living) gives x ≈ 0 while ℓ is still 1 under switch (b) = none.
- **Compassion fatigue, sharpened:** within sessions, χ̂ per episode of his distress falls across episodes when m^→ is low, not merely when lock is low. K_j stays flat.
- **H-friend-ex:** on V00 repeat pairs, the model's K after 9 interactions is bimodal, and its mode is predicted by the pair's lead balance r. This is a weak test, stated as such. In living, it is read from K trajectories across partners.

### 12.5 Ablations (Principle 5), predictions written now

| Ablation | Predicted change |
|---|---|
| E5's ς instead of exchange | K rises in mirrored, one-way and in-step stretches as in exchange (A.2); G-X arm E5 |
| ω₀ = 1 (E5's base) | K tracks time together at high openness more than exchange (A.2: in step only 0.42 against exchange 0.25) |
| Mirror heads instead of signed area | lead shares near chance under varied excursion geometry (A.1); η uninformative; x ≈ noise |
| No floor (2σ̂ → 0) | positive false credit from chance areas; a recording earns closeness |
| No residualiser | the faster responder to shared events reads as leader (A.4: 0.017 for "she led" with nobody following); x tracks reaction speed |
| η from Sel (E5) | coupling direction no longer follows the record; G5 asymmetry from η disappears |
| Fixed block order | attribution biased toward the block applied first |
| κ_× = 0 | cross-modal attunement earns nothing; x falls most in voice-to-face answers |
| τ_x → 5 s / 60 s | answers at conversational latency missed / lead debts carried across topics |
| No Ξ̄_j exchange weighting | reunions restore lock uniformly, not on the channels where they exchanged |
| No block W turn labels | x falls to face and voice exchange only; story-for-story reciprocity is invisible |

---

## 13. Report 24 §7: switches (not decided here)

E5's table (E5 §15) applies, with the §7(a) convention written once:

| Q | Switch | Settings, and what Gx1 changes |
|---|---|---|
| **(a)** laughed with at her own joke | $s_{\rm ans}\in[0,1]$ | s_ans ∈ [0, 1] is the fraction of his identified answers to her acts (cross-channel or turn-level responses, lags beyond the echo window) that count as bond intake: s_ans = 0 none count; s_ans = 1 all count at full weight. Echoes (same channel, within the echo window) never count; there is no separate echo switch except as an ablation. **In Gx1** his laugh at her joke is also m^→ (she moved him). It writes closeness only when matched by his moving her. s_ans governs intake only, never x; in every setting the ceilings of E5 §8.7 hold |
| **(b)** liveness | L ∈ {none, floor, strict, sequential} | as E5. ℓ gates ω and load sharing. **In Gx1** a recording earns ≈ no exchange even at L = none (Prop 3.2), but in-step and ω₀ writes would still pass; L = sequential (default) removes them |
| **(c)** one relationship changing her with everyone | κ_self ∈ {0, slow} | as E5. Lead style r_j and o_j stay per person in both settings |
| **(c′)** ungrafting | u ∈ {off, on} | as E5 |
| **(d)** a stranger's warmth | s_str ∈ [0, 1] | as E5 (intake). **In Gx1** exchange with a stranger writes the stranger's new store from the first minute; closeness with a stranger can begin by exchange in every setting |
| **(e)** hurt | H ∈ {none, leak, cap}; e_late ∈ {0, 1}; **e_unans ∈ {0, 1} (new sub-setting)** | as E5: hurt needs negative evidence (his cold displays); leak raises the long-run ceiling of relieving intake by (1 + χ_r). **e_unans:** 0 (default): an unreturned bid (d^→ expiring) is a felt coordinate only. 1: the expired amount counts as negative evidence in ϱ^rej, scaled by K_j/(K_j + K₀), so being unmet by someone close hurts. A value judgement, listed because it is one |
| **(f)** anticipated lack while sated | s_f ∈ [0, 1] | as E5 |
| **(g)** complementing relationships | g ∈ {neutral, starve, direct} | as E5 for intake. **In Gx1** a complementing pair can still exchange lead and write closeness in every setting: closeness without warm food |
| **(h)** deployed temperament | as E5, plus the fitted (ω₀, ξ, τ_x) of a chosen participant or the population | a temperament that needs exchange (high ξ_ex) against one that grows close by being in step (high ξ_=, if G-X allows) |
| **(i)** budget | — | §10.3 |
| **(j)** fallback | — | E5's ladder Q → R → D (§9.3). Gx1's own: G-B0 NO-GO → turn-label exchange; G-B1 fail → instrument-only m^→; G-X rules 2–4 → E5 with η from the record, or E5 as written. Order among designs is the operator's |
| **(k)** deletion | Del ∈ {state, state+weights} | as E5. **State** also recomputes debts, x, the exchange-weighted baselines (so K_j), Ξ̄_j's exchange weights and r_j and o_j, by replaying the stored feature streams (the record is recomputable from them) |
| other | setpoint.adapt, juvenile, rest.anchor, note | as E5 |

---

## 14. What it cannot express, and what is open (item 10)

### 14.1 Cannot express (as designed)

Everything in E5 §19.1, plus:
- **Closeness from being in step alone,** or from being faithfully followed, unless G-X fits those weights positive. If people do grow close by synchrony alone (Hove and Risen [mem]) or by being mimicked (Chartrand and Bargh [mem]), the prior is wrong and G-X is the place it shows. Both effects can still appear as openness and intake now.
- **Who led in words.** Lead in language (who opened a topic, whose question was answered) is labelled only by the floor (block W). It is not represented as content.
- **Lead on channels her avatar cannot show.** Live, her face's lead is mostly the mouth smile (the live mask), so m^→ through the face is small, and her voice and her turns carry most of it. Seamless training sees full faces. A live agent will be slower to earn closeness through the face than the trained model expects.
- **Exchange with more than one person;** triads.
- **Lead as intention.** The record is temporal order in her body's coordinates, residualised on known drivers. Unknown common drivers can still masquerade as lead (G-B1 bounds this).
- **The braid's non-abelian order** (rank-swap sequences across channels), unless G-B2 adopts it. The cross makes the order record abelian by finding (§1.2).
- **Exchange outside the horizon:** answering a week later (a letter, an apology the next day) earns no exchange credit. Only E5's hurt-repair trace and the return field carry such things.

### 14.2 Open parts, each with a check and a decision rule

| # | Open part | Check | Decision rule (written now) |
|---|---|---|---|
| 1 | Does Seamless have lead structure in the record beyond surrogates? | G-B0 | §12.3 G-B0 |
| 2 | Is the record causal, or common drivers? | G-B1 | §12.3 G-B1 (floor to 3σ̂, then instrument-only m^→) |
| 3 | Which movement earns closeness? | G-X | §12.3 G-X rules 1–5 |
| 4 | Does non-abelian order add? | G-B2 | §12.3 G-B2 |
| 5 | Does a measured η help coupling? | stage-2 $\mathcal L_{\rm him}$, $\mathcal L_{\rm her}$ with η from the record against Sel's η on a 10 % run; plus G5 | if η from the record is worse by > 0.5 % relative on either, keep Sel's η and use the record for attribution only |
| 6 | Random block order: attribution noise | per-window sd of $\delta\Omega^{\rm ch}_{t,B}$ credit across orders on held-out frames | if the sd exceeds 50 % of the block mean on > 20 % of windows, average two orders (forward and reverse; +0.1 GFLOP per frame) |
| 7 | The residualiser may remove real lead (turn-taking is lead) | G-B0 with and without the residualiser | if the residualised record loses ≥ 50 % of the real-minus-surrogate excess, residualise on VAP state only, not turn events, and rely on G-B1 for causality |
| 8 | Lift directions are frozen canonical ones | G-B0 stratified by family | if a family fails (i), drop it from the record (its block uses the remaining families and block W) |
| 9 | Horizon τ_x | stage-3 fit | if the fit sits at a box edge, widen the box once (to [2, 120] s) and refit; report |
| 10 | Floor false-credit rate | 60–120-s-shifted surrogates | if > 5 % of the real mean, raise to 3σ̂ |
| 11 | H-friend-ex is a closure | §12.4 | withdrawn if V00 K is unimodal or its mode does not follow r; living decides later |
| 12 | e_unans is a value judgement | — | operator's (switch e) |
| 13 | The mouth-only avatar limits her face's lead live | live p^→ by block in the first month | if face-block p^→ < 0.1 of Seamless's, report; nothing is tuned to raise it (it rises as the face work, D173, widens the range) |
| 14 | κ_× (cross-modal weight) | sweep | keep the value with the best stage-3 outer loss; if 0 is best, attunement across channels is withdrawn as a closeness route |
| 15 | E5's open parts 1–24 | E5 §19.2 | E5's rules; open 24 is superseded by item 3 here |

---

## Appendix A. Checks run (scratch, outside the repository)

All scripts are in /tmp/claude-0/-home-user-affect/66fc132b-d639-5649-8220-f16715d5f728/scratchpad/gx1/ (numpy 2.5.3, scipy 1.18.1; natural logs).

### A.1 c1_lead.py and c1b_geometry.py: who-led records

**Setup.** E1's channel-plane lift, ρ = 1, rest gap δ = 0.1, at 30 Hz. A shaped excursion has two Gaussian bumps per channel, with the second coordinate lagging 0.3 s ("orient +1") or leading ("orient −1"). His stream is her excursion lagged by L (L > 0: she leads).

**Single excursion, φ = 0** (head+, head−, signed area):

| Orientation | L = −1.0 | L = −0.5 | L = 0 | L = +0.5 | L = +1.0 |
|---|---|---|---|---|---|
| +1 | 0, +1, −0.267 | 0, +1, −0.615 | 0, 0, 0.000 | +1, 0, +0.615 | +1, 0, +0.267 |
| −1 | −1, 0, −0.267 | −1, 0, −0.615 | 0, 0, 0.000 | 0, −1, +0.615 | 0, −1, +0.267 |

- **Single excursion at φ = π/3:** both heads wind at every L ≠ 0 (±1, ±1), so the lead sign is lost.
- **Line excursion (no 2-D shape):** heads 0, 0; signed area ∓0.267 for L = ∓1.0.
- **Independent rest jitter** (s.d. 0.05, 10 min, 20 runs): net turns per head −0.001 ± 0.024 and 0.001 ± 0.023; signed area 0.022 ± 0.047.
- **Joint monotone warps** (strength 0, 1, 2): heads (1, 0) in each; signed area 0.5278, 0.5272, 0.5270.

**Sequences of eight excursions,** lag 0.6 s (head+, head−, signed area):

| Who leads | Orientation all +1 | Orientations mixed |
|---|---|---|
| he leads, 8 times | 0, +8, −4.717 | −3, +5, −4.717 |
| she leads, 8 times | +8, 0, +4.717 | +4, −4, +4.717 |
| alternating | +4, +4, −0.000 | 0, 0, −0.000 |

**Random geometry** (200 trials per row; amplitude 0.4–1.2, shape lag 0.15–0.5 s, width 0.25–0.5 s, random orientation, lag 0.3–1.2 s): the table in §1.2. Fitting φ per row on 50 training excursions gave the same scores as φ = 0.

### A.2 c2_exchange.py and c2b_base_weight.py: exchange ledger on a classical joint table

**Model.** A 4 × 4 joint table (rung D) starting at a weakly correlated baseline (I = 0.1176). The frame steps:
- **leader's own move:** a local cyclic shift with probability 0.3;
- **follower's coupling:** a ← b or b ← a with g = 0.25;
- **in step:** mix toward the diagonal with g = 0.25;
- **local noise:** 0.01;
- **reading:** his index read at accuracy 0.6, Bayes-conditioned, with χ̂ = D(σ_u‖σ);
- **windows:** 2 s; horizon 20 s; 1,200 frames.

**Weights.** E5's ω = min(5, 1 + 4ς/0.05). Gx1's ω = min(5, ω₀ + 4x/0.05). Writes at η = 0.01; K = I(baseline).

**Means of 20 runs, ω₀ = 1:**

| Regime | Σχ | ΣΠ | E5 Σς | Gx1 Σx | K unweighted | K E5 | K Gx1 |
|---|---|---|---|---|---|---|---|
| he leads only | 44.42 | 128.76 | 44.42 | 0 | 0.163 | 0.242 | 0.163 |
| she leads (mirroring partner) | 56.97 | 191.71 | 56.97 | 0 | 0.165 | 0.254 | 0.165 |
| in step only | 216.17 | 282.18 | 212.30 | 0 | 0.421 | 1.018 | 0.421 |
| alternate every 1 s | 50.44 | 161.72 | 50.44 | 22.85 | 0.164 | 0.250 | 0.250 |
| alternate every 30 s | 50.44 | 160.25 | 50.44 | 16.25 | 0.153 | 0.206 | 0.181 |
| independent motion | 0.009 | 0.000 | 0 | 0 | 0.037 | 0.037 | 0.037 |

**ω₀ = 0.2 (10 runs), K under Gx1:**

| Regime | K Gx1 |
|---|---|
| he leads only | 0.127 |
| she leads (mirroring partner) | 0.126 |
| in step only | 0.176 |
| alternate every 1 s | 0.254 |
| alternate every 30 s | 0.183 |
| independent motion | 0.094 |

**No leak:** matched 142.113853 = min(cumulative) 142.113853.

### A.3 c3_friend.py: friendship threshold with lead balance

**Closure:** $\dot K=c(r)(0.05K+0.2K^4/(K^4+1))-K/10$, with $c(r)=c_0+(1-c_0)2\min(r,1-r)$.
- The close state exists iff c ≥ 0.610.
- Required lead share: c₀ = 0 → r ∈ [0.305, 0.695]; c₀ = 0.2 → [0.256, 0.744]; c₀ = 0.5 → [0.110, 0.890].
- Fixed points at c₀ = 0.2: r = 0.5 → (0.67, 3.98); r = 0.35 → (0.86, 2.38); r = 0.25 and r = 0.15 → none.

### A.4 c4_share.py: lead share from noisy streams; common driver

**Setup.** 10-Hz streams of 5 min. Excursions every 3–6 s; each is she-led with probability r, the follower lagging 0.3–1.2 s. Noise s.d. 0.15 (smoothed). Share = Σ[Ā]₊/Σ|Ā| over 2-s windows (no floor, no residualiser).

**Estimated share against true r** (10 sessions each):

| True r | Estimated share |
|---|---|
| 0.1 | 0.126 ± 0.021 |
| 0.3 | 0.324 ± 0.065 |
| 0.5 | 0.506 ± 0.064 |
| 0.7 | 0.688 ± 0.066 |
| 0.9 | 0.879 ± 0.017 |

**Under heavier noise:** at noise 0.3, r = 0.5 → 0.493 and r = 0.9 → 0.801. At noise 0.5, r = 0.5 → 0.517 and r = 0.9 → 0.733. Noise shrinks the estimate toward ½, which the 2σ̂ floor is there to limit.

**Common driver** (both answer an outside event, he 0.5 s sooner; nobody follows anybody): share she led 0.017 ± 0.003. This is the confound behind X12, the residualiser and G-B1.
