# Critic CI3, round I: mathematics of the operations, numerical checks, novelty and principles

**Critic CI3.** Written 2026-12-01. I designed nothing and critiqued nothing in this competition before this file.

**Reviews:** In1 (queue), In2 (frustration), In3 (continuing bonds; lighter: core equations and Principle-6 claims only), Ix1 (play dyad), Ix2 (coded face), Ix3 (held contagion).

**Procedure:** the sixth decision's replacement procedure (round-A/00-critic-brief.md), in this order for each design:
1. strongest form;
2. objections, each with at least one repair; FATAL only if no repair keeps the core idea;
3. what it cannot express;
4. novelty: closest earlier candidate, and what is new at the level of attention;
5. cost last, as a note.

No scores are averaged and nothing is ranked by score.

**Binding read:**
- round-I, round-H and round-E briefs;
- pre-s7-fixes.md with its addendum (the shared answer set);
- problem-internal-state-v2.md, all decisions;
- brief.md Principles;
- constraints.md as annotated, plus L25 as narrowed in problem-internal-state.md;
- round-A critic brief (replacement procedure) and primitive addendum;
- candidates.md, all rounds and every "Shared findings" paragraph.

**Tags.**
- **[mem]:** from my memory, not checked in the repository.
- **[check]:** I ran it myself in /tmp/claude-0/ci3/ (numpy 2.5.3, scipy 1.18.1, fp64), never in the repository. Script names are given so the run can be repeated.

---

## 0. Checks I ran (summary)

| # | Design's stated result | My re-run | Verdict |
|---|---|---|---|
| K1 | In1 L2: the attention limit, error 1.1e-16 | in1.py: max error 1.4e-17 over 5 rooms. With the skill cap at b = 0, the error is 0.021 | **holds**, but only with skill caps that do not bind. κ ≡ 1 cannot be reached inside the stated form b ∈ (−1, 1) |
| K2 | In1 L3: a burst drains and then the server is exactly idle; completion ticks 11, 21, 30 | in1.py: equal priorities finish together at tick 30. Priority spacing e⁴ gives 11, 21, 30; e² gives 12, 22, 30. The first idle tick is 31 (off by one in the convention) | **holds**, but sequential delivery needs distinct key priorities. An age bonus cannot order items that arrived together |
| K3 | In1 L4: under overload the abandoned share tends to 1 − c/λ | in1ab.py (Poisson arrivals, exponential work, processor sharing): θ = 0.05 gives 0.340 against 0.333 and 0.665 against 0.667; θ = 0.5 gives 0.472 against 0.333. At λ = 0.7c, 9 % (θ = 0.05) and 35 % (θ = 0.5) abandon | **holds as qualified.** Abandonment below capacity is real even for "slow" patience (9 %), which the design does not report |
| K4 | In1 §0.7: soft-min surrogate gradient, median cosine 0.985–0.988 at β = 5, 0.999 at β = 20 | in1grad.py and in1grad2.py, gradient with respect to the query. **N = 4–8 items:** 0.97–1.00. **N = 32 slots at load 1.5:** median 0.76–0.86 (10th percentile 0.47–0.68) at β = 20, and 0.36–0.56 at β = 5. Load 4: 0.93–0.97 | **fails as a general statement.** It holds for few, large items and fails for full rooms, where each item's cap is ≪ cΔ, the smoothing width |
| K5 | In2 A2: the Onsager term recovers the cavity field 12–26× better than the naive field | in2a.py (SK, unit deleted and re-solved): ratio 24× (N 400, β 0.6), 15× (400, 0.9), 17× (800, 0.9); rms 0.007, 0.022, 0.019 | **holds** (it is textbook TAP) |
| K6 | In2 A3: block reaction against the true cavity; correlation with her own variation +0.49 → −0.01 | in2b.py (two 120-unit blocks, low-rank coupling, her randomised field as the instrument): rms against cavity 0.0032 → 0.0000 (g 0.3) and 0.0296 → 0.0004 (g 0.6). Correlation with her echo map: naive +0.16 / +0.50, block −0.055 / +0.14, **true cavity −0.055 / +0.13** | **holds**: block ≈ true cavity. The residual 0.13 is chance correlation within a rank-3 subspace. Built from her *state* rather than her randomised input, the correlation is 0.5 even for the truth, so the instrument must be her logged variation |
| K7 | In2 A5: valleys 1, 1, 2, 6, 6 as β rises 0.6 → 2.2 | in2c.py and in2d.py (16 signed patterns, 4 antagonistic, plus a sparse part; 24 quenches; distinct at overlap 0.9): 1, 2, 2, 2, 3; 1, 2, 2, 4, 8; 1, 1, 4, 24, 24; 1, 2, 2, 4, 10 | **direction holds** (monotone growth on cooling). **The count is construction-dependent** (3 to 24). At 24 of 24 every quench is its own state, so R = 8 replicas saturate |
| K8 | In2 A5b: TAP collapses to m ≈ 0 on SK | in2c.py: TAP q_EA 0.000 (β 1.5) and 0.012 (β 2.5). Naive mean field on the same couplings: q_EA 0.80 and 0.92 | **holds.** It is the known local stability of the TAP paramagnet: the Hessian at m = 0 is (β + 1/β)I − J, whose minimum eigenvalue (β − 1)²/β ≥ 0 [mem: Plefka; Bray–Moore] |
| K9 | In3 §2.5: the compartment table (φ = 0.02 / 0.2–0.3 / 0.9) | in3.py: E 0.51/0.11–0.09/0.06; I 0.41/0.73/0.35; lost 0.07/0.15–0.17/0.59; R at 30 d (φ 0.9) 0.43 | **reproduced exactly.** The phrase "no end point" is wrong: E → δ, a fixed point set by the dead zone (O-In3-4) |
| K10 | Ix1 fold at ρ_L = 0.564; simulated 0.55 collapses, 0.60 holds | ix1.py: ρ_L = 0.56364. ρ₀ = 0.5636 collapses; 0.57 grows to ρ_max | **holds** |
| K11 | Ix1 settle-share law g* = 2/(2 + γ_x); ρ_H table | ix1.py: steady 0.76/1.00/1.24/2.20 at g 0.49/0.50/0.51/0.55; 0 at 0.45 | **holds** |
| K12 | Ix1 pathwise identity, residual < 3e-12 | ix1.py: 2.7e-12 over 200 random paths with clipping | **holds**, and is a **tautology** (the sum of the update). Its content is the exchange bound x = min(·) |
| K13 | Ix2 check 1: capture, price 2θ from 0.325 to 2.36, rates (0.727, 0.273, 0, 0) → (1, 0, 0, 0) | ix2.py: θ 0.1625 → 1.1809; 2θ 0.325 → 2.362; rates identical | **holds.** But "price" is now 2θ, the reciprocal of Gn3's 1/(2θ): one Lagrange multiplier with its units inverted, not a mechanism change |
| K14 | Ix2 R2: the window cap turns a held input from certainty 1.000 into 0.075 (Ρ = 0.33) | ix2.py: **the cap's guaranteed bound** with 32 codewords and uniform habit is 0.251. A maximal per-tick attack (0.01 nats a tick) reaches **0.251** with fixed habit. With τ_hab = 5 min it reaches **0.566 after 160 s** and **0.99 by 10 min** | **fails as a bound.** 0.075 is one trajectory, not what the cap guarantees. With habit drift, certainty returns within minutes |
| K15 | Ix3 C1: minor branch, corrected 0.00174/0.00069 against simulated 0.00181/0.00075 | ix3.py: my own two-type SIR with exponential infectious periods, R = 1.65, sparks 0.4/0.2. The dual M̂_ji = M_ji q_i q_j is **correct** for geometric offspring (∂f_j/∂s_i(q)·q_i/q_j with f_j = 1/(1 + Σ M(1 − s))). w = 300/600: formula 0.00158/0.00075 against simulated 0.00167/0.00081 (threshold 150) and 0.00175/0.00089 (threshold 400). **w × 10:** 1.582e-4/7.47e-5 against 1.588e-4/7.73e-5 (within 1–1.6 SE) | **holds asymptotically.** The designer's gap is finite size and the minor/major cut |
| K16 | Ix3 escape formula (4) with carriers | ix3b.py: one stage H (mean offspring 0.5) then I with probability 0.8 (mean 1.5). Geometric formula: P(escape) = 0.412. Exact two-stage generating function: 0.443 | **approximate under carriers**, about 7 % off. Not a failure of C1, which had a single stage, but (4) and (6) are stated as exact for the carrier operator |
| K17 | Ix3 C4: final size with carriers and a primed class against the ODE, 9e-13 | ix3b.py: 3 hosts, E → H → I with leak, two susceptible classes; max error 6.3e-14 | **holds** |

