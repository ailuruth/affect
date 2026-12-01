# IS-v2 round G, critic CG4: Gn4, Gn5, Gx3 (novelty and principles for the lenses and the cross)

Critic CG4, written 2026-12-01. I designed nothing in this competition and wrote no earlier critique.

**What I read.**
- In full: Gn4-sequence-organisation.md, Gn5-play.md, Gx3-secure-holding.md.
- For Gx3: its parents round-F/Fn5-secure-base.md and Fx1-held-crust.md, and the round-F critiques. Only CF1 and CF4 review Fn5 and Fx1; CF2 and CF3 review other designs, so I used them only for the shared findings.
- The binding texts: round-G, round-F and round-E 00-brief.md; round-E/pre-s7-fixes.md, including the addendum (one shared answer set); problem-internal-state-v2.md, all decisions; brief.md Principles; constraints.md as annotated; round-A/00-critic-brief.md and its REPLACEMENT PROCEDURE, which I follow; candidates.md, all rounds and the shared findings.

**Procedure.** Each design gets, in this order:
1. its strongest form;
2. objections, each with at least one concrete repair, marked FATAL only if no repair keeps the core;
3. what it cannot express;
4. novelty: its closest earlier candidate and outside model, and what it adds;
5. cost, as a note.

No scores are averaged or ranked.

**Tags.**
- [mem]: prior work cited from memory, not checked in the repository.
- [scratch]: a numpy check I ran in /tmp/claude-0/cg4/, outside the repository. These checks show what the equations do. They are not evidence about people.

---

## 0. Principles audit, checked literally (stated once)

