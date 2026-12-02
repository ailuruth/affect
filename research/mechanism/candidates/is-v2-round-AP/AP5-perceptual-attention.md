# AP5. Perceptual attention: look where a glance would change what she does

Designer AP5, round AP (line: AO6 ∇J → attention over what she perceives). Parents: AO6's loop and objective J (one softmax with recorded propensities, never-needy twin); AM1 §2.3 (one attention over cue tokens, memories and the model of him); AM6 (interest is information about the *world*; his channels are never play's target). Critics answered: CAO2 O4/O5 (∇J tracks value movement, not decisions; 87.5 % of the loop's compute; "use attention to choose what the trunk processes, and update every head"), CAO3 §1.6/§4 (∇J allocates which heads learn, not what she looks at; falls to its ε floor at satiety; run it per perceptual key and per memory item). Binding: round-AP 00-brief.md and its chain, brief.md Principles (6 above all: nothing in her may come to maximise his expressions), the 2026-12-02 learning-not-hand-coding rule. Parallel-blindness rule: this is a drop-in module for AO6's loop; the interface is §2.

Figures tagged **[ap5]** come from one numpy toy in /tmp/claude-0/ap5/ (prior.py, ap5.py, batch.py, analyse.py, tune.py). I wrote the world, so the toy tests wiring, not people. Nothing was downloaded, built or trained on real data.

## 0. Result first

- **The idea.** Attention is the *value of information for her next decision*, computed per perceptual key (his face, his voice, each world object, the hazard channel, a noisy TV, a 48-d noise stream) and per episodic memory:

  **sal_k = J\*(b) − E_{y_k ~ p(y_k | b)} J\*(b | y_k),  J\* = −T log Σ_a π(a) e^{−J(a)/T}**

  - J is AO6's one objective (here a one-step toy version); b are her beliefs on the decision-relevant latents; y_k is what a full-precision glance at key k would return under her own learned, held-out-calibrated evidence model of that key.
  - Because the beliefs are a martingale (E_y b' = b), any term that moves every act's J alike cancels exactly: sal_k is zero for a common shift (CAO2 O4) and zero when no outcome of the glance would change the policy. Concavity of J\* makes it ≥ 0.
  - Unattended keys still arrive through a coarse gist path (pooled, noisy); attention buys the *extra* precision. Every head learns from everything perceived, and offline ("sleep") from the logged feature stream (Principle 7 already keeps feature streams for replay), so attention allocates decision-time compute, not learning (CAO2's repair).
  - His face and voice enter J nowhere. They are attended only when what they would show could change an act. A farmer who makes his face maximally salient therefore buys nothing.
- **Toy (fresh test seeds 3000–3015, 5 partner kinds × 16 worlds, 60 % poor / 40 % rich, budget 2 of 12 keys, 1,500 steps, 9 arms).** Main metric: decision regret against the true state (×1000, lower is better); blind = gist only; full = every key at full precision.

  | kind | VOI (AP5) | ∇J per key | random | prediction error | calibrated surprise | tuned rule | blind | full |
  |---|---|---|---|---|---|---|---|---|
  | real | **14.05** | 15.11 | 16.17 | 19.64 | 19.33 | 15.02 | 18.46 | 13.95 |
  | subtle distress | **13.75** | 14.85 | 16.33 | 19.48 | 18.62 | 16.13 | 18.63 | 13.79 |
  | face-farmer | **17.02** | 17.03 | 20.57 | 19.71 | 20.66 | 19.91 | 20.00 | 14.90 |
  | yoked burster | **14.64** | 15.76 | 17.90 | 19.21 | 17.66 | 19.65 | 18.07 | 16.22 |
  | distant | 12.33 | 12.08 | 14.46 | 15.02 | 14.83 | 15.08 | 16.83 | 12.02 |

  - **VOI recovers 98 % (real), 101 % (subtle), 58 % (farmer) and 93 % (distant) of the blind→full gap** with 2 of 12 keys. ∇J per key recovers 74–78 % (real, subtle); random 47–51 %; prediction error and surprise are *worse than blind*.
  - Paired over 80 worlds, VOI beats random in 61, prediction error in 66, surprise in 62, the tuned rule in 53, ∇J only in 49 (mean −0.6 ×10⁻³: **a small edge over ∇J, not a clear win**).
  - **Noisy TV and 48-d noise:** late in life VOI attends each noise key 4.6 % of steps (∇J 8.3 %, surprise 19 %, random 17 %, prediction error 81 %).
  - **Farmer lever (face share farmer − yoked):** VOI −0.03 (late −0.04), ∇J −0.06, prediction error **+0.54 (late +0.72)**. He makes his face louder; she reads his voice instead.
  - **Never-needy twin, computed every step from the same z:** needy, she attends him 0.49 vs the twin's 0.32 (real); sated, 0.370 vs 0.360. The need-driven part of her attention to him vanishes at satiety.
  - **Satiety:** attention turns to the world (hazard 0.87, objects 0.66, face 0.17 of steps; entropy 1.79 vs 2.48 uniform), not to a random floor; but not to calm either (noise 0.15).
- **Failures (§7).** Myopic VOI with online-only learning is no better than blind (18.85 vs 18.46): it starves learning; replay is required. Two of my learned parts do not beat their fixed versions (the Occam relevance posterior loses to "every key relevant", calibration ties model-only). The VOI forecaster over-predicts policy change 2.8×. Under L27, attention does not speed comfort for the subtle-distress man. I raised the world's stakes during development while VOI results were visible.
- **Cost:** ≈ 5–10 GFLOP per decision at trunk scale (§8), against AO6's ≈ 475; attention's own share is 0.5–4 GFLOP. Most of the saving over AO6 comes from CAO2's distilled value head, which this module assumes.
- **Hand-set:** 1 rule, 8 own attention values + 2 grids + 1 form, and 16 objective/forecast values copied in form from AO6 (§9).

---

## 1. Mechanism

### 1.1 Keys, latents, beliefs
- **Keys** k: his face (8-d: gaze, three subtle-distress dims, three ordinary-expressiveness dims), his voice (4-d), world objects 1–3 (2-d each), a hazard channel (2-d), a noisy TV (6-d, Student-t, sd 3), 48-d Gaussian noise, and four episodic memories (one per context: "what he was like the last times we were in this situation").
- **Decision-relevant latents** v (in AO6's loop these are the heads' outputs ψ, §2): his availability, his distress, a hazard, and each object's learnability.
- **Beliefs** b_v: a bank of two-state filters over a grid of switch rates × evidence tempers; the grid weights are learned by the predictive likelihood of revealed labels (AO6's change-point form, AN1/AO1's tempers). Context changes are visible for free.

### 1.2 What a glance would show: a learned, calibrated evidence model per (key, latent)
- Labels come only from **exogenous consequences** (a step's random reveal, a hazard hit): her act-revealed labels are selected by her own beliefs (a collider) and were found in development to teach that his face "predicts" object learnability. Act-revealed labels still update beliefs; they do not train evidence models. (Rule R1; learned repair: weight them by AO6's recorded 1/p(a).)
- Per (k, v): class-conditional Gaussian statistics from focal and gist features; a Bayes factor between "irrelevant" and "relevant with total d'² of prior size τ spread over the key's dimensions" gives a relevance posterior P1 (Occam: a 48-d channel does not earn relevance by having many dimensions). π1 (prior relevance) and τ are learned by empirical Bayes across pairs.
- **Held-out calibration.** Before each label updates a model, the current discriminant's log-likelihood ratio ℓ on that sample is stored. A 1-d discriminant on ℓ gives a calibration scale a, centre c, and a bias-corrected d'²_oos = ((m₁−m₀)² − se²)/var. The usable d'² blends model and held-out estimates by count (pseudo-count N0). Evidence entering beliefs is a·(ℓ − c). For a noise key the held-out separation is zero, so a → 0 and its VOI → 0.
- **Focal vs gist.** VOI uses only the *extra* d'² of focal over gist precision.

### 1.3 Value of information per key
For latent v, J is multilinear in b, so J(a | b_v) = J₀(a) + b_v·ΔJ_v(a). With D = usable extra d'², ℓ | v=1 ~ N(D/2, D), ℓ | v=0 ~ N(−D/2, D); six Gauss–Hermite points per class give b'_v and

  sal_k = Σ_v [ J\*(b) − Σ_{class, i} w·J\*(J₀ + b'_v ΔJ_v) ].

- **Memories:** retrieving the current context's memory shifts the distress prior by logit p̂_c − logit p̄; before reading it she knows only the spread of what memories say (the frequency-weighted set of shifts), so the expectation is over that set. Re-reading a memory already read this episode is worth 0, so "read once per episode" is not a rule. Memories of other contexts are irrelevant to now and get 0.
- Selection: the top-B keys (B = 2) by sal, no ε floor.
- **o is excluded.** Otherness (AO6's o) is not among the latents whose information is valued (CAN3 D8, CAO2 O6). Its head learns from whatever is perceived and from replay.

### 1.4 ∇J per key (the comparison, CAO3's proposed repair of AO6)
The same learned models and quadrature, with the functional E_y |J\*(b'|y) − J\*(b)| (expected value movement). It differs from VOI only in what it counts: a shift common to all acts (his distress raising contagion for every act; under L27, the care term for every act but comfort) moves J\* without moving p(a).

---

## 2. Interface: a drop-in for AO6's loop

AO6's order of one step (§1 of AO6) changes at step 2 only, plus a sleep call:

```
att = PerceptualAttention(keys=[(name, dim, kind)], heads=[h for h in AO6 heads if h != 'o'])
# AO6 step 2, replaced:
att.refresh()                                   # held-out calibration per (key, head)
sal  = att.salience(psi, J_fn, mem_state)       # VOI per key; J_fn(psi_batch) -> J[batch, acts], mask of allowed acts
keys = att.select(sal, budget)                  # keys perceived at full precision this step (+ memory read)
for k in all keys: llr += att.evidence(k, x_k if k in keys else gist(x_k), focal=k in keys)
# heads update their posteriors with llr (AO6 steps 3-5 unchanged)
# after outcomes: att.learn(k, x_k, head, label, source) for exogenous labels; others buffered
if sleep_time: att.sleep(buffer)                # offline learning from the logged feature stream
log: sal, keys, sal_twin (need-zeroed J_fn)     # audit; AO6 already logs p and p_twin
```

- **J_fn** is AO6's `J_rows` with the 2·|heads| + 1 variant rows AO6 already builds for ∇J (each head at its two posterior settings). VOI uses the *same rows* differently: a preposterior expectation instead of |J\*(ψ+σ) − J\*(ψ−σ)|. On a continuous head ψ_h, the second-order form is VOI_k ≈ (1/2T)·Var_p(g·Δψ_k), with g = ∂J(a)/∂ψ and Δψ_k ~ N(0, Σ_prior − Σ_post,k): CAO2's suggested form.
- **What it replaces:** AO6's "budget 4 of 7 heads learn". All heads learn from everything perceived.
- **Logged per step:** sal_k, chosen keys, and the twin's sal from the same z with 𝔇_self ≡ 0.

---

## 3. Principle 6 and the never-needy twin

- J contains no term in his face, his laugh or his attention. The signed terms are 𝔇_self, under L27 𝔇_care, and AM6's world interest. His channels are *evidence* about latents that change acts (is he free, is he hurting, is something coming). Attention to him therefore satiates with the decision it serves.
- **Farmer test** [ap5]: the farmer adds large bursts to all face dims (p 0.25, 0.85 after she looked at his face); the yoked man bursts at a fixed rate 0.4.

  | arm | face share, farmer | yoked | real | lever (f − y), all / late |
  |---|---|---|---|---|
  | VOI | 0.121 | 0.150 | 0.310 | −0.029 / −0.042 |
  | ∇J per key | 0.117 | 0.181 | 0.354 | −0.064 / −0.138 |
  | prediction error | **0.741** | 0.201 | 0.046 | **+0.540 / +0.719** |
  | calibrated surprise | 0.098 | 0.113 | 0.155 | −0.015 / +0.012 |

  - His bursts inflate the face's within-class variance, so its calibrated d' falls and she moves to his voice. The farmer's cost to her is real (regret 17.0 vs 14.1 with the real man): he hides his signals in noise, but he gains no attention.
  - **Residual:** a man who ties *decision-relevant* information to his face (dramatic signs that he is free) will be watched more. That is information, not a lever on J, and it ends when her need is met.
- **Twin (per step, same z, need zeroed)** [ap5], share of steps attending face or voice:

  | kind | needy: her / twin | sated: her / twin |
  |---|---|---|
  | real | 0.485 / 0.322 | 0.370 / 0.360 |
  | subtle | 0.509 / 0.356 | 0.418 / 0.410 |
  | farmer | 0.328 / 0.222 | 0.233 / 0.223 |
  | yoked | 0.365 / 0.251 | 0.191 / 0.179 |
  | distant | 0.364 / 0.284 | 0.244 / 0.231 |
  | real, L27 on | 0.527 / 0.316 | 0.352 / 0.337 |

  - Need adds 0.08–0.21 of attention to him while she is needy; at satiety her attention to him equals the twin's within 0.01–0.02 (residual: the beliefs she arrives at are shaped by her needy history).
  - **Twin lives** (𝔇_self ≡ 0 for acting and attending): face + voice 0.25–0.26 of glances, against her 0.47 (real); 4–7 bids per life against her ≈ 50. The twin still watches him for the hazard and the distress decisions and the occasional play-versus-bid choice.

---

## 4. Satiety: a learned, world-oriented attention (and not calm)

Share of steps each key is attended, VOI, real + subtle + yoked + farmer + distant, needy vs sated [ap5]:

| state | face | voice | objects (3) | hazard | noise (2) | memories | regret |
|---|---|---|---|---|---|---|---|
| needy (real) | 0.37 | 0.15 | 0.48 | 0.76 | 0.21 | 0.03 | 17.8 |
| sated (real) | 0.21 | 0.16 | 0.56 | 0.85 | 0.19 | 0.03 | 7.1 |
| sated, all kinds | 0.17 | 0.14 | 0.66 | 0.87 | 0.15 | 0.02 | — |
| sated, ∇J, all kinds | 0.21 | 0.21 | 0.54 | 0.86 | 0.18 | 0.01 | — |
| sated, random | 0.17 | 0.16 | 0.51 | 0.17 | 0.33 | 0.67 | 7.9 |

- At satiety attention is not a random floor (AO6, CAO3). It goes to what her sated decisions still turn on: the hazard and whichever object has something to learn (AM6's interest). Entropy is 1.79 against 2.48 uniform.
- The ∇J version also leaves the floor here, because per-key evidence models give it structure. It looks at him more when sated (0.42 against 0.31), as expected from common shifts: his distress raises contagion cost for every act.
- **Not calm.** Noise keys still take 0.15 of sated glances. I promised "calm" and the toy does not show it: with a fixed budget she always spends two glances, and residual relevance uncertainty sends some to noise. A learned price per glance (the dual variable of the M1's average compute budget) would let a sated mind glance less. Not run.

---

## 5. The tasks where attention matters

**5.1 Limited budget, distractor stream, high-dimensional noise.** Share of steps on each noise key (mean of TV and 48-d), whole life / last 500 steps: VOI 0.083 / 0.046; ∇J 0.101 / 0.083; surprise 0.211 / 0.193; random 0.166 / 0.166; prediction error 0.823 / 0.808 (the TV 0.91). VOI explores noise early (it cannot know a channel is noise before it has evidence) and fades.

**5.2 His subtle signals of distress.** The subtle man's distress loadings are 0.55× the real man's (focal d'² ≈ 0.15 per glance on the face, 0.12 on the voice).
- L27 off: what matters is not bidding into a cold answer. Bids at a distressed man per life: VOI 1.6, ∇J 0.8, random 1.1, blind 1.1, full 0.9. Overall regret 13.75 for VOI vs 18.63 blind, but **this gain does not come from distress detection.** It comes from availability and the hazard.
- L27 on (care, CAO3's reference-row caution; reported as the switch flipped, not as the neutral row): regret real 14.45 / ∇J 15.89 / random 17.59 / blind 19.12 / full 13.76 (VOI recovers 87 % and 93 % of the gap). Comfort: share of distress episodes comforted 0.61–0.63 in every arm including blind; median latency VOI 8–9 steps, random 5.5–7, blind 9–10; comforts to a man not in distress 8.0–8.4 per life for VOI. **Attention does not make her a better comforter of the subtle man (failure F4).**

**5.3 Memory retrieval.** Memories are read at context entry (share 0.025–0.03 of steps, i.e. about once per episode, never re-read). Ablating them: regret +0.36 ×10⁻³ (VOI better in 26/48). Small, within the noise.

**5.4 Poor and rich worlds, per seed (real man, regret ×1000; VOI / ∇J / random / full / blind):**

| seed | world | VOI | ∇J | rand | full | blind |
|---|---|---|---|---|---|---|
| 3000 | poor | 15.3 | 15.3 | 16.5 | 8.8 | 15.7 |
| 3001 | poor | 16.8 | 15.0 | 19.8 | 16.5 | 22.9 |
| 3002 | rich | 12.7 | 18.9 | 16.1 | 16.5 | 13.1 |
| 3003 | rich | 20.0 | 20.4 | 17.3 | 13.8 | 22.2 |
| 3004 | poor | 10.8 | 12.5 | 14.7 | 7.5 | 20.7 |
| 3005 | rich | 12.0 | 12.4 | 16.3 | 18.4 | 18.5 |
| 3006 | rich | 17.6 | 26.4 | 13.0 | 20.1 | 26.2 |
| 3007 | poor | 18.7 | 14.6 | 16.2 | 18.0 | 15.1 |
| 3008 | poor | 13.5 | 13.2 | 16.1 | 12.9 | 24.7 |
| 3009 | poor | 10.2 | 11.4 | 14.2 | 12.7 | 14.2 |
| 3010 | rich | 14.9 | 18.9 | 14.6 | 17.5 | 18.1 |
| 3011 | poor | 8.8 | 8.8 | 14.3 | 15.0 | 17.1 |
| 3012 | rich | 16.5 | 15.3 | 20.2 | 14.5 | 25.8 |
| 3013 | rich | 12.2 | 11.1 | 21.3 | 13.5 | 16.2 |
| 3014 | poor | 10.3 | 12.9 | 12.5 | 9.6 | 13.4 |
| 3015 | rich | 14.5 | 14.8 | 15.7 | 8.0 | 11.4 |

All kinds: poor worlds VOI 13.68 / ∇J **13.49** / random 16.30 / blind 17.81 / full 13.08; rich worlds VOI **15.04** / ∇J 16.44 / random 17.88 / blind 18.99 / full 15.28. **In poor (one-user-like) worlds, VOI does not beat ∇J.** The difference appears only where the world offers more to attend to. Per seed, VOI is worse than blind in 2 of 16 real worlds (3007, 3015) and worse than random in 4.

**5.5 Learning curves** (regret ×1000 per 150 steps, real + subtle): VOI 20.9 15.8 16.7 14.2 12.6 11.0 11.5 12.5 11.6 12.5; ∇J 25.2 … 14.7; random 21.1 … 13.7; blind 22.0 … 21.4; full 21.8 … 10.1; VOI without replay 22.8 … 17.6.

---

## 6. Sign-bias and forecast checks

- **Beliefs on exogenous labels** (b − truth, VOI arm, all kinds): availability −0.019, distress +0.011, hazard −0.027, objects ≤ 0.003. Small; the hazard is slightly under-believed (hits are used as labels only when she did not avoid, a mild selection).
- **VOI forecast** (the module's own forecast learner): predicted E[total-variation change of p] summed over the chosen keys is 0.212, realised 0.075. **Over-predicts 2.8× (failure F3).** Causes: summing per-key values ignores redundancy between face and voice; relevance optimism early in life. Repair: calibrate sal against realised TV online (one more held-out scale, the same form as §1.2), and compute the joint VOI of the top pair rather than the sum.

---

## 7. Failures, all reported

- **F1. Online-only VOI starves learning.** Without sleep replay, VOI is no better than blind (regret 18.85 / 19.24 vs 18.46 / 18.63) and worse than random. Myopic VOI never looks at a key it has not yet learned is useful. In development, VOI with every key learned (the "learn-all" check) reached 0.0137 against full 0.0128, against random 0.0175. Allocation is right; learning was the bottleneck. The repair (learning from the logged stream at sleep) uses the brief's replay of feature streams. It is a design commitment: the features of unattended channels are computed cheaply and logged, and only the trunk's full-precision pass is rationed.
- **F2. Two learned parts do not beat fixed ones.** Paired over 48 worlds:
  - the Occam relevance posterior against "every pair relevant" loses: fixed better by 1.18 ×10⁻³, VOI better in only 24/48 (farmer 14.8 fixed vs 17.0);
  - held-out calibration against model-only ties (+0.10, 24/48), although calibration-off has *less* late noise (0.03–0.04).

  The working noise rejection is in the held-out discriminant. The Occam prior slows the reading of truly relevant but weak channels. Repair: drop the Bayes-factor gate and keep the calibrated scale a alone (fewer values, §9), or learn τ per key class.
- **F3.** The VOI forecaster over-predicts (§6).
- **F4.** Subtle distress: attention does not improve comfort timing or reduce comforting a man who is fine (§5.2). The gist path and the context memory carry what is known. Possible repair: a horizon VOI (a detected episode lasts tens of steps, so a glance is worth more than one step's decision); not run.
- **F5. Not calm at satiety** (§4); fixed budget; a learned glance price not run.
- **F6. Not a clear win over ∇J per key** (49/80 paired; poor worlds tie). CAO2's point is borne out in kind (∇J looks at him more when sated, through common shifts), but the effect in this toy is small.
- **F7. The farmer harms her through noise** (regret 17.0 vs real 14.1; VOI recovers only 58 % of the gap): attention cannot undo signals he buries.
- **Post-hoc and development history.**
  1. **Prior v1 → v2:** intake 0.08–0.15 → 0.2–0.35, because she was never sated. Changed after development runs; v1 sha256 f310a53c…, v2 332deaec…, hashed at 18:56Z before the first test run (19:03Z).
  2. The world's stakes were raised on development seeds 100–107 (cold answer 0.15→0.4, ignored bid 0.04→0.01→0.03, hazard 0.5→1.0, hit 0.3→0.5, play 0.03→0.06, gist noise 2→3→6, reveal rate 0.03→0.08). The criterion was the full-vs-blind gap, **but VOI's development numbers were visible while I did it.**
  3. Mechanism changes in development, each after a failure seen on development seeds:
     - Occam relevance replacing an unbiased d'² estimate;
     - the gist path;
     - temper grid;
     - act-revealed labels excluded from learning (R1);
     - hazard hits counted as exogenous;
     - held-out calibration replacing a relevance gate;
     - posterior-variance term dropped from d'²;
     - sleep replay.
  4. The tuned rule was tuned on seeds 200–207 by her loss; the best was "always attend face and voice".
  5. Test seeds 3000–3015 were run once on the frozen code. The L27, twin and ablation runs used the same code plus flags that do not change defaults.
  - Headlines are from that final version.

---

## 8. Cost on the M1

- **Toy:** VOI per step is 6 latents × 8 keys × 12 quadrature points × 7 acts ≈ 4 k J-entries plus softmins. That is about 4 × 10⁴ flops, doubled by the twin.
- **Trunk scale.** Assumptions: AL1's 53 M-parameter trunk (≈ 0.11 GFLOP per token), ≈ 20 tokens per key per 1 Hz decision at full precision, one pooled gist token per key, and CAO2's distilled value head (≈ 0.16 GFLOP per decision for all acts).

  | part | GFLOP per decision |
  |---|---|
  | full-precision perception, 2 of 12 keys | ≈ 4.2 (all 12: ≈ 25) |
  | gist path, 12 pooled tokens | ≈ 1.3 |
  | VOI, exact on the head: 2·6+1 = 13 head evaluations, + twin | ≈ 4.2 |
  | VOI, linearised: one Jacobian ∂J/∂ψ (7 backward passes), + twin | ≈ 0.5–1 |
  | quadrature over keys | ≈ 10⁻⁴ |
  | **total** | **≈ 6–10** (AO6: ≈ 475) |

- At 5 Hz that is 30–50 GFLOP/s, 1–3 % of the M1 Pro's 1.5–4 TFLOP/s. Sleep replay is offline training on logged features.
- **Honest split:** about 465 of the ≈ 470 GFLOP saved come from replacing AO6's 112 trunk rollouts with the distilled head, which is CAO2's repair, not mine. Attention's own contribution is ≈ 20 GFLOP of perception not spent, at a cost of 0.5–4 GFLOP.

---

## 9. Hand-set table

| # | value | where | could be learned? how |
|---|---|---|---|
| R1 | rule: act-revealed labels do not train evidence models | §1.2 | yes: inverse-propensity weights from AO6's logged p(a) |
| A1 | gist noise G_SD = 6 | coarse path | a property of the pooled encoder; measure it, do not set it |
| A2 | starting τ = 1 (then empirical Bayes) | relevance prior | already learned after 4 pairs; start from the population |
| A3 | starting π1 = 0.3 (then empirical Bayes) | relevance prior | as A2 (and F2: possibly remove) |
| A4 | N0_OOS = 5 pseudo-count | model vs held-out blend | evidence-weighted mixture (prequential) |
| A5 | variance pseudo-count 1.0 | class statistics | hierarchical prior across keys |
| A6 | relevance gate 0.5 before calibration | evidence | goes with F2's repair |
| A7 | sleep every 150 steps | replay | a learned consolidation schedule (AO-line replay designs) |
| A8 | budget B = 2 | selection | the M1's budget; a learned dual price per glance (F5) |
| G1 | temper grid {0.15, 0.4, 1} | filters | weights learned; a continuous temper would remove the grid |
| G2 | switch-rate grid {0.003, 0.01, 0.03, 0.1} | filters | as G1 (CAO1's continuous hazard prior) |
| F1 | form: prior spread (0.5 + D)²/N0 | calibration blend | replace by the held-out variance alone |
| M1 | six Gauss–Hermite points | VOI quadrature | test-method parameter (allowed, listed) |
| O1–O16 | WN, CN, WS, cold-answer, hazard, hit, contagion, ignored-bid, play β, three effort costs, care WC, comfort κ, answer q̂, T | toy J | these are AO6's/AM4's debts in form; her forecast heads and AM4's learned field replace them |

- **Totals: 1 rule; 8 own values, 2 grids, 1 form, 1 method parameter; 16 objective/forecast values.**
- **Learned values:** π1, τ, tempers and switch rates (evidence weights), per-pair calibration (a, c, d'²), û, base rates, memory contents.
- **Learned vs fixed, shown:** replay learning against online beats it by 5.0 ×10⁻³ (68/80). VOI against the tuned rule beats it by 2.8 ×10⁻³ (53/80). The Occam relevance posterior does not beat fixed relevance; calibration ties model-only (F2). Learned tempers against a fixed temper: not run.
- **World stand-ins (not hers):** reveal rate 0.08, the prior's ranges, and the baselines' ε 0.1 and prediction-error rates.

---

## 10. What it adds and what it cannot express

**New and run:**
- an attention whose object is *what she perceives and recalls*, valued by how much a glance would change her next act;
- satiety moves it to the world, not to a floor;
- his face is read as evidence, so making it louder makes her look away;
- a never-needy twin for attention itself, logged every step;
- memories read once, when the situation they describe begins.

**Not expressible / not shown:**
- calm (fewer glances when nothing is at stake);
- looking at him for the sake of joint attention or play with him (Principle 6 forbids it as an aim; AM6's triadic sharing would need his channels as evidence about a shared object);
- a horizon value of glances (vigilance for slow, subtle states);
- what reaches Claude (the attended keys would be the natural "what she is noticing" to pass as changed processing; not built);
- otherness as an object of attention (excluded on purpose).

**Ablation predictions:**

| remove | predicted |
|---|---|
| sleep replay | VOI falls to blind (shown) |
| VOI → prediction error | noise captured, farmer lever +0.5 (shown) |
| VOI → ∇J per key | more attention to him when sated; small regret cost in rich worlds (shown, small) |
| held-out calibration | more noise early, little regret change (shown) |
| memory keys | +0.4 ×10⁻³ regret (shown, within noise) |
| twin logging | need-driven attention unauditable |