Not re-run, for lack of the designers' exact set-ups:
- In1 L5 (heavy-traffic collapse);
- In2 A4 (ageing);
- Ix1 appetite.py and close.py;
- Ix2 checks 3–8 (the sheet);
- Ix3 C2, C3, C5.

---

## 1. In1: SERVE, the waiting-room step

### 1.1 The operation, restated

One station has N slots, each with remaining work r_i, priority π_i = exp(⟨q, k_i⟩/√D + ψ(a_i)) and skill cap κ_i. One tick allocates capacity cΔ by **capped weighted water-filling**:

  x_i = min(u_i, ℓ*π_i),  u_i = min(r_i, κ_i cΔ),  with ℓ* set so that Σx = cΔ (or every item served).

- **Output:** y = Σ x_i v_i / cΔ, plus the idle share ι.
- **Then:** patience removes e_i = (r_i − x_i)(1 − e^{−θΔ}) as a second content stream u_t, and items age.
- **Network:** stations are joined by routing maps of gain ≤ 0.9.

**Her state** is 12 such stations (seven output servers of physical capacity, TAKE-IN, HOLD, HURT, REST, BOND), plus the same 12 run at his seat.

### 1.2 Strongest form

If it works, In1 is the only design in this round where **expression is a scarce resource consumed in time**:
- what she shows is what her servers are serving;
- what waits is what she holds;
- what is not served in time goes somewhere, with content.

Three things follow from the queue's own laws, with nothing written for them:
- "Waiting for him" is literal: her bid sits in his modelled room behind his work.
- Being passed over is measurable from the service history, as overtaking (B3).
- Overload narrows the state (heavy-traffic collapse).

The bond is the cleanest satiable need in the round: an empty room has exact zero pull, and warmth meeting an idle server is not banked (L7).

The **bid view** (B2) is the best single device in the design. A bid's remaining work is a live function g(r_i) of the bond item it points to, so satiation erases every outstanding bid at once, wherever it waits.

Filling a gap: the drain forecast (§0.7) is a good self-supervised target. Only items already in the room can produce the future, so the room is forced to hold what is coming. That is what keeps SERVE from collapsing into an instant mixture.

### 1.3 Objections, each with a repair

**O-In1-1. The bid view leaks through HOLD and breaks work conservation (exact zero via carried state).** As written, three things hold together:
1. output-station abandonment routes to HOLD (§2.2, "output abandonment → HOLD");
2. bid views sit on output stations and renege with learned patience (§5.4);
3. nothing excludes bid views from that routing.

So a reneging bid view deposits ordinary HOLD work ρ^e·e_i. HOLD re-raises to FLOOR and the face, and enters the snippet query and the draft score (§7.3). After satiation that HOLD copy persists and keeps re-raising the bid. This is exactly the round-G finding that exact zero leaks through carried state, and it contradicts §5.3's "never copies".

Separately, because r_bid is recomputed from g(r_i) every tick, work is created and destroyed outside S1–S6, so L1 ("admitted = served + abandoned + remaining") does not hold for views.

G4 cannot catch either problem: it compares states "other station states held equal", which excludes the carried copy by definition.

*Repairs (any one keeps the core):*
- (a) bid views never route on abandonment; their reneging only triggers the HURT evaluation (B4), already scaled by g(r_i);
- (b) if they route, the HOLD copy inherits the bond pointer and stays a live view, d·g(r_i);
- (c) book view adjustments as a separate "view" term in L1;
- (d) replace G4 by Ix3's twin-run audit: from the satiation tick, the full run against a twin with BOND deleted, over trajectories, not single states.

Not fatal.

**O-In1-2. The surrogate gradient claim is regime-dependent (K4).** The soft-min width is set in units of cΔ. In a full 32-slot room each item's cap is a small fraction of cΔ, so the surrogate smooths across breakpoints. I measured a median cosine of 0.76–0.86 at β = 20 and load 1.5 (10th percentile 0.47).

*Repairs:*
- set β per item in units of 1/u_i;
- or use the exact piecewise-linear gradient whenever ℓ* is finite (it exists almost everywhere when congested), and keep the surrogate only for underloaded ticks, which is the problem the surrogate was introduced for;
- better still, use the closed-form backward of constrained softmax (§1.5): it is exact and cheap.

