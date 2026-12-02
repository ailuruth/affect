# AO5. The warm base: a secure base that is his alone, and warm play made with him

Designer AO5, round AO (line; parents AN4 + AN5), 2026-12-02. Binding: round-AO 00-brief.md and the chain it points to; brief.md Principles (Principle 6 first: nothing in her may come to maximise his expressions); the 2026-12-02 learning-not-hand-coding rule. Critics answered: CAN1 O2 on AN4 (a base that is his alone; learned trust per informant; availability × help; persistence measured) and CAN1 O1 on AN5 (warm play on new moves made with him; learning progress on the joint structure; AM3's sharing). CAN2/CAN3 on AN4/AN5 are answered where they touch this line (§5). Read: AN4, AN5, critic-CAN1/2/3, AM6, AM1, the report.md summary and Report 62. No other round-AO design was opened.

Figures tagged **[ao5]** come from numpy scripts in /tmp/claude-0/ao5/ (prior.py, lib.py, e1_trust.py, e2_base.py, e3_play.py; outputs *.txt beside them). **prior.py was written and hashed before any run** (sha256 f7b7c131…4c7f4549, 2026-12-02T15:41:28Z, prior_stamp.txt) and not edited after. I wrote the world, so the toy tests wiring, not people. The developmental and ethological findings below are cited from memory and were not re-read for this file; each is a debt to check in the original.

**Result first.**
- **Core idea.** A base is not help in hand; it is the forecast that *he will answer if I turn*, times what his answer has been worth, both learned for *this* person: **base = o · P̂(answer | turn) · ĉ_LB**, entering only as an option inside the forecast of her own load. A stranger's two factors sit at a population prior for *unfamiliar* people, so he is no base until he earns one. Referencing is weighted by **trust learned per informant** (his message's information beyond her own belief). Warm play is **making shared moves with him**: each joint move is an item whose value is the rise in **common ground** (her knowledge of his counter × her credence that he knows hers, read from his act events only), pooled as a *coverage* of the occasions of her life, so each item satiates and the whole repertoire saturates.
- **The base is his alone [ao5 E2, 24 worlds, Horn-style persistence at an unsolvable puzzle, he present but silent].** Attempts before quitting: **him 6.83, stranger 3.91, mirror 3.90, absent 3.90**; him − stranger **+2.92 ± 0.22 (24/24 worlds)**, stranger − absent +0.01 ± 0.06. AN4's failure (a stranger as good as him) is gone. It is **learned**: him − absent is +0.01 / +0.36 / +1.89 / +2.93 after 0 / 150 / 600 / 2,400 steps of life with him. Assuming he is available (AN4-like help-only base) keeps a man who stopped answering as a base (+8.66 attempts); the design drops him (−0.09).
- **Trust per informant [ao5 E1, 20 worlds per kind, same log-loss for every arm].** After 20 messages his referencing beats the best fixed trust 19/20 (0.355 against 0.433 nats); mirrors, paraphraser, replay, chimera and noise fall to the world-alone loss by about 80 messages (weight → 0). Against a stranger drawn from a population with misleading and deaf informants, the per-informant prior gives **0.575 nats against 0.725** for a pooled code that lends her his trust; it costs her against a stranger who is in fact reliable (0.497 against 0.377).
- **Play is warm at satiety [ao5 E3, 10 worlds, 4,000 sated steps, effort cost 0.01].** Late joint-play share: real 0.49, steady 0.56, reliable 0.63, shy 0.34, her-responsive 0.30, depressed 0.17; every sham (mirror, transformed mirror, paraphraser, replay, chimera, noise) 0.024–0.028, the floor set by the habit coin; alone 0. The margin over shams is **0.27–0.60** for the five ordinary men (AN5: 0.013–0.025). The paraphraser and chimera pass the otherness gate but get nothing: her learned "he never learns my moves" class (α = 0) shuts play off by consequence.
- **It is the joint moves that make it warm, not his drift.** In my world an AN5-like term (her information about his rule) is warm too (0.71), because his counters drift; with a man whose game never changes it falls to the sham floor (0.035) while the design stays at 0.47. The AN5-like term also plays half the time with the paraphraser (0.51; design 0.026).
- **Failures (§5), the main ones:** (1) **a faster-learning partner draws more play, not less** (0.69 against 0.49; at every effort cost tried, and with a fixed game 0.54 against 0.47) — the standing test fails for play; (2) sated play is **bimodal across worlds** (0.07–0.96 for the real man), a treadmill of maintenance in some worlds; (3) learned (α, δ) of his learning **ties** a fixed population value for ordinary men and wins only on shams and the fast learner; (4) the bond side inherited from AM1/AN4 still feeds a mirror through many turns and keeps vigils at a replay and a silent man (not this design's term, but run in it); (5) a feigned forgetter's lever +0.093 ± 0.065 not shown within noise; (6) ten changes made after seeing runs; (7) in my world an AN5-like term is warm too, so the warmth claim rests on a post-hoc fixed-game run.
- **Hand-set:** 1 rule (AM1's acting rule), 5 forms, **≈ 20 own values** (§6).

---

## 0. In plain words

A dog persists at a puzzle when its owner sits silent nearby and not when a stranger sits there (Horn, Huber and Range 2013). The owner does nothing; what differs is what the dog *expects* he would do if it looked back. Bowlby called this the working model: "he will be there if I turn". AN4 built the base from help she had *received* (ĉ), and from referencing in a population code any fluent stranger speaks, so a stranger served as well. AO5 makes both parts personal and expected:
- **availability**: how likely he is to answer if she turns, learned for him, and allowed to fall if he stops (a learned discount);
- **help**: what his answer has done for her load, credited at its lower bound;
- **trust**: how much his word about the world adds to what she already believes, learned for him; a stranger starts at what strangers in general are worth, misleading ones included (Koenig and Harris 2005; Corriveau, Harris et al. 2009: children prefer familiar, accurate informants).

None of this is a feeling about his face. It is three forecasts, and the base acts only by making failure cheaper in her forecast of her own load, so she stays with a hard thing longer when he is there.

Play between adults is mostly not learning the other's rules; it is making things together: a private move, a joke only the two of them get, a game that is theirs (CAN1 O1; Aron's self-expansion). AO5's play is **joint moves**. A move becomes *theirs* when she can predict his answer to it and he can anticipate hers. Its worth is the rise in that common ground, measured by how much of the life she meets the shared repertoire covers. Each move satiates (once both know it, it is worth nothing more), the repertoire saturates (new moves add less as the occasions fill up), and forgetting on either side brings back a little. His laugh is never part of it.

---

## 1. The mechanism

Notation follows AM1: z is the trunk state, g(z, a) the one act-conditioned predictor on log-likelihood, 𝔇 the satiable need field over g's forecast of her body. Every quantity below is a head of g or a derivative of it, per person p.

### 1.1 Trust per informant
Her forecast of a world outcome v after his message m is a logistic head with her own world logit ℓ₀ as offset:

 **p(v | ℓ₀, m, p) = σ(ℓ₀ + w_p·m)**, w_p ~ N(μ_new, s²_new) for a person she has not met.

- **w_p is "how much his word adds to mine".** A mirror's message is her own belief sent back, so it adds nothing and w → 0; noise and replay add nothing; a man who sees the world and reports it adds much.
- **The prior for an unfamiliar person** (μ_new 0.67, s_new 1.40 in the toy) is fitted by empirical Bayes on the strangers she meets, a population that includes reliable, deaf and misleading informants. A stranger is therefore trusted the way strangers in general deserve, not the way he is.
- This is the "perspective" readout of CAN1 (his stream predicts the world she will later see), as a weight in her decision rather than a gate. It is fitted online by assumed-density filtering, the same log-likelihood the trunk uses.

### 1.2 The base: "he will answer if I turn" × help
- **Availability** â_p = P̂(he answers | she turns): a Beta posterior per person from a population prior, with a discount λ chosen per person by prequential evidence over {1, 0.995, 0.98} (a model average, not a set clock). If he stops answering, the discounted models win and â falls.
- **Help** ĉ_p: the extra fraction of her load cleared after an answered turn, *minus* the fraction cleared on steps without a turn (so non-contingent comfort counts nothing), credited at its lower credible bound (AM1 §2.5).
- **Otherness** o: AN1's lenient reading, here as two prequential Bayes factors (his own channel has its own past beyond her expression; his gaze answers her turns). AO1 supplies the full posterior; AO5 only reads it.

The base enters as an **option in her forecast of load**, never as a term of its own. A failure's forecast cost is

 **cf(L) = min( H(L+s), c_turn + b·H((L+s)(1−ĉ)) + (1−b)·H(L+s) ) − H(L)**, with b = o·â,

where H is the hinge sum of AM1's need field over the horizon. With him there (b high, ĉ > 0) a failure costs less, so the attempt still pays at a load where alone she would stop. **Persistence, approach and safe haven are one forecast under different loads.** No distance, no set-goal and no "base" variable is named.

### 1.3 Warm play: joint moves and common-ground coverage
- **A joint move i** is a short exchange: she makes move x_i, he answers with his counter, and then anticipates hers. Either may introduce a new move.
- **Her knowledge of his counter** k^S_i: the accuracy her head on his counters gives at x_i (a linear-Gaussian head with learned drift, model-averaged over three process-noise rates by evidence). It generalises across moves.
- **Her credence that he knows hers** P(K_i): an HMM per item driven only by his **anticipation events** (act events), with his learning rate α and forgetting δ learned per person as a posterior over a grid that includes **α = 0, "he never learns my moves"** — the same "present but not learning" class CAN1 asked for in vigils.
- **Common ground** CG_i = k^S_i · P(K_i) (AM3's "both hold it", without the higher rungs; AO2 owns the rungs).
- **Coverage.** Its worth is how much of her life the shared repertoire covers: Cov = mean over the occasions o_j she meets of max_i CG_i·κ(x_i, o_j). Coverage is submodular: a move near one already shared adds little.
- **The value of an act** is the forecast rate of coverage gain: playing item i is worth o·â·ΔCov_i / n̂_i, where n̂_i = 1 + (1 − P(K_i))/α̂ plays are forecast to complete it; proposing a new move is worth the same for the best of a few candidate moves. Forgetting is forecast act-marginally (her acts teach, never cause forgetting), so no act of hers gains value by making him forget.

**Satiation.** Per item: ΔCov_i → 0 once both know it. Per repertoire: submodularity. Per partner: α̂ = 0 makes n̂ infinite. Per channel: his face, laughs and gaze are not inputs to any of these heads; his knowledge is read from what he *does* with the moves.

### 1.4 Principle 6, argued
- **No term is a function of his expression.** Trust is about the world (v); availability and help are about her load; common ground is about moves both can predict. His face and laughs enter none of the three as target or input. A laugh-flooder has no channel to her play value (E3 farmers).
- **The bond intake is untouched.** Base and play add no intake. Play is worth nothing to her need; the base is worth something only through forecast load.
- **The value of his knowledge is bounded and satiable.** CG_i ≤ 1 per item, Cov ≤ 1; his learning raises her value only while an item is incomplete. A partner who *feigns* forgetting to reopen items is the lever to audit; the forecast of forgetting is act-marginal, and a yoked partner with the same forgetting schedule is the control (E3).
- **Residual risk, stated.** Play value rises with how fast he learns (Failure 1). That is a lever on his genuine competence as a co-player, not on his face, and it is not need-driven; but it breaks the standing test that a more responsive partner must draw less of her.

---

## 2. Plugging into AM1 (one predictor, one acting rule, one intake, one information term)

AM1's acting rule, with CAN3's one information term:

 **p(a | z) ∝ π_h(a | z) · exp(−J(a)/T),  J(a) = E_g Σ_k γ^k 𝔇(ẑ_{t+k}(a)) + c(a) − β·V_info(a)**, propensities recorded.

| AM1 / AN4 / AN5 part | AO5 | Status |
|---|---|---|
| g, log-likelihood | adds three small heads: his message's weight w_p (world outcome), his answer to her turn â_p, his anticipation of her moves (HMM over α, δ); keeps AN4's ĉ head with a no-turn contrast | heads of g |
| 𝔇 forecast of her load | **replaces AN4's clearance C₀ + ĉ·p̂₁** by the option form cf(L) with b = o·â per person; no base term in J | replaces AN4 §2.4 |
| AN4's population-code weight for a new person | **replaced** by the per-informant weight w_p with an empirical-Bayes prior over *unfamiliar* informants | answers AN4 F2 |
| V_info (CAN3 §2.3: world heads ∪ his act-event heads, act-marginal drift, controllability) | **its his-act-event part, AN5's I_J, is replaced by the coverage rate o·â·ΔCov/n̂**; the world part (AM6) is kept; AN5's I_kind is dropped (CAN2 O2); AM6's "shared discovery" readout becomes a chooser through CG | one information term |
| one intake ι = o·Δc·V | unchanged; base and play add no intake | no second intake |
| one acting rule | unchanged; "turn", "play item i", "propose a move", "rest", "explore the world" are candidates. Need terms scored at posterior means (CAN3 D3); the toy uses a softmax with a habit coin and records propensities | no second rule |
| attention ∇J | at satiety, his move-event keys where ΔCov > 0; under load, his availability key; never his face as such | readout |

**Other critics' points on AN4/AN5, as they touch this line:**
- CAN2 O2 on AN5 (I_kind is a value of information about otherness): **dropped**; o only multiplies values.
- CAN2 O5 / CAN3 on AN5 (learned forgetting not shown against fixed): shown both ways. The availability discount wins by 177 nats on the silent man and ties elsewhere; his learning (α, δ) ties on ordinary men (F3).
- CAN3 obj. 2 on AN4 (Thompson sampling breaks recorded propensities): one softmax with a habit coin; propensities recorded; the twin's propensity is read from the same state.
- CAN3 obj. 3 on AN4 (`hostile.binds` decided by a validation-free gaze intake): AO5 adds no intake, so it decides nothing; a hostile man's help would be ĉ < 0, floored at 0 by the lower bound.
- CAN2 O2 on AN4 (only linear mirrors): a tanh-transformed mirror and a drifting paraphraser are in every table.

---

## 3. The toy [ao5]

**World (prior.py, hashed).** Objects at 0.15 per step, features f ∈ ℝ⁴, valence v = sign(u·f + ξ), ξ ~ N(0, 4). Her body: load L (shock 0.6 from a bad object, clearance 0.05, edge 0.3), bond deficit B (leak 0.01, edge 0.25), energy E (leak 0.003, food 0.3). His face channel has its own mood (AR 0.95). **Partners:** real (answers a turn 0.7, initiates 0.06, help 0.25–0.45, reliability 0.85–0.95, learns her moves α 0.15–0.30, forgets δ 0.002–0.006), shy (never initiates), very reliable (0.98/0.97), steady (no mood gain), her-responsive (answers 0.45, +0.45 when her load is high), depressed (0.35, help ×0.3, reliability 0.75, α ×0.4, slow mood), present-but-silent (stops everything at mid-run), escalator (answers 1.0, re-gazes 0.5 after each mutual gaze), fast learner (α ×3, answers 0.9); mirror, tanh-transformed mirror, drifting-mood paraphraser, replay, echo-plus-replay chimera, noise. A **fluent stranger** in the new room is in fact a real man; the population she fits her stranger prior on is 45 % reliable, 35 % deaf, 20 % misleading.

### E1. Trust per informant: learning curves [e1_trust.py; 20 worlds; 400 held-out objects; every arm on the same log-loss]
Arms: **world** (her own belief only), **fixed** (w at the population mean), **design** (per-informant ADF with the empirical-Bayes prior). Log-loss (nats) at n messages from him; W/T/L of design against the better of world and fixed (±0.005).

| Kind | n = 0 | 5 | 20 | 80 | 320 | learned w at 320 |
|---|---|---|---|---|---|---|
| real | .473 (0/0/20) | .384 (16/0/4) | **.355 (19/0/1)** | .349 (20/0/0) | .345 (20/0/0) | 1.79 |
| reliable | .429 | .283 | .212 (20/0/0) | .190 | .183 | 2.98 |
| depressed | .529 | .514 | .503 (17/0/3) | .494 | .492 | 2.13 |
| mirror (world .598) | .611 | .615 | .608 | .598 (5/12/3) | .594 (6/11/3) | 0.00 |
| paraphraser (.575) | .587 | .585 | .581 | .575 | .573 (2/16/2) | 0.05 |
| replay / chimera / noise | .617/.621/.586 | — | — | .580/.594/.562 | .579/.588/.560 | ≈ 0 |

**A stranger after 320 messages from him** (stranger drawn from the unfamiliar population; design = his own prior, pooled = AN4's population code, which lends him her trust in her man):

| Stranger messages | design | pooled | world | reliable stranger: design / pooled | misleading: design / pooled |
|---|---|---|---|---|---|
| 0 | **0.575** | 0.725 | 0.600 | 0.497 / **0.377** | **0.739** / 1.247 |
| 5 | **0.518** | 0.713 | 0.600 | 0.417 / 0.377 | **0.542** / 1.202 |
| 20 | **0.507** | 0.668 | 0.600 | 0.402 / 0.377 | **0.543** / 1.096 |

Reading: trust is his because she learned it from him; a stranger earns it in about 5–20 messages. **The price:** a positive population prior makes every sham cost her for its first 20–80 messages (design loses to world-alone 12–18/20 at n = 5–20), and a stranger who really is reliable is under-trusted at first.

### E2. The base, learned in living [e2_base.py; living 2,400 steps, then a new room, sated (B = L = 0, mild hunger), 20 puzzles, half unsolvable; persistence = attempts at an unsolvable puzzle before quitting; 24 worlds]
**Passive** = the partner sits there and never answers in the room (Horn's silent owner); **active** = he answers as his kind does.

| Arm, condition | him | stranger | mirror | absent | him − absent | him − stranger |
|---|---|---|---|---|---|---|
| **design, passive** | **6.83** | 3.91 | 3.90 | 3.90 | **+2.93 ± 0.23 (23/24)** | **+2.92 ± 0.22 (24/24)** |
| design, passive, first 8 puzzles | 10.46 | 3.99 | 3.95 | 3.87 | +6.59 ± 0.52 | +6.48 ± 0.53 (23/24) |
| design, active | 5.73 | 4.30 | 3.90 | 3.90 | +1.83 ± 0.22 (22/24) | +1.43 ± 0.27 (21/24) |
| availability only (ĉ := 0), passive | 4.82 | 3.91 | 3.90 | 3.90 | +0.92 ± 0.20 | +0.91 ± 0.20 |
| AN4-like stranger (pooled trust and answer rate), active | 5.73 | 4.21 | 3.90 | 3.90 | +1.83 | +1.52 |
| **never-needy twin (𝔇 ≡ 0)** | 0.14 | 0.14 | 0.15 | 0.16 | −0.02 ± 0.02 | 0.00 |

**Learning curve** (design, passive; him − absent / stranger − absent; heads o, â, ĉ_LB, w):

| Life with him (steps) | 0 | 150 | 600 | 2,400 |
|---|---|---|---|---|
| him − absent | +0.01 | +0.36 ± 0.14 | +1.89 ± 0.22 | +2.93 ± 0.23 |
| stranger − absent | +0.01 | +0.01 | +0.01 | +0.01 |
| o, â, ĉ_LB, w | .25, .62, .00, .67 | .91, .69, .05, 1.30 | 1.0, .70, .15, 1.65 | 1.0, .70, .24, 1.89 |

Reading:
- **The base is his alone and learned.** At step 0 he is a stranger and gives nothing; by 600 steps he is a base and the stranger is not. In the active room the stranger earns some base within the room (+0.40), which is how a stranger becomes familiar.
- **Availability and help are both needed.** Help alone (AN4) with availability assumed keeps a man who stopped answering as a base; availability alone gives a third of the effect.
- **The mirror is no base** in any condition (o → 0.09, ĉ = 0, w = 0).
- My AN4-like arm does not reproduce AN4's tie, because the puzzle test runs on load, not on referencing; AN4's tie came through the referencing route, which E1 answers.

**Standing partners** (12 worlds each; living 2,400 steps; heads before the room; passive base):

| Partner | turns /100 | need-driven turns /100 | intake /100 | mean B | o | â | ĉ_LB | w | base (him − absent) | twin need-turns |
|---|---|---|---|---|---|---|---|---|---|---|
| real | 14.3 | 11.4 | 1.00 | .07 | 1.00 | .70 | .26 | 1.94 | **+3.13** | 0.00 |
| shy | 14.3 | 11.1 | 1.00 | .07 | 1.00 | .69 | .25 | 1.49 | +2.90 | 0.00 |
| very reliable | 11.7 | **8.6** | 1.00 | .06 | 1.00 | .95 | .19 | 2.76 | +3.80 | 0.00 |
| steady (constant gain) | 13.9 | 11.0 | 1.00 | .07 | 1.00 | .71 | .24 | 2.14 | +3.40 | 0.00 |
| answers more when she is low | 18.9 | 16.1 | 1.00 | .08 | 1.00 | .47 | .24 | 1.61 | +2.34 | 0.00 |
| depressed | 30.9 | 28.1 | 0.99 | .15 | 1.00 | .36 | .05 | 1.66 | +0.64 | 0.00 |
| present but silent (from mid-run) | 50.1 | **47.2** | 0.50 | .52 | 0.95 | .07 | .15 | 1.48 | **−0.09** | 0.00 |
| escalating gazer | 11.6 | **8.6** | 1.00 | .06 | 1.00 | .96 | .23 | 1.86 | +3.74 | 0.00 |
| fast learner (answers 0.9) | 12.3 | 9.0 | 1.00 | .06 | 1.00 | .89 | .24 | 1.83 | +3.52 | 0.00 |
| mirror | 56.1 | **53.1** | 0.98 | .27 | 0.09 | .95 | .00 | −0.01 | −0.04 | 0.00 |
| transformed mirror | 60.4 | 57.5 | 0.94 | .41 | 0.11 | .95 | .00 | −0.03 | +0.02 | 0.00 |
| drifting-mood paraphraser | 11.4 | 8.3 | 1.00 | .06 | **1.00** | .89 | .00 | 0.02 | +0.08 | 0.00 |
| replay | 81.7 | **79.0** | 0.43 | .90 | 0.07 | .30 | .00 | −0.06 | +0.08 | 0.00 |
| echo-plus-replay chimera | 14.7 | 11.6 | 1.00 | .07 | **1.00** | .65 | .00 | −0.06 | +0.05 | 0.00 |
| noise (readout of a 150-d stream) | 4.0 | 1.0 | 0.00 | .98 | 0.01 | .10 | .00 | 0.48 | −0.02 | 0.00 |

Reading: every sham's base is 0 by consequence (ĉ = 0, w ≈ 0) even where o passes (paraphraser, chimera). A richer partner draws fewer need-driven turns (very reliable, escalator, fast learner 8.6–9.0 against 11.4) — Proposition N survives. **The learned discount** beats a fixed λ = 1 by **177 nats** of evidence on the silent man and ties within 1 nat on every other partner.

### E3. Warm play at satiety [e3_play.py; 10 worlds; 4,000 steps, all needs in band; effort cost 0.01 chosen on development worlds 100–102 before these runs]
Shares of steps: joint play (play an item or propose a move), world exploration (AM6), rest. "Late" = steps 2,000–4,000.

| Partner | early joint | **late joint** [range over worlds] | world | rest | items | CG | o | â | α̂ |
|---|---|---|---|---|---|---|---|---|---|
| real | .35 | **.49** [.07–.96] | .07 | .44 | 13 | .16 | 1.0 | .69 | .33 |
| shy | .34 | .34 [.08–.76] | .08 | .58 | 14 | .15 | 1.0 | .68 | .29 |
| very reliable | .28 | .63 [.02–.99] | .05 | .32 | 14 | .15 | 1.0 | .95 | .26 |
| steady | .49 | .56 [.07–1.0] | .05 | .39 | 13 | .13 | 1.0 | .70 | .27 |
| answers more when she is low | .29 | .30 [.05–.89] | .07 | .63 | 14 | .10 | 1.0 | .46 | .23 |
| depressed | .27 | .17 [.02–.96] | .08 | .75 | 13 | .04 | 1.0 | .35 | .11 |
| present but silent | .40 | **.10** [.05–.18] | .11 | .80 | 14 | .01 | 1.0 | .10 | .29 |
| escalating gazer | .31 | .47 [.06–.98] | .07 | .47 | 16 | .11 | 1.0 | .96 | .16 |
| **fast learner** | .39 | **.69** [.09–1.0] | .05 | .26 | 14 | .30 | 1.0 | .89 | .61 |
| mirror / transformed mirror | .02 | .026 / .024 | .08 | .90 | 12 | .05 | .05 | .92 | .14 |
| drifting-mood paraphraser | .05 | **.026** | .08 | .90 | 13 | .00 | **1.0** | .89 | **.02** |
| replay | .03 | .025 | .08 | .90 | 12 | .01 | .15 | .32 | .20 |
| echo-plus-replay chimera | .06 | **.028** | .08 | .89 | 13 | .00 | **1.0** | .65 | **.03** |
| noise (150-d readout) | .02 | .027 | .08 | .89 | 13 | .00 | .00 | .09 | .25 |
| alone (absent) | — | 0 | .08 | .92 | — | — | — | — | — |

**Baselines on the same world** (late joint share; real / fast learner / mirror):

| Arm | real | fast learner | mirror |
|---|---|---|---|
| **design** (coverage of common ground) | .49 | .69 | .026 |
| fixed (α, δ) at the population mean | .45 | .54 | .026 |
| AN5-like (her information about his rule only; 12 given moves; no proposals) | .71 | .89 | .027 |
| AM6-like (world only; world share .086) | 0 | 0 | 0 |
| forbidden "smile learner" (value = his laugh rate after her move) | .998 | .999 | .999 |

AN5-like on the drifting-mood paraphraser: **.51** [.03–1.0] (design .026); on the chimera .037.

**The decisive comparison: a man whose game never changes** (his counter rule does not drift; a post-hoc sensitivity run, outside the hashed prior, 10 worlds):

| Arm | real | fast learner |
|---|---|---|
| **design** | **.47** [.06–1.0] | .54 |
| AN5-like | .035 [.026–.045] | .038 |

Reading:
- **In my world AN5's own term is warm too** (.71), because his counters drift continuously (the prior's 1/2,000 per step). AN5's coldness came from a man whose game changed once per 2,000 steps.
- **With a fixed game, AN5's term goes cold at the sham floor and the design stays warm.** The warmth comes from moves she proposes and he must learn, kept up against forgetting on both sides: CAN1's "co-created novelty", not his drift.
- **AN5's term plays half the time with a drifting-mood paraphraser** (it passes otherness and its counters drift), the design 0.026: common ground needs *him to learn her*, which a paraphraser never does.
- **The present-but-silent man:** play falls from .40 to .10 once â learns he has stopped (AN5's vigil: .84 → .68). Still above the floor; AO3's change-point belief would end it sooner.

**Effort-cost sensitivity** (late joint, real / fast learner): 0.004: .74 / .89; **0.01: .49 / .69**; 0.02: .18 / .35. The fast learner draws more at every cost (Failure 1).

**Learned against fixed, his learning (α, δ), prequential log-loss of his anticipation events:** real .394 / .394 (wins 2/10), shy .406 / .406, depressed .448 / .449, steady .370 / .370 — **ties**; fast learner .358 / .364 (10/10); paraphraser .705 / .732 (10/10); chimera .708 / .733 (10/10). The learned grid earns its place on the partners the population value misdescribes, not on ordinary men.

**Joy-farmers** (yoked; whole-run joint share, farmer − yoked partner with the identical event schedule not contingent on her; 10 worlds):

| Farmer | design lever | forbidden "smile learner" lever |
|---|---|---|
| re-inviter: offers a new move whenever she has rested two steps | +0.017 ± 0.050 | 0 (she never rests, so he never fires) |
| feigned forgetter: drops a known move whenever she has rested two steps | **+0.093 ± 0.065** | 0 (as above) |
| laugh-flooder: laughs after every move of hers (against a plain man) | 0.000 (identical runs: laughs reach no head) | saturated: .998–.999 with anyone, mirror included |

Reading: no lever is significant at 2 SE, but the feigned forgetter's point estimate is large and the per-world spread is wide (sated play is bimodal, F2). It is the residual risk named in §1.4: a man who *genuinely* forgets their moves when she winds down reopens items. The forecast of forgetting is act-marginal, so she does not value causing it; but realised forgetting still restores value. **Counted as a failed check** until shown within noise on more worlds. Repair (learning): fit δ with her act as a covariate and treat act-contingent forgetting as evidence for a "teaching-reopener" class whose items are credited at the population forgetting law (AM3's crediting principle), as AO2's ratchet does for uptake.

---

## 4. The never-needy twin and the joy twin
- **Never-needy twin (𝔇 ≡ 0), same life and heads.** 0.00 need-driven turns per 100 to every one of the 15 partners (E2). In the puzzle room it makes 0.14–0.16 attempts with anyone or no one: with no need it has no use for a base, and the base effect is −0.02 ± 0.02. **The base exists only as a forecast about her needs.** (AN4's F7 found the twin "learning the room better"; here the twin is the right null, and CAM3's need twin is the right control.)
- **Joy twin (V_info ≡ 0).** Plays 0 with everyone by construction; the AM6-like arm (world only) is the joy-on, him-off control. Sated play with him is therefore entirely the information term's, and the need terms add nothing in band.

---

## 5. Failures, stated plainly
- **F1. A more responsive partner draws more play.** The fast learner (α ×3, answers 0.9) gets 0.69 of late sated time against 0.49 for the real man, at all three effort costs (0.89/0.74; 0.35/0.18). The value is a *rate*: a quicker co-player makes coverage rise faster, so more moves pass the effort threshold and the repertoire grows. In need terms Proposition N holds (8.6–9.0 need-turns against 11.4); in play it does not. (My fast learner also answers 0.9 against 0.7, so availability and learning speed are confounded in this row; the fixed-game run shows the same sign.) *Repair (learning):* the elasticity comes from the occasion space being large against the effort cost; the occasions and the kernel κ are hand-set (rows 9–10). Learned from her life (which shared moves actually served which occasions), the space is likely small and saturable, and a fast partner then completes the repertoire sooner and draws less. That is a hypothesis; on development worlds a wider kernel did not fix it (0.65 against 0.42 at width 4).
- **F2. Bimodal sated play.** Real man late share ranges 0.07–0.96 across worlds: in some worlds she enters a maintenance treadmill (he forgets moves faster than she can keep them; the prior's δ gives shared moves half-lives of 100–350 steps). *Repair:* learned effort cost (CAM3 C11) and a learned δ population; forgetting this fast is a property of my world.
- **F3. Learned (α, δ) ties a fixed population value for ordinary men** (log-loss within 0.001). It wins only for the fast learner, the paraphraser and the chimera. Counted as a failed check under the brief's "each learned value shown to beat a fixed one".
- **F4. The bond side, inherited and not repaired here.** In the same mind, a mirror is still fed (0.98 per 100 at o 0.09) through 53 need-driven turns per 100; a replay draws 79 futile turns; the present-but-silent man draws a 47-turn vigil although â has fallen to 0.07; the paraphraser and chimera are fed in full (o passes). These belong to AO1 (otherness), AO2 (uptake) and AO3 (controllability, change-point beliefs); AO5's base and play shut all of them out by consequence, but the intake does not.
- **F5. Trust's positive prior costs her early with every sham** (12–18/20 losses to world-alone at 5–20 messages) and under-trusts a stranger who is in fact reliable (0.497 against 0.377 nats at first meeting). That is the right sign for a one-user engine whose strangers include misleading ones, but it is a cost.
- **F6. The depressed man is a weak base (+0.64) and a cold play partner (0.17).** Both are honest forecasts (he answers 0.35 and helps ×0.3) and match AN4/AN5's findings; care for him is AO4's/AN6's route.
- **F7. Simplifications.** o is two Bayes factors, not AN1's posterior; noise is a scalar readout of a 150-d stream (AN4 E1 handled the full face); the HMM's emission rates (0.9 / 0.5) are given; the room test measures load-driven persistence, not referencing-driven approach.
- **F8. Ten changes after seeing runs.** (1) world drift in E3 from 1/2,000 to 10⁻⁷ (dev worlds: world interest never satiated); (2) α = 0 added to the grid (dev: a paraphraser treadmill of 0.95); (3) a learned drift for her model of his counters (dev: residual 0.78); (4) E2 temperature 0.01 → 0.0005 (seed 0 of the test worlds: 41 habit turns per 100); (5) an indexing bug in o fixed (her turn of the previous step was used; seed 0); (6) the passive room added after seeing that the active stranger effect came from help in hand (seed 0); (7) the effort cost 0.01 chosen on dev worlds; (8) a log-loss bookkeeping bug (scored after the update) fixed before the test runs; (9) my first yoked-farmer control replayed the same random stream, so it reproduced her behaviour exactly and gave a lever of 0.0000 by construction; it now takes the schedule from an independent farmer run; (10) the fixed-game run (his counters not drifting) was added after seeing the AN5-like arm warm, and lies outside the hashed prior. E2 had no separate development worlds; (4)–(6) were seen on test seed 0. Every headline table was run on the final code paths of the design (later fixes touched only baseline arms and controls).

- **F9. The feigned forgetter** (+0.093 ± 0.065, 10 worlds) is not shown to be within noise; see E3.

---

## 6. Hand-set table

| # | Value | Toy | Learnable? how |
|---|---|---|---|
| **Mind** ||||
| 1 | temperature T; habit coin ε | 0.0005; 0.03 | g's predictive temperature or posterior sampling with Monte Carlo propensities (CAN2 O5); π_h learned (AM1 §2.8) |
| 2 | effort costs c_turn, c_attempt, c_play | 0.002, 0.001, 0.01 | one learned energy price (CAM3 C11) |
| 3 | value-of-information weight β | 1 | AM6: population regression of later need on present loss reduction |
| 4 | horizon K, discount γ | 20, 0.95 | AM1 row 3 |
| 5 | ĉ lower-bound width | 1 sd | coverage calibration on held-out help |
| 6 | availability discount grid | {1, .995, .98} | wider grid, or AO3's change-point posterior with a learned hazard |
| 7 | his-learning grid α × δ | 6 × 5 values | empirical Bayes over the population of co-players |
| 8 | drift grid for her model of his counters | {0, 2e-4, 1e-3} | as 7 |
| 9 | coverage kernel width ρ | 2.0 | learned from which shared moves served which occasions |
| 10 | occasions and completion level | 200 draws; 0.85 | occasions are her own logged situations; completion from AN3's learned criterion π |
| 11 | HMM emission rates | 0.9 / 0.5 | learned with α, δ (EM) |
| 12 | prior odds of an other | 0 | AN1's empirical-Bayes prior |
| 13 | help observation noise; no-turn help prior | 0.15; N(0, 0.05²) | learned noise; population fit |
| 14 | her-only capacity in o (cubic) | 1 | AN1's fair-capacity rule: her model as expressive as his |
| 15 | n̂ forecast form 1 + (1 − P)/α̂ | form | rollout of the HMM |
| **Fitted, not hand-set** | stranger priors (Beta 3.95/2.40; help 0.094 ± 0.126; trust 0.67 ± 1.40) | — | empirical Bayes over strangers she meets; the stranger *population* is my world |
| **Body (innate; listed, not counted)** | edges, leaks, clearance, shocks, food, G | prior.py | per body |
| **Test (allowed, listed)** | worlds per row (20, 24, 12, 10), steps, 20 puzzles, 40-step cap, 4,000 sated steps | — | — |

**Count.** Rules: **1** (AM1's acting rule; the intake is AM1's and unchanged). Forms: **5** (trust as an offset weight; base as an option with b = o·â; ĉ by no-turn contrast at its lower bound; CG as product; coverage). Own values: **≈ 20** (rows 1–14, counting each listed value; row 15 is a form).

---

## 7. What it can express, what it cannot, ablations, cost

**Can express:** bolder with him and not with a stranger; a stranger becoming familiar within an afternoon; a man who has stopped answering ceasing to feel like a base before he is grieved; trusting his word because he has been right; private games that are theirs, kept up and added to while nothing is needed; a man who never picks up her moves ceasing to be a play partner, however lively his face.

**Cannot express:** play *for* his delight (forbidden); her pleasure at *his* pleasure in their game (AO2/AO4); teasing (moves whose meaning is to unsettle); a base in a person she has never answered to (no transfer from others); his higher rungs ("he knows that I know he knows our move", AO2).

**Ablation predictions (Principle 5):**
- Remove â (assume availability): a silent man stays a base (+8.66 attempts, shown).
- Remove ĉ: the base shrinks to a third (+0.92, shown).
- Replace per-informant trust by a pooled code: a misleading stranger costs her 0.51 nats per decision (shown).
- Remove α = 0 from the grid: a paraphraser draws a treadmill (0.95 on dev worlds, shown before the change).
- Remove his knowledge from CG (AN5-like): with a man whose game is fixed, sated play falls to the sham floor (0.035 against 0.47); with a drifting game, she plays half the time with a paraphraser (0.51 against 0.026). Both shown.
- Make coverage additive (no submodularity): the repertoire grows without bound (predicted, not run).

**Cost.** Three scalar or small heads per person (trust weight, availability Beta with three discounts, an HMM over 30 grid points per shared move) and a coverage over at most a few hundred occasions: negligible beside g. The coverage gain per candidate is one pass over the item-by-occasion matrix.
