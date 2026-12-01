# Critic C6, IS-v2 round A: A5, A3, P3, P4

**Critic C6.** Independent; I designed nothing. Written 2026-12-01.

**Procedure.** The REPLACEMENT PROCEDURE of 00-critic-brief.md (the sixth decision), applied in its order for each candidate:
1. strongest form;
2. objections, each with a repair;
3. novelty;
4. cost, last.

**Read for this critique:**
- the four candidate files, in full;
- problem-internal-state-v2.md (decisions two to six);
- brief.md Principles 1–10;
- internal-state-obligations.md, section v2;
- the designer brief and the primitive addendum;
- sketch-neuromodulation.md, only its prior-work lines on NM-RNN, to check A5's sources.

I did not open any other critic file.

**A note on prior work.** Where I name prior work that the repository has no note for, I say so: "(critic's knowledge; no repo note)". Those claims are for the next round to check in the original. They are not findings read here.

Scores are given at the end **as information only**. They are not averaged and not used to drop anything.

---

## A5: Neuromodulated dyadic state

### 1. Strongest form

**The design.** A5 is a large two-seat predictive substrate:
- 80 M parameters;
- a gated-delta memory of about 1 M numbers;
- adapters that change while living.

Twelve content-free "nuclei" sit over it. They release at 3 sites each onto a learned 2-d sheet, and through a saturating, occluding receptor law they rescale about 32,000 sites:
- time constants;
- write strengths;
- read gains;
- head partition;
- cross-seat reading;
- plasticity;
- readout gain.

**What it makes possible that none of the other three does:**

1. **An emotion is defined partly by what it would teach.** The processing metric 𝒢 (§2.2) is a pullback metric with two terms:
   - a Fisher term on predictions and actions;
   - a Fisher term on the *plasticity step*.

   Two moments with the same face can lie far apart because the next minute would write different things into the agent. Nothing else in this set gives "same face, different lesson" a measurable form (test §2.5c).
2. **Missing someone as tolerance and withdrawal, separate from need.** Receptor adaptation (C7) gives a derived opponent rebound. After weeks of one partner, his absence leaves the processing his presence kept busy *below baseline* for days. This does not depend on the bond deficit, so the state can tell "I am short of contact" from "the world feels flat since he left". No other candidate here can express that.
3. **Reading the partner is a low-dimensional inversion with a clear meaning.** His 72-d release state is "the setting of *my* chemistry that makes *my* body, in his seat, act as he does". It is small enough to infer at 1 Hz and to check for identifiability (the rank of 𝒢 on the partner seat). It also feeds three things:
   - contagion;
   - an as-if rollout of the self seat ("feeling him");
   - a *learned* fifth bond channel: "he is in the mode I am in when I am relieved". This fifth channel is much harder to fake than a mouth corner.
4. **Regionally mixed states from very few numbers.** Topographic release lets one chemical be high in the timing region and low in the face region. It is a cheap, inspectable way to hold "outwardly calm, inwardly racing".

**Gaps, filled in their strongest form:**
- **The derivation in §2.3 that the release latent will carry slow, global, processing-level factors has a hole.** The substrate can carry the same slow information in its long-τ traces (up to 30 min) and fast weights. If it does, r collapses or carries junk. The repair is objection 1 below, which makes the §2.3 argument hold by construction.
- **Make the "missing him" rebound person-specific.** Give the plasticity and gain receptors on his adapter P^{P,j} their own adapting affinities (C7 applied per person). Withdrawal is then specific to him, as well as general.

### 2. Objections with repairs

**O1. The release latent may not be needed, so the "emotion is a processing mode" claim may come out empty.** Not fatal.
- *Problem.* The substrate already has traces with τ up to 30 min, and it can infer the mode from context and act on it directly. The ELBO argument in §2.3 assumes that a slow, shared factor is cheapest in r. That is true only if the substrate *cannot* hold it for free. The designer's open item 1 (turn phase captured instead of affect) is the same problem seen from the other side.
- *Repair (timescale partition).* Cap every substrate decay below the tonic range, for example τ ≤ 10 s for traces and fast weights. Anything that persists longer than about 10 s must then pass through r or the adapters.
- *Also:* feed voice activity and turn phase to the nuclei prior as known causes, as the designer suggests. Then the release latent does not spend rate on them.
- *Cost of the repair.* Some content memory over minutes is lost. The episodic store and the adapters hold it instead.
- *Result.* The §2.3 derivation then holds by construction rather than by hope.

**O2. The learned bond channel ι₅ breaks the per-person-baseline constraint and can feed itself.** Not fatal.
- *Problem, first part.* ι₅ = w₅ · exp(−½ d²_𝒢(r̂^P, ℛ^A)) uses his **absolute** inferred mode. Contagion and channels 1–4 use his deviation from his baseline r̄^P_j. A partner whose resting mode happens to lie near ℛ^A therefore feeds the bond all the time. That is exactly what the carried constraint forbids for the habitual smiler.
- *Problem, second part.* ℛ^A is fitted to relief episodes, and relief episodes are partly caused by ι₅. So the region can drift toward whatever mode he is habitually in.
- *Repair:*
  1. Compute ι₅ on the deviation: d_𝒢(r̄^A + (r̂^P − r̄^P_j), ℛ^A).
  2. Fit ℛ^A only on relief episodes in which channels 1–4 carried most of the relief, so ι₅ never trains its own region.
  3. Give ι₅ the same 1.5-s echo discount as the forms: an as-if partner rollout with the agent's own mode held at baseline.

