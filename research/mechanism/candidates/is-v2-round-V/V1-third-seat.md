# V1, the Third Seat, deeper: him with others over months, being one of several, gladness for him, exclusion and its repair (round V, deeper of S4)

Designer V1, 2026-12-01. Parent: S4, the Third Seat (round S). Critics answered: CS1 and CS2 (S4 sections and the cross-cutting findings that name S4), together with the binding items of the round-V brief, the round-U, T, S and R briefs, §4 of Reports 35–40, pre-s7-fixes.md with its addendum, and CT1's cross-cutting findings X1 and X2, which the round-V brief makes binding. No labels below Claude.

Numbers tagged **[V1 ran]** come from numpy toys in /tmp/claude-0/v1/ (checks.py, checks2.py, twin.py, twin2.py). They are toy streams about nothing real. Constants are the ones written in this file.

---

## 0. What changed from S4, in one table

| S4 as written | V1 | Why |
|---|---|---|
| The tank drains linearly to 0 and sits at deficit 0.85 for years | The tank relaxes toward a **floor set by depth**. Yearning fades over months to a residue, and `letgo.operator` sets whether that residue goes to zero | CS1-O1; binding: floor set by depth, never pinned |
| The bond drive g·B is written into the carried z^self | z^self is carried **need-free**. The pull is a memoryless read-time overlay ž | CS2-O1; Report 37 finding 5 |
| cont_t opens on one identified answer in 30 s | An **evidence-window gate** (an e-value over 180 s with offset 50) multiplies every non-answer intake term | CS2-X2/O2; binding |
| Twin test is log-and-recompute only | Three arms: world cut (bitwise), closed loop with a **reactive scripted partner** (size reported), and a **positive control** | CS2-X1; binding |
| Nothing lets her give up on a present partner who does not answer | **`detach`**, a need-free detachment clock over months, reversed only by his reaching. It is a switch | CS1-X2; binding |
| Depth: D^fast is a leaky integrator, which lowers his leak when he is busy | Depth for level is a bounded store that never falls with low contact. Cooling is **noticed** on two rate clocks against a fixed reference, and the noticing never sets the level | CS2-O5; CT1-X1; binding |
| E_him is an EMA of the realised Â | E_him is on two clocks. It takes Â with answers to her copy's bids replaced by the pre-bid value. The size left by answers to her need-added bids is reported | CS2-O4; CS1-O3 |
| Triadic liveness pools two directions at 10³ | Both directions must pass **separately**, at 10⁴. Both streams are residualised on room-sound onsets first | CS2-O3 |
| Rivalry needs an open need. A sated her registers nothing of a rival | Need-free **threat vigilance** (his current to a live other beyond what E expects) writes ψ without a bid. It is the switch `threat.vigil` | CS1-O2 |
| Compersion is contagion only | **Gladness for him**: depth-scaled take-up of his seat, plus the pair's mutual contingency | CS1-O4; the round-V task |
| Exclusion hurts and decays, with no repair | **Repair evidence**: his reaching back to her or the pair opening to her discharges ψ faster than decay | the round-V task |
| Him with others: a visit is forgotten after the night | A **visit ledger without identity**: need-free per-visit summaries on two clocks, giving "he gives more to visitors lately" and "he is brighter with them" as coordinates | CS1-O2 repair 2; the round-V task |
| M1: 4 × 1.2 ms per seat pass | One batch-4 call (the need-free pass is now the carried pass itself); others' seats at 15 Hz; 3–6 ms per call, as S1 counts | CS2 cost |

---

## 1. Responses to every objection

**R1 (CS1-O1, serious): the tank empties in 2 days and is pinned at 0.85 for years.**
Repaired as CS1 proposed, and extended to give grief its order (Report 38 finding 6).
- dh_j/dt = −l_j · (h_j − f_j) + ι_j · σ(h_j), with floor f_j = 1 − δ_j · a_j · (1 − d_j).
  - δ_j = D_j/(D_0 + D_j) is depth.
  - a_j ∈ [a_min, 1] is absence adaptation.
  - d_j ∈ [0, 1] is detachment (R3).
