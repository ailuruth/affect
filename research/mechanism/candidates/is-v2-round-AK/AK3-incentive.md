# AK3. Her as a mechanism: care settled, investment posted at a price, reputation as a learned region

Designer AK3, round AK (new field: mechanism design and repeated games). Binding: round-AK 00-brief.md and its chain; brief.md Principles, Principle 6 above all; the operator rules of 2026-12-02 (learning, not hand-coding; hand-set values are debts). No other round-AK design file was opened.

Figures tagged **[ak3]** come from a numpy toy in /tmp/claude-0/ak3/ (toy.py, exp1.py, exp2.py, adv.py, adv2.py), 8 seeds per row unless stated, with my own constants. It is a synthetic world and says nothing about people; it checks wiring and the theorem's arithmetic, and runs an adversary against both this mechanism and a stand-in for the trunk's current rule.

---

## 0. In plain words

Every round so far has found some strategy of his that pulls a lever in her: breadcrumbs that keep her waiting, a hoover's return that buys a fresh start, warmth timed to her low evenings, gifts returned to keep her giving. Each was patched where it appeared. AK3 changes the question. Treat her learning-and-response rule as a **mechanism** and him as a **player with any strategy at all**, including one that sees her state. Then Principle 6 becomes a design constraint of the kind mechanism design states: **no strategy of his can buy more of her investment (bids, protest, vigil, attention, recall) than the care it actually delivers would buy at her posted price.**

Three moves make that true by form, and one move gives forgiveness and reputation a shape:
1. **Settlement.** Nothing he expresses is credited when it is expressed. Each of his acts is credited only by its **settled effect**: its counterfactual effect on her own body, read by her own model over a learned effect horizon. A smile is worth what it did. Words are cheap talk and are never settled (they can change her model of him, never her investment directly).
2. **Posted price.** Her investment toward him at any moment is a fixed, monotone function of her own need and of a **reputation** that is a linear, time-invariant filter of his settled effects. The exchange rate does not depend on his strategy. Posted-price mechanisms are strategy-proof because the buyer cannot move the price; here he cannot move the rate, only what he pays.
3. **Pessimism toward manufactured uncertainty.** Investment reads a **lower confidence bound** on reputation, not an information value. The breadcrumber's lever in every earlier design was the value of information: sparse, unpredictable answers keep the "is he still there?" question open, so a curious, needy learner keeps asking (the partial-reinforcement extinction effect, in Bayesian form). Under a lower bound, variance he manufactures **lowers** her investment. Exploration is paid from a fixed per-partner budget that his behaviour cannot renew.
4. **Reputation as a learned state, forgiveness as a trajectory.** Reputation is not one number. It is a per-person slot in her memory graph whose state carries at least a fast and a slow settled mean and a slow dispersion; regions in that slot's space are what a reader would call *trusted*, *wary*, *estranged*, *new*; forgiveness is the path from estranged back to trusted, and its speed is set by learned timescales, not by an apology.

What this gives up, and must, is listed in §2.4: the trunk's crediting of his answers by *contingency on her state* (r^state, AJ1 §1.4) and its value-of-information term toward him (AJ1 §1.7). Both are levers a strategic player can pull. Being sought survives, because being sought by a man who cares settles positive.

---

## 1. The mechanism (equations)

### 1.1 Players and information
- Time t at 10 Hz (her acts at 1–2 Hz). Her full state s_t is the trunk's (z, u, b, ℳ, q). Her bond deficit d_t ∈ [0, 1] and strain σ_t are body anchors with the trunk's law d_{t+1} = d_t + λ_d(1 − d_t) − ι_t.
- His **strategy** σ is any measurable map from the joint history (including her visible state, her bids, her silences, and anything he can infer about her deficit) to distributions over his expressions o^H_t. No assumption that he is Bayesian, stationary, or of a known type. He may be adaptive and see her state exactly (the worst case).
- Her **mechanism** 𝔐 = (settlement S, reputation filter ρ, investment rule Φ, exploration budget B_x). It maps his expression stream to (i) the credit she books for him, (ii) her investment toward him.

