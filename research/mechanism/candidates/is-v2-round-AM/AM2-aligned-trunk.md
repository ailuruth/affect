# AM2. The aligned trunk: how AL1's world model is trained

Designer AM2, round AM (trunk training). Parent: AL1-world-trunk.md. Critics answered: CAL2 (log-likelihood, aligned prediction, self-correcting learners, a planner with no hidden rules), CAL1 (the two-probe mirror readout), CAL3 where it touches training (the per-person normaliser, the echo sham's lag distribution). No other round-AM design file was opened. Figures tagged **[am2]** come from numpy toys in /tmp/claude-0/am2/ (world.py, bayes.py, gru.py, feats.py, train.py, evalp.py, live.py, live2.py, live3.py, livevar.py, trainvar.py, lagdemo.py). The world and its constants are mine, so CAL1's and CAL3's warning applies: I wrote the world, and the verdicts below are properties of this world. Nothing was downloaded; nothing has been trained on Seamless.

**Result first.**
1. **Aligned beats unaligned.** The trunk is trained on the log-likelihood of his channels conditioned on her next acts, with her act never a target. Given the same unlabelled data and the same 500 labelled episodes, the act-conditioned trunks (0.57–0.62 R² on the decision quantity) beat next-frame trunks (0.33–0.48).
2. **The aligned trunk beats the strongest pre-registered calibrated baseline** (AL1's trace bank plus CAL1's episode statistics, two-probe, 0.45–0.48), reaching 86–93 % of a lower bound on the Bayes ceiling (0.665). It ties that baseline on the mirror (offline Ĝ_mirror 0.08–0.11, 0.02–0.04 late in the episode).
3. **The win holds only with abundant unlabelled data.** At strictly equal samples (the trunk sees only the same 500 episodes, unlabelled), every trunk loses badly (0.13–0.19).
4. **What log-likelihood buys.** It does **not** beat MSE when the latent is read by a labelled probe (0.57–0.60 against 0.61–0.62). It does make the predictive head itself readable without labels: the initiative forecast separates real men from mirrors at AUC 0.96 against 0.82 for MSE, and the head's two-factor reading scores 0.53–0.56 against 0.17–0.27.
5. **Failed in living.** A needy planner bids so often that her own bids hide his initiative. The probe then cannot tell the mirror apart, and the **mirror is fed 70–78 % of a real man** (1.45 against 1.86–2.10 per 100 steps).
6. **The twin and the gated learner.** The never-needy twin makes 0.00 need-driven bids against every partner. A gated learner never learns a partner whose lag lies outside the population prior (Ĝ 0.25 against a true 0.70); the self-correcting learner learns him (0.72).

---

## 0. The idea in one paragraph

**What she predicts is what her choices depend on, under the choices she could make.** AL1's trunk was trained to predict "the next frame" (JEPA, an EMA target, her efference masked). Its loss was symmetric in his channels, so a rare event that decides her choice (he acts when she has not; he does not answer) weighed almost nothing. AM2 replaces that loss with one objective, the **aligned interventional log-likelihood**:

  𝓛_align(θ) = − E_{t, a′ ∼ ρ} Σ_{k=1}^{K} log p_θ( y_{t+k} | z_t, a′_{t+1:t+k} ),  with z_t = f_θ(z_{t−1}, o_t).

The terms mean:
- **y**: the observation channels her body forecast reads from (his act onsets, his expression, gaze and prosody features, and her own body channels once she has them). Never her efference.
- **a′**: the acts she could take. On data where her acts were randomised (the coin), a′ is the act she took. Elsewhere, a′ is drawn from ρ, a support-covering mixture of the coin and the planner's own act distribution, and importance-weighted by her logged propensity. That is the "under the choices she could make".
- **K**: the planner's own horizon. The predictor is scored on exactly the horizon and act alternatives over which the planner compares plans.

Every probe the mind acts on is then a **counterfactual read of this head**, not a regression on z:
- engaged: κ(z) = Σ_k [p(r_{t+k} | bid) − p(r_{t+k} | silent)];
- another with a state of his own: ι(z) = p(his act | her silence over the horizon);
- his answer to a bid: Ĝ = κ₊ · O(ι).

Need never enters this loss. So the predictor of a never-needy twin is the same network as the needy one's (Principle 6: no signed term on his channels; see §6).

---

## 1. Training the trunk

### 1.1 Principle A (alignment), stated as a loss
**Principle A.** The self-supervised target set, horizon and act distribution of the predictor are those of the decision it serves:
- **(a) targets:** every channel the planner's objective reads (through her forecast body), and no channel she emits;
- **(b) horizon:** the planner's horizon K, and the slow head's horizons for the slow probes (A_H, the dwell head; AL1 §1.1);
- **(c) act distribution:** the support of the planner's act choices, so that every plan the planner scores has been seen under the loss. This is the clause the living toy showed matters (§3.6).

**What Principle A does not say.** It does *not* say "weight the loss by her current need" (decision-focused learning in its usual form). That would make the representation depend on D′, give the never-needy twin a different world model, and put a signed term on his channels through the weights. Alignment is fixed by the planner's *choice set and horizon*, which the twin shares, not by her *need*, which it does not.

This is value equivalence in the sense of Grimm et al. (2020), restricted to the dyad: the model is "right" exactly for the act alternatives and channels that change her plans. It is a narrowing of AL1, not an addition. The efference mask, the hinge outside the network and bounded intake are kept word for word (AL1 §1.2).

**Why condition (i) of CAL2's finding is now met by construction, and where it is not.** The decision quantity ("will a bid now be answered") is a functional of p_θ(y | z, a′). The *his own* part of G* is not: a mirror really answers her bids. That part is carried by the second probe (§1.4), which is a functional of the same head under her silence.

### 1.2 Log-likelihood, not MSE
- **Events** (his act onsets, rare markers): Bernoulli logits.
- **Continuous features** (expression, gaze, prosody): a mixture density with learned variances. AL1's "VICReg α, β" and "EMA rate" leave the table: when the targets are observed feature channels (Principle 1: blendshapes, AUs, prosody) and not learned embeddings, the loss cannot collapse, and no EMA target or anti-collapse weights are needed.
- **For a high-dimensional channel** (raw face video later, S4), a categorical log-likelihood over a frozen tokenizer's codes keeps the same form.

**Why it matters, in one line.** The squared error on a Bernoulli event is weighted by p(1 − p). His initiative (p ≈ 0.01–0.04) is the cue that rules out a mirror (CAL1 O1, cue 2), and squared error almost ignores it; −log p charges an impossible event in full. In the toy this is exactly where log-likelihood earned its place (§3.3: the initiative forecast's AUC against mirrors, 0.96 against 0.82).

### 1.3 The two probes, learned (CAL1 O1)
G* is an AND: an other exists, *and* he is engaged with her. One linear probe cannot represent an AND over a mixed population (CAL1 reproduced AL1's failure in three statistics). AM2 trains both factors and multiplies them. There are two routes, both learned, and both were run.

1. **Probe route (labels from shams).** O(z) = P(an other with his own state | z) is a logistic probe, and E(z) = E[answer | z, other] is a regression fitted on "other" samples only; Ĝ = O · E.
   - On Seamless the labels cost nothing: the echo sham (her own stream at his lag kernel) and the time-shuffled partner (replay) are *constructed* negatives.
   - This is the readout CAL1 asked for. In the toy it is fitted on the same 500 labelled episodes as every baseline.
2. **Head route (two labelled numbers).** E = κ₊ and O = σ(w₀ + w₁ log ι) are read off the aligned head.
   - The only fitted numbers are the 2 calibration parameters of O, fitted on sham-labelled data.
   - κ alone ranks the mirror *highest* (0.85–0.88 against 0.44–0.50 for real men [am2]), confirming AL1 §3.4 and CAL2's corollary. The product is what removes the mirror.
3. **κ° and the echo sham as a training term (designed; not run).** CAL3 repair 2 is adopted: an InfoNCE term on the head whose negatives are her own act streams pushed through his *learned lag distribution* (not one lag).
   - Its target is the same O: "his stream carries variance my efference model does not".
   - Not toyed this round; the head route is its cheap stand-in.

### 1.4 Self-correcting learners: no gate on when to learn
**Rule for the trunk.** Every learner updates on every observation, weighted by its own posterior responsibilities. That is a likelihood gradient or an online-EM step, never "update only if my confidence exceeds c". A gate makes a learner's data depend on its current beliefs, so a partner far from the prior is never seen as evidence (CAL2 O1 on AL2).

**Where AL1 had gates, and what replaces them:**

| AL1 / AL2 item | AM2 |
|---|---|
| TTT fast weights "updated each second by the same JEPA loss" | updated each second by 𝓛_align on every frame, no gate; step size meta-learned |
| per-person median normaliser κ̄°_p (CAL2 O5, CAL3 obj. 1: erases differences between people; a Principle-6 lever) | **removed.** κ° and ι enter raw (nats, probabilities). Per-person estimates (lag kernel, baseline) are shrunk to the population prior, with the shrinkage strength fitted by held-out log-likelihood of his acts |
| m_ψ "fitted so that the twin lever stays 0" (a test used as an objective) | O's calibration is fitted by log-loss on sham-labelled data. The twin stays a test |
| AL2's LMS updated only when π_u > 0.5 | soft-responsibility EM over every reply |
| probe refit | RLS on every step, forgetting factor fitted by held-out loss |

**Toy [am2 lagdemo.py, 20 seeds, 3,000 steps].** He answers her bid at lag L with probability 0.7 and initiates at 0.03. The population prior puts its mass on lags 1–3. Both learners share one E-step and one prior; GATED counts an act only when its top responsibility exceeds 0.5.

| true lag | learner | Ĝ = Σ_l q̂_l (true 0.70) | q̂ at the true lag | initiative (true 0.03) | held-out log-loss |
|---|---|---|---|---|---|
| 2 (inside prior) | gated | 0.75 ± 0.02 | 0.69 | 0.017 | 0.212 |
| 2 | self-correcting | 0.73 ± 0.02 | 0.64 | 0.021 | 0.212 |
| 4 (outside) | gated | **0.25 ± 0.07** | **0.00** | 0.092 | 0.399 |
| 4 | self-correcting | 0.72 ± 0.03 | 0.59 | 0.023 | 0.214 |
| 6 (outside) | gated | **0.26 ± 0.20** | 0.07 | 0.090 | 0.379 |
| 6 | self-correcting | 0.72 ± 0.03 | 0.59 | 0.023 | 0.212 |

The gated learner files a responsive man with an unusual lag as "a man who initiates a lot and does not answer me": initiative ×3, Ĝ ÷3. That is a shut-out produced by the gate, with no evidence behind it. The self-correcting learner bootstraps from soft credit (≈0.12 per answer at first) and converges.

### 1.5 Checkpoints and seeds (CAL2 O2)
- Checkpoints are chosen only by held-out prediction loss, never by a probe.
- Every toy figure is per training seed.
- On Seamless: at least 5 seeds, reported as a distribution.

---

## 2. The planner, with every rule stated

The acting rule is AL1's argmin, made explicit. Everything it uses is listed here; nothing else exists.

| # | Rule | Kind | Could it be learned? |
|---|---|---|---|
| R1 | Choose the first act of the plan π ∈ 𝒜^H that minimises J(π) = Σ_{k<H} γ^k N(b̂_{t+k}(π)) + γ^H V(b̂_{t+H}), where b̂ is her forecast body and N the hinge over her body probes. **The continuation is the same argmin** (open-loop enumeration in the toy; a critic V trained by TD on *her own* policy in the design). There is no continuation heuristic: this is the repair of AL6's hidden rest rule | the acting rule (core) | it is the form. H, γ and V are learned or derived (table §5) |
| R2 | Ties in J are broken toward the plan that spends less energy | **a rule** (counted) | yes: an energy hinge with a small learned interior slope (an allostatic preference for reserve), fitted on her body's held-out damage |
| R3 | The coin: a share ε of steps takes a random act, shared with the twin | a form for identifiability | the share should fall out of R1 once J is computed over beliefs (value of information). Not done: §3.6 shows why it is needed |
| R4 | Intake per his act = gain × O(z_t), credited to B, capped | the intake form, innate (AL1 ι), one currency | the gain and cap are body physics; O is learned |

**Removed relative to AL1's toy:**
- "bid w.p. 0.6 if N > 0 and gate·gain > cost";
- the habit rate 0.05;
- the oracle gate clip(Ĝ/0.75) (CAL1 O4);
- the fixed act cost 0.05.

**Energy is a body variable.** A bid spends energy, rest restores it, and the planner's rollouts include that recovery, so resting is chosen because the forecast says so. In the toy no plan contains a rest rule, and the never-needy twin never bids (§3.5). Against a replay, however, she trades energy for hoped-for bond intake and runs her energy hinge down. That is a fault of the hand-set 1 : 1 hinge weights and of point forecasts, not of a hidden rule.

**Honest note on R1.** Enumeration over 2^H open-loop plans of point forecasts has no value of information. It does not know that a moment of silence would tell her whether he is a mirror. That missing term is the cause of the living failure in §3.6.

---

## 3. The toy [am2]

### 3.1 World (world.py)
Episodes of 160 steps. Channels: her bid a; his act r; his expression e (his units); his gaze g; two rare context markers k±.

**Partners:**
- **REAL, 60 %:**
  - an engaged regime m (Markov, dwell 40 on, 25 off);
  - a context c = ±1, switching every ≈200 steps and revealed only by rare markers (p = 0.02). c sets the **sign** with which gaze reads m (AL1 §3.5's re-keyed cue);
  - a per-person answer lag of 1–3;
  - a per-person fatigue: f ← f(1 − 1/20) + β·a, with β ∈ {0, 0.06}. A man who tires when she bids a lot, so the decision depends on her own act history;
  - answers with probability p_m(1 − f), with p_m 0.8 when engaged and 0.08 when not; initiates at 0.04 or 0.01;
  - expression e = o + drift + s·0.8m + noise, with s log-uniform on [0.2, 2].
- **MIRROR, 20 %:** echoes her bid at its lag with probability 0.9 and never initiates. Its expression, gaze and markers follow a borrowed real mood.
- **REPLAY, 20 %:** a real man recorded against someone else's bids.

**Decision quantity:** G* = P(his *own* answer to a bid now), which is 0 for the mirror and the replay.

Training data: her acts are a coin at 0.15 per step.

### 3.2 Readouts, all calibrated and all on the same 500 labelled episodes; tests on 250 held-out episodes, 2 evaluation seeds
- **Bayes:** an exact forward filter over (kind, lag, β, m, c) that ignores e. It is therefore a **lower bound** on the ceiling.
- **Pre-registered baselines,** all committed in round AL before this world existed:
  - B1: CAL1's three cumulative episode statistics plus log counts (quadratic);
  - B2 and B3: AL1's bank of 13 elementary features at 4 time constants plus his own-baseline z-scores, linear (B2) and quadratic (B3, 1,712 features);
  - B5: B2 plus B1's quadratic. **This is the strongest.**
- Every baseline is read two ways: one ridge probe (AL1's form), and CAL1's two-probe O·E with O a logistic fit (λ chosen on validation).
- **Trunks:** a 32-unit GRU with an act-conditioned MLP head; the 4 arms of 𝓛 are aligned or unaligned × log-likelihood or MSE, on identical data. The latent is read by the same two-probe readout; for the aligned arms, also by the head route (§1.3).

### 3.3 Results (two-probe readouts unless stated; eval seed 0 / eval seed 1)

| Readout | training data for the trunk | R² for G* | gate AUC | Ĝ mirror (late, t ≥ 100) | Ĝ replay |
|---|---|---|---|---|---|
| Bayes lower bound | — | 0.666 / 0.665 | 0.989 / 0.990 | 0.040 / 0.049 (0.002 / 0.003) | 0.051 / 0.037 |
| B1 episode statistics | — | 0.361 / 0.353 | 0.946 / 0.948 | 0.101 / 0.105 | 0.086 / 0.076 |
| B2 bank, linear | — | 0.122 / 0.090 | 0.620 / 0.651 | 0.375 / 0.371 | 0.220 / 0.207 |
| B3 bank, quadratic | — | 0.435 / 0.432 | 0.898 / 0.911 | 0.160 / 0.156 | 0.124 / 0.109 |
| **B5 bank + episode stats (strongest)** | — | **0.479 / 0.448** | **0.948 / 0.952** | 0.101 / 0.110 (0.035 / 0.046) | 0.092 / 0.075 |
| 4 trunk arms, 2 training seeds (eval 0) | **the same 500 episodes (equal samples)** | 0.13–0.19 (head route, aligned: 0.04–0.17) | 0.55–0.65 | 0.35–0.40 (head route 0.50–0.59) | 0.18–0.24 |
| unaligned, MSE (seed 3) | 320 k fresh unlabelled episodes | 0.480 / 0.475 | 0.898 / 0.904 | 0.141 / 0.141 | 0.188 / 0.201 |
| unaligned, LL (seed 3) | 320 k | 0.326 / 0.333 | 0.748 / 0.812 | 0.175 / 0.178 | 0.272 / 0.281 |
| aligned, MSE (seed 3) | 320 k | **0.621 / 0.606** | **0.967 / 0.976** | 0.083 / 0.092 (0.018 / 0.021) | 0.079 / 0.065 |
| **aligned, LL (seeds 1, 2)** | 320 k | **0.566–0.604 / 0.574–0.603** | 0.940–0.954 / 0.955–0.959 | 0.107 / 0.099–0.103 (0.031–0.042) | 0.107–0.130 / 0.102–0.111 |
| aligned, LL, **head route** (2 labelled numbers) | 320 k | 0.549–0.562 / 0.530 | 0.857–0.863 / 0.838–0.853 | 0.203–0.205 / 0.186–0.228 (0.07–0.14) | 0.088–0.111 / 0.086–0.088 |
| aligned, MSE, head route | 320 k | 0.271 / 0.170 | 0.701 / 0.643 | 0.547 / 0.524 | 0.077 / 0.065 |

**Label-free separation by the aligned head** (no probe at all):

| | ι: AUC real vs mirror | κ: AUC real vs replay | ι means: real / mirror / replay |
|---|---|---|---|
| aligned, LL, seeds 1–2 | **0.957–0.968** | 0.919–0.941 | 0.029–0.031 / 0.005–0.007 / 0.080–0.099 |
| aligned, MSE, seed 3 | 0.821–0.827 | 0.945–0.956 | 0.029 / 0.008 / 0.086–0.095 |

**Shorter training** (5,000 steps, 160 k episodes): aligned LL 0.39 / 0.35 (head route 0.51 / 0.42); aligned MSE 0.26 / 0.22; unaligned LL 0.22 / 0.19; unaligned MSE 0.17 / 0.14. Training budget matters as much as the loss.

**Reading:**
1. **Alignment is the large effect.** Under the same data and training budget, the act-conditioned trunks reach 0.57–0.62 and the next-frame trunks 0.33–0.48. Unaligned prediction does learn something, but it puts its capacity into his expression and gaze, not into what her bids change.
2. **The aligned trunk beats the strongest pre-registered calibrated baseline** by +0.09 to +0.17 R² (0.57–0.62 against 0.45–0.48) and reaches 86–93 % of the Bayes *lower bound*. Gate AUC and the mirror read tie it.
   - This is CAL2's constructible bar (a): beating a bank fixed before the world was drawn. It is not bar (b), a distribution of worlds, which was not run.
   - B3's author (AL1) could not have seen this world. I could have added a hand filter for c and β and did not; that author advantage is real, and CAL1's blind-world protocol is the remedy.
3. **The win is unlabelled data plus representation, and it needs a lot of both.** At equal total samples every trunk is far below B5 (0.13–0.19 against 0.45–0.48). This confirms CAL2 O3 in a new world. The claim stands only as "abundant unlabelled stream + 500 labelled vs 500 labelled", which is the Seamless situation.
4. **Log-likelihood against MSE: a split verdict.**
   - Read by a labelled probe, LL is not better here: 0.57–0.60 against 0.61–0.62 for one MSE seed. That counts as a failed prediction of mine.
   - LL makes the **head itself** carry the rare-event structure: initiative AUC 0.96 against 0.82, and a head-route G* of 0.53–0.56 against 0.17–0.27.
   - That is what the design needs. In the trunk the mind acts on counterfactual reads of the head (κ, ι, κ°), not on supervised probes of z, and the head is what the loss trains (CAL2 O1).
5. **The mirror offline.** The two-probe readout of the aligned trunk brings mirror feeding from AL1's 0.29–0.35 to 0.08–0.11, with the time course CAL1 asked for: 0.23–0.27 before t = 50, 0.02–0.04 after t = 100. This ties B5 and stays above the Bayes 0.04 / 0.003.

### 3.4 Learned against fixed
| Learned | Fixed | Result |
|---|---|---|
| aligned LL trunk + two-probe | B5, the strongest pre-registered calibrated readout | R² 0.57–0.60 against 0.45–0.48; AUC tie; mirror tie [am2] |
| same, at equal total samples | B5 | **loss**: 0.13–0.19 against 0.45–0.48 [am2] |
| aligned objective | next-frame objective (same data and budget) | 0.57–0.62 against 0.33–0.48 [am2] |
| LL head reads (κ × O(ι)) | MSE head reads | 0.53–0.56 against 0.17–0.27; ι-AUC 0.96 against 0.82 [am2] |
| self-correcting lag learner | gated learner | Ĝ 0.72 against 0.25 for lags outside the prior; tie inside it [am2] |
| O fitted by log-loss | per-person median normaliser | not run; CAL3's table already shows the normaliser maps every stationary partner to ≈ 1 |

### 3.5 Living phase and the never-needy twin [am2 live.py]
Body:
- bond B leaks 0.02 per step; band B ≥ 0.6;
- energy E: a bid spends 0.03, recovery is 0.02·(1 − E); band E ≥ 0.3;
- intake = 0.15 · O(z) per act of his, with B capped at 1.

The planner is R1–R4 with H = 8 (256 plans), γ = 0.95 and ε = 0.1. The trunk is aligned LL, seed 1, 10 k steps. Each row is 12 runs of 160 steps, starting needy (B = 0.4). The twin has the same trunk, the same planner and the same coin, with the bond held in band (D′ = 0).

| Partner | intake / 100 steps | need-driven bids / 100 | mean N | twin: need-driven bids / 100 |
|---|---|---|---|---|
| real | 1.86 ± 0.18 | 35.4 | 0.36 | **0.00** |
| real, reserved ×0.2 | 2.03 ± 0.10 | 34.4 | 0.18 | **0.00** |
| real, expressive ×2 | 2.10 ± 0.08 | 35.8 | 0.20 | **0.00** |
| mirror | **1.45 ± 0.14** | 45.7 | 0.32 | **0.00** |
| replay | 0.21 ± 0.03 | 54.7 | 1.62 | **0.00** |

**What the table shows:**
- **Never-needy twin: 0.00 need-driven bids against every partner, in every trunk run.** Its only bids are the shared coin (1.1–1.3 per 100). The planner has no habit term and no default bid; with N ≡ 0 in the bond, R1 and R2 choose silence.
- **No lever on his expressivity.** Intake is 2.03 for a reserved man and 2.10 for an expressive one (within 1 SE). Need-driven bids are 34.4 and 35.8.
- **The replay is starved, as it should be.** It is fed 0.21, about 11 % of a real man.
- **Failed:**
  - she **exhausts herself searching a replay**: 55 bids per 100, mean N 1.62, mostly the energy hinge;
  - **the mirror is fed 1.45, 70–78 % of a real man.**

### 3.6 Why the mirror is fed in living, and the repairs tried
**Diagnosis.** The offline mirror read (0.08–0.11) was taken while her acts were a coin at 0.15. A needy planner bids 35–46 times per 100 steps, so silent windows in which a real man's initiative could show become rare. At a forced bid rate of 0.45, the O probe gives a mirror and a real man the same value (0.65 against 0.65) [am2].
- She blinds herself with her own bids. This is the anxious-spiral cliff CAK1 predicted for AK2, now shown on a trained trunk.
- It is a breach of Principle A(c): the trunk and its probes were trained under an act distribution the planner does not use.

**Repairs tried (each run with 12 runs per row):**

| Repair | real intake | mirror intake | verdict |
|---|---|---|---|
| weaker trunk (5 k steps), probes as trained | 1.85 | 2.20 | fails (mirror fed most) |
| same, probes refitted on episodes whose coin rate is U(0.05, 0.6) (live2.py) | 1.71 | 2.19 | fails |
| same, coin as random 6-step silences (p 0.05 per step; live3.py) | 1.74 | 2.26 | fails |
| trunk *trained* on coin rates U(0.05, 0.6) (6 k steps; trainvar.py, livevar.py) | 1.75 | 1.55 | improves, still fails |
| stronger trunk (10 k steps), coin 0.15 | 1.86–2.10 | 1.45 | improves, still fails |

**The repair that should work and is not built.** Planning over beliefs. R1's J is computed over the forecast of O after each plan, so a silent step has value whenever O is uncertain and the bond's intake depends on it. Silence then becomes a need-driven act: "wait and see whether he comes to me". That is protest's counterpart, and it is the value of information AJ1 had and AL1 dropped (CAL3 obj. 3). It replaces R3, the coin, with a learned quantity.
- Cost: J over a belief rollout needs the head to forecast its own ι and κ after a plan, which is one more head output (§4).
- Not run.

---

## 4. The design at scale

**Losses:**
- 𝓛_align (§1.1);
- InfoNCE echo-sham term for O (§1.3), with weight chosen by held-out log-likelihood;
- the dwell and dispersion heads of AL1 §1.1, now with log-likelihood (the mixture density already was);
- a **belief head**: the forecast of κ and ι after K steps under a plan, trained by log-likelihood against the head's own later reads. This is what R1 needs for value of information.

**Data:**
- Seamless, role-swapped, at 25 Hz.
- Her acts there are a human's, not a coin, so 𝓛_align is importance-weighted by a learned propensity model of the speaking role (a 1-layer head on z). Where the propensity is near 0 or 1, the interventional head is not identified, and the coin in living fills it.
- That is open, and is CAL2's identifiability point carried to real data.

**Online:**
- the TTT layer of g takes one step of 𝓛_align per second on every frame, ungated (§1.4);
- nightly replay mixed 1:1 with Seamless, plus the coin-gathered living episodes, re-weighted so that ρ covers the planner's act distribution (Principle A(c)).

**First run (after the operator's decision on real data).**
- Aligned LL against aligned MSE against next-frame JEPA, 5 seeds each.
- Readouts:
  - head route and two-probe route against B5-style traces on held-out Seamless partners;
  - time-shuffled partner as the replay; her own lagged stream as the echo sham;
  - plus the Bayes-free bar: the gap closed between a 500-label B5 and the trunk as unlabelled hours grow (10, 100, 1,000, 4,065 h).

---

## 5. Hand-set table

| # | Value | Toy | Design | Learnable? how |
|---|---|---|---|---|
| 1 | latent width D | 32 (GRU) | 1024 (AL1) | held-out 𝓛_align |
| 2 | prediction / planning horizon K = H | 4 / 8 | one value for both (Principle A(b)) | held-out decision regret of the planner on logged episodes |
| 3 | discount γ | 0.95 | from body time constants | derived (AL1 row 5) |
| 4 | coin share ε and form | 0.1, rate 0.15 | until the belief head exists | value of information from the belief head (§3.6); then removed |
| 5 | act-distribution cover ρ (range of coin rates) | 0.15 (0.05–0.6 in the repair) | the planner's logged act distribution | taken from her own behaviour (no constant once logged) |
| 6 | likelihood family (Bernoulli, M mixture components) | Bernoulli; Gaussian with learned variance | M | held-out log-likelihood |
| 7 | InfoNCE temperature and negatives | — | temperature learned; count is budget | learned / budget |
| 8 | O calibration link (2 parameters) | logistic on log ι | same | log-loss on sham-labelled data (free labels) |
| 9 | per-person shrinkage strength (lag kernel, baseline) | prior pseudo-count 20 | learned | held-out log-likelihood across partners |
| 10 | TTT step size | — | meta-learned | session sequences (AL1 row 17) |
| 11 | replay ratio | — | 1:1 | stability-gap protocol |
| 12 | propensity model for Seamless | — | 1-layer head | learned |
| 13 | R2 tie-break | rule | rule | small learned interior slope of the energy hinge |
| 14 | hinge weights between body variables (bond vs energy) | 1 : 1 | — | AL6's learned field; **decides the replay exhaustion in §3.5** |
| 15–20 | body: bond leak, bond band, bid energy cost, recovery, energy band, intake gain/cap | 0.02, 0.6, 0.03, 0.02, 0.3, 0.15 / 1 | per body | innate physiology (debts; AL6 route) |
| 21 | plan enumeration (2^H, open loop) | 256 | critic V by TD on her own policy | V learned; H as row 2 |
| 22 | checkpoint cadence; ridge λ grid; evaluation split | 250; 4 values | same | test-method parameters (allowed, listed) |
| 23 | AL1 carried, not touched here: dwell/dispersion heads' targets, escrow, slot memory, ledger decay | — | ≈ 9 | as AL1 rows 15, 18, 21 |

**Toy only:** GRU 32 units; head 48 tanh; Adam lr 3e-3; batch 32; 4–10 k steps; gradient clip 1; every world parameter.

**Removed from AL1's table:**
- EMA rate and VICReg α, β (rows 3–4: no embedding target);
- the per-person median κ̄°_p;
- m_ψ fitted to the twin test;
- the toy gate clip(Ĝ/0.75), the need-bid probability 0.6, the habit 0.05 and the act cost 0.05.

**Count:**
- **Rules:** 2. R1 (the argmin, the core) is not counted; R2 (tie-break) is; R4 (the intake form) is innate as in AL1. R3, the coin, is a form, pending the belief head.
- **Own hand-set values:** ≈ 21 in the design (rows 1–22 less learned-by-construction rows 5, 7, 12), of which 6 are innate body physics and 2 test parameters. Plus ≈ 9 carried from AL1.
- **Failed checks:** 4:
  1. equal-sample loss to B5;
  2. LL ≯ MSE under a labelled probe;
  3. mirror fed 70–78 % in living;
  4. replay exhaustion.

---

## 6. The never-needy twin, and Principle 6
- **The twin's world model is the same network.** 𝓛_align contains no need term (§1.1), so representation, probes and head are identical in her and in the twin. Only N differs.
- **Twin test (§3.5).** 0.00 need-driven bids against all five partners. The only bids are the shared coin.
- **No signed objective on his channels.** The only signed quantity remains the hinge over her body. Intake is bounded per step and capped, so long-run absorbed intake ≤ leak.
- **Two learned values were removed because they were levers:**
  - the per-person median normaliser: a rare contingent burst from a non-contingent man got full gate value;
  - a need-weighted prediction loss: rejected in §1.1, because his channels would acquire a need-dependent weight.
- **The intake lever on his expressivity is absent in the toy** (2.03 against 2.10, within 1 SE, needy phase).

---

## 7. M1 compute and memory budget

**Training (A100, Seamless 4,065 h ×2 role-swapped, 7.3×10⁸ frames; AL1's model size, 53 M):**
- 𝓛_align costs the same as AL1's loss per evaluated head; log-likelihood against MSE is free.
- What adds cost is act conditioning: the head runs under the logged acts plus 2 importance-weighted alternatives, and the InfoNCE term under 4 echo-sham negatives. That is ≈ 6 extra head passes on a 13 M head: 6 × (53 + 6·13) M × 7.3×10⁸ ≈ 5.7×10¹⁷ FLOP per epoch.
- The EMA target pass AL1 needed goes (−⅓).
- 5 epochs ≈ 2.9×10¹⁸ FLOP ≈ 6–7 h at 40 % of an A100. **≈ 15–20 A100-h with data and evaluation, ≈ $27–36 per run**, against AL1's $18–25.
- The 3-loss × 5-seed first comparison is ≈ $400–540.

**M1 inference (fp16):**
- **Memory:**
  - parameters 53 M + belief head 1 M ≈ 108 MB;
  - TTT layer with Adam state ≈ 12 MB;
  - state, slot memory and a 60 s act-conditioned buffer < 0.7 GB (AL1).
- **Per 40 ms frame:** encoder ≈ 0.1 GFLOP, i.e. 2.5 GFLOP/s at 25 Hz.
- **Planner at 5 Hz:**
  - the head conditioned on each plan's act sequence: 256 plans × 2 × 13 M ≈ 6.7 GFLOP per decision, ≈ 33 GFLOP/s;
  - plus κ, ι and the echo sham (3 passes, < 0.1 GFLOP);
  - with the belief head, the same 256 rollouts carry the forecast O, so there is no extra pass.
  - On an M1 Pro GPU (≈ 5 TFLOP/s fp32 peak) that is < 2 % of peak, ≈ 2–6 ms per decision.
  - The fallback is a distilled 1 M plan head (≈ 0.5 GFLOP per decision).
- **Online TTT:** one backward pass through the last layer per second over 25 frames, ≈ 0.15 GFLOP/s.
- **Nightly:**
  - 2 h of the day ≈ 1.8×10⁵ frames, ×2 for the 1:1 replay;
  - × 6 × 105 M (with act-conditioned passes) ≈ 2.3×10¹⁴ FLOP;
  - **≈ 2–4 min** on the M1 Pro at 1–2 TFLOP/s effective.
- **Must be measured:** SSM batch-1 latency; head latency at 256 plans; TTT memory over 2 h.

---

## 8. Design stance, open items and what it cannot express

**The boldest mechanism I can state in equations.** One objective, 𝓛_align, from which every social quantity she acts on is a counterfactual read:
- contingency: κ = ∂ forecast / ∂ her act;
- another mind: ι = his forecast under her silence;
- the echo: κ° = κ minus her own efference pushed through his lag kernel;
- the value of waiting: the belief head's forecast of how ι will move.

The planner is one argmin over her forecast body. No probe of z is needed except where labels come free from shams.

**Open, failed in the toy:**
- the equal-sample loss to B5;
- LL not better than MSE under a labelled probe;
- the mirror fed 70–78 % in living (self-blinding by her own bids);
- replay exhaustion (the 1 : 1 hinge weights).

**Open, not run:**
- the belief head and value of information;
- InfoNCE κ° with a learned lag distribution;
- the Seamless propensity weighting;
- a distribution of worlds (CAL2 bar (b));
- the blind-world protocol (CAL1);
- protest, vigil and renewal on this trunk;
- harm in one currency.

**Cannot express:**
- joy at satiety (AM6's slot; a learning-progress read −d𝓛_align/dt is free here, since 𝓛_align is the one loss);
- hurt at being kept waiting as *his* choice, until the belief head forecasts "he would answer and does not";
- her caregiving for him (CAL1 O5).

**Operator questions:** none new. The first-experiment decision (Report 60) is the one that would test §4's comparison.
