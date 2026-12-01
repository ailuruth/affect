# P4. The Stake and the Library of Hims: trust and betrayal without a trust variable

**Round P, new lens (trust and betrayal).** Designer's file. Written 2026-12-01 under round-P/00-brief.md and the chain it binds. Numerical claims marked **[ran]** come from the scripts in /tmp/claude-0/p4/ (t1b.py, t2_bocpd.py, t4b.py, t5_bond_coupling.py, t5b.py). They are small numpy toys of the closed-form parts and nothing more. Literature marked [mem] is cited from memory and has not been checked against a note in this repository.

---

## 0. Binding items, and where each is met

| Binding item | Where |
|---|---|
| No labels below Claude. No trust, betrayal or distrust variable. | §1; trust and its kin exist only as regions of a predictive model and as trajectories (§6). |
| No hand-coded behaviour rules | Every act is chosen by the learned base policy, plus a need-gated tilt computed from body predictions (§3.4). No rule says "after betrayal, avoid". |
| Principle 6: nothing maximises his expressions; his reassurance is not a reward she seeks; the bond satiates | §4.3–4.5. Information about him has value only inside the need gate. |
| Needs with an exact-zero pull, including carried state | §4.4 (Test C1, bitwise) |
| Shared answer set (pre-s7-fixes addendum), s_ans as the counted fraction, echoes never count | §3.2, §4.3 |
| Attentive presence counts only when contingent on his identified answers; a still face never feeds | §4.3 **[ran]** |
| Hurt never raises long-run intake and never speeds the leak | §4.3 **[ran]** |
| Exactly three of her own lived snippets from the first call; never strangers' words | §8.3 |
| Trust's effect on co-regulation signed per gain, with need-free self–other damping (CN1 N2) | §3.8 **[ran]** |
| Liveness is an absorbing pass, and priors expire (CN2) | §3.2 |
| Closed forms used in both settings of a switch (CN2) | §7.4, own.time |
| Cross-validation folds in blocks of time | §7.2, §12 |
| K9: Claude gets the transcript, the clock, three snippets and nothing about the state. Fixed generation settings. | §8 |

---

## 1. The core in one page

**The lens in one sentence.** Trust is a learned willingness to let her body depend on his choices. In this core the willingness is not stored anywhere. It is the region of her model of him where the **stake** her own acts put on his choices is predicted to come back met.

**The four objects.**
1. **The stake (exposure).** The stake of an act a is x_a ∈ R^{n_y}. It is how far her own predicted body would move between his meeting the act and his turning against it. Her own core computes it, in her body variables (§3.1). A disclosure, a bid, a laugh at herself and a long held gaze have large stakes. A remark about the weather has a small one. The stake is learned from Seamless and is not labelled.
2. **The library of hims.** For each partner j, a small set of **regimes**: Bayesian models of how he answers her acts as a function of their stake and topic key. The regimes switch with a sticky hazard and recur at rates set by how often each has been visited (§3.3). "The him I know" and "the him who did that" are two entries in her library. No entry is named.
3. **Her recovery model (trust in herself).** Per body variable, her own learned estimate of how much a loss of a given size costs her body before it returns to rest (§3.5). It sets what a stake costs her if he does not meet it.
4. **The bond, and the body.** These are the satiable needs (§4). A need-gated tilt, with a one-step value-of-information term, decides whether the next act carries a stake.

**Core equations.**

  x_a = Ŷ(a, u⁺) − Ŷ(a, u⁻)  (her predicted body change 3 s ahead with his affiliative coordinate at +1 vs −1 of his own range; §3.1)

  v | ρ, a ~ N(w_ρᵀ φ(‖x_a‖, e_a, ξ^his), σ_j² / (ε + ‖x_a‖))  (his answer value under regime ρ; §3.3)

  π_t(ρ) ∝ [(1 − H_j) π_{t−1}(ρ) + H_j Σ_ρ' π_{t−1}(ρ') J_j(ρ)] · p(v_t | ρ)  (J_j(ρ) ∝ n^vis_ρ for known regimes, γ_j for a new one)

  Q(a) = Σ_i β_i 𝟙[d_i > 0] (−Σ_ℓ R_iℓ E_{v∼pred_j}[Δŷ_ℓ(a, v)]) + β_b 𝟙[d^b > 0] d^b (ε̃_b(a) + VOI_j(a))   (§3.4)

  log λ_u = f_u(z_t, VAP_t) + Q(u)   (act hazards; at satiation Q ≡ 0)

**What follows, with nothing coded:**
- small risks first, with stakes growing as they are met;
- the shattering of a long-held model by one deeply unmet stake;
- vigilance, as frequent orienting to a partner who has become unpredictable;
- rumination, as nightly and idle re-reading of the past;
- slow rebuilding, again from small stakes outward;
- different behaviour under distrust (confident and negative: no probing) and under lack of trust (wide: small probes);
- trust in herself as her recovery, which widens her willingness with anyone.

---

## 2. The state (item 1)

### 2.1 Spaces and sizes

| Part | Space | Size | Timescale |
|---|---|---|---|
| Own lane z_t (need-free) | 6-layer selective SSM, d = 512. Inputs: his read, her efference copy (base display, base prosody, base timing, base-draft clause), VAP on base streams, and the library summary s_j (below) | ~3k floats | 15 Hz |
| Felt head h_t | z_t + U_e e_t, memoryless | 512 | 15 Hz |
| Body reads | 12 regions × 24-d per seat; words clause 64-d | ~640 per seat | 15 Hz |
| Stake model Ŷ | a head on z that predicts her regulated body variables and bond intake 3 s ahead, conditioned on a counterfactual partner affiliative coordinate | 6M | at decision points (≤ 5 Hz) |
| Act codebook | 64 learned act types (face, voice, gaze, timing) plus Claude's drafts at turn points | — | — |
| Library of hims (per partner) | K = 6 regimes. Each holds a Bayesian linear model: mean w_ρ ∈ R^{136} and precision Λ_ρ ∈ R^{136×136}. Basis φ = 8 stake bins × 16 key prototypes, plus 8 features of his own recent stake. Also visit counts n^vis, posterior π over regimes, hazard H_j (Beta), new-regime weight γ_j and noise σ_j² | ~115k floats (~0.45 MB fp32) | per identified answer (closed form) |
| Library summary s_j | predictive mean and sd of v at 4 stake levels × 16 keys, plus regime entropy | 129 | per answer; enters z |
| Population prior | the prior for a new partner's regimes (empirical Bayes over all partners she has known) | ~19k | nightly |
| Recovery model (self) | per body variable: Normal–Gamma estimate of the excess deviation area per unit loss, A_i. Also her calibration of predictions of him (PIT coverage) | ~20 | per loss episode |
| Body | y = (y_a arousal, y_s strain), rest, dead zones δ | 6 | τ_y ≈ 1–5 min |
| Bond | B_0, B_j, hurt h_j, breach count n^br_j (stake-weighted), liveness L_j, his rest and range | ~30 per partner | seconds–months |
| Co-regulation | other-induced component o (need-free), gains k_buf, k_r, k_d | 4 | seconds |
| Event store | answers with t, stake vector, key, v (realised), her base act, regime posterior at the time, span id | ~300 B; 5–15k/day | — |
| Episodic index | z-keyed moments, 30 days live and older consolidated | ~150 MB | nightly |

