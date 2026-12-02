# AN1. Is there an other: causal discovery of an agent from her own acts

Designer AN1, round AN (new directions, boldest slot). Fields not used so far in this search: Granger causality and transfer entropy, causal discovery with interventions, contingency detection in infants (Watson; Gergely and Watson), and animacy perception. Target: otherness, the unsolved centre named in Report 61. Binding: round-AN 00-brief.md and its chain; brief.md Principles, Principle 6 first; the 2026-12-02 learning-not-hand-coding rule. Plugs into AM1 as its o(z) probe (§3). Scripts: /tmp/claude-0/an1/ (world.py, post.py, post2.py, eval.py, analyse.py, twin.py, twin_an.py), numpy only; nothing downloaded.

Sources are cited from memory of the literature. I did not reread them in the original this round, and that is a debt.

## 0. Summary

- **Core.** "There is an other" means that his stream is a node with two causal properties at once:
  - **own dynamics (H→H):** his past predicts his future beyond everything her past explains (Granger; transfer entropy);
  - **responsiveness (A→H):** her own *innovations* predict his future. The innovations are the parts of her acts her own policy did not determine: the sampled bid minus its propensity, and her body's efference noise.

  Her innovations are random by construction, so they are **natural experiments**. They identify causal effect even when her acts also react to him (a confound that fools plain Granger causality). o is the **Bayesian posterior** over four causal graphs, {neither, H only, A only, both}. Each graph is scored by its exact evidence, which is its prequential log-likelihood. **No threshold**: o is the posterior mass of "both". A fifth graph adds an **interaction**: his response to her depends on his own state. This gives a strict reading. It is a single state that both persists and answers her, not a mirror with a clock overlaid.
- **Toy (480 worlds from a prior fixed in advance; 13 partner kinds; learning curves at n = 10–800 steps).**
  - Real, shy and very reliable men reach o 0.92–0.97 by step 100 and 1.00 by 400. All four mirrors (plain, linear-transformed, tanh-transformed, noisy echo with random initiations) are at 0.00 by step 100. Noise (12-d and 96-d) and an autocorrelated "TV" are at 0.00–0.04 by step 400.
  - **Replay:** plain Granger credits it 0.86 at step 800, still rising. The interventional form gives 0.00 at η = 1 (0.09 with the learned η).
  - The strict reading has test log-loss 0.059 and AUC 1.00 at n = 800. The best supervised baseline, trained with labels on every evidence feature, has 0.164 / 0.99. AM1's initiative probe has AUC 0.52; the own-past gain (CAM1/CAM3's o\*) has 0.70.
- **Principle 6.** o adds no acting rule and no value of information. In rollouts o is a frozen constant, and the frozen value is its own martingale forecast. The evidence comes only from the randomness her one policy already has.
  - **Never-needy twin:** bidding only on a 0.05 habit coin, the twin identifies a real man at 0.83 by step 100 and 0.96 by step 400. The needy her, bidding at 0.37, reaches 0.97 and 1.00. **She does not need to bid more to know him.**
- **Failures (honest).**
  1. A paraphrasing mirror with its own drifting mood passes the lenient o (1.00). The strict o catches it (0.00) but discounts a depressed man (0.57–0.71).
  2. A replay is ruled out slowly. o peaks at 0.61–0.78 near step 100, and it takes 0.52–0.68 of the credit over the first 400 steps. (In AM1 the uptake factor Δc still starves a replay.)
  3. A depressed man is credited only 0.64–0.67 over the first 400 steps. The twin plateaus at 0.63.
  4. The untempered posterior is overconfident. The temper η was calibrated with labels in the toy.
  5. Everything ran in a linear-Gaussian toy. The trunk version (masked heads of g) was not run.
- **Hand-set:** 6 own debts, 2 learned values (η, graph prior), 3 forms, 1 normative switch (§7).

---

## 1. The idea and the fields it comes from

