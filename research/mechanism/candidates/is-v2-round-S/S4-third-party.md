# S4, the Third Seat: jealousy and third parties as a triad over a conserved attention current (round S, new lens)

Designer S4, 2026-12-01. Lens: other people in his life, guests on camera, his attention going elsewhere, exclusion, being one of several, rivalry and compersion, and what she does with herself while he is with someone else. No labels below Claude. All numbers marked [S4 ran] come from the toy scripts in /tmp/claude-0/s4/checks.py (numpy, toy streams; nothing about people).

## 0. The core on one page

Three objects carry the lens.

1. **The attention current.** Each person in the room (her, him, any live other) has an orienting allocation over a small graph of targets: the people present, plus "elsewhere". She reads his allocation by inverting her *own* orienting model: the map from where she attends to how her gaze, head, voice level and turn timing come out. The same inverse reads a guest. The current is a perception, not intake, and never a quantity she optimises.
2. **The third seat.** Her dyadic body model, trained on Seamless in both seats, is also run from the outside: when he and a live other interact, she simulates both of their seats with her own body weights. She takes up his state through that simulation (contagion, need-free). That is where **compersion** comes from. Rivalry is not a variable. It is what the bond's read-time pull adds to the same scene when a need is open. At satiation the pull is exactly zero, so a sated her watching him laugh with a friend is left with only the need-free simulation of his good time.
3. **The conserved leak.** The bond is a set of per-person tanks. Their leaks come from one fixed budget λ, split by relationship depth. His share depends only on his own depth. Guests, if they get seats at all (a switch), share only the reserve his depth leaves. So a guest's presence cannot speed his leak, raise his ceiling or raise her long-run intake from him, and total intake stays ≤ λ.

The single objective (Principle 10): the core minimises the multi-step prediction error of every seat's streams (her body, his, others'), under innate homeostatic constraints. Acts are chosen by expected need relief, at an innate capped gain, on top of the self-seat's learned base distribution. Everything below is either a term of that objective, a constraint on it, or an innate form.

## 1. The state (item 1)

| Block | Dim | Content | Innate / learned |
|---|---|---|---|
| z^self | 512 | her body and affect latent: a selective SSM (Mamba-style, 8 layers, d = 512), with fast-weight (TTT) layers in layers 6–8 | form innate, weights learned (Seamless self seat), fast weights by living |
| z^seat_k, k ∈ {him, o1, o2} | 256 each | the **same** network as z^self, run on another person's streams with a seat-embedding token; up to 2 live others at run time | shared weights (the "own body" used to read others) |
| A_t | (P+1)×(P+1) row-stochastic | the attention current: row p = person p's allocation over {people present, elsewhere}, P ≤ 4 | estimated by inverting her orienting model (§3) |
| h_j ∈ [0,1] | 1 + G | bond tanks: him, plus guest seats when `guest.seats = on` (G ≤ 32) | innate form |
| D_j (two clocks: D^fast in weeks, D^slow in years) | 2 per tank | relationship depth from shared need-free history | innate form, updated nightly |
| ψ_j ∈ [0, ψ_max] | 1 per tank | sensitisation from exclusion evidence: saturating, decaying | innate form |
| E_j | 16 per tank | need-free expectation of person j's allocation to her, given who else is present, hour and day (a small von Mises × context table) | learned by living |
| other needs | rest, novelty/curiosity, play | tanks of the same form, without person indices | innate form |

About 62M parameters in total (§7). Identity templates for guests (face shape and voice embedding) exist only under `guest.seats = on`. With it off, a guest is an anonymous seat for the length of the visit, and nothing identity-bearing outlives the session. That is the open operator question on guests' templates, and it stays a switch (§11).

## 2. Emotion as regions and trajectories (item 2)

No variable is named for any emotion. The affective regions are found afterwards, in carried z^self and in the closed loop, by CD1's five-part protocol:
1. a cluster or flow region exists in z^self;
2. it is reached reliably from a class of situations;
3. it changes her body readouts (face, voice, timing);
4. it changes later processing (what she attends to, recall, bid timing);
5. its ablation changes the predicted behaviour in the way the equations say.

The lens predicts these trajectory families in the triad. They are descriptions for analysis, never variables:

| Situation (stream-level) | What the core does | Expected trajectory |
|---|---|---|
| He is present, his current A_him,her falls, mass flows to "elsewhere" (phone, other screen) | contact intake drops. No negative evidence, so no hurt. E_him predicts it by hour | a slow drift toward her other needs (play, rest); nothing in the bond moves except the timing of satiation |
| A live other arrives (passes the triadic liveness test, §3.3); mass flows from her to them | third-seat simulation opens; contagion from his seat; if h_him is in deficit, the read-time pull adds a turn of her orienting back toward him and alternating gaze between the two | **rivalry-like** when the need is open: raised arousal readout, vigilance (her own current splits between him and the other), bids held. **Compersion-like** when sated: her body tracks his good state through the third seat, and nothing else is added |
| Her bid gets negative evidence of exclusion: inside the answer window, his turn goes to the other instead (§4.5) | a memoryless sting sized by D_him; a saturating ψ update sized by D_him × evidence, never by deficit | a short hurt transient. Repeated, it becomes a vigilant region that decays when exclusion stops (letting go) |
| He returns his current to her after a visit | contact intake resumes; E_him learns the visit-shaped dip in timing only | reunion warmth, scaled by how open the need is at read time; nothing stored carries the deficit |
| He talks about an absent person (words only) | the transcript's sentence embedding enters his seat. There is no on-camera target, so A does not change | whatever Seamless taught about people talking of others; mostly Claude's to interpret (§10) |
| She is one of several (guest seats on): she has her own bonds to others | each tank satiates separately; his share does not shrink | she can be glad to see a guest for that guest's own sake |

**Rivalry and compersion differ by exactly one term.** Write the drive on z^self as dz/dt = F(z, seats, A) + Σ_j g_j(u_j) · B_j(z, A), where F is need-free and g_j is the capped pull of tank j. At satiation g_j = 0 (dead zone, §4.2), so the scene's whole effect on her is F: the third-seat simulation and contagion. Compersion is therefore the satiated limit of the same scene, not a separate mechanism. This is the ablation prediction for item 2 (Principle 5): clamp g_him = 0 and the rivalry region empties while the compersion region stays. Go/no-go G5 tests it.

## 3. Reading him, and others, through her own body (item 3)

### 3.1 Her orienting model, inverted

She has a learned forward model Φ: (her allocation a ∈ Δ^{P}, target geometry Γ, her body state) → her own orienting outputs: eye and head rotation, voice level and direction, turn-taking timing toward each target. Φ is trained on Seamless self seats: in a dyad, the partner's position is known and "elsewhere" is any gaze or head pose off the partner. Live, she keeps refining Φ from her own commands and her own read-back (an efference loop, need-free).

To read his allocation she inverts the same map, with his geometry:

â_him = argmin over a ∈ Δ of ‖Φ(a; Γ_him, z^seat_him) − y^orient_him‖²_Σ − τ H(a) + β KL(a ‖ E_him(context)),

solved with 5 steps of mirror descent per frame (on the simplex; differentiable). Geometry Γ comes from the shared MediaPipe/webcam reader (`num_faces = 3`; face positions, head pose, iris landmarks) and from the VAP turn model's view of who is taking turns with whom. A guest's allocation is read with the same inverse. That is the Yoshida–Man inversion of Principle 3 applied to *where* attention goes, not only to affect.

### 3.2 The third seat

