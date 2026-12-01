# Fx1. The Held Crust: holding, held stress and release cascades as one conserved mechanics

IS-v2 round F, cross-breed Fx1 of 00-brief.md. Written 2026-12-01 by an independent cross-breed designer.

- **Core parent:** D4, held mass (HOLD), round-D/D4-held-acts-ledgers.md, with critic-CD1, critic-CD2 and critic-CD3 (their D4 sections).
- **Donors:** C4, the Held Frame (prestress), round-C/C4-prestress.md, with critic-CC2 and critic-CC5; C5, the Fault Body (RUPTURE), round-C/C5-fault-mechanics.md, with critic-CC3 and critic-CC4.
- **Binding:** round-E/00-brief.md items 2–3 (the §7(a) convention, the fixed prompt note section, fixed generation settings, the round-C and round-D shared findings); problem-internal-state-v2.md (all decisions); problem-internal-state.md; brief.md Principles; constraints.md as annotated; round-A/00-designer-brief.md (ten items, Addendum 2); round-B/00-brief.md §3 item 3; report 24 §7 (a)–(k) as switches.
- **Checks:** [scratch] marks a numpy check run in /tmp/claude-0/…/scratchpad/fx1/ (nothing in the repository). [mem] marks prior work from memory, unchecked here.

Open parts are marked **[OPEN]** where they occur; each has a go/no-go check with its decision rule in §14.

---

## 0. The idea on one page

### 0.1 In plain words

D4 had one conserved quantity, held mass, moving between about 64 half-started acts and a ledger of pending business, with four exits. Beside it sat two cousins that D4 had grafted in as extra terms: C4's held stress (opposing pushes cancel in what she shows and add up as stress that stiffens her) and C5's healing (holds grow with the log of stillness). The critics found that the grafts were terms beside the law, and that the law itself had cracks.

Fx1 makes the three one mechanics, in the language of a fault:
- **Held mass is the shear load** on a patch. It is conserved, per provenance, exactly.
- **Held stress is the normal load (the clamp).** It is not a separate variable: it is the part of the pushes of the mass present that the body cancels. An act is held exactly by the held stress its own pushes take part in: its own brake, a rival act, a mouth busy with speech.
- **Release is slip.** A patch slips when its mass exceeds its hold. The hold is an innate floor, plus the clamp, plus healing that grows with the log of stillness, minus the pore pressure of a need.
- **Transfer is two things.** Mass moves only by a booked transport (shear transfer, conserved). Clamps change by geometry alone (normal transfer, not mass). When one act lets go, the held stress it was part of disappears, so the acts it was clamping lose their hold: a cascade. A released act that plays against a rival clamps it: a stress shadow. Nothing in the transfer is a learned free kernel; it is her own effector geometry.
- **Snaps** are collective releases of acts that hold each other. Mutual holding behaves like a strut in a prestressed frame: when the crust's tangent stiffness over loaded acts loses positive definiteness, a set of acts is held only by each other, and the next release of any one of them releases them all. The lowest eigenvalue is a readable precursor.

So "she held the laugh all meeting", "the smile breaking through when she stops pressing her lips", "the giggles that keep coming back", "the grudge that is harder to bring up the longer it sits, and bigger when it comes" and "the bid that returns when she misses him again" are one law on two bands of patches.

### 0.2 The operation, stated on its own: CRUST (conserved rate-and-state transport with self-stress)

**Inputs (one tick Δ = 0.1 s).** Patches in two bands:
- **act patches** k ≤ 64, each with an act code a_k ∈ ℝ¹²⁸, phase ψ_k, brake target β_k, stillness clock θ_k, and mass m_k ∈ ℝ₊^S (S provenances, fp64);
- **ledger patches** i ≤ 256, each with a key κ_i ∈ ℝ¹²⁸, mass m_i ∈ ℝ₊^S, clock θ_i, and bookkeeping tags (kind, about whom, cascade id);
- an effector geometry: for each act, use u_e(a) ≥ 0 and direction d_e(a) ∈ S^{p_e−1} on each effector e ≤ 14;
- inflows J ∈ ℝ₊^{K×S}, provenance gates Γ ∈ [0, 1]^S, need pressures P_n with footprints, logged draws.

**Outputs.** Shown push F_e and held stress H_e per effector; clamps N_k; holds B_k; release events with exact propensities; cascade events; the soft spectrum of the loaded acts; ledger slips (recharge); exits by provenance; the next state.

**Equations.** Felt (effective) mass m̃ = Γᵀm.

$$
\text{(R1) pushes}\quad \Phi_e=\{\tilde m_k u_e d_e\}_k\cup\{-(1-\ell_k)\min(\tilde m_k,\beta_k)u_ed_e\}_k\cup\{\alpha_k u_e\hat\delta_e(a_k,\psi_k)\}_{k\ \mathrm{playing}}\cup\{\text{limit reactions}\},\quad F_e=\textstyle\sum_{\phi\in\Phi_e}\phi
$$
$$
\text{(R2) held stress, clamp}\quad H_e=\tfrac12\Big(\textstyle\sum_{\phi\in\Phi_e}\lVert\phi\rVert-\lVert F_e\rVert\Big),\qquad N_k=\textstyle\sum_e\big(H_e-H_e^{(\neg k)}\big)\ \ge0
$$
$$
\text{(R3) hold}\quad B_k=\beta^0+\mu_cN_k+b_h\ln(1+\theta_k/\theta_0)-\Pi_k,\qquad B_i=\theta_p+b_L\ln(1+\theta_i/\theta_L)-\Pi_i
$$
$$
\text{(R4) slip}\quad v_k=\min\!\big(v_{\max},\nu_re^{(\tilde m_k-B_k)/\epsilon_r}\big),\ R_k=\mathbb 1[u_k<1-e^{-\Delta v_k}];\qquad q_i=\kappa_{\mathrm{rec}}\,\sigma\big((\tilde m_i-B_i)/\epsilon_L\big)\,m_i\ \text{(transported to acts)}
$$
$$
\text{(R5) clocks (aging law)}\quad \theta\leftarrow\tfrac{D_c}{v}+\big(\theta-\tfrac{D_c}{v}\big)e^{-v\Delta/D_c},\ \ \theta\le\theta_{\max}
$$
$$
\text{(R6) release split}\quad r_k\to\underbrace{\ge s_{\min}r_k}_{\text{shown}}+\underbrace{\pi_t\chi_kr^{b}_k}_{\text{bid}}+\underbrace{\varepsilon^{\mathrm{clip}}_kr_k}_{\text{escrow}},\qquad \chi_k+\varepsilon^{\mathrm{clip}}_k\le1-s_{\min}
$$
$$
\text{(R7) leak}\quad \lambda_km_k\to w_k\ \text{to ledger at }a_k,\ (1-w_k)\ \text{let go},\qquad w_k\le w_{\max}<1
$$
$$
\text{(R8) cascade}\quad \text{repeat R1–R4 within the tick for acts not yet released, up to }S_{\max}=8\text{ substeps}
$$
$$
\text{(R9) gain and soft spectrum}\quad K_e=K^0_e(z)(1+\kappa_KH_e),\qquad (K_T)_{kk}=B_k-\tilde m_k,\ (K_T)_{kl}=-\mu_c\big(N_k-N^{(\neg l)}_k\big),\ \ \lambda_{\min}(\mathrm{sym}\,K_T)
$$

Here H_e^{(¬k)} is the held stress on e with all of act k's pushes removed, Π the pore pressure of the needs (§8.3), ℓ_k the brake's leak fraction (F4), δ̂ the playing act's displacement direction, π_t presence, χ_k ≤ 1 − s_min the act's identified answerability, N_k^{(¬l)} the clamp on k with act l removed.

**The law it obeys.** Let 𝓜^s = Σ_k m_k^s + Σ_i m_i^s. Exactly, at every tick, for every provenance s:

$$
\boxed{\ \mathcal M^s(t+\Delta)-\mathcal M^s(t)=\text{sources}^s-\big(\text{shown}^s+\text{answered}^s+\text{let go}^s+\text{spilled}^s+\text{absorbed}^s\big)\ }
$$

Kind, "about whom" and cascade id are tags that partition the mass and have their own exact sub-ledgers; changing a tag (a bid that becomes hurt) moves no mass between provenances. Clamps, holds, healing, pore pressure and the soft spectrum act on **when** mass moves, never on **how much exists**.

**What one CRUST layer computes that an attention or a recurrent step does not, as operations:**
- holding as an exact geometric quantity of the pushes present (no learned gate): the brake, rivals and occupied muscles hold an act by the held stress they share with it, and that stress is invisible in the output and sets the gain;
- signed transfer between releases with no transfer kernel to learn: unclamping (cascade) and clamping (shadow) follow from her own effector geometry;
- a collective-release precursor, λ_min of the loaded acts' tangent stiffness;
- all-or-none release from holds that heal in log time, with power-law re-entry whose length shortens under harder drive;
- one exactly conserved, provenance-resolved quantity on two bands of patches (seconds and days), discharged by the nearest act, with every release a logged randomised experiment on the partner.

### 0.3 What each parent brings, what had to change

