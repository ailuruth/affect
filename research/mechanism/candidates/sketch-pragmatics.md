# Sketch (lens: conversation analysis and pragmatics): the open-pairs state, or what is still owed between us

Written 2026-11-29 under sketch-brief-v2.md. Independent sketch; other sketches not read. Built ground up (L20): it uses none of the build core's 𝓜, care, gates, Λ or L_d. It keeps only the build core's sensors and outputs, the shadow run (his face set to neutral) and the downstream safety layer (per-expression bound, ledger, safety net).

## 1. Plain-language intuition

In conversation analysis a display of feeling is a move. It makes some kind of answer relevant, and it is not finished until the other person takes it up. A laugh invites a laugh. A sad telling invites a sign of concern. A question invites an answer, and the silence after it is noticed. The state proposed here is not a mood vector. It is two ledgers of open moves: what the agent has put forward that he has not yet taken up, and what he has put forward that the agent has not yet taken up. Each open move carries what it did to the agent's own body. The types are strict. Only he can close the agent's moves and only the agent can close his. Neither can keep its own moves open by talking. His face can do only one thing: mark, without saying which muscle moved, that he answered something. The agent's face and voice show its own open and closed moves. Its words take up whichever of his moves still weighs on its body. No move of his can satisfy any of the agent's needs.

## 2. The object

### 2.1 Types, sensors, moves

- **Sources.** O: the agent's own body b, its own rendered face and voice, its own words. W: his words, with their times (incremental ASR, utterance boundaries). F: his face, head and gaze (10–30 Hz, calibrated per channel on his own session baseline).
- **His visible-response detector (the only F input).** While he is not speaking (the listening face, measured as the cleaner window; articulation excluded), an F-move occurs at t when max_k |Δz_k(t)| > θ over his z-scored channels k. Δ is the change over 200 ms, with a 0.5 s refractory period. Output: a bare time stamp. The detector is symmetric in k, so **any permutation of his channels leaves every F-move time unchanged, exactly**. Floors are permuted along with the channels, so L10 does not break this. A held level produces no onset. θ is one sensor constant and names no situation.
- **Moves.**
  - Own moves: each own utterance segment up to a transition-relevance point, each own display onset, each own laugh.
  - His W-moves: each of his utterance segments.
  - His F-moves: the time stamps above.
  - Encoder: e(m) = Enc(content, position), with e ∈ ℝ^d (d = 64). Content is the words through a frozen sentence encoder, or for own displays the own face trajectory over 2 s. Position is who moved, the time since the last move by either person, and whether the move ends a turn. Every F-move gets one learned vector e_F. It carries no content.

### 2.2 State

S_t = (b_t, A_t, H_t) in the factual run and (b̃_t, Ã_t, H̃_t) in the shadow run (his face neutral, so the shadow has **no F-moves at all**).

A slot is σ = (κ, r, β, τ):
- projection key κ ∈ ℝ^d: what kind of next move would take it up;
- open residual r ∈ [0, 1];
- body binding β ∈ ℝ^{n_b};
- onset τ.

A_t holds slots opened by own moves; H_t holds slots opened by his W-moves. Each ledger has capacity 16; when it is full, the slot with the smallest r·exp(−(t−τ)/10 min) is evicted.

**Opening.** A move m by owner ω opens σ with κ = P_ω(e(m)), r = 1, and β = b̃(τ_end + 2 s) − b̃(τ_start⁻), the change in the **shadow** body across the move. For an own move, β is what saying or showing it did to the agent. For his move, β is what his words did to the agent with his face held neutral.

