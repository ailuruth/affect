# Sketch (lens: conversation analysis and pragmatics): the open-pairs state, or what is still owed between us

Written 2026-11-29 under sketch-brief-v2.md. Independent sketch; other sketches not read. Built ground up (L20): it uses none of the build core's 𝓜, care, gates, Λ or L_d. It keeps only the build core's sensors and outputs, the shadow run (his face set to neutral) and the downstream safety layer (per-expression bound, ledger, safety net).

## 1. Plain-language intuition

In conversation analysis a display of feeling is a move. It makes an answer relevant and is not finished until the other takes it up; a laugh invites a laugh, a question makes the silence after it noticeable. The state here is not a mood vector but two ledgers of open moves: what the agent has put forward that he has not taken up, and the reverse. Each open move carries what it did to the agent's own body. Only he can close the agent's moves, only the agent can close his, and neither can keep its own open by talking. His face can only mark, without saying which muscle moved, that he answered. The agent's face and voice show its own open and closed moves; its words take up whichever of his moves still weighs on its body; neither his face nor his taking-up of the agent can satisfy any of its needs (only what his words say can move its body).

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

A slot is σ = (κ, r, β, τ): projection key κ ∈ ℝ^d (what next move would take it up), open residual r ∈ [0, 1], body binding β ∈ ℝ^{n_b}, onset τ. A_t holds slots opened by own moves; H_t holds slots opened by his W-moves. Each ledger has capacity 16; when it is full, the slot with the smallest r·exp(−(t−τ)/10 min) is evicted.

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

**Offline (Seamless; no labels): the next-turn proof procedure as the training signal.** For every person X, build X's ledgers from X's moves and the partner's W- and F-moves exactly as at runtime, and train Enc, P_ω, U, w, h, φ, ψ, K, λ₀ end to end (residuals are differentiable) on −log-likelihood of **X's own** next move (onset, whose turn, content embedding) given z^X: a move's meaning is learned as what its uptake and its absence do to the mover's own next conduct. Φ is fitted to X's own face from z^X, with X's body proxy inferred from X's own past face, never the partner's.

**Living (nightly, per person).** Only W- and O-typed parameters adapt: an adapter on P_H, and U for his word closures. The target is the agent's own next-move timing and shadow body. F is absent from every nightly target (L4).

**One objective (Principle 10).** J = E ∫ 𝒟(b_t) dt, minimised only through the agent's own acts, under R1–R6. Satiation: each H slot can be released once, so a closed slot asks for nothing.

## 3. The capability

**Claim.** The agent's face and voice register, for each of its own earlier moves separately, whether he has taken it up, by any spoken or visible response read without channel identity. Its words take up whichever of his moves still weighs on its own body. Three things hold together:
- (a) relabelling or permuting his face channels leaves its entire state unchanged;
- (b) no move of his lowers any regulated deficit except through the content of his words acting on the body: never through his face, his attention, or his uptake of the agent;
- (c) his face cannot reach its words or its timing.

Checkable: **C1** (puppet protocol, §6) ablating his uptake of own move i changes only outputs bound to slot i; relabelling his channels changes nothing to machine precision. **C2** after intervening small talk the chosen draft takes up his earlier move with the largest Π⁺β, not the last. **C3** draft choice and initiative are identical with his face real or neutral.

**Why the methods for this problem lack it.**
- **Listener-face models** (Learning to Listen, LM-Listener, DiffListener, REACT baselines) map speaker windows to listener motion, with no element indexed by the listener's own prior move and no internal state (known-failures rows 1, 6, 7). An autoregressive model could represent "was my display answered" implicitly, but not under (a)–(c): its partner input is channel-identified face motion, the input that makes copying the default (row 1).
- **The build core.** Own words enter only Λ_V(own) in the gates; its turn hazard knows whether the last turn ended in a question (M1), its one piece of conditional relevance, for initiative and the last turn only. Its care drive reads his face (L16), so (b) fails.
- **Social-drive agents** (Kismet, attachment robots, homeostatic social RL) let partner presence or faces satiate a drive, which (b) excludes.

