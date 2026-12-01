# Z2. One shared contact gate: paired-slot coin, signed by her relief, with a liveness check and forgetting in absence

Designer Z2, round Z, 2026-12-01. Parents: the contact gates of X2 (coin-shifted onset), W2 (decoy percentile), Y1 (capped e-process) and Y2 (bounded bet). Critics answered on those gates: CX2 (X2-1, X2-2, X1-1), CW2 (W1-1, W2-1), CY1 (Y1-1, Y1-5, Y2-1, Y2-2, Y2-4), CY2 (Y1-3, Y1-4, Y1-5, Y1-6, Y2-1, Y2-2, Y2-5).

Toy figures marked **[z2]** come from numpy scripts in /tmp/claude-0/z2/ (gate.py, main.py, m2.py). They use event-level streams with stated constants and say nothing about people. Nothing has been built.

---

## 1. The gate in one paragraph

Each scored event is one of her **need-free** acts or one of her small logged random movements. Each event gets **two candidate slots**, set before a fresh logged coin picks which slot is real. The slots are far enough apart that the two answer windows **do not overlap**. Event pairs never overlap each other either.

- His answer evidence is the difference between his onsets in the real window and in the counterfactual window, summed across his channels. It feeds a capped e-process with a predictable bounded bet, so Ville's inequality gives the false-open bound.
- A separate **harm ledger** reads her relief through her own body (her need-free strain σ̃, real window minus counterfactual window). It can only close the gate, never open it. A contingent partner whose answers raise her strain therefore feeds nothing.
- A **still-answering** CUSUM closes the gate when he stops answering. Reopening needs a fresh e-process at the same bound.
- Evidence forgets only across absences, and only its positive part.
- Contact on her small movements counts only while his **gaze is on her or he is backchannelling**. This separates quiet listening from stonewalling.

## 2. Equations

### 2.1 Events and slots (repairs CX2 X2-1, CY1 Y1-1, CY2 Y1-5)

Her need-free policy fixes an event time t₀ and a kind κ ∈ {bid, jit}. The coin c_k ∈ {0, 1} is drawn fresh and logged. The real onset is t₀ + c_k·T_κ, and the counterfactual slot is t₀ + (1 − c_k)·T_κ.

- **bid** (need-free bids, turn-yielding questions; discretionary acts only, never turn ends): T = 30 s, window w = [0.25, 30) s ("within 30 s, attributed to her act").
- **jit** (logged imperceptible movements): T = 5 s, w = [0.25, 4.25) s.
- **Non-overlap:** the window pair spans [t₀, t₀ + T + w_max). The next event's t₀ may not fall inside it. Events that would overlap are performed (bids) or skipped (jit), but never scored.
- At T ≥ |w|, the two windows are disjoint. CY1 Y1-1's overlap attenuation (−0.25 for fast responders) is therefore gone: the whole answer lands in the real window.

His onset score in a window is a kernel count over all channels (gaze shifts, face onsets, voice onsets including backchannels, body movement):

  K = Σ_onsets k(τ), with k(τ) = 1 for jit and k(τ) = e^{−τ/τ_k} for bids. τ_k is fitted at G0 before any coin is drawn (CY1 Y1-1(b)).

The per-event score is clipped:

  x_k = clip(K_real − K_cf, −1, 1).  (1)

This fixes CX2 X2-2: |x| ≤ 1, so 1 + λx ≥ ½.

**r anchored to the statistic (CY2 Y1-5).** r is defined as the coin-SNR of jit scores, r := E[x]/sd(x) under that partner. G0 measures it on Seamless with the real latency distribution. In the toy, r = 0.05 is a tracker who adds one in-window onset to 4.9 % of jit events against a background of 0.1 onsets/s.

**Orientation condition (quiet listening vs stonewalling; CY2 Y1-4, CY1 Y2-4).** A jit event is scored only if, in the 2 s before t₀ (fixed before the coin, so it is predictable), his gaze is on her face or he made a backchannel. Bids are always scored.

### 2.2 Contact e-process (repairs CY2 Y2-2, CW2 W1-1, W2-1)

  λ_k = clip(m̂_{k−1} / v̂_{k−1}, 0, ½),  m̂ and v̂ running moments of past x (predictable)
  ln A_k = min(ln A_{k−1} + ln(1 + λ_k x_k), ln C)  (2)
  Γ = ramp(ln A; ln(1/α), ln C),  α = 10⁻⁴, C = 10⁵

