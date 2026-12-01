# Critic C15: F5 (Hysteron Return Map), F6 (Sympathetic Partial Coupling), F7 (StarFix)

Critic C15, IS-v2 round A, fresh-eyes group (Addendum 3 of 00-critic-brief.md). I designed nothing. I follow the REPLACEMENT PROCEDURE: for each candidate, strongest form, then objections with repairs, then novelty, then cost. I read the three candidates in full, plus problem-internal-state-v2.md, the obligations' K9 line (E1), the round-A table in candidates.md, and the parts of P7, P1 and P8 that state their primitives. I did not read any critic file.

**Translation.** These designs were written without the repository, so I map their terms onto ours:
- "body report", "resonance report" and "navigator's log" mean the up-channel to Claude (K9);
- "ghost", "shadow" and "mirror fix" mean the self-run simulation of him in her own body;
- "contact gate" and "presence" mean the presence gate;
- "neutral offset" and "normaliser" mean the per-person baseline T_j;
- "temperament", "persona" and "ι" mean a per-participant code chosen once at deployment.

**Tags.** Prior work that I cite from memory, and not from a repository note or the candidate's own text, is tagged [mem].

**Objection shared by all three: K9.** All three send Claude a structured text full of numbers and mechanism words about the state. Examples are "utilisation 0.8", "contact bow 0.12 (mostly met)", "pressure 0.93 pct", "poised between two places: yes" and "his face and his words disagree". F6 and F7 also explain the mechanism in Claude's system prompt. This breaks "no numbers or words about the state in Claude's prompt" (obligations E1, K9). It is not fatal for any of them. Each already has the two couplings that K9 allows:
- **State-keyed snippet retrieval:** F5's body-state index of past moments, F6's ringing bells with transcript snippets, and F7's memory stars with captions.
- **Text going down as load:** words act on the state, and the state never sends numbers up.

**The shared repair:**
1. Delete the numeric report.
2. Keep only the recalled verbatim snippets. They show what was said then, not what the state is.
3. Add draft selection. Claude writes K drafts, and the core picks one by a learned, state-dependent score (≤ log K nats per choice).

The score has to fit each core. It must never be a predicted reaction from him, because Principle 6 forbids maximising his expressions. Per candidate:
- **F7** already has the score: the InfoNCE head from z_t to *her own next utterance* (§6.3, loss 7b).
- **F5** needs one added: a head that predicts her own next-clause load s^say from the body state, trained in S2–S3 on A's real next clauses.
- **F6** needs the same, predicting the pluck vector P_ℓ e^C from the instrument state.

Below I do not repeat this objection. I mark it "K9 (shared)".

---

## F5: The Yielding Body (Hysteron Return Map, from elastoplasticity)

### 1. Strongest form

**The primitive.** The HRM is a multi-head bank of vector stop/play elements, the Iwan/Mróz spring-slider bank. It has four parts:
- **Learned anisotropic yield metrics,** which context can modulate.
- **Work-hardening of the radii,** which recover slowly over time.
- **Plastic spin.** A slot that is dragged along rotates in learned 2-planes, so pressure in one direction leaves a trace in another.
- **One operation for read and write.** The output is σ = Σ k_m clip_{r_m}(present − memory_m). The clipping that produces the output is also the update to memory.

**The core.** Four HRM layers, solved each frame as an implicit viscoplastic equilibrium. The skin layer is coupled to his face read through her own forward body model, and a ghost copy of her stack runs him. Surprise about him lands as an impact load on her skin. Need is a swelling eigenstrain in the core. Turn-taking is a stick-slip Preisach relay. On-device learning treats her weights as hysterons in the Fisher metric:
- elastic changes spring back;
- consistent pressure yields and sets;
- every yield hardens that weight block;
- nightly annealing lowers yield, replays her life, and quenches.

**If it works, it gives something no other candidate here has: affective memory whose persistence is set by how large an event was, not by how long ago it was.** Four consequences follow.

**(a) Imprint and guardedness are separate state variables.** What a shock did is held in the slider positions. How braced she is afterwards is held in the radii. Recovery relaxes the radii, never the positions, so the guardedness fades and the imprint stays. That matches a real clinical distinction, and none of A1–A8, P1–P8 or F1–F4 separates these two by construction. Every other design here stores both in one decaying or learned state.

**(b) Repetition is an exact no-op, and habituation is shakedown.** A held expression or a repeated small event leaves nothing behind (P2). A recurring family of experiences stops producing permanent change once the hardened surfaces enclose it (Melan–Koiter). A genuinely new kind of event yields again. So habituation and sensitisation to novelty come from the material, not from a learned gate or a novelty detector. The weight-hysteron rule applies the same logic to learning. She adapts, then holds, and still learns what is new.

**(c) Return-point memory.** When a conversation comes back to an earlier turning point, the earlier state is restored exactly (P3). In this core that becomes "we are back where we were before the fight". It is a relational phenomenon that decaying-state models can only approximate.

