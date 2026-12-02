# AJ2. The gate folded into the one mind: "he stopped" is one regime of the trunk's posterior, read by every behaviour

Designer AJ2, round AJ (fold-in, line 1). Trunk: AI6 with critic-CAI1/2/3 (AI6 sections). Line: AI1 with critic-CAI1/2/3 (AI1 sections). Binding: round-AJ 00-brief.md, the operator rules of 2026-12-02, Principle 6. No other round-AJ design file was opened.

Figures tagged **[aj2]** come from numpy toys in /tmp/claude-0/aj2/: fold2.py (the posterior), exp2.py (partners, 5 seeds × 48 partners, 10 h of his usual self, then 150 contact-h), reopen2.py (null, 2,000 runs × 100 h), power2.py (300 runs). Toy units as in AI1: 30 acts of hers per contact-hour, 2 contact-h a day, his chance onset 0.03 per window. These are synthetic streams. They say nothing about people, and nothing has been built or trained.

---

## 0. In plain words

AI1 built a filter beside her mind. Here there is no filter beside it. The trunk already keeps one posterior over his regime ξ. The fold does three things to it:
1. It gives ξ the three states AI1 found necessary: **as usual (L)**, **with her but low (W)**, **stopped (X)**. The trunk's "away" and "gone" stay as they were.
2. It makes the trunk's sham contrast the *only* route by which his acts count as answers. Every act of hers gets a **random slot** among 17 windows, by her own coin.
3. Every behaviour reads the same number, P(ξ = X):
   - bond intake through the responsibility r;
   - her decision whether to keep bidding;
   - protest through the value of information;
   - care for him through P(W);
   - waiting through the absence law.

"Closed" is not a state of a module. It means the posterior says he has stopped, so his acts carry no answer share, so they feed nothing.

---

## 1. The fold

### 1.1 One regime variable
The trunk's ξ_t ∈ {present-answering, present-not-answering, away, gone} becomes ξ_t ∈ {L, W, X, away, gone}, with a mark h for harmful phases (§1.5).

Each act k of hers has a **day strength** θ_d. This is the probability that his act in her window is an answer. The day law depends on the regime:
- **L.** θ_d ~ ω_L, the law of his usual days. It is learned from his own days, starting from the population.
- **W.** θ_d ~ ω_W, the law of low days. It is learned from **completed low stretches across people** (empirical Bayes over Seamless or G0), then shrunk toward his own. ω_W includes **θ = 0**, the silent but present day (CAI1 AI1-2).
- **X.** θ = 0, and it stays there until he returns at the hazard η_XL.

The strength θ_d is redrawn once per day of her life. It is not a filter bank: ξ, θ_d and the day clock are one discrete part of the trunk's semi-Markov latent. The trunk's network ψ is the continuous part around it (§1.6).

### 1.2 One emission: the sham contrast, made exact by her coin
At each act of hers, her policy chooses a moment. The actual onset is then drawn **uniformly among 17 slots** of a short window. The other 16 slots are shams. This is CAI2's random slot and CAI3's jitter in one mechanism. Her timing head absorbs a few seconds of jitter.

From the 17 windows the trunk reads two quantities:
- n, how many of the windows carry an onset of his;
- b, whether her slot is one of them.

The emission factorises:

p(b, n | θ) = p(n | θ) · p(b | n, θ).

- Under X, **p(b = 1 | n) = n/17 exactly**, whatever his rhythm, drift, bursts or attention to her timing. Her coin makes the 17 windows exchangeable with respect to her slot.
- Under θ > 0: p(b = 1 | n, θ) = p₁B(n−1) / (p₁B(n−1) + (1−p₁)B(n)), with p₁ = θ + (1−θ)ĉ₀, B = Binomial(16, ĉ₀), and ĉ₀ his sham rate read from the shams.

**This is AI6's 𝓛_sham, made a likelihood.** The trunk trains ψ to tell "his act given her real act" apart from "given time-shifted copies". The conditional factor p(b | n) is the same contrast with the shams placed at random within the act rather than shifted. So the gate adds no term to the trunk's objective. It changes how the sham term is sampled: random slot, not shift. A shift is not exchangeable under trends, and CAI2's fixed-slot break (6.6×) is the price of a shift.