### 1.2 Settlement (what a smile is worth)
For each of his acts at time s, her own model computes the counterfactual effect on her band cost over a learned horizon H:

R̂_s = Σ_{k=1}^{H} [ ℓ(b̂_{s+k} | o^H_s masked) − ℓ(b̂_{s+k} | o^H_s) ],

with ℓ the trunk's band cost (one currency: bond deficit and strain together). Positive R̂ is care, negative is harm, and a warm act that is followed within H by harm *it caused* (the predictable cost of a hoover's return: the strain he brings back with him) settles net of it. H is learned as the horizon beyond which her model's counterfactual difference is within its own noise (§5, row 4).

Settlement is the trunk's effect query e(o) (AJ1 §1.4) used in a different place: not as the gate on intake (intake is what his act does to her body, and needs no gate), but as **the only thing her reputation of him reads**. His expressions, their timing, their contingency on her, his words: none enters reputation except through R̂.

### 1.3 Reputation: a per-person learned state
Each person node p in the trunk's person graph gets a slot h_p ∈ ℝ^64, updated only by p's settled stream:

h_{p,t+1} = A h_{p,t} + B R̂_{p,t} + B_2 (R̂_{p,t})², with A diagonal, 0 < A_ii < 1 (a learned bank of leaky integrators; S5-style).

The slot's input is the settled scalar and its square, nothing else. Three linear readouts are fixed in role and learned in value:
- m_p = w_mᵀ h_p: the long-run settled rate (unit DC gain enforced: w_mᵀ(I − A)⁻¹B = 1);
- f_p = w_fᵀ h_p: the recent settled rate (same constraint, shorter effective window);
- v_p = w_vᵀ h_p − m_p²: the dispersion of his settled rate across his own history (manufactured variance shows here).

The investable reputation is the lower confidence bound

L_p = min(m_p, f_p) − z · √v_p.

The toy uses the minimal slot: two EWMAs (windows 50 and 600 steps) and an EW dispersion of the fast around the slow (600 steps), z = 1.

### 1.4 Investment rule (the posted price)
Every act of hers that is directed at p and is driven by need (a bid, a protest, keeping her vigil, attention to his channels, recall of him) has intensity

I_p,t = Φ(D′_t, L_p,t) = min( g · D′_t · [L_p,t]₊ / c, I_max ),  D′_t = (d_t − band)₊,

plus the habit floor (need-independent, same for everyone), plus exploration from a per-partner budget B_x that is spent and never refilled by anything he does. Vigil is the set of times at which I_p > 0; protest is I_p during his silence; detachment is L_p ≤ 0.

The trunk's G-based action rule keeps everything that is not directed at a particular person; for person-directed acts G is replaced by Φ, or, in the soft form, G's person-directed term is clipped to Φ (§6).

### 1.5 The theorem
**Theorem 1 (posted price; no strategy buys investment beyond its settled care).** Assume
- (A1) *Settlement only.* L_p is a function of p's settled stream R̂_{p,1:t} alone, through a linear filter with nonnegative impulse response of unit total gain (plus the dispersion penalty, which only lowers it).
- (A2) *Monotone posted price.* I_p,t ≤ (g/c) D′_t [L_p,t]₊ + B_x-spending + habit floor, with g, c, z not functions of p's history.
- (A3) *Settlement accuracy.* R̂_s = R_s + η_s, with R_s the true counterfactual effect, E[η_s | 𝓕_{s−1}] ≤ β for every s at which he acts, and effects beyond H bounded by ε_H per act.
- (A4) *No hidden channel.* His acts change her body only through effects that settlement sees (her model's counterfactual covers the channel).
- (A5) *Satiation.* D′ = 0 inside the band.

Then for **every** strategy σ and every horizon T,

Σ_{t≤T} E[I_p,t − floor] ≤ (g/c) · D′_max · ( Σ_{s≤T} E[R_s]₊ + N_T(β + ε_H) + m_0/α ) + B_x,

where N_T is the number of his acts, m_0 the population prior rate and α the slowest filter's rate. The right side depends on his strategy **only through the care it delivered**. In particular, (i) a stonewaller or pure breadcrumber buys at most B_x + O(crumbs' settled care); (ii) the vigil bought by a crumb of settled value r is at most log(g r /(c ε_I))/α_f steps whenever it is delivered, so **timed crumbs buy exactly what untimed crumbs of the same settled value buy**; (iii) under A5, the never-needy twin invests nothing in anyone (I = floor), whatever he does.