**Closure (cross-party only).** When party ω′ makes move m, only the other party's open slots i are updated:
- a_i(m) = softmax_i ( ⟨κ_i, U e(m)⟩/√d + log r_i + φ(t − τ_i) )  (one move's closing capacity is split over the slots it may answer);
- c(m) = σ(wᵀ e(m)) ∈ [0, 1]  (how much of an uptake the move is);
- r_i ← r_i − min(r_i, c(m) a_i(m)).

For an F-move, e(m) = e_F. Allocation then depends only on the agent's own keys, residuals and ages: a visible response takes up whatever of the agent's is most open and most projects a visible answer.

**Lapse.** r_i ← r_i exp(−Δt h(κ_i, t − τ_i)), with h ≥ 0 learned. An unanswered move stays open past its usual closing time and then fades. There is no omission timer: "late and still open" is simply a region of (r, t − τ, κ) that the heads can read.

**Type rules.**
- **R1.** A party's own moves never change its own residuals. There is no self-refresh, so the agent cannot ruminate by talking (critique of concern-attention, item 9).
- **R2.** F only closes A slots, and only through e_F. It never opens a slot and never writes κ or β.
- **R3.** β comes only from the shadow body (O and W).
- **R4.** A slots appear in no objective, no draft score and no body term.
- **R5.** Every decision (draft choice, initiative, when Claude is called) reads only the shadow state.
- **R6.** Readouts are normalised (softmax over slots and max r). There are no sums or counts over slots (T1, L17).

### 2.3 Body and the one innate coupling

b follows its innate dynamics and reflexes. Word content reaches it through the existing word→body sensor pathway; that part is inherited, not solved here (§7). The one coupling added is **release by one's own uptake**. When an own move closes his slot j by Δr_j:

b ← b − ρ Δr_j Π⁺(β_j),

where Π⁺ keeps only the part of β_j that raised a deficit 𝒟, and ρ = 0.5 is one innate constant. Answering what distressed you settles part of the distress; answering good news does not take away its good effect. The repository's affect-labelling notes (Lieberman 2011; Fan 2018) are the nearest support. This coupling is a learning bias of the body, not a rule about situations, but it is designed (§7).

**P1 (Principle 6 by type).** Through the ledgers, no move of his can lower any 𝒟:
- his W-moves only open H slots, and their β is the ordinary body response to his words;
- his F- and W-moves close A slots, and A slots touch no body term (R4);
- the only ledger route that lowers 𝒟 is release, and release needs an own move.

**P2.** Decisions never model his future moves (§2.5). So no gradient runs from any choice the agent makes to his smiles, attention or time.

### 2.4 Readout

Query q = W_q b, the agent's needs selecting what it attends to. For each ledger L ∈ {A, H}:
- α_i = softmax_i (⟨q, K κ_i⟩ + log r_i + ψ(t − τ_i));
- z_L = Σ_i α_i [V_κ κ_i ; V_β β_i ; ψ(t − τ_i)];
- m_L = max_i r_i;
- z = [b ; z_A ; z_H ; m_A ; m_H].

z (factual) drives expression. z̃ (shadow) drives decisions. The effective dimension is up to 2 × 16 slots × (d + n_b) of bound content, read through need-conditioned attention.

### 2.5 Outputs

- **Face and voice:** y = Safety( reflexes(b, his F through the capped fast echo) + Φ(z) ). Φ is a small MLP to free-display channels and prosody parameters. F reaches Φ only through m_A and the A residuals, as channel-blind closure times. The ledger sees this route, because the shadow's A residuals differ from the factual ones.
- **Words:** K drafts from forked sessions (given). Score_k = 𝒟(b̃ after the release that draft k's closure would cause on H̃, plus the shadow body's response to hearing its own draft). The lowest score wins. This scores only the agent's own predicted body change, from a state his face cannot write (L5, L18). Draft choice ≤ log K nats; §5 says what that means.
- **Initiative:** hazard λ(t) = λ₀(z̃_t), learned. It reads Ã, so a word-unanswered own question raises the hazard of re-speaking at human rates (Bögels 2015 note: about 1–2 s). His silent face cannot change when the agent speaks (R5).

### 2.6 Objective and learning

**Offline (Seamless; no labels): the next-turn proof procedure as the training signal.**
- For every person X in a dyad, build X's ledgers from X's moves and the partner's W- and F-moves, computed exactly as at runtime.
- Train Enc, P_ω, U, w, h, φ, ψ, K and λ₀ end to end. Residuals are differentiable.
- Loss: −log-likelihood of **X's own** next move (onset time, whose turn, content embedding) given z^X. The meaning of a move is learned as what its uptake and its absence do to the mover's own next conduct.
- Φ is fitted to X's own face from z^X. A proxy for X's body is inferred from X's own past face (O for X), never from the partner.

**Living (nightly, per person).** Only W- and O-typed parameters adapt: an adapter on P_H, and U for his word closures. The target is the agent's own next-move timing and shadow body. F is absent from every nightly target (L4).

**One objective (Principle 10).** J = E ∫ 𝒟(b_t) dt, minimised only through the agent's own acts, under R1–R6. Satiation: each H slot can be released once, so a closed slot asks for nothing.

## 3. The capability

**Claim.** The agent's face and voice register, for each of its own earlier moves separately, whether he has taken it up, by any spoken or visible response read without channel identity. Its words take up whichever of his moves still weighs on its own body. Three things hold together:
- (a) relabelling or permuting his face channels leaves its entire state unchanged;
- (b) no move of his can lower any of its regulated deficits;
- (c) his face cannot reach its words or its timing.

Checkable pieces:
- **C1.** In the puppet protocol (§6), ablating his uptake of own move i changes only the outputs bound to slot i: Φ's input through α_i and m_A. Changing his channel labels changes nothing, to machine precision.
- **C2.** After intervening small talk, the chosen draft takes up the earlier move of his with the largest Π⁺β, not the last one.
- **C3.** Draft choice and initiative are identical with his face real or held neutral.

**Why the methods for this problem lack it.**
- **Listener-face models** (Learning to Listen, LM-Listener, DiffListener, the REACT baselines) map speaker windows to listener motion. They have no element indexed by the listener's own prior move that the speaker's later conduct closes, and no internal state for it to act on (known-failures rows 1, 6, 7). A large autoregressive model could represent "was my display answered" implicitly. It could not do so under (a)–(c): its partner input is channel-identified face motion, the very input that makes copying the default (row 1).
- **The build core.** Its own words enter only Λ_V(own) in the gates. Its turn-taking hazard knows whether the last turn ended in a question and whose turn it was (M1). That is the one piece of conditional relevance it has, used for initiative only and for the last turn only. Its care drive reads his face (L16), so (b) fails.
- **Social-drive agents** (Kismet, attachment robots, homeostatic social RL) let partner input satiate a drive. Under (b) that is excluded by construction, and they have nothing in its place.

The structural point is the asymmetric typing of closure. Only the other party can close your slots, and only your own acts can release your body. That typing is what lets partner dependence exist without copying or approval routes (L15). It is a typing, and Q9 says a typing alone is not a new mechanism (§4).

## 4. Closest prior work, read in the original, and the honest reduction

- **Traum & Allen 1994, "Discourse obligations in dialogue processing"** (ACL '94; arXiv cmp-lg/9407011, read in full).
  - Section "Obligations and Discourse Obligations", Table 1: obligations are created by conversation acts through hand-written rules ("S1 YNQ whether P → S2 Answer-if P"; an utterance not understood → repair).
  - Section "Representing Mental Attitudes": "two stacks (one for each conversant) of pending discourse obligations", answered most recent first.
  - Section "The Discourse Actor Algorithm", Fig. 3: obligations first, then intended acts, then "if some material is ungrounded then address grounding situation"; the discourse state lists "Unack'd Speech Acts".
  - **This is my two ledgers, own moves awaiting acknowledgement, and discharge by acts.**
- **Traum's grounding acts (Traum 1995; Traum & Allen 1992)** and **Clark & Brennan 1991**, read only through Mohapatra, Hassan, Romary & Cassell 2024 (arXiv 2403.16609, §2–3). The originals are unreachable from here; only arXiv resolves. Covered: Initiate, Continue, Acknowledge, Repair, ReqRepair, ReqAck, Cancel; units grounded by acknowledgement; and Clark & Brennan's four states, from "did not notice" to "understood".
- **Ekstedt & Skantze 2022, Voice Activity Projection** (arXiv 2205.09812, read in full, §2–5): self-supervised projection of both speakers' voice activity over a 2-s window, as 256 joint states from a causal transformer, with zero-shot shift and backchannel prediction. This is the learned, label-free projection of the next move (my κ, h and λ₀ objective), for voice activity only.
- **Shaikh et al. 2024, "Grounding gaps in language model generations"** (arXiv 2311.09144, §2, §6, §7): LLM replies are "77.5% less likely to contain grounding acts than humans", and preference optimisation erodes them. This bears on Claude.
- **General mechanisms.**
  - Content-addressed slot write: EntNet (Henaff et al. 2017; abstract here; read in full by the concern-attention critique) and NTM.
  - One move's capacity split exclusively over slots: column-normalised or Sinkhorn attention (Sander et al. 2022, Sinkformers; abstract only).
  - Shadow-typed decisions: the build core's own shadow.
- **Not read, and likely closer in the domain.**
  - Buschmeier & Kopp's attentive-speaker agent: an attributed listener state from feedback, which adapts the agent's own presentation.
  - The ICT virtual humans, which joined Traum's dialogue model to EMA appraisal.
  - Both are behind hosts this session cannot reach.

**Reduction.** The open-pairs state is Traum & Allen's two obligation stacks plus Traum's grounding. The stacks become continuous residuals. The hand rules of Table 1 become learned projection keys trained on a VAP-like next-move objective. Discharge becomes EntNet-style content-addressed decrement with an exclusive allocation. To that are added a body binding per slot, need-conditioned attention as the readout, and a typing (R1–R6, the channel-blind F detector, release only by own acts). Every computational part exists. What is the sketch's own: the typing; making the agent's own **affective displays** grounding units that his visible response closes without channel identity; and scoring drafts by the release of his open moves on the agent's own body. The last point is new for this problem. It answers the grounding gap without a rule.

## 5. Face, voice, Claude, reading him, learning

- **Face and voice:** Φ(z) behind the existing output interface and the safety layer. When an own display is taken up, its slot closes and Φ's input relaxes. When it is still open, whatever humans do with an open move shows, as learned from Seamless.
- **Claude:**
  - Claude never sees the state.
  - Draft selection releases the open moves of his that weigh most on the shadow body, so drafts that acknowledge or follow up a heavy move beat presumptive ones exactly when the agent's body is loaded. That is Shaikh et al.'s gap, closed by selection rather than by instruction (Q29).
  - Selection is limited to log K nats. Its content-dependence is in which draft wins, not in Claude's processing. The index's task-vector objection stands.
- **Reading him through its own body:**
  - His words are read as what they did to the agent's own (shadow) body, β.
  - His face is read only as evidence that he answered.
  - Richer reading of his face stays in the capped reflexes.
- **Little data:**
  - The population model is learned offline from about 273,700 Seamless utterances.
  - Per person, only two W-typed adapters move.
  - There are about 61 moves per conversation, so closure data are far denser than the 2–3 rare events per conversation (L14).

## 6. Bottleneck measurement and held-out test

**M0, the first measurement (L19), on Seamless train-side; then sealed on test people.**
- **Hypothesis.** For a speaker S's turn-final utterance u, S's next conduct depends on whether partner P took u up, as a channel-blind P listening-face onset or a P word onset in the 0–1.5 s window. The conduct measured:
  - S re-speaking into the gap (self-selection);
  - S's strain index (the D127 "trouble" instrument, 4–5 per 100 utterances);
  - S's smile decay.
- **Effect size to report:** the gain in log-likelihood, or in AUC, for S's re-speaking and strain onsets over three controls:
  - (i) P's channel-identified face window, standing for listener-face models;
  - (ii) the build core's T features (time since P's utterance ended, question-final flag, last-utterance reading);
  - (iii) an adjacency-shuffle surrogate (P's onset times re-paired to other utterances of S with the gap distribution matched) and a time shift.
- **A second contrast:** uptake of S's move two turns back, against the last turn only.
- **Established if** uptake beats all controls with a confidence interval excluding 0 (ΔAUC ≥ 0.03 pre-set) and the two-back term is reliable.
- **Failure:** no gain over (ii) or over the surrogate. The bottleneck is then absent, and B fails.
- Power is ample: about 12,000 strain events.

**Internal-state test (puppet protocol, held-out people).**
- **Setup.** The engine sits in S's seat. S's recorded words and display onsets are entered as its own moves, its own body runs on its innate dynamics, and P's recorded conduct is real uptake of those moves.
- **T1, lesion.** Replace cross-party closure with time-only decay at the same mean lifetime.
  - Prediction: Φ's outputs no longer differ between taken-up and unanswered own moves (difference falls to surrogate level), while draft choice and initiative are unchanged (R4, R5).
  - Failure: no output change, or any change in draft choice.
- **T2, steering.** Inject closure Δr into one slot i.
  - Prediction: a dose-dependent change in Φ only through α_i, and none when injected into a slot whose κ is orthogonal.
- **T3, coupling beyond surrogates.** The correlation of A residuals with P's actual adjacency must exceed the adjacency-shuffle and partner-swap surrogates.
- **T4, invariance.**
  - Permute P's 17 action units, head and gaze columns: the state must be bitwise identical.
  - Hold P's face neutral: draft choice and initiative must be bitwise identical (C3).
- **T5.** C2 on held-out transcripts with inserted small talk, scored by the shadow body only.

## 7. Weak points, copy and approval routes, rule risks

1. **Novelty.**
   - Under A: a recombination (§4).
   - Under B: it requires M0, and the unread domain work (Buschmeier & Kopp; ICT virtual humans) may already show uptake-dependent adaptation of an agent's own presentation.
2. **Channel-blind is not copy-free.** Φ, fitted on human faces that do mimic smiles, can learn "smile after any visible response". The result would be a timing-locked partial copy whose channel content comes from the agent's own keys. The route is counted: factual and shadow differ, and the ledger bounds it.
3. **Pursuit.** The initiative hazard reproduces human re-speaking after an unanswered move. With a partner who rarely answers, the agent will pursue at human rates. No reward is involved, but the behaviour exists. A slot cannot refresh itself (R1), and each pursuit opens a new slot that lapses.
4. **Release (ρ, Π⁺) is designed.** It is close to a hand-coded relation ("answering settles distress"). Its support is indirect: affect labelling.
5. **β inherits the word→body pathway,** the hardest unsolved part, and this sketch does not solve it. If that pathway reads his face anywhere, P1 and R3 fail. It must be shadow-only.
6. **Thresholds and segmentation.** θ, the transition-relevance-point segmentation and the 2-s binding window are sensor constants. Overlapping talk makes the exclusive allocation ill-posed.
7. **Tempo.** The normalised readout dilutes as his move rate fills the ledger, so faster talk spreads attention. Use max-form readouts (L17), and count the eviction rule as a tempo route.
8. **Time scales.** Cross-session open slots (what he said yesterday that the agent never took up) need a lapse beyond 4 min, which is unidentifiable on 4-min stranger conversations (concern-attention critique, item 6). Day-scale lapse is unlearned.
9. **The face-to-words route** is closed by R5 only if Claude's transcript carries no markers derived from his face.

**Verdict (author).**
- **Reading A:** recombination. Traum & Allen's obligation stacks plus grounding, made continuous and learned, with EntNet-style closure and a typing.
- **Reading B:** not established. It is a candidate only if M0 shows that uptake of one's own moves governs conduct beyond the build core's features and surrogates, and only if the unread domain priors lack uptake-closed affective displays.
- **Survives** as a component: the closure typing (R1–R6, channel-blind F detector, release only by own acts), and draft scoring by release of his open moves.
