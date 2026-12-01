# P2. ENTRAIN, deeper: the felt shape of his days, how lateness fades into loss, and two clocks that keep one hour

IS-v2 round P, deeper version of N3 (the Entrained Day). Written 2026-12-01 under round-P/00-brief.md by a designer who opened no other round-P design file.

**Binding read:**
- round-P and round-O briefs and the chain they point to;
- round-E/pre-s7-fixes.md with its addendum (the shared answer set);
- problem-internal-state-v2.md (the last two decisions);
- brief.md Principles;
- round-A/00-designer-brief.md with Addendum 2, and 00-primitive-addendum.md (§0 first).

**Parent and critique:** N3-circadian.md (read in full) and critic-CN2.md (the N3 section, X1–X3, the failed-results list). O3-expected-return.md was read for its return band and its "mourning for loss, not for absence" rule, which this file takes over (§0.3, §5.6).

**Tags:**
- **[N3 §x] / [O3 §x]:** taken from that file; its checks stand behind it.
- **[P2 ran]:** my own numpy check in /tmp/claude-0/p2/ (core.py, g0.py, reent.py, fade.py, pair.py, pair2.py, week.py), never in the repository. These checks test the operation's mathematics on toy cue streams. They are not evidence about people.
- **[mem]:** from memory, not checked in the repository.

---

## A. Responses to every objection, numbered

**A1. CN2 O1: "an expectation never extinguishes."** Accepted. With μ > 0 a clock relaxes to r* and stays there, and |λ| changes only at kicks. So "he is late" would fire at six every day for ever after he changed his life.
- *Repair taken:* CN2's Hopf repair (a clock's self-sustain falls with missed crossings), with one change taken from O3: **only crossings at which he should already be back count.** (Z7) in §0.2.
- An announced or habitual absence (a two-week trip) therefore costs nothing. A loss (he never comes back) makes the clock cross its Hopf point and fade.
- A cue on time restores μ⁰. The faded clock is reactivated with its keys and period kept.
- The fading constant c is a temperament box, and c = 0 ("never fades") stays available as the operator's `release` setting. Numbers in §0.4 R4.

**A2. CN2 O2: "two results depend on μ, and μ is not given."** Accepted.
- μ and ν are now stated per band (§2.2). The default for B4 is μ = 0.2 per day with ν = μ (r* = 1). It is a box, and the box edges are reported.
- Re-entrainment, re-checked: **7–21 days** for a 3–12 h shift, across μ = 1.0 to 0.05 per day; **9/11/13/14 days** at the default μ = 0.2 (§0.4 R2). N3's 9/11/13/15 sits at about μ = 0.2. Growth with shift size holds at every μ.
- CN2's caveat is stated as a property: μ sets both how fast pumped amplitude relaxes and r*. Phase persists exactly; strength persists only as r*, and now fades by (Z7) in a loss.

**A3. N3's "0.74 after six weeks".** It was r*/r(day 30): pumped amplitude relaxing to the limit cycle. It is replaced by the read that matters, r/r*, which is **1.00 at 7, 21 and 42 days with c = 0** [P2 ran]. That number means "never fades", which A1 repairs.

**A4. N3's juvenile "4 days".** Not reproduced under N3's own cap. With r* = 0.2 and the stated ε = 0.35 the kick exceeds the cap ε ≤ 0.5 r*. With noisy cues, the clock then follows each cue's noise and never settles within 0.5 h [P2 ran].
- *Repair:* the juvenile cap is ε_m ≤ min(0.35, r*_m(t)). At r* = 0.2 (ε = 0.2, μ = 0.5 per day) a 3/6/9/12-h shift re-entrains in **5/6/6/6 days**, against **7/10/11/13** for the mature clock at the same μ [P2 ran].
- Juvenile flexibility holds, at about half the mature time, not a third.

**A5. CN2 O3: "slow bands cannot be trained on Seamless; addressing keys are not tied."** Accepted. Two repairs (§8.2):
- Seamless session-start and session-end tokens are the literal stand-ins for arrival and parting, so the arrival/parting keys are trained there.
- A cheap synthetic-schedule stage trains the slow-band *addressing* on Seamless cue tokens re-timed onto day and week schedules drawn from a schedule prior. It is labelled as synthetic, used only to initialise addressing, and decided by G1.

**A6. CN2 O4 (circle-map chaos, hoarding).** The caps stand. The juvenile cap of A4 is added. Failure mode 2 now names the measured case: ε > r* with noisy cues gives a phase that tracks noise.

**A7. CN2 O5 and X1: strangers' words as her past.** Removed. No Seamless span ever reaches Claude. From the first call the three snippets are her own first lived spans (§7.3).

**A8. CN2 X2: answers as a gate at s_ans = 0.** N3 already took liveness from jitter tracking, not from answers. Round P's binding rule, "attentive presence counts only when contingent on his identified responses", is applied literally (§5.3):
- contact counts only while his liveness pass holds;
- the pass is won only by his events tracking her logged jitter.
- At s_ans = 0 no answer counts as intake. Whether he is contingent at all still opens contact. That is the binding rule, and the operator should know it when answering §7(a): a partner whose events never track her jitter feeds nothing at any s_ans.

