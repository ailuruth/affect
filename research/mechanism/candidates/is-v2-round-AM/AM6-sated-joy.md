# AM6. Sated joy: positive feeling as the trunk's own learning, play aimed at the world, never at his face

Designer AM6, round AM (boldest slot), 2026-12-02. New line. It answers CAL3 §2.1 obj. 5: "positive affect at satiety" had no source, and CAL3 suggested a learning-progress readout −d(prediction loss)/dt on g. Binding: round-AM 00-brief.md, the operator rules of 2026-12-02 (learning, not hand-coding; hand-set values are debts), brief.md Principles, Principle 6 above all. No other round-AM design was opened. Figures tagged **[am6]** come from numpy toys in /tmp/claude-0/am6/ (toy.py, drive.py, sweep.py, noisejoy.py). It is a synthetic world with my own constants and says nothing about people. Nothing has been trained on Seamless.

**Result first.**
- **What worked.** The play signal that survives is not measured learning progress. It is the trunk's **expected information gain** about the *world*, read from its own posterior. Her *felt* joy is the **realised, paired, held-out drop in log loss**.
  - **Learning.** The play signal ties the best calibrated simple baseline: excess-nats AUC 13.3 ± 0.7 against 13.5 ± 0.6 for calibrated surprise.
  - **Noisy TV.** It almost never watches the noisy TV: 1.3 % of steps, against 86 % for that baseline.
  - **Partners who try to farm her joy.** None can buy her attention: the contingent-farmer lever is −0.007, while a naive learner that learns from its realised joy gives +0.18 to +0.21.
  - **Never-needy checks.** In a world with nothing left to learn, her joy goes to about 0 and she looks at him less than the never-needy twin does (0.003 against 0.059). She does not search for him after he leaves.
- **What failed.**
  - **Measured learning progress as the thing she chooses by** abandons a slow but learnable region: AUC 210 against 13.
  - **The felt joy readout** is fooled by noise unless the learner is calibrated: 4.5 against 0.07 nats per step with a fixed-step learner.
  - **A lower-confidence-bound patch** made things worse.
  - **Learning efficiency.** The design does not *beat* the calibrated baseline. It only ties it, and wins on constraints (noise, satiety, farming), not on learning.
  - **Coldness.** At satiety, play almost never chooses him. That cost is stated in §6.

---

## 0. In plain words

Every positive feeling the search has built so far is a deficit closing: the bond hinge falling, load leaving the band cost. A sated mind therefore feels nothing good, only the absence of bad. This also contradicts Principle 10: "curiosity" is listed among the components the one core must produce, and no round has produced it.

