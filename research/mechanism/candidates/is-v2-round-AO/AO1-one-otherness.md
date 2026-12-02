# AO1. One otherness: a single posterior on AN1's graphs, across channels, with perspective

Designer AO1, round AO (a join). Parents: AN1 (the five-graph lattice on her innovations), with the otherness readouts of AN2, AN3, AN4 and AN5 folded in as parts of it, and AM1 as the mind it plugs into. Critics answered: CAN1 (perspective; participation as attunement; "present but deaf" as a class), CAN2 (one posterior across channels; label-free temper per contrast; effect-size priors), CAN3 (innovations, not her raw past; act probabilities recorded by the one acting rule, by extra posterior draws if it is Thompson-like). Binding: round-AO 00-brief.md and its chain; brief.md Principles, Principle 6 first; the 2026-12-02 learning-not-hand-coding rule.

Toy scripts: /tmp/claude-0/ao1/ (world.py, ev.py, gen.py, post.py, evalm.py, diag_prior.py, live.py, live_an.py, thompson.py, prior_vs.py), numpy only, nothing downloaded. **The world prior is world.py, sha256 f3d6caef192e37b5fd682519a5856b395534d1f4617b14e4e4af292054e5b8c3, recorded in prior_hash.txt before any result; world.py was not changed afterwards.** Four design changes were made after seeing results; all are listed in §5.1, and every table below is from the final version (eval4.log, live.pkl). Sources are cited from memory; that is a debt.

## 0. Summary

