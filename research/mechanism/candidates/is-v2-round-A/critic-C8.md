# Critic C8: A6, A1, P5, P6

Independent critic; designed nothing; read no other critic file. Written 2026-12-01.

**Procedure.** The REPLACEMENT PROCEDURE of 00-critic-brief.md (operator decision, sixth), which overrides the scoring-and-ranking procedure at the top of that brief. For each candidate, in order:
1. strongest form;
2. objections, each with a repair;
3. novelty;
4. cost, last.

Scores are not given; they would not be used.

**Binding context read.**
- problem-internal-state-v2.md (decisions two to six, and the eighth);
- brief.md Principles 1–10;
- 00-primitive-addendum.md (head only).

**Prior work.** Where a prior work is named below from the critic's own knowledge and has no note in this repository, it is marked **[C8, not read here]**. It should be checked in the original before anyone relies on it. Two works are read in the repository:
- Raileanu et al. 2018 (SOM), in foundations/sketches/v3-joint-action.md;
- Nagai et al. 2011, summarised secondhand in research/asada-2015-towards-artificial-empathy.md.

---

## A6. Grown in a dyad: one joint field with a learned ownership spectrum

### 1. Strongest form

**What it is.** The agent has no self vector and no partner model. It has one recurrent field X, written by both bodies and decoded by one body model g. Over that field sits an operator Ω. Its spectrum ω ∈ [0, 1] says, direction by direction, how much of the field is the agent's own.

**How Ω is identified.** Ω is not learned by gradient toward any target. It comes from the agent's own randomised expressive variability b (its "babbling"), which serves as an instrument.

**The ownership spectrum** is the generalised eigen-spectrum
Σᵇu = ω(Σᵇ + Σʰ + εΣ₀)u.
- Because Σᵇ ≼ Σᵇ + Σʰ + εΣ₀, every ω lies in [0, 1) automatically.
- ω → 1 marks a direction as mine, ω → 0 as his, and ω near ½ as ours.

