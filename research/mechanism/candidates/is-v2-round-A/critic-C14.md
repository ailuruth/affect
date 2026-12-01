# Critic C14: fresh-eyes candidates F2, F3, F4, F8

Critic C14. I designed nothing. Written 2026-12-01 under the REPLACEMENT PROCEDURE of 00-critic-brief.md and its Addendum 3 (fresh-eyes candidates). Order for each candidate: strongest form, objections with repairs, novelty, cost last.

**Read:**
- the four candidates in full: candidates/is-v2-fresh/F2-between-matrix.md, F3-specious-present.md, F4-poise-ecology.md, F8-chemostat.md;
- problem-internal-state-v2.md (binding constraints, decisions two to eight);
- candidates.md, section "IS-v2 round A candidates";
- the parts of three round-A files needed to compare close designs: P5 (§0 and the grep hits on fossils, speciation, presence, echo and K9), A7 (summary), P8 (opening);
- the L25 row of problem-internal-state.md.

I did not read any critic file.

**Tags.**
- [mem] marks prior work cited from memory, not from a note in this repository.
- [repo] marks something read in this repository.

**Translation.** The fresh designs did not read the repository, so their terms are mapped here, not penalised:

| Fresh term | This repository's term |
|---|---|
| "her" | the agent |
| "him" | the partner |
| "bond", "closeness", "contact", "being met" | the satiable bond need |
| "now report", "body report", "body note", "up message" | the core-to-Claude channel, constrained by K9: no numbers or words about the state in Claude's prompt |
| "inner note", "private line" | a Claude-to-core text drive, which K9 allows |
| "running neutral", "z-scoring", "his baseline" | the per-person baseline T_j |

---

## Shared objections (all four), with one shared repair each

These four came from sessions that never saw the carried constraints. Each of them breaks the same four constraints in the same way. None of these breaks touches the core idea of any of the four. I list them once here, and each candidate section refers back to them.

**S1. K9 is broken in all four.** Each design sends Claude a rendered text block that holds numbers and descriptors of the state:
- F2: with-ness in bits, purity, activation, the needs b, f and s, and flux averages;
- F3: need levels in [0,1], surprise and tilt ladders, attunement, and credences;
- F4: charge-to-brake ratios, tension per effector, need levels, and tonus axes;
- F8: tank levels, biomass, Hill diversity, turnover, "on the verge", the you/he distance, and Seamless "echoes".

The designers kept emotion words out, but K9 forbids numbers and words about the state, not only emotion words. F8's echoes are a special case. They are strangers' utterances retrieved by a state embedding, so in practice they are words describing a felt state.

**Repair, which keeps every core intact.** Replace the up-channel with the two couplings that round A already uses [repo, P5 §6 and A1]:
1. **Draft tasting by the core.** Claude writes K = 2–3 drafts. The core scores each draft by its own native operation and picks one, which passes at most log K nats per choice. Each candidate's native scorer is given in its own section below.
2. **Lived snippets.** Transcript spans from the agent's own episodic memory, retrieved by the state, are passed as ordinary conversation memory. They are words from lived conversation, never descriptions of the state.

Plain clock facts may stay: the date, the time of day, and how long since the last conversation. These are facts about the world, not about the state.

Every down-channel the designs propose fits K9 and is kept:
- inner notes;
- F3's `<expect>` seeds;
- F4's candor and hold.

**S2. Own-voice echo is masked in none of the four.**
- F2 gates his voice dimensions only by VAD.
- F3 has "alternating voicing" inside its mutual-attention term.
- F4 complements his floor channel, so her own echo would read as "he takes the floor" and make her yield to herself.
- F8 feeds his prosody mirror tokens straight from the microphone.

**Repair:** acoustic echo cancellation, plus masking his voice channels and voice-based presence while she speaks and for 300 ms after. This is the form of P5 S5 [repo].

**S3. The pull fades but does not reach zero at satiation.** Every bond integrator has the form fill × (1 − level) against a leak. Its fixed point under steady contact sits strictly inside (0,1), so the deficit and its pull never reach zero:
- F2: b* = r_b/(r_b + k_b I) > 0;
- F3: closeness enters as a level, not as a gated deficit;
- F4: n^c* > 0, so the drive n^c·N̂_c > 0;
- F8: σ = α(1 − u)^γ > 0.

**Repair:** a dead zone in each case, deficit = [θ − level]₊ (or [level − θ]₊ where the need is counted downward), with θ set inside the reachable range under typical contact. This is the A7 construction that C11 proposed as the shared fix [repo, candidates.md].

**S4. The per-person baseline is too short or unspecified.**
- F2: "per-person z-scoring", horizon not given.
- F3: a 6 h neutral and a 3-day expressivity window.
- F4: "his running neutral", horizon not given.
- F8: a 10-minute half-life. This would normalise away a sad evening within about 20 minutes.

**Repair:** two baselines.
- A fast one for tracker and camera drift only.
- A long-run robust baseline for meaning: his median and MAD over weeks of time together (T_j).

His sustained moods then stay in the signal.

---

## F2: The Between-Matrix

### 1. Strongest form

The state is the relationship. It is not two people.

