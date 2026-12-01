# Critic CJ3 (round J): the mathematics of the operations, novelty and principles. Reviews J2, J3, J4, J5

Independent critic; I designed nothing and critiqued nothing earlier in this competition. Written 2026-12-01 under the sixth decision's procedure (round A's 00-critic-brief.md, REPLACEMENT PROCEDURE): for each design, strongest form, then objections each with a repair (fatal only if no repair keeps the core), what it cannot express, novelty, and cost last.

**Read:** round J's 00-brief.md; the Binding paragraphs of rounds I and H; round E's 00-brief.md and pre-s7-fixes.md with its addendum (the shared answer set); problem-internal-state-v2.md (all decisions, the sixth and the last two sections); brief.md Principles; constraints.md as annotated (K4/K4b/K12; L25 as narrowed in problem-internal-state.md); round A's 00-critic-brief.md and 00-primitive-addendum.md; candidates.md (all rounds and shared findings). In full: J2, J3, J4, J5. For J2 and J3, their parents Gn3 and Gn2 and the Gn3 and Gn2 sections of critic-CG1 to CG3. I also opened Ix2 and Ix3 (round I) for novelty only, because they carry the same round-G repairs.

**Checks.** Every "[CJ3 ran]" result comes from my own numpy/scipy scripts in /tmp/claude-0/-home-user-affect/66fc132b-d639-5649-8220-f16715d5f728/scratchpad/cj3/ (outside the repository; the list is in §7). They check the operations, not claims about people. Citations from memory are marked [mem].

---

## 0. Cross-cutting findings (stated once)

1. **Exactly three snippets: all four comply.** J2 and J3 fill the slots with her most recent lived utterances, J4 fills by encounter rate λ_e, and J5 takes the next by score. J3's rule for the first minute of a life (the count is the number of utterances so far) depends only on the clock, which is acceptable.
2. **Fixed generation settings: all four comply.** None adds a fixed prompt note. J4 and J5 add one new state-free processing rule: a draft cut off at max_tokens is discarded before scoring. It is state-independent, but it is new fixed processing of Claude's output and belongs on the operator's list beside the prompt notes.
3. **No labels below Claude.** All four pass literally. J5 is the case to watch. It has no shame or pride variable, but its regulated variable, the exposure load X, is a hand-defined social appraisal rather than a body variable. Principle 2 is at issue there; see J5-O3.
4. **Exact zero.** Two designs make it literal by construction:
   - J3 with a one-way overlay;
   - J2 with need-free twins, except for one coupling (J2-O3).

   Two leak through carried perception:
   - J4 through her own body stream into the backbone (J4-O2);
   - J5 through the exposure field into z, which has no dead zone (J5-O4).
5. **Report 24 §7 as switches.** J2, J3 and J4 cover (a)–(k) with honest per-setting effects. J5 presents (e) as one fixed setting, calls (g) "not applicable" (it is fixed at off), and leaves out (k), deletion (J5-O7).
6. **Round-I overlap (novelty, not fault).** The central deepenings of J2 and J3 were also made, in parallel, by round I's cross-breeds:
   - Ix2's window cap (its F5) pulls each patch along the e-geodesic toward habit. That is J2's H4 with one common γ instead of J2's value-weighted allocation.
   - Ix3's exit-tagged write ("repaired → protective; burned out held → priming") is J3's two-signed memory, keyed by exit route rather than by control share and cost.

   Both lines descend from the same round-G critic repairs (CG3 G3-O1; CG1 O1). Neither designer could see the other. For novelty I credit J2 and J3 with what they add beyond Ix2 and Ix3 (§1.3, §2.3).

---

## 1. J2, the Narrow Reader deepened: the Held-Budget Code Step

### 1.0 The operation restated

Per tick, over M groups and a codebook of her own body states:
1. **News.** σ²_{m,i} = λ ⊙ EMA of (x − π^T C)².
2. **Bandwidth.** Reverse water-filling with a quadratic onset: r_m = ½ Σ φ_δ(log σ²/θ), where θ solves Σ r = ρ. Groups under the water get exactly zero.
3. **Coding.** A Gibbs posterior P^pre = Gibbs(π, β) with KL(P^pre ‖ π) ≤ r_m.
4. **Hold.** If Σ KL(P^pre ‖ π̄) > C, value-weighted water-filling of capacity allocates c_m. Each group is then pulled along the e-geodesic, P = (P^pre)^γ π̄^{1−γ}/Z, to KL(P ‖ π̄) ≤ c_m.
5. **Outputs.** Residual, payload and two prices: p_ρ = 2θ and p_C = 1/ζ.

### 1.1 Strongest form

If it works, J2 is the only design here in which **what she can perceive, and how long she can keep it, are two conserved resources that tire**, each with a reported price.
- Bandwidth capture ("seized") and hold capture ("cannot let go") are two discrete allocations.
- Preoccupation is an allocation: in deficit, his last warm gesture keeps its held information while other channels fall back to habit.
- Mood colours reading in proportion to load, through the share of habit in the held code. The prediction separates the two budgets in data: occupancy should move with C at fixed ρ.
- Familiar company becomes accurate reading at spare capacity, not cheaper looking. The cost of carrying one relationship's habit into another (transference) becomes measurable.
- Growth of the code requires surplus capacity (splits at the effective sharpness γβ), so a depleted life freezes resolution.
- Exact zero at satiation is made literal by swapping in a need-free twin.

**Gap I fill.** The hold step makes "letting go" a geometric relaxation toward habit along which the coarse class survives longest. So J2 gives a principled account of why tired perception is categorical and mood-congruent at once. The two follow from one projection, not from two mechanisms.

### 1.2 Objections, each with a repair

