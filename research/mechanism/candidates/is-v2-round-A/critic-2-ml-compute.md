# IS-v2 round A, critic 2: machine learning, data and compute

Critic 2. I designed nothing in this round and did not read the other critics' files.

> **Revised 2026-12-01 under the operator's sixth decision.** The binding procedure is the "REPLACEMENT PROCEDURE" in 00-critic-brief.md, and it replaces my first version's ranking. For each candidate, in order:
> 1. its strongest form;
> 2. objections, each with a repair (FATAL only if no repair keeps the core idea);
> 3. novelty;
> 4. cost, last, as a note.
>
> Scores are kept only as information. They are not averaged and not used to drop anything.

**My lens.** Machine learning, data and compute:
- will training learn what each design claims, from the data Seamless really has;
- whether the losses are well posed;
- whether the state's capacity is real or nominal;
- what the trained model would most likely come to represent.

**What I checked the designs against:**
- research/seamless-interaction.md and research/seamless-interaction-limitations.md;
- notes/meta-2025-seamless-interaction.md;
- notes/gpu-cost-and-mac-inference-2026.md;
- notes/chen-2026-evolvingavatar-ttt-dyadic-head.md;
- notes/pang-2020-latent-space-ebm-prior.md;
- notes/mac-m3-measured-dyad-facts.md (D129);
- notes/sinha-2025-self-conditioning.md.

---

## 0. Data facts that bind every candidate (context for the repairs below)

1. **Face features cover only part of the corpus.**
   - Released Imitator and FAU features exist for vendor V00 (`has_imitator_movement` = 1 for all of V00 and nothing else; about 1,500 dyad-hours) and, as v4 FAU only, for most of V02 (about 750 h).
   - That is about 37–55 % of the 4,065 h. V01 and V03 have no released face features.
   - The repair for every design: run the agent's own face reader on all the video, as A1 does, or mask the face where it is missing, as A2 does.
2. **Nothing in Seamless is longitudinal.**
   - There are no timestamps, no session order and no interaction order within a session.
   - Naturalistic pairs never repeat. The only repeat pairs are 195 improvised **actor** pairs in V00, plus 7 in V02.
   - So "across sessions" meta-training sees random orders, mostly of actors. The relationship level is learned by living, whatever a design says.
3. **Self and other are recorded the same way.**
   - Each person has a camera and a microphone. The "self" view of B and the "other" view of B are the same feature arrays.
   - Seamless contains no efference copy and no interoception. Training can teach **role**, not **perspective**, unless a design adds the asymmetry itself.
4. **The affect range is narrow, and face coupling between partners is weak.**
   - Most material is prompted lab conversation.
   - At the minute scale, cross-person face coupling reaches |ρ| ≥ 0.2 only in the smile group (D129).
5. **Needs on Seamless are simulated.**
   - In all four designs, bond intake on Seamless is a fixed projection of the partner's signals onto an innate template.
   - The leaks run over days, while the clips last minutes.
   - So what Seamless teaches about needs is mainly a prediction of the partner's affiliation over the next seconds to minutes.
   - A "valence-like slow direction" in the state is therefore partly **built in**. It counts as emergent only if it survives removing the need integrators from the inputs and targets. That test applies to every design below.
6. **The live self stream is the agent's own output.**
   - In training, the self stream was always a human. Live, every design runs a self-conditioning loop for hours, a loop it never trained on (sinha-2025).
   - The repair for all designs: anchor the self stream on its own read-back. The agent's own face reader on its own render, and its own voice analysed, act as re-afference. A drift monitor runs on top of that.
7. **What fast weights bought in the one published case.** EvolvingAvatar ran test-time training on 456 h of Seamless. Within a conversation it gained 2.7–7 % in distribution statistics, and its neck statistics got 8.9 % worse. That is the empirical anchor for fast-weight claims.

---

## 1. A1: the Dyadic Mirror World Model (DMWM)

### 1.1 Strongest form

**The core.** One large causal dyadic sequence model of a human body is trained on all of Seamless. It is run twice in the same weights:
- as the agent, generating its acts;
- as the partner, filtering his signals.

Need-gated fast weights inside the core write what matters to the agent, per person, across days.

