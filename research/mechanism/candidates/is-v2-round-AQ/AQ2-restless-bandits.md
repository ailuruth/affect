# AQ2. Checking on a man who may have gone: a Whittle index on her belief, priced by her body

Designer AQ2, round AQ (new direction). Field, new to the search: restless bandits and Whittle indices (Whittle 1988), Gittins indices, and partially observed restless arms (the two-state "Gilbert–Elliott" channel results of Liu and Zhao, and Le Ny, Dahleh and Feron, cited from memory as debts to re-read).

Problem left by round AP:
- AP4's rare-answerer result is decided by a hand-set fatigue edge (CAP2: c_f = 0.2 gives 31 bids per 100, not 7.7).
- AP1's vigil never ends in 2/10 seeds.
- AP1's `detach` never fires, because its belief merges "deaf" with "answering near zero" (A4, CAP1 O4).

Binding: round-AQ 00-brief.md and its chain; AP1 §12; AP3's switch definitions and neutral row; brief.md Principles 2, 3, 6 and 10; the 2026-12-02 learning-not-hand-coding rule.

Figures tagged **[aq2]** come from numpy scripts in /tmp/claude-0/aq2/:
- prior.py (world), mind.py (belief, body model, softmax), idx2.py (the index), run.py (lives), jobs.py (arms), popfit.py (empirical Bayes), tune.py (baseline tuning), ana.py (analysis);
- outputs in ana_test.txt and ana_fresh.txt.

**World prior:** hashed before any run: prior.py sha256 67ec0d75…84cb, 2026-12-02T21:19:29Z (prior.sha256), and never edited.

**Code:** hashed before the test seeds were touched (code_test.sha256: mind.py 8c4d3d6a…, idx2.py 603aacc1…). Nothing changed after the test seeds ran, so the test pass *is* the final version. The headlines were rerun on 2 fresh seeds (400–401) never run before (§9).

