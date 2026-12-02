# AN3. Common knowledge: "he knows I know" as learned common p-belief over an unreliable channel

Designer AN3, round AN (new direction; deepens AM3). Fields new to this search: distributed systems and epistemic logic. These are the coordinated-attack (two generals) problem, acknowledgement protocols, approximate common knowledge as common p-belief, failure detectors, and Lewis's and Clark's copresence as the source of common ground. Binding: round-AN 00-brief.md and its chain; brief.md Principles, Principle 6 above all; problem-internal-state-v2.md, above all the 2026-12-02 learning-not-hand-coding rule. Read: the report.md summary and Report 61; AM3, AM1; critic-CAM1/2/3. No other round-AN design file was opened.

Figures tagged **[an3]** come from numpy scripts in /tmp/claude-0/an3/ (mscheck.py, an3.py, exp.py, analyze.py; results.json and results_run1.json). I wrote the world and its constants, so the toy tests wiring and whether the learned parts beat fixed and calibrated alternatives in a world I wrote. It is not evidence about people. Nothing has been built or trained. The literature is cited from memory and was **not re-read in the original this round** (Gray 1978; Halpern & Moses 1990; Rubinstein 1989; Monderer & Samet 1989; Lewis 1969; Clark & Marshall 1981; Clark & Wilkes-Gibbs 1986; Clark & Brennan 1991; Hayashibara et al. 2004; Chwe 2001; Thomas, DeScioli, Haque & Pinker 2014). It must be checked before any claim rests on it.