**Routing (CRC).** His incoming signal is split by an instrumentally identified causal kernel:
- **ŷ^me**, what he does because of me, is written into the field as mine (Gergely and Watson's social biofeedback);
- **ŷ^him**, what he does of his own, is written as his.

**Bond intake** is the comfort gain from his self-originated input, projected into the shared subspace S = U diag(4ω(1 − ω))U⁻¹. It is gated by his presence π and by his live responsiveness ρ.

**What this makes possible that the other three candidates (A1, P5, P6) do not.**

1. **Emotion has an ownership coordinate.** Every region of the field carries three readings:
   - what it does to my forecast body;
   - what it implies for his;
   - how much of it is shared.

   That gives the design a native way to separate contagion and personal distress (fused, ω ≈ ½ everywhere) from empathic concern (differentiated, with a moderate shared remainder). That distinction is central in the empathy literature, and none of the other three candidates can draw it. The developmental arc from fusion to differentiation is then the motion of a spectrum, with no stage names.

2. **It has a "looking-glass self".** Writing ŷ^me into the agent's own channel means its self-representation is partly made of how it appears in him, and that part is causally identified. This is the precondition for self-conscious states: being seen, being mirrored, embarrassment- or pride-like regions.
   - P5 lists "what he thinks I feel" as absent.
   - A1 and P6 have no identified stream of "my effect on him".

   A6 is the only one of the four with a first-order version of it.

3. **It closes a gap every other design concedes: replays and copiers feeding the bond.**
   - ρ is a Bayesian comparison of three hypotheses: H_self (a copier or echo), H_indep (a replay, a third party) and H_resp (a live, responsive partner).
   - With a randomised instrument, a replay of him has no response to my b, so ρ → 0, and the bond is not fed.
   - P5 and P6 carry the IS-9 limit ("replays and third parties can feed the bond"). A1 has a dither instrument but uses it only to calibrate the reflected-prediction model.

   A6 turns the instrument into the liveness test. This is the strongest anti-gaming account of the four.

4. **The bond is a subspace, not a scalar.** Its size, s̄_j = tr(S_j)/d, is the degree of co-regulation with person j.
   - Absence removes the shared directions' driver, so the forecast drive rises **anticipatorily**, shaped by the relationship (social baseline theory).
   - The empathic weight w_j = w_max · s̄_j means one cares for him as much as one's body is shared with him. It is derived from the structure, not set by hand.

**Gaps filled in the strongest form.**
- **The routing trade-off (objection 2) is resolved** by predicting his next expression as g(z^him) + r_t, so z^him need only carry his self-originated part.
- **The plasticity schedule is a real "critical period" mechanism.** η_i ∝ 4ω̄(1 − ω̄) closes plasticity where ownership has become decisive. It is relationship-specific and needs no clock.

### 2. Objections with repairs

**O1. Ownership can be self-fulfilling (circularity).** Serious; not fatal.
- **The problem.** Ω gates where inputs are written: my inputs go to directions Ω calls mine. The covariances C^b and C^h are then measured on that same gated field. A direction that starts slightly "mine" receives more of my input, so it covaries more with b, so ω rises. The fused start at ½ may be an unstable point that amplifies whatever bias the initialisation, or the Seamless pseudo-instrument, left there.
- **Repair (a).** Estimate C^b and C^h on an **ungated probe path**: the pre-gate projections W_s u^s and W_o u^o, or a shadow forward pass with Ω = ½I run on a small fraction of ticks. Ownership is then measured on a representation it does not shape.
- **Repair (b).** Estimate the responses in the **output space** of g instead, i.e. which of g's predicted expressive channels move with b and which with ŷ^him, and pull the result back to field directions through g's Jacobian.
- **Repair (c).** Add a weak restoring prior toward ½ on ω (a temperature on the eigen-solution). Ownership then moves only as far as evidence accumulates, never by self-reinforcement alone.

**O2. Routing conflicts with the training loss.** Serious; not fatal.
- **The problem.** Pretraining predicts his next expression from g((I − Ω)X). But his contingent responses ŷ^me have been written into the owned part, so z^him cannot predict them. The loss will pull the directions that carry ŷ^me toward intermediate ω, so ownership is then set by a loss trade-off as well as by the instrument.
- **One could argue this is right:** "how we respond to each other" is shared.
- **Repair.** Make it explicit. His predicted expression is μ_t + r_t + g(z^him), with the kernel output added outside the field, and the field direction of ŷ^me is assigned by the instrument only. The two readings are then consistent, and the "ours" part of ŷ^me becomes an empirical result.

**O3. Ownership is amplitude, not content.** Moderate.
- **The problem.** z^me = ΩX and z^him = (I − Ω)X differ only in per-direction gain. A shared direction appears in both readouts at about half amplitude, and g is nonlinear. "Ours" therefore has no content of its own; it is X scaled down.
- **Repair (a).** Put a LayerNorm (or an RMS normalisation) at the input of g and P. Ownership then changes the composition of what each readout sees, not its gain.
- **Repair (b).** Give z^we = SX its own small head, for example the joint-action readout of the floor and the backchannel slot. The shared part then predicts something that is neither mine nor his: the dyad's joint events. That fits A6's own claim that some emotion lives in the dyad.

**O4. The instrument may be too weak to drive development.** Moderate; the designer names it.
- **The problem.** b must look natural, adult partners follow weakly, and IV needs minutes of signal per channel.
- **Repairs:**
  - Pool the first stage across channels with the rank-8 kernel, so the F-statistic is per group, not per channel.
  - Lean on **draft selection** (the words treatment), whose effects on him are large and come by the turn.
  - Randomise **backchannel and turn timing** (±150 ms): partners respond to timing reliably, and jitter of that size is invisible.
  - Accept slow development. The spectrum's time constant is days of contact, and the design never needs a fast ω.

**O5. The pseudo-instrument on Seamless is biased.** Moderate.
- **The problem.** A's ARX innovation is not randomised, so the population spectrum is biased by common drivers, about 2× in case D.
- **Repair (a).** Treat Ω_pop only as a **shrinkage target** with α₀ = 0.3, which the design already does, so the bias costs a starting point, not the endpoint.
- **Repair (b).** Use exogenous timing shocks in Seamless as natural experiments: VAD-detected interruptions, and overlaps the other person could not anticipate.

**O6. Its emotional range is bounded by an 18-variable synthetic body.** Moderate; shared with A1 and P5.
- **The problem.** On Seamless, the "body" is a deterministic function of observed signals, so the energy landscape D(X) is partly circular there.
- **Repair.** None is needed for the core idea. Add slow, history-dependent body variables (fatigue, an allostatic set-point drift) whose state is **not** recoverable from the last minute of signals. The forecaster then has something to forecast beyond the inputs. Name the limit honestly, as the designer does.

**O7. The empathic term w_j D^o under Principle 6.**
- **Not a fault.** It is one-sided and zero at his baseline, so it restores, not maximises. It is an operator decision, as the designer says.
- **Repair, if the operator objects.** Set w_max = 0. Every other part of the design stands.

**Not fatal.** No objection touches the core: a learned, causally identified ownership spectrum over one field.

### 3. Novelty

**Borrowed:**
- Gated DeltaNet and the LRU;
- IV and LMS estimation;
- Benna–Fusi, EWC and replay;
- modern Hopfield retrieval;
- Keramati's drive forms;
- Watson and Gergely's contingency theory.

**Closest prior mechanisms:**
- **World models that split the latent into controllable and uncontrollable parts:** TIA (Fu et al. 2021), Iso-Dream (Pan et al. 2022), Denoised MDP (Wang et al. 2022), and "independently controllable factors" (Thomas et al. 2017) [C8, not read here].
- **The generalised eigenproblem between two covariance sources:** contrastive PCA (Abid et al. 2018) and Fisher discriminants [C8, not read here].
- **The developmental thesis, self/other differentiation from an undifferentiated start:** Nagai et al. 2011 (secondhand in the Asada note).

**What is new, at the level of a mechanism:**
1. **Ownership as a continuous spectrum identified by a randomised self-instrument in closed loop.** The prior latent decompositions use inverse dynamics or reconstruction, are binary, and are not causally identified against a reactive partner.
2. **The intermediate ("shared") band is a first-class object.** The bond, the empathic weight and the plasticity schedule are all functions of it.
3. **Partner responses are routed into the self channel** (social biofeedback) by an identified kernel.
4. **Liveness and anti-copy rejection** come from the same instrument.

The operation, "provenance-gated state: partition a latent by whose intervention moves it, and gate writes and readouts by that partition", is general. It would apply to any agent that shares a world with another. It is not "attention-level" in ubiquity, but it is a new object, not a renaming.

### 4. Cost (note)

- **Live:** 130 M parameters, about 1 GB, 5–10 ms per tick. Plausible on the M1.
- **Training:** about $20–55 per run.
- **The risk is data movement,** the 27 TB transcoding, which A1 and P5 share.
- **Nightly:** the eigenproblems are trivial in cost.

No cost issue threatens the idea.

---

## A1. The Dyadic Mirror World Model

### 1. Strongest form

**What it is.** One large causal sequence model of a human body in dialogue, run twice in tied weights:
- as **self**, where its sampled next step is the agent's act;
- as **other**, where it filters his signals.

The two runs are coupled by cross-stream attention and distinguished by a learned role gain. On top sit:
- a 1,024-d multi-timescale slow state per role;
- need-gated, surprise-gated fast weights, plus per-person large-chunk TTT banks that persist across days;
- needs as **deficit-gated fields over the slow state**, F_need = Σ_c g_c D_c′(δ_c) Π_slow ∇Φ_c, with Φ_c a learned, Laurençon-bounded relief prediction;
- the deficit profile as the **query** for perception, recall **and the write gates of memory**.

**What this makes possible that the others do not.**

1. **It is the most direct route to a foundation model of dyadic bodies with needs.** Everything is likelihood on all of Seamless, at a scale (120 M parameters, 2.9 B stream-ticks) where emergent regimes have a fair chance to appear. A6 is similar in scale, but its ownership machinery is extra risk. P5 and P6 are 10–30 M-parameter custom recurrences.

2. **Learning about him is learning about oneself (the tie).** Every update that improves the model of him also moves the agent's own body. So the agent's manner drifts toward the people it lives with: "acquired by living, through others" as a mechanism, with a falsifiable measure (DSA distance falling over weeks). The other three keep self and partner more apart:
   - P5 keeps them in separate patches, with dispersal;
   - P6 shares weights in E_p, but no living update flows from him to the agent's own valuations;
   - A6 shares g, but routes by ownership.

3. **Need-conditioned plasticity.** What is written into memory online depends on what the agent lacks. A deprived agent remembers relief-relevant moments more strongly. This is motivational salience extended into the learning rule, and the others have it only weakly:
   - P5 through abundance;
   - P6 through listing wealth.

4. **Order effects and mixed states are explicit.** The non-commuting slow transition separates "bad then good" from "good then bad". The 16-d ablation is pre-registered against mixed states, relationship-specific paths and order effects.

5. **It is the most complete account of living memory, with a stated retention argument per level:**
   - tick fast weights (contraction);
   - person banks (isolation and rotation);
   - nightly adapters (Benna–Fusi, GEM, base retention, fast-to-slow distillation);
   - a frozen base.

   It also predicts the De Lange stability-gap pattern.

**Gap filled in the strongest form (see O1).** The need field should act on a motive or act-prior subspace, not on beliefs about him. With that change, A1 is an active-inference-like design: "believing I am in a relief-ready state makes me act like it", without distorting the read of the partner.

### 2. Objections with repairs

**O1. The need field bends a belief state.** Serious; not fatal.
- **The problem.** s^S is a filter. It carries accumulated evidence about the dyad, including about him through the cross-stream mixer, and Π_slow selects exactly the slow modes where such evidence accumulates. Adding g·δ·∇Φ pushes the agent toward states "from which relief follows", so a deprived agent will tend to **believe** the dyad is in a relief-ready configuration. That is motivated perception, not motivated action.
- **A second effect follows.** The field is applied during Seamless training at innate gains (§4.8). Likelihood will then learn to **counter-steer** it, the network cancelling a perturbation that hurts prediction. The field may end up nulled by construction. The designer's learnable-g test detects that; it does not prevent it.
- **Repair (a).** Split s^S into a belief part and a motive part, and apply F_need only to the motive part. Add an orthogonality penalty so the motive part carries no information the O-stream readouts need. Self readouts (face, voice, timing, draft score) read both parts. The field then biases what the agent does and recalls, not what it believes about him.
- **Repair (b).** Apply the field to the **self readouts' input** (an act prior, as in A6's tilt), not to the recurrent state. This loses "mood bent by need" but keeps everything else.
- **Repair (c).** Keep A1's design, but train with the field **off** in the O role and on in the S role, and score the S role by its own behaviour's likelihood. If humans behave need-driven, likelihood then rewards using the field rather than cancelling it.

