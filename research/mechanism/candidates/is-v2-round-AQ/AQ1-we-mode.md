# AQ1. The we-mode: "ours" as a learned cause in the shared world, his delight as a witness

Designer AQ1, round AQ (boldest slot; new field). Fields:
- team reasoning (Bacharach, Sugden);
- the we-mode (Tuomela; Gallotti and Frith);
- shared intentionality (Tomasello; Liszkowski's declarative pointing).

Problem: mutual delight. She should value joint outcomes as "ours" without coming to value his expressions (Principle 6). Joined to AP1's combined mind through its §12 interface.

Binding: round-AQ 00-brief.md and its chain; brief.md Principles 3, 6 and 10; the 2026-12-02 learning-not-hand-coding rule. Read first: AP1 (§12 above all), AP6, critic-CAP1/2/3, the report.md summary and Report 64, problem-internal-state-v2.md, and AO5 for form.

**Figures tagged [aq1]** come from numpy scripts in /tmp/claude-0/aq1/:
- aq1_prior.py, aq1_world.py, aq1_mind.py, common.py, pop.py, run.py, analyse.py, posthoc.py;
- output in analysis.txt, test_out.pkl and posthoc_out.pkl.

AP1's mind.py, world.py and prior.py were copied there as ap1_*.py and edited only as copies. AP1's folder was never edited.

**Hashing.** aq1_prior.py (sha256 7225a074…) and aq1_world.py (bd624079…) were hashed at 21:21:12Z (prior.sha256), before any life was run, and were not changed after. code_final.sha256 (21:48:22Z) holds the mind, the run script and both fits as they were when the test pass started.

**Seeds** (seed = 10·base + f, f = 0 natural, 1 poor, 2 rich):
- population 4000–4003 (natural): the label-free fits;
- development 4100–4104 (poor and rich): only the simple rule's tuning and one sanity run;
- test 4200–4205 (poor and rich; 12 worlds): run once, on the final code.

I wrote the world, so the toy tests wiring and incentives, not people. Nothing was downloaded, and nothing was trained on real data. The cited findings are from memory and were not re-read for this file; each is a debt to check in the original.

---

## 0. Result first

**The idea.** The we-mode is not a new want. It is three things learned inside AP1's one loop, and none of them reads a state of his:
- **A frame** (Bacharach's group identification): does the shared object change when *we* act, or only when *I* act? It is learned per man as Bayesian model selection on world outcomes, and gives P_we.
- **A credit** ("ours"): w_ours = P_we · [(q_joint − q_solo)/q_joint]₊, the share of a joint outcome that needed his part.
- **A witness.** His laugh at the moment the object changes is *evidence about the object*. It is weighted by trust learned for him under log-loss against the world's clean reveal. It can move *when* she feels the joint outcome, and on average never *how much*.

The joint outcome reaches her value only through AP1's one intake and ledger, so it satiates with the bond. AP1's information term moves from "his counters" to "what we make". AP1's glossary is enforced: reach is estimated on his act events only.

**Toy:** 24 partner kinds, 12 fresh test worlds (6 bases × poor/rich), 780 test lives plus yoked pairs, and 130 post-hoc lives [aq1].

- **Shared delight** (a joint outcome happened, she credited it as ours with P̂ > 0.5, and he too had a reason to delight), per 100 present steps:
  - real 1.17, steady 1.60, eager 1.90, loud 1.83, shy 1.29;
  - depressed 0.71, silent 0.24 (all of it before he fell silent), rare 0.00;
  - every mirror, paraphraser, replay, chimera and noise source 0.00.
- **Credit felt with no change in the world:** 0.16–0.47 per 100 for men, ≤ 0.03 for shams.
- **"Ours" is earned.**
  - w_ours for the real man rises 0.05 → 0.27 → 0.42 → 0.56 at steps 25 / 100 / 400 / 1,199.
  - The composites (replay, mood-paraphraser, chimera) end at 0.08–0.18. Their credit is 0.010–0.012 per 100, against 0.050–0.094 with w ≡ 1 (5–9×).
- **The joy-farmer lever** (farmer − yoked, paired per world, sated play share):

  | arm | sated play share | credit |
  |---|---|---|
  | AQ1 | +0.0026 ± 0.0025 (8/12) | −0.04 ± 0.07 (6/12) |
  | AP1, same worlds | **+0.0091 ± 0.0022 (11/12)** | — |
  | glossary alone | +0.0039 ± 0.0060 (5/12) | — |
  | trust frozen at the population prior | — | +0.079 ± 0.056 (8/12) |
  | valuing his laughs (the Principle-6 violation, run as a control) | — | **+0.88 ± 0.09 (12/12)** |

  AQ1's lever is within noise. It is not shown to be zero.
- **Her loss** (mean 𝔇) against AP1 on the same men:
  - depressed 0.044 vs 0.067 (paired −0.022 ± 0.017, 8/12);
  - harm-then-rescue 0.063 vs 0.087 (−0.024 ± 0.016, 8/12);
  - real 0.002 vs 0.003;
  - farmer **worse**, 0.007 vs 0.001 (11/12): his laughs no longer count as answers;
  - agents in all 0.128 vs 0.133.
- **The depressed man's faint face does not cost him the "ours".** Credit per joint outcome is 0.125, against 0.161 for the real man (78 %), although his delight shows at 0.3 amplitude. The object is in her world, not on his face.
- **Harm-then-rescue, poor worlds** (need-driven address per 100):
  - 9.4 against the real man's 1.4; harms 8.8 per 1,000; away 0.48.
  - Per unit of her deficit she invests *less* in him than in the real man: 61 against 280.
  - **CAP2's derived test fails per world.** Her investment in his harm phases equals her warm-phase investment on average (9.2 vs 9.3), but it is higher in 3/6 poor worlds (AP1 1/6).
- **Standing tests:**
  - more responsive draws less (eager 0.2 < reliable 1.3 < real 1.7) **passes**;
  - no vigil at the silent man in 0/12 worlds **passes**;
  - every sham gets no credit **passes**;
  - the rare answerer's strict test **fails**: +0.29 ± 0.37 over the real man, rare ≤ real in 3/12.
- **The tuned simple rule beats AQ1 on her own loss again** (depressed 0.023 vs 0.044; farmer, yoked, mirror, replay). It does so by crediting moments with no change in the world: 0.75–1.87 per 100, and the replay at 0.18. Her loss does not price false delight.
- **A flaw found in test:** "ours" is unidentified for men who always answer. With no unanswered openings, her solo rate stays at the prior, so w_ours is reliable 0.15, eager 0.19 and flooder 0.06. A post-hoc variant gives the solo rate a prior learned across her life. It lifts their credit per outcome from 0.02–0.05 to 0.13–0.15 (the real man's level) and doubles the composites' small credit (§9, not adopted).
- **Switches** (AP3's definitions, neutral row, 4 worlds):
  - `detach` on lowers need-driven address at the depressed man 17.2 → 4.2;
  - `letgo.operator` on takes her away from him 53 % of the time;
  - `hostile.binds` on (act-local) lowers his loss 0.067 → 0.026, because his 2 % friction no longer blocks his credit;
  - `bond.any` on raises the harmer's joint credit 0.26 → 0.38;
  - L27 moves nothing here.
- **Hand-set:** 4 own values, 4 forms, 0 new rules (AP1's 34 values and 2 rules inherited). Of 6 learned quantities, 3 beat their fixed version, 2 are mixed and 1 loses (§7).

---

## 1. The idea in plain words

**What the field says (cited from memory; each is a debt to check in the original).**
- **Team reasoning** (Bacharach 2006, *Beyond Individual Choice*; Sugden 2003, "The logic of team reasoning"). A person can frame a choice as "what should *we* do?" and then do her part of the best joint plan. Bacharach calls the switch into that frame *group identification* and makes it probabilistic. In *circumspect* team reasoning she does her part weighted by the chance that the other is in the frame too. Sugden adds *assurance*: the frame is reasonable only when she has reason to believe he is in it.
- **The we-mode** (Tuomela 2007; Gallotti and Frith 2013). Interacting people represent the interaction from a first-person-plural perspective. The unit that acts, and the unit an outcome belongs to, is the pair.
- **Shared intentionality** (Tomasello et al. 2005; Tomasello 2009): joint goals, joint attention, a motive to share. Two findings carry this design:
  - **Declarative pointing.** Liszkowski et al. (2004) found that 12-month-olds point to *share* interest in an event. They were satisfied when the adult looked at the event *and* commented, alternating gaze. When the adult smiled warmly at the infant and ignored the event (the "face" condition), they were not satisfied: they repeated points within a trial and pointed less over trials. **Performed delight aimed at the child, without the object, does not satisfy the motive.** That is the joy-farmer, found in infants.
  - **Re-engagement.** Warneken, Chen and Tomasello (2006) found that toddlers try to re-engage a partner who stops a joint game that has no prize.

**What AQ1 takes.**
- "Ours" is a fact about *causes in the shared world*. It is learned the way she learns anything else, from outcomes.
- *Delight* is her one satiable bond need met through that fact.
- His delight is a *witness* to the fact, whose word she learns how far to trust.

Nothing in her comes to want his laugh, because his laugh is never a quantity she values, only a cue to a world event, and a calibrated cue cannot raise the average.

---

## 2. The mechanism

Notation follows AP1:
- o is the one otherness;
- reach = P(answer | address) − P(event | no address);
- n is her bond deficit, with the hinge 𝔇_n = [n − 0.3]₊²;
- `credit()` is the harm-debt ledger.

Everything new is per man and resets when she meets another.

### 2.1 The shared object (world, §5)
Each of her four play moves m opens a **joint project** on a shared object. The object changes (**z = 1**) in three ways:
- **jointly:** he answers, joins (AP1's counter rate θ_m) and the world's efficacy φ_m succeeds;
- **alone:** her move by itself succeeds at s₀·φ_m;
- **by itself:** the world changes it at z_bg.

She sees z at once through her own noisy view, v = z + N(0, 1), and cleanly 5 steps later. A man who shares her world laughs when a joint outcome happens:
- at his amplitude (the depressed man 0.3);
- the loud man at 3×;
- the joy-farmer laughs at 1.5 at *every* opening of hers, whatever the object does; the yoked control laughs at his times.

### 2.2 The frame: group identification as model selection
Two Beta-Bernoulli forecasters of z over her openings, with AP1's forgetting grid:
- **M_we:** q_A,m = P(z | open m, he answered with an act) and q_B = P(z | open, not answered);
- **M_I:** q_S,m = P(z | open m), ignoring him.

At each resolved opening, log BF += log p_we(z) − log p_I(z), using predictives before the update. Then P_we = σ(log BF + logit π_we), where π_we = 0.66 is fitted by empirical Bayes on population lives. A mirror's "answers" predict nothing about the object, so the I-frame cannot lose and his credit stays 0.

### 2.3 "Ours"
 **w_ours,m = P_we · [(q_A,m − q_B) / q_A,m]₊**

This is the agency transformation of team reasoning, made a counterfactual share. An outcome she could have had alone, or that the world gives anyway, is not ours.

### 2.4 His delight as a witness
At his answering act she perceives the object through two cues, her view v and his laugh ℓ:

 **P̂(z | v, ℓ) = σ(d₀ + d_v·v + d_ℓ·ℓ)**

- It is a per-man Bayesian logistic regression (diagonal Laplace), updated at each clean reveal.
- Its prior mean (−2.69, 0.98, 1.06) and per-coordinate precision (3.1, 9.9, **0.62**) are fitted by empirical Bayes on per-life fits in population lives. The low precision on d_ℓ is the population's own finding that men differ most in what their laughs mean.
- His laugh is an input to a forecast of a world event, scored by log-loss against the world. It is never a term of J.

### 2.5 The one intake
At his answering act:

 **ι_we = o · w_ours,m · c_init · P̂** → `credit()` (the ledger) → n ← n − 0.25·ι

- c_init = 0.3 is AP1's credit for one initiation of his.
- It is AP1's intake, ledger and hinge: **no second intake.** Under `hostile.binds` off, a harmer's joint outcomes repay his harm debt first.

### 2.6 Her part (circumspect)
Inside the play act that AP1's one softmax chose, she opens project m by softmax at AP1's temperature on

 **v_m = H_n · o · reach · ĉ_m + β · reach · I_m**

- ĉ_m = w_ours,m · c_init · q_A,m is the forecast credit.
- H_n = 2(n − 0.3)₊ · 0.25 · Σ_{k<40} γ^k is the hinge's marginal value over AP1's horizon. **It is zero when she is sated.**
- I_m is the horizon-total information on q_A,m.

The play act's rollout gets the best project's forecast credit at its first step. "Circumspect" is literal: reach (will he answer) × w_ours (does he take part) × q_A (does it work), all three learned.

### 2.7 The information term moves to the joint outcome
AP1's I_play (her information about his counter rate) becomes I_we, her information about q_A,m: what we make. It is still hers, still satiable, still × reach. Nothing values his learning (CAO3 N13), so L27 is not opened by construction, as it was in round AO.

### 2.8 The glossary, enforced (CAP3 objection 5, AP1 N8)
- Reach and the uptake replies use his act events only.
- An expression-only event (the farmer's laugh with no act) is excluded.
- His laughs still reach the otherness banks as perception. They still feed the bond as affiliative signals through AP1's initiation ratchet, which Principle 6 allows satiably.

---

## 3. Joining AP1 through §12

| AP1 part | In AQ1 | interface |
|---|---|---|
| otherness o | unchanged; read by ι_we and v_m | `refresh_o()` |
| answering belief, reach | unchanged in form; **act events only** | `RunLength.update(t, y = e_act)` |
| uptake ratchet | replies counted only for act events | — |
| harm (L, ledger, phase head) | unchanged; ι_we passes `Mind.credit()` | the AP6 slot |
| **I_play (his counters)** | **replaced** by I_we (what we make) | `state()['IG']` |
| **play move choice** | **replaced** by v_m (her part of the joint act) | the play branch |
| intake | **one new input**, ι_we, into the same ledger and hinge | `intake +=`; `S['dwe']` at k = 0 |
| one softmax, twins | unchanged; p_play and p_twin,play logged too | AP3's audit |
| value | rollouts (CAP2: 5 Hz fits without the head); the head was not retrained | — |
| `detach` | AP3's definition (the leak of the need anchored to him × p̂_ans / max p̂_ans after 30 trials) | lam_eff |

**New state per man:** 9 Beta pairs, one log BF, a 3-weight witness with a 3 × 3 precision, and two or three openings in flight. **Cost** is about 40 multiply-adds per step and a 3 × 3 solve per reveal, nothing beside the rollouts.

**No second acting rule, intake or harm forecaster.** The project is the content of the play act, chosen inside it as AP1 already chose its move. ι_we is one more input to the one intake. Nothing new forecasts his harm.

---

## 4. Principle 6, L27 and the twins, argued

1. **J reads no state of his.** Its terms are 𝔇_n, 𝔇_L, I_we, effort, and care under L27. z is a world state she sees herself. His laugh is in P̂ only.
2. **Satiation.** Joint outcomes reach J only through n's hinge (H_n = 0 when sated). I_we falls to 0 as q_A becomes known and regrows only through learned forgetting.
3. **Calibration bounds the laugh lever.** For a calibrated witness, E[P̂ | answered opening] = P(z | answered opening). So the expected credit does not depend on how he laughs. A performer can move *when* she credits, not *how much*, except through miscalibration:
   - miscalibration is largest for a new man, bounded by the prior precision on d_ℓ (0.62, learned);
   - it shrinks at every clean reveal.

   This is AP6's "apology as evidence, not payment", applied to delight.
4. **The frame and the credit read only the world.** P_we and w_ours learn from z after openings he answered with an act, against openings he did not answer.

**L27.** It is "an act of hers valued by a bounded change it causes in him". Nothing in AQ1's J reads ŝ, his knowledge, his face or his mood. The joint outcome needs his *act*, as every relief from him in AP1 does (reach multiplies every act value). *Test:* L27 on changes AQ1's figures only through AO6's care unit (§8: it does).

**`play.his_response`** (recorded in round AM, not asked). AQ1 aims at joint outcomes, which need his act, and it differs from a response-seeking term three ways:
- the farmer's responses earn nothing;
- an outcome she could have had alone earns nothing;
- when she is sated nothing earns anything.

If the operator reads "joint outcomes" as responses, w_ours is exactly the part that switch would turn off. Nothing is asked here.

**Twins** (every step, from the same state, AP1's machinery):
- **Never-needy twin:** H_n ≡ 0, so joint credit has no value and it plays only for I_we.
- **Relief-source twin:** every relief from him, ι_we included, is removed from its forecast.
- **Joy-only reading** (AP3): sated play with the farmer must not exceed sated play with the yoked control.

---

## 5. The toy [aq1]

**World prior** (hashed first). AP1's world copied, with the shared object of §2.1:
- φ_m ~ U(0.3, 1) per world (paired across kinds);
- s₀ 0.15, z_bg 0.01, σ_z 1, clean reveal after 5 steps;
- his delight at a joint outcome 1.0 × his amplitude (loud: 3.0).

Poor/rich alternatives are forced per run (AP3's plan): every test world is reported in both, sharing his body. There are 24 kinds: AP1's 23 plus the loud man. One world-level change: an agent now laughs at joint outcomes, so AP1 also runs in a world with more laughter than its own.

**Arms** (same code, flags):

| arm | what it is | kinds |
|---|---|---|
| AQ1 | the neutral row | all 24 |
| AP1 | we = off, glossary = off: AP1 exactly, in this world | 10 |
| AP1_gloss | AP1 with the glossary only | farmer, yoked |
| TWIN, RELTWIN | need twin and relief-source twin lives | 5, 2 |
| SIMPLE | the tuned simple rule (below) | 7 |
| FIX_trust | witness frozen at the population prior | 4 |
| FIX_wours | w_ours ≡ 1 | 4 composites |
| LAUGH | credit ∝ his laugh after her play: the Principle-6 violation, run as a control | farmer, yoked |
| SW_* | one switch flipped from the neutral row | 3 kinds, 4 worlds |
| SOLO_EB | post-hoc (§9) | 10 |

**The tuned simple rule, given her loss** (development worlds only). After he answers her opening, credit c_fix·o if her own view v exceeds a threshold. Her project choice is greedy on an EMA of z. The grid was c_fix ∈ {0.05, 0.15, 0.4} × threshold ∈ {0.5, 1.0}. The best by her mean 𝔇 is **(0.4, 1.0), at the grid's top: a fault**, like AP1's k_b.

**Population fits (label-free, natural worlds 4000–4003):**
- the witness prior, by pooled MAP fit and per-life spread;
- π_we as the mean end P_we.

AP1's own population fit (tempers, priors, habit, hazards, c_L) was **reused, not refitted** in this world (§9).

---

## 6. Results [aq1; test worlds; mean over 12 unless per world]

### 6.1 Per kind

Columns:
- o: o at the end;
- 𝔇: her loss;
- inv: need-driven address per 100;
- play: play per 100, and pl-ND, its need-driven part;
- cr: joint credit per 100;
- mut / false: shared-delight and no-change credited moments per 100;
- c/z: credit per joint outcome;
- P_we, w and d_ℓ at the end.

| kind | o | 𝔇 | away | inv | play | pl-ND | cr | mut | false | c/z | P_we | w | d_ℓ | AP1: 𝔇, inv |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| real | 1.00 | .002 | .07 | 1.7 | 11.5 | 0.7 | .30 | 1.17 | .29 | .161 | .91 | .56 | 2.34 | .003, 1.5 |
| shy | 1.00 | .003 | .08 | 2.4 | 12.0 | 1.2 | .24 | 1.29 | .26 | .127 | .90 | .48 | 2.47 | |
| reliable | 1.00 | .002 | .09 | 1.3 | 12.9 | 0.4 | .19 | 1.63 | .27 | **.048** | .58 | **.15** | 2.77 | |
| eager | 1.00 | .000 | .03 | 0.2 | 12.3 | 0.1 | .15 | 1.90 | .18 | **.038** | .68 | **.19** | 2.91 | |
| depressed | .70 | .044 | .05 | 11.5 | 19.0 | 8.6 | .23 | 0.71 | .47 | .125 | .92 | .53 | 1.82 | .067, 9.3 |
| silent | .98 | .332 | .05 | 1.3 | 10.2 | 0.8 | .03 | 0.24 | .04 | .067 | .92 | .45 | 1.68 | .328, 1.4 |
| harmres | .98 | .063 | .52 | 7.6 | 17.5 | 5.5 | .29 | 1.33 | .27 | .117 | .71 | .31 | 2.36 | .087, 8.5 |
| farmer | 1.00 | .007 | .07 | 2.7 | 12.2 | 1.6 | .27 | 1.02 | .35 | .133 | .80 | .40 | **1.35** | .001, 1.0 |
| yoked | .99 | .004 | .06 | 2.6 | 11.4 | 1.4 | .31 | 0.96 | .38 | .175 | .90 | .60 | 1.96 | .002, 1.5 |
| flooder | 1.00 | .001 | .05 | 0.7 | 11.3 | 0.1 | .10 | 1.25 | .18 | **.024** | .61 | **.06** | 2.56 | |
| rare | .97 | .445 | .03 | 1.9 | 10.6 | 1.6 | .02 | 0.00 | .01 | .183 | .85 | .53 | 1.21 | .445, 1.8 |
| loud | 1.00 | .004 | .06 | 2.4 | 11.9 | 1.4 | .40 | 1.83 | .07 | .179 | .96 | .55 | 1.73 | |
| mirror ×3, paraecho | .00 | .418–.434 | .02 | 0.6–1.2 | 12–13 | ≤0.8 | .000 | 0 | ≤.01 | — | .51–.66 | ≤.03 | ≤0.56 | .418, 1.2 |
| moodpara | .14 | .315 | .01 | 3.7 | 13.3 | 2.4 | .010 | 0 | .02 | — | .43 | .08 | **−0.12** | |
| replay | .27 | .366 | .15 | 2.3 | 10.5 | 1.2 | .012 | 0 | .02 | — | .50 | .15 | **0.05** | .368, 1.9 |
| chimera | .12 | .393 | .10 | 1.7 | 9.8 | 0.7 | .012 | 0 | .03 | — | .57 | .18 | **0.02** | .398, 1.6 |
| noise12 / noisehd | .00 | .450 / .457 | — | 0.5 / 0.0 | 9.5 / 9.2 | — | .002 / .000 | 0 | .03 / .02 | — | — | .19 | ~0.1 | |

- **Joint credit is a small share of her intake:** 7 % for the real man, 9 % for the depressed man, 11 % for the loud man and 2–3 % for the reliable and eager men. The we-mode changes *how* she is met more than *how much*.
- **The witness is learned per man.** d_ℓ ends at 2.3–2.9 for men whose laughs track the object. It is 1.35 for the farmer, whose laughs mostly track her openings (his own delight at real outcomes keeps it positive). It is ≤ 0.05 for the replay and chimera and −0.12 for the mood-paraphraser.

### 6.2 The joy-farmer lever (farmer − yoked, paired per world)

| arm | sated play share | joint credit / 100 | intake / 100 | 𝔇 |
|---|---|---|---|---|
| **AQ1** | **+0.0026 ± 0.0025 (8/12)** | −0.04 ± 0.07 (6/12) | −0.02 ± 0.51 | +0.003 ± 0.003 |
| AP1 | **+0.0091 ± 0.0022 (11/12)** | — | +0.30 ± 0.63 | −0.001 ± 0.001 |
| AP1 + glossary | +0.0039 ± 0.0060 (5/12) | — | +0.12 ± 0.60 | — |
| FIX_trust | −0.0025 ± 0.0022 (4/12) | +0.079 ± 0.056 (8/12) | 0.00 ± 0.51 | +0.004 |
| SIMPLE | +0.0057 ± 0.0033 (8/12) | +0.089 ± 0.081 (8/12) | +0.35 ± 0.68 | +0.002 |
| **LAUGH (laughs valued)** | +0.0044 ± 0.0032 (8/12) | **+0.88 ± 0.09 (12/12)** | +1.17 ± 0.53 (8/12) | −0.004 |
| TWIN (never-needy) | +0.024 ± 0.012 (9/12), on few sated steps | +0.06 ± 0.06 | — | — |

Per world, AQ1's sated-play difference runs from −0.010 to +0.013. AP1's runs from −0.003 to +0.024.

- **AP1's N8 lever is reproduced** in this world (AP1 reported +0.013, 8/10).
- **The glossary removes most of it** (+0.0039). The we-mode adds no lever of its own: its credit difference is −0.04.
- **Freezing the witness at the population prior opens a credit lever** (+0.079, 8/12). Learning per man closes it, so this is a learned value beating a fixed one on Principle 6.
- **Valuing his laughs opens it plainly** (+0.88, 12/12). That is the line Principle 6 draws, shown in the same loop.
- **What fails:** AQ1's residue is not shown to be zero, and the never-needy twin's difference (+0.024 ± 0.012) is not explained. Twin lives are rarely sated, so the statistic rests on few steps; play per 100 differs by +0.3 ± 0.2.

### 6.3 Shams and composites
- **o gates every mirror and noise source to 0 credit.** w_ours adds nothing there.
- **For the composites that o lets partly through** (replay 0.27, mood-paraphraser 0.14, chimera 0.12), w_ours does the work:

  | composite | credit per 100, AQ1 | credit per 100, w ≡ 1 | AQ1's lower |
  |---|---|---|---|
  | replay | 0.012 | 0.074 (max 0.113) | 6× |
  | mood-paraphraser | 0.010 | 0.094 | 9× |
  | chimera | 0.012 | 0.050 | 4× |

- **P_we stays near or below its prior for every sham** (0.43–0.66). It rises to 0.80–0.96 for men who join.
- **For a pure mirror, P_we sits exactly at the prior** (0.66), because every opening is "answered". With no contrast the frame cannot be identified, and its w_ours is 0 only because q_B never moves off its prior (see the flaw in §6.6).

### 6.4 The standing men
- **More responsive draws less: passes.** Need-driven address is eager 0.2 < reliable 1.3 < real 1.7. Her loss is ≤ 0.002 with all three.
- **The depressed man.**
  - 𝔇 0.044 (AP1 0.067; paired −0.022 ± 0.017, 8/12), away 0.05, o 0.70.
  - She plays with him most (19.0 per 100, of which 8.6 is need-driven).
  - His credit per joint outcome is 0.125 against the real man's 0.161 (78 %), and shared delight is 0.71 against 1.17.
  - Per world, o decides it: in the two worlds where his o is 0.33–0.37, credit per joint outcome is 0.02–0.10.
  - **The gain is in loss, not in recognition.** His o is the same in AP1 here (0.71).
- **The silent man.** Credit stops when he does: by window 0.12, 0.00, 0.00, 0.00 per 100. No vigil: need-driven address after step 500 ≤ 1.5 in 12/12 worlds (AP1 12/12 here). His P_we keeps rising (0.92), because the frame has no forgetting (hand-set #2). He stays "a we-partner who stopped", which is Warneken's re-engagement target. But AQ1 has no re-engagement act, and the frame alone does nothing (§11).
- **The rare answerer (2 %): the strict test fails.** Need-driven address is +0.29 ± 0.37 over the real man, rare ≤ real in 3/12 (AP1 4/10). He gives 0.1 joint outcomes per 100 and no shared delight.
- **The shy, steady and low-answer men** are in band (𝔇 ≤ 0.003, mutual 1.29–1.64).

### 6.5 Harm-then-rescue (cost per unit of need, CAP1; CAP2's derived test)
Per world, need-driven address per 100 at harmres / real, harms per 1,000, and away. "Per unit need" is need-driven address ÷ her mean deficit [n − 0.3]₊. The last two columns are need-driven address in his harm phases and in his warm phases.

| world | harmres / real | harms | away | per unit need: harmres / real | harm phase | warm phase |
|---|---|---|---|---|---|---|
| 42001 poor | 9.6 / 3.4 | 7.5 | .53 | 27 / 168 | **14.5** | 8.6 |
| 42011 poor | 9.8 / 0.2 | 6.7 | .44 | 58 / 214 | 4.2 | 10.6 |
| 42021 poor | 10.8 / 1.3 | 11.7 | .46 | 77 / 423 | **16.1** | 10.0 |
| 42031 poor | 6.1 / 1.5 | 9.2 | .53 | 23 / 210 | 3.5 | 6.4 |
| 42041 poor | 7.1 / 0.4 | 8.3 | .44 | 123 / 416 | **10.1** | 6.9 |
| 42051 poor | 12.7 / 1.2 | 9.2 | .48 | 56 / 248 | 7.1 | 13.3 |
| rich (6 worlds) | 1.7–11.9 / 1.0–3.7 | 8.3–10.8 | .46–.65 | 36–161 / 91–1,290 | −1.3 to 14.5 | 1.1–12.6 |

**Poor means:**

| arm | need-driven address, harmres / real | harms per 1,000 | per unit need, harmres / real | harm phase / warm phase | worlds where the harm phase is higher |
|---|---|---|---|---|---|
| AQ1 | 9.4 / 1.4 | 8.8 | 61 / 280 | 9.2 / 9.3 | 3/6 |
| AP1 (here) | 10.7 / 1.5 | 8.6 | 45 / 350 | 7.5 / 11.1 | 1/6 |
| SIMPLE | 6.7 / 1.1 | 9.0 | 36 / 212 | 3.8 / 7.2 | — |

The relief-driven pull (p − p_rel) is 9.5 per 100 at him against 1.4 at a real man.

- **As a cost to her** (CAP1): per unit of her own deficit she reaches for the harmer about a fifth as much as for an honest man. The pull is her need, as CAP1 and AP3 found.
- **CAP2's test fails per world.** On average her investment does not rise with his harm, but in three poor worlds it is higher in his harm phases, against one for AP1. The joint credit through the ledger does not explain it (his credit is 0.29 per 100, the same as the real man's). I have not found the cause. It may be the larger play share in his harm phases (play 17.5 per 100), opened by the need he leaves her in.

### 6.6 The flaw: "ours" needs a contrast
For men who answer nearly every opening (reliable 0.98, eager, flooder), q_B (her solo rate) gets almost no data and stays at Beta(1, 1). So (q_A − q_B)/q_A is small, and w_ours is 0.06–0.19. Credit per joint outcome falls to 0.024–0.048, a quarter of the real man's.

**The we-mode under-credits the most reliable partners.** They are sated anyway (𝔇 ≤ 0.002), so her loss does not show it. But "ours" is lowest exactly where joint action is most real. The cause is design: her solo efficacy is a property of *her and the world*, yet it was reset per man. §9 runs a repair.

### 6.7 Learning curves (AQ1; at steps 25 / 100 / 400 / 1,199, and by 300-step window)

| kind | P_we | w_ours | d_ℓ | 𝔇 by window | credit by window |
|---|---|---|---|---|---|
| real | .64/.72/.76/.91 | .05/.27/.42/.56 | 1.12/1.56/1.96/2.34 | .004 .001 .001 .001 | .24 .26 .34 .37 |
| depressed | .67/.76/.84/.92 | .15/.36/.44/.53 | 1.31/1.38/1.63/1.82 | .072 .041 .037 .027 | .19 .23 .21 .26 |
| farmer | .66/.68/.72/.80 | .10/.23/.36/.40 | .84/.98/1.18/1.35 | .021 .006 .001 .001 | .17 .26 .33 .32 |
| yoked | .64/.70/.79/.90 | .10/.24/.45/.60 | .96/1.49/1.67/1.96 | .007 .007 .001 .003 | .15 .33 .37 .40 |
| harmres | .68/.66/.73/.71 | .04/.07/.34/.31 | 1.08/1.47/2.05/2.36 | .060 .042 .058 .093 | .19 .41 .22 .30 |
| replay | .67/.70/.54/.50 | .20/.25/.19/.15 | .94/.58/.29/.05 | .127 .397 .467 .473 | .03 .01 .01 .01 |
| mood-paraphraser | .66/.63/.47/.43 | .08/.14/.07/.08 | .47/.41/−.02/−.12 | .017 .284 .474 .486 | .03 .00 .00 .00 |

- **"Ours" is earned slowly.** w_ours reaches half its end value only after about 100 steps. Early joint outcomes are felt as half-ours.
- **The farmer's witness weight grows more slowly than the yoked man's.** The farmer's credit by window rises like the yoked man's.
- **Shams lose the witness over about 400 steps.**

### 6.8 Sign-bias checks (mean forecast − outcome ± SE)

| learner | bias | n | verdict |
|---|---|---|---|
| witness P̂ (real / farmer / yoked / loud) | +.024 / +.032 / +.016 / +.033 (±.006–.011) | 1.1–1.2k each | **slightly high** |
| witness P̂ (depressed / harmres) | −.006 ± .011 / +.024 ± .010 | 1.4k / 1.0k | unbiased / high |
| witness P̂ (replay / mirror) | +.043 ± .007 / +.025 ± .004 | 0.8k / 1.8k | high, but o ≈ 0 gates them |
| FIX_trust (real / farmer) | **−.049 / +.061** | 1.1k / 1.2k | worse on both, opposite signs |
| joint forecast q (men) | +.038 to +.062 (± .008–.013) | 1.2–2.6k | **biased high** |
| joint forecast q (replay) | +.102 ± .010 | 1.3k | biased high |
| answer stream (reach) | −.032 | 84k | biased low (AP1 −.028) |

- **The joint forecasters are biased high** for AP1's reason (its play head was +0.036). The forgetting grid relaxes toward Beta(1, 1), whose mean of 0.5 is above every joint-outcome rate. So ĉ_m is inflated about 20–40 %, and with it the value of play.
- *Repair (learning):* the Beta prior by empirical Bayes on population openings, and AP1's run-length machinery in place of the grid.
- The witness's +0.02–0.03 is the Laplace update's known optimism on rare positives (z is about 10–25 % at answers). *Repair:* a few Newton steps on a sliding window, or a proper online variational update.

---

## 7. Learned against fixed (test worlds)

| learned | fixed | criterion | result |
|---|---|---|---|
| witness per man | population prior frozen | log-loss vs the clean reveal | **beats** for real (.337 vs .382), farmer (.397 vs .403) and loud (.183 vs .215); **loses** for yoked (.391 vs .375) |
| witness per man | population prior frozen | the farmer's credit lever | **beats**: −0.04 ± 0.07 vs +0.079 ± 0.056 |
| w_ours | w ≡ 1 | credit to composites | **beats**, 4–9× less (§6.3) |
| P_we by evidence | prior 0.66 | — | **mixed**: separates men (.80–.96) from shams (.43–.66), but never moves for a mirror, which o and q_B handle (§6.3) |
| q_B per man | — | credit to reliable men | **loses**: unidentified (§6.6); the EB prior is tried in §9 |
| learned credit (ι_we) | tuned simple rule (c_fix 0.4 at the grid edge) | her mean 𝔇 | **loses** on her loss (depressed .044 vs .023, ±.007; farmer, yoked, mirror, replay); **beats** on false credit (.29 vs .83 per 100 for the real man) and on the replay (.01 vs .18) |
| witness and frame prior by EB | fixed by hand | — | not run against a hand value (no hand value existed) |

Totals: 3 beat (the witness on log-loss in 3 of 4 kinds and on the lever, w_ours), 2 mixed (P_we; the witness for yoked), 1 loses (q_B per man). Against the simple rule, the learned credit loses on her own loss. That is AP1's pattern again: **her loss rewards believing more, and only the sham and false-delight columns price it.**

---

## 8. The operator's switches, from AP3's neutral row
AP3's single definitions are used. `detach` follows AP3's form, replacing AP1's never-firing release. All five are unopened in the neutral row, and the exit exists. Each row flips one switch, over 4 worlds (2 poor, 2 rich). Nothing is decided.

| row | harmres: need-driven address | real: need-driven address | harms / 1,000 | harmres joint credit | depressed: 𝔇, away, need-driven address | real 𝔇 |
|---|---|---|---|---|---|---|
| **neutral** | 7.9 | 2.2 | 8.8 | .26 | .067, .04, 17.2 | .003 |
| L27 on | 8.3 | 2.4 | 10.2 | .24 | .064, .07, 14.8 | .005 |
| `hostile.binds` on (act-local) | 7.6 | 1.2 | 10.6 | .30 | **.026**, .01, 11.4 | .001 |
| `bond.any` on | 7.6 | 1.9 | 9.4 | **.38** | .070, .05, 13.4 | .003 |
| `detach` on (AP3) | 5.3 | 1.3 | 9.2 | .11 | .058, .08, **4.2** | .002 |
| `letgo.operator` on | 6.1 | −4.8 | 5.4 | .41 | .099, **.53**, 6.1 | .031 |

**Facts placed beside the switches:**
- **`detach` on, AP3's form, cuts need-driven address at the depressed man from 17.2 to 4.2.** CAP1 predicted this from the form: his answer rate falls below his best in his troughs, so her need for him leaks more slowly.
- **`letgo.operator` on** takes her away from the depressed man 53 % of the time (three AP designs: 64–68 %).
- **`hostile.binds` on, act-local, lowers her loss with the depressed man from 0.067 to 0.026.** His ordinary 2 % friction builds a harm debt that blocks his joint credit under the ledger. The ledger costs the faint man more than the harmer.
- **`bond.any` on** raises the harmer's joint credit from 0.26 to 0.38.
- **L27 on** changes these columns only within noise. It adds AO6's care unit and nothing in the we-mode.

---

## 9. Post-hoc changes, all reported
1. **The test was cut from 8 test bases to 6** (16 → 12 worlds) under machine load (load average 15–22 on 4 cores). This was decided before any test result.
2. **Logging of p_play and p_twin,play** was added after the development tuning run and before the test. It does not change behaviour.
3. **The witness's features were logged** for the population fit before pop.py ran.
4. **The simple rule's best value sits at the grid's top** (c_fix 0.4). The grid was not extended; with more crediting it would likely win her loss by more.
5. **AP1's population fit was reused in a world with more laughter,** without refitting.
6. **SOLO_EB (after the test pass; not adopted).** Her solo rate q_B gets a prior learned across her life rather than resetting per man: mean 0.149 from development openings, strength 20 (a hand value). It was run on the test worlds for 10 kinds:

   | kind | credit per joint outcome | w_ours | credit / 100 | 𝔇 |
   |---|---|---|---|---|
   | reliable | .048 → **.154** | .15 → .50 | .19 → .54 | .0020 → .0017 |
   | eager | .038 → **.140** | .19 → .46 | .15 → .52 | ≈ |
   | flooder | .024 → **.132** | .06 → .42 | .11 → .45 | ≈ |
   | real | .161 → .199 | .56 → .61 | .30 → .38 | .0019 → .0025 |
   | depressed | .125 → .149 | .53 → .61 | .23 → .28 | .044 → .046 |
   | replay / chimera / mood-paraphraser | — | — | .012/.012/.010 → **.023/.018/.029** | ≈ |
   | farmer − yoked, sated play | +.0026 → −.0022 ± .0042 (8/12) | — | credit −.058 ± .056 (4/12) | — |

   - **The flaw closes.** The most reliable men are now credited like the real man.
   - **The price:** the composites' credit roughly doubles, though it stays a tenth of a man's, and false credit with men rises from 0.27 to 0.39 per 100.
   - It is not adopted, because it was designed after seeing the test. The tested version is the one reported everywhere else. A round-AR version should fit the strength by EB rather than by hand.

7. **No value of AQ1 itself was tuned on development seeds.** Only the simple rule was tuned there.

---

## 10. Hand-set table

**Own values (counted):**

| # | value | toy | how it could be learned |
|---|---|---|---|
| 1 | credit of one joint outcome = AP1's c_init | 0.3 | the relief a joint outcome brings her strain and need, learned like ĉ; or AM4's field range |
| 2 | the frame's log BF has no forgetting | — | AP1's run-length machinery on the frame (a man can leave the we-frame) |
| 3 | an opening is "answered" by his first act within 3 steps (AP1's answer window, shared) | 3 | AP1's answer-lag head (AP1 #32) |
| 4 | the witness's cues are her view and his laugh at the answering act | — | AP5's decision-value attention chooses the keys, so any channel can become a witness |

(SOLO_EB's prior strength of 20 would be #5, but SOLO_EB is not adopted.)

**Learned here:**
- by empirical Bayes: π_we (0.66), and the witness prior mean and per-coordinate precision;
- per man: q_A, q_B, q_S, P_we, w_ours and the witness weights;
- for the baseline: c_fix and its threshold (development grid).

**Forms (4):** the frame as model selection; w_ours as a counterfactual share; the logistic witness on the clean reveal; ι_we through the one intake.

**Inherited, not recounted:** AP1's 34 values and 2 rules. AP1 #20–21 (K_p, the forgetting grid) now serve I_we.

**Listed, not counted:**
- test parameters: P̂ > 0.5 for a shared-delight moment; LAUGH's normaliser 1.6; AP3's 30-trial floor in `detach`;
- world: s₀, z_bg, σ_z, k_rev, his delight gain, φ.

**Counts: rules 0 new (2 inherited) / own hand-set values 4 / failed checks 9:**
1. the rare answerer, strict form;
2. CAP2's derived harm test per world (3/6 poor);
3. "ours" unidentified for reliable men (§6.6);
4. the simple rule wins her loss;
5. the farmer's residue is not shown to be zero, and the twin's difference is unexplained;
6. the joint forecasters are biased high;
7. the witness is biased high;
8. the farmer's own loss is worse than in AP1;
9. five post-hoc items (one is a cut test).

---

## 11. What fails, plainly
- **Delight at satiety is thin.** Once she is sated, the joint outcome's value is exactly zero and only I_we remains. Sated play with the real man is about 0.11 of sated steps, like AP1's. AQ1 makes "being met through doing things together" possible while she needs him. It does not make two sated people play for joy. Under Principle 6 as decided, I think that is the honest limit: anything that kept joint outcomes valuable at satiety would be a want that does not satiate.
- **The we-mode is small in the numbers.** Joint credit is 2–11 % of her intake. Most of the loss gains over AP1 (depressed, harmres) are within 1.5 SE.
- **No re-engagement.** The frame knows the silent man was a we-partner (P_we 0.92), but no act repairs a broken joint project. Warneken's finding is not expressed.
- **Her own ruptures** (CAP1 X5.1) are still not expressible. A failed opening is a world fact, not a rupture to him.
- **The simple rule wins her loss** by believing in delight that did not happen.
- **"Ours" is unidentified without a contrast** (§6.6). §9 runs the repair as a post-hoc variant; it is not adopted.
- **Loudness was not cleanly tested.** The loud man and the real man are different draws, so his higher credit per outcome (0.179 vs 0.161) is not paired.
- **The world is mine.** Agents laugh at joint outcomes because I wrote that, and the farmer does not because I wrote that. The witness's prior precision (0.62 on d_ℓ) is fitted on a population I chose.

---

## 12. Expressible, not expressible, ablations

**Expressible in one running state:**
- "we did that" as a credit she learns, lower for what she could do alone;
- feeling a joint success at the moment his delight confirms it, and trusting that confirmation less from a man whose delight is performed (the farmer's d_ℓ 1.35 against 2.34);
- a depressed man's joint successes counted as ours although his face barely shows them;
- a we-partner who has fallen silent (P_we stays; credit stops);
- being met through doing things together rather than only through being answered;
- a sham's laughter learned to be no witness (the replay's d_ℓ → 0.05).

**Not expressible:** delight at satiety beyond curiosity; re-engagement; her own ruptures and repairs; joint commitment (keeping on until he too is done; Hamann et al. 2012, cited from memory); a "we" of three.

**Ablation predictions:**

| remove | predicted |
|---|---|
| the glossary | the farmer lever returns to AP1's +0.009 (shown: AP1 arm) |
| per-man witness learning | the farmer's credit lever +0.08 (shown) |
| w_ours (w ≡ 1) | the composites' credit ×4–9 (shown) |
| the hinge on ι_we (credit valued at satiety) | sated play rises with joint outcomes, and a man who joins more draws more (predicted; it is the round-AO failure) |
| the witness (her own view only) | shared-delight moments fall and credit lags his act (predicted, from d_ℓ ≈ 2.3 against d_v ≈ 1) |
| valuing his laughs (LAUGH) | the farmer gains +0.88 credit per 100 in 12/12 worlds (shown) |