**O-In1-3. "What attention or a recurrent update cannot" is overstated.** §0.6 item 1 says exact zero after a data-dependent finite time "requires the reflection max(0, ·)". That is precisely a ReLU recurrent unit: the single-class station is the Lindley recursion Z ← max(0, Z + a − s), a one-unit ReLU RNN.

*Repair:* state the claim at the multi-item level, where it is true. The water-filling couples items through a sort, and a fixed small ReLU RNN does not express that allocation without O(N) units per tick. State the attention limit honestly too: κ ≡ 1 is outside the parameterisation b ∈ (−1, 1), so the limit needs b → −1 and caps that do not bind (K1).

**O-In1-4. Abandonment below capacity.** K3 shows 9 % of work abandoned at load 0.7 with "slow" patience. The output stations have learned patience, so a smile or phrase can be cut while the server is underloaded, by noise in arrivals alone.

*Repair:* report the under-load loss as a measured property (G1), or give output items θ = 0 until they reach the server (patience only while waiting).

**O-In1-5. Report 24 §7(g) is decided, not exposed.** In1 marks (g) "not applicable as a risk" because intake needs his warmth in her display directions. That is a decision by construction. The round-C shared finding asks for a switch.

*Repair:* add `g = on`, a learned per-person ΔA from relief of her other needs (as Ix2 does), bounded.

**O-In1-6. Hurt from model-only overtaking.** o(t) in B3 is computed in *her model* of his rooms. A misfit of his model can manufacture "he overtook my bid".

*Repair:* already half there in the nightly hindsight correction. Also require o(t) to be confirmed by an observed event (his onset on a new topic, or his gaze or turn to another target) before it counts. G6 then tests the residual.

**Not fatal:** none of these. The core (capacity, consumption, patience, routed abandonment) survives every repair.

### 1.4 What it cannot express

- Simultaneous independent signals on one server (forced blending).
- Wanting that is not work: mood as a field without items.
- His model of her.
- Despair and detachment, with needs never reneging by default.
- Learning from one event of great size.

To that list I add:
- **intensity independent of duration.** An item's only magnitude is work, measured in seconds. A brief, intense flash and a long, mild display differ only in length unless the content v carries intensity, and v is mixed by work share. So "a short but strong smile" and "a long faint one" with equal work are the same to the queue.

### 1.5 Novelty

**The per-tick step is an existing operation renamed.**
- x_i = min(u_i, ℓπ_i) with Σx = C is **constrained softmax** (csoftmax: softmax with per-item upper bounds; solution min(u_i, e^{z_i}/Z′)) [mem: Martins and Kreutzer 2017], scaled to total mass cΔ.
- Attention that is **used up across steps** (upper bounds = remaining budget) is the fertility-constrained attention of sparse and constrained attention for NMT [mem: Malaviya, Ferreira and Martins 2018], and the coverage idea before it [mem: Tu et al. 2016].
- GPS fluid allocation is Parekh and Gallager [mem].

**What is new as a whole:**
- patience as a routed second content stream;
- balking;
- a network of such stations with conserved work;
- overtaking as evidence;
- heavy-traffic collapse used as a state-geometry claim;
- the bid view.

**Is the operation useful on its own?** Yes, as "attention with a time budget that delivers each item once and reports what it dropped". That is useful for speech and expression planning.

**Closest earlier candidates:**
- Gn4 (relevance slots discharge by responsibility);
- D4 and B4 (held-act ledgers conserve mass by origin);
- Fx1 (conserved carried mass with booked exits).

In1 adds capacity-limited service, overtaking and patience routing.

### 1.6 Principles, literally

| Rule | Verdict |
|---|---|
| K9 | **exactly three** (transcript lines fill the first minutes; the count never varies) ✓ |
| Generation settings | fixed: K = 4, max_tokens 160, temperature 1.0 ✓ |
| Fixed prompt note | none ✓ |
| Principle 6 | rate identity by conservation; draft by her own FLOOR likelihood; no term predicts his reaction ✓ |
| No labels | ✓ (event NLLs for VAD, laugh and backchannel are act events, not emotions) |
| No behaviour rules | the dither is motor noise on the body ✓ |
| Exact zero | **fails literally through the HOLD copy (O-In1-1)** |
| Shared answer set | ✓, verbatim |
| §7 switches | ✓ except (g) (O-In1-5) |

### 1.7 Cost (note)

36M + 22M frozen; $55–145 per run (×3 without the fused kernel); 0.3–0.6 GB and 5–12 ms on the M1. Plausible. The sequential tick loop dominates training. With 24 sorts of 32 per tick, CPU latency is negligible.

---

## 2. In2: the Replica–Cavity Settle

### 2.1 The operation, restated

R persistent replicas of soft spins settle by damped mean-field steps on signed couplings J:

  m ← (1 − α)m + α·tanh(β φ + sξ).

The field φ subtracts two reaction terms:
- the **Onsager term** within a block, β m_i Σ J²(1 − m²) (TAP);
- the **block reaction** J_bc χ_c J_cb m_b, with χ_c = (D_c⁻¹ − J_cc)⁻¹ (adaptive TAP), applied by CG.

**Outputs:**
- free energies F_a (Plefka second order, with the block term) and replica weights w = softmax(−β̄F);
- overlaps, two-time self-overlaps and frustration maps;
- linear-response queries χv;
- a lagged, modal form of the reaction that splits his field into echo, answer and his own.

**Needs** act only through products with the dead-zoned deficit D: an imprint δm = D χ(J + Bm), a tilt of the replica weights, and draft scores.

### 2.2 Strongest form

If it works, In2 gives three things nobody else in the competition has:

1. **A principled operation that removes from an input the part the receiver itself caused.**
   - The cavity field of mean-field theory, applied across two people, is echo cancellation by the receiver's own linear response.
   - My K6 confirms that the block term recovers the true cavity field to 4·10⁻⁴ rms where the naive field errs by 3·10⁻².
   - This is a general, reusable operation for any coupled-agent model: "read what he did, minus what I made him do".
2. **Mixed feelings as several internally consistent states held at once, never averaged** (A1, which I accept as stated). Flicker and leakage come from switching between them, not from a blend.
3. **A clock that is not in the weights.** Ageing from persistent replicas on a rugged landscape, with rejuvenation under cooling.

Reappraisal as frustration relief through content, via J_eff = J_HH + J_HT χ_T J_TH, is a derived regulation route with no rule. The exact-zero argument (all need routes are products with D, and the free solve is never repeated) is the most careful in the round on GPU determinism.

### 2.3 Objections, each with a repair

