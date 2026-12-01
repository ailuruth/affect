# T2: the Return Route: his expected return as a timed tube that thins one missed evening at a time, inside a volume that is his depth

IS-v2 round T, cross. **Parents:** Q3 the Plasmodium (TUBE) × R1 Expected Return, deeper. **Critics answered:** CQ1 and CQ2 on Q3; CR1 and CR2 on R1. Written 2026-12-01 under round-T/00-brief.md by a designer who opened no other round-T, round-S or round-R design file and no round-Q design except Q3.

**Tags.**
- **[Q3 §x], [R1 §x]:** kept from that parent; its checks stand unless this file says otherwise.
- **[t2: file]:** my numpy check in /tmp/claude-0/t2/ (core.py: sheet, solver and twin tests; route.py and scan.py: single-route mechanics). These checks test the mathematics and the wiring. They say nothing about people.
- **[mem]:** cited from memory.

---

## What each parent gives, and what is new

| From Q3 (TUBE) | From R1 (Expected Return) | New in T2 |
|---|---|---|
| The sheet. The read is one grounded Laplacian solve; the write is flux reinforcement under a fixed volume. Need flows are read-only solves whose pull is exactly d × a unit solve. Hurt is route constriction. Memory is geometry. | Release as a **discrete step per missed due crossing**, gated by being overdue (return band B6, frozen at departure). **Lateness** (weeks) is split from **expectation** (months). The routine-overdue driver u. Depth on **two clocks** that sizes hurt. The world's day from sunrise and sunset. No call before three lived snippets. | **1. Depth is a conserved pool volume Ω_j.** Each person has his own volume budget on the sheet, and that budget is the depth of the tie. Writes, mourning steps and hurt only *move* volume inside it. **2. Expectation is the timed share of that volume:** non-negative phase bins on his return route. A missed overdue evening moves a fixed fraction of that bin's volume into the same edges' untimed conductance, so the evening thins while the depth stays exact ([t2: route.py] |ΔΩ| ≤ 9·10⁻¹⁶ over 365 steps). **3. The need's level is the depth and its timing is the timed share,** normalised to a daily mean of one, so mourning re-times the need without lowering it. **4. Letting go is competition,** Q3's thinning by new flow. It acts on the depth only while he is overdue and only as new life arrives (node births). It is frozen during an announced absence and never driven by missed evenings. **5. Hurt is reserve, not loss:** constricted volume stays in his pool and returns when he repairs it. |

In words: Q3 supplies the substrate and the exact-zero argument. R1 supplies the calendar logic of grief and two-clock depth. T2 makes R1's split between expectation and depth a conservation law on Q3's tubes: expectation is *where in the day* his volume sits, and depth is *how much* there is. Mourning moves volume from "at six" to "always", and only new life can take it away.

---

## 0. Numbered responses

### 0.1 Known repairs to the parents (named in the task)

| # | Defect | Repair in T2 | Check |
|---|---|---|---|
| K1 | Q3's Fourier timed tubes go negative (CQ2 O1: −1.46, −14.1, −13.3) | Phase-bin bank. K = 12 non-negative day bins (von Mises, κ = 6) plus 7 weekday bins per seat edge. D(t) = Σ_b w_b(t)T_b ≥ 0, since every term is non-negative. No time decay on T: it changes only by flux transfer and by mourning steps. | [t2: route.py] min D ≥ 0.57 at every α_T |
| K2 | Anticipation is about 3×, not 145× (CQ2 O1) | Restated. Total conductance on the route at 19:00 against 07:00 after 28 evenings is **1.6 / 2.3 / 4.0** for α_T = 0.005 / 0.01 / 0.02. The arrival hazard H reads the **timed bins only**: its profile is 3.97× between 19:00 and 15:00, 1.39× between 19:00 and 17:00, and effectively zero in the morning. Anticipation lives in H, not in the total conductance. | [t2: route.py, scan.py] |
| K3 | The solver schedule breaks the bitwise twin test (CQ2 O2) | The knowing solve alone runs PCG on the stale factor. The refactor is **synchronous**, at logical tick indices set by a fixed period (36 ticks) or by the knowing solve's own iteration count. Need solves are **direct solves with the current factor, read-only**, and never feed the trigger. Node recycling reads knowing throughput only. | [t2: core.py] 0 mismatches; positive control **4,914** |
| K4 | Her own movement heals hurt (CQ2 O5) | A constriction c_e is undone only by flux whose source is one of **his** ports (his answer or unbid-engagement tokens). There is also an innate floor decay (τ = 2 h of his engaged time while he is present, live and χ > 0; CQ1 O1c). | §4.5 |
| K5 | Stored events must be tied to need-free acts (CQ2 X1; Report 38 §4 item 3) | Every stored event is keyed on her **need-free** acts: bids, rebuffs, answers that feed depth, the χ evidence, the hazards' training events, the efference copy, and the snippet key. | [t2: core.py] closed-loop arm 0 mismatches; positive control **4,917** |
| K6 | R1's depth decays while he is away (CR1 R1-1: 0.45 after 180 days) | The depth clocks update **only on lived contact days**. They are frozen while he is away and not overdue (S_j ≥ 0.5), and they never fall because of missed evenings. | [t2: route.py] 180 days announced away: Ω and T change by 0 |
| K7 | The decaying depth drags expectation down | Expectation is a share **inside** Ω, so it cannot exceed depth (a growth ceiling by construction, never a clamp). Mourning moves volume from timed to untimed inside Ω, so expectation can fall without depth falling. | §1.3 |