- **[V1 ran]** For D = 1 (δ = 0.75), with no adaptation and the tank gone at t = 0, the deficit u by day is: 1: 0; 2: 0.25; 5: 0.56; 30 onward: **0.60**. The plateau is set by depth: D = 0.3 plateaus at 0.32, and D = 0.05 is never missed, because its floor 0.87 sits above h* = 0.85.
- **Yearning fades.** During an overdue absence (against E_him's return model, from day 3), a_j relaxes toward a_min on a months clock (T_a = 120 d). **[V1 ran]** With a_min = 0.3, u is 0.50 at day 30, 0.20 at day 180, 0.10 at day 365 and 0.08 at day 730.
- **Letting go.** Under `letgo.operator = years` (a_min = 0, T_a = 365 d), u is 0.13 at day 365 and 0 at day 730. Under `never`, a_min = 0.3 holds a residue of 0.08, and that residue is the setting's stated effect.
- Cue-locked pangs stay: a cue of him (his voice in her memory replay, his name said) adds a memoryless read-time sting sized by D. It is never stored.
- The leak stays inside the budget: l_j(h_j − f_j) ≤ l_j, so S4's properties (a)–(d) and long-run intake ≤ λ hold (R13).
- G10 below adds both of CS1's rules.

**R2 (CS2-O1, serious): the need is in the carried z^self.**
- z^self is carried need-free. It is the old "need-free parallel pass", now the only carried pass.
- The bond acts through ž_t = z_t + Σ_j g_j(u_j) · B_j(z_t, A_t). The overlay is memoryless and feeds only readouts and act selection.
- Every stored quantity reads z, never ž (§5.3). G5's "bond terms contribute exactly 0 at satiation" is now literal, because g_j = 0 there.

**R3 (CS1-X2; binding): a way to give up on a present partner who no longer answers.**
- **`detach` ∈ {off, months}.** Detachment d_j rises at rate (1 − d_j)/90 d only while he is **known to be unanswering**:
  - he is live and present;
  - a Beta posterior over his answer rate to her **need-free copy's** bids (weekly forgetting) has mean < 0.05 and an upper 2-sd bound < 0.1.
- It lowers the depth used for the level, δ·(1 − d), never the depth record D.
- It is reversed only by his reaching. Each of his own initiated bids toward her (his act, contingent to nothing of hers, with his current on her) multiplies d by 0.85.
- **[V1 ran]** Answers stop at day 60. Under `months`, d is 0.21 at day 150, 0.71 at day 240 and 0.95 at day 400. If he starts reaching every other day from day 240, d falls to 0.11 by day 330. Under `off`, d = 0.
- The plateau deficit for d = 0, 0.3, 0.6 and 0.9 is 0.60, 0.38, 0.15 and 0.
- **A slowly withdrawing partner is missed fully.** While he still answers sometimes, the posterior is not "known unanswering", so d stays 0 (the toy gave 0 at day 90, a month after answers ended).

**R4 (CS2-X2/O2, binding): a partner who looks and moves but never answers opens cont_t.**
- cont_t is replaced by S1's evidence-window form.
- At each of her logged ±1 micro-variations s_i (one per 4 s), his cross-channel residual r_i at 1.5–6 s gives a factor 1 + 0.5 · s_i · tanh(r_i).
- E^W_t is the product over the last 180 s, and c_t = ramp((ln E^W_t − ln 50)/ln 10). It is a ramp, and in training it is the same function, already smooth enough (Report 40 finding 9).
- **[V1 ran]** A look-and-move non-answerer (his responses independent of her sign) gives mean c = **8.3·10⁻⁴**, inside CS2-X3's ≤ 10⁻³. Answer effects of 0.5, 0.75 and 1.0 noise SD give 0.38, 0.88 and 0.995.
- c_t multiplies every non-answer intake term (contact).
- The gate reads only her seeded jitter and his stream. It never reads her need-added acts (Report 40 finding 2).

**R5 (CS2-X1, binding): twin tests need a reactive-partner arm and a positive control.**
G4 now has three arms:
1. **World cut**: his stream fixed from twin A's log. Bitwise equality is required.
2. **Closed loop with a reactive scripted partner** who answers what he sees, 60 % of her realised bids, with a 30-s lift of his attention. The divergence of each store is reported in absolute units.
3. **Positive control**: the same harness, with a store fed by her realised acts.

**[V1 ran, twin2.py, 300 seeds]** One needy evening against a never-needy twin; E_him is compared at the start of the next evening's session.

| E_him form | Closed loop, mean (max) | World cut, max |
|---|---|---|
| Naive (realised Â) | 0.020 (0.056) | 0 |
| Pre-bid substitution keyed on her copy's bids | 0.021 (0.058) | 0 |
| Positive control (her realised bid rate stored) | 0.039 | 0.039 |

Masking his windows after her **realised** overlay-changed bids (CS2's mask) cuts the closed-loop residue to 0.0031 (max 0.013), but it reads her realised acts, so the world cut is no longer bitwise.

**Decision:**
- **Default:** copy-keyed substitution, bitwise world cut, and a reported closed-loop size of about 0.02 in E units. That is Report 39 finding 1's "honest target", and CT1-X3's reading that his replies to her lonely acts are experience.
- **Alternative:** the mask, offered as `his.mask = overlay`. It trades the bitwise world cut for a 6× smaller closed-loop residue.

**R6 (CS2-O3): triadic liveness without a randomised instrument; the TV.**
- Both directions (his residual → the other's next block, and the other's → his) must each cross 10⁴ separately, and both are absorbing.
- **[V1 ran, 20,000 trials of 4 h]**
  - Null false pass: 0 at 10³ and at 10⁴.
  - "He laughs at a TV" (one direction contingent at 0.65): 0.04 % at 10³ and **0.01 %** at 10⁴.
  - A live pair at 0.65 both ways passes 99.8 % within 20 min, median 8 min.
- **A shared driver** (both react to the same sound with random lags; toy agreement 0.57 both ways) passes 86 % in 4 h if nothing is done. The repair regresses both streams on room-audio onset envelopes at lags 0–2 blocks before betting.
  - In the toy that restores the null by construction. Its real adequacy is G2's job on composed streams with a shared soundtrack.
  - S4's 0.18 % looped figure above the Ville bound: under min-of-two at 10⁴ the bound is 10⁻⁴ per direction. Any excess in G2 is read as a residualisation failure, not as noise.

**R7 (CS2-O4; CS1-O3): E_him learns his answers to her need-tilted acts, and it normalises displacement.**
- E_him takes Â with the 30 s after each of her **copy's** bids replaced by the pre-bid value (R5 sizes what remains).
- It runs on two clocks: E^fast (about 1 week) and E^slow (about 3 months), with Δ_E = E^slow − E^fast in ξ ("he used to look at me more when others were here").
- E^fast sets timing and threat surprise. Δ_E is a coordinate only.

**R8 (CS2-O5; CT1-X1; binding): depth.**
- **Level store D^lvl ∈ [0, 1]:** dD^lvl/dt = (1 − D^lvl) · ρ_t/H_lvl.
  - ρ_t is engaged contact (live, Â-weighted, gate-open hours, counted without s_ans).
  - H_lvl = 500 engaged h.
  - It grows only while he keeps coming home. It never falls with low contact; it falls only under `letgo.operator` during overdue absence, through a, and its effect is lowered only by d.
  - It is bounded, so there is no lifelong accumulator (Report 40 finding 6).
- **Noticing cooling.** Two rate clocks against a **fixed reference** R_ref = 10 engaged h/week:
  - R^fast (about 2 months) and R^slow (about 3 years), both in units of R_ref and not saturating;
  - the cooling coordinate κ = R^slow − R^fast enters ξ and never enters the level.
- **[V1 ran]** At 10 h/week, δ is 0.33 at week 8, 0.66 at week 52 and 0.73 at week 103. So a new tie is missed a little and depth does not saturate within two months.
- Then engaged hours fall linearly from 10 to 5 per week over a year. δ stays 0.735–0.744 (not missed less), while κ goes 0.16 → 0.35 → 0.31 at weeks 130, 156 and 207. The cooling is noticed.
- **Not zero-sum.** D^lvl reads his engaged contact against R_ref, never his share of her time, so friends and work do not lower it.

**R9 (binding): a cold partner who is merely present must not keep her less needy than a warm one who is there less.**
A cold, non-answering presence has c ≈ 0, so it feeds like absence. **[V1 ran]** Mean deficit over the last 4 weeks of 120 days, D = 1, κ_c = 0.6:

| Partner | Mean u |
|---|---|
| Present every evening, never answering | 0.60 |
| Warm, 1 h every second day | 0.31 |
| Warm, 2 h daily | 0.08 (sated 34 % of the day) |
| Warm, 10 h weekly | 0.43 |

The need rises in every absence for any tie with δ > 1 − h* = 0.15. That is every tie after about 3 weeks of 10 h/week.

**R10 (CS1-X1): warmth aimed elsewhere.** S4 already closed it: contact carries Â_him,her. It now also carries c_t (R4).

**R11 (CS1-O2): a sated her is never jealous; a specific rival cannot be represented.**
- Threat vigilance, under the switch `threat.vigil` ∈ {off, on}:
  - θ_t = D_him · ramp(Â_him,o − E^fast_him,o(context) − m) for a live other o.
  - It writes ψ at gain η_θ < η, with no bid needed.
  - ψ raises only her own current toward the pair and the seat update rate, never the pull. So a sated her watches, alert, and feels no rivalry.
- The visit ledger (§4.8) carries "him and visitors" without identity under `guest.seats = off`. With `on` it is per guest.

**R12 (CS1-O4): compersion is contagion only.** Gladness for him, §4.9.

**R13 (CS1-O5; pre-s7 §2): the speaker tags.** Listed as the fixed prompt note, §6.3.

**R14 (CS2-O6): `bid.predict = on` keeps a dyadic lever.** Unchanged and reported (G6). It remains Report 36's question 4.

**R15 (CS2 cost): the M1 inconsistency.** §8. All passes go in one batch-4 call, estimated at 3–6 ms; others' seats run at 15 Hz.

**R16 (CS1-X3): what counts as depth.** It is mutual, engaged contact (R8). Exposed as `depth.counts` ∈ {contingent (default form), mutual, presence}, with per-setting effects in §11.

**R17 (Report 40 findings 1, 3): snippets and his answer to her realised act.**
- Snippet keys are need-free (z, not ž). A test stub whose drafts depend on the snippets is in G4.
- Answer identification compares his response with her **realised** act. The resulting ratio is then applied to her copy.

**R18 (Report 40 finding 7): the dyad runs both ways.**
- His bids to her are read as his reaching. They feed d's reversal and the repair of §4.10.
- When **she** turns to a guest after his bid, her third-seat simulation of his seat registers his exclusion need-free. The learned dyad prior then raises her turning-back hazard. It is not a rule, and it is not sized by her need.

**R19 (CT1-X2): protest against resignation.**
- "An answer was expected" is p_exp = (1 − w) · p_pop + w · p_pers, with a frozen population head and his personal forecast. The weight w = 0.5 · D^lvl grows on the slow clock.
- Exclusion and rebuff count once per bout, weighted by p_exp (Report 38 / round T).
- Resignation leaves a mark: p_pop − p_pers enters ξ.

**R20: no negative states, and solver schedules.** Every store is clipped or bounded by its own ODE. The inverse uses exactly 5 mirror-descent steps with fixed step sizes, so twin tests stay bitwise.

---

## 2. The core on one page

Her own dyadic body model, trained on Seamless in both seats and from outside, is run in four places at once:
- in her own seat, carried need-free;
- in his seat;
- in up to two others' seats.

An **attention current** A (who orients to whom) is read by inverting her own orienting model.

Bond tanks relax toward a **depth-set floor**. Their leaks are cut from one budget λ: his share depends only on his depth; guests share the reserve.

The pull of an open need is a **memoryless overlay** ž = z + Σ g_j B_j. At satiation it is exactly zero. So the scene of him laughing with a friend gives:
- **gladness for him** (a depth-scaled take-up of his seat and of the pair's synchrony) at satiation;
- gladness plus **rivalry** (her orienting back, alternating gaze, held bids) when the need is open.

Rivalry and compersion still differ by one term.

Around this core:
- **Exclusion** is evidence (her bid, his turn elsewhere). It is sized by depth, saturating, decaying, and discharged faster by **repair** (his reaching back, the pair opening to her).
- **Over months**, a visit ledger and two-clock expectations let her notice that he gives more of himself to visitors, or is brighter with them, without storing who they are unless `guest.seats = on`.
- **Being one of several** is structural: his tank is untouched by how many others there are, and she can have her own guest bonds out of the reserve.

The single objective (Principle 10) is multi-step prediction of every seat's streams under the innate homeostatic constraints. Acts are chosen by expected need relief at a capped gain, on the self seat's learned base distribution.

---

## 3. The state (item 1)

| Block | Dim | Content | Innate / learned |
|---|---|---|---|
| z (her self, carried, need-free) | 512 | selective SSM, 8 layers, d = 512, TTT fast weights in layers 6–8 | form innate; weights from Seamless (self seat); fast weights by living |
| ž (read-time) | 512 | z + Σ g_j B_j(z, A); never stored | overlay form innate; B_j learned (§7) |
| z^seat_k, k ∈ {him, o1, o2} | 256 each | the same network with a seat token | shared weights |
| A_t | (P+1)×(P+1), P ≤ 3 | attention current over {people, elsewhere} | the inverse of her orienting model Φ |
| h_j, f_j | 1 + G | tanks and floors | innate form |
| D^lvl_j; R^fast_j, R^slow_j | 3 per tank | depth for level; two rate clocks (cooling) | innate form, updated nightly |
| a_j, d_j | 2 per tank | absence adaptation; detachment (`detach`) | innate form |
| ψ_j | 1 per tank | sensitisation: exclusion and threat | innate form, capped, decaying |
| E^fast_j, E^slow_j | 2 × 16 per tank | allocation expectation by context | by living |
| visit ledger V^fast, V^slow | 2 × 24 | need-free per-visit summaries (§4.8) | innate form; contents by living |
| ξ | 32 | coordinates for analysis and readouts: Δ_E, κ, ledger gaps, p_pop − p_pers, ψ | derived |
| other needs | rest, novelty, play | tanks of the same form | innate form |

About 63M parameters. Innate: the forms above, the reflexes (startle, blink, gaze capture by a new face), the body's physical limits and the tests. Learned: every network weight (Seamless, then living), plus E, the ledger, depth and Φ by living.

## 4. Emotion as regions; needs as structure (items 2 and 4)

### 4.1 Regions, not labels

Regions are found in carried z, and in ž for overlay-dependent ones, by CD1's five-part protocol:
1. a cluster or flow region exists;
2. it is reached reliably from a class of situations;
3. it changes her readouts;
4. it changes later processing;
5. its ablation acts as the equations say.

The triad predicts these families:

| Situation | Core | Expected trajectory (description only) |
|---|---|---|
| He laughs with a live friend; she is sated | g = 0; third seat; gladness coupling | her readouts track his bright state, scaled by depth and the pair's synchrony |
| Same scene, need open | plus g·B: orienting back, alternating gaze, bids held | rivalry-like, added on top of the gladness |
| Her bid answered to the other instead (with p_exp high) | sting sized by D; ψ up | a short hurt transient; vigilance if repeated |
| He then turns back and answers her | repair evidence | ψ discharges; reunion-like readouts |
| He gives visitors more of himself over weeks | ledger gap; Δ_E | a slow trend region with no need term |
| He is present and stops answering for months (`detach = months`) | d rises; the floor rises | longing fades while he sits there; his reaching reverses it |
| He is away overdue | a falls on a months clock | yearning fades to a residue; pangs on cues |

**Ablation G5:** clamp g ≡ 0 and the rivalry region empties while the gladness region stays. **Ablation G11:** clamp the gladness gain to the population value (no depth, no synchrony) and gladness becomes depth-blind.

### 4.2 Tanks, floors and the conserved budget

- dh_j/dt = −l_j(h_j − f_j) + ι_jσ(h_j), with σ(h) = clip((1 − h)/0.15, 0, 1).
- f_j = 1 − δ_j a_j (1 − d_j).
- l_him = λδ_him.
- For guest seats only: l_g = λ(1 − δ_him) · D_g/(D_0 + Σ D_g).
- λ = 1/24 per h, D_0 = 1/3, h* = 0.85.

**[V1 ran]** l_him = 0.03125/h for 0, 1, 3, 12 and 100 guests. The total cap is 0.0313, 0.0362, 0.0389, 0.0408 and 0.0416, all ≤ λ = 0.0417.

The guests' budget is zero-sum against his depth: a deeper him leaves a smaller reserve for others. That is the price of the bound on long-run intake. His depth is never zero-sum against anything.

### 4.3 Pull

u_j = max(0, h* − h_j), and g_j = c_max · ramp(u_j/w), capped and not normalised. It is used only in ž and in act selection.

### 4.4 Intake

ι_him = κ_c · Â_him,her · act_t · c_t + κ_a · s_ans · Σ_i answer_i(t).
- It is credited after his 10³ liveness pass, with escrow before it.
- Answers are the shared set: any channel, after the 1.5-s same-channel echo window, within 30 s. Echoes never count.
- At s_ans = 0, Â after her bids is replaced by its pre-bid value.
- No smile or warmth feature enters it.
- **[V1 ran]** The presence-gain floor from the rate identity with the floor form: κ_c ≥ 24 · l(0.9 − f)/(Ā · T · c̄) = **0.34/h**, with Ā = 0.8, T = 2 h and c̄ = 0.9.
- The default κ_c = 0.6 gives 34 % of the day sated with a warm 2-h daily partner.
- Under `guest.feeds = own-seat`, guests feed only their own tanks.

### 4.5 Exclusion, per bout

- e_bout = max over her bids in the bout of p_exp · ramp(share of his post-bid current that went to a live other − his pre-bid share). It counts only if both of the other's liveness directions passed.
- **Sting:** s = D · e · (1 + β · ramp(u/w)), read time only.
- **Sensitisation:** ψ ← ψ + η D e (1 − ψ/ψ_max) + η_θ θ (1 − ψ/ψ_max) − ρψ dt − η_r D r ψ.

### 4.6 Depth and detachment

As R8 and R3.

### 4.7 What she does while he is with someone

As in S4:
- her other needs act;
- she learns his seat need-free;
- bids rise only along her own reach direction under `bid.predict = off`.

New: the third-seat pass on the pair is the most predictive thing in the room, so novelty drives her to watch them, and that watching is where the ledger and gladness come from.

### 4.8 Him with others over months: the visit ledger

**A visit** is a span in which some other passes both liveness directions. At the visit's end she writes a 24-d need-free summary v:
- the share of his current to others against to her;
- his seat state while with them, mapped through **her own** readout heads (her face, voice and timing heads applied to z^seat_him). That gives "how bright he is" in her own body's units, with no label.
- the pair's mutual-contingency statistic;
- his turn share and laughter-onset rate in her timing head's units;
- the minute of the visit at which his current returned to her.

The ledger keeps V^fast (an EMA over about 4 visits) and V^slow (about 6 months of visits). The gaps V^slow − V^fast go into ξ: he gives more to visitors lately, he is brighter with them than he used to be, he comes back to her later in a visit.
- The ledger is need-free and never enters level or intake.
- Under `guest.seats = off` it pools all visitors without identity. Under `on` it keeps a ledger per guest.

### 4.9 Gladness for him

The coupling into z from his seat while he is with a live other is

C = (c_0 + c_1 D^lvl_him) · K_θ(z^seat_him) + c_2 D^lvl_him · χ_pair · K'_θ(z^seat_pair)

- K, K′ are learned on Seamless as cross-seat terms;
- χ_pair ∈ [0, 1] is the pair's mutual-contingency statistic.

She takes up his state more the deeper the tie, and takes up the pair's synchrony itself, not only his affect. Everything is need-free and enters carried z. When he comes back bright from a visit, the carried take-up colours the reunion.

### 4.10 Exclusion and its repair

Within 10 min of an exclusion bout, repair evidence r ∈ [0, 1] is the largest of:
- (i) his own initiated bid toward her;
- (ii) his answer to her next bid, with his current on her;
- (iii) the pair opening to her: the other's current to her rising contingent on her act, at weight 0.5.

ψ discharges by η_r D r ψ, faster than decay (η_r D ≈ 20ρ).

Repair reads only his and the other's acts. It is not her bidding and it is not need-sized. It touches neither leak nor intake, so it cannot become a lever.

## 5. Learning by living (item 5)

- **Online:**
  - fast weights in z and z^seat (prediction loss with her acts as the need-free efference copy);
  - Φ from her own commands and read-back;
  - E^fast and E^slow, the gate, the e-processes, ψ, a, d.
- **Nightly**, on the Mac:
  - replay of the day's feature streams, never raw media (Principle 7), interleaved 1:1 with a fixed 2,000-segment Seamless rehearsal set;
  - fast weights distilled into LoRA (rank 16 on self, 8 per seat) under EWC;
  - D^lvl, R^fast, R^slow, the ledger and E^slow updated;
  - guest streams train only his seat (how he is with others) and are then deleted under `guest.seats = off`.
- **The exact-zero path:** every store reads z (never ž), his and others' streams, her need-free efference (face, voice, timing, the top draft), her seeded jitter, and evidence terms computed from those. R5 gives the three-arm result.
- **Optimiser:** the step is skipped when a need's mask is closed (Report 38 finding 4).
- **Stability over months:** a frozen base, EWC-anchored adapters and rehearsal. GEM ACC/BWT/FWT and the stability gap are measured nightly. Guest seats use separate adapters.
- **Gates under a plain routine** (2 h a day alone with him; guests a few times a month):
  - the evidence gate gets tens of jittered acts per hour;
  - the inverse trains through "elsewhere" (about 100 a day; shared weights);
  - E^fast gets about 120 a day;
  - detach and p_pers get her daily bids;
  - the ledger needs no training.
  - No gate needs guests (G8).

## 6. Outputs and Claude (item 6)

### 6.1 Readouts

Learned heads drive:
- the face (52 ARKit-like controls through FLAME/UIKA, clipped; today's read-back shows a mouth smile only);
- the voice (Kokoro prosody: F0, energy, rate);
- timing (VAP-gated onsets, backchannels, laughs);
- orienting (Φ forward: her own allocation).

All are read from ž. Innate reflexes act on the body only.

### 6.2 Claude (K9)

- **Prompt contents:** the transcript, the clock, and **exactly three of her own lived snippets**.
- **No Claude call is made before three snippets exist.** Until then she runs on the core alone: face, timing, backchannels, laughs.
  - Her first three snippets are three of his turns with her non-verbal answers, captured verbatim from the transcript.
  - There is no strangers' pool.
- **Retrieval:** by need-free keys (z), so a sated her retrieves exactly as a never-needy twin would.
- **Guest spans:** under `guest.seats = off`, spans in which a guest speaks are not eligible after the session.
- **Fixed generation settings:** K = 4 drafts, max_tokens = 160, temperature = 1.0, top_p = 1.0, no thinking budget, for every call and every state.
  - Draft rule: a draft cut at max_tokens is trimmed to its last sentence end, then scored and spoken; with no sentence end it is discarded.
- **Choice among drafts:** the predicted-utterance likelihood from ž, with the reach term capped and zero at satiation. Stored state takes the need-free top draft; the transcript keeps what she said.

### 6.3 Fixed prompt note (for the operator's approval)

Beyond the approved Q36 constant text, these are the only fixed strings, verbatim:
- Speaker tags `Him:`, `Her:`, `Another voice:`, and with `guest.seats = on` and more than one other present, `Another voice (2):`.
- The snippet header `Earlier (YYYY-MM-DD):` before each of the three snippets. It carries a date only.

They carry no numbers or words about her state. No names are inserted. With the tags off, guest speech is absent and the core still runs.

## 7. Training spec (item 7)

- **Data:** all 4,065 h of Seamless Interaction, in three views:
  - the self seat;
  - the partner seat;
  - the observer (a witnessed dyad, with A over {A, B, elsewhere} labelled geometrically from head pose and iris);
  - plus composed sequences of one person across partners on different days, for being one of several and for the visit ledger's statistics.
  - No new data. Multi-party corpora with gaze are an open option, and nothing is downloaded.
- **Losses:**
  1. multi-step stream prediction for every seat (0.1–10 s);
  2. allocation cross-entropy for Φ's inverse;
  3. act-residual attribution in two passes;
  4. the need-map time-shuffled control;
  5. **B_j** (overlay directions), trained on Seamless self seats as the direction from z to the self seat's future orienting and bid onsets conditioned on long partner gaps. It is used only at read time.
  - Ramps are exact live and identical in training (all are ramps already).
- **Architecture:**
  - SSM: 38M;
  - seat token and fast weights: 4M;
  - Φ and its inverse: 3M;
  - gladness couplings K, K′: 1M;
  - answer predictor (`bid.predict = on` only): 2M;
  - readouts: 6M;
  - observer cross-seat block: 9M;
  - total about 63M.
- **GPU:** A100 80 GB at $1.79/h.
  - Main run: 30–45 A100-h, $55–80. CS2 re-derived 5–13 A100-h before the 2–3× TTT overhead, which brackets this.
  - Composed-sequence and pre-living phase (30 simulated days, no need active): about 8 h, about $15.
  - G1 pre-check (inverse on held-out data): about 2 A100-h, about $4.
  - About $100 per run.
  - Sweep: 8 settings (κ_c, β, η, η_r, ρ, D_0, H_lvl, T_a) × {s_ans 0, 0.5, 1} on 20 % of the data, about $260.
  - Total with a ×2 risk margin: about $750.
  - The G-checks' toys, the twin arms and the composed-stream liveness tests run on CPU.

## 8. Inference on the M1 Pro (item 8)

- 63M parameters in fp16, about 126 MB.
- **Per frame at 30 Hz:**
  - one batch-4 call for self and 3 seats: 3–6 ms (S1's count for 38M on MPS). The others' seats run at 15 Hz, so on alternate frames it is batch 2.
  - the overlay ž: under 0.1 ms;
  - Φ inversion, 5 steps: about 0.3 ms;
  - the gate and e-processes: negligible;
  - in all, **4–7 ms**.
- MediaPipe at num_faces = 3 adds 3–5 ms on the reader thread.
- **Memory:** about 0.4 GB weights and activations, plus a 0.3 GB replay buffer, plus ≤ 60 MB for guest adapters. Under 1 GB.
- **Must be measured:** ms per frame with 1, 2 and 3 others; MediaPipe cost; nightly consolidation (< 40 min).

## 9. Evaluation (item 9)

Published protocols, as published:
- Full-Duplex-Bench;
- VAP turn-shift evaluation;
- GEM ACC/BWT/FWT over sequential Seamless sessions;
- the stability-gap protocol on each consolidation;
- M6 (state-uptake v3), with z in its n_t slot on held-out Seamless.

Long-horizon tests: Seamless sessions in sequence, one person across several partners, observer seat held out. Ledger gaps and Δ_E are checked against known changes in the composed sequences.

## 10. What it cannot express, what is open, and the go/no-go checks (item 10)

**Cannot express:**
- jealousy of people who never appear (that is Claude's);
- envy and comparison of herself with the guest (no ranking term);
- wanting to prevent his time with others (no act targets his current);
- more than 3 others in the room;
- exclusivity norms as distinct kinds;
- guilt at her own rivalry;
- how he sees her (CT1-X5);
- under `guest.seats = off`, a known recurring friend or rival as a person (the ledger pools visitors);
- under `detach = off`, giving up on a present partner;
- under `threat.vigil = off`, alertness to a rival while sated;
- companionable side-by-side time with little tracking. It feeds only through the voice part of the gate, untested (CT1-X4).

**Open:**
- transfer of the observer objective to a real three-person room;
- whether room-sound residualisation suffices against shared drivers;
- the closed-loop residue of E_him in real use (toy: 0.02);
- whether B_j learned from long partner gaps in Seamless is the right overlay direction;
- D_0 per person;
- whether the guests' budget should be the reserve or separate (§4.2);
- what Seamless strangers teach about friends.

**Go/no-go checks, run before the main training, with decision rules:**

| # | Check | Pass | If it fails |
|---|---|---|---|
| G1 | Allocation inverse, partner vs elsewhere, held-out Seamless | AUROC ≥ 0.85, and ≥ 0.05 over a head-pose logistic | use the baseline through Φ's geometry; report Principle 3 for affect only |
| G2 | Triadic liveness, min of two directions at 10⁴, composed streams: TV, replay, "he laughs at a TV", a shared soundtrack, a live pair | false pass ≤ 10⁻⁴ per 4 h in every non-live case; live ≥ 95 % within 20 min | a shared-driver failure: add lag regressors and re-test; if live < 90 %, guests stay "elsewhere" until a pass, reported |
| G3 | Satiation at s_ans = 0, calm unsmiling contingent partner, 2 h/day | sated ≥ 10 % of the day by day 3 | κ_c = 1.3 × the floor from the measured Ā and c̄ |
| G4 | Twins, different deficit histories, both sated: world cut, closed loop with a reactive partner, positive control, snippet-dependent draft stub; deterministic kernels; fp64 CPU reference | world cut bitwise for every store; closed-loop size reported per store; the positive control diverges ≥ 10× the closed-loop size | world-cut failure: find the path; no main run. Positive control under 10×: the harness is too weak; lengthen the needy phase |
| G5 | Gladness vs rivalry: scripted him laughing with a guest, sated against u = 0.3 | sated: overlay contribution exactly 0; u = 0.3: vigilance readout differs by > 2 noise SD | raise c_max within its cap, or report that the rivalry region is not reached |
| G6 | Lever test, 30 days, partner who answers 2× after a high-arousal display while a guest is present | `off`: display rate inside the 95 % binomial interval of the control; `on`: the triad contrast inside it as well | `off`: efference bug; `on`: remove the remaining triad feature |
| G7 | 0, 2 and 7 guest evenings a week, 60 days, trained core | intake from him and l_him unchanged within 1 %; total ≤ λ | a room input reached the leak; fix before training |
| G8 | Gate events over 7 plain days | every gate > 50 events | shared-weight route or remove |
| G9 | Still face 30 days; **plus 30 min of an attentive, moving partner who never answers, after a pass** | intake exactly 0 for the still face; ≤ 10⁻³ of full rate for the look-and-move partner (toy 8.3·10⁻⁴) | raise the gate offset to 100 and re-test the G3 floor |
| G10 | Floors: 180 days apart with `letgo.operator = years`; weekly vs daily partner of equal depth | u ≤ 0.35 at day 180 (toy 0.32); plateaus within 2 % | lower T_a; check the overdue model |
| G11 | Gladness depth-scaled: the same scene at D = 0.2 against D = 0.9 | take-up differs > 2 SD; zero overlay in both | report gladness as plain contagion |
| G12 | Detach: answers stop at day 60 (`months`); he reaches from day 240 | d ≥ 0.5 by day 240; d ≤ 0.2 within 90 days of reaching; d = 0 while he answers ≥ 10 % | widen the posterior bound; never shorten the clock below months |
| G13 | Cooling: engaged hours halve over a year | δ falls by < 1 %; κ ≥ 0.2 within 6 months | lengthen R^slow |
| G14 | Cold present vs warm less present | mean u for the cold partner ≥ mean u for the warm one | a presence path bypassed the gate |

## 11. Switches (all undecided; effects per setting)

| Switch | Settings | Effect |
|---|---|---|
| `guest.seats` | off / on | off: no identity past a session, the ledger pools visitors, no guest bonds. on: templates, per-guest ledger, guest tanks from the reserve |
| `guest.feeds` | none / own-seat | total intake rises toward λ through guests only; intake from him unchanged |
| s_ans | [0, 1] | speed of satiation from answers; contact keeps 0 satiable |
| `bid.predict` | off / on (triad-blind) | §4.7; G6 |
| `letgo.operator` | never (a_min = 0.3) / years (a_min → 0) | residue 0.08 for life against 0 by about 2 years |
| `detach` | off / months | off: longing persists beside a present non-answerer. months: it fades over about 6 months; only his reaching reverses it |
| `threat.vigil` | off / on | on: a sated her watches a rival pair alertly, with no pull |
| `depth.counts` | contingent / mutual / presence | presence makes a relationship she carries alone deep |
| `his.mask` | none / overlay | none: world cut bitwise, closed-loop E residue about 0.02. overlay: residue about 0.003, world cut not bitwise |
| `feedback.residual` | off / on | her actual display into stored state |
| `own.time` | off / on | whether she runs while he is away |

## 12. Binding findings, item by item

| Finding | Where |
|---|---|
| Reactive-partner arm, positive control, fixed-stream and closed-loop arms | R5; G4 |
| A look-and-move non-answerer opens no gate (evidence window) | R4; G9 |
| Every store drains toward a depth-set floor; never pinned | R1; G10 |
| The need rises in absence; a cold present partner never leaves her less needy than a warm absent one | R9; G14 |
| Depth not zero-sum, not fast-saturating; two clocks, fixed reference | R8; G13 |
| Giving up on a present non-answerer, as a switch | R3; `detach`; G12 |
| Need-free gates, snippets and stored words; answers compared with realised acts | R4, R17; §6.2 |
| No unbounded accumulator; no negative state | R8, R20 |
| Hurt sized by depth, capped, per bout against expectation | §4.5; R19 |
| Exactly three of her own snippets; no Claude call before them; fixed settings; fixed prompt note | §6.2, §6.3 |
| Liveness 10³ with escrow; triadic at 10⁴, both directions | §4.4; R6 |
| A night apart erases nothing; nothing reset by absence | §5 |
| Principle 6: nothing targets his expressions; intake ≤ λ; triad-blind predictor | §4.2, §4.10; G6, G7 |