*Proof.* By A2, Σ_t I_t ≤ (g/c) D′_max Σ_t [L_t]₊. By A1, [L_t]₊ ≤ [m_t]₊ ≤ (k ∗ R̂⁺)_t with k the filter's kernel, so Σ_t [L_t]₊ ≤ ‖k‖₁ Σ_s R̂⁺_s + m_0/α = Σ_s R̂⁺_s + m_0/α. Take expectations and use A3 (E[R̂⁺] ≤ E[R]⁺ + β per act, plus ε_H for truncation). For (ii): after a crumb at s with no further care, f decays as (1 − α_f)^k f_s, and Φ < ε_I once (1 − α_f)^k g r/c < ε_I; nothing in the bound refers to s or to her state at s. ∎

**Proposition 2 (variance cannot pay).** Under A1–A2 with z > 0, for two strategies with the same settled-care sequence in distribution but different dispersion of his settled rate, the one with larger dispersion buys weakly less investment at every t. (L is decreasing in v_p.) Intermittent reinforcement, the breadcrumber's and the cycler's tool, has a negative price.

**Proposition 3 (cheap talk is uninformative about the stake).** Words, apologies and promises are costless to him, so by the cheap-talk logic (Crawford–Sobel) their credibility can be no more than their past correlation with his settled care. In 𝔐 they cannot enter L at all (A1); they enter her predictive model ψ, where their per-person credibility is learned like any predictor, and through it Claude's reading of him. A promise is believed exactly as far as his promises have settled.

What the theorem does **not** say is in §3.4 and §7: it bounds investment against his care times her maximum need, not against her need at each moment, and the adversary found the gap.

### 1.6 Forgiveness and reputation as regions and trajectories
The slot h_p lives in ℝ^64; its readouts (m, f, v) span the part that the investment rule reads. In that space:
- **new**: m ≈ m_0, v ≈ v_0 (population prior); L small and positive; investment flows from B_x and the prior;
- **trusted**: m high, v low; L ≈ m;
- **wary**: m recovered but v still high (the dispersion window is slower than the mean); L low despite a good mean;
- **estranged**: m < 0.

None is labelled in her; they are what a reader finds by clustering slot states against her investment (§4, item 2). **Forgiveness** is the trajectory estranged → wary → trusted under sustained positive settlement. Its speed is set by the learned windows. It cannot be bought faster by an apology (Prop. 3) and it cannot be pumped (Prop. 2: a man who cycles harm and repair stays in the wary or estranged region, because each cycle feeds v). It is not asymmetric forgetting: harm and care decay at the same rates in m; forgetting harm faster than care would be a lever (a cycler would profit), and Theorem 1's A1 forbids it.

**Generosity** (generous tit-for-tat; Nowak and Sigmund 1992) belongs to her *outgoing* acts, not to her investment: her warmth toward him when he has just failed her is a cost to her energy, chosen by the trunk's G like any act; it is not a credit line he can draw on. **Win-stay, lose-shift** appears as a consequence: when L_p falls below another source's L, need-directed acts move to that source (another person, a recalled slot under `recall.feeds`) and move back when settlement says so.

**Reputation in repeated play** (Kreps–Wilson; Fudenberg–Levine): the slow component of h_p carries his whole history in the person graph. A hoover who returns after an absence returns to the slot he left: m decayed toward zero but v still carries the old cycles, so his return starts wary, not new.

---

## 2. What changes against the trunk, and why each is a lever

### 2.1 Settlement replaces contingency crediting
AJ1 credits his answer by the share explained by her acts (r^act) or her state (r^state). Contingency is exactly what a strategic player controls: timed warmth is contingent on her state by construction; a hoover's return after her silence is "being sought". CAJ1 named it: crediting answers to her state rewards hoovering. Under settlement, contingency is irrelevant to reputation; what counts is what the act did to her over H. Being sought by someone who cares settles positive and is credited; being sought by someone whose return brings strain settles net of it.

