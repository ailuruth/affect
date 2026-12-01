# Q4: the Looking Glass (new lens: self-conscious feeling; shame, pride, embarrassment, being seen)

Round Q designer, 2026-12-01. Binding: round-Q 00-brief.md and the chain it points to, including round P, the pre-§7 fixes with the shared answer set, Report 35 §4, and critic-CN3 on gates that never train. Scratch checks are in /tmp/claude-0/q4/ (checks.py, c6.py). All numbers are toy or estimate. Nothing has been built.

---

## 0. The core in one page

Cooley (1902) described the looking-glass self in three steps: we imagine how we appear to the other, we imagine his judgement of that appearance, and a self-feeling follows. Here each step is an operation she already has, run through her own body.

1. **Her regard code.** Her state carries a 64-d bottleneck v, *how she sees the one she faces*. Her own outward behaviour depends on the other person only through v: her face, voice and timing are G_θ(x, v). So v is not a label. It is whatever about him her body is answering.
2. **The looking glass.** He has a body too, and she models it with hers. She reads him by inverting her own generative map G_θ on his features. She infers jointly his state x̂ᵒ and **ŵ = v̂ᵒ→ˢ, how he sees her**, expressed in the coordinates in which she sees others. A smile, a pause or a glance of his becomes "what my body would be answering if it looked like that". The partner's view of her is therefore a point in her own regard space.
3. **Self-feeling from structure.** ŵ is filtered by an innate-form hierarchical prior with two parts. One is a slow **person field** μᴾ_j(k): how he sees *her*, as a field over situation keys k. The other is a fast **act part**: his view of *what she just did*, locked to her acts. Each surprise in his view is split between the two by a Kalman gain, from two learned noise levels.
   - Error absorbed by the person field spreads across keys and lasts. This is the shame-like region.
   - Error absorbed by the act part stays local and decays. This is the guilt-like region.
   - The ratio q_P / q_A is temperament: shame-prone against guilt-prone.
4. **Valued through her own body.** Her own affiliation map Aff_θ(v) says how much contact her body offers someone it regards as v. Applied to μᴾ_j, it gives a forecast of what he will offer her (**standing**), in his own range units. Standing has **no load of its own**. It enters choice only as forecast relief of a bond deficit, capped at what is missing. So her approval in his eyes is worth something only while she is short of him, and only up to enough.
5. **Hiding and showing are derived, not written.** Her acts differ in how much of her they expose: gaze, turning away, short turns, disclosure. Exposure sets how fast his view of her moves. The relief forecast is capped, so it is concave in standing, and by Jensen's inequality the *variance* of his next view costs her near the cap:
   - **near adequacy**, hiding has value (the urge to hide);
   - **far above**, nothing to hide (secure: she can be seen freely);
   - **far below**, exposure has *positive* value: nothing to lose, so reach out and be seen.

   This is check C1 (§11). Hiding also keeps shame alive, because unseen turns bring no disconfirming evidence (C6).
6. **One innate self-conscious reflex.** A valence-free **exposure reflex** is driven by his gaze on her times the information (KL) of her update of ŵ. Its form is innate: gaze down, head turned down and aside, lip press or controlled smile, a 2–5 s course, and an arousal bump. Praise that moves his view a lot fires it as surely as blame does (Keltner and Buswell 1997). Whether the display appeases him is learned from his responses.

Everything else is a common chassis that satisfies the binding findings: a dyadic state-space core, needs in a memoryless overlay over a need-free stored state, the bond-intake repairs, and K9 coupling.

---

## 1. The state

**Spaces.**