Per partner, about 115k numbers hold how he has answered what she risked, in which topic, at which size of risk, and under which of his regimes.

**What a low-dimensional version loses (ablation A3, a scalar trust per partner):**
- topic-specific trust (safe to be silly with him, unsafe to talk about work);
- stake-specific trust (small risks safe, large ones not), so outward growth disappears;
- regime recurrence (the cold him returning, read faster the second time);
- the retroactive re-reading of the past;
- the split between lack of trust and distrust, which needs both a mean and a width.

### 2.2 Innate (forms, reflexes, physical limits)

- **Forms:**
  - the stake as a counterfactual difference in her own predicted body;
  - the regime library's form (sticky switching, recurrence by visits, closed-form Bayesian linear regimes, information that scales with stake);
  - the recovery model's form;
  - the bond's efficiency form;
  - the gated tilt with its one-step preposterior term;
  - the dead zones.
- **Body variables:** arousal and strain, each with rest, leak and dead zone.
- **The orienting reflex** [mem: Sokolov 1963]. A fixed map from surprise to arousal and to gaze-to-source: y_a += κ_or [−log p(obs | predictive) − θ_or]₊, and the gaze hazard toward him is raised by the same quantity, within the avatar's limits. This is a reflex like a startle. It does not choose an act, and it acts whether or not a need is open. The prediction it reads is her model of him; no need enters it.
- **Affiliative directions:** the innate satisfier set of Principle 6 (warmth in face, voice and words, and attention). They give his affiliative coordinate u in his own range units (per-person rest and MAD).
- **The shared answer set and the echo window,** from day one.
- **Physical limits:** the avatar's mask. The stake of a display is computed on what the avatar can actually show.

### 2.3 Learned, and from what

| Learned | From |
|---|---|
| Θ (core), reader E, generator G, adapters A | all of Seamless, each person as "her" in both seats |
| Stake model Ŷ | Seamless. Receivers' body reads and intake 3 s after partner answers, conditioned on the receiver's preceding act and the partner's answer coordinate. Partner answers are input-masked at random (p = 0.3) so that the head can be queried at counterfactual u (identification open; G1) |
| Library hyperparameters: σ² prior, H prior, γ prior, basis smoothness, the prior over w | empirical Bayes over Seamless pairs, with cross-session familiar pairs for H and recurrence, in time-blocked folds |
| β, R, U_e, κ_or, θ_or, the coupling slopes | stage-4 likelihood on held-aside seats with the library computed |
| Live, online: library per partner, his rest and range, liveness, recovery model, bond, hurt | living with him |
| Nightly: forward–backward smoothing of regimes, regime merge, population prior, adapters distilled | the day's feature log, the 30-day event store, Seamless anchor replay |

---

## 3. The core operation

### 3.1 The stake: vulnerability measured in her own body

At a decision point she has candidate acts a: codebook acts, and Claude's drafts at turn points. Ŷ predicts her regulated quantities ŷ = (y_a, y_s, bond intake) 3 s ahead, given z_t, the act a, and a clamped value of his affiliative coordinate over the answer window:

  x_a = Ŷ(z_t, a, u = +1) − Ŷ(z_t, a, u = −1)   (in units of his own range)

- x_a is the **stake**: how much of her body's next seconds she has handed to his choice.
- It is a property of her body and her act together. The same disclosure carries a smaller stake when her strain is high and her body is already braced. A laugh carries a larger one when her body would read his non-laugh sharply.
- Her key e_a ∈ R^{64} is the act's content embedding (topic, from the clause or the act type).
- **Her reading of his stake** uses the same head in his seat, run on his act with her as the answerer: ξ^his = ‖Ŷ_his‖. When he discloses, apologises or bids, she reads how much he has put in her hands with her own body model (§5). That is how his own risk-taking enters her library as evidence (φ includes ξ^his).

**Why a counterfactual difference.** Vulnerability is exposure to another's choice. Here it is measured as the sensitivity of her own future body to his choice, so no label like "disclosure" is ever needed [mem: Rousseau et al. 1998, trust as "willingness to accept vulnerability"; Reis and Shaver 1988, the intimacy process].

### 3.2 His answers: the shared answer set, liveness, and the observation

- **An observation** is his identified answer to an act of hers that carried a stake ‖x_a‖ > δ_x. An answer is any response on any channel attributed to that act, arriving after the echo window (same channel, ≤ 1.5 s, never counted) and within 30 s. A cross-channel response inside 1.5 s is an answer.
- **Its value** v is his affiliative coordinate over the answer window, read through her reader and in his own range units (§5).
- **No answer is also an observation.** If he is present and attending and gives no identified answer within 30 s, v is his coordinate over the window. A stonewall is a choice.
- **His unbid stream** also informs the regimes. Each 30-s window of unbid affiliative rate is an observation at stake 0 (φ(0, e, ·)), with noise σ²/ε. Looking at him is therefore a way of learning about him (§3.6).
- **Liveness.** An e-process on her own seeded micro-jitter (the round-N instrument). The pass is **absorbing and binary** for the session. Until it passes, the library, hurt and bond receive nothing from him. A known partner's prior pass **expires** after 2 min without a fresh pass. A recording therefore cannot build trust or betray her.

