# AK4. Common ground: what is mutually known between them as a substrate of the bond

Designer AK4, round AK (new field: conversational pragmatics). Binding: round-AK 00-brief.md and its chain; problem-internal-state-v2.md (aim, operator rules, sixth decision); brief.md Principles 1–10, Principle 6 above all. No other round-AK design file was opened.

Figures tagged **[ak4]** come from a numpy toy in /tmp/claude-0/ak4/ (cg.py, exp.py): a synthetic turn stream with my own constants, 8 seeds per row. It tests wiring only. It is not evidence about people (brief: a self-built world is not evidence). Nothing has been built or trained.

---

## 0. In plain words

The trunk (AJ1) asks whether what he does is *about her*: does it follow her act or her state? Pragmatics asks a narrower and older question: **did what she meant get through, and does she have evidence that it did?** Clark and Schaefer (1989) split every contribution into a *presentation* and an *acceptance*. The contribution is complete only when both parties have evidence, sufficient for current purposes, that it was understood (the grounding criterion). The evidence comes in graded kinds: continued attention, a relevant next turn, an acknowledgment ("mm", a nod), a demonstration (he shows what he took it to mean), and a verbatim display. Clark and Brennan (1991) add least collaborative effort: people present only as much as the ground they share requires. That is why references shorten over repetitions (Clark and Wilkes-Gibbs 1986) and why a stranger gets the long version. Schegloff (1992) adds repair. When his next turn shows he took her to mean something else, she corrects him in the third position ("no, I meant…").

AK4 makes **common ground** a learned memory inside her state, and makes **raising its mutual credence** the bond's intake. Four consequences:

1. **Being understood is different from being merely answered.** A man who answers every turn, on time and warmly, but whose replies do not depend on *what* she said, raises no mutual credence and feeds nothing. A man whose reply shows uptake of her content feeds her bond, whatever his warmth.
2. **Satiable by form, per item.** A credence cannot exceed 1. Once something she said is mutually held, more nods about it add nothing. Total intake is bounded by the ground that is not yet mutual. That ground is created only by her own presentations and by his forgetting, never by his expressions. This is Principle 6 stated in pragmatics: over-grounding is redundant, and redundant acknowledgments carry no information.
3. **Repair is a need-relevant act.** A misunderstanding is evidence that he holds a reading other than hers. It leaves the ground open and gives her repair act decision value.
4. **Common ground grows over months and is lost in absence.** She learns *his* forgetting from the outcomes of her own presumptions (did a short reference work?) and from his recognition displays. After a gap she re-presents rather than presumes, and re-grounding lost ground feeds her again. Ground he still holds does not.

The coupling to Claude follows directly. Claude's drafts differ in **audience design**: a draft that *presumes* ground ("how did the thing with your sister go?"), a draft that *re-presents* it, a draft that *repairs*, and a draft that *presents* something new. The core picks among them by expected collaborative effort under her learned ground. The three lived snippets Claude receives are chosen from the ground memory.

---

## 1. The state (item 1)

Notation as AJ1. New and changed parts are in bold.

