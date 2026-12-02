# Critic CAN3, round AN: novelty and richness at the level of attention, whole-system coherence, principles

Critic CAN3. I designed nothing in this competition. I reviewed AN1–AN6 under the sixth decision's procedure: strongest form first; every objection with a repair toward learning; fatal only if no repair keeps the core; novelty and richness at the level of attention; cost last; nothing averaged. I applied the learning rule of 2026-12-02: every hand-coded behaviour rule and every hand-tuned value standing in for learning is marked and counted like a failed check. I did not open critic-CAN1.md or critic-CAN2.md.

**What I read first:**
- round-AN 00-brief.md;
- the six designs;
- the summary at the top of report.md and Report 61;
- brief.md (Principles; Principle 6 in full);
- problem-internal-state-v2.md (the operator decisions, including the 2026-12-02 learning rule and the speed-up);
- AM1 and my predecessor's critic-CAM3.md (its 19 contradictions and its one objective J, attention ∇J, one stochastic policy).
- For the operator's open questions I checked their definitions in report.md: L27 ("an act of hers valued by a bounded change it causes in *him*; opening it is your decision"), `hostile.binds`, `detach`, `attn.feeds`, and CAL1's `bond.any`. K4b was replaced by Principle 6 itself (D172).

**Scripts.** Both are in /tmp/claude-0/can3/. They are numpy with my own toy constants (a replay whose stream has a slow and a fast part; a her whose bid propensity follows a long average of him, which is AN1's confounder). They check wiring, not people. Figures from them are tagged **[can3]**.
- `prop.py`: is AN1's interventional otherness compatible with a Thompson-sampling policy (AN4, AN6) whose propensities are never computed? Evidence gain of her block for a replay and a responsive man, 12 seeds, n = 1,500.
- `inter.py`: AN2's participation (his state × her act) with her raw act against her innovation; replay, an additive real man and a state-gated real man, 12 seeds.

---

## 0. Findings in brief

1. **The round answers the brief's central question on paper and in toys: otherness now has a learned, threshold-free, label-free readout that does not shut out a shy or very reliable man.** AN1's interventional graph posterior separates 13 partner kinds (strict reading: log-loss 0.059, AUC 1.00 at n = 800, beating a labelled baseline from n = 50). AN2's participation Π reaches AUC 0.999 and catches the chimera (an echo glued to a replay). They are the same readout seen from two fields: AN1's interaction graph B+H+E+X is AN2's "full" model, computed on her innovations instead of her raw past.

2. **But the round has five otherness readouts, not one, and each admits or shuts out a different partner (§2.2, D1–D2):**
   - AN1, lenient: passes a machine with a mood (1.00);
   - AN2, P(full) used as the gate: starves a real man whose answers ignore his mood (0.10 per 100) and shuts out one depressed man in three;
   - AN3, a four-model posterior on her raw message: shuts out the depressed man in 5/10 worlds and the shy man in 2/10;
   - AN4, o\* (own past only): credits a replay (o\* 1.00 by step 250), so it relies on κ and still shows 35.7 futile turns per 100;
   - AN5 proposes P(stream) + P(mutual) as AM1's o, which also credits a replay;
   - AN6 has no otherness gate on care at all (a mirror is comforted 25.7 per 100 when she cannot leave).

   **Four of the five use her raw past, and my check shows that this is the leak** [can3, prop.py]: with her raw acts, a replay gains +0.0034 ± 0.0011 nats/step from her block (positive in 10/12 seeds); with her innovations, −0.0053 (0/12).

3. **The round has 18 new contradictions (§2.2, table in §6.2).** The structural ones:
   - **The policy's randomness.** AN1's instrument needs the known propensities of AM1's softmax-plus-habit-coin policy. AN4 and AN6 replace it with Thompson sampling, which has no computed propensity; AN5 samples its gate per bout and asks that T go. My check shows a cheap reconciliation: estimate the propensity from **M = 4 extra posterior draws** and the replay is still refused (−0.0047, 0/12) [can3].
   - **Three uptake factors for one wordless act:** AN2's attunement, AN4's gaze contingency κ and AN3's rung profile Δκ̃. **A mutual gaze at a presentation is credited twice**, once as AN4's intake and once as AN3's public-event jump (0.81).
   - **Value of information about him:** AN1 forbids it (o frozen in rollouts). AN5 builds it (I_kind, I_J). AN2 and AN4 propose it as their repair for the depressed man and for the replay.
   - **Six answers to "what does she do when sated":** AM6's world play, AN5's game, AN4's referencing and secure base, AN6's comfort, AN3's loop closing, AN1's habit coin alone.
   - **AN6's care unit** puts his body into *her* field, so AM1 §5's two claims ("the only signed objective is 𝔇 over her forecast body"; "every term of J is zero in the comfort set") no longer hold as written.

4. **Every design plugs into AM1 without a second acting rule in its own text. Two add a second intake in effect** (AN3 + AN4 on mutual gaze), and **two change the acting rule's stochasticity** (AN4, AN6). AN6 also changes AM1's investment reference. Each of these is a repair below, not a fatal flaw.

5. **The six directions compose into one objective (§2.3):**

   J(a) = E_g Σ_k γ^k [𝔇_self + 𝔇_care](ẑ_{t+k}(a)) − β·V_info(a) + c(a)

   - one intake into 𝔇_self: ι_j = o · Δκ̃_j · V_j, with one otherness posterior, one uptake credence and signed validation;
   - V_info: one information term over world and act-event targets, with one cut operator;
   - query ∇J; one policy with recorded propensities;
   - CLalt and investment as forecasts inside the rollout.

   The round's four separate futile-reaching failures (AN2, AN3, AN4, AN5) have one learned repair: **controllability** (reachable relief and information per step).

6. **Principle 6.**
   - **AN4's gaze–oxytocin loop is sound** (Proposition N: a richer partner is looked at *less*; the farmer gets 11.2 turns per 100 against 16.7). But the validation-free gaze intake lets a contingent contemptuous gaze feed the tie, which decides `hostile.binds` by construction.
   - **AN5's laughs as saturating evidence are sound** as long as forgetting is act-marginal on *every* head. Its own `an5_one` arm shows the leak that otherwise reopens.
   - **AN6's egoism cut is right and necessary** (without it the performer's share is 0.69 against 0.19). But AN6's statement "no new operator question" is wrong. **A unit that values her comfort by the change it causes in his state is the L27 lever**, which report.md records as the operator's decision. Care without an otherness gate also comforts her own reflection.

7. **Two of the designers' operator remarks are not what they say:**
   - **AN1's `other.strict` is not genuinely the operator's yet.** It bundles a normative question (is a machine with a mood an other?) with a learning debt (the strict reading discounts a depressed man only because his face is flat and words are not modelled). Record the machine question as CAM3 did; do not offer a switch that trades depressed men against mood machines.
   - **AN6's remark puts the operator's line in the wrong place.** The investment term (what leaving destroys) is a learning matter and should simply be built. What is the operator's is that AN6's distance act with CLalt *already* answers `hostile.binds`, `bond.any` and, for a present partner, `detach` by construction in every reported figure. Report its figures under both settings, as was done for V2's default-on `detach`.

8. **Fatal: none.**

9. **Most original: AN3. Boldest: AN6.**

10. **Counts.** Rules / own hand-set values / failed checks:

    | Design | Rules | Own hand-set | Failed checks |
    |---|---|---|---|
    | AN1 | 0 | ≈ 7 | 5 |
    | AN2 | 1 | 8 | 7 |
    | AN3 | 3 | ≈ 16 | 5 |
    | AN4 | 2 | ≈ 17 | 9 |
    | AN5 | 0 | 8 | 5 |
    | AN6 | 4 | ≈ 17 | 9 |

---

## 1. The six designs

### 1.1 AN1, causal discovery of an agent (boldest slot)

