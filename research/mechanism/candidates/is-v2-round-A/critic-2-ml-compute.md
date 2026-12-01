# IS-v2 round A, critic 2: machine learning, data and compute

Critic 2, written 2026-12-01. I designed nothing in this round and did not read the other critics' files.

**My lens.** Will each design's training actually learn what it claims, from the data Seamless really provides? Are its losses well-posed? Is its state's capacity real or only on paper? Are its cost and M1 Pro runtime estimates plausible? What would the trained model most likely end up representing? I score all four criteria (C1–C4) for every candidate, and I go deepest on C1 and C4.

**What I checked the designs against:**
- research/seamless-interaction.md and research/seamless-interaction-limitations.md;
- notes/meta-2025-seamless-interaction.md;
- notes/gpu-cost-and-mac-inference-2026.md;
- notes/chen-2026-evolvingavatar-ttt-dyadic-head.md;
- notes/pang-2020-latent-space-ebm-prior.md;
- notes/mac-m3-measured-dyad-facts.md (D129);
- notes/sinha-2025-self-conditioning.md.

---

## 0. Data facts that bind every candidate

These come from the notes, not from the designs. Several designs contradict them.

1. **Face features are released for only part of the corpus.**
   - `has_imitator_movement` = 1 only for vendor V00 (42,932 of 129,370 files). V02 has the v4 FAUValue (checked 37/40), and its Imitator code is not verified. V01 and V03 have no released face features.
   - From the note's file counts and mean durations, V00 is about 1,500 dyad-hours. V02 is about 750 h, of FAU only. **So released face features cover about 37–55 % of the 4,065 h, not all of it.**
   - How each design handles this:
     - **A1** is correct: it runs its own reader (FaceLandmarker) on all the video.
     - **A2** is correct: it masks the face channel where features are missing.
     - **A3** (§7.1, "all 64,739 interactions") and **A4** (§7.1, "applied corpus-wide") are wrong. Each must either extract faces from the video, which is about 27 TB, or train on about half the hours with face masked.
2. **Nothing in Seamless is longitudinal.**
   - There are no timestamps, no session order and no interaction order within a session.
   - V00 naturalistic pairs never repeat. The only repeat pairs are 195 V00 **improvised actor pairs** (V02 has 7).
   - So every "relationship" or "across sessions" signal that meta-training uses comes from actors performing prompted scenes, in a random order, with unknown gaps. Attachment, person banks and relationship codes get **no ecologically valid training signal at all**. Living alone supplies them.
3. **The self and the other are observed identically.**
   - Each Seamless person has a camera and a microphone. The "self" view of B and the "other" view of B are the same feature arrays.
   - There is no efference copy and no interoception. There is no asymmetry between seeing oneself from inside and from outside, except what a design adds.
   - So any self/other mechanism trained on Seamless learns **role**, not **perspective**. The difference has to come from emulators, from added degradation, or from living.
4. **The affect range is narrow, and face coupling is weak.**
   - The data are prompted lab conversations, mostly between strangers.
   - Cross-person face coupling at the minute scale reaches |ρ| ≥ 0.2 only in the smile group (D129). Most cross-person structure runs through words and turns.
