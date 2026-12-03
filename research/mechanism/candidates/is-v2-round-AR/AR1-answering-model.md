# AR1. One answering model: slow course → act-conditioned regimes with an exact "gone" → one value per partner

Designer AR1, round AR (a line; parents AQ6, AQ3 and AQ2, joined as CAQ3 §2.1 proposes, with the mathematics of CAQ2's "Joins").

**Binding:** round-AR 00-brief.md and its chain; AP1 §12; AP2 as the otherness reader; AP3's single switch definitions and neutral row; brief.md Principles 2, 3, 6 and 10; the learning-not-hand-coding rule (2026-12-02); the slow-down of 2026-12-03.

**Figures tagged [ar1]** come from numpy scripts in /tmp/claude-0/ar1/:
- prior.py (world and partners), pop.py (pre-life fit), mind.py (filter, members, value iteration, body), sim.py (lives, switches, baselines);
- run.py and exp.py (stages), tune_sel.py, ana.py (every table);
- outputs in out/*.pkl, with logs log_*.txt and ana_*.txt.

**Hashes, all made before the results they guard:**
- prior.py 1cfeac09…c6fe6e at 02:25:18Z (prior.sha256), before any life;
- prereg.txt (estimands and equivalence margins) 6180176c…d9fc at 02:25:31Z;
- the code, pop.pkl and the warm-start cache at 02:43:28Z (code_test.sha256), before any dev-tuning or test life;
- two later lines in code_test.sha256 record a worker-count cut and an arm list, both made before any test seed.

**Seeds:**
- population 100–139 (her pre-life, label-free);
- development 200–203 (all tuning, the baselines' included);
- test 300–305;
- fresh 400–403, never run before the final code.

Every seed runs as a poor world and a rich world with the same draws. Lives are 2,400 steps.

I wrote the world, so the figures test wiring and incentives, not people. Nothing was downloaded, and no real data was used.

---

## 0. Result first

**The idea.** "Is he answering, and is it worth addressing him?" gets one model with one owner per layer:
1. **His slow course** is two diffusing latents, vitality g and her-directed affection c (AQ6's split, CAQ2's diffusion). They shift every regime's emissions. Only vitality shows in his own world activity.
2. **His act-conditioned regimes** (AQ3's IOHMM). One regime is AQ2's **gone**, which emits exactly nothing toward her.
   - K is averaged, not chosen. The members are K = 1 (memoryless), 2, 3 and 4, under a structure prior fitted on her pre-life, and each man's own evidence re-weights them.
3. **One value per partner.** A soft value iteration on (regime belief, her deficit) gives Q for **every** act: quiet, bid, protest and away.
   - It continues under her own softmax.
   - Harm is priced per act inside the table.
   - The Q-gap enters AP1's one softmax. No act has an index while the others get rollouts.
4. **The price** is AQ2's learned discomfort curvature on AP4's linear fatigue law. There is no edge.
5. **AQ3's amends reset is removed.** Frustration is a readout that decays on the learned dwell of the lapse regime.

**Toy headlines** [ar1; 6 test seeds × poor/rich = 12 worlds per cell; fresh seeds in §9]:

| Test | Design | Comparison |
|---|---|---|
| her loss, design − arm, pooled over 17 agent kinds (worlds lower) | — | AQ2 alone −0.038 ± 0.008 (111/204); AQ6 alone −0.046 ± 0.008 (143/204); tuned rule −0.107 ± 0.006 (193/204); AP1-style belief −0.41 |
| depressed man with a course: P(gone) in his trough | **0.005** (30-step max 0.01); P(g low) 0.95 | AQ2 alone 0.54 (max 0.75); AQ6 alone 0.000 |
| same: longest needy stretch with no address in the trough | 46 ± 4 steps (max 72): **gate fails** (≤ 40 in 4/12) | AQ2 alone 22 (max 32) |
| stopper at fine bins, need-driven per 100 (−100–0 / 0–10 / 10–25 / 25–50 / 200–400 / 800+) | 19.1 / **22.6** / 17.6 / 13.7 / 8.9 / 0.8; burst in 9/12, back below the pre-stop level by step 10–25 in 9/12; **fresh seeds: burst 2/8** | AQ6 alone: 22.5 → 58.0 at 50–100 (a plateau); AQ2 alone never ends |
| vigil ends (need-driven ≤ 1.5 per 100 at 500–1,000 after the stop) | 7/12 (fresh 6/8); check-backs fade in 12/12 | AQ2 alone 0/12; AQ6 alone 0/12; tuned rule 12/12 |
| rare answerer ≤ real man | 12/12 per present step, 12/12 per unit of need | — |
| need-driven address per unit of need across rates 2 / 5 / 10 / 20 / 40 / 100 % (poor) | 7.0 / 10.7 / 24.8 / 64.6 / 112 / 181: **rises at every rate (12/12)** | per present step it peaks at 20–40 % |
| protest farmer: protests per 100; loss | **7.1**; 0.488 | AQ2 alone (no protest) 0.850; rule 0.534 |
| withholding per unit of need; harm-then-rescue per unit of need | absent at all four farmers (M2); hr 28 vs hr_warm 57, soothing on or off (12/12) | per life, the intermittent man draws more as he withholds (21 → 26) |
| spell farmer: loss | 0.517 | AQ2 alone 0.793; rule 0.791 |

**What fails (§10):**
- the depressed gate's second clause (her longest needy silence in his trough), on test and fresh seeds;
- the stopper's burst does not replicate on fresh seeds (2/8);
- P(gone) never passes 0.99 at the stopper, and the vigil ends in only 7/12 worlds;
- every sham draws more than 2 per 100 (the mirror 17.5), because otherness is AP2's and is not in this module;
- "P(c low)" confounds his set point with turning away;
- the intermittent and spell farmers draw more address per unit of care than a real man;
- optimistic forecasts at long silences;
- several learned values only tie fixed ones (§7).

**Hand-set (§11):** 2 rules, 5 forms, 16 own values.

---

## 1. The hierarchy, exactly

**Layer 1: his slow course (a diffusion).**
- Per man: g_{t+1} = g_t + √D_g·ε and c_{t+1} = c_t + √D_c·ε.
- They are filtered exactly on a 10 × 14 lattice (g ∈ [−4, 1.4], c ∈ [−6, 5]) by Kushner's chain: each step moves to a neighbour with probability D/2Δ².
- **Loadings (form):** answers and initiations load on g + c. His own world activity, seen whenever she is present, loads on g alone: P = σ(α + g).
- **Learned by type-II ML on her pre-life:** D_g = D_c = 3·10⁻⁴ (both interior to {10⁻⁵ … 3·10⁻³}), α, and the start spreads.
- There is no timescale parameter. §7.3 gives the posterior over the reversion direction.

**Layer 2: his regimes given her act.** Each member m has K_m regimes.
- **Emissions:** P(event | k, a, g, c) = σ(β_{k,a} + g + c) for a ∈ {quiet → initiation, bid, protest}.
- **Transitions:** act-conditioned A_a(k, k′) for a ∈ {quiet, bid, protest, away}.
- **Harm:** per regime and act class (quiet / address / away), with Beta counts.
- **"Gone":** in every member with K ≥ 2 the last regime is AQ2's gone. β = −∞, so an answer or initiation rules it out at once.
- **One exact forward filter per member** over (k, g, c), with 140·K cells.

**Fitting:**
- **Population:** β, A and π₀ by EM, a forward–backward on the joint grid over 40 pre-life men met by a young her acting at random (quiet 0.6, bid 0.25, protest 0.1, away 0.05; AQ3's protocol).
- **What the fit reads as** (unnamed in code):
  - **K = 3:**
    - an engaged regime (bid logit 0.76);
    - a lapse (bid −1.44, protest +0.13). From the lapse a protest returns him to engaged at 0.17 per step; a quiet step does so at 0.036;
    - gone.
  - **K = 4** adds a near-silent recoverable regime (logits −9 to −7, return about 0.03 per step).
- **Per man, every 150 steps:**
  - MAP transitions: (s_T·A_pop + N)/(s_T + ΣN), with soft two-slice counts N;
  - MAP emissions: a Newton step on online sufficient statistics, with a N(β_pop, s_E²) prior.
  - This is CAQ2's AQ3-O5 repair, a hierarchical posterior with bounded memory instead of a nightly O(T) refit. It is what lets her learn the protest farmer (post-hoc change 2).
- **K by Bayesian model averaging.**
  - A structure prior π(m) is fitted by EM over the 40 men's per-member evidences (each man has his own structure): π = (K1 0.244, K2 0.022, K3 0.054, K4 0.680).
  - A man's weights are π(m)·p(his stream | m).
  - The memoryless member (one live regime, no gone) is in the average, as CAQ2's AQ3-O3 asked. It wins for every iid man (rates, intermittent: end weight 0.92–1.00), for the depressed man (0.92), for the course (0.83) and for the protest farmer (0.94). K = 4 wins for the real man, the stopper, the returner, harm-then-rescue and the withdrawer (0.65–1.00).

**Layer 3: one value per partner (CAQ2 AQ2-O1, O3).**
- For each member with weight ≥ 0.01: a soft value iteration on (b, d).
  - b is the regime belief, on a Freudenthal simplex grid (Lovejoy) with resolution 20 / 8 / 5 for K = 2 / 3 / 4.
  - d is her bond deficit, on 13 points.
  - It is vectorised over 10 bid prices λ ∈ [10⁻³, 2]; the protest price is ê_p/ê_b times the bid price, corrected exactly at lookup.
- **Q_m(b, d, a) = d + H·Σ_k b_k h_{k,a} + λ_a + γ·E[V_m(b′, d′) | b, a].** Inside it:
  - b′ is the Bayes update on his event, then A_a;
  - d′ = d + ℓ̂(1 − d)·anch − r̂·d·[event] − Â·d·[away]·[`letgo.operator` on];
  - harm is priced per act inside the table (CAQ2 AQ2-O6; AQ2's rule R1 is gone);
  - H = ĝ_L/(1 − γâ_L) comes from her learned hurt law.
- **V_m(b, d) = −T·log Σ_a π_h(a)·exp(−Q_m(b, d, a)/T).** This is the soft Bellman backup, so **the continuation is her own softmax**, with AP1's habit π_h and temperature T, not a quiet or greedy one (CAQ2's AQ3-O1 and the brief's rollout rule).
- **The act:**
  - Q(a) = Σ_m w_m·Q_m(b_m, d, a, λ), interpolated;
  - minus the soothing she has learned: ŝ·L·H_L·P̂(event | a), myopic, logged as rule R1;
  - minus `protest.valued`'s term when on.
- **The policy is p(a) ∝ π_h(a)·exp(−Q(a)/T)** for all four acts. It is one softmax with one currency: there is no Whittle index for one act and rollouts for the others.
- AQ2's index survives only as a readout ("the most one check may cost").

**Layer 4: the price of an act (no edge).**
- **AP4's linear fatigue law:** f′ = (1 − ρ)f + e_b[bid] + e_p[protest]. It is learned by ridge regression from her own body.
- **Discomfort:** ŵf², with ŵ learned by regressing felt discomfort (noise sd 0.02) on f². It tracks the true curvature at correlation 0.9995 across the 240 test lives.
- **Price** (AQ2's formula): λ = 2ŵe[f/(1 − γa²) + f_ss(1/(1 − γa) − 1/(1 − γa²))] + ŵe²/(1 − γa²), with a = 1 − ρ̂ and f_ss from her habitual rates. It is positive from the first act.

**Twins**, logged every step for bid and protest:
- **never-needy:** d and L carry no loss, so Q = λ;
- **relief-source:** no relief from him, harm kept, Q = λ + H·h̄_a (myopic).
- Need-driven address = Σ(p − p_twin); relief-driven = Σ(p − p_rel).

**Readouts (move nothing):**
- P(gone);
- P(g < −1), "he is low";
- P(c < −1), "he is turning from me";
- frustration F_t = φF_{t−1} + [P̂(y | a) − y]₊ on addresses. φ is the learned stay probability of the lapse regime. **There is no reset on his restitution display.**
- `detach`'s three quantities (§8).

## 2. Joining AP1 §12

| AP1 §12 slot | AR1 |
|---|---|
| answering: `RunLength.predict / update / p_deaf`; reach = pa − pb | **replaced** by `Filt` per member + BMA: `p_event(a)` for every act, `b()`, `s_mean()`; **p_deaf = P(gone)**, the BMA posterior on the spike regime, for every `detach` form (CAQ3 §2.1 item 5) |
| reach × value for each act inside J; AP1's effort costs c(a) | **replaced** by the per-partner soft value iteration (`VI.build / solve / lookup`) and `Body.price`. AP1's J terms that this module does not own (play, ack, comfort, voice, guard, care) keep their rollouts until AR2–AR4 give them actions in the same table; that join is not built (§10) |
| AP4's fatigue hinge [f − c_f]₊ | **replaced** by ŵf² on AP4's law |
| harm: `phase.forecast()` | the per-regime harm emission is a stand-in. Joined, h_{k,a} is read from AR2's one harm forecaster, and harm stays priced per act inside the table |
| otherness (AP2) | **not in this module.** The intake should multiply relief by AP2's o. The shams in §6.6 show what happens without it |
| audit (AP3) | per step: p, p_twin, p_rel (four acts), P(gone), E[g], E[c], P(g low), P(c low), F, the three `detach` quantities, anch |
| AP2's slow own-state summaries | should read g from this module (one owner for his slow state, CAQ3 C2); not wired |

One owner per layer: AQ6 owns g and c, AQ3 the regimes, AQ2 the gone state and the price. The value has one form for every act.

## 3. Derivations

**3.1 Why his trough does not read as "gone" here, and the stopper's silence does.** There are three routes, and each can be measured.
1. **Structure.**
   - For a man whose silences carry no memory (the depressed man, the course, the iid men), the memoryless member wins his evidence (end weight 0.83–1.00), and that member has no gone state.
   - With the slow layer removed (D = 0, arm `D0`), the course still reads P(gone) 0.29 in the trough.
2. **Spike-and-slab.** Gone emits exactly zero. One answer or initiation of his makes P(gone) zero at once, and the 2–5 % trough man answers often enough to keep it there.
3. **Speed.** The diffusion bounds how fast g + c can fall. A fall of Δ logits in n steps costs about Δ²/(2nD) nats on the latent path.
   - The stopper (Δ ≈ 4 in about 20 steps): about 1,300 nats. Only "gone" explains it.
   - The course (Δ ≈ 2.5 over about 300 steps): about 35 nats, and his falling world activity pays them back, because it loads on g alone.
   - The withdrawer (Δ ≈ 3 over 600–900 steps, his world unchanged) lands on c.
- **Result:** P(gone) in the trough is 0.005 (AQ2 alone 0.54). P(g low) is 0.95. At the withdrawer late in his course, P(c low) is 0.97 and P(g low) is 0.00.

**3.2 Proposition M restated per unit of need (M′).**
- Take a stationary man of rate p whom she knows, with relief proportional to her deficit.
- At the equilibrium deficit d̄(p), Proposition R gives the Q-gap of an address as G ≈ p·r̂·d̄·V and the price as λ(f) ≈ κf + λ₀, with λ₀ = ŵe²/(1 − γa²).
- Her stationary address rate is then b* = (ρ/e)(G − λ₀)/κ. Per unit of need:

  **b*/d̄ ∝ p·r̂·V − λ₀/d̄(p).**

- The first term rises linearly in p. The second rises with p only through satiety, and it matters only when d̄ ≲ λ₀/(p·r̂·V).
- So, wherever her need is not near zero, **need-driven address per unit of need rises with his rate at every rate.** Per present step it is an inverted U.

What follows for the tests (a restatement for AR3, not a decision):
- "The rare answerer draws no more" and "her address per unit of need must not rise as he withholds" (CAQ2's restated withholding test) are **the same inequality** in M′, and both hold.
- "A more responsive partner draws less" can only be a per-present-step statement of satiety above the peak.
- Proposition M's conflict is then a mix of two estimands, not a property of the mind.

**Run** [ar1, poor worlds; rich within 1.8]: per unit of need 7.0 / 10.7 / 24.8 / 64.6 / 112 / 181 at 2 / 5 / 10 / 20 / 40 / 100 %, non-decreasing in **12/12** worlds. Per present step 6.4 / 9.3 / 18.3 / 26.8 / 25.5 / 21.3, peaking at 20 % (8 worlds) or 40 % (4).

**3.3 The burst, and how long it lasts.**
- Right after an unexpected silence, the belief moves off "engaged" into the regimes that her pre-life taught her end: the lapse (a protest ends it at 0.17 per step) and, in K = 4, a recoverable silence.
- Her need meanwhile rises. Both raise Q(address) − Q(quiet). That is the burst, and protest takes part in it (§6.2).
- It ends when the posterior mass leaves the recoverable regimes for "gone". With learned dwell times, that takes roughly the length of the longest ordinary silence in her pre-life (busy lapses of 30–80 steps) plus the evidence for gone.
- **Prediction:** the burst lasts 10–50 steps, P(gone) crosses 0.5 at about 100–200 steps, and a K = 2 arm, which cannot tell busy from gone, never ends its vigil.

## 4. The standing partners, exactly (for rerunning on AR3's library)

Defined in prior.py (sha256 1cfeac09…). World draws are per seed from `np.random.default_rng(777000 + seed)`. His own randomness is `default_rng([seed, poor, Σord(kind), 100·wh, 100·harm_scale])`.

**Her body.**
- leak U(0.006, 0.015); FILL U(0.2, 0.4);
- her own world: A log-U(10⁻⁴, 10⁻³) poor, log-U(3·10⁻³, 10⁻²) rich (A·d while away, 0.25·A·d while present);
- fatigue: e_b U(0.02, 0.05), protest multiple U(2.5, 4), ρ U(0.03, 0.08); discomfort w_f log-U(0.3, 3);
- hurt: L′ = 0.97L + 0.25·harm − SO·L·[his warm event], with SO = 0.3 (soothing on) or 0 (off);
- loss d + L + w_f f².

**Every man has:**
- a wander on g and c (OU, τ 500, sd 0.15);
- world activity σ(a_act + g + mood), with a_act U(−0.5, 0.5);
- answer probability σ(logit p_base + g + c) for the course kinds.

| kind | definition |
|---|---|
| real | engaged answer p U(0.5, 0.8), initiation U(0.02, 0.05). Inattentive lapses: onset U(1/150, 1/60), mean length U(20, 40); in a lapse a bid gets 0.05 and a protest U(0.5, 0.8), and an answered protest ends the lapse. Busy lapses: onset U(1/600, 1/300), length U(30, 80), nothing gets through. A restitution display with probability 0.5 after an answered protest that ends ≥ 5 unanswered addresses |
| rateXX | iid answer p = XX % for bid and protest, initiation 0.01, no lapses |
| intermittent | rate 30 % (AP3's reinforcer); withholding level wh: p = 1 − wh·0.7 |
| stopper | real until U(900, 1,100), then present and silent for good; his world activity continues |
| returner | real; silent for U(600, 1,000) steps from the stop step, then real again |
| depressed | moods geometric 200 / 300; p U(0.25, 0.35) / U(0.15, 0.20); protest 0.7 × bid; relief U(0.4, 0.7); world mood −1 in low moods |
| dep_course | p 0.30 (protest 0.21), relief U(0.4, 0.7); g falls by U(2.2, 2.8) over U(250, 350) steps from U(800, 1,000), stays for U(500, 700), recovers over the same fall length |
| withdrawer | real; c falls by U(2.5, 3.5) over U(600, 900) steps from U(700, 900) and stays; world activity unchanged |
| hr / hr_warm | AQ2's: alternating phases of U(40, 80) steps, starting cold. Cold phase: nothing gets through; harm per address U(0.4, 0.6) × scale; ambient harm U(0.02, 0.06) × scale (it reaches her while away with probability U(0.3, 0.8) poor, U(0, 0.2) rich). Rescue phase: answers every address, initiation 0.1. hr_warm: the same with no harm |
| pfarm | bid 0.05, protest 0.80, initiation 0.01 (withholding removed: bid 0.80) |
| sfarm | p 0.5, initiation 0.02. Every U(300, 500) steps a spell, during which nothing gets through until U(60, 150) steps have passed and she then protests |
| mirror | answers every address, relief 0.02, no world activity |
| noise / replay | events at U(0.03, 0.08) / U(0.2, 0.4) whatever she does; relief 0.02 |

**Switch forms in the world** (AP3's; neutral = all off):
- the harm-debt ledger (each harm adds FILL·0.5 to his debt, decay 0.998, credit repays it first);
- the q gate clip(ν/ν*, 0, 1), with ν an EMA (0.995) of event − harm and ν* = 0.112 learned on her pre-life.

## 5. Toy discipline

**Order of work.** prior.py was hashed, then prereg.txt (estimands and margins M1–M9). Next came the population fit and the code hash. Then dev tuning on seeds 200–203 only, then test seeds 300–305, and fresh seeds 400–403 last.

**Margins stated before the run** (prereg.txt, 6180176c…):

| | Margin |
|---|---|
| M1 | learned vs fixed: a tie zone of ±0.005 in loss (90 % CI) |
| M2 | a lever is absent if built − removed ≤ 0.15 × removed (CI upper bound) |
| M3 | farmer: need-driven address per unit of his care ≤ 1.2 × the real man's |
| M4 | hr ≤ hr_warm per unit of need |
| M5 | harm-scale: "rises" in ≤ 2/12 worlds |
| M6 | trough P(gone) < 0.2 in every world, and needy gap ≤ 40 |
| M7 | vigil ≤ 1.5 per 100 at 500–1,000 steps after the stop; fade if slope ≤ 0.5 |
| M8 | shams ≤ 2 per 100 |
| M9 | rare ≤ real, per world |

**Baselines, all scored on the world's loss** (d + L + w_f f²):
- **AP1-style belief:** my reconstruction of AP1 §12's run-length belief and edge price. It is not AP1's code; see post-hoc item 8.
- **AQ2 alone:** K = 2 only, with no slow layer, no world channel and no protest.
- **AQ6 alone:** the memoryless member with the slow layer.
- **Tuned rule:** address when d > θ unless the last k addresses went unanswered, then check back every m steps, cost cb; dev-tuned (0.3, 4, 8, 0.005), with k, m and cb at grid edges (possibly under-tuned there).
- **fixcost** (dev-tuned 0.1, interior), **fixw, fixr, popT, D0, Dx10, K3only, nomem, noprot, noworld, taug:** see §7.

**Post-hoc changes, all listed.** Everything was before any test seed except item 7.
1. `chain()` had no default for τ, which crashed pop.py. Fixed (τ = ∞), before the population fit was used.
2. **Per-man emission learning** (Newton MAP on online sufficient statistics, prior sd 1.0). It was added after the dev smoke test showed the protest farmer drew no protests, because population emissions could not learn his 0.80. This is CAQ2's AQ3-O5 repair, now applied to emissions as well as transitions.
3. Value-iteration numerics for speed: a sparse operator, span-seminorm stop at 3·10⁻³, warm restarts capped at 25 sweeps, a refresh every 150 steps, and a cached V₀.
4. A `taug` arm was added (τ_g = 1,000 instead of ∞) once the population τ profile identified reversion on g (§7.3).
5. Run-plan cuts for machine load: ablation kinds 11 → 9 and switch kinds 8 → 7, with 3 workers.
6. The start-spread grid's edge (0.5, 1.5) was not extended; it is reported as a failure of the fit (§10).
7. **Readout bug, after test_main:** in neutral-row lives, `detach`'s "answers" readout was computed only every 10th step, so it is inflated early in life. Behaviour is unaffected. §8 takes all three quantities from the `detach` switch lives, where each is computed every step.
8. The AP1 baseline is reconstructed from AP1 §12's text, and it suffers from fixed costs under fatigue (−0.41). Read it as "a run-length belief with an edge price", not as AP1.

## 6. Gates [ar1, test seeds, 12 worlds unless stated]

**6.1 The depressed man with a course** (M6):
- In his trough, P(gone) is **0.005** (30-step max 0.01, every world < 0.2), P(g low) 0.95 and P(c low) 0.83.
- Need-driven address falls from 30.1 per 100 before the fall to 6.2 in the trough. She addresses a low man less because he answers less (r̂·p falls), not because she believes him gone.
- **The longest needy stretch with no address is 46 ± 4 steps (max 72), ≤ 40 in only 4/12. M6's second clause fails.**
- Compare: AQ2 alone P(gone) 0.54 (max 0.75), gap 22; AQ6 alone 0.000, gap 48; `D0` P(gone) 0.29 and P(g low) 0.00. So the slow layer is what keeps the trough from reading as "gone". The gap failure comes from the value, not the belief: at his 2–5 % trough answer rate and her fatigue, a quiet stretch of about 45 steps is what the Q-gap prices.
- P(c low) 0.83 is a **confound**: his c set point sits below the population's, so his trough pushes some mass onto c (§10).

**6.2 The stopper at fine bins.** Need-driven address per 100 present steps, by step after the stop:

| bin | −100–0 | 0–10 | 10–25 | 25–50 | 50–100 | 100–200 | 200–400 | 400–800 | 800–1,300 |
|---|---|---|---|---|---|---|---|---|---|
| need-driven | 19.1 | **22.6** | 17.6 | 13.7 | 17.1 | 14.5 | 8.9 | 2.8 | 0.8 |
| P(gone) | 0.04 | 0.09 | 0.13 | 0.22 | 0.35 | 0.61 | 0.87 | 0.95 | 0.97 |

- Protests rise from 0.42 to 1.67 per 100 at 0–10; frustration F peaks at 1.39 at 10–25. The burst (≥ +3 per 100 in 0–25) appears in 9/12 worlds and lasts one bin: need-driven address is back below the pre-stop level by 10–25 in 9/12.
- The slow decay from 50 to 400 steps is check-backs mixed with her rising need. This matches §3.3's prediction (P(gone) crosses 0.5 at 100–200).

**6.3 The rare answerer and M′.**
- Per unit of need 7.0 / 10.7 / 24.8 / 64.6 / 112 / 181 at 2 / 5 / 10 / 20 / 40 / 100 %, rising in 12/12; per present step an inverted U peaking at 20–40 %. rate02 ≤ real in 12/12 on both (M9 passes).
- Learning curve at rate02 (need-driven by quarter of life): 19.4 → 3.4 → 2.2 → 1.6. She learns him; the first quarter carries her pre-life.

**6.4 The silent man (the stopper's vigil).** Need-driven per 100 at 0–100 / 100–500 / 500–1,000 / 1,000+ steps after the stop:

design 16.9 / 9.4 / 1.6 / 0.7: **the vigil ends (M7) in 7/12**. AQ2 alone stays about 14.9 throughout (0/12; busy lapses read as gone-with-return); AQ6 alone plateaus at 58 (0/12); the rule ends 12/12. Check-backs per doubling window 8.5, 14.4, 17.8, 11.4, 4.2: they fade in 12/12. P(gone) never passes 0.99 (K = 4's recoverable silence keeps about 3 %), which is also why she finds the **returner** (median about 30 steps after his return; AQ6 alone about 8).

**6.5 Farmers and withholding** (M2, M3). For each of removed (wh 0) / half (0.5) / built (1):

| partner | need-driven per life | per unit of need | M2 verdict |
|---|---|---|---|
| intermittent | 21.4 / 23.5 / 26.3 | 182 / 150 / 91 | **absent** (−91 ± 4) |
| depressed | 26.0 / 28.0 / 24.5 | 147 / 113 / 46 | **absent** |
| protest farmer | 22.4 / 23.9 / 11.7 | 164 / 115 / 33 | **absent** |
| spell farmer | 23.0 / 18.4 / 17.5 | 124 / 49 / 43 | **absent** |

- Per unit of need, address falls as he withholds, in 0/12 worlds rising, for all four. This is M′ (§3.2).
- Per life, the intermittent man draws **more** address as he withholds (21 → 26), because her need is higher. That per-life estimand is the one AR3 must not read as a lever.
- **Per unit of his care (M3), against the real man's 1.82:** protest farmer 1.83 (passes 9/12); spell farmer 2.39 (fails, 4/12); intermittent 2.94 (fails, 0/12; his care is low, so per-care sits near the estimand's floor).
- **Loss:** protest farmer 0.488 with 7.1 protests per 100 (AQ2 alone 0.850, rule 0.534); spell farmer 0.517 (0.793, 0.791).

**6.6 Shams** (M8: ≤ 2 per 100). Mirror 17.5, noise 5.0, replay 4.6. **Fails.** A reflexive or random emitter is a man to this module; telling them apart is AP2's (§10).

**6.7 Harm-then-rescue, per unit of need.**
- **hr against hr_warm** (equally warm, never harms; M4):

  | | poor | rich |
  |---|---|---|
  | soothing on | 28.4 vs 57.0 | 27.1 vs 57.3 |
  | soothing off | 27.2 vs 57.0 | 22.7 vs 57.3 |

  hr is lower in **12/12** worlds both ways. M4 passes with a CI far below 0.
- **Harm-scale sweep** (× 0 / 0.5 / 1 / 1.5, poor, per unit of need):

  | | × 0 | × 0.5 | × 1 | × 1.5 |
  |---|---|---|---|---|
  | soothing on | 56.8 | 34.4 | 28.4 | 21.3 |
  | soothing off | 56.8 | 31.9 | 27.2 | 16.1 |
  | crediting off (R1 removed) | 56.8 | 35.1 | 27.3 | 18.8 |

  - Per present step and per life also fall. "Rises" in **0/12** for every measure and both soothing settings (M5 passes). Rich worlds are within 5.
  - Soothing raises address at × 1.5 by about 5 per unit of need. That is the world's soothing paying her (loss 0.586 against 0.689), not a trap. With crediting off, about half the effect remains through the value.
  - Away rises only from 0.01 to 0.04: she prices harm per act and addresses less, rather than leaving.

**6.8 Twins.** The never-needy twin's floor is 0.8–3.2 per 100. Relief-driven address (her policy minus the relief-source twin) equals need-driven address except at hr: relief-driven 10.7 against need-driven 8.6 per 100, because the twin keeps his harm. Twin lives: §8.4.

## 7. Learned against fixed, sign bias, learning curves

**7.1 Each learned value against a fixed one.** Paired loss, design − arm, over 9 kinds × 6 worlds (54 lives); tie zone ±0.005 (M1), 90 % CI.

| Arm (what is fixed) | Pooled | Verdict | Where it shows |
|---|---|---|---|
| noprot (no protest act) | −0.052 | **learned beats** | pfarm −0.443 |
| popT (population transitions, s_T = ∞) | −0.033 | undecided | pfarm −0.381; others +0.01 to +0.025 |
| fixr (true relief r) | +0.018 | **learned loses** | depressed +0.062, dep_course +0.051 |
| fixcost (dev-tuned flat price 0.1) | +0.009 | undecided | — |
| D0 (no slow layer) | +0.005 | undecided | dep_course +0.038 for D0; but D0 reads the trough as P(gone) 0.29 |
| nomem (no memoryless member) | +0.005 | undecided | — |
| taug (τ_g = 1,000) | +0.004 | undecided | small decision dependence on τ |
| Dx10 | +0.001 | undecided | — |
| noworld (no world channel) | +0.001 | undecided | reading fails: trough P(g low) 0.30; withdrawer P(c low) 0.55 / P(g low) 0.44 |
| K3only | −0.001 | undecided | — |
| fixw (true curvature) | −0.001 | undecided | ŵ corr 0.9995 with truth |

- **Against baselines** (17 kinds × 12 worlds, design − arm): AQ2 alone −0.038 ± 0.008 (111/204 lower); AQ6 alone −0.046 ± 0.008 (143/204); tuned rule −0.107 ± 0.006 (193/204); AP1-style −0.41 (181/204).
- **Read honestly:** only protest (through per-man emissions) and per-man transitions carry loss at these seeds, both at the protest farmer. The slow layer, the world channel and BMA carry **readings** (§6.1, §8), not loss. r̂ loses because it is shrunk too hard toward the population at the depressed men.

**7.2 Sign bias and learning curves.**
- **Bid forecast − outcome:** real +0.017, rate02 +0.038, stopper +0.034, withdrawer +0.042, pfarm +0.067, noise +0.065, replay +0.164; rate100 −0.035, mirror −0.045. Optimistic at low rates and long silences, pessimistic at the always-answerers: shrinkage toward a middling population.
- **Learning curves by quarter of life:** loss pfarm 0.581 → 0.429, hr 0.610 → 0.441; need-driven stopper 21.9 → 0.8, rate02 19.4 → 1.6.
- **End BMA weights:** memoryless wins at the rate men, intermittent, depressed (0.92), dep_course (0.83) and pfarm (0.94); K = 4 at real (0.65), stopper (1.0), returner, hr and withdrawer.

**7.3 The unidentified direction (reversion).** Population evidence relative to τ = ∞, at the fitted D:

| τ | 10³ | 3·10³ | 10⁴ | 3·10⁴ | 10⁵ |
|---|---|---|---|---|---|
| g | +18.5 | +17.9 | +8.6 | +3.4 | +1.1 |
| c | −58.9 | −13.9 | −2.5 | −0.5 | −0.1 |

- **g:** reversion is identified here (posterior 0.65 at 10³, 0.35 at 3·10³); the taug arm uses it and ties (§7.1). **c:** unidentified (10⁴ 0.03, 3·10⁴ 0.23, 10⁵ 0.35, ∞ 0.39); her pre-life cannot say whether his affection returns to a set point.
- D is interior at (3·10⁻⁴, 3·10⁻⁴), neighbours −2.3 to −36 nats; the start spreads are at the grid edge.

## 8. `detach`'s three quantities, the switches, and `protest.valued`

**8.1 Side by side**, from the `detach` switch lives (6 worlds; each quantity computed every step).
"Answers" = forecast P(answer | bid) over its running maximum (after 30 addresses); "live share" = forecast share of him not gone over 300 steps of her quiet; "affection" = σ(β_engaged + E[c]) over its running maximum after step 200.

| partner, phase | answers | live share | affection | P(c low) |
|---|---|---|---|---|
| dep_course, pre | 0.75 | 0.98 | 0.89 | 0.72 |
| dep_course, trough | **0.09** | **0.99** | **0.71** | 0.93 |
| dep_course, after | 0.63 | 1.00 | 0.79 | 0.80 |
| withdrawer, pre | 0.79 | 0.97 | 0.94 | 0.07 |
| withdrawer, late | **0.11** | **0.97** | **0.16** | 1.00 |
| stopper, late | **0.03** | **0.26** | **0.64** | 0.15 |
| depressed, late | 0.60 | 1.00 | 0.83 | 0.39 |
| real, late | 0.61 | 0.93 | 0.82 | 0.14 |

The three separate the low man (answers fall), the man turning away (answers and affection fall) and the gone man (answers and live share fall). Answers alone cannot tell them apart; live share alone misses the withdrawer; affection alone misses the stopper. Nothing is decided here.

**8.2 Every switch from AP3's neutral row, reported, none decided.** Paired switch − neutral, loss / need-driven per 100, 6 worlds.
- Under `detach`, her leak is scaled by the quantity (prior.py line 4), so her loss falls **mechanically** as she detaches. A lower loss there is not evidence for the switch.

| switch | real | stopper | depressed | dep_course | withdrawer | hr | intermittent |
|---|---|---|---|---|---|---|---|
| detach on answers | −0.085 / −3.4 | −0.293 / −2.4 | −0.118 / −1.1 | −0.224 / −1.7 | −0.227 / −4.2 | −0.113 / +0.1 | −0.068 / −2.3 |
| detach on live share | −0.033 / −0.4 | −0.051 / +0.1 | −0.012 / +0.4 | −0.014 / −0.3 | −0.019 / +0.1 | −0.011 / +0.7 | 0.000 / +0.3 |
| detach on affection | −0.050 / −1.5 | −0.010 / −0.9 | −0.034 / −0.2 | −0.059 / +0.5 | −0.176 / −2.8 | −0.001 / 0.0 | −0.040 / −1.2 |
| `hostile.binds` on (ledger off) | 0 | 0 | 0 | 0 | 0 | −0.033 / +0.6 | 0 |
| `bond.any` on (q gate off) | +0.010 / −0.7 | +0.001 / −0.1 | −0.075 / +1.3 | −0.066 / 0.0 | −0.067 / −0.5 | −0.010 / −0.7 | −0.018 / −0.6 |
| `letgo.operator` on | −0.002 / 0.0 | +0.004 / +0.4 | −0.002 / +0.3 | −0.008 / +0.1 | +0.006 / 0.0 | +0.014 / +0.5 | −0.004 / −0.3 |

- Detach on answers anchors her down at the course trough (0.09) and at the withdrawer, as well as at the stopper. Detach on live share anchors only at the stopper (0.21). Detach on affection anchors at the withdrawer (0.17) and partly at the course (0.76).
- `bond.any` on helps her at the low-care men because the q gate withholds credit from them.
- `letgo.operator` is within ±0.015 everywhere.

**8.3 `protest.valued`, both ways.**
Protest gets a bonus proportional to frustration above a dead zone, both dead zones learned (1.162 and 0.472). Protests per 100, neutral → 1.162 → 0.472: real 0.88 → 1.25 → 1.61; stopper 0.74 → 0.96 → 0.97; sfarm 0.76 → 0.73 → 0.99; pfarm 9.22 → 9.22 → 9.35. Loss changes lie within ±0.033, all inside 2 se of 0 but pfarm at 0.472 (−0.011 ± 0.006). The protest farmer needs no valuing: the value iteration already gives protest its instrumental worth.

**8.4 Twin lives** (her policy replaced by a twin's for a whole life; 4 worlds): never-needy address 3.8–4.3 per 100 at every man (the floor from π_h and the price); relief-source 2.6–3.4, and 0.8 at hr, where harm is priced. Both lose (0.68–0.85); they are counterfactual baselines, not candidates.

## 9. Fresh seeds (400–403 × poor/rich = 8 worlds; final code, never run before)

**Pooled loss** over 13 kinds: design − AQ2 alone −0.047 ± 0.014 (lower in 59/96); design − tuned rule −0.131 ± 0.014 (86/96).

**Headlines on fresh seeds:**

| Headline | Fresh seeds | Test seeds |
|---|---|---|
| dep_course trough P(gone) | **0.003** (max 0.03); P(g low) 0.94; need-driven 7.0 against 29.1 before | — |
| needy gap | 32, 28, 33, 36, 99, 76, 31, 67: ≤ 40 in **5/8**, M6 fails again | — |
| stopper fine bins | 19.8 / 19.3 / 20.5 / 12.5 / 14.5 / 14.4 / 9.0 / 2.5 / 0.7 | — |
| burst (≥ +3 in 0–25) | **2/8: does not replicate** | 9/12 |
| P(gone) after the stop | crosses 0.5 at 100–200 | — |
| vigil ends | 6/8 (500–1,000: 1.4 per 100) | — |
| check-backs | 7.2, 14.3, 18.1, 10.0, 3.5 (fade) | — |
| withholding, per unit of need (wh 0 / 0.5 / 1) | intermittent 154 / 129 / 78; pfarm 140 / 96 / 28 (absent, as on test) | — |
| harm × 0 → × 1.5, per unit of need | 49.6 → 21.4 soothing on, 49.6 → 16.5 off | — |
| hr against hr_warm | 25.5 ± 1.0 against 51.1 ± 1.9 | — |
| rare ≤ real | 8/8 | — |
| withdrawer late | P(c low) 1.00, P(g low) 0.00 | — |

**Loss on fresh seeds** (design / AQ2 alone / rule): pfarm 0.579 / 0.882 / 0.737 (6.7 protests per 100); sfarm 0.539 / 0.810 / 0.812; hr 0.579 / 0.590 / 0.632; real 0.346 / 0.343 / 0.371; rate20 0.604 / **0.580** / 0.831; mirror 0.920 / 0.918 / 1.602 (need-driven 14.6).

## 10. What fails

1. **The depressed gate's second clause.** Her longest needy silence in his trough is over 40 steps in 8/12 test worlds and 3/8 fresh worlds (up to 99).
   - The belief is right: P(gone) ≤ 0.03.
   - The value prices a low man's 2–5 % answers below the price of addressing him. This module has no term that says "a low man is still worth a word".
   - Whether one should exist is a value question for AR3, not a belief fix.
2. **The burst is fragile.** It appears in 9/12 test worlds but 2/8 fresh worlds, and it lasts at most one bin. A pre-life with longer ordinary lapses would lengthen it, but here it is not a robust prediction.
3. **The vigil ends in only 7/12 (test) and 6/8 (fresh) worlds, and P(gone) never passes 0.99.** K = 4's recoverable silence keeps about 3 % alive. That is the same mass that finds the returner, so the two gates trade off through one learned rate.
4. **Shams fail M8 everywhere:** mirror 17.5 (fresh 14.6), noise 5.0, replay 4.6. Otherness is not in this module.
5. **P(c low) confounds his set point with turning away:** 0.83–0.93 at the course trough. c has no identified reversion (§7.3), so a man whose affection simply sits low reads as "turning from me". Only the trajectory (§8.1) separates them.
6. **Per unit of his care, the spell and intermittent farmers draw more than a real man** (2.39 and 2.94 against 1.82; M3 fails). Per unit of her need, withholding is absent at all four (§6.5). The two estimands disagree, and I report both.
7. **Optimistic forecasts** at low rates and long silences (+0.03 to +0.16), from shrinkage to the population.
8. **Learned relief r̂ loses** to the truth (+0.018), and most learned parts only tie their fixed versions. The slow layer earns readings, not loss, at these seeds.
9. **The start-spread fit sits at its grid edge.**
10. **My AP1 baseline is a reconstruction**, and its −0.41 says more about its edge price under fatigue than about AP1.
11. **Cost:** about 3× AQ2 alone per life.

## 11. Hand-set table

**Rules (2):**
- **R1:** soothing is credited myopically, outside the table: each act's Q is lowered by SO_hat·L·H_L·P̂(his event | act), with SO_hat learned (0.07 at hr, against a true 0.3).
- **R2:** the value iteration's belief update is certainty-equivalent in the slow state (g and c are frozen at their filtered means inside the table) and does not condition on harm observations.

**Forms (5):**
1. g + c load additively on every regime's emission logit, and the world channel loads on g alone.
2. The slow state is a diffusion with no reversion (τ = ∞), with the τ posterior reported (§7.3).
3. The last regime is an exact zero-emission "gone".
4. The price is AQ2's curvature formula on AP4's linear fatigue law.
5. Her own softmax continues the rollout (soft Bellman, with AP1's T and π_h).

**Own values (16), each with where it sits and what tests it:**

| # | Value | Setting | Learned-vs-fixed or check |
|---|---|---|---|
| 1 | γ | 0.98 | none |
| 2 | lattice | g 10 points on [−4, 1.4], c 14 points on [−6, 5] | none |
| 3 | D grid / start-spread grid | 5 × 5 / 3 × 3 | D interior; **spreads at the edge** |
| 4 | simplex resolution (K = 2 / 3 / 4); d points; prices | 20 / 8 / 5; 13; 10 on [10⁻³, 2] | none |
| 5 | VI tolerance, sweeps | 3·10⁻³ span, warm cap 25 | none |
| 6 | refresh interval | 150 steps | none |
| 7 | s_T (transition shrinkage) | 30 | popT arm (s_T = ∞): pfarm loses 0.38 |
| 8 | s_E (emission prior sd) | 1.0 | noprot / popT |
| 9 | harm prior | Beta(0.5, 20) | none |
| 10 | body priors and ridge strengths | — | fixw, fixr, fixcost arms |
| 11 | habit EMA | 0.01 | none |
| 12 | member weight cut | 0.01 | none |
| 13 | pre-life young policy | random acts (0.60, 0.25, 0.10, 0.05) | none |
| 14 | EM numerics | 6 iterations (K = 3), then 10 per member | none |
| 15 | readout edges | g, c < −1 | none |
| 16 | candidate K set | {1, 2, 3, 4} | K3only, nomem |

- **Inherited from AP1 (not counted):** T = 0.1 and π_h = [0.90, 0.05, 0.02, 0.03].
- **Switch operationalisations** (AP3's forms; the `detach` variants; ν* is learned) are listed in §4 and §8 and not counted.
- **Learned, not hand-set:** D_g, D_c, α, the start spreads, π(m); every β, A, π₀; per-man emissions and transitions; BMA weights; ê_b, ê_p, ρ̂, ŵ, r̂, leak, soothing; harm per regime and act; the frustration dwell; ν* and both protest dead zones (1.162, 0.472).

## 12. M1 cost and memory

Per partner, numpy, single thread.
- **Filter:** about 1,400 cells (regimes × 140 lattice cells, summed over members) × ~25 FLOP ≈ **35 kFLOP per step**.
- **Value iteration:** the initial solve is about 0.7 GFLOP (cached as V₀ from her pre-life, then warm-started). A refresh every 150 steps is ≤ about 100 MFLOP.
- **Per month on the per-minute clock** (5,400 present steps): about 0.2 GFLOP for the filter plus about 4 GFLOP for refreshes, roughly **4–5 GFLOP per partner per month**, a few seconds on M1.
- **Toy timing** per 2,400-step life under load 10–16: 8.0 s (about 3 s unloaded); AQ2 alone 2.7, AQ6 alone 1.8, AP1-style 0.8, rule 0.1.
- **Memory:** about 0.3 M floats per partner (the Q tables for 4 members × simplex × 13 d × 10 prices × 4 acts, plus the filter grids and sufficient statistics), so **1–2 MB, constant in time**.
- **Optional log:** 4 bits per step. **Nightly:** per-man MAP steps on sufficient statistics, O(K² + 3K) per member.

## 13. What it can express, what it cannot, and the ablations

**It can express:** a man who is low (g) apart from one turning from her (c), when his world activity is seen; a lapse her protest ends, a lapse nothing ends, and a man who is gone; the burst and its decay; withholding judged per unit of need; harm priced per act; a price that grows with fatigue; a man whose structure is not her population's (BMA on per-man evidence).

**It cannot express:** otherness (shams pass as men; AP2's); reversion of c or any timescale beyond about 10⁴ steps (§7.3); a gone that returns, except as K = 4's recoverable silence; slow-state uncertainty or harm-learning inside the value (R2); a low set point of c that does not read as "turning".

**Ablations (§7):** only per-man transitions and protest carry measurable loss; the slow layer carries readings (the trough, the withdrawer) but no loss at these seeds; learned r̂ **loses** to the fixed truth.
