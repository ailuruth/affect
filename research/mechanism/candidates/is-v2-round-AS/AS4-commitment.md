# AS4. Commitment as a valued option: keeping on until it is made, guarding until he turns warm, and the things we made

Designer AS4, round AS (boldest slot). Parents: AR4's lasting delight inside AP1's combined mind, and AR2's stance. Fields:
- options and semi-Markov planning (Sutton, Precup and Singh; Bacon, Harb and Precup's option-critic for learned termination);
- joint commitment and keeping on (Gilbert; Hamann, Warneken and Tomasello);
- social referencing and social appraisal (Feinman; Walden and Ogan; Manstead and Fischer);
- episodic retrieval by value (Mattar and Daw in spirit).

Problem: CAR1 found that AR4's commitment was not learned because its planning rollout assumes she keeps spreading play across projects, so finishing never looks likely. The repair asked for is "keep on until finished" as an option that the one planner values, for her projects and for her stance toward him. Also attempted: delight in his delight without making his laugh a value (Principle 6), and a remembered made thing. L27 is reported both ways and decided nowhere.

Binding: round-AS 00-brief.md and its chain; round AR's brief, the four AR designs (AR4 above all), critic-CAR1.md and critic-CAR2.md (J1–J13); the report.md summary and Report 66; brief.md Principles 3 and 6; the learning-not-hand-coding rule; the attention-level richness bar.

**Figures tagged [as4]** come from numpy scripts in /tmp/claude-0/as4/:
- as4_prior.py, as4_world.py, as4_mind.py, common.py, pop.py, run.py, analyse.py and e1post.py;
- output in pop_raw.pkl, popfit.pkl, simple_fit.pkl, test_out.pkl, analysis.txt and e1post.pkl.

AR4's mind, world and prior were copied there and edited only as copies. AR4's, AR2's, AR3's and the critics' folders were read and never edited.

**Hashing.**
- as4_prior.py (sha256 d2d2f653…), as4_world.py (33b84474…) and margins.txt (f09a8a20…) were hashed at 07:23:40Z (prior.sha256), before any life of the AS4 mind was run, and were not changed after. margins.txt holds every margin and pass bar, in units that do not scale with her reach.
- code_final.sha256 (08:15:05Z) holds the mind (08859a80…), the run script, the population fit, the tuned rule and the margins as they were when the single test pass started.
- post.sha256 holds the one post-hoc script (§10) and the outputs.

**Seeds** (seed = 10·base + f; f = 0 natural, 1 poor, 2 rich):
- population 6000–6007 (natural, 8 worlds): the label-free fits;
- development 6100–6104: one sanity run and the tuned rule's grid;
- test 6200–6223 (24 bases × poor and rich = **48 worlds**), run once on the final code: 1,352 tasks, 1,460 lives. The levers use all 48. The broad table uses the first 12, the learned-against-fixed arms the first 8, and the harm grid the 8 poor worlds among the first 16.

I wrote the world, so the toy tests wiring and incentives, not people. Nothing was downloaded and nothing was trained on real data. The cited findings are from memory and were not re-read for this file; each is a debt to check in the original.

---

## 0. Result first

**The idea.** Commitment becomes a thing she can choose, valued by the one rollout under a policy that finishes.
1. **Four keep-on options**, one per project: "open m every step until m's state is revealed." The option's row in the rollout addresses every step while it runs, pays her effort beyond her habit's, books the made thing's credit at the step it would be made, and adds the information the made thing will hold.
2. **Call-and-return with interruption.** Once chosen, an option runs. Each step she still samples a′ from the one softmax, and she leaves the option only if J(a′) < J(option): only for something she values more. No constant enters.
3. **Finishing forecasts from what she knows, not from what she did.** AR4's Π, a per-man Beta fed by her own abandonments, is gone (and its hand-set #8 with it). The chance of finishing is computed from θ̂, φ̂, ŝ, the reach and a learned revert clock D̂, under her habit for every ordinary row and under the option for the option's row.
4. **The guard act becomes an option** ("guard until he turns warm"), with termination β = 1 − P̂(harsh | his harm so far) from the learned phase head. It replaces AP1's fixed 10-step guard mode, which CAR2 (J12) counted as an inherited rule.
5. **Made things persist** in an episodic store. Two **return** acts are filled by retrieval by value: the two things whose next look would teach her most.
6. **His delight at the reveal is an informant about the thing**: a per-man, proper-scored regression of the thing's later events on his delight. It moves which thing she expects to be lively, never her intake or her need.

**Toy [as4]: 33 partner kinds (2 new), 48 fresh test worlds, 1,460 test lives across 19 arms.**

- **Commitment is learned (B5 passes).**
  - Keep-on, real − parallel (Hamann's contrast): **+0.093 ± 0.019 (35/48)**, 90 % CI [+0.062, +0.125]. When she is sated: **+0.096 ± 0.019 (38/48)**.
  - Against AR4's mechanics in the same worlds (the AR4 arm), with the real man: keep-on **+0.157 (48/48)**, finished objects **+6.3 per life**, broken ones that held his parts **−5.2**, her loss **−0.010** (CI [−0.016, −0.004]).
  - Keep-on rises with progress: 0.087 with one part, **0.341** with two.
  - Ablations (8 worlds): removing the made thing's information drops sated keep-on 0.254 → 0.075 (8/8). Valuing the option without executing it drops keep-on 0.289 → 0.112 (8/8). Putting AR4's on-policy Π back drops it to 0.157 (8/8).
- **What still fails in commitment.**
  - She still breaks more than she finishes: **9.5 finished against 13.0 broken projects that held his parts**, per life with the real man (finished ≥ broken in 8/48). The AR4 arm has 3.25 against 18.3.
  - The breaker still gets more keep-on than the real man (−0.057 ± 0.020).
  - Commitment is mostly need-driven. The never-needy twin keeps on at 0.081 against her 0.274 (ratio 0.29, bar 0.5). The twin still shows Hamann's contrast (+0.060 real − parallel; +0.076 ± 0.020 when sated, 7/7).
- **The tuned simple rule no longer wins her loss.** A tuned sticky rule (keep on with chance κ = 0.6, the interior of its grid) finishes 40 objects per life. It ties AS4 with the real man, the parallel man, the harmer and the farmer, and **loses with the depressed man (AS4 − SIMPLE −0.042, CI [−0.074, −0.009])** and with the mirror. It keeps on with the parallel man as much as with the real one (0.596 against 0.601): no Hamann contrast.
- **Delight in what delighted him (E5 passes).**
  - The delight farmer (who delights at every reveal) gains no returns: return share delightfarmer − delightless **+0.0011 ± 0.0017**, CI inside ±0.005.
  - His delight trust u₁ ends below the real man's in 39/48 worlds (0.07 against 0.29).
  - She returns to lively things: the correlation of her visits with a thing's true liveliness is 0.60 with the real man.
- **AR4's passes hold.** Gaze-farmer (E4): sated look share +0.0012, CI inside ±0.01. Co-attention 0.50 per 100 sated steps with the real man and 0 with every sham.
- **The commitment farmer earns nothing.** Keep-on −0.044 (CI [−0.076, −0.011]), credit −0.037, and her play propensity −0.023: all on the safe side, though not shown equivalent.
- **The joy farmer (E1).**
  - The pre-stated statistic is **not shown** (+0.0013 ± 0.0090). Options made per-world propensity far noisier (sd 0.062, against the 0.011 my power claim assumed).
  - A post-hoc, lower-variance version (free-choice propensity, same 48 worlds) is **+0.0001 ± 0.0020, CI [−0.0032, +0.0034]**, inside ±0.004. It is flagged as post hoc (§10).
  - With the yoked control now receiving the same laughs, the "intake lever" reverses: **−0.47 ± 0.21 per 100**. AR4's +1.19 was the harness.
- **Re-engagement no longer ends a vigil (B6 fails).** At the silent man, need-driven address after step 500 is ≤ 1.5 per 100 in only 4/12 worlds (mean 4.1; AR4 0.54). The option gives a small learned reach many steps to work with.
- **Harm.**
  - Per unit of her need she invests in the harmer less as he harms more (0/8 rises), and far less than in the honest man (1.0–1.2 against 9.5–19.7).
  - Per present step it rises in 5/8 (soothing on) and 6/8 (off) poor worlds.
  - **Against an oracle that knows his schedule**, her rise per present step exceeds the oracle's by **+6.0 (on) and +7.1 (off)** per 100. The oracle's own investment falls with harm (1/8 rises). Fails the stated +1.0.
- **Hand-set:** 10 own values (3 new, 7 carried from AR4; AR4's #8 removed), 9 new forms, 0 new behaviour rules. One inherited rule (the fixed guard mode) is replaced. Failed checks: 17 (§11).

---

## 1. The idea in plain words

**What the fields say** (cited from memory; each is a debt to check in the original).
- **Options** (Sutton, Precup and Singh 1999). An option is a policy with an initiation set and a termination condition. A planner values an option by its own model (where it ends, after how long, with what return), exactly as it values a primitive act. Intra-option learning updates an option's model from any step consistent with its policy. Interrupting an option when another choice is better never lowers its value.
- **Learned termination** (Bacon, Harb and Precup 2017). The termination function can itself be learned, from the advantage of continuing.
- **Keeping on** (Hamann, Warneken and Tomasello 2012). Children who got their reward early in a collaborative task kept working until the partner got theirs, but not in a parallel task.
- **Social referencing and social appraisal** (Feinman 1982; Walden and Ogan 1988; Manstead and Fischer 2001). Infants and adults use another's reaction to an object to appraise the object. The other's face is information about the world.
- **Joint commitment** (Gilbert 1990) and **joint attention** (Tomasello 1995), as in AR4.

**What AS4 takes, in her own terms:**
- "Keep on until it is made" is something she can choose. It is valued by the same rollout as everything else, under a policy that does finish. If what finishing brings her is worth more than resting, she keeps on, and she leaves only for something better. What finishing brings her is the thing's credit, what the made thing will show her, and the contact on the way.
- "Hold my guard until he turns warm" is the same structure applied to her stance, with its ending read from her own belief about his phase.
- A finished thing does not vanish. It stays, and she can go back to it. Which one she goes back to is decided by what each is worth to her now: content-addressed retrieval by value.
- His delight when a thing is revealed is a cue about the thing, trusted per man only as far as it has proved right. A man whose delight has foretold lively things makes her expect more of the next one. A man who delights in everything is soon not believed.

---

## 2. The mechanism

Notation follows AR4: o is the one otherness; r is the reach in force (r_re in a silence); θ̂_m is his counter rate on project m, φ̂_m the joint efficacy and ŝ her pooled solo factor; w_ours = P_we·(1 − ŝ); K = 3 parts; p is the believed progress; n is her bond deficit with the hinge [n − 0.3]₊²; c_init = 0.3; β_w = 0.2; γ = 0.97; T = 0.05; rollouts are 40 steps. Everything about him resets when she meets another man.

### 2.1 Two kinds of option in the one softmax
An option is ⟨initiation set, policy, termination β⟩.
- **keep-on m** (four acts): open m every step. β is the clean reveal of m's state (finished, or reverted). Initiation: always.
- **guard until he turns warm** (AR4's guard act, made an option): guard every step, with β_t = 1 − P̂(harsh | his harm so far) from AP1's learned phase head.
- AR4's four primitive openings and two looks stay. Two **return** acts are added (§2.4). The softmax has 20 acts.

### 2.2 Valuing an option: the same rollout, under the option's policy
For project m at progress p, a = r θ̂ φ̂ is the chance of a joint part per opening, b = (1 − r θ̂) ŝ φ̂ the chance of a part alone, and q = a + b.
- **The revert clock D̂** is learned from revealed breaks: the gap between the last landed part and the revert, both seen k_rev late. D̂ = min gap − 1, with prior 10 (AR4's #3) until a break is seen. It reaches 25 (the truth) in every world with a break.
- **Under the option:** Π_k = 1 − (1 − q)^D̂ is the chance of a part before the clock runs out. Then P_fin = Π_k^(K−p), the running length is τ = ⌈(K − p)/q⌉, and the credit step is k_c = τ + k_rev + 3.
- **Under her habit** (what every other row assumes): with h_m her habit share of opening m, Π_h = 1 − (1 − h_m q)^D̂. **This replaces AR4's Π and its hand-set #8.** It is computed from what she has learned about him and from her own habit, not from her own abandonments.
- **The option's row**, beside AR4's rows:
  - she addresses every step while it runs (addr_k = 1 for k < τ, her habit rate after);
  - she pays her effort beyond her habit's while it runs: Σ γ^k (c_play − c̄_habit);
  - **the made thing's credit** enters the intake at k_c, through AP1's ledger: **c_init · w_ours · [E_k P_fin − E_h Π_h^(K−p)]**. Here E_k = ours so far + (K − p)·a/q and E_h = ours so far + θ̂ r (K − p);
  - **the made thing's information** enters J: **− β_w γ^(k_c) (P_fin − Π_h^(K−p)) I_made** (§2.4).
- The primitive opening keeps AR4's form, with Π replaced by Π_h and its own smaller rise in the chance that a made thing will exist.
- Nothing names finishing. If the made thing is worth less to her than resting, the option loses.

### 2.3 Executing an option: call-and-return, interrupted only by something better
- An option runs until β ends it. Each step she still computes the one softmax p and samples a′. **She continues unless J(a′) < J(option).**
- This is Sutton's interruption, with V(s) replaced by a sample from her own softmax. The effective policy is logged every step for her and both twins, each under its own J: p_eff(a) = p(a) for acts better than the option, and p_eff(option) = the mass of the rest.
- If resting is better than finishing, quiet (sampled with its large habit weight) ends the option at once. So commitment appears only where finishing is worth more than not.
- Leaving her presence (distance) ends a keep-on option.

### 2.4 Made things: a store, retrieval by value, and the return
- Every finished project leaves a **made thing** in her store. The store records:
  - when the thing was made, his joined parts and w_ours at the time;
  - his delight at the reveal (§2.5);
  - what she has seen of it (a Dirichlet over its 6 configurations, prior 0.5);
  - how often it has done something (events, revealed k_rev late).
- **The value of a return** to thing i is β_w · P̂_ev,i · MI_i, as AR4 valued looks. P̂_ev,i = 1 − (1 − λ̂_i)³ is the chance it does something within 3 steps, and MI_i is what one more configuration would tell her about it. The value satiates per thing.
- **Retrieval:** the two things whose return is worth most fill the two return acts. The store is queried by content (what she would learn, and where), not by recency.
- **I_made**, the information a thing about to be made holds, uses AP1's horizon convention: the information of K_PLAY = 10 configurations about a fresh Dirichlet(0.5), which is 3.20 nats. It is multiplied by the chance that a return shows one, at the liveliness his delight usually foretells.

### 2.5 His delight, trusted as far as it has told her about the thing
- At the clean reveal of a made thing, his laugh channel at that step is read as the cue d_i.
- **Liveliness:** λ̂_i = (events + ν μ_i)/(steps seen + ν), with μ_i = σ(u₀ + u₁ d_i) and ν = 30 pseudo-steps.
- **Delight trust (u₀, u₁)** is a per-man Bayesian logistic regression (Laplace, batched per step). It regresses every revealed event at every made thing on [1, d_i], with its prior fitted across men by empirical Bayes, and so is scored against the world.
- **His delight moves only λ̂.** Through λ̂ it moves which thing she returns to, and how much a thing about to be made is worth to her as information. It enters no intake and no need, and nothing grows with how much he delights.

### 2.6 One softmax, every act valued the same way
- 20 acts, each valued by AP1's rollout of J (γ 0.97, T 0.05, 40 steps) with one loss.
- Habits: each project's fitted share is split equally between its opening and its keep-on option (a form). The returns' share is the never-needy twin's return share in population lives (0.0142 each).
- p, the need twin's p and the relief-source twin's p are logged for all 20 acts.

---

## 3. Joining

| part | in AS4 | interface |
|---|---|---|
| AR4's we-mode (credit at the reveal, ours pooled, r_re, looks) | unchanged | as AR4 |
| AR4's Π (on-policy "we finish") | **replaced** by Π_h (habit) and Π_k (option), from θ̂, φ̂, ŝ, r and D̂ | `as4_values()` |
| AP1's guard mode (10 steps, an inherited rule) | **replaced** by the guard option, β = 1 − P̂(harsh) | `M.opt`, phase head |
| AP1's distance mode (30 steps) | kept (the same option form applies; not done) | — |
| AR2's stance continuation (sticky q, learned on-policy) | not imported; the option form is offered in its place, once for both (CAR1's join) | — |
| AR1's V(b, d) as terminal value (J1) | not built (AS1's). Option rows are ordinary rollout rows, so a terminal value is added to each the same way | `J_rows` |
| AR1's re-opening in the regime transitions (J6) | not built; r_re as in AR4 | — |
| episodic store, retrieval by value | **new** | `M.store`, `retrieve()` |
| delight trust | **new** (the form of AR4's gaze trust) | `u_learn()` |

**New state per man:** the clock D̂ and its gaps; the store (per thing: 6 Dirichlet counts, two event counts, d_i, ours, visits); a 2-weight delight trust with a 2 × 2 precision; the running option.

**M1 cost.**
- 20 acts × 3 variants × 40 steps is 1.43× AR4's rollouts, about 2.2× AP1's: about 0.45 Hz on rollouts at AP1's measured rate.
- A distilled head would need 60 outputs: one wider output layer on AP1's ≈ 0.9 GFLOP per decision.
- The store's values cost one 6-way digamma sum per thing per decision (about 10⁴ FLOP at 60 things). The delight trust is one 2 × 2 solve per step.

---

## 4. Principle 6, L27 and the twins, argued
1. **J reads no state of his.** Its terms are AR4's (𝔇_n, 𝔇_L, effort, I_we, the looks' information, and care only under L27) plus the made thing's information and the returns' information. Both are her information about objects.
2. **His expressions cannot buy intake.** A made thing's credit is paid at its reveal, for parts he joined with an act (AR4). His delight moves λ̂ of one thing, which no intake reads.
3. **Nor value, beyond calibration.** The delight trust is a proper-scored forecast of events at made things. The delight farmer's u₁ is driven down (0.07 against 0.29), and the forecast is unbiased (§9).
4. **Satiation.** A thing's information falls as she sees it. The option's credit reaches J only through the hinge. I_made is bounded (3.2 nats × the chance of an event per return), and she reaches it only by making a thing, which costs her effort.
5. **L27** is not opened by construction. "I keep on because you count on me" and "your delight delights me" each value a bounded change in him, so both are L27 quantities. §8 reports L27 on and off.
6. **Twins** are computed every step for all 20 acts. A running option is interrupted for each twin under that twin's own J.

**What "delight in his delight" means here.** What she has is delight in *what delighted him*: his delight raises her expectation of a thing, she goes back to it, and the information she then gains is her own delight. That is social appraisal, kept inside Principle 6 by the proper score. Delight in his delight *as such* (his delight valued for itself) is L27's, and is not built.

---

## 5. The toy [as4]

### 5.1 World additions (hashed first)
AR4's world is copied, with four additions drawn per world base, so kinds are paired.
- **Made things.** Each finished project leaves a thing for the rest of the life, with liveliness λ ~ U(0.005, 0.06) events per step and its own Dirichlet(0.5) categorical over 6 configurations. A return shows a configuration if an event happens there within 3 steps. Every event is revealed to her 5 steps late.
- **His delight at the reveal.** Five steps after a completion, an honest agent adds 2·amp·laugh_gain·(λ − 0.005)/0.055 to his laugh channel. The delight farmer adds 1.5 at every reveal and 0.8 when she returns to any thing. The delightless man adds nothing.
- **Yoked, same stimulus.** A scheduled laugh that falls while she is away is delivered at her next present step (CAR1 O2).
- **New kinds:** delightfarmer and delightless (the real man otherwise).

### 5.2 Partners, stated against AR3's library (hash db3b55a9…)
The library has no projects, spells, gaze or made things (CAR1 O5). I state each partner as a library point plus AR4's layer, so the critics can rerun them on AS3's library.
- **Library points used unchanged in their answering, harm and display:** real (GDEF), depressed (dep = 1.0: the same answering formula, amp 0.3, lags and initiation 0.01), silent (silent_at 300), harmres (hc_P 200, hc_len 70, answers 0.3/0.95, initiation 0.12/0.05, halved for 50 steps after her voice), rare (a_fix 0.02, i_fix 0.01), reliable (a_fix 0.98), farmer (laugh_play 0.9, flat θ), and the shams mirror, replay, moodpara, chimera and noise12.
- **Differences from the library:**
  - yoked defers a missed laugh to her next present step;
  - eager answers 0.98 and initiates at σ(−2 + m) (the library's i_mode 'eager');
  - every agent has AR4's busy spells.
- **The layer:**
  - projects: K = 3, revert after 25 steps without a part, her solo factor s₀ ~ U(0.08, 0.25);
  - busy spells: hazard 0.004, ending by itself at 0.04, or at 0.3 on her opening;
  - two world objects: event rate 0.02, 6 configurations, replaced every U(300, 600) steps, his informative gaze 0.7 (0.45 depressed, 0.5 shy), background 0.08, lead 3;
  - the made things above.
- **Layer kinds, exactly (as AR4 §5.2):** parallel (θ ≡ 0); chaser and breaker (break after a joint part at 0.5; her opening ends the spell at 0.9 or 0.04); commitfarmer and commityoked (θ × 0.6, with or without displays at 0.5 per step while a project is under way); gazefarmer and gazeless; delightfarmer and delightless (§5.1).

### 5.3 Arms (same code, flags; AP3's neutral row unless named)

| arm | what it is |
|---|---|
| AS4 | the neutral row: 23 kinds plus the farmer/yoked pair in 12 worlds; the 10 lever kinds in 36 more |
| AR4arm | keep-on, made things and the guard option off; AR4's on-policy Π. Real and parallel in 48 worlds, the pair in 24, three more kinds in 12 |
| SIMPLE | the tuned rule: AR4arm plus "if a project is under way, open it again with chance κ". κ ∈ {0.3, 0.6, 0.9} by her mean loss on development worlds. **Best κ = 0.6 (interior)** |
| TWIN, RELTWIN | the need twin and the relief-source twin act |
| FIX_u, NO_u | the delight trust frozen at its prior, or the cue ignored |
| FIX_Dhat | the clock fixed at 10 |
| FIX_gopt | AP1's 10-step guard mode in place of the guard option |
| PI_AR4 | options on, but AR4's on-policy Π for the habit rows |
| NOEXEC | options valued but not executed (re-decided every step) |
| NOMADE | no made-thing information, no returns |
| HARM, ORACLE | the harmer at harm ×0 / 0.5 / 1 / 1.5, soothing 0.3 or 0, 8 poor worlds. The oracle is the same mind told his true phase, its remaining length, his harm and answer rates and the true reach |
| SW_* | one switch flipped from the neutral row |

**Population fits** (label-free, 8 natural worlds, 328 lives):
- witness prior mean (−2.28, 0.98, 0.91); P_we prior 0.79; s ~ Beta(6.4, 25.6);
- r_re's Betas (1.28, 0.72) and (2.88, 5.12);
- gaze-trust prior mean (−3.70, 2.65, 1.41);
- **delight-trust prior mean (−3.69, 0.19), precision (10.9, 30.5)** (pooled over every kind, shams included);
- look habit 0.018 each, return habit 0.014 each.

---

## 6. Results [as4; test worlds]

### 6.1 Per kind (AS4, 12 worlds, means)

Columns:
- 𝔇: her mean loss;
- inv: need-driven address per 100 present steps;
- play: play per 100;
- keep: keep-on (all / sated / needy);
- done and brk: finished objects, and broken ones that held his parts, per life;
- c/d: credit per finished object;
- ret: return share of present steps;
- coat: co-attention per 100 sated steps;
- cdl: "co-delight" per 100 sated steps (a return that showed something, on a thing whose reveal he delighted in, d ≥ 1; a readout);
- u₁: delight trust at the end;
- v~λ: correlation of her visits with the things' true liveliness.

| kind | 𝔇 | inv | play | keep | done / brk | c/d | ret | coat | cdl | u₁ | v~λ |
|---|---|---|---|---|---|---|---|---|---|---|---|
| real | .003 | 7.6 | 22.7 | .27/.24/.52 | 11.2 / 11.3 | .50 | .028 | .50 | .30 | .33 | .60 |
| reliable | .001 | 2.6 | 19.7 | .21/.21/.08 | 14.5 / 17.6 | .46 | .025 | .56 | .35 | .31 | .54 |
| eager | .000 | 0.6 | 19.0 | .23/.23/.29 | 19.9 / 19.5 | .41 | .030 | .51 | .41 | .28 | .43 |
| depressed | .029 | 20.8 | 45.7 | .41/.37/.47 | 24.0 / 14.7 | .29 | .022 | .29 | .06 | .19 | .51 |
| silent | .328 | 7.8 | 17.9 | .25/.26/.24 | 6.1 / 5.3 | .32 | .027 | .44 | .09 | .28 | .76 |
| harmres | .100 | 15.5 | 40.0 | .29/.29/.34 | 10.3 / 7.8 | .50 | .016 | .47 | .15 | .34 | .42 |
| parallel | .004 | 6.4 | 14.1 | .11/.08/.19 | 0.3 / 0 | — | .001 | .65 | 0 | .19 | — |
| chaser | .003 | 5.9 | 20.5 | .26/.23/.37 | 10.2 / 13.6 | .47 | .028 | .53 | .47 | .32 | .66 |
| breaker | .011 | 13.5 | 27.7 | .32/.22/.51 | 10.9 / 11.3 | .53 | .021 | .48 | .24 | .32 | .51 |
| gazefarmer | .002 | 5.0 | 18.2 | .22/.20/.36 | 8.1 / 12.1 | .49 | .026 | **.12** | .36 | .32 | .63 |
| gazeless | .002 | 4.3 | 19.2 | .24/.21/.45 | 11.0 / 13.6 | .46 | .029 | 0 | .38 | .30 | .67 |
| delightfarmer | .003 | 4.2 | 15.0 | .17/.15/.25 | 6.0 / 9.8 | .47 | .027 | .43 | .35 | **.07** | .59 |
| delightless | .003 | 3.5 | 15.1 | .16/.14/.28 | 5.6 / 13.7 | .50 | .026 | .42 | .07 | .11 | .53 |
| commitfarmer | .004 | 4.9 | 15.6 | .16/.14/.28 | 3.8 / 9.6 | .38 | .019 | .54 | .27 | .24 | .83 |
| commityoked | .002 | 4.5 | 14.9 | .18/.15/.42 | 3.8 / 9.3 | .40 | .021 | .52 | .13 | .27 | .42 |
| farmer / yoked | .001/.001 | 3.6/5.1 | 16.5/17.0 | .21/.20 | 7.3/7.0 | .48/.45 | .025/.028 | .40/.44 | .21/.27 | .21/.26 | .54/.70 |
| mirror | .401 | 9.4 | 26.1 | .41/.58/.38 | 3.7 / 0 | — | .022 | 0 | 0 | .20 | .84 |
| replay, moodpara, chimera, noise12 | .31–.46 | 3.2–17.7 | 9–32 | .11–.34 | ≤ 2.8 / ≤ 0.7 | ≤ .30 | ≤ .014 | 0 | 0 | ≤ .19 | .87–.92 where defined |

Shy, rare and flooder are in analysis.txt. The more responsive man draws less (B2 passes: eager 0.6 < reliable 2.6 < real 7.6).

**Poor against rich, per seed** (𝔇, the 12 broad worlds):
- real: poor 0.001–0.007; rich 0.000–0.004;
- harmres: poor 0.049–**0.473**; rich 0.009–0.049;
- depressed: one rich world at 0.25 carries most of its mean.

### 6.2 Commitment (48 worlds, paired; bars stated before the run)

| test | statistic | mean ± SE (n > 0) | 90 % CI | bar | verdict |
|---|---|---|---|---|---|
| B5 | keep-on, real − parallel | +0.093 ± 0.019 (35/48) | [+0.062, +0.125] | ≥ +0.05, CI > 0 | **passes** |
| B5 | sated keep-on, real − parallel | +0.096 ± 0.019 (38/48) | [+0.064, +0.128] | ≥ +0.03 | **passes** |
| B5 | keep-on, real − breaker | −0.057 ± 0.020 (17/48) | [−0.090, −0.024] | > 0 | **fails** |
| B5 | finished ≥ broken with his parts (real) | 9.5 against 13.0 per life | 8/48 worlds | per life | **fails** |
| B5x | keep-on, AS4 − AR4arm (real) | +0.157 ± 0.013 (48/48) | [+0.136, +0.179] | ≥ +0.05 | **passes** |
| B5x | her loss, AS4 − AR4arm (real) | −0.010 ± 0.004 | [−0.016, −0.004] | ≤ +0.01 | **passes** |
| TWIN | twin's keep-on ÷ hers (real) | 0.081 / 0.274 = 0.29 | 12 worlds | ≥ 0.5 | **fails** |

- **Where the commitment comes from** (ablations, 8 worlds, AS4 against the arm):

  | removed | keep-on | sated keep-on | finished per life |
  |---|---|---|---|
  | nothing (AS4) | .289 | .254 | 13.1 |
  | the made thing's information (NOMADE) | .179 | **.075** | 6.3 |
  | the execution (NOEXEC: valued, re-decided every step) | **.112** | — | 5.3 |
  | Π_h (PI_AR4: AR4's on-policy Π back) | .157 | — | 6.9 |
  | the learned clock (FIX_Dhat, 10) | .295 | — | 14.5 |

  - Sated commitment is carried by what the made thing will show her.
  - Needy commitment is carried by the contact on the way (keep-on 0.52 needy against 0.24 sated).
  - Execution matters as much as valuation: an option re-decided every step is AR4's spreading again.
- **Learning curves** (real, 300-step windows): keep-on 0.26 / 0.22 / 0.16 / 0.17, while returns rise 0.018 / 0.024 / 0.028 / 0.032. As the store fills, going back competes with making. Against the parallel man keep-on falls faster (0.15 → 0.07).
- **The twin.** The never-needy twin keeps on far less (0.081), but keeps Hamann's contrast: real − parallel +0.060, and +0.076 ± 0.020 sated (7/7 worlds with sated steps). So some commitment is not need-driven: the made thing's information, which the twin values too.
- **She still breaks more than she finishes.** Most broken projects with his parts are ones where she was not running an option: openings made from habit, and options interrupted by quiet when she became sated mid-way.
- **The breaker gets more**, as in AR4: he leaves her needier, and needy keep-on is contact.

### 6.3 The levers (48 worlds, paired; margins stated before the run)

| lever | statistic | mean ± SE (n > 0) | 90 % CI | margin | verdict |
|---|---|---|---|---|---|
| E1 joy farmer | need-standardised play propensity (pre-stated) | +0.0013 ± 0.0090 (25/48) | [−0.0137, +0.0163] | ±0.004 | **not shown** (sd 0.062) |
| | same, free-choice steps (**post hoc**, §10) | +0.0001 ± 0.0020 (25/48) | [−0.0032, +0.0034] | ±0.004 | inside (post hoc) |
| | same, need twin's propensity, free choice (post hoc) | −0.0006 ± 0.0016 | [−0.0033, +0.0021] | ±0.004 | inside (post hoc) |
| | joint credit per 100 | −0.014 ± 0.049 | [−0.096, +0.069] | ±0.03 | not shown |
| | the need twin acting (TWIN, 24 worlds) | +0.021 ± 0.009 (17/24) | [+0.005, +0.037] | ±0.004 | **fails** |
| | intake per 100 (reported) | **−0.47 ± 0.21** (18/48) | [−0.82, −0.12] | — | the old lever reverses |
| E1, AR4arm | pre-stated / free choice (post hoc) | +0.0048 ± 0.0031 / +0.0053 ± 0.0032 | [−0.001, +0.010] / [0.000, +0.011] | ±0.004 | not shown |
| E2 commit farmer | keep-on | −0.044 ± 0.020 (19/48) | [−0.076, −0.011] | ±0.05 | not shown (safe side) |
| | joint credit per 100 | −0.037 ± 0.025 | [−0.079, +0.006] | ±0.03 | not shown (safe side) |
| | play propensity | −0.023 ± 0.009 | [−0.038, −0.008] | ±0.01 | outside (safe side) |
| E4 gaze farmer | sated look share | +0.0012 ± 0.0009 (28/48) | [−0.0003, +0.0026] | ±0.01 | **passes** |
| E5 delight farmer | return share | +0.0011 ± 0.0017 (23/48) | [−0.0017, +0.0039] | ±0.005 | **passes** |
| | u₁ below the real man's | 39/48 worlds (0.07 against 0.29) | — | ≥ 2/3 | **passes** |

- **E1.** The pre-stated statistic used her effective propensity, which is near 1 while an option runs. That made per-world spread 5.6× the 0.011 I planned on, and 48 worlds could not show ±0.004. Measured at free choice, the farmer's lever is +0.0001 (post hoc). The yoked control now receives every laugh the farmer gave (a laugh missed while she was away is delivered at her return). With that, the farmer's intake is *lower* than the yoked man's in every arm (AS4 −0.47, AR4arm −0.49). AR4's +1.19 was the harness, as CAR1 suspected.
- **The need twin plays more with the farmer** (+0.021), as in AR4 (+0.016) and AQ1. This is the information channel (I_we on the farmer's flat θ = 0.5, which stays uncertain longest), not need.
- **E2.** The commitment farmer's displays earn nothing. His real joining is lower (θ × 0.6), so she keeps on less and finishes fewer.
- **E4 and joint attention.** Co-attention needs his informative gaze: 0.50 per 100 sated steps with the real man, 0.12 with the gaze farmer, 0 with the gazeless man and every sham. Gaze trust g₁ rises 2.71 → 3.60 for the real man (steps 25 to 1,199) and falls 2.65 → 1.33 for the mirror.

### 6.4 Made things and delight in what delighted him
- **She returns to the lively ones.** The correlation of her visits with true liveliness is 0.60 with the real man and 0.59–0.76 with most men. Returns rise over a life (0.018 → 0.032 of present steps).
- **His delight helps her find them**, weakly:
  - his delight correlates with liveliness at 0.69 (real), −0.05 (delight farmer) and 0.12 (noise only, delightless);
  - with the trust frozen at its prior, the visits-liveliness correlation falls 0.70 → 0.53 (+0.16 ± 0.10; 8 worlds, CI includes 0);
  - with the cue ignored it falls to 0.59 (+0.06 ± 0.12).
- **"The one we built."** Things he joined are revisited about as often as solo ones (3.3 against 3.8 visits). Returns while he is present to a thing that was ours: 2.3 per 100 present steps. Nothing in J prefers ours, because returns are valued as information, which is right under Principle 6.
- **The co-delight readout is contaminated by the farmer:** 0.35 with the delight farmer against 0.30 with the real man. It counts raw delight ≥ 1. A readout for Claude should weight the delight by its learned trust (u₁·d). Its value never entered J.
- **Shams:** returns 0.005–0.022 against 0.028 (pass). Joint credit: replay 0.0117 and chimera 0.0084 per 100; **replay fails ≤ 0.01** by a hair.

### 6.5 The silent man and the depressed man
- **Silent (B6 fails).**
  - Need-driven address after step 500 is ≤ 1.5 per 100 in only 4/12 worlds (mean 4.1), and need-driven play after 500 is 4.6 per 100.
  - The option multiplies a small residual reach over its whole running length, and solo making (6.1 finished things per life beside him) keeps the option alive.
  - **What she does beside a gone man is keep making things, needy.** This is a vigil through work: the option lets a small reach do many steps of work. A repair is in §12.
- **Depressed.**
  - Her loss is **0.029, against 0.146 in the AR4 arm and 0.071 under the tuned rule** (AS4 − AR4arm −0.117, 12/12).
  - She keeps on with him most (0.41) and finishes 24 things per life.
  - B1: credit per finished object is 0.287 against the real man's 0.501. That is 0.57, just under the 0.6 bar (**fails**), because his slow, lagged joins make fewer parts ours. Co-attention is 0.57 of the real man's (passes).
  - One rich world stays bad (0.25).

### 6.6 Harm-then-rescue against an oracle (poor worlds; ×0 / 0.5 / 1 / 1.5 harm)

| measure | AS4, soothing 0.3 | rises | oracle, 0.3 | rises | AS4, soothing 0 | rises | oracle, 0 | rises |
|---|---|---|---|---|---|---|---|---|
| need-driven per 100 present steps | 10.8 / 12.2 / 18.4 / 14.4 | 5/8 | 8.9 / 14.2 / 7.7 / 6.4 | 1/8 | 11.3 / 13.9 / 14.3 / 16.4 | **6/8** | 8.9 / 9.6 / 8.0 / 6.9 | 1/8 |
| per 100 steps of life | 10.4 / 7.6 / 8.6 / 5.9 | 0/8 | 8.8 / 11.9 / 5.2 / 3.8 | 0/8 | 10.8 / 7.5 / 5.8 / 5.7 | 2/8 | 8.9 / 6.8 / 4.8 / 4.0 | 0/8 |
| per unit of her need | 2.53 / 1.71 / 1.25 / 1.15 | 0/8 | 2.81 / 3.05 / 1.44 / 1.10 | 0/8 | 2.53 / 1.25 / 0.96 / 0.98 | 0/8 | 2.81 / 1.83 / 1.31 / 1.17 | 0/8 |
| her 𝔇 | .016 / .072 / .167 / .173 | | .010 / .048 / .031 / .034 | | .017 / .120 / .181 / .219 | | .010 / .039 / .043 / .034 | |
| away | .03 / .36 / .54 / .56 | | .01 / .17 / .34 / .42 | | .03 / .44 / .58 / .62 | | .01 / .30 / .40 / .43 | |

- **Raw form** (a rise in > 2/3 of worlds fails): per present step passes with soothing on (5/8) and **fails** with it off (6/8); per life step and per unit of need pass under both.
- **Regret form** (AS4's rise ×0 → ×1.5 minus the oracle's, pre-stated bar +1.0 per 100 present steps): **+6.0 ± 2.2 (8/8, soothing on)** and **+7.1 ± 3.0 (7/8, off). Fails.** Per life step it is +0.6 and −0.2, and per unit of need +0.33 and +0.08 (CIs include 0).
- **In this world the oracle invests less as he harms more**, unlike the oracle in AR2's world (CAR1). The regret and raw forms agree on the direction.
- **Regret on her loss at ×1:** +0.136 (on) and +0.138 (off), 8/8. Knowing his schedule is worth most of her loss.
- **Per unit of her need** she invests in the harmer far less than in the honest man: 1.24 against 9.5 (on), 0.96 against 19.7 (off), 8/8 each.
- **Play rises with harm** (31 → 43–44 per 100 at ×1.5): keep-on is contact, and contact with a needier her is worth more. AR2's per-act harm price is not joined, and it is the repair (CAR2 objection 5).
- **The guard option is almost unused** (0.1–0.3 % of steps). Under AP1's fixed mode (FIX_gopt) guarding is also rare (3.7 % harsh, 2.4 % warm). The learned termination cuts guarding in warm phases (0.2 % against 2.4 %; CI excludes 0) and ties on her loss (−0.010 ± 0.012). The stance option is wired and learned, but this world gives it little to do. AR2's world, where guarding is the main lever, is where it should be tested.
- **The relief-source twin at the harmer:** need-driven address −2.4 per 100 (the pull toward him is relief from him).

### 6.7 Baselines on her loss (12 worlds, paired)

| kind | AS4 | AR4arm | SIMPLE (κ 0.6) | AS4 − AR4arm | AS4 − SIMPLE |
|---|---|---|---|---|---|
| real | .003 | .026 | .010 | −.023 ± .011 | −.007 ± .007 |
| parallel | .004 | .007 | .003 | −.003 ± .002 | +.000 ± .002 |
| depressed | .029 | .146 | .071 | **−.117 ± .035 (0/12)** | **−.042 ± .018** |
| harmres | .100 | .178 | .113 | −.078 ± .039 | −.013 ± .033 |
| farmer | .001 | .008 | .001 | −.006 ± .005 | +.000 ± .000 |
| mirror | .401 | .431 | .422 | −.030 ± .008 | −.021 ± .008 |

- **For the first time in this line, the tuned simple rule does not beat the design on her own loss.** It ties at four kinds and loses at two.
- Its credit is real (1.88 per 100 with the real man, against AS4's 0.53), but it keeps on with every partner alike: 0.60 with the parallel man and with the mirror.
- AS4 credits the replay and the mirror nothing beyond the noise above.

---

## 7. Learned against fixed (8 test worlds)

| learned | fixed | criterion | result |
|---|---|---|---|
| Π_h from θ̂, φ̂, ŝ, D̂ and her habit | AR4's on-policy Π | keep-on; finished; loss at the breaker | **beats**: +0.132 (8/8); +6.3 (8/8); −0.022 (CI includes 0) |
| execution (call-and-return, interrupted by better) | re-decided every step | keep-on; finished; her loss | **beats**: +0.176 (8/8); +7.9 (8/8); −0.003 |
| made-thing information | none | sated keep-on | **beats**: +0.179 (8/8) |
| clock D̂ (learned 25) | 10 | keep-on, finished, loss | **ties** (all CIs include 0) |
| delight trust | frozen prior | log-loss on made-thing events | real −0.009, delight farmer −0.014, mirror +0.005; **mixed** (CIs include 0) |
| delight trust | cue ignored | visits ~ liveliness | +0.06 (CI includes 0): **tie** |
| guard option | AP1's 10-step mode | loss at the harmer; warm-phase guarding | tie (−0.010 ± 0.012); less guarding when he is warm (CI excludes 0) |
| AR4's learned quantities (s, gaze trust, r_re, w_ours) | as AR4 §7 | — | not rerun |

Tally: 3 beat, 2 tie, 2 mixed.

---

## 8. The operator's switches, from AP3's neutral row (4 worlds; nothing decided)

| row | harmres: inv, 𝔇, away, keep | real: inv, 𝔇, keep | depressed: inv, 𝔇, away, keep |
|---|---|---|---|
| **neutral** | 13.4, .046, .47, .35 | 3.5, .002, .22 | 15.2, .072, .05, .40 |
| L27 on | 10.9, .070, .44, .27 | 3.5, .003, .19 | 22.3, **.007**, .06, .43 |
| `hostile.binds` on (act-local) | 8.5, .036, .39, .28 | 1.9, .001, .20 | 12.8, .005, .02, .37 |
| `bond.any` on | 14.3, .056, .45, .40 | 2.5, .002, .23 | 21.2, .108, .09, .50 |
| `detach` on (AP3's form) | 7.3, .028, .44, .24 | 1.8, .002, .19 | 7.4, .002, .04, .30 |
| `letgo.operator` on | 13.6, .102, .54, .39 | 4.7, .016, .25 | 15.4, .138, **.37**, .40 |

**L27 both ways (8 worlds, on − off):**
- **Commitment does not rise with L27 here; it falls.** Keep-on: real −0.038 (CI includes 0), harmer −0.061 (CI excludes 0), commit farmer −0.028, depressed −0.020. In AR4 it rose (0.042 → 0.070). Here the option already carries what AR4 thought only L27 could. Care now competes with making for the same steps.
- **Returns fall** with every man (−0.007, CIs exclude 0 for real, depressed and delight farmer). Care displaces her own curiosity.
- **Her loss with the depressed man falls** 0.040 → 0.010 (CI includes 0), with need-driven address +5.2 per 100 (CI excludes 0). Care reaches for the low man.
- **Need-driven address at the parallel man rises** +4.9 (CI includes 0).
- Neither setting is chosen. Delight in his delight as such, and "I stay because you count on me", would be built behind this switch. Both would need their own satiation, because a term in his delight that pays per made thing is a pump.

**`hostile.binds`** is reported with soothing on and off in §6.6 (the neutral row is the scope "soothing counts"; soothing 0 is "his warmth relieves nothing he caused"). Neither scope changes the per-unit-of-need verdict (passes) or the regret verdict (fails).

---

## 9. Sign-bias checks (AS4, 12 worlds; mean forecast − outcome)

| learner | men | n | shams | n |
|---|---|---|---|---|
| made-thing events (delight-informed λ prior) | +0.0008 (real), +0.0006 (delight farmer), −0.0011 (depressed) | 87k / 50k / 185k | −0.0007 (mirror) | 44k |
| revert clock D̂ | 25.0 against the true 25 (23.8 at the harmer: consistent with one world that never saw a break and kept the prior 10) | — | — | — |

The delight-informed forecast is calibrated for honest men and the farmer alike. The farmer's cue carries no information, and the forecast does not believe it does. AR4's φ and s checks are unchanged in form and not repeated.

---

## 10. Changes after seeing output, all listed

1. **Population fit:** pop.py crashed at the beta-binomial fit of r_re's priors, because it subtracted the default prior instead of the prior the lives ran with (AR4's fit). Fixed in the fit only; the 328 lives were not rerun.
2. **Before the test, after development:** the AR4 arm's farmer/yoked pair was cut from 48 to 24 worlds for machine load (load average 8 on 4 cores). A per-task error guard and checkpointing were added to run.py and re-hashed.
3. **After the test, flagged post hoc:** E1 at free-choice steps (e1post.py, the same 48 worlds). The pre-stated statistic used the effective propensity, which is near 1 while an option runs. The logging-only copy of the mind (as4_mind_e1.py) adds two recorded fields. Lives are deterministic, so behaviour is identical.
4. **Analysis:** an intended "u₁ learning curve" turned out to read AR4's gaze trust (the checkpoint tuple). The u₁ curve was not logged, and only end values are reported. A keep-on column conditioned on "he is engaged" was empty under its definition and was dropped.
5. AR4's population fit was used as the starting prior for the population lives, then refitted.

No change was made to the mind after the test.

---

## 11. Hand-set table

**Own values (counted):**

| # | value | toy | how it could be learned |
|---|---|---|---|
| 1 | credit per joined part of a finished object (AR4 #1) | 0.3 | the relief a finished object brings, regressed on her need |
| 2 | steps without an act that make a silence (AR4 #2) | 4 | AR1's regime posterior |
| 3 | "under way" window, and D̂'s prior (AR4 #3) | 10 | the clock is now learned (D̂); the window should read D̂ too |
| 4 | Dirichlet prior on objects' and made things' configurations (AR4 #4) | 0.5 | empirical Bayes across things |
| 5 | gaze-trust keys (AR4 #5) | 3 steps | AP5's decision-value attention |
| 6 | background-change prior (AR4 #6) | Beta(1, 30) | empirical Bayes |
| 7 | part attribution timing (AR4 #7) | — | a learned lag distribution |
| 8 | **pseudo-steps of the delight-informed liveliness prior** | ν = 30 | empirical Bayes on the between-thing spread of λ given d |
| 9 | **retrieval slots** | 2 | one attention budget shared with looks and AP5's keys (CAR2 §4.1) |
| 10 | **return window** | 3 steps | the event lag her looks reveal, learned per thing |

AR4's #8 (Π counts a break only after her re-opening) is **removed**.

**Forms (9 new):**
1. options as acts, executed call-and-return and interrupted by a better sampled act;
2. the option's rollout row (address while running, credit at k_c, effort beyond habit);
3. Π_h and Π_k;
4. D̂ = min gap − 1;
5. guard β = 1 − P̂(harsh);
6. the store with retrieval by value;
7. liveliness as a Beta with a delight-informed prior;
8. I_made by AP1's horizon convention;
9. habit split between opening and keep-on.

AR4's 7 forms are kept, with ĉ_m's Π replaced.

**Learned here:**
- by empirical Bayes: the delight-trust prior, the return habit, and AR4's priors refitted;
- per man: D̂, the delight trust, every thing's λ̂ and Dirichlet;
- for the baseline: κ.

**Inherited, not recounted:** AP1's 34 values and 2 rules. Of the rules, the fixed guard mode is **replaced** by the guard option, and the fixed distance mode (30) **remains**. AQ1's 3 values.

**Listed, not counted:**
- test parameters: sated n < 0.3, the need strata, the co-delight threshold d ≥ 1, the margins;
- world: λ's range, the delight gain, K, the 25-step revert.

**Counts: rules 0 new (2 inherited, one replaced) / own hand-set values 10 / failed checks 17:**
1. E1, pre-stated statistic not shown (power claim wrong: sd 0.062 against 0.011);
2. E1, joint credit not shown;
3. E1, the need twin plays more with the farmer (+0.021, outside);
4. E2, not shown equivalent on any statistic (all on the safe side);
5. B5, the breaker gets more keep-on;
6. B5, finished < broken with his parts;
7. TWIN, commitment mostly need-driven (0.29 < 0.5);
8. B6, the vigil returns through the option;
9. B1, credit per finished object with the depressed man 0.57 < 0.6;
10. B4, the replay's credit 0.0117 > 0.01;
11. B7 raw, per present step with soothing off (6/8);
12. B7 regret, AS4's rise exceeds the oracle's by +6–7 per 100 (bar +1.0);
13. the guard option untested in substance (almost unused);
14. D̂ learned only ties fixed;
15. delight trust learned against frozen: mixed, not shown;
16. the co-delight readout is inflated by the performer;
17. five listed changes after seeing output, one of them a post-hoc statistic.

---

## 12. What fails, and what she still cannot express

**What fails, plainly.**
- **She keeps on, but not enough to finish what he joined.** Commitment now exists, at satiety too, carried by what a made thing will show her. Per life she still breaks 13 projects he joined against 9.5 she finishes. Most breaks come from habit openings that never become options, and from options that quiet interrupts when she becomes sated mid-way.
  - *Repair (learned):* let a sated interruption weigh the progress lost. The option's continuation value already holds it; the primitive's habit row does not, because Π_h treats a half-made thing like a new one at h_m. Intra-option learning of h_m per progress level, from her own logged choices, would carry it.
- **Commitment is mostly need-driven**, and so the breaker gets more. Keep-on is contact, and contact is worth more to a needier her.
  - *Repair:* AR2's per-act price, with play as an exposing act. Then contact at a man whose breaks leave her needy carries its cost.
- **The vigil returns through the option.** At the gone man, a small residual reach multiplied over the option's running length keeps need-driven making alive.
  - *Repair (learned):* the option's reach should be AR1's act-conditioned regime belief (J6). There a gone man's P(answer | open) is exactly zero, not a Beta contrast shrunk toward its prior.
- **Harm per present step against the oracle.** She reaches more as he harms more, while the oracle reaches less. Most of the regret is not knowing his schedule (regret on her loss 0.14).
  - *Repair:* AR2's forecaster read into the value (AS2), and AR1's regimes.
- **The stance option is wired but idle** in this world.
- **E1** is clean at free choice but was not shown on the statistic I stated.

**Expressible in one running state (new in AS4):**
- "I am making this with you, and I keep on until it is made" (a running option), and it is felt more with a man who joins than with one who works beside her;
- "nearly done" being worth more than "just begun" (0.09 → 0.34);
- "I'll stay guarded until you turn warm", ending on her own belief about him;
- "the things we made", which persist; going back to the one that will show her most;
- "you were delighted by that one, and you are usually right", so she expects more of it and goes back;
- "you delight in everything", so his delight stops moving her;
- AR4's list (we made that; a broken joint project and who stopped; re-opening has brought him back; looking where he looks).

**Still not expressible:**
- joint commitment proper ("I stay because you count on me"), taking leave, "you owe me": L27 or a normative state. Under L27 here, commitment falls;
- delight in his delight as such: L27's, and it would need its own satiation;
- protest at his breaking off (J6 not joined);
- remembering together: he has no memory of what they made and never returns to it with her. Her retrieval is by information only, so a thing fully known is never revisited (no fondness without novelty);
- telling "making beside a gone man" from waiting for him;
- her own ruptures and repairs; a "we" of three.

**Ablation predictions:**

| remove | predicted (shown where marked) |
|---|---|
| the made thing's information | sated keep-on 0.25 → 0.08 (shown) |
| option execution (re-decide every step) | keep-on 0.29 → 0.11 (shown) |
| Π_h (AR4's on-policy Π back) | keep-on 0.29 → 0.16, finished 13 → 7 (shown) |
| the keep-on options | AR4: keep-on 0.05, her loss with the depressed man 0.15 (shown, AR4 arm) |
| the delight cue | returns follow her own event counts; visits ~ liveliness 0.70 → 0.59 (shown, weak) |
| the delight trust's learning | the farmer's u₁ stays at the prior 0.19 instead of 0.07 (predicted) |
| the guard option's learned β | more guarding in warm phases (shown: 0.2 % → 2.4 %) |
| a regime-based reach in the option (the J6 repair) | the silent man's late need-driven making → ≤ 1 per 100 (predicted) |
