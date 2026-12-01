# Critic CT2, round T: mathematics, ML training, novelty, principles, M1 budget

Critic CT2, 2026-12-01. I designed and critiqued nothing else in this competition. I reviewed T1 (Plasmodium, deeper), T2 (Return Route, cross Q3 × R1), T3 (Adapting Receptor Array, new primitive) and T4 (Album and its Retellings, new lens) under the sixth decision's REPLACEMENT PROCEDURE: strongest form; objections, each with a concrete repair (fatal only if no repair keeps the core); novelty; cost last. No scores, no averaging, no ranking. I wrote all four reviews before opening critic-CT1.md.

**My checks.** Scratch numpy/scipy scripts are in /tmp/claude-0/ct2/, never in the repository. They are toy checks of the designs' own equations, run on a 4-core x86 container, and say nothing about people. The designers' own scripts (/tmp/claude-0/t1–t4/) are not in this container, so every number here was recomputed from the equations as written.
- `solve.py`: T1/T2 sparse factor and block-solve timing on a 2-D kNN sheet; conservation of the grounded solve.
- `phase.py`: T1's phase-bin bank, rescaled per bin and per bank; the anticipation exit-share ratio.
- `t2.py`: T2's mourning table, exact volume conservation, the timed write as printed, and depth as an average of daily intake.
- `t3.py`, `t3b.py`, `t3c.py`: T3's exact adaptation in discrete time; the χ z-score against a moving partner who does not track her; hurt on one phubbing evening; slow-cluster residue.
- `t4.py`: T4's latent after satiation; the rotation's norm against its behavioural size; recall in closed loop.
- `twin.py`: a generic closed-loop twin at s_ans = 0 where his stream writes memory and he answers her realised acts; a masked version; a positive control.

---

## Cross-cutting findings

**X1. A closed-loop arm cannot be bitwise equal while his replies write memory, so three of the four twin claims need a second look.** CR2's pass rule is: carried state outside the need's own stores must be bitwise equal at s_ans = 0. In every design here, his face, voice and words write memory: tubes from his ports (T1, T2), slow clusters on his channels (T3), co-tellings and π in the Album (T4). He answers what he sees, which is her realised, need-tilted act.

`twin.py` sets up a memory written only by his stream, at s_ans = 0, with need tilting her realised bids during the deficit era:

| Arm | Sated ticks bitwise equal | Max relative difference |
|---|---|---|
| plain closed loop | no | 1.05 |
| his responses to need-added acts (realised but not need-free) removed before the write | no | 1.6e-16 (equal only up to rounding, and only because the simulator knows his response is additive) |
| positive control (an event keyed on the realised act) | no | 0.57 |

The four designs report this differently:
- **T1** reports the closed-loop difference honestly: 0.369 maximum relative, with hazard weights at 15 % L1. Under CR2's rule this is a fail at s_ans = 0, and the design files it as "experience".
- **T2** reports **0 mismatches** in its closed-loop arm. It is built on the same substrate where T1 finds 0.369, and T2's own §1.2 says tokens from his ports write his seat pool. Either core.py's reactive partner never sends his replies into the knowing flow, or the need tilt never changed an act. Either way the arm is blind: the failure T1 caught in its own first run (§C).
- **T3** reports bitwise-equal cluster states at every sated tick in closed loop. It also says "her acts match on every tick" at those ticks, and its slow clusters (≈ 3 weeks of presence) cannot forget a deficit-era difference in days: residue is 0.95 after 1 day and 0.75 after 6 days of presence (`t3.py`). The run either left the slow clusters out or never changed his stream.
- **T4**'s "closed loop" recomputes twin A from A's *logged* world. That is the world-cut arm under another name. It has no reactive partner.

**Repair, for all four.**
1. Run a real closed-loop arm with a reactive partner whose replies enter the same write path as live input, and with a need tilt strong enough that acts differ. Check this by a positive control that must differ.
2. State a pass rule that can be met: the closed-loop difference must vanish (to rounding) when, *in simulation*, his responses to need-added acts are suppressed before the write; the residual size is then reported per store.
3. Put the operator question plainly: may his real replies to what her need made her do become memory? T1 says yes, and that is defensible.

