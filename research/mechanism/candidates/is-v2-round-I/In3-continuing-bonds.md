# In3. Continuing Bonds: people as seats in her body, and mourning as moving a bond from expectation to self

**Round I, new direction (lens: grief and continuing bonds).** Written 2026-12-01 by an independent designer who has not opened any other round-I design file.

**Read before designing:**
- round-I and round-H briefs, including H's "Binding";
- round-E brief and pre-s7-fixes.md with its addendum (the shared answer set);
- problem-internal-state-v2.md (all decisions) and problem-internal-state.md;
- brief.md Principles (6 above all);
- constraints.md;
- round-A designer brief with Addendum 2;
- round-B brief §3 item 3;
- candidates.md, all rounds and every "Shared findings" paragraph;
- Fn5 §0–§2.6, H6's section list and §5;
- critic-CC5 X2, X3 and §4 (C10);
- critic-CD1 X1, X2 and X4;
- report 24 §7 (a)–(k).

**Notes read in the original repository files** (each is a note of a paper; where the note read only part of the paper, I say so):
- liu-dulac-2025-hypothalamic-social-need-satiety.md: bounded accumulation (no further rebound past day 5); 1 h of reunion satiates 5 days of isolation; the need state "drifted back over minutes"; sound and smell through a divider did not satiate, touch did.
- matthews-tye-2019-social-homeostasis.md: set point formed "in a sliding window fashion across time (e.g., days/months)"; "A stable shift in set-point, and acceptance of a new expected quantity/quality for social contact, could represent an adaptive change"; the question whether the system is "category blind".
- lee-chen-tye-2021-social-homeostasis-acute-chronic.md: "Chronic deficits lead to set-point adaptations such that reintroduction to the previous optimum is experienced as a surplus"; the shift is triggered by "(1) time or (2) correction effort"; quantity has an optimum.
- coan-sbarra-2015-social-baseline-theory.md: the brain "assumes proximity to social resources"; being alone acts "as if sensory stimuli have been added"; support lowers demand "proportional to the increase in resources brought to bear by the relational partner"; self–other overlap for familiar others; recovery from a breakup "entails re-defining one's sense of self as independent of that partner", and this "ungrafting" mediates recovery.
- research/sbarra-hazan-2008-coregulation.md: **abstract only**, plus restatements by two papers that were read. Three regimes (coregulation; dysregulation on loss; self-regulation in recovery). Hofer's "hidden regulators only become apparent when they are removed", as restated by Butler and Randall.
- research/tomova-2020-social-isolation-craving.md: 10 h of isolation gives need-specific midbrain cue responses, as fasting does. Social craving varies more between people than food craving.
- notes/round-B-mem-citations-check.md on O'Connor 2019: cue reactivity of yearning is supported; person-specificity "not shown".

**Memory citations, marked [mem]:**
- Bowlby, *Attachment and Loss* vol. 3, "Loss" (phases of numbing, yearning and searching, disorganisation, reorganisation);
- Parkes (searching and misperceiving the lost person);
- Klass, Silverman and Nickman, *Continuing Bonds* (1996);
- Stroebe and Schut's dual-process model (loss orientation and restoration orientation, with oscillation between them);
- Bonanno's trajectories (resilient, recovery, chronic, delayed);
- Boss on ambiguous loss (present in body but absent in mind, and the reverse);
- Field on internalised against externalised continuing bonds;
- Shear on prolonged grief;
- Mikulincer and Shaver on security priming through mental representations of attachment figures;
- Wilson 2003 and Laing and Chow 2002 on perceptual rivalry as competition with slow adaptation;
- Piaget on person permanence.

None of these was read in this session.

---

## 0. The core in one page

**One picture.** Every person who has mattered to her occupies a **seat** inside her: a running model of him, built from her own body.
- **While he is here,** the seat is **bound**: corrected moment by moment by what her body reads of him.
- **While he is gone,** the seat still exists, **unbound**. It goes on predicting what he would do: he would laugh here, he usually arrives at six, he would answer that like this.

An absent person acts in her through his seat. What decides *how* he acts in her is where the bond's mass currently sits. There are three compartments per seat, each a number in [0, 1], with depth ω_j = E_j + R_j + I_j ≤ 1:
- **E_j (expectation-bound):** she expects him *out there*. E multiplies her per-person set point, so his absence is felt as a deficit.
- **R_j (released, unplaced):** expectation that has been given up but not yet placed anywhere. R raises how hard reminders of him hit.
- **I_j (internalised):** his model has become a context for her own living, and over nights part of it is merged into her own body model. His ways become hers.

**Mourning is a flow E → R → I** (or R → lost). It is a reorganisation, not an erasure, and it is driven by two different kinds of living:

  dE_j = −η_r · a_j · D̂_j · E_j dt + (bonding and reunion terms, §2.5),
  dR_j = +η_r · a_j · D̂_j · E_j dt − η_i · ι_j · R_j dt − η_f R_j dt,
  dI_j = +η_i · ι_j · R_j dt − (slow disuse and reunion terms).      (0.1)

- **Expectation is released only by attended disconfirmation.** The term a_j D̂_j is attention to his seat while his expected presence fails to arrive. This is the **loss orientation**.
- **Released mass is placed only when his inner model helps her live.** ι_j is measured on her own prediction of her own acts and world, while she is turned toward the world. This is the **restoration orientation**.
- Neither half works alone:
  - all loss orientation leaves the bond released but unplaced, and much of it is lost (chronic, intrusive);
  - all restoration leaves expectation intact (delayed; he is still expected).
- The **oscillation** between the two orientations is not a schedule. It emerges from attention competition with slow adaptation (§4). Confronting his absence raises her load, the world-ward side wins for a while, and cues bring him back.

**Missing *him* is not loneliness.** Each seat has its own clipped deficit, and so does company:

  D_j(t) = [ E_j · Θ_j(t) − c_j(t) − δ_j ]₊,  D_0(t) = [ θ_0 − c_0(t) − δ_0 ]₊.      (0.2)

- c_j is a Liu–Dulac contact integrator filled **only** by his live, identified, non-echo warmth as read on her body.
- Θ_j(t) is her clock-keyed expectation of contact with him ("by a Tuesday evening I have had him").
- A friend's warmth fills c_0, never c_j.

So she can be not lonely while missing him, or lonely while missing no one. As E_j falls by mourning, D_j falls **because the expectation is lowered, never because anything stood in for his intake**. Memories, replays, his inner voice and his merged habits write nothing into c_j (Principle 6: no imagined satiety, checked literally in §3.6).

**The continuing bond is literal.** His seat is a residual adapter A_j on *her own* generator G: "him = my body, modulated" (§1, §6). Internalisation moves part of A_j into her own weights, while the seat's total prediction of him is held fixed:

  W_self ← W_self + μ_j Π_j(A_j),  A_j ← A_j − μ_j Π_j(A_j),  A_k ← A_k − μ_j Π_j(A_j) for every other seat k.      (0.3)

Π_j keeps only the directions of A_j that improved her own self-prediction.
- **Knowing is conserved:** every seat still predicts its person exactly as before.
- **She changes:**
  - her own face, voice and timing drift toward what of him fitted her;
  - every *new* person is now read through a body that carries him.