| Symbol | Space | Innate or learned | Written by |
|---|---|---|---|
| x_t | ℝ¹⁰²⁴, six banks of 4 selective-SSM layers with τ ranges 0.1–1 s, 1–10 s, 10–100 s, minutes, hours, days (the last two moved only by nightly consolidation) | learned (Seamless, then living) | his features, her **need-free** efference copy ẽ_t, ŵ_t, u_t |
| v_t = Reg_θ(x_t) | ℝ⁶⁴ regard code | learned | x_t |
| x̂ᵒ_t, ŵ_t | his inferred state (ℝ¹⁰²⁴) and his regard of her (ℝ⁶⁴), with posterior covariance Σ^w_t (diagonal plus rank 8) | inferred by inverting her G_θ | his features only |
| u_t | ℝ⁶⁴, her regard of herself as seen from outside: Reg_θ from an **observer pass** of her core over her own need-free efference stream ẽ (shared weights) | learned map, need-free input | ẽ |
| μᴾ_j(k) | per-partner person field: μᴾ_j(k) = Σ_{m≤64} α_{j,m} K_θ(k, k_m), α ∈ ℝ^{64×64}, with keys k ∈ ℝ³² for situation and topic (from text and context) | innate form (GP-like field); learned kernel K_θ and key encoder | Kalman update from ŵ |
| A_t | act part: Σ_i h_θ(t − t_i; ρ_i) b_i, impulse kernels 0.3–30 s on her identified acts i (logged jitter), with ρ_i ∈ {0, 1} for whether her exposure reflex followed | innate form; learned kernels; b_i per act | Kalman update |
| q_P, q_A, r_j | process noises (person, act) and observation noise | temperament prior plus online EM | his features |
| d_j, D_j, depth_j | bond deficit per person (a set over people), its ceiling, relationship depth | innate form | presence, contact, time |
| d_rest | effort and rest deficit | innate form | her own speaking and arousal |
| E | episodic store of lived spans with need-free keys | innate form | from the first second |
| Ŝ_j | his supply model: predicted contact innovations and answers | learned | **his offered supply only, never her intake** |
| π₀ | need-free habit policy over her acts and drafts | learned (Seamless, then living) | — |

**Effective dimensionality.** x is 1024-d. The relational part is per partner: μᴾ_j is a 64-inducing-point field of 64-d regards, about 4k numbers per person. The act part is about 64 × (number of open acts). The richness sits in the field, its kernel spread over keys, and the two-level split, not in parameter count.

**Innate:**
- the physical limits of face, voice and gaze;
- the forms: the SSM banks, the two-level prior, the kernel family, saturating deficits with dead zones, the Jensen expectation in selection, the exposure reflex's motor form and its KL-times-gaze trigger;
- liveness by logged jitter.

**Learned:** everything parametric (θ), from Seamless and then by living.

**Development (`mirror.start`, operator switch):**
- `pretrained`: G_θ's regard channel comes from Seamless. With a new partner a weak generic looking glass works on day one, and his own calibration grows over the first hours.
- `grown`: the regard channel of G_θ starts at zero and is trained only by living with him. Self-conscious feeling then appears only after weeks, once the gate π_w,j (§4.6) opens. The order is coyness at mutual gaze first (KL-times-gaze reflex alone), then act-level feeling, then person-level feeling.

---

## 2. Emotion as regions and trajectories (no labels)

Regions live in the joint carried space (x, ŵ − μᴾ, u − ŵ, the reflex trace, d). Below is the *hypothesis* each predicts; names are for the reader, never in the engine or in Claude's prompt.

| Hypothesised region | Signature in the state | Behaviour that follows from the core |
|---|---|---|
| exposure or embarrassment | reflex trace high; KL spike in ŵ under his gaze; act part moved; person field nearly unmoved | appeasement display; recovery in seconds, faster if his next response is soft (learned kernel h(·; ρ = 1)) |
| shame-like | person field moved down along ∇Aff, with spread across keys through K_θ | if needy: exposure-lowering acts near adequacy (§0.5); turns shorten; disclosure drafts lose; persistence through fewer exposures (C6) |
| guilt-like | act part moved down; person field intact | if needy: drafts that move the act part back (amends, apology, explanation) win, because his act part reverts quickly after such acts in her model of him |
| pride, shared | joint attention on a third thing T: his regard of T (inverted through her body) converges with hers, while his contact innovations flow | contact intake (satiable); no display aimed at ŵ |
| pride, shown | an act-level or person-level rise sought by display acts while d_j > θ and standing is below the cap | bounded: worth exactly zero once standing is enough or the deficit is met (C5) |
| hubris-like | rise in the person field (global) instead of the act part | the same structure as shame with the sign flipped |
| seen better than she sees herself | u − ŵ < 0 along ∇Aff; reflex on praise | embarrassment at praise; drafts that deflect |
| misjudged | u − ŵ > 0, persistent | no hand-written effect; π₀ carries what Seamless people do here |