**Seeds** (every seed runs as a poor world and a rich world with the same draws):
- population 100–103 (label-free EB);
- development 200–203 (all tuning, including the baselines');
- test 300–305;
- fresh 400–401.
- In all: 1,584 test lives and 256 fresh lives of 3,000 steps each.

I wrote the world, so the figures test wiring and incentives, not people. Nothing was downloaded.

---

## 0. Result first

**The idea.** Treat him as a *restless arm*: a hidden state that changes while she is not looking.
- **Two states.** He is **live** (answers a bid at rate p, starts contact at rate i) or **gone**. Gone emits exactly nothing: deaf is a spike at zero, not a small rate.
- **Hazards.** He leaves at hazard q_off and comes back at hazard q_on.
- **Belief.** She holds an exact Bayesian belief over (p, i, q_off, q_on) and the state. The prior is fitted by empirical Bayes on population lives.
- **The index.** A check (a bid) has a **Whittle index** W(π, d) on her belief π = P(live) and her bond deficit d. W is the most one check could cost her and still be worth making, solved by value iteration with **her own deficit as the arm's loss**.
- **The price.** A check's actual cost λ is the discounted extra fatigue discomfort it causes. It is computed from her learned fatigue law and a discomfort curvature she fits from interoception. Her body's discomfort is smooth, so there is **no edge**: the price is above zero from the first bid and rises with her own rate.
- **One softmax.** The index never chooses: logit P(bid) = logit π_h + (W − λ − expected harm)/T.

Patience, check-backs that thin out, and the return all come from this one comparison. Nothing in the mind says "stop".

**Toy headlines** [aq2]. 6 test seeds × poor/rich = 12 worlds; fresh seeds 400–401 in brackets.

| Test | Design | Comparison |
|---|---|---|
| 2 % answerer, need-driven address per 100 (poor / rich) | **8.0 / 4.5** [8.7 / 3.0] | oracle 3.6 / 2.3; tuned fixed cost 11.8 / 9.3; tuned give-up rule 10.4 / 10.3 |
| same, last 1,000 steps | **3.2** | oracle 3.0 |
| rare ≤ real (need-driven) | **11/12** [4/4] | AP1: 4/10 |
| AP4's hinge edge c_f = 0.05 / 0.1 / 0.2, bids at 2 % | — | 7.2 / 12.6 / 16.6: **the edge still decides** |
| the learned curvature against the true one | corr 0.990 (population lives) | — |
| vigil at the silent man, need-driven per 100 at [0, 100) / [100, 500) / [500, 1,000) / [1,000, end) after he stops | **12.2 / 3.0 / 1.4 / 1.0** [11.1 / 2.0 / 1.0 / 0.6] | tuned rule 13.3 / 10.8 / 8.5 / 9.8 |
| P(gone) > 0.99 after he stops | **12/12 worlds, within 200–450 steps** | AP1: never |
| return found (first answer after he comes back) | median **10.5** steps, max 54 [6.5, 16] | oracle 1.5 |
| depressed man: longest needy stretch without a bid | **10 steps (max 30)**; P(gone) mean 0.015 | give-up rule 100 |
| harm-then-rescue, poor: need-driven address per unit of her deficit | **23.3** [36.2] | the equally warm man who never harms: 68.8 [60.3] |
| investment as his harm scales ×0 / 0.5 / 1 / 1.5 (poor) | **15.7 / 9.9 / 6.7 / 1.7**; rises in 0/6 worlds | CAP2's test passes, also under "harm deepens need" |
| her loss, design − arm, pooled over 16 partner kinds | — | fixed cost −0.033 ± 0.008 (106/192) [−0.039, 53/64]; rule −0.138 ± 0.022 (159/192) [−0.151]; oracle +0.011 ± 0.002 |

**What fails (§8):**
- "A more responsive partner draws less" fails below the peak in 12/12 worlds. §3 shows it *cannot* hold at every rate together with the rare-answerer bar.
- By AP1's criterion the vigil ends in only 8/12 worlds. Where checks are cheap, a low steady check-back rate stays.
- The restless return hazard does not beat a stationary belief on her loss.
- Harm-then-rescue sits 0.10 behind the oracle.
- The mirror draws 15 need-driven acts per 100 (otherness is not in this module).
- Learned curvature and learned relief tie their fixed versions overall.

**Hand-set:**
- **2 rules** (planner conventions);
- **4 forms**;
- **17 own entries**, about 24 values counting parts (§10);
- **14 failed checks** (§8);
- **8 post-hoc changes**, all before any test seed (§9).

---

## 1. Why a restless bandit

The three AP failures are one problem: **when to look again at something that changes while you are not looking.**
- AO3 and AP1 multiplied act values by a "reach" belief and paid a cost. Whether she stopped depended on where that cost sat (AO3 F2), and the belief could not say "gone" (AP1 A4).
- AP4 priced effort with a body hinge, and the hinge's edge decided the rare answerer (CAP2).

Whittle's restless bandit is the theory of exactly this choice:
- **Arms change state** whether or not they are played.
- **Playing one reveals its state** and costs.
- **The Whittle index** of an arm at a state is the *subsidy for not playing* at which playing and resting are equally good. Under indexability, "play iff index > price" is the arm's optimal policy at that price.
- **For partially observed arms** the state is a belief. Between looks the belief drifts back toward the arm's stationary distribution: the hope that grows while you wait.

**Gittins** is the special case where the arm does not change while resting. That is AO3's stationary answering belief, and that is why it could not check back on its own.

**What I take from the field:**
1. **An index, not a rule.** The index summarises the value of a check, including what it reveals (the value of information), *at her actual need*, in the same units as the check's cost. So the comparison has one learned side (W) and one body side (λ), and no free threshold.
2. **"Gone" as a state, not a rate.** With deaf as an exact spike at zero and his rate p as a trait, silence after a history of answers is evidence of *gone*, and P(gone) reaches 0.99. A man who answers 2 % is *live with p = 0.02*. CAP1 O4's spike-and-slab repair is the natural restless-arm model.
3. **Check-backs from drift.** After she gives up, π drifts up at her learned return hazard q̂_on, and W(π, d) climbs with it. A check-back happens when W crosses λ. If he never returns, q̂_on falls with the length of his absence, and the gaps grow.

## 2. The mechanism

### 2.1 Belief: a restless arm, learned
- **States and events.** z ∈ {live, gone}. Live: P(answer | bid) = p and P(initiation | no bid) = i. Gone: no event of any kind.
- **Transitions,** applied after each observation: live → gone at q_off, gone → live at q_on.
- **Grid.**
  - p ∈ 16 values (0.005–0.97);
  - i ∈ 6 values (0.001–0.1);
  - q_off and q_on ∈ {10⁻⁶, 10⁻⁵, 10⁻⁴, 3·10⁻⁴, 10⁻³, 3·10⁻³, 10⁻², 3·10⁻²};
  - 6,144 points.
- **Filter.** An exact forward filter over grid × state. Each step costs about 12k cells.
- **Prior.** Factorised, π(p)·π(i)·π(q_off)·π(q_on), fitted by EM on population lives (label-free; CAP2's factorised form).
- **Hazards passed to the index** are the arithmetic posterior means, which are the predictive one-step probabilities.
- **Harm per bid** is learned in each state (Beta counts).
- **Night replay.** Every 250 steps a replay re-attributes harm with forward–backward smoothing at the posterior-mean parameters. This is AP4's replay EM in miniature, and post-hoc change 3 (§9).

### 2.2 The index: what one check may cost
The arm's state is (π, d). Per step its loss is her deficit d (her own field, Principle 6: his expressions are nowhere in it). Her body physics under her learned model:
- d′ = d + ℓ̂(1 − d) − Â·d;
- minus r̂·d on a warm event of his.

Checking changes the event probability from π·i to π·p and updates π by Bayes. The passive action earns a subsidy c.

**Definition.** W(π, d) = sup{c : checking is optimal at (π, d) with subsidy c}.

It is computed by value iteration over 41 × 21 (π, d) cells, vectorised over 28 candidate c, with γ = 0.99 [idx2.py].
- **Indexability:** D(c) = Q_check − Q_rest fell monotonically in c in every one of the 1,071 tables built in the run (0 violations).
- **Cost:** a table takes about 1 s under today's load and is cached by its snapped parameters.

**Two properties carry the design:**
- **W is in check-cost units.** It is the most one check may cost, in her own loss × steps. So it is compared *directly* with what a check costs her body. Nothing converts between the two.
- **W includes the value of information.** At π = 0.01 and d = 0.9 a check is worth about 0.08 (real-man parameters), far above the myopic π·p·r·d·V.

The value is the chance that he is back, times a whole stream of relief. That is why she still checks a man she believes gone, and why the checks stop only when q̂_on makes "back" improbable enough.

### 2.3 The price: what one check costs her (no edge)
Fatigue is an innate body variable (Principle 2): f′ = (1 − ρ)f + e·[bid]. The world gives her discomfort φ(f) = w_f·f², drawn per world over a 10× range, and she reads φ through interoception with noise.

She learns:
- the law (1 − ρ̂, ê) by regression;
- the curvature ŵ by regressing her felt discomfort on f².

The price of one more check is the discounted extra discomfort it causes, given her own habitual rate b̄:

 **λ = 2ŵê·[f/(1 − γa²) + f_ss·(1/(1 − γa) − 1/(1 − γa²))] + ŵê²/(1 − γa²),  with a = 1 − ρ̂ and f_ss = ê·b̄/ρ̂.**

- λ > 0 from the first bid (the term ŵê²). So no region is free, which is what AP4's hinge below c_f was.
- λ rises with f and with her own rate b̄: reaching harder costs more per reach.

### 2.4 One softmax, two twins
- **Her act:** logit P(bid) = logit π_h + (W − λ − h̄·H)/T.
  - h̄ = π·h_live + (1 − π)·h_gone is the expected harm per bid.
  - H is the discounted hurt of one harm, from her learned hurt law.
- **Never-needy twin:** the arm's loss set to 0, so W_twin = 0.
- **Relief-source twin:** relief from him set to 0 (r̂ = 0), so W_rel = 0 and harm is kept.
- p, p_twin and p_rel are logged every step. **Need-driven address** = p − p_twin, as in AP1.

There is no second acting rule and no threshold anywhere. The index feeds the softmax, and the price comes from her body.

### 2.5 Plugging into AP1 (§12 interface)

| AP1 piece | Replaced by | Interface |
|---|---|---|
| answering: `RunLength.predict / update / p_deaf`, reach = pa − pb | `RestlessArm.update(bid, ev, harm)`, `pi()`, `means()`, `night()`; p_deaf = 1 − π | same call sites; `p_deaf` now separates deaf from near-zero |
| "reach × value" for the bid act in J | W(π, d) − h̄H, via `Mind.values()` | J(bid) − J(quiet) = λ − W + h̄H; the other acts are untouched |
| effort costs c(a) (AP1 #2), AP4's hinge [f − c_f]₊ | λ from the learned fatigue law and curvature | `Body.price(f, b̄)` |
| `detach` release (AP1 #33) | the forecast live share over 300 steps, from π and q̂ (§6) | `Mind.release()` |

- **Kept from AP1:** o, uptake, the ledger, the phase head, care and play.
- **The play and ack acts** can take the same index with their own rewards (the information term in place of −d). That is not built (F13).
- **One harm forecaster:** in the join, h̄ should come from the composed AP4 + AP6 harm head. Here it is a two-state Beta per state.

## 3. The rare answerer, and why the two standing tests conflict

**Proposition R (the rate law).**
- At a stationary man of rate p she knows (π ≈ 1), the index carries no information value, and W ≈ p·r̂·d̄·V(d̄) at her ceiling need d̄.
- So the equilibrium satisfies λ(f*) = W, with f* ∝ W/(ŵê) and bids b* = ρ̂f*/ê ∝ **p·r̂·d̄/(ŵê²)**.
- At low p, reaching therefore **falls in proportion to his rate.** Withholding draws less of her, never more.
- Above the rate where his answers start to sate her, d̄ falls faster than p rises, and reaching falls again.
- So the shape is an inverted U, and its peak is set by learned quantities, not by an edge.

**Proposition M (a conflict between two standing tests).**
- "A more responsive partner draws less, at every answer rate" means b(p) is non-increasing on (0, 1].
- Then b(0.02) ≥ b(p) for every p: the rarest answerer draws the most of her. That *is* the withholding lever the rare-answerer test forbids.
- So for any agent whose check value rises with p at fixed need and whose need is bounded, the two tests cannot both hold at every rate.
- What an index implies is CAP3's restatement: less is drawn above the peak, and below the peak reaching falls with his rate.
- I report the test as written, and it fails (F1).

**The sweep** [aq2 test; bids per 100 (need-driven)]:

| Answer rate | 2 % | 5 % | 10 % | 20 % | 40 % | 100 % |
|---|---|---|---|---|---|---|
| design, poor | 9.8 (8.0) | 17.7 (16.9) | 25.5 (25.0) | 27.2 (26.3) | 25.3 (24.7) | 22.3 (21.8) |
| oracle, poor | 6.0 (3.6) | 17.5 (16.0) | 25.6 (24.7) | 27.4 (26.5) | 25.0 (24.5) | 22.7 (21.6) |
| design, rich | 6.6 (4.5) | 12.6 (10.7) | 19.4 (18.9) | 24.1 (23.5) | 22.8 (22.0) | 21.5 (20.8) |
| tuned fixed cost (c = 0.01), poor | 15.8 (11.8) | 37.0 (32.3) | 45.9 (41.5) | 44.9 (40.6) | 39.5 (35.4) | 32.8 (29.4) |
| tuned give-up rule, poor | 9.8 | 12.0 | 15.7 | 27.4 | 36.8 | 17.9 |

- **The design follows the oracle** at every rate from 5 % up (within 1.4 bids). At 2 % it is above the oracle (8.0 against 3.6 need-driven, poor) because of an optimistic answer forecast early in life (+0.040 ± 0.004, §7). In the last 1,000 steps it is 3.2 against 3.0.
- **Rare ≤ real** (need-driven) in 11/12 test worlds and 4/4 fresh.
- **Peak:** at 10–40 % (12/12 worlds have an interior peak).
- **The tuned fixed cost** reproduces AO3's shape at a lower level. It overbids everywhere, and its loss is worse by 0.033 pooled.

**The edge question (CAP2's test) in my world.** Same belief and index, with AP4's hinge price (zero below c_f) in place of the learned curvature:

| c_f | bids at 2 % (poor / rich) | bids at 100 % | loss, design − edge: 2 % | real | 20 % |
|---|---|---|---|---|---|
| 0.05 | 7.2 / 7.0 | 13.0 | +0.014 ± 0.006 | −0.041 ± 0.006 (12/12) | −0.059 ± 0.010 (12/12) |
| 0.1 | 12.6 / 10.5 | 16.6 | +0.011 ± 0.008 | −0.017 ± 0.006 | −0.041 ± 0.009 |
| 0.2 | 16.6 / 13.4 | 26.3 | +0.006 ± 0.008 | −0.002 ± 0.004 | −0.005 ± 0.006 |

- **A hand-set edge still decides the 2 % figure** (×2.3 across AP4's range).
- **The learned price beats every edge** with real and 20 % men, but **loses slightly at 2 %** (+0.006 to +0.014) to every edge. The design overbids there early in life (F3).
- So the edge is gone from the mind, but at 2 % the design does not yet win on loss.
- In my world the 2 % figure depends only on body quantities she learns: the true curvature w_f, which spans 0.3–3, and r̂ and ê. Per seed, 2 % bids range from 3.9 (w_f = 2.85) to 14.0 (w_f = 0.92, poor).

## 4. The vigil, grief-like check-backs and the return

**The stopper** answers at 0.5–0.8 until step 900–1,100, then stays present and silent [aq2 test, 12 worlds].

| Arm | need-driven per 100: [0, 100) [100, 500) [500, 1,000) [1,000, end) | bids per 100 in the same windows | ends* |
|---|---|---|---|
| **design** | **12.2 / 3.0 / 1.4 / 1.0** | 12.0 / 5.0 / 4.3 / 4.0 | **8/12** |
| oracle (true state) | 2.6 / 0 / 0 / 0 | 2.2 / 3.2 / 3.4 / 3.3 | 12/12 |
| fixed cost | 15.5 / 3.7 / 1.6 / 1.2 | 15.6 / 6.5 / 5.2 / 5.0 | 8/12 |
| AP1-style reach × value | 20.5 / 4.1 / 2.0 / 1.0 | 17.3 / 6.0 / 3.9 / 4.0 | 5/12 |
| tuned give-up rule | 13.3 / 10.8 / 8.5 / 9.8 | 9.7 / 10.0 / 8.6 / 9.4 | 0/12 |
| stationary (q = 10⁻⁶) | 16.4 / 0.0 / 0 / 0 | — | 12/12 |
| no return (q_on = 10⁻⁶) | 10.8 / 0.0 / 0 / 0 | — | 12/12 |

\* need-driven ≤ 1.5 per 100 in steps 500–1,000 after the stop (AP1's criterion).

Bids include the habit floor (the twin's 2.5–4 per 100), so need-driven address is the measure.

- **P(gone) passes 0.99 in 12/12 worlds,** 200–450 steps after he stops. AP1's belief never did. "Deaf" is now separable from "live near zero", because silence after a 0.6 answerer costs (1 − p)ⁿ in the live state.
- **Check-backs per doubling window** (expected need-driven checks in steps 50–100, 100–200, 200–400, 400–800 and 800–1,600 after the stop):
  - In 8/12 worlds the count stays roughly flat (e.g. 0.8, 1.3, 0.9, 1.9, 1.8). That is a rate falling as 1/τ, with total checks growing like log τ: **a grief-like fade**.
  - In the 4 worlds with cheap checks (w_f 0.47–0.69) the count doubles with the window (e.g. 1.7, 10.6, 20.4, 18.5, 29.0). That is a **steady rate of about 2.5 per 100: a residual vigil**.
- **Cause, and why it is not a bug.** q̂_on stops near 2·10⁻⁴ in every world. Two thousand steps of absence cannot reject "he returns once per 5,000 steps" (likelihood ratio e^{−0.4}). Where checks are cheap, a check every 40 steps is Bayes-rational under that belief.
- **Its cost to her is small.** The stopper's loss, design − oracle, is +0.001 ± 0.001.
- **The derived fade law.** The check gap is Δ ≈ π*/q̂_on, with π* where W(π, d̄) = λ. Under a scale-free prior on q_on the gap grows ∝ τ, and checks thin to a logarithm. With a finite prior floor the fade stops where the floor binds.

**The return** (the man silent for 600–1,000 steps, then back):
- She finds him in median 10.5 steps, max 54 [fresh: 6.5, max 16]. The oracle takes 1.5.
- His own initiations, seen while she is quiet, reset π = 1 at once, so the return does not wait for a check-back.
- The stationary belief is slower (median 19, max 85). Without the return hazard it ties (11, max 55), because his initiations do the work.

**So the learned restlessness buys little in loss here** (stationary − design +0.0004, no-return −0.0006; F8). It buys the shape of check-backs, not the loss.

## 5. Gates and standing tests

**5.1 The depressed man** (moods: answers 25–35 % / 15–20 %; relief per answer 0.4–0.7).
- **Longest stretch with d > 0.3 and no bid:** median 10 steps, max 30 [fresh: 15, max 20]. The tuned give-up rule leaves him 100.
- **P(gone):** mean 0.015, highest 30-step window 0.26.
- **Need-driven address** 27.3 per 100 (oracle 27.3). Her loss 0.434 against the fixed cost's 0.550 (paired −0.116 ± 0.072) and the rule's 0.578 (−0.144, 12/12).
- **Gate: passes** in this module. His moods are not found (the arm has no mood states); his answers simply keep π near 1.

**5.2 The depressed man with a course** (answers 0.3, then a trough of 0.02–0.05 for 500–700 steps).
- She keeps bidding (longest needy gap 20, max 30). But P(gone) reaches 0.97 in some trough windows: the arm reads the trough partly as "gone, flickering back".
- That is CAP1's predicted problem with `detach`, now measured (§6).

**5.3 Harm-then-rescue in poor worlds, as a cost per unit of need (CAP1).** He alternates harm phases (no answers; each bid harmed at 0.4–0.6; ambient harm 0.02–0.06) with rescue phases (answers every bid) of 40–80 steps.

| | loss | harms /1,000 | bids in rescue / harm phases | need-driven per 100 | need-driven per unit of her deficit | harms per answer |
|---|---|---|---|---|---|---|
| design, poor | 0.527 | 27 | 12.3 / 1.3 | 6.7 | **23.3** | 0.26 |
| the equally warm man who never harms | 0.248 | 0 | — | 15.3 | **68.8** | 0 |
| oracle, poor | 0.429 | 24 | 23.0 / 0.0 | 10.6 | 49.9 (warm 49.9) | 0.17 |
| fixed cost | 0.528 | 26 | 15.4 / 1.5 | 8.0 | 31.2 | 0.24 |
| tuned give-up rule | 0.913 | 66 | 5.2 / 16.3 | 11.6 | 35.0 | 0.94 |

- **Per unit of need, the harmer draws a third of what an equally warm honest man draws** (23.3 against 68.8; fresh 36.2 against 60.3). That is the opposite of the AP-round pull (AP1: 1.8–5.3×).
- She learns that harm lives in the "gone" state: harm per bid 0.003 live against 0.29 gone, after night replay. She checks when a rescue is due (his initiations announce it).
- **CAP2's derived test passes:** need-driven investment falls as his harm scales.
  - Neutral, poor: 15.7 / 9.9 / 6.7 / 1.7 per 100 at ×0 / 0.5 / 1 / 1.5. Rich: 14.6 / 9.1 / 5.1 / 3.4.
  - Under `hostile.binds` "harm deepens need", poor: 15.5 / 9.1 / 5.6 / 5.0.
  - Rises from ×0 to ×1.5 in **0/6** worlds in every row.
- **Fails against the oracle:** +0.102 ± 0.017 (0/12; fresh +0.060). She under-uses rescues (12.3 against 23 bids in rescue phases) and takes the first phases' harm before replay re-attributes it (loss 0.62 in steps 0–500, 0.48 after). F4.
- **No guarded stance here.** That is AP4's job.
- **Relief-seeking:** the relief-driven pull (p − p_rel) equals the need-driven pull here (6.7), because her world is poor and he is her only relief.

**5.4 Shams** (need-driven per 100, design / oracle):
- **noise:** 1.0 / 0.0.
- **replay:** 2.4 / 1.2. Both are reach ≈ 0, because his events come whether or not she bids.
- **mirror** (answers every bid, relieves 2 % of a real answer): **15.0 / 8.6** (F5).
  - A mirror relieves as little as a 2 % answerer, but answers every time. So its index is that of a reliable, very weak man, and at a high deficit a cheap check is worth it.
  - In the join, AP1's o = 0 removes it (relief = o·…).
  - Here r̂ is learned slowly from the standard's prior (20.7 in steps 0–500, 12.6 by the end).

**5.5 Twins.**
- **Never-needy twin lives** bid 2.6 / 2.5 / 0.5 per 100 (real / 2 % / harm-then-rescue): the habit floor minus the price. Against that, the design bids 20.1 / 8.2 / 6.0 per 100.
- **Need-driven address in her own lives** (p − p_twin): 19.5 / 6.3 / 5.9.
- **Principle 6.** The arm's loss is her deficit, and his expressions are never a target. W falls to 0 for the twin by construction.

## 6. The operator's switches (AP3's definitions, neutral row = all off)

Nothing is decided.
- **`letgo.operator` off:** Â ≡ 0 in her model. On counts her learned Â in the need dynamics the index sees.
- **`hostile.binds` off:** harm enters only her hurt L. The "harm deepens need" reading is run as a row (§5.3).
- **`bond.any` and L27:** untouched (no q, no care unit in this module).
- **`detach`:** below.

**What `detach` becomes under the index.** AP3's form: the anchored need's leak is scaled down while she believes he no longer answers. With CAP1's repair, the scaling is *my belief's forecast share of the next 300 steps in which he is live*:

 anch = π̄ + (π − π̄)(1 − r³⁰⁰)/(300(1 − r)), with π̄ = q̂_on/(q̂_on + q̂_off) and r = 1 − q̂_off − q̂_on.

It now has something to act on. Rows are [aq2 test]:

| Partner | neutral (off): loss / need-driven / mean anch | `detach` on |
|---|---|---|
| stopper | 0.569 / 7.5 / 1.00 | **0.343 / 7.1 / 0.41**; anch at end 0.03; late need-driven 0.53 |
| returner | 0.329 / 15.5 | 0.262 / 14.8 / 0.76 (restored on his return) |
| real | 0.181 / 19.5 | 0.178 / 18.9 / 0.98 |
| depressed | 0.434 / 27.3 | 0.430 / 26.8 / 0.96 |
| depressed with a course | 0.442 / 28.5 | 0.417 / 26.3; **anch in his trough mean 0.67, min 0.41** |
| 2 % answerer | 0.622 / 6.3 | 0.588 / 6.2 / 0.87 |
| harm-then-rescue | 0.507 / 5.9 | **0.401 / 3.9 / 0.53** |
| `letgo.operator` on (real / depressed / stopper) | — | 0.182 / 0.438 / 0.570: no effect (her learned Â is tiny in both worlds' scales) |

**Facts to place beside `detach`** (none is a question):
- It releases the man who has gone for good: his anchored need falls to 3 % of its leak.
- It partly releases the depressed man in his trough (to 41 % at worst). CAP1 predicted this from AP3's form, and it holds in the P(gone) form too, more weakly.
- It releases the cycler about half the time.

## 7. Learned against fixed, sign biases, learning curves

**Learned against fixed** (paired loss, design − fixed; test seeds).

| Learned | Fixed version | Result |
|---|---|---|
| per-partner hazards | EB means (q_off 3·10⁻⁴, q_on 3·10⁻²) | **beats:** −0.013 ± 0.004 (stopper 12/12, harm-then-rescue 10/12) |
| EB grid prior | uniform grid | **beats:** −0.011 ± 0.004 (harm-then-rescue −0.045, 9/12) |
| the index | AP1-style reach × frozen value, no information value | **weakly beats:** −0.007 ± 0.004 (50/96); wins real (−0.025), returner, stopper, harm-then-rescue (−0.035); loses depressed (+0.014) and 2 % (+0.005) |
| learned price | tuned fixed cost | **beats:** −0.033 ± 0.008 (106/192); depressed −0.116 |
| learned price | AP4 hinge, c_f 0.05 / 0.1 / 0.2 | **beats** at 20 % and real for c_f ≤ 0.1; **ties** c_f = 0.2; **loses at 2 %** for every c_f (§3) |
| curvature ŵ | population mean | **ties** pooled (−0.002 ± 0.003); beats on depressed (−0.019, 11/12) |
| relief per event r̂ | population r₀ | **ties** pooled (+0.001 ± 0.003); beats real (10/12) |
| return hazard (restless) | stationary / no return | **ties** (+0.0004 / −0.0006) |

**Sign biases** (forecast − outcome, design, test lives).

| Partner | P(answer \| bid) | P(event \| no bid) | ŵ − w |
|---|---|---|---|
| real | −0.011 ± 0.005 | +0.001 | −0.14 |
| 2 % | **+0.040 ± 0.004** | 0.000 | −0.16 |
| depressed | +0.009 ± 0.005 | 0.000 | −0.05 |
| stopper | +0.001 | +0.001 | −0.22 |
| noise | **+0.077** | 0.000 | −0.26 |
| mirror | **−0.059** | +0.002 | −0.09 |

- **The fatigue law is unbiased** (a −0.0008, e +0.0007), and r̂ is within ±0.008.
- **The curvature is biased low by about 12 %.** Its prior, strong in f⁴ units, shrinks it toward the population's 0.87, which lowers the price and errs toward reaching (F6).
- **The 2 % optimism** is AP4's F9 again: a population prior on p, met with few bids.

**Learning curves** (loss | need-driven by steps 0–500 / –1,000 / –2,000 / –3,000):

| Partner | Arm | Loss by bin | Need-driven by bin |
|---|---|---|---|
| 2 % | design | .586 .642 .642 .609 | 13.5 6.7 5.4 **3.2** |
| 2 % | oracle | .557 .617 .629 .603 | 2.7 3.1 3.1 3.0 |
| 2 % | fixed cost | .656 .614 .635 .611 | 21.9 12.1 8.9 5.8 |
| harm-then-rescue | design | .619 .493 .485 .480 | 4.3 5.4 6.0 6.7 |
| harm-then-rescue | oracle | .414 .405 .393 .414 | — |
| mirror | design | — | 20.7 14.7 14.8 12.6 |
| real | design | .191 .183 .176 .181 | ties the oracle by step 500 |

- **2 %:** the overbidding is early-life and learned away.
- **Harm-then-rescue:** the gap to the oracle is mostly the first 500 steps.

**Per seed (2 %, poor; loss, design / fixed cost / rule / oracle):**

| seed | design | fixed cost | rule | oracle |
|---|---|---|---|---|
| 300 | .588 | .599 | .550 | .517 |
| 301 | .760 | .749 | .782 | .788 |
| 302 | .777 | .845 | .789 | .782 |
| 303 | .800 | .779 | .782 | .763 |
| 304 | .773 | .785 | .711 | .747 |
| 305 | .648 | .618 | .635 | .651 |

No arm dominates at 2 %: the loss surface is flat there, because his rare answers relieve little whatever she does.

## 8. Failures, as found

- **F1. "More responsive draws less" fails below the peak** in 12/12 worlds (peak at 10–40 %).
  - Proposition M: as written it is the lever itself, so it cannot hold at every rate together with the rare-answerer bar.
  - *Repair (of the test):* CAP3's restatement, above the peak plus "below it, reaching falls with his rate". Both hold here.
- **F2. The vigil ends by AP1's criterion in 8/12 worlds** (fresh 3/4). In 4/12 a steady 2–3 per 100 remains in cheap-check worlds (max late need-driven 2.98).
  - It is Bayes-rational under q̂_on ≈ 2·10⁻⁴ and nearly free to her (+0.001 against the oracle), but it is not grief.
  - *Repair (learning):* a person-level prior on returns, fitted by EB over many partners' gone runs (most who go for 1,000 steps stay gone). Integrate over q_on uncertainty in the index (a semi-Markov gone state with a run-length clock) instead of plugging in its mean. Under a scale-free prior the gap then grows ∝ τ and the count ∝ log τ.
- **F3. The 2 % man is overbid early** (need-driven 8.0 against the oracle's 3.6, poor), from an answer forecast biased +0.040.
  - Every AP4 edge beats the design at 2 % by 0.006–0.014.
  - *Repair:* EB prior strength on p from the population's low-rate men; Thompson-style integration over p in the index.
- **F4. Harm-then-rescue: +0.10 behind the oracle** (0/12). She under-bids rescues, and the harm is subtracted outside the index table (rule R1).
  - *Repair:* put h̄ into the arm's per-state loss inside the table (a 2-D index is cheap enough), and take AP4's phase head as the forecaster.
- **F5. The mirror draws 15 need-driven acts per 100** (oracle 8.6). There is no otherness here. *Repair:* AP1's o.
- **F6. The curvature is biased low by 12 %** (prior strength). *Repair:* EB on the prior's strength.
- **F7. Sign biases:** 2 % +0.040, noise +0.077, mirror −0.059.
- **F8. Learned ŵ, r̂ and the return hazard tie their fixed versions** on loss, pooled. The hazards beat a fixed population value; restlessness itself does not beat a stationary arm with the deaf spike. The spike, not the drift, ends the vigil.
- **F9. `detach` partly releases the depressed man in his trough** (anch min 0.41) and the cycler (0.53). A fact for the switch, counted because CAP1 asked for a form that would not do this.
- **F10. `letgo.operator` is inert in this module.**
- **F11. The rule wins against the design** at 2 % in 6/12 worlds (tie, +0.001).
- **F12. No mood states.** Depressed moods are not found (AP4 F4).
- **F13. Not run:**
  - a join into AP1's actual code;
  - indices for play, ack and comfort;
  - words;
  - bounded memory (night replay reads the whole stream, O(T); it needs a window or sufficient statistics, CAP2);
  - a world whose true discomfort is AP4's hinge (the mind's quadratic form is then misspecified).
- **F14. The post-hoc changes** below (8, all before the test seeds).

## 9. Post-hoc changes (all made before any test seed was run; listed in order)

1. **1-D frozen-need index → 2-D index on (π, d).**
   - Dev seed 200: the frozen index valued finding a gone man as an endless stream of answers at today's need, about 10× the true stake, and the vigil never ended (15 bids per 100 late).
   - The 2-D index makes her own deficit the arm's loss. It is the main design change.
2. **Geometric → arithmetic posterior mean for hazards** (the predictive probability), and a 10⁻⁶ hazard floor added to the grid. Same dev look.
3. **Night replay** (forward–backward re-attribution of harm). Dev seed 200: harm-then-rescue drew 0.8 bids per 100, because the first harm phase was blamed on "live".
4. **Coarser key grids for the index table, 28 candidate costs, and a convergence stop.** Made for compute on a shared machine (load 15–25 on 4 cores); the dev behaviour was unchanged.
5. **Refresh of the table key every 50 steps, not 25.** The aborted first population run used 25; the population actually used ran with 50.
6. **Cuts for load.** Population 8 → 4 seeds; test 12 → 6 seeds; fresh 4 → 2; side arms on partner subsets. The first population run was killed by a time limit and never read.
7. **Baseline grids.** The give-up rule's grid was cut to 18 settings, and its best θ (0.15) sits at the grid's edge. The fixed cost's optimum (0.03) sat at the edge, so the grid was extended down on the same dev seeds and tuned to 0.01 (interior).
8. **The vigil is measured on need-driven address, not raw bids.** The habit floor confounds bids. This was decided after the dev smoke test, before any test result.

No change was made after the test seeds ran, and the fresh seeds agree:
- design − fixed cost −0.039 ± 0.009 (53/64);
- design − rule −0.151 (57/64);
- design − oracle +0.003;
- 2 % need-driven 8.7 / 3.0;
- vigil 11.1 / 2.0 / 1.0 / 0.6, ends 3/4;
- harm-then-rescue 36.2 against 60.3 per unit of need;
- depressed gap 15.

## 10. Hand-set table

| # | Item | Value | Kind | Learnable? how |
|---|---|---|---|---|
| 1 | restless two-state arm; gone = exact zero; p is a trait | — | **form** | the number of states by evidence (sticky HDP) |
| 2 | the Whittle index on (π, d) with her deficit as the arm's loss | — | **form** | — |
| 3 | smooth convex discomfort φ = ŵf², read through interoception | quadratic | **form** | a nonparametric curve on interoception |
| 4 | the index enters the one softmax as W − λ | — | **form** | — |
| R1 | expected harm subtracted outside the index table | — | **rule** (planner convention) | harm in the arm's loss (F4) |
| R2 | certainty equivalence: posterior means, snapped, in the index | — | **rule** | integrate over the posterior (F2) |
| 5 | discount γ | 0.99 | debt | from body time constants |
| 6 | parameter grids (p 16, i 6, q 8, floor 10⁻⁶) | — | debt | a continuous hazard prior (CAO2) |
| 7 | EB pseudo-count per grid cell | 0.5 | debt | marginal likelihood |
| 8 | initial P(live) | 0.95 | debt | population base rate |
| 9 | index numerics: 41 × 21 cells, 28 costs to 31.6, ≤ 400 iterations, tolerance 2·10⁻⁴ | — | debt | compute budget |
| 10 | key-snapping grids (KP, KI, KQ, LG, RG, AG) | — | debt | compute budget |
| 11 | key refresh every 50 steps; night every 250 steps | — | debt | sleep schedule from her body |
| 12 | harm-per-bid prior Beta(0.5, 20) | — | debt | EB over partners |
| 13 | fatigue-law ridge 50; curvature prior strength (0.2 in f⁴ units); relief prior strength 5; hurt-law prior (0.95, 0.2; 20) | — | debt | EB on strengths (F6) |
| 14 | leak and own-world regression start and ridge | 0.01, 0.0005; 10⁻³ | debt | her own first days |
| 15 | habit-rate EMA b̄ (her self-model inside the price) | 0.01 | debt | AM1's π_h |
| 16 | habit π_h | 0.05 | debt (AP1 owns it) | AP1's learned habit |
| 17 | temperature T | 0.1 | debt (AP1 owns it) | by regret (CAM3) |
| — | `detach` horizon | 300 steps | switch operationalisation | listed, not counted |
| — | world prior, partner schedules, baseline grids, seeds, windows, the 1.5 criterion | — | test parameters | listed |

**Count:**
- **Rules: 2** (R1, R2; planner conventions, not behaviour rules).
- **Forms: 4.**
- **Own hand-set entries: 17** (about 24 values counting parts).
- **Failed checks: 14** (F1–F14).
- **Learned values: 9** (p, i, q_off, q_on per partner; EB prior; the fatigue law; ŵ; r̂ per partner; the leak and Â; the hurt law; harm per bid per state).
  - **3 beat their fixed versions:** the hazards, the EB prior, the price against a fixed cost (also the index, weakly).
  - **3 tie:** ŵ, r̂, the return hazard against a stationary arm.
  - **1 is mixed:** the price against AP4's edge.

**AP4's c_f is gone,** and nothing in the mind decides the 2 % figure except learned body quantities and γ.

## 11. Can express, cannot, ablations

**Can express:**
- patience with a man who is slow to answer (π stays high while his rate is a trait);
- "he's gone" as a belief that reaches near-certainty;
- check-backs that thin out as his absence lengthens, faster where looking costs her more;
- noticing his return the moment he reaches out;
- reaching for a rare answerer in proportion to what his answers give and what reaching costs her body;
- checking a harmer only when his rescue is due.

**Cannot express:**
- grief as a felt change (P(gone) is a belief; only `detach` changes her need);
- hope that rises over a long absence ("he might come back"), because q̂_on only falls;
- his moods;
- otherness;
- guarded staying;
- the extinction burst. Her check rate falls monotonically after he stops (12.2 → 3.0), with no rise first. AQ3's field.

**Ablations (predicted from the equations, then run):**

| Remove | Predicted | Run |
|---|---|---|
| the deaf spike (stationary rate only) | the vigil never ends (AO3) | not run in this form; the stationary arm *with* the spike ends 12/12 |
| the d dimension (frozen need) | the vigil persists | dev seed 200: 15 bids per 100 late (post-hoc change 1) |
| the information value (reach × value) | more overbidding at good men; a longer vigil | real 47.7 against 20.5 bids; vigil ends 5/12 |
| the learned price (fixed cost) | AO3's flat trap shape | 2 % 11.8, 10 % 41.5 need-driven |
| AP4's edge in place of the curvature | the 2 % figure moves with c_f | 7.2 → 16.6 |
| night replay | harm-then-rescue frozen out | dev 0.8 bids per 100 |
| return hazard | slower return | median 19 against 10.5 (stationary); ties without the return hazard (initiations) |

## 12. Cost (M1)

- **Filter:** 6,144 × 2 cells, about 0.2 MFLOP per step. At 5 Hz that is 1 MFLOP/s, against AP1's rollouts of about 65 kFLOP per decision (CAP2).
  - It is the largest per-step item. A coarser grid is untested.
- **Index tables:** about 0.1–0.5 GFLOP each, built when the snapped parameters change.
  - 1,071 distinct tables served about 1,800 lives here, and one partner needs a few dozen over his first weeks.
  - 7 KB each; cached for good.
- **Night replay:** O(T) over the whole stream (3 bits per step). At 5 Hz a month is 13 M steps. It must be windowed (F13), as CAP2 asked of AP4.
- **Everything else is scalar.** The decision itself is a table lookup.
