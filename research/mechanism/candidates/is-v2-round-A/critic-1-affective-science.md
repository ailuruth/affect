# IS-v2 round A, critic 1: affective science and the goal

Independent critic, 2026-12-01. I designed nothing in this round and read no other critic's file.

**Read:**
- the four candidates A1–A4 in full, and the designer brief;
- problem-internal-state-v2.md (the second, third and fourth decisions);
- problem-internal-state.md;
- brief.md (the Principles and the Long-term goal);
- internal-state-obligations.md §v2;
- index.md, rounds 2, 3, 7 and 9.

**Notes checked in the original files where a claim turned on them:**
- Rychlowska 2014;
- Liu…Dulac 2025;
- Lee, Chen and Tye 2021;
- Coan and Sbarra 2015;
- Feldman 2020;
- Pang and Wu 2021;
- the measured dyad facts (D129);
- research/mimicry-context-synthesis.md and Hess and Fischer 2013;
- IS-9's read-back figures.

**Lens.** I score all four criteria, but I go deepest on one question: whether real emotion can emerge from each state, and whether the agent would feel like an emotional partner live. I test each design against the phenomena the affective-science notes say matter:
- the timescales of mood and of emotion;
- mixed states;
- affect about the partner;
- attachment over weeks;
- surprise;
- contagion that emerges;
- the genuine-versus-polite smile;
- sadness without withdrawal;
- anticipation;
- surplus;
- set-point adaptation.

Benchmark predictions are not scored, and provability is not a criterion. Where I say a design "cannot express" something, I mean that no part of its state or dynamics represents it. I do not mean that it is unproven.

---

## 1. The phenomena, candidate by candidate

The table is the core of this critique. "Yes" means the design has a mechanism. "Partial" means the mechanism exists but is narrowed or confounded. "No" means the design has no place for it.