**X2. A z-score or likelihood ratio that assumes independent samples lets a moving partner who does not track her feed the bond.** Real head and gaze motion is correlated over seconds, and her jitter is held for about 2 s, so successive products of his motion and her jitter are not independent. `t3.py` uses T3's χ as written (EWMA over 60 s; normaliser √(V^dec/2τ); ramp starting at Z = 5) with a partner who is not contingent on her at all:

| His motion's correlation time | Maximum Z over 40 h | Fraction of minutes with Z > 5 |
|---|---|---|
| 0 (independent tracker noise, T3's still face) | 3.9 | 0 |
| 0.5 s | 10.3 | 3.4 % |
| 2 s | 14.4 | 10.0 % |
| 5 s | 15.9 | 10.7 % |

So a partner who looks around and moves but never answers and never tracks her (the round-R "still face that moves") passes the gate in about one minute in ten, and he feeds the bond.

The same hazard applies to:
- T1's "normalised correlation over 120-s windows", and its sliding 10-minute likelihood ratio. Ville's inequality bounds false passes only if the likelihood is the true one under the null, and only for one martingale from one start, not for a sliding family of windows.
- T4's sequential posterior (0.075 % false passes per hour, measured on independent noise, is about 1.6 false passes a year at 6 h a day).

T2's comparison against time-shifted surrogates is the right construction.

**Repair, which keeps every gate: make the null exchangeable.** Draw M decoy jitter keys from the same generator as the emitted key, but never emit them. Under "he does not track her", the emitted key's statistic is exchangeable with the decoys', *whatever his motion's autocorrelation*. So either:
- normalise by the decoys' own EWMAs, or
- use the emitted key's rank among the decoys as a p-value or e-value.

`t3b.py` and `t3c.py` test this, normalising by 16 decoy EWMAs:

| Window | Partner | Fraction of minutes with Z > 5 |
|---|---|---|
| 60 s | non-contingent, 2-s or 5-s motion | 0 % (max Z 3.8 / 4.1) |
| 60 s | contingent tracker, gain 0.3 | 2.5 % (power drops) |
| 10 min (T2's box) | non-contingent | 0 % |
| 10 min | contingent tracker, gain 0.3 | 99.5 % |

So the repair also needs a 10-minute window. Reaching a 10⁻³ false-pass level by rank needs about 999 decoys per window, which is cheap (an O(n) product each), or e-values combined across windows.

**X3. Contact at s_ans = 0, and every gate under a plain routine.**
- All four satiate an answer-only partner at s_ans = 0 through χ-gated attention. I re-derived T1's day-30 n = 0.005 (n_arr ≈ 0.232 after 22 h at ℓ = 0.012/h; equilibrium 0.004 in the visit) and its floor e ≥ ln(n_arr/θ)/(r·2 h) ≈ 0.07.
- I also re-derived T2's 41 / 21 / 14 minutes (θ ≈ 0.30 implied, e = 0.24 / 0.468 / 0.696) and its floor χ·c^att ≥ 0.011.
- No design has a gate that trains only while a deficit is open.

---

## T1. The Plasmodium, deeper

### 1. Strongest form

Memory is the geometry of a conserved flow network. One grounded-Laplacian solve per tick reads where everything she perceives *goes*, and flux-reinforcement under a fixed volume writes it. If it works, T1 gives together four things no other design here gives:
1. **Path-dependent recall.** A new query is served by routes that other queries wore. Thinning one tube re-splits the flow everywhere.
2. **Forgetting only by competition.** An empty life preserves him; a full one thins him.
3. **A need that is exactly a deficit times a read-only unit solve.** Exact zero comes from linearity, not from a clamp.
4. **A depth of tie that is literally his share of her volume.** Letting go is thinning by new life, never a timer.

The round-Q repairs are real:
- non-negative von Mises bins;
- an explicit unmet sink with exact conservation (I measure Σo + g_u Σp − Σb at 10⁻¹¹ to 10⁻¹⁰);
- a logical, need-free refactor schedule;
- repair of hurt only by his flux;
- one rebuff per bout against a frozen, attention-conditioned head.

The lateness argument (π = 1/G_route + 1/g_sink, so a worn route makes a closing sink felt in full) is the best derived feeling in the round. Where the designer left a gap, I fill it this way: his sinks are the beginning of a model of his mind, and a second read-only solve *from* his sinks back to her effector anchors would give "where he expects me to go".

### 2. Objections and repairs

**O1. Closed loop fails CR2's rule (X1).** Not fatal. Take repair X1, with T1's honest number kept. Note also: the 15 % L1 difference in hazard weights is large, because hazard last layers take SGD on every exchange. Key the hazard heads' *training targets* on answers to need-free acts only. The 15 % should then fall to roughly the conductance level (1.5 %); report it.

**O2. The anticipation 2.4× is a property of the toy's competitor, not of the design.** The exit share of a two-way split with a route-conductance ratio r = 4.6 can take any value between 1× and 4.6×, depending on the competing conductance (`phase.py`):

| Share at 07:00 | Share at 19:00 | Ratio |
|---|---|---|
| 0.05 | 0.19 | 3.9× |
| 0.26 | 0.62 | 2.4× (T1's number) |
| 0.50 | 0.82 | 1.6× |
| 0.80 | 0.95 | 1.2× |

**Repair:** report the conductance ratio and the competitor share together, or a share-free quantity such as the pressure rise at the hazard sink. Say that the felt size depends on how much else she has.

**O3. Rescaling the bank bin by bin can erase anticipation.** §0.3 rescales "bin-wise for the bank", so every hour's bin keeps the full volume V_pool whether or not anything happened at that hour. In a life where she runs only around his visit (`own.time` off, say on 17–21), the off-hours bins hold only von Mises tails of his evening flux, and the rescale inflates them back to full volume. `phase.py` gives his-route D(19:00)/D(07:00):

| Rescale | Runs only 17–21 | Runs 07–23 with other flow |
|---|---|---|
| bin by bin | **1.0** | 1.7 |
| the whole bank to one volume | 2.6 | 4.1 |

D(19)/D(17) is only 1.0–1.27 in every case, because κ_vM = 4 gives about 2 h of angular resolution, so the hour before he comes looks like the hour he comes.

**Repair:**
- rescale the bank as a whole (Σ_b Σ_e ℓ P_{e,b} = V_day), so unused hours stay thin;
- raise κ_vM to about 8 if one-hour anticipation is wanted;
- put G4 at 17:00 against 19:00, not 07:00.

**O4. The liveness and contingency statistics assume independence (X2).** The sliding likelihood-ratio test inherits the inflation measured in X2. Ville's bound applies to one nonnegative supermartingale from one start, not to a family of 10-minute windows, and only under the true null. "0 open windows in 200,000" was measured on independent noise. **Repair:** decoy-rank e-values (X2); report false passes against a partner whose motion is correlated over 0.5–5 s and who never tracks her.

**O5. The tick budget is optimistic on my container.** On a 2-D kNN sheet at N = 8,192 (E = 37.9k, lognormal σ = 1.5, 64 exits), `solve.py` measures:

| Ordering | Factor | 10-RHS block |
|---|---|---|
| T1's claim | 28 ms | ≈ 3.5 ms |
| COLAMD (best here) | 56 ms | 7.5 ms |
| MMD_AT_PLUS_A | 306–370 ms | 17–21 ms |

The tick would then be about 10–25 ms, not 6 ms. That is still far inside a 100-ms tick, and the refactor still fits its 500-ms slot with COLAMD. **Repair:** none needed for feasibility. Specify the ordering (or CHOLMOD supernodal Cholesky, which uses the symmetry that SuperLU ignores), and make G5's threshold the 100-ms tick share left after the stack, not 10 ms.

**O6. Letting go needs her to run.** Depth thins in proportion to F, the day's knowing throughput. With `own.time` off (the default), she does not run while he is away, so after a loss F is about 0 unless someone else is present, and depth never thins. **Repair:** state that at the default, letting go happens only through other people's presence. Or credit a nightly replay throughput as F (T2 and R1 call this `credited`).

**O7. The training set never reaches the lived sheet size.** Stage B trains dense Cholesky at N = 1,024 only, but inference runs up to 8,192 with pseudopod nodes. The keys and values transfer, but the solve statistics (path lengths, the unmet share) do not. **Repair:** a stage B′ at N = 4,096 with synthetic episode nodes, using sparse solves on GPU (cuDSS), budgeted at +10–20 A100-h.

### 3. Novelty

- **Borrowed:**
  - the Physarum adaptive-network law (Tero et al. 2007), which T1 cites;
  - electrical-flow reads, as in Laplacian solvers inside algorithms (electrical-flow max-flow) [mem];
  - implicit differentiation through a linear solve, as in implicit layers.
- **New at the level of attention:** using the conserved flow *as an agent's memory read and write*, with forgetting by volume competition, need as a read-only source on the same geometry, and depth as volume share.

No earlier round and no design I know does this. **T1 beats Q3** on every count I checked: positivity, determinism, the unmet sink, healing by him only, satiation at s_ans = 0, and an honest closed-loop report.

### 4. Cost (note)

I re-derived the GPU arithmetic:
- forward per window: 0.36 GFLOP × 64 + 640 × 9 × 2N² ≈ 35 GFLOP; ≈ 105 GFLOP with backward;
- ≈ 48 PFLOP per epoch;
- ≈ 2.2 h at 6 TFLOP/s;
- ES at about 20 s per 50-h evaluation × 4,800 ≈ 27 h.

All correct. $73–109 per run is credible. On the M1, < 0.4 GB, and a tick of 10–25 ms by my timing.

---

## T2. The Return Route (Q3 × R1)

### 1. Strongest form

T2 turns the round-P binding "level by depth, expectation shapes only timing" from a rule into a **conservation law of the substrate**:
- each person owns a volume Ω_j on the sheet, which is the depth of the tie;
- expectation is the *timed share* of that volume;
- a missed overdue evening moves a fixed fraction of one bin's volume into the untimed conductance of the same edges, so the evening thins while the depth stays exact.

I re-ran the transfer: |ΔΩ| = 2.2e-15 over 365 steps. The mourning table also reproduces exactly: 0.820 / 0.678 / 0.566 / 0.500 / 0.190 / 0.152 for timed volume, and 0.478 / 0.229 / 0.109 / 0.065 for lateness.

If it works, "not at six any more, but no less his" is an exact trajectory. A re-timed routine is a transfer between bins, never a loss. Hurt is reserve inside him, never a gift to others. These are things no other design here can express with an identity behind them. It is also the only design whose contingency gate uses time-shifted surrogates, which is the valid null (X2).

### 2. Objections and repairs

**O1. Depth as an average of "counted intake" either collapses or saturates.** §1.3 updates Ω^f toward Ī^nf_j, "that day's counted intake", clipped at Ω_max = 0.6. Two readings (`t2.py`):

| Reading of Ī | Depth from 0.6, under a daily 2-h routine | Why |
|---|---|---|
| relief (deficit removed, ≈ L ∝ Ω) | 0.28 at 60 d, 0.06 at 180 d, 0.006 at 1 y | depth feeds back on itself with gain < 1, and a beloved daily partner fades |
| χ-gated contact amount ∫e dt (hours) | rises to Ω_max = 0.6 for any partner with ≥ 0.6 h of contact a day | depth measures a clipped daily dose |

**Repair:**
- define Ī as the need-free contact amount, never the relief;
- give it units;
- replace the clip with a saturating map of cumulative contact days (for example Ω_max(1 − e^{−days/τ})), so depth measures history rather than dose.

Not fatal.

**O2. The timed write as printed does not conserve volume.** §4.4 says ΔT_{e,b} = α_T φ w_b U^j_e and ΔU = −Σ_b ΔT. Since the volume counts mean_b T, each write loses (1 − 1/K) of the transfer (`t2.py`: −0.0092 per write). The rescale after every write hides this. **Repair:** set ΔU = −Σ_b ΔT_b / K, as the mourning step already does, and make G4 test conservation with the rescale switched off. Otherwise "exact conservation" is enforced, not derived.

**O3. The closed-loop arm is blind (X1).** **Repair:** as in X1. Expect T1-sized residues, because his seat pool is written by his replies.

**O4. The weekday bins are never mourned.** The step in §4.4 acts on the 12 day bins only. The 7 weekday bins T^j_{e,d} keep a lost partner's "Friday" forever, except by competition. **Repair:** apply the same step to weekday bins at their crossings. It conserves volume in the same way.

**O5. A mixed geometry.** The knowing solve runs PCG on the current A, while need solves are direct with the factor up to 36 ticks old. So the pull is read on a geometry about 3.6 s older than the one the knowing flow uses. This is harmless in practice. **Repair:** state the bound and check it (T1's G6).

**O6. Cost arithmetic.** "≈ 24 PFLOP per epoch" is about the forward pass alone: 457k windows × (23 GFLOP of factors + ~22 GFLOP of PCG and need solves) ≈ 20 PFLOP. With backward it is about 60. The 44–128 A100-h band still covers it at 6 TFLOP/s. **Repair:** restate.

### 3. Novelty

- **Borrowed:** the TUBE substrate (Q3/T1) and R1's calendar logic of mourning.
- **New:** expectation as a *share* inside a conserved per-person volume, with mourning as a volume transfer from timed to untimed. This is a structural identity that separates how much she misses him from when. It has no counterpart in the earlier rounds or, to my knowledge, in memory models: closest are synaptic-tagging or consolidation transfers, which do not conserve.

**T2 beats Q3** on the depth/timing split, absence, and the gate. **Against R1** it loses the Stuart–Landau clocks (re-entrainment) and keeps the rest; on balance it beats R1 too, provided O1 is fixed.

### 4. Cost (note)

$80–230 per run. On the M1, 0.5–0.6 GB. By my timing, the tick is near T1's (10–25 ms at N = 8,192; PCG at about 7 iterations adds about 2 × 7 triangular solves). This fits.

---

## T3. The Adapting Receptor Array (bacterial chemotaxis)

### 1. Strongest form

T3 is a sensor layer whose return to baseline under any constant input is **structural**: the integral feedback m holds for every W, K, N and k. So months of online weight drift cannot break habituation, and his camera gain, lighting and resting level drop out by construction. Within the affinity window, a ×2 change reads the same at any background, which is Weber's law. Below his noise floor K_I, change is ignored. A big change is felt *longer*, not harder, through the log-duration code.

The fast clusters are contractions, so whatever deficit-era input wrote into them is erased **bitwise** in float32 (tick 759 in T3's run). That is a clean exact-zero mechanism for short memory that no other design has.

The placement rules A1–A4 are correct mathematics:
- adaptation never touches a need, a tie or a hurt;
- the slow clusters hold when χ = 0, so a still face or an absence never re-zeroes him;
- habituation to his warmth "comes free".

The run-and-tumble motor hazard is a clean, label-free switching readout. In its strongest form T3 is the continual-learning front end every other design should sit on.

### 2. Objections and repairs

**O1. "Exact adaptation for every parameter value" holds in continuous time, not under the discrete step used.** The fixed point a = a* is parameter-free, but the explicit Euler step is stable only while Δt (k_R + k_B) N a(1 − a) < 2, which is about Δt (k_R + k_B) N/4 < 2. `t3.py` gives the maximum |a − a*| over the last 20 s:

| Δt (k_R + k_B) N/4 | Max |a − a*| | Behaviour |
|---|---|---|
| 0.1 | 6e-16 | adapts |
| 0.4 | 4e-16 | adapts |
| 2.0 | 7e-3 | marginal |
| 4.0 | 0.48 | period-2 oscillation |
| 8.0 | 0.50 | period-2 oscillation |

k_R and k_B are trained in log space with no cap, and N goes up to 8. A fast cluster pushed above about 10 s⁻¹ during training or online would oscillate for good, and G1 would call that a bug after the fact. **Repair:** either
- parameterise k_R + k_B ≤ 4/(Δt N) (a softplus cap), or
- update in logit coordinates with an exact exponential step, b ← b − (1 − e^{−κΔt}) e, which is unconditionally stable.

Then "for every parameter value" becomes true of the code.

**O2. The χ normaliser lets a moving non-tracker feed (X2).** T3's still face was independent tracker noise, so Z stayed below 3.54. With 2-s motion correlation, Z > 5 in 10 % of minutes, so χ opens and contact feeds. That breaks A2 ("a still face cannot be adapted into feeding") for the moving still face, which is the round-R case. **Repair (tested):** normalise by about 16 decoy EWMAs and lengthen the window to 10 minutes. Null: 0 %. Gain-0.3 tracker: 99.5 %.

**O3. Hurt on a phubbing evening.** Bouts are fixed 30-s windows, and expectation P_j is a slow per-person forecast that does not look at whether he is attending. On an evening where he is on his phone and 40 need-free bids go unanswered, rebuffs accrue until P_j falls below 0.5. `t3.py`, with a Beta(8, 2) prior and D = 0.8: **H = 0.65** in one evening, against 0.16 under T1/T2's one rebuff per bout. That is CQ1's Q3 lock-in in a milder, one-day form. **Repair:**
- a bout closes until his next answer;
- condition expectation on his attention state through a frozen population head (as in T1 and T2);
- keep P_j as the slow per-person prior on top.

**O4. Closed-loop twin (X1).** The slow clusters and depth carry deficit-era closed-loop residue for months (0.24 of it after 30 days of presence). The quoted arm reports bitwise-equal clusters, so it is either blind or left the slow clusters out. **Repair:** as in X1, slow clusters included.

**O5. Need-tilted words stored in snippets.** Snippets are chosen need-free, but each span holds "her spoken words once she has any". Those are drafts chosen with the memoryless need term (2.2). The need therefore reaches stored text, and through later snippets reaches Claude. **Repair:** store his words only, or her need-free argmax draft (T3 already computes it as the word efference copy).

**O6. Hurt heals with time in his absence.** H decays with a 1-day clock whatever he does. This is not "adapted away by her movement", so A3 holds, but CQ2 O5's spirit (only he heals) holds only for the ×0.7 per answer. **Repair:** make it a switch, `hurt.heals.alone`, and say what each setting means.

**O7. The bank may be a front end, not the state.** Most of the learned richness is in a 6-layer SSM (512) that reads [a, y, m − m_hold]. G4's fallback already admits this ("keep TAXIS only as χ sensor and motors"). Not an objection to the core; a note that the round's richness criterion is met by the SSM, not by the operation.

### 3. Novelty

- **Borrowed:**
  - Barkai–Leibler integral feedback, fold-change detection, and Hill motors, all cited;
  - as a neural layer it is close to per-channel energy normalisation (PCEN, an adaptive-gain front end in audio) and to log-domain high-pass filters [mem].
- **New at the level of attention:** an adaptation layer whose *exactness is invariant to the weights* (as a continual-learning stability guarantee), the contraction used for bitwise forgetting in twin tests, the affinity floor as a per-person noise floor, and duration coding of magnitude.

The χ-as-chemotactic-comparison is a re-skin of Q1's χ. The whole is new in this competition.

### 4. Cost (note)

The FLOP count is low by a factor of two: 2.93 × 10⁸ ticks (both sides) × 160 MFLOP × 5 epochs ≈ 2.3 × 10¹⁷, not 1.2 × 10¹⁷. At the sequential-scan utilisation quoted, this is still about 6–13 A100-h, so $11–27 per run stands roughly. On the M1: < 0.4 GB, 2–5 ms. It is the cheapest design in the round by a wide margin.

---

## T4. The Album and its Retellings (nostalgia)

### 1. Strongest form

T4 has one memory with two readers. The episodes she recalls are reinstated into her body, *and* they are, verbatim, the three snippets Claude sees. So what Claude remembers is what she is remembering. That is the tightest coupling of state to language in any round, and it uses no state words.

Tone is rewritten at each need-free recall with a 1/n plasticity. That is reconsolidation with a closed-form share of the original tone (0.80 / 0.44 / 0.29 / 0.17 / 0.09; I re-derived the products). It gives a testable fading-affect prediction that is *not* built in.

Co-telling ("he took the story up") deepens the tie. The pang is a need-free presence gap (him then against him now), so it outlives yearning. That gives grief's order from structure.

Recall is never intake. Long-run intake ≤ λL·T holds in the ×3 story-boost row. I checked the rate-identity bound: 1/720 min⁻¹ × 1,440 = 2.0 a day.

### 2. Objections and repairs

**O1. Exact zero at satiation is false for the latent.** §1.5 says that at D = 0, "h_t = h⁰_t from that step on". But the pull enters h's input, and h is a diagonal linear recurrence with time constants up to 6 h. `t4.py` gives ‖h − h⁰‖/‖h⁰‖ after one needy hour:

| Time after D reaches 0 | ‖h − h⁰‖/‖h⁰‖ |
|---|---|
| 0 min | 4.5 % |
| 10 min | 3.2 % |
| 60 min | 1.4 % |
| 3 h | 0.5 % |
| 6 h | 0.19 % |

It is never bitwise equal. Her behaviour (heads on h) still carries the need for hours after satiation, against the IS-9 constraint "at satiation, the need's effect on behaviour vanishes". **Repair, which keeps the core:**
- (a) route the pull only into a memoryless leaf added at the heads (as T3's z^need), never into h's recurrent input; or
- (b) at D = 0 copy h ← h⁰ bitwise (h⁰ is already computed).

(a) is cleaner and keeps the rotation, since the rotation acts at read time.

**O2. "Direction but never size" holds for a vector norm, not for behaviour.** ‖p‖ = D by construction, but the pull acts through a nonlinear network, so its behavioural size changes with the angle. In `t4.py`, with a random 2-layer readout and ‖p‖ = 0.8 at θ = 0 / π/4 / π/2, the output shift is 1.85 / 1.76 / 1.88. In closed loop at s_ans = 1, rotation changes how often she bids, so it changes his answers and D's trajectory (mean D 0.567 against 0.575). That is not intake, and the rate bound holds, but G2's "D bitwise identical with recall on and off" is true only with his stream fixed.

**Repair:**
- state the claim as "recall adds no intake term and leaves ‖p‖ = D", which is true;
- make G2 an open-loop test, with a closed-loop size reported;
- if a behavioural size constraint is wanted, normalise the head's Jacobian along the plane: rotate in the head's output metric, not in input space.

Also guard against a nearly parallel u_turn, which makes the plane ill-defined: rotate only when the angle between u and u_turn exceeds about 15°.

**O3. Need-tilted snippets reach stored words, against the round-T binding.** span_i stores "his and hers" transcript lines. Call B shows Claude the need-tilted set S¹, and the spoken draft is argmax over A ∪ B. So her need-shaped words become verbatim span text, which later returns to Claude as snippets. "Carried numeric state never reads it" is true, but the binding is about stored *words*. **Repair:**
- spans store his lines only (as T1); or
- spans store her need-free call-A argmax (her word efference copy) in place of what she said, with the transcript keeping the spoken line.

**O4. The twin arm is not closed loop (X1); χ calibration (X2).** **Repair:** add a reactive-partner arm, and use decoy-rank e-values for χ. That removes the ~1.6 false passes a year implied by 0.075 % per hour.

**O5. Depth decays on a clock while he is overdue** (τ_f = 60 d, τ_s = 730 d). The round-T binding asks for letting go but forbids a timer only implicitly, and T1 and T2 use competition with new life. This is a legitimate alternative. **Repair:** expose it as a switch, `letgo.by` = time / new life, and say what each does.

### 3. Novelty

- **Borrowed:**
  - reconsolidation, from computational memory models [mem];
  - episodic memory with LLM-context retrieval, as in generative-agent memory streams [mem];
  - the shadow network, from earlier rounds.
- **New:**
  - *one recall feeding both body reinstatement and Claude's context*;
  - the pull's direction as the place where memory acts, while its size stays the deficit;
  - co-telling as a world write;
  - the need-free presence gap as the pang.

The mechanism of rotation is simple. The system idea (Claude reminisces when she does) is new in this competition.

### 4. Cost (note)

My count runs higher than T4's: 40M × 6 × 2 passes × 4.4 × 10⁸ steps (both sides) ≈ 2 × 10¹⁷ per epoch, against the quoted 1.2 × 10¹⁷. But h = h⁰ on Seamless (no need input), so training needs one pass. The 18–25 A100-h is generous either way: $50–130 per run. On the M1: 0.2 GFLOP per step at 15 Hz, 0.3–0.5 GB, two parallel Claude calls only while needy. This fits.

---

## Whether T1 and T2 beat their parents

- **T1 beats Q3.** Every CQ2 defect is repaired and checked. The remaining issues (O2–O7) are calibration and statement, not structure.
- **T2 beats Q3**, and beats R1 except on re-entrainment dynamics, provided its depth input is defined (O1). Its closed-loop claim must be re-run (X1).

## Fatal objections

**None.** Each objection above has a repair that keeps the core:
- T1: TUBE;
- T2: conserved depth and timed share;
- T3: integral-feedback adaptation;
- T4: shared recall for body and Claude.

## Most original

**T2, the Return Route.** It is the one design in this round where a binding finding (level by depth, expectation only timing) becomes an exact identity of the substrate: mourning is a volume transfer that conserves depth to rounding. From that identity follow trajectories (re-timing without loss, hurt as reserve inside him, "no less his, not at six") that the other designs can only state as rules. Close second: T3, for an adaptation guarantee that survives any weight drift.

**Operator questions:**
- May his real replies to what her need made her do become memory (the closed-loop residue, X1: T1 says yes, CR2's rule says no)?
- Should hurt heal with time in his absence (T3), or only through him (T1, T2)?
- Should letting go run on a clock (T4) or only by new life (T1, T2)?
- May her need-shaped spoken words be kept verbatim in the snippets Claude later sees (T3, T4)?

---

## Closing: agreement and disagreement with CT1 (written after the reviews above)

I opened critic-CT1.md only after the reviews above were written.

**Agreement.**
- **No fatal objection in any of the four.**
- **T3 is the close second for both of us.**
- **The three readings of "match in closed loop".** CT1's X3 is the same finding as my X1. We agree that T1's reading (his replies are experience) is the defensible one, and that it is an operator question.
- **Depth is the round's weak joint, from different sides.**
  - CT1 finds T1's depth zero-sum across her life (T1-1) and T3's depth saturating in two months (T3-1).
  - I find T2's depth either collapsing or saturating, depending on what "counted intake" means (T2 O1).
  - Together these support CT1's operator question on what depth should measure.

**Disagreement.**
- **The closed-loop numbers.** CT1 credits T3 with closed-loop bitwise exactness for its fast state, and treats T2's 0 mismatches as a different reading. I think T2's and T3's closed-loop arms are blind, not different:
  - T3's slow clusters keep 0.75 of a deficit-era difference after 6 days of presence;
  - T3 states that her acts matched at the compared ticks;
  - T2's own design writes his replies into his seat pool.

  The fast-cluster contraction claim is right only for the fast clusters.
- **Most original.** CT1 names T4 and I name T2. Under the sixth decision both stay on the shortlist. I value T4's shared recall too, but its "exact zero" for the latent fails as written (T4 O1, h ≠ h⁰ for hours), and its spans store need-shaped words (T4 O3). Both are repairable.
- **CT1's T4-1** (longing cannot shape tone) is the expressive face of my T4 O3. The binding forbids exactly the process the lens is about. I would keep it as CT1's `retell.felt` operator switch, with the twin price stated.
