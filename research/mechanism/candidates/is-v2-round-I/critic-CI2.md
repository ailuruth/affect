# Critic CI2, IS-v2 round I: In1, In2, Ix2 (ML, training on Seamless, the Mac, months of learning)

Written 2026-12-01 by critic CI2. I designed nothing and critiqued nothing earlier in this competition.

**Read:**
- round-I, round-H and round-E 00-brief.md;
- round-E pre-s7-fixes.md with its addendum (the shared answer set);
- problem-internal-state-v2.md (all decisions, the sixth, the last two sections);
- brief.md Principles; constraints.md as annotated;
- round-A 00-critic-brief.md (REPLACEMENT PROCEDURE);
- candidates.md, rounds E–G with their shared findings;
- notes/gpu-cost-and-mac-inference-2026.md; notes/meta-2025-seamless-interaction.md.

**Reviewed in full:** In1-queue.md, In2-frustration.md, Ix2-coded-face.md.

**For Ix2's parents:**
- Gn3-rate-distortion.md §0 and the Gn3 sections of critic-CG2 (with S1–S7) and critic-CG3;
- H4-face-morphogen.md §0, §1, §8–9 (and the H4 section of critic-CH1);
- Fn3 through H4's change table.

**Procedure** (sixth decision): for each design, in order:
1. strongest form;
2. objections, each with a repair (FATAL only if no repair keeps the core idea), and what it cannot express;
3. novelty;
4. cost last.

No scores and no averaging.

**Tags.** [ran] marks a numpy check I ran in /tmp/claude-0/…/scratchpad/ci2/ (in1_bond.py, in2_grad.py, ix2_modes.py), outside the repository. [mem] marks a citation from memory with no repository note.

---

## 0. My checks, in one table

| Design | What I checked | Result |
|---|---|---|
| In1 | **Can the bond's pull be identified inside one Seamless pair?** In1's constants: λ_b = 1 unit/h, Z_max = 120, μ_max = 120 units/h, pre-aged start Z₀ ~ U[0, 120], 30-min session, gamma-distributed warmth w with mean 0.05 or 0.2. I measured how far the bid-view gate g(Z) = Z/(Z + z₀) moves within the session, for z₀ = 1, 10, 60 (In1 does not state z₀). | Median within-session drop in g:<br>– z₀ = 1: **0.001** and 0.003;<br>– z₀ = 10: 0.005 and 0.026;<br>– z₀ = 60: 0.010 and 0.047.<br>Only 0–22 % of sessions move g by > 0.1. The between-session spread of g under the prior is 0.08–0.18, so it is larger than the within-session signal in almost every setting. **The latent initial deficit, not its drain, carries most of what G3 can see.** See In1 O2. |
| In2 | **Gradient reach and the cavity solve on structured frustrated couplings.**<br>– N = 256, 8 signed patterns (2 antagonistic), plus a 15 %-sparse random part.<br>– Soft TAP update with the Onsager term, settled from a pattern-biased start.<br>– At each β: mean (1 − m²); the linear response ‖∂m*/∂h‖ (χ); ‖∂F/∂h‖ = ‖m‖; residual of 3 CG steps on (D⁻¹ − J) from a cold start, with Jacobi preconditioning, and from a warm start after one tick of drift. | **β = 0.6:** paramagnet, q_EA = 0.001. **Every replica is the same state, as In2's A5b found for SK.**<br>**β = 0.9 → 3.0:** mean (1 − m²) falls 0.94 → 0.02. ‖∂m*/∂h‖/√N is 2.2 at β = 0.9, peaks at 2.6 at β = 1.2 (smallest eigenvalue of D⁻¹ − J = 0.015, near-critical), then falls to 0.54, 0.24 and **0.10** at β = 1.6, 2.2 and 3.0. ‖∂F/∂h‖/√N rises to 0.99.<br>**So in a committed valley the state barely responds to input, and the encoders learn almost only through the replica weights.**<br>Plain CG, 3 steps, cold: relative residual 0.16–1.04. Jacobi-preconditioned: 0.14–0.21 near the transition, ≤ 0.014 in deep valleys. Warm-started: 0.002–0.07. See In2 O1–O3. |
| Ix2 | **Is water-filling per Laplacian mode charged for real information?**<br>– A 1-D sheet with 64 Neumann modes.<br>– The input is a sum of 10, 20 or 52 localised "muscle" footprints (Gaussian bumps of width 0.03 or 0.08) with independent amplitudes, as a blendshape-driven displacement is.<br>– I compared the per-mode rate Σ ½ log₊(σ²_k/θ), which is what F2–F3 compute (mode-diagonal), with the rate of the whitened source at the same θ. | The source has rank 10–33 out of 64 modes. Median \|corr\| between modes is 0.10–0.79 (90th percentile 0.44–1.00). **The per-mode allocation charges 1.2–2.7× the information actually present**, worst for few, broad muscles. Exact zeros fall on modes, not on independent components, so a mode can be "unread" while its information is fully present in a correlated active mode. See Ix2 O1. |

---

## 1. Findings shared by the three (stated once)

**T1. Pre-§7 fixes and binding items: met in all three.**
- **Fixed generation settings:**
  - In1: K = 4, max_tokens 160, temperature 1.0;
  - In2: the same, plus top_p default and thinking off;
  - Ix2: K = 4, temperature 0.9, top_p 1.0, max_tokens 160.
  - All are constants.
