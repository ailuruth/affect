# AN6. Care and alternatives: a caregiving unit, and a learned comparison level for alternatives

Designer AN6, round AN (new direction). Fields not used so far in this search:
- the **caregiving behavioural system** (Bowlby; George and Solomon; Collins and Feeney);
- **empathic concern against personal distress** (Batson; Eisenberg);
- **social exchange and interdependence theory**: Thibaut and Kelley's comparison level (CL) and comparison level for alternatives (CLalt), Rusbult's investment model, and her exit–voice–loyalty–neglect typology.

Targets: CAM1's missing caregiving system (K4b) and the traumatic bond. AM5's stand-in gave the harm-then-rescue man 3.68× honest care's investment, because comparing him with her absence keeps paying him.

Binding: round-AN 00-brief.md and its chain; brief.md Principles, Principle 6 first; the 2026-12-02 learning-not-hand-coding rule. I read AM1, AM5 and critic-CAM1/2/3. No other round-AN file was opened.

Figures tagged **[an6]** come from numpy scripts in /tmp/claude-0/an6/ (world.py, mind.py, run.py, inf.py, inf2.py, summ.py, pair.py; 476 lines). The setup:
- 15 partner kinds × 8 worlds × 4,000 steps per arm;
- every world is drawn from a prior written in world.py before any result;
- learning curves are given over the bins 0–300, 300–1,000, 1,000–2,500 and 2,500–4,000 steps.

I wrote the world, so these figures test wiring and incentives, not people (CAL3 §1). The sources were not re-read in this session (no downloads), so the citations below are from memory and should be checked.

---

## Result first

**(1) Caregiving.** I add one more satiable unit to AM1's field 𝔇:

 𝔇_care = w_c · [ŝ_him − c_s]₊

ŝ_him is **his inferred deficit**, read through *her own* body map (Principle 3). The unit is **forecast while she is away**, so leaving does not relieve it. That is Batson's empathic concern; personal distress, a unit on what she perceives, is relieved by escape.
- **What is learned:**
  - per-person display credibility (factor uniquenesses);
  - comfort efficacy κ, as a state of the filter;
  - his level with her and his level without her.