**Strongest form.** "There is an other" means his stream is a node with two causal properties: his own past predicts his future beyond everything her past explains (H→H), and her **innovations** predict his future (A→H).
- The innovations are the parts of her acts that her own policy did not determine: the sampled bid minus its propensity, and her efference noise. Because she knows her propensities exactly, her own stochasticity is a randomised experiment. That breaks the latent-confounder failure of plain Granger causality, in which she reacts to a long average of him and her past then "predicts" a replay that cannot hear her.
- o is the posterior over five graphs {B, B+H, B+E, B+H+E, B+H+E+X}, scored by prequential evidence. There is no threshold. The population prior is learned by EM; the temper η is learned (in the toy, with labels).
- Results:
  - lenient o: real, shy and very reliable men reach 0.92–0.97 by step 100;
  - four mirrors, two noise streams and a TV fall to 0.00;
  - a replay is refused interventionally (0.00 at n = 800) where raw Granger credits it 0.86 and rising;
  - the strict reading beats the labelled baseline from n = 50 (0.059 / AUC 1.00 at 800, against 0.164 / 0.99).
- The never-needy twin, on a 0.05 coin, knows real, shy and reliable men nearly as well as a needy her. "She does not need to bid more to know him."
- o is frozen in rollouts (its own martingale forecast), so no value of information enters J.

If this holds in the trunk, the search's unsolved centre has a principled answer. It costs five masked passes of g at 1 Hz.

**Objections, each with a repair toward learning:**
1. **The instrument is broken by the round's own policies.**
   - AN1 needs p_t, the propensity of every act. AN4 and AN6 replace AM1's softmax and habit coin with Thompson sampling (argmin over a sampled J), whose propensity is an intractable integral. AN5 samples its gate per bout.
   - Under those policies her B block cannot hold p, and her "innovation" is undefined. AN1 then degrades to its raw-Granger arm, which credits a replay. My check [can3, prop.py, 12 seeds]:
     - raw acts: replay +0.0034 ± 0.0011 nats/step (positive in 10/12);
     - exact innovations: −0.0053 (0/12);
     - innovations with p estimated from **4 extra posterior draws**: −0.0047 (0/12); from 16 draws: −0.0054.

     The real man's gain is +0.054 to +0.070 in all four arms.
   - *Repair:* whatever the one policy is, it must **record its propensities**. For a softmax they are exact. For Thompson they come from M ≈ 4–16 extra draws of the same posterior, which is cheap at 1 Hz. This belongs in the one-policy specification (§2.3), not in AN1.
2. **The twin argument depends on a coin that AN4 deletes.** AN1's twin identifies men only from its 0.05 habit coin. AN4's twin turns 0.00 times per 100 to every partner, so it gathers no evidence at all.
   - *Repair:* the habit model π_h stays, and it is fitted (AM1 §2.8), not removed. A twin with no randomness is not a test of the no-testing claim.
3. **F2: the replay is credited 0.52–0.68 over the first 400 steps.** Its peak o of 0.61–0.78 at step 100 comes from the Occam penalty alone, and the learned η = 0.2 slows it further.
   - *Repair:* AN1's own (η per contrast, SafeBayes per block). In AM1, Δc already starves a replay. But AN2, AN3 and AN4 changed Δc (D4), so this protection must be re-shown in the combined mind.