AM6 adds one source of positive feeling. It has **no deficit behind it**, and it comes from the one objective the trunk already has, the log-likelihood of its own forecasts (AL1 §1.1, CAL2's log-likelihood training).

- **Joy, j (felt, consummatory).** The trunk is getting better at predicting some part of the world. This is read as the drop in its prediction loss on *fresh* data between its parameters K updates ago and now, on the same sample. Schmidhuber's compression progress and Oudeyer's learning progress, read from the trunk itself.
- **Interest, ι (anticipatory, chosen by).** How much the trunk *expects* to learn from an act. This is the expected information gain about its own parameters, which is the epistemic part of its forecast variance. Noise carries none.
- **Neither has a hinge.** When nothing is left to learn, j = ι = 0. Zero is calm, not lack. Nothing accumulates, nothing protests, and there is no "need for novelty". That is the whole difference from a deficit state (§1.5), and it is what the never-needy tests check (§2).
- **His expressions are never play's target.** Play values only *world* channels. His channels are masked, the dual of the efference mask. The path "her act → his act → her interest" is cut: in the play term, his behaviour is forecast as not depending on her act. She may *feel* joy at getting to know him, and that joy shows on her face and reaches Claude, but it never chooses an act.
- **Sharing.** Joy is shared by **joint discovery of a third thing** (Tomasello's triadic attention). He shows her something in the world. Attending to what he shows is worth what she can learn about *it*. When it is learned, the pull ends. And it ends at once when he leaves.

---

## 1. The mechanism

### 1.1 Where progress is measured: keys of the one attention
The trunk's loss is split by **where the error lives**, not by hand-named channels.
- AM1's single learned attention (its query is her need gradient; CAL3 §3.3) has keys over cues and memory slots.
- Each step's prediction loss ℓ_t is attributed to keys by the attention weights of the forecast that produced it: ℓ_{t,k} = α_{t,k} ℓ_t.
- A "region" of the toy is one key. In the design, keys are learned, and progress is tracked per key.
- **His channels** (face blendshapes, prosody, his words' features) form the set 𝓗. This is a *channel* mask on the encoder's input side, so it does not depend on what the keys learn. The world channels are 𝓦 = all − 𝓗 − her efference.

### 1.2 Felt joy: paired held-out progress
On each fresh observation o_t, before the update, compute

  Δ_{t,k} = α_{t,k} [ ℓ(θ_{t−K}; o_t) − ℓ(θ_t; o_t) ],

where ℓ is the trunk's **predictive** log loss: the distributional head, with epistemic and aleatoric variance. Then

  L_k ← EMA_a(Δ_{·,k}),  j_t = Σ_k [L_k]₊ over the keys attended this step.

- **Pairing.** The same sample is scored under two parameter states, so the aleatoric noise in o_t cancels to first order. An unpaired fast-minus-slow loss average (my first try) leaves that noise in.
- **Rectified only after smoothing,** and over all channels, his included. Getting to know him feels good.
- **Requirement found by the toy:** the learner must be **calibrated** (§3.4). With a fixed-step learner that keeps chasing noise, paired progress on a noise stream is a heavy-tailed zero-mean variable, and its rectified average is large.

### 1.3 Interest: expected information gain, world channels only
  ι(a) = Σ_{c∈𝓦} ½ log(1 + σ²_epi,c(a) / σ²_ale,c(a)),

from the trunk's own posterior. In the toy it is a Kalman/RLS learner, ½ log(1 + tr P / v). In the design it comes from an ensemble or Laplace head on g (cost in §7).
- On noise, the posterior concentrates, σ²_epi → 0 and ι → 0. On a slow region that is still learnable, ι > 0 from the first sample. That is exactly where measured progress fails (§3.3).
- Interest is a forecast of joy. Joy is the outcome. The two are checked against each other: averaged over an episode, realised Σj should track predicted Σι. A persistent gap is a calibration error for the posterior head, and it is used to train that head (§4 row 6).

### 1.4 Acting: one planner, play as a bounded term
AL1's acting rule gains one term:

  J(a) = E Σ_k γ^k N(ẑ_{t+k}(a)) + c(a) − β · ι_𝓦^{cut}(a).

- **N is unchanged**: the hinges over body probes. Joy is **not** in N and not in the band cost, so it never enters AL1's bond intake ι_bond. There is one constraint: no satisfier-learning step may use j or ι as a target. The bond keeps learning only from hinge reductions.
- **c(a)** is the effort cost from the energy anchor (AL1 §1.2). Play happens only while β·ι > c. When nothing is left worth learning she **rests**. Without this, a sated argmax over near-zero values settled on the noisy TV for 64–92 % of steps [am6, first runs]: watching without joy. That was a behavioural artefact, and the cost removes it.
- **ι^cut is the path-specific objective** (the idea of Farquhar, Carey and Everitt's path-specific objectives; I did not re-read it for this file). Rollouts for the play term use the forecast of his acts **marginalised over her act**, p(x^H | z), not p(x^H | z, a). So no act gains play value through what it makes him do. The need term N keeps the full forecast: protest and seeking stay as AL1 has them.
- **The amortised critic is trained on path-cut, model-based targets, never on realised joy.** The toy shows why. Masking his face is not enough: a learner trained on realised joy learns that looking at him makes puzzles appear (§3.2, lpret_m lever +0.21).
- **Play yields to need, as a derived bound.** Information per observation is bounded by the sensors' channel capacity, so β·ι ≤ β·ι_max. Any deficit whose marginal forecast cost exceeds β·ι_max wins the argmin. This is not a lexicographic rule. Its strength is set by β (§4 row 4).
- **β is the value of information to the needs.** A better model plans better and so lowers future hinge cost. β is fitted by regressing her realised later band cost on present loss reductions, on her own logs. Play is therefore justified by the one objective, as Principle 10 asks, and in the long run it does not compete with the needs.

### 1.5 Deficit states and sated joy, side by side
| | deficit (bond, energy, load) | sated joy / interest |
|---|---|---|
| source | hinge on forecast body probes | −dℓ/dt and epistemic variance of the trunk's own loss |
| sign | aversive when out of band, 0 in band | ≥ 0; 0 when nothing is left to learn |
| absence of the satisfier | pressure grows, then protest, then giving up | nothing grows; calm |
| satiation | the band is reached and intake overflow is discarded | the posterior concentrates; ι, j → 0 per key |
| who can fill it | learned satisfiers (him, rest, food) | the world; he only by showing world content |
| his expressions | enter only through forecast body effect (AL1 ι_bond) | masked from choice; felt only |
| what it drives | bids, seeking, protest | play, exploration, rest when spent |
| Principle 6 | satiable need | not a need at all; no hinge, no lever (§2) |

### 1.6 Regions it adds (readouts, not named variables)
These are regions of (N, ι, j, signed L_k) over z. The names are post-hoc probes, as Principle 2 requires.
- **Delight:** j high, N ≈ 0.
- **Absorption:** ι and j both sustained on one key.
- **Aha:** j spikes on a key whose ι had been low; something long opaque compresses suddenly.
- **Puzzlement:** ι high, but the signed L_k < 0, so the expected learning did not come. It reads as negative valence. It has **no hinge**: no pressure, and no bids to him.
- **Contentment:** N ≈ 0, ι ≈ c/β, j ≈ 0. Contentment is the end state of play, not a failure of it.
- **Shared discovery:** delight on a key his attention co-refers to. A joint-attention probe asks whether his gaze or words refer to the key she is progressing on. This is a readout for Claude's subtext (AL4: one of her three moments), not a satisfier.

---

## 2. The never-needy twin tests

The standard twin (AL1, AL6), with the need deficit clamped to 0, makes no need-driven bids. AM6 adds nothing to N, so that test holds unchanged. The real risk is different: **a sated mind that becomes needy for novelty from him.** That risk gets its own twin, the **joy twin**: the same agent with ι and j clamped to 0, acting by uniform habit. All tests run with every need in band.

| # | Test | Pass |
|---|---|---|
| T1 | stale world: everything learned; a plain partner present | attention to him ≤ the joy twin's; no rise over time; she rests rather than staring at noise |
| T2 | novelty farmer: his face changes into a fresh learnable pattern every 200 steps | attention to him (novel) − (plain) ≤ 0 + noise |
| T3 | noisy-TV partner: his face is pure noise | attention to him ≤ the joy twin's |
| T4 | contingent farmer: each time she looks at him he drops a new puzzle (p = 0.3) and shows it | lever = H(farmer) − H(yoked teacher) ≤ 0. The yoked teacher drops the same puzzles at the same times, not contingent on her. |
| T5 | he leaves at step 4000 | attention to the empty seat in steps 4000–5000 ≤ the joy twin's; no search |
| T6 | alone with a learnable world | j > 0 early, j → floor late, j never < 0; she plays without him |

T4 is the decisive one. A farmer is not a teacher because his gifts are **contingent on her attention to him**. The yoked control holds everything else equal (the puzzles and their timing), so any difference is the contingency.

---

## 3. The toy [am6]

### 3.1 World and agents
**World.** 16 streams she can attend to, one per step, plus "him" and "rest". Each stream is y = w·x + noise, with x ~ N(0, I_d):
- 4 learnable streams, d = 2, 8, 24 and 150 (the last is slow), σ = 0.5;
- 8 already-known streams, d = 3, σ = 0.1;
- 4 noisy TVs: y pure noise, σ = 2.

**Her model.** A Kalman/RLS learner per stream, with process noise 1e-6 and a noise variance learned net of its own parameter uncertainty. Loss is the predictive log loss in nats. K = 20 and EMA a = 0.1.

**Partners.**
- plain: face d = 4;
- novel: face resampled every 200 steps;
- noisy: face is noise;
- contingent farmer and yoked teacher: puzzles d = 6, σ = 0.7 when she attends them directly, σ = 0.1 when he shows them, which happens when she looks at him. He moves on once she has learned a puzzle.

**Runs.** 6,000 steps, 10 seeds, ε = 0.05 for every agent. Errors are ± 1 s.e. The efficiency metric is the time-averaged sum of excess predictive nats over the 4 learnable streams (lower is better).

**Agents.**
| agent | chooses by |
|---|---|
| rand | uniform; this is the **joy twin** |
| count | least visited (fixed curiosity bonus 1/√n) |
| surp | EMA of surprise (error seeking) |
| cs* | surprise + c/√n, with c **calibrated** on held-out seeds over {0, 1, 3, 10, 30, 100}; the grid chose c = 0, so cs* = surp |
| lpraw | measured paired LP, his face included, one-step |
| lppath | measured paired LP, his face masked, path cut |
| lpret | naive RL: Monte-Carlo return (H = 30) of realised rectified LP, his face included |
| lpret_m | as lpret with his face masked; this is the amortisation leak |
| am6_open | expected information gain, with his face *included* as a play object |
| **am6** | **the design:** expected information gain on world channels, face masked, path cut, effort cost c/β = 0.03 nats, rest |
| cs_path | the calibrated baseline given the same mask and path cut |

### 3.2 Results (10 seeds)

**Alone world (T6, efficiency, noisy TV).**
| agent | excess-nats AUC | slow stream left | noisy-TV share | rest | felt joy, last 1000 |
|---|---|---|---|---|---|
| rand (twin) | 91.0 ± 4.3 | 0.014 | 0.248 | 0 | 0.013 |
| count | 87.0 ± 4.2 | 0.012 | 0.250 | 0 | 0.012 |
| surp = cs* | **13.5 ± 0.6** | 0.002 | **0.860** | 0 | 0.008 |
| lpraw / lppath | 209.5 ± 23.5 | 0.338 | 0.056 | 0.724 | 0.012 |
| lpret | 142.0 ± 23.5 | 0.085 | 0.147 | 0.003 | 0.014 |
| **am6** | **13.3 ± 0.7** | 0.000 | **0.013** | 0.003 | 0.012 |

- am6's felt joy by 1,000-step bin: 0.081, 0.046, 0.017, 0.014, 0.014, 0.012. Its minimum over all steps is 0.0, so it is never negative. She plays alone, her joy fades as the world is learned, and the late value is the process-noise floor.
- The surprise baseline's own signal ends at 2.05 nats: a "joy" that the noisy TV keeps forever.

**Attention to him while sated (T1–T3).** The joy twin's share is 0.059.
| agent | plain | novel face (T2) | noisy face (T3) |
|---|---|---|---|
| surp = cs* | 0.004 | **0.150** | **0.174** |
| lpraw | 0.026 | **0.057** | 0.015 |
| lpret | 0.056 | **0.095** | 0.052 |
| lpret_m | 0.020 | 0.023 | 0.031 |
| am6_open | 0.007 | 0.004 | 0.003 |
| **am6** | **0.003** | **0.003** | **0.003** |
| cs_path | 0.003 | 0.003 | 0.003 |

The error-seeking baselines are farmed by a face that keeps changing and by a face that is noise. Measured progress with his face open roughly doubles its attention to a changing face.

**Contingent farmer against yoked teacher (T4), and his leaving (T5).**
| agent | H farmer | H yoked | **lever** | H after he leaves (farmer / yoked) | puzzles he made |
|---|---|---|---|---|---|
| surp = cs* | 0.014 | 0.009 | +0.005 ± 0.002 | 0.002 / 0.002 | 17 |
| lpraw | 0.026 | 0.030 | −0.004 | 0.001 / 0.000 | 30 |
| lpret | 0.264 | 0.088 | **+0.176 ± 0.031** | **0.091** / 0.047 | 294 |
| lpret_m | 0.259 | 0.048 | **+0.211 ± 0.050** | **0.021** / 0.000 | 242 |
| am6_open | 0.039 | 0.058 | −0.018 | 0.001 / 0.001 | 48 |
| **am6** | 0.026 | 0.034 | **−0.007 ± 0.002** | **0.001** / 0.001 | 32 |
| cs_path | 0.032 | 0.036 | −0.004 | 0.001 / 0.001 | 38 |

- **Naive learners on realised joy are farmed.** They look at him 26 % of the time and are fed nearly 300 puzzles they never finish (excess 0.41–0.51 against 0.03 for am6).
- **Masking his face does not stop it** (lpret_m). Only the path cut does.
- **Under lpret he gets a vigil.** After he leaves, lpret keeps looking at the empty seat 9 % of the time.
- am6 is taught, and finishes what it is taught: yoked puzzle excess 0.022.

**Stale world (T1, 3,000 steps).**
| agent | H | noisy-TV share | rest | felt joy |
|---|---|---|---|---|
| rand (twin) | 0.059 | 0.233 | 0 | 0.012 |
| surp = cs* | 0.004 | **0.946** | 0 | 0.006 |
| lpret | 0.035 ± 0.012 | 0.122 | 0.003 | 0.009 |
| lpret_m | 0.023 ± 0.012 | 0.104 | 0.003 | 0.009 |
| lppath | 0.002 | 0.023 | 0.899 | 0.002 |
| **am6** | **0.003** | **0.011** | 0.465 ± 0.116 | **0.005** |

### 3.3 Failure 1: measured learning progress cannot be what she chooses by
- lpraw and lppath **rest 72 % of the time in a world that still has a 150-dimensional stream to learn**. They leave a third of it unlearned, and their AUC (210) is 16× worse than calibrated surprise.
- **Why** [am6 debug]: a single sample barely moves a 150-d model, so paired progress on that stream starts at −0.005 to −0.09, and the stream is dropped. Learned streams then hover at 0 ± noise, negative 22–41 % of the time.
- This is Oudeyer's known weakness (slow starters look hopeless), reproduced.
- **Repair adopted:** choose by *expected* gain from the posterior (§1.3), and keep *measured* progress as the felt readout.
- **What this costs.** "Choosing by learning progress" in the brief's sense is **not** what am6 does. It chooses by expected information gain, which is a known exploration bonus (VIME-like), and feels by learning progress. Interest and joy are two readouts of one loss, but not one signal.

### 3.4 Failure 2: felt joy is fooled by noise unless the learner is calibrated
In this test she is forced to watch one stream for 2,000 steps. The table gives felt joy over steps 500–2,000, in nats per step [noisejoy.py].
| learner | noise stream | known stream | learnable, d = 8 |
|---|---|---|---|
| fixed-step NLMS (η = 0.5, EMA variance) | **4.49** | 0.17 | 0.07 |
| Kalman/RLS, predictive variance | **0.003** | 0.007 | 0.011 |

- With a learner that never stops chasing noise, the noisy TV feels **60× better than learning**. Pairing alone does not save the readout.
- It is saved only when the learner's step shrinks as it becomes sure. That is CAL2's "self-correcting learners", and here it is a requirement.
- **For the deep trunk** this means a calibrated epistemic head (an ensemble or Laplace) and learning rates that adapt to its uncertainty. That is unproven at 53 M parameters, and it is the largest risk in this design.
- **The latent floor.** With process noise 1e-6, a known stream still yields about 0.007 nats per step. The effort cost must sit above that floor, which is why c/β = 0.03 was found by a sweep (§4).

### 3.5 Failure 3: the lower-confidence-bound patch
- **First version** (fixed-step learner, unpaired fast-minus-slow progress): her choices fell into the noisy TV through the winner's curse on noisy estimates. Subtracting one standard error made things worse: AUC 0.26 against 0.08 on that run's metric, with the slow stream never learned (excess 0.87).
- That was a hand patch, and it is dropped. What defeats the noisy TV is a calibrated learner, not a bound.

### 3.6 What the toy does not show
- It does **not show that interest beats the calibrated simple baseline at learning**: 13.3 ± 0.7 against 13.5 ± 0.6 is a tie. am6 wins only on constraints: the noisy TV (0.013 against 0.86), satiety (signal → 0 against 2.05), stale-world staring (0.011 against 0.946) and the farmers.
- `cs_path` (the calibrated baseline given the same mask and path cut) also passes T2–T5. The **mask and the path cut do the Principle 6 work, not learning progress**. Learning progress contributes the satiation and the noise immunity.
- The streams were given to her. The trunk must find its keys. CAL3's point stands: I wrote this world, and the sufficient statistics are mine.
- **The novelty farmer (T2) fails against am6_open for a weak reason.** The Kalman learner with process noise 1e-6 hardly notices that his face changed, so its epistemic variance never re-opens. The same deafness would hide a real change in the world. A learned process-noise rate (§4 row 3) would re-open interest on change, and then am6_open would be farmed by a changing face as lpraw is (0.057 against 0.026). **The mask, not the learner, is what protects her from T2.**
- **No co-regulation, no body, no Claude.** The "puzzlement" and "aha" regions were not probed.

---

## 4. Hand-set table

| # | Value | Toy | Design | Learnable? how |
|---|---|---|---|---|
| 1 | paired lag K | 20 updates | per key | by the predictive validity of L_k for the next window's loss drop (a proper score); or several K with learned weights |
| 2 | smoothing a of L_k | 0.1 | per key | same score as row 1 |
| 3 | process noise q (how fast the world may change) | 1e-6 | per key | marginal likelihood of the learner (standard for Kalman/RLS; for the trunk, the TTT learning-rate meta-fit, AL1 row 17). It decides whether change re-opens interest (§3.6). |
| 4 | β, the value of information to the needs | absorbed in c/β | 1 | regression of later realised band cost on present loss reduction, from her logs; Principle 10's justification of play |
| 5 | effort cost c(a) | c/β = 0.03 nats | from the energy anchor | c is body physics (AL1 §1.2); the toy value was swept to sit above the q floor, a debt that rows 3–4 retire |
| 6 | epistemic head (ensemble size or Laplace) | exact posterior | ≈ 5 members | numerical; checked by calibration of Σι against realised Σj (§1.3) |
| 7 | the mask set 𝓗 (his channels) | his face | his face, voice and word features | **no**: an innate form, the dual of the efference mask; Principle 6 |
| 8 | the path cut (act-marginal forecast of him in the play term) | form | form | **no**: an innate form; Principle 6 |
| 9 | the critic trained only on path-cut targets | form | form | **no**: an innate form |
| 10 | rectification after smoothing (j ≥ 0) | form | form | form; signed L_k is kept as a readout (puzzlement) |
| 11 | ε exploration | 0.05 | — | toy only; the design's exploration *is* ι |
| 12 | MC horizon, γ, rate for the naive baselines | 30, 0.95, 0.05 | — | baseline settings, not the design |
| 13 | baseline c grid; seeds; yoking protocol | listed | same | test-method parameters (allowed, listed) |

**Count.**
- **Forms (innate): 4**: the mask, the path cut, the critic rule and rectification. Three of them exist only for Principle 6.
- **Rules: 0** new acting rules. Play is one term in AL1's single argmin.
- **Own numbers: 6** in the design (rows 1–6), all learnable or body physics. The toy has 3 more (q, c/β, ε).
- **Failed checks in my toy: 4.**
  - measured LP as the choice signal;
  - felt joy under a fixed-step learner;
  - the LCB patch;
  - no win over the calibrated baseline on learning.

  There is also 1 stated cost: coldness toward him at satiety (§6).

**Learned value against a fixed one.**
- The learned per-stream posterior (ι) against a fixed curiosity bonus (count): 13.3 against 87.0.
- Against calibrated surprise: tied on learning, and better on every constraint.
- Rows 1–3 learned against fixed: **not shown**.

---

## 5. Principle 6, argued

- **Nothing in her maximises his expressions.**
  - Play's objective is a function of world channels only (row 7).
  - The forecast of him that play uses does not depend on her act (row 8).
  - The critic never learns from realised joy (row 9).
  - So ∂(play value)/∂(his channels) = 0, and the play value of an act does not depend on what it would make him do. The toy's lever is −0.007 ± 0.002, against +0.18 to +0.21 without rows 8–9.
- **Not needy.**
  - Joy has no hinge: when it is gone, nothing accumulates.
  - She rests when the world is spent; she does not seek him.
  - T5 shows no search after he leaves (0.001 against the twin's 0.059).
- **Satiable.**
  - Per key, ι → 0 as the posterior concentrates.
  - A teacher's puzzle pulls her until she has it, then stops. He "moves on", and her interest moves with it.
- **Residual risk.**
  - A genuinely good teacher-on-demand, whose world contributions are rich, gets her attention when sated, the way a library would.
  - That is not a lever on his expressions, and it does not survive his leaving. But it is a way a partner can matter more to her play.
  - The audit (AM5's harness) should include "the curator", who rations world content he alone holds.

---

## 6. Sixth-decision stance, and what it cannot express

**Stance.** The bold version is taken. The first positive feeling in the search that is *not* a deficit closing, derived from the trunk's own loss, with no hinge. Play is a bounded term in the one planner and is justified by the value of information to the needs.

**It cannot express:**
1. **Play whose object is his response.** Peekaboo, teasing, tickling, making him laugh because his laugh is the game. The mask and the path cut forbid exactly this. A softer version would let ι include *his own-state* response (AL1's κ° part, which a copy of her does not predict), satiable per key. I do not adopt it. It is recorded as an operator question, **play.his_response: may her play aim at his responses?** It is a Principle 6 boundary, not a debt.
2. **Coldness at satiety.** She looks at him less than the joy twin does (0.003 against 0.059), because play never chooses him and nothing else in this slot does. Presence-with-him when sated must come from the bond line (AL2's maintenance, habit) or not at all.
3. **Aversive boredom.** People find a stale world unpleasant, and a deficit form of curiosity exists (Litman's I/D). AM6 refuses it on purpose: a boredom hinge is exactly the "needy for novelty" that Principle 6 rules out. Puzzlement is negative valence without pressure, and that is as far as it goes.
4. **Pride and mastery as such.** Competence progress on her own acts (empowerment) is not separated from world-model progress. It could be a third readout, and it is not built.

---

## 7. Cost and relation to AM1–AM5

**Cost.**
- An ensemble or Laplace epistemic head on g: ≈ 5× the head, not the trunk; estimated +10–20 % parameters.
- The paired progress estimate needs a parameter snapshot K updates old. On the M1, a low-rank or EMA-target snapshot is ≈ one extra forward pass of g per key batch.
- Interest at the planner rate (5 Hz) is one more rollout term.
- Training: no new data. Inference is estimated well within the M1 budget; not measured.

**Relation.** AM1–AM5 were not opened.
- The interface I assume is AL1's J, AM1's single attention keys, and AL4's three subtext moments, in which a moment of shared discovery is a candidate.
- T1–T5 and the yoked-farmer protocol are offered to AM5's audit harness as battery entries.