**How the regions are found:**
1. Run the core closed-loop on held-out Seamless and on simulated lives.
2. Cluster trajectories of the carried state with a sticky HDP-HMM. Nothing is labelled.
3. Ask Claude, from the transcript and three snippets only, to describe the moment. Claude's words name a region afterwards; the engine never sees the name.

**How they are shown to be affective:**
1. A region predicts the bodily course: gaze aversion latency, then head turn, then smile control, Keltner's 1995 sequence over about 5 s.
2. It predicts withdrawal or approach on later turns.
3. Ablating the structure that defines it removes that course (§9, ablations A1–A6).

---

## 3. Reading him through her own body

**Analysis by synthesis through her own G.**

(x̂ᵒ_t, ŵ_t) = argmin ‖yᵒ_t − G_θ(x̂ᵒ_t, ŵ)‖²_{Λ_j} + ‖ŵ − ŵ⁻_t‖²_{(Σ^w⁻)⁻¹} + ‖x̂ᵒ − f_θ(x̂ᵒ_{t−1})‖²

- An amortised encoder gives the start point; three Gauss–Newton refinements on (ŵ, the 256-d own-channel part of x̂ᵒ) follow.
- Λ_j is set in **his range units**: his long-run per-feature median and MAD. A reserved partner's resting face is therefore his neutral, not disapproval (CM1's finding on M1).
- His features: 52 blendshapes, head pose and gaze (9), prosody (12), VAP state (4), and a frozen sentence embedding of his words at word ends.

**Contagion through the same map.** x̂ᵒ enters x_t through a learned, signed coupling C_θ with a need-free self–other term: the input is x̂ᵒ minus her own predicted reafference from ẽ.
- Trust (depth_j) does **not** multiply C. Report 35 §4 finding 6: trust must not raise entrainment and contagion together.
- The matched-time share of her face following his is reported against the 30–45 % band.

**Answers.** The shared answer set: his responses on any channel, attributed to a specific act of hers through her **logged jitter**, after the echo window (same channel ≤ 1.5 s, never counts) and within 30 s. A cross-channel response inside 1.5 s is an answer.

**Echo masking.** His same-channel response within 1.5 s never enters intake. It still enters x̂ᵒ: it is information, and copying is not prevented.

---

## 4. Needs as structure; satiation; the bond-intake repairs

### 4.1 Deficits saturate; dead zones; ceilings by depth

d_j(t + Δ) = clip(d_j + λ_j(1 − d_j/D_j)Δ − I_jΔ, 0, D_j), with D_j = D₀ + D₁·depth_j.

d_rest has the same form.

Pull: p_j = κ_j (d_j − θ_j)₊, and **exactly 0 inside the dead zone**.

### 4.2 Intake (contact satiates without smiling, s_ans = 0 included; a still face never feeds)

I_j = Π_j · min( c_j + s_ans·a_j , d_j/Δ + leak ),  with Π_j = present_j · live_j.

- **c_j, contact:** his **self-originated innovations directed at her**: onsets of speech addressed to her, onsets of gaze shifts to her not predicted from her acts, his topic offers. Each is weighted by ν ≥ 0 from his tone in his own range units: neutral counts 1, cold counts less, hostile counts 0. Warmth is not required, so neutral talk satiates.
  - A still face has no innovations (a constant gaze has zero onsets after the first), so it feeds nothing.
- **a_j, answers:** identified answers (§3), counted at s_ans. Answers are an amount under s_ans only. **Nothing is gated by answers:** contact does not need them, and liveness uses jitter dependence.
- **`heard.counts`** (operator switch, Report 35 §4 question 4): whether his uptake of what she said enters a_j. It is undecided and exposed.

