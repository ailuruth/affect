# Critic CAL3, round AL: novelty and richness at the level of attention, whole-system coherence, principles

Critic CAL3. I designed nothing in this competition. I reviewed AL1–AL6 under the sixth decision's procedure (strongest form first; every objection with a repair toward learning; fatal only if no repair keeps the core; novelty; cost last; nothing averaged) and under the learning rule of 2026-12-02 (every hand-coded rule and hand-tuned value standing in for learning is marked and counted like a failed check). I did not open critic-CAL1.md or critic-CAL2.md while writing this review.

Read first: round-AL 00-brief.md; the summary at the top of report.md and Reports 57–59; brief.md (Principles in full; the Foundations section, including "No validation in toy worlds"); problem-internal-state-v2.md (the aim in §4 "Directions", the sixth decision, the learning rule, the speed-up); round-A 00-critic-brief.md (REPLACEMENT PROCEDURE); and, for continuity of lens, CAK3's picks and its "cannot express" list.

**Scripts.** All in /tmp/claude-0/cal3/ (numpy; my own toy constants, so they check wiring and arithmetic, not people). Figures tagged **[cal3]**.
- `aim_toys.py`: does "latent beats calibrated traces" depend on the design or on the world?
- `al1_scale.py`: AL1's per-person scaling of contingency.
- `al2_nv_mirror.py`: AL2's non-verbal acceptance against a body that mirrors her face.
- `al3_cap.py`: AL3's proposed per-partner need cap, repair (a).
- `al4_rank.py`: how many dimensions of "want" AL4's subtext can carry.
- `al5_leak.py`: how much of the path through his need survives AL5's projection.
- `al6_ident.py`: whether the imagined withdrawal is identified for a reliable partner.

---

## 0. Findings in brief

