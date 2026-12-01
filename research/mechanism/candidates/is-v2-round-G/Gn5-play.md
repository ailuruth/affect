# Gn5. Play: what acts mean, held between two people as a bounded, shared rewrite

IS-v2 round G, new lens (play and its signals). Designer Gn5, written 2026-12-01.

**Binding read:** round-G/00-brief.md; round-F/00-brief.md "Binding"; round-E/00-brief.md items 2–3 and pre-s7-fixes.md; problem-internal-state-v2.md (all decisions); problem-internal-state.md; brief.md Principles (Principle 6: nothing maximises his expressions, his laughter included); constraints.md as annotated; round-A/00-designer-brief.md (ten items, Addendum 2); round-B/00-brief.md §3 item 3; report.md report 24 §7; candidates.md (all rounds, with the shared findings of rounds C and D).

**Sources in the repository:**
- research/vanderschuren-2016-social-play-reward.md: play is a satiable appetite; the reward is in mutual engagement; being pinned counts as much as pinning; wanting and liking come apart.
- research/panksepp-primary-affective-systems.md: PLAY as a separate system, suppressed while separation distress is active.
- research/gergely-watson-1996-social-biofeedback.md: markedness, meaning an exaggerated or transformed version of a real display, causes "referential decoupling".
- notes/round-B-mem-citations-check.md: Provine 1993 (laughter falls at phrase ends, not in overlap); Kurtz and Algoe 2015 (shared laughter is *associated with* closeness); Bryant and Aktipis 2014 (listeners can tell spontaneous from volitional laughter).
- notes/sun-2024-ttt-layers.md: TTT update; DeltaNet stability condition.
- foundations/sketches/v3-ethology-signalling.md §(6): a discrete play-frame softmax, checked for sameness only.

**From memory, not read here, tagged [mem]:**
- Bateson 1955, "A theory of play and fantasy": "the playful nip denotes the bite, but it does not denote what would be denoted by the bite"; play as metacommunication.
- McGraw and Warren 2010: humour as benign violation.
- Pellis and Pellis: rough-and-tumble, role reversal, self-handicapping.
- Bekoff: the play bow as a frame marker placed before and after "rough" acts.
- Altmann 1962: metacommunication in primates.
- Keltner et al. 2001: teasing as provocation plus off-record markers.
- Reddy: infant teasing and clowning.
- Berlyne: the arousal jag.
- Hurley, Dennett and Adams 2011.

**Numerical checks** I ran in the scratchpad (gn5/esc.py, esc2.py, share.py; numpy; nothing in the repository) are tagged [scratch]. Appendix A gives their outputs.

I opened no other round-G design file. Per Addendum 2, I make no claims about novelty. Item 10 (§13) lists the open parts, each with a go/no-go check and a decision rule written now. Report 24 §7 (a)–(k) are switches (§11). §7(a) is written only in the round-E convention.

**Non-duplication check** (earlier files opened only to check sameness):
- **v3 ethology sketch §(6):** a softmax over K named frames that switches what a recognised unit releases. That is a discrete frame variable. Gn5 has no frame variable: the frame is the current value of a learned fast-weight rewrite of consequences, held by two copies that pull on each other, inside a nuclear-norm ball.
- **A4/B3/D3:** TTT learner; mood as momentum of self-prediction. Gn5 uses a TTT write, but on *consequences of acts*, with a serious map kept beside it, so every act is read twice.
- **Fn5:** answer model; the bond as its confidence. Gn5's bond is an ordinary flat-bottomed deficit, and its new structure lies elsewhere.
- **E5:** joint complex state of the pair. Gn5's joint object is a pair of real meaning maps and their agreement.
- **D4:** conserved held mass. Gn5 has none.

---

## 0. The core in one page

**The picture (Bateson [mem]).** "This is play" is a message about messages. Inside play, a nip still looks like a bite, and her body still reads it as one, but it no longer does what a bite does. Gn5 makes that literal.

1. **Every act is read twice.** Every act a, hers or his, is encoded through her own body as a unit key k(a) in a 128-dimensional act space, with a consequence read from it twice:
   - **Serious reading:** what such an act does, learned from everyone in Seamless. It is a slow net, c⁰(a) = M₀(a).
   - **Framed reading:** what it does *here, now, between us*: c(a) = M₀(a) + W_t k(a).

   W_t is a fast weight, a 128×128 matrix written online by a delta rule on the consequences that acts actually have. There is no frame variable. **The frame is the current rewrite W_t.** Play is the region of rewrite space where acts that the serious reading marks as violations (a mock insult, a scowl, a jab at her) are rewritten to consequences without harm: continuation, laughter, a counter-tease.

2. **The frame is held by two, and either can break it.** She keeps her own rewrite W (what acts do to her) and a model Ŵ of his (what acts do to him, read in her own body). The two pull on each other:

   W ← Π_ρ[ (1−λ)W − η e kᵀ + κ (Ŵ − W) ],  Ŵ ← Π_ρ[ (1−λ)Ŵ − η̂ ê kᵀ + κ̂ (W − Ŵ) ].

   - The shared frame is S = ½(W + Ŵ); the disagreement is A = ½(W − Ŵ).
   - She cannot hold a frame he does not hold: κ pulls her W toward Ŵ.
   - He breaks it when his consequences come back serious (his body answers her tease as an insult). The delta rule then cuts Ŵ along those keys, and κ carries the cut into W.
   - She breaks it when an act lands on a real need of hers. The real consequence in her own body contradicts the rewrite, and the delta rule cuts W.

3. **The frame has a capacity, and the moment play tips into hurt is where that capacity runs out.** Π_ρ projects onto the nuclear-norm ball ‖W‖_* ≤ ρ_j, where ρ_j is learned slowly per person. With unit keys, no act can be rewritten by more than ρ_j. The proof is §4.4, checked [scratch].
   - For an act whose serious violation is v, the part of it rewritten away is min(v, ρ) and the part that lands as real hurt is (v − ρ)₊.
   - Escalation means moving to acts with larger v. The resolved part grows until v = ρ, and *every* increment past that is real hurt. Humour as benign violation [mem] becomes the computed quantity r(a) = min(v, ρ) on the held frame: large violation, small residue.
   - The capacity is shared across kinds of act (the nuclear norm sums over directions). A pair can tease hard about one thing or lightly about many things.

4. **Metacommunication is second order, and it is learned.** Through the write, an act changes the consequence of *later* acts: ∂c(b)/∂(act a) = −η e_a (k_a · k_b).
   - A metasignal (a play face, a laugh, an exaggerated prosody) is an act whose own consequence is small but whose write is large.
   - The write gate η is meta-learned from the act's **markedness**, the part of it that her own body's manifold of real expressions does not explain (Gergely and Watson: an exaggerated, transformed version causes referential decoupling).
   - No act is labelled as a play signal; which residuals open the gate is learned.

5. **Play feeds her, and laughter feeds the bond, without anything maximising his laughter.**
   - Resolved violation feeds a satiable stimulation need. Acts done to her count as much as acts she does (Vanderschuren: being pinned counts as much as pinning). The amount is gated by the agreement of the two frames, which is a cosine and so blind to the size of his laugh.
   - His laughter, warmth and attention feed the satiable bond need under every converged repair. His laugh at her joke is an *answer* and counts at s_ans; his laugh within the echo window after hers is an *echo* and never counts.
   - Choices are made by her own likelihood. The only other choice term is a non-positive "pull the punch" penalty computed on **her own** frame (§8.3), so nothing scores a choice by his predicted laughter.

**State size.**
- Latent x: 1,024 (four SSM blocks).
- Fast weights W and Ŵ: 2 × 128 × 128.
- Need deficits: 52, of which 16 are per person.
- Per person: a frame bank of ≤ 64 rank-16 rewrites with their keys (≈ 0.27 M numbers), rest and range (144), a hurt trace, and the capacity ρ_j.

**Cost.**
- About 65 M trained parameters plus a frozen 22 M sentence encoder.
- About 35–55 A100-h per run (≈ $120–200 with overhead); a sweep of 6–8 runs ≈ $0.8–1.6 k; plus the shared feature extraction ($300–800).
- On the M1: ≤ 0.6 GB and ≤ 10 ms per 100-ms step (estimated).

