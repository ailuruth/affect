# Sermanet et al. 2018: Time-Contrastive Networks (TCN)

Sermanet, P., Lynch, C., Chebotar, Y., Hsu, J., Jang, E., Schaal, S. & Levine, S. "Time-Contrastive Networks: Self-Supervised Learning from Video." ICRA 2018. arXiv:1704.06888v3 (20 Mar 2018). https://arxiv.org/abs/1704.06888

**What I read (2026-11-29):** the arXiv v3 PDF as extracted text: §I–V, Tables I–III, Appendix A (future work) and Appendix D.1 (pose-imitation data). Skimmed: Appendix B (PILQR) and the remaining appendix figures.

## The exact object

**Embedding** f(x) ∈ ℝ^d, with d = 32, on an ImageNet-initialised Inception network plus a spatial softmax.

**Multi-view triplet loss:** ‖f(x_i^a) − f(x_i^p)‖² + α < ‖f(x_i^a) − f(x_i^n)‖².
- The anchor and positive are **simultaneous frames from two viewpoints**.
- The negative is a **temporal neighbour from the same sequence**, "often visually similar but functionally different".
- Margin 0.2. Single-view variant: positive within 0.2 s, negatives outside a margin of twice the positive range.

**Imitation uses:**
- an RL reward R = −α‖w_t − v_t‖² − β√(γ + ‖w_t − v_t‖²) between the robot's and the demonstration's embeddings, frame-by-frame in time;
- **self-regression**: a joints decoder trained on the robot's own images → its own joints, then applied to human images through the shared embedding.

## Key results with numbers

- **Pouring attribute discovery** (133 training sequences, ~11 min). Alignment error: multi-view TCN 18.0–18.8%, against 22.8% shuffle-and-learn, 25.8% single-view TCN, 29.8% ImageNet and 28.1% random. Five-attribute classification error 19.6–22.2%, against 51.9% ImageNet. Multi-view trains with "15x less training time" than single-view.
- **Real robot pouring.** The TCN is trained on ~1 h of multi-view pouring-related video (human ~20 + 20 min, robot ~20 min). The policy is learned from **one** human video and succeeds within 10 PILQR iterations. "Providing some clips featuring robot arms was important."
- **Pose imitation without correspondences (Table III, robot joint distance error %):**

  | supervision | error |
  |---|---|
  | random | 42.4 |
  | self-regression alone | 38.8 |
  | human labels | 33.4 |
  | TC + self | 32.1 |
  | TC + human | 29.7 |
  | all | 29.5 |

  The self-supervised TC + self beats human supervision.
- **Where the label-free human data came from (App. D.1):** "approximately 30 human pairs (about 2 hours) where humans imitate a robot but the joint labels are not recorded", plus 3 h of random robot motion. The human-supervision set (40 min) consists of humans imitating the robot *with* joint labels recorded.

## What it offers the engine

1. **The "mirror" step is exactly the engine's self-model route.** Learn own image → own state by self-regression, then apply it to the partner through an embedding shared across bodies. This is "akin to looking at itself in the mirror", and it maps the agent's self-observation onto the Ray & Heyes mirror source.
2. **Cheap data beats expensive labels.** Hours of unlabelled video plus self-regression beat 40 min of labelled pairs.
3. **Temporal contrast separates function from appearance.** Neighbours in time look alike but differ in state, which forces the embedding to encode state change. This is a weak, local form of using dynamics.

## What it cannot do

- **The correspondence is not unpaired in the sense the engine needs.**
  - Multi-view positives are *exact simultaneous pairs*, just of the same body from two cameras.
  - The cross-body alignment rests on a shared encoder and, crucially, on human data in which **humans imitate the robot**. The training distribution of human poses is the robot's pose distribution, re-enacted.
  - So the "implicit correspondence" is learned from being imitated, the ASL source, without recording which frames pair. It is not learned from each body's own dynamics.
- **No operator, no identifiability statement.** Nothing guarantees the shared embedding maps a human pose to the *dynamically* corresponding robot state, as opposed to a visually similar one. The authors "hypothesize that manifolds of different but functionally similar objects naturally align".
- **One TCN per task.** Multi-task embeddings are left to future work.
- **Not a face, not affect.** Body pose and object manipulation, with a robot camera view.

## Relation to repo notes

- `ray-heyes-2011-wealth-of-the-stimulus.md` and `heyes-2016-homo-imitans-seven-reasons.md`: TCN's best label-free human data is literally "being imitated" (humans imitating the robot). This is engineering evidence for ASL's claim that being imitated is the richest source. The engine cannot rely on an adult operator re-enacting its poses for hours (Ray & Heyes note on sparse being-imitated data).
- `gold-scassellati-2009-robot-self-recognition.md` and `stoytchev-2011-self-detection-temporal-contingency.md`: self-regression presupposes the robot already knows which image is itself. Those notes cover how that is found from contingency.
- `bardes-2024-v-jepa.md` and `vandenoord-2018-contrastive-predictive-coding.md`: later self-supervised video objectives in the same family.

## Verdict

**Background; useful as a negative lesson.** Its cross-embodiment success depended on humans imitating the robot. The correspondence was learned from contingent being-imitated data without explicit pairing, not from intrinsic dynamics. Adopt the self-regression (mirror) step. Do not count it as evidence that unpaired dynamics suffice.