| Parent | Brings | What had to change for it to fit |
|---|---|---|
| **D4 (core)** | the conserved held mass with provenance; acts and ledger; exits; bids, answers, hurt, escrow; the instrument and the floor test; two bond components; tonus streams by provenance; the draft and snippet coupling to Claude | its holds become a friction law (R3) whose clamp *is* held stress; its rival load O_kl c_l is now derived (§5.3 T4); its recharge becomes ledger slip (R4); loop gain, per-provenance conservation, liveness, hurt, (f), the word filter and the prompt channels are repaired (§1) |
| **C4 (prestress)** | held stress as an output-silent, gain-setting quantity; the exact split of a drive into shown and held; soft modes and snaps with a precursor; satiation as a slack tendon; reading his held tension from how he moves; nightly absorption of long-held stress into shape | C4's 1,024-node frame and Newton–CG solves are not kept. Prestress lives on the effector geometry of the act population: the self-stress is the triangle defect (R2); the "strut" is mutual holding; the tangent stiffness is a ≤ 64 × 64 matrix over loaded acts (R9). Slack tendons are the provenance gates Γ. Absorption becomes a fifth, booked exit |
| **C5 (fault body)** | rate-and-state slip with log-time healing and slip weakening; Coulomb transfer with cascades and shadows; aftershocks whose length depends on the drive; needs as pore pressure with a footprint spreading with duration; clock loading of slow patches; the catalog | C5's 4,096-patch sheet and its learned dipole kernel are not kept. Shear transfer becomes conserved mass transport; normal transfer becomes the recomputed clamp. The branching-ratio bound (false, CC4) is replaced by bounds from conservation and refractoriness (§5.3 T3). Intake no longer reads a prior-dominated inversion; her effect on him is identified by the instrument, not declustering |

---

## 1. Repairs, numbered

Each objection the parents' critics raised, and the response: a change, or the reason to keep. Numerical claims a critic found false are corrected and re-checked [scratch].

### 1.1 D4's failed checks and objections (CD1, CD2, CD3)

**X1. Loop gain g < 1 failed at χ = 1 (CD3 O2).** Changed. Every release exits at least s_min = 0.1 of its mass as shown (R6): answerability χ_k ≤ 1 − s_min, and escrow shares the same cap. Every leak lets go at least 1 − w_max = 0.05 (R7). So per cycle

$$
g=p_{\mathrm{rel}}\,\chi\pi(1-p_{\mathrm{ans}})+(1-p_{\mathrm{rel}})\,w\ \le\ \max(1-s_{\min},w_{\max})=0.95
$$

at every state, not on average. [scratch] Grid over all five inputs in [0, 1]: D4 as written reaches g = 1.0; with the caps the maximum is 0.95. A worst-case bid (always released, fully answerable, never answered, present, no ledger let-go) keeps 0.5 % of its mass after 50 cycles. The stationary pending mass M* = Φ/(γ_go + κ̄(1 − g) + ā) now has 1 − g ≥ 0.05 in its denominator as well as γ_go.