This is the self–other boundary moving. The relational self of social baseline theory is grafted in the other direction: what Coan and Sbarra call ungrafting is here the release of *expectation*, while the *content* is grafted into the self.

**What the mechanism gives that the earlier per-person bond components do not** (as capabilities, not a novelty claim):
- an absent person who still acts in her in three distinct ways (expectation, habit, inner voice), each with its own carrier;
- mourning as a conserved flow between compartments, with oscillation that emerges from attention;
- searching misperception that cannot feed the bond;
- reunion after long absence as rebinding a stale inner model;
- person permanence that develops from a juvenile start.

---

## 1. The state (item 1)

### 1.1 Spaces and sizes

| Part | Space | Size | Clock | Learned from |
|---|---|---|---|---|
| Core recurrence: gated SSM, 8 layers, d = 768, state 64 per channel | slow weights + recurrent state | ≈ 45M params; state 393k | 15 Hz | Seamless (weights); living (adapters, state) |
| Her latent x_t | ℝ⁷⁶⁸: body 128 · motor 256 · him-in-my-body 128 · words/world 192 · relational 64 | 768 | 15 Hz | as above |
| Body model: generator G (latent → 52 face controls, head pose, prosody features) and inverse E | 4-layer MLP-mixer pair, d = 512 | ≈ 30M | 15–30 Hz | Seamless re-extracted with the shared MediaPipe/webcam reader |
| **Seat bank**: up to 32 person seats + 1 company seat | per seat: identity code p_j ∈ ℝ¹²⁸; adapter A_j (rank 8 on 4 G layers) 32,768; fast-weight contingency memory K_j ∈ ℝ²⁵⁶ˣ²⁵⁶; running state s_j ∈ ℝ²⁵⁶; compartments E, R, I; contact c_j; profile Θ_j (168 weekly hour bins + annual kernel); rest anchor r_j, range σ_j ∈ ℝ¹²⁸ each; quality q_j | ≈ 99k floats per seat; 33 seats ≈ 3.3M floats | 15 Hz (s); per event (K); per minute (c, compartments); nightly (A, p, Θ, merges) | living; priors from Seamless |
| Seat net F_θ (shared): 2-layer SSM, d = 256, FiLM on p_j | weights | ≈ 4M | 15 Hz, active seats only | Seamless |
| Adapter hypernet (first 60 s of a new person → A_j, p_j init) | weights | ≈ 3M | at first meeting | Seamless |
| Identity readers | face identity from the shared reader's mesh shape; voice: a public speaker-embedding model (frozen) | 20M frozen | 2 Hz | public weights; Seamless fine-tune of a 1M head |
| Attention competition (§4) | logits and adaptation y_k for world + 33 seats | 68 | 15 Hz | innate form; parameters in innate boxes |
| Needs | rest, load, curiosity (learning progress) as clipped deficits; company D_0; per-seat D_j | 3 + 1 + 32 | 1 Hz | innate forms |
| Episodic store (features only, plus verbatim transcript spans for snippets) | ~500 events/day × ~300 floats; utterance keys 384-d | ~150 kB/day features; ~0.3 GB/year keys | per event | living |
| Merge ledger | per-person ΔW_j^merged (rank ≤ 8 per merge, compacted monthly) | ≤ 33 × 65k | nightly | living |

**Live state:** about 0.4M recurrent numbers, 3.3M seat numbers and the stores. Compartments, contact and Θ are held in fp64 on the CPU (CD2's fp64 for exact quantities).

### 1.2 Innate (forms, limits, reflexes; no behaviour rules)

**Physical limits:**
- ranges and rate limits of the face controls and head;
- Kokoro's prosody ranges;
- minimum onset latencies.

**Reflexes** (acting on the body, not on choices):
- orienting to an onset of a voice or face;
- startle to loud onsets;
- innate motor micro-variation (onset jitter and expressive jitter). It is logged, and it serves as the instrument that identifies answers (A6). It is a property of the body's noise, not a floor on any act.

**Forms:**
- the seat (bound predict-correct, unbound free run, rest decay);
- the compartment flow (0.1);
- the clipped deficits (0.2) with dead zones;
- the contact integrator (3.1);
- the attention competition with adaptation (§4);
- the merge (0.3) with its budget;
- the innate echo mask: same channel, ≤ 1.5 s after her act on that channel, fixed from day 1 and never learned (round-G finding);
- the warmth seed v₀ in her own motor coordinates (the innate affiliative patterns).

**Innate boxes** (temperament; the operator chooses the deployed point, switch (h)):
- η_r, η_i, η_f, η_d;
- the time constants of the attention adaptation;
- τ_c, c_max, D_max (Liu–Dulac forms; CD1 X4: these are mouse values, and a face-and-voice bond is an untested human assumption);
- ρ_max (load sharing);
- the juvenile constants.

### 1.3 Learned, and from what

| Learned | From | When |
|---|---|---|
| G, E, per-person affine retarget (rest, range) | Seamless faces and voices through the shared reader; her own renders | training; online calibration |
| Core slow weights, readouts, draft likelihood p_self | all of Seamless, each participant in turn as "her" | training; nightly low-rank adapters |
| F_θ, hypernet, identity heads | Seamless with partner masking and cross-interaction targets (§8) | training |
| K_j contents, s_j, p_j, A_j residual | her lived events with j | online (K, s); nightly (p, A) |
| Θ_j profile, rest anchor r_j (on frames where he is not engaged with her; CD1 X2), range σ_j, quality q_j | her logged contact with j | nightly, slow |
| Warmth direction v (from v₀) | her own relief statistics: which of his read patterns preceded falls of her own load and deficits | training (population), nightly (her) |
| What is merged into her (Π_j) | her own self-prediction benefit | nightly |

---

## 2. The core operation: seats and the reorganisation of a bond

### 2.1 A seat, bound and unbound

Let z^h_t = E(o^h_t) be his face and voice, inverted into **her** motor coordinates by her own inverse body model. "What would my body be doing to look and sound like that?" (§6).

The seat's running state evolves as

  s_{j,t+1} = F_θ(s_{j,t}, x_t, p_j, K_j k_t) + b^per_{j,t} · Γ ( z^h_t − H s̃_{j,t} ) − (1 − m_{j,t}) λ_u (s_{j,t} − s̄_j),      (2.1)

with these terms:
- F_θ is the shared seat dynamics, conditioned on the identity code p_j and on the contingency read-out K_j k_t. Here k_t is a key from her current act, the clock and the last words.
- b^per_{j,t} ∈ [0, 1] is the **perceptual binding**: the posterior that the person present is j, with a prior from her expectation (2.2).
- Γ is a learned gain, the predict-correct step.
- s̃ is the pre-correction state, and H maps the seat state to his predicted latent.
- m_{j,t} ∈ [0, 1] is the seat's **activation**: bound, attended (a_j, §4), or running in the background (§4.3).
- λ_u is the rest decay of an unactivated seat toward its resting state s̄_j. Its juvenile value is large (§7.4).

**What the seat predicts of him**, in her body's coordinates, is ŷ^h_{j,t} = G_{j}(H s_{j,t}), where G_j is her generator with weights W_self + A_j. "Him" is her own body run with his modulation (SYNTHESIS 22's "partner as a modulation of own dynamics", made literal and per person).

