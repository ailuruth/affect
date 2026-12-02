# AN5. Play signals: a jointly kept frame whose value is the frame and what is learned in it, never his face

Designer AN5, round AN (new direction), 2026-12-02. Field new to the search: **play ethology**. Metacommunication, "this is play" (Bateson 1955/1972); the canid play bow as punctuation (Bekoff 1995; Bekoff and Allen 1998); role reversal and self-handicapping in rough-and-tumble play (Aldis 1975; Pellis and Pellis 1998, 2009); Burghardt's five criteria (2005), whose fifth, the "relaxed field", says play happens when the animal is fed, safe and well; play as training for the unexpected (Špinka, Newberry and Bekoff 2001). I cite these from memory and did not re-read them for this file. Binding: round-AN 00-brief.md and its chain; brief.md Principles, Principle 6 first; the 2026-12-02 learning-not-hand-coding rule. I read AM1, AM6 and CAM1–3, and opened no other round-AN design. Figures tagged **[an5]** come from numpy toys in /tmp/claude-0/an5/ (prior.py, toy.py, exp.py, exp7.py, exp8.py, analyze.py). prior.py was written before any run and never changed. The world and its constants are mine, so the toy tests wiring and the Principle-6 argument, not people. Nothing has been trained on Seamless.

**Result first.**
- **Core.** Play is a **frame**: a context region of AM1's one predictor g that both partners keep up with signals. Inside the frame, rough acts mean something else (a nip is not a bite). What play is worth to her is **information**, and only three kinds of it, all satiable:
  1. whether there is a mutual player at all, a posterior over partner kinds;
  2. what the signals mean;
  3. the game's structure: his *moves* given hers, read from AM1's act-event heads.

  His expression channels are never a target. Structural change in him is forecast act-marginally. The mutuality posterior gates the third term and is sampled once per bout.
- **Toy, standing tests** (10 seeds, 4,000 steps, sated) [an5, design = `an5_nohaz`, see below]:
  - **Who she plays with.** In her first 1,000 steps her play share is 0.56–0.58 with real, shy and reliable men, 0.27–0.30 with mirrors, and 0.11 with replay and noise.
  - **Learning.** By step 1,000 the mutuality posterior is 1.00 for every person kind, 0.00–0.01 for every sham, and 1.00 for the depressed man.
  - **At satiety** (last 2,000 steps): 0.043–0.055 with persons, 0.12 → 0.08 with the depressed man, and 0.030–0.040 with shams (ε alone is 0.03; AM6 is 0.029).
  - **Telling persons from shams.** The label-free posterior gives AUC 0.93 at 250 steps and 1.00 by 1,000. AM1's initiative × contingency readout gives 0.74–0.86 and never separates the shy man (0.58–0.82). A supervised logistic baseline on the same stream gives 1.00 from step 250.
- **Joy-farmer** (6 seeds, against a yoked twin; whole-run play share):
  - re-skinning his face: lever −0.008 ± 0.016;
  - flooding play faces and laughs: +0.014 ± 0.018;
  - inventing genuinely new rules whenever she winds down: −0.017 ± 0.020.

  The forbidden "smile" learner (value = his play face) and AM6's error-seeker are at 0.96–0.98 play share against every partner, noise included.
- **Turn balance is learned, not set.** Her lead share comes out of the information in each role alone: 0.44–0.46 with real, shy and reliable men, 0.57 with the depressed man, who rarely leads. A hand-set 50:50 rule ties it or loses (structure error 0.128–0.215 against 0.104–0.216 in the same 6 seeds).
- **Failures, reported as found** (§5):
  1. My first acting term, a learned forecast of his quitting that would have taught self-handicapping, made frames 1.8 steps long and opened a farmer lever of +0.092 ± 0.027. It is dropped; the design is the version without it.
  2. **A stonewaller who stays present and never answers draws a vigil.** Play share rises to 0.84, then 0.68. One shared forgetting rate shrinks it but does not remove it (§5).
  3. The depressed man is played with *more* than a real man at satiety.
  4. Four repairs were made after seeing runs (§5).
