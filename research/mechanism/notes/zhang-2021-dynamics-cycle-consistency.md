# Zhang, Xiao, Efros, Pinto & Wang 2021: Cross-domain correspondence for control with dynamics cycle-consistency

Zhang, Q., Xiao, T., Efros, A. A., Pinto, L. & Wang, X. "Learning Cross-Domain Correspondence for Control with Dynamics Cycle-Consistency." ICLR 2021 (oral). arXiv:2012.09811v1 (17 Dec 2020). https://arxiv.org/abs/2012.09811

**What I read (2026-11-29):** the arXiv v1 PDF in full as extracted text: §1–6, Tables 1–5, and Appendix A.4 (action initialisation) and B.1 (architectures). Not read: the rest of Appendices A–C.

Found by an arXiv search for unpaired cross-embodiment correspondence under task item 6.

## The exact object

**Domains.** Trajectories τ_X = (x_t, a_t, x_{t+1}) and τ_Y = (y_t, u_t, y_{t+1}), **unpaired and collected by random actions**.

**Maps to learn:**
- observation map G: X → Y;
- action map H: X × A → U and its inverse P: Y × U → A.

**Dynamics cycle-consistency (eq. 3):** min_{G,H} E ‖G(x_{t+1}) − T_Y(G(x_t), H(x_t, a_t))‖₁. T_Y is replaced by a forward model F trained on Y data (eq. 4) and then **frozen**; otherwise "G and F can learn to map everything to zero", the trivial solution.
- This is a conjugacy-with-inputs condition: G ∘ F_X(x, a) = F_Y(G(x), H(x, a)).

**Full loss (eq. 5).** λ0 L_dyn_cyc + λ1 [adversarial(H, D_U) + adversarial(P, D_A) + domain cycle ‖P(y, H(x, a)) − a‖] + λ2 adversarial(G, D_Y).
- The adversarial terms push G(x) onto the distribution of y.
- Training alternates (G with H fixed, then H with G fixed), because joint training finds "short-cut" solutions.

**Initialisation (App. A.4).** The action map starts at the **identity** for same-morphology agents. For a different morphology, it starts at the identity on shared joints and copies nearby joints for new ones.

## Key results with numbers

- **Data:** 50k unpaired random trajectories per domain; MLP or ResNet-18 networks.
- **Cross-physics (Table 1, transferred RL return):** HalfCheetah 3997 ± 438, against 3651 ± 665 direct transfer, 3763 ± 752 domain randomisation, and an oracle trained in X of 6769 ± 185. The gains over the baselines are modest.
- **Cross-modality, image → state (Table 2):**

  | task | L1 error, ours | random | CycleGAN | RL return, ours (Y→X) | oracle X |
  |---|---|---|---|---|---|
  | HalfCheetah | 0.57 | 2.18 | 2.07 | 1504 ± 256 | 3689 ± 247 |
  | FingerSpin | 0.23 | 1.61 | 1.92 | | |
  | FetchReach | 0.05 | 0.87 | 0.94 | | |

- **Cross-morphology (Table 4):** 3-leg → 2-leg cheetah 2471 ± 382, against CycleGAN −43 ± 52 and identity initialisation −37 ± 60 (oracle 6270 ± 123). 4-limb → 3-limb swimmer 204 ± 56 (oracle 366 ± 26).
- **Real robot (xArm, Table 5):** 11k real (image, action, next image) triplets matched to the simulator with no paired data. End-effector L1 error 0.025 (random motion) and 0.033 (smooth), against CycleGAN 0.18 / 0.21 and random 0.30 / 0.18.
- **Ablations:** error falls with more data (Fig. 3a). Discriminators help "by a large margin", because adversarial matching "can largely reduce the search space".

## What it offers the engine

1. **The nonlinear, input-driven, state-space version of the hypothesis, demonstrated on real hardware.** Freeze a forward model of the agent's own body (learned from self-babbling). Learn G: partner observation → own state so that partner transitions, mapped into self coordinates, obey the self's dynamics. This is "perceive the other in the coordinates of its own body and its own dynamics", with no pairs, as in the xArm result.
2. **Dynamics beat appearance.** CycleGAN, which matches distributions without dynamics, is near random everywhere. The dynamics cycle is what finds the correspondence. This mirrors FMNet's Fig. 4 lesson (`litany-2017-deep-functional-maps.md`) and DSA's (`ostrow-2023-dynamical-similarity-analysis.md`).
3. **Inputs break symmetries.** Because the condition holds for every action, a correspondence must also respect how each body responds to its inputs. Shared or translated inputs constrain more than autonomous dynamics do [own reading]. In a dyad, the agent's own actions are inputs to the partner, which makes contingency the natural input-side constraint.

## What it cannot do

- **Hidden anchors make it work.** The action map starts at the identity, sharing joint semantics across domains, and the adversarial terms assume both domains visit comparable state distributions. Without them, training collapses or short-cuts. A human and the agent have neither a shared action space nor matched state distributions: they express different repertoires. XIRL's Fig. 2 shows how different the visitation distributions of different bodies are (`zakka-2021-xirl.md`).
- **It needs the actions of the partner domain.** τ_X includes a_t. A human partner's "actions" (muscle commands) are unobserved, so the action map H has no input on the partner side. Only the autonomous, action-free variant would apply, and that one is exposed to all the symmetry problems of `bollt-2018-matching-dynamical-systems-koopman.md`.
- **Not little data.** 50k trajectories in simulation and 11k real triplets.
- **No identifiability analysis.** Ambiguity is handled by the adversarial term and the initialisation, not characterised.

## Relation to repo notes

- `forssell-ljung-1999-closed-loop-identification.md`: learning the partner's dynamics while the agent's actions drive them is closed-loop identification, with the same bias issues.
- `bahrick-watson-1985-proprioceptive-visual-contingency.md` and `rochat-morgan-1995-spatial-self-perception.md`: infants find the visual–proprioceptive correspondence of their *own* body from contingency. That is the cross-modality case here: own image → own state, where the action map is trivially the identity, which is the easiest case in this paper.

## Verdict

**Adopt as the strongest working instance** of learning a body-to-body correspondence from each system's own dynamics without pairs. Note that its success rests on two anchors the engine lacks: a shared action space and comparable state distributions. For the engine, the honest analogue of those anchors is contingency, the agent's own actions as inputs to the partner.