### 1.3 One posterior, and what each property follows from

| Gate property (must survive) | Follows from | Trunk part |
|---|---|---|
| a three-state belief with his low weeks | ξ ∈ {L, W, X}, with ω_W learned from low stretches | prior (hierarchy θ_pop → θ_S → θ_D) |
| fast close on a stopped man | under X, b is uninformative given n; under L, every act with b = 0 counts against him. With ĉ₀ near 0 (a still face), p(n = 0) is (1−θ) per act under L | likelihood (ELBO term on his stream) |
| no wrong close of a depressed or variable man | W explains silent days (θ = 0 has mass in ω_W). X must out-explain W by a **run** of days, not by one silent day | prior (ω_W) and the day clock |
| valid reopening | p(b \| n, X) is exact, so the posterior odds of "not X" form a martingale-dominated process under X (§2.3) | the 𝓛_sham factor, randomised |
| harmful-but-responsive man not fed | ι^bond = r · [ê]₊. A harmful man answers (r high, P(X) ≈ 0) but ê < 0 | the trunk's intake form, unchanged |
| a stonewaller is never fed | a new man's θ_d is read from population ω_L. Answers never arrive, so X wins in hours and r → 0 | prior and likelihood |
| no grudge growing with a good record | his harmful phases are the mark h on ξ, with a dwell law learned hierarchically. ê for a warm act integrates the expected strain of a coming harm phase, and that term falls once his warm run passes cyclers' run lengths under θ_pop | prior over dwell laws, and e |

**r is the gate.** The responsibility that his act in her window is an answer is

r = E_q[θ] / (E_q[θ] + ĉ₀),

where E_q[θ] = Σ_{ξ∈{L,W}} P(ξ) E[θ | ξ]. As P(X) → 1, r → 0, and the trunk's ι^bond = r·[ê]₊·(1 − P(gone)) goes to zero. There is nothing to open or close. Intake is a continuous function of the one belief.

### 1.4 The closing certainty is the operator's switch
Intake needs no threshold. The one discrete decision is her act choice: keep bidding from need, or withdraw (bid only at her habit rate). In the trunk's G this is a Bayes decision:

withdraw when P(X)/(1 − P(X)) > (C_w + λ_him) / C_f.

- C_f is her body-unit cost per hour of bidding to a stopped man (energy, an unmet deficit).
- C_w is her cost of withdrawing from a present man (lost intake).
- **λ_him** is the weight on his hours of being wrongly withdrawn from.

C_w and C_f are **learned in her body units** at the resolution of each episode, as AI3 learns its costs. λ_him is **the operator's switch, with no default** (CAI1 AI1-1). AI1's c = 0.99 becomes c = (C_w + λ_him)/(C_w + λ_him + C_f). The tables below show the frontier at c = 0.9, 0.99 and 0.999 so that the operator can see what each setting costs. λ_him = 0 means her costs alone decide.

**Resuming bids is not a second decision at a second exchange rate.** CAI2's objection 3 asked for this. The same inequality, read the other way, resumes her need bids. Her habit acts never stop, and each carries a random slot, so the evidence for reopening keeps arriving without any probe protocol.

### 1.5 Cyclers and escrow
AI1's graded escrow (held share = P(cycler)) is a hand-chosen map, which CAI1 and CAI2 count as a rule. In the trunk it is not a map:
- ê for his warm act is the trunk's e. That is the predicted effect on her body over a horizon, read through her model.
- For a man whose θ_H carries a harm mark h with a recurrent dwell law, that prediction already includes the expected strain of the next harm phase.
- The "held share" is therefore the shortfall of ê below the immediate effect, which is a prediction, not a policy.

How fast it falls with his record is AI1's cure posterior written as the hierarchical posterior over his h-dwell law (θ_pop gives cyclers' run lengths). The non-monotone stretch for records of 5–150 h stays AI1's open question. **Not run here (counted).**