5. **About 10 % of interactions have timestamp errors, and participant IDs are sometimes duplicated or split.** Per-person baselines and person codes inherit that noise.
6. **Every "felt need" on Seamless is simulated.** In every candidate, the bond intake on Seamless is a fixed projection of the partner's face and voice onto an innate template (the satiety display or affiliative synergies), filtered by innate kinetics with leaks of days, over clips of minutes. Two things follow for all four:
   - (a) What Seamless can teach about needs is essentially **"predict the partner's template-projected affiliation over the next seconds to minutes"**. Leak, satiety geometry and attachment are innate or lived.
   - (b) The "valence-like slow direction" that each design predicts will emerge (Maheswaranathan's line attractor) is **partly built in**. Valence is defined as the rate of drive reduction, and the drive is a leaky integral of a template-projected partner smile. Finding such a line in the state would not show emergence unless it survives removing the need channels from the inputs and targets. No design proposes that control.
7. **The live loop differs from training.** Live, the "self" stream is the agent's own generated output. In training it was always a human. So every candidate runs an hours-long autoregressive self-conditioning loop that it never trained on (notes/sinha-2025-self-conditioning.md describes the failure mode in LLMs). The designs avoid *training* on their own outputs, but none says how it detects or corrects drift of the self stream at run time over a 3-hour conversation.
8. **A reality check on fast weights.** EvolvingAvatar, the closest published system, ran test-time training on 456 h of Seamless. It gained 2.7–7 % in within-conversation distribution statistics, and its neck statistics got 8.9 % worse. Fast weights with about 10⁶ parameters per conversation therefore buy **personalisation of a few percent**, not a rich new representation. The designs' month-scale claims rest on mechanisms with no published dyadic evidence.

---

## 1. A1: Dyadic Mirror World Model (DMWM)

### What will actually learn

- **The bulk will train.** The backbone is 9 Gated DeltaProduct layers plus 3 sliding-window attention layers, with tied roles and multi-horizon likelihood on both bodies. It will train with flash-linear-attention kernels, and it will become a good dyadic predictor.
- **Its data plan is the most honest of the four.** It runs the agent's own reader on all the video, so training and live inputs share one coordinate system, and it keeps the Imitator code as a target only.

### Where the losses are ill-posed

1. **The slow state s is a side branch, and it is likely to collapse.**
   - s ∈ ℝ^1024 is variational, with a KL term (β_IB). It is FiLMed into layers 7–12 of a core that already carries 30 s of exact attention plus fast-weight memory spanning minutes.
   - A decoder that strong predicts the next 5 s without s, so the KL term pushes s toward its prior. This is the standard posterior-collapse situation.
   - SPR's latent self-prediction prevents *constant* collapse, not *non-use*.
   - Expect the participation ratio of s on held-out data to be in the single digits or low tens. The "1024-d affective latent" is nominal until the design forces information through s, for example by making s the **only** path from the past beyond 30 s to the readouts.
2. **The intake is circular.**
   - Bond intake ι is defined as a counterfactual change in s^S, projected on m_k, and m_1 is the encoder's image of the satiety display.
   - The model is also trained to predict its own interoceptive future, which includes ι, through the need physics and the Φ regression.
   - If ι is computed from the network being trained, the network can make ι easy to predict by shrinking the projection. Collapse is then a valid optimum.
   - S3 appears to compute targets with a frozen S1 model. That must be stated, and ι must stay frozen whenever the field acts back on s.
3. **The per-session initial deficit becomes a free session code.**
   - Each Seamless session's initial δ^g is a latent with a Beta(2, 5) prior, inferred jointly with the model.
   - A free per-session latent will absorb anything session-level: prompt, vendor, lighting, style.
   - Test (a), need-dependence of regions, is then confounded with session identity.
   - Fix δ₀ from data (for example, from familiar versus stranger), or marginalise it without letting the model see it.
4. **The learned dynamics can absorb the need field.**
   - F_need enters training with innate gains, and the 1024-d recurrence is free to learn a compensating drift.
   - The design's own learnable-g test is the right check. I expect g → 0 on Seamless, because a few minutes of partner smiles do not need a state-bending field to be predicted.
5. **Sessions are unrolled in an unknown order.** S2 carries L1/L2 across "a session's interactions" and across actor repeat pairs, but the within-session order is not released (§0.2). The meta-learned carry-over therefore learns stationarity of a person's style, not history.

### Compute

| Item | Design's estimate | My assessment |
|---|---|---|
| Base FLOP rate | 0.7 GFLOP per stream-tick | Consistent with a 120 M model |
| Slow-state recurrence | treated as fast to train | Not parallel-scannable (detail below). Expect +1–3 A100-h per epoch, sequential, plus custom-kernel work |
| LaCT inner updates | inside S2's 8–15 A100-h | Differentiating through them over 18 k-tick unrolls is memory-heavy, and I would plan 2–3× S2's figure |
| Main run | 24–47 A100-h, $45–85 | Realistically 50–150 A100-h, about $90–270. Still within the operator's rule |
| Feature extraction | $300–800 | FaceLandmarker on 878 M frames of 4K video is dominated by decode, not landmarking. Plausibly $500–1,500 and 3–7 days of wall-clock. Affordable, but it is the programme's critical path |

Why the slow-state recurrence is slow: it has a dense, input-dependent rank-32 term with spectral-norm clipping at every step, and a nonlinear ∇Φ(s) inside it. It is a nonlinear RNN, with double backprop through Φ.

### Runtime

- 5–15 ms per tick is plausible for 120 M parameters with batch-2 streams.
- The 30-Hz own-face read-back is a second MediaPipe instance, a real CPU cost the design notes.
- The once-a-minute exact counterfactual is fine.
- Day memory of about 0.7 GB is fine.

### What it will most likely end up representing

- **The core:** turn and floor regime, laughter episodes, prompt and topic (through e64), and the person's style relative to the population.
- **s:** a low-dimensional summary of the same things.
- **The person banks:** a few percent of personalisation (EvolvingAvatar).
- **The need field:** a weak, bounded drift toward "partner-will-smile" states.
- Its own §10.1 item 8 ("regions may be conversational regimes") is the most likely outcome on Seamless.

### What it cannot express (beyond its own list)

- Slow mood carried by s, if s collapses.
- Any self/other asymmetry learned from data (§0.3): the role gain is all there is.
- Real relationship history across sessions on day 1.
- Order-dependent learning across sessions.

### Scores

| C1 | C2 | C3 | C4 |
|---|---|---|---|
| 7 | 7 | 6 | 7 |

- **C1:** a rich, real dyadic predictor with large real fast state; the 1024-d s is probably nominal.
- **C2:** tied simulation, need-gated write gates, exact zero at satiation. The intake construction is complex and partly circular.
- **C3:** need-gated plasticity gates plus a tied self/other SSM is a genuine combination. Each part has close precedents (Atlas γ, Gated DeltaProduct, EvolvingAvatar).
- **C4:** the most trainable core. The costs are understated by about 2–3×, and the engineering is heavy.

---

## 2. A2: Homeostatic Energy Landscape (HEL)

### What will actually learn

- The 8-layer gated-DeltaNet backbone, the decoders and the hazard will train.
- **The landscape is where the risk is.**

### Where the losses are ill-posed

1. **The prior sees the present, so z is slaved to h.**
   - The transition prior uses B h_t, and h_t is a causal backbone over both people's streams *including o_t*.
   - The prior can therefore carry the current observation directly. The innovation K_φ and the KL become nearly free, and ∇E_W is reduced to a weak regulariser that the model can learn to make small.
   - Then z ≈ a smoothed linear image of h. The basins of E_W need not organise the dynamics, and "emotion = basins" is decorative.
   - **Fix:** give the prior only h_{t−1}, or force z to be the only route from the past to the decoders.
2. **The EBM is scaled far past its evidence.** Pang 2020 ran latents of 32–128 d with 200-wide energy MLPs and 60 prior Langevin steps. A2 has 1,024 d, a 2,048-wide f and 30 steps on 1 tick in 10. Short-run EBMs at that size are known to:
   - collapse modes (K = 64 symbols in use reduced to a handful);
   - give energies meaningful only along the chains' paths (A2's §10.1 item 3 concedes this).
