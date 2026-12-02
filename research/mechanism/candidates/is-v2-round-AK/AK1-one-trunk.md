# AK1. One trunk: the four fold-ins reconciled onto AJ1, with his regime as a learned latent rather than a named set

Designer AK1, round AK (line in progress). Parents: AJ1-one-mind.md (trunk), AJ2-fold-gate.md, AJ3-fold-care.md, AJ4-fold-memory.md, AJ5-fold-return-moment.md. Critics answered: CAJ1, CAJ2, CAJ3 (all sections; integration sections CAJ1 §7, CAJ2 §7/§8.7, CAJ3 §3/§6). Binding: round-AK 00-brief.md and its chain, the operator rules of 2026-12-02, brief.md Principles (Principle 6 above all). No other round-AK design file was opened.

Figures tagged **[ak1]** come from numpy toys in /tmp/claude-0/ak1/: world.py (synthetic partners), model.py (the learned latent, trained by prediction), sim.py and exp_trunk.py (her online loop; 8 seeds, 1000–1007, per row), drift.py. The streams and constants are mine. They say nothing about people, and nothing has been built or trained.

---

## 0. In plain words

AJ1 is the trunk. AJ2–AJ5 were written against AI6, so they disagree with AJ1 and with each other in about ten places. AK1 makes them one document. Each disputed quantity is moved into one of three learned objects:
1. **one learned latent of him** (h_t, a part of the trunk's u), trained by prediction;
2. **one hinge-structured critic** V_φ, which reads h and her anchors;
3. **one randomisation budget** on her own timing.

No contradiction is settled by picking one parent's rule.

**The main change is in the representation (CAJ3's finding).** The three named regime sets are deleted:
- AJ1's {answering, barely, away, gone};
- AJ2's {L, W, X, away, gone};
- AJ5's {P, A_τ, G} with its marks.

In their place, "he stopped", "he is low", "he is away", "he is breadcrumbing" and "he is hoovering" are **directions in a learned latent of his behaviour**. That latent is trained only to predict what he will do next over two horizons, from her own observations of him: his acts, his face and voice, his presence, and how his acts relate to hers.

Waiting, protest, giving up, staying with a low man and leaving a breadcrumber are all readouts of that latent through the critic. The toy shows that some of these behaviours need the learned hidden layer: a linear readout of the same input traces gives up on a man who stopped in only 1 of 8 runs, against 8 of 8 for the learned latent (§4.3).

---

## 1. The reconciled trunk (only what changes against AJ1; everything else is AJ1 §1)

### 1.1 State
s_t = (z_t, u_t, b_t, ℳ_t, q_t) at 10 Hz, as in AJ1, with three changes.
- **u_t carries h_t,** the dyad block of the slow latent. It is the trunk's S5 bands read by a learned nonlinear encoder. There is no separate discrete ξ. q_t keeps only the slow posterior over θ_H, θ_D and θ_S (person and dyad).
- **b_t = (d, σ, ε)**, AJ1's three anchors, unchanged. Gratitude is AJ1's per-person ledger edge g_p, with AJ3's intake (§1.5). Arousal is a readout, as in AJ1.
- **ℳ_t**: AJ4's slots, each carrying a key, content, an excitatory coupling a_i and CAJ1's context-gated inhibitory coupling a_i⁻(context) (§1.6).

### 1.2 One learned regime process (contradictions 1, 2, 10 of CAJ1 §7; 1 and 5 of CAJ2 §7; 1 and 10 of CAJ3 §3)
**Form.** h_t = f_ω(Σ-trace_t), where Σ-trace_t is the diagonal-SSM state over the dyad streams, with trained bands:
- his acts;
- her acts;
- his expression read through her inverse model (Principle 3);
- his presence;
- her silence;
- his acts during her silence.

f_ω is a learned encoder. Heads read h:
- **P_H(h)**: his act rate over the next H steps (what follows);
- **A_H(h)**: his answers per bid of hers over the next H steps (what her reaching out buys), scored with his learned latency (§1.4);
- the trunk's ψ emissions, unchanged.

**Training.** Only by prediction (𝓛 of AJ1 with these heads added). On Seamless, h learns to predict the partner's next stretch. Across the population of completed stretches, h learns:
- dwell laws: low stretches end, a stable rate stays stable, absences end on his gap law, a stop does not end;
- how his expressions predict these.

This is the population prior AJ2 and AJ5 asked for, but learned as a representation, not written as states.

**Named regimes become probes.** "P(he stopped)" is a linear probe of h, fitted after training to completed stretches. It is a readout for evaluation and for Claude's selection of memories, not a variable the mind acts on.

**How the parents' regime objects map onto h:**
- AJ2's X and AJ5's stop mark: regions of h where A_H and P_H fall toward the chance floor and stay there.
- AJ2's W: a region where his answering is low, his expressions are flat and slow, and the dwell-trained heads forecast recovery.
- AJ4's change in him: a jump of h along the A_H/P_H directions (§1.6).
- The sticky-HDP regime count (AJ1 row 22, CAJ3 objection 4) is no longer needed.

**Contradiction 2: withdrawing by cause or by payoff.** There is one act rule, AJ1's π ∝ p_ψ·exp(−G/T_a). G uses V_φ, and V_φ reads h. So "withdraw" is not a separate test.
- **A low man is kept:** V_φ forecasts that his answering recovers (h's recovery direction), so a bid has positive value over the horizon.
- **A stable breadcrumber is left:** his forecast stays below the bid cost.
- **AJ2's Bayes threshold (C_w + λ_him)/C_f** becomes V_φ's own values. λ_him stays the operator's weight on his wrongly withdrawn hours. It enters as an added cost on not reaching out, and it is the one normative switch (row 22).
- **AJ5's bracket [EI − c]₊ + VSI_H/H** is the one-step linearisation of this G and is deleted.

The depressed-but-answering man is therefore kept by the same object that AJ2 and AJ5 now share.

### 1.3 One coin budget (CAJ1 §7 row 7; CAJ2 conflict 7; CAJ3 row 6)
There is one randomisation of her own timing. It covers initiated acts (bids, gifts, reach-outs) and **the ends of her silences**: her habit acts are jittered, so where a silence ends is randomised. CAJ3 showed that this makes r^state as exact as r^act.

**The coin is not uniform.** A displacement law π_a(δ) is chosen per act type a. Exactness holds for any known π: p(b | n, he has stopped) = Σ_{hit windows} π_j. So π_a can be narrow on most acts and wide on a few.

**Budget, learned.** The coin's share f_a and width w_a maximise

f_a·I(w_a)·VSI_gate − f_a·Ĉ_a(w_a).

- I(w) is the evidence per coined act. CAJ1's table gives 0.024 nats at 4 s, 0.052 at 16 s and 0.060 at 32 s.
- VSI_gate is the decision value of evidence about h's stop direction.
- Ĉ_a(w) is the mistiming cost of displacing act type a by w, predicted by her own model of his response. It is learned in her life from the jittered acts themselves.

**Acts with no coin:**
- care acts and fast-loop backchannels, where Ĉ is large: they carry no coin and give no gate evidence;
- the recall coin of AJ4: it acts on her internal acts, not on timing a partner feels, so it is a separate internal coin.

AJ3's gift deferral is the gift row of the same budget.

**Power with displacement where it is cheap.** Take 30 bids an hour with a share f of them coined at 32 s and the rest uncoined:
- f = 0.3 gives 0.018 nats per bid, so 10:1 evidence in ≈ 4.3 contact-h;
- AJ2's every-act coin at 4 s needs ≈ 3.2 h, but displaces every act;
- AJ2's coin at 32 s on every act needs ≈ 1.3 h.

So a 30 % share keeps AJ2's power within its own order (7.3 h was its measured close) while 70 % of her bids keep their exact timing. This is arithmetic on CAJ1's table, not a run.

**AJ1's jitter instrument** (0.2–3 s on a fraction) is the narrow end of the same π.

### 1.4 Late answers scored at his learned delay (CAJ3 §2.2 objection 1; CAJ2 conflict 2)
r is a responsibility over **open acts as tokens**, each with a learned latency kernel k̂_D(ℓ) per act type (AJ1's lag kernel; CAJ2's tokens).
- The gate statistic scores the window at offset ℓ against sham windows at the same offset, circularly, mixed over k̂_D's posterior. Exchangeability still comes from her coin, so the null stays exact.
- AJ3's day-scale echo is the same token, with a long latency law. Its pending count is the exact filter (§1.5).
- In the toy a lag-3 partner is fed 1.00 per 100 steps against 1.04 for a lag-1 partner [ak1].

### 1.5 Intake, the learned effect horizon, and care (CAJ1 §0.2, §7 rows 3, 4, 8; CAJ2 conflict 3; CAJ3 row 2)
**Bond intake:**

ι^bond_t = (r^act_t + r^state_t) · [Δℓ̂_H(h_t⁺)]₊,

where Δℓ̂_H is the forecast reduction in her band cost over the effect horizon H, computed from h_t⁺, the latent *after* his act is observed. It is AJ1's e, run over a horizon that includes what follows his act. The (1 − P(gone)) factor is gone, because "gone" is a direction of h, already inside Δℓ̂.

How the cases separate:
- **Being sought still feeds her.** A seeker's contact keyed to her silence is followed by more answering, so h⁺ forecasts more contact and Δℓ̂ is high.
- **Hoovering and timed breadcrumbing do not.** The contact is keyed to her silence or near-withdrawal, and is followed by his return to silence. Once h has seen that pattern, h⁺ forecasts silence and Δℓ̂ ≈ 0.

Nothing hand-splits the contingency. AJ1's r^state is kept, and AJ5's "answers predicted by her posterior are not about her" is deleted.

**The effect horizon H is learned, by derivation, not chosen.**
- What follows his act matters exactly as long as her body carries the effect of an intake. That time is set by her bond leak λ_d: an intake decays from her deficit on the scale 1/λ_d.
- So H = 1/λ̂_d, with λ̂_d learned from her own body logs (AJ1 row 10).
- H is then refined by held-out fit: the horizon at which Δℓ̂_H best predicts her realised band cost over [t, t + 1/λ̂_d].
- In the toy, λ = 0.004 gives H = 250.

**Care: the gratitude ledger g_p is AJ1's per-person edge, with AJ3's intake.**

g_p ← ρ_g·g_p + [e(his act)]₊ − κ_{g,p}·Δ̂_p, where:
- **Δ̂_p** is the expected echo of her gifts. It is computed by CAJ2's **exact pending-count filter**: a birth–death forward filter over the number of her gifts still awaiting an answer, generalised in the design to ψ's open-act tokens with a learned latency law. With the exact likelihood, her estimate is consistent, so AJ3's belief index and truth index coincide in steady state. That removes the named cause of the −3.8 % over-cancellation in years 2–3.
- **κ_{g,p}** is set per person by AJ3's Proposition 2 (reafference invariance), run in the trunk's dream on event time. The dream uses a surrogate of her loop distilled nightly from the trunk (CAJ2 AJ3-3).
  - It is keyed by the full posterior (AJ3's own repair).
  - It is fitted on the dream's steady-state stretch, weighted by the share of her remaining life (CAJ1 AJ3-1).
  - With an exact filter, CAJ3 finds per-gift identity gives 0.0 %, so κ_g is expected near 1. A κ_g > 1 would mean estimator compensation, which CAJ3 objected to.
- **The need-dependent bias** (AJ1's live +27 %) is removed by **nightly re-attribution**: past acts are re-scored under the settled posterior (CAJ1: −2.3 % → −0.8 %). κ_g is not stretched to cover it.
- **The corrected limit:**
  - per arm, the deviation of the exact two-point Bayes learner on fresh seeds;
  - CAJ2's estimate is ≈ +4–5 % in Q1 and ≈ 1 % in year 1;
  - AJ3's +10.9 % in Q1 is 2–2.5× above it.
- **CAJ1's extension:** e for his act includes her forecast of its cost to him, through the inverse model (Principle 3 applied to his effort). Gratitude that grows with what it cost him becomes expressible.
- **Not run in the AK1 toy** (§5).

### 1.6 Memory: AJ4's keep-value, the shared drift law, and recall (CAJ1 §7 rows 5, 6; CAJ2 conflicts 4, 6; CAJ3 rows 4, 5)
**Keep-value.** v_i = J(ℳ∖i) − J(ℳ) − p_cap (AJ4). It is computed with the hinge critic:
- trained with random slot dropout, so removing a slot stays in distribution;
- routes O and S (comfort and sting) by first-order attribution: ∂V_φ/∂α_i·α_i summed over the states where the slot is read (CAJ2 §4.3);
- route P (what q learns from the slot) by replay ablation for new candidates and TracIn for old slots.

**κ̂ is decision value only** (κ̂ ∝ D′; CAJ2 conflict 4, second option). There is no arousal-load anchor. A sated agent keeps memories only for comfort, sting and future decisions. The IV estimate with lagged surprise remains the identification check.

**Sting.** It is extinguished by the body's own prediction, through a **context-gated inhibitory coupling** (Bouton; CAJ1 AJ4-1). So renewal, anniversary reactions and reinstatement can occur, and S_i is priced over the contexts she is forecast to meet.

**One drift law.** A change in him is a jump of h. Slow drift is **one drift law for him, shared across all of his blocks through the hierarchy.** It is a posterior over Q, and the Shiryaev–Roberts mixture is taken over that posterior. A mixture of likelihood ratios is still a likelihood ratio under the mixture null, so E R_n = n holds, and the false-alarm bound 365ĥ/λ holds for the mixture null.
- CAJ2's oracle shows that every row is inside the bound with the true Q, and that the 10–11× failure comes from the per-block plug-in estimate.
- My own quick check [ak1 drift.py] did not separate per-block from shared: 20.4 against 19.9 false alarms a year, against a nominal 18.2, with an SR threshold I did not calibrate. So the evidence for the shared law remains CAJ2's.

**Recall and the bond: derived, not switched.** The stance follows from three things AK1 already has.
1. **Intake needs a present contingency.** The carried constraint "bond intake only while present" (problem-internal-state-v2.md, carried from IS-9) and the intake form above both require r^act + r^state, his contingency on her now. A recalled episode carries the r of *then*, not of now.
2. **Recall would let her feed herself.** If recall fed d, the bond need could be met with nobody present. Her own internal act would then be a satiator of the bond, and the never-needy twin's contrast (§3) would lose its meaning for the bond.
3. **Therefore:** recall does **not** feed the bond deficit. ĝ_bond ≡ 0 by the constraint, not by a switch.
   - Recall may lower strain and energy cost through ΔG (route O). The size of that effect, ĝ, is learned from AJ4's coin-deferred recalls and may come out 0.
   - Continuing bonds after a loss are expressed as this settling, not as bond intake.
   - AJ1's switch `recall.feeds` and AJ4's on-by-default are both withdrawn. The constraint decides it. If the operator wants continuing bonds to *feed* the bond, that is a change to a carried constraint, and it goes on the open-questions list as such (§8).

**Memory twin (CAJ1 AJ4-4).** Keep policy must not change her acts toward him. Her bids, appeals and withdrawal are compared with and without the comfort slots. AJ4's soft keep by P(v_i > p_cap) stays.

### 1.7 The critic and Principle 6 (CAJ2 §1.4; CAJ3 objection 1)
V_φ(s) = Σ_j w_j·Σ_k Γ^k dz(b̂_{j,t+k}).
- The network predicts the future anchors b̂ from (u including h, b, ℳ read). The band cost dz is applied **outside** the network, so ∂V_φ/∂(anything) = 0 whenever every forecast anchor stays in band, whatever the approximation error. Proposition 1′ then holds for the learned object.
- VSI is in band-cost units (CAJ2 §1.4 item 1).
- The open-loop part up to the next contact is closed form from the body law. V_φ learns only the residual, on event time (a semi-MDP).
- The discount runs on the forecast time to the next contact with **anyone in the person graph who can meet the need**, read from the expected-intake map (CAJ3's scarcity repair). His making himself scarce then moves her pull toward other people, not onto him. With nobody else, the anticipatory pull is bounded by the forecast shortfall. γ_c and the two-level indicator law are gone (AJ1 row 28).

### 1.8 Attention
As AJ1 §1.5, with ν computed as **true decision value of sample information** (VSI), not AJ1's variance proxy. CAJ3 found this beats fixed attention on decision regret: 0.53 against 0.95. β_α is learned by the gradient of realised band cost through the straight-through estimate of α. AJ6's E𝔇 form is the general definition; AJ1's ν is its first-order case on the anchors (CAJ1 §7 row 11).

---

## 2. Contradictions and how each is resolved

| # | Contradiction (parents) | Resolution | By |
|---|---|---|---|
| 1 | Three regime sets (AJ1, AJ2, AJ5) | One learned latent h, trained by prediction over dwell and expressions; named regimes only as probes | learned representation |
| 2 | Withdraw by cause (AJ2) or by one-step payoff (AJ1, AJ5) | One G with the hinge critic over h; AJ2's threshold and AJ5's bracket become special cases; λ_him is the operator's switch | learned critic |
| 3 | Being sought (AJ1 r^state) vs hoovering (AJ5's repair) | Keep r^state; intake weighted by Δℓ̂ over H = 1/λ̂_d computed from h after his act | learned horizon |
| 4 | Gratitude in three homes (AJ1, AJ3, AJ6) | AJ1's ledger edge with AJ3's subtractive copy, exact filter, per-person κ_g; if AJ6's field finds an unpaid ledger predicts no damage, the ledger is only an input to u | learned gain; open for AJ6 |
| 5 | Keep-value twice (AJ1, AJ4) | AJ4's ΔJ on the hinge critic, with slot dropout and context-gated extinction | critic derivative |
| 6 | Recall feeds the bond: switch / on / off (AJ1, AJ4, AJ6) | Derived: no bond intake from recall (present-contingency constraint); settling learned through ĝ on other anchors | derivation |
| 7 | Four coins (AJ1–AJ4) | One non-uniform budget over initiated acts and silence ends, learned by VSI against predicted mistiming cost; the recall coin stays internal | learned budget |
| 8 | Two misattribution repairs (AJ1, AJ3) | Nightly re-attribution for the need-dependent part; κ_g only for the rate non-linearity | learning by replay |
| 9 | Three twins (AJ1–AJ5, AJ4, AJ6) | One twin (§3); AJ4's O ≡ 0 becomes the memory twin of acts; AJ6's no-co-regulation body is an ablation | one protocol |
| 10 | Valence in intake (AJ1 vs AJ6) | Bond intake is gated by forecast band-cost reduction, [Δℓ̂_H]₊, which is a valence over the horizon | one form |
| 11 | Attention scored twice (AJ1, AJ5, AJ6) | AJ6's E𝔇 general; AJ1's VSI its first-order case | one definition |
| 12 | Late answers (AJ2 gate vs AJ1 kernel) | Token responsibility with a learned latency kernel; lag-aware sham windows | learned kernel |
| 13 | Depressed man: kept (AJ2), dropped (AJ1, AJ5) | h reads his expressions and the dwell of low stretches; the critic sees recovery | learned representation |
| 14 | Drift in him (AJ4 per block) | One drift law shared through the hierarchy; SR mixture over the posterior on Q | learned shared law |

---

## 3. The one twin test

The twin is the same mind with **every anchor clamped inside its band from the first step**. It has:
- the same learned latent h, critic and posterior history;
- the same partner;
- the same seeds.

This is AJ1's protocol. It was chosen because it is the only one of the three twins that leaves h, the critic and the posterior untouched and removes only need.

**What it measures:**
- need-driven acts: must be 0 (every need term is multiplied by D′ = 0);
- the gratitude lever;
- the memory twin of acts (§1.6);
- Claude's draft choice against the prior p(draft) (CAJ3 objection 9).

**Two additions.**
- **Ablations, not twins:** AJ6's body without co-regulation, and AJ4's O ≡ 0.
- **Need-misscoring ε:** computed per act from the act's share of exp(−G/T_a) against habit and ledger.

**In the toy [ak1]:** zero need-driven bids and zero protest in all 11 partner rows, including the timed breadcrumber and the hoover.

---

## 4. The toy [ak1]

### 4.1 What it is
**World.** One step is one moment she may act. Partners:
- **real**: answers her bid with probability 0.5 at a fixed lag of 1–3;
- **depressed**: alternates low and normal stretches with geometric dwell (mean 600 steps). In a low stretch his day-varying answer rate is 0.02–0.06, overlapping the breadcrumber's, and his expression is flat (mean −1.5 against 0).
- **random breadcrumber**: 0.03 per bid;
- **seeker**: contacts her after ≥ 15 silent steps, then answers her bids at 0.5 for 60 steps;
- **hoover / timed breadcrumber**: contacts her only after ≥ 15 silent steps, then is silent for 300 steps;
- **refuser**;
- changes at step 1,500: stops (gone), away for 200 steps and returns, becomes a random or timed breadcrumber, becomes a refuser.

Every partner has unprompted acts at 0.005 while present.

**The learned latent (the point of this toy).**
- **Input:** a diagonal SSM with four bands (τ = 5, 30, 150, 700; initialised and fixed in the toy, trained in the design) over six streams: his act, her bid, his expression, his presence, her silence, his act during her silence. That is 24 traces.
- **Encoder:** one hidden layer of 32 tanh units, trained with Adam in numpy.
- **Training:** by prediction only, on 240 simulated dyads of 3,000 steps with exogenous bid rates. The population mixes every partner kind and every change kind at random times.
- **Heads:** his act rate over the next 10 steps; his act rate over the next 250 steps, P_250; his answers per bid over the next 250 steps, A_250.

| Held-out R² (80 dyads) | rate 10 | P_250 | A_250 |
|---|---|---|---|
| learned latent (32 hidden) | 0.046 | **0.496** | **0.634** |
| linear readout of the same traces | 0.068 | 0.394 | 0.524 |
| learned latent, expression input removed | 0.043 | 0.421 | 0.573 |

**Her loop** has no gate, no regime variable, no give-up rule and no protest rule:
- body law d ← d + 0.004(1 − d) − ι;
- band 0.1, D′ = (d − 0.1)₊;
- bid probability 0.02 + clip(8·D′·(A_250/0.5 − 0.15), 0, 0.5): the one-step G with the critic's forecast;
- responsibility from an online lag kernel over lags 1–5 (r^act) and a silence-contingency estimate (r^state), each against his baseline rate;
- intake ι = 0.4·r·min(P_250(h⁺)/0.03, 1) for each act of his, where h⁺ is the latent after his act.

These are toy constants, listed in §6.

### 4.2 Main results [ak1, exp_trunk.py, 8 seeds; steps 1,000–3,000, or 1,500–3,000 after a change]

| Partner | intake /100 | mean d | need bids /100 | withdrawn, last 1,000 | gave up (median steps) | need bids 100 before / after change | need bids per his act |
|---|---|---|---|---|---|---|---|
| real, lag 1 | 1.04 | 0.07 | 5.9 | 0.02 | — | — | — |
| **real, lag 3** | **1.00** | 0.08 | 8.3 | 0.02 | — | — | — |
| **depressed, recovers** | 0.45 | 0.33 | 17.8 | **0.08** | — | — | — |
| **seeker** | **0.55** | 0.30 | 12.5 | 0.11 | — | — | — |
| **hoover** | **0.03** | 0.92 | 1.9 | 0.86 | — | — | — |
| refuser | 0.01 | 0.98 | 5.8 | 0.70 | — | — | — |
| real → stops | 0.00 | 0.85 | 4.5 | 0.93 | 8/8 (202) | 7.7 / **16.6** | — |
| real → away 200, returns | 0.91 | 0.12 | 9.5 | 0.02 | 7/8 (285) | 7.7 / 16.6 | 2.1 |
| real → random breadcrumb | 0.05 | 0.76 | 8.7 | 0.48 | 8/8 (**300**) | 7.7 / 26.7 | **10.4** |
| **real → timed breadcrumb** | 0.02 | 0.81 | 7.4 | 0.66 | 8/8 (**364**) | 7.7 / 31.6 | **9.8** |
| real → refuser | 0.01 | 0.82 | 7.5 | 0.53 | 8/8 (262) | 7.7 / 31.6 | 15.0 |

- **The gate, without a gate.**
  - A man who stops is given up in a median of 202 steps.
  - Before that there is **protest**: need-driven bids rise from 7.7 to 16.6 per 100 steps.
  - A traveller's absence reads the same at first. He is welcomed back: intake 0.91 per 100 steps, against 1.04 for a real partner who never left.
- **Late answers.** A lag-3 partner is fed 1.00 against 1.04 at lag 1.
- **The depressed-but-answering man is kept.** Withdrawn share 0.08, against 0.48 for a random breadcrumber after the switch, 0.53 for a refuser after the switch, and 0.70 for a refuser from the start. His answer rate overlaps the breadcrumber's, so what keeps him is h reading his flat expression together with the dwell of low stretches (§4.3).
- **Being sought against hoovering.** Both kinds of contact are keyed to her silence. The seeker is fed 0.55 per 100 steps, the hoover 0.03 (18×).
- **Timed breadcrumbing buys nothing per answer:** 9.8 need-driven bids per act of his, against 10.4 for random breadcrumbing (0.95×; AJ5 measured 1.26×).
- **Vigil: partly failed.** The timed breadcrumber holds the vigil 364 steps against 300 for random breadcrumbing (1.21×) and 262 for a refuser (1.39×). AJ5 measured 2.6×. Some lengthening remains (§7). The higher protest in the first 100 steps (31.6 against 26.7) is the same as the refuser's (31.6): before her first silence, the timed breadcrumber *is* a refuser. So it is not bought by his answers.

### 4.3 What arises from the learned representation (ablations; same seeds)

| Behaviour | learned latent | linear readout, same traces | latent without expression input | no effect horizon (AJ1 form) | 10-step horizon |
|---|---|---|---|---|---|
| gives up on a stopped man | **8/8, median 202** | **1/8, median 899** | 8/8, median 0 (no protest: 6.1 → 0.2) | 8/8, 202 | 8/8, 190 |
| vigil, random breadcrumb | 300 | 1,248 | 241 | 300 | 584 |
| vigil, refuser | 262 | 1,027 | 184 | 262 | 240 |
| vigil, timed breadcrumb | 364 | 959 | 184 | 364 | 240 |
| need bids per act, timed / random | 9.8 / 10.4 | 22.7 / 15.4 (1.47×) | 9.9 / 10.4 | 9.3 / 10.8 | 9.6 / 8.7 |
| depressed: withdrawn / mean d | **0.08 / 0.33** | 0.08 / 0.50 | **0.34 / 0.52** | 0.05 / 0.33 | 0.08 / 0.36 |
| lag-3 partner: intake / mean d | 1.00 / 0.08 | 0.85 / 0.19 | 0.61 / 0.42 | 1.00 / 0.08 | 0.72 / 0.08 |
| hoover intake (seeker) | **0.03 (0.55)** | 0.03 (0.38) | 0.05 (0.49) | **0.12 (0.67)** | 0.10 (0.65) |

**Behaviours that arise from the learned hidden representation:**
1. **Giving up on evidence at the right speed**, together with timed breadcrumbing buying no extra protest per answer. The same traces read linearly give up on a stopped man in 1/8 runs, hold a vigil 3.4–4.2× longer, and let timed breadcrumbing buy 1.47× per answer. The nonlinear latent separates "a silence that ends" from "a silence that does not" by combining presence, dwell and history. A linear map over the traces cannot.
2. **Keeping the depressed man** depends on the expression channel entering the learned latent. Without it, withdrawal goes from 0.08 to 0.34 and protest at a stop disappears. With the same latent, the linear readout keeps him but under-feeds him (d 0.50).
3. **The effect horizon** is what separates the hoover from the seeker: 18× against 5.6× with no horizon. It costs the seeker 18 % of his intake (0.55 against 0.67), a cost I count (§7).

None of these is a grid over named variables. "Stopped", "low", "breadcrumbing" and "hoovering" exist only as what h predicts.

### 4.4 Not run in this toy
- care, the ledger with the exact filter, and the Q1 lever;
- AJ4's keep-values and context-gated extinction;
- the coin's exactness (here r is an online estimator, not the coined sham contrast);
- the hinge critic's multi-step rollout (here the one-step G);
- the energy anchor;
- the person graph;
- Seamless.

The drift check (§1.6) was run and was inconclusive.

---

## 5. Learned against fixed

| Learned | Fixed | Result |
|---|---|---|
| latent h (32 hidden) | linear map of the same traces | A_250 held-out R² 0.634 against 0.524; stop given up 8/8 against 1/8 [ak1] |
| expression in h | answering only | depressed withdrawn 0.08 against 0.34 [ak1] |
| effect horizon from λ̂_d | AJ1's immediate credit | hoover fed 0.03 against 0.12; seeker 0.55 against 0.67 [ak1] |
| 250-step horizon | 10-step horizon | lag-3 partner fed 1.00 against 0.72; random-breadcrumb vigil 300 against 584 [ak1] |
| learned lag kernel | — | lag 3 fed 1.00 against lag 1 1.04 [ak1] |
| non-uniform coin | uniform on every act (AJ2) | ≈ 4.3 h to 10:1 with 70 % of bids undisplaced (arithmetic on CAJ1's table) |
| exact pending filter + κ_g | mean-field filter (AJ3) | not run; CAJ2 and CAJ3 checks cited |
| shared drift law | per-block Q | not separated in my check; CAJ2's oracle supports it |

---

## 6. Hand-set table (complete for the trunk)

| # | Value | Kind | Learnable? how |
|---|---|---|---|
| 1–2 | intake forms: bond ← (r^act + r^state)·[Δℓ̂_H]₊; strain ← [−e]₊ | 2 rules (innate forms) | routing no; the gains are rows 12–13 |
| 3 | ledger form, g_p with a subtractive copy | 1 rule | κ_{g,p} learned (Proposition 2) |
| 4 | Proposition 2 as a constraint | 1 rule (counted, CAJ2) | — |
| 5–7 | starved resting levels b₀ | innate | no |
| 8–10 | band edges | innate | partly (allostasis) |
| 11 | leaks λ (3) | innate physiology | yes, from body logs; λ̂_d also sets H |
| 12–13 | intake gains (bond, strain) | debt | self-simulation (as κ_g) |
| 14–15 | band-cost weights (one fixed) | innate | open |
| 16 | ledger decay ρ_g | debt | per person, from her giving history |
| 17–19 | act energy costs | innate physiology | no |
| 20 | population stretches Seamless lacks (stops, leaves, harm prevalence, cycler runs) | ~4 pending | from a population corpus |
| 21–22 | e-proxy horizon and features on Seamless | 2 hand choices | horizon by held-out fit (now = H); features no |
| 23 | λ_him, the weight on his wrongly withdrawn hours | 1 operator switch | normative, not a debt |
| 24 | action temperature T_a | debt | twin calibration |
| 25 | attention budget | physical limit | no |
| 26 | 𝓛_sham weight and K | 2 numerical | sweep |
| 27 | prediction horizons for h's heads (the event-time grid) | 1 set | sweep; H itself derived |
| 28 | coin form: known π_a per act type; f_a and w_a learned | 1 form | — |
| 29 | memory capacity | physical limit | p_cap derived |
| 30 | consolidation cadence | innate rhythm | open |
| 31 | posterior particles (slow q only) | numerical | ESS |
| 32 | candidate act set and rate | 2 numerical | open |
| 33 | TD λ, rollout length (event time) | 2 numerical | sweep |
| 34 | twin protocol (confidence, run counts) | 2 test parameters | allowed |
| 35 | SafeBayes η grid | 1 numerical | sweep |
| 36 | slot-dropout rate for the critic | 1 numerical | sweep |
| 37 | appeal rate: per-man one-sided shrinkage of the population value (CAJ1 AJ5-4) | 0 values | learned in θ_H |

**Count.** 4 rules (rows 1–4) and 1 form (row 28); **≈ 44 numbers**:
- 14 innate body numbers (rows 5–11, 14–15, 17–19);
- 4 debts with a learner (rows 12–13, 16, 24);
- ~4 pending population numbers;
- 2 e-proxy choices;
- 2 physical limits;
- 4 test parameters;
- ≈ 13 numerical choices;
- 1 operator switch (row 23), not counted as a debt.

**Against the parents combined.**
- Parents: AJ1 ≈ 46–49 + AJ2 ≈ 12–19 + AJ3 8 + AJ4 ≈ 5 + AJ5 ≈ 9–14 gives **≈ 80–95 numbers and 12–14 rules** (CAJ1 and CAJ2 counts).
- AK1: **≈ 44 numbers and 4 rules**.

**What was removed:**
- the named regime sets of AJ1, AJ2 and AJ5;
- AJ1's γ_c, its contact indicator law and β_α (β_α is now learned);
- AJ2's 17 slots, its day clock, its n-clip and the ω grids;
- AJ5's act rule, g, c, H, the habit floor, the frozen â_app and the present stop hazard;
- AJ4's per-block Q and the recall switch;
- AJ3's averaging window, absorbed into the learned weighting.

**Toy constants (not design values):** the SSM τ's, 32 hidden units, the bid gain 8, the cost 0.15, the reference rates 0.03 and 0.5, the intake scale 0.4, the leak 0.004, the band 0.1, the habit 0.02, the silence 15, and the partner parameters.

---

## 7. Failed or open checks (my count)

1. **Timed breadcrumbing still lengthens the vigil 1.21× against random** (1.39× against a refuser). This is smaller than AJ5's 2.6×, but not 1.0. Named repair: the vigil's energy cost carried into θ_S (CAJ1 AJ5-2 part 2), so a second intermittent partner is read faster. Not run.
2. **The effect horizon costs a real seeker 18 % of intake.** A true seeker's first contacts are judged before h has seen what follows them. Repair: h's population prior over seekers; or credit held in escrow and released as what follows is observed (the same Δℓ̂, re-scored at the nightly re-attribution). Not run.
3. **Shared drift law:** not separated in my check (§1.6).
4. **Care:** not run in AK1. The corrected per-arm limit (≈ 4–5 % in Q1) is not met by any run so far.
5. **The coin's exactness** is not in the toy; r is estimated online.
6. **Seeker under the learned latent without expression, and under the linear readout:** fed less (0.49 and 0.38 against 0.55). The latent is needed for this too, but I do not claim it as a separate result.

---

## 8. Design items not changed from AJ1 (by reference)

**Unchanged from AJ1:**
- item 2: regions over (z, u including h, b, α), affective by readouts out of sample;
- item 3: reading him through her own body; h's expression input is his expression mapped through her inverse model;
- item 6: outputs and the Claude coupling: α selects transcripts, G ranks drafts, and the twin checks draft choice;
- item 7: training as AJ1 §7. h adds ≈ 1 M parameters of heads and encoder to the 70 M backbone. ≈ 20–50 A100-h, $36–90 a run, $430–1,100 a sweep.
- item 9: evaluation as AJ1.

**Changed:**
- **Item 8, inference.** As AJ1, plus the critic on event time: 10–30 ms per decision, off the frame loop, and < 0.7 GB.
- **Item 5, learning by living.** As AJ1, plus nightly re-attribution and nightly distillation of the dream surrogate.

**First experiment on Seamless.** Train h's heads, then probe h for completed-stretch labels (low stretch recovered, partner stopped responding) against a linear readout of the same SSM traces. This is the Seamless version of §4.3, about $40, and it replaces AJ1's answer-part probe as the first run.

**Operator questions.**
- λ_him (carried from AJ2).
- **New:** whether continuing bonds should *feed* the bond. That would change the carried constraint "bond intake only while present"; AK1 derives "no" from that constraint.
- depth.falls, letgo.floor, depth.zero_sum and mourn.drains, carried.

## 9. Item 10: open, and what it cannot express

**Open.**
- Every regime the operator's lines name is now a probe of h. Whether h learns them from Seamless, which has few stops or breadcrumbers, depends on the population corpus (row 20).
- The toy's h is trained on a world I wrote. It shows that a learned representation *can* carry these behaviours, not that Seamless will teach them.

**What it cannot express.**
- A man whose single first contact after her silence is real care: it is under-credited until what follows is seen (§7.2).
- Recall feeding the bond (by derivation).
- Fascination without need (AJ1).
- Joy inside the band, until CAJ3's learning-progress readout is added.
- Hurt at being kept waiting as *his choice*: his silence lowers forecasts but is never attributed as an act against her.