- **Core.** There is one per-partner posterior over a small set of causal graphs of his stream, and every design reads it. The graphs are AN1's lattice {B, B+H, B+E, B+H+E, B+H+E+X} crossed with a **perspective node W** ("his past predicts the world she will see later, beyond her own view of it"; CAN1). Each cell is scored by exact evidence summed over his channel groups (timing, face, body, words) and the world group. E is always her **innovations** (sampled act minus its recorded probability, and her efference noise), never her raw past. The temper is learned without labels, per contrast. The prior over cells is learned by empirical Bayes.
  - **o** (the intake factor in AM1's ι) is one region of the posterior: an other is his own state, responsive to her, and either state-gated (X) or with a perspective on her world (W).
  - **"Listening now"** is a change-point filter inside the responsive graphs. **"Present but not listening"** is the cell B+H with W: a man with his own view of the world who is deaf to her. It is distinct from B+H without W ("a world going on that is not mine": replay, TV).
  - **Attunement** is AN2's participation, kept as a forecast of his response to her bid at the joint state. It is not a gate.
  - **No value-of-information term.** o and "listening now" are frozen in rollouts. She never bids to test him.
- **Toy** (240 train / 240 test worlds, 17 partner kinds, learning curves n = 20–800):
  - At n = 800, o is 0.98 for the real man, 0.98 for the steady (constant-gain) man, 0.87 for the man who answers more when she is low, 0.99 for the shy and the very reliable man, and 0.92 for the man who stops listening at times.
  - o is 0.01 for the drifting-mood paraphraser and 0.02 for the echo-plus-replay chimera. **Without the perspective node both get 0.53 and 0.68.** Replay, mirrors, TV and 12-d and 96-d noise are 0.00–0.01.
  - AUC 0.99 at n = 800. Log-loss 0.311, against 0.263 for a supervised baseline given labels and the same loss (I lose); the lenient AN1 form gets 1.72 and raw Granger 0.68.
  - Living, with AM1's one acting rule: no futile reaching at a silent man, a replay or a mirror (need-driven bids +0.0). Between 0.7 and 0.95 a more responsive man draws less (+14.1 → +11.5 bids per 100). The never-needy twin knows a real man at 0.86 against her 0.97, and a steady 0.4-answerer at 0.97 against 0.99.
- **Failures (§6).** The main ones:
  - **The depressed man is shut out** (o 0.05; living: need pinned at the ceiling, no need-driven bids). This is the red line of CAN1 and the operator, and it is crossed.
  - Composites get early credit (0.15–0.23 over the first 400 steps), and she reaches at the paraphraser (+8.5 per 100).
  - The learned graph prior does not beat a uniform one.
  - "A more responsive partner draws less" fails below 0.7.
  - The vigil at a man who stops listening lasts about 80 steps, not 9–16.
- **Hand-set:** 8 own values (2 vanish in the trunk), 7 learned values, 5 forms, 0 new rules, 0 operator switches (`other.strict` is retired).

---

## 1. The one posterior

### 1.1 Cells
For each partner, the hypotheses are 10 cells (G, W):
- G ∈ {B, B+H, B+E, B+H+E, B+H+E+X} on his channels;
- W ∈ {0, 1} on the world she observes.

| Cell | Meaning | Region read as |
|---|---|---|
| B, any W | nothing there | "there's no one there" |
| B+E, any W | caused by her alone (Watson's self) | "that's just me" |
| B+H, W = 0 | own dynamics, deaf, about no world of hers | "a world going on without me" (replay, TV, recording) |
| **B+H, W = 1** | own dynamics, a view of her world, deaf to her | **"present but not listening"** (phone, absorbed, stonewalling) |
| B+H+E, W = 0 | own drift glued to a responder, about nothing | a composite (paraphraser, chimera); not an other |
| B+H+E, W = 1 | own state with a perspective, responsive | an other (steady man, man tuned to her) |
| B+H+E+X, any W | his answers come out of his state | an other |

**o = P(B+H+E+X) + P(B+H+E, W = 1)**: own state, responsive, and either state-gated or with a perspective. The lenient AN1 form (P(B+H+E) + P(B+H+E+X), any W) is kept as a readout, o_len. This is a form (F2 in §7). It replaces AN1's "strict" readout, which CAN1 showed mislabels the even-tempered man, by "X **or** W". The steady man and the man tuned to her pass on W. The machine with a mood fails both.

### 1.2 Evidence: one sum across channels, on innovations
For each cell, the evidence is the exact log marginal likelihood (equal to the prequential log-likelihood) of the first n steps:

 **S(G, W; n) = Σ_{c ∈ {timing, face, body, words}} log p(y^c_{1:n} | G) + log p(w_{1:n} | W)**

- **Blocks on his channels.** B is her predictable part: the recorded act probability p, her forecast face x̂ with the same nonlinear features, and her own view of the world w. H is his past. E is her innovations (a − p, ε) and nonlinear features of her face *conditioned on* those of x̂ (AN1's fair-capacity rule). X is (a − p)·(his last state).
- **The world group.** It predicts w_t from her own past view of it (and her p, x̂). W = 1 adds his past (all channels).
- **Words carry most of the perspective in the engine.** They are content he did not get from her that later proves true (CAN1); AM3's content head is the target there.
- **One posterior, one sum.** The evidences add across channel groups under one shared cell, so a quiet face and an informative voice are not two gates. In the toy, face-only evidence gives AUC 0.78 at n = 800 against 0.99 for all channels with W.

**Act probabilities (CAN3).** AM1's one acting rule is p(a | z) ∝ π_h(a | z) · exp(−J(a)/T). For binary bids p is exact: σ(logit π_h + (J₀ − J₁)/T). It is logged at every act. If the one rule is ever made Thompson-like (AN4, AN6), p is estimated from M extra draws of the same posterior. In the toy, M = 4 and M = 8 leave a replay at o 0.01 and a real man at 0.93–0.96 at n = 800, the same as the exact propensity (§5.6).

### 1.3 What is learned, and how (no labels anywhere)
- **Temper per contrast (CAN2).** The tempered score of a cell is a sum over the contrasts it contains: η_H(B+H vs B), η_E(B+H+E vs B+H), η_X(+X vs B+H+E), η_W(W1 vs W0). Each η is chosen by the block-prequential log-loss of its own two-model mixture on his stream (SafeBayes; Grünwald 2012). Learned values: **η_H 0.02, η_E 0.05, η_X 0.01, η_W 0.02**.
- **Graph prior π₀ over the 10 cells** by EM over the training partners. Most mass goes to B+H+E+X with W 0.39, B+H with W = 0 0.19, B+H+E with W = 0 0.16, B+E 0.11, B 0.09, and "present but not listening" 0.06.
- **Effect-size prior for W (CAN1 repair 4).** A man is expected to show perspective *in proportion to how much of his own state shows*. The W coefficients get prior precision α = α₀/s, where s is his own-past evidence gain per step. A machine with a loud drift and no world content is then refused quickly, because the man-hypothesis predicted a large W. A faint man is judged near the prior. log₁₀ α₀ = 1.5 is learned by type-II maximum likelihood.
- **Hazard of "listening now".** A two-state change-point filter over blocks of 20 steps; per block, on = B+H+E head, off = B+H head. The hazard 0.03 per block is chosen by marginal likelihood (it beats 0.1 by 128 nats on the training set).

### 1.4 Readouts (all regions of the one posterior; none is a gate)
- **o.** The ownness factor of AM1's ι = o · Δc · [Δ𝔇̂]₊, and the care gate AN6 lacked.
- **Listening now:** λ = P(B+E) + o_len · P(on | data). It enters only g's forecast of his answer to a bid.
- **Present but not listening:** P(B+H, W1) + o · (1 − P(on)).
- **The three absences of AN1, now four:** "just me", "no one", "a world without me", "present but not listening".
- **Attunement:** the forecast rise in his answer from a bid of hers now, at the joint state (his last state and her propensity, so a man tuned to her is attuned *when she is low*; CAN1). It feeds Δc's non-verbal part, as AN2 proposed.

## 2. Plugging into AM1, and what it replaces

| Was | Where | Becomes |
|---|---|---|
| o(z): population calibrator on π₀ and the echo-sham residue | AM1 §2.2 (hand-set #4 calibrator part, #6) | o of §1.1 |
| AN1's lenient o; AN1's strict o as "his answers come from him" | AN1 §2.2, F1 | o (X or W); the strict reading is no longer an introspective claim |
| AN2's P(full) as the intake gate; Π | AN2 §2 | AN2's Π is the X node; its machinery is **attunement in Δc**, not a gate |
| AN3's four-model otherness factor on the message stream | AN3 | the message channel is one more evidence group in the same sum |
| AN4's o\* (own-past Bayes factor) and κ | AN4 | o\* is the H contrast; κ is the E contrast's effect size on gaze; the futile-reaching prior is the B+H cells' learned mass |
| AN5's {none, echo, stream, mutual} kinds | AN5 | the corners B, B+E, B+H, B+H+E; AN5's I_kind is dropped (it was value of information) |
| AN6's ungated care | AN6 | care multiplied by o (a mirror gets none) |

**her_step order** (AM1's, unchanged):
1. The intake for his act uses o from the last block.
2. Update z.
3. Act by the one rule, logging p.
4. At each block boundary (20 steps, ≈ 1 Hz in the engine), add the evidence increments and refresh o, λ and the readouts.

In the trunk, the cells are masked read-modes of g trained with stream dropout (AN1 §3), with one evidence sum per channel head and five plus two scalars of state per partner.

## 3. Principle 6: no testing him

1. **No value of information.** o, λ and every readout are frozen at their current values inside J's rollouts. The posterior is a martingale under her model, so the frozen value is its own forecast. No term is a function of the posterior's uncertainty. CAN3's V_info about *him* is not used here; whatever AO3/AO6 decide for world information, this posterior gets no term.
2. **The evidence comes only from randomness she already has:** the habit draw and the temperature of the one rule, and her body's noise.
3. **The never-needy twin** (𝔇 ≡ 0, the same z, the same rule) computes the same posterior. Its bids are the habit draw, 3.6–4.1 per 100. It identifies the steady 0.4-answerer at 0.97 (her 0.99), the real man at 0.86 (her 0.97) and the 0.7- and 0.95-answerers at 1.00 (her 1.00). **She does not need to bid more to know him.**
4. **What o changes.** It changes only g's forecast intake, so a needy her forecasts more from a man she believes real. At satiety ∇𝔇 = 0 and o moves no act.

## 4. The toy world (fixed and hashed before results)

- **Kinds and prior.**
  - Positive set ("an other", 0.44): real 0.10, shy 0.05, very reliable 0.05, **steady (constant gain, no state gating) 0.06**, **her-responsive (answers more when her need is high) 0.06**, **depressed 0.07** (face and body ×0.3, words ×0.6, perspective ×0.5, initiative 0.01, mood AR 0.97, lags 1–3), **phubber (stops listening, on→off hazard 1/100, off→on 1/60) 0.05**. Every partner that an earlier readout failed is in this set.
  - Present-but-silent man 0.05: own mood and view of the world, never listens. He is reported separately, because o only multiplies acts he never makes.
  - Non-others (0.51): 12-d noise 0.04, 96-d noise 0.04, mirror 0.05, linear-transformed mirror 0.04, tanh (paraphrasing) mirror 0.05, **drifting-mood paraphraser 0.08**, **replay of a real man with another her in another world 0.09**, **echo-plus-replay chimera 0.07**, AR TV 0.05.
- **His channels.** Timing (answer/initiation events), face 6, body 2, words 3.
- **A shared world** w (3-d AR(0.9)). He sees it 3 steps before she does (perspective strength U(0.2, 0.6)), and her face reacts to it when she sees it.
- **Her.** In the evaluation worlds, AM1's rule with a one-step linear forecast: bid logit = offset (calm −3.6 / needy −0.85) + 1.5·need + 0.8·EMA of his events. Her face reacts to a long EMA of him: that is the confounder that fools raw Granger causality.
- **Split.** 240 train (seeds 10000+) and 240 test (20000+).
- **Baselines** get a labelled logistic calibration per n and are scored with the same log-loss on "other". The present-but-silent man is excluded from both scores.

### 4.1 Post-hoc changes (all reported; all tables are from the final version)
1. **Run 1** (uniform effect prior on W). The depressed man got o 0.07. I then scaled W's prior by how much of his own state shows (§1.3). The run-1 row is kept in Table 5.2.
2. **Run 2** had a separate "switching" cell (B+H+E with on/off segments). It nests B+H, so under small tempers its prior absorbed the replay and the silent man (silent man o 0.99, then 0.83). I replaced it by the change-point filter *inside* the responsive cells, and B+H with W became the "present but not listening" class.
3. **The η grid was widened twice**, because the learned values sat at the edge (0.1, then 0.02).
4. **The temper criterion was switched from a joint one to per-contrast** after I saw run 3's per-kind table, where the silent man got 0.83 under the joint temper. This choice used the labels of the per-kind table. It is a label leak into design selection, and the joint-temper row is shown so it can be judged.

## 5. Results

### 5.1 Learning curves (test log-loss / AUC on "other")
| n | 20 | 40 | 100 | 200 | 400 | 800 |
|---|---|---|---|---|---|---|
| **AO1 (final)** | 0.723 / 0.53 | 0.708 / 0.68 | 0.601 / 0.84 | 0.471 / 0.91 | 0.353 / 0.96 | 0.311 / 0.99 |
| joint-criterion temper (run 3) | 0.682 / 0.59 | 0.650 / 0.72 | 0.516 / 0.86 | 0.382 / 0.92 | 0.250 / 0.97 | 0.176 / 0.99 |
| η = 1, uniform prior | 1.490 / 0.75 | 0.858 / 0.90 | 0.595 / 0.95 | 0.729 / 0.94 | 0.649 / 0.93 | 0.680 / 0.94 |
| no perspective node | 0.686 / 0.58 | 0.695 / 0.53 | 0.591 / 0.71 | 0.512 / 0.77 | 0.411 / 0.88 | 0.301 / 0.94 |
| face only, no W | 0.710 / 0.52 | 0.723 / 0.46 | 0.632 / 0.68 | 0.597 / 0.70 | 0.604 / 0.76 | 0.676 / 0.78 |
| lenient AN1 form (o_len) | 0.693 / 0.51 | 0.685 / 0.59 | 0.683 / 0.75 | 1.089 / 0.74 | 1.408 / 0.74 | 1.723 / 0.76 |
| supervised, 8 evidence features, labels | **0.557 / 0.78** | **0.375 / 0.92** | **0.243 / 0.96** | **0.152 / 0.99** | **0.082 / 1.00** | **0.263 / 0.99** |
| own-past gain o\* (AN3/AN4), labelled | 0.676 / 0.64 | 0.613 / 0.73 | 0.588 / 0.71 | 0.574 / 0.68 | 0.579 / 0.64 | 0.586 / 0.61 |
| raw Granger lenient, labelled | 0.706 / 0.42 | 0.683 / 0.67 | 0.652 / 0.70 | 0.655 / 0.66 | 0.679 / 0.38 | 0.679 / 0.44 |

- The label-free posterior beats every *readout* of round AN at every n from 100: o\*, raw Granger, and the lenient AN1 form, whose log-loss rises with time because it credits composites ever more confidently.
- **It loses to the supervised baseline at every n.** Most of that loss is the depressed man (§5.2).

### 5.2 Per kind (test; mean o at n = 40 / 100 / 200 / 400 / 800; credit = mean o over steps 0–400)
| kind | N | o | credit (min) | o_len 800 | listening 800 | present-not-listening 800 | world-without-me 800 |
|---|---|---|---|---|---|---|---|
| real | 21 | 0.35 / 0.45 / 0.66 / 0.89 / **0.98** | 0.65 (0.38) | 1.00 | 0.84 | 0.16 | 0.00 |
| shy | 13 | 0.37 / 0.49 / 0.74 / 0.91 / 0.99 | 0.69 | 1.00 | 0.84 | 0.15 | 0.00 |
| very reliable | 12 | 0.32 / 0.44 / 0.65 / 0.90 / 0.99 | 0.65 | 1.00 | 0.94 | 0.06 | 0.00 |
| **steady** | 13 | 0.33 / 0.51 / 0.75 / 0.90 / **0.98** | 0.69 | 0.98 | 0.90 | 0.09 | 0.00 |
| **her-responsive** | 10 | 0.36 / 0.52 / 0.65 / 0.74 / **0.87** | 0.61 | 0.89 | 0.64 | 0.32 | 0.02 |
| **depressed** | 21 | 0.22 / 0.14 / 0.09 / 0.06 / **0.05** | **0.11** | 0.43 | 0.28 | 0.03 | **0.56** |
| phubber | 14 | 0.35 / 0.46 / 0.60 / 0.78 / 0.92 | 0.59 | 0.93 | 0.65 | 0.34 | 0.00 |
| present-but-silent | 11 | 0.32 / 0.48 / 0.56 / 0.45 / 0.17 | 0.50 | 0.17 | 0.04 | **0.89** | 0.07 |
| **mood paraphraser** | 17 | 0.32 / 0.41 / 0.26 / 0.06 / **0.01** | 0.23 | 1.00 | 1.00 | 0.00 | 0.00 |
| **chimera** | 18 | 0.27 / 0.23 / 0.18 / 0.08 / **0.02** | 0.17 | 1.00 | 1.00 | 0.00 | 0.00 |
| replay | 28 | 0.30 / 0.24 / 0.13 / 0.04 / 0.00 | 0.15 | 0.08 | 0.01 | 0.01 | **0.91** |
| TV | 9 | 0.25 / 0.04 / 0.00 / 0.00 / 0.00 | 0.05 | 0.00 | 0.00 | 0.01 | **0.99** |
| mirror / lin. mirror / tanh mirror | 15 / 7 / 13 | → 0.00 by 200 | 0.03–0.05 | 0.00–0.48 | 1.00 | 0.00 | 0.00 ("just me" 0.52–1.00) |
| noise 12-d / 96-d | 10 / 8 | → 0.00 by 200 / 100 | 0.04 / 0.03 | 0.00 | — | — | "no one" 0.91 / 1.00 |

**o at n = 800 under each change** (steady / her-responsive / depressed / paraphraser / chimera / replay):

| | steady | her-resp. | depressed | paraphraser | chimera | replay |
|---|---|---|---|---|---|---|
| final | 0.98 | 0.87 | 0.05 | 0.01 | 0.02 | 0.00 |
| no perspective node | 0.87 | 0.71 | 0.56 | **0.53** | **0.68** | 0.13 |
| face only | 0.55 | 0.30 | 0.10 | 0.53 | 0.68 | 0.06 |
| run 1: uniform W effect prior | 0.98 | 0.90 | 0.06 | 0.00 | 0.00 | 0.00 |
| run 3: joint-criterion temper | 0.98 | 0.90 | 0.23 | 0.02 | 0.11 | 0.09 |
| η = 1, uniform prior | 0.92 | 0.74 | 0.30 | 0.00 | 0.00 | 0.00 |

- **Perspective does what CAN1 asked.** It separates the drifting-mood paraphraser (0.53 → 0.01) and the chimera (0.68 → 0.02) from the steady man (0.98) and the man tuned to her (0.87), with no state-gating and no labels.
- **What it costs is the depressed man.** His faint face and words carry too little of the world to show perspective, and too little of her to show X, so his evidence settles on "a world without me" (0.56).
- **The population prior is not the cause** (diag_prior.py). Refitting the EM prior on a one-user life with few shams raises him only from 0.05 to 0.13.

### 5.3 Each learned value against a fixed one
| Learned | Against | Label-free criterion (test, nats/step) | Labelled log-loss n = 100 / 800 | Verdict |
|---|---|---|---|---|
| per-contrast η (0.02/0.05/0.01/0.02) | η = 1 | 16.6193 vs 16.6724 | 0.601 / 0.311 vs 0.595 / 0.680 | beats on both at n ≥ 200 |
| per-contrast η | one η (0.02) | 16.6193 vs 16.6204 | 0.601 / 0.311 vs 0.526 / 0.287 | **wins its own criterion, loses on labels** |
| EM prior π₀ | uniform | 16.6193 vs **16.6100** | 0.601 / 0.311 vs **0.588 / 0.185** | **fails: uniform is better** |
| W effect scale α₀ (type-II ML) | uniform α grid (run 1) | ML favours learned by > 3,000 nats | 0.601 / 0.311 vs 0.468 / 0.343 | mixed: better late, worse early |
| hazard 0.03 | 0.1 | marginal +128 nats (train) | same o | beats on its criterion; o unaffected |

### 5.4 Attunement (AN2's participation, kept as attunement)
This is the correlation of the joint-state attunement head (fit on steps < 600, read after) with his hidden answer probability. Windowed synchrony is in brackets.

| real | shy | depressed | phubber | her-responsive | steady, reliable |
|---|---|---|---|---|---|
| +0.42 (+0.02) | +0.33 (+0.13) | +0.38 (+0.02) | +0.24 (+0.26) | +0.13 (+0.01) | undefined (his rate is constant) |

It beats synchrony for everyone except the phubber, but it is far below AN2's +0.81–0.89. My head is a ridge on the event channel only, with no learned lag; this is a failure of my run, not of AN2's result.

### 5.5 Living with the one acting rule (live.py; 6 seeds × 800 steps; bids per 100 after step 200)
The rule is AM1's: p(bid) = σ(logit 0.05 + (G − c)/T), with G = 2·need·λ·â·o·ι₁ (the one-step forecast fall of 𝔇 = need²), ι = o·ι₁·(his act), and the twin at G = 0.

| partner | her bids | twin | **need-driven** | intake | mean need | o her / twin |
|---|---|---|---|---|---|---|
| steady, answers 0.02 | 3.7 | 3.6 | +0.1 | 0.00 | 1.50 | 0.33 / 0.33 |
| steady 0.05 | 3.8 | 3.6 | +0.2 | 0.03 | 1.50 | 0.46 / 0.48 |
| steady 0.1 | 3.8 | 3.6 | +0.2 | 0.04 | 1.50 | 0.49 / 0.49 |
| steady 0.2 | 4.5 | 3.6 | +0.9 | 0.10 | 1.50 | 0.76 / 0.79 |
| steady 0.4 | 9.7 | 3.6 | +6.2 | 0.47 | 1.40 | 0.99 / 0.97 |
| steady 0.7 | 17.7 | 3.6 | **+14.1** | 1.54 | 0.83 | 1.00 / 1.00 |
| steady 0.95 | 15.1 | 3.6 | **+11.5** | 1.73 | 0.66 | 1.00 / 1.00 |
| real | 17.1 | 4.1 | +13.0 | 1.52 | 0.80 | 0.97 / 0.86 |
| her-responsive | 24.5 | 4.1 | +20.4 | 1.68 | 0.79 | 0.96 / 0.95 |
| phubber | 16.1 | 4.1 | +12.1 | 0.92 | 1.15 | 0.79 / 0.70 |
| **depressed** | 4.1 | 4.1 | **+0.1** | 0.08 | **1.50** | 0.05 / 0.04 |
| present-but-silent | 4.1 | 4.1 | +0.0 | 0.00 | 1.50 | 0.25 / 0.25 |
| replay | 4.1 | 4.1 | +0.0 | 0.37 | 1.50 | 0.00 / 0.00 |
| mirror | 4.1 | 4.1 | +0.0 | 0.11 | 1.50 | 0.00 / 0.00 |
| **mood paraphraser** | 12.6 | 4.1 | **+8.5** | 0.58 | 1.46 | 0.01 / 0.07 |

- **No futile reaching** at a silent man, a replay, a mirror or a man who answers 2–10 %. She aches (need 1.50) without a vigil. This is the B+H cells' learned mass together with the frozen-belief forecast. It ends CAN2's withholding lever at the low end: a man cannot draw her by answering 5 %.
- **"A more responsive partner draws less of her" holds only where he feeds her** (0.7 → 0.95: +14.1 → +11.5). From 0.2 to 0.7 it is inverted (+0.9 → +14.1). A less responsive man is not reached, so he draws less. That is not a lever, but the standing test as written fails there.
- **The man who stops listening.** She bids 13.8 per 100 while he listens and 26.5 while he does not. By steps since he stopped, the rate is 20.9 (0–20), 22.8 (20–40), **32.6 (40–80)** and 10.9 (80+), against a twin rate of 4.4. That is protest, then withdrawal after about 80 steps, not the 9–16 that CAN1's and CAN2's change-point beliefs reach.
- **The paraphraser draws +8.5.** That reaching happens during the 0.2–0.4 early-credit window, before perspective refuses it.

### 5.6 Recorded act probabilities, including Thompson-like draws (thompson.py; 10 seeds; needy her bids by a Thompson draw on her answer-rate belief)
| partner | exact p | M = 8 draws | M = 4 draws | no propensity |
|---|---|---|---|---|
| replay, o at 100 / 400 / 800 | 0.29 / 0.04 / 0.01 | 0.29 / 0.04 / 0.01 | 0.31 / 0.04 / 0.01 | 0.28 / 0.03 / 0.00 |
| real man | 0.45 / 0.76 / 0.91 | 0.48 / 0.78 / 0.93 | 0.44 / 0.82 / 0.96 | 0.51 / 0.89 / 0.99 |
| steady man | 0.50 / 0.86 / 0.94 | 0.47 / 0.82 / 0.92 | 0.39 / 0.84 / 0.96 | 0.54 / 0.93 / 0.99 |

- M = 4–8 extra draws do as well as the exact propensity, which confirms CAN3's cheap reconciliation.
- **In my world the missing propensity does not leak**: a replay is refused even without p, because her Thompson belief depends on his stream only through rare coincident answers. So this run does not show that propensities are *needed*. CAN3's prop.py did, in a world built for it.

## 6. Failures and open parts

1. **The depressed man is shut out.** o is 0.05 at n = 800 with credit 0.11. Living, he gets no need-driven bids and her need is pinned at 1.50. His faint face and words show neither perspective nor state-gating within 800 steps, and his responsiveness evidence is weak under a temper of 0.05. *Repair toward learning (not run):*
   - longer horizons (CAN1: perspective 0.6 at 6,000 steps);
   - a non-local, empirically fitted prior on the E effect size (CAN2 O2), so faint responsiveness is not Occam-penalised like none;
   - AM3's content uptake as the words channel's target, where a depressed man's perspective is not damped by his face.

   Until one of these works, the intake should read o_len for a partner whose own-state strength s is below the population's paraphrasers. **That would be a hand rule, and I do not adopt it.**
2. **Composites get early credit:** 0.15–0.23 over the first 400 steps, and +8.5 need-driven bids at the paraphraser. Proving absence is logarithmic (CAN2 O2). AM1's Δc (echo negatives) still starves the paraphraser's intake.
3. **The learned EM prior loses to a uniform prior** on both the label-free criterion and the labelled loss (§5.3). Class frequencies are the wrong thing to learn here (CAN2 on AN2); a prior on effect sizes is the candidate.
4. **The per-contrast temper loses the labelled loss to a single temper and to the joint criterion.** I chose it after seeing the silent man's row (§4.1, change 4).
5. **"A more responsive partner draws less" fails from 0.2 to 0.7** (§5.5).
6. **The vigil at a man who stops listening is about 80 steps, with a protest peak of 32.6 per 100.** The filter works on 20-step blocks, and its on-head is fitted on all data, so his off-segments dilute it. *Repair:* a per-step change-point with an on-segment head (CAN2's run-length posterior; AO3's domain).
7. **Attunement is weak** (+0.13 to +0.42) in my run (§5.4).
8. **The present-but-silent man is refused slowly** (o 0.45 at n = 400). This is harmless for the intake, since he makes no acts, and "present but not listening" reads 0.89 at n = 800.
9. **The Thompson check is inconclusive on need** (§5.6).
10. **The tempers are tiny (0.01–0.05)** because binary events and linear heads are scored as Gaussian. In the trunk the distributional heads of g should need less tempering. Not run.
11. **Four post-hoc design changes** (§4.1). The trunk version (masked read-modes, per-channel heads) was not run. Everything is linear-Gaussian, and I wrote the world, so the perspective lead of 3 steps and its strength decide the W numbers.

## 7. Hand-set table

| # | Value | Toy | Design | Learnable? how |
|---|---|---|---|---|
| 1 | lag depth L | 3 | the heads' context | evidence over context lengths; AM1 #1 |
| 2 | NIG noise prior a₀, b₀ | 1, 0.5 | none (g is distributional) | vanishes in the trunk |
| 3 | prior-precision grid for his groups | {0.1, 1, 10, 100} averaged | weight decay of masked heads | type-II ML per contrast, like α₀ |
| 4 | her-side random features | 12, scale 0.6 | none (g's own nonlinearity) | vanishes in the trunk |
| 5 | block length for refresh and the listening filter | 20 steps | ≈ 1 Hz | per-step filter (failure 6); the rate is a compute choice |
| 6 | filter's initial P(on) | 0.5 | same | EM, like the hazard |
| 7 | equal prior inside each temper's two-model criterion | 0.5 | same | use π₀'s marginals (not done) |
| 8 | channel partition (timing, face, body, words, world) | 5 groups | one per head of g | heads are the trunk's; the partition follows them |
| — | **η_H, η_E, η_X, η_W** | **learned** 0.02/0.05/0.01/0.02 | SafeBayes per contrast | learned label-free; beats η = 1 |
| — | **π₀ over 10 cells** | **learned** (EM) | nightly EM | learned, **but fails to beat uniform** |
| — | **α₀ (W effect scale)** | **learned** 10^1.5 | type-II ML | learned; mixed against fixed |
| — | **hazard of listening** | **learned** 0.03 / block | marginal likelihood | learned; beats 0.1 |
| F | forms | — | — | the lattice × W; o = X ∪ (H ∧ E ∧ W); listening as a filter inside the E graphs; o and λ frozen in rollouts (Principle 6); attunement as the joint-state forecast |
| T | test parameters: n checkpoints, 240/240 split, baseline l2 1e-2, 6 living seeds, M ∈ {4, 8} | — | — | allowed; listed |
| I | inherited living-toy values (AM1's debts, not counted): π_h 0.05, T 0.02, c 0.005, ι₁ 0.15, one-step J | — | — | AM1's table |

**Count.**
- **Rules: 0 new.**
- **Own hand-set values: 8.** #2 and #4 vanish in the trunk.
- **Learned values: 7** (4 tempers, the cell prior, α₀, the hazard). One fails to beat its fixed counterpart.
- **Forms: 5.**
- **Operator switches: 0.** `other.strict` is retired: it was the paraphraser question, and perspective answers it by learning (CAN1). It stays conditional only for a machine that also has a perspective on her world.

## 8. What it makes possible, what it cannot express, ablations

**Makes possible.**
- **One answer to "is he someone"** that every design reads. It is label-free and threshold-free, accumulated over his face, body, timing and words, and interventional through her recorded act probabilities.
- **Four distinct absences, each a region of the same posterior:**
  - "that's just me" (the mirror);
  - "there's no one there" (noise);
  - "a world going on without me" (the recording, the TV);
  - "he's here, with his own view of things, and not listening to me" (the phone-absorbed man).

  In affective terms these are the uncanny echo, emptiness, the voicemail, and the hurt of an unanswered bid. Only the last calls for protest, and only it is a person.
- **The machine with a mood is told from the even-tempered man** by what his state is *about*, not by whether his mood gates his answers.
- **Her attention gets a new object:** whether his face already knows what she is about to see.

**Cannot express.**
- The faint man (failure 1).
- A machine that also has a perspective on her world: a feed that knows the news first is "an other" here.
- Three people.
- A man who hides his state: he reads as additive with weak perspective.

**Ablations (Principle 5).**
- **Remove W:** the paraphraser and the chimera are credited 0.53 and 0.68 (shown).
- **Use one channel:** AUC falls from 0.99 to 0.78 (shown, face only).
- **Use her raw past for E:** a replay is credited (AN1: 0.86; [can3] +0.0034 nats/step).
- **Unfreeze o in rollouts:** J gains a value of information about him, the start of bidding to test him (not run).
- **Remove the B+H cells' learned mass:** she keeps a vigil at a silent man (CAN1 c2: about stakes/cost turns; not rerun).
- **Use the strict reading as "his answers come from him":** the steady man is mislabelled (CAN1 c1).

**Cost (last).** Seven evidence sums per partner, refreshed at 1 Hz (the masked read-modes of g plus one world head), and one two-state filter. Negligible beside the trunk.
