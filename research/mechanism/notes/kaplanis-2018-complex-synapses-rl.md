# Kaplanis, Shanahan & Clopath 2018: "Continual Reinforcement Learning with Complex Synapses" (read in the original, 2026-12-01)

C. Kaplanis, M. Shanahan, C. Clopath. "Continual Reinforcement Learning with Complex Synapses." *Proceedings of the 35th ICML*, PMLR 80, 2018. arXiv:1802.07239v2 (19 Jun 2018). https://arxiv.org/abs/1802.07239. Read: the main text in full via pdftotext (Sections 1–5). Supplementary Tables S1–S2 and Figures S1–S5 were not read, only their mentions in the main text.

## What it is / claims (exact)

- Claim: "by equipping tabular and deep reinforcement learning agents with a synaptic model that incorporates this biological complexity (Benna & Fusi, 2016), catastrophic forgetting can be mitigated at multiple timescales ... it can also be used to overcome within-task forgetting by reducing the need for an experience replay database."
- **Benna–Fusi as used (Eqs. 1–3):**
  - w(t) = Σ_{t′<t} Δw(t′) r(t − t′);
  - C_k du_k/dt = g_{k−1,k}(u_{k−1} − u_k) + g_{k,k+1}(u_{k+1} − u_k);
  - for k = 1: C_1 du_1/dt = dw_ext/dt + g_{1,2}(u_2 − u_1);
  - for k = N, "a leak term ... by setting u_{N+1} to 0";
  - "The synaptic weight itself w is just read off from the value of u_1, while the other variables are hidden and have the effect of regularising the value of the weight by the history of its modifications."
  - Best approximation to the power law: "C_k = 2^{k−1} and g_{k,k+1} ∝ 2^{−k−2}." The ODEs are integrated by Euler.
- Key property (exact): "this is achieved even though the process of synaptic consolidation has no prior knowledge of the timing of changes in the data distribution."
- Shortest and longest timescales: "g_{1,2}/C_1 and g_{N,N+1}/C_N".
- **Eligibility-modulated consolidation (exact):** "at every time step, the flow from Q_k(s,a) to Q_{k+1}(s,a) for all variables in the chain was scaled by a multiple of the eligibility trace e_t(s,a) ... it only makes sense to consolidate parameters that are actually being used and modified".

## Results and conditions

- **Tabular Q(λ), 10×10 grid**, reward corner switched every 10,000 episodes. Settings: g_{1,2} = 1e-5 ("roughly to the minimum number of Q-learning updates per epoch"), 3 variables per chain, Δt = 1 per update. After the first switch, both Benna–Fusi agents relearn much faster than the control. Hidden value maps V² and V³ keep the old reward location, and flow back from deep variables restores it.
- **Deep RL, alternating Cart-Pole and Catcher**, 40 epochs of 20,000 episodes:
  - Network: 400/200 ReLU DQN with soft Q-learning and task-specific gains and biases.
  - Replay database of 2000, cleared at every epoch.
  - Benna–Fusi: 30 variables per parameter, g_{1,2} = 0.001625. The ODEs are advanced with one Euler step of Δt = 64 per replay batch, so the effective flow is 64 × 0.001625 ≈ 0.1. "if it were larger than 1 this would lead to instability or unwanted oscillations or negative u-values".
  - Cost "O(mN)"; runtime "only 1.5–2 times longer than the control".
  - Hidden variables are initialised with variance decreasing with depth. Deep-to-shallow flow is enabled gradually: "flow from u_{k+1} to u_k was only enabled after 2^k/g_{1,2} gradient updates".
  - Result: control agents often could not relearn Cart-Pole after Catcher ("severe case of catastrophic forgetting"); the Benna–Fusi agent "relearned the task quickly in all epochs". The same held for epoch lengths from 2,500 to 160k and with 3 tasks (supplementary).
- **Online, no replay (within-task forgetting):** network 100/50, g_{1,2} = 0.01. In Cart-Pole, no control learning rate gave a stable good policy; the Benna–Fusi agent "learned to perform the task to perfection in most cases". In Catcher, all agents learned and the control was slightly faster.
- Limits: 3 runs per condition; simple tasks; task-specific gains and biases (task identity given to those).

## Relevance to the internal-state design

- **The most direct precedent for the online/nightly split on a laptop.** Every parameter of the online learner can carry a Benna–Fusi chain at O(m) memory and compute per parameter. The fast u_1 is updated online. The deep u_k are advanced by large Euler steps, which can be done at night: one Euler step with Δt equal to the day's update count, subject to the stability bound Δt·g_{1,2}/C_1 < 1, or several smaller steps.
- **No task boundaries needed.** This is essential when living with one person, where "tasks" (moods, topics, life phases) are never labelled. EWC needs a switch point; this does not.
- **Online learning without a replay buffer.** The Cart-Pole result shows the chain alone can stabilise online learning on a correlated stream. That reduces how much raw interaction must be stored, which matters for privacy.
- **Gate consolidation by use.** The eligibility-scaled flow is a design hook. Consolidation flow for a parameter can be scaled by its recent use (eligibility) or, for affect, by salience, without changing what is learned online. Theory caveat: this makes the chain coefficients state-dependent, so the linear-system stability argument in benna-fusi-2016-synaptic-consolidation.md must be redone (it holds if the scale factor is bounded and nonnegative, since that only rescales the dissipative couplings; our reading).
- **Convergence statement available:** none in the paper. For proofs, the chain is a linear, constant-coefficient, dissipative system driven by the gradient stream. "Learning by living" then converges in distribution to a stationary regime (Benna–Fusi), not to a point. Point convergence of the *visible* weights to a fixed optimum is not claimed and not expected.

## Sources
- arXiv:1802.07239v2 PDF via pdftotext, 2026-12-01.