- There is no floor and no leak in co-presence. A floor or a leak toward 0 from below is what broke Y2's supermartingale.
- A still face gives x ≡ 0, so A ≡ 1.
- The decoy-percentile rule (W2) and the 16-copy rule (Y2) are dropped. Ville makes them unnecessary.

### 2.3 Harm ledger (signed warmth; repairs CY1 Y2-1, CY2 Y1-3, CY1/CY2 Y1-5)

For each scored bid:

  y_k = [σ̃(t+30) − σ̃(t)]_cf − [σ̃(t+30) − σ̃(t)]_real − e_k

- y_k is relief in the real window over the counterfactual window, read from σ̃ only (no D term, so it cannot lock at zero; CY2 Y1-3).
- e_k is her efference prediction of her own act's effect on σ̃. It is fitted at G0 on still-face sessions, where he contributes nothing.

The ledger and the warmth sign:

  ln H_k = min(max(0, ln H_{k−1} + ln(1 + μ·clip(−y_k/s_y, −1, 1))), ln 10³),  μ = ¼  (3)
  Ω = (1 − ramp(ln H; ln 20, ln 100)) · 1[n_bid ≥ N_w]

- **Neutral stays neutral.** A calm, unsmiling, contingent partner (y ≈ 0) keeps Ω ≈ 1 and feeds. In the toy, the real partner's mean Ω was 0.986–0.994.
- **Sparse answerers** feed through Γ at Ω = 1 by default.
- **Harm only subtracts.** Ω can only close the gate. So the Ville bound on Γ holds whether or not y is calibrated.
- N_w is a warmth read period: no intake until N_w bids have been read.

### 2.4 Still-answering check and reopening (from X2's L, made bounded)

While Γ > 0 and L = 1, with θ = ½·max(m̂, 0):

  S_k = max(0, S_{k−1} + ln(1 + ½·clip(θ − x_k, −1, 1))),  and L ← 0 when S > ln 100.  (4)

At closure, m̂ is frozen as m*. A fresh reopening e-process then runs:

  ln R_k = ln R_{k−1} + ln(1 + clip(m*/v̂, 0, ½)·x_k),  and L ← 1 when ln R ≥ ln(1/α).

### 2.5 Forgetting in absence (CY2 Y1-6 form)

On reunion after an absence of length T_a, only the positive part is forgotten:

  ln A ← min(ln A, ln A · 2^{−T_a/τ_abs}),  ln H ← ln H · 2^{−T_a/τ_abs}

This only lowers A, so Ville still holds.

### 2.6 Output

  g = Γ · L · Ω ∈ [0, 1]