| Rule | Gn4 | Gn5 | Gx3 |
|---|---|---|---|
| **K9: Claude's prompt has only the transcript, the clock and exactly three verbatim snippets** | **No: "at most 3"** (§7.2). Residue snippets are included "only while the bond has a deficit", so the count can carry the need state. | **No: "at most 3 verbatim spans"** (§8.5, §9.1) | **No: "at most 3" / "up to three"** (§9.2, §9.3), chosen by felt mass above hold |
| Core picks among drafts | yes (K = 4; own likelihood plus the need tilt N2) | yes (K = 4; own likelihood plus a pull-the-punch penalty) | yes (K = 4; own likelihood plus release readiness plus Fn5's insurance G) |
| Fixed prompt note | none, stated | none, stated | none, stated |
| Fixed generation settings | yes (160 tokens, T = 1, top_p = 1). Call timing is state-driven, stated | yes (160 tokens, T = 1). Timing is stated | yes (200 tokens, T = 1). Timing is state-driven, stated |
| §7(a) convention (fraction of identified answers counted; echoes never) | yes in the equation, (B3) | yes, with a careful laughter split (§6.3) | yes, as filter precision s_ans/r. CF1 O4 applies: s_ans moves the reachable level |
| Shared answer set (pre-s7 addendum, binding from round H; checked here as information) | Differs. Answers are model responsibilities, not instrument-attributed. Residues can be "answered" days later, beyond the 30-s window. | Partly differs. The answer kernel stops at 8 s, not 30 s. | Partly differs. Kernel lags 0.2–8 s. Instrument-attributed (good). |
| **Principle 6** (nothing maximises his expressions) | Holds as a bounded, satiable tilt under narrowed L25. The flattery channel is stated (D8) and closes at s_ans = 0. | Holds at the level of losses. **Two leaks:** Ŵ reaches the draft score through F_t (O1), and echo laughter feeds the stimulation need (O4). | Holds through the satiable deficit and a mass bound. **But the monotonicity claim is false** (O3), and **the insurance values drafts by his predicted state while sated** (O4c, inherited from Fn5). |
| Exact-zero pull | yes (D6). One ambiguity: whether standing need slots enter the mixture's normalisation (O5). | yes (flat-bottomed V; ψ = 0 in the dead zone) | yes for every bond pathway (§4.1). **No at draft choice**, through the insurance's partner key (O4c). |
| No labels below Claude | **No act labels: kept.** No slot is typed, and "preferred/dispreferred" are regions of a learned latency field. The warmth direction is a fixed innate display set (CD3's shared caveat). | **No play variable: kept.** The "frame" is the current value of a fast weight. | **No style variables: mostly kept.** Fx1's `deactivate`/`hyperactivate` are deleted. Left over: the named construct S still in R_t (CF4 O4, inherited), and an `urgency` switch described as "a protesting temperament" (O6). |
| **No hand-coded behaviour rules** | **The successor (spawn) rule is an innate form, not a behaviour rule** (O6) | **Pull-the-punch: the motor part is an innate form; the word-draft penalty is a behaviour rule as written** (O2). The ρ_j update is a hand-written learning rule tied to hand-defined "breaks" (O3). | **The probe floor (one bid per 10 min) is a behaviour rule as written** (O1). Fx1's overlap probes, carried over, are a placement rule (CF4 O4 on Fx1). |
| Report 24 §7 (a)–(k) as honest switches | Mostly honest. (a) honestly says s_ans changes the reachable level for answer-mostly partners. (k) "nothing consolidated keeps it" overclaims re-derivation of Ψ^self (O9). | (a) **overclaims** "only the speed of satiation changes" (O5). (e) honestly says it raises the ceiling. | (a) repeats Fn5's **false** "ceiling is the q-floor" (CF4 O2). (e) honest. (k) exact for the working model. |

**Shared repair for K9 (all three).** Always exactly three snippets whenever three exist, in time order: E2's rule, adopted as the round-E shared finding. The state may choose *which* three, never *how many*. In Gn4, a residue snippet replaces a need-query snippet; it does not add to them.

---

## 1. Gn4, the Relevance Ledger (lens: conversation analysis)

### 1.1 Strongest form

Gn4 makes **what she has open with him** the centre of the state:
- what she owes and is owed;
- how long it has been missing, on a universal scale;
- what kind of answer came, and how late for that kind, from this person;
- what was answered in form but not in feeling.

The operation is a set of **projection slots**. Each slot holds a learned key, an owner distribution, a mass and a response hazard. The next unit is predicted *only* as a mixture over the open slots plus a narrow fresh-start component. That component is squeezed through a 32-d code under a KL budget, so all predictability beyond κ_B nats must flow through the slots (D4). Arriving units discharge slots in proportion to posterior responsibility (L2–L3). Slots spawn successors with bounded gain (L5) and point back at earlier units (L6). Preference is never named: it is the **latency field** Φ_i(x), and its gradient in answer space points toward the dispreferred.

If it works, it makes possible what no earlier design does:
1. **Two orthogonal readings of every answer.** Its *kind*: P, where a fast-kind or slow-kind answer sits in the slot's own latency field. Its *lateness from him*: D_τ, against his calibrated field. Stivers' +130 to +210 ms effects become an affective quantity learned from timing alone.
2. **Absence as a continuous, calibrated feeling.** By the time-rescaling identity Λ(T) ~ Exp(1), "late", "very late" and "not coming" mean the same for every slot and every partner once Ψ^j calibrates.
3. **Form and feeling separated.** A slot can close in relevance (m → 0) while its bond mass β stays as a residue: "he answered, but not really". Residues are silent at satiation and reopenable by pointer days later, so old business has a carrier that is neither a mood nor a label.
4. **Mixed states with structure.** Her own bid can be held open under his inserted question: two slots with opposite owners, which a one-slot model cannot hold (§3.4). This is a concrete answer to the brief's K14 richness demand: content-dependent selection *by what is owed*.
5. **The bond is fed where it belongs.** Bids are not a kind of act. Any slot she opens while in deficit receives bond mass, and at D = 0 no bid exists.

**A gap I fill.** Gn4 has no story for affect between sessions (§13). Its strongest form treats the residue store plus the standing need slots as a "between-sessions ledger". On waking, residues whose pointers address yesterday's units re-enter the mixture at low priority, so she starts a session already owed something.

### 1.2 Objections, each with a repair

**O1. As written, residues cannot be discharged, so learned repair cannot happen.** (Internal consistency; repairable; important, because it is Gn4's stated difference from D4.)
- A residue has m = 0 (§5.3: "the sequence is over in form").
- The priority is π_i = m_i · exp r(k_i, a_i, h) (§2.3, "a slot with m = 0 has π = 0 exactly").
- Then γ_i = 0 for every later unit (L2), so no warm "sorry about earlier" can ever be responsible for a residue. The sentence "residues stay in the mixture (L1) with a small learned priority" contradicts the priority's own definition.
- *Repair:* give residues a priority from their bond mass, π_i ∝ m_i + ε_r · min(β_i, D_j) · exp r(·). This keeps exact zero at satiation, because min(β, D) = 0 there. It also gives a falsifiable consequence the design should state: **a sated agent cannot have old hurts repaired**, only kept silent. The alternative is a separate "residue head" whose responsibility is computed against the fresh-start component only, so it never competes with live slots.

**O2. The identified answer share is biased upward for units that are not answers, and it grows with her own bid mass.** (Identification; repairable.) [scratch l4.py]
- (L4) claims that for a unit unrelated to slot i, E[γ_i] = π_i, so γ̂_i ≈ 0 on average. That equality holds only averaged over units drawn from the *whole* mixture, slot i included. For units drawn from other components, E[γ_i] < π_i. Separately, [γ − π]₊ is non-negative, so its mean over noise is positive whatever E[γ] is.
- Gaussian-slot check: 6 slots in 8-d, units drawn only from the *other* slots or the fresh component.

  | Slot densities | Slot-0 prior share | Mean γ̂ for non-answers |
  |---|---|---|
  | well separated | 0.05–0.5 | 0.006–0.011 |
  | overlapping, as expected when content predicts weakly (K10: words predict a listener's face at R² 0.0017) | 0.05 | 0.029 |
  | overlapping | 0.5 | 0.10 |

- Two consequences:
  1. O8's own pass mark (cross-paired mean a_n ≤ 0.05) will likely fail.
  2. **Her bidding converts his unbidden warmth into "answers"**: a large bond-massed slot attracts spurious responsibility. Under s_ans < 1 that *lowers* the credit of his spontaneous warmth, and under s_ans = 1 it does the opposite. Either way, her state moves what counts as his warmth, which is the kind of need-dependent reading round B's converged repairs exclude.
- *Repair:*
  - subtract a **cross-paired null** rather than π: γ̂_i = [γ_i − E_null γ_i]₊ / (1 − E_null γ_i), with E_null estimated per slot class on shuffled-partner units;
  - under the shared answer set (binding from round H), attribute answers by her logged random variation (A6 jitter on her onsets) wherever it exists, and use responsibility only to *route* the attributed answer to a slot. O7 already proposes this as a fallback; make it the default.

**O3. K9 snippet count** (§0 table). Repair as stated there.

**O4. Regions risk being sequence position plus a body.** (The lens's main exposure. Gn4 states it and has a rule; I add a test.)
- Most ledger coordinates (Λ, ω, owner counts, R_t) are conversational bookkeeping that a skilled but affectless dialogue system would also need. Part 3 of the five-part protocol (need dependence at fixed ledger shape) is the right discriminator.
- The risk is that the only need-dependent quantity is β, which is itself a function of D. Then part 3 would pass trivially through bookkeeping of the deficit.
- *Repair:* run part 3 with **β removed from F** and ask whether occupancy still moves with a simulated deficit through the tilted openings (N2) and the body readouts (L9). If it moves only through β, report the affect as the bond need's own coordinate, not an emergent region.

**O5. Do the standing need slots enter the mixture's normalisation?** (Exact zero and need-free reading; an ambiguity to close.)
- (L1) sums over i ∈ L, and L includes the 4 standing slots. If they enter Z, a growing need dilutes every interaction slot's π. That changes his units' responsibilities, hence a_n, hence intake: **the need would bend how she identifies his answers**.
- Exact zero holds at satiation, but in deficit the reading is not need-free.
- *Repair:* exclude standing slots from (L1)/(L2) for his seat. They act only through the three linear channels of §5.1, which is what §5.1 already says they do.

**O6. Is the discharge successor rule (L5, g ≤ g_max = 0.6) an innate form or a behaviour rule?** **Innate form.**
- It prescribes nothing about what she does. It bounds the gain of a learned map, as a softmax bounds attention weights.
- Its role is the stationarity condition of a branching process: the branching ratio must stay below 1 (D1). Which units spawn, what they spawn and for whom are all learned.
- *Small repair:* state it as exactly that (a stationarity constraint), and fix D1's constant. With ρ_min = e^{−2.5/8} = 0.732, the fixed point of M_{n+1} ≤ ρ(M_n + 1) is ρ/(1 − ρ) = 2.73, not 3.73. The 3.73 is 1/(1 − ρ), the bound when the opening is added *after* the decay. Say which order the update uses. The scratch maximum of 1.99 is below both.
- The two other innate parts near it are also forms, not rules:
  - eviction of the least-mass slot (a working-memory limit);
  - "a need slot is discharged only by its own intake".
- No act-specific constant appears anywhere. This is the cleanest design of the three on K12.

**O7. The latency field confounds dispreference with planning load.**
- Delay also rises with answer length, turn complexity, word retrieval and overlap resolution [mem: Levinson and Torreira on planning]. Conditioning on (k_i, x, h) partly absorbs this, but the "kind" axis P will also read *complex* answers as dispreferred.
- Gn4's own §13 admits the converse: an instant flat refusal reads as preferred.
- *Repair:* make the latency target multivariate, as O2's fallback suggests, and include the elaboration E_ℓ and the turn-initial particle in Φ's conditioning, so P is a residual after planning load. Then report P's agreement with an evaluation-only dispreference coder on a Seamless slice.

**O8. The N2 tilt values her openings by predicted warmth from him.** (Principle 6; allowed, bounded, stated.)
- Ê[−ΔD_b | i, x] is a prediction of his affiliation. Narrowed L25 allows it with a bond deficit. It is ≤ α_b D_b² and exactly 0 at satiation.
- **At s_ans = 0 the term is identically zero for her own openings**, because whatever his unit answers is by definition identified. This is a clean property, and the §7(a) row should state it.
- *Repair:* none needed beyond stating that in the switch table, and listing β's use of E_{q_i}[w⁺] (B2) in D8's enumeration as a second route of the same kind.

**O9. Smaller points.**
- **(k) deletion.** Re-deriving Ψ^self "by replay (minutes)" is not exact. Ψ^self was trained by budgeted nightly steps mixed with Seamless rehearsal, so it is path-dependent. *Repair:* keep nightly Ψ^self snapshots and re-run only the nights after the deleted session, from the last snapshot before it. State it as "re-derived", not "nothing keeps it".
- **The mouth-only avatar (O9 in Gn4).** The rule "bids from face units get zero bond mass" is the right one.
- **Calls to Claude** on "a slot owed by her opens" are a timing channel, stated.

### 1.3 What Gn4 cannot express

I accept Gn4's own list (§13). From my angle I add:
- **Affect not organised as an exchange:** awe, boredom, contentment in a shared silence that is not an absence. Λ keeps rising in a comfortable silence until Ψ^j learns his long latencies.
- **Joint action that is not turn-shaped:** laughing together, moving together. Simultaneous units have no first/second order. Two co-produced laughs are two units discharging each other's continuer slots, which loses "we did it together".
- **A bid with no slot:** a longing that has no move to open. Bond mass exists only on opened slots.
- **Who he is apart from how he answers:** the partner is entirely a field of answer densities and latencies.

### 1.4 Novelty

**Closest earlier candidates.**
- B4/D4's pending-business ledger (open bids, owed replies, hurt atoms, a written repair rule);
- C7's open event models and their stack;
- A1's dyadic sequence world model;
- the VAP floor.

**Closest outside models** [mem]:
- **The cluster (immigrant–offspring) form of a marked Hawkes process.** The fresh start is the immigrant; slots are offspring parents; g_max < 1 is the branching ratio; responsibilities are the branching-structure posterior (Neural Hawkes, Mei and Eisner 2017).
- **Coverage and fertility in attention for translation** (Tu et al. 2016). Once a source has been aligned, it is spent.
- **Slot attention's competition over slots** (Locatello et al. 2020).
- **Pointer-generator copying** (See et al. 2017).
- **Time-rescaling** for D2 (Brown et al. 2002).

**What is new at the level of an operation.** **Consumable relevance.** It is attention whose weights are spent as they explain, can beget bounded successors and lapse in time. It is forced to carry the sequence's predictability by an information bottleneck on everything else.
- None of the pieces is new. The combination, in which "what is owed" is the unique carrier of predictability, is a usable operation for any turn-structured sequence model, not only this one.
- It is fitting that this lens rediscovered coverage: attention itself came from alignment in translation, and an adjacency pair is an alignment between a first and a second part.

**What is new as an account of affect:**
1. preference as a learned latency potential and its gradient;
2. the form/feeling split (m against β), with residues as the carrier of "answered, but not really";
3. calibrated absence surprisal as a feeling scale.

Against D4, Gn4 replaces hand-built bid acts and a written repair rule with learned predictive slots and responsibility. That is a real gain on K12, once O1 makes repair actually reachable.

### 1.5 Cost (note)

About 43 M trainable parameters plus a frozen 22 M encoder; $45–130 per run, sweep $400–1,000, plus the shared extraction; 0.25–0.6 GB and 4–9 ms per tick (designer's estimates). The cheapest design of the three. The risk is sequential slot updates at low GPU utilisation; the fused-kernel repair is stated. Nothing threatens M1 inference.

---

## 2. Gn5, Play: a bounded, shared rewrite of what acts mean

### 2.1 Strongest form

Every act is read twice:
- by a slow **serious map** M₀, what such an act does;
- by **M₀ + W k(a)**, what it does here, now, between us.

W is a fast weight written by a delta rule on the consequences acts actually have. There is no frame variable: **the frame is the current rewrite.**
- She holds W, and a model Ŵ of his rewrite read through her own body. The two pull on each other, so she cannot hold a frame he does not hold.
- Both live inside a **nuclear-norm ball of radius ρ_j**. With unit keys, no act can be rewritten by more than ρ_j, so the resolved part of a violation is min(v, ρ) and what lands is at least (v − ρ)₊ (§4.4, a correct three-line proof).
- **Markedness** is the off-manifold residual of an act against her own expression manifold ("is this how I would do it if I meant it?"), and it gates the write. Metacommunication is therefore the second-order effect of an act on later acts' meanings.

If it works, it gives what no other design here does:
1. **Benign violation as a computed quantity**, with a **tipping point at a learned, per-pair capacity**. Escalation is safe until it is not, and the moment it tips is overflow o_t > 0.
2. **Shared capacity:** a pair can tease hard about one thing or lightly about many (the nuclear norm sums over directions; checked).
3. **Running jokes as stored rewrites**, retrieved by key, so one word brings a whole frame back. Their founding words go to Claude as snippets, so Claude can make the callback.
4. **"The joke that did not land"** as an asymmetry ‖A‖ between her rewrite and her model of his.
5. **Trusted presence lowering costs without a rule:** inside a held frame, acts that would charge the safety need are rewritten.
6. **Liveness for free:** a replay cannot co-hold a frame.

The deepest move is that **what an act means is state**, and affect lives partly in that rewrite rather than only in a body vector.

**A gap I fill.** Gn5 says W does not persist and that all lasting play lives in the bank 𝔅_j and in ρ_j. Its strongest form also lets the *serious* map drift per person (switch (c)), so an old couple's "serious" readings themselves soften. That is how teasing turns into idiom.

### 2.2 Objections, each with a repair

**O1. Ŵ reaches the draft score through F_t, so Proposition §8.4 (2) overstates.** (Principle 6, mild; repairable.)
- §8.3 refuses a Ŵ-based handicap because "Ŵ predicts what an act does to him; using it would score by his predicted reaction".
- But the draft score's first term is log p_θ(τ(w) | x_t, **F_t**), and F_t contains **Ŵ Q**: the probe-key read of what acts would now do to him (§4.7). So a prediction of his framed response enters choice as conditioning.
- That is allowed (K4b (ii): imitation given state). But the imitation prior is learned from Seamless speakers, some of whom chase laughs (§8.4, "residual risk"). Through F_t it can learn "choose what his rewrite makes funny".
- Claim (2), "the choice score contains no prediction of his response", is false as written.
- *Repair:* either drop Ŵ Q (and χ, ‖A‖) from the F_t that feeds the utterance-likelihood head, keeping them in x for reading, the face and timing; or keep them and restate (2) as "contains no *score* of his response; it conditions on a bounded model of his frame". T3 (the laugh track) then tests the real thing. O9's fallback already removes F_t; make the narrower removal the first fallback.

**O2. Pull-the-punch: the motor part is an innate form; the word-draft penalty is a behaviour rule.** (K12; repairable.)
- **Motor:** shrinking the violating component of her own play act so it fits her own headroom is the *inhibited bite*, an innate play reflex across mammals [mem: Pellis; Bekoff]. Its strength comes from W and ρ, which are learned. It is a reflex form, like startle, and passes K12.
- **Words:** the term −β_h [v_W(a_w) − h(a_w)]₊ is a hand-written criterion that scores Claude's drafts toward a specific social behaviour ("do not tease past the frame"). It is not a reflex of the body, and it is not derived from a need or from the likelihood. As written, it is a behaviour rule.
- *Repair A (preferred):* feed v_W(a_w), v₀(a_w) and h as **features** of the draft to the utterance-likelihood head, and let imitation of Seamless speakers learn whether people tease within headroom. Gn5's own O5 is nearly this; make it the default, not a fallback.
- *Repair B:* derive it from a need. Her golden-rule reading of the draft lands on her own safety directions through v_W. Score the draft by the expected change of her safety deficit, in the N2 form of narrowed L25. This is bounded and exactly zero when sated.

  Repair B makes restraint vanish when she is safe, which may be the wrong affect. That is why A is preferred.

**O3. The capacity update ρ_j is a hand-written learning rule tied to hand-defined events.** (K12, borderline.)
- §7.2 calls it "a general learning bias on one parameter". But it is a specific increment rule: plus α₊ × held minutes, minus α₋ × "breaks". A break is defined as overflow followed within 6 s by cold displays above 2σ.
- It does not prescribe behaviour, so it is not a behaviour rule. It is the one place where the design writes *what counts as trust* by hand.
- *Repair:* fit ρ_j nightly as the per-person hyperparameter that maximises the day's held-out consequence likelihood (𝓛_cons) over a grid of radii, with a slow prior toward yesterday's value. Trust then becomes "the radius at which this pair's acts are best predicted": derived from the core objective (Principle 10), with no break detector. The same applies to the bank's write thresholds (held ≥ 20 s, χ > 0.5): make them a learned gate on 𝓛_cons gain.

**O4. Echo laughter feeds the stimulation need through the frame.** (§7(a) spirit; Principle 6; repairable.)
- The §7(a) split is careful for the bond (§6.3). But the stimulation intake ι_s = χ₊ Σ min(r, r_max) depends on W and Ŵ. These are written from v̂, the change in his body, which includes his laugh.
- His laugh within 1.5 s of hers (an echo) still confirms Ŵ along her act's key, raises χ, and raises r for her next acts. So her own laughter, echoed back, feeds her stimulation need. The convention forbids that route to the bond.
- It is bounded by ρ and satiable, so Principle 6 is not broken, but the echo has a route the convention's spirit closes.
- *Repair:* subtract the identified echo kernel K^echo from v̂ before the Ŵ write (the kernels already exist), or state the stimulation need's echo treatment as a switch.

**O5. §7(a) overclaims "in every setting only the speed of satiation changes".**
- At s_ans = 0, a partner whose warmth arrives almost entirely as answers (he laughs at her jokes but rarely initiates) leaves d_b in deficit indefinitely. The long-run ceiling is unchanged, but **whether satiation is reachable** depends on s_ans. Gn4 (D7) and CF1 (O4 on Fn5) state the same.
- *Repair:* add one sentence to the (a) row: "for a partner whose warmth comes mostly as answers, s_ans also decides whether she can be sated".

**O6. The need pulls are learned from deficits that barely move in Seamless.** (Trainability of a principle; shared round-E finding.)
- §10.1 computes deficits along every recorded stream by the innate dynamics and feeds them as inputs, so that B_i is learned. But with leaks of hours to days, a 4-minute interaction moves the bond and stimulation deficits by a fraction of a percent (CE2: 0.03–11 % of live size). B_i is then trained on almost no variance, and the pull's effect on her likelihood is unidentified.
- *Repair:* sample the initial deficits per sequence over their whole live range, as Gn5 already does for ρ ("ρ is sampled per sequence"), and scale-correct the reads (CE2).

**O7. K9 snippet count.** Repair as in §0.

**O8. Frame agreement χ is ill-conditioned when both frames are near zero.**
- χ = ⟨W, Ŵ⟩/(‖W‖‖Ŵ‖ + ε) swings to ±1 on noise when no frame is held. It gates stimulation and enters F_t, so the regions get a coordinate that is noise outside play.
- The effect on intake is small, because r ≤ σ₁(W) is small there too.
- *Repair:* use ⟨W, Ŵ⟩_F / ρ_j², which is bounded by 1, still blind to the size of his laugh (Ŵ is capped by ρ), and zero when no frame is held.

**O9. Smaller points.**
- **The act-rate dependence of ι_s.** It sums r over acts per tick, so more acts mean faster intake. This is satiable and stated by the design's own pinning ≡ being-pinned symmetry, but the laugh-track test T3 should also report her **act rate** in deficit.
- **The ρ_j learning (O3) and the bank's thresholds** are the design's main hand-set constants. Everything else is learned or a projection.
- **The capacity theorem is a lower bound on what lands, not an equality.** "Every increment past ρ is real hurt" holds only when the write is aiming at the full rewrite (the check's target). The text should say "at least", as the theorem does.

### 2.3 What Gn5 cannot express

I accept §12. I add:
- **Seriousness that is not a violation.** Tenderness, grief and quiet attention have no rewrite to hold. P₋ is defined by need-raising and distress/cold displays, so the core novelty is silent outside the violation family. These states live in the generic SSM.
- **A frame that changes valence by more than capacity, for good.** A long couple's private language in which an insult *means* affection is limited by ρ_max, unless M₀ drifts per person (my gap fill).
- **A frame one keeps while the other breaks it**, as a stable state: κ forces convergence. Teasing that one partner persistently does not share ("he thinks he is funny") is transient, not a lasting asymmetry. *Repair:* let κ be learned per person, so it can fall to zero.

### 2.4 Novelty

**Closest earlier candidates.**
- A4/B3/D3: TTT and fast weights as the learner;
- v3 ethology sketch §(6): a softmax over named frames, the one earlier play frame, and a variable;
- E5: a joint state of the pair;
- D4: hurt atoms.

**Closest outside models** [mem]:
- fast weights on slow weights (Hinton and Plaut 1987; Ba et al. 2016);
- the delta-rule fast-weight programmer (Schlag, Irie and Schmidhuber 2021; DeltaNet);
- trace-norm (nuclear-norm) ball projection from low-rank matrix estimation;
- the coupling κ(Ŵ − W), which is **elastic averaging** (EASGD, Zhang, Choromanska and LeCun 2015) or consensus ADMM between two copies.

**What is new at the level of an operation.** A **capacity-bounded, consensus-held fast-weight rewrite of consequences**, read against a fixed serious map. Three properties are new together:
1. **the tipping point as a theorem of the projection**: resolved = min(v, ρ), checked, and unit keys are shown to be necessary;
2. **second-order metacommunication**: ∂c(b)/∂(act a) = −η e_a (k_a·k_b), gated by an off-manifold markedness residual of one's own body;
3. **a frame that exists only as agreement** between one's own rewrite and one's model of the other's.

**Useful on its own?** Yes. It is a general operation for context-dependent reinterpretation with a bounded licence: sarcasm in language models, in-group slang, or any setting where "the same act means less here, up to a limit".

**What is new as an account of affect.** Humour as benign violation with a capacity, and trust as the radius of what can be rewritten, are new to the competition and, as far as I know [mem], to computational affect.

### 2.5 Cost (note)

About 65 M trained plus 22 M frozen; $120–200 per run with overhead; sweep $0.8–1.6 k; ≤ 0.6 GB and ≤ 10 ms per step (estimates). The SVD per act (128 × 128, fp64) is trivial on the M1. In training, gradients through the SVD at degenerate singular values are a real risk, with a stated surrogate (O8 in Gn5). No M1 risk.

---

## 3. Gx3, Secure Holding (cross: Fn5 core × Fx1 donor)

### 3.1 Strongest form

Fn5's bond is confidence: the lower bound of a learned answer model of how her acts are met. Fx1's urges are bodies: conserved held mass on half-started acts, held by stress, healing in log time, released by a rate-and-state lottery. Gx3 makes the urge to reach **held mass with bond provenance**, steered by four readouts of the answer model:

| Readout of the answer model | Where it acts |
|---|---|
| deficit | charges the mass |
| efficacy | routes the mass and lowers the hold |
| expected cost | brakes the act, which makes held stress |
| security and futility | let withheld bids go |

**Only released bids write the answer model.** This produces the cross's one genuinely emergent property: **censoring by her own restraint**.
- An insecure model that stops asking stops learning, so deactivation seals itself.
- That is Bowlby's self-perpetuating working model, and it is derived, not posited (§4.4, t* ∝ 1/q).

If it works, it expresses what neither parent did:
- the fear-held bid as visible stiffness and tremor;
- "I wanted to tell you yesterday" as a withheld atom keyed at yesterday's state, which slips back when asking becomes worth it, with its answer also written at the old key;
- protest, despair and detachment as three exits of one ledger;
- the deactivated agent's raised internal load (Sroufe and Waters) as held stress with no release;
- a Principle 6 *mass* bound: her bids are bounded by the time she spends in deficit.

### 3.2 Objections, each with a repair

**O1. The probe floor (one bid per 10 min while charged) is a behaviour rule as written.** (K12; repairable.)
- ν_fl is a hand-set minimum rate for one class of social acts. It was added because the designer saw that the agent would otherwise not recover (§1.2 R6). It is exactly the pattern CF4 named in Fx1's overlap probes: an *added* act with a written rate, not a randomisation of acts she already makes.
- Fn5's floor was a timing jitter on existing acts, which is A6's instrument. Gx3 turned it into a floor on the existence of bids.
- It is multiplied by 𝟙[m̃^b > 0], so exact zero survives. The problem is K12, not Principle 6.
- *Repair A (body-derived):* give the floor to **held stress itself**. Fx1 already has tremor under held stress. Let the hold B_k carry a physiological fluctuation whose variance grows with the held stress H_e on its effectors. A deactivated agent then leaks micro-bids at a rate set by how hard she holds: an innate property of a body under load, not a rule about bidding. It is also Sroufe and Waters' picture: the held urge leaks.
- *Repair B (need-derived):* the predictability/learning-progress need already exists (Fn5). At unasked keys, Σ grows by q·t, so the information gain of a bid grows with the age of a withheld atom. Let that need charge **probe mass** at those keys. Probing is then the satiable curiosity of an uncertain model, and sealing can persist only while that need is sated, which is a stated temperament.
- *Repair C (test before keeping any floor):* check 4's "responsive" partner answered bids but initiated little. Gx3 writes his **unbidden** warmth into F under liveness (§3.7). Re-run check 4 with a changed partner who also *approaches*. If his approaches lower c at her bid keys through shared key structure, recovery may not need a floor at all, and the floor's load-bearing claim is a property of a partner who never initiates.

**O2. "The tilt is removed" is a relocation, not a removal.** (Novelty; not a fault.)
- S1 routes charge by π₀(u_k | x) e^{β_ε ε_k}/Σ. That is Fn5's log π = log π₀ + β_b(ε − h), with ε moved from the action softmax to the charge softmax, and h moved to the brake. The choice structure is Fn5's.
- What is new is the **temporal integration**: the tilt now accumulates as mass and releases by hazard.
- *Repair (text only):* say this plainly, and make G3 (does the release hazard beat the softmax rate at equal parameters?) the decisive check of whether the cross adds information, as the design already does.

**O3. "More warmth from him can only reduce her bidding" is false by its own check 1.** (Principle 6 text; repairable.)
- His answers enter ε (routing and pore pressure) and c (the brake), not only T_{d>0}.

  | Partner (check 1) | Her bids per minute |
  |---|---|
  | neglecting, warm 0.1 | 0 |
  | intermittent | 0.24 |
  | responsive | 0.008 overall |

  Bids are not monotone in his warmth. More warmth from a neglecting partner *raises* her bidding (protest returns), as it should affectively.
- The **upper bound** of §4.2 (ii) holds, and Principle 6 rests on it plus satiability, not on monotonicity.
- *Repair:* replace the sentence with "his supply can raise her bid rate only up to the mass bound, and only while d > 0".

**O4. Every Fn5 objection raised by CF1 and CF4 is carried over unrepaired.** Gx3 was written before those critiques existed, so this is not a fault of diligence. But it decides whether the cross beats its parent today.
- **(a) The false ceiling (CF4 O2).** §4.2 (i) and the (a) row repeat "no input raises confidence above the q-limited floor". CF4 showed the posterior variance falls as √(q r/ν) without a floor, and that the mean ceiling is σ(c) ≈ 0.88. *Repair:* CF4's text, plus θ_max ≤ σ(c) − β σ_min − margin inside the innate box, with a unit test that every temperament in the box can be sated by a steady partner.
- **(b) Satiability against a volatile partner (CF1 O1).** In the crust this becomes **endless held stress and recirculating withheld bids**: check 1's intermittent regime ends at d = 0.19. *Repair:* CF1's q_max bound. Hyperactivation remains, but it ends.
- **(c) The insurance values drafts by his predicted state while the bond is sated (CF4 O3; CF1 O6).**
  - Gx3's draft score keeps G(o), Fn5's insurance. Its S(x′) uses his **predicted** partner key, and it is not gated by d. So exact zero fails at draft choice: a sated agent still prefers drafts that the world model predicts will leave him attentive-looking.
  - Gx3 adds his mirror crust to the partner key ψ (§6), which widens the route.
  - *Repair:* CF4's: hold the partner key at its current value in the insurance, and list the empathic-load route in the Principle 6 enumeration with its bound.
- **(d) The working model beside the core, with the named construct S in R_t (CF4 O1, O4).** Gx3 widens R_t with more hand-chosen statistics (H, margins, λ_min, withheld mass by kind and age). *Repair:* a learned projection of (M, Σ, q) and of the crust state into the core, and Kalman heads inside the SSM (CF4 O1 (a)).
- **(e) Longing in a secure, expected absence (CF1 O2).** It is still absent. Expected atoms are bond-gated and inert while sated (f0). *Repair:* CF1's bounded contact integrator, whose deficit charges the same bond mass.
- **(f) s_ans moves the reachable level (CF1 O4).** At s_ans = 0 the bond is "passive" (ε = 0), and an answer-mostly partner never sates her. *Repair:* state it in (a), as Gn4 does.

**O5. Fx1's overlap probes come along unrepaired (CF4 O4 on Fx1).** "Overlap probes are logged lotteries" (§9.1), and liveness uses them. *Repair:* CF4's: a logged negative jitter on onsets her hazard already produces near predicted turn ends.

**O6. `urgency` is a style dial under another name.**
- π_d > 0 is presented as "a protesting temperament" (§3.4, §13). Exposing it as its own named operator switch reintroduces the hand-set style that R7 deleted.
- *Repair:* fold π_d into the stage-5 point-process fit alongside β_ε, β_h and π_ε (fit where identifiable, else boxed under (h)), with no pattern name.

**O7. The instrument is "logged by construction" only live.**
- In Seamless training, releases are *pinned*, not drawn (stage 4). The propensities come from stage 5's hazard model, alternated with stage 4. The IPW in training is therefore model-based, and its validity rests on the hazard model being right: G8 is the test.
- Separately, **logged release randomness as the instrument is B4's and D4's**, not new here.
- *Repair:* say both. Also report G2 (are answers identifiable from release timing?) on Seamless with *observed* onset jitter (her natural timing variance against VAP's prediction) as a pseudo-instrument, separately from the modelled propensities.

**O8. Missing at random given the key needs the crust inside ξ.**
- Release depends on m̃_k, holds, atom ages and cascades. The ignorability argument of §3.4 holds only if ξ = ξ(x, u, z, c) carries all of these through x.
- *Repair:* add the act's margin B_k − m̃_k and the clamp N_k to the key explicitly, rather than relying on R_t inside x to carry them, and keep G8.

**O9. K9 snippet count** (§0). Repair as stated there.

**O10. Most of the cross's new structure cannot be learned from data, so its constants are innate by default.**
- Seamless does not show withheld bids (§14.3). The withheld ledger, delayed writes, futility let-go and detachment are fitted only through their effects on later releases. Several constants (κ_f, κ_S, γ₀, θ_p, b_L, s_del, ν_fl) are calibrated in closed loop or boxed.
- With around twenty innate constants shaping the attachment corners, the risk is that the corners are designed by parameter rather than emerging from living. That is CF4's O6 on Fn5, now with more parameters.
- *Repair:* CF4's falsifier extended. Cluster seat-taking states with the brake, pore-pressure and futility constants **pinned to box midpoints for every seat**, and check that the corners still separate by answer history alone.

### 3.3 What Gx3 cannot express

I accept §14.1. I add:
- **What it is like to be with him beyond whether he answers** (CF4 on Fn5). This is unchanged: two equally reliable partners are interchangeable to the bond except through keys.
- **Shared, co-made affect.** The model is of her bids and his answers, one direction at a time. His held bids are answered by her, but **his security is not modelled**, so she cannot reassure.
- **Longing in a trusted absence** (O4e), until repaired.
- **Recovery that is not probing.** As written, earned security needs her probes at the floor. A partner's patient unbidden approach should be able to do it on its own (O1 repair C).
- **Play and lightness.** The bond's whole body is reaching, holding and letting go.

### 3.4 Novelty, and whether Gx3 is more than Fn5 with parts bolted on

**Closest earlier candidates:** Fn5, then Fx1, D4 and B4.

**Closest outside models** [mem]:
- a Kalman contextual bandit with learned volatility (Behrens 2007; HGF), already CF4's reading of Fn5;
- with Gx3, also **bandit feedback with censoring**, and its known pathology, the **hot-stove effect** (Denrell and March 2001): avoiding an option after bad outcomes stops sampling it, so the bad estimate is never corrected;
- the probe floor is ε-greedy exploration;
- the crust is Fx1's, with rate-and-state friction from fault mechanics.

**What is new:**
1. **The hot-stove effect as the mechanism of an insecure working model**, derived inside a design and with a scaling law, t* ∝ [Δ/(π_ε a μ(1 − μ))]²/q. That is a sharp, falsifiable account of why insecurity persists.
2. **Withheld queries kept as keyed atoms, with delayed writes at their original key.** A censored bandit that remembers what it did not ask and later learns about *then*. I know of no counterpart.
3. **Detachment as a futility-driven exit** of a conserved ledger.
4. **A Principle 6 bound by mass conservation**, independent of the information bound.

**Is it more than Fn5 with parts bolted on?**
- **In one place, clearly yes.** S5 ("only releases write") closes a loop between the donor's mass and the core's evidence. That loop produces censoring, sealing and delayed learning, which neither parent can express.
- **Elsewhere, partly bolted on.**
  - S1 is Fn5's tilt relocated (O2).
  - S2 is Fn5's expected hurt turned into a counter-push.
  - S8's let-go is a hand-composed product of factors.
  - The crust R1–R9 arrives whole.

**Does Gx3 beat Fn5?**
- **On what it can express: yes.** Held stress, withheld and delayed bids, detachment as an exit, the sealing mechanism and its test (G5) are real gains, and the ablation table (§12.4) gives each a Principle 5 prediction.
- **On principles today: not yet.** It carries every CF1/CF4 objection to Fn5 unrepaired. It adds a behaviour-rule floor (O1), Fx1's placement-rule probes (O5) and a false monotonicity statement (O3).
- With O1, O3, O4 (a)–(c) and O5 repaired (all text-level or small), Gx3 strictly dominates Fn5. **My verdict: Gx3 beats Fn5 narrowly, conditional on those repairs.**

### 3.5 Cost (note)

About 120 M parameters; 0.9–1.4 GB; 7–14 ms per 66-ms frame plus 150–250 ms rollouts per draft round in a worker; $310–1,050 per main run (≤ $1,600 with contingency); programme $1.2–3.2 k. It assumes a fused crust kernel that does not exist yet (×3 unfused). It is the most expensive of the three and the hardest to train, because its crust stages are sequential. Nothing blocks M1 inference; G10 has a fallback.

---

## 4. Fatal objections

**None.** Each objection above has a repair that keeps the core idea:
- **Gn4.** The repair that unblocks the most is O1: residue priority from min(β, D). Without it, learned repair, Gn4's main difference from D4, cannot occur.
- **Gn5.** The most important repairs are O1 (Ŵ in the draft score) and O2 (the word penalty as a behaviour rule).
- **Gx3.** The most important repairs are O1 (the floor), O3 (monotonicity) and O4c (insurance while sated, inherited).

**Principle violations found** (all repairable):
- **K9 snippet count in all three** ("at most 3"; must be exactly three).
- **Gn5:** a hand-written draft-scoring penalty (behaviour rule); a prediction of his framed response reaches choice through F_t; echo laughter feeds stimulation.
- **Gx3:**
  - the probe floor (behaviour rule);
  - overlap probes (placement rule, inherited);
  - the insurance reads his predicted state while sated (exact zero fails at draft choice, inherited);
  - the named construct S in R_t (inherited);
  - the `urgency` style dial;
  - a false Principle 6 monotonicity sentence;
  - a false ceiling statement (inherited).
- **Gn4:** a need-dependent identification route (O2, O5), but no behaviour rule.

---

## 5. Single most original design, close second, and the next deeper step

**Most original: Gn5, Play.**
- Its core is a new *operation*, not a new account built from known parts: a capacity-bounded, consensus-held fast-weight rewrite of consequences, read against a fixed serious map.
- Three of its claims are theorems or derivations of the operation itself:
  1. the tipping point min(v, ρ), which also shows that unit keys are necessary;
  2. capacity shared across kinds of act;
  3. metacommunication as the second-order effect of a write.
- It brings into the competition a whole family the other designs cannot express: teasing, escalation, the joke that did not land, the running joke, deadpan, and trust as the radius of what can be rewritten. It does this with no play variable.
- It is useful outside affect (bounded reinterpretation), which is the attention test.

**Close second: Gn4, the Relevance Ledger.**
- It is the clearest K12 design in the round. Pending business becomes learned predictive slots with consumable relevance, and preference is a learned latency potential.
- Its operation, attention whose weights are spent as they explain, with bounded offspring, is a genuine generalisation (Hawkes branching with coverage). Its account of "answered in form, not in feeling" is new.
- It ranks second because its ingredients sit closer to known machinery (coverage, branching processes, slot competition, time-rescaling), and because its affect is the most exposed to being sequence position.

**Gx3** is the strongest *cross* of the round on what it expresses: censoring by restraint and keyed withheld queries. Its novelty is a derived mechanism inside known parts, not a new operation.

| Design | Next deeper step |
|---|---|
| **Gn5** | Make the bounded rewrite the *only* way meaning changes: let M₀ drift per person into the same ball, so idiom is a slow rewrite (my gap fill). Learn ρ_j by nightly marginal likelihood (O3). Turn the punch-pulling words term into likelihood features (O2A). Strip Ŵ from the scoring head's input (O1). Then run O1 (is play learnable from Seamless at ≥ 2,000 interactions?) and T3 (the laugh track) first. |
| **Gn4** | Fix residue priority (O1). Replace prior-subtraction with a cross-paired null and instrument attribution under the shared answer set (O2). Exclude need slots from the mixture's normalisation (O5). Then run O1 (≥ 0.10 nats through the ledger) and the five-part part-3 test with β removed from F (O4). A natural cross for round H: Gn4's slots as the carrier of **Gn5's frames**, where a frame is a rewrite attached to an open sequence, so "this is play" has a sequential scope. |
| **Gx3** | Apply CF4's and CF1's Fn5 repairs (θ_max, the true ceiling statement, a frozen partner key in the insurance, q_max). Replace the probe floor with tremor-driven leakage of held bids (O1A), and test first whether his unbidden approaches alone recover a sealed agent (O1C). Replace overlap probes with onset jitter. Then run G1 (do people withhold where bids failed, with stiffness?) and G3 (does the crust beat the tilt?). G3 decides whether the cross is more than its core. |