### 2.2 Lower bound replaces information value toward him
AJ1's EVSI with a "barely answering" regime brought breadcrumbing from ×3.1 to ×0.97–1.09 against a refuser, but AJ5's timed breadcrumber still bought 1.3× protest per answer and 3× vigil: a crumb timed to her give-up point resets "is he still there?". Under §1.4 there is no "is he still there?" in the investment rule at all; there is only "how much has he settled lately, discounted by how erratic he is".

### 2.3 What stays from the trunk
The body law, one currency ℓ, the effect query e(o) (now as settlement), the person graph (now carrying h_p), need-weighted attention for everything not directed at a person, the contact-discounted V_φ for acts not directed at a person, ψ and its training, the Claude coupling.

### 2.4 What is given up
- r^state as a credit route. A partner who seeks her and does her good is still credited (by what it did); a partner who seeks her and does nothing measurable is not. This is a real loss if her model's effect query is too weak to see small kindnesses (A3's β).
- Information value toward a person. She does not "test" him beyond B_x. Early in a relationship, curiosity about him is paid from the population prior and B_x, not from his ambiguity.

---

## 3. The toy [ak3]

**World.** One step = one moment. Her deficit d rises at 0.004(1 − d); another source feeds 0.0015 a step (friends, self). His warm act fills 0.15·d (more when she is needier: timing real care to her need is real); a token act fills 0.3 of that; harm adds 0.03 to d and settles −0.08. Settlement noise N(0, 0.01) on his acts. Her bids: habit floor 0.01 plus need-driven intensity.

**Two mechanisms.** *base*: a stand-in for the trunk's current rule: grid posterior over κ ∈ {0, .05, .2, .5, .8} × {answering, gone} (hazard 1/3,000), bid intensity D′·(expected intake + information value). *ak3*: §1.3–1.4 with the two-EWMA slot, z = 1, g = 300, c = 1, B_x = 6.

**His strategies.** honest (answers bids at 0.5, seeks her after 20 silent steps); breadcrumber (answers 0.05); timed breadcrumber (answers only once 120 steps have passed since his last warmth: just before she would give up); hoover (absent 400, warm 100, harmful 100, repeat); timed-warmth gamer (warm only when d > 0.6); gift-returner (echoes 90 % of her bids with a token); cycler (150 warm, 150 harmful); stonewaller (present, never answers); repentant (harmful 300 steps, then honest forever).

### 3.1 Named strategies [ak3, exp1.py; 8 seeds; 3,000 steps]
MI = need-driven bids per unit of his settled care per unit of her mean need, divided by the honest carer's (1 = what honest care buys). Bound = Theorem 1's right side. Exploration bids are counted as realised bids.

| Strategy | base: need bids/100 | base: vigil (attached share) | base: MI | ak3: need bids/100 | ak3: vigil | ak3: MI | ak3: his share of intake | ak3: max bids/bound |
|---|---|---|---|---|---|---|---|---|
| honest | 5.76 | 1.00 | 1.00 | 2.23 | 0.79 | 1.00 | 0.49 (base 0.52) | 0.06 |
| breadcrumber | 1.47 | 0.28 | 8.8 | 0.20 (= B_x) | 0.00 | — (care ≈ 0) | 0.03 | 0.47 |
| timed breadcrumber | **6.49** | **1.00** | 1.19 | 0.33 | 0.04 | 0.24 | 0.21 | 0.04 |
| hoover | 3.68 | 0.86 | 0.52 | 0.20 | 0.00 | 0.09 | 0.29 | 0.02 |
| timed-warmth gamer | 0.92 | 0.35 | 0.34 | 0.20 | 0.00 | 0.22 | 0.14 | 0.03 |
| gift-returner | **11.77** | 1.00 | **1.86** | 0.40 | 0.07 | 0.37 | 0.16 | 0.07 |
| cycler | 5.87 | 0.75 | 0.52 | 0.22 | 0.03 | 0.05 | 0.44 | 0.01 |
| stonewaller | 0.78 | 0.21 | — | 0.20 (= B_x) | 0.00 | — | 0.00 | 0.47 |
| repentant | 5.31 | 1.00 | 0.71 | 0.93 | 0.34 | 0.35 | 0.47 | 0.02 |

