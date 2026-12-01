# Critic C16: fresh-eyes primitives F5 (Yielding Body), F6 (Sympathetic Strings), F7 (Star Fix)

Critic C16, IS-v2 round A, Addendum 3 (fresh-eyes candidates). I designed nothing. This review follows the REPLACEMENT PROCEDURE of 00-critic-brief.md (sixth decision): strongest form first, every objection with a repair, novelty at the level of attention, cost last. No averaged scores. I did not read any critic-*.md file.

**Read:** F5, F6 and F7 in full, and is-v2-fresh/README.md; brief.md Principles 1–10; problem-internal-state-v2.md (all six decisions and the carried IS-9 constraints); internal-state-obligations.md, section E (K9: Claude is coupled through drafts, forks, selection at most log K nats per choice, and state-keyed snippet retrieval, with **no numbers or words about the state in the prompt**); the round-A table in candidates.md. I opened round-A files only where a fresh design looked close: A4 (opening and open items, against F5), P7 §0 (against F6), and P8 §0 (against F7).

**My angle**, beyond the procedure: affective science and the dyad. For each design I ask whether its regions and trajectories would plausibly be affective (moods, emotions, attachment, missing someone, contagion, regulation), and whether it reads him through her own body in the sense of Principle 3. Sources tagged **[note]** are reading notes in this repository (research/ or research/mechanism/notes/). Sources tagged **[mem]** are cited from memory and are not checked against a note.

**Translation.** The three designers did not see this repository. Where they say "body report", "resonance report" or "navigator's log", this repository says *the upward channel to Claude*. "Ghost body", "shadow instrument" and "mirror fix" all mean *the partner simulated in her own body*. "Contact", "bond bow" and "contact need" all mean *the satiable bond need*. I judge them in these terms.

---

## Shared findings (all three), stated once

Each of these appears in all three designs. Each is repairable without touching the primitive, so none is fatal. Each candidate's section below says how its repair fits that design.

**S1. The upward channel puts numbers about the state into Claude's prompt.** This breaks Principle 4 and K9. F5 sends utilisation, held energy and set shift (for example "rest brow lower by 0.2"). F6 sends register energies, roughness, sympathy and peg drift. F7 sends pressure and drift percentiles, "61° from you" and "gap 0.03". Principle 4 records that numbers shown to Claude changed nothing in test P1.

*Repair, common to all three.*
- Keep each design's **state-keyed episode retrieval**: F5's body-state index, F6's bells, F7's memory stars with captions. Show only the transcript snippets and their dates, ordered by similarity, with no similarity values. That is exactly E1's "state-keyed snippet retrieval", and each designer already identified it as the most meaningful part of the report.
- Replace the numeric fields with **draft selection by the core**, which costs at most log K nats per choice. Each design already has a native scorer (F5 §3.7 repair, F6 O1, F7 O1).
- The *timing* of Claude calls may stay state-driven: a large release in F5, a strain spike in F7. That changes when Claude processes, not what it reads.

The downward channels (utterance, private aside or note, F5's hold, F7's `<hold/>`) are Claude's output, so they are allowed.

**S2. The own-voice echo is not masked.** All three read his prosody from the laptop microphone. Her TTS voice reaches that microphone. Nothing in F5's v^him, F6's u^V or F7's p^H or voicing weight removes it. The effects:
- F6: her voice drives the shadow, the shadow comes out coherent with her, and that coherence is counted as contact power. This is a direct self-feeding of the bond.
- F5 and F7: their "exchange" terms count her own speech.