**O2. Principle 10: this is an assembly.** Moderate.
- **The problem.** The stack contains Gated DeltaProduct, sliding-window attention, the cross-stream mixer, a selective SSM with a rank-32 term, LaCT banks, LoRA adapters, 24-variable Benna–Fusi chains, GEM projection, base retention and continual backprop. Each is defended, but together they look like the "well-built assembly without one principle" that Principle 10 rejects. "One objective" (likelihood) is true of almost any self-supervised stack.
- **Repair.** Keep only the components whose ablation the core predicts (§9.8):
  - the tie;
  - the need field;
  - the need-gated writes;
  - the person banks;
  - the slow state.

  Drop sliding-window attention and GEM unless an ablation shows their necessity. State the remaining ones as derived: the banks are the inner loop of the same likelihood, and consolidation is the same likelihood on replay.

**O3. The affiliation modes bootstrap from one template and may lock in.** Moderate; P5 shares it.
- **The problem.** On day 1, intake is the projection onto m₁, the image of the innate satiety display. Lived relief episodes are defined by that intake, and the nightly PCA of Δs^S over those episodes will then largely rediscover m₁. Warmth in his voice or his words may never become a mode.
- **Repair (a).** Seed K = 3–4 innate templates in different channels: a face display, a voice warmth contour, laughter prosody, mutual gaze.
- **Repair (b).** Define relief episodes by the **drop in any bond deficit regardless of route**, and add a contrastive PCA of Δs^S between partner-present-and-deficit-falling and partner-present-and-deficit-flat. That lets new modes emerge from what actually co-occurs with relief.