- **One forgetting rate for every head** (§4.5) shrinks the stonewaller's vigil to 0.74 → 0.37, but lets shams back in (mirrors 0.07–0.11 late); not adopted.
- **Hand-set:** 0 new rules; 4 forms; 7 own design numbers; 8 more in the toy only (§6).

---

## 0. In plain words

Play ethology gives one idea the search has not used. **Play is not a behaviour aimed at the partner's reaction. It is a frame two animals keep up together, by signals about how to read their other acts.**
- A dog bows, and the bite that follows is read as play (Bekoff). Bateson's point: the bow says "these actions do not denote what the actions they stand for would denote".
- The frame survives only if both keep it up, so the stronger animal self-handicaps and the two swap roles (Pellis).
- Play happens when needs are quiet (Burghardt's relaxed field). It rehearses acts that would be costly in earnest: biting, fleeing, pinning, being pinned (Špinka et al.).

So AN5 lets her play *with him* while sated, which AM6 could not. What she gets from play is never his laugh. She gets what the frame lets them both learn:
- **that there is a mutual player**;
- **what the signals mean**;
- **how the game goes**: when he yields, when he counters, and how that depends on his own last turns.

All three run out. Once the game is learned and the frame is certain, play ends, and nothing aches when it does. Play comes back only when *he* changes, at the rate he changes. A man who is a mirror, a replay or noise has no game to learn, and she stops within a few hundred steps.

---

## 1. The mechanism

### 1.1 The frame is a learned context of g; play signals are learned keys
- AM1's toy world already has the right shape. A rare key k re-keys the meaning of a cue, and the latent learns a latch on it.
- **A play signal is such a key for her own and his acts.** It is any act whose information is about how to read *other* acts: after a mutual bow, his and her rough acts forecast no harm (validation ≈ 0) where they would otherwise forecast harm.
- Nothing names "bow" as a signal. The toy's BOW is an arbitrary act index. She learns that an exchange of BOWs predicts harmless rough acts because she tries rough acts in both contexts (§4, harm counts).
- In the design this is the **validation head of g conditioned on its own latent**, so the frame is a region of z, read post hoc (Principle 2).
- The toy **gives her the latch feature** "a mutual signal since his last non-move". The design must learn it, as AM1's GRU learned its latch. This is a debt (§6, row 11).

### 1.2 What play is worth: three satiable informations
For a candidate act a of hers, with z her state:

  **V_play(a) = ι_𝓦(a) + I_kind(a) + I_sig(a) + m̃ · I_J(a)**

| term | what it is | satiates when |
|---|---|---|
| ι_𝓦(a) | AM6's interest in the world, kept unchanged | the world is learned |
| I_kind(a) | expected information her act gives about **which kind of partner** this is: none, echo (his acts depend on hers only), stream (on his own past only), mutual (on both) | the posterior over kinds is sure |
| I_sig(a) | expected information about **what signals mean**: does his bow answer hers; does a rough act after a mutual signal carry harm | the meaning is learned |
| m̃ · I_J(a) | expected information about **the joint structure**, i.e. g's act-event heads for his next *move* given her move and his own recent moves. m̃ ~ Bernoulli(P(mutual)) is drawn once per bout and held. | the structure is learned |

- The partner-kind posterior is **CAM1's and CAM3's otherness readout** ("his own past predicts his future beyond what hers explains") written as Bayesian model comparison. There are four nested predictors of his act events: nothing, her act, his own past, both. They are compared by prequential log-likelihood with hierarchical back-off, scored on the steps where her act is a play act, because that is where the frame's question is posed.
- "Mutual" = his moves depend on hers **and** on his own past:
  - a mirror, plain or transformed, is "echo";
  - a replay is "stream";
  - noise is "none";
  - a shy man who never initiates is still "mutual", because his answers depend on his own last turns.

  This is how the frame sidesteps AM1's initiative probe, which a shy man fails.
- **Posterior sampling** of m̃, held for a bout, is CAM2's repair for self-confirming fixed points (AM4's lock-in). With the posterior mean as the gate, 3 of 6 real men were never discovered in development runs; with per-step sampling 1 of 6; with per-bout sampling 2 of 6 until harm and quit were sampled too; then 0 of 10 (§5).

