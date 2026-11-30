# Chen, Gao, Ge, Ban, Wang, Xiong, Zeng & Zhu 2026: self-other distinction in a humanoid from proprioceptive–visual correspondence

Chen, Y., Gao, T., Ge, Y., Ban, S., Wang, Y., Xiong, H., Zeng, W. & Zhu, W. "Proprioceptive–visual correspondence enables self-other distinction in humanoid robots." arXiv:2606.13222v1 (11 Jun 2026), cs.RO.

**What I read (2026-11-30):** the full arXiv HTML main text: abstract, §1 Introduction, §2 Results (2.1–2.3), §3 Discussion, §4 Methods (4.1–4.5, including the self-model renderer and the downstream-task procedures). I did not see the supplementary tables and figures (ablations, the reconstruction baseline comparison).

## The mechanism (exact)
- **Inputs.** One fixed external RGB camera and the robot's own state S_t = [q_t (29 joints), r_t (quaternion), p_t (root translation)] ∈ ℝ³⁶. There is no identity label, no URDF and no kinematic model.
- **Stage 1: self-other distinction by contrastive multiple-instance learning.**
  - **Inputs.** Candidate masks come from class-agnostic SAM 3: two per frame, the ego plus one distractor (a human, or an identical robot). The proprioceptive input is θ_t = [q_t, yaw] ∈ ℝ³⁰.
  - **Scores.** s_k = f_stateᵀ f_image,k, with L2-normalised encoders.
  - **Inner level (attention over the bag of candidates).** α_k = softmax_k(s_k/τ_a), f_bag = Σ_k α_k f_image,k. The unknown self-mask is a latent variable.
  - **Outer level (InfoNCE across frames).** L = −(1/B) Σ_i log[exp(f_state^iᵀ f_bag^i/τ_l) / Σ_j exp(f_state^iᵀ f_bag^j/τ_l)].
  - **The key structure.** The current state matches *some* body in the current frame but *no* body in other frames. A distractor's shape varies independently of one's own proprioception, so it cannot support a stable cross-modal alignment.
  - **Settings.** τ_a = 0.003, τ_l = 0.01, B = 32, 100 epochs.
- **Stage 2: a self-model learned from one's own selections.**
  - A pose-conditioned implicit field F_φ(x′, d′, S̃_t) ↦ (visibility v, density σ), with a part-aware pose encoder.
  - It is trained only on the stage-1 pseudo-masks, through bounded NeRF-style mask rendering: M̂(ρ) = Σ_k T_k α_k v_k, L_rec = mean_ρ (M̂ − M)².
- **Use of the self-model.** It is differentiable from joint angles to 3D occupancy, so tasks become gradients over joints:
  - reaching;
  - RRT planning with occupancy collision queries;
  - **human-to-robot retargeting** (human keypoints → robot part targets → optimise the 29 DoF).

## Results (numbers in the text)
- **Data.** 25,667 real human–robot frames and 9,000 simulated two-humanoid frames.
- **Self-other accuracy >99.5% in both settings,** including two morphologically identical robots, where appearance gives no cue.
  - Zero-shot VLMs given the same scene and joint angles (LLaVA 1.6, InstructBLIP, GPT-5.5, Gemini 3.1 Pro Preview) are at or barely above chance.
  - Averaging the similarities instead of attending over them degrades markedly, most of all with a human distractor.
- **Self-model fidelity.** With the >99.5% pseudo-masks it closely matches an oracle trained on ground-truth masks. Flipping a fraction of the masks produces "ghost occupancy" at the distractor and then a collapse of the self-other boundary.
- **Downstream.**
  - Reaching: 44/50 trials (88.0%) within 100 mm, mean best distance 51.3 mm.
  - Planning through an aperture: 10/14 (71.4%), mean final distance 89.3 mm.
  - Retargeting: mean keypoint error 36.1 mm (2.7% of the 1,320 mm height) over 50 poses, with no paired human–robot data. The robot was externally supported.

## Against this project's constraints and candidates
- **The literal problem does not arise here.** This agent knows which face is its own. Its own face y is an output, and the camera sees him.
- **What transfers is the principle:** "self" is whatever co-varies with one's own internal state *within a moment and not across moments*. In the project, that is the operational definition of the echo route of K8: the part of his face that answers the agent's own acts versus the part that is his own.
  - A contrastive MIL objective of the same shape could separate those parts. The bag is the components of his signal. The positive is the same-time pairing with own outputs; the negatives are other times.
  - Such a separator is a sensor or reading component (B_F side, trained offline on Seamless), not a learning signal in life. Under K4 it may shape perception but not teach B_T.
  - This is a direction, not something the paper does.
- **"Reading the other through one's own body" in its geometric form already exists here.** Human-to-robot retargeting optimises *one's own* configuration so that one's own self-model reproduces the other's pose. It is the inverse-through-own-model step that character reading and Yoshida & Man's decoder use for affect.
  - So the geometric half of "the other read in own-body coordinates" is prior work (retargeting through a learned self-model, here kinematics-free).
  - What is not covered is the affective half: an own *internal-state* model inverted to read his state.
- **The VLM failure is relevant to K9.** Frontier VLMs cannot bind a configuration of joint angles to a visible body. This supports keeping body-level binding outside the language model entirely.
- **Dropped candidates.** Character reading's "inversion through the agent's own decoder" was judged own-decoder plus ABC. This paper adds a 2026 instance of own-model inversion, for bodies, learned without labels.

## What it offers
1. **A label-free contingency objective** (attention bag plus InfoNCE over time) for "which of these signals is caused by me". It could be used to measure, on Seamless, how much of a listener's face is contingent on the speaker's acts. That would give K8 a measured size.
2. **Developmental ordering as an engineering result.** Self-other distinction first, then the self-model trained on its output. Corrupting the first corrupts the second in a graded way: ghost occupancy at the other.
   - An affective analogue: if the agent's own-body model were trained on mis-attributed signals, it would "feel" in the other's place. That is a measurable failure mode for any own-body reading.
3. **Retargeting through one's own differentiable model** as the template for mapping his expression into the agent's own action space.

## Limits
- The bag holds exactly two candidates, from SAM masks, with a fixed camera.
- The self-model is geometric only (no dynamics or physics).
- Real-world self-other accuracy is measured with a human distractor whose appearance differs. The appearance-free test is in simulation.
- Downstream tasks are few-trial (50, 14, 50).
- Nothing is affective or social beyond identity.
