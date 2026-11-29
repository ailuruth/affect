# Dwibedi, Aytar, Tompson, Sermanet & Zisserman 2019: Temporal Cycle-Consistency learning (TCC)

Dwibedi, D., Aytar, Y., Tompson, J., Sermanet, P. & Zisserman, A. "Temporal Cycle-Consistency Learning." CVPR 2019. arXiv:1904.07846v1 (16 Apr 2019). https://arxiv.org/abs/1904.07846

**What I read (2026-11-29):** the arXiv v1 PDF in full as extracted text: §1–7, Tables 1–6, and figure captions. Not read: the supplementary material.

## The exact object

**Encoder.** u_i = φ(s_i; θ), a per-frame 128-dim embedding; k context frames are stacked with 3-D convolutions.

**Cycle consistency.** For sequences U (length N) and V (length M), frame u_i is cycle-consistent if NN_U(NN_V(u_i)) = u_i.

**Differentiable version** ("cycle-back regression", eq. 1–4):
- the soft nearest neighbour ṽ = Σ_j α_j v_j, with α = softmax(−‖u_i − v_j‖²);
- β_k = softmax_k(−‖ṽ − u_k‖²), μ = Σ β_k k and σ² = Σ β_k (k − μ)²;
- the loss L_cbr = |i − μ|²/σ² + λ log σ.

**No frame correspondences, labels or synchronisation are needed.** Only pairs of videos *of the same action* are required.

## Key results with numbers

- **Loss ablation (Table 3, Pouring):**

  | loss | phase classification | phase progression | Kendall τ |
  |---|---|---|---|
  | MSE | 86.16 | 0.6532 | 0.6093 |
  | cycle-back classification | 88.06 | 0.6636 | 0.6707 |
  | cycle-back regression | 91.82 | 0.8030 | 0.8516 |

- **From scratch (Table 6, Pouring):** TCC progress 0.7750 and τ 0.7504, against TCN 0.6141 / 0.6647 and supervised learning 0.5529 / 0.5282.
- **Fine-tuned (Table 5):** TCC + TCN gives the best τ, 0.8779 on Pouring. TCC alone and TCN alone are comparable on Penn Action.
- **Few-shot:** "With only one labeled video, TCC achieves similar performance to supervised learning models trained with about 50 videos."
- **Dataset sizes:** Pouring 70 training / 14 validation videos; Penn Action 40–134 training videos per class.

## What it offers the engine

1. **Correspondence from the *order* of events, without pairs.** If two sequences pass through corresponding states in the same order, cycle consistency recovers the correspondence. That is a weak dynamical invariant (monotone progression) used as the sole supervision. The engine analogue: two episodes of the *same kind of exchange* (a greeting, a joke landing, a repair after a misunderstanding) passing through the same phases in the same order, one from the partner and one from the agent's own history.
2. **Few labels after self-supervision.** One labelled video is worth ~50. If the engine names a few episodes (Claude naming an expression, the acquired-equivalence route), the cycle-consistent embedding spreads that naming.
3. **Cycle consistency is the discrete cousin of E1 bijectivity** in `roufosse-2019-unsupervised-functional-maps.md` (C12 C21 = I).

## What it cannot do

- **It needs aligned *processes*.** Every pair must be the same action with a common ordered structure. The authors exclude actions without unambiguous key events (strumming, jumping rope), and Kendall τ "assumes there are no repetitive frames". Periodic or repetitive motion breaks it.
  - Facial dynamics in conversation are repetitive, interleaved and not scripted: a smile recurs, a nod repeats.
  - Nearest-neighbour cycles are then ambiguous by construction: the time-shift symmetry of periodic dynamics again (`brunton-2022-modern-koopman-theory.md`, Thm 4.1).
- **Cycle consistency is satisfied by any bijection consistent within the embedding.** The paper relies on the shared encoder φ and ImageNet features to make "corresponding" mean semantically similar. With two different bodies there is no shared appearance to lean on.
- **No dynamics model, no state.** It is an embedding of frames, not an operator. Nothing transfers *how* a state evolves.

## Relation to repo notes

- `zakka-2021-xirl.md`: applies TCC across embodiments.
- `sermanet-2018-time-contrastive-networks.md`: TCN, its baseline and complement (TCC + TCN is best).
- `wcc-windowed-cross-correlation.md` and `kauttonen-2023-dyadic-facial-rqa.md`: dyadic-alignment measures that also align time series of two people without labels, but assume shared coordinates (the same AU on both sides). TCC drops the shared-coordinate assumption and replaces it with shared ordering.

## Verdict

**Background.** Cycle consistency over ordered processes gives correspondence without pairs only when both sides run the same scripted process. Conversation rarely does. The useful piece for the engine is the few-label amplification once an embedding exists.