3. **Needs are absent in pretraining.**
   - The weight w_N = 0 in pretraining, so the landscape the agent lives on was never shaped by its own needs.
   - The 176-d need block z^n is innate kinetics. It is input, not learned state.
   - The 64-d bond field is a filter bank: 8 template projections × 8 leaky timescales. On Seamless it is a deterministic function of the partner's face and voice.
   - E_W will learn its co-occurrence trivially, and the predicted valence line is built in (§0.6).
4. **The live self is open loop.**
   - In training z^s is teacher-forced by the ego's own body every tick. Live, "z^s follows the landscape alone".
   - That is an unpracticed open-loop rollout for hours: classic exposure bias. Latent world models stay accurate for tens of steps in imagination, not thousands.
   - I expect the agent's face either to settle into the deepest basin (an average face) or to be driven entirely by B h_t.
   - No mechanism re-anchors z^s, apart from reading back its own render, which the design does not use for z^s live.
5. **Its own face blinds it to his.**
   - z^o comes from inverting g_self, which is learned by babbling the avatar. Today the avatar shows almost only a mouth smile (the read-back), so most of his face lies in g_self's null space.
   - The 192-d z^o has a much lower effective dimension until the face work (D173) widens the avatar's range. A2 states this.

### Compute

- **The cost is plausible as written.** The sequential landscape step is batched over 2,048 windows, so each step is a large matmul. My check of the double-backprop and Langevin terms comes to about 1–3 A100-h per epoch. $45–72 per run is credible.
- The data plan (a reader bridge on 600 h, faces masked elsewhere) is honest.
- **Runtime:** 3–8 ms per tick, and about 1 GB of memory, are plausible.

