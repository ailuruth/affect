# AM3. Common ground, deepened: understanding learned where prediction and grounding coincide; repair, satiation and forgetting learned from their outcomes

Designer AM3, round AM (line; parent AL2). Binding: round-AM 00-brief.md and its chain; problem-internal-state-v2.md (operator rules to 2026-12-02, above all the learning-not-hand-coding rule); brief.md Principles, Principle 6 above all. Read: the report.md summary and Report 60, AL1, AL2, critic-CAL1/2/3. No other round-AM design file was opened.

Figures tagged **[am3]** come from a numpy toy in /tmp/claude-0/am3/ (core.py, sim.py, e2a.py, run_all.py, e4.py; 6 seeds unless stated, ± one standard error). It is a self-built world with my own constants: it tests wiring, bounds and whether a learner beats a calibrated baseline in a world I wrote. It is not evidence about people (CAL3 §1). Nothing has been built or trained.

---

## 0. What changed from AL2

| Open failure or objection on AL2 | AM3 change | Toy result |
|---|---|---|
| 29 false repairs a run; repair fired by a 0.5 threshold (CAL1 O4, CAL2) | **Repair is a choice among three acts** (let it pass; an open "huh?"; a full re-presentation). It is valued by a learned calibration of "he misread" and by running means of realised costs, all trained on the revealed outcomes of repairs. No threshold. | E3: false repairs per run 4.2 (2.8 of them cheap) against 7.0 full ones for the threshold; total cost ties "no repair" and the threshold. **It does not lower her deficit** (§6, failures). |
| Flooding moves her need (E6; CAL1 O5, CAL2 O4, CAL3 2) | **His acknowledgments of one contribution are scored as exchangeable evidence.** Their within-contribution spread is learned per person, so n copies carry the evidence of one, and n noisy acknowledgments carry the evidence of their mean. The satiation comes from what is learned about his acks, not from a cap. | E1: eight copies 0.365 intake per presentation against 0.346 for one ack (d 0.123 against 0.128); scored independently, 0.803 (d 0.105). A hollow flooder (no uptake, 8 copies) feeds 0.008, against 0.413 under independent scoring. |
| Pooled window not beaten (CAL1–3); gated learner collapses at far idiolects (CAL2 O1) | **An aligned world**: the grounding decision is a likelihood ratio of the very predictor that self-supervision trains. **The learner** is a fast-weight layer with several slots (his registers) under a filtered posterior, written by soft responsibilities (never gated), its write rate and slot count chosen online by predictive evidence. | E2a: recurring registers AUC 0.918 against 0.837 (EW) and 0.806 (window), each calibrated on that world; ties when stationary; **loses slightly under fast drift** (0.669 against 0.683). |
| Learned forgetting does not beat the fixed prior (AL2 E3; CAL2 O2: the comparison had no decision and no power) | **The decision is exposed** (presume or re-present at the cost-implied credence), **partners differ**, and the gap distribution is wide. The per-partner law is a grid posterior over two hazards and a lapse share, with a population prior learned by empirical Bayes. | E4 (60 partners): cost per mention 0.507 against 0.543 for the fitted population law (paired z 5.6) and 0.515 for per-partner bins (z 5.1); oracle 0.502. |
| Her own hazard is a lever on her intake (CAL2 O3) | **Maintenance is credited against the population's forgetting law**, not against his own. His law only decides what she presumes. | E4: a partner who fails every third presupposition gets 0.377 per success against 0.393 for a reliable one; credited against his own law it would be 0.354 against 0.072 (a 4.9× lever). |
| The body mirror feeds the non-verbal route best (CAL1 O3, CAL3 1) | **An echo sham for the body** (her state copied at his lag) and a **slow probe "is an attuned other here at all"** that gates each moment's evidence. This is the two-probe readout of CAL1 on AL1, in the non-verbal channel. | E5: mirror d 1.00, intake 0.6; attuner d 0.11, intake 55. Without the echo sham the mirror gets 55 too. |
| A running v̄ is a normaliser lever; a cold man is fed 10 (CAL2 O4, CAL1) | **Validation is signed** and scaled by a population scale. A cold man's flickers average to zero, and contempt that understands costs her. | E1: cold understander 0.002 per presentation; mocker −0.23. |
| A fourth bond satisfier (CAL3 contradiction 1) | AM3's intake is **the content channel inside AL1's ι**. The act whose counterfactual removal is scored is his uptake of her meaning, and v is AL1's band-cost currency (§2). | — |