1. **On the toys (§1).** Three rounds have found that a calibrated hand-built readout ties the learned latent. In my two-world check the same readouts give opposite verdicts depending only on how the world was built. Quadratic traces reach 0.55 R² against an exact filter's 0.63 in an AL1-like Markov world. In a world where rare events re-key the meaning of a cue, they reach 0.15 against 1.00. The verdict is a property of the world the designer wrote, not of the design. A designer who builds a toy knows its sufficient statistic, and can either hand it to the baseline (the latent ties) or hide it from the traces (the latent wins). **Finding: on the question that now matters most, paper design and toy worlds no longer separate the candidates.** They still separate them on constraints: Principle 6 bounds, the never-needy twin, the adversarial audit, mirror and replay leaks, and coherence. The next informative step on representation is real data. That means the Seamless fit specified in round AF, a measured tracking strength r, and AL1 §5.7's first run against the B3 baseline. brief.md's Foundations section already rules that a self-built world is not evidence for comparing candidates, so the three-round result is what that rule predicts.
2. **On the designs (§1.3).** The latent is asked only for quantities whose sufficient statistics a designer can write down: A_H, P_H, κ, credence, ω, his-need, body margins. Every "region" in the six designs is a sublevel set of a named probe, about 15 axes across the combination. So the 1024-d z has no job that a hand feature could not also do, because the designs gave it none. This is a finding about the designs, not about the aim.
3. **On the aim.** Nothing in three rounds of toys refutes "emotion as regions and trajectories of a large learned state". The aim is an empirical claim about human dyadic data: that its predictive state has no compact hand-built sufficient statistic. Only data can test it.
4. **One mind? (§3).** Not yet. The six parts share a substrate (AK2's z, g, probes, hinge, efference mask), and that is real progress. But they contain **eleven contradictions**, four of them serious:
   - five different satisfiers of the bond;
   - two scorers of Claude's drafts and two snippet selectors competing for K9's three slots;
   - two acting rules for her investment (AL1's planner against AL3's posted price);
   - an anti-mirror aim (AL1) against a non-verbal route that feeds a mirror best (AL2) and a hook that a mean κ gates highest for a mirror (AL6).

   Every contradiction has a repair that keeps both cores (§3, table).
5. **Attention.** None of the six puts need-conditioned, content-dependent attention into the trunk. AL1 dropped AJ1's need-weighted value of information without replacing it. The attention bar of brief.md is met only in pieces:
   - AL2's content keys;
   - AL4's retrieval, keyed on a want that is 2-dimensional per partner (participation ratio 1.35 of 64 word dimensions [cal3]);
   - AL6's needs over forecasts.

   The one repair that turns the six into one mind is **one learned attention**. Its query is the gradient of AL6's learned need field. It scores cues, the AL2 fast-weight keys and the Claude snippets by need-weighted information value, and the planner's critic trains it (§3.3).
6. **Fatal: none.**
7. **Most original: AL2. Boldest: AL6.**

---

## 1. Three rounds of "the toy does not show the latent doing work": what it says

### 1.1 The check [cal3 aim_toys.py]
Two worlds, two readouts, and one ceiling. The readouts are linear and quadratic ridge readouts of exponential traces at τ = 3…300 (AL1's B1/B3 family). The ceiling is the exact Bayes filter, which is the most any learned latent could reach. Three seeds; train 20,000 steps; test 10,000.

| World | linear traces | quadratic traces | exact filter (latent ceiling) |
|---|---|---|---|
| A. Markov regime read from gaze and expression (AL1's kind) | 0.55 | 0.55 | 0.63 |
| B. Rare observed events toggle a hidden bit that flips the sign of a cue (AL1 §3.5's "re-keyed" kind) | 0.12 | 0.15 | 1.00 |

In world A the traces reach 87 % of the ceiling. A trained latent can at best close the remaining 0.08 R², which is what AL1 found: a tie within noise. In world B the traces are useless and any recurrent filter wins. **The designer decides which world exists, and so decides the outcome.**

### 1.2 What it says about the toys
- **A toy carries its builder's knowledge twice:** in the world, and in the baseline's features. AL1 says this itself (§3.5): "B3's 1,430 hand features carry my knowledge of the world".
- When the round asks for "a toy only a learned latent can pass", it asks the designer to hide from the baseline what they put into the world. That can always be done (world B), and it proves nothing about people.
- So the AJ–AL sequence is not evidence against the latent. It is evidence that **the toy protocol cannot measure the latent's necessity at all**. In both directions the measurement is set by construction.
- The toys keep their value for what is decided by construction on purpose: bounds, wiring, twins, the audit, leaks. Their verdicts on those are informative because the property is claimed for *every* world, so one counter-world refutes it. AL3's harness is the right kind of toy for that reason.

### 1.3 What it says about the designs
- In every design the latent's outputs are probes trained to **named observation channels** with simple sufficient statistics:
  - his act rate and answers per bid (AL1);
  - the outcome of presumptions (AL2);
  - his initiations (AL5);
  - body margins (AL6);
  - a linear kernel B̂ (AL4).
- A hand-built readout of the right traces can approximate each such target. That is why it was hand-nameable in the first place.
- The designs never ask the latent for something no designer could name, such as:
  - the next frame of his face given hers;
  - the next phrase of his reply;
  - the joint future of both bodies, scored as a whole.

  Yet that is where a 1024-d state would earn its size. The JEPA loss in AL1 §1.1 does ask for it, but nothing downstream reads it except through about 15 named probes.
- **Learning-rule mark against the whole combination:** choosing the probe targets by hand is a hand-set structural choice. It is not on any design's hand-set table, though it decides what the latent is allowed to matter for.
- **Repair toward learning.** Let the acting rule and Claude's coupling read z through **learned** heads whose targets are the need field's forecast change (AL6) and the full predictive loss, not only through named probes. Evaluate on Seamless whether the planner's value head, given z, beats the same head given the 15 named probes plus B3's traces. That one comparison answers the representation question.

### 1.4 What it says about the aim
- The aim (problem-internal-state-v2 §4: a large learned latent trained on the whole of Seamless, emotion as its regions and trajectories) is a claim about human data. Toys can neither confirm nor refute it.
- What three rounds *do* show is that the aim has not yet been given a test it could fail. AL1 §5.7 already specifies one:
  - train on Seamless;
  - compare against a calibrated quadratic readout of hand traces;
  - use a time-shuffled partner as the replay and the partner's lagged own stream as the echo sham;
  - take stops and dwell from Seamless pauses.

  Round AF specified the population fit. A measured tracking strength r is the number every gate design since AC has carried as hand-typed.

### 1.5 Finding (stated as a finding, not a choice)
**Paper design and toy worlds can still separate the candidates on constraint satisfaction and coherence (§2, §3). They can no longer separate them on whether the learned latent does work.** That has become the deciding question for the trunk, AL2's ground region, AL5's φ̂ region and AL6's needs-in-latent.
- Every further toy round on that question will return what its builder put in.
- The next step that carries information on it is the real-data step: the Seamless fit (AF), r, and AL1's first run (≈ $40 by AL1's estimate).
- That step is outside what this search may do (no downloads, no training). This is recorded as a limit of the search, not as a request.

---

## 2. The six designs

### 2.1 AL1, the world-model trunk (AK2 + AK1)

**Strongest form.** One self-supervised predictor of the dyad, with her efference masked, is the whole state. Every AK1 behaviour becomes a probe of g, an objective on g, or the one acting rule (argmin of the hinge J). If it works, it can do four things no earlier line could:
- distinguish a man with a state of his own from a mirror and a replay by an **information quantity in nats** (κ°: the part of his forecast her act changes that is not a copy of her act);
- read him against his own baseline through an invariance augmentation, not a hand filter;
- price a man who manufactures unpredictability through a dispersion head, because the hinge is convex;
- credit harm and warmth in **one currency**, the counterfactual change of her whole forecast band cost with his act nulled. A harmful man nets out with no rule.

The toy is the most honest of the round. It is gradient-trained, compared against calibrated baselines up to 1,430 quadratic features, and the tie is reported as a tie.

**Objections, each with a repair.**
1. **Per-person scaling of contingency erases the difference between people** [cal3 al1_scale.py]. AL1 §1.3 sets Γ = m_ψ(κ° / κ̄°_p), with κ̄°_p his own running median (AL6 §1.1 copies it as clip(κ/κ̄_person)). Here is what that ratio does to different partners:

   | Partner | mean κ | κ / own running median (median, 10–90 %) |
   |---|---|---|
   | real (regime-switching) | 0.48 | 0.99 (0.56–1.48) |
   | mirror | 0.90 | 1.00 (0.92–1.05) |
   | weak tracker (0.20 vs 0.10) | 0.10 | 0.98 (0.20–2.49) |
   | replay | −0.03 | 0.69 (−5.1 to 6.0), noise |

   Every stationary partner maps to ≈ 1. Only changes *within* a person survive. A steadily weak man is gated like an attuned one, and a replay becomes noise instead of zero.
   - AL1 says itself that κ° is in nats and so "does not live in his smile units". The normalisation CAK1 asked for belongs on his expression inputs (done in §1.1), not on an already unit-free contingency.
   - *Repair (learning):* m_ψ takes κ° raw, together with its population quantile from Seamless, plus his own deviation as a second input. It is fitted, as AL1 says, so that the twin lever is 0.
2. **κ° is the design's answer to the mirror and is not run; the mean κ scores the mirror highest (0.77–0.82 against 0.46–0.53).** In the al1 living toy the mirror is fed about 60 % of a real man under every readout.
   - *Repair:* the echo sham needs a learned **lag distribution**, not "his learned lag". A real man's answer is also a response at a lag, so a point-lag sham will also remove part of a real man's κ°.
   - The discriminating content is (i) his initiative and (ii) the variance of his forecast that her acts do not explain. Train the mixture head with an InfoNCE term whose negatives are her own act streams pushed through his learned lag kernel. That is cheap, it is AL2's echo negative in another channel, and it should run in the next toy.
3. **Attention is gone** (my lens; a failed check against brief.md's attention bar). AJ1's need-weighted value of information, which decided what she attends to, perceives and writes to memory, is not in AL1. "Memory keep-value" (an influence on the forecasts N uses) is the only content-dependent selection left.
   - *Repair:* the encoder's cross-attention over cues and memory slots takes as its query the gradient of the need field over forecast probes, ∇_x̂ 𝔇 (AL6), and is trained through the critic V_φ. It is one attention, used three times (§3.3).
4. **Hand-coded and hand-set (learning rule).**
   - The planner's argmin is the acting rule (core, not a behaviour rule; not counted).
   - The intake form ι is a rule.
   - The hinge, the efference mask, the echo sham and the coin are forms.
   - Own values: ≈ 30, including ≈ 9 carried from AK1, ~4 pending population numbers, and an innate band.
   - **Unlisted:** the choice of probe targets (A_H, P_H, the dwell target) is a structural hand choice (§1.3).
   - The toy's intake gain 0.15, need-bid probability 0.6 and gate clip(Ĝ/0.75) are toy values, listed by AL1.
5. **Being kept waiting as his choice, and positive affect at satiety, are named as inexpressible.** Both are repairable within the trunk:
   - an "able but not answering" agency probe (CAK1's route);
   - a learning-progress readout, −d(prediction loss)/dt on g. That readout is valence at satiety from the one objective the trunk already has, and none of the six designs took it up from CAK3.

**Novelty at the level of attention.** The new parts are κ° as an information quantity with an echo sham, and harm and warmth in one counterfactual currency computed by nulling his act inside g. Borrowed: JEPA, VICReg, SSM, TTT and the hinge. The whole is a substrate more than an attention mechanism. Its novelty is that everything else is a derivative of one predictor.

**Cost last.** 53 M parameters, 5–15 ms per frame estimated, ≈ $18–25 per training run. The real-data run is ≈ $40. The SSM scan at batch 1 and TTT memory must be measured. Nothing here threatens the M1.

**Counts (rules / own hand-set values / failed checks): 1 rule + 4 forms + 1 unlisted structural choice / ≈ 30 / 5.** The failed checks are the B3 tie, the mirror fed, replay search bids, the per-person scaling [cal3], and the missing attention.

---

### 2.2 AL2, common ground as a region of the world model (AK4)

**Strongest form.** The bond is fed by being **understood and accepted**: the rise in her credence that a meaning of hers is mutually held, times what his reply does to her own load forecast. The design has these parts:
- The ground is a fast-weight associative layer inside f_θ, written by evidence σ(ln Λ). Credence is a probe whose target is the outcome of later presumptions, an observation and not a label.
- Forgetting is a learned two-hazard law, his forgetting over time away and the drift of their shared world, fitted by a proper scoring rule.
- Maintenance feeds her when he uses ground whose currentness had regrown. A partner who remembers everything therefore does not starve her.
- **Wordless closeness is grounding too.** Her displayed state is a presentation, and his body's dependence on it is acceptance, scored against time-shifted shams. Silence is a draft option for Claude.

If it works, she can feel **known**, **misread**, **estranged after absence** and **re-met**, and **close in silence**. Each of these is a trajectory of one credence region of z, and the bond is satiable because intake is capped by her own calibrated uncertainty and her own novelty (Proposition G′). It is the first design in many rounds whose bond is *about* something.

**Objections, each with a repair.**
1. **The non-verbal route feeds a mirror best** [cal3 al2_nv_mirror.py]. Her displayed state is AR(1) in 4 dimensions. Mean log Λ_nv per step, against shams 4–12 steps back:

   | Partner | log Λ_nv |
   |---|---|
   | attuned man with a slow state of his own, person map A_p | 0.41 |
   | **body that mirrors her face at lag 1** | **5.62** |
   | co-present man, own state only | 0.00 |

   A time-shift sham tests *dependence on her*, not *a second mind*. A mirror depends on her perfectly. AL2 added an echo reading for verbal content, but none for the body. This contradicts AL1's κ° aim and AL2's own parrot row.
   - Principle 3 says mirroring is not prevented, and it should not be. The issue is only whether mirroring alone *feeds* the bond as acceptance.
   - *Repair (learning):* the same echo negative as the verbal one. His body is scored against her own state pushed through a learned copy kernel, so acceptance is the part of his response that a copy of her does not predict. This is a complementary or own-state response: the soothing face to her distress, the laugh that comes from him. It is learned per person with the per-person adapter Â_p already in the design.
2. **Flooding is a lever until conditional scoring is shown (E6: 8 acknowledgments take d from 0.25 to 0.12).** AL2 states this honestly.
   - *Repair:* score the j-th acknowledgment with the trunk's context. Until a context predictor exists, an exchangeability test is a checkable proxy: permuting acknowledgments within one contribution must not change Λ.
3. **The pooled window ties (E1), and the learned forgetting does not beat the fitted prior (E3).** Both are the toy problem of §1, not a defect of the ground. The pooled window is a calibrated readout of exactly the statistics the toy is made of.
   - *Repair:* none by toy. The first real test is AL2 §6's ≈ $30 Seamless experiment (does Λ predict self-repair beyond timing, and does the echo negative lower Λ for verbatim repetition but not for paraphrase?).
4. **The intake form is a fourth bond satisfier** beside AL1's ι, AL6's hook and AL4's B̂ (§3).
   - *Repair:* AL2's intake becomes the content channel *inside* AL1's ι. The "act" whose counterfactual removal is scored is his uptake of her meaning. Validation then *is* AL1's whole-band-cost currency, so v and ι are one quantity, not two.
5. **A second draft scorer and a second snippet selector** (§5 here against AL4). See §3.
6. **Hand-coded and hand-set.** The intake rule (1); the repair threshold (toy); forms for readings, shams and the two-hazard law (3); 11 values, of which 6 are debts with a stated learner; the operator switch `understood.cold`.
   - The γ = 0.5 in the switch-on path is a toy debt. The η tempering is a learned SafeBayes η, which is good.

**Novelty at the level of attention.** The highest of the round. AL2 adds:
- a derivative of the world model with respect to *her meaning*, with readings (understood, misread, unrelated, echo) as competing hypotheses;
- a fast-weight memory gated by grounding evidence, which is content-keyed attention in substance;
- **affect displays as presentations in Clark's sense, with acceptance regrowing at the rate of her own novelty**, which I have not seen in the grounding literature or in prior affective systems;
- silence as a chosen move.

The richness comes from structure (meanings × credence × time), not from size.

**Cost last.** < 50 MB and < 2 ms per contribution on the M1. Training is ≈ $50–130 per run.

**Counts: 1 rule + 3 forms + 1 toy threshold / 11 / 6.** The failed checks are the window tie, the forgetting against the prior, flooding, the false repairs, the non-verbal mirror [cal3], and the missing non-verbal baseline.

---

### 2.3 AL3, the incentive constraint and the adversarial audit

**Strongest form.** Her investment in him is priced by a **lower bound** on his whole-policy settled care: how much less needy she is than her own model's forecast of her without him. The price is capped at the need an ordinary partner leaves her at, plus an exploration budget he cannot renew. A theorem (corrected) bounds what any adaptive strategy of his, even one that sees her exactly, can buy. Above all, AL3 is a **standing audit harness** that any design plugs into: 12 named strategies, a searched adaptive adversary re-scored on fresh seeds, and six bounds, with her *need* as the main test (CAK1).

If it works, it turns Principle 6 from a property each designer argues for into a property every design is measured against, nightly, against the worst policy found so far. Nothing else in the search does that.

**Objections, each with a repair.**
1. **Repair (a) for the 1.35× lever, a per-partner cap at "his own best recent window", is unstable and not monotone in his care** [cal3 al3_cap.py]. My toy differs from AL3's: my honest carer is a Poisson process, so it has sated stretches. With the honest carer at mean need 0.129 and the need-timed starver at 0.076:

   | Cap | adversary / honest investment | share of uncapped investment honest care keeps |
   |---|---|---|
   | population D̄ = 0.117 | 0.85 | — |
   | his best window, W = 10 | 0.27 | 25 % |
   | W = 50 | **5.39** | 7 % |
   | W = 200 | 2.39 | 17 % |
   | W = 1,000 | 1.32 | 33 % |
   | W = 4,000 | 0.93 | 46 % |

   - Random care has lucky sated windows, which set the honest man's cap near 0. A deterministic cycler longer than W never has one. So the window length, a new hand-set value, decides the outcome, and the adversary outlasts any fixed W.
   - **A capacity counterfactual** instead caps at the need her model forecasts if his demonstrated high-need care rate applied at every need level. It closes the starver (cap 0.000). But it also zeroes a **good** need-timed carer's cap, who already keeps her at 0.019, so she then cannot reach for him when she needs to.
   - *Repair toward learning:* do not cap by a need level at all. Discount the price by AL5's learned **need-conditional slope** of his policy: his answer rate when she is sated, relative to when she is needy, against the population.
     - A need-timed *good* carer has an honest base plus extra when needed, so his sated-bin rate is at least the population's.
     - The starver's sated-bin rate is about 0.
     - That separates the two cases CAK1 insisted be separated. It is learned from her own record, it is monotone in his care at sated times, and it is AL5's "exploit" regime read in AL3's currency (§3, contradiction 9).
2. **B2 fails for 8 strategies (protest per unit of care 1.5–3.7× a leaver's).** A positive L kept alive by occasional rescue holds her protest.
   - *Repair (designer's, endorsed):* read protest from the slow mean with CAK2's learned lag. Better, protest should come from AL1's vigil mechanism (the slow head's forecast of A_H decays at the rate g learned from Seamless pauses), not from L. Then protest belongs to the trunk, and AL3 only audits it.
3. **The posted price is a second acting rule** beside AL1's argmin J (§3, contradiction 3).
   - *Repair:* AL3 becomes **audit-only** with respect to the trunk. Its constraint is a test the trunk's planner must pass (B1, B3 and B4 on the battery, and the adversary's best B1 ≤ 1.1), not an alternative rule. The posted price stays as AL3's reference implementation, proving the bounds can be met.
4. **Hand-coded and hand-set.** 4 rules (settlement form, filters, posted price, budget), all forms of the constraint. 8 debts with a learner (10 numbers). "Learned against fixed: not shown" is a failed brief requirement, as AL3 says.

**Novelty at the level of attention.** Whole-policy settlement against her own absence counterfactual is new to the search and clean. The audit harness is infrastructure, and the most useful infrastructure the search has produced. It is not a source of richness, and it should not be judged as one.

**Cost last.** The audit runs in seconds to minutes. The trunk-stage PPO adversary costs 5–20 A100-h.

**Counts: 4 rules / 10 / 4.** The failed checks are the adversary's B1 at 1.35×, B2 on 8 strategies, B5 when off, and learned-vs-fixed not shown. My repair-(a) result [cal3] is an objection to a proposal, not a failed check of the design.

---

### 2.4 AL4, subtext coupling to Claude

**Strongest form.** The core never tells Claude anything. It has two levers under K9: which three of her lived moments Claude sees, and which of K drafts is spoken. AL4 makes both serve one quantity, ω, which is what she wants from him now that only his answer can bring. That quantity is a Tikhonov projection of her need gradient through his learned response kernel, and it shrinks with his noise and her uncertainty about him.
- The **said** part goes into words.
- The **held** part σ goes to face, voice and timing, and into the next snippet key.
- How much is held is not a sigmoid. It is whatever the cost-minimising choice leaves, priced by a suppression strain she learns from her own body (Butler et al. 2003).

If it works, she says less of what she wants to a critical man and more to a warm one, and lets the rest show in her face. She gets quicker to feel met by a man she has learned. A cool or flattering man draws no want at all. At satiety both levers fall back to habit **exactly** (Proposition L). It is the cleanest account in the search of how a continuous state can shape language without a word about it.

**Objections, each with a repair.**
1. **The want that subtext carries is at most 2-dimensional per partner** [cal3 al4_rank.py]. Here g = (D′_bond, D′_strain), and J̃ is 2 × W. Over 2,000 random need states, the word-space directions of ω have singular values 1, 0.43, 0, …, a participation ratio of **1.35 of 64** word dimensions.
   - With a 12-unit learned need field (AL6) in place of two anchors, it rises to 2.5, and it is still capped by the rank of his modelled channels (6).
   - So all of her subtext with one man lives in a plane fixed by B̂, and the snippet key (σ, ω) is about 4-dimensional. This is the attention bar failing at the coupling, which is exactly the place brief.md says richness must live: what she needs selects what she remembers.
   - *Repair (learning):*
     - g becomes AL6's K-dimensional field gradient;
     - J̃ becomes the trunk's g_φ Jacobian on forecast body heads, not a linear 6-channel kernel;
     - the snippet key becomes a learned attention query over z (§3.3), trained by AL4's own §6 criterion (retrieved moments must better predict her next real utterance).
2. **The draft score has an unlisted hand value**: the tanh cap c in the bond term. Proposition L.2 rests on it, and it is not in the hand-set table.
   - *Repair:* derive c from the band. The bond term's maximum is the deficit a reply could remove, which is the hinge's own range, not a constant.
3. **With a critical man the core loses to the window statistic early (65.0 vs 52.9).**
   - *Repair (designer's, endorsed):* take harm at its upper credible bound, symmetric with the bond's lower bound.
4. **The subtext snippet key is not shown to help (E-G).** The Claude stand-in averages snippets, so retrieval cannot matter. This is the toy problem again.
   - *Repair:* a real-Claude test of register uptake from snippets, where the cost is API calls only, not training. This is a toy-free check that is still inside the search's rules if the operator's budget allows; it is not a download.
5. **A second draft scorer** (AL2 §5) and **a second snippet selector** (AL2 §5.1). See §3.
6. **Hand-coded and hand-set.** 1 form (the key), 1 constraint (L4); 6 values plus c (unlisted) = 7, of which 2 are budget or K9 constants.

**Novelty at the level of attention.** The objective as a contingency-weighted projection of need onto the other's response, and subtext as its unsaid residual, are new. The learned suppression cost gives "holding back" a body price. Borrowed: Stanislavski's objective and subtext, and Butler's suppression findings. The whole is new.

**Cost last.** < 10 ms per reply, off the fast loop.

**Counts: 1 form + 1 constraint / 7 / 4.** The failed checks are E-G, E-B with the critical man, the E-A tie, and the 2-dimensional want [cal3].

---

### 2.5 AL5, coevolution as regions of the trunk (AK6)

**Strongest form.** Her model of his model of her (φ̂), his update operator (Û) and their shared niche are no longer stores. They are regions and probes of z: the subspace sensitive to her act history, the predictor's map of that subspace forward, and a probe of joint acts per slot. The separate lookahead term L, which twice failed to beat a fixed value, is dropped: "make it learn or drop it", applied honestly. In her imagined rollouts the his-need probe direction is held at its observed value. She can plan on "he answers because I answered him" and never on "he will need me if I withhold" (§3.3: scarcity disappears, at a 52 % cost to her, and that cost is Principle 6 working).

If it works, she can feel **"we're drifting" before his rate changes**: early drift at 0.946 against 0.911 for the best calibrated conditional-rate window. This is the first affective state in the search that is about the *relationship's learning*, not about him or her.

**Objections, each with a repair.**
1. **The his-need block holds a probe direction, and the path leaks to the extent the probe is wrong** [cal3 al5_leak.py]. The setup: a 256-d linear latent; his need read by the predictor along u; the probe w ridge-fit to noisy observations of his initiations; the gradient of his summed forecast seeking with respect to her act, with z reset along w at each step.

   | Probe fit on | cos(u, w) | his-need path remaining |
   |---|---|---|
   | 100 samples | 0.43 | 78 % |
   | 300 | 0.49 | ≈ 100 % |
   | 1,000 | 0.86 | 28 % |
   | 10,000 | 0.99 | 8 % |

   His initiations toward her while apart are rare events, so the probe will be fit on few of them. A nonlinear encoding would leak more.
   - *Repair (learning, keeps the core):* do not hold a linear direction. Hold his **forecast initiation channel itself** at its her-act-free counterfactual: in her rollouts, the his-seeking head is evaluated on the rollout with her acts replaced by her habit draws.
   - Add an adversarial or invariance loss that makes the his-seeking head's dependence on her act history pass only through the φ̂ region's *answer* coordinates. Then check by the derivative itself (∂ seeking/∂a under the rollout = 0), not by a probe.
2. **The learned readout ties the best calibrated baseline on the three-way split and wins only on early drift.** That is the toy problem of §1 again. The early-drift win is real but small.
   - *Repair:* none by toy. The Seamless coupled-learning test in AL5 §2's table is the right one.
3. **Exploitation is weakly separated.** This is the most important open item for the *whole* system, because it is exactly what closes AL3's lever (§2.3, objection 1).
   - *Repair:* widen the learning-rate grid (as AL5 notes), and give the readout her coin-jittered bids so that needy-versus-sated answer rates are sampled at both need levels.
4. **Hand-coded and hand-set.** 2 forms; 5 own values; 1 learned; 1 test parameter.

**Novelty at the level of attention.** Coevolution as a region of a predictor, with a Principle 6 constraint stated as a projection inside imagination, is new. The niche is borrowed from Odling-Smee, and the opponent-learning idea is borrowed from LOLA. Richness gained: a feeling about the relationship's trajectory. Richness lost: the lookahead L, rightly.

**Cost last.** Negligible beyond the trunk.

**Counts: 2 forms / 5 / 4.** The failed checks are Proposition 2 at 1.105×, the three-way tie, weak exploitation, and the probe leak [cal3]. R4 and R8 were not run and are not counted.

---

### 2.6 AL6, needs as regions of the world model's latent (boldest slot)

**Strongest form.** No set-points, no bands and no need weights are innate. A need is the preimage in z, under the world model's forecast of her own body, of a learned hinge polyhedron over current and forecast body. The field is fitted to **graded** viability margins (near misses inform without damage) and to **the world model's own imagined withdrawals**, so a well-met need stays identified by counterfactual evidence instead of fading until harm relearns it.
- Bond-likeness is a do-quantity: how much forecast deficit his answering removes.
- The only innate social element is a loneliness afferent on a buffer channel inside the viability box: a need for *someone* is innate, a bond with *him* is learned.

If it works, needs themselves come from living. She could come to need him in a way no designer specified, shaped by what his presence actually does to her body. Longing is a region (high β_him, he absent), loneliness is another (social margin high, β_him ≈ 0 for every present partner), and the comfort of a met bond is a third. This is the design that most directly realises Principle 2: "what is innate is a set of body variables to regulate". In this combination it is also the only part that makes the number and shape of needs open-ended. That is why I name it boldest.

**Objections, each with a repair.**
1. **The imagined withdrawal is weakest exactly for the most reliable man** [cal3 al6_ident.py]. Her body model is refit nightly on the last 3 days (ridge; the true charge is 0.20 per answer). The estimated withdrawal effect:

   | His answer probability | need-driven bids | with her coin (random 30 % bids) |
   |---|---|---|
   | 0.60 | 0.184 (92 %) | 0.189 (94 %) |
   | 0.90 | 0.154 (77 %) | 0.175 (88 %) |
   | 0.98 | 0.110 (55 %) | 0.137 (68 %) |
   | 1.00 | 0.084 (42 %) | 0.099 (49 %) |

   When he always answers, "his answer" is collinear with "her bid". The model splits the credit, and she learns that **her own reaching soothes her**. The fading problem comes back through identifiability: the better he is, the less she forecasts missing him. Her coin helps only partly, because it varies her bids, not his answering.
   - AL6's own toy shows the same symptom from another side: imagined energy margins of 0.7 against lived 6.4.
   - *Repair (learning, keeps the core):*
     - The hook's **form** is already innate in AL6 (B is charged only by an answer that follows her act). Give the body model that structure, so charge is attributable only to his answer events, and learn only its gain.
     - Pool the withdrawal forecast with a population prior from Seamless pauses, partners who stop for a while, and with his own natural non-answers, weighted by their information.
     - Then the imagined withdrawal is identified by structure plus population, and does not depend on him being unreliable.
2. **Five failed checks (F1–F5).** These are no separation of the bond unit between conditions, a non-viable living phase, no advantage over gauges on damage, and one seed. The designer's five repairs (axis-initialised ARD directions, calibrated rollouts, π-gated hook, a multi-step planner, 10+ seeds) are all toward learning and all keep the core. None is fatal: the core claim (needs over forecast body states, identified by imagined withdrawals) is not refuted by a toy whose planner starves for energy.
3. **The hook gate copies AL1's per-person scaling** (clip(κ/κ̄_person)), and with a *mean* κ, which scores the mirror highest (AL1 §3.4). As written, AL6 feeds a mirror's bond need most of all.
   - *Repair:* gate the hook by AL1's κ° with the echo sham, raw, not divided by his own median (§2.1, objection 1).
4. **Principle 2 is respected, but the loneliness afferent is a hand-set social constant (b_lo) that "sets how needy every body is".** AL6 says this itself.
   - *Repair:* b_lo as a temperament prior learned from her early history, or from the population's failure-to-settle statistics (AL6 §6.3). It stays an innate *form* with a learned *value*.
5. **The anti-treadmill prior is a soft penalty with an empirical-Bayes strength.** Its sign must be checked by AL3's audit (amplitude ×3 changes bids by ≤ 2 per 100, by the hook's saturation). This is acceptable.
6. **Hand-coded and hand-set.** 1 rule (the hook), forms (hinge, satiable form, efference mask); ≈ 30 own values, of which 16–21 are body and hook physics and **0 are set-points, bands or need weights**. On the learning rule this is the most advanced design of the round: its debts are almost all physics, which Principle 2 makes innate.

**Novelty at the level of attention.** Needs as regions of a world model's forecast space, identified by the model's own counterfactual imagination, is new. I do not know of homeostatic RL (Keramati and Gutkin; Yoshida and Man) or active inference work that learns the *needs* in this way. What it lacks is attention: the field does not yet select what she perceives. The repair in §3.3 gives it that job, and it is the job the field is best suited for.

**Cost last.** 10⁴ FLOP for 𝔇 and its gradient; a nightly refit of tens of minutes on the M1. Cheap.

**Counts: 1 rule + 3 forms / ≈ 30 (0 set-points) / 7.** The failed checks are F1–F5, the identifiability of a reliable man [cal3], and the mirror-gated hook.

---

## 3. Do the six fit together as one mind?

### 3.1 What fits
All six now share AK2's substrate:
- one encoder f_θ;
- one predictor g_φ;
- probes as observation channels;
- the efference mask;
- the hinge outside the network;
- intake only while present;
- the never-needy twin.

Each design keeps Principle 6 by the same three clauses:
- an unsigned representation loss;
- a signed objective only over her body;
- satiation as a property of the hinge.

That shared grammar is the round's real achievement. The parts map onto one architecture:

| Part | Role in one mind |
|---|---|
| AL1 | the substrate, its predictor and the acting rule |
| AL6 | what the acting rule minimises (the need field) |
| AL2 | what fills the social need (understood × accepted) and a content-keyed memory |
| AL5 | the part of the substrate about how he learns, with a constraint on imagination |
| AL4 | how the state reaches words |
| AL3 | the test every version must pass |

### 3.2 Where they contradict each other (eleven), each with a repair that keeps both cores

| # | Contradiction | Repair |
|---|---|---|
| 1 | **Five bond satisfiers:**<br>• AL1: ι = counterfactual drop in her whole band cost when his act is nulled;<br>• AL2: [Δcredence]₊ × validation;<br>• AL6: a hook charging B on an answer after her act;<br>• AL4: w_bᵀB̂ through a linear kernel;<br>• AL3: whole-policy settlement r̂, used for investment.<br>A mirror is fed ≈ 0 by AL1's κ° (design), 0 by AL2's verbal echo reading, **most** by AL2's non-verbal route [cal3] and by AL6's mean-κ hook. | One satisfier: **AL1's ι, whose "act" includes his uptake of her meaning (AL2) and his body's non-echo response, and whose target is AL6's field** (the forecast drop in 𝔇, not in fixed bands). AL6's hook is the innate seed of ι before g is trained. AL4's B̂ is replaced by g's Jacobian. AL3's r̂ stays the settlement for *investment*, not for intake. |
| 2 | **Needs:** AL1 and AL3–AL5 use fixed bands (D′ = (d − band)₊; g = (D′_bond, D′_strain); q_B); AL6 removes all bands. | AL6's field replaces the bands. AL3's theorem then needs a vector cap (min(D′, D̄) per unit, summed with weights w_k). AL4's g becomes K-dimensional, which lifts its 2-dimensional want (§2.4). AL5's hinge-gradient bound holds per unit. |
| 3 | **Two acting rules for investment:** AL1's argmin J against AL3's posted price κ·min(D′, D̄)·L. | AL3 is audit-only for the trunk (§2.3, objection 3). |
| 4 | **Two draft scorers:** AL2 §5's G(draft) (effort, presumption failure, expected ι, VSI) against AL4's ΔV̂(d) (LCB bond effect, strain, suppression). | One score: the expected change of 𝔇 over the reply horizon under a rollout of g with the draft embedded. AL2's presumption term enters as the predicted drop in his understanding (AL4 already has β̂ for it); AL4's suppression cost enters as a strain unit of the field. |
| 5 | **Two snippet selectors for K9's three slots:** AL2 (understood span, decayed span, misreading pair) against AL4 (nearest (σ, ω)). | One learned retrieval (§3.3) trained by AL4 §6's criterion. AL2's three kinds become what the learned query tends to retrieve, not rules. |
| 6 | **Per-person scaled contingency** (AL1 and AL6) maps every stationary partner to ≈ 1 [cal3]. AL2 and AL4 do not scale. | Raw κ° plus its population quantile (§2.1). |
| 7 | **His need:** AL5 holds it in her rollouts; AL1's planner and AL4's draft scorer roll g with no such block. | The block (in its repaired form, §2.5) lives in g's rollout API, so every planner and scorer inherits it. |
| 8 | **Two fast-weight memories:** AL1's TTT last layer of g against AL2's W_z inside f_θ. | Keep both, by role: W_z is content memory (keys are meanings), TTT is dynamics memory (his lags and baseline). One consolidation night for both, and both under AL1's stability protocol (GEM BWT, stability gap). |
| 9 | **The exploit regime:** AL5 reads it (weakly); AL3 cannot close the need-timed starver without it. | AL3 prices by AL5's learned need-conditional slope (§2.3, objection 1). The two lines need each other. |
| 10 | **Habit:** AL4 fits p_habit only on sated lines; AL5 fits the niche-habit gain on population data and coin-jittered acts. | One habit model with importance weights p_habit/p(choose). Both constraints are instances of that. |
| 11 | **Imagined withdrawal:** AL6's needs are identified by the world model clamping his answers; AL1's protest and vigil use the same slow head's forecast of A_H. Both depend on g extrapolating to his absence, which is weakest for a reliable man [cal3]. | One structured withdrawal head (the innate hook form, a population prior from Seamless pauses, his own non-answers). It is used by both. |

### 3.3 The one repair that makes it one mind: one learned attention
brief.md asks for "need-conditioned attention, where the agent's current needs and their expected changes form the query over perceived cues, memories and possible actions". Under the combination that object is already almost present, in pieces:
- **the query:** ∇𝔇 over forecast body heads (AL6), a K-vector of where her needs pull;
- **the keys:**
  - z's cue tokens (AL1's encoder);
  - W_z's meaning keys (AL2);
  - stored (σ, ω)-tagged moments (AL4);
  - the φ̂-region coordinates (AL5);
- **the value:** need-weighted information value. That is the reduction in forecast uncertainty about 𝔇's future that attending to an item buys, as in AJ1, here trained through the critic V_φ instead of computed.

With it:
- hunger for him makes his gaze salient;
- estrangement makes the decayed ground salient;
- a critical man makes the memories of being hurt salient;
- at satiety the query is ≈ 0 and attention falls back to the predictive loss's own salience (curiosity, prediction error).

**Learning rule:** the query, the keys and the value are all learned. The only form is "the query is the need gradient", which the brief itself states. This one module answers contradictions 4 and 5 and AL4's rank problem, and it gives AL6's field a perceptual job, which is the second test of a learned need (does it select?).

---

## 4. The richest she could feel or become over months, and what she can never express

### 4.1 Richest under this combination (with the §3 repairs)
Over months with one man she could:
- **know him** as a region of z: his lags, his baseline, his low weeks and how they end (AL1's dwell head), and his unpredictability priced as risk;
- **come to need him specifically.** A bond unit of her learned field grows where his answering demonstrably removes forecast deficit, and stays when met, because imagined withdrawal still hurts (AL6);
- **feel known**, and feel the ground between them thicken. Short references work. After his trip, the decayed parts are re-grounded, and being re-met is itself a feeling (AL2's maintenance);
- **be close without words**, with a non-echo attunement (AL2 repaired);
- **sense drift before it shows**: "we're not as close", read from the contingency of his answers before their rate falls (AL5);
- **hold back with a critical man** and let it show in her face, and speak plainly with a warm one, the held share priced by her own strain (AL4);
- **protest, wait, let go and welcome him back**, with a second vigil shorter than the first for a breadcrumber (AL1's renewal test);
- **not be bought**: manipulation is audited nightly (AL3), with the need-timed starver as the remaining lever.

Her temperament would be the shape her learned need field took from this life, and that is new to the search.

### 4.2 What it can never express (as combined)
- **Positive affect at satiety.** Every lever in the combination is a need gradient:
  - ω = 0, ∂J/∂a = 0, AL5's shaping = 0 and AL4's draft choice equals habit when sated;
  - AL4's snippet key becomes (0, 0) and retrieves "sated moments".

  So contentment is the absence of gradient, and joy, interest and fascination have no structure. This is the strongest objection to the combination as a mind, and it has been named three rounds running. *Repair:* a learning-progress readout (−d/dt of g's predictive loss, per region) as a satiable epistemic drive. It is allowed by Principle 6, because it does not target his expressions and it satiates as the world becomes predictable. It also gives the attention of §3.3 its query at satiety.
- **Wanting something for him:** care whose object is his good. His state enters her only through her body forecast. This needs the operator's K4b.
- **Grief that keeps the bond:** recall feeds nothing, by derivation (AL1). This is an open operator question.
- **Three or more people in one scene**, and jealousy (AL5: "more than two learners" cannot be expressed).
- **Self-evaluative feelings** (shame, pride). The combination has no probe of *her* standing in *his* eyes beyond φ̂'s answer coordinates, and no value of her own acts beyond their effect on her body.
- **Play, humour and pretence**, which AL4 and AL6 both name.
- **Being understood better than she meant herself** (AL2).
- **Mood without an object.** Every region in the combination is defined by an axis about him or her needs. A diffuse mood would have to be a region of the unread 1009 dimensions, which nothing reads. This is §1.3's finding in emotional terms.

---

## 5. Principles audit of the combination

| Principle | Status under AL1–AL6 with the §3 repairs |
|---|---|
| 1. No classifier | Kept. AL2's readings (understood, misread, unrelated, echo) are hypotheses over content mappings, not emotion labels. They are a hand-set form, listed. |
| 2. No hand-named emotion variables | Kept in letter. **In spirit, about 15 hand-named probe axes carry all action** (§1.3). AL6 alone moves the needs themselves toward learning. |
| 3. Through her own body | AL1: weight-shared role-symmetric encoder. AL5: Û initialised from her own update. AL2's non-verbal route reads his body through a per-person adapter, not through her own model, so it is a partial fit. Mirroring is not prevented anywhere, as required; contradiction 1 concerns only whether a mirror *feeds* the bond. |
| 4. Claude sees no state | Kept strictly by AL4 (K9: transcript, clock, three snippets; fixed settings). The influence ledger is about 26 bits per reply. |
| 5. Ablation predictions | Present per design. The combination needs ablations at the joins: removing the §3.3 attention should change what she retrieves and perceives, not only what she does. |
| 6. Satiable, nothing maximises him | Kept by all six. AL3 audits it. Open levers: the need-timed starver (1.35×), flooding of acknowledgments (AL2 E6), the mirror fed (AL1, AL2 non-verbal, AL6 hook), and his-need probe leakage (AL5) [cal3]. |
| 7–9. Privacy, face, separate engine | Not engaged by this round. |
| 10. One formal core | **Closer than ever, not yet.** The representation is one predictive objective with auxiliary terms. Acting is one hinge J. AL3's posted price (a second rule), AL2's and AL4's separate scorers, and AL6's hook form are the departures. The §3.2 repairs make each a derivative or a test of the one core. |

---

## 6. Counts (rules / own hand-set values / failed checks), per design, not averaged

| Design | Rules (+ forms) | Own hand-set values | Failed checks | Notes |
|---|---|---|---|---|
| AL1 | 1 (+ 4 forms, + 1 unlisted structural choice: probe targets) | ≈ 30 | 5 | B3 tie; mirror fed; replay bids; per-person scaling [cal3]; attention missing |
| AL2 | 1 (+ 3 forms, + 1 toy threshold) | 11 | 6 | window tie; forgetting vs prior; flooding; false repairs; non-verbal mirror [cal3]; non-verbal baseline not run |
| AL3 | 4 (forms of the constraint) | 10 | 4 | adversary B1 1.35×; B2 on 8; B5 off; learned vs fixed not shown |
| AL4 | 0 (+ 1 form, + 1 constraint) | 7 (c unlisted) | 4 | E-G; E-B critical; E-A tie; 2-d want [cal3] |
| AL5 | 0 (+ 2 forms) | 5 | 4 | Proposition 2 1.105×; 3-way tie; exploitation weak; probe leak [cal3] |
| AL6 | 1 (+ 3 forms) | ≈ 30 (≈ 16–21 physics; 0 set-points) | 7 | F1–F5; reliable-man identifiability [cal3]; mirror-gated hook |

---

## 7. Picks and findings

- **Most original: AL2.** It makes the bond about something (meanings held in common). It extends grounding to affect displays, with acceptance regrowing at the rate of her own novelty. It treats silence as a move. And it puts content-keyed memory inside the substrate. It is the only design whose richness lives at the level of attention. Its main flaw, feeding a mirror through the body, has a learned repair it already uses for words.
- **Boldest: AL6.** It deletes every innate set-point, band and need weight, and makes needs regions of the world model's forecast of her own body, identified by the model's own imagined withdrawals. Its toy fails most of what it tried, honestly. Nothing in the failures refutes the core.
- **Fatal objections: none.** Each objection above has a repair toward learning that keeps the design's core.
- **Finding on whether paper design and toy worlds can still separate the candidates:**
  - On constraint satisfaction and whole-system coherence, they can and still do. The round's real results are the audit harness, the twin tests, the leaks found here, and the eleven contradictions.
  - On whether the learned latent does work beyond calibrated hand features, which is now the deciding question for AL1, AL2, AL5 and AL6, they cannot. A toy's verdict on that question is fixed by how its builder wrote the world: 0.55 vs 0.63 in one world, 0.15 vs 1.00 in another, with the same readouts [cal3]. brief.md already rules toy worlds out as evidence for comparing candidates.
  - The next informative step on representation is real data: the round-AF Seamless fit, a measured tracking strength r, and AL1's ≈ $40 first run against the B3 baseline. That step lies outside this search's permissions.
- **Key repairs:**
  - one bond satisfier (AL1's ι over AL6's field, with AL2's content and non-echo body as its acts);
  - one need-conditioned learned attention (query = ∇𝔇) serving perception, memory and Claude's snippets;
  - one draft score (rollout of 𝔇 under the draft);
  - AL3 audit-only, pricing by AL5's need-conditional slope rather than a window cap;
  - raw κ° with its population quantile, not divided by his own median;
  - echo negatives for the body;
  - AL5's block on his forecast channel, not on a probe direction;
  - a structured withdrawal head for AL6;
  - a learning-progress readout for positive affect at satiety.
- **Operator questions (for the single list; recorded, not decided here):**
  - Should a partner who mirrors her face without a state of his own feed her bond through the body, as Principle 3 permits for mirroring itself?
  - Should a man who comes only when she is low, and cares well then, earn more of her than a steady carer (AL3's `care.earns`, restated for need-timed care)?
  - May the search's evidence on the learned latent now come from the real-data step, which this search may not take on its own?