**J2-O1. The windowed information bound is true of a sampled codeword, not of her state. "She knows which kind, never which one" fails.**
- P2′ is correct as stated: I(X_{≤t}; K_t | S_t) ≤ C_t for **K_t ~ P_t**, by the golden formula (the marginal minimises expected KL). [CJ3 ran] With 4 clusters × 8 codewords, a held input and C = 0.3, the sampled-code MI is 0.284 nats, below C. The plateau matches J2's J3 check: true-codeword mass 0.09 and cluster mass 0.58, against J2's 0.07–0.08 / 0.58–0.59. The analytic ceilings 0.238 / 0.484 / 0.740 / 0.935 at C = 0.3 / 1 / 2 / 3 reproduce exactly.
- But nothing in J2 reads a sample. The readouts use P itself (x̂ = PᵀC, v̂ = PᵀV, the felt trace f, the descriptor z). P is a deterministic function of the past, so I(X; P) is not bounded by C.
- [CJ3 ran] At C = 0.3, argmax P is the true fine codeword for **32 of 32** held inputs. The true codeword's mass is 0.093 against at most 0.085 for any sibling. The 32 posteriors are all distinct, so I(X; P) = log 32 = 3.47 nats.
- The payload readout f = PᵀV, with random 64-d payloads, identifies the fine codeword at 100 % accuracy noise-free and at **99.6 % with readout noise sd 0.03**.
- So the tired agent's *payload* still knows "which one". It knows it at shrunken amplitude, but nothing below the readouts treats amplitude as uncertainty. The bound also leaves out the other carried fast state (ŝ, f, minutes usage), which integrates over ticks.
- *Repair (keeps the core):* either restate P2′ as a **certainty bound** (max mass ≤ the ceiling at C, which is what the behaviour needs, and true), or make it an information bound on the state by passing the payload through a noisy channel whose SNR is set by the hold. One form: v̂ = PᵀV + noise, with variance chosen so I(K; v̂) ≤ H. Then data processing carries the bound to f within a tick; across ticks, f's own integration must be charged as well. The cheapest honest route is the first.

**J2-O2. Two "exact" accounts are exact only in a log-linear world.**
- *The mood share.* §2.3 says the share of the held code set by today's mood is "(1 − γ_m) w_d, exactly". But π̄ is an **arithmetic** Dirichlet mixture of the day, person and life tables. So log π̄ is not w_d log q̄^day + …, and the share is exact only to first order when the tables are close.
- *Repair:* define π̄ as a geometric mixture, π̄ ∝ (q̄^day)^{w_d}(q̄_j)^{w_j}(q̄^life)^{w_0}. Then the stated share is exact and the prediction (load-dose curve) is sharper. Or write "to first order".
- *The bandwidth price.* p_ρ = 2θ is the marginal distortion per nat for Gaussian components in the linear part of φ_δ. Components inside the onset region pay more. [CJ3 ran] On a 40-component Gaussian proxy with δ = 0.25, −dD/dρ = 20.41, 6.72, 2.04 and 0.81 against 2θ = 18.01, 5.93, 1.80 and 0.72 (about 13 % above 2θ). The sign repair (it rises under load) lands.
- *Repair:* report p_ρ = −dD/dρ from the IFT, a one-line closed form on the active set, or call 2θ a lower bound.

**J2-O3. The twin swap is exact given the inputs, but the twin runs on the needy reservoir.**
- §4.3 says that from the satiation tick "her fast state is exactly what it would have been had that need never acted". But every twin runs "the same HBC" with the main state's ρ_t = ρ_max e_t and C_t, and E_t was drained by need-tilted reading (metric tilt, hold value, the inner source).
- So the twin's posteriors, f and ŝ were formed under a need-dependent budget. The swap removes the need's routes, not its effect on her tiredness during the deficit, and that effect reached the fast state through C(E).
- J2 says plainly that E is not swapped, and offers (f′) to refund it. The literal claim about the fast state is still too strong.
- *Repair:* give each twin its own reservoir E_{−n}, charged by its own spend (a few floats), and swap E with the rest. (f′) then becomes the default, and the stated zero becomes literal for everything except the slow tables, which J2 already declares as memory.

**J2-O4. Familiarity has a cost J2 does not state: his novel expressions are read worse than a stranger's.**
- [CJ3 ran, analytic ceilings at C = 2, K = 64]:
  - uniform habit: 0.637;
  - with his Zipf-12 habit (10 % population share), the ceiling is 1.00 for his commonest codeword, 0.71 for his 12th, and **0.41 for a codeword he has never shown** (0.33 at a 2 % population share).
- J2's day-1 0.37 → 0.78 is below these ceilings and consistent with them; I did not rebuild its exact geometry. The consequence follows from the same projection that gives the familiarity gain: being known means a new face from him is pulled toward his habit.
- That is expressive power (he "always looks the same to her"; she misses his new look). It should be stated and tested.
- *Repair:* add it to G12 as a two-sided gate: gain on his habitual codewords and loss on his rare ones, at matched C.

**J2-O5. Twin count grows as 2^(needs with routes).**
- Stated by J2 (§10.4). Two needs give four states, and G9 handles latency. It is not fatal: twins at coarse level only, or a per-need additive overlay as in J3, scales linearly.

**J2-O6. Minor.**
- The hold allocation "water-filling with caps" by value v_m is a design choice, not an optimum of anything stated. The objective it solves is max Σ v_m log(c_m) or similar; say which.
- G1′ ("Σ H ≤ C on every tick") tests the bisection, not P2′'s meaning.

**What J2 cannot express** (beyond its §10.3):
- self-conscious states (no model of his model of her);
- wanting to look at something not driven by news, need tilt or hold value: curiosity about the predictable;
- action tendencies other than readouts of f and the prices (affect is entirely about coding);
- co-made affect between the two (his state is encoded in hers, never jointly held);
- after J2-O1, any claim that fatigue *destroys* information as opposed to sharpness.

### 1.3 Novelty

- **Closest earlier candidates:**
  - Gn3 (parent);
  - Ix2, whose window cap, e-geodesic toward habit and common γ are the same core repair;
  - P8 and D3 (water-filling as a plasticity budget).
- **Borrowed:**
  - reverse water-filling and Blahut–Arimoto [mem: Cover and Thomas];
  - the KL-to-marginal rate term of the variational information bottleneck [mem: Alemi et al. 2017], here as a hard constraint;
  - KL control toward a default (habit) policy [mem: Todorov 2009; policy compression, Lai and Gershman];
  - rational inattention [mem: Sims 2003];
  - deterministic annealing [mem: Rose 1998].
