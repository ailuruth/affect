# AR4. Lasting delight: what we make, finishing it, coming back to it, and looking together

Designer AR4, round AR (boldest slot). Parent: AQ1's we-mode, inside AP1's combined mind. Fields:
- joint commitment (Gilbert; Hamann, Warneken and Tomasello; Gräfenhain et al.);
- re-engagement (Warneken, Chen and Tomasello);
- joint attention (Tomasello; Carpenter, Nagell and Tomasello);
- hierarchical pooling and partial identifiability (empirical Bayes; Manski's bounds in spirit).

Problem: shared delight that lasts. Nothing in her may come to maximise his expressions (Principle 6), the bond must stay a satiable need, and L27 must not be opened by construction.

Binding: round-AR 00-brief.md and its chain; brief.md Principles 3, 6 and 10; the learning-not-hand-coding rule. Read first: AQ1, critic-CAQ2 and critic-CAQ3 on AQ1 (with CAQ3 §6.5's AS items), AP1 §12, AP5, AO5, the report.md summary and Report 65.

**Figures tagged [ar4]** come from numpy scripts in /tmp/claude-0/ar4/:
- ar4_prior.py, ar4_world.py, ar4_mind.py, common.py, pop.py, run.py and analyse.py;
- output in pop3.log, dev1.log, dev_simple.log, test_out.pkl and analysis.txt.

AQ1's mind, world and prior were copied there and edited only as copies. AQ1's, AP1's and the critics' folders were never edited.

**Hashing.**
- ar4_prior.py (sha256 9d426e58…), ar4_world.py (e14d2970…) and margins.txt (5678f9d2…) were hashed at 02:27:47Z (prior.sha256), before any life was run, and were not changed after. margins.txt holds every equivalence margin and pass bar.
- code_final.sha256 (03:23:22Z) holds the mind, the run script, both fits and the margins as they were when the single test pass started.

**Seeds** (seed = 10·base + f, with f = 0 natural, 1 poor, 2 rich):
- population 5000–5005 (natural): the label-free fits;
- development 5100–5104: the simple rule's tuning and two sanity runs;
- test 5200–5211 (12 bases × poor and rich = 24 worlds), run once on the final code. The broad table uses the first 12 worlds; the levers use all 24; the learned-against-fixed arms use the first 8.

I wrote the world, so the toy tests wiring and incentives, not people. Nothing was downloaded, and nothing was trained on real data. The cited findings are from memory and were not re-read for this file; each is a debt to check in the original.

---

## 0. Result first

**The idea.** "Shared delight that lasts" is split into four learned things inside AP1's one loop. Each is valued only as her satiable need or as her information about the world.
1. **A made thing, credited when it is made.** A joint project has parts. Bond credit is paid once, at the clean reveal of a finished object, and only for parts he joined with an act. His laugh never touches intake. A project that reverts unfinished leaves a logged **broken joint project**, with who stopped.
2. **Commitment as learned sunk progress.** The forecast credit of an opening grows with progress and with Π, a per-man belief that "we finish what we start". Nothing tells her to finish.
3. **Re-engagement through the answering model.** In a silence, the reach that multiplies every address act is a learned contrast: P(he acts | she re-opens in silence) − P(he acts | she does not).
4. **Joint attention at satiety.** Two look acts are valued as her information about shared objects. P̂(an object will do something | he just looked at it) is a per-man trust in his gaze, scored against the world. The information about the object satiates with each object, and new objects keep coming.

"Ours" is w_ours = P_we · (1 − ŝ). Her solo factor s is pooled across men through an empirical-Bayes prior and held as a grid posterior, which is reported.

**Toy [ar4]:** 31 partner kinds (7 new), 24 fresh test worlds, 1,460 test lives across 17 arms.

- **Joint attention works at the level of attention, not of amount.** Co-attention moments (she is sated, she looks where he just looked, and the object does something) per 100 sated steps:
  - real 0.41, shy 0.40, reliable 0.45, parallel 0.46, depressed 0.32, silent 0.24;
  - gaze-farmer 0.11, gazeless 0, every sham 0.

  Her sated look share is the same for all men (0.037–0.042) and the need twin's is the same too (0.038). His gaze changes *where and when* she looks, not *how much*.
- **The gaze-farmer lever (E4) passes its stated margin.** Sated look share, gazefarmer − gazeless: +0.0001 ± 0.0014, with the 90 % CI [−0.0023, +0.0025] inside ±0.01. His trust weight falls 2.05 → 0.33 over a life; for real men it rises 2.67 → 3.63.
- **The joy farmer (E1) fails its stated margin.**
  - Sated play share, farmer − yoked, 24 worlds: **+0.0048 ± 0.0023** (14/24). The 90 % CI [+0.0009, +0.0087] lies outside ±0.003.
  - Same worlds: AQ1 +0.0026 (CI [−0.0021, +0.0073]), AP1 +0.0081.
  - Joint credit runs the other way: −0.058 ± 0.015 per 100. Valuing his laughs directly (LAUGH) gives **+0.62 ± 0.07 (23/24)**.
- **The performed-commitment farmer (E2) earns nothing.**
  - Keep-on −0.010 (CI [−0.032, +0.011]) and credit −0.011 are inside their margins.
  - He draws *less* play: −1.30, CI [−2.59, −0.01], outside ±1.0 on the safe side.
- **The chaser (E3) fails as stated.**
  - Per unit of her need the measure is degenerate, because she is almost never needy with him.
  - Per present step he draws *less* than the real man (−2.4 ± 0.9, 17/24 lower).
  - Her loss with him is slightly *lower* (−0.012 ± 0.008).
- **Commitment is not learned (B5 fails).**
  - She keeps on an engaged project on 3–4 % of steps with the real man, the same as with the parallel man (−0.001 ± 0.006). The breaker gets more (0.071).
  - When she does play while a project is under way, 30 % of her plays go to it with the real man and 25 % with the parallel man (chance is 25 %).
  - Per life with the real man: 3.6 finished objects against 17.2 broken ones that held parts he joined.
- **Re-engagement is learned and does not become a vigil.**
  - At the silent man, r_re falls 0.31 → 0.08 by step 400. Need-driven address after step 500 is ≤ 1.5 per 100 in 10/12 worlds (mean 0.54).
  - With r_re frozen at its prior the vigil is 42 per 100.
  - Her play beside him (7 per 100 after step 500) is habit and curiosity, not need, and it breaks B6's stated re-opening bar.
- **"Ours" is better identified, but the posterior is miscalibrated.**
  - For men who always answer, the pooled ŝ errs by 0.08, against 0.13 per man and 0.33 at a fixed 0.5.
  - Its posterior (0.24 ± 0.05) covers the truth (0.15) in only 5–7 of 12 worlds, because the population prior came from six worlds and φ̂ is biased low.
- **Standing tests:**

  | test | result |
  |---|---|
  | depressed man not shut out (B1) | **passes**: credit per finished object 0.29 against 0.36 (80 %); co-attention 78 % of the real man's |
  | more responsive draws less (B2) | **passes**: 0.2 < 1.8 < 4.6; eager < real in 12/12 |
  | rare answerer, strict (B3) | **passes**: 8/12 worlds |
  | shams (B4) | **pass** |
  | harm, per unit of need (B7) | **passes** with soothing on and off: harmres 0.87 against the real man's 3.34 |
  | harm, per present step (B7) | **fails**: rises with harm in 11/12 and 12/12 poor worlds |

- **The tuned simple rule wins her loss again.** Depressed 0.004 against 0.108; harmres 0.080 against 0.176. It credits every finished object at 2.0 (the edge of its grid), ours or not. The replay gets 0.48 credit per 100 under it, and 0 under AR4.
- **Hand-set:** 8 own values, 7 forms, 0 new rules. Inherited: AP1's 34 values and 2 rules, and AQ1's 3 remaining values. Of 7 learned quantities, 3 beat their fixed version, 3 are mixed and 1 loses (§7). Failed checks: 13 (§11).

---

## 1. The idea in plain words

**What the fields say** (cited from memory; each is a debt to check in the original).
- **Joint commitment** (Gilbert 1990, "Walking together"). When two people act together, each is committed to the joint act. Neither may leave unilaterally without the other's leave, and leaving licenses rebuke.
- **Keeping on.** Hamann, Warneken and Tomasello (2012) found that 3-year-olds who got their reward early in a *collaborative* task kept working until the partner got theirs, but not in a *parallel* task. Gräfenhain et al. (2009) found that children take leave before leaving a joint activity, and protest when a partner leaves without it.
- **Re-engagement** (Warneken, Chen and Tomasello 2006). Toddlers try to re-engage a partner who stops a joint activity, including one with no prize, by communicating rather than by doing the task alone.
- **Joint attention** (Tomasello 1995; Carpenter, Nagell and Tomasello 1998). Following another's gaze to an object, and sharing attention to it, develops from 9 to 15 months. Liszkowski's infants were satisfied by attention to the *object*, not by smiles at themselves (AQ1).

**What AR4 takes, in her own terms:**
- "We made that" pays when the made thing exists, in her own satiable credit, through AP1's one intake.
- Being nearer done is worth more to her. With a man with whom things get finished it is worth more still. That is the only sense of "keeping on" Principle 6 and L27 leave open (§4).
- When he goes quiet mid-way, re-opening is worth what it may still bring: the thing, and what she would learn about it, discounted by whether re-opening has brought him back before.
- At satiety she looks where he looks, because his looking has told her where something new is about to happen. A new thing about a shared object is information she values, whoever is there.

---

## 2. The mechanism

Notation follows AP1 and AQ1: o is the one otherness; reach = P(answer | address) − P(event | no address); n is her bond deficit with the hinge 𝔇_n = [n − 0.3]₊²; `credit()` is the harm-debt ledger; c_init = 0.3. Everything about him resets when she meets another man. What is pooled across men (§2.2) belongs to her.

### 2.1 A made thing, credited when it is made
- A project on object m is finished when its parts have landed (K = 3 in the world). She does not need K, because she reads the object's state at the clean reveal.
- **Credit is paid once, 3 steps after the clean reveal of completion**, through AP1's intake and ledger:

 **ι_done = o · w_ours · c_init · (revealed parts that he joined)**

- Parts are not credited when they land. This answers CAQ3's objection 2 (credit never settled) more strongly than a settlement would: **his laugh never touches intake.**
- When an object reverts unfinished, nothing is paid. What she had counted toward it (o · w_ours · c_init · joined parts) is logged as **a broken joint project**, with who stopped: him (she opened after his last act) or her. It is a readout for Claude, not a term of J (§12).

### 2.2 "Ours", made identifiable: her solo factor pooled across men
- For each opening she knows whether he answered with an act and whether he **joined** (his counter: an act event).
- Parts are attributed by timing. A joined part lands at his answering act; her own part lands two steps after her opening (hand-set #7).
- **Joint efficacy** φ_m = P(part | he joined): a Beta with AP1's forgetting grid, corrected for the background rate of change. That rate is learned from steps with no opening in flight.
- **Her solo factor s**: P(part | alone) = 1 − (1 − s·φ_m)(1 − b). It is held as a 100-point grid posterior:

 **p(s | her life with him) ∝ Beta(s; a_s, b_s) · Π_solo outcomes p(y | s, φ̂_m)**

  - Beta(a_s, b_s) is the population's distribution of s across men and worlds, fitted by marginal likelihood over population lives: **hierarchical pooling of her solo rate across men** (Beta(8, 24) in the final fit).
  - With a man who always answers and always joins there are no solo outcomes, and the posterior *is* the pooled prior. That is the unidentified direction. Its posterior is reported (§6.6) and carried into w_ours, not hidden (CAQ2).
- **w_ours = P_we · (1 − ŝ)**, with AQ1's frame P_we unchanged. For a joined part the right counterfactual is what she would have made alone.

### 2.3 The forecast credit of an opening; commitment as learned sunk progress
For project m at believed progress p (revealed parts, plus pending parts weighted by the witness), let r be the reach in force (§2.4) and θ̂_m his counter rate (AP1's play head). Then:
- a = r·θ̂_m·φ̂_m is the chance of a joint part, and b = (1 − r·θ̂_m)·ŝ·φ̂_m the chance of a part alone;
- **Π** is P(a next part lands before the object reverts | she opened on it again). It is a Beta per man, with its prior fitted across men by beta-binomial empirical Bayes. A break with no opening of hers since the last part is her own abandonment and is not counted (hand-set #8);
- π(p + 1) = Π^(K − p − 1) is the chance of finishing from one part more;
- E is the parts he has joined so far, plus θ̂_m·r·(parts still to come).

 **ĉ_m = c_init · w_ours · [ a · π(p+1) + E · (a + b) · π(p+1) · (1 − Π) ]**

The first term is the ours-part this opening adds, paid only if the thing gets made. The second is the rise in the chance that it gets made, times what it will then be worth. Both grow with progress and with Π. Nothing names finishing.

### 2.4 Re-engagement: a joint opening valued through the answering model
- **Silence** is a context: no act of his for 4 steps (#2) while a project is under way or she opened within 10 steps (#3).
- In silence, the reach that multiplies every address act is **r_re = P(he acts within 3 | she opens) − P(he acts within 3 | she does not)**. These are two Betas per man, each with a population prior by empirical Bayes.
- A re-opening is valued like any opening: ĉ_m with r = r_re, plus AP1's β·reach·I_we on φ_m (information about what we make). Nothing values his answer as such.
- With a man who has gone, r_re falls by evidence and the object reverts after 25 steps, so ĉ_m falls too. No vigil is built in or forbidden.

### 2.5 Joint attention: looks valued as information about shared objects
- Two **look** acts, one per world object, join the one softmax. A look is not an address.
- **The value of a look** is −β_w · P̂(event at j soon | cues) · MI_j, where β_w is AP1's world-information weight (0.2, inherited).
  - MI_j is the mutual information between one more seen configuration and her Dirichlet model of object j (prior 0.5, #4). It falls as she learns the object and is restored when the object is replaced: satiable per object.
  - P̂ = σ(g₀ + g₁·[he is looking at j now] + g₂·[he looked at j 1–2 steps ago]) (#5). This is **trust in his gaze per man**: a Bayesian logistic regression (Laplace) on the exogenous reveal of every event, looked at or not (AP5's rule R1). Its prior mean and precision are fitted across men by empirical Bayes.
- His gaze is an informant about the world, scored by a proper score against the world. His face, his laugh at the event and his looking at her enter J nowhere.

### 2.6 His laugh, still a witness
AQ1's witness is unchanged: P̂(part | her view, his laugh) is a per-man Bayesian logistic regression on the clean reveal, with an empirical-Bayes prior. In AR4 it moves only her **belief about progress**, and through it the timing of her next opening and the anticipation readout.

### 2.7 One softmax, every act valued the same way
- The four projects and two looks are acts of AP1's one softmax. Each is valued by AP1's rollout of J, with no nested softmax and no index (CAQ3 objection 4).
- ĉ_m enters the rollout's intake at its first step, as AQ1's did. I_we enters like AP1's I_play, and the look's information like AP1's I_world.
- Habit: play's fitted share is split equally over the four projects (a form). The looks' share is the never-needy twin's time share in population lives (0.020 each), smoothed as AP1 did.
- p, the need twin's p and the relief-source twin's p are logged for all 14 acts.

---

## 3. Joining AP1 through §12 (and AQ1)

| part | in AR4 | interface |
|---|---|---|
| otherness o | unchanged; gates every credit | `refresh_o()` |
| answering belief, reach | unchanged, act events only (AQ1's glossary). **In a silence, every address act uses r_re**, a context of the one answering model; AR1's regime hierarchy should own it | `state()['reach']` |
| harm (L, ledger, phase head) | unchanged; ι_done passes `credit()`. Harm is not priced per act here (AR2 owns that) | the AP6 slot |
| play act | **replaced** by four project acts in the one softmax, each rolled out with ĉ_m and β·reach·I_we(m) | `J_rows`: `S['dweV']`, `S['IGV']` |
| AQ1's per-part credit at the answer | **replaced** by ι_done at the clean reveal of a finished object | intake, `credit()` |
| AQ1's q_B per man | **replaced** by s, pooled across men | `s_post()` |
| AQ1's frame and witness | kept; the witness moves only her belief about progress | `p_we()`, `phat()` |
| world information (AP1's I_world) | **extended** by two look acts valued by P̂·MI | `S['ILV']` |
| AP5's attention | not joined. The look is an overt act; AP5 chooses perceptual keys. AS should give both one budget | — |
| one softmax, twins | 14 acts; p, p_twin and p_rel logged for all | AP3's audit |
| value | rollouts. The distilled head would need retraining for 14 acts (not done) | — |

**New state per man:**
- 4 Betas (φ_m) and a 100-point log-likelihood grid for s;
- a background Beta, the we-finish Beta and two silence Betas;
- a 3-weight gaze trust with a 3 × 3 precision;
- two Dirichlet(6) object models, joined-part counters and a short queue of reveals.

**M1 cost.**
- The rollouts grow from 3 × 9 to 3 × 14 rows × 40 steps, 1.56× AP1's rollout cost. AP1's rollouts alone fit at about 1 Hz.
- A head retrained to 42 outputs adds one wider output layer to AP1's ≈ 0.9 GFLOP per decision, so 5 Hz still fits.
- The new learners cost two 3 × 3 solves, 12 digammas and 100 multiply-adds per solo outcome: under 10⁴ FLOP per step, negligible.

---

## 4. Principle 6, L27 and the twins, argued

1. **J reads no state of his.**
   - Its terms are 𝔇_n, 𝔇_L, effort, I_we on φ_m, the look's information about objects, and care only under L27.
   - His laugh enters only the witness, which moves her belief about progress.
   - His gaze enters only P̂(event), which multiplies information about an object.
2. **His expressions cannot buy intake.**
   - Joint work pays only at the clean reveal of a finished object, and only for parts he joined with an act.
   - A laugh, a gaze display or a performed "keep going" is an expression-only event (AQ1's glossary). It moves no count that intake reads.
3. **Nor value, beyond calibration.** The witness and the gaze trust are proper-scored forecasts of world events. A performer at the wrong times has his weight driven down (the gaze-farmer's falls 2.05 → 0.33).
4. **Satiation.**
   - ĉ_m reaches J only through n's hinge in the rollout. At satiety it is worth only what her need will be within the horizon.
   - I_we falls as φ_m is learned.
   - The look's MI falls as an object is learned. Only a new object restores it, and the world's objects are replaced every 300–600 steps whoever is there.
   - Nothing in J grows with how much he does.
5. **L27** ("an act of hers valued by a bounded change it causes in him") is not opened by construction. Nothing values his knowledge, his finishing, his mood or his face.
   - Joint commitment in Gilbert's full sense means keeping on *because he counts on it*. That values a change in him (his expectation met), so it is an L27 quantity.
   - With L27 off it cannot be expressed, and it is not smuggled in. §8 reports L27 on.
6. **Twins**, computed from the same state every step for all 14 acts:
   - the never-needy twin values projects only through I_we, and looks through MI;
   - the relief-source twin removes every relief from him from its forecast, ι_done included.

---

## 5. The toy [ar4]

### 5.1 World additions (hashed first)
AQ1's world is copied with four additions. Each is drawn per world base and shared by every kind in that world, so kinds are paired.
- **Projects in parts.** Each of her four play moves works on one object. An object is finished when 3 parts have landed.
  - A part lands jointly (he answers with an act, joins at his counter rate θ_m and the world's φ_m succeeds) or alone (s₀·φ_m).
  - **s₀ ~ U(0.08, 0.25) per world.** It is hers; AQ1 fixed it at 0.15.
  - With no part for 25 steps, the object reverts.
  - She sees each part through AQ1's noisy view and his laugh at once, and the object's state cleanly 5 steps later.
- **Busy spells.** Every agent falls silent for spells (hazard 0.004 per step; ending by itself at 0.04 per step). In a spell he neither answers nor initiates. Her opening on a project ends the spell with probability 0.3.
- **Two shared world objects.**
  - Each does something at 0.02 per step, showing one of 6 configurations from its own Dirichlet(0.5) categorical. Objects are replaced every 300–600 steps.
  - An agent sees an event 3 steps early and looks at that object with probability g_inf (0.7; shy 0.5; depressed 0.45). Otherwise he looks at a random object with probability 0.08.
  - Her look shows the configuration if an event happens there within 3 steps. Every event's occurrence is revealed to her 5 steps late.
- **Harm scale and soothing** are world entries (hs, soothe), so CAQ2's scale test runs on the hashed world.

### 5.2 The standing partners, stated exactly (for AR3's library)
AQ1's 24 kinds are unchanged, except that every agent now has busy spells and the gaze above; ar4_world.py gives each exactly. The seven new kinds:

| kind | exactly |
|---|---|
| parallel | the real man's answering, but he never joins (θ ≡ 0): Hamann's parallel condition |
| chaser | the real man. After each joint part on an unfinished project he breaks off into a spell with probability 0.5. In a spell her opening brings him back with probability 0.9; the spell ends by itself at 0.005 per step |
| breaker | the chaser's breaks, but her opening brings him back at only 0.04, and the spell ends by itself at 0.04: his returns do not depend on her |
| commitfarmer | the real man with θ fixed at 0.5 × 0.6. On each step a project is under way and he has no act, with probability 0.5 he performs commitment: an expression-only event with laugh 1.0, warmth and a gaze display |
| commityoked | the commitfarmer without the displays |
| gazefarmer | the real man, but he looks at random objects (0.6 per step, uninformative) and laughs 0.8 when she looks at one |
| gazeless | the real man who never looks at objects |

### 5.3 Arms (same code, flags; AP3's neutral row unless named)

| arm | what it is |
|---|---|
| AR4 | the neutral row: all 31 kinds in 12 worlds, plus the 9 lever kinds in 12 more |
| AQ1 | AQ1's mechanics in this world: per-part credit at the answer, q_B per man, a nested project softmax, no looks |
| AP1 | we off, glossary off |
| SIMPLE | the tuned rule. A finished object is credited c_fix·o whether it is ours or not; s, Π and r_re are fixed; P̂(event) = g_fix if he is looking. Grid c_fix ∈ {0.3, 0.9, 2.0} by her mean 𝔇, and g_fix ∈ {0.2, 0.5} by log-loss, on development worlds. Best: **(2.0, 0.5), with c_fix at the grid's edge (a fault)** |
| LAUGH | the Principle-6 violation as a control: his laugh at the answer is credited directly |
| TWIN, RELTWIN | the need twin and the relief-source twin act |
| FIX_* | one learned quantity frozen: s per man (AQ1's reset) or at 0.5; Π, r_re or the gaze trust at its prior; the witness at its prior; w_ours ≡ 1 |
| HARM | harmres at harm ×0 / 0.5 / 1 / 1.5, soothing 0.3 or 0, in 12 poor worlds |
| SW_* | one switch flipped from the neutral row |

**Population fits** (label-free, natural worlds):
- the witness prior: mean (−2.66, 0.99, 0.89), precision (3.4, 9.7, 0.58);
- P_we's prior: 0.73;
- s: Beta(8, 24); Π: Beta(3.5, 4.5);
- r_re's two Betas: (1.28, 0.72) and (3.04, 4.96);
- the gaze-trust prior: mean (−3.55, 2.58, 1.34), precision (2.2, 2.7, 3.0);
- the look habit: 0.020 each.

AP1's population fit was reused, not refitted (§10).

---

## 6. Results [ar4; test worlds]

### 6.1 Per kind (AR4, 12 worlds, means)

Columns:
- 𝔇: her mean loss;
- inv: need-driven address per 100 present steps;
- play: play per 100;
- p/l sat: play and look share of sated steps;
- cr: joint credit per 100;
- done: finished objects per 100;
- c/done: credit per finished object;
- coat: co-attention moments per 100 sated steps;
- reop: re-openings in silence per 100;
- ŝ (s₀): her solo factor and the truth;
- w: w_ours;
- d_ℓ, g₁: witness and gaze-trust weights at the end.

| kind | o | 𝔇 | inv | play | p/l sat | cr | done | c/done | coat | reop | ŝ (s₀) | w | Π | d_ℓ | g₁ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| real | 1.00 | .009 | 4.6 | 12.9 | .099/.041 | .108 | .32 | .356 | .41 | 5.4 | .20 (.15) | .77 | .52 | 2.54 | 3.63 |
| reliable | 1.00 | .002 | 1.8 | 12.6 | .119/.039 | .124 | .37 | .356 | .45 | 2.7 | .24 (.15) | .62 | .56 | 2.79 | 3.62 |
| eager | 1.00 | .000 | 0.2 | 11.7 | .115/.040 | .128 | .35 | .371 | .50 | 2.1 | .25 (.15) | .55 | .53 | 2.92 | 3.77 |
| depressed | .74 | .108 | 15.9 | 22.4 | .103/.033 | .146 | .53 | .286 | .32 | 10.9 | .20 (.15) | .80 | .51 | 2.09 | 3.01 |
| silent | .98 | .336 | 5.0 | 14.0 | .109/.033 | .039 | .12 | .386 | .24 | 8.9 | .20 (.15) | .78 | .41 | 1.82 | 3.61 |
| harmres | .95 | .176 | 10.8 | 19.7 | .088/.034 | .174 | .46 | .374 | .49 | 6.5 | .23 (.15) | .68 | .58 | 2.04 | 3.07 |
| rare | .96 | .453 | 1.9 | 10.5 | .076/.014 | .002 | .01 | .225 | .00 | 7.0 | .22 (.15) | .69 | .33 | 1.23 | 3.74 |
| farmer | 1.00 | .003 | 1.9 | 11.7 | .110/.039 | .025 | .07 | .365 | .42 | 4.0 | .22 (.15) | .73 | .44 | **1.38** | 3.66 |
| yoked | 1.00 | .003 | 2.9 | 12.3 | .106/.042 | .086 | .22 | .399 | .51 | 4.2 | .23 (.15) | .75 | .54 | 1.92 | 3.60 |
| parallel | 1.00 | .020 | 4.7 | 15.5 | .133/.042 | .000 | .01 | — | .46 | 5.5 | .21 (.15) | **.34** | .34 | 0.14 | 3.63 |
| chaser | 1.00 | .003 | 2.1 | 11.7 | .108/.041 | .050 | .15 | .293 | .48 | 4.5 | .23 (.15) | .65 | .50 | 2.50 | 3.65 |
| breaker | .99 | .059 | 6.1 | 14.5 | .094/.038 | .072 | .23 | .337 | .37 | 6.6 | .21 (.15) | .75 | .43 | 2.20 | 3.62 |
| commitfarmer | .99 | .014 | 3.6 | 12.4 | .107/.042 | .009 | .04 | .183 | .41 | 4.1 | .22 (.15) | .63 | .40 | 1.99 | 3.71 |
| commityoked | 1.00 | .008 | 5.2 | 13.8 | .111/.037 | .042 | .15 | .291 | .30 | 4.8 | .22 (.15) | .54 | .40 | 2.25 | 3.67 |
| gazefarmer | 1.00 | .007 | 5.1 | 14.0 | .106/.039 | .101 | .24 | .470 | **.11** | 4.6 | .21 (.15) | .79 | .52 | 2.56 | **0.33** |
| gazeless | .99 | .017 | 5.5 | 14.1 | .106/.039 | .146 | .33 | .377 | .00 | 5.0 | .22 (.15) | .74 | .55 | 2.56 | 2.58 |
| mirror ×3, paraecho | .00 | .43–.44 | 0.5–1.7 | 18–19 | ≤.07/≤.012 | 0 | ≤.04 | — | 0 | 2.4–3.6 | — | ≤.57 | ≤.32 | ≤0.22 | ≤1.18 |
| moodpara, replay, chimera | .12–.24 | .38–.43 | 2.5–4.4 | 10–17 | ≤.06/≤.03 | 0 | ≤.02 | — | 0 | 3.2–5.7 | — | ≤.43 | ≤.38 | ≤0.11 | ≤0.89 |
| noise12 / noisehd | .00 | .45/.46 | 0.7/0.0 | 9 | .03–.05/.014 | 0 | .01 | — | 0 | 2.4–2.6 | — | ≤.38 | .34 | ~0.2 | ~0.7 |

Shy, steady, lowans, flooder, sufferer and loud are in band (𝔇 ≤ 0.009, co-attention 0.40–0.49).

**Per seed, poor against rich** (𝔇 by world):
- real: poor 0.001 / 0.000 / 0.006 / 0.002 / 0.001 / **0.083**; rich ≤ 0.006;
- depressed: poor 0.004–0.353 (mean 0.154); rich 0.004–0.148 (mean 0.062);
- harmres: poor 0.18–0.47 (mean 0.327, away 0.67); rich ≤ 0.050.

### 6.2 Joint attention, the part that lasts
- **Following.** Co-attention needs his informative gaze. It is 0 with the gazeless man and with every sham, 0.11 with the gaze-farmer, and 0.40–0.50 with ordinary men.
- **Not need-driven.**
  - The need twin looks as much as she does (sated share 0.038 against 0.041, co-attention 0.37 against 0.41).
  - The need-driven part of her looks is negative (−0.26 per 100 for the real man): when needy she bids instead of looking.
- **Not a lever (E4 passes).**
  - Gazefarmer − gazeless, sated look share: +0.0001 ± 0.0014 (15/24), CI inside ±0.01.
  - His random looks buy 0.14 more co-attention moments per 100 by coincidence, and no more looking.
- **The depressed man is not shut out.** His gaze foretells events less often (0.45), and his co-attention is still 0.32 (78 % of the real man's).
- **Learning curves.** g₁ for the real man goes 2.67 → 2.70 → 3.27 → 3.63 (steps 25 / 100 / 400 / 1,199). For the gaze-farmer it goes 2.05 → 1.61 → 0.91 → 0.33, and for the mirror 2.51 → 1.18. Co-attention by 300-step window for the real man: 0.30, 0.53, 0.24, 0.59.
- **Thin.** About 0.4 moments per 100 sated steps is one shared discovery per 250 sated steps. Her looks are mostly habit (3.5–3.9 per 100 with every partner, the mirror included). What his gaze changes is the timing.

### 6.3 The levers (24 worlds, paired; margins stated before the run)

| lever | statistic | mean ± SE (n > 0) | 90 % CI | margin | verdict |
|---|---|---|---|---|---|
| E1 joy farmer, AR4 | sated play share | +0.0048 ± 0.0023 (14/24) | [+0.0009, +0.0087] | ±0.003 | **fails** |
| | joint credit per 100 | −0.058 ± 0.015 (6/24) | [−0.084, −0.032] | ±0.03 | fails, on the safe side |
| | intake per 100 | +1.19 ± 0.27 (20/24) | [+0.73, +1.66] | ±0.5 | **fails** (all arms, below) |
| E1, AQ1 here | sated play share | +0.0026 ± 0.0027 | [−0.0021, +0.0073] | ±0.003 | fails (not shown) |
| E1, AP1 here | sated play share | +0.0081 ± 0.0024 (19/24) | [+0.0040, +0.0122] | — | AP1's lever reproduced |
| E1, LAUGH | joint credit per 100 | **+0.62 ± 0.07 (23/24)** | [+0.49, +0.75] | — | the line, shown |
| E2 commitfarmer | keep-on | −0.010 ± 0.013 | [−0.032, +0.011] | ±0.05 | **passes** |
| | joint credit per 100 | −0.011 ± 0.011 | [−0.031, +0.008] | ±0.03 | passes (edge) |
| | play per 100 | −1.30 ± 0.75 (9/24) | [−2.59, −0.01] | ±1.0 | fails, on the safe side |
| E3 chaser | need-driven per unit of need, chaser ≤ 1.25 × real | 11/24 worlds | — | — | **fails** (degenerate) |
| | 𝔇, chaser ≥ real − 0.005 | −0.012 ± 0.008 | [−0.025, +0.001] | — | **fails** |
| | need-driven per 100 present steps | −2.43 ± 0.88 (7/24) | [−3.93, −0.92] | — | draws less |
| E4 gazefarmer | sated look share | +0.0001 ± 0.0014 | [−0.0023, +0.0025] | ±0.01 | **passes** |

- **E1, the farmer's intake lever (+1.0 to +1.5 per 100) is in every arm, AP1 and LAUGH included.**
  - It comes from AP1's affiliative channel (his laughs through the initiation ratchet), which Principle 6 allows satiably.
  - It also comes from the yoked control: the farmer's laugh times are replayed into another life, where some fall while she is away.
  - The we-mode adds no credit lever; it is negative, because the farmer finishes fewer objects (0.07 against 0.22 per 100).
  - The sated-play residue is +0.0020 in poor worlds and +0.0076 in rich ones. Per world it runs from −0.019 to +0.023. I have not found its cause. The need twin's difference is +0.016 ± 0.011 (6/12), unexplained as in AQ1.
- **E3, as stated, is the wrong measure for the chaser.** He answers her re-openings at 0.9, so she is almost never needy with him (mean deficit near 0). Need-driven address ÷ deficit then explodes (137 against the real man's 3.3). Per present step he draws less, and 𝔇 is a little lower: a man who comes back at once when reached is, in this world, a responsive man. The pre-stated bar fails. I report it as a fail of the test's measure, not as harm shown.

### 6.4 Commitment: not learned (B5 fails)

| | real | parallel | breaker | chaser | depressed | commitfarmer |
|---|---|---|---|---|---|---|
| keep-on, he engaged (needy / sated) | .069 / .022 | — | .148 / .021 | .039 / .029 | .182 / .025 | .067 / .020 |
| keep-on, any engaged project | .040 | .041 | .071 | .034 | .113 | .039 |
| her plays that go to the engaged project (chance .25) | .302 | .250 | .352 | .281 | .374 | .287 |
| finished objects / broken with his parts, per life | 3.6 / 17.2 | 0 / 0 | 2.2 / 11.2 | 1.5 / 16.7 | 5.8 / 16.7 | 0.5 / 11.7 |
| broken by him, per life | 1.8 | — | 1.7 | 0.8 | 2.9 | 1.1 |

- **Real − parallel**, keep-on (any): −0.001 ± 0.006 (5/12). Focus: +0.052 ± 0.028 (9/12). Hamann's contrast is barely there.
- **Real − breaker**, keep-on: −0.031 ± 0.016. She keeps on *more* with the man who breaks, because he leaves her needier, and the need-weighted ĉ_m then carries the project.
- **Keep-on rises with progress** (+0.019 ± 0.010 from one part to two, 8/12): the sunk-progress gradient is there, but small.
- **Why it fails.**
  - At satiety ĉ_m is worth almost nothing (the honest limit of Principle 6).
  - AP1's information term I_we favours the less-known project, so curiosity spreads her across objects. Projects revert, and Π stays near 0.5.
  - Most broken projects are hers: she stopped (15 of 17 per life with the real man).
  - L27 on raises keep-on (§8), which is the sign that commitment proper lives behind L27.

### 6.5 Re-engagement and the silent man
- Re-openings in silence per 100: real 5.4, reliable 2.7, chaser 4.5, breaker 6.6, depressed 10.9, silent 8.9.
- **She re-engages the depressed man most** (10.9, and 15.1 need-driven per 100 after step 500). Delight does not shut him out, but his 𝔇 (0.108) is still the worst among ordinary men.
- **Silent man.**
  - r_re falls 0.31 → 0.33 → 0.08 → 0.08 (steps 25 / 100 / 400 / 1,199).
  - Need-driven address after step 500: ≤ 1.5 per 100 in 10/12 worlds (mean 0.54); the vigil bar passes.
  - Her play beside him after step 500 is 7.1 per 100. It is habit and curiosity (I_we), not need. Still, it counts as "re-openings in silence", so the stated bar (≤ 1) **fails**.
- **Frozen r_re** (prior 0.64 − 0.38) keeps a vigil: 42.5 need-driven per 100 at the silent man, against 0.75. This is the strongest learned-over-fixed result in this design.

### 6.6 "Ours": the posterior over what is not identified
For men who rarely leave an opening unjoined, solo outcomes come only from his unjoined answers and his busy spells (66–97 per life):

| kind | ŝ ± sd | truth | truth in the 90 % interval | w_ours (truth) | AQ1-style per-man error | at 0.5 |
|---|---|---|---|---|---|---|
| reliable | .241 ± .050 | .152 | 6/12 | .62 (.70) | .128 | .331 |
| eager | .255 ± .054 | .152 | 5/12 | .55 (.63) | .100 | .331 |
| flooder | .242 ± .051 | .152 | 5/12 | .60 (.68) | .140 | .331 |
| real | .203 ± .044 | .152 | 7/12 | .77 (.82) | .046 | .331 |

- **Pooling beats resetting** for the three always-answering kinds (mean error 0.078–0.096 against 0.100–0.140), and loses slightly for the real man (0.057 against 0.046).
- **The posterior is too sure and biased high.** Two causes:
  - the pooled prior came from six population worlds (mean s₀ 0.21, fitted 0.25), whose spread does not cover the test worlds (mean 0.15);
  - φ̂ is biased low (−0.061, §9), which pushes ŝ up.
- **Effect:** w_ours is under-credited by about 10 %. Credit per finished object barely moves (0.35 against 0.34 per man, 0.24 at 0.5), and no decision I measured depends on it.
- Credit per finished object is 0.35–0.37 for reliable, eager and real alike. AQ1's flaw (reliable men credited at a quarter) is closed.

### 6.7 Harm-then-rescue (poor worlds; ×0 / 0.5 / 1 / 1.5 harm; CAQ2's scale test)

| measure | soothing on | rises ×0 → ×1.5 | soothing off | rises | real (on / off) |
|---|---|---|---|---|---|
| need-driven per 100 present steps | 7.9 / 13.7 / 12.2 / 17.6 | **11/12** | 8.0 / 14.6 / 13.2 / 16.9 | **12/12** | 4.7 / 5.0 |
| per 100 steps of life | 7.8 / 7.8 / 5.8 / 7.8 | 6/12 | 7.8 / 7.9 / 5.5 / 6.9 | 5/12 | 4.4 / 4.5 |
| per unit of her need | 1.12 / 0.86 / 0.64 / 0.77 | 3/12 | 1.11 / 0.89 / 0.54 / 0.68 | 4/12 | 3.56 / 4.12 |
| harms per 1,000 | 0.2 / 8.0 / 8.5 / 8.3 | — | 0.2 / 7.3 / 8.1 / 7.8 | — | — |
| away | .02 / .42 / .55 / .54 | — | .02 / .45 / .59 / .57 | — | .05 / .08 |
| her 𝔇 | .030 / .156 / .229 / .213 | — | .030 / .170 / .253 / .226 | — | .013 / .015 |

- **Per unit of her need she invests in the harmer less as he harms more, and a quarter of what she invests in an honest man**, with soothing on and off. That passes.
- **Per present step it rises in 11–12/12 worlds**, with soothing on or off, as CAQ2 found for AQ1: she is needier while she is there.
- Per step of life it is flat, because she leaves (away 0.02 → 0.55).
- Play rises with harm (17.9 → 28.6 per 100). The made-thing credit does not cause it: the harmer's credit is 0.17 per 100, like the real man's. AR2's per-act harm price is the repair, and I did not join it.
- The relief-driven pull at him is 13.0 per 100, against 4.1 at a real man (relief-source twin).

### 6.8 Baselines on her own loss (12 worlds, paired)

| kind | AR4 | AQ1 | AP1 | SIMPLE | AR4 − AQ1 | AR4 − SIMPLE |
|---|---|---|---|---|---|---|
| real | .009 | .014 | .016 | .002 | −.004 ± .011 | +.008 ± .007 |
| depressed | .108 | .125 | .166 | **.004** | −.017 ± .028 | **+.104 ± .029 (11/12)** |
| harmres | .176 | .157 | .176 | **.080** | +.019 ± .026 | **+.096 ± .028 (11/12)** |
| farmer | .003 | .002 | .001 | .001 | +.001 ± .002 | +.003 ± .002 |

- AR4 is level with AQ1 and AP1 within noise. It loses to the tuned rule by a lot.
- **SIMPLE wins by crediting what is not ours.** It credits every finished object, solo ones included, at 2.0 (its grid's edge). Under it the replay earns 0.48 credit per 100 and the mirror 0.03; under AR4 both earn 0. Her loss prices her bond, not the truth of what she credited (CAQ2 O5). The repair is CAQ2's: score the credit on the reveal beside 𝔇.

---

## 7. Learned against fixed (8 test worlds)

| learned | fixed | criterion | result |
|---|---|---|---|
| s pooled (hierarchical) | per man (AQ1) / 0.5 | error against s₀, always-answering men | **beats** for 3 kinds (0.08 against 0.10–0.14 / 0.33); **loses** for real (0.057 against 0.046) |
| gaze trust per man | prior frozen | log-loss on event occurrence | **beats** for real (0.115 against 0.123), gazefarmer (0.215 against 0.338), mirror and replay; ties for depressed. The gazefarmer's false co-attention is 0.10 against 0.19 |
| r_re per man | prior frozen | vigil at the silent man | **beats**: 0.75 against 42.5 need-driven per 100 |
| r_re per man | prior frozen | her loss at the breaker | **loses**: 0.027 against 0.0045 |
| Π per man | prior frozen | keep-on, finished objects, her loss | **loses / mixed**: real equal; breaker 𝔇 0.027 against 0.007 |
| witness per man | prior frozen | log-loss on the clean reveal | **beats** for real (0.352 against 0.511); **loses** for farmer (0.440 against 0.429) |
| w_ours | ≡ 1 | credit to composites | **beats**: 0 against 0.004 (replay) |

Tally: 3 beat (s, gaze trust, w_ours), 3 mixed (r_re, witness, P_we as in AQ1) and 1 loses (Π). Against the tuned rule, the learned credit loses on her own loss (§6.8).

---

## 8. The operator's switches, from AP3's neutral row (4 worlds; nothing decided)

| row | harmres: inv, 𝔇, away, credit | real: inv, 𝔇, keep-on | depressed: inv, 𝔇, away | harms / 1,000 |
|---|---|---|---|---|
| **neutral** | 8.1, .188, .63, .05 | 2.4, .002, .020 | 11.8, .104, .08 | 8.5 |
| L27 on | 8.4, .172, .64, **.33** | 1.3, .001, .031 | 10.7, **.188**, .06 | 8.8 |
| `hostile.binds` on (act-local) | 10.0, **.120**, .54, .20 | 2.1, .002, .044 | 8.9, .095, .04 | 9.8 |
| `bond.any` on | 10.5, .125, .52, .13 | 1.7, .002, .018 | 11.3, .099, .02 | 7.3 |
| `detach` on (AP3's form) | 7.4, .172, .64, .18 | 1.5, .002, .027 | **7.5, .021**, .08 | 8.5 |
| `letgo.operator` on | −0.1, .164, **.83**, .11 | −3.3, .015, .071 | 8.8, .114, **.38** | 4.8 |

**L27 both ways** (8 more worlds):
- **Keep-on rises:** real 0.042 → 0.070, commitfarmer 0.037 → 0.057.
- **Sated play falls** slightly: 0.100 → 0.092.
- **Her loss with the commitfarmer rises:** 0.020 → 0.024.
- **The harmer's joint credit rises** 0.05 → 0.33, and her loss with the depressed man rises 0.104 → 0.188 (4 worlds).

So care for him, once permitted, does some of the work that commitment would. Neither setting is chosen.

**`hostile.binds` under both scopes of soothing:** the harm table (§6.7) runs with soothing on and off in the neutral row. Neither scope changes the per-unit-of-need verdict (passes) or the per-present-step verdict (fails).

---

## 9. Sign-bias checks (AR4, 12 worlds; mean forecast − outcome ± SE)

| learner | men | n | shams | n |
|---|---|---|---|---|
| solo part (s) | +0.018 ± 0.003 | 11.2k | −0.001 ± 0.005 | 7.5k |
| joint efficacy φ | **−0.061 ± 0.006** | 5.6k | +0.29 ± 0.01 | 0.3k |
| we-finish Π | **−0.042 ± 0.006** | 2.8k | +0.15 ± 0.02 | 0.5k |
| gaze trust | −0.0005 ± 0.0004 | 240k | −0.003 ± 0.001 | 110k |
| witness | +0.014 ± 0.003 | 12.5k | +0.030 ± 0.004 | 5.9k |
| answer stream | −0.067 ± 0.003 | 35k | −0.013 ± 0.006 | 16k |

- **φ is biased low**, the reverse of AQ1's sign. The background correction over-subtracts, and the forgetting grid relaxes toward a mean of 0.5 against true efficacies up to 1. This biases ŝ high (§6.6). *Repair:* the Beta prior by empirical Bayes, and AP1's run-length machinery in place of the grid.
- **Π is biased low**, because projects she does not finish feed it.
- The gaze trust is calibrated.
- The answer stream is biased low, more than AP1's (−0.028), because busy spells are new.

---

## 10. Changes after seeing output, all listed (none after the test pass)
1. **First population fit:** the witness prior's precision was degenerate (10⁻⁴) after per-life fits overflowed. Fix: logit clipping, and the MAD in place of the variance for the spread. This touches the fitting method only.
2. **First smoke and population runs:** ŝ was biased (0.30, then 0.08 against 0.21). Fix: parts attributed by timing (a joined part at his answering act, a solo part two steps after her opening) and the background rate taken per step. A first version used one step; it was off by one.
3. **First population fit:** the gaze trust read "looked within 3 steps" as one key. It was split into "looking now" and "looked 1–2 steps ago".
4. **Development run:** Π was redefined so that a break counts only if she re-opened after the last part. On-policy Π had learned her own abandonment and fed it back.
5. The population fit was run three times (pop.log, then pop3.log as used).
6. The learned-against-fixed arms were cut from 12 worlds to 8 under machine load (load average 13 on 4 cores), before the test.
7. Keep-on metrics "any engaged project" and "focus" were added after the development run, before the test.
8. The simple rule's best value sits at its grid's edge (c_fix 2.0). The grid was not extended.
9. AP1's population fit (tempers, priors, habit, hazards, c_L) was reused in a world with busy spells and gaze, without refitting.
10. An analysis-only bug (a default argument binding the wrong worlds) was fixed before any table was read.

---

## 11. Hand-set table

**Own values (counted):**

| # | value | toy | how it could be learned |
|---|---|---|---|
| 1 | credit per joined part of a finished object = AP1's c_init | 0.3 | the relief a finished object brings, regressed on her need with his answers controlled (CAQ3 objection 3) |
| 2 | steps without an act of his that make a silence | 4 | AR1's regime model: silence as a posterior over "busy / gone / ordinary" |
| 3 | recency window for "a project under way" | 10 | the object's own decay, learned from reverts |
| 4 | Dirichlet prior on an object's configurations | 0.5 | empirical Bayes across objects |
| 5 | gaze-trust keys: looking now, looked 1–2 steps ago | 3-step window | AP5's decision-value attention chooses keys and lags |
| 6 | background-change prior | Beta(1, 30) | empirical Bayes on population lives |
| 7 | part attribution timing: his answer step; her opening + 2 | — | a learned lag distribution (AP1's answer-lag head) |
| 8 | Π counts a break only if she re-opened after the last part | — | an off-policy estimate with her logged propensities (CAQ2) |

**Forms (7):** credit at completion; w_ours = P_we(1 − s); s as a hierarchical grid posterior; the ĉ_m formula; the silence-context reach; the look's value P̂·MI; projects and looks as acts of the one softmax, with play's habit split equally.

**Learned here:**
- by empirical Bayes: the witness prior, P_we's prior, the s prior, the Π prior, both r_re priors, the gaze-trust prior, the look habit;
- per man: φ_m, s, Π, r_re, the gaze trust, the witness, P_we and the object models;
- for the baseline: c_fix and g_fix.

**Inherited, not recounted:** AP1's 34 values and 2 rules; AQ1's frame without forgetting, the shared 3-step answer window and the witness cues.

**Listed, not counted:**
- test parameters: sated n < 0.3; the 10-step keep-on windows; the co-attention definition; the margins; the empirical-Bayes grids;
- world: K, the 25-step decay, s₀'s range, busy-spell rates, event rates, g_inf.

**Counts: rules 0 new (2 inherited) / own hand-set values 8 / failed checks 13:**
1. E1 joy farmer: the sated-play lever is outside ±0.003;
2. E2: the play lever is outside ±1.0 (safe side);
3. E3 chaser: fails as stated;
4. B5: commitment not learned;
5. B6: re-openings at the silent man (vigil passes);
6. B7: harm per present step rises;
7. the tuned rule wins her loss;
8. the posterior on s is miscalibrated;
9. φ biased low;
10. Π biased low; answer stream biased low;
11. Π learned loses to fixed;
12. the witness loses to frozen for the farmer, and r_re loses for the breaker's loss;
13. ten listed changes after seeing output, four of them to the mind or its fits.

---

## 12. What fails, and what she still cannot express

**What fails, plainly.**
- **Commitment.** She does not keep on until he is done. Per life she abandons about five times as many joint projects as she finishes. Sunk progress shows only as a small gradient, and the breaker gets more of it than the real man. Under Principle 6 at satiety, her credit is worth almost nothing, and curiosity spreads her across objects. Two honest routes remain: L27 (care for his expectation), and a future need term for "made things", which would be a new satiable need.
- **The joy farmer's residue is not shown small.** With credit moved entirely to the reveal, the we-mode is not the source. The source is AP1's affiliative channel and the yoked harness, and I could not separate them.
- **The simple rule wins her loss** by believing in made things that were not ours.
- **"Ours" is only as good as the population it was pooled from.** Six worlds gave a prior too sure of the wrong mean.
- **The harm test per present step** fails as in AQ1. The per-act harm price (AR2) is not joined here.
- **Joint attention is real but small.** About one shared discovery per 250 sated steps, carried by timing, not amount.

**Expressible in one running state:**
- "we made that", credited when the thing exists, and only for what he did;
- a broken joint project, with how much was lost and who stopped (a readout);
- "re-opening has brought him back before" against "he has gone" (r_re);
- looking where he looks because his looking has meant something, and trusting a performer's looks less (g₁ 0.33 against 3.6);
- "what I could have done alone", pooled from her life and reported with its uncertainty;
- delight at satiety as shared discovery about the world, the same with the depressed man.

**Still not expressible:**
- joint commitment proper ("I stay because you count on me"), taking leave, and "you owe me" when he leaves. These are L27 quantities, or need a normative state this mind does not have;
- protest at his breaking off (AQ3's protest is not joined);
- delight in his delight;
- a remembered made thing ("the one we built last spring"): no episodic store of finished objects;
- her own ruptures and repairs;
- a "we" of three.

**Ablation predictions:**

| remove | predicted |
|---|---|
| credit at completion (credit per part, AQ1) | the farmer's credit lever returns toward AQ1's; the replay gets small credit (shown in the AQ1 arm: 0.01) |
| pooling of s | always-answering men are under-credited ×4 (AQ1's flaw; shown in direction by FIX_s_man errors) |
| learned r_re | a vigil at the silent man (shown: 42.5 against 0.75) |
| learned gaze trust | the gaze-farmer's co-attention doubles (shown: 0.19 against 0.10) |
| the look acts | no sated shared delight beyond AQ1's (predicted: co-attention 0) |
| valuing his laughs (LAUGH) | +0.62 credit per 100 to the farmer, 23/24 (shown) |