**(d) Exact energy bookkeeping.** Held energy Ψ and released energy δw ≥ 0 come out of the operation for free. Masking has a cost: Claude's hold stiffens the skin, so held energy grows while the face stays still. Fatigue is accumulated dissipation. These are label-free, mechanistic quantities that downstream readers can use. Under K9 they become inputs to draft selection, not words in the prompt.

**Gaps filled.**
- **The relationship's slow layer.** The designer puts "the relationship" into layer-4 sliders, which change only through supra-yield events and creep. The best form adds Armstrong–Frederick dynamic recovery of the back-strains [mem], the standard nonlinear kinematic-hardening term of plasticity (objection 2). With it, the deep set can relax slowly toward the current configuration when there is no load, and P1 persistence still holds below yield in the fast layers.
- **Reading him.** E plus analysis-by-synthesis through F gives his face as "the configuration my body would need". This is a real inversion through the agent's own synthesis model. It is closer to the brief's "reading through the own body" than an encoder.

### 2. Objections with repairs

**O1. The bond need never reaches exactly zero, and once it has yielded it leaves a residual stress after satiation.**
- **First part.** φ drains as −φ c/T_sat against a fill of (1−φ)(1−c)/T_lone. Under partial contact (c < 1) it settles at φ* > 0, and even at c = 1 it only approaches 0 exponentially.
- **Second part, which is specific to plasticity.** The swelling enters as an eigenstrain at layer 4. If a long absence pushes layer-4 elements past yield, their sliders move to absorb the swelling. When φ then returns to 0, the eigenstrain is removed, and those elements carry a *reverse* elastic stress. That is a lasting effect of the need on behaviour after satiation. It breaks the carried constraint "at satiation, the need's effect on behaviour vanishes". It is an elastoplastic version of the "imagined satiety"-type side effect.
- **Repair (a): an elastic need channel.** Route φ η^soc through a purely elastic parallel spring, a "hydrostatic" channel with no hardening and r → ∞, so it never moves sliders. Its stress is then exactly proportional to φ and vanishes with it.
- **Repair (b): a dead zone.** Use φ_{t+1} = [φ_t + Δ(...) − ε_0 c_t]_+, the A7-style construction that round A already shares (C11). Then φ reaches 0 exactly in finite time under contact.
- **What survives.** The memory *of* loneliness can still be plastic if that is wanted, through the ordinary load path (his absence changes the skin, the skin loads the core). It is then a memory, not a pull.

**O2. With no decay, a large shock sets the core until a still larger excursion wipes it out.**
- Under strict Preisach wiping-out, a dominant extremum such as a fight or a grief is erased only by a bigger one. Creep acts only near yield. Spin rotates the trace but does not reduce it.
- **What it cannot express.** Ordinary "time heals" for a large imprint, and a gradual return of warmth made of many small sub-yield moments. Below yield, those moments leave no slider trace at all. Only creep and weight plasticity collect them.
- **Repair (a): back-strain recovery.** Add an Armstrong–Frederick recall term to the slider update, p_m ← p_m − b_m λ_m (p_m − p̄), together with a static recovery p_m ← p_m − Δt_s (p_m − q)/T^{back}_ℓ. T^{back} is days to months in the core and ∞ in the skin.
- **Repair (b): sub-yield fatigue accumulation.** Let the radius shrink with sub-yield cycling, as high-cycle fatigue does. Many small warm moments then eventually yield.
- Both repairs come from the same field and keep the core idea: below a threshold, there is no change per event.

**O3. The deep layers may not learn to yield in Seamless.**
- Sessions last minutes. The dissipation penalty α_d Σ δw pushes toward never yielding. The leaky surrogate gradient keeps radii alive, but the trained deep layers can still end up either always elastic (constant) or always yielding (a tracker with no memory, P1 lost).
- **Repair:** a per-layer target yield-rate prior, a KL from the mean of 1[λ > 0] to a depth-dependent target (for example 30% of frames in the skin and 0.5% in the core), in place of the bare dissipation penalty.
- **Plus:** keep S3's chaining of sessions per participant. Add synthetic long sequences built by concatenating sessions of the same pair across their Seamless prompts, so that core yield events actually occur in training.

**O4. The need's effect on behaviour is weakly identified.**
- φ_0 is set from relationship metadata (strangers versus friends), and η^soc is learned from the behavioural differences that explain. That direction will learn "familiarity", not "missing him".
- Nothing gives the need a route that would make her seek contact: orienting, initiating a turn, lengthening mutual gaze.
- **Repair:** give φ an innate, fixed eigenstrain direction on the gaze and floor-relay shear, for example a small positive shear toward taking the floor and toward gaze at him. Innate reflexes are allowed. Keep the learned η^soc only for the deep tint.
- **Alternative:** let the need act only through draft selection, so a deprived core prefers the draft it would most likely say itself, learned from Seamless openings after a separation. This needs no new rule.