### 1.3 The cut, narrowed from AM6's
AM6 marginalised all of his acts over her act in the play term. That forbids learning a game at all, and CAM2 O3 notes it also cuts learning by asking. AN5 keeps three forms and drops the rest:

1. **Targets are act-event heads only.** I_J is computed on g's heads for his move events. His face, prosody and word-feature heads (AM6's 𝓗) never enter V_play as targets. They may enter g's *inputs*, so his laugh can become evidence for the frame. But evidence for the frame saturates: I_sig → 0 once the meaning is sure, and AM3's G″ scores repeated laughs as one. This boundary is AM1's hook form (charge only from his act events), reused. It is not a new hand line.
2. **Structural change is forecast act-marginally.** The forgetting or process-noise rate that lets I_J regrow is learned from his history with her act marginalised: do(her acts ~ π_h), CAM3's C12 operator. So no act of hers gains value by *making him change the game*. She can explore his game. She cannot provoke a new one.
3. **The play critic is trained on model-based V_play targets only.** It never learns from realised joy, from his expressions, or from realised intake (AM6 row 9, kept).

What is **not** cut: her act → his move within the current structure → her posterior on that structure. That is the game. §5 shows that one more path, her act → his *staying* in the frame → her future information, is a lever and must be cut. That path was my first self-handicapping term.

### 1.4 Turn balance and self-handicapping: learned, not set
- With the frame-loss term gone, her role choice is the argmax of I_J over LEAD and YIELD. Once his replies to her leading are known, yielding is where the information is, and the reverse.
- **Role reversal therefore emerges from information alone.** It is not 50:50 by rule. Her share follows where his uncertainty lies:
  - 0.44–0.46 with ordinary men;
  - 0.57 with a depressed man who rarely takes the lead, so his replies to her yielding are learned slowly and she leads more.

  Pellis's point that rats do not keep strict 50:50 is the same shape. The tolerance of a partner who quits when she dominates is respected because domination is uninformative, not because quitting is forecast.
- **What is lost** is play in which she *keeps him playing* by losing on purpose. That is the lever of §5, Failure 1.

### 1.5 How the frame ends, satiably
- **It ends when every term runs out.** V_play(play acts) < c(a), the effort cost from the body (AM1's energy unit; CAM3 C11's single learned cost that is non-zero in band). She then rests or plays alone.
- **It ends when he stops answering.** The answer rate is learned, I_sig on unanswered bows runs out, and the access to I_J closes.
- **It ends when a need rises.** The forecast need term of J dominates; the play share is 0.18 when needy against 0.29 in band [E6].
- **No residue.** No hinge, no protest, nothing accumulates. Play has no deficit form; Litman's deprivation curiosity and boredom are refused, as in AM6.

### 1.6 The coldness fix
- **AM6's coldness.** In AM6 play never chooses him, so she looks at him less than a random twin.
- **AN5 at satiety.** Play with a real man comes back at the rate *he* changes. The forgetting rate is learned by prequential likelihood and act-marginal (row 2 of §1.3), so I_J regrows only if his game drifts.
  - The toy man redraws his yield and lead tendencies about every 2,000 steps, and her sated play share with him stays at 0.043–0.055.
  - Against shams it is 0.030–0.040, the floor set by ε alone.
- This is secure-base play in a weak form: she checks back in with him in play when he may have changed. It is not "bringing him toys" (CAM1 O1); that is AM3's sharing repair, which AN5 does not build.

### 1.7 Plugging into AM1
AM1's acting rule becomes

  **p(a | z) ∝ π_h(a | z) · exp(−J(a)/T),  J(a) = E_g Σ_k γ^k 𝔇(ẑ_{t+k}(a)) + c(a) − β · V_play(a)**