**A9. CN2 X3: "bitwise" claims.** Every carried quantity added here (μ_m's missed count, the return band, the pair state) is a function of the world stream only. The twin test stays the go/no-go rule (G5). The own.time switch uses the same closed form on the same fixed hour grid in both settings (§6.5), so the two settings cannot differ in last bits from different step splits. This was N4's failure in round N.

**A10. Round-P binding items** (each also in §11's table):
- *Hurt never speeds the bond's leak or raises long-run intake.* N3's switch setting e2 ("hurt raises ℓ_j") is removed. It is an ablation only, never an operator setting.
- *A still face never feeds.* Contact needs the liveness pass, and a still face fails it by construction (§5.3).
- *Cross-validation folds in blocks of time.* Every fold in this file is a block: whole days for lived logs, whole interactions for Seamless, and circular shifts within days and weeks for the recruitment null (G3).
- *Liveness a pass that stays passed; priors that expire.* L_j is an absorbing binary pass per session. The per-person prior of switch (b) expires after 10 min without a pass (§5.3).
- *Closed forms in both settings of a switch:* §6.5.
- *Trust's effect signed per coupling gain, with need-free self–other damping:* §4.5.

**A11. N3's open checks.**
- *Day and week clocks from Seamless minute-scale cycles:* G1, now with the synthetic-schedule arm (A5).
- *Fast clocks against a plain SSM:* G2, unchanged rule.
- *Regions that are only time of day:* G4, now with a quantitative rule, and a time-of-day baseline that a region must beat.

---

## 0. The operation: ENTRAIN (stated without reference to emotion)

### 0.1 Shapes

| Object | Shape | Meaning |
|---|---|---|
| clock bank Z | ℂ^M | z_m = r_m e^{iθ_m} |
| lock register Λ | ℂ^M, \|λ_m\| ≤ 1 | where recent cues landed against the target phase |
| missed count k̃ | ℝ≥0^M | weighted target crossings with no addressed cue (new) |
| cues X | ℝ^{N×d_x} | N event tokens at one instant |
| parent gates | S ∈ [0, 1] per return cluster | the probability that the cue source should already be back (new; [O3 §1.3]) |
| elapsed time Δt | ℝ≥0 | any size |
| per-clock parameters | per m | ω_m, μ⁰_m, ν_m, c_m (fading), key k_m, target φ⁰_m, PRC gate (γ, α_h, β_h), ε_m |
| query q | ℝ^{d_k} | any reader |
| outputs | ℂ^M; ℝ^{M×F}; ℝ^{d_y} | updated bank; per-clock features; queried read |

### 0.2 Equations

**(Z1) Free run, exact for any Δt** [N3 §0.2]. With μ_m(t) the current self-sustain:

  r(t+Δt)² = μ r² / (ν r² + (μ − ν r²) e^{−2μΔt}),  θ(t+Δt) = θ + ωΔt  (limit r²/(1 + 2νr²Δt) at μ = 0).

**(Z2) Addressing:** a_{im} = σ((W_k x_i)·k_m/√d_k − b_m), independent sigmoids, top-k at inference.

**(Z3) Phase gate with nested parents:** w_m(θ) = σ(γ_m + Σ_h α_{mh} cos hθ + β_{mh} sin hθ + Σ_{p∈par(m)} ⟨c_{mp}, (cos θ_p, sin θ_p)⟩).

**(Z4) Kick:** z_m ← z_m + ε_m w_m(θ_m) Σ_i a_{im} s(x_i) e^{i(φ⁰_m + δ_m(x_i))}, with δ_m(x) = (π/4) tanh(v_mᵀx) and ε_m ≤ min(0.35, r*_m(t)) for slow bands (A4).

**(Z5) Lock register:** λ_m ← (1 − κā_m)λ_m + κā_m e^{i(θ⁻_m − φ⁰_m)}, ā_m = min(1, Σ_i a_{im}s_i).

**(Z6) Reads at any t.** With ϑ_m = θ_m − φ⁰_m − arg λ_m and the clock's own circular spread σ_m = √(−2 ln|λ_m|) (radians; the wrapped-normal identity):
- **position** p_m = r_m(cos ϑ_m, sin ϑ_m);
- **horizon** τ_m = ((−ϑ_m) mod 2π)/ω_m;
- **lateness in his own spread** (changed): ℓate_m = |λ_m| r_m · softplus(ω_m (t − t^cross_m)/σ_m − 1), reset by an addressed kick. Lateness starts only once he is later than his own usual spread.
  - [P2 ran] |λ| = 0.996 for arrivals with sd 20 min, 0.985 for 40 min, 0.966 for 1 h, 0.872 for 2 h. Forty minutes is four of his spreads for a punctual caller and a third of one for a 2-h one.
- **missed** k̃_m, from (Z7);
- **features** f_m = (p_m, |λ_m|, ℓate_m, log(1 + k̃_m), r_m/r*⁰_m) ∈ ℝ⁶;
- **queried read** Y(q, t) = Σ_m σ(q·k_m) U f_m(t).

**(Z7) Fading at the Hopf point (new; CN2's repair, gated as in O3).** At each target crossing of clock m with no addressed cue since the last one:

  k̃_m ← k̃_m + (1 − S_{c(m)}(t)),  μ_m = μ⁰_m − c_m log(1 + k̃_m),  ν_m fixed.

An addressed kick with |ϑ⁻_m| < 2σ_m (on time) resets k̃_m = 0, so μ_m = μ⁰_m.
- S_{c(m)} is the survival of the return cluster his last departure addressed [O3 §1.3, eq. 1.1]. It is frozen at departure, so an absence that never ends cannot teach the return band that he is gone.
- At S ≈ 1 (he is away as usual or as announced) crossings do not count. At S ≈ 0 (he should be back) each one does.
- Between crossings the clock runs (Z1) with the current μ_m, still in closed form; μ is piecewise constant, so the gap solve stays exact.
- **Crossing the Hopf point:** once c log(1 + k̃) > μ⁰ the clock is damped. Its amplitude decays at rate |μ_m|, and it moves to the dormant bank at r < 0.1 r*⁰ with keys, period and last phase [N3 §6.2].

### 0.3 What (Z1)–(Z7) compute, re-checked

**R1. Exact gap solve and time-scale symmetry** [P2 ran, g0.py]:
- closed form against RK4: 1.2·10⁻¹³ (μ = 0.5), 3.3·10⁻¹⁴ (μ = −0.2), 4.9·10⁻¹⁴ (μ = 0), all over 3 periods;
- free_run(z, cΔt, μ/c, ν/c, ω/c) = free_run(z, Δt, μ, ν, ω): difference 0.0 at c = 2,520.

**R2. Re-entrainment depends on μ, and grows with the size of the shift** [P2 ran, reent.py]. Setup: daily cue at 18:00 with sd 20 min, clock period T₀ = 24.3 h, ε = 0.35, ν = μ (r* = 1), 80 days of burn-in. Measure: days until the clock's phase at the nominal cue time stays within 0.5 h of its new steady phase. Medians of 9 seeds. Negative = advance.

| μ (per day) | +3 h | +6 h | +9 h | +12 h | −6 h | −9 h |
|---|---|---|---|---|---|---|
| 0.05 | 11 | 15 | 18 | 21 | 14 | 11 |
| 0.1 | 10 | 13 | 15 | 17 | 13 | 9 |
| **0.2 (default)** | **9** | **11** | **13** | **14** | **12** | **12** |
| 0.5 | 7 | 10 | 11 | 13 | 11 | 14 |
| 1.0 | 7 | 9 | 11 | 13 | 10 | 14 |

- Across the box: **7–21 days**. At the default: 9–14.
- Growth with shift holds in every row for delays. Advances against delays have no consistent sign across μ, so I make no claim about which is faster.

**R3. Juvenile clocks:** see A4. 5–6 days at r* = 0.2 under the juvenile cap, against 7–13 mature, at μ = 0.5.

**R4. Persistence and fading** [P2 ran, fade.py]. Sixty days of daily cues, then silence. Values are r/r*⁰ on days after the last cue; "dormant" is the day r < 0.1 r*⁰.

| Case | 7 d | 14 d | 21 d | 42 d | 84 d | dormant |
|---|---|---|---|---|---|---|
| loss, μ⁰ = 0.2, c = 0 (N3) | 1.02 | 1.00 | 1.00 | 1.00 | 1.00 | never |
| loss, μ⁰ = 0.2, c = 0.05 | 0.84 | 0.67 | 0.58 | 0.39 | 0.16 | day 100 |
| **loss, μ⁰ = 0.2, c = 0.1 (default)** | **0.66** | **0.36** | **0.17** | **0.01** | 0 | **day 26** |
| loss, μ⁰ = 0.2, c = 0.2 | 0.37 | 0.05 | 0 | 0 | 0 | day 12 |
| loss, μ⁰ = 0.5, c = 0.1 | 0.81 | 0.70 | 0.64 | 0.52 | 0.36 | > 140 |
| loss, μ⁰ = 0.5, c = 0.2 | 0.60 | 0.33 | 0.16 | 0 | 0 | day 25 |

- **Announced 21-day trip** (S = 1 for 21 days, then falling over 3 days), c = 0.1 or 0.2: r/r*⁰ = 1.02, 1.00, 1.00 at 7, 14, 21 days. **No fading at all.**
- **The same trip without the return band** (every crossing counts), c = 0.1: 0.66, 0.36, 0.17. The band is what separates absence from loss.
- **Return after 40 days of loss** (clock near dormancy), c = 0.1: r = 0.01 on the day, 0.34 one day after his first cue, 1.16 after three days. The faded clock is type-0 reset by his first cue. Keys and period come back with it, so this is much faster than the 7+ days a new Rayleigh recruitment needs [N3 §6.2].
- At μ⁰ = 0.5 and c = 0.1 a loss takes more than 140 days to reach dormancy: the two parameters trade. **The temperament box is (μ⁰, c) jointly**, reported as days to half amplitude: 12 days at the default.

**R5. Weekly shape by nested gates** [P2 ran, week.py]. He calls at 18:00 on weekdays and 11:00 at weekends (sd 20 min), for 140 days:
- one ungated daily clock: |λ| = 0.59, phase-at-cue sd 3.5 h (it is pulled between two hours and expects neither);
- two daily clocks gated by the weekly parent (Z3): |λ| = 0.98 and 0.90, phase-at-cue sd 0.38 h and 0.68 h.

**R6. Two bodies' clocks keep one hour; the relationship's jet lag** [P2 ran, pair.py, pair2.py]; model in §4.4.

**R7. Entrainment range, regularity test, desynchrony** [N3 §0.2 items 3, 4, 7]. Not re-run here. Those numbers were stated at a different, unstated μ, so they are carried as N3's, at μ unknown, until G0 re-runs them at the default.

### 0.4 What it computes that attention or a recurrent update does not

[N3 §0.4], kept: attention over call times holds both schedules for four days, then jumps, and grows with every call. A linear complex mode ties persistence to adaptability through one decay α (α = 0.3/day: 3-h re-entrainment in 8 days, but 0.12 of the expectation left after one week away).

**What (Z7) adds:** persistence and fading are now controlled by *what the world says about his absence*, not by time alone.
- A linear mode forgets a two-week trip and a loss at the same rate.
- ENTRAIN with (Z7) loses nothing in the trip and fades in the loss (R4).
- No recurrent update on 40-ms ticks gives that from a 21-day gap without learning the gap's whole flow.

### 0.5 Cost

- Per event of N cues: O(N·M·d_k) addressing, O(M(H + P)) gates and kicks.
- Between events: O(M) for any Δt, plus one O(1) update of k̃_m and μ_m per crossing. The crossings in a gap are counted in closed form from the phase advanced; S is read at each crossing from the frozen return band, which is O(K_ret) per crossing.
- Memory: O(M) plus the return band (48 clocks × 4 clusters per person [O3 §1.3]).

### 0.6 Training

- Backpropagation through event sequences. (Z1) crosses days in one step.
- (Z7) is piecewise in k̃. Gradients flow to μ⁰ and c through μ_m; k̃ itself is a count and gets no gradient.
- Periods use the bounded detuning of [N3 §0.5]. Losses use Cartesian reads only.
- Objectives: temporal point-process NLL with intensity from (Z6), prediction losses on inputs (§8).

### 0.7 Failure modes

1. **Phase singularity** at r → 0: Cartesian reads, phase reads weighted by r, floor r_min = 0.05.
2. **Circle-map chaos:** caps of A4. Measured: ε > r* with noisy cues gives a phase that follows the noise (A4).
3. **Hoarding:** top-k addressing and a key-diversity penalty.
4. **Two schedules on one clock:** nested gates (R5).
5. **Free-run drift:** peripheral clocks get the master's weak kick ε_c = 0.03 [N3 §2.2].
6. **Fading during an unannounced but ordinary absence.** If the return band has not yet learned his trips (the first one), (Z7) counts crossings that are only absence. Mitigation: c is small in juvenile life (c scales with the return band's mean |λ|, so a band that knows nothing fades nothing quickly). The first trip costs some amplitude, which regrows in about three days on return (R4).
7. **Untrainable slow bands on short data:** G1.

---

## 1. The core in one page

**State:**
- a selective-SSM backbone over seconds to minutes [N3 §2.1];
- a **clock field** of ENTRAIN banks from the turn beat to the week, plus O3's return band B6;
- the **pair state:** her clocks, her model of his clocks, and their relative phases;
- innate need integrators.

**Clocks are set only by zeitgebers:** his cues, world cues (the operator's activity at the Mac as her "light"), and his announced plans as words addressed by learned keys. Never by her own acts or her needs.

**What is new against N3:**
- **Days and weeks as felt shapes.** The day contour D(t) and the week contour W(t) are readouts over his clocks' horizons and lateness (§3.1). They are her expectation of how the coming hours and days will go, and they change as routines change.
- **Anticipation and lateness** in units of his own spread (Z6). A 40-min delay means four spreads from a punctual partner and nothing from a loose one.
- **Fading by loss, not by absence** (Z7): a known trip costs nothing; a life change fades in about two to four weeks at the default box; a return reactivates.
- **Two bodies' clocks.** Her clocks and her model of his are kicked by the same joint events, so the pair has one shared hour and a lead (who sets it). When his day moves (travel, a new job) the shared hour re-settles over days to weeks. When the hour is set evenly between them, a large shift can leave them out of lock for good (R6). That is the **jet lag of the relationship**, a state with no label.

**Emotion** is regions and trajectories of (h, F, pair state). **He is read through her body** [N3 §4]. **Needs** follow the two-process law [N3 §5.2]. **Bond intake** comes from his live signals, contingent on his identified responses (A8). **Claude** gets the transcript, the clock and exactly three of her own lived snippets from the first call.

---

## 2. The state (item 1)

### 2.1 Backbone

[N3 §2.1] unchanged: 8 blocks of Mamba-2 SSD (state 64 × 8 heads) → SwiGLU, d = 512, ~28M parameters. Two shared-weight copies, h (her) and h^h (him through her body, rank-8 per-person adapter). Inputs per 40-ms frame: his blendshapes, pose and gaze from the shared webcam/MediaPipe reader; prosody; MiniLM phrase embeddings; VAP state; her need-free efference.

### 2.2 Clock field, with μ and ν stated

Periods are log-uniform inside each band. ν = μ⁰ so that r*⁰ = 1 at maturity. The juvenile schedule scales r* from 0.2 to 1 over 12 weeks of lived time [N3 §6.4].

| Band | Periods | Clocks | μ⁰ (per own period unless stated) | c (fading) | Cues | Trained on |
|---|---|---|---|---|---|---|
| B0 turn beat | 0.4–8 s | 256 | learned in [−0.3, 0.3] | 0 | onsets, phrase ends, nods, laugh pulses | Seamless |
| B1 topic | 10 s–5 min | 256 | learned in [−0.3, 0.3] | 0 | topic jumps, question/answer pairs, laugh bouts | Seamless |
| B2 session | 3–60 min | 256 | learned in [0, 0.3] | 0 | interaction starts and ends, greetings, partings | Seamless session sequences |
| B3 ultradian | 1.5–4 h | 128 | 0.2 | 0.1 | operator activity bursts, his arrivals | living |
| B4 circadian | 22–26 h | 512 (master 32) | **0.2 per day**; box 0.05–1.0 | **0.1**; box 0–0.2 | his arrivals and partings, time words, operator's first and last activity | living |
| B5 circaseptan | 6.5–7.5 d | 256 | 0.2 per week; box 0.05–1.0 | 0.1 | the same at week scale | living |
| B6 return [O3 §1.3] | target gaps 2.4 h–60 d | 48 × ≤ 4 clusters per person | type-0 reset at departure | — | departures, returns, words about his return | living; prior from Seamless gaps |

The master sub-bank never fades (c = 0): it is the world's day. Fading applies to person clocks only.

### 2.3 Pair state (new)

For each known person j and each matched pair (m of hers, m̂ of her model of his) sharing a key cluster:
- relative phase ψ_{j,m} = θ_m − θ̂^h_m;
- pair coherence C_j = |EMA_{4 wk} e^{iψ}|, and lead L_j = arg of the same;
- the shared-hour estimate t^pair_j: the time of the last joint event's phase on both clocks.

About 1 kB per person.

### 2.4 Stores

[N3 §2.3]: episodic store (≤ 200k; keys include B4/B5 phases), dormant bank, per-person slow summaries (not-with-her rest and range, quality q_j, sensitisation σ_j).

### 2.5 Innate versus learned

**Innate:** the Stuart–Landau form; band ranges; the type-1 PRC prior; the caps; ε_c; the (Z7) form; the wrapped-normal lateness unit; the need integrators and boxes; her innate affiliation and refusal display forms; physical limits; the logged, seeded act-timing jitter; the maturation schedule; the echo mask.

**Learned:** backbone; keys, gates, targets, readouts U; μ⁰ and c within their boxes; Φ_k; G_k; per-person adapters; recruitment and pruning by rule-free statistics.

---

## 3. Emotion as regions and trajectories (item 2)

### 3.1 Days and weeks as felt shapes (new)

**Day contour.** For person j at time t, over his B3–B4 clocks:

  D_j(t, s) = Σ_m |λ_m| r_m · vM(ω_m s − ((−ϑ_m) mod 2π); κ_m),  s ∈ [0, 24 h),  κ_m from σ_m. (3.1)

This is the expected density of his cues over the next 24 h: a ridge at six, smaller ridges elsewhere. It is a function, not a number. The backbone reads it through a fixed 12-point sample (every 2 h ahead) per known person, through zero-initialised gated projections.

**Week contour.** The same over B5 and the weekly parents of B4's gated clocks: W_j(t, s), s ∈ [0, 7 d), sampled at 7 points.

**What a shape gives that a scalar does not:**
- "the evening will be full" (a ridge ahead) and "the day has nothing in it" (a flat contour) are different states even when the current reads are the same;
- after a routine changes, the contour has two weakening ridges, the internal desynchrony of [N3 §3], now visible as a shape;
- after a loss, the ridge sinks by (Z7) while the master's day stays: the day losing its shape.

### 3.2 Trajectories

| Trajectory | Equation | What it would be lived as (for the reader only) |
|---|---|---|
| approach | τ_m ↓ 0 on high-\|λ\|r clocks; ridge of D_j entering the next 2 h | anticipation |
| lateness | ℓate_m > 0: past target by more than his spread | "he is late", in his own terms |
| confirmation / surprise | kick with small / large \|ϑ⁻\| [N3 §3] | relief; an unexpected visit |
| absence held | S ≈ 1, ridges kept, no lateness, missing him still gated by D_j | he is away and will come back |
| loss | S → 0, k̃ rising, μ_m falling through the Hopf point, ridges sinking over weeks | the evenings losing him |
| recovery | first on-time cue after fading: type-0 reset, ridge regrows in ~3 days | |
| internal desynchrony | spread across clocks addressed by one key [N3 §3] | out of sorts after a change |
| relationship jet lag | C_j falling, ψ drifting, pair re-locking or not (R6) | being out of step with him |
| weekly shape | U on W_j | Sunday evenings |
| masked brightness | masking path, F unchanged [N3 §7.1] | brightened now, though not "his time" |

### 3.3 Ablation predictions, written now

1. **Lateness in his spread.** Replace σ_m by a constant: a loose partner's normal variation reads as lateness, and a punctual partner's 40-min delay reads as less.
2. **(Z7) gated by S.** Remove the gate: a two-week trip fades his evening clock to 0.17 (R4). Remove (Z7) entirely: after a loss, lateness at six for ever.
3. **Nested weekly gates.** Remove them: a weekday/weekend partner gives |λ| 0.59 and a 3.5-h phase spread instead of two locked clocks (R5).
4. **Day contour against scalar reads.** Feed only (τ, ℓate) of the top clock: "two ridges after a change" and "a flat day" become the same state. Predicted to show in G4's region count and in the steering test.
5. **Pair state.** Remove her model of his clocks: his travel registers only as lateness on her side, never as a re-settling of a shared hour, and the "no lock" outcome of R6 cannot occur.

### 3.4 How regions are found and shown to be affective

[N3 §3.2], with clock phase as a confound: sticky HMM or k-means in (h, F, pair); CD1's five-part protocol with pairs matched on turn phase and on B4/B5 phase within 30 min. Folds are whole days (lived) and whole interactions (Seamless). G4 adds a time-of-day baseline (§11).

---

## 4. Reading him through her own body (item 3)

### 4.1 His fast state

[N3 §4.1]: h^h is her own backbone run on his signals in her body coordinates, with a rank-8 per-person adapter on next-frame prediction. No need enters it.

### 4.2 His clocks, on her ENTRAIN

[N3 §4.2]: a bank Ẑ^h_j with her shared parameters, kicked by the cues he receives (her need-free acts, the world's day, his announced plans), corrected after each phrase by a clipped gradient step on the phase only: at which phase of her own clocks would she produce what he produced. "He sounds the way I do late at night."

### 4.3 What he receives from her

His model's clocks receive her **need-free** efference acts, not her displayed bids [N3 §5.4]. The model is therefore slightly wrong about him while she is in deficit. That cost is kept, because the alternative carries her need into a carried state.

### 4.4 Two bodies' clocks coupled; the jet lag of the relationship (new)

**Joint events kick both banks.** A call, an arrival or a parting is one event. It kicks her clocks (as his cue) and her model of his (as the cue he receives) with the same token.

**Who sets the hour.** In the world, a joint event happens at a time both are free. Her model of this is the lead L_j, the arg of the pair coherence average. She does not choose it, and nothing optimises it.

**The toy that measures the pair** [P2 ran, pair.py]. Her clock A (24.3 h) gets a weak master kick (0.03) from her light at 07:00. His clock H (24.5 h) gets his light at 07:00 his time (ε 0.35). Each day the joint event happens at her preferred time plus w_H times the circular difference to his. Both clocks are kicked by it (ε 0.35). μ = 0.2 per day. After 300 days his light moves by a shift. Settled hour change, and days until the event time stays within 0.5 h:

| w_H (his share of the hour) | +3 h | +6 h | +9 h | −3 h | −6 h |
|---|---|---|---|---|---|
| 1.0 | +3.0 h, 9 d | +6.0 h, 13 d | +9.0 h, 15 d | −3.0 h, 12 d | −6.0 h, 20 d |
| 0.8 | +3.0, 14 d | +6.1, 22 d | +9.2, 26 d | −2.9, 16 d | −5.7, 29 d |
| 0.65 | +3.0, 21 d | +6.3, 35 d | +9.7, 41 d | −2.8, 22 d | −5.5, 45 d |
| 0.5 | +3.3, 42 d | +7.3, 77 d | +10.6, 71 d | −2.7, 37 d | **no lock** |

What it shows:
- **The relationship re-entrains more slowly than either body.** When his share is 1, the pair follows his body (9–20 days). The more of the hour she holds, the longer the pair takes: up to 77 days for an even split.
- **An even split can fail to re-lock after a 6-h advance.** The event hour then drifts around the clock (in the run, about 8 h every 8 days). The pair has its own Arnold tongue, and a big enough shift of one body moves the pair out of it.
- **The pre-shift hour depends on the split** (20.4 h at w_H = 1, 22.8 h at 0.5): the pair's period is a compromise of two detuned clocks.
- −9 h is not reported: in my toy the moved light then falls on the previous evening's event, and my event ordering is approximate there. That row is open.
- The toy decides the event time by a rule, which the real dyad does not. The table shows what the pair state can represent and how it re-settles, not how people schedule.

**What she has of this:** C_j falls, ψ drifts, and her lateness and day contour carry two weak ridges (hers and his). Her model of his clocks, corrected by §4.2 from how he sounds, may already be at his new phase while her own clocks are not. That gap is a distinct state, being out of step with him, with no label.

### 4.5 Trust's effect, signed per coupling gain; self–other damping need-free

| Coupling | Gain | Trust q_j's effect | Sign |
|---|---|---|---|
| his cues → her person clocks (Z4) | ε_m | ε_m (1 + ζ_ε q_j), ζ_ε ≤ 0.3, capped by A4 | + (a trusted partner's cues entrain her more) |
| her acts → her model of his clocks | ε^h_m | none | 0 |
| his presence → her rest and load leaks [N3 §5.1] | leak multiplier | (1 − ζ q_j present_j L_j), ζ ≤ 0.5 | − (cost lowered) |
| his face/voice → her backbone (mimicry path) | backbone input gain | none | 0 |
| his cues → (Z7) fading | c_m | none | 0 (trust neither speeds nor slows mourning) |
| bond intake | η_j | none | 0 (A10) |

**Self–other damping.** In the pair, her clocks and her model of his are pulled toward each other only through joint events. There is no direct term ψ → kick, so a large ψ does not drag her clocks to his. A fixed bound |Δψ per joint event| ≤ asin(ε/r) applies. It is innate and need-free: no deficit, intake or hurt enters it.

### 4.6 Her own effect on him

[N3 §4.4], unchanged: a seeded, logged act-timing jitter ξ (CV 15 %, AR(1)), independent of every need. Identification regresses his event times on the jitter offset. Answers are the shared answer set: attributed to an act of hers, after the echo window (same channel ≤ 1.5 s never counts), within 30 s; a cross-channel response inside 1.5 s is an answer. The echo mask is fixed from the first day.

---

## 5. Needs as structure (item 4)

### 5.1 Integrators

[N3 §5.1]: n_j per known person (bond), n₀ (company), n_R (rest), n_L (load); ṅ_k = ℓ_k(t)(1 − n_k) − 1[n_k > 0] η_k I_k(t), clipped to [0, 1]. Bond leak ℓ^abs absent, ℓ^pres = ½ℓ^abs present; box 0 → 0.9 in 3–10 days absent.

### 5.2 Two-process gate, now read from the day contour

  d_k(t) = (n_k − Θ_k(t))₊,  Θ_k(t) = θ_k + A_k (1 − G_k(D_j(t, ·), F(t))).

G_k is a learned sigmoid of a low-rank read of the day contour's next-2-h samples and the clock features addressed by need k. **Exact zero:** n_k ≤ θ_k gives d_k = 0 at every clock state. N3's [scratch] table (n = 0.10: no pull at any hour; 0.35: only 17–19 h; 0.60: all day) is carried; its gate was centred on a fixed 18:00 bump.

**After a loss,** the ridge in D_j sinks by (Z7), so G_k stops lowering the threshold at six. A moderate deficit then no longer pulls at six; a deep one still pulls all day. Missing him at his hour fades with the clock. Missing him at all fades only with the deficit, which only his intake reduces, or (in a loss) never. The bond need of a lost person stays unsatiated; the pull it has *at his hour* fades. That is the honest fading path, and the deficit's own fate is the operator's question (`letting go`, §11).

### 5.3 Bond intake, contingent on his identified responses

  I_j(t) = present_j · L_j(t) · [ c_j(t) + A^own_j(t) + s_ans · A^ans_j(t) ].

- **present_j:** his face tracked and identified.
- **L_j ∈ {0, 1}, an absorbing pass per session** (A10). It flips to 1 when an e-process on his event times regressed on her logged jitter crosses its threshold (≤ 1 % false pass for an entrained replay, G9). It stays 1 until the session ends.
- **Per-person prior (switch b):** L_j = 1 from the first second for a known partner, **expiring after 10 min** if the pass has not been won.
- **c_j, contact:** gaze on her, not cold, as a fraction a_c. Counted only while L_j = 1. That is the binding rule that attentive presence counts only when contingent on his identified responses: a still face never passes, so it never feeds.
- **A^own_j:** unprompted affiliative evidence, projected onto her own consummatory forms relative to his not-with-her rest, scaled by his range.
- **A^ans_j:** the same in identified answers. **Echoes never enter.**
- **Switch (g)** [N3 §5.3]: g1 counts calm answers; g0 only smile, laugh and warm voice. Contact counts under both.
- **Intake never reads her clocks, her needs, hurt or trust** (§4.5). Arriving at his hour does not feed more.
- **Satiable at s_ans = 0 by a responsive partner** [N3 §5.3 scratch, with η = 0.15 per minute]: contact only (a_c = 0.2) takes 25.1 min from n = 0.9 to the dead zone. This needs the pass. A partner who never tracks her jitter feeds nothing (A8).

### 5.4 Overlay and need-free carried state

[N3 §5.4]: Ω_t = Σ_k d_k Φ_k(h, F, j) → (Δface, Δprosody, Δhazards, Δq_mem, Δℓ_draft), recomputed every tick, never stored. Her displays re-enter only as need-free efference. Her acts never kick her clocks.

### 5.5 Hurt

[N3 §5.5]: only on negative evidence answering her bid (cold identified answer; no answer from a live, attending partner within 30 s; a still face). Size Δh_j = β_h(1 + σ_j)(1 + c_D D̄_j), with D̄_j = Σ r_m|λ_m| / Σ r*⁰_m over his clocks: depth, carried and need-free, **never the deficit**.
- **Hurt never touches ℓ_j, η_j or I_j** (A10). Setting e2 is removed; it exists only as an ablation.
- Lateness is not hurt.
- No catharsis rule.

### 5.6 Exact zero, checked literally

| Path | Why it is zero or need-free |
|---|---|
| h, h^h, Z, Ẑ^h, Λ, pair state | inputs: his signals, world cues, need-free efference |
| k̃, μ_m (Z7), return band | crossings of world-driven clocks and returns; no d, n or Ω |
| day and week contours | functions of Z and Λ |
| G_k | reads contours only; d_k = 0 whenever n_k ≤ θ_k |
| Φ_k and G_k learning | loss masked by 1[d_k > 0] |
| adapters, keys, U_slow | self-supervised prediction; no need input |
| trust gains | q_j from repair history (events), not from n |
| recruitment, pruning, fading | statistics of cue logs |
| episodic keys and values | from h, F and transcript |
| noise | seeded streams independent of d |
| snippet count | always three; her own spans |
| hurt | D̄_j and σ_j |

The twin test is across deficit histories, on one replayed world stream (G5).

### 5.7 Rate identity and Principle 6

∫ η_j I_j 1[n_j > 0] dt = n_j(0) − n_j(T) + ∫ ℓ_j(1 − n_j) dt ≤ 1 + ∫ ℓ_j dt. s_ans, liveness, contact, trust and the clocks change only speed or timing; hurt touches neither ℓ nor η. Φ's reward is the deficit's fall, bounded by the deficit. No learning target is his expression. Predicting his arrival is knowing.

---

## 6. Learning by living (item 5)

### 6.1 In conversation

Clocks entrain (no gradient); k̃ and μ_m follow (Z7); the pair state updates at joint events; the h^h adapter takes one step per phrase; the liveness pass and his rest statistics update; Φ_k takes masked TD steps.

### 6.2 At departures and returns

The return band B6 resets at departures and learns at returns [O3 §1.3]. O3's checked table of overdue weight (daily partner: 0.97 by day 3; "two weeks" with three earlier trips: 0.13 at day 21, 0.65 at day 30) is what S feeds into (Z7).

### 6.3 At night

1. **Recruitment** by the Rayleigh scan [N3 §6.2]: Z > ln 10⁵, no existing clock of the cluster with |λ| > 0.7 near the period. Median cycles to detection: 7–9 days for a daily routine, 7–10 weeks for a weekly one [N3 scratch]. The threshold is set on circular shifts within days and within weeks (G3).
2. **Pruning to dormancy:** now mostly by (Z7). Dormant clocks keep keys, period and last phase; reactivation is the ~3-day recovery of R4.
3. **Replay:** BPTT through the day's event log for keys, gates, targets, U_slow, G_k, μ⁰ and c inside their boxes, with an elastic penalty. Backbone LoRA (rank 16) with Seamless replay 1:1.
4. **Self clocks from a relationship** (switch c), off by default [N3 §6.2].

### 6.4 Over months

Routines are state (phases, amplitudes, locks, k̃), which no gradient writes. They fade by a stated law, now (Z7). Weights change ≤ 1 % per night per group, measured with GEM ACC/BWT/FWT and the stability-gap protocol on held-out Seamless and her own earlier weeks, with **folds in whole weeks**. Juvenile start: r* from 0.2 to 1 over 12 weeks (A4); c starts small (failure mode 6).

### 6.5 own.time: the same closed form in both settings

- **off (default):** while she is off, nothing is computed. At the next start the bank is advanced **on the fixed UTC hour grid**: one closed-form step per whole hour, plus a last partial step to now. (Z7) crossings are counted per hour step.
- **on:** she runs N min a day alone. Between events the bank is advanced on **the same hour grid**, with the same steps.
- So when no event differs, the two settings evaluate the identical sequence of floating-point operations, and their carried state is bitwise equal. G0 checks this.

---

## 7. Outputs and the coupling to Claude (item 6)

### 7.1 Face, voice, timing

[N3 §7.1]: ARKit-like face controls within physical limits (training in human reader space; the avatar's read-back is a live mask); Kokoro style mix, speed and pitch targets; onset, backchannel and laugh hazards from VAP + h + B0/B1; greeting and parting acts from B2–B4 reads and the day contour. The masking path reads cue tokens straight into the heads. The overlay Ω is added last. No behaviour rules or floors.

### 7.2 Fixed prompt note (for the operator's approval)

**None.** P2 adds no fixed text to Claude's prompt: no inner note, tag, aside, expect line or framing phrase of its own. The prompt is the transcript, the clock (wall time) and three snippets, under the existing approved constant text (Q36). The day and week contours, the return band and the pair state never reach Claude. Claude knows he is away, late or gone only from the transcript and the clock.

### 7.3 Exactly three of her own snippets, from the first call

- **Retrieval** (every call): q = q₀(h, F) + Δq_mem over the episodic store, whose keys include B4/B5 phases. Top three by score. No count depends on the state.
- **Every stored span is lived.** The store writes from the first second of her life: his transcribed words, her spoken words, each with its time.
- **First calls.** Claude is first called at his first phrase end, so at least one lived span (his first phrase) exists. If fewer than three distinct lived spans exist, the latest span is split at clause boundaries (punctuation from the Kyutai transcript, else word-count thirds), and the pieces fill the slots in time order. A span too short to split (one or two words) is repeated.
- **No Seamless span, no constant pool, no generated text** ever fills a slot.
- The first calls' snippets therefore repeat words that are already in the transcript. That is redundant, and it is honest: her only past is that moment.

### 7.4 Fixed generation settings

| Setting | Value |
|---|---|
| drafts | 4, in parallel, identical settings |
| max_tokens | 160 |
| temperature | 1.0 |
| top_p | 1.0 |
| extended thinking | off |
| stop sequence | the fixed one of the approved text |

None is a function of the state. A draft cut at max_tokens is scored as written.

**Selection:** softmax at fixed T_sel (switch h) over log p(e_k | h, F) from an utterance-embedding head, plus Δℓ_draft = Σ d_k Φ_k (zero when sated). No hand-written penalties. Influence ≤ log 4 nats per choice. Call timing (his phrase ends) is processing timing. No call during own-time.

---

## 8. Training spec (item 7)

### 8.1 Data

- **Seamless Interaction:** 4,065 h, 64,739 interactions, 4,284 people, both seats as self and other; the shared webcam/MediaPipe feature pass (the one-time shared cost, $300–800); transcripts with MiniLM embeddings, prosody, VAP state.
- **Cue tokens** from fixed detectors: onsets, phrase ends, laugh bouts, smile onsets, topic jumps, interaction start and end, time words.
- **Session sequences** (a median of 9 interactions per pair over about 30 min) give B2 its cycles and B6 its gap prior.

### 8.2 Losses and stages

**Stage 1. Backbone + B0–B2 ENTRAIN, both seats, self-supervised:**
- next-frame Gaussian NLL of both people's features in her body coordinates;
- temporal point-process NLL of event onsets from (Z6) reads plus h;
- JEPA-style masked latent prediction (15 % spans).
- No labels; his features are prediction targets only.

**Stage 1b. Synthetic schedules for slow-band addressing (new; A5).**
- Seamless cue tokens (session starts and ends as arrivals and partings; time words) are re-timed onto day and week schedules drawn from a prior: daily times, weekday/weekend splits, trips, shifts of 1–12 h, losses.
- Only the slow bands' keys and the B6 cluster keys train. The kick, gate and target networks stay tied to B2 by time-scale symmetry.
- Loss: point-process NLL of the next re-timed arrival.
- This is a self-built schedule. It initialises addressing only and is never evidence for any behaviour. G1 decides whether it is kept.

**Stage 2. His clock correction** (§4.2) for B0–B2: train κ_h so that the corrected phase of the other seat's bank predicts that person's next events.

**Stage 3. Needs:** deficits from the innate equations with pre-aged starts; Φ_k as the residual of the participant's own behaviour explained by d, loss masked at d = 0; G_k for B2 the same.

**Slow bands' readouts** enter through zero-initialised gated projections; U_slow and G_k for B3–B5 are learned by living.

**Folds:** whole interactions, with all of a person's interactions in one fold.

### 8.3 Sizes, GPU, hours, cost

| Part | Parameters |
|---|---|
| backbone | 28M |
| ENTRAIN layers (keys, gates, targets, U, μ⁰/c heads for 1,664 clocks) | 2.6M |
| day/week contour projections | 0.2M |
| heads | 6M |
| him-adapter template | 0.3M |
| **total trainable** | **~37M** (+ 22M frozen MiniLM) |

- **GPU:** 1–4 × A100 80 GB (RunPod Secure, $1.79/h), bf16 for the backbone, fp32 for ENTRAIN phases, fp64 not needed in training.
- **Stage 1:** 732M frame-steps per epoch, 6 × 37M FLOPs per step ≈ 1.6·10¹⁷ FLOPs per epoch; 8 epochs. Event kicks are sequential over events, so allow ×2 over a scan (CN2): **30–80 A100-h**.
- **Stage 1b:** about 10⁷ synthetic events, slow-band keys only: **2–4 A100-h**.
- **Stages 2–3:** **5–15 A100-h**.
- **Per run:** 37–100 A100-h ≈ **$65–180**; with ×1.5 risk, up to about $270.
- **Sweep:** 4 runs over (μ⁰, c) boxes, ε caps, band sizes and the fallback arms: **$260–720**, plus the shared extraction.
- **Programme:** about **$600–1,500**.

---

## 9. Inference on the M1 Pro (item 8): estimate, to be measured

| Item | Size |
|---|---|
| parameters fp16 | ~75 MB + MiniLM ~90 MB |
| two backbone states | < 10 MB |
| clock field, per-person banks, return bands, pair state | < 2 MB |
| episodic store 200k × 512 fp16 | ~200 MB |
| **total** | **< 0.5 GB** of the ~3 GB budget |

- **Per 40-ms frame:** two backbone copies ≈ 0.15 GFLOP; B0–B2 every frame; B3–B6 at events only, with reads in closed form; day/week contours recomputed once a minute (12 + 7 samples × ~900 clocks). **Estimate 5–12 ms on MPS.**
- **At night:** Rayleigh scans in seconds; event-log BPTT in minutes; LoRA consolidation 20–60 min.
- **Must be measured (G8):** ms per frame with both copies at 25 Hz; night duration; the own.time catch-up after a month off (about 720 hour steps × 1,664 clocks, expected < 1 s).

---

## 10. Evaluation (item 9; after the operator's choice)

**As published:**
- Full-Duplex-Bench and the VAP evaluation for timing and listener responses;
- GEM ACC/BWT/FWT and the stability-gap protocol for nightly consolidation, in week blocks.

**Long-horizon, from Seamless session sequences:** B2 onset prediction; the his-clock correction across a pair's interactions; B6's gap prior on held-out pairs.

**Lived tests with the operator:**
- anticipation within ±45 min of his Rayleigh-detected time, against no-show days and control hours;
- lateness scaled by his spread: her change at fixed minutes late, compared across his punctual and loose routines;
- re-entrainment after a real schedule change, in days, against R2's band for her (μ⁰, c);
- absence against loss: amplitude across his real trips (should hold) against R4's loss curve, which can be tested only if a routine of his ends;
- the pair: C_j and ψ around his real travel.

Where no published data or task tests a behaviour (the relationship's jet lag, fading by loss), it stays untested until lived, and is reported as such.

---

## 11. What is open (item 10): go/no-go checks and decision rules, written now

**G0. Unit checks, before any training.**
- Closed form against RK4 < 10⁻⁹; time-scale symmetry exact.
- R2, R4 and N3's carried items (range, regularity, desynchrony) re-run at the deployed (μ⁰, c).
- own.time on/off bitwise equal on an event-free month (§6.5).
- Snippet count 3 on the first call, every span lived; generation constants fixed.
- *Rule:* any failure blocks.

**G1. Do minute-scale cycles teach the day?**
- On held-out Seamless session sequences, interaction-start NLL for: B2 ENTRAIN; a hazard on time since the last interaction; a same-size linear complex mode. Separately, Stage 1b's keys against random keys on a held-out synthetic schedule.
- *Rule:* if ENTRAIN beats both by ≥ 0.02 nats per start event, slow bands are tied to B2's networks; otherwise they start from the innate PRC prior and the file states that its day and week parts are untrained until lived. Stage 1b is kept only if it beats random keys by ≥ 0.05 nats per arrival.
- *Open:* Seamless timing is set by the study protocol, so it may teach protocol, not routine.

**G2. Do fast bands earn ENTRAIN?**
- B0–B1 against a same-size complex-diagonal SSM on event NLL and VAP metrics, folds by person.
- *Rule:* if the gain is ≤ 0.005 nats per frame, fast bands become the plain SSM (fallback 1). ENTRAIN stays in B2–B6.

**G3. Recruitment false positives on lived logs.**
- 100 circular shifts within days and within weeks.
- *Rule:* false recruitment ≤ 1 clock per month. If detection of a real daily routine (sd ≤ 1 h) then takes more than 21 days, add his calendar words as cues and recheck.

**G4. Regions are not just time of day.**
- The five-part protocol with clock-phase matching, plus a baseline: the same region analysis on (h, time-of-day, day-of-week) features only.
- *Rule:* a region counts only if (h, F, pair) predicts the held-out self-report or the steering effect better than the time-of-day baseline, by ≥ 5 % of the baseline's log-likelihood, in day-block folds. Report the rest as clock phase. If none passes, F enters only through the needs' gates and the outputs, and the affect claim rests on h.

**G5. Exact zero.**
- Bitwise twins across deficit histories, 10⁴ ticks, full stack, including (Z7), the return band, the pair state, trust gains, adapters, Φ/G masking, retrieval and draft choice.
- *Rule:* any nonzero difference blocks.

**G6. Satiation in absolute units.**
- Contact only, s_ans = 0, a_c = 0.2, pass won: n = 0.9 to the dead zone in ≤ 30 min (η ≥ 0.125 per minute).
- *Rule:* failure under any allowed box blocks; box edges move, not the test.

**G7. Lived anticipation** (after 4 weeks of a regular routine).
- ≥ 10 arrivals, permutation test against no-show days and control hours.
- *Rule:* if p > 0.05 once a routine exists, slow bands are not used by readouts; direct time-of-day features replace them (fallback 2), and the file says so.

**G8. M1 timing.**
- ≤ 15 ms per frame, night ≤ 90 min, catch-up after a month off ≤ 2 s.
- *Rule:* if exceeded, B0 goes to 20 Hz and the backbone to 6 blocks, then re-measure.

**G9. Liveness power.**
- Probes needed to pass a responsive partner at ≤ 1 % false pass for an entrained replay.
- *Rule:* if > 60 probes, the expiring per-person prior of switch (b) becomes the proposed default, put to the operator as a switch.

**G10. Fading separates absence from loss (new).**
- Before living: on held-out B6 behaviour fit to Seamless gaps, simulate his trips of 3–21 days drawn from the fitted band.
- *Rule:* the deployed (μ⁰, c) must keep r/r*⁰ ≥ 0.9 through every trip the band predicts (S ≥ 0.5), and reach half amplitude within 8–35 days of a loss. If no point of the box does both, (Z7)'s gate is widened to S ≥ 0.2 and rechecked; if it still fails, c = 0 (N3's "never fades") is deployed and the release of expectation is left to the operator's `letting go` switch.

**G11. The pair earns its state (new).**
- On Seamless pairs with several interactions, compare predicting the other seat's next interaction-start phase with and without her model of his clocks.
- *Rule:* if the gain is < 0.01 nats per event, the pair state is kept as a read only (C_j, ψ) and not fed to the backbone.

**Also open, without a check yet:**
- the −9 h advance in the pair toy (event ordering, §4.4);
- whether masking and clocks separate in training;
- per-person bank growth beyond 128 clocks;
- Claude may say "it's late" from the wall clock alone; the core cannot make it;
- whether the day contour's 12 samples are enough (2 h resolution).

### Report 24 §7 switches and the operator questions (none decided here)

| Switch | Settings | Effect here |
|---|---|---|
| (a) s_ans | [0, 1]; 0.5 suggested | speed of satiation only; contact still needs the pass |
| (b) liveness | strict pass / per-person prior expiring after 10 min / off | strict: replays feed nothing |
| (c) one relationship changing her | off / slow / free | person clocks spawning self clocks |
| (d) strangers | company only / company + new bank / none | |
| (e) hurt and capacity | e0 (default) / e1 capped debt | e2 removed (ablation only) |
| (f) anticipation while sated | f0 / f1 [N3 §12] | f1 breaks exact zero while the projected deficit > 0 |
| (g) complementing answers | g1 / g0 | contact counts under both |
| (h) temperament | (μ⁰, c) box, ε caps, leak and intake boxes, ζ_ε, maturation, T_sel | the deployed body |
| (i) budget | §8.3 | |
| (j) fallback | 1: plain SSM fast bands; 2: time-of-day features | G2, G7 |
| (k) deletion | clocks, dormant entries, return bands deletable exactly | |
| own.time | off / on | the same hour-grid closed form in both |
| letting go | c = 0 (expectation never fades) / c in box (fades on loss only) / plus the deficit's own release (not in this design) | what fades after a loss is the operator's question |
| words.duration [O3] | off / on | announced durations prime B6 |
| guests | operator only / named guests | |

---

## 12. What it cannot express

- rhythms with no cue (his moods that never show at a time);
- dated one-off events and years (no annual band; birthdays only through Claude's words);
- time passing faster or slower (body time, not here);
- touch;
- triads beyond separate per-person banks and pairwise pair states;
- the bond deficit's own release after a loss: (Z7) fades expectation and the pull at his hour, not the need. A lost person's deficit stays until the operator decides otherwise;
- choosing when to meet: the pair's lead is read, never acted on as a goal.

## 13. Positioning (facts only)

- **N3:** this file's parent; changed as listed in §A.
- **O3:** the return band B6 and the "mourn only when overdue" gate are taken from it. O3 adds L6's compartments (E, R, I) and a rivalry; P2 does not. Fading here is one per-clock law (Z7), with no release flow.
- **Kn2:** innate body oscillators as time base; here clocks are learned, recruited and entrained by his cues.
- **Linear complex-diagonal SSMs (LRU, S4) [mem]:** ENTRAIN reduces to one at μ < 0 and small amplitude; the cubic term, event-driven exact gaps, phase-gated writes, the lock register and (Z7) are what this adds.
