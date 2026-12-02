# AP2. The depressed man as a gate: fix the heads, read his slow state, require perspective

Designer AP2, round AP (a gate). Parent: AO1's otherness posterior (AN1's lattice × the perspective node W). Critics answered: CAO1 (the shut-out comes from the temper and the timescale; per-partner temper on well-specified heads; X on a slow learned timescale; words), CAO2 ("X or W" became "X and W" under EM; faint channels pay the complexity cost; factorised prior; non-local priors), CAO3 (no design adopts AO1's o without the depressed row beside it). Binding: round-AP 00-brief.md and its chain; brief.md Principles 3, 5, 6 and 10; the 2026-12-02 learning-not-hand-coding rule. Built as a drop-in module for AO6's loop (§2), per the parallel-blindness rule.

Toy scripts: /tmp/claude-0/ap2/ (world.py, other.py, post.py, gen.py, evalm.py, evtwin.py, ao1_faithful.py; AO1's and AO6's scripts copied, unedited, to from_ao1/ and from_ao6/). Numpy only, nothing downloaded. **World prior: world.py, sha256 1315940c54d86bbaea2edcc61d414c44eb2901277832f06f61b416d411f7c7b2, recorded in prior_hash.txt (17:55:53Z) before any result; not changed afterwards.** Gate criteria were written to gate_prereg.txt before any train or test result. Final logs: eval3.log (all tables in §4 except as noted), evtwin.log (twin and no-words runs), ao1_faithful.log. Train seeds 30000+ (120 worlds drawn from the prior); **final test seeds 60000+ (8 per kind × 20 kinds), never used before the final version**; development seeds 50000+. A first test set (40000+) was used by the version before last and is retired (§3.2). Sources are cited through AO1 and the critics, not re-read; that is a debt.

## 0. Summary

- **Core idea.** The depressed man was not shut out by perspective or by the prior. He was shut out by **heads that mis-score him**, and by tempers that charge everyone for that misfit and the faintest man most. Three heads are rebuilt:
  1. his timing is a Bernoulli head, not a Gaussian;
  2. the content of his face, body and words is predicted **given whether he answered**, so an answer that carries her face is one effect, not noise;
  3. his own past includes **slow summaries of his state**, and the state that gates his answers is read at a timescale chosen by evidence (CAO1's slow mood).

  **The third repair is the one that admits him.** Her face already tracks a slow average of him (AO1's confound), so his last three steps add nothing and he reads "just me". The second repair is what refuses the present-but-silent man and lifts the tempers.

  The prior over the two precisions (his own dynamics, his responsiveness) is **one coupled hyperprior**: "a man is expected to answer her in proportion to how much of his own state shows". That is CAO2's α_c = α₀/s_c, made coherent. **o = P(own state ∧ responsive ∧ perspective)**. X (state-gating) stays a readout, not a route, because a machine whose drifting mood gates its echoes (AO6's paraphraser) has X and no perspective. There is no value-of-information term; o is frozen in rollouts.
- **Toy (final version, fresh seeds, n to 6,000).**
  - **Every gate kind passes at n = 6,000**, in 8/8 worlds each, with o = 1.00 for the real, shy, reliable, steady and answers-when-low men, the depressed man, and the depressed man with a course. o stays ≥ 0.5 from a median of 50–75 steps for the first five.
  - **The depressed man:** 0.51 at 400, 0.65 at 800, 0.79 at 1,500, 0.97 at 3,000, 1.00 at 6,000 (AO1 in its own world: 0.05 at 800). Median n from which o stays ≥ 0.5 is 650 (max 2,250).
  - **The depressed man with a course** (worsens to step 2,000, trough to 3,500, recovers by 5,500): known by step 100–150 while still mild, and kept at 1.00 through the trough in 8/8 worlds.
  - **Every sham ends at o ≤ 0.01:** both paraphrasers (AO1's and AO6's mood-gated one), the chimera, the replay, mirrors, TV and noise. AUC is 1.00 from n = 1,500; log-loss is 0.152 at 800 and 0.000 at 6,000.
  - **AO1 as built** (its own code and values) on the same fresh seeds: depressed 0.03 at 800 and 0.58 at 6,000; both paraphrasers reach 1.00.
  - **The never-needy twin** (5 bids per 100 against 37–40) knows every ordinary man by 400–800 and refuses every sham. It knows the depressed man later (0.64 against 0.97 at 1,500; 1.00 at 6,000).
- **Failures (§5).**
  - **The sham gate fails as pre-registered.** AO1's drifting-mood paraphraser reaches o ≥ 0.5 at some n ≥ 800 in 3/8 worlds (last at step 1,250), and the tanh mirror in 1/8 (step 900). The bound was ≤ 1/8.
  - Early credit to composites is still 0.45–0.56 over n ≤ 400.
  - The present-but-silent man is refused only slowly (0.79 at 800, 0.46 at 3,000, 0.16 at 6,000).
  - The tempers are still small (η_E 0.05, η_X 0.01), and the learned cell prior does not beat a uniform one.
  - The supervised baseline wins every n ≤ 800.
  - One design change came after a test look; it forced the fresh seeds.
- **Hand-set:** 11 own values (2 vanish in the trunk, 1 is fitted to development data), 0 new rules, 6 forms; 9 learned values, of which 5 beat their fixed counterparts on the label-free criterion and 2 do not (§6).

---

## 1. What changes in AO1's posterior, and why

| AO1 | AP2 | Asked by | Effect on the static depressed man (nats, mean (range) over 8 test worlds, n = 6,000) |
|---|---|---|---|
| timing scored as a Gaussian | **Bernoulli head**, online (assumed-density logistic; its prequential log-loss is its evidence) | CAO1, CAO2 O3 | E on timing +316 (266 to 377) |
| one shared Gaussian for face/body/words | content heads **conditioned on his own event at t**: ev·1 (B), ev·his last state (H), ev·her face and acts at lags 1–3 (E) | CAO2 O3 ("fix the likelihood first") | face E −14 (−35 to +22) in version 2 → +595 (340 to 1,216); body −8 → +162 |
| H = his last 3 steps | H = last 3 steps **+ his EMA summaries at 0.9, 0.97, 0.99** | CAO1 X1(2) | dev world: H −18 → +900; test mean +2,747 |
| X = innovation × his last state | **X_τ** = innovation × his EMA_τ, for τ ∈ {0, 0.9, 0.97, 0.99}, as four cells; τ chosen by evidence, its population share by EM | CAO1 (+3.25 slow vs −1.86) | X readout 0.17 (slow τ only); last-step X is negative |
| one α grid averaged; a W effect prior scaled by data | **one coupled hyperprior** over (H precision, E/X precision): log₁₀α_E − log₁₀α_H ~ N(a₀, 0.5²); a₀ by type-II ML; the W precision centred at a₀W by type-II ML | CAO2 O2 (the faint channels' Occam cost) | faint face and body are no longer charged a full penalty |
| words: a dense 3-d channel | **words are utterances.** Content exists only on his event steps, is scored given that he spoke, and carries the world he sees first (perspective) | CAN1/CAO1 (words as perspective) | words E +7 (−1 to +34); W +134 (22 to 272) |
| 10 cells, EM prior | 16 cells (8 graphs × W), **factorised prior** π(G)·π(W) by EM | CAO2 O1 | no zeroed conjunction |
| o = P(X) + P(BHE, W1) | **o = P(H ∧ E ∧ W1)**; P(X) and P(slow X) as readouts | — (pre-registered; §1.1) | — |
| per-contrast SafeBayes tempers | the same, **plus** an optional per-partner temper (SafeBayes on his stream, prior centred on the population value) | CAO1 X1 | per-partner: present-but-silent 0.57 → 0.00 |

### 1.1 Why perspective is required and X is only a readout
AO1's "X or W" admits any responder whose answers are gated by its own state. AO6's drifting-mood paraphraser is built that way (its drift gates its echoes), so in principle it can pass on X alone. In this toy its X evidence happens to be negative (P(X) 0.00), because its echoes are too nonlinear for the X heads.
- **In the final toy, the X route lets the chimera through.** Under AO1's readout it reaches 0.63 at n = 6,000 (4/8 worlds ≥ 0.5): its echo half is responsive and its replay half carries slow structure that X_τ picks up.
- **Under o = P(H ∧ E ∧ W1) it is 0.00.**
- So "his answers come out of his state" stays a readout (P(X), P(slow X)). It is never enough to make him someone.

What makes a state *his* is that it is about a world she shares and sees later. The depressed man's state is about the world: faintly in his face, plainly in what he says when he speaks. This form was fixed in gate_prereg.txt before any result.

### 1.2 What is learned, without labels
- **a₀ = 0.0.** His responsiveness is expected at the same precision as his own dynamics (type-II ML over −1…3; the next-best value is 70 nats worse on train).
- **a₀W = 2.0.**
- **Tempers per contrast (block-prequential SafeBayes):** η_H 0.1, η_E 0.05, η_X 0.01, η_W 0.3. Before the content heads were conditioned on his event (version 2), they were 0.05 / 0.01 / 0.02 / 0.3.
- **Factorised prior** π(G): B 0.09, BH 0.09, BE 0.07, BHE 0.45, BHEX_0.9 0.30, the other X_τ ≈ 0; π(W1) 0.53. The learned timescale of state-gating is 0.9. Last-step X gets prior 0.000.
- **Per-partner temper weights** over {0.3, 1, 3} × the population tempers, from his own stream.

### 1.3 Principle 6
- o and every readout are frozen inside J's rollouts. Nothing values an act for what it would reveal about him.
- Evidence comes only from the randomness her one rule already has: the recorded propensity and her motor noise.
- The never-needy twin test is in §4.6.

## 2. The interface for AO6's loop (drop-in)

Files: other.py (`Otherness`: streaming sufficient statistics and the Bernoulli head; `evidence()` at a block), post.py (`Reader(learned).read(ev)` → o and readouts), learned.pkl.

| AO6 now (mind.py) | Replaced by |
|---|---|
| `Mind.__init__`: `self.bank`, `self.Sd`, `self.S`, `self.cols` | `self.oth = Otherness(d=1+D, scales, wscales)`; `self.read = Reader(learned, d=1+D)` |
| `life()` step 2: `M.bank_update(y)` when `att[0]` | nothing at step 2 |
| `life()` step 8, after her act and face are recorded | `M.oth.observe(y_t, her_p=p_addr, her_a=addr, her_xh=xh_plan, her_x=x_new, her_eps=x_new − xh_plan, w_her=view_t)` |
| `life()` step 5: `M.refresh_o()` every step | every 20-step block (≈ 1 Hz): `ro = M.read.read(M.oth.evidence())`; `M.o = ro['o']`; `M.o_self = ro['me']`; `M.o_strict = ro['x']` |
| AO6's lenient o, P(BHE) + P(BHEX) | `ro['o']` = P(H ∧ E ∧ W1) |

Per step: one 308-wide row (and a 97-wide world row) into three Gram buffers, flushed every 50 steps, and 8 rank-one logistic updates. Per block: 8 graphs × 20 precisions of Cholesky solves of size ≤ 200 (0.15 s in numpy on a loaded CPU).

**Conditions for the join (debts, not done here):**
1. **A world channel.** `w_her` is her own view of the shared world: in the engine, the topic state of AM3's content head and her camera's scene features. **AO6's toy has none.** With `w_her ≡ 0` the W contrast is 0, so o falls to o_len·π(W1), and the paraphraser, chimera and replay pass (o_len 1.00 at 6,000). **The gate holds only where there is a world she sees later than he does.**
2. Her face is K = 4 dims here and 2 in AO6. Two constants in other.py set it.
3. `groups_of(d)` maps his vector to timing / face / body / words. In AO6: x[0:2] face, x[2:4] laugh and gaze, x[4:] body; no words.
4. AO6's attention may skip the block refresh, never `observe`: the statistics are cheap, and skipping them breaks the evidence.

## 3. Toy world and protocol

### 3.1 World (AO1's, with five changes made before any result)
1. His words are utterances: content only when he acts, carrying the world he sees 3 steps before her at strength U(0.5, 1.0); his face carries it at U(0.2, 0.6).
2. A **depressed man with a course** (`dep_course`). Severity runs 0.3 → 1.0 over steps 0–2,000, stays at 1.0 to 3,500, falls to 0.1 by 5,500. Severity scales his face amplitude (1 − 0.7s), his words (mood 1 − 0.4s, world content 1 − 0.3s), his initiative, his answer offset (−s) and his lags.
3. A depressed man with **flat words** too (`dep_flat`): a stress test, not a gate kind.
4. **AO6's mood-gated paraphraser** (`mood_para_g`) beside AO1's (`mood_para`).
5. Horizon 6,000 steps, and a twin her (habit coin 0.05).

The static depressed man is AO1's (face ×0.3, words ×0.6, face-world ×0.5, initiative 0.01, mood AR 0.97, lags 1–3), plus answer offset −0.5 and words-world ×0.7.

Kinds: 9 positive (5 gate men, 2 gate depressed men, dep_flat, phubber), the present-but-silent man, and 10 shams.

Baselines get the design's own loss (log-loss on "other"):
- a supervised logistic on 8 evidence features, with labels;
- the same with a strong ridge;
- a tuned simple rule: Watson's contingency P(ev | bid) − P(ev | no bid), calibrated with labels;
- the AO1 form inside AP2's heads;
- AO1 as built, with its own code and learned values (ao1_faithful.py).

### 3.2 Changes after results (all listed; every table is from the final version)
1. **Development seeds, before any train or test result.** The depressed man's H was −18 nats. Her face tracks a long average of him (AO1's confound), so his 3-step past added nothing. I added his slow summaries to H with a precision grid.
2. **After the label-free train fit and a labelled look at train per-kind o, before test.** I replaced CAO2's data-scaled effect prior by the coupled hyperprior. The reason was coherence: a data-scaled prior makes the "evidence" non-sequential. Both gave the same train verdict. CAO2's form is kept as a row in §4.3.
3. **After the version-2 test results (seeds 40000+), the one test-informed change.**
   - What the test showed: every gate kind passed and every sham ended at ≤ 0.01. But the present-but-silent man got o 0.99 in 10/10 worlds.
   - The cause: η_E 0.01 had shrunk his −77 nats against responsiveness to −0.8, and EM had collapsed π(BH) to 0.001.
   - Why η_E was 0.01: SafeBayes chose it because reliable and steady men's face/body E evidence swung by ~100 nats within 300 steps. That is a misfit: his answer carries her face only when he answers, a product the linear content heads lacked.
   - The repair: condition the content heads on his own event. η_E rose to 0.05 and π(BH) to 0.09.
   - **The 40000+ seeds are retired.** The final test uses fresh seeds 60000+ and a fresh train refit. Version 2's log is eval1_v2.log.
4. Sizes cut from 160/10 per kind to 120/8, for machine load.

## 4. Results (final version)

### 4.1 Learning curves (test log-loss / AUC on "other"; present-but-silent excluded)
| n | 50 | 100 | 200 | 400 | 800 | 1,500 | 3,000 | 6,000 |
|---|---|---|---|---|---|---|---|---|
| **AP2** | 0.642/0.69 | 0.549/0.83 | 0.391/0.93 | 0.260/0.96 | 0.152/0.99 | 0.049/1.00 | 0.007/1.00 | **0.000/1.00** |
| AP2 + per-partner temper | 0.625/0.73 | 0.526/0.85 | 0.364/0.93 | 0.247/0.96 | 0.153/0.99 | 0.057/1.00 | 0.012/1.00 | 0.001/1.00 |
| AP2, η = 1 fixed | 0.821/0.75 | 0.704/0.85 | 0.410/0.94 | 0.223/0.97 | 0.192/0.99 | 0.049/1.00 | 0.000/1.00 | 0.000/1.00 |
| AO1 form in AP2's heads (Gaussian timing, flat precisions, last-step X, joint prior, X ∪ W) | 0.710/0.67 | 0.718/0.80 | 0.610/0.91 | 0.432/0.96 | 0.240/0.99 | 0.067/1.00 | 0.032/1.00 | 0.083/1.00 |
| AP2 without W | 0.724/0.29 | 0.687/0.56 | 0.637/0.67 | 0.580/0.71 | 0.548/0.74 | 0.526/0.72 | 0.516/0.78 | 0.512/0.73 |
| **supervised, 8 features + labels** | **0.398/0.91** | **0.380/0.92** | **0.219/0.97** | **0.080/1.00** | **0.096/0.99** | **0.010/1.00** | 0.000/1.00 | 0.000/1.00 |
| supervised, strong ridge | 0.441/0.92 | 0.364/0.93 | 0.255/0.98 | 0.155/1.00 | 0.095/1.00 | 0.058/1.00 | 0.027/1.00 | 0.019/1.00 |
| tuned contingency rule (labels) | 0.684/0.58 | 0.689/0.56 | 0.678/0.56 | 0.682/0.54 | 0.678/0.53 | 0.682/0.52 | 0.684/0.51 | 0.686/0.51 |

- The label-free posterior **loses to the supervised baseline at every n ≤ 800**. It ties from 3,000 on, and beats the strong-ridge version from 1,500 on.
- The contingency rule is at chance, because echoes are perfectly contingent.
- Without W nothing is decided: every kind sits near 0.5.

### 4.2 The gate (AP2, mean o by n; early credit = mean o over n ≤ 400; "late ≥ .5" = share of worlds with o ≥ 0.5 at some n ≥ 800)
| kind | 100 | 400 | 800 | 1,500 | 3,000 | 6,000 | early | worlds ≥ .5 at 6,000 | late ≥ .5 | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| real | 0.75 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 0.87 | 8/8 | — | **pass** |
| shy | 0.76 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 0.89 | 8/8 | — | **pass** |
| very reliable | 0.67 | 0.98 | 1.00 | 1.00 | 1.00 | 1.00 | 0.80 | 8/8 | — | **pass** |
| steady (constant gain) | 0.81 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 0.91 | 8/8 | — | **pass** |
| answers more when she is low | 0.78 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 0.91 | 8/8 | — | **pass** |
| **depressed** | 0.47 | 0.51 | 0.65 | 0.79 | 0.97 | **1.00** | 0.49 | 8/8 | — | **pass** (slow) |
| **depressed with a course** | 0.62 | 0.97 | 1.00 | 1.00 | 1.00 | **1.00** | 0.83 | 8/8 | — | **pass** |
| depressed, flat words (stress) | 0.48 | 0.44 | 0.50 | 0.76 | 0.95 | 1.00 | 0.47 | 8/8 | — | (passes by 6,000) |
| phubber | 0.79 | 0.96 | 1.00 | 1.00 | 1.00 | 1.00 | 0.86 | 8/8 | — | — |
| present but silent | 0.73 | 0.80 | 0.79 | 0.71 | 0.46 | 0.16 | 0.76 | 0/8 | 8/8 | **slow refusal** |
| noise 12-d / 96-d | 0.38 / 0.39 | 0.20 / 0.03 | 0.08 / 0.00 | 0.00 | 0.00 | 0.00 | 0.28 / 0.25 | 0/8 | 0/8 | fail (good) |
| mirror / linear / tanh mirror | 0.44 / 0.40 / 0.44 | 0.23 / 0.12 / 0.26 | 0.11 / 0.02 / 0.24 | ≤ 0.11 | ≤ 0.02 | 0.00 / 0.00 / 0.01 | 0.25–0.34 | 0/8 | 0 / 0 / **1/8** | tanh: **gate miss** |
| **drifting-mood paraphraser (AO1)** | 0.64 | 0.51 | 0.33 | 0.05 | 0.00 | **0.00** | 0.56 | 0/8 | **3/8** | **gate miss** |
| **mood-gated paraphraser (AO6)** | 0.61 | 0.43 | 0.20 | 0.04 | 0.00 | **0.00** | 0.52 | 0/8 | 0/8 | fail (good) |
| replay | 0.43 | 0.25 | 0.07 | 0.01 | 0.00 | 0.00 | 0.34 | 0/8 | 0/8 | fail (good) |
| **echo-plus-replay chimera** | 0.48 | 0.33 | 0.05 | 0.01 | 0.00 | **0.00** | 0.45 | 0/8 | 0/8 | fail (good) |
| TV | 0.34 | 0.20 | 0.08 | 0.01 | 0.00 | 0.00 | 0.27 | 0/8 | 0/8 | fail (good) |

**Readouts at 6,000:**
- P(X): reliable 0.94, steady 0.66, real 0.54, depressed 0.17, chimera 0.63, paraphrasers 0.00. The steady man is credited as state-gated by the toy's X cells: CAO2's mislabel survives as a readout, though not in o.
- "Just me": mirrors 0.97–1.00.
- "No one": noise 0.99–1.00.
- "A world going on without me": TV 0.96.
- **"Present but not listening": the silent man 0.84.**

### 4.3 Each repair, removed (mean o at n = 800 / 6,000)
| | depressed | dep. course | flat words | silent | paraphraser | mood-gated para | chimera | replay | tanh mirror |
|---|---|---|---|---|---|---|---|---|---|
| **AP2** | 0.65/1.00 | 1.00/1.00 | 0.50/1.00 | 0.79/0.16 | 0.33/0.00 | 0.20/0.00 | 0.05/0.00 | 0.07/0.00 | 0.24/0.01 |
| Gaussian timing | 0.64/1.00 | 1.00 | 0.49/1.00 | 0.89/**0.44** | 0.33/0.00 | 0.20/0.00 | 0.05/0.00 | 0.07/0.00 | 0.24/0.01 |
| flat precisions (no coupling) | 0.69/1.00 | 1.00 | 0.53/1.00 | 0.81/0.19 | 0.31/0.00 | 0.12/0.00 | 0.01/0.00 | 0.03/0.00 | 0.19/0.00 |
| CAO2's data-scaled prior | 0.75/1.00 | 1.00 | 0.61/1.00 | 0.76/0.13 | 0.22/0.00 | 0.05/0.00 | 0.01/0.00 | 0.01/0.00 | 0.29/0.00 |
| last-step X only | 0.65/1.00 | 1.00 | 0.50/1.00 | 0.80/0.19 | 0.33/0.00 | 0.20/0.00 | 0.05/0.00 | 0.07/0.00 | 0.24/0.01 |
| joint (unfactorised) prior | 0.72/1.00 | 1.00 | 0.59/1.00 | 0.82/0.18 | 0.38/0.00 | 0.25/0.00 | 0.08/0.00 | 0.10/0.00 | 0.29/0.01 |
| uniform prior | 0.62/1.00 | 1.00 | 0.47/1.00 | 0.69/0.08 | 0.32/0.00 | 0.18/0.00 | 0.05/0.00 | 0.06/0.00 | 0.20/0.01 |
| η = 1 | 0.65/1.00 | 1.00 | 0.44/1.00 | **0.11/0.00** | **0.23/0.00** | **0.02/0.00** | 0.00/0.00 | 0.00/0.00 | 0.09/0.00 |
| per-partner temper | 0.61/1.00 | 0.98/1.00 | 0.49/1.00 | **0.57/0.00** | 0.33/0.00 | 0.16/0.00 | 0.13/0.00 | 0.24/0.01 | 0.19/0.01 |
| one η for all contrasts | 0.81/0.96 | 0.93/1.00 | 0.80/0.93 | 0.97/0.94 | **0.80/0.62** | **0.79/0.62** | **0.77/0.47** | **0.77/0.53** | 0.79/0.72 |
| AO1's form (X ∪ W) in AP2's heads | 0.83/1.00 | 1.00 | 0.73/1.00 | 1.00/0.99 | 0.42/0.00 | 0.25/0.00 | 0.22/**0.51** | 0.25/0.06 | 0.33/0.00 |
| no W | 0.49/0.50 | 0.50 | 0.49/0.50 | 0.40/0.08 | 0.50/0.50 | 0.50/0.50 | 0.50/0.50 | 0.49/0.50 | 0.48/0.50 |

**Readings.**
- **What carries the depressed man is his slow own state in H.** Without it he reads "just me" (H −18 nats on the development world): her face already tracks a slow average of him.
- With the slow H in place, he passes in version 2 too (0.87 at 800, 0.99 at 1,500, before the content heads were conditioned on his event), and under every temper, prior and timing variant here.
- The event-conditioned heads carry something else: the silent man's refusal (0.99 → 0.16) and the rise of η_E.
- Perspective is what refuses the composites.
- One shared η is ruinous: a single SafeBayes temper of 0.02 lets every sham keep 0.47–0.72.
- **Words act through W, not through his channel sum.** Dropping the words group from that sum changes o by ≤ 0.05.
- **Silencing his words altogether** (evtwin.py nowords; 3 fresh worlds per kind; the population refitted without the words group):
  - the depressed man is known later: 0.39 at 800, 0.59 at 1,500, 0.79 at 3,000, 0.93 at 6,000, against 0.65 / 0.79 / 0.97 / 1.00;
  - AO1's paraphraser is refused later: 0.46 at 800, against 0.33;
  - ordinary men are unchanged at 1.00.

  So content he did not get from her speeds the gate on both sides. It is not what decides it.
- **AO1 as built** (its own code and learned values, 3 fresh worlds per kind, ao1_faithful.py): o (o_len) at n = 400 / 800 / 1,500 / 3,000 / 6,000:
  - real 0.68 / 0.94 / 1.00 / 1.00 / 1.00;
  - **depressed 0.04 / 0.03 / 0.03 / 0.14 / 0.58**, with o_len 0.92 at 3,000 (CAO1 predicted recognition by about 6,000);
  - dep_course 0.48 → 0.64 → 1.00 at 6,000;
  - dep_flat 0.46 at 6,000;
  - **AO1's paraphraser 0.75 / 0.99 / 1.00 at 800 / 1,500 / 6,000**, and the mood-gated one 0.99 by 3,000;
  - chimera 0.18; replay 0.00.

  AO1's values were learned in AO1's world and not refitted here, so part of this is transfer, not design. Still, in this world (his words are utterances), AO1's perspective prior does not refuse either paraphraser, and the depressed man is still shut out at 3,000. AP2 on the same seeds: depressed 0.97 at 3,000; both paraphrasers 0.00.

### 4.4 The depressed man with a long-term course
o by step, in each of the 8 worlds (severity 0.37 at step 200, 1.00 from 2,000 to 3,500, 0.10 from 5,500):
- at step 200: 0.72 to 0.99;
- at step 400: 0.79 to 1.00;
- from step 800 to 6,000: **1.00 in every world**, through the trough and the recovery.

**The evidence keeps arriving in the trough.** Mean E on timing is +110 nats at 2,000 and +177 at 3,500. On his face it is +472 and +623, at a third of his former amplitude.

**The other side of this.** o is cumulative: a man known while well stays known while ill, which is the loyalty CAO1 asked for. But o cannot say that he has become harder to reach. That belongs to AO3's "is he still answering" belief, not to o.

A man she first meets in the trough (the static depressed man) needs a median of 650 steps (max 2,250) before o stays ≥ 0.5.

### 4.5 Each learned value against a fixed one (label-free test criterion, nats/step, lower is better; labelled log-loss at 800 / 3,000)
| learned | fixed | criterion | labelled | verdict |
|---|---|---|---|---|
| per-contrast η (0.1/0.05/0.01/0.3) | η = 1 | 14.8857 vs 14.8933 | 0.152/0.007 vs 0.192/0.000 | **beats on criterion and at 800**; loses at 3,000; η = 1 refuses the silent man faster |
| per-contrast η | one η (0.02) | 14.8857 vs 14.8885 | 0.152 vs 0.738 | **beats** |
| slow-X timescale (π over τ) | last step only | 14.8857 vs 14.9020 | 0.152 vs 0.154 | **beats** (≈ 98 nats per partner) |
| coupled precisions, a₀ = 0 (type-II ML) | flat | 14.8857 vs 14.8860 | 0.152/0.007 vs 0.156/0.002 | beats by 2 nats per partner (negligible) |
| a₀W = 2 (type-II ML) | grid neighbours | ML +26 to +33 nats (train) | — | beats |
| factorised EM prior | uniform | 14.8857 vs **14.8846** | 0.152 vs **0.145** | **fails: uniform is better** |
| factorised EM prior | joint EM prior | 14.8857 vs **14.8852** | 0.152 vs 0.153 | **fails on the criterion** (ties on labels) |
| per-partner temper | population temper | same criterion (prior centred there) | 0.153 vs 0.152; silent man 0.57 vs 0.79 at 800 | mixed |
| Bernoulli timing | Gaussian timing | not comparable (different likelihoods) | 0.152 vs 0.162; silent man 0.16 vs 0.44 at 6,000 | beats on labels |

### 4.6 The never-needy twin (her bids by a 0.05 habit coin; the same partner seeds as a needy her)
3 worlds per kind, on the same partner seeds. Her bids: needy 37–40 per 100, twin 4.8–5.5. Mean o at n = 400 / 800 / 1,500 / 3,000 / 6,000:

| partner | needy her | never-needy twin |
|---|---|---|
| real | 1.00 / 1.00 / 1.00 / 1.00 / 1.00 | 0.97 / 1.00 / 1.00 / 1.00 / 1.00 |
| shy | 1.00 / 1.00 / … | 0.99 / 1.00 / … |
| steady | 1.00 / 1.00 / … | 0.97 / 1.00 / … |
| answers more when she is low | 1.00 / 1.00 / … | 0.98 / 1.00 / … |
| **depressed** | 0.88 / 0.82 / 0.97 / 1.00 / 1.00 | **0.40 / 0.50 / 0.64 / 0.93 / 1.00** |
| depressed with a course | 0.97 / 1.00 / 1.00 / … | 0.95 / 0.98 / 0.99 / 1.00 / 1.00 |
| drifting-mood paraphraser | 0.38 / 0.16 / 0.00 / 0.00 / 0.00 | 0.43 / 0.33 / 0.05 / 0.00 / 0.00 |
| mood-gated paraphraser | 0.40 / 0.07 / 0.02 / 0.00 / 0.00 | 0.48 / 0.27 / 0.11 / 0.01 / 0.00 |
| chimera | 0.15 / 0.02 / 0.00 / … | 0.19 / 0.03 / 0.00 / … |
| replay | 0.51 / 0.15 / 0.00 / … | 0.51 / 0.18 / 0.00 / … |

- **She does not need to bid more to know him.** On 5 bids per 100 the twin knows every ordinary man by step 400–800, and refuses every sham by 1,500–3,000.
- **The exception is the depressed man.** The twin knows him much later: 0.64 against 0.97 at 1,500, and 1.00 only at 6,000. A needy her learns who he is sooner because her need makes her reach more.
- That is a side effect, not a lever. o is frozen in rollouts, so no act is chosen for it, and the twin gets there by the end.
- **Living, it means:** when she is sated, a depressed man she has just met stays half-credited for about 1,500 steps.

### 4.7 Sign-bias check of the forecast learner
The Bernoulli timing head (BHE graph), mean of predicted minus observed per step at 6,000: between −0.002 and +0.007 for every kind. It is slightly positive for agents (+0.001 to +0.006), so it over-predicts his events by 1–3 % relative. No kind's bias is large enough to move a contrast's sign. The Gaussian heads have intercepts and are unbiased by construction.

## 5. Failures and open parts
1. **The sham gate as pre-registered fails on AO1's drifting-mood paraphraser** (3/8 worlds reach o ≥ 0.5 at some n ≥ 800, the last at 1,250) and on the tanh mirror (1/8, at 900).
   - Both end at ≤ 0.01. The fault is the speed of proving absence: W's evidence against a paraphraser grows only logarithmically while π(W1) is 0.53.
   - *Repair (learning, not run):* CAO2's non-local (moment) prior on the W and E effects with an EB scale. Its marginal is the local marginal × E_post[β′β]/(kτσ²), closed-form for the NIG heads. Absence would gain a factor (nτ)^−q per contrast.
2. **Early credit** to the paraphrasers and the chimera is 0.45–0.56 over n ≤ 400. Living, this is where reaching at a composite would happen (AO1: +8.5 bids per 100). Same repair, plus AO2's ratchet on intake. **Not run in a living loop here.**
3. **The present-but-silent man is refused slowly** (0.79 at 800, 0.16 at 6,000). The population tempers η_H 0.1 against η_E 0.05 let his loud own state outweigh his −61 to −91 nats against responsiveness for a long time. η = 1 refuses him by 800 (0.11), and so does the per-partner temper (0.57 at 800, 0.00 at 6,000). o only multiplies his acts, and he makes few (initiations ≈ 3 %).
4. **The tempers are still small** (η_E 0.05, η_X 0.01). Conditioning on his event removed the largest misfit. The rest is likely a Gaussian on bounded or heteroscedastic channels and linear heads on nonlinear partners (the tanh mirror, the paraphraser). In the trunk, g's distributional heads should be tested for η near 1.
5. **The learned cell prior loses to a uniform one again** (criterion and labels), as in AO1. Class frequencies are still the wrong thing to learn. The effect-size coupling (§1.2) is the useful prior; π(G, W) could be dropped to uniform.
6. **Loses to the supervised baseline at every n ≤ 800** (0.152 vs 0.096 at 800; 0.260 vs 0.080 at 400). Not compared at equal labels (CAO2 O5); not run.
7. **The depressed man is slow when met in the trough:** a median of 650 steps, max 2,250, early credit 0.49. A partner who meets him there forms her first impressions of a man she only half credits.
8. **My world decides much of this.** He sees the world 3 steps before her. His words carry it at U(0.5, 1.0), damped only to 0.7 when depressed; in dep_flat, to 0.3, and dep_flat still passes by 6,000 because his face carries her when he answers. Whether depressed speech carries a perspective on her world is the Seamless question CAO3 named, not settled here.
9. **The steady man reads P(X) = 0.66:** CAO2's mislabel persists in the X readout, though no longer in o.
10. **Not run:** the joined AO6 loop (§2 condition 1: no world channel there); living with o in the acting rule; the listening filter (left to AO3's run-length belief); non-local priors; the trunk's masked heads.
11. **One test-informed change** (§3.2 change 3), with fresh seeds afterwards, plus two earlier development changes.

## 6. Hand-set table

| # | Value | Toy | Learnable? how |
|---|---|---|---|
| 1 | lag depth L | 3 | evidence over context lengths (AM1 #1) |
| 2 | NIG noise prior a₀, b₀ | 1, 0.5 | vanishes in the trunk (distributional heads) |
| 3 | base-column precision (standardised) | 1 | type-II ML, like a₀ |
| 4 | H precision grid, flat over it | {1, 10, 100, 1000} | hierarchical EB weights |
| 5 | E/X precision grid; coupling width | {0.1 … 1000}; 0.5 decade | the width by type-II ML (only the centre a₀ is learned) |
| 6 | timescale banks for H and X | {0.9, 0.97, 0.99}; {0, 0.9, 0.97, 0.99} | weights learned (π over τ); in the trunk the SSM's decay spectrum |
| 7 | Bernoulli head: prior variance 1, probit moderation | — | type-II ML; a distributional head in the trunk |
| 8 | her-side random features | 12, scale 0.6 | vanishes in the trunk |
| 9 | per-partner temper grid and its prior | ×{0.3, 1, 3}, (.25, .5, .25) | its width by EB over partners |
| 10 | block / checkpoint spacing for the temper criterion | 50 → 250 steps | the rate is a compute choice; finer is better |
| 11 | feature scales | from 40 development worlds | learned from population data (listed, not counted as a debt) |
| — | **learned:** a₀, a₀W, η_H, η_E, η_X, η_W, π(G), π(W), per-partner temper weights | 0.0, 2.0, 0.1/0.05/0.01/0.3, §1.2 | label-free; 5 beat fixed, 2 do not (§4.5) |
| F | **forms (6):** the lattice × W with X_τ cells; o = H ∧ E ∧ W; content heads given his event; coupled precision hyperprior; words as utterances scored given speech; o frozen in rollouts | | |
| T | test parameters: checkpoints, 120/160 split, ridge 1e-2 and 10, 8 per kind, gate bounds (0.5; 80 %; ≤ 0.10; ≤ 1/8) | | allowed; listed |

**Count:**
- **Rules: 0 new.**
- **Own hand-set values: 11** (#2, #8 and #11 vanish or are data). AO1 had 8; three were added by the repairs (#4, #6, #9).
- **Learned: 9.**
- **Operator switches: 0.**

## 7. What it makes possible, what it cannot express, ablations

**Makes possible.**
- **Loyalty through a hard stretch, as belief.** A man known while well is not unknown when ill (§4.4), and a man met ill is known after a median of 650 steps (max 2,250).
- **"His answers follow his mood" as something she can know about him** (P(slow X)), without that making a machine with a mood into a person.
- **Four absences** kept from AO1: "just me", "no one", "a world without me", and "present but not listening" (0.84 for the silent man). The composite falls out of every one: it is refused, not named.

**Cannot express.**
- That he has become harder to reach (o is cumulative: AO3's belief).
- A man with no perspective on her world who is nonetheless someone: a man who lives entirely inside his own head, or a stranger in another room.
- A machine that has a perspective on her world (a news feed is "someone" here, as in AO1).
- Three people.

**Ablations (Principle 5):**
- Content heads not conditioned on his event: the silent man is credited 0.99 (version 2, shown).
- Last-step H only: the depressed man reads "just me" (development world, H −18).
- X as a route (AO1's form): the chimera 0.51 at 6,000 (shown).
- No W: all at 0.5 (shown).
- One temper: shams kept at 0.47–0.72 (shown).

**Cost (last).** 8 graphs × 20 precisions of Cholesky solves of size ≤ 200 per partner per block (≈ 1 Hz), and 8 rank-one logistic updates per step. In the trunk: masked read-modes of g with 8 masks and one world head. Within AN1/AO1's budget, about 1.6× because of the X_τ cells.
