# Sketch (developmental lens): the hidden-regulator forecast

Lens: a developmental scientist who also knows machine learning. Written 2026-11-29 under `scratchpad/sketch-brief.md`. Untested; no data or models downloaded. Two papers were read in the original for §4 (COMA, arXiv 1705.08926; successor features, arXiv 1606.05312, via pdftotext). Developmental sources are used through this project's notes, and each is marked so.

**Author's verdict up front: recombination.** It reduces to difference rewards (the engine as its own simulator, with the project's neutral inputs as the default actions) feeding successor features with a homeostatic cumulant. §4 gives the reduction. §3 states the capability honestly: it is real, but existing methods have it.

## 1. Intuition

An infant's first emotional distinctions are not "happy" and "sad". They are about who will bring the body back: I can (look away, suck a thumb), she will (so I signal and wait), or nobody will (so I withdraw). Tronick's mutual-regulation model separates self-directed from other-directed regulatory behaviour. In the still-face, infants first solicit, then show distress and withdraw (research/tronick-beeghly-2011-meaning-making-mutual-regulation.md). Hofer's "hidden regulators" are the specific parts of a caregiver's behaviour that hold specific body systems in range. They "only become apparent when they are removed" (secondary, via research/sbarra-hazan-2008-coregulation.md). Lewis's anger and sadness on extinction, and Huys & Dayan's controllability prior, give the same picture from the other side: what matters is the expected source of relief, not only its amount.

An infant learns its hidden regulators slowly, by losing them. The engine has an advantage no infant or observer has. Its body is its own program, so at every moment it can re-run that body with one source of input removed and see exactly how much that source is holding it up. The proposal makes the forecast of this source-attributed relief the structured core of affect. "I expect him to settle me", "I can settle myself" and "it will pass anyway" become different states of the engine even when their expected total relief is identical. Each state produces different gaze, turn-taking and choice of words.

## 2. The object