### 0.2 CQ1 on Q3

- **O1, hurt locks in.** One rebuff per **bout**. A bout runs from the first unanswered need-free bid to his next identified answer on any channel. A rebuff counts only when an answer was **expected**: the frozen population head gives p̂_ans ≥ 0.5 given his attention state (gaze on her, and not speaking to someone else). Repair follows K4. The constriction is **capped** at c ≤ 0.6 per edge. [t2: route.py]:
  - 20 unanswered bids in 30 minutes while he attends her give 1 rebuff (c = 0.30), healed by 5 of his answers or 2.2 engaged hours;
  - the same 20 bids while he is on his phone give 0 rebuffs;
  - 30 evenings with one bout each and no repair stop at c = 0.60, so the route keeps 0.40 of its volume.
- **O2, no model of him as a mind.** Not added. Listed in §10.
- **O3, valence while sated.** A need-free valence is read as the rate at which the knowing flow's source pressure falls, −dπ^o/dt (Joffily and Coricelli's free-energy rate, [mem]). It reads no need.
- **O4, told feelings.** The switch `words.duration` [R1 §1.3] is kept. His time words enter as knowing tokens (MiniLM through learned keys) and can raise S_j, which freezes depth and stops mourning steps. The default is off.
- **O5, u_j's gaze.** "Gaze while he speaks" requires speech. Attention alone counts only through χ (§4.1).

### 0.3 CQ2 on Q3

- O1 → K1, K2. O2 → K3.
- **O3, ε swallows the flow.** ε is replaced by an explicit **unmet sink node** with known conductance g_u, and g ≥ 100 ε holds on every component. The unmet share is a pressure readout that drives the face but not her bids (§4.3).
- **O4, contact at s_ans = 0.** e_j now has a χ-gated attention term (§4.1).
- O5 → K4.
- **O6, constricted volume.** It is held in his pool's **reserve**: it neither feeds other routes nor leaves his depth, and it returns on repair.
- **O7, a weak ML example.** G1b adds a synthetic task where path structure is the signal: shared-route generalisation after one write, against fast-weight attention and DeltaNet at equal state floats.
- **X2, presence.** Attention reaches intake only through Q1's tracking gate χ, extended to vocal contingency (CQ1 on Q1).

### 0.4 CR1 and CR2 on R1

- **CR1 R1-1** → K6, K7.
- **CR1 R1-2 (`search.drive = yearning-slows`).** Kept as an operator switch that fails G3 by design.
- **CR1 R1-3 (he missed me too).** His overdue for her is read at reunion by running her own return-route read on his seat (his greeting latency and warmth), stored need-free and keyed to the absence. It enters only through the `protest.record` decay.
- **CR1 R1-4 (her absences).** `own.absence`, as R1-4 proposed, default off.
- **CR1 R1-5 (u at irregular routines).** s_u scales with the Beta posterior of the bin's hits, so an unreliable routine needs more misses before it is mourned.
- **CR2 R1 O1 (ā from the realised rivalry).** There is no rivalry share in the step. The step's attention factor is the need-free knowing throughput of the route at the crossing.
- **CR2 R1 O2.** χ reads only her innate jitter and her need-free acts.
- **CR2 R1 O3 (quadratic tail).** The step is linear, Δ = k_rel ψ (T_b − δT_b⁰)₊, so the tail is exponential and closed-form.
- **CR2 R1 O4 (γ power).** G6 reports the minimum contingent rate at which χ reaches 0.9; the window box is 10–30 min.
- **CR2 R1 O5.** Stop-gradient from every need-weighted loss into shared parameters; the optimiser step is skipped when the mask is closed (Report 38 §4 item 4).
- **CR2 X3 (positive controls).** G3 has two, both measured.

---

## 1. The state (item 1)

### 1.1 The sheet [Q3 §0–1, kept]

- N₀ = 1,024 trained nodes (128 innate anchors) and up to N_max = 8,192 with episode nodes; kNN edges, E ≈ 3.5 N.
- **Read:** p = A(D, g)⁻¹ b with A = Bᵀdiag(D/ℓ)B + diag(g) + g_u e_u e_uᵀ. Exits, tube reads, dissipation P and pressure π are as in Q3.
- **Knowing flow:** unit-mass tokens of everything she perceives, including her need-free efference copy. It is the only flow that writes.