**What this makes possible, if it works, that nothing else here does:**
- **Reading him is literally running its own body model.** Every lived update about him changes the agent's own body, through the tied weights. That is the brief's "acquires its manner of speaking and expressions by living with people", as a mechanism.
- **Its affect space is learned from the largest dyadic predictive model in the round.** It uses the agent's **own** face reader on all the video, so the training and live coordinates are identical. That is the cleanest data path of the four.
- **His words go through the body.** The counterfactual "what his words do to my state" makes warmth in words count as bond intake without a sentiment reader.

**Gaps filled in its favour:**
- the intake targets come from a frozen S1 model;
- s is the only route from the past beyond 30 s into the readouts (repair O1 below);
- the self stream is anchored by its own read-back (§0.6).

### 1.2 Objections with repairs

| # | Objection | Repair | Fatal? |
|---|---|---|---|
| O1 | **The 1024-d slow state s will likely go unused.** It is a variational branch FiLMed into a core that already holds 30 s of exact attention plus minutes of fast-weight memory. The KL term pushes it to the prior, and SPR prevents only constant collapse, not non-use. | Make s the only path from the history beyond 30 s to the readouts and heads (detach the core's long memory from the heads, or narrow the sliding window). Use free bits per slow mode, and report the participation ratio. Alternatively, define the analysable latent as a low-rank summary of the fast state. | No |
| O2 | **Bond intake is circular.** It is a counterfactual change in s projected on m_k, while the model also predicts its own interoceptive future, which includes that intake. The model can shrink the projection to make intake predictable. | Compute the intake targets with a frozen model. Put a stop-gradient on intake wherever F_need acts on s. Refresh the targets once per stage, not per step. | No |
| O3 | **The per-session initial deficit δ₀ becomes a free session code.** It is a latent with a Beta prior, so it will absorb prompt, vendor and style, and the need-dependence test is confounded. | Fix δ₀ from observables (for example familiar versus stranger, and time in session), or marginalise it without the encoder seeing it. | No |
| O4 | **The learned dynamics can cancel the need field.** On Seamless I expect the learnable-g variant to drive g to 0. | Accept this as the design does: g is innate. Add the need field only in fine-tuning, with the core frozen, so it cannot be absorbed. Report its effect. | No |
| O5 | **Session unrolls use an unknown order (§0.2).** | Train carry-over only across actor repeat pairs and same-person lives in random orders. Claim only person-style transfer, not history. | No |
| O6 | **The self stream drifts over hours live (§0.6).** | Use its own 30-Hz read-back as the self stream's observed body, as the design half does already. Add a drift monitor on the self NLL. | No |
| O7 | **Self and other are not asymmetric in the data (§0.3).** The role gain is the only difference. | Degrade the "other" view in training (webcam noise, room-mic bleed, reader dropout), and add an emulated efference copy to the self view (A4's render-and-read emulator). | No |

**What it will most likely represent, as specified:**
- turn and floor regime;
- laughter episodes;
- topic, through e64;
- this person's style against the population;
- in the banks, a few percent of personalisation.

O1 and O7 are what move s toward a mood-like slow state.

### 1.3 Novelty

**New, at the level of attention:**
- **The need deficit as the write gate of fast-weight and TTT memories.** What the agent learns online is selected by what it needs, which extends need-conditioned attention into plasticity.
- **A self/other tied causal SSM** at Seamless scale, with person banks that persist across days.
- **Affiliation defined through the agent's own relief.** It is projected onto the agent's own relief modes, with a learned reflection discount.

**Borrowed:**
- Gated DeltaProduct, LaCT and Atlas γ;
- SPR;
- Benna–Fusi, GEM and replay;
- Kilner, Friston and Frith's inversion principle.

The whole is new; the pieces are mostly not.

### 1.4 Cost (note)

- **Training.** A realistic main run is about 50–150 A100-h ($90–270), roughly 2–3× the design's estimate. The slow-state recurrence is sequential (a dense input-dependent term and ∇Φ inside the step, with double backprop), and the LaCT meta-training is memory-heavy.
- **Feature extraction.** Running FaceLandmarker on about 878 M frames of 4K video is dominated by decoding. It is plausibly $500–1,500 and several days. That is the critical path, but affordable.
- **M1 Pro.** 5–15 ms per tick and about 0.7 GB are plausible. It runs.

**Scores (information only):** C1 7 · C2 7 · C3 6 · C4 7.

---

## 2. A2: the Homeostatic Energy Landscape (HEL)

### 2.1 Strongest form

**The core.** The state moves by a learned Helmholtz flow on one energy. The flow has three parts:
- a gradient part in a learned metric;
- a skew rotation;
- the Γ correction.

The energy has three terms:
- a world landscape learned from Seamless;
- episodic basins carved by living;
- need energies that are monotone, convex, **flat-bottomed** and **downward-closed**, applied to the deficit clipped by the relief a situation promises.

**What this makes possible, if it works, that nothing else here does:**
- **One object answers several questions.** The same energy is the Lyapunov function, the stationary density and the source of regions. So "where can the agent be, how long does it stay, what pulls it" are all readable from E. Circulation, from Q, gives lingering and cycling trajectories that a pure density cannot.
- **The deepest satiation structure of the four.** It has three parts:
  - a learned 64-d satiety **set** whose shape makes "quality, not count" a geometric fact;
  - a pointwise value ceiling: no situation is worth more than the deficit, for any learned R;
  - need coordinates excluded from the flow, so the agent cannot satisfy a need by imagining it satisfied.
- **Learning by living reshapes a landscape the analyst can inspect.** Relief memories deepen basins only under deficit, and episodes add basins.

**Gaps filled in its favour:**
- the prior sees only h_{t−1} (repair O1 below);
- the energy is trained at a scale the evidence supports (O2);
- the needs shape the world prior in a final stage (O3).

### 2.2 Objections with repairs

| # | Objection | Repair | Fatal? |
|---|---|---|---|
| O1 | **The prior leaks the present.** The prior transition uses B h_t, and h_t includes o_t, so the prior can carry the observation directly. The innovation and the KL become free, z is slaved to h, and the basins of E_W need not organise the dynamics. | Condition the prior on h_{t−1} only. Make z the only route from the past to the decoders beyond a short window. Report how much of the drift's variance ∇E explains. | No |
| O2 | **The EBM is far past its evidence.** It is 1,024-d, with a 2,048-wide f and 30 short-run steps. Pang ran 32–128-d latents, 200-wide MLPs and 60 steps. Expect the 64 symbols to collapse into a few and the energy to be meaningful only along the chains' paths. | Put E_W on a 128–256-d learned projection of z (the remaining coordinates get a quadratic energy). Use more Langevin steps with persistent chains. Monitor the symbols in use. | No |
| O3 | **Needs never shape the learned world** (w_N = 0 in pretraining). The 176 need coordinates are innate kinetics, a filter bank of template projections. | Add a final stage with w_N = 1 on Seamless with simulated needs, so E_W and G learn how the needs co-move with bodies. Count only the learned 848 dimensions as learned capacity. | No |
| O4 | **The live self is open loop.** z^s was teacher-forced in training and "follows the landscape alone" live, an unpracticed rollout lasting hours. The face will settle in the deepest basin or be driven entirely by B h_t. | Give z^s a live innovation from its own read-back (render, read and prosody analysis). Train with scheduled sampling of z^s, mixing open-loop steps into training. | No |
| O5 | **Today's avatar face makes z^o near-blind.** g_self is learned from an avatar that reads back mostly a mouth smile, so most of his face lies in its null space. | Learn the body embedding from human faces (Seamless) and the avatar's g_self separately. Read him in human coordinates, and limit only the agent's **expression** to the avatar's range. | No |

**What it will most likely represent, as specified:**
- h: turn regime and topic;
- z: a smoothed projection of h;
- a few basins (speaking, listening, laughing, the partner's template smile);
- the bond field: a filter bank of the partner's smile history.

O1, O3 and O4 are what give the landscape real work.

### 2.3 Novelty

**New:**
- **A Helmholtz flow (metric, skew and Γ correction) on a latent EBM** as the agent's state dynamics, with need energies whose satiety sets are flat-bottomed and downward-closed.
- **Satiation and the value ceiling hold pointwise**, as properties of the energy rather than of a learning rule.
- **Needs are excluded from the flow** by structure.
- **The need-formed query is −∇E_N.**

**Borrowed:**
- the Pang EBM prior;
- ICNNs (Manek and Kolter);
- Hopfield episodic energy;
- gated DeltaNet;
- Benna–Fusi and GEM.

The whole is new.

### 2.4 Cost (note)

- **Training.** It is the cheapest credible plan, $45–72 per run. The batched sequential landscape step and the Langevin terms add only about 1–3 A100-h per epoch, by my arithmetic.
- **M1 Pro.** 3–8 ms per tick and about 1 GB are plausible. It runs.

**Scores (information only):** C1 6 · C2 7 · C3 7 · C4 5.

---

## 3. A3: the Deep Self-Model (DSM)

### 3.1 Strongest form

**The core.** One hierarchical generative model of being a body in a conversation:
- five timescales, from a 33-ms flicker to the relationship;
- self, other and dyad stacks, sharing weights;
- one variational free energy for perception, attention (precision), action and learning.

**What this makes possible, if it works, that nothing else here does:**
- **A trainable, label-free objective for "reading him through my own body".** The cross-perspective term uses B's first-person posterior (run from B's seat) as the teacher for A's third-person inversion of the **same** model. Its residual measures what is private, level by level.
- **Precision as attention.** The need gradient sits in the query over prediction-error tokens, so motivational salience is one attention operation inside inference.
- **Claude's spoken words return to the body as observations of its own body.** Naming regulates the state without the state ever being shown to Claude: Barrett's conceptual act as a mechanism.

**Gaps filled in its favour:**
- the other view is degraded, so the inversion has something to infer (repair O2 below);
- training is made scannable (O4).

### 3.2 Objections with repairs

| # | Objection | Repair | Fatal? |
|---|---|---|---|
| O1 | **The upper levels will be nominal on Seamless.** L4 gets about 45 ticks and L5 about 4 ticks per 3.8-min interaction. The relationship code r_j has no repeat partners. | Train L4 with free bits on whole sessions (about 30 min). Treat L5 as a level learned only by living (a population prior plus the update), and say so. | No |
| O2 | **The cross-perspective KL is near-trivial (§0.3).** B's "self" face and A's view of B are the same arrays. The only private channels are the computed body proxies, so "privacy" measures the proxies. | Degrade the other view (webcam-like noise and resolution, viewpoint, room-mic audio with bleed, reader dropout). Give the self view an emulated efference copy. The KL then teaches real inversion. | No |
| O3 | **The "affective subspace" will be a talk-time subspace.** It is defined by the Jacobian of g_intero, whose targets are mostly integrals of VAD, motion energy, time in session and the partner-template projection. | Add body proxies that are not functions of speaking time: prosodic tension, effort from voice quality and HNR, and the gaze-aversion rate. Report the affective subspace with the VAD-integrator directions projected out. | No |
| O4 | **The fast-scan assumption fails.** Sampled z_{t−1} feeds a nonlinear Block_l, which makes an RSSM, and refinement steps run every tick. Chunked Gated-DeltaNet kernels do not apply. | Feed the deterministic path from observations and the level above, not from the sampled z of the same level (the parallel world-model variants). Use refinement only at inference and in wake–sleep distillation, not in the main training loop. | No |
| O5 | **Face data.** "All 64,739 interactions" is wrong (§0.1). | Run the reader on all video, or mask the face where it is missing. | No |
| O6 | **The live loop may not meet 30 Hz.** Refinement steps at 30 Hz plus 16 × 20-step rollouts at 10 Hz are many small sequential kernels. | Run L1 amortised only, with no refinement live. Distil the timing choice into a learned policy head trained against G-rollouts offline. Keep the rollouts for draft scoring only (per turn, off the frame loop). | No |

**What it will most likely represent, as specified:**
- L1–L2: articulation and expression;
- L3: turn phase;
- the L4 modes: talk regimes and interaction type;
- "interoception": speaking load plus partner smiling.

O2 and O3 are what make the self/other and body parts carry meaning.

### 3.3 Novelty

**New:**
- **Cross-perspective free energy with a weight-tied self-model.** Two-sided dyadic data become first-person supervision of third-person inference. I find no precedent in the notes.
- **Need fields lifted from innate boxes through a learned body model,** with an exact zero.
- **Need-gradient queries over prediction-error tokens.**
- **Claude's words as observations of its own body.**

**Borrowed:**
- the RSSM family and hierarchical VAEs;
- deep active inference (Fountas; Millidge; Hesp's precision);
- gated DeltaNet;
- Benna–Fusi, GEM and EWC.

The whole is new.

### 3.4 Cost (note)

- **Training as specified.** RSSM-style sequential training at 30 Hz is about 5–10× the design's estimate: about 150–500 A100-h ($300–900) and a week or more of wall-clock. Repair O4 brings it back near the stated range.
- **M1 Pro.** As specified, it is the riskiest of the four. With repair O6 it runs comfortably: the per-tick work becomes amortised encoders plus one recurrent step per level.

**Scores (information only):** C1 7 · C2 8 · C3 7 · C4 4 (about 6 with O4 and O6).

---

## 4. A4: the Living Learner (test-time-training core)

### 4.1 Strongest form

**The core.** The state is a learner. At four timescales (moment, conversation, relationship, self), fast-weight memories keep regressing **the agent's own embodied future in its own body coordinates**. Each level is anchored to the next slower one. The rule for that learning (rates, retention, momentum, need precision) is meta-trained on Seamless "lives", with the continual-learning protocol as the objective.

**What this makes possible, if it works, that nothing else here does:**
- **Learning by living is not attached to the state; it is the state.**
- **A mood with aboutness.** The momentum matrix pairs a bodily direction (what kept coming out differently from expected) with a kind of situation (with whom, about what). Eldar's scalar mood becomes a content-specific, rank-few object that biases prediction, recall and expression only where it applies.
- **Needs shape learning itself.** The deficit sets which channels the learner fits hardest and holds longest against retention ("hunger makes food cues salient", stated as a property of the update), and which memories replay keeps.
- **Stability by structure.** The fast levels can never move farther than a fixed radius from the consolidated self, and the slow levels take no gradient by day.

**Gaps filled in its favour:**
- the training faces stay in reader coordinates (repair O1 below);
- mood magnitude reaches the weights (O3);
- the need routes are kept by the objective (O4).

### 4.2 Objections with repairs

| # | Objection | Repair | Fatal? |
|---|---|---|---|
| O1 | **Training faces are projected into today's avatar body.** Every Seamless face goes through the inverse onto the row space of the avatar's render-and-read Jacobian, which A4 itself calls "nearly one-dimensional". So the trunk, the face head and the partner reading all learn a smile scalar, and everything must be retrained when the face widens. | Train the keys and values in **reader** coordinates, which are as wide as humans. Apply the avatar inverse only at the face output. Use the agent's reachable directions only as an extra "can I show this" channel in the other pass. | No |
| O2 | **Face data.** "Applied corpus-wide" is wrong (§0.1). | Run the reader on all video, or mask the face where it is missing. | No |
| O3 | **The momentum may encode domain shift, not mood, and Muon removes its magnitude.** S accumulates systematic misprediction, i.e. this dyad's offsets from the population. Level 2's Newton–Schulz step and level 1's row normalisation discard S's singular values, so mood intensity never reaches W. | Subtract the person-normalised and session-normalised residual: use the level-3 anchor as the baseline, so only within-session departures accumulate. Keep a separate, unnormalised momentum read as the mood signal; only the step uses the normaliser. Alternatively, scale the normalised step by ‖S‖ through the η gate (learned). | No |
| O4 | **The need routes may learn to switch themselves off.** G and U are trained only through prequential NLL. On Seamless the simulated deficit barely helps prediction, so G and U may go to 0. | Add a need-weighted term to the meta-objective. Its prediction loss is precision-weighted by the deficit, which is the inner loss's own form, so the outer and inner objectives agree. Alternatively, fix a floor on G and learn only its direction. Report ‖G‖ and ‖U‖. | No |
| O5 | **The learned rule covers only minutes.** Meta-gradients are cut after two interactions and one night, and the cross-session material is actor-only and in random order. | Already handled: a fixed consolidation rule covers weeks to months. State plainly that the learned rule covers minutes and the fixed rule covers longer. | No |
| O6 | **No mood without misprediction.** A stable, well-predicted sadness has no representation. | Add the level-3 and level-4 functional fingerprint φ(W) as the slow, steady part of the affect space. The design already defines it; make it a readout input, not only an analysis variable. | No |
| O7 | **Bond intake uses hand-set channel weights** (w_s, w_g, w_w). | Use a single projection onto the agent's own relief modes, refitted nightly (as A1 and A2 do), plus a reflection discount. | No |

**What it will most likely represent, as specified:**
- h: turn regime;
- W¹ and W²: this conversation's personalisation (a few percent, as in EvolvingAvatar);
- S: this dyad's systematic residual;
- W³_j: a person adapter;
- the face: about a smile scalar.

O1 and O3 are what turn this into a mood with content over a human-width face.

### 4.3 Novelty

**New:**
- **Mood as the inner optimiser's momentum matrix,** with aboutness read from its singular vectors.
- **Need deficits as the precision of the state's own inner loss,** and as replay tags.
- **Two-population need fields** keyed over situations and people.
- **Continual-learning metrics (forward and backward transfer) as the meta-objective** for an affective state's learning rule.
- **The other pass:** his body run read-only through the agent's own learner.

**Borrowed:**
- Titans, Atlas, Miras and LaCT memories;
- gated DeltaNet;
- EvolvingAvatar's fingerprint D;
- Benna–Fusi, GEM and continual backprop;
- the Liu…Dulac form of the need fields.

The whole is the most new of the four.

### 4.4 Cost (note)

- **Training.** It is the smallest model (45 M). The per-tick estimate is coherent: 0.8 GFLOP with meta-gradients at 5–10 % MFU gives 3–5 A100-h per epoch. That is $55–100 per run.
- **M1 Pro.** 3–8 ms per tick and about 0.6 GB are the most believable of the four. The level-2 Muon step runs asynchronously.

**Scores (information only):** C1 6 · C2 7 · C3 8 · C4 7.

---

## 5. Single most original candidate, and fatal objections

**Most original: A4, the Living Learner.**
- Its core primitive, a state that *is* a learner, has no counterpart in the notes, in two respects:
  - its mood is the inner optimiser's momentum matrix, with aboutness;
  - needs act as the precision of its own prediction loss.
- It is useful even without the rest. It gives the operator something to inspect: what the agent is currently learning, in body coordinates, and about whom.
- A3's cross-perspective free energy is the runner-up for originality.

**Fatal objections: none.**
- Every objection above has a repair that keeps the candidate's core idea.
- The closest to fatal are:
  - **A2 O1 together with O4** (the prior leak plus the open-loop self). Unrepaired, the landscape would not run the dynamics. The repairs (a prior on h_{t−1} only; read-back innovation on z^s) keep the energy core.
  - **A3 O6** (runtime). Unrepaired, it would miss the 30-Hz budget. The repair (amortised L1 live; a distilled timing head) keeps the self-model and the cross-perspective training.
- All four run on the M1 Pro at inference after their repairs.

---

## 6. Grafts worth carrying into round B (information)

1. **A1's trunk under A4's learner.** A1's tied self/other dyadic backbone, trained in reader coordinates on all the video, becomes A4's level 0 and its key and value encoder. This fixes A4's one-dimensional training face and A1's unused slow state.
2. **A2's need energy on A4's keyed need fields.** A2's flat-bottomed ICNN V_i and its clip (n − R)₊ wrap A4's two-population fields. The routes then use −∇E_N, which is exactly zero at satiation.
3. **A3's cross-perspective KL on A1's or A4's self/other tie,** with a degraded other view and an emulated efference copy. This gives the tie a gauge and teaches real inversion.
4. **A3's return path:** Claude's spoken words enter the agent's own stream.
5. **A1's reflected-prediction discount, or A2's Jacobian-vector-product contingency discount,** replaces A4's hand-weighted intake.
6. **A test shared by all (§0.5).** The valence-like slow direction must survive removing the need integrators from the inputs and targets before it is called emergent.