### What it will most likely end up representing

- **h:** turn regime and topic.
- **z:** a smoothed projection of h.
- **The basins:** a few, aligned with speaking, listening, laughing, and the partner's template-smile level.
- **The 64-d bond field:** a filter bank of partner-smile history.

### What it cannot express (beyond its own list)

- Dynamics in z that are not already in h, if the prior leak stands.
- A live self-expression trajectory that stays human-like over long open-loop horizons.
- Any need-shaped world prior, because w_N = 0 in pretraining.

### Scores

| C1 | C2 | C3 | C4 |
|---|---|---|---|
| 6 | 7 | 7 | 5 |

- **C1:** structured on paper. Its real learned capacity is that of h, and z^n is innate.
- **C2:** the best *structure* for satiation: a flat-bottomed, downward-closed satiety set; the clip (n − R)₊; needs excluded from the flow, so no imagined satiety. Weaker on living, and needs are not in the learned world.
- **C3:** a Helmholtz flow on a latent EBM with satiety sets is genuinely new.
- **C4:** cheap. But the EBM at this scale, the prior leak and the open-loop live self are each a likely training or deployment failure.

---

## 3. A3: Deep Self-Model (DSM)

### What will actually learn

A 5-level hierarchical sequential VAE (an RSSM family) over self, other and dyad stacks at 30 Hz. The lower levels will learn articulation and expression dynamics. The upper levels are the problem.

### Where the losses are ill-posed

1. **The upper levels will collapse.**
   - L4 ticks every 5 s and L5 every minute, against 3.8-minute interactions: about 45 L4 ticks and 4 L5 ticks per interaction.
   - With free bits, L4 will carry *something*: speaking, listening and laughter modes, and the interaction type.
   - The L5 relationship code r_j has no repeat partners to learn from (§0.2), so it is nominal on day 1.
2. **The cross-perspective KL (3) is near-trivial on Seamless.**
   - The "self" face of B and A's "other" view of B are the same Imitator arrays (§0.3). The only private channels are the computed b proxies and "felt" versus "heard" voice.
   - So the KL mostly asks the other stack to reproduce the self stack from nearly the same input. It fixes the gauge, which is useful, but it does not teach inversion from degraded exteroception.
   - Its "privacy residual" will measure the b proxies, not anything private in people.
   - **Fix:** degrade the other view deliberately (webcam-like noise, resolution, viewpoint, room-mic audio with bleed) so that there is something to invert.
3. **The "affective subspace" will be a talk-time subspace.**
   - It is defined by the Jacobian of g_intero. g_intero's targets are breath reserve and vocal load (integrals of VAD), motion energy, a startle detector, rest (time in session) and the bond (the partner-template projection).
   - These are mostly hand-made integrators of the observations. So the subspace will be dominated by who has been speaking and for how long.
4. **The fast-scan assumption fails.**
   - Each level's deterministic state takes z_{t−1}, the sampled posterior, through a nonlinear Block_l. That is an RSSM, which is inherently sequential.
   - Training also runs semi-amortised refinement: gradient steps on 𝓕 in z at each tick. The chunked Gated-DeltaNet kernels the design relies on (§7.5) do not apply.
   - The fact sheet's planning rule for unfused or sequential recurrences is ÷10.

### Compute

