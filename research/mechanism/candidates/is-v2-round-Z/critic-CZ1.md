# Critic CZ1, round Z: Z1 gift-hope and Z2 contact gate

Critic CZ1, 2026-12-01. Lens: affective science and mathematics together. Binding: round-Z 00-brief.md, round Y's brief chain, Report 47 §4, brief.md Principle 6. I did not open critic-CZ2.md.

Figures marked **[cz1]** come from numpy scripts in /tmp/claude-0/cz1/ (z1.py, z1b.py, z2.py, z2b.py), run with 3 seeds each. They are toy event streams built with each designer's stated constants. Where a constant was not stated, I say what I assumed. They say nothing about people.

---

## Z1. Gift and Hope, round Z

### 1. Strongest form

One count table over his care gives two readings. Its mean is how much his care touches her. Its lower quartile is how far she counts on it. Absence renews the first and leaves the second alone.

Round Z makes the gate's evidence honest:
- the jitter windows no longer overlap (two slots 8 s apart);
- bids use a fitted kernel that is frozen before any coin is drawn, so the null stays exact;
- opening time is quoted at r = 0.05 for each lag, and is longer than Y1 claimed.

Other repairs:
- Lever tests are bitwise only on stored state.
- Warmth is read from σ̃ alone, so the circular D path is gone.
- Renewal is relative to each form's own rhythm (ĝ_f). This is a good habituation idea: a weekly ritual dulls in weeks, not days.
- Stonewalling is read by gaze and backchannels, not by tracking. That matches Gottman's description: the stonewaller withdraws listener cues, not physiological coupling.

The 70–120 h opening time is defensible as affective science. Hall (2019, J. Soc. Pers. Relat.) estimates about 50 h together to become a casual friend, 90 h for a friend and 200 h for a close friend. "She counts on him" belongs in that range, not at 40 h.

**Re-run [cz1] z1.py.** I assumed Y1's statistic x = clip((N_real − N_cf)/3, −1, 1), a [0.5, 6) s window, 0.1/s background, 120 events/h, and Y1's ramp Γ = ramp(ln W; ln 10², ln 10³) with cap ln 10⁴.
- Median time to Γ ≥ 0.5 at q = 0.05:
  - lag 2 s: 66–70 h;
  - lag 1 s: 102–104 h.
  - Reproduced.
- Look-but-stopped-tracking (q = 0.1, he stops at 150 h): afterglow median 318–425 min, p95 1041–1444 min. Reproduced (Z1 reports 496 and 1449 min).

### 2. Objections and repairs

**Z1-1. The null false-open rate fails the brief's 10⁻³ bar by about 5×. Serious, repairable.**

Γ > 0 begins at ln W = ln 100, so Ville guarantees only 10⁻² per lapse. Z1 concedes this. Its "0/20 seeds" cannot show anything below 10⁻³; that needs thousands of runs.

[cz1] 2000 null runs × 200 h × 3 seeds:

| Ramp start | P(ever Γ > 0) per lapse | Median open, q = 0.05, lag 2 s |
|---|---|---|
| ln 10² (as written) | 4.5–6.5 × 10⁻³ | 66–70 h |
| ln 10³, cap ln 10⁵ | 0.7–1.0 × 10⁻³ (at the bound, not below it) | 85–94 h |

**Repair:**
- Start the ramp at ln 10⁴, with Γ = ramp(ln W; ln 10⁴, ln 10⁵) and cap ln 10⁵. This is α = 10⁻⁴, as in Z2.
- Re-quote the opening hours. Extrapolating about +20–25 h per decade gives roughly 110–120 h at lag 2 s and roughly 150–170 h at lag 1 s.
- The lag-1 s case would then breach Z1's own 150 h bar. Either let the bid kernel, which carries power for fast responders, count toward that bar, or quote the bar per lag.
- The core is untouched.

**Z1-2. The warmth sign is a monitored t-statistic, so it has no error control. Serious, repairable.**

- Z1's own table shows a neutral partner crossing W_v > 0.5 in 3 of 10 seeds. A t-statistic checked at every answer inflates crossings under optional stopping. By the law of the iterated logarithm, it crosses any fixed level eventually.
- A mildly harmful but contingent partner therefore unlocks with probability far above 10⁻³. "Cold 0/10" cannot show otherwise.

**Repair:** use the same "not-harm" e-process given for Z2-2 below. It is Ville-bounded, and it clears a neutral partner in about 22 h, which is under the gate's opening time.