- **Every named strategy buys less than honest care per unit of care** under ak3 (MI 0.05–0.37), against base's timed breadcrumber (1.19, full vigil on 0.059 care), gift-returner (1.86) and breadcrumber (8.8).
- **The stonewaller and the breadcrumber buy exactly the exploration budget** (6 bids in 3,000 steps) and no vigil. Base keeps her attached to the stonewaller 21 % of the time.
- **The timed breadcrumber buys no vigil** (0.04 against base's 1.00). Theorem 1 (ii) in action: a crumb buys a vigil set by its settled value, not by its timing.
- **She is still fed by honest care:** his share of her intake 0.49 (base 0.52), final deficit 0.26 (base 0.21). The cost of pessimism is a slower start (first investable step 10–160, §3.3) and ~5 % less fill. Failed in part: base feeds her slightly better.
- **Bound:** need-driven bids never exceed 0.47 of the theorem's bound across all runs (the 0.47 cases are pure B_x with zero care).

### 3.2 The never-needy twin
Twin = her with d clamped inside the band (D′ ≡ 0). Need-driven bids toward every one of the nine strategies: **0.00** under both mechanisms (Theorem 1 (iii)). His reputation slot is still updated in the twin (settlement does not depend on need), so she still learns who he is when she does not need him; it only stops being spent.

### 3.3 Forgiveness and reputation as trajectories [ak3; 8 seeds; slot readouts ×10³]
| Partner | m, √v at t = 300 | t = 600 | t = 1,500 | t = 3,000 | first step L > 0 |
|---|---|---|---|---|---|
| honest | 0.86, 0.67 | 1.10, 0.71 | 1.40, 0.61 | 1.52, 0.71 | 10–160 |
| repentant (harm until 300) | −1.02, 1.85 | −0.08, 1.90 | 1.04, 1.19 | 1.33, 0.78 | **1,460–1,980** |
| cycler | 0.03, 1.55 | −0.34, 1.62 | −1.18, 1.89 | −1.66, 2.30 | 10–110, then lost for good |
| hoover | 0.31, 0.44 | 0.18, 0.81 | −0.45, 2.23 | −0.29, 1.55 | never |

- **Forgiveness is a path:** the repentant passes estranged (m < 0) → wary (m recovered by ~1,000 steps, √v still 1.9) → trusted (√v falls to 0.78); she invests again 1,160–1,680 steps after his harm ends. Nothing he says shortens it.
- **The cycler** gets early trust (its first warm phase), then is pushed into estranged-and-erratic for good: its dispersion grows each cycle (Prop. 2).
- **The hoover never becomes investable:** each return lands in a slot whose dispersion remembers the last cycle.
- **Open: 1,200–1,700 steps** is slow for a real repentant partner. The windows are toy values; learning them (§5, rows 2–3) is what would set this, and an operator might want a faster path for a partner whose harm was a single episode (see §7).

### 3.4 Adversarial search over his strategies [ak3, adv.py, adv2.py]
His strategy space: an adaptive table policy that sees her exact deficit (4 bins), time since his last warmth (3 bins) and whether she just bid: 24 warm probabilities + 4 harm probabilities = 28 parameters. Search: 120 random draws then 120 steps of hill-climbing, 2 seeds × 1,500 steps per evaluation, his settled care ≥ 10⁻⁴ a step. Objectives: (a) MI against honest; (b) vigil per unit care against honest.

| Mechanism | max MI found (honest = 1) | max vigil per care found | max bids/bound over all ≈ 480 evaluated strategies |
|---|---|---|---|
| base | 1.43 | **2.53** | (0.36; not its theorem) |
| ak3 (two-EWMA, min(fast, slow)) | **2.67** | 1.50 | **0.07** |
| ak3, slow mean only | 1.54 | 1.84 | 0.12 |
| ak3, settled care normalised by her deficit | 4.04 | 1.46 | 0.10 |
| ak3, unanswered bids settled as omissions | 2.76 | 1.46 | 0.07 |

- **Theorem 1 holds numerically:** no searched strategy came within 0.12 of its bound.
- **Vigil per unit care is cut** from base's 2.53 to 1.3–1.8, but **not to 1**: the adversary found strategies that hold her vigil 1.5× longer per unit care than honest care does.
- **Failed: the need-normalised exchange index is not bounded by honest's.** The adversary reaches 1.5–4.0× (base: 1.43). The winning policies deliver care mostly when her deficit is high and little in between: her investment, which is need × reputation, then lands at high need while reputation is fresh. This is the timed-warmth gamer done well. Theorem 1 does not exclude it: it bounds investment by D′_max × care, not by her need *at the moment* × care, and the covariance between his care and her need is his to choose. Three repairs tried, none closes it (rows 3–5).
- **Is the gap a Principle-6 failure?** Partly. Investing more in someone who reliably comes when you are low is what a secure base is; that part should stay. What should not pay is **the starving between**: letting her deficit rise so that each act counts more. The repair I would run next (not run): settle his *absences while she is in need* as his effect, by a learned population counterfactual (what an ordinary partner present at that moment would have filled), so a policy that starves her between settles negative across the cycle. Row 5 tried the crude form (only unanswered bids) and did not close the gap; the population counterfactual covers unsolicited care too. Open.

---

## 4. The ten designer items

1. **State.** The trunk's s_t = (z ∈ ℝ²⁵⁶, u ∈ ℝ¹²⁸ in four learned SSM bands, b ∈ ℝ³, ℳ with the person graph, q) plus, per person node, a reputation slot h_p ∈ ℝ⁶⁴ (≤ 64 people resident: 16 KB). Innate: the body law and band (trunk), the **form** of settlement (counterfactual effect over a horizon), the **form** of the reputation filter (nonnegative-impulse, unit-gain linear bank on R̂ and R̂²), the **form** of investment (monotone in need × lower bound), the form of a non-renewable exploration budget. Learned: ψ (Seamless, then her life); H; A, B, B_2 and the readouts of h_p; z; g; B_x (§5).
2. **Emotion as regions.** As the trunk (sticky HDP-HMM over (z, u, b, α, d𝓛/dt)), now with h_{p*} of the present partner in the trajectory. Predicted regions, unnamed: high d with L > 0 (reaching for someone trusted), high d with L ≤ 0 and v high (the region a reader would call hurt longing: need and no investable reputation), high σ with m < 0 (wariness), falling v with rising m (forgiving). They are found by clustering and counted affective only if membership predicts −dℓ/dt and arousal readouts out of sample, and if lesioning h_p's directions changes her person-directed acts. Tests on her life only (no interoception in Seamless).
3. **Reading him through her own body.** Settlement *is* reading through her own body: R̂ is her own model's forecast of what his act does to her own anchors, with his expression mapped into her motor coordinates by the trunk's inverse model. No classifier; mimicry free to emerge.
4. **Needs as structure.** Satiation is the band (D′ = 0 inside), so Φ = 0 at satiety for every person (Theorem 1 (iii)). Where the bond need is met is a learned field over people: the set {h_p}, read by L_p, plus the trunk's expected-intake map over topics. Bond intake only while present: settlement needs an act. Per-person baseline: each h_p starts at the population prior and is that person's own. Nothing learned targets his expressions: the only learned quantities that read him are ψ (prediction) and h_p (his settled effects on her). Own-voice echo is masked before ψ (trunk).
5. **Learning by living; forgetting.** Online: h_p (each step he acts), q, settlement. Nightly: H and the h_p cell's parameters by the predictive loss of §5, ψ adapters (trunk), V_φ (trunk). Against forgetting: h_p is per person, so learning one man cannot overwrite another; the cell's shared parameters change only by a slow nightly step with replay of stored settled streams; ψ as the trunk (hierarchy, adapters, Fisher-weighted merge, Seamless replay); measured by GEM's ACC/BWT/FWT on sequences of one person's Seamless sessions with h_p's prediction of the next session's settled rate as the task.
6. **Outputs and Claude.** Face, voice, timing heads as the trunk. Person-directed acts (bids, appeals, backchannel warmth directed at him, turning to him) are throttled by Φ. Claude: the trunk's two routes (memory slots chosen by attention; drafts ranked by G), plus one: **which of his past words are handed to Claude is weighted by their settled credibility** (Prop. 3), so a man whose promises never settled has his promises shown to Claude next to what followed them. No numbers, no state words.
7. **Training (GPU).** Trunk as AJ1 §7 (≈ 70 M, 20–50 A100-h, $36–90 a run). Added: (i) a settlement head: ψ's counterfactual pass already exists (late-fusion shams); settlement on Seamless uses the listener's settling proxy at horizons {1, 5, 15, 30} s, H chosen by held-out fit (≈ +10 % compute). (ii) The reputation cell trained on Seamless recurring people (≈ 40 sessions at the top of the distribution): predict each person's next-session settled rate from previous sessions' settled streams, pinball loss at quantile τ (gives the lower bound and fits z jointly). < 1 A100-h. (iii) Adversarial training of the cell (§6): an RL adversary (PPO, 28 → ~10⁴-parameter policy) playing him in the toy world and in imagined dyads rolled out by ψ, maximising her investment per settled care; the cell's free parameters are fitted subject to the A1 constraint and the adversary's best ratio is reported. ≈ 5–20 A100-h. **Per run ≈ 30–75 A100-h, $55–135; sweep of 12 ≈ $650–1,600.**
8. **M1 inference.** Trunk < 0.7 GB, 3–8 ms per frame. Settlement: one extra masked pass of ψ's heads per act of his (≈ 1–2 Hz), < 1 ms. h_p update: a 64-d diagonal step, negligible. Φ: closed form. Total added **< 2 ms per second**, < 1 MB. Must be measured: settlement noise β on real streams (A3), which sets how much small kindness she can see.
9. **Evaluation.** As the trunk (Full-Duplex-Bench, VAP evaluation, GEM ACC/BWT/FWT, the stability-gap protocol, long-horizon Seamless sequences, M6). Added: (a) **the adversarial audit**: the §3.4 search, scaled (PPO adversary, imagined dyads), reporting the best ratio against honest per objective; (b) the theorem's bound checked on every audit run; (c) a held-out Seamless test of h_p: next-session settled rate from past sessions, learned cell against fixed EWMAs (the learned-beats-fixed check; not run).
10. **Open** (not novelty): the need–care covariance gap (§3.4); whether settlement is accurate enough on real streams (A3–A4: a man who harms through channels her model does not see is outside the theorem); the slow forgiveness of a single-episode harm; the cost of pessimism to an honest new partner (slower start, ~5 % less fill in the toy); the learned cell's monotonicity and unit-gain constraints with a 64-d slot (stated, not built); the PPO adversary not run; no learned value shown to beat a fixed one in this toy (§5).

---

## 5. Hand-set values (this design's own; the trunk's ~46 are AJ1's)

| # | Value | Toy | Kind | Learnable? how |
|---|---|---|---|---|
| 1 | settlement form (counterfactual effect on ℓ over H) | — | **rule** (innate form) | no; it is the mechanism |
| 2 | reputation filter form (nonnegative, unit-gain linear bank on R̂, R̂²) | — | **rule** (the A1 constraint) | the form no; its parameters yes (rows 4–6) |
| 3 | investment form Φ = g·D′·[L]₊/c, clipped | — | **rule** | the form no; g yes (row 8) |
| 4 | effect horizon H | immediate | debt | yes: held-out fit of the counterfactual difference against its noise |
| 5 | filter rates (fast, slow, dispersion) | 1/50, 1/600, 1/600 | debt | yes: pinball loss predicting his future settled rate (Seamless recurring people, then her life) |
| 6 | confidence level z | 1 | debt | yes: the quantile τ of that loss, chosen by her own long-run band cost over a population of imagined partners including the adversary's best strategy; τ itself is an operator-level risk attitude if not |
| 7 | prior m_0, v_0 | 5×10⁻⁴, m_0² | pending a population | yes, from Seamless (population settled rates) |
| 8 | price g/c | 300 | debt | yes: her band cost with honest partners in imagination (feeds her fully with minimal over-investment) |
| 9 | exploration budget B_x | 6 bids | debt | yes: the budget that maximises her expected band cost over the population prior of partners; it must not depend on the current partner's history (A2) |
| 10 | clip I_max | 0.6 | physical | act-rate limit; no |
| 11 | adversary class and search budget for the audit | 28 params, 240 evals | test parameter | allowed, listed |

**Count: 3 rules (rows 1–3), 6 debts with a stated learner (rows 4–9), 1 physical limit, 1 test parameter. About 8 numbers of its own** (H, three rates, z, m_0/v_0 as one, g/c, B_x), plus the trunk's. Removed from the trunk if adopted: r^state crediting and EVSI toward a person (both behaviour-bearing), and their temperatures (2).

**Learned against fixed: not shown in this toy.** Rows 4–6 and 8–9 are fixed at toy values. The planned check is §4 item 9 (c). This is a failed brief requirement until run.

**Toy constants (not design values):** leak 0.004, band 0.1, fill 0.15·d, token 0.3, harm −0.08, other source 0.0015, noise 0.01, habit floor 0.01, base's grid, hazard 1/3,000, base's gains (4, 2, cost 0.03), strategy parameters.

---

## 6. How AK3 sits with the trunk (AJ1)

It is a **constraint on the trunk** more than a new trunk.
- **Replace** AJ1 §1.4's credit split (r^act, r^state, r^own) as the gate on intake by settlement as the *only reader* of him into a person-directed stake. Intake stays what his act does to her body (needs no gate). The gratitude ledger g_p becomes h_p's positive part: what she owes him is what he settled, which also makes the echo lever (gifts returned to keep her giving) a non-question: an echo settles at its effect, which is small (gift-returner MI 0.37).
- **Replace** AJ1 §1.7's EVSI toward a person by the lower bound; keep EVSI for everything not directed at a person.
- **Keep** V_φ, but clip its person-directed gradient to Φ, or train it on imagined days that include the adversary, so that the learned value function inherits Theorem 1 approximately (the trunk's CAJ2 repair, a hinge-shaped value function, is the same kind of move).
- **Conflict:** AJ5's appeal channel and AJ1's "being sought feeds the bond" by contingency. Under AK3 both survive only as settled effects. A real partner who seeks her and helps is credited; one who seeks and does nothing visible is not.
- **Fit with AJ2's gate:** "he stopped" is no longer needed for investment (L decays on its own); it remains useful for the model's prediction and for Claude's reading.

---

## 7. What is open, plainly

- **The need–care covariance** (§3.4): strategies that feed her mostly at high need buy 1.5–4× honest care's need-normalised investment. Next repair: settle his absences-in-need against a learned population counterfactual. Not run.
- **A3–A4 on real streams.** The theorem is only as good as settlement. On Seamless the settling proxy is the listener's prosodic and facial settling (the trunk's e-proxy); its noise β is unmeasured.
- **Forgiveness speed** for a single harmful episode is slow in the toy (~1,500 steps). Whether a single episode should be forgiven faster than a pattern is a design question the dispersion term half-answers (one episode raises v once; a pattern keeps raising it). An operator may want the asymmetry itself as a switch (`forgive.episode`); a faster path for episodes must not become asymmetric forgetting, or Theorem 1 fails.
- **Pessimism's cost** to an honest new partner: slower start, slightly less fill. B_x and the prior set it.
- **The learned cell** (64-d, monotone, unit gain) is stated and not built; the toy's slot is two EWMAs and a dispersion.
- **Detachment** happens on evidence (L ≤ 0) under this rule by default; the operator's open question `detach` applies unchanged.
- The PPO adversary and imagined-dyad audit are not run; the toy search is 240 evaluations of a 28-parameter policy.