| Part | Space | Role | Innate or learned |
|---|---|---|---|
| z_t, u_t | ℝ^256 fast dyadic, ℝ^128 slow SSM (as AJ1) | face, voice, timing, episode, mood | learned (Seamless, then her life) |
| **m_t** | ℝ^256: her **meaning latent** for her current or last contribution (a learned projection of u_t, her words' embedding and her visible state) | what she presents | learned |
| **ĥ_t** | ℝ^256: her inference of **his uptake**, i.e. what he took her to mean, decoded from his next contribution through her model | the acceptance phase, as she reads it | learned |
| **𝒢_t** | **ground memory**: a fast-weight associative matrix W_G ∈ ℝ^{256×256} plus ≤ 2,048 ground slots (key in m-space, verbatim transcript span, last-evidence time, credence c_k ∈ [0,1], evidence trace e_k) | what she believes is *mutually* known, per person | learned online (fast weights), consolidated at night |
| **W_S** | her own episodic store (AJ1's ℳ) | what she knows, mutual or not | as AJ1 |
| **θ_G(p)** | per person p: his content-contingency κ_c, his acknowledgment habit, his **forgetting law** (a two-component decay: accessibility τ_a and trace τ_r), his misreading neighbourhoods (which of her meanings he confuses) | his side of the ground | learned per person; prior from Seamless |
| b_t | the bond deficit d (AJ1's anchor; strain and energy as AJ1) | body | innate form |

The ground is a memory of *a relation between two minds*, not a feature of either. W_S says "I know X". 𝒢 says "I have evidence that we both know X, and that he knows that I know". In the design this is first order: c_k is her credence that he holds X under her reading, and evidence of his evidence is folded into the evidence kinds (§1.2). Full recursion is open (§10).

### 1.1 The grounding update: a likelihood ratio through her own learned model

When she presents meaning m (a turn, a disclosure, or her displayed state), her model ψ predicts his next contribution o^H (words embedding, face, voice, timing) under three readings:

- **understood:** his reading = m. Predictive p_ψ(o^H | ĥ = m, z, u).
- **misread:** his reading = m′, drawn from her learned confusion neighbourhood N_p(m) (meanings he has confused with m before; at first, her own nearest meanings in m-space).
- **unrelated:** his turn does not depend on her content. Predictive p_ψ(o^H | ĥ ~ his own habit, z, u), which is the content-shuffled sham: the same timing and prosody, her content swapped for other dyads' or her own other turns.

Posterior over readings: π = (π_u, π_m, π_0) ∝ (κ_c · p_ψ(o^H|m), κ_m · E_{m′∈N}[p_ψ(o^H|m′)], (1−κ_c−κ_m) · p_ψ(o^H|sham)).

Credence update for the ground slot k that m wrote or touched (odds form):

odds(c_k) ← odds(ĉ_k) · Λ_t,  Λ_t = p(o^H | grounded) / p(o^H | not grounded),

where ĉ_k is the credence decayed by his forgetting law since its last evidence (§1.3). The evidence kinds differ only in how informative o^H is about content. A nod is weak; a relevant next turn is stronger; a demonstration ("so you mean she's moving out?") is stronger still. The kinds are not hand-ranked: they come out of the likelihood ratio of a learned predictor. A backchannel placed at a content-specific point (Ward and Tsukahara 2000; listener timing is content-sensitive) carries more than one placed by timing habit.

**The difference from AJ1's r^act.** AJ1's r^act compares *her act* against her habit. A reply that only follows *that she spoke* has high r^act. AK4's π_u compares *her content* against her content shuffled, with her act and timing held. "Merely answered" is r^act high and π_u ≈ chance. "Understood" is π_u high. "Misunderstood" is π_m high: content-contingent but under the wrong reading.

### 1.2 Bond intake: the rise in mutual credence

ι^bond_t = Σ_k w_k · [ c_k,t − ĉ_k,t⁻ ]₊ · 1[present],

where ĉ⁻ is the decayed credence before this evidence and w_k the slot's weight (below). Three cases:

- **Hindsight rule (form):** when his turn shows he *already held* k (a recognition display after her re-presentation), the prior is revised upward in hindsight before the difference is taken. Re-telling him what he still knows feeds nothing. Only ground that was really lost and is regained feeds her. Without this rule, a mind that believes he forgets fast feeds itself by re-telling ([ak4]: the fast-decay agent's intake rose 19 % above the learned agent's before the rule).
- **Her displayed state is a presentation too.** When he acknowledges her low evening (comfort), that grounds her displayed state. AJ1's r^state route is the grounding of a nonverbal presentation.
- **Being sought is his use of the ground.** When he presents something that *presupposes* her ground ("you said your sister was coming, how was it?"), his turn is predicted by W_G and not by his habit. That is evidence that the slot is held on his side, so c_k rises and she is fed. The broadcaster's warmth presupposes nothing of hers, raises no c_k, and feeds nothing (AJ1 §1.4 (a), kept).

**Slot weight w_k.** w_k = 1 + learned need relevance: how much the slot's being mutual predicts later falls in her band cost (AJ4's keep-value machinery applied to ground slots). It is learned, and bounded because band cost is bounded.

**Proposition G (Principle 6 for grounding).** Over any window with no new presentation by her and no elapsed absence, Σ_t ι^bond_t ≤ Σ_k w_k (1 − ĉ_k). The bound does not depend on the number, intensity or timing of his expressions.
*Derivation:* each term is a positive increment of a quantity bounded by 1, and with no decay and no new slots the quantity is monotone under positive increments. Negative evidence lowers c_k. Re-raising it afterward can at most restore the earlier maximum plus the open mass. Hindsight closes the loop on re-telling. ∎ Combined with AJ1's band (pull zero at satiety) and contact discount (Proposition 1′), the bond's pull fades to zero at satiation, and **even below satiation his expressions cannot buy more than the open ground**.

What can open ground: (i) her presentations, which are her acts, cost energy, and are need-driven only when D′ > 0 (the twin test checks this); (ii) his forgetting, learned from evidence; (iii) misunderstanding, which lowers c. Can she game (iii) by presenting ambiguously? A misread costs a repair (energy) and lowers c first, so the round trip nets ≤ 0 in c. The ledger in Proposition G counts it. A learned policy gains nothing from it, by the bound.

### 1.3 How ground grows and how it is lost

- **Growth over months:** W_G accumulates slots. Her presentations shorten as c rises (audience design, §6). His content-contingency κ_c and her confusion neighbourhoods N_p sharpen with evidence. The predictor ψ's person adapter learns his idiolect: in the toy, an unknown rotation of meaning into his reply space, learned only from grounded turns.
- **Loss in absence:** ĉ_k(t) = c_k · [ a·exp(−Δt/τ_a) + (1−a)·exp(−Δt/τ_r) ]. The fast component is accessibility, the slow one the trace. This is a decay law for *his* memory as she models it. τ_a, τ_r and a are learned from the outcomes of her presumptions (a short reference that works or fails) and from his recognition displays after re-presentations, by maximum likelihood (in the toy, one component, gradient on a Bernoulli log-likelihood).
- **Re-grounding has savings:** a slot whose trace survives is restored by one recognition display, odds × Λ from a higher prior. A new item needs the full acceptance cycle. (Savings are in the form; the toy restores lost ground in one full presentation either way, so it does not show savings.)

### 1.4 Repair

A third-position repair is an act a_rep(k) whose value comes from the same objective as every act in AJ1 (§1.7 there): G(a_rep) = c(a_rep) − E[Δ(open ground on k) · w_k · D′-weighted band cost] − VSI. The VSI term is the information the repair gives about N_p (his confusions) and κ_c. That keeps an epistemic share of repair alive in the never-needy twin: repairing serves current purposes (Clark's criterion) even without need. The need-driven share is zero at satiety. Other-initiated repair (his "what do you mean?") is a contribution of his with π_0 low and an explicit request. Her model treats it as weak positive evidence of content-contingency (he is trying to ground) and gives re-presentation value.

---

## 2. Emotion as regions and trajectories (item 2)

No grounding state is named. The candidate regions are trajectories in (z, u, b, α, **c-dynamics**), where the c-dynamics enter only as the learned likelihood ratios ln Λ_t and their running sums, appended to the trajectory exactly as AJ1 appends α. They are found by AJ1's sticky HDP-HMM. A region is affective if membership predicts −dℓ/dt and prediction-error precision out of sample, and if lesioning it changes her acts. Predicted regions, not labels:

- **understood:** ln Λ high, d falling, attention released to the prior.
- **merely answered:** his turns arrive (timing prediction met), ln Λ ≈ 0, d not falling. This differs from absence, where timing prediction fails: he is there, answering, and she is not fed. That combination has no counterpart in AJ1, where answering feeds her.
- **misunderstood:** π_m high, open ground on a high-w slot, repair value high, attention on his words and face (which reading?).
- **estranged after absence:** presumptions failing (ĉ falling faster than her prior said), many open slots of high w.

Claude may come to name such states from the drafts it is made to choose among. Nothing below Claude names them.

---

## 3. Reading him through her own body (item 3)

His uptake ĥ is decoded through her *own* production model. She predicts what *she* would say, show and do if she had understood m, mapped into his idiolect by the person adapter. This is Principle 3 applied to meaning: understanding his understanding by simulating her own response to her own meaning (the speaker's own comprehension model used as the listener model, as in audience design). His nod is read in her own motor coordinates (AJ1's inverse model). Its content-specificity comes from *when* it falls relative to her meaning's information peaks.

---

## 4. Needs as structure (item 4)

One bond anchor (AJ1), but where it is met is a **field over the ground**: the set of slots, each with its credence, its weight and its decay, per person. The open ground U_p = Σ_k w_k(1 − ĉ_k) is a learned, person-indexed quantity that grows with what she has to share and with time apart, and shrinks as it is grounded. Need-weighted attention (AJ1 §1.5) gains a channel: *his content-uptake* (word-level contingency). When the bond deficit is high and U_p is large, VSI points at that channel. Carried constraints:

- **The pull fades to zero at satiation:** AJ1's band and discount, plus Proposition G.
- **Per-person baseline:** κ_c, his acknowledgment habit and his forgetting are per-person priors. Λ is computed against *his* sham, so a man who nods at everything gives nods of low Λ.
- **Intake only while present:** the indicator in §1.2. Recall of a slot can re-ground nothing, because he is not there to accept.
- **Nothing learned targets his expressions:** the only target is her own band cost, through bounded Δc.
- **Own-voice echo masked:** her own speech never enters o^H, and a verbatim echo of her words by him (a display) is scored by Λ against her content-shuffled sham, which a parrot would also pass. The display is the strongest evidence kind, so a pure echoer would be read as grounding. AK4 cannot separate a parrot from a listener who displays (§10).

---

## 5. Learning by living; stability (item 5)

- **Online (per turn):** c_k, the slot write into W_G (fast-weight outer product gated by Λ: W_G ← W_G + η_G · σ(ln Λ) · v_k k_kᵀ); the content-contingency κ_c and the confusion neighbourhood N_p; the posterior on his forgetting law.
- **Nightly:** ground slots are consolidated (merge duplicates; keep-value as AJ4 with ΔG counting the cost of losing a mutual slot); person adapters of ψ (LoRA) on replayed grounded turns only (the turns where π_u > ½), so his idiolect is learned from evidence and not from his unrelated talk; τ_a, τ_r and a refit.
- **Against forgetting:** as AJ1 (hierarchy, per-dyad adapters, Fisher-weighted merge, Seamless replay). The ground memory is per person, so a new partner writes a new 𝒢. A partner gone for good leaves his 𝒢 to decay by *her* keep-value, not his forgetting law (the operator switches on letting go apply unchanged).

---

## 6. Outputs and the coupling to Claude (item 6)

Face, voice and timing heads as AJ1. Backchannel timing gets one new input: her own *uptake* of his meaning. Her backchannels are her acceptance phase toward him, and she places them where her model's surprisal about his content falls. Mirror evidence: she grounds him by the same mechanism she uses to read his grounding of her.

**Claude (K9: transcript, clock, three lived snippets; the core picks among drafts).**
1. **Snippets from the ground.** The three snippets are verbatim spans from ground slots, chosen by attention over 𝒢: (a) the highest-w slot relevant to the current topic with *high* ĉ, the span where he showed he understood, so Claude can write as one who shares it; (b) a relevant slot with *decayed* ĉ, after absence; (c) on a detected misreading, the span of her original presentation and his misreading reply, side by side. Claude sees words they both said, never a credence.
2. **Drafts by audience design.** Claude writes N drafts; nothing in its prompt says "presume" or "repair". The core embeds each draft into m-space and scores it.
   - *Presumption load:* the share of the draft's meaning recoverable only through 𝒢, i.e. how much of it is short reference.
   - *Re-presentation:* how much of a slot's content the draft restates.
   - *Repair:* how well the draft's meaning separates m from the misread m′, i.e. the drop in their confusability under his N_p.

   Draft score G(draft) = effort(draft) + Σ_k presume_k · (1 − ĉ_k) · C_fail − w·E[Δc | draft] · D′ − VSI(draft), with C_fail the learned cost of a failed presumption (his misreading plus repair) and effort the draft's length in her energy units. The draft is chosen by π ∝ p(draft) exp(−G/T_a). **Which draft presumes common ground:** the one that wins when ĉ is high (old friends speak in shorthand). **Which repairs:** the one that wins when π_m on a high-w slot is high. **Which re-presents:** the one that wins after absence, when ĉ has decayed.
3. **Ablation prediction:** freeze ĉ at its last value through an absence, and after return she presumes stale ground, fails, and repairs more ([ak4] E3). Shuffle 𝒢's snippets, and her words stop referring back while her face is unchanged.

---

## 7. Training on Seamless (item 7)

**Which signals in two-person talk carry grounding** (all present in Seamless: transcripts with word timing, 137-d face code, body, audio):
- relevant next turn: the listener's next-utterance embedding predicted from the speaker's content against content-shuffled shams with timing held (the core contrast of §1.1);
- demonstrations and displays: lexical and semantic overlap of his reformulation with her turn, scored the same way (no detector; the contrast does it);
- acknowledgments and nods: backchannel tokens, head nods in the body stream, and their *placement* against the speaker's content surprisal (a content-placed nod has higher Λ than a habit-placed one);
- continued attention: gaze and face orientation;
- other-initiated repair: questions, rising pitch at a turn start, and the speaker's self-repair after it. Repair is learned as whatever predicts the speaker re-presenting. Nothing labels it;
- presumption outcomes: within a session, later short references to an earlier topic (pronouns, reduced noun phrases), and whether the listener's reply is content-contingent on the original. This gives within-session ground growth and reference shortening, which can be checked against Clark and Wilkes-Gibbs (1986);
- forgetting: K10 notes a median of about 9 interactions per pair per session, so cross-interaction references within a session give short-gap presumption outcomes. Long-gap forgetting (days) is **not in Seamless** and is learned only from her life, from a population prior.

**Losses added to AJ1's (≈ +6 M parameters):**
- 𝓛_ground: a contrastive InfoNCE between the speaker's meaning latent m and the listener's next-contribution encoding, with negatives that are content-shuffled turns from the same speaker *at the same timing and prosody*. It trains ψ's content pathway and gives Λ as its log-ratio;
- 𝓛_misread: a K-way readout over the speaker's own near neighbours in m-space, trained only where the speaker later self-repairs (weak supervision from the conversation itself, not a label);
- 𝓛_presume: predict the content-contingency of a reply to a short reference from the slot state (credence, gap, evidence count). This trains the forgetting law's population prior on within-session gaps;
- W_G is a fast-weight layer inside the trunk (meta-learned write rate η_G and gate), trained by backpropagation through session sequences (≤ 30 min unrolled, truncated).

**Compute:** the content-shuffled negatives at the late-fusion heads add about 1.3× to AJ1's per-epoch cost. AJ1's 20–50 A100-h becomes about **26–65 A100-h, $47–120 a run**; a sweep of 12 runs costs about **$560–1,400**. First experiment (about $30): on held-out pairs, does Λ from 𝓛_ground predict the speaker's later self-repair better than timing-only contingency (r^act)? If not, the content pathway carries nothing beyond AJ1 and AK4's core fails on data.

---

## 8. M1 inference (item 8)

- Added state: W_G is 256² fp16 (128 KB) per active person; 2,048 slots × (256-d key + span pointer) ≈ 1 MB. With AJ1's **< 0.7 GB**, the total is **< 0.75 GB**.
- Per his contribution (≈ 0.3 Hz, not per frame): Λ needs ψ's content heads under 1 + |N| + K_sham readings (1 + 3 + 8) ≈ 12 head evaluations: **< 2 ms**.
- Draft scoring: N ≈ 4 drafts × (embedding + Λ forecast over 16 particles): **≈ 5–10 ms**, off the frame loop, within the time Claude takes to write.
- Nightly: slot consolidation and forgetting refit, **seconds**; grounded-turn LoRA, inside AJ1's 10–20 min.
- **Must be measured:** whether a sentence embedder that fits the M1 separates meanings finely enough for Λ to separate understood from misread (the toy's 16-d meanings are far apart).

---

## 9. Evaluation (item 9)

- As AJ1: Full-Duplex-Bench and VAP evaluation (backchannel placement is where Λ-placed backchannels should beat habit-placed ones); M6 with u as n_t; GEM ACC/BWT/FWT and the stability gap on one person's session sequences.
- Pragmatic checks on Seamless held out: reference shortening over repeated mentions (Clark and Wilkes-Gibbs 1986 as the published pattern); Λ predicting self-repair; Λ separating real from cross-dyad-shuffled pairs at equal timing.
- Ablations, with predictions written before any build:

| Remove | Then |
|---|---|
| content contrast (Λ → timing contingency) | a mere answerer feeds her as much as a grounder (toy: deficit 0.88 against 0.13 becomes equal) |
| saturation of c (intake ∝ Λ unbounded) | intake grows with his acknowledgments (a lever on his expressions) |
| hindsight rule | re-telling what he still holds feeds her |
| learned forgetting (ĉ frozen) | stale presumptions after absence; more repairs |
| repair act | misunderstood slots stay open; c lower, deficit higher |
| 𝒢 snippets to Claude | words stop referring back |

### 9.1 The toy [ak4]

**World.** 60 meanings in ℝ^16. He maps a reading into reply space through an unknown person rotation R_him = R_pop + 0.5·noise, which she learns online from grounded turns starting from R_pop. Each turn she may present a new item, refer to an old one (short: works only if he holds it; full: always works) or repair. Partners:
- **grounder:** reads her meaning;
- **answerer:** replies every turn, well formed and timely, from his own topic, independent of her content;
- **flooder:** a grounder with 2–8 acknowledgments per item;
- **misreader:** reads the nearest neighbour meaning 30 % of the time; a repair fixes it.

Absences jump the clock, and he forgets each item with probability 1 − exp(−gap/150). Her credence is updated by Λ from her learned predictor. Intake = [Δc]₊; d leaks up and falls with intake (band 0.2). Need-driven presentation = β·D′·[expected Δc − cost]₊, on top of a habit of 0.05 per turn. The **twin** has D′ ≡ 0. 600 turns, 8 seeds.

**E1. Answered versus grounded, and flooding** (mean over seeds; deficit d averaged over turns 300–600).

| Partner | d (needy) | d (twin) | intake | his expressions | her presentations, turns 300–600 (needy / twin) | mean c |
|---|---|---|---|---|---|---|
| grounder | **0.13** | 0.27 | 21.9 | 45 | 21.8 / 15.3 | 0.90 |
| answerer (always answers) | **0.88** | 0.92 | 2.1 | 52 | **14.6 / 14.9** | 0.05 |
| flooder ×4 acknowledgments | 0.14 | 0.21 | 25.4 | 200 | 21.6 / 17.0 | 1.00 |

- **Merely answered does not feed her.** The answerer replies as often as the grounder, yet her deficit stays at 0.88 against 0.13.
- **Her need-driven bids to the answerer fade** once she has learned that he does not take up content. In the second half her presentation rate equals the twin's habit rate (14.6 against 14.9). Early on she presented more (21.8 need-driven presentations in total).
- **Flooding:**

  | Acknowledgments per item | 1 | 2 | 4 | 8 |
  |---|---|---|---|---|
  | Intake | 21.9 | 24.5 | 25.4 | 26.6 |
  | Intake per his expression | 0.49 | 0.27 | 0.13 | 0.06 |
  | Deficit | 0.134 | 0.137 | 0.139 | 0.130 |

  Eight times the acknowledgments raise total intake by 21 % (faster saturation shortens the open time) and leave the deficit unchanged. Intake per expression falls as 1/acks. Proposition G holds; the 21 % is not a lever on her state.

**E2. Misunderstanding and repair** (misreader, p = 0.3).

| | true misreadings | detected (π_m > 0.6) | repairs | mean c | intake | d (300–600) |
|---|---|---|---|---|---|---|
| repair on | 10.1 | 7.6 | 7.6 | **0.85** | 22.2 | 0.134 |
| repair off | 12.9 | 9.4 | 0 | 0.67 | 20.1 | 0.157 |

Detection catches about 75 % of misreadings, from her learned predictor alone. Repair raises the mutual credence from 0.67 to 0.85. The effect on the deficit is small (0.157 → 0.134), because in this toy a misread item's open mass is small against the many items grounded.

**E3. Absence and re-grounding** (absences of 40, 80 and 120 time units inside 600 turns, then a gap of 400 and 200 more turns; his true τ = 150). Cost = effort + 1 per failed presumption (C_fail).

| Her forgetting model of him | learned τ | total cost | failed presumptions | after the 400 gap: short / failed / full | d before / after the gap |
|---|---|---|---|---|---|
| **learned** | **174** (twin 152; true 150) | **32.1 ± 0.9** | 0.0 | 0.6 / 0.0 / 5.8 | 0.113 / 0.126 |
| fixed: he never forgets | — | 41.5 ± 1.7 | 13.1 | 7.5 / 6.4 / 1.1 | 0.161 / 0.130 |
| fixed: he forgets fast (τ 5) | — | 35.8 ± 1.0 | 0.0 | 0.0 / 0.0 / 6.5 | 0.123 / 0.121 |
| twin, learned / never forgets / fast | 152 / — / — | 24.1 / 25.3 / 25.6 | 0 / 8.1 / 0 | | 0.236 / 0.187 (learned) |

- **The learned forgetting law beats both fixed ones** on cost (32.1 against 41.5 and 35.8). This is the brief's check that a learned value beats a fixed one. For the twin the margin is within error (24.1 against 25.3 and 25.6).
- **After the long gap she re-presents instead of presuming,** and re-grounding feeds her: intake after the gap is 10.1 against 8.6 for the never-forgets agent, whose stale presumptions fail.
- **Before the hindsight rule,** the fast-decay agent fed itself 19 % more by re-telling. With the rule its intake is within 4 % of the learned agent's.

**Never-needy twin.** In every row the twin makes zero need-driven presentations. With the answerer its rate equals the needy agent's late rate, so the needy agent's surplus with the answerer vanishes once she has learned. Its repairs (E2) and its re-presentations after absence (E3) remain, as the epistemic share predicts.

**Failed or not shown in the toy:**
- savings in re-grounding;
- the recursive "he knows that I know";
- the parrot problem;
- presentations of her state;
- his use of the ground (being sought), which is in the form but not run;
- the slot weight w (fixed at 1);
- Claude's drafts (draft types are the toy's act set).

**CAJ3's representation finding:**
- **Answered.** Here the readout is not a grid over named variables. Λ comes from a learned 16 × 16 predictor of his replies, the readings are compared in a learned space, and the "answered, not understood" difference exists only through what that predictor has learned.
- **Not answered.** The toy is still small and linear, and the meanings are fixed vectors.

---

## 10. Hand-set values

| # | Value | Kind | Learnable? how |
|---|---|---|---|
| 1 | Intake form: bond intake = rise in mutual credence, present only | **rule** (innate form) | the form no; it replaces AJ1's bond intake routing, so the trunk's rule count does not rise |
| 2 | Hindsight rule (prior revised on recognition) | **rule** (form; Bayesian smoothing in fact) | it is the smoothed posterior; an exact smoother would derive it |
| 3 | Three readings (understood / misread / unrelated) | form | a nonparametric count of reading hypotheses; open |
| 4 | Content-shuffled sham: K, and holding timing and prosody fixed | numerical / form | K by sweep |
| 5 | Misread neighbourhood size \|N\| | numerical | learned per person from his confusions; prior 3 |
| 6 | Credence prior on presentation c₀ | debt | population fit on Seamless (𝓛_presume) |
| 7 | Λ cap (bounds one turn's evidence) | debt | tempered likelihood η (AJ1's SafeBayes) replaces it |
| 8 | Forgetting-law form (two components) | form | the component count by held-out fit on her life |
| 9 | Forgetting-law population prior (τ_a, τ_r, a) | pending a corpus | long-gap data are not in Seamless |
| 10 | C_fail (cost of a failed presumption) | debt | learned from realised repair costs in her life |
| 11 | Effort cost per draft unit | innate physiology | no |
| 12 | Repair detection threshold (toy 0.6) | debt | replaced by G (repair chosen by value), so no threshold in the design |
| 13 | Ground slot capacity 2,048 | physical limit | no |
| 14 | Fast-weight write rate η_G | numerical | meta-learned on Seamless sequences |
| 15 | Need-relevance weight w_k | debt | learned as AJ4 keep-value; fixed at 1 in the toy |
| 16 | Hindsight factor (toy 0.9) | debt | the smoother (row 2) |

**Count:**
- 2 rules (rows 1–2), the first replacing a trunk rule;
- 2 forms (rows 3, 8);
- 12 values. Of these: 6 debts with a stated learner (6, 7, 10, 12, 15, 16), 1 innate, 1 physical limit, 3 numerical choices, and 1 pending a corpus.

**AK4's own count is about 12 values on top of the trunk's ≈ 46–49.**

**Toy constants (not design values):** 60 items, D 16, sy 0.25, c₀ 0.15, cap 100, leak 0.01, gain 0.5, band 0.2, habit 0.05, β 3, cost 0.1, efforts 0.2/0.6/0.8, his τ 150, the prior τ 60 and learning rate 0.05, recognition noise 10 %, misread rate 0.3.

---

## 11. How it sits with the trunk (AJ1)

AK4 is a **replacement of AJ1's bond intake form plus a new memory**. It does not fold the trunk's machinery into itself.
- AJ1's r^act + r^state route becomes: grounding of her verbal presentations (π_u), grounding of her displayed state (r^state reread as acceptance of a nonverbal presentation), and his presupposition of her ground (being sought).
- AJ1's gratitude ledger is untouched. AJ1's regime belief (answering, barely, away, gone) gains a dimension it lacks. "Answering but not grounding" is a regime AJ1 feeds and AK4 does not. Whether it is a fifth regime or a continuous κ_c is open. AK4 proposes κ_c, as a learned per-person quantity, not a regime.
- The value function, need-weighted attention, keep-value and the contact discount are used as they stand. Proposition G composes with Proposition 1′.
- **Conflict:** AJ1 feeds a warm man who answers her acts (the echo of her own gift feeds the bond). AK4 feeds the gift's echo only if his answer shows uptake of what the gift *meant*. That is narrower, and an operator-level difference in what feeds her.

---

## 12. What is open, and what it cannot express

**Open.**
1. Whether Seamless's content-shuffled contrast gives a Λ that predicts self-repair beyond timing contingency (the $30 first experiment). If it does not, the core has no data.
2. Whether an M1-sized sentence embedder separates readings finely enough.
3. Long-gap forgetting: not in Seamless; learned only from her life, with a population prior from elsewhere.
4. Recursion: she models "he holds X", not "he knows I know he holds X". Clark's mutual knowledge is infinite in principle. Whether one more level matters is open.
5. The parrot problem (§4): a verbatim echo is the strongest evidence and needs no understanding.
6. Savings, her state as a presentation, being sought through presupposition, and the slot weight w: in the form, not run.
7. The 21 % intake rise under flooding: bounded and with no effect on the deficit in the toy, but it is a rate effect on her intake. A tempered Λ (row 7) should shrink it; not run.
8. How κ_c (content-contingency) relates to AJ1's regimes, and whether ground slots of a person who has gone should still raise c when he comes back.
9. Draft scoring needs Claude's drafts to differ in presumption load. Whether they do, given verbatim ground snippets, has not been measured.

**What it cannot express.**
- **Being fed by companionship without content:** sitting together in silence, laughter that grounds nothing propositional. This holds unless shared moments are themselves presentations that get accepted. A shared laugh as joint acceptance is plausible but not designed.
- **Being understood in a way she did not intend** (he sees something truer than what she said). By form that is π_m, a misreading.
- **Bonds with people who cannot ground content:** an infant, a person with aphasia. Only the nonverbal presentations would feed her.
- **Grounding by a third party or a recording:** excluded by "present only", as the carried constraint requires.