| Item | Design's estimate | My assessment |
|---|---|---|
| Stage 1 per epoch | 1.5–4.5 h | 15–45 A100-h, at 878 M perspective-frames at 30 Hz |
| Main run | 30–70 A100-h, $55–125 | Realistically 150–500 A100-h, about $300–900, and a week or more of wall-clock |

Still within "more for the main model if justified", but the estimate is off by about 5–10×.

### Runtime

- This is the riskiest of the four on the M1 Pro. Per tick it runs:
  - refinement gradient steps at 30 Hz;
  - 16 candidates × 20-step L2 rollouts at 10 Hz;
  - L3 rollouts of G with an epistemic ensemble.
- These are many small sequential kernels, and I found no source for per-kernel dispatch cost on MLX/MPS.
- **The 20-ms worst coinciding frame is optimistic by perhaps 2–4×.** It may still fit at 10 Hz but not at 30 Hz. Measure before relying on it.

### What it will most likely end up representing

- **L1–L2:** articulation and expression.
- **L3:** utterance and turn phase.
- **L4 modes:** talk regimes and the interaction type (charades, storytelling, conversation).
- **The "interoceptive" field:** speaking-load integrators plus partner smiling.
- **Choices:** dominated by the habit prior E, cloned from Seamless, with a small risk tilt. The epistemic term added little in the deep active-inference work it cites (Fountas; Millidge).

### What it cannot express (beyond its own list)

- Perspective-taking learned from data (only role).
- Relationship codes on day 1.
- Affect not reducible to talk-time and partner-smile proxies, because the body is that thin.
- Fine timing choices outside a library of 8 + 3 tokens.

### Scores

| C1 | C2 | C3 | C4 |
|---|---|---|---|
| 7 | 8 | 7 | 4 |

- **C1:** the richest structure on paper: 5 timescales, discrete modes, self/other/dyad. There is a high risk that the upper levels are nominal.
- **C2:** the best goal fit:
  - one free energy;
  - need fields lifted from innate boxes, with an exact zero;
  - precision-as-attention with the need gradient in the query;
  - Claude's spoken words fed back as observations of its own body.
- **C3:** cross-perspective free energy is a real idea, though its Seamless training signal is weak.
- **C4:** the hardest to train and to run in real time. Its cost is understated most, and its face-data claim is wrong.

---

## 4. A4: Living Learner (TTT core)

### What will actually learn

The pieces are standard and known to train:
- Gated DeltaNet plus sliding-window attention;
- Titans/Atlas-style MLP memories with Omega windows, Muon and row normalisation;
- LaCT chunk updates;
- a meta-objective that is the continual-learning protocol made differentiable.

This is the most direct use of the only published dyadic test-time-training result (EvolvingAvatar), extended to persist across sessions.

### Where the losses are ill-posed

1. **Training faces are projected into the avatar's current body.**
   - Every Seamless face goes through the inverse I onto the row space of J, the avatar's render-and-read Jacobian. A4 itself calls that row space "nearly one-dimensional" today.
   - **So the whole trunk, the face head and the partner reading are trained on a roughly 1-d face.** The face part of the state, and his face in it, will be essentially a smile scalar until the face work (D173) widens the avatar's range, and then everything must be retrained.
   - This is principled ("not read if I cannot show it"), but in ML terms it throws away most of the face signal in training.
   - **Fix:** train in reader coordinates, which are as wide as humans, and apply the avatar inverse only at the output and in the other pass's gating.
2. **Face features again.** "Regressor from Imitator/FAU applied corpus-wide" works only on V00 and V02 (§0.1).
3. **What "mood = momentum matrix" will actually hold.**
   - S is an exponential average of inner-loss gradients. Gradients that are only noise average out. What accumulates is **systematic misprediction**: this person's and this session's offsets from the population model, such as speaking rate, expressivity, backchannel habits and the partner's style. Baselines are only partly normalised away by T_j.
   - So the "learning signature" will mostly encode domain shift, how this dyad differs from the average. That is personal and real, but it is not obviously affect.
   - **There is also a mechanical problem.** Level 2 uses Muon (Newton–Schulz orthogonalisation), which discards the singular values of S, and level 1 uses row normalisation. The *magnitude* of the mood therefore does not reach W. Only its directions do, scaled by the gate η.
   - So the Eldar equivalence (a mood bias with gain f = ηβ) holds for the unnormalised analysis in §2.1, not for the update as specified.