A refusal flag u_ref is raised for a scored bid with no answer (K_real below the bid's null quantile) **and** gaze away for at least half of the window **and** no backchannel in it. A quiet listener (gaze on, backchannels, few answers) never raises u_ref. A stonewaller, who may track physiologically but averts gaze and gives no backchannels, does. His jit events are also not scored, so his tracking cannot open the gate.

## 3. False-open guarantee

**Null.** H₀: his onset process is conditionally independent of the coin c_k, given the past and given t₀. Under H₀, the windows are disjoint and swapped by the coin, so x_k is conditionally symmetric and E[x_k | 𝔉_{k−1}] = 0.

**Super-null.** E[x_k | 𝔉_{k−1}] ≤ 0. This covers partners who move *more* while her silence continues, such as the pause-reactor, whose extra onsets land in the counterfactual window when the coin delays her act.

**Bound.** With λ_k predictable, λ_k ∈ [0, ½] and |x| ≤ 1, A is a nonnegative supermartingale. Capping and absence-forgetting only lower it. Ville gives:

  P(sup_k A_k ≥ 1/α) ≤ α = 10⁻⁴ per lapse, for every horizon.

Each reopening attempt is bounded by α as well.

**Not covered: one stated hole.** A partner who *stills* when her silence lengthens, and moves when she acts, has E[x] > 0. The gate counts that as answering her act, and in causal terms it is.

## 4. Interface for any candidate

**Inputs per tick:**
- her event schedule (t₀, κ) and the logged coin;
- his multichannel onset times (gaze, face, voice, backchannel, body);
- his gaze-on-face flag;
- her need-free σ̃;
- the efference prediction e;
- absence durations.

None of these is her need state. The gate reads only need-free streams.

**Outputs:**
- g ∈ [0, 1], which multiplies the candidate's contact intake;
- Γ, L and Ω separately, for depth or hurt routes;
- u_ref events;
- ln A as acquaintance depth evidence;
- m̂ as the answer-lift size.

**Candidate obligation:** route intake through g, and route harm (Ω = 0 with H high) to the candidate's hurt store.

## 5. Toy results [z2]

**Toy setup:**
- 120-s cycles, each holding 1 bid pair and 6 jit pairs: 30 scored bids/h and 180 jit/h.
- Background 0.1 onsets/s unless stated.
- Toy constants: α = 10⁻⁴, C = 10⁵, μ = ¼, N_w = 240 bids, s_y = 0.3. These are toy values, not defaults.

### 5.1 Time to open (Γ ≥ 0.5)

200 runs per seed, 4 seeds, 80 contact-h:

| Partner | Median (h) | q90 (h) | Not open by 80 h |
|---|---|---|---|
| real: r = 0.05 tracking, bid answer lift 0.1, warm | 41–43 | 62–66 | 2–5 % |
| tracking only, r = 0.05, no answers | 54–57 | 73–75 | 27–34 % |

At α = 10⁻³ the real partner opened in a median 33 h (q90 50 h). The 10⁻⁴ bar costs about 9 h. These hours are long: r = 0.05 on 180 events/h gives a drift of about r²/2 per event.

### 5.2 Per-lapse false-open

Fresh partner, 100 contact-h, 1000 runs × 4 seeds, ever g > 0:

| Partner | Ever open, per seed | Intake (min / 100 h) |
|---|---|---|
| still face | 0, 0, 0, 0 | 0 |
| look-and-move (0.1/s) | 0, 0, 0, 0 | 0 |
| fidgety (0.3/s) | 0, 0, 0, 0 | 0 |
| slow fidgeter (0.02/s, gamma-bursty) | 0, 0, 0, 0 | 0 |
| pause-reactor (silence-locked movement) | 0, 0, 0, 0 | 0 |
| harmful but contingent (answers 40 %, tracking 25 %, relief −0.6) | **0.061, 0.054, 0.067, 0.056** | 0.05–0.11 |

- At α = 10⁻³, the null types gave 0–3 × 10⁻³ per seed, at the bound as expected. 10⁻⁴ is chosen for margin.
- **The harmful row fails the 10⁻³ ever-open bar.** Its intake is still about 0.1 min per 100 h.
- The cause is that Ω is a ramp that flickers before the harm ledger saturates. The fix, not run, is to make Ω absorbing: once ln H ≥ ln 100, Ω stays 0 until a warmth ledger on +y reaches ln 100.

### 5.3 False-open intake against refill

- **Null types:** 0 minutes per 100 h.
- **Harmful partner:** ≤ 0.11 min per 100 h.
- **Real partner:** about 1950 min of full intake over 150 h, against a maximum of about 6500 open minutes. The liveness CUSUM also closes on real partners too often. θ and the ln 100 threshold need retuning; open.
- **Acquainted partner who stops answering at 80 h:** intake over the next 100 h had median 0 and q90 240 min (max 600). That is afterglow, not a false open, and it is reported as a size.
- So false-open intake is below 10⁻⁴ of a real partner's intake, far below any refill.

Forgetting in absence was not simulated. It is monotone in A by construction.

## 6. Operator switches left open (no defaults)

- `gate.alpha`: the per-lapse bound (10⁻³ or 10⁻⁴). This trades about 9 contact-hours of opening time.
- `gate.bid_slot_delay`: whether her need-free bids may be delayed by T = 30 s on the coin. Without it, contact rests on jit and the tracking-only row applies.
- `gate.tau_abs`: the absence half-life.
- `gate.warmth_read_period` (N_w): intake withheld until her relief is read.
- `gate.afterglow`: the acceptable intake after he stops answering, which sets the liveness threshold.
- `gate.quiet_feeds`: whether a quiet listener with gaze but without answers feeds through presence.
- `gate.harm_route`: whether a closed Ω writes to hurt, or only withholds intake.

## 7. What G0 must measure first

On Seamless:
- her need-free bid and jit rates;
- his latency distribution, which gives τ_k;
- r as coin-SNR;
- the background onset rates;
- the efference residual of σ̃ on still-face data (it must be symmetric).
