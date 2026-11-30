# Chen, Wang, Li, Nie, Yang, Hao, Zhang & Wang 2026: EvolvingAvatar — a dyadic 3D head generator that learns during each conversation by test-time training

Chen, J., Wang, F., Li, K., Nie, Y., Yang, X., Hao, Y., Zhang, L. & Wang, M. "EvolvingAvatar: Interactive 3D Head Generation That Adapts as Conversations Unfold." arXiv:2609.35616v1 (28 Sep 2026), cs.CV.

**What I read (2026-11-30):** the arXiv HTML, as extracted text: abstract, §1–7 (introduction, related work, preliminaries, method, InterHead-Bench, results, conclusion and limitations), Appendix E (implementation, fast weights, streaming algorithm) and the split definitions in Appendix F. I read the table captions and the result paragraphs. I did not check the per-cell numbers in the large Tables 2–5 and the appendix tables C/D beyond the figures quoted in the text. Appendices A, B, G and H were only scanned.

## The setting
- **Task.** Generate the avatar's FLAME head motion: 100 expression coefficients, 3 neck and 3 jaw rotations. Inputs are the user's raw face video, the user's audio and the avatar's own audio, all causal: x_t ~ p_θ(· | O_≤t).
- **Data.** Train/ID/OOD come from **Seamless Interaction** dual-view recordings, the same corpus this project uses. OOD holds out both participants and interactions. OOD-Hard is RealTalk (single-view). In total 455.95 h and 4,365 source participant IDs.

## The mechanism (equations as in the paper)
- **Frozen region-structured codec.** u_g = [u^e, u^n, u^j, u^c] per 200-ms interval g, 16 dims in all: expression 8, neck 2, jaw 2, shared coordination 4. It is a VAE trained under a rate constraint Σκ/ΣG ≤ ρ (ρ = 69.3 nats per interval) and then frozen. Its posterior mean is the generator's target.
- **Test-time training layer (TTT; Zhang et al. 2025).** Slow weights θ are learned offline. Fast weights W are the adaptive state:
  - W_g^ℓ = W_{g−1}^ℓ − η_g^ℓ ∇_W L_ctx(W_{g−1}^ℓ), with L_ctx = MSE(f_W(K_g^ℓ), V_g^ℓ).
  - K, V and Q are learned projections of the fused audiovisual context H_g^ℓ (user video tokens cross-attending to dyadic audio).
  - This "dyadic context prediction" (DCP) predicts values from keys **within the observed context**. It needs no motion label.
- **Readout of what was learned.** D_g^ℓ = r_{W_g}(Q_g) − r_{W_0}(Q_g), the adapted minus the initial output. It is added to the context: C_g^ℓ = H_g^ℓ + γ_g ⊙ D_g^ℓ. The gate γ_g comes from predicted speaking/listening probabilities.
  - The activity gate enters neither the fast-weight update nor the context passed on.
- **Learned update rate.** η_{g,a}^ℓ = sigmoid(α^ℓ + w_{η,a}^ℓᵀ · mean_r H_g^ℓ[r]). It starts at 0.1, is bounded by 1, and is context-dependent per head.
- **Size of the state.** Eight 64→128→64 MLPs per block; the deltas hold **1,060,864 FP32 scalars per conversation**.
- **Two lifetimes.** The main fast weights persist across the intervals of one conversation and **reset between conversations**. A transient jaw TTT branch updates from zero each interval and is discarded.
- **Training.** Meta-learning through the inner updates. A clip is split into a context prefix A (DCP updates only) and a supervised suffix B (flow-matching motion losses); motion gradients pass through the DCP updates. Prefix A is empty with probability 0.2.

## Results (numbers from the text)
- **Online learning ablation, same checkpoint (ID).** Full TTT lowers expression P-FD (the user–avatar joint-statistics Fréchet distance):
  - by 20.4% against No write (no updates);
  - by 4.2% against Freeze-1 (update only once);
  - by 8.6% against No carry (fast state cleared after each group).
  - Neck P-FD instead **rises** 8.9% against No write, because DCP does not constrain each region's statistics.
- **Improvement within a conversation.** Over five equal-duration intervals, expression P-FD falls by 2.7% (OOD) and 7.1% (OOD-Hard) from the first interval to the last. All four baselines worsen on OOD. The abstract's "up to 11.1%" is the best-case reduction of a mismatch statistic from the first interval.
- **Against baselines.** EvolvingAvatar has the lowest expression and neck FD in both speaking and listening on every split. DualTalk keeps lower MSE and LVE/MHD (point error against the one recorded response).
- **Human study.** 10 raters, 60 trials. Overall-realism preference over UniLS is 58% (ID), 66% (OOD) and 72% (OOD-Hard); the UniLS intervals include 50%. On OOD-Hard, preference is 86–90% against the other baselines.
- **Raw video.** RGB context helps on OOD-Hard but worsens expression statistics on ID/OOD (Appendix D), so visual context gives only selective benefits.

## Against this project's constraints and candidates
- **Prior work for "learns from living with the person".**
  - This is the first dyadic face generator I have read whose parameters change during the interaction. The change comes from a self-supervised objective, is retained across the conversation, and is demonstrated on Seamless.
  - Any candidate claiming "the face model becomes specific to this person within a session by online learning" must cite it. It already does that within one conversation, with ablations showing the carried state matters.
  - It does **not** persist across conversations: weights reset. Nothing here is about a relationship over days.
- **K4 violation, as built.**
  - The inner objective L_ctx is a prediction loss over a context that contains the user's face video. So the fast weights are written by H_F. In this project's terms that is a learning target that is a function of his face, which Principle 6 forbids.
  - A K4-compatible variant would have to restrict DCP's keys and values to T-typed and own-act streams: his words and times, own audio and face. The paper gives no evidence on whether that variant still helps. Its own Appendix D finding that video is only selectively useful suggests the audio part carries much of the gain.
- **Not an emotion mechanism.** There is no internal state other than the fast weights. Nothing affective emerges or is measured, and the gains are in motion statistics only.
- **Dropped candidates.**
  - It is closest to the dyadic-map-memory idea of "binding what happened with him to a memory read out later". But the memory is associative key→value regression in weight space (a TTT layer, i.e. fast-weight linear attention), not a position-keyed map.
  - It is covered by K16's "state-controlled plasticity" family only loosely: the update rate is context-gated, not state-gated.

## What it offers
1. **A concrete, trained-at-scale form for "learning from one person from little data".** Meta-learn offline, across thousands of Seamless dyads, the slow weights and the initial fast weights, so that a cheap self-supervised inner loop on one conversation improves behaviour. The outer loop uses all the offline data; the inner loop needs only the live stream. This is the cleanest available answer to K10, where offline data is large but living data is tiny.
2. **The readout D = r_W(Q) − r_{W0}(Q)** isolates "what this conversation taught" from the context itself. That is a natural object for a *learning sector* B_T: its size and direction could be measured, and could be bounded (K2) separately from the context.
3. **Two lifetimes** (persistent vs transient) show that the two time-scales can be separated architecturally, with a matched ablation.

## Limits
- Offline evaluation only: "recorded conversations do not capture how users respond to generated motion" (authors).
- Gains are a few percent in distribution statistics. The point-error metrics favour a baseline.
- The neck worsens with TTT.
- The human study is small (10 raters).
- Persistence ends with the conversation.
- The fast state is 10⁶ scalars, uninterpretable, and written by his face.
