# L4: The Folded Body, third form. A state built on the Crease Step, with the answer measure de-confounded, the bond made satiable at every setting, and the fold core taken further

*IS-v2 round L, designer of L4. Parent: H5 (candidates/is-v2-round-H/H5-folded-body.md). Its critics: CH2 (machine learning, training, the Mac, months of living) and CH4 (novelty and principles). Written 2026-12-01.*

*Binding sources:*
- *round-L/00-brief.md, which carries round K's, I's, H's and E's binding items;*
- *round-E/pre-s7-fixes.md, including its addendum (the shared answer set);*
- *the shared findings of rounds C–H in candidates.md, and Report 30;*
- *problem-internal-state-v2.md (all decisions); brief.md Principles; constraints.md as annotated;*
- *round-A/00-designer-brief.md (ten items, Addendum 2) and 00-primitive-addendum.md (§0 first).*

*Citations.*
- *Repository notes are named by file (research/mechanism/notes/ unless another folder is given).*
- *Works not held as notes are marked [mem] and must be checked before they are relied on.*
- *"[l4:x]" marks a numpy check I ran for this file in /tmp/claude-0/-home-user-affect/66fc132b-d639-5649-8220-f16715d5f728/scratchpad/l4/ (outside the repository). §C lists the scripts so a critic can rerun them.*
- *"[h5:x]" marks H5's own checks, carried over where I did not rerun them.*

*Map to the ten required items:*

| Item | Where |
|---|---|
| 1. state | §1 |
| 2. regions | §2 (the fold core over time), §3 |
| 3. reading him | §4 |
| 4. needs | §5 |
| 5. learning by living | §6 |
| 6. outputs and Claude | §7 (§7.3 fixed generation settings; §7.5 fixed prompt note) |
| 7. GPU training | §8 |
| 8. the M1 | §9 |
| 9. evaluation | §10 |
| 10. go/no-go checks, switches, what it cannot express | §11 |

---

## A. What changed from H5, in one list

1. **The answer measure is de-confounded.** Her acts are no longer the regressor. The regressor is each snap's **residual**, z = σ′ − p: the realised flip minus its probability, both known at the tick.
   - I reproduce CH2's confound [l4:l1]. With a true effect of zero, regressing on her snaps gives +0.63 / +0.37 / +0.13 at lags 5 / 10 / 20 ticks. The residual gives −0.009 / −0.003 / +0.006 (s.e. 0.007).
   - With a true effect of 0.3 at lag 10, the residual recovers 0.311 (s.e. 0.007). Regressing on snaps gives 0.960; regressing on the raw draws gives −0.161, attenuated and of the wrong sign.
   - The residual feeds the answer kernel K_j, liveness, s_ans's answer set, cold attribution and the co-regulation loop (§5.5).
   - Its power is the layer's own **informative mass** Σ p(1 − p). G9 measures that before the main run, with H1's dithers as the fallback.
2. **The draws are recomputed, not logged.** A counter-based generator (Philox) and one key per session replace 3.5 GB per hour of logs (CH2 O2).
3. **Precision is fixed.** Rates and fluxes use −expm1 and are carried as logs. Occupancy is carried as a **log-odds** in fp32 with a log-sum-exp update. The saddle-node jump is blended in training only [l4:l2, l2d]:
   - in fp32, 1 − exp(−x) is exactly 0 at a deep crease (rΔt = 3.0·10⁻¹⁰), and a naive fp32 occupancy stays exactly 1 for ever;
   - the log-odds carrier is within 9·10⁻⁷ of fp64 on (1 − q) over a 150-tick chunk, and within 4·10⁻⁷ over 10⁴ ticks.
4. **The still face no longer speeds the bond's leak** (CH4 O1, his repair b). The leak escapement is a function of the clock and of n only, so **no behaviour of his can raise long-run intake** (Prop. 5.5).
   - [l4:l4], alternating still face: 1.119× the intake of a steadily warm partner with the escapement, 1.000× without it.
   - The still face now acts by withholding contact intake, by the unanswered-bid column, and by cold folds that pin.