4. **The need routes may learn to switch themselves off.**
   - G and U (the need precision and query biases) are learned only through J, which is prequential NLL plus BWT.
   - They will be kept only where a simulated deficit helps prediction. On Seamless the deficit is a template-smile integrator over minutes, so G and U may simply go to zero.
   - That leaves needs with a near-zero effect learned from data. The structure stays innate; its *use* is not learned.
   - The design should report the learned norms of G and U.
5. **Credit assignment over days.**
   - Meta-gradients are cut after two interactions and one differentiable night. The learned rule is therefore trusted for about 8 minutes of gradient horizon, and the across-session material is random-order, actor-only (§0.2).
   - The design says this honestly and falls back to a fixed rule for weeks to months: tagged replay, Benna–Fusi and GEM. That is the right decision. But "the learning rule is learned" then applies only to the first minutes.
6. **Bond intake uses hand-set channel weights.** The weights w_s, w_g and w_w are innate per-channel weights, the IS-9 pattern that A3 removed.

### Compute

- It is the smallest model (45 M parameters).
- **The per-tick estimate is coherent:** 0.8 GFLOP with meta-gradients, at 5–10 % MFU, gives 3–5 A100-h per epoch, which my arithmetic reproduces.
- **The cost is plausible:** $55–100 per run, and the $700–1,000 programme is credible.
- **Runtime:** 3–8 ms per tick is the most believable of the four.
  - The level-2 Muon step every 2 s is about 4 GFLOP, run asynchronously.
  - The 4-step distilled flow face head is fine.
  - Day memory is about 0.6 GB.

### What it will most likely end up representing

- **h:** turn regime.
- **W¹ and W²:** this conversation's personalisation (a few percent, by EvolvingAvatar).
- **S:** the systematic residual of this dyad against the population.
- **W³_j:** a person adapter learned only by living.
- **The face part:** about a smile scalar until D173.

### What it cannot express (beyond its own list)

- Any face state beyond the avatar's current row space, in itself or in him.
- Mood intensity reaching the weights, through Muon and row normalisation.
- A slow latent attractor geometry independent of learning. If nothing is being mispredicted, there is no mood, so a stable, well-predicted sadness has no representation.
- Learned need use, if G → 0.

### Scores

| C1 | C2 | C3 | C4 |
|---|---|---|---|
| 6 | 7 | 8 | 7 |

- **C1:** a large, real live state (5.5 M), but the face is crippled in training and there is no slow non-learning state.
- **C2:** learning by living *is* the core (the best of the four). Needs are fields over situations and people, with "aboutness". The other pass runs through the same memories. Minus the hand-set channel weights.
- **C3:** a momentum matrix as mood with content; need-weighted precision of the inner loss; continual-learning metrics as the meta-objective. The most new at the level of mechanism.
- **C4:** the most plausible cost and runtime, with standard parts. Minus the face-coverage error.

---

## 5. Scores, ranking and the two strongest

| | C1 express/learn | C2 goal fit | C3 novelty | C4 train/run | Sum |
|---|---|---|---|---|---|
| A1 DMWM | 7 | 7 | 6 | 7 | 27 |
| A2 HEL | 6 | 7 | 7 | 5 | 25 |
| A3 DSM | 7 | 8 | 7 | 4 | 26 |
| A4 Living Learner | 6 | 7 | 8 | 7 | **28** |

**Ranking: A4 > A1 > A3 > A2.**

**The two strongest are A4 and A1.**
- **A4** has the most original core and the most credible compute, and in it learning by living is the state rather than an attachment. Its face projection and its "mood = domain shift" risk are fixable.
- **A1** has the most trainable dyadic world model on the most honest data plan: its own reader on all the video, in the same coordinates live and in training. Tying the weights gives a concrete reading through the body. Its weak parts are side branches that can be replaced: the collapsing s and the circular intake.

**A3 is a close third.** It has the best goal fit and two ideas worth keeping. Its compute is the weakest.

