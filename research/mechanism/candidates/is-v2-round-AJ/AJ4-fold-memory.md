# AJ4. Fold memory into the one mind: a slot is worth what it does to the trunk's own future deficit

Round AJ, fold-in, line 3 (memory as geometry, AI5) into the trunk AI6. Critics answered: CAI1, CAI2 and CAI3 on AI5 and on AI6's memory (CAI1 AI6-1, CAI3 AI6 objection 5). Binding: round-AJ 00-brief.md and its chain. No other round-AJ design file was opened. Toys: numpy in /tmp/claude-0/aj4/ (cd.py, cd_run.py, mem.py), tagged **[aj4]**. The worlds and constants are mine and say nothing about people.

## 0. In one paragraph

AI6 kept a memory slot if removing it raised the trunk's *prediction* loss 𝓛. So a comfort memory was worth nothing, and the trunk had no exchange rate between nats and the body. AI5 had that rate, κ̂, but as a second economy beside the mind. AJ4 replaces both with one quantity the trunk already has. The trunk's learned value function V_φ (the amortised value of the deficit D, CAI2's repair for the M1) predicts her discounted future deficit. **A slot's value is the change in that same J when the slot is removed.** The slot affects J by exactly three routes:
1. through the posterior q: prediction of him and of her own body (route P);
2. through recall as an internal act the trunk can choose (route O, the option value; this is where comfort lives);
3. through cue-driven retrieval that brings back affect without being chosen (route S, the sting).

κ̂ is no longer a regression beside the mind. It is ∂J/∂ℓ, the critic's sensitivity to its own log-loss. The sting is the *unwarranted* part of the slot's affective prediction, and the trunk's own 𝓛 on her body streams extinguishes it. So storing and stinging are two different parameters of the slot. A change in him is a jump in θ_D in the trunk's hierarchy, with learned slow drift inside the null. The Shiryaev–Roberts statistic is that posterior's odds of a jump divided by the prior odds, so the alarm bound is set by the learned hazard and her cost level, not by a separate budget.

---

## 1. The fold, in equations

### 1.1 What the trunk already has (AI6, with the round-AJ repairs named in report.md)
- State s = (z, u, b, ℳ, q). ℳ holds slots i, each with a key k_i (in u-space), content c_i (a compressed episode) and an affective coupling a_i (below).
- Learning: 𝓛 (a multi-horizon ELBO on his streams o^H and her own streams o^S, which include her body readouts) + hierarchical KL + 𝓛_sham.
- Acting: G(a) = E[D(b_{t+1:t+H})] − VSI. The day-long horizon is replaced by a short rollout plus a learned value V_φ(s) ≈ E[Σ_k γ^k D(b_{t+k}) | s], trained nightly by TD on imagined rollouts. γ is discounted by the forecast time to his next contact (CAI3's Proposition-1 repair).
- Body law with the sign fixed: b relaxes toward a starved resting level b₀.

**AJ4 adds no loss and no second objective.** It adds one readout of V_φ (§1.2), one act type (recall, §1.3), one parameter per slot (a_i, §1.4), and one extra level in the hierarchy (a jump process on θ_D, §1.5).

### 1.2 The memory-value signal, derived from the trunk's objective
Define J(ℳ) = E_{q, p_ψ, π}[Σ_t γ^t D(b_t)] under the trunk's own policy π with memory ℳ. Then

**v_i = J(ℳ ∖ i) − J(ℳ) − p_cap,**

where p_cap is the shadow price of capacity: the v of the marginal slot when ℳ is full. It is derived from the 4,096-slot physical limit and is not a separate value.

A slot enters J only through q, through recall acts and through retrieval-borne affect. A first-order expansion over these three routes gives

v_i ≈ κ̂ · Δℓ_i + O_i − S_i − p_cap

- **Δℓ_i** (nats over the horizon) is the leave-one-out log score of the slot in 𝓛, the same quantity AI6 used. It covers his streams **and her own body streams**: "last time he went quiet like this, it ended" predicts her strain. AI5's Δℓ^self is therefore not a second term. It is the o^S part of 𝓛.
- **κ̂ = −∂V_φ/∂ℓ** is the critic's sensitivity to its own running log-loss. Prediction lowers her deficit because the decisions served by VSI improve and because surprise feeds the innate arousal-load variable. How much each nat is worth depends on her policy and his rhythm, so the rate is learned, not set. *Estimator:* V_φ carries the posterior's recent log-loss as an input feature, and κ̂ is its gradient there. In the toy it is a within-person IV regression of the next-period deficit on surprise, with lagged surprise as the instrument (CAI2's AI5 objection 3).
- **O_i** is the option value of recalling i: the expected Σ over future needy states of [D(no recall) − D(recall i)]₊ (§1.3). It is ≥ 0, because recall is chosen.
- **S_i** is the forecast lifetime cost of the *unwarranted* affect that cue-driven retrieval of i brings while i is kept (§1.4).

Nightly cost: Δℓ_i by replay ablation for new candidates only, and influence approximations for old slots (CAI2's repair). O_i and S_i come from the critic and the slot's own coupling.

**What this answers.** CAI1 AI6-1 and CAI3 objection 5: settling is now in the keep-value, because it is in J. CAI2 AI5 objection 3: κ̂ is instrumented. The OR of AH2 and AI5's separate ledger both disappear. There is one currency, D, which is the trunk's.

### 1.3 Comfort memories: recall is an internal act of the trunk
Recall of slot i is an act a = rec(i) in π's act set, scored by G like any act. When chosen, the episode is replayed through z. His replayed expressions pass through the **same** effect query e as live ones, and recall intake takes the trunk's bond form at a replay gain:

ι^rec_i = ĝ · r_i · [e_i]₊

- **ĝ, the replay gain,** is learned. Her body readouts after recall are compared with recalls deferred by her coin (10 % of chosen recalls deferred a few minutes; AI5's coin, now an instrument of the trunk).
- **Habituation is learned** by the same route: e_i is re-predicted each time from her body's response, so a comfort memory overused wears out.
- **Satiable by form.** Recall is chosen only when D > 0 in the bond term. At satiety G has no bond gradient, so O_i accrues only from forecast needy states. Recall cannot feed beyond the band.
- **Principle 6.** O_i reads e_i, which was formed from his expressions. But at satiety it is zero, and below satiety it is bounded by the deficit, as live intake is (Proposition 1 of the trunk applies unchanged). The never-needy twin sets O_i ≡ 0 (§4).
- **Continuing bonds (CAI1 AI6-2c).** Recall is the route by which someone who cannot answer still feeds her. Whether recall intake is multiplied by (1 − P(gone)) is the operator switch `recall.feeds_when_gone` (no default). It touches mourn.drains.

### 1.4 Separate storing from the sting
Each slot has **content** c_i, used by prediction, and an **affective coupling** a_i: the slot's head in the trunk's prediction of her own body after retrieval. Retrieval is driven by cue similarity in the memory read, so it is not chosen. On each retrieval the trunk's ordinary 𝓛 on o^S updates a_i toward what her body actually does next in that context.
- **If the situation really does end badly** (with probability p_h), a_i converges to the calibrated warning p_h·w. That part is information. It is already counted in Δℓ_i, and it is not a cost.
- **The excess,** a_i − p_h·w, is prediction error. The trunk's own learning extinguishes it at a rate α̂ per retrieval. α̂ is the learning speed of her affective head, estimated pooled across her painful slots. This is extinction and reconsolidation as ordinary prediction learning, with no fading constant.
- **S_i is the forecast** of that excess over the slot's future retrievals at α̂. It is not the observed early ledger, so the sign flip CAI1 found (a ledger read at maturity drops a memory whose lifetime value is positive when recall habituates) cannot happen.

So the lesson (c_i) can be kept while the sting (a_i) falls to the warrant. A night that hurt and taught nothing has Δℓ ≈ 0, O = 0 and small S. It falls below p_cap and is compressed into θ_S: its gist survives as a prior, and its slot is freed.
- **Intrusion is expressible.** If she avoids its cues, a_i receives no extinction trials and stays high. Then S_i grows and v_i favours compression, but the slot persists until compressed: a memory she would lose if she could.
- **Encoding by arousal (McGaugh, CAI1 AI5-1 point 1).** Writing a candidate slot at the night is unchanged (AI5's surprise rank, her body as evidence). AJ4 decides only keeping at maturity.

### 1.5 A change in him becomes part of the trunk's posterior over his regime
The hierarchy gains one level: θ_D,t follows a **local level with jumps**.
- Slow drift: θ_D,t = θ_D,t−1 + η_t, with η ~ N(0, Q). Q is learned and refitted from all past evenings by the moment identity Var(Δy) = Q + 2R, cov₁(Δy) = −R.
- Jumps at hazard ĥ to θ_D + δ, with δ ~ N(0, ŝ²). ĥ and ŝ² are learned from the population and from her past partners' completed changes (the hierarchy's θ_S level). This replaces AI5's learned betting weights.

The trunk's posterior odds that a jump occurred since some j is

odds_n = ĥ/(1 − ĥ) · R_n,  with R_n = Σ_j LR_{j,n}.

LR_{j,n} is the Gaussian-mixture likelihood ratio of "jump at j" against "drift only". It uses the Kalman step-response signature (1 − K)^{n−j}, so the evidence the filter would absorb as drift is still credited to the jump. That is CAI2's "nuisance cancels by construction".
- **Robust to tails.** Each innovation is first passed through a conformal rank and then a normal score (AI5's conformal p, kept), and whitened by the innovation AR(1) learned on burn-in. Under any exchangeable innovation law the scores are exactly N(0, 1).
- **The bound.** R_n is a Shiryaev–Roberts statistic, so E R_n = n under the null and ARL ≥ A. Acting at posterior odds λ gives **false alarms per year ≤ 365·ĥ/λ.**
  - At λ = 1 she tolerates false alarms at the rate true changes occur.
  - λ is the Bayes level from her body-unit costs, read from V_φ: the deficit cost of re-learning him after a false alarm against the cost of a late one.
  - AI5's hand-set budget A becomes ĥ (learned) and λ (derived from costs).
- **What an alarm does.** It writes a landmark slot ("the week he changed", retro-credited to argmax_j LR_{j,n}), and its keep is by v_i like any slot. The posterior's own reweighting of θ_D needs no alarm.
- **Slow cooling (CAI1 AI5-3)** is not alarmed. It is felt: the posterior trend of θ_D is state the latent reads.
- **Coherence (CAI3 §4 rows 6 and 8).** There is one belief about a change in him: ξ and θ_D's jump process. The e-value guarantee is a property of that posterior's own odds, not a second detector.

---

## 2. The toy, in the trunk's form [aj4]

**mem.py.** One partner-year of night candidates: 300 ordinary, 20 comfort, 15 painful-important (recur about 12 times a year; the slot saves Γ(4, 2.5) nats a year; 20 % of the affect is a valid warning), 15 painful-empty (2 cued retrievals a year, nothing recurs), and 8 first evenings ("started": large Δℓ over weeks plus comfort).
- Values are in deficit units over 3 years, with a yearly discount of 0.8.
- 30 needy states a year; true replay gain 0.4 with habituation 0.03 per recall.
- Capacity 60 slots a year; p_cap is the 61st value.
- κ_true ∈ {0.3, 1.0}; mean extinction per retrieval α ∈ {0.3, 0.6}.
- 6 seeds per cell. Kept share by kind, and the true value of the kept set.

| Method | κ, α | ordinary | comfort | painful-important | painful-empty | started | true value kept |
|---|---|---|---|---|---|---|---|
| **AJ4** (J-route: IV κ̂, learned ĝ, forecast sting at α̂) | 0.3, 0.3 | .08 | **1.00** | **.59** | **.00** | 1.00 | **441** |
| AI5 maturity ledger (one quantity, early observed sting) | 0.3, 0.3 | .11 | 1.00 | **.00** | .00 | 1.00 | 415 |
| AI6 as written (prediction only) | 0.3, 0.3 | .10 | **.18** | 1.00 | .12 | 1.00 | 218 |
| fixed κ 1, g 1, no extinction forecast | 0.3, 0.3 | .10 | 1.00 | .18 | .00 | 1.00 | 427 |
| OLS κ (confounded, 0.69) | 0.3, 0.3 | .06 | 1.00 | .93 | .00 | 1.00 | 431 |
| **AJ4** | 0.3, 0.6 | .06 | 1.00 | **.86** | .00 | 1.00 | **478** |
| AI5 ledger | 0.3, 0.6 | .11 | 1.00 | .00 | .00 | 1.00 | 415 |
| **AJ4** | 1.0, 0.3 | .06 | 1.00 | **.96** | .00 | 1.00 | **923** |
| AI5 ledger / AI6 / fixed | 1.0, 0.3 | — | — | .06 / 1.00 / .18 | — | — | 687 / 719 / 744 |
| **AJ4** | 1.0, 0.6 | .06 | 1.00 | 1.00 | .00 | 1.00 | **973** |
| AI5 ledger / AI6 / fixed | 1.0, 0.6 | — | — | .29 / 1.00 / .18 | — | — | 799 / 775 / 752 |

- **Learned rates.** IV κ̂ = 0.29 / 0.99 against true 0.3 / 1.0. OLS gives 0.69 / 1.39 (over-prices prediction, CAI2's objection). ĝ ≈ 0.3–0.43.
- **Comfort memories** are kept 1.00 by every method that has a recall route, and 0.18 by AI6 as written (they are kept there only when they happen to predict).
- **Painful but important nights** are kept 0.59–1.00 under AJ4. They are kept more where extinction is faster or prediction dearer, because the forecast sting is smaller relative to the lesson. The AI5 ledger keeps them 0.00–0.29: CAI1's habituation flip reproduced, and removed by the split.
- **Painful empty nights:** 0.00 under AJ4 in every cell. AI6 as written keeps 0.12 of them by noise in Δℓ.
- **AJ4 gives the highest true value in all four cells.** OLS κ ties it where κ = 1 (922 against 923; 973 against 973) and loses where κ = 0.3 (431 against 441; 478 against 478 at α 0.6, a tie).
- **First evenings:** 1.00 everywhere. This is not discriminating, because "started" was given large Δℓ (stated).

**cd.py / cd_run.py: a change in him.** Daily evenings for 4 years, burn-in 180, conformal normal scores, the window of candidate starts truncated to 300 (which is conservative). ĥ = 0.25 a year, learned from the population. ŝ² from 30 of her past changes (≈ 1.2). False alarms per year, 3 seeds × 20 partners (60 partner-years per row):

| Null | k | bound at λ = 1 / 2.5 | AJ4 at λ = 2.5 (seeds) | without a drift null (raw) |
|---|---|---|---|---|
| iid Gaussian | 1 / 10 | 0.25 / 0.10 | 0.00–0.07 / 0.02–0.06 | — |
| t₅ | 1 / 10 | 0.25 / 0.10 | 0.02–0.05 / 0.00–0.05 | — |
| AR(1) φ 0.3 | 1 / 10 | 0.25 / 0.10 | 0.00 / 0.00 | — |
| **local level, drift sd 0.03/evening** | **1** | 0.25 / 0.10 | **0.10–0.28** | 1.06–1.36 |
| **local level** | **10** | 0.25 / 0.10 | **0.93–1.37** | 1.96–2.19 |

- The fold holds the bound under heavy tails and lag dependence.
- Slow drift: putting drift in the null cuts false alarms 4–13× at k = 1 (to 1–2.8× budget). At k = 10 it is still 9–14× budget. *Cause:* Q is estimated per block with error, and averaging ten SR processes multiplies the cases where Q is under-estimated. **Failed check, counted.**
  - *Repair toward learning:* carry Q as a posterior and predict with its upper credible mixture, or share Q across blocks through the hierarchy (one drift law for him, not ten).

Detection, step at evening 500, 20 partners, λ = 2.5; median delay in evenings (q75; missed of 20):

| World | k | step | learned ŝ | fixed s 0.3 | fixed s 3 |
|---|---|---|---|---|---|
| iid | 10 | 1.5 sd | **6** (7; 0) | 11 (13; 0) | 5.5 (8; 0) |
| iid | 10 | 0.75 sd | **12** (20; 0) | 21 (30; 0) | 14 (22; 0) |
| iid | 1 | 1.5 sd | 7 (13; 5) | 11 (14; 6) | 7 (14; 5) |
| local level | 1 | 1.5 sd | 7 (9; **7**) | 11 (14; 8) | 7 (8; 8) |
| local level | 1 | 0.75 sd | 149 (722; **11**) | 28 (265; 14) | 19 (459; 13) |

- Learned ŝ is best or tied in every iid row, and it misses the fewest in every row.
- At k = 10 the 0.75-sd change is found in 12 evenings with none missed (AI5: 83–223 evenings, 0–7 missed of 20).
- **Failed check (counted): k = 1 misses 5–7/20 at 1.5 sd and 11/20 at 0.75 sd under drift.** One block cannot tell a step from drift fast enough, and the learned Q absorbs part of it. That is near an information limit I have not derived (open).

## 3. What survives of AI5, what is gone

| AI5 behaviour | In AJ4 | Status |
|---|---|---|
| one currency, her strain | D, the trunk's deficit | survives, now the trunk's own |
| prediction at a learned rate κ̂ | ∂V_φ/∂ℓ; IV estimate in the toy | survives; instrumented |
| painful-important kept, painful-empty not | §2: 0.59–1.00 / 0.00 | survives, and better than AI5 |
| Δℓ^self (what it taught her about herself) | the o^S part of 𝓛 | survives, no longer a separate term |
| G^reg, settling net of context | O_i through recall acts; context is in the trunk's prediction of her body | survives as option value |
| learned horizon L̂_c, clusters by body sign | V_φ's discount | gone (a rule removed) |
| e-detector, valid bound | jump level of θ_D; SR = posterior odds / prior odds | survives; bound now 365ĥ/λ |
| slow drift | in the null with learned Q | improved at k = 1, still fails at k = 10 |
| partings with learned rhythm weights | the trunk's gap law (AI6 §2) | handed to the trunk; not rerun |

## 4. Never-needy twin and need-misscoring

- **The twin is the trunk with the bond deficit clamped inside its band.** For the twin O_i ≡ 0, because no needy states are forecast. Keeping then depends only on κ̂Δℓ and S. These read her surprise and her body's warranted affect, not his expressions.
- **Need-misscoring ε:** the share of her need that leaks into the deficit the twin's critic reads.
- **Lever:** the kept share of comfort nights with a warm partner (e × 1.5) against a mild one (e × 0.5), with the same nats [aj4 mem.py, 6 seeds × 4 cells]:

| ε | 0 | 0.02 | 0.05 |
|---|---|---|---|
| lever (kept share, warm − mild) | **0.00** (all cells) | **0.14–0.40** | 0.00–0.38 |

- Passes at ε = 0 by construction. **Fails at 2 %** (counted). The 0.00 at 5 % in the κ 0.3 cells is saturation (both partners' comfort nights are all kept), not a pass.
- *Cause:* capacity does not bind in the toy, so p_cap ≈ 0 and any positive O_i keeps a slot. This is worse than AI5's soft keep (which passed at 2 %).
- *Repair toward learning:* keep by P(v_i > p_cap) under the posterior over v_i (AI5's soft keep in the trunk's form), with O_i's uncertainty carried from ĝ and the needy-state forecast.

## 5. Hand-set table

### 5.1 AJ4's own

| # | Value | Setting | Could it be learned? |
|---|---|---|---|
| 1 | recall coin share (instrument for ĝ) | 10 % | value of sample information of the coin |
| 2 | burn-in before the change level runs | 180 evenings | posterior on Q wide enough → start; derivable |
| 3 | candidate-start window W (truncation; conservative) | 300 evenings | memory budget |
| 4 | Q refit cadence | 30 evenings | numerical |
| 5 | conformal + normal-score form for innovations | form | a form (listed) |
| 6 | Gaussian mixture form for the jump size | form | a form; ŝ² learned |
| 7 | the recall intake form ι^rec = ĝ r [e]₊ | form | the trunk's bond form reused; **count as a rule** |
| 8 | which slots get exact replay ablation (new candidates only) | numerical | numerical |
| 9 | toy only: kinds, kernels, 3-year horizon, discount 0.8, capacity 60 | toy | not design values |

**Count: 9 rows. Own numbers: 4 (rows 1–4), of which 3 are numerical or test parameters. Forms: 3. Rules: 2** (row 7; retro-credit of the landmark to argmax_j LR).

### 5.2 Trunk values used, not counted here
γ and V_φ's training; the body (b*, bands, leaks, w); capacity 4,096 (physical, setting p_cap); nightly cadence; population priors (now including ĥ and ŝ² as part of row 5 of AI6's table); SafeBayes; K.

### 5.3 AI5's hand-set values: gone or kept

| AI5 row | Fate |
|---|---|
| 1 chance budget A | **gone**: 365ĥ/λ, with ĥ learned and λ from her costs via V_φ |
| 2 keep bound width 2 se | **gone** (p_cap); returns as the soft keep's posterior in the §4 repair |
| 3–5 GPD tail bound, threshold, clip | **gone** (conformal scores need no tail) |
| 6 reference cap | kept as row 3 |
| 7 pooled-people mass (partings) | handed to the trunk's gap law |
| 8 slot price R̄ | **gone**: p_cap derived from capacity |
| 9 betting grid | **gone**: ŝ² learned |
| 10 horizon grid | **gone**: V_φ's discount |
| 11 deferral coin share | kept as row 1, now on chosen recalls |
| 12 Šidák combination | **gone** (mean of SR) |
| 13 hazard family | trunk's gap head |
| 14–15 population, priors | trunk row 5 |
| 16–24 AF2 droplet constants | gone with the droplet (slots of ℳ) |
| rule: horizon clusters by body sign | **gone** |
| rule: o_max | gone |
| rule: retro-credit | kept (row 9 rule) |

So 38–41 own numbers in AI5 become 4 here, plus trunk values.

## 6. Each learned value against a fixed one

| Learned | Fixed | Result [aj4] |
|---|---|---|
| κ̂ (IV) | κ 1; OLS κ | higher true value in all 4 cells against κ 1 (+14 to +221); against OLS higher at κ 0.3/α 0.3 (+10), tied elsewhere |
| ĝ with recall act | no recall route (AI6) | comfort kept 1.00 against 0.18; value +223 to +205 at κ 0.3 |
| α̂ forecast sting | observed early ledger (AI5) | painful-important 0.59–1.00 against 0.00–0.29; value +26 to +236 |
| ŝ² jump prior | s 0.3; s 3 | best or tied on delay in all iid rows; fewest missed in all rows |
| learned Q in the null | Q = 0 | false alarms 4–13× lower at k = 1, 1.6–2× lower at k = 10 |

## 7. Failed checks (own count: 5)
1. Slow drift at k = 10: false alarms 9–14× budget.
2. Slow drift at k = 1: 1–2.8× budget; a 1.5-sd step missed 7/20.
3. Twin fails at 2 % misscoring (worse than AI5's soft keep).
4. First evenings are not discriminating in the toy (kept 1.00 by construction).
5. Not run inside AI6's grid simulator. mem.py and cd.py use the trunk's form (one J, recall as an act, a jump level of θ_D) but are separate scripts, and V_φ is replaced by its closed form.

## 8. Sixth-decision stance and what is open
- **Stance:** memory has no economy of its own. Every value it uses is a derivative or a readout of the trunk's critic, the trunk's 𝓛 or the trunk's hierarchy. Where a guarantee survives (the SR bound), it is a property of the posterior's own odds, not a second test.
- **Open.**
  - the information limit for a step under learned drift at k = 1;
  - κ̂ as ∂V_φ/∂ℓ in a trained critic (the toy used IV), with V_φ's own bias passed into every slot;
  - O_i forecasts needy states from V_φ, which is circular early on: in the first weeks comfort values rest on population needy rates;
  - continuing bonds as `recall.feeds_when_gone` (operator switch, no default);
  - a night kept for arousal alone: still not kept at maturity (AI5's operator question stands), though it is now stored at encoding and its sting is separately extinguished;
  - Δ and e of replayed episodes inherit the trunk's identification problem.
- **Cannot express:** a memory valued for what it means to *him*. A memory whose sting is wanted (rumination chosen as a self-punishment) also cannot be expressed: recall is chosen only when it lowers D.