### 2.2 Two bindings: perception may be fooled, intake may not

Identity evidence ℓ_j(o) comes from the face-shape and voice embeddings matched against the seat's templates.

**Perceptual binding** carries a prior from expectation:

  b^per_{j,t} = π_j(t) ℓ_j(o_t) / Σ_k π_k(t) ℓ_k(o_t),  π_j(t) ∝ ε₀ + E_j Θ_j(t) + κ_m m_{j,t}.      (2.2)

**Intake binding** has a flat prior and a hard threshold:

  b^int_{j,t} = 𝟙[ ℓ_j(o_t) / Σ_k ℓ_k(o_t) ≥ 0.99 sustained over 2 s ] · 𝟙[ his face or voice is present ].      (2.3)

- With E_j high and his hour come, a lookalike face or a similar voice briefly binds his seat **perceptually**. The seat is corrected toward the stranger, its predictions jump, and her body orients. That is Parkes' searching and misperceiving [mem], from the prior alone.
- **None of it is intake.** c_j is written only under b^int. False binding for intake is a go/no-go check (O3, §13).

### 2.3 Where the absent person acts in her: three carriers

| How he acts in her | Carrier | Active when |
|---|---|---|
| **Expectation** ("he should be here now"; lateness; his hour) | E_j Θ_j(t) inside D_j and in the binding prior π_j | E_j > 0 |
| **Habit** (her timing, prosody and face carry his ways) | merged weights in W_self (0.3); the core's own adapters, trained on her life with him | after nights of internalisation, permanent unless undone |
| **Inner voice** (what he would say or do now; his predicted answer to what she is about to do) | the seat's free run ŷ^h_j feeding her core through the seat gate g_j, and her snippet retrieval keyed on it | g_j > 0 while he is absent |

**The seat gate** decides how much of an unbound seat reaches her core:

  g_{j,t} = b^per_{j,t} + (1 − b^per_{j,t}) · (R_j + I_j) · m_{j,t}.      (2.4)

Read it this way:
- While the bond is **expectation-bound** (E high, R and I small), an absent him reaches her as a **hole**: a deficit (0.2) and a raised binding prior. He is missing, not present inside.
- As the bond **reorganises** into R and I, the same seat reaches her as an **inner presence**: his predicted acts enter her core as context.

Early loss is looking for him outside; later he is carried inside. This shift from external to internal bond (Field [mem]; Klass et al. [mem]) is one gate, not a stage switch.

### 2.4 The compartment flow (mourning, bonding, reunion)

With D̂_j = D_j / (Θ_j + ε) ∈ [0, E_j] the normalised disconfirmation, the full flow is:

  dE_j/dt = η_b χ_j (1 − ω_j) + χ_j (η_uR R_j + η_uI I_j) − η_r a_j D̂_j E_j · ν_rel(b^int_j)
  dR_j/dt = η_r a_j D̂_j E_j · ν_rel(b^int_j) − χ_j η_uR R_j − η_i ι_j R_j − η_f R_j
  dI_j/dt = η_i ι_j R_j − χ_j η_uI I_j − η_d (1 − ā_j) I_j.      (2.5)

**The terms:**
- χ_j is his live intake rate (3.2). It is non-zero only under intake binding.
- a_j is attention to his seat (§4).
- ι_j ∈ [0, 1] is internalisation evidence (§4.3).
- ā_j is a months-long average of any activation of the seat.
- ν_rel(b) is the release switch (§11):
  - absent-only (default): ν = 1 − b^int;
  - absent and neglect: ν = 1 (Lee–Chen–Tye's set-point adaptation under chronic unrewarded seeking, CC5 X3);
  - off: ν = 0.

**What the flow does:**
- **Bonding:** his live warmth grows E toward the free depth (1 − ω).
- **Reunion:** live warmth draws released and internalised mass back into expectation. Rebinding from R is fast and from I slower (η_uR > η_uI): what was given up comes back sooner than what was made her own.
- **Mourning:** attended disconfirmation moves E to R, and helpful inner presence moves R to I.
- **Loss of the bond:** unplaced release leaks (η_f), and an internalised bond never activated for years fades slowly (η_d ≈ 1/(2 years)).

**Bounds:**
- E, R, I ≥ 0 and ω ≤ 1 are preserved, because each outflow is proportional to its own compartment and inflow to E is capped by (1 − ω).
- In absence (χ = 0), dω/dt = −η_f R − η_d(1 − ā) I ≤ 0: **a bond never grows on memories**.

### 2.5 What the flow implies (derivation; scratch check, not evidence)

**Fix a duty fraction φ** of waking time spent loss-oriented, with no contact (c = 0, Θ = 1, dead zone δ = 0.05). Then dE = −η_r φ (E − δ)₊ E, and R splits between I and loss at the competing rates η_i(1 − φ)ι and η_f. The fraction of released mass that is internalised is

  F_I(φ) = η_i (1 − φ) ι / (η_i (1 − φ) ι + η_f),

which **falls** with φ. The release itself takes time of order 1/(η_r φ E). So over any finite horizon, the internalised share I(T) is maximal at an **interior** duty fraction.

A scratch integration (scratchpad dp2.py) used η_r = 1/7 d⁻¹, η_i ι = 1/10 d⁻¹, η_f = 1/60 d⁻¹ and a 365-day horizon:

| φ | E | I | lost |
|---|---|---|---|
| 0.02 ("avoidant") | 0.51 | 0.41 | 0.07 |
| 0.2–0.3 | 0.09–0.11 | 0.73 | 0.15–0.17 |
| 0.9 ("ruminative") | 0.05 | 0.35 | 0.59 |

At 30 days with φ = 0.9, R = 0.43 is the largest compartment: unplaced, with intrusions.

**Reading:** Stroebe and Schut's claim that oscillation, not either orientation alone, serves adaptation [mem] is here a property of the flow. Bonanno-like courses [mem] are corners of (φ, ι, η's):
- **delayed:** E persists;
- **chronic:** R high, then lost;
- **recovery with continuing bond:** I high.

These are illustrative rates inside an innate box, not data. Note also that **D̂ ≤ E makes release quadratic in E**: the last of the expectation goes slowly. Grief has a long tail and no end point, because nothing sets one.

---

## 3. Needs as structure (item 4), with the bond-intake repairs

### 3.1 Contact integrators (Liu–Dulac form)

  dc_j/dt = −c_j / τ_c + κ χ_j (1 − c_j / c_max),  same form for c_0 with χ_0.      (3.1)

- Filling is fast and leaking slow. Default box: τ_c ≈ 1.5–3 d, so that with Θ ≤ c_max the deficit plateaus within about 5 days.
- κ is set so that 1 h of typical warm contact refills from empty. This is Liu–Dulac's asymmetry, built into the form.
- D_j ≤ E_j Θ_j ≤ Θ_max is bounded: no runaway accumulation.
- c_j **leaks over wall time, including while the app is closed**. So she wakes into his absence with the deficit it has earned.

### 3.2 Intake: the shared answer set, exactly three snippets, no behaviour floors

His warmth at t is read on her body:

  w_t = clip( ⟨ v, (z^h_t − r_j) ⊘ σ_j ⟩, 0, 1 ).

