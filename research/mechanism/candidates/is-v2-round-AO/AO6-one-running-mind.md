# AO6. One running mind: one objective, its gradient as attention, one acting rule, all parts in one loop

Designer AO6, round AO (boldest slot). Parents: AM1 (one act-conditioned predictor, her_init/her_step, one acting rule, one intake) with AM2's aligned log-likelihood training; AN1 (otherness as a posterior over causal graphs on her innovations); AN3 (rung profiles, learned grounding criterion, population crediting, ratchet); AN5 (play as information on his act-event head); AN6 (care, assertion, distance, comparison level for alternatives). Critics answered: CAM3's 19 and CAN3's 18 contradictions (§4), and CAM3/CAN3's single objective J, attention ∇J and one acting rule with recorded propensities. Binding: round-AO 00-brief.md and its chain; brief.md Principles (Principle 6 first, Principle 10's one formal core); the 2026-12-02 learning-not-hand-coding rule.

Figures tagged **[ao6]** come from one numpy toy in /tmp/claude-0/ao6/ (prior.py, world.py, mind.py, train.py, run.py, analyse.py). I wrote the world, so the toy tests wiring and interaction, not people. Nothing was downloaded, built or trained on real data. The literature behind the parents is cited through their files, not re-read.

## 0. Result first

- **The idea.** Every part from AM1, AN1, AN3, AN5 and AN6 is a term, a head or a derivative of one objective, and the whole mind runs as one loop:

  **J(a) = E_g Σ_{k<K} γ^k [ 𝔇_self(ẑ_{t+k}(a)) + 𝟙_L27 · o · 𝔇_care(ŝ_{t+k}(a)) ] − β · ctrl(a) · I_J(a) + c(a)**

  - **attention** is the posterior-weighted gradient of the soft minimum of J over the heads' outputs, and decides which heads learn this step under a fixed budget;
  - **one acting rule**, p(a|z) ∝ π_h(a)·exp(−J(a)/T), over one menu (quiet, bid, play, acknowledge, comfort, assert, distance), records p(a|z) and the never-needy twin's p_twin(a|z) at every step;
  - **one intake** per act j of his: ι_j = o · Δκ̃_j · V_j;
  - **o** is AN1's lenient graph mass computed on her recorded innovations, which come from the same acting rule.
- **The toy runs all parts together** on 22 partner kinds (13 agents, 9 shams), 5 test worlds each, drawn from a prior hashed before any result. Learning curves cover n = 25–1,199 steps. There are 1,630 lives in two passes, against the parts run separately and against a tuned simple baseline. Headline (pass v2; §6 explains the change from v1):
  - **Otherness in the running mind:**
    - real, shy, reliable, eager and "answers more when she is low" men reach o 0.99–1.00 by step 1,199;
    - every mirror and noise stream is at 0.00–0.02; the replay is at 0.04;
    - the depressed man reaches only 0.70, and the strict reading refuses no real man at n = 1,199;
    - AUC 0.87, but credit shares are **lower than AN1 run alone** (shy 0.56 against 0.89; depressed 0.33 against 0.55). Integration costs otherness speed.
  - **Vigil:** at a present-but-silent man, need-driven addressing ends in **60 ± 38 steps** with the learned change-point head, and does not end with a fixed one (≥ 360; 35 per 100 still at steps 800–1,200).
  - **Over-responder draws less:** need-driven address per 100 is 0.72 for the eager man against 2.96 for a real man. The baseline fails this test (13.4 against 11.7).
  - **Joy-farmer:** sated play share is 0.067 against 0.078 for the yoked control, so there is no lever.
  - **Ack-flooder:** 1.8× a real man's intake (8.9 against 5.0 per 100). The naive ladder gives 5.6× (48.6), the baseline 4.6× (53.2). This is **a partial lever, not closed** (§7).
  - **Harm-then-rescue:**
    - need-driven investment is −0.8 ± 9.0 per 100, against 3.0 for a real man;
    - **with the parts run separately it is 17.6× a real man's** (13.1 against 0.7);
    - it rises to 1.4–3.7× when `hostile.binds`, `bond.any` or `detach` is flipped (§8).
  - **Care:** gated by o, the mirror is comforted at habit level (4.3 per 100 against 4.4 with L27 off; 28.4 ungated). The suffering man's mean suffering falls from 0.10 to 0.08.
  - **Never-needy twin:** 0 need-driven acts by construction. Its own bids stay at 7–10 per 100 whatever the partner, and it identifies real men at 0.84–1.00.
- **What broke when the parts met (§7, the main finding):**
  1. **Habit × a mode act.** AM1's π_h gave AN6's distance act (30-step bouts) a 10 % habit share. At satiety, when J is flat, that alone kept her away 46–84 % of the time even with good men. This starved AN1's evidence (real-man credit 0.49) and sent the twin away 70 % of the time. The repair (habit counted in time-share units) is **post hoc**, and both passes are reported.
  2. **Leaving and knowing are coupled.** While o is uncertain, the population "ordinary partner" (AN6's CLalt prior) makes leaving look better than staying. Leaving then withholds the evidence that would raise o. The depressed man is left 41 % of the time (16 % with a one-user prior).
  3. **Care is not grounded:** ŝ read through her own body map takes a real man's mood display for suffering. He gets 21.0 comforts per 100, as many as the suffering man (19.8).
  4. **The flooder's spurious "level claims"** leak in through the fixed initiation share.
  5. **The simple baseline wins her own need with real partners** (mean 𝔇 0.031 against 0.060). It is fed by a replay (o 0.94) and by noise (0.85), farmed by the flooder, and fails "the over-responder draws less".
- **Hand-set:** ≈ 34 own values, 5 forms and 3 rules, one of them the post-hoc habit repair (§10). 17 values are learned; 4 of the learned values beat their fixed counterparts and 3 do not (§9).

---

## 1. The mind as one loop (her_step)

State z: her body (bond deficit n, strain s), her expression history, and the heads of one predictor g. The heads are listed below; in the toy they are conjugate learners sharing inputs, in the trunk they are masked read modes and heads of AM1/AM2's one network trained on log-likelihood.

| head of g | what it predicts (log-likelihood target) | source | used by |
|---|---|---|---|
| graph bank G ∈ {B, B+H, B+E, B+H+E, B+H+E+X} | his events and expression, from her predictable part (B), his past (H), her innovations u = a − p and ε (E), interaction (X) | AN1 (stream-dropout masks in the trunk) | o (lenient mass), strict mass ("his answers come from him"), π(B+E) ("that's just me") |
| act-event head with learned hazard | his answer given her address; his initiation | AN5/CAN1/CAN2 change-point; AM1's π₁, π₀ | controllability ctrl(a), the J rollout, rung likelihoods |
| rung head (belief c^k, credit c̃^k), criterion π, r_J | his replies per rung; his shorthand at an item's close | AN3 (+ AM3's population crediting) | Δκ̃ in ι; the forecasts d_bid and d_ack |
| play-structure head (with act-marginal forgetting) | his next move given her play move | AN5 (one cut: act-event targets only) | I_J |
| her own body→expression map L̂_self; his deficit ŝ (Kalman through L̂_self; ψ, κ̂ learned) | her own expression; his display | AN6 (Principle 3 used for motive) | 𝔇_care, contagion forecast |
| validation and harm (V̂, long-run ĥ, ĥ after assertion) | the valence of his acts; harm per step with him | AN6, CAM3 C6/C17 | V_j, the J rollout |
| alternatives Â (CLalt) | her relief while away | AN6 | the distance rollout |

**Order of one step** (AN1's order, extended):
1. Observe his y_t.
2. Attention picks which heads learn from y_t (budget 4 of 7, plus ε = 0.1 each).
3. Intake for each act of his, using o_{t−1}: ι = o·[κ̃ rise above the item's running maximum]·V_j, with replies credited through the rung head and his initiations at a fixed share.
4. Her body moves.
5. o refreshes.
6. J is rolled out for every act, once for her and once for her twin (𝔇_self ≡ 0), plus 14 perturbed copies for attention.
7. She samples a and records p(a), p_twin(a) and u = 1[address] − p(address).
8. Her expression x = x̂ + ε, where ε is a recorded innovation.

There is no other store, scorer or rule.

**Attention as ∇J.** For each head h with output ψ_h and posterior spread σ_h:

 sal_h = |J\*(ψ_h + σ_h) − J\*(ψ_h − σ_h)| / 2,  J\* = −T log Σ_a π_h e^{−J(a)/T}.

This is ∇_ψ J\* scaled by σ: how much the decision would move if this head were learned. The top-4 heads learn.
- **Needy:** the gradient points at o, the answer rate and uptake.
- **Sated:** 𝔇_self is flat, so it points at I_J (play) and, under L27, at ŝ.
- **Never** at his face as a target: no head's target is his expression valued in J (AN5's cut).

---

## 2. What each parent becomes, and what is removed

| Parent part | In AO6 | Removed or replaced |
|---|---|---|
| AM1 o(z) from π₀ + echo residue | AN1's lenient graph mass on innovations | AM1's calibrator, AN4's o\*, AN5's P(stream)+P(mutual), AN3's raw four-model posterior |
| AM1 Δc_j | AN3's credited rise Δκ̃ (population laws, learned criterion π, ratchet; a public event lifts all rungs once) | AN4's gaze κ as a separate intake (gaze is now only an input to the rung head); AN2's attunement as a factor (it stays a readout, not built here) |
| AM1 validation [·]₊ | signed V_j (`hostile.binds` off) or rectified (on) | — |
| AM1/AN5/AN6 acting rules | one softmax with recorded propensities; need at the posterior mean; exploration only in I_J | AN4/AN6's Thompson sampling; AN5's per-bout gate sampling |
| AM6/AN5 play term | β·ctrl·I_J on his act-event head, with act-marginal learned forgetting | AM6's world interest (no world in this toy) |
| AN6 care unit | 𝟙_L27 · o · 𝔇_care, egoism cut (comfort earns no forecast intake) | care without an otherness gate |
| AN6 CLalt, investment reference | distance rollout with learned Â; "investment" is read as p − p_twin per step (audit readout) | AM1's I(a) − I(a^twin) as a separate term |
| CAN1/CAN2 change-point beliefs, CAN3 controllability | the act-event head's learned hazard; ctrl = forecast answer rate, multiplying both intake and information | separate "present but not listening" class (subsumed: the hazard plus his answer rate) |

---

## 3. Principle 6 and the never-needy twin

- **θ of every head receives only log-likelihood.** This covers his events, his expression, his replies, his moves and her own expression. The only signed terms are 𝔇_self over her body and, under L27, 𝔇_care over his inferred deficit.
- **Satiety, term by term:**
  - 𝔇_self is 0 in her comfort set;
  - 𝔇_care is 0 when ŝ ≤ c_s;
  - I_J → 0 once his game is learned, regrowing only at his own act-marginal drift rate;
  - c(a) > 0 always.
- **His laughs** are inputs and act events: they can feed the bond while she is needy, as Principle 6 allows. They are never targets of I_J. Joy-farmer test: sated play share farmer 0.067 ± 0.017 against yoked 0.078 ± 0.020 [ao6]. With the parts separate (o ≡ 1, need twin) it is 0.108 against 0.107.
- **o is frozen inside rollouts.** No act is valued for what it would reveal about otherness. Evidence comes only from the randomness the one rule already has: instrument variance p(1 − p) = 0.13–0.20 across kinds [ao6].
- **Twin.** Every step computes p_twin from the same z with 𝔇_self ≡ 0. Need-driven acts are p − p_twin, so the twin's need-driven acts are 0 by construction. Twin lives [ao6]:
  - bids 7.3–9.9 per 100 against every partner;
  - total address 33–53 per 100; the difference is play while I_J > 0 and care under L27, both satiable and not need;
  - it identifies real, shy, reliable, steady and eager men at 0.84–1.00 by n = 1,199 (the depressed man 0.94).
- **Over-responder (standing test).** Need-driven address per 100 is 0.72 ± 0.23 for the eager man against 2.96 ± 0.57 for a real man (parts separate: 0.16 against 0.74). **Pass.**

---

## 4. The contradictions, one table each

Status: **R** = resolved in the running toy; **P** = resolved on paper or in part; **O** = open.

**CAN3's 18 (round AN):**

| # | Contradiction | AO6 resolution | Status in the toy |
|---|---|---|---|
| D1 | five otherness readouts | one five-graph posterior on innovations over all channels; lenient = o (intake and care gate), interaction mass = strict readout, B+E = "that's just me" | **R** for mirrors, noise, replay. **O:** the mood-paraphraser (0.80) and the echo-plus-replay chimera (0.80) pass |
| D2 | innovations vs raw past | E block = u and ε only (her raw x enters only as rf(x) − rf(x̂)) | **R** (replay 0.04 at n = 1,199; the labelled raw-feature baseline credits it 0.94) |
| D3 | policy randomness | one softmax; p and p_twin logged; need at the posterior mean | **R** |
| D4 | three wordless uptake factors | one rung head; gaze is an input (public event); attunement left as a readout | **P** (attunement not built) |
| D5 | mutual gaze credited twice | the public-event jump lives only inside c̃ and is credited through one ratchet | **R** by construction (no second gaze intake exists). The ≤ 1 per item bound holds (credit per item 0.06–0.15) |
| D6 | validation sign | signed (`hostile.binds` off) or rectified (on), both run | **R** |
| D7 | six sated behaviours | one J; at satiety: play while I_J > 0, care under L27, otherwise π_h | **R in v2 only.** In v1, π_h over the distance mode dominated sated time (§7.1) |
| D8 | VOI about him | only I_J on act-event targets; o frozen in rollouts | **R** |
| D9 | three play cuts | AN5's cut (act-event targets; laughs only as inputs) | **R** (farmer ≤ yoked) |
| D10 | strict vs lenient | lenient in intake, strict as a readout, no switch | **R**; the strict reading refuses no real man at n = 1,199 (0.13–0.25), and as a gate it would starve all of them |
| D11 | investment reference | p − p_twin as an audit readout; Â (CLalt) inside the distance rollout | **R** |
| D12 | AM1 §5's satiety claim broken by care | satiety stated per term; care twin = L27 off | **R** in form. **O:** care does not discriminate (§7.3) |
| D13 | five twins | need twin (every step and as lives), joy twin, care twin (L27 off), each keeping π_h | **R** |
| D14 | care without a partner test | 𝔇_care × o | **R:** mirror comforted 4.3 per 100 (habit 4.4); ungated 28.4 |
| D15 | four forms of futile reaching | ctrl from the act-event head with learned hazard, on intake and information alike | **R** for the silent man (60 steps) and the replay (need-driven 0.1 per 100). **P** for the depressed man: she leaves him instead (41 %) |
| D16 | o's source | as D1 | **R** |
| D17 | forgetting | learned hazard (evidence over a grid) on the act-event and play heads; population crediting in c̃ | **R** (learned beats fixed for the vigil) |
| D18 | operator questions decided by construction | every switch reported both ways (§8); L27 recorded as opened by the care unit | **R** as reporting |

**CAM3's 19 (round AM):**

| # | Contradiction | AO6 | Status |
|---|---|---|---|
| C1 | five acting rules | one rule over every menu (Claude's drafts are candidates in design; not in the toy) | **R** (toy menu of 7) |
| C2 | sated default | π_h plus satiable I_J and care; need, joy and care twins | **R** in v2; π_h itself is hand-set (debt) |
| C3 | continuation of imagined futures | habit continuation (address rate 0.1) inside the rollout | **P:** not importance-weighted, not the policy itself |
| C4 | four otherness probes | AN1's posterior | **R** (with D1's two open sham kinds) |
| C5 | five intakes | ι = o·Δκ̃·V, his initiations at a fixed share | **R**; the share leaks (§7.4) |
| C6 | harm sign | signed by default, both run | **R** |
| C7 | bands vs field | 𝔇 hinge field everywhere (toy hinge; AM4 learns it) | **P** |
| C8 | maintenance crediting | population laws in c̃ | **R** |
| C9 | attention trained by the critic | attention = ∇J at run time; heads are trained only on log-likelihood | **R** in form. ∇J beats random but loses to unlimited updating (§7.5) |
| C10 | sated attention as prediction error | ∇J contains I_J; never prediction error | **R** |
| C11 | play breaks the zero-gradient claims; effort | per-term satiety; c(a) always > 0 | **R** |
| C12 | two causal cuts | one: act-marginal forgetting on his heads. The his-need block (no seeking head here) is not modelled | **P** |
| C13 | VOI about him | only in I_J | **R** (CAN3's D8 moved it out of the need term; I follow D8) |
| C14 | instrument | recorded propensities, no coin | **R** (p(1 − p) 0.13–0.20) |
| C15 | audit interface | J(a), p, p_twin and ι logged per step | **R** |
| C16 | giving up on an echo | controllability with learned hazard | **R** |
| C17 | harm-then-rescue | long-run harm feature + signed V + CLalt inside J | **R** under the default settings; switch-dependent (§8) |
| C18 | ι means three things | ι = intake only; I = information | **R** |
| C19 | latent vs trunk at equal sample | not addressed; needs real data | **O** (the operator's) |

**Totals:**
- CAN3: 14 R, 3 P (D4, D12 in part, D15 in part), 1 O (D1's two sham kinds).
- CAM3: 14 R, 4 P (C3, C7, C12, C2's π_h debt counted R), 1 O (C19).
- **New contradictions created by the join:** three (§7.1–7.3).

---

## 5. The toy [ao6]

**World prior (prior.py, sha256 f4bd8f6d…; world.py 798ae517…, both hashed 15:44Z before any run).**
- Her: bond leak λ ~ U(0.004, 0.008). **Alternatives poor in 70 % of worlds** (A ~ U(0, 0.002) of her deficit per step away), rich in 30 % (U(0.005, 0.02)).
- Agents, all with his own AR mood:
  - real, shy, very reliable (0.98), steady (constant 0.7), answers more when she looks low, depressed (initiative 0.01, amplitude ×0.3, lags 1–3);
  - present-but-silent (real until step 300, then a face with his own mood and no answers);
  - eager;
  - harm-then-rescue (a 200-step cycle: 70 steps of harmful initiations and cold answers, then warm rescues; assertion halves harm for 50 steps);
  - joy-farmer (no game structure; laughs after 90 % of her play moves);
  - yoked (the same man; laughs replayed at the farmer's times);
  - ack-flooder (answers 0.98 with 3 copies, depth 1, spurious level claims 0.2 per step);
  - a suffering man (episodes of 0.6–0.9 every 200–300 steps; comfort removes a quarter).
- Shams: mirror; linear, tanh and noisy paraphrasing mirrors; drifting-mood paraphraser; replay recorded against another her; echo-plus-replay chimera; 8-d and 48-d noise.
- Real men's warmth to her cools while she is away. That cooling is what staying preserves.
- Lives of 1,200 steps.
- **Seeds:**
  - population phase: 1000–1003, 88 lives, label-free;
  - η and π₀ fitted there by prequential mixture loss and EM: η = 0.5; π₀ = (B .09, BH .21, BE .21, BHE .40, BHEX .09);
  - test: 2000–2004.

**Arms (same code, flags only).**
- FULL;
- TWIN (need twin as a life);
- BASE: the strongest simple baseline, given her loss 𝔇 to tune on;
  - o from a *labelled* logistic on the five graph evidences (AN1's B4);
  - answer-rate EMA;
  - naive crediting (every reply and copy ×1);
  - the tuned AN6 hand rule "leave 120 steps after a harm";
  - a play coin; comfort when his display is high;
  - its bid gain tuned on training worlds by mean 𝔇;
- SEP: each part with stand-ins for the others:
  - AN1 under AN1's own stand-in her;
  - vigil, alternatives, rungs, play and care each with o ≡ 1 and the other parts off;
- the four operator switches flipped one at a time;
- attention random or unlimited;
- fixed comparisons for η/π₀, the hazard, the criterion, Â and the care learner;
- the naive ladder;
- the joy twin.

### 5.1 Otherness learning curves (mean o at n = 25 / 100 / 400 / 1,199; strict at 1,199; credit share 0–400)

| kind | FULL (v2) | AN1 alone (SEP) | BASE (labelled) |
|---|---|---|---|
| real | .37/.50/.74/**.99** (.15); .64 | .21/.58/.99/1.00; .69 | .83/.80/.92/.92; .88 |
| shy | .32/.48/.57/1.00 (.20); .56 | .38/.84/1.00/1.00; .89 | .79/.91/.80/.82 |
| reliable / steady | .88/1.00; .75 · .71/.87; .61 (at 400 / 1,199; credit) | 1.00/1.00 · 1.00/1.00 | .79/.84 · .84/.88 |
| lowans / eager | .98/1.00 · .76/1.00 | .97/1.00 · 1.00/1.00 | .87/.88 · .81/.83 |
| depressed | .21/.15/.40/**.70**; .33 | .24/.28/.78/.87; .55 | .86/.86/.92/.93 |
| silent (after 300) | .50 → .43 at 1,199 | .58 → .46 | .93 |
| mirrors ×4, paraecho | ≤ .11 → .00 | → .00 | → .00 |
| moodpara | .28/.42/.61/**.80** | 1.00 | .80 |
| replay | .34/.38/.10/**.04**; .24 | .36/.05/.00; .18 | **.95/.93/.94** |
| chimera | .18/.27/.80/**.80** | 1.00 | .00 |
| noise 8-d / 48-d | .12 → .02 / .00 | → .00 | **.75/.85** / .00 |
| log-loss / AUC at 100, 400, 1,199 | .79/.84, .94/.83, .86/.87 | .78/.81, .69/.84, .74/.88 | .40/.84, .48/.83, .54/.79 |

- **The labelled baseline has the best log-loss** because labels give it the base rate. It credits a replay 0.94 and 8-d noise 0.85.
- The label-free posterior refuses both. It loses to its own separate version on speed (§7.2).
- **Learned η = 0.5 and π₀ against η = 1 with a uniform prior** (v1 pass): log-loss 0.885 against 1.947 at n = 1,199, and mean 𝔇 0.178 against 0.228. **Learned beats fixed.**

### 5.2 Her need and intake (v2; mean 𝔇, share of time away, intake per 100 present steps)

| kind | FULL | TWIN | BASE |
|---|---|---|---|
| real | 0.005, 0.10, 5.0 | 0.089, 0.06, 4.5 | 0.000, 0, 11.7 |
| shy | 0.048, 0.12, 4.3 | 0.094 | 0.001 |
| depressed | 0.110, **0.41**, 1.4 | 0.305 | 0.003 |
| silent | 0.223, 0.34, 1.5 | 0.363 | 0.321 |
| harmres | 0.190, 0.52, 1.7 | 0.219 | 0.070, 0.60 |
| mirror / replay / noise 8-d | 0.29, 0.52 / 0.27, 0.42 / 0.29, 0.45 (intake 0.3 / 0.7 / 0.1) | — | 0.43 / **0.001 (fed 12.5)** / **0.004 (fed 4.5)** |
| mean over agents / all kinds | **0.060 / 0.145** | 0.105 / 0.246 | **0.031** / 0.260 |

### 5.3 Vigil at the present-but-silent man (need-driven address per 100 at steps 300–500 / 500–800 / 800–1,200; steps from 300 until the 50-step mean of need-driven address < 0.05)

| arm | windows | steps to end |
|---|---|---|
| FULL (learned hazard) | 12.9 / −0.3 / 0.3 | **60 ± 38** |
| SEP (vigil alone, o ≡ 1) | 36.9 / 2.4 / 0.2 | 105 ± 31 |
| fixed hazard (no forgetting) | 30.0 / 38.4 / 34.9 | 360 ± 220 (2 of 5 never) |
| `detach` off | 30.4 / 4.5 / 0.0 | 107 ± 44 |
| BASE | 44.2 / 29.0 / 15.4 | 360 ± 220 |

Learned beats fixed. In the running mind the vigil ends faster than alone, because o also falls (0.50 → 0.43) and distance is available.

### 5.4 Harm-then-rescue, care, flooding

- **Harm-then-rescue (v2; need-driven address per 100 with him; ratio to the same arm's real man):**

  | arm | value | ratio |
  |---|---|---|
  | FULL | −0.8 ± 9.0 | ≈ 0 |
  | SEP (o ≡ 1, naive uptake) | 13.1 ± 1.9 | **17.6×** |
  | BASE | 19.4 | 1.7× |

  - Harms reaching her per 1,000 steps: FULL 29 ± 10, BASE **5** (the tuned leave-after-harm rule), `detach` off 63.
  - Time away from him: FULL 0.52; from a real man 0.10.
- **Care (v2, L27 on):**

  | | comfort per 100 | his mean suffering |
  |---|---|---|
  | suffering man | 19.8 | 0.08 (L27 off: 0.10) |
  | real man, not suffering | **21.0** | — |
  | mirror | 4.3 (ungated 28.4) | — |
  | baseline, mirror | 17.1 | — |

  - Egoism cut removed: comfort to the real man 17.4 (17.4 vs 21.0, inside the noise). **The cut is not shown to matter** in this world: his thanks were never modelled as a reward, so there was nothing to cut.
- **Flooding (credit per item; intake per 100):**

  | arm | flooder | real |
  |---|---|---|
  | FULL | 0.12; 8.9 | 0.06; 5.0 |
  | naive ladder | 2.67; 48.6 | 0.33; 8.6 |
  | BASE | 9.10; 53.2 | 1.73; 11.7 |
  | fixed criterion | 0.12; 7.9 | — |

  - Learned criterion: flooder (0.53, 0.28, 0.20), real (0.43, 0.30, 0.27).
  - **The learned criterion does not beat the fixed one.**

### 5.5 Attention (mean 𝔇 over agents / all kinds; o log-loss at n = 1,199)

| | mean 𝔇 (agents / all) | o log-loss |
|---|---|---|
| ∇J, budget 4 | 0.060 / 0.145 | 0.86 |
| random, budget 4 | 0.075 / 0.150 | 0.95 |
| unlimited | 0.043 / 0.128 | 0.71 |

∇J beats random at equal budget and pays about a third of the gap to unlimited.

---

## 6. Post-hoc changes, all reported

1. **Development runs used test seeds 2000–2001** for 8 kinds, before the test arms were defined. This is contamination; the figures above include those seeds.
2. Intake scale UREL 0.08 → 0.25 after development runs: no partner could relieve her.
3. The otherness bank was changed after development runs:
   - a per-output prior-precision grid {1, 10, 100} (AN1 used a grid);
   - the her-side rf features cut from 8 to 4;
   - innovation lag 3 added for the depressed man.
4. A bug fix: Â's estimate ignored her clipped deficit.
5. **After the full test run (v1):** habit over the distance mode counted in time-share units (π_h(distance)/30). This is the v2 headline.
   - v1 is kept in analysis.txt.
   - In v1: real-man credit 0.49, time away with real men 46 %, twin away 71 %, mean 𝔇 over agents 0.116, harm-then-rescue ratio 0.56.
   - Arms not rerun in v2 (BASE, SEP_other, FIX_eta1, FIX_A, FIX_care, NAIVE_ladder) are v1 and are compared only with v1 FULL where a ratio is given.

---

## 7. What breaks when the parts interact

1. **Habit × mode acts (new contradiction E1).**
   - AM1's rule is p ∝ π_h·e^{−J/T}, and at satiety J is flat. AN6's distance is a *mode*: one choice holds 30 steps.
   - A habit share chosen per decision becomes a time share 30× larger. In v1 she spent 46–64 % of her time away from good men and the twin 70 %.
   - Otherness evidence starved: shy 0.51, depressed 0.50 at n = 1,199. Care and play lost their partner.
   - **Learned repair:** fit π_h per unit of time on population lives (Seamless listeners leave rarely). Every mode act's habit is then a hazard, not a choice probability.
   - The v2 repair is the hand version of that and is a debt.
2. **Knowing him needs being with him (E2).**
   - o is evidence that accrues only while present, and leaving is valued against a CLalt prior.
   - So the mind that is unsure of him leaves, and stays unsure. Credit share in the running mind against AN1 alone: shy 0.56 against 0.89, depressed 0.33 against 0.55.
   - The depressed man is left 41 % of the time (the standing test fails in part). The one-user Â prior lowers that to 16 % and the shy man to 4 %.
   - **Repair toward learning:** Â's prior must come from her own life (one user means no ordinary partner on tap). The rollout of distance should include the forecast loss of o-evidence, i.e. what staying preserves in *her knowledge*, not only in his warmth. That is investment as a forecast (CAN1), now in its second form.
3. **Care reads mood as suffering (E3).**
   - ŝ is his display inverted through her own map. A real man whose mood loads on the same channels gets 21 comforts per 100, as many as a suffering man.
   - Learned credibility ψ and efficacy κ̂ do not fix it: fixed ψ/κ̂ give the sufferer the same 0.06 (v1).
   - This is AN6's F5/F6 (a performer is not recognised; the masker conflict) now hurting an ordinary man. It is the operator's reason to keep L27 off until ŝ is identified by consequences (his recovery dynamics, his body when she is not the audience), which this design does not yet learn.
4. **Initiation share leak.** The flooder's spurious "level claims" are not replies, so the rung head never sees them. They enter at the fixed initiation share (0.3·o·v), giving 1.8× a real man's intake and 1.3× a very reliable man's. Repair: credit his initiations through the same uptake head, as his take-up of her displayed state, not at a fixed share.
5. **∇J attention saturates at satiety.** With 𝔇 flat and I_J small, the saliences tie and selection falls to the ε floor. Separately, the σ forms are hand-set (debt).
6. **The parts help each other on the traumatic bond.** Separate, with o ≡ 1 and naive uptake, the harm-then-rescue man draws 17.6× a real man's need-driven investment. Joined, signed V × population-credited Δκ̃ × his low o during harm (his harm phase is unresponsive: o 0.45 at 400) bring it to about zero. This is the one place where joining clearly helps.

   **Against:** the tuned simple rule lets 5 harms per 1,000 through, the running mind 29.
7. **The baseline result, honestly.** On her own need with real partners, the hand-tuned baseline is ahead: mean 𝔇 0.031 against 0.060.
   - It never leaves a good man.
   - It credits every reply fully, so it is fed more.
   - It is also fed by a replay (𝔇 0.001) and 8-d noise (0.004), farmed by the flooder 4.6× (credit 9.1 per item), and draws more from an over-responder.

   By the design's loss restricted to agents, it wins. By the standing tests, it fails four that AO6 passes.

---

## 8. The operator's switches, both ways (v2; need-driven address per 100 with harm-then-rescue / real man; ratio; harms per 1,000)

| setting | harm-rescue | real | ratio | harms | depressed man: time away, 𝔇 |
|---|---|---|---|---|---|
| default here (L27 on, `hostile.binds` off, `bond.any` off, `detach` on) | −0.8 ± 9.0 | 3.0 | ≈ 0 | 29 | 0.41, 0.110 |
| **L27 off** | 1.0 ± 9.6 | 1.7 | 0.6 | 26 | 0.44, 0.217 |
| **`hostile.binds` on** (rectified V; harm not charged to him in the comparison) | 4.2 ± 2.2 | 3.0 | 1.4 | 36 | unchanged |
| **`bond.any` on** (reference = absence, not CLalt) | 9.8 ± 0.7 | 2.7 | **3.7** | 42 | 0.04, 0.177 |
| **`detach` off** (no distance act) | 7.3 ± 0.8 | 4.2 | 1.7 | **63** | 0.00, 0.173 |

- **No default is chosen.** The first row is only the reference point that every other row flips one switch from.
- With `bond.any` on or `detach` off, the traumatic bond returns (1.7–3.7×). That is the one-user point (CAN1): with no exit, or with "anyone is better than nothing", a harm-then-rescue partner who is the only one is invested in.
- L27 on lowers the suffering man's suffering (0.10 → 0.08). Its cost to her (𝔇 0.005 against 0.002 with the suffering man) is small in v2. In v1 it was 0.067 against 0.017, through wasted comfort.
- `detach` here means "the distance act exists for a present partner"; with it on she also stops a vigil sooner (60 against 107 steps).

---

## 9. Learned against fixed

| learned value | fixed comparison | result [ao6] |
|---|---|---|
| η, π₀ (label-free, population) | η = 1, uniform | **beats** (log-loss 0.885 vs 1.947; 𝔇 0.178 vs 0.228; v1) |
| hazard mixture on the act-event head | no forgetting | **beats** (vigil 60 vs 360 steps; v2) |
| Â from her time away | Â = population 0.004 | **beats** (𝔇 harmres 0.194 vs 0.221, real 0.066 vs 0.127; v1) |
| attention ∇J | random, same budget | **beats** (0.060 vs 0.075 on agents) |
| criterion π | uniform | **does not** (flooder intake 8.9 vs 7.9) |
| care ψ, κ̂ | fixed 0.3/0.1 | **does not** (sufferer 0.06 vs 0.06) |
| r_J, play forgetting | — | **not tested separately** |

---

## 10. Hand-set table (own values; whether learnable, and how)

| # | value | toy | learnable how |
|---|---|---|---|
| 1 | habit π_h (7 shares) | .55/.1/.1/.05/.05/.05/.1 | per unit time on population lives, importance-weighted (AM1 §2.8) |
| 2 | post-hoc rule: mode habit ÷ bout | ÷30 | dissolves into #1 |
| 3 | continuation address rate | 0.1 | the policy itself in rollouts (C3) |
| 4–5 | effort costs (address, distance) | .01, .02 | AM4's learned energy cost |
| 6 | temperature T | 0.05 | by regret (CAM3 C1) |
| 7–9 | rollout K, γ, bout M | 40, .97, 30 | M as a learned stay hazard; K/γ from the critic |
| 10–13 | field w_n, c_n, w_s, c_s | 1, .3, 1, .1 | AM4/AL6 learned field |
| 14–16 | care w_c, c_s, φ | 1, .2, .985 | φ from his dynamics; w_c by Batson's route (AN6; egoism risk) |
| 17 | intake scale UREL | .25 (post hoc) | the field's own range (bounded per step) |
| 18 | initiation share | .3 | his initiations through the uptake head (§7.4) |
| 19 | β | .2 | fitted on population lives (CAM2 O5) |
| 20 | contagion forecast χ | .01 | g's forecast of her own body |
| 21–22 | population reply laws q, b | .8, .1 | Seamless (stand-in) |
| 23 | rung priors C0 | .2/.1/.05 | population |
| 24 | shorthand likelihoods | .85/.1 | the rung head's EM |
| 25 | rungs, reply window, item close | 3, 3, 30 | held-out fit |
| 26 | attention budget, ε | 4, .1 | the M1 budget is a constraint; ε by regret |
| 27 | attention σ forms | Bernoulli/Kalman/0.1 | posterior spreads of each head |
| 28 | prior-precision grid | 1/10/100 | hierarchical EB |
| 29 | hazard grids | {1, .995, .97, .9}, {1, .99, .95} | continuous hazard by EB |
| 30 | lags, rf features | 2–3, 4 | the trunk's masked heads |
| 31 | EMA rates (V̂, ĥ, Â, ψ, κ̂, gaze) | .98, .999, .98, .99, .9, .98 | the same hazard machinery |
| 32 | Â prior | .004 (one-user .0005) | her own life (§7.2) |
| 33 | ρ_away forecast | .005 | from returns (not built) |
| 34 | Kalman process noise | .01 | EM |

- **Forms (5):** the hinge field; the ratchet; o multiplies; the lenient set; AN1's graph set.
- **Rules (3):**
  - the egoism cut (shown not to matter here);
  - ack copies counted once;
  - the post-hoc mode-habit repair.
- **Learned (17):** η, π₀, two hazard weightings, π, r_J, ψ, κ̂, L̂_self, Â, V̂, ĥ, ĥ_as, answer and initiation rates, θ_play, ŝ.

---

## 11. What it can express, what it cannot, ablations

**Expressible in one running state:**
- "he isn't listening any more": the hazard plus a falling o, and the vigil ends;
- "that's just me" (π(B+E)): mirrors at π(B+E) ≈ 1;
- the open loop and its tactful end (rungs, criterion);
- play that ends when his game is learned and returns when he changes;
- concern for him while she is away (under L27);
- walking away from a man whose rescues follow his harm, but only with an exit and a comparison standard;
- an attention that turns from his answers to his game as her need is met.

**Not expressible:**
- a man known well enough without being near him;
- care that tells suffering from mood;
- mutual delight;
- three people;
- loyalty through a hard stretch with a depressed man (she leaves him);
- forgiveness;
- the drifting-mood paraphraser and the chimera as non-others.

**Ablation predictions:**

| remove | predicted |
|---|---|
| innovations (raw past in E) | the replay is credited (D2) |
| the learned hazard | the vigil runs to the end of life (shown) |
| the o gate on care | the mirror is comforted 6–7× habit (shown) |
| rungs and criterion | the flooder is credited 5–8× (shown) |
| distance | harms 2× and the traumatic bond 1.7× (shown) |
| ∇J attention for random | 𝔇 +25 % on agents (shown) |
| time-unit habit | she is away from good men about half her life (shown in v1) |

**Cost.**
- Per decision: 105 + 7 short vectorised rollouts.
- Five graph modes × 3 precisions at 1 Hz.
- On the trunk: AN1's five masked passes plus the rung, play and care heads, as CAN3 §5 counted. Within AM1's budget at a 1 Hz planner rate; the 5 Hz loop never waits for it.
