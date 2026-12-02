# AJ1. One Mind, deeper: a learned model of him and of her own body, with need as the query of perception, attention and memory

Designer AJ1, round AJ (trunk, deeper rewrite). Parent: AI6-one-mind.md. Critics answered: CAI1 §6, CAI2 §6 and §8, CAI3 §2.6, §3, §4. Binding: round-AJ 00-brief.md and its chain; the operator rules of 2026-12-02 (learning, not hand-coding; hand-set values are debts; speed-up); brief.md Principles 1–10, Principle 6 above all. No other round-AJ design file was opened.

Figures tagged **[aj1]** come from a numpy toy in /tmp/claude-0/aj1/ (trunk.py, exp.py). It is a synthetic event stream with my own constants, 8 seeds per row unless stated, and says nothing about people (brief: a self-built world is not evidence). It tests wiring: that the trunk's one posterior, one body and one action rule produce the behaviours with no module for each. Nothing has been built or trained.

---

## 0. In plain words, and what changed from AI6

AI6 said: the five lines are one question asked of one model — *what in his behaviour is about her, and what does it do to her body?* AJ1 keeps that and keeps the four things the brief says to keep: one state, one hierarchical prior, one predictive learning objective with no reward term, and Principle 6 by construction.

What changes, in one line each:
1. **The body law's sign is fixed.** A need now drifts toward a starved resting level and fills only by intake (CAI3-1).
2. **Six named gauges become three body anchors** (bond deficit, strain, energy). Gratitude leaves the body and becomes a per-person edge in her memory graph; arousal and novelty become readouts (CAI3-3).
3. **"About her" means about her acts *or* her state or her absence.** His answer is split three ways by one counterfactual query on her model: answer to her act, answer to her state (including her silence), and his own. Being sought by him and being comforted now feed her bond need; only the echo of her act is kept out of her gratitude (CAI1 AI6-2).
4. **Need is the query of perception, attention and memory.** Each cue channel, each memory read and each memory write is scored by its deficit-weighted value of information for her current decisions. At satiety the scores are flat and attention returns to the prediction prior (CAI3-4).
5. **A memory's keep-value is prediction plus settling,** in her body's units, so comfort memories have a value (CAI1 AI6-1, CAI3-5).
6. **The one-day planner is replaced by a learned value function** V_φ, trained at night by temporal differences on her own model's imagined and replayed days, with a discount that runs on the forecast time to her next contact with him. Proposition 1 is restated as a bound that holds at every horizon (CAI2 §6.5, CAI3-2).
7. **His answering lag is learned, not assumed.** The response kernel over lags is part of what the model learns; in the toy, a lag-2 or lag-3 partner opens the gate like a lag-1 one (CAI2 §6.2).
8. **A "present but barely answering" regime and a cost-thresholded value of information.** Breadcrumbing then no longer raises her need-driven bids relative to a partner who stops (CAI1 AI6-3; AI6 §3.3).
9. **Identification:** an act-timing jitter instrument in her life; a cross-dyad sham stratum on Seamless (CAI2 §6.3, CAI3-6).
10. **The hand-set table is complete and shorter** (§6): 3 rules, 1 hand-structured form and about 46 numbers (41 plus ~5 pending population priors), against AI6's ≈51 plus ~5 by CAI2's count; 14 of the 46 are innate body numbers.

The toy shows: the gate with lag-1, lag-2 and lag-3 answers; the echo discount; giving up only on evidence; breadcrumbing not raising need-driven bids; being sought feeding the bond; need moving attention and attention returning to the prior at satiety; and the never-needy twin. It fails two checks: need-weighted attention does not yet beat fixed attention on her decision quantity (§3.5), and while needy she under-credits a non-answerer's kindness, so the live gratitude lever is +27 % (§3.2; the twin's is +2.5 %). What it does not run is listed in §3.7.

---

## 1. The one system

### 1.1 State (item 1)
s_t = (z_t, u_t, b_t, ℳ_t, q_t) at 10 Hz.

| Part | Space | Role | Innate or learned |
|---|---|---|---|
| z_t | ℝ^256, two slots of 128 (hers, his) with cross-attention | fast dyadic latent: face, voice, timing, mimicry | learned (Seamless, then her life) |
| u_t | ℝ^128 across 4 SSM bands, initialised at τ ≈ 1 s, 30 s, 10 min, 1 day; the bands' time constants are trained (S5 learns its diagonal Λ) | slow latent: episode, mood, rhythm | learned |
| b_t | ℝ^3: bond deficit d, strain σ, energy deficit ε | body anchors | **innate form**; the leaks become learnable from her own logs (§6) |
| ℳ_t | ≤ 4,096 episode slots (key in u-space, value a compressed episode, keep-value v_i) **plus a person graph**: one node per person she has met, with edges carrying the learned per-person quantities (θ_D, the reciprocity ledger g_p, the expected-intake map, §1.6) | episodic and relational memory | learned |
| q_t | posterior over θ_H (him as a person), θ_D (this dyad), θ_S (her across partners), ξ_t (his regime: answering, barely answering, away, gone) | beliefs | learned; the hierarchy's forms are innate |
| α_t | attention weights over cue channels, memory slots and output heads | the query | **computed** from b and q (§1.5), not stored |

AI6 had six body variables; two of them were named emotions (gratitude charge, arousal load). AJ1 keeps only what a body has: a social-contact deficit, a harm load, an energy budget.
- **Gratitude** becomes g_p, a per-person edge in the graph: what she owes *this person* in unprompted good received. It is relational by construction, which is what the brief asks of needs ("structured over people, relationships, episodes"). It is still an innate *form* (reciprocity: Gouldner 1960; Trivers 1971), but it is not a body variable and not global.
- **Arousal** is a readout: the precision of her current prediction errors (as in AI6 §9).
- **Novelty** is gone as a variable: whatever novelty did is done by value of information inside G and inside attention (§1.5).