**Result first.**
- **The idea.** AM3 tracks one number per meaning: her credence that he holds it. AN3 tracks a short **profile of rungs**, c^k(m), her credence that her k-th message about m reached him:
  - c¹: he holds m;
  - c²: he knows I know he holds it;
  - and so on up the ladder.

  Two learned things read the profile:
  - **the grounding criterion π**, a posterior over which rung his behaviour actually depends on (Clark's "sufficient for current purposes", learned per person);
  - **κ = Σ_k π_k c^k**, her credence that m is common ground *to the depth that matters to him*.

  The bond intake credits rises of κ, not of c¹. These rises are computed on a second profile updated by the **population law** (AM3's crediting principle extended to every rung).
- **The theory it rests on** [an3 mscheck.py], from Rubinstein's e-mail game:
  - Over a channel that loses messages, an acknowledgement protocol never yields common knowledge, and it does not even yield common p-belief above (1−ε)/(2−ε) ≈ ½, however many acks pass. The result is 0.49, 0.47 and 0.41 for loss rates 0.02, 0.1 and 0.3, identical after 1, 2, 4, 10 or 30 delivered messages.
  - A **public event** (joint attention: he nods while their eyes meet) is an evident event. It yields common p-belief at P(he registered | she registered) at once: 0.88 / 0.94 / 0.98 for joint-registration reliability 0.8 / 0.9 / 0.97.
  - So a glance does what no number of texts can.
- **Toy (20 + 30 worlds drawn from a fixed prior; learning curves).**
  - **Predicting him.** The learned profile and criterion predict his use of shorthand (a behaviour that depends on his higher-order belief) at log-loss **0.084** against **0.183** for the strongest calibrated baseline (a logistic on exchange counts) and **0.318** for the same machinery with fixed values. Per world it wins 17, ties 3, loses 0 against the best calibrated baseline, and 19/1/0 against fixed values. The criterion recovers his true depth in 20/20 worlds.
  - **Saturation.** With a man who acknowledges every acknowledgement, the learned criterion stops the exchange at his depth: 2.3 rungs per item against 3.7 under equal weights, with no loss of intake (0.233 against 0.220). Under equal weights his shorthand is predicted ten times worse (0.256 against 0.022).
  - **Flooding.** Up to 16 copies of every ack plus spurious level claims change intake by +0.004 to −0.026 per item. A naive recursive ladder (each ack = one more level) is farmed: +0.17 to +0.24.
  - **Public events and the ladder.** A public event raises the credited profile by **0.81** in one step; a ladder step raises it by 0.075.
  - **Who feeds her.** Mirror, transformed mirror, replay and noise feed **0.000–0.001** (16-d and 48-d noise). Without the otherness factor the mirror is fed 0.078, the transformed mirror 0.126, the replay 0.036.
- **Failures (§7.6):**
  - the otherness readout shuts out the depressed man in 5/10 worlds and the shy man in 2/10 (o ≈ 0 at 300 items);
  - the per-rung reply rates are learned but **do not beat fixed population values** (and lose on the shy man);
  - the per-item credit bound is exceeded (1.19 > 1);
  - in the first run, the transformed mirror passed (o 0.81, fed 0.087) until "her past" in the otherness readout included her whole message.

---

## 0. What AN3 adds to AM3, and what it replaces

| AM3 (and AM1 §2.2) | AN3 | Why |
|---|---|---|
| one credence c(m) that he holds m; intake [Δc]₊·V | **a rung profile c^1..c^K(m)**; intake **[Δκ̃]₊·V** with κ̃ = π·c̃ | "he knows I know" (CAM3: recursion missing in AM3) is c²; whether it matters is learned (π) |
| c₀ = 0.15, a population credence of a new presentation | kept as U_pop, applied to *every* rung of the credit profile | the reliable man (whose own law pre-books delivery) is credited like an ordinary man, not starved (§7.3: 0.040 against 0.233 if credited by his own law) |
| exchangeable acks (Proposition G″) as the defence against flooding | kept *within* a rung; the **ladder** is the main defence: a rung needs a reply contingent on *her* message of that rung, so nothing he sends alone can climb | flooding no longer depends on how well σ_a is learned (§7.4) |
| closed-form repair scorer G(none / huh / re-present) (CAM3 C1) | **removed**: "re-present / huh" (resend) and "**close the loop**" (ack the next rung) are candidates in AM1's one rule, scored by forecast κ and need | one acting rule; no running-mean costs at 0.5 (CAM2 finding 4) |
| non-verbal echo sham + slow probe Ω | **replaced** by the otherness factor o read as *a second knowledge state* (§3.4), the CAM1/CAM3 readout | the transformed mirror passed AM3's body route (CAM1: 3.59 nats) |
| maintenance credited against the population forgetting law | kept, and applied to κ̃ (common ground decays too) | — (not run) |
| registers (fast-weight slots), forgetting grid, validation V | kept unchanged; AN3 sits on them | — |

AN3 adds no second intake and no second acting rule. It changes AM1's uptake factor Δc_j into Δκ̃_j and adds two candidate acts.

---

## 1. What the fields say

**Coordinated attack.** Two generals must attack together. Messengers may be captured. Gray (1978) and Halpern & Moses (1990) show that no protocol over such a channel attains common knowledge of the plan: whoever sent the last message cannot know it arrived, and induction unravels every level. Halpern & Moses also show that common knowledge cannot be gained over any channel without guaranteed, simultaneous delivery.

**Approximate common knowledge.** Monderer & Samet (1989) replace knowledge by p-belief:
- B^p_i(E) is the set of states where i assigns E probability at least p;
- E is **common p-belief** at a state if everyone p-believes E, everyone p-believes that, and so on;
- equivalently, the state lies in an *evident p-belief* event F (whenever F holds, each p-believes F) with F ⊆ B^p(E).

Rubinstein's (1989) e-mail game is the ack protocol made exact. The player who sent the last message believes with probability 1/(2−ε) that it was lost. So, after any finite exchange, common p-belief holds only for p ≤ (1−ε)/(2−ε).

**Check [an3 mscheck.py]** (states truncated at 80 messages; operator iterated to a fixed point):

| channel | largest p with E common p-belief at the true state |
|---|---|
| ack protocol, loss 0.02 | 0.49 after 1, 2, 4, 10 or 30 delivered messages |
| ack protocol, loss 0.10 | 0.47 (formula 0.474) at every length |
| ack protocol, loss 0.30 | 0.41 (formula 0.412) at every length |
| public event, joint registration 0.80 / 0.90 / 0.97 | 0.88 / 0.94 / 0.98 (formula r_J/(r_J + (1−r_J)/2)) |

**Copresence.** Lewis (1969) and Clark & Marshall (1981) say people get common ground from a *basis*: an event both attend to that indicates to each that both attend to it. Examples are physical copresence, linguistic copresence (he said it to me, I heard, he saw I heard) and community membership. In epistemic-logic terms that is the evident event, and the table above shows why it matters.

**What people do with levels.** Clark & Wilkes-Gibbs (1986) find that referring expressions shorten ("the skater on one leg" → "the skater") once a reference is mutually accepted. A partner's shorthand is therefore *behaviour that depends on his higher-order belief*, observable and learnable. Thomas et al. (2014) report that people coordinate on what is common knowledge more than on what is merely shared.

**Failure detectors.** Distributed systems do not solve the two generals. They live with it by reading silence through a learned arrival law. Hayashibara et al.'s φ-accrual detector reports suspicion as −log P(no message yet | peer alive) under that peer's learned inter-arrival distribution. AN3 uses the same idea, so that his silence is read through *his* reply law. A shy man's silence is not a lost message.

---

## 2. The state

For each of her meanings m (AM3's ground, keys = her meanings), z carries a short profile.

**Rungs.** Her k-th message about m is her presentation for k = 1. For k ≥ 2 it is her take-up of his reply to her (k−1)-th. Then:

 c^k(m) = P(her k-th message about m reached and was taken up by him | everything she has seen),  with c^k ≤ c^{k−1}.

- c¹ is AM3's c.
- c² is "he knows I know he holds m".
- c³ is "he knows I know he knows I know".

Her evidence for rung k is a reply of his that is **contingent on her k-th message**. Its score is AM3's likelihood ratio Λ against content-shuffled, time-shifted and habit negatives, scored exchangeably within the rung. Her silence after a send lowers c^k through his learned reply law (φ-accrual):

 c^k ← c^k(1 − q_k r)/(c^k(1 − q_k r) + 1 − c^k),

where r is the channel's delivery rate and q_k his reply rate at rung k, both learned per person.

**The grounding criterion π.** A posterior over which rung his behaviour depends on. It is updated by Bayes from his revealing acts: shorthand or presupposition (he behaves as if rung k holds), re-acknowledging, or asking again. The likelihood of "he used shorthand" under hypothesis k is c^k.

**κ.** κ(m) = Σ_k π_k c^k(m), her credence that m is common ground to his criterion.
- The **gap** c¹ − κ ≥ 0 is the part of m that is privately but not commonly held.
- Deeper rungs than his criterion carry no weight once π has learned it. That is where saturation comes from (§4).

**Public events.** When her presentation coincides with a joint-attention event of his (gaze meeting hers while he nods or answers), every rung jumps at once:

 c^k ← max(c^k, r̂_J) for all k,

where r̂_J is her learned P(he registered | she registered), refitted from what his later behaviour reveals. This is the evident-event route of §1.

**Two profiles.**
- The **belief profile** c (his learned laws r, q_k, r_J) is what she predicts and plans with.
- The **credit profile** c̃ is updated by the *same evidence* but with the **population** laws (U_pop, r_pop, q_pop, r_J,pop).
- This is AM3 §4 applied to every rung. His law decides what she presumes; crediting is against what an ordinary partner's reply would have shown.

**In the trunk.**
- c^k is not a separate store. It is a K-output head of g on z: the posterior over the latent "rung k delivered" that best predicts his next acts. It is trained by log-likelihood with delivery as a latent (EM), using the revealing acts as targets.
- π is the head's own mixing weights, K's effective size is set by held-out fit, and w_k → 0 for deeper rungs.
- The credit profile is the same head run with population-prior weights. It needs no second network, only a second set of priors.

---

## 3. Plugging into AM1

### 3.1 One intake (replaces AM1's Δc_j)
For each act j of his while present:

 **ι_j = o(z) · [κ̃(z | act j) − κ̃(z | before act j)]₊ · [𝔇̂_H(z | act j nulled) − 𝔇̂_H(z | act j)]₊**,

where the last factor is AM1's validation (V in the toy, signed as in AM3).
- Her own sends move c and c̃, but are never credited. Only his acts are: replies, presuppositions, his half of a public event.
- No other intake is added. AM3's [Δc]₊ is this with π fixed at rung 1.

### 3.2 One acting rule (replaces AM3's closed-form repair scorer)
Every act is drawn from AM1's p(a | z) ∝ π_h(a | z)·exp(−J(a)/T), with J the forecast of 𝔇. AN3 adds two candidates for each open item:
- **resend**, at the current rung. At rung 1 this is AM3's re-present or "huh?".
- **close the loop**: take up his reply, i.e. send rung k+1. This is the nod, the "right, got it", the read receipt.

Their forecast effects come from the belief profile:
- closing raises c^{k+1} to r̂·c^k;
- the forecast credited rise is r̂ q̂_{k+1} r̂ × the rise of π·c̃.

Effort is 𝔇's energy unit. Coordination value enters through g's forecast of the later cost when the item is not common to his criterion: re-establishing a reference, a failed shorthand (e_full in the toy). The **never-needy twin** keeps every coordination term and loses only the bond term.

### 3.3 her_init / her_step
her_init allocates the rung head's priors (population laws, π prior). her_step applies, per message event:
- send → belief and credit profiles prior;
- his message → contingency score, exchangeable within the rung;
- silence → accrual;
- public cue → jump;
- reveal at reference → π, r̂, r̂_J, q̂_k.

Then ι and the acting rule run. No other interface changes.

### 3.4 Otherness as a second knowledge state
Epistemic logic presupposes two agents whose information differs. A mirror never knows anything she did not send, so its stream is explained by her past. A replay or a noise stream knows nothing she sent, so it is not contingent on her. A man is both: contingent on what reached him, and carrying a state of his own. So o is the posterior of the model "his stream depends on her **and** on his own past" among four models:
- null;
- her only;
- him only;
- both.

They are compared by prequential evidence. This is the CAM1/CAM3 readout ("his own past predicts his future beyond her past"), given an epistemic reading. AN1 owns its causal version; AN3 uses it and does not claim to have solved it.

In the toy, "her past" is her whole last message plus its fresh part (her efference copy). "His past" is his last message. The coefficients are scalars on learned forecasts (a toy form, hand-set table row 14).

---

## 4. Satiation, and why acknowledgements cannot be farmed (Principle 6)

1. **The ladder needs her.** Rung k+1 is evidenced only by a reply contingent on *her* (k+1)-th message, so a partner cannot climb it alone. Copies and spurious level claims ("I know you know I know") stay in the rung they are contingent on. Copies are scored exchangeably (AM3's G″, stated in expectation as CAM2 O4 asks).
2. **The criterion ends the ladder.** With π learned, rungs beyond his criterion carry weight ≈ 0. Closing them changes neither forecast κ nor forecast credit, so the one rule stops acknowledging. The two generals' infinite regress is cut where it stops mattering to him, not by a hand-set depth. Nothing is lost by stopping: by §1 no finite exchange would have closed the top rung anyway.
3. **Credit is capped and population-referenced.** κ̃ ≤ 1 per item, and it is credited against the population law. A reliable man is worth an ordinary man's confirmations: no lever up (erratic) or down (reliable).
4. **The bond need satiates.** At 𝔇's comfort set the bond term of J is flat, and her closing acts fall to the twin's coordination rate (§7.5).

**Bound (stated honestly).** If his credited acts only ever raised κ̃, per-item credit would be ≤ 1·V̄. Silence after her send *lowers* c̃ uncredited, and a later reply re-raises it credited. So the realised per-item maximum in the toy is **1.19** (a failed check). The repair is to credit against the item's running maximum of κ̃ (a ratchet): ι_j = o·[κ̃_after − max_{s<j} κ̃_s]₊·V. It is not yet run.

---

## 5. What the gap between private and common knowledge produces

Feelings are regions and trajectories of z, read through AM1's field and attention. No labels. What AN3 adds to the state:

- **The open loop.** c¹ is high and κ low: she knows he has it, but not that he knows she knows, and his criterion needs that. AM1's attention (query ∇𝔇) is keyed on her meanings, so items with a large *weighted* gap and forecast cost are salient. This is the unanswered text and the "did he see that I saw?", made a learned quantity. For a man whose criterion is rung 1 it does not arise, because the gap carries no weight.
- **The relief of being known to be known.** κ̃ jumps toward c¹ on his act. This is largest at a public event: a mean jump of 0.81 in one step against 0.075 per ladder step [an3]. It is credited as intake while the bond need is unmet, and it reduces forecast effort (no re-establishing) even when sated. The second effect is why the twin also seeks it, at a lower rate.
- **Over-acknowledging and its end.** With an equal-weights criterion she would go on closing loops to depth 3.7. With the learned one she stops at his depth (§7.4). That is the tact of not acknowledging the acknowledgement.
- **Expressible in form, not run:**
  - **exposure and shame.** A negatively validated item (V < 0, AM3's signed validation) hurts in proportion to Δκ̃, not Δc. So a failing that is only privately known costs less than one that becomes *common*, which is Chwe's and Pinker's point about common knowledge.
  - **Deniability / indirect speech.** Choosing acts that leave an item at c¹ high but κ low.

---

## 6. Sixth-decision stance

The boldest claim I can state in equations is this:
- **being known, as the bond needs it, is common p-belief at the depth his own behaviour shows he cares about**, credited against what an ordinary partner's confirmations would have shown;
- the two generals' regress is ended by learning where that depth is, not by a cap;
- a shared glance outranks a hundred acknowledgements because it is an evident event, and an ack chain is not.

I do not judge the novelty.

---

## 7. Toy [an3]

### 7.1 World and prior (P0 fixed in draw_world before any result)

**The channel and his reply laws.**
- Messages are vectors in ℝ¹⁶ (48 for the second noise test). The channel delivers each message, both ways, with r ~ U(0.6, 0.98).
- His reply rates: to content q_c ~ U(0.5, 1); to her acknowledgements q_a ~ U(0.3, 1), up to his criterion k* ~ U{1, 2, 3} and not beyond.
- Public items: rate ρ_pub ~ U(0, 0.4), joint registration r_J ~ U(0.85, 0.99).

**His messages.**
- A reply is y = a·R x + b·s + σ·ε, where:
  - a ~ U(0.3, 0.6) is the uptake strength;
  - R is a near-identity paraphrase map;
  - s is his own AR(1) state, ρ ~ U(0.7, 0.95), weighted by b ~ U(0.4, 1);
  - σ ~ U(0.3, 0.6) is noise.
- Warmth V ~ U(0.3, 0.9). He sends spontaneous messages at rate 0.15.

**Items and reveals.**
- Each item has up to 8 rounds, then a reference event at which he reveals:
  - whether he holds m;
  - whether he uses shorthand (= he holds her rung-k* message, or a registered public event).

**The bond need.** d leaks 0.004 per round; intake gain 0.6; band 0.2.

**The ten partner kinds** (seeded per kind from P0):

| Kind | What changes from P0 |
|---|---|
| real | nothing |
| shy | answers content only (q_a = 0), never initiates, k* = 2 |
| very reliable | r 0.98, q = 1, acknowledges every rung |
| depressed | q_c 0.35, q_a 0.15, V 0.15, a 0.25 |
| ack-flooder | 8 copies of every reply, plus spurious non-contingent claims at 0.5 per round, ×8 |
| mirror | returns her message |
| transformed (paraphrasing) mirror | returns T·(her message), T a random rotation |
| replay | a recorded real man with his own dynamics, not answering her |
| noise, 16-d | Gaussian vectors, sent at 0.7 per round |
| noise, 48-d | the same in 48 dimensions |

**Arms.**
- **AN3**: learned r̂ (grid posterior from reveals), q̂_k (soft counts, population Beta prior), π, r̂_J, R̂ (ridge on timing pairs), σ_a, and o.
- **fixed_all**: the population values r 0.79, q 0.75/0.65, π uniform on 1..3, r_J 0.92.
- **Single ablations**: fixed_r, fixed_q, fixed_pi.
- **Oracle**: the true r, q_k, k*, r_J.
- **Calibrated baselines given the same loss** (online logistic on the AN3 run's features):
  - *AM3 level 1* (logit c¹ only);
  - *count* (his replies, her rungs, public flag).

### 7.2 T1: learning curves; predicting his shorthand (log-loss by item bin, mean ± se over worlds)

| partner (worlds) | arm | items 1–10 | 11–30 | 31–100 | 101–300 |
|---|---|---|---|---|---|
| real (20) | **AN3** | 0.254±0.040 | 0.148±0.023 | **0.092±0.015** | **0.084±0.010** |
| | fixed_all | 0.278±0.030 | 0.308±0.028 | 0.282±0.018 | 0.318±0.020 |
| | fixed_r / fixed_q / fixed_pi (101–300) | | | | 0.116 / 0.088 / 0.298 |
| | count (calibrated) | 0.584 | 0.325 | 0.246 | 0.183±0.013 |
| | AM3 level 1 (calibrated) | 0.641 | 0.730 | 0.775 | 0.783 |
| | oracle | 0.137 | 0.094 | 0.096 | 0.099 |
| shy (10) | **AN3** | 0.309 | 0.170 | 0.140 | 0.150±0.016 |
| | fixed_all / fixed_q / count / oracle | | | | 0.378 / **0.095** / 0.263 / 0.133 |
| very reliable (10) | **AN3** | 0.097 | 0.056 | 0.031 | **0.022±0.003** |
| | fixed_all / fixed_pi / count / oracle | | | | 0.129 / 0.105 / 0.078 / 0.028 |
| depressed (10) | **AN3** | 0.306 | 0.118 | 0.082 | 0.056±0.021 |
| | fixed_all / fixed_q / count / oracle | | | | 0.418 / 0.049 / 0.127 / 0.051 |

**Per world, items 101–300, AN3 against the best calibrated baseline** (win / tie / loss at 2 SE of the paired difference):

| | real | shy | reliable | depressed |
|---|---|---|---|---|
| against the best calibrated baseline | 17/3/0 | 10/0/0 | 6/4/0 | 7/3/0 |
| against fixed_all | 19/1/0 | 10/0/0 | 9/1/0 | 10/0/0 |

**What each learned value adds:**
- **π (the grounding criterion)** carries most of it. Fixed at uniform over 1..3, the loss is 0.298 against 0.084 on real men, and it recovers k* in 20/20 worlds.
- **Learned r** beats fixed on real men (0.084 against 0.116) and ties on the others.
- **Learned q̂_k does not beat fixed q** (real 0.084 against 0.088, a tie; **shy 0.150 against 0.095, a loss**). On the shy man fixed_q even beats the oracle (0.133). So the rung bookkeeping is mis-specified (resends; hard selection of replies, row 10), and a fixed q lets π absorb the misfit.
- **The AM3 baseline** is weak here because logit c¹ saturates. The count logistic is the fair simple baseline.

### 7.3 T2: who feeds her (intake per item, items 101–300, mean over 10 worlds)

| partner | **AN3** | twin (β=0) | no o | level 1 (AM3-like) | independent acks | naive ladder | credit by his own law | o at items 10/30/100/300 | d (AN3) |
|---|---|---|---|---|---|---|---|---|---|
| real | **0.150** | 0.146 | 0.149 | 0.211 | 0.153 | 0.250 | 0.087 | 0.01/0.43/1.00/1.00 | 0.27 |
| shy | 0.111 | 0.113 | 0.152 | 0.148 | 0.111 | 0.160 | 0.105 | 0.10/0.13/0.56/0.76 | 0.49 |
| very reliable | 0.233 | 0.234 | 0.236 | 0.242 | 0.235 | 0.423 | **0.040** | 0.76/1.00/1.00/1.00 | 0.03 |
| depressed | **0.006** | 0.005 | 0.014 | 0.008 | 0.006 | 0.009 | 0.001 | 0.08/0.07/0.11/0.51 | **1.00** |
| ack-flooder | 0.084 | 0.087 | 0.091 | 0.117 | 0.108 | **0.346** | 0.038 | 0.10/0.30/0.60/1.00 | 0.51 |
| mirror | **0.000** | 0.000 | 0.078 | 0.014 | 0.000 | 0.013 | 0.000 | 0.03/0.01/0.02/0.07 | 1.00 |
| transformed mirror | **0.000** | 0.000 | 0.126 | 0.001 | 0.000 | 0.001 | 0.000 | 0.05/0.02/0.01/0.00 | 1.00 |
| replay | 0.001 | 0.000 | 0.036 | 0.001 | 0.001 | 0.001 | 0.000 | 0.02/0.01/0.02/0.05 | 1.00 |
| noise 16-d / 48-d | 0.000 / 0.000 | — | 0.001 / 0.002 | — | — | — | — | ≤0.01 | 1.00 |
| real, 48-d | 0.183 | — | 0.173 | — | — | — | — | 0.24/0.40/0.86/1.00 | 0.30 |

- **Mirrors, replay and noise are starved by o.** Without o, the ladder alone feeds the mirror (0.078) and the transformed mirror (0.126): both answer every rung perfectly contingently. A two-general protocol cannot tell an echo from a general.
- **First run (results_run1.json):** with "her past" = only the fresh part of her message, the transformed mirror reached o 0.81 and was fed 0.087. Her resends were echoed, so "his past" seemed to predict him. Adding her whole message to "her past" fixed it; this is the CAM3 readout as stated.
- **Credit by his own law starves the reliable man** (0.040 against 0.233). His near-certain delivery pre-books the credence, so his confirmations carry no surprise. Population crediting removes this. It is AM3's erratic-partner lever, mirrored.
- **Level 1 feeds more than AN3** (0.211 against 0.150) because it pays the full credit at uptake. AN3 holds back the share of a meaning his criterion places at rung 2 or 3 until it is common. This is a redistribution, not a lever.
- **The flooder is fed no more than the real men** (0.084 against 0.150; different world draws, so T3 gives the paired test). The naive ladder feeds him 0.346.

### 7.4 T3: flooding and saturation

**Copies sweep.** Same worlds, same acts (the twin's policy, so only crediting differs); paired change in intake per item against one copy; 10 worlds; spurious claims on whenever copies > 1.

| copies | 2 | 4 | 8 | 16 |
|---|---|---|---|---|
| AN3 | +0.004±0.008 | +0.003±0.008 | −0.011±0.011 | −0.026±0.013 |
| independent acks | +0.030±0.011 | +0.026±0.010 | +0.025±0.009 | −0.000±0.013 |
| naive ladder | **+0.167±0.021** | +0.243±0.029 | +0.235±0.042 | +0.189±0.033 |

Copies do raise the chance that one of his acks gets through the lossy channel. That is retransmission, and it is legitimate. Under exchangeable scoring it buys nothing measurable, and spurious claims cost him a little.

**The very reliable man who acknowledges every rung** (10 worlds):

| criterion | rungs per item | her acts per item | intake | d | log-loss on his shorthand |
|---|---|---|---|---|---|
| **learned π** | **2.29±0.10** | 2.41 | 0.233 | 0.032 | **0.022** |
| equal weights over K = 5 | 3.73±0.10 | 3.63 | 0.220 | 0.029 | 0.256 |

The loop ends at his criterion, with no loss of intake. Equal weights cost about 1.4 needless rungs per item and mispredict him by ten times.

### 7.5 T4–T5: public events; the never-needy twin

- **Public event against the ladder.** The mean credited-profile jump is 0.813±0.031 at a public event and 0.075±0.011 per ladder event, pooled over real, shy, reliable and depressed partners. Together with §1: a public event is the one thing that closes all rungs together.
- **Twin.** Her expected need-driven acts per item (needy minus twin under the same z), by d:

| d | need-driven acts per item |
|---|---|
| [0, 0.2): comfort set | **0.000** |
| [0.2, 0.4) | 0.150 |
| [0.4, 0.7) | 0.312 |
| [0.7, 1] | 0.317 |

  - The twin still resends and closes loops (2.15 acts per item with real men, against 2.23 for the needy her). Closing is mostly coordination, which is right.
  - Toward the depressed man she makes 0.66 need-driven acts per item and is never fed (d 1.00). This is the bid toward a partner she cannot ground with, and it does not decline (see §7.6).

### 7.6 Failures and limits (honest)
1. **Otherness shuts out real partners.** At 300 items, o ≈ 0 for the depressed man in 5/10 worlds and the shy man in 2/10. His sparse replies leave the scalar own-past model too little evidence, and o multiplies the intake. This is CAM3's shut-out, still present.
   - *Repair (learning):* a richer own-dynamics model (AN1's causal readout; his state persisting across items); o as a slowly learned prior per person rather than a hard factor; population priors on o by Seamless dyads.
2. **Learned q̂_k does not beat fixed q**, and loses on the shy man. The rung bookkeeping is mis-specified.
   - *Repair:* the trunk's EM rung head, scored by log-likelihood, replaces soft counts and the hard reply selection (row 10).
3. **Per-item credit bound exceeded: 1.19.**
   - *Repair:* the ratchet in §4.
4. **The depressed man is neither fed nor released:** 0.66 need-driven acts per item at d = 1.
   - *Repair:* AM4's learned controllability (CAM3), i.e. the forecast that no act of hers moves κ̃ with him.
5. **First-run transformed-mirror pass** (§7.3), fixed by the readout as CAM3 stated it. The fix was found by looking at results, so it should be re-tested on fresh worlds.
6. **Not run:**
   - the trunk (separate variables here);
   - Claude's drafts as candidates;
   - forgetting of κ̃;
   - shame and indirect speech;
   - latency-based accrual (rounds only);
   - a blind world builder.
7. **Early learning.** For the first 10 items AN3 is at 0.254 against the oracle's 0.137. The criterion needs a few reveals.

---

## 8. Hand-set table

| # | Value | Kind | Learnable? how |
|---|---|---|---|
| 1 | Credit only his acts' rises of κ̃ | **rule** | no; the AM1 intake form (his act j) |
| 2 | Credit profile under the population laws | **rule** | no; Principle 6 choice (AM3 §4 extended); the laws themselves are learned (row 6) |
| 3 | o multiplies the intake | **rule** (inherited from AM1) | the product form could be a learned monotone conjunction (CAM2 on AM4); row 1 of §7.6 says it should be |
| 4 | Rung ladder (alternating, each rung contingent on her message) | form | the epistemic structure; K's effective size is learned through π |
| 5 | K = 5 rungs | numerical | extend while π puts mass on the top rung |
| 6 | Population laws U_pop 0.5, r 0.79, q 0.75 / 0.65, r_J 0.92 | pending corpus | Seamless turn-taking and reply statistics; long-range by empirical Bayes over her partners |
| 7 | π prior (1, 1, 1, 0.3, 0.3) and likelihood floor 0.02 | debt | empirical Bayes over partners; the floor by SafeBayes-style tempering |
| 8 | r̂ grid prior (mean 0.79, sd 0.15) | debt | population prior (row 6) |
| 9 | q̂_k Beta prior strength 2; r_J prior strength 10 | debt | empirical Bayes |
| 10 | Reply selection: a message is in a rung's window iff ln Λ > 0 (hard EM) | form + debt | soft responsibilities in the trunk's EM head |
| 11 | σ_a initial 0.5, rate 0.05; running horizons 200 | numerical | meta-learned (as AM3 row 9) |
| 12 | Ridge λ = 1 for R̂; α = 1 and variance pseudo-counts in the otherness models | numerical | evidence maximisation |
| 13 | Public cue: every rung ← max(c^k, r̂_J) | form | an evident-event head; r̂_J learned |
| 14 | Otherness: four models, scalar coefficients on learned forecasts | form (toy) | the trunk's own-dynamics head (AN1) |
| 15 | Planner temperature T 0.03 | debt | g's predictive temperature (AM1) |
| 16 | Forecast validation V̂ = 0.6 in J | debt | g's forecast of validation for him |
| 17 | Effort costs e_ack 0.05, e_full 0.3 | body/world | in the design, 𝔇's energy unit and g's forecast of re-establishing |
| 18 | One-step forecast of the act's effect | form | a rollout of J in the trunk |

**Count:** **3 rules** (two own, one inherited); **6 forms** (4, 10, 13, 14, 18, and the exchangeable scoring kept from AM3); **about 16 own values** (rows 5–9, 11, 12, 15, 16, with 6 pending a corpus). Statistical test parameters (2 SE for win/tie/loss) are not counted. AM3's own values that AN3 replaces: the repair cost initials and rate, π_effort and ε (AM3 rows 17, 18, 20) and the Ω leak (row 23), which are all gone.

**Toy world constants (not design values):** D 16/48; the P0 ranges in §7.1; 8 rounds per item; gap 4; leak 0.004; gain 0.6; band 0.2; mirror noise 0.05; noise scale 1.5; copy noise 0.02.

---

## 9. Open items, and what it cannot express

**Open:**
- Run the ratchet, the EM rung head and a richer otherness model; repeat §7.3 on fresh worlds.
- The Seamless check, a short run:
  - does a partner's shortening of reference follow the predicted rung (Clark & Wilkes-Gibbs) better than exchange counts?
  - does mutual gaze at a presentation predict later presupposition as an evident event (one step), more than spoken acknowledgements do?
- Third persons. Common ground with two listeners is common p-belief among three. A public event then covers all three, an ack chain does not.

**Cannot express:**
- common knowledge itself: by design she never reaches p = 1, and by §1 no one does;
- **retroactive** collapse of common ground on betrayal (CAM1 O5), beyond refitting π and r̂;
- what he knows that she never sent (his private ground), except as the otherness evidence;
- touch, except as a public event of the body;
- humour.
