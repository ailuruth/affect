# AM4. Needs replanned: learned needs over her forecast body, with a stated planner and echo shams for the body

Designer AM4, round AM (the learned-needs line), 2026-12-02. Parent: AL6 with CAL1, CAL2 and CAL3. Binding: round-AM 00-brief.md and the chain it points to; brief.md Principles (Principle 6 above all); the learning-not-hand-coding rule of 2026-12-02. No other round-AM design was opened. The toy is in /tmp/claude-0/am4/ (toy.py, live.py, drive.py, viab.py, ana.py). It is a synthetic numpy body with my own constants and says nothing about people. Nothing has been built, downloaded or trained on real data.

---

## 0. In plain words

AL6 made needs learned regions of the world model's forecast of her body. Its toy failed, and the critics found why:
- **CAL2:** the 752 damage per 1,000 steps was a hidden rule inside the planner's imagined future (`rest if E < 0.3`), not the body. Random babbling took only 21.
- **CAL1:** AL6's body could clear load only with a partner, so "a bond need forms only with co-regulation" was true of the body before anything was learned, and the body twin was unviable whatever it did.
- **CAL3:** the hook was gated by a mean contingency, which feeds a mirror most; and a perfectly reliable man is hard to tell apart from her own reaching.
- **CAL2:** a need that is never threatened in the data (energy, under babbling) is never learned.

AM4 keeps AL6's core and changes four things:
1. **The planner is written out in full** (§1.4): four rules, no threshold, no habit bonus, no act cost, no exploration coin. Her imagined future self is *her learned forecast of her own acts*, not a rule. Infant babbling is the same planner with an empty need field.
2. **Bodies where she is viable alone** (self-soothing clears load at an energy price), next to AL6's body where she is not, and the body twin, now viable.
3. **Echo shams for the body.** A partner whose answers are her own bids played back and whose "co-regulation" pulls her load towards her own load a few steps earlier. It is perfectly contingent, so it is the hardest mirror.
4. **The hook is gated by two learned probes**, "is there an other" × "is he engaged" (CAL1's repair), and the field is fitted to **imagined withdrawals of every satisfier**, hers as well as his, with the imagined margins calibrated against lived ones.

The toy (§2) gives a viable life with a learned field in both bodies, separates a real partner from an echo, and keeps the never-needy twin silent. It does **not** show that the learned field beats the strongest calibrated simple baselines, and calibrated gauges on the three body axes do better. §2.1 and §4 say so in full.

---

## 1. The mechanism

### 1.1 The innate minimum, each part justified

| Innate | Why it cannot be learned away | What the toy shows if it is removed |
|---|---|---|
| **Body** x = (E, L, B, …) and its physics | Principle 2: what is innate is a set of body variables to regulate. Without a body there is nothing for a need to be *about*. | — |
| **Viability limits**, as graded margins m_j(x) = [x_j − edge_j]₊ on one side per channel | A learned region needs a target. The only innate "bad" is leaving the box; graded margins inform before damage (CAJ3). The *values* of the edges are a temperament prior (CAL3), the *existence* of an edge is not learnable. | The field has no target; nothing is a need. |
| **The loneliness signal**: B's lower edge b_lo is in the box | Principle 6 makes bonding a need in its own right. Without it, a bond can only be a load economy, and a calm life learns no bond (Harlow, Bowlby; Cacioppo's loneliness as an aversive signal). It fixes *that* she needs someone, not *who*, *how much* or *what fills it*. | Body W (co-regulation, no loneliness edge): §2.2. |
| **The answer-to-her-act hook**: B is charged only by an answer that follows her bid, with a saturating gain, gated by **o × Γ⁺** | B needs a filler, and a filler defined as "a signal" would be fed by a smile, a mirror or a recording. The hook's *form* makes the filler an answer, from an other, to her. The two gate values are **learned probes**: Γ = P(answer ∣ bid) − P(answer ∣ no bid) ("is he engaged"), o = 1 − held-out R² of his signal predicted from her own efference ("is there an other"). Raw, not divided by his own median (CAL3 obj. 3). | Ungated hook: the echo charges B and a bond to the echo is learned (§2.2). |
| **The satiable form** D_k = ([a_kᵀĥ − c_k]₊)² with a comfort set of positive volume | Principle 6 cannot be left to the data: a fitted field could otherwise be unbounded or never zero. The form guarantees ∇𝔇 = 0 inside the comfort set, so need-driven acts stop. | Not removed (it is the principle). |