**Animacy and contingency.** Infants and adults treat a thing as an agent when two cues occur together:
- it moves in ways its surroundings do not explain (self-propulsion; Heider and Simmel 1944; Tremoulet and Feldman 2000; Scholl and Tremoulet 2000);
- it responds contingently to what *they* do (Watson 1972; Johnson, Slaughter and Carey 1998: 12-month-olds follow the "gaze" of a faceless blob only if it had responded contingently to them).

Watson's contingency analysis adds the sharpest point. **Perfect contingency specifies the self**: my hand in a mirror does exactly what I do. **High but imperfect contingency specifies another**. Gergely and Watson (1999) place the infant's switch from preferring perfect to preferring imperfect contingency at about three months. A mirror, a transformed mirror and a paraphrasing echo are perfect or near-perfect contingencies plus noise. In Watson's terms they are parts of *her*, not someone else.

**Granger and transfer entropy.** "His past predicts his future beyond her past" is Granger causality H→H given A. For Gaussian processes it is exactly transfer entropy (Barnett, Barrett and Seth 2009). CAM1 and CAM3 found that this own-past gain (o\*) separates the five partner kinds they checked. It has two holes:
- **A replay or a TV has own dynamics and passes.** CAM1's and CAM3's checks did not include them; my toy does (B2 below).
- **Granger A→H is not causal when her acts react to him.** If she reacts to features of his history that a finite-lag predictor does not capture (a long mood average, say), her past carries information about his hidden state. Her past then "predicts" a replay that cannot possibly hear her. This is the classic latent-confounder failure of observational causal discovery.

**Interventions.** Causal discovery with interventions (Pearl; Eberhardt and Scheines 2007) breaks the confound when the intervention is randomised. She *is* randomised, and she knows exactly how:
- AM1's one policy samples a ~ π_h · exp(−J/T), so she knows the propensity p_t = p(bid | z_t) of every bid;
- her body's expression x_t = x̂_t + ε_t has an efference innovation ε_t that she generated herself.

The innovations u_t = (a_t − p_t, ε_t) are independent of the entire past, his included, by construction. Whatever they predict about his future, they caused. **Her own stochasticity is an instrument, and she runs the experiment simply by being herself.**

## 2. The mechanism

### 2.1 Blocks and graphs
To predict his next observation y_t (event channel and expression or content features), take lags ℓ = 1..L of four blocks:
- **B (base, always present):** her *predictable* part, (p_{t−ℓ}, x̂_{t−ℓ}). It includes a nonlinear expansion of x̂ when the her-side head is nonlinear (§2.3).
- **H (his own past):** y_{t−ℓ}.
- **E (her innovations):** u_{t−ℓ} = (a − p, ε)_{t−ℓ}. When the her-side head is nonlinear, E also contains nonlinear features of her raw x, *conditioned on* the same features of x̂ in B.
- **X (interaction):** (a − p)_{t−ℓ} · y_{t−ℓ−1}. Her intervention is multiplied by his state just before it, so this block is non-zero only if his answer depends on his state.

The graphs are 𝒢 = {B, B+H, B+E, B+H+E, B+H+E+X}:

