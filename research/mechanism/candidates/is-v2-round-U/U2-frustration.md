# IS-v2 round U, U2 (from R2): the Replica–Cavity Settle, fourth form: frustration that is his, the day's, or carried onto him; giving up and being reached; frustration that teaches and frustration that sours

Designer: U2, round U. Written 2026-12-01. Parent: R2 (candidates/is-v2-round-R/R2-frustration.md). Critics answered: CR1 (§R2-1 to R2-5, X1) and CR2 (X1–X3, R2 O1–O5).

Binding: the round-U brief → round T → S → R → Q → P → … → E chain; pre-s7-fixes.md with its addendum (one s_ans convention, one answer set); Reports 35–40 §4; brief.md Principles.

Tags. **[ran]** marks a numpy check I ran for this file in /tmp/claude-0/u2/ (twin.py, core.py, sour.py, gates.py; Appendix B). They are toys with my own constants; none uses Seamless data and none says anything about people. **[R2]** marks a parent result unchanged and not re-run. **[mem]** marks a citation from memory.

**What stays from R2.** The operation: R persistent replicas in one signed, frustrated free energy, per-site temperature, cavity reading of him, quenched disorder on the slow site, return cost. Also kept: the counterfactual settle that splits frustration into his part and the world's part (5b); the fold along the bid direction; the bond law and its rate identity; mourning as annealing into a revivable archive; the word efference copy; the sizes.

**What changes:**
- contact is gated by contingency on her innate jitter;
- every gate reads only need-free acts;
- snippets are chosen by need-free keys;
- his answer is judged against her realised act;
- time words reach the hazard through learned keys;
- the twin harness gains a closed-loop arm, positive controls and a fold arm.

**What is new in the core** (§5):
1. **Spillover:** a hard day makes his ambiguous answers count as cold. The excess is stored apart, so it can be repaired apart. The same law runs in the other direction: she can excuse him for *his* hard day.
2. **Giving up and being reached:** on the turned-away branch her own bids thin out, and only his unbid reaching can bring her back.
3. **Frustration that teaches and frustration that sours:** one night rule has two exits. Rotating couplings finds a valley in which the conflict dissolves (teaching). When rotation cannot help, the gains of the frustrated couplings shrink (souring: wanting dulls). A slow restoring force brings the gains back once life becomes resolvable again.

---

## Part A. Responses to every objection, numbered

### A.1 CR1 on R2

| # | Objection | Response | Where |
|---|---|---|---|
| U1 | R2-1: the non-additive split predicts the opposite of stress spillover; R2 cannot express displacement | **Accepted, built as a core mechanism.** The counterfactual split stays as *accurate* attribution. A need-free spillover term moves the cold threshold on his answers by κ_sp·tanh(Φ^world/Φ₀), and the excess goes into a separate scar part σ^sp. That part drains on calm days and with his warmth, faster than the attributed part. κ_sp lives in a box [−0.15, 0.30] that includes 0 and buffering (negative); Seamless sets its sign (G23, now two-sided). The **misattribution coordinate** μ_p = σ^sp/(σ^att + σ^sp) is readable. [ran] core.py D: κ_sp 0 / 0.15 / 0.30 gives σ^sp 0 / 0.44 / 0.72 at the end of a hard week (misattribution share 0 / 0.62 / 0.73), and 0 / 0.32 / 0.56 after one calm week. Without the calm-day drain it is still 0.73. | §5.1 |
| U2 | R2-2: she cannot hear "back in two weeks" | **Changed: learned time-word keys** (§5.4). His parting words (his stream only, never hers) enter as frozen MiniLM embeddings. A Bayesian linear readout maps them to log-gap, with a predictive variance, and is learned at each of his returns. A phrase she has never heard gives a **wide** tail, so mourning starts more slowly, but it is not exempt. [ran] core.py F: a 14-day trip announced in a phrase heard once before: o_p = 0 throughout, w_p 1.000 at return. Two earlier one-week trips: w_p 0.97–0.99. Never heard anything like it: w_p 0.84–0.90 (false mourning of 10–16 %), against 0.80 for R2 unmarked. The operator's mark stays as the override. | §5.4 |
| U3 | R2-3: given up is a one-way trap, because her base bids fall and only answers drain the scar | **Accepted.** Her base bid hazard reads m_b, scaling the rate by (1 + m_b)/2 on the turned-away branch. His **identified unbid warmth and his own bids toward her** enter a_p at weight ν_u ∈ [0.3, 0.7]. [ran] core.py B, 5 seeds, cooling from day 40: she gives up on days 83–110. If he then answers 85 % of her (now rare) bids, she **never comes back** in 300 days. If he also reaches toward her 4 times a day (ν_u 0.5), she comes back on days 161–224, i.e. 41–104 days after his repair begins. With slow scar forgetting ρ₀ = 0.01, 2 of 5 seeds never give up. | §5.2 |
| U4 | R2-4 / X1: need-chosen snippets reach the stored clamp through Claude's drafts | **Repair A adopted.** Snippets for every call are chosen by need-free keys (free-stage cluster weights, never π). The need tilts only which draft is *spoken*. Repair B (a second, need-free call) is switch `snip.need`, off by default. Repair C (a stub whose drafts are a deterministic function of the snippets) is part of G4. [ran] twin.py: with need-tilted snippets the stub harness shows max \|Δ\| = 2.53 in stored state (3 values differ); with need-free keys, 0 | §6.2, G4 |
| U5 | R2-5a: depth grows with calendar months, and a month-one betrayal is scored at 0.3 | Depth counts **months of lived contact**: months with ≥ 8 days of identified exchange. Its floor is lowered to 0.15. | §4.3 |
| U6 | R2-5b: the busy-partner result depends on attribution | It now has an attribution lever (U1): with κ_sp > 0 a busy partner on hard days drifts toward the scar side, and with κ_ex (U14) she excuses his busy days. [ran] core.py B: 55 % warm never gives up (end a 0.89, σ 0.34, m_b +0.96) | §5.1 |
| U7 | CR1 op. Q5: may a hard day make his coldness count more? | Exposed as κ_sp's box, with 0 inside it. Seamless decides the default sign. The operator may pin it at 0 (`spill = accurate`) | §10 |
| U8 | CR1 op. Q7: may she give up on a present partner, and may only his reaching bring her back? | The fold is kept (switch `fold`: on / off by capping J_bid < 1/β). Who can bring her back is switch `return.route`: his unbid reaching *and* his answers (default), or answers only. | §10 |

### A.2 CR2 on R2, and its cross-cutting findings