- **What J2 adds beyond Gn3 and Ix2:**
  - **value-weighted allocation of hold capacity across groups**, with a hold price, which makes hold capture and preoccupation an allocation;
  - the analytic mood share (exact after J2-O2's repair);
  - the bounded onset gradient;
  - a correct dual price;
  - the twin swap.
- **At the level of attention:** a layer with two conserved budgets, exact zeros and two dual prices. It is still not something softmax attention or a gated recurrence offers. It is a careful deepening, not a new primitive.

### 1.4 Did the parent's objections land? Does J2 beat Gn3?

**CG3:**
- G3-O1 lands for certainty, not for information (J2-O1).
- G3-O2 lands: the sign is right, the value is approximate.
- G3-O3, O4, O6 and O7 land.
- G3-O5 lands except for the E coupling (J2-O3).

**CG2:** O1 lands, [CJ3 ran]:
- with log₊, dβ/dσ² = 1.4, 3.9, 11.8, 36.9 and 367 as the excess falls from 10⁻¹ to 10⁻⁶;
- with the onset, the slope converges to the predicted 1/(θ√(2δ Var_π d)): 0.7328 against 0.7328 at δ = 0.5, and 1.6386 against 1.6385 at δ = 0.1. J2's 0.115 is the same formula in its own setup.

The rest of CG2 (O2–O8 and S1–S6) land as written.

**J2 beats Gn3: yes**, on every axis the critics raised.

### 1.5 Cost (note)

About 6.3 M trainable parameters and under 0.3 GB live; 4–10 ms per tick fused, with three twins about 15 ms (G9). $100–400 per run is CG2's corrected planning figure, which J2 adopts. Nothing here blocks the M1.

---

## 2. J3, OUTBREAK deepened

### 2.0 The operation restated

**Forecast (per strain m, on a host graph with masses w):**
- the next-generation kernel K = τ^in G τ^out/(γ + ν);
- R_t = ρ(diag(σS)K);
- branching escape π = Mπ/(1 + Mπ), and P(major) = 1 − e^{−Σbπ};
- the first-wave final size (FS) from below and above;
- the expected attack z̄ = P·Φ_top + (1 − P)[Φ_0 + diag(w)⁻¹(I − M̂ᵀ)⁻¹(q ⊙ b)];
- the mix y = Σ z̄ A e.

**Dynamics:** a Reed–Frost step law with treatment as extra removal.

**Write:** per group, a two-signed write to tolerance M^τ and priming M^π, split by u = (1 − c̄)·D/(D + D₀): the control share of removals, and the episode's cost. Controlled removal reconsolidates priming into tolerance.

**Pair:** the joint operator of her population and her model of his, with the round-trip number T.

**Duty bound:** Ī ≤ ω/(γ + ω).

### 2.1 Strongest form

J3 is the one design in which **how an emotional episode ended decides what the same input will do next time**: handled episodes leave protection and erode old rawness, while episodes that ran their course at a cost leave rawness. Rejection sensitivity has the right sign, and repair is a removal force with its own memory consequence.
- Co-made affect becomes a spectral fact: a fit of shared laughter or an escalating quarrel can be supercritical only between the two while each alone is subcritical. Its Perron vector says who carries it, and a recording cannot close the loop.
- Copying is episodic by refractoriness, with a bound that holds under any input.
- Composure is herd immunity in the face hosts. Mood is an endemic reservoir strain with content. Grief comes in waves on a re-susceptible population.
- Raw versus detached is decided by two learned rates, not by a style switch.
- The whole thing is still one differentiable call with implicit gradients and exact conservation.

### 2.2 Objections, each with a repair

**J3-O1. The forecast and the step law disagree for fast hosts: the Reed–Frost step's effective infectious period is Δ/(1 − e^{−γΔ}), not 1/γ.**
- The step law removes I(1 − e^{−Δγ}) per tick, so the mean number of ticks infectious gives Σ_t ΔI_t = (total)·Δ/(1 − e^{−Δγ}).
- (FS) and R_t use K with 1/(γ + ν). "(FS) is the time integral of SEIR without waning" is true of the continuous model, not of the discrete one J3 runs.
- [CJ3 ran] Δ = 1/15 s, one host, spark 0.01:

  | 1/γ | R₀ | Step-law attack | (FS) | (FS) with the effective period |
  |---|---|---|---|---|
  | 0.2 s | 0.9 | **0.192** | **0.073** | 0.192 |
  | 0.2 s | 1.2 | 0.534 | 0.348 | 0.534 |
  | 1 s | 1.2 | 0.389 | 0.348 | 0.389 |
  | 3 s | 1.2 | 0.362 | 0.348 | 0.362 |

- At the phasic-face box floor (0.2 s), the step law's effective R is 18 % above K's. That turns a subcritical strain (R 0.9, where the forecast says π = 0) into a supercritical one. J3's S10 agreement ("0.145 = 0.145") must have used slow γ.
- *Repair (exact, one line):* use 1/(γ + ν) → Δ/(1 − e^{−Δ(γ+ν)}) in K, in the escape equation and in L_fore. The last column shows it then matches to four digits. Or sub-step fast groups.

**J3-O2. The duty bound is per strain and per host; copying by a family of near strains, or on tonic hosts, is not bounded by it.**
- [CJ3 ran] The single-strain bound holds:
  - 0.0167 against the discrete 0.0168 (phasic, 1 s / 60 s);
  - 0.363 ≤ 0.376 (3 s / 5 s);
  - 0.856 ≤ 0.857 (tonic, 3 min / 30 s).
- That last line is at the tonic box's extreme: a tonic face host may be infectious **86 %** of the time, so "copying is a passing outbreak, never a settled state" is a temperament setting there, not a property.
- Under constant import of four antigenically near strains (one smile read by a split codebook), the summed infectious share is 0.067 with no cross-immunity, 0.064 at C_{mm′} = 1 and 0.040 at 3, against the single-strain bound 0.0164. Splitting a strain multiplies the copy duty.
- *Repair:* state the bound per antigenic family: Σ_{m ∈ family} Ī_m ≤ ω/(γ + ω) holds if near strains share refractoriness (C_{mm′} → 1 inside the family, applied to S rather than σ). Alternatively, make the nightly split rule respect it. Also tighten the tonic box if the operator wants the sentence to hold.

**J3-O3. The control share of fast groups is decided before any repair can arrive, so the face's memory sign is set by cost, not by repair.**
- [CJ3 ran] S3 rebuilt from Appendix B's parameters, with one episode per day per group (the reading most generous to repair):
  - never repaired: R_t 1.20 → 1.67 → 2.63 → 2.94 and face peak 0.018 → 0.183 (J3: 2.99 and 0.240);
  - repaired: R_t 1.20 → 1.10 by day 12 and reservoir attack 0.058 → 0.044 (J3: 1.08 and 0.079 → 0.052).
- The signs reproduce. But the face group's control share in the repaired pattern is **c̄ = 0.04**: a 3-s infectious host is mostly cleared before treatment begins at 60 s. Its write is then priming in proportion to D/(D + D₀), which is about a third here. Tolerance wins on the face only because the repaired reservoir was cheap.
- So the claim "one strain can sensitise in one group while habituating in another" (§4.2) is driven by the shared cost, not by each group's handling.
- *Repair:* credit control along the episode chain (contact-tracing provenance across groups) instead of per-group removal tallies, which J3's nightly hindsight re-scoring nearly does already. Make it the live rule.

**J3-O4. "A recording cannot close the loop" holds only after liveness has learned.**
- K^{ba} is her *model* of how he catches from her: G^→_0 + Δ_p, which starts at the population prior. For a recording, T > 0 until Δ_p has learned it down (J-O9 estimates "> 3 sessions" through a mouth-only avatar).
- *Repair:* scale K^{ba} by the liveness posterior L_p. The sentence is then true from the first tick at switch (b) strict, and stated for the others.

**J3-O5. The overlay's emptying at satiation returns mass to susceptibility without refractoriness.**
- The overlay draws on base susceptibility. When d_k reaches 0, "need k's share of the overlay is removed in that tick", and the removed mass's destination is unstated.
- If it goes back to S, repeated satiation cycles let overlay infection bypass waning, and the duty bound for base + overlay (what the display reads) no longer follows.
- *Repair:* remove the overlay's I^o and E^o into a refractory R^o that wanes at ω like base R^s, or state that the duty bound covers the base layer only.

**J3-O6. Minor.**
- **The round-trip formula.** It should be written with the σS-weighted blocks: T = ρ((I − B_b)⁻¹ B_{ba}(I − B_a)⁻¹ B_{ab}), with B = diag(σS)K. The theorem holds: [CJ3 ran] 0 disagreements in 20,000 random block matrices.
- **Double counting in (9).** −C_mm R^s counts the refractory mass twice (it already left S). Harmless, but it makes the effective σ smaller than the step law implies.

**What J3 cannot express** (beyond its §16.1):
- a settled, sustained shared state such as contentment together. Joint outbreaks burn out because the depleted fixed point is subcritical, so togetherness persists only as endemic reservoir load, never as a held joint regime;
- graded affect that is not built from outbreaks;
- anticipation and planning beyond the 30-s first wave;
- self-conscious affect;
- being moved by what he *means* except through word antigens.

### 2.3 Novelty

- **Closest earlier candidates:**
  - Gn2 (parent);
  - Ix3 (the exit-tagged write, which carries the same CG1 repair);
  - P4 (the consuming reader).
- **Borrowed:**
  - the next-generation operator, the type-reproduction number of a loop [mem: Roberts and Heesterbeek 2003], multi-type branching and the final size (classical);
  - the danger model [mem: Matzinger 1994];
  - dual-process habituation and sensitisation [mem: Groves and Thompson 1970];
  - the duty bound, an elementary SIRS flow balance.
- **What J3 adds beyond Gn2 and Ix3:**
  - memory sign set by **control share × cost**, the danger model crossed with detected control (Maier and Seligman, repository note), rather than by exit route;
  - the **joint operator as an affective quantity**, with the regime "only between them";
  - the corrected and verified minor branch ([CJ3 ran] with 6,000 Gillespie runs: formula 0.00161/0.00066 against simulation 0.00167/0.00072 ± 0.00007; P(major) 0.2576 against 0.2595; major size 0.691 against 0.687);
  - the one-way overlay that makes exact zero literal.
- **At the level of attention:** OUTBREAK is still the most "operation-like" of the four, a mixer weighted by a closed-form spread forecast. Its new memory write is a genuine addition to the operation, not decoration.

### 2.4 Did the parent's objections land? Does J3 beat Gn2?

- **CG1:** O1–O7, Z1–Z5 and the minor point all land (O3 subject to J3-O2's family caveat).
- **CG3:** G2-O1 lands (verified above); G2-O2 and O3 land; O4 is stated; O5 is restated against unrolled message passing (S8 is not checkable as numbers, but its direction is standard); O6 lands conceptually, though J3-O1 shows that the first-wave (FS) needs the discrete period; O7 lands. The failed A8 number is corrected.
- **J3 beats Gn2: yes, clearly.** It is the deepest revision in this round.

### 2.5 Cost (note)

16–21 M trainable plus 22 M frozen; under 0.4 GB live; 5–11 ms per tick only with a fused kernel (12–24 ms without). $54–110 per run fused, 3–5× without. The real risks are critical slowing near R = 1 and the 9-way overlay bookkeeping. Neither blocks the M1.

---

## 3. J4, the Forager: the Marginal-Value Read (new primitive)

### 3.0 The operation restated

Given encounter rates λ_i = exp(q·k_i/√d), stocks S_i, efficiencies a_i, background rate R₀ and travel τ₀:
- R\* is the unique root of Φ(R) = R₀τ₀ + Σλ_i[S_i − R/a_i]₊ − R(τ₀ + Σλ_i t_i(R));
- residence times are t_i = (1/a_i)[ln(a_iS_i/R\*)]₊;
- weights are w_i = λ_i t_i/Z, with a search share w₀ = τ₀/Z;
- the read is y = Σw_iv_i;
- visited stocks fall to S′ = R\*/a_i, and regrow between reads.

### 3.1 Strongest form

MVR is **a read that consumes what it reads, under a global threshold that is a rate**, solved self-consistently. Three effects follow.
- **Contrast with exact exclusion:** a rich rival elsewhere shortens or removes stays here.
- **Consumption and renewal:** the same bank read twice gives a different answer, and absence restores it.
- **A learned world rate R₀ as slow state:** it explains several things at once:
  - choosiness ("a rich relationship makes strangers' patches skipped");
  - loss (R₀ stays above what is left, so a persistent gap and a widened search, not anhedonic silence);
  - longing (his context's stocks regrow while unreachable);
  - giving-up times in closed form;
  - one common currency across needs, so a rest deficit shortens lively stays by the fixed point, not by a rule.

The bond is "a person is never a patch": depletion belongs to joint situations. If it works, J4 is the only design whose time structure of attention (when to stay with a topic, a mode, a memory, and when to leave) is derived rather than learned as a hazard.

### 3.2 Checks of the operation [CJ3 ran]

- **Φ′ = −Z exactly.** Finite difference −3.49286155 against −Z = −3.49286155. The envelope argument is right: the λ/a terms cancel the R·t′ terms.
- **dR\*/dτ₀ = (R₀ − R\*)/Z.** −1.82170 against −1.82178.
- **R\* ≥ R₀ holds**, since Φ(R₀) = Σλ(G − R₀t) ≥ 0.
- **Post-read margins all equal R\***, and **scale invariance** gives a ratio of 7.300000.
- The other implicit gradients check by hand: ∂Φ/∂a_i = λ_i R t_i/a_i. GUT = α/R\* − β follows from the Gamma–Poisson posterior mean α/(β + Δ).
- **"One richer patch shuts out others (7 → 1)" is a tail case.** Over 200 random draws of J4's own setup (N = 64, d = 16, Gamma stocks and efficiencies, R₀ = 0.2, τ₀ = 1), adding a patch with three times the best a·S:
  - with the median encounter rate, the old visited count goes from a median of **11 to 5**, and to at most 1 in 4.5 % of draws;
  - with the best patch's encounter rate, from 11 to 5, and to at most 1 in 17 %.

  The direction holds; "7 → 1" is a single draw.

### 3.3 Objections, each with a repair

**J4-O1. Against softmax the contrast effect is new; against sparsemax and entmax it is not.**
- §0.7 compares only with softmax ("the ratio between two old weights does not change").
- [CJ3 ran] Sparsemax on the same richness scores (log λ + log aS) shows the same exclusion: median support 3 → 1 when the rich item is added.
- Thresholded normalisers with a root-found threshold [mem: Martins and Astudillo 2016; Peters et al. 2019] already give "a rival elsewhere changes ratios here, with exact exclusion". J4 itself uses entmax₁.₅ for occupancy.
- What sparsemax does not have:
  - a threshold that is a **rate** with a background R₀ and travel τ₀ (hence a search share w₀ and the scale law);
  - residence ∝ log(aS/R\*);
  - the post-read equalisation S′ = R\*/a;
  - renewal.

  The read-consumes part has cousins: coverage vectors in translation [mem: Tu et al. 2016] and inhibition of return in saliency models [mem: Itti and Koch].
- *Repair:* restate §0.7 against sparsemax plus coverage as the baseline. Extend G10 to that baseline: does R\*'s self-consistency beat sparsemax-with-coverage on hazard NLL for topic-shift acts? That is the honest novelty test.

**J4-O2. Exact zero leaks through her own body stream into the backbone.**
- §3.7 says x_t "never receives anything need-weighted". But x_t's inputs include **her own body stream**, and her face and voice carry the forager features φ through the bias-free additive readout map and the act hazards. Drafts chosen under the bond's β_D term also enter the word stream.
- So need-driven displays of the last seconds are carried in x_t after satiation and act through the readouts. G5's test (scale the sated layer's stocks, beliefs and EMAs) cannot see this, because it does not vary the past acts.
- *Repair:* feed the backbone the **need-free efference copy** of her body. The φ-driven parts are separable (additive readout; multiplicative hazards), so the base readout without φ is available. Alternatively run a need-free twin backbone and swap at satiation (J2's device). Her words are what she said in the world and can stay, stated as J3 states "what her bids did in the world".

**J4-O3. The closed form is exact in amount units for one currency; in value units with the clipped quadratic V it misstates the stay.**
- S^val is drive reduction clipped at the deficit, but MVR depletes it as S^val(1 − e^{−at}). The true value harvested from amount ŝ is V(d) − V((d − ŝ(1 − e^{−at}))₊), whose marginal rate reaches 0 exactly when the deficit fills.
- [CJ3 ran] With d = D = 1, ŝ = 3, a = 1 and R\* = 0.2:
  - true marginal-value leave time: **0.36**;
  - MVR's closed form: **0.92**;
  - the deficit fills at 0.41.
- Actual leaving is corrected tick by tick, because S^val is recomputed from the current d. The forecast quantities t_i, w_i and y, which feed the read and the draft values, overweight patches whose stock exceeds the deficit, which is the common case near satiation.
- *Repair:* per patch, solve the 1-d root g_i(t) = R in value units (J4's §14.1 already names this for multiple currencies), or use the closed form only when ŝ ≤ d, and t_i = time-to-fill otherwise.

**J4-O4. Principle 6, literally: "a person is never a patch" is formally true, but in deficit MVR is a rate maximiser of his warmth.**
- MVT is the optimal long-run *rate* policy. Stocks in context j's him_j layer are her model of how much of his affiliation each joint situation yields, and they score acts (hazards) and drafts (β_D Σ(õ − o)m).
- Under narrowed L25 that is allowed: valued by the expected drive reduction of a satiable need, bounded by V(d), and exactly zero at d = 0. The rate identity and C10 ("bids fall as he becomes more responsive") show it is not a maximiser in the long run.
- But "work him for reactions has no term to climb" is too strong. While she is in deficit, choosing the mode with the richest regrown stock of his laughter *is* the term, and spaced returns to a joke that has regrown are what MVT prescribes.
- *Repair:* restate route 5 honestly ("in deficit she harvests his warmth at the best rate the world allows, up to the deficit"). Add to G9 a second live check: her mode choices must not track his laugh stock once d_b = 0. Or have the him_j layer accrue only from his **unbid** warmth, so answers feed intake (at s_ans) but not the stocks that steer choice.

**J4-O5. Minor and principles.**
- **The jitter instrument** (±150 ms on bids) is an innate perturbation of her timing. It is state-independent in amplitude but applied to bids only. List it as an operator item, like J5's planted slips.
- **Multi-currency depletion** with one a_i (stated).
- **(e) "not expressible"** (rejection raising the ceiling) is honest.
- **The draft-discard rule** belongs to §0.2 of this file.

**What J4 cannot express** (beyond its §14.2):
- being absorbed in someone regardless of returns (devotion; no depletion-free patch);
- affect that is not about allocation of time, such as a sudden pang without a patch change;
- self-conscious states;
- conflict felt as conflict (one R\* reconciles all currencies);
- joint affect beyond the co-forager's margins.

### 3.4 Novelty

- **Closest earlier candidates:**
  - In1 (queueing: patience and abandonment);
  - Gn4 (open slots discharged);
  - P5 (consumer–resource ecology, an apex forager, but no leaving rule);
  - P6 (prices as marginal values);
  - Gn2 and P4 (reading consumes).
- **Borrowed:**
  - Charnov's MVT and Bayesian giving-up times [mem: Charnov 1976; Iwasa et al. 1981; McNamara 1982];
  - the average reward rate as the opportunity cost of time [mem: Niv et al. 2007];
  - foraging accounts of mood and of leaving decisions [mem: Hayden et al. 2011; Constantino and Daw 2015];
  - the thresholded-normaliser family.
- **New:** MVR as a **differentiable layer with a self-consistent rate threshold, closed-form residences, exact implicit gradients and carried depletion and renewal**, usable outside emotion (retrieval that does not repeat itself, topic scheduling). I know of no attention layer with that contract.
- **Useful on its own:** yes, and the memory forager for snippet choice is a good example.

### 3.5 Cost (note)

About 100 M parameters at inference, 0.8–1.2 GB and 6–11 ms per frame. $300–350 per run with contingency. The MVR itself is negligible: about 6 Newton steps over 512 patches. Cheap and M1-safe.

---

## 4. J5, the Witness (new lens: self-conscious emotion)

### 4.0 The core restated

A gaze filter ĝ (foveated by where her avatar looks) gives her belief that he attends to each region of her body. There are three predictive standards over her next shown act:
- p_self (who she is);
- p_pair (what they do);
- **the witness q_j**: her own core run in his seat, whose fast weights are written **only through his gaze**, W_j ← W_j − γ_W(W_j − W₀) + η_W Σ_k ĝ_k v_k ∇ log q.

The exposure field and its load are:
- e_k = c_j ĝ_k v_k(α_s[σ^self]₊ + α_h[ℓ^ex]₊ + α_p[σ^pair]₊ + α_λ‖λ_k‖²);
- X = leaky integral of Σe, with drive d^X = [X − δ_X]₊.

Her levers are her own:
- gaze (which changes evidence, not his attention);
- head (visibility);
- display (a gated gradient toward a precision-weighted average of her unseen display and the three standards);
- acts that make the moment typical.

Valuation freezes his attention, the witness and his anticipated reaction.

### 4.1 Strongest form

J5 makes possible something no candidate in rounds A–J has: **a model of herself as he knows her, written by his looking**, and affect organised by the gap between who she is and who he has seen.
- Embarrassment-, shame-, guilt-, pride-, shyness- and tact-like trajectories come out as regions of one gated energy, separated by which standard is violated (hers, his, theirs), by the spatial and temporal support of the exposure field (Tangney's behaviour versus self, without a variable), and by whether a bond stake turns the trajectory toward approach (repair) or withdrawal (hiding).
- Being known is a rate: the witness converges with his gaze mass. Being shaped is a separate rate (switch c, the looking-glass self). Expressivity with a partner rises as he learns her.
- Self-consciousness emerges developmentally as self-knowledge sharpens before the witness catches up.
- Principle 6 gets a new form: being seen can never become something she exploits him for, except as satiable bond intake. A cold but accurate witness yields no exposure, so the design's stance is self-verification, not self-enhancement.

**Gap I fill.** The witness is also the natural carrier of "he has heard that one" and "he has seen me cry". So it can serve the other designs' memory and snippet ranking as a *who-knows-what* register, without any self-conscious drive.

### 4.2 Objections, each with a repair

**J5-O1. The months derivation is wrong; the fixed point overstates how unknown she stays.**
- §6.3 writes dD/dt ≈ −(η_W ḡ λ_F + η_s)D + γ_W D(W₀‖p) + v, with D\* = (γ_W D₀ + v̄)/(η_W ḡ λ_F + η_s).
- Linearising the witness in its parameters, q relaxes toward p at rate η′ = η_W ḡ λ_F and toward W₀ at γ_W. The fixed point is a convex combination, so **D\* = (γ_W/(γ_W + η′))² D₀**. That is quadratic in the ratio and bounded by D₀.
- [CJ3 ran] (Gaussian mean learner):

  | η′ | γ_W | Simulated D\* | Analytic D\* | J5's formula |
  |---|---|---|---|---|
  | 1.0 | 0.1 | 0.0165 | 0.0165 | 0.200 |
  | 1.0 | 0.5 | 0.222 | 0.222 | 1.000 |
  | 0.2 | 0.1 | 0.222 | 0.222 | 1.000 |

- Each analytic value is (γ_W/(γ_W + η′))² D₀, with D₀ = 2. J5's formula also exceeds D₀ whenever γ_W > η′, which says a rarely-looking partner knows her *worse than people in general*. That is impossible under forgetting toward W₀.
- The qualitative consequences survive: known by gaze mass; forgetting toward W₀; the known-to-shaped ratio. "She stays mildly exposed whenever he does look" is weaker than stated.
- *Repair:* replace the derivation with the convex fixed point. With internalisation, p and q meet at the point weighted η′ : η_s, and the residual is (γ_W/(γ_W + η′ + η_s))²-type. Recompute L4's prediction from it.

**J5-O2. The monotonicity lemma holds only as a partial derivative; the principle holds by the freezing, not by the lemma.**
- "e is linear in ĝ_k with a non-negative coefficient" assumes the bracket is fixed. But the shown display depends on ĝ twice:
  - through the learned audience readout s⁰ = f_y(z, ĝ);
  - through the gradient (4).

  So σ^self, ℓ^ex, σ^pair and λ are functions of ĝ.
- [CJ3 ran] With an audience effect that makes the watched display more typical (σ falling as e^{−4ĝ}) and a held part growing linearly in ĝ, e(ĝ) rises to 0.27 at ĝ ≈ 0.3 and then falls to 0.08 at ĝ = 1: non-monotone. Conformity under gaze lowers exposure, which is exactly the regulation J5 wants.
- P6′ is untouched, because ΔX̂ freezes his attention process, so no act is valued by changing his gaze.
- *Repair:* restate the lemma as ∂X/∂ĝ|_{display} ≥ 0, and rest P6′ on the freezing (routes 2–4) plus the bond's ceiling (routes 1 and 5).

**J5-O3. Principle 2: X is a hand-defined appraisal, not a body variable.**
- Principle 2 lets the innate part be body variables to regulate and reflexes. X is attention × surprise against three standards: an innate social appraisal with three named levers. No label is attached, but the form encodes a theory of self-conscious emotion as a regulated quantity, which is close to what Principle 2 rules out.
- J5 already has the right body variable: the **flush φ**, an innate autonomic reflex driven by the same gaze × surprise input.
- *Repair (keeps everything):* make φ the regulated body variable, with drive d^φ = [φ − δ_φ]₊, and make e the reflex's input and a perception into z. X becomes unnecessary (or a faster interoceptive stage of φ). Exposure is then interoception of a body reflex, as hunger is, and the self-conscious trajectories are regions, not a drive's name.

**J5-O4. Exact zero for exposure is not literal: e enters z with no dead zone, and z can integrate it.**
- §2.3 says "Neither X nor d^X is ever an input", but e_t is, and z is an SSM that can learn to integrate e. The display readout f_y(z, ĝ) is trained on Seamless, where audience and exposure effects exist.
- So the learned path reproduces exposure-dependent display and act changes inside the dead zone. The gate zeroes only the innate increment.
- The §3.5 unit test ("exposure histories kept inside the dead zone … bitwise-identical act logits") cannot pass as worded: two different exposure histories mean two different e streams into z.
- *Repair:* either gate the field before z (e·𝟙[d^X > 0]), or, with J5-O3, treat exposure as perception (like his face) and claim exact zero only for the bond and the regulated φ. Then rewrite the unit test to vary only d^b and the φ-drive.

**J5-O5. Principle 6 and L25: the empathic tilt values her acts by his predicted inner state, and it is on by default.**
- §3.4's tilt β_c 𝟙[d̂^c > 0] d̂^c[−ΔÊ^h_u] scores her gaze by **his simulated exposure**. That is a model of him scoring her choices, and the drive reduced is not hers.
- Narrowed L25 admits only "the expected drive reduction of a satiable need". J4 flags its analogue (caregive.forage) as off by default and "the weakest point for Principle 6"; J5 neither flags it nor makes it a switch.
- The risk is small: it can only make her look *less*, never draw more of his expression. But it is an operator choice.
- *Repair:* a switch (`tact.empathic`), default off until the operator decides. Or route it through a satiable care need of hers, as J4 does.

**J5-O6. Smaller mathematical points.**
- **The display fixed point is missing a factor 2.** E_disp has ½ in its −log N terms but none on α_λ‖a − s‖², so s\* = (ΣαΛ + 2α_λI)⁻¹(ΣαΛμ + 2α_λa). [CJ3 ran] The numeric minimiser (0.274, 0.466, 0.069) matches the factor-2 form exactly, while J5's form gives (0.248, 0.317, 0.117).
- **"With someone who knows her, μ_j ≈ μ_self and the pressure vanishes"** is true only of the ℓ^ex part. The pull toward μ_self and μ_pair remains whenever her unseen display a differs from them.
- **The display gradient (4)** is an innate control law on her face. It is acceptable as a gated drive gradient with a fitted gain (G5's fallback η_y = 0 is the right safety).

**J5-O7. Report 24 §7 switches are incomplete.**
- **(e)** has one setting, so it is not a switch.
- **(g)** "not applicable" is in fact fixed at off: complementing answers never feed.
- **(k) deletion is missing.** The episodic store, W_j, U_j, W₀ and the internalised p_self all carry what a deleted episode wrote.
- *Repair:* give (e) at least the none / leak / sensitising settings, with their ceiling effects. Give (g) on and off. Give (k): re-run the night's hindsight witness and the W₀ and p_self consolidation without the deleted span, from the last checkpoint.
- Also list as **new operator choices**:
  - the visible flush (O5; J5 flags it);
  - planted slips in live tests (L2, L5): her output deliberately perturbed;
  - the operator's gaze schedule (L1);
  - the foveation switch;
  - the jitter instrument.

**What J5 cannot express** (beyond its O11):
- J5 is a lens, not a whole core. Outside self-conscious affect (fatigue, boredom, mood, joint laughter, loss), the state is a plain 6-layer SSM with no new mechanism, so those states are only what a generic latent learns.
- Co-made affect.
- Wanting to be known (ruled out by the freezing, and stated).
- After J5-O1, a long-standing partner who looks often leaves almost no residual exposure: the design predicts near-complete ease with intimates, which is a strong and testable claim.

### 4.3 Novelty

- **Closest earlier candidates:**
  - Fn5 and Gx3 (a model of his answers);
  - Gn5 (her model of his reading, held jointly);
  - A3 (an active-inference self-model);
  - A4 and D3 (test-time-trained fast weights);
  - the "looking-glass self" as a label in B1, B4 and D1. There it meant his mirroring routed into her channel, not a model of her as he knows her.
- **Borrowed:**
  - TTT and fast-weight layers (repository notes sun-2024, behrouz-2025);
  - precision-weighted prediction error [mem: Friston; Feldman and Friston 2010], here with the precision supplied by **another agent's attention**;
  - Cooley, Mead, Goffman and Swann [mem] as the lens.
- **New:** a fast-weight self-model whose **learning rate is the partner's gaze** times her visibility, with forgetting toward a generalised other; and a drive on gaze-weighted surprise whose only levers are her own body, with valuation that freezes the other.
- The operation is a gated TTT layer, so modest as a primitive. The mechanism as a whole is the most original in this round.

### 4.4 Cost (note)

About 125 M parameters, 1.0–1.5 GB and 8–15 ms per frame. $240–360 per run with a 3× allowance for the inner loop. The TTT inner loop through 64 steps is the memory risk in training. Inference fits the M1.

---

## 5. Single most original, and close second

**Most original: J5, the Witness.**
- It adds an object that no candidate in rounds A–J has: a self-model written only by the other's looking. With it, it adds a whole affective domain (being seen, evaluated, exposed; standards and their violation; repair of standing) as regions of one gated energy, with no shame or pride variable.
- Its Principle-6 stance is new and principled: approval is never a target, and being seen is wanted only as satiable bond intake.
- Its errors (J5-O1, O2 and O6) are derivations and a lemma's scope, all repairable. Its principle tension (J5-O3) has a repair that strengthens it: regulate the flush.

**Close second: J4, the Forager.**
- It is the round's one genuinely new differentiable **operation**: a consuming read with a self-consistent rate threshold, closed-form residences and exact implicit gradients, useful outside emotion.
- Its learned world rate gives loss, longing and choosiness from one slow quantity.
- Its single-read core is a cousin of sparsemax (J4-O1), which is why it is second.

J3 is the most mature (most checks reproduce; its deepening is substantive). J2 is a careful deepening whose headline bound is narrower than stated.

## 6. Fatal objections

**None.** Every objection above has a repair that keeps the core idea.

## 7. Stated results that failed my checks

1. **J2, P2′ and §2.1/§0.5 ("her code holds at most C nats about the whole past"; "tired, she knows which kind, never which one").** True only for a sampled codeword (0.284 ≤ 0.3). The held posterior and the payload identify the fine codeword:
   - argmax P is the true codeword in 32 of 32 inputs at C = 0.3;
   - I(X; P) = 3.47 nats;
   - f decodes at 99.6 % with noise sd 0.03.

   The plateau masses and the analytic ceilings themselves reproduce.
2. **J2, §2.3 "(1 − γ)w_d, exactly".** Exact only for a geometric habit mixture; π̄ is arithmetic.
3. **J2, §4.3 "exactly what it would have been had that need never acted".** The twin runs on the needy reservoir's ρ(E) and C(E).
4. **J2, p_ρ = 2θ as "the distortion one more nat would remove".** About 13 % low under the quadratic onset (−dD/dρ = 20.41 against 2θ = 18.01). The sign (it rises under load) is correct.
5. **J3, "(FS) is the time integral of SEIR" against its own discrete step law.** For fast hosts the step law's period is Δ/(1 − e^{−γΔ}). At 1/γ = 0.2 s and R 0.9, the step law gives an attack of 0.192 while the forecast gives 0.073 and π = 0.
6. **J3, "copying is never a settled state".** Per strain only. A family of four near strains reaches 0.040–0.067 against 0.0164, and tonic hosts reach 0.857 at the box extreme.
7. **J3, "a recording cannot close the loop".** Only after liveness learning (K^{ba} starts at the population prior).
8. **J4, "one richer patch shuts out others (7 → 1)".** A tail case: the median is 11 → 5, and the count reaches at most 1 in 4.5–17 % of draws. The contrast effect is also present in sparsemax.
9. **J4, closed-form residence in value units.** 0.92 against a true 0.36 when the stock exceeds the deficit.
10. **J4, "x_t never receives anything need-weighted".** Her own body stream carries φ-driven displays.
11. **J5, §6.3 fixed point D\*.** Off by 12× (0.200 against 0.0165), and it can exceed D₀. The correct form is (γ/(γ + η′))² D₀.
12. **J5, s\*.** Missing a factor 2 on α_λ.
13. **J5, the lemma ∂X/∂ĝ ≥ 0.** A partial derivative only; the total is non-monotone under a gaze-conditioned display.
14. **J5, the exact-zero unit test for exposure.** Cannot pass as worded (e enters z).

**Reproduced (passed):**
- J2:
  - the onset slope limit 1/(θ√(2δ Var d)), as 0.7328 against 0.7328;
  - the hold-capture allocation (0.75, 0.75, 0.5) and (1.2, 0.4, 0.4);
  - the e-geodesic monotonicity;
  - the price direction.
- J3:
  - the corrected minor branch: 0.00161/0.00066 against a simulated 0.00167/0.00072;
  - the "as written" form, which is 0.00119/0.00130 as J3 says;
  - P(major) and the major size;
  - the round-trip theorem (0 of 20,000);
  - the single-strain duty bound (0.0167 ≤ 0.0168);
  - S3's signs (R_t 1.20 → 2.94 unrepaired, → 1.10 repaired).
- J4: Φ′ = −Z; every implicit gradient; R\* ≥ R₀; equalisation; scale invariance; GUT.

**Scripts** (scratch, outside the repository): j2_onset.py, j2_hold.py, j2_famil.py, j2_price.py, j3_duty.py, j3_T.py, j3_minor.py, j3_fs.py, j3_sign.py, j4_mvr.py, j5_checks.py, in /tmp/claude-0/-home-user-affect/66fc132b-d639-5649-8220-f16715d5f728/scratchpad/cj3/.

## 8. The next deeper step for each

- **J2:**
  - make the window bound true of what she uses: restate it as a certainty bound, or add a hold-set noise channel on the payload and charge f;
  - give each twin its own reservoir;
  - use a geometric habit mixture;
  - add the two-sided familiarity gate (his novel faces read worse);
  - then run J0a and J0b before any GPU.
- **J3:**
  - put the discrete-exact infectious period in K, the escape equation and L_fore;
  - state and enforce the duty bound per antigenic family;
  - credit control along the episode chain across groups;
  - scale K^{ba} by liveness;
  - send emptied overlay mass to refractoriness;
  - then J-O0 and J-O7 (joint outbreaks in shared laughter) on extracted features.
- **J4:**
  - feed the backbone a need-free efference copy;
  - solve value-unit residences;
  - restate the novelty and G10 against sparsemax plus coverage;
  - add the "after satiation, mode choice ignores his laugh stock" live audit;
  - then G1's Charnov signatures on Seamless before the main run.
- **J5:**
  - correct the months derivation and s\*;
  - regulate φ as the body variable (Principle 2) and gate or reclassify e into z (exact zero);
  - put the empathic tilt behind an off-by-default switch;
  - complete (e), (g) and (k);
  - then G0–G2 (his gaze on her estimable on Seamless; the witness beats an unweighted history; the audience effect identifiable) before any training.