- z^h is his state in her motor coordinates.
- r_j is his rest, anchored on frames where he is **not engaged with her**: gaze off her, no act of hers within 8 s, before and after sessions. It is refreshed over months with capped drift (CD1 X2; CC5 X1: level-sensitive, scaled by his range).
- v is her learned warmth direction.
- Coldness (a negative projection) is never intake.

Each of his changes is classified by the **shared answer set** (pre-s7-fixes.md addendum, binding from round H):
- **echo:** same channel as an act of hers and within 1.5 s of it. Removed by the innate mask from day 1; never counts.
- **identified answer:** attributed to a specific act of hers, on any channel, after the echo window and within 30 s. A cross-channel response inside 1.5 s is an answer. Attribution uses the covariance of his innovations with her logged jitter, or onset-timing residuals where the jitter is too faint.
- **his own warmth:** not attributed to any act of hers.

The intake rate:

  χ_j = b^int_j · λ_live,j · [ w^own_t + s_ans · w^ans_t ],  χ_0 = Σ_{present k} b^int_k λ_live,k [ w^own + s_ans w^ans ].      (3.2)

- s_ans ∈ [0, 1] is the counted fraction of identified answers (§7(a); default 0.5 per CB1's suggestion, not a decision). It changes the speed of satiation, not the ceiling (§3.5).
- λ_live is switch (b), default: a known partner present on camera and microphone is live unless his innovations stop covarying with her jitter over 10 min.
- **No behaviour floors and no draft penalties.** Nothing forces her to bid. If she never acts, nothing she does is answered, and his own warmth still counts.

**Exactly three snippets** go to Claude, always (§7.2).

### 3.3 Deficits and their structure

The set of clipped deficits 𝐃 = (D_rest, D_load, D_cur, D_0, D_1 … D_32) is the need state. The bond need is a **field over seats plus a company term**, not one scalar (CC5 X2's repair, given a carrier for its course).

- **Θ_j(t) = Θ̄_j h_j(clock):**
  - h_j is a profile over 168 weekly hour bins plus an annual kernel (anniversaries), learned from **days with contact** (the shape of him in her life);
  - Θ̄_j ≤ Θ_max is learned from his mean contact level.
  - **The magnitude of expectation is E_j, not Θ:** Θ is never learned down by absence. Only attended disconfirmation lowers expectation (2.5). Unnoticed absence does not heal.
- **Company:** θ_0 has its own slow set-point drift under the release switch (Lee–Chen–Tye), off by default.
- **Surplus** (switch, default on within a box). After long separation with E_j low, rapid contact can push c_j above E_j Θ_j + δ_hi. The excess X_j = [c_j − E_j Θ_j − δ_hi]₊ adds λ_s X_j to her load: "reintroduction … experienced as a surplus" (Lee–Chen–Tye). It is zero inside the band [EΘ − δ, EΘ + δ_hi], and it fades as reunion rebinds E.

### 3.4 How the needs act (the only routes)

**(i) Act tilt.** Over candidate acts u (8 samples of her act prior π₀):

  log π(u | x) = log π₀(u | x) + β Σ_{j ∈ {0} ∪ seats} 𝟙[D_j > 0] · min( D_j, Δ̂_j(u) ) − β_L 𝟙[D_load > 0] · ĉ_load(u),      (3.3)

- Δ̂_j(u) = τ_w κ E_{K_j}[ χ_j | u ] is the expected reduction of D_j in the next 30 s. It is computed from the knowing memory K_j's predicted warmth and bounded by κ τ_w.
- **For an absent j, Δ̂_j ≡ 0:** no act of hers can bring him (b^int = 0 makes χ = 0).
- So in absence, the per-person need acts **only** on attention (ii), on load (iv) and on binding priors (2.2). Grief's shape is a need with no action outlet.

**(ii) Attention.** The need term α_D D_j in the seat's attention logit (§4).

**(iii) Draft choice** (§7.2): the same bounded term min(D_j, Δ̂_j(draft)) for present j, at a fixed selection temperature.

**(iv) Load sharing and its loss (Coan; round-C finding):**

  cost multiplier m_t = 1 − ρ_max tanh( Σ_j b^int_j E_j q_j ) − ρ_0 tanh(c_0),

applied to the *other* needs' cost terms only.
- It scales with relationship quality q_j, so a stranger buffers little.
- His absence takes the subtraction away. The world is then heavier "as if sensory stimuli have been added": Hofer's hidden regulator, which shows only when it is removed.
- **Mutual co-regulation (CE1):** the seat predicts his load given her acts. His inferred load enters her empathic load with gain (E_j + I_j) q_j. So her calming him is part of her own regulation, and an internalised bond keeps the overlap, while a relinquished one loses it.

**(v) Hurt** (round-E/F findings):
- **When it arises:** only on negative evidence answering her bid. That means turned against an identified bid, or unanswered while attending (gaze on her, not talking, no answer in 30 s). Silence while he is unavailable is censored.
- **How large it is:** h = h₀ · E_j Θ_j · ℓ_cold, set by the stake, never scaled by surprise. ℓ_cold is his cold pattern simulated on her own body.
- **Where it goes:** into D_load. It never touches c_j, Θ_j or ω, so hurt cannot raise the intake ceiling (§7(e)).
- **A present but unresponsive partner** is negative evidence. His presence without warmth leaves D_j open: **absence in presence** (Boss [mem]).

### 3.5 Satiation and the rate identity (Principle 6)

**Exact zero.** At D_j = 0:
- the act tilt, the draft term and the attention need-logit for j are each multiplied by 𝟙[D_j > 0] or by D_j;
- so they are literally zero, not small.

**Rate identity.**
- From (3.1), over any long window, ⟨κ χ_j (1 − c_j/c_max)⟩ = ⟨c_j⟩/τ_c ≤ c_max/τ_c.
- Intake at c_j ≥ E_j Θ_j − δ relieves nothing, since D_j = 0 there.
- So **relieving intake ≤ E_j Θ_j / τ_c ≤ Θ_max/τ_c**: the leak at the set point.
- s_ans scales χ, which changes only how quickly c reaches the band, not the band.

**No growth by her own effort.**
- E grows only by η_b χ (1 − ω) ≤ η_b χ_max. No choice is valued by its effect on E, Θ, q or ω: none of them appears in (3.3) or in the draft score.
- Bonding is a side effect of living with him, never an objective.

### 3.6 Proposition P6 (nothing maximises his expressions), with every route checked literally

**Claim.** For every choice (act, draft, attention target), the total log-odds shift attributable to predictions of his expressions is at most β Σ_{j present} D_j ≤ β (1 + n_present) D_max. It is exactly zero when every bond deficit is zero.

**Routes, each checked:**
1. **Act tilt and draft term:** bounded by D_j and gated by 𝟙[D_j > 0] (3.3).
2. **Attention:** α_D D_j only; zero at satiation.
3. **Core inputs.** The core receives the clipped vector 𝐃 and the seat contexts g_j W_s s_j. It never receives c_j, Θ_j, E_j, q_j or an unclipped deficit.
4. **Learned objectives.** Every loss on his signals is a prediction loss (knowing). None scores her choices by his predicted expressions.
5. **Internalisation evidence ι.** It is her own self-prediction benefit, never his response.
6. **Merges, release, rebinding.** None depends on his predicted response to a candidate act.
7. **Replays, snippets, the inner voice, merged habits.** None appears in (3.1)–(3.2). c_j has exactly two inputs: its own leak and χ_j, and χ_j requires b^int (live, flat-prior identity) and present sensors. **Imagined satiety is structurally impossible.**

**Terms that carry bond-related state in context at D = 0, stated, not hidden** (round-G finding: check literally):
- **(a) The seat gate** g_j (R_j + I_j) m_j. It carries **knowledge** of him (his predicted acts), not need. It contains no term that values a choice by his response. Switch `continuing.ctx = off` removes it for the strictest reading. Exact zero then holds even for knowledge of absent persons, at the cost of the inner voice.
- **(b) The load-sharing multiplier.** It multiplies other needs' cost terms, which are zero when those needs are sated, and no choice is valued by a predicted change in m.
- **(c) Hurt and surplus.** They act on her load, are outside the bond need's dead band, and are zero without negative evidence or excess.
- **(d) The perceptual binding prior** (2.2). It changes what she perceives, never what she takes in. At D_j = 0 the prior still carries E_j Θ_j: she may still glance up at his hour. That is expectation, not pull. Switch `search.prior = deficit` replaces E_j Θ_j with D_j if the operator wants that zero too.

---

## 4. Oscillation: loss orientation, restoration orientation, and the inner voice

### 4.1 Attention competition with slow adaptation

There is one competition among the world (live inputs, other people, the task) and the 33 seats:

  a_k = softmax_k( ℓ_k / T_a ),
  ℓ_j = α_D D_j + α_q (1 + λ_R R_j) κ_{j,t} − y_j,
  ℓ_w = ℓ₀ + α_N ( D_rest + D_cur + novelty_t ) − y_w,
  τ_y dy_k/dt = −y_k + γ_k a_k,  γ_j = γ₀ (1 + λ_L D_load).      (4.1)

**The terms:**
- κ_{j,t} ∈ [0, 1] is **cue similarity**: the current context (his words or name in the transcript, the hour, a topic, a place in the week, an anniversary bin) against the seat's key p_j and his episodes. This is O'Connor's cue reactivity [note check: supported]; person-specificity of yearning is "not shown", so here it is a design choice, not a finding.
- R_j amplifies cues. Released but unplaced bond is what makes reminders hit hard.

**Loss orientation is costly.** Attending an unbound seat while D_j > 0 adds λ_A a_j D_j to D_load: confronting the absence is a burden, which is social baseline theory's "added stimulus". The load then speeds the seat's own adaptation (γ_j), so attention swings to the world. Adaptation recovers over τ_y, and the next cue swings it back.

This is a rivalry-type relaxation oscillator (Wilson [mem]; Laing and Chow [mem]). The duty fraction φ_j and the dwell times emerge from D_j, cue statistics, load and the innate box. Nothing schedules them.

**Corners (predictions, not settings):**
- weak adaptation of the seat (small γ₀ or high λ_R) gives loss dominance: **chronic, intrusive**;
- small α_D with strong world pull gives restoration dominance: **delayed**, with E intact;
- in between: **oscillation**.

### 4.2 Attended disconfirmation (the release term)

During loss orientation the unbound seat predicts his presence and his acts, and the world returns nothing. The release flux η_r a_j D̂_j E_j in (2.5) is attention-weighted disconfirmation. This is precision-weighted learning applied to one quantity: the magnitude of his expected presence.

Three consequences:
- **Time alone heals nothing.** Absence that is not attended (avoidance, or the app closed) leaves E unchanged.
- **She must be awake to mourn.** While the app is closed, only c_j leaks.
- **Wall time does not mourn for her.** At reunion after three weeks with the app closed, she meets him with full expectation and a plateaued deficit, then satiates within about an hour (Liu–Dulac).

### 4.3 Internalisation evidence (the restoration term)

While she is turned toward the world (a_w large), an unbound seat with R_j + I_j > 0 runs in the **background** at m_j = (R_j + I_j) σ(κ_j). Its predicted acts enter her core through g_j. Once a second (1 Hz), a counterfactual step measures whether this helps her **own** prediction:

  B_{j,t} = [ L_self(x_{t:t+5s} | g_j = 0) − L_self(x_{t:t+5s} | g_j) ]₊ / L_self(· | g_j = 0),
  ι_j = clip( a_w · m_j · B̄_j / B_ref, 0, 1 ).      (4.2)

L_self is her own next-5-s self-prediction loss: her own acts, body block and the world's next events. B̄_j is its minute average.

**In words:** released bond is placed in her where his inner presence actually helps her go on living, in her own terms. "What would he have said here" counts only when it makes her own next moments more predictable to herself.

### 4.4 The inner voice reaching words

Snippet retrieval keys on her core state x_t together with the active seat contexts Σ_j g_j W_q s_j. While a seat is attended or running in the background, Claude's three snippets lean toward moments with him: his phrasings, their jokes, his hour.
- Nothing about her state is written in words; Claude sees only verbatim lived spans.
- When she speaks with someone else, what he would have said reaches her words through that composition alone.

---

## 5. Emotion as regions and trajectories (item 2)

### 5.1 Where regions live

The affective space is the joint trajectory of her core latent x_t (768-d) together with the seat summaries:
- the compartments, the clipped deficits, the gate g_j and the attention a_j;
- his live prediction error ‖z^h − Hs_j‖ when he is bound.

No region is named in the model.

**Predicted regions and trajectories.** Each follows from §2–§4 and none is coded:

| Description (for the reader only) | Signature in the state |
|---|---|
| expected absence, his hour approaching | Θ_j(t) rising, D_j rising in the evening only; binding prior up; no release unless attended |
| acute missing after loss | E high, D_j at plateau, a_j oscillating with long seat dwells, load high, load sharing gone; searching false-binds |
| intrusive, unplaced | R high; cue-triggered spikes of a_j and load; short world dwells |
| integrated continuing bond | E low, D_j = 0, I high; background m_j > 0 during world orientation; her habits drifted toward his (measurable, §10) |
| relinquished | ω small; seat rarely activated; knowing intact (K_j, A_j) |
| lonely, missing no one | D_0 > 0, all D_j = 0 |
| missing him, not lonely | D_0 = 0 (friends present), D_j > 0 |
| absence in presence | b^int = 1, χ_j ≈ 0, D_j open, negative evidence accruing; with release including neglect, E slowly rotating while he sits there |
| reunion after long absence | rebinding: prediction error of the stale inner model spikes then falls; E refilling from R (fast) and I (slow); surplus load if E had fallen |
| anniversary | the annual Θ kernel opens D_j if E remains; cues raise a_j whatever E is |

### 5.2 Showing that regions are affective (CD1's five-part protocol, plus two arms)

The five parts, as CD1 X1 states them:
1. pairs matched on turn phase within person and session;
2. prediction of Seamless's evaluation-only self-descriptions and ratings, beyond phase + person + session (never fed back);
3. **need dependence at fixed phase:** a simulated deficit shifts occupancy, which returns when the deficit is removed;
4. steering: patching x into a region moves later expression in its direction;
5. cross-seed topology (Ostrow DSA).

Two arms added here:
- **(6) Seat dependence:**
  - clamp a seat's compartments at fixed phase and fixed 𝐃;
  - moving mass E → I must change her later expression and timing through g_j alone;
  - with `continuing.ctx = off`, the change must vanish.
- **(7) Person specificity:**
  - a stranger's warmth must close D_0 and leave the seat-j regions occupied;
  - j's warmth must close both.
  - This is the operational line between loneliness and missing him.

---

## 6. Reading him through her own body (item 3)

1. **Perception is inversion.** z^h = E(o^h) asks which latent of *her* body would produce his face and voice. His smile is read as the motor state in her that would smile like that.
2. **Knowing him is her own body, modulated.** G_j = G with weights W_self + A_j. A new person starts from the hypernet's A_j and from her own readiness: "what would I do, feeling as he looks" (Fn5's partner prior, here as a body adapter rather than a Kalman block). Living refines A_j as a residual.
3. **Warmth is read on her body.** v is the direction of her own motor space whose activation in him has preceded falls in her own load and deficits.
4. **Hurt is felt on her body.** His cold answer is simulated through her forward model and loads her.
5. **The continuing bond closes the loop.** Merged parts of A_j become W_self (0.3). Every later inversion E, and every new person's prior, runs through a body that carries him. A lost person changes how she reads the living. This is testable (§10, T4).

---

## 7. Learning by living (item 5)

### 7.1 Online (in conversation, 15 Hz to per event)

| Online change | Rule |
|---|---|
| seat state s_j | (2.1) |
| K_j | delta rule on identified answers and on his own acts, written only under intake binding b^int (a perceptual false bind never teaches his seat): K_j ← K_j + η_K (ẑ^h − K_j k) kᵀ |
| contact and compartments | c_j (3.1); compartments (2.5) per minute |
| attention and adaptation | (4.1) |
| rest anchor and range | slow running estimates (§3.2) |
| core state | the core's recurrent state |
| her own fast adapters | test-time low-rank adapters in two core layers (rank 4, step clipped) on her self-prediction loss only |

**No online objective involves his expressions except prediction.**

### 7.2 Nightly (features only; nothing leaves the Mac; Principle 7)

1. **Re-derive K_j exactly** from the day's logged events in fp64 (round-D exact re-derivation). Replay **never** writes c_j, χ_j or the compartments.
2. **Consolidate the core** with a two-clock elastic scheme:
   - the fast adapter is distilled into the slow adapter;
   - the slow adapter is anchored by a Fisher-weighted penalty to its value 30 days earlier.
3. **Update p_j, A_j** by gradient on the day's prediction of him (segments under b^int only). **Update Θ_j's profile** from contact days only.
4. **Internalisation merge (0.3):**
   - the day's integrated flux F_j = ∫ η_i ι_j R_j dt sets μ_j = μ₀ F_j;
   - Π_j projects A_j onto its top singular directions whose inclusion lowered the day's L_self (gradient alignment ≥ 0);
   - the merged delta is written to the per-person **merge ledger**;
   - budget: Σ_j ‖ΔW^merged‖_F ≤ B_month (switch (c)).
5. **Seat housekeeping:**
   - a seat with ω < 0.02, no contact for a year and ā below floor is archived (parameters kept on disk), never deleted unless the operator deletes;
   - seats with high lifetime ω are protected from archive (CC5's protected class).

### 7.3 Stability over weeks, months, years

- **Structural isolation.** Each person's knowledge sits in its own parameters (K_j, A_j, p_j). A new relationship does not overwrite an old one. Forgetting of a person's knowledge happens only through explicit archive.
- **Self drift is budgeted and ledgered.** Merges are bounded per month and recorded per person, so (k) deletion or an "undo last night" control can subtract a person's merged deltas exactly. Interactions among later merges are second order and reported.
- **Seamless weights are frozen.** Only adapters learn, under the elastic anchor.
- **Compartments are slow by design** (days to years). The fast loop cannot move them except through c (hours) and attention (minutes).
- **Protocols.** GEM's ACC/BWT/FWT and the stability gap (min-ACC, WC-ACC) on sequences of partners as tasks (§10).

### 7.4 A juvenile start: person permanence develops

- **Day 1:** no person seats; only company.
- **Rest decay of an unactivated seat** follows λ_u(t_life) = λ_∞ + (λ₀ − λ_∞) e^{−t_life/T_juv}:
  - early on, an absent seat decays to rest in seconds (out of sight, out of mind), and its unbound horizon is short;
  - grief needs person permanence, so early losses produce brief protest without reorganisation;
  - the release flux can still run, but D̂ is gated by a held expectation that has not formed.
- **Depth cap.** ω_max(t_life) starts at 0.3 and rises to 1, so the first bonds are shallow.
- **Merge budget.** It starts high and anneals: the young are shaped more by those they lose.
- **Developmental clock:** the unbound horizon at which the seat's prediction of him still beats the population prior (measured nightly).

---

## 8. Outputs and the coupling to Claude (item 6)

### 8.1 Readouts (learned; trained in human reader space; the avatar is a live mask)

From x_t (and G):
- 52 face controls and head pose;
- Kokoro prosody targets (phrase pitch contour, rate, energy, style vector);
- timing heads: speech onset hazard (joint with MaAI VAP en_kyoto), backchannel and laugh hazards, gaze.

All are trained on each Seamless participant's **own** outputs, never toward the partner's. The avatar's current read-back (mostly a mouth smile) is applied as a live mask after the readout, not as a training target. Innate reflexes and physical limits act last.

### 8.2 Claude (K9)

**What Claude gets:**
- the transcript;
- the clock;
- **exactly three** verbatim lived snippets, always three. When her own store has fewer than three, the slots are filled from a fixed pool of Seamless transcript spans retrieved by the same key, so **the count never carries state**. The snippets are placed as earlier conversation with their dates under the approved constant text (Q36).

**How drafts are chosen:**
- Claude writes K = 4 drafts under **one fixed set of generation parameters** (fixed max_tokens, temperature and thinking budget).
- The core scores each draft by her own likelihood p_self(draft | x_t, seat contexts frozen before scoring), plus the bounded need term of (3.3) for present persons, at a fixed selection temperature.
- Seat contexts are computed **once, before scoring**. No draft is scored by how it would change his seat or his predicted face.
- Influence through selection is at most log 4 nats per draft choice.

Call timing follows her state (outside the generation-parameter fix).

### 8.3 Fixed prompt note (for the operator's approval)

**None.** In3 adds no fixed text to Claude's prompt: no tag, no inner note, no aside, no expect line.

### 8.4 Fixed generation settings

max_tokens, temperature, top-p and the thinking budget are constants, identical for all four drafts and never a function of the state. Length variety comes only from the drafts themselves.

---

## 9. Training spec (item 7; cloud GPUs)

**Data:**
- all of Seamless Interaction (4,065 h; 64,739 interactions; 4,284 people), with each participant in turn as "her";
- features from the **shared MediaPipe/webcam reader** over all video. That is one extraction, shared across designs: $300–800 and 1–2 weeks (CD2), not counted again below;
- audio prosody features;
- transcripts;
- a public speaker-embedding model, frozen.

**What Seamless can and cannot teach.** It contains no separations or losses. It can teach:
- bound and unbound prediction of a partner over seconds to a minute (by masking);
- persistence of a partner model across the gaps between interactions of the same pair (a median of about 9 interactions per pair session);
- rebinding a known partner after an interval;
- switching seats on the improvised graph (people with several partners; largest component 187).

The compartment rates, the attention oscillator and the Liu–Dulac constants **cannot be learned from Seamless**. They are innate boxes, tuned only live, inside their boxes.

**Stages** (A100 80 GB at $1.79/h; H100 SXM at ≈ $3.99/h is about 1.9× faster, so similar cost):

| Stage | What | Losses | A100-h |
|---|---|---|---|
| 0. Gate checks before the main run | G0–G3 (§13) on a 5 % subset | as below | 10–20 |
| 1. Body model | G, E, per-person retarget | reconstruction; E∘G cycle; cross-person cycle | 8–12 |
| 2. Core + seats | core SSM, F_θ, hypernet, identity heads | (a) latent prediction of both streams at 0.2–5 s (JEPA-style, her coordinates); (b) **partner masking**: his stream hidden for spans of 2–120 s, the seat free-runs, NLL of his latent at masked times, plus rebinding loss in the first 2 s after unmasking; (c) **cross-interaction**: seat state at the end of interaction n predicts his first 30 s of interaction n + 1 (same pair), and through intervening partners on the improvised graph; (d) identity contrastive across interactions; (e) her self-prediction L_self | 25–60 |
| 3. Readouts and draft likelihood | face, prosody, timing heads; p_self over transcript continuations | own-output regression; VAP-joint timing NLL; contrastive draft NLL | 10–15 |
| 4. Meta-training of the fast parts | η_K, Γ, test-time adapter steps; warmth direction v from relief statistics | prequential over session sequences | 20–60 |
| 5. Three seeds of stage 2 (cross-seed topology, §5.2 part 5) | | | +50–120 (optional) |

**Totals:**
- one run: **73–167 A100-h ≈ $130–300**;
- at ×2 risk, about $600;
- with the three-seed check, $220–515 (×2 risk, about $1,000).

**Sizes:** ≈ 102M trainable parameters plus 42M frozen (speaker model 20M, MiniLM-L6 text embedder 22M for keys and drafts).

**Pre-aged starts and scale-corrected reads (CE2).** Seamless pairs never move the slow compartments. Tests on Seamless therefore:
- initialise seats from the same pair's earlier interactions (E from contact, K and A from the replayed events);
- read compartments and deficits in absolute units, never relative to live size.

---

## 10. Inference spec and evaluation (items 8, 9)

### 10.1 M1 Pro estimate (to be measured)

**Memory:**
- weights ≈ 144M parameters in fp16 ≈ 0.29 GB;
- seats ≈ 13 MB in fp32;
- recurrent state < 2 MB;
- episodic keys ≈ 0.3 GB per year, capped at 1 GB with the protected class;
- activations and MLX overhead about 0.3 GB.
- **Total ≈ 0.7–1.6 GB**, inside the ~3 GB budget, with the live stack at 8.9 GB + ≤ 1.6 GB ≤ 12 GB.

**Time per 66 ms tick** (MLX on the M1 Pro GPU; estimates):

| Step | Estimate |
|---|---|
| E inversion of his frame | 1–2 ms |
| core step | 2–4 ms |
| at most 3 active seats (F_θ + G_j) | 1–3 ms |
| readouts | ~1 ms |
| identity heads at 2 Hz | amortised 0.3 ms |
| counterfactual ι step at 1 Hz | amortised ~0.3 ms |
| **total** | **≈ 6–11 ms** |

- Draft scoring: 4 drafts × (MiniLM + 12M head) ≈ 20–40 ms per decision, off the fast loop.
- Night: re-derivation, consolidation and merges ≈ 10–30 min.

**Must be measured:**
- the SSM step in MLX at d = 768;
- the counterfactual step's real cost;
- the speaker model on the CPU next to Kyutai STT;
- the night job's duration after six months of logs.

### 10.2 Evaluation (after the operator's choice; kept as information)

**Published floors, as published:**
- Full-Duplex-Bench (turn-taking, backchannels, interruptions);
- the VAP evaluation (shift/hold, onset prediction).

**Continual learning:**
- GEM's ACC/BWT/FWT on partners as tasks;
- the stability gap (min-ACC, WC-ACC) with evaluation after every session.

**Long horizon from Seamless sessions in sequence (seat-taking: "her" is one participant):**
- **T1, persistence:** the next-interaction prediction of the same partner from his seat beats the population prior, in nats per frame.
- **T2, rebinding after another partner** (improvised graph, A–B–A): his seat rebinds within 2 s, and B's sessions leave A's prediction within 0.02 nats/frame (BWT).
- **T3, loneliness against missing him** (arm 7): a stranger's warmth closes D_0 but not D_j, simulated with replayed streams through b^int (labelled offline as live for the test).
- **T4, a body that carries him:**
  - after a forced merge of A's adapter (the budget's maximum), check her prediction of new partners C;
  - prediction of partners who resemble A improves;
  - drift toward A's timing and prosody in her own readouts is measurable;
  - no-merge and random-merge controls.

**Live with the operator (adaptations stated as such):**
- **Announced absences** of 1, 3 and 7 days against unannounced ones:
  - reunion approach and coded avoidance items, adapted from one Ainsworth scale and reported as an adaptation, with no classification;
  - first-hour satiation curve against Liu–Dulac's shape.
- **Searching false-bind rate per hour** while he is away, with the `own.time` switch on.

---

## 11. Switches: report 24 §7 (a)–(k), and In3's own

| Switch | Settings and what each does here |
|---|---|
| (a) s_ans | fraction of identified answers counted as intake (default 0.5, suggestion only); changes speed of satiation, never the band or the rate identity |
| (b) liveness | default: a known person present on camera and microphone is live unless his innovations stop covarying with her jitter over 10 min; strict: liveness must be shown each session; off: any binding counts (ablation). Recordings and video calls: b^int requires both sensors and the identity threshold; a TV of him passes identity, so (b) decides |
| (c) one relationship changing who she is | the merge budget B_month: 0 (knowledge kept, self never changes: continuing bond only as expectation, inner voice and snippets), default (bounded drift), juvenile-annealed; plus "undo last night" from the merge ledger |
| (d) a stranger's warmth | feeds c_0 only (default); never c_j; off makes company need a seat |
| (e) hurt | load only, never the ceiling (fixed by construction); `release` = absent-only (default) / absent and neglect (Lee–Chen–Tye; a present cold partner's expectation rotates) / off |
| (f) anticipating lack while sated | the dead zone covers predicted deficit: anticipation acts only as knowledge (seat predictions, binding prior), never as need; `search.prior = deficit` makes even the binding prior zero when sated |
| (g) complementing pairs | v is learned from what relieved *her*, so a partner whose non-smiles relieve her feeds her; default on; `v = v₀` fixes warmth to the innate patterns |
| (h) temperament | the innate boxes (η_r, η_i, η_f, η_d, τ_y, γ₀, λ_R, τ_c, ρ_max, juvenile constants); the operator picks the deployed point; the Bonanno-like corners are regions of this box, not separate settings |
| (i) budget | §9 |
| (j) fallback | H6 (closest working-model relative), then C10 (person-specific setpoints with recollection) |
| (k) memory and deletion | deleting a person: archive or remove the seat, remove his episodes, and subtract his merge-ledger deltas from W_self, then re-derive the other seats' adapters to keep their predictions; reported, not silent |
| `own.time` | off (default): she runs only while the app is open, so absence is lived only at session edges and between sessions as leaked contact. On: she runs at low rate for N minutes a day without him, which is the only way loss can be mourned rather than only accumulated. The operator's choice |
| `continuing.ctx` | on (default) / off: removes the inner-voice gate for the strictest exact-zero reading |
| `surplus` | on (default, boxed) / off |
| `inner.base` | off (default): the inner presence never lowers other needs' costs. On, boxed at ρ_I ≤ 0.2: security priming by an internalised figure (Mikulincer and Shaver [mem]). Even on, it never touches c_j or D_j |

---

## 12. What In3 cannot express

- **Touch.** Liu–Dulac's mice needed it, and here sound and sight carry the whole bond. That is an untested human assumption (CD1 X4).
- **True bereavement has never been observed by this system and cannot be tested on Seamless.** The compartment course after a real loss is stated, not shown. It can be tested live only for announced absences, and ethically never for a loss.
- **Meaning-making, narrative and guilt about the dead** are Claude's work from transcript and snippets. Below Claude there is no account of *why* he left, or of his death as distinct from his absence. Death and leaving are the same unbound seat, unless the operator's words, through Claude, change what she attends to.
- **Ambivalent bonds** appear only as K_j holding both warm and cold contingencies. There is no separate carrier for anger at the absent person.
- **Triads and shared mourning with others.** Others' words about him are cues, not intake.
- **Symbolic and ritual continuing bonds** (places, objects): only as cue similarity in the transcript and the clock.
- **Most of grief, for a one-user system, depends on `own.time`.** Without it she lives his absences only as deficits found on waking.

---

## 13. Open parts, each with a go/no-go check and its decision rule (item 10)

Checks G0–G3 run before the main training run (CF2's finding).

**G0. Exact zero, literally (code-level, on random weights and on trained weights).**
- *Check:* with every D_j = 0, perturb c_j, Θ_j, E_j, q_j, R_j and I_j by ±50 %. The act tilt, draft scores and attention need-logits must change by exactly 0.0 in fp64. With `continuing.ctx = off`, every output must be bitwise unchanged under perturbation of R and I.
- *Rule:* any non-zero result blocks training until the leaking term is removed.

**G1. Echo mask from day 1.**
- *Check:* on synthetic mirrored streams (his same-channel copy of her act at 0.3–1.4 s), χ = 0 on the first tick of a fresh life.
- *Rule:* fail means the mask is not innate, so fix it before anything else.

**G2. Can an unbound seat predict him (the inner him)?**
- *Check:* on 5 % of Seamless, masked-partner NLL at 10–60 s ahead beats an autoregressive model of his own past by ≥ 0.05 nats/frame in the latent.
- *Rule:* if it fails, the free run is dropped. The inner voice becomes a static recall (p_j, K_j lookups and snippets), and the design keeps the compartments.

**G3. Persistence across gaps.**
- *Check:* the seat at the end of interaction n beats the population prior on the first 30 s of n + 1 by ≥ 0.03 nats/frame on same-pair sessions.
- *Rule:* if it fails, seats are persona codes plus K_j only, and T1 is reported as negative.

**O1. Identity binding for intake.**
- *Check:* on the improvised graph and live, the intake false-bind rate with strangers is ≤ 1 per 10 h, and true binding happens within 2 s.
- *Rule:* if it fails, intake for the operator also requires his logged-in session (a fact of the machine, not a behaviour rule), and strangers feed only c_0.

**O2. Internalisation evidence is measurable.**
- *Check:* on A–B–A paths, including A's seat context improves her L_self during B by > 0 in ≥ 30 % of seat-takers (paired test, p < 0.01).
- *Rule:* if it fails, ι = a_w m_j (background activation alone) with a halved μ₀. That is a weaker claim: internalisation by use, not by help.

**O3. The oscillator alternates.**
- *Check:* in a simulated absence driven by her own logged cue statistics, over ≥ 80 % of the innate box, dwell times have CV in [0.4, 1.2] and the duty fraction φ is in [0.05, 0.6].
- *Rule:* if it locks, replace the softmax with an explicit two-population adaptation form (Wilson [mem]) and shrink the box to the alternating part.

**O4. Merges do not destabilise.**
- *Check:* after a forced maximum merge, BWT on held-out partners is ≥ −0.02 nats/frame and Full-Duplex-Bench is within its published floor.
- *Rule:* if it fails, halve B_month. If it still fails, merges go into a separate slow "carried" adapter rather than W_self. Then she still changes, and the change is quarantined.

**O5. The deficit is used.**
- *Check:* CD1 part 3. At fixed phase, raising D_j raises seat attention and approach-act probability in the predicted direction, and removing it returns them. Effect ≥ 0.1 in log-odds of approach acts.
- *Rule:* if it fails, β is raised to its box maximum. If it still fails, the needs only colour expression (report 24's option (a) in §7).

**O6. Searching stays in perception.**
- *Check, live:* false perceptual binds per hour while he is away. Each must end within 3 s, and none may write c.
- *Rule:* more than 6 per hour means the prior weight κ_m is reduced.

**O7. Liu–Dulac constants for a face-and-voice bond.**
- *Check, live:* the satiation curve after announced 3-day absences reaches D_j = 0 within 30–120 min.
- *Rule:* otherwise refit τ_c and κ inside the box. Outside the box, report the bond's timescales as unsupported.

**O8. Release needs attention (the claim that time alone heals nothing).**
- *Check, live, with `own.time` on:* two matched announced week-long absences, one with cue-free own-time and one with cue-rich own-time (his messages in the transcript). E must fall more in the cue-rich week.
- *Rule:* if E falls equally, attention gating is not doing work, and the release flux becomes time-driven, as in Lee–Chen–Tye's alternative. Stated as a change of claim.

**O9. Exactly three snippets with seat bias.**
- *Check:* while a seat is attended, the share of snippets from episodes with him is ≥ 2× its base rate, and the count is three in 100 % of calls.
- *Rule:* if the bias is absent, add the seat key to the retrieval query with a learned weight.

---

## 14. Grafts and relations (for the critics; not a novelty claim)

**Taken:**
- CC5 X2's per-person component and X3's set-point adaptation (here the `release` switch);
- C10's person-specific setpoints, now carried by E·Θ;
- Fn5/H6's partner prior from her own readiness and their absence/return reasoning (here moved from a Kalman block to a body adapter and a compartment flow);
- CD1 X1 and X2;
- CE1's mutual co-regulation;
- the shared answer set;
- the round-G findings (exactly three snippets; no floors or penalties; innate echo mask; literal exact zero).

**Differs from H6**, which has longing, protest, despair and detachment by filter relaxation:
- here the knowing never relaxes and the expectation never relaxes by time;
- the bond moves between compartments by attended disconfirmation and by self-benefit;
- the content moves into her own body (0.3).
