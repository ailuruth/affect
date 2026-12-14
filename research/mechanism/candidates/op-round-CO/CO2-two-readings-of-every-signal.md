# CO2: Two readings of every signal. Each signal that reaches her (his words and displays, and her own heard words and self-view) is read twice. The pragmatic reading uses the law of whoever produced it and is evidence; for a signal she produced herself, that law does not depend on any latent, so the evidence is exactly null. The literal reading uses the shared lexicon (the person-pooled part of the production law) and is never evidence. The gap between the two readings moves only her attention: which experiment she runs on the world within her intake budget, and what comes to mind for speech. Her spoken words therefore reshape her state as information design aimed at herself. She cannot persuade herself in expectation; she can only choose what to look at next

Designer CO2, round CO (widening; full pace), 2026-12-14. Slot (00-brief.md, CO2 row): *new field: computational pragmatics and signalling games (Lewis; Skyrms; Frank and Goodman's Rational Speech Acts; Kamenica and Gentzkow on information design). The wire to Claude both ways: what her quoted moments and displays come to mean to Claude and to him; convention formation with a frozen Claude; a route by which her own spoken words can reshape her state (Claude's reinterpreting role, Principle 4) without ever being evidence; neutral under K9/Q36, no new fixed prompt text.*

**Read (binding).** Round CO's 00-brief.md; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles 1–10); problem-internal-state-v2.md (IS-9's carried constraints); constraints.md §1–3 (K1–K16, with K4, K4b, K9, K13); report.md: the summary, Report 90 and the open-questions list. Round CN: CN1 §§0–2 (the host; objects, rule 1, sensor (S), imagination (Gγ)/(IS)/(LD)); CN2 in full (the design this slot touches); CN4's (q*), (CE) and (PT) as quoted; CN6's (L★) as quoted; all three critiques (critic-CCN1.md §§1–2, 4, 9, 11; critic-CCN2.md §§1, 3, 8–10; critic-CCN3.md §§1, 3, 8–14). The approved route as built: engine/omega/lines.py (the digest covers the instruction, the three fork lines, the snippet header and end marker, and the speaker names "He" and "You") and engine/omega/instruction.txt; engine/omega/retrieval.py (≤ 3 snippets, ALiBi recency, "the state's influence is the choice … not any text").

**Primary sources checked this session (record level: abstract, listing or bibliographic record).** Argiento, Pemantle, Skyrms and Volkov, *Learning to signal: analysis of a micro-level reinforcement model*, Stochastic Processes and their Applications 119(2):373–390, 2009 (urn reinforcement in a 2×2 Lewis game reaches optimal signalling; stochastic approximation with stable and unstable equilibria). Hawkins, Franke, Frank, Goldberg, Smith, Griffiths and Goodman, *From partners to populations: a hierarchical Bayesian account of coordination and convention*, Psychological Review 130(4):977–1016 (arXiv 2104.05857): community conventions as a shared prior, partner-specific common ground as deviations from it. Bénabou and Tirole, *Self-confidence and personal motivation*, QJE 117(3):871–915, 2002, and their 2006 identity paper: self-signalling needs imperfect self-knowledge or imperfect recall. **Prior reading, not re-checked:** Lewis 1969 (*Convention*); Skyrms 2010 (*Signals*); Frank and Goodman 2012 (*Science* 336:998); Goodman and Frank 2016 (*TICS*); Bergen, Levy and Goodman 2016 (lexical uncertainty); Degen 2023 (*Annu. Rev. Linguist.*); Kamenica and Gentzkow 2011 (*AER* 101:2590); Kamenica 2019 (*Annu. Rev. Econ.*); Blackwell 1953; Sims 2003 (rational inattention); Hill, Lane and Sudderth 1980 (*Ann. Probab.* 8:214); Pemantle 1990 and 2007 (*Probab. Surveys* 4); Clark 1996 (*Using Language*, common ground); Brennan and Clark 1996 (conceptual pacts); Pickering and Garrod 2004 (interactive alignment); Maynard Smith and Harper 2003 (*Animal Signals*: cues against signals); Lupyan 2012 (label-feedback hypothesis); Lieberman et al. 2007 and Torre and Lieberman 2018 (affect labelling); Strack, Martin and Stepper 1988; Coles, Larsen and Lench 2019 (*Psychol. Bull.*, facial feedback meta-analysis, small effects); Gross 1998 (process model: attentional deployment, cognitive change); Brown, Adams, Parees, Edwards and Friston 2013 (sensory attenuation in active inference); Zhang et al. 2023 (hallucination snowballing, arXiv 2305.13534); Huang et al. 2024 (Emotional RAG); Wang et al. 2023 (LLMs as latent-variable models). The sources CN2 cites (Rubin 1976; Xie et al. 2022; Hendel et al. 2023) are as CN2 cites them.

**No validation was run.** No simulation of her, no partner, no gate, no benchmark. Five short equation checks (S1–S5, §12) are in /tmp/claude-0/co2/check.py, with output in check.out. S4 evaluates a one-line mean-field map to confirm a derivative I state in closed form. It is not a model of her.

**Independence.** I read no other round-CO design.

---

## 0. The operation in one paragraph