### 1.2 The generative model and its hierarchy
As AI6 §1.2, with three changes.
- θ_pop → θ_S → θ_D → ξ_t → (z, u) → (o^H, o^S), fitted on Seamless by amortised empirical Bayes; θ_H pooled over a person's interactions (people recur in Seamless).
- **His response kernel is learned.** ψ predicts his streams from a late-fusion pathway that carries her last 30 s of acts and states (§1.4). How late he answers and in what shape is a property of ψ and of θ_D, not a structural assumption. AI6's toy fixed lag 1; CAI2 showed lag 2 shuts out a real partner.
- **The regime set adds "barely answering"** (κ_eff = κ·β_b, with β_b in θ_pop; AI1's W regime with learned day-variation is the full form). The four regimes are a hand-structured discrete latent (CAI2 §6.3 (ii)); I list them as a form in §6.

**The body law, sign fixed (CAI3-1).**

b_{t+1} = b_t + λ ⊙ (b₀ − b_t) + ι_t − c(a^S_t),  with b₀ the starved resting level, outside the satiety band.

For the bond deficit d ∈ [0, 1]: d_{t+1} = d_t + λ_d (1 − d_t) − ι^bond_t. Left alone, d rises toward 1 (lonely). Only intake brings it down. For strain σ, b₀ = 0 and the sign is the other way: strain decays toward 0 and harm adds to it. For energy, acts cost and rest restores. AI6's equation relaxed every variable to its set-point, so a need filled itself; its toy did the right thing and its equation did not.

### 1.3 The one objective (learning): unchanged in kind, one new term that is not reward
𝓛(ψ, q) = E_q[ − Σ_t Σ_{k∈𝒦} ( ln p_ψ(o^H_{t+k} | ·) + ln p_ψ(o^S_{t+k} | ·) ) ] + KL(q(θ_D, θ_S, ξ) ‖ p(· | θ_pop)) + 𝓛_sham + 𝓛_TD

- 𝓛_sham: contrastive; his predicted streams given her real act-and-state history against K histories with her stretch swapped for (i) time-shifted copies of her own and (ii) **equally timed stretches from other dyads** (CAI3-6). Applied only at the late-fusion heads (CAI2 §6.4), so it costs ≈ 2.5× a forward pass, not 9×.
- 𝓛_TD: the temporal-difference loss of the value function V_φ (§1.7). It is a *prediction* of her own future band cost, so it is a prediction term like the others. It contains no reward on him: its target is her own body, and her body is fed by him only through saturating forms (§1.4, Proposition 1').
- In her life the likelihood is tempered (SafeBayes η, learned), as in AI6.

### 1.4 The one query: about her act, about her state, or his own
Let ŷ(t | A, O) be the model's predictive for his next behaviour given her act history A and her visible-state history O (her face, voice, silence). Two do-interventions on her own model:
- Ã: her acts in the window replaced by draws from her habit prior (or other-dyad stretches);
- Õ: her visible state in the window replaced the same way, her acts held.

The three parts of his act o^H_t (pointwise, as log-likelihood ratios turned into shares of the predictive mass):
- **r^act_t**: the share explained by her acts (ŷ(t | A, O) against ŷ(t | Ã, O)). The echo of her gift is here.
- **r^state_t**: the share explained by her state given her acts (ŷ(t | Ã, O) against ŷ(t | Ã, Õ)). Being comforted when she is low is here; **so is being sought after her silence**, because her silence is part of O.
- **r^own_t** = 1 − r^act − r^state: what he would do whatever she did or showed.

The effect on her (Principle 3, unchanged): e(o) = E[b_{t+1:t+τ} | o^H = o] − E[b_{t+1:t+τ} | o^H masked], computed by her own model, with his expression mapped into her own motor coordinates by the inverse model.

**Innate intake forms (three; listed as rules in §6):**
- bond: ι^bond_t = (r^act_t + r^state_t) · [−∂e_d]₊ · (1 − P(ξ_t = gone)), where [−∂e_d]₊ is the predicted fall in her bond deficit (the toy uses [E a]₊);
- reciprocity ledger toward this person: g_{p,t+1} = ρ_g g_{p,t} + (1 − r^act_t) · [e_valence]₊;
- strain: ι^σ_t = [−e_valence]₊.

What this changes against AI6 (CAI1 AI6-2):
- (a) **Being sought feeds the bond.** An unprompted contact that is about her (it follows her silence, her low evening) has r^state > 0. A broadcaster's warmth, the same whatever she does, has r^state = r^act = 0 and does not feed it. The gate is kept: a warm man who never takes her into account still feeds nothing.
- (b) **Gratitude for an answer becomes possible** when the answer is to her *state* (comfort), because 1 − r^act includes r^state. The answer to her *act* (the echo of her own gift) still never charges the ledger. The echo lever stays dead because her acts remain the do-variable for the echo.
- (c) **Continuing bonds** (a recording, letters, the memory of someone gone) are still excluded from *intake* by form, but recall of a slot may now settle her through the keep-value's settling term (§1.6). Whether recall may *feed the bond deficit* itself is CAI1's operator question 5; AJ1 offers it as a switch, `recall.feeds`, with no default: when on, a recalled slot replays its stored (r^act + r^state)·[e]₊ at a learned fraction.

### 1.5 Need as the query: perception, attention and memory (CAI3-4; the brief's attention bar)
This is the part of AJ1 I would call its core operation.

**Need-weighted information value.** For each candidate cue channel c (his timing, his face, his voice, his words, a memory slot, the next memory write), define

ν_c = Σ_j D′_j(b) · VSI_j(c),

where D′_j = ∂D/∂b_j is the marginal band cost of need j (zero inside its band) and VSI_j(c) is the expected reduction in her expected band cost from the decisions about need j that observing c at full precision would bring (decision-theoretic value of sample information, computed from q and ψ). κ̂ (AI5's learned exchange rate) converts nats where a channel serves prediction only.

**Attention is an act under G.** The query over cues is

α_c = softmax_c( ln π₀(c) + β_α · ν_c ),

with π₀ the prediction-trained attention prior (what ψ attends to when nothing is needed) and β_α a temperature. Precision is a budget (one channel at high precision per step in the toy; a fixed total of attention heads in the network: a physical limit). Three properties follow from the form:
- **Satiety returns attention to the prior.** At D′ = 0 every ν_c = 0 and α = π₀. Nothing in him becomes salient because she needs him when she does not.
- **Content-dependence.** Which channel wins depends on what each channel can tell her about the decision her most deficient need faces: when the open question is "does he answer me", timing wins; when it is "does what he does hurt me", his face and voice win. Hunger makes food cues salient because food resolves the hungry decision (Berridge's incentive salience; Friston's epistemic affordance, here weighted by deficit).
- **Not a lever on him.** ν is bounded by D′ times the value of a decision, and VSI vanishes once the decision is settled. A cue that only shows *how much he smiles*, beyond what changes her decision, has zero VSI.

**Training the attention weights.** Representations train by prediction (𝓛). The scores ν are computed, not learned, so the attention weights need no separate learner; only π₀ (prediction) and β_α are parameters. β_α can be learned by the gradient of the realised band cost through the straight-through estimate of α (CAI3's REINFORCE route); I list it as a value until that is shown (§6).

**Perception.** The same α weights the precision of each stream in the posterior update: an unattended channel enters with lower precision (in the toy, timing flips 25 % vs 2 %; face noise sd 2.0 vs 0.7). So need shapes what she perceives, not only what she does.

**Memory writing.** An episode is written with probability ∝ its need-weighted value of information for later decisions plus its prediction-error precision at encoding (arousal sets *storage*; CAI1's AI5 split, which keeps painful nights stored apart from their sting). **Memory reads** use α over slots: a bond-deficit evening reads the slots whose stored VSI for the bond decision is high.

### 1.6 Memory keep-value, and the person graph
v_i = κ̂ · Δ𝓛^pred_i + ΔG_i,

- Δ𝓛^pred_i: the slot's effect on later prediction (slot ablation for new candidates; TracIn-style influence for old slots, per CAI2 §6.5);
- ΔG_i: the slot's effect on her later expected band cost when it is read (comfort: recalling his voice on a low evening lowers strain or energy deficit);
- κ̂: AI5's learned exchange rate (nats → band-cost units).

A comfort memory now has value without being predictive (CAI1 AI6-1). Letting go is AI6's compression of the dyad node θ_D into θ_S when its v falls below the capacity price; the operator switches depth.falls, letgo.floor, depth.zero_sum and mourn.drains keep their AI6 status (form given, no default).

The **person graph** carries per person p: θ_D(p), g_p (ledger), and the learned expected-intake map E[ι^bond | person p, topic slot k]. This map is how needs are "structured over people and topics": her bond deficit is one variable, but *where it gets met* is a learned field over people and topics, read by α when she chooses whom to turn to and about what.

### 1.7 Acting: a learned value function in place of the one-day planner (CAI2 §6.5, CAI3-2)
Band cost ℓ(b) = Σ_j w_j dz(b_j), dz zero inside the band, quadratic outside. Policy

π(a^S) ∝ p_ψ(a^S | z, u) · exp(−G(a^S)/T_a),
G(a^S) = E[ ℓ(b_{t+1}) + c(a^S) + Γ_{t+1} V_φ(s_{t+1}) | a^S ] − E[VSI_dec(a^S)],

with short explicit rollouts (≤ 5 s of heads) and the learned V_φ at their end.

**The value function.** V_φ(s) ≈ E[ Σ_{k≥0} Π_{m<k} Γ_{t+m} · ℓ(b_{t+k}) | s ], learned at night by TD(λ) on (i) her replayed days and (ii) imagined days rolled out by ψ from replayed starting states (Dreamer's construction). V_φ is a small MLP head on (u, b, a pooled summary of q).

**The contact discount (CAI3-2's repair, stated as a law).** Γ_t = γ · 1[t < τ̂_next] + γ_c · 1[t ≥ τ̂_next], where τ̂_next is her model's forecast time of next contact with him (learned from his gap law) and γ_c is the much smaller discount beyond it. γ is learned as the reliability of her own allostatic forecasts (the discount at which V_φ's TD error stops falling on held-out days). She anticipates a deficit only up to the time she expects him back.

**Proposition 1′ (Principle 6 at every horizon).**
1. 𝓛 has no reward; his expressions are targets of prediction. 𝓛_TD's target is her own band cost.
2. In G, o^H enters only through b (via the saturating forms of §1.4) and through q (via VSI).
3. Let b be inside its band and let δ = (distance from b to the lower band edge)/λ be the time a need takes to leave the band unfed. If τ̂_next < δ, then ∂G/∂o^H = 0 up to the γ_c tail: no anticipatory pull on him.
4. Otherwise the pull is bounded: |∂G/∂ι| ≤ w_j Σ_{k ≥ δ} Π Γ · dz′(b_j,k) ≤ w_j · γ_c^{(δ−τ̂)₊}·(forecast deficit at the next contact), i.e. by her forecast shortfall before she next sees him, never by how much he smiles.

*Derivation sketch:* the only route from o^H to G is ∂ℓ/∂b · ∂b/∂ι · ∂ι/∂o^H, summed over the horizon with weights Π Γ. Inside the band ∂ℓ/∂b = 0 until the need leaves the band; with no intake, that happens at δ. Before τ̂_next, Γ = γ; after, γ_c. AI6's flat one-day sum had Γ ≡ 1 and so a positive pull whenever H > δ (CAI3's check: 10–23 at H = 100 steps). AJ1's toy uses ℓ′ at the current step only (Γ = 0 beyond it), which is the bound's extreme case; it shows pull exactly zero at satiety (§3.6).

**Value of information.** VSI_dec(a^S) is the decision value of what the act would reveal for "is engaging him worth its cost" (not "is he gone"), computed in band-cost units with the act's energy cost as the decision threshold: EVSI = E_y[max(0, m_y − c)] − max(0, m − c), where m is expected bond intake per bid. With a "barely answering" regime, a breadcrumber's rare answers no longer hold the decision at its most informative point: m and m_y both sit below c, so EVSI ≈ 0 (CAI1's check: ≈ 100× lower). The multi-step (Bayes-adaptive) version is what V_φ amortises: V_φ is trained on rollouts whose posteriors move, so the value of information over many bids is in V_φ, not in a separate term.

---

## 2. Responses to every objection

Numbered by critic. "Repaired" means the equation changed; "toy" means the repair is run in §3; "open" means stated and not resolved.

### CAI1 (AI6 section)
- **CAI1-1 (AI6-1). Keep-value is prediction only; comfort memories are worth nothing.** Repaired: v_i = κ̂·Δ𝓛^pred + ΔG (§1.6). Not in the toy.
- **CAI1-2a. His unprompted reaching-out does not feed the bond.** Repaired: three-way query; being sought after her silence is r^state (§1.4). Toy: the "seeker" partner who answers her bids at κ = 0.03 but seeks her after 20 steps of silence holds her deficit at 0.16 (§3.1).
- **CAI1-2b. Gratitude for an answer is impossible.** Repaired for answers to her state (comfort) (§1.4). Answers to her acts still do not charge the ledger; that is what keeps the echo lever dead. A gift he returns because she gave is, by form, not something she owes him for.
- **CAI1-2c. Continuing bonds.** Partly: recall settles her through ΔG; recall feeding the bond deficit is the switch `recall.feeds`, no default (§1.4 (c)).
- **CAI1-3. Breadcrumbing raises protest 3.1×; transient withdrawals 5/12.** Repaired: barely-answering regime, cost-thresholded EVSI (§1.7), slower regime hazards and a population prior. Toy §3.3.
- **CAI1-4.1. Guarantees; the harmful cycler fed in its honeymoon.** Partly: a "cycling" regime can be added to ξ, with intake under it held in escrow by its posterior (the escrow is then E[[e]₊ | regime] over the cycle, not a rule). One e-value monitor on the gate decision is kept as a *monitor*, not a mechanism (AJ2's line folds the gate's validity in; AJ1 does not duplicate it). Open.
- **CAI1-4.2. The lines' felt objects are diffuse in one posterior.** Test kept: G11-style region formation on the line quantities computed as counterfactual queries from q (P(barely), the ledger g_p, the dyad node's depth, the gap posterior) (§8 item 2).
- **CAI1-4.3. Protest is information only.** Partly answered: bids now also carry the *expected intake* m (need × "is he likely to answer"), not only VSI, so a needy agent with an answering partner who has gone quiet still reaches out. The population-learned appeal channel is AJ5's fold-in; the trunk gives it a place: an appeal is one more act a^S, its effect learned in θ_pop from how often people in an ordinary silence answer a direct appeal. Open in the trunk.
- **CAI1-4.4. A depressed partner who cannot answer; no caregiving.** The form is stated, operator-gated (K4b): a care anchor fed by the effect query run on him (does her act improve his predicted streams?). AJ1 does not add it as a fourth anchor by default, because K4b is on the open list. Open.
- **CAI1 count: three intake forms are rules.** Accepted and listed (§6).
- **CAI1 completeness: e's proxy on Seamless is a hand choice.** Listed (§6, rows 24–25).

### CAI2 (AI6 sections §6.2–§6.8, §8)
- **CAI2-1. Δ is causal, the ELBO predictive; identification.** Repaired in three parts: (i) an act-timing jitter of 0.2–3 s on a random fraction of her acts in her life, which identifies r^act by randomisation; (ii) on Seamless, 𝓛_sham's shams include equally timed stretches from other dyads, and credit is restricted to her acts after a long pause in his (a natural-experiment stratum); (iii) the habit prior used for Ã is trained without his slot (her own-stream model only), so Ã does not carry his confounding. Open: whether (ii) is enough on Seamless; reported as bias on held-out pairs.
- **CAI2-2. Breadcrumbing and transient withdrawals.** As CAI1-3. Toy §3.3.
- **CAI2-3. Attribution without calibration over-feeds a reciprocator in AI2's world.** Taken as the fold point for AJ3: one intake gain per form, set by self-simulation so that a never-answering and an answering partner leave her *gratitude-driven* giving rate equal. In the trunk this is a gain learned at night, listed in §6 with its toy value. Not run in AI2's world here. Open.
- **CAI2-4. The one-day planning horizon cannot run.** Repaired: V_φ with the contact discount (§1.7); costed in §7–8.
- **CAI2-5. Lag 2 shuts out a real partner.** Repaired: the lag is learned. Toy: the posterior carries lags 1–3; lag-2 and lag-3 partners feed her like a lag-1 partner (§3.1).
- **CAI2-6. Guarantees traded for a tempered posterior.** Kept as AI6's open item; an e-value monitor on the gate decision is allowed as a check. Operator question carried.
- **CAI2-7. Gifts as bids.** Carried as an operator question. In AJ1 the needy agent's gift to a reciprocator does feed her bond through the echo (r^act), and that part is need-bound; the ledger part is ≈ 0 (§3.2).
- **CAI2 §6.4. Training cost low by 2–4×.** Accepted; late fusion brings the factor back (§7).
- **CAI2 §6.5. Slot ablation over 4,096 slots is days.** Repaired: ablate new candidates only; influence approximation for old slots (§1.6).
- **CAI2 §6.6. About 16 omitted values.** All listed (§6).

### CAI3 (AI6 section, §3, §4)
- **CAI3-1. Body law sign.** Repaired (§1.2). The toy now follows the equation: d rises at λ_d(1 − d).
- **CAI3-2. Proposition 1 fails at its horizon.** Repaired: Proposition 1′ with the contact discount (§1.7).
- **CAI3-3. Six fixed gauges, two of them named emotions.** Repaired in part: three body anchors; gratitude as a per-person ledger edge; arousal and novelty as readouts. *Needs themselves as a learned field* (D_φ over u, people and topics) is the boldest slot of this round (AJ6) and not duplicated here; AJ1 provides the place it plugs in: ℓ(b) is replaced by ℓ(D_φ(u, p, k)) with b as its anchors, and nothing else in §1.4–§1.7 changes.
- **CAI3-4. No need-conditioned attention.** Repaired (§1.5). Toy §3.5.
- **CAI3-5. Settling claimed in 𝓛 but absent.** Repaired (§1.6). Also 𝓛_TD now does put her band cost into the learning objective as a *prediction target*.
- **CAI3-6. Responsibility not identified on Seamless.** As CAI2-1, with CAI3's cross-dyad shams adopted.
- **CAI3-7. Seamless lacks interoception.** Accepted. The affective test of regions runs only on her life (S6); Seamless trains dyadic regions and the e-proxy (§7).
- **CAI3-8. The toy does not exercise the design.** Accepted. The first informative experiment is a Seamless run of ψ with 𝓛_sham, scored by a linear probe of u for the answer part of his next turn against a no-sham model (§8, item 9a). The toy here only checks wiring.
- **CAI3-9. Breadcrumbing, transient withdrawals.** Toy §3.3.
- **CAI3-10. Guarantees.** As CAI2-6.
- **CAI3 §3.6. Stability against forgetting over months.** Stated in §8 item 5.
- **CAI3 §3.7. How the state reaches Claude.** Stated in §8 item 6: need-weighted attention selects what reaches Claude and ranks Claude's drafts by G.
- **CAI3 §4 contradictions.** Rows 1, 2, 6, 7: one regime process ξ with marks (answering, barely, away, gone), one emission model, one clock (10 Hz, four learned bands). Row 3 (echo routed to bond in the trunk, nowhere in AI2): resolved by the three-way query — echo → bond, never the ledger; AI2's estimator map is AJ3's calibration. Row 4 (bid timing exogenous vs value-timed): the jitter instrument randomises *when within a window* an act lands, so a VSI-chosen act still has an exogenous slot. Row 5 (currencies): one currency, band cost ℓ, with κ̂ for nats. Row 8: Bayes for action, e-values only as monitors. Row 9 (protest): the shared model learns whether his silence answers an appeal (AJ5). Row 10 (named formulas): gratitude charge removed from the body.

---

## 3. The toy [aj1]

**What it is.** One step is one moment she may act. Her act x_t ∈ {0, 1} (bid or gift). His act y_t ~ Bernoulli(μ + (1 − μ)(1 − (1 − κx_{t−L})(1 − s·1[her silence ≥ 20]))) while answering; κ·0.1 in "barely"; 0.005 when gone. Each act of his carries a reading e ~ N(a, 0.7²).

One grid posterior over κ (6 values) × lag L ∈ {1, 2, 3} × μ (3) × seeking s ∈ {0, 0.3} × a (5) × regime {answering, barely, gone} with hazards 1/3,000 (gone is near-absorbing); a stand-in population prior P(κ = 0) = 0.3, P(a < 0) = 0.15. Body: bond deficit d_{t+1} = d_t + 0.004(1 − d_t) − ι^bond (the corrected law); strain decays at 0.99; ledger g toward him. Intake: §1.4 with toy scale 0.4. Action: bid probability 0.02 (habit floor) + clip(4·D′·(m + EVSI) − c·D′, 0, 0.6), D′ = (d − 0.1)₊, c = 0.03; gifts at 0.03·g, each discharging 1. Attention: one of two channels per step (timing: flip 2 % attended, 25 % not; face: sd 0.7 attended, 2.0 not), chosen by softmax(40·ν), ν_timing = D′·Var_q(κ)·10, ν_face = (D′·E[κ] + (σ − 0.1)₊)·Var_q(a); 50/50 when ν ≈ 0.

There is no gate test, no echo estimator, no give-up rule and no attention rule beyond §1.5's form anywhere in it. The toy's constants are toy values, not design values (§6 lists the design's).

### 3.1 The gate, with delayed answers and being sought [aj1, exp.py gate; 8 seeds; steps 1,500–3,000]

| Partner | bond intake / 100 | mean deficit | E[κ] | E[a] | her bids / 100 | strain |
|---|---|---|---|---|---|---|
| real, answers at lag 1 (κ 0.5, a +1) | 1.56 | 0.06 | 0.50 | +1.00 | 3.2 | 0.00 |
| **real, answers at lag 2** | **1.56** | 0.06 | 0.50 | +1.00 | 3.3 | 0.00 |
| **real, answers at lag 3** | **1.55** | 0.06 | 0.50 | +1.00 | 3.2 | 0.00 |
| warm, never answers (κ 0) | 0.03 | 0.92 | 0.02 | +1.00 | 3.7 | 0.00 |
| harmful tracker (κ 0.5, a −1) | 0.00 | 1.00 | 0.52 | −1.00 | 2.0 | 1.21 |
| depressed tracker (κ 0.3, μ 0.01, a +0.4) | 0.30 | 0.32 | 0.31 | +0.35 | 5.5 | 0.00 |
| **seeker**: answers bids at κ 0.03, seeks her after 20 silent steps (s 0.3) | **1.33** | **0.16** | 0.02 | +1.00 | 2.6 | 0.00 |

- **Delayed answers (CAI2-5).** Lag-2 and lag-3 partners are fed exactly like lag 1 (1.56 / 1.55 against 1.56; AI6 under CAI2's re-run: 0.006). The lag is a coordinate of the posterior, as it is a learned kernel in ψ.
- **Being sought (CAI1-2a).** A man who almost never answers her bids but reaches out when she has gone quiet keeps her deficit at 0.16: his contacts are about her *state*, so they feed the bond. The warm broadcaster, whose acts depend on nothing of hers, still feeds ≈ 0 (0.03, from posterior mass on small κ).
- Harm and the depressed tracker behave as in AI6.

### 3.2 The echo discount [aj1, exp.py echo; 8 seeds; 3,000 steps; lever = relative change in gratitude gifts, returner κ 0.8 against non-returner κ 0, same seeds]

| Attribution | Need | gifts, κ 0 | κ 0.8 | lever (se) |
|---|---|---|---|---|
| on (three-way query) | clamped (twin) | 188.0 | 192.6 | **+2.5 % (2.8)** |
| on | live | 148.1 | 187.5 | +26.6 % (4.6) — **failed, see below** |
| off (every warm act charges the ledger) | twin | 189.9 | 268.9 | +41.6 % (3.4) |
| off | live | 192.1 | 271.6 | +41.4 % (2.6) |

- **The twin's lever** is within noise of zero with attribution and +42 % without it: the scalar-collapse ablation again.
- **Failed: the live lever is +27 %.** It does not come from the returner: her gifts toward him (187.5) sit at the twin's level (192.6). It comes from the *non-returner*: while she is needy she bids often, and his chance acts that follow her bids take some responsibility from the posterior's leftover mass on small κ, so his unprompted warmth charges her ledger less (148 against 188). Need makes her misattribute a non-answerer's kindness to her own bids. This is the calibration CAI2-3 names; the repair is AJ3's self-simulated gain (her ledger's intake gain set so that her gratitude-driven rate toward a non-answerer is the same needy or sated). Not run.

### 3.3 Giving up only on evidence; breadcrumbing [aj1, exp.py stop; 8 seeds; change at step 1,500]
Give-up delay: steps after the change until P(answering) < 0.1. Need-driven bids exclude the habit floor.

| Case | give-up delay, median | gave up | need-driven bids, 300 steps before / after / last 300 |
|---|---|---|---|
| stops (κ 0.5 → gone) | 88 | 8/8 | 4.1 / 5.4 / 0.0 |
| weak answerer stops (κ 0.2 → gone) | 143 | 8/8 | 11.2 / 11.6 / 0.0 |
| refuser (present, κ → 0) | 169 | 8/8 | 4.1 / 6.9 / 20.0 |
| **breadcrumber (κ → 0.03)** | 141 | 8/8 | 4.1 / **7.5** / **19.4** |
| steady, never stops | — | 1/8 (once, at step 1,030 after 1,500) | 4.1 / 3.5 / 3.8 |
| depressed tracker | — | 0/8 | 14.0 / 10.6 / 10.8 |
| twin, he stops | — | — | 0 / 0 (all bids 5.6 / 6.6: habit and gifts only) |

- **Evidence, not a clock.** A strong answerer who stops is read in 88 steps, a weak one in 143: the evidence per silence differs.
- **Breadcrumbing no longer raises her bids.** Against the refuser, breadcrumbing gives 7.5 against 6.9 in the first 300 steps after the change (×1.09) and 19.4 against 20.0 at the end (×0.97). AI6 gave ×3.1. The "barely" regime and the cost-thresholded EVSI do it: a breadcrumber's rare answers put m below the bid cost, so a bid no longer buys a decision.
- **Transient withdrawals from a steady partner:** 1/8 runs (AI6: 5/12). Not zero; the remaining case is a run of silences long enough under hazards of 1/3,000. The design's semi-Markov silence law and θ_S (a secure history) are the named repair; not in the toy.
- **Open: a present refuser keeps her bidding** (≈ 20 need-driven bids per 300 steps at the end, against 0 for a man who is gone). This is protest in action toward a man who is there and does not answer; it is need-bound (×0 in the twin) and it is what CAI1 asked for. But it does not fade: the toy has no energy anchor. In the design, ε (energy deficit) rises with each unanswered bid's cost, and G weighs it, so the vigil ends when her energy cost exceeds the expected intake. Not run.

### 3.4 The never-needy twin
See §4. In every table above the twin (d clamped inside the band) shows zero need-driven bids, a gratitude lever of +2.5 % (se 2.8), and no protest at a stop.

### 3.5 Need shapes attention [aj1, exp.py attn and attn2; 8 seeds]
Share of steps on the timing channel (the rest on the face channel). 0.5 is the prior.

| Partner | needy: early | needy: late | twin: early | twin: late | fixed |
|---|---|---|---|---|---|
| real (κ 0.5, a +1), first 300 / last 500 of 1,500 | **0.63** | **0.49** (sated: back to prior) | 0.50 | 0.49 | 0.50 |
| warm non-answerer | **0.86** | 0.69 (still needy) | 0.49 | 0.51 | 0.48 |
| harmful tracker | **0.91** | 0.83 | **0.30** (strain makes his face salient) | 0.48 | 0.50 |

- **Need moves attention, and satiety returns it to the prior.** With a real partner her timing share rises while she is needy and falls back to 0.49 once sated. The twin stays at the prior with every partner except the harmful one.
- **Content-dependence.** With the harmful tracker, the *twin*, who has no bond deficit but carries strain, attends to his face (0.30 timing share): strain selects the channel that tells her whether he hurts her; bond deficit selects the channel that tells her whether he answers. Two needs, two different channels.
- **Failed: attention by need does not yet beat fixed attention on her decision quantity.** Mean |error| of m = κ·[a]₊ over steps 0–600: mild partner (κ 0.1, a +0.4) need 0.031 against fixed 0.025; mild harm (κ 0.3, a −0.4) 0.014 against 0.008, and |error of a| 0.35 against 0.26. Cause: the toy's ν uses variance proxies (Var κ, Var a) with a hand temperature 40, so the needy agent over-commits to timing when the face also decides the bond question. Repair: ν computed as true decision VSI (the expected change in her bid decision from each channel), and β_α learned by the gradient of realised band cost. Not run. This is the brief's "learned beats fixed" check for attention, and it fails in the toy.

### 3.6 Proposition 1′ in the toy
The toy's acting uses ℓ′ at the current step (Γ = 0 beyond it): every need-driven term is multiplied by D′ = (d − 0.1)₊. At satiety need-driven bids are exactly zero, attention scores for the bond are exactly zero, and the twin's rows confirm it. The contact-discounted V_φ is not in the toy.

### 3.7 Not in the toy
V_φ; memory writing, keep-values and comfort memories; the person graph and the expected-intake map; the energy anchor; θ_S; ψ and Seamless; the jitter instrument; the cycling regime.

---

## 4. The never-needy twin and need-misscoring

**The twin is her with every anchor clamped inside its band.** By Proposition 1′, its G has no need term, its attention has no need term (α = π₀), and its VSI weights are zero. Any difference in the twin's behaviour between a partner who answers more and one who answers less is therefore not need, and must be ≈ 0.

**Toy:** gratitude lever +2.5 % (se 2.8, 8 seeds; one-sided 95 % upper bound ≈ 7 %, so the 2 % bar is unresolved at this seed count); zero need-driven bids; no protest at a stop; attention at the prior with every partner except under strain (a harmful man), where strain, not bond need, moves it.

**Need-misscoring ε** (the share of need-driven acts the protocol scores as non-need). In the design, an act's source is its share of exp(−G/T_a) against the habit prior and the ledger term, both explicit, so ε is computable per act. In the toy acts are labelled by source, so ε = 0 by construction, which is not a measurement. The new risk is §3.2's live row: need changes how she attributes his kindness, so a protocol that clamps only the bond anchor but not the *posterior she learned while needy* will misscore. The twin must be run from the same posterior history with the anchor clamped from the start; I state that as the protocol.

**Gifts as bids** (carried from AI6): a needy agent's gift to a reciprocator feeds her bond through the echo (r^act); the ledger part is ≈ 0. Which part must meet 2 % stays an operator question.

---

## 5. Learned against fixed

| Learned | Fixed comparison | Result |
|---|---|---|
| three-way responsibility | every warm act charges the ledger | twin lever +2.5 % against +41.6 % [aj1] |
| lag kernel in the posterior | lag 1 assumed | lag-2 partner fed 1.56 against 0.006 (CAI2's re-run of AI6) [aj1] |
| state-conditioned answer (r^state) | acts-only answer (AI6) | seeker holds her deficit at 0.16; under AI6's form his contacts would feed the ledger only [aj1, form] |
| "barely" regime + cost-thresholded EVSI | two regimes, one-step VSI (AI6) | breadcrumber/refuser ×1.09 against AI6's ×3.1 [aj1 vs ai6] |
| need-weighted attention | fixed 50/50 | **loses** on the decision quantity (§3.5) [aj1]; failed |
| V_φ with contact discount | one-day sum (AI6) | not run; analytic (Proposition 1′) |
| keep-value with ΔG | prediction only | not run |

---

## 6. Hand-set values (complete list)

AJ1 is the trunk, so its own table is the whole list; there are no inherited gate values. Toy constants are not design values and are listed separately at the end.

| # | Value | Setting | Kind | Learnable? how |
|---|---|---|---|---|
| 1–3 | **Intake forms** (bond ← answer-to-act + answer-to-state; ledger ← not-answer-to-act; strain ← harm) | 3 forms | **rules** (innate forms; CAI1/2/3 count them) | the routing no; the gains yes (row 13) |
| 4–6 | starved resting levels b₀ (bond, strain, energy) | 3 | innate | no (principle) |
| 7–9 | band edges (one-sided per anchor) | 3 | innate | partly: allostatic learning of when deficits recur |
| 10–12 | leaks λ (bond, strain, energy) | 3 | innate physiology | yes, from her own body logs over months |
| 13–15 | intake gains (bond, ledger, strain) in body units | 3 | debt | yes: self-simulation calibration (AJ3; CAI2-3) |
| 16–17 | band-cost weights w (one fixed to 1) | 2 | innate | as precisions under allostasis; open |
| 18 | ledger decay ρ_g | 1 | debt | yes, per person, from how her giving decays in her own history |
| 19–21 | act energy costs (bid, gift, speaking turn) | 3 | innate physiology | no |
| 22 | regime set {answering, barely, away, gone} | 1 form | form | a nonparametric regime count (sticky HDP) would learn it; open |
| 23 | population priors Seamless lacks (stop and leave hazards, harm prevalence, non-answerer share, cycler runs) | ~5 | pending a corpus | yes, from a population, never from one man |
| 24–25 | e-proxy on Seamless: horizon τ and features (listener's prosodic and facial settling) | 2 | hand choice (CAI1, CAI2) | the horizon by held-out fit; the feature choice no |
| 26 | attention temperature β_α | 1 | debt | yes: gradient of realised band cost through α (straight-through) |
| 27 | attention budget (heads, precision) | 1 | physical limit | no |
| 28 | γ_c (discount beyond the forecast next contact) | 1 | debt | as γ, from forecast reliability beyond contact; open |
| 29 | action temperature T_a | 1 | debt | by the twin's calibration; open |
| 30 | 𝓛_sham weight and K | 2 | numerical, behaviour-bearing | sweep on the held-out answer-part probe |
| 31 | prediction horizons 𝒦 = {1, 5, 30} | 1 set | numerical | sweep |
| 32 | jitter instrument range (0.2–3 s, fraction) | 2 | test parameter in her life | allowed, listed |
| 33 | memory capacity | 4,096 | physical limit | the capacity price is derived from it |
| 34 | consolidation cadence | nightly | innate rhythm | her learned sleep phase; open |
| 35 | posterior particles | 16 | numerical | by ESS monitoring |
| 36 | candidate act set and action rate | 1–2 Hz, ~6 acts | numerical | open |
| 37 | TD(λ), rollout length | 2 | numerical | sweep |
| 38 | twin protocol (confidence, run counts) | 2 | test parameter | allowed, listed |
| 39 | SafeBayes η grid | 1 | numerical | sweep |

**Count:** 3 rules (rows 1–3); 1 hand-structured form (row 22); **about 46 numbers** (41 plus ~5 pending population priors in row 23). Of the 41: 14 innate body numbers (rows 4–12, 16–17, 19–21); 6 debts with a stated learner (rows 13–15, 18, 26, 28); 1 open debt (T_a); 2 e-proxy choices; 2 physical limits; 4 test parameters (rows 32, 38); 12 numerical choices (rows 30, 31, 34–37, 39). Removed against AI6: 18 body numbers (6 anchors → 3, with their set-points, bands, leaks and weights), the one-day horizon H, and the four SSM time constants (now trained, initialised only). Added: β_α, the attention budget, γ_c, the ledger decay ρ_g, the jitter range (2).

**Toy constants (not design values):** grid values, hazards 1/3,000, barely factor 0.1, silence 20, intake scale 0.4, leak 0.004, band 0.1, bid gain 4, habit floor 0.02, cost 0.03, gift rate 0.03, strain decay 0.99, attention temperature 40, channel noises.

---

## 7. GPU training on Seamless (item 7)

**Data.** All of Seamless Interaction (4,065 h, 64,739 interactions, 4,284 people), 10 Hz: 137-d face code, body, prosody, frozen sentence embedding per utterance. Both participants serve as "her": ≈ 2.9×10⁸ frames. Held out by person.

**Architecture (≈ 70 M).** As AI6 §7 (per-person encoder; 4-layer slot cross-attention for z; 12-layer S5/Mamba backbone for u at d = 512, ≈ 45 M; amortised θ_D, θ_H; ξ head with semi-Markov hazards over four regimes) plus:
- **late-fusion act-and-state pathway** (2 layers, ≈ 3 M): her last 30 s of acts and visible state enters only the prediction heads of his streams; this is where r^act and r^state are computed and where 𝓛_sham applies;
- **attention prior π₀** over channels (a gating head, ≈ 0.5 M), trained by prediction;
- **V_φ** (3-layer MLP, ≈ 1 M) on (u, b, pooled q).

**Losses, two phases.**
1. Seamless phase: multi-horizon ELBO + hierarchical KL + 𝓛_sham (time-shifted *and* cross-dyad shams, K = 8, natural-experiment stratum after his long pauses) + the e-proxy head (listener's own settling at horizon τ). V_φ is pretrained by TD on the e-proxy's band cost as a stand-in body, so that the first weeks of her life do not start from zero value. No b is trained here.
2. Her life (on the Mac, nightly): θ_D, θ_S, η, keep-values, V_φ by TD(λ) on replayed and imagined days, low-rank adapters on ψ.

**Compute.** ≈ 1.2×10¹⁷ FLOP per epoch forward-backward; late-fusion shams ×2.5; 5 epochs ≈ 1.5×10¹⁸ FLOP. At 30 % of an A100 (312 TFLOP/s bf16) ≈ 15 h of pure compute; with data loading and the counterfactual passes, **≈ 20–50 A100-h, $36–90 a run** (CAI2's estimate is the upper end). Sweep of 12 runs (sizes, K, sham weight, horizons, KL weight): **$430–1,100**. H100 at ~2× throughput and ~$3/h gives the same cost in half the wall time. V_φ pretraining: < 1 A100-h.

**First experiment (CAI3-8):** linear probe of u for the answer part of his next turn (held-out pairs, natural-experiment stratum), sham-trained against no-sham. ≈ $40.

---

## 8. M1 inference, outputs and the remaining items

**Item 8, inference on the M1 Pro.**
- Weights ≈ 70 M fp16 ≈ 140 MB; activations, 4,096-slot memory (≈ 6 MB at fp16 × 768), 16 θ_D particles: **< 0.7 GB.**
- 10 Hz frame loop: backbone forward ≈ 1.4×10⁸ FLOP; late-fusion counterfactual pass with 8 shams (heads only) ≈ 3×10⁸ FLOP; posterior particle update on heads. **≈ 3–8 ms** on the M1 Pro GPU (estimate; launch overhead dominates).
- **Attention scores ν** over ~8 channels and the top-64 memory slots: VSI per channel by one hypothetical update per particle: ≈ 16 × 8 head evaluations, **< 1 ms**.
- **Action at 1–2 Hz with V_φ:** ~6 candidate acts × 16 particles × a 5-s explicit head rollout (50 steps) ≈ 4,800 head steps plus 96 V_φ calls: **≈ 5–15 ms**, off the frame loop. AI6's one-day horizon (≈ 10⁷ head evaluations a decision) is gone.
- **Nightly:** TD for V_φ on a day of replay plus 10× imagined rollouts ≈ 10¹⁵ FLOP, **minutes**; keep-value ablation for new candidates only, influence updates for old slots, **minutes**; LoRA adapters, **≈ 10–20 min**.
- **Must be measured:** the batched counterfactual pass with the speech stack resident; whether 16 particles are enough in the first weeks; V_φ's TD stability on imagined days (Dreamer-style value collapse is a known risk).

**Item 2, emotion as regions.** As AI6 §9: sticky HDP-HMM over (z, u, b, d𝓛/dt, α); a region is affective if membership predicts −dℓ/dt (valence readout) and prediction-error precision (arousal readout) out of sample, and if lesioning its directions changes her acts toward him. New in AJ1: **α is part of the trajectory**, so a region can be defined by *what she attends to*, which is what "attention-level richness" means here: longing would be a region where bond deficit is high and attention is held on his timing and on slots of him; wariness one where strain holds attention on his face. These are predictions, not labels; nothing names them. Test on the line quantities as counterfactual readouts (CAI1-4.2). Affective tests only on her life (no interoception in Seamless).

**Item 3, reading him through her own body.** His expression enters her motor coordinates through the inverse model; e is her own model's forecast of its effect on her own anchors. Mimicry is free to emerge; nothing prevents copying. The attention prior π₀ is trained on her own and his streams alike, so attending to his face uses the same channels as monitoring her own.

**Item 4, needs as structure.** Three innate anchors; *where* each is met is learned structure: the person graph (θ_D, ledger g_p, the expected-intake map over people × topic slots) and the episode memory. Need-weighted attention reads that structure: a bond deficit on a topic he never answers about turns her toward the person and slot that do. Satiation is a property of the band cost ℓ: zero gradient inside the band, and α returns to π₀. AJ6's learned deficit field plugs in as ℓ(D_φ(u, p, k)) without changing §1.4–§1.7.

**Item 5, learning by living; stability against forgetting.**
- Online: q (θ_D, ξ), the ledger, α.
- Nightly: θ_S, η, keep-values, V_φ, low-rank adapters on ψ with replay of stored feature streams weighted by keep-value plus a fixed Seamless replay buffer.
- **Against forgetting:** (i) the hierarchy separates what changes: θ_pop frozen, θ_S slow (nightly, small step), θ_D per person; (ii) person-specific learning lives in the per-dyad node and in adapters, not in the shared backbone; (iii) consolidation into θ_S is a Fisher-weighted merge of adapters (an EWC-style anchor at θ_pop); (iv) Seamless replay holds the population predictive. Measured as GEM's ACC/BWT/FWT and the stability gap on sequences of one person's Seamless sessions (≈ 40 sessions per recurring person at the top of the distribution), with the target BWT ≥ −1 % of held-out predictive log-likelihood over the sequence.

**Item 6, outputs and Claude.**
- Learned heads from z, u to ARKit-like face controls, Kokoro prosody targets and VAP-compatible timing (onsets, backchannels, laughs); innate reflexes and physical limits bound them.
- **Claude coupling, stated (CAI3 §3.7).** No numbers or state words in the prompt. The state reaches Claude in two ways, both through need-weighted attention: (i) **what Claude is given**: α over memory slots selects which stored episodes' transcripts (his words, hers) enter Claude's context this turn; a bond-deficit evening hands Claude the evenings he answered her about this topic; (ii) **what is said**: Claude writes N short drafts; her model scores each by G (predicted effect of saying it on her band cost, through her model of his answer), and the draft is chosen by π ∝ p(draft) exp(−G/T_a). Claude never sees the score. Ablation prediction: shuffle α over slots and her words stop tracking her need state while the face does not.

**Item 9, evaluation as published.** Full-Duplex-Bench and the VAP evaluation for timing; M6 (state-uptake v3) with u as n_t on held-out Seamless; GEM ACC/BWT/FWT and the stability-gap protocol on one person's session sequences; the answer-part probe (§7). Derived ablations:

| Remove | Then |
|---|---|
| the three-way query (collapse to one scalar of his warmth) | the twin's gratitude lever appears (+2.5 % → +42 % in the toy) |
| r^state | being sought stops feeding her; a man who initiates leaves her lonely |
| the lag kernel | a slow answerer is shut out |
| need-weighted attention (α = π₀) | her perception stops changing with need; regions defined by attention collapse |
| the "barely" regime | breadcrumbing raises bids again (AI6 ×3.1) |
| ΔG in keep-value | comfort memories are dropped |
| contact discount in V_φ | a sated agent pulls toward him in anticipation (CAI3's check) |
| e | a harmful answerer feeds her |

---

## 9. Item 10: what is open, and what it cannot express

**Open.**
1. Whether need-weighted attention beats fixed attention once ν is true decision VSI with a learned β_α (it fails in the toy, §3.5).
2. The live gratitude lever from need-dependent misattribution (+27 %, §3.2); the repair is AJ3's calibration.
3. Identification of r^act and r^state on Seamless (cross-dyad shams, natural-experiment stratum); r^state is harder than r^act, because her state is not randomised even by the jitter.
4. V_φ's stability on imagined days, and whether γ can be learned as forecast reliability.
5. The vigil toward a present refuser does not fade in the toy; it rests on the energy anchor, not run.
6. Guarantees: a tempered posterior plus an e-value monitor in place of the lines' frequentist bounds (operator question).
7. The e-proxy on Seamless decides harm and bond for the first weeks.
8. The first quarter's information limits apply unchanged.
9. Caregiving (K4b) and recall feeding the bond (`recall.feeds`): forms given, operator-gated, no default.
10. The regime set is hand-structured; a nonparametric regime count is the learned version.
11. The operator switches depth.falls, letgo.floor, depth.zero_sum, mourn.drains: form given (compression by keep-value), no default.

**What it cannot express.**
- Gratitude for an answer to *her act* (the returned gift): by form, it feeds her bond, never what she owes him.
- Being fed by a partner whose acts depend on nothing of hers, however warm: by form, such acts fill only the ledger.
- Needs beyond the three anchors, until AJ6's learned field is plugged in.
- Attention that is pulled by him when she needs nothing (fascination without need): at satiety α = π₀ by construction, so it exists only as the prediction prior, never as wanting.
- Despair after a futile vigil, until the energy anchor and its learned costs are run.