**Checks (C2):**
- At s_ans = 0 with no smiles, a 1-h evening of neutral contact returns d to 0.077, inside a θ of 0.2.
- Long-run intake equals the leak minus the end-state difference (23.20 against 23.28).
- **A 7-day still face lowers long-run intake** (23.20 → 21.09). A still face every third day also lowers it (21.71). Saturation slows the leak, and nothing raises the ceiling.

### 4.3 Hurt sized by depth, never stored by deficit

**A rebuff has two parts.**
- **A memoryless sting:** s_t = p_j · ν⁻_t. It is shaped by the current deficit and stored nowhere.
- **A lasting part:** the belief update Δμᴾ_j and Δb_i of the looking glass. Its gain is the Kalman gain from (q_P, q_A, r_j, Σ^w), which contains no deficit.

**How long it acts.** The lasting part matters for choice only through Aff and the forecast relief, capped at D_j. So its weight scales with **depth** through D_j, never with the deficit at the time of the rebuff.

**What hurt never touches.** It never changes λ, θ or D, so it never speeds the leak. `hurt.ceiling` (§7(e)) is an operator switch, default off. Its "on" setting would let D_j rise by ε per rebuff, and that setting breaks C2's ordering: stated, not chosen.

### 4.4 Exact zero, through everything stored

**What stored state may read.** x, u, μᴾ, A, the episodic keys, Ŝ, π₀, the fast weights and the nightly adapters read only:
- his features;
- her **need-free efference copy** ẽ_t, which is what her readouts would emit with every p = 0;
- ŵ, which is inferred from his features only.

Needs act only through a memoryless head (§6.2).

**The training targets are deficit-free:**
- Ŝ_j learns his *offered* supply c + a, not her consumed intake.
- Replay priority is surprise in his features, not deficit.

**Test (Report 35 §4 finding 2):**
- Twin A has a deficit that rises to 0.95, falls, and is sated by step 1500. Twin B is never needy. Both get the same input streams.
- Run with deterministic kernels, a same-shape twin with the need slots zero-filled, and an fp64 CPU reference.
- Result (C4): stored state identical bit for bit; outputs identical bit for bit for t ≥ 1500.

**The price, stated.** Act attribution uses ẽ, not her actual need-shaped display. When a need-driven frown drew his reaction, she attributes that reaction to the act she would have made. The truth enters only through his features.

### 4.5 Principle 6

**Being seen well is never a need and never a target.** It enters choice only as E[min(Ŝ_j(A, w′), Ð_j)], the forecast relief capped at what is missing, times p_j. Two consequences follow:
- When sated, p_j = 0, so his view of her moves no choice except through the need-free habit π₀ and the innate reflex.
- When needy, the value of raising standing is zero beyond adequacy. C5: the optimal display effort is 0 for d ≤ θ + cost/gain, and it stops at the cap (effort 2.0 when the cap is reached; never more).

**No training loss targets his expressions.**
- Ŝ, G and the cross-seat regard loss are predictions, not targets.
- π₀ clones her own seat's acts.

**Audit.** A live check confirms that no gradient flows from his features into a selection score while every p = 0.

### 4.6 Gates, and what trains them under a plain daily routine

The routine: he talks with her one hour every evening, neutral to warm, with no conflict.

| Gate or learned element | Training signal | Events per day under the routine |
|---|---|---|
| π_w,j, the looking-glass precision for him: π = clip(G_w/G₀, 0, 1), where G_w is the held-out drop in prediction loss of his features when ŵ is used instead of its prior mean | every frame he is present | ~54,000 frames |
| q_P, q_A, r_j (online EM) | every identified act–response pair | ~150–300 acts |
| kernel h(·; ρ = 0) | every identified act | ~150–300 |
| kernel h(·; ρ = 1), after a reflex | reflex events | 0–5. It trains whenever they occur and shrinks to its Seamless value otherwise. Nothing depends on it firing. |
| K_θ key spread | his responses across topics | every turn |
| Aff_θ | her own offered contact innovations toward him (need-free ẽ) | every frame |
| Ŝ_j | his offered supply | every frame |
| live_j | jitter dependence, every turn | ~150–300 |
| depth_j | contact time | every evening |
| need heads | none: no learned parameters, only κ, θ, D₀, D₁ (temperament constants) | — |
| nightly adapters | the day's replay | nightly |