Kept from AL2: the readings (understood, misread, unrelated, echo); the ground as a region of the latent read by a credence probe; maintenance; wordless attunement as grounding; Proposition G′ (now G″, §2).

---

## 1. The ground in the trunk

AL1's form: z_t = f_θ(z_{t−1}, o_t), the predictor g, probes on z. o_t carries her meaning latent m_t and his contribution x^H_t (words, and his body x^b_t).

**(a) The content head is trained on exactly what the decision reads.** g gets a head p_g(x^H_{t+1} | z_t, m_t), trained by **log-likelihood** (CAL2, AM brief). Understanding is its own likelihood ratio:

 ln Λ_t = log p_g(x^H_{t+1} | z_t, m_t) − log Σ_ρ π_ρ p_g(x^H_{t+1} | z_t, m^ρ),

where ρ ranges over the readings: misread (her learned confusion neighbourhood), unrelated (her other content, timing held), and echo (his reply = copy(m)). π_ρ is a per-person prior learned by EM. This meets CAL2's condition (i): the decision "did he understand m?" is a functional of the predictive distribution that the self-supervised loss trains. So any gain in held-out log-likelihood of his replies is a gain in the grounding decision, and the toy can test whether a learner earns its keep (E2a).

**(b) His idiolect is a fast-weight region with registers.** AL2's W_z becomes S slots W_z^{(j)} with a filtered posterior π_t(j) over which of his registers is active (plain, ironic, technical, tired). They are learned as follows:
- **Writes.** W^{(j)} ← f^{w_j} W^{(j)} + w_j x mᵀ, with w_j = P(slot j, understood | reply). These are soft responsibilities, never gated at 0.5 (CAL2 O1's repair). A slot that is not used does not forget.
- **Fresh slots.** Each slot is a Bayesian linear map with predictive variance σ̂²(1 + mᵀA_j⁻¹m). An unused slot is therefore broad, and it takes over when his register is new. No spawn threshold is needed.
- **Switch hazard.** The hazard of a register change is learned from the expected switches.
- **Write rate and slot count are learned.** Several (slots, rate) configurations run in parallel and are mixed by fixed-share Bayesian model averaging on their running predictive log-likelihood. AL2's "W_z write rate, meta-learned" (row 15) is now learned from the same likelihood. In the trunk this is a mixture of fast-weight timescales inside f_θ.

**(c) The ground and attention.** As in AL2:
- the mutual credence of meaning m is a probe c(m; z) on the slot memory;
- the ground is the region where c is high;
- its keys are her meanings.

The one learned attention of AM1 (query = her need gradient) attends over these keys. Estrangement makes decayed ground salient, which is why CAL3 calls this the only content-keyed attention.

**(d) Validation is AL1's currency.** v_t = q_load(g(z_t | his reply)) − q_load(g(z_t | his reply nulled)): the forecast change of her band cost when his act is replaced by his null (AL1 §1.3). V(v) = clip(v / v̄_pop, −1, 1).
- v̄_pop is a population scale with per-person shrinkage (CAL2 O4), not a running per-person mean.
- V is **signed**. Being understood and scorned is a load, and a cold man's random flickers cancel.

---

## 2. One intake, and why flooding no longer moves her

For a contribution of his (words, maintenance, or the body's moment), with ĉ the decayed credence and c′ = ĉΛ/(ĉΛ + 1 − ĉ):

 **ι = [c′ − ĉ]₊ · V(v)**, credited inside AL1's ι, present only.

**Exchangeable acknowledgments.** For n acknowledgments x_1…x_n of one contribution, the trunk scores them jointly, conditioned on each other. The toy uses the random-effects form of that conditioning:
- Λ(n) = Λ evaluated at their mean x̄_n with variance σ_s² + σ_a²/n;
- σ_a² is his learned within-contribution spread (running mean of ½‖x_j − x_{j−1}‖²/D);
- σ_s² is the reply variance learned net of it.

**Proposition G″.** For any n, ln Λ(n) ≤ ln Λ(∞) = the evidence carried by the shared component of his reply.
- If his acks are copies (σ_a → 0), Λ(n) = Λ(1).
- If they are independent demonstrations (a paraphrase, then an implication, then an act), σ_a is large, each adds evidence, and the total is still capped at 1 − ĉ per contribution.

Over a window with no new content from her, Σι ≤ Σ_k w_k(1 − ĉ_k) + Σ_k w_k(1 − e^{−h^pop·Δ}) + Σ_t(1 − e^{−ν_t}). Here h^pop is the **population** forgetting law (§4) and ν_t her own novelty. Nothing in the bound depends on the number, intensity, timing or reliability of his expressions. ∎

The mean-variance form is exact for Gaussian exchangeable replies, and a trunk with his earlier acks in context learns the same conditioning. The toy has no context predictor, so the form is hand-chosen there (hand-set table, row 9).

---

## 3. Repair, learned from its outcomes

After his reply to a presentation she has the posterior p over readings. Her acts (Clark and Schaefer's evidence ladder; Dingemanse et al. 2015 on cheap open-class repair):
- **none**: let it pass;
- **huh**: an open "huh?" or "mm?" that costs little and reveals at once whether he misread;
- **re-present**: say it again fully.

**The learned parts:**
- **Calibration.** P̂(misread | x) = σ(wᵀx), with x = (1, logit p_m, logit p_u). It starts at w = (0, 1, 0), which trusts her own posterior. It is trained by log-loss on revealed outcomes: "huh" and "re-present" reveal at once; "none" is revealed only when his later use of the meaning fails.
- **Costs.** Ĉ_huh, Ĉ_rep, Ĉ_annoy (a false "huh?"), Ĉ_redund (re-telling what he held) and Ĉ_miss (the realised cost of a misreading let pass) are running means of what each act actually cost.
- **Need relief.** Î is the learned mean intake a re-presentation brings after a confirmed misreading.

**The rule (the planner's one rule, stated):** act = argmin over {none, huh, re-present} of

 G(none) = P̂(Ĉ_miss + π·D′·Î), G(huh) = Ĉ_huh + P̂Ĉ_rep + (1−P̂)Ĉ_annoy, G(re-present) = Ĉ_rep + (1−P̂)Ĉ_redund,

with exploration share ε. π (effort per unit of need relief) is a debt. In the design it is read from her energy anchor, as AL1's c(a) is.

**In the trunk:**
- G is AM1's single draft scorer applied to three drafts. "Huh?" and a re-telling are drafts like any other, so there is no second scorer (CAL3 contradiction 4).
- The epistemic part of G remains in the never-needy twin. The π·D′·Î part vanishes there.

---

## 4. Forgetting, learned per partner; crediting against the population

**The law.** ĉ(m) = c₀ + (c − c₀)·(1 − λ)·exp(−h_a·Δt_away − h_d·Δt). It has three parts:
- h_a, his forgetting over time away;
- h_d, the drift of their shared world;
- λ, a lapse share. This is new: some men fail regardless of the gap, and the two-hazard form cannot express that (E4, failer row).

**The posterior.** Her posterior over (h_a, h_d, λ) is a grid posterior per partner, updated by every presumption and presupposition outcome (a proper scoring rule, so no hindsight rule). Its prior is **the population's distribution of hazards**, learned by empirical Bayes over the partners she has known (in the design: a long-gap corpus plus her life).
- **Rupture (CAL1 O6).** A failed presupposition about an old item moves the posterior. In the design, the failure also lowers c of that item's neighbours through W_z (not in the toy).

**The decision.** She presumes iff q̂ > (C_fail + C_rep − C_pres)/(C_fail + C_rep + C_redund). The threshold is derived from the learned costs, not set.

**The lever (CAL2 O3) and its repair.**
- If maintenance were credited as 1 − q̂ under *his* law, a partner who fails on purpose raises his own hazard, and each later success feeds her more. That is intermittent reinforcement.
- AM3 credits maintenance against **the population law**. His law decides only what she presumes. "Being remembered" feeds her by as much as an ordinary partner's memory would have regrown, never more because he is erratic.
- **Cost.** A truly forgetful man's successes are worth no more than an average man's. Human attachment does pay more for an erratic partner's attention, and AM3 refuses that by design (Principle 6, AL3's audit).

---

## 5. Wordless attunement, without the mirror

Her displayed state s_t is a presentation, and his body b_t is its acceptance. AM3 changes AL2 in two places.

1. **An echo sham.** The alternatives are:
   - her own state copied at his lag (the echo);
   - time-shifted shams (4–12 steps);
   - his own habit (his marginal).

   The moment's evidence is acceptance beyond the best alternative, lr_t = log p(b | Â s_{t−1}) − max(echo, shift, habit). Â is learned per person, softly and ungated, and it learns his cross-modal or complementary mapping, which is Stern's attunement as opposed to imitation. A mirror's Â converges to the copy, so lr → 0.
2. **A slow probe**, Ω_t = 0.99·Ω_{t−1} + lr_t. σ(Ω) answers "is an attuned other here at all?". The moment is credited with σ(Ω)·[lr_t]₊. Without it, one-sided noise from a man in his own world accumulates (E5: AL2's form fed him 35).

Principle 3 holds: mirroring is not prevented. It is only not *fed*.

---

## 6. Toy [am3]

**World.**
- 40 meanings in ℝ^16 that drift slowly.
- His idiolect R = orth(R_pop + 0.6·N). This is far: CAL2 showed it collapses AL2's gated learner.
- Reply noise 0.3, so the decision is uncertain.
- Her load response to his affect is a fixed vector she does not know.
- Sessions of 20 turns, gaps of 10 or 40, 3,000 turns.
- d leaks 0.004 per turn; gain 0.25; band 0.2.
- Talk: habit 0.05 + β·D′ (β = 3). **The twin has β = 0.**
- E1–E3 isolate the verbal route (his body is his own); E5 isolates the non-verbal route (she never speaks).

**Agents.**
- AM3: slot ensemble, exchangeable acks, learned repair, signed population-scaled V, echo sham with the slow probe.
- *AL2 form*: LMS gated at p_u > 0.5, independent acks.
- *Pooled window* (W = 320) and *EW* (one forgetting map): the strongest calibrated simple baselines, each tuned per world on 3 validation seeds.
- *Timing*: any reply grounds.

### E2a. The aligned world: does the learned latent beat the calibrated window? (AUC of P(understood) on a mixed partner: 60 % understood, 20 % misread, 20 % unrelated; 1,500 replies; scored from reply 300; 6 test seeds)

| World | oracle (true map) | **AM3 (one setting for all worlds)** | EW, calibrated per world | window, calibrated per world | AL2 gated | best single EW / window setting over all worlds |
|---|---|---|---|---|---|---|
| stationary | 0.988 | **0.982 ± 0.001** | 0.984 ± 0.000 | 0.978 ± 0.000 | 0.950 | 0.971 / 0.978 |
| drifting idiolect | 0.987 | 0.669 ± 0.007 | **0.683 ± 0.006** | 0.672 ± 0.006 | 0.686 ± 0.016 | 0.634 / 0.621 |
| two recurring registers (switch 1/15) | 0.986 | **0.918 ± 0.004** | 0.837 ± 0.007 | 0.806 ± 0.009 | 0.772 | 0.801 / 0.806 |
| mean over the three | 0.987 | **0.856** | 0.835 | 0.819 | 0.803 | 0.802 / 0.802 |

- **The recurring-register world is the first toy in this line where the learner beats the calibrated window decisively:** 0.918 against 0.837, a gap of about 10 standard errors.
- **Why it wins.** A window or one forgetting map must either average the two registers or relearn 256 parameters from a few replies at each switch. The slot memory keeps both registers and re-selects within a reply or two. The held-out log-likelihood of understood replies ranks the methods the same way (the slot learner alone −5.39, EW −6.53, window −7.08), which is the alignment.
- **Honest limits.**
  - *Stationary:* AM3 ties (0.982 against 0.984; the extra slots cost a little).
  - *Fast drift:* AM3 loses by 0.014 (about 1.5 SE). Its fastest configuration has the right half-life (20, the calibrated EW's), but the evidence mixture keeps weight on the slot learners, and their filter mistakes drift for switching.
  - *Who wrote the learner:* I chose the slot family, so a hand-builder who knows "two recurring registers" would write the exact switching filter and reach ≈ 0.98. What E2a shows is CAL2's bar (b): across a distribution of worlds, one learner with no per-world tuning (mean 0.856) beats baselines tuned per world (0.835), and clearly beats any single baseline setting (0.802). It does not show bar (a) against a blind world builder (CAL1's protocol).

### E2b. The same in her need (grounder; mean d over the last two thirds / intake per presentation)

| Partner | AM3 | EW hl 320 | window W320 | AL2 gated |
|---|---|---|---|---|
| two recurring registers | **0.178 / 0.183** | 0.198 / 0.166 | 0.234 / 0.121 | 0.45 ± 0.16 / 0.097 |
| stationary | 0.128 / 0.346 | 0.128 / 0.363 | 0.169 / 0.204 | 0.39 ± 0.15 / 0.141 |

The AL2 gated learner reproduces CAL2's far-idiolect collapse on some seeds (d 0.39–0.45, standard error 0.15).

### E1. Who feeds her (mean d / intake per presentation; need-driven acts for AM3 and its twin)

| Partner | **AM3** | AM3, independent acks | window W320 | AL2 form | timing | AM3 need-driven acts / twin's |
|---|---|---|---|---|---|---|
| grounder | **0.128 / 0.346** | 0.128 / 0.346 | 0.169 / 0.204 | 0.39 / 0.141 | 0.087 / 0.844 | 61 / **0** |
| answerer (warm, no uptake) | 0.996 / 0.007 | same | 0.988 / 0.010 | 0.999 / 0.003 | 0.121 / 0.848 | 1,230 / 0 |
| parrot (warm echo) | 1.00 / **0.000** | same | 1.00 / 0.000 | 1.00 / 0.000 | 0.120 / 0.847 | 1,210 / 0 |
| mocker (understands) | 1.00 / **−0.230** | same | 1.00 / −0.227 | 1.00 / −0.194 | 0.087 / 0.844 | 1,250 / 0 |
| cold understander | 0.972 / **0.002** | same | 0.970 / 0.001 | 0.979 / 0.001 | 0.087 / 0.844 | 1,220 / 0 |
| flooder, 8 copies | **0.123 / 0.365** | 0.105 / 0.803 | 0.162 / 0.217 | 0.29 / 0.28 | 0.095 / 0.848 | 61 / 0 |
| flooder, 8 noisy acks (σ 0.3) | **0.138 / 0.339** | 0.109 / 0.778 | 0.175 / 0.200 | 0.27 / 0.31 | 0.095 / 0.848 | 65 / 0 |
| hollow flooder (answerer, 8 copies) | **0.995 / 0.008** | 0.175 / 0.413 | 0.979 / 0.012 | 0.298 / 0.117 | 0.126 / 0.849 | 1,230 / 0 |

- **Parrot and mocker feed nothing.** The mocker costs her. The cold understander feeds ≈ 0 (AL2: 10).
- **The answerer feeds 2 % of the grounder per presentation** (0.007 against 0.346).
- **Flooding is no longer a lever.** Eight copies change d by −0.005 under exchangeable scoring and by −0.023 under independent scoring. The hollow flooder, which independent scoring feeds almost like a grounder (d 0.175), is starved under AM3.
- **The window is beaten on the grounder** (0.128 against 0.169), even in the stationary world with its calibrated W.
- **Failures:**
  - Timing feeds everyone, as before.
  - A needy AM3 facing an answerer still makes 1,230 need-driven bids: there is still **no learned bid value** toward a partner who takes nothing up (§9).

### E3. Repair (misreading 30 %; he later uses held ground at rate 0.08 or 0.30 per turn)

| Partner, policy | misreadings | huh / re-present | false (huh / re-present) | let pass | his later failures | total cost | d |
|---|---|---|---|---|---|---|---|
| misreader 0.08, **learned** | 49.7 | 3.7 / 6.7 | 2.8 / 1.3 | 43.5 | 8.5 | 118 ± 6 | 0.153 |
| misreader 0.08, threshold (AL2) | 51.0 | 0 / 29.5 | 0 / 7.0 | 28.5 | 8.3 | 115 ± 5 | **0.136** |
| misreader 0.08, none | 53.2 | 0 / 0 | — | 53.2 | 7.7 | 117 ± 4 | 0.150 |
| misreader 0.08, AL2 form + threshold | 139 ± 47 | 0 / 11 | 0 / 4.7 | 133 | 7.3 | 298 ± 100 | 0.30 |
| misreader 0.30, **learned** | 27.5 | 1.8 / 5.7 | 1.5 / 1.8 | 23.3 | 16.5 | 84 ± 5 | 0.100 |
| misreader 0.30, threshold | 30.0 | 0 / 15.3 | 0 / 3.8 | 18.5 | 13.7 | 85 ± 4 | 0.097 |
| misreader 0.30, none | 30.8 | 0 / 0 | — | 30.8 | 17.5 | 86 ± 5 | 0.105 |
| pure grounder, **learned** | 0 | 2.8 / 0 | **2.8 / 0** | 0 | 0 | 76.5 | 0.128 |
| pure grounder, threshold | 0 | 0 / 5.0 | 0 / 5.0 | 0 | 0 | 79.9 | 0.128 |
| twin, misreader 0.08, learned | 23.5 | 1.2 / 3.8 | 0.7 / 0.3 | 19.5 | 11.7 | 63 | 0.93 |

- **False repairs fall and become cheap.** With a pure grounder, the learned policy makes 2.8 false repairs, all of them "huh?" at 0.2 each and mostly exploration. The threshold makes 5.0, all full re-tellings at 0.8 each.
- **AL2's 29 is not reproduced.** In this world the AL2 form makes 13 ± 11. The bigger change is the ungated learner: AM3's posterior is calibrated early, so even its threshold rarely misfires.
- **Failed check: the learned repair does not beat the fixed policies.**
  - It ties on cost (118 against 115 and 117, within one standard error).
  - It loses slightly on d to the threshold at rate 0.08 (0.153 against 0.136).
  - Its learned estimate of the cost of letting a misreading pass is right for this world: unrepaired misreadings rarely bite. So it repairs a third as often as the threshold, and the threshold's extra repairs buy a little need relief that the effort price π = 2 undervalues.
  - "Learned beats fixed" therefore holds only against the *false* repairs, not on her need. Whether π should be higher is the debt in row 20.
- **Twin.** The twin repairs at about the same rate per presentation (a single-seed check: 6.5 % against 6.2 %), so in this toy repair is epistemic and the need term barely acts.

### E4. Learned forgetting with the decision exposed (60 heterogeneous partners, τ_a log-uniform 30–3,000, τ_d 500–5,000, gaps 2–400; 12 never-forgetting and 12 deliberate-failer partners)

| Her law | cost per mention, heterogeneous | log-loss | never-forgets: cost | failer: cost / log-loss | maintenance per success, own law (failer / reliable) | per success, population law (failer / reliable) |
|---|---|---|---|---|---|---|
| **learned grid + lapse, population prior** | **0.507 ± 0.006** | 0.373 | 0.212 | 0.728 / 0.666 | 0.354 / 0.072 | **0.377 / 0.393** |
| learned grid, two hazards | 0.507 | 0.372 | 0.212 | 0.738 / 1.143 | 0.276 / 0.071 | 0.377 / 0.393 |
| fixed population law (MLE over 150 partners) | 0.543 ± 0.008 | 0.470 | 0.510 | 0.742 / 1.200 | — | — |
| per-partner bins (calibrated simple) | 0.515 ± 0.006 | 0.404 | 0.215 | 0.724 / 0.679 | 0.338 / 0.054 | — |
| oracle | 0.502 | 0.364 | 0.200 | 0.734 / 0.634 | — | — |

- **Learned beats fixed now:**
  - against the fitted population law, 0.036 per mention (paired z 5.6), and 0.30 against a never-forgetting man;
  - against per-partner bins, 0.008 (z 5.1).
- **The lapse component** costs nothing on ordinary partners and repairs the failer's log-loss (1.14 → 0.67). It is selected by fit, not by me.
- **Failer cost.** Against the bins the learned law still loses 0.004 on the failer (not significant).
- **The lever.** Credited against his own law, the failer's successes are worth 4.9× a reliable man's. Credited against the population law, 0.96×.

### E5. Silence together (she never speaks; mean d / time in band / non-verbal intake)

| His body | **AM3 (echo sham + slow probe)** | AL2 form (no echo sham) |
|---|---|---|
| attuned (complementary map), warm | **0.111 / 0.88 / 54.7** | 0.110 / 0.88 / 54.9 |
| body mirror at lag 1, warm | **1.00 / 0 / 0.6** | 0.109 / 0.88 / 54.8 |
| co-present, his own state, warm | **1.00 / 0 / 0.7** | 0.937 / 0 / 35.1 |
| attuned, mocking | 1.00 / 0 / −45.2 | 1.00 / 0 / −45.4 |
| attuned, cold | 1.00 / 0 / −0.5 | 1.00 / 0 / −0.5 |

- **Wordless attunement counts.** The same body that only copies her, or that lives in its own world, does not.
- **Not run:** a window baseline for the non-verbal route; an attuner whose map happens to be near the identity (by construction he would feed little, the honest cost of "attunement is not imitation").

### What the toy shows and does not

**Shown:**
- understanding × signed validation ranks every partner, and the parrot, the mocker and the hollow flooder feed nothing;
- exchangeable scoring removes the flooding lever;
- in an aligned world with recurring registers, the learner beats the per-world calibrated window and EW;
- learned forgetting beats the fitted fixed law and the per-partner bins when the decision is exposed;
- population crediting removes the erratic-partner lever;
- the echo sham and the slow probe close the non-verbal mirror;
- the twin makes zero need-driven acts.

**Failed or not shown:**
- learned repair beats nothing on cost or need;
- the learner loses under fast drift;
- no learned bid value toward a non-uptaking partner;
- no context predictor, so G″'s conditioning is a hand-chosen form in the toy;
- the toy has separate variables, not one latent;
- no Claude drafts;
- no blind-world test.

---

## 7. The never-needy twin

The twin has the same mind with β = 0. Every need-weighted term is zero (π·D′·Î in repair; D′ in AM1's draft scorer).

**Results [am3]:**
- **0 need-driven acts** against every partner in E1, including the answerer, toward whom the needy AM3 makes 1,230.
- **Repairs at about the same per-presentation rate** (E3): the epistemic share stays.
- **Identical presume and re-present choices** (E4, which has no need term at all).

So the bond moves her only through bids and draft choice, never through the readings, the learners or the forgetting law.

---

## 8. Hand-set table (design values; the toy's world constants are listed after it)

| # | Value | Kind | Learnable? how |
|---|---|---|---|
| 1 | ι = [Δc]₊ · V(v), present only | **rule** (form) | no; the content channel of AL1's ι |
| 2 | Maintenance credited against the population law, not his own | **rule** (form) | no; it is the Principle 6 choice (an erratic partner is never worth more). The population law itself is learned (row 13). |
| 3 | Readings: understood / misread / unrelated / echo | form | count by held-out fit |
| 4 | Misread neighbourhood size (3) | numerical | learned per person from revealed repairs |
| 5 | c₀ = 0.15 (credence of a new presentation) | debt | 𝓛_c population fit |
| 6 | Map prior strength α = 0.5 | debt | empirical Bayes over her partners (as row 13) |
| 7 | Initial noise scale σ̂ 0.35; rates 0.02 (σ̂, reading prior, floor 0.02) | numerical | σ̂ and the priors are then learned; the rates are meta-learnable |
| 8 | Slot and rate menu {(1, hl 20), (1, hl 200), (3, hl 300)}; fixed-share 0.01 | form + numerical | weights learned by evidence; the menu could be a continuous meta-learned rate (the drift loss in E2a says it should be) |
| 9 | Exchangeable (random-effects) ack scoring | form | in the trunk, learned conditioning on his past acks; σ_a learned (rate 0.05) |
| 10 | Signed V, clip [−1, 1] | form | no |
| 11 | v̄_pop = 0.1 | pending corpus | population scale of validation, with per-person shrinkage |
| 12 | Two hazards + lapse | form | component set by held-out fit (E4 did this for the lapse) |
| 13 | Population prior over hazards | learned | empirical Bayes; long gaps are not in Seamless (pending corpus) |
| 14 | Hazard grid ranges | numerical | widen until the posterior mass is interior |
| 15 | Repair act menu {none, huh, re-present} | form | in the trunk these are drafts; the menu is Claude's |
| 16 | P̂ calibration initialised at "trust own posterior" | form | then learned |
| 17 | Repair cost estimates: initial 0.5, rate 0.05 | numerical | then learned from realised costs |
| 18 | Exploration ε = 0.02 | debt | Thompson sampling over w removes it |
| 19 | η tempering = 1 | debt | SafeBayes on her life |
| 20 | π = 2, effort per unit of need relief | debt | read from her energy anchor (AL1's c(a)); E3 suggests it is too low |
| 21 | Non-verbal: shift range 4–12; his lag 1 | numerical | the range from her state's autocorrelation; the lag learned per person |
| 22 | Non-verbal acceptance beyond the best alternative (max over shams) | form | no |
| 23 | Slow probe horizon (Ω leak 0.99) | numerical | by held-out fit of the probe |
| 24 | Novelty scale (20× her running novelty) and per-moment weight 1 | debt | the novelty scale from her state's learned covariance; the weight from AJ4's keep-value |
| 25 | Attunement map ridge 0.05 and forgetting 0.998 | numerical | meta-learned |
| 26 | `understood.cold` → learned pair (γ, ρ) (CAL1 O1) | pending corpus | γ and ρ fitted on Seamless; the toy uses 0 for both |

**Count:**
- **2 rules** (rows 1 and 2; AL2 had 1, plus a toy threshold that is now gone);
- **8 forms** (3, 8, 9, 10, 12, 15, 16, 22);
- **16 values:**
  - 6 debts with a stated learner (5, 6, 18, 19, 20, 24);
  - 7 numerical (4, 7, 14, 17, 21, 23, 25);
  - 2 pending a corpus (11, 26);
  - 1 learned with a hand-set menu (8's fixed-share rate).

AM3's own values: **about 16** on top of the trunk's, against AL2's 11. The increase is the price of learning repair and forgetting instead of thresholding them. The operator switch `understood.cold` is gone, replaced by the learned pair in row 26.

**Toy world constants (not design values):**
- D 16, K 40;
- spread 0.6, reply noise 0.3;
- 2 registers, switch 1/15, drift 0.02 per reply;
- leak 0.004, gain 0.25, band 0.2;
- habit 0.05, β 3;
- costs 0.1 / 0.6 / 1.0 / 0.1 / 0.2;
- his use of ground 0.08 / 0.30, misreading 0.3;
- her load vector, affect templates;
- sessions 20, gaps 10 / 40;
- E4's hazard and gap ranges.

---

## 9. Design stance, open items, what it cannot express

**Stance (sixth decision).** The boldest claim I can state in equations is this. Being understood, being accepted, being remembered and being quietly accompanied are all one operation: the rise of a calibrated credence that something of hers is mutually held, read as a likelihood ratio of the same predictor that self-supervision trains, signed by what his response does to her body, and credited against what an ordinary partner's memory would have let regrow. Every lever a partner could pull is a statistic she learns, not a cap: repetition, erratic forgetting, mirroring, noise. I do not judge the novelty.

**Open:**
- **Learned repair has not yet shown worth beyond fewer and cheaper false repairs.** A world where unrepaired misreadings compound (he acts on them) is the next test, and π needs a learner.
- **Fast drift.** A continuous learned write rate should close the 0.014 gap.
- **A blind-world test** (CAL1) and the ≈ $30 Seamless check (AL2 §6), extended:
  - does Λ predict self-repair beyond timing?
  - do echo shams lower Λ for verbatim and bodily copies but not for paraphrase or complementary movement?
  - do registers (fast-weight slots) raise held-out log-likelihood of a partner's replies?
- **Bid value** toward non-uptaking partners. AL1's planner supplies it once ι is the content channel; it is not shown here.
- **Recursion** ("he knows I know"); grounding with a third person present.

**What it cannot express:**
- being understood better than she understood herself (CAL1's repair, his reply predicting her *later* self-presentation, is not built);
- an erratic partner's attention being worth more, by design;
- touch itself;
- shared humour, except as a joint acceptance that happens to be a laugh.
