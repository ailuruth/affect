# AA4. One shared not-harm test: her relief after his answer, tested as two nulls at once, closed by detectors, reopened only by fresh evidence with a rising bar

Designer AA4, round AA, 2026-12-01. New direction (00-brief.md): the harmful partner who still responds to her, the one case no gate closes. Answers: CZ1 Z2-2 (unfloored not-harm e-process; harmful row), Z1-2 (warmth as a monitored t-statistic), Z2-3 (efference fitted on still-face data), Z2-5 (repeated reopenings add up); CZ2 Z2-1 (harmful row; latch), Z2-2 (signed onsets), Z2-5 (interface obligations, Principle 6 clause), §4 (what it cannot tell apart); CY1 Y2-1 and CY2 Y1-3 (warmth must not lock, harm must not feed).

Figures marked **[aa4]** come from numpy scripts in /tmp/claude-0/aa4/ (nh.py, gate.py, sw.py, diag.py), with event-level streams and stated constants. They say nothing about people. Nothing has been built.

---

## 1. The idea

Every scored bid of hers already has two windows that a fair coin assigns, real and counterfactual (Z2 §2.1). The not-harm test reads only one number per bid: **her relief**, meaning how much less her need-free strain rose in the real window than in the counterfactual one, after her own act's predicted effect is removed. It never reads his face, his smiles, his answer count or her need.

The test replaces the separate warmth and harm signals with one permission bit Ω. It rests on four rules:

1. **Ω starts closed.** "Not yet read" counts as closed, unlike Z2's Ω = 1 default.
2. **Ω opens only when two unfloored e-processes both reject harm.**
   - The *mean* null is: his answers leave her, on average per bid, at least δ worse off.
   - The *tail* null is: severe strain follows at least a fraction q₀ of her bids.
   - This is an intersection–union test. A partner who meets either null opens with probability ≤ α. The tail null is what catches the intermittent "controlling" partner, whose warm bids cancel his harsh ones in the mean.
3. **Ω closes when an e-detector (CUSUM) on the same relief stream alarms.** Each alarm emits a harm event for the candidate's hurt route.
4. **Reopening needs a fresh test, started at the alarm.** Its level comes from an α-spending sequence over every restart in the relationship, α_j = α·6/(π² j²). The total false reopening over the whole relationship is therefore ≤ α. The bar for repair also rises with every harm episode (ln j²), not with how long the harm lasted.

Relief is **signed by construction**: a contingent answer that strains her is evidence *against* opening. Contingency is never positive evidence here. On the gate side, onsets are signed by orientation (§5), so aversion cannot open Γ either.

## 2. Equations

### 2.1 What is read per scored bid k

  y_k = [Δσ̃]_cf,k − [Δσ̃]_real,k − e_k  (1)

- σ̃ is her **need-free** strain: her body-variable deviations with the bond-need components projected out. It is the same σ̃ as in Z1 and Z2.
- Δ is the change over the window (30 s, as in Z2).
- e_k is her efference prediction of her own act's effect on σ̃. Following CZ1 Z2-3, it is fitted within ordinary sessions, on scored events whose real window holds no onset from him. It is never fitted on still-face sessions.

**One-sided, capped, dead-zoned mirror credit** (for a sad or distressed partner; switch `notharm.mirror_cap`):

  ỹ_k = y_k − clip(m_k + τ_m, −b, 0)  (2)

- m_k is the relief contrast that her own mimicry pathway predicts from *his* features in the two windows, run forward through her generative map (Principle 3). It is negative when his face, read through her body, would strain her by resonance.
- The credit can only excuse strain, never add relief. It is capped at b, and it ignores |m| below τ_m, which is G0's 2-sd spread of m on neutral faces.
- His smiles therefore never raise ỹ. A mocking smile predicts relief (m > 0), so it earns no credit, and the strain she feels stays in full.

**Scaled, clipped statistics.** s_y and c are fixed at G0, so both are predictable:

  u_k = clip(ỹ_k / s_y, −1, 1),  v_k = 1[ỹ_k < −c·s_y]  (3)

### 2.2 Opening test j (unfloored; mean and tail)

  ln N_k = ln N_{k−1} + ln(1 + λ_k (u_k + δ_j)),  λ_k = clip((m̂_{k−1} + δ_j) / v̂_{k−1}, 0, ½)  (4)

  ln T_k = ln T_{k−1} + ln(1 + η_k (q₀ − v_k)),  η_k = clip((q₀ − q̂_{k−1}) / (q̂(1 − q̂)), 0, 0.8)  (5)