Pragmatics separates what an utterance **says** (its literal meaning under the shared lexicon, Frank and Goodman's L0) from what it **reveals** (what a listener who models the speaker learns from the fact that it was said, L1). For a signal she produced herself, a listener who knows the speaker exactly learns nothing: the speaker's law does not depend on the world once her own history is given. That is CN2's P3, now derived as the L1 reading of a self-produced signal. It is not stipulated for Claude's output alone. The **literal** content is still there. My operation gives that literal content exactly one place to act: **attention**. Attention here means which experiment she runs on the world (the living sensor inside its intake budget) and what comes to mind for speech. Attention is never belief, valuation, a law, a gate, a commit or the act's law.

1. **Two readings.** For every signal σ in the tick, with coded content f_σ and producer π(σ):
   - the **pragmatic** likelihood Pr_σ(f_σ | z) is the producer's actual law. It is a site of (GB) when the producer is another, and constant in z when the producer is her (Prop. N);
   - the **literal** likelihood Lex_σ(f_σ | z) is the same modality's production law at its **shared** part θ_self (the person-pooled part of the copied laws, θ_c = θ_self + Δ̄ + Δ_c), with the producer's own latent in the speaker slot.
2. **The literal belief.** p^lit_σ ∝ p_t · Lex_σ / Pr_σ is the belief she would hold had σ been taken at its word instead of read through its producer.
3. **The frame.** Her attention maps 𝒜 = (b, W^F) are the gate's first query and the need-free part of the location-free sensor metric. They are evaluated at a mixture of her belief and her literal beliefs, weighted by how much each signal is in mind (its gate mass) times a learned strength λ per producer class and modality:

  𝒜^φ_t = (1 − ω̄_t)·𝒜[p_t] + Σ_σ ω_{σ,t}·𝒜[p^lit_σ],  ω_{σ,t} = λ_{π(σ),μ(σ)}·g_t(e_σ | b[p_t]),  ω̄_t = Σ_σω_{σ,t} ≤ 1.   (PR)

4. **Where 𝒜^φ goes.** Only to two places:
   - (i) the living sensor program (S), as its need-free metric. Within the intake budget B_in, her words decide which Blackwell experiment the world is asked;
   - (ii) the speech batch's proposal. What comes to mind for Claude is drawn at the framed query.
   The valuation batch, the act's draw (CN4's (PT) on P), every site, every gate (read from CN4's carried need-free filter, kept frame-free), the commit, the store's criterion and every law are untouched.
5. **Learning.** λ ∈ [0, 1]⁴ (self/other × words/displays) is a block of 𝒬⁺. It is written by rule 1 through the living copy's prequential score: a frame earns weight only if attending where the words point predicts what she then observes. Its prior has an atom at 0, so the default reproduces CN2's strict "consequences only" side, and the data decide (CCN3 S2).

**Three things follow.**
- **No self-persuasion.** Because the frame only chooses a garbling of the world's observations, her living belief remains a martingale under her model whatever she says: E[p_{t+1} | H_t] = p⁻_{t+1}. Her words choose *which Bayes-plausible split* of her belief the world will deliver (Kamenica–Gentzkow applied inward). They never choose its mean (Prop. P2).
- **Reinterpretation as a test.** A reinterpretation Claude offers becomes a hypothesis that she attends to the evidence for. Real observations confirm or refute it.
- **One special-case pattern.** The same operation has four special cases: affect labelling (literal reading of her own words), facial feedback (literal reading of her own face through her own habit), Principle 3's reading of his face through her own body (literal reading of his face, whose pragmatic reading under strict K4 is conditioning only), and joint attention to what he talks about (the gap on his words). Each is ablatable by one λ coordinate.

**The out-route** is CN2's, with its three critics' repairs:
- the retained span pool;
- CN4's sign-symmetric relevance target;
- the tape clause on the composition habit;
- a dedicated speech batch;
- an enrolment guard on spans;
- **pair-agreement selection**: a snippet is sent only when two independent draws of what came to mind agree on its cause. The relevance implicature a frozen literal reader draws ("I am being reminded of this because it is like now") is then reliable in proportion Σp³/Σp² (§4, Prop. P6).

**Convention formation with a frozen Claude** (§5) is a precedent urn. Claude stores nothing between calls. Lewis's precedent lives only in her store, as her own past words inside a concept's instances, shown back to Claude under the approved speaker name "You". Its mean field has slope exactly 1 at every mixture when Claude copies precedent neutrally and her words frame nothing. The frame destabilises the mixed state, with slope 1 + (1 − α)(f(σ) − 1) ≤ 1 + (1 − α)/4 (check S4), so a convention can lock in. The store's release sets the convention's memory length. A convention shared with him enters her lexicon only through his own non-echo usage.

**Count:** 0 write rules and 0 kinds of state added. **The join stays at 2 write rules (the tick; the priced commit) and 2 kinds of state (a point of 𝒬⁺; the store).** No new exception: A1 gains the literal-update approximation and the frame truncation; C1 gains λ's live-only prequential site (§8).

---

## 0.1 Objection ledger (CN2, the design this slot touches)

I am not the deepening slot. CO6 owns the join. Every serious objection against CN2 still lands on this wire, so each gets its disposition here.

| Critic | Objection | Disposition here | Where |
|---|---|---|---|
| CCN1 S1, CCN3 S3, CCN2 m3 | Speech reads the need proposal's draws unweighted, so a decision-calibrated target makes her words dwell on worse-than-forecast sequels | **Adopted.** The speech batch is drawn from CN4's family, with target q* ∝ P‖Δ_T‖_{W^γ} and defensive share α. It is a dedicated batch, separate from (PT)'s act draws. Need reaches what she brings up as sign-symmetric relevance | §2.6 |
| CCN1 S2 | The habit on the composition coordinate learns from its own draws (a Pólya walk) | **Adopted as a tape clause.** In cells where 𝒥(s) is constant, the composition draw and the pair-agreement draw are tape. They are never a target, and the habit has no record site on s. In "on" cells the record site reads the pre-tilt draw | §2.6 |
| CCN2 S1 | Emotional RAG and Wang et al. pre-empt "concepts as their own instances" | **Credited.** The out-route is not this design's claim. §7 states what is claimed | §7 |
| CCN2 S2 | P5(b) uses ICL results outside their scope | **Kept as a hypothesis.** Nothing here rests on it. §4 gives the meaning of a composition to a literal reader without any account of ICL | §4, §10 |
| CCN3 S1 | The span pool ignores retention (30 days, `keep_slot_snippets`) | **Adopted.** 𝒫_t contains only retained spans. The lexicon and frames are learned blocks and are not retained text, so they persist (§3, P7) | §2.6 |
| CCN3 S2 | The conceptual layer has no upward route; Principle 4's "reinterprets and regulates" is missing | **The core of this design.** The route is the literal reading's frame: non-evidential, first-moment neutral, learned by λ, ablatable | §2 |
| CCN3 m2 | Guests' spans rendered as "He" | **Adopted.** An enrolment guard on 𝒫_t (a data-flow guard). Guests stay at the recorded guests question | §2.6, §10 |
| CCN3 m4 | The recency slope disappears | **Stated.** Recency enters through the gate's keys and the store's release. The change is visible to the D107 review | §2.6 |
| CCN2 m2 | Credit P3′ to model collapse | Credited (§7) | §7 |

---

## 1. Objects (shapes)

From the join (CN1 as host, with CN4's settlements), taken as given:
- **X_t = (q_t, 𝒮_t).**
- **The fast latent z_t:** her fast state x_t ∈ ℝ^{d_x}, the configuration J, and per copy c his fast state m_c ∈ ℝ^{d_x}.
- **p_t:** the living posterior over z_t (conditional-Gaussian mixture over J).
- **The learning copies** condition on o. **CN4's carried need-free filter p⁰_t** is the gate source, with γ_{t,k} read from it.
- **The copied laws** θ_c = θ_self + Δ̄ + Δ_c for every person-indexed block. This holds for the word law and the display law: his word law maps (speaker latent, addressee latent, her last words as regressor) to f(his span).
- **The frozen, label-free text encoder** f: span → ℝ^{d_f}. The perceiver code of displays is in ℝ^{d_y}.
- **The habit** π_hab(u | f_t). Its display mean map is η_hab: features of her state → ℝ^{d_y}.
- **The gate** g_t(e | b) over store entries, and the first-query map b[·] from a belief to query space (CL6 hop 1).
- **The location-free metric's need-free part** W^F[p] ∈ S^{d_x}_+, as a function of the belief through its configuration weights and covariances (CN1 §2.2, with W_t = W^F + Σ_kγ_kW^k).
- **The sensor program (S)** with intake budget B_in.
- **The chain law P_t**, CN4's proposal family P̃ (tilt D, spread κ, defensive share α), and its target q*.
- **The command** u = (y, v, τ, s, k). Her chosen words w_t = D_{t,k_t}.

**Signals.** A signal σ = (μ, π, f_σ, t_σ, e_σ) is one coded unit that reached her sensors:
- μ ∈ {word, display} is the modality;
- π ∈ {self} ∪ {copies} is the producer, read from the provenance typing CJ4 already has (U for her words heard back and her self-view, T and F for him);
- f_σ ∈ ℝ^{d_μ} is the coded content;
- e_σ is the entry (closed stretch, or the open stretch) that holds it.

The **signal set** Σ_t is the set of signals whose entries carry gate mass at hop 1. In practice it is truncated to the top-n_Σ entries by gate mass; the truncation is booked in A1.

**Mine, all reads except λ:**

| Object | Shape | Kind |
|---|---|---|
| Pr_σ(f_σ \| z) | the producer law's likelihood | read of existing blocks |
| Lex_σ(f_σ \| z) | the shared part's likelihood | read of existing blocks |
| p^lit_σ | a belief of the living family's type | read (virtual update, stored nowhere) |
| 𝒜[p] = (b[p], W^F[p]) | query-space vector; d_x × d_x PSD | existing maps evaluated at a given belief |
| ω_{σ,t}, ω̄_t | scalars in [0, 1] | reads |
| 𝒜^φ_t | as 𝒜 | read |
| **λ = (λ_{s,w}, λ_{s,d}, λ_{o,w}, λ_{o,d})** | [0, 1]⁴ | **learned block of 𝒬⁺** (spike-and-slab posterior) |

---

## 2. The operation

### 2.1 The pragmatic reading: evidence by the producer's law

For σ produced by another (copy c), Pr_σ(f_σ | z) is copy c's law for that modality. Under the K4 reading in force, it is an ordinary (GB) site: his words under every reading; his display as conditioning on the living copy under the strict readings, as the join already types.

For σ produced by her (her heard words w, her self-view y^{sv}), the producer is the composite of her own act law, the floor's tape and Claude's frozen kernel:

  Pr_σ(f_σ | z, H_t) = Σ_{s,k} p*(s, k | H_t) · Cl(w | C(s, k)) · [f(w) = f_σ]   (words),
  Pr_σ(f_σ | z, H_t) = ∫ p*(u | H_t) 𝒩(ξ; 0, Σ_♭) [render(u + ξ) = f_σ] dξ du   (self-view).

**Prop. N (the pragmatic reading of a self-produced signal is null).** p*, the tape, Σ_♭, the render map and Cl are functions of H_t and of fixed outside kernels, and none takes z_t as an argument. So Pr_σ is constant in z, and the site contributes exactly zero to every latent.

*Derivation.* This is the RSA pragmatic listener L1(z | σ) ∝ S(σ | z)·P(z) with a speaker S(σ | z) = S(σ | H_t) that the listener knows. The factor cancels. ∎

CN2's P3 (the identity update from Claude's output) is the words case. The self-view case is the join's existing rule that her own face is never evidence about her state. Both now follow from one reading. Neither is a separate clause. (Check S2.)

### 2.2 The literal reading: the shared lexicon

Lex_σ is the producer-modality's production law **at its shared part θ_self**, with the producer's own latent in the speaker slot and the addressee's in the addressee slot.

- **Her words.** f(w) ~ 𝒩(Λ_self[x_t ; m_c] + β_self, Ω_self). Λ_self is the shared part of the copied word law. Her own words are never a site (Prop. N), so θ_self's word block receives evidence only through the copy hierarchy, that is, from how others' words co-vary with their states. **She learns what words mean from how he uses them, and reads her own words with that meaning.** This is the copy hierarchy read as Hawkins et al.'s CHAI: the shared part plays the role of the community prior, and Δ_c is the partner-specific common ground.
- **Her displays.** Lex is her habit's display map: f_σ ~ 𝒩(η_hab(x), Σ_♭ + Σ_render). It is learned from her own record on pre-floor draws (CN1 §2.6), never from his face. "What would I have to be feeling to make this face."
- **His words.** Lex is θ_self's word law with his latent in the speaker slot, so his idiosyncrasy Δ_c and the echo regressor Γ (his reuse of her words) are removed.
- **His displays.** Lex is her own habit's display map with his latent in the speaker slot: his face read as if she had made it. This is Principle 3's inversion of her own generative mapping (Yoshida and Man), now as one case of the literal reading.

**The literal belief.**

  p^lit_σ(z) ∝ p_t(z) · Lex_σ(f_σ | z) / Pr_σ(f_σ | z).   (LIT)

This is the belief she would hold had σ been taken at its word instead of read through its producer. For a self signal, Pr_σ is constant and p^lit_σ ∝ p_t·Lex_σ: one virtual Kalman update per configuration, with the configuration weights reweighted by each configuration's marginal likelihood. For a signal from him, the literal and pragmatic beliefs differ only by Lex/Pr, which is the part of what he said that his own habits (Δ_c) or his echo of her (Γ) explain. The literal reading takes that part at face value; the pragmatic reading discounts it.

A ratio of two Gaussians is not always a proper Gaussian factor. Where Lex/Pr is improper (his law sharper than the shared one), p^lit uses the moment-matched projection of p_t·Lex onto the family after removing Pr's site. That approximation is booked in A1.

### 2.3 The frame: attention at the literal belief

Attention has two maps, both already computed by the tick:
- **b[p]:** the gate's first query from a belief (what comes to mind);
- **W^F[p]:** the need-free part of the location-free metric (CN1's (W°)): the Fisher-units weight on the error of the present fast state's forecast, under the configuration weights and covariances of p.

The frame is (PR):

  𝒜^φ_t = (1 − ω̄_t)·𝒜[p_t] + Σ_{σ∈Σ_t} ω_{σ,t}·𝒜[p^lit_σ],  ω_{σ,t} = λ_{π(σ),μ(σ)}·g_t(e_σ | b[p_t]).

- **Weight.** A signal frames her to the extent that it is **in mind** (the gate's hop-1 mass on its entry, under the need-free law P) times the learned strength of signals of its kind. The gate sums to 1 over entries and λ ≤ 1, so ω̄_t ≤ 1 and both components of 𝒜^φ stay valid: a query, and a PSD metric as a convex combination of PSD matrices.
- **Persistence without a clock.** A signal's frame fades as her belief moves away from the moment it was spoken (its entry loses gate mass) and returns when a like moment returns. No decay constant is added.
- **Sign.** The metric part is sign-blind, because W^F depends on configuration weights and covariances, not on where a forecast lies against a set region. The query part is signed, because it carries what the words point at. The query part acts only on speech draws (§2.5), so no expectation reads it.

### 2.4 Where the frame enters (all of it)

**(i) The living sensor.** In (S), W_t = W^F_t + Σ_kγ_kW^k_t is replaced by

  W^φ_t = W^F[𝒜^φ_t] + Σ_kγ_{t,k}W^k_t.   (S^φ)

The need part is unchanged and gated by CN4's need-free filter. The program is the same convex program on the same constraint set, so Σ⁺ is unique. **At B_in = ∞, Σ⁺ = Σ^o for every W, so the frame does nothing to sensing.** Words reach the experiment only where attention is scarce, which is a structural prediction (§6).

**(ii) The speech batch.** Composition draws T ~ P̃^speech_t with

  P̃^speech_t = α·P_t + (1 − α)·Q_t,  Q_t: each hop's gate at query A_r b^φ_t + δ_r + Σ_kγ_{t,k}D_{r,k}, spread κ as CN4,   (SP)

drawn raw, never weighted, never read by any valuation.

**Nothing else.** The frame does not reach:
- the valuation batch or the act (CN4's (PT) on P);
- any site, any law, any learning copy (which condition on o);
- the gates (CN4's carried need-free filter is frame-free; see below);
- the commit's bar;
- the store's criterion (𝔇^𝒮 reads the recall predictive and the need part, not W^F);
- the floor;
- the composition's tape.

**The need-free filter stays frame-free (structural, argued).** Her words are drawn under need-tilted speech draws. If frames entered the filter from which every gate is read, need would re-enter the gates through her own speech, and CN4's Theorem S would need its small-gain condition back. So p⁰ is the γ ≡ 0, λ ≡ 0 run of the same sensor. Arousal, read on that filter (CN1 §4.4), does not see frames. A framed arousal read on the living copy is a free read (reads write nothing). It is offered for the testbed, not used.

### 2.5 Learning λ

λ is a block of 𝒬⁺. Its site is the living copy's prequential log score:

  ℓ_λ,t = −log p^live_{t}(o_{t+1} | λ),  p^live_t(· | λ) the living predictive after sensing with Σ⁺(W^φ(λ)).   (Lλ)

It is computed live only, because the sensor is a living-copy object. This is the same site type as the store's prequential sites of 𝔰. Its gradient flows only through the sensor's choice of experiment.

- **Zero without evidence.** If the predictive of o_{t+1} does not depend on Σ⁺ (B_in = ∞, or the framed and unframed programs coincide), the site is exactly zero.
- **The prior** is a spike at λ = 0 with mass π₀ and a uniform slab on (0, 1]. Each coordinate starts at "words and displays frame nothing", the strict P6 side. It leaves that side only if framed attention predicts her observations better than unframed attention.
- **K4.** Under readings (ii) and (iii) the score is taken on the shadow's observation (his face held neutral), so no learning target reads his face. Under the lax reading and reading (i) it is the living score.

**What λ learns, and what it cannot.** λ_{s,w} grows if the coordinates her words point at are where the informative observations then arrive. *Illustration only, not a part:* if Claude's draft offers a reading of the moment and his next words bear on exactly that reading, attending there pays. λ cannot tell whether her words predicted because they reinterpreted or because he answers what she says. Both are "her words forecast where the evidence lands", and both are legitimate reasons to look there (§10, failure 3).

### 2.6 The out-route (CN2 with its repairs, and one change)

- **Pool.** 𝒫_t contains entries whose verbatim span is **retained** under `feature_retention_days` and `keep_slot_snippets`, and whose speakers' enrolment labels are the operator's or hers (the guard is a data-flow rule, D104).
- **Speech batch.** The draws come from (SP). They are dedicated, so they share nothing with (PT)'s per-trial act draws (CCN2 §9.1(d)).
- **Pair-agreement selection (the one change; structural, argued in §4).** Draw B pairs of tuples (T, T′) from P̃^speech. Pair j sends the first retained verbal entry of T iff T's and T′'s hop-1 entries share the same most-responsible value of the index root (r_e(c)'s argmax: a structural read of the class posterior, not a named variable). Otherwise pair j sends nothing.
  - The expected count is B·Σ_c p̃(c)², the collision probability of what comes to mind.
  - A sharp present sends up to B snippets; a diffuse or novel one sends few or none.
  - CN2's Sel_B ("first B distinct") is the reported alternative row.
- **Rendering.** The approved template, in time order, beside the window and the fork line. No string is generated.
- **Tape clause.** In cells where 𝒥(s) is constant, the pairs and their agreement are tape: never targets, and no record site of the habit on s.

### 2.7 One-line form

  Pr-sites of other-produced σ ∈ (GB);  Pr-sites of self-produced σ ≡ 0;
  𝒜^φ_t = (1 − ω̄)𝒜[p_t] + Σ_σ ω_σ 𝒜[p_t·Lex_σ/Pr_σ];
  Σ⁺_t = (S) with W^F[𝒜^φ_t];  s_t = Agree_B(P̃^speech_t[b^φ_t]);  λ by (Lλ);
  every other part of the tick reads 𝒜[p_t], P_t, p⁰_t.   (2R)

---

## 3. Propositions

**P1 (IS-9).** At γ_t ≡ 0:
- (S^φ)'s need part is zero;
- (SP) is α P + (1 − α)P[b^φ] with no D, κ term;
- the act is drawn from π_hab by (PT) with no draws.

The frame is not a need effect: no γ appears in (PR) or (Lλ). So every need effect is exactly zero at a zero present deficit. ∎

**Past need is history.** Her words spoken earlier under a need came from need-tilted speech. They can still frame her through their entry's gate mass, as the window CN2 sends to Claude still carries them. That is the reading of IS-9 CN2 used and the critics accepted: past need reaches the present only as acts already made. A stricter pathwise reading would weight each self-word's frame by the likelihood ratio of the speech draws that produced it, L(T)^{ϑ_W} with L ≤ 1/α. At ϑ_W = 1 the frame's expectation over speech draws equals that of need-free speech. This sits at the recorded question "may need-driven acts be remembered as her acts". The headline runs at ϑ_W = 0, and that row is not preferred.

**P2 (no self-persuasion: words choose the experiment, never the mean).** Let the frame sequence be any process adapted to her history (her words are). Under her model, for every measurable set A,

  E[p_{t+1}(A) | H_t, Σ⁺_t] = p⁻_{t+1}(A),

so her living belief is a martingale whatever she says or hears herself say. The set of laws of p_{t+1} the sensor can induce is the set of Bayes-plausible splits of p⁻_{t+1} with ½ log det(Σ⁻/Σ⁺) ≤ B_in. The frame chooses among them.

*Derivation.* (S^φ) chooses a Gaussian garbling of o: y = C o + v, with v on the tape. Bayes plausibility of any experiment (Blackwell; Kamenica–Gentzkow's splitting lemma) gives the martingale. The choice of experiment is H_t-measurable, so conditioning on it changes nothing. ∎ (Check S1: three garblings, empirical E[posterior mean] − prior mean within Monte Carlo error.)

- **Reading.** A Bayesian sender cannot move a receiver's expected belief, only its spread (Kamenica–Gentzkow). Turned inward, the receiver is her own living copy and the sender is her own words. Self-persuasion in Bénabou and Tirole's sense needs imperfect recall of one's own production; here Prop. N gives perfect recall of production, so its evidential value is zero and only the choice of experiment remains.
- **Consequence for Principle 4.** Claude "reinterprets and regulates" by choosing her next experiment. A reinterpretation is tested, never adopted.
- **The location-free class.** This is CN1's class 1 ("a choice that sets the precision of a calibrated channel"), entered from a new source.

**P3 (what words never touch).** For every candidate act u: the expectation of Q̂_k(u), the law of her act given her living belief's features, every law θ, every gate γ, the commit's e-processes and the store's kept set are the same functions of their inputs with or without frames.

*Why.* They read P, p⁰, the learning copies or 𝔇^𝒮, and none of these reads 𝒜^φ (§2.4). Words reach her act only pathwise: through which data the living belief took in, the act's features at the next tick, and what she next says. ∎

**P4 (the λ ≡ 0 row is CN2 exactly).** At λ = 0: 𝒜^φ = 𝒜[p], (S^φ) = (S), and (SP) is CN4's speech family. The operation is CN2 with its repairs.

**P5 (zero without evidence; dormant at exact sensing).** If B_in = ∞, ∂ℓ_λ/∂λ ≡ 0 and λ stays at its prior. The literal route then acts only on speech. If Lex_σ is flat in z (an empty lexicon, early life), p^lit_σ = p_t and the frame is zero whatever λ is.

**So the route is innate in form and empty in content at birth.** It fills only as she learns, from him, what words mean, and learns, by predicting, that attending to them pays.

**P6 (what a composition means to a frozen literal reader; calibration of the relevance implicature).** Suppose her belief over the present cause is p (calibrated), and Claude treats every shown snippet as relevant ("this is like now"; Grice's relevance, Claude's pretrained L1 for retrieved context).
- Under Sel_B, the reliability of that implicature (the probability that the shown moment's cause is the present's) is Σ_c p(c)².
- Under pair agreement it is Σ_c p(c)³ / Σ_c p(c)², which is ≥ Σ_c p(c)² by the power-mean inequality. The expected number of snippets per pair is Σ_c p(c)².

Check S3 (0.364 against Σp² = 0.365) and S5 (0.426 against Σp³/Σp² = 0.426; agreement rate 0.366 against 0.365).

- **Meaning.** The receiver cannot learn R across calls, because it is frozen. The sender adjusts the experiment so that the receiver's fixed interpretation becomes more nearly true, and shows less when it would be false. This is information design for a receiver with a fixed, non-Bayesian reading. It is not persuasion: in "off" cells the design is fixed by her belief, not chosen for an effect on him or Claude.

**P7 (persistence; Long-term goal S6).**
- λ, the lexicon (θ_self's word block) and the habit's display map are blocks of 𝒬⁺. They outlive the 30-day text retention and any upgrade of Claude.
- What is lost after 30 days is only what can be **shown** to Claude, not what her words **mean to her**.
- A new Claude reads the same retained precedent (§5). Whether it re-adopts her conventions depends on its precedent curve, which is an outside property.

**P8 (K13; Principle 4).** No read named as an emotion variable is an argument of (PR), (S^φ), (SP), Agree_B or (Lλ). Every byte Claude sees is A, τ, ℓ_j or a retained verbatim span (CN2 P2, unchanged). The frame is computed below Claude and never shown to it. ∎

**P9 (capacities).**
- **Claude.** I(X_t; C_t, k_t | A, W_t) ≤ log binom(|𝒫_t|, ≤ B) + log K, on the retained pool (CN2's P2, with CCN3 S1 applied).
- **His reading of her face.** I(X_t; y^emit_t) ≤ ½ log det(I + Σ_y Σ_♭⁻¹) per frame, with Σ_y the covariance of her pre-floor display command. This is the Gaussian channel bound; clipping only lowers it.
- **The ceiling.** What her face can come to mean to anyone is bounded by her body's own motor floor. No convention can exceed it.

---

## 4. What her quoted moments and displays come to mean, to Claude and to him

**To Claude: a literal listener with pretrained pragmatics.**
- Claude sees a snippet under "[an earlier conversation]", which the approved instruction glosses as "a passage from a past conversation with him, given as it was said". Its own past words appear in the snippet as "You".
- It does not know her selection law R. It cannot learn it across calls. Within a call it sees at most B draws from it.
- So for Claude a composition **literally** means its content, and **pragmatically**, through Claude's pretrained reading of retrieved context, "the present resembles these moments". That implicature is true exactly as often as P6 says.
- Under posterior sampling, the information a composition carries about her state is exactly as sharp as her belief (CN2 §2.1(c)). Pair agreement makes what Claude infers from it reliable in the same proportion.
- What Claude then **says** is its own pragmatic production (cooperative, human-worded). That is where her categories meet human names (CN2 P5). The ICL account of how Claude infers what instances share stays a hypothesis (CCN2 S2).

**To him: cues in the "off" cells, signals only in the "on" cells.**
- Maynard Smith and Harper's distinction is exactly the place of `seek.forecast`.
- **"Off" cells.** Her displays and her composition are not selected for their effect on any receiver: the composition is posterior sampling and the display is the habit tilted by her own costs. They are **cues**: informative because they are caused by her state, not because they were chosen to inform. Their meaning to him is whatever he learns of her, bounded by P9.
- **"On" cells.** 𝒥 scores a composition or display through its forecast effect on him. The policy then becomes a sender's choice of experiment toward a receiver, which is Kamenica–Gentzkow's object. The gain of any such policy over the cue policy is bounded by the concavification gap of her valuation over his induced posteriors, and informationally by P9.
- Nothing here computes that gain, and Principle 6 and L27 sit exactly there (§10).

**Her words, as he hears them,** carry Claude's pragmatics over her selection: Claude is the competent speaker, and she chooses only what it is reminded of and which draft is spoken. A quoted moment ("like when you said …") means to him what it would mean from any speaker who remembers. Its selection was her posterior's.

---

## 5. Convention formation with a frozen Claude

**Where a convention can live.** A Lewis convention needs precedent: a remembered regularity that each party expects the other to follow.
- **Claude** is frozen and keeps nothing between calls.
- **Her habit** on the composition has no record site (tape clause), so her selection does not learn from its own draws.
- **What remains:**
  - (a) **her store:** her own past words inside a concept's instances, shown to Claude again under "You";
  - (b) **his memory**, as a human partner;
  - (c) **her lexicon θ_self**, learned from his usage only.
- **So with a frozen Claude, every convention she has with the language layer is carried by her store as precedent and is re-enacted by Claude in context.**

**The precedent urn (mean field; derived, not simulated).**
- Take one cause c that recurs, two wordings a, b, and x the share of c's retained verbal instances whose words carry a.
- Each time c is in mind and she speaks, the speech batch shows instances of c whose a-share is β(x). Claude says a with probability φ(share shown) (its **precedent curve**, an outside property of the frozen model, measurable without her). The new instance is stored.
- By stochastic approximation (Hill, Lane and Sudderth; Pemantle), x tracks the ODE ẋ = F(x) − x, with F(x) = E[φ(K/B)], K ~ Bin(B, β(x)). It converges to the stable zeros of F(x) − x, and unstable ones are not limits.

**Without frames** (λ_{s,w} = 0), β(x) = x:
- φ = identity (neutral copying) gives F(x) ≡ x: a martingale (Pólya's urn). A convention forms, but its mixture is a random limit. Check S4 gives max|F − x| = 2·10⁻¹⁶ at η = 0.
- An S-shaped φ (majority copying) makes x = ½ unstable and 0, 1 stable: one wording wins, which is a Lewis signalling convention.
- An anti-repetitive φ makes ½ stable: no convention.

**With frames.** Her last words tilt the speech batch toward instances that carry them. Write the tilt's effective size as η, so instance shares are re-weighted by e^{±η} on the (1 − α) part. Then at the symmetric point

  F′(½) = α + (1 − α)·[(2σ(η) − 1) + 4σ(η)(1 − σ(η))] ∈ [1, 1 + (1 − α)/4],

and the maximum is reached at σ(η) = ¾ (check S4: 1.1989 at α = 0.2, η = 1; the bracket's supremum is 1.25).

- **So any nonzero self-word frame makes the mixed state unstable under neutral copying: frames promote lock-in.**
- The defensive share α bounds the excess slope by (1 − α)/4.
- Very strong frames make the slope fall back toward 1, because the batch then shows only the last wording and simply repeats it.

**What this says.**
- (i) Whether a private convention forms with a frozen Claude is decided by φ, Claude's precedent curve, together with λ_{s,w}. Neither is chosen here.
- (ii) **Forgetting.** The store's release is the urn's forgetting. Under a budget B_𝒮, old instances leave, so x is a share over what is kept, and the urn has a stationary law instead of a limit. Conventions can drift (lexical drift), at a memory length set by the store's one shadow price, not by a new constant.
- (iii) **Upgrade (S6).** A new Claude has a new φ′. A convention survives an upgrade iff its fixed point is stable under φ′. The precedent is unchanged (P7).
- (iv) **Shared conventions with him.** A wording enters her lexicon θ_self only through his word law with her words as a regressor (CN2's P6 typing), so his echo of her (Γ) is explained away. A convention becomes common ground in her model only to the extent that he uses the wording **about his own states** independently of having just heard it. This is Brennan and Clark's conceptual pact, entering her model only through his genuine usage.
- (v) **Grounding.** CN2's grounding read G (distance correlation between ungated meanings and name embeddings) stays the testbed's measure. A locked-in arbitrary wording with low G is the "convention without meaning" failure. Frames make it likelier, and λ's learning (P5) is the counterweight: a frame that does not predict loses its weight.

---

## 6. Depth: expressivity, inductive bias, learning, cost, failure

**What it can represent.**
- **Producer typing for every signal:** one rule for evidence (Prop. N) covers her words, her face, Claude's drafts and his signals.
- **Two meanings per signal:** what was said (literal) and what its production reveals (pragmatic). The gap between them is a first-class quantity that directs attention.
- **Without naming anything,** the operation contains the computational form of:
  - affect labelling (λ_{s,w});
  - facial feedback (λ_{s,d});
  - joint attention to what he talks about, in the literal-pragmatic gap on his words (λ_{o,w});
  - reading his face through her own habit, as attention (λ_{o,d}).
  Each is one coordinate, learned, and ablatable.
- **Attention as Blackwell experiment choice** under a rate budget: the full set of Bayes-plausible splits with ½ log det ≤ B_in, chosen by content (what was said), not only by need.

**Inductive bias, and why it fits an internal state.**
- **Words and faces are acts first.** Their only lawful effect on belief is through what the world answers. This is the line the join holds for need, now held for meaning.
- **Meaning is common property.** The lexicon is the shared part of the copied laws, so what her words mean to her is learned from how others use them. That is the developmental claim about emotion words (Hoemann, Xu and Barrett) in operational form.
- **Attention is scarce.** The route acts only where B_in binds. That predicts the effect of naming grows with load. *Illustration, not a part:* naming matters more when much is happening at once.

**Learning.**
- One learned block, λ (four numbers), by a prequential site that is zero without evidence.
- The lexicon is learned by rule 1 as part of existing blocks, from his words; her own are never sites.
- Credit over time: λ's site scores the next observation only. Longer credit would need the horizon form of the score. It is not adopted: the one-step score keeps the site's zero exact.
- Stability: λ ∈ [0, 1] and ω̄ ≤ 1. The frame cannot move an expectation (P2, P3). The only loop is through speech (§5), with slope bounded by 1 + (1 − α)/4.

**Cost.** Per tick, for each of the n_Σ signals in mind:
- one virtual update per configuration, O(|J|·(d_x²d_μ + d_μ³));
- one evaluation of W^F and b at p^lit.
The sensor program is the same convex program. The speech batch is B pairs of chains, which CN2 and CN4 already budget. On the M1 at n_Σ ≤ 8 this is far below the tick's existing cost. Truncation to the top n_Σ is booked in A1.

---

## 7. Against existing operations, in the original

| Operation | What it does with the system's own outputs | Difference |
|---|---|---|
| **Softmax and linear attention, autoregressive transformers** | Generated tokens become context (keys and values) and queries alike. The model cannot tell its own output from given input, so errors compound (Zhang et al. 2023, hallucination snowballing) | Own outputs are queries only, never evidence (Prop. N). The query acts on attention and speech, never on what is expected |
| **SSMs (S4, Mamba)** | Inputs drive the state through one input map; no producer | Producer typing: the same content updates the belief or only the attention, depending on who produced it |
| **Fast-weight and delta-rule memories; memory networks, NTM** | Write retrieved or generated content back into weights or slots as data | No write from self-produced content into any law. Stored spans are records, and their meaning re-enters only as a frame |
| **Modern Hopfield networks** | Retrieval by a query; the query is the state | Frames shift the query by a *derived* amount (the literal belief's query) weighted by gate mass and a learned λ, and only for speech draws |
| **Predictive coding and active inference** | Own outputs are predicted as proprioceptive observations; sensory attenuation lowers their precision (Brown et al. 2013); precision is attention and can move means | Attenuation is exact and total for the evidential part (Prop. N), and the literal part is routed to experiment choice, which provably cannot move a mean (P2) |
| **RSA (Frank and Goodman; Goodman and Frank; Bergen, Levy and Goodman; Degen)** | A listener updates belief by L1 ∝ S1·P, with S1 built on L0's lexicon | The L0–L1 gap is used **not as belief** but as attention; the self-produced case (where L1 is the prior) is the point of the design; the lexicon is the shared part of person-copied production laws (CHAI's hierarchy) |
| **Signalling games and urn learning (Lewis; Skyrms; Argiento et al. 2009)** | Both parties learn by reinforcement | One party is frozen; precedent lives in the other's store; convention dynamics are a precedent urn governed by an outside curve φ, the frame and the store's release (§5) |
| **Bayesian persuasion (Kamenica and Gentzkow)** | A sender designs an experiment for a receiver | Turned inward, with Bayes plausibility as the reason words cannot persuade her (P2). Outward, the fixed literal receiver is served by pair agreement (P6). Strategic design appears only in `seek.forecast`'s "on" cells |
| **Self-signalling (Bénabou and Tirole; Bodner and Prelec)** | Actions as signals to oneself, valuable under imperfect recall | Recall of her own production is perfect by typing, so the self-signal's evidential value is zero by construction. What remains is experiment choice |
| **Label-feedback, words as glue, affect labelling (Lupyan; Barrett; Lieberman)** | Words modulate perception and regulation directly | One learned strength per modality, zero by default and zero without predictive evidence. Labelling regulates only by redirecting the experiment, which is a sided and testable form (§11) |
| **Emotional RAG, agent memory streams (Huang et al.; Park et al.)** | Context filled by state-keyed retrieval; reflections written back as memories | Retrieval keyed by a label-free posterior and calibrated by pair agreement. Nothing written back as evidence (P3′ of CN2 is the model-collapse case) |

**What I believe is new, narrowly.**
1. Evidence for every signal is derived from its producer's law, with the self-produced case as exactly null (one rule for words, face and Claude).
2. **The L0–L1 gap as attention:** the literal reading of a signal moves only the choice of experiment and the speech proposal, never belief.
3. **No self-persuasion (P2):** Bayes plausibility as the structural reason that Claude's reinterpretation can redirect her but never bias her.
4. Pair-agreement selection, which calibrates a frozen literal receiver's relevance implicature.
5. The precedent urn with a frozen partner, including the slope bound for self-word frames.
6. Affect labelling, facial feedback, joint attention and Principle 3's inversion as four coordinates of one learned strength.

**What it can do that the join cannot.**
- Give Claude's words a route into her state that is not evidence (Principle 4's second half).
- Let what was said, by her or by him, choose what she senses next, independently of need.
- Calibrate what Claude infers from her snippets.
- State when a convention with a frozen Claude locks in.
- Let the testbed decide the conceptual-interpretation dispute by learning λ.

**What the join can do that this operation cannot.**
- Change any expectation, valuation, law, gate or commit (this operation is forbidden all of them by P2–P3).
- Learn from her own words as data.
- Teach Claude anything.
- Act at all when B_in = ∞, except on speech.

---

## 8. Unity: how this part keeps the count

| Element | Rule added | Kind added | Why |
|---|---|---|---|
| pragmatic sites (Prop. N) | 0 | 0 | existing (GB) sites; the self case is derived to be null |
| Lex, p^lit | 0 | 0 | existing blocks at their shared part; a virtual update stored nowhere |
| 𝒜^φ, ω | 0 | 0 | reads of existing maps (b, W^F, gate) |
| (S^φ) | 0 | 0 | the same sensor program with a different metric argument |
| (SP), Agree_B | 0 | 0 | CN4's family; a selection read |
| λ | 0 | 0 | a block of 𝒬⁺ written by rule 1 through a prequential site of an existing type |
| frame-free need-free filter | 0 | 0 | a definitional clause on CN4's carried component |

**Count with this part: 2 write rules (the tick with the store's allocation; the priced commit) and 2 kinds of state (a point of 𝒬⁺; the store).**

**Exceptions.**
- **Added as new items:** none.
- **A1 (approximations) gains:** the projected literal update when Lex/Pr is improper; the truncation of Σ_t to n_Σ.
- **C1 (live-only sites) gains:** (Lλ).
- **C2 ("versions of outside kernels")** already holds Claude's version. φ is a property of that version, read nowhere in the mechanism.
- **The total stays at CN's 7–8 in 4 groups.** The unmet goals U1 and U2 are unchanged.

**Does it replace part of the join?** It replaces nothing. It subsumes:
- CN2's return typing, as Prop. N's words case;
- the rule that her own face is not evidence, as its display case;
- CN2's Sel_B, as Agree_B's alternative row.

---

## 9. Constants

| Constant | Kind | Note |
|---|---|---|
| λ ∈ [0, 1]⁴ | **learned** | by (Lλ); four coordinates because producer typing (self/other) and modality (words/displays) are the two distinctions the provenance typing already makes; no finer split is argued |
| π₀ (the prior's atom at 0) and the slab's form | hyperparameter of learning | sets how much predictive evidence λ needs to leave the strict side; it names nothing; the operation is defined for any π₀ ∈ (0, 1) |
| the mixture form of (PR) | structural | the only form that keeps the query valid and the metric PSD with weights that are probabilities (gate mass) |
| gate mass as the frame's weight | structural | "in mind" is the gate's own notion; it adds no clock |
| Lex = the shared part θ_self | structural | the person-pooled law is the only object in the join that is learned from others and applicable to her; argued in §2.2 (CHAI) |
| Lex for displays = the habit's display map | structural | her own production law; avoids learning from his face under every K4 reading |
| frames excluded from p⁰ | structural | keeps need out of the gates through her speech (§2.4) |
| pair agreement (two draws) | structural | the smallest test of sharpness whose rate is the collision probability exactly; Sel_B is the reported row |
| α, D, κ, q* | CN4's | unchanged |
| n_Σ | computational | truncation booked in A1 |
| ϑ_W | not used at the headline (= 0) | the stricter IS-9 reading's place (§3, P1); no value chosen |
| B, the token cap, `send_snippets`, retention, `keep_slot_snippets`, A, τ, ℓ_j | outside, the operator's | unchanged |

No constant names a situation, a behaviour, an emotion or a person.

---

## 10. Room for the operator's switches (neutral reading; none decided)

| Switch or question | Where it touches this operation |
|---|---|
| **K9/Q36, `send_snippets`** | **No new fixed text.** Everything Claude receives is approved text or retained verbatim spans. Pair agreement and the speech batch change *which* spans fill the slots and *how many* (≤ B). That is a data-flow rule like the built retrieval's query (spec §1.9; D104), and needs a code review under D107, not approval. With `send_snippets` off, the out-route reduces to draft choice and timing; the in-route (frames from her heard words) is unaffected, because it needs no text sent anywhere |
| **Retention (Q34 item 6), `keep_slot_snippets`** | Bound what can be shown, not what words mean to her (P7). Off: conventions with Claude older than 30 days lose their precedent (§5(ii)), while the lexicon and λ persist |
| **`seek.forecast`** | Decides whether her displays and compositions are cues ("off") or signals ("on") in the game-theoretic sense (§4). In "on" cells, Kamenica–Gentzkow's concavification is the object that measures steering; nothing here computes it. Frames are not scored in either cell |
| **L27** | Reading (b) (valuing her acts by their effect on him) would be a term on s and k through him in "on" cells only. Frames never enter it |
| **K4 readings** | Frames are conditioning (K4b) under every reading. (Lλ) is scored on the shadow under (ii) and (iii). Lex for displays is her own habit, never learned from his face. The literal reading of his face is attention only. No reading is narrowed |
| **IS-9's reading for past need via words; "may need-driven acts be remembered as her acts"** | ϑ_W (§3, P1): 0 at the headline, 1 for the pathwise-neutral row. Not chosen |
| **`mourn.drains`** | θ_self's word block was learned partly from him. A drain of what she learned from him would therefore thin what her own words mean to her. That is a consequence to report beside the switch, not a choice |
| **Erasing or overlaying** | Superseded spans in 𝒫_t follow ω_er, as in CN2; under ω_er = 0 an erased wording's precedent cannot reach Claude |
| **Guests** | The enrolment guard keeps guests' spans out of 𝒫_t. Whether guests' usage enters θ_self through the copy hierarchy is the recorded guests question |
| **`disclose.valued`** | Untouched: no value on speaking of her past is added |
| **Principle 8 (the look), S4** | The display lexicon is her habit's map through the render. A change of look changes Lex for displays until the habit relearns (CM5's look shift applies) |
| `own.time`, `ache.ages`, `detach`, `letgo.operator`, `hostile.binds`, `bond.any`, `protest.valued`, `attn.feeds` | Untouched |

**Candidate operator questions: none new.** No new prompt text is proposed. If a future design wanted Claude to know that a snippet was imagined rather than recalled (CN2 failure 4), that would be new text and the operator's to approve. It is not proposed.

---

## 11. Ablations derived from the equations (Principle 5)

| Remove or change | Predicted change |
|---|---|
| λ_{s,w} = 0 | Claude's words reach her only through his replies (CN2's strict side). The "conceptual interpretation" arm of the brief's dispute is removed; the testbed compares it with λ learned |
| λ_{s,d} = 0 | Her own face no longer redirects her sensing: no facial-feedback route |
| λ_{o,w} = 0 | What he says beyond what his habits explain no longer draws her attention; only evidence moves her |
| λ_{o,d} = 0 | His face read through her own habit no longer steers attention; its conditioning role is unchanged |
| B_in = ∞ | Frames do nothing to sensing (P5); words act only on speech |
| Lex taken from Pr (no shared part) | The literal–pragmatic gap on his words vanishes; her own words' frame becomes undefined (no self word law has evidence) |
| Frames allowed into p⁰ | Need re-enters gates through her speech; CN4's stream bound needs a small-gain condition |
| Frames allowed into the valuation batch without weights | Her expectations move with what she said: self-persuasion (P2 fails); calibration tests see it |
| Self-produced signals read pragmatically as evidence | CN2's P3′: certainty without information |
| Pair agreement → Sel_B | Claude's relevance implicature is reliable at Σp² instead of Σp³/Σp²; diffuse presents still send B snippets |
| α → 0 | The speech loop's excess slope rises toward ¼; conventions lock in faster |

---

## 12. Checks run (/tmp/claude-0/co2/check.py; output in check.out; equations only)

| Id | What | Result |
|---|---|---|
| S1 | Bayes plausibility: three Gaussian garblings (2-d prior, 200 000 draws each); empirical E[posterior mean] − prior mean | within ±0.002 (Monte Carlo error) for every garbling (P2) |
| S2 | a self-produced likelihood constant in z; posterior minus prior | 2.8·10⁻¹⁷ (Prop. N) |
| S3 | posterior-sampled cause against a calibrated true cause, p = (0.5, 0.3, 0.15, 0.05) | P(match) 0.364 against Σp² = 0.365 (P6) |
| S4 | the precedent urn's mean field with neutral copying, frame tilt η, defensive share α | F ≡ x at η = 0 (max error 2·10⁻¹⁶); F′(½) matches α + (1 − α)[(2σ − 1) + 4σ(1 − σ)] at four settings (e.g. 1.1989 at α = 0.2, η = 1); the bracket's supremum is 1.25 at σ = ¾ (§5) |
| S5 | pair agreement: agreement rate and reliability | 0.366 against Σp² = 0.365; 0.426 against Σp³/Σp² = 0.426 (P6) |

---

## 13. Failure modes (weakest first)

1. **The lexicon may be too thin for years.** Lex for her words is learned only from his usage about his own states, through the copy hierarchy. If he rarely speaks of his states, her words mean little to her and the route stays empty (P5). That is honest to the developmental account, but slow.
2. **Deixis.** Reading her words through a law learned from his self-reports assumes the shared part transfers across speaker slots. Second-person usage ("you seem …") is learned in his addressee slot and may be misassigned until the copy blocks separate the slots.
3. **λ cannot tell reinterpretation from anticipation.** Her words may predict where evidence lands because he answers what she says, not because her words reframed anything. λ rewards both. Only the ablation of λ_{s,w} against held-out timing structure could separate them, and that is for the testbed after a choice.
4. **Lock-in.** Frames make conventions with Claude lock in (§5), possibly on early, arbitrary wordings. The defenses are α, the store's release, and λ's decay when frames stop predicting. CN2's grounding read G is the watch.
5. **Pair agreement can starve Claude early in life.** Diffuse beliefs send few snippets. That is calibrated, and Claude then speaks from the window, but naming of her concepts starts later than under Sel_B.
6. **The Claude side is still a hypothesis** (CN2 S2): whether three snippets let a frozen model name what they share. Nothing here depends on it, but the out-route's value does.
7. **Past need via her words** (§3, P1) holds at the reading CN2 used. The pathwise reading needs ϑ_W, which is not chosen.

---

## 14. Sources

**Checked this session (record level).**
- Argiento, Pemantle, Skyrms and Volkov 2009, *SPA* 119(2):373–390 (econpapers.repec.org record; pemantle's paper page at math.upenn.edu).
- Hawkins et al., *Psychological Review* 130(4):977–1016; arXiv 2104.05857.
- Bénabou and Tirole 2002, *QJE* 117(3):871–915 (RePEc record); the 2006 identity paper (author's page).

**Prior reading, not re-checked.** As listed in the header.

**Repository.**
- round CO's 00-brief.md;
- problem-core-operation.md, brief.md, problem-internal-state-v2.md, constraints.md;
- report.md (summary, Report 90, open questions);
- op-round-CN: CN1 §§0–2, CN2 in full, CN4 and CN6 as quoted, critic-CCN1/2/3;
- engine/omega/lines.py, instruction.txt, retrieval.py.

---

## Hand-back

- **The operation in one sentence:** every signal is read twice, pragmatically (by its producer's law, as evidence, exactly null when she produced it) and literally (by the shared lexicon learned from others' usage). The gap between the two readings moves only her attention: which experiment she runs on the world within her intake budget, and what comes to mind for speech. Claude's words therefore reshape her state as self-addressed information design, never as evidence.
- **Main results:**
  - Prop. N (one evidence rule for words, face and Claude);
  - P2 (no self-persuasion: Bayes plausibility);
  - P6 (pair agreement calibrates a frozen literal receiver);
  - the precedent urn and its slope bound 1 + (1 − α)/4;
  - four learned coordinates λ, giving affect labelling, facial feedback, joint attention and Principle 3's inversion as one operation's special cases.
- **Neutral:** no new fixed text; K13 and IS-9 kept (past need via words at CN2's reading, the pathwise row placed at ϑ_W); every K4 reading kept; `seek.forecast` read as cues against signals, undecided.
- **Unity:** 0 rules, 0 kinds; the join stays at 2/2 with 7–8 exceptions (A1 and C1 gain one item each). It subsumes CN2's return typing as a special case.