**O4. Reading by simulation projects the agent's own temperament.** Minor; it is the design's stated theory.
- **The problem.** The designer names it: states it has never been in are read as the nearest it has.
- **Repair.** It is intrinsic, and should stay. Add an **uncertainty readout** of the O-stream posterior (the KL to the prior), so that "I cannot place him" is itself a state, and can drive the novelty need.

**O5. The reflected-prediction discount is observational.** Moderate.
- **Repair.** Graft A6's instrument and ρ test. The dither already exists; use it as the instrument of a CRC-style kernel and as a liveness test, not only for nightly refitting.

**O6. Expressive gaps.**
- **The gaps:**
  - his words enter only as a 64-d embedding and a counterfactual body response;
  - there are only two people;
  - there is no "how I appear to him" stream.
- **Repair.** The last can be added cheaply: an O-stream prediction of **his perception of the agent**, i.e. the self-stream readouts as seen through his gaze and reader. This is A6's ŷ^me in A1's terms.

**Not fatal.**

### 3. Novelty

**Mostly borrowed, and openly cited.** Gated DeltaProduct, LaCT/Atlas, the LRU, SPR, Benna–Fusi, GEM and DreamerV3-style variational slow states are all borrowed.

**The tie is not new as a principle:**
- SOM (Raileanu et al. 2018, read in this repository) infers the other's goal with the agent's own policy network;
- Kilner, Friston and Frith give the theory;
- shared-weight two-stream dyadic models exist.

**F_need is related to steering a latent by the gradient of a learned predictor:** classifier or value guidance [C8, not read here]. What is new is that the steering is gated by a satiable deficit, so it is exactly zero at satiety.

**Genuinely new as a whole:**
1. **Deficit-gated write gates of the fast-weight and TTT layers.** Need-conditioned plasticity is the brief's need-conditioned attention moved into the learning rule. Backpropamine and Atlas's γ are the nearest, and are need-free.
2. **Persistent per-person TTT banks with nightly fast-to-slow distillation.**
3. **Affiliation defined as the counterfactual, non-reflected part of his effect on the agent's own state.**

The whole is a strong synthesis. No single operation is at the level of attention, and the designer does not claim one.

### 4. Cost (note)

- **Live:** 120 M parameters, 0.6–0.8 GB, 5–15 ms per tick. Plausible.
- **Training:** $45–85 per run.
- **The risk** is the same 27 TB extraction as A6 and P5.

No issue.

---

## P5. Niche Assembly (NA) and the state as an ecosystem

### 1. Strongest form

**The operation.** Input tokens are resources with a supply s. Learned units are species with niches U, costs m, self-limitation ε and skew interactions K. The output is the unique equilibrium of a chemostat consumer–resource community:
- the abundances n* ≥ 0 are exactly zero for species that cannot break even;
- the residual R* says what is left unexplained;
- the invasion fitness g* certifies every absent species.

**Its structural guarantees.** It is globally stable, with a unique equilibrium, **for every parameter value**: a convex potential plus a skew part makes a strongly monotone problem. Its gradient with respect to the niches is the canonical equation of adaptive dynamics: abundance times the selection gradient.

**The state built on NA** is a two-patch, three-level food web:
- the self patch and the mirror patch share one species pool;
- an apex level forages in both.

**How the requirements come out of it:**
- **Needs** are chemostat inflows. At satiety a need's supply is zero, and the vector field is **identical** to that of an agent without that need. This is the strongest form of exact satiation among the four: identity of the whole flow, not a zero gradient on one term.
- **Learning by living** is evolution:
  - niche drift gated by abundance;
  - germination of dormant species from a seed bank when their invasion fitness on the unexplained residual turns positive;
  - speciation when disruptive selection is detected (a Hessian test);
  - dormancy instead of overwriting;
  - genetic assimilation of plastic traits nightly.