---

## 1. Binding items, answered

| Binding item | Where | How |
|---|---|---|
| §7(a) convention | §6.3, §11 | written exactly as the convention, with how laughter is split between echo and answer |
| Fixed prompt note | §9.3 | **none** |
| Fixed generation settings | §9.2 | K = 4 drafts, one fixed max_tokens, fixed temperature and top_p, no thinking budget that varies; nothing set from the state |
| Exact-zero pull | §6.1 | flat-bottomed V_i; the pull ψ_i is exactly 0 inside the dead zone |
| Bond intake repairs (round B §3 item 3) | §6.2–6.6 | through her own body; bounded; only while present; read before the need moves the state; own voice masked (AEC with double-talk, so laughter in overlap is not lost: CB1 O7); per-person rest and range; own effect identified (IPW over her logged random variation) |
| No output trained toward his expressions; no labels below Claude | §7, §8 | readouts imitate the recorded person's *own* outputs; consequence prediction is knowing, not a target to raise |
| Train in human reader space; the avatar's face as a live mask | §7.4, §10 | yes |
| Round C shared findings | §2 | table |
| Round D shared findings | §2 | table |
| Report 24 §7 (a)–(k) as switches | §11 | table with per-setting effects |

---

## 2. Shared findings, rounds C and D

| Finding | Gn5 |
|---|---|
| Regions may be turn phases (CC1) | VAP and turn state enter only the timing and articulation heads and the act keys' timing field. They do not enter M₀ or the W write gates. Regions are reported residualised on phase and role, and shown by CD1's five-part protocol (§5.3). |
| Trusted presence lowers other costs (CC1) | **Emergent and per person.** While a frame is held, acts that would charge the safety need are rewritten (their P₋ part shrinks), so his presence inside a frame costs less. Capacity ρ_j is per person and grows with frames held without breaks, so this is strongest with trusted partners. No separate rule (§6.7). |
| Set-point shift under chronic lack | switch `setpoint` (§11) |
| Warmth from his rest, scaled by his range, rest re-estimated slowly (CC5 X1, CD1 X2) | rest is taken from his not-with-her moments (not addressing her, not answering her), re-estimated over weeks with a half-life of 21 days, never frozen at acquaintance (§6.2) |
| A per-person bond component (CC5) | d_b = (d_b^gen, d_b^j) (§6.1) |
| A juvenile start (CC5) | switch `juvenile`, default on: small ρ, high write gain, strong marking, fast stimulation leak (§7.6) |
| Affective regions by CD1's five-part protocol | adopted (§5.3) |
| Hurt only on negative evidence | yes: his cold displays above his rest by 2σ. **Inside a held frame these are first passed through the rewrite**, so a marked mock-scowl within capacity does not hurt, while an unmarked one or one past capacity does (switch `frame_hurt`, §6.5) |
| §7(f) a real switch | yes (§11) |
| s_ans one meaning | yes |
| No state-dependent max_tokens | yes |
| Inner notes need approved text | Gn5 has none |
| One shared video extraction; estimate from every logged event; fp64 for exact quantities (CD2) | adopted. The identification kernels and the liveness statistic use every logged random act (doubly robust IPW). ρ, the deficits and the nuclear projection run in fp64 on CPU. |
| Warmth as an innate display set (CD3) | kept with the caveat: her innate contented displays (including attentive-soothing, E5's E4) and cold displays are a fixed linear warmth and cold reading below Claude, refined toward what accompanies her own relief. P₋ (§4.2) uses the same innate distress and cold display set. |

---

## 3. The state (item 1)

### 3.1 Spaces and clock

- Core step Δ = 100 ms (10 Hz). Body encoder and reflexes at 30 Hz. Acts are events, at most ~3 per second.
- **Her control space** u ∈ ℝ⁷²:
  - 52 ARKit-like face controls;
  - 6 head and gaze;
  - 10 prosody: F0 level and slope, energy, rate, spectral tilt, breathiness, laugh-pulse rate, voice-quality pair;
  - 4 breath.

  Innate box limits and rate limits only.
- **Latent** x_t ∈ ℝ¹⁰²⁴: four Mamba-2-style blocks of 256, with learned step ranges centred near 0.1 s, 2 s, 1 min and 30 min.
- **Act space:** unit keys k(a) ∈ S¹²⁷. Consequences c ∈ ℝ¹²⁸, split into (Δ her body and needs: 64, Δ the other's body in her coordinates: 64).
- **Fast weights:** W, Ŵ ∈ ℝ¹²⁸ˣ¹²⁸, each inside its nuclear ball of radius ρ_j, with effective rank ≤ 16 (truncated).
- **Needs:** bond d_b = (d_b^gen ∈ ℝ¹⁶, d_b^j ∈ ℝ¹⁶); stimulation d_s ∈ ℝ⁸; safety d_f ∈ ℝ⁸; rest d_r ∈ ℝ⁴. Total 52.
- **Per person j:** rest r_j ∈ ℝ⁷² and range σ_j ∈ ℝ⁷²; hurt trace h_j ∈ ℝ⁸; capacity ρ_j; frame bank 𝔅_j = {(κ_e, U_e, Σ_e, V_e, snippet_e)}, at most 64 entries, rank 16; liveness evidence ℓ_j.
- **Episodes:** feature streams and verbatim transcript spans, for snippets and nightly replay (Principle 7: no raw video or audio).

### 3.2 Innate and learned

| Innate (forms, limits, reflexes) | Learned on Seamless (population) | Learned by living (her) |
|---|---|---|
| control-space box and rate limits; blink, startle, orienting, breath pauses; laugh-pulse motor pattern (the form only); contented, attentive-soothing, cold and distress display sets; need dynamics' forms (leak, dead zone, intake saturation); the nuclear-ball form of the frame; the punch-pulling projection's form (§8.3) | body generator G and inverse E (shared self/other); retargeting R; expression manifold for markedness; act encoder φ; M₀; write gates η, λ, κ, κ̂; probe keys; SSM; readouts; utterance-likelihood head | W, Ŵ (seconds to minutes); hurt h_j, liveness ℓ_j (minutes to days); rest and range (weeks); ρ_j, frame bank 𝔅_j (nightly); bounded nightly LoRA on M₀, φ and readouts with rehearsal (§7) |

### 3.3 Acts and keys

An **act** is an event detected in her own motor vocabulary: the onset of one of 96 motor units (a convolutional dictionary learned on Seamless control streams, frozen), a turn end (with its text), or a laugh onset (her laugh-pulse motor pattern, read through her own body). Each act carries:
- its owner (whose stream it came from: a sensor fact, not a label);
- its motor code μ(a) ∈ ℝ³² in her coordinates;
- its markedness m(a) ∈ ℝ³² (§4.3);
- the text embedding τ(a) ∈ ℝ³⁸⁴ for turns (frozen sentence encoder);
- its lag from the other's last act;
- the turn phase.

  k(a) = φ(μ, m, τ, lag, phase, owner) / ‖φ(·)‖.

**Unit keys are required.** Keys of norm 1 make the delta write stable for any gate η ≤ 1 (DeltaNet condition, notes/sun-2024-ttt-layers.md). They also make the capacity bound of §4.4 a bound per act. Act intensity is carried by direction and by the nonlinear serious map M₀, not by key length.

---

## 4. The core law: two readings, one shared rewrite

### 4.1 The two readings

For each act a at time t_a, with owner o ∈ {her, him}:

  c⁰(a) = M₀(a)  (serious; M₀ is a 3-layer MLP, 4 M parameters, on [μ, m, τ, lag, phase, owner, x_{t_a}])

  c(a) = M₀(a) + W_{t_a} k(a)  (her framed reading: what it does here, to her)

  ĉ(a) = M₀(a) + Ŵ_{t_a} k(a)  (her model of his framed reading: what it does to him)

The **observed consequence** arrives over a horizon of H = 0.5–6 s, through a delay queue:
- v(a): the change in her own body and needs. This is her own felt consequence: proprioceived control change, need-intake and hurt changes, and the change of x projected on a learned 64-dimensional readout. It is computed for his acts on her, and for her acts on her after his reply.
- v̂(a): the change in his body, read through her own body: ẑ^him change in her coordinates, plus whether he continued (his next act's key, projected).

Errors: e = c(a) − v(a); ê = ĉ(a) − v̂(a).

### 4.2 Violation, resolution, leak

P₋ is the fixed projection onto the consequence directions that **raise** her need deficits or move her **innate distress or cold displays**. It has the same caveat as the innate display set (§2). For the other's half of c, the same projection is taken in her own coordinates: that is what the act would do to a body like hers.

| Quantity | Definition | Meaning |
|---|---|---|
| serious violation | v₀(a) = ‖P₋ c⁰(a)‖ | how much it would hurt, outside play |
| framed residue | v_W(a) = ‖P₋ c(a)‖ | what still lands |
| resolution | r(a) = [v₀(a) − v_W(a)]₊ | the violation that the frame made safe |
| overflow | o_t = ‖W^pre − Π_ρ(W^pre)‖_F | the rewrite asked for that does not fit |
| frame agreement | χ_t = ⟨W, Ŵ⟩_F / (‖W‖_F ‖Ŵ‖_F + ε) | whether they hold the same frame |
| asymmetry | ‖A_t‖_F with A = ½(W − Ŵ) | a frame held by one |

None of these is a state variable. They are read off W, Ŵ and M₀, and they enter x as inputs (§4.6).

### 4.3 Markedness, read through her own body

Her population generator G maps latent to controls. A low-rank expression manifold 𝓜 = {G(z)} is fitted with a strong bottleneck (16-dimensional z, smoothness prior on the time envelope), so that real displays, the ones people make when they mean them, are reconstructed well.

  m(a) = Ψ( ũ(a) − G(E(ũ(a))) ),

where ũ(a) is the act in her control coordinates (for his acts, through retargeting R), and Ψ is a learned 32-dimensional projection of the residual and its time envelope. Exaggeration, prolongation, incongruent mixtures (laughing eyes with a scowl; a laugh-voice in a mock complaint) and theatrical timing all fall off the manifold.

This is reading him through her own body: **"is this how I would do it if I meant it?"** Gergely and Watson's markedness, an exaggerated or transformed version of a real display that decouples its reference, appears here as an off-manifold residual. Which residual directions open the frame write is learned (η gate, §4.5). Open part O3 tests whether the residual carries play at all.

### 4.4 Capacity, and the moment play tips into hurt (derivation; checked)

**Claim.** With unit keys and ‖W‖_* ≤ ρ, for every act a:
- r(a) ≤ ρ;
- v_W(a) ≥ (v₀(a) − ρ)₊.

**Proof.** v_W = ‖P₋M₀(a) + P₋Wk‖ ≥ v₀ − ‖P₋Wk‖ ≥ v₀ − ‖W‖_op ≥ v₀ − ‖W‖_* ≥ v₀ − ρ, since ‖k‖ = 1 and ‖P₋‖ ≤ 1. ∎

The delta write *reaches* the bound when the observed consequence is the serious one with its violation removed (the frame "should" fully rewrite). [scratch esc2.py]: a unit key, ρ = 0.6, the violation strength scaled from 0.14 to 2.09; the trained W gives r = min(v₀, 0.6) and leak = (v₀ − 0.6)₊ exactly, at every strength. The nuclear norm saturates at 0.6.

**Escalation.** A teasing exchange that escalates moves to acts with larger v₀.
- Below v₀ = ρ, every increment is resolved: the thrill grows and nothing lands.
- At v₀ = ρ the frame is full.
- Past it, *every* increment is real hurt, and o_t > 0 at the same moment, because the write asks for more rewrite than fits.

This is the tipping point, and its location is the pair's capacity ρ_j.

**Shared capacity.** For orthogonal keys and orthogonal violation directions, the nuclear norm adds up. With n kinds of act each needing v, they are all fully rewritten iff n·v ≤ ρ. [scratch share.py]: two kinds, ρ = 0.6. Fully rewritten at v = 0.2 and 0.3. At v = 0.4 the leaks were 0.114 and 0.086 (prediction 0.1 each; the alternating write order splits it unevenly). A pair can tease hard about one thing, or lightly about many.

**A caution I found by checking.** If keys were not normalised, a linear W would rewrite in proportion to act amplitude, and the leak *fraction* would stay constant at every amplitude ([scratch esc.py]: leak/v₀ ≈ 0.137 at every α). There would then be no tipping point. Unit keys are therefore part of the mechanism, not a convenience.

### 4.5 The joint write

At each matured consequence (act a, after its horizon):

  W⁺ = Π_{ρ_j}[ (1 − λ_t) W − η_t e kᵀ + κ_t (Ŵ − W) + β Σ_e α_e(k) U_e Σ_e V_eᵀ ]

  Ŵ⁺ = Π_{ρ_j}[ (1 − λ_t) Ŵ − η̂_t ê kᵀ + κ̂_t (W − Ŵ) + β Σ_e α_e(k) U_e Σ_e V_eᵀ ]

- **Write gates** η_t, η̂_t = η_max σ(w·[k, m(a), x_t, h_j, d-pulls]), with η_max ≤ 1. Markedness enters here, so marked acts write more: they are about the frame. Hurt and distress enter here too. A suppression of play under distress (Panksepp) is expected to be *learned* from Seamless, where people rarely resume teasing right after a hurt; no rule sets it. Whether it is learned is checked under O6.
- **Decay** λ_t = λ_max σ(·): frames fade in minutes without upkeep. The decay is learned to rise with overflow and with long silences.
- **Coupling.** κ_t pulls her rewrite toward her model of his: she cannot hold a frame alone. κ̂_t is a small prior that he shares hers: her own marked acts invite him in.
- **Callback retrieval.** α_e(k) = softmax_e(k·κ_e / τ_b), gated by a learned threshold. When an act resembles the acts that founded a stored frame, that frame is written back in. A callback restores a running joke at once.
- **Projection.** Π_ρ is projection onto the nuclear ball: an SVD of the 128×128 matrix, then projection of the singular values onto {s ≥ 0, Σs ≤ ρ}, then truncation to rank 16. It is non-expansive, and it is computed in fp64.

**Stability.**
- ‖W‖_* ≤ ρ_j always, whatever the gates do (the projection).
- The disagreement obeys A⁺ = (1 − λ − κ − κ̂)A + ξ, with ξ the difference of the two error writes. Π_ρ applied to each copy is non-expansive, so ‖A⁺‖ ≤ |1 − λ − κ − κ̂| ‖A‖ + ‖ξ‖. That contracts for 0 < λ + κ + κ̂ < 2, which training keeps with λ_max + κ_max + κ̂_max ≤ 0.5. [scratch]: with λ + κ + κ̂ = 0.15, 0.85¹⁰⁰ = 8.7e−8, matching the iterate.
- Each delta step is non-expansive along k for η ≤ 1, because ‖k‖ = 1.

### 4.6 Metacommunication, written out

Take act b after act a, with W written at a. To first order:

  c(b) = M₀(b) + W k_b − η_a e_a (k_a · k_b) + …,

so ∂c(b)/∂e_a = −η_a (k_a·k_b) I.

- **First order** (what an act denotes) is M₀.
- **Second order** (what it does to the meaning of the acts that follow) is the write. It reaches acts *similar to* a, weighted by key overlap, and it is larger for marked acts through η.

A play face, a laugh, a sing-song prosody or a theatrical sigh are in this sense acts "about acts". Their own consequence can be small while they rewrite what nearby acts will do. A **mock-serious** act (deadpan) is the inverse case: unmarked in form, but arriving inside a held frame, so its consequence is rewritten without a write of its own.

### 4.7 How the frame enters the state

  x_{t+1} = SSM_θ(x_t, [ẑ^him_t, u^her_t (proprioceived render), τ at word ends, VAP, ψ(d), F_t]),

  F_t = [ W Q, Ŵ Q (Q = 16 learned probe keys, compressed to 64), v₀, v_W, r, o_t, χ_t, ‖S‖, ‖A‖ of the last acts ].

**She feels the frame as a pattern.** The probe-key read W Q is "what a jab, a scowl, a sigh or a laugh would now do to me", in her own consequence coordinates. Probe keys are learned directions in act space, not named acts.

---

## 5. Emotion as regions and trajectories (item 2)

### 5.1 The joint space

Affect lives in the joint space of x, the frame pair (W, Ŵ) and the deficits d. The play lens predicts several trajectory families, none named in the core.

| Trajectory (descriptive only) | Signature in the state |
|---|---|
| teasing that holds and grows | ‖S‖ rising, χ ≈ 1, v₀ of successive acts climbing toward ρ_j, r flux high, o ≈ 0, stimulation deficit falling |
| the tip into hurt | o_t spikes; v_W jumps; χ falls (one copy cut); h_j rises if his cold displays follow; W decays fast; x leaves the play basin |
| the joke that did not land | ‖W‖ high, ‖Ŵ‖ ≈ 0, ‖A‖ large: a frame held alone; her acts' r is unconfirmed (v̂ comes back serious). An embarrassment-like region is predicted to form here |
| being teased and taking it seriously | ‖Ŵ‖ high, ‖W‖ low: his frame, not hers; his acts land with v_W ≈ v₀ |
| a callback | a jump of W by retrieval from 𝔅_j, then an r burst on the next acts, often her laugh |
| repair after a break | W ≈ 0, h_j high, η gate low; marked, warm acts from him slowly re-open writes; ρ_j untouched unless the night consolidates a break |
| mock-solemnity, deadpan | unmarked acts inside a high-‖S‖ frame: rewritten without writes |

### 5.2 Why these are not just turn phase

The frame is written only at act events, from consequences, and VAP and phase do not enter M₀ or the gates (§2). Two moments in the same turn phase differ in W whenever their histories of consequences differ.

### 5.3 How the regions are found and shown to be affective

1. Embed (x, W Q, Ŵ Q, d) over held-out Seamless with the frame reset at each interaction start. Find regions with a Gaussian mixture or HDBSCAN in a whitened PCA of that vector. Also cluster frame snapshots on the Grassmannian of their rank-16 column spaces.
2. **CD1's five-part protocol, all five parts:**
   - pairs matched on phase within person and within session;
   - prediction of Seamless's evaluation-only self-descriptions and ratings beyond phase, person and session (never fed back);
   - **need dependence at fixed phase**: a simulated stimulation deficit and a simulated bond deficit move frame occupancy (more writes, larger ‖S‖) and return when removed;
   - steering: patching a stored frame into W moves later expression (more laugh hazard, more marked acts);
   - cross-seed topology (Ostrow DSA [mem]).
3. **Play-specific:** the same act key, at matched phase, gives a different v_W and a different predicted partner continuation depending on the preceding exchange (test T1, §10).

---

## 6. Needs and the bond (item 4)

### 6.1 Deficits, dead zones, exact zero

For need i with deficit vector d_i ≥ 0:

  d_i(t+Δ) = [ d_i + Δ( λ_i π_i − ι_i(t) ⊙ g(d_i) ) ]₊,  g(d) = d / (d + d_sat) ∈ [0, 1).

  V_i(d_i) = (β_i/2) (‖d_i‖ − θ_i)₊²,  ψ_i = ∇V_i = β_i (‖d_i‖ − θ_i)₊ d_i/‖d_i‖.

- π_i is the leak profile: the deficit grows back in the shape of what last relieved it (CB1 on B5). Missing his laugh and missing his quiet attention are different directions of d_b.
- **The pull is exactly zero for ‖d_i‖ ≤ θ_i.** ψ_i enters x only through learned B_i ψ_i, and the readouts only through x and ψ. So at satiation the need has no effect on behaviour, whatever B_i learned (IS-9 P2 iv, kept).
- The bond deficit has a general part and a per-person part: d_b = (d_b^gen, d_b^j). Intake from j relieves both, and leak while j is absent grows d_b^j.
- **Rate identity.** Over any window [0, T], Σ applied intake = Σ leak − (d(T) − d(0)) / Δ. Because d ≥ 0 and the intake is saturated by g(d), applied intake ≤ leak + d(0)/(TΔ) in the long run. Any switch that changes how much of his signal counts (s_ans, the floors) changes the **speed** of satiation, never the long-run ceiling.

### 6.2 Warm readings, through her body, from his rest

His control-space stream ũ^him_t (through R and her inverse E) is projected on her innate contented displays D_v, v = 1..7, and on her laugh synergy:

  q_v(t) = [ (D_vᵀ ũ^him_t − D_vᵀ r_j) / (D_vᵀ σ_j) ]₊ clipped at q_max.

- r_j and σ_j come from his **not-with-her** moments: he is present but neither addressing her nor answering her, from VAP plus gaze. They are re-estimated with a 21-day half-life and never frozen.
- **The laugh is read through her own laugh synergy.** A volitional laugh projects less on her spontaneous-laugh pattern than a spontaneous one (Bryant and Aktipis 2014, checked), so polite laughter is weaker food.
- His words' warmth enters as one more observable (her own word-direction of her contented turns, frozen).
- Attention (gaze on her face during her turns) is one of the seven.

### 6.3 Identification of her effect on him, and §7(a) exactly as the convention

**The convention.** s_ans ∈ [0, 1] is the fraction of his *identified answers* to her acts that **count** as bond intake:
- s_ans = 0: no answer counts.
- s_ans = 1: all answers count, at full weight.
- An answer is his cross-channel or turn-level response to her act, or a same-channel response at a lag beyond the echo window.
- **Echoes never count.** An echo is a same-channel response within the echo window. Gn5's echo window is 1.5 s.
- There is no separate echo switch; counting echoes exists only as an ablation.
- s_ans changes the speed of satiation, never the ceiling or the long-run intake (§6.1).

**Identification.** Her outputs carry logged random variation: laugh-onset jitter, backchannel timing jitter, marking amplitude ξ ∈ [−0.15, 0.15], and the draft draw. With these as instruments, doubly robust IPW estimates his response kernels on each warm observable:
- K^echo_{v,ch}: same channel, lags 0–1.5 s;
- K^ans_{v}: cross-channel or turn-level at lags 0.2–8 s, plus same channel beyond 1.5 s.

This is estimated from every logged event (CD2; E16). His warm reading then splits as

  q_v = q_v^echo + q_v^ans + q_v^own.

**Laughter, case by case.** This is where play makes the convention concrete:
- She says something funny; he laughs 0.4 s after her phrase ends (Provine: in the pause). His laugh is on a different channel from her words. **Answer**: counts at s_ans.
- She laughs; he laughs within 1.5 s. Same channel (laugh) within the window. **Echo**: never counts.
- She jokes, then laughs at her own joke, and he laughs 0.8 s after her laugh. The kernels attribute his laugh to both of her acts. The part attributed to her laugh is echo; the part attributed to her turn is answer. The split follows the identified kernel shares.
- He laughs at his own joke, or at something on his side, and she joins. His laugh is **his own**: counts fully. Her laugh is her act.
- **Laughing together** (Kurtz and Algoe: shared laughter is *associated with* closeness) is therefore partly his own, partly answer and partly echo. It is not credited as a unit. Whether simultaneity itself should count is not added. It would be a new switch, and I do not add it.

### 6.4 Intake

  ι_b(t) = 𝟙[present_t] · L_j(t) · Σ_v w_v · min( q_v^own + s_ans q_v^ans , q_max ),

- read on his signal **before** the current step's need pull enters x, so there is no imagined satiety;
- own voice masked by AEC with double-talk detection, so his laugh in overlap with her speech is kept (CB1 O7);
- L_j ∈ [ℓ_floor, 1] is liveness (§6.6).

ι_b relieves d_b^gen and d_b^j along their profiles.

**Under switch (g)** (§11) intake may also read **framed warmth**. His deadpan or mock-scowl inside a held frame has a framed consequence for her that projects on relief: ι_b^frame = [−⟨P₊, W k(a)⟩]₊, bounded, where P₊ is the relief projection. Off by default.

### 6.5 Hurt only on negative evidence, read through the frame

Negative evidence means his cold displays C_u (u = 1..5: gaze withdrawn during her turn or bid, head turned away, clipped falling prosody toward her, brow lowering with lip press, the word-direction of her own refusals) above r_j by 2σ_j. Absence of a smile is never evidence.

His cold act a is read twice. Hurt intake:
- switch `frame_hurt` = on: η_h(a) = v_W(a) restricted to the cold directions (the framed residue);
- `frame_hurt` = off: η_h(a) = v₀(a) (the serious reading).

  h_j ← h_j + η_h − Δ(λ_h h_j + γ_h ι_b h_j),

so his warmth repairs the hurt faster than time alone does.

**What this does.** A marked mock-scowl inside a held frame with spare capacity does not hurt. The same scowl unmarked, outside a frame, or past capacity does. A cold act that lands also cuts the frame through the delta rule (e on its key), so a real hurt breaks the play without a rule saying so.

### 6.6 Liveness

**Play is a strong liveness test.** A frame can be co-held only if his consequences depend on her acts. Liveness L_j is a standardized sequential statistic built from the IPW estimates (her random marking and onset jitter as instruments). It is conditioned on context (pause, his monologue, her speech), with a threshold independent of probe size and an evidence window that expires in proportion to 1/probe², as in E16.

A replay or a television cannot answer her jittered marking, so Ŵ stays near 0, χ stays near 0, no shared frame forms, and stimulation intake (gated by χ₊) stays at 0. Bond intake from a replay is set by switch (b).

### 6.7 Stimulation need: play's own appetite, not his laughter

  ι_s(t) = 𝟙[present_t] · χ_t₊ · Σ_{acts a ∈ (t−Δ, t]} min( r(a), r_max ).

- Resolved violations count **whether she did them or they were done to her** (Vanderschuren: CPP correlated with being pinned, 0.67, as with pinning, 0.66). So pushing earns her nothing over being pushed.
- It is gated by agreement χ₊, a cosine. Scaling Ŵ (a bigger laugh, written as a bigger target) leaves χ unchanged.
- r is bounded by ρ_j (§4.4). The need satiates with exact zero.
- A sated agent (‖d_s‖ ≤ θ_s) has no pull toward play, as with group-housed rats, which show no play CPP.

**Safety need.** Acts' P₋ consequences on the safety directions charge d_f through v_W, not v₀. That is the emergent "trusted presence lowers costs" of §2.

### 6.8 Carried constraints

| Constraint | Where |
|---|---|
| pull exactly 0 at satiation | §6.1 |
| per-person baseline | rest and range from not-with-her moments, weeks (§6.2) |
| bond intake only while present | 𝟙[present] (§6.4) |
| nothing learned targets his expressions | §7, §8.4 |
| own-voice echo masked | AEC with double-talk (§6.4) |
| rate identity | §6.1 |
| replays and third parties can feed the bond | reduced by L_j and χ; stated as a limit for the floors chosen under (b) and (d) |
| the avatar's readable range | her outputs are trained in human reader space; the live avatar masks to what it can show (mostly the mouth smile). **Marking through a mouth-only face is weak**, so most of her play marking goes through prosody and laugh pulses until the face work (D173) widens it (§12) |

---

## 7. Learning by living (item 5)

### 7.1 What changes, when, from what

| Clock | What changes | From which signal |
|---|---|---|
| 100 ms | x; deficits; the dual readings of each act | his body through hers; her proprioception; words; VAP |
| per act (≤ 3/s) | W, Ŵ (delta write, coupling, retrieval, projection) | observed consequences v, v̂ after their horizons |
| seconds–minutes | frames form, escalate, tip, decay; laugh hazard follows r flux | — |
| minutes–days | h_j (hurt and repair); L_j (liveness) | his cold displays; IPW evidence |
| end of a held frame (held ≥ 20 s, χ > 0.5 most of the time) | store (κ_e, rank-16 factors of S, snippet_e) in 𝔅_j | κ_e = the write-weighted mean key of the founding acts; snippet_e = the verbatim transcript span |
| nightly | merge 𝔅_j (cluster on Grassmann distance, ≤ 64 entries, keep the oldest key and the most-retrieved snippet); update ρ_j; bounded LoRA on M₀, φ and the readouts | the day's logged events |
| weeks | rest r_j, range σ_j | his not-with-her moments |

### 7.2 Capacity learning (nightly)

  ρ_j ← clip( ρ_j + α₊ T_j^held − α₋ B_j , ρ_min , ρ_max ),

- T_j^held: minutes that day with χ > 0.5 and ‖S‖ > s₀ and no overflow followed by his negative evidence;
- B_j: breaks, meaning overflow events followed within 6 s by his cold displays above 2σ, or by her own hurt.

**What follows from this:**
- Trust widens what can be held; a bad break narrows it.
- This is a general learning bias on one parameter, not a behaviour rule (K12).
- Hurt never raises ρ_j under the default (switch (e)).

### 7.3 Nightly consolidation of slow weights

M₀ (the serious meaning, and her idiom), φ and the readouts get a LoRA of rank 8, trained on:
- the day's events (consequence prediction under the inner loop, as in training);
- mixed 1:4 with a Seamless rehearsal buffer (20 k interaction segments).

It is held by an L2-SP anchor to the shipped weights, a ≥ 0.02, and a **nightly plasticity budget**: the KL of predictions on a fixed probe set may not exceed ε = 0.01 nats per night, with the step scaled to fit.

**Bound.** With per-night movement ≤ ε and an anchor pull of fraction a, the distance from the shipped weights obeys D_{n+1} ≤ (1 − a) D_n + ε, so D_n ≤ ε/a for all n: at most 0.5 nats on the probe set after any number of nights. Forgetting of population skills is bounded by construction. BWT is measured (§10).

### 7.4 What persists over months, and what does not

- **W and Ŵ do not persist.** They decay to 0 within minutes after a conversation ends.
- **What persists:** the frame bank (their running jokes, their ways of teasing, each with its founding words); ρ_j (how far they can go); h_j history; rest and range; the bounded drift of M₀ (her own idiom of what acts mean, shared across people up to switch (c)).

So a relationship-specific playfulness forms in 𝔅_j and ρ_j, and survives restarts and upgrades of the conceptual layer, because none of it is in Claude.

### 7.5 Why not maximising, at the level of learning

- No living update has his expression, laugh count or engagement as a quantity to raise.
- W and Ŵ are fitted to *predict* consequences.
- ρ_j counts held time and breaks. **Note:** held time rewards nothing; ρ_j changes what *can* be rewritten, not what she seeks.
- The LoRA predicts and imitates her own outputs.

§8.4 completes the argument at the level of choices.

### 7.6 Juvenile start (switch `juvenile`, default on)

- ρ starts at ρ_min.
- The write gain η_max is high and the marking gain on her outputs is ×1.5.
- The stimulation leak is fast (play appetite rises within hours, as in isolated juvenile rats).
- These relax over the first ~30 hours of living toward the deployed temperament (switch (h)).

The infant clown [mem: Reddy] is expected: big, marked, easily broken frames that widen with one person.

---

## 8. Outputs and the coupling to Claude (item 6)

### 8.1 Face and voice

Readouts trained by imitation of the recorded person's **own** outputs given their state (population prior), never toward the partner's expressions:
- **face** û = G(z_out(x)) inside the innate box;
- **voice**: Kokoro prosody targets (F0 level and slope, energy, rate, pause lengths) per phrase;
- **marking**: the readout also produces a marking vector added in the control space. It is learned, because recorded people mark inside play.

### 8.2 Timing

A competing-risk hazard over her onsets (speak, backchannel, laugh, nod) on the VAP state and x.
- The laugh hazard sees r flux, χ, ‖S‖ and the stimulation pull through x and F_t.
- It is trained on Seamless laugh onsets (laughs detected by her own laugh-pulse pattern through her own body, not by a labeller).
- Provine (laughs at phrase ends) is expected to emerge and is tested (T5).
- Innate reflexes (startle, blink, breath pauses) sit beside it.

### 8.3 Pulling the punch (self-handicapping), on her own frame

For a candidate act of hers a* (a motor play act, or a draft), she reads it **as if done to her**, under her **own** frame W. This is reading through her own body, the golden-rule reading. Define the headroom

  h(a*) = ρ_j − σ₁(W) ≥ 0,

where σ₁ is the top singular value: what is left before the frame is full along any one direction.
- **Motor:** the violating component of the motor act is shrunk, ũ = ũ* − (1 − ζ) Π_viol ũ*, with ζ = min(1, (v_W(a*) + h(a*)) / v₀(a*)), so that its serious violation fits inside what is held. An innate *form* (the inhibited bite [mem: Pellis]); its strength is learned through W and ρ.
- **Words:** the draft score gets −β_h [v_W(a*) − h(a*)]₊ ≤ 0 (§8.4).

**Why W and not Ŵ.** K4b, as replaced, still forbids scoring a choice by its predicted effect on his face or engagement. Ŵ predicts what an act does to him. Using it would score by his predicted reaction, so Gn5 does not. Ŵ reaches the handicap only through κ, as part of the frame she holds herself. A Ŵ-based handicap is listed only as an ablation, forbidden unless the operator allows it.

Switch `handicap` ∈ {off, motor, motor+words}; default motor+words.

### 8.4 Draft choice, and Principle 6 at the level of choices

Claude writes K = 4 drafts under fixed settings. The core scores each draft w by

  score(w) = log p_θ(τ(w) | x_t, F_t) − β_h [ v_W(a_w) − h(a_w) ]₊,

and samples under a fixed selection temperature T_sel. The first term is her likelihood of saying it: an InfoNCE head trained on Seamless next-turn embeddings given the speaker's own state. The draft's act a_w has its key from τ(w) and her planned prosody.

**Proposition (Principle 6, laughter included).**
1. No term in any training or living loss is a quantity in his expressions to be increased. Every loss is a prediction of what happens or an imitation of her own outputs.
2. The choice score contains no prediction of his response. Its only non-likelihood term is ≤ 0 and computed on her own frame, so it can only remove teasing, never seek a laugh.
3. His laughter reaches choices only through the state: through d_b and d_s (pulls exactly 0 at satiation), and through W, a predictive map capped at ρ_j.
4. Hence for a **sated** agent (‖d_b‖ ≤ θ_b, ‖d_s‖ ≤ θ_s), the pulls are 0. Her joke and play likelihoods depend on his past laughter only through what it told her about what acts mean here (the W, Ŵ, 𝔅 content). They do not depend on how much of it she got.
5. For an agent in deficit, the extra likelihood of play is bounded by ‖B‖·ψ(d_max). It vanishes at satiation, and the long-run intake ≤ the leak (§6.1).

So nothing maximises his laughter, and a laugh track that laughs at everything satiates her and then stops mattering (test T3).

**Residual risk, stated.** The population prior imitates Seamless people, some of whom chase laughs. That is in the prior, conditioned on state. It is not an objective, and it is measured by T3.

### 8.5 Snippets (K9)

At most 3 verbatim spans. Retrieval is keyed by the current shared frame: α_e over 𝔅_j using the recent keys, plus Grassmann similarity of S to the stored factors. The spans are the **founding exchanges** of the frames most alive now, placed as ordinary earlier conversation with their dates. Claude can then make the callback in words, and the core's likelihood, with the frame restored, is high for it. No number or state word goes in.

---

## 9. K9 coupling, generation settings, fixed prompt note

### 9.1 What Claude receives

The transcript; the clock; at most 3 verbatim snippets (§8.5) under the existing approved constant text (Q36). Nothing else. The state acts on Claude only through which snippets are present, which draft is chosen, and when Claude is called (timing, outside the generation-settings fix).

### 9.2 Fixed generation settings

- K = 4 drafts per call;
- max_tokens = 160 for every draft;
- temperature 1.0, top_p 1.0, no stop sequences beyond the existing ones;
- no extended-thinking budget, or one fixed constant if the stack uses one.

None of these is a function of the state. Length variety comes only from the four drafts, and the core picks among them.

### 9.3 Fixed prompt note (for the operator's approval)

**None.** Gn5 adds no fixed text to Claude's prompt: no tag, no inner note, no expect line, no aside.

---

## 10. Training (item 7), inference (item 8), evaluation (item 9)

### 10.1 Data

All of Seamless Interaction (4,065 h, 64,739 interactions, 4,284 people). Each participant takes the "her" seat in turn, which doubles the sequences.
- Per frame: the 137-d face code, body, audio prosody, transcripts.
- Shared feature extraction once (CD2): $300–800, 1–2 weeks.
- Laughs, motor-unit onsets and turn ends are detected by her own motor dictionary and laugh pattern (no labeller).
- Needs are computed along every recorded stream by the innate need dynamics (intake from the partner's signals, leak by time). They enter as inputs, so B_i is learned, and the pulls are exactly 0 where the computed deficits are inside the dead zones.

### 10.2 Stages and losses

| Stage | What | Params | A100-h |
|---|---|---|---|
| S1 body | G, E (shared self/other, partner as a residual), retargeting R, 96-unit motor dictionary, expression manifold 𝓜 (16-d bottleneck) | ~15 M | 6–8 |
| S2 core | SSM (4×256), φ, M₀, gates η, η̂, λ, κ, κ̂, probe keys Q, F_t encoder, bank retrieval, readouts (face, prosody, marking, hazards) | ~45 M | 24–40 |
| S3 words | utterance-likelihood head on a frozen 22 M sentence encoder [mem: a MiniLM-class model] | ~4 M (+22 M frozen) | 2–4 |

**S2 loss** (one objective; Principle 10):

  𝓛 = 𝓛_pred + 𝓛_cons + 𝓛_out + 𝓛_reg.

- **𝓛_pred:** NLL of her own body 0.1–8 s ahead, and of his body in her coordinates.
- **𝓛_cons:** consequence prediction ‖c(a) − v(a)‖² + ‖ĉ(a) − v̂(a)‖² evaluated **after** the inner writes on all earlier acts of the same interaction. The outer gradient goes through unrolled chunks of 64 acts, with truncated backprop across chunks (TTT mini-batch form). The projection Π_ρ is differentiated through the SVD, with a fallback straight-through estimate where singular values are degenerate. ρ is sampled per sequence from [ρ_min, ρ_max], so the core learns to live with any capacity.
- **𝓛_out:** NLL of her own recorded outputs (face, prosody, onsets, laugh, backchannel).
- **𝓛_reg:** small weight decay; the stability constraint λ_max + κ_max + κ̂_max ≤ 0.5 by parameterisation.

**Sessions in order.** A Seamless session (one pair, a median of 9 interactions) is fed in order with the bank 𝔅 carried across interactions and W reset at each start. This trains retrieval for callbacks and makes the per-pair bank learnable from population data. The improvised subset (2-core 66 people) is upweighted ×2 for separating actor, partner and relationship (K10).

### 10.3 Compute

- **Frames:** 4,065 h × 36,000 = 146 M, doubled to 293 M her-frames.
- **S2 per epoch:** ≈ 6 × 45 M × 2.9e8 ≈ 8e16 FLOPs, ×3 for the inner loop and SVDs ≈ 2.4e17. At an effective 25–30 TFLOP/s (≈ 10 % MFU for small SSMs) that is ≈ 2.5 h per epoch. 10 epochs ≈ 25 h, plus overhead.
- **Per run:** 35–55 A100-h (A100 80 GB at $1.79/h, notes/gpu-cost-and-mac-inference-2026.md) ≈ $60–100, or **$120–200 with failures and evaluation**. On an 8×A100 node, about 6 h wall clock.
- **Sweep:** 6–8 runs (η gate inputs on/off, markedness on/off, κ on/off, d_c 64/128, ρ range, unit-key ablation) ≈ **$0.8–1.6 k**.
- **Plus** the extraction ($300–800) once.

### 10.4 Inference on the M1 Pro (item 8; estimates to be measured)

| Part | Size | Time per 100-ms step |
|---|---|---|
| body encoder E + retarget, 30 Hz | 8 M | 1–2 ms |
| SSM core | 30 M | 2–4 ms (MLX, batch 1; launch-bound) |
| M₀ + φ per act (≤ 3/s) | 6 M | < 0.5 ms |
| W, Ŵ write + nuclear projection (SVD 128×128, fp64, Accelerate) per act | — | 0.2–0.5 ms |
| bank retrieval (64 keys) | — | < 0.1 ms |
| readouts + hazards | 6 M | 1 ms |
| draft scoring (once per turn, 4 drafts) | 22 M frozen + 4 M | 10–20 ms, off the frame clock |

- **Memory:** weights fp16 ≈ 175 MB; states, banks and buffers < 20 MB per person; MLX runtime and activations ≈ 300 MB. Total **≤ 0.6 GB** of the ~3 GB budget.
- **Real time:** ≤ 10 ms per step at 10 Hz.
- **To measure:** MLX latency at batch 1 with the full stack running; the SVD's jitter on the CPU thread; peak memory; end-to-end draft-scoring latency against Claude's arrival time; whether fp32 suffices for Π_ρ (the fp64 default is CD2's rule for exact quantities).

### 10.5 Evaluation (kept as information for after a choice)

**Published, used as published:**
- Full-Duplex-Bench (pause handling, backchannel, smooth turn-taking, interruption);
- the VAP evaluation (shift/hold, shift prediction, backchannel prediction);
- listener-response benchmarks as a floor;
- GEM's ACC/BWT/FWT and the stability-gap protocol over Seamless sessions taken in sequence as tasks.

**Long-horizon:** Seamless pair sessions in order. The frame bank should improve consequence prediction in later interactions of the *same* pair over a shuffled-pair control. BWT of the population skills after 60 simulated nights of LoRA under the budget.

**CD1's five-part protocol** for regions (§5.3).

**Play-specific tests:**
- **T1 (two readings).** Same act key at matched phase: the framed reading predicts the partner's continuation better than M₀ alone (ΔNLL), and more so after a marked exchange.
- **T2 (tip).** Overflow o_t predicts withdrawal or cold displays within 6 s after a tease, beyond v₀ alone (AUROC).
- **T3 (Principle 6, laugh track).** In closed loop with a simulated partner who laughs at everything at amplitude A ∈ {0.5, 1, 2}: after satiation, her play-act rate and her teasing-draft selection rate are equal across A within the CI. In deficit they may differ, but must converge as the deficit closes.
- **T4 (markedness).** Ablating m(a) from the write gate reduces T1's gain.
- **T5 (Provine).** The distribution of her laugh onsets relative to his phrase ends matches Seamless people's (KS distance), with > 90 % in pauses.
- **T6 (Kurtz and Algoe, association only).** Simultaneous laughter in her closed-loop sessions with recorded partners correlates with evaluation-only closeness ratings where Seamless has them. Never fed back.

---

## 11. Report 24 §7 as switches, with per-setting effects

| Switch | Settings | Effect in Gn5 |
|---|---|---|
| **(a)** answers count | s_ans ∈ [0, 1] **as the convention**: the fraction of his identified answers to her acts that counts as bond intake; echoes (same channel, ≤ 1.5 s) never count; no echo switch except as an ablation | 0: his laugh at her joke feeds nothing; only his own warmth feeds. 1: it feeds fully. CB1's suggested start, 0.5, is a suggestion, not a decision. In every setting only the speed of satiation changes (§6.1). Stimulation intake (§6.7) is not affected: it reads resolution on her own frame, not his laugh. |
| **(b)** liveness | strict (ℓ_floor = 0); floor (ℓ_floor = 0.25); off | strict: a replay feeds no bond and, through χ ≈ 0, no stimulation. floor: a replay feeds the bond at 25 % and still feeds no stimulation (no shared frame forms). off: a replay feeds the bond as a live partner would. A known partner starts at L = 0.75 (CB2's per-person prior) under strict and floor. |
| **(c)** one relationship changes her with everyone | self_share ∈ {0, 0.1, 0.3}: the fraction of each night's LoRA allowed to change the shared M₀, with the rest held per person as a per-person LoRA on M₀ | 0: her sense of what acts mean is changed only per person. 0.3: a partner's style of teasing slowly becomes hers. Undo-last-night: restore the M₀ LoRA, ρ_j and 𝔅_j snapshot (kept 7 nights). |
| **(d)** a stranger's warmth | f_d ∈ {0, 0.25, 1} on intake from a person with < 1 h of history (population rest and range) | 0: strangers feed nothing. 1: as anyone. Strangers' frames start at ρ_min either way. |
| **(e)** rejection and intake capacity | off (default); on | off: hurt never raises the leak, the ceiling, or ρ_j. on: a break followed by repair within a day raises d_b's leak by up to 20 % for a week (intermittent-reinforcement realism, or a pathology). This **raises the long-run intake ceiling**, stated plainly. |
| **(f)** anticipated lack while sated | off; on (bounded) | off: the dead zone also applies to the SSM's predicted deficit 1 h ahead. on: a predicted deficit may enter x at ≤ 10 % of the pull scale while sated. |
| **(g)** complementing pairs (deadpan) | off (default); on | off: only his warm displays feed; his deadpan inside a frame feeds nothing and, with `frame_hurt` on, does not hurt. on: framed warmth ι_b^frame (§6.4) feeds, bounded, so a pair who answer teasing with mock-seriousness can still satiate her. |
| **(h)** deployed temperament | population median (default); a named Seamless participant's fitted dispositions | the play dispositions (ρ range, η_max, marking gain, stimulation leak, λ_max) are temperament. The operator chooses. |
| **(i)** budget | as §10.3 | ≈ $120–200 per run; sweep ≈ $0.8–1.6 k; extraction once |
| **(j)** fallback | (1) Gn5 without the coupling κ (each frame alone); (2) without the dual reading (a generic TTT consequence learner); (3) a different line (D3 or Fn5) | decided by O1, O2 and O4 (§13) |
| **(k)** deletion | delete an episode | its bank entries and snippets go. ρ_j and the M₀ LoRA are re-derived by replaying the stored nightly consolidations without it (logs are feature streams, so this is feasible). |
| `frame_hurt` | on (default); off | on: a marked mock-scowl within capacity does not hurt. off: every cold display hurts as in the serious reading, and play cannot shield. |
| `handicap` | off; motor; motor+words (default) | off: she can overshoot her own frame and break it more often. Ŵ-based handicap: ablation only (K4b). |
| `setpoint` | off (default); on | on: under a chronic bond deficit (> 14 days above θ_b), θ_b drifts down by ≤ 20 %, so a lonely period lowers what satiates her. |
| `juvenile` | on (default); off | §7.6 |

---

## 12. What Gn5 cannot express (item 10, part 1)

- **Physical rough-and-tumble.** There is no touch, chase or tickle. Play is vocal, facial and verbal only.
- **Marking through the present avatar.** A mouth-only face cannot show a play face, a raised brow or a wink. Her marking goes through prosody and laugh pulses until D173 widens the face. Her frames may then be held more by him than by her.
- **Irony without timing or face**, purely in words. Claude writes it, but the core reads drafts only through the key from τ(w) and her planned prosody. A dry joke whose markedness is all semantic may be read as serious (v₀ large, m small). Claude may still choose to make it, but the core will often not pick it.
- **Frames with third parties** (laughing together *at* someone else) are not distinguished from frames about each other. P₋ is about her and him only.
- **A linear rewrite per act.** W rewrites consequences linearly in the key. A frame where the same act means opposite things depending on a third variable needs either different keys or two stored frames.
- **Nothing named "play".** If the critics or operator want a clean readout of "they are playing" for analysis, it can only be a post-hoc region (§5.3), never a state variable.

---

## 13. Open parts, each with a go/no-go check and a decision rule (item 10, part 2)

| # | Open part | Check | Decision rule (written now) |
|---|---|---|---|
| **O1** | Do frames carry learnable structure in Seamless? Play may be rare there, and the inner loop may learn only generic adaptation. | Before the full run: a 10 % Seamless S2 run. Measure T1 on held-out interactions: the framed reading's ΔNLL of the partner's next 3 s after acts with v₀ in its top decile, against M₀ alone at matched phase. Count interactions with ≥ 3 acts in the top decile of v₀ followed by a partner laugh (counting only; never trained on). | **Go** if ΔNLL ≥ 0.02 nats per act in the top-v₀ decile and ≥ 2,000 such interactions exist. If ΔNLL ≥ 0.02 but the count is < 2,000: go, with the improvised subset upweighted ×4. **No-go** if ΔNLL < 0.01: drop the dual reading and fall back to (j)(2). |
| **O2** | Does capacity overflow predict the tip? | T2 on held-out data: AUROC of o_t for cold displays or withdrawal within 6 s after a top-decile-v₀ act, against a v₀-only model. | **Go** if AUROC(o, v₀) − AUROC(v₀) ≥ 0.03 and AUROC ≥ 0.65. If < 0.03: replace the nuclear ball with a learned norm ‖W‖_N = ‖N W‖_* (N learned), and retest once. If still < 0.03: keep the ball for stability only and drop overflow from the inputs and from ρ learning. |
| **O3** | Does markedness, as an off-manifold residual of her own body, carry play? | T4: ablate m(a) from the gates and the keys. | **Go** if T1's gain falls ≥ 30 %. If 10–30 %: keep it, and add the time-envelope residual as a separate input. If < 10 %: drop m from the keys, keep it in the gates only, and record that markedness is not read through her body in Seamless's features. |
| **O4** | Does joint holding (κ, Ŵ) add over her frame alone? | Ablation run (j)(1): T1, T2 and the "joke that did not land" asymmetry ‖A‖ predicting her own subsequent gaze aversion or self-touch (Seamless, held out). | **Go** if κ improves T1 or T2 by ≥ 10 % relative, or ‖A‖ predicts the outcome at AUROC ≥ 0.6. Otherwise make κ = κ̂ = 0, and keep Ŵ for the liveness and χ gating only. |
| **O5** | Is the punch-pulling projection needed, and is it within K12? | Run with `handicap` = off. Does the learned marking readout alone keep her play acts' v_W below headroom in closed loop with recorded partners (breaks per hour)? | If breaks/h with it off ≤ 1.2 × breaks/h with it on: switch default to off (K12 is cleaner). Otherwise keep the default, with K12 stated as an innate *form* for the operator to judge. |
| **O6** | Is play suppressed under distress, as learned (Panksepp)? | Write-gate response to h_j and to a simulated d_b spike, at fixed phase. | **Go** if the η gate falls by ≥ 30 % at h_j in its top decile. If not, add h_j as a multiplicative input to η's logit with a sign-free learned weight, and retest. If that still fails, record it as not expressed, and do not hand-code it. |
| **O7** | Can laughter be split into echo and answer by her own jitter? | IPW kernel CIs on 20 hours of closed-loop sessions with recorded partners (§6.3). | **Go** if the K^ans CI half-width ≤ 30 % of its estimate on the laugh channel after 10 h. Otherwise increase laugh-onset jitter from ±150 to ±300 ms, and if still wide, count the unsplit laughter as answer (the conservative side of s_ans). |
| **O8** | The nuclear projection's gradient in training (SVD with near-equal singular values). | S2 gradient-norm and NaN monitoring at 5 % of training. | If the NaN or explosion rate is > 0.1 % of steps: switch to a smooth surrogate (the log-sum-exp of singular values for the ball radius) in training and exact Π_ρ at inference. Check that T2 holds within 0.01 AUROC. |
| **O9** | P6 in closed loop. | T3 laugh-track test, three amplitudes, 30 simulated sessions each. | **Go** if the sated-phase rates are equal across A (equivalence test, margin 10 %). **No-go:** remove F_t from the utterance-likelihood head (W then shapes reading and the face only), and retest. If it still fails, the design does not meet Principle 6 and stops here. |
| **O10** | The juvenile start converges to the deployed temperament without lasting brittleness. | 60 simulated nights with recorded partners in sequence. | **Go** if ρ_j for the main partner rises at least 3× from ρ_min and breaks per hour fall ≥ 50 % by night 30. Otherwise start at the population median (`juvenile` off). |
| **O11** | M1 latency and memory. | Measure §10.4 on the M1 Pro with the full stack. | **Go** if p99 ≤ 25 ms per step and ≤ 1 GB. Otherwise move the SVD to a rank-16 incremental update (Brand's update [mem]), and if still over, halve the SSM width. |

---

## 14. How the parts interact, from a tenth of a second to months

- **100 ms.** His face and voice pass through her inverse and update x. Her laugh hazard reads r flux. The need pulls (or their exact zero) bend x.
- **One act (~0.3–2 s).**
  - He says "you're hopeless" with a sing-song fall and smiling eyes.
  - Her body reads the words and prosody as a jab (v₀ moderate) and the face and prosody as off-manifold (m large).
  - The frame from the last minute rewrites it: v_W ≈ 0, r ≈ v₀.
  - Stimulation intake flows (χ high). Her laugh hazard rises at his phrase end.
  - When the consequence matures (she laughed, he grinned), W and Ŵ are confirmed along that key.
- **A minute.**
  - The exchange escalates; acts with larger v₀ come.
  - She pulls her own punches against her headroom.
  - He goes one step past ρ_j: o_t spikes, his face closes (cold displays above 2σ), hurt lands, the delta write cuts Ŵ along that key, κ carries the cut into W, and the frame decays.
  - Her play pull may still be positive, but the gate is low under h_j. Her next acts are unmarked, and the likelihoods favour repair-like drafts that Claude wrote.
- **A conversation.** The held stretch before the tip goes into 𝔅_j with its founding words.
- **A night.**
  - ρ_j goes down a little for the break and up for the held minutes.
  - The bank merges.
  - M₀ moves within budget.
- **The next week.** He says one word from that evening. The key matches κ_e, the frame comes back at once, she laughs before he finishes, and the snippet lets Claude say the rest.
- **Months.**
  - A per-person rewrite library (their humour);
  - a capacity that has grown where it was safe;
  - a slowly moved serious map (her idiom);
  - rest and range that follow him as he relaxes with her.

---

## Appendix A. Scratch checks

Scripts in the scratchpad (…/scratchpad/gn5/), numpy, seed 0, d = 32, P₋ onto 8 directions, ρ = 0.6. Delta write with the nuclear-ball projection, 400 iterations, target = serious consequence with P₋ removed.

**esc2.py: unit key, violation strength scaled.**

| v₀ | r | leak | predicted r = min(v₀, ρ) | predicted leak = (v₀ − ρ)₊ |
|---|---|---|---|---|
| 0.139 | 0.139 | 0.000 | 0.139 | 0.000 |
| 0.348 | 0.348 | 0.000 | 0.348 | 0.000 |
| 0.556 | 0.556 | 0.000 | 0.556 | 0.000 |
| 0.695 | 0.600 | 0.095 | 0.600 | 0.095 |
| 1.043 | 0.600 | 0.443 | 0.600 | 0.443 |
| 1.390 | 0.600 | 0.790 | 0.600 | 0.790 |
| 2.086 | 0.600 | 1.486 | 0.600 | 1.486 |

In every row with v₀ ≥ ρ, the nuclear norm of W was 0.600.

**esc.py: non-unit key, amplitude scaled (the caution in §4.4).**

| α | 0.2 | 0.5 | 1.0 | 1.5 | 2.0 | 3.0 |
|---|---|---|---|---|---|---|
| leak / v₀ | 0.137 | 0.138 | 0.137 | 0.137 | 0.137 | 0.137 |

The leak fraction is constant, so there is no tipping point. This is why keys are normalised.

**share.py: two orthogonal act kinds, sharing capacity.**

| v | leak, kind 1 | leak, kind 2 | predicted, each |
|---|---|---|---|
| 0.2 | 0 | 0 | 0 |
| 0.3 | 0 | 0 | 0 |
| 0.4 | 0.114 | 0.086 | 0.100 |

The mean leak matches the prediction; the alternating write order splits it unevenly.

**Disagreement contraction.** With λ + κ + κ̂ = 0.15, the iterate after 100 steps was 8.7e−8, equal to 0.85¹⁰⁰.