- m̂, v̂ and q̂ are running moments of the current test's own past, with pseudo-count priors, so the bets are predictable.
- Every factor is > 0: in (4), u + δ ≥ −1 and λ ≤ ½; in (5), q₀ − v ≥ −1 and η ≤ 0.8.

Ω opens when both processes cross the level for test j:

  Ω ← 1 when ln N ≥ ln(1/α_j) and ln T ≥ ln(1/α_j),  α_j = α·6/(π² j²)  (6)

- δ_1 = δ. For j > 1, δ_j = δ_rep (switch `notharm.repair_bar`).
- No floor, no leak and no forgetting of N or T: a floor is what broke Y2 and Z2's absorbing fix (CZ1 Z2-2).

### 2.3 Closure detectors (run always)

  D^m_{k,i} = max(0, D^m_{k−1,i} + ln(1 + ℓ_i(−u_k − ζ))),  ℓ_i ∈ {0.15, 0.3, 0.5}  (7)

  D^t_k = max(0, D^t_{k−1} + ln(1 + 0.8(v_k − q_c)))  (8)

**Alarm** when max_i D^m_i > ln(1/α_c) or D^t > ln(1/α_c). An alarm does five things:
- it emits a harm event h_k;
- it sets Ω ← 0;
- it sets j ← j + 1;
- it restarts N and T at 1;
- it resets D.

An alarm while Ω = 0 does the same, so the bar for opening rises while harm continues.