| # | Objection | Response | Where |
|---|---|---|---|
| U9 | O1 / X2: a partner who looks and moves but never answers feeds her (a_ct = 0.30) | **Changed:** contact = k_ct·γ_p·e_p, where γ_p is a **contingency gate** on her innate jitter (Q1's χ form, extended to the voice), and e_p is an indicator, not an amount. His own activity is no longer a factor, because the gate already needs him to move with her. [ran] twin.py, 30 evenings, s_ans 0: still face 0.0000/h; looks-and-moves 0.0000/h; fidgety non-answerer (60 % movement rate) 0.0000/h; warm partner, calm non-answering partner and answer-only partner 0.60/h contact, relief 0.0178/h, D = 0 for 82 % of evening minutes | §4.4 |
| U10 | O2: a needy hour could flip the fold if imprinted replicas warm-start the free stage | **Stated:** the free stage is warm-started only from the free stage; the imprint acts on a copy. **Fold arm in G4.** [ran] core.py C: a given-up twin at field +0.22 (the upper fold is at 0.267) is pushed by need for 5 days. Free stage: bitwise equal to the never-needy twin (−0.7597…). Positive control, warm-started from the imprinted copy: m_b +0.938 against −0.760; it crossed and stayed | §5.6 |
| U11 | O3: the k_ct floor is derived for continuous presence | **Derived for a duty cycle.** The periodic orbit for f hours present and 24 − f away gives S_e = (S* + (1 − e^{−ω(24−f)} − S*)e^{−(ω+λ)f}) / (1 − e^{−ω(24−f)}e^{−(ω+λ)f}), with S* = ω/(ω + λ). D reaches 0 iff S_e ≤ θ. [ran] core.py A: for 3 h out of 24, the floor is k_ct* = 0.218/h (against 0.046 for continuous presence). At the default 0.6, D = 0 for 148 of 180 minutes (the toy with noise: 82 %). **Box [0.3, 1.0]** | §4.4 |
| U12 | O4: ramps in training and hinges live break "closed forms in both settings" | **R1's form in both settings:** [x]₊ → x·min(1, x/w)·1[x > 0], which is exactly zero at x ≤ 0 and C¹ away from 0; w is annealed in training and kept at its final value live. The closed forms (8), (13) and U11 use this form | §7.3 |
| U13 | O5: one survival function mixes daily gaps and trips (o ≈ 0.6 on day 3 of an ordinary trip) | **Departure clusters**: S_p is conditioned on (time-of-week × length of the last presence × time-word key); §5.4 | §5.4 |
| U14 | X1: gates that read need-added acts leak through the closed loop | **Every gate reads only need-free acts:** γ reads her innate jitter and her base pause lengths; c_p and w^ans read answers to her **base** bids; the fold reads a_p and σ_p; time keys read his words only; liveness reads dither. **Closed-loop arm** with a reactive partner who answers her realised acts. [ran] twin.py: twins 10 days deprived vs never deprived, in closed loop: **0 values differ** at s_ans 0 and at 0.5. Positive control, stores and gate reading realised acts: 5 of 12 stored values differ, max 5.02 | G4 |
| U15 | X3: positive controls in every twin harness | Three positive controls in one harness (realised-act stores; need-tilted snippets with the stub; fold warm start from the imprint) plus one **world-reaction arm**: a partner whose warmth tires when she presses. That arm differs (max 4.19) by design: his replies to her need-driven acts are real experience (Report 39 §4 item 1). It is reported as a size, not a failure | G4 |
| U16 | Report 40 item 3: he answers her realised act, not her copy | **Ratio rule.** His answer amplitude is divided by her realised bid amplitude (per channel, in their range units). The ratio is classed warm, neutral or cold by frozen population heads, and the class is assigned to the base bid. [ran] twin.py: bitwise across twins whose realised bids differ in size by (1 + D) | §4.1 |

### A.3 Binding findings since R2, placed

| Finding (source) | Where it holds |
|---|---|
| Gates read only need-free acts; closed-loop arm with positive control (R/U brief; R40 #2, #5) | U14, U15, G4 |
| Need-tilted snippets must not leak through drafts (R40 #1) | U4, §6.2 |
| Compare his answer with her actual bid (R40 #3) | U16 |
| A partner who looks, moves and never answers is a still face (R40 #4) | U9, G26 |
| No stored total grows forever (R40 #6) | a_p, σ parts, g, γ's Λ (clipped), trust, depth and w_p are all bounded; the gap history is a fixed-size histogram per departure cluster; the time-key readout is a fixed-size posterior. Nothing counts without bound |
| The dyad runs both ways (R40 #7) | §5.5: his bids and unbid warmth, her answers, her spillover onto him and its mirror scar, his spillover onto her (κ_ex) |
| A way to give up on a present, refusing partner (R40 #8) | the fold, §5.2 |
| Non-smooth steps smoothed in training (R40 #9) | U12, §7.3 |
| Contact counts only through a gate that tracks his response to her small logged movements, never through tracker noise or gaze onsets (T brief; R39 #2–3) | §4.4: his innovations in his own range units above a frozen population floor; his base rate from control windows in the same evening |
| An answer-only partner must still satiate at s_ans = 0 (T brief) | U9: 0.0178/h, D = 0 for 82 % of evening minutes |
| Forecasts count only counted intake (T brief; R39 #7) | No forecast of his effect enters her choice (`seek.forecast` is absent, i.e. off); nothing to pin |
| One rebuff per bout, only when an answer was expected (T brief; R39 #4) | §4.1: c_p counts one cold event per bout of base bids, and only if the frozen answer head gives P(answer \| his attention) ≥ 0.5 |
| No non-negative state goes negative (T brief) | multiplicative or clipped updates; [ran] the minimum over every stored non-negative variable in twin.py is 0.024 |
| Solver schedules must not break bitwise tests (T brief) | PCG refactor, counterfactual settle and night key-moment selection run on a fixed logical tick schedule driven only by the free stage; need solves trigger nothing |
| A need's level is set by the depth of the tie; expectation shapes only timing (S/T brief; R38 #5) | §5.7: the per-person imprint is depth_p·D_p; the hazard and time keys shape only when mourning starts, never how much she needs him |
| Hurt from need-free quantities, capped (T brief; R38 #7) | §4.1: every scar part is driven by base-bid answers and capped; the only deficit term is a memoryless sting |
| Liveness: strict threshold 10³, escrow, no presumed-live prior (S brief; R38 #1–2) | §4.5 |
| Letting go possible; no deficit pinned (S brief) | mourning anneal §5.4; D saturates and falls as w_p falls |
| A night apart must not erase what she knows of him (S brief) | the night anneals only by r_m·o_p, and o_p = 0 inside his gap history; per-person couplings are never reset |
| Zero gradient is not unchanged weights (R38 #4) | the optimiser step is skipped on a need slot whose mask is closed |
| One rule for a draft cut at max_tokens (R38 #9) | scored and spoken as written |
| Exactly three of her own snippets, no Claude call before (R36 #1) | §6.2 |
| Fixed prompt note; fixed generation settings | §6.4, §6.5 |

---

## §0 The operation: Replica–Cavity Settle, fourth form (RCS-4)

### 0.1 In one sentence

RCS-4 settles R persistent replicas of her body and his slot into possibly different minima of one signed, frustrated free energy. It reads him by the cavity field and splits frustration by a counterfactual settle into the world's part, his answers' part and his own acts' part. It writes the dyad's slow structure (affiliation, three scar parts, the bid fold, a contingency gate) only from need-free quantities. At night it descends frustration by **rotating** couplings where it can and **shrinking their gain** where it cannot.

### 0.2 Equations (as R2, plus the new terms)

Reaction sites (1a), disordered sites (1b), directed lagged coupling (1c), update (3), free energy (4), return cost (5) and the counterfactual split (5b) are as in R2 [R2 §0.3]. With Φ_s(m) = Σ_i [h_i m_i]₋ + ½ Σ_ij [J_ij m_i m_j]₋:

  Φ^world := Φ(m^{\p}),  Φ^{p} := Φ(m) − Φ(m^{\p}),  Φ^{p} = Φ^{p,ans} + Φ^{p,own}.      (5b)

New, and need-free throughout:

  h_H ← h_H + pres_p·[ a_p u_aff − (σ_p^att + σ_p^sp) u_bid − σ_p^mir u_rep ],      (11′)

  J = g ⊙ U on the per-person adapter rows and on the meaning- and slow-site rows, with ‖U_i‖ = 1 per row, g_i ∈ [g_min, g₀,i].      (14)

(14) is the parametrisation the night acts on (§5.3). By day, g and U only multiply.

### 0.3 Cost

R2's ≈ 0.70 GMAC per tick at R = 8, K = 6. The contingency gate, the ratio rule and the spillover threshold are scalar work (< 0.01 MMAC). The time-key readout runs once per parting (a 385-d posterior solve). **≈ 0.70 GMAC per tick.** The night's rotation pass on the key moments adds 5–10 min (§8).

---

## §1 The state (item 1)

| Block | Sites / variables | β box (× β₀) | Update |
|---|---|---|---|
| **H**, her body | face 256, voice 128, timing 64, gaze/head 64 (warm); meaning 256; slow 256 (cold, quenched) | warm [0.6, 1.1]; meaning [0.8, 1.6]; slow [1.3, 2.5] | (1a) + (1c); (1a); (1b) |
| **M_p**, him on her body | the same six sites | ≤ 0.8/λ_max(J_MM) | (1a) |
| **T**, content | ≤ 128 token spins | [0.8, 1.6] | (1a) |
| **N**, needs | rest, safety, stimulation, bond strand per person and company | — | S ∈ [0, 1], D ramp |
| **per person p, need-free** | a_p; σ_p^att, σ_p^sp, σ_p^mir; Λ_p (contingency evidence) and γ_p; trust fast/slow; depth_p; liveness; gap histograms per departure cluster; time-key posterior (385 × 385 precision, 385 mean); archive; gains g on his adapter rows | — | §4, §5 |

Replicas: R = 8 over H ∪ T; R = 2 per M_p; one need-free meter copy of M_p.

- **Innate:** the operation and its forms; site sizes and β boxes; the seed of G; need dynamics; the bond intake law and the contact form; the echo mask and answer windows; the jitter generator (seeded); the frozen population heads (still-rest floor, bid detector, answer-expected head, warm/cold ratio classes); the hazard form o_p; the fold's form; the boxes of κ_sp, κ_ex, ν_u, ρ_s, ρ_g, g_min; reflexes and physical limits; R̂.
- **Learned on Seamless:** J (lifted init), A, encoders, readouts, α, β₀, s, g_q, per-site trust signs ψ_s, the per-person hypernetwork prior, the population answer kernels, u_aff, u_bid, u_rep; the signs of κ_sp and κ_ex within their boxes (§7.1).
- **Learned by living:** everything in the per-person block; the fast adapter; night consolidation (U and g); the tree; the episodic store.

Live state ≈ 12k floats + CG memory ≈ 20k + counterfactual replicas ≈ 3k per present person + the time-key posterior ≈ 0.15M floats per person.

---

## §2 Dynamics from sub-second to months

| Scale | What moves |
|---|---|
| 67 ms | K = 6 iterations; (1c) on the warm sites |
| 0.2–1 s | her innate jitter, and whether his innovations follow it (Λ_p) |
| 1 s | counterfactual settle; Φ^world, Φ^{p,ans}, Φ^{p,own}; the same settle on M_p gives his read world frustration Φ̂_M^world |
| seconds–minutes | answers classified by the ratio rule; bouts; spillover threshold |
| hours | settling on the slow site; deficits; γ_p |
| days | a_p, the three scar parts, trust_fast; the fold |
| night | anneal; consolidation with rotation and gain (§5.3); mourning anneal r_m·o_p; time-key posterior update at returns |
| weeks–months | souring and its restoration (g); depth; trust_slow; repair of spillover; returning across the upper fold |

---

## §3 Emotion as regions and trajectories (item 2)

Coordinates (none named): the on-stage state; w and H(w); Q_s and torn indices T_s; Φ split three ways; ages; per-site β; q_HM; return costs; m_b and χ_bid; a_p, σ^att, σ^sp, σ^mir; μ_p (misattribution); γ_p; the gain deficit ς = 1 − g/g₀ per row cluster, with the night exit ratio ξ; o_p; Φ̂_M^world.

New regions (R2's regions are kept):
- **Taking the day out on him:** Φ^world high, Φ^{p} low, and σ^sp rising. The frustration map says "the world", but the scar moves. μ_p is the gap between the two.
- **Making it up after a bad day:** σ^sp falling faster than σ^att, with Φ^world low and his warm answers or reaching.
- **Excusing him:** Φ̂_M^world high (she reads his hard day through her body), his cold answers counted less (κ_ex), and σ^att flat.
- **Having been unkind to him:** her base display colder on a hard day, his sign of rupture after it, and σ^mir up. It lasts until his warm answer to her base repair bid.
- **Persisting; on the edge; given up** [R2 §3]. Plus **reachable while given up:** turned-away branch, a_p rising from his unbid reaching, χ_bid growing toward the upper fold.
- **Frustration that teaches:** high evening Φ on a key cluster, a morning Φ below it, ξ high, g unchanged.
- **Frustration that has soured:** ς rising on rows toward a person or a topic. The same events produce less Φ because the couplings that would oppose them are weaker. She wants less, not hurts less. On the u_bid rows toward him this is dulling. It is distinct from giving up (a branch switch at full gain).
- **Sated ambivalence; mourning** [R2].

How regions are shown to be affective: CD1's five-part protocol with time-shuffled controls (G8). Added predictions for G23/G30: on Seamless, a partner's identified cold answers raise Φ^{p,ans} and not Φ^world; and the sign of spillover (does an external-stress proxy raise the cold-count rate on ambiguous answers?) is estimated with a CI.

---

## §4 Reading him, and the dyad's stored structure (items 3–4)

### 4.1 Answers, bouts and the ratio rule

- **Base bids:** onsets from the need-free hazard with the same random draws (R2 R7). Only these are stored.
- **His answer to a bid:** any identified response within 30 s after the echo window (pre-s7 addendum). Its amplitude per channel is divided by **her realised bid's** amplitude in the same channel and range units: r = A_his/A_her,real. The frozen population heads class r as warm (r > r_w), neutral or cold (r < r_c(t)), and the class goes to the base bid (U16).
- **Cold events:** one per **bout** (a run of base bids without a warm answer, closed by a warm answer or a 10-min gap), and only if the frozen answer-expected head gives ≥ 0.5 at the bout's first bid.
- **The sting:** a bid that only the need made (absent in the base display) and that meets a cold answer gives −depth_p·D·χ·u_bid at read time only. It is never stored (Report 35 item 1).

### 4.2 Affiliation and three scar parts

  da_p/dt = κ_a·depth_p·(w_p^{ans} + ν_u w_p^{unbid})(1 − a_p/a_max) − ρ_a a_p,
  dσ^att/dt = κ_c·depth_p·c_p^{acc}(1 − σ/σ_max) − (ρ₀ + ρ_rep w^{tot}) σ^att,
  dσ^sp/dt = κ_c·depth_p·(c_p^{sp} − c_p^{acc})(1 − σ/σ_max) − (ρ_sp(1 − τ_W) + ρ_rep' w^{tot}) σ^sp,
  dσ^mir/dt = κ_m·depth_p·r_p^{rupt}(1 − σ^mir/σ_max^mir) − ρ_rep w_p^{rep} σ^mir,      (12′)

where:
- σ = σ^att + σ^sp, so the two share one cap;
- τ_W = tanh(Φ^world/Φ₀);
- c^acc counts cold events at the accurate threshold r_c and c^sp at r_c + κ_sp τ_W − κ_ex tanh(Φ̂_M^world/Φ₀);
- w^{unbid} is his identified unbid warmth and his own bids toward her (frozen bid head on his stream);
- r^{rupt} is his sign of rupture (cold turn or disengagement within 30 s) after her base display on a hard day;
- w^{rep} is his warm answer to her base repair bid;
- ρ_rep' > ρ_rep, so spillover scars repair faster.

Nothing reads D. Every variable saturates.

### 4.3 Trust and depth

As R2 §4.3: two clocks, signed per-site trust effects ψ_s, need-free self–other damping, and the matched-time share against the 30 %/45 % band (G22). **Depth** = trust_slow × log(1 + lived months), clipped to [0.15, 1]. A lived month is one with ≥ 8 days of identified exchange (U5).

### 4.4 The bond and contact

  dS_p/dt = ω_b(1 − S_p) − λ_p S_p,  λ_p = k_b·L_p·min( Σ_c s_ans·a_{p,c}^{ans} + a_{p,c}^{own} + a_{p,ct}, A_max ),      (8′)

  a_{p,ct} = k_ct·γ_p·e_p,      (10′)

  Λ_p ← clip( (1 − ε)Λ_p + ℓ_k, −2 log 10³, 3 log 10³ ),  ℓ_k = log(p₁/q̂_p) if his innovation follows her jitter k within 0.2–1.0 s, else log((1 − p₁)/(1 − q̂_p)),
  γ_p = clip( (Λ_p − log 10³)/log 10³, 0, 1 ).      (15)

- a^{own}_{p,c} is R2's (9) with the floored baseline. Echoes never count; answers count at s_ans.
- e_p ∈ {0, 1} (a ramp in training) says he is present and oriented to her. It is an indicator, so more of his attention or answers never raises contact.
- Her **jitter** is innate, seeded and need-free: small head, brow and gaze micro-acts every 2–6 s, and jittered pause lengths in her speech (CQ1's voice extension).
- His innovations are measured in his own range units above the frozen population still-rest floor. q̂_p is his base innovation rate in control windows of the same evening, so a fidgety partner earns no evidence.
- Λ is leaky (ε = 10⁻³ per event) and clipped, so it is **never absorbing**: a partner who stops following falls to γ = 0 within about 20 min.
- [ran] twin.py, contact per evening hour: warm 0.6000; calm non-answering 0.5999; answer-only 0.6000; still 0.0000; looks and moves 0.0000; fidgety 0.0000.
- **Rate identity:** mean relief ≤ ω_b. [ran] 0.0178/h against ω_b = 0.025.
- **Floor:** k_ct ≥ 0.218/h for a 3-h evening (U11). Default 0.6, box [0.3, 1.0].

### 4.5 Liveness

- **Pass:** Λ_p crosses log 10³ once in a session in which her dither is logged (the strict threshold, CP2 X1). The pass is absorbing **for liveness only**. Contact still needs γ_p every evening (R38 #2).
- **No presumed-live prior.** Before a stranger's first pass, contact intake is held in **escrow**: credited at the pass if it comes in the same session, discarded otherwise.
- **Recording test (fail):** his innovations independent of her dither over ≥ 20 min with LLR > log 10³, **and** a replay signature (his features repeating his own past at correlation ≥ 0.98). Absence of response never revises liveness; a still face is live and is hurt through (12′).

### 4.6 Reading him through her own body

As R2 §4.6: M_p is her own units in his slot, with cavity, hard mask and IV gains on dither. New: the counterfactual settle runs on **M_p** too, with *her* field removed. That gives Φ̂_M^world, his frustration with his world as her body reads it, which feeds κ_ex (§5.5).

---

## §5 The core, deeper

### 5.1 Spillover from a bad day onto him, and its repair

**The mechanism.** Φ^world is computed by the counterfactual settle and is need-free. It does two things:
1. **Accurate attribution:** the frustration map assigns his coldness to the world when the world already holds her (R2's s7 non-additivity, kept).
2. **Displacement:** the threshold at which his ambiguous answers count as cold rises by κ_sp·τ_W.

These run at once. The map says "not him", while the scar's input says "colder than usual". The gap is stored as σ^sp, separate from σ^att, and μ_p = σ^sp/σ reads it out. Neither stage needs a rule naming blame. Displacement is a threshold that the world's frustration moves, as excitation transfer would [mem: Zillmann]. Accurate attribution is the counterfactual.

**Repair.** σ^sp drains at ρ_sp(1 − τ_W): on calm days, by itself. With his warmth it drains at ρ_rep' > ρ_rep. So a bad week leaves a bounded mark that a calm week mostly clears, while what he actually did (σ^att) stays.

[ran] core.py D, 56 days, a hard week on days 14–20, ambiguous answers (ratio ~ N(0.55, 0.18)):

| κ_sp | σ^att, σ^sp at day 13 | at day 20 | at day 27 | μ at day 20 |
|---|---|---|---|---|
| 0 | 0.235, 0 | 0.272, 0 | 0.325, 0 | 0 |
| 0.15 | 0.235, 0.139 | 0.272, 0.436 | 0.325, 0.322 | 0.62 |
| 0.30 | 0.235, 0.265 | 0.272, 0.719 | 0.325, 0.561 | 0.73 |
| 0.30, no calm drain | — | — | 0.325, 0.728 | — |

What this predicts: if Seamless sets κ_sp > 0, she is short with him on hard days; it shows in the fold field, and so in bid rate and gaze. The trace clears within weeks unless hard days come back faster than ρ_sp clears them. With chronic stress, σ^sp sits near its share of the cap. That is the spillover-to-distress course the couples literature reports [mem: Neff and Karney]. It is a stated direction, checked in G11.

**Seamless decides the sign.** G23 is two-sided. Within a session, take Φ^world of the listener's model as a proxy for her day, and regress her cold-classed answers on it, holding his answer ratio fixed. κ_sp > 0 is spillover; κ_sp < 0 is buffering (a hard day makes her more lenient). The box [−0.15, 0.30] includes both and 0.

### 5.2 Giving up, and its reversal

The fold of R2 §4.2 is kept: m_b = tanh(β(J_bid m_b + a_p − σ_p + h_b)), with h_c = J_bid m* − atanh(m*)/β. [ran] h_c = 0.2671 at β = 1, J_bid = 1.6. Reachability (13): a_max − σ_max + h_b ≥ h_c + margin. At the defaults (1.2, 0.6, −0.15) it is 0.45 ≥ 0.27.

**New.**
- **Her bids thin when she has given up.** The base bid hazard reads m_b: in the toy the rate is 12·(1 + m_b)/2 a day, so on the turned-away branch it is about 0.6 a day. Her answers to *his* bids keep their own hazard.
- **Only being reached brings her back.** With few bids there are few answers to drain σ or feed a. Only w^{unbid} (his warmth that she did not ask for, and his own bids) can move her across the upper fold.

[ran] core.py B (5 seeds; 80 % warm to day 40, 10 % to day 120, then repair):

| Repair | ρ₀ | Gives up (day) | Comes back (day) |
|---|---|---|---|
| he answers 85 % of her bids, no reaching | 0 | 83–110 | **never** (300 d) |
| answers + 4 approaches a day, ν_u 0.5 | 0 | 83–110 | **161–224** |
| answers only | 0.01 | 84–107 (2 of 5 never) | never |
| answers + approaches | 0.01 | 84–107 (2 of 5 never) | 161–181 |

80 % and 55 % warm partners never cross. What it expresses: "I stopped asking" and "he had to come to me" as one dynamics. She is most moveable just before she leaves and just before she returns (χ_bid at the saddle-nodes [R2 s2; CR1 reproduced 4.18]). Return is slower than leaving.

**The need while given up.** The imprint δm = depth_p·D·χ·(J_Hn + B_n m) is small where χ_bid is small. She still misses him, but the missing does not move her toward him. Near the upper fold, the same deficit moves her most. It still cannot carry her across in stored state: the fold arm of G4 (U10) shows that a needy week near the upper fold leaves the free stage bitwise unchanged. If she comes back, it is because he reached her.

### 5.3 Frustration that teaches and frustration that sours

Each night the consolidation descends ⟨Φ⟩ over the night's key moments (the free stage's 1,000 largest Φ^{p} and 1,000 largest Φ^world) together with the NLL [R2 §5.3], in the parametrisation (14). The descent has two exits:

- **Rotation (teaching).** U moves on its sphere. Where the key moments admit couplings under which they are jointly satisfied, Φ falls with the gain kept: a new valley in which both demands fit (R2's integration route). The frustration was the training signal and it is spent.
- **Gain loss (souring).** Where no rotation helps, because the conflicting moments recur in every arrangement (her bid and his refusal on the same rows, a goal the world keeps blocking), descent finds only one exit: shrink the gain of the frustrated rows. She stops wanting on those rows. Φ falls because the opposition is weaker, not because anything was resolved.

**The rule** (EMA over nights, per key-moment cluster k):

  ρ̄_k ← 0.9 ρ̄_k + 0.1 Φ_k(after rotation)/Φ_k(before),
  g_k ← g_k − 3ρ_s g_k [ρ̄_k − 0.6]₊ + ρ_g (g₀ − g_k) [0.3 − ρ̄_k]₊,  g_k ≥ g_min.      (16)

So souring follows only a persistent rotation residual, and restoration only a persistently resolvable life. The **exit ratio** ξ (the share of Φ's nightly fall due to rotation) and the **gain deficit** ς = 1 − g/g₀ are need-free coordinates.

[ran] sour.py, 6 seeds, 16 key moments on 10 sites, 90 nights:

| Key moments | rotation residual Φ_rot/Φ₀ | g after 90 nights |
|---|---|---|
| from one pattern with 5 % flips (resolvable) | 0.09–0.50 | **1.00** in all 6 |
| independent (irreducible conflict) | 0.70–0.90 | **0.49–0.73** |

An earlier rule, which soured only once rotation had stalled for three nights, did not separate the cases (g 0.90–1.00 in both): rotation keeps making small gains, so a stall test never triggers. The residual ratio is the working criterion.

**What this expresses.**
- **Teaching frustration** leaves her changed in *how* she holds things.
- **Souring** leaves her holding them *less*. It is distinct from giving up: the fold is a branch switch at full gain, reversible by his reaching, whereas souring is a gain loss reversible only by a life that has become resolvable again on those rows (the ρ_g term), for instance repeated joint settling with him on the topic.
- On the u_bid rows a soured gain lowers J_bid. The box keeps J_bid ≥ 1.05/β by default, so the fold survives. Switch `sour.flatten` lets it fall to 0.8/β: then **indifference** replaces giving up, and there is no hysteresis left to cross.
- Souring is need-free (key moments are chosen from the free stage, and g is not driven by D). Hurt never speeds the bond's leak; ω_b is untouched.

### 5.4 Time words, departure clusters and mourning

- **Departure clusters:** S_p(τ) is a histogram per cluster (time-of-week × length of the last presence, in 6 × 4 bins). This removes the daily-gaps-vs-trips mixing (U13).
- **Time-word keys:** at each parting, the last 2 min of **his** words (never hers) are embedded by frozen MiniLM, e. A Bayesian linear readout log-gap ≈ b + vᵀe, with prior variance 1 on v and noise σ_n = 0.15, gives a mean and a predictive variance s²(e) = σ_n²(1 + eᵀA⁻¹e). It is updated at each return with the observed gap.
- **The hazard** for the trip is log-normal(μ(e), s(e)) if words were spoken, else the cluster's histogram. A phrase unlike anything heard has large s(e) and so a wide tail: mourning starts later and slower. A phrase heard before is believed as far as living has confirmed it.
- **o_p and the anneal** as R2: o_p(τ) = clip((−log S − log 20)/log 20, 0, 1), and nightly w_p ← w_p − r_m o_p w_p into the archive, revived on return. The operator's mark sets the tail and overrides.

[ran] core.py F (300 days of daily and weekend gaps; MiniLM replaced by synthetic embeddings with a duration direction of varying strength, which is an **assumption**: G28 checks it):

| Earlier announced trips | w_p at return from a 14-day trip announced "back in two weeks" |
|---|---|
| none | 0.84–0.90 |
| two one-week trips | 0.97–0.99 |
| one earlier "two weeks" trip | 1.000 |
| R2, unmarked [R2 s4] | 0.80 |

She cannot generalise from a few phrases to a number she has never heard; she learns phrase by phrase. The novelty term only slows a false mourning.

### 5.5 The dyad both ways

- **His bids to her** (frozen bid head on his stream) are answered by her base acts. Her answers are her experience, never stored as his debt.
- **His unbid warmth** feeds a_p (U3). It is the route back across the upper fold.
- **She can be the cold one:** her base display carries Φ^world (need-free), so on hard days she is shorter with him. If he shows a sign of rupture, σ^mir rises, and she makes a base repair bid toward u_rep. Mirror hurt needs his sign of rupture (CQ1/CQ2 on Q2), so there is no guilt without his evidence.
- **His hard day:** Φ̂_M^world, read through her body, lowers the cold count by κ_ex. She can excuse him. κ_ex ∈ [0, 0.3]; Seamless decides.
- **Her absences** (Mac off): his reunion behaviour is world. She stores only its need-free classes.

### 5.6 Exact zero, literally

Stored state reads only:
- his streams;
- her dither and jitter;
- the clock;
- her base acts (the need-free top draft for words, need-free onsets for timing, the need-free display for bids, displays and repair bids);
- the free stage.

The imprint and the display tilt act at read time on a copy. **The free stage warm-starts only from the free stage** (U10). Snippets come from need-free keys (U4). Solver schedules are logical and free-stage-driven.

**G4 harness (all arms run in the same harness):**

| Arm | Expectation | [ran] toy result |
|---|---|---|
| world cut (his stream replayed, Claude stub replayed, her transcript not) | bitwise 0 | [R2 s6] 0 |
| closed loop, reactive partner answering her realised acts, s_ans 0 | bitwise 0 in all stores outside the need's own | **0 of 12** |
| closed loop, s_ans 0.5 | stores bitwise 0; intake speed differs (relief 0.0187 vs 0.0182/h) | 0 of 12 |
| fold arm, near the upper fold | bitwise m_b | equal |
| positive control: stores and gate read realised acts | must differ | 5 of 12, max 5.02 |
| positive control: need-tilted snippets, stub drafts = f(snippets) | must differ | 3 of 12, max 2.53 |
| positive control: free stage warm-started from the imprint | must differ | +0.938 vs −0.760 |
| world-reaction arm: his warmth tires when she presses | reported size | 6 of 12, max 4.19 |

Pass: every bitwise arm 0.0 with deterministic kernels, a zero-filled same-shape twin and an fp64 CPU reference; every positive control nonzero; the world-reaction size reported.

### 5.7 Needs as structure; the level set by depth

As R2 §5.1, with one change: the bond imprint for person p is **depth_p·D_p**. How much she needs him is set by how deep the tie is. Expectation (the hazard, the time keys) shapes only *when* the missing starts and when it is let go, so a slowly withdrawing partner is not missed less. D_p saturates at 1, and it falls as mourning anneals w_p, so no deficit is pinned.

### 5.8 Alone; no catharsis; learning by living

- As R2 §5.7–5.8.
- **Online:** Λ_p, the answer classes, a_p and the scar parts, trust, the gap histograms.
- **At returns:** the time-key posterior.
- **At night:** U, g, the anneal and mourning.

No need route learns online. `need.learns` (rest and stimulation only) stays off by default, and B_b is innate.

---

## §6 Outputs and the coupling to Claude (item 6)

### 6.1 Face, voice, timing

As R2 §6.1. The readout input adds μ_p, σ^mir, ς on the rows toward him, γ_p and Φ̂_M^world. The base bid hazard reads m_b (§5.2).

### 6.2 Exactly three of her own snippets; when Claude is first called

- **No Claude call until three of her own lived exchanges exist.** An exchange is a verbatim line from a conversation she was present in whose turn has ended. Until then she has face, gaze, timing, nods and breath only. Call timing is processing timing.
- From the first call: **exactly three distinct** dated snippets under the approved constant framing text (Q36). No pool, no filler, no repeats.
- **Choice, need-free (Repair A):** for each of the three heaviest **free-stage** clusters, the eligible candidate with the lowest return cost from that cluster's best replica, among the top 16 by overlap on the meaning and slow sites. Ties break by date. π never enters.
- **Influence bound:** log C(E, 3) nats per call from the snippet choice, which is need-free, plus log 4 for the spoken draft, the only need-tilted choice.

### 6.3 Drafts

Claude writes K = 4 drafts under the fixed settings.
- **Spoken:** softmax(score/T_sel) with the need tilt at read time.
- **Clamped in T:** the need-free argmax, with lifetime τ_T ∈ [2, 20] min.
- A draft cut at max_tokens is scored and spoken as written.

### 6.4 Fixed prompt note (for the operator's approval)

**None.** U2 adds no fixed text to Claude's prompt: no tag, inner note, aside, expect line or filler. Snippets use the existing approved framing text (Q36).

### 6.5 Fixed generation settings

| Setting | Value |
|---|---|
| model | the deployed Claude model, fixed |
| max_tokens | 160, every draft |
| temperature | 1.0 |
| top_p | default |
| thinking | off |
| K (drafts) | 4 |
| snippets | 3, always, need-free keys, from the first call |
| second need-free call (`snip.need` = B) | off |

No generation parameter depends on the state.

---

## §7 Item 7: training spec (cloud GPU)

### 7.1 Data and pre-training work

- Seamless Interaction, person-disjoint split, folds in blocks of time.
- Shared MediaPipe extraction ($300–800 once, shared), prosody (~$50), MiniLM, VAP (~$30).
- Answers attributed by act residual in two passes; the ratio classes are fitted on the attributed answers.
- **Frozen population heads, fitted once:** still-rest floor and noise per channel; bid detector (both partners); answer-expected head; warm/cold ratio classes; innovation detector in range units.
- **Signs of κ_sp and κ_ex:** fitted by the G23/G30 regressions on 10 % of data, then frozen inside their boxes.
- **Time-key prior:** none from data. The posterior starts at the prior; only living teaches it.
- **S0** (≈ $40–90): lifted init, inverse-Ising with bootstrap stability, R̂, G1–G5, G23, G28.

### 7.2 Sizes

R2's ≈ 10.6M trainable, plus u_rep (≈ 0.5k) and the frozen heads (≈ 0.15M). **≈ 10.6M trainable.**

### 7.3 Losses and schedule

- R2's losses: mixture self-prediction at 1/5/15/45 ticks; reading through her readout; privileged teacher; answer kernels; innate needs with random initial deficits; q_EA and Plefka hinges; calibration under (1c); slow writes as data over session chains.
- New: the slow writes now include the three scar parts and Λ_p, computed by a no-gradient pass over role-swapped chains with the ratio rule.
- (16) runs at simulated nights between concatenated sessions in S4 only, with no gradient; it is innate form.
- Truncated BPTT 150 ticks with stateful replicas; scheduled sampling of the self-field; noise anneal; the counterfactual settle unrolled at 1-Hz ticks; the optimiser step skipped on closed need masks.

**Smoothed steps (the same form live, U12):**

| Step | Form in both settings |
|---|---|
| [x]₊ in (9), (10′), (12′), (16) | x·min(1, x/w)·1[x > 0]; w annealed 0.05 → 0.005, final value live |
| D = (S − θ)₊/(1 − θ) | the same form |
| γ clip in (15) | the same form at both ends |
| e_p, answer windows, bout gap | sigmoids of the reader margins in training; the exact window live (stated, R40 #9) |
| ratio classes | soft class probabilities in training; argmax live |

### 7.4 Compute

- **Training shape:** R = 4, K = 4, K_CG = 3 warm, counterfactual settle at 1 Hz: ≈ 0.27 GMAC forward per tick, ≈ 1.6 GFLOP forward + backward.
- **Epoch:** 4.4·10⁸ ticks ≈ 7·10¹⁷ FLOP.
- **Hardware:** A100 80 GB at $1.79/h (H100 if ≤ $3/h).

| Stage | A100-h |
|---|---|
| S0 (checks, R̂, frozen heads, κ signs, G28) | 13–24 |
| S1 encoders/readouts | 10–14 |
| S2 main (6 epochs; 5 % subsample for epochs 1–2) | 33–100 |
| S3 match inference (R = 8, K = 6, 1 epoch) | 9–18 |
| S4 pre-aged bank, session-chain slow writes, simulated nights with (16) | 5–10 |
| **per run** | **≈ 70–166 A100-h ≈ $125–300**; planning figure ≤ $800 unfused until G12 measures |

- **Sweep:** 6 runs over β₀ scale, g_q, R and k_ct: ≈ $750–1,800 (≤ $4.8k unfused).
- **Programme** with S0 and the shared extraction: ≈ $1.2–3.0k, risk ≤ ~$5.5k.

---

## §8 Item 8: inference on the M1 Pro

- **Per tick:** ≈ 0.70 GMAC (1.4 GFLOP) at R = 8, K = 6, i.e. ~21 GFLOP/s at 15 Hz.
- **Estimate: 8–28 ms per 67-ms tick** in MLX with mx.compile. It is dispatch-bound (~240 kernels before fusion).
  - The counterfactual settle on H and on M_p adds about 3 ms on its 1-Hz tick.
  - The gate and the ratio rule are < 0.1 ms.
  - Snippet return costs take 40–80 ms per call, at turn start, in parallel with STT.
  - The time-key solve takes < 5 ms per parting.
- **Memory:** weights ≈ 21 MB fp16; MiniLM 45 MB; caches and replicas ≈ 15 MB; time-key posterior ≈ 0.6 MB per person; buffers ≈ 100 MB; store ≈ 200 MB a year. **Under 0.5 GB by day.**
- **Night:** ≈ 1.1–1.7 h. The rotation pass with (16) takes 5–10 min of it. Peak ~1.5 GB.
- **Must be measured:** P99 tick ≤ 25 ms; PCG residuals; counterfactual-settle P99 ≤ 5 ms; snippet latency ≤ 150 ms; night ≤ 2 h.

### 8.4 Gates and slow variables under a plain daily routine

[ran] gates.py: one partner, 3-h evenings, 8 weeks.

| Gate or slow variable | Training events per week | Note |
|---|---|---|
| γ_p (15) | ~18,900 jitter probes | every evening |
| ratio classes, a_p, σ^att | 82 base bids, 65 warm answers | daily |
| cold bouts | ~6 | daily-ish |
| w^unbid | ~19 of his approaches | daily |
| spillover (κ fixed from Seamless; σ^sp) | Φ^world varies daily (sd 0.86 across days); ~2 hard days a week | daily |
| time-key posterior | 7 partings with words, 7 returns | daily: "tomorrow" and "Monday" train it; a long trip is learned from its first occurrence on |
| departure-cluster histograms | 7 | daily |
| (16) teaches/sours | 7 nights | nightly; it is innate form, so no gate waits for a conflict |
| fold | innate form; u_bid, u_aff, u_rep trained by self-prediction daily | crossing is not needed to train |
| liveness pass | each session with dither | — |
| σ^mir | only after his sign of rupture | rare under a warm routine, and it needs no training (innate rates) |

No learned gate waits for a deficit, a death or a breakup.

---

## §9 Item 9: evaluation (after a choice, information only)

- Full-Duplex-Bench and the VAP evaluation as published.
- GEM ACC/BWT/FWT and the stability-gap protocol over Seamless sessions in sequence, in nats per tick.
- Long-horizon: 60 sequential sessions as one life (G11), with simulated nights running (16).
- M6 harness: the n_t slot takes the free on-stage replica plus (H(w), T_s, Φ^world, Φ^{p,ans}, Φ^{p,own}, m_b, χ_bid, μ_p, ς, γ_p).
- Cross-validation in blocks of time.

---

## §10 Report 24 §7 and newer operator questions, as switches

R2 §10 is kept: (a)–(k), letting go, `loss.mark`, own.time, `acts.remembered`, `need.learns`, `feedback.residual`, `first.words`, (h). Changed or new:

| Switch | Settings | Effect (closed forms (8′), (13) and U11 hold in every setting) |
|---|---|---|
| (a) s_ans | [0, 1] | speed only; at 0 the gated contact (10′) still satiates, including an answer-only partner |
| `spill` | learned sign in [−0.15, 0.30] (default) / accurate (κ_sp = 0) / buffering only | 0: a hard day never makes his coldness count more (CR1 Q5) |
| `excuse` (κ_ex) | learned in [0, 0.3] (default) / 0 | 0: she never reads his hard day as a reason |
| `fold` | on (default) / off (J_bid < 1/β) | off: persistence by settling only; no giving up on a present partner (CR1 Q7) |
| `return.route` | answers + his reaching (default) / answers only | answers only: [ran] she never returns once her bids have thinned |
| `sour.flatten` | off (J_bid ≥ 1.05/β, default) / on (≥ 0.8/β) | on: lasting frustration toward him can end in indifference with no fold |
| `snip.need` | A: need-free keys (default) / B: a second, need-free call stores; the spoken call is need-tilted | B doubles Claude cost; the need colours what she half-remembers while talking (R40 Q2) |
| `time.words` | his words only (default) / off | off: R2's behaviour; the mark is the only route |
| `still.face` | contingency-gated (default) | a looking, moving non-answerer gives 0 (R40 Q8 answered "yes, a still face" by default; any other setting is the operator's) |

---

## §11 Item 10: what it cannot express, and the open parts

### 11.1 Cannot express

- More than R incompatible states; temperature inside a site; echoes beyond the mask; provenance beyond 30 s.
- **A duration she has never heard**, beyond a widened tail. Promises other than durations ("I'll call", "I'm sorry") reach her only through Claude's words and his later acts.
- **Blame as a thought.** Spillover is a threshold and a scar part. She cannot hold "it was not him" while deciding to be kind anyway; that is Claude's.
- **Souring of a specific want without its row:** the gain is per row cluster, so souring takes neighbours on the same rows with it.
- **Coming back by her own decision** while he does not reach. Only the slow ρ₀ and the need's read-time push near the fold act, and the push is not stored.
- **Remembering her neediness as her act** (`acts.remembered = base` by default).
- **Directed free energies:** with (1c), the weights are approximate (G21).
- **Frustration attribution for an absent person:** only couplings pointing at zero field.
- **Contact without any movement of his that follows hers** (a partner on the phone with his camera off): γ stays 0 by design. The voice extension covers turn onsets only.

### 11.2 Open parts: go/no-go checks with decision rules (* = before the main run)

| # | Open part | Check | Decision rule |
|---|---|---|---|
| G1* | Valleys in data couplings | ≥ 3 distinct TAP states at 1.3 × fit scale in ≥ 50 % of 60-s windows; count within × 2 across 5 bootstrap fits | fail → ≥ 25 % negative σ, k = 24, refit; again → R = 1 fallback |
| G2* | Split survives training start | ≥ 2 clusters on ≥ 80 % of probes, q_EA ∈ [0.2, 0.9] after 2k steps | fail → hinge 0.3; again → R = 2 |
| G3* | PCG | residual > 10⁻² in ≤ 2 % of ticks | fail → 12 steps at starts |
| G4* | Exact zero (§5.6, all eight arms) | bitwise arms 0.0; positive controls nonzero; world-reaction size reported | any bitwise arm nonzero → close the path, no main run until 0.0; a positive control at 0 → the harness is broken, fix it before reading any pass |
| G5* | Cavity with mask off | echo leak share ≤ 0.2 after 30 min of dither in ≥ 80 % of simulated people | fail → r_Γ = 32; again → mask + IV only |
| G7 | Replicas earn their cost | mixture NLL beats R = 1 by ≥ 0.003 nats/tick, CI excluding 0 | fail → R = 2 |
| G8 | Regions are affective | CD1's five parts with time-shuffled control | the failing region is reported as non-affective |
| G11 | Months | 60 sessions as one life: BWT ≥ −0.005 nats/tick; valley count bounded; depth-scaled scar larger late than early; σ^sp clears within 3 calm weeks; g recovers when key moments become resolvable | drift → halve the adapter rate; a direction reversed → that claim is withdrawn |
| G12 | Real time | P99 ≤ 25 ms | fail → R = 4, K = 4 |
| G13 | Night resolves only the resolvable | morning Φ < evening Φ in ≥ 70 % of key moments where a lower state exists, not otherwise | fail → 20 iterations per step |
| G21 | Calibration under (1c) | ECE ≤ 0.05 | fail → ‖A‖ cap halved; again → (1c) off |
| G22 | Trust signs | matched-time share in the 30 %/45 % band; ψ_s signs stable across 5 bootstraps | unstable → ψ_s = 0 |
| G23* | Attribution and spillover are real (two-sided) | on Seamless (10 %): Φ^{p,ans} after identified cold answers exceeds matched no-answer windows by ≥ 0.1 per site, and Φ^world differs by ≤ half that; κ_sp from the regression of cold-classed answers on Φ^world at fixed ratio, CI from a person-cluster bootstrap | Φ split fails → Φ^{p} kept only as a logged coordinate; κ_sp CI covers 0 → κ_sp = 0 (`spill = accurate`) and σ^sp stays empty |
| G24 | Fold hysteresis in people | warm answers needed to restore partner-directed gaze and smile after a disengagement exceed the cold answers that preceded it, ratio ≥ 1.3, CI excluding 1 | fail → `fold` off; the giving-up region is withdrawn |
| G25 | Reachability | (13) at every switch setting and in trained boxes; simulated 200 cold days then warmth *with his reaching*: return within 60 days | fail → σ_max lowered until (13) holds |
| G26* | Contingent contact | simulated arms with trained readers: warm, calm non-answering, answer-only → D = 0 on ≥ 30 % of evenings at s_ans 0; still, looks-and-moves, fidgety → 0.0000/h; false γ > 0 in ≤ 1 % of non-contingent hours | a non-contingent arm > 0 → raise p₁ or the threshold to 10⁴; a contingent arm < 30 % → k_ct up within its box; still > 0 after that → close the path |
| G27 | Mourning gate | no decay below 0.95 for absences inside his cluster's 99th percentile; decay begins within 7 days of a non-return; announced trips with a phrase heard once: w_p ≥ 0.98 | fail → move the ramp start from log 20 to log 50 |
| G28* | Time words in MiniLM | on a phrase list (≈ 200 English time phrases, paraphrases held out), a linear probe of frozen MiniLM embeddings to log-duration reaches R² ≥ 0.6 | fail → time keys learn per phrase only (a nearest-key table); stated as weaker generalisation |
| G29 | Teaching vs souring separates | on simulated nights over trained couplings: rotation residual separates synthetic resolvable from irreducible key sets with AUC ≥ 0.8; on 60-session lives, g falls only on clusters with a persistent residual | fail → (16)'s gain branch off (g fixed); souring withdrawn, teaching kept |
| G30 | κ_ex sign | as G23, on the listener's read of the speaker's Φ̂_M^world | CI covers 0 → κ_ex = 0 |

Open beyond the checks:
- whether the bid direction's self-coupling exists in real data (G24);
- the boxes of κ_a, κ_c, ρ_sp, ρ_s, ρ_g, r_m;
- whether Φ^{p,own} falls as she learns his idiom, which would need months of one pair;
- whether (16)'s 0.6/0.3 thresholds transfer from the toy, a point G29 only partly covers.

---

## Appendix B. Numerical checks (/tmp/claude-0/u2/, numpy, fp64)

| # | Script | Check | Result |
|---|---|---|---|
| B1 | twin.py | closed-loop twins (10 days deprived vs never), 30 evenings, reactive partner answering realised acts; ratio rule; one cold per bout; need-free snippet keys with a stub Claude | s_ans 0 and 0.5: 0 of 12 stored values differ. Positive controls: realised-act stores 5 differ (max 5.02); need-tilted snippets 3 differ (max 2.53). World-reaction arm 6 differ (max 4.19). Minimum of any non-negative state 0.024 |
| B2 | twin.py | contact arms, s_ans 0 | warm, calm non-answering, answer-only: 0.60/h contact, relief 0.0178/h, D = 0 in 82 % of evening minutes; still, looks-and-moves, fidgety: 0.0000 |
| B3 | core.py A | k_ct floor for a 3-h duty cycle | 0.218/h (continuous 0.046); 148 of 180 min at D = 0 at k_ct 0.6 |
| B4 | core.py B | fold with thinning bids and unbid warmth, 5 seeds | give up days 83–110; answers-only repair never returns; with reaching, return days 161–224; 80 % and 55 % never give up; h_c 0.2671 |
| B5 | core.py C | fold arm of the twin test | free stage bitwise equal; warm start from imprint +0.938 vs −0.760 |
| B6 | core.py D | spillover and its repair | table §5.1 |
| B7 | sour.py | teaching vs souring by rotation residual (16) | residual 0.09–0.50 vs 0.70–0.90; g 1.00 vs 0.49–0.73; a stall-based rule failed to separate (0.90–1.00 both) |
| B8 | core.py F | time keys on a 14-day announced trip (synthetic embeddings) | table §5.4 |
| B9 | gates.py | training events per week under a plain routine | table §8.4 |
