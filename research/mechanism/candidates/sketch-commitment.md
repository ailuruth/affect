# Sketch (game theory, signalling and commitment lens): show to speak, the face as the only binding channel to the agent's own words

Status: **sketch** (2026-11-29), written under sketch-brief-v2.md. Not critiqued, nothing run, no data or models downloaded.

Read in the original (arXiv PDFs, through pdftotext):
- Koh et al. 2020, Concept Bottleneck Models (arXiv 2007.04612): §2 "Concepts as auxiliary losses or features", §3 (independent, sequential and joint bottlenecks), §6 (test-time intervention).
- Mahinpei et al. 2021, Promises and Pitfalls of Black-Box Concept Learning Models (arXiv 2106.13314): §1, §3 (leakage in soft concepts).
- Lyu et al. 2023, Faithful Chain-of-Thought Reasoning (arXiv 2301.13379): §1, §2 "Faithfulness", Limitations.
- Lee, Cho & Kiela 2019, Countering Language Drift via Visual Grounding (arXiv 1909.04499): §1, §3.1–3.3.
- Cao et al. 2018, Emergent Communication through Negotiation (arXiv 1804.03980): §2.2 (the proposal channel against cheap talk).

Not read, and no claim rests on them: Frank 1988; Hirshleifer 1987; Bénabou & Tirole 2004; Maynard Smith & Harper 2003 (index signals); Dragan et al. 2013 (legibility; host outside this session's network); Harb et al. 2018; FAtiMA, EMA, SAIBA/FML. Read: foundations/sketches/game-theorist.md.

**Author's verdict up front.**
- **Reading A:** a recombination. The structural guarantee is the concept-bottleneck pattern (Koh §3: "ŷ = f(g(x)) relies on the input x entirely through the bottleneck"), with a frozen decoder as in Faithful CoT, applied in a new key space.
- **Reading B:** new for this problem, pending one measurement (M0, §6) that does not yet exist.

## 1. Plain-language intuition

Frank's argument is that emotions are commitment devices. A feeling that shows and is hard to fake makes your later behaviour predictable to the other person, because the feeling, not a later calculation, will drive what you do. Costly-signal (handicap) honesty needs a payoff that depends on the receiver's response, and Principle 6 forbids exactly that payoff. That leaves the other kind of honest signal, the **index**: a signal that is honest because it is causally tied to what it signals.

This sketch makes the agent's face and voice an index of its own next words. The agent's internal state (body, a learned latent, a slow self-record) is private and rich. But it may reach the agent's words, its choice of what to bring up and when it speaks **only through its own displayed face**, read the way people read faces. The reader is a decoder fitted on recorded people: how a person's own listening face foretells their own next utterance.

So the agent has to show in order to speak. A change of feeling that changes what it says appears on its face seconds before the words. What it says honours what its face already showed, under the human convention. Nothing hidden can steer its talk. Its displays are commitments it cannot later break, without any rule saying "keep commitments".

## 2. The exact object

**Clocks.** Sensors at 10 Hz (laugh channels pooled from 30 Hz). The state at Δ = 0.5 s. Words per turn.

**Typed sectors, defined from the ground up.** Only the sensors, the outputs and the given safety layer are kept from the build core: per-expression ceilings c_k, the fast gear, and the shadow ledger at 0.70 c_k. None of 𝓜, care, Π̃, H_id, g, g_o or L_d is used.

| Sector | Variables | Reads | Never reads |
|---|---|---|---|
| 𝒫, private | body b, latent z, self-record s, stance u* | his words with their times, from the ASR normaliser (T); the agent's own spoken words; its own public reading r; elapsed time | his face, voice or prosody (F), or anything computed from F; the rendered face |
| 𝒟, display | display intent d | 𝒫 only | F |
| ℰ, echo | echo output e (given capped routes, plus the reading of him in §5) | F | writes only the face; read by nothing in 𝒫, 𝒜 or Claude's input |
| 𝒜, acts | the frozen decoders F and H; the draft selector; the snippet key | the public word record X and r | z, b, s, u*, F |

The public word record X_t holds both people's utterances with onset and offset times. It has no laughter tokens and no face markers. φ: text → ℝ^16 is a frozen sentence encoder followed by a PCA fitted on Seamless transcripts, with no labels.

**Body (innate).** b ∈ ℝ^5: energy, arousal load, aversive load, contact, information. The cost is satiable: 𝒟(b) = Σ_i relu(|b_i − b_i*| − ε_i)². b is written by:
- his words, through the frozen population word reader (T);
- its own words heard, Γ_own (below);
- innate display costs (holding an expression drains energy);
- time.

Contact reads his turns, not his face.

**Own hearing (innate form; general bias).** Γ_own(w, b) = −α · m(φ(w)) ⊙ (b − b*), with m ∈ [0, 1]^5 the population reader's relevance of the words to each body variable, and α < 1.
- Hearing itself can only contract the body toward its set point, as affect labelling does.
- At satiety it pays zero.
- Pleasant words pay no more than relevant ones.

**Private latent.** z_{t+1} = f_θ(z_t, b_t, a^T_t, a^own_t, s_t), z ∈ ℝ^64, a small GRU on the 2-Hz clock. It never updates per event.
- a^T = (φ of his last two utterances, time since his last onset and offset, in 2-s bins up to 20 s). This is T1's content-and-time-since form.
- a^own = (φ of its own last utterance, r_t).

**Self-record (Bem's self-perception; Bénabou–Tirole's self-reputation, as a computation).** For τ ∈ {10 min, 1 day, 1 week}: s^τ_{t+1} = s^τ_t + (Δ/τ)(ψ(r_t, φ(own last utterance)) − s^τ_t), with ψ a fixed random feature map.
- The agent's slow state is its inference from its own **public** record, which the user also sees, never from its private history.

**Stance and display.**
- u*_t = U_θ(z_t, b_t, s_t) ∈ ℝ^16: an unnamed point in the space of possible next utterances.
- d_t = sat(G(u*_t) + N₀ b_t + ρ_θ(z_t)) ∈ [0, 1]^K, with K = 17 AUs + laugh (+3 head pose if Q30 allows; +3 prosody channels, mapped to TTS by innate synergy rows, because Seamless carries no audio).
  - G is frozen, fitted on Seamless: the mean **partner-free** listening face that precedes saying an utterance near u (defined in §6).
  - N₀ holds the innate newborn body-to-face rows.
  - ρ_θ is a learned residual with ‖ρ‖ ≤ 0.1.
- Rendered face: y_t = Safety(d_t + e_t).

**Public reading.** r_t = R(d_{t−W:t}), W = 10 s. R low-passes at 1 Hz, samples at 1 Hz and quantises each channel at a visibility step δ_k, a general constant near a just-noticeable intensity. It reads d, which equals the shadow run's rendered face up to saturation, because 𝒫 never reads F.

**Act decoders (frozen; fitted offline on Seamless, source 2).**
- F(u | X, r) = N(u; μ(X) + M(X) r, Σ(X)). μ and M are small heads on φ(X). The face acts as a query on the content of the next utterance, so the interaction is content by content, not a gain.
- H(t_onset | X, r): a discrete-time hazard of speaking into a silence.

**Words.** Claude gets c_t = (the approved constant instruction, X_t, S_t), resumed in K = 4 forks, and returns drafts w_1 … w_K.
- Snippets: S_t = the top 3 past spans j by κ_jᵀ M(X_t) r_t, with κ_j = φ of the agent's own utterance in span j. The key is public.
- Selection: w* ~ softmax_k(β log F(φ(w_k) | X_t, r_t)).
- Onset: drawn from H.

**Objective (Principle 10).** J(θ) = E Σ_t 𝒟(b_t), with θ = (f_θ, U_θ, ρ_θ). Credit is path-specific:
- it flows d → r → (S, w*, onset) → Γ_own → b, and d → display cost → b;
- his later words are held at their recorded values, do(his words = factual).

Learning by living is nightly replay. Each turn's K drafts are stored, so the selection under any counterfactual display d′ can be recomputed exactly, with no Claude call. ∇J comes from a score-function estimator over the stored drafts and from backpropagation through G, R and F.

**Offline initialisation.** f_θ and U_θ start from a Seamless fit in which G(U(z(text history))) predicts the human listener's partner-free face from the words heard so far. So on day 1 the agent shows the face a person shows before saying what it is about to say.

## 3. The capability, and why existing methods structurally lack it

**Capability (checkable).** For every internal state, the agent's next words and its speaking onset are conditionally independent of its private state, given the words already said and the human-visible reading of its own face and voice over the last 10 s:

  (z, b, s)_{≤t} ⊥ (w*_t, onset_t) | X_t, r_{≤t}, Claude's sampling noise.

The second half: that reading forecasts its next utterance, by a decoder fitted on other people, at least as well as a person's partner-free listening face forecasts that person's own next utterance (ΔI_agent ≥ ΔI_human, §6). Any change of feeling that changes what it says appears on its face first: the face leads the words, and is honest about them under the human convention.

**Propositions** (by construction; each is a test of an implementation, not of nature).
- **P1, sufficiency.** This is the read table.
- **P2, F-freeness in closed loop.** Every variable in 𝒫, 𝒟 and 𝒜, every own word and every onset is a function of his words with their times, of time and of Claude's noise. The shadow run (his face held neutral) therefore has identical 𝒫, d, words and onsets, so the ledger sees all of the partner-caused face. This closes L11 here, because no closed loop through T carries his face. L16 and L20 are answered because nothing reads 𝓜 or care.
- **P3, show to speak.** Remove the bottleneck (select drafts by φ(w_k)ᵀu* directly). Then ∂J/∂d acts only through the display cost, so the learned part of d (U_θ, ρ_θ) gets only a decay gradient, and the face falls back to the innate rows. **Derived ablation prediction:** the bottleneck is what makes the face expressive beyond reflexes.
- **P4, Principle 6.**
  - No term of J reads his face.
  - His words enter credit only as factual disturbances, so there is no gradient toward eliciting his words, smiles, attention or time.
  - Γ_own caps self-reward at the current deviation, so talking itself into pleasantness pays nothing at satiety.

**Why existing methods cannot have it (structural reasons).**
- **Listener and dyadic face models** (Learning to Listen, the REACT models, Seamless's dyadic models): the face is generated from the partner's input, and the words come from a separate, frozen speech model (known-failures row 7). There is no edge from d to W, so the face carries nothing about the agent's next words beyond the shared X.
- **LLM-tagged avatars:** the face follows the words, so it cannot lead them, and the LM's hidden state drives the words undisplayed (P1 fails).
- **Emotion engines** (FAtiMA, EMA, WASABI, BabyX; described from memory, not read here): coping and action tendencies read the appraisal or emotion variables directly, and the display is a parallel readout. The action node has a parent other than the display, so P1 fails.
- **The build core:**
  - its ≤ 3 snippets and its draft choice R18′ read private state, so P1 fails;
  - its care load and turn hazard read his face, so P2 fails;
  - its face's own displays are not what the draft choice reads.
- **The repository's Mirror Game sketch:** garblings chosen by a private V (P1 fails), and his inferred body in the objective (approval-adjacent).

## 4. Closest prior work, and the honest reduction

**General (reading A).**
- **Concept bottleneck models, Koh et al. 2020 §3.** "ŷ = f(g(x)) relies on the input x entirely through the bottleneck ĉ". P1 is that property. Koh's *independent* bottleneck trains f on true concepts and g separately; here F is trained on people's real faces and D separately. Koh §2 also notes that models using concepts as auxiliary features "cannot intervene in isolation … because of the side channel from x → y". That is the side channel this design removes.
  - **What differs:** Koh needs concept labels. Here the "concepts" are the agent's own face channels, with no target. Their meaning is fixed only by a decoder fitted on humans' face → own next words, and the encoder is trained through the frozen decoder by a body objective.
  - That is exactly the regime of Mahinpei et al. §3: soft concept representations "encode information beyond the pre-defined concepts" even under sequential training. So leakage, meaning private messages to its own future self hidden in face micro-patterns, is this design's central risk (§7, T1b).
- **Faithful CoT, Lyu et al. 2023 §1–2.** The answer is computed by a deterministic solver from a public chain, so the chain is "guaranteed to provide a faithful explanation", while "the Translation stage is still opaque" (Limitations). Here F and H play the solver, d plays the chain and U_θ is the opaque translation.
- **Language drift, Lee, Cho & Kiela 2019 §3.** A sender is fine-tuned by a task reward to send messages to a pretrained receiver, with a language-model likelihood and grounding added to keep the messages human-meaningful. Training U_θ against frozen F is the same game. G's prior plays their language-model term, and Seamless plays their grounding.
- **Cao et al. 2018 §2.2.** The proposal channel is binding and verifiable; cheap talk is "non-binding" and "unverifiable". This design moves the face from cheap talk to a binding, verifiable channel. Here the face binds a *future* act through a fixed decoder.

**Reduction.** Under A this is a concept-bottleneck policy (CBM independent training, faithful-by-construction decoding), with a learned sender against a frozen, human-grounded receiver as in Lee et al. The bottleneck is placed at the agent's own face and the decoder comes from human self-data. Q9 calls that a new key space. **Reading A: not new.**

**What survives.**
- (i) The typing: the bottleneck is drawn at the partner-free display, and F is fitted on the partner-free component of human faces, so mimicry is uncommitted display. That is a falsifiable claim about humans (M0b).
- (ii) The index-honesty argument: under Principle 6, the only informative display is an index, and the bottleneck supplies the agent's reason to display (P3). I have not found this argument in the affective-agent literature, but that literature was not read in the original here.
- (iii) Claude-swap robustness (T4), which follows from F being frozen.

## 5. Face, voice, Claude, reading him, little data

- **Face:** y = Safety(d + e). The committed part d is F-free; the echo e is capped and ledger-checked.
- **Voice:** the prosody channels of d go through innate synergy rows, and the speaking onset comes from H.
- **Claude:**
  - it never sees state, only the transcript and three verbatim snippets chosen by a public key;
  - its draft is selected by how well it fits the face, at ≤ log 4 ≈ 1.4 nats per turn;
  - its chosen words, heard by the agent, are its regulation path (source 1).
- **Reading him through its own body:** his calibrated, partner-residualised face is passed through G⁻¹ (the agent's own display map run backwards) to give û_his, "what a body like mine showing this is about to say". û_his feeds only ℰ, capped and ledger-checked (for example an appraisal display); it reaches no part of 𝒫 or 𝒜. This is formally Principle 3, but functionally thin (§7).
- **Little data:**
  - F, H, G and the encoders are fitted once on about 20,000 recorded strangers;
  - living fits only U_θ (16 outputs), ρ_θ and the GRU's last layer, from about 30 turns an hour, with every draft stored for exact counterfactual replay;
  - no label anywhere.
- **Effective dimensionality:** r ∈ ℝ^{18–24 × 10}. Ablation: project r onto its top 2 components, as a valence-arousal stand-in, and ΔI and the content selectivity of S_t should fall (T2c).

## 6. Measurement and tests on held-out Seamless

**M0, the bottleneck (L19). It establishes the B-reading's bottleneck, and nothing is claimed before it.**
- **Units:** turn transitions where person L listens for at least 2 s and then speaks within 3 s. Use only frames where L is silent (VAD), which excludes articulation (D129 note).
- **Inputs:**
  - X = text up to the end of the partner's utterance;
  - L's 17 AUs + laugh over the last 10 s, through R, scaled by L's session median (bounds only, L10);
  - r = r_∥ + r_⊥, with r_∥ the linear prediction of L's face from the speaker's face at lags 0–3 s (fitted on train) and r_⊥ the residual.
- **Target:** u = φ(L's next utterance), and its onset.
- **Statistic:** held-out log-likelihood gain in nats per turn, ΔI(·) = log p(u | X, ·) − log p(u | X), person-disjoint.
- **Controls standing for existing methods:**
  - X alone: the build core's Claude, and every system whose face cannot reach the words;
  - r_∥: copy-collapsed listener models (row 1);
  - L's mean face: mean-collapsed models (row 2);
  - the speaker's face instead of L's: shared context;
  - L's r_⊥ from another turn of the same conversation: style and session mood;
  - the prompt hash as a covariate (improvised sessions share scripted scenarios).
- **Predictions:**
  - (M0a) ΔI(r_⊥) is above every control, with a 95 % bootstrap interval over people that excludes the other-turn surrogate;
  - (M0b) ΔI(r_⊥) ≥ 2 ΔI(r_∥), meaning mimicry is less committed than the partner-free face.
- **Failure:**
  - if M0a fails, people's faces do not foretell their own words beyond style. The bottleneck would then choke the agent's state off from its words, and the candidate is dropped under B;
  - if M0b fails, the typing that excludes echoes from commitment contradicts human data.

**The engine in the listener seat on held-out speakers (L7).** Each test judges internal state.
- **T1, steering and leakage.**
  - (a) Perturb u* by ±δ along a random direction. d moves within W, then the drafts selected from a fixed draft pool move along F's predicted direction, dose-dependently. Clamping r at its unperturbed value removes all of the word shift, which checks P1 in the implementation.
  - (b) Leakage: F′, refitted on the other half of the Seamless people with a different architecture, must recover at least 0.8 of F's forecast gain on the agent's faces. Below 0.5 counts as steganography, and the claim fails.
- **T2, lesions.**
  - (a) Bypass the bottleneck (select by u* directly). Per P3, the variance of the learned display falls to the innate rows' level after replay, and ΔI_agent falls to about 0.
  - (b) Lesion ℰ, or replace the speaker's face with another person's over the same words. The agent's words, onsets and d are unchanged (P2), so the partner-swap coupling of d is at surrogate level and only e couples.
  - (c) The rank-2 r.
- **T3, coupling beyond surrogates.** ΔI_agent ≥ ΔI_human(r_⊥) from M0. The agent's own face forecasts its own words at least as well as a person's does. Face–face coupling stays inside the ceilings, above segment-shuffle surrogates only on the smile group (as in D129).
- **T4, Claude swap.** Run the same streams with two Claude versions, or two sampling temperatures. F′'s forecast gain on the agent is unchanged within its CI. Words given the same r differ less across versions than in the T2a bypass control.

## 7. Weak points, copy routes and rule checks

1. **The bottleneck is as narrow as human foretelling.** If ΔI_human is small (likely tenths of a nat per turn), the agent's feelings barely reach its words. Draft selection is also capped at log 4 nats per turn. The design trades influence for honesty and cannot buy both.
2. **Leakage (Mahinpei §3).** U_θ, trained through a frozen F, can find off-manifold displays that F decodes strangely, which would be private notes to itself. R, the G prior and ‖ρ‖ ≤ 0.1 mitigate this. Only T1b can show it does not happen.
3. **Its words never answer his face.** Silent sadness gets only the capped echo and û_his on the face, never a spoken "are you all right?". The turn hazard ignores his gaze and face. This is the price of P2, and it is a loss against the build core's scenario table. Reading him is formally present and functionally thin.
4. **The own-hearing loop.** 𝒫 hears its own words, which 𝒫 chose through d. α < 1 and the contraction form bound it, but rumination at a fixed point is possible (compare concern attention, finding 9). The fixed points of r → w* → Γ_own → z → r should be measured.
5. **Tempo (T1, L6).** The GRU on a fixed clock with content-and-time-since inputs is roughly rate-invariant, not exactly. A residual tempo route from his speaking rate to d through 𝒫 is invisible to the ledger, because the shadow holds T equal. It must be measured, sweeping his rate from 5 to 30 utterances a minute as in the concern-attention critique.
6. **Self-pleasing drift (P6-adjacent).** Γ_own's relevance weights m come from a population reader; if m rates warm words as more relevant, the agent learns to show warmth so as to say warm things. The contraction form caps the payoff at satiety but not below it.
7. **Uncommitted display is visible.** The user sees d + e and cannot tell the echo, which binds nothing, from commitment. The echo is bounded by 0.70 c_k. M0b says whether humans have the same split.
8. **Distribution and horizon.** F and G come from about 4-minute stranger conversations, partly actors. Commitments longer than a turn (s at days and weeks) reach the words only through d, and their binding is untestable offline, because Seamless sessions are single.
9. **Q29.** No behaviour rule: F, H and G are fitted, and U_θ is learned. The only hand choices are the typing (a data-flow guard, allowed by the 2026-11-28 extension), W, R's visibility step, K, α and the innate rows. The approved instruction is unchanged. "Keep your commitments" is nowhere written; it is P1.
10. **Copy routes.**
    - No cross-session copy (L2): the self-record and snippets hold only the F-free own record.
    - Nothing memory-derived reaches a gate or gain of ℰ (L3).
    - No nightly target contains the user's face (L4).
    - Draft scoring reads only the agent's own public face, never his predicted state (L5, L18).
    - The self-record does scale d slowly (L13). It is F-free and so not a transfer of his reactivity, but it is a whole-face expressiveness dial on the committed part, outside the 300-s scan, and should be bounded.