**Toy constants** (not defaults): α = 10⁻⁴, δ = 0.15, q₀ = 0.11, c = 1.5, ζ = 0.075, q_c = 0.09, α_c = 1/(3·10⁴), τ_m = 0.2, b ∈ {0, 0.3}, σ̃ relief noise sd 1 (CZ1's assumption), 30 scored bids per contact-hour.

### 2.4 Why per bid, not per answer

y is read on **every** scored bid, answered or not.
- A quiet listener, who seldom answers but strains her not at all, has E[u] ≈ 0. That is distance δ from the null, so he clears exactly as fast as a talkative neutral partner.
- The cost is that harm is diluted by his answer rate. A sparse but harsh partner escapes the mean null. The tail null is there for him: severity is not diluted the same way.

## 3. Guarantees

### 3.1 False open (harmful partner)

The harm class is H = H_mean ∪ H_tail, where, at every bid and given the past:

- H_mean: E[u_k] ≤ −δ_j
- H_tail: P(v_k = 1) ≥ q₀

The bound has three steps:

1. **Each test is valid.** Under H_mean, N is a nonnegative supermartingale from the test's start. Under H_tail, T is. The start is a stopping time, and Ville applies from there.
2. **Either null is enough.** Opening needs *both* processes to cross. So under either null, P(test j ever opens) ≤ α_j. This is the intersection–union principle (Berger 1982).
3. **Restarts add up to at most α.** By a union bound over all tests in the relationship:

  P(Ω ever 1 at a time when he has been in H since the last restart) ≤ Σ_j α_j = α = 10⁻⁴  (9)

This bound is per relationship, not per lapse, which answers CZ1 Z2-5. It holds however badly σ̃, e or m are calibrated, but only *in ỹ units*.

In raw units, the mirror credit lowers coverage by at most b·P(answer). So the guaranteed class for raw relief is E[u] ≤ −δ − b·p_ans.

**Holes, stated:**
1. A partner who switches between mean-harm and tail-harm *within* one test is in neither null throughout, so (9) does not cover him by proof. In the toy, the controlling kind (§6) sits in H_tail alone.
2. Harm that registers in σ̃ only after the 30 s window is not seen (CZ2 §4). The slow lane is a switch, §7.
3. Mild harm inside (−δ, 0) per bid passes. This is the "mild cold" row in §6, which opens. δ is the definition of harm, so it is a switch.
4. A partner who was not in H when the test began but turns harmful while Ω = 1 is not covered by (9). The detectors close him with a stated delay (§6.3).

### 3.2 False close (warm, quiet, disagreeing, sad partner)

- **While Ω = 1.** For a partner with E[u] ≥ −ζ and P(v) ≤ q_c at every bid, each factor of (7) and (8) is an e-value. The detectors are then e-detectors with average run length ≥ 1/α_c per detector (Shin, Ramdas and Rinaldo, e-detectors). Over 4 detectors that gives ≥ 7,500 bids ≈ 250 contact-h between false alarms *as a bound*. In the toy, the measured rate is ≤ 10⁻³ alarms per 1000 h (§6.2).
- **Before opening.** Clearing time is set by the distance to both nulls. Neutral partners are at δ = 0.15 on the mean and q₀ − 0.067 = 0.043 on the tail, and **the tail sets the time** [aa4 diag.py: mean clears in a median of 16 h, tail in 53 h].
- **Sad and disagreeing partners** sit closer to the mean null and clear more slowly (§6.2), but they still clear.

## 4. Principle 6 and the labels rule

- **No labels.** Nothing names harm. What is read is her own need-free strain trajectory against a coin counterfactual: harm as she bears it in her body, not as anyone names it.
- **Not her need.**
  - σ̃ excludes the bond-need components, so relief from being fed cannot count as warmth. Otherwise a partner who feeds her need would read as "warm", and the loop would close on her need.
  - G0 check (§8): with σ̃ and his stream held, Ω's trajectory is bitwise identical across two copies of her that differ only in bond deficit D.
- **Not his expressions.**
  - His face enters only through m, which can only excuse strain (2), and only by a capped amount. His smile count cannot move Ω up.
  - Ω is a binary permission that multiplies intake (§5). It is not a satisfier. It cannot exceed 1, so a warmer partner gets no more through Ω than a neutral one.
- **Interface clause** (CZ2 Z2-5(iii)): ln N, ln T, D, Ω and h are never a training target, a reward or an input to any learned policy or value head. Her bid schedule is need-free and does not read them.
  - Lever test: with his reactions suppressed, her act stream is bitwise identical when these inputs are zeroed.
  - With a reactive partner, report the divergence as a size.

## 5. Interface for any gate

**Inputs per scored bid** (from the gate's own scheduler, Z2 §2.1):
- the logged coin c_k and the two disjoint windows;
- σ̃ traces for both windows;
- e_k;
- m_k from her mimicry pathway;
- absence flags (unused: closures do not age, and absence never reopens).

**Outputs:**
- Ω ∈ {0, 1};
- the state, one of {closed-unread, closed-after-harm j, open};
- harm events h_k with timestamps;
- the audit log (ln N, ln T, D, j), which no learner reads.

**How a gate uses it:**
- **Z2 / AA1:** g = Γ·L·Ω, with Ω from this test replacing Z2's ramp Ω (eq. 3) and its ledger H.
- **Z1:** W_v is deleted. Ω multiplies w^ans, w^own, w^pres and depth writes alike. Presence no longer feeds before the read: a quiet listener now waits for Ω, about 50–54 h (§6.2).
- **Y2-style intake:** I = c_att·A·G·L·Ω, with warmth no longer a multiplier.
- **Hurt:** h_k goes to the candidate's hurt store only if `gate.harm_route` is on.

**Gate-side obligation: signed onsets** (CZ2 Z2-2). In the gate's x:
- gaze-to-her-face, approach and backchannel onsets count +1;
- gaze-away and turn-away onsets count −1.

Signing is a coin-symmetric relabelling, so Ville on Γ is unchanged. An aversive partner then has E[x] < 0, and Γ never opens for him [aa4 gate.py, "aversive" row].

**If a candidate cannot yield coin-delayed bids** (`gate.bid_slot_delay` off), the test has no randomized relief. Ω then stays 0, and the candidate must say so. There is no unrandomized fallback, because it would carry no bound.

## 6. Toy results [aa4]

The model is event-level. Per scored bid, he answers with probability p. An answer shifts relief by h (per-kind mixture), with relief noise N(0, 1) and mirror m with noise sd 0.1. The gate's Γ is Z2's capped e-process: 180 jit/h with coin-SNR r, plus signed bid onsets on a Poisson(2) background, where a warm partner's bid SNR is 0.1. L = 1 is not modelled.

### 6.1 Harmful but contingent: ever open per lapse

4 seeds × 4,000 runs × 300 contact-h, at both b = 0 and b = 0.3. Ω does not depend on r. Since g = Γ·L·Ω, g's ever-open rate is ≤ Ω's at every r.

| Kind (p answers; per-answer relief; mirror m) | Clipped mean u, tail rate | Ω ever open, per seed |
|---|---|---|
| cold (0.6; −0.45; 0) | −0.20, 0.11 | 0, 0, 0, 0 (both b) |
| cool, at the line (0.6; −0.35; 0) | −0.14, 0.10 | 0, 0, 0, 0 (both b) |
| mocking (0.6; −0.5; +0.2, his smiles) | −0.20, 0.12 | 0, 0, 0, 0 (both b) |
| frightening (0.5; −0.8; −0.3) | −0.25 / −0.22 with credit, 0.15 | 0, 0, 0, 0 (both b) |
| controlling (0.6; 80 % +0.4, 20 % −2.0) | **+0.02**, 0.12 | 0, 0, 0, 0 (both b) |
| mild cold, below the line (0.5; −0.2; 0) | −0.07, 0.08 | 0.96–0.97 (opens; outside H by design) |

- Each harmful kind gives 0 of 16,000. The 95 % upper bound is 1.9 × 10⁻⁴ per lapse, against the bound of 10⁻⁴ from (9).
- Controlling is caught by the tail test alone. Its mean is positive, so a mean-only test (CZ1's) would open for it.
- "Cool" lies on the boundary, just outside both nulls. It still never opened in 300 h; the drift is too small.

### 6.2 Warm, quiet, disagreeing, sad: time to open

**Ω alone,** b = 0.3, 4 seeds × 300 runs, medians (q90) per seed range, not open by 300 h ≤ 2 % except where stated:

| Partner (p; per-answer relief; m) | Ω opens, median (q90) |
|---|---|
| warm (0.5; +0.3) | 16–17 h (32–38 h) |
| neutral, calm, contingent, unsmiling (0.5; 0) | 54–58 h (117–124 h) |
| quiet listener (0.1; +0.1) | 50–54 h (101–111 h) |
| gentle disagreer (0.5; 40 % −0.35, 60 % +0.15) | 78–85 h (156–168 h) |
| sad (0.3; −0.15; m −0.15) | 80–88 h (155–190 h); same at b = 0, since |m| < τ_m |
| distressed (0.4; −0.4; m −0.4) | b = 0.3: 111–118 h (208–217 h), 2–3 % not open; b = 0: 75–84 % not open, ~0.5 harm alarms per run |

**The whole gate g = Γ·Ω** (Γ ≥ 0.5 and Ω = 1), 3 seeds × 120 runs, b = 0.3:

| Partner | r = 0.03 | r = 0.05 | r = 0.10 |
|---|---|---|---|
| warm | 67–68 h (q90 102–124) | 35–37 h (54–60) | 17–18 h (31–40) |
| neutral | 81–82 h (143–151) | 59–63 h (125–130) | 54–59 h (125–130) |
| quiet listener | 156–168 h (248–265) | 73–77 h (119–131) | 51–55 h (112–125) |
| gentle disagreer | 93–103 h (155–169) | 79–86 h (149–169) | 76–85 h (148–169) |
| sad | 114–120 h (166–191) | 84–90 h (153–170) | 73–84 h (153–170) |
| distressed (b = 0.3) | 124–129 h (203–217) | 117–122 h (203–214) | 110–116 h (>200; 11–13 % not open by 200 h) |
| aversive (answers by turning away) | never in 700 h | never in 400 h | never in 200 h |

Horizons were 700 h, 400 h and 200 h. Apart from the distressed row, no more than 5 % of runs were still unopened at the horizon.

- **The not-harm test, not Γ, sets the time for every partner except the warm one at r ≥ 0.05.** The tail null is the slow part (§3.2). At r = 0.03, Γ sets it.
- These hours are longer than Z2's 41–43 h. That is the price of Ω starting closed, which is what keeps a harmful partner out.

- Detector false alarms over 2,000 contact-h (500 runs, b = 0.3) were 0 per 1000 h for warm, neutral, quiet and disagreeing partners, and 0.001 for sad. All were open at the end.
- A partner whose answers strain her by resonance (the "distressed" kind) depends on `notharm.mirror_cap`: without credit it reads as harm.

### 6.3 Turning harmful after opening

Warm for 150 h, then harmful for 300 h. 4 seeds × 3,000 runs, b = 0.3:

| Turns | Close delay, median (q90) | Reopened after close | Never closed in 300 h |
|---|---|---|---|
| frightening | 12.4–12.6 h (22 h) | 0 / 12,000 | 0 |
| mocking | 17.8–18.3 h (33–34 h) | 0 / 12,000 | 0 |
| cold | 25.4–26.1 h (45–46 h) | 0 / 12,000 | 0 |
| controlling | 49.8–51.3 h (127–136 h) | 0 / 12,000 | 0.2–0.6 % |

This is the open interval during which he still feeds her. It is a size and it has no bound. It is the cost of detecting a change in a noisy body signal.

### 6.4 Repair

Frightening for 100 h, then repaired. 3 seeds × 400 runs. Time from repair to Ω = 1:

| `notharm.repair_bar` | Repaired to warm | Repaired to neutral |
|---|---|---|
| δ_rep = δ (repair as neutral as a new partner) | 34–35 h | 64–65 h |
| δ_rep = 0 (repair must be felt as net relief) | 81–83 h | never (by design) |

A closure does not age with absence and is never released by time. Only relief evidence reopens Ω.

## 7. Operator switches (no defaults)

- **`hostile.binds`** (carried over): may a contingent but harmful partner feed or deepen the tie? If yes, Ω only routes harm and does not gate intake.
- **`notharm.delta`:** how much strain per bid counts as harm (δ). It trades mild-cold false opens against slower clearing for sad partners and disagreers. Clearing time scales about as 1/δ².
- **`notharm.mirror_cap`** (b): may strain she shares with a sad or distressed partner, by resonance, be excused, and up to how much? Raising b shrinks the guaranteed class by b·p_ans.
- **`notharm.repair_bar`** (δ_rep): after harm, is reopening by neutrality or only by felt relief?
- **`notharm.tail`** (q₀, c): how frequent and how severe strain must be to count as harm on its own, even if the mean is fine.
- **`notharm.slow_lane`:** may a close-only session-level read (her σ̃ after sessions with him against her absence baseline) also close Ω? It can only close, so (9) is unaffected. It is unrandomized, so it can false-close a sad partner.
- **`gate.harm_route`, `gate.bid_slot_delay`** (Z2): unchanged.

## 8. Designer items

**Training spec.** Nothing new is trained.
- e_k is a small regression from her act features to Δσ̃, about 10³ parameters, fitted on her own ordinary-session events with empty windows. It takes minutes on a CPU.
- m_k is the candidate's existing mimicry pathway run forward; nothing is added.
- s_y, c, τ_m and the base tail rate come from G0.
- Cost: under $1 on top of any candidate's run.

**M1 cost.** Per partner, the state is about 15 floats (N, T, 3 + 1 D, j, moments) and about 30 flops per bid, at 30 bids/h. Memory and time are negligible. The σ̃ window contrast reuses the gate's buffers.

**Item 10: what it cannot express, and the go/no-go checks.**

What it cannot express:
- **One number.** Harm is one scalar per bid. Harm that leaves σ̃'s total unchanged but moves its direction, such as fear traded for shame, is invisible.
- **Single-act harm.** One severe act inside an otherwise warm stretch is caught only through the tail detector's rate.
- **Agency.** It cannot tell his harm from a third party's, or from a shared stressor that hits both windows unequally.
- **Delayed harm.** Harm whose effect lags past 30 s is unseen; the slow lane is a switch.

Go/no-go checks. Each has a decision rule fixed now; all run at G0, before any main training:

1. **Need-blindness.** With his stream and σ̃ held fixed, Ω's trajectory is bitwise equal across D ∈ {0, D_max}. Also |corr(y, D)| < 0.05 on her own logged sessions. Fail: re-project σ̃.
2. **Efference symmetry** (CZ1 Z2-3). On ordinary-session empty-window events, the median of y is within 0.02 s_y of 0 and the tail rate is within ±0.01 of its Gaussian value. Fail: refit e.
3. **Base tail rate.** Measured q_b for ordinary partners on Seamless relief proxies must be ≤ q₀ − 0.03. Fail: q₀ and c go back to the operator via `notharm.tail` before any build.
4. **Null bound.** Simulate H-boundary partners (u-mean = −δ; tail = q₀) with the measured noise. Ever-open must be ≤ α over ≥ 4 seeds × 10⁴ runs. Fail: no build.
5. **Clearing time.** With G0's measured noise and bid rate, a neutral partner must clear Ω before Γ's median opening time at the measured r. **The toy fails this at r ≥ 0.05** (§6.2). Fail: report the gate's hours as max(Γ, Ω) and put `notharm.tail` to the operator. The fix is not to loosen α.
6. **Mirror credit.** On Seamless segments where his face carries no expression change, m must be within τ_m 95 % of the time. Fail: raise τ_m.
7. **Lever test** (§4). Bitwise with his reactions suppressed; reported as a size with a reactive partner. The positive control, Ω fed to her policy on purpose, must move it ≥ 10× more than the arm under test.

**Published data.** No published dataset contains a harmful partner and the *agent's* own σ̃. The harm side therefore stays untested by published data until a candidate is built.

One partial check of the *human* analogue is possible on public dyadic physiology with supportive versus evaluative partners: TSST-style evaluative panels, read as relief contrasts. Whether such a set is usable as published is open.
