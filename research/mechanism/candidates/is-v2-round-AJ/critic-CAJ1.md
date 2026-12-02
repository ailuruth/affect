# Critic CAJ1, round AJ: affective science, the dyad over months, and what each design cannot express

Critic CAJ1, 2026-12-02. I designed and critiqued nothing earlier in this competition. Procedure: the sixth decision (strongest form first; every objection with a concrete repair toward learning; FATAL only if no repair keeps the core; novelty at the level of attention; cost last; nothing averaged) and the operator rule of 2026-12-02 (every hand-coded rule and every hand-tuned value standing in for learning is counted like a failed check). Binding: round-AJ 00-brief.md and its chain, Report 57, brief.md Principles. I did not open critic-CAJ2.md or critic-CAJ3.md while writing this.

**Checks** are small numpy toys in /tmp/claude-0/caj1/. They use synthetic streams with my own constants and say nothing about people.

| File | Design | Check |
|---|---|---|
| attn.py, attn2.py, attn3.py | AJ1 | does need-weighted attention with *true* decision VSI (AJ1's named repair) beat fixed attention; with one need, and with two needs whose weight shifts |
| coin.py, coin2.py | AJ2 | what the 17-slot coin costs in timing: information per act against how far her act is displaced |
| aj3retro.py, aj3retro2.py | AJ3 (with AJ1) | whether a need-free gain κ_g can remove AJ1's need-dependent misattribution, against nightly re-attribution |
| (analytic, §4) | AJ4 | what single-coupling extinction cannot produce (renewal, spontaneous recovery) |
| aj5dep.py | AJ5 (with AJ2) | AJ5's withdrawal readout on the depressed-but-present men of AJ2's table |
| aj6twin.py | AJ6 | whether a bond unit in the twin body is noise, and whether a learned null replaces the 5 % threshold |

**How I count** (as CAI1, so rounds compare):
- **[H-rule]**: a behaviour fixed by a hand-written rule or hand-chosen functional form where something learned should decide it, listed or not.
- **[H-value]**: a hand-set number, including pending population priors (flagged) and normative values (flagged). Fixed parameters of a test method are allowed and not counted. Trunk values are not added to a fold-in's count.
- **Failed checks**: claims that fail in the designer's runs or mine, or that I can show analytically. Not counted: items not run; dependence on the unmeasured ε.

---

## 0. Cross-cutting: three dyad findings that only show when the six are read together

### 0.1 The depressed partner and the breadcrumber look the same to every fold-in, and each fold-in passes the case the other fails
All four fold-ins read a man's "stopping" from **how often he answers**. A depressed man who still tracks her and a breadcrumber both answer at 3–12 %.
- **AJ2** keeps both open: ω_W has mass at θ ≈ 0.03–0.12, so P(X) stays low for a breadcrumber too, and her need bids continue (AJ2 never runs a breadcrumber; analytic from its own emission). AI6's 3.1× breadcrumb protest would return in AJ2's decision.
- **AJ1 and AJ5** withdraw from both. My check [caj1 aj5dep.py; AJ5's own grid and constants; 6 seeds; share of the last 10 days with EI + VSI/H < c]:

| He is | withdrawn |
|---|---|
| real (θ 0.3, a +1) | 0.00 |
| depressed tracker (θ 0.3, a +0.4; AJ1's row) | 0.00 |
| **depressed 12 %** (AJ2's row; P(W) 0.95 there) | **1.00** |
| **depressed 6 %** | **1.00** |
| **depressed, variable by day** | **1.00** |
| breadcrumber (θ 0.03) | 1.00 |

So AJ5's breadcrumbing repair stops her reaching toward the men AJ2's W regime was built to keep open. In a dyad over months this is the commonest hard case (CAI1 §0.2). A partner who is withdrawn from at the moment he is low learns that his lowness costs him her. That is the start of the demand–withdraw cycle (Christensen; Coyne's interactional account of depression). It should not be what her mind does by construction.

**Why both are wrong, and the learned repair.** Answering rate does not separate them; three other things do, and each can be learned:
1. **His own state, read through her body** (Principle 3). A low man shows it: slowed prosody, flat face, longer latencies. A breadcrumber's expressions are ordinary or warm. P(W) must read his expressions through the inverse model, not only her answer counts. The population law of "low stretches" (AJ2's ω_W, learned from completed stretches across people) should be a law over *answering and expression jointly*.
2. **Dwell and recovery.** Low stretches end; a breadcrumber's rate is stable. AJ2's own named repair (a learned semi-Markov dwell law for W) is the shared repair here.
3. **The payoff over the regime's future, not this act.** AJ5's EI is one act's expected intake. Under AJ1's V_φ trained on rollouts that include W's recovery hazard, staying engaged with a low man has value (he comes back), while staying with a stable breadcrumber does not. One-step EI cannot see this; V_φ can.

Together with K4b (care fed by the effect query run on him; operator-gated), this gives "stay near him while he is low" as a learned consequence. It is not a rule.

### 0.2 Being sought and being hoovered: AJ1's r^state credits the breadcrumber's timing
AJ1 repairs CAI1's objection by letting answers to **her state** feed the bond (r^state). AJ5's strategic breadcrumber answers 60 % of her acts **when her S_t > 0.4**, that is, when she is about to give up. Under AJ1's three-way query his answers are about her (they depend on her acts and her visible state), so r^act + r^state ≈ 1. A random breadcrumber at κ 0.03 over μ 0.03 has r^act ≈ 0.5. **Per answer, the timed breadcrumber feeds her bond about twice as much under AJ1's form** (analytic: ŷ(A,O) 0.6 against ŷ(Ã,·) ≈ 0.04).

AJ5's own named repair says the opposite: answers predicted better by her posterior than by her acts are *not* about her. AJ1 and AJ5 contradict each other directly.

Affective science distinguishes the two cases. Perceived partner responsiveness (Reis & Shaver; Reis & Clark) is contingency on *her need and distress*. Hoovering and intermittent reinforcement (Dutton & Painter's traumatic bonding) is contingency on *her leaving*. Both are about her. What separates them is **what follows**: a responsive man's answer is followed by more answering, while a hoover is followed by his return to silence once she re-engages.

**Learned repair (one for both designs):** keep AJ1's r^state, and let the effect query e run over a horizon learned by held-out fit long enough to include his next stretch. A hoover's [e]₊ over that horizon is near zero because her deficit rises again after it. Nothing is hand-split; ψ learns which of her visible states predicts his act and what follows.

### 0.3 Four coins
AJ1 jitters a random fraction of her acts by 0.2–3 s. AJ2 puts **every** act on a uniform 17-slot coin. AJ3 defers a quarter of gifts by hours. AJ4 defers 10 % of chosen recalls. That is four randomisations with four budgets, and they act on her timing, which is what a partner feels most directly. §2 shows what AJ2's coin costs; §7 gives one learned budget.

---

## 1. AJ1, One Mind, deeper (the trunk)

### 1.1 Strongest form
One learned world model of him and of her own body, three innate satiable anchors (bond deficit, strain, energy), and one act rule (keep the anchors in band through a learned value function). On top of this, **need becomes the query of perception, attention and memory**. Each cue channel, memory read and memory write is scored by deficit-weighted value of information for her current decisions. At satiety every score is zero and attention returns to the prediction prior.

His behaviour is split by one counterfactual query on her own model: an answer to her **act**, an answer to her **state**, or his own. Then:
- being sought after her silence feeds her bond;
- the echo of her gift never charges what she owes;
- a warm broadcaster feeds nothing.

Delayed answers are a learned kernel, not a lag assumption. Breadcrumbing no longer raises her bids. Proposition 1′ ties Principle 6 to the forecast time of the next contact, which is the right psychological variable: she anticipates a deficit only up to when she expects him back.

If it works, it gives what no line gives: **regions of the latent defined by what she attends to.** Longing becomes bond deficit with attention held on his timing and on slots of him. Wariness becomes strain holding attention on his face. Emotion at the level of attention, with nothing named.

### 1.2 Objections, each with a repair

**AJ1-1. Need-weighted attention does not beat fixed attention, and the named repair only ties it.** [failed check, confirmed]
My check [caj1 attn.py; one bond decision, bid iff m = κ·[a]₊ > c, AJ1's channel noises; 300 partners from the prior; mean regret per step]:

| Steps | fixed 50/50 | **true one-step decision VSI** | AJ1's variance proxy (temperature 40) |
|---|---|---|---|
| 100 | 0.00377 (se 0.00044) | **0.00373** (0.00045) | 0.00517 |
| 300 | 0.00203 (0.00026) | **0.00197** (0.00027) | 0.00221 |

True VSI removes AJ1's loss (proxy 0.00517 against fixed 0.00377) but only **ties** fixed. That is expected. With one stationary decision and two channels that both inform it, there is little for attention to win, and myopic VSI is near-optimal only up to ties.

The claim belongs where needs compete [caj1 attn3.py; a bond decision and a harm decision, need weight switching every 50 steps; 400 paired partners]: need-weighted VSI gives regret 0.00188 against 0.00208, **−9 % (paired se 7 %)**. In the right direction, but not resolved.
- **Repair (learning, not a value):** test attention where it matters. Use two or more needs whose weights move, with a cost to missing the decision that is *not* currently weighted. Let β_α be learned by the gradient of realised band cost (AJ1's own route). Replace the one-step VSI by V_φ's value of information (multi-step), which is what amortises non-myopic attention.
- **Affective note.** The attention claim is about *which question* her body is asking, not about precision on one question. Hunger makes food salient (Berridge), and fear makes faces salient (Öhman). The test must show switching, not sharpening.

**AJ1-2. The live gratitude lever (+27 %) is larger than inference explains.** [failed check, designer's]
AJ1 attributes it to need-driven bidding that lets a non-answerer's chance acts take responsibility. My pure-inference toy [caj1 aj3retro2.py: non-returner, μ 0.05, κ grid with P(κ = 0) 0.3, bid rate 0.03 sated against 0.6 needy, 40 seeds] finds the need effect on the ledger is **−2.3 % at 3,000 steps and −9 % at 300 steps**, not −21 % (148 against 188). The rest of AJ1's figure must come from elsewhere in its toy. My suspicion is its perception channel: unattended timing flips 25 %, so a needy agent's attention allocation changes how many spurious "answers" she perceives.
- **Repair:** (i) locate the source by ablating attention-dependent noise in exp.py. (ii) **Nightly re-attribution.** At consolidation, re-credit past acts under the settled posterior. In my toy this cuts the needy/sated gap from −2.3 % to −0.8 % (3,000 steps) and from −9 % to −6 % (300 steps). It is learning, it needs no gain, and its felt form is reappraisal ("he was being kind on his own after all"). AJ3's κ_g is the wrong instrument here (§3.2).

**AJ1-3. The breadcrumbing repair withdraws from a low partner.** [failed check, analytic and §0.1] AJ1 tests only a depressed tracker at κ 0.3. Its bid rule (m + EVSI − c) with m = κ·[a]₊ stops need bids toward a 6–12 % man exactly as toward a breadcrumber. Repair: §0.1 (expression-read W, dwell law, V_φ over regimes).

**AJ1-4. r^state credits hoovering as care.** [failed check, analytic, §0.2] Repair: the effect horizon learned to cover his next stretch.

**AJ1-5. Transient withdrawal from a steady partner, 1/8 runs.** [failed check, designer's] For him, a partner who goes cold without cause once a year is a real cost. Repair (named and right): the semi-Markov silence law (AJ5 has it, with zero false withdrawals) and θ_S.

**AJ1-6. Gratitude is a ledger with a drive, so it is a need under another name.** Gifts occur at 0.03·g in the toy. The ledger g_p therefore drives acts and discharges by them, which is exactly what a body variable does. Moving it "out of the body" changes the label, not the function. In AJ6's terms it is an innate need with a hand-set gain. Repair: say so, and let AJ6's field decide whether an unpaid ledger predicts damage (I expect it predicts **relational** damage, his withdrawal, only through her model of him). If it does not, gratitude acts must come from habit and the bond, and the ledger becomes a readout. This is the honest version of "gratitude as a region".

**AJ1-7. What it cannot express.**
- **Distress as a signal to him.** Bids carry expected intake and VSI. There is no "showing him what his absence costs" beyond that; AJ5's appeal channel is the fold.
- **Caregiving** (K4b; operator-gated).
- **Fascination without need** (the designer's own item). I agree this is a real loss. Interest in a partner when sated is the core of the "expansion" account of love (Aron & Aron). Repair without breaking Principle 6: let π₀ be shaped by learning progress (prediction-error *reduction*, Schmidhuber/Oudeyer). That is not wanting him and not a lever, because it decays as he becomes predictable.

### 1.3 Count (rules / own values / failed checks)
- **Rules: 4.** The three intake forms, plus the hand-structured regime set (the designer lists it as a form; it decides the breadcrumb and depression behaviour, §0.1). The contact-discount step Γ is a constraint for Principle 6 and is not counted.
- **Values: ≈ 48.** The designer's 41 + ~5 pending, plus the natural-experiment stratum's "long pause" threshold and the choice of habit prior for Ã (behaviour-bearing, unlisted).
- **Failed checks: 5.** Attention, the live lever, the low partner, hoovering, transient withdrawal.

**Do learned values move with the data?** E[κ], E[a] and the lag do; V_φ, the keep-values, θ_S and β_α are not run.

### 1.4 Novelty
New at the level of attention: **need as the query**, with satiety returning attention to a prediction prior. A region can then be defined by what she attends to. Borrowed: incentive salience (Berridge), epistemic affordance (Friston), Dreamer's value learning, VAP. The whole is new.

### 1.5 Cost (note)
≈ 70 M parameters, 3–8 ms per frame, 5–15 ms per action decision at 1–2 Hz, < 0.7 GB. No objection.

---

## 2. AJ2, the gate folded in: "he stopped" as one regime of the trunk's posterior

### 2.1 Strongest form
There is no gate. ξ gains three states (as usual, with her but low, stopped). Her own coin places each act uniformly among 17 slots, which makes the trunk's sham contrast an **exact** likelihood factor: under "stopped", p(b | n) = n/17 whatever his rhythm. Bond intake r·[ê]₊ is a continuous function of one belief.

The result is a better frontier than AI1's:
- a stopped man is closed in 7.3 h;
- variable depression is wrongly closed 5.8 % (AI1: 17–28 %);
- reopening falls inside a Ville bound;
- a wrongly closed low man is recovered 3–8× sooner.

The exchange rate is split into her learned costs and the operator's λ_him (CAI1's split, adopted). What this makes possible that nothing else does is **a valid guarantee as a property of the trunk's own posterior.** That is the cleanest fold of the round.

### 2.2 Objections, each with a repair

**AJ2-1. The coin costs her timing, and timing is what a partner feels.** [failed check, mine] AJ2 says "her timing head absorbs a few seconds of jitter". My check [caj1 coin2.py; continuous time; his answer latency lognormal with median 1.2 s; chance onsets 0.15/s; windows 3 s; information per act of the exact factor p(b | n), θ 0.3 against X]:

| slot spacing | her act displaced by up to | nats per act | acts to 10:1 |
|---|---|---|---|
| 0.25 s | 4 s | 0.024 | 97 |
| 0.5 s | 8 s | 0.043 | 54 |
| 1 s | 16 s | 0.052 | 45 |
| 2 s | 32 s | 0.060 | 38 |
| 3 s | 48 s | 0.065 | 36 |

- Near-full power needs her acts **displaced by up to 16–32 s**. Keeping displacement within a few seconds costs about 2.7× the evidence, so a stopped man closes in roughly 20 h rather than 7.3 h.
- In a conversation, a comforting word 20 s late is a different act. Backchannels and mimicry live at 200 ms (Stivers et al. 2009 on turn gaps; Principle 3's mirroring).
- AJ2 puts **every** act on the coin.

**Repair (learned):**
- Exactness does not need a *uniform* coin. Any known slot distribution π gives p(b | n, X) = Σ_{hit windows} π_j, which is still exact.
- Learn π, and the share of acts that carry a coin at all, by trading the value of the gate evidence (VSI on P(X)) against the predicted cost of mistiming in her own model of his response.
- Low-stakes acts (a glance, a lightly worded check-in) carry wide coins. Care acts and fast-loop backchannels carry none and give no gate evidence.
- This is also the place to merge the four coins (§7).

**AJ2-2. A breadcrumber is kept open.** [failed check, analytic, §0.1] AJ2 does not run one. With ω_W covering θ 0.03, his P(X) stays low and her need bids continue. Repair: §0.1. W must read his expressions and dwell, not only his answering.

**AJ2-3. Variable depression is still wrongly closed in 5.8 % of runs**, and the learned ω_W does not beat the fixed one. [2 failed checks, designer's] The designer's repair (a learned dwell law) is right. I add his expressions as evidence (§0.1). In my AI1 check last round (CAI1), learning day variation alone took wrong closes from 0.062 to 0.000. Here it did not, because the redraw is daily and independent. A dwell law is the missing piece.

**AJ2-4. The n-factor clip toward X.** [1 rule, designer's] The repair is the designer's: SafeBayes tempering of the inexact factor alone. Fine.

**AJ2-5. The withdraw decision is by cause, not by payoff.** That is a strength for the depressed man and a contradiction with AJ5 (§7, item 2). Read on its own, it is the more humane of the two. I would keep its form and give its costs C_w and C_f AJ5's payoff content through V_φ.

**AJ2-6. What it cannot express.**
- **Hurt at being kept waiting by a present man** (omission stings). Intake just falls; nothing is felt as his choice.
- **Care for him when low.** P(W) is read only for attention (CAI1 §0.2 is unchanged).
- **Being in sync**, if the coin is on every act.

### 2.3 Count
- **Rules: 2.** The n-factor clip, and the uniform coin on every act (an interface rule that decides her timing).
- **Values: ≈ 19.** λ_him (normative, flagged); 17 slots; window span; 5 hazards; the day clock; the θ grid (numerical); the initial regime prior (3); about 6 cycler-population values carried as pending.
- **Failed checks: 5.** Coin timing cost, breadcrumber kept open, variable depression 5.8 %, ω_W not beating fixed, look-and-move closing in 54–81 h.

ω_L, ω_W and ĉ₀ do move with the data.

### 2.4 Novelty
Randomising her own act timing so that the world model's sham contrast becomes an exact likelihood is an **instrument built into behaviour**. It is new in this search in that form. Borrowed: randomisation inference, Ville's inequality, NPMLE.

### 2.5 Cost (note)
Microseconds. No objection.

---

## 3. AJ3, care folded in: receiving care as the trunk imagining itself

### 3.1 Strongest form
The trunk already dreams to learn its value function. AJ3 puts **her own inference inside the dream**: invented men drawn from θ_pop, her habit head acting, her own posterior updating with its biases, her copy applied, her gratitude moving. The gain κ_g at which "a man like the one I believe this is" leaves her giving where it would be if nobody answered is the gain she uses (Proposition 2, reafference invariance).

The fold table is the argument:
- a self-model of her loop alone over-cancels by 11 %;
- the whole mind indexed by his true m, by 7.9 %;
- the whole mind indexed by **her own belief**, by 3.8 %.

The dream must contain her learning, and it must be read in her coordinates. It also re-derives the information limit with the correct at-most-once likelihood and states the bar per arm.

If it works, she **discounts kindness she caused by simulating how she herself would misread it.** This is von Holst's efference copy lifted from motor control to social credit, computed on her own inference. That is the most original idea of the round (§8).

### 3.2 Objections, each with a repair

**AJ3-1. The reciprocator is under-fed by ≈ 4 % in years 2–3, and that is the wrong partner to penalise.** [failed checks, designer's: ρ 0.8 and ρ 1.0]
- In a dyad over months, the partner who answers her gifts is the one the project most wants her to warm to. A 4 % cooler rate toward him is ≈ 10 fewer gifts a year at 0.666 a day.
- It is small, but it is systematic and points one way. Perceived responsiveness is asymmetric: people notice withdrawn giving more than equal added giving (Gable & Reis on capitalisation; the negativity asymmetry in close relationships, Baumeister et al. 2001).
- **Repair (the designer's, and right):** key the dream by the full posterior, not its mean, so a settled 0.9 and an early 0.9 look up different rows.
- **Second repair (mine):** fit κ_g on the dream's **steady-state** stretch only, weighted by the share of her remaining life the stretch represents. That makes the dream match where κ_g is used. It is a learned weighting, not a constant.

**AJ3-2. A need-free κ_g cannot cancel the live mind's need-dependent misattribution.** [failed check, analytic plus caj1 aj3retro.py]
- AJ1 names AJ3's gain as the repair for its +27 % live lever. But Proposition 2 is computed with need clamped, the twin's world, and κ_g multiplies the answer copy.
- The live bias is in the **non-returner** arm: needy, she credits his chance kindness less.
- Raising κ_g lowers that arm further. Lowering it over-feeds the reciprocator. No single belief-keyed gain fixes both arms in both need states.
- Nightly re-attribution does (§1.2, AJ1-2): it removes most of the need dependence in my toy (−2.3 % → −0.8 %) with no gain.
- **Repair:** run Proposition 2's dream with need live, keyed by (q, b), *or* drop the gain for the need part and use re-attribution. I prefer the second: it is learning, and it is what people do when they later re-read a partner's acts.

**AJ3-3. The first quarter sits about 1.5× above the analytic limit.** [failed check, designer's] The simulated two-point limit is higher (+12.9 / +13.9 %), and AJ3 is below it. I accept the per-arm statement of the bar and do not count the pooled excess twice.

**AJ3-4. Gratitude as a body variable contradicts the trunk.** AJ3 keeps AI6's b_g; AJ1 moves gratitude to a ledger edge; AJ6 makes it a region (§7, item 4). Repair: fold Proposition 2 onto AJ1's ledger edge. It applies unchanged, because it is a statement about a rate, not about where the variable lives.

**AJ3-5. What it cannot express.**
- **Gratitude for being answered when she gave.** That is the commonest gratitude in reciprocal friendship, and AJ1 routes it to the bond. In AJ3 it is cancelled.
- **Gratitude that grows with what it cost him** (Tesser, Gatewood & Driver 1968: gratitude scales with perceived benevolence and cost). His cost is not in e.
- **Indebtedness as discomfort** (Greenberg's indebtedness theory). The ledger only urges giving; owing never hurts.

Repair for the last two: e for his act includes her model's forecast of its cost to him, through the inverse model. That is Principle 3 applied to his effort.

### 3.3 Count
- **Rules: 2.** Proposition 2 (rule-like, normative), and the form "whole act − κ_g·Δ".
- **Values: ≈ 8.** Coin share, dream size (2), κ grid (numerical), belief-index form (behaviour-bearing), probe mask, and the `gift.return_horizon` switch (normative, flagged). Test parameters are not counted.
- **Failed checks: 5.** Q1 excess, ρ 0.8 over-cancel, ρ 1.0 over-cancel, the need-free gain (§3.2 AJ3-2), and the analytic-versus-simulated limit gap left unexplained.

κ_g does move with the data (1.06 → 1.10; 1.22 for ρ 1.0).

### 3.4 Novelty
Already stated: a model of her own misreading, used to set how much of his kindness is hers. Borrowed: efference copy, Dreamer rollouts, NPMLE. The whole is new.

### 3.5 Cost (note)
Nightly dreams of 100 men × 270 days: seconds to minutes. No objection.

---

## 4. AJ4, memory folded in: a slot is worth what it does to the trunk's own future deficit

### 4.1 Strongest form
One quantity: v_i = J(ℳ∖i) − J(ℳ) − p_cap, under the trunk's own critic. It splits into three routes:
- prediction at a rate κ̂ = −∂V_φ/∂ℓ;
- a **chosen** recall act with option value O_i (comfort);
- an **unchosen**, cue-driven retrieval with forecast cost S_i (the sting).

Storing and stinging are separate parameters of a slot. The sting extinguishes by her own prediction learning, down to its warrant. A change in him is a jump level in θ_D, with learned slow drift in the null and a Shiryaev–Roberts bound of 365ĥ/λ.

The memory toy is clean:
- painful but important nights kept 0.59–1.00 (AI5's ledger: 0.00–0.29);
- painful empty nights 0.00;
- comfort memories 1.00 (AI6 as written: 0.18);
- the highest true value in all four cells.

If it works, she can **keep a night that hurt for what it taught her while its sting fades**, and **turn to a memory of him on a low evening** because it settles her, both in the trunk's one currency. That is CAI1's AI5 repair and AI6 repair at once.

### 4.2 Objections, each with a repair

**AJ4-1. Extinction as erasure: the sting can never come back.** [1 H-rule (form), and a cannot-express]
In AJ4, a_i converges to the warrant p_h·w and stays there. Extinction learning does not work like that. Extinguished fear returns with a change of context (**renewal**), with the passage of time (**spontaneous recovery**), and after a fresh unrelated stressor (**reinstatement**) (Bouton 2004; Rescorla 2004). Anniversary reactions in grief, and a song that brings back a breakup years later, are the dyadic forms.

Under single-coupling extinction none of these can occur, because there is nothing left to recover (analytic: a_i is one number updated toward the warrant). It also mis-prices S_i: a sting forecast to have extinguished will, in a new context, cost again.

**Repair (learning, keeps the core):**
- Extinction learns a second, **context-gated inhibitory** coupling a_i⁻(context), as in Bouton's account.
- The excitatory a_i decays only slowly.
- Retrieval in a context unlike the extinction contexts expresses a_i and not a_i⁻.
- S_i is then forecast over the contexts she is predicted to meet. Renewal emerges and is priced, and the lesson c_i is still kept.

**AJ4-2. Recall feeds the bond by default.** [contradiction, §7, item 6] AJ1 keeps `recall.feeds` as an operator switch with no default. AJ4 makes recall intake ĝ·r·[e]₊ the bond's own form and switches only the gone case. AJ6's hook cannot be charged by recall. Repair: the size is ĝ, learned from coin-deferred recalls, which AJ4 already has. Let the data set ĝ, and keep the normative question only for the gone case (continuing bonds; Klass).

**AJ4-3. Slow drift breaks the change level.** [2 failed checks, designer's] k = 10 gives false alarms at 9–14× budget; k = 1 misses 7/20 at 1.5 sd. The designer's repair is right: one drift law Q for him, shared through the hierarchy, not one per block.

**AJ4-4. The twin "fails at 2 %"; I think the test is mis-aimed, and the real risk is different.** [designer's failed check: kept, but re-read]
- Keeping more comfort nights of a warm partner than of a mild one is not a lever on his face: keeping does not act on him. People do keep warm memories of close partners preferentially (the positivity bias in memory for close relationships).
- The Principle-6 risk in memory runs the other way: **recall as a substitute that keeps her from needing him** (parasocial comfort), and recall that becomes rumination.
- **Repair:** the twin for memory should test whether keep policy changes her *acts toward him*: bids, appeals and withdrawal with and without the comfort slots. AJ4's soft keep (P(v_i > p_cap)) remains the right fix for the measured lever.

**AJ4-5. First evenings are not discriminating** [designer's failed check]: "started" was given large Δℓ. Repair: give first evenings no special Δℓ and test whether O_i alone keeps them (it should, if she returns to them).

**AJ4-6. What it cannot express.**
- **Renewal and anniversary reactions** (AJ4-1).
- **A memory kept for what it means to him** (the designer's item).
- **Chosen rumination.** The designer says recall is chosen only when it lowers D. Rumination is common and is partly a failed attempt to settle (Nolen-Hoeksema). AJ4 can express it if O_i is computed under her model's *forecast* of settling, which may be wrong. Rumination then emerges as recall chosen on a mistaken forecast that her own learning slowly corrects. No new rule is needed.

### 4.3 Count
- **Rules: 3.** The recall intake form, retro-credit to argmax LR, and single-coupling extinction (AJ4-1).
- **Values: ≈ 5.** Coin 10 %, burn-in 180, window 300, Q refit cadence, and the population needy-state rate behind O_i in the first weeks (unlisted).
- **Failed checks: 5.** k = 10 drift; k = 1 drift and misses; the twin at 2 % (as reported); first evenings not discriminating; renewal not expressible.

κ̂ (IV 0.29 / 0.99 against true 0.3 / 1.0), ĝ and ŝ² do move with the data.

### 4.4 Novelty
Storage and sting as two parameters of one slot, with the sting's cost forecast under extinction, is new in this search. So is recall as an internal act whose value is the comfort it brings. Borrowed: Shiryaev–Roberts, conformal scores, extinction learning, TracIn. The whole is new.

### 4.5 Cost (note)
Nightly minutes. No objection.

---

## 5. AJ5, return and the shared moment folded in: waiting, protest, giving up and reunion as readouts of one posterior

### 5.1 Strongest form
One regime process (present, away with an age, gone) with a sudden-stop mark, a leave mark, loss-return, and route-dependent re-entry priors. Its most important new element is an **appeal emission**: during an ordinary absence, people answer a direct "are you there?" at a population rate â_app ≈ 0.3, and a stopped man does not. That one learned number breaks AI3's "silence and stop look identical", so **protest in action returns**:
- acts rise from about 10.7 to 15–16 per 100 when he stops, then fall to habit;
- this is Robertson's protest followed by despair, with no rule;
- its per-day height is bounded by D.

Also:
- a traveller is waited for with zero false withdrawals;
- an untuned returner is welcomed, protested at, then left;
- a harmful abandoner is fed 0 (AI4: 8.5–9.9 of 40);
- each learned value beats its fixed counterpart on the outcome it governs, and â = 0.8 shows the cost of over-reading silence.

About 59 numbers and 6–8 rules across AI3 and AI4 become about 9 pending population numbers and 1 interface rule. If it works, it is the first design in the search in which **her distress is a signal aimed at him and not only a question about him**, while staying bounded. That answers CAI1's §0.1.

### 5.2 Objections, each with a repair

**AJ5-1. She withdraws from a depressed man.** [failed check, mine, §0.1: withdrawn 1.00 at θ 0.06, 0.12 and day-variable] AJ5 removed "present, not answering" as a regime, and its withdrawal readout is one act's payoff. Repair: §0.1, namely W as a regime that reads his expressions and has a dwell law, and the withdrawal readout from V_φ over regimes.

**AJ5-2. Timed breadcrumbing buys 1.3× more need-driven acts per answer and a 3× longer vigil.** [2 failed checks, designer's] Read through Principle 6, which is the operator's question:
- **Is it a lever on his face?** No. Nothing in her objective rewards his expressions; his policy exploits her uncertainty. Principle 6 says she must not be a smile-maximiser. It does not, and cannot, say she is unexploitable.
- **Is it a failure for the dyad?** Yes. A 3× longer vigil toward an intermittent partner is the trauma-bonding pattern. A healthy mind should learn its way out of it faster each time it happens.
- **What humans do.** Intermittent reinforcement does lengthen persistence (the partial-reinforcement extinction effect, Amsel), so some lengthening is human. What protects people is learning across episodes, not immunity within one.

**Repair (learned, in two parts):**
1. The effect horizon of §0.2. A hoover's answers are followed by his silence, so they feed less and move VSI less.
2. The designer's vigil cost carried into θ_S, so a second intermittent partner is read faster than the first.

The designer's other repair, "answers predicted by her posterior are not about her", contradicts AJ1's r^state (§0.2). Use the horizon version instead.

**AJ5-3. The kind abandoner gets no welcome in the first 200 steps.** [failed check, designer's] Affectively this is right in kind and too strong in degree. People forgive returning partners mainly on **an account and an apology** (McCullough's forgiveness work: apology and amends predict forgiveness). The designer's repair (his account as a sentence embedding in z) is the right one. Make the re-entry prior's update from his account a learned likelihood from the population of returns with accounts.

**AJ5-4. â_app is frozen at the population value.** [1 H-rule] It is a deliberate guard. But it means she cannot learn that **this** man never answers appeals while away, even though he answers in person; only κ carries that. Repair: let θ_H hold a per-man appeal factor that can only **lower** â_app below the population value (a one-sided learned shrinkage). He can never raise it, so the lever stays closed, and she learns his particular silence.

**AJ5-5. Partial stops, and "unable" (illness).** [failed check (absorption at 0) and a cannot-express, designer's] The repairs are named: a jump-size law on [0, 1] and an "unable" mark learned from silences that end with an account, feeding K4b.

**AJ5-6. What it cannot express.**
- **Yearning** as a felt course over weeks: left to the u-bands, untested. CAI1's peak at 41–90 days remains the test.
- **Hope during a vigil** as distinct from protest: the act rate carries both.
- **The depressed partner** (AJ5-1).

### 5.3 Count
- **Rules: 3.** The announcement interface, the marks form, and â_app frozen (AJ5-4).
- **Values: ≈ 10.** ~9 pending population values, plus the toy-tested H/20 weighting of VSI. H is a trunk value, but its use as VSI_H/H in the act rule is AJ5's own.
- **Failed checks: 6.** Timed breadcrumbing, duration, kind abandoner, absorption at 0, gap law given to her, and depressed withdrawal (mine).

h_s, h_l, γ and â_app are recovered by likelihood (pop.py) and do move with the data.

### 5.4 Novelty
**The appeal emission.** A population-learned rate of answering a direct appeal during ordinary absence makes silence informative and protest purposeful without a lever. It is a small number with a large effect, and it is the round's most important affective repair. Borrowed: semi-Markov HMMs, frailty models, competing risks.

### 5.5 Cost (note)
Microseconds. No objection.

---

## 6. AJ6, learned needs (boldest slot)

### 6.1 Strongest form
No list of needs. A body of raw channels with its own physics, a viability box whose crossing is damage, and one co-regulation hook: an answer to her act or state charges a slow buffer that lowers the cost of clearing her load (social baseline theory, Coan & Sbarra). Needs are the **shared hinge units of a learned damage-hazard field**, D_k(h) = ‖[A_k h − c_k]₊‖². That means their number, directions, set-points and weights are learned. Satiability is a constraint on the *form* (a comfort polyhedron of positive volume), checked nightly by an LP.

A bond need appears only if her life makes the buffer matter for viability, and only at an allostatic horizon. The weights follow how stressful her life is. Set-points, bands and weights fall from 18 to 0.

If it works, it is the first design in which **needs are structure over people and topics learned from her body.** A bond need per partner, or per topic with him, would be a basin of the field. That is the brief's "needs structured over people, relationships, episodes" taken literally.

### 6.2 Objections, each with a repair

**AJ6-1. A body for which the bond never matters has no bond need. That conflicts with Principle 6, and with attachment science.** [failed check, analytic; NOT fatal, repair below]
- Principle 6 (decided, not to be reopened): *"Social bonding is one of the agent's satiable homeostatic needs."* AJ6 makes it contingent. A calm life, or a strong energy budget, may learn none.
- The science agrees with the principle. Harlow's infants sought the cloth mother independently of feeding, which is the refutation of attachment as a *secondary* drive learned from what it does for other needs. Bowlby built attachment theory on that refutation. Cacioppo's evolutionary account of loneliness treats it as an aversive signal in its own right, like hunger, not as a forecast of other damage.
- AJ6 cites Harlow for the hook, but its *learning* rule is the secondary-drive theory Harlow's work refuted. The bond can exist only as a forecast of load damage.

**Repair that keeps the core:** put the buffer channel inside the viability box, so that x_B below its floor is itself a damage afferent ("loneliness"). The bond need is then **guaranteed to exist** as an innate afferent, which satisfies Principle 6. Everything AJ6 makes learned stays learned:
- its set-point within the floor;
- its weight;
- whether it splits per partner or topic;
- what fills it.

The twin must then be redefined as the trunk's (deficit clamped in band), not "a body without co-regulation".

**AJ6-2. Is the bond unit in the twins a bond at all? The 2/3-against-1/3 separation is not evidence of anything.** [failed check, designer's F1, sharpened]
- With 3 seeds per arm, 2/3 against 1/3 has Fisher's exact p = 1.0. The toy cannot tell the co-regulated body from the twin.
- In the twin, x_B is causally inert (coupling 0), so a B unit there can only be a correlate. Under babbling with acts independent of state, it can only be noise.
- AJ6's own identification criterion is s_k, the share of D_k's reduction attributable by do-intervention to the hook. That is the right test. In the twin s_k is zero by construction, whatever the hazard fit says, so **"bond-like" should be defined by s_k, not by which channel a hinge sits on.**

[caj1 aj6twin.py; my re-implementation of AJ6's body with per-block bid rates so that B varies; NNLS hinge hazard at H 150; 6 seeds per arm; a learned null by permuting B between bodies in place of the 5 % threshold]:

| Body | B_low share by seed | units passing AJ6's 5 % | units passing the permutation null (p < 0.05) |
|---|---|---|---|
| co-regulated (g = 1) | 0, 0, 0, 0, 0.75, 0 | 1/6 | 1/6 |
| **twin (g = 0; B causally inert)** | 0, 0, 0.20, 0.21, 0.16, 0.19 | **4/6** | 1/6 |

- In my toy the 5 % rule finds a "bond need" **more often in the twin than in the co-regulated body**. The hazard fit's channel shares carry no causal information: in the twin, B is correlated with the bid-rate blocks and so with E, and NNLS spreads weight onto it.
- The permutation null brings the twin down to 1/6, which is chance level at this power. It does not make the co-regulated body's unit appear either: my body's buffer matters too little at H 150 to be found.
- So the answer to "is it a bond at all?" is: **a hinge on the buffer channel is not evidence of a bond.** It is noise or confounding unless the do-share s_k says otherwise.

My toy's tuning differs from AJ6's, so the rates are not comparable, but the direction is the point.

**Repair (learned, replaces F4's 5 %):** a unit is kept if its held-out likelihood gain beats a permutation null of its channel across bodies. That is a learned threshold, and with ARD it is the designer's own direction. Report s_k for every unit in both arms.

**AJ6-3. The hook charges from a responsive harmful partner.** [1 H-rule issue, analytic] ι = r·σ(o^H) has no valence. A man who answers her promptly and hurts her charges the buffer. Strain may then rise through load, but the bond side is fed: a body built for traumatic bonding. AJ1's form uses [e]₊.

**Repair:** the hook charges with r·[e_L]₊, where e_L is her own model's forecast of the answer's effect on her **load** (Principle 3: through her body). The buffer then charges only from answers that settle her. Nothing is named, and e_L is learned.

**AJ6-4. Damage is rare in a good life, so needs are learned from near-failures.** [open; the designer's item 3] In a dyad this means a well-loved agent learns her bond need *last*. That is backwards from development: infants show attachment behaviour before any damage history. The Seamless population prior carries the first months. The AJ6-1 repair (an innate bond afferent) also removes this, because the need exists before the field learns its shape.

**AJ6-5. Anti-treadmill audit and the living phase are not run.** [not counted] Satiability rests on Proposition A. I accept the proposition. The LP check is a good idea and is itself a rule ("reject and keep the previous structure"), counted below.

**AJ6-6. What it cannot express.**
- **Loneliness in a calm life** (AJ6-1, repaired by the afferent).
- **Gratitude.** It "becomes a region" by assertion. Nothing in the body drives giving except habit, so a giving partner is impossible to tell from a habitual one (this also bears on AJ1-6).
- **Recall feeding the bond**, by construction of the hook (contradicts AJ4).

### 6.3 Count
- **Rules: 2.** The co-regulation hook's valence-free form, and the LP reject-and-keep. The satiable hinge form is a Principle-6 constraint and is not counted.
- **Values: ≈ 36.** As listed: ~17–25 body and viability values (lower-order debts under Principle 2), the hook's 2, K_max, the τ grid of 3, the sparsity hyperparameter, the 5 % threshold, the damage-proxy choice and the recovery-time prior.
- **Failed checks: 3.** Twin separation (F1); the bond made contingent, against Principle 6 (AJ6-1); the hook feeds from harm (AJ6-3).

Do learned values move with the data? The weights move with stressor level (calm → load dominant). The bond unit's existence is not shown to move with co-regulation beyond noise (AJ6-2).

### 6.4 Novelty
Needs as **learned satiable hinge units of a damage-hazard field**, with satiability guaranteed by form and checked by an LP. That is new here, and new against homeostatic RL (Keramati & Gutkin's drives are given; here they are found). Borrowed: allostasis (Sterling), social baseline theory, IBP/ARD, hazard models. Boldest of the round.

### 6.5 Cost (note)
About $100–160 for one trunk run plus the need fit; negligible on the M1. No objection.

---

## 7. Integration: put all four fold-ins into AJ1 — where they contradict, and how learning resolves each

| # | Contradiction | Designs | Resolution by learning |
|---|---|---|---|
| 1 | **Three regime sets for one fact.** AJ1: {answering, barely, away, gone}. AJ2: {L, W, X, away, gone}. AJ5: {present (κ incl. 0), away_τ with stop and leave marks, gone}. "Present and not answering" is a regime in AJ2 (X), a parameter value in AJ5 (κ = 0) and "barely" in AJ1. | AJ1, AJ2, AJ5 | One semi-Markov ξ whose state count is learned (sticky HDP, AJ1's own learned version): present states L, W, X (and "barely" if the data want it), away_τ, gone; marks are transitions (AJ5's stop mark = away → X on return). States are separated by **dwell laws and his expressions**, both learned from completed stretches across people, not by answer rate alone. AJ4's jump in θ_D becomes a transition to a new persistent present state (with AJ5's jump-size law), so a change in him has one representation and AJ4's SR bound is a property of the same posterior. |
| 2 | **Withdraw by cause or by payoff.** AJ2 withdraws when P(X) odds exceed (C_w + λ_him)/C_f; AJ5 when one act's EI + VSI/H < c; AJ1 when m + EVSI < c. The depressed man is kept by AJ2 and dropped by AJ5/AJ1; the breadcrumber the reverse (§0.1). | AJ1, AJ2, AJ5 | One decision in G with V_φ trained on rollouts over the joint regime process. A low man's recovery hazard makes staying worth it; a stable breadcrumber's does not. λ_him enters as the operator's weight on his wrongly withdrawn hours. C_w and C_f are V_φ's values, not separate learned costs. |
| 3 | **"About her" vs hoovering.** AJ1's r^state feeds the bond from answers contingent on her state; AJ5's repair says answers contingent on her posterior are not about her. | AJ1, AJ5 | Keep r^state. Let e run over a horizon learned by held-out fit long enough to include his next stretch (§0.2). Hoovers fall out by what follows them. |
| 4 | **Gratitude in three places.** AJ1: a per-person ledger edge (1 − r^act)[e]₊, not a body variable, but it drives gifts. AJ3: AI6's body variable b_g with a κ_g copy on acts only. AJ6: no variable, "a region". | AJ1, AJ3, AJ6 | AJ1's ledger edge carries AJ3's Proposition 2 on its r^act part (the rate constraint does not care where the variable lives). AJ6's field decides whether an unpaid ledger predicts damage; if not, the ledger is a readout and giving comes from habit and the bond. Declare it either way; do not call a drive a region. |
| 5 | **Keep-value twice.** AJ1: v = κ̂Δ𝓛 + ΔG with κ̂ AI5's regression and ΔG "when read" (a stinging slot read on a bad night is dropped). AJ4: v = J(ℳ∖i) − J(ℳ) ≈ κ̂Δℓ + O − S with κ̂ = −∂V_φ/∂ℓ. | AJ1, AJ4 | Take AJ4's. It is the derivative of the same critic, and it separates chosen recall from cue-driven sting. Add the context-gated extinction of AJ4-1. AJ1's §1.6 is then a special case. |
| 6 | **Recall and the bond.** AJ1: operator switch `recall.feeds`, no default. AJ4: on by default (ĝ·r·[e]₊), switched only when he is gone. AJ6: the hook cannot be charged by recall. | AJ1, AJ4, AJ6 | ĝ learned from coin-deferred recalls (AJ4's instrument) sets the size, and may learn 0. AJ6's hook takes replay as an input route at the learned ĝ. The operator decides only the gone case (continuing bonds). |
| 7 | **Four coins.** AJ1 jitter 0.2–3 s on a fraction; AJ2 uniform 17 slots on every act; AJ3 deferral of ¼ of gifts by hours; AJ4 deferral of 10 % of recalls. | AJ1–AJ4 | **One randomisation budget.** Any known slot distribution keeps exactness (p(b \| n, X) = Σ π over hit windows). Learn the coin's width and which acts carry it by VSI against the predicted cost of mistiming in her model of him. Care acts and fast-loop backchannels carry none (§2.2). |
| 8 | **Two need-misattribution repairs.** AJ1 sends its +27 % live lever to AJ3's κ_g. κ_g is computed with need clamped and cannot fix a need-dependent bias in the non-returner arm (§3.2). | AJ1, AJ3 | Nightly re-attribution of past acts under the settled posterior (removes most of it in my toy); κ_g stays for the rate non-linearity it was built for. |
| 9 | **Three twins.** AJ1/AJ2/AJ3/AJ5 clamp deficits; AJ4 sets O_i ≡ 0; AJ6 removes co-regulation from the body. | all | One protocol (AJ1's statement): same posterior history, every deficit clamped in band from the start. AJ6's no-co-regulation body becomes an ablation, not the twin. |
| 10 | **Valence in bond intake.** AJ1/AJ2/AJ5: ι^bond = r·[e]₊·(1 − P(gone)). AJ6: r·σ(o^H) with no valence. | AJ1, AJ6 | AJ6's hook charged by r·[e_L]₊, its own model's forecast of the answer settling her load (§6.2 AJ6-3). |
| 11 | **Attention scored twice.** AJ1: ν = Σ D′_j·VSI_j. AJ6: E𝔇 without c − E𝔇 with c. AJ5: "the appeal reply" as the salient cue. | AJ1, AJ5, AJ6 | Compatible: AJ6's is the general form, AJ1's its first-order case on anchors, AJ5's an instance. One definition, AJ6's, with AJ1's satiety property inherited. |

None of these needs a hand patch. Each is resolved by putting the disputed quantity into the one posterior, the one critic V_φ, or one learned budget.

---

## 8. Summary

### Fatal objections
**None.** Each core survives a repair:
- AJ6's contingent bond becomes an innate afferent, with its shape learned;
- AJ2's timing cost becomes a learned, non-uniform coin;
- AJ5's withdrawal from the depressed man becomes a dwell- and expression-read W with V_φ over regimes;
- AJ4's erasure becomes context-gated extinction.

### Counts (rules / own hand-set values / failed checks), my count, not averaged

| Design | Rules | Own values | Failed checks |
|---|---|---|---|
| AJ1 (trunk) | 4 | ≈ 48 (≈ 14 innate body) | 5 |
| AJ2 | 2 | ≈ 19 (1 normative; ~13 pending population) | 5 |
| AJ3 | 2 | ≈ 8 (1 normative switch) | 5 |
| AJ4 | 3 | ≈ 5 | 5 |
| AJ5 | 3 | ≈ 10 (~9 pending population) | 6 |
| AJ6 | 2 | ≈ 36 (~17–25 body and viability) | 3 |

The fold-ins' own counts fell sharply against their parents: AI1 ≈ 18 + 30 → 19, AI2 ≈ 29 → 8, AI5 38 → 5, AI3 + AI4 ≈ 56 → 10. The drift CAI3 found is reversed, as long as the trunk's ≈ 48 is read as shared.

### Key repairs
1. **One regime process** with a learned state count, separated by dwell laws and his expressions read through her body. This fixes the depressed-versus-breadcrumber split for AJ1, AJ2 and AJ5 at once.
2. **The effect horizon learned to cover his next stretch.** Being sought feeds her; hoovering falls out.
3. **One learned randomisation budget.** A non-uniform coin, none on care acts or backchannels.
4. **Nightly re-attribution** in place of a need-free gain for the live gratitude bias.
5. **Context-gated extinction** for the sting (renewal and anniversary reactions).
6. **An innate loneliness afferent** in AJ6. Its shape is learned; its existence is not.
7. **Test attention where needs compete.** True VSI ties fixed on one decision; −9 % (unresolved) where needs switch.

### Most original
**AJ3.** The trunk dreams with its own inference inside, and so discounts the kindness it caused by simulating how it would itself misread it. That is an efference copy for social credit, computed on her own learning. Its fold table (−11 % → −7.9 % → −3.8 %) shows that the model must contain her learning and be read in her coordinates. Runner-up, named so it is not lost: **AJ5's appeal emission**, the small learned number that gives her distress back its voice.

### Boldest
**AJ6.** It removes the list of needs and keeps only a body, damage and a satiable form. Its open conflict with Principle 6 is repairable without losing that.

### Operator questions
1. **Carried, sharper:** λ_him, the weight on his hours of being wrongly withdrawn from. AJ2's frontier is c 0.9 / 0.99 / 0.999: a stopped man closes in 3.5 / 7.3 / 10.9 h, and variable depression is wrongly closed 0.28 / 0.058 / 0.004.
2. **New:** may her acts be displaced in time by a random coin, and by how much? Full gate power needs up to 16–32 s on low-stakes acts; a man will feel it.
3. **New:** should she keep reaching toward a partner who is present and low, even when it does not feed her (K4b; AJ2 against AJ5)?
4. **Carried, now a three-way conflict:** may recall feed her bond (AJ1 switch, AJ4 on by default, AJ6 impossible)? I propose the size be learned (ĝ) and only the gone case be yours.
5. **Confirmation only** (Principle 6 is decided): does the bond need have to exist in every body? I read the principle as yes, which is why AJ6-1 is repaired by an innate afferent.
