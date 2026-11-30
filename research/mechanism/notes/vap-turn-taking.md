# Turn-taking and backchannel timing from continuous predictors, and what conditions them

Papers covered:
- Voice Activity Projection (Ekstedt & Skantze, Interspeech 2022, arXiv:2205.09812);
- real-time VAP (Inoue et al., IWSDS 2024, arXiv:2401.04868);
- VAP backchannel fine-tuning (Inoue et al. 2025, arXiv:2410.15929);
- Prompt-Guided Turn-Taking Prediction (Inoue et al., SIGDIAL 2025, arXiv:2506.21191);
- multi-party backchannel with FiLM listener conditioning (Hafsati & Loughzali 2026, arXiv:2610.01488);
- duplex decisions read off a frozen LLM: Freeze-Omni (Wang et al. 2024, arXiv:2411.00774) and DuplexMamba (arXiv:2502.11123).

What I read (2026-11-30), all as arXiv PDFs converted to text:
- **In full:** VAP 2022 (all sections and Table 1); Prompt-Guided VAP (all sections and limitations); Hafsati & Loughzali (sections 1–5.5).
- **Model, CPU timing and conclusion sections:** real-time VAP; Yeah-Un-Oh (data, model, RTF and F1 statements; not its full tables).
- **Duplex-design (state prediction) section and latency summary only:** Freeze-Omni.
- **State-token section only:** DuplexMamba.
- **Abstract and two grep passes only:** MM-VAP for robot mediation (arXiv:2609.28317).

## Mechanisms (exact)

**VAP (2022).**
- **Input at each frame t:**
  - CPC speech features h_speech,t ∈ ℝ²⁵⁶ at 100 Hz, from a pretrained CPC on the mixed-to-mono waveform of both speakers;
  - the current voice-activity bits v^f_t ∈ {0,1}²;
  - a **continuous history vector** v^h_t ∈ ℝ⁵ ∈ [0,1]: speaker A's activity ratio over B in the windows {−∞:60, 60:30, 30:10, 10:5, 5:0} seconds before t.
- The VA and history features are linearly projected to h_va,t and h_his,t ∈ ℝ²⁵⁶ and **added**: h_t = h_speech,t + h_va,t + h_his,t.
- **Predictor:** causal decoder-only transformer, hidden size 256, 4 layers, 4 heads, dropout 0.1.
- **VAP head:** a 2-second future window, 4 bins per speaker of 200/400/600/800 ms. The Discrete model gives a softmax over all 2⁸ = 256 joint states, trained with cross-entropy.
- **Zero-shot events** come from summing state probabilities over class subsets:
  - SHIFT/HOLD in mutual silence;
  - SHIFT prediction 500 ms before a turn ends;
  - backchannel prediction 500 ms before a backchannel: the active speaker holds the last bin and the other speaker is briefly active earlier;
  - SHORT/LONG at the onset of speech.

**Real-time VAP (2024) and Yeah-Un-Oh (2025).**
- The later architecture is used: a stereo frozen CPC encoder per channel → a 1-layer self-attention transformer per channel → a 3-layer cross-attention transformer between channels → VAP (256-way) and VAD heads.
- Read-outs: p_now(s), a softmax over the speakers' summed bins at 0–600 ms; p_future(s), the same at 600–2000 ms.
- **Yeah-Un-Oh** adds a third linear "BC" head: frame-wise prediction of backchannel timing, plus type (continuer or assessment), within 500 ms. It is trained in two stages: VAP pre-training on about 35 h, then multi-task fine-tuning.

**Prompt-Guided VAP (2025): conditioning turn timing on an external vector.**
- Each participant's text prompt goes through a frozen sentence embedder (1792-d), then a linear map to 256-d.
- That vector is **concatenated with every frame's features at two points**, each followed by a linear projection:
  - after the CPC encoder (input to the channel-wise transformer);
  - after the channel-wise self-attention (input to the cross-attention transformer).
- An auxiliary head reconstructs the prompt embedding from that participant's cross-attention output.
- Loss: L = L_vap + L_vad + L_prompt, where L_prompt is the MSE between the input and reconstructed embeddings.
- Prompts are synthetic. GPT-4.1 sees the voice-activity timing for each 20-s training segment, writes an "impression" of each speaker's turn-taking style by chain of thought, then writes a prompt meant to reproduce it.
- So the conditioning vector is constant per participant per 20-s segment.