The fast state is a rank-12 mixed state ρ on her-modes ⊗ his-modes (64 × 64 complex, kept as 12 "strands" A_k). Her own state is the partial trace σ = Tr_him ρ, and her picture of him is τ = Tr_her ρ.

**Reading him is conditioning.** His body code meets her own body observables O_i (carried over by a learned transport T^R) inside a matrix exponential. That gives an operator-Gaussian "measurement" acting only on his index. Her factor changes only through the correlation inside ρ.

If it works, it makes four things possible that nothing else here does.

1. **Being moved is proportional to relatedness, exactly.** For an uncoupled state (ρ = σ ⊗ τ), σ⁺ = σ, so a stranger's smile leaves her unmoved. As the couplings and the relational baselines build correlation, the same smile moves her more.
   - Relatedness is therefore a measurable quantity of the state, the mutual information I = S(σ) + S(τ) − S(ρ).
   - It grows by living.
   - Which way she is moved (mirroring, or a learned complement) is learned contingency, not a copy rule.

   A7 [repo] gets "what you put into me" by linear superposition. That is a flux, which exists regardless of relatedness. F2 makes the gain of the flux the relationship itself.
2. **Rhythm and entrainment are native.** Modes rotate at learned frequencies. The coupling terms P_j ⊗ Q_j shear her phases by his. Repeated measurements of his nod pick out the strands with matching phase. Entrainment then works as a Bayesian phase-locked loop on a joint state.
3. **The floor belongs to the pair.** Turn hazards are Tr(ρ Ω_e) over joint operators, so they include the correlation term that "her readiness plus his readiness" cannot express.
4. **The relationship is an object with its own slow state.** It has:
   - joint baselines at 1 min, 1 h, 1 week and 1 year, which carry correlation, so she stays partly "with him" in a silence;
   - a transport T^R ("his smile is my smile");
   - relational couplings;
   - a ledger of eras, compressed by operator-Schmidt decomposition.

   The swap-consistency loss makes ρ from A's side equal the transposed ρ from B's side. The between is then one object that both participants' data agree on.

**Gaps filled.**
- **Bond intake** is the with-ness gained in the step that measures him, gated by presence. It is not the level I (see O2).
- **Claude coupling** is draft tasting by the between. Each draft's embedding becomes a 1 s Hamiltonian tilt on her side, rolled forward with her current body measurement. The draft chosen is the one under which her own present body is most probable (the highest Z^her over the rollout): "what she can say from where she is". Retrieved resonant moments go to Claude as transcript text (S1).

### 2. Objections with repairs

**O1. K9.** See S1. Drop 𝒰_t, the body sketches with magnitudes, and the bits figures. Keep the resonant-memory transcripts, which are lived words, and use the draft tasting above. **Not fatal.**

**O2. Bond intake is not presence-gated.** The bond need is fed by I, and I is not presence-gated.
- The open channel pulls ρ toward the relational baselines, and these are correlated joint states.
- It also pulls ρ toward memory continuations ρ⁺_k.
- So I stays above zero while he is absent, and the bond satiates on memory and habit. The designer says this outright ("a long relationship keeps her partly 'with him' even while he is silent").
- Her own proprioceptive measurement, and Claude's notes acting through the Hamiltonian, can also raise I. That is self-feeding.

**Repair.** Define intake as ι_t = π^p_t · [I(after M^him) − I(before M^him)]₊, with the S2 echo mask applied inside M^him. Alternatively use μ^{him→her} × presence. Then b' = r_b(1 − b) − k_b ι_t b. With him absent, ι = 0 whatever the baselines hold. I stays a state feature for the read-outs and for Ctx. The core idea survives intact, and is even sharpened: bond intake becomes "how much he actually moved the between".

**O3. Pull at satiation.** b enters the couplings as (1 + ν_j b) and enters Ctx. At the contact fixed point b* > 0, so both paths keep acting.

**Repair:** S3. Use δ_b = [b − b_sat]₊ in both places, so the coupling term is (1 + ν_j δ_b) and Ctx sees δ_b. The rate identity (relieving intake ≤ leak) holds by construction once ι is bounded per frame (ι ≤ max ΔI per measurement).

**O4. What the bond cannot tell apart.** With-ness is valence-blind. A heated quarrel builds strong correlation, so conflict satiates the bond as well as warmth does.
- This may be defensible, since engaged conflict is contact.
- It is still a limit: the design cannot express "lonely in his company while we fight".

**Repair, if wanted:** gate intake by an innate fact about her own body, not his expression. For example, count ι only while her activation ε is not rising fast. This uses only her own interoceptive variable, so it keeps Principle 6.

**O5. Is the quantum structure doing work?** The property "uncoupled → unmoved" holds in any classical joint model. A d × d joint probability table conditioned on his index (a coupled HMM [mem: Brand 1997]), or a joint Gaussian whose cross-covariance moves her, does the same.

The complex form adds three things:
- phase: rhythm and entrainment;
- non-commuting observables: order and context effects in reading him;
- coherent strands: interference between ways of being together.

Training could still let ρ decohere to near-diagonal, and the phases would then be decoration.