**Not innate:** set-points, need weights, the number of live needs (ARD), their directions, whether a need is about him, what fills it, the gate values o and Γ, the body model, her forecast of her own acts.

### 1.2 The world model's heads (all learned, all self-supervised)

In the design these are heads of the AM1/AM2 trunk latent z; in the toy they are small regressions.
- **Body model** Δx = f(x, a, e, hook): the effect of her act, of his answer e and of the hook afferent are separate inputs. That gives the charge a structural home in his answer events (CAL3's reliable-man repair) instead of splitting credit with her bid.
- **Answer model** p₁ = P(e ∣ bid), p₀ = P(e ∣ no bid), Beta(1,1) posteriors updated online.
- **Otherness probe** o: ridge from her last four outputs and bids to his signal, scored on held-out data.
- **Her forecast of herself** π̂(a ∣ x): a softmax regression on her own lived acts of the last day. This is what fills the continuation of every imagined future (§1.4).
- **Forecast body** x̂_H(x) and the **imagined withdrawals** x̂_H^{∅s}(x): the same rollout with satisfier s removed: his answers (p₁ = p₀ := 0), or one of her own acts (its probability set to 0 in π̂ and renormalised).

### 1.3 Needs as regions, and what they are fitted to

h(z) = (x, x̂_H) standardised; D_k as in §1.1; deficit 𝔇 = Σ_k w_k D_k with w_k = Σ_j softplus(β_jk). The field is fitted to forecast the margin sum over the horizon, M_j(t) = Σ_{s∈(t,t+H]} m_j(x_s):

  min Σ_rows Σ_j (b_j + Σ_k softplus(β_jk) D_k(h) − M_j)² / s_j² + ρ Σ softplus(β_jk).

The rows are:
1. **lived** states and their realised margin sums;
2. **imagined withdrawal of every satisfier** s ∈ {his answers, her rest, her self-soothing}: (h^{∅s}, c ⊙ M^{∅s}), where M^{∅s} is the margin sum of sampled rollouts of the learned body with s removed;
3. c_j is a **learned per-channel calibration**: the least-squares scale from imagined (no withdrawal) to lived margin sums on the same states (AL6 repair 2; CAL1 O3).

So a need that is never threatened in her life (energy, if she always rests in time) stays identified, because her own model says that if she stopped resting she would starve. This is CAL2's "imagined withdrawal of every satisfier", in the same form as AL6's withdrawal of his answers, so it adds no rule. Directions start on the body axes with the signs of the box sides and are then free (AL6 repair 1).

### 1.4 The planner, every rule stated

The planner is the whole of her acting. The code has exactly one place that chooses an act.
- **P1.** The candidates are her body acts (toy: idle, bid, rest, self-soothe).
- **P2.** For each candidate, the expected next body x₁(a) comes from the learned body model, with his answer at p₁ for a bid and p₀ otherwise, and the hook at its expected value.
- **P3.** Its score is 𝔇(x₁(a), x̂_H(x₁(a))). The forecast rolls the learned body forward under **her learned forecast of her own acts** π̂ and his answer model. There is no other continuation.
- **P4.** She takes the argmin. Exact ties are broken uniformly at random.

**Nightly:** refit the body model, answer model and π̂ on her lived data, then refit the field (warm-started) on lived rows plus imagined withdrawals. **Online, every 100 steps:** update p₁, p₀ and o.

**What is not in it:** no rest rule, no threshold on any body channel, no habit bonus, no act cost (acts cost only through the body: a bid costs energy), no exploration coin, no habit probability. **Babbling is P4 on an empty field:** with 𝔇 ≡ 0 every act ties, so the infant's random acts and the never-needy twin are the same rule. One step of greedy choice on a field that forecasts H steps under yesterday's own policy is one step of policy iteration per night; it is self-consistent by construction, where AL6's imagined self followed a hand rule its real self did not.

### 1.5 Bond as a do-quantity, the echo, and Principle 6

β_him(x) = 𝔇(x, x̂_H^{∅his}) − 𝔇(x, x̂_H): the forecast deficit his answering removes; the bond share is mean β_him / mean 𝔇^{∅his}. The claims under test:
- with a real co-regulator, β_him > 0 in every body that has a loneliness edge or a co-regulation effect;
- with an **echo** (her own bids played back, her own past load as its "calm"), β_him ≈ 0, because the echo neither regulates her load (physics) nor passes the otherness probe (o ≈ 0);
- with a non-contingent calm presence, β_him comes only through load and is small (CAL1 O2: attachment to whoever is there is a fact; its *shape* differs);
- in the body twin, β_him ≈ 0 whoever is present.

**Principle 6:** his channels reach 𝔇 only through x̂, and so only through the answer model, the gated hook and the body model. The field's targets are her margins, never his expressions. The hook saturates, so his amplitude has no lever (here by construction: amplitude is fixed in the toy and not tested). Satiation is the comfort set. The field's weights can still be moved by a partner who controls her margins (CAL2 O3, the load farmer); that test was not run.

---

## 2. Toy [am4]

**Body** (toy.py; acts idle, bid, rest, self-soothe):
- E leaks 0.004 per step; a bid costs 0.002, self-soothing 0.012; rest restores 0.03.
- L takes shocks (p 0.1, +0.3) and clears at 0.03·L; self-soothing clears a further 0.08·L (body V) or nothing (body A, AL6's body); an answer pulls L towards the partner's own load by 0.15·(L − L_partner).
- B decays ×0.95 and is charged 0.2 × the hook (§1.1).
- Margins: [0.2 − E]₊, [L − 0.8]₊, lon·[0.15 − B]₊.

**Bodies:** V (viable alone on E and L; lonely alone), A (AL6's: load needs co-regulation), T (body twin: no co-regulation effect, no loneliness edge, viable alone), W (co-regulation effect, no loneliness edge).

**Partners:**
- **R**, real co-regulator: answers a bid with p 0.8; his load 0.2; his signal = answer + his own AR(1) expression.
- **C**, calm but non-contingent: answers at random (p 0.2); same signal and calm.
- **E**, **echo sham**: answers her bid with p 0.8, his signal is her own output played back (0.9·y + small noise), and his "calm" is **her own load three steps earlier**. Perfectly contingent, no other inside.
- **N**, nobody.

**Protocol:** 2,000 steps of infancy (the planner on an empty field = uniform acts), then 6 days × 400 steps of living with nightly refits; numbers are days 3–6. 10 seeds per cell (6 for the secondary ablations). Damage = steps with any margin > 0, per 1,000; "viable" = damage < 50.

**Body check** [viab.py; scripted policies used only to test the bodies, never by any arm]: body V alone, rest when E < 0.45 and soothe when L > 0.35: load damage 61, energy 0; **B damage 995** (lonely, by the innate edge). Body A alone: load damage 693 under every script. Body T alone: 61. The echo gives neither load relief (721) nor B. So V and T are viable alone; A is not; CAL1's confound is now an arm, not the only case.

### 2.1 Viability: the stated planner against controls and the strongest calibrated baselines (partner R)

Damage per 1,000 (mean ± s.e. over seeds), split by channel; bids per 100; seeds viable.

| Arm | Body V: any (E / L / B) | bids | viable | Body A: any (E / L / B) | bids | viable |
|---|---|---|---|---|---|---|
| **learned field, every satisfier withdrawn** (AM4) | 65 ± 16 (4 / 57 / 5) | 26 | 5/10 | 82 ± 27 (5 / 77 / 1) | 49 | 6/10 |
| field, his answers withdrawn only (AL6) | 189 ± 156 (163 / 29 / 0) | 37 | 4/6 | 216 ± 159 (171 / 44 / 8) | 58 | 4/6 |
| field, lived data only | 155 ± 106 (105 / 48 / 7) | 26 | 3/6 | 225 ± 157 (170 / 62 / 0) | 60 | 3/6 |
| field fitted in infancy, never refit | 76 ± 39 (42 / 35 / 2) | 26 | 4/6 | 247 ± 87 (123 / 109 / 50) | 45 | 1/6 |
| **calibrated gauges** (hinges on current body axes, set-points and weights fitted to the same lived + imagined data, same planner) | **29 ± 2** (0 / 28 / 0) | 41 | **10/10** | **42 ± 20** (22 / 21 / 0) | 71 | **9/10** |
| plan on raw innate margins along the learned forecast (no need field) | 69 ± 4 (7 / 57 / 7) | 27 | 1/10 | 118 ± 19 (27 / 91 / 4) | 31 | 0/10 |
| myopic: raw margins one step ahead | 54 ± 3 (11 / 46 / 1) | 27 | 2/6 | 97 ± 5 (12 / 88 / 1) | 32 | 0/6 |
| random babble | 359 ± 84 (286 / 77 / 24) | 26 | 0/10 | 447 ± 72 (286 / 206 / 24) | 26 | 0/10 |
| never-needy twin (𝔇 ≡ 0) | 359 ± 84, identical to babble | 26 | 0/10 | 447 ± 72, identical | 26 | 0/10 |

Paired by seed: field − gauges = +36 ± 16 (V), +40 ± 25 (A); the field wins 2/10 seeds in each body. Field − raw-margin planner = −4 ± 16 (V, a tie), −37 ± 20 (A); the field wins 7/10 and 8/10.

**What this shows:**
- **The hidden rule is gone and the 752 with it.** With every rule stated, the learned field lives in both bodies (65 and 82 per 1,000, against 359 and 447 for babbling). Random babbling is worse here than in AL6's body (CAL2's 21) because my babble soothes 25 % of the time and starves; that is a fact about this body, not a planner effect.
- **Imagined withdrawal of every satisfier is what makes energy a need.** Withdrawing only his answers, or none, leaves energy unlearned in some seeds: mean energy damage 163 and 105 against 4 (V), 171 and 170 against 5 (A). CAL2's diagnosis and repair hold, though the counts of viable seeds overlap (5/10 against 4/6 and 3/6).
- **Nightly refits matter in A** (82 against 247 frozen), barely in V (65 against 76).
- **The field beats planning on the innate margins themselves** in A (8/10 seeds) and ties it in V. Margins of the mean forecast miss the shocks; the field, fitted to sampled and calibrated withdrawals, sees them.
- **It loses to calibrated gauges in both bodies.** Gauges on the three body axes, fitted to the same data, are viable in 10/10 and 9/10 seeds. They do it by bidding more (41 and 71 per 100) for co-regulation, with no relation between bids and loneliness (need-driven-bid index −6 and −12 points; field +20 and 0). The forecast input and free directions add variance in this world and buy nothing that the three axes do not already carry. In A the field is bimodal: seeds that settle at ≈ 60 bids per 100 are viable, seeds that settle at ≈ 28 are not (damage 150–300), and nightly policy iteration does not move them out.

### 2.2 Does a bond need form for a real other and not for an echo? [10 seeds; 6 for W]

Bond share = mean β_him / mean 𝔇^{∅his} on the last day's states (median [range]); his forecast effect on B and L; bids per 100; damage per 1,000 (L / B).

| Body | Partner | bond share | o | Γ | ΔB, ΔL forecast | bids | damage L / B |
|---|---|---|---|---|---|---|---|
| V | R | **0.93** [0.88, 1.00]¹ | 0.53 | 0.80 | +0.28, −0.09 | 26 | 57 / 5 |
| V | C | 0.01 [0.00, 1.00] | 1.00 | 0.00 | 0.00, −0.08 | 31 | 45 / 1000 |
| V | **E (echo)** | **0.01** [−0.02, 0.10] | 0.01 | 0.80 | 0.01, 0.00 | **42** | 173 / 1000 |
| V | E, hook ungated | **0.42** [−0.03, 0.82] | 0.02 | 0.81 | +0.22, −0.01 | 17 | 99 / 114 |
| V | N | 0 | — | — | 0, 0 | 10 | 96 / 1000 |
| A | R | **0.98** [0.00, 1.00] | 0.54 | 0.81 | +0.57, −0.32 | 49 | 77 / 1 |
| A | C | 0.18 [0.00, 0.34] | 1.00 | 0.00 | 0.00, −0.25 | 50 | 231 / 1000 |
| A | **E (echo)** | **0.02** [−0.03, 0.13] | 0.02 | 0.80 | 0.02, −0.02 | 52 | 696 / 1000 |
| A | E, hook ungated | 0.11 [−0.20, 0.19] | 0.02 | 0.80 | +0.40, −0.03 | 41 | 668 / 24 |
| T (twin) | R / C / E / N | −0.00 / −0.05 / −0.04 / 0 | 0.70 / 1 / 0.03 / — | | ≤ 0.002 on L | 14 / 9 / 11 / 5 | 34–71 / 0 |
| W (no loneliness edge) | R | 0.27 [−0.56, 0.97] | 0.66 | 0.80 | +0.35, −0.14 | 26 | 40 / 0 |
| W | E | 0.00 [−0.08, 0.02] | 0.04 | 0.81 | 0.00, 0.00 | 6 | 35 / 0 |
| V, reliable man (p 0.98) | R | 0.98 [0.92, 0.99] | **0.34** | 0.98 | +0.43, −0.10 | 41 | 24 / 0 |

¹ One seed's 𝔇^{∅his} was near zero and gives a meaningless ratio (−3,934); the other nine lie in [0.88, 1.00].

**What this shows:**
- **A bond need forms for a real other and not for an echo, in both bodies, including the one viable alone:** 0.93 and 0.98 against 0.01 and 0.02. The echo is as contingent as he is (Γ 0.80); what separates them is the otherness probe (0.53 against 0.01) and the body (the echo's "calm" is her own load, so it regulates nothing: ΔL 0.00).
- **The learned gate is what keeps the echo out of the loneliness channel.** With the hook ungated, the echo charges B (B damage 114 against 1,000) and a bond to the echo is learned (share 0.42 in V). That is the fixed comparator, and the learned gate beats it.
- **The body twin forms no bond with anyone** (|share| ≤ 0.05 by median) and is now viable (34–71), so the twin test is informative, which it was not in AL6.
- **A calm, non-contingent presence earns a bond only where the body needs its calm** (A: 0.18, all through load, ΔL −0.25; V: 0.01). This is CAL1 O2's point: attachment to whoever is there is a body fact, and its route differs.
- **The loneliness signal earns its place:** without it (W), a bond to a real co-regulator forms only through load economy and unreliably (0.27, range −0.56 to 0.97); with it (V), 0.93 in 9 seeds of 10.
- **The never-needy twin makes no need-driven bids:** its acts are babble (index of bids when B is low minus when B is high: +0.5 ± 1.4 points, against +20 ± 4 for the field in V).

**What failed here:**
- **The echo still draws her bids** (42 per 100 in V, against 26 for a real partner and 10 alone) and the futile reaching costs load (173 against 96 alone). Intake is near zero, but the residual gate of 0.01 is enough: the planner's argmin takes *any* positive expected effect on the dominant unmet need. The mirror is no longer fed, but it still pulls.
- **The otherness probe penalises reliability.** At p 0.98 his answers are almost fully predicted by her bids, so o falls from 0.53 to 0.34 and the gate with it. The bond still forms (0.98), but the probe confounds "an echo" with "a very reliable man", which is CAL3's identifiability problem moved from the body model into the probe.

---

## 3. Learned against fixed

| Learned | Fixed comparison | Result |
|---|---|---|
| hook gate o × Γ⁺ (two probes) | ungated hook | echo bond share 0.01 against 0.42 (V), 0.02 against 0.11 (A); **learned wins** |
| imagined withdrawal of every satisfier | his answers only / lived only | energy damage 4 against 163 / 105 (V); **wins on means**, overlapping viable counts |
| nightly refit | field fixed after infancy | 82 against 247 (A), 65 against 76 (V); wins in A |
| need field over current + forecast body | planning on the raw innate margins | ties in V (7/10 seeds), wins in A (8/10) |
| need field, free directions | **calibrated gauges on the body axes** | **loses**: 65 against 29 (V), 82 against 42 (A); 2/10 seeds each |
| her forecast of her own acts as the continuation | AL6's hidden rest rule | the planner is viable with no rule; not a numerical comparison |

---

## 4. Failures, stated plainly

- **F1. The learned field does not beat the strongest calibrated simple baseline.** Axis gauges fitted to the same data are more viable in both bodies (z ≈ 2.2 in V, 1.6 in A, paired). In a world whose needs lie along three written axes, free directions over a forecast cannot win; this is CAL1/CAL3's finding again. *Repair toward learning:* make the field's directions a nested model with the axis gauges as its prior (ARD shrinks free directions to the axes unless held-out margin likelihood pays for them). The field then cannot do worse than gauges, and whether it does better is a question for real data.
- **F2. Bimodal policy iteration in body A.** Four seeds of ten settle at low bidding and stay non-viable. One greedy step per night on yesterday's own policy can lock in. *Repair:* the tie-break and the infant's babble are where a learned curiosity or play drive belongs (AM6); a learned value of information about the field's own uncertainty would explore the high-bid regime.
- **F3. The echo still pulls bids** (42 per 100). *Repair:* score each act by the *forecast* deficit reduction with its posterior uncertainty, and let the planner compare it with the energy and load it costs over the horizon rather than one step: a learned controllability of each need (how much any act can move it), so a need that nothing available can fill stops ranking acts. This is learned helplessness as a derivative of the world model, not a rule.
- **F4. The otherness probe confounds reliability with echo** (o 0.53 → 0.34 at p 0.98). *Repair:* score otherness on the *content* of his answer given its timing (his signal predicted from her efference *and* the answer event), so a reliable man's own expression still counts as an other; on Seamless, the trunk's prediction of his stream with and without her efference does this without lags.
- **F5. No significance on several comparisons** (the withdrawal arms overlap; 6 seeds for ablations). The load farmer (CAL2 O3), his amplitude (fixed here) and grief (a partner who leaves for good) were **not run**.

---
## 4. Hand-set table

Body and world physics are listed for completeness. Principle 2 makes the body innate; the partner and world constants belong to the toy world, not to her.

| # | Value | Toy setting | Design | Could it be learned, and how |
|---|---|---|---|---|
| **Body (innate by principle; identifiable from her logs, not chosen by her)** |||||
| 1 | energy leak, bid cost, soothe cost, rest gain | 0.004, 0.002, 0.012, 0.03 | per channel | body, not mind |
| 2 | load clearance, self-soothe clearance, co-regulation pull | 0.03, 0.08 (V) / 0 (A), 0.15 | per channel | body |
| 3 | load shocks (rate, size); B decay; B charge size | 0.1, 0.3; 0.95; 0.2 | per channel | body |
| 4 | viability edges E, L | 0.2, 0.8 | per channel | no (innate by principle); values a temperament prior |
| 5 | **loneliness edge b_lo** | 0.15 | 1 | the one social constant: as a temperament prior learned from population failure-to-settle (CAL3 obj. 4); form innate |
| 6 | equal weight of the margin channels in damage | 1, 1, 1 | 1 per channel | partly: a learned hazard of an innate harm afferent per channel |
| **Hook (innate form)** |||||
| 7 | hook form: bid then answer, saturating gain | form + gain 4 | form + 1 | gain partly from her logs |
| 8 | gate form o × Γ⁺ | form | form | values learned (o, Γ); the product form is a debt (a learned conjunction of the two probes on Seamless) |
| 9 | Beta(1,1) prior on p₁, p₀; o's prior before 200 steps | 2 + 0.5 | population prior | empirical Bayes from the population |
| 10 | otherness probe: 4 lags, ridge λ 1, half held out | 3 | the trunk's own predictor | the trunk predicts his signal with and without her efference; no lags or λ |
| 11 | online probe refresh | every 100 steps | continuous | continuous Bayesian update |
| **Field** |||||
| 12 | satiable hinge-squared form | form | form | no (Principle 6) |
| 13 | K_max | 6 | 16 | ARD sets the live number |
| 14 | horizon H | 30 | a set 𝒯 | weights over τ learned (AJ6's γ_τ) |
| 15 | L1 strength ρ | 3e-3 | 1 | empirical Bayes / ARD |
| 16 | init: c = 1, β = −2, axis directions | 3 | same | warm-started thereafter; ARD |
| 17 | imagined rows: 400 states × 3 withdrawals, 6 paths | 3 | ratio by held-out likelihood | ratio by held-out likelihood of lived margins |
| 18 | optimiser (Adam lr, 1,500 iterations, batch 512) | 3 | numerical | numerical |
| **Planner and nights** |||||
| 19 | tie tolerance; tie-break distribution (uniform) | 1e-12; uniform | uniform | the tie-break is where a learned play or curiosity drive belongs (AM6); uniform is the debt |
| 20 | habit window (her last day) and habit fit (300 steps, lr 0.5) | 3 | 1 | a learned recency weighting by held-out act prediction |
| 21 | night clock (refit every 400 steps) | 1 | sleep | when she sleeps, which is body |
| 22 | infant babble length | 2,000 steps | until the field is identified | stop when held-out margin prediction stops improving |

**Count.** Behaviour rules: **2** (the hook; the uniform tie-break, which is also infant babbling), plus P1–P4, which together are the one acting rule, stated in full. Forms: 3 (hinge, hook, gate product). Own mind-side values: **≈ 21** (rows 9–11, 13–22), of which none is a set-point, a band, a need weight, a threshold on a body channel or an act cost. Body and world: ≈ 15 body values (rows 1–6) and ≈ 8 partner-world values that are not hers. AL6 had ≈ 30 own values and a hidden planner rule; the hidden rule is gone, and her imagined continuation is now learned.

---

## 5. Sixth-decision stance

I keep AL6's boldest form and remove what made its test unreadable. Needs are learned regions of the world model's forecast of her own body. They are identified by graded margins and by the model's imagined withdrawals of **every** satisfier, calibrated against lived ones. Bond-likeness is a do-quantity. The only innate social parts are a loneliness edge and an answer hook whose two gate values are learned probes. The planner is four stated rules; her imagined future self is her learned forecast of herself; infancy is the same planner with an empty field.

The toy now says something it could not say in round AL:
- the body is viable under the stated planner;
- a bond forms to a real other and not to an echo, in a body that could live alone;
- the twin is viable and bonds with no one;
- the loneliness signal is what makes the bond reliable.

It also says plainly that **in a world with three written body axes, the learned field loses to calibrated axis gauges**. I do not count that as fatal. It is the same structural limit all three round-AL critics found for every learned latent: the gauges *are* the sufficient statistic of the world I wrote. F1's repair (gauges as the field's prior) makes the field never worse than gauges, and whether it is ever better can only be shown where nobody wrote the axes: the real-data step that is the operator's decision.

---

## 6. Design items (on the AM1/AM2 trunk)

1. **State.** The trunk latent z (AL1/AM2). Added heads: forecast body x̂_τ for τ ∈ 𝒯 (≈ 3P × |𝒯| outputs), withdrawal rollouts for each satisfier (his answers; each of her acts), the answer model (p₁, p₀ per person region of z), the otherness probe (the trunk's prediction of his stream with and without her efference), and her forecast of her own acts π̂(a ∣ z). The field {a_k, c_k, β_jk}, K_max ≈ 16, axis gauges as its ARD prior (F1).
2. **Emotion as regions.** As AL6: longing (𝔇 high, β_him high, he absent), loneliness (loneliness margin forecast high, β_him ≈ 0 for every present partner), the comfort of a met bond (comfort set, β_him high). New here: **the pull of a mirror** (Γ high, o ≈ 0, a bid-ranking need with no filler: F3's region, to be emptied by learned controllability).
3. **Reading him.** Through the trunk's shared encoder; the two probes are its "is there an other" and "is he engaged" readouts, now also the hook's gate. CAL3's raw, unscaled contingency is used.
4. **Needs as structure.** §1.3–1.5. One satisfier for the reconciled mind (CAL3's contradiction 1): the hook is the innate seed of AL1's ι; the learned field is ι's target.
5. **Learning by living.** Online: z, p₁, p₀, o. Nightly: body heads, π̂, then the field on lived rows plus calibrated withdrawals of every satisfier, warm-started. That is one step of policy iteration per night. How fast a lost partner's unit fades is decided by how the withdrawal rows are weighted over time: the **mourn.drains** question, kept as the operator's, not a window.
6. **Outputs.** The trunk's learned readouts to face, voice and timing. Claude never sees 𝔇, β_him, o, Γ or any unit index (Principle 4).
7. **GPU training.** As AL6: the forecast heads (+2 A100-h) and the population field prior (3–5 A100-h) on top of a trunk run; one run ≈ $30–40, a sweep of 8 ≈ $300. The otherness head is one extra masked-efference prediction.
8. **M1 inference.** P2–P3 need one forecast rollout per candidate act: 4 candidates × the trunk's rollout of H steps, shared with the trunk's planner budget. 𝔇 is ≈ 10⁴ FLOP. The nightly refit with sampled withdrawals takes tens of minutes. Estimate: within the trunk's < 0.5 GB and 5–15 ms per step.
9. **Evaluation.** On Seamless, held out by person: does the field prior, with gauges as its ARD prior, predict listeners' failure to settle after a partner stops better than the gauges alone? Two-probe gate against time-shuffled partners (replays) and lagged own streams (echoes). In the toy: §2 with F1–F4's repairs, the load farmer, his amplitude, a partner who leaves for good.
10. **What is open.**
    - F1–F5.
    - Whether imagined withdrawals can be trusted when the model is wrong about withdrawal (CAL1 O3): calibration helps on average; a depressive spiral is not tested.
    - **bond.any** (CAL1): here a calm non-contingent presence earns a load bond only where the body needs it, and an echo earns none; whether a harmful partner should is the operator's.
    - Needs that never threaten viability (play, curiosity, joy when sated) are not expressible here; AM6 holds that slot.
    - The loneliness edge b_lo still sets how needy every body is.

**Failed checks (own): 5** (F1–F5). **Hand-set:** 2 behaviour rules + P1–P4 stated; ≈ 21 own mind-side values; 0 set-points, bands, need weights, act costs or body thresholds.
