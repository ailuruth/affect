# Coupling round 1: four candidates for driving MiniCPM-o 4.5 from the engine's learned state (2026-11-30)

Written after reading round 5 (index.md, "Reading round 5"), for the problem the operator fixed (problem-minicpm-coupling.md). Each candidate is stated as a precise object. Its relation to what exists is checked against the round's synthesis, and it is scored against the operator's requirements. Critique follows (§6).

## 0. The setting, as fixed by reading

**The interaction layer.**
- Qwen3-8B with 37 layers and width 4096. Each 1-s unit is `<unit>`, 64 visual tokens, 10 audio tokens, then `<|listen|>` or `<|speak|>`. A speak is followed by up to 20 text tokens and `</unit>`.
- The decision is the LM head's choice at the unit's last audio position.
- The speech generator reads `emb_text(tok) + L2norm(projector_semantic(h_last))`.
- **On the Mac:** llama.cpp-omni at 4-bit. A per-layer residual vector can be set between decodes. Positions are set per token by the caller. Reading per-chunk hidden states needs C++ plumbing (D155).

**The engine.**
- A state x_t at 30 Hz. B_F is the felt sector, which his face may move. B_T is the learning sector, which only his words, his timing, the agent's own acts and time may move (constraints.md K4).
- The engine's own face reading supplies his frame-level expression dynamics.
- The engine renders the agent's face. Every path to the agent's face and voice is capped per expression by the given safety layer: per-expression ceilings c_k and the ledger (K1, K2).

**Two time scales.**
- MiniCPM-o decides at 1 Hz. Shorter units cost content quality.
- The engine runs at 30 Hz.
- No coupling can make the layer decide faster. Sub-second placement and the face come from the engine.

**Taken forms** (a new mechanism must differ from these):
- additive directions;
- subspace overwrite;
- extra key/value tokens;
- gated cross-attention to outside tokens;
- (hyper-)LoRA mixtures;
- ControlNet copies;
- FiLM and MoMa multiplicative writes;
- zero-init gates.

**Open:**
- a state changing the attention operator itself;
- structural guarantees of sign, ceiling and non-attraction;
- a continuous state in `is_listen`.

## 1. Candidate A: felt-phase positional encoding (FPE), in which the state becomes part of where and when each token is

**Idea.**
- RoPE is a representation of the translation group (ℝ, +) on each attention head. A token's position is a point t, encoded as rotations exp(t ω_j J) in 2-d planes j, with J the 90° rotation. The attention logit then depends only on the *relative* position: q_tᵀ R(ω(t − s)) k_s.
- FPE makes a token's position a point on a path through **time × felt state**. Each token is stamped, when it is written, with the engine's state at that moment.
- Attention then depends on the *felt displacement* between the moment a query is made and the moment a key was written: how much time has passed *as felt*, and how the state has moved since.

**The object.** For each frequency plane j of the selected heads, the phase stamped on a token at clock time t is

  φ_j(t) = ω_j · τ_j(t) + β_j(x_t),  τ_j(t) = ∫₀ᵗ r_j(x_u) du,

where:
- **r_j(x) = exp(ρ_j(x)) ∈ [r_min, r_max]** is a learned, state-dependent **clock rate** per frequency band. Each band runs its own felt clock: high-frequency planes read fine timing, low-frequency planes read the slow sense of how long ago.
- **β_j(x)** is a learned, bounded phase offset, |β_j| ≤ b_max, so the state's *location* also enters.
- **Key and query rotations.** Keys are rotated by φ_j(s) when cached; queries by φ_j(t) at use. The logit for plane j is

  q_tᵀ R(φ_j(t) − φ_j(s)) k_s,  where φ_j(t) − φ_j(s) = ω_j ∫ₛᵗ r_j(x_u) du + β_j(x_t) − β_j(x_s).