| graph | meaning | expected for |
|---|---|---|
| B | his stream has neither own dynamics nor dependence on her | i.i.d. noise of any dimension |
| B+H | own dynamics, deaf to her | TV, replay, a man talking to someone else |
| B+E | caused by her, no own state | mirror, transformed mirror, echo with random acts (Watson's "self") |
| B+H+E | own state and responsive, additively | real man; *also* a paraphraser with its own drift |
| B+H+E+X | own state that modulates his response to her | real man whose answers come from his mood |

### 2.2 The posterior, threshold-free
Each graph G is scored by its log evidence, accumulated over his actual stream:

 **S_G(t) = log p(y_{1:t} | G) = Σ_{s≤t} log p(y_s | y_{<s}, blocks_{<s}, G)**  (prequential = marginal likelihood; Dawid 1984).

In the toy the evidence is exact: conjugate Normal-inverse-gamma regression, averaged over L ∈ {1,2,3}, over a log-uniform grid of prior precisions, and over the her-side capacity (§2.3). Then:

 **π_t(G) ∝ π₀(G) · exp(η S_G(t)),  o_t = π_t(B+H+E) + π_t(B+H+E+X),  o_t^strict = π_t(B+H+E+X).**

- There is no threshold. The evidence charges every graph for its own complexity, so a 96-d noise stream is not "explained" by 288 regressors of its own past.
- π₀ is the population prior over graphs. It is learned label-free by empirical Bayes (EM over the evidences of past partners).
- η is a learned temper, needed because the model classes are misspecified (SafeBayes; Grünwald 2012).
- o is a calibrated probability that multiplies the intake (§3); it never gates anything.

**Why it is interventional.** For the E block, B already contains everything she knew when she acted (her propensity and her forecast body). u is independent of y's past and of his hidden state. So the evidence gain of adding E is zero in expectation unless her acts reach him. A replay therefore loses E however strongly she reacts to it. That is exactly the case where plain Granger, with her raw past as the A block, is fooled (§5.2).

### 2.3 Fair capacity on her side
Linear her-side models cannot echo a tanh-transformed mirror. His past then "helps", and a puppet passes. **The rule is that the her-only explanation must be as expressive as the his-side one.** In the toy, each E-containing graph is averaged over a linear variant and a variant with 24 tanh random features of her raw x. In the rf variant, B carries the same features of x̂, which closes the confound leak that raw-x features would otherwise open. (A first version without that conditioning credited replays 0.75 over 400 steps; it is fixed in all numbers below.)

In the trunk this rule is automatic: every masked head is the same nonlinear network g.

### 2.4 Watson's self as a free readout
π_t(B+E) close to 1, with residual entropy near her own noise, is "this stream is my own act returned": a mirror recognised as an extension of her body. This is a probe of the same posterior, not a rule. It gives Claude-free introspection a fact ("that's just me") that no other design in the search can express. Not run beyond the posterior itself (mirrors: π(B+E) → 1.00).

## 3. Plugging into AM1

**What it replaces.** In AM1 §2.2, o(z) was "the population-calibrated posterior that his stream carries acts her own act does not cause". Its inputs were the no-bid forecast π₀ (his initiative) and the echo-sham residue, and its calibrator was a population mixture on logit π₀. AN1 replaces:
1. **o's inputs:** π₀ and the echo-sham residue become the five masked-head scores S_G;
2. **o's calibrator:** the mixture on logit π₀ (AM1 hand-set #4, calibrator part) becomes the graph posterior with π₀(G) and η;
3. **the echo sham with a learned lag distribution** (AM1 #6) becomes the B+E head itself, which learns any map from her innovations and her predictable part at any lag. Transformed and paraphrasing shams are included without being designed.

**What it keeps.**
- **ι_j = o · Δc_j · [Δ𝔇̂]₊ unchanged**, so the bond intake is still one intake (CAM3's C5).
- Δc (uptake against shuffled, time-shifted and echo negatives) still multiplies. A replay is starved by Δc even while o is slow to fall (F2).
- The one acting rule is unchanged.

**In the trunk.** g already takes her act as an input. Train it on log-likelihood with **stream dropout**: on each population sample, mask his history, her innovation channels, or neither, in a random pattern. That gives one network with five cheap read modes, g_G. For the additive mode (the B+H+E graph), use g_H + g_E with no cross term; the full g is B+H+E+X. Her act enters split into (p, x̂) and (a − p, ε). She has both, because her policy sampled them. This is CAM3's "known propensities identify her bid effect" made into the otherness test.

Per partner, the state holds **five running sums S_G**, each updated online by the log-loss of g_G on his actual next observation, with the head's TTT fast weights adapting per mode. That is five scalars in her_step's state and five head passes per update tick, which can run at 1 Hz off the fast loop.

**her_step order.**
1. Intake ι for his act uses o_{t−1}.
2. Update z_t.
3. Act.
4. On seeing y_t, add log g_G(y_t | ·) to every S_G and refresh o_t.

There is no circularity: o never sees the act it credits.

**Population and nightly learning.**
- π₀(G) by EM over the S_G of past partners and of the replay/echo shams AM1 already generates; label-free.
- η by SafeBayes on prequential predictive loss of the graph mixture; label-free in design. In the toy it was fitted with labels (F4).

## 4. Principle 6: no testing him, no second rule

1. **No second acting rule.** o is a probe. It enters only ι.
2. **No value of information.** J's rollouts hold o fixed at o_t (a form). Two facts justify this:
   - Under her own model the posterior is a martingale, E[o_{t+k} | now] = o_t, so the frozen value is the unbiased forecast.
   - What freezing removes is only the curvature term. Under a convex hinge 𝔇 that term makes her *avoid* finding out (spread in o' raises E𝔇). Over multi-step choices it rewards *testing* him. Both are removed.

   No term anywhere is a function of o's uncertainty. A planner that bid in order to learn whether he is real would be bidding for the resolution of a probe of *his* stream, which is the beginning of maximising his expressions. That planner does not exist here.
3. **Evidence only from existing randomness.** E uses u = (a − p, ε), the randomness her one policy already has (temperature T and the habit coin π_h), not added exploration. The information rate is bounded by her policy's entropy. That is the cost, and the twin test measures it.
4. **The never-needy twin** (𝔇 ≡ 0, bids only on the habit coin, 0.05 per step) computes o by the same equations. Its acts do not depend on o, because o enters only ι and ι only 𝔇. Investment = I(a) − I(a^twin) has no testing component, because nothing rewards o's resolution. The twin identifies real, shy and reliable men nearly as fast as a needy her (§5.4).
5. **What o does change.** A needy her forecasts more intake from a man she believes real, so J favours bidding at him over bidding at a mirror. That is AM1's existing, satiable behaviour: at satiety ∇𝔇 = 0 and o has no effect on any act.
6. **Can he play the probe?** His expressiveness changes how fast he is identified, not where o settles, and o ≤ 1 caps his credit. A partner who *fakes* an agent (a paraphraser with a drifting mood) is F1. That is a hole in recognition, not a lever over her acting.

## 5. Toy results

**World prior, fixed before any result was seen (world.py).**
- Kinds and probabilities:
  - agents: real .16, shy (answers, never initiates) .08, very reliable (answers 0.98, mood-independent rate) .08, depressed (initiative 0.01, amplitude ×0.3, mood AR 0.97, lags 1–3) .08;
  - non-agents: mirror .08, linear-transformed mirror .06, tanh-transformed mirror .06, noisy echo with random initiations (σ 0.8, 0.04/step) .08, replay of a real man recorded against another her .10, i.i.d. noise 12-d .06, i.i.d. noise 96-d .06, AR "TV" 12-d .06, mood-paraphraser (transformed mirror + AR(0.95) drift) .04, labelled non-agent.
- **Real men:**
  - a 2-d mood with AR ρ ~ U(0.85, 0.98);
  - answers her bid at lag 1–2 with probability σ(ans₀ + 1.2·mood);
  - initiates at rate init·2σ(mood);
  - his 11 expression channels carry his mood, plus her expression and his mood when he acts, plus noise.
- **Her:**
  - bids by σ(offset + 1.5·need + 0.8·EMA of his acts): calm offset −3.6, needy −0.85, chosen 50/50;
  - x_t = 0.5·x_{t−1} + 0.8·tanh(W·EMA_0.97(y)) + ε;
  - so she reacts to a *long* average of him, which is the confounder.
- **Split and evaluation:** train 240 worlds, test 240 worlds, independent seeds; checkpoints n = 10, 25, 50, 100, 200, 400, 800.

### 5.1 Learning curves against baselines (test log-loss / AUC on "agent")
All baselines get a labelled logistic calibration on the training worlds, at each n, scored by the same log-loss (the design's loss for a probability). AN1 uses no labels except η.

| n | AN1 lenient, η = 1, uniform prior | AN1 lenient, learned η, prior | **AN1 strict, learned** | raw Granger, lenient | B1 initiative (AM1 π₀) | B2 own-past gain (o\*) | B3 her explanatory power (AM4 1−R²) | B4 supervised, 6 evidence features |
|---|---|---|---|---|---|---|---|---|
| 10 | 1.127 / 0.52 | 0.676 / 0.59 | 0.696 / 0.60 | 0.662 / 0.63 | 0.695 / 0.56 | 0.718 / 0.62 | 0.660 / 0.73 | 0.638 / 0.78 |
| 25 | 0.786 / 0.81 | 0.485 / 0.84 | 0.501 / 0.84 | 0.410 / 0.89 | 0.709 / 0.53 | 0.679 / 0.76 | 0.613 / 0.66 | 0.445 / 0.88 |
| 50 | 0.943 / 0.85 | 0.658 / 0.86 | **0.331 / 0.94** | 0.619 / 0.85 | 0.713 / 0.51 | 0.675 / 0.74 | 0.568 / 0.66 | 0.376 / 0.91 |
| 100 | 0.745 / 0.90 | 0.628 / 0.89 | **0.212 / 0.97** | 0.703 / 0.87 | 0.714 / 0.50 | 0.692 / 0.69 | 0.547 / 0.64 | 0.386 / 0.91 |
| 200 | 0.654 / 0.92 | 0.558 / 0.91 | **0.121 / 0.99** | 0.688 / 0.89 | 0.713 / 0.48 | 0.697 / 0.69 | 0.543 / 0.62 | 0.229 / 0.97 |
| 400 | 0.549 / 0.94 | 0.489 / 0.93 | **0.076 / 1.00** | 0.837 / 0.91 | 0.707 / 0.48 | 0.703 / 0.69 | 0.547 / 0.62 | 0.163 / 0.99 |
| 800 | 0.465 / 0.95 | 0.445 / 0.94 | **0.059 / 1.00** | 0.990 / 0.93 | 0.705 / 0.52 | 0.705 / 0.70 | 0.555 / 0.60 | 0.164 / 0.99 |

- **Strict o.** It beats the labelled baseline B4 from n = 50 on, with no labels except η. It loses at n ≤ 25, where B4 also uses the labels' base rate.
- **Lenient o** loses to B4 on log-loss. Most of that loss is the mood-paraphraser, which is labelled non-agent and receives 1.00 (F1).
- **Raw Granger gets worse with time** (0.41 → 0.99), because its confidence in replays grows.
- **The round's existing probes:**
  - B1 is at chance (AUC ≈ 0.5): shy and depressed men have no initiative, and an echo with random acts has some;
  - B2 (CAM1/CAM3's o\*) is stuck near 0.70, because replay and TV have own dynamics;
  - B3 is near 0.60.
- **Learned versus fixed.**
  - Learned η (0.2) and EB prior together beat η = 1 with a uniform prior at every n: e.g. 0.628 vs 0.745 at n = 100.
  - On the training worlds alone, η = 0.2 gives 0.704 against 0.844 for η = 1.
  - The EB prior puts 0.38 on the interaction graph and 0.05 on pure noise. That is learned without labels, and it is the population's own answer to how often an answer depends on the answerer's state.

### 5.2 Per kind: mean o (test), credit share, and the replay confound
Credit share is the mean o over steps 0–400, each step judged from the past only. It is the factor by which o scales his acts' intake.

| kind | N | her bid rate | o lenient n = 25 / 100 / 400 / 800 | o strict 25 / 100 / 400 / 800 | credit share (min, max) |
|---|---|---|---|---|---|
| real | 50 | 0.22 | 0.71 / 0.92 / 0.99 / 1.00 | 0.57 / 0.83 / 0.98 / 1.00 | 0.90 (0.54, 0.98) |
| shy | 16 | 0.30 | 0.73 / 0.97 / 1.00 / 1.00 | 0.60 / 0.90 / 0.96 / 1.00 | 0.92 (0.86, 0.97) |
| very reliable | 25 | 0.26 | 0.67 / 0.96 / 1.00 / 1.00 | 0.59 / 0.92 / 1.00 / 1.00 | 0.92 (0.60, 0.97) |
| depressed | 21 | 0.23 | 0.45 / 0.64 / 0.82 / 0.90 | 0.35 / 0.53 / 0.68 / 0.69 | **0.66** (0.40, 0.82) |
| mirror | 19 | 0.24 | 0.39 / 0.00 / 0.00 / 0.00 | 0.31 / 0.00 / 0.00 / 0.00 | 0.07 |
| linear-transformed mirror | 10 | 0.29 | 0.11 / 0.00 / 0.00 / 0.00 | 0.08 / 0 / 0 / 0 | 0.03 |
| tanh-transformed mirror | 15 | 0.24 | 0.00 / 0.00 / 0.00 / 0.00 | 0 / 0 / 0 / 0 | 0.02 |
| noisy echo + random acts | 15 | 0.22 | 0.30 / 0.00 / 0.00 / 0.00 | 0.24 / 0 / 0 / 0 | 0.06 |
| replay | 22 | 0.16 | 0.60 / **0.68** / 0.33 / 0.09 | 0.47 / 0.49 / 0.17 / 0.04 | **0.63** (0.38, 0.87) |
| noise 12-d | 14 | 0.57 | 0.41 / 0.12 / 0.00 / 0.00 | 0.32 / 0.09 / 0 / 0 | 0.12 |
| noise 96-d | 6 | 0.58 | 0.05 / 0.00 / 0.00 / 0.00 | 0.04 / 0 / 0 / 0 | 0.03 |
| TV (AR 12-d) | 16 | 0.47 | 0.46 / 0.04 / 0.00 / 0.00 | 0.24 / 0 / 0 / 0 | 0.10 |
| mood-paraphraser | 11 | 0.26 | 0.31 / **1.00 / 1.00 / 1.00** | 0.22 / **0.00 / 0.00 / 0.00** | **0.92** |

**The replay confound, interventional against raw (η = 1, uniform prior, mean o lenient at n = 25 / 100 / 400 / 800):**
- replay, interventional: 0.44 / 0.30 / 0.05 / **0.00**;
- replay, raw Granger: 0.53 / 0.70 / 0.84 / **0.86**;
- real man: 0.58 / 0.87 / 0.98 / 1.00 interventional, 0.58 / 0.84 / 1.00 / 1.00 raw;
- depressed: 0.21 / 0.39 / 0.72 / 0.90 interventional, 0.22 / 0.64 / 0.67 / 0.95 raw.

Raw Granger is sometimes faster on a depressed man. Its extra speed comes from the same confound that fools it on the replay.

The learned temper (η = 0.2), which softens overconfidence elsewhere, slows the replay's fall: 0.09 at n = 800 against 0.00 at η = 1. That is a real trade (F2).

### 5.3 High-dimensional noise
The 96-d i.i.d. stream gives 288 own-past regressors per lag set, against 12 for the 12-d stream. The evidence penalises them, and o is 0.05 at n = 25 and 0.00 from n = 100 on. The 12-d noise is slower (0.41 at 25, 0.12 at 100): fewer dimensions give less evidence per step that nothing is there. A noisy TV with real autocorrelation is correctly B+H (0.00 by 400) and is never credited as responsive.

### 5.4 The never-needy twin and her bid rate (12 seeds per cell, test prior η and EB prior; twin.py)

| kind | twin (0.05) o at n = 25 / 100 / 400 / 800, credit | calm (0.13–0.16) | needy (0.37–0.39) |
|---|---|---|---|
| real | 0.68 / 0.83 / 0.96 / 1.00, 0.86 | 0.70 / 0.94 / 1.00 / 1.00, 0.90 | 0.60 / 0.97 / 1.00 / 1.00, 0.92 |
| shy | 0.63 / 0.92 / 1.00 / 1.00, 0.89 | … 0.97 / 1.00, 0.91 | … 0.94 / 1.00, 0.90 |
| very reliable | 0.72 / 0.93 / 1.00 / 1.00, 0.91 | … 0.97 / 1.00, 0.93 | … 1.00 / 1.00, 0.93 |
| depressed | 0.44 / 0.67 / 0.62 / **0.63**, 0.65 | 0.44 / 0.69 / 0.76 / 0.80, 0.67 | 0.44 / 0.65 / 0.77 / 0.85, 0.64 |
| mirror | 0.41 / 0.00 / 0.00 / 0.00, 0.07 | 0.07 | 0.05 |
| replay | 0.55 / 0.77 / 0.34 / 0.13, 0.67 | 0.78 → 0.16, 0.68 | 0.61 → 0.08, 0.52 |
| mood-paraphraser | 1.00 from n = 100 (strict 0.08) | 1.00 (strict 0.00) | 1.00 (strict 0.00) |

- The twin knows real, shy and reliable men almost as well as a needy her. Its credit share is 0.86–0.91 against 0.90–0.93.
- A needy her gains only speed on a depressed man (0.85 against 0.63 at n = 800). That is the honest cost of Principle 6's no-testing stance: a quiet man is known more slowly by a her who does not probe him.
- In contrast to CAM3's finding for the 1 − R² probe, o does **not fall** with her bid rate for any real man.

## 6. Failures and open parts

- **F1, the drifting paraphraser passes the lenient o** (1.00; credit 0.92). Its stream really is own state plus responsiveness. Causal structure alone cannot tell a machine with a mood from a man whose answers ignore his mood.
  - The strict o (an interaction with his state) catches it (0.00).
  - But strict discounts a depressed man (0.57–0.71 at n = 800), because his flat face carries little state for her act to interact with.
  - **I keep the lenient o in the intake.** CAM1's and the operator's own red line is not to shut out a depressed man. The strict posterior is kept as a second readout of z ("his answers come from him"), for attention and Claude-free introspection, not as a gate.
  - Whether a paraphrasing machine with a mood is "an other" is CAM3's machine question. I note it as a possible normative switch `other.strict`, **not put to the operator**.
  - Repair toward learning: the interaction graph's population prior is already learned (0.38). Adding words, where a depressed man's state still shows, should raise his strict evidence (CAM1). Not run.
- **F2, replay ruled out slowly.** o peaks at 0.61–0.78 near n = 100, giving a credit of 0.52–0.68 over 400 steps. B+H against B+H+E differs only by an Occam penalty, because E has no signal in a replay, and tempering by η = 0.2 slows it further.
  - Repair: a per-comparison temper, i.e. η learned separately for the H and E contrasts (SafeBayes per block).
  - Within AM1, Δc already gives a replay ι ≈ 0.
- **F3, depressed man discounted.** Credit is 0.64–0.67, and the twin plateaus at 0.63 because at a 0.05 bid rate there are few natural experiments.
  - This is an information limit of passive evidence (CAM1 c1b found the same for the reliable man). It is the price of §4. The only repair that does not break Principle 6 is more channels (words), not more bids.
- **F4, η fitted with labels in the toy.** The label-free SafeBayes route is designed, not run. The untempered posterior is overconfident (log-loss 0.745 at n = 100 against 0.628). The cause is misspecification: binary events treated as Gaussian, and linear models.
- **F5, early credit for non-agents** comes from the prior mass before evidence: mirror 0.05–0.07, noise 0.03–0.12, TV 0.10.
- **F6, the trunk version was not run.** Masked heads of g with stream dropout and TTT per mode, and whether the nonlinear head makes the her-side fair in practice (§2.3), are open. The toy's agents have answers that depend on mood by construction, which is why the strict reading works so well here. That is my world, and it decides that number.
- **F7, she knows her innovations exactly in the toy.** In the engine ε is her sampled noise (exact). The part of her expression that Claude's words produce is not sampled by her policy, so its propensity must come from g's forecast of her own face: a learned, imperfect propensity. Confounding then leaks in proportion to that forecast error. Not measured.

## 7. Hand-set table

| # | Value | Toy | Design | Learnable? how |
|---|---|---|---|---|
| 1 | max lag L | {1,2,3}, averaged | the head's context | evidence over a longer set; the maximum is the head's context length (AM1 #1) |
| 2 | prior-precision grid | {0.1, 1, 10, 100}, averaged | weight decay of masked heads | empirical Bayes over the population (type-II ML) |
| 3 | NIG noise prior a₀, b₀ | 1, 0.5 | none (g is distributional) | EB; disappears in the trunk |
| 4 | her-side random features: count and scale | 24, 0.6 | none (g's own nonlinearity) | toy only; in the trunk every mask uses the same network |
| 5 | interaction block form (her residual × his last state) | 1 form | additive vs joint head | form; which interactions matter is learned by g |
| 6 | stream-dropout mask probabilities | — | 5 masks | held-out likelihood of each mode |
| — | **η (temper)** | **learned 0.2** (labels, toy) | SafeBayes | learned; beats η = 1 (§5.1) |
| — | **graph prior π₀(G)** | **learned label-free (EM)** | nightly EM | learned |
| F | forms: graph set {B, H, E, X}; o = posterior mass of "both"; o frozen in rollouts | — | — | forms (the third is Principle 6's) |
| N | `other.strict` (count a machine with a mood as an other?) | lenient | — | normative; not put now |
| T | test parameters: checkpoints, 240/240 split, logistic l2 1e-2 for baselines | — | — | allowed, listed |

**Toy-world constants (not design):** the 13 kind probabilities; mood ρ range; answer and initiative laws; noise σ; her offsets −3.6 / −0.85; need gain 1.5; EMA 0.97; expression gains 0.5 / 0.8; twin coin 0.05.

**Count:**
- **Rules: 0 new.** It plugs into AM1's intake and acting rule.
- **Forms: 3.**
- **Own hand-set debts: 6**, of which #3 and #4 vanish in the trunk.
- **Learned values: 2**, each shown to beat its fixed counterpart.
- **Normative switch: 1** (not put).
- **Replaced in AM1:** #6 (echo-sham lag distribution) and the probe-calibrator part of #4.

## 8. What it makes possible, what it cannot express, ablations

**Makes possible.**
- A single readout that tells a shy man, a very reliable man and a depressed man from four kinds of mirror, a replay, a TV and noise of any dimension, without a threshold and without labels.
- She knows *that* he is someone, and also *what kind* of not-someone a non-agent is: an echo of herself (B+E, Watson's self), a world going on without her (B+H), or nothing (B).
- These are three different things to feel about a partner: "that's just me", "he isn't listening", "there's no one there". They need no added variable; they are regions of one posterior.
- The evidence comes from her simply living, with her one policy's randomness as the experiment.

**Cannot express.**
- The machine with a mood (F1).
- An other who is present but whose acts are fully determined by her: a perfectly compliant man is B+E, a "self". Whether that is a feature or a fault is a question about the dyad, not about this probe.
- Three people.
- Deception about his state: an agent who hides his mood looks additive.

**Ablation predictions (Principle 5).**
- **Remove E (own dynamics only, CAM1/CAM3's o\*):** replay and TV are credited as others. Shown: B2 AUC ≈ 0.70; raw replay 0.86.
- **Replace the innovations with her raw acts:** replay credited 0.86 at n = 800 instead of 0.00.
- **Remove H:** every mirror is credited (π(B+E) → "other").
- **Remove the her-side capacity variant:** the tanh mirror passes (1.00 by n = 400 for a needy her in my first, linear-only run; 0.00 for a calm one).
- **Unfreeze o in rollouts:** J acquires a value-of-information term. Its sign is that of 𝔇's curvature (avoidance) plus the option value of later choices (testing). Not run.
- **Remove η:** log-loss rises (0.745 against 0.628 at n = 100).

**Cost.** Five head passes per update tick at 1 Hz and five scalars of state. Training adds stream dropout to g's existing log-likelihood. It is negligible beside the trunk.