**Time.** Steps of Δ = 0.5 s (the build core's 2-Hz state and body rate).

**Body.** b ∈ ℝ^{n_b}, n_b ≈ 8, with the build core's innate dynamics and satiable cost 𝒟(b) = ½ Σ_i (b_i − b_i\*)²/σ_i². Write 𝒟_i for the i-th term. The full state is x = (b, h), where h is the build core's latent (T state, multi-scale traces, word reader outputs). It evolves as x_{t+1} = F_θ(x_t, u_t). F_θ is the engine's own code.

**Sources.** The inputs are split by type into u = (u^m, u^w, u^T, u^F, u^e):
- m: the agent's own rendered displays (face, prosody);
- w: its own words as heard by its body (Claude-written Ω text through Λ_V(own));
- T: his words and turn events;
- F: his face and voice;
- e: everything else (elapsed time, silence).

Each source s has a null input ū^s, as innate as the shadow's neutral face: rest pose for m, no words for w and T, his neutral face for F.

**Everything below lives inside the existing shadow world** (his face set to neutral, design-cayley-ledger §2.13). The factual run here is the shadow x°. The attributed sources are therefore 𝒮 = {m, w, T}, and F is excluded from every input and target. This is the price of lessons L3 and L4 (§7).

**Branch counterfactuals (hidden-regulator removal).** For s ∈ 𝒮 and horizon H = 20 s, branch x^{(−s)} from x°_{t−H} and run it to t with u^s replaced by ū^s over [t−H, t]. Branches are re-spawned every 2 s, so 10 branches are live per source. The attributed relief per body variable is

  r^s_{t,i} = 𝒟_i(b^{(−s)}_t) − 𝒟_i(b°_t)  (> 0: source s is currently holding variable i closer to set point).

The remainder r^e_t = 𝒟(b^{(−all)}_t) − 𝒟(b°_t) − Σ_s Σ_i r^s_{t,i} collects interactions. An exact Shapley split needs 2³ = 8 branches per spawn instead of 3; leave-one-out is the default.

**The forecast (the state this sketch adds).** For horizons k with γ_k at time constants of 30 s, 5 min and 30 min:

  ψ^s_k(x_t) = E[ Σ_{j≥1} γ_k^{j−1} r^s_{t+j} | x_t ] ∈ ℝ^{n_b}.

So Ψ_t = {ψ^s_k} ∈ ℝ^{|𝒮|×n_b×K} = ℝ^{3×8×3}: 72 numbers, each a learned function of x. The parametrisation is linear on the core's features with a per-person low-rank adapter on the partner source:

  ψ^s_k(x) = W^s_k φ(x) + 1[s = T] A_{k,p} B_{k,p} φ(x),  rank 4.

Here φ(x) = (b, h, the 384-d embedding of the last utterance of each speaker, turn state, multi-scale traces of r^s). φ reads nothing of his face, because h is the shadow's h.

**Learning (TD on the agent's own exact targets).** Successor-feature Bellman targets:
- online: a fast per-session adapter is updated as state, with step 0.05;
- nightly: W and A, B are refitted by TD(λ = 0.8) on replay, with ridge shrinkage toward the population W from Seamless;
- offline on Seamless: W is pre-trained with the engine in the listener seat. Its body is driven by the recorded speaker's words and turns (T) and by the recorded listener's own words standing in for w.

The objective is Σ_{s,k} E[(r^s_{t+1} + γ_k ψ^s_k(x_{t+1}) − ψ^s_k(x_t))²], with stop-gradient on the target as usual. The targets are exact functions of the engine's own program: no labels, and nothing to identify statistically.

**Need-conditioned allocation over regulators.** The query is the current need, q_t = ∇_b 𝒟(b_t). It is zero at satiety, so the drive is satiable.
- Scores: σ_s = Σ_k ω_k ⟨q_t ⊙ σ⁻², ψ^s_k(x_t)⟩, with fixed horizon weights ω (a general learning-bias constant).
- "Wait" takes the remainder's forecast σ_e.
- Allocation: α_t = ‖q_t‖ · softmax(σ/τ) over {m, w, T, e}, with τ fixed.

This is content-dependent selection in the brief's sense. Which source the agent turns to depends on which body variable is in need, and on whether that source has relieved that variable in this kind of conversation (φ carries the words).

**What α drives** (each is an existing innate item or interface, scaled by α; none reads his face):
- α_m scales the innate self-regulation reflexes: gaze aversion, the physiological sigh and its rate, the rest posture.
- α_T scales an innate orienting bias toward the predicted source of relief (gaze to his face) and lowers the agent's silence hazard h(t) by a factor (1 − α_T): wait for him.
- α_w raises the hazard and enters Claude's draft choice (§5).
- α_e is passive waiting.

**Emotion as structure.** No configuration is named in the engine. The ones below are what the equations produce, given names here only to explain:
- *Expecting him:* need high, α_T dominant. The agent looks at him and waits.
- *Protest then withdrawal:* he stops answering. The negative TD error on ψ^T first leaves α_T high while need grows (more orienting). The fast adapter then revises ψ^T down within minutes, so α moves to m (gaze aversion) or e (waiting). The two phases come from two learning time scales, not from a rule.
- *Self-reliance:* α_m or α_w dominant.
- *Futility:* every ψ is low and need is high. Only α_e is left, and it carries no regulatory act.
- *Satiety:* q = 0, so α = 0 and nothing is sought.

The categories are configurations of (b, Ψ, α, δ^s), learned per person, and readable by Claude only through what they do.

## 3. The capability claimed, and why it is not new

**C1 (value-equivalent, source-distinct states).** Take two moments with the same body and the same forecast total relief Σ_s ψ^s. If they differ only in which source the relief will come from, they are different engine states and drive different gaze, hazard and draft choice. A scalar value forecast, valence-arousal readouts, or Keramati–Gutkin homeostatic RL cannot separate them, because they are functions of the summed quantity. **This is a representational claim, and it is easy:** any core that keeps a vector-valued forecast has it.

**C2 (attribution under collinear sources).** Suppose that within a session his reassuring words always follow, within a second, the agent's own calming line ("yes, exactly"). In the data, u^T and u^w are then collinear. Any observational estimator of "what relieves me" leaves the split between w and T unidentified, even with unlimited data: a world model, a listener model trained on dyads, or a regression or Shapley attribution of a learned predictor. The branch counterfactual splits it exactly, because it intervenes on the engine's own program rather than estimating from co-occurrence. The structural reason is identifiability: collinear regressors cannot be separated by observation, but they can by intervention. C2 is what stops the agent from believing he is its regulator when it calmed itself. That matters for locus of control (Huys & Dayan) and for the dependence hazard recorded at sbarra-hazan-2008 point 35.

**Why C2 is not new.** Difference rewards compute exactly this given a simulator: D^a = r(s, u) − r(s, (u^{−a}, c^a)) (Wolpert & Tumer, as stated in COMA, Methods). COMA names the two obstacles: "they typically require access to a simulator" and "it is unclear how to choose the default action". Here both obstacles disappear for free. The engine is its own simulator, and the project already fixed the default actions (neutral face, silence, rest pose). The design-own-body-generative.md design already computed partner-caused parts exactly, for the same reason. So C2 is a property of any agent that can re-run itself, not of this mechanism. By the binding test (Q9: a capability existing methods cannot have), **C1 and C2 do not qualify.**

## 4. Closest prior work, read in the original, and the reduction

- **Barreto et al. 2017, *Successor Features for Transfer in RL*, §3 "Successor features".** They define r(s, a, s′) = φ(s, a, s′)ᵀw (Eq. 2) and Qπ = ψπᵀw with ψπ(s, a) = Eπ[Σ_{i≥t} γ^{i−t} φ_{i+1} | s, a] (Eq. 3). "SFs satisfy a Bellman equation in which φ_i play the role of rewards" (Eq. 4). **Mapping:** φ := (r^s_i) for s ∈ 𝒮 and i ≤ n_b, and w := q_t ⊙ σ⁻² gives the score σ_s as a block of ψᵀw. Ψ is SFs whose features are attributed reliefs, and the allocation is a softmax over blocks of ψᵀw.
- **Foerster et al. 2018, COMA, Methods (Eq. 4 and the surrounding text).** Difference rewards with a default action, and the counterfactual advantage A^a = Q(s, u) − Σ_{u′a} π(u′a | τa) Q(s, (u^{−a}, u′a)). **Mapping:** the branch run is the "extra simulation" variant of D^a, with each source's null input as c^a and the per-variable homeostatic cost as the reward. COMA's learned-critic variant is the observational alternative, which C2 says cannot separate collinear sources. The paper's own reason for preferring the critic (simulations are expensive) does not apply to an 8-variable body.
- **Through project notes, not re-read:**
  - Seitzer et al. 2021 (CAI): situation-dependent causal influence of one's own actions as a conditional mutual information. Ψ is its value-weighted, multi-horizon, own-body form.
  - Jaques et al. 2019: counterfactual influence on another agent, used as a reward. Ψ is the reverse direction, a forecast, never a reward.
  - Huys & Dayan 2009: controllability as a prior. α_m is its locus-of-control readout.

**The reduction in one line:** Ψ = successor features (Barreto 2017) of difference-reward cumulants (Wolpert & Tumer, via COMA), computed by re-running the engine's own body as the simulator (design-own-body-generative.md), with a softmax over source blocks keyed by need. The orienting and self-regulation uses are innate reflexes scaled by the allocation.

**What survives.**
1. A design claim the project has not made. Until now the shadow run was only a safety ledger; here the same counterfactual machinery becomes the source of affective structure (hidden regulators, made continuous).
2. A clean typing property: Ψ is computed entirely inside the face-neutral shadow, so its contribution to the ledger's partner-caused part is identically zero on every face channel (§6, test D).
3. A human-data hypothesis (§6, test A) that could fail.

None of these is a new mechanism.

## 5. Face, voice, Claude, reading the other, learning from little data

- **Face and voice.** Through α: gaze toward him or away, the rest posture and the sigh rate (innate reflexes, scaled), and the silence hazard. The innate newborn rows still show the body as in the build core. Ψ never writes b, so it cannot reach the echo gates g, g_o or the drives (L3).
- **Claude (behind the existing Ω interface).** Claude never sees Ψ.
  - (i) *Draft choice:* among K drafts, pick by α_w · Σ_k ω_k ⟨q ⊙ σ⁻², ψ^w_k(x° ⊕ draft heard)⟩. That is the agent's own predicted relief from hearing its own words, computed path-specifically in the shadow, so his predicted reply never enters (L5).
  - (ii) *Retrieval:* the ≤ 3 snippets are the agent's own past utterances, keyed by similarity of (α, Ψ). These are T content, identical in both runs (L2).
  - (iii) *Initiative:* α_w raises the hazard.

  This is still selection (≤ log K nats) plus context composition, so the label-equivalence objection stands. The one partial answer: the selection is conditioned on utterance content through φ, so it can favour words about one topic over another at a fixed register.
- **Reading him.** His face is read by the build core's Π̃, unchanged. Ψ adds a reading of his words through the agent's own body: what an utterance of his does to a body like the agent's (r^T per utterance), plus a forecast of when he will say such things. Under L4 his face cannot be a regulator source. If the operator ever allowed it, F would be the fourth branch.
- **Little data.** Targets are dense (one per source and variable every 0.5 s, about 7,000 per hour), exact (no confounding or label noise), and only the rank-4 person adapter is person-specific (3 × 2 × 4 × 384 ≈ 9 k numbers). The body response is innate code. Only "when does he say what" is learned from him.
- **Budget (M1).** 3 sources × 10 live branches of the small body and T model at 2 Hz is about 60 body steps per second. TD on 72 outputs is negligible next to the existing shadow.

## 6. Tests on held-out Seamless (person-disjoint split), judged on internal state

Setting: the engine sits in the listener seat. Its body is driven by the recorded speaker's T and by the recorded listener's words standing in for w. Ψ is learned online within each session, and the population W comes from the training split.

- **A (the gate, coupling beyond surrogates).** Prediction: Ψ^T learned in the first half of a session predicts the human listener's look-aways in the second half, given equal engine need (body deviation following the speaker's words). Low α_T should go with more look-aways, and speech onset latency should also be predicted (Seamless has gaze at 10 Hz). It must do so beyond: (a) an observational estimator of equal capacity trained to predict future relief from the same features; (b) partner-swap surrogates (Ψ^T computed on another session's speaker); (c) segment-shuffled speaker words. **Failure:** no gain over (a) at the pre-registered threshold. That would mean source attribution carries nothing humans track, and the sketch is dropped.
- **B (lesion).** Collapse Ψ to the scalar Σ_s ψ^s. Prediction: the engine's gaze and hazard become identical across moments matched on total forecast relief but differing in source (C1 pairs, selected on held-out data), and test A's gain disappears. **Failure:** the scalar model reproduces A's gain.
- **C (collinear moments).** Take held-out moments where speaker words follow the listener's own within 1 s. The observational estimator splits the relief roughly evenly between w and T; the branch split follows the program. Prediction: the listener's subsequent floor-keeping versus yielding follows the branch split better than the observational split. **Failure:** no difference, or the reverse.
- **D (copy audit, an algebraic check).** The ledger's partner-caused part Δ_j with the module and without it differs by less than 10⁻⁶ on every face channel, at every window and lag. Any larger value means F leaked into φ or into the targets.
- **Steering (E2).** Add a vector to ψ^T. Gaze to partner, hazard and the share of self-calming drafts should move dose-dependently together. This holds by construction, so it is reported but not counted as evidence.

## 7. Weak points, copy routes, rule checks

1. **Recombination** (§4). No capability passes the binding test.
2. **"Exact" is exact about a designed body.** The attribution is exact about the engine's own innate body model, which is itself a design choice. The only person-specific content is when he says what.
3. **The face is excluded (L3/L4).** Most human co-regulation is nonverbal (Butler & Randall, through the note). Under the project's lessons the partner's face cannot be a hidden regulator here, and face-based social referencing is lost.
4. **T1/L6.** Ψ integrates T effects over time, so his word rate could reach gaze and hazard as a count. It needs the T1 check on Ψ's inputs: traces of r^s must be content values, not event rates.
5. **Q29.** Scaling the reflexes by α ("orient to the predicted source of relief") is meant as a general innate orienting bias, of the same kind as orienting to food. A critic may read it as a behaviour rule. The hazard factor (1 − α_T) is the weakest spot.
6. **Principle 6 and companion harm.** α_T makes the agent look to him and wait for him when in need. Nothing is rewarded by his attention, and C2 guards against false dependence. Still, if a contact-type body variable exists, the agent will orient to him when "lonely". That is an attachment bid that pulls on his attention, and loss of him would be dysregulating (sbarra-hazan note, point 35). Excluding that variable would be a hand rule, so this is the operator's call.
7. **Selection, not a new interface theory.** Claude coupling remains best-of-K plus retrieval (label-equivalence objection).
8. **Seamless is thin for this.** Stranger dyads of a few minutes contain little regulation. Ψ^T may be near zero, which would make test A uninformative rather than failed. The "own words" offline are a human's, not Claude's.
9. **L3.** Ψ reaches turn-taking and gaze, not g, g_o or any echo gain. It never writes b, which is what keeps it out of the drives; any later shortcut that lets Ψ write b reopens L3.
10. **Non-additivity.** With leave-one-out branches the source shares need not sum. The remainder r^e can dominate when sources interact; Shapley costs 8 branches per spawn.