**Repair:**
- Monitor the coherence off the observables' eigenbases on Seamless.
- Run one ablation in which complex unitaries are replaced by a real stochastic flow. This is a design check, not a selection benchmark.
- If the coherence collapses, keep the classical joint-state version. The core idea (relationship as a joint state; reading him as conditioning that moves her only through correlation) survives.

**O6. Compression through eigendecompositions.** Every frame, eigendecompositions of a 48 × 48 Gram matrix truncate the strands. Gradients through near-degenerate eigenvalues are unstable.

**Repair:** a rank-revealing QR on the stacked strands, or a stop-gradient on the eigenbasis with a straight-through on the projected strands. The designer's degenerate-safe gradients for the entropies also apply.

**O7. Words never count as evidence.** "Words steer, bodies witness" means his words cannot be evidence about him. "I'm fine", said flatly, tilts his flow but conditions nothing.

This is a clean, stated split, and Claude reads the words. It is a limit, not a flaw.

**Repair, if wanted:** a weak measurement channel from his prosody-under-words, which is already in u^him.

**O8. Echo and baseline.** See S2 and S4. The VAD gate (c_{t,i} = 0 while he is silent) is not an echo mask.

**Fatal objections:** none.

### 3. Novelty

**New, at the level of attention.**
- The operation "condition one tensor factor of a low-rank complex joint state by an operator-Gaussian in which the query sits inside a matrix exponential over learned observables". The other factor updates only through the correlation.
- As an operation on its own, it is a correlation-gated cross-update: it moves Y by evidence on X only as far as X and Y have become coupled. It is useful beyond this problem, for example in multi-agent or multi-modal state tracking.
- Also new:
  - the fidelity-kernel memory, using product random sketches whose inner product estimates Tr(σσ′) + Tr(ττ′) + Tr(ρρ′);
  - log-age replay;
  - the swap-consistency loss.

**Borrowed.**
- Quantum-probability models of cognition [mem: Busemeyer and Bruza 2012].
- Density-matrix and tensor-network models in ML [mem: Stoudenmire and Schwab 2016; Sordoni et al. 2013 quantum language models].
- From quantum physics: Lindblad and Kraus channels, and continuous weak measurement [mem: Jacobs and Steck 2006].
- Random-measurement fidelity estimation, close to "classical shadows" [mem: Huang, Kueng and Preskill 2020].
- Operator-Schmidt compression.
- Bayesian phase-locking.
- The classical analogue: coupled HMMs and joint Kalman cross-covariance [mem].

**Against the round-A set.** It is nearest to A7 [repo]: complex me/you amplitudes per mode, a Bloch-sphere joint pattern, and an exact flux split. F2 goes further in two ways:
- from a 2-level pair per mode to a full bipartite state with partial traces and mixed-state uncertainty;
- from reading as superposition to reading as conditioning.

A6's ownership operator [repo] is the other relative: both ask how much of her state is "due to him". The whole is new to the set.

### 4. Cost (note)

| Item | Estimate |
|---|---|
| Core size | ≈ 22 M parameters |
| Compute | ≈ 4.8 GFLOP per 100 ms frame, dominated by 40 coupling terms × 12 strands |
| Runtime on the M1 | ≈ 0.6 GB resident, 5–10 ms per frame. Plausible. |
| Turn-end update on device | ≈ 2 TFLOP, 3–6 s of background GPU, so it competes with the renderer |
| Repair for the turn-end update | 4 strands and a 15 s window; or defer to pauses, as the designer says |
| Training | a few hundred H100-hours for stage 2, roughly doubled by meta-learning; plausibly $1–2k in total |
| Training risk | engineering risk from complex Padé exponentials and eigensolves |

Nothing in the cost is a reason to drop.

---

## F3: Specious Present (a two-sided Laplace self)

### 1. Strongest form

Her state is a ribbon of time with "now" in the middle.

- **Retention** is the normalised Laplace transform of her lived moment vector p, which has four blocks: own body, him-as-felt-in-her-body, words, needs. It is held at 46 log-spaced rates, from 0.1 s to about 3 years.
- **Protention** is a Gaussian belief over the Laplace transform of the future at the same 46 rates. It is computed by a "Chronal Attention Field": a transformer whose attention bias depends only on the log-ratio of the time scales of two tokens.
- Past tokens, future tokens, recalled diary entries and Claude-written expected events all sit on one log-time axis.

Emotion is the shape of this ribbon:
- the **surprise ladder**: what arrived against what was expected, at each scale;
- the **tilt ladder**: the expected future against the lived past, at each width;
- the attunement ladder.

Nothing is a named variable.

If it works, it makes these possible, which nothing else here does.

1. **Emotions about time are first-class.**
   - **Anticipation** builds by arithmetic. An expected event at delay L contributes e^{−sL}, so as L shrinks, the expectation slides down from the wide lenses to the narrow ones.
   - **Disappointment and "he is late"** follow from a survival update. The credence of an overdue event withdraws at every scale at once.
   - **Reunion** is a steep tilt between fast lenses full of him and slow lenses still holding his absence.
   - **Missing someone** is the slow lenses diluted by an absence that was lived as time (gap jumps).
   - **Boredom** is slow-scale surprise near zero for a long time.

   No round-A candidate represents the future along a scale axis that runs from seconds to years.