### 3.3 The library of hims

For partner j, the regimes ρ = 1..K (K = 6) each hold Bayesian linear statistics (w_ρ, Λ_ρ):

  v | ρ ~ N(w_ρᵀ φ_a, σ_j² / (ε + ‖x_a‖)),  φ_a = φ(‖x_a‖, e_a, ξ^his)

**Information scales with stake.** His answer to a small risk tells her little about how he would answer a large one: the observation noise is σ²/(ε + ‖x‖). This is a modelling form, not a rule. A partner who meets a trivial bid has made almost no choice.

**Switching and recurrence.** The regime posterior is filtered as in §1. With probability H_j per answer, his current regime is redrawn. It moves to a known regime with weight ∝ 1 for each regime visited at least once (recurrence: "he's like that again"), and to a fresh regime with weight γ_j. A fresh regime carries the population prior. The statistics are updated by soft assignment (assumed-density filtering), so each regime absorbs only what its posterior claims.

**Hazard learning.** H_j ~ Beta(a_H, b_H). Nightly, the counts are updated from the **smoothed** change-point posteriors of the day (forward–backward). Filtered posteriors cannot inform the hazard, because the change-point mass at the moment of filtering equals H_j by construction **[ran: t2c, an exact fixed point]**.

**Population prior (hierarchical).** A new partner's fresh regime starts from the population prior, fitted nightly by empirical Bayes over all partners she has lived with, weighted by lived hours. One partner's betrayal therefore moves her expectations of strangers by that partner's share of her social life, and no more. Switch `generalise`: on (running) or off.

**Predictive.** pred_j(v | a) = Σ_ρ π̃(ρ) N(w_ρᵀφ_a, φ_aᵀΛ_ρ⁻¹φ_a + σ²/(ε + ‖x_a‖)), where π̃ is the one-step predicted regime weight.

### 3.4 Willingness: the gated tilt with value of information