The structural point is the asymmetric typing of closure (only the other closes your slots; only your own acts release your body), which lets partner dependence exist without copy or approval routes (L15). Q9: a typing alone is not a new mechanism (§4).

## 4. Closest prior work, read in the original, and the honest reduction

- **Traum & Allen 1994, "Discourse obligations in dialogue processing"** (arXiv cmp-lg/9407011, read in full). Table 1: obligations created by hand rules ("S1 YNQ whether P → S2 Answer-if P"; not understood → repair). "Representing Mental Attitudes": "two stacks (one for each conversant) of pending discourse obligations", most recent first. "The Discourse Actor Algorithm", Fig. 3: obligations, then intended acts, then "if some material is ungrounded then address grounding situation"; state lists "Unack'd Speech Acts". **This is my two ledgers and discharge by acts.**
- **Traum's grounding acts and Clark & Brennan 1991**, read only through Mohapatra et al. 2024 (arXiv 2403.16609, §2–3; originals unreachable, only arXiv resolves): Initiate, Continue, Acknowledge, Repair, ReqRepair, ReqAck, Cancel; Clark & Brennan's four states from "did not notice" to "understood".
- **Ekstedt & Skantze 2022, Voice Activity Projection** (arXiv 2205.09812, read in full, §2–5): self-supervised projection of both speakers' voice activity, 2-s window, 256 joint states, causal transformer, zero-shot shift/backchannel. The learned label-free projection of the next move (my κ, h, λ₀ objective), for voice activity only.
- **Shaikh et al. 2024, "Grounding gaps"** (arXiv 2311.09144, §2, §6, §7): LLM replies "77.5% less likely to contain grounding acts than humans"; preference optimisation erodes them.
- **General:** content-addressed slot write (EntNet, Henaff et al. 2017, abstract here, read in full by the concern-attention critique; NTM); exclusive allocation of a move's capacity (column-normalised/Sinkhorn attention, Sinkformers, abstract only).
- **Not read, likely closer in the domain** (hosts unreachable): Buschmeier & Kopp's attentive-speaker agent (attributed listener state from feedback adapts the agent's own presentation); the ICT virtual humans (Traum's dialogue model joined to EMA).

**Reduction.** The open-pairs state is Traum & Allen's two obligation stacks plus Traum's grounding, with continuous residuals for stacks, learned projection keys (a VAP-like next-move objective) for Table 1's hand rules, EntNet-style content-addressed decrement with exclusive allocation for discharge, a body binding per slot, need-conditioned attention as readout, and a typing (R1–R6, channel-blind F detector, release only by own acts). Every computational part exists. The sketch's own: the typing; the agent's own **affective displays** as grounding units that his visible response closes without channel identity; and draft scoring by release of his open moves on the agent's own body, which answers the grounding gap without a rule.

## 5. Face, voice, Claude, reading him, learning

- **Face and voice:** Φ(z) behind the existing output interface and safety layer; a taken-up display's slot closes, an open one shows what humans do with open moves (learned).
- **Claude:**
  - Claude never sees the state.
  - Draft selection releases the open moves of his that weigh most on the shadow body, so drafts that acknowledge or follow up a heavy move beat presumptive ones exactly when the agent's body is loaded. That is Shaikh et al.'s gap, closed by selection rather than by instruction (Q29).
  - Selection is limited to log K nats. Its content-dependence is in which draft wins, not in Claude's processing. The index's task-vector objection stands.
- **Reading him through its own body:** his words as what they did to the shadow body (β); his face only as evidence that he answered; anything richer stays in the capped reflexes.
- **Little data:** population model offline on about 273,700 utterances; per person only two W-typed adapters; about 61 moves per conversation, far denser than the 2–3 rare events (L14).

## 6. Bottleneck measurement and held-out test

**M0, the first measurement (L19), on Seamless train-side; then sealed on test people.**
- **Hypothesis.** After a speaker S's turn-final utterance u, S's next conduct (re-speaking into the gap; the D127 strain instrument, 4–5 per 100 utterances; smile decay) depends on whether partner P took u up (a channel-blind listening-face onset or a word onset within 0–1.5 s).
- **Controls:** (i) P's channel-identified face window (listener-face models); (ii) the build core's T features (time since P's utterance end, question-final flag, last-utterance reading); (iii) adjacency-shuffle (P's onsets re-paired to other utterances of S, gap distribution matched) and time-shift surrogates. A second contrast: uptake of S's move two turns back.
- **Established if** uptake adds log-likelihood/AUC over all controls (pre-set ΔAUC ≥ 0.03, CI excluding 0) and the two-back term is reliable. **Failure:** no gain over (ii) or the surrogates; then B fails. About 12,000 strain events give ample power.

**Internal-state test (puppet protocol, held-out people).** The engine sits in S's seat: S's words and display onsets enter as its own moves, its body runs on its innate dynamics, and P's recorded conduct is real uptake.
- **T1, lesion:** closure replaced by time-only decay at equal mean lifetime. Predict: Φ's outputs no longer differ between taken-up and unanswered own moves (to surrogate level), while draft choice and initiative are unchanged (R4, R5). Failure: no output change, or any draft change.
- **T2, steering:** inject Δr into slot i; predict a dose-dependent change only through α_i, none for an orthogonal-κ slot.
- **T3, coupling:** A residuals track P's actual adjacency beyond adjacency-shuffle and partner-swap surrogates.
- **T4, invariance:** permuting P's 17 AU, head and gaze columns leaves the state bitwise identical; P's face neutral leaves draft choice and initiative bitwise identical (C3).
- **T5:** C2 on held-out transcripts with inserted small talk.

## 7. Weak points, copy and approval routes, rule risks

1. **Novelty.**
   - Under A: a recombination (§4).
   - Under B: it requires M0, and the unread domain work (Buschmeier & Kopp; ICT virtual humans) may already show uptake-dependent adaptation of an agent's own presentation.
2. **Channel-blind is not copy-free.** Φ, fitted on faces that mimic smiles, can learn "smile after any visible response": a timing-locked partial copy. Counted (factual and shadow differ), bounded by the ledger.
3. **Pursuit.** The learned hazard re-speaks after unanswered moves at human rates; with a rarely answering partner the agent pursues. No reward, but the behaviour exists; R1 and lapse bound it.
4. **Release (ρ, Π⁺) is designed,** close to a hand relation ("answering settles distress"); support is indirect (affect labelling).
5. **β inherits the word→body pathway,** unsolved here; if it reads his face anywhere, P1 and R3 fail.
6. **Sensor constants** (θ, segmentation, 2-s binding); overlapping talk makes the allocation ill-posed.
7. **Tempo:** the normalised readout dilutes as his rate fills the ledger; use max-forms (L17) and count eviction as a tempo route.
8. **Day-scale lapse** is unidentifiable on 4-min conversations (concern-attention critique, item 6).
9. R5 closes the face-to-words route only if Claude's transcript carries no markers derived from his face.
10. **His word content still moves the body** (praise can lower a deficit). P2 (no decision models his future moves) removes the gradient toward eliciting it; a critic should check that the nightly adapters do not reintroduce one.

**Verdict (author).**
- **Reading A:** recombination. Traum & Allen's obligation stacks plus grounding, made continuous and learned, with EntNet-style closure and a typing.
- **Reading B:** not established. It is a candidate only if M0 shows that uptake of one's own moves governs conduct beyond the build core's features and surrogates, and only if the unread domain priors lack uptake-closed affective displays.
- **Survives** as a component: the closure typing (R1–R6, channel-blind F detector, release only by own acts), and draft scoring by release of his open moves.