**What this makes possible that nothing else here does.**

1. **A repertoire whose size grows with life, with a principled trigger.**
   - New units are founded exactly where input stays unexplained (R*/s above a threshold).
   - Units that are unused sleep with their traits intact, and wake on positive invasion fitness.
   - No other candidate changes its own structure by living; A1, A6 and P6 change only weights within a fixed architecture.
   - This is the most concrete answer in the round to the brief's "novel needs" and "learning of new satisfiers": a seeker species can be founded on an unconsumed deficit token.

2. **Forgetting by dormancy.** When a partner returns after three months, the species that lived on him germinate rather than being relearned. That predicts **positive BWT on returning contexts**, a sharp, falsifiable signature.

3. **Explaining away with exact zeros, abstention ("nothing here") and supply conservation** in the reading of the partner. A posed smile and a felt smile feed different species that exclude each other rather than average. "What he is showing" is "which of my own ways of being would live on this", a literal and rather beautiful version of Principle 3.

4. **Episode time courses from trophic structure.** A grazer bloom, predators with lag, then a damped predator–prey overshoot: rise, overshoot and decay come from the skew part, not from a fitted kernel.

5. **Recall by invasion fitness.** A memory returns when its community could live on what is currently unexplained. This is a retrieval criterion that is neither similarity nor recency.

**Gap filled in the strongest form (see O2).** NA's uniqueness is not a weakness for a state model. It makes the fast levels a well-posed, stable function of supply and slow context. Persistence is deliberately carried by the slow apex, by the body loop and by fossils. That is a defensible theory: mood needs a carrier.

### 2. Objections with repairs

**O1. The K = 0 operation is a known convex inference, renamed.** It is a novelty issue, not a defect; see §3.
- **What the potential is.** Φ(n) = mᵀn + ½Σεn² − Σ_k s_k log(1 + (Cᵀn)_k) equals:
  - the Poisson negative log-likelihood of the supplies s under the rates 1 + Cᵀn;
  - plus a linear term (m − C𝟙)ᵀn;
  - plus an L2 term;
  - plus a constant.
- **So with K = 0, NA is nonnegative Poisson sparse coding** (the coefficient step of KL-NMF) with an attention-parametrised dictionary C = exp(UZᵀ/√d − β) and a linear-plus-L2 penalty. Its multiplicative solver is exponentiated-gradient, Lee–Seung-style.
- **Repair: reframe, don't drop.** Present NA as "a monotone-operator equilibrium layer whose symmetric part is nonnegative Poisson sparse coding and whose skew part is a trophic web". Credit the convex core, and claim the novelty where it lies (§3). This also gives a **training repair**: initialise the niches by KL-NMF of Seamless token features. That attacks the dead-species and monoculture failure modes directly.

**O2. One equilibrium per supply: limited hysteresis.** Moderate; the designer states it.
- **The problem.** Without the body loop, slow species or fossils, the same input gives the same community. Spontaneous switches of state are impossible at the fast levels.
- **Repair (a).** Allow a bounded **mutualism** block: a small set of species with positive symmetric interactions, capped so that the total stays within ε-dominance on most of the orthant but admits two equilibria locally. It is a controlled break of monotonicity.
- **Repair (b).** Keep monotonicity, and make the apex's ρ span minutes to days, which the design already has. Then add the body-loop saddle-node as a designed rather than hoped-for property, by giving the keystone satiety species an innate positive facial-feedback gain.

**O3. Nonnegative, orderless state.** Moderate.
- **The problem.** There is no signed code and no sequence order (the designer says so). "Bad then good" and "good then bad" can differ only through slow species' lags.
- **Repair.** Add **temporal-context tokens**: a small signed causal SSM (or the frozen VAP's state) as resources in the self patch. Order then becomes food, and NA stays the core. The readouts are signed MLPs already, so signedness is needed only for internal arithmetic, and opponent species pairs cover most of it.

**O4. Training through a 10⁴-species complementarity problem.** Moderate.
- **The problem.** Only about 100 of 8192 species receive gradient at a time. Support switches make the problem piecewise smooth, and an exponential uptake is stiff.
- **Repairs:**
  - Train longer in the entropic interior (τ > 0, replicator dynamics with mutation) and anneal late.
  - Initialise by NMF (O1).
  - Use the mutational drift the design already has.
  - Use the unrolled multiplicative steps with fused kernels; the designer's 10–20 k ticks per second is conservative, and a Triton kernel is a well-defined job.

**O5. The bond guild bootstraps from one keystone (q).** Moderate; the same lock-in as A1's O3.
- **Repair.** Seed several keystone species in different channels: voice softening, laughter prosody, gaze. Compute q by isotope tracing over **all** bond-relief episodes, whatever channel carried them. Clip ñ = n − κ̄ n̂ at zero, since it can go negative as written.

**O6. Liveness, words and recursion.**
- **The gaps:**
  - replays feed the bond (the carried limit);
  - words are tokens, not read through the body;
  - there is no model of how he sees the agent.
- **Repairs:**
  - Graft A6's instrument and ρ test as a supply gate on the mirror patch: supply × ρ.
  - Add the designer's own proposed **third patch** (his model of the agent, fed by the agent's expressions as he would see them). Under NA that is cheap: one more patch over the same pool.