**Hafsati & Loughzali (2026): FiLM listener-style conditioning of a VAP-BC trunk.**
- Trunk: frozen CPC (shared across channels, 256-d at 20 Hz) → channel transformer (656K parameters) → 3-layer cross-attention (2.89M) → h ∈ ℝ^{400×256} per 20-s segment.
- **Conditioning:** h′_t = (1 + γ(z)) ⊙ h_t + β(z), applied just before the heads.
  - z ∈ ℝ⁶⁴ is an "amortized listener style vector". The section I read does not spell out how z is computed.
  - γ and β are zero-initialised, so the model starts as the unconditioned one.
  - In the "floor-holder" variant, a frame-level embedding of the current floor-holder is concatenated to z.
- **Heads:** backchannel onset and turn onset within H = 1 s. Class-weighted BCE (positive weight about 69), computed only on frames where the listener is silent.
- Also tested:
  - rank-8 residual adapters with zero-initialised up-projections on a frozen trunk;
  - a listener-identity adversary (DANN);
  - an oracle lexical stream (32-d).

**Freeze-Omni (2024): a duplex decision read from a frozen LLM.**
- Speech is fed to a frozen text LLM chunk by chunk.
- "An additional classification layer will be added after the last layer of the LLM to predict different states", using the hidden state at the *last frame of each chunk*.
- Three states:
  - 0 = keep listening;
  - 1 = end of user speech, so interrupt and generate;
  - 2 = end of speech, no need to respond.
- It is trained by multi-task cross-entropy together with the LLM-side loss, with the LLM kept frozen.
- An acoustic VAD gates when chunks are sent.
- The speech decoder also *reads* the LLM's hidden states, through a trainable NAR prefix decoder whose key/value cache conditions the NAR/AR speech decoders.

**DuplexMamba.** Discrete state tokens (<response>, <incomplete>, <ignore>) are emitted after an end-of-speech marker on 2–3-s time slices, by a Mamba LM. The LM is frozen in one of its training stages.

## Streaming, cost, what is trained

- **VAP 2022.** Trained on Switchboard: 2,000 train and 205 validation dialogues per fold, 11 folds, 10-s chunks with 2-s overlap. AdamW, learning rate 3.63e−4.
- **Real-time VAP on a CPU (Xeon Gold 6128).** Restricting the transformer context to about 1 s gives about 12–15 ms per frame, a real-time factor of about 0.6–0.7, with no loss in shift/hold balanced accuracy. Below about 0.3 s accuracy degrades. The CPC GRU still sees up to 20 s.
- **Yeah-Un-Oh on an i7-11700 CPU.** RTF "consistently below 1.0". About 5 s of transformer context is best for backchannels; assessments degrade with 1 s.
- **Prompt-Guided VAP.** Trains the whole VAP trunk plus the prompt projections, with the CPC encoder frozen. Data: about 953.5 h of Japanese dialogue.
- **Hafsati & Loughzali.** 8.0M parameters (8.3M with conditioning), of which 3.6M (4.0M) are trainable. The CPC encoder is frozen.
- **Freeze-Omni.** The LLM is frozen throughout. Only the encoder, adapter, prompt embedding, decoders and state head train. Data: 110k h ASR, 60k text Q&A turns synthesised to speech, 8 GPUs. Reported non-statistical latency is about 1–2 encoder chunks (160–320 ms).

## Results

- **VAP 2022, weighted F1, 11-fold average.**

  | Model | Shift/hold | Short/long | Shift-pred | BC-pred |
  |---|---|---|---|---|
  | Discrete | .899 | .786 | .733 | .723 |
  | Independent | .897 | .786 | .718 | .685 |
  | Independent-40 | .896 | .778 | .712 | .661 |
  | Majority class | .843 | .565 | .333 | .333 |

  - The joint-state objective helps the predictive tasks (p < 0.025), most of all backchannel prediction.
- **Prompt-Guided VAP.**
  - VAP loss 2.431 → 2.346; shift/hold balanced accuracy 77.17% → 79.80%.
  - Qualitatively, swapping the "respond immediately / take the lead" and "slow, deliberate" prompts between user and system changes how many system turns are predicted, and how early, for the *same audio* (Figs. 2–3). No timing distribution or human evaluation is reported.
- **Yeah-Un-Oh.** Multi-task learning with pre-training is best. Frame-wise F1 exceeds 30 on the imbalanced, continuous test set.
- **Hafsati & Loughzali.**
  - The dyadic BC head used zero-shot on meetings is at chance: AUROC 0.499.
  - A linear probe on the frozen CPC features reaches 0.704; retraining the trunk gives 0.742, or 0.751 with conditioning.
  - **FiLM listener conditioning:** +0.016 AUROC for listeners seen in training (95% CI +0.005 to +0.025); +0.005 for unseen listeners (CI −0.001 to +0.011).
  - Adapters, the adversary and oracle lexical input each move unseen-listener AUROC by at most ±0.008, within the seed spread.
  - Eight minutes of per-listener adaptation lifts unseen-listener AUPRC only from 0.030 to 0.033, saturating at about 2 minutes.
  - Backchannel rate varies about twice as much across individuals as turn-onset rate. Turn-onset prediction transfers to unseen listeners; backchannel prediction does not.