**Properties, by construction.**
1. **Exact identity at neutral.** With r_j ≡ 1 and β_j ≡ 0, FPE *is* the frozen model's RoPE. No gate is needed: the frozen model is the state "neutral", not an initialisation choice.
2. **Order is preserved.** r_j > 0 makes τ_j strictly increasing, so causal order and recency rank never invert. The distortion is bounded: felt elapsed time lies in [r_min, r_max] × real elapsed time.
3. **Two routes in one object.**
   - The **rate** term changes how long a silence or a past remark *feels*. That is the variable the duplex decision reads when it decides to take the turn, or to wait.
   - The **offset** term gives the current state an effect even when it is constant. Tokens stamped at a different state (earlier in the conversation, or the session's fixed prompt and voice reference, stamped at neutral) are seen through the displacement β(x_t) − β(x_s).
4. **Per-band separation.** Each band has its own rate and offset. The state can make the fine clock run fast (alert) while the slow clock runs slow (absorbed). That is a structured, many-variable coupling, not one gain.
5. **Cost.** Per token and selected layer, one extra phase per plane: the same arithmetic as RoPE. Nothing is added to the KV cache and no tokens are added. On llama.cpp it is a rope kernel taking per-token, per-band angles instead of integer positions: a small C++ change.
6. **Streams.** The user's audio tokens, the agent's own text, and video tokens can be stamped with **separate** clocks: his time and my time. Their r_j and β_j heads are separate, since the engine's state about him and about itself differ.

**Relation to existing forms.**
- RoPE, NTK/YaRN per-band scaling and position interpolation all reparametrise positions **statically**, for context length. CoPE derives positions from content gates. TEM-t keys memory by path-integrated position. Time-aware RoPE handles irregular timestamps.
- None drives positions from an outside state with its own dynamics, and none uses this to change a model's behaviour.
- Under reading A this is a recombination, of YaRN's per-band scaling with CoPE/TEM-t's path-integrated position. Under reading B it is a mechanism aimed at a measured bottleneck: duplex timing set only by data and sampling (PersonaPlex; Moshi's temperature table), with no external control. Its novelty claim is a measured gain on Full-Duplex-Bench timing over steering, FiLM and LoRA-mixture baselines, at matched parameters.

**What it cannot do alone.**
- **Expression form:** whether a speak is a backchannel or a laugh, and the tone. These follow only indirectly, through attention.
- **Hard ceilings per expression channel.** FPE bounds its *distortion*, not its effect on any one behaviour.
- So FPE needs a channel-level component for expression (candidate C) and the given safety layer at the output.

## 2. Candidate B: two-clock hazard factorisation, making the 1-s decision and the 30-Hz placement one process

**Problem.** MiniCPM-o says *whether* to speak in the coming second. The face and fine timing need *when* within it. If these are separate systems, they disagree.

**The object.** Treat each behaviour k (take the turn, backchannel, laugh onset) as a point process with intensity λ_k(t) over the unit [u, u + 1). Factorise it as

  λ_k(t) = Λ_k(u) · π_k(t − u | x_[u,t], h_u),  ∫₀¹ π_k = 1,

where:
- Λ_k(u) = −log(1 − P_k(u)), with P_k(u) the layer's own probability of behaviour k in unit u. For take-turn this is the `<|speak|>` probability. For backchannel and laugh, P_k comes from the first emitted text token's class under wt0-lists.md's fixed lexicon.
- **π_k** is a within-unit timing density, read by a small causal network from the engine's state over the unit and from the layer's hidden state h_u at the decision position.

The unit-level probability is the layer's alone. The engine decides *when* within the unit, not *whether*, so the two never contradict each other.

**Training.** π_k is fitted on Seamless onsets, by VAD and words, with the layer's P_k given. That is the maximum likelihood of the onset's position within its unit. It is a population imitation prior (K4b ii), with no labels.

**The face.** The same π_k(t) drives the face's anticipatory display (the readiness preview kept from candidate 4, constraints.md). So the face moves toward a backchannel or turn exactly when the voice will come.

**Relation to existing work.**
- VAP predicts future voice activity densely.
- Here the dense density is *conditioned on* a coarse decision made by a different model. That is the decomposition P(when) = P(whether) · P(when | whether), with whether owned by the duplex layer.

It is a **component** (the operator's "not a few hand-picked variables" is not its claim). It is needed by every candidate.

## 3. Candidate C: signed, ceiling-bounded gain on the model's own expressive tendencies (expression channels)

**Idea.**
- Rather than adding a direction (taken), the state scales the model's **own** current tendency along each expressive channel.
- Each channel k (tone dimensions in the speech generator's input; the listen/speak and backchannel/laugh logits) has a learned pair (U_k, V_k): a rank-r read direction set V_k and a write set U_k, with ‖U_k V_kᵀ‖₂ ≤ 1.
- The write at the speech generator's input (and at the decision position) is

  h ← h + Σ_k s_k(x, ctx, rel) · U_k V_kᵀ h,  s_k = c_k · tanh(⟨a_k(x), b_k(ctx, rel)⟩).

**Guarantees, by construction.**
- **Sign-flippable:** s_k changes sign with the state.
- **Ceiling:** |s_k| ≤ c_k, the innate per-expression ceiling.
- **No single quantity:** each channel's gain is a bilinear function of state and context/relationship, and no shared scalar multiplies all of them.
- **Never a copy attractor:** the user's expression enters only through x (B_F). s_k depends on his channel only through the state, and the ledger (K1) bounds toward-copy slope at the output.
- **Scaling, not overwriting:** the write is proportional to the model's own projection V_kᵀh, so where the model has no tendency, the state adds none.

**Relation to existing forms.**
- As an operator, h ← (I + Σ s_k U_k V_kᵀ) h is a state-dependent, low-rank, multiplicative write. That is a soft mixture of LoRA experts on activations and MoMa-like, so it is **taken** as a form.
- What is not taken is the structure: per-channel signed ceilings tied to the engine's expression ceilings, and context-and-relationship bilinear gains.

**It is a component**, the Q18 face of the coupling. It is not claimed as the new mechanism.

## 4. Candidate D: one latent space for self and other, so the state is trained as the latent of listening behaviour

**Problem: how is any coupling trained?** The coupling maps the *engine's* state to behaviour. Recorded people have no engine state. Running the engine on a recorded listener's inputs gives a state explained entirely by those inputs. A coupling trained on it learns E[behaviour | inputs] and ignores every component of the state the inputs do not drive (body, need, slow mood).

**The object.** A sequential latent-variable model over recorded listeners:
- **Prior (the engine's felt dynamics):** p_ψ(x_t | x_{t−1}, inputs_t, own acts_{t−1}). Its form is the engine's B_F update. Its inputs are his words, his timing and his face as evidence.
- **Posterior (reading a person through the same state space):** q_φ(x_t | x_{t−1}, inputs_t, the person's own behaviour in a window around t).
- **Decoder:** the frozen layer plus the coupling (A + B + C), predicting the person's behaviour: listen/speak per unit, onsets within units, words, prosody numbers, and her face channels for the engine's renderer.
- **Loss:** the ELBO, with a KL from posterior to prior per step.

The latent is free to carry whatever explains behaviour beyond inputs: her slow state, her readiness. And the prior learns how that evolves.

**What this gives the brief.**
- **Emotion as structure in a learned state.** Nothing is labelled. The state's geometry is whatever explains how listeners behave.
- **One state drives face, voice, timing and (through text) Claude.** The decoder heads read one x.
- **Reading the other through its own body.** At runtime, the posterior q_φ applied to the user's own behaviour (his face via the engine's reader, his timing, his words) is a reading of *him* in the agent's own state coordinates (Q20). It is knowing only: it never writes the agent's learning sector, and never scores a choice (K4, K4b).
- **Learning by living.** In use, only the prior's B_T part may adapt, from his words, his timing, the agent's acts and time.

**Relation to existing work.**
- VRNN/SRNN and world models (Dreamer's RSSM) are the latent-dynamics form.
- Using **one** latent for generating one's own behaviour and inferring another's is in the simulation-theory tradition and in recent "self–other" models (index.md: Tsubamoto & Horii).

**It is the training design**, not the coupling operator.

## 5. The two visual routes, and Q42

**The engine's face reader** gives his frame-level expression dynamics. They enter **only as evidence into B_F**, through the prior's input or through the posterior when reading him. From there they reach the agent's face and voice only through the state, under the ceilings and the ledger.

**MiniCPM-o's video** gives scene content.
- **Recommendation for Q42: mask faces in MiniCPM-o's video.**
- **The reason.** If the layer sees his face, his expression reaches the layer's decisions and tone directly, through a route that is neither the state nor bounded by the ledger. A direct copy route like that is what the Q18 rule and K1–K2 exist to prevent. The engine's reader already supplies his face, in the bounded way.
- **The cost.** Scene questions about faces ("do I look tired?") lose the layer's own view. The engine's reading, through the state and Claude, is the route for those.
- This is the operator's decision. It is stated as the design's recommendation.

## 6. Scoring against the operator's requirements (author's view; to be critiqued)

| Requirement | A (FPE) | B (two-clock) | C (channel gain) | D (shared latent) |
|---|---|---|---|---|
| New, depth on the level of attention | candidate: changes the attention operator's geometry by a state with its own dynamics | no (component) | no (form taken) | no (training design) |
| Not a scalar, not one linear injection, not a few hand-picked variables | yes: per-band rates and offsets per layer, learned from the state | – | yes | – |
| No labels or classifiers | yes | yes (fixed lexicon only for P_k) | yes | yes |
| Q18 | via C and the given safety layer | – | yes, by construction | – |
| Evidence, never reward | yes | yes | yes | yes: his behaviour is a posterior input, never a target of the agent's learning |
| No rules | yes | yes | yes | yes |
| Two visual routes | – | – | – | §5 |
| Trainable on one 80 GB GPU | likely: few parameters, backprop through the frozen 8B in bf16 with activation checkpointing; QLoRA 24 GB for the LoRA variant | yes | yes | needs the partner's audio and video to drive the layer during training (see §7) |
| ≤ 12 GB, real time on the M1 Pro | negligible added compute; the layer itself is the risk (developers: M1 cannot run real-time duplex) | negligible | negligible | the posterior is small |
| Published benchmarks | Full-Duplex-Bench v1/v1.5, FD-Bench, Duplex-MPE: timing; held-out Seamless for expression and state | same | same | same |

**The proposal to critique:** a coupling of **A + B + C, trained by D**, with faces masked in the layer's video. The novelty claim rests on A. B, C and D are components needed to meet the requirements.

## 7. Questions this raises for the operator (not assumed)

1. **Training data.** Training through MiniCPM-o needs the recorded partners' **audio**, for its Whisper encoder, and video frames, for its scene route, on the operator's cloud. The Mac's rules (D70, A13) reduce audio to numbers on the Mac. Principle 7 (reworded, D155) lets the operator upload public data himself. So: may Seamless audio and video be used on the training cloud for this?
2. **Q42:** mask faces in the layer's video (§5)?
3. **Feasibility:** the developers' statement that M1-class Macs cannot run real-time duplex. If the measurement confirms it, the coupling design stands, but the layer needs other hardware or the fallback.
