# Mon-Williams, Taylor-Davies, Mieczkowski, Vélez, Bramley, Wang, Griffiths & Lucas 2025: partner modelling emerges in recurrent agents, but only when the agent can influence the partner

Mon-Williams, R., Taylor-Davies, M., Mieczkowski, E., Vélez, N., Bramley, N. R., Wang, Y., Griffiths, T. L. & Lucas, C. G. "Partner Modelling Emerges in Recurrent Agents (But Only When It Matters)." arXiv:2505.17323v2 (28 Oct 2025), cs.AI.

**What I read (2026-11-30):** the full arXiv HTML text: abstract, §1–6, Appendix A (CoinGame replication) and Appendix B (training, partner generation, architecture, evaluation). Figures through captions and text; the paper reports most results as plots. The supplementary videos were not viewed.

## The setup
- **Two-agent cooperative POMDP (ad hoc teamwork).**
  - Ego agent: a GRU, h_t = GRU(o_t, h_{t−1}), with hidden size 128, a CNN encoder and actor/critic MLP heads. It is trained by PPO on the shared reward only: max_π E_{z*~p(z*)} E_τ[Σ γ^t r_t].
  - There is **no auxiliary loss and no partner module**.
  - Partner: a fixed policy with latent traits z* drawn per episode.
- **Overcooked-AI.** Reward is soup throughput. Partners differ in per-subtask cooldowns v = [v1, v2]:
  - training cooldowns from {1, 2, 3, 4, 7, 9};
  - test pairs disjoint, from {0, 2, 3, 8, 10}.
  - The ego has an **extra action that sets which subtask the partner works on**: the "influence" channel.
- **Three experiments.**
  1. Does allocation pressure drive partner modelling?
  2. Online adaptation when the partner is switched mid-episode (training: 50% switch, at 30–70% of 600 steps; test: switch at t = 300 to the mirrored profile).
  3. **"Blind" agents**: egocentric observations only (own cell, orientation, what it holds), no view of the partner. Partners are a self-play onion agent with injected action noise from 5% to 95%.
- **Baselines.** A feedforward MLP (no memory); a single-partner RNN; a **non-influential RNN** (diverse partners but no allocation action).
- **Training scale.** 1–1.5 × 10⁷ timesteps, 256 parallel environments, decayed reward shaping for the first 5 M steps.

## Results with numbers (as given)
- **Unseen partners.** The multi-partner RNN beats the MLP and the single-partner RNN on 4 of 5 layouts (the MLP wins fivebyfive_v1). It also has a higher correlation between a partner's faster task and the share of time the partner spends on it.
- **Probes.** Linear probes on hidden states averaged over (0, t], tested on held-out partners, are at chance at t = 0 and rise with interaction. They rise most for the multi-partner RNN.
  - The **non-influential RNN encodes less partner information than even the single-partner RNN.** Diversity without influence does not produce a partner model.
- **Online adaptation.** Throughput drops at the switch and recovers. The allocated subtask flips after t = 300. In UMAP the hidden states move from the cluster of the pre-switch profile to that of the post-switch profile. All of this happens without any weight change: memory-based adaptation.
- **Blind agents** (5 layouts × 6 novel partners × 10 seeds): **9.43** soups per episode, against 5.8 for the single-partner RNN and 1.08 for the MLP. The partner's competence is inferred from the agent's own egocentric experience and reward alone.
- **CoinGame replication** (Appendix A). Same ordering. **16 of 32** hidden units have |corr| ≥ 0.5 with the partner's skill profile.

## Against this project's constraints and candidates
- **What it establishes, as prior work.** A structured, linearly decodable partner representation can *emerge* in a generic recurrent state, from task pressure alone, with no partner module and no label. It supports fast within-episode inference about a new partner.
  - Any candidate that claims "a model of him emerges in the state without being designed in" must cite this, together with meta-RL (RL², which the authors mention) as the mechanism class.
- **The blind result bears directly on K4 (the learning sector never sees his face).**
  - The ego never observes the partner, yet its memory comes to encode the partner's competence, from the consequences of shared acts on its own observations and reward.
  - This is the strongest evidence I have read that a B_T fed only by own acts, their outcomes and time can still become partner-specific. It is a gridworld with a reward that depends on the partner, though.
  - The project's analogue of "consequence" is his words (T) after own acts. Whether that channel carries enough per-person information is exactly what K10 (R² 0.0017 for words → face) puts in doubt.
- **The influence condition is a design constraint, not a detail.**
  - The partner model emerges only when the agent's acts change what the partner does.
  - In the project, the agent influences him only through its words, voice, face and timing. So whatever B_T should learn about him must be learnable through *the effect of the agent's own acts on his words*.
  - This is the do()-style credit K4 already allows: his words enter only as recorded disturbances. The paper gives an empirical reason to expect that this is also where person-specificity comes from.
- **Data.** 10⁷ steps of offline meta-training across a partner population. Then zero weight updates per new partner; adaptation lives in h_t. That is the K10 split: big offline data, small living data. But the "partners" here vary along 1–2 known dimensions, not along a person's whole manner.
- **No affect.** Nothing here is emotional. The partner model is a model of competence.
- **Dropped candidates.** None claimed emergence of the partner model by task pressure. Character reading claimed reading *by construction* (invariants), and this paper is the generic alternative to it.

## What it offers
1. **An emergence condition.** Partner-specific structure in a shared recurrent state appears when (a) training spans diverse partners, (b) the agent has memory, and (c) the agent's actions change the partner's behaviour.
   - Condition (c) suggests that the offline training for the project's B_T should be done on Seamless with the agent's acts able to change the partner. That means training in the interactive (closed-loop) setting, or with counterfactual replay, not as passive prediction.
2. **The blind-agent design is a template for a K4-clean test.** Remove every F-typed input from the learning sector, then probe it for person identity or partner traits on held-out Seamless pairs. That is a measurable internal-state test of "person-specific without the face".
3. **A probe protocol:** linear decodability of partner traits from h averaged over (0, t] as a function of t, on held-out partners.

## Limits
- One environment family (Overcooked, plus a small CoinGame replication), with low-dimensional, known partner traits.
- "Influence" is direct control of the partner's subtask.
- Results are mostly plots, with few exact numbers or effect sizes.
- No comparison with explicit partner-modelling methods.
- Partner change is a single abrupt switch.
- No carry-over across episodes. The authors only *propose* transplanting hidden states between episodes with the same partner.