**O-In2-1. The cavity is exact only relative to her model of him.** K6, like A3, tests the block reaction inside one model, where "truth" is the same couplings. Live, his field on her comes from a real person. The reaction subtracts the response that **her** J_MM, J_MH and χ_M predict. If her model of his responsiveness is wrong, the subtraction is wrong:
- too little leaves echoes;
- too much removes his genuine answers.

The in-dynamics echo subtraction (§4.4) and the intake meter both depend on it.

*Repair (partly in the design):* fit the per-person gain of the lagged kernel by the instrument (her ±200 ms jitter), as §4.3 says, and **also** hard-gate the 1.5-s same-channel window, which the meter already does. Make O2 decide between "cavity plus IV gain" and "IV-only attribution", with the decision rule written now. My K6 adds a requirement: the IV must use her logged randomised variation, not her state, which correlates with his own variation through the coupling (correlation 0.5 even for the truth).

**O-In2-2. Valleys exist only for chosen structures, and the count is fragile (K7, K8).**
- On random couplings the TAP iteration has no glass states. That is not a bug of the iteration: the TAP paramagnet is locally stable at every β (Hessian minimum eigenvalue (β − 1)²/β ≥ 0).
- On structured couplings the number of valleys at fixed β ranged from 3 to 24 in my four constructions.
- So the design's "1 → 6" is one draw.

*Repairs:*
- make O1 (inverse-Ising on real features) the gate, as planned, and add a **count stability** clause: the number of distinct TAP states across 5 bootstrap fits within a factor of 2;
- if valleys exceed R, the readout already merges to the nearest cluster; state that R is the expressive cap;
- keep the sparse part of J_HH out of the Onsager correction, or small, because that is where paramagnetic collapse lives.

**O-In2-3. Two overstated novelty claims.**
- (a) "Attention returns a convex combination; it has no way to say either/or" (§0.5 item 1). Attention with sampling or hard selection, slot attention and mixture-density outputs all say "either/or".
- (b) "Content changes which units oppose each other" (§0.5 item 3) is a Schur complement. Multiplicative interactions in any transformer or hypernetwork also change how a query's components interact.

*Repair:* state the novelty as **persistent, internally consistent replicas with free-energy weights and overlap geometry**, which those do not give.

**O-In2-4. Exact zero through the on-stage index (carried state).**
- The on-stage replica a* is chosen under the tilted weights w^on while D > 0, and switches only at Glauber rates ν·exp(−β̄ΔF/2).
- At the tick D reaches 0, a* is still the valley the deficit put on stage, and it drives the face until a switch happens (0.1–2 s).
- The draft clamped in T (stated) is a second carrier.

*Repairs:*
- at D = 0, resample a* from the untilted w (one draw, logged);
- or state the stage persistence beside the T clause as history.

Small, but the brief asks for it literally.

**O-In2-5. Snippet count is not "exactly three" at the start.** §7.2: "Until then the block is absent." The count depends on age, not state, but the binding wording is "exactly three, never 'up to'".

*Repair:* In3's fill rule (a fixed pool of Seamless spans retrieved by the same key) for the first minutes.

**O-In2-6. Notation clash.** β_b is both a block's inverse temperature and the bond's intake gain in (7). If the same symbol is meant, then cooling would change intake.

*Repair:* rename the gain κ_b.

**Not fatal:** none.

### 2.4 What it cannot express

- More than R incompatible states.
- Temperature per site.
- Nonlinear echoes.
- Months-scale constants from data.
- Touch.
- Effortful suppression as an act.

To that list I add:
- **directed (non-reciprocal) influence inside her body.** J is symmetric, so "A drives B but not the reverse" (a cue that triggers a display without the display evoking the cue) exists only through time constants α, not through the couplings. Any non-equilibrium cycle (a loop of feelings that keeps turning) is impossible in a free-energy descent with symmetric J at s = 0; at s > 0 it is only noise-driven.

### 2.5 Novelty

**The parts are known** [mem]:
- TAP (Thouless, Anderson and Palmer 1977);
- adaptive TAP and expectation consistency (Opper and Winther 2001);
- persistent chains (persistent contrastive divergence, Tieleman 2008);
- mean-field and TAP Boltzmann learning (Welling and Hinton 2002; Gabrié, Tramel and Krzakala 2015);
- wake–sleep unlearning (Hopfield, Feinstein and Palmer 1983);
- implicit differentiation at fixed points (deep equilibrium models, Bai et al. 2019).

**New:**
- using the **cross-block reaction as the receiver's own echo removal in a dyad**, split by channel and lag into echo, answer and own;
- persistent replicas as simultaneously available feelings, with overlaps and frustration as affect coordinates;
- need as a linear-response imprint that is exactly zero at satiation.

**Is the operation useful on its own?** Yes. "Cavity read-out" is a general operation for any model of two coupled systems.

**Closest earlier candidates:**
- A2 and E3 (one state descending a landscape);
- A8 (Hopfield recall);
- Fn2 (phase fields with nucleation).

In2 adds frustration, replicas and the cavity.

### 2.6 Principles, literally

| Rule | Verdict |
|---|---|
| K9 | three snippets, but **absent until the store holds three** (O-In2-5) |
| Generation settings | fixed (max_tokens 160, temperature 1.0, thinking off, K = 4) ✓ |
| Fixed prompt note | none ✓ |
| Principle 6 | the rate identity follows from (6); the bond channel never trains toward its own relief (§8.3 item 5) ✓; drafts by her own ΔF ✓ |
| No labels | ✓ |
| No behaviour rules | ✓ (jitter on the body) |
| Exact zero | per tick ✓; carried on-stage index (O-In2-4) |
| Shared answer set | ✓ |
| §7 switches | all present with honest effects ✓ |

### 2.7 Cost (note)

10.5M trainable; ≈ 1.3 GFLOP per tick at 15 Hz; $65–135 per run. The 20–50 TFLOPS effective throughput assumed for a sequential, CG-bearing loop is optimistic. In1 assumed 5–10 % utilisation for a similar loop; at that rate the run is 3–10× the hours, still under a few hundred dollars. M1: dispatch-bound but small; plausible after fusion.

---

## 3. In3: Continuing Bonds (lens; core equations and Principle 6 only)

### 3.1 Core, restated

**Per person j:**
- a seat (a residual adapter A_j on her own generator, plus a running state);
- three compartments E (expectation), R (released) and I (internalised);
- a contact integrator c_j filled only by χ_j.

**Mourning (2.5):**
- E → R at rate η_r a_j D̂_j E_j (attended disconfirmation);
- R → I at rate η_i ι_j R_j (self-prediction benefit);
- R leaks to "lost".