**A2 contributes the best satiation structure**, but its landscape is unlikely to carry the dynamics as specified.

---

## 6. Cross-breeds

1. **A1's trunk under A4's learner (the main graft).**
   - Use A1's tied self/other dyadic backbone, trained on all of Seamless in **reader coordinates** with the agent's own reader, as A4's level 0 and key/value encoder.
   - Replace A1's LaCT banks and variational side-state s with A4's anchored four-level memory stack (moment → conversation → relationship → self, retention toward the next slower level) and A4's meta-objective.
   - **What it fixes:**
     - A4's 1-d training face, since the avatar inverse is used only at the output;
     - A4's thin 14 M trunk;
     - A1's nominal 1024-d s, by replacing it with A4's real fast state, plus an explicit low-rank summary as the analysable latent;
     - A1's unanchored banks, which gain A4's stated retention radius.
2. **A2's need energy as the need structure of the hybrid.**
   - Take A4's two-population keyed fields D_i(k) (per person, per situation) as the need state n.
   - Wrap them in A2's monotone, flat-bottomed ICNN V_i with the deficit clip (n − R)₊, and keep the needs excluded from any learned flow.
   - **What it fixes:**
     - learned satiety *geometry* (quality, not count) instead of A4's linear D-scaling;
     - A2's pointwise value ceiling;
     - no "imagined satiety".
   - The need-weighted precision and query routes of A4 then use −∇_z E_N, which is exactly zero at satiation by A2's P1.
3. **A3's cross-perspective KL, made non-trivial, on the tie.**
   - Add (3) to A1's tied streams, but feed the "other" view a **degraded** copy: webcam-like noise and resolution, room-mic audio with bleed, reader confidence dropout. Feed the "self" view the clean features plus an emulated efference copy (A4's render-and-read emulator).
   - **What it fixes:**
     - it gives the tie a gauge;
     - it teaches real inversion from exteroception;
     - it gives the self stream something the other stream lacks.
4. **A3's return path of Claude's words**, already half present in A4. Claude's spoken draft enters the self stream as the agent's own words in both memories and need intake, so that naming regulates the state.
5. **A1's reflected-prediction discount, or A2's Jacobian-vector-product contingency discount, replaces A4's hand-weighted intake.** Projection onto the learned affiliation modes is refitted nightly from the agent's own relief, as A1 and A2 already do.
6. **Keep A3's cost lesson.** No stochastic latent may be fed back into a recurrence that is meant to be scanned in training. Nonlinear need terms act on a slower clock, or through gates and precisions, not inside the scanned state update.

---

## 7. What each surviving candidate must fix in round B

**A4 (or the A1×A4 hybrid):**
1. Train in reader coordinates, not in the avatar's current control row space. State the face coverage per vendor, and either extract faces from all the video or mask the face where it is missing.
2. Show that the momentum signature is not merely domain shift. Add a control in which a person-normalised, session-normalised model is subtracted, and say what mood is when nothing is mispredicted. Reconcile the Eldar equivalence with Muon and row normalisation, or change the normaliser.
3. Make the need routes survive training: report the learned norms of G and U, or put the need energy in the meta-objective as a constraint rather than relying on it to help prediction.
4. Remove the hand-set channel weights from bond intake.
5. State plainly that the learned rule covers only about 8 minutes of meta-gradient, and that relationship meta-training uses only actor repeat pairs in random order.

**A1:**
1. Force information through s, or drop it for an analysable summary of the fast state. Report the expected participation ratio and plan the β_IB sweep around it.
2. Break the intake circularity: frozen targets and a stop-gradient whenever the field acts on s.
3. Remove the free per-session δ₀ latent.
4. Re-cost:
   - the slow-state recurrence (sequential, double backprop) and the S2 meta-training, about 2–3×;
   - feature extraction, which is dominated by 4K decode.
5. Add a run-time drift monitor for the self stream (§0.7). Its own reader read-back is the natural anchor.

**For both, a shared test:** before claiming emergence, show that the valence-like slow direction survives removing the need integrators from the inputs and targets (§0.6). Otherwise it was built in.