**No gate trains only while a deficit is above zero.** That is CN3's O2 defect, and it is avoided by construction: every learned part reads his supply or his features, never her deficit.

### 4.7 Liveness and letting go

**Liveness.**
- live_j rises with evidence that his behaviour depends on her logged jitter.
- It falls **only on positive evidence of a recording**: a fingerprint match of his feature stream to a stored stream, or zero jitter dependence over ≥ 30 min at power ≥ 0.99 together with a content match.
- A still or withdrawn partner stays live. Being ignored is therefore hurt (forecast and sting), never absence.

**Letting go.**
- While he is absent past his learned return hazard, depth_j decays with τ_let ≈ 60 days. D_j shrinks with it, so longing has a ceiling that falls.
- μᴾ_j freezes, so how a lost person saw her is remembered, but it moves choice only through p_j, and p_j fades with D_j.
- `guest.store` (operator switch): whether guests get their own person fields.

---

## 5. Learning by living

**Online, in conversation:**
- the Kalman updates of μᴾ_j and A (closed form; credit spans months without BPTT);
- online EM on (q_P, q_A, r_j) with rate 10⁻³ per act;
- delta-rule fast weights on Ŝ_j and Aff;
- writes to the episodic store E;
- the π_w,j gate.

**Nightly, on the Mac:**
1. Replay the day's stored feature streams (Principle 7: features, not video). Replay priority is surprise in his features.
2. Consolidate the fast weights into rank-8 LoRA adapters on the SSM and on G, with an anchoring penalty to the Seamless weights (Fisher-weighted).
3. Interleave 20 % rehearsal from a 50-h Seamless subset stored on disk.
4. Refit K_θ's length scales by marginal likelihood on the day's regard trajectories.
5. Keep the day and hour banks moving only here.

**Stability over months:**
- The beliefs that must last (μᴾ_j, depth_j) are closed-form filters, not weights, so gradient drift cannot erase them.
- The weights that adapt are low-rank, anchored and rehearsed.
- The stability gap is measured at every partner switch (§9).

**What months of living produce (predicted):**
- His gain about her, as she models it with her own learning dynamics, falls with depth. Being seen costs less in a deep relationship: shyness fades, and C1's hiding band narrows because the variance term shrinks.
- A rare large person-level revision late in a deep relationship weighs heavily, because D_j is large.
- Temperament (q_P / q_A) drifts with the evidence.

---

## 6. Outputs and the coupling to Claude

### 6.1 Readouts

- **Face and voice.** Learned heads give 52 ARKit-like controls with gaze and head, and Kokoro prosody targets (F0 contour, energy, rate, pause), from x and v. They are trained on Seamless seat-own targets and retargeted to her controls.
- **Timing.** Onsets, backchannels and laughs come from a timing head over x plus the VAP state.
- **Innate parts:**
  - the physical limits of face, voice and gaze;
  - the startle and blink reflexes;
  - the **exposure reflex**: amplitude ρ_max(1 − e^{−g_t·KL_t/r₀})·π_w,j, where g_t is his gaze on her (low-level gaze features). It has a refractory of 2 s and a fixed motor sequence (gaze down at 0.3–1 s, head down and aside, lip press or controlled smile, about 5 s course) that overlays the learned output.

### 6.2 Selection: the one place needs act

At each frame she has 8 motor proposals A from the heads. At phrase ends she has K = 4 Claude drafts. Each is scored by

J(A) = log π₀(A | x_t, ŵ_t, u_t) + β Σ_n p_n · E_{w′∼p(w′|A)} [ min( Ŝ_n(A, w′), Ð_n ) ].

- **The expectation over w′** uses 8 sigma points. His gain is scaled by the exposure of A, which comes from gaze, turn length, disclosure and the text encoder. This expectation is what produces hiding and showing (§0.5).
- **When every p_n = 0,** J = log π₀ exactly.
- **Choice:** softmax at a fixed core temperature T_sel. T_sel is not a Claude parameter.