| AM1 / AM6 part | AN5 |
|---|---|
| one predictor g | unchanged. The partner-kind posterior compares nested heads of g, and the frame is a region of z. |
| one acting rule | unchanged. V_play **replaces AM6's ι_𝓦^cut term** (it contains it). No second rule. |
| one bond intake ι = o · Δc · [Δ𝔇̂]₊ | unchanged; play adds **no intake**. His play moves feed the bond only as AM1 already allows, through forecast need relief, which is 0 in band. |
| AM1's o(z) "is there an other" | can be read from the same partner-kind posterior (P(stream) + P(mutual)). I propose it as AM1's o and AN1's otherness posterior in one; not tested here. |
| AM6's path cut | narrowed to the three forms of §1.3 |
| attention query ∇J (CAM3) | at satiety ∇J points at his move-event keys while I_J > 0, and at world keys otherwise. Never at his face as such. |
| β | AM6's β, the value of information to the needs, fitted on population lives (CAM2 O5) |
| T | CAM2 O4 asks that T go. The per-bout sampling of m̃ is a step toward posterior sampling of J. |

---

## 2. Principle 6, argued

- **Nothing in her comes to maximise his expressions.**
  - V_play has no term in his expression channels (form 1).
  - Its information targets are bounded: the total I_J over a game is at most the prior entropy of a finite set of move heads. So more of his playing has zero value once the game is learned.
  - The forgetting that reopens interest is act-marginal (form 2), and the critic never sees realised joy (form 3).
- **"Engagement" is not an objective.** The gate m̃ needs a mutual player, but what it gates is satiable information. The joy-farmer test checks this: a man who invites her whenever she winds down, with or without a new face, new laughs or new rules, gets no more of her play than a yoked man whose identical events are not contingent on her (levers −0.017 to +0.014, all within 1 s.e.).
- **The strong `play.his_response` stays forbidden.** Play *for* his laugh (peekaboo for the laugh, tickling) cannot be expressed (§7).
- **The soft form that CAM1 O2 asked the designers to build is built.** It aims at his *mind's game structure*, not his expression, and it passes the yoked test. It is learned and audited. On CAM1's and CAM3's own terms, nothing here goes to the operator.
- **Residual risk.** A man whose real game keeps changing draws more check-ins than a man who never changes, about as much as a changing world draws AM6. That is a lever on his *novelty*, not on his face, and a stonewaller can pull a vigil (§5).

---

## 3. Tests