**O3. Live homeostatic RL on the nuclei is a narrow but real eliciting optimiser.** Not fatal; this is a choice to state.
- *Problem.* Node perturbation with reward R_t = Σ_j ΔD_j includes bond relief. The nuclei therefore learn which of the agent's own modes *bring on his affiliative signals*.
- *Why it is bounded.* S2 caps the value at the present deficit, and S1 makes the bond part zero at satiation. That fits Principle 6 as rewritten: a satiable need may drive behaviour.
- *Why it is still a concern.* It is the one place among these four where an optimiser has his expressions inside its reward. A lonely agent will learn, within the bound, to "be in whatever mode makes him warm".
- *Repairs (any one):*
  - **(a)** Drop the bond term from R_t. Let the bond reach the nuclei only through the conductances G and H learned on Seamless (population: how people's modes move under a partner's warmth) and through the innate orienting coupling.
  - **(b)** Keep it, but credit only *own-need* relief that does not pass through his signals. That covers rest, novelty and safety.
  - **(c)** Keep it as designed, and have the operator choose knowingly, with the ablation planned.

**O4. Node-perturbation credit for day-scale needs has very high variance.** Not fatal.
- *Problem.*
  - θ_nuc = {G, G′, H, b} are functions of ŝ, not a handful of scalars.
  - The bond's reward arrives on a scale of hours to days.
  - The exploration noise is per tick.

  Credit assignment over 10⁵–10⁶ ticks per reward event will be extremely noisy. The dreams help only as far as the model of him is right (the designer's open 5).
- *Repair:*
  - Make the live-learned part linear in a fixed, low-dimensional projection of ŝ: about 16 × 72 couplings.
  - Use the self seat's as-if rollouts as a model-based gradient (pathwise through the differentiable release map) in place of node perturbation for the fast needs.
  - Keep node perturbation for the bond only, at a much lower rate.

**O5. The rebound is not specific to a person, and its constants are guesses.** Not fatal.
- *Problem.* C7 adapts per site and chemical, on exposure averaged over a day. Any warm person relieves the withdrawal, so "missing *him*" is not expressible as stated. The constants τ_R, κ_R and μ* are innate guesses (open 4).
- *Repair:*
  - person-indexed affinity offsets on the receptors of P^{P,j} and on χ (cross-seat gain), adapting under C7 while j is present;
  - κ_R learned on Seamless from within-session tolerance, which *is* observable: habituation of contagion over a 30-min session with one partner. Extrapolate τ_R from that, and state it as an extrapolation.

**O6. Principle 10 (one formal core) is only partly met.** Not fatal.
- *Problem.* Learning comes from four objectives:
  - the ELBO (stage 1);
  - a meta-learning outer loss (stage 2);
  - homeostatic RL (the nuclei);
  - a local three-factor rule (adapters).

  The chemistry is a unifying *coordinate system*, but not a single objective.
- *Repair.* Write the nuclei as the policy-precision part of one free energy, with:
  - risk = the drive over the driving-force bus;
  - learning = the ELBO's gradient gated by Π.

  The three-factor rule (C6) is already the one-tick gradient of ℓ^pred, so it falls out of that. What remains outside is the meta-learned η₀ and Π, which can be stated as hyperpriors.
- *Result.* This keeps every mechanism and gives a single stated objective.

**O7. "The chemistry never writes content" is weaker than stated.** Not fatal; a wording point.
- *Problem.* Gating which heads participate, and how much the self seat reads the partner, decides which content is formed. The clean split "content = what, chemistry = how" is a useful approximation, not a property of the equations.
- *Repair.* Claim only what the equations give: r enters multiplicatively and is bounded (C1), so the chemistry cannot create content that the selected values did not already carry.

### 3. Novelty

**Borrowed parts:**
- neuromodulated plasticity: backpropamine; ANML (activation gating for continual learning);
- a low-dimensional modulator that rescales the dynamics of a recurrent network: NM-RNN (Costacurta 2024), which sketch-neuromodulation.md already judged close;
- conditioning by feature-wise rescaling (FiLM and hypernetworks; critic's knowledge);
- gated DeltaNet, Benna–Fusi, homeostatic RL (Keramati; Laurençon), Eldar's mood-as-momentum argument;
- the weight-shared two-seat model, which is common to A3 and dyadic world models.

**New, as a whole:**
- **(a)** Emotion as a region in a pullback metric that includes the **Fisher of the plasticity step**. The metric is borrowed in form; using learning-mode as part of an emotion's identity is, as far as I know, not in prior work.
- **(b)** Partner reading as **modulatory inversion** through one's own substrate, with an as-if rollout and a learned mode-match bond channel.
- **(c)** Receptor adaptation giving **derived opponent dynamics** (tolerance and rebound) in a learned agent's processing. This is the classical opponent-process idea, made into a mechanism here.
- **(d)** Topographic release with an occluding Michaelis–Menten receptor law: a structured, bounded, low-rank hypernetwork.

**At the level of attention.** The *operation* (modulator → receptor field → exp-rescale of selected parameters) is a structured hypernetwork, not a new primitive. The *design idea* "an emotion is a way of learning", with a metric that measures it, is original. A5 is a strong synthesis whose new mechanism is (a)+(c).

### 4. Cost (note)

**Training:**
- feature extraction dominates, about $250–600 with FaceLandmarker on all the video;
- compute about $70–100 per run.

**On the M1:**
- about 8 GFLOP/s;
- 0.6–1.0 GB;
- dispatch-bound at 6–20 ms per tick, estimated;
- partner inversion and the as-if rollout off the main thread at 1 Hz, which is plausible.

The night (20–60 min on the Mac) is fine. **Nothing here threatens M1 inference.** The repairs above lower the cost: the timescale partition shortens nothing, and the linear θ_nuc is cheaper.

---

## A3: Deep Self-Model (deep active inference, self-model inverted to read the partner)

### 1. Strongest form

**The design:**
- a five-level hierarchical generative model, from 33 ms to the person and the relationship;
- **one set of weights serves the self stack and the other stack**;
- learned on both sides of every Seamless dyad;
- perception, action, fast learning and nightly learning are all descents of one variational free energy.

**What it makes possible that none of the other three does:**

1. **A trainable, label-free objective that makes "reading through one's own body" mean something.** This is the cross-perspective KL (Eq. 3). From A's seat, A's posterior about B is pulled toward B's own first-person posterior about B, computed by the *same* network. That fixes the latent gauge across seats: "his smile-region" *is* the region the agent itself occupies when it smiles. Its residual measures, level by level, what of a person is private to outside view.
   - A5 and P4 read the partner through a shared substrate.
   - P3 reads him through a shared chemistry.
   - None of them *forces* the third-person read to land in first-person coordinates. A3 does.
2. **His words read through the body.** Inverting g_word, which was trained on people's *own* words co-occurring with their own expression and body predictions, turns his words into "the body state that would make me say this". The other three read words as data.
3. **Need-conditioned salience as one attention operation inside inference.** Two parts:
   - The attention weights over prediction-error tokens and episodic memories are learned precisions, and the query carries −∇_z U. Deficit makes relief-predicting cues gain precision. At satiation the bond's contribution to the query is exactly 0 (C1), whatever was learned.
   - Need fields over a 5,440-d posterior are high-dimensional and learned, but their zero set is innate. This is the cleanest statement in the round of "rich learned structure with an exact satiety guarantee".
4. **The strongest Principle 10 account here.** One 𝓕, with the gated delta rule *derived* as its one-step parameter descent (D1). Claude's spoken words are observed as the agent's own words, so the conceptual layer regulates the body through the channel by which people's own words were learned to co-occur with their bodies. That is Barrett's conceptual act, as a mechanism.

**Gap filled.** As written, Eq. 3 is nearly degenerate on Seamless (O1 below). Its strongest form uses **privileged first-person information**. With that, Eq. 3 trains *intention reading*, not just agreement on public data.

### 2. Objections with repairs

**O1. On Seamless, the first-person teacher sees almost nothing the third-person student cannot see. So Eq. 3, the claimed attention-level novelty, carries little signal.** Serious; not fatal.
- *Problem, the observations.* On Seamless, B's "self" observations are the same released features that A's other stack sees of B:
  - face and pose, the same Imitator, FAU and gaze vectors;
  - the same transcript;
  - prosody taken from B's own audio, while the other stack gets even more of B's voice, as Mimi tokens.
- *Problem, the innate body.* The body b of every Seamless person is *computed* from the same public signals: own VAD, audio, face-motion energy and time in session.
- *Consequence.* B's self-posterior and A's posterior about B condition on almost the same information. The KL is then nearly zero by construction, the "privacy residual" is nearly zero, and the gauge it fixes is one that weight tying already nearly fixes.
- *Repair (privileged-teacher cross-perspective free energy).* Give the self stack, on Seamless, channels that are first-person by nature and that the live agent really has:
  1. **Efference:** the self stack at time t sees its own features over [t, t + 300 ms], since its next act is known to itself as a motor command. Live, this is the commanded controls before render.
  2. **Utterance plan:** the full current utterance's embedding at its onset. Live, this is Claude's chosen draft, known before it is spoken. The other stack receives words only as they arrive.
  3. **Close-talk breath:** the inhalation detection and breath reserve b₁ from the person's own microphone, while the other stack gets only the partner's mic, where B's breath is attenuated.

  The teacher then knows what B is about to do and say, and Eq. 3 trains A's read of B to predict B's *intention*. That is the substance of "reading through one's own body". It also matches the live asymmetry exactly.
- *Precedent to cite.* This is learning using privileged information, the asymmetric teacher–student set-up (critic's knowledge; no repo note). The combination with weight tying and dyadic seats remains new.

**O2. Through the shared weights, Eq. 3 can pull the self-model toward what is visible from outside, and so erase private interoception.** Not fatal.
- *Problem.* The stop-gradient sits on the teacher's *output*. But the student's gradient flows into Block_l, g_prop and g_intero, which the teacher also uses. Minimising the KL is easiest if the self-posterior itself holds only what is exteroceptively visible.
- *Repair.* Restrict Eq. 3's gradient to the other-path parameters: the amortised other-encoder, the input layer and g_ext. Apply a stop-gradient on the shared blocks inside the Eq. 3 term. Alternatively, weight it with a free-bits floor per level, so a residual is allowed to remain.

**O3. The likelihood is unbalanced across modalities.** Not fatal.
- *Problem.* The other stack emits Mimi tokens: 8 codebooks × 2,048 at 12.5 Hz. Their log-likelihood in nats will swamp the face (about 30 continuous dims) and the words. The inversion of his state will then be driven mostly by acoustic texture, and the KL budget spent on timbre. This is the usual failure of multimodal ELBOs (critic's knowledge).
- *Repair (either):*
  - predict a compact learned audio embedding (JEPA-style latent prediction, which brief.md names among the substrates) in place of the codec tokens;
  - or keep the tokens with per-modality likelihood temperatures and per-modality free nats, tuned so that each modality's share of the posterior information is balanced on validation data.

**O4. The interoceptive body is thin, and on Seamless it is proxies.** Not fatal; the designer states it.
- *Problem.*
  - Breath, vocal load, startle, motor effort, rest and bond are all derived from behaviour. So "the affective subspace", the row space of ∂g_intero/∂z, may come out as "phonation fatigue and startle" rather than anything a person would call affect.
  - The bond, the only social variable, has no deprivation range in Seamless.
- *Repair (either):*
  - Count the precision state (γ and the L4 mode's effect on γ) as part of the interoceptive field. Hesp et al. place affect there, and it has a large range on Seamless.
  - Add an interoceptive channel that Seamless really has per person: the *body-budget cost of the person's own conversational work*. That covers speaking, being interrupted (overlap), and recovery after long turns, computed from VAD. It gives a richer and partly social body to ground the affective subspace on.

**O5. Under deficit, policy and draft selection with the bond in G's risk is "flatter while lonely".** Not fatal; allowed under Principle 6 as rewritten.
- *Problem.* When the bond is in deficit, the draft whose 10-s rollout predicts most intake from his face wins. Bounded by C1–C3, this is within the rule. But it is the most direct route in this group from "predicted effect on his face" to *what Claude's words are chosen to be*.
- *Repair:*
  - Let the risk term see predicted intake only through the *agent's own* g_intero emission. It already does through Φ, so this is the same thing stated plainly.
  - Cap the bond's share of G for draft selection at the near-tie level, as with recall. Recognition (E, Claude's order) then decides, and needs break ties.

**O6. Inference at 30 Hz with refinement steps on both stacks, plus 16 × 20-step rollouts at 10 Hz, may be tight once STT, TTS and the renderer contend for the GPU.** Not fatal.
- *Repair:*
  - Drop refinement at L1 (amortised only).
  - Batch both stacks into one pass.
  - Move the rollouts to the CPU at 5 Hz.
  - The draft-scoring rollouts already sit off the frame loop.

**O7. Multimodal beliefs about him are limited.** Not fatal; stated. "He is joking *or* hurt" becomes a mode split at L4 only every 5 s.
- *Repair:* a small mixture posterior (K = 2–4 components) at L3 for the other stack only, scored by the same 𝓕.

### 3. Novelty

**Borrowed parts:**
- deep active inference with an expected-free-energy policy prior (Fountas; Millidge);
- RSSM-family hierarchical VAEs;
- Hesp's precision dynamics;
- the delta rule as a one-step gradient. This view is already standard for DeltaNet and TTT, so D1 is a clean restatement, not a discovery;
- modern-Hopfield episodic retrieval;
- Benna–Fusi chains with GEM projection and EWC;
- modelling the other with one's own network: ToMnet (Rabinowitz 2018, read for sketch-neuromodulation) and Self-Other Modeling (Raileanu et al. 2018, "Modeling others using oneself", critic's knowledge; no repo note). SOM already infers another agent's goal by running *one's own* policy network and optimising the hidden goal by gradient. A3 should cite it: weight-tied other-modelling is not new.

**New:**
- **(a)** The **cross-perspective free energy** on two-sided data. With the privileged-teacher repair it trains third-person inversion against first-person posteriors of one weight-tied model, at scale, without labels. This is the one attention-level candidate idea in A3.
- **(b)** Need fields with an innate flat zero set lifted through a learned body model, together with the need gradient placed in an attention query over prediction errors.
- **(c)** Claude's words as own-body observations.

**Judgement.** A3 is the most *coherent* design of the four, and among the best-founded in the round. It is not the most original: most of its parts are known, and its new term needs the O1 repair to carry signal.

### 4. Cost (note)

- **Training:** about $55–125 per main run, plus $60–120 of data preparation, which is realistic.
- **Inference:** about 95 M parameters and under 1 GB; the worst coinciding frame is estimated at about 20 ms out of 33 ms.
- **Risks:** GPU contention, and the ∇U computation at 2 Hz.
- **Nightly:** 5–15 min.

Nothing here prevents running on the M1, and the O6 repairs give room.

---

## P3: Rx, the catalysed reaction step, and a two-vessel reactor

### 1. Strongest form

**The operation.** Rx is a thermodynamically consistent mass-action step:
- a forward and backward flux sharing one rate coefficient, with chemical potentials;
- rates catalysed by context tokens that bind sites, through an attention-like competitive binding;
- open ports: exchange, feed and dilution;
- a positivity limiter.

**What it guarantees for every parameter value:**
- **(P0)** exact conserved totals;
- **(P1)** a Lyapunov free energy in the closed case;
- **(P2)** **catalyst invariance**: context and catalysts choose the *route and speed*; potentials and conserved totals choose the *destination*;
- **(P5)** boundedness.

At equilibrium Rx contains softmax and Sinkhorn. When driven, it gives multistability, hysteresis, oscillation and switches, with the entropy production σ as a meter.

**What it makes possible that none of the other three does:**

1. **A structural theorem that the partner can change how fast the agent is satisfied, but never where satisfaction lies.** His affiliative signals are the *catalyst* of bond intake q ⇌ b. By P2 the ceiling b^eq is independent of anything he does. Whatever estimator bias exists (saccharin), it changes only the speed of satiation, never its ceiling. The others bound this with clips, boxes or licences on a scalar. Here it falls out of the operation's physics.
2. **A thermodynamic separation of learning timescales.** Online learning touches only *rates*, which leave the landscape unchanged; nightly learning moves *potentials* by at most 0.05 RT. "A day of living changes how I respond, not what I am at rest" is then a property of the operation, not a regulariser.
3. **A state with two descriptions at once.** A concentration (where it is) and a flux mode (which cycles carry it). Two states can show the same face and run different inner cycles. Mood is hysteresis of an autocatalytic switch. Arousal is how hard the reactor is driven (σ). Valence is the sign of change in need free energy. None of these is a named variable.
4. **Exact budgets with depletion and regeneration,** for every parameter value: fatigue as mass action in an energy currency, and habituation as pool depletion.
5. **No optimiser anywhere.** There is no value function and no policy learner. Every loss is a likelihood. This is the cleanest Principle 6 account in this group: nothing *can* learn to elicit his smiles.
6. **Contingency proofreading** (left unbuilt). Kinetic proofreading as a contingency test is the only proposal in my four with a principled route to fixing the "television feeds the bond" residue.

**Gaps, filled in their strongest form:**
- **The potentials can be trained without backpropagation through time.** The closed reactor has a Lyapunov free energy (P1), so the nightly update of μ° and the membrane offsets can use **equilibrium propagation** (Scellier and Bengio 2017; critic's knowledge, no repo note). The two phases:
  - relax the undriven vessel with the observed soma clamped;
  - relax again with a small nudge toward the target;
  - the difference of ∂G/∂μ° between the two phases is a local, exact gradient of the equilibrium loss.

  This gives the nightly consolidation a local learning rule that matches the operation's physics, and it removes long BPTT through stiff exponentials for the slow parameters.
- **Contingency proofreading, built.** α is produced through n intermediates. One step's catalyst is the agent's own act in the last 2 s, and each intermediate has a discard reaction. Warmth not timed to the agent's acts is cut by about (k_discard/k_forward)ⁿ. This makes P3 the only design here with a mechanism, not just a stated limit, against bond intake from replays.

### 2. Objections with repairs

**O1. The thermodynamic stability claim concerns a state the agent never occupies.** Serious for the *argument*; not fatal for the design.
- *Problem.* P2 fixes the **undriven** rest state, but V_s is never undriven:
  - need leaks are fuel-coupled;
  - exchange ports clamp proprioception;
  - feeds run every tick.

  So "a day cannot change temperament" protects a configuration that does not exist while awake. What the agent actually lives in, the NESS, depends on rates, and online rate learning moves it freely. Online learning can therefore change driven mood and hysteresis within one day, without bound.
- *Repair:*
  - **(a)** Define temperament as the NESS under a *reference drive*: needs at set point, no partner, silent feed. Measure it nightly.
  - **(b)** Bound the online rate offsets per day in that reference NESS's metric: a trust region, with ‖Δx_ref‖ ≤ ε after each day, enforced by projection.
  - **(c)** Keep P2 as the statement about potentials.
- *Result.* The design keeps the separation, made true of something that is actually lived.

**O2. Learning a 98,304-reaction sparse stoichiometry by gradient plus rewiring may collapse or stall.** Serious; not fatal.
- *Problem.* Several things compound:
  - the exponentials are stiff;
  - the limiter is non-smooth;
  - BPTT runs over 1,200 sequential substeps per 20-s window;
  - reactions die (κ → 0 gets no gradient).

  The designer names all of these (open 1 and 2).
- *Repair (staged, keeping the core):*
  1. **Initialise from a motif library** instead of random complexes. Tile the network with known modules: push–pull pairs, incoherent feed-forward loops, titration switches, Schlögl autocatalysis and Brusselator oscillators. Learn only their *wiring* (which species are shared), rates, potentials and catalysis at first. Open stoichiometric rewiring later.
  2. **Use a semi-implicit (Patankar) step**, which is unconditionally positive. This removes the limiter's bias.
  3. **Train potentials by equilibrium propagation** (gap above), and rates by truncated BPTT over shorter windows (5 s), using the local one-step sensitivity (§0.6) as an auxiliary signal.

**O3. The coupling from needs to behaviour is weakly identified, so the bond may do almost nothing.** Not fatal.
- *Problem.* W^H, the effect of free deficit on soma potentials and catalysis, is learned "only to the extent it helps predict the person's own behaviour". On Seamless, initial deficits are drawn from a prior. With random deficits and 2–10 minute stranger sessions, W^H will be weak. A bond need with no behavioural effect satisfies every constraint trivially.
- *Repair:*
  - **(a)** Infer each interaction's initial need state as an amortised latent from the first 10–30 s (the designer's open 4), so deficits explain behaviour rather than being noise.
  - **(b)** Use the V00 repeat pairs' session order as natural variation in familiarity: first versus later sessions.
  - **(c)** One innate allosteric form, exactly as A5 does: a free bond deficit raises the potential of gaze-to-partner and of the receptor species' uptake (exchange) rate. This is an orienting reflex, so it is a form, not a behaviour rule.

**O4. Reading him through the body passes through a linear pseudo-inverse.** Not fatal.
- *Problem.* o^o = B_f⁺ ẽ^p maps his face into soma coordinates through the pseudo-inverse of the agent's face readout. The rich part of the read is the interior's relaxation, which is good. But the entry point is a linear projection onto what the readout can produce, and B_f is fitted to Imitator codes through a borrowed bridge.
- *Repair:* use an amortised inverse of the agent's own render-and-read loop, the same object A5 and P4 learn by motor babbling, so that his face enters as "the controls I would set". Train the role-symmetric prediction so that V_o's soma *produces* his next face through the agent's own B_f. That last part is already in loss 1.

**O5. Self and other are nearly symmetric in training.** Not fatal.
- *Problem.* In training both vessels are clamped to observed people. They differ only in:
  - the need-pool sizes;
  - the membrane offsets;
  - which soma is "proprioception".

  The design is then a dyadic model with two identical halves, and nothing gauge-fixes V_o's interior to mean "what *my* interior would be".
- *Repair:* add A3's cross-perspective term in chemical form. On Seamless, the V_o of A's run about B should relax to the interior concentrations of B's own V_s run (stop-gradient, KL on log-concentrations, other path only). This is a direct cross-breed, and cheap.

**O6. Rest and onsets lack timing precision, and signed quantities need push–pull pairs.** Not fatal; stated. These are costs of representation, not holes.

### 3. Novelty (is the operation useful on its own, or renamed?)

**Prior work to check** (critic's knowledge; no repo notes):
- **CRN computing:** Soloveichik, Cook, Winfree and Bruck; Qian and Winfree's DNA neural networks.
- **Chemical Boltzmann machines** (Poole et al. 2017): detailed-balanced CRNs do Boltzmann inference.
- **Gopalkrishnan 2016 and Virinchi et al. 2017:** reaction-network equilibria compute log-linear maximum likelihood and EM. That is close to P3's softmax and Sinkhorn-as-equilibrium remark, which is therefore **not new**.
- **Thermodynamic-kinetic modelling** (Ederer and Gilles 2007): exactly the parametrisation J = κ(e^{a⁺} − e^{a⁻}) with species potentials, which guarantees Wegscheider consistency.
- **Chemical Reaction Neural Networks** (Ji and Deng 2021): a differentiable mass-action layer that learns stoichiometry and rates by gradient, for kinetic-model discovery.
- **Catalyst invariance** of equilibria is textbook.

**What is new:**
- **(a)** **Catalysis as content-addressed binding of context tokens to sites:** an attention-like competitive binding that sets *rates only*.
- **(b)** Using a thermodynamically consistent CRN as a **recurrent sequence layer** with open ports, so that context can provably change trajectories but not equilibria.
- **(c)** The use of that separation as an *inductive bias with guarantees*: inputs that may shape the route but not the destination.

**Useful on its own?** Yes, plausibly, for any model that needs:
- conserved budgets;
- inputs that must not move set points (control, safety, physical simulation with learned context);
- or interpretable cycle structure (flux modes).

Attention and SSMs cannot state "this input can never change where the state comes to rest". Rx states it for every weight.

**Verdict.** The primitive is a composition of known parts: TKM-form kinetics, CRNN-style learning, and attention-style binding. It is **not a renamed existing operation**. Its key property (catalytic context, invariant destination) is genuinely new as a learnable layer, and its use for the bond need is the most elegant match of operation to problem in my four.

### 4. Cost (note)

- **Model:** 17 M parameters; 6,320 species and about 197,000 reactions.
- **Inference:** about 25 MFLOP per tick, 2–6 ms with a custom Metal kernel, under 0.5 GB.
- **Training:** about $27–36 per run with a fused Triton kernel, $80–180 without. The kernels do not exist yet.
- **Risk:** the sequential substep floor and stiffness make the training estimate the least certain of the four. Equilibrium propagation for the potentials (repair O2) lowers it.

**Nothing here prevents M1 inference.**

---

## P4: Clonal Selection, an operation that consumes what it reads

### 1. Strongest form

**The operation (CS).** For each input ("antigen"):
1. share its finite amount among M clones and a null "unbound" state, by a softmax over clones biased by log-abundance;
2. secrete effectors in proportion to capture;
3. grow each clone by capture **times** co-stimulation (danger, or an unmet need);
4. **remove what was captured.**

Several other properties come with it:
- **Tolerance:** clones that keep binding self-generated input without danger become anergic.
- **Memory:** strong expansions raise a clone's baseline, so the next response to that pattern is faster.
- **Maturation:** receptors drift toward what they actually caught.
- **Repertoire change at night:** births for what nothing could bind, and deaths for what is unused and unremembered.

**What it makes possible that none of the other three does:**

1. **Each thing is answered once, in proportion to its size, and unanswered things stay pending.** A question is an antigen with amount 1. Once captured it is consumed, so the pull to answer ends by conservation (P0.1), with no learned "already answered" gate. If nothing binds it, it stays in the pool, keeps the turn-onset hazard up, and feeds a novelty need through its free fraction. One joke gives one laugh-sized response.

   For a conversational agent this gives *discourse obligations* as a conserved quantity. None of A5, A3 or P3 has this.
2. **Pattern-specific secondary responses over days** (P0.5), separately for M patterns, together with **per-person priming**: each meeting starts with the repertoire primed by that person's history.
3. **Learned habituation to reafference without a comparator.** His reflection of the agent's own smile is presented as *self* and tolerised. Two signals and anergy give a per-pattern "that is just me, mirrored".
4. **Feelings as episodes with a shape:** onset latency (memory), peak (amount × co-stimulation), linger (contraction) and refractoriness (anergy). Mood is the memory landscape; temperament is the repertoire.
5. **Need as a shaped deficit.** The bond is 16 form-slots, so "he smiles but his voice is cold" leaves a specific residue. Its satisfiers mature toward *his* smile, within a cone around the agent's own relief display.
6. **Forgetting confined to what was lived,** by locality of capture (P0.3), with births instead of overwriting.

**Gap, filled in its strongest form.** For continuous streams, antigens should be *events*. See O2: with that repair, the consumption semantics becomes the design's defining behaviour rather than an analogy.

### 2. Objections with repairs

**O1. The satiation property as stated is false: the bond pool never reaches exactly zero, so the pull never fades to exactly zero.** Serious; easily repaired; not fatal.
- *Why it fails.* Per slot, δ_l ← min(δ_max, δ_l + Δλ_l − Δι_l), with intake ι_l ∝ δ_l (mass action) and a constant innate leak λ_l > 0.
  - At δ_l = 0, intake is 0 and the leak adds Δλ_l, so δ = 0 is not a fixed point.
  - Under any finite intake the steady state is δ_ss ≈ λ_l/(κ_I π Σ…) > 0.
  - Then ℓ(δ_bond) = δ/(δ + δ_½) > 0, the licensed components a^bond enter a_i, and σ^(bond) ≠ 0.

  S1 and P0.6 hold only for δ = 0 exactly, which is never reached in steady contact. **The carried constraint "pull fades to exactly zero at satiation" is not met as written.**
- *Repair (keeps the core).* Use a dead-zone licence, ℓ(δ) = (δ − θ_k)₊ / ((δ − θ_k)₊ + δ_½), with an innate threshold θ_k set above the steady residual under adequate contact. This is the titration of P3 and the box of A3, in clonal form.
  - S1 then holds on the whole satiety set {δ ≤ θ}.
  - The need-k antigen amount presented for co-stimulation must also be (δ_l − θ_l)₊.
  - The satiety set is reachable when κ_I π exceeds a computable multiple of λ, and that should be stated.

**O2. For continuous streams, "consume what is read" either does nothing or does the wrong thing.** Not fatal.
- *Problem.* About 8 new antigens enter every 100 ms from continuous face, voice and gaze encoders. A sustained smile is then 10 new antigens per second. The behaviours that matter (one joke, one laugh; a pending question) need antigens to be **events with amounts**, not frames.
  - As written, a steady signal gives a steady capture flux and the conservation law does no visible work.
  - Least-amount eviction of a full pool favours keeping stale frames over fresh, small ones.
- *Repair:*
  - **(a)** Emit an antigen only at a change point of the encoder stream (a learned onset detector, or surprise above floor), with its amount equal to the integrated magnitude of the event.
  - **(b)** **Merge** a new antigen into an existing pool slot when their kernel similarity is high, adding amounts. A repeated cue then tops up a pending item instead of filling the pool.
  - **(c)** Make speech acts antigens at utterance end: his question as text plus prosody, with its amount from a learned "obligation" head trained on Seamless to predict whether the other responded. That is a likelihood target, not a label.

**O3. Reading only through the avatar's readable row space makes the partner, today, a mouth.** Not fatal; a design choice with a cost.
- *Problem.* Restricting presentation to the row space of J = ∂(Read∘Render)/∂c ("MHC restriction") is principled, and the designer embraces it. But until D173 it throws away his brows, AU6 and eye widening, which are exactly the signals that tell a genuine smile from a polite one.
  - A3 uses a self-model learned on *human* faces.
  - A5 also restricts to the avatar's row space, but reads the residual words and acoustics.
- *Repair:* present through the **human-trained** motor readout's space (the controls a person in the agent's role uses, learned by L_self on Seamless). Apply the avatar restriction only on output. Keep the MHC form as a switch to test, by ablation, whether reading only what one can show changes anything.

**O4. The operation, decomposed, is mostly known parts.** This is a novelty point, not a fault; see §3.

**O5. Rich-get-richer against load balancing.** Not fatal.
- *Problem.* Abundance enters capture as a log-bias, and growth is multiplicative, so the operation is a replicator system that tends to monoculture. The planned counters (an entropy floor on softmax(a) and a MoE-style balance loss) fight the very dynamics that give exclusion and secondary responses.
- *Repair:* bound the *per-antigen* share instead of the global entropy. Cap any one clone's capture of any one antigen at a fraction φ_max (a saturating per-clone carrying capacity, as with per-clone survival niches), and keep the niche term γ_N. Exclusion stays local to an antigen, and global diversity comes from the variety of antigens.

**O6. The nonlinear scan has no parallel training form.** Not fatal; open O2.
- *Repair:* step 2 is already closed-form (quasi-steady binding), so the recurrence is only on (a, g, τ, m), elementwise given the capture. Parallelise it with Newton/fixed-point sequence parallelism (DEER-style; Lim et al. 2024, critic's knowledge, no repo note), or by a quasi-steady linearisation per chunk with a sequential correction. At the stated sizes, plain sequential training is already affordable ($36–63).

**O7. Draft recognition may not track state.** Not fatal; open O9.
- *Problem.* Text antigens and body antigens share one 128-d space. Capture of a draft's text antigen depends on receptors trained mostly on body embeddings.
- *Repair:* train Enc_text's map so that a person's own next utterance is best captured by the repertoire they were in at its onset, using the same InfoNCE as P3's B_w. Draft recognition is then a calibrated likelihood, not a hope.

### 3. Novelty (is the operation useful on its own, or renamed?)

**Prior work to check** (critic's knowledge; no repo notes):
- **Artificial immune systems,** a whole field: Farmer, Packard and Perelson 1986 (immune networks); Forrest 1994 (negative selection); de Castro and Von Zuben's CLONALG 2002 (clonal selection as an algorithm).
- **Step 2 is mixture-model responsibilities with an outlier component.** The softmax over components per datum, with log mixing-weight bias and a null option, is the E-step of a mixture model.
- **Slot attention's normalisation axis** (softmax over slots per input; Locatello 2020).
- **Growth by capture** is an online M-step on mixing weights, or replicator dynamics.
- **Births for what nothing binds:** DP-means and Chinese-restaurant "new table", and Grossberg's ART vigilance.
- **"Consume what was attended so as not to attend it twice"** is the coverage mechanism of neural machine translation (Tu et al. 2016) and of pointer-generator coverage. It comes, aptly, from the same translation setting attention came from.
- **Load balancing** is mixture of experts.

**New:**
- **(a)** These assembled as **one differentiable recurrent layer** in which the weights of one step (abundances) become persistent state and the inputs are depleted by being read.
- **(b)** The **two-signal AND with kind-specific tolerance** as a learned, per-pattern reafference filter.
- **(c)** **Need licensing** as an extra abundance component per need: a clean way to make a need reshape what is perceived and recalled and then switch off.
- **(d)** Per-pattern memory baselines with Benna–Fusi consolidation.

**Useful on its own?** Yes. As a layer for *event-based, obligation-tracking* sequence processing (dialogue acts, pending items, novelty that remains unexplained) it does something attention and SSMs do not do natively: conservation of responsibility per input, across time. That is useful well outside this project.

**Verdict.** The operation is closer to a known family (online mixture EM plus coverage plus AIS) than Rx is. Its whole is new, and its "pending/answered" semantics is the most *conversationally* apt primitive in my four.

### 4. Cost (note)

- **Model:** 25 M parameters; about 120 k state numbers; under 400 MB.
- **Inference:** 2–4 ms per tick fused, 8–15 ms unfused. **Comfortable on the M1.**
- **Training:** $36–63 per run.
- **Uncertain:** data movement for audio ($50–300).

---

## Summary across the four

### Single most original: **P3 (Rx, the catalysed reaction step)**

**Why P3:**
- Its operation is not a renaming. Kinetics of a known form, made a learnable sequence layer whose **context changes route and speed but provably not destination**, is a new kind of inductive bias with a guarantee that holds for every parameter value.
- That guarantee is turned directly on the hardest constraint in this problem: his signals can speed the agent's satiation but can never move its set point, and estimator bias changes only speed.
- It gives a thermodynamic account of what living may change (rates by day, potentials by night), once repaired (O1) to apply to the driven state.
- It has the round's only concrete mechanism against the "television feeds the bond" residue: kinetic contingency proofreading.

**Runners-up:**
- **P4:** a conversationally apt primitive (answered versus pending as a conserved quantity), but closer to known families.
- **A5:** an original *idea* ("an emotion is partly a way of learning"; missing as receptor rebound) on a borrowed operation.
- **A3:** the most coherent and best founded, and the least original. Its new term (cross-perspective KL) needs the privileged-teacher repair to carry signal.

### Fatal objections

**None.** Every objection above has a repair that keeps the candidate's core idea.

The four most serious, for the second critic to try to repair or confirm:
1. **P4 O1.** S1 and P0.6 are vacuous as written, because the bond pool never reaches δ = 0 under a constant leak. The repair is a dead-zone licence. Without it, the carried constraint fails.
2. **A3 O1.** On Seamless, the first-person teacher in the cross-perspective KL sees almost nothing the student does not, so the term is near-degenerate. The repair is a privileged teacher: efference, utterance plan, close-talk breath.
3. **P3 O1.** Catalyst invariance protects the undriven rest state, which the agent never occupies. The repair is a reference-drive NESS plus a per-day trust region. The other P3 risk is O2, learnability at about 10⁵ reactions; the repair is a motif-library start, a Patankar step and equilibrium propagation.
4. **A5 O2.** The learned bond channel ι₅ is not baseline-relative and can train its own region. The repair is to make it deviation-based and to fit ℛ^A only on relief from channels 1–4.

### Cross-breeds suggested (for the narrowing step)

- **A3's cross-perspective term (with the privileged teacher) into P3, P4 and A5.** It gauge-fixes "the other through my own body" in each:
  - in P3, V_o's interior against B's own V_s;
  - in P4, ã against B's own a;
  - in A5, r̂^P against B's own posterior r.
- **P4's consumable event pool as an input layer for A3 or A5.** Discourse obligations (pending and answered) then become state the timing heads read.
- **P3's catalytic intake and titration as the bond's form in A5 or A3.** This turns their clip or box guarantee into a ceiling that does not depend on what his signals do.
- **A5's plasticity Fisher term (𝒢's second term) as an analysis tool for any of the others.** It asks whether two regions differ in what they would teach.

### Scores (information only; not averaged, not used to drop)

| | C1 express/learn | C2 goal fit | C3 novelty | C4 train/run |
|---|---|---|---|---|
| A5 | 8 | 7 | 6 | 7 |
| A3 | 8 | 8 | 5 | 7 |
| P3 | 7 | 8 | 8 | 5 |
| P4 | 7 | 7 (5 before O1's repair) | 7 | 7 |
