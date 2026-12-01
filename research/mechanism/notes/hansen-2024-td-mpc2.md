# Hansen, Su & Wang 2024: "TD-MPC2: Scalable, Robust World Models for Continuous Control" (read in the original, 2026-12-01)

Citation: N. Hansen, H. Su, X. Wang. "TD-MPC2: Scalable, Robust World Models for Continuous Control." ICLR 2024. arXiv:2310.16828. https://arxiv.org/abs/2310.16828. Code, 300+ checkpoints and datasets: https://www.tdmpc2.com (stated in paper).

**What I read:** arXiv PDF, text-extracted: abstract, Sec. 1-3 (world model, objective, SimNorm, planning, multitask), Sec. 4 scaling paragraph and Table 1, Appendix A (summary of changes), Appendix H (architecture listing with parameter counts) and Table 8 (hyperparameters). Per-task curves not read.

## What it is (exact)
- **Implicit, decoder-free world model.** Five components, all MLPs with LayerNorm + Mish, conditioned on a learned task embedding e (96-d, ℓ2-norm ≤ 1):
  - encoder z = h(s, e)
  - latent dynamics z′ = d(z, a, e)
  - reward R(z, a, e)
  - value Q(z, a, e), an ensemble of 5 with 1 % dropout
  - policy prior p(z, e)
- **Objective (Eq. 3)**, over a horizon of H steps with weights λ^t (λ = 0.5):
  - **joint-embedding prediction** ‖z′_t − sg(h(s′_t))‖² ("Grill et al., 2020", i.e. BYOL-style self-prediction)
  - cross-entropy reward and value prediction as discrete regression (101 bins, log-transformed)
  - no observation reconstruction
- **SimNorm:** the latent is split into L groups of V = 8 and a softmax is applied per group, giving a vector of simplices. Default **latent state dim 512 = 64 simplices of 8**. This "biases the representation towards sparsity" and was "essential to the training stability".
- **Planning:** MPPI in latent space, horizon 3, 6 iterations, 512 samples (24 from the policy prior), 64 elites, warm-started from the previous step; Q bootstraps beyond the horizon.
- **Sizes.** Default single-task model **5.39 M parameters**: encoder 168 K, dynamics 843 K, reward 631 K, policy 583 K, Q ensemble 3.16 M. Encoder dim 256, MLP dim 512.
- **Multitask scaling (Table 1)** on 80 tasks (50 Meta-World + 30 DMControl), dataset of **545 M transitions** from the replay buffers of 240 single-task agents; cost in GPU-days on one RTX 3090:

  | Params | GPU-days | Normalised score |
  |---|---|---|
  | 1 M | 3.7 | 16.0 |
  | 5 M | 4.2 | 49.5 |
  | 19 M | 5.3 | 57.1 |
  | 48 M | 12 | 68.0 |
  | 317 M | 33 | 70.6 |

## Results
- One hyperparameter set across **104 continuous-control tasks** (DMControl, Meta-World, ManiSkill2, MyoSuite), action spaces up to 39-d. TD-MPC2 outperforms SAC, DreamerV3 and TD-MPC in aggregate; SAC and DreamerV3 are "prone to numerical instabilities" on Dog.
- Task embeddings of the 80-task model cluster semantically (Door Open near Door Close).
- Naively enlarging TD-MPC (v1) does not help, whereas TD-MPC2 improves monotonically with size.

## Relevance to the internal-state design
- **What latent it offers.** A compact 512-d latent shaped only by self-prediction plus value. **SimNorm gives a structured, soft-categorical latent (64 groups of 8-way simplices)**, a middle ground between DreamerV3's one-hot categoricals and an unconstrained vector. Such a latent naturally forms regions: each simplex group is a soft partition. That fits "emotion as regions of a large latent".
- **The latent is what predicts value, not what reconstructs the world.** If the internal state should hold only what matters for the agent's own drives, this is the objective family. It also shows that this trades away anything not predictive of reward and future latent. That is a risk when the partner's face carries information the value function has not yet learned to use.
- **What it could not express.** Fully observed state, no recurrent memory (z is from the current observation only), no partner, no affect. Task embedding e is given, not inferred.
- **Laptop cost.** Trivial: 5-48 M MLPs; MPPI at 512×6×3 latent steps per action is cheap on an M1 Pro. Training on the 545 M-transition dataset at 48 M params took 12 GPU-days on a 3090, a useful yardstick for a tens-of-millions-parameter model trained on ~10⁸-10⁹ steps of Seamless frames.

## Sources
- arXiv:2310.16828 PDF: Sec. 3 (Eqs. 2-4), Sec. 4 Table 1, App. A, App. H (architecture listing), Table 8.