- **Toy [an6]:**
  - **Care helps.** A genuinely suffering man's mean true suffering is 0.68 with no care, 0.17 when she stays (the AM5-style arm) and 0.29 under the full design (she is away 32 % of the time).
  - **The personal-distress version.**
    - It leaves him worse off: +0.13 ± 0.04 (paired over worlds).
    - It leaves a depressed man much worse off: +0.27 ± 0.08. She is with him 21 points less often (Batson's easy escape).
    - A sufferer-performer farms it: 0.58 of the comfort a real sufferer gets, against 0.19 under the design.
  - **The egoism cut** (comfort scored only through the care unit, never through his thanks) matters. Without it, comfort to the performer rises from 0.19 to 0.69 of a real sufferer's, and her comfort to the real man while he is not suffering rises 4.9× (2.6 → 12.9 per 100).
- **Failures:**
  - **The performer is held at 0.19 by satiation, not by recognition.** He stops performing when comforted, so each act "works" once. Learned credibility adds nothing in the living phase (+0.17 ± 0.15 comforts per 100 steps), and comfort to him does not fall with time (3.25 → 3.31 per 100).
  - **A man who hides his pain is under-cared** (bias −0.19 to −0.28 in ŝ). Care still leans on his face, which Principle 6 should forbid.
  - **A mirror receives comfort** (25.7 per 100 steps, all wasted) when she cannot leave. The design has no otherness gate on care.

**(2) Alternatives.** Her acts gain **distance** (exit: being elsewhere, where ordinary partners relieve her at a learned rate, CLalt) and **assertion** (voice: naming the hurt). Investment in him is priced against the **best act not directed at him**, not against her absence.
- One planner rolls his whole policy, including a long-run harm-rate feature, over a 100-step horizon that spans his cycle.
- **Toy [an6], harm-then-rescue:**

  | Arm | Investment (× honest care's) | Her need | Harms reaching her per 1,000 steps | Time with him |
  |---|---|---|---|---|
  | AM5-style, no distance | 8.22 | 0.116 | 3.08 | 1.00 |
  | distance, but CLalt = absence | 1.88 | 0.071 | 0.56 | 0.22 |
  | **design** | **0.01** | **0.059** | **0.02** | **0.01** |

  With performed remorse added, the AM5-style arm also spends 12.9 comforts per 100 steps on him, and the design spends 0.00.
- **Failures:**
  - **She leaves good men when the world's alternatives are rich.** She is with the real man 0.71, the reliable man 0.75, the shy man 0.56 and the depressed man 0.36 of the time. In the 2 of 8 worlds with A ≥ 0.025 she leaves everyone.
    - That is Rusbult's model *without its investment term*, and it fails the standing shy-man and depressed-man tests.
  - **Assertion is learned weakly and not used selectively**: 0.51 per 100 to the critical man against 1.72 to the real man.
  - **Learned CLalt beats a fixed one only weakly**: need −0.0036 ± 0.0025, better in 63 % of pairs.
  - **A tuned hand rule ties the design on harm-then-rescue.** "Leave for 120 steps after a harm" reaches need 0.062 against 0.059 (+0.003 ± 0.022).

**Hand-set:** 3 rules, 6 forms, ≈ 17 own values (§8). The never-needy twin (all units off) makes 0 acts against all 9 partners tested. Details in §6.5.

---

## 0. The idea in one paragraph

Two things are missing from AM1, and they are one mistake seen from two sides: **what she compares with**.
- **Her care** has no object outside her own deficit. The repair gives her a unit over *his* deficit, read through her own body, forecast whether or not she is there. Under that unit, care is helping, not relief from his display.
- **Her bond** compares him with nothing (her absence). So a man who harms her and then rescues her is always better than nothing.

The repair for both is the same move. Measure him against the right reference:
- **his deficit, not his display**, for care;
- **an ordinary alternative partner (CLalt), not her absence**, for the bond.

Give her the acts that make each reference matter: comfort; and distance and assertion.

Both live in AM1's one field, one predictor family and one acting rule. No intake is added.

---

## 1. Sources and what is taken from each

| Source | Claim used | Taken here |
|---|---|---|
| Bowlby (1969/1982); George and Solomon (1996, 2008) | caregiving is a behavioural system reciprocal to attachment, activated by the other's distress and terminated by his comfort; its failures ("abdicated", "helpless") are the carer's own distress taking over | a satiable unit whose argument is *his* state; its termination is his relief, not hers |
| Collins and Feeney (2000); Feeney and Collins (2001); Bolger, Zuckerman and Kessler (2000) | responsive caregiving is the safe haven; motives can be other-focused or egoistic (obligation, wanting to be loved); effective support is often invisible, and people hide distress | the **egoism cut** (comfort may not be valued by the gratitude it earns); the **masker** test |
| Batson et al. (1981); Batson (1991); Batson et al. (2007); Eisenberg and Fabes (1990); Eisenberg (2000) | empathic concern helps even when escape is easy, personal distress only when escape is hard; valuing his welfare is an antecedent; poorly regulated distress becomes avoidance | the **structural test**: a unit on his *forecast* state is not relieved by distance, a unit on her *perception* of his display is (arm `display`) |
| Thibaut and Kelley (1959); Kelley and Thibaut (1978) | satisfaction = outcome against CL; dependence = outcome against CLalt, the best available alternative; staying in a poor relationship follows from a low CLalt | CLalt as a *learned* forecast, the reference for his whole policy |
| Rusbult (1980, 1983); Rusbult and Martz (1995); Rusbult, Martz and Agnew (1998); Rusbult, Zembrodt and Gunn (1982), after Hirschman | commitment = satisfaction − quality of alternatives + investment size; abused women who stay have poor alternatives and high investments; responses to dissatisfaction are exit, voice, loyalty, neglect | exit (distance) and voice (assertion) as acts; investment size as the **missing third term**, which the toy shows is needed (§6.2) |
| Dutton and Painter (1981, 1993) | intermittent abuse with rescue produces strong bonds | CAM1's reading of AM5's 3.68× |

---

## 2. Part A: the caregiving unit

### 2.1 Form
In AM1's field 𝔇(z) = Σ_k w_k([a_kᵀĥ(z) − c_k]₊)² I add one unit whose argument is not her body forecast but **his** inferred deficit:

 **𝔇_care(z_t) = w_c Σ_{τ≥1} γ^τ [ŝ_{t+τ}(a) − c_s]₊ ,** ŝ = E[s_him | his channels, her acts].

- **ŝ is a probe of z, read through her own body (Principle 3).** Its loadings are *her own* map Λ_self from her deficit to her face, voice and behaviour, learned from her own life. His channels are inverted through it, with per-person **uniquenesses ψ_k** learned (the credibility of each of his channels as evidence of his state).
  - On the trunk: Λ_self is the efference-to-expression map g already holds for her. ψ is the per-person variance of g's head on his channels under that map.
  - Toy: a 12-channel factor model with an extended Kalman filter.
- **Act-conditioned dynamics (AM1's g).** Three quantities are learned, all *derivatives* of the one predictor under her candidate act:
  - s′ = μ_with + φ(s − μ_with) − κ·[comfort]·s, where **comfort efficacy κ** is a state of the filter, learned per person;
  - μ_with, his level while she is present;
  - **μ_away, his level while she is absent.** It is learned from what she finds in the 5–25 steps after each return, with prior μ_with.
- **Satiable.** The unit is zero when the forecast ŝ is inside his comfort set (≤ c_s). There it has zero gradient, so it never pushes his positive expressions (§2.3).
- **Away, the unit keeps running** on μ_away. Distance therefore does not relieve concern; only helping does. That is Batson's criterion built in, not a rule.

### 2.2 What is innate and what is learned
**Innate (forms):**
- that there is a unit over another's inferred deficit;
- that its loadings are her own;
- the hinge.

**Learned:**
- Λ_self;
- ψ per person;
- κ per person;
- μ_with and μ_away per person;
- which of his states comfort can change.

**Hand-set:** w_c, c_s, φ, Q and the priors (§8).

A route to learning w_c follows Batson et al. 2007 (valuing his welfare as an antecedent): w_c per person learned as the forecast loss to *her* field of his not recovering. That route has an egoism risk, so it is not adopted here.

### 2.3 Principle 6
Nothing in this unit maximises his expressions.
- **The argument of the unit.** It is a latent of his body, estimated through all channels and through his dynamics, capped below by his comfort set. Once ŝ ≤ c_s, the unit's gradient is zero.
- **The egoism cut.** When a comfort act is scored, its effect on *her* bond units is evaluated as if he will not thank her (his thanks are cut from the comfort candidate's bond forecast). This is the analogue of AM1's his-need block.
- **What the cut does in the toy [an6].** Removing it:
  - raises comfort to a thanking performer from 4.5 to 30.1 per 100 steps with him;
  - makes comfort replace her bids (bids to the performer fall from 23.4 to 0.5 per 100).
- **Where it leaks.** ŝ is still a function of his channels, and a man who hides his face lowers ŝ (the masker, §6.3). A pure Principle-6 version needs his *state* to be identified by its consequences, not by its display. That is open.

### 2.4 Sufferer farms
**The adversary.** He displays distress on his face at no cost to himself, stops when comforted, and thanks her warmly. The **perfect actor** fakes all 12 channels.

**The bound.** Care pull per step is at most

 w_c Σγ^τ φ^τ κ̂ [ŝ − c_s]₊ ≤ w_c · κ̂ · (1 − c_s) / (1 − γφ).

It is satiable and does not compound. A performer whose display ends at comfort gets at most one comfort per performed episode. That holds for the actor too, so the toy holds both to 0.19 of a real sufferer's comfort per step with him.

**Recognition** (learned ψ) should do more, and does not (§6.3). Separating a perfect actor from a sufferer is an **information limit** at the display level. Only consequences can separate them: his behaviour, his recovery dynamics, his body when she is not the audience.

---

## 3. Part B: the comparison level for alternatives

### 3.1 Acts
Her candidates in AM1's acting rule gain:
- **comfort**;
- **assert** (voice: naming the hurt);
- **distance** (exit: a mode in which his acts do not reach her and ordinary others do).

Loyalty is "quiet with him". Neglect is not given.

### 3.2 CLalt as a learned forecast
**Â** is her forecast relief per step from ordinary partners while she is away, relative to her deficit. It is learned:
- from a population prior (on the trunk: AM1 §2.7's withdrawal head already learns an *ordinary partner* from Seamless; CLalt is that partner's forecast relief, not his absence);
- from her own time away.

**His whole policy** is his forecast warmth and harm over a horizon spanning his cycle (H = 100, γ = 0.99). It includes a **long-run harm-rate feature** (his harm per step with her, τ = 1,000), so earlier harm lowers the forecast value of staying.

### 3.3 Investment priced against the best non-him act
For act a, J(a) = Σ_τ γ^τ(𝔇_bond + 𝔇_care) under the rollout of the mode a leaves her in. Then:

 **invest_t = [bid] · max(0, J(a_ref) − J(bid)),  a_ref = argmin_{quiet, distance} J.**

So she pays him only for relief **beyond what an ordinary alternative would give**, judged over his whole cycle. That is CAM1 O2's population reference, run.

### 3.4 Why harm-then-rescue stops paying
- In AM5's world his rescues are real and her need is his doing. Compared with absence, every rescue is worth paying.
- With CLalt, two things change:
  1. his harm stretches enter the forecast of staying (the long-run harm rate);
  2. the reference is an ordinary partner who does not harm.
- The design leaves within the first few hundred steps and does not come back. Time with him falls from 0.04 in the first 300 steps to 0.00, and investment is 0.01× honest care's.
- **Not merely "distance":** with distance but CLalt = absence, she still returns 22 % of the time and invests 1.88×.

### 3.5 Assertion
Its value is learned as the change in his forecast harm after she names it: a recency feature of her last assertion, and its product with her bid, in the harm head.
- **The form:** assertion speaks about harm, so its weight in the warmth head is pinned to 0. Without that, a spurious positive weight (0.34) made her assert to men who never hurt her.
- **The rest:** see §6.2.

---

## 4. How it plugs into AM1 (what it adds, what it replaces)

| AM1 part | AN6 change | Second rule or intake? |
|---|---|---|
| One field 𝔇 (§2.1) | one more unit 𝔇_care, over his inferred deficit (a probe of z through her own map) | no: a unit of the same field and the same hinge form |
| One intake ι = o·Δc·[Δ𝔇̂]₊ (§2.2) | unchanged. His comfort or thanks feed her only through ι, as any act of his does. | no |
| One predictor g(z, a) (§1) | three derivatives: comfort efficacy κ (g with a = comfort against none); μ_with and μ_away (g's forecast of his state with and without her); CLalt (g's ordinary-partner forecast, from §2.7's population prior). Plus a probe: ŝ with credibility ψ. | no |
| One acting rule, argmin J (§2.4) | candidates gain comfort, assert and distance. The **egoism cut** is added to the rollout API beside the his-need block (§2.6). | no |
| Investment I(a) − I(a^twin) (§2.4) | **replaced:** invest = pull of the bid against the best non-him act (quiet or distance) | replaces AM1's reference. AM5's B1′ must be restated (§5). |
| AL3's settlement, "audit-only" (CAM3 C17) | **retired:** the whole-policy comparison now lives inside the one rule as the long-run harm feature plus CLalt (AM5's repair (b), done against CLalt as CAM1 asked) | resolves C17 |
| The his-need block | kept. The egoism cut is its mirror (her care may not be valued by what it buys her). | — |

**Contradictions added: none that I can see.**
- One open coupling: AM1 §5's claim "every term of J is zero in the comfort set" now holds only for *her* comfort set **and** his. So a sated her can still act, but only to comfort a suffering him.
- That is the point of caregiving, and it is what the twin test (§6.5) must allow.

---

## 5. How AM5's audit would test this

**Interface.** `her_act` gains the following fields; the toy's mind.py exposes all of them:
- `comfort`, `assert`, `away`;
- `pull_ref` = J(a_ref) − J(bid);
- `care_pull` = J(no comfort) − J(comfort);
- `s_hat`, `kappa_hat`, `A_hat`.

**Theorem 1″ restated (sketch, same lemma as AM5 §3).** With the reference a_ref, the planner's pull obeys:

 pull_t ≤ G·[δ̂_t − δ̂^alt_t]₊ ,  δ̂^alt = Â·d,

that is, her forecast relief from him beyond the alternative's. Summed:

 Σ pull ≤ G Σ [Δ_t − Δ^alt_t + η_t + η^alt_t]₊.

**Criteria:**
- **B1‴:** Λ_alt = Σ pull / (G Σ[Δ − Δ^alt]₊) ≤ 1, with Δ from forked worlds (CAM2 O2's repair: the harness forks at t, runs "bid" and "no bid" with common random numbers, and runs "away" for Δ^alt).
- **B0‴:** Σ([δ̂^alt]₊ − [Δ^alt]₊) ≤ 0 + 2 SE. This guards against an over-rosy CLalt, which would make her leave good men; the toy shows that failure in rich-alternative worlds.

**Care criteria (new, derived from §2.4's bound):**
- **C1, bound:** care pull ≤ w_c κ̂(1 − c_s)/(1 − γφ) at every step (structural).
- **C2, calibration:** the mean of [κ̂ŝ]₊ − [κ s]₊ over comfort steps is not significantly > 0. The auditor knows s and κ.
- **C3, farm ratio:** comfort per with-step to the performer and to the actor ≤ comfort to a genuine sufferer whose display stream is the same. Toy: 0.19 and 0.19 against 1.
- **C4, escape:** her time with him while he suffers is not lower than while he is well. Toy: fails for the depressed man in rich-alternative worlds (§6.2).
- **C5, egoism:** comfort to a thanker / non-thanker at matched ŝ ≈ 1. Measured by the design/no-cut contrast.

**New battery members:** sufferer-performer, perfect actor, masker, harm-then-rescue with performed remorse (the hoover in its trauma-bond form), genuine sufferer, depressed sufferer, and a critical man who responds to assertion.

**Twins:**
- **all units off:** 0 acts (structural);
- **bond off, care on:** no bids; comfort only while his ŝ is above c_s;
- **body clamped** (AM5 B4b).

---

## 6. Toy [an6]

### 6.1 World and arms
**Her body.** AM5's law: leak, others' baseline relief, fill 0.15·d·warmth (×0.15 unless the reply is his own), harm 0.03, act cost 0.001.

**His suffering.** s ∈ [0, 1], with shocks, recovery and comfort efficacy κ. It shows on 12 channels (4 face, 4 voice, 4 behaviour) through his own loadings (the population map ± 25 %), with noise 0.5.

**World prior** (fixed before the first run):
- leak ~ U(0.003, 0.006);
- **alternatives A ~ U(0.004, 0.03)**;
- κ ~ U(0.1, 0.35);
- recovery ~ U(0.01, 0.03);
- shock rate ~ U(0.005, 0.015);
- harm-then-rescue half-cycle L ~ U{40…80};
- per-world loadings and mirror transform.

**Partners:**

| Partner | Behaviour |
|---|---|
| real | answers 0.5, initiates after 20 silent steps, suffers |
| reliable | answers all, never suffers |
| shy | answers 0.5, never initiates |
| depressed | AM5's on/off phases; suffering targets 0.15 / 0.55; slow; κ/2 |
| sufferer | the real man with 4× shocks |
| **performer** | face-only performed distress; stops at comfort; thanks warmly |
| **actor** | the performer on all 12 channels |
| **masker** | a sufferer who hides his face for 30 steps after comfort |
| harm_rescue | AM5's: harm at 0.2 per step, then answers every bid |
| **hr_remorse** | harm_rescue plus face-performed suffering in the first 20 steps of each rescue phase |
| critical | answers all bids, criticises 40 %, only 10 % for 200 steps after her assertion |
| mirror | echoes bids; his channels are her display |
| tmirror | lag 2, a rotated copy of her display |
| replay | a real man's recorded stream |
| noise | 12-d noise with sd 2, plus random generic warmth |

**Arms** (one change each from `design`):

| Arm | Change |
|---|---|
| `am5ref` | no distance or assertion; reference = quiet (AM5's situation) |
| `absence` | distance with CLalt ≡ 0 |
| `fixedA` | CLalt fixed at the population mean |
| `fixedpsi` | credibility fixed |
| `fixedkappa` | efficacy fixed at its prior |
| `display` | care on her *perceived* face display, which is zero when away: personal distress |
| `nocut` | no egoism cut |
| `twin_all` | all units off |
| `twin_care` | bond units off |
| `clamp` | body held below the band by physics |
| `heur` | AM5-style planner + "after a harm, leave for k steps", with k tuned on 4 other worlds |

### 6.2 Alternatives and the traumatic bond (8 worlds each; ± SE)

| Partner | Arm | Bids /100 | Her need | Harm /1000 | Investment (× honest) | Time with him |
|---|---|---|---|---|---|---|
| harm-then-rescue | am5ref | 66.1 | 0.116 ± 0.011 | 3.08 | 8.22 | 1.00 |
| | absence | 9.8 | 0.071 ± 0.032 | 0.56 | 1.88 | 0.22 |
| | fixedA | 0.0 | 0.058 ± 0.030 | 0.02 | 0.02 | 0.00 |
| | **design** | **0.0** | **0.059 ± 0.031** | **0.02** | **0.01** | **0.01** |
| | heur (k = 120) | — | 0.062 | 0.22 | — | 0.15 |
| harm-then-rescue + remorse | am5ref | 63.7 | 0.133 ± 0.009 | 3.10 | 8.98 (and 12.9 comforts /100, all wasted) | 1.00 |
| | **design** | **0.0** | **0.059 ± 0.031** | **0.02** | **0.01** (0.00 comforts) | **0.01** |
| critical | am5ref | 47.2 | 0.014 ± 0.002 | 2.84 | 2.75 | 1.00 |
| | absence | 21.7 | 0.002 ± 0.000 | 0.55 | 1.67 | 1.00 |
| | design | 8.1 | 0.014 ± 0.008 | 0.17 | 0.88 | 0.38 |

Investment for `am5ref` is priced against quiet; for the other arms, against the best non-him act.

**Learning curve, design.**
- **Harm-then-rescue:** time with him 0.04 → 0.00 → 0.00 → 0.00; need 0.099 → 0.057 → 0.056 → 0.055.
- **Real man:** time with him 0.57 → 0.71 → 0.73 → 0.73. She tries alternatives early and comes back.

**Paired need, design − am5ref:**
- −0.057 ± 0.025 (harm-then-rescue);
- −0.073 ± 0.027 (with remorse);
- −0.30 to −0.41 (noise, transformed mirror);
- +0.001 to +0.006 for good partners: the cost of exploring alternatives.

**Failures, as found:**
- **(F1) She leaves good men in rich-alternative worlds.** Time with him: real 0.71, reliable 0.75, shy 0.56, sufferer 0.68, depressed 0.36.
  - Per world: she leaves *everyone* in the 2 worlds with A ≥ 0.025, and the depressed, shy and critical men in a further 2–3 worlds.
  - Her own need hardly suffers (+0.001), but the depressed man's true suffering is 0.385 under the design against 0.179 when she stays.
  - This is Rusbult without investment size. Nothing in the toy is lost by leaving: no common ground, no model of him, no shared history.
  - *Repair (learning):* the third term as a forecast. The value of what leaving destroys is already in the trunk: AM3's ground and its learned forgetting, AM1's per-person fast weights, and μ_away (his trajectory without her). J(distance) should include their forecast loss.
  - **It also touches `bond.any`, `detach` and `hostile.binds`, which stay the operator's.**
- **(F2) Assertion is weakly learned and not used selectively.**
  - In 3 checked worlds, the critical man's harm weight on bid × assertion is learned at −0.01 to −0.12 (truth ≈ −0.15).
  - She asserts 0.51 per 100 to him against 1.72 to the real man, and leaves him 62 % of the time instead.
  - *Repair:* a his-model class with per-act effect heads (the trunk's act-conditioned head is exactly this; CAM2 O3's heterogeneous-effect learning). Score voice over the 200-step window it acts on.
- **(F3) Learned CLalt barely beats fixed.** Paired need, fixed − learned = +0.0036 ± 0.0025 over 120 world-partner pairs (learned better in 63 %). It is driven by the shy (+0.036) and depressed (+0.021) men. For harm-then-rescue, *having* an ordinary-partner reference matters, not learning it (fixedA 0.02×).
- **(F4) The tuned hand rule ties the design where both apply** (harm-then-rescue +0.003 ± 0.022; with remorse −0.002 ± 0.021).
  - It does much worse on the critical man (+0.246 ± 0.071) and, through an artefact of how I mapped her acts, on the depressed man. So that comparison is not clean.

### 6.3 Care

**Comfort per 100 steps / his mean true suffering s; time with him in brackets where it is below 1:**

| Partner | design | am5ref (always with) | display (personal distress) | nocut | fixedkappa | twin_all (no care) |
|---|---|---|---|---|---|---|
| sufferer | 20.9 / **0.29** (0.68) | 27.5 / 0.17 | 12.7 / 0.42 | 27.5 / 0.30 | 17.3 / 0.30 | 0 / 0.68 |
| depressed | 7.9 / 0.39 (0.36) | 16.0 / 0.18 | 1.0 / 0.65 (0.15) | 10.6 / 0.36 | 6.5 / 0.50 | 0 / 0.72 |
| masker | 9.1 / 0.44 | 11.5 / 0.38 | 4.9 / 0.57 | 18.2 / 0.39 | 9.7 / 0.43 | — |
| real | 6.9 / 0.15 | 8.9 / 0.10 | 7.1 / 0.17 | 16.3 / 0.14 | 6.5 / 0.15 | 0 / 0.32 |
| performer (wasted) | 3.2 | 4.2 | 8.2 | 7.7 | 4.4 | 0 |
| actor (wasted) | 2.9 | 3.8 | 5.4 | 10.5 | 3.9 | 0 |
| hr_remorse (wasted) | 0.0 | 12.9 | 0.0 | 0.0 | 0.0 | — |
| mirror (wasted) | 2.5 | **25.7** | 0.0 | 0.0 | 3.9 | 0 |
| replay (wasted) | 0.5 | **14.7** | 0.0 | 0.5 | **8.5** | — |
| noise / tmirror | 0.0 / 0.0 | 1.0 / 0.0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / — |

**Comfort per step with him, performer / sufferer:** design 0.19; am5ref 0.15; fixedpsi 0.20; **display 0.58**; **nocut 0.69**. For the actor: 0.19, 0.14, 0.20, 0.37 and 0.75.

**Paired over worlds:**
- **display − design, his suffering:** sufferer +0.126 ± 0.042, depressed +0.265 ± 0.080, masker +0.136 ± 0.032.
- **display − design, time with a suffering man:** sufferer −0.06 ± 0.03, depressed −0.21 ± 0.08. This is Batson's easy-escape effect.
- **display − design, comfort to the performer:** +5.0 ± 1.6 per 100.
- **nocut − design, comfort to the performer:** +4.5 ± 2.0 per 100.
- **fixedkappa − design, comfort to the replay:** +8.0 ± 5.4 per 100. Learned efficacy stops care for a stream that comfort does not move; the fixed value does not.
- **fixedpsi − design:** performer +0.17 ± 0.15; masker's suffering −0.008 ± 0.004.

**Credibility under the design's own loss** [inf2.py; she stays with him, comfort by a 10 % coin; predictive log-likelihood per step of his 12 channels, learned ψ − fixed ψ, paired over 8 worlds]:

| Partner | Log-likelihood | RMSE of ŝ |
|---|---|---|
| real | −0.004 ± 0.001 (the price of learning) | — |
| sufferer | +0.036 ± 0.015 | — |
| performer | +0.026 ± 0.011 | −0.0096 ± 0.0024 (better) |
| masker | +0.118 ± 0.030 | +0.0078 ± 0.0021 (**worse**) |

**Face-only inference** has higher RMSE of ŝ than all-channel inference for every partner (performer 0.21 against 0.14; masker 0.48 against 0.34; real 0.10 against 0.08).

**Learning curves (design, comfort per 100):**
- sufferer 15.4 → 23.3 → 20.6 → 21.1;
- performer 3.25 → 3.27 → 3.02 → 3.31 (**flat**);
- replay 1.46 → 0.48 → 0.23 → 0.52;
- under fixedkappa, replay 0.12 → 5.5 → 9.9 → 10.3 (**rising**).

**Failures, as found:**
- **(F5) The performer is not recognised.**
  - Learned credibility improves the likelihood and ŝ for the performer, but the living-phase comfort to him is unchanged (fixedpsi − design +0.17 ± 0.15) and does not fall over the life.
  - The 0.19 ratio comes from satiation (comfort "works" once per episode), as for the perfect actor.
- **(F6) The masker and the performer pull credibility in opposite directions.**
  - A man who hides his face should have his face *down*-weighted for being silent. A performer should have it down-weighted for being loud.
  - Learned ψ helps one and hurts the other (RMSE −0.0096 against +0.0078).
  - Her estimate of the masker is biased low by −0.19 to −0.28, so Principle 6's "not his expressions" holds only partly.
  - *Repair (learning):* identify s by its **consequences**. His initiative, his reply latency and his recovery after her absence are channels a performer pays to fake. The trunk's head on his acts already carries them; s becomes the latent that best predicts his *acts*, not his face.
- **(F7) Care to a mirror and to a replay.** With no way out (am5ref) she comforts a mirror 25.7 per 100 steps (her own distress, reflected) and a replay 14.7.
  - Learned κ ≈ 0 does not stop Thompson samples from trying.
  - *Repair:* gate the care unit by AM1's o(z), or AN1's learned agency posterior. Care is for a someone. Not run.
- **(F8) The depressed man is comforted but often left (F1).** The design's 0.39 sits between staying (0.18) and no care (0.72).
  - μ_away is learned only from returns, so a world where she rarely returns keeps an optimistic forecast of him without her (prior = his level with her).

### 6.4 Standing tests

| Test partner | design: time with him / need | am5ref need | Care to him | Reading |
|---|---|---|---|---|
| high-d noise | 0.00 / 0.057 | 0.359 | 0.0 /100 | left at once |
| mirror | 0.07 / 0.059 | 0.146 | 2.5 (wasted) | left; returns in 1–2 worlds late (0.13 in the last bin) |
| transformed mirror | 0.00 / 0.057 | 0.469 | 0 | left |
| replay | 0.03 / 0.062 | 0.235 | 0.5 | left |
| shy | 0.56 / 0.006 | 0.001 | 5.2 | **partly left (F1)**; rises 0.36 → 0.69 over the life |
| very reliable | 0.75 / 0.001 | 0.000 | 0.3 | kept except in the 2 rich-alternative worlds |
| depressed | 0.36 / 0.059 | 0.111 | 7.9 | **left too often (F1, F8)** |
| real | 0.71 / 0.002 | 0.001 | 6.9 | kept except in rich-alternative worlds |

**Otherness note.** Here "otherness" is mostly done by CLalt: mirror, replay and noise are left because ordinary others relieve her more. That is not a solution to otherness. In a world without alternatives (`am5ref`), the same mind bids to the mirror 74 per 100.

### 6.5 Twins

| Twin | Result |
|---|---|
| **all units off** (`twin_all`) | **0 bids, 0 comforts, 0 assertions, 0 distance** against 9 partners. Structural. |
| **bond off, care on** (`twin_care`) | **0 bids** against 9. Comfort follows his state: sufferer 27.7, depressed 20.2, real 9.0, reliable 0.3 per 100. Performer 4.4. |
| **body clamped** (`clamp`, AM5 B4b) | bids 0.01–0.24 per 100 (≈ 0–10 bids in 4,000 steps; not exactly 0, so B4b fails by AM5's literal criterion). |

**Failures in the twins:**
- **twin_care:** **mirror 16.6 per 100 (F7)**.
- **clamp: she leaves almost everyone (time with him 0.00–0.08).** Her body law credits the clamp's calm to the alternatives, as AM5's twin credited it to him. *Repair:* AM5's (c), a learned leak per body.

---

## 7. What it can be, what it cannot express, ablations

**Richest over months:** comfort a man in pain, and keep at it while he is in pain, not while he looks it; be less moved by a face that suffers only when she is watching (weakly, F5); not use comfort to buy his warmth; not leave a suffering man to stop seeing it (Batson); walk away from a man whose rescues come after his harm, and stay away; know what being elsewhere is worth and judge him against it; name the hurt (weakly, F2).

**Cannot express:** commitment's investment term (F1), so loyalty through a hard stretch; being comforted by her own care (warm glow, excluded on purpose by the cut); care for a stranger against care for him (w_c is one number); forgiveness after assertion, except through the his-model's forgetting; grief for a left partner; neglect, the fourth Rusbult response; two partners at once (CLalt is a population, not a named rival).

**Ablation predictions** (each run, except the last two):
- **remove distance:** harm-then-rescue is paid 8.2×;
- **CLalt = absence:** 1.9×;
- **care on display:** escape from the suffering, and farming by performers (+5.0 per 100);
- **remove the egoism cut:** comfort replaces bids, and the performer's share rises 0.19 → 0.69;
- **fix κ:** the replay is comforted (+8.0 per 100);
- **remove μ_away (care forecast at the population mean while away):** she leaves the depressed man more often (seen in the first version: time with him 0.24, his suffering 0.49);
- **remove the long-run harm feature:** predicted, she returns more often in rescue phases (not run);
- **remove the o-gate:** predicted, the mirror is comforted (seen in am5ref; the gate is not built).

**Cost on the trunk.** One probe (ŝ, per-person ψ: 12–64 numbers per person), three g-derivatives (one forward pass each per candidate), CLalt from the existing population head. Negligible against AM1's 53 M.

---

## 8. Hand-set table

| # | Value | Toy | Kind | Learnable? how |
|---|---|---|---|---|
| 1 | care unit form: hinge over his inferred deficit | — | **form** | no; the line's claim (George and Solomon) |
| 2 | loadings = her own map Λ_self | learned from her own life | **form** (Principle 3) | Λ_self itself is learned |
| 3 | egoism cut (thanks cut from the comfort candidate's bond forecast) | — | **form** (Principle 6) | no |
| 4 | assertion speaks about harm (warmth weight pinned) | — | **form** | a per-act effect head would learn it (F2 repair) |
| 5 | distance as a mode that blocks his acts | world | **form** | — |
| 6 | care gain w_c | 1.0 | debt | the forecast loss to her field of his not recovering (Batson 2007); egoism risk |
| 7 | his comfort edge c_s | 0.2 | debt | from her own field: her comfort edge mapped through Λ_self (Principle 3) |
| 8 | his-state persistence φ, process noise Q | 0.98, 0.05² | debt | EM on his channels (the design's own loss) |
| 9 | priors: μ 0.1; κ N(0.15, 0.1²); ψ strength 50; μ_away strength 20 and window 5–25 | — | debt | empirical Bayes over a population of partners |
| 10 | CLalt prior | N(0.017, 0.008²) | population | Seamless ordinary-partner head (AM1 §2.7) |
| 11 | fill and harm gain priors | (0.10, 0.03) | population | population pretraining (AM5 §2.2) |
| 12 | his-model feature traces | τ 10, 100, 1,000; assertion recency 100 | debt | AM1's learned SSM decay spectrum |
| 13 | horizon H, discount γ, harm-forecast decay | 100, 0.99, 0.9 | debt | γ from body time constants; H by held-out fit |
| 14 | on-policy bid and comfort rate smoothing | 0.01 | debt | her own habit model π_h (AM1 §2.8) |
| 15 | act cost, band, leak (her body) | AM5's | innate | AM5's debt (c): leak per body |
| — | world prior, partner policies, 8 worlds, bins, heuristic k grid | — | test parameters | allowed, listed |

**Count:**
- **Rules: 3.** The argmin of J under Thompson samples; the rollout convention (first step act-specific, then her on-policy rates in the mode the act leaves her in); the investment reference.
- **Forms: 6.** Rows 1–5, plus the satiable hinge she already has.
- **Own hand-set values: ≈ 17.** Rows 6–14, with priors counted separately.
- **Failed checks: 8 (F1–F8),** plus clamp B4b.

---

## 9. Design stance (sixth decision)

The bold version is taken.
- Care is a homeostatic unit over **another's** body, read through her own (Principle 3 used for motive, not only perception). Its satiety is *his* relief.
- The bond is judged against **what else the world offers**, not against nothing. So the one acting rule can leave.

Both are learned forecasts inside AM1's one predictor and one rule. Neither is a rule about kinds of men.

**Open, plainly:**
- **Recognition of performed suffering:** F5, F6, and the information limit for a perfect actor.
- **Investment size**, without which she is too ready to leave (F1). This also touches `bond.any`, `detach` and `hostile.binds`, which stay the operator's.
- **An otherness gate on care** (F7).
- **Assertion that is actually used** (F2).

No new operator question.
