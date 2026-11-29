# Zakka et al. 2021: XIRL, cross-embodiment inverse reinforcement learning

Zakka, K., Zeng, A., Florence, P., Tompson, J., Bohg, J. & Dwibedi, D. "XIRL: Cross-embodiment Inverse Reinforcement Learning." CoRL 2021. arXiv:2106.03911v3 (13 Dec 2021). https://arxiv.org/abs/2106.03911

**What I read (2026-11-29):** the main text in full (§1–6) as extracted PDF text, with Table 1 and figure captions. Not read: Appendices A–D (extended related work, benchmark details, X-REAL, baselines). Success-rate values exist only as curves in Figures 3–5, which I could not read numerically; only qualitative ordering is reported below.

## The exact object

**Data.** D = ∪_i D_i: videos of agent i performing the *same task* T, **observations only (no actions)**, and with no embodiment labels needed.

**Encoder.** φ, a ResNet-18 producing a 32-dim embedding, trained with the TCC loss across demonstration videos of different embodiments (`dwibedi-2019-temporal-cycle-consistency.md`):
- soft nearest neighbour Ṽ_ij^t = Σ_k α_k V_j^k;
- cycle back with β;
- L^t_ij = (μ^t_ij − t)².

**Reward.** g = mean embedding of the last frames of all demonstrations; r(s) = −(1/κ) ‖φ(s) − g‖², with κ = the mean first-frame distance to g. The policy is SAC on the learned reward only.

## Key results with numbers

- **X-MAGICAL.** A 2-D sweeping task: push 3 debris into a zone. Four embodiments (short, medium and long stick, and gripper), 1000 demos each. Demo lengths in frames: 48.0 ± 28.5 (long stick), 59.9 ± 27.9, 81.7 ± 35.0, and 110.8 ± 39.8 (gripper).
- **The embodiments differ in strategy**, not only in shape. State-visitation maps (Fig. 2) differ markedly: the long stick sweeps all at once, while the others push one item at a time.
- **Cross-embodiment (Fig. 4):** with one agent held out and the encoder trained on the other three, XIRL "generalizes to new agents significantly better" than TCN, LIFS (contrastive + autoencoder invariance) and goal classifiers. Exact success rates are figure-only.
- **Real human → simulated Sawyer (State Pusher, Fig. 5):** XIRL trained on real human videos alone, "without using any form of human labeling of paired frames", is more sample-efficient than sparse reward and RLV, which needs labelled paired frames.
- **The learned reward correlates with the true reward** on successful and failed demonstrations (Figs. 6–7).

## What it offers the engine

1. **Cross-embodiment correspondence through a shared world, not shared bodies.** The embedding aligns *task progress*: how far the debris has got. The bodies are aligned only insofar as they change the shared world in the same order. For the engine this is the "shared situation" route to breaking correspondence ambiguity: what anchors partner-to-self is a common external process both are reacting to or acting on (a shared event, a joke landing, a story's turning point), not their muscles.
2. **A reward that needs no reference trajectory or time alignment.** Distance to a goal embedding. The engine analogue: "how close is this exchange to repair or settledness", read from either party.
3. **Little data at transfer.** The policy needs only the frozen reward; no new pairs.

## What it cannot do

- **Correspondence of task progress, not of states.** It deliberately throws away body correspondence ("embodiment-invariant") and keeps only progress toward the goal. Reading a face through one's own body needs the opposite: body-to-body state correspondence, including the parts that do not serve a shared goal.
- **It needs the same task, monotone progress and many demonstrations** (1000 per agent). Conversation has no fixed goal frame and no monotone progress.
- **Identifiability rests on the shared external state.** The debris and zone are in every agent's observation. Remove them, as when two faces are seen without a common scene, and TCC has nothing body-independent to align.

## Relation to repo notes

- `social-appraisal-synthesis.md` and `manstead-fischer-2001-social-appraisal.md`: appraising a shared event together is the human analogue of XIRL's shared debris. Correspondence of *reactions to the same event* is the shared-situation anchor.
- `ray-heyes-2011-wealth-of-the-stimulus.md`: "synchronous action to a common stimulus" (55% of spoon-feeding sequences with both mouths opening) is listed as an imitogenic source. XIRL is an engineering instance of that source.

## Verdict

**Background.** It shows what makes cross-embodiment alignment work without pairs in practice: a shared, observed world process. For the engine, shared situations are the second symmetry-breaker after contingency. Body-to-body reading itself is outside its scope.