- **Snippets:**
  - In1 always sends exactly three, filled from recent transcript lines in the first minutes.
  - In2 and Ix2 send exactly three once three eligible lived moments exist. Before that In2 sends none and Ix2 sends fewer. The count then depends on age, not state, which is the rule CG2 accepted for Gx2.
- **Fixed prompt note:** none in any of the three.
- **Shared answer set:**
  - In1 and Ix2 implement the hard innate echo mask (holds from day one) and the 30-s answer horizon.
  - In2 implements both the mask and a cavity subtraction.
- **Call timing:** all three let the call time depend on state (In1: FLOOR; In2: onset hazard; Ix2: the price ν). That is processing timing, outside the generation-settings rule, and each says so.

**T2. Exact zero leaks through her own read-back (In2 most, In1 by design, Ix2 bounded).** Critic-CH1 found this for H2 and H6 (Z1). Here:
- **In2** feeds her rendered face back as the field h_H on the **free** replicas. Readouts read m_free + δm, so δm reaches the free state one tick later and persists through the replicas' ageing. Online self-prediction then trains the fast adapter on displays the need produced, so **couplings can absorb the need** despite "losses on the free system only" (In2 O4).
- **In1** states that HURT, HOLD and REST effort persist after satiation, and its G4 holds other stations equal.
- **Ix2** names reafference and bounds it (X6's second clause, from H4 G3).

*Repair (all):* subtract an efference copy (the readout Jacobian applied to the need's own contribution) from her read-back before it enters any state or self-prediction target. Then keep the literal A/B test over a 10-minute run, not one tick.

**T3. The bond's pull is weakly identified in 30-minute pairs (In1 [ran]; In2 and Ix2 by the same arithmetic).**
- Seamless pairs span ~30 min. Bond constants are set from mouse figures at 5-day plateaus. So within a pair the deficit drains by at most a few per cent of its range unless warmth is strong.
- All three randomise or pre-age the starting deficit. Each then needs a test that separates **"a deficit that drains with his warmth"** from **"a per-session offset"**.
- *Repair:* every bond-identification check (In1 G3, In2 O7, Ix2's training item 8) should compare against the **same latent with its drain switched off** (a static per-session code of equal capacity). Its decision variable should be the within-session **slope** of bidding after warmth bursts, against matched no-burst windows.

**T4. Every special operation here is sequential at training time.** None of SERVE, RCS or FCS has a parallel scan.
- The cost note's planning rule is "lower it by 10× or more for an unfused, sequential RNN loop". All three plan a fused kernel (Triton) and price ×2–3 if it is not written. I price the unfused case as the planning figure until G0, O12 or X11 measure it.

---

## 2. In1, SERVE: the waiting-room step

### 2.1 Strongest form

If it works, In1 is the only design in which **reading uses things up**.
- Every item in her (an impression of him, a smile she wants to show, a sentence waiting to be said, a longing) has **work**, waits behind other work, is **served once** at a physical rate, or **leaves unserved** and goes somewhere by learned routing.
- Five things then follow from one piecewise-linear step (exact generalised processor sharing):
  1. what she shows is literally what her output servers are serving;
  2. what waits is what she holds;
  3. "being passed over" is an **observable event in a queue**: his service overtook her bid while he was present (B3), rather than a learned coldness score;
  4. satiation is an **empty room**, with exact zero pull and intake bounded by accrual by Little-style conservation (L7);
  5. load changes the **geometry** of the state: heavy-traffic collapse narrows a many-class backlog onto one class, giving overwhelm-as-narrowing with no parameter set for it.
- **L2 is the cleanest new-operation statement in this round:** with infinite work, no patience and no skill caps, SERVE **is** dot-product attention. So attention is a limit of the layer, not a competitor.
- **Turns as service** close the loop with Claude: the spoken draft serves the items it matches, and the rest wait, abandon to HOLD, or come back.
- **Gap I fill (ML):**
  - The drain forecast (run S2–S6 with no arrivals and read the served content) is a self-supervised target that forces the room to hold the future, the way next-token prediction forces a cache to hold the past.
  - It can be computed **for every tick of a chunk in parallel after the forward pass**: the rooms are stored, and each forecast depends only on its own room. That turns In1's most expensive loss into a batch dimension (O1).
  - With fixed priorities and no routing, GPS drain also has a closed form: sorted completion times, piecewise linear between.

### 2.2 Objections, each with a repair

**O1. Training cost hides in the drain forecast and in the per-station generator.**
- The 75 MFLOP-per-tick figure (§8.4) counts one network step.
- The drain-forecast loss asks, at every tick, for a 40-tick rollout (h ≤ 4 s) of 24 stations. If that is done inside the time loop, it multiplies the **sequential depth** by up to 40, even though its FLOPs are small.
- The arrival generator (6M, "shared over stations") is ~288 MFLOP forward per tick if its trunk runs once per station per seat. That is 4× the stated figure.
- *Repair:*
  - compute all forecasts after the chunk's forward pass, batched over time;
  - use the closed form (completion times by sort) where routing is excluded, as S2–S6 already exclude it;
  - run the generator trunk once per seat per tick, with per-station heads only.
- Price the main run at the unfused figure until G0 measures it (§2.4).

**O2. G3 (is the bond identified?) can pass for the wrong reason, and its second clause is true by construction.**
- [ran] Within a 30-min pair the bid gate g(Z) moves by a median of 0.001–0.05, while the prior's between-session spread is 0.08–0.18.
- The amortised hindsight encoder can therefore use the latent initial deficit as a **per-session offset** (how much this person bids today). It would beat "BOND removed" by ≥ 0.01 nats per tick without any drain dynamics.
- **"An inferred bid-view rate that falls after warmth in ≥ 60 % of bursts" is tautological:**
  - bid-view creation is ∝ g(r), and r falls whenever service exceeds accrual (w > 1/120 at μ_max);
  - so the model's own inferred rate falls after almost every burst, whatever the data say.
- *Repair (T3):*
  - compare against the latent-deficit model with **drain off** (static latent of the same capacity);
  - make the second clause a data test: her **observed** bidding (gaze-to-partner onsets, smile onsets) in the 60 s after warmth bursts, against matched windows without bursts, at a stated absolute effect;
  - state z₀ and choose it so that g is not saturated over the live range (z₀ ≈ Z_max/4 gives a usable slope).

**O3. Dead gradients beyond the priorities: skill caps and the underload case.**
- The soft-min surrogate (§0.7) repairs gradients **at breakpoints** under congestion. With ℓ* = ∞ (underload) the surrogate's min(u, ∞) is still u, so ∂x/∂π = 0 there as well.
- The skill cap κ = [cos − b]₊/(1 − b) is exactly zero below b, so **keys of items the server cannot serve receive no gradient**: a dead-ReLU for keys. An item mis-keyed at init stays unservable and can only abandon or merge.
- Internal stations with learned arrival work can drift to underload. The generator can shrink w′ so that everything is served at once, and the readouts can rescale y. That is the "inert ordering" failure, reached through the work rather than the capacity.
- *Repair:*
  - a leaky backward on κ (slope 0.01 below b) and on ℓ* (a soft water level from the convex dual at β = 20 even when Σu ≤ cΔ);
  - **fix the mean arrival work per station class to an innate scale** (as output work is fixed in seconds of display), learning only its distribution;
  - keep G1's share-of-congested-ticks rule, applied to internal stations separately.

**O4. G2's comparison needs the hall frozen, or the queue can be bypassed.**
- The hall (20M selective SSM) sees both seats. The arrival generator could encode the next-second answer into arrivals with one tick of work, so the queue becomes a delay line.
- The drain forecast at h ≥ 0.5 s and the h = 0 weight of 0.2 make that costly, but they do not prevent it.
- *Repair:* run G2 with the hall frozen after Stage 1 in all three arms (In1, attention limit, GRU), and report the share of arrivals with w′ < 2Δ. That keeps G2 a test of the queue.

**O5. Liveness by dithered service order is invisible when servers are idle.** The dither changes which waiting item comes out first only under congestion. On a mouth-mostly avatar most dithers are not visible.
- G12 covers the live side. *Repair:* report the share of output ticks with ≥ 2 waiting items (where the dither acts at all) on Seamless, as a Stage-0 number. If it is below 0.2, add onset jitter (as In2 and Ix2 do) as a second instrument.

**O6. Online Adam on Ψ^j needs backprop through SERVE on the Mac during conversation.**
- *Repair:* accumulate forecast errors and stored rooms, and take adapter steps at turn ends on CPU, or only at night. The per-session norm budget already bounds the step.
- (Minor) The episodic store at ~1 MB per lived hour is fine.

**O7. Go/no-go posture.**
- G0, G1, G4 and G5 are cheap, absolute and run before the main run.
- G2 and G3 need Stage 2 on 5 %, which is fine, with O2 and O4 applied.
- G6 (0.005 nats per bid), G10 (nats per tick) and G11 (ms, GB) are absolute.
- G7 is a ratio of participation ratios, which is dimensionless and acceptable.
- G13's "significantly > 0" should name an absolute effect size per Q unit.

**What In1 cannot express** (in addition to its §12):
- **Expression that is not a blend of waiting contents.** Two items on one server give a work-weighted convex blend, so a face is always a mixture of item contents, passed through the readout. That is attention's limitation at the output, kept on purpose.
- **Sub-100-ms facial dynamics** beyond reflexes. The tick is 100 ms and face targets are interpolated.
- **Wanting that is not work** (stated).
- **A satiated agent who misses him "a little"**: with exact zero, there is no residual longing other than HOLD's unfinished business.

**FATAL?** No.

### 2.3 Novelty

- **Closest earlier candidates:**
  - Gn4's relevance slots (open projections discharged by responsibility);
  - D4, B4 and Fx1's conserved held mass by origin;
  - A8's retrieval.
- **Closest ML precedents [mem]:**
  - Grefenstette et al. 2015, continuous neural stacks and queues: reading consumes strength, so items are used once;
  - mixture-of-experts capacity limits with token dropping: capacity plus balking.
- **New at the level of attention:**
  - **a capacity in seconds per second**, so reading takes time;
  - **priority-weighted exact GPS**, with attention as its infinite-work limit (L2);
  - **patience**, turning waiting into a second output stream with content;
  - **overtaking recorded as evidence** about another agent;
  - a load-dependent change of state geometry (L5).
- No neural queue I know has rate, patience, routing of the abandoned, or the attention limit.
- **Useful on its own?** Yes:
  - a streaming read layer for any agent whose outputs have physical rates (speech, gesture, robot actuators);
  - "said once" semantics for dialogue memory.

### 2.4 Cost (a note)

- **Training:**
  - Designer: 30–80 A100-h, $55–145 per run (×3 ≈ $430 unfused).
  - **Mine: 60–200 A100-h, ≈ $110–360 per run; ≤ $700 unfused.** The time loop is 600 ticks per chunk, with 24 stations, sorts and routing in forward and backward. Add the forecast and generator corrections of O1.
  - Programme with the shared extraction: **≈ $0.8–2k.**
- **M1:**
  - 5–15 ms per 100-ms tick: plausible. The SERVE allocations (24 sorts of 32) belong on CPU; the hall and generator go in MLX.
  - 0.3–0.6 GB.
  - Nights of 30–60 min.
  - **Runs on the M1: yes, with wide margin.**

---

## 3. In2, the Replica–Cavity Settle: a body built as an ageing glass

### 3.1 Strongest form

If it works, In2 holds **several incompatible, internally consistent states of her at once**, weighted by free energy. Mixed feelings then become a property of the landscape (frustrated couplings that cannot all be satisfied), not a blend.
- The mean of two replicas (A = +1, W = −1 and the reverse) is a state no replica is in. A convex mixer such as attention would return exactly that mean (A1).
- **The cavity subtraction removes her own reflection from his signal from the first day, with no learned kernel:**
  - the block reaction recovers his field on her with her influence removed to rms 10⁻⁴–10⁻³;
  - it brings the correlation with her own random variation from +0.27/+0.49 to −0.02 (A3).
- **Every other design handles echoes with masks and learned kernels.** In2 handles them with the physics of linear response, applied per channel of origin and per window, which gives the shared answer set a mechanism.
- **Ageing is a clock that is not in the weights:**
  - relaxation slows with time spent in a valley;
  - emotional inertia, "settled vs fresh", and "re-exposure moves her less" come for free;
  - temperature cycles give rejuvenation and memory.
- **Content changes who opposes whom:** J_eff = J_HH + J_HT χ_T J_TH. So a reframing sentence can relieve frustration, and draft choice by free energy is reappraisal derived, not written.
- **Needs act as linear response of the whole frustrated state** (one CG solve), exact zero by multiplication. That is the cheapest literal exact zero in the round.
- **Gap I fill (ML):**
  - O1's inverse-Ising fit on binarised reader features is not only a check. **Embedded into the low-rank part of J_HH, it is the initialisation** that puts training in the multi-valley phase from step one (O1 below).
  - The replicas are a natural **parallel-tempering ladder** for the night (O5).

### 3.2 Objections, each with a repair

**O1. Training starts in the paramagnet, where replicas carry no gradient toward valleys.**
- In2's A5b shows TAP with the Onsager term collapses to m ≈ 0 on SK couplings at every β. My check gives q_EA = 0.001 at β = 0.6 on structured couplings.
- A standard small random init of J is that regime. All R replicas then sit at the same fixed point, the mixture p(y) = Σ_a w_a p(y | m^a) has identical components, and **the gradient that would separate replicas is zero by symmetry**.
- Valleys must be created by J's low rank growing past β·λ_max(J) > 1. The mixture likelihood rewards this only once a split exists: a second-order, chicken-and-egg signal.
- The likely outcome without help is In2's own fallback (j): a cavity-corrected recurrent state with R = 1.
- *Repair (keeps the core):*
  1. **initialise** J_HH's signed low rank from O1's fitted couplings, or from Hopfield patterns of k-means centroids of the reader features, at a scale with β₀λ_max ≈ 1.5;
  2. start replicas from **different** patterns;
  3. add a **training-time hinge** keeping q_EA in [0.2, 0.9] and the number of distinct replica clusters ≥ 2 on a probe batch (a structural regulariser, not a behaviour rule);
  4. anneal the noise s from its upper bound down.
- O4 (R = 2 fallback) then tests a model that had the chance to split.

**O2. In committed valleys the state barely moves with input, so reading him and learning the encoders go almost entirely through the replica weights.**
- [ran] ‖∂m*/∂h‖/√N falls from 2.6 near the transition to 0.24 at β = 2.2 and 0.10 at β = 3.0, as (1 − m²) → 0.02. ‖∂F/∂h‖ = ‖m‖ stays ≈ 1, so gradients reach the encoders through w = softmax(−β̄F), not through m.
- This is the price of ageing, and partly intended. But:
  - (i) in a committed state his face hardly changes her H state, only which valley is on stage;
  - (ii) near β ≈ 1.2 the susceptibility nearly diverges (smallest eigenvalue 0.015), so gradients **spike at replica switches**.
- *Repair:*
  - read him through M_p's linear response at a **separate, lower β** (the mirror block is already separate: give it its own β box below the glass point);
  - clip the per-tick contribution of χ in the backward pass;
  - **implicit differentiation is not valid** here, because α_i spans 10⁻⁶–0.5 and slow units never reach a fixed point within K iterations. Use unrolled BPTT for the slow site and implicit differentiation only for the fast block with the slow site frozen.

**O3. Three CG steps do not solve the cavity system from a cold start.**
- [ran] Plain CG, 3 steps, cold: relative residual 0.16–1.04 (it worsens in deep valleys, where D⁻¹ spans orders of magnitude).
- Jacobi-preconditioned: ≤ 0.014 in deep valleys, but 0.14–0.21 near the transition.
- Warm-started after one tick: 0.002–0.07.
- Live, the warm start makes K_CG = 3 adequate. **In training (K_CG = 2), every BPTT window starts cold** unless χ is carried.
- *Repair:*
  - Jacobi preconditioning (free: the diagonal is D⁻¹ − 0);
  - carry the CG solutions across windows with the replicas (stateful TBPTT);
  - 8–10 steps at window starts;
  - O12's residual rule then applies to the training shape too.

**O4. "The free replicas never see a need" fails through her read-back, and online learning can absorb the need (T2).**
- h_H comes from her rendered face and TTS prosody, which are driven by m_free + δm. So δm enters the free state at the next tick and stays there through ageing.
- The fast adapter is trained on self-prediction of her next read-back, which contains displays the need produced. J_HH can then learn a **bid valley in the free landscape** that survives satiation.
- The literal A6 check covers one tick, not this route.
- *Repair:*
  - subtract the efference copy G·δm (the readout Jacobian applied to the imprint) from her read-back before it forms h_H **and** before it is a self-prediction target;
  - extend A6 to a 10-min A/B run after satiation, with the adapter learning on, as Ix2's X6 does.

**O5. Night wake–sleep in a glass: the negative phase does not mix, and the night objective is not the day's.**
- ΔJ ∝ ⟨mmᵀ⟩_day − ⟨mmᵀ⟩_dream with persistent free-running replicas is persistent contrastive divergence [mem: Tieleman 2008].
- In a landscape built to age, dream chains stay in the valleys they start in. The negative statistics are then biased toward those valleys, which is the known PCD instability (coupling growth, spurious modes).
- The rule is also maximum likelihood of settled states under a Boltzmann model. The day's couplings were trained by backprop on self-prediction, and the two objectives can pull apart over months.
- *Repair:*
  - run the negative phase as **replica exchange** across a β ladder, using the R replicas (the operation already has them): swaps at the Metropolis rate;
  - make the night's main objective the **same self-prediction loss** on replayed features, with the Boltzmann term as a regulariser of fixed small weight;
  - add a per-night change budget **in nats per tick on a probe set** (as In1 has), not only the Fisher anchor.

**O6. O2 is tautological at 0–1.5 s; O4 and O8 are in relative units.**
- The hard mask holds his same-channel fields at their pre-onset values for 1.5 s, so "correlation of the his-own channel with her same-channel acts at 0–1.5 s ≤ 0.05" passes whatever the cavity does.
- *Repair:* run O2 with the **mask off**, testing the cavity alone, and on lags 1.5–30 s against the jitter IV. Then keep the mask live as the day-one guarantee.
- O4 ("beats R = 1 by ≥ 2 %") and O8 ("BWT ≥ −2 %") should be in nats per tick with a person-cluster bootstrap (round-E shared finding).
- O1 and O12 are well posed, cheap and run before the main run. O1 tests a 66-site observed Ising, not the 1,024-unit hidden layer: informative as a prior and as the init (O1 above), not decisive.

**O7. R = 4 in training, R = 8 live.** The weights' softmax and the on-stage switch rates are trained at R = 4. S3 runs one epoch at R = 8, K = 6, which is the right repair. Its decision rule should say what happens if S3's held-out NLL rises: keep R = 4 live.

**What In2 cannot express** (in addition to its §12.1):
- **Being moved by him while committed.** The [ran] susceptibility falls ~25× from the transition to a deep valley. A settled agent changes valleys rather than shading within one.
- **Graded mixtures inside one valley.** Mixedness is between replicas, so it is quantised by R and by the cluster threshold.
- **Exact provenance of nonlinear reflections** (stated).
- **Anything the low-rank-plus-sparse J cannot hold** as a valley. Valleys are bounded by rank 64 plus per-person rank 16.

**FATAL?** No. The most structural objection is O1 (replicas never split). It has a repair that keeps the core: structured init, distinct replica starts, a q_EA hinge.

### 3.3 Novelty

- **Closest earlier candidates:**
  - A2 and E3 (one state descending one landscape);
  - A8 (settling over stored patterns);
  - Fn2 (simplex phase fields with nucleation).
- **Borrowed [mem]:** TAP and the Onsager reaction; adaptive TAP (Opper–Winther); replica overlaps and Parisi trees; ageing and rejuvenation phenomenology; mean-field Boltzmann learning (Peterson–Anderson); TAP-based learning of RBMs (Gabrié et al. 2015); persistent contrastive divergence.
- **New at the level of attention:**
  - **persistent replicas as simultaneous, mutually incompatible answers**, with free-energy weights, overlaps and frustration maps as outputs;
  - **the cavity (block-reaction) subtraction as a layer** that returns a partner's signal with one's own reflection removed, split by channel of origin and lag window.
- The second is, to my knowledge, new as an ML operation for interactive data. It is a structural deconfounder of "what I caused in you".
- **Useful on its own?** Yes, twice:
  - multi-hypothesis state tracking without a fixed mixture head;
  - echo-free reading of a coupled partner in any closed-loop interaction (human–robot, dialogue).

### 3.4 Cost (a note)

- **Training:**
  - Designer: 35–75 A100-h, $65–135 per run (up to ~$400).
  - The FLOP count is right for nnz-sparse J. On a GPU the 15 %-sparse J_HH runs as a dense masked GEMM (≈ 3.7× its nnz count on that block), and tf32 utilisation at these shapes is more like 10–30 TFLOP/s.
  - **Mine: 50–140 A100-h, ≈ $90–250 per run; ≤ $700 at poor fusion.** Programme ≈ $1–2.5k with the shared extraction.
- **M1:**
  - 1.3 GFLOP per tick at 15 Hz with ~230 kernels plus CG and Lanczos once a second: **8–25 ms per 67-ms tick** (mx.compile), < 0.5 GB.
  - Night 1–1.5 h (≈ 1.5 GB peak).
  - **Runs on the M1: yes.**

---

## 4. Ix2, the Coded Face (core Gn3, donor Fn3/H4)

### 4.1 Strongest form

If it works, Ix2 makes **what she can read in him and what she can show the same fact about her body**.
- **His face lands on her own face sheet,** and Gn3's water-filled code reads it in the **sheet's own spatial modes**, under a hard nat budget.
- **The distortion that decides what is worth reading is her sheet's resolvent**, so misreading a mode costs exactly as much as it would change what her body does:
  - modes her kinetics damp hard are **exactly unread**;
  - mood moves the dispersion relation and so moves what of him can move her. "Unmoved" (rate left unspent) is distinct from "too tired to look" (a small budget, all binding): check 5.
- **The codebook is made of patterns her sheet can form**, and a codeword splits only when life demanded the distinction **and** her body can hold it. Growth with fixed weights therefore grows reading and expression together:
  - a juvenile reads his face about 2.9× coarser than an adult (check 4);
  - the order of her history writes itself into the tree.
- **Gn3's repaired contract carries over:**
  - quadratic onset (finite gradient at the water line, KKT-checked);
  - a window cap on held information (closing CG3's cumulative leak);
  - a price 2θ that rises under load;
  - the echo-first answer split.
- **Gap I fill (ML):**
  - the metric is under stop-gradient. Computing it from a **slow EMA copy of the sheet** (a target network) is the natural way to make that stop-gradient a stable fixed-point iteration rather than a moving target (O2).

### 4.2 Objections, each with a repair

**O1. Water-filling per Laplacian mode charges correlated news several times over, and puts exact zeros on modes rather than on information.**
- [ran] A displacement made by 10–52 localised footprints (the reader's blendshape-driven FLAME expression is exactly that) has rank 10–33 out of 64 modes.
- Median cross-mode correlation is 0.10–0.79.
- The per-mode rate is **1.2–2.7×** the whitened rate at the same θ.
- F2 whitens only across the 4 activator species within a mode (v_{g,k,i}), not across modes. So:
  - (i) the budget is spent on redundancy, and capture is weaker than it looks;
  - (ii) a mode can be "exactly unread" while its content is fully present in a correlated active mode, so P1's exact silence is per mode, not per information;
  - (iii) the coded dimension (256 on the face) exceeds what the shared reader can supply. X14 measures per-mode noise but not rank.
- *Repair (keeps the band tree):*
  - water-fill in the eigenbasis of G^{1/2} S G^{1/2} **within each band** (block-whitened; matrices of at most 36 × 4 per band, at 1 Hz);
  - define bands' upper edges by the reader's resolvable span on Seamless static frames: drop modes whose signal does not exceed N_k;
  - X2 (metric off-block share) should be joined by the same test on the news covariance.

**O2. A stop-gradient metric of a sheet that is itself being trained is a moving target.**
- J̄, D_S and B change every step. The metric, the formable set and what reaches the mirror (x̂) then change, which changes the sheet's training inputs.
- Nothing guarantees convergence. It is a fixed-point iteration with no step-size control, like a DQN without a target network.
- *Repair:*
  - compute the metric and run Settle from an **EMA copy of the sheet** (half-life ~2,000 steps), refreshed together with the codebook;
  - monitor the per-band rate shares across refreshes;
  - stop if they oscillate by > 0.2 nats between refreshes.

**O3. Codebook events during training are rare and discontinuous.**
- At ~0.73B frames per epoch and plausible batch shapes (256 × 10-s windows), an epoch is ~11k steps. Splits "every 10,000 steps" therefore happen **about twice** in the whole code-in-loop stage. The population tree is in practice the stage-2 k-means harvest.
- Each Settle-Lloyd refresh moves every x̂ at once, a jump in the mirror's input.
- *Repair:*
  - harvest the tree once at full depth per size (as stage 2 already does);
  - train with **random truncation of the tree** (nested-dropout style) instead of live splitting;
  - blend old and new codewords over ~500 steps at each refresh;
  - keep demand-and-formability splitting for living, where it is the point.

**O4. Formability is decided near a bifurcation, in floating point, from noise seeds.**
- Check 6 is quantised and non-monotone at small sizes (2, 2, 1, 2, 11, 12 children). Live it runs on the M1 GPU at night.
- Whether two seeds "settle ≥ Δ_min apart" near onset depends on precision and seed. The tree could differ between the cloud harvest and the Mac's nights.
- *Repair:*
  - run Settle in fp32 with fixed seeds (the design already flags fp16);
  - require formability on **≥ 3 of 4 seed pairs**;
  - log the margin, so X3 counts decisions within 10 % of Δ_min as unstable.

**O5. Band-pass reading threatens the bond meter, not only the main code.**
- Check 3 gives the adult's coarsest face band 0.11 of 3 nats. A broad smile is coarse-band.
- The meter uses the base metric at H̄. If the adult sheet is band-pass, **his warmth is under-read at maturity** and intake falls with growth for a reason unrelated to him.
- X2b tests the main code only.
- *Repair:* apply X2b to the meter, and give the meter an innate per-band metric floor (a form parameter, allowed as innate) on the bands where A₀ lands.

**O6. Data.**
- The FLAME fine modes come from 52 blendshapes and 478 landmarks through a 2M regressor. Bands 29–64 may be reader noise everywhere, so **"growth into fine reading" may be unobservable in Seamless**.
- X14 measures N_k; its decision rule should cap the band set where signal is below N_k (O1's repair).
- **Chained sessions** use the 195 V00 improvised repeat pairs, the only data with the same pair across sessions. X12's 60 simulated nights reuse them heavily; state this as an overfitting risk for the individuality claim.

**O7. Did the Gn3 repairs land?**
- **CG2's:**
  - O1 (quadratic onset): landed and checked;
  - O2 (ρ = ∞ sequences): landed, but at ρ = ∞, modes with γσ² ≤ θ₀ are still exactly zero, so damped modes never train E_f through the code. That is harmless, because loss 2 trains E_f directly. State it;
  - O3 (checkpointing, coarse posteriors stored): landed;
  - O4 (G1 fairness): landed as X4 with mixed training;
  - O5 (reader): landed via H4's FLAME path;
  - O6 (tags): landed, α_n recomputed from Dec(c_n);
  - O7 (archive): landed;
  - O8 (Dirichlet tables): landed;
  - S1 (snippets), S2 (units), S4 (30 s), S6 (X0 model-free first): all landed.
- **CG3's:**
  - O1 (cumulative leak): landed as the window cap, checked;
  - O2 (price): landed;
  - O3 (echo first): landed;
  - O4 (rest = 0): landed;
  - O5 (gated inner dimensions with α = 1): landed;
  - O6 and O7: landed;
  - "steady states have no voice": answered by the sheet.

**What Ix2 cannot express** (in addition to its §10.1):
- **Information spread across correlated modes is mis-priced** (O1) until the code is whitened within bands.
- **What the reader cannot resolve:** fine-band growth is bounded by the webcam, not by her sheet.
- **Distinctions her sheet cannot form at any budget** (its central commitment). That includes a **bond read at coarse bands if the adult sheet is band-pass** (O5).

**FATAL?** No.

### 4.3 Does Ix2 beat its core parent Gn3?

**Yes, as a design, on expressiveness and goal fit, conditionally on three checks.**
- **What Ix2 gains:**
  - Gn3's metric λ was a free learned weight. Ix2's is the resolvent of her own body, so mood, size and fate change what she reads **mechanistically**. That is the brief's "reading the partner through the agent's own body" made literal twice: which modes are worth rate, and which distinctions exist.
  - Gn3's chronic-input blind spot (CG3) is closed by the sheet's strata.
  - Development is one cause for coarse reading and coarse expression.
  - Every CG2 and CG3 repair to Gn3 landed (§4.2 O7).
- **What it loses:**
  - Gn3's simplicity and price. ~6M parameters and ~$80–300 per run become the whole H4 sheet at ~$500–1,500 per run.
  - Codewords are no longer trained by gradient.
  - New risks: X2/X2b (band structure), X3 (formability) and my O1–O2.
- If X1, X2 or X3 fail, Ix2's fallback chain (j) steps back toward Gn3's contract over formable patterns, so the downside is bounded.
- **Gn3 should stay listed as the cheap fallback**, not be retired.

### 4.4 Novelty

- **Closest earlier candidates:** Gn3 (water-filled code) and H4 (growing sheet). From the donor's side, Fn3's node-to-node landing.
- **New at the level of attention:**
  - **a coding layer whose distortion metric is the resolvent of a second dynamical system**, so the reader's weighting is that system's linear response, not a parameter;
  - **a codebook constrained to that system's attractors** ("formable"), with splits gated by demand and formability together.
- That is a principled coupling of two known operations rather than a new operation from scratch. CF3's reduction of the Morphogen Step to a graph reaction–diffusion layer still applies to the donor.
- **Useful on its own?** Partly. "Perceive in the coordinates and resolution of your own actuator dynamics" applies to embodied agents generally (a robot reading human motion at the bandwidth its own body can reproduce).

### 4.5 Cost (a note)

- **Training:**
  - Designer: 120–225 H100-h, $350–900 per run, ≤ $1,800.
  - H4 prices the sheet at 25 % of bf16 peak. Reaction–diffusion on a 2,432-node mesh is mostly elementwise and sparse, and checkpointed 10-s windows cost ≈ 5 GB of reaction activations per sample. I expect 8–12 % utilisation.
  - **Mine: 200–400 H100-h, ≈ $600–1,500 per run; ≤ $3k at ×2 on the custom kernels.** Programme ≈ $1.5–4k.
- **M1:**
  - **8–20 ms per 40-ms frame** (sheet in MLX; the three FCS on CPU at 1–3 ms), ≤ 0.7 GB by day.
  - Nights 1.5–3 h on the M1 (Settle in fp32, replay with gradients through the sheet), or on a cloud GPU from uploaded features if the operator chooses (Principle 7).
  - **Runs on the M1: yes, with the least margin of the three.**

---

## 5. Single most original design: **In2, the Replica–Cavity Settle**

**Reasons:**
1. **Two genuinely new operations in one step.**
   - Several incompatible, internally consistent states held at once, with weights, overlaps and frustration as outputs (no convex mixer can do this).
   - The cavity subtraction that removes one's own reflection from a partner's signal by linear response, per channel and lag.
   - The second answers, by mechanism, a problem every other design in this competition answers with masks and learned kernels.
2. **It produces properties no other candidate has without adding parts:**
   - ageing as a clock outside the weights (inertia, "settled vs fresh", memory and rejuvenation);
   - reappraisal as frustration relief through content couplings;
   - development as replica-symmetry breaking under cooling;
   - the night as annealing that resolves only what can be resolved.
3. **From my angle its failure modes are known physics with known repairs:**
   - paramagnetic collapse: structured init and a q_EA hinge;
   - PCD bias at night: replica exchange;
   - cold CG: preconditioning and warm starts.
   - And it is cheap: about 10.5M trainable, under 0.5 GB live.

**Close second: In1, SERVE.**
- A layer with attention as its infinite-work limit, in which reading consumes, takes time, and leaves a record of what overtook what.
- It is clean, cheap and new in its rate, patience and overtaking-as-evidence parts.
- It ranks second because consumable neural queues have a precedent [mem: Grefenstette 2015], and because its bond identification (O2) is weaker than its operation.

**Ix2** is the strongest cross of the three and beats Gn3. Its novelty is in the coupling of two known operations, not in a new one.

## 6. Fatal objections

**None.** The nearest to structural, each with a repair that keeps the core:
- **In1:** G3 can pass with no drain dynamics. Repair: a drain-off control, an observed-bidding test, and a stated z₀.
- **In2:** replicas may never split, because training starts in the paramagnet. Repair: structured init from O1's fit, distinct replica starts, a q_EA hinge.
- **Ix2:** per-mode water-filling mis-prices correlated news. Repair: block-whitened water-filling within bands. Separately, the stop-gradient metric of a moving sheet; repair: an EMA target sheet.

## 7. The next deeper step, per design

- **In1:**
  - batch the drain forecast over time (closed form where routing is excluded);
  - fix mean arrival work per station class;
  - add leaky backward on κ and ℓ*;
  - rewrite G3 with a drain-off control and an observed-bidding test, and state z₀;
  - run G0/G1 plus the share of ticks where the dither can act, before Stage 2.
- **In2:**
  - run O1 now on released features, and **use its J as the init**;
  - add the q_EA hinge and distinct replica starts;
  - Jacobi-PCG with carried warm starts in training;
  - efference-copy subtraction on the read-back, and a 10-min A/B exact-zero test with learning on;
  - replica-exchange night; O2 with the mask off; O4 and O8 in nats.
- **Ix2:**
  - block-whitened water-filling within bands, with bands capped at the reader's resolvable span (measure rank and N_k on Seamless static frames first);
  - EMA target sheet for metric and Settle;
  - tree truncation instead of live splits in training;
  - formability on ≥ 3 of 4 seed pairs in fp32;
  - X2b applied to the meter with an innate band floor.

## 8. Revised costs (information only; not averaged, not used to drop)

| | Designer, per run | Mine, per run | Programme (mine) | M1 live (mine) | Night (mine) |
|---|---|---|---|---|---|
| In1 | $55–145 (≤ $430) | **$110–360, ≤ $700** (sequential 600-tick loop; forecast and generator corrections) | $0.8–2k | 5–15 ms per 100-ms tick, 0.3–0.6 GB: yes | 30–60 min |
| In2 | $65–135 (≤ ~$400) | **$90–250, ≤ $700** (dense-masked J, 10–30 TFLOP/s tf32) | $1–2.5k | 8–25 ms per 67-ms tick, < 0.5 GB: yes | 1–1.5 h, ~1.5 GB peak |
| Ix2 | $350–900 (≤ $1,800) | **$600–1,500, ≤ $3k** (sheet at 8–12 % utilisation; checkpoint recompute) | $1.5–4k | 8–20 ms per 40-ms frame, ≤ 0.7 GB: yes, least margin | 1.5–3 h on the M1, or cloud |

All three need the one shared MediaPipe extraction over all Seamless video ($300–800, once, any design); Ix2 adds the FLAME fit ($30–60). All three fit the ≈ 3 GB state budget. The binding constraint on the Mac is GPU and CPU time beside the face tracker, STT and VAP, not memory.