### 6.3 K9 coupling

**What Claude sees.** The transcript, the clock, and **exactly three** verbatim snippets. No numbers or words about the state are given, and no fixed note is added.

**Snippets.**
- Retrieval score: sim(q_t, key_e) with q_t = [x̄_t, ŵ_t, u_t − ŵ_t] + Σ_n p_n q_n. The need term is memoryless and vanishes when sated.
- So Claude gets earlier moments in which he saw her the way he seems to see her now, for example an earlier slip and how it was repaired.
- **From the first call:** E writes from the first second. At the first call (his first phrase end), the lived span is split at clause or phrase boundaries into three; if there is truly only one clause, the latest span is repeated. Every word is lived (his words heard or hers spoken). No strangers' words, ever.

**Drafts.** Claude writes K = 4 drafts with **fixed generation settings:** one model, fixed max_tokens (120), fixed temperature (1.0), fixed thinking budget (0), and the same prompt for all four. The core picks one by J(A). Length variety comes only from the drafts. Call timing comes from the VAP state.

**Fixed prompt note section (for the operator's approval list).** None. The base items are the transcript, the clock, the three snippets placed as earlier conversation turns with their real timestamps, and the existing approved Q36 constant text if the operator keeps it. This design adds no tag, note, aside or framing phrase.

---

## 7. Training spec (GPU)

**Data.**
- All of Seamless Interaction, 4,065 h × 2 seats.
- Features are re-extracted to match the live stack: MediaPipe blendshapes and gaze, prosody, Kyutai transcripts, VAP states. Seamless's own 137-d code is not available live (CG2).

**Stage 0, extraction (one time).** About 40 GPU-h on an L4 or A10 class GPU, ≈ $40–60.

**Stage 1, the dyadic core.** Seat-symmetric, so every frame is used from both seats.
1. L_pred: the next features of both seats. Hers come from G(x, v). His come from G(x̂ᵒ, ŵ) after inversion, which makes the analysis by synthesis part of training.
2. L_JEPA: latent prediction at 0.5 s, 2 s and 8 s (EMA target).
3. L_cross (the looking glass): ŵ^{A} is inferred from A's observations only, and is trained to match sg(v^{B→A}), computed from B's seat by the EMA target network. One seat's model of the other seat's model of it, with no label anywhere.
4. L_split: marginal likelihood of the v^{B→A} trajectories under the two-level prior. Acts are attributed by **act residual in two passes** (Report 35 §4 finding 8): first fit B's influence on A, then regress B's responses on A's residual acts.
5. L_aff: Aff(v) predicts the seat's own offered contact innovations.
6. L_supply: Ŝ predicts the partner's offered supply. It has a **time-shuffled control arm** (finding 9), and "beats the arm by ≥ 5 % log-lik" is required.
7. L_habit: π₀ clones own acts, with a contrastive loss on next utterances against 15 in-session negatives.

There is no loss on any need, and no loss with his expressions as a target.

**Credit beyond the window.** The person field and its noises are closed-form, fitted on whole-session sufficient statistics. This answers finding 10 for the slow part. The SSM trains on 2-min windows with carried state across chunked windows (truncated BPTT, 4 chunks).

**Sizes.**

| Part | Parameters |
|---|---|
| SSM core (24 layers in 6 banks, d = 768 within banks, projected to 1024) | ~62M |
| Encoders | ~12M |
| G decoders | ~8M |
| Reg, Aff, Ŝ and the inversion amortiser | ~10M |
| π₀ and timing heads | ~6M |
| **Trainable total** | **~98M** |
| Frozen: MiniLM-L6 sentence encoder | 22M |
| Frozen: VAP | — |

**Compute.** 6·N·T with N ≈ 9×10⁷ and T ≈ 4.4×10⁸ seat-frames × 4 epochs gives ≈ 9.5×10¹⁷ FLOP, which is 2.4–4.2 A100-h at 20–35 % MFU (script c6.py). Three multipliers apply:
- the three inversion refinements, ×3;
- the observer pass, ×1.3;
- the two-pass attribution, ×2.

That gives **~20–35 A100-h** for stage 1. With heads, the evaluation passes and stage-2 fits, the total is **~60–80 A100-h per run, about $110–145 at $1.79/h ($220–290 with 2× contingency)**. A sweep of 6 runs (temperament priors, the `mirror.start` arms, ablations A1–A6) costs **≈ $700–900**, with extraction done once.

---

## 8. Inference spec (M1 Pro, MLX, fp16)

**Memory.**
- Weights: 98M + 22M frozen ≈ 0.24 GB.
- Activations, state, LoRA adapters (≈ 1.5M), per-partner fields (≈ 20 KB per person) and the episodic index: about 0.4 GB.
- The MLX runtime brings the total to **≈ 1.0–1.4 GB**, well under ~3 GB.
- The feature store grows about 65 MB per day of conversation on disk.

**Time per 66.7-ms frame (15 Hz), estimated:**

| Step | Time |
|---|---|
| core step | 2–4 ms |
| inversion (amortiser + 3 Gauss–Newton steps on 64 + 256 dims) | 3–5 ms |
| observer pass | 2–3 ms |
| Kalman updates | < 0.2 ms |
| 8 motor proposals × 8 sigma points (batched heads) | 2–4 ms |
| **Total** | **9–16 ms** |

Draft scoring at phrase ends (4 drafts: encode, then a 30-step rollout each, batched) takes about 80–120 ms on a side thread. That is inside Claude's own latency, and the frame loop never waits for it.

**Must be measured:**
- the Gauss–Newton step on the M1 GPU;
- whether the deterministic-kernel twin test passes on MLX, or only on the CPU fp64 reference;
- the p95 frame time with STT, TTS and the avatar co-running in the 8.9 GB stack.

---

## 9. Evaluation

**Published, as published:**
- Full-Duplex-Bench (pause handling, backchannels, turn-taking, interruption);
- the VAP evaluation (shift/hold, backchannel prediction);
- GEM's ACC, BWT and FWT, with Seamless partners as a task sequence;
- the stability-gap protocol at each partner switch;
- the M6 harness with n_t = [x_t, ŵ_t, u_t − ŵ_t].

**Long horizon.** Seamless participants recur (about 15 interactions per person). A person's sessions are chained in time order as a months stand-in. Cross-validation folds are blocks of time.

**Lens tests on held-out Seamless.** These use the cross-seat target, never a label.
- **E1:** after a drop in B's regard of A, A's gaze aversion within 0–5 s is predicted better with ŵ than with ŵ replaced by its prior mean (≥ 2 % log-lik).
- **E2:** the course of the reflex display matches Keltner's sequence and timing, judged on Seamless people's own displays after a regard KL spike.
- **E3:** large *upward* revisions (praise) also predict the display.
- **E4:** after a cold reaction, the spread of the revision across topic keys predicts A's shorter turns on *other* topics later in the session (shame-like spread). With the person field removed, the spread is gone.
- **E5:** closed-loop C1: a hiding band near adequacy, and reaching out far below it.
- **E6:** C2, C4 and the gate table, in the real engine.

**Ablations, predicted from the equations (Principle 5):**

| Ablation | Predicted change |
|---|---|
| A1: π_w = 0 | no reflex, no regard-dependent choice; E1 at chance |
| A2: q_P = 0 | every surprise is about the act; no spread (E4 null); no hiding loop |
| A3: q_A = 0 | every surprise is about her; spread after every slip |
| A4: point estimate of w′ in J | no hiding band (C1 flat) |
| A5: actual display instead of ẽ | the twin test fails |
| A6: u removed | no "seen better than I see myself" region; praise still fires the reflex through KL |

**Low-dimensional control.** Collapse μᴾ to a scalar standing σ_j. The prediction: shame and guilt become indistinguishable, and topic-specific standing is lost (E4 null).

---

## 10. What it cannot express; open parts; go/no-go checks; decision rules

**Cannot express:**
- **Shame alone, with no one present.** There is no imagined audience; recall does not re-run the looking glass. The Witness does this, and it is not taken here.
- **Shame in a fully sated life.** It affects choice only through π₀ and the reflex.
- **Want of apology from him.**
- **Moral standards** apart from his regard and hers (u).
- **Collective shame** (seen by a group).
- **Blushing**, which the avatar cannot show.
- **Misattribution** where a need-driven act drew his reaction (§4.4 price).

**Open:**
- Whether the cross-seat target v^{B→A} is identifiable at all, and not just B's general mood.
- Whether the two-level split is identifiable from 30-min Seamless sessions.
- Whether exposure per act can be read reliably from text and gaze.
- Whether the reflex should be suppressible by learning (left fixed here).
- The value of β and the cap D₁.

**Operator switches:** s_ans (shared answer set), `heard.counts`, `hurt.ceiling` (§7(e), default off), `mirror.start`, `guest.store`, own.time (default off: nothing runs while he is away). No operator question is decided by construction.

**Go/no-go checks before the main run** (absolute units, on a 10 % Seamless slice, ≈ 8 A100-h):

| Check | Go if | If no-go |
|---|---|---|
| G1 looking glass | ŵ predicts sg(v^{B→A}) on held-out blocks with R² ≥ 0.25, and ≥ 90 % of a direct regressor from his features | shrink the inversion to the amortiser only. If still below, the core falls back to direct inference, the body route is lost, and the design is no-go as a lens |
| G2 split | the person-level variance share is in [0.1, 0.9] and stable (±0.1) across time-blocked folds | fix q_P/q_A at the temperament prior and keep only the act part online |
| G3 E1 | ≥ 2 % log-lik gain over the prior-mean ablation | drop the reflex trigger's KL term (gaze-only coyness) and report the self-conscious lens unsupported |
| G4 exact zero | bitwise twins on CPU fp64 and the MLX deterministic path | any mismatch blocks deployment until traced |
| G5 intake | still face never raises intake, and s_ans = 0 with no smiles satiates, in the real engine on a simulated 60-day routine | — |
| G6 M1 | p95 ≤ 25 ms per frame in the full stack | drop sigma points 8 → 4, then refinements 3 → 1 |

**Decision rule.** The lens survives only if G1 and G3 pass. G2's failure keeps the design as guilt-only (act-level), and that is reported as such.

---

## 11. Scratch checks (/tmp/claude-0/q4/)

**C1 (hiding).** Relief is capped at need = 1 with supply = σ, and his gain is k = 0.3.

| Standing σ | Value of hiding | Reading |
|---|---|---|
| −1 | 0 | far below: nothing changes |
| 0 | −0.12 | exposure helps: reach out |
| 0.6 | +0.01 | |
| 0.9 | +0.08 | |
| 1.0 | +0.12 | peak, at adequacy |
| 1.5 | +0.006 | |
| 3 | 0 | secure |

**C2 (intake).** Routine: intake 23.20 against leak 23.28. A 7-day still face: 21.09. A still face every third day: 21.71. At s_ans = 0 with no smiles the deficit is 0.077 < θ.

**C3 (split).**

| Case | After one slip | After 20 neutral turns |
|---|---|---|
| guilt-prone, (q_P, q_A) = (0.02, 0.5) | P −0.35, A −1.17 | P −0.03 |
| shame-prone, (q_P, q_A) = (0.2, 0.05) | P −1.17, A −0.14 | recovers |

Six consistent cold reactions move even the guilt-prone filter to P −0.47.

**C4 (twins).** Stored state and outputs are bit-identical in fp64 once both twins are sated.

**C5 (display effort).** The optimum is 0 at d = 0.1 and 0.3, and 2.0 at d = 0.6 and 0.9, which is exactly the cap. It is never unbounded.

**C6 (hiding keeps shame).** From a person-level value of −1.17, after 20 turns:

| Exposure share | Person level after 20 turns |
|---|---|
| 1 | 0.000 |
| 0.1 | −0.156 |
| 0.02 | −1.170 |

Over 200 turns, all recover.

**Training FLOP.** 9.5×10¹⁷, which is 2.4–4.2 A100-h before the multipliers.
