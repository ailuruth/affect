# Coupling round 2: a frame that meets the requirements, a bottleneck to measure first, and two mechanisms tied to it (2026-11-30)

**REDUCED BY THE OPERATOR'S DECISION OF 2026-12-01 (problem-internal-state.md):** every anti-copy part is withdrawn: route typing P/H/R as a copy guard, the ε budgets and KL accountant, the c_R and per-move copy ceilings (only physical limits remain), the shadow as a requirement, and the no-attractor check. The operator's diagnosis is the open problem: the engine's internal state n_t is used here only as an attention query, with no structure or dynamics of its own.

**What round 1 found** (candidates/coupling-round-1.md; both critiques in candidates/critique-coupling-round-1-*.md):
- the felt-phase encoding is a new *use* of an existing operator, not a new operator;
- the design as a whole had copy routes and gaps.

**How round 2 answers.** It splits three things round 1 mixed:
- **the frame (§1):** typing, routes, Claude, time scales and feasibility, which any coupling must satisfy;
- **the bottleneck (§2):** what simple couplings fail at on the frozen layer, to be measured before any new mechanism is built (reading B, condition 1);
- **two mechanisms (§3, §4):** each claimed only for the bottleneck outcome that would justify it.

**New fact since round 1 (D158).** The build session's plumbing is in place:
- **read:** after each language-model decode, the last token's final hidden state, n_embd = 4096 floats, is published to the engine over a local socket;
- **write:** a per-layer additive vector (`llama_set_adapter_cvec`), applied before each subsequent decode.

That is the available envelope. Anything beyond it needs a named plumbing change.

## 1. The frame: what any coupling must satisfy

### F1. The state the coupling reads is the build core's, and there is no new latent

- **What the coupling reads.** Following Principle 10 and critique item 6, the coupling reads the build core's own state: B_T, B_F, and the engine-side shadow B_F^Σ, which is B_F with his face held at neutral (K3). It adds **no** new latent dynamics. Round 1's candidate D, a shared self/other variational latent, is withdrawn, for two reasons:
  - it was a copy route (critique item 1);
  - it was a second core (item 6).
- **How the coupling is trained.** The engine is run on each recorded Seamless listener's inputs: the partner's words, timing and face, and her own acts. The resulting state trajectory is paired with her behaviour. This is a population imitation prior (K4b ii).
- **What it cannot learn.** It learns only how the parts of the state that inputs drive map to behaviour. Parts no recorded input drives (the body's drives, slow need) get no training signal. Their maps stay at the build core's innate settings. They may later adapt only from his words, his timing, the agent's acts and time (K4).
- **The reading of him** (Q20) is the build core's existing knowing side. It never sets the agent's own state (critique item 1).

### F2. Routes are typed, and his influence is bounded per unit

Three routes into the layer:

| Route | Driven by | May enter | Bound |
|---|---|---|---|
| **P (partner-free)** | B_T and the shadow B_F^Σ | anywhere the mechanism needs: residual, attention | none needed for copy (no partner signal by construction). K5: no integrated rate of T unless counted as a tempo route and shown not to reach the face |
| **H (his influence through the state)** | B_F − B_F^Σ, the partner-caused part | **only** (a) the decision's log-odds and (b) the prosody projection of the speech generator's input, per unit | per unit, the KL between coupled and P-only decision distributions ≤ ε_dec. The prosody shift ≤ the per-expression ceilings, with the ledger at the output. Single-step, composed over units (K2, K3) |
| **R (raw: the layer hears his voice, and sees his face if not masked)** | the layer's own audio (and video) encoders | the whole layer | **none possible**: no shadow can be run (critique item 2). Hence two operator questions: Q42 (mask faces) and its audio counterpart (§1 F6) |

### F3. Claude: content, by a learned interface, and never the state

- **Claude's role.** Claude stays for content depth and memory (D155). Its text fragments enter the layer as text tokens at unit boundaries. That is the pattern DuplexOmni uses for its asynchronous "thinking layer" (notes/duplexomni-2026.md).
- **How the layer uses them is learned:** a fine-tune on dialogues where such fragments are present. No rule says when to voice them.
- **Claude never reads the state** (Principle 4).
- **What reaches Claude.** The layer's spoken words, shaped by route H, reach Claude as transcript. Their partner-caused influence is bounded by route H's per-unit KL, composed over turns. This is K9's divergence path.
- **The details of the division of labour** are a separate design item. It is recorded here as part of the frame, and is not this coupling's claim.

### F4. Time scales: causal, and the engine owns all sub-second events

- **Decisions and playback.** The layer decides at the end of unit u. Its voice can start no earlier than decision time + measured latency L (text, TTS, Token2wav). Playback is scheduled at that time plus a within-window offset (critique item 10).
- **The within-unit offset π**, for the onset of what the layer will say, is read only from partner-free state and the layer's decision probability. It does not read h_u, which carries his raw audio.
- **No lexicon at runtime** (K12). The engine does not classify the layer's text into "backchannel" or "laugh".
- **Nonverbal vocalisation** (laughs, breaths) comes from the engine's own laugh synthesiser (the build core's; spec A9), timed by the engine. It is not from the layer: CosyVoice2 makes laughter only from labels.
- **The face** is the engine's, at 30 Hz, previewing a scheduled onset when one is pending.

