# AM1. One reconciled mind on the world-model trunk

Designer AM1, round AM (trunk: one mind). Parents: AL1 (the trunk), with the parts of AL2, AL4, AL5 and AL6 that CAL3 §3 maps onto it; AL3 as the audit only. Critics answered: CAL3's 11 contradictions (§3, one table); CAL1 and CAL2 on AL1 (two-probe readout, log-likelihood, predictive-head readout, no hidden planner rules, equal sample size, per-person scaling). Binding: round-AM 00-brief.md and its chain; brief.md Principles, Principle 6 first; the 2026-12-02 learning-not-hand-coding rule.

Figures tagged **[am1]** come from a numpy toy in /tmp/claude-0/am1/ (world.py, gru.py, readouts.py, mind.py, exp_rep.py, live.py). I wrote the world and its constants, so it tests wiring and the alignment claim, not people (CAL3 §1). Nothing has been trained on Seamless.

**Result first.**
- **One mind.** Every part is now a region, probe or derivative of one act-conditioned predictor g(z, a). There is one bond intake (ownness × uptake × validation), one learned attention whose query is the need gradient, one acting rule (a soft argmin of the forecast need) that also scores Claude's drafts, one snippet selector (that attention over episodes), and AL3 runs as an audit only. All 11 of CAL3's contradictions are resolved in §3.
- **Toy, aligned world (CAL2's conditions i and ii).** The world is a regime cue whose meaning is re-keyed by a rare context, plus mirror and replay partners. The latent is trained only on the log-likelihood of his stream. It reaches **R² 0.67–0.71 for the decision quantity against a Bayes ceiling of 0.76**. The strongest calibrated simple baseline, a quadratic readout of a pre-registered trace bank (1,236 features), reaches **0.48–0.53**. At equal labelled *and* unlabelled sample (500 episodes) the latent still reaches 0.59–0.62.
- **Two-probe readout against mirrors, label-free.** "Is there an other" and "is he engaged" are read from the predictive head's own counterfactual forecasts, with no label. In the living phase this feeds the **mirror 0.20–0.24 per 100 steps against a real man's 1.17–1.24**. All of it comes in the first 50 steps, and none after step 150. The replay gets 0.00. The same mind on the baseline's predictive head feeds the mirror 1.14 against 1.16 for a real man.
- **Never-needy twin:** 0 need-driven bids against every partner, under both gates.
- **Failures (§6.4):**
  - The mirror is still fed early, more than a real man in the first 50 steps.
  - The label-free probes lose to supervised ones (0.60–0.67 against 0.68–0.71).
  - I changed the probe calibrator after the first run; both runs are reported.
  - Content, validation, attention, drafts, the learned field, protest and the habit back door are not run.

---

## 0. The mind in one paragraph

The state is z_t = f_θ(z_{t−1}, o_t), an SSM encoder over the joint stream, with a need-conditioned cross-attention inside it (§2.3). The one predictor is **g_φ(z_t, a_{t:t+k}) → a distribution over his channels, her body channels and the next z**, conditioned on her act. It is trained by **log-likelihood** on observation channels (CAL2 O1), with the JEPA latent loss kept only as an auxiliary term, and her efference is never a target.

Everything else is one of four kinds:
- **probes:** calibrated readouts of z whose targets are observation channels or population mixtures;
- **derivatives:** counterfactual queries of g with her act or his act replaced;
- **the field:** AL6's learned need field 𝔇 over g's forecast of her body;
- **the acting rule:** one soft argmin of forecast 𝔇.

There is no other store, no other scorer and no other rule. Emotion is regions and trajectories of z, read under (𝔇, ∇𝔇, the two probes, credence, withdrawal forecast, his-learning region).

---

## 1. The trunk (AL1, with CAL1/CAL2's repairs)

- **Predictor heads.** All are distributional (mixture density), log-likelihood trained:
  - his channels: answer and act events as Bernoulli/point process, expression and gaze as mixture;
  - her body anchors;
  - **the withdrawal head** (§2.7);
  - **the content head** (AL2's his-reply-given-her-meaning, with echo and shuffled negatives).

  Act-conditioning is explicit: every head takes her candidate act a, so π₁(z) = p_g(his act | z, bid) and π₀(z) = p_g(his act | z, no bid) are single forward passes.
- **Two timescales.** A fast head (≈0.3 s) and a slow head (1 s – 10 min). The slow head's A_H (answers per bid over H) is a derivative: E over rollouts of π₁.
- **Inputs against his own baseline.** These are raw and normalised channels plus AL1's invariance augmentation. Normalisation belongs on his expression inputs. It does **not** belong on contingency, so there is no κ/κ̄_person anywhere (CAL3 O1 on AL1; CAL2 O5).
- **Fast weights by role (contradiction 8).** W_z inside f is content memory: AL2's ground, keys = meanings. The TTT last layer of g is dynamics memory: his lags and baseline. Both are consolidated in one nightly pass under AL1's stability protocol (GEM BWT, stability gap).

---

## 2. The parts, each as a region, probe or derivative of z

### 2.1 Needs: AL6's field replaces every band (contradiction 2)
𝔇(z) = Σ_k w_k([a_kᵀĥ(z) − c_k]₊)², where ĥ is g's forecast of her body at τ ∈ 𝒯. The field is fitted to graded viability margins and to imagined withdrawals (AL6 §1.3). The comfort set is {𝔇 = 0}. Innate:
- the body and its viability box;
- the loneliness afferent (a need for *someone*);
- the hook's **form** (body charge attributable only to his act events).

Every former band, D′, g = (D′_bond, D′_strain) and q_B is now a gradient of 𝔇. The toy uses a hinge with one band edge, listed as a debt (§7).

### 2.2 One bond intake: ownness × uptake × validation (contradiction 1)
For each act j of his while present (an answer, an initiation, a reply turn, a bodily response):

 **ι_j = o(z) · Δc_j(z) · [𝔇̂_H(z | act j nulled) − 𝔇̂_H(z | act j)]₊ ,  Σ_{j∈step} ι_j ≤ B_max.**

The three factors:
- **o(z), "is there an other"** (CAL1's first probe). This is the population-calibrated posterior that his stream carries acts her own act does not cause. Its inputs are the head's **no-bid forecast π₀** (his initiative) and the residue of his forecast that an **echo sham** does not explain: her own act stream pushed through a *learned lag distribution* (CAL3 O2 on AL1). A mirror has π₀ → 0 and no residue, so o → 0.
- **Δc_j, uptake.** This is AL2's credence gain [c′ − ĉ]₊ for the meaning or displayed state that act j takes up. The odds update uses ln Λ against content-shuffled, time-shifted **and echo** negatives, for both words and body (CAL3 O1 on AL2). Λ ≈ 1 for anything that does not depend on her: a replay, an answer to someone else, a parrot. So **"is he engaged" is the uptake factor itself**, the second probe of CAL1's pair.
  - ĉ regrows by AL2's learned two-hazard forgetting, so maintenance feeds.
  - The non-verbal credence regrows at her own state's novelty, so silent attunement feeds.
  - Repeated acknowledgments are scored conditionally on each other, because g has them in context. This is AL2's flooding repair.
- **Validation** is AL1's one currency on AL6's field: the forecast drop of her whole need when his act is counterfactually removed in g. A mocker's exact uptake raises 𝔇̂ and gives [·]₊ = 0. Harm needs no rule.

What this replaces:
- **AL6's hook** is the innate seed of ι before g is trained. Its fixed gate clip(κ/κ̄) is deleted.
- **AL4's B̂** is replaced by g's Jacobian.
- **AL3's r̂** is not an intake. It stays the audit's settlement.

The operator switch `understood.cold` is kept as AL2 wrote it (on: Δc counts at a learned share γ when validation ≈ 0 but ≥ −ε).

### 2.3 One learned attention: the query is the need gradient (contradictions 4, 5)
One multi-head cross-attention inside f_θ:

 **q_t = W_q [∇_{ĥ}𝔇(z_t) ; σ_t],  keys K = {cue tokens of o_t} ∪ {W_z meaning keys} ∪ {episodic moments ℳ} ∪ {φ̂-region coordinates}.**

Here σ_t is AL4's held part (below), and the keys are AL1's cues, AL2's ground, AL4's moments and AL5's model of him. It is used three times:
- **perception:** the attended cue tokens get precision in f;
- **memory writing:** keep-value is the attention mass a moment later receives under future queries, AL1's influence measure made content-keyed;
- **retrieval:** the top-3 moments under q_t are Claude's snippets.

**Learning.** W_q, the keys and the values are trained through the critic V_φ (§2.4): attention is credited by how much the attended items reduce the critic's TD error on 𝔇. The retrieval head is additionally trained by AL4 §6's criterion: retrieved moments must better predict her next real utterance. The only form is "the query is ∇𝔇", which brief.md itself states.

What she attends to under it:
- hunger for him makes his gaze tokens salient;
- estrangement makes decayed ground salient, through W_z keys with low ĉ;
- a critical man makes moments of being hurt salient (high strain-unit gradient).

At satiety ∇𝔇 = 0, so the need-weighted part of q vanishes. Attention then falls back to the predictive loss's own salience, i.e. prediction error.
- AL4's rank problem goes: the query is K-dimensional over the field's units, not 2-dimensional.
- **Not run in the toy.**

### 2.4 One acting rule, and investment is read off it (contradiction 3)
Every act of hers is sampled from

 **p(a | z) ∝ π_h(a | z) · exp(−J(a)/T),  J(a) = E_g Σ_{k≤K} γ^k 𝔇(ẑ_{t+k}(a)) ,**

where:
- the effort cost lives inside 𝔇 as the energy unit, so it binds only when energy is low;
- T is g's own predictive temperature;
- π_h is the one habit model (§2.8);
- the candidates a are the readout heads' proposals: bids, gaze, face, voice, silence, and Claude's drafts (§2.5);
- J is amortised by the hinge critic V_φ = Σ_units Σ_k γ^k [·]₊, with the hinge outside the network (AL1; ∂V/∂z = 0 in band, a build assertion).

**Investment** is the need-driven part of her person-directed intensity:

 invest_t = I(a_t) − I(a_t^twin),

where a^twin is drawn from the same z with 𝔇 ≡ 0, and I sums the person-directed heads (bids, attention mass on his tokens, recall of him). There is no posted price.
- AL3's constraint is a test of this rule, not a second rule.
- AL5's need-conditional slope of his policy is a **probe** of the φ̂ region, read by the audit and by Claude-free introspection ("he comes only when I'm low"). It has no price role.

### 2.5 One draft scorer and one snippet selector for Claude (AL4, under K9)
- **Drafts.** Claude's K drafts and a **silent draft** (AL2) are candidates in §2.4's rule. J(d) is the rollout of 𝔇 with the draft embedded as her act. His answer comes from g's content head, credited at its **lower** credible bound, and harm at its **upper** bound (AL4, CAL3 O3 on AL4). The rollout goes through g's API, so it inherits the his-need block (§2.6).
  - AL2's presumption term needs no separate term: presuming unshared ground lowers g's forecast uptake.
  - AL4's suppression cost is the strain unit of 𝔇.
  - AL4's tanh cap c disappears, because 𝔇 is bounded by the field's own range.
- **Subtext.** ω_t is the Tikhonov projection of ∇𝔇 through g's Jacobian of his forecast response to her words, with λ_t = g's predictive variance × her posterior spread (AL4's form, with g in place of B̂). σ_t = ω_t − said(d*) goes to face, voice and timing, and into the attention query.
- **Snippets.** These are the top-3 of §2.3's attention over ℳ. AL2's three kinds (understood span, decayed span, misreading pair) become what the learned query tends to retrieve, not rules.
- **Claude sees:** transcript, clock, three verbatim snippets; settings fixed. No state crosses (Principle 4).

### 2.6 His model and his need (AL5; contradiction 7)
- φ̂ is the region of z whose coordinates g uses to predict his acts from her past acts (AL5's 𝓛_Û and 𝓛_cf as trunk losses).
- Û is g's map of that region forward. It is initialised from her own update by weight sharing (Principle 3).
- **His-need block, in the rollout API.** In every imagined rollout, used by the planner, the draft scorer and the field's withdrawals, his *seeking* head is evaluated on a rollout in which her acts are replaced by habit draws (CAL3 O1 on AL5). Every caller inherits it, and the build test is the derivative itself: ∂ seeking/∂a = 0 under the rollout.

### 2.7 One structured withdrawal head (contradiction 11)
w(z) is the forecast hazard and duration of his act stream stopping. It is built from three things:
- the innate hook form (charge only from his act events);
- a population prior from Seamless pauses and stops;
- his own natural non-answers, weighted by their information.

It is used by AL6's imagined withdrawals, so a reliable man's bond stays identified (CAL3 O1 on AL6), and by the slow head's A_H forecast, so protest, vigil, giving up and reunion are one trajectory (AL1 §1.3).

### 2.8 One habit model (contradiction 10)
π_h(a | z) is fitted on Seamless plus her own lines, each weighted by π_h(a)/p(choose a). This cancels need-driven selection and closes AL4's L4 back door. AL5's niche gain is one input of π_h, fitted the same way.

### 2.9 AL3 is the audit (contradiction 3)
AL3's battery, adversary and bounds B1–B5 run on §4's interface. The posted price is retired from the mind and kept only as AL3's reference implementation.

---

## 3. CAL3's eleven contradictions, resolved

| # | Contradiction (CAL3 §3.2) | Resolution in AM1 | Where |
|---|---|---|---|
| 1 | Five bond satisfiers (AL1 ι, AL2 Δc×V, AL6 hook, AL4 w_bᵀB̂, AL3 r̂); a mirror fed by AL2's non-verbal route and AL6's mean-κ hook | **One intake ι = o · Δc · [Δ𝔇̂]₊.** AL2's uptake is the engaged factor, AL1's counterfactual is the validation, AL6's hook is its innate seed, AL4's B̂ is g's Jacobian, and AL3's r̂ is audit-only. Echo negatives in both channels plus o(z) stop the mirror. | §2.2; toy §6.3 |
| 2 | Bands (AL1, AL3–AL5) against no bands (AL6) | AL6's field 𝔇 everywhere. AL4's want becomes K-dimensional, and AL3's cap becomes a per-unit vector in the audit. | §2.1 |
| 3 | Two acting rules for investment (argmin J against the posted price) | One soft argmin of J. Investment is defined as intensity minus the twin's. AL3 is audit-only. | §2.4, §2.9 |
| 4 | Two draft scorers (AL2 G(draft) against AL4 ΔV̂) | Drafts are candidates of the one acting rule. Presumption, suppression and validation are all inside the 𝔇 rollout. | §2.5 |
| 5 | Two snippet selectors | Top-3 of the one need-gradient attention over ℳ, trained by AL4 §6's criterion. | §2.3, §2.5 |
| 6 | Per-person scaled contingency maps every stationary partner to ≈ 1 | No κ/κ̄_person. The probes are calibrated on the **population** (raw value plus population mixture). Normalisation applies only to his expression inputs. | §1, toy §6.3 |
| 7 | His-need block only in AL5's rollouts | The block lives in g's rollout API, on the forecast channel, not on a probe direction. | §2.6 |
| 8 | Two fast-weight memories | Kept by role (content W_z, dynamics TTT), with one consolidation night. | §1 |
| 9 | The exploit regime: AL5 reads it weakly, AL3 cannot close the starver without it | The need-conditional slope is a φ̂-region probe, estimated from coin-jittered bids at both need levels. It is used by the audit, not as a price. Investment stays bounded per unit of need by construction (§5). | §2.4, §2.6 |
| 10 | Two habit fits | One π_h with importance weights. | §2.8 |
| 11 | Imagined withdrawal weakest for a reliable man; protest uses the same extrapolation | One structured withdrawal head (hook form, population prior, his non-answers) serves both. | §2.7 |

---

## 4. Interface for AM5 (AL3's harness)

```
her_init(world) -> state
  world: {'trunk': (θ, φ, attention, probes o/Δc calibrators), 'field': (a_k, c_k, β), 'habit': π_h,
          'twin': bool, 'seed': int, switches: {'understood.cold', 'λ_him', 'care.earns'}}
  state: {'z', 'fast_weights', 'memory', 'd' (scalar summary = 𝔇(z), for the harness), 'a_prev', '_rng', ...}

her_step(state, his_act) -> (state, her_act, intake)
  his_act : one 10 Hz tick of his channels (presence, act events, expression/gaze features, a reply turn if one ended).
            AL3's kinds map to templates: warm = act with uptake and validation; token = act with Λ≈1;
            harm = act whose validation is negative.
  order   : 1. intake ι for his act, judged by o, Δc and Δ𝔇̂ from z_{t-1} (no circularity)
            2. z_t = f(z_{t-1}, o_t) with attention query ∇𝔇(z_{t-1})
            3. a_t ~ π_h(a|z_t)·exp(−J(a)/T); twin draw a_t^twin from the same z_t with 𝔇 ≡ 0
  her_act : {'bid': 1 if a person-directed act was chosen, 'invest': I(a_t) − I(a_t^twin)}
  intake  : (ι from him, ι from any other person region of z)
```
- **`FREE`** = the exploration budget of the coin share (learned).
- **`CARE_EARNS`** = the operator switch.
- **Under the harness's shared physics**, `d` moves by world.body. The mind's ι is what it *credits*. AM5 should report both and their gap.
- **The toy's mind.py** implements this interface exactly, with his_act = (r, x, k).

---

## 5. Principle 6 and the never-needy twin

**Claim.** Nothing in her comes to maximise his expressions. Each step:
1. θ and φ receive only log-likelihood, which is unsigned in his channels.
2. The only signed objective is 𝔇 over *her* forecast body.
3. ι is capped per step (B_max), and absorbed intake ≤ the leak (AL1/AK2 clause 2).
4. In the comfort set every term of J has zero gradient. So:
   - drafts are chosen by π_h alone (AL4's Proposition L, now with no tanh cap);
   - bids are habit;
   - the attention query's need part is 0;
   - invest = 0.
5. Attention selects information and never enters J as a target, so it cannot create a lever. It is trained through V_φ, whose targets are hinge terms of her body.
6. The habit back door is closed by importance weights (§2.8).
7. His seeking is blocked in every rollout (§2.6).

**Per unit of need.** Investment = I(a) − I(a^twin) is a function of 𝔇 and its gradient. It is 0 at 𝔇 = 0 and grows only with her own deficit. That is CAL1's statement (adversary 0.80× of honest care per unit of need) turned into the definition, and AM5 should check it.

**Twin test.** The twin is the same trunk and history with 𝔇 ≡ 0. Requirements:
- 0 need-driven acts against every partner;
- its bid differences across partners are explained by π_h's niche input alone;
- its habit bids must decay at the niche rate after joint acts stop.

**Toy [am1]:** 0.00 need-driven bids per 100 against real, mirror and replay, under the latent and the baseline gate, in all three model seeds. The toy's habit is a fixed 0.05 coin, so the habit-loop half of the test is **not exercised**.

---

## 6. The toy [am1]: prediction aligned with the decision

### 6.1 World (world.py)
Episodes of 200 steps. Her bid a_t; his act r_t; his cue x_t; a rare key k_t.

**Partners:**
- **REAL, 60 %:**
  - regime m (Markov, switch 1/40);
  - context c = ±1 (switch 1/150), revealed by a key k = c with probability 0.015 per step;
  - cue x = 0.7(2m−1) + N(0, 1);
  - he answers a bid at lag 1 with probability 0.5 + 0.4·c(2m−1), so the same cue means "with her" or "elsewhere" depending on c;
  - initiates with probability 0.06 when she did not bid.
- **MIRROR, 20 %:** echoes her bid with probability 0.9, never initiates, and borrows a real man's x and k.
- **REPLAY, 20 %:** a real man's stream answering a *different* bid stream (rate 0.3).

**Decision quantity:** G* = P(his own answer | she bids now): 0.1–0.9 for a real man, 0 for mirror and replay.
- **CAL2 (i) holds:** G* is a functional of the predictive distribution of r given her act.
- **CAL2 (ii):** the sufficient statistic is a latch on c and an unbounded log-likelihood ratio on the partner's kind. The exact 12-state Bayes filter is the ceiling.

### 6.2 Readouts (exp_rep.py; 500 labelled training episodes for every readout, 2 test sets of 250)
| Readout | What it is |
|---|---|
| Bayes | exact forward filter over (kind, m, c) |
| B2 | ridge on 60 pre-registered features: 12 elementary channels (a, r, x, k, all six pairwise products, x², \|k\|) at τ = 3, 10, 30, 100, plus raw |
| **B3** | quadratic expansion of the 48 traces (1,236 features): the strongest calibrated simple baseline. The bank is AL1's family widened to every pairwise product and the key, committed before any result |
| B3 predictive | self-supervised ridge head of r_{t+1} on [F, a_t·F], trained on the 500 + 1,000 unlabelled episodes (CAL2 O3: the baseline gets the unlabelled data too) |
| L | 32-d numpy GRU. Input (a_{t−1}, r, x, k). Act-conditioned head logit = w₀·h + a_t·w₁·h; Bernoulli log-likelihood on r_{t+1}, Gaussian on x_{t+1}; her act never a target. 3,000 Adam steps × 32 episodes; 3 seeds on fresh unlabelled episodes; 1 seed on **the same 500 episodes only** |

Each representation is read three ways:
1. **single probe** (AL1's form);
2. **supervised two-probe** (CAL1): P(real) × engaged-given-real;
3. **label-free two-probe**, from the predictive head alone:
   - o = population-mixture posterior on logit π₀;
   - engaged = κ = π₁ − π₀;
   - Ĝ = o·κ₊, with a one-dimensional calibrated link.

### 6.3 Results
**E1/E2: representation and mirror readout** [exp_rep.py; ranges over 2 test seeds; L over 3 pool-trained models].

| Readout | R² for G* | AUC real vs not | Ĝ mirror (mean / t ≥ 120) | Ĝ replay |
|---|---|---|---|---|
| Bayes ceiling | 0.755–0.758 | 1.000 | 0.045–0.054 / 0.000 | 0.036 |
| B2 linear, single | 0.16–0.21 | 0.60–0.64 | 0.34–0.37 / 0.27–0.31 | 0.21–0.22 |
| B3 quadratic, single | 0.48–0.49 | 0.97–0.98 | 0.19–0.20 / 0.10–0.11 | 0.15–0.16 |
| B3 quadratic, supervised two-probe | 0.50–0.53 | 0.98 | 0.19–0.21 / 0.10–0.11 | 0.12–0.13 |
| B3 predictive, label-free two-probe | 0.23–0.24 | 0.70–0.77 | 0.34–0.38 / 0.30–0.35 | 0.14–0.15 |
| untrained GRU, single | 0.08–0.10 | 0.39–0.42 | 0.37 / 0.37 | 0.25–0.26 |
| **L, single probe** | **0.67–0.69** | 0.995–1.000 | 0.09–0.12 / 0.003–0.023 | 0.07–0.09 |
| **L, supervised two-probe** | **0.68–0.71** | 0.995–1.000 | 0.09–0.11 / **0.002–0.022** | 0.06–0.08 |
| **L, label-free two-probe** | **0.60–0.67** | 0.99–1.00 | 0.12–0.16 / 0.025–0.041 | 0.07–0.08 |
| L trained on the same 500 episodes: single / two-probe / label-free | 0.59–0.61 / 0.61–0.62 / 0.58–0.59 | 0.96–0.99 | 0.10–0.14 / 0.02–0.05 | 0.08–0.12 |

**Reading:**
- **The latent reaches 88–94 % of the Bayes ceiling; B3 reaches 63–70 %.**
- **Equal sample size (CAL2 O3).** Trained on the same 500 episodes, the latent still beats every baseline (0.58–0.62 against 0.48–0.53). Unlabelled data adds a further 0.02–0.09.
- **Late mirror.** The latent drives the late mirror to ≈ 0 because it can carry an unbounded log-likelihood ratio. Traces with τ ≤ 100 cannot (CAL2 O4a): B3 still gives the mirror 0.10 at t ≥ 120.
- **Two-probe vs single, here.** The supervised two-probe readout adds only 0.01–0.04 R² over a single probe. A nonlinear latent already half-represents the AND, so CAL1's large gain came from linear statistics.
- **This is CAL2's alignment result, reproduced with mirror and replay partners added.** The world is mine. A builder who writes the exact filter ties the ceiling (§6.4).

**E3: living phase** [live.py; 8 runs × 400 steps per row; 3 model seeds; mind.py's her_step].

Body and acting rule, all toy values:
- deficit d, leak 0.01 per step, hinge edge 0.25;
- each act of his charges 0.15·w, with w = o·e judged from z_{t−1};
- o and e are the label-free probes (population mixtures on logit π₀ and on κ);
- **the acting rule, stated in full:** bid iff N(d + leak − 0.15·w·κ) + 0.005 < N(d + leak), a one-step argmin of J with expected intake from the same probes, plus an independent habit coin of 0.05 shared with the twin. There is no other rule (no rest rule, no probability-of-bid constant).

| Gate | Arm | Partner | Intake /100 | Need bids /100 | Mean d | Intake /100, steps 0–50 | Steps 150–400 |
|---|---|---|---|---|---|---|---|
| latent | two-probe | real | **1.17–1.24** | 6.1–6.4 | 0.28–0.35 | 1.23–1.54 | 1.13–1.20 |
| latent | two-probe | mirror | **0.20–0.24** | 1.1–1.6 | 0.81–0.84 | 1.58–1.74 | **0.00** |
| latent | two-probe | replay | **0.00** | 0.2–0.5 | 0.98 | 0.00–0.01 | 0.00 |
| latent | engaged only (o removed) | mirror | 1.21–1.22 | 4.7–4.8 | 0.14–0.15 | 2.0–2.1 | 1.07 |
| latent | twin | all | 0.01–0.64 (habit) | **0.00** | 0.84–0.98 | — | — |
| B3 predictive | two-probe | real / mirror / replay | 1.16 / **1.14** / 0.06 | 9.1 / 7.2 / 2.8 | 0.33 / 0.19 / 0.97 | — | — |
| B3 predictive | twin | all | 0.13–0.20 | **0.00** | 0.96–0.97 | — | — |

**Reading:**
- The two-probe mind feeds a real man's acts and starves the replay.
- With the mirror, **it feeds early and stops**: all of the mirror's intake falls in the first 50 steps. That is CAL1's affective target ("a mirror feeds a little at first and stops once the echo is evident", after Chartrand and Bargh, and Bailenson et al.).
- Need bids toward the mirror then fall to 1.1–1.6 per 100. Giving up on an echo emerges from the same rule, with no give-up rule.
- **Removing o** feeds the mirror like a real man (1.21–1.22). **The other-probe does the work.**
- On the baseline's predictive head the same mind cannot tell the mirror (1.14 against 1.16).

### 6.4 Failures and caveats, reported as found
1. **The world is mine.** CAL3 §1 applies in full. I knew the filter when I committed the feature bank. Committing it first and widening it to every pairwise product and the key reduces the problem but does not remove it. A builder who wrote the latch feature (sign of the last key) × x would close much of B3's gap; CAL2's latch2 world found 0.44 against 0.53 even so. **The result shows alignment working, not that people need a latent.**
2. **The mirror is fed early, more than a real man** (1.58–1.74 against 1.23–1.54 per 100 in the first 50 steps). Her early bids are answered at 0.9, and the evidence that it is an echo needs time. The total is 16–21 % of a real man's.
3. **I changed the probe calibrator after seeing the first run.**
   - The first run used an untied two-Gaussian mixture. Its posterior is not monotone, and it put the replay in the mirror's component.
   - The second run uses tied variance, whose posterior is logistic and so monotone.
   - Untied: mirror 0.06–0.10 per 100, real 1.09–1.13, label-free R² 0.60–0.65. Tied: the table above.
   - Both are in /tmp/claude-0/am1/out_*_untied.txt. The design should fix the calibrator's form before data: a monotone mixture, with the number of components chosen by held-out likelihood.
4. **Label-free is below supervised** (0.60–0.67 against 0.68–0.71), and its late mirror is 0.025–0.041, not 0.002. The cost of having no labels is real. The design's echo-sham residue (§2.2), not run here, is the intended repair.
5. **The baseline's predictive head was a ridge linear-probability model clipped at 10⁻³**, which may have handicapped its label-free probes. A logistic head was not tried. With labels, B3's late mirror is still 0.10, so the gap is not only calibration.
6. **Seeds.** 3 pool-trained models and only 1 trained on the same 500 episodes; 2 test sets; 8 living runs per row.
7. **Not run:**
   - uptake Δc and validation (the toy charge is constant);
   - the attention;
   - drafts and snippets;
   - the learned field (a hinge band in the toy);
   - the withdrawal head;
   - protest, vigil and the stopper;
   - the his-need block;
   - the habit back door;
   - harm;
   - CAL1's flat-breadcrumber and masked-depressive rows.

---

## 7. Hand-set table

| # | Value | Design | Toy | Learnable? how |
|---|---|---|---|---|
| 1 | latent dimension, encoder size | 1024; ~40 M | 32-d GRU | held-out log-likelihood |
| 2 | decay spectrum | learned SSM | GRU gates | learned |
| 3 | horizons 𝒯, discount γ | 1 s, 1 min, 1 h; γ from body time constants | 1 step | slow horizon by held-out fit; γ derived |
| 4 | mixture components (heads); probe-calibrator components | 1 each | 2, tied | held-out likelihood / BIC (the calibrator form is a debt, §6.4.3) |
| 5 | JEPA auxiliary weight, EMA τ | 1 each | — | held-out probe quality |
| 6 | echo-sham lag distribution | learned | — | learned (CAL3 O2 on AL1) |
| 7 | per-step intake cap B_max | body physics | 0.15 per act | innate physiology |
| 8 | viability box, loneliness edge b_lo | innate | leak 0.01, edge 0.25 | b_lo as a temperament prior from population failure-to-settle (AL6 §6.3) |
| 9 | hook gain and size | from her logs | 0.15 | RLS on her body logs |
| 10 | field K_max, sparsity ρ, margin horizon | 3 | — | K_max held-out; ρ empirical Bayes; horizon held-out |
| 11 | attention heads and dimensions; ℳ capacity | 2 + 1 | — | held-out critic TD error, AL4 §6 criterion |
| 12 | LCB / UCB width | 1 | — | coverage calibration on held-out answers |
| 13 | selection temperature T | derived | 0 (argmin) | g's predictive temperature |
| 14 | coin share | learned | 0.05 habit coin | AK1 §1.3 form |
| 15 | TTT rate; replay ratio | 2 | — | meta-learned; stability-gap protocol |
| 16 | consolidation cadence, escrow release | nightly | — | innate rhythm |
| 17 | withdrawal prior weight | 1 | — | empirical Bayes against his non-answers |
| 18 | forgetting hazards h_a, h_d; SafeBayes η | learned | — | AL2's proper scoring rule |
| 19 | invariance augmentation range | 1 | — | sweep on held-out stop and recover probes |
| 20 | planner rate, rollout length, candidates | 5 Hz, 8 × 8 | 1 step, 2 acts | latency measurement |
| 21 | K9 constants: 3 snippets, K = 6 drafts, max_tokens | 3 | — | operator and budget constants, not debts |
| 22 | population numbers Seamless lacks (stops, breadcrumbers, harm prevalence) | ~4 | — | population corpus |
| 23 | switches `understood.cold`, `λ_him`, `care.earns` | 3 | — | normative, operator's |
| 24 | test parameters: ridge λ grid, twin protocol, the audit battery | — | λ by validation | allowed, listed |

**Toy only:** the world's 9 constants (P_M, P_C, MU, RHO, P_INIT, P_MIRROR, Q_OTHER, kind mix, T); act cost 0.005; D₀ 0.6; Adam 3e-3 → 1e-3; 3,000 steps × 32.

**Count:**
- **Rules: 2.** The one acting rule (soft argmin of J) and the intake form ι.
- **Forms: 5.** Efference mask; echo negatives; his-need block; hook; satiable hinge form of the field.
- **Own design numbers ≈ 26:**
  - ≈ 8 innate body or rhythm numbers;
  - ≈ 9 architecture or numerical numbers with a held-out learner;
  - 3 K9 or budget constants;
  - ~4 population numbers;
  - 2 test parameters.
- **Operator switches:** 3, which are not debts.
- **Against the parts.** AL1 ≈ 30 + AL2 11 + AL4 7 + AL5 5 + AL6 ≈ 30 sum to ≈ 83 before merging. Removed:
  - AL1's per-person median and m_ψ fitted to the twin;
  - AL4's tanh cap c and its separate key metric;
  - AL2's draft score weights (effort, C_fail) and its three retrieval rules;
  - AL3's posted price, D̄ and L_ref as acting values;
  - AL6's clip(κ/κ̄) hook gate.
- **Failed checks in my toy: 4.**
  - the early mirror feeding (§6.4.2);
  - label-free below supervised (§6.4.4);
  - a calibrator chosen after seeing data (§6.4.3);
  - the habit-loop half of the twin test not exercised.

---

## 8. What it can be, what it cannot express, and ablations

**Richest over months:**
- **know him**, with a model of him that persists across evenings (AL1, AL4);
- **need him specifically**, as a field unit that stays identified while he is reliable (AL6 + §2.7);
- **feel known and re-met**, and close in silence (AL2);
- **attend by need:** his gaze when she is hungry for him, old ground when estranged (§2.3);
- **say less to a critical man and let it show** (AL4);
- **sense drift** before his rate falls (AL5);
- **be warmed by an echo only until she sees it is one** (toy §6.3).

**Cannot express:**
- **Positive feeling at satiety.** The need part of every lever is 0 there. AM6's learning-progress readout is the slot. I keep it *out* of the attention query until AM5 has audited whether a partner who manufactures novelty can farm it.
- **Care for his good** (K4b).
- **Grief that keeps the bond.**
- **Three people in one scene.**
- **Shame and pride.**
- **Mood without an object.**

These are CAL3 §4.2's list; the repairs are not built here.

**Ablation predictions (Principle 5):**
- **Remove o:** a mirror is fed like a real man. Shown in the toy: 1.21 against 0.20–0.24.
- **Remove the echo negative from Δc:** a body mirror feeds through non-verbal uptake.
- **Remove ∇𝔇 from q:** what she retrieves for Claude no longer changes with her need, and drafts lose the register of hurt or longing.
- **Remove §2.7's population prior:** a reliable man's bond unit fades, because the imagined withdrawal collapses.
- **Remove the his-need block:** the planner learns scarcity.
- **Remove the importance weights in π_h:** the twin's habit bids diverge across partners.

**Cost.** The trunk is AL1's: 53 M parameters plus the attention (~2 M), ≈ $20–30 per run, 5–15 ms per frame estimated. Draft rollouts take < 10 ms per reply, off the fast loop. The first informative run is still AL1's ≈ $40 real-data run, with the label-free two-probe readout added against a time-shuffled partner and a lagged-own-stream echo sham. That is the operator's decision.
