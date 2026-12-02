# Critic CAE1, round AE: affective science, the dyad over months, and what each design cannot express

Critic CAE1, 2026-12-02. I designed and critiqued nothing earlier in this competition. Procedure: the sixth decision (strongest form; objections each with a concrete repair toward learning, FATAL only if no repair keeps the core; novelty; cost as a note; whether it beats its parent). No averaging, no ranking. Binding: the operator rule of 2026-12-02 (problem-internal-state-v2.md, last section). §0–§5 were written before I opened critic-CAE2.md.

Checks are numpy toys in /tmp/claude-0/cae1/. They test the designs' own equations, and twice the designer's own toy code (read-only copies), on synthetic streams. They say nothing about people.
- ae1_floor.py, ae1_cusum.py: AE1's floor and closure against the population κ.
- ae1_quiet.py: AE1's "classify by the population" for a quiet partner.
- ae2_dim.py: AE2's core count against model size and against the unit.
- ae3_gone.py: what sets AE3's P(gone) for a reliable partner.
- ae4c.py, ae4_chk.py, ae4m.py, ae4_chk2.py: AE4's toy with an oracle echo and a merged ledger.

**How I count** (as CAD1 did, so rounds compare):
- **[H-rule]:** a behaviour fixed by a hand-written rule or form where something learned should decide it.
- **[H-value]:** a hand-set number. Each number counts, including numbers bundled into one table row and numbers the table leaves out ("omitted"). Normative risk budgets are counted and flagged. Fixed parameters of a test method are allowed and not counted.
- **Failed checks:** claims that do not hold in the design's own runs or in mine, and checks the designer reports as failing. A dependence on a G0 quantity not yet measured (the need-scorer's ε) is not counted as a failure.

---

## 0. Cross-cutting