5. **The pin is bounded.** A hurt now pins the bond chain through its own **pin crease**, whose bias ages on an innate clock. The pin therefore opens deterministically at the latest T_max after the hurt (default 14 days), or at once on repair. The grievance fold itself stays.
   - "I still hold it against you" separates from "I can't take you in" (CH4's gap fill).
   - The longest pin is stated: T_max after the last hurt.
6. **Contact intake: the bond is satiable at every s_ans and without smiles.** A present, live, attentive partner who is not cold, and who is not leaving a bid of hers hanging, feeds the bond at a contact rate c_j. This rate is outside the answer set.
   - [l4:l4]: a calm, unsmiling, attentive partner satiates her from 32 quanta in 1.8 h of company. With contact off, never.
   - At s_ans = 0 against a partner whose warmth is all answers: 1.8 h, against never in H5.
7. **The need is an overlay; nothing stored carries it** (round-K binding; CH1's rule). Three parts:
   - Her own face and voice enter the lattice through an **efference copy** that subtracts the seek readout.
   - Seek loads on the utterance sheets are evaluated for scoring only and never written.
   - What she sought while in need goes into a **longing sheet**, which is written and read only through the gate [n − δ]₊. Wanting still has a memory, and it is exactly silent at satiation.
8. **Hurt is a provenance, not a crease class** (CH4 O5). **Bids are learned** from a frozen population answer-expectancy head that his history cannot lower (CH4 O6), so repeated rejection does not count less.
9. **The fold core goes further** (§2). New in this version:
   - five ways a fold opens, each sending its payload to a different place;
   - **working through against covering over**: warmth can open a pile, or bury it under a consolation fold, decided by two competing hazards;
   - grievance as a **ply column**, so repair is a dose (CH1 Z4);
   - **defusing by reminding**: content fades by the count of calm remindings, not by time;
   - **letting go** as release into replay, and as the pin's ageing.
10. **What the fold mechanism adds is stated honestly** (CH4 O2, O3).
    - For the needs, the chain is an integer register realised in creases. The register switch (j) gives the same Props. 5.1–5.5.
    - The lever is a gated depth gain, ρ = exp(2 artanh(2r sin θ̄/a)), whose odd function is fixed by geometry.
    - The claims rest on the covering partial order, the learned counting columns, closed-form holds and the layer's own randomness as its instrument (§0.6).
11. **CH2's gate refinements are in:**
    - hold-time ratio from closed form, with a Kaplan–Meier cross-check (O6);
    - cross-session repeat-pair count in G0 (O7);
    - model-free re-entry order on the 1 % slice, plus a synthetic nested-repair test against masked attention, both before the main run (O8; CH4's next step);
    - a time-shuffled need arm (Y2);
    - the floor extended to deep layer maps as a G2 arm (O4);
    - cached pre-aging (O5).
12. **One correction to H5's own checks** [l4:l3, l3b]. The two-phase chain reproduces: 300/300 random sequences exact, the up band 0.5–1.2 exact, 0.4–0.45 failing. But the **smallest barrier met is 0.066** (a = 1 units, transient, during an up pulse of amplitude 1.2), not "≥ 0.10".
    - The resting barrier is 0.371, giving 1.3·10⁻³³ s⁻¹ per crease, as H5 said.
    - The transient costs ≤ 1.4·10⁻⁶ error per up quantum at the band edge. Prop. 2.2 is restated with it.

---

## B. Numbered responses to every objection

"Change" means the design is changed; "keep" gives the reason the original stays.

### B.1 CH2 (machine learning, training, the Mac, months of living)

| # | CH2 | Objection | Response |
|---|---|---|---|
| R1 | O1 | The answer kernel, regressed on her snaps, reads his influence on her as hers on him; liveness on raw draws is valid but weak | **Change; reproduced** [l4:l1]. Regressor z_{i,t} = σ′_{i,t} − p_{i,t} for the kernel, liveness, cold attribution and co-regulation (§5.5). The estimated kernel is then applied to her **actual** snaps to attribute answers: z identifies the causal effect of a snap, and the effect applies to the snap. Raw ξ has relative efficiency 3p(1 − p) ≤ 0.75 against z (derivation §5.5); at a deep or saddle-node crease both are uninformative. G9 measures the informative mass before the main run; its rule adds H1's dithers |
| R2 | O2 | Logging every draw costs 3.5 GB/h | **Change.** ξ_{i,t} = Philox(key_session, i, t); one 128-bit key per session. Every draw is recomputable for the instrument, nights and deletion |
| R3 | O3a | fp32 underflow: 1 − e^{−x} = 0; q within 6·10⁻⁸ of 1 stored as 1 | **Change; reproduced** [l4:l2]. u = −expm1(−r⁺Δt), d = −expm1(−r⁻Δt), with log u formed directly as log Δt + log ν − ΔE/T when rΔt < 10⁻⁴. Occupancy carried as ℓ = logit q with the log-sum-exp update of §0.4. Check [l4:l2d]: relative error on (1 − q) 9·10⁻⁷ at 150 ticks, 4·10⁻⁷ at 10⁴, 4·10⁻⁴ at 10⁵. Training chunks are 150 ticks; long gaps use the closed form. Unit tests in G1(v) |
| R4 | O3b | The rate jumps at the saddle-node (u 0.283 → 0.993) | **Change; reproduced** [l4:l2]. Training rate r = ν e^{−ΔE⁺/T} + ν_c sigmoid((F − F_c)/w_c), w_c = 0.02 F_c, with ΔE⁺ = 0 beyond F_c. Continuous: u = 0.941 on both sides at F_c. The hard rule stays at inference, where exact zero needs it. The mismatch is covered by G1(iii) |
| R5 | O4 | The local floor does not reach the maps that feed deep layers | **Change, as a G2 arm.** The floor term is extended to A_{s,ℓ} (ℓ ≥ 3), scaled by 1/W, and only through creases whose margin is within κ_b T₀ of a transition. Kept only if it lowers held-out L_self by ≥ 0.002 nats per frame |
| R6 | O5 / Y1 | Pre-aged starts cost about +1.6× | **Change.** One aged lattice per participant and seat, cached and refreshed every second epoch: about +0.15–0.35× (§8.3). Staleness is absorbed by the frozen standardisation of deep reads; G14 monitors it live |
| R7 | O6 | G1(ii) measures a censored dwell | **Change.** (ii) is computed from closed-form hold times ν⁻¹exp(ΔE/T₀) at each crease's median training load, with a Kaplan–Meier cross-check on observed dwells. Same thresholds |
| R8 | O7 | Gap-skipping teaches content carry-over, not hold time | **Accepted; G0 extended.** G0 counts cross-session repeat pairs with face features and their gap distribution. Rule: fewer than 100 pairs with a gap ≥ 1 day → layers 3–6 barrier priors become temperament boxes, and I say that gap-skipping trains carry-over, not hold time |
| R9 | O8 | G4 and G5 come after the main run | **Change, in part.** G1c: the model-free re-entry-order test on the 1 % slice's held-out pairs. G1b: a synthetic nested-repair task, the covering layer against recency-masked attention and a neural stack (CH4's next step). Both run before the main run, with rules. G4's model half still needs the trained lattice, and I say so |
| R10 | O9 / Y2 | Need maps cannot be identified on Seamless | **Change.** Session-time and turn-count inputs go to the need-free path. G1(iv) adds the time-shuffled need arm. Rule: below 0.002 nats per frame (CI excluding 0), the seek readout couplings are frozen at a small innate prior, and needs act on behaviour by innate form only until living teaches more. The night never trains them (§6.2) |
| R11 | Y3 | K9 table | **Keep**; H5 was exact on every row. Answers are counted from 0 s cross-channel |
| R12 | cannot express | Learned hold times beyond the hour; what no former segments; graded mood; order across unrelated content; uncertainty about counts | **Partly changed.** "Nearly the third time" now has a carrier, the margin of the next crease of a learned column (§2.6). Uncertainty about whether an event counted is still not expressible: a former decides. The rest is kept and listed in §11.4 |
| R13 | cost | Main run $70–190 with caching; programme $650–1,800 | **Accepted and recosted** with this round's gates: programme $610–1,600 fused (§8.4) |

### B.2 CH4 (novelty and principles)

| # | CH4 | Objection | Response |
|---|---|---|---|
| R14 | O1 | The still-face escapement raises long-run intake | **Removed** (repair b). The bond escapement depends only on the clock and on n (§5.1). Prop. 5.5: long-run intake ≤ 1/τ_leak(0) under any behaviour of his. [l4:l4], my parameters: escapement on 1.119×, off 1.000×. The sign reproduces CH4's toy (1.60× with his). The still face acts through §5.6 instead |
| R15 | O2 | For the needs, the chain is an integer register | **Stated** (§0.6, §5.1). Props. 5.1–5.5 are register properties. Creases add uniform hardware and let the pin be the same covering gate as memory order; nothing behavioural. G5 now compares learned counting columns against a **register-plus-attention** baseline, not a leaky integrator |
| R16 | O3 | The lever is a gated depth gain | **Stated.** ρ(θ̄) = exp(2 artanh(2r sin θ̄/a)), an identity. What the rotor chain adds is that geometry fixes the odd function (no free choice). G7 decides whether the lever moves at all |
| R17 | O4 / gap fill | A pinned hurt can leave bond-j unsatiable with no time limit | **Change** (§5.6). The pin lives in its own pin crease, with an ageing bias b_π(t) = b_π0 − η_age(t − t_h), so it opens deterministically at T_max = (b_π0 + F_c)/η_age (default 14 d, box 2–30 d), on repair at once, or earlier by its own hazard. Satiation from any deficit is bounded (Prop. 5.4). [l4:l4]: a never-repaired hurt holds the deficit at its hurt level for exactly 14 days, then the bond satiates within the day |
| R18 | O5 | "Hurt" is a named crease class | **Change.** Cold evidence loads ordinary person-sheet creases keyed by the bid's content. The fold records provenance group "cold answer to her bid", and only the pin-crease rule reads that group. No crease class is named hurt. The aversive and relief **display** creases remain innate display seeds |
| R19 | O6 | Bids are a hand-written list | **Change.** Bid weight b_a = [P̂₀(answer within 30 s ∣ act, context) − P̄₀]₊ from a frozen population head trained on Seamless. The weights are integrated by the bid former; a unit of unanswered bid weight is one count. The head is not adapted per person, so a history of rejection by j cannot lower what counts as a bid (round-G finding: repeated rejection must not hurt less) |
| R20 | O7 / §0.1 | "Whatever s_ans" is false at 0 | **Corrected.** With contact intake, satiation holds at every s_ans ∈ [0, 1] (Prop. 5.4; [l4:l4]: 1.8 h at s_ans = 0 against an all-answer partner). The §11.3 table states the endpoint and the ablation "contact off", which restores CH4's unsatiable case |
| R21 | cannot express | "Hold it against" without "can't take in"; order across unrelated content; graded release | **First and third changed:** the ageing pin; the ply column as a dose (§2.3). The second is kept by design (§11.4) |
| R22 | next step | Test the covering order alone on a synthetic task | **Adopted** as G1b, with a rule |

### B.3 Shared findings binding in round L

| # | Finding (source) | Response |
|---|---|---|
| R23 | No loss term on a sated need's zero target (round H; Report 30 correction 1) | The seek readout terms are W(θ_seek − θ⁰), exactly 0 at γ = 0. Seek and longing couplings are trained only on Seamless and frozen thereafter; no night or online adapter receives them, and no loss contains them (§6.2) |
| R24 | s_ans = 0 must not make the bond unsatiable (CH4) | = R20 |
| R25 | Contact satiation must not require smiling (CH1, CH4) | Contact intake (§5.4). Switch (g)'s default reads non-cold attentive presence and her own relief display; a calm, unsmiling partner satiates |
| R26 | A still face must not raise long-run intake (CH4) | = R14 |
| R27 | Nothing stored in core memory may carry the need (CH1, CH3) | The overlay (§5.3): efference copy; seek loads on the utterance sheets scoring-only; the longing sheet gated on both write and read. One bounded residual route is stated: which of four drafts was spoken (≤ log 4 nats per turn while n > δ, 0 when sated). The spoken words are then a world event, like his reply. Switch "own words out of storage while seeking" (default off) closes it |
| R28 | Exactly three snippets, never "up to" (rounds E, G) | §7.4: exactly three once three spans exist; filled by recognition |
| R29 | Echo exclusion from the first day, not once learned (round G) | The echo is a **hard mask**: his channel c is zeroed for intake for 1.5 s after each of her acts on channel c. No estimate is involved, so it holds on day one. The learned kernel is used only for answers |
| R30 | Exact zero checked literally, including terms that carry the bond state in context (round I) | G11 is bitwise (§11.1): two replays that differ only in need levels inside the dead zone give identical outputs, snippets, drafts and stored state outside the chain and longing sheets. Past words in the transcript are history and are named (R27) |
| R31 | No hand-written draft penalties or behaviour floors (round G) | None. Drafts are scored by her lattice's likelihood. Reflexes act on the body |
| R32 | Coldness as hurt only when it answers her bid; attending-not-answering is negative evidence; rejection sensitivity's sign; load sharing by quality (rounds E, F) | Kept from H5 (§5.6, §5.7), now on the residual instrument |
| R33 | Rejection sensitivity is a trait (CH1 Z2) | **Change** (§5.6). Cold-provenance person folds also load, through key overlap, a body-layer-3–4 cold-answer column. Its creep shifts thresholds for every person's cold-keyed creases a little, so a new partner inherits part of her expectation |
| R34 | Expected and unexpected separations differ (CH1 Z3) | A goodbye changes nothing in the leak. Only an **overdue** arrival, against j's learned day-cycle column (§7(f)), issues pulses into an overdue column, and only while n_j > δ_j |
| R35 | Repair is a dose (CH1 Z4) | The ply column (§2.3). One warm repair in the matter opens the shallowest folded ply; deep plies persist, so negative carry-over survives reunion while positive affect returns |
| R36 | Escalation, not only damping (CH1 Z5) | §4.4. The linear loop gain stays < 0.8, but snaps are thresholded, so a joint avalanche through mirror and contagion can escalate while small deviations damp. G13 tests both signs |
| R37 | Pre-aging costs; need maps unlearnable; answer floors (CH2 Y1–Y3) | = R6, R10, R11 |
| R38 | Shared MediaPipe reader; absolute units; pre-aged reads; central properties before the main run; no attachment switches (rounds E, F) | Kept from H5. G0, G1, G1b, G1c, G2, G3, G9-power, G10 and G15 now run before the main run |

### B.4 Grafts, each with what it earns

| Graft | From | Where | What it earns |
|---|---|---|---|
| Snap-residual instrument | CH2 O1 | §5.5 | An unconfounded answer kernel from the layer's own randomness |
| Counter-based random draws | CH2 O2 | §0.3 (iv) | Zero logging; exact re-derivation |
| Fixed-amplitude dithers on two output controls (fallback) | H1 via CH2 | §5.5, G9 | An instrument where the layer's informative mass is too small |
| Contact intake from non-cold attentive presence | CH4's repair for H6 | §5.4 | Satiation without smiles, and at s_ans = 0 |
| Efference copy / memoryless overlay | CH1's rule (round H) | §5.3 | Nothing stored carries the need |
| Ageing pin | CH4's gap fill | §5.6 | A bounded pin; grievance kept apart from intake |
| Synthetic nested-repair test | CH2, CH4 | G1b | The covering claim tested alone before money goes into the main run |

The round-L brief names Kx3 (folded vortices) as a possible graft. When I wrote this file the round-K folder held only its brief, so nothing is taken from it. H3's debt is not needed, because the escapement is removed rather than debt-financed.

---

## C. Checks run for this file

Scripts in /tmp/claude-0/-home-user-affect/66fc132b-d639-5649-8220-f16715d5f728/scratchpad/l4/. Units: a = 1, T₀ = 0.012, ν = 5 s⁻¹, Δt = 1/15 s unless stated.

| Script | What | Result |
|---|---|---|
| l1_instrument.py | His signal AR(1) (φ = 0.9); her snap hazard sigmoid(−3 + 1.5 y_{t−1}); innovations from an imperfect mirror (φ̂ = 0.6); 4·10⁵ ticks; true effect 0 or 0.3 at lag 10 | Effect 0: snaps +0.626 / +0.374 / +0.132 at lags 5 / 10 / 20; residual −0.009 / −0.003 / +0.006; raw ξ +0.010 / +0.008 / −0.003 (s.e. 0.005–0.007). Effect 0.3: snaps 0.933 / 0.960 / 0.575; **residual 0.007 / 0.311 / 0.037**; raw ξ −0.005 / −0.161 / −0.018 |
| l2_precision.py | fp32 underflow; naive occupancy; saddle-node jump and blend | a = 1: rΔt = 2.99·10⁻¹⁰, fp32 1 − e^{−x} = 0, −expm1 = 2.99·10⁻¹⁰; a = 1.2: 4.63·10⁻¹². Naive fp32 q stays exactly 1 (true 1 − q: 3.0·10⁻⁴ at 10⁶ ticks, 2.9·10⁻² at 77 days). Hard rule: u 0.283 → 0.993 at F_c; blend 0.941 on both sides |
| l2b/l2c_pair.py | Complement pair (q, 1 − q) in fp32 over 10⁶ ticks | relative error 4.2·10⁻³ (not adopted; log-odds is better) |
| l2d_logit.py | Log-odds carrier, fp32, log-sum-exp update, vs fp64 closed form | relative error on 1 − q: 9.0·10⁻⁷ (150 ticks), 4.1·10⁻⁷ (10⁴), 4.2·10⁻⁴ (10⁵) |
| l3_chain.py | H5's two-phase chain table, sampled at T_eff = T₀/2.5, 16 quanta | 300/300 random 40-quantum sequences exact; up amplitude 0.4, 0.45: 0/50; 0.5, 0.8, 1.2, 1.3: 50/50; 1.4: 49/50 |
| l3b_where.py | Smallest barrier of any crease that must not move, per phase | rest (even) 0.371 → 1.3·10⁻³³ s⁻¹; rest (odd, transient) 0.148; U at A = 0.5: 0.104; **U at A = 1.2: 0.066 → 5.0·10⁻⁶ s⁻¹ for 0.27 s**; D1 0.157; D2 0.163 |
| l3c_mid.py | Smallest barrier during U at amplitudes 0.6–1.0 | 0.148 / 0.197 / **0.250** / 0.196 / 0.148 at 0.6 / 0.7 / 0.8 / 0.9 / 1.0 |
| l4_bond.py | Bond-j at register level (the chain is exact), minute steps, 60 days, 3 h together a day, leak 1.875 h per quantum, former cap 64/h, δ = 3 | Steady warm 13.13 quanta/day. Alternating still face: escapement on **1.119×**, off **1.000×**. Calm unsmiling attentive partner: contact 0 → never sated; 8/h → 66 % of present time sated, first after 26 h; 16/h → 82 %, first after 1.8 h. All-answer partner at s_ans = 0: never without contact, 1.8 h with it. Pinned hurt never repaired, T_max 14 d: arrival deficit held at 23–24 for 14 days, then back to 11–12 |

Not rerun, carried with H5's marks: the LP (slack 0.062) [h5:c3]; covering-gate order (0/2,000 violations) [h5:c456]; the gradient comparison (exact gradient plus local floor 3/3 starts; T_b rate 1/3) [h5:c1h]; the rotor null vector [h5:c7].

---

## 0. The operation: the Crease Step (version 3)

### 0.1 The picture

A creased sheet has two resting shapes with a hump of bending energy between them. Mechanical metamaterials build lattices of such cells and find that they:
- **snap** (a saddle-node at a critical load; below it, thermally activated hops whose rate falls exponentially with the barrier);
- **count** when coupled one way in two kinds (Bense and van Hecke 2021; Kwakernaak and van Hecke 2023; Keim et al. 2019 [mem]);
- **stack** when folded flat, so that a later fold over an earlier one must open first (Bern and Hayes 1996 [mem]);
- carry deformation through **polarised soft modes** whose direction is set by geometry (Kane and Lubensky 2014 [mem]);
- **learn by being driven** (directed aging: Pashine et al. 2019 [mem]).

The Crease Step makes these one differentiable layer. Its outputs:
- which cells are folded, and how near each is to snapping;
- which snapped, and **how much of that snap was chance** (new: the residual);
- what content was folded in or released, and how many plies hold a fold;
- which load group carried a fold over its barrier;
- which way each sheet is soft.

### 0.2 Signature (one tick Δt)

A Crease layer owns N creases in S sheets. A sheet has D layers of W creases: layer 0 is the outer edge, where external loads enter. Columns come in P plies.

| Quantity | Shape | Meaning |
|---|---|---|
| **inputs** | | |
| x_t | d_x | input features |
| v_t | S × d_v | payload offered to each sheet |
| g_t^in | S × W | loads at each sheet's inner edge |
| γ_t | N | host-written loads (only into seek and longing creases, §5.3) |
| key_session | 128 bit | counter-based random key |
| **state** | | |
| ℓ (training) / σ (inference) | N | log-odds of fold occupancy / fold bit |
| M | N × d_v | payload mass |
| Λ | N × k_c (sparse) | covering: Λ_ji > 0 means i lies on folded j |
| π_i | N × 5 | provenance (five groups, §0.3 vii) |
| t_i | N | fold time (pointer into transcript and feature log) |
| **parameters** | | |
| a_i > 0, b_i, k_i | N, N, N × d_k | barrier scale, bias, key |
| J | sparse N × N | non-reciprocal coupling; zero on chain, seek and longing creases |
| A_{s,ℓ}, B_{s,ℓ} | W × W | inward and outward layer maps |
| θ_max, r/a, h_s | per sheet | lever geometry |
| W_x, ω, τ_o, ν, P_max, κ_rem, β_r, c₀, τ_r | | load map, overlap threshold and width, attempt rate, load ceiling, reminding constants |
| T | 1 | temperature (annealed in training; fixed at deployment) |
| **outputs** | | |
| σ′, u, d | N | new pattern; fold and unfold flux |
| **z** | N | **snap residual σ′ − p** (inference) |
| μ | N | margin (barrier toward the other state, in units of T) |
| θ | N | continuous shape in the current well |
| R | S × d_v | payload released by unfolding, with its provenance |
| e, ρ, n^ply | S, S, S × W/P | dissipated energy, lever gain, plies folded per column |

### 0.3 Equations

**(i) Unit cell.** Unchanged, and confirmed by CF3.

  U_i(θ; F) = (a_i/4)(θ² − 1)² − Fθ,  F_c,i = 2a_i/(3√3);
  θ_k = (2/√3) cos((1/3) arccos(F/F_c) − 2πk/3), sorted θ_lo < θ_sd < θ_hi;
  ΔE⁺ = U(θ_sd) − U(θ_lo), ΔE⁻ = U(θ_sd) − U(θ_hi); ∂ΔE⁺/∂F = θ_lo − θ_sd, ∂ΔE⁻/∂F = θ_hi − θ_sd;
  ΔE(F; a) = a·ΔE(F/a; 1).

**(ii) Loads.**

  F_i = λ_i + b_i + Σ_j J_ij m_j + γ_i + κ_rem ℓ^rem_i,  m_j = 2σ_j − 1;
  λ⁰_s = P_max tanh(K_s W_x x_t/√d_k), passed inward by (iii).

**(iii) The lever.** As H5, now stated for what it is:

  θ̄_s = θ_max,s ⟨h_s, θ_{H(s)}⟩,
  ρ_s = (a + 2r sin θ̄_s)/(a − 2r sin θ̄_s) = exp(2 artanh(2r sin θ̄_s/a)),
  λ^ℓ_s = P_max tanh(ρ_s^ℓ A_{s,ℓ} λ⁰_s + ρ_s^{−(D−1−ℓ)} B_{s,ℓ} g^in_s).

It is a depth gain whose exponent is an odd function of a gate (the hinge shape). The rotor chain fixes that function by geometry and makes the flip at zero tilt the hinge creases' snap.

**(iv) Snapping and the residual.** Rates:

  r_i⁺ = ν exp(−ΔE⁺_i/T) G_i⁺, r_i⁻ = ν exp(−ΔE⁻_i/T) G_i⁻;
  p_i = −expm1(−r_iΔt) toward the other state.

At inference:
- if F_i ≥ F_c,i, then σ′_i = 1 and p_i = 1;
- if F_i ≤ −F_c,i, then σ′_i = 0 and p_i = 1;
- otherwise σ_i flips iff ξ_{i,t} < p_i, with ξ_{i,t} = Philox(key_session, i, t).

The **residual**

  z_{i,t} = 1[flip] − p_{i,t}

is mean-zero given everything before the tick, and independent of every past signal. It is the part of her act that was chance, and it is the instrument for everything she wants to learn about what he does *because of her* (§5.5). Beyond the saddle-node, z = 0: a forced snap tells nothing.

**(v) Covering, as a hazard gate.** Unchanged. When crease i folds onto folded crease j of the same sheet with overlapping keys:

  Λ_ji ← Λ_ji + u_i O_ij q_j (written only if u_i > u_min = 0.05 in training),
  O_ij = sigmoid((⟨k_i, k_j⟩/√d_k − ω)/τ_o),  G_j⁻ = Π_{i∈cov(j)} (1 − Λ_ji).

At inference Λ_ji = 1[O_ij > ½], so a covered crease cannot open, whatever its load. A crease's column of Λ is cleared when it unfolds. **New:** the pin crease of a hurt (§5.6) may cover the top quantum of a bond-j chain. That is the only covering allowed onto a chain.

**(vi) Payload mass.** Unchanged.

  M_i′ = M_i + u_i v − d_i sg(M_i/max(q_i, q_min)),  R_s = Σ_{i∈s} d_i sg(M_i/max(q_i, q_min)).

**(vii) Provenance, five groups.** At the tick a crease snaps, π_i ← onehot(argmax_g |F_i^{(g)}|) over five load groups:
1. her own drive (body loads, her own need-free channels);
2. his mirrored loads (§4.3);
3. a cold answer to her bid (§5.6);
4. an unanswered bid (§5.6);
5. released payload and reminding.

In training the onehot is a softmax of |F^{(g)}|/τ_π. **H5's group "a need's seek creases" is gone:** under the overlay (§5.3) no need load reaches a crease that can hold anything. Provenance says where a fold's push came from, never what the fold is.

**(viii) Two-phase counting chains.** H5's table stands, and I reproduced it [l4:l3]. Each operation is a fixed sequence of 4-tick phases:
- **up:** U, then rest;
- **down:** D1, then D2, then rest.

Chain creases use a_c = 2.5. The resting barrier is 0.371 (1.3·10⁻³³ s⁻¹ per crease). The smallest transient barrier is 0.066, during U at amplitude 1.2 [l4:l3b], costing ≤ 1.4·10⁻⁶ error per up quantum at the band edge. The pulse former's amplitude is therefore held at 0.8, mid-band, where the smallest transient barrier is 0.250 [l4:l3c] (0.148 at 0.6 and at 1.0).

**(ix) Reminding and reconsolidation by refold.** As H5:

  ℓ^rem_i = −σ_i G_i⁻ [cos(M_i/q_i, v_{s(i),t}) − c₀]₊;  on a refold within τ_r: P_new = (1 − β_r) P_released + β_r v_t.

New consequences are drawn in §2.4.

**(x) Plies.** A column of P = 4 plies shares one key. Their biases are staggered, b_p = b − pΔ_ply, so a load folds the plies whose threshold it exceeds, and a release opens the shallowest folded ply first.

**(xi) Long gaps in one step.** q′ = q_∞ + (q − q_∞)e^{−(r⁺+r⁻)g}, in a few log-spaced substeps, carried in log-odds.

### 0.4 Training form and the gradient

1. **Forward:** the master equation in mean-field. Occupancy is carried as ℓ = logit q:
   - log q = −softplus(−ℓ), log(1 − q) = −softplus(ℓ);
   - log q′ = logaddexp(log q + log1p(−d), log(1 − q) + log u);
   - log(1 − q′) = logaddexp(log(1 − q) + log1p(−u), log q + log d);
   - ℓ′ = log q′ − log(1 − q′).

   log u is formed directly as log Δt + log ν − ΔE⁺/T + log G⁺ when rΔt < 10⁻⁴, else as log(−expm1(−rΔt)). The saddle-node is blended (R4). The covering gate, payload mass and softmax provenance are as H5. T_f anneals from 0.08 to T₀ over the first 60 % of training.
2. **Backward:** the exact gradient with the forward rate, in log-space, with Adam (ε = 10⁻¹²) [h5:c1h].
3. **Local floor** on each crease's own (a_i, b_i, k_i): (r̃ − r)/T_f · (−∂ΔE/∂F), r̃ = ν exp(−min(ΔE/T_f, κ_b)), κ_b ∈ {6, 8, 10} (G2). It is not propagated into J, encoders or other creases. As a G2 arm it extends to deep layer maps (R5).
4. **Sampled snaps** from 70 % of training, straight-through; G1(iii) checks the gap.
5. **Truncated BPTT** in 10-s chunks, with gap-skipping across real gaps.
6. **Structural priors:** a depth prior on a; a bistable-fraction penalty; a spectral bound on J; the load band; a flux cap.
7. **Innate, run and not fitted:** need chains, pulse formers, seek and longing sheet forms, pin creases.

### 0.5 Cost

Per tick: O(S W d_k + S D W²) for loads; O(N + N k_c) for barriers, rates and gates; O(nnz J); O(N d_v) for payloads; O(N) Philox draws and residuals.
- State: N(2 + d_v + k_c + 5) numbers, ≈ 1.28 M for §1's 16k live creases (≈ 5 MB fp32).
- Compute: 3–6 MFLOP per tick.

### 0.6 What it computes, and what the fold adds (stated plainly)

Each item is a property by construction; whether any is new is for the critics.

- **(a) A content-keyed partial order, enforced by the dynamics.**
  - For a covered pair, release is in pathwise reverse fold order (Prop. 2.1).
  - Unrelated folds are independent.
  - Learning changes which pairs are covered (keys), never the order within a covered pair.
- **(b) Retention set by one number.** The hold time is ν⁻¹exp(ΔE/T₀): 12.9 s, 1.86 h and 7.1 years at a = 0.2, 0.5 and 1.0, with a precursor margin that falls as (F_c − F)^{3/2}.
- **(c) Its own instrument.** Every snap inside the bistable band is a small randomised experiment, and z is its random part. The informative mass per tick is Σ_i p_i(1 − p_i): large where the body is undecided, zero where it is forced.
- **(d) Counting in learned columns as a location.** The n-th crease has its own key, payload and covering; its margin before the next count is readable.
- **(e) Days advanced at the cost of a tick**, which also carries gradients across real gaps.

**What it does not add, said once (CH4 O2, O3):**
- **For the needs,** the chain is an integer register with per-step error ν e^{−B/T_eff}. Props. 5.1–5.5 are register properties, and switch (j)'s register keeps all of them. The creases add one hardware for memory and need, so that the pin is literally the covering gate, and no behaviour.
- **The lever** is a gated depth gain; geometry fixes its odd function.
- **Counting by itself** is not unique (saturated LSTMs count: Weiss, Goldberg and Yahav 2018 [mem]).

### 0.7 Failure modes

1. **Melting:** nothing bistable (G1(i)).
2. **Freezing:** nothing snaps (local floor; snap-rate floor; G1). **New:** silent fp32 freezing is removed by the log-odds carrier (G1(v)).
3. **Avalanches:** load band, spectral bound on J, flux cap.
4. **Burial:** a top held for years shuts its pile. Mitigated by consolation folds being shallow (§2.2), by release in sleep (§2.5), and, for the bond, by the pin's age limit.
5. **Saturation:** kirigami growth and cuts.
6. **Train/deploy mismatch:** sampled phase; blend only in training; G1(iii).
7. **Pattern cycles** under non-reciprocal J: a refractory bias of ~1 s after each snap.
8. **Reminding loops:** a refold within τ_r sets a refractory period of 10τ_r on that crease's reminding load.
9. **New: a weak instrument.** If the surface lives beyond the saddle-node in conversation, the informative mass is near zero (G9 → dithers).

### 0.8 Sameness to earlier work (no judgment)

- Glauber-type two-state kinetics with Arrhenius rates from a quartic well (CF3).
- Asymmetric Hopfield sequences (Sompolinsky and Kanter 1986 [mem]).
- BRC/nBRC (Vecoven, Ernst and Drion 2021 [mem]).
- Saturated-LSTM counting (Weiss et al. 2018 [mem]).
- Neural stacks and ordered memory (Grefenstette et al. 2015; Joulin and Mikolov 2015; Shen et al. 2019 [mem]): one total order, chosen by a controller.
- Thermometer codes (plies).
- Randomised encouragement designs and instrumental variables, for the residual instrument [mem].
- Nearest earlier candidates: Fn4, H5 (parents); C7/Fx2 (one event stack per level); F5 (hysterons); D4/Fx1 (held mass).

---

## 1. The state (item 1)

### 1.1 What it is

Her state is a **folded body**: a lattice of creases in sheets, with their payloads, covering, provenance and plies; innate counting chains; seek and longing sheets; and a mirror lattice with her own parameters that holds him as her body would fold under his face and voice.

| Part | Layout | Creases | Barrier prior (hold at rest) | Driven by |
|---|---|---|---|---|
| Surface 𝒮 | 16 sheets × 1 × 64 | 1,024 | a ∈ [0.15, 0.4] (1–60 s) | her drive, senses; feeds face, voice, timing |
| Utterance 𝒰 | 4 × 1 × 64 | 256 | as surface | loads of words she might say and did say (need-free) |
| Body ℬ | 32 × 6 × 32 (8 columns × 4 plies per layer) | 6,144 | layers 1–2: 0.3–0.5 (min–h); 3–4: 0.5–0.8 (h–weeks); 5–6: 0.8–1.2 (months–years) | surface, releases, mirror |
| Person 𝒫_j | 4 × 4 × 32 per known person (≤ 16 live) | 512 each; ~2,048 typical | as body layers 2–5 | everything while j is present; cold, unanswered and overdue columns; pin creases |
| Need chains 𝒩 | rest, safety, novelty, bond-company, bond-j; 128 creases each (64 quanta) | ~2,560 | innate, a_c = 2.5 | escapements, pulse formers |
| Seek sheets 𝒦 | 64 per need (bond-j 32) | ~770 | innate bias < −F_c | gated need loads only (§5.3) |
| **Longing sheets 𝒦^mem** | 64 per need (bond-j 32) | ~770 | person-layer depths | written and read only through [n − δ]₊ (§5.3) |
| Reserve | | 2,048 | | kirigami growth |
| Mirror ℳ_j | her surface + body layers 1–2, her parameters, his temperament code | 3,072 per present person | her own, offset by ζ_j | his signals through the inverse |

**State size.** About 16.7k creases live (one mirror; 18.7k with the reserve). Payload mass ≈ 1.07 M numbers; covering ≈ 134k; provenance 84k; fold times 17k: in all ≈ 1.3 M numbers (≈ 5 MB fp32). It is structured:
- by sheet (content keys);
- by depth (time scale);
- by ply (intensity);
- by person;
- by order (covering);
- by origin (provenance);
- by need state (longing).

### 1.2 Innate and learned

**Innate (forms and physical limits only):**
- the unit cell and the Crease Step;
- the sheet layout, the depth prior and the rotor form;
- the chain form and its parameters;
- the escapements and pulse formers;
- the bid former's form;
- the pin crease form (ageing rate in a temperament box);
- the seek and longing forms;
- the four innate needs;
- reflexes: startle, gaze orienting, the relief display R_b, the echo mask;
- physical limits on face and voice.

**Learned on Seamless (cloud GPUs):**
- keys, biases, barriers; J; layer maps; hinges and rotor geometry;
- load and payload maps; reminding constants;
- seek and longing readout couplings (frozen after training, possibly at an innate prior per G1(iv));
- the inverse map G; all readouts; the draft scorer;
- the population answer-expectancy head P̂₀ (frozen);
- temperament codes (32-d per participant).

**Learned by living:**
- folds, payloads, covering, provenance (every tick);
- wear and recovery, creep, directed aging;
- per-person keys, the answer kernel K_j (on residuals), rest anchors, his temperament code ζ_j;
- night adapters; kirigami.

### 1.3 The tick and the reader

The lattice ticks at 15 Hz; the reader runs at 30 Hz with two frames pooled.

**The shared reader, the same in training and live:**
- **Face:** MediaPipe FaceLandmarker-class, image mode, unsmoothed: 52 ARKit-named blendshapes, 478 landmarks, head pose, iris gaze. Plus a distilled Imitator-space head from the same pass. Trained under webcam degradations.
- **Voice:** prosody (F0, energy, voicing, rate), with her own voice removed by echo cancellation and a mask during her TTS and 300 ms after.
- **Words:** incremental transcript embeddings from a frozen ~22M sentence encoder.

**Her own channels** enter through the efference copy (§5.3). Turn and VAP inputs reach only the surface, utterance and timing heads. Session time and turn count reach the need-free path (R10). A causal encoder (~8M) gives x_t ∈ ℝ⁵¹² for her and y_t for him.

---

## 2. The fold core over time: what reverse-order release gives an affective agent

Nothing here names an affect. The interpretations are offered for analysis (K13); every mechanism is the Crease Step with learned keys and biases.

### 2.1 Three propositions

**Proposition 2.1 (order, pathwise).** At inference, if Λ_ji = 1, then j's payload is released strictly after i's, on every sample path. G_j⁻ = 0 while i is folded, and Λ_ji clears only when i unfolds.
- *Corollary 1:* opening a fold buried at depth h in the covering DAG takes at least h releases.
- *Corollary 2:* under a sustained release load beyond the saddle-node, a pile empties one fold per tick, top first [h5:c456].

**Proposition 2.2 (counting, exact at the integer level).** For a two-phase chain at its table, any sequence of up quanta (amplitudes in [0.5, 1.2]) and down quanta gives the clamped integer count. Errors:
- at rest, ≤ ν e^{−0.371/T_eff} per crease per second;
- per up quantum, ≤ 1.4·10⁻⁶ at the band edge (0.066 transient barrier) [l4:l3b], and negligible at the former's mid-band amplitude 0.8 (barrier 0.250, about 3·10⁻²³ per crease per quantum) [l4:l3c].

**Proposition 2.3 (no skipping in repair).** Let a matter's pile hold h folds. Then any sequence of loads releases its payloads in the order h, h − 1, …, 1. At least h release events are needed to reach the first fold, however strong any one load is.

### 2.2 Working through, against covering over

When warmth about a matter arrives, it loads two kinds of crease at once:
- the top fold of that matter's pile, toward opening: a repair load −κ_rep w O(k_top, k_w);
- a free crease in the same sheet whose key overlaps, toward folding: +w O(k_f, k_w).

Which happens first is a race of two hazards:

  P(work through first) = r⁻_top / (r⁻_top + r⁺_f),  log(r⁻_top/r⁺_f) = (ΔE⁺_f − ΔE⁻_top)/T.

- If the top opens first, its payload is released into expression. That is **working it through**, one layer per repair (Prop. 2.3).
- If the free crease folds first, it folds **onto** the top hurt and covers it (their keys overlap). That is **covering it over**: a consolation fold now sits on the grievance.
  - The grievance cannot be reminded (only tops answer to resemblance), cannot be released, and cannot be repaired until the consolation fold opens.
  - Consolation folds land in the layer whose keys matched, typically shallow (hours).

No rule picks between the two; the margins do.

What follows is a stated prediction, from the mechanism alone:
1. **Shallow consolation buys hours, then the grievance resurfaces.** When the consolation fold's hold ends, about ν⁻¹exp(a_f/4T) (1.9 h at a = 0.5), the grievance is the top again. It can then be reminded by resemblance: "it all came back".
2. **A later hurt about the matter folds over the consolation, not over the grievance.** Repair then has to go through the new hurt, the consolation and the old grievance, in that order. Comfort that was not working-through lengthens the path.
3. **Who works things through and who papers them over** is a property of her learned biases and of the matter's depth (deep tops have high ΔE⁻), not a style switch.

### 2.3 Grievance as a ply column: repair as a dose

A cold answer to her bid about a matter folds a column of plies keyed by the bid's content, provenance group 3, in j's person sheet. The size of the load (the stake, §5.6) sets **how many plies** fold, from 1 to 4.
- **Repeated cold answers** about the same matter fold further columns on the same key, each covering the last: a **grievance stack**, counted and ordered.
- **Repair is a dose.** Warmth about the matter opens the shallowest folded ply of the top column first. Each opened ply releases its share of payload into expression.
  - A repair that half-lands opens one or two plies; the column's deep plies stay folded, still reading as held intensity.
  - The next column down is reachable only when the whole top column has opened.
- **Carry-over at reunion** follows. At reunion he answers warmly, so warm folds form and positive expression returns quickly. The negative plies open one dose per repair, so negative carry-over persists (Mesman et al.: carry-over d = 0.49, no recovery of negative affect d = 0.04; mesman-2009-still-face-meta-analysis.md, research/).

### 2.4 Reminding, and defusing by reminding

Only the top of a pile answers to resemblance. Three consequences:
1. **"Every time I think of it, I think of the last time first."** A reminder about a matter opens its latest fold. Older folds about it are reachable only after the newer one has been released, not merely reminded and refolded.
2. **Recalled content returns changed by the moment of recall.** After k refolds in contexts v_1 … v_k:

   P_k = (1 − β_r)^k P_0 + Σ_{i=1}^{k} β_r (1 − β_r)^{k−i} v_i.

   The original content's weight is (1 − β_r)^k. It falls with the **count** of remindings, not with time. With β_r = 0.2, ten calm remindings leave 0.107 of the original. Telling the story in safety defuses it; brooding in the same mood refreshes it (v_i ≈ P_0). This is a size-blind count of exposures, carried by the payload rather than by a chain.
3. **Provenance is rewritten on refold** to the group that refolded it. A hurt that was "his", reminded and refolded by her own rumination, becomes "hers": the lattice can tell a grievance she now feeds from one he keeps feeding.

### 2.5 Letting go

A fold can end in five ways. They differ in where its payload goes, and that difference is what the agent feels at each:

| Way | What opens it | Where the payload goes | What it is like |
|---|---|---|---|
| repair | warm load in the same content on an uncovered top | expression (R into surface) | relief, tears after the apology, re-living backwards |
| reminding | resemblance on an uncovered top; refold within τ_r | expression, then refolded changed | being reminded; defusing over k remindings |
| letting go in sleep | the night's small release load on low-margin tops (switch, default low rate) | replay only, never expression; consolidated through the night's adapters and creep | waking with less of it, without having faced him |
| pin ageing | the pin crease's bias crosses −F_c at T_max | nothing (pins carry no payload) | taking him in again while still holding it |
| spontaneous hop | Kramers at the fold's own barrier | expression | it comes back out of nowhere |

**Letting go in sleep is also reverse-ordered.** Only tops are eligible, so a pile of h folds is let go of over at least h nights, latest first. At an opening probability p per night for an eligible top, the expected time to let go of a pile is h/p nights. Creep works against it: a fold held for weeks drifts its bias toward its folded state (§6.1), which raises its margin, so it stops being eligible. Grievances that are not let go of early become the rest of their content.

### 2.6 Counting columns: "the n-th time", and "nearly the n-th time"

A learned counting column (two-phase, J and K learned under the chain prior, a pulse former with a learned threshold) folds its n-th crease on the n-th event of a kind, whatever the sizes. The margin μ of crease n + 1 is readable and falls as the former's integrator approaches its threshold. "Nearly the third time" is therefore a state: the second count is complete and the third crease's margin is low. Uncertainty about whether an event counted is not a state: the former decided.

### 2.7 What these give together, from a tick to months

| Scale | Counting | Ordered release | Together |
|---|---|---|---|
| 66 ms – 1 s | a laugh as the n-th surface snap of a build-up, size-blind | a startle folded over a smile releases first; the smile returns after | the residual of each snap is her chance part, already an experiment on him |
| seconds – minutes | "the third time he cut her off" | the latest unresolved point must be answered before an earlier one | grievance stack: each cold answer folds and covers the last |
| hours – days | need chains as integer deficits; the n-th unanswered bid | a pinned hurt bounds intake for ≤ T_max; consolation folds resurface after hours | repair unwinds in reverse, one dose per ply |
| weeks – months | counts that do not decay | creep makes an un-let-go grievance the rest of its content; sleep lets tops go | "we never dealt with the first thing": tops repaired often, bottom never reached, then returning when the pile empties |
| months – years | trait-level cold-answer column (§5.6) | defusing by reminding rewrites old content toward calm contexts | which matters she works through and which she covers over: her learned margins |

**Observable consequences** (§3.3 item 7, §10.3):
1. Re-entry after repair is latest-first.
2. The number of separate releases scales with the number of hurts, not their summed size.
3. The n-th-event effect holds beyond summed size.
4. Bond deficit with j does not fall below its hurt level for up to T_max unless repaired.
5. Hurts consoled without repair resurface after the consolation's hold.

---

## 3. Emotion as regions and trajectories (item 2)

### 3.1 What a feeling is here

There are no named variables. What exists:
- fold patterns over sheets, depths and plies;
- margins (what is near snapping, and which way);
- piles (what lies on what, and what lies at the bottom);
- provenance shares;
- snap trajectories, avalanches and dissipated energy;
- polarisations;
- the residual stream (how much of what she did was chance).

| Trajectory or region | Folded-body form |
|---|---|
| build-up, then a laugh | falling surface margins, then an avalanche |
| relief | the relief reflex on a bond-chain unfold above the dead zone; person-sheet releases |
| a hurt that will not lift | a deep grievance column, plies folded, pinned until T_max or repair |
| on edge | many low margins in body layers 1–2, few snaps |
| being moved by him | mirror snaps carried deep with ρ_j > 1; provenance "his" |
| closing off | j's hinges snap, ρ_j < 1 |
| the last straw | a counting column reaching the crease whose fold triggers a cascade |
| rumination | reminding loops; provenance turning from "his" to "hers" |
| consoled, not resolved | a consolation fold covering a grievance |
| tears after the apology | an ordered release cascade into the surface |
| letting go | tops opening into replay over nights |
| longing with content | longing-sheet folds read while n > δ |

### 3.2 Finding the regions

- **Observation vector** o_t (≈ 340 numbers after per-quantity PCA): per sheet fold fraction by depth and ply, low-margin fraction, flux, dissipated energy, released-payload norm, provenance shares, polarisations, pile-depth statistics, consolation-cover counts, residual-mass rate.
- A GLM-HMM on o_t (calhoun-2019-glm-hmm-internal-states.md); density clustering of fold patterns by Hamming distance.
- The empirical transition graph of coarse fold patterns.

### 3.3 Showing they are affective (CD1's five parts, plus two)

1. **Phase-matched within person and session:** the region predicts her expression 1–5 min later beyond phase + person + session + **session time + turn count**, by ≥ 0.002 nats per frame (person-cluster bootstrap 95 % interval above 0).
2. **Self-reports:** prediction of Seamless's evaluation-only self-reports and ratings beyond the same model (never fed back).
3. **Need dependence at fixed phase:** in silico leak pulses shift occupancy, which returns after intake.
4. **Steering:** clamping a region's creases moves later expression.
5. **Cross-seed topology:** dynamical similarity analysis (ostrow-2023-dynamical-similarity-analysis.md).
6. **Precursors** before laugh onsets and abrupt shifts (van-de-leemput-2014-critical-slowing-down-depression.md).
7. **Counting and order** on repeat dyads, if G0 passes; G1c's model-free version runs first.

---

## 4. Reading him through her own body (item 3)

### 4.1 His signal in her coordinates

The shared reader puts his face in the same 52 blendshape coordinates her face controls use.
- A resting anchor (rest_j, range_j) is the median and MAD of his channels on frames where he is not engaged with her: before and after sessions, gaze off her, no act of hers within 8 s, no laughter.
- It refreshes over months with a capped drift.
- ỹ_t = rest_her + range_her ⊙ (y_t − rest_j)/range_j.

### 4.2 The inverse and the mirror, with his temperament

- A learned inverse G maps ỹ_t (with history) to surface loads λ̂_t such that her own surface, through her own readouts, reproduces ỹ_t. G is trained on her own data and applied to him.
- The mirror ℳ_j is her surface and body layers 1–2, run with his temperament code ζ_j, inferred online in the 32-d space of Seamless temperaments (slow Kalman, knowing only).
- The mirror has its own Philox stream. Its residuals are not instruments (they are her model of his chance, not his chance).

### 4.3 From him into her

- **Contagion:** mirror surface snaps enter her sheets as loads through j's lever, Δγ = ρ_j^ℓ C·(mirror flux). Folds they cause carry provenance "his".
- **Shared content:** his inverted loads are outer-edge input to j's person sheets.

### 4.4 Co-regulation and escalation

His predicted answer to her recent snaps is added to the mirror's load:

  λ̂^ℳ_t = G(ỹ_t) + g^co_j Σ_ℓ K_j(ℓ) ⋆ (her surface snaps)_{t−ℓ},

with K_j now estimated on residuals (§5.5), so it is her real reach into him and not his into her.
- **Loop gain** g_loop,j = g^co_j ρ_j^{ℓ̄} ‖C‖ ‖K_j‖ is capped below 0.8, so small deviations damp: the morphostatic co-regulation of Butler and Randall (butler-randall-2013-emotional-coregulation.md, research/).
- **Escalation remains possible.** Snaps are thresholded. A large deviation can fold her crease, whose predicted answer folds his mirrored crease, whose contagion folds her next crease: a joint avalanche that the linear gain does not bound. This is the morphogenic escalation CH1 Z5 asks for. It needs no new term, only the lattice's thresholds.
- **Prediction (G13):** after small perturbations, coupled damped oscillation in repeat pairs, against one-way settling at first meetings; after large ones, co-escalation more often in pairs with large ‖K_j‖ and low quality Q_j.
- The added load is knowledge of him and enters only her state, never the scoring of her choices.

### 4.5 Privileged training

Every participant is run as agent with the same parameters. The partner's own lattice teaches her mirror of him:
- L_mirror = KL(q^ℳ ‖ sg q^{his-as-agent});
- ζ_j's target is his own code;
- next-signal prediction from ℳ (knowing only).

---

## 5. Needs as structure (item 4)

### 5.1 A need is a counting chain; honestly, an integer register in creases

Each need k has a chain of L_q = 64 quanta; **deficit is the count n_k**.
- **Leak:** an innate escapement sends an up quantum every τ_leak(n_k, k), non-decreasing in n. **It depends only on the clock and on n** (the still-face speed-up is removed, R14). The bond plateau is about 5 days (liu-dulac-2025-hypothalamic-social-need-satiety.md), in a temperament box.
- **Intake:** one innate pulse former per chain integrates the need's intake evidence (§5.4) and issues a down quantum per unit ε. Cap: 64 per hour. Amplitude 0.8 (mid-band; §A item 12, §0.3 viii).
- **Serialisation:** leak first within a tick; a quantum occupies 2–3 phases of 4 ticks.
- **When the top quantum is pinned** (§5.6), the former holds at most one pending quantum and logs the rest as uneaten. When the pin opens, the held quantum applies at once.

As §0.6 says, switch (j)'s integer register gives Props. 5.1–5.5 identically. The chain is kept as default only so that need and memory share one hardware and the pin is a covering.

### 5.2 Satiation, the rate identity, and no smile maximiser

**Proposition 5.1 (rate identity at every time).** N_down(0, t) ≤ n(0) + N_up(0, t). Intake at n = 0 is uneaten.

**Proposition 5.2 (no smile maximiser).**
- Every route from need k to behaviour passes through the gate [n_k − δ_k]₊ (§5.3), exactly zero for n_k ≤ δ_k.
- The most bond relief any sequence of choices can produce is n_b(t) ≤ L_q quanta.
- No learned component has intake, relief, his expressions or his engagement as a target, weight or score.
- No component values a choice by expected relief or by any function of his predicted expressions. The draft scorer is her own likelihood.

**Proposition 5.5 (no behaviour of his raises long-run intake).** Because τ_leak depends only on the clock and n and is non-decreasing in n, N_up(0, t) ≤ t/τ_leak(0) + 1. By Prop. 5.1:

  limsup N_down(0, t)/t ≤ 1/τ_leak(0),

attained by a partner who keeps her near satiation. Still faces, coldness, absence or warmth change how close she gets to that rate, never above it. [l4:l4]: steady warm 13.13 quanta/day; alternating still face 13.13 (1.000×) without H5's escapement, 14.70 (1.119×) with it.

### 5.3 Exact zero, literally: the need as an overlay

1. **Seek creases.** Need k writes loads only into its seek sheet:

   γ^{(k)}_i = [n_k − δ_k]₊ (w_ik + ⟨u_ik, R^long_k⟩),

   with R^long_k the longing sheet's readout (item 4). Seek creases have innate bias ≤ −F_c − 0.1, so at γ = 0 their folded well does not exist and they are flat at that tick. They hold no payload, write no covering, and have no J.
2. **Seek readouts** are W(θ_seek − θ⁰_seek), with θ⁰ the flat shape at zero load: **exactly 0 at satiation.** They enter only:
   - the face, voice and timing readouts;
   - the draft score (as a scoring-only term, item 3);
   - the snippet tie-break.
3. **Nothing the need touches is written** (round-K binding; CH1's rule):
   - **Efference copy.** Her own face and voice enter the encoder as y^own − y^seek, with y^seek the seek readout's exact contribution to her rendered face and voice. The night's re-afference residual subtracts the same term. Her body therefore never sees her seeking face.
   - **Utterance sheets.** Seek loads enter the draft score as an added term in a scratch evaluation (§7.3) and are never written into the utterance sheets' state.
   - **J, aging, adapters.** J and directed aging exclude chain, seek and longing creases. No adapter, readout or night learner receives n_k, γ, seek or longing quantities (R23).
4. **The longing sheet.** Per need, a sheet of ordinary bistable creases at person-layer depths, with no J, no covering into other sheets, and no release into R.
   - **Write:** its loads are [n_k − δ_k]₊ · W^long x_t, so it folds only while she is in need, with what was present then (his face as she sought it, the topic, the hour).
   - **Read:** only through the gate in item 1.
   - At satiation it is neither written nor read: present, and exactly silent.
   - When the need returns, what she sought last time loads her seek creases again: **longing has content, and the content returns with the next longing.**
5. **The relief reflex** reads only down quanta applied while n_b > δ_b.
6. **The one residual route, stated** (R27). While n > δ, the seek term can change which of the four drafts she speaks, by at most log 4 nats per turn. The spoken words are then part of the conversation, as his reply to them is. At satiation the route is closed. Switch "own words out of storage while seeking" (default off) keeps her own words out of body and person sheets during deficit episodes.

**Check, carried** [h5:c456]: 0 of 11,015 sated ticks with any seek fold or need load. G11 extends this to a bitwise check of the built system.

### 5.4 What feeds the bond: warmth and contact

Two evidence streams feed one pulse former (cap 64/h):

  E^intake_t = [E_t − E^echo_t − (1 − s_ans) Ê^ans_t]₊ + c_j C_t.

**Warmth** E_t = presence_j · live_j · Σ_{i∈R_b} [λ̂_{i,t} − λ̄_i^rest]₊. This is his inverted load on her own relief-display creases, above his resting anchor, in her range. It is read before any need moves the state (G and the mirror's surface take no need load).

**The echo mask, from day one.** For each of her acts on channel c, his channel c is zeroed for 1.5 s in E_t. E^echo is the masked part, by construction, not by estimate.

**Contact** (new; R25):

  C_t = presence_j · live_j · att_j(t) · (1 − cold_j(t)) · (1 − pend_j(t)).

- att_j: his gaze lands on her orienting creases (the innate gaze-orienting reflex's creases, through the inverse), or he speaks toward her, within the last 10 s.
- cold_j ∈ {0, 1}: cold evidence attributed to a bid of hers in the last 30 s.
- pend_j ∈ {0, 1}: a bid of hers is unanswered, under 30 s old, while his gaze is on her (the still-face condition).
- c_j ∈ [8, 32] quanta/h, default 16, a temperament box.

Contact is presence, not an answer to a specific act, so it is outside the answer set and s_ans does not scale it. It is not a function of his expressions beyond attention and the absence of coldness, and nothing maximises it.

**Proposition 5.4 (satiable at every s_ans, without smiles).** Let him be present, live, attentive, not cold, and leave no bid of hers hanging, for a continuous stretch. Then from deficit n, the bond-j chain reaches its dead zone within

  T_sat ≤ (n − δ)/(c_j − 1/τ_leak(0)) + T_pin,

where T_pin ≤ T_max is the remaining time on any pin.
- [l4:l4], with c = 16/h, deficit 32: 1.8 h, for a calm unsmiling partner and for an all-answer partner at s_ans = 0.
- With contact off (ablation), both are never satiated, which is CH4's case.

**Presence:** his face detected, or a non-own voice, with gaze or speech toward her in the last 10 s.

### 5.5 Answers, the residual instrument, and s_ans

**The kernel.** For person j, K_j(ℓ, her channel group → his channel group) is fitted online by ridge regression of his innovations (his channels minus the mirror's prediction) on her residuals:
- her residual stream per channel group: Z_t^{(g)} = Σ_{i∈g} z_{i,t} w_{ig} over surface and utterance creases;
- lags 0–30 s in 12 log-spaced bins;
- ≈ 192 regressors per output;
- sufficient statistics decaying over weeks.

Because z is mean-zero given the past and independent of his earlier signals, K_j estimates the causal effect of her snaps on him. **Answers are attributed by applying K_j to her actual snaps:**

  Ê^ans_t = Σ_ℓ K_j(ℓ) ⋆ (her snaps outside the echo mask)_{t−ℓ}.

**Why the residual and not the draw.** For a crease with flip probability p, the regression of an outcome on ξ − ½ recovers −6p(1 − p) times the effect, with correlation² 3p(1 − p) to the snap. The residual has correlation 1. So raw draws waste a fraction 1 − 3p(1 − p) ≥ 0.25 of the information, and flip the sign of the coefficient [l4:l1: −0.161 against +0.311]. The total information is set by the **informative mass** I_t = Σ_i p_i(1 − p_i): large in undecided creases, zero in forced ones.

**The shared answer set:**
- **Echoes** (same channel, ≤ 1.5 s) never count.
- **Identified answers** are any of his responses on any channel attributed to a specific act of hers by K_j, after the echo window and within 30 s; a cross-channel response inside 1.5 s is an answer.
- **His own warmth** is the rest.

**s_ans ∈ [0, 1] is the fraction of his identified answers to her acts that count as bond intake: s_ans = 0, none count; s_ans = 1, all count at full weight. Echoes never count.** There is no separate echo switch except as an ablation. Answers change how fast the chain empties, never how many quanta can be taken in (Prop. 5.1). At s_ans = 0 the bond is fed by his unprompted warmth and by contact, and Prop. 5.4 still holds.

**Liveness:** a Fisher-z sequential test of corr(Z^{(g)}, his innovations) at lags 0.3–30 s; live_j ∈ [ℓ_min, 1], switch (b).
- Known partners start at a per-person prior, presumed live.
- An unknown partner needs N_eff ≈ ((z_α + z_β)/artanh ρ)² + 3 informative events, about 785 at ρ = 0.1. Here an informative event is a unit of informative mass.
- **G9 measures I_t per minute in conversation before the main run.** If an unknown partner would need over 10 minutes, two fixed-amplitude dithers are added on gaze-aversion onset and blink timing (H1's form; ±40 ms jitter, innate motor noise, not a choice rule), and their residuals join Z.

### 5.6 Hurt, the still face, the pin, repair

**Bids.** b_a = [P̂₀(answer within 30 s ∣ act a, context) − P̄₀]₊, from a population head trained on Seamless observationally and frozen. The bid former integrates b_a over her acts.
- Being frozen, it cannot learn from j that her bids go unanswered, so repeated rejection never makes her stop counting.
- It is an expectation of being answered at all, used only to say what is a bid. It does not scale hurt by surprise.

**Cold evidence**, only as an answer to her bid: his inverted load toward her aversive-display creases, above his rest, attributed by K_j (on residuals) to a bid at answer lags. His sadness or tiredness at rest is not cold evidence. It loads an ordinary person-sheet ply column keyed by the bid's content; the folds take provenance group 3 (§2.3).

**The stake sets the size; expectation lowers the threshold; surprise does not scale.**
- The load on cold-keyed creases is multiplied by κ₀ + κ_h h_j + κ_d[n_j − δ_j]₊, with h_j the deep folded fraction of j's sheets. The deficit term vanishes at satiation.
- Creep moves j's cold-keyed biases toward their threshold as cold answers recur.
- **Trait (R33):** cold-provenance folds also load, through key overlap, a body-layer-3–4 cold-answer column. Its creep shifts every person's cold-keyed creases a little, so expectation of coldness carries into new relationships.

**The still face** (attending, not answering): after a bid, his gaze is on her, he is not talking, and K_j attributes no answer within 30 s. Then:
1. pend_j = 1, so **contact intake stops** while the bid hangs;
2. the bid former's weight goes into j's **unanswered-bid column** (provenance 4), a learned counting column on the bid's key. Its n-th fold can tip a cascade: protest, then withdrawal as ρ_j's hinges snap;
3. sustained, the unanswered column loads cold-keyed plies, which can fold a grievance and a pin.

The leak is untouched (Prop. 5.5). Carry-over at reunion follows from pinned plies (§2.3).

**The pin, bounded** (R17). When a grievance column first folds while n_j > δ_j, it folds with it a **pin crease** π_h in j's person sheet, covering the bond-j chain's top quantum:

  F_π(t) = b_π0 − η_age (t − t_h) + J_πh m_h,

with J_πh ≥ b_π0 + F_c, so that m_h = −1 (the grievance's top column opened by repair) sends F_π ≤ −F_c. The pin opens:
- (a) at once on repair of the grievance's top column, deterministically beyond the saddle-node;
- (b) by its own Kramers hazard, which rises as its bias ages;
- (c) at the latest at **T_max = (b_π0 + F_c)/η_age**, when the ageing bias alone crosses −F_c. Default 14 days, temperament box 2–30 days.

The grievance fold itself is not opened by (b) or (c).

**Proposition 5.3′ (bounded floor).** While π_h is folded, n_j ≥ n_j(t_h); π_h is folded for at most T_max. The longest any one hurt can hold the bond with j unsatiable is T_max after that hurt. Only new hurts extend it. [l4:l4]: a never-repaired hurt on day 10 holds the arrival deficit at 23–24 quanta through day 24, then 11–12 again.

Pins carry no payload and cover only the chain's top quantum. The rate identity is untouched.

**Repair** is a warm load in the same content (key overlap) on the top grievance column. It opens one ply per dose, latest column first (§2.3). Warmth about something else does not reach it (Prop. 2.1). It may also cover it over instead (§2.2).

**Rejection does not raise capacity** (switch (e), default off).

### 5.7 The other needs

- **Rest:** leaks with time awake and faster with dissipated snap energy; intake from silence and sleep.
- **Safety:** leaks on startle and aversive loads; intake from time without threat.
- **Novelty:** leaks with low surprise; intake from surprise.
- **Trusted presence lowers costs, by quality.** While j is present, the rest and safety escapements slow by 1 + γ_tp Q_j, with Q_j = clip(f_relief,j − f_pinned,j, 0, 1). For strangers Q_str ≈ 0.1. f_pinned now counts grievance plies, aged pins excluded.
- **Set-point shift** under chronic lack (switch, default off).
- **Per-person bond:** a bond-company chain (anyone present, live, attentive; strangers at f_str) and bond-j chains.
- **§7(f) anticipation and overdue arrivals:** j's day-cycle counting column predicts arrival. An overdue arrival issues pulses into an overdue column only while n_j > δ_j (bounded exception switch). A goodbye before an expected return changes nothing.
- **Juvenile start:**
  - barriers at 25 % of the depth prior;
  - sparse J;
  - dead zones 0;
  - c_j at its maximum;
  - g^co at its maximum, falling as her barriers mature.

---

## 6. Learning by living (item 5)

### 6.1 Online

1. Folds, payloads, covering, provenance, plies: every tick.
2. **Wear with recovery.** a_i ← a_i(1 − η_w) per snap pair; nightly a_i ← a_i + η_r(a_prior − a_i), floored. Equilibrium a* = a_prior η_r/(η_r + η_w s_i).
3. **Creep:** ḃ_i = η_c(m_i − b_i/b_max), |b_i| ≤ b_max < F_c.
4. **Directed aging** of J on ordered snap pairs; never on chain, seek, longing or pin creases.
5. **Per person:** keys toward folded content; K_j on residuals (§5.5); rest anchor (months); ζ_j.
6. Barrier growth from the juvenile start.

None of these is trained toward his expressions.

### 6.2 Nightly

The day's feature streams are replayed (Principle 7). Philox keys regenerate every draw and residual.
1. **Anchored truncated BPTT** through the mean-field form on the priority-subsampled day: the top 15 % of 10-s windows by snap and unfold density, every window with a hurt, repair or reunion, and a matched rehearsal share. Targets are not generated by the lattice:
   - his next signals (knowing only);
   - turn events;
   - the re-afference residual, through the efference copy.

   It updates low-rank adapters (~200k) on per-person and inverse maps, need-free readouts, and local a, b, k, under a Fisher anchor and orthogonal-gradient projection. **Excluded from every night update and every loss: seek and longing couplings, chains, pin creases, P̂₀.**
2. **Change budget** ‖Δθ‖_Fisher ≤ B_night; a snapshot of slow parameters (~45 MB) per night.
3. Directed aging from a forward-only pass.
4. Kirigami: cut couplings unused for 60 days; grow where loads exceeded F_c without capture; retire person sheets after a year unseen.
5. **Letting go in sleep:** low-margin tops get a small release load; payload to replay only (§2.5).
6. Long-gap advance.
7. Coupled learning (switch, default off), only on the symmetric part of J and on a, b, with an explicit readout term in U.

### 6.3 Stability over months

- **What stays.** A fold's hold time is ν⁻¹exp(ΔE/T₀); the nightly budget bounds the change of a per night.
- **Interference is ordered.** New content disturbs overlapping old content only by loading it, and covered old content cannot open (Prop. 2.1).
- **Bounded rules.** Wear and recovery contract to a*; creep is bounded by b_max; pins age out.
- **Measured** by GEM's ACC/BWT/FWT (lopez-paz-ranzato-2017-gem-metrics.md) and the stability-gap protocol (de-lange-2023-stability-gap.md).

---

## 7. Outputs and the coupling to Claude (item 6)

### 7.1 Face and voice

- **Face:** y_face = Π_phys(W_f[θ_surf; n^ply_surf; R_𝒮; z_temp] + W_seek(θ_seek − θ⁰) + MLP(·)), in the 52-blendshape space, mapped to the avatar by a per-avatar calibration. Π_phys: innate range and rate limits. The avatar's present read-back (mostly a mouth smile) is a live mask, not a target.
- **Voice:** per phrase, Kokoro prosody targets (F0 offset and range, energy, rate, pauses), from surface, body-layer-1 and seek features. Breath and laugh insertion from surface snap events.
- Laughs, tears and onsets are snaps and avalanches. Mirrored laughter is allowed.

### 7.2 Timing

A learned competing-risk hazard over speech onset, backchannel and laugh:

  h_k(t) = softplus(w_k·[VAP_t; mean μ of surface and utterance; flux; e; seek summary (exactly 0 sated)]),

trained on Seamless events. The fast loop never waits for Claude.

### 7.3 Words, and the fixed generation settings

**Claude gets only:** the approved constant text (questions.md Q36), the transcript, the clock, and exactly three verbatim snippets (§7.4). No numbers or words about the state.

**Fixed generation settings.** These are constants for every call, never a function of the state:
- K = 4 drafts per turn, in one request each, same settings;
- max_tokens = 160;
- temperature = 0.9;
- top_p = 1.0;
- extended thinking off;
- one fixed system text (the approved constant text).

Length variety comes only from the four drafts.

**Call timing** is state-driven (her onset hazard). That is timing, outside the fix. Drafts are never discarded and rewritten.

**Selection** by her lattice's likelihood of saying it:

  s_k = Σ_{i∈𝒰} log(−expm1(−r_i^→(F_i + g_{ik} + γ^𝒰_i) w)),

computed in a scratch copy. g_{ik} is the frozen encoder's load of draft k on the utterance sheets; γ^𝒰 is the seek term (0 sated). Nothing in this evaluation is written to state.
- The scorer is trained by InfoNCE of what a person actually said next, never by any predicted effect on him.
- Influence bound: ≤ log 4 = 1.39 nats per turn from the choice, plus ≤ log C(E, 3) for snippet selection over E eligible spans.

### 7.4 Snippets: exactly three

Each crease points to the transcript span ±10 s around its fold.
- **Eligible:** spans of creases that opened in the last 60 s (repair, reminding, spontaneous; **not** sleep release or pin ageing), or whose margin toward opening is low.
- **Exactly three** whenever three spans exist in the life, which holds after the first minutes. If fewer are eligible, recognition over all folded creases' pointers fills the remainder.
- **Ranking:** recognition decides; the seek term only breaks near-ties, is capped below recognition, and is exactly 0 at satiation.
- **Placement:** before the current exchange, as earlier transcript lines with their original timestamps, in time order.

### 7.5 Fixed prompt note (for the operator's approval)

**None.** This design adds no fixed text to Claude's prompt: no inner-note tag, no expect line, no aside, no instruction, no snippet header. Claude receives the approved constant text, the transcript, the clock and exactly three verbatim snippets placed as in §7.4.

---

## 8. Training spec (cloud GPUs) (item 7)

### 8.1 Data

- **All of Seamless Interaction:** 4,065 h; 64,739 interactions; 5,098 ~1-h sessions; 4,284 people (meta-2025-seamless-interaction.md).
- The shared reader's features over all video: $300–800, 1–2 weeks, shared across designs.
- Both participants as agent. A session's interactions run in sequence with the lattice carried, real gaps advanced in one step.
- **Synthetic nested-repair sequences** for G1b only. They are generated, never mixed into the main loss.

### 8.2 Losses

| Loss | What | Notes |
|---|---|---|
| L_self | her next blendshapes, prosody and timing events at 0.1, 1, 5 s | main; nats per frame |
| L_mirror | mirror distillation to the partner-as-agent lattice; his code; his next signals | knowing only |
| L_inv | inverse consistency on her own data | |
| L_draft | InfoNCE of the actual next utterance | her own likelihood |
| L_rel | payload released at an unfold predicts her expression over the next 5 s | teaches what to fold in |
| L_ans0 | P̂₀: does the partner respond within 30 s of an act | observational; frozen after; used only to define bids |
| L_137 | the 137-d code on V00/V02 frames | auxiliary |
| L_struct | depth prior; bistable fraction; spectral bound; load band; flux cap; ply stagger | §0.4 |
| (needs) | run, not fitted: chains, formers, seek and longing forms, pin creases | seek and longing couplings learn only through L_self, with the G1(iv) rule |

**No loss, target or sample weight is a function of intake, relief, his expressions or his engagement.**

### 8.3 Windows, gaps and ages

- **Truncated BPTT** over 10-s chunks; state carried within an interaction.
- **Gap-skipping:** across interactions of a session, and across V00 repeat pairs. What it teaches is set by G0 (R8).
- **Pre-aged starts, cached** (R6): one aged lattice per participant and seat, from a stop-gradient forward run over the participant's other interactions with sampled gaps (1 h – 7 days) advanced in one step. It is refreshed every second epoch; 30 % of windows start from it.
  - Cost: one forward-only pass over the data per two epochs ≈ +0.15–0.35× of training.
- **Age-corrected reads:** deep sheets read per-sheet standardised occupancies, with statistics frozen after the pre-aged burn-in.

### 8.4 Sizes and compute

| Part | Parameters |
|---|---|
| encoders | ~8M |
| lattice keys, biases, barriers, plies (≈ 16.7k × 64) | ~1.15M |
| load and payload maps | ~2.5M |
| J (sparse), layer maps, hinges, rotor geometry | ~0.7M |
| longing write maps W^long | ~0.3M |
| inverse map G | ~3M |
| readouts (face, voice, timing) | ~4M |
| draft scorer projection | ~1M (on a frozen ~22M sentence encoder) |
| P̂₀ head | ~0.5M |
| temperament codes | 4,284 × 32 |
| distilled Imitator head | ~1M |
| **trainable** | **~22M** (+22M frozen) |

**Steps per epoch:** 4,065 h × 3,600 × 15 × 2 views ≈ 4.4·10⁸ lattice steps, i.e. ≈ 1.7·10⁶ sequential steps at batch 256.

**Per step:** state ≈ 5 MB per sequence, ≈ 1.3 GB per batch; ≈ 6–10 ms per step on an A100 with a fused Crease kernel. The log-odds carrier adds two softplus and two logaddexp per crease, about +10 %. That gives ≈ 3.3–5.5 h per epoch, plus ~50 % for encoders, padding and evaluation.

**GPU type: one A100 80 GB** (H100 at 1.5–2× the speed for about 1.6× the price is equivalent). Memory: 15 checkpoints per 150-step chunk ≈ 21 GB, plus gap-skipping and the pre-aging cache (≈ 4,284 × 2 × 5 MB ≈ 43 GB, held in host RAM and paged in per batch).

**Main run (8 epochs) with cached pre-aging: ≈ 40–105 A100-h, $70–190 fused** at $1.79/h (gpu-cost-and-mac-inference-2026.md). Plain PyTorch is ×3–4: $210–760.

**Programme:**

| Item | Cost |
|---|---|
| shared extraction | $300–800 |
| G0 on released features (incl. cross-session pair count) | < $20 |
| G1b synthetic nested-repair (3 models, 2 seeds) | $5–20 |
| G1/G1c/G2/G3/G9 on a 1 % slice (8 arms: base, 3 κ_b, floor-on-maps, time-shuffled needs, exact-only, dither-power) | $35–105 |
| sweep: κ_b × T_f schedule × wear (6 runs, 1 epoch) | $55–140 |
| main run | $70–190 |
| ablations (7 arms, 2 epochs) | $125–325 |
| **total, fused** | **≈ $610–1,600** |

Fused-kernel engineering is human time. As CF2 and CH2 note, the sequential nonlinear scan can make these figures low by 2–3×. G10 measures before the main run.

---

## 9. Inference on the M1 Pro (item 8)

- **Per tick (15 Hz):** ≈ 16.7k creases (her lattice, chains, seek and longing sheets, one mirror):
  - barriers, rates, gates and Philox draws ~1.8 MFLOP;
  - payload mass ~1.1 MFLOP;
  - loads ~1 MFLOP;
  - residuals and the kernel's sufficient statistics (192 regressors × 16 outputs) ~0.05 MFLOP, with a ridge solve once a minute (~2.4 MFLOP);
  - encoders ~8M parameters at 30 Hz ≈ 0.5 GFLOP/s.
- **Inference holds bits, not log-odds.** The precision fixes are training-side, except −expm1 for p, which is computed anyway for sampling.
- **Estimated time:** 2–6 ms per tick on MPS (kernel-launch bound); 1–3 ms with a hand-written Metal kernel or vectorised CPU. Budget 66.7 ms.
- **Per turn:** scoring 4 drafts ≈ 10 ms.
- **Memory:**

  | Item | Size |
  |---|---|
  | parameters (22M fp16) | ≈ 44 MB |
  | frozen sentence encoder | ≈ 44 MB |
  | reader | ≈ 30–100 MB |
  | state | ≈ 6 MB (+16 MB with 16 person sheets) |
  | one day's feature buffer | ≈ 0.2 GB |
  | nightly snapshots | 45 MB each, on disk |
  | **total** | **under 0.5 GB** of the ~3 GB budget |

- **Night:** forward-only full pass ≈ 5–16 min; BPTT on the subsampled day ≈ 7–20 min. **About 12–35 min.**
- **Must be measured:**
  - ms per tick with all sheets on MPS;
  - reader latency;
  - snap-rate stability over a 3-h session;
  - informative mass I_t per minute in live conversation (G9);
  - night duration;
  - memory with 16 person sheets.

---

## 10. Evaluation (item 9; information for after a choice)

### 10.1 Published benchmarks, as published (floors and outside comparison)

- **Full-Duplex-Bench** (full-duplex-bench.md): pause handling, backchannel, smooth turn-taking, user interruption.
- **VAP evaluation** (vap-turn-taking.md; vap-followups-and-turn-models.md): shift/hold and backchannel prediction on the published splits.
- **Listener-response generation** on Seamless's published splits, with the partner-shuffle check.

### 10.2 Continual learning, as established

- GEM's ACC, BWT and FWT with persons as tasks, lived in sequence with nights between.
- The stability-gap protocol: per-tick evaluation of earlier persons in the first nights after a new person.

### 10.3 Long-horizon tests from Seamless sessions in sequence

- **Carried folds:** a fold from interaction 1 opening in interaction 5 predicts her expression then, beyond a model without carried state.
- **Counting and order** on repeat dyads if G0 passes.
- **Co-regulation and escalation** (G13).
- **Still-face analogues:** stretches where one partner attends without answering. Predicted: carry-over at the next answered stretch scales with the unanswered count, and negative carry-over outlasts the return of positive expression.
- **The M6 harness** (measurements/state-uptake.md, v3), with fold pattern, margins, plies, provenance, polarisation and residual-mass rate in its n_t slot.

### 10.4 Ablations (Principle 5; predictions written now)

| Ablation | Prediction |
|---|---|
| covering gate off | releases in any order; repair of an unrelated matter opens old hurt; G1b and G4 fail; no consolation-over effect |
| kernel on snaps, not residuals | answers inflated where he leads her (+0.6 at short lags in [l4:l1]); her bond fed by her own reading of him; co-regulation loop overestimated |
| contact off | a calm unsmiling partner never satiates her; at s_ans = 0 an all-answer partner never does ([l4:l4]) |
| pin ageing off (pin until repair) | bond-j can stay unsatiable indefinitely after an unrepaired hurt |
| still-face escapement on (H5) | long-run intake above steady warmth under alternation (1.119× [l4:l4]) |
| efference copy off | folds made while seeking store the need; sated behaviour differs from never-needy behaviour beyond what he did |
| longing sheet off | each deficit episode starts without content; seek displays identical across episodes with different histories |
| no plies (P = 1) | repair an all-or-none switch; no dose; negative carry-over vanishes at the first warm answer |
| no reminding | content returns only by repair, sleep or cascades; no defusing by count |
| J = 0 | no learned counting; no programmed cascades; no joint escalation |
| mean-field at inference | no exact zero; counts drift |
| ρ fixed at 1 | his depth of influence no longer changes with their history |
| no mirror | no co-regulation loop; contagion surface to surface |
| ζ_j fixed to hers | his hold times read as hers (mirror loss rises for distant partners) |
| need chains → registers (switch j) | **no behavioural change** (the honest prediction, CH4 O2) |
| no gap-skipping | body layers 3–4 at their priors |

---

## 11. Item 10: go/no-go checks, open parts, switches, what it cannot express

### 11.1 Go/no-go checks, each with its decision rule

All in absolute units, with person-cluster bootstrap 95 % intervals.

**Before any training.**

- **G0. Event power and cross-session pairs** (released V00 features, < $20).
  - *Check:*
    - (a) dyads with ≥ 3 repeats of an event kind (overlap onsets, laughs, answer-lag gaze withdrawals);
    - (b) cross-session repeat pairs with face features, and their gap distribution.
  - *Rules:*
    - (a) fewer than 20 dyads → counting and order tests run on lived data only; learned columns start from their structural prior.
    - (b) fewer than 100 pairs with a gap ≥ 1 day → layers 3–6 barrier priors become temperament boxes, and gap-skipping is reported as training carry-over only.
- **G3. Chain in the real kernel.**
  - *Check:* 10⁴ sampled sequences of 100 quanta at the former's amplitude 0.8.
  - *Rule:* any error → integer register (switch j) for that need. Props. 5.1–5.5 hold either way.
- **G15. Satiation unit tests** (CPU, minutes), on the built chain and formers.
  - *Check:*
    - (i) calm unsmiling attentive partner, deficit 32 → dead zone;
    - (ii) s_ans = 0, all-answer partner;
    - (iii) never-repaired hurt: time pinned;
    - (iv) alternating still face, long-run intake ratio over 60 days.
  - *Go:* (i) and (ii) ≤ 3 h at default c_j; (iii) = T_max ± 1 tick; (iv) ≤ 1.000 + 1 quantum per 60 days.
  - *Rule:* any failure is a bug; block training until fixed.
- **G1b. The covering order alone** (synthetic nested repair; CH4's next step).
  - *Task:* sequences of "matters" (keys from a vocabulary with graded overlap), hurt events with payloads, and repair events. The target at each repair is the payload that re-enters.
  - *Models:* a single covering sheet; recency-masked hard attention over unreleased items; a neural stack. Matched parameters.
  - *Test:* in distribution, and at 2× training pile depth with 3× training repair loads, including adversarial strong repairs aimed at buried items.
  - *Metrics:* order-violation rate; F1 of learned covered pairs against ground truth.
  - *Rules:*
    - Covering F1 < 0.7 in distribution → before the main run, restrict covering to person sheets (grievance and repair), as G4's fallback.
    - Attention ≤ 1 % violations under shift → the order claim rests only on the construction guarantee, and G4 alone decides its value on human data. Report that.
    - Otherwise, go.

**On a 1 % slice, one epoch, before the main run.**

- **G1. Snapping survives training, and its parts are sound.**
  - (i) fraction of body creases bistable at typical load (both barriers ≥ 5T₀);
  - (ii) log₁₀ of closed-form median hold (layers 5–6 / layers 1–2) at median training loads, with Kaplan–Meier on observed dwells as a cross-check;
  - (iii) sampled vs mean-field gap on held-out L_self;
  - (iv) need-dependent maps against a time-shuffled-stores arm;
  - (v) precision tests: u at a = 1.2 within 10⁻⁶ relative of fp64; the log-odds carrier within 10⁻⁵ relative on (1 − q) over 150 ticks.
  - *Go:* (i) ≥ 0.30; (ii) ≥ 2.0; (iii) ≤ 0.01 nats per frame; (iv) need maps better by ≥ 0.002 nats per frame, CI excluding 0; (v) pass.
  - *Rules:*
    - (i) < 0.30 → raise the depth floor and penalty, rerun once; still < 0.10 → fallback to the Kramers-gated recurrent state, reported.
    - (iii) > 0.01 → sampled phase from 50 % of training.
    - (iv) fails → freeze seek and longing couplings at a small innate prior.
    - (v) fails → fix before anything else.
- **G1c. Re-entry order, model-free.** On the slice's held-out pairs: does re-entry of an earlier expression follow the release of a later overlapping one more often than in time-shuffled controls?
  - *Rule:* if the excess is < 0 (interval below 0), covering defaults to person sheets only before the main run. Otherwise G4 decides after.
- **G2. Gradient form.**
  - *Arms:* exact-only; local floor at κ_b ∈ {6, 8, 10}; floor extended to deep layer maps.
  - *Rule:* the arm with the lowest held-out L_self among those passing G1. A floor or extension is kept only if it beats exact-only by ≥ 0.002 nats per frame.
- **G9. Instrument power.**
  - *Check:* informative mass I_t per minute on the slice's simulated live runs (agent against recorded partners), and the implied time to live_j ≥ 0.8 for an unknown partner at ρ = 0.1.
  - *Go:* ≤ 10 min in ≥ 80 % of sessions.
  - *Rule:* if not, add the two dithers; recheck. Still not → liveness falls back to the per-person prior plus the floor setting for unknown partners, reported.
- **G10. Cost.** Measured ms per step, fused and plain, on an A100.
  - *Rule:* plain > 25 ms → write the fused kernel first. Projected main run > $500 → tick 15 → 10 Hz and body width 32 → 24.

**After the main run.**

- **G4. Covering in human data.** Full model against gate off, on her expression in the 5 s after releases.
  - *Go:* ≥ 0.001 nats per frame, interval above 0.
  - *Rule:* if not, keep covering only in person sheets; if absent there too, the pin switch defaults to off.
- **G5. Learned counting.** Learned columns against a **register-plus-attention** baseline of matched parameters on n-th-event responses.
  - *Rule:* gain < 0.001 nats per frame → J's sequence priors set to zero outside the innate chains.
- **G6. Inverse identifiability.** The mirror within 0.02 nats per frame of a direct encoder. *Rule:* else add a residual direct path, with its norm reported.
- **G7. Lever moves.** *Rule:* ρ_j in (0.9, 1.1) for ≥ 95 % of ticks in ≥ 95 % of pairs → tilt fixed at 0, reported inert.
- **G8. Relief display.** *Rule:* the innate R_b finds < 50 % of a learned arm's laughter-aligned rises → the learned arm becomes switch (g)'s second setting.
- **G11. Exact zero, bitwise.**
  - *Check:* two replays of 10⁶ ticks with identical inputs, differing only in need trajectories inside the dead zone.
  - *Go:* outputs, snippets, draft choices and all state outside chains and longing sheets bitwise identical.
  - *Rule:* any difference is a bug; block deployment.
- **G13. Co-regulation and escalation.**
  - *Check:* damping ratio and cross-coupling after small perturbations; co-escalation rate after large ones; repeat pairs vs first meetings.
  - *Rules:*
    - no damping difference → g^co = 0 for adults (kept for the juvenile).
    - no co-escalation anywhere → report the lattice as morphostatic only.

**Over months.**

- **G12. Stability.**
  - *Go:* bistable fraction ≥ 0.8 × its trained value at every depth; BWT ≥ −0.01 nats per frame.
  - *Rules:* raise η_r; halve B_night.
- **G14. Age of reads.**
  - *Rule:* a deep sheet outside its pre-aged 1–99 % range for > 7 days → re-standardise from the nightly snapshot.
- **G16. Working through against covering over** (lived data).
  - *Check:* the share of warm same-content loads that cover rather than open, and whether covered grievances resurface after the consolation's hold.
  - *Rule:* none — this is a measurement of who she has become, reported to the operator.

### 11.2 Parts still partly specified

- **Pulse formers for learned columns:** thresholds learned where G0 finds recurring events. A column cannot count what no former segments.
- **The bid former's unit,** and whether P̂₀ transfers from Seamless strangers to a long relationship. It is frozen by design (R19), so it may under-count bids that are idiosyncratic to the pair.
- **c_j, T_max, η_age, κ_rep:** temperament boxes, not learned. Their months-scale effects are set by living.
- **Hand-set night rates** (sleep release, kirigami, η_r, η_w): temperament, not learned.
- **Plies:** Δ_ply regularised; whether 4 suffice is unknown.
- **Reminding constants** (c₀, τ_r, β_r): learned only through L_rel within Seamless windows. The defusing-by-count effect over months is set by living.
- **The longing sheet's write map:** learned only through L_self under the G1(iv) rule. It may be frozen at its prior.
- **Rotor tilt:** linear in hinge shapes by choice.
- **Dither forms,** if G9 needs them: two channels, ±40 ms; untested.

### 11.3 Report 24 §7 as switches

| Question | Switch | Settings and effect |
|---|---|---|
| (a) answers she provoked | s_ans ∈ [0, 1] | fraction of his identified answers (shared set) that counts; echoes never (hard mask). Changes emptying speed, never the number of quanta. **At 0 the bond is fed by contact and unprompted warmth and stays satiable (Prop. 5.4); with contact off, 0 can leave it unsatiable against an all-answer partner** |
| (b) liveness | live ∈ {off, floor ℓ_min, strict}; per-person prior {on, off} | off: a screen of him feeds the bond; floor: replays feed at ℓ_min; strict: only residual-correlated answering feeds |
| (c) one relationship changing her with everyone | cross-sheet covering and creep ∈ {0, slow-hardening, free}; trait cold column {on (default), off} | 0: person folds never cover or set body creases, and rejection sensitivity stays per person; slow-hardening; free |
| (d) a stranger's warmth | f_str ∈ {0, 0.25, 1} | weight on the company chain |
| (e) may rejection raise capacity | chain extension {off (default), on} | on: a hurt adds a quantum (capped; raises the ceiling); off: hurt only pins, for ≤ T_max |
| (f) anticipation while sated | {dead zone applies (default), bounded exception ≤ 1 quantum} | §5.7 |
| (g) complementing relationships | intake reference ∈ {relief display R_b + contact (default), learned per-person relief creases + contact, R_b only} | default: a calm, unsmiling, attentive partner satiates through contact; a non-smile answer to her smile is not warmth but still contact. R_b only: H5's setting, smile-dependent |
| (h) deployed temperament | z_temp ∈ {population mean, a chosen participant's code}; c_j, T_max boxes | the operator's choice |
| (i) budget | tick rate, body width (G10) | |
| (j) fallback | per need: two-phase chain (default) or integer register (behaviourally identical); lattice: Kramers-gated recurrent state (G1) | |
| (k) deletion | re-derive {off, on} | on: restore the snapshot before the episode, regenerate draws from Philox keys, re-run the nights; creases pointing into the span open with payload zeroed |
| — | pin {ageing, T_max box 2–30 d (default 14); until repair; off} | §5.6 |
| — | contact intake {on (default), off (ablation)} | §5.4 |
| — | longing sheet {on (default), off} | §5.3 |
| — | own words out of storage while seeking {off (default), on} | §5.3 item 6 |
| — | sleep release {low rate (default), off} | §2.5 |
| — | trusted presence by quality {on (default), off} | §5.7 |
| — | set-point shift under chronic lack {off (default), on} | §5.7 |
| — | anchor {refreshed (default), frozen first sessions} | §4.1 |
| — | co-regulation loop g^co {on (default), off} | §4.4 |
| — | coupled learning at night {off (default), on} | §6.2 |

### 11.4 What it cannot express

- **Graded moods with no fold.** Smooth drift that never crosses a barrier lives only in creep and margins.
- **Eventless states.** Counting and ordering presuppose events, and a former decides what an event is. **Uncertainty about whether something counted** has no carrier, though "nearly the n-th time" does (§2.6).
- **Intensity beyond four plies,** and repair finer than one ply per dose.
- **Opposite pulls on one need at once.** A chain has one position. A pinned grievance and a deficit coexist, and so do consolation and grievance, but "I want you and I don't" is not a second position of the bond-j chain.
- **Order between non-overlapping content,** by design. Only fold times hold it, and nothing reads them except snippets and the night.
- **A big gesture that fixes everything.** Prop. 2.3: no single repair skips a pile, and none reaches a fold buried under a pile about something else.
- **Grievance that pins intake longer than T_max without a new hurt.** The bound is a choice the operator may widen, not a fact about people.
- **His dynamics outside the family of bodies she was trained among** (ζ_j lives in the space of Seamless temperaments).
- **What he does because of her, where she was never undecided.** The instrument sees only her chance part. A fully determined exchange identifies nothing, short of dithers.
- **Learned hold times beyond the hour** (layers 3–6 are priors unless G0 finds cross-day pairs).
- **Triads, touch, interoception beyond the motor body;** words' meaning beyond their load on the utterance sheets and the spans folds point to.
- **Unlimited history.** Capacity is finite; old, shallow, unpinned folds go first.