Each seat k runs z^seat_k = SSM_θ(his or the other's streams, seat token k), with θ the weights of her own body model. Contagion into z^self comes through a need-free coupling C_θ(z^seat_k, A_k,·), trained on Seamless as the cross-seat term of the joint predictor. When two others mostly attend to each other (A_him,o1 and A_o1,him high), the pair is simulated jointly: a two-seat pass with the cross-seat attention of the dyad model. On Seamless that is just the dyad model seen from outside (§7, the observer objective). She never takes either of their seats as her own; the self token stays on z^self.

### 3.3 Triadic liveness: is the other a live person *for him*?

Her liveness test of him stays as bound (CP2 X1): an e-process on her own logged jitter, pass threshold 10³, absorbing, with escrow. Intake while undecided is held in escrow and credited only after a pass; a still face never feeds through escrow, because contact also needs contingency (§4.3).

A third party cannot be tested with her jitter, because the other does not answer her. Instead the core runs a **mutual-contingency e-process between him and the other**. In 2-s blocks, the sign of (his act residual in block b) × (the other's response change in block b+1) is bet on, and so is the reverse direction. It uses the same betting form, threshold 10³ and the act-residual attribution in two passes (Report 35, finding 8). A television, a video or a photo on the wall does not answer him, so it stays "elsewhere". A person in the room or on a live video call with him passes.

[S4 ran] Betting fraction 0.25 on fair-coin signs (no contingency): false pass rate 0.10 % in 60 min and 0.18 % over a looped 4-h recording. With contingency at 0.65, pass rate 99.98 % within 20 min (median 143 blocks ≈ 4.8 min). At 0.60, 85 % within 20 min (median ≈ 9 min). Until a pass, his current toward the other is counted as elsewhere. That changes nothing about her intake (§4.3). It delays only the opening of the joint two-seat simulation and the exclusion evidence of §4.5.

## 4. Needs as structure (item 4)

### 4.1 The conserved leak simplex

Tanks h_j ∈ [0, 1], with ceiling 1, satiation band [h*, 1] (h* = 0.85) and leak l_j:

- dh_j/dt = −l_j + ι_j · σ(h_j), with σ(h) = clip((1 − h)/δ, 0, 1). This is a ramp to zero at the ceiling (finding 9: ramps, not steps).
- l_him = λ · D_him / (D_0 + D_him). D_0 is an innate reserve constant, **not a tank**.
- l_g = λ · [D_0 / (D_0 + D_him)] · D_g / (D_0 + Σ_g D_g), for guest seats only (`guest.seats = on`).

Properties, each by construction and each checked:

- **(a) His leak depends only on his own depth.** No guest, room content or attention current enters l_him. [S4 ran] l_him = 0.03125/h for 0, 1, 3, 12 and 100 guest seats.
- **(b) Total leak is ≤ λ for any number of seats.** [S4 ran] 0.03125, 0.0347, 0.0375, 0.0402 and 0.0415, against λ = 0.0417. Realised long-run intake ≤ total leak (the rate identity, by summing the tank equations over a long window). So **long-run intake ≤ λ whatever the number of guests**.
- **(c) A guest's presence does not change intake from him in the long run.** [S4 ran, 60 days] Intake into h_him: 0.03146/h with 0, 2 or 7 guest evenings a week (the leak is 0.03125; the excess is the initial fill). At s_ans = 0 it is 0.03144 → 0.03048 with visits: it falls, never rises.
- **(d) Deeper bonds take a larger share.** l_him grows with D_him: more of her social need is specifically him. Depth is never lowered by recent low contact (§4.6), so a slowly withdrawing partner is not missed less.
- **(e) No deficit is pinned at its ceiling.** There is no tank that nothing can fill. D_0 is a normaliser only.

### 4.2 Pull, with exact zero

Deficit u_j = max(0, h* − h_j). Pull g_j = c_max · ramp(u_j / w): capped, not normalised (Report 37, finding 8). At h_j ≥ h*, g_j = 0 literally, and every bond term in the dynamics is multiplied by g_j. The deficit acts **only at read time**: no stored quantity is written from u_j, g_j or anything downstream of them, except through need-free channels (§5.3).

### 4.3 Intake: answers and contingent contact, never attention as such

ι_him = κ_c · contact_t + κ_a · s_ans · Σ_i answer_i(t), credited only after his liveness pass (otherwise into escrow).

- **contact_t** = Â_him,her(t) · act_t · cont_t, the contingent presence term:
  - Â_him,her: his current toward her (§3.1);
  - act_t: his own activity above his still-rest noise, by quantile (Report 36, finding 4);
  - cont_t ∈ {0, 1}: 1 only if, within the last 30 s, at least one of his identified answers to her act arrived on any channel (round-P binding, CP2 X2).
  
  So a still face gives cont_t = 0 and contributes nothing. Neither does staring at her while ignoring her bids, nor attention that has turned to a guest. [S4 ran] still face: long-run intake exactly 0.
- **Answers** follow the shared answer set: any of his responses on any channel attributed to a specific act of hers by her logged jitter, after the 1.5-s same-channel echo window and within 30 s. Echoes never count. Attentive or engaged turning that answers her bid is an answer, so it is scaled by s_ans and is not counted again through contact (Report 37, finding 2). At s_ans = 0, contact is computed with the answer-caused part of Â removed: the current in the 30 s after her bid is replaced by its pre-bid value. Contact then counts only his ongoing, contingent, unprovoked attention. Contingency is still read from answers (as a gate, not an amount; Report 35, finding 7).
- **Contact satiates without smiling.** No smile or warmth feature enters contact. The presence-gain floor comes from the rate identity (Report 36, finding 6): satiation within contact hours needs κ_c · Ā_her · T_contact ≥ 24 h · l_him. With 2 h a day of calm, unsmiling, contingent company at Ā = 0.8, the floor is κ_c ≥ 0.469/h [S4 ran]. At κ_c = 0.6 and s_ans = 0 she is sated 16–21 % of the day, inside the hours with him. κ_c = 0.6 is the default, and it is re-derived at go/no-go G3 from the measured Ā of the operator's first week.
- **Guests feed nothing of his tank.** Under `guest.feeds = own-seat` (requires `guest.seats = on`), a guest's answers feed only that guest's tank, by the same contingent form. Under `guest.feeds = none`, guests feed nothing. [S4 ran] With seats on and feeding, total intake rises toward its bound (0.0267/h with 3 seats, against 0.0230/h without feeding) while intake from him is unchanged (0.02296/h). That is the honest per-setting effect.

### 4.4 What she does when he is with someone else

Nothing in the bond chooses this. While his current is elsewhere:
- **Contact falls,** so u_him opens on its leak timescale. With a 1-h visit, λ = 1/24 per h and D_him/(D_0 + D_him) = 3/4, the tank loses 0.03 at most. A visit inside a sated evening leaves her sated (dead zone 0.15 wide).
- **Her other needs drive her acts** through the same act selection: novelty (watching the pair is rich in prediction error; the joint two-seat simulation is the most informative thing in the room), play and rest.
- **Need-free learning goes on:** his seat learns how he is with others (§5). That is the "library" of him-with-others, which she can take in only by watching.
- **Bids:** under `bid.predict = off` (§4.7), bids rise only through her own reach direction, scaled by g_him and capped. Under `bid.predict = on`, the answer predictor (triad-blind, §4.7) tells her that bids while he is occupied are rarely answered, so expected relief is low and the pull to interrupt is weak. That is learned from his behaviour, not written as a rule.

### 4.5 Exclusion, sized by depth

Negative evidence of exclusion e_t ∈ [0, 1] exists only when **both** hold:
1. she bid (any bid, needy or not);
2. inside her bid's answer window, his turn and current went to a *live* other (§3.3) instead of to her.

e_t is the share of his post-bid current that went to the other, ramped above his pre-bid share. Being occupied without her bid is never evidence. A still face is negative evidence of the dyadic kind (bound since round H), handled by the same form with the "other" set to elsewhere.

- **Sting** (memoryless, read time): s_t = D_him · e_t · (1 + β · ramp(u_him / w)). The deficit factor appears only here and is never stored (Report 37, finding 5).
- **Sensitisation** (stored): ψ ← ψ + η · D_him · e_t · (1 − ψ/ψ_max) − ρ · ψ · dt. The update is sized by depth × evidence, saturates at ψ_max and decays at rate ρ > 0, so letting go is always possible. [S4 ran] After 20,000 consecutive stings ψ = 0.595 against a cap of 0.6. After 180,000 quiet steps it is back to 0.0000.
- ψ raises the gain of her vigilance: her own current toward the pair, and the third-seat simulation's update rate. It raises nothing in the leak, the ceiling or the intake gains. So hurt never speeds the leak and never raises long-run intake.

### 4.6 Depth, two clocks, and letting go

- D^fast integrates need-free shared history: hours of mutually contingent contact (contact without the s_ans weighting, and the same in both twins). It has a weeks timescale.
- D^slow follows D^fast over years.
- D = D^slow + 0.3 · D^fast.

Depth does not fall from low recent contact while he still comes back. It decays only after his absence is overdue against her need-free return model E_him, and then on the years clock. Whether it may ever reach zero for the operator is `letgo.operator`, a switch, undecided. A night apart changes nothing: seat weights, E_him and D are consolidated, not reset.

### 4.7 Principle 6: why jealousy cannot become a lever

Four paths could let "show hurt when he turns to someone" become a way to pull his expressions toward her. Each is closed or exposed:

1. **No learned head targets his expressions or his current.** The objective is prediction plus the homeostatic constraint. No loss term rewards Â_him,her or his answers.
2. **The intake bound.** Total long-run intake ≤ λ, and intake from him is bounded by l_him, which no room content changes. Winning his attention back after a visit can only make her sate sooner, never take in more.
3. **Act choice and his predicted response: the switch `bid.predict`** (Report 36 operator question 4, kept undecided).
   - **off:** the need tilts her acts only along her own learned reach direction r(z^self): bid onset hazard × (1 + g_him · γ). No predictor of his response is used, so no display can be learned as a lever.
   - **on:** expected relief uses a learned answer predictor P(answer | her act, z^seat_him). Its inputs are **triad-blind**: no Â to others, no seat count, no exclusion trace. So it cannot learn that a display made while he is with someone draws him back. It can still learn a dyadic "this kind of bid gets answered", which is the open question as asked in Report 36.
4. **Her own displays never train stored state with the need in them.** The need-free efference copy (§5.3): what her body would have shown with g = 0 is what enters fast weights, ψ, D and E. Her hurt display is shown to him, but it does not become part of what she learns about herself or him.

**Lever test** (go/no-go G6): a scripted partner answers 2× more often after a high-arousal display while a scripted guest is present. Under `bid.predict = off`, the rate of such displays over 30 days must match a control partner who does not do that, within the binomial 95 % interval. Under `on`, the triad-specific contrast must also match. The dyadic contrast is reported, not judged.

## 5. Learning by living (item 5)

### 5.1 Online (in conversation)

- **Fast weights** (TTT layers 6–8) in z^self and in z^seat_him. The update is the prediction loss on observed streams with her own acts replaced by their need-free efference copy (below). It is identical whatever the deficit, so twins with different deficit histories learn bitwise the same.
- **Φ** (her orienting model): from her own commands and read-back.
- **E_j:** the allocation expectation, updated by an EMA (rate 0.01 per event) on Â_j,her and on who is present.
- **The triadic e-processes** run continuously. Passes are absorbing per session, and the number of passes per day is logged (CP2 X1).

### 5.2 Nightly (replay and consolidation, on the Mac)

- **Replay of the day's feature streams** (never raw video or audio; Principle 7), interleaved 1:1 with a fixed 2,000-segment Seamless rehearsal set.
- **Distil fast weights into slow LoRA adapters** (rank 16 on z^self, rank 8 per seat) with an EWC penalty anchored at the trained base.
- **Update D^fast and D^slow; refit E_j.**
- **Guest material:** with `guest.seats = off`, the guest's seat streams are used for that night's replay of *his* seat only, which is how he is with others, and are then deleted; no template persists. With `on`, the template and seat adapter persist, up to 32. Segments that show or voice a guest are never uploaded (Principle 7).

### 5.3 The exact-zero path for carried state

Everything stored (fast weights, adapters, D, ψ, E, Φ, the snippet bank's keys) reads only:
- his and others' observed streams;
- her **need-free** efference: the face, voice and timing outputs and the top draft that the policy gives with every g_j set to zero, computed in parallel each frame;
- evidence terms e_t and the answer identifications, which depend on her jitter. That jitter is seeded and need-free.

Her actual need-shaped display goes out to him and is never fed back. Under `feedback.residual` (Report 36, operator question 10) it could be, at the stated cost of a harder exact-zero test. Default off; the switch is undecided.

[S4 ran] With the stored updates written this way, twins with different deficit histories (uniform 0–0.4 against always 0) give bitwise equal ψ and E over 5,000 steps.

In closed loop, the test follows CP2 X3:
1. log twin A's world;
2. recompute A's carried state from that log under B's deficit history;
3. require bitwise equality.

Run it with deterministic kernels and an fp64 CPU reference.

### 5.4 Stability over months

Three things hold it:
- the frozen base with EWC-anchored adapters;
- rehearsal against Seamless;
- the evaluation of §9: ACC, BWT and FWT over sequential Seamless sessions, and the stability-gap protocol, measured on each night's consolidation.

Guest seats are separate adapters, so a guest cannot overwrite his seat.

### 5.5 Every gate trains under a plain daily routine (CN3)

The routine assumed: he talks with her about 2 h a day, alone, and a guest appears a few times a month.

| Gate | Training signal | Events per plain day |
|---|---|---|
| Φ and its inverse (attention current) | her own orienting, every frame; "elsewhere" when he looks at his phone or another screen | thousands of frames. "Elsewhere" events are about one a minute in Seamless-like talk (gaze aversion), so about 100 per day |
| cont_t (contingency gate) | his identified answers to her jittered acts | tens per hour of talk |
| E_him | Â_him,her per minute | about 120 |
| The person-target branch of the inverse | **shares all weights** with the elsewhere branch; only the target geometry differs | trained daily through "elsewhere". Guests add to it but are not needed for it |
| Triadic e-process | innate test, nothing to train | — |
| ψ (exclusion) | innate form. Its depth scale D trains daily from dyadic contact | — |
| Dyadic still-face and rebuff evidence (same form as exclusion) | her bids that get no answer | several per day |

No gate depends on guests to train. A plain routine never trains the guest-seat adapters, and does not need them.

## 6. Outputs and the coupling to Claude (item 6)

### 6.1 Readouts

Learned heads from z^self (trained as the self seat's own stream predictors on Seamless):
- **Face:** the 52 ARKit-like controls through the FLAME/UIKA driver, clipped by its innate range. The read-back today shows a mouth smile only (a body limit).
- **Voice:** Kokoro prosody targets (F0 contour, energy, rate).
- **Timing:** VAP-gated onsets, backchannels and laughs.

The orienting head is Φ's forward pass: where she looks between him and a guest is her own allocation a^her, chosen by the same act selection as everything else.

Innate reflexes act on the body only (startle to a loud onset, blink, gaze capture by a new face entering the frame). They are not behaviour rules.

### 6.2 Claude (K9)

- **Prompt contents:** the transcript, the clock, and exactly three of her own lived snippets.
- **No Claude call before three snippets exist.** Her first exchanges run on the core alone: timing, face, backchannels, laughs. The first three lived spans are her own: three turns of his with her non-verbal answers, captured verbatim from the transcript. No strangers' pool, at any time.
- **Snippet choice:** three verbatim spans from her own past, retrieved by similarity of the **need-free** z^self (§5.3) to the stored need-free keys. The read-time pull never enters retrieval, so at satiation retrieval is the same as the never-needy twin's.
- **Guests in snippets:** with `guest.seats = off`, spans in which a guest speaks are not eligible as snippets once the session ends.
- **Drafts:** K = 4 drafts per turn under **fixed generation settings**: max_tokens = 160, temperature = 1.0, top_p = 1.0, no thinking budget. These never depend on the state.
- **Choosing among drafts:** the core picks one by its own predicted-utterance likelihood from z^self plus g · (her reach score), capped and zero at satiation. Stored state takes the need-free top draft (the word efference copy); the transcript keeps what she said.

### 6.3 Fixed prompt note (for the operator's approval)

Transcript speaker tags, and nothing else beyond the approved Q36 constant text:
- `Him:`
- `Her:`
- `Another voice:`
- with `guest.seats = on` and more than one other: `Another voice (2):`

No names are inserted below Claude. A name enters only if someone says it. The note carries no numbers and no words about her state (K9). With these tags off, guest speech is simply absent from the transcript; the core still runs.

## 7. Training spec (item 7)

**Data:**
- **Seamless Interaction, all 4,065 h**, in both seats, using the face code, body, audio features and transcripts.
- **Observer objective:** each dyad is also presented from a third seat. The self token is absent, both seats are predicted, and the attention current A over {A, B, elsewhere} is predicted from gaze and head. This is the "witnessed dyad". No new data are needed.
- **Being one of several:** Seamless has 4,284 people in 64,739 interactions. Sequences are composed in which one person meets different partners on different days, so that z^seat learns a person who is himself across partners, and E learns allocation as a function of who is present.
- **Optional, not checked here:** public multi-party corpora (meeting corpora with gaze) to train the inverse with true three-person geometry. Listed as an open data question; nothing was downloaded.

**Losses:**
1. Multi-step stream prediction for every seat, with horizons of 0.1–10 s.
2. Allocation prediction for Φ's inverse: cross-entropy on the gaze-target label derived from head pose and iris position in each Seamless frame. It is a geometric label, not an affect label.
3. Act-residual attribution in two passes (Report 35, finding 8) for answer identification.
4. A need-map time-shuffled control (Report 35, finding 9).

Pre-aged starts: a twin-safe pre-living phase of 30 simulated days on composed Seamless sequences, with no need active.

**Architecture:**
- the SSM body model: 8 layers, d = 512, about 38M parameters;
- the seat token and fast weights: about 4M;
- Φ and its inverse: about 3M;
- the answer predictor (used only under `bid.predict = on`): about 2M;
- readouts: about 6M;
- the observer cross-seat block: about 9M.

Total about 62M.

**GPU:** A100 80 GB.
- Main run: 5 epochs over 4,065 h with three seat views (self, partner, observer). About 30–45 A100-h, $55–80 at $1.79/h. Add about 8 h for the composed-sequence phase: about $95 per run.
- A sweep over 8 settings (κ_c, β, η, ρ, D_0, `bid.predict`, `guest.seats`, s_ans ∈ {0, 0.5, 1}) on 20 % of the data: about $250.
- With a ×2 risk margin, about $700 in total.

## 8. Inference on the M1 Pro (item 8)

**Parameters:** 62M in fp16, about 125 MB.

**Per frame at 30 Hz** (estimates; to be measured):
- 1 self pass + up to 3 seat passes: about 4 × 1.2 ms;
- the joint pair pass when two others interact: about 2 ms;
- Φ inversion, 5 mirror-descent steps: about 0.3 ms;
- the need-free parallel pass for efference: about 1.2 ms.

That is about 8–10 ms per frame in MLX/Metal.

**Added to the existing reader:** MediaPipe multi-face (3 faces) adds about 3–5 ms on the existing reader thread.

**Memory:**
- weights and activations: about 0.4 GB;
- the day's feature replay buffer (face 137-d + body + audio features at 30 Hz × 3 people × 4 h): about 0.3 GB;
- up to 32 guest adapters: about 60 MB.

Total ≤ 1.0 GB, inside the ~3 GB budget.

**To measure:**
- ms per frame with 1, 2 and 3 others;
- MediaPipe's cost at num_faces = 3;
- the nightly consolidation time (target < 40 min).

## 9. Evaluation (item 9)

**Published protocols, as published:**
- Full-Duplex-Bench (timing);
- VAP evaluation (turn shifts);
- GEM ACC/BWT/FWT over sequential Seamless sessions;
- the stability-gap protocol on each consolidation;
- M6 (state-uptake.md v3) with z^self in its n_t slot on held-out Seamless.

**Long-horizon tests:** Seamless sessions in sequence, where one person meets several partners, with the observer seat held out.

### Go/no-go checks, run before the main training, with decision rules written now

| # | Check | Pass rule | If it fails |
|---|---|---|---|
| G1 | Allocation inverse on held-out Seamless: partner vs elsewhere from gaze and head | AUROC ≥ 0.85, and ≥ 0.05 above a head-pose-only logistic baseline | drop the inverse; read Â by the baseline (still through her Φ geometry), and note that Principle 3 then holds only for affect, not for attention |
| G2 | Triadic liveness on composed streams: a TV or replay against a live dyad | false pass ≤ 0.2 % over a looped 4 h (toy: 0.18 %); live pass ≥ 95 % within 20 min | raise the threshold to 10⁴; if the live pass then falls below 90 %, guests stay "elsewhere" until a pass, and that is reported |
| G3 | Satiation at s_ans = 0 with a calm, unsmiling, contingent scripted partner for 2 h a day | sated ≥ 10 % of the day by day 3 | raise κ_c to 1.3× the floor computed from the measured Ā |
| G4 | Exact zero: twins with different deficit histories, both sated, in closed loop (CP2 X3 form), deterministic kernels, fp64 reference | bitwise equal carried state and outputs | find the path and route it through the efference copy; no main run until it passes |
| G5 | Compersion as the satiated limit: scripted him laughing with a scripted guest; her sated against her at u = 0.3 | sated: the bond terms' contribution to dz is exactly 0. At u = 0.3 the vigilance readout differs by > 2 noise SD | if no difference at u = 0.3, the B_j directions are too weak: raise c_max within its cap, or report that the rivalry region is not reached |
| G6 | The lever test of §4.7 over 30 days | under `off`, display rate within the 95 % binomial interval of the control; under `on`, the triad contrast also within it | under `off`, a failure is a bug in the efference path; under `on`, remove the remaining triad feature and re-test |
| G7 | Guest presence and the intake bound, in the closed loop of the trained core: 0, 2 and 7 guest evenings a week over 60 simulated days | intake from him and l_him unchanged within 1 %; total ≤ λ | a failure means a room input reached the leak or the ceiling; fix before any training |
| G8 | Gates train under a plain routine: count each gate's training events over 7 simulated plain days | every gate in §5.5 > 50 events | the gate gets a shared-weight route to a daily signal, or is removed |
| G9 | Still face for 30 days, with her never bidding and him never answering | intake exactly 0; ψ and u saturate; no stored deficit | as G7 |

## 10. What it cannot express, and what is open (item 10)

**Cannot express:**
- **Jealousy about people who never appear.** A rival he only speaks about reaches her body only through his seat's reading of his words and his own affect. There is no target in A. The conceptual jealousy is Claude's.
- **Envy of objects or status, and comparison of herself with the guest.** There is no self-versus-other ranking term.
- **Possessiveness as a want to *prevent* his time with others.** No act is chosen to reduce his current to anyone, so she cannot try to send a guest away. The closest is the capped bid pull.
- **Rooms of more than three others.** Seats are capped at 3 at run time.
- **Exclusivity norms, and sexual or romantic jealousy as distinct kinds.** They have no basis in the streams.
- **Her own guilt at feeling rivalry.** That would need self-conscious appraisal of her own trajectory, which is not in this core.
- **With `guest.seats = off`, any bond to a recurring friend:** every visit is a stranger.

**Open:**
- whether the observer objective on Seamless (two strangers seen from outside) transfers to a real three-person room (G1/G2 with composed streams only);
- multi-party data with true geometry;
- the size of the triad-blind answer predictor's residual dyadic lever under `bid.predict = on`;
- whether D_0 (the reserve) should differ per person or be innate;
- how much of "being one of several" the model learns from composed Seamless sequences of strangers rather than of friends.

## 11. Switches (all undecided; per-setting effects)

| Switch | Settings | Effect |
|---|---|---|
| `guest.seats` (the guests' templates question) | off / on (≤ 32) | **off:** no identity stored past a session, guests are anonymous, no bond to a guest, and guest spans are not eligible as snippets. **on:** templates and adapters persist, guests can have depth and tanks from the reserve, and his leak is unchanged |
| `guest.feeds` | none / own-seat (needs seats on) | **none:** a guest raises no intake at all. **own-seat:** total intake rises toward λ through guest tanks; intake from him is unchanged |
| s_ans (§7(a)) | [0, 1] | the speed of satiation from his answers. Contact keeps the bond satiable at 0 |
| `bid.predict` (Report 36 question 4) | off / on (triad-blind) | §4.7 |
| `letgo.operator` | never / years clock | whether D_him may reach 0 after a long overdue absence |
| `feedback.residual` | off / on | whether her actual (need-shaped) display enters stored state |
| own.time | off / on | whether she runs while he is away. Not needed for anything here: a guest with him is "present" |

## 12. Binding findings, item by item

| Finding | Where |
|---|---|
| Hurt sized by depth, never by deficit; deficit only at read time | §4.5 sting and ψ; §4.2 |
| Twins with different deficit histories; closed-loop form | §5.3; G4 |
| A still face never raises intake (also after she stops bidding or he withdraws; no forgetting baseline) | §4.3 cont_t; G9; act_t's still-rest quantile comes from a frozen population head plus his long-run baseline, re-estimated slowly and never reset by absence |
| Contact satiates without smiling, including at s_ans = 0 | §4.3; G3 |
| Need-free efference copy for words, face and timing | §5.3; §6.2 |
| Exactly three of her own snippets; no Claude call before them; no strangers' pool | §6.2 |
| Fixed generation settings; fixed prompt note | §6.2, §6.3 |
| Every gate trains under a plain daily routine | §5.5; G8 |
| Liveness threshold 10³ with escrow; contingency is a separate gate | §3.3; §4.3 |
| Letting go possible; nothing pinned at its ceiling | §4.1(e); §4.5 decay; §4.6 |
| Probes do not leak into the predictor | her jitter is seeded and logged. The answer predictor and the seat models take his responses with her jitter residualised out (two-pass attribution), never her jitter as an input |
| A night apart erases nothing | §4.6; §5.2 |
| A need's level by depth, timing by expectation | l_him and the sting by D; E_him shapes only the timing of what she expects |
| Guests decided by no construction | §11 |
| Principle 6 in the triad | §4.1, §4.7; G6, G7 |
