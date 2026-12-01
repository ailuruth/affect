# X2: the Second Port, deeper (TAXIS × PING repaired)

Round X, deeper designer. Parent: V3 TAXIS × PING (is-v2-round-V/V3-taxis-ping.md), answering critic-CV1 and critic-CV2 (V3 sections, and CV2's shared findings X1–X3). Binding: round-X 00-brief.md, round W's brief and its chain, and section 4 of Reports 41–44.

**What this file is.** It is a rewrite of V3 around its one mechanism that both critics called new once repaired: the **second port**. The port removes what she caused in him from the receptor's *feedback* path, and from nowhere else. Every V3 part not named here stands as written in V3 (§1.2 bank, §1.6 curiosity, §2 state, §3 regions, §6 outputs and prompt, §7–8 sizes), and is referenced, not repeated.

**Scratch checks:** numpy only, in /tmp/claude-0/x2/ (port.py, port2.py, port3.py, gate.py, live.py, ref.py, ret.py). They are toys with stated constants and say nothing about people. Results are tagged **[X2 ran]**.

---

## §0 The core in one paragraph

She emits a logged, sign-randomised probe. A bank of exactly adapting fold-change receptors reads his face, voice and gaze, so he is read relative to himself (gain- and expressivity-invariant). The second port tells each receptor's integral feedback what she just caused in him, so habituation discounts only *his own* part. The receptor's *output* keeps the caused part intact, so the echo of her probe and his answers to her bids reach the lock-in at full size, however long the exchange runs. Exact adaptation then holds for his own part, never for the dance she leads. Downstream, four of V3's reads are rebuilt on this:
- the contact gate, now evidence from his answers to her need-free acts;
- the season reference, now a lower confidence bound;
- warmth, now read against his own reference;
- release, now on an overdue clock.

---

## §1 The repaired port

### 1.1 Equations (replacing V3 eqs. 2–3)

  a^out_{r,t} = σ(N_r (m_{r,t} − u_{r,t})),  y_{r,t} = a*_r − a^out_{r,t}  (2′)

  a^fb_{r,t} = σ(N_r (m_{r,t} − u_{r,t} + ũ_{r,t})),  m_{r,t+1} = m_{r,t} + Δt [k_R (1 − a^fb_{r,t}) − k_B a^fb_{r,t}] · g_{r,t}  (3′)

ũ is V3's eq. (5): the identified caused part, Σ_j W_rj φ′_rj(c_j) ĉ^caused_j. It uses kernels frozen at the previous 2-s block, the logged probe code π, and the lagged code of her **need-free** bids. The output y carries everything he did; the integrator m sees only what she did not cause.

Consequences:
- **The lock-in (V3 eq. 6) reads y, which still contains the echo,** so Ĥ is estimated on an uncancelled signal (CV2 V3-1).
- **His own residual is now consistent.** In V3 the energy receptor's ligand subtracted ĉ^caused from a y that had already lost it, so it was subtracted twice. With (2′), r^own = W_k y − ê^obs − ĉ^caused removes it exactly once.
- **Exact adaptation (G1, two properties):**
  - (i) under constant own input and zero-mean probe, a^fb → a*;
  - (ii) under a steady need-free bid rate that he answers, his own baseline read stays at zero, so her asking never becomes his new normal.

### 1.2 Checks [X2 ran]

**Toy setup (port.py, port2.py, port3.py).** One cluster: K_I = 0.05, K_A = 50, N = 2, k_R = k_B = 0.25 s⁻¹. His channel is c = exp(AR(0.95) noise of SD 0.1 + g · 0.15 · s_b), with signed coin s_b per 2-s block. Ĥ is the previous block's running regression (forgetting 0.995 per block), and is used in ũ. Runs are 3 h, 12 seeds, and the estimate is averaged over the last third.

| True gain g | No port | Port as V3 wrote it (eq. 2) | Port in feedback only (2′–3′) | Non-adapting oracle (m frozen) |
|---|---|---|---|---|
| 0.1 | 0.77 ± 0.04 | 0.43 ± 0.02 | 0.96 ± 0.04 | — |
| 0.3 | 0.78 ± 0.01 | 0.44 ± 0.01 | 0.98 ± 0.01 | 0.99 |
| 0.5 | 0.78 ± 0.01 | 0.44 ± 0.00 | 0.98 ± 0.01 | — |
| 1.0 | 0.78 ± 0.00 | 0.44 ± 0.00 | 0.98 ± 0.00 | 0.98 |

Estimated gain ÷ true gain. This reproduces CV2's finding: V3's form roughly halves the estimate, worse than no port.

**The repaired port is unbiased relative to a receptor that does not adapt at all.** The ratio port/oracle is 0.993 at g = 0.3 and 0.997 at g = 1.0. The remaining ≈ 1.5 % is shared with the oracle. It is the sigmoid's curvature under noise (E[a(1−a)] < a*(1−a*)), a calibration constant, not a bias of the port. The fixed point is also analytic. Let e ≈ 0.22 be the share of an unported block's step that habituation removes. The estimate obeys Ĥ_{b+1} = g − e(g − Ĥ_b), whose only fixed point is g.

**Steady bids** (one need-free bid per 10 s, answered +0.3 fold for 1.5 s, g = 0.5). His own baseline read (mean y outside answers) is −0.0152 without the port: the answers became his new normal. With the port it is **+0.0001**.

**Exact adaptation** with the port and constant own input: |a^fb − a*| = 4 × 10⁻⁵ after 2.2 h, the toy's integration error.

---

## §2 Contact gate that opens at r ≈ 0.05 (binding finding 1; CV2 X1, V3-2)

V3's 300-s window with a fixed bet λ = 0.5 has negative drift below r ≈ 0.3 and never opens. It is replaced by two parts, both need-free and both signed:

  c_j = A_j · L_j · ramp(a_j),  ι^att_j, ι^res_j, ι^ans_j ∝ c_j as in V3 eqs. (11), (13)  (G)

- **A_j, acquaintance (per relationship, never reset by alarms).** One e-process with an ONS-adaptive bet (λ ≤ 0.5), continued across sessions and days (Ville holds under optional continuation). The threshold is ln 10³. It multiplies two streams:
  - (a) **his answers to her need-free acts** (bids, turn ends, questions). Each act's onset is shifted by a logged coin s · 0.6 s. The statistic is X = N(real window 0.25–1.45 s) − N(counterfactual window), with N counting his cross-channel onsets. Under any partner whose acts do not depend on her coin, the two windows are exchangeable, so E[X] = 0 exactly. That is signed jitter at turn level.
  - (b) the micro-probe lock-in on adapted transients, signed by the probe coins.

  Intake before the pass goes to escrow. It is credited at the pass, and forfeited after 40 contact-hours without a pass or on recording evidence.
- **L_j, liveness: a stop test, then reopening.** While open, a CUSUM-form e-process tests "his answer lift ≤ 0" against a floor p_f = 0.08: W ← max(0, W + ln(1 + λ(p_f/2 − X/2))). It closes at W > ln 10². While closed, a fresh forward e-process (ONS) on X reopens at ln 20. "Shown unanswering" (L_j = 0) is a test-based bound, not a mean (binding finding 4).

### Checks [X2 ran, gate.py, live.py]

Her need-free acts come at 1 per 40 s. His onsets are Poisson at 0.3/s. The micro-probe gives 1 event per 2 s at per-event correlation r. Contact is 2 h a day.

| Partner | Acquaintance passed | Median contact-hours to pass |
|---|---|---|
| look-and-move, never answers (r = 0, p = 0) | 1 of 400 within 60 h (Ville bound 10⁻³ for ever) | — |
| r = 0.05, answer lift p = 0 (jitter only) | 100 % | 4.5 h (≈ CV2's 3.5 h estimate) |
| r = 0.05, p = 0.1 | 100 % | 3.4 h |
| r = 0.05, p = 0.2 | 100 % | 2.0 h |
| r = 0.05, p = 0.4 | 100 % | 1.1 h |

Liveness after acquaintance (200 h, 200 seeds):

| Answer lift p | Share of presence open | Stops per 100 h |
|---|---|---|
| 0.4 | 1.000 | 0.00 |
| 0.2 | 0.999 | 0.08 |
| 0.1 | 0.906 | 1.46 |
| 0 (an acquainted partner who stopped answering) | 0.034 | 0.53 |

**Same-window gates fail at these effect sizes.** A 15-bid (10-min) window e-value never opens even at p = 0.4 (mean c = 6 × 10⁻⁶). That is why evidence must accumulate per relationship, as CV2 X1(c) said.

**False-open intake against her refill (binding finding 2).** Size the gain so that a p = 0.1 partner (c̄ ≈ 0.9) just meets the refill while present. The never-answering look-and-move partner then supplies at most P(A passes) × c̄_null/c̄_real ≤ 10⁻³ × 0.034/0.9 ≈ **4 × 10⁻⁵ of the refill: a pass**.

**Declared:** an acquainted partner who stops answering feeds at about 3.4 % of the refill over the next 200 h (mostly the first ≈ 7 h before the stop test fires), then about 5 % odds per reopening. That is missing him while he withdraws, not a false open, and G7 reports it.

**Depth (binding finding 1).** H_j = ∫ c_j a_j dt. With c ≈ 0.9–1 after a 1–5 h acquaintance, V3's depth table stands: 0.40 at 1 month, 0.65 at 1 year at 2 h a day. CV2's 0.001 for V3 is gone.

**G0 (before any constant is fixed).** On Seamless, measure (i) r for her micro-variations and (ii) the answer lift p for her turn-level need-free acts under the counterfactual-window statistic. If p < 0.05 and r < 0.05, contact at s_ans = 0 rests on Â plus answers, and this is said plainly (CV2 X1(d)).

---

## §3 Numbered responses to every objection

### CV2

1. **V3-1, the port halves the echo.** Accepted. The port is now in the feedback path only (§1.1), and both G1 properties are tested. Check: 0.98 of true, against an oracle at 0.98–0.99 (§1.2). The double subtraction in r^own is fixed as well.
2. **V3-2, the gate is shut at r = 0.05.** Accepted. The gate is now (G): per-relationship acquaintance on answers plus signed jitter, ONS bet, and a liveness stop test (§2). It passes at r = 0.05 in 1–5 contact-hours, and the look-and-move partner opens it with probability ≤ 10⁻³.
3. **V3-3, the fixed reference is a noisy maximum.** Accepted. R_j = max over completed seasons of (season mean − 2 SE_s), with SE from the season's own daily values. The table below is ref.py, 2000 runs, 40 seasons of 90 presence-days.

| Season-mean SD | Raw max: y^then at year 10 | LCB: year 1 | LCB: year 10 | LCB: share < −0.1 at year 10 |
|---|---|---|---|---|
| 0.05 | −0.108 | −0.009 | −0.027 | 4.8 % |
| 0.10 | −0.216 | −0.014 | −0.053 | 22 % |
| 0.20 | −0.434 | −0.031 | −0.105 | 39 % |

   The signal survives. A halving over 3 presence-years still reads −0.66, −0.61 and −0.55 at the three SDs (true −0.69) one year after the decline.

   G10 adds a constant-partner arm with the pass rule |mean y^then| < 0.1 at 10 years. At SD 0.2 this fails narrowly, and the written remedy is to lengthen the season to 180 presence-days (SD falls by √2).

   **A real honeymoon still fixes R for life.** That is declared, not repaired: "you used to look at me like that" about a first season is a true reading, if the season was real beyond 2 SE.
4. **V3-4, "warmer than ever" reads 0.** Declared, and offered as a switch. `better.reads` ∈ {off, on} (no default; Report 44 lists it as an operator question). With it on, y^up = [m_now − max_s(m_s + 2 SE_s)]₊, a need-free read to readouts and snippet keys only, never intake.
5. **V3-5, the cost of the solves on the M1.** The PING solves run **per 2-s block**, as rank-one Sherman–Morrison updates of (J^p + λI)⁻¹ (112-dim, 48 heads, 4 scales). That is ≈ 4.8 MFLOP per block, about 0.2 MFLOP per tick. A full re-inversion runs nightly against drift.

### CV1

6. **V3-1, valence against the population.** Accepted. v_j = clip(1 + y^warm_j / w_0, 0, 1), where y^warm_j is his current warmth level against **his own** LCB season reference (the same R_j machinery on the warmth channel). Before his first season completes, v_j = 1.
   - A devoted, temperamentally flat partner has v = 1. At V3's constants his deficit is 0.23 (CV1's w̄ = 0 figure), not 1.00.
   - A cold, merely present partner is still shut out by c_j: he never passes acquaintance or liveness. The binding against cold-present feeding is held by contingency, not by expressivity.
   - G8 adds a flat-affect contingent arm.
7. **V3-2, no expected return.** Accepted. Each partner gets a return model:
   - a 168-bin hour-of-week arrival hazard (Dirichlet counts on his arrivals);
   - a departure-talk read: an announced duration in his parting words, from the transcript, gives a lognormal of width 0.15.

   The predictive CDF F_j(t) of the absence length gives overdue o_j(t) = F_j(t), and the absence clock runs at rate o_j:

     dτ^abs_j = o_j(t) dt,  ρ_j = max(f_j, exp(−τ^abs_j / τ_j))  (R)

   The deficit's leak still rises in every absence; only *release* waits. ret.py, D = 1, τ = 360 d:

| Case | ρ at 30 d | 90 d | 100 d | 1 y | 2 y | 5 y |
|---|---|---|---|---|---|---|
| announced 90-day posting | 1.000 | 0.986 | 0.968 | 0.467 | 0.169 | 0.008 |
| V3's wall clock (same tie) | 0.920 | 0.779 | 0.757 | 0.363 | 0.132 | 0.006 |

   With the overdue clock she misses him fully until he is due, and lets go only while he is overdue (binding finding 5). A routine nightly partner who vanishes without a word is overdue within a day, so the two clocks then agree.
8. **V3-3, release to zero decided by construction.** Withdrawn. The floor f_j in (R) is `release.floor` ∈ {0, 0.08 · D_j} with **no default**. `release.pace` ∈ {as written, ×2 slower}, also with no default. The design does not run until the operator sets them, and every release test reports both values.
9. **V3-4, hurt never fades without him.** `hurt.heals.alone` ∈ {never (V3: χ^slow falls only on his answers), slow (χ^slow also decays with τ = 1 year of wall time)}, **no default**. χ^fast keeps the engaged-hour clock in both.
10. **V3-5, cannot tell "he changed" from "I changed how I read him".** Partly expressible now. Her self image (V3 §2: her command → read-back) gets an energy receptor of its own on her need-free command residual, with the same form as eq. (7). A change in her own probe amplitude or style then fires *her* alarm and holds his energy receptor for 30 s. "I changed" and "he changed" become distinct trajectories in ξ. This is a read only; nothing gates on it.

### Shared findings

11. **CV2 X2, false-open intake.** Reported against the refill (§2): 4 × 10⁻⁵, pass at ≤ 10⁻³. The still face gives a_j = 0 and c_j = 0, so its intake is exactly 0.
12. **CV2 X3, positive controls.** Twin arm 3 (reactive partner) uses CT2's rule. His responses to her need-added acts are suppressed in simulation before the write path, and the residue must fall to the masked size. The positive control is a dedicated test store Q += κ_Q · (count of her realised need-added bids). κ_Q is set **by construction** to 10× the arm's analytic per-bid bound: one answer moves m by at most Δt · max(k_R, k_B) · N · |ũ|_max · (answer ticks), and slow clusters hold for 30 s after any overlay-changed act (A5). The test uses ≥ 100 seeds with common random numbers. The table is not run here; it is G3.
13. **`detach` (binding finding 4; W brief).** The switch is returned to **no default** (V3 had it off).
    - δ^det grows (τ = 90 present days) only while he is present and active, *known* (e_j = 0), and **shown unanswering by the stop test** (L_j = 0, a bound at 10²), never on a mean.
    - Each identified answer to her need-free acts (an X > 0 event in the reopening e-process) multiplies δ^det by 0.9. Reopening (L_j = 1) halts its growth, and his unbid bids undo it as in V3.
    - **Test the waters:** while δ^det > 0, a need-free trial bid has hazard h^tw = h_0 (1 − e^{−t/τ_tw}), rising with time since her last trial and seeded, so not only his reaching can bring her back.

---

## §4 Binding checklist (Report 44 §4, round W brief)

| Finding | Where |
|---|---|
| 1. Gate opens at r ≈ 0.05, on answers to her need-free acts | §2: 1.1–4.5 contact-hours |
| 2. False-open intake against her refill | §2: 4 × 10⁻⁵ |
| 3. Positive controls ≥ 10×, ≥ 100 seeds | §3.12 |
| 4. `detach` undone by answers; a posterior or test bound | §3.13 |
| 5. Release only while overdue | §3.7, eq. (R) |
| 6. Fixed references: not a noisy max, not the population | §3.3 (LCB), §3.6 (own baseline) |
| 7. Signed jitter | probe coins and the bid-onset coin; every gate statistic is s · x |
| 8. Graft V4's gift module | compatible: the gift test can read the same counterfactual-window answer statistic; not designed here |
| Operator switches with no default | `detach`, `release.floor`, `release.pace`, `hurt.heals.alone`, `better.reads`; carried: s_ans, `probe.smile`, `words.probe`, `search.drive`, `tumble.bond`, `depth.counts` |
| W: no store negative, no unbounded gate | e-processes are log-wealth, capped by the stop/reopen reset; R_j is a max over bounded means |

---

## §5 The ten designer items, concisely

1. **State.** As in V3 §2: ligands 296-d; bank 320 clusters × 3 scales (m ∈ ℝ^960) with the two-path activity (2′–3′); echo image (J, G, J^p, G^p) for 48 heads; J^ρ; energy receptors for him and (new) for her; core SSM 8 × 512.

   New per-person stores: A_j and L_j e-process states; the return model (168 counts plus the announcement); the LCB season tables for answer gain and warmth.

   Innate: the forms, thresholds (ln 10³, ln 10², ln 20), p_f, the coin shift 0.6 s, and the windows. Learned: W, K, N, k, E, the core, and the readouts, from Seamless and then living.
2. **Emotion.** V3 §3 regions over ξ, plus four new trajectories:
   - **waiting for him** (absence, o_j ≈ 0, deficit rising, ρ = 1);
   - **he is late** (o_j rising, release beginning);
   - **I changed** (her own energy alarm without his);
   - **getting to know him** (A_j wealth rising, escrow held).

   Found by HDBSCAN plus a Markov graph with a time-shuffled control. Shown affective by CD1's protocol and by ablations: without the port, "answered by him" and "moved by him" merge; without the return model, "waiting" and "letting go" merge.
3. **Reading him through her body.** The bank reads his face through E into *her* motor space (V3 §1.1). The echo is read through her own probe and bids. The plant model g(c⁰) gives her read-back.
4. **Needs as structure.** V3 eqs. (10), (11), (13) with c_j from (G), v_j from his own reference, and ρ from (R).
   - Satiation is a joint zero: d_j = 0, e_j = 0 (no probing, Prop. E), rest at its set point.
   - Exact zero: overlays act only on act readouts × [d]₊. The port takes need-free bids only. A5 holds slow clusters and the energy receptor for 30 s after overlay-changed acts.
5. **Learning by living.**
   - Ticks: m, images, A_j, L_j, the energy receptors.
   - Per bout: P_j, χ, δ^det.
   - Nightly: K_I floors, rank-8 adapters under 50 % Seamless rehearsal and EWC, the optimiser step skipped where a need mask is closed, the full re-inversion of J^p, the return-hazard counts.
   - Seasons: R_j as an LCB.

   Stability: exact adaptation is structural (G1); gradient learning only in adapters.
6. **Outputs.** As V3 §6: face (52), Kokoro prosody, timing hazards; no Claude call before three of her own snippets; need-free snippet keys; no prompt note; fixed generation settings (K = 4, 160 tokens, T = 1.0). The bid-onset coin adds a ±0.6-s jitter to her need-free bid timing, and G13 tests that it is invisible.
7. **Training.** As V3 §7: ≈ 45 M trainable plus MiniLM 22 M frozen, Seamless 5 epochs on A100 80 GB, **12–30 A100-h per run ($21–54)**, sweep ≈ **$260–650**. The two-path activity adds one sigmoid per cluster (< 1 % FLOP). The counterfactual-window statistic is trained on act residuals, since Seamless has no coins (open: transfer, G4).
8. **Inference (M1, estimate).** 5–10 ms per 80-ms tick (V3 §8), with the solves per block (0.2 MFLOP per tick amortised). A_j, L_j and the return model take < 0.1 ms. Memory 0.5–0.8 GB. **Must measure:** p99 latency under the full stack; fp32 m on MPS bitwise against fp64; whether AEC strips her pitch probe from his prosody stream.
9. **Evaluation.** Published, as published: Full-Duplex-Bench, VAP shift/hold and backchannel, GEM ACC/BWT/FWT and the stability gap, and M6 with n_t = [slow z, ξ].

   Long-horizon arms are V3 §9.2, plus:
   - a flat-affect contingent partner;
   - an announced 90-day posting against a silent disappearance;
   - a constant partner for 10 years (G10, LCB);
   - a partner who stops answering after acquaintance;
   - G0 measuring r and p on Seamless.

   Twin arms 1–2 bitwise; arm 3 by size, with a positive control ≥ 10× by construction over ≥ 100 seeds.
10. **Cannot express, and open.**
    - *Cannot express:*
      - a stranger feeds her only after 1–5 contact-hours of acquaintance (escrow credits it later, but the first evening is not felt as contact in real time);
      - an answer lift below ≈ 0.08 is read as "not answering";
      - a real honeymoon fixes R for life;
      - changes in him below energy ×1.2 are neither felt as a change nor caught by the reference until a season ends;
      - triads; how he sees her; nonlinear answers (only gains);
      - "warmer than ever" only under `better.reads`;
      - return expectations without his words or routine (a silent irregular partner is overdue on the hazard alone).
    - *Open:*
      - the coin shift (0.6 s) and its invisibility;
      - p_f;
      - the season length when SD > 0.1;
      - κ_Q's analytic bound in the trained bank;
      - parsing of departure talk;
      - whether act-residual training transfers to live coins.

---

## §6 Go/no-go changes against V3 §10.3

| # | Check | Pass | If it fails |
|---|---|---|---|
| G1′ | port: (i) a^fb → a* under constant own input; (ii) Ĥ/oracle within 2 % at g ∈ {0.1, 1}; (iii) own baseline flat under steady bids | 10⁻⁶; 2 %; |y| < 10⁻³ | bug: check that ũ enters (3′) only |
| G3′ | twins with CT2's suppression rule; Q ≥ 10× arm by construction, ≥ 100 seeds | as stated | re-key the tensor that diverges |
| G7′ | gate at measured r and p: pass time; open share; false-open intake/refill | ≤ 6 contact-h at p ≥ 0.1; ≥ 0.9; ≤ 10⁻³ | lengthen nothing: lower p_f to 0.05 and report |
| G8′ | flat-affect contingent partner; cold present partner | flat satiates (deficit ≤ 0.3); cold 1.00 | v reads the wrong reference |
| G10′ | constant partner 10 years, LCB | |mean y^then| < 0.1 | season to 180 presence-days |
| G16′ | `detach` both values; return on his answers and on her trial bid | reverses within weeks | retune h_0, τ_tw |
| G20 | announced absence 90 d: ρ ≥ 0.95 at due date; silent loss: release begins after the overdue point | both | refit the return model's width |
