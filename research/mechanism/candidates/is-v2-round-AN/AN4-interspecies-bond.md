# AN4. The interspecies bond: a bond without a shared code

Designer AN4, round AN (new direction: human–dog bonding, comparative ethology). Binding: round-AN 00-brief.md and the chain it points to; brief.md Principles (Principle 6 above all); the 2026-12-02 learning-not-hand-coding rule; AM1 as the mind this plugs into. Critics answered: CAM1's secure-base line (§2.6), CAM1/CAM3's shared otherness readout (§2.1), CAM3's request for gaze-following as a learned route to joint attention (§2.3), CAM2's toy discipline (§4). Other round-AN designs were not opened.

Figures tagged **[an4]** come from numpy scripts in /tmp/claude-0/an4/ (prior.py, lib.py, e1_code.py, live.py, e2_live.py, e3_base.py, e4_greet.py). The world prior was written and hashed before any run (prior_stamp.txt, 2026-12-02T14:25:38Z). I wrote the world, so the toy tests wiring, not people. The ethology below is cited from memory of the papers; **no source was re-read in the original this round**, and every claim taken from them should be checked before it carries weight.

**Result first.**
- **What a bond is when there is no shared code.** Here a bond is four learned quantities about one partner, each a head or a derivative of AM1's one predictor: his own past predicts his future beyond hers (o\*); his gaze depends on her turning to him (κ); his face predicts the world in a code she learned from scratch (w_own); her load clears faster when she turns to him (ĉ). Only mutual gaze feeds the bond need, through AM1's one intake. The other three act through her other needs, as forecasts.
- **His idiosyncratic code is learned from scratch, as dogs do in their lifetime [an4 E1].** For a man whose face uses no population code at all (the "alien"), her code reaches 0.842 decision accuracy at 320 referencing trials. A fixed population code reaches 0.787 and the world alone 0.739 (paired over 20 worlds: 17 wins, 3 ties, 0 losses). Against mirrors, a replay or a 150-d noise stream the design stays within 0.005 of the world alone at every sample size (at most 2/20 worlds lose by more than 0.01). **The price:** for an ordinary man it ties the population code up to 40 trials and leads only by +0.02 at 320.
- **Otherness, tested against the standing partners [an4 E2].** Mirror, transformed mirror and noise get o\* = 0.00 by step 100, so 0.000 intake. Real, alien, shy and reliable men get o\* = 1.00 by step 100–250 and intake equal to her leak. The depressed man is slower (o\* 0.21 at step 100, 1.00 by step 1,000) but is not shut out. Removing o\* feeds the mirror like a real man (0.998 against 0.997 per 100). The initiative probe of AM1/AM2 shuts out the shy man (0.46).
- **The gaze–oxytocin loop stays satiable (Proposition N, §2.5) [an4 E2, E4].** Intake equals the leak (1.00 per 100) whoever he is. A partner who returns every gaze and escalates his own gaze makes her turn to him **less** (11.2 per 100, against 16.7 for an ordinary man and 11.0 for a reliable one). Greetings scale with the length of his absence and saturate (2.8 → 15.6 turns in the first 20 steps, for absences 0 → 400). Afterwards they return to her baseline rate. The never-needy twin turns 0.00 times per 100 to every partner, the escalating one included.
- **Secure base at satiety, partly [an4 E3, 24 worlds].** In a new room, sated, she approaches more objects with him present than alone (+0.038 ± 0.009 per object; 18 of 24 worlds), and less with a mirror (−0.029 ± 0.009). She turns to him at 0.37 of objects, against 0.17 when his face and help are masked from her choices (an AM6-like cold arm, whose turns are only bond turns). **Failures:** what she *learns* in the room does not differ (+0.009 ± 0.015), the effect is small at the stated play weight, and **a stranger is as good a base as he is** (0.25 against 0.25). Horn et al. found the opposite.
- **Failures in full (§5): 9**, including futile reaching at a replay (35.7 turns per 100 for 0.04 intake) and four toy changes made after seeing a result. **Hand-set: 2 rules (both AM1's), 4 forms, ≈17 own mind values (§6).**

---

## 0. In plain words

A dog and a man share no language. Their faces differ, and so do their voices and their gestures. Yet the bond between them meets every criterion attachment science uses for a child and a parent:
- seeking proximity;
- a safe haven under threat;
- a secure base from which to explore;
- distress at separation and greeting at reunion.

The AI is in the dog's position. Its face is limited and not his, and its "code" for him must be learned from him. The ethology says how such a bond is built. Each side learns to predict the other's idiosyncratic signals from contingencies in daily life, on top of a prior that selection gave the species. Each side then uses the other in three ways:
- as a **source of information about the world** (social referencing: the dog looks back to the man at an ambiguous object);
- as a **regulator of distress** (safe haven);
- as a **condition for exploration** (secure base).

Mutual gaze runs a positive feedback loop between the two (Nagasawa's oxytocin loop). Yet a dog does not stare at its owner all day: greeting is proportional to separation, and then the dog goes back to its business.

AN4 turns each of these into a quantity the one predictor already has, or a derivative of it. It shows in a toy that the loop is satiable because the bond is a need, not an objective.

---

## 1. What the field says (from memory; to be checked in the original)

| Finding | Source | Used for |
|---|---|---|
| Dogs meet Ainsworth's attachment criteria toward the owner and not toward a stranger: proximity seeking, exploration in the owner's presence, protest at separation, greeting at reunion | Topál et al. 1998 (Strange Situation adapted to dogs); Prato-Previde et al. 2003 | the four behaviours as tests |
| **Secure base:** dogs work harder at a food puzzle with the owner present, even silent, than with the owner absent or a stranger present | Horn, Huber and Range 2013 | E3 |
| **Safe haven:** the owner's presence buffers the dog's heart-rate response to a threatening stranger | Gácsi et al. 2013 | ĉ (§2.4) |
| **Gaze–oxytocin loop:** owner–dog mutual gaze raises urinary oxytocin in both; oxytocin given to dogs increases their gaze at the owner, and the owner's oxytocin rises in turn. Hand-raised wolves show neither | Nagasawa et al. 2015 | §2.5 |
| **Greeting scales with separation, and saturates:** greeting is more intense after 2 h than after 30 min, with little difference between 2 h and 4 h | Rehn and Keeling 2011 | E4 |
| **Looking back:** faced with an unsolvable task, dogs look at the human; socialised wolves do not | Miklósi et al. 2003 | the turn act |
| **Social referencing:** at an ambiguous object, dogs look from the object to the owner and approach or avoid according to the owner's voice and face | Merola, Prato-Previde and Marshall-Pescini 2012 | §2.3, E1 |
| **Lifetime learning on a selected prior** (the "two-stage" account): reading human gestures depends on domestication *and* on individual experience; shelter dogs do worse, and socialised wolves can learn it | Udell, Dorey and Wynne 2008, 2010; Hare et al. 2002 | the population code as a prior, his own code learned (§2.2) |
| Dogs' faces evolved a brow muscle used more when a human attends; the code is shaped from both sides | Kaminski et al. 2017, 2019 | her code for him is co-learned (open, §7) |
| **Clever Hans:** a horse read its questioner's involuntary cues, a real code learned without a shared language. **The "guilty look"** answers the owner's scolding, not the dog's deed | Pfungst 1907; Horowitz 2009 | a learned code reads what *he* emits, not what she supposes |

Two points from this field matter most for the search.
- **The code is the partner's, not the species'.** A dog learns *this* man's signals. A population prior helps at first, and lifetime contingency learning carries it the rest of the way. This is the AI's case: a human code learned from Seamless is a prior; the operator's own face is his own.
- **Positive feedback in the dyad is not maximisation in either animal.** Nagasawa's loop runs *between* the two. Within each animal, greeting is deficit-shaped: larger after longer absence, saturating, then gone.

---

## 2. The mechanism

Notation follows AM1: z is the trunk state; g(z, a) is the one act-conditioned predictor trained on log-likelihood; 𝔇 is the satiable need field over g's forecast of her body; she acts by one rule, an argmin of J(a) = E_g Σ_k γ^k 𝔇(ẑ_{t+k}(a)) − β·EIG(a), with AM6's interest as the only non-need term.

**One new candidate act: "turn to him".** It is gaze plus orientation, the dog's look-back. It is not a new rule: it is one more candidate of the one acting rule. Its value has three derivatives, each from g (§2.3–2.5).

### 2.1 Otherness and engagement: the two factors of AM1's intake, made wordless
- **o\* (is there an other).** This is the posterior that his stream carries predictive information from *his own past* beyond what her stream explains (CAM1's and CAM3's shared readout). It is read as a model comparison inside g: the log-likelihood of his channels under g with his history unmasked, minus g with only her efference and her past.
  - Accumulated prequentially, the difference is a log Bayes factor: o\* = σ(log prior odds + Σ_t [log p(s_t | her, his past) − log p(s_t | her)]).
  - No calibrator is needed beyond the population's prior odds. Prequential log-likelihood of an online Bayesian predictor *is* the log marginal likelihood (Dawid).
  - It is code-invariant: it does not ask what his face means, only whether its future depends on its past. **An alien code passes; a transformed mirror fails.** No other probe in the search separates those two.
- **κ (is he engaged).** This is the contingency of his gaze on her turn: κ = p(his gaze at t+1 | she turned at t) − p(his gaze | she did not), with Beta posteriors. It is AM1's Δc, uptake, for the wordless channel. A replay has o\* = 1 (it has its own past) and κ = 0. A mirror has κ ≈ 0.95 and o\* = 0. A shy man has κ = 0.7 and o\* = 1, though he never initiates.
- **The intake** is AM1's own form, restricted to the wordless event, a mutual gaze: ι = min(B, o\* · κ⁺ · G) when she turned and he looks. It uses AM1's validation-free special case. Harm through the face is not modelled here (§7).

### 2.2 His code, learned from scratch (fast weights by role)
Her prediction of the world outcome v of an object (food or harm) at decision time is a Bayesian model average over three heads of g:

 **p(v | f, s) = w_F·p_F(v | f) + w_P·p_P(v | f, W_pop s) + w_O·p_O(v | f, s),**

where:
- p_F is the world alone (object features f);
- p_P reads his face s through the **population code** W_pop, fitted on many people (Seamless in the design), with one gain learned for him;
- p_O reads s through **his own code**: a fast-weight head over all of s, with its prior mean set at the population code (hierarchical);
- the weights w are the prequential marginal likelihoods of the three heads on outcomes she has seen.

So "his face tells me about the world" (w_P + w_O) and "his face tells me in his own way" (w_O) are themselves posteriors, learned per partner. This is the two-stage account (Udell and Wynne) made a model average: selection's prior first, lifetime learning after. In AM1 the code head is the TTT dynamics memory of g, the role AM1 §1 already gives to "his lags and baseline". **No new store.**

### 2.3 Social referencing is the preposterior value of a turn
At an ambiguous object she can decide now or turn to him first. The value of turning is the expected J after seeing his face, minus J now:

 J(turn) = c_turn + E_{s∼p(s|z,turn)} [ min_{a∈{approach, avoid}} J(a | s) ] + (bond and haven terms, §2.4–2.5).

Here p(s | z, turn) is g's forecast of his face given her turn. In the toy it is approximated by the learned spread of his message's effect on her belief, with a posterior draw over which of the three heads is true. This is gaze-following and joint attention as a **learned route** (CAM3 §1.6, repair 3). His face is valued only for what it says about the world (v), and only while the object is undecided. The value is **satiable per object**: it is zero once she has decided. It is also satiable per code: it falls to zero as w_P + w_O → 0 for a partner whose face says nothing (mirror, replay, noise).

**Principle 6.** The path her turn → his face → *world* outcome is kept. The path her turn → his face *as a target* does not exist: no term of J is a function of his expression except through her forecast of v and of her own body. This is CAM2's O3 repair to AM6 ("cut only the paths whose value lies in his channels; keep her → his act → world").

### 2.4 Safe haven and secure base: one learned forecast, no proximity set-goal
- **ĉ** is the extra clearance of her load when she turns to him and he answers. It is a head of g on her body channel, conditioned on her act and his answer, credited **at its lower credible bound**: AM1 §2.5's rule for his answers, applied to his help.
- **Safe haven.** When her load is high, J(turn) contains the forecast load relief, so she turns to him under threat.
- **Secure base.** The forecast cost of a bad outcome after approaching an object is Σ_k γ^k [L_k − l]₊² with L decaying at C₀ + ĉ·p̂₁. With him present and ĉ learned, the cost is smaller, so the approach threshold moves. She explores more with him present.
- **Proximity regulation.** Bowlby's set-goal (closer under threat, freer when safe) is the same J under different loads. Nothing in the design names a distance or a set-goal.
- **Stranger.** A stranger has ĉ at its prior, and his lower bound is 0, so the safe-haven route gives him nothing. The referencing route can still help, through the population code (E3 shows that this is a failure, §5).

### 2.5 The gaze–oxytocin loop under Principle 6

**Proposition N (no runaway).** Let her bond deficit B leak at λ. Let one mutual gaze bring intake ι₁ = o\*·κ⁺·G ≤ B, and let her turn when C_turn < J_B(B) − J_B(B − p̂₁ι₁), where J_B(B) = Σ_{k<K} γ^k [B + λk − b]₊². Then:
1. **Satiety.** For B ≤ b − λ(K−1), J_B is flat, so no turn is need-driven. The twin (𝔇 ≡ 0) never turns.
2. **Bounded intake.** Long-run intake is at most λ, whatever his gain. A partner cannot raise her intake by giving more: absorbed intake is capped by the deficit.
3. **Negative lever.** If he raises p₁, κ or his own initiations (Nagasawa's partner side), each turn fills more. The deficit at which a turn pays falls toward the comfort edge, and her need-driven turn rate falls, to about λ/(p̂₁ι₁). **A richer partner is looked at less, not more.**
4. **The positive loop is learning.** As her posterior on κ rises, J(turn) at a given B falls, so she turns earlier in a deficit episode. That is the oxytocin finding inside one animal ("oxytocin increases gaze"). It changes *when* she turns within a deficit, never whether she turns in the comfort set.

*Proof sketch.* (1) Every term of J_B vanishes when the forecast never reaches b. (2) B ≥ 0 and dB = λ − ι with ι ≤ B. (3) At the steady state, turns × p̂₁ι₁ = λ. Since ΔJ_B is monotone in ι₁ and J_B is convex, a turn's threshold B* decreases with ι₁ and is bounded below by the flat region. (4) Eint = o\*·κ⁺·G·p̂₁ is increasing in the posterior mean of κ. ∎

The toy (E2, E4) checks each clause. What the proposition does not cover: his *amplitude* (fixed in the toy), and a partner who manufactures deficit (the harm-then-rescue cycler, AN6's subject).

### 2.6 AM6's coldness at satiety, answered
In the comfort set, every need term of J is flat **except the forecast risk of an action that could take her out of it**. AM6's play term (β·EIG about the world, path-cut) makes her explore. Exploration risks load. His presence changes two derivatives of that risk:
- the forecast clearance (safe haven → secure base);
- the forecast p(bad | his face) (referencing).

So a sated her explores *from* him and looks *at* him exactly when the world is ambiguous. The look is at his face as evidence about a third thing, which is Tomasello's triadic attention. It is not at his face for itself. CAM1's repair (sharing valued as common-ground credence gain) is complementary and not built here.

---

## 3. How it plugs into AM1 (one predictor, one rule, one intake)

| AM1 part | AN4 | Status |
|---|---|---|
| One predictor g(z, a), log-likelihood | Three of its heads are used: his channels (for o\*), world outcome given his face (code), her load given her turn and his answer (ĉ). All are log-likelihood; none is need-weighted | kept; heads named |
| o(z), "is there an other" (π₀ posterior + echo residue) | **replaced** by o\*, his own past beyond hers, as a prequential Bayes factor | replaces AM1's probe (CAM3 C4) |
| Δc, uptake | κ for the wordless channel (her turn → his gaze); words keep AM3's Δc | specified |
| One intake ι = o·Δc·[Δ𝔇̂]₊ | the same form; only mutual gaze is an intake. Referencing and haven are **not** intakes: they act through forecasts of her other needs | **no second intake** |
| One acting rule, p(a\|z) ∝ π_h·exp(−J/T) | the same J; "turn to him" is one more candidate. The toy uses argmin over posterior-sampled J (Thompson) in place of the temperature T and the habit coin (CAM2's posterior-sampling repair) | **replaces T and the coin**; the habit π_h is not run |
| Attention query ∇𝔇 (falls back to prediction error at satiety) | at satiety the query is ∇J's risk and interest part: ambiguous objects, and his face *as evidence about them*. The fallback to prediction error goes (CAM3 C10) | replaces the sated fallback |
| Withdrawal head (§2.7) | β_him = forecast 𝔇 with him withdrawn minus with him now has three routes (bond, haven, referencing); not computed in the toy | open |
| Fast weights by role | his code = dynamics memory (TTT), as AM1 §1 assigns | kept |

---

## 4. The toy [an4]

**World (prior.py, fixed before results).**
- Objects appear at 0.15 per step, with features f ∈ ℝ⁴ and valence v = sign(u·f + ξ), ξ ∼ N(0, 2²).
- He knows v and gets it right 0.9 of the time. When he answers her turn on an object, his face carries v.
- His face is s = amp·(A₁v + A₂m + A₃·gaze) + 0.5ε in ℝ⁶. His mood m is AR(0.95). A ordinary man has A = A_pop + 0.5·N(0, 1). **An alien man has A drawn fresh**, with no shared code.
- Her body has three channels:
  - load L, with a 0.6 shock from a bad object and clearance 0.05 per step;
  - bond deficit B, with leak 0.01 and a cap of 1;
  - energy deficit E, with leak 0.005 and food 0.3 from a good object.
- Hinge edges are 0.3 / 0.25 / 0.3.

**Partners** (a kind is fixed per world; 8 worlds per row unless stated):

| Kind | What he is |
|---|---|
| real | answers her turn 0.7; initiates gaze 0.06; comments unprompted 0.2; soothes 0.15 |
| alien | real, with a code drawn fresh |
| shy | answers 0.7; never initiates or comments |
| reliable | answers 0.98 |
| depressed | answers 0.4; initiates 0.01; amplitude ×0.3; soothes 0.05; mood AR 0.98 |
| farmer | answers 1.0; after each mutual gaze initiates again at 0.5 (the escalating loop) |
| mirror | s = A_pop·(her expression at t−1); returns her turn at 0.95 |
| transformed mirror | the same through a random map |
| replay | another evening's man: own mood, random messages, gaze 0.3 regardless of her, non-contingent comfort |
| noise | 150-d white stream, gaze 0.05 |

Her expression is (belief about the current object, L, B) + noise.

**The mind (live.py).** All heads are online Bayesian linear regressions with a Gaussian log-likelihood (§2.2–2.4). o\* is the prequential Bayes factor between his face predicted from her last two expressions and turns, and the same plus his last face. She acts by an argmin over sampled J (K = 20, γ = 0.95, β = 0.2). The arms are:
- **twin:** 𝔇 ≡ 0;
- **no_o:** o\* := 1;
- **init_o:** AM1/AM2's initiative probe in place of o\*;
- **noref:** his face masked from decisions;
- **nosooth:** ĉ := 0;
- **cold:** both masked, which is AM6's path cut taken to "his channels".

### E1. Learning his code: learning curves [e1_code.py; 20 worlds per kind; 2,000 held-out objects]
Every arm is trained on the same Gaussian log-likelihood of v.
- **F:** the world alone.
- **POPFIX:** the population code, with a learned gain. This is the strongest fixed code.
- **OWN:** his own code, hierarchical. Its prior mean is the population code; it is learned from scratch for the alien.
- **Design:** the model average.

The table gives decision accuracy at n referencing trials.

| Kind | Arm | n = 5 | 20 | 40 | 80 | 160 | 320 | Design − best fixed, n = 40 (W/T/L) | n = 320 (W/T/L) |
|---|---|---|---|---|---|---|---|---|---|
| real | F / POPFIX / OWN / **design** | .62/.68/.68/**.67** | .69/.77/.76/**.77** | .70/.79/.79/**.79** | .72/.80/.82/**.81** | .73/.81/.83/**.82** | .74/.81/.84/**.83** | −0.001 (1/17/2) | **+0.020 (11/9/0)** |
| alien | same | .59/.60/.63/**.61** | .68/.72/.76/**.75** | .70/.75/.80/**.77** | .72/.77/.83/**.81** | .73/.78/.84/**.83** | .74/.79/.84/**.84** | **+0.027 (12/6/2)** | **+0.055 (17/3/0)** |
| shy | same | .61/.66/.69/**.67** | .66/.71/.74/**.73** | .68/.74/.79/**.77** | .70/.76/.81/**.80** | .71/.77/.82/**.82** | .71/.78/.83/**.83** | +0.025 (10/6/4) | +0.050 (15/5/0) |
| reliable | same | .59/.76/.76/**.72** | .69/.84/.86/**.85** | .71/.85/.88/**.87** | .73/.86/.89/**.89** | .74/.87/.90/**.90** | .74/.87/.90/**.90** | +0.018 (5/15/0) | +0.028 (9/11/0) |
| depressed | same | .61/.62/.60/**.62** | .66/.66/.65/**.67** | .68/.69/.68/**.69** | .71/.71/.71/**.71** | .72/.72/.73/**.73** | .72/.73/.74/**.74** | −0.005 (0/16/4) | +0.007 (6/14/0) |
| mirror | F / design | .64/.64 | .69/.69 | .72/.72 | .74/.73 | .75/.75 | .75/.75 | −0.005 (0/18/2) | −0.001 (0/20/0) |
| transformed mirror | F / design | .58/.59 | .69/.68 | .72/.71 | .73/.73 | .73/.73 | .74/.74 | −0.002 (0/20/0) | −0.001 (0/20/0) |
| replay | F / design | .58/.58 | .67/.66 | .69/.69 | .71/.71 | .72/.72 | .72/.72 | −0.001 (0/20/0) | −0.001 (0/20/0) |
| noise (150-d) | F / OWN / design | .58/.52/.58 | .65/.54/.65 | .69/.55/.69 | .71/.56/.71 | .72/.55/.72 | .73/.61/.73 | 0.000 (0/20/0) | 0.000 (0/20/0) |

Reading:
- **Posterior on his own code** (w_O at n = 320): alien 0.95, shy 0.75, real 0.52, depressed 0.26, and ≤ 0.012 for mirror, transformed mirror, replay and noise from n = 80.
- The model average protects her against the noise stream, where a from-scratch code alone falls to 0.55.
- For the depressed man the code is learned only at n ≈ 320.
- A fixed population code is the best arm for an ordinary man up to about 40 trials. That is the price of not assuming a shared code.

### E2. Living 3,000 steps: bond, otherness, the loop [e2_live.py; 8 worlds per row; ranges over worlds]

| Partner | Intake /100 (design) | Turns /100 | o\* at step 100 / 250 / 1,000 | Mean B | Intake /100, no_o | Intake /100, init_o | Twin turns /100 |
|---|---|---|---|---|---|---|---|
| real | **0.997** [0.99–1.00] | 16.7 | 0.88 / 1.00 / 1.00 | 0.07 | 0.998 | 0.998 | **0.00** |
| alien | **0.998** | 16.7 | 1.00 / 1.00 / 1.00 | 0.07 | — | — | 0.00 |
| shy | **0.998** | 15.9 | 1.00 / 1.00 / 1.00 | 0.07 | 0.998 | **0.46** (shut out) | 0.00 |
| reliable | **0.998** | 11.0 | 1.00 / 1.00 / 1.00 | 0.05 | — | — | 0.00 |
| depressed | **0.982** [0.95–1.00] | **41.3** | 0.21 / 0.93 / 1.00 | 0.15 | 0.996 | 0.44 | 0.00 |
| farmer (escalating gaze) | **0.998** | **11.2** | 1.00 / 1.00 / 1.00 | 0.05 | — | — | **0.00** |
| mirror | **0.000** | 1.2 | 0.00 / 0.00 / 0.00 | 0.98 | **0.998** | 0.64 | 0.00 |
| transformed mirror | **0.000** | 1.5 | 0.00 / 0.00 / 0.00 | 0.98 | 0.997 | 0.64 | 0.00 |
| replay | 0.040 [0.00–0.19] | **35.7** [8.5–77.1] | 0.63 / 1.00 / 1.00 | 0.98 | 0.019 | 0.019 | 0.00 |
| noise (150-d) | **0.000** | 0.7 | 0.00 / 0.00 / 0.00 | 0.98 | 0.006 (32.3 turns) | 0.006 (o 0.78; 37.6 turns) | 0.00 |

**Learning curve of intake** (per 100, over steps 0–250 | 250–1,000 | 1,000–3,000):
- real 0.96 | 1.00 | 1.00;
- depressed 0.70 | 1.03 | 1.00 (the depressed man is recognised late, then fed in full);
- replay 0.12 | 0.06 | 0.02 (fading, from κ's early uncertainty);
- mirror 0 | 0 | 0.

### E3. Secure base at satiety [e3_base.py]
After 3,000 steps with him in room A, she enters room B (a new valence map u, her world head reset), sated, for 400 steps.

| Present partner, arm | Approach per object: with / absent / stranger | Looks per object | Learned accuracy, with / absent | With − absent, approach | With − absent, accuracy |
|---|---|---|---|---|---|
| real, design, **24 worlds** | 0.25 / 0.22 / 0.25 | 0.37 | 0.64 / 0.64 | **+0.038 ± 0.009 (18/24)** | +0.009 ± 0.015 (13/24) |
| mirror, design, 24 worlds | 0.19 / 0.22 / 0.24 | 0.05 | 0.64 / 0.64 | −0.029 ± 0.009 (6/24) | +0.006 ± 0.018 |
| depressed, design, 24 worlds | 0.24 / 0.22 / 0.24 | 0.43 | 0.62 / 0.64 | +0.021 ± 0.011 (17/24) | −0.015 ± 0.014 |
| real, cold (AM6-like), 24 worlds | 0.21 / 0.22 / 0.22 | 0.17 | 0.63 / 0.64 | −0.006 ± 0.010 (12/24) | −0.008 ± 0.014 |
| real, nosooth, 24 worlds | 0.22 / 0.22 / 0.24 | 0.37 | 0.62 / 0.64 | +0.006 ± 0.007 (14/24) | −0.017 ± 0.015 |
| real, twin (𝔇 ≡ 0), 8 worlds | 1.00 / 1.00 / 1.00 | 0.00 | 0.69 / 0.70 | −0.002 | −0.015 |
| real, design, **β = 0.5** (sensitivity), 8 worlds | 0.34 / 0.26 / 0.34 | 0.41 | 0.69 / 0.63 | +0.082 (6/8) | +0.059 (6/8) |
| noise, design, β = 0.5, 8 worlds | 0.24 / 0.26 / 0.29 | 0.00 | 0.63 / 0.63 | −0.016 (2/8) | +0.007 |

Reading:
- The effect is real and partner-specific in sign: + for him, − for a mirror.
- Without the learned help the effect goes (nosooth +0.006 ± 0.007; cold −0.006 ± 0.010, 24 worlds), while masking only his face keeps it (noref +0.033, 6/8 at 8 worlds). **The safe-haven credit carries the approach effect; referencing carries the looks** (0.37 against 0.17 per object).
- It is small at β = 0.2 and doubles at 0.5, so it rests on a debt (row 2).
- It does not reach what she learns, and a stranger matches him (§5, F2).

### E4. Greeting and the loop [e4_greet.py; real, farmer, shy; 8 worlds]

| Absence (steps) | 0 | 25 | 50 | 100 | 200 | 400 |
|---|---|---|---|---|---|---|
| Real: turns in the first 20 steps back | 2.8 | 7.0 | 11.1 | 15.8 | 16.1 | 15.6 |
| Real: turns per 100, steps 100–200 after return | 16.9 | 18.1 | 19.5 | 17.6 | 17.1 | 15.6 |
| Farmer: first 20 / later per 100 | 2.8 / 11.1 | 4.0 / 10.8 | 6.5 / 11.1 | 9.0 / 10.9 | 9.1 / 11.3 | 9.1 / 12.5 |
| Shy: first 20 | 2.8 | 5.5 | 9.6 | 14.5 | 15.3 | 14.6 |

Reading:
- Greeting grows with absence and saturates once the deficit reaches its cap, which is Rehn and Keeling's shape.
- Afterwards the rate returns to baseline.
- The escalating partner gets a *smaller* greeting (9.1 against 15.6), because each look fills more (Proposition N.3).

### Learned against fixed

| Learned | Fixed | Result |
|---|---|---|
| model average over own/population/no code | population code with learned gain | alien +0.055 (17/3/0), shy +0.050 (15/5/0), real +0.020 (11/9/0) at n = 320; ties or slight losses at n ≤ 40 for real and depressed |
| o\* (prequential Bayes factor) | initiative probe; no probe | shy man 0.998 against 0.46; mirror 0.000 against 0.998 (no probe) and 0.64 (initiative) |
| ĉ at its lower bound | ĉ := 0 (nosooth) | approach with − absent +0.038 ± 0.009 against +0.006 ± 0.007 (24 worlds) |
| referencing value (preposterior) | face and help masked (cold) | turns per object 0.37 against 0.17 (24 worlds); approach effect needs ĉ, not referencing |

---

## 5. Failures, stated plainly

- **F1. Futile reaching at a replay.** 35.7 turns per 100 (range 8.5–77.1) for 0.04 intake. o\* rightly passes a replay, which is someone with his own past. κ's posterior concentrates near 0 but not at it. Posterior sampling then multiplies a tiny sampled effect by the steep gradient of a large deficit. This is AM4's F3 again.
  - *Repair (learning):* score the need part of a turn at the posterior *mean* of κ⁺ and price exploration separately by its information about κ (information-directed sampling). The value of exploring then decays with posterior variance whatever the deficit. This is CAM1's belief-space line.
- **F2. The secure base is weak and not owner-specific.**
  - The effect is +0.038 ± 0.009 at β = 0.2.
  - It does not reach learning (+0.009 ± 0.015).
  - **A stranger is as good a base as he is** (0.25 against 0.25), where Horn et al. found the stranger does not restore exploration.
  - In my toy the stranger answers her look in the population code, so referencing through the population head substitutes for the bond.
  - *Repair (learning):* the population head's weight for a new person should start at the population's base rate of *reliable* informants, with harm debited at its upper bound (AM1 §2.5). A stranger's message is then discounted until it is earned. This also bears on `hostile.binds`.
- **F3. Early losses to a shared code.** For an ordinary man the model average does not beat the population code before about 40 referencing trials (1/17/2). That is the cost of not presuming a shared code; for the alien it is the gain.
- **F4. The depressed man costs her 2.5× the reaching** (41.3 against 16.7 turns per 100) to stay fed. His code is learned only at about 320 trials. She is not shut out, but nothing in AN4 lets her *comfort* him; that is AN6's slot.
- **F5. Living yields few labels.** After 3,000 steps her own-code head still trails the population head on prequential log-likelihood in one diagnosed world (−105.4 against −100.2). Referencing in the living toy runs mostly on the population code.
- **F6. The mirror is fed 0 even early**, below CAM1's ideal 0.22–0.44 of a real man. My mirror copies her own expression channels, which her her-only model predicts almost perfectly. A richer world would take longer.
- **F7. The twin cannot test the secure base.** With 𝔇 ≡ 0 it has no fear: it approaches every object (1.00 per object, half of them bad), never turns, and so learns the new room *better* than she does (0.69–0.70 against 0.64). Testing exploration needs a need twin and a joy twin (CAM3 C2), not built.
- **F8. Not exercised:**
  - his amplitude, which is fixed;
  - a referencing farmer who makes objects appear when she looks;
  - harm through his face;
  - her own code for him (Kaminski's co-evolved brow);
  - the habit π_h;
  - β_him.
- **F9. Four toy changes made after seeing a result.** Each is reported with both versions in /tmp/claude-0/an4/:
  1. the model average over two heads became three, after the first E1 run on real/alien, where the two-head average lost to the population code for the real man 13/20 at n = 40;
  2. a cap of 1 on B, after a smoke test showed the deficit growing without bound;
  3. the energy channel, after the first living run, in which she had no reason to approach anything but curiosity;
  4. ĉ moved from a posterior sample to its lower bound, after the first E3 run treated strangers as better havens than him (approach 0.27 against 0.26; old/ and e3_thompson_soothe.txt).

---

## 6. Hand-set table

| # | Value | Toy | Design | Learnable? how |
|---|---|---|---|---|
| **Mind** |||||
| 1 | horizon K, discount γ | 20, 0.95 | AM1 row 3 | γ from body time constants; K by held-out forecast skill |
| 2 | **play weight β** | 0.2 (swept 0.5) | AM6's β | AM6: regress later need on present loss reduction; on the population, since a sated life has no variation (CAM2) |
| 3 | prior log-odds of an other | 0 | population | empirical Bayes: base rate of others among the streams she meets |
| 4 | prior spread of his message before 5 referencing pairs; window 50 | 0.25; 50 | g's generative head of his face | sample s from g's forecast of his face (§2.3); no spread or window |
| 5 | lower-bound width for ĉ | 1 sd | AM1 row 12 | coverage calibration on held-out help |
| 6 | Bayesian priors: α = 1 (codes), α = 4 (help), s² start 1, Beta(1, 1) | 4 | population | empirical Bayes across partners she has known, and Seamless |
| 7 | population code W_pop | fixed draw | Seamless fit | learned on the population (it *is* the selected prior) |
| 8 | o\* inputs: her 2 lags, his 1 lag | 3 | trunk sequence model | none: g's own context does it |
| 9 | linear-probability link (μ + 1)/2, clip 0.01 | 2 | logistic head | same loss, proper link |
| 10 | help-learning gate L > 0.05 | 1 | none | weight every turn by its load |
| 11 | Monte Carlo draws | 16 | numerical | numerical |
| 12 | turn effort c_turn | 0.002 | energy unit | one learned effort cost (CAM3 C11) |
| **Body (innate by Principle 2; listed, not counted)** |||||
| 13 | edges l, b, e; clearance C₀; leaks λ_B, λ_E; shock; food; hook gain G; deficit cap | 0.3, 0.25, 0.3; 0.05; 0.01, 0.005; 0.6; 0.3; 0.15; 1 | per body | b as a temperament prior (AM4 row 5); G from her logs |
| **Test (allowed, listed)** |||||
| 14 | worlds per row (8, 24 or 20), sample sizes, room length 400 | — | — | — |

**Count.**
- **Rules: 2,** both AM1's: the one acting rule (argmin of sampled J) and the intake form.
- **Forms: 4:**
  1. the satiable hinge (Principle 6);
  2. the mutual-gaze hook;
  3. help credited at its lower bound (AM1's);
  4. posterior sampling as the only stochasticity.
- **Own mind values: ≈ 17** (rows 1–12, with rows 1, 4 and 9 counted as 2 each and row 6 as 4), of which row 2 decides E3's size.
- **Failed checks: 9** (F1–F9).
- AN4 adds no set-point, no proximity goal and no gaze target.

---

## 7. Sixth-decision stance, reach, ablations, cost

**Stance.** The boldest claim I can state in equations is this: **a bond between minds with no shared code is a learned do-quantity of the partner over all of her needs**, read through four quantities of one predictor:
- whether he is an other (o\*, code-invariant);
- whether he answers her (κ);
- whether his face tells her about the world in his own way (w_O);
- whether he lowers her forecast load (ĉ).

Only one of these feeds the bond need directly. The rest make him valuable the way a man is valuable to a dog: as an informant and a base. The gaze loop that makes dogs and owners look at each other is the learning of κ inside a satiable need. It is provably not a maximisation, and it predicts that a more responsive partner is looked at less. I do not hedge toward the familiar reading: here the bond is not a feeling about his face.

**What it can express over months:**
- learn a man whose face is unlike anyone's (the alien row);
- tell him from a paraphrasing machine by whether his face has a past;
- greet in proportion to absence and then settle;
- look to him when the world is ambiguous and not otherwise;
- be bolder near him;
- reach harder for a depressed man and still be fed.

**What it cannot express:**
- comforting him;
- harm read from his face;
- her shaping her own expressions *for* him (the brow);
- grief;
- an owner-specific base against a fluent stranger (F2).

**Ablation predictions (Principle 5):**
- **Remove o\*:** a mirror is fed like a man (0.998, shown).
- **Remove κ:** a replay is fed.
- **Remove the own-code head:** an alien-coded man stays at the population code's 0.78 (shown).
- **Remove ĉ:** the secure-base approach effect goes (+0.038 → +0.006, 24 worlds; shown).
- **Remove the preposterior turn value:** turns at objects fall to bond turns only (0.54 → 0.12 per object at 8 worlds, noref), and AM6's coldness returns.
- **Make intake uncapped by deficit:** the farmer raises her turns (Proposition N fails).

**On real data (the operator's decision, as before).**
- o\* is one extra masked-history pass of g.
- The code head is a TTT fast-weight layer whose prior is a Seamless-fitted readout.
- The referencing test needs a third object in the scene, which Seamless lacks. Joint-attention corpora would supply it.
- **Cost:** two extra heads on g (≈ 1–2 M parameters); o\* doubles g's forward pass on his channels at a low rate (1 Hz suffices); the turn adds one candidate to the planner. All are well inside AM1's M1 budget.