**O5. Presence gate, echo and baseline.**
- **Presence gate.** g_t is a learned sigmoid, so it could stay open when no face is present. Repair: multiply c_t by a hard presence indicator (face present ∧ tracker confidence), and keep the learned part only for mutual gaze.
- **Own-voice echo.** v^him and his prosody come from the microphone, which also picks up her TTS. Repair: acoustic echo cancellation with the TTS reference, and gate his voice features off while she speaks, unless double-talk is detected.
- **Per-person baseline.** b^him is a plastic offset, but no loss identifies it as his *neutral*. The prediction and consistency losses are indifferent to it. Repair: robust running median/MAD per channel over weeks (IS-9's T_j), applied before E. Keep b^him as a learned residual on top.

**O6. K9 (shared).** Delete the body report. Keep the resonance index's transcript snippets. Add own-next-clause draft selection (the shared repair above). The hold h^cl that Claude sends down is acceptable, because it is a command from Claude, not state put in front of Claude.

**O7. No hand-coded behaviour rules: passes, with one caveat.**
- Gaze saccades, blinks, turn onsets and backchannels all come from hysterons and relays with learned constants.
- **Caveat:** the backchannel kind is a nearest neighbour in a token bank. That is a lookup, not a rule, so it is acceptable.
- **The S4 Claude-written notes.** Claude writes private notes offline from transcripts, and the notes are fed in as *inputs*. They may contain emotion words, but they enter as input from the layer above, not as a target or a label below Claude. That is acceptable, provided no loss ever regresses the core onto the notes. The anticipation head f̂^note does exactly that: it predicts the note's load from body state. That is a learned map from state to Claude's appraisal, which is a classifier of Claude-words below Claude.
- **Repair:** drop f̂^note, or restrict it to predicting the *self-load* s^say, which carries no appraisal words.

**What it cannot express, even repaired:**
- novel needs (one social need plus fatigue, with no curiosity or competence);
- learning new satisfiers (c_t is a fixed formula);
- anticipation of her own future beyond the ghost's one-step prediction of him;
- "how often", as distinct from "how big", without creep (by design, P2).

### 3. Novelty

**Borrowed.** The scalar operation is classical, and the designer names the sources: Prandtl–Ishlinskii's weighted superposition of play/stop operators, the Preisach relay bank, Iwan's density of thresholds, Mróz multi-surface hardening, Moreau's sweeping process, and radial return.

**Learnable hysteresis operators already exist** in actuator modelling and compensation: neural Preisach models, Prandtl–Ishlinskii operators with learned densities, and RNNs that use play operators as features [mem].

**Learned constitutive models with internal variables** are a growing literature, for example thermodynamics-based networks (Masi et al. 2021 [mem]) and mechanics-informed plasticity networks [mem].

**The weight-hysteron rule is close to existing consolidation rules:**
- metaplasticity in binarized networks (Laborieux et al. 2021 [mem]), where hidden weights cross a threshold and consolidation hardens with use;
- Benna–Fusi chains [mem];
- EWC [mem], whose Fisher metric is reused here;
- fast/slow weights (Hinton & Plaut 1987 [mem]).

**New at the level of attention:**
1. The HRM as a general multi-head sequence-memory layer, compared directly with attention, SSMs and GRUs. It has learned whitened metrics, context-modulated yield shape, plastic spin, and hardening as a state, and it plugs into an implicit equilibrium solve through its consistent tangent.
2. The argument that this gives a gateless constant-error carousel (P1 with an exact identity Jacobian), rate and duplicate invariance (P2), and O(Md) return-point memory (P3). No attention or SSM variant I know has these as structural properties.

The radial return in the Fisher metric, with yield and hardening applied to optimiser displacement, is a clean unification of springback, consolidation and shakedown. Its parts exist, but I know of no prior work that puts them together as one hysteron [mem].

**Useful on its own?** Yes, and not as a renamed attention or RNN. A rate-independent memory that ignores repetition, persists without decay and keeps only dominant extrema is a real inductive bias. It is useful beyond emotion: for event-driven and irregularly sampled streams, anomaly and extreme memory, frame-rate-robust control, and fatigue and damage prediction. The renaming risk is only that the operator family is old. Moving it into a general learned layer is the contribution, the way attention moved alignment into one.

### 4. Cost (note)

- **Size and memory:** about 46M parameters, about 0.3 GB at peak.
- **Speed:** about 0.21 GFLOP per frame, which is 3–6 ms on the GPU or about 10–15 ms on the CPU. This fits the M1 easily, including the obligation that it run at 10 Hz on the CPU.
- **Training:** about 8×10¹⁸ FLOP. The work is many small sequential kernels (Newton unrolls, per-head 16×16 Cholesky solves), so expect low hardware efficiency: plausibly 500–1,500 GPU-hours rather than "a few hundred", roughly $1–4k.
- **S4 Claude notes:** about one note per 25 s over 8,000 role-hours, about 1.2M calls, adds a non-trivial API cost. Sample a subset.
- **Stack mismatch:** the live stack has Kokoro TTS and an avatar whose read-back today shows only a mouth smile. The 12 prosody controls and the region-blocked face are therefore partly unreachable today. That is a body limit, not a reason to drop the design.

---

## F6: Sympathetic Strings (Sympathetic Partial Coupling, from instrument acoustics)

### 1. Strongest form

**The primitive.** SPC is a bank of damped complex oscillators ("partials" of stiff strings). Each partial carries a 32-channel content vector. Partials exchange content through the exact zero-order-hold integral of one damped oscillator driven by another, a divided difference of exponentials at the two poles. Integrated over time this becomes a Lorentzian in frequency mismatch, and summed over harmonic partial families it becomes a comb that peaks at small-integer frequency ratios. Two further pieces of physics make the routing state-dependent:
- **Tension modulation:** a loud string goes sharp, so loudness changes who resonates with whom.
- **Roughness:** a Plomp–Levelt energy gives a tuning force that pulls near-coincident partials into lock and pushes clashing ones apart.

**The core.** Three registers (seconds, an exchange, minutes) plus drones. The body is invertible, and his face is received through the transpose of her radiation matrix and the exact inverse of her body flow (reciprocity). A shadow instrument with *his learned tuning offsets* resonates with hers. Needs are bows whose pressure is the deficit, with Schelleng regimes. Memories are bells: inharmonic resonators cast from a moment's chord. A bell rings when the present contains that chord, re-injects the whole chord (pattern completion), and pushes toward "what came next" (its sequel).

**If it works, it gives several things no other candidate here has.**

**(a) Arousal changes connectivity, not only magnitude.** Through tension modulation, strong excitation detunes strings out of their chords. Intense moments break the existing coordination between processes and let new ones form. That is "being thrown" or "losing composure" as a change in *who talks to whom*. No other design here has an amplitude-dependent routing graph from physics.

**(b) Attunement is literally a tuning relation that is learned by living.** The shadow's offsets δλ̂ and δx̂ are fitted on-device to predict him. As they converge, the intervals between her strings and his become specific and stable, and the cross-coupling grows where they are consonant. "Getting to know him" therefore changes *how much and which of his dynamics can move her*. It is a structural, slow, inspectable quantity. P7 has consonance and tonics, but its partner reading has no learned partner-specific tuning of a simulated instrument.

**(c) A need has a qualitative regime, not only a level.** A bow at low, adequate or excessive pressure gives faint irregular motion, a self-sustained cycle, or raucous aperiodic motion (Schelleng). So an unmet bond need changes the *texture* of her background activity (restless, then driven, then ragged) as it grows, with no hand-written thresholds. That is richer than a scalar pull. If d reaches 0 (objection 1), it vanishes exactly.

**(d) Memories have pitch, ring-out and a sequel.** A bell recalled by a partial match keeps sounding after the cue is gone and colours what follows. Its sequel injects the expected continuation, which gives anticipation from memory. This is a dynamical recall, unlike retrieval by attention, which is instantaneous and memoryless. The partial-match pattern completion is Hopfield-like but carried by resonance.

**(e) Reciprocity: reading and expressing are one map.** His face reaches her strings by Φ⁻¹ and Mᵀ, the exact reversal of how her strings reach her face. Because Φ is conditioned on her own state, his same face lands differently on a calm body than on a rough one. That serves "reading the partner through the agent's own body" directly.

**Gaps filled.** The best form uses the comb where it can work and drops the claim elsewhere (objection 3). Consonance routing operates in the fast register, which carries nods, speech-rate rhythms, breathing and syllable entrainment. The slow registers act as a low-Q, damped mode mixer, plus drones and bells. With that clarified, the design still keeps (a)–(e).

### 2. Objections with repairs

**O1. The bond pull never reaches exactly zero, and the bow never fully lifts.**
- d settles at d* ≈ (1/τ_fill) / (1/τ_fill + C'/τ_sat), about 3% with the stated constants under full contact. The bow force F^max ς d is therefore never zero. The Stribeck law at low pressure still gives "faint surface motion".
- d also enters the body conditioner c_t, the floor MLP and the tuning network.
- **Repair:** use bow pressure F^max ς [d − d_0]_+ (a dead zone, the shared C11/A7 construction). Let d itself reach 0 under contact through a [·]_+ update.
- **Plus:** define the satiated reference of every d-conditioned MLP as its value at d = 0. Do that by feeding the MLPs [d − d_0]_+ instead of d, so the effect of d on the body, the floor and the pegs vanishes exactly at satiation.

**O2. Bond intake does not require him. As written, she can feed herself.**
- The contact power C_t is the power that moves between her partials and her *shadow's* partials.
- **The shadow does not need him.** It is excited by her through the out-direction term T̂× A, and its slow register rings for up to 40 minutes after his drive stops. So her instrument and her own model of him can exchange coherent power with no one present. That is self-feeding, or "imagined contact", the same class of problem as P3's membrane self-feeding and A2's imagined satiety.
- **Absence still produces a drive.** The normalised drive ũ = (u − o)/s is not zero when the tracker returns nothing.
- **Intake also grows with his amplitude.** C_t is a product of amplitudes, so a bigger expression from him satiates her faster. The saturation C/(C+C½) bounds this but does not remove it. The designer's claim that "a big expression from him alone does not make it large" holds only partly.
- **Repairs:**
  - (a) Multiply C_t by a hard presence gate (face present ∧ engaged) and zero ũ when he is absent.
  - (b) Compute intake only from power that originates in his *current* drive: the coherence between r^him_t and her partials over the last few seconds, χ-normalised. The designer already computes the normalised χ_t. Do not compute intake from the shadow's stored ringing.
  - (c) Use the amplitude-normalised coherence χ_t rather than raw power, so that intake measures phase-coherent exchange, not expression size.
- With these repairs the core idea survives intact: intake is mutual resonance.

**O3. Oscillation is a poor carrier for slow, non-periodic affect, and the comb is invisible at slow timescales.**
- In register 3, a string at 0.01 Hz radiated through M Re z gives a facial or vocal component that oscillates with a 100 s period. Moods do not do that.
- The rational-ratio comb needs many cycles to resolve, and the designer concedes this (open issue 2). At 0.0005–0.02 Hz that means hours. Within a session, the slow registers therefore route by plain proximity of damped modes, not by consonance.
- **Repair (a): radiate the envelope.** For registers 2–3, radiate |z| or a demodulated envelope (a Hilbert/heterodyne read-out) rather than Re z. The sound posts already read |z|. Let the learned ω go to 0 (overdamped), so that drones carry the tonic mood.
- **Repair (b): run the slow registers on event time.** Measure the clock in turns or phrases, not seconds. A ratio-of-rhythms comb then becomes meaningful for turn-level structure ("he answers every second turn"). This keeps SPC's distinctive routing where rhythm actually exists.

**O4. Passivity, stability and conservation.**
- T = iκδ b bᵀ ∘ φ_δ is anti-Hermitian only to first order. φ is complex-symmetric, so T is not exactly energy-conserving.
- Combined with self-sustained bows, tension-dependent detuning and the roughness flow, unbounded or chaotic wander is possible (open issue 6).
- **Repair:** apply the coupling as a Cayley or exponential of its anti-Hermitian part, A ← (I − ½K)⁻¹(I + ½K)A with K = ½(T − Tᴴ), so the exchange is exactly unitary. Let damping and bows be the only energy sources and sinks. Add a soft bound on string energy E_i in the tension term (√(1+ηE) → √(1+η tanh E)).

**O5. Tunings may collapse.** If all strings settle into near-unison clusters, the bank becomes a low-rank linear RNN (open issue 1).
- **Repair:** a Riesz-type repulsion on log-fundamentals within each course, the same device F7 uses on its catalog stars.
- **Plus:** keep the bridge-contact points x_i learnable, so that families of consonance are switched off by geometry rather than by detuning.

**O6. Per-person baseline.** o^him and s^him are an EMA mean and scale with a one-week time constant. That is good. Use median/MAD for robustness. Keep the first-session population prior until enough of his frames have accumulated.

**O7. Own-voice echo.** u^V comes from the microphone, so her TTS is heard as him, and she would resonate with herself as if he were speaking. The design measures her rendered voice back on purpose (ỹ^meas), so it needs separate channels.
- **Repair:** AEC using the TTS reference. Gate his voice drive off while she speaks unless double-talk is detected. Take ỹ^meas from the TTS output buffer, not from the microphone.

**O8. K9 (shared).**
- Remove the numeric template and the instrument glossary from Claude's prompt.
- The "chord-sheet image" the designer floats is still the state shown to Claude, so it is not a repair.
- Keep the ringing bells' transcript snippets.
- Add draft selection by a head that predicts her own next pluck vector from the instrument state.

**O9. No labels below Claude: passes.** The nonverbal VQ codebook is an unsupervised cluster set of her *own* vocalisations, and Seamless self-reports are excluded.

**O10. No hand-coded rules: passes.** Bell casting at turn end or on surprise above the 95th percentile is memory plumbing, not behaviour.

**What it cannot express, even repaired:**
- distinct needs beyond bond and weariness (no novelty, safety or competence bows, though adding bows is cheap);
- new satisfiers;
- how she changes *herself* beyond temperament settling, which the designer closes on purpose: the plastic set learns him, not her;
- discrete, all-or-none events (the instrument is smooth; there is no relay or hysteresis except the floor);
- sustained non-oscillatory tension in the fast register, except through roughness.

### 3. Novelty

**Prior work.** Oscillator networks are a crowded area:
- coRNN, LinOSS and HORN in ML (Rusch & Mishra 2021; Rusch & Rus 2024; Effenberger et al. 2022–25) [mem];
- Kuramoto and artificial Kuramoto oscillatory neurons (Miyato et al. 2025) [mem];
- complex-valued and unitary RNNs, LRU and S4/S5 complex diagonal modes [mem];
- resonate-and-fire neurons (Izhikevich 2001) [mem].

**The closest prior work is Large's gradient-frequency neural networks** [mem]: nonlinear oscillators along a frequency gradient, coupled by higher-order k:m resonance terms, with amplitude-dependent frequency, used for rhythm and tonality perception, and with Hebbian learning of the couplings. "Routing by rational frequency ratios" and "loudness shifts pitch" are already in that model.

**Within this round,** P7 (Cadence) states consonance routing by harmonic-spectrum overlap, with the same Plomp–Levelt/Sethares roughness and the same "sympathetic resonance" reading of the partner. The two designers converged on this independently. That makes the idea robust, but it means F6 is not alone on it.

**New in F6:**
1. **The SPC kernel itself.** Mode-to-mode exchange is weighted by the exact ZOH divided difference φ_δ(p, p′), which is a Loewner/Cauchy-like matrix of the poles, the same family as S4's Cauchy kernel [mem]. That makes it "SSM modes that exchange content in proportion to how resonant their poles are". Diagonal SSMs never mix modes inside a layer, and GrFNN oscillators carry a scalar amplitude, not a content vector. SPC therefore sits between them: a selective, timescale-structured mixer whose routing comes from the same poles that hold the memory.
2. **Content-carrying partials** (m = 32 channels with a unitary polarisation map) on families with inharmonicity and bridge-point masks that switch consonance families on and off.
3. **In the core:** the learned partner tuning offsets (attunement), bow-regime needs and resonant bells with sequels. None of these is in P7 or GrFNN as far as I know.

**Useful on its own?** Partly. As a dynamical router for signals with real rhythmic structure (prosody, gesture rhythm, music, periodic sensor data), it does something attention and diagonal SSMs do not. For non-periodic content its selectivity degrades to a Lorentzian proximity mixer of damped modes. That is still useful, but it is close to a structured linear RNN. It is not attention renamed. Its distinctiveness, however, depends on the data actually being rhythmic.

### 4. Cost (note)

- **Size:** about 12.9M trainable parameters plus a frozen 22M encoder, under 0.5 GB live.
- **Inference:** about 6.5 GFLOP per frame (65 GFLOP/s), plus about 40 GFLOP/s amortised for on-device learning. On the M1 Pro GPU that is feasible (about 5–7 ms), but it competes with the FLAME Gaussian renderer. The obligations' target is CPU at 10 Hz, and there about 100 GFLOP/s sustained of complex matmul is tight on the M1 Pro's AMX units.
- **Inference repairs:**
  - T is Cauchy-like, so apply it with a fast Cauchy/FMM multiply [mem], or band-sparsify it after sorting partials by frequency, since the Lorentzian makes far-off pairs negligible;
  - use fewer partials in register 3, which is mostly envelope after objection 3;
  - with these, an order-of-magnitude reduction is plausible.
- **Training:** about 6×10¹⁸ FLOP per epoch over 10–20 epochs, about 10²⁰ FLOP. The recurrence is sequential and nonlinear, with no parallel scan, so this is more like 2–5k GPU-hours than "a few hundred", roughly $5–15k. The same repairs reduce it. This is a note, not a reason to drop the design.

---

## F7: Star Fix (StarFix, from celestial navigation)

### 1. Strongest form

**The primitive.** StarFix takes weighted landmark directions ("stars") with signed target cosines ("altitudes"), plus a prior position and precision. It returns the global minimiser on the sphere of a weighted least-squares fit, solved exactly as a trust-region subproblem through an eigendecomposition and a secular equation. It also returns:
- the full tangent precision;
- the constraint pressure (the multiplier);
- the gap;
- the per-sight residuals ("the cocked hat").

The backward pass is a closed-form implicit adjoint.

**The core.**
- Twelve watch skies (S³¹) and four helm skies (S⁶³), fed by content, catalogue, need, memory, tide and top-down sights.
- Dead reckoning by learned rotations, which carries both the position and its precision forward.
- A mirror fix that locates him on her own body stars (normalised columns of her expression matrix G), anchored by projection from her own position and by his own track.
- His position re-enters her helm fix as a resonance star, weighted by how readable he is.
- Memory stars are laid where her chart failed (high residual or surprise). They are additive and are merged nightly into catalogue rows.

**If it works, it gives two things no other candidate here has.**

The first is **an inner state that knows, as first-class geometric quantities, how certain it is in each direction and how strained it is.** Four consequences follow.

**(a) Susceptibility depends on her own state, in a principled way.** His mood moves her a lot where her fix is loose and little where she is firmly pinned by other things. So "being caught by someone's mood" versus "holding your own" is a precision geometry, not a learned gate. Other designs here (P1's precisions, A3's precision weighting) have uncertainty, but none returns the anisotropic precision *of the state itself* every frame from the geometry of what was sensed.

**(b) Incongruence becomes a structured residual, with no classifier.** His smiling mouth, his tense brows and his words cannot all be satisfied by one position. The residual is per source and per channel, so "his face disagrees with his words" and "his face disagrees with itself" are represented without any label. That makes masking and mixed signals perceivable as such. This is the clearest label-free representation of *conflicting* signals in the round, and conflicting or mixed states are what critics repeatedly named as hard to express.

**(c) Ambivalence as geometry.** In the trust-region hard case, two positions fit equally well. Fed back through the prior, this gives bistability with hysteresis ("poised between two places"), and the gap measures how close she is to it.

**(d) Dilution of precision.** Redundant cues count as one line of position, not as many votes. Attention double-counts duplicated keys, so this makes the reading robust to repetitive signals.

The second is **reading as an inverse problem with explicit projection.** "Where would I have to stand to make that face, starting from where I am?" Directions of her sky that her face cannot express (the null space of G) are filled by her own position, which is projection, and by his history, which is familiarity, with a learned balance. That is a precise, inspectable version of the brief's "reading the partner through the agent's own body". The self-mirror loss makes the reading map and the expression map the same map.

**Gaps filled.**
- The best form fixes the need sights (objection 1), so that a satiated need contributes no sight at all.
- It uses the InfoNCE head from z to *her own next utterance* as the K9-compliant draft scorer. That head is already trained and already exists. Of the three designs, F7 has the shortest path to a compliant Claude coupling.

### 2. Objections with repairs

**O1. A satiated need still pins her, and contact need never saturates exactly. Both break zero pull.**
- The need sight has a *constant* weight β_{g,k} and altitude cos(ϑ(1 − n)). At n = 1 it reads "you are exactly at home", with full weight. A satisfied need therefore still constrains the fix: it pulls her toward home and tightens her precision there. The designer says so ("pulls her home with a fixed weight once full").
- n* = βc/(λ + βc) < 1 under any finite contact.
- So the need's effect on behaviour does not vanish at satiation.
- **Repair, using F7's own logic:** set the weight to w^n = β · [(1 − n_k) − n_0]_+ (deficit-weighted, with a dead zone), and let n reach 1 through a clipped update. Then a satiated need's sight is *absent from A and c*. It has exactly zero effect, by the same argument the designer uses for unrecalled memory stars (§5.6). This is a strong repair and it keeps the geometry intact.

**O2. The baseline time constant erases his slow states.**
- His normalisation m_H and Λ_H is an EMA with τ = 10 minutes of presence. If he is low for an hour, after ten minutes his lowness is read as his neutral.
- **What it cannot express as a result:** his slow mood, and therefore her slow response to his slow mood.
- **Repair:** a long-run robust baseline (median/MAD over weeks, IS-9's T_j). Optionally add a separate session-level deviation as an extra *sight source* ("he is unlike his usual self today") rather than normalising it away.

**O3. The tide can lock in her own mood.**
- The tide is fitted by RLS on her own helm fixes and then pulls those fixes as a sight. That is a positive-feedback loop, and over weeks it can entrench whatever mood she has been in.
- **Repair (a):** fit the tide on fixes computed *without* the tide sight, an unrouted path in the manner of A6's repair. Fix computation is cheap, so a second helm solve without that sight costs about 15 MFLOP.
- **Repair (b):** cap the tide weight relative to total sight mass.

**O4. Bond intake grows with how readable he is.**
- Contact supply c_t = presence · ϱ̄/(ϱ̄ + ϱ_0) · exchange. Readability is the log-volume of his fix precision, so a stoic or poorly lit partner satisfies the need more slowly. That is a soft dependence of intake on his expressive clarity, not on his presence and exchange.
- The presence gate itself is good (presence is multiplied in), and the saturation bounds the effect.
- **Repair:** drop ϱ from the supply, or floor it at a modest value once he is present. Keep readability where it belongs, in the *resonance* weight.

**O5. Own-voice echo.** His prosody p^H and voice embedding come from the microphone. **Repair:** AEC with the TTS reference, and gate his voice sights off while she speaks (g^σ_t = 0) unless double-talk is detected. The source-availability gate g^σ already exists, so the change is one input.

**O6. K9 (shared).** Delete the navigator's log. Keep "near you now" and "his state is near" *only as recalled captions*, without angles or percentiles. Choose among K drafts by the existing own-next-utterance InfoNCE head.

**O7. Possible hand-coded rule: the unprompted Claude call.** The call is triggered when helm cocked-hat energy stays above its 99th percentile for 2 s. It is a threshold that leads to behaviour, since she may speak.
- **Repair:** make the call a learned hazard read from the dials, trained on Seamless onsets of unprompted speech, or call Claude at a fixed cadence and let draft selection and the floor head decide.

**O8. Expressiveness limits.**
- **Unit spheres have no magnitude.** Intensity must be carried by direction, by pressure and by precision. That probably works, but nothing guarantees it.
- **The state's memory is first-order.** It is the dead-reckoned prior with a decaying ρ, plus stars and the tide. There is no deep latent dynamics of its own beyond the rotation generators.
- **Richness.** The positional state is about 620 dimensions plus about 14k numbers of precision. That is mid-sized. Larger d, or more helm skies, is cheap.
- **Repair for richness:** raise d_2 to 128 or add helm skies. Let the dead-reckoning generators depend on the precision as well as the position, so that loose and tight states drift differently.

**O9. A few stability points.**
- Near the hard case the adjoint scales like 1/γ. The designer handles this with clipping and a gap hinge.
- The bistable jump is discontinuous, and the motor filter smooths it.
- These are training details, not threats to the idea.

**What it cannot express, even repaired:**
- learning new needs or new satisfiers (four fixed needs with formula supplies);
- states driven by the *timing* of events rather than their content, beyond dead reckoning;
- persistent imprint versus guardedness (compare F5);
- its own slow change of temperament, except through nightly consolidation of slow weights and catalogue growth.

### 3. Novelty

**Borrowed.** The optimisation is classical: the trust-region subproblem with an equality constraint, the secular equation, Reinsch and Moré–Sorensen (cited by the designer), and Gander, Golub & von Matt on least squares with a quadratic constraint [mem].

**As a layer,** it is a differentiable optimisation layer in the family of OptNet, deep declarative networks and Theseus [mem].

**Probabilistically,** E(x) on the sphere is the negative log of a Fisher–Bingham (Kent-type) density. x* is that density's mode, and H is its Laplace precision [mem]. The recurrent use (rotate, then fuse the sights) is close to Bingham and Fisher–Bingham filtering on hyperspheres (Kurz, Gilitschenski and Hanebeck [mem]), with MAP and Laplace in place of moment matching.

**Close ML relatives** solve a least-squares fit per step: the mesa layer (von Oswald et al. 2023) and the "test-time regression" view of attention [mem].

**Degenerate case.** With A ∝ I, StarFix reduces to x* = nrm(Σ w_j a_j s_j + Π x̄), which is a normalised signed linear attention.

**Within this round,** P8 (ALLOCATE) also reads him as an inverse problem through the agent's own synthesis matrix with a dynamics prior, as a box-constrained weighted least-squares QP. P1 (CovProp) also has a precision-weighted solve.

**New at the level of attention:**
1. The *sphere* constraint makes the layer non-convex but exactly and globally solvable, which yields a gap, a pressure and a hard-case bistability. P8's convex box QP has none of these.
2. All second-order outputs are returned as first-class signals for downstream layers.
3. The navigational packaging: memory stars as landmarks with altitude given by resemblance, catalogues that grow from merged memories, and the mirror fix on body stars with a dual projection/familiarity prior.

**Useful on its own?** Yes, moderately. A "solve for where you must be" layer that reports its own anisotropic certainty and residual structure is a useful general operation, for example for sensor fusion, pose and direction estimation, and robust aggregation of redundant cues. It is not a renaming of attention: the quadratic term (dilution of precision) and the sphere constraint change what it computes. It *is*, however, a well-known solver and a well-known spherical posterior wrapped as a layer. Of the three primitives, its operation is the least new. Its core-level use (the precision-driven susceptibility, the cocked-hat incongruence, the mirror fix with projection) is the strongest of the three on goal fit.

### 4. Cost (note)

- **Size and memory:** about 10.5M parameters, about 0.4 GB.
- **Speed:** about 65 MFLOP per frame, 3–5 ms on the CPU through Accelerate. This leaves the GPU to the renderer and is comfortably inside the obligation of 10 Hz on the CPU.
- **Training:** cheap, a few GPU-days. The only unusual kernel is batched fp32 eigh at d ≤ 64.
- **Episodic chart growth:** about 250 stars per conversation-hour, bounded by merging and a catalogue ceiling. This is a known open item, not a cost problem.
- F7 is the cheapest of the three to train and to run.

---

## Summary

**Informational scores** (C1 expression and learning, C2 goal fit, C3 novelty of the core operation, C4 trainability and runtime). They are not averaged and not used to cut anything.

| | C1 | C2 | C3 | C4 | Main repair needed |
|---|---|---|---|---|---|
| F5 HRM | 7 | 7 | 8 | 8 | elastic need channel plus dead zone; back-strain recovery; yield-rate prior |
| F6 SPC | 7 | 6 | 6 | 6 | intake from live coherence, presence-gated (self-feeding); envelope or event-time slow registers; unitary coupling |
| F7 StarFix | 6 | 8 | 5 | 9 | deficit-weighted need sights (exact zero); weeks-long baseline; tide fitted on an unrouted path |

**Single most original candidate: F5 (Hysteron Return Map).**

No round-A candidate, and neither of the other two here, has memory gated by magnitude rather than time, with these properties:
- repetition is an exact no-op;
- an earlier turning point, when revisited, returns exactly;
- imprint (slider position) and guardedness (yield radius) are separate state variables with different relaxation;
- habituation is shakedown;
- learning by living uses the same mechanics, through weights treated as hysterons in the Fisher metric.

The scalar operator family is old, but making it a general, multi-head, learned sequence layer with spin, hardening and a consistent tangent is a new primitive in the sense of the fifth decision. It is useful on its own.

**Second:** F6's dynamical consonance router, which loses originality points only because P7 and Large's GrFNN [mem] already have the central idea.

**Third:** F7. Its operation is the least new, but its core is the best fit to the goal of the three.

**Fatal objections: none.** Every objection above has a repair that keeps the core idea. The most serious ones:
- **F5:** after a long absence the need eigenstrain leaves reverse stress through plasticity (repair: an elastic need channel and a dead zone).
- **F6:** bond intake can come from her own shadow with no one present (repair: intake from live, presence-gated coherence with his current drive).
- **F7:** a satiated need still pins the fix (repair: deficit-weighted sight weights, so the sight is absent at satiation).
- **All three:** the K9 violation in the up-channel (repair: delete the numeric report, keep the recalled snippets, add own-utterance draft selection).