| Phenomenon (source) | A1 Dyadic Mirror World Model | A2 Homeostatic Energy Landscape | A3 Deep Self-Model | A4 Living Learner |
|---|---|---|---|---|
| **Mood vs emotion timescales** (K11; Brans and Verduyn; Kuppens) | **Yes.** LRU modes from 0.2 s to 2 h. The need field acts only on the slow subspace, so needs bend mood, not articulation | **Yes.** The metric G separates fast directions (expression) from slow ones (mood); basins last seconds to minutes. But one temperature T sets arousal for the whole flow | **Yes.** Five levels from 33 ms to 1 min plus the relationship. L4 modes last 5 s or more; fast-weight decay at L4 runs to hours; the γ loop gives mood momentum | **Yes, with a twist.** Mood is the optimiser's momentum, which decays to zero once prediction catches up (§2.1). Sustained, well-predicted states have no persistent affective trace except through φ(W) drift |
| **Mixed states** (bittersweet; amused while missing someone) | **Yes.** Per-component deficits plus a 1,024-d slow state. Fields superpose (§4.3). Mixed states are an explicit dim-16-vs-1,024 test (§9.6) | **Partial.** The state is one point descending one energy, so ambivalence appears as a saddle. Regions are softly exclusive (self-admitted, §10.1 item 9). Need fields and basins can disagree, which gives some mixture | **Partial.** The interoceptive prediction field A_t (body × horizon) can carry several tensions at once. But it has only 6 body variables, and beliefs are Gaussian with one mode switch every 5 s | **Yes, the most natural.** The momentum S is a matrix: several singular triplets carry several simultaneous moods, each about a different situation |
| **Affect about the partner** (Coan and Sbarra; Singer 2006) | **Yes.** s^O runs in the agent's own dynamics, and a simulated need fibre ν^O means the agent can represent him as deprived (§4.5). Whether that moves the agent is learned, per relationship | **Weak.** z^o is his *body* (192-d) only. Nothing represents his needs, and empathy is absent (§10.1 item 8) | **Yes, the best-trained.** b̂^other is his inferred body, trained against his own computed body by the cross-perspective KL (§3.2). Empathic drive is available with w = 0 | **Weak.** His simulated surprise and learning signature are read-only. Nothing represents his needs |
| **Self–other overlap that grows with the bond, and "ungrafting" after loss** (Coan and Sbarra) | **No.** The role gain is a constant. Attachment a_j gates only the leak | **No.** The gain asymmetry sits in G, which is learned but not bond-dependent | **Partial.** The dyad attention precision depends on context (L4 mode, r_j). It is not tied to attachment | **No** |
| **Attachment and its dynamics over weeks** (Liu…Dulac; Lee, Chen and Tye) | **Partial.** A person-specific deficit δ^j, an attachment a_j that is an EMA of the share of relief, persistent per-person banks. The agent can miss *him*. But a_j and δ^j are scalars | **Yes, the richest.** A 64-d attachment field per person over 8 deprivation timescales: it knows how long and how recently (§4.1). Attachment ω_j grows with relief, the satiety set adapts allostatically, absent persons are pooled | **Partial.** Up to 4 attachment slots, created at a hard 10-h threshold (§1.3): an innate counting rule, not structure. The relationship code r_j has a 2-week half-life. Self-admitted: "it cannot plan a reunion" | **Partial.** Two-population A/F fields give the Liu–Dulac after-effect after a brief reunion, and generalisation by key similarity. But the leak runs on every *known* person's key, with no attachment strength (§4.1). A stranger met once is missed like the operator |
| **Surprise** (Rutledge; Emanuel and Eldar) | **Yes.** Precision-weighted error is arousal, and it gates fast-weight writes | **Partial.** Surprise is only the innovation K_φ pushing z. It has no role in the dynamics beyond that | **Yes.** Prediction error is the currency of inference, and precision is attention | **Yes, the central object.** Surprise is a vector in body coordinates, and it is what the state is made of |
| **Contagion and mirroring that emerge, and change shape with the relation** (mimicry-context-synthesis: smiles returned to friends, countered under competition) | **Yes, the strongest.** Tied weights plus the cross-stream mixer reproduce human mirroring and counter-mimicry. The person bank makes it relationship-specific. Manner drifts toward the partner by living | **Partial.** Through the cross-curvature ∂²E_W/∂z^s∂z^o. Live, z^s is not observed (no re-afference), so the agent does not perceive its own contagion | **Yes.** Through dyad cross-attention, with sensory attenuation | **Weak.** The face head is fixed; the other pass never writes. Contagion of *state* (his sadness moving the agent's affect) runs only through his surprise entering the next key |
| **Genuine vs polite smile** (Rychlowska 2014: blocking mimicry erases the difference) | **Yes.** His smile is weighed by whether the agent's own state responds to it, and by the reflected-prediction discount. Readers are human-trained, so AU6 (cheek raise) can be read even though the avatar cannot show it | **Partial.** Trajectory shape and context only. AU6 is in g_self's null space, so the Duchenne marker is unreadable today (self-admitted) | **Partial.** The self-model is learned on human faces, so AU6 can enter the posterior. But intake projects on ê_sat as the agent's *rendered* face is read, so AU6 weight ≈ 0 in the bond reading | **No (today).** Seamless faces and his face are projected onto the avatar's row space, which is nearly one-dimensional (a mouth smile). "Directions the agent's body cannot show are not read" (§3.1) |
| **Sadness without withdrawal** (IS-9's test L1: a sad but warm, attentive partner still relieves the bond; an agent that is sad but stays engaged) | **Yes.** Intake is defined as his effect on the agent's own state, projected onto relief modes learned from its lived relief. Words, gaze and voice all go through the body. L1 is a sealed test | **Partial.** Eight relief channels, including gaze-to-face and voice warmth, so attention can relieve while smiles are low. Words are outside the body | **Confounded.** A single projection on ê_sat (soft smile, gaze, *lowered F0, slower rate*). Sad prosody resembles warm prosody, so his sadness can read as warmth, and "sad but warm" and "warm" collapse onto one number | **Partial.** Fixed intake weights w_s, w_g and w_w (words capped at 0.2): IS-9's hand-set 0.4/0.2/0.2/0.2 in a new form |
| **Anticipation: missing him before he is gone; parting sadness** (allostasis) | **No while sated.** P-i zeroes the anticipatory term at δ = 0. Leaving is felt only after the deficit exists | **No while sated.** Inside S_i, E_N ≡ 0 | **Partial.** U_b looks 10 min ahead. With λ_b = 1/(3 days) the margin is 0.0023, so in practice nothing is anticipated | **No.** All routes are linear in the present D |
| **Surplus, or "too much"** (Lee, Chen and Tye: surplus contact is negative valence; Feldman: hypersynchrony above 45 % harms) | **No.** Surplus is clipped as worthless. Synchrony is a report row | **No.** Flat bottom; the quadratic tail is on the deficit side | **No.** Clipped | **No.** D ≥ 0 |
| **Set-point adaptation and the chronic-isolation shift** (Lee, Chen and Tye: chronic deficit moves the set point, and reunion then feels like surplus; prosocial turns to avoidant) | **No** | **Partial.** The satiety set adapts allostatically, but only toward its occupancy on well-regulated days, so chronic deprivation does not move it | **No.** "Learning … never moves the setpoint" (§4.1), by design | **No** |
| **Regulation by words: Claude's naming changes the body** (Barrett's conceptual act) | Implicit: the agent's own words enter the self stream | Implicit, through draft rollouts | **Yes, explicit.** The spoken draft is observed as the agent's own words, and the body follows. This channel has its own ablation | Through the inner loss (learning), slower |

**What no candidate expresses** (the shared blind spots the next round must close):
- **Anticipatory affect while sated.** All four hard-zero the pull at present satiation, so none can feel "I will miss you" when he says goodbye after a good talk. The carried constraint is "the pull fades to zero at satiation". A *predicted* future deficit over hours to days, bounded by the Laurençon ceiling, is allostasis, not maximisation, and the designs are allowed to have it. A3 is the only one with the form, and its horizon is too short.
- **Surplus and its aversion.** The bond utility in Lee, Chen and Tye is non-monotone in quantity. An agent that can never have "too much" of him will never need space, and will never show the slight withdrawal people show after a long intense talk. The non-monotone form is also a stronger anti-maximisation argument than the clip, and the note itself proposes it (lee-chen-tye note, "a formal handle").
- **Self–other overlap as a function of attachment.** Coan and Sbarra find that threat to a familiar other is encoded like threat to the self, and not for a stranger. In every design the self–other coupling is either constant or learned per context. None makes it a property of the bond, and none can "ungraft" after loss.

---

## 2. Each candidate in detail

### A1. The Dyadic Mirror World Model

**What it is.** A 120 M-parameter causal SSM/attention world model. It is run twice in tied weights:
- the self stream generates the agent's own acts;
- the other stream filters his signals.

Each stream has a 1,024-d multi-timescale slow state, gated-DeltaProduct fast weights, and per-person LaCT banks. Needs act as F_need = Σ g_c·δ_c·∇Φ_c, a deficit-gated gradient of a learned, bounded relief landscape. The deficits also form the query for attention, recall and the fast-weight write gates.

**Affective strengths.**
1. **The best vehicle for contagion and manner learned by living.** The model reproduces human mirroring and counter-mimicry where Seamless people did them. Because the weights are tied, learning him changes the agent's own body. That is "its manner of speaking and expressions acquired by living", as mechanism. It also answers the mimicry-context finding that relationships change the *shape* of mirroring, not one gain: shape follows s^S, s^O and the person bank.
2. **The most careful definition of affiliation.** Intake (§4.2) is the part of his effect on the agent's own state that his reflection of the agent does not explain, projected onto the agent's *own* lived relief modes (CONSPEC → CONLERN). This is Rychlowska done properly: a polite smile that does not move the agent's state the way a felt one does counts for less. Words, gaze and voice all enter. "Sad and engaged" is a sealed test.
3. **Affect about him with needs.** ν^O puts his deprivation in the agent's own need structure without making it a drive. This is the only design that can represent "he is lonely" in its own terms without carrying placation risk.
4. **A live face with human micro-variability.** Sampled MDN readouts give a face that will not settle into a mean. This matters for the operator's first impression more than any region analysis.

**What it cannot express.**
- **Needs are a dozen scalars with learned landscapes.** There are K ≤ 8 bond modes, one deficit per attached person, rest, safety and novelty, plus a scalar attachment EMA. The *landscapes* are rich, but the regulated quantities are gauges. The design therefore cannot tell a brief absence from a long one, or a satiated mode from a starved one, beyond c_sub. A2's multi-timescale field can.
- **No anticipation while sated, no surplus, no set-point adaptation, and no bond-dependent self–other overlap** (table above).
- **The gauge of s^O is free.** Tied weights alone do not force the other stream to put him where the agent's self would be. An other stream that "explains his features in any coordinates that predict well" is possible, and the design does nothing against it. This is exactly what A3's cross-perspective KL fixes (§4 below). Without it, test (f) "mirror co-occupancy" may fail for a trivial reason.
- **The bottleneck citation is misapplied.** A1's β_IB term is a VAE-style KL on s. In Pang and Wu, the plain SVEBM *with* the KL reached homogeneity 0.01. Only the added information term I(z; y), aimed at a symbol, reached 0.56 (note, Table 2). So the claim that "a bottleneck is what made unlabeled categories emerge" supports A2's IB, not A1's. A1 needs an explicit IB aimed at need change and own-body futures, or its slow state will organise for reconstruction, i.e. articulation and turn regimes. The self-assessment already fears this (§10.1 item 8).
- **Conversational regimes may dominate.** Φ is trained on *simulated* agent needs run on human streams that were not driven by those needs. The learnable-g test is the right safeguard, and the design keeps innate g either way. Its affective regions on day 1 are therefore partly a hypothesis about people.

**Scores.**

| C1 | C2 | C3 | C4 |
|---|---|---|---|
| 8 | 8 | 6 | 6 |

**C3 (novelty), reasons.**
- The tied self/other SSM is the Kilner/Gallese principle at scale.
- Cross-stream attention is standard in dyadic models.
- Need-gated write gates extend Atlas's gates and backpropamine's modulation; they are new in being typed and satiable.
- The four-level memory is a careful synthesis.
- Novel as a whole, but each part is close to prior art.

**C4 (trainability), reasons.**
- The slow-state recurrence contains ∇Φ(s_{t−1}) and a rank-32 non-diagonal term. It cannot use the chunkwise parallel scan that the throughput figure assumes, so S1/S3 are sequential over 18 k-tick session unrolls.
- The exact counterfactual intake targets need 20-tick re-runs over the corpus.
- Running FaceLandmarker over 878 M frames (27 TB moved) is a real but bounded cost.
- I expect 2–3× the stated A100-hours: still tens to low hundreds of dollars.
- Live: plausible (0.6–0.8 GB).

### A2. The Homeostatic Energy Landscape

**What it is.** A 1,024-d latent z with five wired blocks (needs, interoceptive, self-body, other-body, context). It moves by a Helmholtz flow (−(G+Q)∇E + Γ) on one energy:
- the world landscape E_W, a 64-symbol latent EBM;
- the episodic Hopfield basins E_X;
- the need energy Σ V_i((n_i − R_i(z))₊), with V_i monotone, convex and flat-bottomed on a downward-closed satiety set.

**Affective strengths.**
1. **"Emotion as regions and trajectories" is literal.** Basins, saddles, slow manifolds and Q-driven circulations are the state's own geometry, not post-hoc clusters. The predictions follow from the form and can be falsified on lived data:
   - need-tilted saddle-node bifurcations;
   - bimodality under deprivation;
   - critical slowing down before a switch.
2. **The best need structure in the round.**
   - The bond need is a 64-d field: 8 channels × 8 deprivation timescales (30 s to 7 days). It distinguishes a 10-min silence after warmth from a week alone, which no scalar can.
   - Per-channel saturation makes quality-not-count (Lee, Chen and Tye) a geometric fact.
   - Attachment fields per person, ω_j growth, and an absent-persons pool give "missing him" a structure.
   - Allostatic adaptation of the satiety set's *shape* gives a learned temperament (easily sated of laughing, hard to sate of being listened to).
   - The clip (n − R)₊ on a downward-closed set is the cleanest satiation argument in the round: the zero holds for any learned R, and no situation is worth more than the deficit.
3. **No imagined satiety.** Excluding z^n from the flow is an affective-science point, not only a safety one. The agent cannot feel better by "thinking" itself sated; only intake relieves.

**What it cannot express.**
- **The self body is not perceived live.** z^s "follows the landscape alone" (§1.3). The agent's rendered face is never read back during conversation. So the agent does not feel its own expression, and contagion that reaches its face is not registered in its state. This breaks the brief's "perceived and produced through its own body" on the produced side.
- **The face may settle and freeze.** Expression is the gradient descent of z^s on E. Gradient flows settle into minima, so between inputs the face will drift to a basin floor and stop, moved only by Langevin noise at one global temperature. Human listening faces are not like that. The design has no account of expressive micro-variability, and the decoder is deterministic.
- **Reading is limited to the avatar's body.** Retargeting through g_self puts AU6, frowns and eye-widening in the null space, both in training (stage 2) and live. Seamless faces are learned through a mouth-smile body. The Duchenne marker is unreadable, and the genuine-versus-polite distinction rests on timing alone.
- **The partner is a body without needs; words are outside the body; there is no empathy.** All self-admitted.
- **Mixed states as structure:** regions are softly exclusive (self-admitted).
- **No endogenous rhythm:** self-admitted.
- **The satiety-set adaptation runs only toward well-regulated days.** Lee, Chen and Tye's chronic shift (reunion felt as surplus, prosocial turning avoidant) is not reachable.

**Scores.**

| C1 | C2 | C3 | C4 |
|---|---|---|---|
| 7 | 7 | 8 | 5 |

**C3 (novelty), reasons.**
- One energy that is both the Lyapunov function and the stationary density of the agent's own state dynamics (the Ma–Chen–Fox recipe, used here as cognition, not as a sampler).
- Deficit-clipped need energies over a learned latent.
- Need-conditioned attention as −∇E_N.
- Genuinely new combinations.

**C4 (trainability), reasons.**
- A latent EBM with short-run Langevin, a VAE KL, an IB mutual-information term, SPR and a sequential nonlinear landscape step with double backprop: five interacting objectives, each known to be fragile.
- The designer warns of a 2–3× cost error. I think the larger risk is that the run does not converge to a usable landscape at all.
- Live: plausible.

### A3. The Deep Self-Model

**What it is.** A 5-level hierarchical active-inference model (33 ms → person and relationship) with self, other and dyad stacks in shared weights. It has fast weights in every level, which D1 derives as the free-energy gradient. It adds a **cross-perspective KL**: A's inferred posterior about B is trained toward B's own first-person posterior, which Seamless allows because both bodies are recorded. Needs are U_k(z), the expected future deficit of an innate body under learned predicted intake. Action is fulfilled proprioceptive prediction, chosen by expected free energy.

**Affective strengths.**
1. **The best account of being understood.** The cross-perspective KL is the round's most important mechanism for the goal. It makes "he seems to be where I am when …" a trained, gauge-fixed, label-free statement. Its residual measures what is private in him. Live, this is what would make the operator feel read: the agent's model of him has been trained to land where people's own self-models were.
2. **Claude's words regulate the body.** The spoken draft is observed as the agent's own words (§6.4). When Claude says "I missed you", the self-model moves toward the states in which people say that. This is the only explicit, ablatable mechanism in the round for Barrett's conceptual act, and the Long-term goal's testbed question (fast subcortical versus conceptual) needs exactly this channel.
3. **Hierarchy matches the human timescales.** L4 switching modes give metastable episodes, and the γ loop gives Hesp-style mood momentum. Precision-as-attention with −∇U in the query is motivational salience inside inference.

**What it cannot express.**
- **The affective body is thin and mostly the wrong body.** Affect is defined as the content of interoceptive predictions about six variables: breath reserve, vocal load, startle, motor effort, rest and bond deficit (plus slots). Four of the six are conversational effort.
  - The "affective subspace" (the row space of ∂ĝ_intero/∂z) will therefore be dominated by talk load: who is out of breath, who has spoken long.
  - The design's own example ("where I am when my breath runs short and the startle is high") shows the risk. Regions found by E1 will pass "body dependence" by being turn-taking regimes.
  - Only the bond and startle carry affect in the sense of the notes.
- **Affiliation is one projection.** Intake is ⟨ê_sat, Δĉ^other⟩. ê_sat includes lowered F0 and slower rate, which are also how sadness sounds. A sad partner can feed the bond as if warm, and a warm partner with a flat voice can feed it less. "Sad but warm" collapses. Because ê_sat is defined as the agent's rendered face read back, its AU6 weight is ≈ 0, so the human-trained self-model's ability to read the cheek raise is thrown away at the one place it matters.
- **Attachment slots are a counting rule.** "≤ 4 slots, formed after 10 h of relieving intake from one person-code cluster" is a hand-written threshold, closer to K12's forbidden behaviour rules than to structure. There is no growth law, no decay of attachment, and no ungrafting.
- **The face is a mean prediction.** c_t = R⁻¹(ĝ_prop(z)) is the descending *prediction*. If it is a mean, the face regresses to an average listener, which is the bland face that makes avatars feel dead. Sampling is not specified.
- **Beliefs are Gaussian, with one mode switch per 5 s.** "Joking or hurt" is a widened Gaussian below L4 (self-admitted).
- **No anticipation in practice** (10-min horizon), and the setpoint is fixed by design, so no Lee, Chen and Tye adaptation.

**Scores.**

| C1 | C2 | C3 | C4 |
|---|---|---|---|
| 7 | 8 | 8 | 6 |

**C3 (novelty), reasons.**
- The cross-perspective free energy is new: no note shows a model whose first-person posterior teaches its own third-person inversion. It also exploits the one thing Seamless uniquely offers.
- Precision-as-attention with a need gradient in the query is a clean attention-level mechanism.

**C4 (trainability), reasons.**
- A 5-level hierarchical VAE at 30 Hz over 878 M perspective-frames, with semi-amortised refinement steps inside training. The refinement makes each step several forwards and backwards.
- Five-level KLs invite posterior collapse at the upper levels; KL balancing and free bits help.
- Mimi tokens from Kyutai's pipeline are unverified.
- Live: 16 policy rollouts of 20 L2 steps every 100 ms on a GPU shared with the renderer is tight but plausible.
- I expect 2× the stated hours.

### A4. The Living Learner

**What it is.** The state is a stack of meta-learned fast-weight MLP memories (moment, conversation, relationship, self), each regressing the agent's own embodied future. The rest of the state is:
- the optimiser state (momentum, gates, error);
- two-population need fields (accumulation A and satiety F over learned keys).

Needs act as the precision of the inner loss, a query bias, deficit-scaled FiLM on the readouts, replay tags, and a bounded draft value. Mood is the momentum matrix.

**Affective strengths.**
1. **Mood with aboutness.** Reading Titans' momentum as Eldar's mood, but as a matrix whose singular vectors pair a bodily direction with a kind of situation, is the most original affective idea in the round.
   - It gives content-specific mood: worse "with him, on this topic", unchanged elsewhere.
   - It gives several moods at once, about different things.
   - It gives mood-congruent memory as a consequence of the update.
   - Its ablation (scalar momentum) is well posed.
2. **Learning by living is the core, not an attachment.** The meta-objective is the continual-learning protocol itself, and the hand-over to a fixed consolidation rule beyond the meta-training horizon is honest.
3. **Liu–Dulac in form.** The A/F populations give the after-effect of a brief reunion and generalisation between people by key similarity: a close friend partly satisfies the need for an absent one.

**What it cannot express.**
- **Affect that is well predicted.** The affect space is built from surprise, momentum and plasticity. Contentment, secure attachment and calm warmth are predicted well, so error is small, momentum decays to zero, and the learner is quiet. These states appear only as the *absence* of signature, plus h and D. The richest positive states of a long relationship are where this design has the least to say.
- **The face, in training and live, is a mouth smile.** All Seamless faces, self and partner, are projected onto the avatar's row space (§1.2), "nearly one-dimensional" today. The model is trained on a corpus in which human faces have lost brows, eyes and cheeks. That is not only a live limit: what the population model learns about faces is mouth-only, and retraining is needed after D173.
- **Attachment does not form.** The bond leak runs on any absent *known* person's key, and a global floor leak runs on all known persons. Nothing makes the operator different from someone met once, except key similarity and history in level 3. A deficit should accrue to bonds, not to acquaintances.
- **The intake reader is IS-9's in a new form.** ι_bond = π·(Σ w_s⟨σ_s, ĉ⟩ + w_g gaze + w_w ω̂ − θ)₊ with fixed weights and an innate 0.2 cap on words: few variables, fixed weights. Nothing in it is learned by living except ω̂.
- **Contagion of state is weak.** The other pass is read-only. His affect reaches the agent's state only as his simulated surprise in the next key. "His sadness makes me sad" has no direct path.
- **The partner has no needs; there is no recursion; regions may be unlocatable in millions of floats** (all self-admitted).

**Scores.**

| C1 | C2 | C3 | C4 |
|---|---|---|---|
| 6 | 7 | 8 | 5 |

**C3 (novelty), reasons.** The matrix momentum as content-bearing mood, and needs as the precision of the learner's own loss, are both new.

**C4 (trainability), reasons.**
- Meta-gradients through Muon/Newton–Schulz inner steps and a differentiable night, at the stated 5–10 % MFU.
- I expect 2–4× the stated hours, and meta-training instability (VSML and GPICL's regimes) is a real risk.
- Live: the lightest of the four.

---

## 3. Scores, ranking and the two strongest

| | C1 express/learn | C2 goal fit | C3 novelty | C4 train/run | Sum |
|---|---|---|---|---|---|
| **A1** Dyadic Mirror World Model | 8 | 8 | 6 | 6 | **28** |
| **A3** Deep Self-Model | 7 | 8 | 8 | 6 | **29** |
| **A2** Homeostatic Energy Landscape | 7 | 7 | 8 | 5 | **27** |
| **A4** Living Learner | 6 | 7 | 8 | 5 | **26** |

**Ranking through my lens (C1 and C2 weighted first): A1, A3, A2, A4.** A3 has the higher sum on novelty. I still put A1 first, because it would feel more like an emotional partner live:
- its face samples human variability;
- its mirroring changes shape with the relationship;
- its affiliation reading handles the sad-but-warm and genuine-versus-polite cases.

A3's thin, talk-effort body puts its emotions at risk of being turn-taking regimes.

**The two strongest: A1 and A3.** They share a skeleton: a dyadic model of bodies in tied self/other weights, trained on both seats of Seamless, with fast weights and nightly consolidation. That is what the goal needs, because the partner is read through the agent's own dynamics and the agent's manner is learned through him. Each has a mechanism the other lacks:
- A1 has the better affiliation estimator, emergent mirroring and the sampled face;
- A3 has the cross-perspective gauge fix and Claude's words regulating the body.

A2 and A4 are weaker as wholes. Their best parts are the two most valuable donors in the round:
- **A2's need structure** is the best answer to "needs as structure, satiation a property of it";
- **A4's matrix momentum** is the best answer to mood.

---

## 4. Cross-breeds

1. **A3's cross-perspective KL into A1.** KL[sg(q_B^self(s_B)) ‖ q_A^other(s_B)] on A1's slow state, using the both-seat training A1 already does.
   - It fixes A1's free s^O gauge.
   - It makes mirror co-occupancy (test f) and ν^O meaningful.
   - It costs one extra pass.
2. **A2's need fields into both survivors**, in place of A1's scalar deficits and A3's six-variable body bond slot:
   - the multi-timescale per-channel bond field;
   - per-person attachment fields with an ω_j growth law;
   - the flat-bottomed, downward-closed V with the clip (n − R)₊;
   - allostatic satiety-set adaptation.

   It fixes:
   - quality-not-count;
   - the difference between a brief and a long absence;
   - attachment as structure rather than a counter or an EMA;
   - A3's hard 10-h slot rule.

   **Extension:** make the satiety-set adaptation two-sided, so chronic deficit moves it too (Lee, Chen and Tye).
3. **A4's two-population A/F form inside A2's fields.** Accumulation and satiety as separate populations within each channel × timescale coordinate. It adds the Liu–Dulac after-effect and generalisation between people by key, which A2's single field lacks.
4. **A4's matrix momentum into A1's LaCT person banks** (A1 already uses a momentum-carrying Muon step there), with the momentum's top singular triplets read as mood and carried overnight by a β_night. It adds content-bearing, multiple moods to A1. The scalar-momentum ablation transfers unchanged.
5. **A1's affiliation estimator into A3.** Use the reflected-prediction counterfactual, projected onto relief modes learned from the agent's own lived relief, in place of the single ⟨ê_sat, Δĉ⟩.
   - It fixes the sad-prosody confound.
   - It recovers AU6 in the reading.
   - It replaces a fixed form with one learned by living.
6. **A3's return path, made explicit and ablated in A1.** Claude's spoken draft observed as the agent's own words, with its own precision.
7. **A rule for both:** keep human-trained readers and human body coordinates in *training* and *reading*, as A1 and A3 do. Use the agent's own render-and-read loop only for the output adapter and for self-perception. A2's and A4's retargeting through the avatar's row space throws away the face's affective information for as long as D173 is open.
8. **New in both, from the shared blind spots:**
   - **an anticipatory term:** a predicted deficit over hours to days, bounded by the Laurençon ceiling, so parting can be felt while sated;
   - **a non-monotone bond utility,** with a surplus side, per Lee, Chen and Tye;
   - **a self–other coupling gain that is a function of attachment,** so it can grow and can be ungrafted.

---

## 5. What each survivor must fix in round B

### A1 (with the grafts above)

1. **Needs as structure.** Replace the dozen scalar deficits and the attachment EMA with A2-style multi-timescale bond and attachment fields. Keep F_need's deficit-gated gradient form on top of them.
2. **Fix the s^O gauge** with the cross-perspective KL, and make the slow state's bottleneck an information term aimed at need change and own-body futures, not a plain VAE KL. The Pang and Wu citation supports only the former.
3. **Show regions are not conversational regimes.** State how the need-dependence test (a) survives when Φ is trained on simulated needs run on people those needs did not drive, and what the agent's day-1 affect is if the learnable-g variant sends g to 0.
4. **Add anticipation, surplus, and bond-dependent self–other overlap,** with the bounds restated.
5. **Restate the training cost.** The nonlinear slow-state recurrence with ∇Φ inside cannot use the parallel scan, and the counterfactual intake targets are expensive. Give a sequential-unroll cost, or a parallelisable relaxation (for example ∇Φ evaluated one chunk late).

### A3 (with the grafts above)

1. **Widen the affective body.** Make the bond (and attachment) a structured field per A2 and A4. Either drop breath, vocal load and motor effort from what defines the "affective subspace", or show that the regions they create are not turn-taking regimes.
2. **Replace the single ê_sat projection** with a learned, multi-channel affiliation reading (A1's estimator), and show that a sad, attentive partner and a warm partner are distinguished.
3. **Remove the hard attachment-slot rule.** Give attachment a growth and decay law, and let it be ungrafted.
4. **Sample the face.** Specify a stochastic expressive readout, so the face does not regress to an average listener, and say where its variability comes from.
5. **Give the training plan an honest cost and a collapse plan:** the refinement steps inside training, posterior collapse across five levels, and the unverified Mimi tokens (fall back to prosody plus a released speech-token stream).

### If A2 is kept as the alternative core instead of A3

1. Read the self body back live (re-afference into z^s).
2. Give the expressive readout its own variability, not only Langevin noise at one temperature.
3. Train and read on human faces, not the avatar's row space.
4. Give the partner needs (z^o plus a simulated need field).
5. Show that the five-loss EBM run converges on a 20 % subset before any full run.