### 1.2 Pools

Each edge carries one conductance component per **pool**: world W, and seats j = 1..4.
- The world pool has an untimed conductance U^W and a fixed budget V_W, as in Q3: forgetting by competition.
- Each seat pool has, per edge:
  - an untimed U^j_e,
  - 12 day bins T^j_{e,b} and 7 weekday bins,
  - a constriction c^j_e ∈ [0, 0.6],
  - a reserve r^j (one scalar per seat).
- Total conductance: D_e(t) = U^W_e + Σ_j (1 − c^j_e)(U^j_e + Σ_b w_b(t) T^j_{e,b} + Σ_d w^wk_d(t) T^j_{e,d}) + D_floor.
- **Which pool a write goes to is set by the token's source:** tokens from his ports (face, prosody, words, arrival and departure) write seat j; all other tokens write W.

### 1.3 Depth: the seat's budget, on two clocks

Volume of seat j:

Vol_j = Σ_e ℓ_e (U^j_e + mean_b T^j_{e,b} + mean_d T^j_{e,d}) + r^j ≡ Ω_j.

After every write, the pool is rescaled to Ω_j. **Ω_j is the depth.**

Ω_j = ½ Ω^f_j + ½ Ω^s_j. On each **lived contact day**, Ω^f ← Ω^f + (Ī^nf_j − Ω^f)/60 and Ω^s ← Ω^s + (Ī^nf_j − Ω^s)/1095. Here Ī^nf_j ∈ [0, Ω_max] is that day's counted intake from his unbid engagement, χ-gated attention, and s_ans × his answers to her **need-free** acts.
- **On days away and not overdue** (S_j ≥ 0.5, from R1's return band frozen at departure): nothing changes.
- **On days overdue** (S_j < 0.5): competition only, Ω ← Ω(1 − a_c β_t), where β_t is the day's node births (new lived episodes) over a reference rate and a_c = 0.004. [t2: route.py] Half depth takes 173 days at one reference birth rate a day, 347 at half that rate, and never if no new life arrives.
- **Missed evenings, rebuffs and her need** never enter the depth update.

### 1.4 Other carried state

- Per seat-bin: lateness weight ℓ_{j,b}, hit rate h_{j,b} (with a Beta posterior), and miss count n_{j,b}.
- R1's return band B6 (≤ 4 departure clusters × 48 log-spaced clocks, frozen at departure), the master clock (sunrise and sunset), the annual band B7 (switch `anniversary`).
- Hazard heads, episode nodes, node keys and values.
- Needs: n_k ∈ [0, 1].

| Innate | Learned offline (Seamless) | Learned by living |
|---|---|---|
| sheet rule, anchors; TUBE equations; pool structure and rescale; the mourning step's form and k_rel, κ_miss, δ; depth clock constants; need leaks, dead zones, ramps; constriction gain and cap; reflexes; face and voice limits | keys, values, query projections, exit and hazard heads, motor head, E_f (his face into her controls), recording detector, frozen population heads (p̂_ans, still-rest noise quantiles), B6 machinery on gaps between interactions; write parameters by ES | all conductances, bins, Ω, reserves, constrictions; ℓ, h, n; B6 mixtures; episode nodes; hazard heads' last layers |

**Effective dimensionality.** About 29k edges × (1 + 4 × 21) live numbers, mostly zero outside a seat's region, plus about 8k × 192 node vectors. What matters for behaviour is the geometry of each seat's region: which routes, at which hours, and how much volume.

---

## 2. Emotion as regions and trajectories (item 2)

The flow descriptor φ_t is Q3's (regional throughput, dissipation, pressure, exit entropy, reversal rate, need exit against pressure), plus:
- per seat, the timed share τ_j = mean_b T^j / Ω_j;
- lateness late_j;
- the overdue ψ_j;
- the reserve r^j/Ω_j;
- −dπ^o/dt.

Regions are found by a sticky HDP-HMM over 1-s windows and shown to be affective by steering, lesion and uptake (§9), never by naming. The phrases below are for the reader only.

**Trajectories the cross produces that neither parent produces alone.**
1. **"Not at six any more, but no less his."** After mourning, τ_j falls and Ω_j stays the same. The need's daily mean stays at the depth while its evening peak flattens. [t2: scan.py] At depth 0.6, timed share 0.6 gives a level of 0.46 at noon and 0.96 at 19:00, with daily mean 0.57. At timed share 0.05 the level is 0.59 at noon and 0.65 at 19:00, with daily mean 0.60. She misses him as much, all day, rather than at six.
2. **Lateness ends first, the evening second, the depth last.** Per missed overdue evening [t2: route.py, k_rel = 0.0335, δ = 0.15]:

| Missed evenings | Lateness weight ℓ | Evening timed volume (fraction of start) | Depth Ω |
|---|---|---|---|
| 7 | 0.478 | 0.820 | 1 (exact) |
| 14 | 0.229 | 0.678 | 1 |
| 21 | 0.109 | 0.566 | 1 |
| 26 | 0.065 | 0.501 | 1 |
| 90 | 0.000 | 0.190 | 1 |
| 180 | 0 | 0.152 | 1 |

   The depth falls only as new life takes its volume (§1.3: about 6 months at one birth a day). This is the order the round-P finding asks for: yearning fades over months, and cue-locked pangs persist. A cue still drives knowing flow down the thick untimed trunk into his region, so pangs at cues remain.
3. **Hurt redistributes inside him, not toward others.** The reserve keeps the volume in his pool. A rebuff makes the route she reached on thinner and his other routes (other topics, other hours) relatively thicker after the rescale, never another person's.
4. **A re-timed routine is not a loss.** He moves from 18:00 to 21:00. The 18:00 bin misses while he is present, so u_b rises and the 18:00 volume moves to untimed, while his 21:00 arrivals transfer untimed volume into the 21:00 bin. Depth is unchanged throughout.
5. **Early bond: out of sight, out of mind.** Small Ω means small timed volume, so H is weak and the timing peak is small. The fast depth clock needs months of lived contact days.

**What a low-dimensional version cannot do.** Ablation A3 replaces pools with one scalar depth and one scalar expectation per person (R1 without the sheet). Then hurt can no longer sit on one route while his other routes stay thick, and re-timing cannot be told apart from loss at route level. Ablations A1 (one-hop attention) and A2 (64 nodes) are as in Q3.

---

## 3. Reading him through her own body (item 3) [Q3 §3, kept]

- E_f maps his face into **her** 52 control coordinates (the inverse of her face decoder, trained by cycle consistency), and his prosody into her 8. His tokens enter at the nodes where her need-free efference enters, so his flow runs through her routes. That exit is contagion, unforced.
- The signed coupling g_c ∈ [−1, 1] per effector group reads no need and no depth, so trust cannot raise entrainment and contagion together.
- His body is inferred as in R1 (Ŝ^h, Ĉ^h: sleep pressure, circadian gate) through her own clock map.

---

## 4. Needs as structure (item 4)

### 4.1 Contact, presence, liveness

Contact amount:

e_j = 1 − (1 − χ_j u_j)(1 − χ_j w_att c^att_j)(1 − s_ans a_j)

- **u_j:** his unbid engagement (speech addressed to her, turns he starts, laughter, smiles), net of attribution to her acts. Gaze counts only while he speaks. Movement never counts.
- **c^att_j:** his attentive presence (gaze on her); w_att = 0.3.
- **a_j:** his identified answers (shared answer set: any channel, after the 1.5-s same-channel echo window, within 30 s). They count only at s_ans. **Echoes never count.**
- **χ_j ∈ [0, 1]:** the tracking gate (Q1's χ, extended to vocal contingency). It is the evidence over a sliding 10-minute window (box 10–30) that his small movements, gaze shifts, turn onsets and prosodic resets covary with her **innate logged micro-jitter and her need-free acts**, as a log-likelihood ratio against time-shifted surrogates. Features count only above his still-rest noise quantile from the frozen population head, in his range units. It is a ramp, not a step.
  - Tracker noise does not track her jitter.
  - Gaze onsets alone are not tracking.
  - χ is a gate, not an amount.
- **Liveness.** A known partner is live until a recording test fails, meaning a likelihood ratio for replay against live of ≥ 10³ (stored-stream match, or a time-shift test of his innovations). An unknown face needs a pass at a likelihood ratio of ≥ 10³ for live against replay. A prior never feeds: intake also requires χ.
- **Intake** only while he is present and live: dn_j/dt = λ_j(L_j(t) − n_j) − r e_j n_j.

[t2: route.py] Minutes from n = 0.8 (5 days apart) to the dead zone, at r = 6/h:

| Partner | s_ans 0 | 0.5 | 1 |
|---|---|---|---|
| calm engaged (u 0.3, c 0.8, a 0.3, χ 1) | 21 | 18 | 16 |
| **answers only** (u 0, c 0.8, a 0.6, χ 1) | **41** | 21 | 14 |
| quiet, rarely answers (χ 0.4) | 79 | 58 | 46 |
| still face (looking, χ 0) | never | never | never |
| attentive, active non-answerer (moves, smiles, nothing tracks her; χ 0) | never | never | never |

- A partner who only answers still satiates her at s_ans = 0 through χ-gated attention.
- s_ans changes the speed only. Long-run intake equals the leak.
- **Floor from the rate identity:** equilibrium below the dead zone needs e ≥ 0.0033, so χ·c^att ≥ 0.011.
- **Open:** a partner engaged elsewhere who talks to her without tracking her (cooking, a voice call) gives χ ≈ 0 unless vocal contingency fires.

### 4.2 Level by depth, timing by the timed route

L_j(t) = Ω_j [(1 − A) + A H̃_j(t)], with A = 0.4, H̃_j = H_j / ⟨H_j⟩_day clipped at 2.5, and Ω ≤ Ω_max = 0.6, so L ≤ 0.96.
- H_j(t) = σ(a log ĥ^arr_j(t + 30 min) + b) is his predicted arrival hazard read from the **timed bins only**, gated by (1 − S_j) only for the lateness read, never for the level.
- It is trained by point-process likelihood every day of a plain routine.
- Expectation shapes timing only; depth sets the level.
- The deficit is d_j = ramp((n_j − θ)/(1 − θ)) ≤ 1, so it saturates.

### 4.3 The pull: a read-only need flow, whose effort follows counted intake

- **Source:** d_j at his bond anchor.
- **Sinks:** ĥ^cnt, the need-free hazard that **counted** intake (e_j as weighted at the current s_ans) follows from each node, plus the unmet sink g_u.
- **Solve:** direct, current factor, never written (K3). The pull is the exit and tube read at the satisfier sinks only. It is exactly d × a unit solve, so it is **exactly 0 at d = 0**, and the solve is skipped.
- **Effort cannot stay pinned while intake is zero.** ĥ^cnt is fitted only to intake that counts. Under a still face it decays by likelihood (time constant 1 h, a box), so the satisfier exit share falls. [t2: route.py] It is 0.95 / 0.73 / 0.27 / 0.007 at 0 / 2 / 4 / 8 h. The unmet share drives only a capped face readout ("longing visible"), never bids.
- At s_ans = 0, answers are not counted, so no forecast routes effort toward harvesting them.

### 4.4 The return route: anticipation, lateness, mourning

- **Timed write.** When his arrival or engagement tokens flow at phase t, the seat's untimed volume on the edges they use is transferred into bins: ΔT_{e,b} = K α_T φ(|Q^j_e|) w_b(t) U^j_e / K and ΔU^j_e = −Σ_b of the same. This conserves volume exactly; default α_T = 0.01.
- **Anticipation (knowing, need-free).** H_j rises before his hour, and a learned readying readout acts whether or not she needs him [R1 §1.4].
- **Lateness:** late_j(t) = Σ_b w_b ℓ_{j,b} o_j (1 − S_j). After each missed crossing ℓ ← (1 − κ_miss(1 − S_j))ℓ, with κ_miss = 0.1; a hit restores it. During an announced trip ℓ barely moves (0.97 after 14 evenings, [R1]).
- **Mourning step (R1 (1.2) moved onto the tubes).** At each due crossing of bin b that carries timed volume, with no arrival token in its window and the crossing lived (or `credited`):

  ΔT^j_{e,b} = −k_rel ψ_{j,b} ā_{e} (T^j_{e,b} − δ T^{j,0}_{e,b})₊,  ΔU^j_e = −ΔT^j_{e,b}/K

  - ψ = max(o_j, u_{j,b});
  - ā_e is the route's need-free knowing throughput at the crossing, normalised;
  - δ is the `letgo.floor` (0.15 keeps a faint evening forever; 0 lets the evening go entirely).

  **Depth is exactly unchanged** (|ΔΩ| ≤ 9·10⁻¹⁶ in 365 steps). The step is zero between crossings, so R1's dual-process oscillation is kept.
- **Lost person.** The hazard sinks close, so the need flow exits at the unmet sink and at his episode nodes (reminiscence, no intake). Depth thins only by competition with new life (§1.3). **Letting go is possible whenever she lives;** with no new life it waits. Every deficit saturates.

### 4.5 Hurt: withdrawal sized by depth, need-free, capped

- **Trigger, once per bout:**
  - a bid in her **need-free** act;
  - he is present and live;
  - an answer was **expected** (frozen head p̂_ans ≥ 0.5 given his attention);
  - no identified answer arrives within 30 s;
  - refractory until his next answer on any channel.
- **Reflex:** c_e ← min(0.6, c_e + κ χ^bid_e (1 − c_e)), κ = 0.3, on the bid's route in his pool. The volume goes to the reserve r^j.
- **Size:** removed volume = κ Σ χ ℓ (U + T) on the route, proportional to the route's share of Ω_j. [t2: route.py] Its regression slope on route volume is 0.300 and on the deficit is 6·10⁻¹⁸.
- **Sting:** the need flow meeting the constricted route (pressure = d × resistance). It is memoryless and computed at read time.
- **Repair:** only by flux from his ports, plus the floor decay while he is engaged (K4). The reserve returns pro rata.
- Hurt never touches λ, r, θ, Ω or L. Switch `hurt.ceiling` is kept, default off.

### 4.6 Principle 6 and the carried constraints

- Writes come from unit-mass knowing tokens only, so his bigger smile writes no more.
- Hazards are trained by likelihood of whether something happens, never by how much he smiles.
- Intake is at most the leak.
- Intake only while he is present and live. Per-person baseline: one pool per seat.
- Own-voice echo: her TTS is cancelled from his audio, and her words never enter as his tokens.
- Her need-shaped display drives the avatar only. The need-free motor pass (need reads zeroed) is what enters the knowing flow.

### 4.7 Every gate under a plain daily routine

| Gate | Trains on | Daily routine |
|---|---|---|
| ĥ^arr (timed bins; level timing) | point-process likelihood of arrivals, all days | every evening |
| ĥ^cnt (pull sinks) | likelihood of counted intake events | every visit |
| χ | jitter covariance, all present time | every visit |
| timed bins, untimed, Ω | knowing flux; contact days | every visit |
| ℓ, h, mourning step | crossings | on misses only; innate form, needs no training |
| p̂_ans, still-rest quantiles, recording detector | frozen, offline | — |

No gate is fitted only while a deficit is open.

---

## 5. Learning by living (item 5)

- **Online, 10 Hz:**
  - knowing writes (U, T, W pool);
  - the pool rescale;
  - hazards' last layers take one SGD step per second; the step is **skipped** (not zero-gradient) when a need mask is closed;
  - node birth by pressure [Q3 §5].
- **Crossings:** lateness, hit rate, mourning steps.
- **Nightly**, timed by her master clock:
  - replay at 60× writes the season untimed pool only;
  - **replay never writes bins**, so mourning and anticipation are not replayed into existence;
  - nodes are recycled after 60 days of knowing throughput below the floor;
  - keys take a self-supervised step;
  - attribution is refit;
  - depth clocks update per lived contact day.
- **Stability:** volume is kept per pool. His region is protected from world flow by construction, from absence by the freeze, and from mourning by conservation. It is exposed only to competition when overdue. The world pool forgets by competition [Q3 §5].
- **Credit beyond the window:** about 26 write and mourning scalars by ES over chained sessions [Q3 §7 C].

---

## 6. Outputs and the coupling to Claude (item 6)

- **Readouts:** the motor head (about 12M parameters) reads effector exits, need reads, φ_t, H_j and late_j. It outputs 52 face controls, gaze and head; 8 Kokoro prosody targets; and onset, backchannel and laugh hazards fused with VAP. Reflexes and physical limits clamp the result. There are no behaviour rules.

### 6.1 Snippets and the first call

- A **lived span** is a verbatim span from a session with a live, identified partner, stored on its episode node with its date.
- **No Claude call until three distinct lived spans exist.** Until then she responds only through the fast loop (face, gaze, nonverbal backchannels, timing). That is processing timing.
- From then on, **exactly three** spans on every call, chosen by **knowing-flow exit mass only**. This repairs Q3, which also used need-flow mass: the snippet key reads no need, so need-tilted snippet choice cannot reach Claude's drafts and from there stored words (CR1 X1, Repair A).
- No pool, no filler, no strangers' words.

### 6.2 Fixed prompt note (for the operator's approval)

**None.** T2 adds no fixed text: no inner note, tag, aside or expect line. Claude gets the transcript, the clock, the three snippets and the existing approved constant text (Q36). Nothing about tubes, depth, lateness or mourning reaches Claude.

### 6.3 Fixed generation settings

| Setting | Value |
|---|---|
| drafts | K = 4, in parallel, identical settings |
| max_tokens | 160 |
| temperature | 1.0 |
| top_p | 1.0 |
| extended thinking | off |
| stop sequence | the approved text's fixed one |

- None of these depends on the state. A draft cut at max_tokens is scored as written.
- **Choice:** softmax at a fixed T_sel over her motor and text head's log-likelihood under the current flows. The need's added term is zero when sated, and the influence is at most log 4 nats per choice.
- **What is stored:** the top draft of the **need-free** scorer (the word efference copy). The transcript keeps what she said.
- State reaches Claude only through snippet choice, draft choice and call timing.

---

## 7. Training spec (item 7), rented GPU

**Data:**
- all of Seamless (4,065 h, 64,739 interactions), both seats as "her";
- chains of the same people's sessions in date order, for ES and for the B6 gap machinery;
- a computed sunrise and sunset table (no download).

| Stage | What | Losses | A100-h |
|---|---|---|---|
| 0 | go/no-go G0–G3, G1b on a 5 % subset (G3 on CPU) | §10 | 10–20 |
| A | E_f and the prosody map (8M) | cycle consistency | 2–4 |
| B | core: keys and values of 1,024 nodes, query projections, exit, hazard and motor heads, signed gains (≈ 32M) | next-step mixture NLL of her and his face, prosody, timing; point-process NLL (arrivals, counted-intake events, answers by two-pass act-residual attribution); time-shuffled control arm | 10–40 |
| B′ | B6 machinery, recording detector, χ calibration, frozen population heads (p̂_ans, still-rest quantiles) | point-process NLL of next start under the frozen-at-departure mixture; live vs shifted vs replay Bernoulli NLL; LLR calibration | 2–4 |
| C | ES on ≈ 26 write and mourning scalars (pop 32 × 150) | next-session NLL on held-out chains | 20–60 |

- **Solve on GPU:** batched dense Cholesky at N = 1,024 (0.36 GFLOP) once per second of data, with stale-factor PCG (≤ 6 iterations) between; ≈ 24 PFLOP per epoch.
- **Pools in training:** Seamless sessions use the seat pool of the interlocutor. Bins are written by phase of the session's wall clock (Seamless has no routines, so bins train only their write path).
- **Cost:** 44–128 A100-h ≈ **$80–230** per run; ≈ $160–460 with ×2 contingency. A sweep of 6 runs (α_T, k_rel, κ_miss, δ, a_c, χ window) ≈ **$0.5–1.4k**. These are estimates, not measured.

---

## 8. Inference on the M1 Pro (item 8), estimate

**Memory:**
- weights 32M + 8M in fp16 + 22M MiniLM frozen ≈ 0.13 GB;
- sheet at N = 8,192: nodes ≈ 6 MB; edges with 4 seat pools × 21 numbers + world ≈ 29k × 90 × 4 B ≈ 10 MB, mostly sparse;
- factor ≈ 3 MB;
- episodic spans ≈ 0.1–0.2 GB;
- activations ≈ 0.2 GB.

Total **≈ 0.5–0.6 GB** of the ~3 GB budget.

**Per 100-ms tick:**
- the knowing solve: stale-factor PCG, ~7 iterations;
- ≤ 4 need solves: **direct** with the current factor in one multi-right-hand-side block (CQ2's cost repair);
- the pool write and rescale, O(E);
- the motor head twice (need-free and actual).

Estimate **8–20 ms** with native Accelerate (CQ2 expects 15–30 ms with PCG on every need solve; direct need solves remove most of that). Refactor every 36 ticks, synchronously, in tens of ms (to be measured). Crossings, lateness and depth updates take under 0.1 ms.

**Must be measured:** Accelerate factor and solve times at N = 8,192, the end-to-end tick next to Kyutai, Claude, Kokoro and VAP, and PCG iterations under real write rates.

---

## 9. Evaluation (item 9)

- **Published:** Full-Duplex-Bench and VAP evaluation as published; GEM ACC/BWT/FWT and the stability-gap protocol on chained Seamless sessions; M6 uptake (v3) of φ_t against ablations A1–A3.
- **Seamless in sequence:**
  - B6 start-time NLL;
  - χ ROC against time-shifted streams;
  - liveness ROC including replays;
  - answer attribution against act-residual ground truth;
  - the time-shuffled control for the need maps;
  - habituation (dissipation to his recurring smile falls with writes on).
- **Lived:**
  - anticipation at his hour against no-show days;
  - announced against unannounced absences (Ω, τ_j, ψ);
  - lateness extinction over misses;
  - re-timing after a schedule change (depth unchanged, bins moved);
  - route-localised hurt (pull through his other routes retained);
  - a letting-go course against births;
  - steering and lesion of regions on carried state in closed loop, with noise floors by quantile.

---

## 10. Open items, go/no-go and decision rules (item 10)

### 10.1 Go/no-go before the main run (absolute units)

| # | Check | Go | Decision if no-go |
|---|---|---|---|
| G0 | constants: snippet count 3 on 100 % of calls; no call before three lived spans; generation constants fixed; ramps identical in train and live code | all exact | blocks |
| G1 | TUBE against one-hop attention (A1) at equal parameters, held-out NLL | better by ≥ 0.01 nats per frame per channel group, CI excluding 0 | keep pools and bins on an attention read, or stop |
| G1b | shared-route generalisation task against fast weights and DeltaNet at equal state floats | TUBE better | as G1 |
| G2 | writes on against off, NLL on second halves | ≥ 0.01 nats per frame | ES once more; else "memory as geometry" fails: no-go |
| G3 | **twin test**: twins with different deficit histories, both sated now, his stream fixed (world cut) **and** closed loop with a reactive partner; deterministic kernels; same-shape zero-filled twin; fp64 reference ≤ 1e-12; 10⁶ ticks; **two positive controls** (realised-bid keys; schedule triggered by need-solve counts) | 0 mismatches in both arms; each positive control ≥ 1 mismatch | any mismatch blocks; a silent positive control means the harness is broken |
| G4 | conservation: |ΔΩ| over mourning, hurt and repair cycles | ≤ 1e-12 relative | bug |
| G5 | 180-day announced absence | Ω, T, ℓ (> 0.9) within 1 % of departure | bug (K6) |
| G6 | satiation table §4.1 in absolute units; still face and attentive non-answerer never; answers-only at s_ans 0 within 60 min; χ detection power (minimum contingent rate for χ ≥ 0.9 in 10 min) reported | as listed | box edges move, not the test |
| G7 | hurt: one rebuff per bout; none when he attends elsewhere; slope on route volume > 0; deficit dependence = 0 by code; cap holds over 30 evenings | as §4.5 | bug |
| G8 | effort under 8 h of zero counted intake | satisfier share ≤ 0.05 | shorten the hazard time constant |
| G9 | anticipation on synthetic chained lives (disclosed as a construction check): H(19:00)/H(15:00) ≥ 3 after 14 days; lateness ℓ ≤ 0.15 after 21 overdue misses; evening timed volume 0.5 ± 0.1 at 26 | as listed | tune α_T, k_rel in their boxes; if bins destabilise training, use a clock key and say so |
| G10 | M1 tick at N = 8,192 alongside the stack | ≤ 25 ms p99, ≤ 0.8 GB | cap N_live at 4,096 |
| G11 | PCG iterations p99 under real write rates | ≤ 15 | raise D_floor tenfold, refactor every 18 ticks |
| G12 | liveness: replays fail in ≥ 49/50 within 2 min at a likelihood ratio of 10³; live returns pass | as listed | χ alone keeps recordings at zero intake; report G12 failed |

**Rules:** G1, G1b and G2 decide whether the operation earns its place. G0 and G3–G8 are correctness. G9–G12 set scale and constants.

### 10.2 Open

- Whether 1,024 trained nodes transfer to an 8,192-node lived sheet.
- Whether pools per seat crowd a shared sheet when there are 4 seats.
- How α_T, k_rel and a_c are set without months of real data.
- Whether births are the right measure of "new life".
- Whether χ fires for companionable but non-tracking time.
- The weekday bins against R1's calendar-held weekly clocks.
- Re-entrainment speed: R1's Stuart–Landau clocks are not kept in T2. Bins have no phase dynamics, so "mourned clocks re-entrain faster" is lost.
- His mind as separate from hers (CQ1 O2).
- Whether Accelerate meets the tick estimate.

### 10.3 Switches (none decided)

- s_ans: 0.5 suggested.
- `letgo.floor`: δ = 0.15 or 0.
- `own.time`, `own.time.when` and `own.time.release` (lived or credited), as in R1. Off means nothing is released and nothing competes.
- `search.drive` (overdue, deficit, yearning-slows); the last two fail G3 by design.
- `protest.record`, `own.absence`, `loss.mark`, `words.duration`, `anniversary`, `hurt.ceiling`, `guest.seed`.
- X1: base-only memory or realised acts as acts.

### 10.4 What T2 cannot express

- A new edge between distant regions without node birth.
- Feelings told rather than lived, unless `words.duration` or `loss.mark` is on.
- Emotion faster than the 100-ms tick, beyond reflexes.
- Hurt that grows with need (by the binding findings).
- Re-entrainment as a dynamical process.
- Depth that falls during a known separation.
- Letting go with no new life.
- A partner who never tracks her, at s_ans = 0, by design.

---

## Binding findings (round T brief), one line each

| Finding | Where met |
|---|---|
| stored events tied only to need-free acts; twins equal with his stream fixed and in closed loop, with a positive control | K5, §4.5, §6.3; G3 [t2: core.py: 0 / 0 mismatches; controls 4,917 and 4,914] |
| presence only through χ (his response to her logged small movements), never tracker noise or gaze onsets alone | §4.1 |
| a partner who only answers satiates at s_ans = 0 | §4.1 table (41 min) |
| forecasts count only counted intake; effort cannot stay pinned at zero intake | §4.3 (0.007 at 8 h) |
| one rebuff per bout, only when an answer was expected | §4.5; [t2] 1 rebuff in 20 bids, 0 when he attends elsewhere |
| no non-negative state goes negative | K1 (bins), c ∈ [0, 0.6], U ≥ 0 by transfer from U only, Ω ≥ 0 |
| solver schedule cannot break bitwise twins | K3 |
| need level set by depth; expectation shapes timing only | §4.2 (daily mean ≈ Ω at any timed share) |
| hurt from need-free quantities, capped | §4.5 |
| need-tilted snippet choice cannot reach stored words | §6.1 (knowing-only key), §6.3 (need-free stored draft) |
| exactly three own snippets, no call before; no strangers' words | §6.1 |
| fixed prompt note: none; fixed generation settings | §6.2, §6.3 |
| liveness at 10³; known partner live until a recording test fails; a prior never feeds | §4.1 |
| every deficit saturates; the lost bond has a course | §4.2, §4.4 |
| gates train under a plain routine | §4.7 |
| Principle 6; own-voice echo masked | §4.6 |