**O7. Closed-loop stability with dispersal is only a small-gain sketch.** Minor.
- **Repair.** Cap d_max < min ε / ‖coupling‖. Boundedness is then guaranteed, and the wanted multistability is left to the body loop.

**Not fatal.** The core is NA's equilibrium plus evolutionary structural plasticity, and it survives every repair.

### 3. Novelty

**Is the operation useful on its own?** Yes. NA is a pooling layer that:
- abstains exactly;
- explains away across units with exact zeros;
- conserves input mass;
- exposes the unexplained residual;
- certifies absent units;
- is guaranteed stable and unique for every parameter value.

Those properties suit slot-like set decomposition and novelty detection anywhere.

**Is it an existing operation renamed?** Partly:
- **The symmetric core (K = 0)** is nonnegative Poisson sparse coding / KL-NMF inference (O1). It is a relative of Rozell's locally competitive algorithm (exact zeros, lateral inhibition by dictionary overlap) and of Lotka–Volterra winner-share-all networks (Fukai and Tanaka 1997) [C8, not read here].
- **The exact zeros within one distribution** are sparsemax/entmax. NA's are across units for shared inputs, which is closer to LCA.
- **The competition among queries for inputs** is related to Slot Attention, which normalises over slots and has a note in research/. NA adds exact zeros, abstention and supply magnitude.
- **Uniqueness for every parameter value, via a monotone symmetric part plus a skew part,** is the structural device of monotone-operator equilibrium networks (monDEQ, Winston and Kolter 2020) [C8, not read here]. NA is a monDEQ with an ecological operator.
- **The absent-species certificate** is the complementarity slack (reduced cost) of the KKT system.
- **"Dead atoms get no gradient"** is the known dead-atom problem of dictionary learning.

**Genuinely new:**
1. **The skew trophic web as the monotone operator's skew part.** Several levels, with a forager in both patches, form one strongly monotone game. That yields predator–prey transients with stability for free. I know of no prior layer that uses the skew part of a monotone equilibrium layer as a food web.
2. **The evolutionary structural-plasticity package, all driven by quantities the operation already outputs:**
   - founding on the residual;
   - germination from a seed bank on positive invasion fitness;
   - speciation by the invasion-fitness Hessian;
   - dormancy instead of deletion.

   Neurogenesis-inspired dictionary learning and dynamically expandable networks are the nearest [C8, not read here]. None ties growth, sleep and branching to an equilibrium's own invasion certificate.
3. **Recall by invasion fitness on the residual,** which is matching-pursuit-like selection over stored episodes.
4. **Exact satiation as identity of the flow** by zero supply.

**Verdict.** The operation's core is borrowed. The way the state is organised around the operation's outputs, so that it lives, sleeps and speciates, is new.

### 4. Cost (note)

- **Live:** 11.4 M active parameters, about 0.5 GB, about 5–15 ms per tick, dispatch-dominated; a fused step fixes that. Fine on the M1.
- **Training:** about $50–86 per run, sequential and nonlinear.
- **The risk is throughput, not feasibility.**

---

## P6. CLEARING (a market-equilibrium layer) and the Bazaar core

### 1. Strongest form

**The operation.** Buyers with budgets b spend on goods in limited supply s at prices π. They can keep their money (an outside option ρ). π* is the unique minimiser of a strictly convex price potential, and it is solved by Woodbury-Newton and differentiated implicitly. The operation returns:
- the allocation;
- the prices, a dual that says how contested each good is;
- each buyer's savings;
- each buyer's output.

**Its properties:**
- a zero-budget buyer is **exactly irrelevant** to every output (D3);
- capacity is hard across buyers;
- influence scales with budget, but only up to supply.

**The state built on CLEARING.** It is an economy that clears three markets every tick: perception, memory and action.
- **Buyers:** need sectors (budget D(δ)), reflexes, a mimic, and 45 forecasting traders whose wealth is settled multiplicatively like Kelly bettors.
- **Goods:** the agent's muscles (supply = rate limit), the floor, percepts, memory listings and Claude's drafts.
- **The partner** is a second economy with the agent's own demand system, read by **inverse clearing**: the budgets that would make my economy produce his face.

**What this makes possible that nothing else here does.**

1. **Motivational conflict is a first-class, readable quantity.**
   - When the bond sector and the safety sector both want gaze, gaze's price rises.
   - The loser is redirected to substitutes in the same operation.
   - Ambivalence, crowding-out and "a strong startle crowds out ongoing expression" are equilibrium facts, not rules.

   The others represent conflicting needs as superposed fields (A1), shared drive sums (A6) or competing species (P5). Only P6 has a scalar per resource that says **how contested it is**.