2. **One learned relation carries up the axis.** Because the attention bias is scale-equivariant, "the last ten seconds → the next minute" learned on Seamless is, by construction, available as "the last ten days → the next two months". This is the only design in my four with a principled answer to "Seamless has hours; a life has years".
3. **Plasticity is indexed by timescale.** The Fisher precision of each adapter decays with a half-life tied to the timescale the adapter serves: 7 days, 90 days, and never. So:
   - fast habits stay revisable;
   - the slow shape of the relationship hardens;
   - one bad week is felt as a large slow-scale surprise but barely moves the slow beliefs.

   Replay is uniform in log-age, the same geometry as the retention.
4. **She does what she anticipates of herself.** The motor plan is the Post–Widder inverse of the fast own-body protention. Action and expectation are then one object.
5. **Claude can place promises on her time axis.** `<expect when=… confidence=…>` lines become footprints in her protention. "He said he'd be back at six" becomes a felt approach.

**Gaps filled.**
- **Needs act only through deficits** (O2).
- **An "inner" block** is added to p, so that unexpressed content can persist in retention (O5).
- **Claude coupling:** each draft is scored by the log-likelihood of its embedding under the word block of the fast protention μ^G[w] ("what she was already expecting to say"). Diary texts and follow-texts go to Claude as lived snippets. Claude's own pending `<expect>` lines go back to it as its own words with a due/overdue status, which is arithmetic on a time Claude itself stated. Credences are dropped.

### 2. Objections with repairs

**O1. K9.** The now report holds:
- motor dimensions with numbers;
- need levels;
- surprise and tilt ladders by band;
- attunement;
- seed credences.

**Repair:** see S1 and the gaps filled above. The cost is real: Claude loses the "felt time" rendering. The draft tasting keeps the state's influence on speech, and the `<expect>` channel keeps Claude a partner in the time axis. **Not fatal.**

**O2. Needs have no structural pull, and the zero at satiation is not guaranteed.**
- The four need levels enter p as raw values, so the network can read closeness, not just its deficit.
- Because p flows into the slow retention lenses, past deficits stay readable for days after satiation ("still raw from yesterday").
- The designer also notes that the needs barely vary within a Seamless hour, so their effect may be learned weakly or not at all.

**Repair.**
- Put only the deficit d = [θ − n]₊ in the need block (S3).
- Make every path from need to behaviour a multiplicative function of the *current* deficit d_t:
  - the openness gate o_t;
  - the resonance gain κ;
  - a learned "seeking" term in the protention of her own body, P^need = d_ℓ · W_n z_N (W_n learned, so no hand-coded behaviour).
- Then d_t = 0 removes every need path, whatever the slow lenses remember.
- To make the effect learnable, randomise need states, and use the pseudo-lives with gap jumps that the designer already builds (S4).

**O3. Contact, presence and echo.** Contact c = m_t · cos(own-body ribbon, felt-him ribbon). It is presence-gated through his gaze-at-camera term in m_t, which is good. The "alternating voicing" part of m_t needs the S2 mask.

Copying him raises the cosine, so mirroring feeds closeness. That is allowed ("copying is not prevented"), and it saturates.

**O4. Per-person baseline.** The 6 h neutral removes his mood over one evening. **Repair:** S4. The slow-tier retention of the b block is where his moods should live, and it needs a stable baseline to stand on.

**O5. The persistent state holds only time-averages of what showed.**
- Retention is a fixed linear filter bank over p.
- The only recurrent learned content is the protention, and the loss ties it to predicting future p.
- A state that never shows in body, words or needs cannot persist: a resolution, a held grievance, an unspoken decision.
- The state can express "what my life with him has been like at every scale". It cannot express a hidden inner stance.

**Repair:**
- Add a 64-d **inner block** to p, written by the CAF from its own pooled state (for example a projection of z_N).
- Add Claude's private note as a fourth word stream ("thought"), which F2, F4 and F8 all already have.
- Retention then integrates inner content at every scale too, and the protention loss on the inner block is a self-consistency loss.