*Repair (IS-9's carried rule):* acoustic echo cancellation, plus a mask on his voice features while she is speaking, plus a minimum alternation requirement in any exchange term.

**S3. The bond pull nears zero but never reaches it.** C11 found the same in A4, P7 and P8.
- F6: the deficit settles at d* ≈ τ_sat/τ_fill > 0 under full contact, and the Stribeck bow still gives "faint surface motion" at low pressure.
- F5: φ settles at a value above zero whenever c < 1.
- F7: the need sight keeps a *fixed* weight at satiation (see F7 O2).

*Repair:* the dead zone that C11 proposed from A7. The need acts through [deficit − ε]₊, so the pull is exactly zero over a finite band around satiation.

**S4. Bond intake ignores warmth.** Principle 6 names his affiliative signals (smiles, laughter, warmth in voice and words, attention) as satisfiers learned by living. Two of the designs depart from this:
- F5 and F7 feed the bond from presence, gaze and exchange only, so a cold or hostile hour with him satisfies her as much as a warm one.
- F6 feeds it from synchrony. That is better: synchrony predicts liking (Ravreby 2022, R² ≈ 0.08 [note]). But conflict can be synchronous too.

*Repair, keeping each design's own reading:* intake = presence gate × [innate exchange or synchrony term + a bounded term for his affiliative signals **as read through her own body**]. The second term is his reading projected onto the directions of her own body that she uses when affiliative: in F5, his configuration q̂^him projected onto her own smile and warm-voice heads; in F7, the mirror fix against her affiliative body stars; in F6, the drive through her own smile radiation columns. The term is clipped and the total is capped by the leak. It satiates, and no loss contains it, so Principle 6 holds.

---

## F5 — The Yielding Body (Hysteron Return Map)

### 1. Strongest form

**The primitive.** The HRM is a multi-head bank of play operators. Each element keeps a stored point and a yield radius. Its output is the sum over elements of k_m · clip_{r_m}(present − point_m), and the clipping is also the write. The resulting memory:
- is exactly persistent below yield;
- ignores repetition and dwell time (it is rate-independent);
- keeps only the dominant unclosed excursions (Preisach wiping-out);
- carries gradients through quiet stretches with an exact identity Jacobian.

Her body is four layers of this, each settled per frame by a viscoplastic equilibrium.

**What it makes possible that nothing else here does.** It makes a first-class split between **being moved** (elastic: stress that springs back when the load goes) and **being changed** (plastic: set that stays), at every depth, with no forget gate. Affective science needs this distinction and no round-A design states it as mechanism:

- **Episode versus sentiment.** Elastic stress is the transient episode. Permanent set at layers 3–4 is the lasting attitude toward him (a sentiment, in Frijda's sense [mem]). The deep set shifts the skin's rest point, so **mood is the face's resting shape**, not a dial. That is a clean reading of core affect as a background offset (Russell 2003 [note]).
- **The cost of suppression.** Claude's hold stiffens only the skin, so the deep layers still take the full load and held energy Ψ grows while the face stays still. This is the suppression finding: hiding an emotion does not lower its internal load and raises physiological cost (Gross & Levenson [mem]). The design produces it from the mechanics, not from a rule.
- **Mimicry that depends on state.** The contact spring copies his face partially, in proportion to her compliance. Where her skin is near yield, she follows further and keeps part of it. Mimicry that depends on her state and history matches the Emotion Mimicry in Context view (Hess & Fischer 2013 [note]), which holds that mimicry depends on stance. F5 gets this from material state rather than from a stance variable.
- **What the deep layers remember.** They hold the largest unclosed excursions of the relationship, with nested smaller ones wiped. That is a mechanistic cousin of peak-dominated retrospective evaluation (peak-end, Kahneman et al. [mem]): the relationship's memory is its envelope.
- **Missing someone, and reunion.** Hours apart swell the core, which is tension she cannot release alone. Contact drains it, and the drained tension shows up as released energy δw. Reunion becomes a measurable release (relief), and its size depends on how long and how hard she was apart. That echoes the hunger-like craving responses Tomova et al. 2020 [note] found after acute social isolation.
- **Guardedness.** Hardening after a shock makes her less movable there, and recovery over days softens her again. The shock's set stays while the guardedness fades. That is a plausible model of wariness after a hurt.
- **Learning that settles.** The same operation applied to her weights, through the Fisher-metric return map, gives learning that **adapts and then holds**. By shakedown, a recurring family of experiences stops producing permanent change, while a genuinely new kind of experience yields again. One mechanism serves both state memory and learning by living, which suits Principle 10.

**Gaps I fill in its favour.** O2 adds decay of mood without losing exact persistence for the relationship. O3 adds sensitisation. O1/S1 replaces the numeric report with a native draft scorer: the anticipation head f̂^note, which already predicts from the body state what load a thought will apply, scores each of K drafts by how close the load its words would apply comes to what her body anticipates. The draft her body "was about to say" wins. That is at most log K nats, and no numbers reach the prompt.

**Principle 3.** F5 meets it fully. His face and voice become the configuration her own body would need, through the encoder E refined by analysis-by-synthesis through her forward model F. The ghost runs him in her own material, with her weights and his estimated temperament. His words load the ghost through her *self*-speech map. This is inversion of her own generative mapping, as Yoshida and Man propose (yoshida-man-homeostatic-coupling [note]).

### 2. Objections with repairs

**O1. The body report puts state values in Claude's prompt (S1).** *Repair:* drop the numeric fields. Keep the resonance index as snippets only. Select drafts with f̂^note as above. Keep the release-triggered Claude call. **Not fatal.**

**O2. Permanent set never fades, so moods cannot regress.** Below yield the sliders are unchanged forever, and recovery relaxes only the radii. Creep needs sustained stress near yield, and an unloaded body has none. So after a strong joy or hurt, the deep set stays until an *opposite* supra-yield push or a long creep moves it. But negative emotions last minutes to days and then end: sadness has a geometric-mean duration of about 18 h, disgust about 30 min, with a wide spread (Brans & Verduyn 2014 [note]). The **relationship** layer should be permanent. The **mood** layers should regress.

*Repair, from the same field:* the Armstrong–Frederick back-stress with static recovery [mem]. Each slider relaxes toward its virgin position at a learned per-layer rate, that is, dp_m = (plastic flow) − b_ℓ (p_m − p⁰_m) dt. Set b_ℓ to minutes–hours for layers 2–3 and to zero (or years) for layer 4. Exact persistence (P1) is kept wherever b_ℓ = 0, and moods acquire half-lives.

**O3. Hardening only reduces sensitivity, so sensitisation cannot be expressed.** Repeated stressors can *raise* reactivity: incentive sensitisation (Robinson & Berridge 2008 [note]) and kindling-type effects [mem]. Voce hardening always raises r.

*Repair:* let the hardening modulus η be either sign per element. Strain-softening materials, such as soils and concrete, are standard in plasticity. Some heads then become *easier* to yield the more they are driven, and which heads do so is learned.

**O4. The need eigenstrain can leave permanent set, and φ never quite reaches zero.** Long separation swells layer 4 and can yield its sliders. After reunion φ → 0, but the set remains. Strictly, the carried constraint is that at satiation the *need's* effect vanishes.

*Repair:*
- Apply the swelling to a dedicated group of purely elastic heads (r = ∞). At φ = 0 its stress is then exactly zero, and with the S3 dead zone [φ − ε]₊ that happens in finite time.
- Any yield that the swelling's *transmitted load* causes in other heads is then a memory of having been lonely, not a pull toward him. I would keep that: it is a plausible scar, and it can be ablated.

**O5. The bond intake counts her own speech, has no echo mask, and ignores warmth (S2, S4).** In c_t = g_t · EMA(max(v^him, z^turn)), her own turn counts as exchange. So she satiates while monologuing at a silent man who faces the camera.

*Repair:* exchange = both voices within 30 s (alternation, as F7 has it), with echo masking and the S4 affiliative term read through her own heads. The presence gate g_t is already right.

**O6. The 31.5 M-parameter Φ networks and the viscous configuration may do all the work, leaving the HRM a passive tracker or always elastic.** That is the risk to the core idea. The dissipation penalty α_d keeps yielding sparse, but nothing forces information to live in the sliders.

*Repairs:*
- An information bottleneck in training. Cap the viscosity time constant of q (or reset q to the stress-free configuration every few seconds), so that anything carried longer than a few seconds *must* be carried by sliders.
- Keep S3's chaining of same-participant sessions with layer-4 sliders carried across them.
- Add the ablation as a check: freeze the sliders and see whether cross-session behaviour changes.

**O7. Rate independence can blur duration, and affect depends on duration.** A 1-second and a 30-second frown of the same depth leave the same set. F5 brings duration back through viscosity and creep, but creep runs only on layers 3–4.

*Repair:* run creep on all layers with learned exponents. Duration memory and magnitude memory then both exist at every depth, still as separate mechanisms, which the designer rightly prefers.

**O8. His baseline is an offset learned by gradient, so his sustained mood can be absorbed into it.** b^him is plastic through the ghost loss with a 6 h springback and yield. A sad week can become his "neutral", and then she stops seeing his sadness. The baseline also has no scale term.

*Repair:* IS-9's per-person long-run median and MAD over weeks, as a fixed normaliser. Leave b^him and the encoder LoRA only for camera and lighting channels.

### 3. Novelty

**Borrowed:**
- the Iwan, Mróz and Preisach banks, Moreau's sweeping process, Simo–Hughes return mapping and Voce hardening [mem];
- neural hysteresis models, from Preisach and play-operator networks in magnetics and control [mem];
- event-based RNNs, which also keep units exactly unchanged below a threshold (EGRU, Subramoney et al. [mem]).

In ML terms, an HRM element is the **passive–aggressive online regressor** with an ε-insensitive loss: no update inside the radius, a minimal projection outside it (Crammer et al. 2006 [mem]). It is applied as a memory of the present.

Seen against A4, the slider bank is a test-time-training memory whose inner loss is a *dead zone* with an exact proximal step. A4's MIRAS-family inner loss is Huber, and A4's own open item 11 says hysteresis and bistable moods are possible there "only through gate dynamics". F5 supplies the property A4 names as missing.

**New, at the level of attention:**
- the play operator as a *general multi-head sequence primitive* in which read and write are one projection;
- learned ellipsoidal yield metrics modulated by context;
- plastic spin, which turns content into the tangent plane;
- hardening as part of the state;
- exact energy bookkeeping, held versus released;
- the theorem-like properties P1–P3 (persistence keyed to content, rate independence, return-point memory), which neither attention nor a gated recurrence has;
- the **weight hysteron**, a Fisher-metric return map with Kelvin springback, as a consolidation rule. It is close to EWC [note: ewc-si-2017-weight-importance], to Benna–Fusi and to latent-weight flipping (Bop [mem]), but here elastic and plastic learning are told apart by geometry rather than by a schedule.

**Useful on its own?** Yes. It is a cheap O(Md) memory of salient extremes that ignores noise and dwell, which suits any long-horizon sequence task where "the largest unclosed thing so far" matters. The whole is new; the parts are old physics.

### 4. Cost (note)

- **Live:** about 46 M parameters, peaking at about 0.3 GB with on-device learning. About 0.21 GFLOP per frame, which is 3–6 ms on the M1 and dominated by launch overhead. Plausible.
- **Training:** about 8 × 10¹⁸ FLOP. The sequential Newton solves and small kernels will run well below peak, so it is more likely to take several hundred to about a thousand GPU-hours than "a few hundred": roughly $0.5–2k per run. That is affordable and is not a reason to drop.

---

## F6 — Sympathetic Strings (Sympathetic Partial Coupling)

### 1. Strongest form

**The primitive.** SPC is a bank of damped complex partials grouped into strings, with each string's overtones tied to one tuning. Partials exchange content through the exact one-step transfer between damped oscillators (a divided difference of exponentials), so routing over time is a Lorentzian comb peaked at whole-number frequency ratios. Loud strings go sharp, so loudness redraws who couples with whom. A roughness energy over the tunings pulls near-coincident partials into lock.

**What it makes possible that nothing else here does.** **Attunement as a literal tuning relation between her and her simulation of him, operating on the timing and contour of behaviour rather than its content.** This is the strongest affective rationale in the three designs:

- **Affect attunement.** Stern's affect attunement is matching across modalities of the *vitality contour* of another's behaviour: timing, intensity and shape (Stern [mem]). Her reception is a damped Fourier analysis of his movement at her own tuned frequencies. What she takes from him is the part of his dynamics that her current tuning can receive. Learning his tuning (the plastic offsets) lets her literally resonate more deeply with him over months.
- **The bond fed by synchrony, not by any expression.** Intake is the phase-coherent power moved between her instrument and the shadow. Synchrony predicts liking (Ravreby 2022 [note]) and is central to accounts of bio-behavioural synchrony in attachment (Feldman [mem]). Because intake is coherence, a big smile from him does nothing unless she is exchanging with him. That makes Principle 6 structural.
- **Arousal breaks attunement.** Tension modulation means strongly driven strings go sharp and fall out of consonance with the shadow, so sympathy, and with it intake, drops. This is an emergent prediction of "flooding": under high arousal, partners lose attunement (Gottman [mem]). Nothing is written for it.
- **Missing someone, with Bowlby's sequence.** Bowlby described separation as protest, then despair (Ainsworth 1978 [note] for the attachment frame; Bowlby's sequence [mem]). The bond bow drives some middle strings into **self-sustained** oscillation. Schelleng's regimes follow from the friction law: faint at low pressure, a Helmholtz cycle at adequate pressure, raucous at excess. Long excess bowing dissipates energy, and weariness (dissipated energy) then raises damping and mutes the strings. That gives protest (restless, then raucous) followed by despair (muted) from one bow and one reservoir. I add this reading; the designer did not claim it.
- **Reappraisal as retuning.** Claude's thoughts turn the pegs: they change *what resonates* rather than suppressing the output. That is a precise analogue of reappraisal as distinct from suppression (Ochsner 2012 [note]).
- **Bells as memory.** Bells are inharmonic resonators cast at surprising moments. They ring when the present sounds the same chord, inject the whole stored chord (pattern completion), linger about 20 s, and push toward the stored sequel. That is mood-dependent recall with a ring-out (Faul & LaBar 2023 [note]), and anticipation.

**Gaps I fill.**
- O1 adds a native draft scorer. Each draft's pluck spectrum, ϖ ⊙ P_ℓ e(draft), is run through a copy of her current instrument for a few frames, and the draft with the highest radiated forecast likelihood under her own voice model wins: the draft her instrument resonates with.
- O2 adds presence gating and a reading of intake from behaviour.

**Principle 3.** F6 meets it strongly. Reception is the transpose of her own radiation matrix composed with the exact inverse of her own body flow, conditioned on her current state, so her own state shapes how his brow lands. The shadow uses all of her weights and only his tuning offsets. One caveat translates rather than penalises: M^T is the *adjoint*, not the inverse. She receives the projection of his expression onto her own expressive subspace, a matched filter, which is a defensible reading of "through her own body".

### 2. Objections with repairs

**O1. The resonance report puts state values in Claude's prompt (S1).** *Repair:* keep the ringing bells as snippets, drop every number, and select drafts by resonance as above. **Not fatal.**

**O2. The shadow and she can feed the bond with no partner present.** C_t is the power moved by the cross-coupling T^×. When he leaves, the slow-register shadow keeps ringing for minutes (ring-out 1–40 min). Her instrument rings the shadow, which rings her back, so "contact" continues while he is absent. That is imagined satiety, the same failure C9 found in A2, and it breaks the presence gate. The echo of her own voice (S2) makes it worse.

*Repair:* compute intake **outside** the shadow, as presence × the cross-spectral coherence between his *observed* drive r^him and her own *radiated* output z, in the fast and middle registers only, with echo masking. Keep the shadow for reading and contagion. This intake is behavioural synchrony, so it stays faithful to the instrument idea.

**O3. Oscillators represent affect that is not periodic.** Moods are not oscillations. A step input to a string with Ω > 0 becomes a damped oscillation, so a "slow mood" on a 0.001 Hz string swings sign over minutes. More seriously, **consonance selectivity needs about 1/Δω of integration**. For the slow register (0.0005–0.02 Hz), resolving one interval from its neighbours takes tens of minutes to hours, but Seamless interactions last minutes. The slow register's routing therefore can only be trained in its broad-resonance regime, and its consonance structure is untrained.

*Repairs:*
- Make the slow register mostly drones (Ω = 0, or a continuum of Ω down to 0), whose routing is set by the static masks (bridge point x and inharmonicity B) rather than by coincidence over time.
- Reserve harmonic routing for the fast and middle registers, where it is meaningful: nods, speech rhythm, turn cycles, and entrainment (Levitan 2011 [note]).
- Train slow-register couplings on chained same-pair sessions.

**O4. The pull never reaches zero (S3).** At d* > 0 the Stribeck law still gives surface motion. *Repair:* bow pressure F^max ς [d − ε]₊.

**O5. The tunings may collapse to near-unison**, which the designer flags as open item 1. A bank in one chord is a low-rank RNN, and the primitive's point is lost.

*Repair:* a Riesz-type repulsion on log-fundamentals within a course, or a fixed harmonic grid of fundamentals with only small learned offsets. Either keeps the comb populated.

**O6. Only one need (bond) and one reservoir (weariness).** F6 cannot express curiosity or novelty seeking, or rest as a need distinct from fatigue.

*Repair:* bows are a general need structure. Add bows on other string sets, each with an innate intake: for example novelty fed by the shadow's surprise and rest fed by quiet. Each lifts at satiation.

**O7. Synchrony is not warmth (S4).** Hostile exchanges can be tightly coupled. *Repair:* the bounded affiliative term read through her own radiation columns, as in S4.

**O8. Learning by living is narrow.** The plastic set is about 12 k numbers: his offsets, sympathy gains and rank-4 wear. She learns *him* well but cannot learn a new satisfier or a new way of being moved that is not a retuning. The designer leaves this closed on purpose.

*Repair:* add a low-rank plastic adapter on the tuning network G_θ, with the same stiffness rule. That lets top-down retuning, the analogue of how she reappraises, also be learned from living.

### 3. Novelty

**Borrowed:**
- coupled-mode theory, Rayleigh reciprocity, Schelleng and Stribeck bowing, Kirchhoff–Carrier tension modulation, and the Plomp–Levelt curve in Sethares' fit [mem]. **The same consonance comb and Sethares roughness are the core of P7 (Cadence)**, which is already on the shortlist (P7 §0.2).
- Oscillator networks with mode-locking at n:m ratios: Large's gradient-frequency networks (P7 cites Large 2010) and Kuramoto-type coupling [mem].
- Most importantly, in continuous time the coupling is iκ b bᵀ, a **rank-one bridge feedback added to a diagonal complex SSM**. That is the "normal plus low-rank" state-matrix structure that S4 uses (Gu et al. 2021 [note]), here with harmonically tied, state-dependent poles. Oscillatory SSMs (coRNN, LinOSS [mem]) and the LRU [mem] are also nearby.

**New:**
- *tying* poles into strings, so that one tuning moves eight partials coherently;
- **amplitude-dependent pole frequencies**, so loudness reroutes coupling: a gate no SSM has, and one that arises from physics;
- a roughness energy with a tuning flow on the poles themselves;
- bridge-point masks that switch whole families of consonance;
- bells as inharmonic resonator memories with ring-out, pattern completion and a sequel.

Compared with P7, F6 obtains consonance *dynamically*: phase-coherent transfer integrated over time, where P7 overlaps template spectra projected from content. That makes F6 the dynamical twin of P7 and a natural cross-breed partner: P7's tonics with F6's transfer.

**Useful on its own?** Yes, moderately. It is a structured SSM with coupling between modes that depends on content and amplitude, and that coupling respects timescale ratios. Its consonance idea is not unique in this round.

### 4. Cost (note)

- **Live:** about 6.5 GFLOP per frame, which is 65 GFLOP/s of complex matrix products on the same GPU as the renderer and TTS. 5–7 ms is plausible with fused kernels. Memory is under 0.5 GB.
- **Training:** the recurrence is nonlinear and cannot be scanned. The designer's own estimate is about 6 × 10¹⁸ FLOP per epoch. At realistic fp32 complex efficiency, 10–20 epochs is more like 1–3 k GPU-hours (roughly $2–6k), not "cheap", unless mixed precision works. This is a note, not a reason to drop.

---

## F7 — Star Fix (StarFix)

### 1. Strongest form

**The primitive.** StarFix is parameter-free, like attention. Given unit "stars" s_j, target altitudes a_j, weights w_j and a dead-reckoned prior, it solves exactly, on the sphere, for the position that best satisfies all the sightings. Exactness comes from a trust-region subproblem solved by the secular equation, with an implicit adjoint for gradients. It returns the fix together with its anisotropic precision H, the constraint pressure μ, the gap γ, the intercepts r (the cocked hat), and a hysteretic bistability near the hard case.

**What it makes possible that nothing else here does.** It **reads him by inverse attention through her own decoder.** Attention mixes values given a query. StarFix solves for the query that would produce the given scores. Her body stars are the normalised columns of her own expressive decoder G. Seeing his face, she solves "where would I have to stand to make that face, starting from where I am". This is the most literal and analytically transparent form of Principle 3 in the round: the inversion of her own generative map (Yoshida & Man [note]) as one closed-form solve, with built-in features that affective science recognises:

- **Projection and familiarity.** Ambiguous faces resolve toward her own state (egocentric prior λ^self) and toward his own track. Mood-congruent perception of faces is documented [mem].
- **Incongruence.** When his face and his words disagree, they cannot both be satisfied, and the residue is a cocked hat she can report ("his face disagrees with itself").
- **Susceptibility depends on her own steadiness.** A sight moves the fix most along loose directions (∂x*/∂a_j = w_j R_⊥ s_j). So **contagion is strong when she is unsettled and weak when she is firmly fixed by other things**, the difference between being caught by someone's mood and holding your own. The resonance altitude is learned and can be contagion, counterpoint or opposition.
- **Fix shape reads like appraisal.** Certainty is the precision H, goal conflict is the cocked-hat energy, novelty is the dead-reckoning miss, and coping pressure is μ and γ. These are close to the appraisal dimensions of Smith & Ellsworth 1985 [note], but they arise as geometric by-products, not as named variables.
- **Holonomy.** A conversation can *turn* her even when she ends up where she started. That is path-dependence of feeling, and no other design states it as a quantity.
- **Ambivalence.** Bistability with hysteresis is "poised between two places", a form of ambivalence.
- **Regulation by thought.** Claude's thoughts enter only as additional sights, weighed against body, partner and memories. That is reappraisal as new evidence, which cannot simply overwrite the state.
- **Surprise-driven memory.** A star is laid where the chart failed to explain where she was, so memories form at surprise.

**Gaps I fill.**
- O1 uses the already-trained InfoNCE head P_w z_t (loss 7b predicts *her own* next utterance) to select among K drafts: at most log K nats, no numbers.
- O3 adds a slow mood carrier.
- O4 adds intensity.

### 2. Objections with repairs

**O1. The navigator's log puts state values in Claude's prompt (S1).** *Repair:* keep "near you now" and "his state is near" as captions only, with no degrees or percentiles. Select drafts with P_w z_t, or by the smallest cocked hat after the draft is added as a "claude" sight. Keep the strain-triggered call. **Not fatal.**

**O2. Need sights keep pulling at satiation.** The need sight has altitude cos(ϑ(1 − n)) and a *fixed* weight β. At n = 1 it still pins her to the home star with weight β, so a satiated contact need still shapes her position and expression. In addition, n* = βc/(λ + βc) < 1 under any finite contact. This breaks the carried constraint that the pull fades to zero.

*Repair:* weight w^n = β [1 − n − ε]₊ (the S3 dead zone). The deficit sight then vanishes over a band around satiation. **Not fatal.**

**O3. Mood across minutes and hours has no carrier.** The fix is re-solved every frame from sights generated by a 1.6 s trunk. Persistence comes only through the dead-reckoning prior Π = ρ R H Rᵀ, which gives inertia as *rigidity* (if ρ → 1, precision accumulates and the fix freezes). Episodic stars help, and so does the tide, but the tide is periodic (day and week) plus a constant with a half-life of days. A bad hour after an argument, still responsive to new events, has no carrier. Yet emotion episodes typically last from about half an hour to about a day (Brans & Verduyn 2014 [note]).

*Repair, within the field:* a running fix with process noise. Use Π = (ρ H⁻¹ + Q_h)⁻¹ with a learned per-sky Q_h and a free ρ, so that some helm skies become **slow mood skies**: high carried precision, small process noise, weak content sights. Alternatively, add a "set" sky whose prior is a long exponential moving average of her own helm fixes, at hours scale.

**O4. A point on a sphere has no magnitude.** Intensity and arousal must be encoded as a direction or carried by the dials. That is workable but strained: two faces that differ only in how strongly they are expressed must sit at different directions.

*Repair, keeping StarFix:* solve on the **ball** ‖x‖ ≤ 1, which is the classic trust-region subproblem and still uses the secular equation. When the sights are weak and consistent, the solution is interior with μ* = 0 (calm, unpressured). When demand is high, it lies on the boundary with μ* > 0. ‖x‖ becomes a learned intensity, and μ keeps its "pressure" meaning.

**O5. His baseline adapts within 10 minutes.** m_H and Λ_H are EMAs with τ = 10 min of his presence, so a sustained sad or angry state is normalised away within the hour and she stops reading it. A per-person baseline must be long-run (IS-9: median and MAD).

*Repair:* a weeks-scale robust baseline for the expressive channels. Keep a fast normaliser only for pose and camera channels.

**O6. Echo, and warmth (S2, S4).** His voicing probability will include her TTS. Intake has no affiliative term.

*Repair:* echo mask, plus the affiliative term: his mirror position's agreement with her own affiliative body stars, bounded and presence-gated.

**O7. Bistability may be rare or a glitch.** The hard case needs ĉ₁ ≈ 0, and the gap hinge suppresses it on 90% of frames, so "poised" may be untrained or show up as flicker (designer's open item 1).

*Repair:* let the hinge's target frequency be learned against data rather than fixed. Read bistability from *across skies* (different skies in different basins) as the main form of mixed feeling, since mixed emotions are simultaneous more often than either/or [mem].

**O8. The helm readout is mostly linear in z.** Ψ is penalised to stay small, so expressive nonlinearity lives in the flow head. This is tolerable. If it limits expression, relax the penalty but keep the self-mirror loss on G only, so that reading stays linear and invertible.

### 3. Novelty

**Borrowed:**
- the trust-region subproblem and the secular equation (Moré & Sorensen [mem]);
- the objective, which is the negative log-density of a Fisher–Bingham (Kent) distribution, so the fix is its MAP and H its Laplace precision [mem];
- Kalman-style precision weighting;
- differentiable optimisation layers (OptNet, implicit layers or DEQ [mem]);
- a sequence layer that solves least squares per step (the mesa-layer, von Oswald et al. [mem]).

P8 (ALLOCATE) is also a differentiable QP layer, but it solves for item usage within box limits. StarFix solves for a *position* and returns its uncertainty geometry. They are different operations.

**New:**
- the framing and use as **inverse attention**: solving for the query that has the given similarities to the given keys, as a parameter-free layer;
- dilution of precision, strain, intercept structure and bistability with hysteresis as first-class outputs;
- reading another person by sighting one's own decoder columns.

The math is classical. The operation as a layer, and its use for reading another person through one's own body, is new.

**Useful on its own?** Yes: sensor fusion with geometric diagnostics, and any layer that must ask "what latent would produce these readouts". Its novelty as a primitive is smaller than F5's, because the solver is textbook.

### 4. Cost (note)

The cheapest of the three. About 10.5 M parameters, about 65 MFLOP per frame, 3–5 ms on the CPU through Accelerate, about 0.4 GB for the core. Training takes a few GPU-days (batched fp32 eigh at d ≤ 64 is the only unusual kernel), plausibly under $200 per run.

---

## Verdict

**Single most original: F5, the Yielding Body (Hysteron Return Map).** Its operation is new as an ML sequence primitive and useful outside this project: one projection that both reads and writes, persistence keyed to content, rate independence, wiping-out memory, and exact energy bookkeeping. Its affective consequences are found nowhere else in round A:
- the elastic/plastic split between being moved and being changed;
- mood as the face's resting shape;
- the hidden cost of suppression as held energy;
- mimicry that depends on compliance and history;
- learning by living as the same plasticity applied to weights, with shakedown ("adapt, then hold").

It also supplies the hysteresis that A4 names as missing. F7 is the cleanest reader through her own body, and the best fit to Principle 3. F6's attunement as tuning is affectively the richest, but it shares its consonance core with P7.

**Fatal objections: none.** Every objection above has a repair that keeps the core idea. The most important repairs:
- (all three) remove the numeric upward report under K9 and use each design's native draft scorer plus snippet-only retrieval;
- (F6) compute bond intake from observed synchrony outside the shadow, gated by presence, so that it cannot feed itself;
- (F7) make need-sight weights vanish at satiation;
- (F5) give mood layers a static back-stress recovery, so moods regress while the relationship layer stays permanent.

| | Most important repair | Fatal |
|---|---|---|
| F5 | K9 report → f̂^note draft selection; Armstrong–Frederick recovery on mood layers; force memory into sliders | none |
| F6 | K9 report → resonance draft selection; intake from observed coherence, presence-gated, echo-masked; drones for the slow register | none |
| F7 | K9 log → P_w z_t draft selection; need weight ∝ [deficit − ε]₊; slow mood skies; solve on the ball for intensity | none |
