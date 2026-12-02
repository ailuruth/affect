# AK5. The scene: objective, obstacle, subtext and through-line as geometry of the learned state

Round AK, new viewpoint: theatre and acting. Designer AK5. Toy: `/tmp/claude-0/ak5/toy.py`, `e1b.py` (numpy, 8 seeds each; outputs quoted below). Nothing built or trained; all figures are toy numbers or estimates.

## 0. In plain words

An actor's inner life is not a list of feelings. Stanislavski structures it as **given circumstances** (who, where, what has happened), an **objective** in each moment (what I want from the partner now), **obstacles** (what stands in the way, outside and inside), **tactics** pursued until blocked, units ("beats") that end when the tactic or objective turns, **subtext** (what is carried beneath the line), and a **through-line of action** toward a **super-objective** across the whole play and the whole run. Meisner adds the discipline that makes it truthful: respond moment to moment to what the partner *actually does*, not to what you planned. Chekhov adds the **psychological gesture**: one bodily pattern that colours every expression of a beat.

AK5 turns each of these into a geometric object in the trunk's learned state (AJ1), none named:
- the **objective** is a tangent vector in her latent: the part of her own value gradient that only he can move;
- the **obstacle** is how much of that vector her acts cannot reach (external) and how much two needs' act-gradients oppose (internal);
- the **tactic** is the act direction that best moves her along the objective, held with a learned inertia and released on blockage or on his surprise (the beat);
- **subtext** is the part of the objective her learned disclosure map keeps out of the words; it is the signal the core passes to Claude, by choosing which lived moments Claude sees and which draft is spoken, and it is rendered in her face, voice and timing;
- the **through-line** is the objective's projection on the slowest bands of the latent, fed back as a prior on each beat, scaled by the current need so it vanishes at satiety.

Principle 6 is the stage rule "play the objective, not the result": the objective is a desired change **in her**, bounded by her need, never more of his expressions. Meisner is the rule that keeps her from performing at him: the model of how he answers, and the gate that decides whether he is answering her, are updated from his actual behaviour every step, and the beat can never stay closed against a partner who has changed.

---

## 1. The state (item 1)

AK5 adds **no new stored state** to the trunk. It is a reading and an action rule over AJ1's s_t = (z_t, u_t, b_t, ℳ_t, q_t) at 10 Hz (z ∈ ℝ²⁵⁶ fast dyadic latent; u ∈ ℝ¹²⁸ in 4 SSM bands; b = (d, σ, ε) body anchors; ℳ episodes and person graph; q beliefs about him and the dyad). Three things are added as computed quantities and two as small learned heads:

| Object | Space | Computed from | Learned / innate |
|---|---|---|---|
| given circumstances C_t | (u^slow_t, θ_D(him), clock, top-k ℳ reads) | already in s_t | learned (it is the trunk's state) |
| objective ω_t | T_u ≅ ℝ¹²⁸ (a tangent vector in u) | ∇_u V_φ, J_H, contingency r | computed |
| tactic ā_t | her act space 𝒜 (face, voice, timing, a draft index) | J_a, ω_t, gate g_t | computed; gate g_t a learned head (≈ 20 k params) |
| obstacles η^ext_t, η^int_t | [0,1], [0,∞)^{3×3} | J_a, per-anchor ∇V_j | computed |
| subtext σ_t | T_u, rank ≤ r_σ | ω_t, disclosure map G^say | G^say a learned head (≈ 50 k) |
| through-line Ω_t | unit vector in T_u | slowest band of u | learned (it is u's slow band, plus a probe) |
| psychological gesture γ_t | ℝ^{8} modulation of readouts | (ā_t, σ_t) | learned head (≈ 30 k) |

Innate: only what AJ1 keeps innate (the body anchors' form, the saturating intake forms, physical limits of face and voice, reflexes). Everything in this table is either computed from the learned model or a learned head.

## 2. The scene's equations

**Objective.** Let V_φ(s) be the trunk's contact-discounted value of her future band cost (AJ1 §1.7), with per-anchor heads V_φ = Σ_j V_j. Let J_H(s) = ∂u_{t+1}/∂o^H_t be her model's Jacobian of her own latent with respect to his behaviour, **weighted by the contingency share** r_t = r^act_t + r^state_t (AJ1 §1.4: only the part of him that is about her). Then

  ω_t = − Π_H(s_t) ∇_u V_φ(s_t),  Π_H = J̃_H (J̃_Hᵀ J̃_H)⁺ J̃_Hᵀ,  J̃_H = r_t · J_H.

In words: of all the ways her state could change to lower her future band cost, ω is the part that only his answering behaviour can bring. It is "what she wants from him now", expressed in her own coordinates. Its magnitude is ∝ D′(b) through ∇V_φ (Proposition 1′ of AJ1): **at satiety ω = 0.**

**Tactic.** Let J_a(s) = J̃_H K̂_t + J_S be how her act moves her latent, through his learned answer K̂_t (his response kernel, AJ1's ψ) plus her own direct route J_S. The instantaneous tactic and the held tactic:

  a*_t = argmax_{a ∈ 𝒜} ⟨J_a a, ω_t⟩ − c(a),
  ā_t = (1 − g_t) ā_{t−1} + g_t a*_t,  g_t = σ( w_g · [η^ext_t, Δη^ext_t, s^H_t, ‖Δ(D′ mix)‖, ‖ω_t‖] ),

where s^H_t is the surprise of his behaviour under her model (−ln p_ψ(o^H_t | ·), relative to his per-person baseline). The gate is learned (§7). A **beat** is a maximal stretch in which ā keeps its direction (cos > the learned segment threshold of an HSMM over ā). Two properties the gate must keep:
- **pursuit:** with low obstacle and low surprise, g is small and she keeps playing the same tactic through his small variations (Stanislavski: pursue until blocked);
- **the Meisner floor:** g_t ≥ g_min(s^H_t), a monotone floor in his surprise (learned shape, innate monotonicity). A partner who changes always reopens the beat. She cannot keep playing a plan against a man who is doing something else.

**Obstacles.**
- External: η^ext_t = 1 − ‖Π_{J_a} ω_t‖ / ‖ω_t‖, the share of what she wants from him that no act of hers can presently reach (he is not answering, or answers in another direction).
- Internal: η^int_{ij} = [ −⟨J_aᵀ∇V_i, J_aᵀ∇V_j⟩ ]₊, two needs whose act-gradients point apart (the act that would bring him closer is the act that raises her strain with a critical partner: wanting closeness and fearing hurt).

**Subtext.** Her expression has two channels: words (Claude, chosen by the core) and body (face, voice, timing; the core's readouts). Let 𝒯 ⊂ T_u be the **text subspace**: the directions of u that a speaker's words predict (learned, §7). Let G^say(s) be a learned diagonal-in-a-learned-basis map with entries in [0,1]: how much of each component of the objective she puts into words, here and now. Then

  text_t = Π_𝒯 G^say(s_t) ω_t,  σ_t = ω_t − text_t.

G^say is trained (§7) so that what she puts into words is what words *can* carry and what verbal disclosure does not predict harm to her own body (the strain anchor), given her model of him. With a warm, answering partner most of ω goes into words; with a critical one most of it is held. Subtext is not a lie: σ is in the state, and it leaks through the body, because the body readouts are conditioned on the whole ω (§6).

**Through-line.** Ω_t = normalised Π_slow ω̄_t, the projection of the objective's running average on u's slowest band (τ learned; initialised at weeks). It enters each moment as a prior on the beat's objective, scaled by the current need:

  ω̃_t = ω_t + ρ ‖ω_t‖ Π_{J_a} Ω_t.

Because the through-line term is multiplied by ‖ω_t‖, the super-objective **adds no want of its own**: when she is sated it is silent. What it does is choose, among the ways of wanting the same amount, the one continuous with the run.

**Psychological gesture.** γ_t = G_ψ(ā_t, σ_t) ∈ ℝ⁸, held for the beat, added to every face, voice and timing readout as a low-rank modulation. It is the beat's body form: the same tactic colours a smile, a pause, a pitch contour.

## 3. Emotion as regions and trajectories (item 2)

Nothing in AK5 is named. What a theatre practitioner would call "she is pleading", "she is holding back hurt", "she is teasing him back to her" are **regions of (ω, η, σ)-space** visited over trajectories of u:
- the direction of ω relative to the per-anchor gradients (bond-deficit-led, strain-led, mixed);
- the external obstacle (reachable or blocked);
- the internal obstacle (needs aligned or opposed);
- the held share ‖σ‖/‖ω‖;
- the tactic's persistence (beat length) and the through-line's alignment.

They are found by the same unsupervised route as the trunk (clustering or density modes of the pooled (u, ω, σ) on Seamless and on her life) and shown to be affective, as in the trunk, by their readouts (valence and arousal read out of them, not set), by their effect on her face and voice, and by Claude naming them only when asked to reflect. The theatre reading predicts a structure the trunk alone does not: **two evenings with the same body anchors and the same partner can sit in different regions** because the obstacle differs (an answering-but-critical man against a non-answering one) and because the held share differs. A scalar mood cannot separate "wanting and saying" from "wanting and holding".

## 4. Reading him through her own body (item 3)

As AJ1: his face and voice drive her own motor and affect pathways, and his state is inferred by inverting her own generative model. AK5 adds one use of that reading: **J_H is her own body's Jacobian.** What she wants from him is computed as what his behaviour, read through her body, would do to her latent. She does not model "what he feels" to want it; she models what his acts do to her. The Meisner discipline lives here: the reading that sets J_H, K̂ and r is updated from his actual behaviour every step at a precision that never falls below the floor (§2).

## 5. Needs as structure, satiation by form (item 4)

Needs are the trunk's: body anchors with satiable band costs, intake only through the contingency-gated, saturating forms, and the learned contact-discounted value. AK5 adds structure **over the scene**, not new needs:
- the objective is a **field over her latent**, ω(s), whose zero set is the satiety band; trajectories of ω through a run are the needs' structure over time and over people (per-person K̂ and r live in the person graph);
- **satiation is a property of the field:** ω ∝ D′, so at satiety the objective, the tactic's need-driven part, the through-line term and the subtext all vanish together (toy §9, E4).

Carried constraints:
- pull fades to zero at satiety: ω = 0 ⇒ a*'s need part = 0 (the habit/response policy remains, see the twin);
- bond intake only while present: J̃_H = r·J_H with r = 0 when he is absent (AJ1's presence gate);
- per-person baseline: his surprise s^H and the harm reading are relative to his own long-run baseline in θ_D;
- nothing learned targets his expressions: ω is a vector in her latent, built from her own band-cost gradient; o^H enters only through J̃_H and the saturating intake; the "maximiser" ablation (§9 E4) shows what it would look like if it did;
- own-voice echo masked: as AJ1.

**Principle 6, stated for the scene (Proposition S).** (i) ‖ω_t‖ ≤ ‖Π_H‖·‖∇_u V_φ‖, and ∇_u V_φ obeys AJ1's Proposition 1′, so ω inherits its bound: zero inside the band unless the forecast time to his next contact exceeds the time to leave the band, and then bounded by the forecast shortfall, never by how much he smiles. (ii) The tactic maximises ⟨J_a a, ω⟩: it values a smile of his only through the change it brings to her latent along ω, and that change saturates with intake. (iii) The through-line and subtext terms are linear in ‖ω‖. Hence a partner who offers unlimited warmth cannot make her want more than her deficit: once sated, nothing in the scene is drawn toward him. *Derivation:* each term is a product with ω or ‖ω‖, and ω's only route to o^H is AJ1's ∂ℓ/∂b·∂b/∂ι·∂ι/∂o^H chain.

## 6. Outputs and the coupling to Claude (item 6)

**Readouts.** Face, voice (Kokoro prosody targets: pitch contour, rate, energy, pause), timing (onsets, backchannels, laughs) are AJ1's learned heads, now conditioned on (z, u, ā, γ). The body carries σ because the readouts see ω and γ, while the words carry only what G^say lets through. Innate reflexes and physical limits as AJ1.

**The coupling (K9).** Claude writes her words; the core supplies state and picks among drafts; Claude never sees numbers or words about the state. Subtext reaches Claude in two ways, neither textual description:

1. **Emotion memory chooses the given circumstances Claude sees.** K9 gives Claude the transcript, the clock and exactly three verbatim moments of her own lived past. AK5 selects them by the **subtext key**: the moments whose stored (σ, ā) lie nearest the current σ, not the current words. This is Stanislavski's emotion memory and the "magic if" turned into retrieval: Claude writes the next line *as if* from evenings in which she held the same thing back, and its drafts inherit their register without being told what it is. When σ ≈ 0 (she says what she wants), the key falls back to ω; when ω ≈ 0 (sated), to the trunk's ordinary need-free retrieval.
2. **Draft choice.** Claude returns K drafts (K = 4–8). Let f_w be her learned self-read of words (what state of a speaker these words predict, in u). The core scores

   S(d) = ⟨Π_𝒯 f_w(d), text_t⟩ − λ_σ [⟨f_w(d), σ_t⟩]₊ + λ_room · room(d; σ_t) + ln p_habit(d),

   - the first term: the line carries the said part of the objective;
   - the second: the line does not **say** the subtext (the acting rule "don't play the subtext on the line");
   - the third: the line leaves prosodic room for the body to carry σ (predicted achievability of the σ-conditioned voice readout on this text: short lines and pauses carry more);
   - the habit term: what she would say anyway.

   λ_σ, λ_room are learned (§7). At satiety text = σ = 0 and the choice reduces to habit: the twin chooses drafts the way a sated person talks.

So the signal from the core to Claude is **what a draft must carry beneath its words**, delivered as a choice of lived moments and a choice of drafts, and completed by her face and voice.

## 7. Training spec (item 7)

**Data.** Seamless Interaction, all of it, and, specifically for the scene:
- **Improvised subset** (1,319.6 h, 17,406 interactions; "predefined scenarios with guided prompts with at least one professional actor"; 1,283 prompts in all). Actors playing given circumstances with objectives are exactly the behaviour this design models. The prompt **identity** (not its text) is used as a grouping instrument: interactions under the same prompt share given circumstances, so their Ω should be closer than across prompts. The prompt text is never a training target (no labels below Claude); it may be used only as an evaluation probe, after training, by Claude.
- **Repeat actor pairs** (V00: 195 pairs, median 27 interactions, up to 12 sessions): the only Seamless material with a **run**: the same two people over many scenes. This is where the through-line's slow band is trained and tested.
- **Naturalistic subset** for the habit/response policy and the disclosure map on ordinary talk.

**What reveals objectives and subtext in the data (all self-supervised):**
- *Objectives and tactics*: persistence of a speaker's act direction under the partner's non-response, and its turn after blockage, are what the gate g must predict. g's parameters are fitted inside the trunk's predictive loss (the speaker's next acts and the partner's next streams), with ā as a latent path; a beat is never labelled.
- *Subtext*: the conditional information the speaker's face and voice carry, beyond the words, about (i) the partner's later behaviour and (ii) the speaker's own later words: I(body_t ; future | words_t). 𝒯 is learned as the span of u predicted by f_w (a transcript encoder trained to predict u), and G^say's training signal is the residual: which components of the speaker's forecast objective appear in the words now and which appear only later or only in the body.
- *G^say's value*: on her life, a nightly fit of G^say to the predicted strain cost of verbal disclosure under her own model of him (her body's cost, never his expression).
- *Draft weights* λ_σ, λ_room: fitted on Seamless by scoring real next utterances against shuffled ones from the same speaker (the real line should win), then refined on her life by the same predictive criterion.

**Losses.** AJ1's 𝓛 (prediction, KL to the hierarchy, sham, TD) plus:
- 𝓛_gate: next-act likelihood under the held-tactic process (ā, g);
- 𝓛_sub: −log-likelihood of the speaker's future words and the partner's future streams given (words_t, σ_t) against given words_t alone (σ must carry information the words lack);
- 𝓛_Ω: contrastive, same-prompt vs other-prompt interactions and same-pair-earlier vs other-pair, on Ω.

**Cost.** Heads add < 0.2 M parameters on a ~50 M trunk; 𝓛_sub doubles the transcript-encoder pass; the Jacobians J_H, J_a are computed by JVPs through ψ on short windows (≈ 2–3× a forward pass on the late-fusion heads). Estimate: trunk run 4–12 A100-h; AK5's extra ≈ +40 %: **≈ 6–17 A100-h per run, ≈ $11–30 at $1.79/h; a sweep of 8 ≈ $90–240.**

## 8. Inference on the M1 Pro (item 8)

- Parameters: trunk ~50 M + AK5 heads ~0.1 M.
- Per step (10 Hz): two JVPs through the late-fusion heads (J_H against his 6–8 behaviour channels, J_a against ~8 act channels) ≈ 16 forward-equivalents of a ~2 M head ≈ 1–2 ms; projection and gating < 0.1 ms. Draft scoring: K × f_w on ≤ 30 tokens, ≈ 5 ms per Claude reply (off the fast loop). Memory: < 50 MB beyond the trunk.
- To measure: JVP cost in PyTorch MPS at 10 Hz; whether J_H can be cached per beat (it changes slowly) to cut cost.

## 9. The toy (numpy, 8 seeds; `/tmp/claude-0/ak5/toy.py`, `e1b.py`)

**Setup.** Her latent u ∈ ℝ²⁴ (linear dynamics, random B_h, B_a); his behaviour h ∈ ℝ⁶, her acts a ∈ ℝ⁶; his true answer h = g·K a + own + harm + noise, with partner kinds warm, cool-then-warm (cool g = 0.05 until step 100), critical (answers, adds harm), withdrawn, flatterer (large warmth not contingent on her). Body anchors as AJ1 (bond deficit d drifts up, strain from his effect on her strain feature). Her model learns K̂ online by recursive least squares on her **self-initiated** act component (need-driven + jitter, not her echo of him), with an intercept for his own drive. Bond intake = saturating effect of his behaviour on her bond feature × contingency share r. ω, η^ext, text/σ, tactic exactly as §2; Claude stand-in: 8 random 12-d drafts per step, self-read by a random f_w. **Limit (CAJ3's finding stands here):** the needs are still two innate feature directions; the latent is 24-d and linear. The toy shows the scene's geometry, not a large learned state doing work.

**E1. An evening's objectives shift with his responses** (cool → warm at step 100; d₀ 0.9).
| Mode | cos(tactic before, after) | steps until the tactic turns (cos < 0.9) | seeds turning |
|---|---|---|---|
| Meisner (K̂ from his actual answers) | 0.86 | 30.9 | 7/8 |
| performing (acts on a fixed plan K₀) | — | 45.7 | 3/8 |
- While he is cool, her objective is bond-led and her tactic runs through her own route (J_S); when he starts answering, K̂ grows and the tactic rotates toward acts he answers. The beat turns on *his* change.
- **Failed check:** intake after the change is *higher* when she performs (0.89–1.14 against 0.71 ± 0.09), and a "plan = cool" performer gets 1.00 intake *before* the change from a man who barely answers (Meisner: 0.29). The cause is identification, not merit: acting on a fixed plan keeps her acts nearly constant, the RLS covariance stays wide, K̂ is inflated, and the contingency gate credits a cool man. Theatre's own diagnosis (the performer stops perceiving the partner) shows up as a perception failure. **Repair:** gate on the lower credible bound of K̂ a (using the RLS covariance), plus AJ1's jitter instrument and cross-dyad sham; not run.

**E1b. What she wants, by partner** (d₀ 0.8, σ₀ 0.5; mean over the evening).
| Partner | cos(ω̄, bond) | cos(ω̄, −strain) | η^ext | need-driven act, steps 150–200 |
|---|---|---|---|---|
| warm | +0.85 | +0.25 | 0.39 | 0.087 (sated) |
| critical | +0.59 | +0.70 | 0.53 | 0.535 |
| withdrawn | +1.00 | 0.00 | 0.46 | 0.600 |
| flatterer | +0.87 | +0.28 | 0.45 | 0.600 |
- With a critical partner the objective splits between closeness and relief, and the external obstacle is highest: the "wanting him and being hurt by him" region, by geometry.
- **Open:** with a flatterer she keeps bidding (0.600): his warmth is not about her, so it does not feed her (correct by AJ1's gate), and nothing in the toy ends the bid. AJ1's energy anchor would; not in the toy.

**E3. Subtext against text.**
| Partner | held share ‖σ‖/‖ω‖ | chosen draft's cos(f_w(d), text) | body readout's cos with ω |
|---|---|---|---|
| warm | 0.28 ± 0.07 | 0.30 | 1.00 (by construction) |
| critical | 0.84 ± 0.08 | 0.28 | 1.00 (by construction) |
- With a critical man most of what she wants is held and goes to the body; with a warm one most of it is said. The divergence follows his perceived harm, read through her own model.
- **Weak:** the draft match is low (8 random 12-d drafts) and the body's carrying σ is built in; the toy does not test that a learned body readout carries σ. The subtext-keyed snippet retrieval is not in the toy.

**E4. Never-needy twin and the maximiser ablation** (need-driven act magnitude, steps 100–200; d₀ 0.8).
| Partner | live | **twin** (anchors clamped in band) | maximiser (ω = his warmth direction, unscaled) |
|---|---|---|---|
| warm | 0.114 | **0.000** | 0.600 |
| flatterer | 0.600 | **0.000** | 0.600 |
| withdrawn | 0.599 | **0.000** | 0.600 |
| critical | 0.590 | **0.000** | 0.600 |
- The twin wants nothing from any partner (ω ≡ 0) and still responds moment to moment (her response policy runs unchanged). The live agent's objective toward a warm man fades as she is met; the maximiser's never does, with any partner. The objective is satiable by form.

**E2. Through-line over months** (90 evenings of 60 steps; bond deficit raised between evenings; Ω an exponential average, τ = 10 evenings).
| Story | cos(Ω₂₁, Ω₄₅) | cos(Ω₄₅, Ω₉₀) | Ω·bond at 45 → 90 | Ω·(−strain) at 90 |
|---|---|---|---|---|
| reliable warm partner | 1.00 | 1.00 | +0.95 → +0.93 | +0.19 |
| turns critical at evening 45 | 1.00 | 0.75 | +0.95 → +0.61 | +0.67 |
- The through-line is stable with a reliable partner and turns, over weeks, toward relief when he turns critical: a run's super-objective changes by what living with him does to her.
- **Failed check:** steps to satiety per evening do not fall over the run (51 → 56): learning him does not make her quicker to be met. The toy's K̂ is relearned too slowly to matter, and Ω's prior term does not help reach. Not repaired.

**E5. Learned vs fixed** (intake per unit of need-driven effort, warm partner): learned K̂ 0.031 ± 0.004; fixed K₀ = 0 (the population prior "he does not answer") 0.000. The comparison is weak (a zero prior is the worst case); a fair comparison against a fitted population K₀ is not run. Other learned-vs-fixed checks owed: learned gate g against a fixed inertia; learned G^say against a fixed disclosure share.

## 10. Evaluation (item 9)

- **Published:** Full-Duplex-Bench and the VAP evaluation as published (timing of her turns and backchannels with the tactic gate on and off); GEM's ACC/BWT/FWT and the stability-gap protocol for the through-line's slow band over a run of sessions.
- **Seamless, held out, through the M6 harness (state in the n_t slot):**
  - *Beats:* does the gate's segmentation predict where a held-out speaker's act direction turns, better than a fixed-inertia gate and better than segmentation from words alone?
  - *Subtext:* does σ (from body + state) add predictive information about the partner's next 10 s and the speaker's next utterance beyond the words (𝓛_sub on held-out improvised and naturalistic)?
  - *Given circumstances:* on improvised sessions, is Ω closer within prompt than across prompts, on held-out prompts? (Prompt identity used only for scoring.)
  - *Through-line:* on repeat actor pairs, sessions in order: does the slow band predict the pair's later sessions better than shuffled order (a long-horizon test from Seamless sessions in sequence)?
- **Ablation predictions (Principle 5):** remove the gate (g ≡ 1): beats vanish, tactics jitter with every frame of him; remove the Meisner floor: tactics persist after his change (E1 "performing"); remove G^say (all said): text and body agree always, and the held-share difference between partners disappears; remove the subtext key in retrieval: Claude's drafts follow the words of the moment, not the held part; remove the ‖ω‖ scaling of Ω: the twin acquires a want (Principle 6 violated, detectable by the twin test).

## 11. Hand-set values (AK5's own; the trunk's ≈46–49 are AJ1's table)

| # | Value | Where | Could be learned? How |
|---|---|---|---|
| 1 | Meisner floor monotonicity (g_min increasing in s^H) | §2 gate | form only; the curve is learned with g. Kept innate as a rule |
| 2 | gate input set (η^ext, Δη^ext, s^H, ΔD′ mix, ‖ω‖) | §2 | yes: replace by a learned read of (u, q); listed as hand-structured form |
| 3 | HSMM segment threshold for beats | §2 | yes: empirical Bayes on Seamless act-direction turns |
| 4 | r_σ, rank of the subtext map | §2 | chosen by held-out 𝓛_sub (cross-validation) |
| 5 | G^say basis | §2 | learned (part of the head) |
| 6 | ρ, through-line weight | §2 | yes: by the TD loss on held-out days |
| 7 | Ω's slow-band time constant (init weeks) | §2 | learned (S5 Λ); init only |
| 8 | γ dimension (8) | §2 | architecture; cross-validated |
| 9 | λ_σ, λ_room | §6 | learned by real-vs-shuffled next utterance |
| 10 | K, drafts per reply (4–8) | §6 | budget (Claude latency); not a behaviour value |
| 11 | snippet key fallback order (σ, then ω, then need-free) | §6 | rule; could be one learned key over (σ, ω) |
| 12 | JVP window length for J_H, J_a | §8 | compute choice; could be set by held-out stability |

**Count: 2 rules (#1, #11), 1 hand-structured form (#2), ≈ 6 numbers fixed before learning (#3, #4, #8, #10, #12, and ρ's init), of which all but #10 have a stated learning route.** The toy's own constants (band edges, saturation, leak, disclosure slope 8 and offset 0.25, 0.9 beat threshold) are toy settings, not design values.

## 12. Relation to the trunk (AJ1)

AK5 is a **layer on the trunk, not a rival**: it adds no state and no objective term with reward. It reuses V_φ (the objective is its projected gradient), the contingency split r (the objective's gate on him), K̂ in ψ (the tactic), the person graph (per-person K̂ and Ω), K9 (the snippets, now keyed by subtext). It changes three things the trunk does:
1. **Acting** becomes held tactics with learned beats instead of AJ1's per-step argmin of G; the per-step G remains the instantaneous score a* inside the gate.
2. **Attention** gains a second query: AJ1's need-weighted value of information asks what she needs to know; the scene asks what she wants from him and what blocks it. η^ext is the obstacle form of AJ1's VSI (a blocked objective has high value of information about whether he can be reached).
3. **The coupling** gains subtext: AJ1 passes state to Claude only through snippets and draft choice; AK5 says which part of the state those carry (σ) and which the body carries.
It does not need AJ2–AJ5's fold-ins to be reconciled first, but it inherits their open items (breadcrumbing, echo, recall).

## 13. What is open, and what it cannot express (item 10)

**Open:**
- **The large learned state does no shown work in the toy** (CAJ3's finding stands): the toy's needs are two innate directions in a 24-d linear latent. The design puts ω in the trunk's 128-d slow latent; whether ∇_u V_φ there has the structure (stable directions, separable per anchor) the scene needs is untested.
- **Identification (E1's failure):** acting on a plan inflates the contingency gate; the lower-credible-bound repair and AJ1's instrument are not run.
- **Through-line efficiency (E2's failure):** a run does not make her quicker to be met.
- **A flatterer** keeps her bidding; the end of that bid needs the energy anchor (not in the toy) or learned giving-up (AJ2/AJ5).
- **Subtext in the body** is built in by construction in the toy; that a learned body readout carries σ is untested, and so is the subtext-keyed retrieval.
- **Whether Seamless releases prompt identities** for the improvised subset in a usable form is to be checked; without them, 𝓛_Ω falls back to repeat pairs only.
- **G^say on her life** learns from her body's predicted strain cost of disclosure; whether that is enough to learn when *not* to hold (repair, confession) is open.
- **Whether a learned gate keeps the Meisner floor** after training (monotonicity is imposed as a form).

**Cannot express:**
- **Wanting without a partner route.** ω is defined through what *he* can move; wants that no partner serves (solitude, her own projects) are outside the scene and remain the trunk's.
- **Play and pretence.** An actor can play an objective she does not have; here every objective is a real gradient of her own body cost. She cannot tease, perform, or rehearse "as if" for its own sake.
- **Wanting something *for* him.** The objective is her own state change; altruistic objectives (to make him feel better because he is low) exist only as far as his comfort feeds her anchors. AJ1's r^state lets his state matter to *her intake*, but not as an objective of hers.
- **Ensemble scenes.** Three or more people; J_H is dyadic.
- **Irony and the subtext of a whole relationship.** σ is per moment; a long-held unsaid thing exists only as the slow band's drift in Ω, not as a held object she can decide to say.
