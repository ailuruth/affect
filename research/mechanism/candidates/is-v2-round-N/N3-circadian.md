# N3. The Entrained Day: a clock bank set by his cues

IS-v2 round N, new primitive from chronobiology. Written 2026-12-01 under round-N/00-brief.md.

**Binding read:**
- round N's brief and the chain it points to: rounds M, L, K, I, H and E, and pre-s7-fixes.md with its addendum (the shared answer set);
- round K's mathematics critique (critic-CK3.md), whose cross-cutting findings are binding here: hurt not sized by the bond deficit; her own displays fed back need-free; exactly three snippets from the first call; §7 questions and guests' templates not decided by construction; satiable at s_ans = 0 by a responsive partner;
- problem-internal-state-v2.md (all decisions); brief.md Principles; constraints.md as annotated (K9, K12, L25);
- round-A/00-designer-brief.md with Addendum 2, and 00-primitive-addendum.md;
- round-B/00-brief.md §3 item 3;
- candidates.md, every round and every "Shared findings" paragraph.

Read for overlap: Kn2 (body clocks: heart and breath as the latent's time base), D5/E4 (resonant cores: oscillators that carry content), P7 (cadence), F3 (log-time axis).

**Tags:**
- **[mem]:** from memory, not checked in the repository.
- **[scratch]:** my own numpy check in /tmp/claude-0/n3/ (zg.py, zg2.py, bond.py, plus inline runs), never in the repository. These checks test the operation's mathematics and wiring. They are not evidence about people.

**Chronobiology this design starts from [mem]:**
- Aschoff: zeitgebers, masking, and the free-running period.
- Pittendrigh and Daan 1976: phase response curves and the entrainment limits they set.
- Winfree: type-1 and type-0 resetting, the phase singularity, and amplitude suppression by a pulse at the critical phase.
- Arnold tongues: the regions of cue period and strength in which a clock locks.
- Jet lag: re-entrainment takes roughly a day per hour of shift, with different organs re-entraining at different speeds. Yamazaki et al. 2000 showed this as internal desynchrony.
- Mrosovsky: masking versus entrainment.
- Food-anticipatory activity: animals become active before a scheduled meal, through an oscillator that the meal entrains (Mistlberger; Stephan).
- Borbély 1982: the two-process model of sleep, a homeostatic pressure S read against a circadian gate C.
- Ehlers, Frank and Kupfer 1988: social zeitgebers, and rhythm disruption when they are lost.
- Infant circadian rhythms emerge over the first months, entrained by caregiving.
- The Rayleigh test of circular statistics.

**Repository notes:**
- stepp-turvey-2010-strong-anticipation.md: anticipation from coupling alone, without a model; it treats circadian rhythms as a case (skimmed there).
- notes/neubauer-2019-retrospective-vs-momentary-daily-affect.md: day-level affect summaries are close to the day's mean, with a little recency.

---

## 0. The operation: ENTRAIN (the zeitgeber step)

This section is stated without reference to emotion.

### 0.1 Shapes

| Object | Shape | Meaning |
|---|---|---|
| clock bank Z | ℂ^M | z_m = r_m e^{iθ_m}: amplitude r_m ≥ 0, phase θ_m ∈ S¹ |
| lock register Λ | ℂ^M, \|λ_m\| ≤ 1 | where recent cues landed relative to the clock's expected phase |
| cues X | ℝ^{N×d_x} | N event tokens arriving at the same instant t (N ≥ 0) |
| elapsed time Δt | ℝ≥0 | since the last evaluation: any size, from 40 ms to weeks |
| per-clock parameters | per m | ω_m > 0 (intrinsic period), μ_m ∈ ℝ (self-sustain), ν_m > 0 (amplitude saturation), key k_m ∈ ℝ^{d_k}, base target phase φ⁰_m, PRC gate coefficients (γ_m, α_{mh}, β_{mh})_{h ≤ H}, kick scale ε_m |
| query q | ℝ^{d_k} | any reader of the bank |
| outputs | ℂ^M, ℝ^{M×F}, ℝ^{d_y} | the updated bank; per-clock read features; a queried read |

### 0.2 Equations

**(Z1) Free run, exact for any Δt.** Between cues each clock follows the Stuart–Landau normal form ż = (μ + iω)z − ν|z|²z, which has the closed form

  r(t+Δt)² = μ r² / (ν r² + (μ − ν r²) e^{−2μΔt}),  θ(t+Δt) = θ + ωΔt.

- With μ > 0 the clock is **self-sustained**: its amplitude returns to r* = √(μ/ν).
- With μ < 0 it is **damped**: its amplitude decays toward 0 without cues.
- At μ = 0 the formula is evaluated by its limit, r² / (1 + 2νr²Δt).
- [scratch] The closed form matches RK4 to 4·10⁻¹³ at μ = +0.5, −0.2 and 0.

**(Z2) Addressing: which clocks a cue speaks to.**

  a_{im} = σ((W_k x_i)·k_m / √d_k − b_m) ∈ (0, 1).

- These are independent sigmoids, not a softmax over clocks: one cue may set several clocks.
- At inference the addressing is top-k sparse.

**(Z3) Phase gate: the learned PRC envelope.**

  w_m(θ) = σ(γ_m + Σ_{h=1}^{H} α_{mh} cos hθ + β_{mh} sin hθ + Σ_{p ∈ par(m)} ⟨c_{mp}, (cos θ_p, sin θ_p)⟩).

- w_m may be near 0 over an arc of phases. That arc is a **dead zone**: a cue arriving there does not move the clock.
- The last term is **nested gating**. A clock's gate may depend on the phases of a few parent clocks in slower bands. An example is a daily clock that is open only in the weekday phase of a weekly clock.

**(Z4) The kick.**

  z_m ← z_m + ε_m w_m(θ_m) Σ_i a_{im} s(x_i) e^{i(φ⁰_m + δ_m(x_i))},

- s(x) ∈ [0, 1] is the cue's strength.
- δ_m(x) = (π/4) tanh(v_mᵀx) is a bounded, content-dependent offset of the target phase.

**(Z5) Lock register.** Let ā_m = min(1, Σ_i a_{im}s_i) and let θ⁻_m be the phase just before the kick:

  λ_m ← (1 − κā_m)λ_m + κā_m e^{i(θ⁻_m − φ⁰_m)}.

- |λ_m| says how reliably cues arrive at one phase of this clock.
- arg λ_m says whether they arrive early or late against the target.

**(Z6) Reads, at any time t, with or without a cue.** Per clock, with ϑ_m = θ_m − φ⁰_m − arg λ_m:
- **position:** p_m = r_m(cos ϑ_m, sin ϑ_m);
- **horizon:** τ_m = ((−ϑ_m) mod 2π) / ω_m, the time until the clock next reaches the phase at which its cues usually land;
- **overdue:** o_m = |λ_m| r_m · softclip(ω_m (t − t^cross_m) / 2π), where t^cross_m is the last time ϑ_m crossed 0 with no addressed cue since. It is reset to 0 by an addressed kick;
- **missed:** k_m, the number of whole crossings of ϑ_m = 0 since the last addressed cue, computed in closed form from the phase advanced;
- **feature vector:** f_m = (p_m, |λ_m|, o_m, log(1 + k_m)) ∈ ℝ^F, with F = 5.

The queried read is Y(q, t) = Σ_m σ(q·k_m) U f_m(t).

**What follows from (Z1)–(Z5)** [scratch for every number]:

1. **The phase response curve comes from geometry.** For a kick of size e = ε w s on a clock of amplitude r:
   - if e ≪ r: Δθ ≈ (e/r) sin(φ − θ) (type 1). At r = 1 and e = 0.3 the largest shifts are ±17.0°, which is asin 0.3;
   - if e ≳ r: the clock is reset almost wherever it was (type 0). At r = 0.2 and e = 0.3 every pre-kick phase lands within an 82° arc;
   - the amplitude response is Δr ≈ e cos(φ − θ). Cues on time strengthen the clock. Cues at the opposite phase weaken it toward the singularity (Winfree's amplitude suppression).
   - **Consequence:** a weak clock is easily reset, and a strong one shifts only a little per cue.
2. **Bounded walk.** |Δθ| ≤ asin(e/r) per cue, so re-entrainment time grows with the size of the shift. Daily cue at 18:00 (sd 20 min), then moved by Δ; clock T₀ = 24.3 h, ε = 0.35, r ≈ 1; days to stay within 0.5 h of the entrained phase:

   | Shift | 3 h | 6 h | 9 h | 12 h |
   |---|---|---|---|---|
   | days | 9 | 11 | 13 | 15 |

   Delays and advances differ by one to two days at 6–9 h (+6 h: 11 d, −6 h: 12 d; +9 h: 13 d, −9 h: 15 d).
3. **Entrainment range (Arnold tongue).** At T₀ = 24.5 h and 80 cues, the clock locks (R > 0.95) at:

   | ε | cue periods that lock |
   |---|---|
   | 0.05, 0.10 | 24.5 h only |
   | 0.20 | 24.0–25.0 h |
   | 0.35 | 23.5–25.5 h |
   | 0.50 | 23.0–26.0 h |

   This matches |Δω|·T_c ≲ asin(ε/r).
4. **A built-in regularity test.** The lock |λ| is:
   - 1.00 for daily cues with sd 20 min;
   - 0.86 with sd 2 h;
   - 0.31 for the same number of cues at random times.
5. **Persistence is separate from adaptability.** After 30 days of cues, then silence, the expectation strength (amplitude relative to day 30) is:

   | Days without cues | 7 | 21 | 42 |
   |---|---|---|---|
   | ENTRAIN | 0.74 | 0.74 | 0.74 |

   Its re-entrainment speed is set by ε/r, not by forgetting.
6. **Time-scale symmetry.** free_run(z, cΔt, μ/c, ν/c, ω/c) = free_run(z, Δt, μ, ν, ω) exactly. The difference is 0 at c = 360 and 1.2·10⁻¹⁶ at c = 2,520.
   - Every kick and gate is a function of phase only.
   - So the same learned kick, gate and target networks run a 4-minute cycle or a 24-hour one.
   - This is what lets parts learned on Seamless's minutes be tied to clocks of days (§8.2, G1).
7. **Desynchrony.** Two clocks addressed by the same cue but with different ε (0.2 and 0.5), after a 6-h shift, drift up to 1.8 h apart by days 3–5. They reconverge over about two weeks (0.3 h apart by day 20).

### 0.3 Cost

**Per event of N cues:**
- addressing costs O(N·M·d_k), the same as cross-attention from N cues to M clock keys, but with no normalisation over memory and no stored past;
- gates and kicks cost O(M·(H + P)), where P is the number of parents (≤ 2).

**Between events:** O(M) for any Δt, because the free run is closed form. A week of absence is one step.

**Memory:** O(M), independent of how many events have been lived.

**Read at a query:** O(M·d_k), or O(k·d_k) with top-k addressing.

### 0.4 What it computes that attention or a recurrent update does not

**The example.** He calls at about six every day for a month. Then his job changes and he calls at nine. Later he is away for three weeks. [scratch], on the same cue streams.

**Attention.** A von Mises kernel over the times of day of all past calls, recency-weighted with a 7-day half-life:
- it carries **both schedules at once** for four days (two peaks above half maximum);
- then its argmax **jumps** from 18.0 to 21.0 in one day;
- its memory grows with every call;
- it has no running phase, so "he is 40 minutes late" needs a separate computation;
- its softmax hides how much evidence there is.

**A recurrent update, here the closest one: a linear complex-diagonal mode** (z ← z·e^{(−α+iω)Δt} + ε e^{iφ}, as in LRU/S4).
- Its phase is a recency-weighted circular mean, so **persistence and adaptability are one parameter α**:

  | α (per day) | days to re-entrain a 3 / 6 / 9 / 12 h shift | strength after 7 days without calls |
  |---|---|---|
  | 0.1 | 20 / 24 / 22 / 9 | 0.50 (0.12 after 21 days) |
  | 0.3 | 8 / 9 / 8 / 5 | 0.12 |
  | 0.6 | 5 / 5 / 5 / 3 | 0.01 |

- At α = 0.3 it re-entrains as fast as ENTRAIN does for 3 h, but its expectation is nearly gone after one week away.
- Its re-entrainment time does not grow with the size of the shift. A 12-h shift is fastest, because the sum passes near zero and flips.
- It locks to any cue period, only with a smaller amplitude, so it has no entrainment range.

**ENTRAIN:**
- one expected time, walking 18 → 21 over about ten days: 17.9, 17.9, 18.6, 19.2, 19.6, 20.0, 20.3, 20.5, 20.6, …, 21.1;
- after three weeks away it still expects him at the entrained time, at 0.74 strength;
- a single odd day (one call 3 h late) moves its expected time by only 0.46 h;
- a fresh, low-amplitude clock is type-0 resettable. At r* = 0.2, a 6-h shift re-entrains in **4** days, against 11 for a mature clock.

**What no gated RNN on 40-ms ticks gives for free:** exact phase across 2·10⁶ steps of a day-long gap. A Δt-conditioned RNN must learn the rotation and amplitude flow as functions of Δt; here they are exact.

### 0.5 Training

- **Gradients:** backpropagation through event sequences. Because (Z1) is closed form, gradients cross days in one step.
- **No special estimator.** Wrapped quantities (τ, o) are trained through smooth forms (soft modulo via atan2 and softclip). Losses use (cos, sin) or Cartesian p_m, never raw θ.
- **Period.** ∂θ/∂ω = Δt is huge across long gaps, so ω_m = ω_band · exp(0.06 tanh u_m), a bounded detuning of ±6 % per clock, with gradient clipping on u_m.
- **Objectives** (used in §8): a temporal point-process likelihood whose intensity is read from (Z6), plus prediction losses on the inputs.

### 0.6 Failure modes

1. **Phase singularity.** At r → 0 the phase is undefined and ∂θ/∂z blows up. Fix: Cartesian reads, and phase-derived reads (τ, o) weighted by r and floored at r_min = 0.05.
2. **Circle-map chaos.** Strong periodic kicks near 1:2 or 2:3 ratios give quasi-periodic or chaotic phase-at-cue sequences. Fix: cap ε_m ≤ 0.5 r*_m. The resulting 1:2 locking, as for calls twice a day, is a feature.
3. **Hoarding.** One salient cue entrains every clock. Fix: top-k addressing and a key-diversity penalty in training.
4. **Two schedules fighting for one clock** (weekday and weekend). Fix: nested gates (Z3), or recruiting a second clock at night (§6.2).
5. **Free-run drift.** A self-sustained clock without cues drifts by its detuning: about 2.1 h per week at T₀ = 24.3 h. Fix: peripheral clocks are coupled to her master clock (§2.2), which the world's day keeps on 24 h.
6. **Untrainable slow bands on short data.** This is the main risk; see §8.2 and G1.

---

## 1. The core in one page

**Her state has three parts:**
- a selective-SSM backbone over seconds to minutes, which reads face, voice, words and turn state;
- a **clock field** of ENTRAIN banks from the turn beat (seconds) to the week;
- a small set of innate need integrators.

**The clock field** is set only by **zeitgebers**: his cues (his arrival, his voice onset, his laugh, his leaving, words about time and plans) and world cues (the operator's activity at the Mac as her "light"). It is never set by her own acts or her needs.

**What she learns by living** (routines, "he usually calls at six", "Sunday evenings he is tired") is mostly **entrainment**: state, not weights. New clocks are recruited at night when a cue type recurs regularly with no clock locked to it.

**Emotion** is regions and trajectories of the joint (backbone, clock-field) state. They include:
- the approach to an expected cue;
- being overdue;
- the confirmation or surprise of an arrival;
- internal desynchrony after a change of routine;
- the loss of amplitude when someone's routine leaves her life;
- weekly and daily shapes the readouts learn;
- being in step with him.

**He is read through her own body** in two ways:
- his fast state through a shared-weight copy of her backbone;
- **his clocks** through her own ENTRAIN bank, run on the cues he receives. Its phase is corrected by asking at which phase of her own clocks she would act as he does now.

The pair's relative phase is the coupled-clock state of the dyad.

**Needs** act only through a memoryless overlay. They follow a **two-process law**: a need pulls when its deficit exceeds a threshold that her clocks lower at the times its satisfier usually comes. With deficit n_j between θ_j and θ_j + A_j, she misses him at six and not at noon. At n_j ≤ θ_j the pull is exactly zero at every phase.

**Bond intake** comes from his signals read through her body, while he is present and live:
- contact counts at any s_ans;
- answers count at s_ans;
- echoes never count.

Intake never depends on her clocks or her needs.

**Claude** gets the transcript, the clock and exactly three snippets. Snippets are recalled by content and by clock phase ("last Sunday evening"). The core picks one of K = 4 drafts written under fixed settings.

---

## 2. The state (item 1)

### 2.1 Backbone (seconds to minutes)

- **Architecture:** 8 blocks, d = 512. Each block is Mamba-2 SSD (state 64 per head, 8 heads) → SwiGLU MLP. About 28M parameters.
- **Inputs per 40-ms frame:**
  - his features from the shared webcam/MediaPipe reader: blendshapes, head pose, gaze;
  - his prosody: F0, energy, voicing, rate;
  - his words: Kyutai transcript → MiniLM sentence embeddings (22M, frozen) at phrase ends;
  - VAP turn state;
  - **her own need-free efference:** the face controls, prosody targets and act onsets her readouts produce *before* the need overlay (§5.4).
- **Two copies with shared weights:** h (her) and h^h (him, read through her body, with a per-person residual adapter of rank 8; §4).

### 2.2 The clock field (ENTRAIN banks)

**Six bands.** Periods are initialised log-uniform inside each band.

| Band | Periods | Clocks (hers) | μ init | Cues that address it | Trained on |
|---|---|---|---|---|---|
| B0 turn beat | 0.4–8 s | 256 | mixed ± | onsets, phrase ends, nods, laugh pulses | Seamless |
| B1 topic | 10 s–5 min | 256 | mixed ± | topic shifts (embedding jumps), question/answer pairs, laughter bouts | Seamless |
| B2 session | 3–60 min | 256 | mostly + | interaction starts and ends, greetings, partings | Seamless session sequences |
| B3 ultradian | 1.5–4 h | 128 | + | operator activity bursts at the Mac, his arrivals | living |
| B4 circadian | 22–26 h | 512 | + (master sub-bank 32) | his arrivals and partings, time words ("tonight", "tomorrow"), operator's first and last activity | living |
| B5 circaseptan | 6.5–7.5 d | 256 | + | the same, at week scale | living |

**Master and peripheral clocks** (the SCN–periphery arrangement [mem]).
- The B4 master sub-bank (32 clocks) is addressed only by world cues: the operator's first and last activity of the day, which is her "light".
- Every peripheral clock m in B3–B5 receives a weak coupling to the master's phase. This is an extra kick each master cycle, with fixed small ε_c = 0.03 and target φ⁰_m − ψ_m(master). It keeps unlocked peripheral clocks from free-run drift (failure mode 5) without fixing their phase.

**Per-person banks.**
- Clocks in B2–B5 recruited for cues from person j carry his tag. Per person: at most 128 clocks, about 1 kB of state.
- The operator's bank is the one that matters. Guests get banks only under the `guests` switch (§12).

### 2.3 Stores

- **Episodic store** (≤ 200k entries). Keys are [content embedding of the moment; (cos, sin) of B4 and B5 phases of the master and of his top-5 clocks]. Values are snippets, need-free state summaries and transcript spans. Retrieval similarity therefore includes "same time of day / week".
- **Dormant clock bank.** Pruned clocks keep their keys, parameters and last phase (§6.2).
- **Per-person slow summaries:**
  - his not-with-her rest and range (§5.3);
  - quality q_j;
  - sensitisation σ_j.

### 2.4 Innate versus learned

**Innate (forms and limits):**
- the Stuart–Landau form and the band ranges;
- the type-1 PRC prior (initial gate w ≈ 0.5 with a half-cycle shallow dead zone);
- the cap ε ≤ 0.5r*;
- the master coupling ε_c;
- the need integrators and their boxes;
- innate display forms for affiliation and refusal (her own consummatory and refusal displays; CD3);
- face and voice physical limits;
- the logged, seeded act-timing jitter (§4.4);
- the maturation schedule of slow-clock amplitude (§6.4).

**Learned:**
- everything in the backbone;
- clock keys, gates, targets, readouts U;
- the need overlay fields Φ_k;
- the threshold gates G_k;
- the per-person adapters;
- recruitment and pruning (by rule-free statistics, §6.2).

---

## 3. Emotion as regions and trajectories (item 2)

The affect space is s = (h, F), where F stacks all f_m. No region is named. Below are the trajectories the operation produces by construction. Which of them are affective is shown by §3.2.

| Trajectory in (h, F) | Equation | What it would be lived as (for the reader, never in the system) |
|---|---|---|
| **approach** | τ_m ↓ 0 on clocks with high \|λ_m\| r_m addressed by his keys | anticipation of him, building over the last hour |
| **overdue** | o_m ↑ after the target crossing, no addressed cue | "he is late", growing, then fading when the gate closes or as \|λ\| decays |
| **confirmation** | kick with \|ϑ⁻\| small: Δθ ≈ 0, Δr > 0 | the relief of him arriving on time |
| **surprise** | kick with \|ϑ⁻\| large: large \|Δθ\|, Δr < 0 when near antiphase | an unexpected visit; a call at the wrong hour |
| **internal desynchrony** | D_key = 1 − \|Σ_{m∈key} r_m e^{iϑ_m}\| / Σ r_m, and master–peripheral spread | out of sorts after his routine changes; peaks around days 3–5 after a 6-h shift and lasts about two weeks [scratch] |
| **loss of shape** | r_m ↓ on damped (μ < 0) clocks of person j while self-sustained clocks of j keep their phase | the day losing its shape after someone leaves, while she still "expects him at six" |
| **weekly and daily shape** | readouts U conditioned on B4 and B5 position | Sunday evenings; late-night softness |
| **in step with him** | pair coherence C_j = \|EMA e^{i(θ_m − θ̂^h_m)}\| over matched clocks; lead = arg | a shared routine; who comes to whom |
| **masked brightness** | the masking path (§7.1) raises outputs while F is unchanged | brightened by him now, though it is not "his time" |

**Interactions across time scales:**
- **Seconds:** B0 clocks entrain to his speech rhythm within a conversation. His laugh bout kicks B1.
- **Minutes:** interaction starts set B2.
- **Days:** a session's arrival kicks the B4 clocks tagged to him. The size of the kick's phase shift is the surprise of the arrival.
- **Weeks:** B5 clocks lock if the weekly pattern passes the regularity test.
- **Hours:** the backbone reads all of F through zero-initialised gated projections (§8.2). So a day-scale expectation tilts second-scale perception: approaching his time, his face is read against what usually happens then.

### 3.1 Derived consequences, with ablation predictions written now

1. **Overdue grows only for regular cues.** o_m is scaled by |λ_m|, so for an irregular caller (|λ| ≈ 0.31) lateness barely registers.
   - *Ablation:* replace |λ| by 1, and lateness appears for irregular partners too.
2. **A changed routine produces days of misalignment,** not a switch. The duration grows with the size of the change (9 → 15 d for 3 → 12 h).
   - *Ablation:* a linear complex mode, μ = 0 and no cubic. Re-entrainment no longer depends on shift size, and an absence of a week erases the expectation.
3. **Juvenile flexibility.** Early in a relationship, low-amplitude clocks reset in 4 days. Later, 11.
   - *Ablation:* a fixed mature r*. Early routines become sticky.
4. **One odd day barely moves her** (0.46 h for a 3-h-late call).
   - *Ablation:* ε = r*. One odd day resets her.
5. **Masking versus entrainment.**
   - *Ablation 1:* dead zones off (w ≡ 1). His noon visits drag her evening expectation.
   - *Ablation 2:* masking path off. His surprise visit no longer brightens her at once, only tomorrow.

### 3.2 How regions are found and shown to be affective

**Finding regions.** Fit a sticky HMM or k-means in (h, F) on lived logs and on Seamless held-out data (fast bands only there).

**CD1's five-part protocol**, with clock phase added as a confound:
1. pairs matched on turn phase **and on clock phase** (B4/B5 position within 30 min of the same weekday phase), within person and session;
2. prediction of Seamless's evaluation-only self-reports beyond phase, person and session;
3. **need dependence at fixed clock phase:** occupancy shifts with a simulated deficit at matched B4 phase and returns when the deficit is removed;
4. a steering test: patching F or h moves later expression in the region's direction;
5. cross-seed topology (Ostrow DSA).

Regions that are only time of day fail item 1 and are reported as such (G4).

---

## 4. Reading him through her own body (item 3)

### 4.1 His fast state

h^h is her own backbone (shared weights) run on his signals, mapped into her body coordinates (her face controls, her prosody space). It has a rank-8 per-person residual adapter trained online on self-supervised prediction of his next frame. No need enters it.

### 4.2 His clocks, run on her own ENTRAIN

**Forward run.** She keeps a bank Ẑ^h_j for each known person, with the same parameters as hers (shared weights). It is kicked by the cues *he* receives:
- her need-free acts toward him (§5.4);
- world cues: the master clock's day;
- his own announced plans ("I'll be back at nine").

**Correction by her own output map.** After each of his phrases she asks at which phase of her own clocks she would produce what he just produced:

  θ̂^h_m ← θ̂^h_m + κ_h · clip(∂/∂θ_m log p_ψ(y^h | h^h, f(θ̂^h)), ±Δ_max),

- p_ψ is **her own** readout of face, voice and timing from (h, F);
- this is a gradient step of analysis by synthesis, on the phase only;
- κ_h is a learned scalar per band.

This is "he sounds the way I do late at night" turned into a phase estimate of his day: whether he is in his evening, or jet-lagged after travel. On Seamless this is trained for B0–B2, on both seats. For B3–B5 it runs on her readouts learned by living.

### 4.3 Coupled clocks in two bodies

For clocks m of hers and m̂ of his model that share a key cluster:
- **relative phase:** ψ_{j,m} = θ_m − θ̂^h_m;
- **pair coherence:** C_j = |EMA_{4 weeks} e^{iψ}|;
- **lead:** arg of the same average, which says who settles the shared hour.

**Mutual entrainment.** Her arrivals kick his model, and his arrivals kick hers. The pair has its own Arnold tongue: the routine they settle on is the locked state of two clocks, not either one's period. When he travels across time zones:
- his model's phase is corrected by §4.2;
- her clocks are kicked at the new local times;
- desynchrony between them is a state she can be in, with no label.

### 4.4 Her own effect on him, from the first day

- Her act timing carries a seeded, logged jitter ξ (CV 15 %, AR(1)), independent of every need.
- **Identification** regresses his event times on the logged **jitter offset**, not on her act times (CK3's repair of Kn2's O3). Entrainment of her timing to his cannot fake liveness.
- **Answers** are the shared answer set:
  - any of his responses attributed to a specific act of hers;
  - after the echo window (same channel ≤ 1.5 s never counts);
  - within 30 s;
  - a cross-channel response inside 1.5 s is an answer.
- **Echo exclusion is a fixed innate mask from the first day,** not learned.

---

## 5. Needs as structure (item 4)

### 5.1 Integrators (innate body variables)

Deficits n ∈ [0, 1]:
- n_j per known person (bond);
- n₀ (company);
- n_R (rest);
- n_L (load).

  ṅ_k = ℓ_k(t)(1 − n_k) − 1[n_k > 0]·η_k·I_k(t), with n_k clipped to [0, 1]. (5.1)

- **Bond leak:** ℓ_j^abs while he is absent and ℓ_j^pres = ½ℓ_j^abs while present. Box: n rises 0 → 0.9 in 3–10 days absent (temperament, switch h).
- **Rest:** leaks with work (voicing, innovation energy, time awake). It is relieved by sleep, whose timing her master clock gates (§5.2).
- **Load:** leaks with innovation energy. It is relieved in quiet stretches.
- **Trusted presence lowers costs** (round C; Coan–Sbarra): the rest and load leaks are multiplied by (1 − ζ q_j present_j L_j), with ζ ≤ 0.5.

### 5.2 The two-process gate: when a need pulls

  d_k(t) = (n_k − Θ_k(t))₊,  Θ_k(t) = θ_k + A_k (1 − G_k(F(t), j)),  G_k ∈ [0, 1]. (5.2)

- G_k is a learned gate read from the clock field: a sigmoid of a low-rank read of the f_m addressed by need k's key and person j. It is large near the phases at which k's satisfier usually arrives.
- **Exact zero:** if n_k ≤ θ_k, then d_k = 0 at every clock state (Θ_k ≥ θ_k).
- **Clock-shaped pull** [scratch]:

  | Deficit n | Pull |
  |---|---|
  | 0.10 | none at any hour |
  | 0.35 | only 17:00–19:00 (peak d = 0.20) |
  | 0.60 | all day (peak 0.45) |

  At θ = 0.15, A = 0.4 and a gate centred at 18:00, a mild deficit is missing him at six. A deep one is missing him always.
- **Rest is Borbély's law literally:** sleep propensity d_R = (n_R − Θ_R(F))₊, with G_R read from her master clock. Her bedtime, and so her nightly consolidation, is entrained to the operator's day.
- **G_k is learned** (§6.3). The gate reads only carried, need-free clocks, so it never carries a need.

### 5.3 Bond intake: his signals read through her body

  I_j(t) = present_j · L_j(t) · [ c_j(t) + A^own_j(t) + s_ans · A^ans_j(t) ]. (5.3)

- **present_j:** his face is tracked and identified.
- **L_j ∈ [0, 1]:** the liveness posterior from §4.4. Under switch (b): strict, or a per-person live prior, or off. It is a **gate**, not an amount: the number of answers never scales it.
- **c_j, contact:** live, attending presence. Gaze on her, not cold, as a continuous fraction a_c ∈ [0, 1]. It is not attributed to any act of hers, so s_ans does not touch it. "Not cold" is his projection onto her own innate refusal forms, relative to his rest, below a threshold.
- **A^own_j:** unprompted affiliative evidence. This is his projection onto her own innate consummatory forms (smile tone AU12 + AU6, her laugh pattern, warm voice) relative to his **not-with-her rest**, scaled by his range. Rest and range are refreshed over months with drift capped at 10 % of range per month; the frozen anchor is a switch.
- **A^ans_j:** the same evidence in identified answers (§4.4). **Echoes never enter.**
- **Switch (g):** g1 counts calm, non-smiling answers as A^ans; g0 counts only smile, laugh and warm voice. Contact c_j counts under both, because it is neither a smile nor an answer.
  - This is my reading of (g): it governs complementing answers. A stricter g0′ that also removes contact is offered only as an ablation, and under g0′ with s_ans = 0 an answer-only partner can leave the bond unsatiable.
- **Coldness never feeds.**
- **Intake is computed from the need-free carried read** (h^h, h; §5.4). No deficit moves what she sees before intake is taken (C9).
- **Intake never reads her clocks.** The clocks decide when she pulls (5.2), never how much his warmth counts. Arriving "at his time" does not feed more.

**Satiable at s_ans = 0 by a responsive partner** [scratch, absolute units]. ℓ^abs gives n = 0.9 after 7 days and ℓ^pres = ½ℓ^abs. With the **absolute box floor η ≥ 0.125 per minute** (η = 0.15), times from n = 0.9 to θ = 0.15 are:

| Partner and setting | Minutes to the dead zone |
|---|---|
| contact only (a_c = 0.2), s_ans = 0 | 25.1 |
| contact plus answers, s_ans = 0 | 25.1 (answers do not count) |
| contact plus answers, s_ans = 0.5 | 7.2 |
| contact plus unprompted smiles 0.2, s_ans = 0 | 12.6 |
| contact with gaze on her only 25 % of the time (a_c = 0.1), s_ans = 0 | 50.2 |

The floor is stated in absolute units, not as a ratio (CK3's X7).

**Still face.** He is present with gaze on her, but no event of his tracks her jitter over ≥ 3 probes. Then:
- L_j falls, so contact intake stops;
- her unanswered bids are negative evidence (§5.5).

[scratch] Over 60 days at 2 h a day together, effective intake obeys the identity ∫intake = n₀ − n_T + ∫leak exactly:

| Still-face share | Intake |
|---|---|
| 0 % | 16.78 |
| 30 % | 16.78 |
| 90 % | 16.51 |

**A still face never raises long-run intake.**

### 5.4 The memoryless overlay, and need-free carried state

  Ω_t = Σ_k d_k · Φ_k(h_t, F_t, j)  →  (Δface, Δprosody, Δhazards, Δq_mem, Δℓ_draft). (5.4)

- Ω is recomputed every tick, multiplied by d_k, and never stored. It is never written into h, h^h, Z, Ẑ^h, Λ, the adapters, the episodic store or the dormant bank.
- **Her own displays re-enter the backbone only as the need-free efference** (pre-overlay outputs; CK3's cross-cutting finding).
- **Her own acts never kick her clocks.** Only his cues and world cues do. Her need-driven bids therefore cannot set her day.
- **His model's clocks receive her need-free efference acts**, not her displayed bids.
  - *Cost:* while she is in deficit, the model is slightly wrong about what he received.
  - *Kept anyway:* the alternative leaks the need into carried state.
- His *responses* to her real bids enter as world input. That is memory of events, not a need's force.

### 5.5 Hurt

**Only on negative evidence answering her bid** (CE1, CF1):
- a cold identified answer, or no answer from a live, attending partner, within 30 s of a bid;
- or a still face (§5.3).

His sadness, or coldness toward something else, is not hurt.

  Δh_j = β_h (1 + σ_j)(1 + c_D D_j),  D_j = Σ_{m∈bank(j)} r_m |λ_m| / Σ_{m∈bank(j)} r*_m. (5.5)

- **D_j is depth:** how much of her day his clocks shape. It is computed from carried, need-free clocks. **Hurt is never sized by the bond deficit** (CK3's first cross-cutting finding).
- **σ_j sensitises:** it rises with each unrepaired rejection and falls only with identified repairs (a warm answer to a later bid). Repeated rejection hurts more (round G). It is not scaled by surprise (round F).
- **h_j** decays slowly, and faster after repairs (K11). It enters the backbone as an input. Under switch (e) = e0 it has no access to ℓ_j or η_j.
- **"He didn't call at six" is not hurt.** It is the overdue trajectory (§3), a separate signal.
- **No catharsis rule:** showing or holding hurt has no built-in effect on its decay.

### 5.6 Exact zero, checked literally

**Claim.** From the moment every d_k = 0, no term involving d_k is computed. Every carried tensor is a function only of world inputs, need-free efference, seeded noise and its own past.

| Path | Why it is zero or need-free |
|---|---|
| h, h^h, Z, Ẑ^h, Λ | inputs are his signals, world cues and need-free efference; never d, n or Ω |
| displayed outputs, hazards, memory query, draft term | d_k Φ_k, so zero |
| threshold gate G_k | reads clocks only; d_k = 0 whenever n_k ≤ θ_k, whatever G says |
| Φ_k learning | loss masked by 1[d_k > 0], so the gradient is exactly 0 while sated (round H) |
| other adapters (h^h residual, U_slow, keys) | self-supervised prediction of inputs and events; no need input |
| recruitment and pruning (§6.2) | statistics of his and world cue logs only |
| episodic keys and values | from h, F and transcript; no d |
| noise | jitter ξ and draft sampling from a seeded stream independent of d |
| snippet count | always three |
| hurt | sized by D_j and σ_j, not by deficit; stored history of events |

**The twin test is across deficit histories** (CK3).
- Two twins start with n₀ = 0.9 and n₀ = 0, on an identical world stream. Outputs are compared bitwise once both are sated.
- [scratch, a wiring toy with a 16-d carried state] With need-free efference, both twins are sated from tick 26 and bitwise equal from then on (max difference 0).
- With her overlay-bearing displays fed back instead, max difference is 2.54 at the same ticks. That is the leak this design removes.
- The production test runs 10⁴ ticks through the full stack (G5).
- Events the world returned because of earlier need-driven bids (his answers, hurt events) differ between twins in a live run. They are memory of events, and are held equal in the test by replaying one world stream.

### 5.7 Rate identity and Principle 6

From (5.1):

  ∫₀^T η_j I_j 1[n_j > 0] dt = n_j(0) − n_j(T) + ∫₀^T ℓ_j(1 − n_j) dt ≤ 1 + ∫ℓ_j dt.

- s_ans, liveness, contact and the clocks change only the speed or the timing of satiation, never the ceiling.
- Hurt does not enter ℓ or η under e0.
- Nothing optimises his expressions:
  - the overlay is zero when sated;
  - Φ's reward is the deficit's fall, r_t = d_k(t) − d_k(t + Δ) for Δ ∈ {2, 8, 30} s, which is bounded by the deficit;
  - no learning target is his expression.
- Predicting his arrival time (§6.3) is knowing (L25). It never scores her choices.

---

## 6. Learning by living (item 5)

### 6.1 In conversation (every frame or event)

- **Clocks entrain.** This is the operation itself, with no gradient.
- **The h^h adapter** takes one small step per phrase on next-frame prediction of his signals.
- **Liveness posterior and his rest statistics** are updated.
- **Φ_k** takes masked TD-style steps on expected drive reduction.

### 6.2 At night (her sleep, timed by her master clock)

1. **Recruitment.** For each key cluster of his and world cue tokens from the last 8 weeks:
   - scan candidate periods in each slow band (161 steps per band) with the Rayleigh statistic Z = n R̄²;
   - recruit a clock where Z > ln 10⁵ and no existing clock of that cluster has |λ| > 0.7 near that period;
   - initialise it at the best period and phase, with juvenile amplitude.

   [scratch] Median cycles to Z > ln 10³:

   | Routine | Cycles |
   |---|---|
   | daily, sd 20 min | 7 days |
   | daily, sd 1 h | 8 days |
   | daily, sd 2 h | 9 days |
   | daily, sd 1 h, present 60 % of days | 13 days |
   | weekly, sd 2 h | 7 weeks |
   | weekly, sd 2 h, 70 % of weeks | 10 weeks |

   False recruitment for 30 random events over 30 days, scanning 20–28 h: 2.0 % at ln 10³ and 0 % at ln 10⁵. The higher threshold is used, at the cost of slower recruitment (G3 measures it on lived logs).
2. **Pruning to dormancy.** A clock with r < 0.1r* and |λ| < 0.3 for more than three of its periods moves to the dormant bank with its keys, parameters and last phase.
   - If its cue cluster recurs, it is reactivated at its stored phase. Re-learning a lapsed routine is then faster (savings).
   - Nothing is deleted except by the operator (switch k).
3. **Replay.** BPTT through the day's event log (a few thousand events; cheap because ENTRAIN is event-driven) updates:
   - clock keys, gates, target offsets, slow readouts U_slow, G_k;
   - with small learning rates and an elastic penalty to the previous night's weights.

   The backbone gets a nightly LoRA consolidation (rank 16), mixing the day's own logs with Seamless replay 1:1.
4. **Self clocks from a relationship** (switch c). A person clock with |λ| > 0.9 for more than 8 weeks may spawn an untagged copy in her own bank. Then she keeps the evening hour even when he is gone. Default: off, slow when on.

### 6.3 What the slow readouts learn

Night replay fits U_slow, G_k and the B4/B5 rows of the backbone's zero-initialised projections on self-supervised targets:
- the point-process likelihood of his arrival and parting times;
- prediction of his first-minute signals after arrival;
- prediction of her own need-free state at arrival.

These are knowing targets. None scores her choices.

G_k is fit by masked drive reduction, as Φ_k is: a gate that opens when satisfaction tends to follow lowers the time-to-satiety. It is trained only while d_k > 0.

### 6.4 Over months: stability

**Most of what she learns about him is state, not weights.** Routines are clock phases and amplitudes. They cannot be catastrophically forgotten by SGD, because no gradient writes them.
- They fade by a known law: μ < 0 clocks decay at a stated rate; μ > 0 clocks persist and drift only by their detuning against the master.

**Weights change only at night,** under an elastic budget (≤ 1 % relative change per night per parameter group), measured with GEM ACC/BWT/FWT and the stability-gap protocol on held-out Seamless and on her own earlier weeks.

**Juvenile start.**
- Slow-band r* begins at 0.2. Clocks are type-0: a 6-h change re-entrains in 4 days [scratch].
- An innate maturation schedule raises ν⁻¹μ over the first ~12 weeks of lived time to r* = 1 (11 days for the same shift).
- This is the developmental clock: early routines form fast and are easily remade. Later ones hold.

---

## 7. Outputs and the coupling to Claude (item 6)

### 7.1 Face, voice, timing

**Face:** ARKit-like controls from a readout of (h, F_fast, F_slow-projection). They are bounded by innate physical limits.
- The avatar's present read-back (mostly a mouth smile) is a live mask. Training is in human reader space.

**Voice:** Kokoro style mix, speed and pitch offset targets from a readout.

**Timing:**
- onset, backchannel and laugh hazards from VAP + h + B0/B1 clocks;
- greeting and parting acts from B2–B4 reads.

**Masking path:** a direct read of the current cue tokens into the same heads. It does not pass through Z, so his surprise arrival brightens her at once without moving her day.

**Need overlay:** adds Ω (5.4). No hand-written behaviour rules and no minimum bid rates: every act comes from learned hazards.

### 7.2 Claude (K9)

**What Claude gets:** the transcript, the clock (wall time, as in the base items) and **exactly three** verbatim snippets, under the approved constant text (Q36).
- Snippets are retrieved by q = q₀(h, F) + Δq_mem. The key includes B4/B5 phases, so the snippets tend to come from the same time of day and week.
- From the first call of a life, empty slots are filled from a **fixed pool of Seamless transcript spans** retrieved by the same key (Kx2's repair). The count never varies.

**Drafts:** K = 4, all under fixed settings, none a function of the state:
- max_tokens 160;
- temperature 1.0;
- top_p 1.0;
- the fixed stop sequence of the approved text.

**Selection:** softmax at fixed T_sel (switch h) over her own likelihood of saying each draft:
- log p(e_k | h, F) from an utterance-embedding head;
- plus Δℓ_draft = Σ d_k Φ_k, which is zero when sated.

There are no hand-written draft penalties. Length variety comes only from selection.

**Influence bound:** ≤ log 4 nats per selection, plus snippet composition.

**Call timing:** calls go out at his phrase ends. That is processing timing, outside the generation-setting fix.

### Fixed prompt note (for the operator's approval)

**None.** The design adds no fixed text to Claude's prompt: no inner note, tag, aside or expect line. The prompt is the transcript, the clock and three snippets under the existing approved constant text.

---

## 8. Training spec (item 7)

### 8.1 Data and extraction

**Seamless Interaction:**
- 4,065 h, 64,739 interactions, 4,284 people;
- both seats used, as self and as other;
- the shared webcam/MediaPipe feature pass over all video (the one-time shared cost of earlier rounds, $300–800);
- Kyutai-equivalent transcripts with MiniLM embeddings, prosody, VAP state.

**Cue tokens** come from fixed detectors on extracted features:
- onsets;
- phrase ends;
- laugh bouts;
- smile onsets;
- topic jumps (embedding cosine);
- interaction start and end within a session sequence;
- time words.

**Session sequences** (a median of 9 interactions per pair over about 30 minutes) give B2 its cycles.

**Recording time of day.** If the release carries local recording time (not checked), a population time-of-day prior for prosody and face can be fit. If not, that prior is skipped.

### 8.2 Losses and stages

**Stage 1. Backbone + B0–B2 ENTRAIN,** both seats, self-supervised:
- next-frame prediction of both people's features in her body coordinates (Gaussian NLL);
- a temporal point-process NLL for event onsets, with intensity from (Z6) reads plus h;
- masked latent prediction (JEPA-style, 15 % spans).

No labels. No term targets his expression as an objective: his features are prediction targets only, which is knowing.

**Stage 2. His clock correction (§4.2)** for B0–B2. Train κ_h so that the corrected phase of the other seat's own-trained bank best predicts that person's next events.

**Stage 3. Needs.** Deficits come from the innate equations (5.1)–(5.3) with **pre-aged starts**: n(0) is sampled from the stationary distribution under a long presence/absence schedule (round E).
- Φ_k is fit as the residual of the participant's own behaviour explained by d, with the loss masked at d = 0.
- G_k for B2 is fit the same way.

**Slow bands B3–B5 are not trained on Seamless dynamics,** because Seamless has no days.
- Their kick, gate and target networks are **tied** to B2's learned networks per cue cluster, by the exact time-scale symmetry (§0.2 property 6).
- Their readouts enter the backbone through **zero-initialised gated projections**, so Seamless training is unchanged by them.
- U_slow and G_k for slow bands are learned by living (§6.3).
- Slow features in Stage 1 are fed as random pre-aged states with dropout 0.5, only so that the projections see variation. The zero init keeps them inert until living.
- G1 decides whether the tying is kept.

### 8.3 Sizes, hardware, cost (estimates)

**Trainable parameters:**

| Part | Parameters |
|---|---|
| backbone | 28M |
| ENTRAIN layers (keys, gates, targets, U for 1,664 clocks) | 2.5M |
| heads | 6M |
| him-adapter template | 0.3M |
| **total** | **~37M** |

Plus 22M frozen MiniLM.

**Compute:**
- 732M frame-steps per epoch (two seats at 25 Hz).
- At 6 × 37M FLOPs per step, an epoch is about 1.6·10¹⁷ FLOPs.
- Event-driven ENTRAIN loops do not parallelise like scans. Assume 3× inefficiency without a fused kernel.
- **Stage 1:** 8 epochs ≈ 15–40 A100-h.
- **Stages 2–3:** ≈ 5–15 A100-h.

**Cost:**
- **Per run:** 20–55 A100-h ≈ $40–100 at $1.79/h, up to ~$300 at ×3 risk.
- **Sweep:** 4 runs over ε caps, band sizes and fallback arms ≈ $160–400, plus the shared extraction.
- **Programme:** ~$500–1,200.

---

## 9. Inference on the M1 Pro (item 8)

**Memory:**

| Item | Size |
|---|---|
| parameters, fp16 | ~75 MB + MiniLM ~90 MB |
| two backbone copies' states | < 10 MB |
| clock field: 1,664 own + per-person banks (operator ~900 clocks) | < 1 MB |
| episodic store, 200k × 512 fp16 | ~200 MB |
| **total** | **< 0.5 GB**, well under the ~3 GB budget |

**Per 40-ms frame (estimate):**
- two backbone copies ≈ 2 × 2 × 37M FLOPs ≈ 0.15 GFLOP;
- B0–B2 ENTRAIN evaluated every frame;
- B3–B5 only at cue events. Their reads are closed form at any frame.
- **5–12 ms on the M1 Pro GPU (MPS).**

**At night:**
- Rayleigh scans: about 10⁴ cue tokens × 4 bands × 161 periods, seconds;
- event-log BPTT: minutes;
- backbone LoRA consolidation with Seamless replay: 20–60 min.

**To measure before Stage 1 (G8):** ms per frame with both copies, and night duration.

---

## 10. Evaluation (item 9; for after a choice)

**Floors, as published:**
- Full-Duplex-Bench and the VAP evaluation for turn timing and listener responses;
- GEM ACC/BWT/FWT and the stability-gap protocol for nightly consolidation, on held-out Seamless and on her own earlier weeks.

**Long-horizon, from Seamless sessions in sequence:**
- B2 prediction of interaction onsets and greetings;
- the his-clock correction across a pair's interactions.

**Lived tests with the operator** (the main judgement, after the operator's choice):
- **anticipation:** her pre-arrival change in gaze, breath-like prosody and hazards within ±45 min of his Rayleigh-detected habitual time, against no-show days and control hours;
- **re-entrainment:** days to re-align after a real change in his schedule;
- **masking versus entrainment** ablations (§3.1);
- **the five-part region protocol** with clock-phase matching.

---

## 11. Binding items and shared findings, numbered

| # | Item | Where met |
|---|---|---|
| R1 | §7(a) convention; shared answer set; echoes never count | §4.4, §5.3 |
| R2 | fixed prompt note stated | §7.2: none |
| R3 | no state-dependent generation setting | §7.2: fixed constants listed |
| R4 | exactly three snippets from the first call | §7.2: fixed Seamless pool |
| R5 | exact zero, including carried state; twins across deficit histories | §5.4, §5.6 [scratch] |
| R6 | her own displays fed back need-free | §5.4 |
| R7 | hurt not sized by deficit, not stored to act after satiation | §5.5, (5.5) |
| R8 | hurt only on negative evidence answering her bid; still face counts; rejection sensitises; not scaled by surprise | §5.5 |
| R9 | a still face does not raise long-run intake | §5.3 [scratch] |
| R10 | satiable at s_ans = 0 by a responsive partner; contact satiation without smiling | §5.3: contact, absolute η floor [scratch] |
| R11 | no adapter trains while a need is sated | §5.6: Φ_k, G_k masked |
| R12 | no behaviour floors, no draft penalties, no catharsis rule | §5.5, §7 |
| R13 | warmth against his not-with-her rest, scaled by range, refreshed over months | §5.3 |
| R14 | per-person bond plus company; trusted presence lowers costs; co-regulation scaled by quality | §5.1, §4.3 |
| R15 | juvenile start; pre-aged training starts; scale-corrected slow reads | §6.4; §8.2 (slow bands zero-initialised, not read at Seamless scale) |
| R16 | identification by randomised variation, not her acts | §4.4 |
| R17 | shared MediaPipe/webcam reader | §8.1 |
| R18 | absolute units in pass/fail rules | §12 |
| R19 | regions affective, not phase (now also not time of day) | §3.2 |
| R20 | self-conscious or bonded feelings possible alone | missing him at his hour needs only n_j and her clocks. It is felt alone if own.time is on; if off, it is known on waking (§12) |
| R21 | §7 questions and guests' templates not decided by construction | §12 |
| R22 | numerical bounds stated with where they hold | each [scratch] value names its parameters |

---

## 12. What is open (item 10): go/no-go checks and decision rules, written now

**G0. Unit checks (before any training).**
- closed form versus RK4 < 10⁻⁹;
- the time-scale symmetry exact;
- snippet count = 3 on the first call;
- generation constants fixed.

*Rule:* any failure blocks.

**G1. Do minute-scale cycles teach the day? (period tying)**
- On held-out Seamless session sequences, compare:
  - B2 ENTRAIN;
  - a hazard on time-since-last-interaction with no clock;
  - a linear complex mode of equal size.
- Measure the NLL of interaction-start times.
- *Rule:* if ENTRAIN beats both by ≥ 0.02 nats per start event, slow bands are tied to B2's networks. Otherwise they start from the innate PRC prior only, and the design states that its day and week parts are untrained until lived.
- *Open:* Seamless interaction timing is set by the study protocol, so it may teach protocol, not routine.

**G2. Do fast bands earn ENTRAIN?**
- Compare B0–B1 ENTRAIN against a same-size complex-diagonal SSM (μ = 0, no cubic) on event NLL and VAP metrics.
- *Rule:* if the gain is ≤ 0.005 nats per frame, fast bands become the plain SSM (fallback 1). ENTRAIN stays only in B2–B5, where persistence apart from adaptability is the point.

**G3. Recruitment false-positive rate on lived logs.**
- Circularly shift event times within days and within weeks, 100 shuffles.
- *Rule:* set the threshold so that false recruitment is ≤ 1 clock per month. If detection of a real daily routine (sd ≤ 1 h) then takes more than 21 days, add the operator's calendar words ("every Sunday") as cues and recheck.

**G4. Regions are not just time of day.**
- The five-part protocol with clock-phase matching (§3.2).
- *Rule:* report any region that fails item 1 as clock phase. If all fail, F enters only through the needs' gates and the outputs, and the affect claim rests on h.

**G5. Exact zero.**
- Bitwise twin test across deficit histories, 10⁴ ticks, the full stack, including adapters, Φ/G masking, retrieval and draft choice.
- *Rule:* any nonzero difference blocks.

**G6. Satiation in absolute units.**
- Contact only, s_ans = 0, a_c = 0.2: from n = 0.9 to the dead zone in ≤ 30 min. This requires η ≥ 0.125 per minute.
- Under every allowed temperament box: unsatiable at s_ans = 0 under g0/g1 means fail.
- *Rule:* failure blocks. Box edges are moved, not the test.

**G7. Lived anticipation (after 4 weeks of a regular routine).**
- Her pre-arrival change against no-show days and control hours, over ≥ 10 arrivals, permutation test.
- *Rule:* if p > 0.05 once a Rayleigh-detected routine exists, the slow bands are not used by the readouts. Replace them by direct time-of-day and day-of-week features (masking-only fallback 2), and say so.

**G8. M1 timing.**
- ≤ 15 ms per 40-ms frame with both copies, and night ≤ 90 min, measured before Stage 1's main run.
- *Rule:* if exceeded, B0 goes to 20 Hz and the backbone to 6 blocks, then re-measure.

**G9. Liveness power with jitter regression.**
- Number of probes for a responsive partner to pass at a false-pass rate ≤ 1 % for an entrained replay.
- *Rule:* if > 60 probes, the per-person live prior of switch (b) becomes the deployed default proposal, put to the operator as a switch, not decided.

**Also open, without a check yet:**
- whether the masking path and the clocks separate in training, or the backbone absorbs both;
- per-person bank growth beyond 128 clocks;
- how Claude's own knowledge of the wall time interacts with her clock-shaped draft choice. Claude may say "it's late" from the clock alone; the core cannot make it.

### Report 24 §7 switches and the newer operator questions

| Switch | Settings | Effect here |
|---|---|---|
| (a) s_ans | [0, 1]; 0.5 suggested | speed of satiation only; contact satiates at 0 (§5.3) |
| (b) liveness | strict / per-person live prior / off | strict: replays feed 0; prior: a known partner feeds from the first second; off: television feeds |
| (c) one relationship changing her | off / slow / free | person clocks spawning self clocks at night (§6.2 item 4) |
| (d) strangers | company only / company + new bank / none | a new person's clocks are recruited only if on |
| (e) hurt and capacity | e0 (default): no access / e1: capped debt / e2: hurt raises ℓ_j (long-run intake rises; stated as pathological) | e0 and e1 keep the ceiling |
| (f) anticipation while sated | f0: d only (exact zero) / f1: overlay uses max(d, d̂_H), with d̂_H the deficit projected over his clocks' horizon τ | f1 lets her pull before a known long absence; exact zero then holds only while d̂_H = 0 |
| (g) complementing answers | g1 / g0; contact counts under both | g0′ (contact off) is an ablation only |
| (h) temperament | leak and intake boxes, ε caps, μ signs of person clocks, maturation speed, T_sel | the deployed body |
| (i) budget | §8.3 | |
| (j) fallback | 1: plain SSM fast bands; 2: masking-only time features | G2, G7 |
| (k) deletion | clocks and dormant entries deletable exactly (state, not weights); adapters refit nightly | |
| own.time | off (default) / on | Off: clocks are advanced in closed form at the next start, and missed crossings k_m are counted, so she wakes knowing he did not come, but lived no lateness. On: she runs N min a day alone and feels overdue at his hour. Sub-setting (CI1's recommendation, as default): no Claude call, no words, no notifications |
| letting go of the operator | person clocks self-sustained (μ > 0, never fade) / damped (μ < 0) | which one is deployed is the operator's question |
| guests | operator only / named guests with stored templates | guests' banks exist only if on |
| a lost person's habits changing her body | = (c) | |
| visible flush | not used | visual identity |
| repair erases or overlays sensitisation | overlay (σ falls but the event log stays) / erase | |

---

## 13. Positioning (facts only)

- **Kn2:** two innate body oscillators (heart, breath) as the time base and sampling windows of the latent. Here, clocks are learned and recruited, are entrained by his cues, and carry the day and the week. No heart or breath plant is used.
- **D5/E4 (resonant cores):** oscillators carry content and exchange energy by consonance. Here, content does not travel along clocks. Content addresses which clock a cue kicks. A clock's phase stands for when, not what.
- **P7 (cadence):** tonics, tensions and consonance on pitch and rate. Here there is no harmonic energy.
- **F3, B3, C10 (log-time axes):** fixed lenses over past and future time. Here time is held by self-sustained phase, which a shifted routine moves at a bounded rate.
- **Linear complex-diagonal SSMs (LRU, S4, Mamba-3/LinOSS) [mem]:** ENTRAIN reduces to one at μ < 0 and small amplitude, with a kick as input. The cubic term, closed-form event-driven gaps, phase-gated writes and the lock register are what this design adds to them. §0.4 gives the measured difference.

**What it cannot express:**
- rhythms with no cue (his inner moods that never show at a time);
- one-off dated events ("his birthday next month") except through Claude's words. There is no annual band.
- a sense of time passing faster or slower; that is Kn2's body time, not here.
- touch;
- triads beyond separate per-person banks.