### F5. Feasibility gate

- **M6, the build session's memory and latency measurement (D155 item 3), is a go/no-go gate** before any training money is spent.
- **Fallbacks, named now:**
  - (i) a smaller quantisation;
  - (ii) **the layer without its vision encoder**: −1.1 GB, and 64 fewer tokens per unit. Its scene route is lost; the engine's face reader is unaffected;
  - (iii) Moshi on MLX, which is also doubtful on M1;
  - (iv) other hardware, which is the operator's decision.
- **Memory still to budget:** the engine's own ASR (B_T needs his words, and the layer gives no user transcript), echo cancellation, and KV growth.

### F6. Two questions for the operator

- **Q42 (faces in the layer's video)** and its **audio counterpart**: should the layer hear his voice with its prosody flattened? That means pitch and energy normalised by WORLD re-synthesis before Whisper. It would hear his words and timing but not his affective tone, which would reach the agent only through the state. The cost is CPU on the M1, and some loss of what tone tells about meaning.
- **Without both masks, route R is an unbounded copy route.** The design cannot make it safe; only the masks can.

## 2. The bottleneck to measure first (measurement M5, measurements/coupling-pretest.md)

Reading B needs a number showing where the existing ways of coupling fail on this problem. The obvious simple couplings, all runnable with D158's plumbing or a logit bias:
- **(a)** a state-conditioned logit bias on `<|listen|>`/`<|speak|>`;
- **(b)** additive per-layer steering vectors (CAA-style), one per behaviour direction, scaled by a state-dependent coefficient;
- **(c)** the same with FiLM-style multiplicative scaling, if the plumbing is extended.

M5 measures, on the frozen layer, what each can move and at what cost:
- unit-level listen/speak rates;
- onset latency;
- the layer's prosody (pitch and energy of its own output);
- content quality (text perplexity under a reference LM, and ASR WER of its own speech);
- voice identity (speaker-embedding cosine to the reference).

All are measured as dose–response curves, plus held-out Seamless onset likelihood when the coupling is fitted on train.

**The design is fixed in advance** for each M5 outcome (§5, and design-responses.md M5).

## 3. Mechanism α: output-space minimum-norm coupling (OMC)

**Idea.** Specify the coupling in the coordinates of **behaviour**, not of the residual stream. The engine's state sets bounded targets for the layer's behaviour-relevant outputs. The vector written into the residual is the **smallest** one that achieves them, under a learned local model of how the layer responds. It is constrained to leave the layer's content prediction unchanged to first order.

**The object.** At each decode, let:
- y = (y_dec, y_pros) be the behaviour readouts:
  - y_dec, the log-odds of `<|speak|>` against `<|listen|>` at the decision position;
  - y_pros ∈ ℝ^m, a learned projection of the speech generator's input, fitted to the layer's own output pitch, energy and rate;
- c be the content readout: the layer's next-text-token logits restricted to the top-K tokens;
- J_y = ∂y/∂v and J_c = ∂c/∂v be the Jacobians with respect to the stacked per-layer residual write v = (v_l), over the layers L_w.

The engine sets the target shift δ(x) = (δ_dec, δ_pros):
- through route P: any value in a learned bounded range;
- through route H: within the per-unit bounds of F2.

The write is

  v* = argmin_v ‖v‖²_M  subject to  J_y v = δ(x),  J_c v = 0,

which is v* = M⁻¹ Aᵀ (A M⁻¹ Aᵀ)⁻¹ [δ; 0] with A = [J_y; J_c] (the minimum-M-norm solution).

**Where the Jacobians come from.**
- **Offline:** the frozen layer on train data in bf16, giving J at a set of anchor states. A small network maps the published hidden state h_u to (J_y, J_c) in a low-rank form, because A has few rows: 1 + m + K.
- **Online:** a correction from the observed effect of past writes on the published h. This is recursive least squares on the residual of y, which is cheap.

**Properties.**
1. **Effects are specified and bounded where the requirements are stated: in behaviour.** The per-expression ceilings (Q18) apply to δ_pros per channel and to δ_dec. A bound on δ_dec is a bound on the decision's log-odds shift, which gives a per-unit KL bound on the decision. That is the K2/K3 form route H needs.
2. **Sign-flippable, with no single dial.** δ is a vector set per channel by the state, context and relationship.
3. **First-order content invariance.** J_c v = 0 means the next-text distribution is unchanged to first order. This answers the steering literature's failure mode, fluency loss at high dose, structurally rather than by capping a scalar.
4. **Adaptive.** Because v depends on h through the Jacobians, the same target needs a different push depending on what the layer is already inclined to do. A fixed steering vector cannot do this.
5. **Implementable now.** v is a per-layer additive vector, which is exactly D158's write. The constrained solve has 1 + m + K rows, a few hundred floats of linear algebra per decode, on the engine's CPU.

**Relation to existing work, to be checked by the critique.**
- Null-space projection is used in model editing (AlphaEdit, 2024), to protect preserved knowledge.
- Optimal-control views of steering exist.
- Linear "representation control" (RepE) exists.
- **What is claimed new:** a coupling defined by behaviour-space targets from an external state, realised by the minimum-norm content-null write, with a per-unit KL bound by construction. Its novelty under B rests on M5 showing that (a) and (b) move timing or prosody only together with content or voice degradation.

**Limits.**
- First-order only. A large δ needs an iterated solve or a trust region.
- The Jacobian model may be wrong where the layer is unlike the training states.
- The write applies to every position of a decode batch, so δ also affects the layer's encoding of the incoming unit. That has to be measured.

## 4. Mechanism β: a state-tagged cache read relationally (narrowed from round 1's FPE)

Narrowed as the novelty critique asked:
- the claim is only the structural property: **each cached token keeps the partner-free state of its moment, and attention reads it relationally, at zero token cost**;
- felt time is counted in tokens;
- offsets are bounded per band (|β_j| ≤ ω_j D_max);
- the high-frequency planes are left unwarped;
- sinks, BOS, prompt and voice-reference tokens are protected;
- route **P only**.

**The capability it alone could show:** state-congruent retrieval. When the agent is in a state like an earlier one, the layer's attention returns to what was said then. That is aboutness over the conversation, from the partner-free state.

**Costs:**
- new rope kernels on CPU and Metal, with float per-token, per-band angles;
- stored per-token phases, with re-rotation for the sliding window;
- these are outside D158's envelope.

**Gated by M5 and by M2.** It is pursued only if M5's pre-test shows the frozen layer's behaviour is sensitive to warped phases without degradation, **and** M2 (history-bottleneck) shows that earlier content matters beyond recent context.

## 5. What each M5 outcome decides (fixed now, appended to design-responses.md)

| M5 outcome | Design action |
|---|---|
| (a) the logit bias and (b) steering move timing and prosody across the human range with no measurable content or voice cost | **No new mechanism is needed** for timing. The coupling is (a) + (b) under the frame. The novelty search moves to expression form and to state-congruent retrieval (β) |
| (b) moves timing or prosody only with content or voice degradation | **OMC (α) is aimed at this bottleneck.** It is built and tested against (a)/(b) at matched norms |
| Nothing moves timing within the layer's 1-s grain without degradation | Timing control lives in the engine (F4): the layer's decision is taken as given, and the engine only schedules within it |
| Phases change behaviour without degradation, and M2 shows content history matters | β is built (new kernels) |

## 6. Scoring against the operator's requirements (author's view; to be critiqued)

| Requirement | Frame + α (+ β) |
|---|---|
| New, attention-level depth | α: behaviour-space minimum-norm control with content-null constraint (claimed, pending prior-work check and M5). β: state-tagged relational cache (narrow) |
| Not a scalar, not one linear injection, not a few hand-picked variables | α: a learned per-decode solve over all written layers, adaptive to the layer's state; targets are a vector over channels |
| No labels or classifiers | yes. The prosody readout is fitted to the layer's own pitch and energy numbers. No lexicon at runtime |
| Q18 | per-channel signed targets with ceilings in behaviour space; the ledger at the face and voice outputs; route R closed only by masks (F6) |
| Evidence, never reward | his influence only through route H, bounded; nothing is optimised toward his replies |
| No rules | the targets are learned maps from state; the Jacobians are learned; scheduling is learned (π) |
| Two visual routes | the engine reader feeds B_F, which reaches the layer only through route H. The layer's video is masked or dropped (F5 ii, F6) |
| Training | the Jacobian models and the target maps need forward passes of the frozen layer in bf16 on Seamless audio (an operator amendment for raw audio on the cloud), not backprop through the layer. That is much cheaper than round 1 |
| ≤ 12 GB, real time | α adds a small CPU solve per decode; the layer itself is the risk (F5) |
| Published benchmarks | Full-Duplex-Bench v1/v1.5 and FD-Bench as regression checks (engine-on against engine-off; state fresh per sample, learning frozen, no face). Duplex-MPE when released. The coupling's own held-out tests in M5 |

## 7. The frame, corrected after the critique (2026-11-30; candidates/critique-coupling-round-2.md fixes 1, 2 and 6)

**F2′. Route H is exact and writes nothing into the residual stream.** His influence, the partner-caused part B_F − B_F^Σ, reaches the layer only as:
- **(a) A logit bias on the control tokens.** This covers `<|speak|>`/`<|listen|>`, `<|turn_eos|>`, `<|tts_bos|>` and `<|chunk_eos|>`, applied at the decision and turn-end positions only.
  - The bias vector b_H has a per-token bound, and the KL is computed on the **post-sampler** distribution.
  - For control tokens the sampler is made smooth: they are kept out of the top-k/top-p truncation and listen_top_k's early return, so their support never changes. The KL is then finite and exactly computable.
  - Because a logit bias changes nothing in the KV cache, the per-step conditional KL given the shared history *is* this per-position KL. The K2/K3 chain rule composes it over steps without an unaccounted cache term.
- **(b) An additive shift on the speech generator's conditioning after Qwen** (the 768-d input). It is bounded per channel by the per-expression ceilings, with the ledger at the voice output.
  - The partner-free comparison voice is the same shift with B_F^Σ instead of B_F. It is computed engine-side with no second layer pass, because the shift is additive and post-Qwen.
  - **Plumbing:** a TTS-side hook. This is a small change outside D158's envelope, named for the build session.

**Route P (partner-free) may use any operator,** including the residual write, if M5 shows one is needed.

**Every residual-stream write is route P only.** No quantity derived from his face, or from anything his face writes, enters the residual.

**F3′. What reaches Claude, by the chain rule.**
- Route H's only effect on the layer's words is through (a): the decision and turn-end tokens condition the text that follows. A residual-free logit bias changes the text distribution only through those control tokens, so the KL between the H-on and H-off word streams of a turn is bounded by the sum of the control-token KLs in that turn. The chain rule applies with no cache term.
- Route (b) never touches the text.
- **Route R** (the layer's own hearing and sight of him) is not bounded by anything. It remains for the operator's masking decision (F6).
- **K8 loops** (his face → the agent's timing → his replies → T) are counted at the bound's composed value per turn. That is what the ledger's loop accounting already does for timing.

**F7. The write schedule** (critique fix 6):
- **Frames are tagged** with (decode site, unit index, position range), and a stale frame is discarded rather than applied.
- **Route P residual writes** (if any) are set at unit boundaries and cleared after the unit.
- **Route H biases** apply at the decision and turn-end positions only.
- **Costs:**
  - bias vectors: a few floats;
  - the TTS shift: 768 floats per unit;
  - a residual frame: up to 36 × 4096 floats (about 590 KB) per unit.

  A residual frame every second is acceptable on the local socket, but its socket and CPU cost must be measured in M6.

**F8. Laughs and arbitration.**
- The engine's laugh synthesiser and the layer's speech never overlap: the engine schedules a laugh only in a unit where the layer's decision is `<|listen|>`, or after its turn ends.
- The laugh's timbre is matched to the cloned voice by the synthesiser's own voice parameters, fitted to the reference clip.
- That is a fit, not a rule. The scheduling itself is learned (π, F4).

**F9. Training order** (critique: the Claude fine-tune changes the Jacobians).
- If the layer is fine-tuned to take Claude's fragments, that fine-tune comes **first**, and every Jacobian and dose–response in M5 is re-measured on it.
- The fragment data source is open. Candidates:
  - dialogue datasets with an assistant's notes;
  - synthetic fragments made by Claude from Seamless transcripts. That needs the transcripts on the cloud, under the same amendment.

## 8. Frame item F3, informed by the fast–slow reading (2026-11-30; notes/fast-slow-dialogue-agents.md)

The form recommended for the Claude–layer division of labour. It is not claimed as new, and is to be critiqued with the next design round.

- **Trigger: a learned delegate token in the layer, trained SALMONN-duo-style.**
  - Its labels come from the layer's own failure on content: over several rollouts, does its unaided answer fall short of the answer with Claude's fragment?
  - Training is RL with a per-call cost sized to the ~450 calls/day budget.
  - It is a fine-tune of the layer, so it comes before every other fit (F9).
  - The alternative, if the Mac cannot afford a second pass, is Jarvis's routing-only LoRA gate.
- **What Claude receives:** text only.
  - the ASR transcript of both people up to the moment of the call;
  - the build core's memory snippets (≤ 3 verbatim, K9);
  - **no private task text from the layer.** A task description written by the layer would be an uncounted text stream from a model that hears his raw voice (route R).
- **What comes back:** text fragments, entering the layer as context at unit boundaries. The layer voices them in its own words, and covers the delay with a lead trained on Claude's measured latency distribution, which M6 or a timing run must measure.
- **Typing.**
  - The decision to call is a function of the layer's hidden state, which hears his raw voice (R) and receives route H's biases. So **the call itself is counted under route H's per-unit bound.** It is a control token like the others: its logit gets no partner-caused bias, and the KL of its distribution is included in the chain-rule sum (F3′).
  - Claude never reads the engine's state (Principle 4).
- **Open:** where the fragment-integration and delegation training data come from (F9). Claude-written fragments from Seamless transcripts would need the transcripts on the cloud, under the same amendment.

## 9. The frame, version 3: the eleven fixes of critique-coupling-frame.md (2026-11-30)

**Conditional on both masks.** The frame holds only if the operator approves masking his face in the layer's video (Q42) **and** flattening his voice for the layer's hearing (Q42's audio counterpart).
- Without either mask, route R carries his face or voice, unbounded, into words, voice, timing, Claude's transcript and B_T. No design can bound that.
- WORLD flattening removes pitch and energy only. Rate, rhythm, voice quality and his laughter stay in R, and remain unbounded unless also masked. That is stated for his decision.

**F2″. Route H, with an accountant.**
- **Where biases act.** Route H's biases act on the control tokens at every position where they can occur: the decision, and each text position for `<|turn_eos|>` and `<|chunk_eos|>`.
- **The accountant.**
  - A worst-case accountant computes each position's KL between the biased and unbiased control-versus-text categorical. Truncation runs over text tokens only.
  - It clips the bias so that the sum over positions stays ≤ ε_u per unit and ≤ ε_T per turn.
  - ε_u and ε_T are sealed numbers, chosen by the operator. M5's B1 dose–response gives the timing range each ε allows, which is stated beside it.
- **Expected effects under the ceilings.** The expected effect of the biases on the voice-timing channels (speaking rate, pause length, turn length) is computed from the biased and unbiased distributions. It is held under those channels' per-expression ceilings (Q18), as a slope against his same channel at the ledger's lags, not as a size.
- **The sampler.** The smooth sampler for control tokens is specified against llama.cpp-omni's C++ `sample_with_hidden_and_token`, including:
  - the listen→`tts_bos` remap;
  - the forced `chunk_eos`;
  - the `turn_eos` length penalty.

  It is named as plumbing for the build session. M5 and the Full-Duplex-Bench baselines are re-run on it, because it changes the base layer.

**F2‴. Route H in the voice: through a surrogate.**
- The TTS-conditioning shift is admitted only with a **learned output-prosody surrogate**: a map from (shift, TTS state) to the change in output F0, energy and rate. It is validated offline against real second synthesis passes on the training cloud, with its error stated.
- The voice ledger applies the slope bound to the surrogate's partner-caused component, and attenuates the shift **before** synthesis.
- The TTS cache term is bounded by evaluating the surrogate over the whole turn.
- Until the surrogate is validated, route H's TTS shift is **off**.

**F4′. π reads only partner-free inputs:** the decision probability computed **without** route H's bias (the logits are available before the bias is added), plus partner-free state. π is then route P.

**F1′. The agent's own acts are re-typed.**
- The layer is driven by route H, and by route R if unmasked. So its words, timing and prosody, and the engine's face, laughs and π offsets, are **H-influenced acts**.
- They are excluded from B_T's learning targets and weights, and from route-P write inputs. **The shadow's acts are used in their place**: the engine's face and laugh shadows, and π's partner-free version. The layer has no shadow words, because a second layer pass is unaffordable.
- So B_T's own-words inputs (L_d, q̂, g_o, Λ_V(own)) lose the agent's own words as a teaching signal. That would be a regression from the build core, where Claude's words were T.
- **The alternative is the operator's:** a bounded K4 relaxation (L27). B_T may read the layer's words, because their partner-caused part is bounded by ε_T per turn.
- **This is put to him as question D3, with this cost stated.**

**F8′. Laughs.** The fixed no-overlap constraint is removed. Laugh and speech onsets are one learned joint onset policy over one vocal channel, fitted on Seamless onsets (both kinds), with no rule about which may follow which. A physical limit that the renderer cannot mix the two streams, if one exists, goes in the audit table as a rendering limit.

**F3″. Claude.**
- **Memory-snippet retrieval** is keyed on partner-free state only (K6).
- **Regulation.** In the build core, Claude's reply closes g and g_o and supplies naming (P_name), and Claude no longer writes the words. A route that reaches Claude's words through the layer must be mapped onto the frame; that mapping is an open item.
- **The residue** with Principles 4 and 10 is handed to the operator. The layer's KV cache is in effect a second latent that holds his raw input, and π, the delegate head and the TTS surrogate are new learned parts outside the core's J. Their only justification is the operator's decision (D155).

**F10. Forbidden.**
- the emotion tokens `<|emotion_start|>`/`<|emotion_end|>`;
- CosyVoice2's label and instruction path;
- any online adaptation reading anything but masked or partner-free signals.

**F11. Costs of this frame, stated for the operator.** These follow from the requirements as they stand:
1. **No face-conditioned content.** His face cannot change *what* the agent says, only (bounded) whether and when it speaks, and its tone through the surrogate. K4b allows conditioning (comforting him because he looks sad); this frame cannot do it.
2. **Turn-taking cues lost.** Pitch fall, energy and gaze are masked from the layer, and return only as a small-ε bias. Full-Duplex-Bench timing may suffer, and M5's arm V prices it.
3. **Backchannel latency.** Onset ≥ cue + U(0, 1 s) + L. To be checked against the Seamless onset distribution.
4. **Fallback F5(ii)** (dropping vision) breaks requirement 3, and needs the operator's consent.
5. **The body's drives have no trained voice in timing or tone.** No recorded input drives them, and no innate map from drives to the layer exists.