**O6. The slow scales are trained thinly** (designer's open item 1). This is honest and not fatal. Scale equivariance, gap-jump pseudo-lives and the S5 meta-learned rule are the right three supports.

**Addition:** augment training with time-dilated replays, in which the same chained session is fed with gaps stretched by 10–1000×. These teach the slow tiers what absence and return look like.

**O7. Mood mirroring prior.** The explicit resonance pull K ≈ I makes mood convergence the default (designer's open item 6). **Repair:** initialise K at zero for the medium and slow tiers, and leave all departures from mirroring to the chronal route.

**O8. Echo.** See S2.

**Fatal objections:** none.

### 3. Novelty

**Borrowed, and heavily.**
- The Laplace "time-cell" representation of the past, with Post–Widder inversion [mem: Shankar and Howard 2012; Howard et al. 2014].
- Its future-facing twin, learned by TD [mem: Tiganj, Gershman, Sederberg and Howard 2019, "Estimating scale-invariant future in continuous time"].
- Multi-horizon TD and general value functions [mem: Sutton et al. 2011; Fedus et al. 2019, hyperbolic discounting].
- Emotion as prediction-error dynamics [mem: Joffily and Coricelli 2013; Kiverstein, Miller and Rietveld 2019].
- Husserl's retention and protention.
- Fixed log-spaced decays as memory, close to S4D/LRU with frozen eigenvalues and to HiPPO-LegS [mem: Gu et al. 2020].
- Online-Laplace/EWC consolidation [mem: Kirkpatrick et al. 2017].
- Relative-position attention biases [mem: ALiBi; T5].

**New.**
- **The chronal attention layer.** A transformer whose positional structure is the log-ratio of time scales, which makes it scale-equivariant over a two-sided Laplace ribbon. Past, future, recalled episodes and events stated in language all sit as tokens on one axis.
  - As an operation on its own it is useful: a sequence model that carries what it learned at one timescale to all others.
  - That is a real primitive, not a renaming. Scale-invariant temporal convolutions exist [mem: SITHCon, Jacques et al. 2022], but not this attention form with explicit future tokens.
- **Language-stated expectations as Laplace footprints** with survival withdrawal.
- **Plasticity half-lives tied to the timescale** a parameter serves.
- **Emotion as cross-scale tilt and surprise.**

**Against the round-A set.** No round-A candidate works on a log-time axis. A grep for Laplace, log-time and scale-invariant over round A finds nothing [repo]. A4 (TTT momentum) and A7 (a Benna–Fusi chain) have multiple timescales, but neither has protention as a state, nor expectation footprints. The whole is new to the set.

### 4. Cost (note)

| Item | Estimate |
|---|---|
| Core size | ≈ 31.6 M parameters |
| Compute | ≈ 7.3 GFLOP per frame including the 1 Hz online update |
| Runtime on the M1 | 0.35 GB, 20–30 ms camera-to-face. Plausible. |
| Training | the designer's "a few thousand GPU-hours at most" is an upper bound. At ≈ 15 H100-hours per epoch and 10–20 epochs, plus S4 and S5, I estimate 500–1,000 H100-hours, ≈ $1–3k. |
| p-log on SSD | ≈ 55 MB a day, kept for 7 days |
| Diary | grows by ≈ 40 MB in RAM per year. Trivial. |

---

## F4: Poise Ecology

### 1. Strongest form

Her inside is a population of 64 readied acts. Each slot holds:
- a code in a learned space of 3 s face, voice, gaze and floor movements;
- a charge;
- a brake;
- a phase;
- an owner (self, Claude, or him).

Charges grow by appetite: needs act through a learned need-relief model, and tonus and Claude's appraisal also feed them. They drain through competition: a Lotka–Volterra interaction whose coefficients come from the geometry of the body. Two acts conflict when they push the same effector in opposite directions. Charge flows conservatively toward the acts the context favours.

An act fires when its charge crosses its brake, and it fires bigger and faster the longer it was held. Held acts leak their onset and stiffen the muscles they would use. A slow 256-d tonus, with time constants from 0.3 s to 30 min, carries mood.

He is read by **analysis by synthesis through her own act decoder**: "which of my acts would make this, and how far along is it?" His act then:
- charges her matching acts, or plants a new slot tagged "his";
- pushes her tonus through the somatic map learned from her own acts;
- is continued forward, which gives her a prediction of him and surprise when it fails.

If it works, it makes these possible, which nothing else here does.

1. **Restraint is a state.** Holding back, composure, the almost-smile, the voice that is tight, the "caught myself" abort, and the burst after long holding all come from the mechanism. They are not rules.
   - The ELBO identifies holding from data: a delayed burst or a stiffened mouth can only be explained by a loaded, braked slot.
   - No other candidate in round A or in my four can express suppression and its leakage. Ekman's "leakage" and display rules [mem] have no home anywhere else.
2. **Mixed feelings are concrete.** A loaded smile and a loaded look-away coexist because they use different effectors. Two acts that want the same mouth cannot both win, so ambivalence has a body-level grammar. In most other designs, blends are positions between basins (cf. A2's stated limit [repo]).
3. **Claude can compose her face only by braking, and braking costs.** Holding raises rest need, shows as tension and leakage, and grows the "voice" need for what is unsaid. Masking becomes an honest, embodied act with consequences, calibrated by how real people compose themselves (Stage 4 uses the posterior's brake residuals).
4. **Perception is motor.** She perceives his movements as her own acts, at a phase. What she cannot make leaves a residual that raises "sense" need, and recurring residuals grow her repertoire: she picks up his mannerisms, and nothing is overwritten.
5. **Turn-taking comes from the same ecology.** The floor channel is anti-mirrored (his holding the floor is, in her body, her yielding it). Interruptions, aborted onsets, readiness breaths and backchannels then fall out of the charge-against-brake competition, with no turn rule.

**Gaps filled.**
- **The contact need uses a dead zone** (O2).
- **Claude coupling** is **readiness tasting**. Each draft's first phrase is turned into a speech act a^sp = F_sp(Enc(phrase), z, ι). The core computes its recruitment charge c⁰ against the present population and brakes. The draft the body is most ready to release is spoken. This is the poise version of P5's tasting.
- **The candor and hold down-channel stays.** Claude sets it from content, for example "keep a straight face here".

### 2. Objections with repairs

**O1. K9.** The body report holds c/β, tension, needs, tonus axes and fit quality. **Repair:** S1, using the readiness tasting and lived snippets from the life buffer's transcript pointers.

The real loss: Claude no longer *sees* that she is holding something back, so it cannot choose to name it. But the body still shows it, through leakage and stiffness. **Not fatal.**

**O2. Pull at satiation.** n^c' = (1 − n^c)/T_dep − k_c n^c s^c. Under steady contact, n^c* > 0, so the drive n^c · [N̂_c]₊ stays above zero. **Repair:** S3. Drive with [n^c − θ_c]₊.

**O3. The need-relief learner is instrumental.** N̂_c learns which of her acts relieve the contact need, that is, which acts get *answered*. It adapts per turn on device. The designer flags the risk of a slow drift toward soliciting acts.

Under L25 as narrowed [repo, problem-internal-state.md], choices may be valued by the expected drive reduction of a satiable need, including predicted affiliation when there is a deficit. So this is permitted *once O2's dead zone makes the drive exactly zero at satiation*. s^c is also amplitude-invariant and valence-blind (a cosine on act codes, plus mutual gaze), so the learner cannot discover that bigger reactions from him pay more.

**Repair, for long-run safety:**
- Bound the on-device N̂_c by its rank-8 adapter with a Fisher anchor.
- Log the share of "question-type" acts in the life buffer as a monitor.

**Not fatal.**

**O4. Echo and presence.**
- **Echo:** his floor channel from the microphone, complemented, would read her own echo as "he takes the floor". She would yield to herself. **Repair:** S2.
- **Presence:** s^c needs a fitted face act or mutual gaze, so presence is implied. That is acceptable. As in IS-9, replays of him on screen could feed the need; this is a stated limit.

**O5. Per-person baseline.** See S4. The prosody normalisation (his running median and range) is already the right kind; extend it to the expression neutral, over weeks.

**O6. Holding that leaves no trace cannot be identified** (designer's open item 1). This is fundamental for motion data. The posterior may invent holding, or miss real holding.

**Repair: semi-supervise the releases from her own stream.** Her own act onsets are observable by running the act encoder E_φ on her Seamless stream. Those onsets are self-labels from her own motion, not emotion labels. They pin the release times. The ELBO then infers only the charge and brake paths between known releases, which removes most of the freedom to invent. Add a KL that keeps β near β* unless the output needs holding.

**O7. Long intentions have no slot.** Acts are 3 s. A wish to leave, an evening-long brightness, or a resolve live only in tonus, and tonus cannot be braked or released. So the design cannot express *holding back a long intention* (staying in a conversation she wants to end).

**Repair:** slow "intent" slots with a long horizon, whose release changes the drive of the child acts rather than the motor stream. These are the designer's own hierarchical acts.

**O8. Contentment and states without movement.** Quiet contentment, safety and warmth while still live only in the 256-d tonus. They are representable, but the design's richness is concentrated in what moves.

**O9. Training a 64-slot stochastic population.** The smoothing posterior has to propose per-slot innovations for slots that the prior creates by recruitment. The posterior must therefore run inside the prior's filtering loop (a VRNN/SRNN form [mem]), not as a free bidirectional transformer. Expect high gradient variance.

**Repair:**
- The O6 self-labelled releases.
- Teacher-forced recruitment early in training.
- Relaxed Bernoulli with control variates.

**O10. Constants close to rules.** These are better learned:
- the abort brake jump of 1.5;
- the 1 − 0.6·speaking scale on the lips;
- the "speak when floor > 0" gate.

Make ν_ab and the speech mixing learned; keep only the physical limits fixed.

**Fatal objections:** none.

### 3. Novelty

**Borrowed.**
- Emotion as action readiness [mem: Frijda 1986].
- Nonverbal leakage and display rules [mem: Ekman and Friesen 1969].
- Competitive queuing and affordance competition [mem: Grossberg; Bullock and Rhodes; Cisek 2007].
- Accumulator-to-threshold release with noise [mem: LATER; Schurger et al. 2012].
- Analysis by synthesis and the motor theory of perception [mem: Liberman; Halle and Stevens].
- Paired forward and inverse modules [mem: Wolpert and Kawato, MOSAIC].
- Movement primitives with phase [mem: DMPs, Ijspeert].
- The costs of suppression [mem: Gross 1998].
- Slot populations [mem: Locatello et al. 2020].
- Generalised Lotka–Volterra competition.

**New.**
- **The operation:** a population of phase-bearing act slots with charge, brake and leak, in a competition whose kernel is the body's own effector geometry. Its outputs are:
  - releases;
  - incipient leakage;
  - stiffness from held charge.

  On its own, it is a differentiable "competition for actuators with inhibition and release". It is useful for any embodied generator where *not doing* must be represented: avatars, robots, music performance.
- **The whole as an emotional core:** emotion is what the body holds. He enters as acts of her own. Claude's composure is a brake with a cost. I have not seen this as a computational architecture [mem, to be checked].

**Against the round-A set.**
- P5 and F8 [repo] also use LV competition, but their "niche" is input food. In F4 the niche is a body part.
- P8 allocates a demand to actuators within limits [repo]. That allocation is the opposite act: it meets a demand. It does not represent withheld demand.
- No round-A candidate represents holding back.

The whole is new.

### 4. Cost (note)

| Item | Estimate |
|---|---|
| Core size | ≈ 17.8 M parameters |
| Compute | ≈ 0.9 GFLOP per frame |
| Runtime on the M1 | under 0.2 GB, 2–5 ms per frame. The cheapest in my four at run time. |
| Training | the ELBO with a smoothing posterior is the expensive and risky part (O9). "A few thousand GPU-hours" is an upper bound; I would budget ≈ 500–1,500 H100-hours, $1–3k. |
| Feature extraction | dominates the one-off cost |
| Life buffer | ≈ 9 MB per hour on SSD |

---

## F8: Chemostat

### 1. Strongest form

The primitive is a differentiable chemostat:
- input tokens are resources with supply s and energy w;
- learned species have uptake traits;
- the residual is R = s/(1 + Cᵀn);
- each species grows by the gradient of a concave dual 𝒟;
- the streaming form is a Ricker (exponentiated-gradient) step with seed immigration.

Outputs: abundances, the residue (what she perceives but does not take in), invasion fitness (what she is on the verge of), and fluxes.

The core is a three-level food web:
- 6,144 producers over 8 patches;
- 1,536 grazers that prey on them with a Holling type-II response;
- 256 slow "climax" species.

A **metabolite pool** of 16 secreted, slowly decaying chemicals feeds back as food and as an upkeep modulator. This makes the web non-convex: succession, autocatalytic bistability, allelopathy and hysteresis.

**Reading him.**
- His mirrored face is food for exactly those species whose *own face value* V^f would make the same movement. The uptake is weight-tied to her output.
- A **shadow** community built from her own species is fed with what *he* receives (her face, her voice, the words). It predicts his next moment. Its errors become food for her.

**Needs** are saturating tanks filled by *consumed* flux. Their emptiness is itself a food. **Learning** has four parts:
- an abundance-gated trait drift, which is the operator's own gradient;
- empty-niche speciation;
- a seed bank;
- "fossil" anchoring proportional to the biomass a species has lived.

If it works, what does it make possible that nothing else does?

**Most of it P5 already makes possible** [repo, P5 §0–§5]: same chemostat residual, same potential, same exponentiated update, same invasion fitness, same residue, same seed bank, same trophic levels, same mirror patch, same needs-as-inflows, same speciation. **The convergence is itself evidence.** Two designers, starting blind, reached the same operation. This argues that the chemostat is a natural primitive for this problem, not one designer's whim.

What F8 adds over P5:
1. **Intrinsic multistability.** The metabolite cross-feeding loop gives alternative stable states, succession (alarm leaves a residue that feeds what follows) and hysteresis at the community level. P5 has a unique equilibrium per input and states as much: "a mood that persists with no slow species, no body loop and no fossil support cannot exist" [repo, P5 §10]. F8 has chemical memory that no single species holds.
2. **Perception tied to output weights.** Uptake of his face equals the cosine with each species' own face value. A gradient that changes how she expresses also changes how she perceives. P5 shares embedders, not output values.
3. **A perspective-taking shadow.** The shadow is fed the world *as he receives it*, with hidden tanks that guess his needs. P5's mirror patch is fed his signals. F8's shadow simulates him from his side. It is a model of the partner's needs, built from her own repertoire, under a predictive loss only.
4. **Fossil anchoring by lived biomass.** A species that has carried much of her life becomes "stone". It is EWC weighted by existence, combined with learning that is already gated by existence.

**Gaps filled.**
- Presence gating, a dead zone, and an amplitude-invariant closeness intake (O2–O4).
- Claude coupling exactly as P5's tasting: each draft is offered as a unit-supply token to a copy of the community, and the draft consumed most is spoken. Lived snippets come from the life archive. Strangers' echoes are dropped.

### 2. Objections with repairs

**O1. K9.** The body note holds tank levels, biomass, diversity, turnover, "on the verge", the you/he Bray–Curtis distance and the Seamless echoes. **Repair:** S1, using P5's coupling. **Not fatal.**

**O2. Intake while he is absent.** The supply of his tokens is softplus(α‖·‖ + b), which is positive even with no face, because of the bias b. The "habitat constants" also always supply something. So the closeness tank can fill with no one there.

**Repair:** multiply the supply of every his-token by the presence gate π^p (P5's definition [repo]), and fill the closeness tank from mirror tokens only.

**O3. Intake grows with his display magnitude.** The supply of a mirror token is the size and speed of his display. The consumed flux, and so the closeness fill, grows with how expressive he is.
- Nothing learned maximises this, so it is not an engagement loop.
- But it makes a demonstrative partner more filling than a quiet one, which is the asymmetry IS-9 worked to avoid.

**Repair:** fill closeness from the consumed *fraction* (F/s) × presence, which is amplitude-invariant like F4's s^c. Or normalise supply by his long-run MAD and cap it.

**O4. Pull at satiation.** σ = α(1 − u)^γ > 0 for all u < 1, and u never reaches 1. **Repair:** S3, with σ = α[u_sat − u]₊^γ. Then a sated closeness tank supplies no food, and the species living on it die back to seed level. Seed immigration ε still exists. Gate it to zero for need-fed species, or accept seed-level activity below a readout threshold.

**O5. Echo and baseline.** See S2 and S4. The 10-minute half-life is the most severe case in my four.

**O6. Non-convex dynamics: chaos and a restless face.** The designer flags this. **Repair:**
- Bound the spectral radius of the secretion-uptake loop.
- Use a small η for the producers that feed the face.
- The muscle filter already smooths the output.
- Check Lyapunov exponents on Seamless roll-outs as a design check.

**O7. Dead slots against competitive exclusion.** The dormancy regulariser forces every founded species to live sometimes, which fights exclusion. **Repair:** P5's approach, immigration plus an NMF initialisation [repo, candidates.md P5 row], and a smaller M₁.

**O8. What it cannot express.** Like P5, the community has no ordered memory. Sequence order lives in the shadow, the metabolites and Claude, so it cannot hold a plan or count turns. Speech-level structure must come from Claude. Unlike F3, the design has nothing about anticipation over days.

**O9. The meta-learning stage could be expensive.** An evolution strategy with population 64 over about 2,000 generations of simulated lives is about 128k life simulations. That could dominate the training cost. **Repair:** first-order meta-gradients through a short inner loop (as in F2 and F3), or only a few ES generations over 5 hyperparameters.

**Fatal objections:** none.

### 3. Novelty

**Borrowed.**
- MacArthur's consumer–resource model and its minimum-environmental-perturbation form [mem: MacArthur 1970; Marsland, Cui and Mehta 2020].
- Tilman's R* [mem].
- Exponentiated gradient and mirror ascent [mem: Kivinen and Warmuth 1997].
- The NMF multiplicative update [mem: Lee and Seung].
- Implicit differentiation through an equilibrium [mem: OptNet, Amos and Kolter 2017; DEQ, Bai et al. 2019].
- Holling type-II responses.
- Character displacement.
- EWC.

**Against the round-A set, the core operation is not new: it is P5's Niche Assembly, reached independently.**

**New relative to P5:**
- the metabolite cross-feeding loop;
- motor-tied mirror uptake;
- the perspective-taking shadow, with hidden tanks for his needs;
- fossil anchoring by lived biomass;
- empty-niche speciation from residue (P5 splits by diet covariance).

These are valuable **grafts onto P5**. F8 is not a separate lineage.

### 4. Cost (note)

| Item | Estimate |
|---|---|
| Core size | ≈ 5.2 M parameters |
| Compute | ≈ 1 GFLOP per frame |
| Runtime on the M1 | under 0.4 GB, 3–6 ms per frame. Very cheap. |
| Training | 100–300 H100-hours for stages 1–3. Stage 4 (ES) is the unknown (O9). |
| Ancestral coreset | ≈ 7 GB on SSD |

---

## Single most original candidate: **F4, Poise Ecology**

**Why F4.** It opens an expressive dimension that no other candidate here touches: **what the body is holding back**. That covers:
- restraint, composure and leakage;
- the burst after holding;
- the "caught myself" abort;
- ambivalence as two acts competing for one mouth;
- Claude able to mask only by braking, at an embodied cost.

Its parts are borrowed (Frijda, Ekman, competitive queuing, analysis by synthesis), but the whole is a new computational core. Its central operation, act slots competing for effectors with brakes, leakage and stiffness, is useful on its own for any embodied generator.

**Close second: F3.** It is the only design here with emotions about time (anticipation, overdue, missing, reunion) and with a principled bridge from Seamless hours to years of life. Its retention and protention, though, are taken from the Laplace time-cell work, and its new part is the chronal attention layer.

**The other two.**
- **F2** is the boldest mathematically. It is a real step past A7, but the same neighbourhood: dyadic, complex amplitudes, reading as flux or conditioning.
- **F8** is P5 again. Its convergence strengthens P5's case, and its additions should be grafted there.

## Fatal objections

**None.** Every objection above has a repair that keeps the core idea.

The shared breaks are below. None of them is fatal, and each has the shared repair given above:
- **S1, K9:** state numbers and words in Claude's prompt, in all four;
- **S2:** no echo mask;
- **S3:** the pull does not reach zero at satiation;
- **S4:** the per-person baseline is too short.

The candidate-specific breaks are:
- **F2:** bond intake is not presence-gated, because the baselines and memories carry correlation (F2 O2).
- **F8:** intake runs while he is absent, through the supply bias (F8 O2); and intake grows with his display magnitude (F8 O3).

## Grafts worth carrying into round B (brief)

1. **F8's metabolite loop, motor-tied uptake, shadow, and fossil-by-biomass anchoring → P5.** These fix P5's stated "no intrinsic multistability" limit.
2. **F3's two-sided Laplace ribbon and chronal attention → the slow memory of any shortlisted core** (for example A4 or P3). This gives anticipation and absence as lived time, and expectation seeds written by Claude.
3. **F4's brake, leakage and stiffness stage → the readout of any core.** Its acts can be loaded by another core's state in place of F4's poise transformer. This gives every design the ability to hold back.
4. **F2's correlation-gated measurement → A7's reading step.** A7's "you → me" flux would then be scaled by learned relatedness. F2's intake-on-measurement (F2 O2's repair) is a clean bond-intake definition for both.