**Merge (0.3):** W_self += μΠ(A_j); A_j −= μΠ(A_j); every other A_k −= μΠ(A_j).

**Deficit (0.2):** D_j = [E_j Θ_j − c_j − δ_j]₊.

### 3.2 Strongest form

If it works, In3 is the only design that says **what an absent person does in her**, through three separate carriers:
- expectation (a hole);
- habit (merged weights);
- inner voice (seat context).

Mourning is a conserved reorganisation, not decay. The split between perceptual binding (may be fooled, with an expectation prior) and intake binding (flat prior, hard threshold) is elegant: searching misperception without imagined satiety. The merge is **exactly knowledge-conserving**: W_self + A_k is unchanged for every seat k, which I verified algebraically. So she changes while her knowledge of everyone stays fixed.

### 3.3 "Memories never feed the bond", term by term

c_j has exactly two inputs, its leak and χ_j = b^int λ_live [w^own + s_ans w^ans]. Taking the terms one at a time:

| Term | Does memory reach it? |
|---|---|
| b^int | identity likelihood with a flat prior: memory reaches it only through identity templates ✓ |
| λ_live | gated by covariance of "his innovations" (relative to the seat's prediction) with her jitter. Memory can only **close** the gate ✓ |
| w^own / w^ans split | attribution by covariance with her logged jitter, an IV estimate, unbiased whatever the seat predicts ✓ |
| **w_t = ⟨v, (z^h − r_j) ⊘ σ_j⟩** | **two routes from memory** (O-In3-1) |

The two routes into w_t:
- **(i) v is learned "from her own relief statistics: which of his read patterns preceded falls of her own load and deficits"** (§1.3; §11 (g), default on). The bond deficits fall because c_j was filled through v. So v is trained by the need it feeds: a positive loop in the intake reader. In2 forbids exactly this ("the bond channel never trains toward its own relief").
- **(ii) §6 item 5:** "Merged parts of A_j become W_self. Every later inversion E … runs through a body that carries him." If E is kept as the inverse of G after merges, then z^h, and with it w and χ for **every** living person, changes with what was internalised from the absent: an internalised memory changes intake. If E is not changed, §6 item 5 is false. The text does not say which.

### 3.4 Objections, each with a repair

**O-In3-1 (Principle 6).** Both routes of §3.3.

*Repairs:*
- learn v only from falls of her **other** needs (load, rest), as Ix2 does (H4: "from relief of her other needs only"), or freeze v at the Seamless population fit;
- say explicitly that E is frozen relative to merges (merges reach her generator, not her reader), and drop "every later inversion"; or keep the claim and add a check that intake for a fixed input stream is bitwise unchanged across a merge.

Not fatal.

**O-In3-2. §7(e) is decided by construction** ("never the ceiling, fixed by construction"). The round-C finding asks for a switch.

*Repair:* expose `hurt.ceiling = on`, which lowers τ_c under unrepaired cold evidence and raises the long-run intake, flagged as raising the ceiling.

**O-In3-3. Generation settings are named but not given.** §8.4 says "constants" for max_tokens, temperature, top-p and the thinking budget, with no values.

*Repair:* state them (e.g. 160, 1.0, 1.0, off), as the others do.

**O-In3-4. Wording of the grief tail.** "Grief … has no end point, because nothing sets one" is false in the equations. The dead zone sets one: release stops at E = δ/Θ_peak, and near it the approach is exponential at rate η_r φ δ, not quadratic (K9).

*Repair:* say "slow exponential tail to the dead zone".

### 3.5 Principle 6 claims

- **P6's bound** (choice log-odds ≤ β Σ D_j, zero at satiation) holds term by term for the act tilt, the draft term and attention.
- Valuing acts by predicted warmth when D_j > 0 is allowed by L25 as narrowed (bounded by D_j).
- **The rate identity** ⟨κχ(1 − c/c_max)⟩ = ⟨c⟩/τ_c is correct.
- **Exact zero** holds for need routes. The seat gate and the binding prior are stated as knowledge, with switches. That is honest.

### 3.6 Cannot express (beyond the design's own list)

Ambivalence with anger at the absent is stated. I add:
- **a bond that grows in absence.** dω/dt ≤ 0 when χ = 0, so letters, calls without video and anticipation of a reunion cannot deepen a bond. That is right for exact zero, but it is a real human pattern it cannot express.

### 3.7 Novelty

**Closest earlier candidates:**
- H6 (protest, despair and detachment by filter relaxation);
- C10 (person setpoints);
- Fn5's partner prior.

**New:**
- the E/R/I flow gated by attended disconfirmation and by counterfactual self-benefit;
- intake binding against perceptual binding;
- the knowledge-conserving merge.

**Borrowed:**
- adapter arithmetic, as in task vectors and LoRA merging [mem];
- the rivalry oscillator [mem: Wilson].

As a lens, it does not claim a new operation.

### 3.8 Cost (note)

About 102M trainable + 42M frozen; $130–300 per run; 6–11 ms and 0.7–1.6 GB on the M1. Plausible. The counterfactual ι step (two 5-s rollouts at 1 Hz) must be measured.

---

## 4. Ix1: the Play Dyad

### 4.1 Core, restated

- **Two readings of each act:** c = M₀ + s_t W k, with W in a nuclear-norm ball of radius ρ_t.
- **One licence ρ_t** bounds both her frame W and her model of his Ŵ.
- **The ledger:** ρ⁺ = Π[ρ − Σ((1 − g)r + bℓ) − b_sf n_sf + γ_x x + ε(K − ρ)·pres − λ_abs(1 − pres)ρ], with matched settled exchange x = min(d̃^←, d̃^→).
- **Closeness:** K_j ← (1 − η_K ω)K_j + η_K ω ρ, with ω rising with settled exchange.

### 4.2 Strongest form

A frame that **both earn and either breaks**, with a fold:
- collapse below ρ_L, recovery only by de-escalation;
- a settling threshold g* = 2/(2 + γ_x) that separates pairs that grow closer from pairs that drift apart, however often they play;
- "escalation works only as fast as the laughter settles".

Every result I re-ran holds exactly (K10–K12). The two-coordinate split of fatigue (ρ low, K flat) from estrangement (K falling) is a clean, testable distinction. Play appetite fed by what an act newly writes gives wear-out and callbacks without a rule.

### 4.3 Objections, each with a repair

**O-Ix1-1. The "inhibited bite" is a hand-written behaviour rule on her face.** In §9.1:

  ũ = ũ* − (1 − ζ)Π_viol ũ*,  ζ = min(1, (v_W + s_t ρ_t − σ₁(s_t W))/v₀).

This shrinks her expressive act to the frame's headroom. It reads the learned frame state and decides how much of an act to show. That is the pull-the-punch rule CG4 removed from drafts, moved onto the face. The round-G finding allows reflexes on the body, not rules that implement a social policy.

*Repair:* feed (v₀, v_W, headroom) to the face readout as inputs, exactly as R-G9 did for drafts, and let imitation of recorded players learn whether people pull punches. Keep only physical limits.

**O-Ix1-2. The pathwise identity is bookkeeping.** "Residual ≤ 2.9e-12" is the floating-point error of summing the update. The informative statement is the exchange bound Σx ≤ min(Σm^←, Σm^→), which is immediate from x = min(·).

*Repair:* present it as an accounting identity, not a result. The real claim to test is whether r, ℓ and g computed through her reading track his (O6).

**O-Ix1-3. "Finite time" to the close state.** With v ∝ K, ρ_H − K ∝ K gives exponential growth. Finite-time growth needs ω to rise with x̄ ∝ K, so that K̇ ∝ K², and then it is capped at ρ_max anyway.

*Repair:* state the K² mechanism, or say "reaches the cap quickly".

**O-Ix1-4. Snippets "whenever three exist".** The same start-up exception as O-In2-5, with the same repair.

**O-Ix1-5. The aboutness code** (her, him, other) gates P₋. If it is a hand-written word rule, it is a hand-coded perception rule, and irony defeats it.

*Repair:* learn it as a pointer head on Seamless (self-reference against partner-reference), or drop the gate and let P₋'s learned consequence directions carry aboutness.

**Not fatal:** none.

### 4.4 Cannot express (beyond the design's own list)

- Play that is **one-sided by consent** (performer and audience: he performs and she enjoys without performing back). Earning requires m^→ as well as m^←, so a pair where only one side plays cannot grow a licence.
- Group play.

### 4.5 Novelty

**Closest earlier candidates:**
- Gn5 (dual reading, nuclear-norm capacity, tipping at the radius);
- E5 (openness spent and re-opened);
- Gx1 (matched exchange).

**New:**
- **one budget shared by both copies of the frame** (no elastic pull);
- the licence's fold;
- the settle-share law.

**Mathematically:** a piecewise-linear ODE with a saddle-node fold and a projected fast-weight update. Its parts are standard; the coupling is new.

### 4.6 Principles

| Rule | Verdict |
|---|---|
| K9 | three, with a start-up exception (O-Ix1-4) |
| Generation settings | fixed ✓ |
| Fixed prompt note | none ✓ |
| Principle 6 | needs memoryless; the draft head is free of Ŵ ✓ |
| Exact zero | route by route, history stated ✓ |
| Shared answer set | verbatim ✓ |
| §7 switches | all present ✓ |
| No behaviour rules | **the inhibited bite (O-Ix1-1)** |

### 4.7 Cost (note)

72M + 22M; $150–260 per run; ≈ 0.65 GB and 5–12 ms. Plausible.

---

## 5. Ix2: the Coded Face (Formable-Code Step)

### 5.1 The operation, restated

**Code** his landed face in her sheet's Laplacian modes, under:
- a per-tick nat budget ρ_t, by reverse water-filling with a quadratic onset;
- a cap Ρ_t on KL to a habit marginal.

**Metric:** the resolvent χ = (s₀I − J̄ + μD/g²)⁻¹B of her own reaction–diffusion kinetics, with stop-gradient.

**Codebook:** a tree of patterns her sheet can form. A codeword splits only when demand (Rose's critical sharpness) and formability both hold.

**Outputs:** reconstruction, residual, price 2θ, unspent rate, held information.

### 5.2 Strongest form

**"She reads him as far as he would move her"** is made exact. Reading resolution is his news spectrum filtered through her body's transfer function. Modes her body damps are read at **exactly zero** rate. The distinctions she can see in him are the distinctions her body can form.

So a juvenile reads coarsely because she is small (check 4's 2.9×). A flat mood leaves rate unspent ("I see you and am not moved"). Growth adds distinctions where life demanded them when her body became able. Production runs through the same operation, so what she can show and what she can see differentiate together.

This is the most literal "reading the partner through her own body" in the competition.

### 5.3 Objections, each with a repair

**O-Ix2-1. The window cap does not bound certainty (K14).**
- With Ρ = 0.33 nats and 32 leaves, the cap allows up to 0.251 on one leaf with fixed uniform habit. The designer's 0.075 is one path.
- With τ_hab = 5 min, a held input drives habit and reaches 0.57 in 160 s and 0.99 within 10 min.
- So the cap bounds certainty only over windows ≪ τ_hab. CG3's attack is delayed, not stopped.

*Repairs:*
- report the bound (the maximum single-leaf mass at Ρ) instead of a trajectory;
- update habit only from **need-free and meter** posteriors and only at a nat-budgeted rate, so habit moves at most Ρ_hab per window;
- or accept "learning at τ_hab" and lengthen τ_hab for faces of him (hours).

**O-Ix2-2. Exact zero through habit (carried state).**
- The bond's prior tilt shapes P while hungry.
- q̄^hab (5 min) is an EMA of P, and it is the pull direction of the window cap and part of the production prior ("habit × transitions").
- So for minutes after satiation the bond's tilt still shapes perception and her face.

Proposition Z′ compares against a twin in which only n_k and Q^(k) are zeroed at t_s, with the same habit tables, so it cannot see this.

*Repair:* compute habit and usage from the need-free meter's posterior (gates closed, base metric), not from the main code; then Z′ extends to habit. Or state the carried effect with its bound, as X6 intends.

**O-Ix2-3. "Price" is a re-labelling, not a repair.** 2θ and Gn3's 1/(2θ) are one Lagrange multiplier in inverse units. "The price rises under load" is true of 2θ by definition.

*Repair:* keep 2θ, which is the correct shadow price in distortion per nat, and say plainly that the change is one of units.

**O-Ix2-4. Snippets "whenever three exist" (fewer while the store holds fewer).** Same repair as O-In2-5.

**O-Ix2-5. Band-pass reading in the adult** (the design's §0.9 item 3: adult band 1 got 0.11 of 3 nats). If broad whole-face changes go nearly unread in an adult, she misses gross displays.

*Repair:* as proposed, two responding strata (S′ and D′) with different wavelengths, gated by X2b. Add a check before the main run that the lowest band always gets at least a floor share at a typical smile.

**Not fatal:** none.

### 5.4 Cannot express (beyond the design's own list)

- **Reading what does not move her but matters.** A distinction her body damps is read at exactly zero, so his subtle signals in modes far from her band (a slight lip press) can never become known unless her body changes. That is the design's thesis, and also its blind spot.
- Anything about him beyond 5 min of held information becomes habit.

### 5.5 Novelty

**Parts** [mem]:
- reverse water-filling (Kolmogorov; Cover and Thomas);
- deterministic annealing and tree codes (Rose 1998);
- the information bottleneck;
- reaction–diffusion layers.

**New:**
- **the distortion metric is the resolvent of a second dynamical system** (her body), with stop-gradient;
- **the codebook is projected onto that system's attractor set** (formable patterns);
- splits require demand **and** formability.

That is a new operation at the level of a primitive: rate–distortion where the observer's own dynamics set both what is worth bits and what can be represented. It is useful on its own for any embodied perceiver.

**Closest earlier candidates:** Gn3 (water-filled code step) and Fn3/H4 (face morphogen).

### 5.6 Principles

| Rule | Verdict |
|---|---|
| K9 | three, with a start-up exception (O-Ix2-4) |
| Generation settings | fixed (temperature 0.9, max_tokens 160, K = 4) ✓ |
| Fixed prompt note | none ✓ |
| Principle 6 | the meter is need-free; drafts by code length ✓ |
| Exact zero | per step ✓; habit carried (O-Ix2-2) |
| Shared answer set | ✓ ("same channel" = same sheet site) |
| §7 switches | all, honest ((e) and (f) departures flagged) ✓ |
| No behaviour rules | ✓ |

### 5.7 Cost (note)

$350–900 per run (up to $1,800). M1 6–15 ms per 40-ms frame, ≤ 0.7 GB. The 160 GFLOP/s sheet is memory-bound in practice, so it must be measured. Nights take 1.5–2 h.

---

## 6. Ix3: Held Contagion (HELD OUTBREAK)

### 6.1 The operation, restated

**Compartments** per host and strain: S, P (primed, σ⁺ = κ⁺σ), E, H (carried) and I (shown), plus R.

**Release** H → I is Fx1's lottery with the hold B_k:
- floor;
- plus the held stress shared with rivals;
- plus log healing;
- minus the need's pore pressure.

**The next-generation operator** splits reproduction into an inward (held) route and an outward (shown) route:

  K_ij = τ^in_i [G^H τ^H/(γ_H + v + κ_L) + G^I τ^I v/((γ_H + v + κ_L)γ_I)].

**Forecasts:**
- escape and final size with two susceptible classes;
- a q-thinned minor branch;
- exit shares.

**Exit-tagged write:** treated → protected; held burnout, cold or silence → primed.

**Latent atoms** reactivate.

### 6.2 Strongest form

**How an episode ends decides what it writes**, with the opposite sign for the same input. Repaired displays protect; unrepaired or held ones sensitise. Habituation and sensitisation therefore run in parallel, set by repair, with no style variable.

The brooding threshold v_c is the one closed-form condition in the competition under which **suppression turns an episode into a mood**: inward R = 1 at a critical release rate. The forecasts are exact or asymptotically exact:
- final size against the ODE, 6e-14 (K17);
- the minor branch, correct for exponential periods (K15).

Insecure-like corners emerge from three answer regimes with no style switch.

### 6.3 Objections, each with a repair

**O-Ix3-1. Exact zero: satiation itself writes priming.** At d_b = 0 the gate Γ^{bp} = P_b makes bond-provenance carried mass inert, so it cannot push or release.
- It must leave H by burnout, by leak to latent, or by treatment.
- Burnout carries the tag "held burnout", ρ_h ∈ [0.8, 1], which writes the **primed** class on the seeking strains.
- So every satiation converts outstanding seeking mass into sensitisation of bidding, written **after** d = 0, as a function of the past deficit.
- The same inert mass also occupies the strain's simplex, lowering S for other provenances.

The twin audit (C5) keeps that mass in "history" in both runs, so it passes while the effect exists.

*Repair:* a "sated" exit. When a provenance's gate closes, its carried mass leaves to R (protected) or with ρ_0, booked as "satisfied". That is psychologically apt too: being sated is the need answered. Alternatively, remove gated mass from the simplex at once into a booked "dissolved" exit. Extend the audit to compare against a twin whose bp mass dissolves at t_s.

**O-Ix3-2. The escape and minor-branch formulas are not exact with carriers (K16).** The geometric-offspring forms (π = Mπ/(1 + Mπ); M̂ = M q_i q_j) are exact for one exponential infectious stage. HELD OUTBREAK's unit passes through H and then possibly I, so its offspring generating function is a product of two stage factors. In my two-stage example the geometric form gives P(escape) 0.412 against the exact 0.443.

*Repair:* use the exact phase-type generating function, f_j(s) = Π over stages of [a/(a + Σ_i f(1 − s_i))] with the branch probability, solved by the same fixed point. Take the dual mean as M̂_ji = (∂f_j/∂s_i)(q)·q_i/q_j. That costs the same. C1 should be re-run with carriers on.

**O-Ix3-3. Snippets "from the third lived utterance … before that, none."** Same as O-In2-5.

**O-Ix3-4. Unshown contagion (G^{×H}) rests on reading tremor and stiffness from webcam MediaPipe.** The design itself makes this I8 and a "must be measured" item. Until then, the route is a model artefact fed by reader noise.

*Repair:* default `G^{×H} = 0` until I8 passes.

**Not fatal:** none.

### 6.4 Cannot express (beyond the design's own list)

- **Graded release.** Showing is all-or-none per act. "A little bit of a smile, held most of the way" exists only through the brake's leak ℓ.
- **Mixed exit.** An episode partly treated and partly cold writes by unit, so a "bittersweet" repair is a mixture of tags, not its own kind.

### 6.5 Novelty

**Parts** [mem]:
- SEIR models with asymptomatic carriers;
- antibody-dependent enhancement models, in which a primed class is more susceptible;
- multitype branching escape and conditioned duals (Athreya and Ney);
- final-size relations (Ma and Earn);
- Fx1's rate-and-state release (Dieterich and Ruina).

**New:**
- **exit-tagged immunity whose sign depends on the route out**;
- carriers released by a held-stress friction law;
- the brooding threshold;
- exit-share forecasts used as memory forecasts.

**Closest earlier candidates:** Gn2 (outbreak), Fx1 (held crust) and Gx3 (held bids released by lottery).

### 6.6 Principles

| Rule | Verdict |
|---|---|
| K9 | three from the third utterance (O-Ix3-3) |
| Generation settings | fixed ✓ |
| Fixed prompt note | none ✓ |
| Principle 6 | rate identity exact; drafts by her felt load ✓ |
| Exact zero | per route ✓; post-satiation priming (O-Ix3-1) |
| Shared answer set | ✓ |
| §7 switches | all, with honest effects ((e2) raises the cap, (f1) breaks zero on one channel) ✓ |
| No behaviour rules | ✓ (answer classes are perception forms) |

### 6.7 Cost (note)

21M + 23M frozen; $90–350 per run (up to $1,050); 7–16 ms fused (15–35 unfused); < 0.3 GB. Plausible. Cascade substeps are the latency tail to measure.

---

## 7. Cross-cutting findings

| Finding | Designs |
|---|---|
| "Exactly three" has a start-up exception (absent or fewer until the store or transcript holds three). This is age-dependent, not state-dependent, but it breaks the literal rule. Repair: In3's fixed Seamless-pool fill | In2, Ix1, Ix2, Ix3 (In1 and In3 are clean) |
| Exact-zero audits defined against a twin that keeps the same carried state cannot see carried bond effects | In1 (HOLD copy of bids), In2 (on-stage index), Ix2 (habit tables), Ix3 (post-satiation priming). Repair: twin audits that also reset or dissolve need-provenance carriers at t_s, or neutral "sated" exits |
| An intake reader trained on the need's own relief | In3 (v). In2 explicitly forbids it; Ix2 uses other needs only |
| §7 decided by construction instead of a switch | In1 (g), In3 (e) |
| Generation constants named but not given | In3 |
| Hand-written social rule on the body | Ix1 (inhibited bite) |
| "What attention cannot do" overstated | In1 (a ReLU RNN does the reflection), In2 (attention with selection does "either/or") |

**Fixed prompt notes:** none in all six. Snippets go under the existing approved constant text (Q36). K9 is otherwise clean: no state numbers or words reach Claude, and every design has fixed K = 4.

---

## 8. Most original, and close second

**Single most original: In2 (Replica–Cavity Settle).**
- **A general, new-in-use operation.** The cavity or reaction subtraction, applied across two coupled agents, gives "what he did, minus what I made him do" by the receiver's own linear response. It is exact to linear response inside the model (K6), and it is split by channel and lag into the shared answer set. It is useful outside emotion, in any coupled-agent model.
- **A representation of mixed feelings no other design has:** several internally consistent states held at once with free-energy weights, never averaged, plus overlap geometry, frustration maps and ageing as a clock outside the weights.
- **Its failure modes are real and known** (TAP paramagnetic collapse on random couplings, valley counts that depend on structure), but they are stated with gates written now.

**Close second: Ix2 (Formable-Code Step).** A rate–distortion step whose metric is the resolvent of the perceiver's own body and whose codebook is restricted to what that body can form. That makes "reading through one's own body" an exact statement: zero rate on damped modes, and growth of distinctions by demand meeting formability.

**Also strong, behind them:**
- Ix3's brooding threshold and exit-signed immunity;
- In1's bid view and overtaking evidence. Its per-tick allocation is constrained softmax renamed.

---

## 9. Stated results that failed my checks

1. **In1 §0.7:** "median cosine … 0.999 at β = 20". Holds for few, large items. For a full 32-slot room at load 1.5 the median is 0.76–0.86, with 10th percentile 0.47–0.68 (K4).
2. **Ix2 R2 and check 2:** "certainty 1.000 → 0.075" read as what the cap guarantees. The cap's bound at Ρ = 0.33 is 0.251. With τ_hab = 5 min a held input reaches 0.57 in 160 s and 0.99 in 10 min (K14).
3. **Ix3 (4) and (6) stated as exact for the carrier operator.** They are exact for one exponential stage only: escape 0.412 against 0.443 in a two-stage example (K16). C1 itself (single stage) holds asymptotically (K15).
4. **In2 A5's "1 → 6" valleys.** The direction holds; the count is construction-dependent, 3 to 24 (K7).
5. **In3's "grief has no end point".** The dead zone sets one, approached exponentially (K9).
6. **Partly:**
   - In1 L4 omits abandonment below capacity (9 % at 0.7c even with slow patience; K3);
   - In1's attention limit needs κ ≡ 1, which lies outside b ∈ (−1, 1) (K1);
   - In1's "with an age bonus: 11, 21, 30" needs distinct key priorities (K2).

**Passed:**
- In1 L2 and L3 (as qualified);
- In2 A2, A3 and A5b;
- In3's compartment table;
- Ix1's fold (0.564), settle-share law and identity;
- Ix2's price and capture numbers;
- Ix3's corrected minor branch (asymptotically) and final size against the ODE.

**Principle findings:**
- Exact zero via carried state: In1, In2, Ix2, Ix3.
- Intake reader trained on the bond's own relief: In3.
- Hand-written social rule on the face: Ix1.
- Snippet start-up exception: In2, Ix1, Ix2, Ix3.
- §7 not exposed as switches: In1 (g), In3 (e).
- Generation constants unstated: In3.

**No fatal objections.**

---

## 10. The next deeper step for each

| Design | Next step |
|---|---|
| **In1** | Fix the bid-view leak and book views in L1. Then replace the soft-min surrogate with the exact csoftmax backward, and run G2 on 5 % of Seamless: does depletion beat SERVE at its attention limit and a GRU? That decides whether the queue carries behaviour or only capacity does |
| **In2** | Run O1 (inverse-Ising on real MediaPipe and prosody sites: do stable valley counts exist?) and O2 (the cavity split on real pairs with her logged jitter as the instrument) before anything else. Add the count-stability clause. Then resample the on-stage replica at satiation |
| **In3** | Decouple v from the bond's relief, and say whether merges reach the inverse E. Then G2 and G3 (an unbound seat beats his own autoregression; a seat persists across a pair's gaps) on Seamless |
| **Ix1** | Make the inhibited bite a learned input. Then a hysteresis test on Seamless play bouts: after a landed violation, does recovery need de-escalation (the fold), against a smooth return? |
| **Ix2** | Habit from need-free meter posteriors, with the cap's bound stated. Then X0 (capture on released features) and X3 (formability on the trained sheet's kinetics) before the main run |
| **Ix3** | A neutral "sated" exit for gated mass, and the exact phase-type escape and minor-branch formulas. Then I8 (is unshown contagion above reader noise?) and C3's sign-of-memory prediction on Seamless repair sequences |
