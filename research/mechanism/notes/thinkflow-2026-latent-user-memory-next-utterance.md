# ThinkFlow 2026: latent user-state memory refined after deployment by predicting the user's next utterance

"ThinkFlow: Self-Evolving Probabilistic Latent Memory for Lifelong Conversational Agents." arXiv:2609.17010v1 (15 Sep 2026), cs.CL. The author list in the arXiv metadata was not recorded in my extraction. Funding is NSFC 62576120 and Peng Cheng Laboratory (PCL). I cite it by title.

**What I read (2026-11-30):** the full arXiv HTML main text: abstract, §1–5, Limitations, Tables 1–4, Appendix C (implementation), Appendix D's text, and Algorithm 1 up to Phase 2. I did not read Appendices A, B, E and F (datasets, baselines, more scaling) beyond their mention.

## The mechanism (exact)
- **State.** The latent memory M_t (written S_t) has K = 10 slots × D (the LM width). It is built from the LM's own hidden states E_t ∈ ℝ^{L×D} for the current turn.
- **PLMS (compression).**
  - Learnable slot queries S cross-attend to E_t: C_t = softmax(S E_tᵀ/√D) E_t × 1/√c, with compression rate c = L/K.
  - Linear heads give μ_t and log σ_t². Sampling Ŝ_new = μ + σ ⊙ ε, with a KL term to N(0, I).
- **GLC (gated write).**
  - g_t = σ(W₂ ReLU(W₁[Ŝ_new ‖ S_old])) ∈ (0, 1)^{K×D}.
  - S_t = g_t ⊙ GRU(Ŝ_new, S_old) + (1 − g_t) ⊙ S_{t−1}.
- **CAHA (readout).** A hypernetwork conditioned on the current user query x_t builds a rank-8 W_adapt. S_aligned = S_t + S_t W_adapt is **prepended as soft prompts** to the LM, which carries LoRA rank 8 on q/k/v/o.
- **Phase 1 (first session): teacher-guided alignment.** A text-history teacher (the same base LM) gives P_T(y | H_<t, x_t). The student sees only the query and the memory. L = KL(P_T ‖ P_S) + α L_KL.
- **Phase 2 (from session 2 on): self-supervised evolution.**
  - **L = CE(x_{t+1} | S_{t+1}, a_t) + β L_Conf + α L_KL.** Predict the user's next utterance from the memory and the agent's own last reply.
  - L_Conf is a minimum-entropy prior. α = β = 0.1, learning rate 2 × 10⁻⁵.
  - Algorithm 1 outputs an "optimized student LLM", so Phase 2 updates the LoRA and the memory modules, not only the slots.

## Results (as reported)
- **Turn generation** (Qwen3-8B, Table 1; best on every dataset).
  - CC: BLEU-4 2.18, ROUGE-L 17.83, BERTScore 47.77, **Mauve 77.20**. The best baseline Mauve is 58.19 (THEANINE); long context gives 21.43.
  - GapChat: Mauve 65.26 against ≤ 49.96.
- **PersonaMem accuracy** (Qwen3-8B; Table 2).
  - Average 44.43 (32K), 40.91 (128K) and 41.94 (1M), against the best comparable method's 39.03, 37.05 and 38.86.
  - "Track evolution": 70.50 against 64.75 at 32K.
- **Ablation (CC, Qwen3-8B).** Mauve 77.20 for the full model:
  - w/o Phase 2: 69.02 (BLEU-4 2.04);
  - w/o Phase 1: 67.87;
  - w/o the gate: 64.98;
  - w/o PLMS: 66.48.
  - **The contribution of the self-supervised next-utterance phase is modest on n-gram metrics** (BLEU-4 2.18 → 2.04).
- **Scaling and efficiency.** Accuracy rises with K from 1 to 10. On CC it uses 2,857 tokens and 12.1 s, against about 8× longer for explicit-memory baselines.
- **Qualitative.** A t-SNE plot separates "shared facts" (tight) from "track evolution" (spread). One case study.

## Against this project's constraints and candidates
- **K9: not usable with Claude as built.** It needs the LM's hidden states, soft prompts and LoRA, i.e. a white-box LM being trained.
- **The learning signal is the point for this project.**
  - The per-user memory is refined by **predicting his next words from one's own memory and one's own last reply**. That is a T-only, self-supervised, after-deployment objective.
  - It is exactly the class of signal K4 permits for B_T: his words as recorded consequence of own act a_t, no face. And it is the "influence" structure Mon-Williams et al. 2025 found necessary, since the prediction is conditioned on one's own act.
  - So the claim "a person-specific latent state learned in life from next-utterance prediction given own act" is **prior work** (ThinkFlow, for text agents), and must be cited by any candidate whose B_T learns that way.
  - What ThinkFlow does not have:
    - a body or a felt sector;
    - any face channel;
    - a frozen black-box LM;
    - any claim about affect emerging. Its "emotional states" slot is a name in the motivation, not a measured structure.
- **K13.** The "skills" are motivated as facts, emotions and preferences, but nothing labels them in training. Only the case study names them post hoc.
- **K10.** Benchmarks are MSC, CC, GapChat and PersonaMem: synthetic or crowd-written multi-session text, in some cases LLM-generated. This does not measure learning from one real person over a few hours.

## What it offers
1. **A concrete form for B_T's in-life learning rule:** CE(his next utterance | B_T, own last act). The prediction head must be external, because Claude gives no logits.
   - For the project that means a small text model or encoder predicting embeddings of his next words. The gated GRU write and the KL keep the state well-conditioned.
   - Risk, from its own ablation: the in-life phase adds little on top of offline alignment.
2. **A "teacher with the full history, student with the state" distillation** as an offline way to make a compact state carry what the full context carries. In the project, the teacher could be Claude reading the full transcript (black-box, distilled through its drafts) and the student B_T. This is a direction, not tested here.
3. **Evidence that compact latent per-user state can beat explicit text memory** on long-horizon personalization benchmarks, though with white-box injection.

## Limits
- No human evaluation. Automatic metrics (BLEU, ROUGE, BERTScore, Mauve) and a benchmark accuracy only.
- The Phase-2 gain is small.
- The gate is said to be "forced closed" by a high loss, but the mechanism for that is only the learned gate's input.
- Benchmarks are not real dyads.
- The limitations section is mostly aspirational.