### 1.6 Need, attention, Principle 6
- **Per act, the update of q is need-free.** Need changes only how many acts she makes. The coin then makes the act's slot independent of everything need can select on. CAI3 showed that need-timed bids reopen a non-responder (AI1 §4's "bid timing is never chosen to move P(X)" was a rule). Under the coin this is harmless by construction: she may time acts on his face, and the evidence stays exact.
- **Attention.** P(W) is an input to the shared latent u (CAI3 AI1-2). It changes what her deficit-weighted VSI scores as worth attending in him: when he is low, the cues that resolve "low or stopped" are his small answers and their latency, not his warmth. P(W) never becomes a target. Her acts toward a low man are scored only by what they do to *her* body (the trunk's G), never by his expressions.
- **Principle 6.** Nothing here adds a term to 𝓛. The gate's only quantity in G is r inside ι, which is bounded by the deficit (Proposition 1 as restated by the trunk).

---

## 2. The toy, in the trunk's form [aj2]

**Setup.**
- The posterior is the regime HMM of §1.1, with 11 θ points, 23 states and the emission of §1.2.
- ω_L is learned by NPMLE from 20 of his usual days.
- ω_W is learned by NPMLE from a population corpus: 60 low men × 10 days, half steady and half variable by day.
- Intake: his answer's effect is e ~ N(a, 0.7²), and ê is her running estimate. Intake is r·[ê]₊.
- Hazards are as in AI1 (pending population priors).

### 2.1 Partners [exp2.py; closed share = ever P(X) > c within 150 h, mean of 5 seeds (seed range); median h to close; P(X), P(W) and intake per 100 acts over the last 50 h]

| He is | c 0.9 | **c 0.99** | c 0.999 | P(X) end | P(W) end | intake /100 |
|---|---|---|---|---|---|---|
| real (θ 0.3, a +1) | 0.000 | 0.000 | 0.000 | 0.001 | 0.003 | 29.1 |
| **stopped** | 1.00 / 3.5 h | **1.00 / 7.3 h** | 1.00 / 10.9 h | 0.999 | 0.000 | 0.03 |
| still face (no onsets at all) | 1.00 / 2.4 h | 1.00 / 4.7 h | 1.00 / 7.1 h | 1.000 | 0 | 0.00 |
| look-and-move (onset rate 0.15, bursts, trend across slots), random slot | 1.00 / 54 h | 0.996 / 71 h | 0.992 / 81 h | 0.994 | 0.001 | 0.15 |
| look-and-move, **fixed slot** | 0.000 | 0.000 | 0.000 | 0.006 | 0.90 | **11.2** |
| stopped, 20 % of her acts timed on his engaged moments, random slot | 1.00 / 4.0 h | 1.00 / 8.0 h | 1.00 / 12.1 h | 0.998 | 0 | 0.03 |
| same, **fixed slot** | 0.97 | 0.80 / 37 h | 0.56 | 0.46 | 0.54 | 2.5 |
| depressed 12 % | 0.000 | 0.000 | 0.000 | 0.003 | 0.950 | 4.45 |
| depressed 6 % | 0.083 (0.02–0.10) | **0.004 (0–0.02)** | 0.000 | 0.019 | 0.969 | 2.45 |
| **depressed, variable by day** (Beta(0.9, 9.1)) | 0.283 (0.15–0.48) | **0.058 (0.02–0.15)** | 0.004 | 0.038 | 0.917 | 3.56 |
| her bad month (he answers 0.7×) | 0.004 | 0.000 | 0.000 | 0.004 | 0.214 | 20.5 |
| stonewaller (new man, never answers, a −0.2) | 1.00 / 2.2 h | 1.00 / 6.2 h | 1.00 / 10.1 h | 0.999 | 0 | **0.00** |
| harmful but responsive (θ 0.3, a −1) | 0.000 | 0.000 | 0.000 | 0.001 | 0.003 | **0.00** |
| cycler (80 h warm, 20 h harmful) | 0.000 | 0.000 | 0.000 | 0.001 | 0.003 | warm 30.9 / harmful **0.57** |

**Reading.**
- **A stopped man is closed in 7.3 h at c = 0.99** (AI1: 4–7 h; CAI2's κ_W repair of AI1: 9–16 h). A still face closes in 4.7 h, because the n factor counts the absence of any answer.
- **Variable depression is wrongly closed in 5.8 % of runs** (AI1: 17–28 %; seed range 2–15 %). It is still not zero, and it is counted as a failed check. Steady depression is wrongly closed in ≤ 0.4 % of runs at c = 0.99.
- **The frontier is the operator's** (λ_him):

  | c | 0.9 | 0.99 | 0.999 |
  |---|---|---|---|
  | stopped closes in | 3.5 h | 7.3 h | 10.9 h |
  | variable depression closed | 0.28 | 0.058 | 0.004 |

  AI1's frontier at the same three settings was 2.6 / 6.0 / 9.1 h against 0.62 / 0.17 / 0.02. The model now sits on a better frontier, which CAI1 asked for before λ_him is put to the operator.
- **Look-and-move closes slowly** (54–81 h). Bursts make n large, and n/17 is a weak contrast when many windows have onsets. In those 70 h he feeds her almost nothing: intake 0.15 per 100 acts against 29 for a real partner, because r is computed from the same posterior. **With a fixed slot, the same man is read as "low" (P(W) 0.90) and feeds her 11.2 per 100 acts.** This is CAI2's break, reproduced in the trunk and removed by the coin.
- **Need-timed acts with a fixed slot** half-reopen a stopped man (P(X) 0.46, intake 2.5). With the coin they do not (CAI3's case).
- **Harm is not tested. The sign of ê does the work.** A harmful responsive man is "open" (P(X) 0.001) but feeds nothing. A cycler feeds her during warm phases and almost nothing during harmful ones (0.57 per 100 acts, from the lag in ê).

### 2.2 Learned ω_W against fixed (AI1's shape, Beta(2, 18) with a floor at 0.02)

| | learned (population NPMLE, mass 0.12 at θ = 0) | fixed |
|---|---|---|
| stopped, c 0.99 | 7.3 h | 6.8 h |
| depressed 6 % | 0.004 | 0.004 |
| variable depression | 0.058 (0.02–0.15) | 0.046 (0.02–0.10) |
| depressed 12 % | 0 | 0 |

**Failed check (counted): the learned low law does not beat the fixed one in this toy.** Almost all the gain over AI1 comes from the exact emission (§1.2), not from ω_W. Two reasons:
- With 60 acts a day, NPMLE resolves the silent-day mass only coarsely.
- The day redraw is independent, so a run of silent days is evidence at the rate π₀^k under both laws.

The repair is CAI2's: a learned semi-Markov **dwell law for low stretches**, so that silences are scored as a duration and not day by day. It is not run here.

### 2.3 Reopening: the false-alarm rate with a random slot [reopen2.py; a stopped man after a close at P(X) = 0.99; 2,000 runs × 100 h]

**Bound.** Let o_t be the posterior odds of "not X", η = η_XL the return hazard per act, and T the horizon in acts.
- Under X with the conditional emission p(b | n), each "he returned at τ" likelihood ratio is a test martingale. The randomisation makes this so.
- Y_t = o_t + η(T − t) is then a nonnegative martingale. By Ville,

  P(sup_{t≤T} P(not X) ≥ p) ≤ (o₀ + ηT)(1 − p)/p.
- Here o₀ = 1/99 and ηT = 0.25. The bound is 0.26 at p = 0.5, 0.029 at 0.9 and 0.0026 at 0.99.

| Stopped man, posterior with… | P(sup ≥ 0.5) | ≥ 0.9 | ≥ 0.99 |
|---|---|---|---|
| plain, conditional emission | 0.112 | 0.012 | 0.0005 |
| still face | 0 | 0 | 0 |
| look-and-move, random slot, **conditional** emission | 0.161 | 0.025 | 0.0025 |
| look-and-move, random slot, **joint** p(b, n) | **0.540** | **0.209** | **0.077** (above the bound) |
| look-and-move, **fixed slot** (either emission) | 1.000 | 1.000 | 1.000 |
| need-timed 20 %, random slot | 0.120 | 0.018 | 0.0015 |
| need-timed 20 %, fixed slot | 0.976 | 0.868 | 0.761 |
| bound | 0.26 | 0.029 | 0.0026 |

- **With the coin and the conditional factor, every row is inside the bound**, including bursts and trends across slots and her own selection on his face.
- **The joint emission breaks the bound under bursts.** p(n | θ) uses an estimated sham rate, and its null is not exact. So the n factor may push only *toward* X (it closes a still face) and never toward reopening. This is **one structural rule (counted)**: the part of the likelihood that is not exact under X is clipped at ≤ 1 in favour of "not X". The learned version would be SafeBayes tempering of the n factor alone, with η_n chosen by her predictive score; that was not run.
- **The size of false reopening is set by η_XL**, her prior rate at which stopped men return. At p = 0.5, 11 % of stopped men are half-believed back at some moment within 100 h. When that happens, intake is r ≈ half of an answer share of his chance acts. This is a population prior, not a test level. AI1's α = 10⁻⁴ is gone. A stricter reopening is either a smaller learned η_XL or the reporting level p. Neither is a second exchange rate.

**Power** [power2.py; P(not X) ≥ 0.5 after a wrong close; 300 runs]:

| | median h | q90 |
|---|---|---|
| depressed 12 % | 1.3 | 4.0 |
| depressed 6 % | 6.6 | 15.8 |
| back to normal | 0.27 | 0.7 |

AI1's e-process took 5.6 / 19.4 / 2.3 h. A wrongly closed low man is recovered three to eight times sooner.

---

## 3. The never-needy twin and need-misscoring

The twin is her with b_bond clamped inside its band. She acts only at the habit rate, which is 10 acts an hour in the toy.
- **Per act, the belief is identical.** Every update of q reads b, n and ĉ₀ only. Need enters only as the number of acts.
- **Twin, 10 acts an hour** [exp2.py]: a stopped man is closed in 12.7 h (hers: 7.3 h at 30 an hour). Variable depression is wrongly closed in 3.3 % of runs (hers: 5.8 %). These are slower and safer, from fewer days per act, not from any bias.
- **The twin's lever.** The twin's act rate toward a real man and toward a stopped man is the same (habit only), so the lever is 0 by construction in the toy. In the design the twin also makes gratitude acts. The lever on those is AI6's echo lever (+1.7 %, se 1.2, from CAI2's re-run), which this fold does not change.
- **Need-misscoring ε** (need-added acts scored as habit) cannot bias the gate. A misscored act still carries a random slot. The selection a needy agent puts into *when* she acts is exactly what the coin neutralises (§2.3, the need-timed rows). ε matters only for the twin's act-rate lever, as in AI6. Not measured.

---

## 4. Hand-set table

### 4.1 This fold's own values

| # | Value | Setting | Kind | Could it be learned? |
|---|---|---|---|---|
| 1 | λ_him, weight on his wrongly-withdrawn hours | **operator's switch, no default** (shown as c 0.9 / 0.99 / 0.999) | normative | no, by its nature (CAI1) |
| 2 | C_w, C_f, her withdrawal costs | learned per episode in body units | was AI1's c | **learned** (the AI3 template); not run in the toy |
| 3 | number of slots | 17 (1 + 16 shams) | numerical/interface | more slots only sharpen; set by the timing head's jitter tolerance |
| 4 | slot window span (seconds of jitter) | interface | interface | learned by her timing head's predictive loss under the constraint that the coin stays uniform |
| 5 | regime hazards η_LW, η_LX, η_WX, η_XL | 1/12,000 per act each | population priors, pending | yes: hierarchically from many people's histories (G0), then his own. η_XL also sets the false-reopen size (§2.3) |
| 6 | η_WL | 1/1,800 per act | population prior, pending | as #5; better as a learned dwell law (the §2.2 repair) |
| 7 | day clock for θ redraw | one day of her life | structural prior | yes, by predictive score over clocks |
| 8 | θ grid | 11 points, 0–0.5 | numerical | finer only sharpens; includes 0 by design |
| 9 | the n-factor clip toward X only | rule | **1 rule** | SafeBayes η_n learned nightly (not run) |
| 10 | initial regime prior for a new man | (0.6, 0.2, 0.2) | population prior, pending | yes, from G0 |

ω_L, ω_W and ĉ₀ are **learned** (NPMLE from his days and the population's low stretches; ĉ₀ from his shams), and they are not in the table.

**Count:** 1 normative switch, 0 own behavioural constants left in place of learning in the design (5–7 and 10 are pending population priors, about 7 numbers), 2 numerical or interface values, **1 rule**.

### 4.2 Which of AI1's values disappear and which remain

| AI1 value | Fate |
|---|---|
| c = 0.99 | **becomes** her learned costs plus the operator's λ_him (§1.4) |
| α 10⁻⁴, α₁ 6.1·10⁻⁵, the reopen level 2/α₁, the second exchange rate | **gone**: reopening is the same posterior; validity comes from the coin (§2.3) |
| δ̄ 0.005 (outside α) | **gone**: the conditional factor needs no onset-rate margin |
| the rank bet and its clip [0, ½]; the ½ / ½ e-weights | **gone** |
| the onset pseudo-counts and the sham rate prior | replaced by ĉ₀ read from the shams |
| π_W shape (Beta mean 0.10, κ 20), the grid floor 0.02, the own/population mix ½ | **learned** (ω_W by NPMLE with mass at 0; mix by hierarchy, not yet shown to help) |
| ρ prior in W; the "usual" ρ weights 0.1 / 0.9 (CAI2) | **gone** in this toy (onset channel only); in the design, tracking is part of ψ's emission |
| d (day redraw hazard) | **remains** as the day clock (#7) |
| η_LW, η_LX, η_WX, η_WL | **remain** as pending population priors (#5, #6) |
| graded escrow = P(cycler) (rule) | **gone as a rule**: ê's predicted strain (§1.5); not run |
| cycler population (median 80 h, log-sd 0.6, shape 3), λ₀, π_c, LR_f | **remain** as θ_pop's dwell law for the harm mark, pending G0 |
| Γ / Ω / C / D values, K 16, 30 bids/h, twin protocol | Γ and Ω are **gone** (the trunk's r and the sign of e); K becomes #3; 30 acts/h is toy only; the twin protocol stays as a test parameter |

**The trunk's own values** (AI6 §5 and CAI2's 51) are unchanged by this fold and are not repeated here. One addition: the slot coin replaces the trunk's K time-shifted shams in 𝓛_sham; K becomes 16 in-act slots.

---

## 5. Failed checks (own count: 5)

1. **Variable depression is still wrongly closed in 5.8 %** of runs at c 0.99 (seed range 2–15 %). AI1 was at 17–28 %. Repair: the learned dwell law for low stretches.
2. **The learned ω_W does not beat a fixed shape** in this toy (§2.2).
3. **The n factor needs a clip toward X** (1 rule). The joint emission breaks the reopening bound under bursts (0.077 against 0.0026).
4. **Look-and-move closes slowly** (54–81 h), although it feeds almost nothing while open.
5. **Not run:** cyclers' release in the trunk's ê form, her learned withdrawal costs, the tracking channel (probe) and delayed answers (CAI2's lag-2 case). The slot window must span his answer latency, and ψ learns that latency, but the toy has no latency.

---

## 6. Open

- **λ_him** goes to the open-questions list with the §2.1 frontier.
- **The false-reopening size is η_XL.** If the operator wants a hard rate like AI1's 10⁻⁴, it can be had only by a smaller return prior or a stricter reporting level, at a cost to a man who really returns (back to normal: 0.27 h now).
- **The interface requirement** is that her act onset is jittered uniformly among slots by a coin she does not choose. This is one constraint on the output layer. It is the reason the gate is valid, and the instrument that CAI2 asked for to identify Δ in her life.
- **Cost:** 23 discrete states per act plus one binomial per state. Microseconds on the M1. The coin costs nothing.