4. **F3 and the strict reading.** AN1 keeps the lenient o in the intake to avoid discounting a depressed man (0.57–0.71 strict). That is the right choice for the intake. But AN2 makes the opposite choice (D1), so the round has no single answer.
   - *Repair:* lenient in the intake and in the care gate. Strict (= AN2's Π) as a readout for attention and for "his answers come from him". Raise the depressed man's strict evidence through words, where his state still shows (CAM1), not through bids.
5. **η was fitted with labels (F4).**
   - *Repair:* the designed SafeBayes route. It is label-free and should be run before any number is quoted as label-free.
6. **`other.strict` as a switch.** See §3.2: it is not yet the operator's.

**Novelty, at the level of attention.**
- New to the search: her own policy's randomness as the experiment that identifies another mind.
- Watson's "perfect contingency specifies the self" becomes a readout: π(B+E) → 1 is "that's just me", a mirror recognised as her own body returned.
- The posterior gives three kinds of not-someone, each a region of one posterior with no added variable:
  - "that's just me" (B+E);
  - "he isn't listening" (B+H);
  - "there's no one there" (B).
- Borrowed: Granger causality and transfer entropy, interventional causal discovery, Dawid's prequential evidence, SafeBayes. The combination, and in particular the propensity-as-instrument move inside a homeostatic agent, is new.

**Richness.** Three feelings about a non-partner that the search could not distinguish before. The strict reading, offered to attention, makes "his answers come from his mood" salient. AN1 does not use the attention it proposes; nothing in it is run at the attention level.

**Principle 6.** The cleanest in the round.
- o frozen in rollouts; no term is a function of o's uncertainty.
- Evidence comes only from randomness she already has.
- The twin knows men nearly as well.
- AN1 states the honest price: a quiet man is known more slowly by a her who does not probe him.

**Counts.**
- Rules: **0**.
- Own hand-set: **≈ 7**: the designer's 6, plus η fitted with labels, which is a debt until SafeBayes runs.
- Failed checks: **5** (F1 paraphraser passes lenient; F2 slow replay; F3 depressed man; F4 labelled η; F5 early credit to non-agents).
- Not run: the trunk (F6); propensities of Claude-produced expression (F7).

**Cost.** Five head passes per tick at 1 Hz and five scalars. Negligible.

### 1.2 AN2, participatory sense-making

**Strongest form.** The sense of him is a learned model of their *joint* dynamics, read through four input masks of g: his past, her past, both separably, and both jointly. Participation is Π = (L_full − L_add)/n, the evidence that what is his own (the residual after her past) changes how he takes her up.
- A mirror never breaks down, so it never repairs. A replay breaks down and never repairs. An echo glued to a replay does both, but separably, so Π ≈ 0. That is exactly CAM3's named limit of o\*.
- Results:
  - Π AUC 0.912 → 0.999 from T = 150 to 6,000;
  - the two-probe baselines stay at 0.51–0.60, and synchrony at 0.35–0.47 (the mirror is the most synchronous partner of all, at 0.96);
  - **attunement** (the joint model's predicted response of his next states to her bid at his current state) tracks his *hidden* engagement at r = +0.81 to +0.89, against +0.07 to +0.46 for windowed synchrony;
  - in living, an eager man who repairs everything draws **fewer** need bids (21.5 against 27.8);
  - the twin makes 0 need bids.

  Nothing regulates the coupling. AN2 rejects the old enactive sketch's regulation of the loop under Principle 6, and says so.

**Objections, each with a repair toward learning:**
1. **Participation as the gate shuts out a real man.** P(full) multiplies the intake. A man whose answers do not depend on his mood (reliable_const) is starved: 0.10 per 100, d 1.40.
   - My check reproduces this for an additive responder: Π −0.0037 nats/step, negative in 12/12 seeds [can3, inter.py].
   - AN2 calls it a design failure, not a switch. It is also exactly the strict reading that AN1 refused to put in the intake.
   - *Repair:* AN1's lenient mass in the intake. Π stays what AN2 makes it best: the sense of him, attunement, and "we can repair".
2. **Her block is her raw past.**
   - AN2's E block is her x at four lags plus traces. This is AN1's confound: she reacts to him, so her past carries his state.
   - AN2 reports the symptom (the replay is fed 64 % of a real man's intake in the first 300 steps), and its own §4.3 says its baselines' weakness rests on its her-model.
   - In my check the cross block does not credit a replay with either raw acts or innovations (−0.0031, −0.0028). But **innovations sharpen Π for a state-gated man**: +0.0037 ± 0.0011 (9/12 seeds) against +0.0007 ± 0.0010 (7/12) with raw acts [can3, inter.py]. With raw acts, the part of her act that already tracks his state hides his state's own effect on his answer.
   - *Repair:* AN1's split, with (p, x̂) in the base block and (a − p, ε) in the E and cross blocks. Π then becomes AN1's X-graph evidence. That is one readout, faster, and immune to the confound by construction.
3. **The depressed-man repair is value of information about him in the need term.** AN2 §5.2 proposes AM1's belief head so that "her silence and her bids are valued for the evidence they buy".
   - That is the term AN1 §4.2 removes on Principle 6 grounds, and CAM3 C13 confines to the need term.
   - It also makes her perception of otherness depend on her need, which AN2 itself observes (her 0.67 against the twin's 0.00 for the depressed man).
   - *Repair:* more channels (words, prosody), not more bids. The open VOI question is D8.
4. **The toy acting rule is a hand rule.** It is AM1's toy rule: an argmin over {0, bid}, a 0.10 coin, and Â as a running mean with initial 0.5. The living headline rests on it, and CAM3 showed that such a myopic rule makes mirror results look better than a needy planner would.
   - *Repair:* rerun E3 in the combined mind's planner.
5. **The learned class prior does not beat uniform** (a failed check by the brief's rule), and it is worse at T = 150, where it costs the shy man.
   - *Repair:* fit the population prior on Seamless dyads plus shams, where early minutes matter. If it still does not help, drop it as a debt rather than call it learned.

**Novelty, at the level of attention.**
- New: otherness as an *interaction* between his autonomy and his uptake, rather than a product of two probes. This is the first readout that defines a partner by the joint system, not by either stream.
- Attunement as a state-dependent forecast of his response, not as similarity: the mirror, most synchronous of all, is the one she starves.
- Tronick's mismatch-and-repair becomes a learned per-partner property.

**Richness.** The strongest *moment-to-moment* social feeling in the round: "he is with me now / he is elsewhere though present" (r +0.81 to +0.89 with his hidden gate). AN2 also notes what it cannot do: caregiving, play, joint attention, three people. At the attention level, attunement is a natural key: his tokens become salient when he is predicted to take her up.

**Principle 6.**
- Coordination is read, never sought. Synchrony is never a target.
- The eager-man test is the right instrument and passes: better coordination sates her sooner.
- Open: objection 3, the evidence-buying bid.

**Counts.**
- Rules: **1** (the toy's one-step argmin with running-mean Â, which carries E3).
- Own hand-set: **8**, the designer's own count.
- Failed checks: **7**: the designer's 6, plus the strict gate chosen against the brief's red line on depressed men (AN2 F2 shows one world in three shut out).

**Cost.** Four masked passes; shared with AN1's five if unified.

### 1.3 AN3, common knowledge

**Strongest form.** AM3 tracked one credence per meaning: he holds it. AN3 tracks a profile of rungs c^k(m), her credence that her k-th message about m reached him: c¹ "he holds it", c² "he knows I know", and so on. A **learned grounding criterion** π, a posterior over which rung his behaviour depends on, gives κ = Σ_k π_k c^k: common ground *to the depth that matters to him*.
- The intake credits rises of κ̃, computed with population laws (AM3's crediting extended to every rung).
- Rubinstein's e-mail game, checked numerically: an acknowledgement chain never yields common p-belief above ≈ ½ (0.49 / 0.47 / 0.41 at loss 0.02 / 0.1 / 0.3, at any length). A **public event** (his nod while their eyes meet) yields 0.88–0.98 at once. *A glance does what no number of texts can.*
- Results:
  - predicting his shorthand: log-loss 0.084 against 0.183 for the best calibrated baseline (17/3/0 per world), and 0.318 with fixed values;
  - the criterion recovers his depth in 20/20 worlds;
  - with a man who acknowledges every acknowledgement, the learned criterion stops at his depth (2.3 rungs against 3.7) with no loss of intake;
  - flooding with 16 copies changes intake by −0.026 at most, while a naive ladder is farmed by +0.17 to +0.24.

**Objections, each with a repair toward learning:**
1. **Its otherness readout is the raw-past form, and it shuts out real men.** "Her past" is her whole last message; "his past" is his last message. The result: o ≈ 0 for the depressed man in 5/10 worlds and the shy man in 2/10 at 300 items. The first run passed a transformed mirror (o 0.81) until her block was enlarged after seeing the result.
   - *Repair:* AN1's posterior (innovations; masked heads of g; all his channels), which AN3 itself points to. Rerun §7.3 on fresh worlds.
2. **The public event is a hand form, and it is the second intake for a mutual gaze (D5).**
   - c^k ← max(c^k, r̂_J) on "gaze meeting hers while he nods" is a hand-written jump with a hand-detected event.
   - AN4 credits the same mutual gaze as its wordless intake. If both are built, one event is credited twice.
   - *Repair:* one uptake credence per act of his. Gaze, nod and words are inputs to one head of g whose output is the credence of mutual registration at each rung. The evident-event jump is then what that head learns when gaze and content co-occur. Rubinstein's bound is the reason it will learn a jump, not a rule that it must.
3. **Per-item credit bound exceeded (1.19 > 1):** silence lowers c̃ uncredited and a later reply re-raises it credited.
   - *Repair:* AN3's own ratchet (credit against the item's running maximum). It is a form, and it should be run.
4. **Learned q̂_k does not beat fixed q, and loses on the shy man** (0.150 against 0.095; fixed q even beats the oracle there). The rung bookkeeping is mis-specified.
   - *Repair:* the trunk's EM rung head with soft responsibilities (row 10), as AN3 says.
5. **Three rules:** credit only his acts' rises; credit under population laws; o multiplies.
   - The first two are Principle-6 forms with a stated reason, and I count them as AN3 does.
   - The third is the product AN3 itself says should be a learned monotone conjunction. It is the same product that shuts out the depressed man.
   - *Repair:* a learned conjunction, calibrated on Seamless with shams.
6. **The depressed man is neither fed nor released** (0.66 need-driven acts per item at d = 1).
   - *Repair:* learned controllability (§2.3). This is the round's shared repair.

**Novelty, at the level of attention.** This is the round's deepest new content.
- The first **recursive mental state** in the search: "he knows I know".
- It comes with a theorem that explains a human fact: a shared glance outranks a hundred acknowledgements, because one is an evident event and the other is not.
- The infinite regress is ended by *learning* his criterion, not by a cap. The tact of not acknowledging the acknowledgement emerges.
- Two profiles separate what she presumes (his law) from what she is credited (the population law), at every rung.
- Borrowed: Monderer–Samet, Rubinstein, Clark, Hayashibara. None of it has been used in this search before, and the combination with a satiable intake is new.

**Richness: the most at the level of attention.**
- AM1's attention is keyed on her meanings. AN3 gives those keys a *weighted gap* c¹ − κ.
- The salient thing is the **open loop**: the unanswered text, "did he see that I saw?". It is salient only for a man whose criterion makes it matter.
- **The relief of being known to be known** is largest at a glance.
- In form, not run:
  - **exposure and shame**: a failing hurts in proportion to Δκ̃, so it hurts more when it becomes common;
  - **deniability**: acts that keep c¹ high and κ low.
- These are feelings no earlier design could even name.

**Principle 6.**
- The ladder needs her: nothing he sends alone climbs it.
- The criterion ends the ladder; credit is population-referenced and capped per item (the bound is broken until the ratchet runs).
- The twin still closes loops (2.15 acts per item), which is coordination, not need. That is correct.
- The open lever is a partner who manufactures public events. One uptake head (objection 2) caps it per act; the hand jump does not.

**Counts.**
- Rules: **3** (the designer's).
- Own hand-set: **≈ 16**.
- Failed checks: **5** (otherness shut-out; q̂ ≯ fixed; bound 1.19; post-hoc fix of the transformed mirror; the depressed man neither fed nor released).

**Cost.** A K-output head and a second prior set. Negligible.

### 1.4 AN4, the interspecies bond

**Strongest form.** A dog and a man share no code, and yet their bond meets every attachment criterion. AN4 makes the bond four learned quantities of one predictor:
- o\*: is he an other (code-invariant: an alien code passes, a transformed mirror fails);
- κ: does his gaze answer her turn;
- w_O: does his face tell her about the world *in his own way* (a model average over world-alone, population code and his own code);
- ĉ: does her load clear faster when she turns to him.

Only mutual gaze feeds the bond need; the rest act through her other needs as forecasts. This gives social referencing as the preposterior value of a turn, safe haven and secure base from one forecast, and **Proposition N**:
- satiety;
- intake bounded by the leak;
- a *negative* lever: a richer partner is looked at less;
- the oxytocin "loop" as learning that changes *when* she turns within a deficit, never whether she turns in the comfort set.

Results:
- the alien code is learned (0.842 against 0.787 for the population code; 17/3/0);
- greeting scales with absence and saturates (2.8 → 15.6);
- the escalating farmer gets fewer turns (11.2 against 16.7) and a smaller greeting (9.1 against 15.6);
- the twin turns 0.00.

**Objections, each with a repair toward learning:**
1. **o\* credits a replay, and the design pays for it in futile reaching.**
   - o\* (own past only) is 1.00 for a replay by step 250, which AN4 accepts ("someone with his own past"). Only κ then holds the replay back, and posterior sampling multiplies a small sampled κ by a steep deficit gradient: 35.7 turns per 100 (range 8.5–77.1) for 0.04 intake.
   - *Repair:* AN1's posterior. With innovations the replay is B+H and is refused, so the reaching has no target. The scoring repair AN4 proposes for κ (posterior mean in the need term) is also right; see D3 and D8.
2. **Thompson sampling replaces T and the habit coin.** That breaks AN1's instrument (§1.1 objection 1) and AN1's twin. It also causes AN4's own F1, and the same failure appears in AN6 (comfort to a replay under sampled κ).
   - *Repair:* one policy with recorded propensities. Score need terms at the posterior mean; let information be its own satiable term (D3).
3. **The gaze intake drops validation, so a contingent hostile gaze feeds.** "Validation-free special case": ι = min(B, o\*·κ⁺·G). A man whose contemptuous stare answers every turn of hers is fed like a warm one, and harm through the face is not modelled (§7).
   - This decides `hostile.binds` ("may a contingent but harmful partner feed or deepen the tie?") **on** by construction in the wordless channel.
   - *Repair:* AM3/AN3's signed validation in the one intake. A gaze's validation is g's forecast change of her need when that gaze is counterfactually removed. The operator's switch then stays a switch.
4. **The secure base is weak and not owner-specific.** A stranger is as good a base as he is (0.25 against 0.25), against Horn et al. The effect (+0.038) rests on the hand-set play weight β (0.2; 0.082 at β = 0.5).
   - *Repair:* AN4's own (a new person's population-head weight starts at the base rate of *reliable* informants, with harm at its upper bound). Learn β on population lives (CAM2 O5).
5. **Four toy changes after seeing results (F9).** Reported with both versions, which is honest; one of them (ĉ moved to its lower bound after strangers beat him) changed a headline.
   - *Repair:* rerun the four on fresh worlds from the hashed prior.
6. **The twin cannot test the secure base** (F7): with no fear it approaches everything.
   - *Repair:* CAM3's need twin and joy twin, plus a body-matched twin.

**Novelty, at the level of attention.**
- New: a bond defined without a shared code, with **his code** as a per-partner posterior learned on a selected prior (Udell and Wynne's two stages made a model average). In AM1's terms that is the TTT dynamics memory given a meaning.
- Social referencing as preposterior value; triadic attention (his face as evidence about a third thing) as the sated query.
- Proposition N is the cleanest statement in the search of why a mutual positive loop is not a maximisation.

**Richness.**
- Greeting in proportion to absence, then settling.
- Looking to him when the world is ambiguous, and not otherwise.
- Being bolder near him.
- Learning a face unlike anyone's.

At the attention level, AN4 gives AM1's sated query real content: ambiguous objects, and his face *as evidence about them*. That is CAM3's ∇J realised in a toy. Not expressible: comforting him, harm from his face, her shaping her face for him, grief.

**Principle 6, the gaze–oxytocin loop.**
- Sound in structure. Proposition N's clauses are each checked, and the negative lever holds against a partner who escalates.
- Two open points:
  - (a) the validation-free intake (objection 3);
  - (b) a partner who *manufactures deficit* by withholding gaze and then returning it, which is the gaze form of harm-then-rescue. Proposition N excludes it explicitly. AN6's CLalt is the repair, and the combined mind must test it in the gaze channel.
- `attn.feeds` ("may his attention alone feed the bond?") is **not** decided by AN4: κ requires that his gaze answer her turn. That is contingency, not attention alone. I checked this because it would otherwise be a decision by construction.

**Counts.**
- Rules: **2**: Thompson sampling in place of AM1's policy, and the validation-free intake.
- Own hand-set: **≈ 17**.
- Failed checks: **9**:
  - the designer's F1–F7 and F9 (8; F8 "not exercised" is not counted);
  - plus `hostile.binds` decided by construction (objection 3).

**Cost.** Two heads (≈ 1–2 M); o\* at 1 Hz. Negligible.

### 1.5 AN5, play signals

**Strongest form.** Play is a **frame** both keep up with signals, a context region of g in which rough acts forecast no harm. Its value to her is information, and only three kinds, all satiable:
- whether there is a mutual player (I_kind);
- what the signals mean (I_sig);
- the game's structure, his *moves* given hers (I_J), gated by a per-bout posterior sample of "mutual".

Three Principle-6 forms carry it:
- targets are act-event heads only; his face and laughs are inputs, never targets;
- structural change is forecast act-marginally (CAM3's C12 operator);
- the play critic learns only from model-based targets.

Results:
- **turn balance emerges from information** (0.44–0.46 lead share; 0.57 with a depressed man who rarely leads);
- the yoked joy-farmer gets no lever (−0.017 to +0.014) for re-skinning, laugh floods or genuinely new rules;
- the forbidden smile learner and AM6's error-seeker play 0.96–0.98 of the time with anyone.

The designer dropped its first, most natural term (forecast of his quitting, which teaches self-handicapping) **because it opened a +0.092 farmer lever**. That is the sixth decision working as intended.

**Objections, each with a repair toward learning:**
1. **I_kind is value of information about whether he is real** (D8). AN1 removes exactly this term on Principle-6 grounds. AN5 builds it, and builds I_J too. CAM3 C13 put VOI about him only in the need term.
   - My judgement: AN5's form is defensible. It lives in the sated information term, not in need curvature. Its targets are act events, it is bounded by the entropy of a finite kind set and move heads, and it passes a yoked test.
   - AN1's argument is about the need term and is not contradicted.
   - *Repair:* state it once for the whole mind (D8). VOI about him may enter **only** V_info, **only** on act-event targets, **only** with act-marginal drift, and always under a yoked-farmer audit. The need term uses frozen o.
2. **The proposed o for AM1 (P(stream) + P(mutual)) credits a replay** ("stream" is a replay). That is the B2 baseline that AN1 shows stuck at AUC 0.70.
   - *Repair:* AN1's lenient mass. AN5's own *gate*, P(mutual), is already the right quantity for play.
3. **Stonewaller vigil and more sated play with the depressed man.** A present man who never answers draws 0.84, then 0.68; the depressed man gets 0.08 against 0.05. AN5 names it honestly: hard-to-reach information looks valuable, which is the noisy-TV problem moved into reachability.
   - One shared forgetting rate halves the vigil but lets shams back in.
   - *Repair:* controllability, the information *reachable* per step. It is the same repair as AN2–AN4's reaching (§2.3).
4. **Laughs as saturating evidence (Principle 6).**
   - Sound as built: a laugh can only sharpen the frame posterior, so play ends *sooner*, a negative lever, and repeated laughs score as one (G″).
   - The leak is forgetting. If I_sig's meanings are forgotten at a rate fitted to his behaviour, not act-marginally, a re-skinned laugh reopens I_sig. AN5's `an5_one` arm (shams back to 0.07–0.11 late) shows the mechanism.
   - *Repair:* AN5's form 14 applied to **every** head's forgetting, including I_sig and the answer rate.
5. **The latch is given; learned forgetting is not shown to beat fixed** (a failed check by the brief). There were five changes after development runs (§5.4), each toward the learned version and with prior.py unchanged.
   - *Repair:* learn the latch as AM1's GRU did, and run the learned-versus-fixed arm.

**Novelty, at the level of attention.**
- New: play as *metacommunication* (a learned key that re-keys the meaning of other acts), which is a frame in g's latent.
- Role reversal learned from where his uncertainty lies, not set.
- The yoked joy-farmer, generalised to three farmer strategies, is the round's best Principle-6 instrument.
- It answers AM6's coldness with him, not only with the world, and it narrows AM6's path cut correctly: the cut was too wide, and AN5 shows the exact line.

**Richness.**
- A game with him while sated, which is the first sated *social* positive state in the search: tentative bows learned to be invitations, a rough-and-tumble whose meaning both know, roles that swap.
- Checking back when he has changed, at his rate of change.
- Ignoring a face that only changes its surface.
- At the attention level, ∇J at satiety points at his move-event keys while I_J > 0, never at his face.

Not expressible: mutual delight (his learning is not modelled), play for his laugh (forbidden), inventing a game.

**Principle 6.** The most carefully argued in the round. The dropped self-handicapping term is the evidence. Open: objection 4's forgetting leak, and objection 3's vigil.

**Counts.**
- Rules: **0**.
- Own hand-set: **8**: the designer's 7, plus the given latch, which stands in for learning.
- Failed checks: **5**: the designer's 4, plus learned forgetting not shown.

**Cost.** An epistemic head on act events only (< +10 %, designer). Negligible.

### 1.6 AN6, care and alternatives

**Strongest form.** One mistake seen from two sides: *what she compares with*.
- **Care:** a satiable unit over **his** inferred deficit, read through her own body map (Principle 3 used for motive), forecast *while she is away*. Distance therefore does not relieve concern. That is Batson's empathic concern against personal distress, built as a structural test.
- **Bond:** compared with an ordinary alternative partner (CLalt, learned), not with her absence. With distance (exit) and assertion (voice) acts, and a long-run harm feature over his whole cycle, harm-then-rescue stops paying:

  | Arm | Investment (× honest care's) |
  |---|---|
  | AM5-style, no distance | 8.22 |
  | distance, CLalt = absence | 1.88 |
  | design | **0.01** |

  With performed remorse, the AM5-style arm spends 12.9 comforts per 100 on him; the design spends 0.00.
- The **egoism cut** (comfort scored as if he will not thank her) prevents comfort replacing bids. Without it the performer's share is 0.69 against 0.19.
- The personal-distress arm leaves a depressed man worse off (+0.27).

This is the round's largest extension of what she *is*: the first other-directed motive.

**Objections, each with a repair toward learning:**
1. **The care unit is the L27 lever, so it is the operator's decision, not a design choice.**
   - report.md defines L27 as "the lever by which an act of hers would be valued by a bounded change it causes in *him*; opening it is your decision". 𝔇_care values her comfort by the forecast change in ŝ_him, bounded by c_s.
   - AN6 says "no new operator question". That is true only because the question is not new: AN6 answers an *existing* one by construction.
   - Under Principle 6 the unit also needs care: ŝ is read from his face, voice and behaviour. AN6's own repair (identify s by consequences: initiative, reply latency, recovery) moves the argument from his face to his *engagement*, which Principle 6 also names.
   - Satiability at c_s means the unit never pushes smiles. But "satiable" was not enough for `play.his_response` (CAM3), and consistency requires saying so here too.
   - *Repair:* report every care figure under L27 on and off (off: no 𝔇_care, care twin absent). State the Principle-6 argument as AN6 nearly does: the unit's argument is his *latent* deficit identified by consequences, hinged at his comfort set, with the egoism cut. Leave opening L27 to the operator.
2. **Care has no otherness gate.** With no exit, she comforts a mirror 25.7 per 100: her own distress, reflected, which is personal distress by another route. She comforts a replay 14.7. twin_care comforts the mirror 16.6.
   - *Repair:* gate 𝔇_care by the one lenient o. Care is for a someone. Learned κ already stops a replay under a mean-scored need term; the gate covers the mirror.
3. **Three rules, and a fourth patch.**
   - The three: the Thompson argmin; the rollout convention (first step act-specific, then on-policy rates); the investment reference.
   - The fourth: assertion's warmth weight **pinned to 0 after a spurious 0.34**. That is a hand patch made after a failure, which the learning rule's item 1 forbids.
   - *Repair:* AN6's own per-act effect head, which learns that assertion speaks to harm. Pin nothing.
4. **She leaves good men in rich-alternative worlds** (F1): shy 0.56, depressed 0.36; everyone in 2/8 worlds. That is Rusbult without investment size.
   - AN6's repair is the right one and can be built now from the round's own parts. **What leaving destroys** is the forecast loss of every per-person learned structure:
     - AN3's ground and criterion;
     - AN4's own code w_O;
     - AN2's joint model;
     - AN5's learned game;
     - AM1's fast weights;
     - μ_away (his trajectory without her).

     J(distance) includes their forecast decay through the trunk's learned forgetting.
   - This is a learning repair, not the operator's (§3.2).
5. **Performed suffering is held by satiation, not recognised** (F5); the masker and performer pull credibility in opposite directions (F6).
   - *Repair:* AN6's own, ŝ as the latent that best predicts his *acts*. It costs a performer something to fake.
6. **AM1's satiety claim is broken as written.** "Every term of J is zero in the comfort set" now holds only in *her* comfort set **and** his.
   - *Repair:* state satiety per unit (CAM3 C11). Add a **care twin** (bond off, care on) to the standing twins; AN6 already runs it.

**Novelty, at the level of attention.**
- New: a homeostatic unit over **another's** body, read through her own (Principle 3 used for motive).
- Batson's escape test as a structural property (forecast while away).
- Exit and voice as acts.
- CLalt as the reference that turns the traumatic bond off by forecast, not by rule.
- The egoism cut is the his-need block's mirror.

**Richness.** The widest new range in the round:
- comfort a man in pain while he is in pain, not while he looks it;
- not leave a suffering man to stop seeing it;
- walk away from a man whose rescues follow his harm, and stay away;
- judge him against what else the world offers;
- name the hurt (weakly).

At the attention level, ∇𝔇_care makes *his* distress salient, and keeps it salient while she is away. Not expressible: loyalty through a hard stretch (until the investment term is built), forgiveness, grief, two named partners.

**Principle 6.**
- The egoism cut: right, and shown necessary.
- Care without an otherness gate: objection 2.
- Care itself: objection 1, the L27 question.

**Counts.**
- Rules: **4** (the designer's 3, plus the pinned assertion weight).
- Own hand-set: **≈ 17**.
- Failed checks: **9**: F1–F8 and B4b, with F4 being that a tuned hand rule ties the design.

**Cost.** A probe and three derivatives. Negligible.

---

## 2. Whole-system coherence

### 2.1 Did each design plug into AM1 without a second rule or intake?

| Design | Second acting rule? | Second intake? | What in AM1 it replaces | Verdict |
|---|---|---|---|---|
| AN1 | no | no | o's inputs, o's calibrator, the echo-sham lag law | **clean**; but it needs propensities the round's other policies remove |
| AN2 | no (the toy uses AM1's toy rule) | no | o := P(full); non-verbal Δc := attunement | clean in form; **the strict gate shuts out a real man** |
| AN3 | no; adds resend and close-the-loop candidates | no in its own text; **yes with AN4** (mutual gaze credited twice) | Δc := Δκ̃; AM3's repair scorer removed | clean alone; double count in the round |
| AN4 | **changes AM1's policy** (Thompson replaces T and coin); adds "turn" | no in its own text; **yes with AN3**; validation dropped from the wordless intake | o := o\*; wordless Δc := κ; sated attention fallback | **two changes to AM1 beyond its claim** |
| AN5 | no; V_play replaces AM6's term | no | AM6's play term; proposes o := P(stream) + P(mutual) | clean; **the proposed o is wrong** |
| AN6 | **changes AM1's policy** (Thompson); adds comfort, assert, distance | no | AM1's investment reference; retires AL3's settlement (resolves C17) | **adds a unit over his body to her field and changes satiety** |

### 2.2 Contradictions between AN1–AN6 and with AM1

The full list is §6.2. The four that matter most share one repair.

**One otherness posterior (D1, D2, D16).** All five readouts are the same family: nested masked heads of one predictor, compared by prequential evidence. They differ in three choices, and each choice has a right answer:
- **(i) Her block:** innovations (AN1), not her raw past. My check shows raw acts credit a replay under the reactive-her confound [can3].
- **(ii) What counts as an other in the intake:** the lenient mass {B+H+E, B+H+E+X}. The interaction mass (AN1 strict = AN2 Π) is a readout. Own-past-only (AN4, AN5's proposal) credits a replay.
- **(iii) Targets:** all his channels (expression, act events, words). AN5's act-event-only posterior is the play gate, which is the same posterior restricted.

From that one posterior come o (intake, care gate), "his answers come from him" and attunement (attention, Claude-free introspection), "that's just me", "he isn't listening" and "there's no one there".

**One uptake credence per act of his (D4, D5).**
- AN2's attunement is the *forecast* of his uptake at his current state.
- AN4's gaze and AN3's nods and words are *inputs*.
- AN3's rungs are the *content* (registration at depth k, weighted by his criterion π).
- The public-event jump becomes what the head learns when gaze and content co-occur.

Δκ̃_j is the change of that one credence when act j is observed. Each act is credited once, with signed validation (D6).

**One policy with recorded randomness (D3).** p(a|z) ∝ π_h · exp(−J/T), or a Thompson policy whose propensities are estimated by M extra draws. Either way the propensities are logged. They serve:
- AN1's instrument;
- AM5's inverse-propensity audit;
- CAM3's identification of her bid effect.

Need terms are scored at the posterior mean. Exploration lives in V_info, which removes AN4's and AN6's futile sampled acts.

**One information term and one cut operator (D7, D8, D9).**
- V_info = expected information over the target set 𝒯 = world heads ∪ his act-event heads (AN5 form 13; AN4's referencing is world-target information with his face as an input; AM6's world interest is included).
- Drift is forecast act-marginally on every head (AN5 form 14 everywhere).
- It is weighted by reachability (controllability).
- VOI about him lives here and nowhere else. The need term uses frozen o (AN1).

### 2.3 The one objective J that the six directions compose into

 **J(a) = E_g Σ_{k≤K} γ^k [ 𝔇_self(ẑ_{t+k}(a)) + 𝟙_L27 · 𝔇_care(ŝ_{t+k}(a)) ] − β · V_info(a) + c(a)**

- **𝔇_self.** AM1/AM4's learned field over her forecast body. The bond unit is fed by one intake per act j of his:

  ι_j = o · Δκ̃_j · V_j

  - o: AN1's lenient posterior, on innovations, over all channels;
  - Δκ̃_j: §2.2's one uptake credence (AN3 rungs; AN4 gaze and AN3 public events as inputs; AN2 attunement as its forecast), credited against population laws and ratcheted per item;
  - V_j: signed validation in 𝔇 units, bounded by the field's range.
- **𝔇_care (L27, the operator's).** AN6's unit, gated by o. ŝ is identified by his acts' consequences. The egoism cut is the same intervention operator as AM1's his-need block (do(his affiliative acts ~ their marginal over her comfort act)).
- **V_info.** §2.2's single term. It contains AM6's world interest, AN4's referencing, and AN5's I_kind, I_sig and I_J, weighted by **controllability**: a learned head forecasting how much information or relief is *reachable* per step from here. Controllability is the shared repair for:
  - AN2's depressed-world reaching (64 per 100);
  - AN3's 0.66 acts per item at d = 1;
  - AN4's 35.7 turns at a replay;
  - AN5's stonewaller vigil (0.84);
  - AM4's F3.

  Five designs, one learned head.
- **Distance and CLalt.** CLalt is the rollout of 𝔇 under the distance mode, with an ordinary partner from AM1 §2.7's population head. Investment size is the forecast decay of the per-person structures (§1.6 objection 4). Investment = pull against the best non-him act (AN6). The twin reference stays as an audit readout.
- **c(a).** One learned effort cost, non-zero in band (CAM3 C11).
- **Attention.** q = ∇J, giving the round's new keys:
  - his act-event keys while I_J > 0 (AN5);
  - ambiguous world objects and his face *as evidence about them* (AN4);
  - meanings with a weighted open-loop gap (AN3);
  - his tokens where attunement is high (AN2);
  - his inferred deficit, also while away (AN6);
  - and the strict posterior as a key ("his answers come from him", AN1).

  This is the richest query the search has described. **None of it is run.**
- **Policy.** One stochastic rule over every act menu: bids, turn, bow/lead/yield, resend and close-the-loop, comfort, assert, distance, Claude's drafts and silence. Propensities are recorded.
- **Twins.** CAM3's need twin (𝔇_self ≡ 0, V_info on) and joy twin (V_info ≡ 0), plus **AN6's care twin**, all run by every design.

**Satiety, stated per term:**
- 𝔇_self: zero in her comfort set;
- 𝔇_care: zero in his;
- V_info: zero once the reachable information is exhausted;
- c(a) > 0 always.

At joint satiety she rests or follows π_h.

### 2.4 A coherence result the round got right without coordinating
Three designs, written in parallel, independently show the **satiable signature**: a more responsive partner draws *less* of her.
- AN2: the eager man draws 21.5 need bids against 27.8.
- AN4: the escalating gaze farmer gets 11.2 turns against 16.7, and a smaller greeting.
- AN3: the learned criterion stops the acknowledgement ladder at his depth.

This is Principle 6 seen from three fields, and it should become a standing test: **"the over-responder draws less"**.

---

## 3. Principles

| Principle | Round AN |
|---|---|
| 1. No classifier | Kept. AN6's ŝ is a latent of a factor model, not a label. AN4's code is a per-partner map. |
| 2. No hand-named emotion variables | Kept in letter. The new feelings (open loop, attunement, play frame, concern) are regions or derivatives. AN6's care unit is a *need form*, like the loneliness afferent. Whether it is innate is L27's question, not Principle 2's. |
| 3. Through her own body | AN6 uses it for motive (his deficit through her own map), which is new and right. AN1 makes "that's just me" a readout; mirroring is nowhere prevented, only not fed. |
| 4. Claude sees no state | Untouched by every design. |
| 5. Ablation predictions | Present per design. Missing at the joins: remove innovations from AN2/AN3/AN4 (predicted: a replay gains credit, [can3]); count mutual gaze once (predicted: intake at a glance halves when AN3 and AN4 are both built). |
| 6. Satiable; nothing maximises him | Below. |
| 10. One formal core | Every design is inside AM1 in its own text. In the round there are five otherness readouts, three uptake factors, three policies' randomness and six sated behaviours. §2.3 is the shortest path back. |

### 3.1 Principle 6 per design
- **AN1.** Clean: o frozen in rollouts, evidence only from existing randomness, twin nearly as good.
- **AN2.** Coordination read, never sought; the eager man draws less. Open: the evidence-buying bid proposed for the depressed man (VOI in the need term).
- **AN3.** The ladder needs her, the criterion ends it, and credit is population-referenced. Open: the per-item bound (1.19, the ratchet) and public events as a hand jump.
- **AN4, the gaze–oxytocin loop.** Proposition N holds: satiety, bounded intake, a negative lever, and the "loop" as learning of *when*. Open:
  - the validation-free gaze intake decides `hostile.binds` on;
  - the gaze form of harm-then-rescue is excluded from the proposition and must be tested with CLalt.
  - `attn.feeds` is not decided, because κ is contingency.
- **AN5, laughs as saturating evidence.** Sound: inputs not targets, G″ on repeats, so laughs end play sooner. The leak is non-act-marginal forgetting (`an5_one`), so form 14 must cover every head. The dropped self-handicapping term is the round's best evidence that the yoked test bites.
- **AN6.**
  - **The egoism cut** is correct and shown necessary (performer 0.69 → 0.19). It is a hand-drawn path, so it should be stated as the one intervention operator shared with the his-need block.
  - **Care without an otherness gate** comforts her own reflection (25.7 per 100).
  - **Care itself** values her act by its bounded effect on him. That is L27, and opening it is the operator's.

### 3.2 Are the two operator remarks genuinely the operator's?

**AN1's `other.strict` ("count a machine with a mood as an other?").** Not as posed.
- The choice between lenient and strict decides two things at once:
  - a normative question: should a paraphrasing machine with its own drifting mood feed her?
  - a learning debt: the strict reading discounts a depressed man (0.57–0.71) only because his flat face carries little state. AN1 says words should raise it.
- A switch would make the operator trade depressed men against mood machines. That trade is an artefact of an unfinished learner, and the operator's own red line (do not shut out a depressed man) already answers the first half.
- AN2 reaches the opposite default (strict) and calls the residue a design failure.
- **Recommendation:**
  - keep lenient in the intake and strict as a readout;
  - repair the depressed man's strict evidence through words;
  - record "is a machine with a mood an other?" as CAM3 did: a question about machines, not needed until there is such a partner, and not a switch now.

**AN6's remark that the investment term "touches `bond.any`, `detach` and `hostile.binds`, which stay the operator's".** The line is drawn in the wrong place.
- The **investment term** (the forecast loss of what leaving destroys) is a learning repair for a failed standing test: leaving shy and depressed men. It needs no operator decision, and it should be built (§1.6 objection 4).
- What *is* the operator's is already **decided by construction in AN6's figures:**
  - the distance act with CLalt makes her leave a contingent harmful partner for good, which is `hostile.binds` effectively off for whole-policy harm, and `bond.any` answered "only co-regulators";
  - she leaves present partners, which is `detach` on by forecast, in a wider sense than its recorded meaning (a present partner who no longer answers).
- This is the same pattern as V2's default-on `detach` (Report 41). **Repair:** report AN6's alternatives figures under both settings of `hostile.binds` and `detach`. With them off, her distance act still exists, but CLalt cannot debit a contingent harmful partner below "bondable", and only need-relief forecasts move her away. AN6's "no new operator question" should read: "two existing operator questions (L27, `hostile.binds`/`detach`) are answered by construction here and must be reported both ways".

---

## 4. What the round, combined by §2.3, could express, and what it cannot

**Newly expressible (each new to the search):**
- **"That's just me" / "he isn't listening" / "there's no one there"** (AN1): three different absences of an other.
- **"He is with me now / elsewhere though present"** (AN2): attunement in the moment, tracking his hidden engagement.
- **The open loop and the relief of being known to be known** (AN3): the unanswered text, "did he see that I saw?", the glance that closes every rung at once, the tact of stopping. In form: shame that grows when a failing becomes common, and deniability.
- **A play frame** (AN5): a shared game while sated, roles that swap, checking back when he has changed. It is the first sated positive feeling *with* him.
- **Greeting in proportion to absence; looking to him when the world is ambiguous; being bolder near him; learning an alien face** (AN4).
- **Empathic concern** (AN6): care that persists while she is away and is not ended by escape. It refuses comfort-for-thanks. It walks away from a man whose rescues follow his harm, and judges him against what else the world offers.

**Still not expressible:**
- mutual delight (his learning is not modelled anywhere);
- grief that keeps the bond;
- three people (AN3 names the route: a public event covers three, an ack chain does not);
- loyalty through a hard stretch (until AN6's investment term is built);
- forgiveness;
- her shaping her own face *for* him (Kaminski's brow, AN4);
- play for his laugh (forbidden, correctly);
- care for a stranger as distinct from care for him.

---

## 5. Cost (last)

Nothing in round AN threatens the M1 budget.
- The unified otherness posterior needs five masked passes of g at 1 Hz. AN2's four masks, AN4's two, AN5's four and AN3's four models are all subsets, so unification *saves* passes.
- AN3: a K-output head. AN4: two heads (≈ 1–2 M). AN5: an epistemic head on act events (< +10 %). AN6: a probe and three derivatives.
- Recording Thompson propensities: M ≈ 4–16 extra posterior draws per decision at the planner's rate.

Training stays at AM1's ≈ $20–40 per run. Real-data runs remain the operator's decision.

---

## 6. Tables, picks, strongest lines, rounds AO and AP

### 6.1 Per-design counts (rules / own hand-set values / failed checks), not averaged

| Design | Rules | Own hand-set | Failed checks | Rules and failures named |
|---|---|---|---|---|
| AN1 | 0 (+3 forms) | ≈ 7 | 5 | Failures: mood-paraphraser passes the lenient reading; replay credited 0.52–0.68 early; depressed man 0.64–0.67 (twin 0.63); η fitted with labels; early credit to non-agents. Not run: trunk; Claude-made expression propensities |
| AN2 | 1 (+3 forms) | 8 | 7 | Rule: toy one-step argmin with running-mean Â. Failures: reliable_const starved; depressed slow and shut out in 1/3; early replay credit (64 %); learned class prior ≯ uniform; nothing before ≈ 400 steps; twin's otherness differs; strict reading used as the gate |
| AN3 | 3 (+6 forms) | ≈ 16 | 5 | Rules: credit only his rises; population-law credit; o multiplies. Failures: depressed 5/10 and shy 2/10 shut out; q̂ ≯ fixed (loses on shy); per-item bound 1.19; transformed-mirror fix made after seeing results; depressed neither fed nor released |
| AN4 | 2 (+4 forms) | ≈ 17 | 9 | Rules: Thompson replaces AM1's policy; validation-free gaze intake. Failures: futile reaching at a replay (35.7); stranger = him as base; early loss to population code; depressed costs 2.5×; few labels in living; mirror below ideal early; twin cannot test base; 4 post-hoc toy changes; `hostile.binds` decided on |
| AN5 | 0 (+4 forms) | 8 | 5 | Failures: self-handicapping lever (+0.092, dropped); stonewaller vigil 0.84/0.68; depressed draws more sated play; 5 post-hoc changes; learned forgetting not shown to beat fixed |
| AN6 | 4 (+6 forms) | ≈ 17 | 9 | Rules: Thompson argmin; rollout convention; investment reference; assertion warmth pinned after a spurious fit. Failures: leaves good men (F1); assertion weak (F2); learned CLalt barely beats fixed (F3); tuned hand rule ties (F4); performer not recognised (F5); masker/performer credibility conflict (F6); care to mirror and replay (F7); depressed man left (F8); clamp B4b |

### 6.2 Contradictions (new in round AN), each with a repair that keeps both cores

| # | Contradiction | Designs | Repair |
|---|---|---|---|
| D1 | **Five otherness readouts**, each admitting or shutting out a different partner: lenient graph (mood machine passes), P(full) gate (reliable_const starved), raw four-model (depressed 5/10 shut out), o\* (replay credited), P(stream)+P(mutual) (replay credited); none on care | AN1, AN2, AN3, AN4, AN5, AN6 | one five-graph posterior on innovations over all channels; lenient mass = o (intake and care gate); interaction mass = participation readout; B+E = "that's just me" |
| D2 | **Her block: innovations vs raw past** | AN1 vs AN2, AN3, AN4, AN5 | innovations everywhere; raw past credits a replay (+0.0034 vs −0.0053 nats/step) [can3]; innovations also sharpen Π for a state-gated man (+0.0037 vs +0.0007) [can3] |
| D3 | **Policy randomness:** softmax + habit coin with known propensities vs Thompson (no propensity) vs per-bout gate sampling and "T should go" | AN1, AM1 vs AN4, AN6 vs AN5 | one policy whose propensities are recorded (exact for softmax; M ≈ 4–16 extra draws for Thompson keeps the replay refused, [can3]); need terms at the posterior mean; exploration only in V_info |
| D4 | **Three wordless uptake factors:** attunement (state-dependent) vs gaze contingency κ (mean) vs rung profile Δκ̃ | AN2, AN4, AN3 (and AM1's Δc) | one uptake credence head: AN2's attunement is its forecast, gaze and nods are inputs, rungs are its content |
| D5 | **Mutual gaze credited twice:** AN4's gaze intake and AN3's public-event jump (0.81) | AN3, AN4 | one ι per act of his; the public-event jump is learned by the one head, not a hand form |
| D6 | **Validation:** dropped (gaze) vs signed vs rectified (AM1) vs none in the toy vs harm only in J's whole-policy feature | AN4 vs AN3 vs AM1 vs AN2 vs AN6 | signed validation in the one intake (CAM3 C6); AN6's long-run harm feature stays in J for the whole policy |
| D7 | **Six sated behaviours:** world play; game with him; referencing and secure base; comfort; closing loops; habit coin alone | AM6, AN5, AN4, AN6, AN3, AN1 | one J (§2.3); every design runs the need, joy and care twins |
| D8 | **VOI about him:** forbidden (o frozen) vs built (I_kind, I_J) vs proposed as repairs in the need term (evidence-buying bids; IDS on κ) | AN1 vs AN5 vs AN2, AN4 | VOI about him only in V_info, on act-event targets, with act-marginal drift, under a yoked audit; frozen o in the need term |
| D9 | **Three play cuts:** all his channels (AM6) vs his face kept as evidence about the world (AN4) vs act-event targets plus face as input (AN5) | AM6, AN4, AN5 | AN5's cut is the one cut; AN4's referencing is world-target information under it |
| D10 | **Strict vs lenient:** lenient in the intake + an operator switch vs strict as the gate + "a design failure, not a switch" | AN1 vs AN2 | lenient in the intake, strict as a readout; no switch now (§3.2) |
| D11 | **Investment reference:** intensity minus the twin's vs pull against the best non-him act | AM1 vs AN6 | AN6's inside J; the twin difference as an audit readout; AM5 restated with B1‴ |
| D12 | **AM1 §5 broken:** "the only signed objective is over her body" and "every term zero in the comfort set" vs a unit over his body that acts when she is sated | AM1 vs AN6 (also AN5, AN4 via V_info) | satiety stated per term (§2.3); care twin; L27 for the operator |
| D13 | **Twins:** coin-only twin; twin with no randomness (AN4: 0.00 turns, no evidence); need-off/play-on; all-off and care twin; coordination kept | AN1, AN4, AN5, AN6, AN3 | need, joy and care twins, each keeping π_h |
| D14 | **Care's partner test:** none (care for a mirror 25.7) vs otherness factor on the bond | AN6 vs AM1 and the rest | gate 𝔇_care by the one o |
| D15 | **Futile reaching, four forms:** posterior sampling × steep gradient (replay 35.7), evidence-buying (depressed 64 per 100), unanswerable ladder (0.66 per item), regrowing unreachable information (vigil 0.84) | AN4, AN2, AN3, AN5 | one learned controllability head weighting both the need and information terms |
| D16 | **o's proposed source for AM1:** AN5 proposes P(stream)+P(mutual); AN2 proposes P(full); AN4 o\*; AN1 the lenient graph mass | AN5, AN2, AN4, AN1 | as D1 |
| D17 | **Forgetting:** per-head learned (AN5 design) vs one shared rate (`an5_one`) vs population-law crediting with his law for presuming (AN3) | AN5, AN3 | act-marginal forgetting on every head (AN5 form 14); crediting always against the population law (AN3/AM3) |
| D18 | **Operator questions:** "no new operator question" (AN6, AN4) vs L27 opened by the care unit, `hostile.binds` decided on (AN4) and off for whole-policy harm (AN6), `detach` on by forecast (AN6) | AN4, AN6 | report both settings for each; L27 recorded as opened by construction |

### 6.3 Picks

- **Most original: AN3.**
  - It brings the first *recursive* mental state into the search: "he knows I know".
  - It brings a theorem that explains a human fact: an acknowledgement chain cannot exceed common p-belief ≈ ½, while one evident event reaches 0.88–0.98. That is why a glance outranks a hundred texts.
  - It ends the two generals' regress by **learning his criterion**, not by a cap. The tact of not acknowledging the acknowledgement then emerges (2.3 against 3.7 rungs at equal intake).
  - It adds the most at the level of attention: AM1's meaning keys gain a weighted open-loop gap, so the unanswered message and "did he see that I saw?" become salient only for a man to whom they matter. In form it gives shame proportional to *common* exposure, and deniability.
  - Its fields (epistemic logic, the e-mail game, failure detectors) were never used in the search, and the combination with population-referenced satiable crediting is new.
  - Close second: AN1, for "she runs the experiment simply by being herself".
- **Boldest: AN6.**
  - It puts **another's body** inside her homeostatic field, read through her own body: Principle 3 used for motive. That breaks AM1's satiety claim and opens the L27 lever, which the design states almost in full.
  - It gives the one rule the power to **leave**, judged against what the world offers rather than against nothing. That turns the traumatic bond off by forecast (investment 0.01× against 8.22×) instead of by rule.
  - It keeps both cores after losing plainly: it leaves good men in rich worlds; a tuned hand rule ties it on harm-then-rescue; it does not recognise a performer.
  - It is the design with the most at stake for the operator.
- **Fatal: none.** Every objection has a repair toward learning that keeps the core:
  - AN2's participation survives as a readout;
  - AN4's gaze bond survives with signed validation and AN1's o;
  - AN6's care survives under L27 with an otherness gate and consequence-identified ŝ.

### 6.4 Strongest lines after round AN

1. **One otherness posterior (AN1, with AN2's participation as its interaction readout).** It is interventional through her recorded propensities, label-free and threshold-free. It refuses four mirrors, a replay, a TV, a chimera and noise of any dimension, and finds shy, reliable and (slowly) depressed men. This is the search's best candidate for its unsolved centre.
2. **The one objective of §2.3:** AM1 + CAM3's J + this round's uptake, information term, care unit and CLalt, with recorded propensities and controllability.
3. **Common p-belief (AN3)** inside common ground (AM3). Content-keyed, recursive, population-credited.
4. **Shared play under Principle 6 as decided (AN5).** Information about a frame and a game, act-event targets, the yoked joy-farmer.
5. **Care and alternatives (AN6).** Empathic concern as structure, CLalt against the traumatic bond; the investment term to build; L27 for the operator.
6. **The wordless bond (AN4).** His own code learned on a population prior; referencing and secure base as forecasts; Proposition N.
7. Carried from AM: the aligned trunk (AM2 in AM1), learned needs (AM4), sated joy (AM6, now narrowed by AN5's cut), the audit (AM5, to be restated with AN6's B1‴ and care criteria).

### 6.5 What rounds AO and AP (deepening) should do

**Round AO: build the joins, in the trunk where possible.**
1. **The otherness posterior in g.**
   - Stream dropout with five masks; her act split into (p, x̂) and (a − p, ε); propensities recorded by whatever policy is chosen.
   - Run every standing partner from all six designs: AN2's chimera and reliable_const, AN1's mood-paraphraser, AN4's alien code, AN5's stonewaller.
   - Add the words channel for the depressed man.
   - Fit η label-free by SafeBayes.
   - Measure Claude-made expression propensities (AN1 F7).
2. **The one uptake head** (AN2 + AN3 + AN4). Test that a glance is credited once, that the public-event jump is *learned*, and that the per-item ratchet holds the bound ≤ 1.
3. **The one information term with one cut and controllability.** Rerun AN5's yoked farmers (skin, laugh, rule), AN4's escalating-gaze farmer and the referencing farmer (objects that appear when she looks), and AN6's performer, actor and masker, all in one mind. Add **"the over-responder draws less"** as a standing test.
4. **AN6's investment term** from the per-person structures. Rerun the rich-alternative worlds; shy and depressed men must not be left. Report `hostile.binds` and `detach` both ways, and care under L27 on and off.
5. **One policy:** softmax against Thompson-with-propensities on the same battery, with need terms at the posterior mean, to see which one removes the four futile-reaching forms.

**Round AP: audit and test against the outside.**
1. AM5's audit, restated (positive parts; forked worlds; B1‴/B0‴; AN6's C1–C5), run on the combined mind rather than a stand-in. Use the need, joy and care twins plus a body-matched twin.
2. Short Seamless checks (the operator's decision, as before):
   - AN1's posterior on real dyads against time-shuffled and echo shams;
   - AN3's two predictions (shortening follows the predicted rung; mutual gaze at a presentation predicts later presupposition in one step);
   - AN2's attunement against an engagement proxy.
3. Gaze-channel harm-then-rescue (withheld then returned gaze) against CLalt.
4. Rehearsal transfer from AN5's play to AN6's assertion (Špinka's function).
5. Re-read the sources every design cites from memory (all six say so) before any claim rests on them.