2. **Narrowing under pressure, and broadening under abundance, are derived from the budget constraint.**
   - When deficits are high, the rich need sector bids up a few goods, and poorer traders are priced out of perception and memory.
   - When income outpaces the leak, prices fall and breadth rises.

   That is Easterbrook's cue-utilisation and Fredrickson's broaden effect as consequences of one conservation law. It is testable as allocation entropy against ν.

3. **Physical limits sit inside the operation.** Rate limits are supplies, so a body limit is a price, not a clip after the fact. As a gap fill: with a restoring spring in the muscle filter, a **held expression costs money every tick**, a natural account of effortful versus effortless display.

4. **Turn-taking is one dyadic market.** The floor good is cleared jointly with his inferred economy, and its price is a shared variable of the dyad: high when both want to speak, low in comfortable silence. No other candidate has a joint variable of the dyad that both sides "pay" for.

5. **Fast adaptation without gradients.** Wealth reallocation among traders tracks a new partner within minutes, with a fixed-share regret bound. Traders out of favour are untouched, so they are not forgotten.

6. **Reading his motives, not only his body.** Inverse clearing infers his sector budgets in the agent's own coordinates, through the agent's own demand system. His returned smile is attributed to his mimic trader, not to his bond sector ("no seigniorage").

**Gap filled in the strongest form.** Use the innate need physics on Seamless to give need-slot budgets, as A1 and P5 do, rather than latent budgets inferred by inverse clearing (see O3).

### 2. Objections with repairs

**O1. Additive utility: no complements in one call.** Moderate; the designer names it.
- **The problem.** Each motor good moves one control (u_ij ∝ e_j). A Duchenne-like conjunction, or any facial synergy, must be bought piece by piece, at separate prices. A buyer cannot want "cheek **with** lip".
- **Repair.** Add about 32 **bundle goods**: facial and prosodic synergies from an NMF of Seamless blendshapes, each with a use vector across several controls and a supply equal to the minimum of its constituents' rate limits. Single-control goods stay for fine work. CES or Leontief utilities, which have Eisenberg–Gale-type programs, are the longer route.

**O2. Information is made rival.** Moderate.
- **The problem.** Percepts are rival goods, so attention to his face is split among buyers. y_i = Σ x_ij u_ij gives each buyer a fraction of the content's magnitude. A state in which every sector registers his smile at once is priced out.
- **Repair.** Add an **unpriced public broadcast**: a context vector of his features that every buyer reads, and that does not depend on any buyer's state. It does not violate the inter-buyer rule, and satiation stays exact, because a zero-budget buyer still affects nothing. Keep the priced percepts as **attention**: depth of processing, not access.

**O3. The need slots are bridged to Seamless by latent budgets.** Serious; not fatal.
- **The problem.** On Seamless, the 16 need slots get latent budgets from inverse clearing; live, they get D(δ). This is a train–live mismatch at the core of the design: what makes a slot "the bond" is only its seed valuations.
- **Repair (a).** Run the innate need physics on each Seamless person, from their partner's signals, their own speaking load and their startles, as A1 and P5 do. Use D(δ) as the budget in training too. Let inverse clearing infer only a **residual** budget.
- **Repair (b).** Train a mixture of both and report how far the slots drift.

**O4. The scale between need money and trader wealth is a free innate constant.** Moderate.
- **The problem.** Whether needs ever win a contested good depends on D(δ) ≤ ½ against the traders' W. Nothing in the design sets that ratio.
- **Repair.** Fix the money unit by ρ, which the design already proposes. Fit W/max D on Seamless under repair O3(a), and keep it innate thereafter, as a temperament constant reported in the spec.

**O5. Traders buy motor goods and are paid for prediction: performative forecasting.** Moderate; the designer names it.
- **The problem.** The no-insider-trading rule depends on the self-effect model's accuracy.
- **Repair (a).** Graft A6's randomised instrument, so the self-effect model is identified rather than observational.
- **Repair (b).** Bar traders from the action market altogether. Let the action market hold needs, reflexes, the mimic and one learned "habit" sector, whose valuations are trained only by the likelihood of the person's own behaviour. Traders then shape action only through what they perceive and recall.

**O6. Inverse clearing is the cost centre (1.8 of 2.5 GFLOP per tick) and the identifiability risk.** Moderate.
- **The problem.** Through G⁻¹ and today's avatar, his face is read mostly as a mouth smile.
- **Repairs:**
  - Amortise fully: the encoder at 10 Hz, gradient refinement at 2 Hz.
  - Read his face through the **population** body for perception, as P5's reading (a) and A1 do, keeping G⁻¹ for the agent's own expression.

**O7. Market regimes may be turn-taking regimes, not affect.** Shared by all four.
- **Repair.** The need-dependence criterion (b), with VAP as a given percept; as designed.

**Not fatal.**

### 3. Novelty

**Is the operation useful on its own?** Yes. CLEARING is capacity-constrained cross-query attention with:
- magnitude-sensitive budgets;
- abstention that frees resources for others;
- an exposed dual (prices).

It suits routing, slot competition and any place where queries contend for scarce keys.