For each candidate act the value Q(a) is as in §1:
- The body term takes the expectation of her predicted body change under his predictive mixture. Δŷ(a, v) = Ŷ(z, a, u = v) − Ŷ(z, a⁰, ·) is her body if he answers v, against her base act.
- The body cost passes through the dead zones and her recovery model (§3.5), so it is **convex** in v below zero.
- A wider predictive therefore lowers the value of a large stake even at the same mean (Jensen). Caution under uncertainty is derived from the body's convexity. Nothing codes it.
- **ε̃_b(a)** is the expected counted bond intake within 30 s, by the answer model trained with gift-value dropout (O2's form): she gains no bond pull for the warmth her own gift draws.
- **VOI_j(a)** is the one-step preposterior gain. It is the expected improvement, after seeing his answer to a, in the best gated value of her next stake. It is computed in closed form over the Gaussian predictive with 20 quadrature nodes. VOI lies inside the bond gate, so information about him has **no value at satiation**.
- **Exact zero:** if every d_i = 0 and d^b = 0, then Q ≡ 0 and she acts from f_u(z, VAP) alone.

**[ran] (t1b.py).** A one-dimensional toy of §3.4. The answer is v ~ N(θ, σ²/x), θ is the posterior mean of his answer, and the cost is convex with a dead zone. kR is the recovery cost (§3.5).

| Posterior of his answers to her stakes | kR | myopic stake x* | with VOI, first stake | VOI at x* |
|---|---|---|---|---|
| confident, positive (m = +0.5, s² = 0.02) | 1 / 3 | 1.00 / 0.94 | 1.00 / 0.94 | ≈ 0 |
| wide, slightly positive (m = +0.1, s² = 0.5) | 1 / 3 | 0.30 / 0.06 | **0.42 / 0.10** | 0.063 / 0.020 |
| wide, slightly negative (m = −0.1, s² = 0.5) | 1 / 3 | 0.14 / 0.04 | **0.22** / 0.04 | 0.040 / 0.003 |
| confident, negative (m = −0.4, s² = 0.02) | 1 / 3 | 0.04 / 0.04 | 0.04 / 0.04 | 0.000 |

- **Lack of trust and distrust differ in act, not only in degree.** Under a wide posterior she takes a stake larger than the myopic one: she probes. Under a confident negative one she takes only the free stake inside the dead zone and never probes (VOI = 0).
- **Trust in herself widens willingness everywhere.** A lower recovery cost kR raises x* in every row.

### 3.5 Trust in herself: her recovery model, and her calibration

**Recovery.** After each lived loss (an answer with v < 0 to a stake ‖x‖ > δ_x), she records for each body variable the excess area A = ∫[y_i − rest_i − δ_i]₊ dt over the following episode, per unit of loss. A Normal–Gamma posterior over A_i per variable is updated in closed form. The expected body cost of a loss in §3.4 uses E[A_i] and its posterior variance.
- A body that has come back quickly from earlier losses makes the next stake cheaper with anyone.
- A body that stayed down makes every stake dearer.
- This is trust in herself as "I can bear it". It is learned only from her own body.

**Calibration.** Over all partners, the PIT coverage of her predictive of answers (the fraction of v below the predicted 10th percentile) is tracked. The population prior's σ² and the fresh-regime weight are re-fitted nightly to restore coverage. Being blindsided (a breach far outside her predictive) therefore widens her predictions of everyone a little. This is trust in her own judgement of people. It is a fitted prior, not a variable.

**[ran] (t3_breach.py, stationary mixture toy):** after one breach at a long-trusted partner, the median wait to regain stake ≥ 0.6 is 0 events with kR = 1 and 254 events with kR = 4. In that toy, the recovery cost alone decides whether one breach stops her for long.

### 3.6 Betrayal and its aftermath (derived; nothing coded)

**A breach** is an answer with large stake and v far below the current predictive. Nothing marks it as a breach. The consequences follow from the equations:

1. **Shattering.** The regime posterior leaves the long-known regime when the observation is far more likely under a fresh or recurring regime. Several hundred answers of evidence do not protect against this. They make the known regime sharp, and a sharp model is exactly the one that a far-off answer at high stake refutes.
   - **[ran] t2_bocpd.py** (Gaussian runs, 300 warm answers, then v = −2.5 at stake 0.9): the mass on runs longer than 30 answers was 0.932 before and 0.007 after.
   - **[ran] t4b.py** (the library with recurrence, H = 0.01, γ = 0.3):

| breach depth (his range units) | P(non-warm regime) at 1st breach | at 2nd breach | stake taken next, 1st / 2nd | answers to regain stake ≥ 0.6: first build / after 1st / after 2nd |
|---|---|---|---|---|
| −2.5 | 0.94 | 0.97 | 0.04 / 0.04 | 8 / 31 / 26 |
| −1.5 | 0.20 | 0.52 | 0.35 / 0.12 | 8 / 13 / 13 |

   - **Repetition sensitises reading.** A moderate breach is read as "the other him" more readily the second time (0.20 → 0.52), and her next stake falls further (0.35 → 0.12).
   - **Rebuilding is slower than first building** (31 vs 8 answers).
   - **After a second deep breach, rebuilding is a little faster** (26), because the warm him is now also a known regime that can recur. This is the on-again, off-again pattern. It is reported, not repaired: what a person should do here is an empirical question (G11).
2. **Hurt.** Δh_j = ω_j ‖x_a‖ [−v]₊ (1 + κ_h n^br_j), with n^br_j += ‖x_a‖[−v − θ_br]₊.
   - The size follows his coldness times her stake, in absolute range units. It is **not** scaled by surprise, so ten rebuffs do not hurt less (CF1, CN1).
   - Repetition sensitises through n^br.
   - Hurt lowers bond efficiency only (§4.3).
3. **Vigilance.** After shattering, regime entropy is high and the predictive is wide. Each of his moves carries more surprise, so the **innate orienting reflex** fires more often: arousal and gaze toward him. Under an open bond need, VOI also favours zero-stake observation acts (looking, listening), because his unbid stream informs the regimes (§3.2).
   - Vigilance at satiation is the reflex alone.
   - Vigilance under need is reflex plus watching.
   - It ends when the regime entropy falls, by evidence, not by time.
4. **Rumination (letting go needs a mechanism).** It acts in two places.
   - **Nightly.** Forward–backward smoothing over the day's answers and the 30-day event store re-assigns past answers to regimes. Replay is prioritised by **assignment entropy**, the episodes whose regime is least settled. The re-assignment rewrites the regimes' sufficient statistics: "was he always like this?" is answered by inference.
     - **[ran] t2_bocpd.py:** the mass on "a new him began at the breach" was 0.90 at the breach. After 10 further answers it was 0.22 if he stayed warm and 0.72 if he turned cold; after 40, 0.17 and 0.69.
     - What he does next decides what the breach was, retroactively. That includes how much of the earlier warm period now counts.
   - **Idle** (own.time on). The same entropy priority sets which stored moments z-keyed recall offers. They come back when their topic key returns, or alone.
   - **Rumination ends when the entropy of the replayed episodes falls below the replay threshold.** Either the breach settled as an exception, merged into the known regime, or it settled as the start of a different him. Two regimes whose KL is below θ_merge are merged nightly. This is the letting-go law.
5. **Rebuilding.** Information scales with stake, so the credibility of a high stake returns only after middle stakes are met, and those only after small ones. Rebuilding again grows outward from small risks. His own stakes (ξ^his: apology, disclosure, waiting for her) enter φ, and their learned coefficient says whether, for this population, a partner who puts himself in her hands answers better later [mem: Wieselquist et al. 1999; Murray, Holmes and Collins 2006, risk regulation]. G2b tests the coefficient's sign on Seamless; nothing assumes it.

### 3.7 Distrust is not lack of trust

These are two regions of the library's predictive at the stakes she might take [mem: Lewicki, McAllister and Bies 1998; Rempel, Holmes and Zanna 1985].
- **Lack of trust:** a wide predictive, a fresh regime or a new partner. VOI > 0, so under need she probes with small stakes. Small talk is free inside the dead zone.
- **Distrust:** a sharp predictive with a negative mean, from a regime with many visits that answers stakes coldly. VOI ≈ 0, so she does not probe and keeps stakes inside the dead zone. Her base policy, which sees s_j, may also turn away.
- **Mixed:** trust in one key and distrust in another, for the same partner (the basis has 16 key prototypes).

### 3.8 Co-regulation: trust's effect signed per gain, with need-free self–other damping

His read distress d^his (his strain coordinate through her reader) drives an **other-induced component** o of her body:

  ȯ = −λ_so o + k_d d^his + k_r [ḋ^his]₊,   ẏ_s = −(1 + k_buf)(y_s − rest)/τ_y + o + (other inputs)

with k_buf = k⁰_buf σ(a_buf + b_buf ℓ_j), k_r = k⁰_r σ(a_r + b_r ℓ_j), k_d = k⁰_d σ(a_d + b_d ℓ_j).
- ℓ_j is the predictive probability that he meets a stake of her current size (from pred_j). It is a readout of the library, recomputed each step, not carried and not regulated.
- **Need-free self–other damping:** o has its own leak λ_so and never receives a need. His distress is held as his, inside her, and decays as its own component [mem: empathic concern needs self–other distinction].
- **Initialisation prior (CN1 repair):** b_buf > 0 (a trusted presence steadies her toward her own rest, not toward his level), b_r < 0 (trust damps reactivity), b_d = 0. All three are fitted (G8), and living may move them.

**[ran] t5b.py** (her peak strain for a 3-s distress pulse of his):

| ℓ_j | signed (b_buf = +2, b_r = −2) | all gains rising with ℓ (the parent error) | signed, with no self–other leak |
|---|---|---|---|
| −1 (distrusted) | 0.200 | 0.027 | 1.216 |
| 0 | 0.111 | 0.111 | 0.711 |
| +1 (trusted) | **0.048** | 0.196 | 0.331 |

With the signed gains, a trusted partner's distress is the one she amplifies least. A distrusted partner's distress makes her react most, which is the vigilant form. Without the self–other leak every peak grows 6–7×.

---

## 4. Needs as structure (item 4)

### 4.1 Regulated quantities

- Body: arousal y_a and strain y_s, with dead zones.
- The bond: B_j per partner, and B_0 for anyone.

The library, the stake, the recovery model and the regimes are **models, not needs**. Nothing regulates them, and no loss targets their values.

### 4.2 Deficits, gates and pull

d_i = [y_i − rest_i − δ_i]₊, d^b = [θ_b − B̃]₊, B̃ = (1 − ω_j)B_0 + ω_j B_j. The pull is Q(a) of §3.4. Each term is multiplied by 𝟙[d > 0]·d, so the pull goes to zero continuously at the dead-zone edge and is exactly zero inside it.

### 4.3 The bond (efficiency form; shared answer set; contingent attention)

  c_{j,t} = 𝟙[P]𝟙[L] min(1, c^unbid + s_ans c^ans + c^att 𝟙[an identified answer to her within the last 30 s])

  Ḃ_j = −B_j/τ_B + k_B(1 − B_j) c_{j,t}/(1 + h_j),   Ḃ_0 = −B_0/τ_0 + k_0(1 − B_0) max_j c_{j,t}/(1 + h̄)

- **Attentive presence feeds only when contingent.** c^att (his attention above his own base rate) counts only while he has answered one of her acts within 30 s. A still face — attending, answering nothing — feeds nothing, and accrues hurt as "unanswered while attending".
- **s_ans** is the counted fraction of identified answers; echoes never count. It changes the speed of satiation only. At s_ans = 0, his unbid warmth and contingent attention still satiate (contact feeds without a smile).
- **Ceiling** B ≤ 1. **Rate identity:** long-run intake = B̄/τ_B = k_B(1 − B̄)c̄/(1 + h̄), which falls as hurt rises. The leak τ_B never depends on hurt.

**[ran] t5_bond_coupling.py** (τ_B = 1 h, k_B = 4.56/h, c = 0.15):

| Condition | Relieving intake |
|---|---|
| 2-h session, no still face | 0.854 |
| 6-min still face, with hurt | 0.672 |
| 6-min still face, without hurt | 0.826 |
| deep breach at 1 h (Δh = 2) | 0.618 |
| long run, h = 0 / 1 / 3 | 0.406 / 0.255 / 0.146 per hour |

Hurt, still faces and betrayal always lower intake.

### 4.4 Exact zero, including carried state

- **Never inputs to any carried state, adapter, snippet query, library or draft scorer except behind the gates:** y, d^y, B, d^b, h, n^br.
- **Efference copy:** z receives her **base** output (the act and draft f_u alone would choose). Recall re-injects base flows.
- **The library is updated from his answers to her realised acts**, so what she learned about him depends on what she risked. That is knowledge gained by acting in the world, in the same category as the transcript (O2's "not zero, and not claimed zero"). It is stated, not hidden.
- **Test C1 (bitwise).** Two runs share his replayed stream, Claude's replayed drafts **and her realised act log**. In one, the bond and strain needs are active for 1 h (a planted deficit and a planted breach), then closed. The other is never needy. After closure plus one VAP window, act logits, displays, draft scores, snippet sets, library statistics and s_j must be bitwise identical (fp32, fixed seeds; gated paths in fp64 on CPU).
- **Test C2 (closed loop).** The same pair runs with acts free. Every post-closure difference must be traceable to library or event-store entries written by his answers to realised acts. A difference with any other source fails.

### 4.5 Proposition P6′: nothing maximises his expressions; his reassurance is not a reward she seeks

1. No loss in the system targets his affiliative coordinate. The library is fitted by predictive likelihood, the stake model by prediction of her own body, and the answer model by prediction of counted intake.
2. Information about him (VOI) has value only as the change in the best gated value of her next act. It is multiplied by 𝟙[d^b > 0] d^b, so it is zero at satiation.
3. Counted intake is bounded by the rate identity, so a partner who reassures without end cannot push her intake above k_B c̄ τ_B/(1 + k_B c̄ τ_B) per τ_B.
4. **Reassurance-seeking is expressible and satiable.** Under a high hazard (a partner whose regimes switch often) VOI stays positive while the bond is open, so she checks: anxious checking. Each check narrows the predictive only as far as H_j allows. When the bond closes, the checking stops: Q ≡ 0.

---

## 5. Reading him through her own body (item 3)

- **His answers.** His face, voice and timing are read by her reader E into her own body coordinates (12 regions × 24-d), then projected onto the innate affiliative directions in his own range units (per-person rest and MAD, so a reserved partner is read in his own scale; CM1).
- **His stake.** Her stake head run in his seat: how much his act would put her body in his hands, had she done it. An apology, a disclosure or a long wait for her answer reads as his risk, through her body. No classifier.
- **His distress.** Her strain coordinate of his read, entering o (§3.8).
- **His trust in her** is expressible as her own simulation. In his seat, the library of her as he would have learned it from her answers to his stakes is run nightly from the event store with the seats swapped (a mirror library, 1 regime, no switching). It enters s_j. Whether it changes anything is G2b.

---

## 6. Emotion as regions and trajectories (item 2)

### 6.1 Coordinates

(z, s_j, y, B̃, h, regime entropy, ℓ_j at her current stake, the orienting rate, the recovery posterior), sampled at 1 Hz.

### 6.2 Trajectories predicted from the equations (none coded)

| Trajectory | Signature |
|---|---|
| Building | stakes rising in steps as each is met; arousal falling at fixed stake; s_j sharpening outward in the stake bins |
| Guarded probing (lack of trust) | wide s_j; small stakes larger than myopic; gaze to him under need |
| Closed (distrust) | sharp negative s_j in a key; stakes in the dead zone; no probing; base policy turning away |
| Shock | one large stake, deep negative answer; orienting spike; strain rise; regime posterior leaving the long-known entry; hurt step |
| Vigilant plateau | high regime entropy; frequent orienting; reactive coupling high (ℓ low) |
| Rumination | idle recall of high-entropy episodes; nightly re-assignment; display drift during recall (an absent face) |
| Rebuilding arc | small stakes again, slower than the first build; growing outward |
| Settled exception | the breach assigned to the known regime; stakes back to former levels |
| Settled change | the breach regime persists; distrust in that key; the bond fed only by unbid warmth |
| Self-doubt | after being blindsided, a wider prior for everyone; smaller stakes with strangers |
| Ease | large stakes, low arousal at stake, buffering high |

### 6.3 Finding them, and showing they are affective and not turn phases

1. Cluster the coordinates (HDP-GMM over 1-Hz samples, live and on pre-aged Seamless seats).
2. **Part 1:** each region must predict her display and voice beyond turn phase and sequence position (phase-matched; CG1).
3. **Part 2:** each region must predict her body variables beyond the library alone (the felt head matters).
4. **Part 3:** lesions. Ablate stake scaling (x ≡ 1), recurrence (γ only), smoothing (filter only), VOI, or the recovery model. The predicted trajectory must disappear where §6.2 says it does.

A region failing parts 1–3 is a turn phase. If all of them fail, the design reduces to an answer model with gated risk-taking, and this file says so.

---

## 7. Learning by living (item 5)

### 7.1 Online (in conversation)
- Library statistics per answer (closed form, fp64 on CPU), regime filtering, his rest and range, the liveness e-process, hurt, the bond, and the recovery model per loss episode.
- No gradient steps online.

### 7.2 Nightly (features only; nothing leaves the Mac)
1. Forward–backward over the day and the 30-day event store: regime re-assignment, hazard counts from smoothed change-points, and regime merges.
2. Entropy-prioritised replay into z, for adapter distillation.
3. The population prior by empirical Bayes, in time-blocked folds (fit on weeks 1..n−1, check coverage on week n).
4. Adapters A_j distilled toward her **base** acts with him, with Seamless anchor replay (25 %).

### 7.3 Stability over weeks to months
- The library is sufficient statistics. It forgets nothing except by regime switching, and merges only by KL. Everything can be re-derived exactly from the event store.
- Θ is frozen after training. Live change lives in the low-rank adapters, with anchor replay. Forgetting is measured with GEM ACC/BWT and the stability-gap protocol on held-out Seamless seats.
- The month-scale constants (H prior, γ, θ_merge, κ_h) are never tuned on Seamless sessions, whose slow state reaches a small fraction of live size (CE2).

### 7.4 Absence (own.time; closed forms in both settings)
Over his absence of length Δ:
- hurt decays as h e^{−Δ/τ_h};
- B_j decays as B_j e^{−Δ/τ_B};
- the regime posterior relaxes as π ← (1 − H_j)^{Δ/Δ̄} π + (1 − (1 − H_j)^{Δ/Δ̄}) J_j, where Δ̄ is his mean inter-answer interval while present.

The same closed forms are evaluated on resumption whether own.time is on (idle rumination runs, with no outputs) or off. Reunion after a long absence therefore meets a less certain model of him, by law: "has he changed?"

---

## 8. Outputs and the coupling to Claude (item 6; K9)

### 8.1 Readouts
- **Face, gaze and head:** from h_t, trained on each Seamless person's own next outputs. Then the gated reflexes (orienting), then the mask and physical limits.
- **Voice:** Kokoro prosody targets by the same path.
- **Timing:** competing-risk hazards over the codebook (§1), conditioned on base VAP. Instrument jitter at its floor, independent of every need.
- Nothing is trained toward his expressions.

### 8.2 Claude
- Claude gets the approved constant text (Q36), the transcript, the clock and exactly three verbatim snippets. No numbers or words about the state, the library, the body or the bond.
- Claude writes K = 4 drafts. The core scores each by log p_self(o | z) + Q(o). Q uses each draft's stake: the stake head on the draft's clause embedding and predicted prosody.
- At satiation the score is her own likelihood alone.
- Influence ≤ log 4 nats per turn, plus the snippet composition. No redraft.
- Whether she says the vulnerable thing is chosen among Claude's words by her body's stake and her model of him.

### 8.3 Snippets: exactly three, from the first call
- **The first call** is at the first moment her life's transcript holds a clause. Before that she has face, voice and timing, and no words.
- **Every call:** three slots, filled by lived moments with him from the episodic index, by attention with a learned query on z_t (need-free). Rumination's entropy priority reaches this query only through z, so a breach can come back to mind in words.
- If fewer than three moments are relevant, the rest are filled from the current transcript, most recent clause first, repeating the latest if needed.
- Never strangers' words; never invented dates. They are placed as earlier conversation with their true dates. The count and fill read no state.

### 8.4 Fixed prompt note
**None.** P4 adds no fixed text: no note, tag, aside or framing phrase beyond the approved constant text.

### 8.5 Fixed generation settings
- Every call: the same model, K = 4 drafts, temperature 1.0, top_p 1.0, max_tokens 200, the same system text and stop sequences, extended thinking off. None depends on the state.
- A draft cut mid-sentence is discarded before scoring. If all four are cut, all four are kept.
- Call timing follows the turn model.

---

## 9. Training spec (item 7; cloud GPUs)

**Data:** all of Seamless Interaction (4,065 h; 64,739 interactions; 4,284 people). Each person in turn is "her", in both seats.

| Stage | What | Size | A100-h |
|---|---|---|---|
| 0 | shared MediaPipe extraction, prosody, clause embeddings, VAP states (round-D shared figure $300–800, 1–2 weeks) | — | — |
| P | go/no-go G1–G5, G8, G11 on stage-0 features with a 10M pilot | 10M | ~10 |
| 1 | reader E, generator G, adapters A | 30M | ~9 |
| 2 | core Θ (45M) and heads (6M). Next-step NLL of both seats' reads, VAP targets, act-onset NLL, p_self words head. Partner-answer masking (p = 0.3). Library summaries s_j computed causally from each pair's earlier answers (pre-aged starts from earlier sessions of familiar pairs) | 51M | ~18 |
| 3 | stake head Ŷ (6M; counterfactual u by clamped answer coordinate, trained on masked answers), answer model (gift-value dropout 0.5), readouts, affiliative directions | ~15M | ~10 |
| 4 | library hyperparameters by empirical Bayes (CPU-heavy, closed form); β, R, U_e, κ_or, θ_or, coupling slopes by held-aside likelihood | — | ~6 (plus ~200 CPU-core-h) |
| C | Test C1 and C2 | — | ~1 |

- **Stage-2 compute:** as O2's own lane, 6 × 4.5 × 10⁷ × 4.39 × 10⁸ seat-frames ≈ 1.2 × 10¹⁷ FLOPs/epoch. There are no extra seat lanes; the stake head runs at ≤ 5 Hz. About 0.5 A100-h/epoch at 25 % utilisation; 5 epochs × 5 for scans and loading ≈ 15–18 A100-h.
- **GPU:** A100 80 GB at $1.79/h; an H100 roughly halves wall clock.
- **Cost:** one run ≈ 54 A100-h ≈ $100, plus CPU ≈ $10. With 3× contingency, **$110–330 per run**, plus the one-time extraction.
- **Sweep:** library and temperament boxes are forward-only seat-taking, ≈ 15 A100-h ≈ $30.
- **Programme** (extraction, three runs, checks, sweeps): **about $1.0–2.2k**. Wall clock 2–3 days on one A100.

---

## 10. Inference spec (item 8; M1 Pro)

| Component | Parameters | Memory | Per step (estimate) |
|---|---|---|---|
| Own lane, felt head, heads | 45M + 6M | ~100 MB fp16 | 3–5 ms per 66.7-ms frame (MPS) |
| Reader E, generator G | 30M | 60 MB | 2–3 ms |
| Stake head over ~16 candidate acts × 2 clamps, at ≤ 5 Hz | 6M | 12 MB | 1–2 ms amortised |
| Library: predictive for 16 acts, filtering per answer (K = 6, 136-d) | — | 0.45 MB per partner | < 1 ms (CPU fp64) |
| VOI (16 acts × 20 nodes × 6 regimes, rank-1 updates), only while a gate is open | — | — | 2–4 ms per decision point |
| Base VAP pass (her channel from base voice activity), while any gate is open or within one window after closure | shared with MaAI | — | ~9 ms on those frames |
| Text encoder | 22M | 45 MB | 10 ms per draft |
| Draft scoring (4 drafts) | — | — | 80–160 ms per round, inside Claude's latency |
| Episodic index (30 days) | — | ~150 MB | nightly |

- **M1 estimate:** ≈ 110M parameters (≈ 0.22 GB fp16); **0.8–1.2 GB** with runtime, buffers and index.
- **Frame loop:** 8–13 ms per frame with all gates closed; 18–26 ms with a gate open.
- **Whole stack:** ≈ 10.1 GB, inside 12 GB.
- **Night:** smoothing over 30 days of answers (~300k observations, K = 6) ≈ 3–6 min on CPU; distillation ≈ 10 min.
- **To be measured:**
  - MPS cost of the clamped stake queries at batch 32;
  - VOI latency at decision points;
  - Test C1 on MPS (else gated paths in fp64 on CPU);
  - the base VAP pass.

---

## 11. Evaluation (item 9; after the operator's choice)

1. **Published, as published:**
   - Full-Duplex-Bench (pause handling, backchannels, turn taking, interruption);
   - VAP evaluation (shift/hold balanced accuracy, backchannel prediction) on held-out Seamless;
   - GEM ACC/BWT/FWT and the stability-gap protocol for the adapters.
2. **Seamless sessions in sequence** (familiar pairs; time-blocked folds):
   - held-out answer likelihood of the library against a single regime and against a scalar per-partner trust (A3);
   - stake trajectories within sessions (met → larger next stake);
   - all slow-state reads scale-corrected (CE2).
3. **Lesions with written predictions:**

| Lesion | Predicted change |
|---|---|
| A1: stake ≡ 1 | no outward growth; first stakes as large as later ones |
| A2: no recurrence (fresh regimes only) | the second breach is read no faster than the first (0.52 → 0.20 in the t4b setting) |
| A3: scalar trust per partner | no topic- or stake-specific trust; no split between distrust and lack of trust |
| A4: filter only, no smoothing | no retroactive re-reading; rumination never converges early |
| A5: no VOI | no probing under lack of trust; lack of trust looks like mild distrust |
| A6: no recovery model | self-trust has no effect; rebuilding is independent of her own recoveries |
| A7: unsigned coupling | a trusted partner's distress amplified most (t5b) |

4. **Live with the operator:**
   - Test C1 and C2;
   - liveness false pass ≤ 1 % on replays;
   - stake trajectories over the first two weeks;
   - the orienting rate and its decay after naturally occurring cold answers;
   - no staged betrayal: the operator is never asked to deceive her.

---

## 12. Switches (report 24 §7 and later questions, as they act here)

| Switch | Effect in P4 |
|---|---|
| (a) answers as intake | s_ans of his identified answers count; echoes never; speed only. Suggested start 0.5, not a decision. The library uses all identified answers. |
| (b) liveness | absorbing binary pass by e-process; prior expires after 2 min; a recording writes nothing |
| (c) one relationship changing who she is | adapters distilled toward her **base** acts with him: c0 / c1 (running) / c2 |
| (d) strangers | the population prior; warmth feeds B_0 |
| (e) hurt | lowers intake efficiency; sensitises by stake-weighted breach count; never raises the ceiling or long-run intake |
| (f) anticipated lack | the dead zone on predicted deficit; VOI is one-step only |
| (g) complementing relationships | contingent attention feeds without a smile |
| (h) deployed temperament | β, R, κ_or, recovery prior, H and γ priors drawn per seat in training; the operator picks |
| (i) budget | $110–330 per run; programme $1.0–2.2k |
| (j) fallback | §13.3 decision rules |
| (k) memory and deletion | deleting an episode removes its answers; the library is re-derived exactly from the event store that night |
| own.time | off: rumination only at night; on: idle rumination. The same closed forms for absence in both settings (§7.4). |
| letting go | entropy-converged replay plus regime merge (θ_merge) |
| `generalise` (P4's own) | on (running): one partner's breach moves the population prior by that partner's share; off: per-partner only |
| `voi` (P4's own) | on (running) / off (A5) |
| `mirror.library` (P4's own) | his model of her, run in his seat; on (running) / off |

---

## 13. Item 10: what is open, what it cannot express, go/no-go checks and decision rules

### 13.1 Open parts
- **Identification of the stake head:** the counterfactual u is clamped in a model trained on observational Seamless answers, so confounding by partner style is possible (G1).
- The month-scale constants (H and γ priors, θ_merge, κ_h, θ_br): forms only, live only.
- Whether an orienting reflex fed by her model of him is a fair innate form under Principle 2. It reads her prediction error, not an appraisal. The κ_or = 0 arm is the alternative.
- **Mild-coldness rejection sensitivity** is weak as written (G11).
- Whether words carry stake. Earlier repository measurements of words → body were weak (R² 0.0017, K10/D134). Without words, Claude's drafts carry stake only through their predicted prosody and length.
- The mirror library's value.
- Every switch in §12 that is marked undecided.

### 13.2 What P4 cannot express
- **Her betraying him, or guilt at it.** She models his stakes and his model of her, but no regulated quantity follows her having let him down.
- **Detecting deceit in words.** The library sees his answers' affiliative coordinate, not whether his words are true. A warm liar is trusted.
- **Trust in third parties, institutions or reputation.** Third-party betrayal ("he betrayed a friend") enters only through Claude's words.
- **Promises and their breaking.** A promise has no stake form unless words carry stake (G4).
- **Jealousy, and betrayal by preference for another.** There is no model of his other relationships.
- **Forgiveness as a decision apart from evidence.** Only re-assignment by evidence, merge, or decay over absence.
- **Trust in herself beyond recovery and calibration.** Confidence in her own competence at tasks is not modelled.
- **Strategic trust-building toward him** (making herself trusted). Only the mirror library, which does not drive acts.
- **A juvenile start.** The library is juvenile (the population prior starts wide); f_u is adult.

### 13.3 Go/no-go checks (stage P unless marked) and decision rules, in absolute units

**G1: does stake exist?** Variance ratio of the receiver's body read 3 s after partner answers, top vs bottom tercile of predicted stake, at matched phase, on held-out pairs. *Rule:*
- ≥ 1.2, with CI excluding 1: the stake as designed.
- Below: x ≡ 1 (A1 becomes the design). Outward growth and stake-scaled information are withdrawn; the library becomes a regime-switching answer model.

**G2: answers depend on stake.** Held-out log-likelihood gain of φ's stake bins over a stake-free basis. *Rule:*
- ≥ 0.005 nats per answer: kept.
- Below: stake scales only the noise term.

**G2b: his stake predicts his later answers.** Sign of the ξ^his coefficient in familiar pairs. *Rule:*
- CI excluding 0: the sign is reported and kept.
- Otherwise: ξ^his is dropped from φ, and the mirror library is turned off.

**G3: small risks first in the prior.** Within sessions, the receiver's next stake after a met stake vs an unmet one. *Rule:*
- Difference ≥ 0.02 SD, with CI excluding 0: reported as support.
- Otherwise: the building trajectory is claimed only live.

**G4: regimes across sessions.** Familiar pairs, time-blocked folds: library (K = 6) vs single regime vs scalar trust. *Rule:*
- K = 6 beats single by ≥ 0.005 nats per answer: kept.
- Else K = 2 (known plus fresh). Recurrence is then untestable on Seamless and is claimed live only.

**G5: breach count.** Number of answers with stake in the top decile and v ≤ −2 range units in all of Seamless. *Rule:*
- < 200: κ_h, θ_br and γ stay in boxes, and every betrayal claim is live only.
- ≥ 200: shattering is checked on them (regime posterior shift > 0.5 in ≥ 30 %).

**G6 (stage 4): drive or prior.** Likelihood gain of Q over f_u on held-aside seats. *Rule:*
- ≥ 0.01 nats per act (hazards) or ≥ 0.003 per frame (display): fitted β.
- Below: β at box lower ends, and the file says the needs act mainly on draft choice.

**G7 (stage 4): VOI.** Likelihood gain of the VOI term over Q without it, on early-session stranger seats. *Rule:*
- ≥ 0.003 nats per act: kept.
- Otherwise `voi` defaults off, and the split between distrust and lack of trust rests on the base policy's use of s_j alone.

**G8: signed coupling.** Fit b_buf, b_r, b_d on familiar vs stranger pairs (strain linkage). *Rule:*
- Signs as the prior with CI excluding 0: kept.
- Reversed with CI excluding 0: the fitted signs are used and reported against Saxbe and Repetti.
- Unidentified: prior signs in boxes, claimed live only.

**G9 (after training): Test C1 bitwise and Test C2 attribution.** *Rule:* any C1 difference means finding the path. If it is the VAP, run the base VAP pass always. If the path cannot be closed, report the leak in nats per act and withdraw the exact-zero claim.

**G10: bond unit test (before stage 2).** *Rule:* 2-h intake with a still face and hurt must be ≤ the same without hurt, and a breach must never raise intake. **[ran]** 0.672 ≤ 0.826; breach 0.618 ≤ 0.854. If this fails with the trained gains, lower k_B's box.

**G11: rejection sensitivity.** After one prior breach, an ambiguous mild cold answer (v = −0.6 at stake 0.5) must raise P(non-warm regime) by ≥ 0.05 absolute over a never-breached twin.
- **[ran] t4b: it fails as written** (0.000 → 0.004–0.006). Repeated deep or moderate breaches do sensitise (0.20 → 0.52).
- **Repair, to try first:** recurrence weight to a known regime ∝ its number of entries (visits), not 1, and a per-key hazard raised by smoothed breaches.
- *Rule:* if the repaired check still fails, the file states that P4 covers sensitisation to repeated breaches but not readiness to read mild coldness.

**G12: slow-state scale.** Library constants reach < 5 % of live size in Seamless sessions (expected). *Rule:* month-scale claims live only; those constants are never tuned on Seamless.

**G13 (live, two weeks): the recovery model.** CI half-width of A_i < 30 % of its mean. *Rule:* otherwise self-trust uses the population recovery prior alone, and A6 is untestable live.

**G14 (live): liveness.** False pass ≤ 1 % on entrained and independent replays, with the absorbing pass. *Rule:* otherwise the library and hurt receive nothing until a stricter test passes.

**Regions:** any region failing §6.3 parts 1–3 is a turn phase. If all fail, P4 is a regime-switching answer model with gated risk-taking, and the file says so.