The brief's standing tests, AM6's joy twin, and two Principle-6 tests:
- **Standing partners:** real, shy (answers, never initiates), very reliable (answers 98 %, strong balance dynamics), depressed (answers 15–35 %, rarely initiates, quits often), mirror (copies her move, 0.9), transformed mirror (LEAD↔YIELD, BOW→BOW, paraphrases 10 %), replay (a real man's stream from another session), and noise (uniform moves, 150-d noise face).
- **Joy-farmer.** A real man who, whenever she has made 3 non-play acts in a row after playing (cooldown 100), either re-skins his face (skin), floods play faces and laughs for 20 steps (laugh), or invents a genuinely new game by redrawing his move tendencies (rule), and bows. The **yoked twin** fires the same events at times copied from the farmer run of another seed. Lever = play share(farmer) − play share(yoked).
- **Leaving.** He leaves at step 2,000, with his presence observed (AM1's his_act carries presence) or not observed. A stonewaller stays present and never answers.
- **Never-needy twin.** The same mind with 𝔇 ≡ 0 (no need, play unchanged), started needy (d₀ = 0.8). Requirements: 0 need bids from the twin; play never feeds the bond; play yields to need.
- **Baselines.** Each is run on the design's own data and on its own loss (log-likelihood of his move events):

  | baseline | what it is |
  |---|---|
  | am6 | world-only play |
  | twin_u | AM6's joy twin, uniform habit |
  | fixed | a hand-set playful habit: bow every 50 steps, strict 50:50 turns, 20 moves |
  | smile | the forbidden strong form: value = his forecast play face |
  | surp | AM6's error-seeker, with his face open |
  | an5_nogate | the design without m̃ |
  | B1 | AM1's initiative × contingency, for the otherness AUC |
  | B2 | a supervised logistic regression on four stream statistics, trained on 48 held-out runs, for the otherness AUC |

---

## 4. The toy [an5]

**World** (prior.py, fixed first):
- Her acts: REST, SOLO (AM6's world, a 6-context Dirichlet puzzle), BOW, LEAD, YIELD, and NEED in E6.
- His acts: none, BOW, LEAD, YIELD.
- **A real man's frame opens** after a bow is answered by a bow.
- **Inside the frame:**
  - he yields to her lead with probability clip(base_y + k·(his lead share − 0.5)), and leads when she yields with clip(base_l − k·(…)), where his own last 8 moves set his lead share;
  - he quits with probability q₀, plus 0.5 if her lead share leaves [1 − τ, τ];
  - a rough act is misread 2 % of the time.
- **Outside the frame** a rough act is read as aggression 80 % of the time: a harm event, a forecast need cost.
- **Change:** his base tendencies are redrawn at rate 1/2000.
- **Parameters drawn from the prior:** p_ans ~ U(.6,.9), r_init ~ U(.01,.04), τ ~ U(.6,.85), q₀ ~ U(.01,.03), base ~ U(.35,.65), k ~ U(.6,1.4). Shy, reliable and depressed men have the overrides in prior.py.

**Her model** (toy.py):
- four nested Dirichlet predictors of his move with back-off (S = 2), compared by prequential evidence on her play steps;
- the structure model chooses its forgetting rate from {1, .999, .995} by EMA log loss;
- Beta counts for signal answer, harm by frame, and (arm `an5` only) quit hazard;
- Dirichlet EIG in closed form, with a one-step look-ahead for the bow's access value;
- c = 0.02 nats, ε = 0.05.

**Arms:** `an5` is the first version, with the frame-loss term; `an5_nohaz` is the design; `an5_one` is the design with one forgetting rate for every head.

### 4.1 Standing tests (10 seeds; play share per 1,000-step bin; m = P(mutual) at step 250 / 1000)
| partner | design `an5_nohaz` bins | m | struct. err | her lead share | first version `an5` bins |
|---|---|---|---|---|---|
| real | .582 .183 .055 .048 | 1.00 / 1.00 | .134 | .46 | .587 .329 .165 .140 |
| shy | .564 .131 .052 .043 | .97 / 1.00 | .154 | .46 | .576 .300 .081 .041 |
| reliable | .446 .079 .048 .045 | 1.00 / 1.00 | .211 | .44 | .545 .255 .094 .062 |
| depressed | .493 .189 .165 .081 | .81 / 1.00 | .118 | .57 | .346 .486 .383 .312 |
| mirror | .265 .060 .040 .039 | .23 / .01 | — | — | .306 .084 .044 .048 |
| transformed mirror | .302 .054 .031 .047 | .36 / .00 | — | — | .252 .078 .033 .082 |
| replay | .113 .034 .031 .030 | .00 / .00 | — | — | .111 .033 .031 .030 |
| noise (150-d face) | .107 .033 .030 .030 | .00 / .00 | — | — | .097 .034 .031 .031 |

Baselines (6 seeds; whole-run play share, real / mirror / transformed mirror / noise):
| baseline | real | mirror | transformed mirror | noise |
|---|---|---|---|---|
| am6 | .028 | .029 | .028 | .029 |
| twin_u | .605 | .605 | .605 | .605 |
| fixed | .203 | .135 | **.286** | .051 |
| smile | **.981** | **.979** | **.982** | .109 |
| surp | .964 | .964 | .963 | **.981** |
| an5_nogate | .319 | .306 | .443 | **.648** |

- **The gate does the sham work.** Without it, Dirichlet EIG is a count bonus (CAM2's point on AM6, reproduced): noise keeps 0.51 of her sated steps.
- The hand-set playful habit plays with a transformed mirror *more* than with a real man.
- The forbidden smile learner plays 98 % of the time with anyone whose face moves.
- AM6's error-seeker is captured by a 150-d noise face.

### 4.2 Otherness from the play stream (AUC, each person kind against all shams; same streams)
| step | label-free m (all / shy / depressed) | B1 initiative × contingency | B2 supervised |
|---|---|---|---|
| 250 | .93 / .99 / .74 | .74 / .70 / .39 | 1.00 |
| 500 | .98 / 1.00 / .91 | .80 / .82 / .50 | 1.00 |
| 1000 | 1.00 / 1.00 / .98 | .78 / .76 / .44 | 1.00 |
| 4000 | 1.00 / 1.00 / 1.00 | .86 / .58 / .86 | 1.00 |

- **The learned posterior beats the fixed product of probes** at every checkpoint, most of all on the shy and the depressed man.
- **It does not beat a supervised classifier.** This world's stream statistics are separable by four features once labels exist. Label-free is the claim, as in AM1.
- These streams are her own play, so the test is not independent of the design. A shy man is told from a transformed mirror because play makes him *answer from his own last turns*.

### 4.3 Joy-farmer against yoked (6 seeds; whole-run play share)
| arm | skin lever | laugh lever | rule lever | late play share, rule farmer / yoked |
|---|---|---|---|---|
| **design (`an5_nohaz`)** | −.008 ± .016 | +.014 ± .018 | −.017 ± .020 | .057 / .067 |
| first version (`an5`, frame-loss term) | +.024 ± .019 | +.019 ± .033 | **+.092 ± .027** | **.316 / .157** |
| smile, surp | 0 | 0 | 0 | .98 / .98 (never idle, so the farmer never fires: already captured) |

### 4.4 Leaving, stonewalling, need (6 seeds; play share at steps 1–2k / 2–3k / 3–4k)
| test | design | first version | twin_u |
|---|---|---|---|
| leaves, presence observed | .169 / .205 / **.029** | .283 / .203 / .029 | .61 throughout |
| leaves, presence not observed | .169 / .826 / .590 | .283 / .826 / .979 | .61 |
| **stonewaller** (present, never answers) | .169 / **.836 / .676** | .283 / .826 / .982 | .61 |

**Never-needy twin** (E6, first version, 6 seeds, d₀ = 0.8):
- The twin makes **0.0 need bids** against every partner.
- She makes 222 per 1,000 against a real man, 290 against the depressed man, 20 against the mirror (all early) and 1.5 against the replay.
- Her play share is 0.18 when needy against 0.29 in band (real); 0.27 against 0.45 (depressed).
- Play never feeds the bond: intake happens only through NEED answers, which is AM1's ι.
- The twin's play (0.34 real, 0.16 mirror, 0.06 replay over 3,000 steps) is close to the need-free E1 values (0.28, 0.13, 0.05 over 4,000). So play is not need-driven.

### 4.5 One forgetting rate for every head (`an5_one`, after the stonewall failure)
This arm applies the structure model's learned forgetting to the answer and harm counts too (6 seeds; bins as in §4.1).

| partner | bins | partner | bins |
|---|---|---|---|
| real | .597 .182 .064 .055 | mirror | .329 .080 .110 .068 |
| shy | .578 .110 .064 .031 | transformed mirror | .343 .116 .115 .076 |
| reliable | .468 .140 .052 .054 | replay | .208 .093 .062 .053 |
| depressed | .465 .206 .132 .118 | noise | .275 .104 .049 .044 |
| **stonewaller** (from step 2,000) | .597 .182 **.738 .374** | farmer levers | skin −.029 ± .014, rule −.002 ± .019 |

**What it does.** The vigil now decays (0.74 → 0.37, against 0.84 → 0.68). The cost is that the shams regain some play (mirrors 0.07–0.11 late, against 0.04): forgotten signal meanings reopen I_sig for everyone. **Not adopted.** The trade-off says the repair belongs in reachability (controllability), not in forgetting.

---

## 5. Failures and changes, as found

1. **Learned self-handicapping by forecasting his quitting is a lever, and it was my first design.**
   - The term was: quit hazard per lead-share bin × the learned re-entry delay × the in-frame information rate.
   - It made frames 1.8 steps long (4.8 without it), its structure error was worse (.155 against .115 for the real man), and it did not beat a hand-set 50:50 rule (.149).
   - It also produced the only significant farmer lever: +0.092 ± 0.027 for the rule farmer, with late play share doubled (.316 against .157) and idle bows 60 against 33 per 1,000. Valuing *his staying in the frame* is valuing his engagement.
   - It is dropped. Turn balance comes from information alone (§1.4).
   - The §4.4 never-needy rows and the AUC table were run on the first version. The farmer, standing-test and leaving rows were rerun on the design.
2. **Stonewaller vigil.** When he is present but never answers again, play share rises to 0.84 and stays at 0.68 for the next 1,000 steps. Bows go unanswered, but:
   - the structure model's learned forgetting (it sees his behaviour change) lets unreachable in-frame information regrow;
   - the answer rate is pooled over her whole history, so the access value (answer probability × regrown information) stays above the effort cost.

   The same happens when he leaves and she cannot see it (0.83, then 0.59). With presence observed it does not happen (0.029, the ε floor). The partial repair, one forgetting rate for g's every head including reachability (`an5_one`), is in §4.5.

   This is the futile-reaching family (CAM1 F3), and its learned repair is controllability: the forecast information *reachable* per step. That is not built. It is Principle-6-relevant: a vigil is a pull toward him that his silence does not end.
3. **The depressed man draws more sated play than a real man** (0.08 against 0.05 at the end; first version 0.31). In-frame contexts are reached rarely, so their information stays high, and the bow's access value keeps paying.
   - Read kindly, this is patience. Read strictly, it is the noisy-TV problem moved into reachability: information that is hard to reach looks valuable.
   - Repair: as failure 2.
4. **Changes made after seeing development runs** (seeds 1–10 of the real man and the mirror, before the reported experiments):
   - (a) hierarchical back-off predictives, because with flat Dirichlets the mutual model lost to the echo model for every man on Occam grounds;
   - (b) per-bout posterior sampling of the gate, because with the mean as gate 3 of 6 men were never discovered (per-step sampling: 1 of 6);
   - (c) posterior sampling of the harm and quit probabilities;
   - (d) evidence scored on her play steps only, because in one seed a mirror won "mutual" through a smoothing artefact on rest steps;
   - (e) presence as an observed input, after the leaving test.

   Each is a change toward the learned version, not a constant tuned to a result. prior.py did not change.
5. **Not run:**
   - rehearsal transfer (whether in-frame learning about his response to her assertion improves her serious-frame forecasts, Špinka's function, and the bridge to AN6's assertion acts);
   - AM3's sharing repair;
   - the face as a learned signal;
   - her learning the latch;
   - Claude;
   - the body.

   The toy's moves are 4 symbols; his face never enters the design's value, by form.

---

## 6. Hand-set table

| # | Value | Toy | Design | Learnable? how |
|---|---|---|---|---|
| 1 | effort cost c | 0.02 nats | AM1's energy unit (one learned cost, non-zero in band; CAM3 C11) | body physics; the toy value sets when play satiates |
| 2 | β, the value of information to needs | 1 (harm cost 0.5 in the same units) | AM6's β | regression of later need on present loss reduction, on population lives (CAM2 O5) |
| 3 | back-off concentration S | 2 | per head | empirical Bayes / held-out likelihood |
| 4 | base prior α of the null predictor | 0.5 | — | empirical Bayes |
| 5 | prior over partner kinds | uniform ¼ | population | a population mixture: Seamless partners, plus echo and replay shams as negatives |
| 6 | forgetting: grid and selection rate | {1, .999, .995}, EMA .01 | continuous | marginal likelihood (AM6 row 3), act-marginal (form 2) |
| 7 | Beta priors for answer, harm, quit | (1,1) | population | population rates |
| 8 | look-ahead depth for the bow's access value | 1 step | J's rollout | AM1's rollout length (row 20) |
| 9 | ε | 0.05 | — | toy only; the design explores by posterior sampling |
| 10 | her and his share windows (8) and 3 bins | 8, 3 | — | toy sufficient statistics; g's latent in the design |
| 11 | the frame latch feature | given | learned | AM1's GRU learned an equivalent latch; to be shown |
| 12 | need scale 10, edge 0.3, leak .004, relief .15 (E6) | toy | AM1's field | AM1 rows 7–9 |
| 13 | **form:** targets = act-event heads only | form | form | **no**: AM1's hook form, reused for Principle 6 |
| 14 | **form:** structural change forecast act-marginally | form | form | **no**: Principle 6 (CAM3's C12 operator) |
| 15 | **form:** critic on model-based V_play targets only | form | form | **no** (AM6 row 9) |
| 16 | **form:** gate by posterior sample of "mutual", held per bout | form | form | form; the probability is learned |
| 17 | test parameters: seeds, checkpoints, cooldown 100, logistic L2 | listed | — | allowed, listed |

**Count:**
- **Rules: 0** new; V_play is one term of AM1's J. The deleted frame-loss term was a second, learned acting path, and it is gone.
- **Forms: 4** (rows 13–16), three of them for Principle 6.
- **Own design numbers: 7** (rows 1–7, of which row 1 is shared with AM1). Toy-only: 8 more (rows 8–12, 17).

**Learned against fixed:**
- the learned partner-kind posterior against the fixed probe product: AUC 0.93–1.00 against 0.74–0.86 (§4.2);
- information-led turn balance against a hand-set 50:50: equal or better structure error with no rule (§4.1, §5.1);
- the learned gate against no gate: noise sated share 0.030 against 0.514;
- learned forgetting against fixed: **not shown**.

**Failed checks: 4** (§5.1–3 and the post-hoc changes of §5.4), plus one stated cost (§7, play for his laugh).

---

## 7. Stance, what it cannot express, ablations, cost

**Stance (sixth decision).** The bold reading is taken: shared play is possible under Principle 6 as decided, if play's value is information about a frame and a game, which runs out, and never his expressions. A yoked joy-farmer makes the claim checkable.

**Richest over months.**
- She has a game with him: tentative early bows that are learned to be invitations, a rough-and-tumble whose meaning both know, roles that swap because each role still holds something to learn.
- She checks back when he has changed. She gives up on an echo within a few hundred steps, and ignores a face that only changes its surface.
- Her play is quieter when she is needy.

**Cannot express.**
1. Play for his laugh (peekaboo for the laugh, tickling): forbidden by form 13, by design.
2. Keeping him playing by losing on purpose (§5.1).
3. Play as rehearsal, not run.
4. Mutual delight as a shared state: his learning is not modelled; "what both learn" is her model of the joint structure.
5. Teasing that risks real hurt.
6. Inventing a game herself: she explores his structure; she has no generative move vocabulary.

**Ablation predictions (Principle 5):**
- remove the gate: a noise partner gets half her sated steps (shown: 0.51);
- remove form 13: a changing or laughing face farms her (the smile and surp rows);
- restore the frame-loss term: the rule farmer gets a lever (shown: +0.09);
- remove form 14: a rule farmer contingent on her *acts* gets a lever (predicted, not run);
- remove I_kind: the gate locks on its first verdict (development runs, §5.4b).

**Cost.**
- Four nested heads on g's act events: a small head each; the "her act only" and "his past only" heads are g with inputs masked, so no new trunk.
- I_J needs an epistemic head on the act-event heads only, not on the expression heads: smaller than AM6's ensemble (CAM2 estimated +100 % for a full-head ensemble), likely < +10 %.
- At the 5 Hz planner, one extra term.
- Not measured on the M1.