**Z1-3. Look-but-stopped-tracking: afterglow, not a false meal. Answer to Z1's operator question; repair to the routing.**

- Answering imperceptible jitter is non-conscious coupling (movement synchrony; Ramseyer and Tschacher). A partner who stops it while still looking and answering bids has not withdrawn in any sense a person would feel.
- Hours of afterglow therefore match how trust behaves: it is slow to fall (Murray and Holmes, dependence regulation).
- The information limit is real. A properly sized CUSUM cannot detect that tracking stopped faster than about ln(ARL)/KL events (Lorden). [cz1] At r = 0.05 a Kelly-sized CUSUM needs a median of 85 h (see Z2-1).

**Repair:** run the liveness check on **bid** answers, which are perceptible and have a much higher SNR. Let jitter feed only acquaintance depth (ln W), not presence intake. A real lapse, where bids go unanswered, then closes in minutes to an hour. A jitter-only lapse stays as afterglow by design.

**Z1-4. Principle 6: satiation by her own giving. Operator question, not fatal.**

- Principle 6 names the satisfiers: *the partner's* affiliative signals.
- Discharge by her own act, unsigned by how it lands, is a satisfier the Principle does not list.
- **Repair if the operator rejects it:** make discharge equal her learned *prediction* of his response to that gift form (anticipatory satiation). That stays within "learned by living", and it is unsigned only at the moment of the act.

**Z1-5. The 8 s jitter slot. Minor.**

It halves the usable jitter rate (one event per ≥ 20 s). G0 should confirm that a jitter shifted by 8 s stays imperceptible across a whole turn.

### 3. Novelty

High:
- one table with two readings (touch vs reliance);
- renewal relative to each form's own rhythm;
- gaze-read stonewalling.

The gate repairs are standard but correct (randomized causal contrast, e-process).

### 4. Cost

Unchanged from Y1, about $80–135 per training run, with negligible extra compute. The real cost is in contact-hours: about 110–170 h to open at α = 10⁻⁴.

**Does Z1 beat Y1?** Yes:
- The overlap bias Y1 suffered is gone (−0.38 SNR becomes positive).
- Hours are quoted honestly.
- Lever tests are well posed.
- Warmth cannot lock at zero.

It still inherits Y1's 10⁻² gate bound. With Z1-1 applied, it beats Y1 clearly.

**Verdict:** no fatal objection.

---

## Z2. Shared contact gate

### 1. Strongest form

Z2 is a clean, reusable interface built from several pieces:
- a paired-slot coin with disjoint windows;
- a capped e-process with predictable, bounded bets;
- a stated super-null, which correctly puts the pause-reactor's bias on the closing side;
- a harm ledger read through *her own* σ̃ relief, which can only close the gate. Because it reads relief through her own body, Principle 3 holds.
- a jitter orientation precondition that separates quiet listening from stonewalling.

Its outputs (g, Γ, L, Ω, u_ref, ln A) let any candidate route intake and hurt separately.

**Re-run [cz1] z2.py.** Jit-only tracker at r = 0.05, 180 jit/h, α = 10⁻⁴:
- coin-SNR 0.050–0.051;
- median open 54.4–55.8 h, matching Z2's 54–57 h;
- 14–15 % not open by 80 h (Z2 reports 27–34 %).

The 41–43 h figure with bids added is consistent with this, since bids add drift.

### 2. Objections and repairs

**Z2-1. The liveness CUSUM, eq. (4), has no detection power. Serious, repairable.**

- With bet ½ on clip(θ − x), the −E[z²]/2 term dominates. The CUSUM drifts *down* whether he is answering or not.
- [cz1] Mean increment: −0.084 when live, −0.062 when lapsed. It closes on its own noise:
  - median 14 h for a **live** partner;
  - median 6.7 h for a lapsed one.
- This explains Z2's own numbers:
  - The real partner got only about 1950 of 6500 open minutes (30 %).
  - The "median 0, q90 240 min" afterglow is the gate already being shut, not fast detection.

**Repair:**
- Use a Kelly-sized step, ln(1 + (θ/v̂)(θ − x)).
- [cz1] With that step, a live partner never closes in 300 h, but lapse detection takes a median of 85 h (q90 192 h) at ln 100. That is the information limit at r = 0.05.
- So, as for Z1-3, run liveness on bid answers (higher SNR), and report jitter-only afterglow honestly as hours.
- Gate open-time for a real partner then rises from about 30 % to about 100 %.