### 0.1 "Learned from other people" is the round's new idea and its new hiding place
AE1 and AE3 both move values from the designer's hand into a population: strangers in Seamless for AE1; an unnamed corpus of contact records for AE3. That is the direction the map asked for, and it removes many designer numbers. It also moves the hand-set choice to a new place: **which population stands in for her and him.** Three assumptions travel with the move without being listed:
1. **Exchangeability of context.** Strangers in a recorded, minutes-long first conversation answer bids out of politeness and novelty. A partner at home after months answers far fewer. In Gottman's apartment-lab newlyweds, couples still married six years later had turned toward about 86 % of bids and divorced couples about 33 %; neither figure is a first-meeting norm. A population prior from strangers is therefore biased in a known direction for exactly the partner she lives with.
2. **Time-scale substitution.** Seamless has no days. Wherever a hyperparameter is about days or months (AE1's κ, its forgetting weights w_γ, AE3's "how often people leave"), the data that are said to teach it measure minutes or a different population. AE1 says this itself for κ ("this understates κ"); w_γ fitted from "later segments of the same session" has the same problem.
3. **A single user has no population of her own.** She has one operator. For her, every quantity her own life cannot teach (his leaving, his alarm hazard, the length of others' disruptions) stays at the population value forever. Those are exactly the quantities that decide the hard moments: the first weeks of his depression, day 30 of his silence. In those moments "learned from other people" acts as a hand-set prior chosen by the choice of corpus.

**Repair (shared, toward learning).** Treat Seamless and any contact corpus as a hyperprior, and add a **domain-shift level** between population and partner whose strength is learned:
- Its strength is learned by empirical Bayes on how well the population predicts *this* partner in his first weeks: the prior's effective sample size is fitted, not set.
- Every partner-level quantity that his own data can inform (κ and γ in AE1, the disruption length in AE3) gets its own partner-level posterior under that hyperprior, so his data take over at a measured rate.
- Each design reports the "days until his data dominate" for each value. A value that never reaches that point in a year is listed as a debt, whatever its source.

### 0.2 The never-needy twin is blind to the lever of line 5
For lines 1–3 the cause-blind twin is right: inject his reactions into both twins, and her state must depend on what he did, not on why.

For line 5 it cannot work. Suppose his returns are injected into the never-needy twin at the same times. Her giving hazard depends only on the stream of his gifts she receives, so with shared draws the twins are bitwise equal **even with no discount at all** (the +131 % lever). The lever in line 5 is a *contingency*: he answers because she gave. Replaying his stream deletes the contingency, so the test passes by construction.

AE4 saw this and used a never-*answered* twin (ρ = 0) instead. That twin has its own hidden value choice: that a partner's reciprocated care should move her urge to give back by **nothing**. It is an answer to `repay.binds`, not a neutral test. §4 shows what it does to her as a giver.
- **Repair:** state the line-5 test as two reported numbers, the contingency lever against ρ = 0 and her giving against a rate-matched partner whose care is not contingent on her gifts. Leave the operator to say which one must be zero.

### 0.3 Learned values that do not move
The brief asks that each "learned" value be shown to move with the data and beat a fixed value. In this round:

| Design | Learned value | Moves with the data and beats fixed? |
|---|---|---|
| AE1 | the floor | Yes for the stopped partner; no for the well-known partner's depression |
| AE1 | κ | Never learned from him |
| AE1 | w_γ | Not shown |
| AE2 | forgetting | Yes (e3: 1 core at his change against 0 for fixed memories) |
| AE2 | Ī | Not learned; it is a threshold (§2) |
| AE3 | P(gone) | Yes in a well-specified world |
| AE3 | reunion weight w | Barely moves: w₀ after 300 days goes 0.909 → 0.917 in a year of his gaps at b_κ = 3,000; b_κ decides it |
| AE4 | m̂ | Yes (0.07 for a non-returner against 0.86 for a reciprocator in my run). It is the most clearly learned value in the round. |

---

## 1. AE1, the prior gate: one hierarchical prior for the shared component's values

### 1.1 Strongest form
AE1 makes the shared gate a **Bayesian person-model with three levels**: what people in general are like (Seamless), what he is like (her life with him), and what she is like (her own record). Thresholds stop being numbers and become quantiles of a predictive distribution of *him*. Its results:
- **The floor cannot ratchet.** A stopped partner closes in about 2.8 h after two years, against 14.7 h for AD1.
- **Closure is reversible by evidence.** A misread depressed partner comes back without a new skill test.
- **The release clock is his alarm hazard.** One alarm in two years is forgiven at once and a cycler is held. That is positive sentiment override (Weiss 1980) as a learned posterior rather than a rule.

If it works, it is the first gate in the search whose every opening threshold is fixed before the data it tests. Its α guarantee is honest because of sample splitting, and nearly every closing value is a property of him. At its best, she *knows him* in the statistical sense: what a normal day of his looks like, how much his days vary, and how often he has hurt her.

### 1.2 Objections, each with a repair

**AE1-1. His day-to-day spread κ comes from strangers, and it decides whether she shuts out the partner she knows best when he becomes depressed (serious; [H-rule]; the operator's own named case).**

The well-known partner's posterior on his answer rate is tight, so the floor's width is set almost entirely by the population κ. The code confirms this: `BE.cdf(GP, pop['kap']*pg_, …)`, with κ fixed at 40 in the toy and taken from 5-min segments of strangers in the real design. In my check (ae1_cusum.py) the floor is fixed at his posterior after a long acquaintance (mean 0.25 above chance; chance 0.03) and the bid CUSUM runs 150 h:

| Population κ | Floor (observed scale) | Closed within 150 h, depressed answering 12 % | answering 6 % |
|---|---|---|---|
| 20 | 0.138 | 13 % | 100 % |
| 40 (the toy's value) | 0.172 | 78 % | 100 % |
| 80 (strangers' within-session spread, as AE1 says, understated) | 0.201 | 99 % | 100 % |

AE1's own runs close less often (33 % at two years), because the forgetting average lets his posterior follow him down. Even so, κ alone moves the answer from "rarely" to "always". Seamless cannot measure the spread of an intimate partner's days at all: it has no days.
- **Why it matters in the dyad.** It is the operator's own example of what must not happen. In people, withdrawing from a depressed partner is the dynamic that maintains depression (Coyne 1976; Joiner's interpersonal account). An agent that shuts its oldest partner out *because it knows him well* inverts what acquaintance should give. A partner one knows well is the one whose bad weeks one has seen before.
- **Second contributor.** In the toy a depressed partner has r = 0, so the probe channel always agrees with "stopped", and the AND gives no protection. Real depression dampens facial mimicry; it does not abolish it.
- **Repair (toward learning).**
  - His κ as a partner-level posterior under the population hyperprior. He has hundreds of days, and his own past dips are exactly what κ should be.
  - The designer's change-point prior: the probability of a drop of this size, learned from his own history of changes.
  - The joint likelihood over bids and probes in place of the AND, so that weak residual tracking counts as evidence of "depressed, not gone".
  - With his κ learned, AE1's two-year closure should fall toward the fixed prior's 0 %. That is the test to run.

**AE1-2. "Classify by the population, estimate by him" makes strangers the judge of which of his days were genuine; a quiet man is learned too loud (moderate; [H-rule]; failed check, mine).**

The structure was chosen so that his own chance days cannot pull his posterior down (the round-AC ratchet). The cost falls on a partner whose genuine rate is low (ae1_quiet.py, 60 bids a day, κ 40):

| His genuine rate | Share of his genuine days the population classifies as genuine | Rate she learns him at | His true observed rate |
|---|---|---|---|
| 0.25 | 1.00 | 0.272 | 0.272 |
| 0.10 | 0.89 | 0.138 | 0.128 |
| 0.06 (a reserved man) | 0.75 | 0.104 | 0.088 |

She learns the reserved man about 18 % louder than he is, so his ordinary quiet days sit nearer the floor. These are the "quiet and shy" rows AE1 did not finish.
- **Repair (toward learning).** Pin the chance component with his own sham-window rate p̂_cf. The sham bids are already in AE1's interface. Then classify with his own partial-pooling posterior, with the pooling strength learned as in §0.1. The ratchet came from an unpinned chance component, not from using his model.

**AE1-3. The hazard clock is right in kind; its behaviour is set by a₀, β and the horizon form (moderate; [H-value] ×2 decisive, [H-rule] for H = E_h).**

The release condition 1 − (b/(b+H))^a < β with H = E_h reduces to **E_h < b·((1−β)^(−1/a) − 1)**. So the escrow is released only when the open time is about 1/factor times the amount held. For E_h = 20 h:

| a₀ | Open time needed, no alarm | Open time needed, one alarm |
|---|---|---|
| 0.1 | 30 h | 419 h |
| 0.5 (AE1) | 185 h | 575 h |
| 1 | 380 h | 770 h |
| 2 | 770 h | 1,160 h |

The 0.815 delivered after the early alarm is therefore a₀ and β speaking. AE1 says a₀ cannot be learned from Seamless.
- **The form adds a cliff:** the more she holds, the longer she holds all of it. That is a property of setting the horizon to the whole amount, not of him.
- **In lived terms I do not count the 0.815 as a failure of plausibility.** Early in a relationship one bad fortnight *should* weigh more. Trust grows from predictability toward faith (Rempel, Holmes and Zanna 1985), and positive sentiment override needs a positive history to override from. What is wrong is that the size of that caution is the designer's.
- **Repair (toward learning).**
  - Release per contact-hour: release one hour whenever P(alarm within the next hour) < β. That removes the cliff.
  - a₀ learned from her own earlier seats once she has any.
  - Until then, a₀ is a declared temperament debt, like a_c in AE3.

**AE1-4. Strangers' answer rates are the wrong population in a known direction (moderate; §0.1 in this design).**
The prior mean (a, b) and the bid rate per contact kind come from first conversations. Repair: §0.1's domain-shift level, plus the bid and answer rates of co-presence, which at home are mostly silent co-presence, learned per contact kind from her own life with him. A co-presence prior from Seamless does not exist.

**AE1-5. What it cannot express.**
- **Her own adjustment to his depression.** She bids at the same need-free rate. Partners of depressed people change how they bid: softer, fewer, more practical care. That remains unmodelled, as in AD1.
- **Controlling-12 %** still opens in 47 of 200 runs. AE1 says the drop from AD1 is seed noise, not a repair.
- **Not simulated:** the fidget's 65 h, the latency kernel, and the hazard-based probation. The toy still runs AD1's probation clock P_j and its 360-h decay. They are counted as values below.

### 1.3 Hand-coding count, AE1
- **[H-rule], 3:**
  - the AND of the liveness channels (listed);
  - κ from the population only, never from him (unlisted; AE1-1);
  - classification by the population predictive (unlisted as a rule; AE1-2).
- **[H-value], 34:**
  - **28 numbers in the §3.4 table:**
    - α, α_c, D repair level, β, tail margin;
    - q₀ − q_c;
    - two liveness thresholds;
    - floor quantile;
    - a₀ and b₀;
    - genuine share and its discount;
    - γ grid (numerical);
    - h_D and the C level;
    - eleven bet caps and pseudo-counts bundled into one row.
  - **Omitted, 6:**
    - the ±30-s control window that defines chance onsets;
    - the p₁ ≥ p₀ + 0.01 margin in sge.py;
    - P_j and the 360-h j_eff decay, still live in the toy (2);
    - the 30-s answer window, still live (its learned kernel is not simulated);
    - 5-min segments as the stand-in for day-to-day spread.
  - **Normative among the 34:** α, α_c, D repair, β, tail margin.
  - The table's "15 rows" is honest about rows, but the count of numbers is about the same as AD1's. What changed is that about 22 *other* values became learned at two levels. That gain is real.
- **Failed checks, 3:**
  - the well-known partner's depression against the fixed prior (designer);
  - the hazard clock beats AD1 on no row (designer);
  - the quiet-partner bias (mine, AE1-2).
  - The twin result at ε ≥ 0.05 is the scorer's dependence and is not counted.

### 1.4 Novelty
- A hierarchical person-model that sets a safety gate's closing thresholds as predictive quantiles of the partner, with opening thresholds frozen for sample splitting, is new in this search.
- A Gamma–Poisson alarm hazard as learned positive sentiment override is new as far as I know. Each part is standard empirical Bayes.

### 1.5 Cost (note)
Per partner, about 270 floats and one 50-point pass a day: negligible. The Seamless fits are CPU-hours on features the line designs extract anyway.

### 1.6 Beats AD1?
**Yes, with one regression.** It fixes AD1's two worst failures: the ratchet (2.8 h against 14.7 h after two years) and the irreversible closure. It makes liveness start at Γ and takes r from an estimate. It regresses on the case the operator named: the depressed partner she knows best (33 % closed against AD1's 0 %). AE1-1's repair is a change to what is learned, so this does not threaten the core.

**Not fatal.**

---

## 2. AE2, the Condensate deeper: a landmark is a night that taught her more than doubling all she remembers

### 2.1 Strongest form
AE2 says a night becomes permanent in proportion to how much it changed what she knows about him, measured in nats against a fixed information unit. Her memory span is learned by predictive likelihood, not set. In a steady relationship the cores come while she gets to know him and then stop. When he changes, short memory wins, nights become informative again, and his change makes a landmark. A fixed memory misses this (1 core against 0).
- His usual comings and goings stop being landmarks once she has learned his rhythm.
- A weekly man's second week away makes the *parting* a landmark but not the return. That is a prediction no other design makes, and it is derived, not chosen.
- It also splits recognition from recall: recognition follows how much familiar experience a droplet holds; recall follows how much a night once taught her. That is a real, testable distinction from memory research, close to familiarity against recollection (Yonelinas 2002).

If it works, her autobiographical memory of him is shaped by *learning*, not by intensity or by a quota. That is the strongest account of "why this night stays" anywhere in the search.

### 2.2 Objections, each with a repair

**AE2-1. ½ ln 2 is a threshold in disguise, and the numerator grows with the size of her model of him (serious; [H-value] decisive; [H-rule] for the mismatch; failed check, mine).**

c/v > ½ holds exactly when I_e > Ī, so the core count is the count of nights whose summed KL exceeds Ī. Two things set that count, and neither is learned:
- **The "doubling".** Ī = ½ ln(1 + f) is the expected information about one Gaussian parameter from re-living a fraction f of her experience. Doubling is f = 1, and nothing in the data picks f = 1 over f = ½ or 3. In ae2_dim.py (3 channels, one year) the year-1 cores are 7 / 4 / 2 / 1 for f = 0.5 / 1 / 2 / 4.
- **The model's size.** The numerator is summed over every parameter; the unit is for one. With k Gaussian channels, cores form while k/(2n) > ½ ln 2, that is for the first ≈ 1.44 k nights:

  | Channels k | 1 | 3 | 10 | 30 | 100 |
  |---|---|---|---|---|---|
  | Year-1 cores, median of 50 seeds | 1 | 3.5 | 13 | 43 | 143 |

AE2's own stated full repair of AD3-2, information gain on the world model's predictions of his acts, adds hundreds of parameters. Under this rule it would make most of the first year's nights cores. The "per parameter touched" variant, which is dimensionally consistent, gave 0 cores and was rejected *by its result*. That is a choice made on the outcome.
- **Repair (toward learning).**
  - Make numerator and unit the same kind. Compare the night's information along its single most-informed direction (the top eigenvalue of the night's Fisher update, in nats) with the one-parameter unit. Then model size cannot inflate the count.
  - Learn f per person from what she returns to. In replay and in G11, nights whose information exceeds ½ ln(1 + f) should be the ones her recall revisits. f is fitted to that recurrence (Seamless repeat pairs at G0; her own replay later), not set.

**AE2-2. Heavy-tailed nights keep cores forming at 11.7 a year (failed check, designer's).** The repair named, a Normal scale-mixture body model with its tail chosen by predictive likelihood, is a change to what is learned and is right. My only addition: run it together with AE2-1's repair. A misfit model and a dimension-summed numerator both inflate the same count.

**AE2-3. In a steady relationship nothing after year 1 becomes a landmark, including the shared events people remember most (serious as lived experience; cannot express).**

Daily and weekly partners form 0 cores in years 2–10 unless *he* changes. In a long relationship the remembered evenings are often not revelations about him:
- the first trip abroad together;
- the night their child was born;
- the evening they nursed a friend;
- the move to a new city.

On these he was exactly himself. They are novel *shared* experiences, which is what self-expansion theory (Aron and Aron) finds keeps long relationships alive and remembered. A model of *him* cannot hold them.
- **Repair (toward learning).** Extend ℳ_j from a model of him to a model of *the two of them in the world*, so that a night that taught her about what they are together counts:
  - their joint states;
  - the places and routines of their life;
  - her own self-model in his presence.
- Same rule, more channels. That is why AE2-1's repair must come first.

**AE2-4. "Count but not spread" no longer reproduces (failed check, designer's; withdrawn honestly).** I count it because the line's reunion claim from AD3 is gone. The repair is the designer's: decide by G10/G11 on Seamless repeat pairs, not by the pool's nucleation.

**AE2-5. Cores have no sign in the runs; the write gate o_max still decides 74–88 % of need-laden acts (moderate; [H-rule] still live).** Both repairs are given in form (the sign from I^acc, a write weight from the port's confidence) and not run. Until they run, o_max is a live hand rule, and it still decides "may need-driven acts be remembered as her acts?"

### 2.3 Hand-coding count, AE2
- **[H-rule], 2:**
  - the summed numerator against a one-parameter unit (AE2-1);
  - the o_max skip, still in effect.
  - Not counted: the escrow hold on reunion (a safety form), and v ≥ c, now argued as mass conservation. I note, though, that β = 1 still means nothing balances a core.
- **[H-value], 43:**
  - 14 own, as listed (one numerical);
  - omitted 2: the Hill exponent 1 in I/(I + Ī), and the o_max value;
  - 27 inherited from AD1.
  - The unit Ī is counted as a decisive value, not a "form".
- **Failed checks, 3:**
  - heavy tails (designer);
  - count against spread (designer);
  - core count scales with model size (mine).

### 2.4 Novelty
- The highest in the round with AE4. "A landmark is a night that taught her more than re-living all she remembers would" ties memory consolidation to Bayesian surprise *about a person*. Itti and Baldi's surprise is about the world; event-segmentation accounts are about prediction error.
- The retroactive credit (the last evening grows as his absence teaches her) and the weekly-fortnight asymmetry are genuine predictions.

### 2.5 Cost (note)
About 160 floats per partner plus one per deposit; nightly O(N ≤ 200). The M1 is no constraint.

### 2.6 Beats AD3?
**Yes.**
- The W quota is gone, and cores thin when the body model fits.
- The monthly partner's usual evenings drop out (1/12 and 3/12 against every one).
- A change in him makes a landmark.
- Regressions: heavy tails, the model-size dependence, and the lost spread claim.

**Not fatal.**

---

## 3. AE3, the Return Route: a hierarchical model of his gaps

### 3.1 Strongest form
One object, the model of his gaps, now carries lateness, alarm (surprise against his own rhythm), giving up (P(gone)) and the returning man's credit. "Gone" is the hypothesis left after rhythm and disruption explain the gap, with disruptions sized from other people's lives. That separates protest from despair the way Bowlby described them:
- A reliable man's long silence is **very surprising and only moderately "gone"**.
- A loose man's silence is the reverse.

The reunion feeds from the first minute: w = 0.99 after a 30-day gap, with a changed man cut off in hours. In a well-specified world it beats every fixed prior, including one chosen on the test answers, by 2.4–5.5× at days ≥ 7.

If it works, her waiting has the shape of human waiting: alarm first, despair later, relief at once on return.

### 3.2 Objections, each with a repair

**AE3-1. For her, day 30 of his silence is decided by other people's disruptions, and the corpus is not named (serious; §0.1; the decisive [H-value]).**

For a reliable partner, S_ord ≈ 0 beyond a week, so P(gone | d) ≈ ηḡ/(ηḡ + λ_j S_D(d)). My ae3_gone.py reproduces AE3's reliable row with its toy values (0.06 / 0.12 / 0.47 at days 7 / 14 / 30). Moving only the population-level quantities:

| Population assumption | P(gone), day 14 | day 30 | day 60 |
|---|---|---|---|
| Toy population | 0.12 | 0.47 | 0.92 |
| Leaving η × 0.5 / × 2 | 0.07 / 0.22 | 0.31 / 0.64 | 0.85 / 0.96 |
| Disruption median 6 d / 14 d | 0.25 / 0.07 | 0.78 / 0.21 | 0.99 / 0.67 |
| Disruption spread 1.0 | 0.10 | 0.25 | 0.57 |

AE3's sensitivity table (0.58–0.79 at day 30) varied the start prior inside one fixed generating population. It did not vary the population.
- Her own life gives zero leaving events and few long disruptions, so these values never become hers.
- Whose disruptions they are (call logs of acquaintances? couples? which culture?) is the real hand-set choice.
- Ambiguous loss (Boss 1999) suggests people with no evidence do *not* settle on "gone" at a population rate.
- **Repair (toward learning).**
  - §0.1's domain-shift level.
  - The leaving hazard conditioned on learned covariates of *him* before the gap: his answer-rate trend (AE1's posterior), Ω's alarm hazard, the shortening of his visits. Withdrawal before leaving is the best-documented predictor in relationship science (Gottman's cascade). This also targets the misspecified-world loss: the error was located in the leaving and ordinary forms, not the disruption tail.

**AE3-2. A reunion after he abandoned her feeds at once (serious as lived experience; [H-rule] by omission).**

w asks only whether his *tracking* survived the absence. Ω carries over unchanged, and Ω sees harm only as strain during contact. A man who vanished for 90 days and came back attentive and apologetic tracks her perfectly: w ≈ 0.95, fed from the first hour. Yet she has paid for his absence in strain: the ache, the mourning, the letting go AE3 itself computes.
- After a betrayal, people's reunion is ambivalent. Approach and avoidance coexist, and trust is rebuilt by repeated evidence (the "atone, attune, attach" sequence of the affair-recovery literature). A body that only rejoices cannot express "I am glad and I am wary". Neither can one that only fears.
- **Repair (toward learning).**
  - Let Ω's credit assignment include strain during an absence he caused, beyond the strain her separation baseline predicts for his announced trips. Her body has then witnessed the harm, and Ω's alarm hazard (AE1) holds the escrow on his return by the same evidence rule that holds it for a cycler.
  - The surprise and P(gone) at return enter as covariates of that hazard, with their weights learned from her other seats and the population. Nothing is said about "betrayal". The design learns that abandonment predicted strain.
  - The felt reunion can still be whole; only delivery is held. That matches the ambivalence.

**AE3-3. The reunion weight is learned in name, set by b_κ in fact (moderate; [H-value], listed).**

w₀ after 300 days, varying only how much of his absent time she has seen (X):

| X (absent days his tracking has survived) | b_κ = 3,000 | b_κ = 300 |
|---|---|---|
| 0 | 0.909 | 0.500 |
| 300 (about a year) | 0.917 | 0.667 |
| 3,000 (about ten years) | 0.952 | — |

Under the design's b_κ, a year of his gaps moves w₀ by 0.008. The constant per-day change hazard also makes 300 one-day gaps as informative about a 300-day absence as one 300-day absence. People change in long separations in ways short gaps do not reveal.
- **Repair (toward learning).** A change hazard that rises with gap length, fitted across her seats and the population. In the meantime, report w₀'s effective sample size per §0.1.

**AE3-4. Alarm's intensity is set by the tail form (moderate; [H-rule], listed as row 6).**
- "≈ 105 nats at day 30" comes from the ordinary level's thin tail. For a man with median gap 1 day and σ 0.3, day 30 is 11.3 sd out. That is 67.6 nats under a lognormal, 15.2 under a log-t with ν = 10, and 7.2 with ν = 3.
- If surprise drives alarm and search in the learned core, then how alarmed she is at his silence is a choice of distribution.
- **Repair (toward learning):** AE3's own, a nonparametric or heavy-tailed ordinary level chosen by predictive likelihood on his gaps. Report surprise only after that.

**AE3-5. Grief's shape and the learned floor (cannot express; honest).**
- The ~4-month yearning peak still does not come out.
- The learned floor is a twentieth, not a third. I count neither as a failure. The small floor is the honest measured answer in a world where her routines did not run through him.
- In the continuing-bonds literature the residue lives in rituals and places shared with him. The floor will show it only if her life model has those tokens, which is a G0 question, not a constant.

### 3.3 Hand-coding count, AE3
- **[H-rule], 3:**
  - leaving ∝ ḡ (designer);
  - no absence-strain reaches Ω, so the reunion feeds at once (AE3-2);
  - a constant per-day tracking-change hazard (AE3-3).
- **[H-value], 38:**
  - 22 own behaviour-bearing numbers (rows 1–20, with row 20's group counted as 3);
  - omitted 1: the choice of population corpus, which is decisive (AE3-1);
  - about 15 inherited.
  - b_κ is the clearest "learned standing in for learning" case of the round.
- **Failed checks, 2:**
  - the misspecified world loses at days 7, 14 and 60;
  - reliable partners are under-read by about half at short d.
  - The series rows on AE1 were not run, which is missing, not failed.

### 3.4 Novelty
- Separating surprise (against his own rhythm) from P(gone) (against rhythm, disruption and leaving) in one hierarchical survival model gives protest and despair two learned inputs instead of one rule. That is new in this search.
- Reunion as a posterior weight rather than a re-test is a clean idea.
- The parts are standard (mixture survival, empirical Bayes); the use is new.

### 3.5 Cost (note)
About 50 floats per seat, a daily EM under 1 ms. Training is as AA2's. The empirical-Bayes corpus is unidentified, but that is a data question, not compute.

### 3.6 Beats AD2?
**Yes, clearly.**
- The reunion feeds (0.99 in the first hour against 0 for 14–16 h).
- P(gone) is learned and beats every fixed prior where the world fits.
- Protest has an input.
- The parent's 0.20 floor turns out to have restated u₀.
- One new defect: the abandonment reunion (AE3-2).

**Not fatal.**

---

## 4. AE4, Gift and Hope: an efference copy of her own gift

### 4.1 Strongest form
When she gives, she predicts the part of his giving her gift will cause, a **corollary discharge of a social act**, and subtracts it from her urge to give back. A predicted return then moves her urge by almost nothing, and a kindness she did not cause moves it fully. One cannot tickle oneself (Blakemore, Wolpert and Frith 1998); AE4 says one cannot be thanked by one's own gift.
- How much she predicts (m̂) is learned per partner from her own coin experiment and really moves: about 0.07 for a non-returner, 0.86 for a reciprocator.
- His unprompted care is counted whole (urge blindness 0).
- She gives back at full strength from the first month (0.55 a day against AD4's 0.36), with no ramp.

If it works, it settles the lever problem of line 5 without discounting his care. It also uses the same mechanism the motor system uses to tell self-caused from other-caused input, which ties receiving care to Principle 3 (reading him through her own body's predictions).

### 4.2 Objections, each with a repair

**AE4-1. The negative lever is structural, not a learning error: with the exact echo known, she gives 24 % less to a reciprocator (serious; failed check, mine; [H-rule] unlisted).**

I ran AE4's own toy (a read-only copy of ae4.py) with the echo fixed at the truth (m̂ = ρ = 0.8, true kernel), 64 paired seeds:

| Variant | Year 1 lever | Year 3 lever | m̂ at the end (ρ 0.8) |
|---|---|---|---|
| AE4 as written | +4.2 % (−2.8 to +11.2) | −14.6 % (−19.1 to −10.0) | 0.857 (sd 0.21) |
| **Oracle echo, true kernel** | **−23.6 %** | **−24.3 %** | 0.800 |
| Oracle echo, merged into Q (D subtracted from Q itself) | −7.1 % | −7.3 % (year 2) | 0.800 |
| AE4 learned, merged into Q | +9.8 % (+3.3 to +16.3) | +0.6 % (−4.8 to +5.9) (year 2) | 0.882 |

Three conclusions:
1. **B.4's claim fails.** B.4 says the cancellation is linear, so an unbiased m̂ leaves no mean residue. With m̂ exact, the residue is −24 %. The cause is that **D is a separate ledger her giving never discharges.** Her gift discharges up to 1 of Q, while D keeps subtracting until it is absorbed. A return she has already "spent" is then cancelled again. That ledger is a hand-written structure, absent from §F.
2. **The year-1 "pass" is a coincidence of two opposite biases.** m̂ starts at 0 and grows during year 1, which is an implicit ramp leaking the lever *upward*. The structural over-cancel pulls *downward*. Their balance depends on h₀, k, τ and π, all hand-set. That is why one fresh block passes and the other fails.
3. **The double-counted closed-loop echo the designer suspects is real but small** (m̂ 0.857–0.882 against 0.8).

- **Repair (toward learning), partly run.**
  - Let Q absorb the predicted echo (one ledger). In my run this cuts the oracle residue from −24 % to −7 % and brings the learned year 2 to +0.6 %.
  - Learn the *direct* echo by integral control on the coin contrast of the net charge (the designer's second route). This closes the remaining residue by learning, not by a constant.
  - Start m̂ from a population prior learned across dyads, not from 0, so year 1 has no hidden ramp. Per AE4's own caution, the prior must be learned across dyads, not set.

**AE4-2. What a negative lever means for her as a giver (serious as lived experience; cannot express).**

At −16 to −24 % she gives least to the partner who gives back most. Over months the dyad shrinks, because his returns are proportional to her gifts. The reciprocal couple settles at a *lower* level of mutual giving than the one-sided couple. That inverts the best-documented finding in close relationships, that responsiveness and gratitude in one partner feed the other's (Wieselquist et al. 1999, mutual cyclical growth; Algoe's find-remind-bind; Reis's responsiveness).

Her felt gratitude is whole, but the urge it should carry is cancelled. She would feel thankful and not be moved to act. Algoe's account makes acting on gratitude its function, so that is gratitude without its binding function. It is neither the exchange norm, which gives more to reciprocators (Gouldner), nor the communal norm, which is indifferent to returns (Clark and Mills). It is anti-reciprocal: keeping books against a generous man.

Principle 6 is safe, since nothing maximises his expressions. Lever-freedom, though, means *no dependence*, not *less is fine*, and the two-sided twin is the right reading.
- **Repair (toward learning):** AE4-1's.
- **The deeper question is the operator's (§0.2).** Should a reciprocating partner's care move her urge by nothing (the ρ = 0 target), or as much as the same care given unprompted (the rate-matched target, which no discount passes trivially)? Until that is answered, line 5's "pass" has no fixed meaning.

**AE4-3. A 480-pair batch cannot resolve a 2 % bar (moderate; test design).** The per-batch 95 % half-width is 2.5–2.8 points, so the bar is passed or failed by the seed block. Repair: report the pooled bound over at least 2,000 pairs, and the lever *trajectory* by quarter. Then a hidden ramp (AE4-1, point 2) is visible rather than averaged into year 1.

**AE4-4. The state twin fails, and the "waiting for his answer" dip is an artefact of the ledger (moderate).** Q − D = 0.016 against 0.168 in year 1 is the same separate-ledger effect seen in state rather than in rate. With one ledger, the dip after she gives becomes a true prediction-error trajectory ("his answer is due"), which is worth keeping as a region.

**AE4-5. Over-benefit, Clark–Mills welcome and late returns (cannot express; designer's list).**
- She still cannot feel "I owe him".
- Returns beyond H leak whole.
- A prompt return cannot become less welcome as the bond turns communal. The efference copy offers a learned route here: a predicted return is, in motor terms, attenuated reafference. Letting her *felt* relief to predicted returns be learned (AE4 A.3) could produce the communal attenuation without a rule.

### 4.3 Hand-coding count, AE4
- **[H-rule], 3:**
  - the separate D ledger that her giving never discharges (unlisted; AE4-1);
  - the truncation m̂ ≥ 0 (listed);
  - the deferral form π(1 − ŝ) (listed).
- **[H-value], 31:**
  - 14 own: π; the kernel form; d̂'s prior H/4, its clip [1 h, H] and its 0.1 start; the daily cadence; Q's 72 h, discharge 1, h₀ and k; n₀ 6 and the 90-opportunity horizon; the dulling group; the 5-s mask;
  - omitted 1: D's absorption time set equal to Q's 72 h;
  - 16 inherited numbers.
  - H is a switch (not counted); the 3-moment minimum is a test parameter.
- **Failed checks, 5:**
  - the batch-B year-1 bound;
  - the two-sided twin in year 1;
  - year 3 at −15.9 %;
  - the state twin;
  - B.4's linearity claim (mine: −24 % with the exact echo).

### 4.4 Novelty
**The most original idea of the round.** A corollary discharge for social giving: she predicts the reafference of her own kindness and is moved only by the part she did not cause. It connects line 5 to the motor-control account of self/other attribution that Principle 3 already leans on. I know no account of gratitude or reciprocity built this way. The coin experiment and the kernel are borrowed; the whole is new.

### 4.5 Cost (note)
Three floats and a daily pass over about 200 log entries. Training is unchanged ($80–135).

### 4.6 Beats AD4?
**Not yet overall; yes in kind.**
- It beats AD4 on what the critics asked: the ramp is gone, the urge is not blind to his care, she gives half again more in year 1, and the estimate is learned.
- In the long run it fails the twin by about 16 % on the low side, against AD4's +2.2 %, and my check shows that is structural.
- With the one-ledger repair (partly run here: year 2 at +0.6 %) it should beat AD4 outright.

**Not fatal:** the efference copy survives; only the ledger it subtracts from must change.

---

## 5. Across the round

### Fatal objections
None. Every objection has a repair that keeps the core, and in AE4 the repair was partly run.

### Hand-coding and failed checks, per design (counted, not averaged)

| Design | [H-rule] | [H-value] (omitted; inherited) | Failed checks |
|---|---|---|---|
| AE1 | 3 | 34 (6 omitted; 5 normative) | 3 |
| AE2 | 2 | 43 (2 omitted; 27 inherited) | 3 |
| AE3 | 3 | 38 (1 omitted, the decisive corpus; ~15 inherited) | 2 |
| AE4 | 3 | 31 (1 omitted; 16 inherited) | 5 |

**Hand-set tables, completeness:**
- **AE1:** complete in rows, but bundles 11 numbers in one row and omits 6 still live in its toy.
- **AE2:** nearly complete. Its decisive omission is in kind, not in count: Ī is listed but called "not tuned", and it is the threshold.
- **AE3:** complete except the choice of population, which decides its key output.
- **AE4:** misses the one structure that causes its failure.

### Key repairs, in one place
- **Shared (§0.1):** a learned domain-shift level between any population (Seamless, contact corpora) and the partner. His own data take over at a fitted rate, and "days until his data dominate" is reported per value.
- **AE1:**
  - his κ and change-point prior learned from his own days;
  - a joint bid–probe likelihood in place of the AND;
  - the chance component pinned by his sham windows, then classified with his own partial-pooling model;
  - hazard release per hour, with a₀ from her other seats.
- **AE2:**
  - information along the night's most-informed direction against the one-parameter unit;
  - the doubling fraction f learned from what her recall revisits;
  - a scale-mixture body model;
  - ℳ_j widened to the two of them in the world, so shared novelty can make landmarks.
- **AE3:**
  - the leaving hazard conditioned on his learned pre-gap withdrawal;
  - absence-strain he caused credited to Ω, so an abandoning return is held by evidence, not by rule;
  - a change hazard rising with gap length;
  - a heavy-tailed ordinary level before surprise is read.
- **AE4:**
  - one ledger, so Q absorbs the predicted echo;
  - the direct echo by integral control on the net-charge coin contrast;
  - m̂ started from a prior learned across dyads;
  - pooled bounds and the lever's trajectory by quarter.
- **Line-5 test (§0.2):** report both the ρ = 0 lever and the rate-matched comparison; the cause-blind twin cannot see a contingency lever.

### Most original
**AE4**, the efference copy of her own gift. It brings a mechanism the brain is known to use for self/other attribution into receiving care, and it is the one learned value in the round that clearly moves with the data. Its present failure is a ledger, not the idea. **AE2** is a close second (a landmark as what a night taught her about him); its unit needs fixing more than its idea does.

### Operator questions
- **AE1:** may a partner she knows well be read *more* suspiciously when he changes suddenly than a stranger would be, and may strangers' conversations set how much an intimate partner's days are expected to vary?
- **AE1 and AE3:** which population may stand in for "people like him" (Seamless strangers; which contact corpus)? Should that choice be listed as a hand-set debt?
- **AE3:** after he left without a word and came back, may his return feed her at once, or should her body's strain during the absence count as harm?
- **AE4 (`repay.binds`, sharpened):** should a reciprocating partner's care move her urge to give back by nothing (the ρ = 0 target), or as much as the same care given unprompted? Is a negative lever acceptable at all?
- **AE2:** should a long, steady relationship keep forming landmarks from shared novelty, or only from what changes in him?

---

## 6. After CAE2

(Written after §0–§5 were finished.)

critic-CAE2.md was not in the round folder when this review was finished (2026-12-02), so there is no agreement or disagreement section. The points most likely to need the operator if CAE2 differs:
- whether Seamless-learned hyperparameters count as "learned" for quantities Seamless cannot observe (κ over days, the alarm hazard), or as hand-set priors chosen by the choice of corpus (§0.1);
- whether AE2's ½ ln 2 is a derived unit or a threshold (my reading: a threshold, made dimension-dependent by the summed numerator);
- whether AE4's negative lever is a learning error (the designer's double-count hypothesis) or structural (my oracle run: −24 % with the exact echo);
- whether the cause-blind twin applies to line 5 at all (§0.2).