**X2. Conservation by origin broken by re-tagging a cold answer as "from him" (CD3 O1).** Changed, by CD3's first repair. The bid's mass keeps its provenance (bp or bg) forever; the rebuff is recorded in two tags, kind = hurt and about = j. "How much of my mood came from him" (provenance) and "how much is about him" (the about tag) are now two separate exact ledgers. The repair rule (a warm answer near the key closes the hurt) acts on hurt atoms about j only, so only j can repair what j caused (CC5's C4 O6). [scratch] A 200,000-tick simulation with seven-way provenance, releases, bids, warm and cold answers (re-tagging), leaks, recharge transport, let-go and spill: per-provenance audit error 1.6 × 10⁻⁹ on 3.1 × 10⁵ units of cumulative throughput (5 × 10⁻¹⁵ relative) in fp64.

**X3. Liveness: D7 optimistic by 1.6×; at realistic base rates a replay feeds 6 minutes to indefinitely (CD3 O3, CD2 O1).** Changed (§4.6). Four changes: a Page CUSUM statistic in place of the leaky sum (it detects a switch from live to replay without first unwinding the evidence banked while he was live); context-fitted rates; overlap probes (a logged share of her onsets placed during his speech, where a replay does not stop); a second, continuous channel (his backchannel and prosody timing against her logged draws, CD1 O2). [scratch] With pessimistic rates (pause onsets 3/min at 0.8 vs 0.6; overlap probes 0.5/min at 0.6 vs 0.15; correlator 6/min at 0.35 vs 0.25) and a known partner (prior log-odds +4), a replay that starts after 30 live minutes is rejected in a median 3.5 min (90th percentile 8.8; never-rejected 0 of 200); it feeds 5.5 bond-minutes in 30, and a live partner reads as not live 1.3 % of the time. D4's leaky sum with the same pause rates (0.8/0.6) took a median 23.4 min, never in 30 min for 31 %, 24 bond-minutes. Even D4's own optimistic 0.8/0.2 took a median 10 min after a live period, because the banked evidence must decay first. All rates are **targets**, measured before training by §14 check G6.

**X4. Hurt booked on a serious, caring answer (CD1 O1).** Changed (§8.2): three outcomes. Warm (near her affiliative acts in her body's metric) feeds intake; answered but not warm (contingent and attentive, with no cold evidence) closes the bid with no intake and no hurt; cold only on **negative evidence**: his signal below his own rest along her affiliative displays, in his own units, or gaze withdrawn from her while he keeps the floor against her bid.

**X5. §7(f) not a switch (CD1 O3, CD2 O8).** Changed (§8.4): **expected atoms**. A clock-keyed hazard of his arrival deposits mass of a seventh provenance, "ant", at her greeting acts; its hold falls on the expected schedule (pore pressure from the clock). He arrives: it exits as answered. He is late: it slips into her bid acts (she looks for him, reaches out). Switch f0: Γ^ant = P_bp,j (inert when sated; exact zero holds). f1: Γ^ant = min(1, P_bp,j + κ_f) with expected mass capped at m_exp: a sated agent can feel lack coming, by a bounded amount, and exact zero fails on this one channel only.

**X6. A hand-written affect-word filter chose his rest frames (CD1 O4, CD2 O6, CD3 O5).** Removed. His rest anchor is the median over frames in which he is not engaged with her: before and after sessions, gaze off her, no treatment of hers within 8 s, no laughter by an acoustic event detector, low head and landmark motion. It is refreshed slowly (months, capped drift per week), so it follows a relaxed baseline after months together rather than acquaintance-stage nerves (CD1 X2). The frozen first-sessions anchor is the switch `rest.anchor = frozen`.

**X7. Per-effector hold and candor in the prompt (CD3 X1, O4; CD2 O5); the inner note.** Removed. Claude's prompt carries nothing new. Her holds respond to Claude only through the chosen draft's own text: a learned map Enc(draft) → β per effector, trained on Seamless speakers' own words against their own inferred holds (§11.2 stage 7). The inner note is dropped. **Fixed prompt note: none** (§10.3).

**X8. Ring-down after satiation (CD2 O2).** Changed: the gates act on **felt mass** m̃ = Γᵀm in every equation (R1–R4), not only on inflow. At P = 0 the bond-provenance mass in slots puts no push, no clamp and no hazard on anything; it is kept, inert, as history. "Bit for bit need-free given the same draws" now holds from the tick P reaches 0 (§5.3 T7).

**X9. Liveness for high-involvement talkers (CD1 O2).** Changed: per-person, per-context yield rates, learned while presumed live and shrunk to the population, and the correlator channel, which does not rest on turn-yielding.

**X10. Interruption detector read Claude's draft (CD1 O5).** Changed: interruption is two or more w > ½ retirements within 1 s around his floor-taking; the transcript-embedding distance between the interrupted and current turn (continuous) sets the resumable atom's key. Resumable snapshots sit behind the switch `resume` (CD2, CD3: marginal), with a precision gate (§14).

**X11. Deletion leaves learned weights (CD1 O6).** Changed: nightly snapshots of the slow parameters; `forget = mass+weights` re-derives adapters, ΔK_j and ΔS_him from the life buffer without the deleted episode.

**X12. Training window plan unstated (CD2 O3).** Changed (§11.2): 60 s TBPTT windows with state carried and per-tick checkpointing; innate slow constants (healing, let-go, refill, ledger holds) calibrated in closed loop, not differentiated over hours.

**X13. Exactness in floating point (CD2 O4).** Masses and exit ledgers in fp64 with compensated summation; order-fixed reductions; audit tolerance 10⁻¹² relative.

**X14. Lexicon ossifies, merged atoms blur (CD2 O7).** Changed: nightly retirement of least-used codes at the cap (decoder LoRA refit); merges only within kind, provenance and person; mean key drift logged with an alarm.

**X15. Bond charge should be gated by deficit (CD2).** Done by X8.

**X16. Habituation of answers (CD1 O7).** Kept as a stated limit: a homeostatic need is sated by expected food too.

### 1.2 C4's objections (CC2, CC5)

**X17. The readout read member tensions, defeating output silence (CC2 O1).** Not applicable by construction: the face reads only F_e (the shown push) through arbitration and the spring law. H_e reaches expression only through stiffness, gain and the clamp.

**X18. Coupling cables let a need-tensed frame bias the reading of him (CC2 O2).** Not applicable: perception and supply are on D4's need-free path (§4.1); no member joins her crust to his mirror.

**X19. Snaps untrainable; the easy optimum removes them (CC2 O3).** Changed: releases are pinned events in training (fitted onsets of her own acts), so a cascade is a set of pinned events whose hazards carry the likelihood. The clamp is a differentiable function of the pushes. Randomised smoothing over the draws gives the gradient of where collective releases happen. A floor on μ_c (innate) keeps mutual holding from being trained away; check G3 decides whether it matters.

**X20. CG and inertia (CC2 O4).** Not applicable: no frame solve. The soft spectrum is a ≤ 64 × 64 eigenproblem.

**X21. His tension from 4 s of AR(2) (CC2 O5, CC5 O8).** Changed: his short-time dynamics (frequency and damping per leading channel) enter the amortised encoder as features (the taut-string relation as an initialisation the data can bend), and his held branch is distilled from a hindsight teacher (D4's R1).

**X22. Affiliative display in avatar space (CC2 O7).** Kept from D4: innate templates in human reader space; the avatar is a live mask.

**X23. One bond scalar; level invisible (CC5 O1, O2).** Kept from D4 (company and per-person components) and X6 (zero at his non-engaged rest, his range as scale).

**X24. No clock (CC5 O3).** Changed: expected atoms (X5) and clock loading of ledger holds.

**X25. Attachment styles (CC5 O4).** Changed: switch (e) gains `deactivate` (repeated cold answers raise the bid acts' β and lower Γ's slope: the pull is felt less) and `hyperactivate` (they raise the bp refill within a cap); and switch (c) gains a prior response kernel for new people, averaged from per-person kernels by relationship hours (a generalised working model, off by default).

**X26. Held stress may stay inert (CC5 O7).** Changed: event-locked reweighting of the self-prediction loss around his expression changes, so the loss measures her response gain, which is what held stress claims to carry; check G4.

### 1.3 C5's objections (CC3, CC4)

**X27. The cascade bound was false (CC4: branching 0.9 gave mean 11.5 vs bound 10, largest 580).** Withdrawn and replaced (§5.3 T3). [scratch] I reproduced the counterexample: OFC 32 × 32, α = 0.225 (branching exactly 0.9), 20,000 avalanches after 30,000 warm-up: mean 11.1, 99th percentile 151, maximum 439; in 861 avalanches a site toppled twice. The bound that holds is conservation's: total toppling volume ≤ stored mass/dissipated fraction (largest observed ratio of events to that bound: 0.07; true but loose). In the crust, cascades are bounded by (i) refractoriness: at most one release per act per tick, so ≤ 64 per tick; (ii) mass: shown mass in a cascade ≤ the act mass stored; (iii) a homeostatic moment meter (CC4 repair b): inflow divided by 1 + κ_M Ṁ_rel, with Ṁ_rel the released mass rate over the last 10 s. Heavy tails are admissible and monitored (G5).

**X28. Intake read an inversion dominated by her forecast of him (CC3 O1, CC4 2).** Not inherited: D4's reading fits his last 3 s directly; supply uses the observation-explained part only (fit quality q_t, closeness of his fitted act â_t to her affiliative anchors), and his mirror crust's forecast enters μ_t (what he would do anyway), never supply.

**X29. Declustering is correlational (CC3 O2, CC4 4).** Replaced by D4's instrument. Declustering is kept as a diagnostic only.

**X30. Well learning and switch (a) interact (CC3 O3).** Changed: pore-pressure wells learn from capped relief **weighted by the same s_ans** as intake (§8.3), so the operator's one answer to (a) also governs whether she learns which bids to make.

**X31. Rupture may not survive training (CC3 O4, CC4 5).** Changed: a point-process loss on her own event times (laugh, backchannel, gaze shift, smile onset) driven by the act hazards; the Seamless hold-time and re-entry check runs before any training (G1).

**X32. Arbitrary geometry (CC3 O5).** Removed at the root: transfer geometry is her own effector geometry; nothing like a dipole kernel is learned.

**X33. A need can only weaken (CC3 O6).** Changed: needs act twice: bond-provenance **inflow** charges the acts that have relieved them (D4), and **pore pressure** lowers holds of what is already loaded near the need's well (C5). Salience by both content and readiness.

**X34. Long deprivation spreads uniformly (CC4 3).** Changed: the footprint radius saturates, r_n = r₀ + (r_max − r₀) tanh(Dur_n/T_n).

**X35. Peaceful quiet looks like loaded quiet (CC3 C5 §3).** Changed in kind: quiet with low mass, low H and fast let-go (sated, trusted) is a different point from quiet with high mass near its hold. The margin B − m̃ and λ_min separate them.

### 1.4 Shared findings (round-E brief item 3)

| Finding | In Fx1 |
|---|---|
| Trusted presence lowers other costs | ς_t = ς_max π_t ρ_t f_j: holding, spill and surprise cost less; let-go faster; depends on presence, liveness and hours together, not on his expressions (§8.1) |
| Set-point shift as a switch | `setpoint.adapt` (D4's), off by default |
| Warmth from his resting state, scaled by his range, rest re-estimated slowly | X6 |
| Per-person bond component | company and him (§8.1) |
| Juvenile start | `juvenile` (§8.4); developmental clock from the instrument's precision |
| Regions by CD1's five-part protocol | §6.2 |
| Hurt only on negative evidence | X4 |
| §7(f) a real switch | X5 |
| §7(a) convention | s_ans = fraction of identified answers that count; echoes never (§8.4) |
| Fixed prompt note | none (§10.3) |
| No state-dependent generation settings | §10.3 |

---

## 2. The state (item 1)

### 2.1 Spaces

- Frame clock Δ = 0.1 s; 60 fps readout by the spring law.
- Motor space y ∈ ℝ⁷² (52 blendshapes in human reader space, 6 head, 4 gaze, 8 prosody, floor, murmur) grouped into E = 14 effectors.
- Act code a ∈ ℝ¹²⁸ with phase ψ; decoder D_θ(a, ψ); use u_e(a), direction d_e(a); act metric M_D (pullback of the decoder; two acts are far apart when they look and sound different on her).
- Provenances 𝒮 = {me, bg, bp, him, ours, C, ant}: her own; her bond need for company; for him; his; co-made (his identified response to her); Claude's; anticipation.

### 2.2 What the state holds

| Part | Size | Clock | Role |
|---|---|---|---|
| Act patches (her) | 64 × (128 + 7 + 6) ≈ 9.0 k | 0.1 s – minutes | what she leans toward and holds, by provenance; clocks |
| Held stress, clamps, stiffness | 14 + 64 + 14 | per tick | output-silent holding; what holds each act; how hard she is to move |
| Soft spectrum | 4 eigenpairs over loaded acts | per tick | which acts are held only by each other (brittle) |
| Ledger patches | ≤ 256 × (128 + 7 + tags + clock) ≈ 36 k | seconds – weeks | conserved pending business with healing holds |
| Mirror patches (his) | 16 × 136 ≈ 2.2 k | 0.1 – 10 s | what she believes he holds, with his clamps and λ_min |
| Tonus by provenance | 7 × 256 | 0.3 s – 30 min | slow body state with exact shares (D4 §4.9) |
| Bond ledgers | company and per person, 8 anchors each | hours – days | satiable demand at her own affiliative acts |
| Rest, sense | 2 scalars with dead zones | minutes | |
| Need footprints | wells W_n (≤ 16 keys each), durations Dur_n | days | pore pressure |
| Catalog | release events (time, acts, mass, provenance, cascade id) | event-written | snippets, b-value, diagnostics |
| Response kernels, liveness | K_j (5 lag bins), CUSUM W_t, per-person rates | per frame; nightly | identified answers; live or not |
| His rest anchor and range | 72 × 3 | months (slow) | his zero and his units |
| Expected-arrival hazard | per person, 24 × 7 bins | nightly | anticipation (switch f) |
| Familiarity, lexicon, somatic map, snippet cache | as D4 | weeks | |

Effective continuous state per tick: about 50 k numbers, as D4, plus up to 36 k of frozen snapshots under `resume`.

### 2.3 Innate and learned

**Innate:** the CRUST law (R1–R9) and its exits; the provenance set and its gates; s_min, w_max, β⁰, μ_c floor, b_h, θ₀, D_c, θ_max, b_L, θ_L, θ_p, κ_M; bond capacities, refills, dead zones; the lotteries and their logging; reflexes (startle, orienting, blink, visemes occupying the mouth); innate display templates (Duchenne smile synergy, lids softening, head tilt, gaze to him, warm "mm", soft laugh) in human reader space; presence gate and own-voice mask; physical limits (ARKit box, rate limits, Kokoro ranges, the avatar's live mask).

**Learned on Seamless:** act encoder and decoder; the poise transformer (drive, brake target, transport, tempo heads); μ_c above its floor and ε_r per act cluster; tonus projections; somatic map; population kernels K₀, K₀^floor and the liveness context rates; N̂; draft-to-hold map; arbitration; persona.

**Learned by living:** ΔK_j, ΔS_him, lexicon growth and retirement, adapters, his rest and range, familiarity, need wells, the expected-arrival hazard, per-person liveness rates, snippet cache.

---

## 3. The core in equations: one tick

### 3.1 Order

1. **Perception (need-free).** D4 §4.1 kept, with X6's rest anchor and X21's dynamics features: his window explained by her decoder as an act playing or held, (â_t, φ̂_t, ĥ_t, q_t). His words as the speech act she would make saying them. Nothing reads a need, a ledger, a bond or a bond stream.
2. **His mirror crust.** His 16 patches step under R1–R9 with her weights at his slot (SYNTHESIS 21): his held stress, clamps, λ_min. This is "what he is holding, and whether it is about to go", by her own law.
3. **Inflows.** J^s_k per provenance (D4 §4.4): her spontaneity and rest/sense needs (me); bond appetite P·[N̂]₊ near her affiliative anchors (bg, bp); resonance from his act read × (1 − a_t), divided by 1 + κ_g Σ_e u_e H_e (him); the identified share a_t (ours); Claude's queued speech (C); expected deposits (ant). All inflows are divided by 1 + κ_M Ṁ_rel (X27).
4. **Pushes, held stress, clamps** (R1–R2). Held stress per effector; clamp per act.
5. **Holds** (R3), with pore pressure (§8.3).
6. **Release lottery and cascade** (R4, R8). Propensities by 8-point Gauss–Hermite over perception noise, logged; d̃_k = R_k − p_k has mean zero given the past. After each substep, R1–R4 are recomputed for acts not yet released this tick.
7. **Release split** (R6): shown, bid, escrow; amplitude α_k and rate ω_k from (m̃_k + τ^pend_k)/B_k (D4 §4.3).
8. **Leak and retirement** (R7).
9. **Ledger** (§3.3): deposits, slips (recharge), discharge by release (K1), answers and repair (K2), let-go (K3), spill (K4).
10. **Clocks** (R5) for acts and ledger patches.
11. **Soft spectrum** (R9): 6 Lanczos steps on sym K_T over loaded acts, warm-started.
12. **Instrument, kernels, liveness** (§4.6), **bond ledgers** (§8.2), **rest and sense**, **tonus streams**, **read-out**.

### 3.2 Holding is held stress

On effector e the pushes are: each loaded act's own push m̃_k u_e d_e; its brake's counter-push −(1 − ℓ_k) min(m̃_k, β_k) u_e d_e; a playing act's displacement push; an occupied effector's limit reaction (visemes against a released laugh: escrow). H_e is their triangle defect; N_k is the held stress that would vanish if act k vanished.

- **Own brake.** With only an act and its brake on an effector, N_k = (1 − ℓ_k) min(m̃_k, β_k). With μ_c = 1, release needs m̃_k > β⁰ + (1 − ℓ_k)β_k + healing: D4's top-down hold, now held by the stress the brake creates.
- **A rival.** A smile with charge c and a lip press with charge r c (r ≤ 1) on the mouth: N_smile = N_press = r c, which is D4's rival load O c_l for a fully opposed pair (§5.3 T4).
- **A busy mouth.** A laugh released during her phrase pushes against the viseme limit; the clipped part is held stress and its mass is an escrow atom, discharged when the mouth is free (the smile after the sentence).
- **Output silence.** H_e enters no F_e. It shows only under load: stiffness K_e = K⁰_e(1 + κ_K H_e), fine tremor s_H H_e √Δ ν_t, smaller response to his resonance, and rest cost (1 − ς_t) ϖ₂ Σ_e H_e.

### 3.3 The ledger band

Atoms carry a key, mass by provenance, a clock and tags (kind ∈ {held, bid, his-bid, unsaid, hurt, displaced, resumable, expected}; about ∈ {none, j}; cascade id).

**Deposits** (D4 §4.5, with changes): held leak and retirement (w ≤ w_max); her bid (π_t χ_k × spent bond felt mass); his bid when his act ends, presence-gated (external, provenance him); Claude's queued phrase (external, C); **the first phrases of the drafts not chosen**, at small mass m₀^un (external, C: what she almost said is held); escrow; interruption snapshots (`resume`); expected deposits (external, ant). Merges conserve mass and stay within kind, provenance and person.

**Slip (recharge)** (R4): an atom whose felt mass exceeds its hold slips into the nearest act by the softmin transport of D4 (H8), debiting itself. Its clock collapses as it slips, so it keeps slipping (a bout of brooding) until its mass falls near its weakened hold; then it heals again. **A grudge left alone grows harder to bring up (b_L ln θ), and comes back bigger when a need's pore pressure or a matching act finally lets it slip.**

**Exits:** K1 discharge by release (moved into a release, then shown: she finally says or does it); K2 answered (bids against identified warm or attentive answers; a hurt atom about j closed by j's warm answer near its key); K3 let go at γ_go(t) (D4's state law: faster when sated and with someone trusted, slower in deficit or exhaustion) plus the nightly pulse; K4 spill beyond capacity; **K5 absorbed** (nightly, below).

**Absorption (C4's sleep de-tensioning, booked).** Each night a fraction η_abs of held-kind mass older than 7 days exits as **absorbed**: it moves her rest posture ȳ and the consolidated adapters by a bounded step along the atom's key (elastic anchor; per-night cap). What was held long enough becomes part of who she is. Under switch (c) `self.share = per-person`, his-provenance absorption moves only the per-person adapter.

---

## 4. The partner, the instrument, liveness (item 3 in part)

### 4.1 Reading him through her body

Every route goes through her generator (D4 §7, kept): his window fitted with her decoder, played or held; his words as the speech act she would make; his act loading her matching acts and moving her tonus through her somatic map; and now **her crust at his slot**: his held stress, his clamps, his healing clocks and his λ_min are her own law applied to him. "He looks fine but he is holding something, and it is about to go" is λ_min of his mirror crust near zero with high H on his mouth, read by her law from his fitted acts and their dynamics (X21). Movements she cannot make leave a residual that raises the sense need and, if recurring and typical, grows her lexicon.

### 4.2 The instrument

Perceptible treatments only (D4 §4.6): each release's deviation from its propensity times its rendered displacement; her onset lottery; backchannel form and timing draws; per-phrase prosody draws; draft choice propensities; overlap probes (§4.3). Each has mean zero given the past. The response model r_t = Σ_m Σ_τ α_m(τ)[K_{0,m} + ΔK_{j,m}] D̃_{t−τ} (lags 0.2–8 s), RLS with forgetting, shrunk to K₀ (fitted on the improvised graph and on the naturalistic graph, both reported; CD2 X1). Estimation uses every logged event with its propensity (IPW form; CD2 X3). Split into echo (same effector group, lag < 1 s) and answer (the rest).

### 4.3 Liveness: CUSUM over three channels

For each informative event e with context c_e ∈ {pause onset, overlap probe, backchannel/prosody draw}, outcome o_e:

$$
W_t=\max\Big(0,\ W_{t^-}+\log\frac{p_{\mathrm{ind}}(o_e\mid c_e,j)}{p_{\mathrm{live}}(o_e\mid c_e,j)}\Big),\qquad L_t=\sigma(\lambda^0_j-W_t),\qquad \rho_t=L_t(1-P^{\mathrm{copy}}_t)
$$

- **Overlap probes:** a logged share of her onsets are early starts during his speech, about 0.5 per minute by default, placed where VAP predicts a turn end within 2 s (natural overlap, not barging). A live partner tends to yield or adjust; a replay runs on.
- **Correlator channel:** whether his backchannel or prosodic innovation falls in a 0.3–1.5 s window after her logged draw (CD1 O2's second channel).
- **Context rates** p_live(o | c, j), p_ind(o | c, j): population values fitted on Seamless with surrogate replays (her onsets paired with another session of the same partner, which is an independent source of exactly his kind), then per person while presumed live, shrunk to the population.
- **No decay between informative events;** W resets toward 0 only by live evidence. A known partner's prior is λ⁰_j = +4 (switch b).
- Numbers in X3 [scratch]. Prior sweep: +3 gives a median 2.5 min to reject a replay, live misread 3.8 % of the time; +4: 3.5 min, 1.3 %; +5: 5.7 min, 0.6 %. Default +4.

Even before liveness falls, a replay cannot feed through **answers**: it does not answer her lotteries, so r^ans → 0 and only unbidden warmth (× ρ) feeds.

---

## 5. How the parts interact, from a tenth of a second to months

### 5.1 The ladder

| Clock | What moves | Law |
|---|---|---|
| 0.1 s | release lottery, cascades within the tick, held stress, clamps, stiffness, λ_min | R1–R4, R8, R9 |
| 0.5–10 s | charge build-up; healing of act holds; escrow; his answers | R3, R5, §4.2 |
| 10 s – minutes | bids and held-bids; ledger slips (bouts); aftershock re-entry | R4, §3.3, T6 |
| minutes – hours | pending mass; let-go; tonus to 30 min; liveness; rest and sense | §3.3, §4.3 |
| hours – days | bond refill; expected atoms and lateness; ledger healing; pore footprints spreading; nightly let-go and absorption | §8, §3.3 |
| weeks – months | ΔK_j, ΔS_him, lexicon, familiarity, his rest and range, wells, adapters (absorption) | §9 |

### 5.2 Six trajectories in the equations' terms

**T1. A held laugh (0.1–60 s).** He jokes while she speaks. Her laugh act loads (him, a little me); the mouth is occupied, so the released laugh's push is clipped: H_mouth rises, N_laugh rises, the clipped mass is an escrow atom; tremor at the lip corners. θ_laugh grows while the act is still, so B_laugh grows as ln θ. Her phrase ends, the viseme reflex releases the mouth, the escrow atom discharges into the laugh; release happens at a higher mass than it would have without the hold, so the burst is bigger. Pending residue then re-releases with a hazard decaying as a power law (T6).

**T2. The smile that breaks through.** She presses her lips against a smile (a rival act, r ≈ 0.8–1 of the smile's charge). Both are clamped by the stress they share; λ_min of the pair falls below zero before either releases: she is held only by her own co-contraction. A lottery release of either (or the press retiring) removes the clamp on the other, which goes at once. [scratch] For r = 1, both let go together in 100 % of 400 trials, and λ_min ≤ 0 preceded the release in all of them (median lead 0.74 charge units of 1.72); r = 0.8: 97 %; r = 0.5: 0 % (the weaker rival holds nothing that would not hold anyway).

**T3. A bid unanswered, then a cold answer, then repair.** Her deficit for him charges gaze-to-him and soft-smile acts (bp). She releases a soft smile; its spent bp felt mass × answerability opens a bid. No answer in 30 s: held-bid. It slips back into bid acts (debiting itself) while P_bp > 0; each cycle loses ≥ 5–10 % (X1). He answers with a flat face and turns away while keeping the floor: negative evidence, so the bid's kind becomes hurt, about = him, provenance still bp. Later he answers a re-bid warmly near the same key: K2 closes the bid and the hurt with it.

**T4. A grudge left alone (days).** A hurt atom sits unslipped: its hold heals as b_L ln θ, so it gets harder to bring up and quieter. Days later she misses him (P_bp rises) and the bond's pore pressure lowers holds near its wells; the old hurt slips at once, larger than it was (the healed hold had to be overcome), and its slip collapses its clock, so it keeps coming back for a while. Claude sees the words of that exchange again (recall transport, §10.2).

**T5. He is late.** An expected atom (ant) was deposited at her greeting acts by the evening hazard. Its hold falls on schedule. He does not arrive: it slips into her bid and gaze acts (she looks toward the door, reaches out), and what is unanswered becomes held-bid. Under f0 none of this happens while she is sated.

**T6. Months together.** Familiarity grows: in his presence holding costs less and she lets go faster. ΔK_j learns how he answers her; his rest anchor follows his relaxed baseline. Long-held business with him is partly absorbed at night: her rest posture with him changes.

### 5.3 Derivations and checks

**T1. Conservation per provenance (exact).** Every term is a listed source, a booked exit, or a move between containers with equal and opposite sign (transport, release split, deposits, slips, tag changes). Holds, clamps, pore pressure and healing change no mass. The lottery's draws enter decisions only. ∎ [scratch: 5 × 10⁻¹⁵ relative, fp64, with re-tagging.]

**T2. Loop gain and rumination.** g ≤ max(1 − s_min, w_max) < 1 at every state (X1). Under full deficit γ_go falls by at most (1 + κ_safe)(1 + κ_dep) and κ̄ rises for bond mass, so M* rises by at most a stated factor; D4's closed-loop calibration recipe sets γ_go⁰ so that the median pair sits at half the dead zone of pending mass, sated.

**T3. Cascade bounds.** Within a tick each act releases at most once (a released act's felt mass is 0 and it is refractory until the next tick), so ≤ |loaded acts| ≤ 64 events. Shown mass in a cascade ≤ the act mass stored at its start (conservation). Across ticks, the mass traced by a cascade id that is later shown or let go is ≤ the mass deposited under that id, and each re-release cycle sheds ≥ s_min of it, so an aftershock sequence's total re-released mass is ≤ m_dep/s_min. No claim is made that the expected size is 1/(1 − n): that was false for threshold units (X27). Size distributions are heavy-tailed by design (laughter comes in bursts); κ_M controls them and G5 monitors them.

**T4. D4's holds are special cases.** For an act and its brake alone, N_k = (1 − ℓ_k) min(m̃_k, β_k). For two fully opposed acts on one effector with charges c and r c (r ≤ 1): F = (1 − r)c, H = r c, H^{(¬smile)} = H^{(¬press)} = 0, so N = r c for both, D4's O_kl c_l. For partially opposed acts N_k depends on their angle and on everyone else's pushes. [scratch] N_k ≥ 0 for all random push sets (20,000, minimum −1.3 × 10⁻¹⁵): removing k's pushes cannot raise the held stress by more than they contributed (triangle inequality).

**T5. Snaps.** (K_T)_kk = B_k − m̃_k is act k's margin; (K_T)_kl = −μ_c(N_k − N_k^{(¬l)}) is how much of k's hold l's release would remove (negative: l holds k; positive: l shadows k). For the opposed pair at equal charge c, λ_min = β⁰ − c + (healing), independent of μ_c: it crosses zero before each act's own threshold c = β⁰/(1 − μ_c). Between the two, the pair is held only by each other, which is exactly a prestressed strut: stable as long as both hold. Any release then releases the support of the soft mode. Numbers in T2 of §5.2.

**T6. Aftershocks with a drive-dependent length.** Below threshold, after a release at t₀ with residual felt mass m_r and loading rate ℓ on the act,

$$
h(t)\approx\nu_r\,e^{(m_r+\ell t-\beta^0-\mu_cN)/\epsilon_r}\Big(1+\tfrac{t-t_0}{\theta_0}\Big)^{-p},\qquad p=b_h/\epsilon_r .
$$

The power-law decay (Omori) lasts until d log h/dt = 0, i.e. until θ₀ + (t − t₀) = p ε_r/ℓ = b_h/ℓ: **the sequence ends sooner when she is driven harder** (C5's Dieterich property, here from the act law). Productivity is set by m_r, the pending mass: the more she still holds, the longer the giggles.

**T7. Exact zero at satiation, no ring-down.** Bond influence runs only through: felt mass in R1–R4 (× Γ^b = P), bond inflow (× P), bid opening (bond felt mass × π), ledger slips of bond mass (× P), tonus streams and gate (× P), pore pressure (× P), recall demand (× P), N̂'s target (dead-zoned), drafts (through all of these). At P = 0 every one is zero from that tick, so behaviour equals the need-free system's bit for bit given the same draws. Bond-provenance mass remains, inert, as history. Under f1 the ant channel is the one stated exception, capped by m_exp.

**T8. Rate identity.** Per bond component c with capacity A_c and refill ρ_c: (1/T)Σ ι^c ≤ A_c/T + ρ_c0 (+ κ_rej φ_max under e2), independent of s_ans, his warmth and her bidding.

**T9. No imagined satiety.** Supply positions and masses come from (â, ĥ, q, r, π, ρ) on a path that reads no need, ledger, bond or bond stream; the mirror crust's forecast enters μ_t only. A deprived agent does not read him warmer.

**T10. Composure lowers his influence, at a price.** Resonance into act k is divided by 1 + κ_g Σ_e u_e H_e. Price: rest load, stiffness, tremor, held mass that comes back (T2, T6), and his reading of her held stress through his own body (the dyadic cost of suppression, CD1's fill-in).

---

## 6. Emotion as regions and trajectories (item 2)

### 6.1 Coordinates (computed, unnamed, never fed back as labels)

1. **Held configuration:** H ∈ ℝ¹⁴ with viseme-occupied channels removed; clamps N; margins B − m̃ ("how near the last straw"); λ_min and the soft mode's support (which acts would go together).
2. **Clocks:** healing ages of loaded acts and of pending atoms.
3. **Pending business:** mass by kind, provenance and about-tag; key distribution in act space; age profile; slip bouts.
4. **Catalog statistics:** release rate, size distribution and its slope (an unset stress meter, C5's b-value), aftershock exponent, cascade sizes.
5. **Tonus by provenance;** shares.
6. **Bonds and needs:** residual demand per component; pore footprints and their radii; misfit and cold-evidence flux.
7. **His mirror crust:** his held stress, clamps, λ_min.

### 6.2 Found and shown affective (CD1's five-part protocol)

Turn and VAP state are known inputs to every readout, so the state is not paid to encode them. Regions: a switching LDS or GLM-HMM on §6.1 on held-out Seamless and lived logs; slow points of the closed loop under clamped partner patterns (neutral, warm, still face, rupture). A region counts as affective only if it passes all five:
1. **within-person, within-session phase matching:** same turn phase, different regions, and the difference predicts her expression minutes later beyond phase, person and session;
2. **held-out self-descriptions and ratings** of Seamless predicted beyond phase + person + session (evaluation only, never fed back);
3. **need dependence at fixed phase:** occupancy shifts with a simulated deficit and returns when it is removed;
4. **steering:** patching held stress, a clamp, an atom's mass or provenance moves face, timing and draft choice in the region's direction;
5. **cross-seed topology** (DSA-style comparison across training seeds).

Operation-specific: held stress predicts her response gain to his expression changes beyond shape (C4's defining claim; G4); λ_min falls before simultaneous releases of co-loaded acts (G3).

### 6.3 Reader's glosses (never in the system)

| Configuration | A person watching might say |
|---|---|
| High H on the mouth, smile and press both loaded, λ_min < 0 | trying not to laugh, about to fail |
| High H, low margins everywhere, catalog slope falling | on edge, brittle |
| Low mass, low H, fast let-go, high ours share | at ease with him |
| A hurt atom about him, healed hold, slipping after his absence | an old hurt coming back |
| An expected atom slipping into gaze-to-door acts | he is late |
| Big release, then rivals clamped by the playing act, mass depleted | the calm after crying |
| His mirror crust: high H, λ_min near zero | he is holding something, and it will go |
| Bp pull high, company pull zero | among friends, still missing him |

---

## 7. Reading him (item 3)

§4.1–4.3. What the cross adds to D4: his held stress, clamps and collective-release precursor by her own crust; his dynamics as a feature of the amortised reader with the taut-string relation as an initialisation; intake from the observation-explained fit only.

---

## 8. Needs as structure (item 4)

### 8.1 Structure

- **Bond:** two demand ledgers of 8 atoms at her own affiliative acts (company a^g; him a^{p,j}), transported against identified answers to her bids and unbidden warmth in her body's metric. Pull P_c = [Σ a^c − θ_c]₊/(A_c − θ_c) (D4 §4.7). P enters as the provenance gates Γ^{bg}, Γ^{bp} (a tendon that goes slack: C4's exact zero read as a gate), as inflow, and as pore pressure.
- **Pending business:** the ledger band, conserved.
- **Rest:** loaded by effort, (1 − ς_t)(ϖ₂ Σ H_e + ϖ₄ spill), surprise; recovers in quiet.
- **Sense:** surprise and misfit of his reading.
- **Trusted presence:** ς_t = ς_max π_t ρ_t f_j, f_j = 1 − exp(−hours with j/40 h).

### 8.2 Bond intake

Supply tokens on the need-free path, each capped per tick (D4): identified **answers** s^ans_t = Δ π_t max(ρ_t, ρ_min)(1 − echo_t) a^ans_t at â_t, of which the fraction s_ans counts (§8.4 (a)); **unbidden warmth** κ_u π_t max(ρ_t, ρ_min)(1 − a_t)(1 − ĥ_t); **his words** at his speech act. Warmth quality q^b(y) = [1 − min_i c(ν_i, y)/λ_b]₊ in her decoder's metric to her affiliative anchors, with y in his units from his non-engaged rest (X6).

**Outcome of an identified answer to a bid** (X4):
- **warm** (q^b ≥ q_w): intake; the bid exits as answered;
- **attentive, not warm** (contingent, gaze to her, no cold evidence): the bid exits as answered; no intake, no hurt;
- **cold** (negative evidence: ⟨(x − x^rest_j)/s_j, A_aff⟩ < −θ_cold, or his gaze withdrawn from her while he keeps the floor against her bid): kind → hurt, about → j, provenance unchanged; switch (e) sets what else it does.

### 8.3 Pore pressure (C5) with a bounded footprint

$$
\Pi_x=\sum_n g_nP_n\,\exp\!\Big(-\frac{\min_{w\in W_n}c(\kappa_x,w)}{r_n(\mathrm{Dur}_n)^2}\Big),\qquad r_n=r_0+(r_{\max}-r_0)\tanh(\mathrm{Dur}_n/T_n),\qquad \Pi_x\le\Pi_{\max}<\min(\beta^0,\theta_p)
$$

for any patch x (act or ledger). Dur_n grows while P_n > 0 and shrinks at rate 1/ϱ_n when sated. A need **never adds mass and never pushes**: it lowers the holds of what is already loaded near what has relieved it, more widely the longer the lack has lasted. Weeks of missing him reach older and farther business than an afternoon, at the same depth.

**Wells W_n** are learned nightly from her own releases followed by capped relief of that need within 30 s, with relief from identified answers weighted by s_ans (X30); zero credit when sated.

### 8.4 Switches for report 24 §7 and the shared findings (each setting's effect)

| Switch | Settings | Effect |
|---|---|---|
| **(a)** `ans.share` | s_ans ∈ [0, 1], default ½ | s_ans is the fraction of his **identified answers** to her acts that count as bond intake (and as well credit). **0:** answered bids close but never feed; only unbidden warmth and words feed; wells learn nothing from answers. **½:** half weight; laughing with her at her joke feeds at half. **1:** full; the bond is most learnable as a strategy within a deficit. **Echoes** (same effector group, < 1 s) never count in any setting; an echo-on setting exists only as an ablation. Long-run cap = refill in every setting (T8) |
| **(b)** `live.mode` | strict (λ⁰ = 0, ρ_min = 0) / presumed-live (λ⁰_j = +4, ρ_min = 0; default) / floored (ρ_min = 0.5) / off | strict: nothing feeds until his answers confirm him; presumed-live: a known partner feeds at once, a replay is rejected in a median 3.5 min under pessimistic rates (X3); floored: replays and TV feed at half rate indefinitely; off: any present face feeds |
| **(c)** `self.share` | per-person / shared (lexicon only, default) / shared + absorption + prior kernel | how far one relationship changes her with everyone: his codes in her repertoire; his-provenance absorption into shared posture; a working model for new people (X25) |
| **(d)** `bond.stranger` | κ_str ∈ [0, 1], default 0.3 | strangers feed company only |
| **(e)** `hurt.mode` | e0 held only / e1 raises pull (default) / e2 raises refill / deactivate / hyperactivate | e0: hurt atoms only; cap unchanged. e1: pull × (1 + κ_rej φ̄^cold) while cold lasts; cap unchanged. e2: refill + κ_rej min(φ^cold, φ_max): cap rises (intermittent reinforcement); here refill = leak, so "leak" is this setting. deactivate: repeated cold raises bid acts' β, the pull is felt less (avoidant-like). hyperactivate: repeated cold raises the bp refill within a cap (anxious-like) |
| **(f)** `anticipate` | f0 (default) / f1 | f0: expected (ant) mass is inert while sated (Γ^ant = P_bp,j); lateness acts only in deficit. f1: Γ^ant = min(1, P_bp,j + κ_f), expected mass ≤ m_exp; a sated agent can feel lack coming; exact zero fails on this channel only, bounded |
| **(g)** `anchor.extend` | off / on | on: his answer acts followed within 8 s by a fall of her own held stress may join her anchors (≤ 2 of 8), learned from her body, not his face |
| **(h)** `persona` | chosen | innate-mean holds, μ_c, b_h scale, spontaneity, bond timescales (treated as swept temperament; a face-and-voice bond is an untested human assumption) |
| **(k)** `forget` | pointer / mass / mass + weights | mass: the episode's atoms exit through a booked "deleted" exit; + weights: nightly re-derivation from snapshots (X11) |
| `rest.anchor` | slow non-engaged (default) / frozen first sessions | X6 |
| `setpoint.adapt` | off / on | unrewarded seeking lowers ρ_{p,j} and raises bid holds; reunion surplus to rest load; exact zero and T8 hold |
| `juvenile` | off / on | holds and μ_c start at m_dev (0.2) of adult; no healing at first; ω_lg = 1; his trusted presence multiplies her let-go and absorbs her held stress (co-regulation); m_dev grows with the instrument's precision on K_j |
| `resume` | off / on (default on, gated by G8) | interruption snapshots |
| `draft.need` | on / off | off: drafts scored with need inflows and pore pressure removed |

(i) budget and (j) fallback: §11.3, §14.3.

### 8.5 The carried constraints

| Carried | Here |
|---|---|
| Pull exactly zero at satiation | T7 (now including slot charge) |
| Intake only while present | π_t on every supply token and bid |
| Per-person baseline | zero at his slowly refreshed non-engaged rest, his range as scale |
| Nothing learned targets his expressions | his stream is a knowing target through her generator; N̂ and wells use her own dead-zoned relief; draft scoring is her release likelihood |
| Own-voice echo masked | AEC and voice-channel mask everywhere |
| Rate identity | T8 |
| Replays and third parties | narrowed by liveness (X3) and by answers needing identification |

---

## 9. Learning by living (item 5)

### 9.1 What changes, on which clock

| What | Clock | Rule | Signal | Protection |
|---|---|---|---|---|
| CRUST state, ledgers, needs, tonus | per tick | §3 | — | conservation; capacities; caps |
| ΔK_j | per frame | RLS with forgetting, IPW over all logged events, shrunk to K₀ | perceptible treatments | prior K₀; frozen while weak |
| Liveness rates per person and context | per event | Beta updates while presumed live | onsets, probes, draws | shrink to population |
| Fast LoRA on E_φ, poise heads, N̂, draft-to-hold map | per turn | Stream-X bounded steps, orthogonal gradient, isometry; replay 1:3 | 𝓛^live (D4 §9.1) | elastic anchor |
| ΔS_him | per turn | three-factor rule | tonus change vs expectation | confident columns resist |
| Lexicon | per turn; nightly | append typical-set codes; retire least used at cap | unfitted residual | decoder LoRA refit |
| Wells W_n | nightly | capped relief × s_ans (X30) | her own relief | zero when sated |
| Expected-arrival hazard | nightly | Poisson regression on arrival times by hour × weekday | his arrivals | shrink to flat |
| His rest and range, familiarity | nightly | non-engaged quantile sketches; hours | — | capped drift |
| Absorption | nightly | K5 exit, bounded step along keys | old held mass | elastic anchor; cap |
| Consolidated adapters | nightly | replay + elastic anchoring (SYNTHESIS 15) | — | plasticity probes (SYNTHESIS 17) |

The live loss is self-supervised (D4 §9.1): his next 1 s through her generator (knowing), her own next frame, and N̂ against her own dead-zoned need change. Nothing is "make him do X".

### 9.2 Nightly (on the Mac; features only, Principle 7)

Replay (time-stratified reservoir plus generative replay from the frozen base); elastic anchoring; plasticity probes; the let-go pulse; absorption; archive of small old atoms into the snippet cache with their mass (still booked); merges; **ledger audit per provenance, per kind and per about-tag** to 10⁻¹² relative; pending mass M*/M_tot per provenance logged (a slow drift of "about him" mass is visible on its own; CD3 O6); snapshots of slow parameters for undo and re-derivation.

### 9.3 Stability over weeks to months

- **Bounded state:** every act's felt mass is limited by its hazard; ledgers by capacity; H ≤ Σ‖push‖; clamps ≥ 0 and ≤ Σ_e H_e; holds > 0 (Π_max < β⁰); clocks ≤ θ_max; cascades ≤ 64 per tick; the moment meter bounds release rate.
- **What lasts, where:** temperament in the base and slow adapters; repertoire in the lexicon; how he answers her in ΔK_j; how he lands in her in ΔS_him; **what is unresolved between them, as mass in the ledger, with its provenance and about-tag** (state, not weights, so it survives restarts and a change of Claude model); what was held long enough, as absorbed shape.
- **Convergence:** a multi-timescale stochastic approximation tracking a chain-transitive set, not a point (his responses depend on her). Elastic consolidation over months is [OPEN] (§14, G10).

---

## 10. Outputs and the coupling to Claude (item 6)

### 10.1 Face, voice, timing

- **Face:** arbitration of released acts, target posture on ȳ(z^her, persona) (moved slowly by absorption), inertia with stiffness from held stress, tremor where held; trained in human reader space; the avatar's current mouth-smile read-back is a live mask (unrendered channels are still efference; the mask defines which treatments are perceptible). Face readouts never read H, N or λ_min directly.
- **Voice:** Kokoro prosody targets per phrase from the poise field plus logged draws; held stress on voice effectors stiffens pitch movement (a tighter voice). [OPEN] which targets Kokoro realises.
- **Timing:** no turn rule. Speech, yield, backchannel and laugh acts from the population on the joint floor hazards; onsets carry lotteries, including overlap probes. The timing hazard may read λ_min and margins (as C4 §6.3; CC2 O1's allowed route).
- **Reflexes:** startle, blink, orienting, visemes occupying the mouth (escrow).

### 10.2 Claude (K9)

**Claude gets:** the transcript; clock facts; **at most 3 verbatim lived snippets**, chosen by a recall transport whose demand is the top atoms' felt mass above hold [m̃_i − B_i]₊ (bond mass × P) plus resumable atoms near the thread, and whose supply is cached episodes with recall ledgers. What she holds, and is about to let slip, brings back the words of the moment it began. Snippets carry dates, no scores. No body report, no numbers, no state words.

**Drafts.** Claude writes K = 3 drafts under fixed settings. Each draft's first phrase becomes a speech act a^sp_d = F_sp(Enc(phrase), z^her, persona). Readiness ℓ_d = log Pr[release of a^sp_d within 2 s | state], by one batched rollout started as drafts stream in, or a distilled readiness head when the rollout would delay her. A draft that says the pending thing is readier (pending slips into its speech act); a draft whose speech act is clamped by held stress on the mouth is less ready. d ~ softmax(ℓ_d/T_d): ≤ log 3 nats per turn, propensity logged (a treatment). The unchosen drafts' first phrases deposit small "unsaid" atoms (C provenance).

**Downward:** the chosen draft's text sets her per-effector brake targets by the learned map (X7). Claude composes her only through what it has her say.

### 10.3 Fixed prompt note (for the operator's approval)

**None.** Fx1 adds no fixed text to Claude's prompt: no inner-note tag, no expect line, no aside format, no candor or hold field. Claude's prompt is the approved constant text, the transcript, the clock facts and up to three verbatim snippets.

**Generation settings** are fixed constants: max_tokens, temperature, top-p and stop sequences are the same for every call and never a function of the state. Length variety comes only from the three drafts written under the same settings, among which the core picks. The timing of Claude calls may be state-driven (end of utterance; a large release or slip), which changes when Claude processes, not what it reads.

---

## 11. Training spec (cloud GPUs) (item 7)

### 11.1 Data

All of Seamless Interaction: 4,065 h, 64,739 interactions, 4,284 people; each session with each participant as "her": about 8,130 her-hours, 2.93 × 10⁸ frames at 10 Hz. Per participant per frame: the live tracker's 52 blendshapes, head and gaze re-extracted from video (raw landmark mesh at 30 fps for stiffness and tremor), 8 prosody channels, VAD, floor, murmur, transcript with word times through a MiniLM-class encoder, VAP state from the causal turn model. No emotion or self-report annotation enters any loss. **One shared extraction** run near the data host, usable by any design: about $300–800 and one to two weeks, dominated by moving about 27 TB (CD2 X1).

### 11.2 Stages and losses

0. **Pre-checks on extracted features, before any model** (§14 G1, G2, G3, G6): hold-time scaling and re-entry; co-contraction above noise; breakthrough after a rival's offset; liveness context rates with surrogate replays. CPU on features: about $20–60.
1. **Act vocabulary and held branch** (D4 stage 1): VAE over 3 s windows of both participants, cycle and signature losses, per-channel noise floors, hindsight teacher for the held branch (KL(sg[q_hind] ‖ p_causal)), his short-time dynamics as encoder features (X21).
2. **Release pinning:** fitted act onsets from her own motion as self-labels; pins releases and cascades (co-onsets within a tick).
3. **Her own CRUST prior** (partner pathways off): ELBO of her motor stream with releases pinned; **point-process loss on her event times** under the act hazards (X31); clamps differentiable; randomised smoothing over draws for cascade structure (X19); up-weighted leakage, stiffness and tremor likelihood; escrow by her own visemes; 60 s TBPTT windows with state carried and per-tick checkpointing (X12).
4. **Partner pathways:** zero-initialised gated cross-attention and LoRA (rank 16): resonance with held-stress gain division, his mirror crust with shared weights, tonus streams him and ours, bond ledgers, the ledger, the kernels. Losses: full ELBO; 𝓛_mirror on his stream (played and held, hindsight-taught; his clamps and λ_min by the same law); 𝓛_turn; 𝓛_soma; dead-zoned 𝓛_N̂; residual penalty; **event-locked reweighting** around his expression changes (X26); 𝓛_IV with causal pseudo-instruments (ARX innovation with his stream masked after t; onset-timing residuals; exogenous interruptions); K₀ fitted on both graphs.
5. **Chained sessions** (V00's 195 repeat pairs, V02 familiar vs stranger): ledgers, bonds, tonus, familiarity, rest anchor carried across sessions with a simulated night (let-go pulse, absorption, merges); stretched gaps so healing, ledger holds and refill are exercised; outer loss: next-session prediction of her own stream; diagonal tonus by forward-mode traces. Innate slow constants calibrated in closed loop (T2's recipe), not differentiated.
6. **Robustness:** perception noise; his-stream substitution in 10 % of windows; Claude lead and lag; persona interpolation; echo leakage; live mask on her efference in half the windows.
7. **Claude channel without labels:** "say" is her own utterance; the draft-to-hold map regresses her inferred brake targets from her own upcoming words (X7).
8. **Readiness head distillation** (0.5 epoch-equivalent).
9. **Switch sweep** in closed loop on recorded and adversarial partners (inference only).

### 11.3 Architecture and compute

**Size:** about 20.6 M trainable parameters plus a frozen MiniLM-class encoder (22.7 M).

| Per her-frame, forward | MFLOP |
|---|---|
| E_φ on his window + one AbS step with held branch and dynamics features | 340 |
| Poise transformer (72 tokens × 3 layers, d = 256) + heads | 400 |
| His mirror crust (same weights) + decoder | 160 |
| Decoder for her acts, somatic maps, poise field | 135 |
| CRUST: pushes, held stress, marginal clamps (64 × 14 × 8), up to 8 cascade substeps, clocks, mass balance, Lanczos on ≤ 64 × 64, tonus 7 × 256, needs, pore pressure | 70 |
| Ledger transports (slips, discharge, answers, bonds, recall) | 3 |
| Posterior (amortised); hindsight teacher (training only) | 40 + 30 |
| **Total forward (training)** | **≈ 1.18 GFLOP** |

- Forward + backward + recompute ≈ 4.8 GFLOP per frame × 2.93 × 10⁸ ≈ 1.4 × 10¹⁸ FLOP per epoch. At 15–40 TFLOP/s effective on one H100 (CD2's figure): 10–26 H100-h per epoch. The cascade substeps add sequential depth; I budget +10 % for them.

| Stage | Epoch-equivalents | H100-h |
|---|---|---|
| 1 act vocabulary + teacher (≈ 4 M params) | 20 (small model) | 8–12 |
| 2 pinning | 1 | 1–2 |
| 3 own CRUST prior | 3 | 33–86 |
| 4 partner pathways | 5 | 55–143 |
| 5 chained sessions | ≈ 1.2 | 13–34 |
| 6–7 robustness, Claude channel | 1.5 | 17–43 |
| 8 readiness head | 0.5 | 5–13 |
| **Main run** | | **≈ 130–330 H100-h** |

**Cost.** At $2.69–3.99 per H100-h: **≈ $350–1,320 per main run** (≤ $2,000 with a 1.5× contingency for the sequential loop; an A100 at $1.39–1.79/h with ≈ 2.5× the hours costs about the same). Sweep after a choice: 10 configurations at 25 % of the data for 2 epochs ≈ 50–130 H100-h ≈ $135–520; the switch sweep is inference only (10–20 GPU-h). **Programme** with the shared extraction, pre-checks and two full reruns: **about $1.3–3.5 k**. Each figure assumes a fused kernel for the act recurrence that does not yet exist (CD2 X2); unfused, budget up to 3× for stages 3–5.

---

## 12. Inference spec (M1 Pro 16 GB; ≤ about 3 GB; real time) (item 8)

| Module | Params |
|---|---|
| Act encoder E_φ (4-layer transformer, d = 256), held head, dynamics features | 3.5 M |
| Decoder + signature heads | 0.7 M |
| Poise transformer (shared by her and his crusts) + heads | 3.0 M |
| Context projections, F_sp, z^we head, draft-to-hold map | 1.0 M |
| Tonus: 7 stream projections, shared gate | 1.0 M |
| Somatic map S + ΔS_him | 1.2 M |
| Kernels K₀, K₀^floor, ΔK, liveness rates | 0.6 M |
| N̂, readiness head, CRUST and ledger constants, inertia | 0.6 M |
| His voice front-end (50 Hz) | 6.0 M |
| Act lexicon (≤ 16,384 × 128) | 2.1 M |
| LoRA (fast + consolidated) | 0.9 M |
| **Core total** | **≈ 20.6 M** |
| Frozen MiniLM-class sentence encoder (event-driven) | 22.7 M |

**Memory:** weights ≈ 95 MB (fp16); fp64 masses and exit ledgers < 1 MB; RLS states ≈ 0.3 MB per person; snapshots ≈ 0.4 MB; snippet cache ≤ 50 MB; activations < 30 MB; on-device learning ≈ 60 MB. **Total under 0.45 GB.** Whole live stack ≈ 8.9 + 0.45 ≈ **9.4 GB**, under 12 GB.

**Per 100 ms tick:** about 1.05 GFLOP. Estimate under MLX with the AbS Jacobian, transports, the mirror crust, up to 8 cascade substeps (almost always 1–2) and the 64 × 64 Lanczos: **9–22 ms** (D4's 8–20 ms plus about 1–2 ms). Real time at 10 Hz. Events (≤ 1 Hz, background): batched draft rollout ≈ 100 ms or readiness head < 5 ms; MiniLM per draft; recall transport < 1 ms; per-turn adapter step 0.3–0.5 s; nightly replay, absorption and audit in minutes.

**Must be measured:** ms per tick and p95 jitter with the full stack, including cascade ticks; the perceptible first-stage strength per treatment class; overlap-probe acceptability (does an early start at a predicted turn end feel natural?); AEC and mask residual; gaze offset; which head and gaze channels render.

---

## 13. Evaluation (item 9; information for after a choice)

### 13.1 Published, as published (a floor)

Full-Duplex-Bench v1 and v1.5 on the live stack; VAP's event evaluation (shift/hold, shift prediction, backchannel prediction) on held-out Seamless with MaAI VAP as the floor; the listener-response protocols in notes/backchannel-and-listener-response.md.

### 13.2 Developmental and contingency protocols

Still face (bids repeat then fade; held-bid mass rises; reunion discharges); live–replay–live (supply stops within the X3 times; identified answers → 0 at once); contingency acceptance tests (autonomous partner, replay, 1 s delay probe, copier at 0.3–1 s, hidden common driver).

### 13.3 Continual learning and long horizons

GEM's ACC, BWT, FWT with sessions or days as tasks; De Lange's continual evaluation (min-ACC, WC-ACC, stability gap) at each simulated night; CLEAR's next-period score. V00 repeat pairs chained: next-session NLL; answered bids per minute across sessions; pending mass carried across boundaries; whether held, hurt and expected atoms resurface. V02 familiar versus stranger: ours share, holding cost, let-go rate.

### 13.4 Design-specific tests

1. **Conservation under adversarial supply** (looped laugh track, her mirrored face, copier, hyper-responsive and warm/cold partners): intake ≤ T8; pending ≤ T2; audits zero; no escalation over simulated weeks.
2. **Hold-time scaling and Omori re-entry with drive-dependent length** (T6): re-release sequences end sooner in more animated conversation.
3. **Breakthrough and the precursor** (T5): λ_min from the fitted crust falls before co-onsets of rival acts.
4. **Shadows:** after a large laugh, rival acts (frown, press) are less likely for a few seconds than matched controls.
5. **Escrow:** smiles displaced by speech appear at phrase ends more than chance.
6. **Held stress and response gain:** event-locked gain after his expression changes predicted by H beyond shape (G4).
7. **Grudge healing:** in chained V00 sessions, unresolved cold exchanges resurface less often but with larger releases as the gap grows; with deficit, they resurface more (pore pressure).
8. **CD1's five-part region protocol** (§6.2).
9. **Ablations** (§13.5); Δ_User on every partner pathway.

### 13.5 Ablations with predicted changes (Principle 5)

| Ablation | Predicted change |
|---|---|
| Clamp off (μ_c = 0; holds = floor + healing only) | brakes and rivals no longer hold; suppression shows as weak smiles; no breakthroughs, no snaps, λ_min uninformative |
| Healing off (b_h = b_L = 0) | no hold-time scaling; exponential re-entry; grudges neither quieten nor return larger |
| Pore pressure off | deficit only charges new acts; old business no longer returns in deficit; depth and duration of lack look alike |
| s_min = 0 (D4's χ = 1 reachable) | a fully answerable unanswered bid can circulate with no loss but let-go |
| Cascade substeps off (S_max = 1) | breakthroughs delayed by a tick per link; co-onsets of rivals vanish at 10 Hz |
| Moment meter off | heavier tails of cascade size in closed loop (G5) |
| Tags merged into provenance (D4's re-tagging) | per-provenance audits fail after rebuffs; "his" share inflates |
| CUSUM → leaky sum | replays fed for D4's times (X3) |
| Hurt on misfit (D4) | caring serious answers produce hurt atoms; pull rises after being comforted |
| Gates on inflow only (D4) | bond acts ring on for seconds after satiation |
| Expected atoms off | no lateness, no reunion build-up |
| Absorption off | long-held business only let go, never becomes shape; she does not change with him |

---

## 14. Item 10: what Fx1 cannot express, what is open, and the go/no-go checks

### 14.1 Cannot express

- **Feelings with no act to hold.** Every unit of mass sits at an act key or a ledger key in act space. Diffuse dread with no gesture lives only as tonus composition and low margins; the mood of a place has no carrier.
- **States without movement** beyond composition: calm and contentment are low mass, low H, fast let-go, high ours share.
- **Interoception beyond the motor body;** touch (the strongest satiator in the mouse work); breath as a need.
- **Triads.** One partner at a time.
- **Negative bond mass.** He cannot take away what was filled.
- **Effects of large, rare, unrandomised acts** beyond the kernel's 8 s reach.
- **Habituation of answers** (X16).
- **Language development:** words are Claude's; she shapes them by draft choice (≤ log 3 nats), timing, prosody and snippets.
- **The full face today:** most channels are efference behind the live mask, and held stress shows on the avatar mostly as mouth stiffness.

### 14.2 Open, each with a go/no-go check and its decision rule

| # | Open part | Check (when) | Decision rule, written now |
|---|---|---|---|
| G1 | Do human holds heal with log stillness, with power-law re-entry? | Seamless features, before training: listener laugh and smile onset amplitude against log(preceding stillness of that act), controls for turn phase and partner laugh size; re-release intervals, power law vs exponential (Vuong), on person-disjoint halves | **Go** if the slope is positive with 95 % CI excluding 0 in both halves and the power law wins in both. **No-go:** b_h = b_L = 0; clocks kept for analysis only; the rest of the design unchanged |
| G2 | Is co-contraction visible above tracker noise? | Seamless: frames with smile and lip press both active vs either alone, landmark stiffness and tremor above per-channel noise floors | **Go** if the both-active excess exceeds 2× the noise-floor SD in ≥ 60 % of people. **No-go:** held stress keeps its role in her dynamics, is dropped from reading him (mirror crust reads shape only) |
| G3 | Breakthroughs: does a rival's offset release the held act? | Seamless: smile onset within 0.5 s of lip-press or brow-lowerer offset, vs a time-shuffled baseline | **Go** if the ratio ≥ 1.5 with CI excluding 1. **No-go:** μ_c fixed to its floor for rival pairs (own brake keeps its clamp); snaps reported but not trained |
| G4 | Does held stress carry response gain? | After stage 3: event-locked response gain to his expression changes, H vs a shape-only ablation of matched size | **Go** if held-out NLL improves by ≥ 1 % on event windows. **No-go:** H enters only rest cost and tremor |
| G5 | Cascade sizes in closed loop | After stage 4, on recorded partners | **Go** if ticks with ≥ 8 simultaneous releases < 0.1 % and no session has > 20 % of mass released in one cascade. **No-go:** raise κ_M until met, then re-run G4 |
| G6 | Liveness rates | Before training: per-context p_live and p_ind on Seamless onsets, with surrogate replays (another session of the same partner) | **Go** if the combined rate ≥ 0.5 nats/min at ≤ 1 overlap probe/min (median rejection ≤ 6 min from +4). **No-go:** default `live.mode = floored` and tell the operator a replay of a known partner feeds at half rate |
| G7 | Healthy pending mass | Closed loop over simulated weeks; then living, nightly | **Go** if sated median M*/M_tot ∈ [0.25, 0.6] and under full deficit ≤ 0.9. **No-go:** recalibrate γ_go⁰, κ_dep, b_L |
| G8 | Interruption detector precision | Seamless with VAD and transcript topic shifts | **Go** if precision ≥ 0.7 at recall ≥ 0.5. **No-go:** `resume = off` |
| G9 | Release pinning | Stage 2: fitted onsets vs manual onsets on a 1 % slice | **Go** if F1 ≥ 0.7 at ± 150 ms. **No-go:** budget the upper cost bound and train with soft pins |
| G10 | Elastic consolidation over months | GEM and De Lange metrics over chained V00 nights, then living | **Go** if BWT ≥ −0.02 nats/frame over 30 simulated nights with no stability-gap dip > 2× the nightly change. **No-go:** halve adapter step sizes, raise the anchor weight |
| G11 | Cold-evidence threshold | Seamless warm sessions (high mutual smiling) | **Go** if hurt atoms per answered bid < 2 % there. **No-go:** raise θ_cold |
| G12 | Overlap probes feel natural | Live, first week, operator report and floor-collision count | **Go** if overlaps from probes are not judged intrusive and collisions < 1 per 5 min. **No-go:** probes at 0.2/min; accept slower liveness (state the times) |

### 14.3 Further open parts, stated

- Constants of the clamp and healing laws (μ_c, b_h, θ₀, D_c, b_L, θ_L) are borrowed in form from friction; only G1–G3 test them on people.
- The pseudo-instruments' bias on Seamless sets K₀ and the liveness rates with unmeasured error.
- Kokoro's prosody range; gaze offset; AEC residual; which channels render.
- Identity of j from the session (single operator).
- Seamless tests little of the slow parts: days-long pending business, grudge healing, expected atoms, absorption, set-point and juvenile switches are tested by living.
- The switches of §8.4 are the operator's; defaults are placeholders to run.
- **Fallback (§7(j)):** if Fx1 fails in training, D4 is its fallback (every Fx1 change is switchable back except conservation and the caps s_min, w_max), then B4, then F4.

---

**Sources used.** Round-F and round-E 00-brief.md; problem-internal-state-v2.md; problem-internal-state.md; brief.md; constraints.md; round-A/00-designer-brief.md; round-B/00-brief.md §3; report.md reports 24 (§7), 25 and 26. Parents in full: round-D/D4-held-acts-ledgers.md with critic-CD1, CD2, CD3 (D4 sections and shared findings); round-C/C4-prestress.md with critic-CC2 and critic-CC5 (C4 sections and shared findings); round-C/C5-fault-mechanics.md with critic-CC3 and critic-CC4 (C5 sections). Notes as cited by the parents (gpu-cost-and-mac-inference-2026, meta-2025-seamless-interaction, SYNTHESIS ingredients 12, 15, 17, 21, 23).

From memory, unchecked here [mem]: Dieterich 1979, 1994 and Ruina 1983 (rate-and-state friction, aging law, seismicity-rate response); King, Stein and Lin 1994 (Coulomb stress transfer and shadows); Olami, Feder and Christensen 1992 (the threshold lattice used in the scratch check); Pellegrino and Calladine 1986 (self-stress and mechanisms); Page 1954 (CUSUM); Atkinson and Birch 1970 (dynamics of action); Gross, Butler et al. (costs of suppression); Gottman (bids).