**Is it an existing operation renamed?** Its mathematics is a known family:
- **The price potential** is, to my reading, the semi-dual of an **entropic, semi-unbalanced transport problem**:
  - row (budget) marginals are exact, with a dustbin or sink column;
  - column (supply) marginals are relaxed by a KL-type penalty, whose conjugate gives the s_j e^{π_j} term.

  Compare unbalanced OT (Chizat et al. 2018) and Sinkhorn with a dustbin, as in SuperGlue (Sarlin et al. 2020) [C8, not read here].
- **The Fisher-market reading of transport duals** is known in the economics of matching (Galichon) [C8, not read here].
- **Capacity-constrained competition of tokens for experts** exists in mixture-of-experts routing [C8, not read here]:
  - BASE layers solve the assignment with Bertsekas's **auction** algorithm;
  - Expert Choice routing and Sinkhorn routing impose capacities.
- **The trader economy has precedents:**
  - Holland's bucket brigade;
  - Baum's Hayek machine, agents bidding in auctions for control, with conserved wealth;
  - agoric computing (Miller and Drexler) [C8, not read here].
- **Inverse clearing** is SOM's "infer the other's hidden variables by gradient steps through one's own policy" (read here), moved to budgets: inverse optimisation, or revealed preference.
- **As a layer, CLEARING could be written in cvxpylayers or OptNet** (the entropic Eisenberg–Gale program is convex). P6's Woodbury-Newton solver is a sensible specialised implementation.

**Genuinely new:**
1. **Drive magnitude as budget**, so a need's strength is purchasing power and satiation is zero money, with exact irrelevance of a satiated need as a theorem of the layer.
2. **The body's rate limits as supplies.**
3. **A dyadic good,** the floor, cleared jointly with an inferred partner economy.
4. **Inverse clearing at the level of motives,** with the partner's sectors indexed by the agent's own.
5. **Emotion read as price, wealth and savings trajectories.**

**Verdict.** The operation is a well-chosen instance of a known convex family, not a new operation at the level of attention. The architecture of an affective state as a cleared economy is new. The one new layer-level ingredient, which MoE routing and OT lack together, is the combination of budgets, a sink and an exposed price state, carried across ticks.

### 4. Cost (note)

- **Live:** 32 M parameters, under 0.5 GB, 10–20 ms per tick estimated. Fine on the M1.
- **Training risk:** three nested equilibria inside a recurrence. The fallback, unrolled tâtonnement, keeps it runnable.
- **Training cost:** $150–300 for the main run.

---

## Single most original candidate: **A6, the learned ownership spectrum**

**Why A6 over the two new-primitive candidates.** Both P5 and P6 build bold states, but their operations reduce, on inspection, to known convex families:
- P5's to nonnegative Poisson sparse coding inside a monDEQ-style monotone layer;
- P6's to entropic semi-unbalanced transport, an auction or market of a kind MoE routing already uses.

Their originality lies in the organisation around the operation:
- for P5, evolutionary structural plasticity, which is the strongest such element in the round and makes P5 my close second;
- for P6, budgets as drives and a dyadic floor market.

**Why A6.** It introduces an object with no counterpart in affective architectures and no direct counterpart in world-model work: **self/other/shared as a continuous spectrum over one field, identified causally by the agent's own randomised behaviour, and gating what is written where.** From that one object come:
- an ownership coordinate for every emotion (contagion versus empathy, mine versus ours);
- a looking-glass self (ŷ^me written as mine);
- a structural definition of the bond (the shared subspace);
- a relationship-specific critical-period schedule;
- the only liveness test in this set that stops replays and copiers from feeding the bond.

It attacks the goal's hardest constraints with a mechanism, not a guard.

## Fatal objections

**None.** Every objection above has a repair that keeps the candidate's core idea. The most serious, which round B should treat as must-fix, are:
- **A6 O1:** ownership measured on the field it gates. Repair: an ungated probe path.
- **A1 O1:** the need field bends a belief state, and may be trained away. Repair: a motive/belief split.
- **P6 O3:** need slots trained on latent budgets but run on D(δ). Repair: innate need physics on Seamless.
- **P5 O1:** the core operation's novelty is overstated. Repair: reframe as a monotone layer with a Poisson-sparse-coding core and a skew trophic part, and initialise by NMF.

## Cross-breeds that the objections point to (for round B; information only)

1. **A6's instrument and ρ liveness test into A1, P5 and P6.** This repairs A1 O5, P5 O6 and P6 O5 at once, and closes the replay limit in every design.
2. **P5's evolutionary structural plasticity into A6 or A1,** as a growing, sleeping pool of adapter or "species" units in the slow state, founded on unexplained residual. This adds new satisfiers and new needs, which the lens designs cannot grow.
3. **A6's ownership spectrum placed on A1's slow state,** replacing the tied two-stream design with one field plus Ω. The need field then acts only on owned directions, which also repairs A1 O1.
4. **P6's CLEARING as A1's or A6's readout layer for motor goods and the floor.** This makes motivational conflict and body limits explicit prices, without making the whole state an economy.