**Z2-2. The harmful-but-contingent row fails, and the proposed absorbing fix also fails. Serious, repairable.**

[cz1] z2b.py: harmful partner (answers 40 %, relief −0.6 per answer), σ̃ noise sd 1 (my assumption), N_w = 240 bids, 100 h, 400 runs × 3 seeds:

| Ω rule | Harmful ever opens | Neutral partner |
|---|---|---|
| Z2 ramp, as written | 1.00 (Z2 reports 0.06 with lower noise) | feeds |
| Z2's absorbing fix (warmth ledger floored at 0, reopens at ln 100) | **0.22–0.26** | feeds |
| **Not-harm e-process** (below) | **0/1200** | clears in a median of 21–23 h, 0 % not cleared by 200 h |

- **Why absorbing fails:** a log-wealth floored at 0 is not a supermartingale. Its reflected walk eventually crosses any level. This is the same flaw that broke Y2.
- **Repair (keeps the core):** Ω opens only when an *unfloored* e-process testing H₀: E[y] ≤ −δ crosses ln(1/α). I used ln N_k = Σ ln(1 + 0.15·clip(y + δ, −1, 1)) with δ = 0.15 and α = 10⁻³.
  - A harmful partner opens with probability ≤ α by Ville.
  - A neutral partner clears in about 22 h, which is before Γ opens, so it costs no time.
  - N_w becomes derived rather than a toy constant.
- A partner who *turns* harmful later is closed by a Kelly-sized harm CUSUM. Reopening then needs a fresh not-harm e-process, which mirrors Z2's own L/R structure.
- The same component repairs Z1-2.

**Z2-3. Fitting e on still-face sessions is biased. Repairable.**

- The still face is itself a stressor (Tronick; Mesman et al. 2009 meta-analysis). σ̃ rises under it.
- An e fitted there over-predicts her strain, so every ordinary partner reads as relief, and the harm ledger is biased toward opening.

**Repair:** fit e within ordinary sessions, on scored events whose real window holds no onsets from him.

**Z2-4. The 30 s bid slot. Affective cost, operator switch.**

- Conversational gaps are noticed at about 1 s (Stivers et al. 2009).
- A question that would have come now but comes 30 s later is not imperceptible when it follows his turn.
- The pair also blocks other scored events for 60 s.

**Repair:** restrict coin-delayed bids to topic-initiating bids made inside her own long turns, never turn-yielding ones. Report bid-only r at G0. Z2 already lists the `gate.bid_slot_delay` switch.

**Z2-5. Repeated reopenings add up. Minor.**

Each reopening attempt costs α, so the union over many lapses grows linearly. Report α per year of contact, not only per lapse.

### 3. Novelty

Moderate. The parts are established:
- micro-randomized causal contrast;
- betting e-processes (Waudby-Smith and Ramdas);
- CUSUM (Page and Lorden).

New here:
- the harm side, signed by *her* bodily relief and closing only;
- the orientation precondition;
- a gate stated as a shared interface with a per-lapse Ville bound.

It is a strong engineering synthesis more than a new idea.

### 4. Cost

Negligible compute. The cost lies in G0 measurements (τ_k, coin-SNR, background rates, efference residual) and in behaviour (coin-delayed bids).

**Verdict:** no fatal objection. Z2-1 and Z2-2 must be fixed before Z2 meets the brief.

---

## Summary

| | Fatal | Must-fix repairs |
|---|---|---|
| Z1 | none | ramp at ln 10⁴ (null ever-open is 4.5–6.5 × 10⁻³ now); warmth as a not-harm e-process; liveness on bids |
| Z2 | none | Kelly-sized liveness CUSUM, plus bids; unfloored not-harm e-process instead of the absorbing Ω; e fitted off still-face sessions |

The two designs should share one component: Z2's gate, carrying the not-harm e-process, used as Z1's gate.

**More original:** Z1, for the two readings of one table, rhythm-relative renewal and gaze-read stonewalling. Z2 is the better-built shared component.

**Operator questions:**
1. α = 10⁻³ or 10⁻⁴, given that opening then takes about 90 h vs about 115 h (lag 2 s). That is within Hall's 50–90 h "friend" range or past it.
2. Is a jitter-only lapse acceptable as hours of afterglow? My answer is yes.
3. Does her own giving count as a satisfier under Principle 6? If not, use anticipatory satiation.
4. May turn-yielding bids be delayed 30 s?