- **Freeze-Omni.** Spoken-QA accuracy matches the frozen LLM's text ability. I did not read the state-prediction accuracy tables.

## Failure modes and limits

- **Static conditioning.** In the only VAP model whose timing is steered by an outside vector (Prompt-Guided VAP), the vector is static per segment, synthetic, LLM-written text, and the paper itself flags limited generalisability.
- **The only continuous internal-state signal in VAP is a hand-defined feature.** It is VAP 2022's 5-d activity-ratio history, which is a summary of past behaviour added to the input, not a learned latent state.
- **Person-level conditioning of backchannels does not transfer to new people.** FiLM listener conditioning helps only known listeners, and identity is entangled with backchannel-relevant cues: "stronger [identity] removal hurts prediction".
- **Freeze-Omni's turn decision is a read-only linear head** on the frozen LLM's last hidden state at chunk boundaries. Nothing outside the LLM's own input enters it.
- **Decision rate.** In Freeze-Omni and DuplexMamba, duplex decisions are discrete states per chunk or slice (2–3 s in DuplexMamba), not continuous per-frame hazards.
- **What I did not find:** a paper where a *time-varying, learned internal state of the agent* (affect, arousal or the like) continuously modulates VAP or a full-duplex LLM's listen/speak decisions.
  - The nearest are Prompt-Guided VAP (static text vector, concatenated) and Hafsati & Loughzali (static listener vector, FiLM).
  - Hafsati & Loughzali's related-work section lists prior conditioning by listener ID (Ortega et al.), conversation-pattern features (Park et al.) and age/gender/relationship (Fukunaga et al.). All are static, and I did not read them.
- **For this project.**
  - (a) The VAP 256-state joint projection is a published, cheap (real-time-factor < 1 on a CPU) per-frame timing *read-out* whose hazards a state could modulate. Prompt-Guided VAP shows the timing output does respond to a conditioning vector.
  - (b) Hafsati & Loughzali warn that backchannel timing is strongly person-specific. Whatever state drives the agent's backchannels must not be expected to transfer a *partner* model across people. This bears on M3.
  - (c) MiniCPM-o's `is_listen` is, like Freeze-Omni's head, a read-out of the backbone. Coupling a state into it means either writing into the backbone, or adding a separate state-conditioned decision head on the backbone's hidden states.

## Sources

- Ekstedt, Skantze. Voice Activity Projection: Self-supervised Learning of Turn-taking Events. Interspeech 2022. https://arxiv.org/abs/2205.09812 (v1 PDF read)
- Inoue, Jiang, Ekstedt, Kawahara, Skantze. Real-time and Continuous Turn-taking Prediction Using Voice Activity Projection. IWSDS 2024. https://arxiv.org/abs/2401.04868 (PDF read)
- Inoue, Lala, Skantze, Kawahara. Yeah, Un, Oh: Continuous and Real-time Backchannel Prediction with Fine-tuning of Voice Activity Projection. https://arxiv.org/abs/2410.15929 (v2 PDF, parts read)
- Inoue, Elmers, Fu, Pang, Lala, Ochi, Kawahara. Prompt-Guided Turn-Taking Prediction. SIGDIAL 2025. https://arxiv.org/abs/2506.21191 (v2 PDF read)
- Hafsati, Loughzali. Multi-Party Backchannel Prediction: a Diagnosis, a Benchmark, and a Ceiling. https://arxiv.org/abs/2610.01488 (v1 PDF read)
- Wang et al. Freeze-Omni: A Smart and Low Latency Speech-to-speech Dialogue Model with Frozen LLM. https://arxiv.org/abs/2411.00774 (PDF, duplex and latency sections read)
- Lu, Xu, Wang, Zhou, Zhao, Zhu, Zhao, Yang. DuplexMamba: Enhancing Real-time Speech Conversations with Duplex and Streaming Capabilities. https://arxiv.org/abs/2502.11123 (PDF, state-token section scanned)
- Cano, Pérez, Merino. Multimodal Voice Activity Projection for Social Robot Mediation. https://arxiv.org/abs/2609.28317 (abstract only; it frames MM-VAP as a perception layer and does not condition on the agent's state, as far as the abstract says)
